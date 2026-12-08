# Daar — brand and campaign pack

The complete pack for Daar: identity assets, a video, posts, documents and the generator scripts that
produce them. The Arabic README (`README-ar.md`) is the original; this file is the English summary.

## What is here
- `daar/identity/` — logo lockups and the identity board (SVG plus PNG).
- `daar/video/` — scene stills for the film.
- `daar/posts/` — the social post set.
- `daar/documents/` — the PDF and DOCX deliverables.
- `daar/sources/` — the Python generators and shell scripts that rebuild the artwork, the documents
  and the video; `PROVENANCE.md` records where each asset came from.
- `daar/fonts/` — the fonts the SVGs and PDFs need.

## Rebuild
Python 3 with Pillow, python-docx and xlsxwriter, plus ffmpeg for the video. Run the scripts in
`daar/sources/` from any directory; outputs land relative to their parent folder.
