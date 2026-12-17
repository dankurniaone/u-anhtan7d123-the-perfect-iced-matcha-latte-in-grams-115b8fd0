import os
from pathlib import Path

ENTRY = """Iced Matcha Latte in Grams
4g ceremonial matcha, sifted
60g water at 75°C, not boiling
10g sugar
180g cold whole milk
120g ice

1. Whisk matcha with 20g water to a smooth paste. Add the other 40g and sugar; whisk in a fast W for 20 seconds until glossy and lump-free, sugar dissolved in the warm matcha.
2. Ice, then milk, in a tall glass. Pour matcha slowly over the ice to layer green over white; stir to drink.
Tip: 1:15:45 matcha:water:milk stays vivid as ice melts and scales by the gram.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
