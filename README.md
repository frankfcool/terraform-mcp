# Terraform MCP Server

FastMCP 2.x server that exposes Terraform workflow execution and rich Terraform/AWS guidance. Managed with uv, targeting Python 3.13.

## What’s included

- **Tool**
  - `execute_terraform_command(command, working_directory, variables?, aws_region?, strip_ansi=true)`
    - Commands: `init | plan | validate | apply | destroy`
    - Returns a typed result (`TerraformExecutionResult`) with stdout/stderr/status

- **Resources (read‑only)**
  - `terraform://workflow_guide` – Terraform development workflow (markdown)
  - `terraform://aws_best_practices` – AWS Well‑Architected Terraform best practices (markdown)
  - `terraform://aws_provider_resources_listing` – Categorized AWS provider resources and data sources (markdown)
  - `terraform://awscc_provider_resources_listing` – Categorized AWSCC provider resources and data sources (markdown)

## Requirements

- Python 3.13+
- uv (`https://docs.astral.sh/uv/`)
- Terraform CLI on PATH (for tool execution)

## Install

```bash
# From repo root
uv sync
```

## Run (HTTP transport)

The server is configured to run over HTTP on `127.0.0.1:8000/mcp`.

```bash
uv run python src/terraform_mcp_server.py
```

- Host: `127.0.0.1`
- Port: `8000`
- Path: `/mcp`

If your client requires stdio transport, change `main()` in `src/terraform_mcp_server.py` to `mcp.run()`.

## VS Code (MCP) configuration

If your MCP client supports HTTP transport, use this in VS Code settings.json (or workspace `.vscode/settings.json`). Some clients still expect stdio; see the note above if connection fails.

```json
{
  "servers": {
    "terraform-mcp": {
      "command": "uv",
      "args": ["run", "python", "src/terraform_mcp_server.py"],
      "cwd": "/Users/fengfrank/Documents/code/terraform-mcp",
      "env": {
        "PYTHONPATH": "src"
      }
    }
  }
}
```

## Using the tool (examples)

- Initialize in a directory:
```json
{
  "name": "execute_terraform_command",
  "arguments": {
    "command": "init",
    "working_directory": "./infra"
  }
}
```

- Plan with variables and region:
```json
{
  "name": "execute_terraform_command",
  "arguments": {
    "command": "plan",
    "working_directory": "./infra",
    "variables": {"env": "prod"},
    "aws_region": "us-east-1"
  }
}
```

## Using the resources

- Read any resource via MCP `resources/read` call with its URI, e.g.:
```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "resources/read",
  "params": {"uri": "terraform://aws_provider_resources_listing"}
}
```

URIs available:
- `terraform://workflow_guide`
- `terraform://aws_best_practices`
- `terraform://aws_provider_resources_listing`
- `terraform://awscc_provider_resources_listing`

## Project layout

```
terraform-mcp/
├── src/
│   ├── __init__.py
│   ├── terraform_mcp_server.py
│   ├── terraform_aws_provider_resources_listing.py
│   ├── execute_terraform_command.py           # impl used by the tool
│   ├── models.py                              # pydantic models
│   └── static/
│       ├── aws_terraform_best_practices.md
│       └── aws_provider_resources.md
├── vscode_mcp_config.json
├── pyproject.toml
├── uv.lock
├── .python-version
├── LICENSE
└── README.md
```

## Notes

- Best practices and workflow content are embedded/served from the `static/` folder.
- Provider listings are served as markdown for fast, offline access.
- The tool execution delegates to `execute_terraform_command_impl` for robust command handling.

## License

Apache 2.0. See `LICENSE`.