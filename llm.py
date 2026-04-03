import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_text(text):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a sentiment analyzer."},
                {"role": "user", "content": f"Analyze sentiment and summarize: {text}"}
            ],
            max_tokens=100
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"