import os
from dotenv import load_dotenv
from openai import OpenAI
from prompt import SYSTEM_PROMPT, ANSWER_PROMPT

load_dotenv()

AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")

endpoint = AZURE_OPENAI_ENDPOINT
deployment_name = AZURE_OPENAI_DEPLOYMENT
api_key = AZURE_OPENAI_API_KEY

client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)
    
def ask_llm(question, instructions):
    response = client.responses.create(
        model=deployment_name,
        input=question,
        instructions=instructions,
    )
    return response.output_text

if __name__ == "__main__":
    question = "¿Qué entidad gastó más?"
    answer = ask_llm(question, SYSTEM_PROMPT)
    print(f"Question: {question}")
    print(f"Answer: {answer}")