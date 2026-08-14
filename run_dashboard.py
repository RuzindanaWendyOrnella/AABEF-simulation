"""Simple launcher for the IDrobe web dashboard."""

import sys
sys.path.insert(0, r'C:\agentic_idrobe')

from idrobe_agent.web_ui import run_server

if __name__ == "__main__":
    run_server(host="127.0.0.1", port=5000, debug=False)
