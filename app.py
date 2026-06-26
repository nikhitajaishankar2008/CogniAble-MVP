import streamlit as st
from PyPDF2 import PdfReader
import google.generativeai as genai
st.set_page_config(
    page_title="AI Tutor",
    layout="wide",
    initial_sidebar_state="expanded"
)
genai.configure(api_key="Api-Key")

model = genai.GenerativeModel("gemini-2.5-flash")
st.set_page_config(
    page_title="CogniAble",
    page_icon="🧠",
    layout="wide"
)
import streamlit as st

st.sidebar.title("📚 AI Tutor")

page = st.sidebar.radio(
    "Navigate",
    ["📤 Upload PDF", "💬 Chat", "🧠 Summary"]
)
if page == "🏠 Home":
    ...

elif page == "📤 Upload PDF":
    ...

elif page == "🧠 Summary":
    ...

# ---------- Custom CSS ----------
st.markdown("""
<style>
.main {
    background-color: #f8f9fc;
}

.hero {
    background: linear-gradient(90deg,#4F46E5,#7C3AED);
    padding:40px;
    border-radius:20px;
    color:white;
    text-align:center;
}

.feature{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 2px 8px rgba(0,0,0,0.1);
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
st.sidebar.title("🧠 CogniAble")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📄 Upload PDF",
        "🤖 AI Tutor",
        "🔊 Read Aloud",
        "⚙ Accessibility",
        "👤 Profile"
    ]
)

# ---------- HOME ----------
if page == "🏠 Home":

    st.markdown("""
    <div class="hero">
        <h1>🧠 CogniAble</h1>
        <h3>AI Powered Accessible Learning Platform</h3>
        <p>Making education easier for students with learning disabilities.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    c1,c2,c3=st.columns(3)

    with c1:
        st.markdown("""
        <div class="feature">
        <h2>📄</h2>
        <h4>Upload Notes</h4>
        <p>Upload textbooks, notes and PDFs.</p>
        </div>
        """,unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="feature">
        <h2>🤖</h2>
        <h4>AI Tutor</h4>
        <p>Explain difficult concepts in simple language.</p>
        </div>
        """,unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="feature">
        <h2>🔊</h2>
        <h4>Read Aloud</h4>
        <p>Convert text into speech for easier learning.</p>
        </div>
        """,unsafe_allow_html=True)

    st.write("")
    st.button("🚀 Get Started", use_container_width=True)

# ---------- PDF ----------
elif page == "📄 Upload PDF":

    st.title("📄 Upload Study Material")

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"]
    )

    if uploaded_file:
        st.success("✅ PDF Uploaded Successfully!")

        st.info(f"File Name: {uploaded_file.name}")

        reader = PdfReader(uploaded_file)

        text = " "

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        st.session_state["pdf_text"] = text

        st.subheader("📖 Extracted Text")

        st.text_area(
            "Content",
            text,
            height=300
    )
# ---------- AI ----------
elif page == "🤖 AI Tutor":

    st.title("🤖 AI Tutor")

    question = st.text_area("Ask anything about your study material")

    if st.button("Generate Answer"):
        if question:
            response = model.generate_content(question)

        st.subheader("🤖 AI Answer")

        st.write(response.text)
    else:
        st.warning("Please enter a question.")
            
# ---------- Read Aloud ----------
elif page == "🔊 Read Aloud":

    st.title("🔊 Text to Speech")

    text = st.text_area("Enter text")

    if st.button("Read"):
        st.success("Audio will play here.")

# ---------- Accessibility ----------
elif page == "⚙ Accessibility":

    st.title("⚙ Accessibility Settings")

    st.slider("Font Size",12,40,18)

    st.selectbox(
        "Reading Theme",
        [
            "Default",
            "Dyslexia Friendly",
            "Dark Mode",
            "High Contrast"
        ]
    )

# ---------- Profile ----------
elif page == "👤 Profile":

    st.title("👤 Student Profile")

    st.text_input("Student Name")

    st.text_input("Class")

    st.button("Save")