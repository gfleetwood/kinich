'''
https://platform.openai.com/docs/guides/speech-to-text/quickstart
'''

import os
from openai import OpenAI

def extract_code_from_vid(yt_url):

    prompt = """
    You are extracting code from a video.

    Given the provided video, if there is python code in this image return it in properly formatted python. 
    If not return N/A. If the extracted code has a lot of repetition of variables, functions, etc, remove any duplicated code.

    Respond in Markdown
    """

    response = client.chat.completions.create(
      model="gpt-4-1106-preview",
      messages=[
        {"role": "system", "content": "You are a helpful assistant. Your response should be in JSON format."},
        {"role": "user", "content": "Hello!"}
      ],
      response_format = {"type": "json_object"}
    )

    prompt = """
    You are extracting code from a video.

    Given the provided video, if there is python code in this image return it in properly formatted python. 
    If not return N/A. If the extracted code has a lot of repetition of variables, functions, etc, remove any duplicated code.

    Respond in Markdown
    """

    response = client.chat.completions.create(
        model = MODEL,
        messages = [
        {"role": "system", "content": prompt},
        {"role": "user", "content": [
            "These are the frames from the video.",
            *map(lambda x: {"type": "image_url", "image_url": {"url": f'data:image/jpg;base64,{x}', "detail": "low"}}, base64Frames)
            ],
        }
        ],
        temperature = 0,
    )

    result = response.choices[0].message.content

    return(result)

def f():

    response = requests.post(
        "https://api.openai.com/v1/audio/speech",
        headers={
            "Authorization": "Bearer {}".format(environ['OPENAI_API_KEY']),
        },
        json = {
            "model": "tts-1",
            "input": result.choices[0].message.content,
            "voice": "fable",
        },
    )

    audio = b""
    for chunk in response.iter_content(chunk_size = 1024 * 1024): audio += chunk
    Audio(audio)
    with open('ball_of_the_century_ai_commentary.mp3', 'wb') as file: file.write(audio)

def a():
    
    from IPython.display import display, Image, Audio
    import cv2
    import base64
    import time
    import openai
    import os
    import requests
    from skimage.io import imread
    from os import environ

    def encode_image(image_path):
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')

    video = cv2.VideoCapture("WeAreGoingOnBullrun.mp4")

    base64Frames = []

    while video.isOpened():
        success, frame = video.read()
        if not success:
            break
        _, buffer = cv2.imencode(".jpg", frame)
        base64Frames.append(base64.b64encode(buffer).decode("utf-8"))

    video.release()
    print(len(base64Frames), "frames read.")

    display_handle = display(None, display_id = True)

    for img in base64Frames:
        display_handle.update(Image(data = base64.b64decode(img.encode("utf-8"))))
        time.sleep(0.025)

    PROMPT_MESSAGES = [
        {
            "role": "user",
            "content": [
                """These are frames of a video. Describe what is happening frame by frame in english in the style of an srt file.""",
                *map(lambda x: {"image": x, "resize": 768}, base64Frames[0::50]),
            ],
        },
    ]

    params = {
        "model": "gpt-4-vision-preview",
        "messages": PROMPT_MESSAGES,
        "api_key": environ['OPENAI_API_KEY'],
        "headers": {"OpenAI-Version": "2020-11-07"},
        "max_tokens": 500,
    }

    result = openai.ChatCompletion.create(**params)
    print(result.choices[0].message.content)

client = OpenAI(api_key = os.environ["OPENAI_API_KEY"])
MODEL = "gpt-4o"

with open("test.mp4", "rb") as audio_file:

    from openai import OpenAI
    client = OpenAI()
    
    transcription = client.audio.transcriptions.create(
      model="whisper-1", 
      file = audio_file,
        response_format = "srt",
    )
    
print(transcription)
