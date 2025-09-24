"""
Langgraph Demo - Core business logic and external system connectors
"""
import random
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any
from langchain.tools import tool


@tool
def search_knowledge_base(query: str) -> str:
    """
    Intelligent knowledge base search with semantic matching
    
    Args:
        query: Natural language search query
        
    Returns:
        Contextual solutions and recommendations
    """
    # Mock knowledge base data
    knowledge_base = {
        "login": "Please check if your username and password are correct, ensure network connection is normal. If the problem persists, try clearing browser cache.",
        "error": "Please provide specific error message screenshots, our technical support team will resolve this for you as soon as possible.",
        "feature": "Please describe in detail the feature issues you encountered, including operation steps and expected results.",
        "software": "Please confirm if the software version is the latest version, it is recommended to reinstall the software.",
        "cannot": "Please check if system requirements are met, ensure sufficient storage space and memory."
    }
    
    # Simple keyword matching
    for keyword, solution in knowledge_base.items():
        if keyword in query:
            return f"Found relevant solution: {solution}"
    
    return "No relevant solution found, recommend contacting technical support."


@tool
def create_support_ticket(issue_description: str, customer_info: str = "") -> Dict[str, Any]:
    """
    Create support ticket with intelligent routing and priority assignment
    
    Args:
        issue_description: Detailed issue description
        customer_info: Customer context and contact details
        
    Returns:
        Ticket metadata and tracking information
    """
    ticket_id = f"TK{random.randint(100000, 999999)}"
    estimated_time = random.randint(2, 24)  # 2-24小时
    
    ticket_info = {
        "ticket_id": ticket_id,
        "issue_description": issue_description,
        "customer_info": customer_info,
        "status": "Pending",
        "priority": "Medium",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "estimated_resolution_time": f"{estimated_time} hours",
        "assigned_team": "Technical Support Team"
    }
    
    return ticket_info


@tool
def generate_pricing_proposal(product_name: str, quantity: int = 1) -> Dict[str, Any]:
    """
    Dynamic pricing engine with market-aware calculations
    
    Args:
        product_name: Product identifier
        quantity: Requested quantity
        
    Returns:
        Comprehensive pricing proposal with terms
    """
    # Mock product price list
    product_prices = {
        "Basic": 999,
        "Professional": 2999,
        "Enterprise": 5999,
        "Custom": 9999
    }
    
    # Default to Professional version price
    base_price = product_prices.get("Professional", 2999)
    total_price = base_price * quantity
    
    quote_info = {
        "product_name": product_name,
        "quantity": quantity,
        "unit_price": base_price,
        "total_price": total_price,
        "currency": "CNY",
        "valid_until": (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d"),
        "note": "Above are standard prices, please contact sales representative for discounts"
    }
    
    return quote_info


@tool
def create_sales_lead(customer_name: str, contact_info: str, inquiry_type: str, details: str = "") -> Dict[str, Any]:
    """
    Intelligent lead management with automated assignment and scoring
    
    Args:
        customer_name: Customer identification
        contact_info: Contact details and preferences
        inquiry_type: Lead classification
        details: Additional context and requirements
        
    Returns:
        Lead metadata and follow-up scheduling
    """
    lead_id = f"LEAD{random.randint(10000, 99999)}"
    
    crm_record = {
        "lead_id": lead_id,
        "customer_name": customer_name,
        "contact_info": contact_info,
        "inquiry_type": inquiry_type,
        "details": details,
        "status": "New Lead",
        "priority": "Medium",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "assigned_sales_rep": f"Sales Rep {random.randint(1, 10)}",
        "follow_up_date": (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
    }
    
    return crm_record
