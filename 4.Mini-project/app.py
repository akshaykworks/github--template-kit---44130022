import os
import pandas as pd
import streamlit as st
from groq import Groq

st.title("Streamlit + Groq + pandas")

df = pd.DataFrame({
    "Library": ["Streamlit", "Groq", "pandas"],
    "Role": ["Web UI", "LLM API", "DataFrames"],
})
st.dataframe(df)

api_key = os.environ.get("GROQ_API_KEY")
prompt = st.text_input("Ask Groq something:")

if st.button("Send"):
    if not api_key:
        st.error("GROQ_API_KEY is not set in this terminal session.")
    elif not prompt.strip():
        st.warning("Please type a question first.")
    else:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": prompt}],
        )
        st.write(response.choices[0].message.content)