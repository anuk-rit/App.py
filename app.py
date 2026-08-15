import streamlit as st

st.set_page_config(page_title="JEE Prep", page_icon="⚡", layout="centered")

# Initialize XP and Streaks
if "xp" not in st.session_state:
    st.session_state.xp = 0
if "streak" not in st.session_state:
    st.session_state.streak = 1
if "completed" not in st.session_state:
    st.session_state.completed = False

st.title("⚡ JEE Prep")
st.caption("Daily Practice & Gamified XP Tracker")

# Sidebar Stats
st.sidebar.header("🎯 Your Progress")
st.sidebar.metric(label="Total XP Points", value=f"⭐ {st.session_state.xp}")
st.sidebar.metric(label="Daily Streak", value=f"🔥 {st.session_state.streak} Days")

st.divider()

# Daily Quiz Data
quiz_data = [
    {
        "subject": "Physics",
        "question": "What is the dimensional formula of Universal Gravitational Constant (G)?",
        "options": ["M^-1 L^3 T^-2", "M^1 L^2 T^-2", "M^-2 L^3 T^-1", "M^-1 L^2 T^-2"],
        "answer": "M^-1 L^3 T^-2"
    },
    {
        "subject": "Chemistry",
        "question": "Which quantum number determines the spatial orientation of an orbital?",
        "options": ["Principal (n)", "Azimuthal (l)", "Magnetic (ml)", "Spin (ms)"],
        "answer": "Magnetic (ml)"
    },
    {
        "subject": "Mathematics",
        "question": "If set A has 3 elements, what is the total number of relations on set A?",
        "options": ["2^3", "2^6", "2^9", "3^2"],
        "answer": "2^9"
    }
]

if not st.session_state.completed:
    st.subheader("📚 Today's Class Daily Practice")
    with st.form("jee_prep_quiz"):
        user_answers = {}
        for idx, q in enumerate(quiz_data):
            st.markdown(f"**[{q['subject']}]** {q['question']}")
            user_answers[idx] = st.radio("Select Option:", q["options"], key=f"q_{idx}")
            st.divider()

        submitted = st.form_submit_button("Submit Daily Quiz (+30 XP)")

        if submitted:
            earned_xp = 0
            correct_count = 0
            for idx, q in enumerate(quiz_data):
                if user_answers[idx] == q["answer"]:
                    earned_xp += 10
                    correct_count += 1

            st.session_state.xp += earned_xp
            st.session_state.completed = True
            st.success(f"Awesome! You got {correct_count}/{len(quiz_data)} correct and earned +{earned_xp} XP!")
            st.rerun()
else:
    st.balloons()
    st.success("🎉 You've finished today's DPP!")
    st.info("Come back tomorrow for new daily lecture questions to increase your streak.")
