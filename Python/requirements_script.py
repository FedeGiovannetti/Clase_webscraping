import subprocess
import sys
from pathlib import Path

#### Este script almacena los requerimientos del directorio en un requirements.txt ####
#### usando la librería pigar. Tiene un par de workarounds que se explican consecuentemente ####

## Si hay un requirements.txt lo va a borrar

req = Path("requirements.txt")
if req.exists():
    req.unlink()   

## Corre pigar generate como subproceso 

subprocess.run(
    [
        sys.executable, "-m", "pigar",
        "generate",
        "-f", "requirements.txt",
        "."
    ],

## Responde que no (N) si pigar quiere buscar alguna librería faltant
    input=b"N\n",
    check=True
)

## Va a fallar en encontrar sklearn porque el paquete en realidad 
## se llama scikit-learn así que lo escribimos con código:

text = req.read_text(encoding="utf-8", errors="ignore")

if "scikit-learn" not in text:
    text = text.rstrip() + "\nscikit-learn\n"


## Escribe lo dicho

req.write_text(text, encoding="utf-8")
