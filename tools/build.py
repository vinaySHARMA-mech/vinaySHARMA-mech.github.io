#!/usr/bin/env python3
"""Builds the HTML pages of the website from the content below.

Edit the text in this file, then run from the repository root:

    python3 tools/build.py

The pages (index.html, research.html, ...) are written to the repository root.
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPDATED = "December 2026"


def ent(s):
    """HTML-entity encode a string (keeps the e-mail address away from simple scrapers)."""
    return "".join(f"&#{ord(c)};" for c in s)


EMAIL = ent("vsharma.mech@gmail.com")
MAILTO = ent("mailto:") + EMAIL

L = {
    "scholar": "https://scholar.google.com/citations?user=Irg43aIAAAAJ&hl=en",
    "github": "https://github.com/vinaySHARMA-mech",
    "linkedin": "https://www.linkedin.com/in/vinay-sharma-75b48279",
    "orcid": "https://orcid.org/0009-0005-1151-4634",
    "cv": "assets/pdf/Vinay_Sharma_CV.pdf",
    "imos": "https://www.epfl.ch/labs/imos/",
    "epfl": "https://www.epfl.ch",
    "news": "https://news.epfl.ch/news/new-ai-algorithm-is-designed-to-obey-the-laws-of-p",
}

NAV = [("index.html", "About"), ("research.html", "Research"), ("publications.html", "Publications"),
       ("talks.html", "Talks"), ("teaching.html", "Teaching"), (L["cv"], "CV")]


def page(fname, title, desc, body):
    # keep the text after a date in one grid cell
    body = re.sub(r'(<span class="date">[^<]*</span>)\s*(.*?)</li>', r'\1<span>\2</span></li>', body)
    nav = "\n".join(
        f'      <a href="{h}"' + (' class="current"' if h == fname else "")
        + (' target="_blank" rel="noopener"' if h.endswith(".pdf") else "") + f">{t}</a>"
        for h, t in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Vinay Sharma">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://vinaysharma-mech.github.io/assets/img/profile.jpg">
<link rel="icon" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lato:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<header class="top">
  <div class="container top-inner">
    <a class="site-name" href="index.html">Vinay Sharma</a>
    <nav>
{nav}
    </nav>
  </div>
</header>
<main class="container">
{body}
</main>
<footer class="container foot">
  Last updated {UPDATED}.
</footer>
<script src="assets/js/main.js"></script>
<script data-goatcounter="https://vinaysharma.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body>
</html>
"""


def vid(name, label=""):
    return (f'<video src="assets/video/{name}.mp4" poster="assets/img/{name}.jpg" autoplay muted loop playsinline '
            f'preload="metadata" aria-label="{html.escape(label)}"></video>')


def media(name, label):
    if name.endswith(".jpg"):
        return f'<img src="assets/img/{name}" alt="{html.escape(label)}" loading="lazy">'
    return vid(name, label)


def links(items):
    return " / ".join(f'<a href="{u}">{t}</a>' for t, u in items)


