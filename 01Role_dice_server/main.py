import random
from fastmcp import FastMCP

mcp = FastMCP("Role Dice & Calculator Server")

@mcp.tool("role_dice")
def role_dice(num_dice: int, num_sides: int) -> list[int]:
    return [random.randint(1, num_sides) for _ in range(num_dice)]

@mcp.tool("add_number")
def add_number(a: float, b: float) -> float:
    """Give tow number and perform addand return the result."""
    
    """For addition, return a + b"""
    result = a + b
    
    return result

    
    
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
