"""
Technical Support Handler - Manages technical issues and knowledge base integration
"""

from langgraph_demo.state import WorkflowState
from langgraph_demo.tools import search_knowledge_base, create_support_ticket


def process_technical_request(state: WorkflowState) -> WorkflowState:
    user_input = state.get("user_input", "")
    customer_info = state.get("customer_info", "")

    # 1. Search internal knowledge base
    knowledge_result = search_knowledge_base.invoke({"query": user_input})

    # Check if solution is found
    if "No relevant solution found" in knowledge_result:
        # No solution found, create support ticket
        ticket_info = create_support_ticket.invoke({
            "issue_description": user_input,
            "customer_info": customer_info
        })

        response = f"""
            Hello! I apologize, but I couldn't find a direct solution to your problem in the knowledge base.

            I have created a technical support ticket for you:
            - Ticket ID: {ticket_info['ticket_id']}
            - Estimated resolution time: {ticket_info['estimated_resolution_time']}
            - Assigned team: {ticket_info['assigned_team']}

            Our technical support team will handle your issue as soon as possible and contact you through the contact information you provided.

            Thank you for your patience!
            """
        state["response"] = response
        state["action_taken"] = "ticket_created"
        state["ticket_info"] = ticket_info

    else:
        # Solution found, reply directly to customer
        response = f"""
            Hello! I found a relevant solution for you:

            {knowledge_result}

            If this solution doesn't resolve your problem, please provide more detailed information, and our technical support team will assist you further.
            """
        state["response"] = response
        state["action_taken"] = "knowledge_base_solution"

    return state
