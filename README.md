# AI Automation Platform - Sentiment Analysis & Workflow Automation

A professional, production-ready AI automation system that combines multi-step AI reasoning with Zapier-style workflow automation for intelligent customer message analysis and automated response routing.

## 🎯 Features

### 1. **Multi-Step AI Agent**
- **Step 1**: Analyze customer sentiment with advanced NLP
- **Step 2**: Determine recommended action based on analysis
- **Step 3**: Generate professional customer response
- Maintains conversation context across multi-turn interactions

### 2. **Zapier-Style Workflow Automation**
- **Trigger-based workflows**: Automatically execute actions based on conditions
- **Pre-built workflows**:
  - Negative sentiment → Create support ticket + Escalate
  - Positive sentiment → Send thank-you email + Log feedback
- Extensible action system for custom integrations

### 3. **Web Interface**
- Beautiful, responsive React-style UI
- Real-time processing with visual feedback
- Processing history and analytics
- Professional branding and UX

### 4. **RESTful API**
- `/api/process` - Main analysis endpoint
- `/api/history` - Retrieve processing history
- `/api/health` - Health check endpoint
- JSON-based request/response format

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

### Installation

1. **Clone or download the project**
```bash
cd ai-automation
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Create `.env` file**
```bash
cp .env.example .env
```

4. **Add your OpenAI API key to `.env`**
```
OPENAI_API_KEY=sk-proj-...your-key-here...
```

5. **Run the application**
```bash
python app.py
```

6. **Open in browser**
Navigate to `http://localhost:5000`

## 📁 Project Structure

```
ai-automation/
├── app.py                    # Flask web application
├── agent.py                  # Multi-step AI agent
├── workflows.py              # Workflow engine & actions
├── config.py                 # Configuration management
├── requirements.txt          # Python dependencies
├── .env.example              # Environment variables template
├── templates/
│   └── index.html           # Web form interface
├── static/
│   └── style.css            # Styling
└── README.md                # This file
```

## 🤖 How It Works

### Agent Workflow
```
User Message
    ↓
[Step 1] Sentiment Analysis → "The product is broken!"
    ↓
[Step 2] Action Determination → "Create support ticket & escalate"
    ↓
[Step 3] Response Generation → "I'm sorry to hear that..."
    ↓
Trigger Workflows (Negative sentiment detected)
    ↓
Execute Actions:
  • Create ticket: TICKET-1707545892.123
  • Escalate: manager@company.com
```

### Workflow System
- **Engine**: Manages multiple workflows
- **Triggers**: Conditions that activate workflows
- **Actions**: Tasks executed when triggered
- **Log**: Complete execution history

## 📊 API Usage

### Analyze Message
```bash
curl -X POST http://localhost:5000/api/process \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Your customer message here",
    "email": "customer@example.com"
  }'
```

### Response Example
```json
{
  "status": "success",
  "agent_analysis": {
    "sentiment_analysis": "Negative - Customer is frustrated",
    "recommended_action": "Create support ticket and escalate",
    "customer_response": "Thank you for reporting this..."
  },
  "automation": {
    "workflows_executed": 2,
    "details": [...]
  }
}
```

## 🔧 Customization

### Add Custom Workflows
```python
from workflows import Workflow, WorkflowTrigger, WorkflowAction

# Define trigger
my_trigger = WorkflowTrigger(
    "my_condition",
    lambda data: "urgent" in data.get("sentiment", "").lower()
)

# Define actions
my_action = WorkflowAction(
    "my_action",
    lambda data: {"executed": True, "data": data}
)

# Create workflow
my_workflow = Workflow("my_workflow", my_trigger, [my_action])

# Register
workflow_engine.register_workflow(my_workflow)
```

### Extend AI Agent
Modify `agent.py` to add more analysis steps:
```python
def additional_analysis(self, data):
    # Your custom analysis logic
    pass
```

## 📈 For Your Resume

This project demonstrates:

1. **Full-Stack Development**
   - Backend: Python/Flask REST API
   - Frontend: HTML/CSS/JavaScript
   - Database: JSON-based history storage

2. **AI/ML Integration**
   - OpenAI API integration
   - Multi-step reasoning patterns
   - Prompt engineering

3. **Software Architecture**
   - Clean code principles (OOP)
   - Design patterns (Factory, Observer)
   - Scalable workflow engine
   - Configuration management

4. **DevOps & Deployment Ready**
   - Environment configuration
   - Modular codebase
   - Error handling
   - Logging infrastructure

5. **Production Features**
   - API health checks
   - Error handling
   - Processing history
   - Extensible action system

## 🌐 Deployment Options

### Local Development
```bash
python app.py
```

### Docker (Coming soon)
```bash
docker build -t ai-automation .
docker run -p 5000:5000 ai-automation
```

### Cloud Deployment
- **Heroku**: `git push heroku main`
- **AWS**: Use Elastic Beanstalk
- **Google Cloud**: Run on Cloud Run
- **Azure**: Deploy to App Service

## 📝 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | Required |
| `DEBUG` | Flask debug mode | False |
| `PORT` | Server port | 5000 |
| `SECRET_KEY` | Flask secret key | dev-key |

## 🐛 Troubleshooting

**Issue**: `OPENAI_API_KEY not set`
- Solution: Check your `.env` file and ensure the variable is set

**Issue**: Port 5000 already in use
- Solution: Change PORT in `.env` or kill the process: `lsof -ti:5000 | xargs kill -9`

**Issue**: `ModuleNotFoundError: No module named 'openai'`
- Solution: Run `pip install -r requirements.txt`

## 🎓 Learning Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Flask Documentation](https://flask.palletsprojects.com)
- [Workflow Automation Patterns](https://en.wikipedia.org/wiki/Workflow_automation)

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Next Steps

1. ✅ Test the application locally
2. 🔐 Secure API keys for production
3. 📦 Add database integration (PostgreSQL/MongoDB)
4. 🔗 Connect external services (Stripe, Slack, etc.)
5. 📊 Add analytics dashboard
6. 🚀 Deploy to cloud platform

---

**Built for**: Portfolio, Resume, AI Learning

**Technologies**: Python, Flask, OpenAI GPT-3.5-Turbo, Workflow Automation, REST API
