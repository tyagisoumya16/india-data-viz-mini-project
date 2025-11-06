import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------- PAGE CONFIG --------------------
st.set_page_config(page_title='India Data Viz', layout='wide')
st.title('🇮🇳 India Data Viz')

# -------------------- LOAD DATA --------------------
@st.cache_data
def load_data():
    """Load dataset and return a clean DataFrame."""
    df = pd.read_csv('india.csv')
    df.dropna(subset=['Latitude', 'Longitude'], inplace=True)  # Remove missing coords
    return df

df = load_data()

# -------------------- SIDEBAR CONTROLS --------------------
st.sidebar.header('🔍 Controls')

# Dropdown for states
states = ['Overall India'] + sorted(df['State'].unique().tolist())
selected_state = st.sidebar.selectbox('Select State', states)

# Parameter selectors
numeric_cols = sorted(df.select_dtypes(include=['number']).columns[2:])  # Ignore first few ID columns
primary = st.sidebar.selectbox('Primary Parameter (Bubble Size)', numeric_cols)
secondary = st.sidebar.selectbox('Secondary Parameter (Color)', numeric_cols)

# Button to plot
if st.sidebar.button('📊 Plot Graph'):

    st.markdown("""
    **Legend:**  
    🟣 *Bubble size* → Primary parameter  
    🟢 *Color* → Secondary parameter
    """)

    # Filter data based on selection
    data = df if selected_state == 'Overall India' else df[df['State'] == selected_state]

    # Set zoom dynamically
    zoom = 3 if selected_state == 'Overall India' else 6

    # -------------------- MAP VISUALIZATION --------------------
    fig = px.scatter_mapbox(
        data,
        lat="Latitude",
        lon="Longitude",
        size=primary,
        color=secondary,
        hover_name='District',
        zoom=zoom,
        mapbox_style="carto-positron",
        width=1200,
        height=700,
        color_continuous_scale='Viridis',
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("👈 Select options from the sidebar and click *Plot Graph* to visualize data.")

# -------------------- OPTIONAL FOOTER --------------------
st.markdown("""
---
📊 **Built with using Streamlit and Plotly**
""")
