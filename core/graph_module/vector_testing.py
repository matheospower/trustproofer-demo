from core.config.connections_config import *
from typing import List
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Neo4jVector


ollama_emb = OllamaEmbeddings(
    model="nomic-embed-text:latest",
)
ollama_emb = OllamaEmbeddings(
    model="rjmalagon/gte-qwen2-7b-instruct-embed-f16:latest",
)


def create_node_embeddings(index_name: str, node_label: str, text_node_properties: List[str],
                           embedding_node_property: str, embedding=ollama_emb):
    existing_graph = Neo4jVector.from_existing_graph(
        embedding=embedding,
        url=NEO4J_URI,
        username=NEO4J_USERNAME,
        password=NEO4J_PASSWORD,
        index_name=index_name,
        node_label=node_label,
        text_node_properties=text_node_properties,
        embedding_node_property=embedding_node_property,
    )


def create_method_embeddings():
    create_node_embeddings(index_name="method_index",
                           node_label="METHOD",
                           text_node_properties=["name", "additional_info", "lifecycle_info"],
                           embedding_node_property="embedding")


create_method_embeddings()
# existing_graph = Neo4jVector.from_existing_graph(
#     embedding=ollama_emb,
#     url=NEO4J_URI,
#     username=NEO4J_USERNAME,
#     password=NEO4J_PASSWORD,
#     index_name="method_index",
#     node_label="METHOD",
#     text_node_properties=["name", "additional_info", "lifecycle_info"],
#     embedding_node_property="embedding",
# )
# existing_graph.similarity_search("What is fairness?", k=1)

# existing_index_return = Neo4jVector.from_existing_index(
#     ollama_emb,
#     url=NEO4J_URI,
#     username=NEO4J_USERNAME,
#     password=NEO4J_PASSWORD,
#     database="neo4j",
#     index_name="method_index",
#     text_node_property="embedding",
#     # retrieval_query=retrieval_query,
# )

# existing_index_return.similarity_search("What is fairness?", k=1)


existing_index_return = Neo4jVector.from_existing_graph(
    ollama_emb,
    url=NEO4J_URI,
    username=NEO4J_USERNAME,
    password=NEO4J_PASSWORD,
    database="neo4j",
    index_name="method_index",
    text_node_property="embedding",
    node_label="METHOD",
    text_node_properties=["name", "additional_info", "lifecycle_info"],
    embedding_node_property="embedding",
)

# retriever = existing_index_return.as_retriever()
#
# chain = RetrievalQAWithSourcesChain.from_chain_type(
#     Ollama(model="mixtral"),
#     chain_type="stuff",
#     retriever=retriever
# )
#
#
# def prettychain(question: str) -> str:
#     """Pretty print the chain's response to a question"""
#     response = chain({"question": question},
#                      return_only_outputs=True, )
#     print(textwrap.fill(response['answer'], 60))
#
#
# question = "What is a method?"
# # prettychain(question)

#
# chain = GraphCypherQAChain.from_llm(
#     Ollama(model="mixtral"), graph=kg, verbose=True,
# )
#
# chain.run("""
# Which methods are for stage Develop?
# """)

emb_query = ollama_emb.embed_query("Which methods are related to fairness?")
emb_query = ollama_emb.embed_query("News institutions and journalists increasingly use AI-based tools to help them "
                                   "avoid spreading disinformation and publishing unchecked information.  ANA media "
                                   "organisation has set up an AI-driven quality control system that ensures "
                                   "systematic monitoring, investigating, and reporting on disinformation. The core "
                                   "of the quality control system is the Truly Media tool that supports journalists "
                                   "with the fact-checking and verification tasks on the information they receive and "
                                   "propagate through their journalism. TrulyMedia was co-developed by ATC and "
                                   "Deutsche Welle (www.truly.media) and it is used by several major media "
                                   "organisations in Europe and beyond, including the European Digital Media "
                                   "Observatory, EDMO.  Journalists and/or fact checkers of ANA work every day to "
                                   "deliver accurate news to a wide range of outlets around Greece, but they are also "
                                   "investing part of their time in running a fact-checking service. They want to be "
                                   "able to monitor disinformation narratives and come up with an assessment, "
                                   "in a fast and effective manner. By using the AI features of Truly Media, "
                                   "ATC’s collaborative platform, they are equipped with the tools and the steps "
                                   "necessary to reach a solid conclusion. Disinformation is one of the primary "
                                   "dangers to the world’s prosperity, as it directly affects the ability of the "
                                   "public to make crucial decisions based on facts. Subsequently, it’s in the "
                                   "interest of any highly acclaimed media outlet to fact-check their content or to "
                                   "inform their audience about narratives that appear widely online and might emerge "
                                   "as a direct danger to their readers’ state of knowledge.   This use-case will "
                                   "focus on a dominant disinformation narrative, e.g., COVID-19, to pilot the "
                                   "results of THEMIS 5.0. In this context, the use case will allow journalists "
                                   "tasked with news verification to optimise the trustworthiness of the Truly Media "
                                   "AI services. Moreover, THEMIS 5.0 will ensure that Truly Media AI services "
                                   "balance the socio-technical organizational constraints for news production, "
                                   "resulting in the societal benefits of wider understanding and mitigation of the "
                                   "threat of disinformation. Partner ATC will lead the technical support to this Use "
                                   "Case.")

# emb_query = ollama_emb.embed_query("Port logistics entails the involvement of a multitude of agents that must "
#                                    "coordinate efficiently. By predicting the Estimated Time of vessel Arrival (ETA) "
#                                    "and its adoption by the different agents that make up the port-logistic chain, "
#                                    "we can obtain a series of benefits such as: improving the efficiency of the "
#                                    "different actors, reducing traffic congestion in the port, facilitating port "
#                                    "traffic control operations, etc. Port of Valencia believes that using THEMIS 5.0 "
#                                    "will benefit us greatly by facilitating user adoption and ensuring that the "
#                                    "systems are not biased and do not harm or benefit any agent. Errors in the "
#                                    "accuracy of the prediction of ETA can have significant and unfavourable "
#                                    "consequences. For example, they could cause errors in the planning of resources "
#                                    "in container terminals, resulting in delays in operations and economic losses. "
#                                    "The ETA of vessels can be used to communicate to vessels en route to the Port of "
#                                    "Valencia to delay arrival to avoid waiting in the anchorage area. An error in the "
#                                    "prediction could result in excessive arrival delays but could also cause "
#                                    "prolonged stays of the vessels in the anchorage area, which would have an impact "
#                                    "on greenhouse emissions to the city. Additionally, this situation could result in "
#                                    "trucks arriving at the port prematurely for container delivery or removal, "
#                                    "leading to unwarranted congestion on various port roads. This congestion poses "
#                                    "challenges for trucks that genuinely require timely access for import and export "
#                                    "operations. Furthermore, erroneous ETA predictions can cause controversy among "
#                                    "the involved agents such as maritime agencies, which generally provide an ETA "
#                                    "established by the captain of the vessel. As a parameter to be considered for the "
#                                    "planning of nautical services (e.g. pilotage and towing) to attend a specific "
#                                    "vessel, the ETA corrected by the AI system may cause the decision to attend "
#                                    "another vessel from another shipping company different from the one initially "
#                                    "pre-established by the original ETA, causing discontent among shipping companies "
#                                    "and the port.")
# print(emb_query)

response = kg.query("""
CALL db.index.vector.queryNodes(
  'method_index', // index name
  3, // topK neighbors to return
  $data //input vector
)
YIELD node, score
RETURN node.index AS index, score, node.name, ID(node) as id
""", {'data': emb_query})

print(response)
