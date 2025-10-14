import os
LOCKFILE = "sorteo.lock"

# antes de proceder:
if os.path.exists(LOCKFILE):
    print("Otro proceso está corriendo. Intenta más tarde.")
    exit()
open(LOCKFILE,"w").close()

try:
    # ... aquí va tu flujo principal: leer, generar, enviar, guardar ...
    pass
finally:
    if os.path.exists(LOCKFILE):
        os.remove(LOCKFILE)