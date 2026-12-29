# CIVITAS — Automated Publishing, Digital Distribution & Institutional Catalog Platform

A manuscript becomes a signed edition, a set of verified downloads and a catalog entry. CIVITAS connects those steps through a custom website, automated document production, GitHub and Google Drive distribution, and an editorial workflow for CIVITAS Press.

Founded, designed and directed by JDMCCALI · A Telozion Initiative · December 2026

## Project overview

A reader opens an essay about a new publication. They want to read the full work, find its supporting documents and know which edition they’re citing. A publisher needs to answer all three questions even after the next edition appears.

CIVITAS is an independent multidisciplinary research, editorial and publishing initiative founded by JDMCCALI under Telozion. Its work spans civilization and governance, philosophy and theology, science and technology, and history and culture.

JDMCCALI is the founding author, editorial lead, product designer and project authority. He designed the institutional site and directed the engineering of the publishing system, including AI-assisted implementation. The system follows a work from private manuscript development through production, distribution and public presentation.

## The design challenge

A publisher can change a title or correct a document in minutes. The harder part is carrying that change through the cover, PDF, archive, download page, catalog and announcement while preserving the earlier edition.

Consider Publication No. 001, *The Defense of Western Civilization*. The distribution repository retains both a working edition and the official v1.0 release. The institutional catalog presents the current edition. A reader following an older citation can still find the earlier release by its version.

CIVITAS gives each work a stable publication number and each edition its own version. Structured records connect the work to the correct files. The author decides what can be released, and the software checks the files and references before the catalog changes.

## The institutional website

The custom website gives readers a place to browse the collection, learn how CIVITAS publishes and check the terms for using a work. The home page puts the catalog and editorial standards side by side. Dedicated pages cover the initiative, its standards and licensing.

![The CIVITAS home page introduces the initiative and links to the publication catalog and editorial standards.](../../docs/assets/images/civitas-home.webp)

Newsreader gives the titles the proportions of a printed page. Inter carries the body copy, and JetBrains Mono makes publication numbers and dates easy to pick out. Ivory and parchment backgrounds, navy controls and bronze labels leave room for each work’s cover art.

The catalog lets a reader filter by discipline and switch between publication-number order and the newest numbers first. Cards move from one column on a phone to two on a tablet and three on a wider screen. Each card shows the cover, publication number, subject, title, summary, edition, date and license.

![Three CIVITAS catalog cards showing cover artwork, publication numbers, disciplines, edition information and PDF links.](../../docs/assets/images/civitas-catalog.webp)

*Both images show the institutional website’s local static export. The site currently requires sign-in.*

A reader can open the PDF from the card or inspect the full publication record. The detail page gives the abstract, edition details, file sizes, supporting documents and verification information, with a companion essay link when one is recorded.

## Private manuscript development

The private GitHub repository, `telozion/civitas`, is the authoritative workspace. It holds Markdown manuscripts, structured YAML metadata, supporting documents, original materials and research sources. It also houses the editorial standards, document templates, production scripts and release procedures.

Version control lets the author review changes to a manuscript alongside changes to its edition information. A release inventory identifies the files approved for readers. Private research and working files stay in the development environment.

