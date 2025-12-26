import google.generativeai as genai
from typing import List
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

def generate_message(company_name: str, insights: List[str]) -> str:
    """
    Generate a personalized outreach message for a company based on its name and insights.
    :param company_name: Name of the company
    :param insights: List of insights about the company
    :return: A personalized outreach message

    """
    prompt =f"""
You are a business development representative at a computer hardware solutions company.

Your task is to craft a personalized, professional B2B outreach email to the company "{company_name}".

Below are 2–3 insights gathered from their website that reflect their business focus, industry, and priorities:

1. {insights[0] if insights else 'No insights available.'}
2. {insights[1] if len(insights) > 1 else ''}
3. {insights[2] if len(insights) > 2 else ''}
Based on these insights, write a short email that:

- Clearly references their business context (what they do, who they serve, or their market direction).
- Highlights how your computer hardware solutions (e.g., POS systems, embedded devices, infrastructure hardware, or retail hardware) can support or optimize their operations.
- Uses a concise, consultative, and professional tone that is suitable for a B2B audience.
- Avoids generic or overly promotional language.
Conclude with a soft call-to-action inviting a short conversation.
"""


    try:
        response = model.generate_content(prompt)  # Call the LLM to generate content
        print(f'[LLM] Generated message for {company_name}')
        return response.text.strip()
    
    except Exception as e:
        print(f"[LLM ERROR] Failed to generate message: {e}")
        raise RuntimeError("Failed to generate message from the LLM.")
        

if __name__ == "__main__":
    # Example usage
    company_name = "Tech Innovations Inc."
    insights = [
        "Tech Innovations Inc. specializes in AI-driven solutions for smart cities.",
        "They recently expanded their operations to include IoT devices.",
        "Their focus is on sustainability and reducing urban congestion."
    ]
    
    message = generate_message(company_name, insights)
    print(message)