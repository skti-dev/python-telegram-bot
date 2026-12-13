# Bot de Telegram com RAG

Bot de Telegram que responde perguntas sobre o autor a partir de uma base de conhecimento e, quando não encontra, pesquisa na web.

![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776ab?logo=python&logoColor=white)
![Telegram](https://img.shields.io/badge/Telegram-bot-26a5e4?logo=telegram&logoColor=white)
![LangChain 0.3](https://img.shields.io/badge/LangChain-0.3-1c3c3c?logo=langchain&logoColor=white)
[![Licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-blue)](LICENSE)

![Conversa no Telegram em que o bot se apresenta em resposta a um cumprimento](docs/images/conversa.png)

[Ver outros projetos no hub](https://skti-dev.github.io/portfolio-vue-3/) · [Versão web (python-chatbot)](https://github.com/skti-dev/python-chatbot)

## Sobre

Exemplo de RAG para quem quer um bot que responda a partir do próprio texto: troque a base de conhecimento e use. Precisa de um token de bot do Telegram e de chaves da Groq e da SerpApi.

> **Antes de rodar:** o modelo `llama3-8b-8192`, configurado em `main.py`, foi [desativado pela Groq](https://console.groq.com/docs/deprecations). Troque-o por um modelo disponível na sua conta.

| Facilidade de uso | Status |
|---|---|
| Abre e usa | Funcional |

## Funcionalidades

- Comando `/start` com mensagem de boas-vindas.
- Responde a mensagens de texto.
- Indexa `base_de_conhecimento.txt` (o código também aceita PDF) no ChromaDB, com embeddings `all-MiniLM-L6-v2`.
- Busca os 3 trechos mais parecidos e envia o melhor como contexto ao modelo da Groq.
- Sem trecho relevante, pesquisa na SerpApi e devolve título, resumo e link do primeiro resultado.
- Registra no terminal as consultas e os scores de similaridade.

## Como usar

### Rodar localmente

Requisitos: [Python](https://www.python.org/) 3.10 ou mais novo, pip, um bot criado no [@BotFather](https://t.me/BotFather) e chaves da [Groq](https://console.groq.com/) e da [SerpApi](https://serpapi.com/).

```bash
git clone https://github.com/skti-dev/python-telegram-bot.git
cd python-telegram-bot
python -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt "langchain<0.4" "langchain-community<0.4"
cp .env.example .env        # preencha as três chaves
python main.py
```

Envie `/start` ao seu bot no Telegram. Ele roda em modo *polling* até ser interrompido. `requirements.txt` não fixa versões; o código usa importações do LangChain 0.3, por isso o limite no `pip install`.

| Comando | O que faz |
|---|---|
| `python main.py` | Inicia o bot |

Para usar o seu conteúdo, substitua o texto de `base_de_conhecimento.txt`. O índice vetorial é criado em `chroma_db/` ao iniciar o bot (a pasta fica fora do git); apague-a ao trocar o texto para não misturar com o índice anterior. Para usar um PDF, ajuste `file_path` em `main.py`.

## Configuração

```bash
cp .env.example .env
```

| Variável | Obrigatória | Para que serve |
|---|---|---|
| `TELEGRAM_API_KEY` | Sim | Token do bot, gerado pelo @BotFather |
| `GROQ_API_KEY` | Sim | Geração das respostas |
| `SERPAPI_API_KEY` | Sim | Busca web quando a base não tem a resposta |

## Stack

- [python-telegram-bot](https://python-telegram-bot.org/)
- [LangChain](https://www.langchain.com/) e [ChromaDB](https://www.trychroma.com/)
- sentence-transformers (embeddings)
- [Groq](https://groq.com/) e [SerpApi](https://serpapi.com/)

## Estrutura

```
main.py                    # bot, busca na base e chamadas às APIs
config.py                  # leitura e validação das variáveis
base_de_conhecimento.txt   # conteúdo consultado
chroma_db/                 # índice vetorial (gerado ao rodar, fora do git)
```

## Licença

Código sob a licença MIT. Veja [`LICENSE`](LICENSE).

---

Feito por [Augusto Seabra](https://github.com/skti-dev) · parte do [hub de projetos](https://skti-dev.github.io/portfolio-vue-3/)
