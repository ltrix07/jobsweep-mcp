import asyncio
import json

import httpx
import pytest
from mcp.server.fastmcp.exceptions import ToolError

from jobsweep_mcp import client
from jobsweep_mcp.server import index_stats, mcp, search_jobs


@pytest.fixture
def captured():
    requests = []

    def handler(request: httpx.Request) -> httpx.Response:
        requests.append(request)
        return httpx.Response(200, json={"ok": True})

    client.set_transport(httpx.MockTransport(handler))
    yield requests
    client.set_transport(None)


def test_tool_names():
    names = {t.name for t in asyncio.run(mcp.list_tools())}
    assert names == {
        "search_jobs", "get_job", "check_job_link", "search_companies", "index_stats", "get_coverage",
    }


def test_search_jobs_sends_only_given_params(captured, monkeypatch):
    monkeypatch.delenv("JOBSWEEP_API_KEY", raising=False)
    search_jobs(q="python", remote="remote", limit=5)
    request = captured[0]
    assert request.url.path == "/api/v1/jobs"
    assert dict(request.url.params) == {"q": "python", "remote": "remote", "limit": "5"}
    assert request.headers["user-agent"].startswith("jobsweep-mcp/")
    assert "authorization" not in request.headers


def test_api_key_and_base_url(captured, monkeypatch):
    monkeypatch.setenv("JOBSWEEP_API_KEY", "k123")
    monkeypatch.setenv("JOBSWEEP_BASE_URL", "http://example.test/")
    index_stats()
    request = captured[0]
    assert str(request.url) == "http://example.test/api/v1/platforms/freshness"
    assert request.headers["authorization"] == "Bearer k123"


@pytest.mark.parametrize("status,needle", [(429, "rate limit"), (401, "rejected the API key")])
def test_error_mapping(status, needle):
    client.set_transport(httpx.MockTransport(lambda r: httpx.Response(status, text="x")))
    try:
        with pytest.raises(ToolError) as err:
            index_stats()
    finally:
        client.set_transport(None)
    assert needle in str(err.value)
    assert "https://jobsweep.works/api/key" in str(err.value)


def test_call_tool_returns_api_json(captured):
    result = asyncio.run(mcp.call_tool("get_job", {"job_id": 7}))
    assert captured[0].url.path == "/api/v1/jobs/7"
    assert json.loads(result[0].text) == {"ok": True}
