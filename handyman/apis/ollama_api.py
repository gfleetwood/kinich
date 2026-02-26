import ollama

def run_inference(model: str, image_path: str):
    stream = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": PROMPT, "images": [image_path]}],
        stream=True,
    )
    
    for chunk in stream:
        print(chunk["message"]["content"], end="", flush=True)

PROMPT = "transcribe the letters and numbers in the image in lowercase"
run_inference("moondream", "a.png")