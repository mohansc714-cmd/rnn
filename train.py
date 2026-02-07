import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import pickle
import os
from preprocess import clean_resume

# Create model directory if it doesn't exist
if not os.path.exists('model'):
    os.makedirs('model')

# Load dataset
print("Loading dataset...")
df = pd.read_csv('UpdatedResumeDataSet.csv')

# Preprocessing
print("Cleaning resumes...")
df['cleaned_resume'] = df['Resume'].apply(clean_resume)

# Label Encoding
print("Encoding labels...")
le = LabelEncoder()
df['Category_encoded'] = le.fit_transform(df['Category'])

# Tokenization
print("Tokenizing text...")
max_words = 10000
tokenizer = Tokenizer(num_words=max_words, oov_token='<OOV>')
tokenizer.fit_on_texts(df['cleaned_resume'])
sequences = tokenizer.texts_to_sequences(df['cleaned_resume'])

# Padding
max_len = 200
X = pad_sequences(sequences, maxlen=max_len, padding='post', truncating='post')
y = df['Category_encoded'].values

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Build Simple RNN Model
print("Building model...")
num_classes = len(df['Category'].unique())
model = tf.keras.Sequential([
    tf.keras.layers.Embedding(max_words, 100, input_length=max_len),
    tf.keras.layers.SimpleRNN(64, dropout=0.2, recurrent_dropout=0.2),
    tf.keras.layers.Dense(32, activation='relu'),
    tf.keras.layers.Dense(num_classes, activation='softmax')
])

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# Train Model
print("Training model...")
epochs = 10
batch_size = 32
history = model.fit(X_train, y_train, epochs=epochs, batch_size=batch_size, validation_data=(X_test, y_test))

# Save model components
print("Saving model and artifacts...")
model.save('model/resume_rnn_model.h5')
with open('model/tokenizer.pkl', 'wb') as f:
    pickle.dump(tokenizer, f)
with open('model/label_encoder.pkl', 'wb') as f:
    pickle.dump(le, f)

print("Training completed and model saved!")
