'''
https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching
'''

import os, anthropic
import base64, os
import httpx, anthropic

def chat():
    client = anthropic.Client(api_key = os.environ['ANTHROPIC_API_KEY'],)
    
    message = client.messages.create(
        model="claude-3-opus-20240229",
        max_tokens = 1024,
        messages = [
            {"role": "user", "content": "Say 'Hello, World!'"}
        ]
    )
    
    return(message.content[0].text)


def image(image_url):

    client = anthropic.Anthropic()
    image_data = base64.b64encode(httpx.get(image_url).content).decode("utf-8")

    client = anthropic.Anthropic(
        # defaults to os.environ.get("ANTHROPIC_API_KEY")
        api_key = os.environ['ANTHROPIC_API_KEY'],
    )

    message = client.messages.create(
        model="claude-3-5-sonnet-20240620",
        max_tokens=1024,
        messages = [
            {
                "role": "user", 
                            "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": "image/jpeg",
                            "data": image_data
                        }
                    },
                    {
                        "type": "text",
                        "text": "Describe this image"
                    }
                ]
            }
        ]
    )

    return(message.content)