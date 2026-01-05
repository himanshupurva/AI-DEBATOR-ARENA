import streamlit as st
from graph import debate_graph, DebateState
import time
import base64
import random

pro_svg = """
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
    <circle cx="100" cy="100" r="80" fill="#10b981" stroke="#ffffff" stroke-width="4"/>
    <circle cx="100" cy="100" r="60" fill="#ffffff"/>
    <circle cx="100" cy="100" r="40" fill="#10b981"/>
    <path d="M 100 70 L 85 100 L 100 100 L 115 100 Z" fill="#ffffff"/>
    <text x="100" y="140" font-family="Arial, sans-serif" font-size="24" font-weight="bold" fill="#10b981" text-anchor="middle">PRO</text>
</svg>
"""

con_svg = """
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
    <circle cx="100" cy="100" r="80" fill="#ef4444" stroke="#ffffff" stroke-width="4"/>
    <circle cx="100" cy="100" r="60" fill="#ffffff"/>
    <circle cx="100" cy="100" r="40" fill="#ef4444"/>
    <path d="M 85 100 Q 100 120 115 100" stroke="#ffffff" stroke-width="4" fill="none" stroke-linecap="round"/>
    <text x="100" y="140" font-family="Arial, sans-serif" font-size="24" font-weight="bold" fill="#ef4444" text-anchor="middle">CON</text>
</svg>
"""

judge_svg = """
<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg">
    <circle cx="100" cy="100" r="80" fill="#667eea" stroke="#ffffff" stroke-width="4"/>
    <circle cx="100" cy="100" r="60" fill="#ffffff"/>
    <rect x="70" y="80" width="60" height="40" rx="5" fill="#667eea"/>
    <circle cx="100" cy="100" r="15" fill="#ffffff"/>
    <text x="100" y="150" font-family="Arial, sans-serif" font-size="28" font-weight="bold" fill="#667eea" text-anchor="middle">JUDGE</text>
</svg>
"""

def svg_to_base64(svg_string):
    svg_bytes = svg_string.encode('utf-8')
    b64 = base64.b64encode(svg_bytes).decode('utf-8')
    return f"data:image/svg+xml;base64,{b64}"

pro_img_b64 = svg_to_base64(pro_svg)
con_img_b64 = svg_to_base64(con_svg)
judge_img_b64 = svg_to_base64(judge_svg)

