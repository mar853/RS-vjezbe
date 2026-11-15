import asyncio


async def dohvati_podatke():
    await asyncio.sleep(3)
    podaci = [broj for broj in range(1, 11)]
    print("Podaci dohvaćeni.")
    return podaci


if __name__ == "__main__":
    print(asyncio.run(dohvati_podatke()))
