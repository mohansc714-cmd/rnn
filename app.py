from flask import Flask, request, jsonify, render_template
import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle
import numpy as np
from preprocess import clean_resume
import os

app = Flask(__name__)

# Load model and artifacts
model = None
tokenizer = None
le = None

def load_all():
    global model, tokenizer, le
    if os.path.exists('model/resume_rnn_model.h5'):
        model = tf.keras.models.load_model('model/resume_rnn_model.h5')
    if os.path.exists('model/tokenizer.pkl'):
        with open('model/tokenizer.pkl', 'rb') as f:
            tokenizer = pickle.load(f)
    if os.path.exists('model/label_encoder.pkl'):
        with open('model/label_encoder.pkl', 'rb') as f:
            le = pickle.load(f)

# Initial load attempt
load_all()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None or tokenizer is None or le is None:
        load_all()
        if model is None:
            return jsonify({'error': 'Model not trained yet. Please run train.py first.'}), 500

    data = request.get_json()
    resume_text = data.get('resume', '')
    
    if not resume_text:
        return jsonify({'error': 'No resume text provided'}), 400

    # Preprocess
    cleaned_txt = clean_resume(resume_text)
    seq = tokenizer.texts_to_sequences([cleaned_txt])
    padded = pad_sequences(seq, maxlen=200, padding='post', truncating='post')
    
    # Predict
    prediction = model.predict(padded)
    predicted_class_index = np.argmax(prediction)
    result = le.inverse_transform([predicted_class_index])[0]
    
    # Get confidence score
    confidence = float(np.max(prediction))
    
    return jsonify({
        'category': result,
        'confidence': confidence
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
