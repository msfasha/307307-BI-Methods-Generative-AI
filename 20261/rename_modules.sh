#!/usr/bin/env bash
# Renames the governance module files to match their folders (Modules 7-11)
# and removes two stale duplicate Foundations decks.
#
#   cd 20261
#   bash rename_modules.sh            # dry run: only prints what would happen
#   bash rename_modules.sh --apply    # does it
#
# Uses "git mv" / "git rm" when a file is tracked, so git history follows the
# rename and anything can be restored with "git restore" / "git checkout".
set -euo pipefail
cd "$(dirname "$0")"
APPLY=0; [ "${1:-}" = "--apply" ] && APPLY=1
say() { printf '%s\n' "$*"; }
tracked() { git ls-files --error-unmatch -- "$1" >/dev/null 2>&1; }
GONE=$'\n'
mv_one() {  # old new
  if [ ! -e "$1" ]; then return 0; fi
  case "$GONE" in *$'\n'"$1"$'\n'*) return 0;; esac
  if [ -e "$2" ]; then say "SKIP (target exists): $2"; return 0; fi
  say "rename: $1  ->  $2"
  [ $APPLY -eq 1 ] || return 0
  if tracked "$1"; then git mv -- "$1" "$2"; else mv -- "$1" "$2"; fi
}
rm_one() {
  [ -e "$1" ] || return 0
  GONE="$GONE$1"$'\n'
  say "delete: $1"
  [ $APPLY -eq 1 ] || return 0
  if tracked "$1"; then git rm -q -f -- "$1"; else rm -- "$1"; fi
}
rename_prefix() {  # folder oldprefix newprefix
  local dir="$1" old="$2" new="$3" f b
  [ -d "$dir" ] || { say "MISSING folder: $dir"; return 0; }
  for f in "$dir"/"$old"_*; do
    [ -e "$f" ] || continue
    b=$(basename "$f")
    mv_one "$f" "$dir/${new}${b#"$old"}"
  done
}

F7="Module 7 - Foundations of AI Governance"
# Stale duplicates (checked by checksum, so nothing edited by hand is removed):
#   Module6_Foundations_slides.pptx  = copy of the lean deck (kept as ..._slides_light)
#   Module7_Foundations_slides_v2.pptx = copy of Module7_Foundations_slides.pptx
md5_of() { md5sum "$1" | cut -d' ' -f1; }
if [ -e "$F7/Module6_Foundations_slides.pptx" ] && [ "$(md5_of "$F7/Module6_Foundations_slides.pptx")" = "986af180aec3d175b42d35085eb347c0" ]; then
  rm_one "$F7/Module6_Foundations_slides.pptx"; rm_one "$F7/Module6_Foundations_slides.pdf"
else say "KEEP Module6_Foundations_slides.pptx (missing or changed since checked)"; fi
if [ -e "$F7/Module7_Foundations_slides_v2.pptx" ] && [ "$(md5_of "$F7/Module7_Foundations_slides_v2.pptx")" = "9dd77663afa47bef82a204854d91fcce" ]; then
  rm_one "$F7/Module7_Foundations_slides_v2.pptx"; rm_one "$F7/Module7_Foundations_slides_v2.pdf"
else say "KEEP Module7_Foundations_slides_v2.pptx (missing or changed since checked)"; fi

# Renames. Order matters only for Module7_* names, which are not touched here
# except Module7_Rules_Landscape (-> Module8) in its own folder.
rename_prefix "$F7"                                              Module6_Foundations            Module7_Foundations
rename_prefix "Module 8 - The Rules Landscape"                   Module7_Rules_Landscape        Module8_Rules_Landscape
rename_prefix "Module 9 - ISO 42001 and Governance Structure"    Module8_ISO42001_Structure     Module9_ISO42001_Structure
rename_prefix "Module 10 - AI Impact and Risk Assessment"        Module9_Impact_Risk            Module10_Impact_Risk
rename_prefix "Module 11 - Lifecycle, Incidents and Audit"       Module10_Lifecycle_Incidents_Audit Module11_Lifecycle_Incidents_Audit

[ $APPLY -eq 1 ] && say "Done." || say "Dry run only. Re-run with --apply to make these changes."
