# Preview the documentation site

This is a static GitHub Pages draft. Generation uses the skill READMEs, guides, verified example output and historical CSV records. The handwritten layout in [site](../site/home.html) contains no second copy of the skill instructions. The [builder](../tools/pages.py) follows an explicit source list. No runtime packages, remote fonts, analytics, credentials, hosting account or deployment workflow are required to serve the result.

## Build locally

Use Python 3.10+ with `markdown-it-py==3.0.0` available in a separate development environment. The normal skill, room picker and evidence checks do not need this package. From the repository root run the following.

```sh
python tools/check.py
python tools/pages.py
python tools/pages.py --check
python -m http.server 8000 --bind 127.0.0.1 --directory build/pages
```

Open the local address on port 8000, then stop the server with Ctrl+C. The builder requires a fresh output folder and never cleans an existing one. For another build use `--out build/revision` on both generation and verification. Check mode compares the entire file list and contents against the current sources.

## Optional independent checks

For a clean install test, use Node and a reviewed skills CLI 1.12.2. Run `python tools/check_install.py PATH_TO_CLI` with the path to that package's `bin/cli.mjs`. The test uses disposable project roots and homes. It does not check actual agent activation.

With Node, a resolvable `playwright-core` and compatible Chromium available, run `node tools/pages-smoke.cjs` from the checkout. Set `PREVIEW_CHROMIUM` to a local browser executable if needed. Pass the build folder name, such as `revision`, as the first argument for a nondefault output. The test opens a temporary loopback server at a project subpath, intercepts clipboard calls and checks page width, headings, images and interactive examples. It closes the browser and server on exit.

## Before publication

Review [the transition checklist](launch.md#repository-transition). Verify the intended audience, destination, license, publication consent and all external references. Rebuild from the approved revision, validate the artifact and use only its generated contents. Keep the original skill name and verify install, links and older clients independently. A preview is no authorization to rename, push, enable Pages or submit a directory listing.
