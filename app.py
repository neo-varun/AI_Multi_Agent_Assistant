import streamlit as st
import requests

API_URL = "http://localhost:8000/chat"

st.set_page_config(page_title="Multi-Agent AI", layout="wide")

st.title("Multi-Agent AI Assistant")

query = st.text_input("Ask a question:")

if query:
    try:
        res = requests.get(API_URL, params={"query": query}, timeout=200)
        data = res.json()

        if "error" in data:
            st.error(data["error"])
        else:
            col1, col2, col3 = st.columns(3)

            with col1:
                st.subheader("Research Agent")
                st.write(data.get("research", "No data"))

            with col2:
                st.subheader("Analyst Agent")
                st.write(data.get("analysis", "No data"))

            with col3:
                st.subheader("Final Answer")
                st.write(data.get("final", "No data"))

    except requests.exceptions.RequestException as e:
        st.error(f"Connection error: {e}")

    except ValueError:
        st.error("Invalid response from backend")
