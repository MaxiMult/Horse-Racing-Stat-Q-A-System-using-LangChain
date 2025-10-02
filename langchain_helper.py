# langchain_helper.py

import os
import tempfile
from dotenv import load_dotenv

# Modern LangChain imports
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

def create_vector_db_from_uploaded_pdf(uploaded_file):
    """
    Takes a file uploaded via Streamlit, saves it temporarily, processes it,
    and creates a Chroma vector database from it.
    """
    if uploaded_file is not None:
        # Streamlit's UploadedFile is an in-memory object. PyPDFLoader needs a file path.
        # So, we save it to a temporary file first.
        temp_dir = tempfile.mkdtemp()
        path = os.path.join(temp_dir, uploaded_file.name)
        with open(path, "wb") as f:
            f.write(uploaded_file.getvalue())
        
        # 1. Load the PDF
        loader = PyPDFLoader(path)
        documents = loader.load()
        
        # 2. Split the document into chunks
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        chunks = text_splitter.split_documents(documents)
        
        # 3. Create OpenAI embeddings and store in ChromaDB
        # Using OpenAI for embeddings is a strong choice due to its high performance.
        db = Chroma.from_documents(chunks, OpenAIEmbeddings())
        
        return db

def get_qa_chain_response(vector_store, query: str):
    """
    Takes a vector store and a user query, and generates a response using Gemini.
    """
    # Initialize the Gemini LLM
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash-latest", temperature=0.3)

    # Create the prompt template
    prompt = ChatPromptTemplate.from_template("""
    Answer the following question based only on the provided context.
    Provide a detailed, analytical answer in paragraphs.

    <context>
    {context}
    </context>

    Question: {input}
    """)

    # Create the document chain
    document_chain = create_stuff_documents_chain(llm, prompt)
    
    # Create a retriever from the vector store
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})
    
    # Retrieve relevant documents
    relevant_docs = retriever.invoke(query)

    # Generate the final response
    response = document_chain.invoke({
        "input": query,
        "context": relevant_docs
    })

    return response