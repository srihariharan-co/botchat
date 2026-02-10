# Gemini Chatbot Setup Guide

## Prerequisites
- Python 3.8 or higher
- Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)

## Installation Steps

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variable (Windows PowerShell):**
   ```powershell
   $env:GEMINI_API_KEY = "your-api-key-here"
   ```
   
   Or **Set up environment variable (Windows CMD):**
   ```cmd
   set GEMINI_API_KEY=your-api-key-here
   ```

   Or **Set up environment variable (Permanent - Windows):**
   - Right-click on "This PC" or "My Computer" → Properties
   - Click "Advanced system settings"
   - Click "Environment Variables"
   - Click "New" under "User variables" or "System variables"
   - Variable name: `GEMINI_API_KEY`
   - Variable value: `your-actual-api-key-here`
   - Click OK and restart your terminal

3. **Run the chatbot:**
   ```bash
   streamlit run bot.py
   ```

The app will open in your browser at `http://localhost:8501`

## Features
- ✅ Real-time chat interface
- ✅ Conversation history maintained during session
- ✅ Powered by Google Gemini API
- ✅ Simple and clean UI with Streamlit

## Usage
1. Type your message in the chat input box
2. Press Enter or click the send button
3. Wait for Gemini to respond
4. Continue the conversation
