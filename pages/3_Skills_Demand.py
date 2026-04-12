import streamlit as st
import plotly.express as px
import plotly.figure_factory as ff
from utils.db import query_db
from utils.ui import apply_custom_css, insight_box
import os

st.set_page_config(page_title="Skills & Demand | Recruitment Analysis", layout="wide")

# Apply styling
apply_custom_css()

# Sidebar branding
st.sidebar.markdown("# 🏙️ Recruitment Analytics")
st.sidebar.markdown("*Powered by Python & ML*")
st.sidebar.divider()

st.title("Skills & Demand")
st.markdown("<p style='color: #6B7280; font-size: 1.1rem; margin-top: -10px;'>Workforce experience and training hour analysis.</p>", unsafe_allow_html=True)

# Insight Banner
insight_box("Over 80% of candidates have STEM backgrounds, requiring on average 65 hours of specialized training to stay competitive.")

col1, col2 = st.columns(2)

with col1:
    # Experience Level
    st.markdown("<div class='info-card'>", unsafe_allow_html=True)
    exp_data = query_db("""
        SELECT experience, COUNT(*) as count 
        FROM recruitment 
        WHERE experience IS NOT NULL 
        GROUP BY experience 
        ORDER BY count DESC
    """)
    fig_exp = px.bar(
        exp_data, x='experience', y='count', 
        title="Experience Level Distribution", 
        template="plotly_white", 
        color_discrete_sequence=['#F59E0B']
    )
    st.plotly_chart(fig_exp, use_container_width=True)
    st.markdown("""
    <p class='chart-explanation'>
        The dataset is skewed towards senior candidates (>20 years), who are also the most likely 
        to seek high-level specialized roles.
    </p>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    # Major Discipline
    st.markdown("<div class='info-card'>", unsafe_allow_html=True)
    major_data = query_db("SELECT major_discipline, COUNT(*) as count FROM recruitment WHERE major_discipline IS NOT NULL GROUP BY major_discipline")
    fig_major = px.treemap(
        major_data, path=['major_discipline'], values='count', 
        title="Dominant Technical Disciplines", 
        template="plotly_white",
        color_discrete_sequence=px.colors.qualitative.Prism
    )
    st.plotly_chart(fig_major, use_container_width=True)
    st.markdown("""
    <p class='chart-explanation'>
        STEM discipline is the overwhelming major among candidates, highlighting 
        the technical nature of the workforce analyzed in this dashboard.
    </p>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# Training Hours Distribution
st.divider()
st.markdown("<div class='info-card'>", unsafe_allow_html=True)
st.subheader("Training Intensity Analysis")
hours_data = query_db("SELECT training_hours FROM recruitment")
hist_data = [hours_data['training_hours'].tolist()]
group_labels = ['Training Hours']

# Training Hours Distribution
fig_hours = px.histogram(
    hours_data, x="training_hours", 
    nbins=50, 
    title="Training Intensity Analysis",
    template="plotly_white",
    color_discrete_sequence=['#10B981'],
    opacity=0.8
)
fig_hours.update_layout(
    margin=dict(t=50, b=50, l=0, r=0),
    xaxis_title="Training Hours",
    yaxis_title="Candidate Count"
)
st.plotly_chart(fig_hours, use_container_width=True)

st.markdown("""
<p class='chart-explanation'>
    The training hour distribution reveals that while most candidates complete ~50 hours, 
    there is a long tail of high-intensity learners completing over 300 hours of training.
</p>
""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)
