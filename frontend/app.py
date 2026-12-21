import streamlit as st
import requests

# Backend API URL
BACKEND_URL = "http://backend:8000/ask"

# Page title
st.title("Spotify Architecture RAG Assistant")

st.write("Ask questions about the Spotify architecture PDF.")

# Accept user input
question = st.text_input("Enter your question:")

# Submit question
if st.button("Get Answer"):

    if question.strip():

        with st.spinner("Generating answer..."):

            try:
                # Send question to backend
                response = requests.post(
                    BACKEND_URL,
                    json={"question": question},
                    timeout=120
                )

                response.raise_for_status()

                # Extract and display the answer
                result = response.json()

                st.subheader("Answer")
                st.write(result["answer"])

            except requests.exceptions.RequestException:
                st.error("Unable to communicate with the backend.")

    else:
        st.warning("Please enter a question.")