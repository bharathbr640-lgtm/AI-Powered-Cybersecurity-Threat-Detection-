from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
import os

def evaluate_model(y_test, predictions):
    print("\n==============================")
    print(" AI Cyber Threat Detection")
    print("==============================\n")

    print("📊 Model Performance:")
    print("Accuracy   :", accuracy_score(y_test, predictions))
    print("Precision  :", precision_score(y_test, predictions))
    print("Recall     :", recall_score(y_test, predictions))
    print("F1 Score   :", f1_score(y_test, predictions))

    # Create folder if not exists
    os.makedirs("images", exist_ok=True)

    # Confusion Matrix
    cm = confusion_matrix(y_test, predictions)

    plt.figure(figsize=(6,5))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues")
    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")

    # Save image
    plt.savefig("images/confusion_matrix.png")
    plt.show()