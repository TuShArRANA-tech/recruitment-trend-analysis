import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.impute import SimpleImputer
import joblib
import os

MODEL_PATH = "recruitment_model.joblib"
ENCODERS_PATH = "encoders.joblib"

def preprocess_data(df):
    """Cleans and encodes data for ML."""
    df = df.copy()
    
    # Selection of features based on dataset
    features = [
        'city_development_index', 'gender', 'relevent_experience', 
        'enrolled_university', 'education_level', 'major_discipline', 
        'experience', 'company_size', 'company_type', 'last_new_job', 
        'training_hours'
    ]
    target = 'target'
    
    X = df[features]
    y = df[target]
    
    # Handle missing values
    cat_imputer = SimpleImputer(strategy='most_frequent')
    num_imputer = SimpleImputer(strategy='median')
    
    cat_cols = X.select_dtypes(include=['object']).columns
    num_cols = X.select_dtypes(exclude=['object']).columns
    
    X.loc[:, cat_cols] = cat_imputer.fit_transform(X[cat_cols])
    X.loc[:, num_cols] = num_imputer.fit_transform(X[num_cols])
    
    # Encoders
    encoders = {}
    for col in cat_cols:
        le = LabelEncoder()
        X.loc[:, col] = le.fit_transform(X[col].astype(str))
        encoders[col] = le
        
    return X, y, encoders

def train_model(df):
    """Trains a Random Forest classifier and saves it."""
    X, y, encoders = preprocess_data(df)
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    accuracy = model.score(X_test, y_test)
    
    # Save model and encoders
    joblib.dump(model, MODEL_PATH)
    joblib.dump(encoders, ENCODERS_PATH)
    joblib.dump(X.columns.tolist(), "feature_names.joblib")
    
    return accuracy, model, X.columns.tolist()

def get_feature_importance(model, features):
    """Returns feature importance as a DataFrame."""
    importances = model.feature_importances_
    feat_importances = pd.DataFrame({
        'Feature': features,
        'Importance': importances
    }).sort_values(by='Importance', ascending=False)
    return feat_importances

def predict(input_data):
    """Predicts using the saved model."""
    if not os.path.exists(MODEL_PATH):
        return None
        
    model = joblib.load(MODEL_PATH)
    encoders = joblib.load(ENCODERS_PATH)
    feature_names = joblib.load("feature_names.joblib")
    
    df_input = pd.DataFrame([input_data])
    
    # Prepare input 
    for col, le in encoders.items():
        if col in df_input.columns:
            # Handle unknown labels if any (though for prediction from form it should match)
            try:
                df_input[col] = le.transform(df_input[col].astype(str))
            except:
                df_input[col] = 0 # Default to first label if error
                
    # Ensure column order matches training
    df_input = df_input[feature_names]
    
    prediction = model.predict(df_input)[0]
    probability = model.predict_proba(df_input)[0][1]
    
    return int(prediction), round(float(probability) * 100, 2)
