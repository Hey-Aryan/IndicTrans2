FROM nvcr.io/nvidia/pytorch:24.05-py3

RUN apt update && apt install -y \
    # python3.12-venv \
    # python3-pip \
    ffmpeg \
    libsm6 \
    libxext6 \
    git-lfs \
    build-essential

RUN git lfs install

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY . .

ENV UV_SYSTEM_PYTHON=1

# Install requirements
RUN uv pip install -r inference/requirements.txt