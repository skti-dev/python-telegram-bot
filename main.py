import logging
import asyncio
import os
import requests
from config import TELEGRAM_API_KEY, GROQ_API_KEY, SERPAPI_API_KEY
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from groq import Groq
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.document_loaders import PyPDFLoader, TextLoader

script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, 'base_de_conhecimento.txt')
chroma_db_dir = os.path.join(script_dir, 'chroma_db')

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

groq_client = Groq(api_key=GROQ_API_KEY)

def load_knowledge_base(path):
  embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
  
  if path.endswith('.pdf'):
    loader = PyPDFLoader(path)
  elif path.endswith('.txt'):
    loader = TextLoader(path)
  else:
    raise ValueError('Formato de arquivo não suportado')
  
  documents = loader.load()
  text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
  texts = text_splitter.split_documents(documents)
  
  vector_store = Chroma.from_documents(texts, embeddings, persist_directory=chroma_db_dir)
  vector_store.persist()
  return vector_store

def search_web(query):
  url = 'https://serpapi.com/search'
  params = {
    'q': query,
    'api_key': SERPAPI_API_KEY
  }
  
  response = requests.get(url, params=params)
  if response.status_code == 200:
    return response.json()
  else:
    return None

async def start(update, context):
  await update.message.reply_text('Olá! Eu sou o Bot do Augusto! Posso te ajudar com informações sobre o Augusto e qualquer outra busca que você precisar.')

async def respond(update, context):
  user_message = update.message.text
  
  try:
    knowledge_base = load_knowledge_base(file_path)
    
    results = knowledge_base.similarity_search_with_relevance_scores(user_message, k=3)
    
    relevant_docs = [doc for doc, score in results]
    scores = [score for doc, score in results]
    
    logger.info(f"Consulta: '{user_message}' - Scores: {scores}")
    
    similarity_threshold = -0.3 
    
    if any(score > similarity_threshold for score in scores):
      best_match_idx = scores.index(max(scores))
      prompt_context = relevant_docs[best_match_idx].page_content
      prompt = f"Base de conhecimento:\n{prompt_context}\n\nPergunta: {user_message}\nResposta:"

      chat_completion = groq_client.chat.completions.create(
        messages=[
          {
            "role": "user",
            "content": prompt
          }
        ],
        model="llama3-8b-8192",
        temperature=0.5,
        max_tokens=1024
      )
        
      response = chat_completion.choices[0].message.content
      await update.message.reply_text(response)
    else:
      await update.message.reply_text("Não encontrei informações relevantes na minha base. Vou pesquisar na web...")
      web_result = search_web(user_message)
      if web_result:
        search_results = web_result.get('organic_results', [])
        if search_results:
          top_result = search_results[0]
          web_response = f'Eu não sei a resposta para sua pergunta, mas encontrei isso na web:\n\n{top_result["title"]}\n{top_result["snippet"]}\n{top_result["link"]}'
          await update.message.reply_text(web_response)
        else:
          web_response = 'Desculpe, não consegui encontrar nada na web.'
          await update.message.reply_text(web_response)
      else:
        await update.message.reply_text("Desculpe, não consegui acessar a web para buscar informações.")
      
  except Exception as e:
    logger.error(f"Erro ao chamar Groq API: {e}")
    await update.message.reply_text("Desculpe, tive um problema ao processar sua mensagem.")

async def main():
  try:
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
    logger.error(f"Erro fatal: {e}")
  finally:
    if 'application' in locals():
      await application.stop()
      await application.shutdown()

if __name__ == '__main__':
  asyncio.run(main())