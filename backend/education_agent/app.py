from flask import Flask, request, jsonify
from flask_cors import CORS
from logic.education_logic import get_learning_tip

app = Flask(__name__)
CORS(app)

@app.route("/education", methods=["POST"])
def education_agent():
    data = request.get_json() or {}
    query = data.get("query", "")
    result = get_learning_tip(query)
    return jsonify({"reply": result})

if __name__ == "__main__":
    app.run(port=5001, debug=True)