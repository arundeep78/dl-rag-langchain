from dotenv import load_dotenv, find_dotenv
_ = load_dotenv(find_dotenv())


from langchain_chroma import Chroma

persist_loc = 'docs/chroma/'

from langchain_core.embeddings import DeterministicFakeEmbedding

embeddings = DeterministicFakeEmbedding(size=4096)

vector_store = Chroma(persist_directory=persist_loc, embedding_function=embeddings)
vector_store._collection.count()

docs = vector_store.similarity_search("What is MATLAB?", k=3)

len(docs)

from langgraph.checkpoint.memory import InMemorySaver

checkpointer = InMemorySaver()

from langchain.chat_models import init_chat_model

chat_model = init_chat_model(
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
    model=chat_model,
    tools=[],
    prompt=prompt_with_context,
    checkpointer=checkpointer,
)

config = {"configurable": {"thread_id": "1"}}

for step in agent.stream(
    {"messages": [("user", "Is probability a class topic?")]},
    stream_mode="values",
    config=config
):
    step["messages"][-1].pretty_print()


for step in agent.stream(
    {"messages": [("user", "what does it mean by this algorithm?")]},
    stream_mode="values",
    config=config
):
    step["messages"][-1].pretty_print()

agent.get_state(config)