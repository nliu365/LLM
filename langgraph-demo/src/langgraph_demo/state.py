from typing import TypedDict, Optional


# Core workflow state management
class WorkflowState(TypedDict):
    user_input: str
    customer_info: str
    classification: Optional[str]
    response: Optional[str]
    action_taken: Optional[str]
    metadata: Optional[dict]
