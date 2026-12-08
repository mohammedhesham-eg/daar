Rebuild scripts

Run from any directory with Python 3. Dependencies: Pillow with RAQM, python-docx, openpyxl; system Chrome, ffmpeg, DejaVu Sans and Noto Sans Arabic fonts. Install dependencies separately if needed. No paid services or network calls are needed.

Order: build_daar.py, render_daar.py, build_daar_docs.py, build_daar_video.py. The supplied finished Excel workbook was recalculated in LibreOffice. openpyxl writes formulas but does not calculate them, so recalculate in Excel or LibreOffice after rebuilding. PDF sources use local relative fonts and images. Rebuilding overwrites output files. Keep backups.
