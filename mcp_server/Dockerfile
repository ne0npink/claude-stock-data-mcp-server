#Dockerfile for MCP Server
FROM astral/uv:python3.12-bookworm
WORKDIR /app/src

#Copy MCP server dependency file
COPY pyproject.toml .

ENV PYTHONUNBUFFERED=1

#Install SQLite
RUN apt-get update && apt-get install -y sqlite3

#Create virtual environment
RUN uv venv
RUN uv sync

#Default command to run server
CMD ["python", "server.py"]