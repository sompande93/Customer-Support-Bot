from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from rag.retrieval import retrieve_context

def support_node(state):
    llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview")
    messages = state['messages']
    user_input = messages[-1].content
    
    # Retrieve Context
    context = retrieve_context(user_input)
    
    if not context:
        context = "No specific policy details found."

    system_prompt = f"""You are the Support Agent for Tech Gear Electronics.
    Your goal is to help customers with returns, warranties, and support issues based on the context provided.
    
    CONTEXT:
    {context}
    
    Be empathetic and helpful. If the context does not contain the answer, politely inform the user and ask if they would like to be connected to a human agent for further assistance.
    
    Avoid using excessive Markdown formatting like bolding or asterisks unless necessary for clarity. Keep it professional and clean.
    """
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input)
    ])
    
    content = response.content
    if isinstance(content, list):
        bot_msg = "".join([part.get("text", "") if isinstance(part, dict) else str(part) for part in content])
        response.content = bot_msg

    return {"messages": [response], "context": context, "triggered_agent": "Customer Support"}
