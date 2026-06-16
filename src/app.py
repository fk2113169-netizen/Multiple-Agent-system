import streamlit as st
import os
import io
import sys
from dotenv import load_dotenv

# Ensure the src directory is in the python path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

# Import custom agents
from agents.researcher import ResearcherAgent
from agents.curriculum_builder import CurriculumBuilderAgent
from agents.reviewer import ReviewerAgent
from agents.assessor import AssessorAgent

# Load environment variables
def load_env_variables():
    env_path = os.path.join(os.path.dirname(current_dir), '.env')
    if os.path.exists(env_path):
        with open(env_path, 'r', encoding='utf-8') as f:
            content = f.read()
        modified_content = content.replace("GEMINI API KEY=", "GEMINI_API_KEY=")
        load_dotenv(stream=io.StringIO(modified_content))
    else:
        load_dotenv()

load_env_variables()

# Page configuration with premium feel
st.set_page_config(
    page_title="Coding Bootcamp Builder",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling for modern premium feel
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }
    
    .main-title {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #FF8008 0%, #FFC837 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        font-size: 1.2rem;
        color: #88888b;
        margin-bottom: 2rem;
    }
    
    .agent-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: transform 0.2s, border-color 0.2s;
    }
    
    .agent-card:hover {
        transform: translateY(-2px);
        border-color: rgba(255, 128, 8, 0.5);
    }
    
    .agent-title {
        font-size: 1.25rem;
        font-weight: 600;
        color: #FF8008;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .agent-desc {
        font-size: 0.95rem;
        color: #ccc;
    }
    
    .status-badge {
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
        margin-top: 0.5rem;
    }
    
    .status-pending { background-color: rgba(255, 255, 255, 0.1); color: #fff; }
    .status-running { background-color: rgba(255, 200, 55, 0.2); color: #FFC837; border: 1px solid #FFC837; }
    .status-done { background-color: rgba(0, 200, 100, 0.2); color: #00C864; border: 1px solid #00C864; }
    </style>
""", unsafe_allow_html=True)

# Sidebar settings
st.sidebar.markdown("<h2 style='color: #FF8008; font-weight: 700;'>🎓 Builder Panel</h2>", unsafe_allow_html=True)
st.sidebar.write("Configure your bootcamp specification:")

topic = st.sidebar.text_input("Bootcamp Topic", value="Full-Stack Web Development with Python & React")
duration = st.sidebar.slider("Duration (Weeks)", min_value=1, max_value=24, value=8)
difficulty = st.sidebar.selectbox("Difficulty Level", ["Beginner", "Intermediate", "Advanced"])
focus_area = st.sidebar.text_input("Special Focus (Optional)", placeholder="e.g. Clean Code, APIs, Cloud Deploy")

# Check API key status
gemini_key = os.environ.get("GEMINI_API_KEY")
if not gemini_key:
    st.sidebar.error("⚠️ GEMINI_API_KEY is not loaded. Please verify your `.env` file configuration.")
else:
    st.sidebar.success("🔑 Gemini Key Loaded Successfully.")

# Header
st.markdown("<h1 class='main-title'>Coding Bootcamp Builder</h1>", unsafe_allow_html=True)
st.markdown("<p class='subtitle'>A multi-agent AI system designed to build comprehensive, production-ready curriculum syllabi powered by Google Gemini.</p>", unsafe_allow_html=True)

# Layout: 4 columns for the active agents overview
st.markdown("### Active Agents Network")
cols = st.columns(4)

agents_status = {
    "researcher": st.session_state.get("researcher_status", "Pending"),
    "builder": st.session_state.get("builder_status", "Pending"),
    "reviewer": st.session_state.get("reviewer_status", "Pending"),
    "assessor": st.session_state.get("assessor_status", "Pending")
}

def get_badge_html(status):
    if status == "Pending":
        return "<span class='status-badge status-pending'>Pending</span>"
    elif status == "Running...":
        return "<span class='status-badge status-running'>Running...</span>"
    else:
        return "<span class='status-badge status-done'>Done</span>"

with cols[0]:
    st.markdown(f"""
    <div class='agent-card'>
        <div class='agent-title'>🔍 Researcher Agent</div>
        <div class='agent-desc'>Scans standard curriculum outlines, tech stacks, and industry demands.</div>
        {get_badge_html(agents_status["researcher"])}
    </div>
    """, unsafe_allow_html=True)

with cols[1]:
    st.markdown(f"""
    <div class='agent-card'>
        <div class='agent-title'>🛠️ Builder Agent</div>
        <div class='agent-desc'>Constructs detailed weekly module outlines and reading guidelines.</div>
        {get_badge_html(agents_status["builder"])}
    </div>
    """, unsafe_allow_html=True)

with cols[2]:
    st.markdown(f"""
    <div class='agent-card'>
        <div class='agent-title'>📋 Reviewer Agent</div>
        <div class='agent-desc'>Performs pedagogical reviews and optimizes content structure.</div>
        {get_badge_html(agents_status["reviewer"])}
    </div>
    """, unsafe_allow_html=True)

with cols[3]:
    st.markdown(f"""
    <div class='agent-card'>
        <div class='agent-title'>📝 Assessor Agent</div>
        <div class='agent-desc'>Generates quizzes, hands-on labs, and final capstone specifications.</div>
        {get_badge_html(agents_status["assessor"])}
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Execution flow
if st.button("🚀 Generate Entire Bootcamp Curriculum", type="primary", disabled=not gemini_key):
    # Setup session variables
    st.session_state["researcher_status"] = "Running..."
    st.rerun()

# If pipeline has started
if st.session_state.get("researcher_status") == "Running...":
    # 1. Researcher Agent
    with st.spinner("Agent 1/4: Researching curriculum standards, job market demand, and prerequisite skills..."):
        researcher = ResearcherAgent()
        prompt = f"Research syllabus requirements and target stack for: Topic: {topic}, Difficulty: {difficulty}, Duration: {duration} weeks. Focus: {focus_area or 'General'}"
        research_result = researcher.execute(prompt)
        st.session_state["research_result"] = research_result
        st.session_state["researcher_status"] = "Completed"
        st.session_state["builder_status"] = "Running..."
    st.rerun()

elif st.session_state.get("builder_status") == "Running...":
    # 2. Builder Agent
    with st.spinner("Agent 2/4: Building structured week-by-week curriculum syllabus..."):
        builder = CurriculumBuilderAgent()
        research_result = st.session_state.get("research_result", "")
        prompt = f"Using the research data provided, build a weekly curriculum of {duration} weeks for topic '{topic}'. Provide clear weekly goals, lecture topics, and reading material references."
        build_result = builder.execute(prompt, context=research_result)
        st.session_state["build_result"] = build_result
        st.session_state["builder_status"] = "Completed"
        st.session_state["reviewer_status"] = "Running..."
    st.rerun()

elif st.session_state.get("reviewer_status") == "Running...":
    # 3. Reviewer Agent
    with st.spinner("Agent 3/4: Reviewing tech stack alignment and optimizing pedagogical clarity..."):
        reviewer = ReviewerAgent()
        build_result = st.session_state.get("build_result", "")
        prompt = "Review the provided weekly curriculum. Suggest improvements for practical application, clarity, logical progression, and technical accuracy. Integrate these improvements directly and output the polished curriculum."
        review_result = reviewer.execute(prompt, context=build_result)
        st.session_state["review_result"] = review_result
        st.session_state["reviewer_status"] = "Completed"
        st.session_state["assessor_status"] = "Running..."
    st.rerun()

elif st.session_state.get("assessor_status") == "Running...":
    # 4. Assessor Agent
    with st.spinner("Agent 4/4: Generating quizzes, homework challenges, and capstone specifications..."):
        assessor = AssessorAgent()
        review_result = st.session_state.get("review_result", "")
        prompt = "Based on the polished curriculum syllabus, design quizzes (e.g. 3-5 questions per module), coding challenges/assignments, and a final graduation capstone project specification."
        assess_result = assessor.execute(prompt, context=review_result)
        st.session_state["assess_result"] = assess_result
        st.session_state["assessor_status"] = "Completed"
    st.rerun()

# Display results if completed
if st.session_state.get("assessor_status") == "Completed":
    st.success("🎉 Curriculum generated successfully!")
    
    # Organize outputs into tabs
    tab1, tab2, tab3, tab4 = st.tabs(["🔍 Research Report", "🛠️ Draft Syllabus", "📋 Polished Syllabus", "📝 Assessments & Projects"])
    
    with tab1:
        st.markdown("### Market and Technology Research")
        st.markdown(st.session_state.get("research_result"))
        
    with tab2:
        st.markdown("### Initial Draft Syllabus")
        st.markdown(st.session_state.get("build_result"))
        
    with tab3:
        st.markdown("### Polished & Reviewed Syllabus")
        st.markdown(st.session_state.get("review_result"))
        
    with tab4:
        st.markdown("### Assessments, Coding Labs & Projects")
        st.markdown(st.session_state.get("assess_result"))

    # Compilation for download
    full_curriculum = f"""# Coding Bootcamp Curriculum: {topic}
## Duration: {duration} Weeks | Level: {difficulty}

---
# Part 1: Market & Technology Research Report
{st.session_state.get("research_result")}

---
# Part 2: Week-by-Week Syllabus Outline
{st.session_state.get("review_result")}

---
# Part 3: Quizzes, Homework & Capstone Project
{st.session_state.get("assess_result")}
"""

    st.download_button(
        label="📥 Download Full Curriculum (Markdown)",
        data=full_curriculum,
        file_name=f"bootcamp_curriculum_{topic.lower().replace(' ', '_')}.md",
        mime="text/markdown",
        type="primary"
    )

# Reset pipeline button
if st.session_state.get("assessor_status") == "Completed":
    if st.button("🔄 Start New Build"):
        for key in ["researcher_status", "builder_status", "reviewer_status", "assessor_status", "research_result", "build_result", "review_result", "assess_result"]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()
