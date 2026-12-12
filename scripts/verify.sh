#!/usr/bin/env bash
# One command that reproduces the whole verification.
#
#   ./scripts/verify.sh
#
# Two results, reported separately and never merged:
#   FIXTURES   does the checker behave as specified?  (exit 0 = yes)
#   CORPUS     does the encyclopedia pass its own rules? (exit 0 = yes)
#
# A passing FIXTURES with a failing CORPUS is a healthy checker and an
# unfinished corpus. That is the expected state today.
#
# Every exit status is captured directly. No command is piped into tail,
# grep or anything else whose status could be mistaken for the real one.

set -u
cd "$(dirname "$0")/.." || exit 2

FIXTURES_LOG=$(mktemp)
CORPUS_LOG=$(mktemp)

python3 scripts/test_consistency_check.py > "$FIXTURES_LOG" 2>&1
FIXTURES=$?

python3 scripts/consistency_check.py > "$CORPUS_LOG" 2>&1
CORPUS=$?

cat "$FIXTURES_LOG"
echo "FIXTURES exit=$FIXTURES  (0 = checker behaves as specified)"
echo
echo "---"
echo
cat "$CORPUS_LOG"
echo "CORPUS exit=$CORPUS  (0 = no findings, 1 = findings, 2 = coverage failed)"
echo

rm -f "$FIXTURES_LOG" "$CORPUS_LOG"

if [ "$FIXTURES" -ne 0 ]; then
  echo "RESULT: the checker is not trustworthy. Corpus result is meaningless."
  exit 2
fi
if [ "$CORPUS" -ne 0 ]; then
  echo "RESULT: checker sound, corpus not acceptable. See findings above."
  exit 1
fi
echo "RESULT: checker sound, corpus clean."
exit 0
