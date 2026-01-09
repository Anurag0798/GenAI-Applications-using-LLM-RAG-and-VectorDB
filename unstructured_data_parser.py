import requests

EURI_API_KEY = "Your-Euri-API-key"
EURI_API_URL = "https://api.euron.one/api/v1/euri/alpha/chat/completions"
MODEL = "gpt-4.1-nano"

def build_prompt(text):
    return f"""
        You are an intelligent information extractor. Extract the key entities from the following text and return them in structured JSON format.

        Text:
        \"\"\"{text}\"\"\"

        Extract the following fields if present:
        - Full Name
        - Email
        - Phone Number
        - Date
        - Address
        - Company
        - Designation
        - Skills
        - Education
        - Experience
        - Any other useful metadata

        Respond in clean JSON format only.
    """

def extract_info(text):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {EURI_API_KEY}"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are a professional key information extractor."},
            {"role": "user", "content": build_prompt(text)}
        ],
        "max_tokens": 1000,
        "temperature": 0.3
    }

    response = requests.post(EURI_API_URL, headers=headers, json=payload)

    if response.status_code == 200:
        data = response.json()
        try:
            result = data['choices'][0]['message']['content']
            print("Extracted Information:")
            print(result)
        except Exception as e:
            print("Error extracting response:", e)
    else:
        print(f"Request failed with status {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    unstructured_text = """
        Hello, my name is Anurag Singh. I completed my B.Tech in Computer Science Engineering from SRM Institute of Science and Technology in 2021.
        I have ~2 years of experience working at Infosys Ltd. as an Associate Data Scientist. You can contact me at anurag.singh.071298@gmail.com
        or call me at +353-892694301. I specialize in AI/ML, Python, FastAPI, and GenAI-based projects.
    """
    
    extract_info(unstructured_text)