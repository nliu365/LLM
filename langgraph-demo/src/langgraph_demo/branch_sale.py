"""
Sales Operations Handler - Manages customer inquiries and lead generation
"""
from typing import Dict, Any

from langgraph_demo.state import WorkflowState
from langgraph_demo.tools import generate_pricing_proposal, create_sales_lead

def process_sales_request(state: WorkflowState) -> WorkflowState:
    """
    Handle sales inquiry branch
    
    Args:
        state: Current state
        
    Returns:
        Updated state
    """
    user_input = state.get("user_input", "")
    customer_info = state.get("customer_info", "")
    
    # Analyze request type using intelligent keyword detection
    pricing_keywords = ["price", "quote", "cost", "pricing", "how much", "fee", "budget", "investment"]
    is_pricing_inquiry = any(keyword in user_input.lower() for keyword in pricing_keywords)
    
    if is_pricing_inquiry:
        # 1. Generate pricing proposal
        quote_info = generate_pricing_proposal.invoke({
            "product_name": "Professional Software",
            "quantity": 1
        })
        
        # 2. Create sales lead
        crm_record = create_sales_lead.invoke({
            "customer_name": customer_info,
            "contact_info": "Not provided",
            "inquiry_type": "Pricing inquiry",
            "details": user_input
        })
        
        response = f"""
Hello! Thank you for your interest in our products!

Product Quote Information:
- Product: {quote_info['product_name']}
- Unit Price: ¥{quote_info['unit_price']:,}
- Total Price: ¥{quote_info['total_price']:,}
- Quote Valid Until: {quote_info['valid_until']}

{quote_info['note']}

I have arranged a dedicated sales representative for you: {crm_record['assigned_sales_rep']}
The sales representative will contact you on {crm_record['follow_up_date']} to provide more detailed product information and personalized solutions.

If you have any questions, please feel free to contact us!
"""
        state["response"] = response
        state["action_taken"] = "quote_provided"
        state["quote_info"] = quote_info
        state["crm_record"] = crm_record
        
    else:
        # Non-pricing sales inquiry
        crm_record = create_sales_lead.invoke({
            "customer_name": customer_info,
            "contact_info": "Not provided",
            "inquiry_type": "Partnership inquiry",
            "details": user_input
        })
        
        response = f"""
Hello! Thank you for your interest in our products!

I have recorded your inquiry information and arranged a dedicated sales representative for you: {crm_record['assigned_sales_rep']}

The sales representative will contact you on {crm_record['follow_up_date']} to provide detailed information about our products and services, and discuss partnership possibilities.

While waiting, you can:
1. Visit our official website to learn more about our products
2. Download the product trial version for experience
3. View our success cases

If you have any questions, please feel free to contact us!
"""
        state["response"] = response
        state["action_taken"] = "sales_lead_created"
        state["crm_record"] = crm_record
    
    return state
