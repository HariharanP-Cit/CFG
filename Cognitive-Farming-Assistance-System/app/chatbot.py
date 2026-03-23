import os
import google.generativeai as genai
from flask import current_app

context_cache = None

def get_training_data_context():
    global context_cache
    if context_cache is not None:
        return context_cache
        
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    crop_path = os.path.join(base_dir, 'datasets', 'crop_dataset.csv')
    fert_path = os.path.join(base_dir, 'datasets', 'fertilizer_dataset.csv')
    disease_info = "Common diseases include Apple Scab, Corn Common Rust, Grape Black Rot, Potato Early Blight, Tomato Late Blight. These are detected via images uploaded to the system."
    
    contextChunks = []
    if os.path.exists(crop_path):
        with open(crop_path, 'r', encoding='utf-8', errors='ignore') as f:
            contextChunks.append("--- CROP DATASET ---\n" + f.read())
    if os.path.exists(fert_path):
        with open(fert_path, 'r', encoding='utf-8', errors='ignore') as f:
            contextChunks.append("--- FERTILIZER DATASET ---\n" + f.read())
            
    contextChunks.append("--- DISEASE CONTEXT ---\n" + disease_info)
            
    context_cache = "\n\n".join(contextChunks)
    return context_cache

def get_chatbot_response(user_message):
    api_key = current_app.config.get('GEMINI_API_KEY') or os.environ.get('GEMINI_API_KEY')
    if not api_key:
        return "I'm currently unable to chat because the Gemini API key is missing. Please ask the administrator to configure it."
    
    genai.configure(api_key=api_key)
    
    try:
        context = get_training_data_context()
        
        system_prompt = f"""You are the SmartFarming Assistant, an AI expert in agriculture, crop recommendation, 
fertilizers, and plant diseases. You support multiple languages. 
Always reply in the same language the user uses.
You must be precise and base your answers on the following training data available in the system:

Data Context:
{context}

Provide clear, helpful, and concise answers."""

        model = genai.GenerativeModel('gemini-2.5-flash', system_instruction=system_prompt)
        response = model.generate_content(user_message)
        return response.text
    except Exception as e:
        print("Chatbot Error:", e)
        return "Sorry, I ran into an issue while trying to access the AI models."
