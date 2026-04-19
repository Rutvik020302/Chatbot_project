from flask import Flask, render_template, request, jsonify
import pickle, json
import re

app = Flask(__name__)

# Load model
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Load intents
with open("intents.json") as file:
    data = json.load(file)


# 🔥 TEXT CLEANING FUNCTION (VERY IMPORTANT)
def clean_text(text):
    text = text.lower()

    # Remove special characters
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Normalize common variations
    text = text.replace("hii", "hi")
    text = text.replace("hiii", "hi")
    text = text.replace("heyy", "hey")

    return text


# 🔥 GET RESPONSE FUNCTION
def get_response(text):
    text = clean_text(text)   # ✅ APPLY CLEANING

    vec = vectorizer.transform([text])
    probs = model.predict_proba(vec)[0]

    confidence = max(probs)
    intent = model.classes_[probs.argmax()]

    # 🔍 DEBUG (Check in terminal)
    print("\nUser Input:", text)
    print("Predicted Intent:", intent)
    print("Confidence:", confidence)

    response = "Sorry, I didn’t understand."

    for i in data["intents"]:
        if i["tag"] == intent:
            response = i["responses"][0]
            break

    # 🔥 SMART FALLBACK
    if confidence < 0.2:
        response = "I’m not sure. Try asking about courses, fees, or duration."

    return response, round(confidence * 100, 2)


# 🏠 HOME
@app.route("/")
def home():
    return render_template("chat.html")


# 🤖 CHAT API
@app.route("/get", methods=["POST"])
def chatbot():
    user_msg = request.json["message"]

    reply, conf = get_response(user_msg)

    return jsonify({
        "reply": reply,
        "confidence": conf
    })


if __name__ == "__main__":
    app.run(debug=True)