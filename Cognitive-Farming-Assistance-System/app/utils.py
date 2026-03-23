import os
import pickle
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.image import img_to_array
from PIL import Image
import requests
from config.settings import DISEASE_CLASSES, WEATHER_API_URL

def load_crop_model(config):
    with open(config['CROP_MODEL_PATH'], 'rb') as f:
        return pickle.load(f)

def load_fertilizer_model(config):
    with open(config['FERTILIZER_MODEL_PATH'], 'rb') as f:
        model = pickle.load(f)
    
    le_path = os.path.join(config['MODELS_DIR'], 'fertilizer_le.pkl')
    with open(le_path, 'rb') as f:
        le = pickle.load(f)
    return model, le

def load_disease_model(config):
    # Dummy load if file doesn't exist properly, but we created an h5
    try:
        return tf.keras.models.load_model(config['DISEASE_MODEL_PATH'])
    except Exception as e:
        print(f"Error loading disease model: {e}")
        return None

def predict_crop(model, features):
    # features: [N, P, K, temp, humidity, ph, rainfall]
    prediction = model.predict([features])
    return prediction[0]

def predict_fertilizer(model, le, features):
    # features: [N, P, K, Crop_Type_Encoded]
    prediction = model.predict([features])
    return prediction[0]

def predict_disease(model, image_path):
    if model is None:
        return "Model not found or failed to load"
    try:
        img = Image.open(image_path)
        img = img.convert('RGB')  # Ensure 3 channels
        img = img.resize((224, 224))
        img_array = img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = img_array / 255.0

        predictions = model.predict(img_array)
        class_idx = np.argmax(predictions, axis=1)[0]
        return DISEASE_CLASSES.get(class_idx, "Unknown Disease")
    except Exception as e:
        return str(e)

def get_weather(city, api_key):
    try:
        url = f"{WEATHER_API_URL}?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return {
                'temperature': data['main']['temp'],
                'humidity': data['main']['humidity'],
                'description': data['weather'][0]['description'],
                'city': data['name']
            }
        else:
            # Fallback to mock data for demonstration if API key is invalid/missing
            return {
                'temperature': round(np.random.uniform(20.0, 35.0), 1),
                'humidity': int(np.random.uniform(40, 90)),
                'description': 'Clear sky (Mock Data)',
                'city': city.capitalize()
            }
    except Exception:
        # Fallback to mock data on exception
        return {
            'temperature': round(np.random.uniform(20.0, 35.0), 1),
            'humidity': int(np.random.uniform(40, 90)),
            'description': 'Cloudy (Mock Data)',
            'city': city.capitalize()
        }
