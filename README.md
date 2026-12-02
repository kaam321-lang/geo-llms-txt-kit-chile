# GEO & `llms.txt` Kit para Empresas en Chile (2026)

Plantillas listas para usar de **`llms.txt`**, **`robots.txt` para bots de IA (GEO)** y **auditor automático en Python** para verificar cómo leen tu sitio web **ChatGPT Search (`OAI-SearchBot`)**, **Perplexity (`PerplexityBot`)**, **Claude (`ClaudeBot`)** y **Google (`Google-Extended`)**.

> **Herramienta interactiva gratis en español (sin registro):**  
> [Generador y Validador de `llms.txt`, `robots.txt` IA y Schema JSON-LD Chile →](https://sustentaweb.cl/herramientas/generador-llms-txt-geo/)
>
> **Investigación de campo (datos reales de Chile 2026):**  
> [Radiografía GEO & SEO Técnico en Chile 2026: E-commerce vs. Clínicas Privadas →](https://sustentaweb.cl/estudios/radiografia-geo-seo-chile-2026/)

---

## ¿Qué incluye este repositorio?

- `templates/llms-pyme-chile.txt` — Plantilla `llms.txt` lista para pymes de servicios B2B/B2C en Chile (con NAP, precios en CLP y enlaces clave).
- `templates/llms-clinica-chile.txt` — Plantilla `llms.txt` para clínicas médicas, centros dentales y salud en Chile.
- `templates/llms-ecommerce-chile.txt` — Plantilla `llms.txt` para tiendas online en Shopify / WooCommerce / Next.js con Webpay y envíos en Chile.
- `templates/robots-ai-2026.txt` — Configuración recomendada de `robots.txt` separando búsqueda en tiempo real (`OAI-SearchBot`, `PerplexityBot`) de entrenamiento masivo (`CCBot`).
- `scripts/check_geo_bots.py` — Script ligero en Python (`httpx`) para auditar en segundos `/robots.txt`, `/llms.txt` y bloques `application/ld+json` de cualquier dominio.

---

## Uso rápido del verificador en Python

```bash
pip install httpx
python scripts/check_geo_bots.py https://tudominio.cl
```

## Buenas prácticas rápidas (2026)

1. **No pegues reglas `User-agent:` dentro de `/llms.txt`**: en nuestra [Radiografía GEO & SEO Chile 2026](https://sustentaweb.cl/estudios/radiografia-geo-seo-chile-2026/) detectamos empresas que publicaron por error directivas de `robots.txt` en `/llms.txt`. Debe ser Markdown puro comenzando con `# Nombre de la Marca`.
2. **Distingue `OAI-SearchBot` de `GPTBot`**: bloquear `User-agent: *` o `OAI-SearchBot` te deja fuera de citas en vivo de ChatGPT Search.
3. **Respalda tus entidades con JSON-LD**: declara `LocalBusiness`, `MedicalClinic` o `Store` junto a `addressCountry: "CL"` y `FAQPage`.

---

Mantenido por **[Sustenta Web](https://sustentaweb.cl/)** — Ingeniería SEO Técnico, [GEO/AEO en Chile](https://sustentaweb.cl/geo-aeo-chile/) y Desarrollo Web Next.js.
