import tensorflow as tf
import os
print("Imported TF")
model_path = 'model/resume_rnn_model.h5'
if os.path.exists(model_path):
    print("Model found, loading...")
    model = tf.keras.models.load_model(model_path)
    print("Model loaded successfully!")
else:
    print("Model NOT found!")
