# Web Development & Business Systems

[J.D. McCali’s portfolio](https://jdmccali.github.io/web-dev/) explores how custom websites and business applications work together.

- [JMAC Applied Solutions](https://jdmccali.github.io/web-dev/case-studies/jmac/) · [Editorial source](case-studies/jmac/JMAC-Applied-Solutions-Portfolio.md)
- [Hearth OS](https://jdmccali.github.io/web-dev/case-studies/hearth-os/) · [Editorial source](case-studies/hearth-os/Hearth-OS-Website-Portfolio.md)
- [CIVITAS](https://jdmccali.github.io/web-dev/case-studies/civitas/) · [Editorial source](case-studies/civitas/CIVITAS-Publishing-Platform-Portfolio.md)
- [Personal portfolio](https://jdmccali.com/portfolio) · [Contact](https://jdmccali.com/contact)

## Publishing

GitHub Pages serves the static files in `docs/` on `main`. To update a case study, edit its Markdown source and run `python build.py` after installing `python -m pip install -r requirements.txt`. Commit the source and generated pages together. Preview with `python -m http.server 8000 --directory docs`.

Add future studies under `case-studies/<slug>/`, put optimized artwork in `docs/assets/images/` and register the study in `build.py`. The build uses the first heading, subtitle and byline as the article header and creates section links from second-level headings.

Original portfolio materials are all rights reserved. See [LICENSE](LICENSE) and [NOTICE](NOTICE) for scope and font attribution.
