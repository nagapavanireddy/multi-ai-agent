from flask import Flask, jsonify, request
from flask_cors import CORS
import requests, json, os

app = Flask(__name__)
CORS(app)

CONFIG_PATH = os.path.join(os.path.dirname(__file__), 'config.json')
with open(CONFIG_PATH) as f:
    AGENTS = json.load(f)

@app.route('/api/<agent_name>', methods=['POST'])
def proxy(agent_name):
    if agent_name not in AGENTS:
        return jsonify({'error':'unknown agent'}), 404
    endpoint = AGENTS[agent_name]
    try:
        resp = requests.post(endpoint, json=request.get_json(), timeout=10)
        return jsonify(resp.json())
    except Exception as e:
        return jsonify({'error': 'failed to reach agent', 'detail': str(e)}), 502

if __name__ == '__main__':
    app.run(port=5050, debug=True)