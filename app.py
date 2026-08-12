import streamlit as st
import pandas as pd
import joblib

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="AI Student Success Predictor",
    page_icon="🎓",
    layout="wide"
)

# ---------------- LOAD DATA & MODEL ----------------
df = pd.read_csv("data/student_data.csv")
model = joblib.load("models/student_performance_model.pkl")

# ---------------- HEADER ----------------
st.title("🎓 AI Student Success Predictor")
st.write("An intelligent Machine Learning dashboard for predicting student performance.")

st.divider()

# ---------------- DATASET OVERVIEW ----------------
st.subheader("📊 Student Performance Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("👨‍🎓 Total Students", len(df))

with col2:
    st.metric("📚 Avg Study Hours", f"{df['Study_Hours'].mean():.1f}")

with col3:
    st.metric("📅 Avg Attendance", f"{df['Attendance'].mean():.1f}%")

with col4:
    st.metric("🎯 Avg Final Marks", f"{df['Final_Marks'].mean():.1f}%")

st.divider()

# ---------------- CHARTS ----------------
st.subheader("📈 Performance Analytics")

col1, col2 = st.columns(2)

with col1:
    st.write("📚 Study Hours vs Final Marks")
    chart_data = df[["Study_Hours", "Final_Marks"]].set_index("Study_Hours")
    st.line_chart(chart_data)

with col2:
    st.write("📅 Attendance vs Final Marks")
    chart_data = df[["Attendance", "Final_Marks"]].set_index("Attendance")
    st.scatter_chart(chart_data)

st.divider()

# ---------------- PREDICTION ----------------
st.subheader("🤖 AI Student Prediction")

col1, col2 = st.columns(2)

with col1:
    study_hours = st.slider("📚 Study Hours", 1, 10, 5)
    attendance = st.slider("📅 Attendance (%)", 50, 100, 80)
    previous_marks = st.slider("📝 Previous Marks", 40, 95, 70)

with col2:
    assignment_score = st.slider("📑 Assignment Score", 40, 100, 75)
    quiz_score = st.slider("🧪 Quiz Score", 40, 100, 75)

if st.button("🚀 Predict Student Performance", use_container_width=True):

    input_data = pd.DataFrame({
        "Study_Hours": [study_hours],
        "Attendance": [attendance],
        "Previous_Marks": [previous_marks],
        "Assignment_Score": [assignment_score],
        "Quiz_Score": [quiz_score]
    })

    prediction = model.predict(input_data)[0]

    prediction = max(0, min(100, prediction))

    if prediction >= 70:
        performance = "Excellent"
        risk = "Low"
    elif prediction >= 50:
        performance = "Average"
        risk = "Medium"
    else:
        performance = "Poor"
        risk = "High"

    st.divider()
    st.subheader("🎯 AI Prediction Result")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Predicted Marks", f"{prediction:.1f}%")

    with col2:
        st.metric("Performance", performance)

    with col3:
        st.metric("Risk Level", risk)

    st.subheader("💡 AI Recommendation")

    if prediction >= 70:
        st.success(
            "Excellent! Keep maintaining your study routine and attendance."
        )
    elif prediction >= 50:
        st.warning(
            "Performance is average. Increase study hours and improve attendance."
        )
    else:
        st.error(
            "Student is at high risk. Focus on study hours, attendance and assignments."
        )

st.divider()

# ---------------- FOOTER ----------------
st.caption("Built with Python • Pandas • Scikit-learn • Streamlit")