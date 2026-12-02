# Md. Zubaer Ahammed — CV

Senior Full-Stack & AI Engineer · LLMs, RAG, MCP · Python, Go, TypeScript, Laravel

- [CV (PDF)](./Md_Zubaer_Ahammed_CV.pdf) — clean, ATS-friendly version (US Letter, 2 pages)
- [CV (Word)](./Md_Zubaer_Ahammed_CV.docx) — same content, editable
- [CV — Designed (PDF)](./Md_Zubaer_Ahammed_CV_Designed.pdf) — with photo, for direct handoff (A4, 2 pages)

**Contact:** zubaerahammed223@gmail.com · [zubaer.com](https://zubaer.com) · [LinkedIn](https://linkedin.com/in/zubaerahammed)

## Rebuilding

All three files are generated from [`source/cv.json`](./source/cv.json). Edit that file, then:

```bash
cd source
npm install                      # once, for the docx package
python3 build_html.py            # writes ats.html and designed.html
node build_docx.js               # writes cv.docx
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless=new --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf=../Md_Zubaer_Ahammed_CV.pdf ats.html
"$CHROME" --headless=new --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf=../Md_Zubaer_Ahammed_CV_Designed.pdf designed.html
mv cv.docx ../Md_Zubaer_Ahammed_CV.docx
```
