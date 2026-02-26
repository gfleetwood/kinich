from os import environ
from subprocess import run
from re import search
from pandas import DataFrame
from sqlalchemy import create_engine
from os import system
from os import environ
from github import Github
import requests
import json
from flatten_json import flatten
from pandas import DataFrame
from os import environ
from functools import reduce
from subprocess import Popen, PIPE
import pandas as pd
from sqlalchemy import create_engine
import pyodbc
import urllib
import numpy as np
import psycopg2
import requests
import dropbox

NOTION_TOKEN = environ["NOTION_DISPLAY_WS_TOKEN"]
NOTION_DB_ID = environ["NOTION_DISPLAY_DB_ID"]

NOTION_HEADERS = {
    "Authorization": "Bearer " + NOTION_TOKEN,
    "Content-Type": "application/json",
    "Notion-Version": "2021-05-13"
}
