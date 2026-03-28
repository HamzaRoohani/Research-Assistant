---
title: Research Assistant
emoji: 🏆
colorFrom: pink
colorTo: red
sdk: gradio
sdk_version: 6.10.0
app_file: app.py
pinned: false
license: mit
short_description: Assistant designed to generate detailed info about a topic
---

Check out the configuration reference at https://huggingface.co/docs/hub/spaces-config-reference

An intelligent AI-powered research agent that autonomously searches the web, reads multiple sources, and generates a detailed research report on any topic — all in seconds!

Live Demo
[Try it on Hugging Face Spaces](https://huggingface.co/spaces/HamzaRoohani/Research-Assistant)

What Makes This Agentic?
Unlike a simple chatbot, this app acts as an autonomous agent — it doesn't just answer from memory. It:
1. Searches the web using DuckDuckGo for real-time information
2. Reads multiple sources and combines them
3. Reasons and writes a full structured research report
4. Validates user input and guides the user if input is invalid

What It Does
- Takes any research topic as input
- Autonomously searches the web for the latest information
- Combines results from 5 different sources
- Generates a clean, detailed research report using Google Gemini
- Handles invalid inputs gracefully

Tech Stack
- Python
- Google Gemini 2.5 Flash
- DuckDuckGo Search
- Gradio
- Hugging Face Spaces

How It Works
- User enters topic
- DuckDuckGo searches the web (first 5 sources)
- Results combined into one context
- Gemini reads and reasons over context
- Full research report generated
- Report displayed to user

#AI #MachineLearning #Python #Gradio #HuggingFace #GenerativeAI #LLM