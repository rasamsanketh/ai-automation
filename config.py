import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable not set")

# Flask Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "dev-key-change-in-production")
DEBUG = os.getenv("DEBUG", "False") == "True"
PORT = int(os.getenv("PORT", 5000))

# Workflow Configuration
SUPPORTED_ACTIONS = {
    "create_ticket": "Create support ticket",
    "send_email": "Send thank-you email",
    "log_feedback": "Log feedback to database",
    "escalate": "Escalate to manager"
}
