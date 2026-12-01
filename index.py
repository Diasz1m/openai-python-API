from openai import OpenAI

client = OpenAI()

resposta = client.responses.create(
    model="gpt-6.2-astra",
    input="Olá! Explique em uma frase o que é inteligência artificial.",
)

print(resposta.output_text)

