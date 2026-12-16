from typing import Annotated, Any, Literal

from mcp.server.fastmcp import FastMCP
from pydantic import Field

from jobsweep_mcp import client

mcp = FastMCP(
    "JobSweep",
    instructions=(
        "JobSweep is an index of open jobs collected from company career sites, with duplicates "
        "merged into one job. Use search_jobs to find jobs, get_job for the full description and "
        "sources, check_job_link to find out whether a job link is still open, and link users to "
        "the url fields. Without an API key 50 requests a day are allowed per IP; a free key is "
        "at https://jobsweep.works/api/key (set JOBSWEEP_API_KEY)."
    ),
)

EmploymentType = Literal["full_time", "part_time", "contract", "temporary", "internship", "other"]


@mcp.tool()
def search_jobs(
    q: Annotated[str | None, Field(max_length=200, description=(
        'Full-text query (web search syntax): "quoted phrases", OR, -exclude and (parentheses). '
        "`-word` excludes it from the whole query, or from the parentheses it stands in; "
        "unbalanced parentheses are an error. Empty means no text filter and ordering by recency."
    ))] = None,
    company: Annotated[str | None, Field(max_length=200, description="Company name contains (case-insensitive).")] = None,
    location: Annotated[str | None, Field(max_length=200, description=(
        "Comma-separated parts, all must match: a country name matches the parsed country, "
        "a US state its name or code, any other part the raw location (case-insensitive contains)."
    ))] = None,
    remote: Annotated[Literal["remote", "hybrid", "onsite", "unknown"] | None, Field(description=(
        "Work mode: `remote`, `hybrid` or `onsite` as stated by the employer, or `unknown` for "
        "jobs that state none (about two in three)."
    ))] = None,
    employment_type: Annotated[EmploymentType | None, Field(description="Exact employment type.")] = None,
    platform: Annotated[str | None, Field(description="Platform key, e.g. `greenhouse`. See get_coverage for keys.")] = None,
    posted_after: Annotated[str | None, Field(description=(
        "ISO 8601 timestamp with timezone; matches posted_at, or the time JobSweep first saw the "
        "job when the platform gives no posting date."
    ))] = None,
    max_age_days: Annotated[int | None, Field(ge=1, le=3650, description=(
        "Only jobs at most this many days old, by posted_at or, without one, first_seen_at. "
        "Employers often leave postings up for months: max_age_days=90 hides those."
    ))] = None,
    has_salary: Annotated[bool, Field(description="Only jobs whose posting states a salary.")] = False,
    min_salary: Annotated[int | None, Field(ge=1, le=10_000_000, description=(
        "Only jobs whose posted range reaches this yearly amount in `salary_currency` (USD unless "
        "given). Hourly, daily, weekly and monthly pay is converted; a salary without a stated "
        "period never matches."
    ))] = None,
    salary_currency: Annotated[str | None, Field(pattern="^[A-Za-z]{3}$", description=(
        "ISO 4217 code such as `EUR`; only jobs with a salary in it."
    ))] = None,
    include_closed: Annotated[bool, Field(description="Include closed jobs.")] = False,
    cursor: Annotated[str | None, Field(description="`next_cursor` from the previous page.")] = None,
    limit: Annotated[int, Field(ge=1, le=100, description="Page size: up to 100 with an API key, 25 without.")] = 20,
) -> Any:
    """Search canonical (deduplicated) open jobs. Returns a page of jobs and a next_cursor."""
    return client.get("/jobs", {
        "q": q, "company": company, "location": location, "remote": remote,
        "employment_type": employment_type, "platform": platform, "posted_after": posted_after,
        "max_age_days": max_age_days, "has_salary": has_salary or None, "min_salary": min_salary,
        "salary_currency": salary_currency, "include_closed": include_closed or None,
        "cursor": cursor, "limit": limit,
    })


@mcp.tool()
def get_job(job_id: Annotated[int, Field(ge=1, description="Job id from search_jobs.")]) -> Any:
    """Get one canonical job with its source postings and history."""
    return client.get(f"/jobs/{job_id}")


@mcp.tool()
def check_job_link(url: Annotated[str, Field(description=(
    "Link to a job posting (apply or source link, or a JobSweep job link)."
))]) -> Any:
    """Posting history for a job link: how long it has been open and whether the same title at
    the company appeared before. `report` is null when the link is not in the index. `status` is
    `unverified` when the posting's source was not re-checked for over 3 days, so JobSweep cannot
    confirm it is still open."""
    return client.get("/ghost-check", {"url": url})


@mcp.tool()
def search_companies(
    q: Annotated[str | None, Field(max_length=200, description="Company name contains.")] = None,
    limit: Annotated[int, Field(ge=1, le=50)] = 10,
) -> Any:
    """Company autocomplete: find companies by name."""
    return client.get("/companies", {"q": q, "limit": limit})


@mcp.tool()
def index_stats() -> Any:
    """How recently open postings were verified: the share of open postings last seen open at the
    source within 24 hours, 3 days and 7 days, overall and per platform (`seen_*` counts out of
    `postings`). Rebuilt about every two hours; `as_of` says when."""
    return client.get("/platforms/freshness")


@mcp.tool()
def get_coverage() -> Any:
    """Coverage of all platforms: every hiring platform (ATS or job board) with its status, number
    of career sites (tenants), active jobs and the time of the last successful crawl."""
    return client.get("/platforms")


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
