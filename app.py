import gradio as gr
from openai import OpenAI

# Add your OpenAI API Key
client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

# Chatbot response function
def chatbot_response(message, history):

    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        }
    ]

    # Add previous chat history
    for human, assistant in history:
        messages.append({"role": "user", "content": human})
        messages.append({"role": "assistant", "content": assistant})

    # Add current user message
    messages.append({"role": "user", "content": message})

    # OpenAI API call
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0.7,
        max_tokens=300
    )

    reply = response.choices[0].message.content

    return reply

# Create Gradio Chat Interface
chatbot = gr.ChatInterface(
    fn=chatbot_response,
    title="Conversational AI Chatbot",
    description="AI-powered chatbot using OpenAI GPT model"
)

# Launch application
chatbot.launch()