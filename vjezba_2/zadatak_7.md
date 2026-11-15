# Zadatak 7. - Kako radi event loop

Program počinje s `asyncio.run(main())`. U `main()` pomoću `asyncio.create_task()` definirana su tri timera. Prvi odbrojava od 3, drugi od 5, a treći od 7. Kad `main()` dođe do `await asyncio.gather(*timers)`, pauzira se i čeka da sva tri završe.

Prvi timer ispiše `3 sekundi preostalo...` i dođe do `await asyncio.sleep(1)`. Tu se pauzira na jednu sekundu. Za to vrijeme _event loop_ daje priliku drugom i trećem timeru da ispišu `5` i `7` i započnu svoje čekanje. Kad prođe otprilike sekunda, timeri su spremni za nastavak, pa redom ispišu sljedeće brojeve `2`, `4` i `6`. Nakon svakog ispisa opet čekaju jednu sekundu.

Timer i nakon ispisa broja `1` čeka još jednu sekundu, jer je `sleep(1)` unutar petlje. Tek onda izađe iz petlje, ispiše `Vrijeme je isteklo!` i njegov je zadatak dovršen. Prvi timer završi nakon otprilike 3 sekunde, drugi nakon 5, a treći nakon 7.

Dok god neki timer još radi ili čeka, `main()` ostaje na `gather()`. Kad završi i treći timer, `main()` se nastavi i dođe do kraja. Cijeli program traje oko 7 sekundi jer se čekanja triju timera preklapaju.