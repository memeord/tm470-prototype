import streamlit as st
from datetime import datetime
import json
import os
import pandas as pd

# ---------------------------
# Data storage
# ---------------------------
DATA_FILE = "usage_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ---------------------------
# Navigation
# ---------------------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", ["Home", "Tracking", "Dashboard", "Prompts", "Settings"])
# ---------------------------
# HOME PAGE
# ---------------------------
if page == "Home":
    st.title("TM470 Prototype")
    st.write("Welcome to your digital wellbeing prototype.")

# ---------------------------
# TRACKING PAGE
# ---------------------------
if page == "Tracking":
    st.title("Manual Tracking")

    if "tracking" not in st.session_state:
        st.session_state.tracking = False
        st.session_state.start_time = None

    if not st.session_state.tracking:
        if st.button("Start Tracking"):
            st.session_state.tracking = True
            st.session_state.start_time = datetime.now()
            st.success("Tracking started.")
    else:
        if st.button("Stop Tracking"):
            end_time = datetime.now()
            duration = (end_time - st.session_state.start_time).seconds // 60

            data = load_data()
            data.append({
                "start": str(st.session_state.start_time),
                "end": str(end_time),
                "duration_minutes": duration
            })
            save_data(data)

            st.session_state.tracking = False
            st.success(f"Session saved: {duration} minutes")
# ---------------------------
# DASHBOARD PAGE
# ---------------------------
if page == "Dashboard":
    st.title("Dashboard")

    data = load_data()
    if not data:
        st.info("No tracking data yet.")
    else:
        df = pd.DataFrame(data)
        df["start"] = pd.to_datetime(df["start"])
        df["date"] = df["start"].dt.date

        daily_totals = df.groupby("date")["duration_minutes"].sum()

        st.subheader("Daily Screen Time")
        st.bar_chart(daily_totals)

        st.subheader("Trend Over Time")
        st.line_chart(daily_totals)
# ---------------------------
# PROMPTS PAGE
# ---------------------------
if page == "Prompts":
    st.title("Wellbeing Prompts")

    data = load_data()
    if not data:
        st.info("No tracking data yet.")
    else:
        import pandas as pd

        df = pd.DataFrame(data)
        df["start"] = pd.to_datetime(df["start"])
        df["date"] = df["start"].dt.date

        daily_totals = df.groupby("date")["duration_minutes"].sum()
        today = df["date"].max()
        today_total = daily_totals[today]

        st.subheader("Today's Usage")
        st.write(f"You have used your device for **{today_total} minutes** today.")

        if today_total < 30:
            st.success("You're doing great — balanced and mindful.")
        elif today_total < 60:
            st.info("Consider a short break to reset your focus.")
        elif today_total < 120:
            st.warning("You've been active for a while — a walk or stretch might help.")
        else:
            st.error("This is a heavy usage day — be kind to yourself and rest soon.")# ---------------------------
# SETTINGS PAGE
# ---------------------------
if page == "Settings":
    st.title("Settings & Accessibility")

    st.subheader("Theme")
    theme_choice = st.radio(
        "Choose a theme:",
        ["Light", "Dark"]
    )

    st.subheader("Accessibility Options")
    large_text = st.checkbox("Enable large text")
    high_contrast = st.checkbox("Enable high contrast mode")

    st.write("---")
    st.subheader("Preview")

    preview_style = ""

    if theme_choice == "Dark":
        preview_style += "background-color: #222; color: white; padding: 20px; border-radius: 10px;"
    else:
        preview_style += "background-color: #f5f5f5; color: black; padding: 20px; border-radius: 10px;"

    if large_text:
        preview_style += " font-size: 22px;"

    if high_contrast:
        preview_style += " border: 3px solid yellow;"

    st.markdown(
        f"<div style='{preview_style}'>This is your preview area.</div>",
        unsafe_allow_html=True
    )