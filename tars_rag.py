import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_classic.chains import RetrievalQA


# --- CONFIGURATION ---
DATA_PATH = "Marine_Animals"  # The folder you just created
MODEL_NAME = "llama3"         # or "mistral", whatever you have pulled in Ollama


def main():
    print("--- TARS MARINE BIOLOGY MODULE ---")
    
    # 1. LOAD THE DOCUMENTS
    print(f"Loading files from {DATA_PATH}...")
    if not os.path.exists(DATA_PATH):
        print(f"Error: Folder '{DATA_PATH}' not found. Run the generator script first!")
        return


    # Load all .txt files in the directory
    loader = DirectoryLoader(DATA_PATH, glob="*.txt", loader_cls=TextLoader)
    documents = loader.load()
    print(f"Loaded {len(documents)} animal files.")


    # 2. SPLIT TEXT (CHUNKING) - The fix for your "Context Window" error
    # We cut the text into chunks of 1000 characters so the AI doesn't get overwhelmed.
    print("Splitting text into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(documents)
    print(f"Created {len(chunks)} text chunks.")


    # 3. CREATE VECTOR STORE (The "Brain")
    # This turns text into numbers so TARS can search it.
    print("Creating vector database (this might take a moment)...")
    embeddings = OllamaEmbeddings(model=MODEL_NAME)
    
    # We use ChromaDB to store the data locally in a folder named "tars_db"
    vector_store = Chroma.from_documents(
        documents=chunks, 
        embedding=embeddings,
        persist_directory="tars_db" 
    )
    print("Database created successfully!")


    # 4. SETUP THE RETRIEVER
    # This acts as the search engine
    retriever = vector_store.as_retriever(search_kwargs={"k": 3}) # Retrieve top 3 matching facts


    # 5. SETUP THE LLM (TARS)
    llm = ChatOllama(model=MODEL_NAME)


    # 6. CREATE THE CHAT LOOP
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm, 
        chain_type="stuff", 
        retriever=retriever,
        return_source_documents=True
    )


    print("\n--- SYSTEM READY. ASK ABOUT MARINE ANIMALS ---")
    print("(Type 'exit' to quit)")


    while True:
        query = input("\nUser: ")
        if query.lower() in ["exit", "quit"]:
            break
        
        # Get the answer
        try:
            response = qa_chain.invoke({"query": query})
            answer = response["result"]
            source_docs = response["source_documents"]


            # Print TARS's answer
            print(f"TARS: {answer}")
            
            # Show which file TARS used (Proof it's using your files!)
            print(f"\n[Source: {source_docs[0].metadata['source']}]")
            
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()