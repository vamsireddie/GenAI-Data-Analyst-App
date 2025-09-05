import openai
import json
import os

def get_llm_insights(df):
    summary = df.describe(include='all').to_string()
    prompt = f"Given the following data summary, provide key insights and trends:\n{summary}"

    # Load API key from src/common.json
    try:
        with open(os.path.join(os.path.dirname(__file__), "common.json")) as f:
            key_data = json.load(f)
        api_key = key_data["OPENAI_API_KEY"]
        if not api_key or api_key.strip() == "":
            return "Error: OpenAI API key is missing or empty in common.json. Please provide a valid key."
    except Exception as e:
        return f"Error loading API key from common.json: {e}"

    try:
        client = openai.OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error fetching insights from OpenAI: {e}"


def chat_with_data(df, question):
    summary = df.describe(include='all').to_string()
    prompt = f"You are a helpful data analyst. Here is a summary of the data:\n{summary}\n\nUser question: {question}\nAnswer in detail."

    try:
        with open(os.path.join(os.path.dirname(__file__), "common.json")) as f:
            key_data = json.load(f)
        api_key = key_data["OPENAI_API_KEY"]
        if not api_key or api_key.strip() == "":
            return "Error: OpenAI API key is missing or empty in common.json. Please provide a valid key."
    except Exception as e:
        return f"Error loading API key from common.json: {e}"

    try:
        client = openai.OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error fetching chat answer from OpenAI: {e}"
