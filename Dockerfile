# Basic docker image designated by the course
FROM astral/uv:python3.12-bookworm

# Create working directory
WORKDIR /app

# Copy dependency files
COPY pyproject.toml .

# Install dependencies and run the script
RUN uv venv
RUN uv sync
CMD ["uv", "run", "python", "utils/eda_2019.py"]

# Copy the rest of the application code
COPY . .