import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage

# Load environment variables
load_dotenv()

# Define Tools
@tool
def multiply(a: int, b: int) -> int:
    """Multiplies two integers.
    
    Args:
        a: The first number.
        b: The second number.
    """
    print(f"[Tool exec] multiply({a}, {b})")
    return a * b

@tool
def get_current_weather(city: str) -> str:
    """Gets the current weather for a city.
    
    Args:
        city: The city name (e.g., Toledo, Foz do Iguaçu, Paris, London, New York, São Paulo).
    """
    print(f"[Tool exec] get_current_weather('{city}')")
    # Mock weather data for the exercise
    mock_weather = {
        "toledo": "26°C and sunny",
        "foz do iguaçu": "30°C and hot",
        "paris": "15°C and cloudy",
        "london": "12°C and drizzling",
        "new york": "20°C and sunny",
        "são paulo": "25°C and hot"
    }
    return mock_weather.get(city.lower(), "22°C and sunny")

# Initialize Model (OpenRouter)
api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key or api_key == "your_openrouter_api_key_here":
    print("❌ ERROR: OPENROUTER_API_KEY not found in .env file")
    print("Please add your sk-or-... key to the .env file")
    exit(1)

llm = ChatOpenAI(
    model="bytedance-seed/seed-1.6-flash",
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
    temperature=0,
    default_headers={
        "HTTP-Referer": "https://localhost:3000",
        "X-Title": "AI Engineer Phase 1",
    }
)

# Bind tools to the model
tools = [multiply, get_current_weather]
llm_with_tools = llm.bind_tools(tools)


if __name__ == "__main__":
    print("--- Interactive AI Agent (Phase 1) ---")
    print("Enter your question or 'exit' to quit.")
    
    # List to maintain conversation history
    chat_history = []
    
    while True:
        user_query = input("\nYou: ")
        
        if user_query.lower() in ["exit", "quit"]:
            break
            
        if not user_query.strip():
            continue
            
        # Add sub query to history
        chat_history.append(HumanMessage(content=user_query))
        
        # Agent execution
        print(f"\n🚀 Processing...")
        ai_msg = llm_with_tools.invoke(chat_history)
        chat_history.append(ai_msg)
        
        # Tool Loop
        iteration = 0
        while ai_msg.tool_calls:
            iteration += 1
            print(f"--- Iteration {iteration}: Executing tools ---")
            
            for tool_call in ai_msg.tool_calls:
                tool_name = tool_call["name"].lower()
                tool_args = tool_call["args"]
                
                print(f"🛠️  {tool_name}({tool_args})")
                
                if tool_name == "multiply":
                    tool_output = multiply.invoke(tool_args)
                elif tool_name == "get_current_weather":
                    tool_output = get_current_weather.invoke(tool_args)
                else:
                    tool_output = f"Error: Tool {tool_name} not found."
                
                chat_history.append(ToolMessage(content=str(tool_output), tool_call_id=tool_call["id"]))
            
            # Call LLM again with tool results
            ai_msg = llm_with_tools.invoke(chat_history)
            chat_history.append(ai_msg)
        
        print(f"\n✨ Agent: {ai_msg.content}")

    print("\nClosing the chat. Goodbye!")
