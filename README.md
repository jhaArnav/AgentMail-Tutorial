# How to Build an AI Email Agent That Replies Like a Human

A short, visual guide to building an email agent that receives a message, understands it (including attachments), and replies in a natural, human voice, then deploys to the cloud. Written for junior developers, CS students, and founders who need to ship fast.

**Read it:**
- Interactive site: https://jhaarnav.github.io/AgentMail-Tutorial/
- PDF: [AI-Email-Agent-Guide.pdf](AI-Email-Agent-Guide.pdf)

Built with Claude, [AgentMail](https://agentmail.to), and [Railway](https://railway.com). The patterns are distilled from a production communications agent I built at Loandock.

## What is in here
| File | What it is |
|---|---|
| `AI-Email-Agent-Guide.pdf` | The guide as a print-ready PDF |
| `index.html` | Source for the PDF (print-optimized HTML/CSS) |
| `docs/index.html` | The interactive web version (served by GitHub Pages) |
| `render-pdf.js` | Renders the PDF from `index.html` via headless Chrome (`node render-pdf.js`) |
| `build-site.py` | Builds the web version from `index.html` (`python3 build-site.py`) |

## Regenerate
```bash
node render-pdf.js     # -> AI-Email-Agent-Guide.pdf
python3 build-site.py  # -> site.html and docs/index.html
```

Author: Arnav Jha, Georgia Tech (LMC 3403).
