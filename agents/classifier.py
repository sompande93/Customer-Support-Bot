from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
import os

# Initialize LLM
def classifier_node(state):
    llm = ChatGoogleGenerativeAI(model="gemini-3-flash-preview", temperature=0)
    messages = state['messages']
    # Get the last user message
    user_input = messages[-1].content if messages else ""
    
    system_prompt = """You are a Classifier Agent for Tech Gear Electronics.
    Your job is to categorize the user query into one of the following intentions:
    
    1. PRODUCT: Questions about product specifications, potential purchases, prices, availability, or general product info.
    2. SUPPORT: Questions about returns, warranties, technical issues, refunds, order tracking, or repairs.
    3. GENERAL: Greetings, "how are you", compliments, off-topic, or anything not strictly product or support.
    
    Respond ONLY with the category name: PRODUCT, SUPPORT, or GENERAL. Do not add punctuation or other text.
    """
    
    # Simple invocation
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=user_input)
    ])
    
    content = response.content
    if isinstance(content, list):
        # Extract text from the list of content parts
        category = "".join([part.get("text", "") if isinstance(part, dict) else str(part) for part in content]).strip().upper()
    else:
        category = content.strip().upper()
    
    # Validation/Normalization
    if "PRODUCT" in category:
        category = "PRODUCT"
    elif "SUPPORT" in category:
        category = "SUPPORT"
    else:
        category = "GENERAL"
        
    print(f"--- Classified as: {category} ---")
    return {"query_type": category}
