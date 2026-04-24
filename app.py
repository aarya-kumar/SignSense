import streamlit as st
from PIL import Image
import os

# Page configuration
st.set_page_config(
    page_title="Sign Language Charts",
    page_icon="🤟",
    layout="wide"
)

# Initialize session state
if 'selected_chart' not in st.session_state:
    st.session_state.selected_chart = None

# Title
st.title("🤟 Sign Language Charts")
st.markdown("Click on any button below to view the corresponding sign language chart")

# Create three columns for the buttons
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("American Sign Language (ASL)", use_container_width=True, type="primary"):
        st.session_state.selected_chart = "ASL"

with col2:
    if st.button("Indian Sign Language (ISL)", use_container_width=True, type="primary"):
        st.session_state.selected_chart = "ISL"

with col3:
    if st.button("Russian Sign Language (RSL)", use_container_width=True, type="primary"):
        st.session_state.selected_chart = "RSL"

# Display the selected chart
if st.session_state.selected_chart:
    st.markdown("---")
    st.subheader(f"{st.session_state.selected_chart} Chart")
    
    # Define chart paths
    chart_paths = {
        'ASL': 'Charts/ASL_CHART.png',
        'ISL': 'Charts/ISL_CHART.jpg', 
        'RSL': 'Charts/RSL_CHART.png'
    }
    
    try:
        chart_path = chart_paths[st.session_state.selected_chart]
        if os.path.exists(chart_path):
            chart_image = Image.open(chart_path)
            st.image(chart_image, width=600, caption=f"{st.session_state.selected_chart} Sign Language Chart")
        else:
            st.error(f"Chart file not found at: {chart_path}")
            st.info("Please make sure the Charts folder contains the required image files:")
            st.info("- Charts/ASL_CHART.png")
            st.info("- Charts/ISL_CHART.jpg") 
            st.info("- Charts/RSL_CHART.png")
            
    except Exception as e:
        st.error(f"Error loading chart: {str(e)}")

# Add a clear button to hide the chart
if st.session_state.selected_chart:
    st.markdown("---")
    if st.button("Clear Chart", type="secondary"):
        st.session_state.selected_chart = None
        st.rerun()

# Footer
st.markdown("---")
st.markdown("*Available Charts:*")
st.markdown("- *ASL*: American Sign Language")
st.markdown("- *ISL*: Indian Sign Language") 
st.markdown("- *RSL*: Russian Sign Language")