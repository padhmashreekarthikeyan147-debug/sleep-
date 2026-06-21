import streamlit as st
import joblib
import pandas as pd
from database import (
    create_table,
    insert_prediction,
    get_history
)
import plotly.express as px
from database import (
    create_table,
    insert_prediction,
    get_history,
    clear_history
)
# -----------------------------
# Load Trained Model
# -----------------------------
model = joblib.load("sleep_model.pkl")
create_table()

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Sleep Quality Predictor",
    page_icon="😴",
    layout="centered"
)

# -----------------------------
# Dark Mode UI
# -----------------------------
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: white;
}

div[data-testid="stMetric"] {
    background-color: #1E1E1E;
    padding: 15px;
    border-radius: 10px;
}

.stButton > button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
    font-size: 18px;
    font-weight: bold;
}

h1, h2, h3 {
    color: #B388FF;
}

div[data-testid="stProgressBar"] > div > div > div > div {
    background-color: #B388FF;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Title
# -----------------------------
st.title("😴 Sleep Quality Predictor")
st.write("A smart way to monitor and improve your sleep.")

st.markdown("---")


# -----------------------------
# User Inputs
# -----------------------------
sleep_duration = st.number_input(
    "🛌 Sleep Duration (hours)",
    min_value=0.0,
    max_value=24.0,
    value=7.0,
    step=0.5
)

exercise = st.number_input(
    "🏃 Exercise Duration (minutes)",
    min_value=0,
    max_value=300,
    value=30
)

screen_time_hours = st.number_input(
    "📱 Screen Time Before Bed (hours)",
    min_value=0.0,
    max_value=12.0,
    value=1.0,
    step=0.5
)

stress = st.slider(
    "😟 Stress Level (0-10)",
    min_value=0,
    max_value=10,
    value=5
)

caffeine = st.selectbox(
    "☕ Caffeine Intake",
    ["None", "Low", "Moderate", "High"]
)

interruptions = st.radio(
    "🌙 Did you wake up during the night?",
    ["No", "Yes"]
)

# -----------------------------
# Encoding
# -----------------------------
caffeine_map = {
    "None": 0,
    "Low": 1,
    "Moderate": 2,
    "High": 3
}

interruptions_map = {
    "No": 0,
    "Yes": 1
}

st.markdown("---")

# -----------------------------
# Prediction
# -----------------------------
if st.button("🔍 Predict Sleep Quality"):
    

    # Convert screen time to minutes
    screen_time = screen_time_hours * 60

    # Prepare input
    input_data = pd.DataFrame([[
        sleep_duration,
        exercise,
        screen_time,
        stress,
        caffeine_map[caffeine],
        interruptions_map[interruptions]
    ]], columns=[
        "sleep_duration",
        "exercise",
        "screen_time",
        "stress",
        "caffeine",
        "interruptions"
    ])

    # Predict
    prediction = model.predict(input_data)[0]

    # -----------------------------
    # Display Prediction
    # -----------------------------
    st.subheader("🩺 Prediction Result")

    if prediction == "Good":
        st.success("✅ Sleep Quality: GOOD")
        st.balloons()

    elif prediction == "Average":
        st.warning("⚠️ Sleep Quality: AVERAGE")

    else:
        st.error("❌ Sleep Quality: POOR")

    # -----------------------------
    # Sleep Score (0–100)
    # -----------------------------
    score = 100

    if sleep_duration < 6:
        score -= 20

    if exercise < 20:
        score -= 10

    if screen_time_hours > 2:
        score -= 15

    if stress > 7:
        score -= 20

    if caffeine == "High":
        score -= 15

    if interruptions == "Yes":
        score -= 10

    score = max(0, min(score, 100))

    st.subheader("😴 Sleep Score")

    st.progress(score / 100)

    st.metric(
        label="Sleep Score",
        value=f"{score}/100"
    )
    insert_prediction(
    score,
    prediction,
    sleep_duration,
    stress,
    exercise,
    screen_time_hours,
    caffeine,
    interruptions
)

    # -----------------------------
    # Personalized Tips
    # -----------------------------
    st.subheader("💡 Personalized Tips")

    tips_given = False

    if screen_time_hours > 2:
        st.warning(
            "📱 Reduce screen time by at least 30 minutes before bed."
        )
        tips_given = True

    if caffeine == "High":
        st.warning(
            "☕ Avoid caffeine after 6 PM."
        )
        tips_given = True

    if stress > 7:
        st.warning(
            "🧘 Practice meditation or deep breathing exercises."
        )
        tips_given = True

    if exercise < 20:
        st.warning(
            "🏃 Try to exercise for at least 20–30 minutes daily."
        )
        tips_given = True

    if sleep_duration < 7:
        st.warning(
            "🛌 Aim for 7–8 hours of sleep every night."
        )
        tips_given = True

    if interruptions == "Yes":
        st.warning(
            "🌙 Maintain a quiet and comfortable sleeping environment."
        )
        tips_given = True

    if not tips_given:
        st.success(
            "🎉 Excellent sleep habits! Keep up the good work."
        )

    # -----------------------------
    # Input Summary
    # -----------------------------
    st.subheader("📋 Your Input Summary")

    st.write(f"🛌 Sleep Duration: {sleep_duration} hours")
    st.write(f"🏃 Exercise Duration: {exercise} minutes")
    st.write(f"📱 Screen Time: {screen_time_hours} hours")
    st.write(f"😟 Stress Level: {stress}/10")
    st.write(f"☕ Caffeine Intake: {caffeine}")
    st.write(f"🌙 Sleep Interruptions: {interruptions}")

 

    
st.markdown("---")
st.subheader("📜 Prediction History")

history_df = get_history()

if not history_df.empty:

    st.dataframe(
        history_df,
        use_container_width=True
    )

    st.subheader("📈 Sleep Score Trend")

    fig1 = px.line(
        history_df,
        x="timestamp",
        y="sleep_score",
        markers=True,
        title="Sleep Score Trend"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    st.subheader("😟 Stress Trend")

    fig2 = px.line(
        history_df,
        x="timestamp",
        y="stress",
        markers=True,
        title="Stress Trend"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.subheader("🛌 Sleep Duration Trend")

    fig3 = px.line(
        history_df,
        x="timestamp",
        y="sleep_duration",
        markers=True,
        title="Sleep Duration Trend"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    st.subheader("🥧 Sleep Quality Distribution")

    quality_counts = (
        history_df["quality"]
        .value_counts()
        .reset_index()
    )

    quality_counts.columns = [
        "Quality",
        "Count"
    ]

    fig4 = px.pie(
        quality_counts,
        names="Quality",
        values="Count",
        title="Sleep Quality Distribution"
    )

    st.plotly_chart(
        fig4,
        use_container_width=True
    )

    if st.button("🗑️ Clear History"):
        clear_history()
        st.success("History cleared.")
        st.rerun()

else:
    st.info("No prediction history available.")
st.markdown("---")
st.caption(
    "🌙 Track your sleep daily to build healthier sleep habits."
)




echo "# sleep-" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/padhmashreekarthikeyan147-debug/sleep-.git
git push -u origin main