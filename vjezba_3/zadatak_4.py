# Ograničavanje broja aktivnih zahtjeva

import asyncio
import time


aktivni_zahtjevi = 0
najvise_aktivnih = 0


async def obradi_zahtjev(broj_zahtjeva, semafor):
    global aktivni_zahtjevi, najvise_aktivnih

    async with semafor:
        aktivni_zahtjevi += 1
        najvise_aktivnih = max(najvise_aktivnih, aktivni_zahtjevi)
        print(f"Zahtjev {broj_zahtjeva}: početak obrade, aktivnih: {aktivni_zahtjevi}")

        await asyncio.sleep(1)

        aktivni_zahtjevi -= 1
        print(f"Zahtjev {broj_zahtjeva}: kraj obrade, aktivnih: {aktivni_zahtjevi}")


async def main():
    global aktivni_zahtjevi, najvise_aktivnih

    for ogranicenje in [3, 4]:
        aktivni_zahtjevi = 0
        najvise_aktivnih = 0
        semafor = asyncio.Semaphore(ogranicenje)

        broj_grupa = 8 // ogranicenje

        if 8 % ogranicenje != 0:
            broj_grupa += 1
        procjena = broj_grupa * 1
        print(f"\nOgraničenje: {ogranicenje} aktivna zahtjeva")
        print(f"Očekivano trajanje: oko {procjena} s")

        pocetak = time.perf_counter()
        korutine = [obradi_zahtjev(i, semafor) for i in range(1, 9)]
        await asyncio.gather(*korutine)
        trajanje = time.perf_counter() - pocetak

        print(f"Najveći broj aktivnih zahtjeva: {najvise_aktivnih}")
        print(f"Ukupno trajanje: {trajanje:.3f} s")


asyncio.run(main())


# Ukupno trajanje procjenjujemo tako da broj zahtjeva podijelimo ograničenjem
# konkurentnosti, rezultat zaokružimo naviše jer i posljednja nepotpuna grupa
# zahtijeva cijelu sekunudu obrade te pomnožimo trajanjem jedne obrade.

# Ograničenje 3: zahtjevi se obrađuju u tri grupe (3 + 3 + 2),
# pa izvođenje traje oko 3 sekunde.

# Ograničenje 4: zahtjevi se obrađuju u dvije grupe (4 + 4),
# pa izvođenje traje oko 2 sekunde.
