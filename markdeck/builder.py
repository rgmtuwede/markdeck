THEMES = {
    "dark": {"bg": "#1a1a2e", "fg": "#eee", "accent": "#e94560", "code_bg": "#16213e"},
    "light": {"bg": "#ffffff", "fg": "#333", "accent": "#0066cc", "code_bg": "#f5f5f5"},
    "minimal": {"bg": "#fafafa", "fg": "#222", "accent": "#555", "code_bg": "#f0f0f0"},
    "gradient": {"bg": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)", "fg": "#fff", "accent": "#ffd700", "code_bg": "rgba(0,0,0,0.3)"},
}

class HTMLBuilder:
    def __init__(self, theme="dark", transition="slide"):
        self.theme = THEMES.get(theme, THEMES["dark"])
        self.transition = transition

    def build(self, slides: list, title: str = "Presentation") -> str:
        t = self.theme
        slide_html = ""
        for i, slide in enumerate(slides):
            content = slide["content"].replace("\n", "<br>")
            notes_attr = f' data-notes="{slide["notes"]}"' if slide["notes"] else ""
            slide_html += f"""
    <section{notes_attr}>
      <h2>{slide['title']}</h2>
      <div class="content">{content}</div>
    </section>"""

        return f"""<!DOCTYPE html>
<html><head>
<meta charset="utf-8">
<title>{title}</title>
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ font-family: -apple-system, BlinkMacSystemFont, sans-serif; background: {t['bg']}; color: {t['fg']}; }}
  .slide {{ width:100vw; height:100vh; display:none; flex-direction:column; justify-content:center; align-items:center; padding:5%; }}
  .slide.active {{ display:flex; }}
  h2 {{ font-size:3em; margin-bottom:0.5em; color: {t['accent']}; }}
  .content {{ font-size:1.5em; line-height:1.8; max-width:80%; text-align:center; }}
  pre {{ background:{t['code_bg']}; padding:1em; border-radius:8px; margin:1em 0; text-align:left; }}
  .progress {{ position:fixed; bottom:0; left:0; height:4px; background:{t['accent']}; transition:width 0.3s; }}
  .notes {{ position:fixed; bottom:10px; right:10px; font-size:0.8em; opacity:0.5; }}
</style>
</head><body>
{slide_html}
<div class="progress" id="progress"></div>
<div class="notes" id="notes"></div>
<script>
  let current=0; const slides=document.querySelectorAll('section');
  function show(n){{ slides.forEach(s=>s.classList.remove('active')); current=Math.max(0,Math.min(n,slides.length-1)); slides[current].classList.add('active'); document.getElementById('progress').style.width=(current/(slides.length-1)*100)+'%'; document.getElementById('notes').textContent=slides[current].dataset.notes||''; }}
  document.addEventListener('keydown',e=>{{ if(e.key==='ArrowRight'||e.key===' ')show(current+1); if(e.key==='ArrowLeft')show(current-1); }});
  show(0);
</script>
</body></html>"""
