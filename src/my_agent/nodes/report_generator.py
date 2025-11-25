from typing import Dict, Any, List
import logging
from datetime import datetime
from ..state import ReviewState
from ..tools.services.email_service import EmailService
from config.settings import get_config_value

logger = logging.getLogger("report_generator")

def report_generator_node(state: ReviewState) -> Dict[str, Any]:
    """Report generator node implementation"""
    
    logger.info(f" REPORT GENERATOR: {state['review_id']}")
    
    try:
        # Initialize email service
        email_service = EmailService()
        
        # Generate final report
        pr_details = state.get("pr_details", {})
        decision = state.get("decision", "human_review")
        has_critical_issues = state.get("has_critical_issues", False)
        critical_reason = state.get("critical_reason", "")
        
        # Format report data
        report_data = {
            "decision": decision,
            "recommendation": decision.replace("_", " ").upper(),
            "priority": "HIGH" if has_critical_issues else "MEDIUM",
            "metrics": state.get("decision_metrics", {}),
            "key_findings": [critical_reason] if critical_reason else ["All quality thresholds met"],
            "action_items": _generate_action_items(state),
            "approval_criteria": _generate_approval_criteria(state)
        }
        
        # Send email
        email_service.send_final_report_email(pr_details, report_data, has_critical_issues)
        
        # Update state with report completion
        return {
            "report": report_data,
            "stage": "report_complete",
            "next": "end",
            "workflow_complete": True,
            "emails_sent": [{"type": "final_report", "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}]
        }
        
    except Exception as e:
        logger.error(f" Report generator error: {e}")
        return {
            "error": str(e),
            "next": "error_handler",
            "stage": "report_error"
        }

def _generate_action_items(state: ReviewState) -> List[str]:
    """Generate action items based on decision and results"""
    action_items = []
    decision = state.get("decision", "human_review")
    metrics = state.get("decision_metrics", {})
    
    if decision == "critical_escalation":
        action_items.append("Address critical security vulnerabilities immediately")
        action_items.append("Follow security best practices for affected code")
        
    elif decision == "human_review":
        if metrics.get("pylint_score", 10) < 7.0:
            action_items.append("Address code quality issues flagged by PyLint")
        if metrics.get("coverage", 100) < 80.0:
            action_items.append("Improve test coverage for affected code")
        if metrics.get("ai_score", 1.0) < 0.8:
            action_items.append("Review AI suggestions for code improvements")
            
    elif decision == "documentation_review":
        action_items.append("Add missing documentation to functions and classes")
        action_items.append("Ensure all modules have proper docstrings")
        
    return action_items

def _generate_approval_criteria(state: ReviewState) -> List[str]:
    """Generate approval criteria based on results"""
    criteria = []
    metrics = state.get("decision_metrics", {})
    
    PYLINT_THRESHOLD = get_config_value("PYLINT_THRESHOLD", 7.0)
    COVERAGE_THRESHOLD = get_config_value("COVERAGE_THRESHOLD", 80.0) 
    AI_CONFIDENCE_THRESHOLD = get_config_value("AI_CONFIDENCE_THRESHOLD", 0.8)
    SECURITY_THRESHOLD = get_config_value("SECURITY_THRESHOLD", 8.0)
    DOCUMENTATION_THRESHOLD = get_config_value("DOCUMENTATION_THRESHOLD", 70.0)
    
    if metrics.get("security_score", 10) < SECURITY_THRESHOLD:
        criteria.append(f"Security score must be at least {SECURITY_THRESHOLD}/10.0")
    if metrics.get("high_severity_issues", 0) > 0:
        criteria.append("All high-severity security vulnerabilities must be addressed")
        
    if metrics.get("pylint_score", 10) < PYLINT_THRESHOLD:
        criteria.append(f"PyLint score must be at least {PYLINT_THRESHOLD}/10.0")
        
    if metrics.get("coverage", 100) < COVERAGE_THRESHOLD:
        criteria.append(f"Test coverage must be at least {COVERAGE_THRESHOLD}%")
        
    if metrics.get("ai_score", 1.0) < AI_CONFIDENCE_THRESHOLD:
        criteria.append("AI-identified code issues must be resolved")
        
    if metrics.get("documentation_coverage", 100) < DOCUMENTATION_THRESHOLD:
        criteria.append(f"Documentation coverage must be at least {DOCUMENTATION_THRESHOLD}%")
        
    # If all thresholds are met
    if not criteria:
        criteria.append("All quality thresholds are met")
    
    return criteria
