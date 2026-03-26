import streamlit as st
import requests

# Page setup
st.set_page_config(page_title="AI Summarizer", page_icon="🧠")

# Hugging Face model API
API_URL = "https://router.huggingface.co/hf-inference/models/sshleifer/distilbart-cnn-12-6"

# Function to call the API
def summarize_text(text, api_key):

    headers = {"Authorization": "Bearer " + api_key}

    data = {
        "inputs": text
    }

    response = requests.post(API_URL, headers=headers, json=data)

    return response


# App title
st.title("🧠 AI Text Summarizer")

# API key input
api_key = st.text_input("Enter Hugging Face API Key", type="password")

# Text input
user_text = st.text_area("Paste your text here")

# Button
if st.button("Summarize"):

    if api_key == "":
        st.error("Please enter your API key")

    elif user_text == "":
        st.warning("Please enter some text")

    else:

        with st.spinner("Generating summary..."):

            response = summarize_text(user_text, api_key)

            if response.status_code == 200:

                result = response.json()

                summary = result[0]["summary_text"]

                st.subheader("Summary")
                st.write(summary)

            else:
                st.error("Something went wrong with the API")