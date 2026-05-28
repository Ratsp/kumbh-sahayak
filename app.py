import streamlit as st
import os
import uuid
import hashlib
import assistant
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Kumbh Sahayak Voice Assistant",
    page_icon="🕉️",
    layout="centered"
)

# Initialize session states
if "call_active" not in st.session_state:
    st.session_state["call_active"] = False
if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "chat_session" not in st.session_state:
    st.session_state["chat_session"] = None
if "play_audio" not in st.session_state:
    st.session_state["play_audio"] = None
if "play_audio_id" not in st.session_state:
    st.session_state["play_audio_id"] = ""
if "played_audio_id" not in st.session_state:
    st.session_state["played_audio_id"] = ""
if "last_processed_audio_hash" not in st.session_state:
    st.session_state["last_processed_audio_hash"] = ""
if "start_lang" not in st.session_state:
    st.session_state["start_lang"] = "Hindi (हिन्दी)"
if "audio_input_counter" not in st.session_state:
    st.session_state["audio_input_counter"] = 0

# Custom Saffron styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Noto+Sans+Devanagari:wght@300;400;500;700&display=swap');
    
    html, body, [data-testid="stAppViewContainer"] {
        background-color: #0d0e12;
        color: #f1f5f9;
        font-family: 'Outfit', 'Noto Sans Devanagari', sans-serif;
    }
    
    .agent-header {
        text-align: center;
        background: linear-gradient(135deg, #FF9933 0%, #FF5500 100%);
        padding: 24px;
        border-radius: 16px;
        margin-bottom: 25px;
        box-shadow: 0 4px 20px rgba(255, 85, 0, 0.25);
    }
    .agent-header h1 {
        margin: 0;
        font-weight: 800;
        font-size: 2.2rem;
        color: #ffffff;
    }
    .agent-header p {
        margin: 5px 0 0 0;
        color: #ffe4cc;
        font-size: 1.1rem;
    }
    
    .status-badge {
        display: inline-block;
        padding: 5px 12px;
        border-radius: 20px;
        font-size: 13px;
        font-weight: 600;
        margin-bottom: 15px;
        background: rgba(0, 255, 102, 0.1);
        color: #00ff66;
        border: 1px solid rgba(0, 255, 102, 0.2);
    }
    
    .status-badge.idle {
        background: rgba(255, 255, 255, 0.05);
        color: #94a3b8;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .call-card {
        background: #15171e;
        border: 1px solid rgba(255, 153, 51, 0.15);
        border-radius: 16px;
        padding: 25px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Application Header
st.markdown("""
<div class="agent-header">
    <h1>🕉️ KUMBH SAHAYAK</h1>
    <p>AI Multilingual Calling Agent (कुंभ सहायक)</p>
</div>
""", unsafe_allow_html=True)

# Missing API Key Warning (checks environment)
api_key = os.environ.get("GOOGLE_API_KEY")
if not api_key:
    st.warning("⚠️ GOOGLE_API_KEY is not defined in the workspace environment. Please enter it in the input below:")
    input_key = st.text_input("Gemini API Key:", type="password")
    if input_key:
        os.environ["GOOGLE_API_KEY"] = input_key
        st.success("API Key registered. Reloading...")
        st.rerun()
    st.stop()

# Layout
st.markdown("<div class='call-card'>", unsafe_allow_html=True)

if not st.session_state["call_active"]:
    # IDLE SCREEN
    st.markdown("<div class='status-badge idle'>● Disconnected</div>", unsafe_allow_html=True)
    st.subheader("Start a Voice Call")
    st.info("🎙️ **Multilingual Support Active**: Complete speech & text capability in English, Hindi (हिन्दी), and Marathi (मराठी).")
    st.write("Speak in your preferred language. The assistant will auto-detect it and respond in the same.")
    
    # Language dropdown
    st.session_state["start_lang"] = st.selectbox(
        "Preferred Starting Language:",
        ["Hindi (हिन्दी)", "Marathi (मराठी)", "English (US)"]
    )
    
    if st.button("📞 Dial Call / कॉल मिलाएं", use_container_width=True, type="primary"):
        # Reset conversation
        st.session_state["messages"] = []
        st.session_state["call_active"] = True
        # Map start language
        lang_map = {
            "Hindi (हिन्दी)": "hi-IN",
            "Marathi (मराठी)": "mr-IN",
            "English (US)": "en-US"
        }
        start_lang_code = lang_map[st.session_state["start_lang"]]
        
        # Initial Greeting text
        greetings = {
            "hi-IN": "नमस्ते। कुंभ सहायक में आपका स्वागत है। मैं आपकी कैसे सहायता कर सकता हूँ?",
            "mr-IN": "नमस्कार. कुंभ सहायकमध्ये आपले स्वागत आहे. मी आपली कशी मदत करू शकतो?",
            "en-US": "Namaste. Welcome to Kumbh Sahayak. How may I help you today?"
        }
        greet_text = greetings[start_lang_code]
        
        # Append greeting
        st.session_state["messages"].append({"role": "assistant", "text": greet_text})
        
        # Generate greeting TTS
        with st.spinner("Initializing voice..."):
            tts_bytes = assistant.text_to_speech(greet_text)
            st.session_state["play_audio"] = tts_bytes
            st.session_state["play_audio_id"] = str(uuid.uuid4())
            st.session_state["last_processed_audio_hash"] = ""
            
        st.rerun()

else:
    # ACTIVE CALL SCREEN
    st.markdown("<div class='status-badge'>● Call Active</div>", unsafe_allow_html=True)
    st.caption("🎙️ Voice & Text auto-detection enabled (English • हिन्दी • मराठी)")
    
    # End call button
    if st.button("🔴 Hang Up Call / कॉल समाप्त करें", use_container_width=True):
        st.session_state["call_active"] = False
        st.session_state["messages"] = []
        st.session_state["play_audio"] = None
        st.session_state["play_audio_id"] = ""
        st.session_state["played_audio_id"] = ""
        st.session_state["last_processed_audio_hash"] = ""
        st.rerun()
        
    st.markdown("<hr style='border-color: rgba(255,153,51,0.1); margin: 15px 0;'>", unsafe_allow_html=True)
    
    # Display Scrolling Conversation History
    for msg in st.session_state["messages"]:
        with st.chat_message(msg["role"]):
            st.write(msg["text"])
            
    # Text fallback input
    text_fallback = st.chat_input("Type your message (or use voice below)...")
    if text_fallback:
        # Append User Text
        st.session_state["messages"].append({"role": "user", "text": text_fallback})
        
        # Call Gemini Chat
        with st.spinner("Kumbh Sahayak is thinking..."):
            resp_text = assistant.generate_response(st.session_state["messages"])
                
        # Append Assistant Response
        st.session_state["messages"].append({"role": "assistant", "text": resp_text})
        
        # Synthesize Speech response
        tts_bytes = assistant.text_to_speech(resp_text)
        st.session_state["play_audio"] = tts_bytes
        st.session_state["play_audio_id"] = str(uuid.uuid4())
        st.rerun()
        
    # Audio recorder input
    audio_file = st.audio_input(
        "🎤 Speak (Click mic, speak, then click stop to submit)",
        key=f"mic_{st.session_state['audio_input_counter']}"
    )
    if audio_file is not None:
        # Read file bytes
        audio_bytes = audio_file.read()
        
        # Calculate hash of recording to ensure processing exactly once
        audio_hash = hashlib.md5(audio_bytes).hexdigest()
        
        if st.session_state["last_processed_audio_hash"] != audio_hash:
            st.session_state["last_processed_audio_hash"] = audio_hash
            
            with st.spinner("Transcribing your voice..."):
                # Transcribe speech to text using Gemini multimodal input
                transcript_text = assistant.transcribe_audio(audio_bytes, audio_file.type)
                
            if transcript_text:
                # Append User transcript
                st.session_state["messages"].append({"role": "user", "text": transcript_text})
                
                # Get Gemini Assistant Response
                with st.spinner("Kumbh Sahayak is typing & speaking..."):
                    resp_text = assistant.generate_response(st.session_state["messages"])
                        
                # Append Assistant Response
                st.session_state["messages"].append({"role": "assistant", "text": resp_text})
                
                # Generate Speech bytes
                tts_bytes = assistant.text_to_speech(resp_text)
                st.session_state["play_audio"] = tts_bytes
                st.session_state["play_audio_id"] = str(uuid.uuid4())
                st.session_state["audio_input_counter"] += 1
                st.rerun()
            else:
                st.warning("Could not hear clearly. Please speak closer to the mic.")
                st.session_state["audio_input_counter"] += 1
                st.rerun()

st.markdown("</div>", unsafe_allow_html=True) # End call-card

# Autoplay Speech Player (Renders if new speech has been synthesized)
if st.session_state["play_audio"] is not None:
    if st.session_state["play_audio_id"] != st.session_state["played_audio_id"]:
        # Update state immediately so it won't play again on future UI interactions/reruns
        st.session_state["played_audio_id"] = st.session_state["play_audio_id"]
        
        # Render the audio component with autoplay active
        st.audio(st.session_state["play_audio"], format="audio/mp3", autoplay=True)
