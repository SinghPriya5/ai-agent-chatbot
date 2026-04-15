# 🤖 AI Agent Chatbot (Real + Demo Hybrid System)

An intelligent AI-powered chatbot that can understand user queries, search real-world services, and perform booking actions using APIs and automation.

---

## 🚀 Features

* 💬 **AI Chat** – Conversational assistant using LLM (OpenRouter)
* 🩺 **Doctor Search** – Real-time search using Google Places API (optional)
* ✈️ **Flight Search** – Flight data using Aviationstack / Amadeus (optional)
* 📅 **Doctor Booking** – Google Calendar integration (real) or Google Form fallback
* 👩‍🏫 **Teacher Suggestion** – Demo/static recommendation system
* 📝 **Booking System** – Stores booking data via Google Forms

---

## 🧠 Architecture

```
User → Streamlit UI → Agent (decision engine) → Tools → API / Form → Response
```

* **app.py** → UI (Streamlit)
* **agent.py** → Decision-making logic
* **tools.py** → API calls & booking actions
* **llm.py** → LLM integration

---

## ⚙️ Setup (Local)

### 1️⃣ Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

### 2️⃣ Environment variables (IMPORTANT)

Copy `.env.example`:

```bash
cp .env.example .env
```

Fill required values:

```env
OPENROUTER_API_KEY=your_llm_key
GOOGLE_PLACES_API_KEY=your_places_key
GOOGLE_FORM_URL=your_form_url
GOOGLE_SERVICE_ACCOUNT_FILE=service-account.json
GOOGLE_CALENDAR_ID=your_email@gmail.com
AMADEUS_CLIENT_ID=your_id
AMADEUS_CLIENT_SECRET=your_secret
```

⚠️ **Do NOT upload `.env` or secret files to GitHub**

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

---

## 🐳 Run with Docker

### Build image

```bash
docker build -t ai-agent-demo .
```

### Run container

```bash
docker run --rm -p 8501:8501 --env-file .env ai-agent-demo
```

---

## ☁️ Deployment (Example: Heroku)

1. Create a Heroku app
2. Add environment variables in dashboard
3. Deploy using GitHub or container

---

## 🔌 Optional Integrations

### ✈️ Amadeus (Flight Search)

* Sign up at Amadeus for Developers
* Set:

```bash
export AMADEUS_CLIENT_ID=your_id
export AMADEUS_CLIENT_SECRET=your_secret
```

---

### 📅 Google Calendar (Doctor Booking)

* Create Service Account in Google Cloud
* Download JSON key
* Share calendar with service account

```bash
export GOOGLE_SERVICE_ACCOUNT_FILE=/path/to/service-account.json
export GOOGLE_CALENDAR_ID=your_email@gmail.com
```

---

## ⚠️ Notes

* This is a **hybrid system**:

  * ✔ Uses real APIs where available
  * ✔ Uses simulated/demo data where APIs are not available

* Flight booking is **simulated** (real booking requires payment gateway + airline API)

* Google Forms are used as a **lightweight backend** to store booking data

---

## 📂 Project Files

* `Dockerfile` – Container setup
* `.dockerignore` – Ignore unnecessary files
* `.env.example` – Sample environment variables
* `Procfile` – Deployment helper (Heroku)

---

## 🎯 Future Improvements

* 🔹 Real payment integration (Razorpay/Stripe)
* 🔹 Full hospital booking API integration
* 🔹 Database (MongoDB / Firebase)
* 🔹 Smart natural language input (no structured input needed)

---

## 💼 Author

**Priya Singh**
Aspiring AI / ML Developer

---

## ⭐ Final Note

This project demonstrates how an **AI Agent can interact with real-world systems** using APIs, automation, and intelligent decision-making.

> “This is not just a chatbot — it is an AI agent capable of performing real-world tasks.”

---
