from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
    "mistral-small-latest",
    model_provider="mistralai"
)

def rewrite_resume_point(bullet_point):

    prompt = f"""
    You are an expert resume writer.

    Rewrite the following resume bullet point
    to make it more professional, impactful,
    ATS-friendly, and action-oriented.

    Resume Bullet:

    {bullet_point}

    Return only the improved version.
    """

    response = model.invoke(prompt)

    return response.content