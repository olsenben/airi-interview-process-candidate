"""Type definitions for screening agent state."""

from typing import TypedDict, List, Dict, Any, Optional


class ScreeningState(TypedDict):
    """State for screening agent workflow.
    
    This TypedDict defines the structure of state that flows through
    the LangGraph workflow. All nodes should preserve all keys.
    """
    documents: List[Dict[str, Any]]
    organization: str
    organization_context: Optional[Dict[str, Any]]
    rag_feedback: Optional[List[Dict[str, Any]]]
    enhanced_prompt: Optional[str]
    results: List[Dict[str, Any]]
    errors: List[str]
