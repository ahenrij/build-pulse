import os

import requests
from dotenv import load_dotenv
from fastapi import Header, HTTPException

## ENV_VARIABLES:
load_dotenv()

GITLAB_PERSONAL_ACCESS_TOKEN = os.getenv('GITLAB_PERSONAL_ACCESS_TOKEN')
GITLAB_REPO_ROOT_URL = os.getenv('GITLAB_REPO_ROOT_URL')
LOGSTASH_ENDPOINT = os.getenv('LOGSTASH_ENDPOINT')
X_GITLAB_TOKEN = os.getenv('X_GITLAB_TOKEN')

## MIDDLEWARES
def get_token_header(x_gitlab_token: str = Header()):
    """Middleware that ensures that the requests headers bear the appropriate token"""
    if x_gitlab_token != X_GITLAB_TOKEN:
        raise HTTPException(status_code=400, detail="Token header invalid")

def set_gpat_header_token():
    """Middleware that sets GitLab Personnal Access Token"""
    return {"PRIVATE-TOKEN": GITLAB_PERSONAL_ACCESS_TOKEN}

## Utility functions
def check_endpoint(endpoint: str):
    """Checks if the specified endpoint is up and running"""
    resp = requests.get(endpoint, headers=set_gpat_header_token())
    return resp.status_code == 200