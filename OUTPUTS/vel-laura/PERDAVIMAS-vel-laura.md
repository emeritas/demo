# Vėl Laura · projekto perdavimas į naują pokalbį

> Šis dokumentas aprašo visą ankstesnio pokalbio darbą: prekės ženklą „Vėl Laura“, svetainę „Apsinuogink prieš save“, Facebook paketą, visus sprendimus, failus ir atvirus klausimus. Įklijuok jį (arba pridėk kaip failą) naujo pokalbio pradžioje ir parašyk: „Tęsiam nuo čia“.

---

## 0. Trumpai

- **Klientė:** Laura. Veda pirtis, asmenines sesijas ir moterų vidines keliones. Gyvena / veikia prie Alytaus (Arminų I k.).
- **Prekės ženklas:** **Vėl Laura**, šūkis **„Tyrinėtoja“**. Stilius „Naktis ir auksas“: minimalistinis, prabangus, natūralus.
- **Pagrindinis produktas:** 4 savaičių moterų vidinė kelionė **„Apsinuogink prieš save“**. Vyks 2027 m. vasario 6, 13, 20 ir 27 d. (šeštadieniais), Arminų I k., prie Alytaus. Tik 6 moterys, kaina 444 €.
- **Svetainė:** vieno failo HTML/CSS/JS. Bus talpinama adresu **https://wearehere.lt/vellaura/** (įkelia pats vartotojas per FileZilla).
- **Facebook:** paruoštas pilnas puslapio paketas (viršelis, profilis, aprašymai, 5 įrašai). Puslapį **facebook.com/vellaura** vartotojas kurs pats.
- **Repozitorija:** `emeritas/demo`, šaka `claude/dazzling-faraday-cdzphx`. Visi rezultatai yra aplanke `OUTPUTS/`. Push veikia.

---

## 1. Vartotojo darbo taisyklės (privalomos)

- Atsakyti **lietuviškai**.
- Prieš kiekvieną užduotį perskaityti visus `ABOUT ME/` aplanko failus (about-me, my-company). **Šioje repozitorijoje tokio aplanko nėra.** Jei atsiras, perskaityti.
- **Neskaityti** `OUTPUTS/`, `PROJECTS/`, `TEMPLATES/` aplankų, nebent vartotojas nukreipia į konkretų failą. Šis projektas yra `OUTPUTS/`, ir vartotojas pats prašo juos tvarkyti.
- Visus rezultatus saugoti `OUTPUTS/<projekto-pavadinimas>/`.
- Jei užduotis neaiški, klausti (AskUserQuestion). Nepilti vandens, neaiškinti per daug: atlikti ir pateikti darbą.
- Kalbant apie artefaktus, sakyti „sukūriau / atnaujinau“, **ne** „publikavau“.
- Vartotojo asmeninių duomenų (el. pašto ir pan.) nesiųsti į išorines paslaugas be leidimo.

## 2. Turinio apribojimai (iš Lauros dokumento)

- **Niekada** nevadinti Lauros psichologe ar psichoterapeute. Tekstuose paliekama jos frazė: „Nesu psichologė ar psichoterapeutė ir neapsimetu turinti visus atsakymus.“
- **Jokių gydymo ar išgijimo garantijų.** Formuluotės: „Ne stebuklą. Aiškumą ir drąsą.“; „Tai patyriminė savęs pažinimo kelionė - ne psichoterapija ir ne medicininė pagalba.“
- **Neišgalvoti faktų** (patirties metų, sertifikatų, atsiliepimų, terminų).
- **Jokios ezoterikos, „guru“ ar saldaus moteriškumo** vaizdinių.
- Brūkšnys tekstuose: **„-“**, ne „–“. Vartotojas paprašė visus „–“ pakeisti į „-“.

---

## 3. Prekės ženklas „Vėl Laura“

### 3.1 Kaip prieita prie galutinio varianto

