from langgraph.graph import END
from ..state import ReviewState
import logging

logger = logging.getLogger("routing")

def route_to_parallel_agents(state: ReviewState):
    """Route to parallel agents after PR detection"""
    next_step = state.get("next", "end")
    
    if next_step == "parallel_agents":
        # Launch all agents in parallel
        return ["security_agent", "quality_agent", "coverage_agent", "ai_review_agent", "documentation_agent"]
    elif next_step == "error_handler":
        return "error_handler"
    else:
        return END

def route_after_coordination(state: ReviewState):
    """Route after coordination is complete"""
    # Check if all agents have completed before proceeding
    expected_agents = ["security", "quality", "coverage", "ai_review", "documentation"]
    completed_agents = state.get("agents_completed", [])
    
    if not all(agent in completed_agents for agent in expected_agents):
        missing_agents = [agent for agent in expected_agents if agent not in completed_agents]
        logger.info(f"Coordinator waiting for agents: {missing_agents}")
        return END  # Wait for more agents
    
    # All agents completed, proceed based on next step
    next_step = state.get("next", "end")
    
    if next_step == "decision_maker":
        return "decision_maker"
    elif next_step == "error_handler":
        return "error_handler"
    else:
        return END

def route_after_decision(state: ReviewState):
    """Route after decision making"""
    next_step = state.get("next", "end")
    
    if next_step == "report_generator":
        return "report_generator"
    elif next_step == "error_handler":
        return "error_handler"
    else:
        return END

def route_final(state: ReviewState):
    """Final routing logic"""
    next_step = state.get("next", "end")
    
    if next_step == "end":
        return END
    elif next_step == "error_handler":
        return "error_handler"
    else:
        return END
