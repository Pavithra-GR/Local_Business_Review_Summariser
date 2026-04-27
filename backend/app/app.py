
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from flask import Flask, request, jsonify
from flask_cors import CORS
from agent.agent import review_pipeline
from pipeline.data_loader import list_businesses

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({"status": "API Running", "endpoints": ["/analyze", "/businesses"]})


@app.route("/businesses", methods=["GET"])
def businesses():
   
    return jsonify({"businesses": list_businesses()})


@app.route("/analyze", methods=["POST"])
def analyze():
    data  = request.get_json(silent=True) or {}
    query = data.get("query", "").strip()

    if not query:
        return jsonify({"error": "Query is required. Send: {\"query\": \"your question\"}"}), 400

    result = review_pipeline(query)
    return jsonify({"query": query, "result": result})


if __name__ == "__main__":
    print("\n  Local Business Review Summariser API")
    print("  =====================================")
    print("  POST /analyze    { \"query\": \"How is K Soul Chicken?\" }")
    print("  GET  /businesses — list all available businesses\n")
    app.run(debug=True, port=5000)