1. v1 brandbookas vartotojui pasirodė „AI slop“.
2. Padaryta 3 krypčių koncepcijų lenta (`kryptys.html`). Išrinkta **B - eglutė**.
3. Prašymas: minimalistinis, prabangus, susietas su auksu, blizgesiu ir gyvybe. Taip gimė „Auksas ir gyvybė“ (`auksas/`).
4. Žodženklio raida: „VĖL LAURA“ → „VĖL Laura“ → **„Vėl Laura“** („vėl“ ne kursyvu).
5. Šriftų paieška:
   - `sriftai/`: 8 prabangūs šriftai; patiko 7 Aboreto ir 8 Tenor Sans.
   - `sriftai-2/`: tie patys su tarpų variantais.
   - `sriftai-3/`: ploni, panašūs į Aboreto, su mažosiomis raidėmis. Išrinktas **02 Josefin Sans ExtraLight**.
   - `josefin/`: tarpai, storis, kompozicijos ir 4 nuotaikos.
6. **Galutinis vartotojo pasirinkimas:** „atstumas 02, storis 200, nuotaika IV“. Tai reiškia raidžių tarpą **0.06em**, storį **200**, nuotaiką **„Naktis ir auksas“**.
7. Vėliau šūkis pakeistas iš „Tyrinėju“ į **„Tyrinėtoja“**.

### 3.2 Ženklas (eglutė)

- Trys „v“ = **vėl**, kamienas su pėda = **L**, taškas viršuje = **ė** taškas.
- SVG, viewBox `0 0 100 124`, linijos storis 2.6, apvalūs galai ir sujungimai:
  ```
  <path d="M50 30V108H64"/>          kamienas + pėda (L)
  <path d="M38 34L50 46L62 34"/>     viršutinė „v“
  <path d="M32 50L50 68L68 50"/>     vidurinė „v“
  <path d="M26 66L50 90L74 66"/>     apatinė „v“
  <circle cx="50" cy="15" r="4"/>    taškas
  ```

### 3.3 Žodženklis ir šriftai

- **Josefin Sans 200**, tracking 0.06em, „Vėl Laura“. Logotipo failuose užrašas paverstas kreivėmis (outlined).
- **„ė“ taškas** auksinis. CSS triukas: `.d` span su `linear-gradient(180deg, aukso spalva var(--cut), currentColor var(--cut))` ir `background-clip:text`. Josefin 200 reikšmės: ė → `--cut:30.7%`, Ė → `1.5%`.
- **Šūkis:** „TYRINĖTOJA“, Josefin Sans 300, didžiosiomis, tracking 0.5em.
- **Tekstui:** Inter (400/500/600).

### 3.4 Spalvos

| Pavadinimas | HEX | Paskirtis |
|---|---|---|
| Naktis | `#0d0c0a` | pagrindinis tamsus fonas |
| Žievė | `#151310` / `#1b1915` | tamsios kortelės |
| Linas | `#f5efe3` | šviesus fonas |
| Smėlis | `#ebe2d0` / `#d8cbb1` | antriniai šviesūs |
| Šampanas / Kremas | `#efe2c2` | tekstas ant tamsaus |
| Auksas | `#c9a45a` | pagrindinis akcentas |
| Medus | `#d9bd78` | akcentas ant tamsaus |
| Šviesus auksas | `#f2dea0` | blizgesys |
| Gilus auksas | `#8a6a2e` / `#a37b30` | akcentas ant šviesaus |
| Aukso rašalas | `#7a5c24` | smulkus auksinis tekstas ant šviesaus (kontrastas AA) |
| Samanos | `#1f4436` / `#163328` | gyvybė, žalia |
| Rašalas | `#1a1712` / `#463e33` | tekstas ant šviesaus |
| Prislopinta | `#6e6352` | antrinis tekstas (AA ant lino) |

Aukso gradientas: `linear-gradient(90deg,#8a6a2e 0%,#c9a45a 30%,#f2dea0 52%,#c9a45a 74%,#8a6a2e 100%)`.

### 3.5 Logotipo failai (20 SVG)

`OUTPUTS/vel-laura/knyga/logo/vel-laura-{vertical,horizontal,wordmark,mark,seal}-{dark,light,black,white}.svg`

