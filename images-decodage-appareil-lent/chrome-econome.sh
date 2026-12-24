#!/bin/bash
# Chrome sur les seuls cœurs économes du Mac : tous ses processus ralentis, décodage compris (le bridage de DevTools ne touche que le fil principal)
exec /usr/sbin/taskpolicy -c background "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" "$@"
