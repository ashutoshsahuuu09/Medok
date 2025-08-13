import requests
import json
import gradio as gr

url = "http://localhost:11434/api/generate"
headers = {'Content-Type': 'application/json'}

# Keep a persistent session
session = requests.Session()

def generate_response(prompt):
    data = {
        "model": "Medok",
        "prompt": prompt,
        "stream": False
    }

    response = session.post(url, headers=headers, json=data)  # send JSON directly
    if response.status_code == 200:
        return response.json()['response']
    else:
        return f"Error: {response.text}"

with gr.Blocks(css=".gradio-container {background-color: #0d1117; color: white;}") as demo:
    gr.Markdown(
        "<h1 style='text-align: center; color: #58a6ff;'>🚀 Medok Chat</h1>"
        "<p style='text-align: center;'>Talk to your AI in style!</p>"
    )
    
    with gr.Row():
        with gr.Column():
            user_input = gr.Textbox(
                label="💬 Your Prompt",
                placeholder="Type your code request here...",
                lines=4
            )
            output_box = gr.Textbox(
                label="🤖 AI Response",
                placeholder="Response will appear here...",
                lines=6
            )
            submit_btn = gr.Button("✨ Generate", variant="primary")

    submit_btn.click(generate_response, inputs=user_input, outputs=output_box)

demo.launch()
