
import streamlit as st

from image_generator import generate_chart
from evaluator import evaluate_answer
from gemini_ai import analyze_chart

st.set_page_config(
    page_title="VISIOBENCH",
    page_icon="🔬",
    layout="wide"
)

st.title("🔬 VISIOBENCH")
st.subheader("Visual Intelligence Benchmarking System")

st.write(
    "Generate synthetic visual challenges "
    "and evaluate real AI model responses."
)

if "chart_data" not in st.session_state:
    st.session_state.chart_data = None

if "ai_result" not in st.session_state:
    st.session_state.ai_result = None

if st.button("🎲 Generate Visual Test"):

    values, answer = generate_chart()

    st.session_state.chart_data = {
        "values": values,
        "answer": answer
    }

    st.session_state.ai_result = None

if st.session_state.chart_data:

    data = st.session_state.chart_data

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Generated Visual Challenge")
        st.image("chart.png", use_container_width=True)

    with col2:
        st.subheader("Visual Question")

        question = "Which fruit has the highest sales?"

        st.write(question)

        if st.button("🤖 Test with Gemini AI"):

            with st.spinner("Gemini is analyzing the chart..."):

                try:
                    answer = analyze_chart(
                        "chart.png",
                        question
                    )

                    correct = evaluate_answer(
                        answer,
                        data["answer"]
                    )

                    st.session_state.ai_result = {
                        "answer": answer,
                        "correct": correct
                    }

                except Exception as e:
                    st.error(f"AI Error: {e}")

    if st.session_state.ai_result:

        result = st.session_state.ai_result

        st.divider()
        st.subheader("AI Evaluation Results")

        st.write("Gemini Answer:", result["answer"])
        st.write("Verified Answer:", data["answer"])

        if result["correct"]:
            st.success("Correct! Gemini understood the chart.")
        else:
            st.error("Incorrect! Gemini failed this visual test.")

        st.metric(
            "Test Accuracy",
            "100%" if result["correct"] else "0%"
        )

    st.divider()

    st.subheader("Ground Truth Dataset")
    st.json(data["values"])

st.caption("VISIOBENCH | Visual AI Evaluation Lab")
