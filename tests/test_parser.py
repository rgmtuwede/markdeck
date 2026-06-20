from markdeck.parser import SlideParser

def test_parse_slides(tmp_path):
    f = tmp_path / "test.md"
    f.write_text("# Slide 1\nContent here\n\n---\n\n## Slide 2\nMore content\n")
    p = SlideParser()
    slides = p.parse(str(f))
    assert len(slides) == 2
    assert slides[0]["title"] == "Slide 1"
    assert slides[1]["title"] == "Slide 2"

def test_parse_notes(tmp_path):
    f = tmp_path / "test.md"
    f.write_text("# Title\nBody\n<!-- notes: Remember this -->\n")
    p = SlideParser()
    slides = p.parse(str(f))
    assert "Remember this" in slides[0]["notes"]
