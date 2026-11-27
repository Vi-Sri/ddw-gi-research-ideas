#!/usr/bin/env bash
# Fetch public datasets used by ideas 2, 15 and 19. Run: bash code/data_access/download_public.sh [faers|cms|climdiv|all] [outdir]
# URLs were checked on 27 Nov 2026. FAERS zips and the CMS CSV are large. Nothing here is patient-level identifiable data.
set -euo pipefail
what="${1:-all}"; out="${2:-data/raw}"; mkdir -p "$out"

faers() { # idea 2: FAERS quarterly ASCII, 2023Q4 onward (edit the list as needed)
  for q in 2023q4 2024q1 2024q2 2024q3 2024q4 2025q1 2025q2; do
    curl -fsSL -o "$out/faers_ascii_$q.zip" "https://fis.fda.gov/content/Exports/faers_ascii_$q.zip" || echo "missing $q"
  done
}
cms() { # idea 19: CMS Part B by Provider and Service, 2024 CSV (also see data.cms.gov for 2013-2023)
  curl -fsSL -o "$out/cms_partb_2024.csv" \
   "https://data.cms.gov/sites/default/files/2026-05/b5ebab5a-f490-418a-9bce-4b9f31419356/PHY_R26_P05_V10_D24_Prov_Svc.csv"
}
climdiv() { # idea 15: NOAA nClimDiv county monthly mean temperature; finds the current date stamp
  base="https://www.ncei.noaa.gov/monitoring-content/data/us/climdiv/monthly/current/"
  f=$(curl -fsL "$base" | grep -oE 'climdiv-tmpccy-v[0-9.]+-[0-9]+' | sort -u | tail -1)
  curl -fsSL -o "$out/$f" "$base$f"
}
case "$what" in faers) faers;; cms) cms;; climdiv) climdiv;; all) faers; cms; climdiv;; *) echo "usage: $0 [faers|cms|climdiv|all] [outdir]"; exit 1;; esac
echo "done -> $out"
