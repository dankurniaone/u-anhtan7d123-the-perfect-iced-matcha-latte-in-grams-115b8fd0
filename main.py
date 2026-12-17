import os

TEXT = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water, 150g cold whole milk, 10g honey, 100g ice.
1. Sift the matcha into a bowl, add water at 80°C and the honey, and whisk in a quick W motion for 30 seconds until smooth and lightly frothy.
2. Add the ice and milk to a glass. Pour the matcha slowly over the ice so it layers on top, then stir before drinking.
Tip: Never use boiling water for ceremonial matcha; it scorches the leaves and turns the drink bitter."""

assert 1 <= len(TEXT) <= 500

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