# --------------------------------------------------------------------------- publications
ME = "V. Sharma"
PUBS = [
    dict(id="dynamical", group="Journal articles", sel=True, media="granular_flow",
         title="A physics-informed graph neural network conserving linear and angular momentum for dynamical systems",
         authors="V. Sharma, O. Fink", venue="Nature Communications 17, 1045 (2026)",
         note="Dynami-CAL GraphNet. Trained on 60 particles, the model simulates a granular flow of 2,073 particles over 16,000 steps without retraining.",
         links=[("paper", "https://doi.org/10.1038/s41467-025-67802-5"), ("code", "https://github.com/vinaySHARMA-mech/DynamicalGraphNet-DEM"), ("EPFL News", L["news"])]),
    dict(id="equieuler", group="Journal articles", sel=True, media="bearing_gns_vs_equieuler",
         title="Equi-Euler GraphNet: an equivariant, temporal-dynamics informed graph neural network for dual force and trajectory prediction in multi-body systems",
         authors="V. Sharma, R. T. Oddon, P. Tesini, J. Ravesloot, C. Taal, O. Fink", venue="Mechanical Systems and Signal Processing 241, 113533 (2025)",
         note="With SKF. Predicts the motion of every roller in a bearing and the contact forces on it, 200 times faster than the multiphysics solver.",
         links=[("paper", "https://doi.org/10.1016/j.ymssp.2025.113533")]),
    dict(id="jcp", group="Journal articles", sel=True, media="anim_cfd",
         title="A genuinely multidimensional convective pressure flux split Riemann solver for Euler equations",
         authors="J. C. Mandal, V. Sharma", venue="Journal of Computational Physics 297, 669–688 (2015)",
         note="Work from my M.Tech. thesis at IIT Bombay on finite-volume solvers for compressible flow.",
         links=[("paper", "https://doi.org/10.1016/j.jcp.2015.05.039")]),
    dict(id="newmark", group="Preprints", sel=True, media="beam_rollout",
         title="Learning coarse-step dynamics and internal mechanical response with graph networks",
         authors="V. Sharma, O. Fink", venue="arXiv:2609.30344 (2026), under review",
         note="A graph network built around Newmark-β implicit time integration. It takes steps 22 to 44 times larger than the explicit stability limit with under 1% error, and estimates hip and knee loads from walking motion.",
         links=[("arXiv", "https://arxiv.org/abs/2609.30344"), ("code", "https://github.com/vinaySHARMA-mech/newmark-beta-DGN-update")]),
    dict(id="wave", group="Preprints", sel=True, media="wavegraphnet.jpg",
         title="WaveGraphNet: physics-consistent guided-wave damage localization through coupled inverse-forward graph learning",
         authors="V. Sharma, A. Bharade, O. Fink", venue="arXiv:2605.20311 (2026), under review",
         note="Damage localization in carbon-fibre panels from guided-wave sensor signals. The localization error is half that of the standard baseline, with no false positives.",
         links=[("arXiv", "https://arxiv.org/abs/2605.20311"), ("code", "https://github.com/vinaySHARMA-mech/WaveGraphNet")]),
    dict(id="phm1", group="Reviews and roadmaps", sel=False, media="inductive_bias.jpg",
         title="From physics to machine learning and back: Part I, Learning with inductive biases in prognostics and health management",
         authors="O. Fink, V. Sharma, I. Nejjar et al.", venue="Reliability Engineering & System Safety 271, 112213 (2026)",
         note="", links=[("paper", "https://doi.org/10.1016/j.ress.2026.112213")]),
    dict(id="phm2", group="Reviews and roadmaps", sel=False, media="observational_bias.jpg",
         title="From physics to machine learning and back: Part II, Learning and observational bias in prognostics and health management",
         authors="O. Fink, I. Nejjar, V. Sharma et al.", venue="Reliability Engineering & System Safety 274, 112376 (2026)",
         note="", links=[("paper", "https://doi.org/10.1016/j.ress.2026.112376")]),
    dict(id="roadmap", group="Reviews and roadmaps", sel=False, media=None,
         title="2026 roadmap on artificial intelligence and machine learning for smart manufacturing",
         authors="J. Lee et al. (including V. Sharma)", venue="Machine Learning: Engineering 2, 022001 (2026)",
         note="", links=[("paper", "https://doi.org/10.1088/3049-4761/ae5967")]),
    dict(id="esrel", group="Conference papers", sel=False, media="spring_mass",
         title="Learning dynamics of spring-mass models with physics-informed graph neural networks",
         authors="V. Sharma, M. Manav, L. De Lorenzis, O. Fink", venue="European Safety and Reliability Conference (ESREL), 2023",
         note="Message passing interpreted as explicit Euler integration of Newton's equations. Trained on six spring-mass systems, the model generalizes to larger systems and to boundary conditions it was not trained on.",
         links=[("paper", "https://doi.org/10.3850/978-981-18-8071-1_P508-cd")]),
    dict(id="phm23", group="Conference papers", sel=False, media="bearing_setup.jpg",
         title="Graph neural networks for dynamic modeling of roller bearings",
         authors="V. Sharma, J. Ravesloot, C. Taal, O. Fink", venue="Annual Conference of the PHM Society 15(1), 2023",
         note="", links=[("paper", "https://doi.org/10.36001/phmconf.2023.v15i1.3467")]),
]


