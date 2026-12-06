# Deployment

- Intended: Muse web artifact (artifact.create_web_static + artifact.share). Blocked in this environment: `failed to spawn web artifact builder: subagent bootstrap is no longer authorized` (two attempts, 2026-12-06). Reported accurately; do not claim an artifact URL.
- Actual: hand-authored static site in `website/`, pushed to GitHub repo `skillatlas-ai`, deployed via GitHub Pages from the `website/` folder (Pages must be enabled on the repo; the Pages URL is https://ar-naresh.github.io/skillatlas-ai/ once enabled and the first Pages build succeeds — verify before claiming it live).
- HTTPS is provided by GitHub Pages.
