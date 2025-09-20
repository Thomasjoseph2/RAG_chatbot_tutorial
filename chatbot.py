import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

# -----------------------------
# 1. Configuration
# -----------------------------
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY
PDF_FILE = "your_pdf_path.pdf"
FAISS_FOLDER = "faiss_store"  # folder to save embeddings for persistence

# -----------------------------
# 2. Load PDF
# -----------------------------
loader = PyPDFLoader(PDF_FILE)
docs = loader.load()

# -----------------------------
# 3. Split into chunks
# -----------------------------
splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
chunks = splitter.split_documents(docs)

# -----------------------------
# 4. Embeddings
# -----------------------------
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# -----------------------------
# 5. Vector store (FAISS) with persistence
# -----------------------------
if os.path.exists(FAISS_FOLDER):
    vectorstore = FAISS.load_local(FAISS_FOLDER, embeddings, allow_dangerous_deserialization=True)
    print(f"Loaded existing FAISS index from '{FAISS_FOLDER}'")
else:
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(FAISS_FOLDER)
    print(f"Created and saved FAISS index to '{FAISS_FOLDER}'")

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# -----------------------------
# 6. Gemini LLM
# -----------------------------
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# -----------------------------
# 🔹 Quick demo: Direct LLM call (no RAG)
# -----------------------------
test_question = "What is Innovatech Solutions' Athena AI? which is founded in 2020 and their contanct details"
direct_response = llm.invoke(test_question)
print("\n--- Direct LLM Response (no PDF knowledge) ---")
print(direct_response.content)
print("------------------------------------------------\n")

# -----------------------------
# 7. Prompt template
# -----------------------------
prompt = ChatPromptTemplate.from_template("""
You are a helpful assistant. 
Use the following context to answer the user's question. 
If the context does not contain enough information, answer the question using your general knowledge.

Context:
{context}

Question: {input}
Answer in a friendly, conversational way.
""")

# -----------------------------
# 8. Chain (RAG pipeline)
# -----------------------------
document_chain = create_stuff_documents_chain(llm, prompt)
qa_chain = create_retrieval_chain(retriever, document_chain)

# -----------------------------
# 9. Chat loop
# -----------------------------
print("Chatbot ready with PDF knowledge! Type 'exit' to quit.\n")
while True:
    query = input("Ask a question: ")
    if query.lower() == "exit":
        break
    
    response = qa_chain.invoke({"input": query})
    print("\nAnswer:", response["answer"], "\n")
