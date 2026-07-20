# 🕉️ Kumbh Sahayak – AI Voice Calling Assistant for Nashik Kumbh Mela

An intelligent AI-powered multilingual voice calling assistant designed to help pilgrims during the **Nashik Kumbh Mela**. Kumbh Sahayak provides real-time guidance, emergency support, navigation assistance, crowd information, and lost-and-found services through natural voice conversations.

---

## 📖 Overview

Kumbh Mela attracts millions of devotees, making navigation, crowd management, and emergency assistance challenging.

**Kumbh Sahayak** acts as a virtual assistant that visitors can call to receive instant information and support in **Hindi, Marathi, and English**, helping improve safety and accessibility throughout the event.

---

## ✨ Features

### 🗺️ Navigation Assistance
- Route guidance to temples and ghats
- Directions using nearby landmarks
- Alternate routes during heavy crowd conditions
- Parking guidance

### 🚨 Emergency Support
- Medical emergency assistance
- Police support
- Fire emergency guidance
- Crowd panic handling
- Human operator escalation

### 👨‍👩‍👧 Lost & Found
- Missing child reporting
- Missing elderly assistance
- Lost belongings reporting
- Police help center information

### 👥 Crowd Management
- Live crowd density updates
- Safer alternate routes
- Congestion alerts

### 🛕 Kumbh Information
- Temple information
- Shahi Snan schedule
- Event updates
- Ritual timings
- General visitor guidance

### 🌍 Multilingual Voice Support
- Hindi
- Marathi
- English

### 📍 Visitor Assistance
- Nearby toilets
- Drinking water locations
- Food stalls
- Medical camps
- Parking areas
- Resting zones

---

# 🧠 AI Capabilities

- Natural Voice Conversations
- Intent Recognition
- Speech-to-Text
- Text-to-Speech
- Language Detection
- Context-Aware Responses
- Emergency Detection
- Human Handoff Support

---

# 🛠️ Tech Stack

## Frontend
- Streamlit

## AI
- OpenAI GPT
- Whisper (Speech-to-Text)
- ElevenLabs / Deepgram (Text-to-Speech)

## Backend
- Python

## APIs
- Google Maps API
- Weather API
- Emergency Contact APIs

## Deployment
- Streamlit Cloud

---

# 📂 Project Structure

```
Kumbh-Sahayak/
│
├── app.py
├── requirements.txt
├── README.md
├── utils/
│   ├── speech.py
│   ├── llm.py
│   ├── maps.py
│   ├── emergency.py
│   └── helpers.py
│
├── assets/
│   ├── logo.png
│   └── screenshots/
│
├── prompts/
│   └── system_prompt.txt
│
├── data/
│   └── knowledge_base.json
│
└── .streamlit/
    └── secrets.toml
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/kumbh-sahayak.git
```

Go to the project directory

```bash
cd kumbh-sahayak
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# 🔑 Environment Variables

Create `.streamlit/secrets.toml`

```toml
OPENAI_API_KEY = "YOUR_OPENAI_KEY"

GOOGLE_MAPS_API_KEY = "YOUR_GOOGLE_MAPS_KEY"

WEATHER_API_KEY = "YOUR_WEATHER_API_KEY"

ELEVENLABS_API_KEY = "YOUR_ELEVENLABS_API_KEY"

DEEPGRAM_API_KEY = "YOUR_DEEPGRAM_API_KEY"
```

---

# 📞 Sample User Queries

### Navigation

- Where is Ramkund?
- How do I reach Trimbakeshwar Temple?
- Which gate is less crowded?

### Emergency

- I need an ambulance.
- Someone has fainted.
- I need police assistance.

### Lost & Found

- My child is missing.
- I lost my phone.
- I cannot find my family.

### Facilities

- Where is the nearest toilet?
- Where can I get drinking water?
- Where is the nearest medical camp?

### Event Information

- What is today's Shahi Snan timing?
- Which ghat is open now?
- Is there a crowd near Ramkund?

---

# 🔄 Call Flow

```
User Calls

↓

Language Detection

↓

Speech-to-Text

↓

Intent Recognition

↓

AI Response Generation

↓

Fetch Live Data (Maps / Weather / Crowd)

↓

Text-to-Speech

↓

Voice Response

↓

Emergency Detection

↓

Human Escalation (if required)
```

---

# 🎯 Objectives

- Improve visitor safety
- Reduce confusion during large gatherings
- Provide multilingual assistance
- Enable quick emergency response
- Enhance the Kumbh Mela experience

---

# 🚀 Future Enhancements

- Live GPS Navigation
- WhatsApp Integration
- Volunteer Dispatch System
- AI Crowd Prediction
- Drone Announcement Integration
- Offline Voice Support
- Video Call Assistance
- OCR for Signboards
- Push Notifications
- AI Analytics Dashboard

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

# 📜 License

This project is licensed under the MIT License.

---

# 👩‍💻 Author

**Ratnali Pawar**

Artificial Intelligence & Data Science Undergraduate

GitHub: https://github.com/yourusername

LinkedIn: https://linkedin.com/in/yourprofile

---

## 🌟 If you found this project useful, don't forget to ⭐ star the repository!
