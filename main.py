import os

ENTRY = """Iced matcha latte (344g)
4g ceremonial matcha, 60g water, 10g sugar, 170g cold whole milk, 100g ice.
Tip: 75°C water only. Boiling turns matcha bitter; cold leaves lumps.
1. Sift the matcha into a bowl. Add the water and sugar; whisk in a fast W for 20 seconds until glossy, foamy, streak-free, sugar dissolved.
2. Put a tall glass on a scale: tare, add the ice, tare again, add the milk.
3. Pour the matcha in a slow, thin stream over an ice cube so it floats as a green layer. Stir, then drink.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
