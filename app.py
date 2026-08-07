import os
import requests
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder="static")
CORS(app)

RETELL_API_KEY = os.environ.get("RETELL_API_KEY")
RETELL_AGENT_ID = os.environ.get("RETELL_AGENT_ID", "agent_ccfb4e9f65689cb884b8f9a080")

RETELL_CREATE_WEB_CALL_URL = "https://api.retellai.com/v2/create-web-call"


@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/create-web-call", methods=["POST"])
def create_web_call():
    if not RETELL_API_KEY:
        return jsonify({"error": "Server misconfigured: missing Retell API key"}), 500

    try:
        resp = requests.post(
            RETELL_CREATE_WEB_CALL_URL,
            headers={
                "Authorization": f"Bearer {RETELL_API_KEY}",
                "Content-Type": "application/json",
            },
            json={"agent_id": RETELL_AGENT_ID},
            timeout=15,
        )
        resp.raise_for_status()
        data = resp.json()
        return jsonify({"access_token": data.get("access_token")})
    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
