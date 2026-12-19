"""Compara el ZIP de la RC3 sin extraer el contenido."""
import hashlib
import sys
from pathlib import Path

huella = "3bb6963e0af337ed7a075e94dbf8da1d4849f45460bc53606d2be074fe8070ba"
if len(sys.argv) != 2:
    sys.exit("Uso: python verificar.py archivo.zip")
archivo = Path(sys.argv[1])
if not archivo.is_file() or archivo.stat().st_size != 52864 or hashlib.sha256(archivo.read_bytes()).hexdigest() != huella:
    sys.exit("No se encontró el ZIP original de la RC3 o su contenido es distinto.")
print("RC3 verificada. El SHA-256 coincide.")
