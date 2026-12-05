
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable
)

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_voyageai import VoyageAIEmbeddings
from langchain_community.vectorstores import FAISS

from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableLambda,
    RunnableParallel,
    RunnablePassthrough
)

from dotenv import load_dotenv
from urllib.parse import urlparse, parse_qs
import os

load_dotenv()


# ==================================================
# CONFIGURATION
# ==================================================

video_url = "https://www.youtube.com/watch?v=c7k3ehM3oWI"

video_id = parse_qs(urlparse(video_url).query).get("v", [None])[0]

model = ChatAnthropic(
    model_name="claude-haiku-5-5"
)

embeddingsModel = VoyageAIEmbeddings(
    model="voyage-4-lite",
    output_dimension=2048,
    voyage_api_key=os.getenv("VOYAGE_API_KEY")
)

parser = StrOutputParser()


# ==================================================
# INDEXING FUNCTIONS
# ==================================================

def getYouTubeTranscript(video_id):

    try:
        transcript = YouTubeTranscriptApi().fetch(
            video_id=video_id,
            languages=["en", "hi"]
        )

        return " ".join(
            cap.text for cap in transcript.snippets
        )

    except (TranscriptsDisabled, NoTranscriptFound, VideoUnavailable) as e:
        raise ValueError(f"Unable to retrieve transcript: {e}")


def createChunks(transcript):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    return splitter.create_documents([transcript])


def createVectorStore(chunks):

    return FAISS.from_documents(
        chunks,
        embeddingsModel
    )


# ==================================================
# RETRIEVAL FUNCTION
# ==================================================

def createRetriever(vectorStore):

    return vectorStore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )


def getContext(docs):

    return "\n\n".join(
        doc.page_content for doc in docs
    )


# ==================================================
# PROMPT
# ==================================================

prompt = PromptTemplate(
    template="""
You are a helpful AI assistant.

Answer only from the provided YouTube transcript context.
If the context is insufficient, say "I don't know."

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
""",
    input_variables=["context", "question"]
)


# ==================================================
# COMPLETE SINGLE CHAIN
# ==================================================

ragChain = (

    # Step 1: YouTube transcript
    RunnableLambda(getYouTubeTranscript)

    # Step 2: Split transcript
    | RunnableLambda(createChunks)

    # Step 3: Generate embeddings and create FAISS
    | RunnableLambda(createVectorStore)

    # Step 4: Create retriever
    | RunnableLambda(createRetriever)

    # Step 5: Retrieve context and pass question
    | RunnableParallel(
        {
            "context": RunnableLambda(
                lambda retriever: getContext(
                    retriever.invoke(user_question)
                )
            ),
            "question": RunnableLambda(
                lambda _: user_question
            )
        }
    )

    # Step 6: Prompt augmentation
    | prompt

    # Step 7: LLM generation
    | model

    # Step 8: Output parsing
    | parser
)


# ==================================================
# EXECUTE COMPLETE RAG CHAIN
# ==================================================

user_question = "What are the vulnerabilities in Java?"

result = ragChain.invoke(video_id)

print("\n========== YOUTUBE RAG ANSWER ==========")
print(result)
