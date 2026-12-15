# Stdio bridge to the hosted JobSweep MCP server at https://jobsweep.works/mcp.
# Clients that support remote servers do not need it: see README.md.
FROM node:22-alpine
RUN npm install -g mcp-remote@0.18.3
USER node
ENTRYPOINT ["mcp-remote", "https://jobsweep.works/mcp"]
