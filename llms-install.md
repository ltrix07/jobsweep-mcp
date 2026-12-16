# Installing the JobSweep MCP server

JobSweep is a hosted MCP server. There is nothing to build or run locally.

1. Add this server to the client's MCP settings:

   ```json
   {
     "mcpServers": {
       "jobsweep": {
         "type": "streamableHttp",
         "url": "https://jobsweep.works/mcp"
       }
     }
   }
   ```

   Clients that use a different key for remote servers: Gemini CLI uses `"httpUrl"`, VS Code uses `"type": "http"` under `"servers"`.

2. No API key is required: without one the server allows 50 calls a day and 10 a minute per IP address.
   If the user has a key (free by email at https://jobsweep.works/api/key), send it as the header
   `Authorization: Bearer <key>`, or append `?key=<key>` to the URL when the client cannot set headers.

3. Check the connection by calling the `index_stats` tool. It returns the number of open jobs and career sites.

Tools: `search_jobs`, `get_job`, `check_job_link`, `search_companies`, `list_filter_values`,
`get_coverage`, `index_stats`, `create_alert` (sends a confirmation email to the address the user gives;
call it only when the user asks for job alerts).
