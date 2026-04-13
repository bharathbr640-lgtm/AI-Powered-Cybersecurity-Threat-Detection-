import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("models/model.pkl")

st.title("🛡️ AI Cybersecurity Threat Detection System")

st.write("Enter network traffic details:")

# 🔹 Input fields
flow_duration = st.number_input("Flow Duration", min_value=0.0)
fwd_packets = st.number_input("Total Fwd Packets", min_value=0.0)
bwd_packets = st.number_input("Total Backward Packets", min_value=0.0)
fwd_bytes = st.number_input("Total Length of Fwd Packets", min_value=0.0)
flow_bytes = st.number_input("Flow Bytes/s", min_value=0.0)
flow_packets = st.number_input("Flow Packets/s", min_value=0.0)


# 🔹 Prediction button
if st.button("Predict"):

    # ✅ FIX 1: Use LIST (correct order) instead of dictionary
    input_data = pd.DataFrame([[
        flow_duration,
        fwd_packets,
        bwd_packets,
        fwd_bytes,
        flow_bytes,
        flow_packets
    ]], columns=[
        "Flow Duration",
        "Total Fwd Packets",
        "Total Backward Packets",
        "Total Length of Fwd Packets",
        "Flow Bytes/s",
        "Flow Packets/s"
    ])

    # ✅ DEBUG (optional but useful)
    st.write("Input given to model:")
    st.write(input_data)

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ Cyber Attack Detected!")
    else:
        st.success("✅ Normal Traffic")

    st.write("Prediction:", prediction[0])