- **vertical**: eglutė + „Vėl Laura“ + „TYRINĖTOJA“. Pagrindinė versija.
- **horizontal**: eglutė + „Vėl Laura“. Kasdieniam naudojimui, svetainės meniu.
- **wordmark**: tik užrašas.
- **mark**: tik eglutė.
- **seal**: antspaudas. Aplink ratą „VĖL LAURA · TYRINĖTOJA · VĖL LAURA · TYRINĖTOJA ·“, centre eglutė.
- **dark**: auksas ant nakties, **light**: ant lino, **black / white**: vienspalviai.

**Generatorius:** `OUTPUTS/vel-laura/tools/logo_final.py`. Reikia `pip install fonttools uharfbuzz`. Šriftai: `tools/fonts/jsfull200.ttf` ir `jsfull300.ttf` (Josefin Sans poaibis su raidėmis V,ė,l,L,a,u,r,T,Y,R,I,N,Ė,J,U,O,A,E,G,·). Paleidus `python3 tools/logo_final.py`, perrašomi visi 20 failų `knyga/logo/`. Jei reikia naujų raidžių, parsisiųsti Josefin per `fonts.googleapis.com/css2?family=Josefin+Sans:wght@200&text=...`.

### 3.6 Brandbookas v2

`OUTPUTS/vel-laura/knyga/index.html`. 11 skyrių: Esmė, Ženklas, Versijos, Zona, Spalvos, Šriftai, Fonai, Netinkamai, Pritaikymas, Balsas, Failai. Failų atsisiuntimas veikia per artefakto `downloads` galimybę.

---

## 4. Svetainė „Apsinuogink prieš save“

**Failai:** `OUTPUTS/apsinuogink-pries-save/`
- `index.html` (~110 KB, viskas viename faile)
- `assets/laura.jpg`: **šviečianti** Laura su žolynų vainiku (1087×1446)
- `assets/laura-pavargusi.jpg`: **pavargusi** Laura su megztiniu, prie kompiuterio (1087×1446). Kadras sutampa su šviečiančia.
- `assets/og.jpg`: dalinimosi nuotrauka (sena, šviečianti Laura)
- `assets/logo/`: vel-laura-horizontal-dark/light, vertical-dark, mark-dark
- `ikelimui/vellaura.zip`: paruoštas įkelti per FileZilla (aplankas `vellaura/`). **Po kiekvieno svetainės pakeitimo jį reikia sugeneruoti iš naujo.**

### 4.1 Sekcijos (iš viršaus)

1. **Hero:**
   - Meniu: horizontalus logotipas, 78 px kompiuteryje ir 56 px telefone.
   - Nuorodos: Apie mane / Kelionė / Pirtis / Praktiškai.
   - „Iki kelionės“ laikmatis su laikrodžiu (Europe/Vilnius, skaičiuoja iki 2027-02-06 10:00).
   - CTA mygtukas **„Pasikalbėkime“**.
   - Užrašas „Moterų vidinė kelionė · 2027 m. vasaris“, antraštė „Apsinuogink / prieš save“.
   - Mygtukai „Noriu į šią kelionę“ ir „Kaip vyks kelionė“. Apatinė juosta „Vasario 6 · 13 · 20 · 27“.
   - **Nutrynimo efektas** (žr. 4.2).
2. **Kas aš esu:** „O ką tu veiki?“, „TYRINĖJU.“ (Lauros žodis, specialiai paliktas). Tekstas ryškėja slenkant. Klausimų „burbulai“ ir sąžiningumo pastaba su eglute. Fone plona eglutė.
3. **Kelionės kryptis** (prisegta, 300vh): „Pažink. Priimk. Išdrįsk keisti.“ ir citata.
4. **Keturi šeštadieniai:** įžanga ir 4 prisegti skyriai su animacijomis:
   - 01 vasario 6: virvės paleidžiamos;
   - 02 vasario 13: vaidmenys nuskrenda;
   - 03 vasario 20: aprasojęs veidrodis;
   - 04 vasario 27: rievės „Priėmimas ir dėkingumas“.

   Šone datų juosta 02·06…02·27.
