# Python Telegram Bot

![Exemplo de conversa com o bot](https://github.com/user-attachments/assets/a0b415fa-ff0d-46ab-8cfb-e27da9974440)

Bot de Telegram que responde perguntas sobre mim (Augusto) a partir de uma base de conhecimento, usando LangChain + ChromaDB para recuperar o contexto e a API da Groq para gerar a resposta. Quando a base não tem informação relevante, o bot busca na web com a SerpApi.

## Funcionalidades

- Comando `/start` com mensagem de boas-vindas.
- Responde a qualquer mensagem de texto (que não seja comando).
- Base de conhecimento carregada de `base_de_conhecimento.txt` (o código também aceita arquivos `.pdf`), dividida em trechos de 1000 caracteres e indexada com embeddings `sentence-transformers/all-MiniLM-L6-v2` no ChromaDB.
- Busca os 3 trechos mais similares; se algum passar do limiar de relevância, o melhor trecho é enviado como contexto ao modelo `llama3-8b-8192` (Groq).
- Contingência: sem trecho relevante, pesquisa a pergunta na SerpApi e devolve título, resumo e link do primeiro resultado.
- Logs das consultas e dos scores de similaridade no terminal.

## Estrutura do Projeto

```
python-telegram-bot/
├── base_de_conhecimento.txt
├── config.py
├── main.py
└── requirements.txt
```

- `base_de_conhecimento.txt`: texto com a base de conhecimento.
- `config.py`: carrega as variáveis de ambiente (via `python-dotenv`) e valida se todas estão definidas.
- `main.py`: lógica do bot, busca na base e requisições à Groq e à SerpApi.
- `requirements.txt`: dependências do projeto.

## Requisitos

- Python 3.9 ou superior (exigido pelas versões atuais do `python-telegram-bot`)
- pip
- Um bot criado no Telegram pelo [@BotFather](https://t.me/BotFather) (para obter o token)
- Chaves de API da [Groq](https://console.groq.com/) e da [SerpApi](https://serpapi.com/)

## Instalação

1. Clone o repositório:

```bash
git clone https://github.com/skti-dev/python-telegram-bot.git
cd python-telegram-bot
```

2. Crie e ative um ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate   # No Windows: venv\Scripts\activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Copie o arquivo de exemplo e preencha suas chaves:

```bash
cp .env.example .env
```

## Uso

1. Execute o bot:

```bash
python main.py
```

2. Envie uma mensagem para o seu bot no Telegram (comece com `/start`). O bot roda em modo *polling* até ser interrompido.

## Variáveis de Ambiente

Todas são obrigatórias; o `config.py` interrompe a execução se alguma estiver vazia.

| Variável           | Descrição                                               |
| ------------------ | ------------------------------------------------------- |
| `TELEGRAM_API_KEY` | Token do bot gerado pelo @BotFather.                    |
| `GROQ_API_KEY`     | Chave da API da Groq usada para gerar as respostas.     |
| `SERPAPI_API_KEY`  | Chave da SerpApi usada na busca web de contingência.    |

## Personalização

- Para alterar a base de conhecimento, edite `base_de_conhecimento.txt`. Para usar um PDF, ajuste o caminho `file_path` em `main.py` para apontar para o arquivo `.pdf`.

## Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

> Desenvolvido por _Augusto Seabra_
