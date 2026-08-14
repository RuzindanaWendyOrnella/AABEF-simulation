"""Lightweight Flask web UI for IDrobe agent demo and provenance dashboard."""

from flask import Flask, jsonify, render_template_string
import json
import os
from datetime import datetime


app = Flask(__name__)


def load_audit_log(log_path: str) -> list:
    """Load audit log from JSONL file."""
    entries = []
    if not os.path.exists(log_path):
        return entries
    try:
        with open(log_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    entries.append(json.loads(line))
    except Exception as e:
        print(f"Error loading audit: {e}")
    return entries


def load_provenance_log(log_path: str) -> list:
    """Load provenance log from JSONL file."""
    entries = []
    if not os.path.exists(log_path):
        return entries
    try:
        with open(log_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    entries.append(json.loads(line))
    except Exception as e:
        print(f"Error loading provenance: {e}")
    return entries


@app.route("/")
def dashboard():
    """Render a simple HTML dashboard."""
    return render_template_string(DASHBOARD_HTML)


@app.route("/api/audit")
def api_audit():
    """Return audit log as JSON."""
    log_path = os.path.join(os.getcwd(), "logs", "audit.jsonl")
    entries = load_audit_log(log_path)
    return jsonify({"audit": entries, "count": len(entries)})


@app.route("/api/provenance")
def api_provenance():
    """Return provenance log as JSON."""
    log_path = os.path.join(os.getcwd(), "logs", "provenance.jsonl")
    entries = load_provenance_log(log_path)
    return jsonify({"provenance": entries, "count": len(entries)})


@app.route("/api/status")
def api_status():
    """Return current agent status."""
    return jsonify({
        "name": "IDrobe Agent",
        "status": "running",
        "timestamp": datetime.utcnow().isoformat() + "Z",
    })


DASHBOARD_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>IDrobe Autonomous Agent Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }
        .container { max-width: 1200px; margin: 0 auto; }
        h1 { color: #333; }
        .panel { background: white; padding: 20px; margin: 10px 0; border-radius: 5px; box-shadow: 0 2px 4px #ccc; }
        .panel h2 { margin-top: 0; color: #555; }
        .log-entry { padding: 10px; background: #f9f9f9; margin: 5px 0; border-left: 3px solid #007bff; }
        .api-button { padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 3px; cursor: pointer; margin: 5px; }
        .api-button:hover { background: #0056b3; }
        #content { max-height: 500px; overflow-y: auto; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🤖 IDrobe Autonomous Agent Dashboard</h1>
        <div class="panel">
            <h2>Agent Status</h2>
            <div id="status">Loading...</div>
        </div>
        <div class="panel">
            <h2>Audit Log</h2>
            <button class="api-button" onclick="loadAudit()">Refresh Audit</button>
            <button class="api-button" onclick="clearContent('audit-content')">Clear</button>
            <div id="audit-content" class="log-entry">Loading audit logs...</div>
        </div>
        <div class="panel">
            <h2>Provenance Log</h2>
            <button class="api-button" onclick="loadProvenance()">Refresh Provenance</button>
            <button class="api-button" onclick="clearContent('provenance-content')">Clear</button>
            <div id="provenance-content" class="log-entry">Loading provenance logs...</div>
        </div>
    </div>

    <script>
        function loadStatus() {
            fetch('/api/status')
                .then(r => r.json())
                .then(data => {
                    document.getElementById('status').innerHTML = 
                        `<strong>Name:</strong> ${data.name}<br/><strong>Status:</strong> ${data.status}<br/><strong>Time:</strong> ${data.timestamp}`;
                })
                .catch(e => console.error(e));
        }

        function loadAudit() {
            fetch('/api/audit')
                .then(r => r.json())
                .then(data => {
                    let html = `<strong>Total entries: ${data.count}</strong><br/>`;
                    data.audit.slice(-20).reverse().forEach(entry => {
                        html += `<div class="log-entry"><strong>${entry.timestamp}</strong> - ${JSON.stringify(entry, null, 2)}</div>`;
                    });
                    document.getElementById('audit-content').innerHTML = html;
                })
                .catch(e => console.error(e));
        }

        function loadProvenance() {
            fetch('/api/provenance')
                .then(r => r.json())
                .then(data => {
                    let html = `<strong>Total items: ${data.count}</strong><br/>`;
                    data.provenance.slice(-10).reverse().forEach(entry => {
                        html += `<div class="log-entry"><strong>${entry.item_id}</strong> (${entry.action})<br/>${JSON.stringify(entry, null, 2)}</div>`;
                    });
                    document.getElementById('provenance-content').innerHTML = html;
                })
                .catch(e => console.error(e));
        }

        function clearContent(id) {
            document.getElementById(id).innerHTML = '';
        }

        // Load on startup
        loadStatus();
        loadAudit();
        loadProvenance();
        setInterval(loadStatus, 5000);
    </script>
</body>
</html>
"""


def run_server(host: str = "127.0.0.1", port: int = 5000, debug: bool = False):
    """Run the Flask development server."""
    print(f"Starting IDrobe dashboard at http://{host}:{port}")
    app.run(host=host, port=port, debug=debug)


if __name__ == "__main__":
    run_server(debug=True)
