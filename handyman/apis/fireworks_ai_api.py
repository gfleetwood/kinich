import fireworks.client
import base64
from os import environ

def encode_image(image_path):
  with open(image_path, "rb") as image_file:
    return base64.b64encode(image_file.read()).decode('utf-8')

fireworks.client.api_key = environ['FIREWORKS_API_KEY']
prompt = 'transcribe. only reply with the transcription'

image_path = "a.png"
image_base64 = encode_image(image_path)

response = fireworks.client.ChatCompletion.create(
  model = "accounts/fireworks/models/llama-v3p2-11b-vision-instruct",
  max_tokens = 16384,
  top_p = 1,
  top_k = 40,
  presence_penalty = 0,
  frequency_penalty = 0,
  temperature = 0,
  messages = [{
    "role": "user",
    "content": [{
      "type": "text",
      "text": prompt,
    }, {
      "type": "image_url",
      "image_url": {
        "url": f"data:image/jpeg;base64,{image_base64}"
      },
    }, ],
  }],
)

print(response.choices[0].message.content)
