import streamlit as st
import requests
import re
import json

EURI_API_KEY = "Your-Euri-API-key"
EURI_API_URL = "https://api.euron.one/api/v1/euri/alpha/chat/completions"
MODEL = "gemini-2.0-flash-001"

def build_sentiment_prompt(text):
    return f"""
        You are a professional sentiment analysis system. Analyze the following text and classify its sentiment as one of the following:
        - Positive
        - Negative
        - Neutral
        - Political

        Also, explain the reasoning briefly.

        Text:
        \"\"\"{text}\"\"\"

        Respond strictly in the following JSON format:
        {{
             "Sentiment": "...",
             "Reason": "..."
        }}
    """

def get_sentiment_analysis(text):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {EURI_API_KEY}"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are a professional sentiment analysis bot."},
            {"role": "user", "content": build_sentiment_prompt(text)}
        ],
        "max_tokens": 500,
        "temperature": 0.3
    }

    response = requests.post(EURI_API_URL, headers=headers, json=payload)

    if response.status_code == 200:
        try:
            raw_result = response.json()["choices"][0]["message"]["content"]
            cleaned = re.sub(r"```json|```", "", raw_result).strip()
            
            return json.loads(cleaned)
            
        except Exception as e:
            return f"Error: {raw_result}"
    else:
        return f"Failed: {response.status_code} - {response.text}"

st.set_page_config(page_title="Sentiment Analysis Dashboard", layout="centered")
st.title("Real-Time Sentiment Analyzer")
st.markdown("Enter any text and get real-time sentiment analysis.")

text_input = st.text_area("Enter your text here:")

if st.button("Analyze Sentiment"):
    if text_input.strip():
        with st.spinner("Analyzing..."):
            result = get_sentiment_analysis(text_input)
            st.success("Analysis Complete")
            st.json(result)
    else:
        st.warning("Please enter some text.")