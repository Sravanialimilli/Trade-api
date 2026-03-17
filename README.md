# Trade Opportunities API

## 📌 Overview
This project is a FastAPI-based service that analyzes market data and provides trade opportunity insights for specific sectors in India.

## 🚀 Features
- FastAPI backend with async support
- Gemini AI integration for analysis
- News data collection using API
- Authentication using API key
- Rate limiting for security
- Markdown report generation

## 📡 Endpoint

GET /analyze/{sector}

### Example:
GET /analyze/technology

Headers:
api_key: mysecretkey

## 🧠 Workflow
1. Accept sector name
2. Fetch news data
3. Analyze using Gemini API
4. Generate markdown report

## 🔒 Security
- API key authentication
- Rate limiting (5 requests/min)

## ⚙️ Setup

```bash
pip install -r requirements.txt
uvicorn main:app --reload