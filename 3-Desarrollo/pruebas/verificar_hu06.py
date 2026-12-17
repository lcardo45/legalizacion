"""Verifica en la lista Legalizaciones el resultado de los casos H06-* de Prueba Contrato (HU-06).

Lee la exportación de exportar_versiones.ps1 (solo lectura) y comprueba los CA de HU-06 sobre los
manifiestos manuales de generar_casos.py (M06 y M06B), que deben estar vacíos antes de la corrida.

Uso:  python -I 3-Desarrollo/pruebas/verificar_hu06.py <export.json> [--salida evidencia.json]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "contrato"))
from generar_casos import M06, M06B  # noqa: E402


def si(v) -> bool:
    return v in (True, 1, "1", "true", "True")


def num(v) -> int:
    return int(float(str(v).replace(",", "."))) if v not in (None, "") else 0


def verificar(filas: list[dict]) -> list[dict]:
    res = []

    def ca(ca_id, cond, detalle):
        res.append({"ca": ca_id, "ok": bool(cond), "detalle": detalle})

    por = {m: sorted([f for f in filas if str(f["Manifiesto"]) == m], key=lambda f: f["ID"]) for m in (M06, M06B)}
    a, b = por[M06], por[M06B]
    ca("precondición", len(a) == 5 and len(b) == 2, f"{M06}: {len(a)} versiones (esperadas 5); {M06B}: {len(b)} (esperadas 2)")
    if len(a) != 5 or len(b) != 2:
        return res
    r1, r2, r3, r4, r5 = a
    t = [r["Title"] for r in a]
    ca("CA-06.1", num(r1["Version"]) == 1 and r1["RegistroOrigen"] == r1["Title"] and not r1["RegistroAnterior"],
       f"v1 {r1['Title']}: Version {r1['Version']}, RegistroOrigen {r1['RegistroOrigen']}, RegistroAnterior {r1['RegistroAnterior']!r}")
    ca("CA-06.5", num(r2["Version"]) == 2 and si(r2["PosibleDuplicado"]) and not si(r2["Vigente"]) and r2["Estado"] == "PENDIENTE"
       and r2["RegistroAnterior"] == t[0],
       f"reenvío con v1 PENDIENTE -> {r2['Title']}: PosibleDuplicado {r2['PosibleDuplicado']}, Vigente {r2['Vigente']}, Estado {r2['Estado']}")
    ca("CA-06.2", num(r3["Version"]) == 3 and r3["RegistroOrigen"] == t[0] and r3["RegistroAnterior"] == t[0]
       and not si(r3["PosibleDuplicado"]),
       f"corrección tras rechazar v1 -> {r3['Title']}: RegistroOrigen {r3['RegistroOrigen']}, RegistroAnterior {r3['RegistroAnterior']}")
    ca("CA-06.3", r1["Estado"] == "RECHAZADO" and not si(r1["Vigente"]) and r1["ComentarioAuditor"] == "Prueba HU-06: valores mal digitados"
       and r3["Estado"] == "RECHAZADO" and not si(r3["Vigente"]),
       f"rechazadas conservan estado y comentario y quedan Vigente No: v1 {r1['Estado']}/{r1['Vigente']}/{r1['ComentarioAuditor']!r}; "
       f"v3 {r3['Estado']}/{r3['Vigente']}")
    versiones = [num(r["Version"]) for r in a]
    ca("CA-06.6", versiones == [1, 2, 3, 4, 5] and si(r4["Vigente"]) and not si(r4["PosibleDuplicado"])
       and r4["RegistroAnterior"] == t[2] and si(r5["PosibleDuplicado"]) and not si(r5["Vigente"]),
       f"dos envíos simultáneos tras rechazar v3: versiones {versiones}; v4 vigente {r4['Vigente']}, "
       f"v5 duplicado {r5['PosibleDuplicado']} vigente {r5['Vigente']}")
    ca("CA-06.4", all(sum(si(r["Vigente"]) for r in g) == 1 for g in (a, b)),
       f"vigentes por manifiesto: {M06}={sum(si(r['Vigente']) for r in a)}, {M06B}={sum(si(r['Vigente']) for r in b)}")
    b1, b2 = b
    ca("CA-06.8", si(b1["FueraTolerancia"]) and b1["Estado"] == "RECHAZADO" and not si(b1["Vigente"])
       and num(b2["Version"]) == 2 and si(b2["Vigente"]) and not si(b2["FueraTolerancia"]) and b2["RegistroAnterior"] == b1["Title"]
       and b2["RegistroOrigen"] == b1["Title"],
       f"fuera de tolerancia rechazado {b1['Title']} -> corrección {b2['Title']} vigente {b2['Vigente']}, "
       f"RegistroAnterior {b2['RegistroAnterior']}")
    return res


def main() -> None:
    filas = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    res = verificar(filas)
    for r in res:
        print(f"{'PASA ' if r['ok'] else 'FALLA'} {r['ca']}: {r['detalle']}")
    print(f"{sum(r['ok'] for r in res)}/{len(res)} comprobaciones")
    if "--salida" in sys.argv:
        Path(sys.argv[sys.argv.index("--salida") + 1]).write_text(
            json.dumps({"manifiestos": [M06, M06B], "resultado": res, "versiones": filas}, ensure_ascii=False, indent=1, default=str),
            encoding="utf-8")
    sys.exit(0 if all(r["ok"] for r in res) else 1)


if __name__ == "__main__":
    main()
