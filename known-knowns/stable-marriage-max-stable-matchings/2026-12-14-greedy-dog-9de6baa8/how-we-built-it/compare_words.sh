#!/bin/sh
# Compare the word of the fourth RESTART line of the replay with the stored word (line 2 of word.txt).
# Usage: sh compare_words.sh R11_FILE WORD_FILE OUT_DIR
# Carriage returns and trailing blanks are removed from both before the byte comparison.
grep RESTART "$1" | sed -n 4p | sed 's/^RESTART n=11 count=1883 ops=53 : //' | tr -d '\r' | sed 's/ *$//' > "$3/replayed_word.txt"
sed -n 2p "$2" | tr -d '\r' | sed 's/ *$//' > "$3/stored_word_line.txt"
grep -o 'count=[0-9]*' "$1"
grep GLOBAL "$1"
if cmp "$3/replayed_word.txt" "$3/stored_word_line.txt"; then echo SAME WORD; else echo DIFFERENT WORD; fi
