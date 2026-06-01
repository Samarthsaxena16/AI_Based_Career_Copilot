from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
    "mistral-small-latest",
    model_provider="mistralai"
)

def match_resume(resume_text, jd_text):

    prompt = f"""
    Compare this resume with the job description.

    Give:

    1. Match Score %

    2. Matching Skills

    3. Missing Skills

    4. Suggestions

    Resume:
    {resume_text}

    Job Description:
    {jd_text}
    """

    response = model.invoke(prompt)

    return response.content