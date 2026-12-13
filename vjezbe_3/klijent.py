import asyncio
import aiohttp
import time


BASE_URL = "https://fipubot.unipu.hr/rs3"


# Zadatak 1 – Dohvat očitanja jedne kamere
async def dohvati_ocitanje(sesija, token, kamera_id):
    async with sesija.get(
        f"{BASE_URL}/kamere/{kamera_id}/ocitanje",
        headers={"Authorization": f"Bearer {token}"},
        params={"interval": "jutro"},
    ) as odgovor:
        odgovor.raise_for_status()
        return await odgovor.json()


# Zadatak 1 – Ograničavanje broja istodobnih zahtjeva
async def dohvati_sa_semaforom(sesija, token, kamera_id, semafor):
    async with semafor:
        return await dohvati_ocitanje(sesija, token, kamera_id)


async def main():
    # Zadatak 0.4 – Prijava i dohvat tokena
    email = input("Studentski email: ")
    lozinka = input("Lozinka: ")

    async with aiohttp.ClientSession() as sesija:
        async with sesija.post(
            f"{BASE_URL}/auth/login",
            json={
                "unipu_email": email,
                "lozinka": lozinka,
            },
        ) as odgovor:
            odgovor.raise_for_status()
            podaci = await odgovor.json()
            token = podaci["access_token"]

        print("Prijava je uspjela.")

        # Zadatak 0.6 – Dohvat i ispis popisa kamera
        async with sesija.get(
            f"{BASE_URL}/kamere",
            headers={"Authorization": f"Bearer {token}"},
        ) as odgovor:
            odgovor.raise_for_status()
            kamere = await odgovor.json()

        for kamera in kamere:
            print(f"{kamera['kamera_id']} — {kamera['grad']} — {kamera['ulaz']}")

        # Zadatak 1 – Sekvencijalni dohvat
        rezultati = []

        pocetak = time.perf_counter()

        for kamera in kamere:
            ocitanje = await dohvati_ocitanje(sesija, token, kamera["kamera_id"])
            rezultati.append(ocitanje)

        trajanje = time.perf_counter() - pocetak

        print(f"Sekvencijalno: {trajanje:.3f} s")
        print(f"Broj uspješnih očitanja: {len(rezultati)}")

        # Zadatak 1 – Konkurentni dohvat, najviše 2 aktivna zahtjeva
        semafor = asyncio.Semaphore(2)

        pocetak = time.perf_counter()

        rezultati = await asyncio.gather(
            *(
                dohvati_sa_semaforom(sesija, token, kamera["kamera_id"], semafor)
                for kamera in kamere
            )
        )

        trajanje = time.perf_counter() - pocetak

        print(f"Konkurentno, najviše 2 zahtjeva: {trajanje:.3f} s")
        print(f"Broj uspješnih očitanja: {len(rezultati)}")

        # Zadatak 1 – Konkurentni dohvat, najviše 6 aktivnih zahtjeva
        semafor = asyncio.Semaphore(6)

        pocetak = time.perf_counter()

        rezultati = await asyncio.gather(
            *(
                dohvati_sa_semaforom(sesija, token, kamera["kamera_id"], semafor)
                for kamera in kamere
            )
        )

        trajanje = time.perf_counter() - pocetak

        print(f"Konkurentno, najviše 6 zahtjeva: {trajanje:.3f} s")
        print(f"Broj uspješnih očitanja: {len(rezultati)}")


asyncio.run(main())
