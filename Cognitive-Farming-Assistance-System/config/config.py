import os

class Config:
    """Base Configuration."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'super-secret-key')
    BASE_DIR = os.path.abspath(os.path.dirname(os.path.dirname(__file__)))
    DATABASE_PATH = os.path.join(BASE_DIR, 'database', 'farming.db')
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB max upload
    
    # Models path
    MODELS_DIR = os.path.join(BASE_DIR, 'ml_models')
    CROP_MODEL_PATH = os.path.join(MODELS_DIR, 'crop_model.pkl')
    FERTILIZER_MODEL_PATH = os.path.join(MODELS_DIR, 'fertilizer_model.pkl')
    DISEASE_MODEL_PATH = os.path.join(MODELS_DIR, 'disease_model.h5')
    
    # Weather API Key (OpenWeatherMap) Replace with your actual key
    WEATHER_API_KEY = os.environ.get('WEATHER_API_KEY', 'your_dummy_api_key')
    
    # Gemini API Key for chatbot
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', 'AIzaSyCYQb0cS4KgGbt-tEGhwO6bLFgtuQL_pHc')
