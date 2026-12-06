#!/usr/bin/env bash
# PostToolUse guard. Reads the hook payload on stdin, inspects the source file that was
# just written, and reports ban-list violations back to the model.
#
# exit 2          -> hard violation; stderr is fed back to the model as an error to fix
# exit 0 + stdout -> advisory note added to the model's context
# exit 0, silent  -> clean
#
# What blocks is decided by one question only: can a grep be wrong about it? A raw colour
# literal cannot be anything else; a discarded error might be a documented fallback. So the
# blocking set is not the set of invariants — several invariants are advisory here because
# no grep can judge them, and advisory does not mean optional: the checklist and the review
# still cover them. The ban list is the authority; this script is a cheap subset of it.
#
# Hard checks look only at lines this change added, so editing a legacy file that already
# contains a force cast is possible; advisories look at the whole file.
#
# Per-project configuration: .ios-layout-kit.conf, with the Claude path as fallback
#   LINE_LIMIT=500
#   RAW_STYLE_DIRS="<token layer dirs>"      # raw colour/font values are legal there
#   SKIP_PATHS="Generated Tests build"        # matched as whole path components
#   RAW_COLOR_CTORS="ExampleColor"         # project-specific raw-colour constructors
#   EXEMPT_FILES="DebugMenu.swift"            # individual files never checked
#   EXEMPT_LINES="dequeueTyped makeAttributed"  # lines matching these are never blocked
#
# Until RAW_STYLE_DIRS is set the colour and typography checks stay advisory, otherwise
# the guard would block the project's own token layer on the day it is installed.
set -uo pipefail

payload=$(cat)

extract() { # $1 = dotted json path
  if command -v jq >/dev/null 2>&1; then
    printf '%s' "$payload" | jq -r ".${1} // empty" 2>/dev/null
  else
    # No jq: pull the value with sed. Keep the whole payload on one line so a comma
    # inside a path cannot truncate it.
    printf '%s' "$payload" |
      tr '\n' ' ' |
      sed -n "s/.*\"${1##*.}\"[[:space:]]*:[[:space:]]*\"\([^\"]*\)\".*/\1/p" | head -1
  fi
}

