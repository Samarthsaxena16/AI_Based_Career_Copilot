from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
    "mistral-small-latest",
    model_provider="mistralai"
)

def compare_resumes(resumes):

    prompt = f"""
    You are an expert ATS recruiter.

    Compare the following resumes.

    Rank them from best to worst.

    Evaluate:

    1. ATS Friendliness
    2. Skills
    3. Projects
    4. Experience
    5. Overall Quality

    Provide:

    - Ranking
    - Best Resume
    - Reasons
    - Suggestions

    Resumes:

    {resumes}
    """

    response = model.invoke(prompt)

    return response.content