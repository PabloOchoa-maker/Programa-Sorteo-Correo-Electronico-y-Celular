import json, os

ARCH_NUM = "numeros_usados.json"
ARCH_RES = "resultados.json"

def load_nums():
    if not os.path.exists(ARCH_NUM): return set()
    try:
        with open(ARCH_NUM,"r") as f:
            cont = f.read().strip()
            return set(json.loads(cont)) if cont else set()
    except:
        return set()

def load_resultados():
    if not os.path.exists(ARCH_RES): return []
    try:
        with open(ARCH_RES,"r") as f:
            return json.load(f)
    except:
        return []

used = load_nums()
res = load_resultados()

# comprobar duplicados en resultados.json (mismo número en dos registros distintos)
flat = []
for r in res:
    flat.extend(r.get("numeros", []))

dups = {x for x in flat if flat.count(x) > 1}
print("Total números en numeros_usados.json:", len(used))
print("Total números encontrados en resultados.json:", len(flat))
print("Números repetidos en resultados.json (si hay):", sorted(list(dups))[:50])
print("Intersección entre numeros_usados.json y resultados.json contiene", len(set(flat) & used), "elementos")
