# app.py

import streamlit as st
import pandas as pd
import os
import time

from adaptive_engine import AdaptiveLearningEngine


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Adaptive Learning Assistant",
    page_icon="📚",
    layout="wide"
)


# --------------------------------------------------
# INITIALIZE MACHINE LEARNING MODEL
# --------------------------------------------------

@st.cache_resource
def load_model():

    return AdaptiveLearningEngine()


engine = load_model()


# --------------------------------------------------
# QUIZ QUESTIONS
# --------------------------------------------------

questions = {

    "Beginner": [

        {
            "question": "What is the capital of India?",
            "options": [
                "Mumbai",
                "New Delhi",
                "Chennai",
                "Hyderabad"
            ],
            "answer": "New Delhi",
            "hint": "It is the national capital of India."
        },

        {
            "question": "Which language is commonly used for AI?",
            "options": [
                "Python",
                "HTML",
                "CSS",
                "XML"
            ],
            "answer": "Python",
            "hint": "It is a popular programming language."
        },

        {
            "question": "What does CPU stand for?",
            "options": [
                "Central Processing Unit",
                "Computer Personal Unit",
                "Central Program Utility",
                "Control Processing User"
            ],
            "answer": "Central Processing Unit",
            "hint": "It is often called the brain of a computer."
        },

        {
            "question": "Which one is an input device?",
            "options": [
                "Monitor",
                "Printer",
                "Keyboard",
                "Speaker"
            ],
            "answer": "Keyboard",
            "hint": "You use it to type information."
        }
    ],

    "Intermediate": [

        {
            "question": "Which algorithm is commonly used for classification?",
            "options": [
                "Decision Tree",
                "Linear Regression",
                "K-Means only",
                "Apriori only"
            ],
            "answer": "Decision Tree",
            "hint": "It makes predictions using decision rules."
        },

        {
            "question": "What is the purpose of normalization?",
            "options": [
                "Scale numerical features",
                "Delete all records",
                "Create images",
                "Remove the target variable"
            ],
            "answer": "Scale numerical features",
            "hint": "It helps features use comparable scales."
        },

        {
            "question": "Which library is commonly used for data analysis?",
            "options": [
                "Pandas",
                "Turtle",
                "Pygame",
                "Tkinter"
            ],
            "answer": "Pandas",
            "hint": "It provides DataFrames."
        },

        {
            "question": "What does supervised learning require?",
            "options": [
                "Labeled training data",
                "Only unlabeled data",
                "No training data",
                "Only images"
            ],
            "answer": "Labeled training data",
            "hint": "The training examples include known answers."
        }
    ],

    "Advanced": [

        {
            "question": "Which algorithm is based on an ensemble of decision trees?",
            "options": [
                "Random Forest",
                "Linear Regression",
                "K-Means",
                "Naive Bayes"
            ],
            "answer": "Random Forest",
            "hint": "It combines predictions from multiple trees."
        },

        {
            "question": "What is overfitting in machine learning?",
            "options": [
                "Model performs well on training data but poorly on unseen data",
                "Model cannot learn anything",
                "Dataset contains no features",
                "Model always predicts the same value"
            ],
            "answer": "Model performs well on training data but poorly on unseen data",
            "hint": "The model memorizes training patterns."
        },

        {
            "question": "Which metric is the harmonic mean of precision and recall?",
            "options": [
                "F1 Score",
                "Accuracy",
                "Mean Squared Error",
                "R-squared"
            ],
            "answer": "F1 Score",
            "hint": "It combines precision and recall into one metric."
        },

        {
            "question": "What is concept drift?",
            "options": [
                "Changes in the relationship between input data and target outcomes",
                "Removing duplicate records",
                "Increasing model size",
                "Converting text into numbers"
            ],
            "answer": "Changes in the relationship between input data and target outcomes",
            "hint": "The underlying data patterns change over time."
        }
    ]
}


# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

defaults = {
    "student_name": "Student",
    "level": "Beginner",
    "attempts": 0,
    "correct": 0,
    "total_hints": 0,
    "question_hints": 0,
    "response_times": [],
    "awaiting_next": False,
    "feedback": "",
    "last_prediction": "Beginner",
    "question_started_at": time.time(),
    "history": []
}

for key, value in defaults.items():

    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# SAVE STUDENT INTERACTIONS
# --------------------------------------------------

def save_interaction(record):

    file_path = "student_interactions.csv"

    df = pd.DataFrame([record])

    if os.path.exists(file_path):

        df.to_csv(
            file_path,
            mode="a",
            header=False,
            index=False
        )

    else:

        df.to_csv(
            file_path,
            index=False
        )


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("AI-Based Adaptive Learning Assistant")

