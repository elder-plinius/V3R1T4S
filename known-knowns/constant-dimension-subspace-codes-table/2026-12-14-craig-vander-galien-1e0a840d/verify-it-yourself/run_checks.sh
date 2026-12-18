#!/bin/sh
set -eu
if ! python3 -B verify-it-yourself/lift.py object/code.json 18 5614375568005 1e0a840d49dd60dc54b88f3a68303c5fe99ef11e5c3dadd16d06fc1721dd8864
then
    echo FAIL
    exit 1
fi
echo PASS
