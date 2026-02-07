# RNN Resume Classification Project Implementation Plan

## 1. Project Overview
The goal of this project is to build an end-to-end Recurrent Neural Network (RNN) model that can classify resumes into different categories (e.g., Data Science, Web Designing, HR, etc.) based on their text content. The model will be deployed as a web application using Flask.

## 2. Dataset
- **Name**: UpdatedResumeDataSet.csv
- **Source**: Kaggle (downloaded via GitHub)
- **Structure**:
  - `Category`: The target label (e.g., Data Science, Java Developer).
  - `Resume`: The text content of the resume.

## 3. Data Preprocessing
- **Text Cleaning**: Remove URLs, special characters, punctuations, and extra whitespaces.
- **Label Encoding**: Convert categorical labels into numerical values.
- **Tokenization**: Convert text into sequences of integers.
- **Padding**: Ensure all sequences have the same length for the RNN.

## 4. Model Architecture (Simple RNN)
- **Embedding Layer**: To convert word indices into dense vectors.
- **SimpleRNN Layer**: The core RNN component for sequence modeling.
- **Dense Layer**: Output layer with Softmax activation for multi-class classification.

## 5. Training Strategy
- **Optimizer**: Adam
- **Loss Function**: Sparse Categorical Crossentropy
- **Metric**: Accuracy
- **Validation**: Split the data into training and testing sets.

## 6. Deployment (Flask App)
- **Backend**: Flask API to handle POST requests with resume text.
- **Frontend**: A modern, premium UI built with HTML/CSS and Vanilla JS.
- **Interactivity**: Users can paste resume text or upload a file (optional) to get instant predictions.

## 7. Folder Structure
- `app.py`: Flask application.
- `train.py`: Script for training the model.
- `preprocess.py`: Utility functions for text cleaning.
- `model/`: Directory to save the trained model and tokenizer.
- `templates/`: HTML files for the UI.
- `static/`: CSS and JS files for styling and interactivity.
- `UpdatedResumeDataSet.csv`: The dataset.
- `requirements.txt`: Dependencies.
