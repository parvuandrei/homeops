import argparse
import ipaddress
import json
import re
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()

APPROVED = {
    "HomeOps - AI Incident Diagnostics",
    "HomeOps - AI Infrastructure Copilot",
    "HomeOps - Application Health",
    "HomeOps - Daily AI Briefing",
    "HomeOps - Insights Dashboard",
    "HomeOps - Internet Health",
    "HomeOps - Notification Dispatcher",
    "HomeOps - Notification Worker",
    "HomeOps - Operational Analytics",
    "HomeOps - Orchestrator",
    "HomeOps - Queue Notification",
    "HomeOps - Tool - Current Health",
    "HomeOps - Tool - Incident History",
    "HomeOps - UniFi Telemetry",
}

TABLES = {
    "homeops_state",
    "homeops_executions",
    "homeops_outbox",
}

raw = json.loads(args.source.read_text(encoding="utf-8"))

selected = [
    w for w in raw if w.get("name") in APPROVED
]

if len(selected) != len(APPROVED):
    raise SystemExit("Incorrect workflow count. Review inventory.")

if {w["name"] for w in selected} != APPROVED:
    raise SystemExit("Missing or duplicate workflow names.")

workflow_ids = {w["id"] for w in selected}
address_map = {}

def redact_ip(match):
    value = match.group(0)

    try:
        ip = ipaddress.IPv4Address(value)
    except ValueError:
        return value

    if ip.is_loopback or value == "0.0.0.0":
        return value

    if ip.is_private or ip in ipaddress.IPv4Network("100.64.0.0/10"):
        if value not in address_map:
            index = len(address_map) + 10

            if index > 254:
                raise ValueError("Too many deployment addresses")

            address_map[value] = f"192.0.2.{index}"

        return address_map[value]

    return value


def sanitize_text(value):
    value = re.sub(
        r'\b(?:\d{1,3}\.){3}\d{1,3}\b',
        redact_ip,
        value
    )

    value = re.sub(
        r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
        'operator@example.invalid',
        value
    )

    value = re.sub(
        r'\bsk-[A-Za-z0-9_-]{20,}',
        '__OPENAI_API_KEY__',
        value
    )

    value = re.sub(
        r'\b\d{6,12}:[A-Za-z0-9_-]{25,}',
        '__TELEGRAM_BOT_TOKEN__',
        value
    )

    value = re.sub(
        r'\bgh[pousr]_[A-Za-z0-9_]{20,}',
        '__GITHUB_TOKEN__',
        value
    )

    return value


def sanitize(value, key=""):

    if key.lower() == "chatid":
        return "__TELEGRAM_CHAT_ID__"

    if key.lower() in {
        "apikey", "apisecret", "password",
        "accesstoken", "refreshtoken",
        "clientsecret", "authorization", "token"
    }:
        if isinstance(value, str) and value:
            return "__CONFIGURE_CREDENTIAL__"

    if isinstance(value, dict):

        if key == "workflowId":
            reference = value.get("value")

            if reference not in workflow_ids:
                raise ValueError("Unknown workflow dependency")

            return {
                "__rl": True,
                "mode": "list",
                "value": reference
            }

        if key in {"dataTableId", "tableId"}:
            table = value.get("cachedResultName") or value.get("value")

            if table not in TABLES:
                raise ValueError("Unknown data table reference")

            return {
                "__rl": True,
                "mode": "name",
                "value": table
            }

        header = str(value.get("name", "")).lower()

        sensitive_header = header in {
            "authorization", "x-api-key",
            "x-homeops-key", "api-key"
        }

        result = {}

        for k, v in value.items():

            if k in {"cachedResultUrl", "cachedResultName"}:
                continue

            if sensitive_header and k == "value":
                result[k] = "__CONFIGURE_CREDENTIAL__"
            else:
                result[k] = sanitize(v, k)

        return result

    if isinstance(value, list):
        return [sanitize(v, key) for v in value]

    if isinstance(value, str):

        if key == "workflowId" and value not in workflow_ids:
            raise ValueError("Unknown workflow dependency")

        return sanitize_text(value)

    return value


prepared = []

for workflow in selected:

    nodes = []

    for node in workflow.get("nodes", []):
        clean = {
            k: v
            for k, v in node.items()
            if k not in {"credentials", "webhookId"}
        }

        nodes.append(sanitize(clean))

    clean_workflow = {
        "id": workflow["id"],
        "name": workflow["name"],
        "active": False,
        "nodes": nodes,
        "connections": workflow["connections"],
        "settings": {
            k: v
            for k, v in workflow.get("settings", {}).items()
            if k in {"executionOrder", "timezone"}
        }
    }

    filename = re.sub(
        r'[^a-z0-9]+',
        '-',
        workflow["name"].lower()
    ).strip("-") + ".json"

    prepared.append((filename, clean_workflow))

args.output.mkdir(parents=True, exist_ok=False)

for filename, workflow in prepared:
    destination = args.output / filename

    destination.write_text(
        json.dumps(workflow, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8"
    )

    print(f"Prepared: {filename}")

print()
print(f"Sanitized workflows: {len(prepared)}")
print("Manual review is required before committing.")
