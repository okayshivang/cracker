import streamlit as st
import time
from slide_extractor import extract_slides  # Assuming slide_extractor.py contains extract_slides function

# Streamlit UI
st.title("Cracker - Smart YouTube Slide Extractor")
st.subheader("Extract slides effortlessly from YouTube videos")

# Input for YouTube video URL
video_url = st.text_input("Enter YouTube Video URL:")

# Button to start extraction
if st.button("Extract Slides"):
    if video_url:
        with st.spinner('Processing...'):
            time.sleep(2)  # Simulating processing time
            # Call the slide extraction function
            extract_slides(video_url)  # You may want to handle the output or return value
        st.success("PPT generated successfully!")
    else:
        st.error("Please enter a valid YouTube video URL.")