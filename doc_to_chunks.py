from unittest import loader
from dotenv import load_dotenv, find_dotenv

_ = load_dotenv(find_dotenv())

from langchain.text_splitter import RecursiveCharacterTextSplitter, CharacterTextSplitter

chunk_size = 26
chunk_overlap = 4

r_splitter = RecursiveCharacterTextSplitter(
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap
)

c_splitter = CharacterTextSplitter(
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap
)

text1 = 'abcdefghijklmnopqrstuvwxyz'

r_chunks = r_splitter.split_text(text1)
c_chunks = c_splitter.split_text(text1)
r_chunks
c_chunks

text2 = 'abcdefghijklmnopqrstuvwxyzabcdefg'

r_chunks = r_splitter.split_text(text2)
c_chunks = c_splitter.split_text(text2)

r_chunks
c_chunks

text3 = "a b c d e f g h i j k l m n o p q r s t u v w x y z"
r_chunks = r_splitter.split_text(text3)
c_chunks = c_splitter.split_text(text3)

r_chunks
c_chunks

c_splitter2 = CharacterTextSplitter(
    chunk_size=chunk_size,
    chunk_overlap=chunk_overlap,
    separator=" "
)
c_chunks2 = c_splitter2.split_text(text3)
c_chunks2


some_text = """When writing documents, writers will use document structure to group content. \
This can convey to the reader, which idea's are related. For example, closely related ideas \
are in sentances. Similar ideas are in paragraphs. Paragraphs form a document. \n\n  \
Paragraphs are often delimited with a carriage return or two carriage returns. \
Carriage returns are the "backslash n" you see embedded in this string. \
Sentences have a period at the end, but also, have a space.\
and words are separated by space."""

c_splitter=CharacterTextSplitter(
    chunk_size=450,
    chunk_overlap=0,
    separator=" "
)  
c_chunks = c_splitter.split_text(some_text)
len(c_chunks)

print(c_chunks)

r_splitter=RecursiveCharacterTextSplitter(
    chunk_size=450,
    chunk_overlap=0,
)
r_chunks = r_splitter.split_text(some_text)
len(r_chunks)

print(r_chunks)


r_splitter=RecursiveCharacterTextSplitter(
    chunk_size=150,
    chunk_overlap=0,
    separators=["\n\n", "\n", ".", " ", ""]
)

r_chunks = r_splitter.split_text(some_text)
len(r_chunks)
print(r_chunks)


r_splitter=RecursiveCharacterTextSplitter(
    chunk_size=150,
    chunk_overlap=0,
    separators=["\n\n", "\n", "?<=\\.", " ", ""]
)

r_chunks = r_splitter.split_text(some_text)
len(r_chunks)
print(r_chunks)



from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("docs/pdf/MachineLearning-Lecture01.pdf")

pages = loader.load()

text_splitter = CharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150,
    separator="\n",
    length_function=len
)

chunks = text_splitter.split_documents(pages)
len(chunks)
first_chunk = chunks[0]
type(first_chunk)
print(first_chunk.page_content)
print(first_chunk.metadata)     
len(first_chunk.page_content)


from langchain.text_splitter import TokenTextSplitter

text_splitter = TokenTextSplitter(chunk_size=1, chunk_overlap=0)

text1 = "foo bar bazzyfoo"

text_splitter.split_text(text1)

text_splitter = TokenTextSplitter(chunk_size=10, chunk_overlap=0)
text_splitter.split_text(text1)

token_chunks = text_splitter.split_documents(pages)
len(token_chunks)