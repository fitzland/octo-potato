#!/bin/bash
set -euo pipefail

cd -- "$(dirname -- "$0")"
branch=$(git symbolic-ref --quiet --short HEAD) || {
    echo "Check out a branch before running up.sh." >&2
    exit 1
}

# Never create a merge commit or stage files after a failed update.
git pull --ff-only origin "$branch"
git status --short

if [[ -n $(git status --porcelain) ]]; then
    read -r -p "Commit message for all changes: " message
    if [[ -z ${message//[[:space:]]/} ]]; then
        echo "Empty commit message. Stopping before staging changes." >&2
        exit 1
    fi
    git add --all .
    git commit -m "$message"
fi

# A rerun after a rejected push may have no new changes to commit.
git push --set-upstream origin "HEAD:refs/heads/$branch"
printf 'Pushed %s to origin.\n' "$branch"
