# vinaySHARMA-mech.github.io

Personal academic website of Vinay Sharma, served by GitHub Pages at <https://vinaySHARMA-mech.github.io>.

Plain static HTML/CSS/JS with no build step and no framework (`.nojekyll` turns off Jekyll).

| Page | File |
|---|---|
| About: bio, research slideshow, overview animation, news, selected publications | `index.html` |
| Research themes | `research.html` |
| Publications and patents | `publications.html` |
| Talks, press and awards | `talks.html` |
| Teaching and mentoring | `teaching.html` |
| CV | `assets/pdf/Vinay_Sharma_CV.pdf` |

## Assets

- `assets/video/*.mp4`: looping animations shown on the pages. Results come from the PhD defense slides. The `anim_*`, `research_overview`, `tyre_cleat`, `rim_crack`, `twin_tyre` and `dem_hopper` clips are illustrations rendered for this site.
- `assets/img/*.jpg`: poster frames and still figures.
- `assets/gif/*.gif`: GIF versions of the overview animations, for use in slides and social posts.

## Editing

- **News:** add an `<li>` at the top of the `<ul class="news">` list in `index.html`.
- **Publication:** copy an existing `<li class="pub">` block in `publications.html`. Also copy it to `index.html` if it should appear under "Selected publications".
- **CV:** replace `assets/pdf/Vinay_Sharma_CV.pdf`, keeping the same file name.
- Every page has its own copy of the header and footer, so a nav change has to be made in all five HTML files.

Preview locally with `python3 -m http.server` and open <http://localhost:8000>.
