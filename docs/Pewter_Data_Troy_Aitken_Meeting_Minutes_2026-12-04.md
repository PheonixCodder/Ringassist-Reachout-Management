# Meeting minutes: Pewter Data x FRAG Games & RingAssist

- Date: December 4, 2026 (8:00 AM ET / 6:00 PM PKT)
- Attendees:
  - Troy Aitken, Managing Partner, Pewter Data (`troy@pewterdata.com`)
  - Shehriyar Kamal, Director, FRAG Games Private Limited (`shehriyar@frag-games.com`)
  - Ubaidullah, Operations, RingAssist (`ubaidullah@ring-assist.net`)
- Reference slide deck: [FRAG Games Codebase & Gameplay Portfolio](https://docs.google.com/presentation/d/1FGW2cLUngkeb_LSBdn17TiOIS8iSeXe4OGc9RpNoIho/edit?slide=id.frag_intro_2026#slide=id.frag_intro_2026)

## 1. Mutual NDA, licensing model, and lab de-confliction

- Shehriyar Kamal signed the Mutual NDA between Pewter Data and FRAG Games Private Limited (`eSignatures`) during the call.
- Pewter Data licenses game repositories on a non-exclusive, game-by-game basis so FRAG Games and Pewter can place eligible codebases across two to three frontier AI labs simultaneously. Larger codebases with higher contributor counts take priority because acquisition effort is similar regardless of game size.
- Active frontier buyers are licensing first-party source code for AI model training only; game titles, branding, and art assets are not reused in external commercial games.
- Under Pewter Data's Data Evaluation Agreement (DEA), Pewter notifies FRAG Games within 5 days of every downstream lab shown the material so FRAG can flag any pre-existing direct conversations.
- Under NDA, Troy noted active buyer demand across OpenAI, xAI, Cognition, Mistral, and partner channels within the a16z network. Shehriyar noted FRAG's active engagement with Turing so both sides keep submissions de-conflicted.

## 2. Title-by-title IP ownership and build readiness

| Title | First-party studio LOC | Git contributors | IP & AI licensing status | Sample & test readiness |
| :--- | :---: | :---: | :--- | :--- |
| Life in Willowdale: Farm Adventures | 428,522 | 15 | FRAG own IP / cleared codebase | Wave 1: Ready now (build + 3 test runs complete) |
| Epic of Battles History (EBoH) | 254,517 | 8 | FRAG own IP | Wave 1: Ready now (build + 3 test runs complete) |
| Dastaan: Kingdoms of Seven Rivers | 124,062 | 29 | FRAG own IP | Wave 1: Ready now (build + 3 test runs complete) |
| Arkborne | 69,673 | 13 | FRAG own IP | Wave 1: Ready now (build + 3 test runs complete) |
| Antara: Raiders & Royals | 526,505 | 42 | Co-owned with UK partner (aligned in principle; co-owner confirms on quote) | Wave 2: Expediting test suite (~1 to 1.5 days/game) |
| Warring Tribes | 375,244 | 29 | Co-owned with same UK partner (aligned in principle) | Wave 2: Expediting test suite |
| Sandbox Survival | 346,912 | 20 | Core game engine is FRAG own IP (delivered as unbranded engine codebase) | Wave 2: Expediting test suite |
| Dope War 2 (DopeWarz) | 290,559 (net unique) | 32 | Full codebase ownership & AI training rights held by FRAG Games | Wave 2: Expediting test suite |
| Storyour: Mr. President | 98,313 | 6 | FRAG own IP | Wave 2: Expediting test suite |
| Night Claws (shared FRAG engine) | 91,676 | 4 | FRAG own IP multi-game engine codebase | Wave 2: Expediting test suite |
| Realms of Light | 21,610 | 10 | FRAG own IP | Wave 2: Expediting test suite |
| Tales of Feorh & Steampunk Warlords | 38,049 combined | 5 / 9 | FRAG own IP, older Unity versions | Parked for now pending older Unity rebuild |

- Completed Wave 1 verification packages already include a runnable Windows gameplay build, the run log file matching gameplay video, and three codebase tests per build documenting what each test checks, expected outcome, and test result.

## 3. Additional private datasets beyond gaming

- Troy noted active frontier lab mandates in physical component manufacturing (CAD and Revit files), robotics, 3D spatial visualization, LiDAR and simulation data, and specialized engineering verticals (such as aerospace and microchips).
- Shehriyar shared four private, non-public dataset verticals available across FRAG and RingAssist's partner network once Pewter shares its active buying list:
  1. CAD design files and commercial SaaS / software engineering repositories from partner software studios within the group.
  2. Private, de-identified diagnostic medical imaging and physician notes from partner hospital systems and laboratories in Pakistan and the UK (100,000+ studies, not publicly accessible).
  3. Private English-language legal case files and law-firm archives from Pakistan (English Common Law jurisdiction, spanning decades of records scanned and redacted to buyer specification).

## 4. Agreed next steps

### Pewter Data (Troy Aitken)
1. Send the Data Evaluation Agreement (DEA) covering sample review and the 5-day downstream lab disclosure notice.
2. Send Pewter Data's sample intake form and technical rubric for runnable Windows builds and test logs.
3. Share Pewter Data's active 15+ category dataset buying list across CAD/Revit, robotics, spatial, and complex technical domains.
4. Provide indicative per-title non-exclusive quotes (and an optional soft LOI if helpful) upon reviewing Wave 1 samples, followed by firm buyer quotes within 48 hours to 2 weeks (with next-day or Net-7 payment terms on fast-moving lab deals).

### FRAG Games & RingAssist (Shehriyar Kamal, Widad Kamran, Ubaidullah)
1. Review and execute the DEA upon receipt (listing active direct engagements under Section 4.1 Excluded Buyers), and hold all source/sample uploads until Pewter shares the private Dropbox link.
2. Scope representative one-level Win64 builds + matching editable Unity projects (following Pewter's sample brief structure adapted for Unity, with exact `ProjectSettings/ProjectVersion.txt` strings, plugin/server notes, and SHA-256 manifests) across the 4 Wave 1 own-IP titles (`Life in Willowdale`, `Epic of Battles History`, `Dastaan`, and `Arkborne`).
3. Expedite internal test runs (~1 to 1.5 days per title) across the larger Wave 2 codebases (`Antara`, `Warring Tribes`, `DopeWarz`, and the unbranded `Sandbox Survival` engine) for rolling submission.
4. Provide the initial multi-vertical network inventory below matching Pewter Data's active buyer demand list.

## 5. Initial inventory matching Pewter Data's buying brief

| Category | Short description | Rights owner / authority | Country of origin | File formats & engine | Approx. counts & volume | Record history |
| :--- | :--- | :--- | :---: | :--- | :--- | :---: |
| Unity game projects (Wave 1 + Wave 2) | 11 cleared/co-owned multi-contributor Unity titles (`Life in Willowdale`, `EBoH`, `Dastaan`, `Arkborne` ready first; `Antara`, `Warring Tribes`, `DopeWarz`, unbranded `Sandbox Survival` engine, `Storyour`, `Night Claws`, `Realms of Light` next) | FRAG Games Private Limited (own IP; UK co-owner aligned on `Antara` & `Warring Tribes`) | Pakistan | Unity C#, Git + LFS, Win64 builds, `ProjectVersion.txt` per repo | `2.74M` first-party studio LOC, `52` repos, `44,575` commits, `352` PRs, `~292 GB` Git+LFS | `2018` to `2026` |
| Unreal Engine 5 & 3D archives | Wholly owned realistic and semi-realistic 3D game environments and modular asset packs | US partner AAA 3D studio (finder's-fee licensing authorization) + partner game studios | United States & Pakistan | Unreal Engine 5 (`.uproject`, `.uasset`), FBX, source textures | `100+` UE5 environments & `10,000+` 3D assets | `2015` to `2026` (`10+` yrs) |
| Enterprise software & connected records | Commercial SaaS & web/backend repositories paired with PR reviews, issue tickets, tests, and team chat logs | Partner software engineering firms under group network | Pakistan | TypeScript/Next.js, C#, Go, Python, Git, Jira/Slack exports | Multiple production SaaS codebases (`50k` to `500k+` LOC per repo) | `2016` to `2026` |
| 3D CAD parts & 2D building schematics | Native non-US 3D mechanical/component part files and 2D architectural, electrical & HVAC drawing sets in English | Partner engineering, fabrication & MEP design firms (scoping per-firm inventory) | Pakistan (English documentation) | STEP, IGES, SolidWorks, AutoCAD DWG/DXF, Revit RVT, PDF | Scoping exact part & sheet counts per partner firm | Multi-year archives |
| Legal archives & medical imaging | Private English common-law case files (scanned/redacted) & non-public diagnostic imaging with radiology reports | Partner top-tier Pakistani law firm & UK/Pakistan hospital/lab networks (via RingAssist) | Pakistan & United Kingdom | Scanned PDF/text (English) & DICOM (X-ray, MRI, CT, Ultrasound) + reports | `100,000+` imaging studies; `100,000+` legal case records | `10+` years |

