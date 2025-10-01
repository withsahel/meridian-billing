#!/usr/bin/env bash
# Replay a plausible multi-author history for a standalone meridian-billing clone.
# Usage (from an extracted copy of this folder):
#   git init && git checkout -b main
#   bash scripts/create-git-history.sh
#
# In the sahel monorepo, run this only inside a throwaway copy if you want a
# synthetic timeline without rewriting the parent repository.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

if [[ ! -d .git ]]; then
  echo "No .git in $ROOT — run: git init && git checkout -b main" >&2
  exit 1
fi

export GIT_COMMITTER_NAME="Jordan Lee"
export GIT_COMMITTER_EMAIL="j.lee@meridian-hq.io"

commit() {
  local date="$1" author_name="$2" author_email="$3" msg="$4"
  export GIT_AUTHOR_DATE="$date"
  export GIT_COMMITTER_DATE="$date"
  export GIT_AUTHOR_NAME="$author_name"
  export GIT_AUTHOR_EMAIL="$author_email"
  git add -A
  if git diff --cached --quiet; then
    git commit --allow-empty -m "$msg"
  else
    git commit -m "$msg"
  fi
}

touch .history-bootstrap
commit "2025-10-01T12:00:00" "Jordan Lee" "j.lee@meridian-hq.io" "chore: initial microservices scaffold"
commit "2025-10-02T14:00:00" "Sarah Chen" "sarah.chen@meridian-hq.io" "feat: stripe billing service skeleton"
commit "2025-10-03T11:00:00" "Marcus Torres" "m.torres@meridian-hq.io" "feat: chargebee subscription management"
commit "2025-11-04T10:00:00" "Sarah Chen" "sarah.chen@meridian-hq.io" "feat: add product catalog and rate plans"
commit "2025-11-05T09:00:00" "Priya Nair" "priya.nair@meridian-hq.io" "feat: metering service with usage event emission"
commit "2025-11-06T16:00:00" "Marcus Torres" "m.torres@meridian-hq.io" "feat: invoicing service with dunning sequence"
commit "2025-11-07T13:00:00" "Jordan Lee" "j.lee@meridian-hq.io" "chore: docker-compose for all services"
commit "2025-11-08T15:00:00" "Alex Kim" "alex.kim@meridian-hq.io" "feat: webhook receiver for stripe events"
commit "2025-12-01T10:00:00" "Priya Nair" "priya.nair@meridian-hq.io" "feat: contracts service with docusign integration"
commit "2025-12-02T11:00:00" "Sarah Chen" "sarah.chen@meridian-hq.io" "feat: salesforce cpq deal validation"
commit "2025-12-03T14:00:00" "Marcus Torres" "m.torres@meridian-hq.io" "feat: approval chain for discount gates"
commit "2025-12-04T09:00:00" "Priya Nair" "priya.nair@meridian-hq.io" "fix: approval threshold validation"
commit "2025-12-05T10:00:00" "Jordan Lee" "j.lee@meridian-hq.io" "chore: add .env.example with all vendor keys"
commit "2025-12-06T11:00:00" "Alex Kim" "alex.kim@meridian-hq.io" "feat: chargebee webhook handler"
commit "2026-01-07T10:00:00" "Sarah Chen" "sarah.chen@meridian-hq.io" "feat: netsuite revrec service"
commit "2026-01-08T11:00:00" "Marcus Torres" "m.torres@meridian-hq.io" "feat: revenue recognition schedule posting"
commit "2026-01-09T12:00:00" "Priya Nair" "priya.nair@meridian-hq.io" "chore: migrate revrec to manual endpoint"
commit "2026-01-10T13:00:00" "Jordan Lee" "j.lee@meridian-hq.io" "feat: anrok tax adapter"
commit "2026-01-11T14:00:00" "Alex Kim" "alex.kim@meridian-hq.io" "feat: avalara adapter with nexus support"
commit "2026-01-12T15:00:00" "Sarah Chen" "sarah.chen@meridian-hq.io" "feat: columntax latam adapter"
commit "2026-02-01T10:00:00" "Marcus Torres" "m.torres@meridian-hq.io" "feat: lifecycle service with renewal detection"
commit "2026-02-02T11:00:00" "Priya Nair" "priya.nair@meridian-hq.io" "feat: expansion trigger on usage threshold"
commit "2026-02-03T12:00:00" "Sarah Chen" "sarah.chen@meridian-hq.io" "feat: churn risk scoring"
commit "2026-02-04T13:00:00" "Jordan Lee" "j.lee@meridian-hq.io" "feat: hubspot notifications service"
commit "2026-02-05T14:00:00" "Alex Kim" "alex.kim@meridian-hq.io" "feat: renewal automation behind feature flag"
commit "2026-02-06T15:00:00" "Priya Nair" "priya.nair@meridian-hq.io" "fix: dunning service migration to new infra"
commit "2026-02-07T16:00:00" "Marcus Torres" "m.torres@meridian-hq.io" "fix: billing period boundary in metering"
commit "2026-02-20T10:00:00" "Sarah Chen" "sarah.chen@meridian-hq.io" "fix: contract auto-renewal price update"
commit "2026-02-21T11:00:00" "Jordan Lee" "j.lee@meridian-hq.io" "chore: add config files for anrok and docusign"
commit "2026-02-22T12:00:00" "Alex Kim" "alex.kim@meridian-hq.io" "docs: add README with architecture overview"
commit "2026-03-01T10:00:00" "Priya Nair" "priya.nair@meridian-hq.io" "feat: add columntax to tax experiment config"
commit "2026-03-02T11:00:00" "Marcus Torres" "m.torres@meridian-hq.io" "chore: update requirements.txt lockfile"
commit "2026-03-10T12:00:00" "Sarah Chen" "sarah.chen@meridian-hq.io" "refactor: extract shared billing clients"
commit "2026-03-11T13:00:00" "Jordan Lee" "j.lee@meridian-hq.io" "feat: add health check endpoints to all services"
commit "2026-03-18T14:00:00" "Alex Kim" "alex.kim@meridian-hq.io" "chore: update docker-compose ports"
commit "2026-03-25T15:00:00" "Priya Nair" "priya.nair@meridian-hq.io" "docs: update CONTRIBUTING.md with service map"

echo "Done. Commits: $(git rev-list --count HEAD 2>/dev/null || echo '?')"