file=$(extract 'tool_input.file_path')
[ -n "$file" ] || exit 0
case "$file" in *.swift) ;; *) exit 0 ;; esac
[ -f "$file" ] || exit 0
# Version-control queries below need an absolute path: `git -C <dir>` resolves its pathspec
# against <dir>, not against the shell's working directory.
case "$file" in /*) file_abs=$file ;; *) file_abs="$PWD/$file" ;; esac

LINE_LIMIT=500
RAW_STYLE_DIRS=""
SKIP_PATHS="Generated Tests build DerivedData Pods Carthage ThirdParty vendor node_modules"
RAW_COLOR_CTORS=""
EXEMPT_FILES=""
EXEMPT_LINES=""
project_dir="${IOS_LAYOUT_KIT_PROJECT_DIR:-${CLAUDE_PROJECT_DIR:-.}}"
conf="${IOS_LAYOUT_KIT_CONFIG:-$project_dir/.ios-layout-kit.conf}"
if [ -z "${IOS_LAYOUT_KIT_CONFIG:-}" ] && [ ! -f "$conf" ]; then
  conf="$project_dir/.claude/ios-layout-kit.conf"
fi
# shellcheck source=/dev/null
[ -f "$conf" ] && . "$conf"

# Match source-relative paths so the checkout's parent name cannot exempt all files.
case "$file_abs" in
  "$project_dir"/*) scan_path=${file_abs#"$project_dir"/} ;;
  *) scan_path=$file ;;
esac

# Skip by whole path component, never by substring: a checkout inside a directory called
# "build" must not silently disable the guard for the entire repository.
for skip in $SKIP_PATHS; do
  case "/$scan_path/" in */"$skip"/*) exit 0 ;; esac
done
for exempt in $EXEMPT_FILES; do
  case "$file" in *"$exempt") exit 0 ;; esac
done

# Adapter-owned temporary receipt: distinguishes inspected files from skipped paths.
if [ -n "${IOS_LAYOUT_KIT_INSPECTED_FILE:-}" ]; then
  : > "$IOS_LAYOUT_KIT_INSPECTED_FILE"
fi

# Tell the Stop hook that this session touched source files.
# Codex and manual scans own their reporting state separately.
if [ "${IOS_LAYOUT_KIT_SKIP_MARKER:-0}" != 1 ]; then
  session=$(extract 'session_id')
  mkdir -p "$project_dir/.claude" 2>/dev/null
  : > "$project_dir/.claude/.layout-touched-${session:-unknown}" 2>/dev/null || true
fi

# -1 = token layer, exempt entirely; 0 = unconfigured, advise only; 1 = enforce
style_severity=1
[ -z "$RAW_STYLE_DIRS" ] && style_severity=0
for dir in $RAW_STYLE_DIRS; do
  # Whole path component, like SKIP_PATHS: a value of "UI" must not exempt "GuideUI".
  case "/$scan_path/" in */"$dir"/*) style_severity=-1 ;; esac
done

# Mask comments and string contents while keeping executable interpolations and lines.
# Unknown compilation conditions remain advisory, rather than being guessed active/inactive.
scanner_root="${PLUGIN_ROOT:-${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}}"
scanned=$(python3 "$scanner_root/hooks/swift-scan-source.py" "$file") || exit 1
uncertain=$(printf '%s' "$scanned" | sed -n 's/^?//p')
code=$(printf '%s' "$scanned" | sed 's/^?//')

# Line numbers this change added, per version control. An untracked or unversioned file
# counts as entirely added; when the diff cannot be read, fall back to the whole file so a
# violation is never missed silently.
added_set=$(
  d=$(dirname "$file_abs")
  if git -C "$d" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    if git -C "$d" ls-files --error-unmatch -- "$file_abs" >/dev/null 2>&1; then
      # The selected baseline -> working tree uses the coordinates of the scanned source.
      # Combining HEAD -> index and index -> working tree can use stale line numbers.
      patch=$(git -C "$d" diff -U0 --no-color "${IOS_LAYOUT_KIT_DIFF_BASE:-HEAD}" -- "$file_abs" 2>/dev/null) || {
        echo ALL
        exit 0
      }
      printf '%s\n' "$patch" |
      awk '
        /^@@/ { split($3, a, ","); start = a[1]; sub(/^\+/, "", start)
                count = (a[2] == "" ? 1 : a[2]); n = start; left = count; next }
        /^\+/ && left > 0 { print n; n++; left-- }
        END { if (!start) print "NONE" }'
    else echo ALL; fi
  else echo ALL; fi
)
# Empty output would mean "read the diff, nothing was added" — awk emits NONE for that, so a
# truly empty value can only come from git failing, and that falls back to the whole file.
[ -z "$added_set" ] && added_set=ALL

# code restricted to added lines; identical to code when the whole file is new
if [ "$added_set" = ALL ]; then
  newcode=$code
elif [ "$added_set" = NONE ]; then
  newcode=""
else
  # macOS awk rejects literal newlines in -v arguments; pass a comma-delimited set.
  added_csv=$(printf '%s' "$added_set" | tr '\n' ',')
  newcode=$(printf '%s' "$code" | awk -v set="$added_csv" '
    BEGIN { n = split(set, a, ","); for (i = 1; i <= n; i++) keep[a[i]] = 1 }
    { split($0, f, ":"); if (f[1] in keep) print }')
fi

# Separate uncertain added lines from definite release-oriented code.
uncertain_numbers=$(printf '%s' "$uncertain" | cut -d: -f1 | tr '\n' ',')
uncertainnew=$(printf '%s' "$newcode" | awk -v set="$uncertain_numbers" '
  BEGIN { n=split(set,a,","); for(i=1;i<=n;i++) keep[a[i]]=1 }
  { split($0,f,":"); if(f[1] in keep) print }')
newcode=$(printf '%s' "$newcode" | awk -v set="$uncertain_numbers" '
  BEGIN { n=split(set,a,","); for(i=1;i<=n;i++) keep[a[i]]=1 }
  { split($0,f,":"); if(!(f[1] in keep)) print }')

hard=""
soft=""
has() { printf '%s' "$code" | grep -qE "$1" 2>/dev/null; }
hasnew() { printf '%s' "$newcode" | grep -qE "$1" 2>/dev/null; }
quote() { printf '%s' "$code" | grep -E "$1" 2>/dev/null | head -3 | sed 's/^/      /'; }
quotenew() { printf '%s' "$newcode" | grep -E "$1" 2>/dev/null | head -3 | sed 's/^/      /'; }
exempt_re=""
for pat in $EXEMPT_LINES; do
  exempt_re="${exempt_re:+$exempt_re|}${pat}"
done
# Drop project-exempted idioms from the stream the hard checks read.
if [ -n "$exempt_re" ]; then
  newcode=$(printf '%s' "$newcode" | grep -vE "$exempt_re" || true)
  uncertainnew=$(printf '%s' "$uncertainnew" | grep -vE "$exempt_re" || true)
fi

add() { # $1 = hard|soft, $2 = message, $3 = pattern
  local block
  if [ "$1" = hard ]; then
    if printf '%s' "$uncertainnew" | grep -qE "$3" 2>/dev/null; then
      soft="${soft}  - possible violation in an unresolved compilation branch: $2 verify the target's build conditions."$'\n'"$(printf '%s' "$uncertainnew" | grep -E "$3" | head -3 | sed 's/^/      /')"$'\n'
    fi
    hasnew "$3" || return 0
    hard="${hard}  - $2"$'\n'"$(quotenew "$3")"$'\n'
  else
    soft="${soft}  - $2"$'\n'"$(quote "$3")"$'\n'
  fi
}

# --- C22 / C23: styling literals outside the token layer -------------------------
if [ "$style_severity" -ge 0 ]; then
  sev=hard; [ "$style_severity" -eq 0 ] && sev=soft

  colour_re='(Color|UIColor|NSColor)\(\s*(hex|red|white|displayP3|_ hex)|#colorLiteral|(Color|UIColor)\.(system[A-Z][A-Za-z]*|white|black|red|blue|green|gray|grey|orange|yellow|pink|purple|brown|cyan|mint|teal|indigo)\b|\.(foregroundColor|foregroundStyle|background|backgroundColor|tint|tintColor|fill|stroke|shadow|borderColor)\(\s*(Color|UIColor)?\.(red|blue|green|gray|grey|black|white|orange|yellow|pink|purple|brown|cyan|mint|teal|indigo)\b'
  for ctor in $RAW_COLOR_CTORS; do
    ctor=${ctor%%(*}                      # accept both "Name" and "Name(" in the config
    [ -n "$ctor" ] && colour_re="${colour_re}|${ctor}\("
  done
  has "$colour_re" && add "$sev" "raw colour value outside the token layer (C22) — use the project's semantic style:" "$colour_re"

  font_re='\.font\(\s*\.system|\.fontWeight\(|(UIFont|NSFont)\.(system|boldSystem|italicSystem|monospacedSystem)'
  has "$font_re" && add "$sev" "system font API (C23) — use the project's typography entry:" "$font_re"

  soft_font_re='\.font\(\s*\.custom|\.bold\(\)|\.italic\(\)'
  has "$soft_font_re" && add soft "possible ad-hoc font override (C23) — if this is a view, use the project's typography entry:" "$soft_font_re"
fi

# --- E40: force operations -------------------------------------------------------
add hard "force try (E40):" 'try!'
# A force cast to a generic or reused-cell type is the platform's own idiom, not a defect.
# Platform idioms where the cast carries no risk the author can remove: a cast to a generic
# type parameter, cell reuse, and variadic bridging. Plus whatever the project exempts by line.
cast_exempt='dequeueReusable|dequeue[A-Za-z]*Cell|as!\s+(Self|T|U|V)\b|as!\s+[A-Za-z_][A-Za-z0-9_]*<|CVarArg'
for pat in $EXEMPT_LINES; do cast_exempt="${cast_exempt}|${pat}"; done
force_cast=$(printf '%s' "$newcode" | grep -E '\bas!\s' 2>/dev/null |
             grep -vE "$cast_exempt" || true)
if [ -n "$force_cast" ]; then
  hard="${hard}  - force cast (E40):"$'\n'"$(printf '%s' "$force_cast" | head -3 | sed 's/^/      /')"$'\n'
fi

uncertain_cast=$(printf '%s' "$uncertainnew" | grep -E '\bas!\s' 2>/dev/null |
                 grep -vE "$cast_exempt" || true)
if [ -n "$uncertain_cast" ]; then
  soft="${soft}  - possible force cast (E40) in an unresolved compilation branch — verify target conditions:"$'\n'"$(printf '%s' "$uncertain_cast" | head -3 | sed 's/^/      /')"$'\n'
fi

# --- E41: debug leftovers -------------------------------------------------------
print_re='(^[0-9]+:[[:space:]]*|[[:space:]{(])(print|debugPrint|dump|NSLog)\('
add hard "debug printing outside a debug-only branch (E41):" "$print_re"

marker_re='(TODO|FIXME|XXX|HACK)\b'
if grep -qE "(//|/\*+)[[:space:]]*$marker_re" "$file" 2>/dev/null; then
  soft="${soft}  - marker comment (E41) — allowed only when it names a concrete next task:"$'\n'"$(grep -nE "(//|/\*+)[[:space:]]*$marker_re" "$file" | head -3 | sed 's/^/      /')"$'\n'
fi

# --- E42: lint suppression ------------------------------------------------------
# A blanket disable is a defect anywhere; a targeted one is how base classes are written.
if hasnew 'swiftlint:disable[[:space:]]+all'; then
  hard="${hard}  - blanket lint suppression (E42):"$'\n'"$(quotenew 'swiftlint:disable[[:space:]]+all')"$'\n'
elif grep -qE 'swiftlint:disable' "$file" 2>/dev/null; then
  soft="${soft}  - lint suppression (E42) — legitimate only with a stated reason; never to make code compile:"$'\n'"$(grep -nE 'swiftlint:disable' "$file" | head -3 | sed 's/^/      /')"$'\n'
fi

# --- advisories -----------------------------------------------------------------
string_re='(Text|Label)\(\s*"[^"]+"|(navigationTitle|navigationBarTitle|accessibilityLabel|title)\(\s*"[^"]+"'
has "$string_re" && add soft "possible hardcoded user-visible string (C24) — if it is copy, take it from the project's string source:" "$string_re"

asset_re='(UIImage|Image|NSImage)\(\s*(named:\s*)?"[^"]+"'
has "$asset_re" && add soft "image referenced by raw string (C25) — use the generated accessor:" "$asset_re"

theme_re='(colorScheme|userInterfaceStyle)\s*==|@Environment\(\\\.colorScheme'
has "$theme_re" && add soft "appearance branch (C26) — semantic styles resolve appearance; asset choice is the only exemption:" "$theme_re"

has 'try\?' && add soft "discarded error (B14) — confirm the fallback is deliberate and documented:" 'try\?'

state_re='(additionalState|pageState|screenState)\s*='
has "$state_re" && add soft "page state assigned directly (B16) — change it only through the methods the project's page-state mechanism exposes:" "$state_re"

dispatch_re='DispatchQueue\.main\.(async|sync)'
has "$dispatch_re" && add soft "legacy main-queue hop (E49) — use the project's hop to the main actor:" "$dispatch_re"

if printf '%s' "$code" | grep -qE 'default:' 2>/dev/null; then
  soft="${soft}  - catch-all case (E48) — enumerate the cases of a project-owned enum, or mark the omission deliberate:"$'\n'"$(quote 'default:')"$'\n'
fi

if grep -nE '^[[:space:]]*//' "$file" 2>/dev/null | grep -q '[^ -~]'; then
  soft="${soft}  - non-ASCII characters in a comment (E53) — comments and identifiers stay in the project's code language:"$'\n'"$(grep -nE '^[[:space:]]*//' "$file" | grep '[^ -~]' | head -2 | sed 's/^/      /')"$'\n'
