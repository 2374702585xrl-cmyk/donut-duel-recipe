import os

LINE = 'Protein Donuts (makes 12, for 1 kg high-protein flour): Whisk 1 kg high-protein flour, 120 g sugar, 20 g instant yeast, 12 g salt, 8 g nutmeg. Rub in 100 g soft butter. Add 4 eggs, 2 yolks and 480 ml warm milk; knead 10 minutes to a smooth, elastic dough. Proof 1 hour until doubled. Roll 1.5 cm thick, cut rings, proof 30 minutes more. Fry at 175 C for 90 seconds a side until deep gold; drain on a rack. While warm, roll in cinnamon sugar or dip in a glaze of 200 g icing sugar, 40 ml milk and vanilla. Each donut packs roughly 14 g protein: soft inside, crisp outside, no chalky aftertaste.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: Donut Duel: The 1 kg High-Protein Recipe (final)
