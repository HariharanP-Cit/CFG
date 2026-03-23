import os
import pandas as pd
import numpy as np
from PIL import Image

def generate_crop_dataset(path):
    print("Generating crop_dataset.csv...")
    np.random.seed(42)
    labels = ['rice', 'maize', 'chickpea', 'kidneybeans', 'pigeonpeas',
             'mothbeans', 'mungbean', 'blackgram', 'lentil', 'pomegranate',
             'banana', 'mango', 'grapes', 'watermelon', 'muskmelon', 'apple',
             'orange', 'papaya', 'coconut', 'cotton', 'jute', 'coffee']
    
    n_samples = 2200
    data = {
        'N': np.random.randint(0, 140, n_samples),
        'P': np.random.randint(5, 145, n_samples),
        'K': np.random.randint(5, 205, n_samples),
        'temperature': np.random.uniform(8.8, 43.6, n_samples).round(2),
        'humidity': np.random.uniform(14.2, 99.9, n_samples).round(2),
        'ph': np.random.uniform(3.5, 9.9, n_samples).round(2),
        'rainfall': np.random.uniform(20.2, 298.5, n_samples).round(2),
        'label': np.random.choice(labels, n_samples)
    }
    df = pd.DataFrame(data)
    df.to_csv(path, index=False)
    print(f"Saved to {path}")

def generate_fertilizer_dataset(path):
    print("Generating fertilizer_dataset.csv...")
    crops = ['rice', 'maize', 'chickpea', 'cotton', 'coffee']
    
    n_samples = 500
    data = {'Nitrogen': [], 'Phosphorus': [], 'Potassium': [], 'Crop Type': [], 'Fertilizer Name': []}
    
    for _ in range(n_samples):
        n = np.random.randint(0, 140)
        p = np.random.randint(0, 145)
        k = np.random.randint(0, 205)
        
        # Simple logical rules to assign fertilizer
        if n > 100:
            fert = 'Urea'
        elif p > 100 and n < 50:
            fert = 'DAP'
        elif k > 100:
            fert = '10-26-26'
        elif n > 50 and p > 50 and k > 50:
            fert = '17-17-17'
        elif n < 50 and p < 50 and k < 50:
            fert = '20-20'
        elif n > 50 and p > 50:
            fert = '28-28'
        else:
            fert = '14-35-14'
            
        data['Nitrogen'].append(n)
        data['Phosphorus'].append(p)
        data['Potassium'].append(k)
        data['Crop Type'].append(np.random.choice(crops))
        data['Fertilizer Name'].append(fert)

    df = pd.DataFrame(data)
    df.to_csv(path, index=False)
    print(f"Saved to {path}")

def generate_weather_dataset(path):
    print("Generating weather_dataset.csv...")
    n_samples = 365
    data = {
        'date': pd.date_range(start='2023-01-01', periods=n_samples),
        'temperature': np.random.uniform(10, 40, n_samples).round(2),
        'humidity': np.random.uniform(30, 90, n_samples).round(2),
        'rainfall': np.random.uniform(0, 50, n_samples).round(2)
    }
    df = pd.DataFrame(data)
    df.to_csv(path, index=False)
    print(f"Saved to {path}")

def generate_dummy_images(base_path):
    print("Generating dummy plant disease images...")
    classes = ['Apple___Apple_scab', 'Apple___healthy', 'Corn_(maize)___Common_rust_', 'Potato___Early_blight']
    
    for cls in classes:
        cls_path = os.path.join(base_path, cls)
        os.makedirs(cls_path, exist_ok=True)
        # Create 2 dummy images per class
        for i in range(2):
            img = Image.new('RGB', (224, 224), color = (73, 109, 137))
            img.save(os.path.join(cls_path, f'dummy_{i}.jpg'))
    print(f"Saved dummy images to {base_path}")

if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.abspath(__file__))
    generate_crop_dataset(os.path.join(base_dir, 'crop_dataset.csv'))
    generate_fertilizer_dataset(os.path.join(base_dir, 'fertilizer_dataset.csv'))
    generate_weather_dataset(os.path.join(base_dir, 'weather_dataset.csv'))
    
    img_path = os.path.join(base_dir, 'plant_disease_images')
    if not os.path.exists(img_path):
        os.makedirs(img_path)
    generate_dummy_images(img_path)
    
    print("Datasets generation complete.")
