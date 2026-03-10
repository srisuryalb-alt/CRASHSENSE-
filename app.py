import streamlit as st
import os
import json
import time
from utils.video_processor import VideoProcessor
from utils.audio_processor import AudioProcessor
from utils.insight_extractor import InsightExtractor

# Page Config
st.set_page_config(
    page_title="CRASH SENSE – Insight Extraction",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern premium looks
st.markdown(
    """
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap" rel="stylesheet">
    <style>
        .stApp {
            background: radial-gradient(circle at top right, #1e1e2f, #0f0f1a);
            font-family: 'Outfit', sans-serif;
            color: #ffffff;
        }
        @keyframes fadeInDown {
            from { opacity: 0; transform: translateY(-20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .main-title {
            font-size: 3.5rem;
            font-weight: 800;
            background: linear-gradient(90deg, #ff4b4b, #ff8a8a);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0px;
            animation: fadeInDown 0.8s ease-out;
        }
        .sub-title {
            font-size: 1.2rem;
            color: #d1d1f0;
            margin-bottom: 2rem;
            animation: fadeInDown 1s ease-out;
        }
        .insight-card {
            padding: 25px;
            border-radius: 15px;
            background: rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.15);
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.5);
            margin-bottom: 20px;
            color: #ffffff;
            transition: transform 0.3s ease, border 0.3s ease;
        }
        .insight-card h3 {
            color: #ff6b6b !important;
            font-weight: 700;
        }
        .insight-card strong {
            color: #ffffff;
        }
        .insight-card p, .insight-card div {
            color: #e0e0f0;
        }
        .insight-card:hover {
            transform: translateY(-5px);
            border: 1px solid rgba(255, 75, 75, 0.5);
            background: rgba(255, 255, 255, 0.1);
        }
        .stButton>button {
            width: 100%;
            border-radius: 12px;
            height: 3.5em;
            background: linear-gradient(135deg, #ff4b4b 0%, #d42a2a 100%);
            color: white;
            font-weight: 600;
            border: none;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(255, 75, 75, 0.3);
        }
        .stButton>button:hover {
            transform: scale(1.02);
            box-shadow: 0 6px 20px rgba(255, 75, 75, 0.5);
            background: linear-gradient(135deg, #ff6b6b 0%, #ff4b4b 100%);
            color: white;
        }
        .stProgress .st-bo {
            background-color: #ff4b4b;
        }
        .metric-container {
            display: flex;
            justify-content: space-between;
            background: rgba(255, 255, 255, 0.07);
            padding: 15px;
            border-radius: 10px;
            margin-top: 10px;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        .metric-container span {
            color: #ffffff !important;
            font-weight: 500;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# App Title with Custom Classes
st.markdown('<h1 class="main-title">🛡️ CRASH SENSE</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Advanced Insight Extraction from Unstructured Video Data</p>', unsafe_allow_html=True)
st.markdown("---")

# Initialize Processors
video_proc = VideoProcessor()
audio_proc = AudioProcessor()
insight_ext = InsightExtractor()

# Sidebar
with st.sidebar:
    st.header("Settings")
    st.info("Multimodal Analysis powered by Deep Learning")
    uploaded_file = st.file_uploader("Upload Video File", type=["mp4", "mov", "avi"])

# Main Content Area
if uploaded_file is not None:
    # Save uploaded file
    video_path = os.path.join("uploads", uploaded_file.name)
    with open(video_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.video(uploaded_file)
        st.write(f"**Filename:** {uploaded_file.name}")
    
    with col2:
        if st.button("Extract Insights"):
            with st.status("🛠️ Processing Video Data...", expanded=True) as status:
                # 1. Video Info
                st.write("Extracting video metadata...")
                info = video_proc.get_video_info(video_path)
                
                # 2. Frame Extraction
                st.write("Analyzing frames with OpenCV...")
                frames_dir = os.path.join("uploads", "frames")
                video_proc.extract_frames(video_path, frames_dir)
                
                # 3. Audio Extraction & Transcription
                st.write("Extracting and transcribing audio...")
                audio_path = os.path.join("uploads", "temp_audio.wav")
                audio_proc.extract_audio(video_path, audio_path)
                transcript = audio_proc.speech_to_text(audio_path)
                
                # 4. Deep Learning Analysis
                st.write("Running AI Inference models...")
                objects, activities = insight_ext.analyze_frames(frames_dir)
                
                # 5. Generate Insights
                st.write("Aggregating results...")
                insights = insight_ext.get_structured_insights(video_path, transcript, objects, activities)
                
                time.sleep(1) # Simulation of complex processing
                status.update(label="✅ Analysis Complete!", state="complete", expanded=False)

            # Display Results
            st.markdown("### 📊 Structured Insights")
            
            # JSON Display
            with st.expander("Raw Data (JSON)", expanded=False):
                st.json(insights)
            
            # User Friendly Display
            st.markdown(f"""
            <div class="insight-card">
                <h3 style="color: #ff4b4b; margin-top: 0;">Captured Insight</h3>
                <p style="font-size: 1.1rem;"><strong>Scene Analysis:</strong> {insights['scene_description']}</p>
                <div style="background: rgba(255,255,255,0.05); padding: 15px; border-radius: 10px; margin: 15px 0;">
                    <strong>Summary:</strong><br>{insights['summary']}
                </div>
                <div class="metric-container">
                    <span>🔍 <strong>Objects:</strong> {', '.join(insights['objects_detected'])}</span>
                    <span>⚡ <strong>Activities:</strong> {', '.join(insights['activities'])}</span>
                </div>
                <div style="margin-top: 20px; text-align: right;">
                    <span style="background: rgba(40, 167, 69, 0.2); color: #28a745; padding: 5px 15px; border-radius: 20px; font-weight: bold; font-size: 0.9rem;">
                        Confidence Score: {insights['confidence_score']}
                    </span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if insights['audio_transcript'] and insights['audio_transcript'] != "Speech not recognized.":
                st.markdown(f"""
                <div style="border-left: 4px solid #ff4b4b; padding-left: 15px; margin: 10px 0;">
                    <p style="font-style: italic; color: #a0a0c0;">" {insights['audio_transcript']} "</p>
                    <small>— Audio Transcription Segment</small>
                </div>
                """, unsafe_allow_html=True)

else:
    st.info("Please upload a video file from the sidebar to begin analysis.")

# Footer
st.markdown("---")
st.caption("Powered by OpenCV, MoviePy, PyTorch, and SpeechRecognition")
