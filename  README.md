# 🛡️ AI-Powered Cybersecurity Threat Detection System

## 🚀 Overview

This project is an end-to-end Machine Learning system designed to detect cyber threats such as DDoS and PortScan attacks based on network traffic data.

It includes:

* Data preprocessing pipeline
* Machine learning model training
* Real-time prediction interface using Streamlit

---

## 🎯 Problem Statement

Modern networks generate massive traffic, making it difficult to manually identify malicious activities.

This project aims to:

* Automatically analyze network traffic
* Classify traffic as Normal or Attack
* Provide real-time detection through a user-friendly interface

---

## 🧠 Approach

### 1. Data Processing

* Combined multiple datasets (dataset.csv, dataset1.csv)
* Cleaned column names
* Removed missing and infinite values
* Selected important traffic-based features

### 2. Feature Engineering

Key features used:

* Flow Duration
* Total Forward Packets
* Total Backward Packets
* Total Length of Forward Packets
* Flow Bytes per second
* Flow Packets per second

### 3. Model Training

* Used Random Forest Classifier
* Split data into training and testing sets
* Evaluated using:

  * Accuracy
  * Precision
  * Recall
  * F1 Score

### 4. Deployment (UI)

* Built using Streamlit
* Allows users to input network traffic details
* Provides instant prediction:

  * Normal Traffic
  * Cyber Attack

---

## 🖥️ Demo

User inputs:

* Network flow metrics

Output:

* Prediction (0 = Normal, 1 = Attack)
* Visual feedback in UI

---

## 📊 Model Performance

Accuracy  : ~99.94%
Precision : ~99.96%
Recall    : ~99.93%
F1 Score  : ~99.95%

Note: High accuracy due to dataset characteristics. Further improvements required for generalization.

---

## 📁 Project Structure

AI-Powered-Cybersecurity-Threat-Detection/

app.py                  # Streamlit UI
main.py                 # Training pipeline
requirements.txt
README.md

data/
dataset.csv
dataset1.csv

src/
data_preprocessing.py
model.py

models/
model.pkl

---

## ⚙️ Installation & Setup

1. Clone Repository
   git clone https://github.com/YOUR_USERNAME/AI-Cybersecurity-Threat-Detection.git
   cd AI-Cybersecurity-Threat-Detection

2. Install Dependencies
   pip install -r requirements.txt

3. Train Model
   python3 main.py

4. Run Application
   streamlit run app.py

---

## 🧪 Example Input

Flow Duration: 50
Total Fwd Packets: 1
Total Backward Packets: 0
Total Length of Fwd Packets: 100
Flow Bytes/s: 150000
Flow Packets/s: 35000

---

## ⚠️ Current Limitations

* Uses a limited feature set (reduced feature space)
* Model may not generalize well to unseen attack patterns
* Class imbalance may affect predictions

---

## 🚀 Future Improvements

* Use full feature set from dataset
* Implement advanced models (XGBoost, Deep Learning)
* Apply feature scaling and selection techniques
* Handle class imbalance using SMOTE
* Deploy as a web API (Flask/FastAPI)
* Integrate real-time network monitoring

---

## 💡 Key Learnings

* End-to-end ML pipeline development
* Data preprocessing for real-world datasets
* Model evaluation and debugging
* Building interactive ML applications with Streamlit

---

## 🤝 Contributing

Feel free to fork this repository and improve the model or UI.

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

Bharath B R
