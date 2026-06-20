import re
from pathlib import Path

class SlideParser:
    def parse(self, file_path: str) -> list:
        content = Path(file_path).read_text()
        raw_slides = re.split(r"\n---\n", content)
        slides = []
        for raw in raw_slides:
            raw = raw.strip()
            if not raw:
                continue
            slide = self._parse_slide(raw)
            slides.append(slide)
        return slides

    def _parse_slide(self, text: str) -> dict:
        lines = text.split("\n")
        title = ""
        body_lines = []
        notes = ""

        # Extract speaker notes
        note_match = re.search(r"<!--\s*notes?:\s*(.+?)-->", text, re.DOTALL)
        if note_match:
            notes = note_match.group(1).strip()
            text = text[:note_match.start()] + text[note_match.end():]
            lines = text.split("\n")

        for line in lines:
            stripped = line.strip()
            if stripped.startswith("# ") and not title:
                title = stripped[2:]
            elif stripped.startswith("## ") and not title:
                title = stripped[3:]
            else:
                body_lines.append(line)

        return {
            "title": title,
            "content": "\n".join(body_lines).strip(),
            "notes": notes,
        }
