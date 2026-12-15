---
name: job-search
description: Find open jobs from company career sites with the JobSweep MCP server. Use when the user asks for job openings, wants to know whether a job link is still open, or asks which companies are hiring for a role.
---

# Job search with JobSweep

## When to use

- The user asks for open jobs by title, skill, company, location, remote or onsite, or posting date.
- The user pastes a job link and asks whether it is still open.
- The user wants a list of companies hiring for a role.

## Instructions

1. Call `search_jobs` with the user's title or keywords and any filters they named. Use `list_filter_values` to get valid values for country, job type or workplace before guessing.
2. Show each job with its title, company, location and the `url` field, so the user applies on the employer's own page.
3. For details, call `get_job` with the job id. For a pasted link, call `check_job_link`.
4. For "who is hiring", call `search_companies`.
5. Only call `create_alert` when the user asks for an email alert and gives their address. Tell them a confirmation email will arrive and the alert starts after they click its link.
6. Without a key the server allows 50 requests a day per IP. If a call returns a limit error, pass its message to the user.
