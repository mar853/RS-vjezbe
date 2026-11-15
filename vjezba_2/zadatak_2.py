import asyncio


async def dohvati_korisnike():
    await asyncio.sleep(3)
    return [
        {"id": 1, "ime": "Josipa"},
        {"id": 2, "ime": "Marko"},
    ]


async def dohvati_proizvode():
    await asyncio.sleep(5)
    return [
        {"id": 1, "naziv": "Laptop"},
        {"id": 2, "naziv": "Mobitel"},
    ]


async def main():
    korisnici, proizvodi = await asyncio.gather(
        dohvati_korisnike(),
        dohvati_proizvode(),
    )
    print("Korisnici:", korisnici)
    print("Proizvodi:", proizvodi)


if __name__ == "__main__":
    asyncio.run(main())
