import asyncio

baza_korisnika = [
    {"korisnicko_ime": "mirko123", "email": "mirko123@gmail.com"},
    {"korisnicko_ime": "ana_anic", "email": "aanic@gmail.com"},
    {"korisnicko_ime": "maja_0x", "email": "majaaaaa@gmail.com"},
    {"korisnicko_ime": "zdeslav032", "email": "deso032@gmail.com"},
]

baza_lozinka = [
    {"korisnicko_ime": "mirko123", "lozinka": "lozinka123"},
    {"korisnicko_ime": "ana_anic", "lozinka": "super_teska_lozinka"},
    {"korisnicko_ime": "maja_0x", "lozinka": "s324SDFfdsj234"},
    {"korisnicko_ime": "zdeslav032", "lozinka": "deso123"},
]


async def autorizacija(korisnik, lozinka):
    await asyncio.sleep(2)
    korisnicko_ime = korisnik["korisnicko_ime"]

    for zapis in baza_lozinka:
        if zapis["korisnicko_ime"] == korisnicko_ime and zapis["lozinka"] == lozinka:
            return f"Korisnik {korisnicko_ime}: Autorizacija uspješna."

    return f"Korisnik {korisnicko_ime}: Autorizacija neuspješna."


async def autentifikacija(korisnik):
    await asyncio.sleep(3)
    korisnicko_ime = korisnik["korisnicko_ime"]
    email = korisnik["email"]

    for zapis in baza_korisnika:
        if zapis["korisnicko_ime"] == korisnicko_ime and zapis["email"] == email:
            return await autorizacija(zapis, korisnik["lozinka"])

    return f"Korisnik {korisnicko_ime} nije pronađen."


async def main():
    korisnik = {
        "korisnicko_ime": "zdeslav032",
        "email": "deso032@gmail.com",
        "lozinka": "deso123",
    }
    rezultat = await autentifikacija(korisnik)
    print(rezultat)


if __name__ == "__main__":
    asyncio.run(main())
