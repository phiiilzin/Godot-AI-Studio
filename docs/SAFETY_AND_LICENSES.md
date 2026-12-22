# Safety, security and licenses

## Dependency trust

- Prefer official releases and pinned commits/tags.
- Inspect install scripts before running them.
- Avoid piping remote scripts directly into a shell.
- Use isolated virtual environments or project-local installations where practical.
- Do not run external MCP servers with broad filesystem access unless that access is necessary.
- Keep MCP servers that edit the same project from running concurrently.
- Do not store tokens, API keys, credentials or private data in this repository.
- Review requested permissions and approval prompts before granting them.

## Asset and code provenance

For each external asset or code dependency, record its source, exact license, required attribution, redistribution terms and commercial-use limits. If provenance is missing, do not ship it.

Do not copy assets into a commercial game just because they are visible in a demo or repository. Verify the license of the exact file, not only the repository's top-level license.

## User control

Agents may inspect and propose freely within their task, but destructive file changes, migrations, purchases, uploads, public releases and irreversible Git operations require explicit user approval. Maintain checkpoints before broad changes.

## External service costs

Some tools may connect to hosted services or model providers. Treat such integrations as disabled until their cost, privacy policy and credential requirements have been reviewed and the user explicitly enables them.
