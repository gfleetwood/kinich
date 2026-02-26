import logging, socket, io, os
from os import environ
from datetime import datetime
import pytz
import pandas as pd
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

def slack_get_client():

    # plus some signing secret
    client = WebClient(token = os.environ['SLACK_BOT_TOKEN'])

    return client

def post_to_slack(client, channel_name, msg):
    '''
    channel = '#abc'
    '''

    try:
        response = client.chat_postMessage(channel = channel_name, text = msg)
        #assert response["message"]["text"] == "Hello world!"
    except SlackApiError as e:
        # You will get a SlackApiError if "ok" is False
        assert e.response["ok"] is False
        assert e.response["error"]  # str like 'invalid_auth', 'channel_not_found'
        print(f"Got an error: {e.response['error']}")
        # Also receive a corresponding status_code
        assert isinstance(e.response.status_code, int)
        print(f"Received a response status_code: {e.response.status_code}")
        
    return True
    
def post_to_slack_with_data(client, channel_id, msg, df):

    csv_content = df.to_csv(index = False).encode('utf-8')
    csv_buffer = io.BytesIO(csv_content)

    try:     
        response = client.files_upload_v2(
        channel = channel_id,
        file = csv_buffer,
        title = '',
        initial_comment = msg
        )        
    except SlackApiError as e:
        # You will get a SlackApiError if "ok" is False
        assert e.response["ok"] is False
        assert e.response["error"]  # str like 'invalid_auth', 'channel_not_found'
        print(f"Got an error: {e.response['error']}")
        # Also receive a corresponding status_code
        assert isinstance(e.response.status_code, int)
        print(f"Received a response status_code: {e.response.status_code}")
        
    return True
  
def post_to_slack_with_text_file(client, channel_id, msg, txt):

    csv_buffer = io.BytesIO(txt.encode())

    try:     
        response = client.files_upload_v2(
        channel = channel_id,
        file = csv_buffer,
        title = '',
        initial_comment = msg
        )        
    except SlackApiError as e:
        # You will get a SlackApiError if "ok" is False
        assert e.response["ok"] is False
        assert e.response["error"]  # str like 'invalid_auth', 'channel_not_found'
        print(f"Got an error: {e.response['error']}")
        # Also receive a corresponding status_code
        assert isinstance(e.response.status_code, int)
        print(f"Received a response status_code: {e.response.status_code}")
        
    return True
