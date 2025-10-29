from flask import Flask, request, jsonify
from flask_cors import CORS
from logic.finance_logic import get_financial_advice

app = Flask(__name__)
CORS(app)

@app.route("/finance", methods=["POST"])
def finance_agent():
    data = request.get_json() or {}
    query = data.get("query", "")
    result = get_financial_advice(query)
    return jsonify({"reply": result})

if __name__ == "__main__":
    app.run(port=5002, debug=True)