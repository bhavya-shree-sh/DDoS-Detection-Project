import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Intelligent Network Packet Sniffer",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Intelligent Network Packet Sniffer")
st.subheader("DDoS Detection – Demonstration Prototype")
st.warning(
    "Demo mode: this version uses synthetic sample data and manual feature inputs. "
    "It does not capture live packets or prove real-world DDoS detection."
)

try:
    model = joblib.load("ddos_model.pkl")
    data = pd.read_csv("traffic_data.csv")
except FileNotFoundError:
    st.error("Required files are missing. Run generate_data.py and train_model.py first.")
    st.stop()

page = st.sidebar.radio(
    "Navigation", ["Overview", "Traffic Detection", "Model Information"]
)

if page == "Overview":
    st.header("Traffic Overview")
    total = len(data)
    normal = int((data["label"] == 0).sum())
    suspicious = int((data["label"] == 1).sum())

    c1, c2, c3 = st.columns(3)
    c1.metric("Total sample records", f"{total:,}")
    c2.metric("Normal records", f"{normal:,}")
    c3.metric("Suspicious records", f"{suspicious:,}")

    st.subheader("Sample traffic distribution")
    chart_data = pd.DataFrame({
        "Category": ["Normal", "Suspicious"],
        "Records": [normal, suspicious]
    }).set_index("Category")
    st.bar_chart(chart_data)

    st.subheader("Sample dataset")
    st.dataframe(data.head(20), use_container_width=True)

elif page == "Traffic Detection":
    st.header("Classify a sample traffic record")
    st.caption("Enter example feature values. These are not live packet measurements.")

    packet_count = st.number_input("Packet count", min_value=1, value=50)
    packet_rate = st.number_input("Packet rate", min_value=0.0, value=10.0)
    byte_rate = st.number_input("Byte rate", min_value=0.0, value=2000.0)
    flow_duration = st.number_input("Flow duration", min_value=0.01, value=10.0)
    protocol = st.selectbox(
        "Protocol",
        options=[6, 17, 1],
        format_func=lambda value: {6: "TCP (6)", 17: "UDP (17)", 1: "ICMP (1)"}[value]
    )

    if st.button("Analyze sample"):
        sample = pd.DataFrame([{
            "packet_count": packet_count,
            "packet_rate": packet_rate,
            "byte_rate": byte_rate,
            "flow_duration": flow_duration,
            "protocol": protocol
        }])

        prediction = int(model.predict(sample)[0])
        suspicious_score = float(model.predict_proba(sample)[0][1])

        if prediction == 1:
            st.error("Suspicious-pattern class predicted. Review this sample.")
        else:
            st.success("Normal-traffic class predicted for this sample.")

        st.metric("Model score for suspicious class", f"{suspicious_score * 100:.1f}%")
        st.caption("This score is a model output, not a verified probability of an attack.")

elif page == "Model Information":
    st.header("Model Information")
    st.write("Algorithm: Random Forest Classifier")
    st.write("Input features: packet count, packet rate, byte rate, flow duration, protocol")
    st.write("Output classes: normal (0), suspicious-pattern (1)")
    st.subheader("Feature importance")
    importance = pd.Series(
        model.feature_importances_,
        index=["Packet count", "Packet rate", "Byte rate", "Flow duration", "Protocol"]
    ).sort_values(ascending=False)
    st.bar_chart(importance)
    st.info("Evaluate with independent, representative datasets before making performance claims.")
