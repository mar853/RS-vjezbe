# Istek vremena i obrada iznimki

import asyncio


async def dohvati_brzinu(kamera_id):
    if kamera_id == 1:
        await asyncio.sleep(0.2)
        return 48
    elif kamera_id == 2:
        await asyncio.sleep(2)
        return 65
    elif kamera_id == 3:
        await asyncio.sleep(0.1)
        raise ConnectionError("Kamera nije dostupna.")
    elif kamera_id == 4:
        await asyncio.sleep(0.4)
        return 52


async def obradi_ocitanje(kamera_id):
    try:
        brzina = await asyncio.wait_for(dohvati_brzinu(kamera_id), timeout=1)
        return kamera_id, brzina, None
    except asyncio.TimeoutError:
        return kamera_id, None, "Istek vremena čekanja."
    except ConnectionError as e:
        return kamera_id, None, str(e)


async def main():
    kamera_ids = [1, 2, 3, 4]
    korutine = [obradi_ocitanje(kamera_id) for kamera_id in kamera_ids]
    rezultati = await asyncio.gather(*korutine)

    uspjesne_brzine = []
    for kamera_id, brzina, razlog in rezultati:
        if brzina is not None:
            print(f"Kamera {kamera_id}: {brzina} km/h")
            uspjesne_brzine.append(brzina)
        else:
            print(f"Kamera {kamera_id}: {razlog}")

    if uspjesne_brzine:
        prosjek = sum(uspjesne_brzine) / len(uspjesne_brzine)
        print(f"Prosječna brzina: {prosjek:.1f} km/h")
    else:
        print("Nema uspješnih očitanja. Prosječnu brzinu nije moguće izračunati.")


asyncio.run(main())


# Ako sve četiri kamere zakasne, program će za svaku ispisati
# "Istek vremena čekanja".