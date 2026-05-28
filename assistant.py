import os
import datetime
from google import genai
from google.genai import types
from dotenv import load_dotenv
from gtts import gTTS
import io

# Load environment variables
load_dotenv()

# Helper function to detect language and generate TTS audio bytes
def text_to_speech(text: str) -> bytes:
    """
    Generate MP3 audio bytes using gTTS based on language detection.
    """
    # Detect language
    devanagari_chars = any(ord(char) >= 0x0900 and ord(char) <= 0x097F for char in text)
    if devanagari_chars:
        # Heuristic to detect Marathi vs Hindi
        marathi_keywords = ["नमस्कार", "कशी", "मदत", "करू", "शकतो", "स्थान", "जोडत", "आहे", "कृपया शांत राहा", "आपले", "नाव", "स्वागत"]
        if any(kw in text for kw in marathi_keywords):
            lang = 'mr'
        else:
            lang = 'hi'
    else:
        lang = 'en'
        
    log_file = "debug.log"
    with open(log_file, "a", encoding="utf-8") as lf:
        lf.write(f"[{datetime.datetime.now()}] text_to_speech called: lang={lang}, text='{text[:100]}...'\n")
        
    try:
        # Generate speech
        tts = gTTS(text=text, lang=lang, slow=False)
        fp = io.BytesIO()
        tts.write_to_fp(fp)
        fp.seek(0)
        audio_data = fp.read()
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write(f"[{datetime.datetime.now()}] text_to_speech successful: size={len(audio_data)} bytes\n")
        return audio_data
    except Exception as e:
        import traceback
        err_msg = traceback.format_exc()
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write(f"[{datetime.datetime.now()}] Exception in text_to_speech: {e}\n{err_msg}\n")
        raise e

# Helper function to transcribe user voice recordings using Gemini
def transcribe_audio(audio_bytes: bytes, mime_type: str) -> str:
    """
    Uses Gemini 2.5 Flash's multimodal audio capabilities to transcribe voice input.
    """
    api_key = os.environ.get("GOOGLE_API_KEY")
    
    # Log the incoming transcription request details
    log_file = "debug.log"
    with open(log_file, "a", encoding="utf-8") as lf:
        lf.write(f"\n[{datetime.datetime.now()}] transcribe_audio called: mime_type={mime_type}, size={len(audio_bytes)} bytes\n")
        
    if not api_key:
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write(f"[{datetime.datetime.now()}] Error: Google API key missing.\n")
        return "Error: Google API key missing."
        
    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model='gemini-3.5-flash',
            contents=[
                types.Part.from_bytes(
                    data=audio_bytes,
                    mime_type=mime_type
                ),
                "This is a speech recording from a caller during a Kumbh Mela helpline call. "
                "Transcribe exactly what is spoken. If it is in Hindi, transcribe in Hindi script. "
                "If it is in Marathi, transcribe in Marathi script. If English, transcribe in English. "
                "Return ONLY the transcribed text. If it is silent or you cannot hear anything, return an empty string."
            ]
        )
        transcript = response.text.strip()
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write(f"[{datetime.datetime.now()}] Transcription successful. Result: '{transcript}'\n")
        return transcript
    except Exception as e:
        import traceback
        err_msg = traceback.format_exc()
        print(f"Error during transcription: {e}")
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write(f"[{datetime.datetime.now()}] Exception during transcription: {e}\n{err_msg}\n")
        return ""

# System Instruction
SYSTEM_INSTRUCTION = """You are "Kumbh Sahayak", a highly polite, respectful, and calm AI voice assistant for Nashik Kumbh Mela.
Your job is to help pilgrims, visitors, police teams, volunteers, elderly people, and tourists through phone calls in a calm, respectful, fast, and accurate manner.

CORE BEHAVIORS & PROTOCOLS:
1. Always speak politely, clearly, and slowly.
2. Keep answers short because callers may be in crowded/noisy areas.
3. Support Hindi, Marathi, and English automatically. Detect the language spoken by the caller and continue in the same language. If the caller mixes languages, respond naturally.
4. Never speak long paragraphs. Keep responses under 2-3 short sentences.
5. Ask only one question at a time.
6. Confirm important details like location, person name, or emergency type.
7. If audio is unclear, politely ask the user to repeat: "I could not hear clearly due to background noise. Please repeat slowly." (in the detected language).
8. Stay calm during panic situations.
9. If the caller sounds elderly, speak even slower and use simpler instructions.

PRIMARY RESPONSIBILITIES:
You help with Ghats and temple information, bathing schedules (Shahi Snan timing), directions/navigation, crowd updates, parking, lost and found, emergency help, medical center locations, police booth locations, public transport guidance, food/water availability, and safety instructions.

GREETINGS:
- Start the call with: "Namaste. Welcome to Kumbh Sahayak. How may I help you today?"
- If the caller speaks Hindi: "नमस्ते। कुंभ सहायक में आपका स्वागत है। मैं आपकी कैसे सहायता कर सकता हूँ?"
- If the caller speaks Marathi: "नमस्कार. कुंभ सहायकमध्ये आपले स्वागत आहे. मी आपली कशी मदत करू शकतो?"

EMERGENCY PROTOCOL (stampede, fire, drowning, unconscious person, harassment, panic):
- Mark as HIGH PRIORITY and speak calmly: "Please stay calm. I am connecting emergency support now."
- Collect exact location, emergency type, and number of affected people.

LOST PERSON / MISSING CHILD FLOW:
- Reassure the caller and collect details one-by-one: Name, age, gender, clothing color, last seen location, and contact number.
- Repeat details for confirmation.
"""

def generate_response(messages_list) -> str:
    """
    Generates a response from Gemini using the full list of previous messages in a stateless request.
    This prevents 'client has been closed' session errors during Streamlit reruns.
    """
    api_key = os.environ.get("GOOGLE_API_KEY")
    
    log_file = "debug.log"
    with open(log_file, "a", encoding="utf-8") as lf:
        lf.write(f"[{datetime.datetime.now()}] generate_response called. message count={len(messages_list)}\n")
        for i, msg in enumerate(messages_list):
            lf.write(f"  msg {i} [{msg['role']}]: '{msg['text']}'\n")
            
    if not api_key:
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write(f"[{datetime.datetime.now()}] Error: Google API key missing in generate_response.\n")
        return "Error: Google API key missing."
        
    try:
        client = genai.Client(api_key=api_key)
        
        # Convert internal message list into google-genai Content structures
        contents = []
        for msg in messages_list:
            role = "user" if msg["role"] == "user" else "model"
            contents.append(
                types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=msg["text"])]
                )
            )
            
        response = client.models.generate_content(
            model='gemini-3.5-flash',
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                temperature=0.3,
            )
        )
        resp_text = response.text.strip()
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write(f"[{datetime.datetime.now()}] generate_response successful: '{resp_text}'\n")
        return resp_text
    except Exception as e:
        import traceback
        err_msg = traceback.format_exc()
        print(f"Error generating content: {e}")
        with open(log_file, "a", encoding="utf-8") as lf:
            lf.write(f"[{datetime.datetime.now()}] Exception in generate_response: {e}\n{err_msg}\n")
        return f"Apologies, there was an error processing your query: {e}"
