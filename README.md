![image](https://github.com/user-attachments/assets/a0b415fa-ff0d-46ab-8cfb-e27da9974440)


# Python Telegram Bot

Este é um bot simples desenvolvido para responder perguntas sobre mim (Augusto). O chatbot utiliza a biblioteca Langchain e a API Groq para fornecer respostas baseadas em uma base de conhecimento, caso não gere uma resposta, existe uma contingência para buscar a informação solicitada na web com a API do SerpApi

## Estrutura do Projeto

telegram_bot├── base_de_conhecimento.txt ├── config.py ├── main.py ├── requirements.txt

- `base_de_conhecimento.txt`: Arquivo de texto contendo a base de conhecimento.
- `config.py`: Arquivo de configuração para carregar variáveis de ambiente.
- `main.py`: Arquivo principal que contém a lógica do bot e requisições.
- `requirements.txt`: Arquivo com as dependências do projeto.

## Pré-requisitos

- Python 3.7 ou superior
- Pip (gerenciador de pacotes do Python)

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/python-telegram-bot.git
cd python-telegram-bot
```

2. Crie um ambiente virtual (se necessário):

```python-repl
python-mvenvvenvsourcevenv/bin/activate  # No Windows, use venv\Scripts\activate
```

3. Instale as dependências:

```python
pip install -r requirements.txt
```

4. Crie um arquivo `.env` na raiz do projeto e adicione sua chave de API Groq:

```
GROQ_API_KEY=your_groq_api_key
TELEGRAM_API_KEY=your_telegram_api_key
SERPAPI_API_KEY=your_serpapi_api_key
```

## Uso

1. Execute o arquivo main.py

**python main.py**

2. Mande mensagem para o `Bot do Augusto` no `Telegram` para testar

## Personalização

- Para alterar a base de conhecimento, edite o arquivo `base_de_conhecimento.txt` ou substitua-o por um arquivo PDF.

> Desenvolvido por _Augusto Seabra_
