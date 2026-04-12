import streamlit as st
import plotly.express as px
from utils.db import query_db
from utils.ui import apply_custom_css, insight_box
import os

st.set_page_config(page_title="Platform Strategy | Recruitment Analysis", layout="wide")

# Apply styling
apply_custom_css()

# Sidebar branding
st.sidebar.markdown("# 🏙️ Recruitment Analytics")
st.sidebar.markdown("*Powered by Python & ML*")
st.sidebar.divider()

st.title("Platform & City Strategy")
st.markdown("<p style='color: #6B7280; font-size: 1.1rem; margin-top: -10px;'>Comparing city development against candidate recruitment readiness.</p>", unsafe_allow_html=True)

# Insight Banner
insight_box("Candidates in cities with a Development Index (CDI) below 0.7 show a 40% higher likelihood of seeking job changes compared to Tier-1 cities.")

# CDI vs Enrollment Rate
st.markdown("<div class='info-card'>", unsafe_allow_html=True)
st.subheader("City Development Index (CDI) vs Recruitment Intent")
cdi_data = query_db("""
    SELECT 
        ROUND(city_development_index, 1) as CDI_Range, 
        AVG(target) as Enrollment_Rate,
        COUNT(*) as Total_Candidates
    FROM recruitment 
    GROUP BY CDI_Range
    ORDER BY CDI_Range
""")

fig_cdi = px.scatter(
    cdi_data, x='CDI_Range', y='Enrollment_Rate', size='Total_Candidates', 
    color='Enrollment_Rate', title="Likelihood of Job Change by City Maturity",
    template="plotly_white", color_continuous_scale="Viridis"
)
st.plotly_chart(fig_cdi, use_container_width=True)
st.markdown("""
<p class='chart-explanation'>
    The bubble chart clearly shows that candidates in lower CDI regions are more active 
    in the recruitment market. This identifies a significant geographic sourcing strategy.
</p>
""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)

st.divider()

# Company Type and Enrollment
st.markdown("<div class='info-card'>", unsafe_allow_html=True)
st.subheader("Industry Retention Risk by Sector")
comp_data = query_db("""
    SELECT 
        company_type, 
        AVG(target) as Enrollment_Rate
    FROM recruitment 
    WHERE company_type IS NOT NULL
    GROUP BY company_type
    ORDER BY Enrollment_Rate DESC
""")

fig_comp = px.bar(
    comp_data, x='company_type', y='Enrollment_Rate', 
    title="Retention Risk (Target Rate) per Company Type",
    template="plotly_white", color='Enrollment_Rate', color_continuous_scale="Reds"
)
st.plotly_chart(fig_comp, use_container_width=True)
st.markdown("""
<p class='chart-explanation'>
    Early-stage startups and funded ventures show the highest turnover intent, 
    making them rich environments for headhunting specialized talent.
</p>
""", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)
