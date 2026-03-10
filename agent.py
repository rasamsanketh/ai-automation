"""
AI Agent with step-by-step reasoning and action execution
Implements multi-step agent pattern for complex tasks
"""
from openai import OpenAI
from config import OPENAI_API_KEY
import json

class AIAgent:
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.model = "gpt-3.5-turbo"
        self.conversation_history = []
        
    def analyze_message(self, user_message: str) -> dict:
        """
        Step 1: Analyze user message for sentiment and intent
        """
        self.conversation_history = [
            {"role": "system", "content": "You are an expert sentiment analyzer and customer service classifier."}
        ]
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.conversation_history + [
                {"role": "user", "content": f"Analyze this customer message and classify sentiment:\n{user_message}"}
            ]
        )
        
        analysis = response.choices[0].message.content
        self.conversation_history.append({"role": "user", "content": user_message})
        self.conversation_history.append({"role": "assistant", "content": analysis})
        
        return {"step": 1, "task": "sentiment_analysis", "result": analysis}
    
    def determine_action(self, sentiment_analysis: str) -> dict:
        """
        Step 2: Determine recommended action based on analysis
        """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.conversation_history + [
                {"role": "user", "content": f"Based on this analysis: {sentiment_analysis}\n\nRecommend ONE action from: create_ticket, send_email, log_feedback, escalate"}
            ]
        )
        
        action_response = response.choices[0].message.content
        self.conversation_history.append({"role": "assistant", "content": action_response})
        
        return {"step": 2, "task": "action_determination", "result": action_response}
    
    def generate_response(self, sentiment_analysis: str) -> dict:
        """
        Step 3: Generate appropriate response for customer
        """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.conversation_history + [
                {"role": "user", "content": f"Generate a professional customer response based on: {sentiment_analysis}"}
            ]
        )
        
        customer_response = response.choices[0].message.content
        self.conversation_history.append({"role": "assistant", "content": customer_response})
        
        return {"step": 3, "task": "response_generation", "result": customer_response}
    
    def execute_workflow(self, user_message: str) -> dict:
        """
        Execute complete multi-step workflow
        """
        # Step 1: Analyze
        analysis = self.analyze_message(user_message)
        
        # Step 2: Determine action
        action = self.determine_action(analysis["result"])
        
        # Step 3: Generate response
        response = self.generate_response(analysis["result"])
        
        return {
            "user_message": user_message,
            "steps": [analysis, action, response],
            "summary": {
                "analysis": analysis["result"],
                "action": action["result"],
                "response": response["result"]
            }
        }
