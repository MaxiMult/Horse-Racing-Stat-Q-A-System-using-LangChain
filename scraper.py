# scraper.py (FINAL version with iframe switching)

import time
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import chromadb
import uuid
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path="stats.env")

# --- Configuration ---
TARGET_URL = "https://www.equibase.com/entries/20250917IND.cfm?TRACK=PRX&CY=USA" 
CHROMA_PATH = "./chroma_db"
COLLECTION_NAME = "horse_racing_stats"

def fetch_and_parse_data():
    print("Initializing UNDETECTED chromedriver for Equibase...")
    documents = []
    driver = None
    
    try:
        options = uc.ChromeOptions()
        driver = uc.Chrome(options=options, use_subprocess=True)
        
        print(f"Navigating to Equibase entries: {TARGET_URL}...")
        driver.get(TARGET_URL)

        # --- THIS IS THE FINAL, CRITICAL FIX ---
        # Wait for the iframe with the ID "eqb-frame" to be available, and switch to it.
        print("Waiting for the data iframe to load...")
        WebDriverWait(driver, 20).until(
            EC.frame_to_be_available_and_switch_to_it((By.ID, "eqb-frame"))
        )
        print("Successfully switched into the data iframe.")

        # Now that we are inside the iframe, we can grab the source and find the table
        print("Grabbing HTML source from INSIDE the iframe...")
        page_source = driver.page_source
        
        soup = BeautifulSoup(page_source, "html.parser")
        race_table = soup.find("table", class_="table table-striped")
        
        if race_table:
            rows = race_table.find_all("tr")[1:]
            for row in rows:
                cells = row.find_all("td")
                if len(cells) < 4: continue
                
                race_no_strong = cells[0].find('strong')
                if not race_no_strong: continue
                
                race_no = race_no_strong.text.strip()
                race_info_div = cells[1]
                
                race_name_div = race_info_div.find('div', class_='race-name')
                conditions_div = race_info_div.find('div', class_='conditions')

                if not (race_name_div and conditions_div): continue

                race_name = race_name_div.text.strip()
                race_conditions = conditions_div.text.strip()
                
                content = (f"Race {race_no} at Santa Anita: {race_name}. "
                           f"Conditions: {race_conditions}")
                           
                doc_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, f"SA-20240915-RACE-{race_no}"))
                metadata = {"data_type": "race_entry", "track": "Santa Anita", 
                            "race_number": race_no, "source": TARGET_URL}
                documents.append(Document(page_content=content, metadata=metadata, id=doc_id))

            print(f"Successfully parsed {len(documents)} race entries.")
        else:
            print("Could not find the main entries table even after switching to iframe.")

    except Exception as e:
        print(f"An error occurred during scraping: {e}")
    finally:
        if driver:
            driver.quit()
            print("Browser closed.")
    
    return documents

# The main() function remains unchanged
def main():
    documents = fetch_and_parse_data()
    if not documents:
        print("No new documents to add. Exiting.")
        return
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    try:
        print("Clearing old collection to start fresh with Equibase data...")
        client.delete_collection(name=COLLECTION_NAME)
    except Exception:
        pass
    embedding_function = OpenAIEmbeddings()
    vector_store = Chroma(client=client, collection_name=COLLECTION_NAME, embedding_function=embedding_function)
    ids = [doc.id for doc in documents]
    contents = [doc.page_content for doc in documents]
    metadatas = [doc.metadata for doc in documents]
    vector_store.add_texts(texts=contents, metadatas=metadatas, ids=ids)
    print(f"Successfully added/updated {len(documents)} documents in ChromaDB.")

if __name__ == "__main__":
    main()