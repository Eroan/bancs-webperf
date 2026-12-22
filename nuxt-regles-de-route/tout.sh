#!/bin/bash
# Toute la série : règles de route, puis exemples publiés.
cd "$(dirname "$0")"; bash banc.sh; bash exemples.sh; echo "### SERIE FINIE"
