import logging
import asyncio
import os
import requests
from config import TELEGRAM_API_KEY, GROQ_API_KEY, GROQ_MODEL, SERPAPI_API_KEY
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from groq import AsyncGroq
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, 'base_de_conhecimento.txt')

# Resposta combinada com o modelo para "não está na base": aí o bot busca na web.
NO_ANSWER = 'SEM_RESPOSTA'

SYSTEM_PROMPT = (
  'Você é o bot do Augusto no Telegram. Responda em português, de forma curta e direta, '
  'usando apenas as informações da base de conhecimento enviada junto com a pergunta. '
  f'Se a resposta não estiver na base, responda só com {NO_ANSWER}.'
)

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

groq_client = AsyncGroq(api_key=GROQ_API_KEY)


class MiniLMEmbeddings(Embeddings):
  """Embeddings all-MiniLM-L6-v2 do próprio ChromaDB (ONNX, sem PyTorch)."""

  def __init__(self):
    self._embed = DefaultEmbeddingFunction()

  def embed_documents(self, texts):
    return [list(map(float, vector)) for vector in self._embed(texts)]

  def embed_query(self, text):
    return self.embed_documents([text])[0]


def load_knowledge_base(path):
  if path.endswith('.pdf'):
    text = '\n'.join(page.extract_text() or '' for page in PdfReader(path).pages)
  elif path.endswith('.txt'):
    with open(path, encoding='utf-8') as file:
      text = file.read()
  else:
    raise ValueError('Formato de arquivo não suportado')

  documents = [Document(page_content=text, metadata={'source': os.path.basename(path)})]
  text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
  texts = text_splitter.split_documents(documents)

  # Índice em memória, criado uma vez ao iniciar o bot
  return Chroma.from_documents(
    texts,
    MiniLMEmbeddings(),
    collection_name='base_de_conhecimento',
  )


knowledge_base = None


def search_web(query):
  url = 'https://serpapi.com/search'
  params = {
    'q': query,
    'api_key': SERPAPI_API_KEY
  }

  response = requests.get(url, params=params, timeout=15)
  if response.status_code == 200:
    return response.json()
  else:
    return None

async def start(update, context):
  await update.message.reply_text('Olá! Eu sou o Bot do Augusto! Posso te ajudar com informações sobre o Augusto e qualquer outra busca que você precisar.')

async def respond(update, context):
  user_message = update.message.text

  try:
    relevant_docs = knowledge_base.similarity_search(user_message, k=3)
    prompt_context = '\n'.join(doc.page_content for doc in relevant_docs)
    prompt = f"Base de conhecimento:\n{prompt_context}\n\nPergunta: {user_message}"

    chat_completion = await groq_client.chat.completions.create(
      messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt},
      ],
      model=GROQ_MODEL,
      temperature=0.3,
      max_tokens=1024
    )
    response = (chat_completion.choices[0].message.content or '').strip()
    logger.info(f"Consulta: '{user_message}' - respondida pela base: {NO_ANSWER not in response}")

    if response and NO_ANSWER not in response:
      await update.message.reply_text(response)
    else:
      await update.message.reply_text("Não encontrei informações relevantes na minha base. Vou pesquisar na web...")
      web_result = await asyncio.to_thread(search_web, user_message)
      if web_result:
        search_results = web_result.get('organic_results', [])
        if search_results:
          top_result = search_results[0]
          web_response = f'Eu não sei a resposta para sua pergunta, mas encontrei isso na web:\n\n{top_result["title"]}\n{top_result.get("snippet", "")}\n{top_result["link"]}'
          await update.message.reply_text(web_response)
        else:
          web_response = 'Desculpe, não consegui encontrar nada na web.'
          await update.message.reply_text(web_response)
      else:
        await update.message.reply_text("Desculpe, não consegui acessar a web para buscar informações.")

  except Exception as e:
    logger.error(f"Erro ao responder: {e!r}")
    await update.message.reply_text("Desculpe, tive um problema ao processar sua mensagem.")

async def main():
  global knowledge_base
  try:
    if not os.path.exists(file_path):
      raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")
    knowledge_base = load_knowledge_base(file_path)
    logger.info(f"Base de conhecimento carregada. Modelo da Groq: {GROQ_MODEL}")

    application = ApplicationBuilder().token(TELEGRAM_API_KEY).build()

    application.add_handler(CommandHandler('start', start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, respond))

    await application.initialize()
    await application.start()
    await application.updater.start_polling()

    logger.info("Bot está rodando...")
    while True:
      await asyncio.sleep(3600)

  except Exception as e:
    logger.error(f"Erro fatal: {e!r}")
  finally:
    if 'application' in locals():
      await application.updater.stop()
      await application.stop()
      await application.shutdown()

if __name__ == '__main__':
  asyncio.run(main())
