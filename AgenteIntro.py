from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
print("Mi primer Agente de IA")
client = OpenAI()
response = client.responses.create(
    model="gpt-5.4-min",
    input="Dime 5 personas del señor de los anillos (solo nombres)"
)
print(response.output_text)
