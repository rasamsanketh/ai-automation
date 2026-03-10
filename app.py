"""
AI Automation Platform - Flask Web Application
Professional resume-ready sentiment analysis and workflow automation system
"""
from flask import Flask, render_template, request, jsonify
from agent import AIAgent
from workflows import create_default_workflows
from config import SECRET_KEY, DEBUG, PORT
import os

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Initialize AI Agent and Workflow Engine
agent = AIAgent()
workflow_engine = create_default_workflows()

# Store processing history
processing_history = []

@app.route('/')
def index():
    """Home page with web form"""
    return render_template('index.html')

@app.route('/api/process', methods=['POST'])
def process_message():
    """
    Main API endpoint: Process customer message through AI agent and workflows
    Returns: Analysis, recommended action, and automated workflow execution
    """
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'error': 'Message cannot be empty'}), 400
        
        # Step 1-3: Execute multi-step AI agent workflow
        agent_result = agent.execute_workflow(user_message)
        
        # Step 4: Execute automation workflows based on agent analysis
        workflow_data = {
            "user_message": user_message,
            "sentiment": agent_result["summary"]["analysis"],
            "action": agent_result["summary"]["action"],
            "customer_email": data.get('email', 'customer@example.com')
        }
        
        workflow_results = workflow_engine.execute_all(workflow_data)
        
        response = {
            'status': 'success',
            'message': 'Processing complete',
            'agent_analysis': {
                'sentiment_analysis': agent_result["summary"]["analysis"],
                'recommended_action': agent_result["summary"]["action"],
                'customer_response': agent_result["summary"]["response"]
            },
            'automation': {
                'workflows_executed': len([w for w in workflow_results if w.get('triggered')]),
                'details': workflow_results
            }
        }
        
        # Store in history
        processing_history.append({
            'message': user_message,
            'response': response
        })
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': str(e)
        }), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    """Get processing history"""
    return jsonify({
        'total_processed': len(processing_history),
        'history': processing_history[-10:]  # Last 10 entries
    }), 200

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'AI Automation Platform',
        'version': '1.0.0'
    }), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("""
    ╔══════════════════════════════════════════════════════╗
    ║     AI Automation Platform - Sentiment Analysis     ║
    ║                Resume-Ready Project                 ║
    ╚══════════════════════════════════════════════════════╝
    
    🚀 Starting server at http://localhost:5000
    📊 Features: Multi-step AI Agent + Zapier-style Workflows
    💾 API Endpoint: POST /api/process
    
    Press CTRL+C to stop the server
    """)
    app.run(debug=DEBUG, port=PORT)
