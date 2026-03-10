# Use a standard jupyter base image
FROM jupyter/base-notebook:latest

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /home/jovyan/app
RUN chown -R jovyan:users /home/jovyan/app
USER jovyan

# Copy your project files
COPY . ${HOME}

# Create a virtual environment and install dependencies using uv
RUN uv venv /opt/venv && \
    uv pip install -r pyproject.toml

# Ensure Jupyter uses the virtual environment
ENV PATH="/opt/venv/bin:$PATH"