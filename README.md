🏇 Horse Racing Stat Q&A System (LangChain Hybrid AI)
A conversational AI system that uses a hybrid model approach with LangChain, Google Generative AI, and OpenAI Embeddings to answer questions about horse racing statistics from a PDF document.

📜 Overview
This project provides an intelligent interface to query complex horse racing data contained within a PDF file. The system leverages a powerful Retrieval-Augmented Generation (RAG) pipeline.

It uses OpenAI's models for embeddings to understand the semantic meaning of the text, and Google's powerful Gemini model to generate fluent, context-aware answers. The vectorized data is stored locally and efficiently using the ChromaDB vector store.

This allows a user to ask complex, natural language questions and receive accurate answers sourced directly from the document.

✨ Key Features
Hybrid AI Model: Combines the strengths of Google's and OpenAI's models for optimal performance.

Natural Language Q&A: Ask questions in plain English, not technical queries.

Local Vector Storage: Uses ChromaDB to store document embeddings on your machine for fast retrieval.

PDF Document Ingestion: Uses any provided PDF as its single source of truth.

Interactive Interface: Built with a clean and simple Streamlit UI.

🛠️ Tech Stack
Language: Python

Core Framework: LangChain

Generative LLM: Google AI (Gemini Pro)

Embeddings Model: OpenAI Embeddings

Vector Store: ChromaDB

Web Interface: Streamlit

🚀 Getting Started
Follow these instructions to set up and run the project on your local machine.

1. Prerequisites
Python 3.9 or higher

Git installed on your machine

2. Clone the Repository
git clone [https://github.com/MaxiMult/Horse-Racing-Stat-Q-A-System-using-LangChain.git](https://github.com/MaxiMult/Horse-Racing-Stat-Q-A-System-using-LangChain.git)
cd Horse-Racing-Stat-Q-A-System-using-LangChain

3. Set Up a Virtual Environment
# Create the environment
python -m venv venv

# Activate the environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

4. Install Dependencies
Install all the required Python packages from the requirements.txt file.

pip install -r requirements.txt

5. Configure Environment Variables
This is a critical step. You need API keys from both Google and OpenAI.

Create a new file in the root of the project directory named .env.

Open the .env file and add your keys in the following format:

# Get this from [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)
GOOGLE_API_KEY= "Put_Google_Api_Key_Here"

# Get this from [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
OPENAI_API_KEY="sk-Put_OpenAi_Api_Key_Herre"

The .gitignore file is configured to protect this file, ensuring your secret keys are never committed to the repository.

▶️ How to Run the Application
With the setup complete, you can now launch the application.

Make sure your virtual environment is activated.

Run the following command in your terminal:

streamlit run app.py

Open your web browser and navigate to the local URL displayed in the terminal (usually http://localhost:8501).

⚙️ How It Works
The application follows a Retrieval-Augmented Generation (RAG) pipeline:

Load: The PyPDFLoader reads and loads the horseracingstats.pdf document.

Split: The document is broken down into smaller, manageable chunks using RecursiveCharacterTextSplitter.

Embed & Store: Each chunk is converted into a numerical vector using OpenAIEmbeddings. These embeddings are then stored in a local Chroma vector database.

Retrieve: When you ask a question, the system embeds your query and uses the ChromaDB to find the most relevant document chunks.

Generate: A prompt is created containing your question and the retrieved chunks. This context-rich prompt is sent to the ChatGoogleGenerativeAI (Gemini) model, which generates the final, human-like answer.
