# Konkurentni dohvat činjenica o mačkama

import asyncio
import aiohttp


async def dohvati_cinjenicu(klijent, broj_zahtjeva):
    odgovor = await klijent.get("https://catfact.ninja/fact")
    odgovor.raise_for_status()
    podaci = await odgovor.json()

    tekst = podaci["fact"]
    duljina = podaci["length"]

    print(f"Primljen odgovor za zahtjev {broj_zahtjeva}")
    return broj_zahtjeva, tekst, duljina


async def main():
    async with aiohttp.ClientSession() as klijent:
        korutine = [dohvati_cinjenicu(klijent, i) for i in range(1, 6)]
        rezultati = await asyncio.gather(*korutine)

    najdulja = rezultati[0]
    for rezultat in rezultati:
        if rezultat[2] > najdulja[2]:
            najdulja = rezultat

    broj_zahtjeva, tekst, duljina = najdulja
    print(f"\nNajdulja činjenica: {tekst}")
    print(f"Duljina: {duljina}")
    print(f"Broj zahtjeva: {broj_zahtjeva}")


asyncio.run(main())
