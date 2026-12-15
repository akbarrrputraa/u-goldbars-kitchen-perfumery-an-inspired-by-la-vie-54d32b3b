import os

TEXT = """Sweet Iris Kitchen Perfume (inspired by La Vie Est Belle, original blend)
Makes 30.0 g; use a 0.1 g scale, clean glass bottle.
Top: blackcurrant 0.6 g, pear 0.9 g (fragrance oils).
Heart: iris 1.2 g, jasmine 1.0 g, orange blossom 0.8 g.
Base: praline 0.7 g, vanilla 1.0 g, patchouli 0.4 g, tonka bean 0.4 g.
Carrier: perfumer's alcohol 22.5 g, distilled water 0.5 g.
1. Pour in the alcohol. Weigh in base, then heart, then top oils.
2. Add water last, cap, swirl gently 1 minute.
3. Label and date. Macerate sealed, cool and dark, 14 days, swirling daily; sharp edges soften as the sweet base rounds out.
4. Rest 2 days, filter through a coffee filter into a spray bottle.
Patch test first: dab a little on your inner elbow, wait 24 hours, and do not wear it if redness or itching appears."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
