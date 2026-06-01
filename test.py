from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model("mistral-small-latest")

response = model.invoke("Say hello in one sentence")

print(response.content)