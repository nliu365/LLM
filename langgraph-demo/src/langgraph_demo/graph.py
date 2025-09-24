from typing import Literal

from langchain_core.messages import HumanMessage
from langgraph.constants import START, END
from langgraph.graph import StateGraph

from langgraph_demo.branch_sale import process_sales_request
from langgraph_demo.branch_tech import process_technical_request
from langgraph_demo.draw_png import draw_graph
from langgraph_demo.env_utils import get_llm
from langgraph_demo.classifier import RequestClassifier
from langgraph_demo.state import WorkflowState


def intelligent_router(state: WorkflowState) -> Literal["technical", "sales", "other"]:
    """
    Intelligent routing engine for request classification and workflow direction

    Args:
        state: Current workflow state

    Returns:
        Target workflow branch
    """
    classification = state["classification"]
    print('Routing decision: ' + classification)
    return classification

def general_inquiry_handler(state: WorkflowState) -> WorkflowState:
    """
    General inquiry processing with intelligent response generation

    Args:
        state: Current workflow state

    Returns:
        Updated workflow state with response
    """
    user_input = state.get("user_input", "")

    # Use AI client to generate intelligent response
    print("================================================")
    print("Generating intelligent response...")
    print("================================================")
    # print(f"Generating intelligent response...")      
    llm = get_llm()
    messages = [
        HumanMessage(content=f"""
You are a friendly customer service assistant. Please reply to user questions in English, maintaining a professional and friendly tone.
User question: {user_input}
Please provide a helpful reply:
""")
    ]

    try:
        response = llm.invoke(messages)
        state["response"] = response.content
        state["action_taken"] = "direct_llm_response"
    except Exception as e:
        state["response"] = f"Sorry, I cannot handle your question at the moment. Please try again later or contact our customer service team. Error message: {str(e)}"
        state["action_taken"] = "error_handling"

    return state

def response_processor(state: WorkflowState):
    # Process and format final response
    print("=== Workflow Execution Complete ===")
    print(state['response'])
    return state

# Core workflow orchestration engine
def create_workflow_engine():
    graph_builder = StateGraph(WorkflowState)

    graph_builder.add_node("classify", RequestClassifier())
    graph_builder.add_node("technical", process_technical_request)
    graph_builder.add_node("sales", process_sales_request)
    graph_builder.add_node("other", general_inquiry_handler)
    graph_builder.add_node("response_processor", response_processor)

    graph_builder.add_edge(START, "classify")
    # Add intelligent routing edges
    graph_builder.add_conditional_edges(
        "classify",
        intelligent_router,
        {
            "technical": "technical",
            "sales": "sales",
            "other": "other",
        }
    )

    graph_builder.add_edge("technical", "response_processor")
    graph_builder.add_edge("sales", "response_processor")
    graph_builder.add_edge("other", "response_processor")

    graph_builder.add_edge("response_processor", END)

    return graph_builder.compile()


# Export workflow engine instance
workflow_engine = create_workflow_engine()

# draw_graph(graph, "../../graph.png")