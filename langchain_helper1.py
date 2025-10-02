# langchain_helper.py (Correct Modern Version)

import os
from dotenv import load_dotenv

# --- MODERN LANGCHAIN IMPORTS ---
# This is the correct import path for the new libraries
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAI
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.documents import Document


# Load the environment variables from your specific file
load_dotenv(dotenv_path="stats.env")


def create_vector_db_from_pdf(pdf_path: str) -> Chroma:
    """
    This function takes a PDF file path, processes the document, and creates a
    Chroma vector database from it.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"The PDF file was not found at: {pdf_path}")

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    texts = text_splitter.split_documents(documents)
    embeddings = OpenAIEmbeddings()
    print("Creating Chroma vector store... This may take a moment.")
    db = Chroma.from_documents(texts, embeddings)
    print("Vector store created successfully.")
    return db


def get_qa_chain_response(vector_store: Chroma, query: str) -> str:
    """
    This function takes a vector store and a user query, retrieves relevant docs,
    and generates a response using the modern LangChain Expression Language (LCEL).
    """
    llm = OpenAI(temperature=0, model_name="gpt-3.5-turbo-instruct")

    prompt = ChatPromptTemplate.from_template("""
    Answer the following question based only on the provided context.
    Provide a detailed analysis in your answer.

    <context>
    {context}
    </context>

    Question: {input}
    """)

    document_chain = create_stuff_documents_chain(llm, prompt)
    
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    
    # This line was improved for better compatibility
    relevant_docs = retriever.invoke(query)

    response = document_chain.invoke({
        "input": query,
        "context": relevant_docs
    })

    return response