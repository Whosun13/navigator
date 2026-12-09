# Navigator (web prototip)

A→B yo'nalish (piyoda, avtomobil, velosiped) va ko'p nuqtali aqlli marshrut: boshlanish (joylashuv yoki tanlangan nuqta) va tugash nuqtasi belgilanadi, oraliq nuqtalar eng yaxshi tartibda tashrif buyuriladi.

- Xarita: Leaflet + OpenStreetMap / CARTO
- Marshrut: OSRM (routing.openstreetmap.de, bepul ommaviy server, faqat sinov uchun)
- Tartib: ≤12 nuqta uchun aniq (Held-Karp), ko'prog'ida 2-opt + or-opt evristika

Nuqtalar: CSV `nomi,kenglik,uzunlik`, JSON yoki GeoJSON; havola orqali `?src=URL` yoki `?points=Nomi,41.31,69.27|...`.

## Fayllar
- `index.html` — ilovaning o'zi
- `namuna-nuqtalar.csv` — Toshkentdagi 20 ta namunaviy nuqta (koordinatalar taxminiy)
