from langchain_community.graphs import Neo4jGraph
from langchain_ollama.embeddings import OllamaEmbeddings
from dotenv import load_dotenv
import os, warnings 
from langchain_community.llms import Ollama
from langchain_ollama.llms import OllamaLLM
from crewai import LLM
from dotenv import load_dotenv

load_dotenv()
# Suppress the torch vmap warning specifically
warnings.filterwarnings(
    "ignore", 
    category=FutureWarning, 
    module="inFairness.utils.ndcg"
)
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

import logging
logging.getLogger("neo4j").setLevel(logging.ERROR)  # Adjust 'neo4j' logger to show only errors
logging.getLogger("inFairness").setLevel(logging.ERROR)  # Similar for 'inFairness'

warnings.filterwarnings("ignore", message=".*Neo.ClientNotification.Statement.FeatureDeprecationWarning.*")

kg = Neo4jGraph(
    url=os.environ.get("NEO4J_URI"), 
    username=os.environ.get("NEO4J_USERNAME"), 
    password=os.environ.get("NEO4J_PASSWORD"), 
    database=os.environ.get("NEO4J_DATABASE")
)

ollama_emb = OllamaEmbeddings(
    # model="nomic-embed-text:latest",
    # model="ollama/mistral-large:latest",
    model="rjmalagon/gte-qwen2-7b-instruct-embed-f16:latest"
    # model="llama3.1",
)



# Default used llms -> 
# default_llm = LLM(model="ollama/llama3.1:70b", 
#                   base_url="http://localhost:11434", 
#                   seed=42,)

# llm_for_pydantic = LLM(model="ollama/mistral-large:latest", base_url="http://localhost:11434")

default_llm = LLM(model = os.getenv("OPENAI_MODEL_NAME"), 
                #   temperature=0.7,
                  base_url="https://api.openai.com/v1",
                  api_key=os.getenv("OPENAI_API_KEY")
                )
llm_for_pydantic = default_llm


# ---------------------------------
# default_llm = LLM(model="ollama/mistral-large:latest", base_url="http://localhost:11434")
# default_llm = LLM(model="ollama/llama3.1:70b", base_url="http://localhost:11434")
# default_llm = LLM(model="ollama/codestral:lastest", base_url="http://localhost:11434")
# llm_for_pydantic = default_llm
# llm_for_pydantic = LLM(model="ollama/codestral:lastest", base_url="http://localhost:11434")
# ---------------------------------
# default_llm = OllamaLLM(model="mistral-large:latest")
# default_llm = Ollama(model="mixtral")
# codestrall = Ollama(model='codestral:latest')
# mixtral8x22 = Ollama(model='mixtral:8x22b-instruct')
# llama3x70b_depr = Ollama(model='llama3:70b')
# llama3x70b = LLM(model="ollama/llama3:70b", base_url="http://localhost:11434")