5. **Pirtis - patyrimo erdvė** (tamsi, su garų animacija ir auksiniu burbuliuku, kuris pulsuoja ir slenka kartu):
   - Citata „Kūnas dažnai pasako tai, ko protas dar nemoka įvardyti.“
   - Dvi pastraipos įžangos.
   - **Palyginimo lentelė** „Įprasta ritualinė pirtis“ ir **„Šioje kelionėje“**, 6 eilutės: Kodėl ateini, Ritualas, Kūnas, Jausmai, Kas šalia, Po pirties. Telefone paryškintuose laukeliuose užrašas „Šioje kelionėje“, o įprastos pirties tekstas prasideda „Įprastai:“.
   - Frazė „Įprastoje pirtyje išeini švaresnė. / Čia - arčiau savęs.“ (padidintas eilutės aukštis dėl Č varnelės).
   - Blokai „Ką pirtis moka nuo seno“ ir „Ką pridedame čia“ **ištrinti** vartotojo prašymu.
6. **Kaip aš vedu:**
   - „Švelnumas. Ir drąsa pasakyti tiesą.“ ir citata „Aš tavęs neteisiu…“.
   - **4 stichijų kortelės** (tamsios, auksinės ikonos nusipiešia): Vanduo I - Švelnumas tau; Žemė II - Atjauta patirtims (ikonoje dygsta eglutė); Ugnis III - Drąsa pasakyti tiesą; Oras IV - Neleisti slėptis nuo savęs.
   - Žalias blokas „Laisvė patirti savaip“.
7. **Ką išsineši:** 6 punktai ir moto „Tikrasis pokytis prasideda…“.
8. **Praktiškai:** tamsi kortelė su skaičiais 4 / 5-7 / 6 / 444 € ir fone eglute. 6 detalių kortelės (Kada, Kur, Tarp susitikimų, Bendrystė, Tik tau, Registracija - „Trumpas kvietimas“).
9. **Saugumas ir ribos:** 6 punktai su **eglutės ženkliukais** (vietoj varnelių).
10. **CTA:**
    - „O gal atėjo laikas?“, Lauros pažadas ir **kvietimo forma** (žr. 4.3).
    - Po forma eilutė „Vasario 6-27 d. · Arminų I k., prie Alytaus · 6 vietos · 444 €“.
    - Didelis blankus „Be kaukių.“ ir fone eglutė.
11. **Apačia:** didelis vertikalus logotipas (su „TYRINĖTOJA“) ir poraštė „© 2027 Vėl Laura · „Apsinuogink prieš save““.

Visur, kur anksčiau buvo lapelio ženkliukas, dabar maža auksinė eglutė (`#egls` simbolis).

### 4.2 Hero nutrynimo efektas („Nutrink nuovargį“)

- **Pagrindas:** pavargusi Laura, šiek tiek prigesinta (`grayscale(.45) brightness(.8)`).
- **Trynimas:**
  - kompiuteryje paspaudi pelę ir vedi; telefone vedžioji pirštu;
  - nuovargis nusitrina, o nutrinta vieta lieka šviečianti;
  - kur trini, sklinda auksinė šviesa ir auksinės dulkelės; kompiuteryje žymeklis yra auksinis žiedas.
- **Užuomina** su judančiu taškeliu: „Paspausk ir nutrink nuovargį“ (kompiuteryje) / „Vedžiok pirštu ir nutrink nuovargį“ (telefone). Po mygtukais: „Išlaisvink ją - paspausk ir nutrink nuovargį nuo nuotraukos“.
- **Įžanga:** po ~1,7 s per veidą pats perbėga trumpas brūkštelėjimas, kad būtų aišku, ką daryti.
- **Pilnas atsidengimas:** nutrynus ~40 % zonos, visa nuotrauka atsidengia per 1,8 s, su šviesos blyksniu ir dulkių pliūpsniu. Atsiranda užrašas „Ji visada buvo čia.“ (šį sakinį sugalvojo Claude, galima keisti).
- **Slinkimas žemyn:** sklandus perėjimas į šviečiančią (fade).
- **Telefone:** trynimo zona yra tik nuotrauka (viršutinė dalis, `touch-action:none`). Slinkti galima nuo teksto dalies, o atsidengus - ir nuo nuotraukos.
- **Prieinamumas:** paslėptas mygtukas „Atidengti šviečiančią Laurą“ (klaviatūrai).
- **Technika:** `<canvas id="reveal">` yra portreto viduje, todėl juda kartu su parallax. Kaukė kaupiama atskirame canvas; kiek nutrinta, matuojama 40×54 zondu.

