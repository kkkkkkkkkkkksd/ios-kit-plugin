#!/usr/bin/env bash
# Stop hook. If this session edited Swift files, do not let the turn end until the
# task checklist has been walked and reported.
#
# The marker is dropped by style-guard.sh on the first Swift edit; evidence of the
# checklist is looked for in the session transcript.
set -uo pipefail

payload=$(cat)

extract() {
  if command -v jq >/dev/null 2>&1; then
    printf '%s' "$payload" | jq -r ".${1} // empty" 2>/dev/null
  else
    printf '%s' "$payload" | tr ',' '\n' |
      sed -n "s/.*\"${1}\"[[:space:]]*:[[:space:]]*\"\?\([^\",}]*\)\"\?.*/\1/p" | head -1
  fi
}

# Never loop: if we already blocked once for this stop, let it through.
[ "$(extract 'stop_hook_active')" = "true" ] && exit 0

# Markers from sessions that ended without a report would otherwise pile up.
find "${CLAUDE_PROJECT_DIR:-.}/.claude" -maxdepth 1 -name '.layout-touched-*' -mtime +7 \
  -delete 2>/dev/null || true

session=$(extract 'session_id')
transcript=$(extract 'transcript_path')
marker="${CLAUDE_PROJECT_DIR:-.}/.claude/.layout-touched-${session:-unknown}"
[ -f "$marker" ] || exit 0

if [ -n "$transcript" ] && [ -f "$transcript" ]; then
  # Deliberately narrow: a passing mention of the word "checklist" is not evidence.
  if grep -qiE 'code review: (verified|incomplete)|layout-core\.md|checklist (result|passed|complete)|checklist:[^"]{0,80}(verified|incomplete|walked|passed)|verified:' "$transcript"; then
    rm -f "$marker"
    exit 0
  fi
fi

root="${CLAUDE_PLUGIN_ROOT:-.}"
cat >&2 <<MSG
Swift files were changed in this session but no checklist report was given.
Select applicable sections for the task and report what you
verified (not just "checked"), with unrun applicable gates and their reasons.
Group unrelated sections as outside scope; keep a small change's report concise:

  $root/checklists/layout-core.md   (scope guide and applicable sections)
  + create-screen.md | update-screen.md | add-component.md | bug-fix.md as applicable
  or $root/checklists/testing-core.md + create-unit-test.md | create-ui-test.md |
  create-snapshot-test.md for selected families; add update-test.md for diff adaptation

Run code-review for production changes. Finish with Layout checklist: verified/incomplete for UI,
Code review: verified/incomplete for a non-UI fix, or
Test checklist: verified/incomplete for tests; mixed tasks keep both reports.
MSG
exit 2
