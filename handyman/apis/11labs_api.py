from elevenlabs import generate, play, voices, set_api_key

set_api_key("f") 
audio = generate(text = text[:2000], voice = voices()[0], model = "eleven_multilingual_v2")

