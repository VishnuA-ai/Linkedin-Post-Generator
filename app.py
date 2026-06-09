import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except:
        st.error("Groq API Key not configured")
        st.stop()

client = Groq(api_key=api_key)

st.set_page_config(
    page_title="LinkedIn Post Generator",
    page_icon="📝",
    layout="wide"
)

st.markdown("""
<style>

.stApp{
background:#0e1117;
}

.main-title{
text-align:center;
font-size:48px;
font-weight:bold;
color:white;
margin-top:20px;
}

.sub-title{
text-align:center;
color:#9ca3af;
margin-bottom:30px;
}

.stButton > button{
width:100%;
height:50px;
font-size:18px;
font-weight:bold;
border-radius:12px;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
'<p class="main-title">📝 LinkedIn Post Generator</p>',
unsafe_allow_html=True
)

st.markdown(
'<p class="sub-title">Create Professional LinkedIn Posts with AI</p>',
unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    topic = st.text_input(
        "Post Topic",
        placeholder="AI in Healthcare"
    )

    tone = st.selectbox(
        "Tone",
        [
            "Professional",
            "Technical",
            "Storytelling",
            "Personal Branding",
            "Motivational"
        ]
    )

with col2:
    audience = st.selectbox(
        "Target Audience",
        [
            "Recruiters",
            "Developers",
            "Students",
            "Founders",
            "General Audience"
        ]
    )

    length = st.selectbox(
        "Post Length",
        [
            "Short",
            "Medium",
            "Long"
        ]
    )

if st.button("🚀 Generate LinkedIn Post"):

    if not topic:
        st.warning("Please enter a topic.")
        st.stop()

    prompt = f"""
Create a LinkedIn post.

Topic: {topic}
Tone: {tone}
Audience: {audience}
Length: {length}

Generate:

1. Attention-grabbing hook
2. LinkedIn post
3. Call to action
4. Relevant hashtags

Make it natural, engaging and human.
"""

    with st.spinner("Generating Post..."):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ],
            temperature=0.7
        )

        post = response.choices[0].message.content

    st.success("Post Generated Successfully")

    st.markdown(post)

    st.download_button(
        "📥 Download Post",
        data=post,
        file_name="linkedin_post.txt",
        mime="text/plain"
    )