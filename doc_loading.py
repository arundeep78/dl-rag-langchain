from dotenv import load_dotenv, find_dotenv


_ = load_dotenv(find_dotenv())
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("docs/pdf/MachineLearning-Lecture01.pdf")

pages = loader.load()

chunks = loader.load_and_split()

page =pages[0]



from langchain_community.document_loaders import WebBaseLoader

web_docs = WebBaseLoader("https://en.wikipedia.org/wiki/Artificial_intelligence").load()

len(web_docs)
web_doc = web_docs[0]

