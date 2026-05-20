# Azure AI Service Chatbot Project

This project contains a traditional rule based chatbot enhanced with Azure AI Language Service sentiment analysis.

Files:
chatbot.py - chatbot source code
requirements.txt - Python dependencies
sample_transcript.txt - sample chatbot interaction transcript

Setup:
1. Install Python 3.8+
2. Install dependencies:

pip install -r requirements.txt

3. Set Azure environment variables in PowerShell:

$env:AZURE_API_KEY="YOUR_KEY"
$env:AZURE_ENDPOINT="https://msai631-chatbot-ai.cognitiveservices.azure.com/"

4. Run:

python chatbot.py

Capabilities:
- greetings
- help menu
- chatbot/project FAQ
- mock weather
- date/time
- thanks response
- Azure sentiment analysis
- graceful exit