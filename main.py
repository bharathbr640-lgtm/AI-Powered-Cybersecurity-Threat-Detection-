from src.data_preprocessing import load_data, preprocess_data
from src.model import train_model, predict
from src.evaluate import evaluate_model
import joblib



def main():
    data = load_data()

    # 🔥 THIS LINE CREATES y_train
    X_train, X_test, y_train, y_test = preprocess_data(data)

    # ✅ NOW you can print
    print("\n📊 Training Data Distribution:")
    print(y_train.value_counts())
    print("\n🔍 Sample Attack Row:")
    print(X_train[y_train == 1].head(1))
    
    model = train_model(X_train, y_train)

    predictions = predict(model, X_test)

    evaluate_model(y_test, predictions)
    
    joblib.dump(model, "models/model.pkl")

if __name__ == "__main__":
    main()