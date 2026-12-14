import re
from pathlib import Path

root = Path("CodeQuest")

def keys(p):
    return set(re.findall(r'x:Key="([^"]+)"', p.read_text(encoding="utf-8")))

styles = keys(root / "Themes" / "Styles.xaml")
light = keys(root / "Themes" / "Light.xaml")
coding = keys(root / "Themes" / "Coding.xaml")
theory = keys(root / "Themes" / "Theory.xaml")
icons = keys(root / "Themes" / "Icons.xaml")
toc = keys(root / "Themes" / "Toc.xaml")
dark = styles | coding | theory | icons | toc
light_all = light | icons | toc
print("in dark not in light:")
for k in sorted(dark - light_all):
    print(" ", k)
used = set()
for p in (root / "Views").glob("*.xaml"):
    used.update(re.findall(r"StaticResource\s+(\w+)", p.read_text(encoding="utf-8")))
print("used StaticResource missing from light:")
for k in sorted(used - light_all):
    print(" ", k)
