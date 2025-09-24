from langchain_core.messages import HumanMessage

from langgraph_demo.state import WorkflowState
from langgraph_demo.env_utils import get_llm

class RequestClassifier:
    """Intelligent request classification engine"""

    def __init__(self):
        self.llm = get_llm()
        self.classification_template = """
        Please analyze the following user input and classify it into one of the following three types:

        1. Technical Issues - including software login failures, feature errors, technical faults, etc.
        2. Sales Inquiries - including asking about product prices, seeking cooperation, product inquiries, etc.  
        3. Other - issues that do not belong to the above two categories

        User input: {user_input}

        Please only return the classification result in the format: Technical Issues, Sales Inquiries, or Other
        """

    def __call__(self, state: WorkflowState) -> WorkflowState:
        try:
            prompt = self.classification_template.format(user_input=state['user_input'])
            messages = [HumanMessage(content=prompt)]
            response = self.llm.invoke(messages)

            # Parse response
            response_text = response.content.strip().lower()

            if "technical" in response_text or "tech" in response_text:
                state["classification"] = "technical"
            elif "sales" in response_text or "price" in response_text or "cooperation" in response_text:
                state["classification"] = "sales"
            else:
                state["classification"] = "other"
        except Exception as e:
            print(f"Error occurred during classification: {e}")
            state["classification"] = "other"
        print('Request category:' + state["classification"])
        return state
