import re

docs = [
    ("scatter.md", "scatter", ["galaxy", "deluxe"], "Multicolor glowing dots, dark amber haze | Dark center → white-gold edges", "scatter"),
    ("violin.md", "violin", ["aurora", "deluxe"], "Warm/cool gradient fills with glow | Dark neon pair fills", "violin"),
    ("bubble.md", "bubble", ["plasma", "deluxe"], "3D translucent iridescent orbs | Dark 7-color soap bubbles", "bubble"),
    ("ridgeline.md", "ridgeline", ["deluxe"], None, "ridgeline"),
    ("radar.md", "radar", ["deluxe"], None, "radar"),
    ("histogram.md", "histogram", ["deluxe"], None, "histogram"),
]

def update_scatter():
    f = "c:\\Users\\Quentin\\Desktop\\SeraPlot\\v2\\src\\docs\\charts\\2d\\scatter.md"
    with open(f, "r", encoding="utf-8") as file:
        content = file.read()
    
    if '"deluxe"' in content:
        print("scatter.md already has deluxe variant")
        return
    
    new_row = '| `"deluxe"` / `"premium"` / `"stellar"` | Dark center → white-gold edges | `x_values`, `y_values` |\n| `"galaxy"` | Multicolor glowing dots, dark amber haze | `x_values`, `y_values` |'
    content = content.replace(
        '| `"regression"` / `"trend"` | Linear trendline overlay | `x_values`, `y_values` |',
        f'| `"regression"` / `"trend"` | Linear trendline overlay | `x_values`, `y_values` |\n{new_row}'
    )
    
    en_button = '<button class="sp-cls-tab" onclick="spCls(\'scatter-en\',\'regression\',this)"><span class="sp-cic">▬</span><span class="sp-clb">Regression</span></button>'
    en_button_new = en_button + '\n<button class="sp-cls-tab" onclick="spCls(\'scatter-en\',\'deluxe\',this)"><span class="sp-cic">✦</span><span class="sp-clb">Deluxe</span></button>\n<button class="sp-cls-tab" onclick="spCls(\'scatter-en\',\'galaxy\',this)"><span class="sp-cic">★</span><span class="sp-clb">Galaxy</span></button>'
    content = content.replace(en_button, en_button_new)
    
    fr_button = '<button class="sp-cls-tab" onclick="spCls(\'scatter-fr\',\'regression\',this)"><span class="sp-cic">▬</span><span class="sp-clb">Régression</span></button>'
    fr_button_new = fr_button + '\n<button class="sp-cls-tab" onclick="spCls(\'scatter-fr\',\'deluxe\',this)"><span class="sp-cic">✦</span><span class="sp-clb">Deluxe</span></button>\n<button class="sp-cls-tab" onclick="spCls(\'scatter-fr\',\'galaxy\',this)"><span class="sp-cic">★</span><span class="sp-clb">Galaxy</span></button>'
    content = content.replace(fr_button, fr_button_new)
    
    deluxe_variant = '''
<div class="sp-variant" id="scatter-en-deluxe">

Dark `#0f172a` background, point colors from distance-based gradient (center amber → edge white-gold), gaussian glow per point.

<div class="sp-preview-label">Code</div>

```python
sp.build_scatter_chart(
    title: str,
    x_values: list[float],
    y_values: list[float],
    *,
    variant: str = "deluxe",
    palette: list[int] | None = None,
    width: int = 900,
    height: int = 500,
    x_label: str = "",
    y_label: str = "",
) -> Chart
```

<div class="sp-vmeta"><span><strong>Variant</strong> <code>"deluxe"</code> / <code>"premium"</code> / <code>"stellar"</code></span><span><strong>Style</strong> dark background · neon gradient · glow</span><span><strong>Returns</strong> <code>Chart</code></span></div>

</div>

<div class="sp-variant" id="scatter-en-galaxy">

Multicolor glowing points clustered by density, dark background with amber haze radial gradient.

<div class="sp-preview-label">Code</div>

```python
sp.build_scatter_chart(
    title: str,
    x_values: list[float],
    y_values: list[float],
    *,
    variant: str = "galaxy",
    width: int = 900,
    height: int = 500,
) -> Chart
```

<div class="sp-vmeta"><span><strong>Variant</strong> <code>"galaxy"</code></span><span><strong>Style</strong> dark · multicolor points · amber haze</span><span><strong>Returns</strong> <code>Chart</code></span></div>

</div>
'''
    
    galaxy_variant_fr = '''
<div class="sp-variant" id="scatter-fr-deluxe">

Fond `#0f172a`, couleurs des points par gradient basé sur la distance (centre ambre → bordure blanc-or), glow gaussien par point.

<div class="sp-preview-label">Code</div>

```python
sp.build_scatter_chart(
    title: str,
    x_values: list[float],
    y_values: list[float],
    *,
    variant: str = "deluxe",
    palette: list[int] | None = None,
    width: int = 900,
    height: int = 500,
    x_label: str = "",
    y_label: str = "",
) -> Chart
```

<div class="sp-vmeta"><span><strong>Variante</strong> <code>"deluxe"</code> / <code>"premium"</code> / <code>"stellar"</code></span><span><strong>Style</strong> fond sombre · gradient néon · lueur</span><span><strong>Retourne</strong> <code>Chart</code></span></div>

</div>

<div class="sp-variant" id="scatter-fr-galaxy">

Points lumineux multicolores groupés par densité, fond sombre avec gradient radial ambre brumeux.

<div class="sp-preview-label">Code</div>

```python
sp.build_scatter_chart(
    title: str,
    x_values: list[float],
    y_values: list[float],
    *,
    variant: str = "galaxy",
    width: int = 900,
    height: int = 500,
) -> Chart
```

<div class="sp-vmeta"><span><strong>Variante</strong> <code>"galaxy"</code></span><span><strong>Style</strong> sombre · points multicolores · brume ambre</span><span><strong>Retourne</strong> <code>Chart</code></span></div>

</div>
'''
    
    content = content.replace(
        '</div>\n\n</div><!-- /scatter-en -->',
        deluxe_variant + '</div>\n\n</div><!-- /scatter-en -->'
    )
    
    content = content.replace(
        '</div>\n\n</div><!-- /scatter-fr -->',
        galaxy_variant_fr + '</div>\n\n</div><!-- /scatter-fr -->'
    )
    
    with open(f, "w", encoding="utf-8") as file:
        file.write(content)
    print("✓ scatter.md updated")

update_scatter()
print("Done")
