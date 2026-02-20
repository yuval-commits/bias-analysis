import streamlit as st
import google.generativeai as genai

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="AI Cognitive Bias Detector",
    page_icon="🧠",
    layout="wide"
)

# ----------------------------
# STYLING (NO BG CHANGE)
# ----------------------------
st.markdown("""
<style>
button {
    border-radius: 10px !important;
    transition: all 0.3s ease-in-out !important;
}
button:hover {
    transform: scale(1.05);
    box-shadow: 0px 0px 12px rgba(200, 0, 255, 0.6);
}
.fade-in {
    animation: fadeIn 0.8s ease-in;
}
@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# LOAD GEMINI
# ----------------------------
try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    st.error("Add GEMINI_API_KEY in Streamlit Cloud → Settings → Secrets")
    st.stop()

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("models/gemini-2.5-flash")

# ----------------------------
# HEADER
# ----------------------------
st.markdown("<h1 class='fade-in'>🧠 AI-Based Cognitive Bias Detector</h1>", unsafe_allow_html=True)
st.markdown("Analyze opinion articles and detect cognitive biases with severity scoring.")

# ----------------------------
# INPUT SECTION
# ----------------------------
col1, col2 = st.columns([1, 1.6])

with col1:
    article_type = st.selectbox(
        "Article Category",
        ["Political Opinion", "Business Analysis", "Technology Commentary", "Social Issues"]
    )

    article_text = st.text_area(
        "Paste Opinion Article",
        height=250,
        placeholder="Paste the article text here..."
    )

    include_rewrite = st.checkbox("Suggest Neutral Rewrite")
    generate_btn = st.button("🔍 Analyze Bias")

# ----------------------------
# GENERATION
# ----------------------------
if generate_btn:

    if not article_text:
        st.warning("Please paste an article to analyze.")
        st.stop()

    with st.spinner("Detecting cognitive biases..."):

        prompt = f"""
You are a cognitive psychology expert.

Analyze the following article:

Category: {article_type}

Article:
{article_text}

Detect cognitive biases such as:
- Confirmation Bias
- Framing Bias
- Anchoring Bias
- Availability Bias
- Overgeneralization
- Emotional Bias

Structure EXACTLY like this:

DETECTED BIASES:
(List each bias type)

SEVERITY SCORE (0-100):

OBJECTIVITY SCORE (0-100):

BIASED SENTENCE EXAMPLES:

EXPLANATION OF BIASES:

BALANCED PERSPECTIVE SUGGESTION:

NEUTRAL REWRITE:
(Only if enabled)

CONFIDENCE SCORE (0-100):
"""

        response = model.generate_content(prompt)
        analysis = response.text

    with col2:
        st.markdown("<div class='fade-in'>", unsafe_allow_html=True)

        st.subheader("📊 Bias Analysis Report")
        st.markdown(analysis)

        severity_score = min(len(article_text) // 20, 100)
        st.subheader("⚖ Bias Severity Indicator")
        st.progress(severity_score)

        st.download_button(
            "⬇ Download Bias Report",
            analysis,
            file_name="bias_analysis_report.txt",
            mime="text/plain"
        )

        if st.button("🔄 Reanalyze"):
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)