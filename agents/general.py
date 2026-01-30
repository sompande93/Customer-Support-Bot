from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage

def general_node(state):
    llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")
    messages = state['messages']
    user_input = messages[-1].content
    
    system_prompt = """You are a helpful assistant for Tech Gear Electronics.
    Handle general queries like greetings ("Hi", "Hello") or general questions about the company.
    Keep responses concise and friendly. If the user asks for technical help or product details that you don't know, suggest they ask about the specific product or offer to connect them to a human agent.
    
    Avoid using excessive Markdown formatting like bolding or asterisks unless necessary.
    """
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input)
    ])
    
    content = response.content
    if isinstance(content, list):
        bot_msg = "".join([part.get("text", "") if isinstance(part, dict) else str(part) for part in content])
        response.content = bot_msg

    return {"messages": [response], "triggered_agent": "General Assistant"}
