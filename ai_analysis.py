import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-pro")

def analyze_data(sector, data):
    prompt = f"""
    Analyze the following news for the sector: {sector}

    News:
    {data}

    Generate a structured markdown report with:
    - Trends
    - Insights
    - Trade Opportunities
    - Risks
    """

    response = model.generate_content(prompt)

    return response.text