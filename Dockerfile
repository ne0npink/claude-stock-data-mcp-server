# Basic docker image designated by the course
FROM astral/uv:python3.12-bookworm

# # Switch to root to update and install tools
RUN apt-get update && apt-get install -y git

# Create working directory
WORKDIR /app

# Copy dependency files
COPY pyproject.toml .
COPY . .

# Resolve and install Python packages from pyproject/uv.lock
RUN uv venv
RUN uv sync
CMD ["uv", "run", "python", "utils/eda_2019.py"]