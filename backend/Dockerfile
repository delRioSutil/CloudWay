
FROM python:3.12-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:0.13.15 /uv /uvx /bin/

# Set working directory
WORKDIR /app

# Configure Python environment
ENV UV_NO_DEV=1 \
    UV_PYTHON_DOWNLOADS=0 \
    PATH="/app/.venv/bin:$PATH"

# Copy dependencies
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --locked --no-install-project

# Copy backend source code
COPY ./app ./app

# Expose FastAPI port
EXPOSE 8000

# Start FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
