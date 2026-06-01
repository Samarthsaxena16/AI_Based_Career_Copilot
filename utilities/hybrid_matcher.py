from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
embeddings = SentenceTransformer(
    "all-MiniLM-L6-v2"
)
def calculate_tfidf_score(
    resume_text,
    job_description
):

    
    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(
        [
            resume_text,
            job_description
        ]
    )

    score = cosine_similarity(
        vectors[0],
        vectors[1]
    )[0][0]

    return round(score * 100, 2)
def calculate_embedding_score(
    resume_text,
    job_description
):

    resume_embedding = embeddings.encode(
        resume_text
    )

    jd_embedding = embeddings.encode(
        job_description
    )

    score = cosine_similarity(
        [resume_embedding],
        [jd_embedding]
    )[0][0]

    return round(
        score * 100,
        2
    )

def calculate_hybrid_score(
    resume_text,
    job_description
):

    tfidf_score = calculate_tfidf_score(
        resume_text,
        job_description
    )

    embedding_score = calculate_embedding_score(
        resume_text,
        job_description
    )

    final_score = (
    0.3 * tfidf_score +
    0.7 * embedding_score
    )

    return {
        "tfidf_score": tfidf_score,
        "embedding_score": embedding_score,
        "final_score": round(
            final_score,
            2
        )
    }