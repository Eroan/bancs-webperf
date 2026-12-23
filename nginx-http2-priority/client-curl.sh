#!/bin/sh
# client-curl.sh "<priorité de a>" "<priorité de b>" <passages> : a.bin puis b.bin, une connexion, en parallèle
i=0; while [ $i -lt "$3" ]; do i=$((i+1))
curl -sk --http2 --parallel --parallel-max 2 \
  -H "Priority: $1" -o /dev/null -w 'a %{http_version} %{time_total} %{size_download} %{exitcode} %{num_connects}\n' https://srv/a.bin \
  --next -sk --http2 -H "Priority: $2" -o /dev/null -w 'b %{http_version} %{time_total} %{size_download} %{exitcode} %{num_connects}\n' https://srv/b.bin | sort | tr '\n' ' '; echo
done
