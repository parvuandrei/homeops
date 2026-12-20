import os
from urllib.parse import urlsplit
import json
import threading
import urllib.request

from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BASE = "http://127.0.0.1:5678/webhook"
KEY = Path(__file__).with_name("api-key").read_text().strip()

EXPECTED_ORIGINS = {
    "localhost:8088": "http://localhost:8088",
    "127.0.0.1:8088": "http://127.0.0.1:8088"
}

configured_origin = os.environ.get(
    "HOMEOPS_DASHBOARD_ORIGIN", ""
).strip().rstrip("/")

if configured_origin:
    parsed = urlsplit(configured_origin)

    if (
        parsed.scheme != "https"
        or not parsed.hostname
        or parsed.username
        or parsed.password
        or parsed.path
        or parsed.query
        or parsed.fragment
    ):
        raise ValueError("Invalid HOMEOPS_DASHBOARD_ORIGIN")

    EXPECTED_ORIGINS[parsed.netloc] = configured_origin

ALLOWED_HOSTS = set(EXPECTED_ORIGINS)

RUN_LOCK = threading.Lock()
ASK_LOCK = threading.Lock()

BUTTON_CODE = """
<style>
.homeops-run {
    background: #123b40;
    color: white;
    padding: 11px 18px;
    border: 0;
    border-radius: 7px;
    font-size: 14px;
    font-weight: 600;
    cursor: pointer;
    margin-top: 12px;
}
.homeops-run:hover:not(:disabled) {
    background: #205b61;
}
.homeops-run:disabled {
    opacity: 0.45;
    cursor: not-allowed;
}
#runStatus {
    font-size: 13px;
    margin-top: 8px;
    color: #60727c;
}
</style>

<script>
const button = document.createElement('button');
button.id = 'runHealthCheck';
button.className = 'homeops-run';
button.textContent = '▶ Run health check now';

const oldButton = document.querySelector('a.run-button');
if (oldButton) {
    oldButton.replaceWith(button);
} else {
    document.querySelector('header div').appendChild(button);
}

const status = document.createElement('div');
status.id = 'runStatus';
status.setAttribute('role', 'status');
button.after(status);

button.addEventListener('click', async () => {
    if (button.disabled) return;

    button.disabled = true;
    button.textContent = 'Running health check…';
    status.textContent = 'Monitoring infrastructure. Please wait.';

    try {
        const response = await fetch('/api/run-health-check', {
            method: 'POST',
            headers: {
                'X-HomeOps-Action': 'run'
            }
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message);
        }

        button.textContent = '✓ Health check completed';
        status.textContent = 'Refreshing dashboard…';

        setTimeout(() => window.location.reload(), 600);

    } catch (error) {
        status.textContent = error.message;
        button.disabled = false;
        button.textContent = '▶ Run health check now';
    }
});
</script>
"""

BUTTON_CODE += '\n<style>\n#copilotPanel {\n    margin-top: 16px;\n    margin-bottom: 16px;\n}\n#copilotQuestion {\n    width: 100%;\n    padding: 12px;\n    border: 1px solid #dce7e7;\n    border-radius: 7px;\n    font: inherit;\n    resize: vertical;\n    min-height: 80px;\n}\n#copilotForm {\n    padding: 15px;\n}\n#copilotAnswer {\n    padding: 15px;\n    white-space: pre-wrap;\n    overflow-wrap: anywhere;\n    line-height: 1.6;\n    background: #f3f7f7;\n    border-radius: 8px;\n    margin: 0 15px 15px;\n}\n#copilotStatus {\n    color: #60727c;\n    font-size: 13px;\n    margin-top: 8px;\n}\n</style>\n\n<script>\n(() => {\n    const panel = document.createElement(\'details\');\n    panel.className = \'panel\';\n    panel.id = \'copilotPanel\';\n\n    panel.innerHTML = `\n        <summary>✦ AI Infrastructure Copilot</summary>\n        <form id="copilotForm">\n            <label for="copilotQuestion">\n                Ask about infrastructure health, incidents\n                or operational performance.\n            </label>\n            <textarea id="copilotQuestion"\n                maxlength="600"\n                required\n                placeholder="What should I investigate first?">\n            </textarea>\n            <button type="submit"\n                id="copilotAsk"\n                class="homeops-run">\n                Ask HomeOps\n            </button>\n            <div id="copilotStatus" role="status"></div>\n        </form>\n        <div id="copilotAnswer" hidden></div>\n    `;\n\n    document.querySelector(\'.hero\').after(panel);\n\n    const form = panel.querySelector(\'#copilotForm\');\n    const question = panel.querySelector(\'#copilotQuestion\');\n    const ask = panel.querySelector(\'#copilotAsk\');\n    const status = panel.querySelector(\'#copilotStatus\');\n    const answer = panel.querySelector(\'#copilotAnswer\');\n\n    question.value = \'\';\n\n    form.addEventListener(\'submit\', async event => {\n        event.preventDefault();\n\n        if (ask.disabled || !question.value.trim()) return;\n\n        ask.disabled = true;\n        ask.textContent = \'Analyzing…\';\n        status.textContent = \'Retrieving infrastructure evidence.\';\n        answer.hidden = true;\n\n        try {\n            const response = await fetch(\'/api/copilot\', {\n                method: \'POST\',\n                headers: {\n                    \'Content-Type\': \'application/json\',\n                    \'X-HomeOps-Action\': \'ask\'\n                },\n                body: JSON.stringify({\n                    question: question.value.trim()\n                })\n            });\n\n            const data = await response.json();\n\n            if (!response.ok) {\n                throw new Error(data.message);\n            }\n\n            answer.textContent = data.answer;\n            answer.hidden = false;\n            status.textContent = \'Analysis complete.\';\n\n        } catch (error) {\n            status.textContent = error.message;\n\n        } finally {\n            ask.disabled = false;\n            ask.textContent = \'Ask HomeOps\';\n        }\n    });\n})();\n</script>\n'

