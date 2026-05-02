import streamlit as st

# Page Configuration
st.set_page_config(page_title="Traffic Tracker", page_icon="🚦", layout="wide")

st.title("🚦 Traffic Analysis Dashboard")
st.markdown("---")

# Given Data
traffic = {
    "6 AM": 50, "8 AM": 200, "10 AM": 150, "12 PM": 180,
    "2 PM": 160, "4 PM": 220, "6 PM": 300, "8 PM": 250
}

# --- Analysis Calculations ---
values = list(traffic.values())
peak_hour = max(traffic, key=traffic.get)
least_hour = min(traffic, key=traffic.get)
avg_traffic = sum(values) / len(values)

# --- Layout: Key Metrics ---
col1, col2, col3 = st.columns(3)
col1.metric("Peak Traffic", f"{traffic[peak_hour]} 🚗", f"at {peak_hour}")
col2.metric("Least Busy", f"{traffic[least_hour]} 🚗", f"at {least_hour}", delta_color="inverse")
col3.metric("Avg Flow", f"{avg_traffic:.1f} 🚗")

st.markdown("---")

# --- Layout: Charts and Data ---
left_column, right_column = st.columns([2, 1])

with left_column:
    st.subheader("📉 Traffic Volume Over Time")
    st.bar_chart(traffic)

with right_column:
    st.subheader("📋 Raw Data & Status")
    def classify(count):
        if count < 100: return "🟢 Low"
        elif 100 <= count <= 200: return "🟡 Moderate"
        else: return "🔴 High"
    
    status_data = {time: [count, classify(count)] for time, count in traffic.items()}
    st.table(status_data)

# --- Suggestions ---
st.subheader("💡 Smart Signal Suggestion")
if traffic[peak_hour] > avg_traffic:
    st.info(f"**Optimization Strategy:** Increase green signal duration at **{peak_hour}** to handle the surge of {traffic[peak_hour]} vehicles.")
else:
    st.success("Traffic flow is stable across all monitored hours.")
    import streamlit as st
import segno
from io import BytesIO

# 1. Define the URL of your deployed app
# Replace this with the actual URL Streamlit gave you
app_url = "https://trafficpythonanalyst-dashboardgit-slherfdqq4u2vup8jnbm8y.streamlit.app/"

# 2. Create the QR code
# 'scale' adjusts the size; 'border' adjusts the white space around it
qr = segno.make_qr(app_url)

# 3. Save the QR code to a buffer (memory) instead of a file
# This is necessary for web deployment
buffer = BytesIO()
qr.save(buffer, kind='png', scale=5)

# 4. Display in the Streamlit Sidebar
st.sidebar.markdown("---")
st.sidebar.subheader("📱 View on Mobile")
st.sidebar.image(buffer.getvalue(), caption="Scan to open app")
