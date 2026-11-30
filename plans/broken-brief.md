# Design brief — Broken

Lane file: `/home/thatssoheil/.hermes/spotify/plans/broken-20261103.json`
Playlist id: `0YdYdYdm6bUtWOIRhplWZu`
Target length: **8 tracks**
Working BPM window: 127.0–135.5

## What this lane is
dub-electro / IDM at the bottom, vocal electro at the top. He hand-edited this lane once (kept Cignol, Jeigo, James Shinra; dropped the 2-step and garage edges). His strongest reaction yet was Radioactive Man — Sinkhole — and he replayed it the next morning and went looking for more of that artist. Grow toward that corner.

## What is in it right now (with measured tempo)
-  130.0 — Future State — Cignol  `2RfbLVeujUNMBB8t0C7vkY`
-  130.0 — Modularity — Cignol  `0ofzNL3FhJTrg8w2p2YUlg`
-  130.0 — I.Y.E.F.U — Jeigo  `0jLL3Ojz0JrljPHrmOJgh5`
-  130.0 — Illumination — Pugilist  `4t5YI7OEiTSFerOmNuG6TM`
-  131.0 — We Are Not Nothing — Jeigo  `6LYJyKogD0HMh7VyRyRqAM`
-  131.5 — Sinkhole — Radioactive Man, Chloé Raunet, Ali Love, Suade Bergemann  `04cEzo6rKcS8tITiRpayD1`

## Hard rules — a plan that breaks one is rejected by apply_plan.py
1. Only ids from the candidate pool below. Nothing may repeat: every id there has never been served.
2. Ordered by tempo, ascending. No step larger than 2.5 BPM.
3. At most two tracks by the same lead artist.
4. Track 1 is the thesis: it must announce the lane within ten seconds.
5. No compiler-style notes — the playlist has no notes field. Your reasoning goes in `rationale`.
6. Prefer artists already proven in his log over unknown names when all else is equal.

## The candidate pool (never served, measured tempo)

