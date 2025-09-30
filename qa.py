from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv())


persist_loc = 'docs/chroma/'

from langchain_chroma import Chroma

from langchain_core.embeddings import DeterministicFakeEmbedding

embeddings = DeterministicFakeEmbedding(size=4096)

vector_store = Chroma(persist_directory=persist_loc, embedding_function=embeddings)

vector_store._collection.count()

question= "What is the major topic of this class?"

docs = vector_store.similarity_search(question, k=3)
len(docs)


# retrieval qa chain

from langchain.chat_models import init_chat_model

llm = init_chat_model(
    "anthropic:claude-3-7-sonnet-latest",
    temperature=0,
)


from langchain.agents import create_agent, AgentState

from langchain_core.messages import MessageLikeRepresentation


def prompt_with_context(state: AgentState) -> list[MessageLikeRepresentation]:
   """ Add retreived documents to the state messages as context """
   last_query = state["messages"][-1].content
   retrieved_docs = vector_store.similarity_search(last_query, k=2)
   context = "\n\n".join([doc.page_content for doc in retrieved_docs])
   system_message = f"""You are a helpful AI assistant. Use the following pieces of context
   to answer the question at the end. If you don't know the answer, just say that you don't know, don't try to make up an answer.
   {context}
   Question: {last_query}
   """
   return [("system", system_message)] + state["messages"]

agent = create_agent(
    model=llm,
    tools=[],
    prompt=prompt_with_context,
)

for step in agent.stream(
    {"messages": [("user", question)]},
    stream_mode="values"
):
    step["messages"][-1].pretty_print()

question = "Explain me more about that function?"


for step in agent.stream(
    {"messages": [("user", question)]},
    stream_mode="values"
):
    step["messages"][-1].pretty_print()

agent.get_state(agent.config)