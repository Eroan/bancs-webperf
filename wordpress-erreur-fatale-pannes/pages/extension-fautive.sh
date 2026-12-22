for p in $(wp plugin list --status=active --field=name --skip-plugins --skip-themes); do
  wp eval 'echo "ok";' --skip-plugins="$p" >/dev/null 2>&1 && echo "sans $p, WordPress se charge"
done
