# opencode-docker

Dockerized setup to make it easy for my friends to access my locally hosted GPU inference endpoint with a builtin web search agent. Works with any OpenAI-compatible endpoint.

## Prerequisites

Install docker

```bash
sudo apt install docker-io
sudo apt install docker-compose
```

Then copy `.env.example` to `.env` and fill in your API details to get started.

## Quick Start

```bash
# First-time setup: install and configure the opencode alias
./install.sh

# Source your shell config or restart your terminal
source ~/.bashrc  # or source ~/.zshrc

# Run opencode
opencode [arguments...]
```

## Rebuild

To pull latest changes and rebuild the image:

```bash
./install.sh
```