| bpm | track | artist | id |
|---|---|---|---|
| 127.1 | Scientist | ['Dopplereffekt'] | `6u7uzFcfZXL9AeV7KWorJ9` |
| 127.1 | Tool 1 - Mix Cut | ['Zeta Reticula'] | `1iaLD61QBVvPiuYAS5fWzp` |
| 127.9 | Odyssey | ['Jossy Mitsu'] | `28KIBEcvct9uCQ2gm5SEWw` |
| 127.9 | State Of Grace - Silicon Scally Rework | ['Swayzak', 'Silicon Scally'] | `5KoutNJZAGGihrevphv86g` |
| 127.9 | งั้นรักละ (Don’t wanna, But I Do) - เพลงประกอบซีรีส์ "ลัลล์ไม่ชอบไวน์ Enemies With Benefits" | ['Jan Ployshompoo', 'JingJing Yu'] | `4k27AhaJHEg2X7gFkPyyQv` |
| 128.0 | Breathe - Jossy Mitsu Remix | ['Elkka', 'Jossy Mitsu'] | `2ktdCpbHImOgw7dE4TD0QW` |
| 128.0 | Hot Bot | ['Nite Fleit'] | `1R10YWIc3qGjBNlsqAYo5k` |
| 128.0 | Nostalgia System Cache Dump | ['Client_03'] | `0yploXpGrjABP1my5oyV8O` |
| 128.0 | Polar - John Tejada Remix | ['Univac', 'John Tejada'] | `3HE6wE5yCOCU9qcYiNYbSY` |
| 128.0 | Proteus | ['Silicon Scally'] | `17R5gnmuGGgSaUVGaOdVPC` |
| 128.0 | Water Margin | ['Reedale Rise'] | `5sFGw5RFZshnmpC1tpSSK6` |
| 128.1 | Plastiphillia 2 | ['Dopplereffekt'] | `1XcqcFqbGS27KDskh8UJ1T` |
| 128.5 | Pornoactress | ['Dopplereffekt'] | `3w4GMecB6E8NXkzBfpDuiP` |
| 128.9 | Resonant Light | ['Reedale Rise'] | `6K5eGdrTXazR2e98hDkcw0` |
| 129.0 | Lean Before The Interview - Mixed | ['Jensen Interceptor', 'Assembler Code'] | `6K3qKJ9CVMcbUsVtpHk1mV` |
| 129.0 | Lucid Flow | ['Reedale Rise'] | `0tzdKYHh6uVbFNMJhQIgUh` |
| 129.0 | Pearl Leaf | ['Jeigo'] | `7tHr0ZuignrPodrXZWhcJc` |
| 129.6 | Mechanical Advantage | ['Datassette'] | `6zTO0Y58ZBd1ZMjH0EIX1X` |
| 130.0 | 1997 | ['Jossy Mitsu'] | `2f0lRSu8jgmghBGJHw60fO` |
| 130.0 | Addict | ['Radioactive Man'] | `7EXvLXBRxHl3yBCr83zoGf` |
| 130.0 | Amino | ['Silicon Scally'] | `488REhL9WYpb3iq3AXTcoQ` |
| 130.0 | Bonnet Bee | ['Radioactive Man'] | `4K35OiEUn2Izw31qoyv7y8` |
| 130.0 | Break The Chain | ['Vertical67'] | `7AKasNKBUKxNgstSkXwgK1` |
| 130.0 | Bug In Me System | ['Radioactive Man'] | `7yD4QluvUrfxJi9W5PJwXI` |
| 130.0 | Ceilometer | ['Plant43'] | `57zfFaJ138U8Y4YSxfVl3R` |
| 130.0 | Colourful Language | ['Radioactive Man'] | `3gh8xQh0cQjzNtpqbg5FRO` |
| 130.0 | Dark Dub (Scanone Vip) | ['Scanone'] | `2O14onb1HOBuF0OEqjOo9N` |
| 130.0 | Darkstar - The Hacker Remix | ['Morphology', 'The Hacker'] | `4Ov3X6U4cG7mLR4KaIE2xR` |
| 130.0 | Ectoplastic | ['Reptant'] | `4iBFh0tqdp8E1nW8nm1nwc` |
| 130.0 | End Point - Stenny & Andrea Remix | ['Peverelist', 'Kowton', 'Stenny', 'Andrea'] | `6f4zwq7D2pBcqqu19c5mnV` |
| 130.0 | Funk Spitter | ['Assembler Code', 'Jensen Interceptor'] | `0XKCsKLJ7UJKsVIMrefKAG` |
| 130.0 | Inhibitor | ['Silicon Scally'] | `2bRrS14BvmAjjM0vpx1cEJ` |
| 130.0 | Light Through a Birds Wing | ['Reedale Rise'] | `2r8Ggoa4lafQxHbPjo2AbC` |
| 130.0 | Littoral Zone | ['Reedale Rise'] | `7eJYCftql1UWNhRNqrLIQX` |
| 130.0 | Lumnisferatu | ['Zeta Reticula', 'Helga Neuer'] | `3BaMyHpR3DJNj116GaZXaa` |
| 130.0 | Null | ['Univac'] | `6xPdlLGANiLo5Z137CydAK` |
| 130.0 | OL Face You Got | ['Metrist'] | `0Ihe5LTFzSzBm1rwD4TGjG` |
| 130.0 | Otherside | ['Assembler Code', 'Jensen Interceptor'] | `6fnrZPSJdI8fULqAcuJazs` |
| 130.0 | Receptors | ['Silicon Scally'] | `1nk7wSRin4sUa2JCdYeVKa` |
| 130.0 | Reticulum | ['Zeta reticula'] | `1BFGIaYghEYMioJy9Uva0g` |
| 130.0 | Runner | ['Jensen Interceptor', 'Assembler Code'] | `0kIk64JIblLWwNpxl6ozbN` |
| 130.0 | Sonic Portal - Dexorcist Remix | ['Radioactive Man', 'The Dexorcist'] | `1Xz9c57i5GtIzsdovuJW4e` |
| 130.0 | Telepathic Unity | ['Cignol'] | `0mpW2jHnFRArTYPesLJ10F` |
| 130.0 | The Early Hours | ['Vertical67'] | `1xQqigoQNWJOE1BmmvbgTx` |
| 130.6 | Freq Accident - Mixed | ['Reptant'] | `7jnpD5B3b3tRUw0qlOTbK0` |
| 131.0 | Misaligned Logic | ['Cignol'] | `2SDprmOafpYrtFb2M8aVCc` |
| 131.0 | Pulse XV | ['Peverelist'] | `5S8pdwdr1GIeOQPbRmjxuE` |
| 132.0 | 2231 - Mixed | ['Jensen Interceptor', 'Assembler Code'] | `0hQPWrVJtDI7tvP7ZCU3M6` |
| 132.0 | Flickering Neon | ['Plant43'] | `3ikMDllLbnYs6koDICrMgy` |
| 132.0 | Fold | ['Assembler Code', 'Jensen Interceptor'] | `14TmkbR1USJVMlscOQn8RZ` |
| 132.0 | Formation Of Life | ['Zeta Reticula'] | `0zLmmSHWRQOZ8TVFPeoCHF` |
| 132.0 | Frozen State | ['Morphology'] | `5g0O4ifGz2TjwJdc6toc2p` |
| 132.0 | GJ 1214B | ['Plant43'] | `05xUyK76yHvgNhqzajp5Ck` |
| 132.0 | HRL6 | ['Assembler Code', 'Jensen Interceptor'] | `0mx2qvc5G3AuPfukBCp6YQ` |
| 132.0 | Head In The Clouds | ['Vertical67'] | `15VPizHNJtZlHxEX9nRDme` |
| 132.0 | Lektro City | ['Univac'] | `1eRLJrFULJt7eoJCjm1KZE` |
| 132.0 | Near Earth Objects | ['Cignol'] | `2m5IsJSy0FnmMtKE0680qB` |
| 132.0 | Ocean Of Space | ['Cignol'] | `51ziLl8MqtXp0Pqh5zkhSt` |
| 132.0 | Plankton | ['Morphology'] | `3bw9Epk1Dw4J4DOvQXWLgW` |
| 132.0 | Sample This | ['Univac'] | `4RlhNdWUYmoe2PGdZHFzhl` |
| 132.9 | Smoke Machine | ['Scanone'] | `5FPC1JLhBbrwKQ4yn94ALd` |
| 133.0 | Apex Predator | ['Privacy'] | `38igN6VW7c9pEvmYeX9usD` |
| 133.0 | Cavernous Bones | ['Plant43'] | `45W194l5TYyersZ0VGJney` |
| 133.0 | Caves of Steel - Convextion Remix | ['Interstellar Funk', 'Convextion'] | `7cKC6px09Iq0Im8XcvV2jV` |
| 133.0 | Closed for Subsidence | ['Jeigo'] | `3Xsc1DXpjuJF7xp5HX7oAI` |
| 133.0 | Hearts Beat In Silence | ['Plant43'] | `0sFNNBPCElTLZhqtUQwdOG` |
| 133.0 | Irreversible Cessation | ['Steffi', 'Convextion'] | `4zBUHciGgQHJXWb9qJAFKM` |
| 133.0 | Irreversible Cessation - Convextion Remix | ['Steffi', 'Convextion'] | `1WPyRc0lMENo48tWe7qpke` |
| 133.0 | The Vineyard - Convextion Remix | ['Florence', 'Convextion'] | `06lUNKFTFL1pU63KrZEiKU` |
| 133.4 | Every 7th Bullet (Ardisson Vip) | ['Scanone'] | `4ZeHfbdVPTdU481pefkbTd` |
| 134.0 | Basemodul A | ['Univac'] | `0kt4gOQahZxBAJnPbjLbc5` |
| 134.0 | Documented Contact | ['Zeta reticula'] | `6M8E9KiuH0KLhRFMwlWmaV` |
| 134.0 | Movie Stills | ['Vertical67'] | `6XIVuHkvIzGnZWoeJ67OQN` |
| 134.0 | Organizm Mechanizm | ['Reptant'] | `0C4xXnehUDeuOHsQUf7r9X` |
| 134.0 | Overflowering | ['upsammy'] | `75VpZsDKLdytihwwreAZUm` |
| 134.0 | Wavefile_Dayjob | ['Client_03'] | `0gmR9uKfKvpYwEJErCs3gU` |
| 134.4 | Superior Race | ['Dopplereffekt'] | `4I7ocWqAIdrn7zpNUBoP3P` |
| 134.4 | Superior Race | ['Dopplereffekt'] | `6DAHXd8wn5VagzVTDG9pvq` |
| 135.0 | Echoes | ['Jeigo'] | `76VzTfTQJ8TY7zMnkcObFf` |
| 135.0 | Managed Devices | ['Cignol'] | `7wzAVJyAy0wFVYEWsEcaYW` |
| 135.0 | Pinwheel | ['James Shinra'] | `2GbZCwtwYk72BqX4Pyh4i2` |
| 135.0 | Quidra | ['Morphology'] | `6vTlQyz9QXKR7KImATVOrS` |
| 135.0 | Reticulate - Original Mix | ['UMEK', 'Zeta Reticula'] | `0qXdfatxUjbo1BsgPnoDqt` |
| 135.0 | Rotorwerks | ['Assembler Code', 'Jensen Interceptor'] | `3YwICGCRLBS5tluow0RmLI` |
| 135.0 | Teogre | ['Morphology'] | `0HYmZacsr21DEuJsjrAFhZ` |
| 135.0 | Under The Counter | ['Radioactive Man'] | `3n1T4o9YybYzGw06iGceKG` |
| 135.0 | Woozy | ['Vertical67'] | `5JxSCGJnezYwG1vq1kz5DU` |
| 135.0 | XTX3 | ['Aloka'] | `1RsmUVfFi8PGR8OzC048pz` |
| 135.3 | Technic 1200 | ['Dopplereffekt'] | `7pIUtnk3nvmjEIG4uGoDZP` |

## Output contract
Write this JSON to `/home/thatssoheil/.hermes/spotify/plans/broken-20261103.json` and print nothing else:
```json
{
  "lane": "Broken",
  "playlist_id": "0YdYdYdm6bUtWOIRhplWZu",
  "rationale": "3-6 sentences: what shape you gave the lane and why, naming the evidence you used",
  "tracks": [{"id": "...", "bpm": 130.0, "name": "...", "artist": "...", "why": "one clause"}],
  "notes": "anything the executor should know, or empty"
}
```