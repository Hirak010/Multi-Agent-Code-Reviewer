from typing import Dict, Any
import logging
from datetime import datetime
from ..state import ReviewState
from ..tools.services.email_service import EmailService

logger = logging.getLogger("error_handler")

def error_handler_node(state: ReviewState) -> Dict[str, Any]:
    """Error handler node implementation"""
    
    error_message = state.get("error", "Unknown error")
    logger.error(f" ERROR HANDLER: {error_message}")
    
    try:
        # Initialize email service
        email_service = EmailService()
        
        # Send error notification
        pr_details = state.get("pr_details", {"pr_number": "unknown", "title": "unknown"})
        email_service.send_error_notification(pr_details, error_message)
        
        return {
            "stage": "error_handled",
            "workflow_complete": True,
            "emails_sent": [{"type": "error_notification", "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}]
        }
        
    except Exception as e:
        logger.error(f" Error handler failed: {e}")
        return {
            "stage": "error_handling_failed",
            "workflow_complete": True
        }
