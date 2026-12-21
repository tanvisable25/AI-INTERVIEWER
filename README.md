# 🎯 AI Interviewer – AI-Powered Mock Interview Platform

An AI-powered interview practice platform designed to help candidates prepare for job interviews through personalized, interactive, and realistic interview experiences.

The application analyzes a candidate's uploaded resume, generates relevant interview questions, and provides an AI interviewer experience with video interaction.

## 🚀 Project Overview

Traditional interview preparation often requires finding an interviewer, preparing questions, and practicing manually.

AI Interviewer aims to make this process easier by combining Large Language Models (LLMs), resume-based question generation, and AI-powered video interaction into one platform.

Users can upload their resume, select their professional role, and practice answering interview questions in an interactive interview environment.

## ✨ Key Features

### 1. Resume-Based Interview Preparation
- Upload your resume in PDF format.
- Extract relevant professional information from the resume.
- Generate interview questions based on skills, experience, and projects.
- Create a more personalized interview preparation experience.

### 2. AI Interview Question Generation
- Uses Groq-powered LLM inference to generate interview questions.
- Generates questions based on the candidate's selected job role.
- Supports role-specific interview preparation.
- Provides a structured interview experience.

### 3. AI Interviewer – Priya
- Provides an AI interviewer experience.
- Uses Beyond Presence integration for AI avatar interaction.
- Designed to make interview practice more engaging and realistic.

### 4. Video Interview Experience
- Supports an interactive video-based interview mode.
- Integrates an AI avatar for interviewer interaction.
- Helps candidates practice in a more realistic interview environment.

### 5. Interview Evaluation
- Includes interview question scoring and evaluation logic.
- Helps candidates review their interview performance.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web application interface |
| Groq API | AI-powered question generation |
| Beyond Presence API | AI interviewer avatar integration |
| LLMs | Natural language processing and question generation |
| PyPDF / PDF processing | Resume input and text extraction |
| Requests | API communication |
| HTML & CSS | Interface customization, where used |

## 🏗️ Project Structure

```text
AI-INTERVIEWER/
│
├── ai-interviewer/
│   ├── app.py
│   ├── ai_helpers.py
│   ├── avatar.py
│   ├── utils.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── .gitignore
│   │
│   └── .streamlit/
│       └── config.toml
│
├── .gitignore
├── README.md
└── prd.md
```

*The structure above is illustrative. Your actual repository may contain additional files.*

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or a compatible version
- Git
- Groq API key
- Beyond Presence API credentials

### Step 1: Clone the repository

```bash
git clone https://github.com/tanvisable25/AI-INTERVIEWER.git
```

### Step 2: Navigate to the application folder

```bash
cd AI-INTERVIEWER/ai-interviewer
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure API keys

Create a `.env` file inside the `ai-interviewer` folder using `.env.example` as a reference.

Add your own credentials using the variable names expected by the application.

**Never upload your `.env` file or expose API credentials in the source code.**

### Step 6: Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## ☁️ Deployment

The application can be deployed using Streamlit Community Cloud.

1. Push the project to GitHub.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub account.
4. Select the `AI-INTERVIEWER` repository.
5. Set the main application file path to:

   `ai-interviewer/app.py`

6. Add your required API credentials under the app's Secrets settings.
7. Deploy the application.

Keep API credentials in the hosting platform's secrets manager, not in GitHub.

## 🔐 Security

- API credentials should be stored in environment variables or secure secrets.
- `.env` files must not be committed to GitHub.
- Never expose private API keys in screenshots, source code, or public repositories.
- Follow the usage limits and terms of the integrated API providers.

## 🎯 Project Objective

The objective of this project is to make interview preparation more accessible and interactive by combining AI-powered question generation, resume-based personalization, and AI avatar technology.


---

*Developed using Python, Streamlit, and AI-assisted development in Visual Studio Code.*