st.set_page_config(
    page_title="Multi-Agent Debate Arena",
    page_icon="⚔️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
        color: #1f2937;
    }
    
    .stApp {
        background: #ffffff;
    }
    
    [data-testid="stAppViewContainer"] {
        background: #ffffff;
    }
    
    [data-testid="stSidebar"] {
        background: #f9fafb;
        border-right: 1px solid #e5e7eb;
    }
    
    .stMarkdown {
        color: #1f2937;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #111827;
        font-weight: 700;
    }
    
    p {
        color: #374151;
    }
    
    .main-header {
        background: #ffffff;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
        margin-bottom: 1rem;
        border: 1px solid #e5e7eb;
    }
    
    .main-header h1 {
        font-size: 2rem;
        font-weight: 700;
        margin: 0;
        color: #111827;
    }
    
    .main-header p {
        font-size: 0.95rem;
        margin-top: 0.5rem;
        color: #6b7280;
    }
    
    .debate-card {
        background: #ffffff;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
        border: 1px solid #e5e7eb;
        border-left: 4px solid;
    }
    
    .pro-card {
        border-left-color: #10b981;
        background: #f9fafb;
    }
    
    .con-card {
        border-left-color: #ef4444;
        background: #f9fafb;
    }
    
    .agent-header {
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .agent-image {
        width: 40px;
        height: 40px;
        border-radius: 50%;
        object-fit: cover;
        border: 2px solid;
    }
    
    .pro-image {
        border-color: #10b981;
    }
    
    .con-image {
        border-color: #ef4444;
    }
    
    .pro-header {
        color: #059669;
        font-weight: 600;
    }
    
    .con-header {
        color: #dc2626;
        font-weight: 600;
    }
    
    .message-bubble {
        background: #ffffff;
        padding: 0.75rem 1rem;
        border-radius: 6px;
        margin: 0.5rem 0;
        border: 1px solid #e5e7eb;
        color: #1f2937;
        font-size: 0.95rem;
        line-height: 1.5;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .verdict-container {
        background: #ffffff;
        border-radius: 8px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 1px solid #e5e7eb;
    }
    
    .verdict-title {
        font-size: 1.5rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 1rem;
        color: #111827;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.5rem;
    }
    
    .judge-image-large {
        width: 50px;
        height: 50px;
        border-radius: 50%;
        border: 2px solid #667eea;
    }
    
    .score-card {
        background: #f9fafb;
        border-radius: 6px;
        padding: 1rem;
        text-align: center;
        border: 1px solid #e5e7eb;
    }
    
    .score-value {
        font-size: 2rem;
        font-weight: 700;
        margin: 0.25rem 0;
        color: #111827;
    }
    
    .reasoning-box {
        background: #f9fafb;
        color: #1f2937;
        padding: 1rem;
        border-radius: 6px;
        margin-top: 1rem;
        font-size: 0.95rem;
        line-height: 1.6;
        border: 1px solid #e5e7eb;
    }
    
    .sidebar-box {
        background: #ffffff;
        padding: 1rem;
        border-radius: 6px;
        margin-bottom: 1rem;
        border: 1px solid #e5e7eb;
    }
    
    .stButton>button {
        width: 100%;
        background: #667eea;
        color: white;
        font-weight: 600;
        font-size: 1rem;
        padding: 0.75rem 1rem;
        border-radius: 6px;
        border: none;
    }
    
    .stButton>button:hover {
        background: #5568d3;
    }
    
    .topic-input {
        background: white;
        border-radius: 10px;
        padding: 0.75rem;
        border: 2px solid #e2e8f0;
        transition: border-color 0.3s ease;
    }
    
    .topic-input:focus {
        border-color: #667eea;
        outline: none;
    }
    
    .footer {
        text-align: center;
        color: #64748b;
        margin-top: 3rem;
        padding: 1.5rem;
        font-size: 0.9rem;
    }
    
    .turn-indicator {
        display: inline-block;
        background: rgba(102, 126, 234, 0.1);
        color: #667eea;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-left: 0.5rem;
    }
    
    .centered-input-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        max-width: 700px;
        margin: 1rem auto;
        padding: 1rem;
    }
    
    .chatgpt-input-wrapper {
        width: 100%;
        position: relative;
        margin-bottom: 1rem;
    }
    
    .chatgpt-input {
        width: 100%;
        padding: 1.25rem 3.5rem 1.25rem 1.5rem;
        font-size: 1.1rem;
        border: 2px solid #e2e8f0;
        border-radius: 25px;
        background: white;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        transition: all 0.3s ease;
        outline: none;
    }
    
    .chatgpt-input:focus {
        border-color: #667eea;
        box-shadow: 0 6px 30px rgba(102, 126, 234, 0.15);
    }
    
    .chatgpt-input::placeholder {
        color: #94a3b8;
    }
    
    .input-button-wrapper {
        position: absolute;
        right: 8px;
        top: 50%;
        transform: translateY(-50%);
    }
    
    .send-button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 50%;
        width: 45px;
        height: 45px;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
        font-size: 1.2rem;
    }
    
    .send-button:hover {
        transform: scale(1.05);
        box-shadow: 0 6px 25px rgba(102, 126, 234, 0.4);
    }
    
    .send-button:active {
        transform: scale(0.95);
    }
    
    .example-topics {
        margin-top: 1rem;
        text-align: center;
        color: #6b7280;
        font-size: 0.875rem;
    }
    
    .example-topic-chip {
        display: inline-block;
        background: #f3f4f6;
        padding: 0.4rem 0.8rem;
        margin: 0.2rem;
        border-radius: 4px;
        cursor: pointer;
        border: 1px solid #e5e7eb;
        color: #374151;
        font-size: 0.875rem;
        transition: all 0.2s ease;
    }
    
    .example-topic-chip:hover {
        background: #667eea;
        color: white;
        border-color: #667eea;
        transform: translateY(-1px);
    }
    
    .example-topic-chip:active {
        transform: translateY(0);
    }
    
    [data-testid="stTextInput"] > div > input {
        background: #ffffff;
        border: 1px solid #d1d5db;
        color: #111827;
        font-size: 1rem;
    }
    
    [data-testid="stTextInput"] > div > input:focus {
        border-color: #667eea;
    }
    
    .turn-indicator {
        display: inline-block;
        background: #e5e7eb;
        color: #374151;
        padding: 0.2rem 0.5rem;
        border-radius: 4px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-left: 0.5rem;
    }
    
    .footer {
        text-align: center;
        color: #6b7280;
        margin-top: 1rem;
        padding: 0.5rem;
        font-size: 0.8rem;
    }
    
    section[data-testid="stSidebar"] {
        background: #f9fafb;
    }
    
    .sidebar-section-title {
        font-size: 0.95rem;
        font-weight: 600;
        color: #111827;
        margin-bottom: 0.5rem;
    }
    
    .sidebar-list {
        list-style: none;
        padding-left: 0;
        margin: 0.25rem 0 0 0;
    }
    
    .sidebar-list-item {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.4rem 0.6rem;
        border-radius: 4px;
        color: #374151;
        font-size: 0.875rem;
    }
    
    .sidebar-list-item-icon {
        font-size: 0.8rem;
    }
    
    .sidebar-list-item:hover {
        background: #f3f4f6;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header"><h1>⚔️ Multi-Agent Debate Arena</h1><p>Watch AI agents engage in intellectual combat</p></div>', unsafe_allow_html=True)

if "debate_state" not in st.session_state:
    st.session_state.debate_state = None
if "debate_history" not in st.session_state:
    st.session_state.debate_history = []
if "debate_complete" not in st.session_state:
    st.session_state.debate_complete = False
if "verdict" not in st.session_state:
    st.session_state.verdict = None
if "current_topic" not in st.session_state:
    st.session_state.current_topic = ""
if "start_debate" not in st.session_state:
    st.session_state.start_debate = False
if "example_topics" not in st.session_state:
    st.session_state.example_topics = []
if "selected_example" not in st.session_state:
    st.session_state.selected_example = ""
if "last_topic_input" not in st.session_state:
    st.session_state.last_topic_input = ""

debate_topics_pool = [
    "Artificial intelligence will replace most human jobs within 20 years",
    "Remote work is more productive than office work",
    "Social media does more harm than good to society",
    "Cryptocurrency will replace traditional banking systems",
    "Climate change is the most urgent threat facing humanity",
    "Universal basic income should be implemented worldwide",
    "College education is becoming obsolete in the digital age",
    "Genetically modified foods are safe and beneficial",
    "Nuclear energy is essential for combating climate change",
    "Space exploration is worth the massive investment",
    "Artificial intelligence should have legal rights",
    "Social media platforms should be regulated like media companies",
    "Electric vehicles will completely replace gas cars by 2035",
    "Remote learning is as effective as traditional classroom education",
    "Cryptocurrency mining should be banned due to environmental impact",
    "Gene editing in humans should be legalized",
    "Universal healthcare is a fundamental human right",
    "The 4-day work week should become the standard",
    "Artificial intelligence will solve world hunger",
    "Social media addiction should be treated as a mental health disorder",
    "Renewable energy can fully power the world",
    "Online privacy is more important than national security",
    "Artificial intelligence will make humans obsolete",
    "The gig economy exploits workers and should be regulated",
    "Virtual reality will replace physical travel",
    "Autonomous vehicles will eliminate traffic accidents",
    "The internet should be a free public utility",
    "Artificial intelligence will create more jobs than it destroys",
    "Social media platforms should ban political advertising",
    "The future of work is freelance and project-based"
]

if not st.session_state.example_topics or st.session_state.debate_complete:
    st.session_state.example_topics = random.sample(debate_topics_pool, 4)

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-box">
            <div class="sidebar-section-title">📖 How it works</div>
            <ul class="sidebar-list">
                <li class="sidebar-list-item">
                    <span class="sidebar-list-item-icon">①</span>
                    <span>Enter a thought-provoking topic in the center input bar.</span>
                </li>
                <li class="sidebar-list-item">
                    <span class="sidebar-list-item-icon">②</span>
                    <span>Launch the debate and watch PRO and CON agents argue.</span>
                </li>
                <li class="sidebar-list-item">
                    <span class="sidebar-list-item-icon">③</span>
                    <span>The JUDGE agent evaluates the discourse and declares a winner.</span>
                </li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    st.markdown("---")
    st.markdown("### 💡 Example Topics")
    
    for i, example_topic in enumerate(st.session_state.example_topics):
        if st.button(f"💡 {example_topic}", key=f"example_btn_{i}", use_container_width=True):
            st.session_state.selected_example = example_topic
            st.rerun()

show_input = not st.session_state.debate_history or st.session_state.debate_complete

if show_input:
    st.markdown('<div class="centered-input-container">', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        topic_key = "topic_input_centered"
        if st.session_state.selected_example:
            default_value = st.session_state.selected_example
            st.session_state.selected_example = ""
        else:
            default_value = st.session_state.last_topic_input
        
        topic = st.text_input(
            "",
            placeholder="Enter your debate topic here...",
            value=default_value,
            key=topic_key,
            label_visibility="collapsed"
        )
        
        if topic:
            st.session_state.last_topic_input = topic
        
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
        with col_btn2:
            start_button = st.button("🚀 Start Debate", type="primary", use_container_width=True, key="start_debate_btn")
        
        example_chips_html = ""
        for i, example_topic in enumerate(st.session_state.example_topics):
            escaped_topic = example_topic.replace("'", "&#39;").replace('"', "&quot;")
            example_chips_html += f'<span class="example-topic-chip" data-topic="{escaped_topic}" onclick="setExampleTopic(this)">{example_topic}</span>'
        
        st.markdown(f"""
        <div class="example-topics">
            <div style="margin-bottom: 0.5rem; color: #6b7280; font-size: 0.875rem;">Try these examples:</div>
            <div>
                {example_chips_html}
            </div>
        </div>
        <script>
        function setExampleTopic(element) {{
            const topic = element.getAttribute('data-topic');
            const input = document.querySelector('[data-testid="stTextInput"] input');
            if (input) {{
                input.value = topic;
                input.focus();
                const nativeInputValueSetter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, "value").set;
                nativeInputValueSetter.call(input, topic);
                const ev = new Event('input', {{ bubbles: true }});
                input.dispatchEvent(ev);
            }}
        }}
        </script>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    if start_button:
        if not topic.strip():
            st.error("⚠️ Please enter a debate topic!")
        else:
            st.session_state.current_topic = topic.strip()
            st.session_state.debate_complete = False
            st.session_state.debate_history = []
            st.session_state.verdict = None
            st.session_state.start_debate = True
            st.rerun()

if st.session_state.start_debate and st.session_state.current_topic:
    topic = st.session_state.current_topic
    
    initial_state: DebateState = {
        "topic": topic,
        "history": [],
        "turn_count": 0,
        "verdict": {}
    }
    
    st.markdown(f'<h2 style="text-align: center; color: #667eea; margin: 2rem 0;">📝 Topic: <em>{topic}</em></h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown('<div class="debate-card pro-card">', unsafe_allow_html=True)
        st.markdown(f'''
        <div class="agent-header pro-header">
            <img src="{pro_img_b64}" class="agent-image pro-image" />
            <div>
                <div>PRO</div>
                <span class="turn-indicator">Advocate</span>
            </div>
        </div>
        ''', unsafe_allow_html=True)
        pro_placeholder = st.empty()
        pro_messages = []
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="debate-card con-card">', unsafe_allow_html=True)
        st.markdown(f'''
        <div class="agent-header con-header">
            <img src="{con_img_b64}" class="agent-image con-image" />
            <div>
                <div>CON</div>
                <span class="turn-indicator">Critic</span>
            </div>
        </div>
        ''', unsafe_allow_html=True)
        con_placeholder = st.empty()
        con_messages = []
        st.markdown('</div>', unsafe_allow_html=True)
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    with st.spinner(""):
        try:
            final_state = None
            turn_counter = 0
            
            for event in debate_graph.stream(initial_state):
                for node_name, node_output in event.items():
                    if final_state is None:
                        final_state = node_output.copy()
                    else:
                        final_state.update(node_output)
                    
                    if node_name == "pro":
                        history = node_output.get("history", [])
                        if history:
                            latest_message = history[-1]
                            if latest_message.startswith("PRO:"):
                                turn_counter += 1
                                message_text = latest_message[4:].strip()
                                pro_messages.append(message_text)
                                pro_html = "".join([
                                    f'<div class="message-bubble">{msg}</div>' 
                                    for msg in pro_messages
                                ])
                                pro_placeholder.markdown(pro_html, unsafe_allow_html=True)
                                progress_bar.progress(min(turn_counter / 6, 1.0))
                                status_text.text(f"Turn {turn_counter}/6 - PRO is making their argument...")
                                time.sleep(0.3)
                    
                    elif node_name == "con":
                        history = node_output.get("history", [])
                        if history:
                            latest_message = history[-1]
                            if latest_message.startswith("CON:"):
                                turn_counter += 1
                                message_text = latest_message[4:].strip()
                                con_messages.append(message_text)
                                con_html = "".join([
                                    f'<div class="message-bubble">{msg}</div>' 
                                    for msg in con_messages
                                ])
                                con_placeholder.markdown(con_html, unsafe_allow_html=True)
                                progress_bar.progress(min(turn_counter / 6, 1.0))
                                status_text.text(f"Turn {turn_counter}/6 - CON is making their argument...")
                                time.sleep(0.3)
                    
                    elif node_name == "judge":
                        verdict = node_output.get("verdict", {})
                        st.session_state.verdict = verdict
                        st.session_state.debate_complete = True
                        progress_bar.progress(1.0)
                        status_text.text("⚖️ Judge is deliberating...")
            
            if final_state:
                st.session_state.debate_history = final_state.get("history", [])
            
            progress_bar.empty()
            status_text.empty()
            st.session_state.start_debate = False
            
        except Exception as e:
            st.error(f"❌ Error during debate: {str(e)}")
            st.exception(e)
    
    if st.session_state.debate_complete and st.session_state.verdict:
            st.markdown("---")
            
            verdict = st.session_state.verdict
            winner = verdict.get("winner", "TIE")
            score_pro = verdict.get("score_pro", 0)
            score_con = verdict.get("score_con", 0)
            reasoning = verdict.get("reasoning", "No reasoning provided.")
            
            st.markdown(f"""
            <div class="verdict-container">
                <div class="verdict-title">
                    <img src="{judge_img_b64}" class="judge-image-large" />
                    <span>Judge's Verdict</span>
                </div>
                <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.5rem; margin-bottom: 2rem;">
                    <div class="score-card">
                        <div style="font-size: 1rem; opacity: 0.9;">PRO Score</div>
                        <div class="score-value">{score_pro}</div>
                    </div>
                    <div class="score-card">
                        <div style="font-size: 1rem; opacity: 0.9;">CON Score</div>
                        <div class="score-value">{score_con}</div>
                    </div>
                    <div class="score-card">
                        <div style="font-size: 1rem; opacity: 0.9;">Winner</div>
                        <div class="score-value" style="font-size: 2rem;">{winner}</div>
                    </div>
                </div>
                <div class="reasoning-box">
                    <strong>📋 Reasoning:</strong><br><br>
                    {reasoning}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if winner == "PRO":
                st.balloons()
            elif winner == "CON":
                st.snow()
            else:
                st.success("🎉 It's a tie!")
            
            st.markdown("---")
            col1, col2, col3 = st.columns([1, 1, 1])
            with col2:
                if st.button("🔄 Start New Debate", type="primary", use_container_width=True):
                    st.session_state.debate_complete = False
                    st.session_state.debate_history = []
                    st.session_state.verdict = None
                    st.session_state.current_topic = ""
                    st.session_state.start_debate = False
                    st.rerun()

if st.session_state.debate_history and not st.session_state.debate_complete:
    st.markdown("---")
    st.markdown("### 📜 Debate History")
    for i, message in enumerate(st.session_state.debate_history, 1):
        if message.startswith("PRO:"):
            st.markdown(f'<div class="message-bubble"><strong>Turn {i} - PRO:</strong> {message[4:].strip()}</div>', unsafe_allow_html=True)
        elif message.startswith("CON:"):
            st.markdown(f'<div class="message-bubble"><strong>Turn {i} - CON:</strong> {message[4:].strip()}</div>', unsafe_allow_html=True)

st.markdown('<div class="footer">Built with ❤️ using LangGraph, LangChain, Streamlit & Groq</div>', unsafe_allow_html=True)
