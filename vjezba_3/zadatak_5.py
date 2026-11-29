# Ponovni pokušaji nakon isteka vremena

import asyncio


trajanja_dohvata = [0.8, 0.6, 0.1]


async def dohvati_brzinu(pokusaj):
    trajanje = trajanja_dohvata[pokusaj - 1]
    await asyncio.sleep(trajanje)
    return 54


async def dohvati_s_ponavljanjem():
    najvise_pokusaja = 3
    odgoda = 0.5

    for pokusaj in range(1, najvise_pokusaja + 1):
        print(f"Pokušaj {pokusaj}/{najvise_pokusaja}")
        try:
            brzina = await asyncio.wait_for(dohvati_brzinu(pokusaj), timeout=0.3)
        except asyncio.TimeoutError:
            if pokusaj == najvise_pokusaja:
                print("Istek vremena. Kamera nije odgovorila. Odustajemo.")
                return None
            print(f"Istek vremena. Sljedeći pokušaj za {odgoda} s.")
            await asyncio.sleep(odgoda)
            odgoda *= 2
        else:
            print(f"Dohvat je uspio. Brzina: {brzina} km/h")
            return brzina


async def main():
    print("Prvi slučaj: treći dohvat traje 0.1 s.")
    await dohvati_s_ponavljanjem()

    trajanja_dohvata[2] = 0.8
    print("\nDrugi slučaj: treći dohvat traje 0.8 s.")
    await dohvati_s_ponavljanjem()


asyncio.run(main())

# U oba slučaja klijent je poslao tri zahtjeva, odnosno napravio tri pokušaja.
# Između pokušaja čekao je dva puta: 0,5 sekundi prije drugog i 1 sekundu
# prije trećeg pokušaja. Nakon trećeg pokušaja nema dodatnog čekanja.

