from dotenv import load_dotenv, find_dotenv

_ = load_dotenv(find_dotenv())

from langchain_community.document_loaders import PyPDFLoader

loaders = [
    PyPDFLoader("docs/pdf/MachineLearning-Lecture01.pdf"),
    PyPDFLoader("docs/pdf/MachineLearning-Lecture01.pdf"),
    PyPDFLoader("docs/pdf/MachineLearning-Lecture02.pdf"),
    PyPDFLoader("docs/pdf/MachineLearning-Lecture03.pdf"),
]

docs = []
for loader in loaders:
    docs.extend(loader.load())

len(docs)

# split into chunks
from langchain_text_splitters import RecursiveCharacterTextSplitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1500,
    chunk_overlap=150,
)

chunks = text_splitter.split_documents(docs)
len(chunks)

# embedding

from langchain_core.embeddings import DeterministicFakeEmbedding

embedding = DeterministicFakeEmbedding(size=4096)


#vector store

from langchain_chroma import Chroma

persist_directory = 'docs/chroma/'

vector_store = Chroma.from_documents(chunks, 
                                     embedding=embedding, 
                                     persist_directory=persist_directory)

type(vector_store)

vector_store._collection.count()

# simialry search

query = "What is machine learning?"
docs = vector_store.similarity_search(query, k=3)

docs[2].page_content[:500]

