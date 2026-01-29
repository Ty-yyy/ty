from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)
CEREBRAS_KEY = os.environ.get("csk-km3fntppejhrp3tcetyd4ckwehyxcc4e4yrprv6y3368d43p")
CEREBRAS_API_URL = "https://api.cerebras.net/ask"

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question")
    if not question:
        return jsonify({"error": "Missing question"}), 400
    try:
        resp = requests.post(
            CEREBRAS_API_URL,
            json={"question": question},
            headers={"Authorization": f"Bearer {CEREBRAS_KEY}"}
        )
        answer = resp.json().get("answer", "No answer from AI")
        return jsonify({"answer": answer})
    except Exception as e:
        return jsonify({"answer": f"AI call failed: {e}"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
