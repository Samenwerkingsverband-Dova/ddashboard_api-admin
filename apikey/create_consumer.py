import requests
import os
import json
from fastapi import HTTPException
from kong_admin import build_kong_admin_url, validate_path_segment


def create_consumer(user_id: str):
    validate_path_segment(user_id, "user_id")
    url = build_kong_admin_url("consumers")
    payload = json.dumps({
        'username': user_id
    })
    headers = {
        'Content-Type': 'application/json'
    }
    r = requests.request("POST", url, data=payload, headers=headers)
    if r.status_code != 201:
        raise HTTPException(status_code=500, detail="Something went wrong wen creating consumer, probably the consumer already existed.")