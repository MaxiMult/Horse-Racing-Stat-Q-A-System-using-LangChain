# app.py

import streamlit as st
from langchain_helper import create_vector_db_from_uploaded_pdf, get_qa_chain_response

st.set_page_config(page_title="PDF Analyst powered by Gemini", layout="wide")
st.title("📄 PDF Analyst powered by Gemini")
st.markdown("Upload a PDF document and ask any question about its content.")

with st.sidebar:
    st.header("Upload Your PDF")
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

# Main application flow
if uploaded_file is not None:
    # Check if the file has already been processed and stored in the session
    # This prevents reprocessing every time the user interacts with the app
    if "db" not in st.session_state or st.session_state.get("processed_file") != uploaded_file.name:
        with st.spinner(f"Processing `{uploaded_file.name}`... This may take a moment."):
            try:
                # Call the helper function to create the vector DB
                db = create_vector_db_from_uploaded_pdf(uploaded_file)
                
                # Save the database and the file name in the session state
                st.session_state.db = db
                st.session_state.processed_file = uploaded_file.name
                
                st.success("PDF has been processed successfully!")
            except Exception as e:
                st.error(f"An error occurred during processing: {e}")
                st.stop()
    
    # This part of the UI will only show if the database is ready
    st.header("Ask a question about the document")
    
    query = st.text_input("Enter your question:", 
                          placeholder="e.g., What is the main conclusion of this document?")

    if st.button("Get Analysis"):
        if not query:
            st.warning("Please enter a question.")
        else:
            with st.spinner("Gemini is analyzing the document..."):
                try:
                    # Retrieve the database from session state
                    vector_db = st.session_state.db
                    
                    # Call the helper function to get the response
                    response = get_qa_chain_response(vector_db, query)
                    
                    st.subheader("Analysis:")
                    st.write(response)
                except Exception as e:
                    st.error(f"An error occurred while getting the answer: {e}")
else:
    st.info("Please upload a PDF file using the sidebar to begin.")