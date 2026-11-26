import streamlit.components.v1 as components
import streamlit as st
import textwrap
from rag.rag_chain import rag_chain


st.set_page_config(
    page_title="Kerala AI Travel Planner",
    page_icon="🌴",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ------------------------------------------
# SESSION STATE
# ------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# ------------------------------------------
# CSS
# ------------------------------------------

st.markdown(textwrap.dedent("""
<style>
.stApp {
    background: #f7f8fa;
    color: #292929;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1200px;
    padding-top: 25px;
}

[data-testid="stSidebar"] {
    display: none;
}

.kerala-logo {
    color: #299b45;
    font-size: 25px;
    font-weight: 500;
    padding: 10px 0;
}

.hero {
    background: #ffffff;
    border-radius: 25px;
    min-height: 540px;
    padding: 25px 35px 0 35px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.07);
    border: 1px solid #eeeeee;
}

.hero-content {
    min-height: 390px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding-left: 20px;
}

.hero-title {
    font-size: 54px;
    line-height: 1.2;
    font-weight: 400;
    color: #333333;
}

.hero-title span {
    color: #35a943;
}

.hero-subtitle {
    font-size: 18px;
    color: #777777;
    margin-top: 22px;
}

.kerala-art {
    min-height: 380px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    background: #f8faf8;
    border-radius: 20px;
}

.kerala-art .palm {
    font-size: 65px;
}

.kerala-art .houseboat {
    font-size: 110px;
}

.kerala-art .water {
    font-size: 28px;
}

.hero-navigation {
    display: flex;
    justify-content: space-around;
    align-items: center;
    border-top: 1px solid #eeeeee;
    min-height: 65px;
    color: #333333;
    font-size: 15px;
    font-weight: 500;
}

.section-heading {
    color: #287b43;
    font-size: 30px;
    font-weight: 650;
    margin-top: 40px;
}

.section-description {
    color: #777777;
    margin-bottom: 20px;
}

.destination-card {
    background: white;
    border: 1px solid #e8eee8;
    border-radius: 14px;
    padding: 20px;
    min-height: 120px;
    margin-bottom: 15px;
}

.destination-card h3 {
    color: #299b45;
    font-size: 20px;
}

.destination-card p {
    color: #707970;
    font-size: 14px;
}

.chat-heading {
    color: #287b43;
    font-size: 30px;
    font-weight: 700;
    text-align: center;
    margin-top: 45px;
}

.stButton > button {
    border: 1px solid #b8d7bd;
    border-radius: 8px;
    background: white;
    color: #287b43;
    min-height: 43px;
}

.stButton > button:hover {
    background: #287b43;
    color: white;
}

[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid #e8eee8;
    border-radius: 12px;
}

[data-testid="stChatInput"] {
    border-radius: 12px;
}

.footer {
    text-align: center;
    color: #888888;
    padding: 35px;
}

[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li {
    color: #292929 !important;
}

[data-testid="stChatInput"] textarea {
    color: #292929 !important;
    background-color: #ffffff !important;
    -webkit-text-fill-color: #292929 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #777777 !important;
    -webkit-text-fill-color: #777777 !important;
    opacity: 1 !important;
}

</style>
"""), unsafe_allow_html=True)


# ------------------------------------------
# TOP LOGO AND NAVIGATION
# ------------------------------------------

logo, nav1, nav2, nav3, nav4 = st.columns(
    [1.3, 1, 1, 1, 1]
)

with logo:
    st.markdown(
        '<div class="kerala-logo">🌿 Kerala</div>',
        unsafe_allow_html=True
    )

with nav1:
    if st.button("Experience Kerala", use_container_width=True):
        st.session_state.pending_prompt = (
            "Tell me about Kerala culture and experiences."
        )
        st.rerun()

with nav2:
    if st.button("Where to go", use_container_width=True):
        st.session_state.pending_prompt = (
            "What are the best destinations in Kerala?"
        )
        st.rerun()

with nav3:
    if st.button("Where to stay", use_container_width=True):
        st.session_state.pending_prompt = (
            "Suggest accommodation options in Kerala."
        )
        st.rerun()

with nav4:
    if st.button("Things to do", use_container_width=True):
        st.session_state.pending_prompt = (
            "What are the best activities in Kerala?"
        )
        st.rerun()


# ------------------------------------------
# HERO DESIGN
# ------------------------------------------


# ==========================================
# KERALA TOURISM HERO DESIGN
# ==========================================

components.html("""
<!DOCTYPE html>
<html>
<head>
<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f5f6f8;
}

.hero {
    background: white;
    border-radius: 22px;
    min-height: 650px;
    padding: 35px;
    box-shadow: 0 8px 30px rgba(0,0,0,0.08);
    position: relative;
    overflow: hidden;
}

.logo {
    color: #299b45;
    font-size: 25px;
    font-weight: 600;
}

.content {
    display: flex;
    align-items: center;
    min-height: 460px;
}

.left {
    width: 50%;
    padding-left: 35px;
    z-index: 2;
}

.right {
    width: 50%;
    height: 420px;
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    background: #f8faf8;
    border-radius: 20px;
}

.small {
    color: #35a943;
    font-size: 20px;
    margin-bottom: 20px;
}

h1 {
    font-size: 58px;
    line-height: 1.2;
    font-weight: 400;
    color: #333;
    margin: 0;
}

h1 span {
    color: #35a943;
}

.description {
    color: #777;
    font-size: 18px;
    margin-top: 25px;
    line-height: 1.6;
}

.kathakali {
    position: absolute;
    left: 10px;
    bottom: 20px;
    font-size: 90px;
}

.palm {
    position: absolute;
    top: 15px;
    right: 35px;
    font-size: 90px;
}

.boat {
    font-size: 145px;
    margin-top: 100px;
}

.water {
    position: absolute;
    bottom: 35px;
    font-size: 35px;
}

.navigation {
    display: flex;
    justify-content: space-around;
    align-items: center;
    border-top: 1px solid #ddd;
    height: 75px;
    color: #333;
    font-size: 16px;
}

</style>
</head>

<body>

<div class="hero">

    <div class="logo">🌿 Kerala</div>

    <div class="content">

        <div class="left">

            <div class="small">Welcome to Kerala</div>

            <h1>
                God's<br>
                <span>Own Country</span>
            </h1>

            <div class="description">
                Experience the beauty of Kerala.
                Explore peaceful backwaters, misty mountains,
                beautiful beaches and unforgettable destinations.
            </div>

        </div>

        <div class="right">

            <div class="kathakali">🎭</div>

            <div class="palm">🌴</div>

            <div class="boat">🛶</div>

            <div class="water">🌊 🌊 🌊</div>

        </div>

    </div>

    <div class="navigation">
        <span>Experience Kerala</span>
        <span>Where to go</span>
        <span>Where to stay</span>
        <span>Things to do</span>
    </div>

</div>

</body>
</html>
""", height=670, scrolling=False)

# ------------------------------------------
# DESTINATIONS
# ------------------------------------------

st.markdown(
    '<div class="section-heading">Explore Kerala</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Discover beautiful destinations across God’s Own Country.'
    '</div>',
    unsafe_allow_html=True
)

destinations = [
    ("🏔️ Munnar", "Tea plantations and misty mountains."),
    ("🌳 Wayanad", "Forests, waterfalls and nature."),
    ("🚣 Alleppey", "Backwaters and houseboat experiences."),
    ("🏖️ Varkala", "Beautiful beaches and coastal views."),
    ("🏰 Kochi", "Heritage, culture and history."),
    ("🐘 Thekkady", "Wildlife and forest experiences.")
]

columns = st.columns(3)

for index, (name, description) in enumerate(destinations):
    with columns[index % 3]:
        st.markdown(
            f"""
            <div class="destination-card">
                <h3>{name}</h3>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )


# ------------------------------------------
# AI CHATBOT
# ------------------------------------------

st.markdown(
    '<div class="chat-heading">🌴 Kerala AI Travel Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;color:#777;'>"
    "Ask me anything about travelling in Kerala."
    "</p>",
    unsafe_allow_html=True
)


# Suggested questions

if len(st.session_state.messages) == 0:

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🏞️ Explore destinations", use_container_width=True):
            st.session_state.pending_prompt = (
                "What are the best tourist destinations in Kerala?"
            )
            st.rerun()

        if st.button("🗺️ Plan my trip", use_container_width=True):
            st.session_state.pending_prompt = (
                "Help me plan a trip to Kerala."
            )
            st.rerun()

    with col2:
        if st.button("📍 Find attractions", use_container_width=True):
            st.session_state.pending_prompt = (
                "What are the famous tourist attractions in Kerala?"
            )
            st.rerun()

        if st.button("🎯 Things to do", use_container_width=True):
            st.session_state.pending_prompt = (
                "What activities can I enjoy in Kerala?"
            )
            st.rerun()


# Display previous messages

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input

user_question = st.chat_input(
    "Ask me anything about travelling in Kerala..."
)

prompt = (
    st.session_state.pending_prompt or user_question
)

st.session_state.pending_prompt = None


if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        greetings = [
            "hi", "hello", "hey", "hii", "hiii"
        ]

        if prompt.lower().strip().rstrip("!.,? ") in greetings:

            response = (
                "Hello! 👋 Welcome to Kerala AI Travel Planner!\n\n"
                "I'm your personal travel assistant. 🌴"
            )

            st.markdown(response)

        else:

            with st.spinner("🌴 Exploring Kerala for you..."):

                try:
                    response = rag_chain(prompt)
                    st.markdown(response)

                except Exception as error:
                    response = f"Something went wrong: {error}"
                    st.error(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })


# Clear conversation

if st.button("🗑️ Clear conversation"):
    st.session_state.messages = []
    st.rerun()


# ------------------------------------------
# FOOTER
# ------------------------------------------

st.markdown("""
<div class="footer">
    Kerala AI Travel Planner<br>
    Powered by Ollama • LangChain • ChromaDB • RAG
</div>
""", unsafe_allow_html=True)
