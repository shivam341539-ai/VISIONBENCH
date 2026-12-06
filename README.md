# 🔬 VISIOBENCH — Visual Intelligence Benchmarking System

**VISIOBENCH** is an AI-powered visual intelligence evaluation platform designed to test how accurately multimodal AI models understand charts and visual data.

## 🚀 Features
- Generates synthetic charts with random datasets.
- Creates visual reasoning questions.
- Maintains verified ground-truth answers.
- Uses Google's Gemini AI for visual analysis.
- Evaluates AI responses against verified answers.
- Displays evaluation results through an interactive Streamlit dashboard.

## 🛠️ Tech Stack
- Python
- Streamlit
- Matplotlib
- Google Gemini API
- Pillow
- Pandas

## ▶️ Run Locally

Install dependencies:

```bash
pip install streamlit matplotlib pillow pandas python-dotenv google-genai
```

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key
```

Run the application:

```bash
streamlit run app.py
```

## 🎯 Objective
To benchmark visual reasoning capabilities of AI models using synthetic visual challenges and independently verified answers.

**Project:** VISIOBENCH  
**Category:** Multimodal AI Evaluation
