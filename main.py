from pathlib import Path
from google import genai
from google.genai import types

video = "https://www.youtube.com/watch?v=GmpNZu6CWes"
system_prompt: str = "You are a helpful assistant that summarizes lecture videos."
user_prompt: str = 'Summarize this video'
model: str = 'models/gemini-2.5-flash'

config: types.GenerateContentConfig = types.GenerateContentConfig(
        system_instruction=system_prompt,
        temperature=0.95,
    )

client = genai.Client()

response = client.models.generate_content(
    model=model,
    contents=types.Content(
        parts=[
            types.Part(
                file_data=types.FileData(file_uri=video)
            ),
            types.Part(text=user_prompt)
        ]
    )
)

print(response.text)