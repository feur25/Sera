import csv
from constants import BASE, ARCH_COLORS, FABRICATION


def aa(s, maxlen=None):
    repl = {
        chr(0xe9): "e", chr(0xe8): "e", chr(0xea): "e", chr(0xeb): "e",
        chr(0xe0): "a", chr(0xe2): "a", chr(0xe4): "a",
        chr(0xf4): "o", chr(0xf6): "o",
        chr(0xfb): "u", chr(0xfc): "u", chr(0xf9): "u",
        chr(0xee): "i", chr(0xef): "i", chr(0xe7): "c",
        chr(0xc9): "E", chr(0xc8): "E", chr(0xca): "E", chr(0xcb): "E",
        chr(0xc0): "A", chr(0xc2): "A", chr(0xd4): "O", chr(0xdb): "U",
        chr(0x153): "oe", chr(0xe6): "ae",
        chr(0x2013): "-", chr(0x2014): "-", chr(0x2019): "'",
    }
    for k, v in repl.items():
        s = s.replace(k, v)
    out = "".join(c for c in s if ord(c) < 128)
    return out[:maxlen] if maxlen else out


def csv_rows(fname):
    return list(csv.DictReader(open(BASE + fname, encoding="utf-8")))


def model_colors():
    rows = csv_rows("viz_v3_05_parallel_coordinates_models.csv")
    return {aa(r["model_family"]): ARCH_COLORS.get(r["architecture"], FABRICATION) for r in rows}
