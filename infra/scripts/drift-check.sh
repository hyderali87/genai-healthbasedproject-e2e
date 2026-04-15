#!/usr/bin/env bash
set -euo pipefail
terraform -chdir=../terraform/envs/dev plan -detailed-exitcode || true
