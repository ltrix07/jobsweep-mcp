# JobSweep MCP server

Search 3.6 million open jobs from 100,000+ company career sites from your AI assistant. Duplicate postings are merged into one job, every result links to the original posting, and a job closes only when its source stops listing it.

- Endpoint: `https://jobsweep.works/mcp` (MCP over streamable HTTP)
- No account needed: 50 requests a day and 10 a minute per IP address. Calls that fail are not counted.
- A free API key by email gives 200 requests a day: https://jobsweep.works/api/key
- Paid plans for more: https://jobsweep.works/pricing
- Registry name: `works.jobsweep/jobsweep` in the [official MCP Registry](https://registry.modelcontextprotocol.io)

This repository holds connection configs and example prompts. The server itself is hosted by JobSweep; its code is not here.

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
- "Is this job link still open? <paste a link>"
- "Which companies hiring nurses in Berlin have the most open jobs?"
- "Send me a daily email with new remote data engineering jobs in Canada."

More prompts: [examples/prompts.md](examples/prompts.md).

## Cursor plugin

This repository is also a Cursor plugin: `.cursor-plugin/plugin.json` adds the JobSweep MCP server (`mcp.json`) and a `job-search` skill that tells the agent which tool to call.

## Docker

For clients that only run local stdio servers, the `Dockerfile` builds a small bridge to the hosted server:

```bash
docker build -t jobsweep-mcp .
docker run -i --rm jobsweep-mcp
```

## Glama

JobSweep is listed on Glama: https://glama.ai/mcp/connectors/works.jobsweep/job-sweep. There you can see the tools and try the server before adding it to your client.

## REST API

The same index is available over plain HTTP: https://jobsweep.works/api. The free tier works without a key.

## Support

support@jobsweep.works · https://jobsweep.works
