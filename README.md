# Day 1 — AI CLI Chatbot

> A command-line chatbot that uses the OpenAI API to hold a conversation, built as Day 1 of my AI Enablement portfolio.

## What This Does
A Python script that lets you have a back-and-forth conversation with GPT-4o-mini directly in your terminal. It remembers the full conversation history so responses are contextually aware.

## Why I Built It
Every AI product — from ChatGPT to enterprise copilots — works by sending messages to an LLM API and handling the response. This project demonstrates I can do that programmatically, not just through a UI.

## Tech Stack
- Python 3.14
- OpenAI API (GPT-4o-mini)
- python-dotenv (secure API key management)

## How to Run It
1. Clone the repo
2. `pip3 install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your OpenAI API key
4. `python3 chatbot.py`

## What I Learned
Managing conversation history as a list of message objects is the foundation of how all LLM applications maintain context. Getting this right in raw Python gave me a clear understanding of what frameworks like LangChain abstract away.
