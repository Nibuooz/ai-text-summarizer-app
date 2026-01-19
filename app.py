import streamlit as st
from utils.summarizer import generate_summary

# Streamlit UI
st.set_page_config(page_title="AI Summarizer", page_icon="📚")

st.title("📚 AI-Powered Text Summarizer")
st.write("Paste any long text (article, essay, or report) and get a concise summary.")

# User input
user_input = st.text_area("Enter text here:", height=200)

# Parameters
max_len = st.slider("Max summary length", 50, 300, 150)
min_len = st.slider("Min summary length", 20, 100, 40)

if st.button("Summarize"):
    if user_input.strip() != "":
        summary = generate_summary(user_input, max_len, min_len)
        st.subheader("Summary:")
        st.success(summary)
    else:
        st.error("Please enter some text to summarize.")
