from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

from utilities.hybrid_matcher import (
    calculate_hybrid_score
)

load_dotenv()

model = init_chat_model(
    "mistral-small-latest",
    model_provider="mistralai"
)

def match_resume(
    resume_text,
    jd_text
):

    scores = calculate_hybrid_score(
        resume_text,
        jd_text
    )

    prompt = f"""
You are a Senior  Hiring Manager.

Analyze the candidate specifically for the given role.

Provide:

# Overall Assessment

Briefly explain how suitable the candidate is like weak cmpatibilty or whatever u feel like .

# Strongest Matching Skills

Mention only the most relevant skills.

# Biggest Gaps

Identify the 3 most important missing skills.

# Highest ROI Improvements

If the candidate has only 30 days to improve,
what should they learn first and why?

# Interview Risks

What topics could cause the candidate to struggle
during interviews?

# Resume Strengths

What parts of the resume stand out positively?

Important:

- Be specific.
- Avoid generic advice.
- Avoid listing every possible missing skill.
- Prioritize only the most impactful recommendations.
- Act like an experienced hiring manager.

Resume:
{resume_text}

Job Description:
{jd_text}
"""

    response = model.invoke(prompt)
    return(response.content)
