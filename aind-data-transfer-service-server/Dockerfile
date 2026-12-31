FROM python:3.11-slim
COPY --from=ghcr.io/astral-sh/uv:0.13 /uv /bin/uv
WORKDIR /app

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    UV_PROJECT_ENVIRONMENT=/app/.venv

# Install dependencies first so they're cached when only the source changes
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --extra server --no-install-project --no-cache

COPY src ./src
COPY README.md ./
RUN uv sync --frozen --no-dev --extra server --no-editable --no-cache

ENV PATH="/app/.venv/bin:$PATH"

CMD ["uvicorn", "aind_data_transfer_service_server.server:app", "--host", "0.0.0.0", "--port", "5000"]
