"""Toma el CV en PDF más reciente de ../CV, le quita el teléfono y lo deja en public/cv/.

El original nunca se modifica ni se sube a GitHub. Si no se puede confirmar que el
teléfono desapareció, el programa se detiene y no toca la versión publicada.
"""
import re
import sys
from pathlib import Path

import pymupdf

AQUI = Path(__file__).resolve().parent
ORIGEN = AQUI.parent / "CV"
DESTINO = AQUI / "public/cv/Eliseo_Madrid_CV.pdf"
FUENTE = "/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf"
TELEFONO = re.compile(r"\+?\(?\d[\d\s().\-]{8,}\d")

pdfs = [p for p in ORIGEN.rglob("*.pdf") if "cv" in p.stem.lower()]
if not pdfs:
    sys.exit(f"No hay ningún PDF con 'CV' en el nombre dentro de {ORIGEN}")
origen = max(pdfs, key=lambda p: p.stat().st_mtime)
print("CV más reciente:", origen.relative_to(ORIGEN))

doc = pymupdf.open(origen)
pagina = doc[0]
numeros = set()
for bloque in pagina.get_text("dict")["blocks"]:
    for linea in bloque.get("lines", []):
        texto = "".join(s["text"] for s in linea["spans"])
        # El teléfono va en la línea de contacto, junto al correo
        if "@" not in texto or not TELEFONO.search(texto):
            continue
        numeros |= {re.sub(r"\D", "", n) for n in TELEFONO.findall(texto)}
        partes = [p.strip() for p in texto.split("|") if not TELEFONO.search(p)]
        caja, tramo = pymupdf.Rect(linea["bbox"]), linea["spans"][0]
        pagina.add_redact_annot(caja)
        pagina.apply_redactions(graphics=pymupdf.PDF_REDACT_LINE_ART_NONE)
        nuevo, fuente = " | ".join(partes), pymupdf.Font(fontfile=FUENTE)
        x = (caja.x0 + caja.x1 - fuente.text_length(nuevo, tramo["size"])) / 2
        pagina.insert_text((x, tramo["origin"][1]), nuevo, fontsize=tramo["size"], fontname="carlito", fontfile=FUENTE)
doc.subset_fonts()
datos = doc.tobytes(garbage=4, deflate=True)

# Verificación sobre el archivo final, no sobre lo que creemos haber borrado
final = pymupdf.open(stream=datos)
texto = "\n".join(p.get_text() for p in final)
if "@" not in texto or TELEFONO.search(texto):
    sys.exit("El CV todavía parece tener un teléfono. No se cambió la versión publicada.")
interno = "".join(final.xref_object(x) for x in range(1, final.xref_length()))
if any(n[-8:] in re.sub(r"\D", "", texto) or n[-8:] in interno for n in numeros):
    sys.exit("El teléfono sigue dentro del archivo. No se cambió la versión publicada.")

DESTINO.parent.mkdir(parents=True, exist_ok=True)
DESTINO.write_bytes(datos)
print("Teléfono quitado." if numeros else "El CV no traía teléfono.", "Listo:", DESTINO.relative_to(AQUI))
