from typing import TypedDict, List, Optional

class AgentState(TypedDict):
    messages: List[str]
    intent: str
    user_name: Optional[str]
    user_email: Optional[str]
    user_platform: Optional[str]
    lead_captured: bool