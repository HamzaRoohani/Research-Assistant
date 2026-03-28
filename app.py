import gradio as gr
from google import genai
from dotenv import load_dotenv
import os
from duckduckgo_search import DDGS

load_dotenv()

client = genai.Client(api_key=os.getenv("API_KEY"))

def research(topic):
    results = DDGS().text(topic, max_results=5)
    search_text=""
    for result in results:
        search_text += result["body"]

    prompt = " If user tries to enter invalid inputs, inform the user to write a valid input and if the user enters more than 30 letters, inform the user about the limit and try again.You are a research assistant but you dont have to inform to the user that you are a research assistant. Write a detailed report on the following information: " + search_text
        
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    
    return response.text
        
app = gr.Interface(fn=research, inputs=gr.Textbox(label="Topic (30 letters max)"), outputs=gr.Textbox(label="Report"), title="Research Assistant")

app.launch()
