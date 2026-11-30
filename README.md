# Talks

Public presentations by Johan Wallquist.

Each talk has its own folder and runs as a live HTML deck on GitHub Pages.

**Landing page:** [jw-sthlm.github.io/talks](https://jw-sthlm.github.io/talks/)

## Talks

| Date | Title | Venue | Live |
|------|-------|-------|------|
| November 2026 | Enter the Agentic Enterprise Era | English | [Open talk](https://jw-sthlm.github.io/talks/agentic-enterprise-era-2026/) |
| 2026-11 | Enter the Agentic Enterprise Era | Keynote (English) | [Open talk](https://jw-sthlm.github.io/talks/agentic-enterprise-era-2026/) |
| 2026-11-30 | Who makes the call? Organizing AI | Enterprise Heads of AI roundtable (English) | [Open talk](https://jw-sthlm.github.io/talks/catapult-agentic-organization-2026/) |
| 2026-10-28 | Microsoft IQ: why context wins the AI deal | Knowit Nordic (English, Johan's sections with Ben Gibbs handovers) | [Open deck](https://jw-sthlm.github.io/talks/knowit-microsoft-iq-2026/) |
| 2026 | När AI börjar göra jobbet | Nexer kundevent (Swedish, with Sara Kiraly) | [Open talk](https://jw-sthlm.github.io/talks/nexer-frontier-event-2026/) |
| 2026 | What happens when AI joins your project team? | Capgemini / Graduate consulting | [Open talk](https://jw-sthlm.github.io/talks/capgemini-graduate-consulting-2026/) |
| 2026 | When Projects Move Faster, Who Captures the Upside? | Partner Day / Frontier Consultancy | [Open talk](https://jw-sthlm.github.io/talks/frontier-partner-day-2026/) |
| 2026-08 | What happens when AI joins the project team? | KPMG Learning Days | [Open deck](https://jw-sthlm.github.io/talks/agentic-future-2026/) |
| 2026-06-04 | Frontier Firms. Why your best customers are already different. | Microsoft Surface Launch, Tak Stockholm | [Open deck](https://jw-sthlm.github.io/talks/frontier-firms-2026/) |
| 2026-04 | Autonoma Agenter. Vad är det och vågar vi? | Internal Microsoft session | [Open deck](https://jw-sthlm.github.io/talks/agents-2026/) |

## How talks are published

### Catapult organization edition

The 30 November roundtable has its own cover, dated audience deck and PDF.
Publish only `index.html`, `deck.html`, `audience.pdf` and `title.jpg` from its
reviewed collection package. Speaker notes and the storyboard stay private.

### Agentic Enterprise Era audience release

The folder contains the landing page, the interactive audience `deck.html`,
`audience.pdf` and the title image. The deck is built in the speaking source
workspace from the presented deck, with the speaker notes, the spoken lines of
the terminal demo and the presenter view removed. The same deck serves later
events, so republish all four files from the source build when it changes, and
never with the legacy publisher. The companies and people in the story are
fictional.

### Knowit Microsoft IQ audience release

The Knowit folder contains Johan's final presentation sections, with handover
cards for Ben Gibbs' live demonstrations and AI FinOps. The IQ sphere is part
of the presentation flow and is also available as a standalone illustration.
The customer and business data in the illustration are fictional.

Only reviewed audience files, the audience PDF and title image are published.
Private speaker scripts, rehearsal pages, raw research and meeting transcripts
remain in the speaking source workspace.

### Nexer audience release

The Nexer folder contains the public landing page, interactive audience deck,
PDF and title thumbnail. Version 3.7 is archived under
`releases/v3.7-20261007/`; versions 3.6 through 3.1 remain available for rollback.

### Partner Day audience release

The Partner Day folder contains a landing page, the interactive `deck.html`,
an audience-only `audience.pdf`, and a title-slide thumbnail. Speaker notes and
rehearsal files are excluded. The approved files are also preserved under
`releases/v0.11-20260922/`; an existing release must not be overwritten.

The mobile update is archived under `releases/v0.11-mobile-20260922/`.
It keeps the full slide visible on small screens and adds touch navigation.
The original release remains unchanged.

Copy only these reviewed public files when updating this talk. Do not use the
legacy publisher below for an audience-only release: it also copies presenter
and storyboard files. Files remain public even when the library does not link
to them.

### Earlier decks

Capgemini uses the same audience-only package, with its approved v4 files
preserved under `capgemini-graduate-consulting-2026/releases/v4-20260922/`.
Its 14-page audience PDF is separate from the interactive presentation.
Johan's visible speaker contact remains on the closing slide.

Each talk lives in its own folder named `<topic>-<year>` (e.g. `frontier-firms-2026`). Inside the folder:

| File | Purpose | Linked publicly |
|------|---------|-----------------|
| `index.html` | The deck itself. Folder URL resolves to this. | Yes |
| `presenter.html` | Presenter view (speaker script + timer + thumbnails). | Direct URL only |
| `storyboard.html` | Full storyboard with script, risks, bridge notes. | Direct URL only |

The root [`index.html`](./index.html) is the keynotes page of jw-sthlm.github.io and mirrors the table above. It uses the shared site styles at `/assets/site.css` and `/assets/site.js` from the JW-Sthlm.github.io repository, so it only renders fully when served from the live domain or a local server that maps both repositories. Talks given more than once are grouped as one entry with several deliveries.

Audience landing pages use the same site header as the keynotes page.
The shared `/assets/site-header.css` leaves their content styles unchanged.
Run `python assets\talk_navigation.py` after updating those pages. It preserves
presentation and PDF links, skips actual decks and archived releases, and
scopes older landing-page navigation styles so they cannot override the header.

Feature the latest delivered talk first. Add new talks above older entries; updating an older deck must not promote it.

When adding a new talk:

1. Build the deck in any local source folder with `deck.html`, `presenter.html`, and `storyboard.html`.
2. Run `.\Publish-Talk.ps1 -Source <source-folder> -Slug <topic>-<year>`. The script renames `deck.html` to `index.html`, rewrites internal `src=`/`href=` path references, copies the other files, then commits and pushes.
3. Add the row to the talks table above.
4. Add a matching entry to the root `index.html` keynotes page, newest first, with its PDF size.
5. GitHub Pages picks it up within a minute.

For tweaks to an already-published talk, re-run the same `Publish-Talk.ps1` command. Use `-WhatIf` for a dry run, `-Message "..."` to override the commit subject, `-NoPush` to commit locally only.

## License

Original scripts and site code are MIT licensed. Original presentation text and diagrams are available under CC BY 4.0. Microsoft and third-party trademarks, screenshots, logos, and externally owned material are excluded. See [LICENSE.md](LICENSE.md).