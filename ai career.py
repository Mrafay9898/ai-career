import streamlit as st
import time

# 🟢 PHASE 5: UI/UX Design & CONFIGURATION
st.set_page_config(
    page_title="AI Career Copilot",
    page_icon="🚀",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    h1 {
        color: #2c3e50;
        font-family: 'Helvetica', sans-serif;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        border: none;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# 🟢 PHASE 6 & 7: AI LOGIC (SIMULATED)
def ai_career_analysis(skills, interests, education):
    """
    Simulates AI analysis to recommend careers based on rules.
    """
    skills = [s.strip().lower() for s in skills.split(',')]
    interests = interests.lower()
    
    recommendations = []
    
    # Rule-based Logic (Mini Expert System)
    if 'python' in skills or 'coding' in interests:
        if 'data' in skills or 'math' in interests:
            recommendations.append({
                "role": "Data Scientist",
                "match": "95%",
                "reason": "Strong match with Python and Analytical interests.",
                "roadmap": ["Learn Pandas/NumPy", "Master SQL", "Machine Learning Basics", "Deep Learning Projects"]
            })
        if 'web' in skills or 'design' in interests:
            recommendations.append({
                "role": "Python Backend Developer",
                "match": "88%",
                "reason": "Python skills combined with web interest.",
                "roadmap": ["Django/Flask", "REST APIs", "Database Design", "Cloud Deployment"]
            })
            
    if 'design' in skills or 'art' in interests:
        recommendations.append({
            "role": "UI/UX Designer",
            "match": "90%",
            "reason": "Creative interests align with Design roles.",
            "roadmap": ["Figma Mastery", "User Research", "Prototyping", "HTML/CSS Basics"]
        })
        
    if not recommendations:
        recommendations.append({
            "role": "Digital Product Manager",
            "match": "80%",
            "reason": "General profile suitable for management roles.",
            "roadmap": ["Agile Methodologies", "User Stories", "Data Analysis", "Communication"]
        })
        
    return recommendations

def generate_resume_tips(role):
    tips = [
        f"Highlight specific projects related to {role}.",
        "Use action verbs (e.g., Developed, Analyzed, Created).",
        "Keep the resume one page if you have < 5 years experience.",
        "Quantify your achievements (e.g., 'Improved efficiency by 20%')."
    ]
    return tips

# 🟢 PHASE 8: SYSTEM INTEGRATION (UI + LOGIC)

# UI Navigation
if 'page' not in st.session_state:
    st.session_state.page = 'Home'

def navigate_to(page):
    st.session_state.page = page

# --- PAGE: HOME ---
if st.session_state.page == 'Home':
    st.title("🚀 AI Career Copilot")
    st.markdown("### Your Personal AI Career Guide")
    st.image("https://cdn-icons-png.flaticon.com/512/1995/1995515.png", width=150) # Placeholder icon
    
    st.markdown("""
    **Transform your confusion into clarity.**
    
    This AI-powered tool helps you:
    - 🔍 **Analyze** your profile
    - 🎯 **Find** the best career matches
    - 🗺️ **Plan** your roadmap
    """)
    
    if st.button("Start My Journey"):
        navigate_to("Profile")

# --- PAGE: PROFILE FORM ---
elif st.session_state.page == 'Profile':
    st.title("📝 User Profile")
    st.markdown("Tell us about yourself so AI can help you.")
    
    with st.form("profile_form"):
        name = st.text_input("Full Name")
        education = st.selectbox("Education Level", ["High School", "Undergraduate", "Graduate", "PhD"])
        skills = st.text_area("Skills (comma separated)", placeholder="e.g. Python, Communication, Design...")
        interests = st.text_area("Interests / Hobbies", placeholder="e.g. Solving puzzles, Drawing, Gaming...")
        
        submitted = st.form_submit_button("Analyze Career Path")
        
        if submitted:
            if name and skills:
                with st.spinner('🤖 AI is analyzing your profile...'):
                    time.sleep(2) # Simulate processing time
                    st.session_state.user_data = {
                        "name": name,
                        "edu": education,
                        "skills": skills,
                        "interests": interests
                    }
                    navigate_to("Result")
                    st.rerun()
            else:
                st.error("Please fill in your Name and Skills.")

# --- PAGE: RESULT & DASHBOARD ---
elif st.session_state.page == 'Result':
    data = st.session_state.user_data
    st.title(f"🎉 Results for {data['name']}")
    
    # Run AI Logic
    recommendations = ai_career_analysis(data['skills'], data['interests'], data['edu'])
    
    st.subheader("🏆 Top Career Recommendations")
    
    for i, rec in enumerate(recommendations):
        with st.expander(f"{i+1}. {rec['role']} (Match: {rec['match']})", expanded=(i==0)):
            st.write(f"**Why:** {rec['reason']}")
            st.markdown("### 🛣️ Skill Roadmap")
            
            # Simple Timeline Visualization
            cols = st.columns(len(rec['roadmap']))
            for idx, step in enumerate(rec['roadmap']):
                with cols[idx]:
                    st.info(f"{idx+1}. {step}")
            
            st.markdown("### 📄 Resume Tips")
            tips = generate_resume_tips(rec['role'])
            for tip in tips:
                st.write(f"- {tip}")
    
    st.divider()
    if st.button("Start Over"):
        navigate_to("Home")
