# Simulacija slanja i obrade zahtjeva

import asyncio
import time


async def posalji_zahtjev(kamera_id, trajanje):
    print(f"Slanje zahtjeva kameri {kamera_id}")
    await asyncio.sleep(trajanje)
    print(f"Primljen odgovor kamere {kamera_id}")
    return kamera_id


async def main():
    print("Predviđanje: sekvencijalno oko 6 s, konkurentno oko 3 s.")

    print("\nSekvencijalno:")
    pocetak = time.perf_counter()

    await posalji_zahtjev(1, 3)
    await posalji_zahtjev(2, 1)
    await posalji_zahtjev(3, 2)

    print(f"Trajanje: {time.perf_counter() - pocetak:.3f} s")

    print("\nKonkurentno:")
    pocetak = time.perf_counter()

    rezultati = await asyncio.gather(
        posalji_zahtjev(1, 3),
        posalji_zahtjev(2, 1),
        posalji_zahtjev(3, 2),
    )

    print(f"Trajanje: {time.perf_counter() - pocetak:.3f} s")
    print(f"Rezultati: {rezultati}")


asyncio.run(main())

# Konkurentno odgovori stižu redom 2, 3, 1, jer kamere imaju različita
# trajanja obrade.
# asyncio.gather() ipak vraća [1, 2, 3] jer čuva redoslijed predanih korutina,
# ne redoslijed njihova završetka.