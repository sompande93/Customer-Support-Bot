from typing import TypedDict, Annotated, List, Union
from langgraph.graph import StateGraph, END
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage

# Define the State
class AgentState(TypedDict):
    messages: List[BaseMessage]
    query_type: str
    context: str
    triggered_agent: str

# Import nodes (will be defined in separate files or here for simplicity if small)
# For structure, we will import them.
# from agents.classifier import classifier_node
# from agents.product import product_node
# from agents.support import support_node
# from agents.general import general_node

# Placeholder imports to avoid errors before files are created
import agents.classifier as classifier
import agents.product as product
import agents.support as support
import agents.general as general

workflow = StateGraph(AgentState)

# Add Nodes
workflow.add_node("classifier", classifier.classifier_node)
workflow.add_node("product_node", product.product_node)
workflow.add_node("support_node", support.support_node)
workflow.add_node("general_node", general.general_node)

# Define Logic
def route_query(state):
    q_type = state.get("query_type", "GENERAL")
    if q_type == "PRODUCT":
        return "product_node"
    elif q_type == "SUPPORT":
        return "support_node"
    else:
        return "general_node"

# Add Edges
workflow.set_entry_point("classifier")

workflow.add_conditional_edges(
    "classifier",
    route_query,
    {
        "product_node": "product_node",
        "support_node": "support_node",
        "general_node": "general_node"
    }
)

# All nodes go to END for this simple flow, or we could loop back
workflow.add_edge("product_node", END)
workflow.add_edge("support_node", END)
workflow.add_edge("general_node", END)

# Compile
app = workflow.compile()
