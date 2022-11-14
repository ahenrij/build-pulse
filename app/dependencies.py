import os

from dotenv import load_dotenv
from fastapi import Header, HTTPException

## MIDDLEWARES
def get_token_header(x_gitlab_token: str = Header()):
    """Middleware that ensures that the requests headers bear the appropriate token"""
    if x_gitlab_token != "my-secret-token":
        raise HTTPException(status_code=400, detail="Token header invalid")

def set_gpat_header_token():
    """Middleware that sets GitLab Personnal Access Token"""
    load_dotenv()
    return {"PRIVATE-TOKEN": os.getenv("GITLAB_PERSONAL_ACCESS_TOKEN")}