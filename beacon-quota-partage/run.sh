#!/bin/bash
# Rejoue le banc. Publie des verdicts, aucune durée : pas de garde de repos. Prérequis : npm i, navigateurs de Playwright 1.65.0.
set -euo pipefail
cd "$(dirname "$0")"
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours, ou arrêté de force : vérifier, puis rmdir $PWD/.verrou"; exit 1; }
trap 'rmdir .verrou' EXIT
mkdir -p brut; node banc.mjs; python3 synthese.py
