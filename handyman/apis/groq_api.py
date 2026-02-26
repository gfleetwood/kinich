import os
from groq import Groq

client = Groq(api_key = os.environ.get("GROQ_API_KEY"))
client = Groq()

chat_completion = client.chat.completions.create(
    messages = [
        {"role": "user", "content": "Explain the importance of fast language models"}
    ],
    model = "llama3-70b-8192",
)

print(chat_completion.choices[0].message.content)

# Specify the path to the audio file
filename = 'UK to return Chagos Islands to Mauritius in historic deal ｜ BBC News [buTyuf2BvLw].mp3'

# Open the audio file
with open(filename, "rb") as file:
    # Create a transcription of the audio file
    transcription = client.audio.transcriptions.create(
      file=(filename, file.read()), # Required audio file
      model="distil-whisper-large-v3-en", # Required model to use for transcription
      prompt="Specify context or spelling",  # Optional
      response_format="json",  # Optional
      language="en",  # Optional
      temperature=0.0  # Optional
    )
    # Print the transcription text
    print(transcription.text)