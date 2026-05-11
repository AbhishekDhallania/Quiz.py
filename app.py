import streamlit as st
from questions import QUESTIONS
from quiz_logic import (
    shuffle_questions,
    check_answer,
    get_performance_message,
    load_highscore,
    save_highscore
)

st.set_page_config(
    page_title="Python Quiz",
    page_icon="🧠",
    layout="centered"
)

# initialize session state
def init_state():
    if "started" not in st.session_state:
        st.session_state.started = False
    if "questions" not in st.session_state:
        st.session_state.questions = []
    if "index" not in st.session_state:
        st.session_state.index = 0
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "finished" not in st.session_state:
        st.session_state.finished = False
    if "answered" not in st.session_state:
        st.session_state.answered = False
    if "selected" not in st.session_state:
        st.session_state.selected = None

init_state()

# START SCREEN
if not st.session_state.started:
    st.title("🧠 Python Quiz Challenge")
    st.markdown("Test your knowledge of Python basics with **20 randomized questions**.")
    st.divider()

    col1, col2 = st.columns(2)
    col1.metric("📋 Total Questions", "20")
    col2.metric("🏆 High Score", f"{load_highscore()} / 20")

    st.info("📌 Rules: Read each question carefully and pick the best answer. Questions are shuffled every game!")

    if st.button("🚀 Start Quiz", use_container_width=True):
        st.session_state.started = True
        st.session_state.questions = shuffle_questions(QUESTIONS)
        st.session_state.index = 0
        st.session_state.score = 0
        st.session_state.finished = False
        st.session_state.answered = False
        st.session_state.selected = None
        st.rerun()

# RESULT SCREEN 
elif st.session_state.finished:
    score = st.session_state.score
    total = len(st.session_state.questions)
    is_new_highscore = save_highscore(score)

    st.title("🎉 Quiz Complete!")
    st.divider()

    col1, col2, col3 = st.columns(3)
    col1.metric("✅ Your Score", f"{score} / {total}")
    col2.metric("📊 Percentage", f"{int((score/total)*100)}%")
    col3.metric("🏆 High Score", f"{load_highscore()} / {total}")

    if is_new_highscore:
        st.success("🎊 New High Score! Amazing!")

    st.markdown(f"### {get_performance_message(score, total)}")
    st.divider()

    if st.button("🔄 Play Again", use_container_width=True):
        st.session_state.started = True
        st.session_state.questions = shuffle_questions(QUESTIONS)
        st.session_state.index = 0
        st.session_state.score = 0
        st.session_state.finished = False
        st.session_state.answered = False
        st.session_state.selected = None
        st.rerun()

    if st.button("🏠 Back to Home", use_container_width=True):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()

# QUESTION SCREEN 
else:
    index = st.session_state.index
    questions = st.session_state.questions
    current_q = questions[index]

    # progress bar
    progress = (index) / len(questions)
    st.progress(progress)
    st.caption(f"Question {index + 1} of {len(questions)}  •  Score: {st.session_state.score}")
    st.divider()

    st.markdown(f"### {current_q['question']}")
    st.write("")

    # answer options
    for option in current_q["options"]:
        disabled = st.session_state.answered

        if st.session_state.answered:
            if option == current_q["answer"]:
                label = f"✅ {option}"
            elif option == st.session_state.selected:
                label = f"❌ {option}"
            else:
                label = option
        else:
            label = option

        if st.button(label, key=option, use_container_width=True, disabled=disabled):
            st.session_state.answered = True
            st.session_state.selected = option
            if check_answer(current_q, option):
                st.session_state.score += 1
            st.rerun()

    # feedback + next button
    if st.session_state.answered:
        if st.session_state.selected == current_q["answer"]:
            st.success("Correct! 🎉")
        else:
            st.error(f"Wrong! The correct answer is: **{current_q['answer']}**")

        st.write("")
        next_label = "Next Question →" if index + 1 < len(questions) else "See Results 🏁"
        if st.button(next_label, use_container_width=True, type="primary"):
            if index + 1 < len(questions):
                st.session_state.index += 1
                st.session_state.answered = False
                st.session_state.selected = None
            else:
                st.session_state.finished = True
            st.rerun()