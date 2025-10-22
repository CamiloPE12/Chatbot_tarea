import requests
from bs4 import BeautifulSoup
import os
import time
from urllib.parse import urlparse

# ----------------------------
# Función: Descargar y guardar HTML
# ----------------------------
def fetch_and_save(url, folder="raw_html"):
    os.makedirs(folder, exist_ok=True)
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; FanalcaScraper/1.0; +https://fanalca.com)"
    }

    try:
        print(f"Descargando: {url}")
        resp = requests.get(url, headers=headers, timeout=15)
        resp.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al acceder a {url}: {e}")
        return None

    # Crear nombre de archivo basado en dominio y ruta
    parsed = urlparse(url)
    safe_name = parsed.netloc + parsed.path.replace("/", "_").strip("_")
    if not safe_name:
        safe_name = "index"
    path = os.path.join(folder, safe_name + ".html")

    with open(path, "w", encoding="utf-8") as f:
        f.write(resp.text)
    print(f"✅ Guardado en {path}")
    return resp.text


# ----------------------------
# Función: Limpiar y extraer texto relevante
# ----------------------------
def extract_text(html):
    soup = BeautifulSoup(html, "html.parser")

    # Eliminar elementos no informativos
    for tag in soup(["script", "style", "noscript", "header", "footer", "nav", "form", "svg"]):
        tag.decompose()

    # Extraer texto relevante
    text_elements = []
    for tag in soup.find_all(["h1", "h2", "h3", "h4", "p", "li"]):
        text = tag.get_text(separator=" ", strip=True)
        if len(text) > 25 and not text.isupper():
            text_elements.append(text)

    # Eliminar duplicados y unificar formato
    unique_texts = list(dict.fromkeys(text_elements))
    cleaned_text = "\n".join(unique_texts)

    return cleaned_text


# ----------------------------
# Función principal
# ----------------------------
if __name__ == "__main__":
    urls = [
        "https://fanalca.com/",
        "https://fanalca.com/nosotros",
        "https://fanalca.com/negocios",
        "https://fanalca.com/negocios/honda-motos",
        "https://fanalca.com/negocios/honda-autos",
        "https://fanalca.com/negocios/autopartes",
        "https://fanalca.com/negocios/tubos-y-perfiles",
        "https://fanalca.com/negocios/ambiental",
        "https://fanalca.com/negocios/fanalvias",
        "https://fanalca.com/sostenibilidad",
        "https://fanalca.com/noticias",
        "https://fanalca.com/contacto",
        "https://fanalca.com/politica-de-datos",
        "https://fanalca.com/aviso-de-privacidad"
    ]

    # Carpetas de salida
    os.makedirs("cleaned_texts", exist_ok=True)

    for url in urls:
        html = fetch_and_save(url)
        if html:
            cleaned = extract_text(html)
            parsed = urlparse(url)
            safe_name = parsed.netloc + parsed.path.replace("/", "_").strip("_")
            out_path = os.path.join("cleaned_texts", f"{safe_name}.txt")

            with open(out_path, "w", encoding="utf-8") as f:
                f.write(cleaned)

            print(f"🧹 Texto limpio guardado en {out_path}")
            time.sleep(1)  # evita sobrecargar el servidor