def pub_row(p):
    authors = html.escape(p["authors"]).replace(ME, f"<strong>{ME}</strong>")
    m = f'<div class="thumb">{media(p["media"], p["title"])}</div>' if p["media"] else '<div class="thumb empty"></div>'
    note = f'<p>{html.escape(p["note"])}</p>' if p["note"] else ""
    title_url = p["links"][0][1]
    return f'''<div class="pub" id="{p["id"]}">
  {m}
  <div class="pub-text">
    <a class="pub-title" href="{title_url}">{html.escape(p["title"])}</a><br>
    {authors}<br>
    <em>{html.escape(p["venue"])}</em><br>
    {links(p["links"])}
    {note}
  </div>
</div>'''


# --------------------------------------------------------------------------- videos
VIDEOS = [
    ("n0ZX_ZfWPGg", "Graph neural networks for scientific machine learning in science and engineering",
     "Invited talk, AMLD Intelligence Summit, EPFL."),
    ("hD-kBSShEb4", "A physics-informed graph neural network conserving linear and angular momentum",
     "Talk for the Temporal Graph Learning reading group."),
    ("2etpwOsxarU", "AI keeps hallucinating physics, until this fix",
     "Short explainer of Dynami-CAL GraphNet by SciByte (not made by me)."),
]


def videos_html():
    out = []
    for vid_id, title, sub in VIDEOS:
        out.append(f'''<div class="video">
  <button class="yt" data-id="{vid_id}" aria-label="Play: {html.escape(title)}">
    <img src="https://i.ytimg.com/vi/{vid_id}/hqdefault.jpg" alt="" loading="lazy"><span class="play"></span>
  </button>
  <a href="https://www.youtube.com/watch?v={vid_id}">{html.escape(title)}</a><br><span class="muted">{html.escape(sub)}</span>
</div>''')
    return '<div class="videos">\n' + "\n".join(out) + "\n</div>"


# --------------------------------------------------------------------------- slideshow
SLIDES = [
    ("granular_flow", "Granular flow, 2,073 particles. Red: DEM simulation. Blue: Dynami-CAL GraphNet, trained on 60 particles.", "publications.html#dynamical"),
    ("bearing_gns_vs_equieuler", "Roller bearing (with SKF). A black-box graph network drifts until the rollers leave the bearing; Equi-Euler GraphNet stays on the ground truth.", "publications.html#equieuler"),
    ("beam_rollout", "Beam in free vibration. Left: finite-element ground truth. Right: the learned model, stepping 44 times past the explicit stability limit.", "publications.html#newmark"),
    ("walking_gt_vs_pred", "Human gait. Blue: motion capture. Red: prediction. The same model estimates hip and knee loads (r = 0.94 and 0.87).", "publications.html#newmark"),
    ("anim_cfd", "Kelvin–Helmholtz instability computed with a finite-volume Euler solver (HLL flux, MUSCL reconstruction).", "research.html#solvers"),
    ("anim_fracture", "Fatigue crack growth under cyclic loading (illustration).", "research.html#fracture"),
    ("anim_tyre", "Rolling tyre and the hysteresis loop of a tread element (illustration).", "research.html#materials"),
]


def slides_html():
    items = []
    for i, (m, cap, href) in enumerate(SLIDES):
        items.append(f'''  <figure class="slide{" active" if i == 0 else ""}">
    <a href="{href}"><video data-src="assets/video/{m}.mp4" poster="assets/img/{m}.jpg" muted loop playsinline preload="none"></video></a>
    <figcaption>{cap}</figcaption>
  </figure>''')
    return f'''<div class="slideshow" id="showcase" aria-label="Research animations">
{chr(10).join(items)}
  <div class="slide-nav">
    <button data-act="prev" aria-label="Previous">&lsaquo;</button>
    <span class="dots"></span>
    <button data-act="pause" aria-label="Pause"></button>
    <button data-act="next" aria-label="Next">&rsaquo;</button>
  </div>
</div>'''


