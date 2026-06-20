# MarkDeck 🎯

Convert Markdown files into beautiful presentation slides.

## Features
- Split Markdown by headings into slides
- Multiple themes (dark, light, minimal, gradient)
- Code syntax highlighting
- Speaker notes support
- Progress bar
- HTML output with reveal.js
- PDF export
- Live preview server

## Installation
```bash
pip install -r requirements.txt
```

## Usage
```bash
markdeck build slides.md -o presentation.html    # Build HTML presentation
markdeck build slides.md --theme dark             # With dark theme
markdeck serve slides.md --port 8080              # Live preview
markdeck pdf slides.md -o slides.pdf              # Export to PDF
markdeck new --title "My Talk"                    # Create template
```

## Markdown Format
```markdown
# Slide 1 Title
Content here

---

# Slide 2
- Bullet points
- More points

```python
code_block()
```

<!-- notes: Speaker notes go here -->
```

## License
MIT
