from acl import acl
import os
import requests
from fastapi import HTTPException
from kong_admin import build_kong_admin_url

def call_delete_consumer(username: str):
    url = build_kong_admin_url("consumers", username)
    r = requests.request("DELETE", url)
    if r.status_code not in (204, 404):
        raise HTTPException(status_code=r.status_code, detail=r.text)

def delete_consumer(username: str):
    call_delete_consumer(username)