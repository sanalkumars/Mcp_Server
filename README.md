


# MCP Server

A Python project for building a Model Context Protocol (MCP) server with [FastMCP](https://gofastmcp.com/).

## Overview

This repository provides the starting point for exposing tools, resources, and prompts to MCP-compatible AI applications. It uses FastMCP to simplify server configuration and built-in task support, while keeping the project lightweight and easy to extend.

The project is currently in its initial setup phase. It includes a Python virtual environment and a minimal `main.py` entry point that prints a placeholder message.

## Project stack

- **Python:** 3.12 or later
- **MCP framework:** FastMCP 4.2.11 or later
- **Package management:** `uv`, with `pyproject.toml` and `uv.lock`
- **Platform:** Windows setup is included for PowerShell

## Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended) or `pip`

## Getting started

Clone the repository and open it in a terminal at the project root.

### Activate the virtual environment on Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

If a virtual environment is not already present, create and synchronize one with `uv`:

```powershell
uv sync
```

### Run the application

```powershell
python main.py
```

The current placeholder output is:

```text
Hello from mcp-server!
```

## Project structure

```text
.
|-- main.py          # Current application entry point
|-- pyproject.toml   # Project metadata and dependencies
|-- requirements.txt # FastMCP dependency
|-- uv.lock          # Locked dependency versions
`-- README.md        # Project documentation
```

## Development

Add FastMCP tools, resources, or prompts to `main.py` as the server implementation grows. Run the server or application entry point locally while testing MCP clients and integrations.

Keep the dependency versions in `pyproject.toml`, `requirements.txt`, and `uv.lock` consistent when changing project dependencies.


