import assemblyai as aai
from os import environ
import yt_dlp

aai.settings.api_key = f"83"
transcriber = aai.Transcriber()
config = aai.TranscriptionConfig(speaker_labels = True)

# diarization 

URL = "We're Going on Bullrun! [MBZxvJKLaf0].mp3"
# FILE = './path/to/file.mp3'

transcript = transcriber.transcribe(
  FILE_URL,
  config = config
)

for utterance in transcript.utterances:
  print(f"Speaker {utterance.speaker}: {utterance.text}")

# transcript

# Replace with your API token
aai.settings.api_key = f"83d"

# URL of the file to transcribe
FILE_URL = "[SPLASH'23] Room XII (Oct 27th) [ns76qjswkt0].mp4"

# You can also transcribe a local file by passing in a file path
# FILE_URL = './path/to/file.mp3'

transcript = transcriber.transcribe(FILE_URL)

#print(transcript.text)
print(transcript.export_subtitles_srt())

# transcript yt audio

aai.settings.api_key = "88"
URL = 'https://www.youtube.com/watch?v='

with yt_dlp.YoutubeDL() as ydl:
  info = ydl.extract_info(URL, download = False)
  
for format in info["formats"][::-1]:
  if format["resolution"] == "audio only" and format["ext"] == "m4a":
    url = format["url"]
    break
        
transcriber = aai.Transcriber()
transcript = transcriber.transcribe(url)

with open("{}.txt".format(URL.split("=")[1]), "w") as f: f.write(transcript.text)

