#!/bin/bash
# video.sh <dossier> : 10 s de panoramique sur une photo, 1280×720, H.264 à 1,6 Mbit/s, première image en poster
set -eu; D=$(cd "$1" && pwd); cp "$IMAGE" "$D/source.jpg"
ffmpeg -hide_banner -loglevel error -y -loop 1 -i "$D"/source.jpg -vf "scale=2560:-2,zoompan=z='1+0.0012*on':d=250:x='on*1.6':y='ih/4':s=1280x720:fps=25,noise=alls=9:allf=t,format=yuv420p" -t 10 -c:v libx264 -preset medium -b:v 1600k -maxrate 2000k -bufsize 3200k -movflags +faststart -an "$D"/v.mp4
ffmpeg -hide_banner -loglevel error -y -i "$D"/v.mp4 -frames:v 1 -q:v 5 "$D"/poster.jpg; rm -f "$D/source.jpg"
for i in 1 2 3; do cp "$D/poster.jpg" "$D/i$i.jpg"; done; ls -l "$D"/*.mp4 "$D"/poster.jpg | awk '{print $5, $NF}' | sed 's|/.*/||'
