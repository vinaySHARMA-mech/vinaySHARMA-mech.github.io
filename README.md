# vinaySHARMA-mech.github.io

Personal website of Vinay Sharma: <https://vinaysharma-mech.github.io>

Static HTML/CSS/JS served by GitHub Pages; no build service needed.

## Editing

All page text (bio, news, publications, talks, teaching) lives in `tools/build.py`.
Edit it, then regenerate the pages:

    python3 tools/build.py

Commit the changed `.html` files together with `tools/build.py`.

- CV: replace `assets/pdf/Vinay_Sharma_CV.pdf`, keeping the file name.
- Animations: `assets/video/*.mp4` with a poster image of the same name in `assets/img/`.
- Preview locally: `python3 -m http.server`, then open <http://localhost:8000>.

The previous design is kept on the `v1-original` branch.
