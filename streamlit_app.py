import streamlit as st
st.set_page_config(page_title="Enterprise GraphRAG", layout="wide")
st.title("Enterprise GraphRAG & Multimodal Knowledge Intelligence")
st.write("Enterprise knowledge assistant demo")
question = st.text_input("Ask an enterprise knowledge question")
if st.button("Search") and question:
    st.info("Connect the saved retrieval pipeline to enable live querying.")