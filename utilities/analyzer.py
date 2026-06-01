from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
    "mistral-small-latest",
    model_provider="mistralai"
)

def analyze_resume(resume_text):

    prompt = f"""
    You are an ATS Resume Expert.

    Analyze this resume.

    Give:

    1. ATS Score out of 100

    2. Strengths

    3. Weaknesses

    4. Missing Skills

    5. Suggestions

    Resume:

    {resume_text}
    """

    response = model.invoke(prompt)

    return response.content