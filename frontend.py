import streamlit as st
import requests

# ---- PAGE CONFIG ----
st.set_page_config(
    page_title="AI Story Generator",
    page_icon="📖",
    layout="centered"
)

# ---- CLEAN PROFESSIONAL CSS (Theme Safe) ----
st.markdown("""
    <style>
    .main-title {
        font-size: 36px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 5px;
    }
    .subtitle {
        text-align: center;
        font-size: 16px;
        margin-bottom: 30px;
        opacity: 0.7;
    }
    .story-box {
        padding: 25px;
        border-radius: 12px;
        border: 1px solid rgba(150,150,150,0.2);
        line-height: 1.8;
        font-size: 17px;
        background-color: rgba(240, 242, 246, 0.6);
    }
    .stButton>button {
        width: 100%;
        border-radius: 8px;
        height: 45px;
        font-size: 16px;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

# ---- HEADER ----
st.markdown('<div class="main-title">📖 AI Story Generator</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Create AI-powered stories instantly</div>', unsafe_allow_html=True)

# ---- INPUT SECTION ----
with st.container():
    col1, col2 = st.columns(2)

    with col1:
        topic = st.text_input("Story Topic", placeholder="Example: A dragon in a hidden kingdom")

    with col2:
        genre = st.selectbox(
            "Genre",
            ["Fantasy", "Horror", "Romance", "Sci-Fi", "Adventure"]
        )

    length = st.selectbox("Story Length", ["Short", "Medium", "Long"])

st.markdown("")

# ---- BUTTON ----
generate = st.button("✨ Generate Story")

# ---- OUTPUT SECTION ----
if generate:
    if topic.strip() == "":
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Generating your story..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/generate-story",
                    json={
                        "topic": topic,
                        "genre": genre,
                        "length": length
                    }
                )

                if response.status_code == 200:
                    data = response.json()

                    if "story" in data:
                        story = data["story"]

                        st.markdown("## 📚 Generated Story")
                        st.markdown(
                            f'<div class="story-box">{story}</div>',
                            unsafe_allow_html=True
                        )

                        st.download_button(
                            "📥 Download Story",
                            story,
                            file_name="ai_story.txt",
                            mime="text/plain"
                        )
                    else:
                        st.error(data.get("error", "Something went wrong."))

                else:
                    st.error("Backend server error.")

            except Exception as e:
                st.error(f"Connection error: {e}")

# ---- FOOTER ----
st.markdown("---")
st.caption("Built with FastAPI + Groq + Streamlit")