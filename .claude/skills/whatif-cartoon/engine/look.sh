#!/bin/bash
# bash look.sh look1.jpg vase:0.5 door:0.8     or: bash look.sh look1.jpg all
exec node "$(dirname "$0")/draw.mjs" look "$@"
