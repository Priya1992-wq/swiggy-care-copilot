# Swiggy Care Copilot

Customer support agent  AI copilot.

## working
- Read the customer maggage and understand the issue
- predicts the correct category-Late delivery, worng item,cold food etc
- gives the agent a suggested solution 


## Files
- generate_data.py - creates synthetic dummy data
- features.py - extracts features from the message
- model.py - predicts the issue
- app.py - Streamlit app

## how to run
pip install -r requirements.txt
python src/generate_data.py
streamlit run app.py
