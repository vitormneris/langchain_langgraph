from unittest.mock import Base

from langchain.tools import tool, BaseTool

@tool
def multiply(a: float, b: float) -> float:
    """Multiply a * b and return the result
    
    Args:
        a: Float multiplicand
        b: Float multiplier
    
    Returns:
        The resulting float of the expression a * b
    """
    return a * b

TOOLS: list[BaseTool] = [multiply]
TOOLS_BY_NAME: dict[str, BaseTool] = {tool.name: tool for tool in TOOLS}