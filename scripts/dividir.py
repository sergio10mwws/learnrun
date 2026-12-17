#!/usr/bin/env python3
"""Divide el documento exportado en Markdown en un capítulo por cada '## '.

Uso:  python3 scripts/dividir.py reflexiones.md [--limpiar]
Crea src/content/docs/capitulos/NN-titulo.md (los '###' pasan a '##').
Con --limpiar borra antes los capítulos NN-*.md generados antes (no toca los .mdx).
"""
import re, sys, unicodedata
from pathlib import Path

def slug(t):
    t = unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:60]

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        sys.exit(__doc__)
    destino = Path(__file__).resolve().parent.parent / 'src/content/docs/capitulos'
    destino.mkdir(parents=True, exist_ok=True)
    if '--limpiar' in sys.argv:
        for f in destino.glob('[0-9][0-9]-*.md'):
            f.unlink()
    capitulos, actual = [], None
    for linea in Path(args[0]).read_text(encoding='utf-8').splitlines():
        if linea.startswith('## '):
            actual = [linea[3:].strip(), []]
            capitulos.append(actual)
        elif actual is not None:
            actual[1].append(re.sub(r'^(#{3,6}) ', lambda m: m.group(1)[1:] + ' ', linea))
    for n, (titulo, cuerpo) in enumerate(capitulos, start=1):
        limpio = re.sub(r'^\d+\.\s*', '', titulo)
        nombre = f'{n:02d}-{slug(limpio)}.md'
        (destino / nombre).write_text(
            f'---\ntitle: "{limpio.replace(chr(34), chr(39))}"\n---\n' + '\n'.join(cuerpo).strip() + '\n',
            encoding='utf-8')
        print('creado', nombre)

main()
