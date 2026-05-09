import streamlit as st
from pypdf import PdfReader

st.set_page_config(page_title="Patent Summary Assistant")

st.title("📄 Patent Summary Assistant")

st.write("Upload a patent PDF and ask questions about it 😄")

uploaded_file = st.file_uploader("Upload Patent PDF", type="pdf")

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    st.success("PDF Uploaded Successfully ✅")

    with st.expander("View PDF Content"):

        st.write(text)

    question = st.text_input("❓ Ask Question About Patent")

    if question:

        q = question.lower()

        st.subheader("📌 Answer")

        if "objective" in q:

            st.write("""
            The objective is to summarize patent documents using AI and NLP.
            """)

        elif "feature" in q:

            st.write("""
            Features include PDF upload, AI summarization, and structured output.
            """)

        elif "conclusion" in q:

            st.write("""
            The system helps users understand patent documents quickly and easily.
            """)

        elif "novelty" in q:

            st.write("""
            The novelty is automatic patent understanding using NLP techniques.
            """)

        else:

            st.write("Answer not found in current demo 😄")