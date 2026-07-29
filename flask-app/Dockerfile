# Basic docker image designated by the course
FROM astral/uv:python3.12-bookworm
WORKDIR /app/src

# Copy dependency files
COPY pyproject.toml .

# Sqlite Functionality
RUN apt-get update 
RUN apt-get install -y sqlite3
# Create a virtual environment and set the location to /app/.venv
RUN uv venv
RUN uv sync

ENV PYTHONUNBUFFERED=1
CMD ["/bin/bash"]