# Slice 1 — ElevenLabs API → converts script to MP3
import os
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.play import play

load_dotenv()

elevenlabs = ElevenLabs(
  api_key=os.getenv("ELEVENLABS_API_KEY"),
)

def generate_voiceover(script):
  audio = elevenlabs.text_to_speech.convert(
    text=script,
    voice_id="JBFqnCBsd6RMkjVDRZzb", 
    model_id="eleven_v3",
    output_format="mp3_44100_128",
)
  return audio
