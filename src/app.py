import streamlit as st
import pandas as pd
from data_processing import clean_data
from llm_insights import get_llm_insights, chat_with_data
from visualization import plot_data
import os
import logging

# Setup logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

# Entry point for the GenAI Data Analyst App

st.title("GenAI Data Analyst App")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])
use_local = st.checkbox("Use Titanic dataset from local file (sample.csv)")

df = None
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Raw Data Preview")
    st.dataframe(df)
    logging.info("CSV file uploaded and loaded.")
elif use_local:
    local_path = os.path.join("data", "sample.csv")
    if os.path.exists(local_path):
        df = pd.read_csv(local_path)
        st.subheader("Raw Data Preview (Titanic Dataset)")
        st.dataframe(df)
        logging.info("Loaded Titanic dataset from local file.")
    else:
        st.error(f"File not found: {local_path}")
        logging.error(f"File not found: {local_path}")
else:
    st.info("Upload a CSV file or select the checkbox to use the local Titanic dataset.")

if df is not None:
    # Data Cleaning
    df_clean = clean_data(df)
    st.subheader("Cleaned Data")
    st.dataframe(df_clean)
    logging.info("Data cleaned.")

    # LLM Insights
    st.subheader("Automated Insights")
    insights = get_llm_insights(df_clean)
    st.write(insights)
    logging.info("LLM insights generated.")

    # Visualization
    st.subheader("Data Visualization")
    plot_data(df_clean)
    logging.info("Data visualizations displayed.")

    # Chat with Data
    st.subheader("Chat with your Data (GenAI)")
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    user_question = st.text_input("Ask a question about your data:")
    if user_question:
        answer = chat_with_data(df_clean, user_question)
        st.session_state.chat_history.append((user_question, answer))
        logging.info(f"User question: {user_question} | LLM answer: {answer}")
    for q, a in st.session_state.chat_history:
        st.markdown(f"**You:** {q}")
        st.markdown(f"**GenAI:** {a}")