# --------------------------------------------------------------------------- news
NEWS = [
    ("Oct 2026", "Defended my PhD thesis, <em>Graph Neural Digital Twins for Learning Dynamics and Inferring Unobserved Physical Quantities</em>, at EPFL."),
    ("Sep 2026", 'Preprint on <a href="https://arxiv.org/abs/2609.30344">coarse-step dynamics and internal mechanical response</a> is out.'),
    ("2026", "Talk at WCCM-ECCOMAS 2026 in Munich and invited talk at Applied Machine Learning Days (AMLD) 2026, EPFL."),
    ("May 2026", 'Preprint and <a href="https://github.com/vinaySHARMA-mech/WaveGraphNet">code</a> for <a href="https://arxiv.org/abs/2605.20311">WaveGraphNet</a> released.'),
    ("Feb 2026", f'EPFL News wrote about our Nature Communications paper: <a href="{L["news"]}">"New AI algorithm is designed to obey the laws of physics"</a>.'),
    ("2026", '<a href="https://doi.org/10.1038/s41467-025-67802-5">Dynami-CAL GraphNet</a> published in Nature Communications.'),
    ("2026", 'Two-part review <a href="https://doi.org/10.1016/j.ress.2026.112213">"From physics to machine learning and back"</a> published in Reliability Engineering &amp; System Safety.'),
    ("Dec 2025", "PCT application filed for our patent on momentum-conserving graph neural networks (WO2026/132085 A1)."),
    ("2025", '<a href="https://doi.org/10.1016/j.ymssp.2025.113533">Equi-Euler GraphNet</a>, joint work with SKF, published in Mechanical Systems and Signal Processing.'),
    ("2025", "Invited talk at the World Young Scientist Summit, Wenzhou. Talk at ESREL 2025, Stavanger. Tutorial at the IMC 2025 workshop."),
    ("Dec 2024", "European patent application EP4764895 A1 filed."),
    ("2024", "Invited talk at AMLD 2024, EPFL. Talks at ECCOMAS 2024, Lisbon, and at the Intelligent Maintenance Conference, Lausanne."),
    ("2023", 'Papers at <a href="https://doi.org/10.3850/978-981-18-8071-1_P508-cd">ESREL 2023</a> and the <a href="https://doi.org/10.36001/phmconf.2023.v15i1.3467">PHM Society Conference</a>. Invited talk at the Institute of Physics, London.'),
    ("May 2022", f'Started my PhD at the <a href="{L["imos"]}">IMOS laboratory</a>, EPFL, after eight years at Michelin.'),
]


def news_html(n_visible=8):
    rows = [f"<li><span class=\"date\">{d}</span> {t}</li>" for d, t in NEWS]
    out = "<ul class=\"news\">\n" + "\n".join(rows[:n_visible]) + "\n</ul>"
    if len(rows) > n_visible:
        out += "\n<details><summary>Older news</summary>\n<ul class=\"news\">\n" + "\n".join(rows[n_visible:]) + "\n</ul>\n</details>"
    return out


# --------------------------------------------------------------------------- pages
home = f'''
<section class="intro">
  <div class="intro-text">
    <h1>Vinay Sharma</h1>
    <p>I work on computational mechanics and scientific machine learning. I finished my PhD at <a href="{L["epfl"]}">EPFL</a> in October 2026, in the <a href="{L["imos"]}">Intelligent Maintenance and Operations Systems lab</a>. My thesis was on graph neural digital twins for learning dynamics and inferring physical quantities that cannot be measured directly.</p>
    <p>Most of my work starts from numerical methods. I have written finite-volume and finite-element solvers, worked on fracture and fatigue, and developed material models for rubber. In my PhD I built graph neural networks that conserve momentum and follow the time integration schemes used in engineering solvers. I applied them to roller bearings (with SKF), composite panels, vibrating structures, granular flows, proteins and human gait.</p>
    <p>Before the PhD I spent eight years at Michelin, at the research centre in Clermont-Ferrand and then at the technology centre in Pune. There I worked on rupture and crack simulation, rubber ageing and tyre digital twins, and led a research team. I have an M.Tech. in Aerospace Engineering from IIT Bombay and a B.Tech. in Mechanical Engineering from the University of Pune.</p>
    <p>I am looking for research and industry positions in computational mechanics and scientific machine learning.</p>
    <p class="contact"><a href="{MAILTO}">Email</a> / <a href="{L["cv"]}">CV</a> / <a href="{L["scholar"]}">Google Scholar</a> / <a href="{L["github"]}">GitHub</a> / <a href="{L["linkedin"]}">LinkedIn</a> / <a href="{L["orcid"]}">ORCID</a></p>
  </div>
  <div class="intro-photo"><img src="assets/img/profile.jpg" alt="Vinay Sharma" width="640" height="800"></div>
</section>

<h2>Research</h2>
{slides_html()}
<p>More on the <a href="research.html">research page</a>.</p>

<h2>News</h2>
{news_html()}

<h2>Videos</h2>
{videos_html()}

<h2>Selected publications</h2>
<p class="muted">Full list on the <a href="publications.html">publications page</a> and on <a href="{L["scholar"]}">Google Scholar</a>.</p>
{"".join(pub_row(p) for p in PUBS if p["sel"])}
'''