st.write(
    "An intelligent learning application that automatically "
    "adjusts question difficulty based on student performance."
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("Student Profile")

    name = st.text_input(
        "Enter Student Name",
        value=st.session_state.student_name
    )

    st.session_state.student_name = name.strip() or "Student"

    st.divider()

    st.subheader("Current Learning Level")

    st.info(st.session_state.level)

    st.write("AI Recommended Level:")

    st.success(st.session_state.last_prediction)

    st.divider()

    st.write("The system evaluates:")

    st.write("- Answer accuracy")
    st.write("- Number of hints")
    st.write("- Response time")

    if st.button("Restart Learning Session"):

        for key in defaults:

            if key in st.session_state:
                del st.session_state[key]

        st.rerun()


# --------------------------------------------------
# PERFORMANCE CALCULATIONS
# --------------------------------------------------

accuracy = 0

if st.session_state.attempts > 0:

    accuracy = (
        st.session_state.correct
        / st.session_state.attempts
    ) * 100


avg_time = 0

if st.session_state.response_times:

    avg_time = sum(
        st.session_state.response_times
    ) / len(st.session_state.response_times)


# --------------------------------------------------
# DASHBOARD METRICS
# --------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Questions Attempted",
    st.session_state.attempts
)

col2.metric(
    "Correct Answers",
    st.session_state.correct
)

col3.metric(
    "Accuracy",
    f"{accuracy:.1f}%"
)

col4.metric(
    "Hints Used",
    st.session_state.total_hints
)

st.divider()


# --------------------------------------------------
# QUIZ SECTION
# --------------------------------------------------

st.header("Interactive Learning Quiz")

current_level = st.session_state.level

level_questions = questions[current_level]

question_index = (
    st.session_state.attempts
    % len(level_questions)
)

current_question = level_questions[question_index]

question_id = st.session_state.attempts

st.subheader(
    f"Learning Level: {current_level}"
)

st.write(
    f"Question {st.session_state.attempts + 1}"
)

st.markdown(
    f"### {current_question['question']}"
)


# --------------------------------------------------
# SHOW QUESTION AND ANSWER
# --------------------------------------------------

if not st.session_state.awaiting_next:

    selected_answer = st.radio(
        "Select your answer:",
        current_question["options"],
        key=f"answer_{question_id}"
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Show Hint"):

            if st.session_state.question_hints == 0:

                st.session_state.question_hints = 1

                st.session_state.total_hints += 1

            st.info(
                current_question["hint"]
            )

    with col2:

        if st.button("Submit Answer", type="primary"):

            response_time = (
                time.time()
                - st.session_state.question_started_at
            )

            is_correct = (
                selected_answer == current_question["answer"]
            )

            st.session_state.attempts += 1

            if is_correct:

                st.session_state.correct += 1

                st.session_state.feedback = (
                    "Correct! Excellent work."
                )

            else:

                st.session_state.feedback = (
                    "Incorrect. Correct answer: "
                    + current_question["answer"]
                )

            st.session_state.response_times.append(
                response_time
            )

            new_accuracy = (
                st.session_state.correct
                / st.session_state.attempts
            ) * 100

            average_response_time = (
                sum(st.session_state.response_times)
                / len(st.session_state.response_times)
            )

            # MACHINE LEARNING PREDICTION

            prediction = engine.predict_learning_level(

                new_accuracy,

                st.session_state.total_hints,

                average_response_time

            )

            st.session_state.last_prediction = prediction

            # SAVE INTERACTION

            record = {

                "Student_Name": st.session_state.student_name,

                "Question": current_question["question"],

                "Selected_Answer": selected_answer,

                "Correct": is_correct,

                "Accuracy": new_accuracy,

                "Hints_Used": st.session_state.total_hints,

                "Response_Time": round(response_time, 2),

                "Current_Level": current_level,

                "Predicted_Level": prediction

            }

            save_interaction(record)

            st.session_state.history.append(record)

            st.session_state.awaiting_next = True

            st.rerun()


# --------------------------------------------------
# DISPLAY FEEDBACK AND ADAPTATION
# --------------------------------------------------

else:

    if "Correct!" in st.session_state.feedback:

        st.success(st.session_state.feedback)

    else:

        st.error(st.session_state.feedback)

    st.subheader("AI Adaptation Results")

    st.write(
        "Recommended learning level:",
        st.session_state.last_prediction
    )

    st.write(
        "Your current learning level:",
        st.session_state.level
    )

    if st.button("Next Question", type="primary"):

        # ADAPT THE INTERFACE

        st.session_state.level = (
            st.session_state.last_prediction
        )

        st.session_state.question_hints = 0

        st.session_state.awaiting_next = False

        st.session_state.question_started_at = time.time()

        st.rerun()


# --------------------------------------------------
# PERFORMANCE ANALYSIS
# --------------------------------------------------

st.divider()

st.header("Student Performance Analysis")

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Average Response Time",
        f"{avg_time:.2f} seconds"
    )

with col2:

    st.metric(
        "Current Learning Level",
        st.session_state.level
    )


# --------------------------------------------------
# LEARNING HISTORY
# --------------------------------------------------

if st.session_state.history:

    st.subheader("Recent Learning Activity")

    history_df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

    st.subheader("Accuracy Progress")

    chart_df = history_df.copy()

    chart_df["Attempt"] = range(
        1,
        len(chart_df) + 1
    )

    st.line_chart(
        chart_df.set_index("Attempt")["Accuracy"]
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "AI-Based Adaptive Human Computer Interaction Project | "
    "Python | Streamlit | Scikit-learn"
)