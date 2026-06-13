# Slice 1 — Claude API → generates video script
import json
import random
import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

def load_config(filepath: str, niche: str)-> dict:
  with open(filepath, 'r') as f:
    data = json.load(f)
  return data[niche]

def build_prompt(niche_config)-> str:
  return niche_config['prompt_template'].replace(
    'the exact hook provided', random.choice(tc['hooks'])
).replace(
    'the provided call to action', niche_config['cta']
)

def generate_script (prompt: str ) -> str:
  message = client.messages.create(
      model="claude-opus-4-8",
      max_tokens=1024,
      messages=[{"role": "user", "content": final_prompt}],
  )
  return message.content[0].text

