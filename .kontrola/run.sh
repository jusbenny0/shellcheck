bin=$1
while IFS= read -r l; do
  [ -n "$l" ] || continue
  if printf '%s\n' "$l" | "$bin" --include=2123 --format=gcc -s bash - 2>&1 | grep -q SC2123; then r=WARN; else r=ok; fi
  printf 'R %-5s %s\n' "$r" "$l"
done < .kontrola/inputs.txt
