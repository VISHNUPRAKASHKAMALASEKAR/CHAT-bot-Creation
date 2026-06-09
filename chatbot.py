import streamlit as st
import google.generativeai as genai
genai.configure(api_key="AQ.Ab8RN6IuFBrv5Mmc93KE1zDO34Jq2r8p9BwqPjpyXqFi6ZWILQ")
model=genai.GenerativeModel("gemini-2.5-flash")
qns=st.text_input("Enter the question:")
if st.button("submit"):
    res=model.generate_content(qns)
    st.write(res.text)