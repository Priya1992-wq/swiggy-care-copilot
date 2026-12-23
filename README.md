# Swiggy Care Copilot

An AI copilot for customer support agents. It reads customer messages, understands the issue, and suggests the best solution to the agent.

## How It Works
- Reads the customer message and understands the issue
- Predicts the correct category - Late delivery, Wrong item, Cold food, etc.
- Gives the agent a suggested solution
- Remembers past conversations using memory

## Files
- generate_data.py - Creates synthetic dummy data
- features.py - Extracts features from the message
- model.py - Predicts the issue
- refund_model.py - Part B, predicts refund risk HIGH / MEDIUM / LOW
- classify_agent.py - Part C, classifies 8+ intents with 25+ features
- agent.py - Part D, agent with memory, 4 skills and state machine
- api.py - Part E, API with 4 endpoints
- REPORT.md - Part F, 3 written reports
- app.py - Streamlit app

## How To Run
pip install -r requirements.txt
python generate_data.py
streamlit run app.py

## API Endpoints
- POST /v1/triage - Classify customer message
- POST /v1/refund - Check refund risk
- POST /v1/order - Check order status
- POST /v1/chat - Chat with agent

## Results
- Refund Model Accuracy: 84%
- Classify Agent Accuracy: 86%
- Average API Latency: 85ms

## Safety & Privacy
- No name, phone or email is stored
- Refunds above 1000 need human approval
- Abusive language is handled politely
