#!/bin/bash
# Rejoue le relevé. Prérequis : Node 26 (npm), Python 3, réseau (registre npm, plugins.svn.wordpress.org).
set -euo pipefail
cd "$(dirname "$0")"
python3 releve.py
python3 synthese.py
