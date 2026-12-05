
# 🎓 AI Student Assistant

An AI-powered academic assistant designed to help students learn smarter, understand difficult concepts, and manage their studies efficiently.

## ✨ Features

- 💬 **AI Chatbot:** Ask academic questions and receive AI-generated answers.
- 📝 **Notes Summarizer:** Convert lengthy study notes into simple summaries.
- ❓ **Quiz Generator:** Generate multiple-choice questions for practice.
- 📅 **Study Planner:** Create personalized study timetables.
- 💡 **Doubt Solver:** Understand difficult concepts through simple explanations.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini AI
- Google GenAI SDK
- Python Dotenv

## 📁 Project Structure

```text
AI-Student-Assistant/
│
├── agent.py
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd AI-Student-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Gemini API key

Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace `your_gemini_api_key` with your own Gemini API key.

### 7. Run the application

```bash
streamlit run app.py
```

## 🔐 Security

The Gemini API key is stored in a local `.env` file and should never be uploaded to GitHub.

## 🎯 Project Objective

The objective of this project is to develop an AI-powered learning assistant that supports students with academic questions, study materials, practice quizzes, and study planning.

## 👩‍💻 Developed With

Python, Streamlit and Google Gemini AI.