def section(anchor, title, fig, text, cap=""):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f'''<section class="rsec" id="{anchor}">
<h3>{title}</h3>
<figure>{fig}{c}</figure>
<div>{text}</div>
</section>'''


research = f'''
<h1>Research</h1>
<p>I build simulation methods for mechanical systems. Part of this is classical computational mechanics: solvers, fracture and fatigue, and material models, mostly developed during eight years at Michelin. The other part, from my PhD at EPFL, is machine learning models that keep the physics of those systems intact, so that they can be trusted outside the conditions they were trained on.</p>

<figure class="wide">{vid("research_overview", "Overview animation")}<figcaption>Top row and tyre panel: solver output and illustrations. Bearing and granular panels: ground truth against learned models.</figcaption></figure>

<h2>Computational mechanics</h2>
{section("solvers", "CFD and FEA solvers",
  vid("anim_cfd", "Kelvin-Helmholtz instability") + vid("fea_solver", "Finite-element cantilever"),
  "<p>For my M.Tech. at IIT Bombay I developed a multidimensional Riemann solver for the compressible Euler equations that splits the convective and pressure fluxes. It was published in the <a href=\"https://doi.org/10.1016/j.jcp.2015.05.039\">Journal of Computational Physics</a>. Since then I have worked with finite-element and finite-volume methods, explicit and implicit time integration and multibody dynamics, using ABAQUS, FEniCS, LAMMPS, MFiX, Michelin's in-house solver, and my own C++ and Python codes.</p>",
  "Top: Kelvin–Helmholtz instability from a finite-volume Euler solver. Bottom: finite-element cantilever loaded at the tip and released, coloured by displacement.")}
{section("fracture", "Fracture, fatigue and rupture",
  vid("anim_fracture", "Fatigue crack growth"),
  "<p>At Michelin I led a EUR 400k project with 12 engineers in India, France and Spain on rupture of tyres under severe impact, simulated with ABAQUS Explicit and Michelin's in-house solver. The simulations were validated against physical tests and used in tyre design.</p>"
  "<p>I also wrote crack simulation software, with a graphical interface, that predicts the mileage at which a crack starts, where it starts and which way it grows. A design team used it to rank concept designs without building and testing prototypes, saving about EUR 0.5 million, and it is now used across Michelin sites. The work received the Michelin Trendsetter Award in 2020. I designed a 4 km test track in Spain to reproduce road tread damage under controlled conditions, which is still in use, and I taught an advanced fracture course for senior researchers.</p>",
  "Illustration: crack-tip stress under cyclic loading, and crack length against load cycles.")}
{section("materials", "Rubber and tyre modelling",
  vid("anim_tyre", "Rolling tyre and rubber hysteresis"),
  "<p>Rubber changes as it cures, heats up and ages. I developed material models for curing, time-dependent stiffness and ageing under heat, load and oxygen, and started a Michelin-funded joint PhD on rubber ageing at the IIT Bombay–Monash Research Academy, which I co-supervised.</p>"
  "<p>To make tyre simulation fast enough for design studies, I built a reduced-order model trained on finite-element data that predicts tyre deformation and the contact patch in real time. I also built a physics-informed graph network for tyre endurance: a simulation that used to take four days now runs in real time, at 95% accuracy against physical tests.</p>",
  "Illustration: rolling tyre with its contact pressure, and the hysteresis loop of a tread element.")}

<h2>Machine learning for physical systems (PhD)</h2>
{section("dynamical", "Momentum-conserving graph networks",
  vid("granular_flow", "Granular flow"),
  f"<p>Learned simulators are fast, but they usually violate conservation laws, and their errors grow during long simulations. Dynami-CAL GraphNet builds Newton's third law into message passing, so linear and angular momentum are conserved exactly, including for non-central interactions. Trained on 60 particles, it simulated a granular flow of 2,073 particles over 16,000 steps without retraining. It also works for charged bodies, proteins and human motion.</p>"
  f"<p><a href=\"https://doi.org/10.1038/s41467-025-67802-5\">Nature Communications (2026)</a> / <a href=\"https://github.com/vinaySHARMA-mech/DynamicalGraphNet-DEM\">code</a> / <a href=\"{L['news']}\">EPFL News</a> / EPFL patent family (EP4764895, WO2026/132085)</p>",
  "Red: DEM simulation. Blue: Dynami-CAL GraphNet.")}
{section("bearing", "Digital twin of a roller bearing, with SKF",
  vid("bearing_gns_vs_equieuler", "Bearing comparison") + vid("bearing_unseen_3000rpm", "Bearing at 3000 rpm"),
  "<p>The forces inside a running bearing cannot be measured, and multiphysics simulation is slow. In a collaboration between EPFL and SKF that I co-led, I developed Equi-Euler GraphNet, an equivariant graph network that predicts the motion of every roller and the forces acting on it. It is about 200 times faster than the multiphysics solver and stays accurate for loads, speeds and bearing designs outside the training data.</p>"
  "<p><a href=\"https://doi.org/10.1016/j.ymssp.2025.113533\">Mechanical Systems and Signal Processing (2025)</a> / <a href=\"https://doi.org/10.36001/phmconf.2023.v15i1.3467\">PHM 2023</a></p>",
  "Top: ground truth, a black-box graph network that diverges, and Equi-Euler GraphNet. Bottom: 15-roller bearing at 19 kN and 3,000 rpm.")}
{section("newmark", "Large time steps and internal forces",
  vid("beam_rollout", "Beam rollout") + f'<div class="pair">{vid("walking_gt_vs_pred", "Gait")}<img src="assets/img/joint_loads.jpg" alt="Knee moments, predicted against inverse dynamics" loading="lazy"></div>',
  "<p>Learned simulators normally need very small time steps, and they say nothing about internal forces. This model follows Newmark-β implicit time integration and solves for internal forces with learned response operators. It runs 22 to 44 times above the explicit stability limit with under 1% error. From walking motion alone, it estimates hip and knee moments that correlate with inverse dynamics at r = 0.94 and 0.87.</p>"
  "<p><a href=\"https://arxiv.org/abs/2609.30344\">arXiv:2609.30344</a> / <a href=\"https://github.com/vinaySHARMA-mech/newmark-beta-DGN-update\">code</a></p>",
  "Top: finite-element ground truth (left) and learned rollout (right). Bottom: gait, motion capture in blue and prediction in red; knee moments against inverse dynamics.")}
{section("wave", "Damage detection in composite panels",
  '<img src="assets/img/wavegraphnet.jpg" alt="WaveGraphNet" loading="lazy">',
  "<p>WaveGraphNet locates damage in carbon-fibre panels from a few guided-wave sensors. An inverse model proposes a location, and a forward model checks whether the sensor signals it would produce match the measured ones. The localization error is half that of the standard baseline, up to 44% lower, with no false positives.</p>"
  "<p><a href=\"https://arxiv.org/abs/2605.20311\">arXiv:2605.20311</a> / <a href=\"https://github.com/vinaySHARMA-mech/WaveGraphNet\">code</a></p>")}
'''

