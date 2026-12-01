from langchain_core.messages import BaseMessage, SystemMessage

SYSTEM_MESSAGE: str = """
You are a helpful assistant. You have access to tools.
When the user asks for something, first look if you have a tool that solve that problem
"""
