"""
Zapier-style workflow automation
Connects AI agent output to actions and external integrations
"""
import json
from typing import Dict, List, Callable
from datetime import datetime

class WorkflowTrigger:
    """Defines when a workflow should activate"""
    def __init__(self, name: str, condition: Callable):
        self.name = name
        self.condition = condition
    
    def should_trigger(self, data: Dict) -> bool:
        return self.condition(data)

class WorkflowAction:
    """Defines what happens when workflow triggers"""
    def __init__(self, name: str, handler: Callable):
        self.name = name
        self.handler = handler
    
    def execute(self, data: Dict) -> Dict:
        return self.handler(data)

class Workflow:
    """Complete workflow with trigger and actions"""
    def __init__(self, name: str, trigger: WorkflowTrigger, actions: List[WorkflowAction]):
        self.name = name
        self.trigger = trigger
        self.actions = actions
        self.execution_log = []
    
    def execute(self, data: Dict) -> Dict:
        """Execute workflow if trigger condition is met"""
        if not self.trigger.should_trigger(data):
            return {"executed": False, "reason": "Trigger condition not met"}
        
        results = {
            "workflow": self.name,
            "timestamp": datetime.now().isoformat(),
            "triggered": True,
            "actions": []
        }
        
        for action in self.actions:
            try:
                action_result = action.execute(data)
                results["actions"].append({
                    "action": action.name,
                    "status": "success",
                    "result": action_result
                })
            except Exception as e:
                results["actions"].append({
                    "action": action.name,
                    "status": "error",
                    "error": str(e)
                })
        
        self.execution_log.append(results)
        return results

class WorkflowEngine:
    """Manages and executes multiple workflows"""
    def __init__(self):
        self.workflows: List[Workflow] = []
    
    def register_workflow(self, workflow: Workflow):
        """Register a new workflow"""
        self.workflows.append(workflow)
    
    def execute_all(self, data: Dict) -> List[Dict]:
        """Execute all registered workflows"""
        results = []
        for workflow in self.workflows:
            result = workflow.execute(data)
            results.append(result)
        return results


# Pre-built workflow actions
def create_support_ticket(data: Dict) -> Dict:
    """Mock action: Create support ticket"""
    return {
        "ticket_id": f"TICKET-{datetime.now().timestamp()}",
        "created": datetime.now().isoformat(),
        "message": data.get("user_message", ""),
        "priority": "high" if "negative" in data.get("sentiment", "").lower() else "normal"
    }

def send_thank_you_email(data: Dict) -> Dict:
    """Mock action: Send thank you email"""
    return {
        "email_sent": True,
        "recipient": data.get("customer_email", "customer@example.com"),
        "template": "thank_you",
        "sent_at": datetime.now().isoformat()
    }

def log_feedback(data: Dict) -> Dict:
    """Mock action: Log feedback to database"""
    return {
        "logged": True,
        "feedback_id": f"FB-{datetime.now().timestamp()}",
        "sentiment": data.get("sentiment", ""),
        "timestamp": datetime.now().isoformat()
    }

def escalate_to_manager(data: Dict) -> Dict:
    """Mock action: Escalate to manager"""
    return {
        "escalated": True,
        "manager_assigned": "manager@company.com",
        "priority": "urgent",
        "created_at": datetime.now().isoformat()
    }


# Create default workflows
def create_default_workflows() -> WorkflowEngine:
    """Create and configure default workflows"""
    engine = WorkflowEngine()
    
    # Workflow 1: Negative sentiment -> Create ticket + escalate
    negative_trigger = WorkflowTrigger(
        "negative_sentiment",
        lambda data: "negative" in str(data.get("sentiment", "")).lower()
    )
    engine.register_workflow(Workflow(
        "negative_feedback_workflow",
        negative_trigger,
        [
            WorkflowAction("create_ticket", create_support_ticket),
            WorkflowAction("escalate", escalate_to_manager)
        ]
    ))
    
    # Workflow 2: Positive sentiment -> Send thank you
    positive_trigger = WorkflowTrigger(
        "positive_sentiment",
        lambda data: "positive" in str(data.get("sentiment", "")).lower()
    )
    engine.register_workflow(Workflow(
        "positive_feedback_workflow",
        positive_trigger,
        [
            WorkflowAction("send_email", send_thank_you_email),
            WorkflowAction("log_feedback", log_feedback)
        ]
    ))
    
    return engine
