"""MCP Server implementation for Stock Project API using FastMCP.

This module provides an MCP server that exposes all tools defined in tools.py.
"""

import logging

# Import the mcp instance with tools already registered
from tools import mcp

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    # Run MCP server in HTTP/SSE mode on the Docker port
    logger.info("Starting Stock MCP Server (HTTP/SSE mode) on port 5050")
    mcp.run(transport="sse", host="0.0.0.0", port=5050)
