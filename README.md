# Smokerz Freebies 🐐
Live: https://traystrees50.github.io/smokerz-freebies/
Existing-user freebies/bonus codes grouped by platform, valid/check/expired. Sign up first (Traystrees50/SELFMADE referrals), then claim manually. 18+.

## Auto-update
- GitHub Actions rebuilds `index.html` from `data/freebies.json` every 6 hours (cron `17 */6 * * *` UTC), on data/script push, and manual dispatch.
- Local tracker sync: `python3 scripts/sync_from_tracker.py --push` copies `~/workspace/freebie-link-tracker/links.jsonl` (955 rows) to `data/freebies.json`, rebuilds, commits, pushes. Published page filters removed brands (Pulsz/Winera/SweepSpot/BlondeRabbit/GrowRoll/SpinBazz) and excluded/example rows.
- No secrets, no auto-claiming.
