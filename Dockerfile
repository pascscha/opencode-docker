FROM debian:trixie-slim

# Install system dependencies (stable layer - rarely changes)
RUN apt-get update && apt-get install -y \
    curl \
    unzip \
    python3 \
    python3-pip \
    sudo \
    fonts-liberation \
    fonts-dejavu-core \
    fonts-noto-color-emoji \
    imagemagick \
    ffmpeg \
    poppler-utils \
    libimage-exiftool-perl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Set pip default to allow system-wide installs
RUN pip3 config set global.break-system-packages true

# Create non-root user with uid 1000 and passwordless sudo
RUN useradd -m -u 1000 -s /bin/bash user \
    && echo "user ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/user

# Copy and install Python packages (changes less often than config)
COPY opencode-config/custom_tools/requirements.txt /tmp/requirements.txt
RUN pip3 install --no-cache-dir -r /tmp/requirements.txt

# Switch to user for user-level installations
USER user

# Install playwright browsers
RUN playwright install --with-deps chromium

# Install opencode
RUN curl -fsSL https://opencode.ai/install | bash

# Create directory structure
RUN mkdir -p ~/scratch ~/persist ~/.local/share/opencode

# Set home, PATH, and working directory
ENV HOME=/home/user
ENV PATH="/home/user/.opencode/bin:$PATH"
WORKDIR /home/user

ENTRYPOINT ["/home/user/.opencode/bin/opencode"]
CMD []