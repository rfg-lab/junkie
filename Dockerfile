FROM jupyter/base-notebook:latest

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /home/jovyan/app
USER jovyan

COPY --chown=jovyan:users . /home/jovyan/app

RUN uv venv /home/jovyan/venv && \
    uv pip install -r pyproject.toml

ENV PATH="/home/jovyan/venv/bin:$PATH"