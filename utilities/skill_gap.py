from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
    "mistral-small-latest",
    model_provider="mistralai"
)

def skill_gap_analysis(resume_text, target_role):

    prompt = f"""
    You are a career advisor.

    Analyze the resume.

    Target Role:
    {target_role}

    Give:

    1. Current Skills

    2. Missing Skills

    3. Learning Roadmap

    4. Suggested Projects

    Resume:
    {resume_text}
    """

    response = model.invoke(prompt)

    return response.content