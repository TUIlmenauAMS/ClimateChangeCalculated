# Helper files for Episode 11, highly automated driving

Beamer sources, generated figures, photos, map data, and the probability script for the Episode 11 slides.

The published decks linked from the repository README are in the repository root:

- [episode11_automated_driving_en.pdf](../episode11_automated_driving_en.pdf)
- [episode11_automated_driving_de.pdf](../episode11_automated_driving_de.pdf)

`fig/thumbnail.jpg` is the episode thumbnail, including the text "2000 miles", and is linked from the Episode 11 sections of the repository README.

Rebuild the figures from this directory with `python3 make_episode11_figures.py`.
Rebuild the slide PDFs with `./compile_slides.sh` (pdflatex). The script writes the PDFs into this directory.
The one-trip calculation is `python3 one_trip_probability.py`.

Map data: Natural Earth 1:110m admin-0 countries, version 5.1.1 (public domain). Bay Area land outlines in `data/bayarea_land_3857.json` are from OpenStreetMap (© OpenStreetMap contributors, ODbL), via osmdata.openstreetmap.de.
