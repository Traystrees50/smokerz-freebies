# Smokerz Freebies 🐐
Live: https://traystrees50.github.io/smokerz-freebies/
Existing-user freebies/bonus codes grouped by platform, valid/check/expired. Sign up first (Traystrees50/SELFMADE referrals), then claim manually. 18+.

## Auto-update
- GitHub Pages rebuilds automatically on every push to `main`.
- Local tracker sync: `python3 scripts/sync_from_tracker.py` copies `~/workspace/freebie-link-tracker/links.jsonl` to `data/freebies.json` and rebuilds `index.html`; commit/push those two files to publish.
- Scheduled rebuild workflow is ready in `docs/rebuild-workflow.yml` (every 6 hours, cron `17 */6 * * *` UTC). Move it to `.github/workflows/rebuild.yml` once the GitHub token has `workflow` scope — current token was rejected for workflow creation.
- Published page filters removed brands (Pulsz/Winera/SweepSpot/BlondeRabbit/GrowRoll/SpinBazz) and excluded/example rows. No secrets, no auto-claiming.
