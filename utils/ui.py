import streamlit as st

def apply_custom_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    /* Main Background */
    .stApp {
        background-color: #F0F2F5;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
        border-right: 1px solid #E5E7EB;
        min-width: 330px !important;
        width: 330px !important;
    }
    
    section[data-testid="stSidebar"] h1 {
        font-size: 1.4rem !important;
        white-space: nowrap !important;
        letter-spacing: -0.5px !important;
    }
    
    section[data-testid="stSidebar"] [data-testid="stVerticalBlock"] > div > div {
        border-left: 4px solid transparent;
        transition: all 0.3s;
    }
    
    /* Highlight active sidebar item (approximation in Streamlit) */
    [data-testid="stSidebarNav"] ul li div:hover {
        border-left: 4px solid #10B981;
        background-color: #F9FAFB;
    }

    /* Heading Styling */
    h1 {
        color: #1F2937 !important;
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        margin-bottom: 0.5rem !important;
    }
    
    h2, h3, h4 {
        color: #374151 !important;
        font-weight: 600 !important;
    }
    
    p, li, span, label {
        color: #4B5563 !important;
    }

    /* Professional Info Cards & Forms */
    .info-card, [data-testid="stForm"] {
        background-color: #FFFFFF !important;
        padding: 24px !important;
        border-radius: 12px !important;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08) !important;
        border: 1px solid #E5E7EB !important;
        margin-bottom: 24px !important;
    }

    /* KPI Card Styling */
    .kpi-card {
        background-color: #FFFFFF;
        padding: 20px;
        border-radius: 12px;
        border-left: 5px solid #10B981;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
        text-align: left;
    }
    
    .kpi-card-blue {
        border-left: 5px solid #3B82F6;
    }

    .kpi-label {
        color: #6B7280;
        font-size: 0.85rem;
        font-weight: 500;
        text-transform: uppercase;
        margin-top: 4px;
        display: block;
    }

    .kpi-value {
        color: #1F2937;
        font-size: 1.8rem;
        font-weight: 700;
        line-height: 1.2;
    }

    /* Insight Banner */
    .insight-banner {
        background-color: #ECFDF5;
        border: 1px solid #A7F3D0;
        padding: 16px;
        border-radius: 12px;
        color: #065F46;
        font-weight: 500;
        margin-bottom: 24px;
        display: flex;
        align-items: center;
        gap: 12px;
    }

    /* Explanation Text */
    .chart-explanation {
        color: #6B7280;
        font-size: 0.95rem;
        line-height: 1.5;
        margin-top: 12px;
        font-style: italic;
    }

    /* Button Styling - Targeting Streamlit buttons more aggressively */
    .stButton > button, 
    button[data-testid="baseButton-secondaryFormSubmit"], 
    button[kind="secondaryFormSubmit"],
    .stFormSubmitButton button {
        background-color: #10B981 !important;
        color: white !important;
        border: none !important;
        padding: 0.5rem 1.5rem !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        width: auto !important;
        transition: all 0.2s ease !important;
    }
    
    .stButton > button:hover, 
    button[data-testid="baseButton-secondaryFormSubmit"]:hover,
    button[kind="secondaryFormSubmit"]:hover {
        background-color: #059669 !important;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1) !important;
        transform: translateY(-1px) !important;
    }
    
    /* Metrics Override */
    [data-testid="stMetricValue"] {
        color: #1F2937 !important;
        font-weight: 700 !important;
    }
    </style>
    """, unsafe_allow_html=True)

def insight_box(text):
    st.markdown(f"""
    <div class="insight-banner">
        <span>💡</span> <strong>Key Insight:</strong> {text}
    </div>
    """, unsafe_allow_html=True)
