#!/usr/bin/env bash
set -euo pipefail
REPO="Wsh7Ash/najm"
gh label create "good first issue" --repo "$REPO" --color "7057ff" --description "Approachable contribution" --force
gh label create "help wanted" --repo "$REPO" --color "008672" --description "Community assistance welcome" --force
gh label create "documentation" --repo "$REPO" --color "0075ca" --description "Documentation improvements" --force
gh label create "security" --repo "$REPO" --color "d73a4a" --description "Security/privacy work" --force
gh label create "roadmap" --repo "$REPO" --color "fbca04" --description "Planned capability" --force
gh issue create --repo "Wsh7Ash/najm" --title "KiCad hardware contribution guide" --label "roadmap" --body "Scope: implement KiCad hardware contribution guide for Najm. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/najm" --title "SatNOGS-compatible receive adapter" --label "roadmap" --body "Scope: implement SatNOGS-compatible receive adapter for Najm. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/najm" --title "cloud-mask algorithm experiment" --label "roadmap" --body "Scope: implement cloud-mask algorithm experiment for Najm. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/najm" --title "Arabic aerospace glossary" --label "roadmap" --body "Scope: implement Arabic aerospace glossary for Najm. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
gh issue create --repo "Wsh7Ash/najm" --title "flight-software interface ADR" --label "roadmap" --body "Scope: implement flight-software interface ADR for Najm. Acceptance criteria: tests, docs, safety/data constraints, and synthetic fixtures are included."
