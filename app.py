
import streamlit as st
from agent import ask_ai

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="AI Student Assistant",
    page_icon="🎓",
    layout="wide"
)

# ---------------- LAVENDER THEME ----------------

st.markdown("""
<style>

/* Main page */
.stApp {
    background: linear-gradient(135deg, #FAF8FF, #F3EDFF);
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main headings */
h1, h2, h3 {
    color: #583A91 !important;
}

/* Normal text */
p, label, .stMarkdown {
    color: #403653;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #E9DEFF, #F9EFFF);
    border-right: 1px solid #DCCBFA;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #9870E8, #7652C8);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.6rem 1.3rem;
    font-weight: 600;
}

.stButton > button:hover {
    background: #6745B3;
    color: white;
    border: none;
}

/* Input boxes */
.stTextInput input, .stTextArea textarea {
    border-radius: 12px;
    border: 1px solid #D5C2F5;
    background-color: #FFFFFF;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] > div {
    border-radius: 10px;
    border-color: #D5C2F5;
}

/* Number inputs */
.stNumberInput input {
    border-radius: 10px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #E6D9FA;
    border-radius: 14px;
    padding: 12px;
}

/* Welcome banner */
.hero {
    background: linear-gradient(110deg, #DCCBFF, #FCE5F2);
    padding: 30px;
    border-radius: 22px;
    margin-bottom: 25px;
    border: 1px solid #E6D7FA;
}

.hero h1 {
    color: #51347F !important;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #57466F;
    font-size: 16px;
}

/* Feature cards */
.feature-card {
    background: white;
    border: 1px solid #E6D9FA;
    border-radius: 16px;
    padding: 18px;
    min-height: 120px;
    box-shadow: 0 3px 12px rgba(100, 70, 150, 0.06);
}

.feature-card h3 {
    font-size: 17px;
    margin-bottom: 8px;
}

.feature-card p {
    font-size: 13px;
    color: #6C607D;
}

/* Dividers */
hr {
    border-color: #E2D4F5;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

st.sidebar.markdown("# 🎓 StudySpace")
st.sidebar.markdown("### Your AI Study Companion")
st.sidebar.markdown("---")

feature = st.sidebar.selectbox(
    "✨ Choose your study tool",
    [
        "AI Chatbot",
        "Notes Summarizer",
        "Quiz Generator",
        "Study Planner",
        "Doubt Solver"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("💜 **Learn smarter. Study better.**")
st.sidebar.caption("Powered by Gemini AI")


# ---------------- WELCOME SECTION ----------------

st.markdown("""
<div class="hero">
    <h1>Welcome to AI Student Assistant! 💜</h1>
    <p>
        Your personal learning companion is here.
        Ask questions, summarize notes, create quizzes
        and plan your studies — all in one place!
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- FEATURE CARDS ----------------

st.markdown("### ✨ Your Study Toolkit")

col1, col2, col3, col4, col5 = st.columns(5)

cards = [
    (col1, "💬", "AI Chatbot", "Ask academic questions"),
    (col2, "📝", "Summarizer", "Simplify long notes"),
    (col3, "❓", "Quiz Generator", "Test your knowledge"),
    (col4, "📅", "Study Planner", "Organize your time"),
    (col5, "💡", "Doubt Solver", "Understand concepts")
]

for column, emoji, title, description in cards:
    with column:
        st.markdown(
            f"""
            <div class="feature-card">
                <h3>{emoji} {title}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown("---")


# ---------------- AI RESPONSE FUNCTION ----------------

def generate_response(prompt):
    with st.spinner("💜 Your AI assistant is thinking..."):
        try:
            answer = ask_ai(prompt)
            if answer:
                st.markdown(answer)
            else:
                st.warning("No response was generated.")
        except Exception as error:
            st.error(f"Something went wrong: {error}")


# ---------------- FEATURE 1: CHATBOT ----------------

if feature == "AI Chatbot":

    st.header("💬 AI Academic Chatbot")
    st.write("Ask questions and learn new concepts through conversation.")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input("What would you like to learn today?")

    if user_question:
        st.session_state.messages.append(
            {"role": "user", "content": user_question}
        )

        with st.chat_message("user"):
            st.markdown(user_question)

        conversation = "\n".join(
            f'{message["role"]}: {message["content"]}'
            for message in st.session_state.messages[-10:]
        )

        with st.chat_message("assistant"):
            with st.spinner("💜 Thinking..."):
                try:
                    answer = ask_ai(
                        "You are a helpful academic assistant. "
                        "Answer clearly and simply.\n\n" + conversation
                    )

                    answer = answer or "No response was generated."
                    st.markdown(answer)

                    st.session_state.messages.append(
                        {"role": "assistant", "content": answer}
                    )

                except Exception as error:
                    st.error(f"Something went wrong: {error}")


# ---------------- FEATURE 2: NOTES SUMMARIZER ----------------

elif feature == "Notes Summarizer":

    st.header("📝 Notes Summarizer")
    st.write("Turn lengthy study notes into simple summaries.")

    notes = st.text_area(
        "Paste your study notes here:",
        height=230,
        placeholder="Paste your notes here..."
    )

    if st.button("✨ Summarize Notes"):
        if notes.strip():
            generate_response(
                "Summarize these study notes using clear headings, "
                "important points and simple explanations:\n\n" + notes
            )
        else:
            st.warning("Please enter your notes first.")


# ---------------- FEATURE 3: QUIZ GENERATOR ----------------

elif feature == "Quiz Generator":

    st.header("❓ Quiz Generator")
    st.write("Create practice questions and test your knowledge.")

    topic = st.text_input(
        "Enter your subject or topic:",
        placeholder="Example: Database Management System"
    )

    number = st.selectbox(
        "Number of questions:",
        [5, 10, 15, 20]
    )

    if st.button("✨ Generate Quiz"):
        if topic.strip():
            generate_response(
                f"Create {number} multiple-choice quiz questions "
                f"about {topic}. Give four options for each question, "
                "mark the correct answer and provide a short explanation."
            )
        else:
            st.warning("Please enter a topic.")


# ---------------- FEATURE 4: STUDY PLANNER ----------------

elif feature == "Study Planner":

    st.header("📅 Study Planner")
    st.write("Create a personalized timetable for your studies.")

    subjects = st.text_area(
        "Enter your subjects:",
        placeholder="Example: DBMS, Python, Mathematics"
    )

    hours = st.number_input(
        "Available study hours per day:",
        min_value=1,
        max_value=16,
        value=3
    )

    days = st.number_input(
        "Number of preparation days:",
        min_value=1,
        max_value=90,
        value=7
    )

    if st.button("✨ Create Study Plan"):
        if subjects.strip():
            generate_response(
                f"Create a realistic study timetable for these subjects: "
                f"{subjects}. I can study {hours} hours per day "
                f"for {days} days. Include breaks, revision and practice."
            )
        else:
            st.warning("Please enter your subjects.")


# ---------------- FEATURE 5: DOUBT SOLVER ----------------

elif feature == "Doubt Solver":

    st.header("💡 Doubt Solver")
    st.write("Understand difficult topics through simple explanations.")

    doubt = st.text_area(
        "Enter your doubt or concept:",
        height=160,
        placeholder="What topic would you like explained?"
    )

    if st.button("✨ Solve My Doubt"):
        if doubt.strip():
            generate_response(
                "Explain the following concept in very simple language, "
                "step by step. Include an easy example:\n\n" + doubt
            )
        else:
            st.warning("Please enter your doubt.")


# ---------------- FOOTER ----------------

st.markdown("---")
st.markdown(
    "<center>💜 Made with Python, Streamlit and Gemini AI</center>",
    unsafe_allow_html=True
)
