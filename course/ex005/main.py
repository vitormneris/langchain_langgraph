from rich import print

from langchain_core.messages import HumanMessage, SystemMessage, BaseMessage
from langgraph.graph.state import RunnableConfig

from prompts import SYSTEM_MESSAGE
from graph import build_graph

if __name__ == "__main__":
    config = RunnableConfig(configurable={"thread_id": 1})
    graph = build_graph()
    all_messages: list[BaseMessage] = []
    
    while True:
        user_input: str = input("Insira a mensagem (q para sair): ")
        if user_input.lower() in ["q", "quit"]:
            break
        
        human_message = HumanMessage(user_input)
        system_message = SystemMessage(SYSTEM_MESSAGE)
        current_loop_messages = [ human_message ]
        
        if len(all_messages) == 0:
            current_loop_messages = [system_message, human_message]
        
        response = graph.invoke( { "messages": current_loop_messages }, config=config )
        print(f"AI: {response["messages"][-1].content}")
        
        all_messages = response["messages"] 
