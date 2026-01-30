"""Simplified LangGraph-based screening agent for technical interview.

This is a simplified version of the agentic-framework screening agent.
It demonstrates a LangGraph workflow with an intentional bug.
"""

import logging
from typing import Dict, Any, List, Optional, TypedDict
from langgraph.graph import StateGraph, END

logger = logging.getLogger(__name__)


class ScreeningState(TypedDict):
    """State for screening agent workflow."""
    documents: List[Dict[str, Any]]
    organization: str
    organization_context: Optional[Dict[str, Any]]
    rag_feedback: Optional[List[Dict[str, Any]]]
    enhanced_prompt: Optional[str]
    results: List[Dict[str, Any]]
    errors: List[str]


class ScreeningAgent:
    """Simplified LangGraph-based screening agent."""
    
    def __init__(self):
        """Initialize screening agent."""
        # Build LangGraph workflow
        self.workflow = self._build_workflow()
    
    def _build_workflow(self) -> StateGraph:
        """Build LangGraph workflow."""
        workflow = StateGraph(dict)  # Use dict for state type
        
        # Add nodes
        workflow.add_node("load_prompt", self._load_prompt)
        workflow.add_node("get_org_context", self._get_org_context)
        workflow.add_node("retrieve_feedback", self._retrieve_feedback)
        workflow.add_node("enhance_prompt", self._enhance_prompt)
        workflow.add_node("classify_documents", self._classify_documents)
        workflow.add_node("process_results", self._process_results)
        
        # Define edges
        workflow.set_entry_point("load_prompt")
        workflow.add_edge("load_prompt", "get_org_context")
        workflow.add_edge("get_org_context", "retrieve_feedback")
        workflow.add_edge("retrieve_feedback", "enhance_prompt")
        workflow.add_edge("enhance_prompt", "classify_documents")
        workflow.add_edge("classify_documents", "process_results")
        workflow.add_edge("process_results", END)
        
        # Compile workflow
        return workflow.compile()
    
    def _load_prompt(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Load base prompt."""
        try:
            # Simulate loading prompt
            state["base_prompt"] = "You are a document screening agent..."
            state["model"] = "gpt-4"
            logger.info("Loaded prompt")
        except Exception as e:
            logger.error(f"Failed to load prompt: {e}")
            if "errors" not in state:
                state["errors"] = []
            state["errors"].append(f"Prompt loading error: {e}")
        return state
    
    def _get_org_context(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Get organization context."""
        try:
            if "organization" not in state:
                raise KeyError("organization")
            
            # Simulate getting org context
            state["organization_context"] = {
                "name": state["organization"],
                "existing_count": 5
            }
            logger.info(f"Retrieved context for {state['organization']}")
        except Exception as e:
            logger.error(f"Failed to get org context: {e}")
            if "errors" not in state:
                state["errors"] = []
            state["errors"].append(f"Org context error: {e}")
        return state
    
    def _retrieve_feedback(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Retrieve similar feedback examples from RAG.
        
        """
        try:
            # Use first document as query
            if state.get("documents"):
                first_doc = state["documents"][0]
                fields = first_doc.get("fields", {})
                query_text = f"{fields.get('title', '')} {fields.get('snippet', '')}"
                
                # Simulate RAG retrieval
                state["rag_feedback"] = [
                    {"text": "Example feedback 1", "score": 0.85},
                    {"text": "Example feedback 2", "score": 0.78}
                ]
                logger.info(f"Retrieved {len(state['rag_feedback'])} feedback examples")
        except Exception as e:
            logger.error(f"Failed to retrieve feedback: {e}")
            state["rag_feedback"] = []
        return state
    
    def _enhance_prompt(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Enhance prompt with dynamic content."""
        try:
            base_prompt = state.get("base_prompt", "")
            if not base_prompt:
                raise ValueError("Base prompt not loaded")
            
            # Simulate prompt enhancement
            enhanced = f"{base_prompt}\n\nOrganization: {state.get('organization', 'Unknown')}"
            if state.get("rag_feedback"):
                enhanced += f"\n\nSimilar examples: {len(state['rag_feedback'])}"
            
            state["enhanced_prompt"] = enhanced
            logger.info("Enhanced prompt")
        except Exception as e:
            logger.error(f"Failed to enhance prompt: {e}")
            if "errors" not in state:
                state["errors"] = []
            state["errors"].append(f"Prompt enhancement error: {e}")
        return state
    
    def _classify_documents(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Classify documents using LLM."""
        try:
            # Simulate classification
            results = []
            for doc in state.get("documents", []):
                results.append({
                    "document_id": doc.get("id"),
                    "decision": "include",
                    "confidence": 0.85,
                    "reasoning": "Meets inclusion criteria"
                })
            state["results"] = results
            logger.info(f"Classified {len(results)} documents")
        except Exception as e:
            logger.error(f"Failed to classify documents: {e}")
            if "errors" not in state:
                state["errors"] = []
            state["errors"].append(f"Classification error: {e}")
        return state
    
    def _process_results(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Process and format results."""
        try:
            # Check for errors accumulated during workflow
            if state.get("errors"):
                logger.warning(f"Workflow completed with {len(state['errors'])} errors")
                # Process results but note errors
                for result in state.get("results", []):
                    result["has_errors"] = True
            
            logger.info(f"Processed {len(state.get('results', []))} results")
        except Exception as e:
            logger.error(f"Failed to process results: {e}")
            if "errors" not in state:
                state["errors"] = []
            state["errors"].append(f"Processing error: {e}")
        return state
    
    def run(self, documents: List[Dict[str, Any]], organization: str) -> Dict[str, Any]:
        """Run the screening workflow."""
        initial_state = {
            "documents": documents,
            "organization": organization,
            "organization_context": None,
            "rag_feedback": None,
            "enhanced_prompt": None,
            "results": [],
            "errors": []
        }
        
        result = self.workflow.invoke(initial_state)
        return result


# Example usage
if __name__ == "__main__":
    agent = ScreeningAgent()
    
    test_documents = [
        {
            "id": "doc1",
            "fields": {
                "title": "AI Ethics Policy",
                "snippet": "Our organization is committed to responsible AI..."
            }
        }
    ]
    
    result = agent.run(test_documents, "Example Corp")
    print(f"Results: {len(result.get('results', []))}")
    print(f"Errors: {result.get('errors', [])}")