### 4.3 Kvietimo forma

4 žingsniai ir padėka:
1. „Kaip galiu į tave kreiptis?“: vardas, mygtukas **„Eikim toliau“**.
2. „Malonu, {vardas}. Kas tave čia atvedė?“: 6 pasirinkimai, galima keli.
3. „Ko norėtum dabar?“: „Noriu užimti vietą“ / „Noriu pirma pasikalbėti“.
4. „Kaip man tave pasiekti?“: Paskambink / Parašyk laišką / Žinute, kontaktas, žinutė (nebūtina), sutikimas. Mygtukas **„Siųsti Laurai“**.
5. Padėka: „Ačiū, {vardas}. Tavo žinutė jau pas Laurą. Ji atsakys tau asmeniškai.“

**Kur siunčiama:**
- FormSubmit AJAX `https://formsubmit.co/ajax/lauravelyviene@gmail.com`, kopija (`_cc`) į `mitruleviciute1992@gmail.com`.
- Laiško tema „Nauja žinutė: Apsinuogink prieš save - {vardas}“, lentelė su vardu, noru, kas atvedė, susisiekimo būdu, kontaktu ir žinute.
- Jei nepavyksta, rodoma nuoroda į paruoštą `mailto:` laišką abiem adresams.

**Svarbu:** po pirmo tikro užpildymo į lauravelyviene@gmail.com ateis **FormSubmit aktyvavimo laiškas**. Jame reikia paspausti nuorodą. Po aktyvavimo galima gauti slaptą kodą vietoj el. pašto adreso kode, ir Claude jį įrašys. Artefakto peržiūroje forma gali neišsiųsti (blokuojamos išorinės užklausos), o tikrame domene turėtų veikti.

### 4.4 Skaitomumo (UX) pataisos

- Josefin 200 tik didelėms antraštėms (≥40px), vidutinio dydžio tekstai 300.
- `--muted` patamsintas iki `#6e6352`, `--cream-2` alpha .74, smulkiam auksiniam tekstui `#7a5c24`.
- Padidintas eilutės aukštis, `text-wrap:balance` antraštėms, fokuso rėmelis (`:focus-visible`).
- `main{overflow-x:clip}`, telefone nėra horizontalaus slinkimo.

### 4.5 Talpinimas

- Adresas: `https://wearehere.lt/vellaura/`. Failai keliami į `public_html/vellaura/` (arba `www/vellaura/`).
- Claude **negali** įkelti pats: debesies sesija neturi FTP priėjimo, o vartotojo kompiuteris prie sesijos neprijungtas. Vartotojas kelia per **FileZilla**.
- og: `og:image = https://wearehere.lt/vellaura/assets/og.jpg`, `og:url = https://wearehere.lt/vellaura/`.

---

## 5. Facebook paketas

**Aplankas:** `OUTPUTS/vel-laura/facebook/`
- `01-cover-1640x624.png`: viršelis. Logotipas ir „Apsinuogink prieš save · Moterų vidinė kelionė · 2027 m. vasaris“, dešinėje šviečianti Laura. Kompozicija centre (telefone kraštai nukerpami).
- `02-profilis-nuotrauka-720.png`: profilis su Lauros veidu (**rekomenduojamas**).
- `02b-profilis-zenklas-720.png`: profilis su eglute ant nakties.
- `post-1-pristatymas.png` … `post-5-kryptis.png`: 1080×1350 įrašų paveikslėliai.
- `facebook-paleidimas.md`: **visi tekstai** (nustatymai, bio, „Apie“, Messenger automatinis atsakymas ir DUK, renginys, 5 įrašų tekstai, pirmos savaitės planas).
- `index.html`: artefakto puslapis su atsisiuntimo ir kopijavimo mygtukais.
- `vel-laura-facebook.zip`: visi PNG ir MD.

