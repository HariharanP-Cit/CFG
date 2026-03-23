import os
from flask import Blueprint, render_template, request, current_app, flash, redirect, url_for, jsonify
from werkzeug.utils import secure_filename
from app.utils import (load_crop_model, load_fertilizer_model, load_disease_model, 
                       predict_crop, predict_fertilizer, predict_disease, get_weather)
from app.models import get_db

main = Blueprint('main', __name__)
from app.chatbot import get_chatbot_response

# Lazy loading models
crop_model = None
fert_model = None
fert_le = None
disease_model = None

@main.before_app_request
def load_models():
    global crop_model, fert_model, fert_le, disease_model
    if crop_model is None:
        crop_model = load_crop_model(current_app.config)
    if fert_model is None:
        fert_model, fert_le = load_fertilizer_model(current_app.config)
    if disease_model is None:
        disease_model = load_disease_model(current_app.config)

def log_query(query_type, result):
    db = get_db()
    db.execute('INSERT INTO queries (type, result) VALUES (?, ?)', (query_type, str(result)))
    db.commit()

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/crop', methods=['GET', 'POST'])
def crop_recommendation():
    result = None
    if request.method == 'POST':
        try:
            n = float(request.form['nitrogen'])
            p = float(request.form['phosphorus'])
            k = float(request.form['potassium'])
            temp = float(request.form['temperature'])
            hum = float(request.form['humidity'])
            ph = float(request.form['ph'])
            rain = float(request.form['rainfall'])

            features = [n, p, k, temp, hum, ph, rain]
            result = predict_crop(crop_model, features)
            log_query('crop', result)
        except Exception as e:
            flash(f"Error processing input: {e}", "danger")
    
    return render_template('crop.html', result=result)

@main.route('/fertilizer', methods=['GET', 'POST'])
def fertilizer_recommendation():
    result = None
    if request.method == 'POST':
        try:
            n = float(request.form['nitrogen'])
            p = float(request.form['phosphorus'])
            k = float(request.form['potassium'])
            crop_name = request.form['crop_type']

            # Encode crop name using loaded LabelEncoder
            # Handling unknown classes gracefully (though dummy le will have limited classes)
            if crop_name in fert_le.classes_:
                crop_encoded = fert_le.transform([crop_name])[0]
            else:
                crop_encoded = 0 # Fallback

            features = [n, p, k, crop_encoded]
            result = predict_fertilizer(fert_model, fert_le, features)
            log_query('fertilizer', result)
        except Exception as e:
            flash(f"Error processing input: {e}", "danger")

    return render_template('fertilizer.html', result=result)

@main.route('/disease', methods=['GET', 'POST'])
def disease_detection():
    result = None
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file part', 'danger')
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            flash('No selected file', 'danger')
            return redirect(request.url)
            
        if file:
            filename = secure_filename(file.filename)
            upload_path = current_app.config['UPLOAD_FOLDER']
            os.makedirs(upload_path, exist_ok=True)
            filepath = os.path.join(upload_path, filename)
            file.save(filepath)
            
            result = predict_disease(disease_model, filepath)
            log_query('disease', result)
            
    return render_template('disease.html', result=result)

@main.route('/weather', methods=['GET', 'POST'])
def weather_dashboard():
    weather_data = None
    if request.method == 'POST':
        city = request.form.get('city')
        api_key = current_app.config['WEATHER_API_KEY']
        weather_data = get_weather(city, api_key)
        if not weather_data:
            flash("Could not retrieve weather data. Check city name or API key.", "danger")
            
    return render_template('weather.html', weather=weather_data)

@main.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '')
    if not user_message:
        return jsonify({'response': 'Please provide a message.'}), 400
        
    try:
        response_text = get_chatbot_response(user_message)
        return jsonify({'response': response_text})
    except Exception as e:
        return jsonify({'response': f"An error occurred: {str(e)}"}), 500
