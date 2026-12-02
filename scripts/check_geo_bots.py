"""
check_geo_bots.py — Verificador rápido de /robots.txt (bots IA), /llms.txt y JSON-LD.
Generado por Sustenta Web (https://sustentaweb.cl/herramientas/generador-llms-txt-geo/)
"""

import re
import sys
import httpx

BOTS = ["OAI-SearchBot", "GPTBot", "PerplexityBot", "ClaudeBot", "Google-Extended"]


def main() -> None:
    if len(sys.argv) < 2:
        print("Uso: python check_geo_bots.py https://tudominio.cl")
        sys.exit(1)

    base = sys.argv[1].strip().rstrip("/")
    if not base.startswith(("http://", "https://")):
        base = "https://" + base

    with httpx.Client(follow_redirects=True, timeout=12.0, headers={"User-Agent": "Mozilla/5.0"}) as c:
        home = c.get(base + "/")
        robots = c.get(base + "/robots.txt")
        llms = c.get(base + "/llms.txt")

    jsonld_count = len(re.findall(r'type=["\']application/ld\+json["\']', home.text, re.I))
    llms_body = llms.text.strip()
    llms_ok = (
        llms.status_code == 200
        and "<html" not in llms_body[:200].lower()
        and not llms_body.lower().startswith("user-agent:")
        and bool(llms_body)
    )

    print(f"Dominio: {base}")
    print(f"Home HTTP: {home.status_code} | JSON-LD bloques: {jsonld_count}")
    print(f"/llms.txt: {'OK (' + str(len(llms_body)) + ' bytes)' if llms_ok else 'Ausente o inválido'}")
    print("/robots.txt:")
    rtxt = robots.text if robots.status_code == 200 else ""
    for b in BOTS:
        blocked = bool(re.search(rf"(?is)user-agent:\s*{re.escape(b)}\b.*?disallow:\s*/\s*$", rtxt, re.M))
        print(f"  - {b:16s}: {'BLOQUEADO' if blocked else 'Permitido'}")


if __name__ == "__main__":
    main()
