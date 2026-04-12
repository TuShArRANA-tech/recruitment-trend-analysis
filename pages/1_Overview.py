import streamlit as st
import pandas as pd
import plotly.express as px
from utils.db import get_kpis, query_db
from utils.ui import apply_custom_css, insight_box
import os

st.set_page_config(page_title="Overview | Recruitment Analysis", layout="wide")

# Apply styling
apply_custom_css()

# Sidebar branding
st.sidebar.markdown("# 🏙️ Recruitment Analytics")
st.sidebar.markdown("*Powered by Python & ML*")
st.sidebar.divider()

st.title("Recruitment Overview")
st.markdown("<p style='color: #6B7280; font-size: 1.1rem; margin-top: -10px;'>High-level metrics and geospatial distribution of the talent pool.</p>", unsafe_allow_html=True)

# Insight Banner
insight_box("The candidate pool is stabilized at over 19,000 specialists, with a notable 24.9% active job-seeking rate across the top cities.")

# Get KPIs
kpis = get_kpis()

col1, col2, col3, col4 = st.columns(4)

def kpi_card(title, value, label, is_blue=False):
    border_class = "kpi-card-blue" if is_blue else ""
    st.markdown(f"""
    <div class='kpi-card {border_class}'>
        <div class='kpi-value'>{value}</div>
        <div class='kpi-label'>{title}</div>
    </div>
    """, unsafe_allow_html=True)

with col1:
    kpi_card("Total Candidates", f"{kpis['total_candidates']:,}", "Candidates")

with col2:
    kpi_card("Avg Training Intensity", f"{kpis['avg_training_hours']}", "Hours per Candidate", is_blue=True)

with col3:
    kpi_card("Core Hiring Hub", f"{kpis['top_city']}", "Most Active City")

with col4:
    kpi_card("Recruitment Velocity", f"{kpis['enrollment_rate']}%", "Interested in Change", is_blue=True)

st.divider()

# Distribution of Cities
st.subheader("📍 Geospatial Distribution")
city_data = query_db("SELECT city, COUNT(*) as candidates FROM recruitment GROUP BY city ORDER BY candidates DESC LIMIT 15")

fig = px.bar(
    city_data, x='city', y='candidates', 
    title="Top 15 Cities by Candidate Volume",
    template="plotly_white",
    color_discrete_sequence=['#10B981']
)
fig.update_layout(
    margin=dict(t=50, b=50, l=0, r=0),
    xaxis_title="City Identifier",
    yaxis_title="Count of Enrolled Candidates"
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<p class='chart-explanation'>
    The bar chart indicates that 'city_103' is the primary source of talent in this dataset. 
    Concentrating recruitment efforts in top-performing hubs can significantly reduce sourcing costs.
</p>
""", unsafe_allow_html=True)

# Data Preview with new card style
st.markdown("<div class='info-card'>", unsafe_allow_html=True)
st.subheader("📋 Dataset Repository")
df = query_db("SELECT * FROM recruitment LIMIT 50")
st.dataframe(df, use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)

# Export option
if st.button("Export Insights as PNG"):
    if not os.path.exists("exports"):
        os.makedirs("exports")
    fig.write_image("exports/city_distribution.png")
    with open("exports/city_distribution.png", "rb") as file:
        st.download_button(
            label="Download PNG Report",
            data=file,
            file_name="recruitment_scaling_report.png",
            mime="image/png"
        )
