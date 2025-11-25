from langgraph.graph import StateGraph, END
from ..state import ReviewState
from ..agents.pr_detector import PRDetectorAgent
from ..agents.security_agent import SecurityAnalysisAgent
from ..agents.quality_agent import QualityAnalysisAgent
from ..agents.coverage_agent import CoverageAnalysisAgent
from ..agents.ai_review_agent import AIReviewAgent
from ..agents.documentation_agent import DocumentationAgent
from ..agents.agent_coordinator import AgentCoordinator
from ..nodes.routing import route_to_parallel_agents, route_after_coordination

def create_review_subgraph():
    """Create the parallel review subgraph"""
    workflow = StateGraph(ReviewState)
    
    # Initialize agents
    pr_detector = PRDetectorAgent()
    security_agent = SecurityAnalysisAgent()
    quality_agent = QualityAnalysisAgent()
    coverage_agent = CoverageAnalysisAgent()
    ai_review_agent = AIReviewAgent()
    documentation_agent = DocumentationAgent()
    agent_coordinator = AgentCoordinator()
    
    # Add nodes
    workflow.add_node("pr_detector", pr_detector.execute)
    workflow.add_node("security_agent", security_agent.execute)
    workflow.add_node("quality_agent", quality_agent.execute)
    workflow.add_node("coverage_agent", coverage_agent.execute)
    workflow.add_node("ai_review_agent", ai_review_agent.execute)
    workflow.add_node("documentation_agent", documentation_agent.execute)
    workflow.add_node("agent_coordinator", agent_coordinator.execute)
    
    # Set entry point
    workflow.set_entry_point("pr_detector")
    
    # Define routing logic
    workflow.add_conditional_edges("pr_detector", route_to_parallel_agents)
    
    # All parallel agents always route to coordinator
    workflow.add_edge("security_agent", "agent_coordinator")
    workflow.add_edge("quality_agent", "agent_coordinator")
    workflow.add_edge("coverage_agent", "agent_coordinator")
    workflow.add_edge("ai_review_agent", "agent_coordinator")
    workflow.add_edge("documentation_agent", "agent_coordinator")
    
    # Coordinator routes to END (which will be the next step in main graph)
    # We need to adapt route_after_coordination to return END when done
    # But wait, subgraphs in LangGraph usually return to the parent graph.
    # The current logic has `route_after_coordination` returning "decision_maker".
    # If we make this a subgraph, "decision_maker" is outside.
    # So we need to adjust the routing.
    
    return workflow

# Actually, for simplicity and to match the current flat structure better while still using folders,
# I will just expose the nodes and edges setup, or keep it flat in the main graph but import from here.
# But the user asked for code in subgraphs folder.
# So let's define a function that adds these nodes and edges to a graph.

def add_review_subgraph_nodes(workflow):
    """Add review subgraph nodes to the main workflow"""
    # Initialize agents
    pr_detector = PRDetectorAgent()
    security_agent = SecurityAnalysisAgent()
    quality_agent = QualityAnalysisAgent()
    coverage_agent = CoverageAnalysisAgent()
    ai_review_agent = AIReviewAgent()
    documentation_agent = DocumentationAgent()
    agent_coordinator = AgentCoordinator()
    
    # Add nodes
    workflow.add_node("pr_detector", pr_detector.execute)
    workflow.add_node("security_agent", security_agent.execute)
    workflow.add_node("quality_agent", quality_agent.execute)
    workflow.add_node("coverage_agent", coverage_agent.execute)
    workflow.add_node("ai_review_agent", ai_review_agent.execute)
    workflow.add_node("documentation_agent", documentation_agent.execute)
    workflow.add_node("agent_coordinator", agent_coordinator.execute)
    
    # Define routing logic
    workflow.add_conditional_edges("pr_detector", route_to_parallel_agents)
    
    # All parallel agents always route to coordinator
    workflow.add_edge("security_agent", "agent_coordinator")
    workflow.add_edge("quality_agent", "agent_coordinator")
    workflow.add_edge("coverage_agent", "agent_coordinator")
    workflow.add_edge("ai_review_agent", "agent_coordinator")
    workflow.add_edge("documentation_agent", "agent_coordinator")
    
    # Coordinator routing
    workflow.add_conditional_edges("agent_coordinator", route_after_coordination)
