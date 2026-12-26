import os
import re
import urllib.parse

from fastapi import HTTPException

_SAFE_SEGMENT = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._%+@-]*$")


def validate_path_segment(value, label="path segment"):
    if (
        not isinstance(value, str)
        or not value
        or "/" in value
        or "\\" in value
        or ".." in value
        or not _SAFE_SEGMENT.fullmatch(value)
    ):
        raise HTTPException(status_code=400, detail=f"invalid {label}")
    return value


def build_kong_admin_url(*segments):
    base_url = os.getenv("BASE_URL_KONG_ADMIN")
    if not base_url:
        raise HTTPException(status_code=500, detail="Kong admin URL is not configured")
    encoded = []
    for segment in segments:
        validate_path_segment(segment)
        encoded.append(urllib.parse.quote(segment, safe=""))
    return base_url.rstrip("/") + "/" + "/".join(encoded)
