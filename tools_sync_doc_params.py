import sys, re
from pathlib import Path
import seraplot as sp

DOC_DIRS = [
    Path(r"c:\Users\Quentin\Desktop\SeraPlot\v2\src\docs\charts\2d"),
    Path(r"c:\Users\Quentin\Desktop\SeraPlot\v2\src\docs\charts\3d"),
    Path(r"c:\Users\Quentin\Desktop\SeraPlot\docs\charts\2d"),
    Path(r"c:\Users\Quentin\Desktop\SeraPlot\docs\charts\3d"),
]

FILE_TO_FAMILY = {
    "bar": "bar", "boxplot": "boxplot", "bubble": "bubble",
    "candlestick": "candlestick", "dumbbell": "dumbbell", "funnel": "funnel",
    "gauge": "gauge", "heatmap": "heatmap", "histogram": "histogram",
    "kde": "kde", "line": "line", "lollipop": "lollipop",
    "parallel": "parallel", "pie": "pie", "donut": "pie",
    "radar": "radar", "ridgeline": "ridgeline", "scatter": "scatter",
    "slope": "slope", "sunburst": "sunburst", "treemap": "treemap",
    "violin": "violin", "waterfall": "waterfall", "wordcloud": "wordcloud",
    "hbar": "bar", "grouped-bar": "bar", "stacked-bar": "bar",
    "area": "line", "multiline": "line",
    "bar3d": "bar3d", "line3d": "line3d", "scatter3d": "scatter3d",
    "radar3d": "radar3d", "lollipop3d": "lollipop3d", "kde3d": "kde3d",
    "ridgeline3d": "ridgeline3d", "bubble3d": "bubble3d", "pie3d": "pie3d",
    "violin3d": "violin3d", "heatmap3d": "heatmap3d",
    "candlestick3d": "candlestick3d", "dumbbell3d": "dumbbell3d",
    "funnel3d": "funnel3d", "sunburst3d": "sunburst3d",
    "stacked-bar3d": "stacked_bar3d", "globe3d": "globe3d",
}

def variants_using_param(family_data, param):
    out = [v for v, params in family_data.items() if param in params]
    return out

def fmt_variants(variants, total_variants):
    if not variants:
        return "—"
    if total_variants and len(variants) == len(total_variants):
        return "all"
    return ", ".join(sorted(variants))

def fmt_variants_fr(variants, total_variants):
    if not variants:
        return "—"
    if total_variants and len(variants) == len(total_variants):
        return "toutes"
    return ", ".join(sorted(variants))

def build_table_en(family_data):
    all_params = []
    seen = set()
    for variant_params in family_data.values():
        for p in variant_params:
            if p not in seen:
                seen.add(p)
                all_params.append(p)
    rows = ["| Parameter | Used by variants |", "|-----------|------------------|"]
    variants_list = list(family_data.keys())
    for p in sorted(all_params):
        used = variants_using_param(family_data, p)
        rows.append(f"| `{p}` | {fmt_variants(used, variants_list)} |")
    return "\n".join(rows)

def build_table_fr(family_data):
    all_params = []
    seen = set()
    for variant_params in family_data.values():
        for p in variant_params:
            if p not in seen:
                seen.add(p)
                all_params.append(p)
    rows = ["| Paramètre | Utilisé par variantes |", "|-----------|----------------------|"]
    variants_list = list(family_data.keys())
    for p in sorted(all_params):
        used = variants_using_param(family_data, p)
        rows.append(f"| `{p}` | {fmt_variants_fr(used, variants_list)} |")
    return "\n".join(rows)

EN_HEADER_PAT = re.compile(r'(\n## Parameters\s*\n\n)(\|[^\n]*\n\|[^\n]*\n(?:\|[^\n]*\n)+)')
FR_HEADER_PAT = re.compile(r'(\n<h2>Paramètres</h2>\s*\n\n)(\|[^\n]*\n\|[^\n]*\n(?:\|[^\n]*\n)+)')

def update_file(path: Path, registry):
    stem = path.stem
    family = FILE_TO_FAMILY.get(stem)
    if not family:
        return False
    if family not in registry:
        return False
    fam_data = registry[family]
    src = path.read_text(encoding="utf-8")
    en_table = build_table_en(fam_data) + "\n"
    fr_table = build_table_fr(fam_data) + "\n"
    new = EN_HEADER_PAT.sub(lambda m: m.group(1) + en_table, src)
    new = FR_HEADER_PAT.sub(lambda m: m.group(1) + fr_table, new)
    if new != src:
        path.write_text(new, encoding="utf-8")
        return True
    return False

def main():
    registry = sp.required_params()
    total = 0
    skipped = []
    for d in DOC_DIRS:
        if not d.exists():
            continue
        for path in d.glob("*.md"):
            if update_file(path, registry):
                total += 1
                print(f"updated: {path}")
            else:
                skipped.append(path.name)
    print(f"\nTOTAL UPDATED: {total}")
    if skipped:
        print(f"skipped (no family map or no registry data): {len(skipped)}")

if __name__ == "__main__":
    main()
