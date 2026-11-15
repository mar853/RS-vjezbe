import asyncio


async def secure_data(podaci):
    await asyncio.sleep(3)
    return {
        "prezime": podaci["prezime"],
        "broj_kartice": hash(str(podaci["broj_kartice"])),
        "CVV": hash(str(podaci["CVV"])),
    }


async def main():
    osjetljivi_podaci = [
        {"prezime": "Antić", "broj_kartice": "0000000000000001", "CVV": "001"},
        {"prezime": "Ivić", "broj_kartice": "0000000000000002", "CVV": "002"},
        {"prezime": "Šimić", "broj_kartice": "0000000000000003", "CVV": "003"},
    ]
    zadatci = [asyncio.create_task(secure_data(podaci)) for podaci in osjetljivi_podaci]
    rezultati = await asyncio.gather(*zadatci)

    for rezultat in rezultati:
        print(rezultat)


if __name__ == "__main__":
    asyncio.run(main())