**Pagrindiniai nustatymai:**
- Pavadinimas **Vėl Laura**, naudotojo vardas `vellaura` (atsarginiai: `vel.laura`, `vellaura.lt`).
- Kategorija: Viešas asmuo + Sveikata ir gerovė.
- Bio (94/101): „Tyrinėtoja. Vedu pirtis, asmenines sesijas ir moterų vidines keliones. Be kaukių. Be vaidmenų.“
- Mygtukas „Siųsti žinutę“, svetainė wearehere.lt/vellaura, vieta Alytaus r.

**Įrašai:**
1. Pristatymas „O ką tu veiki? Tyrinėju.“
2. Kelionė: pusė pavargusios, pusė šviečiančios; visos datos, kaina, nuoroda. **Prisegti.**
3. Pirtis „Įprastoje pirtyje išeini švaresnė. Čia - arčiau savęs.“
4. Kaip vedu „Aš tavęs neteisiu…“
5. „Pažink. Priimk. Išdrįsk keisti.“

**Generatorius:** `tools/fb.html` ir `tools/fb.js` (Playwright). `node tools/fb.js` iš naujo sugeneruoja visus PNG į `facebook/`.

**Facebook puslapis dar nesukurtas.** Claude negali valdyti vartotojo naršyklės iš debesies sesijos. Tam reikia **Claude in Chrome** plėtinio arba Claude darbalaukio programos su įtaisyta naršykle, ir pokalbis turi būti pradėtas ten. Prisijungti prie Facebook vis tiek turi pats vartotojas.

---

## 6. Artefaktai (claude.ai)

| Kas | Nuoroda | Slug |
|---|---|---|
| Svetainė „Apsinuogink prieš save“ | https://claude.ai/artifact/6kEgyK8zSb1wnT6SQPHmvc | `2e871c95-2215-42f8-9430-4de8b32e9655` |
| Brandbookas v2 | https://claude.ai/artifact/1SeASqTRonP4pawomYAWYo | `03947f25-dd5c-482b-82c9-74ea7de865a0` |
| Facebook paketas | https://claude.ai/artifact/2ppYCt2dbeqBWW5NVtN4Mg | `0ec66466-b47d-4e93-bd75-26c2f3cddd53` |
| Josefin tyrinėjimas | https://claude.ai/artifact/FacSLghkEHSEmbo7PyE861 | - |
| Šriftai 3 | https://claude.ai/artifact/Jtf1K6GB7nXrVaEvaxCASR | - |
| Šriftai 2 | https://claude.ai/artifact/3wp2v2Kb45JwfkqSG2CLM5 | - |
| Šriftai 1 | https://claude.ai/artifact/E53pYxyYWaAxZrzDDVvwgs | - |
| Auksas ir gyvybė | https://claude.ai/artifact/TkZKRnjJqGctNRjmN1GFnG | `d8a280f6…` |
| Kryptys (3 koncepcijos) | https://claude.ai/artifact/9Ty4ywpfniiim1SiPuwGnR | - |

Brandbookas ir Facebook paketas turi deklaruotą `downloads` galimybę. Prieš atnaujinant artefaktą: `list_files`, tada `publish_files` su `base_version`.

---

## 7. Failų žemėlapis

```
OUTPUTS/
├── apsinuogink-pries-save/        svetainė
│   ├── index.html
│   ├── assets/ (laura.jpg, laura-pavargusi.jpg, og.jpg, logo/)
│   └── ikelimui/vellaura.zip      įkelti per FileZilla
└── vel-laura/
    ├── PERDAVIMAS-vel-laura.md    šis failas
    ├── knyga/                     GALUTINIS brandbookas + logo/ (20 SVG)
    ├── facebook/                  Facebook paketas
    ├── tools/                     logo_final.py, fonts/, fb.html, fb.js
    ├── josefin/, sriftai*/        šriftų tyrinėjimai (istorija)
    ├── auksas/, kryptys.html      ankstesnės kryptys (istorija)
    └── index.html, logo/, assets/ v1 brandbookas (atmestas)
```

