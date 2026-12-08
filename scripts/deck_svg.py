# /// script
# dependencies = []
# ///
"""Turn an inline schematic from one of Cail Daley's house-style decks into a standalone SVG.

    uv run scripts/deck_svg.py SLIDE.html OUT.svg [--crop "x y w h"] [--drop TEXT ...]

The slide's <svg> uses house.css classes (fill-ink, stroke-teal, wash, pencil, ...);
this script writes them out as an embedded stylesheet with the aquarelle colours and the
house drawing filters, on a transparent ground, so the figure works as an <img>.
"""
import argparse
import re
from pathlib import Path

COLOURS = dict(ink="#211C17", muted="#675D4F", accent="#A8403A", teal="#2F6F68",
               cobalt="#3D5BA0", ochre="#B98A2E", rose="#E3A9A3", sage="#A9C4A6",
               sky="#9FBEDB", butter="#EBD38A", lilac="#C3B3DC", rule="#CFC3AD",
               panel="#EFE6D6", ground="#F6F0E4", mythos="#85600F")

WASH = """<filter id="house-{id}" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="4" seed="11" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="{scale}" xChannelSelector="R" yChannelSelector="G" result="d"/>
<feGaussianBlur in="d" stdDeviation="{blur}" result="soft"/>
<feMorphology in="soft" operator="erode" radius="{erode}" result="er"/>
<feGaussianBlur in="er" stdDeviation="{rim}" result="erb"/>
<feComposite in="soft" in2="erb" operator="out" result="edge"/>
<feTurbulence type="fractalNoise" baseFrequency="{freq2}" numOctaves="3" seed="5" result="pool"/>
<feColorMatrix in="pool" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  2.4 0 0 0 -0.75" result="poolA"/>
<feComposite in="soft" in2="poolA" operator="in" result="pooled"/>
<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3" result="g"/>
<feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.9 1.25" result="ga"/>
<feComposite in="soft" in2="ga" operator="in" result="grain"/>
<feMerge><feMergeNode in="grain"/><feMergeNode in="pooled"/><feMergeNode in="edge"/></feMerge>
</filter>"""

MEDIA = "\n".join([
    WASH.format(id="wash", freq=0.006, freq2=0.012, scale=110, blur=3, erode=4, rim=4),
    WASH.format(id="wash-fine", freq=0.012, freq2=0.024, scale=36, blur=1.6, erode=2, rim=2.5),
    """<filter id="house-glaze" x="-8%" y="-8%" width="116%" height="116%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="3" seed="11" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="6" xChannelSelector="R" yChannelSelector="G" result="d"/>
<feGaussianBlur in="d" stdDeviation="0.7" result="soft"/>
<feMorphology in="soft" operator="erode" radius="1.4" result="er"/>
<feGaussianBlur in="er" stdDeviation="1.3" result="erb"/>
<feComposite in="soft" in2="erb" operator="out" result="edge"/>
<feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="2" seed="3" result="g"/>
<feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.45 1.12" result="ga"/>
<feComposite in="soft" in2="ga" operator="in" result="grain"/>
<feMerge><feMergeNode in="grain"/><feMergeNode in="edge"/></feMerge>
</filter>""",
    """<filter id="house-pen" x="-5%" y="-5%" width="110%" height="110%">
<feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="2" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G"/>
</filter>""",
    """<filter id="house-pencil" filterUnits="userSpaceOnUse" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="9" result="w"/>
<feDisplacementMap in="SourceGraphic" in2="w" scale="2.2" xChannelSelector="R" yChannelSelector="G" result="d"/>
<feTurbulence type="fractalNoise" baseFrequency="0.011" numOctaves="3" seed="17" result="p"/>
<feColorMatrix in="p" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1.3 0.2" result="pa"/>
<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="3" result="g"/>
<feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2 1.95" result="ga"/>
<feComposite in="d" in2="pa" operator="in" result="dp"/>
<feComposite in="dp" in2="ga" operator="in"/>
</filter>"""])

STYLE = "\n".join(
    [f".fill-{k}{{fill:{v}}} .stroke-{k}{{stroke:{v}}}" for k, v in COLOURS.items()]
    + [".fill-none{fill:none}",
       "text{font-family:'EB Garamond',Georgia,'Times New Roman',serif;font-weight:500;fill:#211C17}",
       "text.mono{font-family:Menlo,Consolas,'DejaVu Sans Mono',monospace}",
       ".glaze{filter:url(#house-glaze)} .wash{filter:url(#house-wash)}",
       ".wash-fine{filter:url(#house-wash-fine)} .pen{filter:url(#house-pen)}",
       ".pencil{filter:url(#house-pencil)}"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slide")
    ap.add_argument("out")
    ap.add_argument("--index", type=int, default=0, help="which <svg> in the slide")
    ap.add_argument("--crop", help="new viewBox, 'x y w h'")
    ap.add_argument("--drop", nargs="*", default=[], help="regexes of elements to remove")
    a = ap.parse_args()
    html = Path(a.slide).read_text()
    svg = re.findall(r"<svg\b.*?</svg>", html, flags=re.S)[a.index]
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    for pat in a.drop:
        svg = re.sub(pat, "", svg, flags=re.S)
    # the figure is the slide's final state: what fades out on the last click is dropped
    svg = re.sub(r'<g class="[^"]*fade-out[^"]*"[^>]*>(?:(?!<g\b).)*?</g>', "", svg, flags=re.S)
    svg = re.sub(r'\bstyle="[^"]*"', "", svg, count=1)
    open_tag = re.match(r"<svg\b[^>]*>", svg).group(0)
    vb = a.crop or re.search(r'viewBox="([^"]+)"', open_tag).group(1)
    label = re.search(r'aria-label="([^"]*)"', open_tag)
    new_open = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img"'
                + (f' aria-label="{label.group(1)}"' if label else "") + ">")
    body = svg[len(open_tag):]
    out = f"{new_open}\n<defs>\n<style>\n{STYLE}\n</style>\n{MEDIA}\n</defs>{body}\n"
    Path(a.out).write_text(out)


if __name__ == "__main__":
    main()
