import os
from typing import Any

import httpx
from mcp.server.fastmcp.exceptions import ToolError

from jobsweep_mcp import __version__

DEFAULT_BASE_URL = "https://jobsweep.works"
USER_AGENT = f"jobsweep-mcp/{__version__} (+https://github.com/ltrix07/jobsweep-mcp)"
KEY_URL = "https://jobsweep.works/api/key"

_transport: httpx.BaseTransport | None = None


def set_transport(transport: httpx.BaseTransport | None) -> None:
    global _transport
    _transport = transport


def get(path: str, params: dict[str, Any] | None = None) -> Any:
    base_url = os.environ.get("JOBSWEEP_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    api_key = os.environ.get("JOBSWEEP_API_KEY")
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    query = {k: v for k, v in (params or {}).items() if v is not None}
    with httpx.Client(
        base_url=f"{base_url}/api/v1",
        headers=headers,
        timeout=30,
        transport=_transport,
    ) as http:
        response = http.get(path, params=query)
    if response.status_code == 429:
        raise ToolError(
            "JobSweep rate limit reached: without a key 50 requests a day and 10 a minute "
            f"are allowed per IP address. A free API key raises this to 200 a day: {KEY_URL} "
            "(set it as JOBSWEEP_API_KEY). Paid plans: https://jobsweep.works/pricing"
        )
    if response.status_code == 401:
        raise ToolError(
            "JobSweep rejected the API key. Check JOBSWEEP_API_KEY, or get a free key at "
            f"{KEY_URL}"
        )
    if response.status_code == 422:
        raise ToolError(f"JobSweep rejected the arguments: {response.text}")
    response.raise_for_status()
    return response.json()
