import streamlit as st
import plotly.express as px
from utils.db import query_db
from utils.ui import apply_custom_css, insight_box
import os

st.set_page_config(page_title="Hiring Patterns | Recruitment Analysis", layout="wide")

# Apply styling
apply_custom_css()

# Sidebar branding
st.sidebar.markdown("# 🏙️ Recruitment Analytics")
st.sidebar.markdown("*Powered by Python & ML*")
st.sidebar.divider()

st.title("Hiring Patterns")
st.markdown("<p style='color: #6B7280; font-size: 1.1rem; margin-top: -10px;'>Analysis of company demographics and education levels.</p>", unsafe_allow_html=True)

# Insight Banner
insight_box("Private Limited companies (Pvt Ltd) are the dominant employer type, hosting over 65% of the total candidate pool.")

col1, col2 = st.columns(2)

with col1:
    # Company Size Distribution
    st.markdown("<div class='info-card' style='height: 100%'>", unsafe_allow_html=True)
    size_data = query_db("SELECT company_size, COUNT(*) as count FROM recruitment WHERE company_size IS NOT NULL GROUP BY company_size")
    fig_size = px.pie(
        size_data, values='count', names='company_size', 
        title="Candidates by Company Size", 
        template="plotly_white", 
        color_discrete_sequence=px.colors.sequential.Greens_r
    )
    st.plotly_chart(fig_size, use_container_width=True)
    st.markdown("""
    <p class='chart-explanation'>
        The data suggests that mid-size (50-99) and large (10000+) companies are the primary 
        workplaces for these candidates, indicating a stable professional history.
    </p>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    # Company Type Distribution
    st.markdown("<div class='info-card' style='height: 100%'>", unsafe_allow_html=True)
    type_data = query_db("SELECT company_type, COUNT(*) as count FROM recruitment WHERE company_type IS NOT NULL GROUP BY company_type")
    fig_type = px.bar(
        type_data, x='company_type', y='count', 
        title="Candidates by Company Type", 
        template="plotly_white", 
        color_discrete_sequence=['#3B82F6']
    )
    st.plotly_chart(fig_type, use_container_width=True)
    st.markdown("""
    <p class='chart-explanation'>
        The overwhelming presence of Pvt Ltd candidates suggests a corporate-heavy 
        demographic which typically aligns with roles requiring structured experience.
    </p>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

st.divider()

# Education Level
st.markdown("<div class='info-card'>", unsafe_allow_html=True)
st.subheader("Educational Demographics")
edu_data = query_db("""
    SELECT education_level, COUNT(*) as count 
    FROM recruitment 
    WHERE education_level IS NOT NULL 
    GROUP BY education_level 
    ORDER BY count DESC
""")

fig_edu = px.bar(
    edu_data, y='education_level', x='count', orientation='h', 
    title="Education Level Distribution", 
    template="plotly_white", 
    color='count', 
    color_continuous_scale='Greens'
)
st.plotly_chart(fig_edu, use_container_width=True)
st.markdown("""
<p class='chart-explanation'>
    Graduates make up the largest portion of the workforce, followed by Masters candidates. 
    This shows a highly educated talent pool with high technical potential.
</p>
""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)
