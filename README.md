# Groundroom website

Static information and contribution links for Groundroom, an early native interior and garden design project. This does not host the editor, accept uploads, or provide an installer.

- Build: `python3 build.py`
- Test: `python3 -m unittest discover -s tests`
- Preview: `python3 -m http.server 8061 --directory dist`
- Hosting configuration when authorized: Cloudflare Pages, build command `python3 build.py`, output `dist`. Primary domain is `https://groundroom.ai/` (Pages project groundroom). Do not treat local build as publication or enable domain redirects without ownership verification.

The header and page structure follow the static App Factory sibling convention. The color direction and mark are reversible proposals, not final brand approvals. There are no trackers, forms, telemetry, app-download routes or external runtime dependencies. The optional contribution link points to the existing Jobley roster. The original illustration is a concept, not a screenshot. Instrument Sans is redistributed with its license in assets.
