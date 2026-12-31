#!/bin/sh
(command -v python3 >/dev/null 2>&1 && python3 -c "" 2>/dev/null && exec python3 verify-it-yourself/check.py) || python verify-it-yourself/check.py
