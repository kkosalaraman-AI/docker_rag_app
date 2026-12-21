from pathlib import Path
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Step 1: Load PDF
pdf_path = Path(__file__).parent / "spotify_web_app_architecture.pdf"

loader = PyPDFLoader(str(pdf_path))
documents = loader.load()

print("PDF loaded successfully!")
print("Total pages:", len(documents))

# Step 2: Split documents
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

print("Total chunks:", len(chunks))

# Step 3: Initialize embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding model loaded successfully!")

# Step 4: Create FAISS vector store
vector_store = FAISS.from_documents(chunks, embeddings)

print("Embeddings generated and stored successfully!")

# Step 5: Create retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)

# Step 6: Initialize LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# Step 7: Create prompt template
prompt = ChatPromptTemplate.from_template("""
Answer the question using only the provided context.

If the answer is not available in the context,
say "I could not find the answer in the document."

Context:
{context}

Question:
{question}
""")

# Step 8: Create LangChain pipeline
chain = prompt | llm | StrOutputParser()

# Step 9: Define question-answering function
def ask_question(question):

    retrieved_docs = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content for doc in retrieved_docs
    )

    answer = chain.invoke({
        "context": context,
        "question": question
    })

    return answer


print("RAG application initialized successfully!")