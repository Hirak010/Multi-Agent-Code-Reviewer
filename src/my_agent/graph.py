from typing import Dict, Any, List, Callable, Union
import logging
from datetime import datetime
from langgraph.graph import StateGraph, END

from .state import ReviewState
from .utils.state_manager import StateManager
from .utils.logging_utils import get_logger

# Import from new locations
from .subgraphs.review_workflow import add_review_subgraph_nodes
from .nodes.decision_maker import decision_maker_node
from .nodes.report_generator import report_generator_node
from .nodes.error_handler import error_handler_node
from .nodes.routing import route_after_decision, route_final

logger = get_logger("parallel_workflow")

class ParallelMultiAgentWorkflow:
    """Parallel Multi-Agent Code Review Workflow using LangGraph"""
    
    def __init__(self):
        self.workflow = None
        self.logger = logger
    
    def create_workflow(self):
        """Create the parallel multi-agent workflow graph"""
        self.logger.info(" Building Parallel Multi-Agent Workflow...")
        
        # Create workflow graph with proper state schema
        workflow = StateGraph(ReviewState)
        
        # Add review subgraph nodes (PR Detector -> Agents -> Coordinator)
        add_review_subgraph_nodes(workflow)
        
        # Add remaining nodes
        workflow.add_node("decision_maker", decision_maker_node)
        workflow.add_node("report_generator", report_generator_node)
        workflow.add_node("error_handler", error_handler_node)
        
        # Set entry point
        workflow.set_entry_point("pr_detector")
        
        # Decision maker routes to report generator
        workflow.add_conditional_edges("decision_maker", route_after_decision)
        
        # Report generator ends workflow
        workflow.add_conditional_edges("report_generator", route_final)
        
        # Error handler always ends
        workflow.add_edge("error_handler", END)
        
        self.logger.info(" Parallel Multi-Agent Workflow Created")
        self.logger.info(" Agents: PR Detector -> [Security, Quality, Coverage, AI Review, Documentation] -> Coordinator -> Decision -> Report")
        
        self.workflow = workflow.compile()
        return self.workflow
    
    def execute(self, repo_owner: str, repo_name: str, pr_number: int) -> Dict[str, Any]:
        """Execute the workflow for a specific PR"""
        self.logger.info(f" STARTING PARALLEL MULTI-AGENT CODE REVIEW WORKFLOW")
        self.logger.info(f" Repository: {repo_owner}/{repo_name}")
        self.logger.info(f" PR Number: {pr_number}")
        
        if not self.workflow:
            self.create_workflow()
        
        # Create initial state
        state = StateManager.create_initial_state(repo_owner, repo_name, pr_number)
        
        # Execute workflow
        self.logger.info(f" Executing PARALLEL MULTI-AGENT workflow...")
        final_state = self.workflow.invoke(state)
        
        # Display results
        self.logger.info("=" * 70)
        self.logger.info(" WORKFLOW COMPLETED")
        self.logger.info(f" Review: {final_state['review_id']}")
        self.logger.info(f" Status: {final_state['stage'].upper()}")
        
        # Display agent completion status
        if "agents_completed" in final_state:
            completed_agents = final_state["agents_completed"]
            self.logger.info(f" Agents Completed: {', '.join(set(completed_agents))}")
        
        if final_state.get("has_critical_issues"):
            self.logger.info(f" Critical Issues: {final_state.get('critical_reason', 'Unknown')}")
        else:
            self.logger.info(" No critical issues found")
        
        self.logger.info(f" Emails Sent: {len(final_state.get('emails_sent', []))}")
        
        # Display detailed metrics if available
        if "decision_metrics" in final_state:
            metrics = final_state["decision_metrics"]
            self.logger.info("\n" + "=" * 70)
            self.logger.info(" QUALITY METRICS SUMMARY")
            self.logger.info(f" Security Score: {metrics.get('security_score', 0):.2f}/10.0")
            self.logger.info(f" PyLint Score: {metrics.get('pylint_score', 0):.2f}/10.0")
            self.logger.info(f" Test Coverage: {metrics.get('coverage', 0):.1f}%")
            self.logger.info(f" AI Review Score: {metrics.get('ai_score', 0):.2f}/1.0")
            self.logger.info(f" Documentation: {metrics.get('documentation_coverage', 0):.1f}%")
        
        return final_state

# Expose the graph for LangGraph CLI
def get_graph():
    workflow = ParallelMultiAgentWorkflow()
    return workflow.create_workflow()

graph = get_graph()