groups = []
for g in ["Journal articles", "Preprints", "Reviews and roadmaps", "Conference papers"]:
    groups.append(f"<h2>{g}</h2>\n" + "\n".join(pub_row(p) for p in PUBS if p["group"] == g))
publications = f'''
<h1>Publications</h1>
<p>See also <a href="{L["scholar"]}">Google Scholar</a>.</p>
{chr(10).join(groups)}
<h2>Patents</h2>
<p>Lead inventor, EPFL patent family on momentum-conserving graph neural networks: EP4764895 A1 (filed December 2024) and PCT/EP2025/087781, WO2026/132085 A1 (filed December 2025).</p>
'''

talks = f'''
<h1>Talks</h1>
<h2>Videos</h2>
{videos_html()}
<h2>Talks</h2>
<ul class="plain">
  <li><span class="date">2026</span> Applied Machine Learning Days (AMLD), EPFL, Lausanne (invited)</li>
  <li><span class="date">2026</span> WCCM-ECCOMAS, Munich</li>
  <li><span class="date">2025</span> World Young Scientist Summit, Wenzhou (invited)</li>
  <li><span class="date">2025</span> ESREL, Stavanger</li>
  <li><span class="date">2025</span> IMC workshop, Lausanne (tutorial)</li>
  <li><span class="date">2024</span> Applied Machine Learning Days (AMLD), EPFL, Lausanne (invited)</li>
  <li><span class="date">2024</span> ECCOMAS, Lisbon</li>
  <li><span class="date">2024</span> Intelligent Maintenance Conference, Lausanne</li>
  <li><span class="date">2023</span> Institute of Physics, London (invited)</li>
</ul>
<h2>Press and awards</h2>
<ul class="plain">
  <li><span class="date">2026</span> <a href="{L["news"]}">"New AI algorithm is designed to obey the laws of physics"</a>, EPFL News, also covered by Mirage News and myscience.ch</li>
  <li><span class="date">2021</span> Recognition from Michelin's R&amp;D Director; designated High Potential</li>
  <li><span class="date">2020</span> Michelin Trendsetter Award, for the crack simulation software</li>
</ul>
<h2>Service</h2>
<ul class="plain">
  <li>Reviewer for Communications AI &amp; Computing (Nature Portfolio)</li>
  <li>Member of Michelin's worldwide expert network on fracture mechanics</li>
</ul>
'''