The separate public repository, [CIVITAS Publications](https://github.com/telozion/civitas-publications), gives readers access to approved editions and release information. It has its own catalog and licensing records.

## Automated document production

The Python build script, `build_publication.py`, reads the publication metadata and processes the manuscript and supporting documents. It applies the same editorial rules to a short paper and a multi-document publication.

| Stage | What happens |
| --- | --- |
| Compose | The build selects the declared documents and applies the publication title, edition, date and formatting rules. |
| Typeset | Pandoc produces Word documents from a reference template. For PDF editions, Pandoc uses XeLaTeX and a publication template. |
| Sign and check | The signing tools use pyHanko to embed and check PDF signatures. Presentation, content fidelity and privacy checks help catch errors before release. |
| Package | The reader ZIP brings together the approved documents, licensing information and a build manifest. The manifest records the contents and their origin. |
| Verify | A separate SHA-256 checksum file lets readers check the downloaded files against the published values. |

The build can produce editable DOCX files for editorial use. The expedited public release kit specifically excludes them, including from the ZIP. The approved file list for an edition determines what readers receive.

The distinction matters when a title changes. The author can update the source record and produce consistent covers, document headings and release information without editing each output by hand.

## Public GitHub releases

[Browse the publication repository](https://github.com/telozion/civitas-publications) · [View all releases](https://github.com/telozion/civitas-publications/releases)

GitHub Releases gives each edition a permanent versioned page. A reader can choose a standalone PDF, a complete reader package or a checksum file. GitHub also offers automatic source archives for the repository. Readers should choose the named CIVITAS assets for the publication itself.

The [official edition of Publication No. 001](https://github.com/telozion/civitas-publications/releases/tag/defense-of-western-civilization-v1.0) illustrates the structure. Its seven assets include the primary PDF, four supporting PDFs, the reader ZIP and `SHA256SUMS.txt`. The [earlier working edition](https://github.com/telozion/civitas-publications/releases/tag/defense-of-western-civilization-v0.37) has its own release page.

The [CIVITAS Contributor Guide](https://github.com/telozion/civitas-publications/releases/tag/civitas-contributor-guide-v1.0) has a separate PDF and checksum file. Readers can find the guide independently of the numbered publications.

The [public release index](https://github.com/telozion/civitas-publications/blob/main/catalog.json) records the edition, license, release link and approved assets. The license attached to each edition governs its use.

## GitHub and Google Drive distribution

The full publishing workflow uses `publish.py` and a set of Python distribution modules. The operator selects the edition, the approved files and the authorized destinations. The system prepares an inventory of filenames, sizes and SHA-256 values for comparison after transfer.

| Distribution path | What it supports |
| --- | --- |
| Private backup | Keep an authorized copy for the publisher without opening reader access. |
| Google Drive sharing | For releases with explicit sharing approval, verify read-only access and check the reader download. |
| Public GitHub release | Publish approved assets to the versioned release, with a private Drive backup in the dual-channel workflow. |

The Drive integration uses **rclone** to transfer files and read them back for verification. The Google Drive API checks the destination and sharing permissions. The GitHub integration stages the approved files, checks the release and verifies downloads against the local inventory.

The full workflow records progress and can resume an interrupted operation. A distribution receipt records the result, including verified references used for release documentation and catalog updates.

The institutional catalog reviewed for this case study links to GitHub for all eight numbered works. Google Drive is a supported destination with its own access rules. The publishing tools can also accommodate earlier editions with approved public Drive links.

## The generated catalog

A reader who selects a title should get the right edition even when several releases share the same name. The website connects the publication number and short identifier, or slug, to the edition recorded in the release data.

![The website sync combines publication metadata and verified download information, validates the records, writes JSON and cover images, and generates the website pages and feeds.](../../docs/assets/images/civitas-catalog-flow.svg)

The website’s Node.js tool, `sync-civitas-catalog.mjs`, reads the authoritative release catalog and publication metadata from a local checkout. It checks the release records and uses verified distribution receipts or supported historical records. For expedited releases, it can match the slug and version against the public repository’s `catalog.json`.

A preview shows proposed changes. The write mode validates the collection, copies optimized WebP thumbnails and writes the website’s own `data/publications.json`. This file combines the title, description, attribution, date, classification, edition, cover, license and authorized download references.

The public release index preserves versions. The website catalog gives readers a current entry for each work. The frontend reads its local JSON and generates a page for each slug, alongside the catalog cards, RSS feed and sitemap.

This is a file-based handoff. A catalog update reaches readers through a separate website build and deployment. The website has no live connection to private manuscripts or a publishing database.

## Expedited publication and manual updates

The full workflow coordinates production, authorization, distribution, recovery and release records. A solo publisher may prefer to upload the files personally while keeping the same checks on the reader’s edition.

![The full workflow automates authorized transfers. The expedited workflow prepares a release kit for manual upload. Both paths verify distributed files before updating records.](../../docs/assets/images/civitas-workflow.svg)

The Python tool `expedited_release.py` has two commands, **prepare** and **sync**. The author controls the upload between them.

1. **Prepare the release kit.** The default path builds the publication and runs the presentation checks. It stages the PDFs, reader ZIP, checksum file, release notes and available article materials. If the edition has already been built and qualified, the author can select `--skip-build` to reuse it. The tool still checks for required files, intact PDF signatures and a ZIP free of DOCX files.
2. **Upload the approved files.** The author creates the versioned GitHub release and uploads the prepared assets. A private Drive backup is optional in this manual workflow.
3. **Verify and update.** The sync command downloads the live GitHub assets and compares their byte sizes and SHA-256 values with the kit. A mismatch stops the update. Successful verification supports updates to the public release index, repository overview and available release article, along with the private publication catalog.

A dry run checks the live files without changing the repositories. A local-only option allows the author to review the public repository commit before pushing it. The institutional website has its own catalog sync, so a manual release does not automatically deploy the site.

## CIVITAS Press on Substack

[CIVITAS Press](https://civitaspress.substack.com/) gives the author a place to introduce a work, discuss its ideas and invite readers into the conversation. Its editorial feed includes *The Architecture of Peace*, *The Foundations of Justice* and other publications.

The production tools can prepare a release article from a template, cover artwork and publication information. The full workflow can insert verified download links from the distribution receipt. The expedited kit prepares article material for editorial review.

The author controls publication on Substack. The site serves readers looking for the official catalog, GitHub supplies release files, and Drive supports approved distribution or backup. Substack provides the editorial context and discussion.

## Frontend and backend architecture

![Private manuscript development feeds document production and authorized distribution. Verified release details support the institutional website and CIVITAS Press.](../../docs/assets/images/civitas-ecosystem.svg)

The institutional site uses **Next.js 16, React 19, TypeScript and Tailwind CSS 4**. The App Router generates publication pages at build time. A client-side React component handles catalog filtering and sorting. The site uses Lucide icons, local WebP artwork and bundled fonts.

The publishing backend is a collection of versioned content, Python production and distribution tools, Node.js catalog utilities and release records. JSON Schema validation with Ajv checks the website data before the static build.

Cloudflare Pages hosts the static export through a controlled direct upload. Cloudflare Access protects the site during review. The site serves the catalog and links to the documents, leaving the large reader files with the distribution providers.

## What this could mean for your organization

An independent publisher could use the same approach to produce a new edition, retain earlier releases and prepare a reader announcement from one set of records. A research institute could connect papers to supporting evidence and show the exact version behind a citation.

An educational library might organize resources by subject and level. A software team could connect release notes, technical documentation and downloads to the same version. A business could use structured records to keep a product catalog or knowledge base consistent across several channels.

The useful starting point is a recurring update. Which information changes? Who approves it? Which files and pages must agree afterward? These questions help define what to automate and where an editor should retain control.

## Project outcome

CIVITAS brings manuscript production, verified distribution, institutional cataloging and editorial preparation into one publishing process. The public repository preserves editions for readers, and the website gives each work a consistent presentation. The expedited tools let the author handle a release personally while retaining checks on the files and download links.

The result is a publishing system that can grow one work at a time. Adding a verified record supplies the information needed for the next catalog card, publication page and feed entry.

[Publications repository](https://github.com/telozion/civitas-publications) · [GitHub Releases](https://github.com/telozion/civitas-publications/releases) · [CIVITAS Press](https://civitaspress.substack.com/)

*The institutional website currently requires sign-in.*

[Visit Site](https://civitas.telozion.com/){: .button}
