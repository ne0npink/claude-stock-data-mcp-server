# Basic docker image designated by the course
FROM astral/uv:python3.12-bookworm

ENV PYTHONUNBUFFERED=1

# Create working directory
WORKDIR /app

# Copy dependency files
COPY pyproject.toml .

# Install dependencies and run the script
RUN uv venv
RUN uv sync

# Copy the rest of your app's source code
COPY . .

CMD ["/bin/bash"]