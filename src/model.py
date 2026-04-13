from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import joblib
import os

from sklearn.ensemble import RandomForestClassifier

def train_model(X_train, y_train):
    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        class_weight='balanced',   # 🔥 IMPORTANT
        random_state=42
    )
    
    model.fit(X_train, y_train)
    print("✅ Model trained successfully!")
    return model

# 🔥 ADD THIS FUNCTION (IMPORTANT)
def predict(model, X_test):
    return model.predict(X_test)

print("✅ Model trained successfully!")