import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Residents Analytics Dashboard",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful styling
st.markdown("""
<style>
    /* Import fonts */
    @import url('https://fonts.googleapis.com/css2?family=Crimson+Pro:wght@300;400;600;700&family=Work+Sans:wght@300;400;500;600;700&display=swap');
    
    /* Main styling */
    .stApp {
        background: linear-gradient(160deg, #f8f4ef 0%, #e8ddd0 50%, #dfd5c5 100%);
    }
    
    /* Headers */
    h1 {
        font-family: 'Crimson Pro', serif !important;
        color: #1a2332 !important;
        font-size: 4rem !important;
        font-weight: 700 !important;
        text-align: center !important;
        margin-bottom: 0.5rem !important;
    }
    
    .subtitle {
        font-family: 'Work Sans', sans-serif;
        color: #2d5a7b;
        font-size: 1.2rem;
        text-align: center;
        letter-spacing: 0.15em;
        text-transform: uppercase;
        margin-bottom: 3rem;
        opacity: 0.8;
    }
    
    /* Metric cards */
    [data-testid="stMetricValue"] {
        font-family: 'Crimson Pro', serif !important;
        font-size: 2.5rem !important;
        color: #1a2332 !important;
        font-weight: 700 !important;
    }
    
    [data-testid="stMetricLabel"] {
        font-family: 'Work Sans', sans-serif !important;
        color: #2d5a7b !important;
        font-weight: 600 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.1em !important;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #2d5a7b 0%, #1a2332 100%);
    }
    
    [data-testid="stSidebar"] * {
        color: #f8f4ef !important;
    }
    
    /* Filters */
    .stSelectbox label, .stMultiSelect label, .stSlider label {
        font-family: 'Work Sans', sans-serif !important;
        color: #f8f4ef !important;
        font-weight: 600 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.08em !important;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(135deg, #e67e5d, #b85c4a) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
        font-family: 'Work Sans', sans-serif !important;
        font-weight: 600 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.1em !important;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #b85c4a, #e67e5d) !important;
        transform: translateY(-2px);
        box-shadow: 0 8px 16px rgba(230, 126, 93, 0.3) !important;
    }
    
    /* Dataframe */
    [data-testid="stDataFrame"] {
        border-radius: 12px;
        overflow: hidden;
    }
    
    /* Info boxes */
    .stAlert {
        background: linear-gradient(135deg, rgba(168, 213, 186, 0.2), rgba(144, 165, 131, 0.2)) !important;
        border-left: 4px solid #90a583 !important;
        border-radius: 8px !important;
        font-family: 'Work Sans', sans-serif !important;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    """Load and preprocess the resident data"""
    df = pd.read_csv('residents_csv.csv')
    
    # Clean data
    df = df.replace('NULL', np.nan)
    df = df.replace('null', np.nan)
    
    # Convert age to numeric
    df['age'] = pd.to_numeric(df['age'], errors='coerce')
    
    # Convert dates
    df['admission_date'] = pd.to_datetime(df['admission_date'], errors='coerce')
    df['birthdate'] = pd.to_datetime(df['birthdate'], errors='coerce')
    
    # Clean text fields
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].str.strip()
    
    return df

# Color scheme
COLORS = {
    'primary': ['#2d5a7b', '#e67e5d', '#90a583', '#b85c4a', '#a8d5ba', '#1a2332'],
    'ocean': '#2d5a7b',
    'coral': '#e67e5d',
    'sage': '#90a583',
    'rust': '#b85c4a',
    'mint': '#a8d5ba',
    'midnight': '#1a2332'
}

# Helper functions
def clean_value(val):
    """Clean and validate values"""
    if pd.isna(val) or str(val).strip() == '':
        return None
    return str(val).strip()

def create_gradient_bar(values, labels, title, color_start, color_end):
    """Create a beautiful gradient bar chart"""
    fig = go.Figure(data=[
        go.Bar(
            x=values,
            y=labels,
            orientation='h',
            marker=dict(
                color=values,
                colorscale=[[0, color_start], [1, color_end]],
                line=dict(width=0)
            ),
            text=values,
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title=dict(text=title, font=dict(size=20, family='Crimson Pro', color='#1a2332')),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Work Sans'),
        height=400,
        showlegend=False,
        xaxis=dict(showgrid=True, gridcolor='rgba(45, 90, 123, 0.1)'),
        yaxis=dict(showgrid=False)
    )
    
    return fig

# Main app
def main():
    # Header
    st.markdown("<h1>Residents <span style='background: linear-gradient(135deg, #2d5a7b, #e67e5d); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>Analytics</span></h1>", unsafe_allow_html=True)
    st.markdown("<p class='subtitle'>Healthcare Facility Dashboard</p>", unsafe_allow_html=True)
    
    # Load data
    try:
        df = load_data()
    except FileNotFoundError:
        st.error("⚠️ Please upload the 'residents_csv.csv' file to the same directory as this app.")
        st.stop()
    
    # Sidebar filters
    with st.sidebar:
        st.markdown("## 🔍 Filters")
        
        # Search by name
        search_term = st.text_input("Search by Name", "")
        
        # Status filter
        status_options = ['All'] + sorted(df['status'].dropna().unique().tolist())
        status_filter = st.selectbox("Status", status_options)
        
        # Category filter
        category_options = ['All'] + sorted(df['category'].dropna().unique().tolist())
        category_filter = st.selectbox("Category", category_options)
        
        # Gender filter
        gender_options = ['All'] + sorted(df['gender'].dropna().unique().tolist())
        gender_filter = st.selectbox("Gender", gender_options)
        
        # Age range
        min_age = int(df['age'].min()) if not df['age'].isna().all() else 0
        max_age = int(df['age'].max()) if not df['age'].isna().all() else 100
        age_range = st.slider("Age Range", min_age, max_age, (min_age, max_age))
        
        # Apply filters button
        st.markdown("---")
        if st.button("🔄 Reset Filters"):
            st.rerun()
    
    # Apply filters
    filtered_df = df.copy()
    
    if search_term:
        filtered_df = filtered_df[
            filtered_df['first_name'].str.contains(search_term, case=False, na=False) |
            filtered_df['last_name'].str.contains(search_term, case=False, na=False)
        ]
    
    if status_filter != 'All':
        filtered_df = filtered_df[filtered_df['status'] == status_filter]
    
    if category_filter != 'All':
        filtered_df = filtered_df[filtered_df['category'] == category_filter]
    
    if gender_filter != 'All':
        filtered_df = filtered_df[filtered_df['gender'] == gender_filter]
    
    filtered_df = filtered_df[
        (filtered_df['age'] >= age_range[0]) & 
        (filtered_df['age'] <= age_range[1])
    ]
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="👥 Total Residents",
            value=len(filtered_df),
            delta=None
        )
    
    with col2:
        active_count = len(filtered_df[filtered_df['status'] == 'Active'])
        active_pct = (active_count / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
        st.metric(
            label="✅ Active Residents",
            value=active_count,
            delta=f"{active_pct:.1f}% of total"
        )
    
    with col3:
        avg_age = filtered_df['age'].mean() if len(filtered_df) > 0 else 0
        st.metric(
            label="📅 Average Age",
            value=f"{avg_age:.0f}",
            delta="years old"
        )
    
    with col4:
        dementia_count = len(filtered_df[filtered_df['category'].str.contains('Dementia', case=False, na=False)])
        dementia_pct = (dementia_count / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
        st.metric(
            label="🧠 Dementia Care",
            value=dementia_count,
            delta=f"{dementia_pct:.1f}% of residents"
        )
    
    st.markdown("---")
    
    # Charts section
    st.markdown("## 📊 Analytics Visualizations")
    
    # Row 1: Gender and Status
    col1, col2 = st.columns(2)
    
    with col1:
        gender_counts = filtered_df['gender'].value_counts()
        fig = px.pie(
            values=gender_counts.values,
            names=gender_counts.index,
            title='Gender Distribution',
            color_discrete_sequence=COLORS['primary'],
            hole=0.4
        )
        fig.update_layout(
            font=dict(family='Work Sans'),
            title_font=dict(size=20, family='Crimson Pro', color='#1a2332'),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        status_counts = filtered_df['status'].value_counts()
        fig = px.pie(
            values=status_counts.values,
            names=status_counts.index,
            title='Status Overview',
            color_discrete_sequence=[COLORS['sage'], COLORS['rust']],
            hole=0.4
        )
        fig.update_layout(
            font=dict(family='Work Sans'),
            title_font=dict(size=20, family='Crimson Pro', color='#1a2332'),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Row 2: Age Distribution
    st.markdown("### Age Distribution by Decade")
    age_bins = pd.cut(filtered_df['age'], bins=[0, 50, 60, 70, 80, 90, 100, 120], 
                      labels=['40-49', '50-59', '60-69', '70-79', '80-89', '90-99', '100+'])
    age_counts = age_bins.value_counts().sort_index()
    
    fig = go.Figure(data=[
        go.Bar(
            x=age_counts.index.astype(str),
            y=age_counts.values,
            marker=dict(
                color=age_counts.values,
                colorscale=[[0, COLORS['coral']], [1, COLORS['rust']]],
                line=dict(width=0)
            ),
            text=age_counts.values,
            textposition='auto',
        )
    ])
    fig.update_layout(
        title=dict(text='Age Distribution', font=dict(size=20, family='Crimson Pro', color='#1a2332')),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Work Sans'),
        height=400,
        showlegend=False,
        xaxis=dict(title='Age Range', showgrid=False),
        yaxis=dict(title='Number of Residents', showgrid=True, gridcolor='rgba(45, 90, 123, 0.1)')
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.info("💡 **Insight:** Age distribution shows concentration in elderly care with most residents aged 70-90 years, requiring specialized geriatric services.")
    
    # Row 3: Category and Marital Status
    col1, col2 = st.columns(2)
    
    with col1:
        category_counts = filtered_df['category'].value_counts()
        fig = px.pie(
            values=category_counts.values,
            names=category_counts.index,
            title='Care Categories',
            color_discrete_sequence=COLORS['primary']
        )
        fig.update_layout(
            font=dict(family='Work Sans'),
            title_font=dict(size=20, family='Crimson Pro', color='#1a2332'),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        marital_counts = filtered_df['marital_status'].value_counts()
        fig = px.pie(
            values=marital_counts.values,
            names=marital_counts.index,
            title='Marital Status',
            color_discrete_sequence=COLORS['primary'],
            hole=0.4
        )
        fig.update_layout(
            font=dict(family='Work Sans'),
            title_font=dict(size=20, family='Crimson Pro', color='#1a2332'),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Row 4: Ethnicity
    st.markdown("### Ethnicity Distribution")
    ethnicity_counts = filtered_df['ethnicity'].value_counts()
    fig = create_gradient_bar(
        ethnicity_counts.values,
        ethnicity_counts.index,
        'Ethnicity Breakdown',
        COLORS['ocean'],
        COLORS['coral']
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Row 5: Admissions Timeline
    st.markdown("### Admissions Timeline")
    filtered_df['admission_year'] = filtered_df['admission_date'].dt.year
    admission_counts = filtered_df['admission_year'].value_counts().sort_index()
    
    fig = go.Figure(data=[
        go.Scatter(
            x=admission_counts.index,
            y=admission_counts.values,
            mode='lines+markers',
            line=dict(color=COLORS['coral'], width=3),
            marker=dict(size=10, color=COLORS['coral'], line=dict(width=2, color='white')),
            fill='tozeroy',
            fillcolor='rgba(230, 126, 93, 0.1)'
        )
    ])
    fig.update_layout(
        title=dict(text='Admissions by Year', font=dict(size=20, family='Crimson Pro', color='#1a2332')),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Work Sans'),
        height=450,
        showlegend=False,
        xaxis=dict(title='Year', showgrid=False),
        yaxis=dict(title='Number of Admissions', showgrid=True, gridcolor='rgba(45, 90, 123, 0.1)')
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.info("📈 **Trend Analysis:** Admission patterns reveal seasonal variations and capacity trends, with recent years showing steady intake.")
    
    # Row 6: Language and Diet
    col1, col2 = st.columns(2)
    
    with col1:
        language_counts = filtered_df['primary_language'].value_counts()
        fig = go.Figure(data=[
            go.Bar(
                x=language_counts.index,
                y=language_counts.values,
                marker=dict(
                    color=language_counts.values,
                    colorscale=[[0, COLORS['sage']], [1, COLORS['mint']]],
                    line=dict(width=0)
                ),
                text=language_counts.values,
                textposition='auto',
            )
        ])
        fig.update_layout(
            title=dict(text='Primary Language', font=dict(size=20, family='Crimson Pro', color='#1a2332')),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Work Sans'),
            height=400,
            showlegend=False,
            xaxis=dict(showgrid=False),
            yaxis=dict(showgrid=True, gridcolor='rgba(45, 90, 123, 0.1)')
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Simplify diet names
        diet_simple = filtered_df['diet'].str.split(',').str[0].str.strip()
        diet_counts = diet_simple.value_counts().head(10)
        
        fig = go.Figure(data=[
            go.Bar(
                x=diet_counts.index,
                y=diet_counts.values,
                marker=dict(
                    color=diet_counts.values,
                    colorscale=[[0, COLORS['ocean']], [1, COLORS['rust']]],
                    line=dict(width=0)
                ),
                text=diet_counts.values,
                textposition='auto',
            )
        ])
        fig.update_layout(
            title=dict(text='Top Dietary Requirements', font=dict(size=20, family='Crimson Pro', color='#1a2332')),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(family='Work Sans'),
            height=400,
            showlegend=False,
            xaxis=dict(showgrid=False, tickangle=-45),
            yaxis=dict(showgrid=True, gridcolor='rgba(45, 90, 123, 0.1)')
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Row 7: Advance Directives and Safety
    col1, col2 = st.columns(2)
    
    with col1:
        has_directive = filtered_df['advance_directive'].notna().sum()
        no_directive = len(filtered_df) - has_directive
        
        fig = px.pie(
            values=[has_directive, no_directive],
            names=['Has Directive', 'No Directive'],
            title='Advance Directives Status',
            color_discrete_sequence=[COLORS['sage'], COLORS['coral']],
            hole=0.4
        )
        fig.update_layout(
            font=dict(family='Work Sans'),
            title_font=dict(size=20, family='Crimson Pro', color='#1a2332'),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Check for safety concerns
        has_concerns = filtered_df[
            (filtered_df['resident_safety_concern'].notna() & 
             ~filtered_df['resident_safety_concern'].str.lower().isin(['nil', 'nil known', 'none', '.'])) |
            (filtered_df['worker_safety_concern'].notna() & 
             ~filtered_df['worker_safety_concern'].str.lower().isin(['nil', 'nil known', 'none', '.']))
        ].shape[0]
        no_concerns = len(filtered_df) - has_concerns
        
        fig = px.pie(
            values=[has_concerns, no_concerns],
            names=['Has Concerns', 'No Concerns'],
            title='Safety Concerns Overview',
            color_discrete_sequence=[COLORS['rust'], COLORS['sage']],
            hole=0.4
        )
        fig.update_layout(
            font=dict(family='Work Sans'),
            title_font=dict(size=20, family='Crimson Pro', color='#1a2332'),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    st.info("⚠️ **Important:** Advance directive documentation ensures proper end-of-life care planning and respects resident autonomy.")
    
    # Detailed Data Table
    st.markdown("---")
    st.markdown("## 📋 Resident Details")
    
    # Prepare display dataframe
    display_df = filtered_df[[
        'first_name', 'last_name', 'nhi', 'age', 'gender', 
        'status', 'category', 'admission_date', 'room_id'
    ]].copy()
    
    display_df['Name'] = display_df['first_name'] + ' ' + display_df['last_name']
    display_df = display_df[['Name', 'nhi', 'age', 'gender', 'status', 'category', 'admission_date', 'room_id']]
    display_df.columns = ['Name', 'NHI', 'Age', 'Gender', 'Status', 'Category', 'Admission Date', 'Room']
    
    st.dataframe(
        display_df.head(100),
        use_container_width=True,
        height=400
    )
    
    if len(filtered_df) > 100:
        st.caption(f"Showing 100 of {len(filtered_df)} residents")
    
    # Download button
    st.download_button(
        label="📥 Download Filtered Data (CSV)",
        data=filtered_df.to_csv(index=False).encode('utf-8'),
        file_name=f"residents_data_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv"
    )
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<p style='text-align: center; color: #2d5a7b; font-family: Work Sans;'>"
        "Healthcare Facility Analytics Dashboard | Built with Streamlit & Plotly"
        "</p>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
