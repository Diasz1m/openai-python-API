# Integração com a API da OpenAI em Python

Projeto de estudo baseado no desafio [OpenAI API in Python, do roadmap.sh](https://roadmap.sh/projects/openai-api-python). O script envia uma pergunta fixa à API da OpenAI e imprime a resposta no terminal.

## Pré-requisitos

- Python 3 e suporte a ambientes virtuais (`venv`).
- Uma conta na [plataforma da OpenAI](https://platform.openai.com/) e uma [chave de API](https://platform.openai.com/api-keys).
- Acesso à API e, se necessário, faturamento ou créditos configurados. O uso da API pode gerar custos e é cobrado separadamente da assinatura do ChatGPT.

## Instalação

No terminal, dentro da pasta do projeto, crie e ative o ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Se o Ubuntu informar que `ensurepip` não está disponível, instale o pacote `venv` correspondente à versão do seu Python. Por exemplo, para Python 3.14:

```bash
sudo apt install python3.14-venv
```

Depois, repita a criação e a ativação do ambiente. Instale a biblioteca oficial:

```bash
python -m pip install openai
```

## Configurar a chave

Crie um arquivo `.env` na pasta do projeto, ou edite o existente, com este conteúdo, substituindo o exemplo pela sua chave secreta:

```dotenv
OPENAI_API_KEY="sua-chave-aqui"
```

O arquivo `.env` é ignorado pelo Git. Mantenha a chave privada e não a compartilhe nem a coloque no código. O script não carrega o `.env` automaticamente: no terminal Bash, carregue o arquivo antes de executá-lo:

```bash
set -a
source .env
set +a
```

O comando `source` executa o conteúdo do arquivo como comandos Bash; use-o apenas com um `.env` de sua confiança. A biblioteca lê a variável `OPENAI_API_KEY` automaticamente.

## Executar

Com o ambiente ativado e a chave carregada no mesmo terminal:

```bash
python index.py
```

O programa envia a pergunta definida em `index.py` e exibe o texto da resposta. Em um novo terminal, ative o ambiente e carregue o `.env` novamente. No VS Code, selecione `.venv/bin/python` em **Python: Select Interpreter** se o editor não encontrar a biblioteca.

## Objetivos do desafio

O desafio propõe praticar chamadas à API a partir de Python. Além da chamada simples atual, as próximas atividades incluem:

- Fazer uma chamada com `client.chat.completions.create()`.
- Experimentar mensagens de sistema, temperatura e limites de tokens.
- Receber uma pergunta digitada pelo usuário e mostrar a resposta.
- Comparar respostas com valores de temperatura diferentes.

O script atual usa a API Responses (`client.responses.create()`), com uma pergunta fixa; as atividades acima ainda precisam ser implementadas. O desafio também sugere usar `python-dotenv` para carregar variáveis do `.env`; a execução descrita aqui usa o Bash e não depende dessa biblioteca.

Consulte o [guia oficial de início rápido](https://developers.openai.com/api/docs/quickstart) para mais detalhes sobre a API.
