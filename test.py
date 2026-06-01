from utilities.resume_chat import (
    chunk_text,
    create_vector_store,
    chat_with_resume
)

resume = """
Education:
B.Tech CSE

Skills:
Python SQL Docker

Projects:
AI Career Copilot
PDF Chatbot

Experience:
Software Engineering Intern
"""

chunks = chunk_text(
    resume,chunk_size=700
)

index = create_vector_store(
    chunks
)

answer = chat_with_resume(
    "What projects have I built?",
    chunks,
    index
)

print(answer)