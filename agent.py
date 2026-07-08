import os
from dotenv import load_dotenv
load_dotenv() 
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langchain.agents import create_agent
import math
model = init_chat_model("groq:openai/gpt-oss-120b",temperature = 0)                         # Step 1 : Initialize the model
system_prompt = """
You are a helpful Math AI agent.

Use the available tools whenever appropriate.

For multi-step problems:
- Solve the problem one step at a time.
- Use the output of each tool as the input to the next tool.
- Never reuse an older intermediate value when a newer tool output is available.
- Do not perform arithmetic yourself when a suitable tool exists.
- Base your final answer only on the latest tool results.
"""

@tool                                                                           # Step 2 : Define your tools               
def add(a:float, b:float)->float:
    """Add two numbers together. Use for addition operations"""
    return a+b
@tool
def multiply(a:float, b:float)->float:
    """Multiply two numbers together. Use for multiplication operation"""
    return a*b
@tool
def divide(a:float, b:float)->float:
    """Divide the first number by second. Returns error if dividing by zero"""
    if b==0:
        return "Error : Cannot divide by zero"
    return a/b
@tool
def square_root(number:float)->float:
    """Calculate the square root of the number"""
    if number < 0:
        return "Error : Cannot take square root of a negative number"
    return math.sqrt(number)
tools = [add, multiply, divide, square_root]
agent = create_agent(model = model, tools = tools)                          # Step 3 : Create the agent
def run_agent(question:str):                                                # Step 4 : Run the agent
    """Run the agent and print the execution trace"""
    print(f"\U0001F642 User : {question}")
    print("-"*100)
    result = agent.invoke({"messages":[("system",system_prompt),("user",question)]})
    print("\U0001F50E Clean Agent Execution Trace")                                                    # Trace
    print("-"*100)
    step = 1
    for msg in result["messages"]:
        if msg.type == "system":
            continue
        elif msg.type == "human":                                             # Human message = original user question
            print(f"{step}. User Asked : ")
            print(f"{msg.content}")
            step+=1
        elif msg.type == "ai" and getattr(msg,"tool_calls",None):           # AI message with tool_calls = agent decided to use tool
            for tool_call in msg.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                print(f"{step}. Agent decision : ")
                print(f"I need to use the tool : {tool_name}")
                print(f"Tool input : {tool_args}")
                step+=1
        elif msg.type == "tool":                                             # Tool message = result returned by tool
            print(f"{step}. Tool observation : ")
            print(f"Tool returned {msg.content}")
            step+=1
        elif msg.type == "ai" and msg.content:                               # Final answer by AI
            print(f"{step}. Final answer : ")
            print(f"{msg.content}")
            step+=1
    print("="*100)

run_agent(input("Hello, What do you want to know today? "))
