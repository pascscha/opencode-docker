#!/usr/bin/env bash
set -euo pipefail

echo "Pulling latest changes..."
git pull

echo "Rebuilding Docker image..."
sudo docker-compose build

if command -v opencode &>/dev/null; then
    echo "Warning: 'opencode' already installed at $(command -v opencode). Skipping alias setup."
    echo "Done."
    exit 0
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
OPENCODE_SCRIPT="$SCRIPT_DIR/opencode.sh"

SHELL_NAME="$(basename "$SHELL")"
case "$SHELL_NAME" in
    zsh) RC_FILE="$HOME/.zshrc" ;;
    bash) RC_FILE="$HOME/.bashrc" ;;
    *)
        echo "Unsupported shell: $SHELL_NAME. Only bash and zsh."
        exit 1
        ;;
esac

if grep -qs "alias opencode=" "$RC_FILE" 2>/dev/null; then
    echo "Alias 'opencode' already set in $RC_FILE"
else
    { echo; echo "# opencode-docker alias"; echo "alias opencode='$OPENCODE_SCRIPT'"; } >> "$RC_FILE"
    echo "Added 'opencode' alias to $RC_FILE"
    echo "Run 'source $RC_FILE' or restart your shell to activate it."
fi

echo "Done."
