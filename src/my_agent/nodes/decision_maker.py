from typing import Dict, Any
import logging
from ..state import ReviewState
from config.settings import get_config_value

logger = logging.getLogger("decision_maker")

def decision_maker_node(state: ReviewState) -> Dict[str, Any]:
    """Decision maker node implementation"""
    
    PYLINT_THRESHOLD = get_config_value("PYLINT_THRESHOLD", 7.0)
    COVERAGE_THRESHOLD = get_config_value("COVERAGE_THRESHOLD", 80.0) 
    AI_CONFIDENCE_THRESHOLD = get_config_value("AI_CONFIDENCE_THRESHOLD", 0.8)
    SECURITY_THRESHOLD = get_config_value("SECURITY_THRESHOLD", 8.0)
    DOCUMENTATION_THRESHOLD = get_config_value("DOCUMENTATION_THRESHOLD", 70.0)
    
    logger.info(f" DECISION MAKER: {state['review_id']}")
    
    try:
        # Extract results for decision making
        security_results = state.get("security_results", [])
        pylint_results = state.get("pylint_results", [])
        coverage_results = state.get("coverage_results", [])
        ai_reviews = state.get("ai_reviews", [])
        documentation_results = state.get("documentation_results", [])
        
        # Calculate average scores
        avg_security_score = sum(r.get('security_score', 0) for r in security_results) / len(security_results) if security_results else 0
        avg_pylint_score = sum(r.get('score', 0) for r in pylint_results) / len(pylint_results) if pylint_results else 0
        avg_coverage = sum(r.get('coverage_percent', 0) for r in coverage_results) / len(coverage_results) if coverage_results else 0
        avg_ai_score = sum(r.get('overall_score', 0) for r in ai_reviews) / len(ai_reviews) if ai_reviews else 0
        avg_doc_coverage = sum(r.get('documentation_coverage', 0) for r in documentation_results) / len(documentation_results) if documentation_results else 0
        
        # Check for critical security issues
        high_severity_count = sum(r.get('severity_counts', {}).get('HIGH', 0) for r in security_results)
        has_critical_security = (avg_security_score < SECURITY_THRESHOLD) or (high_severity_count > 0)
        
        # Check other quality thresholds
        has_quality_issues = (avg_pylint_score < PYLINT_THRESHOLD) or (avg_coverage < COVERAGE_THRESHOLD) or (avg_ai_score < AI_CONFIDENCE_THRESHOLD)
        has_doc_issues = avg_doc_coverage < DOCUMENTATION_THRESHOLD
        
        # Make decision
        has_critical_issues = False
        critical_reason = ""
        decision = "auto_approve"
        
        if has_critical_security:
            has_critical_issues = True
            critical_reason = f"Security issues detected: Score {avg_security_score:.1f}/{SECURITY_THRESHOLD} or {high_severity_count} high severity vulnerabilities"
            decision = "critical_escalation"
        elif has_quality_issues:
            has_critical_issues = True
            if avg_pylint_score < PYLINT_THRESHOLD:
                critical_reason = f"PyLint score too low: {avg_pylint_score:.2f} < {PYLINT_THRESHOLD}"
            elif avg_coverage < COVERAGE_THRESHOLD:
                critical_reason = f"Test coverage too low: {avg_coverage:.1f}% < {COVERAGE_THRESHOLD}%"
            elif avg_ai_score < AI_CONFIDENCE_THRESHOLD:
                critical_reason = f"AI confidence too low: {avg_ai_score:.2f} < {AI_CONFIDENCE_THRESHOLD}"
            decision = "human_review"
        elif has_doc_issues:
            has_critical_issues = True
            critical_reason = f"Documentation coverage too low: {avg_doc_coverage:.1f}% < {DOCUMENTATION_THRESHOLD}%"
            decision = "documentation_review"
        
        logger.info(f" Decision made: {decision.upper()}")
        if has_critical_issues:
            logger.info(f" Critical issues: {critical_reason}")
        
        return {
            "has_critical_issues": has_critical_issues,
            "critical_reason": critical_reason,
            "decision": decision,
            "stage": "decision_complete",
            "next": "report_generator",
            "decision_metrics": {
                "security_score": avg_security_score,
                "pylint_score": avg_pylint_score,
                "coverage": avg_coverage,
                "ai_score": avg_ai_score,
                "documentation_coverage": avg_doc_coverage,
                "high_severity_issues": high_severity_count
            }
        }
        
    except Exception as e:
        logger.error(f" Decision maker error: {e}")
        return {
            "error": str(e),
            "next": "error_handler",
            "stage": "decision_error"
        }
