"""Münster SlideHouse block writer and offline Reveal shell, adapted for CosmoGold."""
import html
import json

W, H = 1280, 720
INK = '#172d47'
ACCENT = '#00549f'
MUTED = '#506981'

def esc_attr(s: str) -> str:
    return html.escape(s, quote=True)


class Blocks:
    def __init__(self, sid: str):
        self.sid, self.n, self.out = sid, 0, []

    def _id(self):
        self.n += 1
        return f"{self.sid}b{self.n}"

    def text(self, inner, left, top, width, size, color=INK, align="left", z=10, cls=""):
        extra = f' {cls}' if cls else ''
        self.out.append(
            f'  <div class="sl-block" data-block-type="text" style="width: {width}px; height: auto; '
            f'left: {left}px; top: {top}px;" data-block-id="{self._id()}">\n'
            f'    <div class="sl-block-content{extra}" style="z-index: {z}; color: {color}; '
            f'font-size: {size}px; text-align: {align};">{inner}</div>\n  </div>')

    def rect(self, left, top, width, height, fill):
        self.out.append(
            f'  <div class="sl-block" data-block-type="shape" style="width: {width}px; height: {height}px; '
            f'left: {left}px; top: {top}px;" data-block-id="{self._id()}">\n'
            f'    <div class="sl-block-style" style="z-index: 1; opacity: 1;"><div class="sl-block-content" '
            f'data-shape-type="rectangle" style="z-index: 1;"><svg xmlns="http://www.w3.org/2000/svg" '
            f'width="100%" height="100%" preserveAspectRatio="none" viewBox="0 0 {width} {height}">'
            f'<rect class="shape-element" x="0" y="0" width="{width}" height="{height}" fill="{fill}"></rect>'
            f'</svg></div></div>\n  </div>')

    def image(self, src, left, top, width, height, alt=""):
        self.out.append(
            f'  <div class="sl-block" data-block-type="image" style="width: {width}px; height: {height}px; '
            f'left: {left}px; top: {top}px;" data-block-id="{self._id()}">\n'
            f'    <div class="sl-block-content" style="z-index: 10;"><img data-src="{src}" alt="{esc_attr(alt)}" '
            f'style="object-fit: contain; width: 100%; height: 100%;"></div>\n  </div>')


STYLE = f"""
.reveal .sl-block .sl-block-content {{ font-family: Montserrat, Helvetica, sans-serif; line-height: 1.35; }}
.reveal .sl-block[data-block-type="text"] ul, .reveal .sl-block[data-block-type="text"] ol
  {{ margin: 0; padding-left: 1.2em; }}
.reveal .sl-block[data-block-type="text"] li {{ margin-bottom: 0.3em; }}
.reveal .sl-block[data-block-type="text"] p {{ margin: 0 0 0.45em 0; }}
.reveal .sl-block-content h3 {{ font-size: 1em; margin: 0 0 0.3em 0; color: {ACCENT}; }}
.reveal .sl-block-content table {{ border-collapse: collapse; width: 100%; font-size: 0.82em;
  border-top: 2px solid {INK}; border-bottom: 2px solid {INK}; }}
.reveal .sl-block-content th, .reveal .sl-block-content td {{ padding: 5px 12px; text-align: left; vertical-align: top; }}
.reveal .sl-block-content thead th {{ border-bottom: 1px solid {INK}; color: {ACCENT}; font-weight: 700; }}
.reveal .sl-block-content code {{ font-family: "Courier New", monospace; font-size: 0.88em; background: #f2f4f7; padding: 0 4px; border-radius: 3px; }}
.reveal .sl-block-content pre {{ background: #f6f8fa; border: 1px solid #e1e4e8; border-radius: 6px; padding: 10px 14px;
  font-size: 0.62em; line-height: 1.35; white-space: pre-wrap; word-break: break-all; overflow: hidden; margin: 0 0 0.5em 0; text-align: left; box-shadow: none; width: auto; }}
.reveal .sl-block-content pre code {{ background: none; padding: 0; font-size: 1em; }}
.reveal .sl-block-content blockquote {{ margin: 0 0 0.5em 0; padding: 4px 18px; border-left: 4px solid #ccc;
  color: #444; font-style: italic; width: auto; background: none; box-shadow: none; }}
.reveal .sl-block-content .rule {{ border-left: 5px solid {ACCENT}; padding-left: 22px; }}
.reveal .sl-block-content .sh-box {{ border: 2px solid #ddd; border-radius: 10px; padding: 12px 18px; }}
.reveal .sl-block-content .prelim {{ color: #b5470b; font-weight: bold; }}
.reveal .sl-block-content .small {{ font-size: 0.72em; }}
.reveal .sl-block-content .tiny {{ font-size: 0.58em; color: {MUTED}; }}
.reveal .sl-block-content kbd {{ border: 1px solid #aaa; border-radius: 3px; padding: 0 5px; font-size: 0.85em; }}
"""


def build(sections):
    cfg = {"deck": {"id": 1, "slug": "cosmogold-2026-12-18",
                    "title": "Towards the Ontology of Cosmology",
                    "description": "CosmoGold · Paris, 18 Dec 2026", "width": W, "height": H, "margin": 0.05,
                    "notes": {}, "theme_font": "montserrat", "font_typekit": None, "font_google": None,
                    "user": {"username": "santiagocasas", "name": "Santiago Casas"}},
           "theme": {"font_typekit": None, "font_google": None}}
    return f"""<!DOCTYPE html>
<html class="sl-root decks export offline loaded"><head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover, minimal-ui">
<meta charset="utf-8">
<title>Towards the Ontology of Cosmology</title>
<meta name="description" content="CosmoGold · IAP Paris, 18 December 2026">
<link rel="stylesheet" type="text/css" href="lib/offline-v2.css">
<style>{STYLE}</style>
</head>
<body class="reveal-viewport theme-font-montserrat theme-color-white-blue">
<div class="reveal"><div class="slides">

{chr(10).join(sections)}

</div></div>
<script>
var SLConfig = {json.dumps(cfg)};
SLConfig.fonts_url = 'lib/fonts/';
</script>
<script src="lib/reveal.js"></script>
<script src="lib/reveal-plugins.js"></script>
<script src="lib/offline.js"></script>
<script>
Reveal.initialize({{
  width: {W}, height: {H}, margin: 0.05,
  hash: true, controls: true, progress: true, mouseWheel: false,
  showNotes: false, slideNumber: false, fragmentInURL: true,
  autoSlide: 0, autoSlideStoppable: true,
  autoAnimateMatcher: SL.deck.AutoAnimate.matcher,
  center: false, shuffle: false, loop: false, rtl: false,
  navigationMode: 'default', transition: 'slide', backgroundTransition: 'slide',
  highlight: {{ escapeHTML: false }},
  plugins: [ RevealZoom, RevealNotes, RevealMarkdown, RevealHighlight ]
}});
</script>
</body></html>
"""