fi

lines=$(wc -l < "$file" | tr -d ' ')
if [ "$lines" -gt "$LINE_LIMIT" ]; then
  soft="${soft}  - file is $lines lines, over the configured limit of ${LINE_LIMIT} — extract a subview or an extension."$'\n'
fi
if has '^[0-9]+:[[:space:]]*(public |internal |private |fileprivate |open )*class ' &&
   ! has '^[0-9]+:[[:space:]]*(public |internal |private |fileprivate |open )*final class '; then
  soft="${soft}  - non-final class — mark it final unless it is a base class the project subclasses."$'\n'
fi
if [ "$style_severity" -eq 0 ]; then
  soft="${soft}  - unconfigured: copy templates/ios-layout-kit.conf.example to .ios-layout-kit.conf and set RAW_STYLE_DIRS, so the token layer is exempt and styling violations start blocking."$'\n'
fi

if [ -n "$hard" ]; then
  {
    echo "ios-layout-kit: ban-list violations in $file"
    printf '%s' "$hard"
    echo "Fix these before continuing. Ban list: ${PLUGIN_ROOT:-${CLAUDE_PLUGIN_ROOT:-.}}/rules/anti-patterns.md"
  } >&2
  exit 2
fi

if [ -n "$soft" ]; then
  echo "ios-layout-kit notes for $file (advisory, not blocking):"
  printf '%s' "$soft"
fi
exit 0