Repozitorija `emeritas/vellaura` buvo nukopijuota į sesiją (`/home/user/vellaura`, joje tik README.md). Į ją nieko neįkelta, vartotojas nenurodė, ką su ja daryti.

---

## 8. Atviri klausimai ir kiti žingsniai

1. **FormSubmit aktyvavimas:** po svetainės įkėlimo užpildyti formą bandymui ir paspausti aktyvavimo nuorodą Lauros pašte. Tada (nebūtina) pakeisti el. paštą kode slaptu kodu.
2. **Dalinimosi nuotrauka `og.jpg`** sena. Pasiūlyta pakeisti nauja (pvz., viršelio stiliumi); vartotojas dar neatsakė.
3. **Naršyklės skirtuko pavadinimas** „Apsinuogink prieš save · Laura · Moterų kelionė į save“. Pasiūlyta „… Moterų vidinė kelionė į save“; neatsakyta.
4. **„tyrinėju“ svetainėje** (blankus užrašas hero fone ir „TYRINĖJU.“ skiltyje „Kas aš esu“) palikta kaip Lauros žodžiai. Paklausta, ar keisti į „Tyrinėtoja“; neatsakyta.
5. **Facebook puslapio sukūrimas:** vartotojas kuria pats pagal `facebook-paleidimas.md`, arba naujame pokalbyje su Claude in Chrome.
6. **`emeritas/vellaura` repozitorija:** neaišku, ar ten dėti svetainę ar brandbooką.
7. Po kiekvieno svetainės pakeitimo **atnaujinti `ikelimui/vellaura.zip`** ir artefaktą.

---

## 9. Naudingi techniniai užrašai

- **Tikrinimas:** `python3 -m http.server <port>` aplanke ir Playwright skriptai (1440×900 kompiuteris, 390×844 / iPhone 13 telefonas). Tikrinti konsolės klaidas ir `scrollWidth` (horizontalų slinkimą).
- **Gradientinis tekstas** (`background-clip:text`) nukerpa lietuviškas varneles (Č, Š). Sprendimas: `display:inline-block; padding-top:.14-.18em` ir didesnis `line-height`.
- **`<use>` SVG simboliai:** `#egl` (storis per `--sw`), `#eglb` (fonams, taškas žiedu, su `pathLength=1` nusipiešimui), `#egls` (ženkliukams, storas).
- **Svetainės `.rv`** klasė = atsiradimas slenkant (IntersectionObserver).


---

## Atnaujinimas: pirtis yra kelionės širdis

Galiojantis šaltinis apie Laurą, kursą ir metodus: `OUTPUTS/vel-laura/kontekstas/Lauros_Kontekstas_Pirtis_Yra_Esme.md`. Jei kas nors šiame dokumente aukščiau jam prieštarauja, galioja jis, išskyrus datas (žr. žemiau).

- **Hierarchija:** pirtis → pirties ritualai → muzika, garsas ir tyla → kūnas ir pojūčiai → kvėpavimas, meditacija, rašymas, savistaba, pokalbiai → bendrystė. Laura yra vedlė, bet ne komunikacijos centras.
- **Nerašyti**, kad tai savęs pažinimo kursas su pirties elementais. „Gydanti“ - tik kaip patyrimo apibūdinimas, be pažadų.
- **Svetainės tvarka dabar:** hero → pirtis → 4 ritualai → kryptis → kas aš esu → kaip vedu → ką išsineši → praktiškai → ribos → forma.
- **Pasiūlymai, kuriuos Laura dar turi patvirtinti:** keturios „Pirties ritualas“ eilutės prie savaičių (sukurtos pagal savaičių temas, ne Lauros žodžiai).
- **Datos:** kontekste įrašytas sausis (9, 16, 23, 30), svetainėje ir Facebook palikti vasario šeštadieniai (6, 13, 20, 27) pagal ankstesnį prašymą.
- **Facebook:** įrašai 6-9 pridėti, bio ir „Apie“ perrašyti. Puslapio ID 61597643049780. Įkelti reikia ranka.
