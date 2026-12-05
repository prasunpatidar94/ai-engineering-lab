
from dotenv import load_dotenv

from langchain_voyageai import VoyageAIEmbeddings
from langchain_chroma import Chroma

from langchain_community.document_loaders import DirectoryLoader, TextLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.runnables import RunnableLambda

load_dotenv()


# 1. Load documents
loader = DirectoryLoader(
    path="11-VectorStorage/doc_input",
    glob="*.txt",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"}
)

docs = loader.load()

print("Number of documents:", len(docs))


# 2. Create text splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=10
)


# 3. Initialize embedding model
model = VoyageAIEmbeddings(
    model="voyage-4-lite",
    output_dimension=256
)


# 4. Create ChromaDB vector store
def create_vector_store(chunks):

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=model,
        persist_directory="11-VectorStorage/vector_db",
        collection_name="doc_cricetors"
    )

    print("Vectors stored successfully!")

    return vector_store


# 5. Create LCEL pipeline
chain = (
    RunnableLambda(splitter.split_documents)
    | RunnableLambda(create_vector_store)
)


# 6. Execute pipeline
vector_store = chain.invoke(docs)


# 7. Test similarity search
results = vector_store.similarity_search(
    "tell me about sachin ?",
    k=2
)

print("\nRelevant Documents:")

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}:")
    print(result.page_content)
    print("Metadata:", result.metadata)
