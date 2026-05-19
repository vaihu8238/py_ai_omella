from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_input = request.json["message"]

    payload = {
        "model": "tinyllama",
        "prompt": user_input,
        "stream": False,
        "options": {
            "num_predict": 80
        }
    }

    response = requests.post(OLLAMA_URL, json=payload)
    answer = response.json()["response"]

    return jsonify({"response": answer})

if __name__ == "__main__":
    app.run(debug=True)