import os
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv();
client = OpenAI();
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("API KEY NOT FOUND")

def generate_prompt(user_message, max_tokens=100):
    try:
        resposta = client.responses.create(
        model="gpt-5.6-Sol",
        messages=[
            {"role": "user", "content": user_message}
        ],
        max_tokens=max_tokens
    )
        return resposta.choices[0].message.content
    except Exception as e:
        return f"❌ Error: {str(e)}"


def main():
    print(" === CHAT GPT DO TADEU ===")
    print("Digite 'sair' para fechar")
    while True:
        mx_token = input("Diga o maximo de token que pode usar: ")
        usr_message = input("Diga sua pergunta para o genio da lampada: ")
        if usr_message.strip().lower() == "sair":
            break;
        print(generate_prompt(usr_message, mx_token))
        
if __name__ == "__main__":
    main()