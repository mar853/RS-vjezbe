Pokretanje iz mape `vjezbe_3` uz instaliranu biblioteku `aiohttp`: python klijent.py

| Način dohvata | Izmjereno trajanje (s) | Broj uspješnih očitanja |
|---|---:|---:|
| Sekvencijalno | 2.181 | 6 |
| Konkurentno, najviše 2 aktivna zahtjeva | 1.068 | 6 |
| Konkurentno, najviše 6 aktivnih zahtjeva | 0.410 | 6 |

Konkurentni dohvat traje kraće jer se čekanja odgovora preklapaju, a najkraće trajanje postiže se sa šest istodobnih zahtjeva.
