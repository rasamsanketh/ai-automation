import os
from openai import OpenAI

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable not set. Please set your OpenAI API key.")

client = OpenAI(api_key=api_key)

text = input("Enter a message: ")

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a classifier."},
        {"role": "user", "content": f"Classify this message as Positive or Negative:\n{text}"}
    ]
)

result = response.choices[0].message.content
print("AI Output:", result)

if "negative" in result.lower():
    print("Action: Create support ticket")
else:
    print("Action: Send thank-you message")
