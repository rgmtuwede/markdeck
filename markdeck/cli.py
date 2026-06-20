import click
from markdeck.parser import SlideParser
from markdeck.builder import HTMLBuilder
from markdeck.server import PreviewServer
from pathlib import Path
from rich.console import Console

console = Console()

@click.group()
def cli():
    """MarkDeck - Markdown to Presentation Slides"""
    pass

@cli.command()
@click.argument("file", type=click.Path(exists=True))
@click.option("-o", "--output", default="presentation.html")
@click.option("--theme", type=click.Choice(["dark","light","minimal","gradient"]), default="dark")
@click.option("--transition", type=click.Choice(["slide","fade","zoom","none"]), default="slide")
def build(file, output, theme, transition):
    """Build presentation from Markdown"""
    parser = SlideParser()
    slides = parser.parse(file)
    builder = HTMLBuilder(theme=theme, transition=transition)
    html = builder.build(slides, title=Path(file).stem)
    Path(output).write_text(html)
    console.print(f"[green]\u2705 Built {len(slides)} slides -> {output}[/]")

@cli.command()
@click.argument("file", type=click.Path(exists=True))
@click.option("--port", default=8080, type=int)
@click.option("--theme", default="dark")
def serve(file, port, theme):
    """Live preview server"""
    server = PreviewServer(file, port, theme)
    console.print(f"[cyan]\U0001f310 Preview: http://localhost:{port}[/]")
    server.run()

@cli.command()
@click.option("--title", default="My Presentation")
@click.option("-o", "--output", default="slides.md")
def new(title, output):
    """Create a new presentation template"""
    template = f"""# {title}

Your content here

---

## Slide 2

- Point one
- Point two
- Point three

---

## Code Example

```python
def hello():
    print("Hello, world!")
```

<!-- notes: Remember to explain the code -->

---

## Thank You!

Questions?
"""
    Path(output).write_text(template)
    console.print(f"[green]\u2705 Template created: {output}[/]")

if __name__ == "__main__":
    cli()
