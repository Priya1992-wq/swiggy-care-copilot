# Swiggy Care Copilot

Customer support agent ke liye AI copilot.

## working
- Customer ka message padh ke issue samajhta hai
- Sahi category batata hai - Late delivery, Wrong item, Cold food, etc.
- Agent ko suggested solution deta hai

## Files
- generate_data.py - Dummy data banata hai
- features.py - Message se features nikalta hai
- model.py - Issue predict karta hai
- app.py - Streamlit app

## how to work
pip install -r requirements.txt
python src/generate_data.py
streamlit run app.py
