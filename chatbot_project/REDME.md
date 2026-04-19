# 🤖 AI Chatbot using NLP & Machine Learning

## 📌 Project Overview

This project is an **AI-based Chatbot** built using **Natural Language Processing (NLP)** and **Machine Learning**.
The chatbot can understand user queries and respond intelligently based on trained data.

It is a **domain-specific chatbot** designed to answer queries related to an institute (courses, fees, duration, etc.).

---

## 🎯 Features

* 💬 Interactive Chat Interface
* 🧠 Machine Learning based Intent Detection
* 🔍 NLP Text Processing
* 📊 Confidence-based Prediction
* 🔊 Voice Output (Text-to-Speech)
* 🎨 Modern UI (ChatGPT-like design)
* ⚡ Fast Response using Pre-trained Model

---

## 🧠 How It Works

1. User enters a message
2. Text is cleaned and processed
3. Converted into numerical format using TF-IDF
4. Machine Learning model predicts intent
5. Chatbot returns appropriate response

---

## 🛠 Tech Stack Used

### 👨‍💻 Backend

* Python
* Flask (Web Framework)

### 🤖 Machine Learning

* Scikit-learn (Naive Bayes Model)
* TF-IDF Vectorizer

### 🧠 NLP

* Text Preprocessing (Cleaning, Lowercasing, Normalization)

### 🌐 Frontend

* HTML
* CSS (Modern UI Design)
* JavaScript (Chat functionality)

### 🔊 Additional

* SpeechSynthesis API (Voice Output)

---

## 📂 Project Structure

```
chatbot_project/
│
├── app.py                 # Flask backend
├── train_model.py         # Model training
├── intents.json           # Dataset
├── model.pkl              # Trained ML model
├── vectorizer.pkl         # TF-IDF model
│
├── templates/
│   └── chat.html          # UI
│
├── static/
│   ├── style.css          # Styling
│   └── script.js          # Chat logic
```

---

## ⚙️ Installation & Setup

### Step 1: Install dependencies

```
pip install flask scikit-learn
```

---

### Step 2: Train the model

```
python train_model.py
```

---

### Step 3: Run the application

```
python app.py
```

---

### Step 4: Open in browser

```
http://127.0.0.1:5000
```

---

## 📊 Machine Learning Model

* Algorithm: **Naive Bayes**
* Feature Extraction: **TF-IDF (Term Frequency - Inverse Document Frequency)**
* Training Data: Custom dataset (`intents.json`)

---

## 🔍 Example Inputs

* "Hi"
* "What courses do you offer?"
* "What is the fees?"
* "Course duration?"

---

## 📈 Future Improvements

* Voice Input (Speech Recognition)
* Integration with APIs
* More advanced NLP models
* Chat history storage
* Multi-language support

---

## 🎤 Conclusion

This project demonstrates how **Machine Learning + NLP** can be used to build an intelligent chatbot system capable of understanding and responding to user queries effectively.

---
