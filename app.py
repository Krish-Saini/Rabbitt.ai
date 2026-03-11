import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Talking Rabbitt MVP")

st.title("🐰 Talking Rabbitt – Conversational Analytics MVP")

# Upload CSV
file = st.file_uploader("Upload your sales CSV", type=["csv"])

if file:
    df = pd.read_csv(file)
    st.success("File uploaded successfully!")

    st.write("Preview Data:")
    st.dataframe(df.head())

    # User question
    question = st.text_input("Ask a question about your data")

    if question:
        question = question.lower()

        # SIMPLE logic (MVP friendly)
        if "highest revenue" in question:
            if "region" in df.columns and "revenue" in df.columns:
                result = df.groupby("region")["revenue"].sum()
                answer = result.idxmax()

                st.success(f"✅ Region with highest revenue: {answer}")

                st.bar_chart(result)

        elif "trend" in question:
            if "date" in df.columns and "revenue" in df.columns:
                df["date"] = pd.to_datetime(df["date"])
                trend = df.groupby("date")["revenue"].sum()

                st.line_chart(trend)

        else:
            st.warning("Try asking about highest revenue or trend.")