import os
from deepgram import (
    DeepgramClient,
    PrerecordedOptions,
)

DEEPGRAM_API_KEY = os.getenv("DEEPGRAM_API_KEY")

def main():
    try:
        deepgram = DeepgramClient(DEEPGRAM_API_KEY)

        options = PrerecordedOptions(
            model="nova-2",
            language="en",
            smart_format=True, 
            paragraphs=True, 
            diarize=True, 
        )

        with open('AIUserConference2024.mp3', "rb") as file:
            buffer_data = file.read()

        payload = {"buffer": buffer_data}
        response = deepgram.listen.prerecorded.v("1").transcribe_file(payload, options, timeout = 300)

        import json

        with open('response.json', 'w') as file:
            # Step 4: Use json.dump() to write the response object to the file
            json.dump(response.to_json(), file)

    except Exception as e:
        print(f"Exception: {e}")

if __name__ == "__main__":
    main()

