# Dockerfile de depart de TechShop.
# Il fonctionne. La question n'est pas "est-ce que ca marche ?"
# mais "qu'est-ce que cette image embarque ?"
FROM python:3.13

WORKDIR /app

COPY pyproject.toml uv.lock ./
RUN pip install --no-cache-dir uv && uv sync --frozen --no-dev

COPY src ./src

ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000

CMD ["uvicorn", "techshop.api:app", "--host", "0.0.0.0", "--port", "8000"]
