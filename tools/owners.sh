#!/usr/bin/env bash
# A pull request changes only packs, and only new ones or those its author added first.
# Reads REPO, OWNER, NUMBER, AUTHOR and the folder base/ from the workflow.
set -euo pipefail

[ "$AUTHOR" = "$OWNER" ] && { echo "ok: opened by the owner of the library"; exit 0; }

files=$(gh api --paginate "repos/$REPO/pulls/$NUMBER/files" --jq '.[] | .filename, (.previous_filename // empty)' | tr -d '\r')
bad=0
ids=""
while IFS= read -r file; do
  if [[ $file =~ ^packs/([a-z0-9-]+)/.+ ]]; then
    ids+="${BASH_REMATCH[1]}"$'\n'
  else
    echo "::error::$file is outside packs/<id>/. A pull request can only add or change packs."
    bad=1
  fi
done <<< "$files"

for id in $(sort -u <<< "$ids"); do
  [ -d "base/packs/$id" ] || continue
  # The oldest commit is the last one listed.
  first=$(gh api --paginate "repos/$REPO/commits?path=packs/$id&per_page=100" --jq '.[] | .author.login // ""' | tr -d '\r' | tail -n 1)
  if [ "$first" != "$AUTHOR" ]; then
    echo "::error::The pack $id was added by ${first:-someone else}. Choose another id, or ask them."
    bad=1
  fi
done
exit $bad
