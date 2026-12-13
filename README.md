# Bot de Telegram com RAG

Bot de Telegram que responde perguntas sobre o autor a partir de uma base de conhecimento e, quando não encontra, pesquisa na web.

![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776ab?logo=python&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-bot-26a5e4?logo=telegram&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-RAG-1c3c3c?logo=langchain&logoColor=white)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue)](LICENSE)

![Conversa no Telegram em que o bot se apresenta em resposta a um cumprimento](docs/images/conversa.png)

[Ver outros projetos no hub](https://skti-dev.github.io/portfolio-vue-3/) · [Versão web (python-chatbot)](https://github.com/skti-dev/python-chatbot)

## Sobre

Exemplo de RAG para quem quer um bot que responda a partir do próprio texto: troque a base de conhecimento e use. Precisa de um token de bot do Telegram e de chaves da Groq e da SerpApi.

| Facilidade de uso | Status |
|---|---|
| Abre e usa | Funcional |

## Funcionalidades

- Comando `/start` com mensagem de boas-vindas.
- Responde a mensagens de texto.
- Indexa `base_de_conhecimento.txt` (o código também aceita PDF) em memória no ChromaDB ao iniciar, com embeddings `all-MiniLM-L6-v2` (versão ONNX do próprio Chroma, sem PyTorch).
- Busca os 3 trechos mais parecidos e envia como contexto ao modelo da Groq (`openai/gpt-oss-20b` por padrão).
- Se o modelo indicar que a resposta não está na base, pesquisa na SerpApi e devolve título, resumo e link do primeiro resultado.
- Registra no terminal cada consulta e se ela foi respondida pela base.

## Como usar

### Rodar localmente

Requisitos: [Python](https://www.python.org/) 3.10 ou mais novo, pip, um bot criado no [@BotFather](https://t.me/BotFather) e chaves da [Groq](https://console.groq.com/) e da [SerpApi](https://serpapi.com/).

```bash
git clone https://github.com/skti-dev/python-telegram-bot.git
cd python-telegram-bot
python -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # preencha as três chaves
python main.py
```

Envie `/start` ao seu bot no Telegram. Ele roda em modo *polling* até ser interrompido.

| Comando | O que faz |
|---|---|
| `python main.py` | Inicia o bot |

Para usar o seu conteúdo, substitua o texto de `base_de_conhecimento.txt`. O índice vetorial é criado em memória a cada início do bot, então basta reiniciá-lo depois de trocar o texto. Para usar um PDF, ajuste `file_path` em `main.py`.

## Configuração

```bash
cp .env.example .env
```

| Variável | Obrigatória | Para que serve |
|---|---|---|
| `TELEGRAM_API_KEY` | Sim | Token do bot, gerado pelo @BotFather |
| `GROQ_API_KEY` | Sim | Geração das respostas |
| `SERPAPI_API_KEY` | Sim | Busca web quando a base não tem a resposta |
| `GROQ_MODEL` | Não | Modelo da Groq (padrão `openai/gpt-oss-20b`); troque se ele for [descontinuado](https://console.groq.com/docs/deprecations) |

## Stack

- [python-telegram-bot](https://python-telegram-bot.org/)
- [LangChain](https://www.langchain.com/) e [ChromaDB](https://www.trychroma.com/)
- Embeddings `all-MiniLM-L6-v2` (ONNX, via ChromaDB)
- [Groq](https://groq.com/) e [SerpApi](https://serpapi.com/)

## Estrutura

```
main.py                    # bot, busca na base e chamadas às APIs
config.py                  # leitura e validação das variáveis
base_de_conhecimento.txt   # conteúdo consultado
```

## Licença

Código sob a licença MIT. Veja [`LICENSE`](LICENSE).

---

Feito por [Augusto Seabra](https://github.com/skti-dev) · parte do [hub de projetos](https://skti-dev.github.io/portfolio-vue-3/)
