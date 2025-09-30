from dotenv import load_dotenv, find_dotenv
from openai import embeddings
_ = load_dotenv(find_dotenv())

persist_loc = 'docs/chroma/'

from langchain_chroma import Chroma
from langchain_core.embeddings import DeterministicFakeEmbedding

embeddings = DeterministicFakeEmbedding(size=4096)

vector_store = Chroma(persist_directory=persist_loc, embedding_function=embeddings)

vector_store._collection.count()


question= "What is MATLAB?"

docs = vector_store.similarity_search(question, k=3)

for doc in docs:
    print(doc.page_content[:500])
    print("-----")


docs = vector_store.max_marginal_relevance_search(question, k=3, fetch_k=10)

for doc in docs:
    print(doc.page_content[:500])
    print("-----")

docs[2].metadata




question = "what did they say about regression in the third lecture?"

docs = vector_store.similarity_search(question, k=3,
                                      filter={"source":  "docs/pdf/MachineLearning-Lecture03.pdf"})


for doc in docs:
    print(doc.metadata['source'])
    print(doc.page_content[:500])
    print("-----")  


