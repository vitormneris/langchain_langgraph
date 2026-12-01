from langchain.chat_models import BaseChatModel, init_chat_model
# from langchain_ollama import ChatOllama

def load_llm() -> BaseChatModel:
    return init_chat_model("ollama:qwen2.5:3b")
