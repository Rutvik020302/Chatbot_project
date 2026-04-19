import json
import pickle
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# 🔥 TEXT CLEANING FUNCTION
def clean_text(text):
    text = text.lower()

    # Remove special characters
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Normalize common variations
    text = text.replace("hii", "hi")
    text = text.replace("hiii", "hi")
    text = text.replace("heyy", "hey")

    return text


# 📥 Load data
with open("intents.json") as file:
    data = json.load(file)

texts = []
labels = []

# 🔁 Prepare dataset
for intent in data["intents"]:
    for pattern in intent["patterns"]:
        cleaned = clean_text(pattern)   # ✅ APPLY CLEANING
        texts.append(cleaned)
        labels.append(intent["tag"])

# 🔥 IMPROVED VECTORIZER
vectorizer = TfidfVectorizer(
    analyzer='char',       # character-based learning
    ngram_range=(2,4)      # big improvement
)

X = vectorizer.fit_transform(texts)

# 🤖 Train model
model = MultinomialNB()
model.fit(X, labels)

# 💾 Save model
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("✅ Model trained successfully with improved accuracy!")