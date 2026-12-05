
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable
)

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_voyageai import VoyageAIEmbeddings
from langchain_community.vectorstores import FAISS

from langchain_core.prompts import PromptTemplate
from langchain_anthropic import ChatAnthropic
from langchain_core.output_parsers import StrOutputParser

from langchain_core.runnables import RunnableLambda

from dotenv import load_dotenv
import os

load_dotenv()


# =================================================
# CONFIGURATION
# =================================================

videos_id = "c7k3ehM3oWI"

user_que = "What are the vulnerabilitie?"

parser = StrOutputParser()

model = ChatAnthropic(
    model_name="claude-haiku-5-5"
)

embeddingsModel = VoyageAIEmbeddings(
    model="voyage-4-lite",
    output_dimension=2048,
    voyage_api_key=os.getenv("VOYAGE_API_KEY")
)


# =================================================
# PART 1: INDEXING
# =================================================

# 1. Get YouTube Transcript

def getYouTubeTranscriptListDocLoadder(video_id):

    try:
        transcript_list = YouTubeTranscriptApi().fetch(
            video_id=video_id,
            languages=["en", "hi"]
        )

        transcript_text = " ".join(
            cap.text for cap in transcript_list.snippets
        )

        if not transcript_text.strip():
            raise ValueError("YouTube transcript is empty.")

        return transcript_text

    except (
        TranscriptsDisabled,
        NoTranscriptFound,
        VideoUnavailable
    ) as e:
        raise ValueError(f"Transcript error: {e}") from e


# 2. Split Transcript into Chunks

def docsSplittersinChunks(docs):

    textSplitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    return textSplitter.create_documents([docs])


# 3. Generate Embeddings and Store in FAISS

def genrateEmbeddingsFromDocsChunks(chunks):

    return FAISS.from_documents(
        chunks,
        embeddingsModel
    )


# 4. Create Retriever

def similarityRetriver(vectorStore):

    return vectorStore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )


# 5. Get Context

def getContext(docs):

    return "\n\n".join(
        doc.page_content for doc in docs
    )


# =================================================
# PART 2: AUGMENTATION
# =================================================

prompt_tempate = PromptTemplate(
    template="""
You are a helpful assistant.

Answer ONLY from the provided transcript context.

If the context is insufficient, simply say "I don't know".

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
""",
    input_variables=["context", "question"]
)


# =================================================
# PART 3: COMPLETE RAG CHAIN
# =================================================

# Step 1: Build the retriever and preserve the question

def buildRetriever(inputs):

    video_id = inputs["video_id"]
    question = inputs["question"]

    transcript = getYouTubeTranscriptListDocLoadder(video_id)

    chunks = docsSplittersinChunks(transcript)

    vectorStore = genrateEmbeddingsFromDocsChunks(chunks)

    retriever = similarityRetriver(vectorStore)

    return {
        "retriever": retriever,
        "question": question
    }


# Step 2: Retrieve relevant context

def retrieveContext(data):

    retriever = data["retriever"]
    question = data["question"]

    if not isinstance(question, str):
        raise TypeError(
            f"Question must be a string, got {type(question)}"
        )

    relevant_docs = retriever.invoke(question)

    return {
        "context": getContext(relevant_docs),
        "question": question
    }


# Step 3: Complete RAG chain

finalChain = (
    RunnableLambda(buildRetriever)
    | RunnableLambda(retrieveContext)
    | prompt_tempate
    | model
    | parser
)


# =================================================
# PART 4: EXECUTION
# =================================================

result = finalChain.invoke({
    "video_id": videos_id,
    "question": user_que
})

print("\n========== FINAL ANSWER ==========")
print(result)

finalChain.get_graph().print_ascii()
