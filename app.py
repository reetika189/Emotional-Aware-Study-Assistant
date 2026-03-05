import streamlit as st
from models.emotion_detector import EmotionDetector
from utils.emotion_mapper import map_emotion_to_mode
from models.llm_generator import LLMGenerator

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Emotion-Aware Study Assistant",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 Emotion-Aware Study Assistant")
st.write("Adaptive explanations based on your emotional state.")

# -----------------------------
# Emotion-Based Relaxation Plan
# -----------------------------
def get_relaxation_plan(emotion):
    if emotion in ["fear", "anger", "sadness"]:
        return """
### 🧘 Relaxation Plan
1. Take 3 slow deep breaths.
2. Close your eyes for 30 seconds.
3. Drink some water.
4. Study only one small topic for 25 minutes.
5. Take a 5-minute break.

You can handle this step by step 💪
"""
    elif emotion == "joy":
        return "😊 Keep up the good work! Stay consistent and challenge yourself."
    else:
        return "Let’s focus calmly and move step by step."

# -----------------------------
# Load Models (Cached)
# -----------------------------
@st.cache_resource
def load_emotion_model():
    return EmotionDetector()

@st.cache_resource
def load_llm_model():
    return LLMGenerator()

emotion_model = load_emotion_model()
llm_model = load_llm_model()

# -----------------------------
# Session History
# -----------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------
# User Input
# -----------------------------
user_input = st.text_area("Ask your doubt:")

if st.button("Get Suggestion"):

    if user_input.strip() != "":

        # Step 1: Detect Emotion
        emotion, confidence = emotion_model.detect(user_input)

        # Step 2: Map Emotion to Mode
        mode = map_emotion_to_mode(emotion)

        # Step 3: Generate Adaptive Explanation
        response = llm_model.generate(user_input, mode)

        # Save Emotion History
        st.session_state.history.append(emotion)

        # -----------------------------
        # Display Results
        # -----------------------------
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🧠 Detected Emotion")
            st.write(emotion)
            st.progress(min(float(confidence), 1.0))

        with col2:
            st.subheader("🎯 Selected Mode")
            st.write(mode)

        # Relaxation Suggestion
        st.subheader("💡 Suggestion")
        st.success(get_relaxation_plan(emotion))

        # Adaptive Explanation
        st.subheader("📘 Adaptive Explanation")
        st.write(response)

    else:
        st.warning("Please enter your question.")

# -----------------------------
# Emotion History Display
# -----------------------------
if st.session_state.history:
    st.markdown("---")
    st.subheader("📊 Emotion History")
    st.write(st.session_state.history)