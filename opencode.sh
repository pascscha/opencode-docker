#!/usr/bin/env bash
set -euo pipefail

sudo docker-compose run --remove-orphans opencode "$@"
