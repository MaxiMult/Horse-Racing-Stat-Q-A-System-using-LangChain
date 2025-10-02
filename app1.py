# app.py

import streamlit as st
from langchain_helper import create_vector_db_from_pdf, get_qa_chain_response

# --- Streamlit Page Configuration ---
st.set_page_config(page_title="Horse Racing Analyst AI", layout="wide")
st.title("🏇 AI Horse Racing Analyst")
st.markdown("This tool analyzes the provided racing stats PDF to give you AI-powered predictions.")

# --- Define the PDF file path ---
PDF_FILE_PATH = "horseracingstats.pdf"

# --- Main Application Flow ---

# Button to process the PDF and create the vector database
if st.button("Process and Analyze Racing PDF"):
    with st.spinner(f"Processing `{PDF_FILE_PATH}`... This is a one-time setup for this session."):
        try:
            # Call the helper function to create the vector DB
            db = create_vector_db_from_pdf(PDF_FILE_PATH)
            
            # Save the database in the session state to avoid reprocessing
            st.session_state.db = db
            
            st.success("PDF has been processed. You can now ask questions about the race.")
        except FileNotFoundError:
            st.error(f"Error: The file `{PDF_FILE_PATH}` was not found. Please make sure it's in the same folder as the app.")
        except Exception as e:
            st.error(f"An error occurred: {e}")

# Check if the vector database has been created and stored in the session state
if 'db' in st.session_state:
    st.header("Ask for a Prediction")
    
    query = st.text_input("Enter your question:", 
                          placeholder="e.g., Which horse is most likely to win the next race and why?")

    if st.button("Get Prediction"):
        if not query:
            st.warning("Please enter a question.")
        else:
            with st.spinner("Analyzing the data and generating a prediction..."):
                try:
                    # Retrieve the database from session state
                    vector_db = st.session_state.db
                    
                    # Call the helper function to get the response
                    response = get_qa_chain_response(vector_db, query)
                    
                    st.subheader("📊 Analysis:")
                    st.write(response)
                except Exception as e:
                    st.error(f"An error occurred while getting the prediction: {e}")