def request_n8n(path, method="GET"):
    request = urllib.request.Request(
        BASE + path,
        headers={"X-HomeOps-Key": KEY},
        method=method
    )

    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


class DashboardHandler(BaseHTTPRequestHandler):

    def send_content(self, code, body, content_type):
        data = body.encode("utf-8")

        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()

        self.wfile.write(data)

    def send_json(self, code, result):
        self.send_content(
            code,
            json.dumps(result),
            "application/json"
        )

    def do_GET(self):
        if self.headers.get("Host") not in ALLOWED_HOSTS:
            self.send_error(403)
            return

        if self.path != "/":
            self.send_error(404)
            return

        try:
            raw = request_n8n("/homeops-insights-data")
            dashboard = json.loads(raw)["html"]

            if "</body>" not in dashboard:
                raise ValueError("Invalid dashboard HTML")

            dashboard = dashboard.replace(
                "</body>",
                BUTTON_CODE + "</body>",
                1
            )

            self.send_content(
                200,
                dashboard,
                "text/html; charset=utf-8"
            )

        except Exception:
            self.send_error(502, "Dashboard unavailable")


    def handle_copilot(self):
        host = self.headers.get("Host", "")

        if (
            host not in ALLOWED_HOSTS
            or self.headers.get("Origin") != EXPECTED_ORIGINS.get(host)
            or self.headers.get("X-HomeOps-Action") != "ask"
        ):
            self.send_json(403, {"message": "Access denied."})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))

            if not 0 < length <= 4096:
                raise ValueError("Invalid request size")

            body = json.loads(self.rfile.read(length))
            question = body["question"]

            if not isinstance(question, str):
                raise ValueError("Invalid question")

            question = question.strip()

            if not 0 < len(question) <= 600:
                raise ValueError("Invalid question length")

        except Exception:
            self.send_json(400, {
                "message": "Enter a valid question of up to 600 characters."
            })
            return

        if not ASK_LOCK.acquire(blocking=False):
            self.send_json(409, {
                "message": "The Copilot is already processing a question."
            })
            return

        try:
            request = urllib.request.Request(
                BASE + "/homeops-copilot",
                data=json.dumps({
                    "question": question
                }).encode("utf-8"),
                headers={
                    "X-HomeOps-Key": KEY,
                    "Content-Type": "application/json"
                },
                method="POST"
            )

            with urllib.request.urlopen(request, timeout=120) as response:
                result = json.loads(response.read())

            answer = result.get("output")

            if not isinstance(answer, str) or not answer.strip():
                raise ValueError("Empty Copilot response")

            self.send_json(200, {"answer": answer})

        except Exception:
            self.send_json(502, {
                "message": "Copilot unavailable. Check the n8n execution log."
            })

        finally:
            ASK_LOCK.release()

    def do_POST(self):
        if self.path == "/api/copilot":
            self.handle_copilot()
            return

        host = self.headers.get("Host", "")

        if (
            host not in ALLOWED_HOSTS
            or self.headers.get("Origin") != EXPECTED_ORIGINS.get(host)
            or self.headers.get("X-HomeOps-Action") != "run"
        ):
            self.send_error(403)
            return

        if self.path != "/api/run-health-check":
            self.send_error(404)
            return

        if not RUN_LOCK.acquire(blocking=False):
            self.send_json(409, {
                "message": "A dashboard health check is already running."
            })
            return

        try:
            request_n8n("/homeops-run-now-api", "POST")

            self.send_json(200, {
                "status": "COMPLETED"
            })

        except Exception:
            self.send_json(502, {
                "message": (
                    "Health check could not be confirmed. "
                    "Check n8n executions before retrying."
                )
            })

        finally:
            RUN_LOCK.release()


print("HomeOps Dashboard running on port 8088", flush=True)

ThreadingHTTPServer(
    ("127.0.0.1", 8088),
    DashboardHandler
).serve_forever()
