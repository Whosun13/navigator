# Navigator (web prototip)

Oddiy navigator (Qayerdan → Qayerga) va ko'p nuqtali aqlli marshrut: boshlanish (joylashuv yoki tanlangan joy) va tugash belgilanadi, oraliq joylar eng yaxshi tartibda tashrif buyuriladi.

Imkoniyatlar:
- Manzil va joy nomi bo'yicha qidiruv (Photon), xaritada belgilangan joyga avtomatik nom
- Avtomobil, piyoda, velosiped rejimlari; yo'ldan joygacha piyoda qism alohida rangda
- Navigatsiya rejimi: keyingi burilish, qolgan masofa va vaqt, yo'ldan chiqsa qayta hisoblash, ekran o'chmaydi
- Ovozli yo'riqnoma: o'zbekcha ovoz bo'lsa o'zbekcha, bo'lmasa ruscha
- "Bajarildi" belgisi, sinov rejimi (yurmasdan navigatsiyani ko'rish)
- Telefonda pastdan chiquvchi panel
- Barcha transport turlari vaqtini bir vaqtda solishtirish, marshrut qismlari chizig'i
- Kategoriya bo'yicha yaqin joylar (ovqat, dorixona, yoqilg'i…), qidiruv tarixi
- Navigatsiyada tasmalar ko'rsatkichi, tezlik va tezlik chegarasi; tungi rejim
- Jamoat transporti (avtobus + metro): 2–3 variant, piyoda/avtobus/metro qismlari rangda, filtrlar (faqat metro, kamroq piyoda, kamroq o'tkazish). Hammasi brauzerda, serversiz
- 400+ nuqta: masofalar parallel va faqat kerakli juftliklar uchun so'raladi, natija keshlanadi

Texnologiya: Leaflet + OpenStreetMap/CARTO, OSRM (routing.openstreetmap.de, bepul ommaviy server, faqat sinov uchun). Tartib: ≤12 joy uchun aniq (Held-Karp), ko'prog'ida 2-opt + or-opt; nuqtalar soni cheklanmagan.

Joylar: CSV `nomi,kenglik,uzunlik`, JSON yoki GeoJSON; havola orqali `?src=URL` yoki `?points=Nomi,41.31,69.27|...`.

## Fayllar
- `data/transit.js` — Toshkent avtobus yo'nalishlari, bekatlar va metro liniyalari (manba: opendata.tashkent.uz, 2024-09-13). `tools/build_transit.py` bilan qayta yaratiladi
- `index.html` — ilovaning o'zi
- `namuna-nuqtalar.csv` — Toshkentdagi 20 ta namunaviy nuqta (koordinatalar taxminiy)
