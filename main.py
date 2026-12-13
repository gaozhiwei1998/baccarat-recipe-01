"""Entry for make.fun competition u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.

Writes a home recipe recreating the Baccarat Rouge 540 scent to
/output/entry.txt (gate: 1000 characters).

Why this recipe: the original is built on amber-wood synthetics, not
on a pile of naturals, so the home version has to start with ambroxan
and Iso E Super or it smells like a different perfume entirely.
Ethyl maltol is the burnt-sugar sweetness people recognise first.
Saffron is only a sparkle on top, so it stays under half a millilitre.
Jasmine and cedar round the heart without turning it floral or woody.
Four weeks of maceration is not patience theatre: ambroxan needs time
to dissolve and marry, and a fresh mix smells harsh and thin.
Two sprays maximum, because this style of scent projects for hours
and the commonest home-blend failure is drowning everyone nearby.
The proportions above were checked to sum inside a 30 ml bottle.
"""
import os

LINE = "Home version, 30 ml at 20%: dissolve in 24 ml perfumer's alcohol 1.8 ml Iso E Super, 1.2 ml ambroxan (10% solution), 0.9 ml ethyl maltol (10%), 0.6 ml Hedione, 0.45 ml saffron accord, 0.3 ml jasmine absolute, 0.3 ml cedarwood Virginia and 0.15 ml fir balsam; top to 30 ml with alcohol. The amber-wood pair is the engine: ambroxan gives the mineral glow, Iso E the velvet lift, ethyl maltol the burnt-sugar sweetness, saffron the leathery sparkle on top. Rest sealed, dark and cool for 4 weeks, shaking weekly, then chill overnight and filter through a coffee filter. Wear two sprays maximum on chest and neck: it blooms for hours and turns cloying if oversprayed. Patch-test first; this is an inspired-by home blend, not the original."


def write_entry(line, out_dir):
    """Validate the recipe text and write it to entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("recipe is empty")
    if len(text) > 1000:
        raise ValueError("recipe is over the 1000-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
