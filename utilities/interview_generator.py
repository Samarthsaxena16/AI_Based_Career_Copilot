from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
    "mistral-small-latest",
    model_provider="mistralai"
)

def generate_questions(resume_text):

    prompt = f"""
    Based on this resume generate:

    5 HR Questions

    5 Technical Questions

    5 Project Based Questions

    Resume:
    {resume_text}
    """

    response = model.invoke(prompt)

    return response.content