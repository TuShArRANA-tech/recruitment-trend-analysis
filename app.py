import streamlit as st
import os
from utils.db import initialize_db
from utils.ui import apply_custom_css, insight_box

# Page configuration
st.set_page_config(
    page_title="Recruitment Trend Analysis",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply global styling
apply_custom_css()

# Initialize DB
initialize_db()

# Sidebar branding
st.sidebar.markdown("# 🏙️ Recruitment Analytics")
st.sidebar.markdown("*Powered by Python & ML*")
st.sidebar.divider()

# Main Landing Page
st.title("Recruitment Trend Analysis")
st.markdown("<p style='color: #6B7280; font-size: 1.1rem; margin-top: -10px;'>Intelligent Workforce Planning and Talent Demand Analytics</p>", unsafe_allow_html=True)

# Insight Banner for Landing
insight_box("Recruitment demand is surging in high-development cities, with STEM skills being the most sought-after asset in the current dataset.")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class='info-card'>
        <h3>📊 Strategic Overview</h3>
        <p>This platform analyzes real-world recruitment data to help organizations understand hiring patterns and candidate behavior.</p>
        <p>Use the navigation on the left to explore:</p>
        <ul>
            <li><b>Core KPIs</b> and candidate distribution</li>
            <li><b>Hiring Sector</b> and company demographics</li>
            <li><b>Skill Sets</b> and training investment analysis</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='info-card'>
        <h3>🤖 Predictive Intelligence</h3>
        <p>Leverage our Random Forest model to identify candidates at high risk of job rotation.</p>
        <p>The model analyzes over 10 features including city development index, experience level, and training hours to provide a probability of recruitment success.</p>
    </div>
    """, unsafe_allow_html=True)

st.sidebar.info("Select a dashboard page from the menu above to start exploring.")