teaching = '''
<h1>Teaching</h1>
<h2>EPFL</h2>
<ul class="plain">
  <li><span class="date">2022–2026</span> Teaching assistant for two courses on condition monitoring and predictive maintenance</li>
  <li><span class="date">2022–2026</span> Supervised five master's students and one exchange student; two of the projects led to publications</li>
  <li><span class="date">2022–2026</span> Tutorials for SKF's research team</li>
  <li><span class="date">2025</span> Tutorial at the IMC 2025 workshop, Lausanne</li>
</ul>
<h2>Michelin</h2>
<ul class="plain">
  <li><span class="date">2016–2021</span> Six-month course on tyre mechanics and simulation for new researchers, which I designed and taught</li>
  <li><span class="date">2016–2021</span> Advanced fracture mechanics course for senior and principal researchers</li>
  <li><span class="date">2016–2022</span> Co-supervised a joint PhD on rubber ageing, IIT Bombay–Monash Research Academy</li>
  <li><span class="date">2021–2022</span> Built and led a research team of eight in Pune</li>
</ul>
'''

PAGES = [
    ("index.html", "Vinay Sharma", "Vinay Sharma: computational mechanics and scientific machine learning. PhD, EPFL; formerly Michelin Research.", home),
    ("research.html", "Research | Vinay Sharma", "Research of Vinay Sharma: CFD and FEA solvers, fracture, rubber and tyre modelling, and physics-consistent machine learning.", research),
    ("publications.html", "Publications | Vinay Sharma", "Publications of Vinay Sharma.", publications),
    ("talks.html", "Talks | Vinay Sharma", "Talks, videos, press and awards of Vinay Sharma.", talks),
    ("teaching.html", "Teaching | Vinay Sharma", "Teaching and supervision by Vinay Sharma.", teaching),
]

if __name__ == "__main__":
    for f, t, d, b in PAGES:
        with open(os.path.join(ROOT, f), "w") as fh:
            fh.write(page(f, html.escape(t), html.escape(d), b))
        print("wrote", f)
