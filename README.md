# JobSweep MCP server

Let Claude, ChatGPT, Cursor or any MCP client search open jobs on employers' own career sites. Over 3 million jobs from 100,000+ sites, duplicates merged, each linked to the original posting. Add one URL; no account needed.

- Endpoint: `https://jobsweep.works/mcp` (MCP over streamable HTTP)
- No account needed: 50 requests a day and 10 a minute per IP address. Calls that fail are not counted.
- A free API key by email gives 200 requests a day: https://jobsweep.works/api/key
- Paid plans for more: https://jobsweep.works/pricing
- How it compares with other ways to give an assistant job data: https://jobsweep.works/answers/mcp-server-for-jobs
- Registry name: `works.jobsweep/jobsweep` in the [official MCP Registry](https://registry.modelcontextprotocol.io)

This repository holds connection configs, example prompts and a standalone stdio server (`src/jobsweep_mcp`) built on the public REST API, see [Run locally](#run-locally-stdio). The hosted server at `/mcp` is separate and its code is not here.

## Tools

| Tool | What it does |
|---|---|
| `search_jobs` | Search open jobs by keywords, company, place, work mode, job type and posting date |
| `get_job` | Full description, salary, source postings and change history of one job |
| `check_job_link` | Is a job link still open? Closing date, last seen and posting history |
| `list_filter_values` | Valid filter values with job counts, and the biggest hiring companies |
| `search_companies` | Find companies by name with their number of open jobs |
| `index_stats` | Index size and freshness: open jobs, career sites, last crawl |
| `get_coverage` | Covered hiring platforms (ATS) with sites, jobs and last successful crawl |
| `create_alert` | Start a daily email of new jobs for a search, after the user confirms it by email |

## Connect a client

### Claude (claude.ai and Claude Desktop)

JobSweep is in Claude's connector directory: open Settings, then Connectors, and search for JobSweep. Or choose **Add custom connector** and paste `https://jobsweep.works/mcp`.

### Claude Code

```sh
claude mcp add --transport http jobsweep https://jobsweep.works/mcp
```

### Cursor

Add to `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project). See [configs/cursor.json](configs/cursor.json).

```json
{
  "mcpServers": {
    "jobsweep": { "url": "https://jobsweep.works/mcp" }
  }
}
```

### VS Code (GitHub Copilot agent mode)

Add to `.vscode/mcp.json`. See [configs/vscode.json](configs/vscode.json).

```json
{
  "servers": {
    "jobsweep": { "type": "http", "url": "https://jobsweep.works/mcp" }
  }
}
```

### Gemini CLI

Install it as an extension:

```sh
gemini extensions install https://github.com/ltrix07/jobsweep-mcp
```

Or add to `~/.gemini/settings.json`. See [configs/gemini-cli.json](configs/gemini-cli.json).

```json
{
  "mcpServers": {
    "jobsweep": { "httpUrl": "https://jobsweep.works/mcp" }
  }
}
```

### ChatGPT

Enable developer mode in Settings, create a connector under Connectors and paste `https://jobsweep.works/mcp`.

### Other clients

Use MCP over streamable HTTP with the endpoint above. With an API key, send the header `Authorization: Bearer <key>`.

## Try asking

- "Here is my CV. Find open jobs that match it and list the ones posted this week."
- "Find remote Python backend jobs posted this week and list the ones that show a salary."
- "Find part-time cashier jobs near Houston paying $15 an hour or more."
- "Is this job link still open? <paste a link>"
- "Which companies hiring nurses in Berlin have the most open jobs?"
- "Send me a daily email with new remote data engineering jobs in Canada."

More prompts: [examples/prompts.md](examples/prompts.md).

## Cursor plugin

This repository is also a Cursor plugin: `.cursor-plugin/plugin.json` adds the JobSweep MCP server (`mcp.json`) and a `job-search` skill that tells the agent which tool to call.

## Run locally (stdio)

The hosted endpoint above is the recommended way. For clients that only run local stdio servers, this repository also contains a small Python MCP server that calls the public REST API (https://jobsweep.works/api/v1). It offers `search_jobs`, `get_job`, `check_job_link`, `search_companies`, `index_stats` and `get_coverage`.

```sh
uvx --from git+https://github.com/ltrix07/jobsweep-mcp jobsweep-mcp
```

Claude Desktop (`claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "jobsweep": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/ltrix07/jobsweep-mcp", "jobsweep-mcp"],
      "env": { "JOBSWEEP_API_KEY": "optional-free-key" }
    }
  }
}
```

Environment variables:

| Variable | Meaning |
|---|---|
| `JOBSWEEP_API_KEY` | Optional. Sent as `Authorization: Bearer`. Free key: https://jobsweep.works/api/key |
| `JOBSWEEP_BASE_URL` | Optional. Default `https://jobsweep.works` |

Without a key 50 requests a day are allowed per IP address. When the limit is reached the tool returns an error that points to the free key.

## Docker

```bash
docker build -t jobsweep-mcp .
docker run -i --rm -e JOBSWEEP_API_KEY jobsweep-mcp
```

The image runs the stdio server above; it needs no network access to start.

## Development

```bash
uv run --with pytest --with . pytest
```

## Glama

JobSweep is listed on Glama: https://glama.ai/mcp/connectors/works.jobsweep/jobsweep. There you can see the tools and try the server before adding it to your client.

## REST API

The same index is available over plain HTTP: https://jobsweep.works/api. The free tier works without a key.

## Support

support@jobsweep.works · https://jobsweep.works
