import streamlit as st
import requests

URL = "http://127.0.0.1:8000/ask"

st.set_page_config(page_title="Khazipur TaxBot", layout="centered")

st.title("Khazipur TaxBot")
st.write("Ask questions about Khazipur Tax Dataset")


# input box

user_question = st.text_input("Please enter a valid question.")

if st.button("Ask"):
    if not user_question.strip():
        st.warning("Please enter a valid question")

    else:
        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    url=URL,
                    json={"question": user_question}
                )
                if response.status_code == 200:
                    answer = response.json().get("answer", "")
                    st.success("Answer: ")
                    st.write(answer)

                else:
                    st.error(f"API Error: {response.text}")

            except Exception as e:
                st.error(f"Connection error: {e}")

            
