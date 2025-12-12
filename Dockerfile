FROM nvcr.io/nvidia/pytorch:24.05-py3

RUN apt update && apt install -y \
    # python3.12-venv \
    # python3-pip \
    ffmpeg \
    libsm6 \
    libxext6 \
    git-lfs \
    build-essential \
    cmake \
    pkg-config \
    libgoogle-perftools-dev

RUN git lfs install

# Build and install SentencePiece from source (for spm_encode CLI tool)
RUN cd /tmp && \
    git clone https://github.com/google/sentencepiece.git && \
    cd sentencepiece && \
    mkdir build && \
    cd build && \
    cmake .. && \
    make -j$(nproc) && \
    make install && \
    ldconfig && \
    rm -rf /tmp/sentencepiece

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY . .

ENV UV_SYSTEM_PYTHON=1

# Clone IndicNLP resources for text normalization
RUN git clone https://github.com/anoopkunchukuttan/indic_nlp_resources.git

# Set environment variable for IndicNLP resources
ENV INDIC_RESOURCES_PATH=/app/indic_nlp_resources

# Install requirements
RUN uv pip install -r inference/requirements.txt

# Install compatible Keras version for urduhack/tensorflow-addons compatibility
RUN uv pip install "keras<3" tf-keras