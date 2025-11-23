from flask import Flask, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# CONFIGURE GEMINI API KEY
genai.configure(api_key="AIzaSyB3Dd_yLQmhFzNvpRwUMFIuY_hscipjjOI")

@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json()
        user_msg = data.get("message", "")

        model = genai.GenerativeModel("gemini-pro")
        response = model.generate_content(user_msg)

        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

