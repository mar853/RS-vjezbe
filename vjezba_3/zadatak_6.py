# Pouzdan dohvat činjenica o mačkama

import asyncio
import aiohttp


simulacija = True
pokusaji_simulacije = {}


async def simuliraj_dohvat(broj_zahtjeva):
    pokusaji_simulacije[broj_zahtjeva] = pokusaji_simulacije.get(broj_zahtjeva, 0) + 1
    pokusaj = pokusaji_simulacije[broj_zahtjeva]

    if broj_zahtjeva == 2 and pokusaj == 1:
        await asyncio.sleep(3)
    else:
        await asyncio.sleep(0.1)

    if broj_zahtjeva == 5:
        raise aiohttp.ClientResponseError(
            request_info=None,
            history=(),
            status=503,
            message="Service Unavailable",
        )

    tekst = f"Simulirana činjenica o mačkama za zahtjev {broj_zahtjeva}."
    return broj_zahtjeva, tekst, len(tekst)


async def dohvati_cinjenicu(klijent, broj_zahtjeva):
    if simulacija:
        return await simuliraj_dohvat(broj_zahtjeva)

    async with klijent.get("https://catfact.ninja/fact") as odgovor:
        odgovor.raise_for_status()
        podaci = await odgovor.json()
        return broj_zahtjeva, podaci["fact"], podaci["length"]


async def dohvati_s_ponavljanjem(klijent, broj_zahtjeva, semafor):
    najvise_pokusaja = 3
    odgoda = 0.5

    for pokusaj in range(1, najvise_pokusaja + 1):
        async with semafor:
            print(f"Zahtjev {broj_zahtjeva}: pokušaj {pokusaj}/{najvise_pokusaja}")
            try:
                rezultat = await asyncio.wait_for(
                    dohvati_cinjenicu(klijent, broj_zahtjeva), timeout=2
                )
            except asyncio.TimeoutError:
                razlog = "Istek vremena čekanja."
            except aiohttp.ClientResponseError as e:
                razlog = f"HTTP pogreška {e.status}."
                if e.status != 503:
                    return broj_zahtjeva, pokusaj, None, razlog
            except aiohttp.ClientError as e:
                return broj_zahtjeva, pokusaj, None, f"Mrežna pogreška: {e}"
            else:
                broj, tekst, duljina = rezultat
                return broj, pokusaj, tekst, None

        if pokusaj == najvise_pokusaja:
            return broj_zahtjeva, pokusaj, None, razlog

        print(f"Zahtjev {broj_zahtjeva}: {razlog} Novi pokušaj za {odgoda} s.")
        await asyncio.sleep(odgoda)
        odgoda *= 2


async def main():
    if simulacija:
        print("Simulacija dohvata")
    else:
        print("Dohvat sa stvarnog API-ja")

    semafor = asyncio.Semaphore(3)
    async with aiohttp.ClientSession() as klijent:
        korutine = [dohvati_s_ponavljanjem(klijent, i, semafor) for i in range(1, 9)]
        rezultati = await asyncio.gather(*korutine)

    dohvaceno = 0
    neuspjesno = 0
    ukupno_pokusaja = 0

    print("\nRezultati:")
    for broj, pokusaji, tekst, razlog in rezultati:
        ukupno_pokusaja += pokusaji
        if tekst is not None:
            dohvaceno += 1
            print(f"Zahtjev {broj}, broj pokušaja {pokusaji}: {tekst}")
        else:
            neuspjesno += 1
            print(f"Zahtjev {broj}, broj pokušaja {pokusaji}: neuspjeh – {razlog}")

    print(f"\nDohvaćeno činjenica: {dohvaceno}")
    print(f"Neuspješnih zahtjeva: {neuspjesno}")
    print(f"Ukupno pokušaja: {ukupno_pokusaja}")


asyncio.run(main())
