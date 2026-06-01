from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
    "mistral-small-latest",
    model_provider="mistralai"
)
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)
def chunk_text(
    text,
    chunk_size=500
):

    chunks = []

    for i in range(
        0,
        len(text),
        chunk_size
    ):

        chunks.append(
            text[i:i+chunk_size]
        )

    return chunks
import faiss
import numpy as np
def create_vector_store(
    chunks
):

    embeddings = embedding_model.encode(
        chunks
    )

    dimension = len(
        embeddings[0]
    )

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(
        np.array(
            embeddings,
            dtype=np.float32
        )
    )

    return index
def search_resume(
    question,
    chunks,
    index,
    k=3
):

    question_embedding = embedding_model.encode(
        [question]
    )

    distances, indices = index.search(
        np.array(
            question_embedding,
            dtype=np.float32
        ),
        k
    )

    retrieved_chunks = []

    for idx in indices[0]:

        retrieved_chunks.append(
            chunks[idx]
        )

    return retrieved_chunks
def build_context(
    retrieved_chunks
):

    return "\n\n".join(
        retrieved_chunks
    )
def chat_with_resume(
    question,
    chunks,
    index
):

    retrieved_chunks = search_resume(
        question,
        chunks,
        index
    )

    context = build_context(
        retrieved_chunks
    )

    prompt = f"""
    Answer ONLY using the resume context.

    Resume Context:

    {context}

    Question:

    {question}
    """

    response = model.invoke(
        prompt
    )

    return response.content