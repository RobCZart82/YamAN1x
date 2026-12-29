## Hordozható DSP-diagnosztika — jelölt, 2026-12-29

A #529 beolvadt (1e64ecb). A [mérési útmutató](DSP_DELIVERY.md) alapján
másik gépen is megismételhető a 12 próba. Következik az m[2] és az
akkumulátor vizsgálata a 494. lépésnél, majd az r66 és r68 követése
a 457. és 486. lépésnél. A REAPER-hang még nincs igazolva.

## Az r76 és a t1 utolsó írásai — beolvadt (#529), 2026-12-29

A #528 beolvadt (e92cf62). A 466. és 499. lépésben olvasott két nulla
külön írásból származott (457 és 486). Az 502. és 504. lépés a 494.
lépésből kapott nullát a t1-en keresztül. Következik az m[2] és az
akkumulátor vizsgálata a 494. lépés előtt, majd az r66 és r68 követése
a 457. és 486. lépésnél. A hardverhűség és a REAPER-hang még nincs igazolva.

## Szorzótényezők és bemeneti regiszterek — beolvadt (#528), 2026-12-29

A #527 beolvadt (3263d98). Az 502-es és 504-es lépés egyaránt a végig
nulla t1-et használta. A 466-os és 499-es lépés az r76-ból nullát
olvasott. A 466-os lépésben a t5 csak 100-as leütési sebességnél tért
el nullától. Következik a t1 írásainak és a két olvasást megelőző
utolsó r76-írásoknak a külön vizsgálata. A hardverhűség és a REAPER-hang
még nincs igazolva.

## A kimenet előtt beérkező regiszterértékek — beolvadt (#527), 2026-12-29

A #526 beolvadt (e0e5f09). Mindkét NVRAM-profilban az 502-es és 504-es
lépésből nulla érkezett az r77 és r79 regiszterbe a végső szorzás előtt.
A szorzótényezők és az r92, r94 bemeneti értékei is nullák voltak.
Következik a szorzótényezők forrásának és az r92, r94 utolsó írásainak
azonosítása. A hardverhűség és a REAPER-hang még nincs igazolva.

## MIDI-válasz két NVRAM-kezdőállapottal — beolvadt (#526), 2026-12-29

A #525 beolvadt (eba6d05). A 2297ED címen 127-tel indítva a 100-as
leütés a 0. chip 507-es együtthatóját 32767-ről 430-ra módosította.
A bemenet indulását követő 600 mintában mindkét chip néma maradt.
Következik az r77 és r79 utolsó írásainak visszakövetése az 507-es
és 509-es lépéstől mindkét kezdőállapotban. Az alapérték változatlan.
A hardverhűség és a REAPER-hang még nincs igazolva.

## Egyeztetett üresjárati NVRAM-próbák — beolvadt (#525), 2026-12-29

A #524 beolvadt (726e849). A megfigyelésre bővített MAME kutatási változata
mindkét helyi eredményt azonos ciklusban írta a 23841A címre. A 127-es
próbaérték gyári eredete nem igazolt. Következik a DSP-írások és a kimenet
vizsgálata mindkét kezdőállapottal üresjáratban, majd 0 és 100 leütési
sebességgel. Az alapérték változatlan. A hardverhűség és a REAPER-ben
hallható hang továbbra is nyitott kérdés.

## A megőrzött bájt és az együttható — beolvadt (#524), 2026-12-29

A #523 beolvadt (2deb9e8). Nullákkal indítva a firmware nullát olvasott
és írt vissza a 2297ED címen. A helyi kontrollpróbában a 127-es kezdőérték
megmaradt, és a 23841A címre nulla helyett 32767 került. Következik a két
kezdőállapot összevetése a rögzített MAME-verzión, majd a DSP-írások
követése MIDI-bemenettel, üresjáratban és nulla leütési sebességgel.
Az alapérték változatlan. A gyári állapot, a hardverhűség és a hang még
nincs igazolva.

## A nullázás előtti adatforgalom — beolvadt (#523), 2026-12-28

A #522 (e01286e) után a következő méréshez együtt használható a
`--observe-data-window=6145236:6145668` és a
`--observe-startup-prefix=6145200:6145668`. A 2297ED körüli műveleteket
két lépésmérettel kell összevetni, majd a MAME induló és mentett
NVRAM-állapotával ellenőrizni. Új firmware-mérés és hangigazolás még
nincs. A kezdőértékek változatlanok.

## A DSP-együtthatók nullázását megelőző másolás — beolvadt (#522), 2026-12-22

A #521 beolvadt (56283a0). Mind a négy ellenőrzés sikerült a PR-en és
a főágon. A Codex nem jelzett hibát. Mindhárom helyi próbában a 045452
címen futó utasítás a 2297ED címről másolt nullával írta felül a 2298D5
címen lévő 127-et. A 2297ED első olvasása már nullát adott. Következik
a 6145236 és 6145668 ciklus közti feldolgozás vizsgálata és a kezdeti,
illetve mentett állapot összevetése az eredeti MAME-mel az alapértékek
módosítása előtt. A hang és a hardverhűség még nincs igazolva.

## A nullázás előtti RAM-írások — beolvadt (#521), 2026-12-21

Az #520 beolvadt (ae89538). Mind a négy ellenőrzés sikerült a PR-on
és a főágon. A Codex nem talált hibát. Mindhárom kísérleti profilban
a firmware a 2298D5 címen lévő 127-et nullára cserélte az együtthatók
első nullázása előtt. A két forrásszóba is nullát írt. Következik a
045452 című írás adatforrásának összevetése a 057350 című kezdeti
írással. A 04B81E című íráshoz vezető kapcsolatot külön kell igazolni.
Hallható hang és hardverhűség még nincs igazolva.

## Az együtthatók forrásai — beolvadt (#520), 2026-12-20

Az #519 beolvadt (7cca49e). Mind a négy ellenőrzés sikerült a PR-on
és a főágon. A Codex nem talált hibát. Az első nullázások értéke a
238416 és 23841A RAM-címekről érkezett. A 100-as leütési sebességű
próbában a 2298D5 címen olvasott nulla után a vezérlés a 04C17E
címre ugrott. Következik a három cím utolsó írásainak követése az
indulástól, külön kezelve az érintetlen memóriát és a beírt nullát.
A néma DSP-bemenetek oka és a hallható hang még nincs igazolva.

## Az együtthatók nullázása — beolvadt (#519), 2026-12-20

Az #518 beolvadt (438f7ae). Mind a négy ellenőrzés sikerült a PR-on
és a főágon. A Codex nem talált hibát. A firmware a 0. chip 507-es és
509-es együtthatóját 32767-re állította, majd mindkettőt lenullázta.
100-as leütési sebességnél az 507-eshez ismét nullát írt. Következik
a 0565BE és 0564BE című írások adatforrásának és hívóinak összevetése
a 056068 című írással. A nulla bemenetek okát külön kell vizsgálni.
A hang és a hardverhűség még nincs igazolva.

## A kimenet előtti utolsó szorzások — beolvadt (#518), 2026-12-20

Az #517 beolvadt (a955773). Mind a négy ellenőrzés sikerült a PR-on
és a főágon. A Codex nem talált hibát. A kísérleti RXD1-próbában a
3-as és a 27-es cellát utoljára író szorzások együtthatói és bemeneti
regiszterértékei is nullák voltak. Következik a 0. chip 507-es és 509-es
lépéséhez tartozó címválasztás és együtthatóírás követése indulástól,
az automatikus címléptetéssel és a későbbi módosításokkal együtt.
A bemeneti regiszterek eredetét külön kell vizsgálni. A hang és a
hardverhűség még nincs igazolva.

## Regiszterek felülírása és kimeneti cellák — beolvadt (#517), 2026-12-20

Az #516 beolvadt (a7db9f5). Mind a négy ellenőrzés sikerült a PR-on
és a főágon. A Codex nem talált hibát. A kísérleti RXD1-próbában a
79-es regiszter három szorzatot módosított, a 83-as két összeadásban
szerepelt. A 88-as változó értékét olvasás előtt felülírta a DSP.
Az öt kimeneti cella írásai mindkét kontrollal megegyeztek. Következik
a 3-as és 27-es cella kimenet előtti utolsó írásainak vizsgálata a
mintahatárokon át, az operandusok és az írás forrásának ellenőrzésével.
Hallható hang még nincs igazolva.

## A burkológörbék hatása a számításokra — beolvadt (#516), 2026-12-20

Az #515 beolvadt (9213ad9). Mind a négy ellenőrzés sikerült a PR-on
és a főágon. A Codex nem talált hibát. A kísérleti 48 kHz-es RXD1
próbában a 100-as leütési sebesség a 285158. mintán változtatta meg
az akkumulátort, a 285159. mintától a regiszterírásokat is.
Profilonként mind a 2670 kimeneti írás nulla volt. Következik a 79-es,
83-as és 88-as regiszter olvasásának követése felülírás előtt, majd
a szorzatok útja a kimenetig. A hang és a hardverhűség még nem igazolt.

## Burkológörbék és néma kimenet — beolvadt (#515), 2026-12-20

A #514 beolvadt (8dbc577). Mind a négy ellenőrzés sikerült a PR-on és a
főágon. A Codex nem jelzett hibát. A kísérleti 48 kHz-es RXD1-próbában
a 285158. mintától három burkológörbe változása jutott el a 0. chip
DSP-memóriájába. A 285156–285180. mintákon mind a hat kimeneti írás
mintánként nulla volt. Az 1. chip nem írt a soros kimenetre. Következik
az első számítások vizsgálata a cellák felülírása előtt, hosszabb időn át,
mindkét kontrollal. A hang és a hardverhűség még nincs igazolva.

## RXD1 és a burkológörbék — beolvadt (#514), 2026-12-20

A #513 beolvadt (d885214). Mind a négy ellenőrzés sikerült a PR-on és a
főágon. A Codex nem jelzett hibát. A kísérleti 48 kHz-es modellben
100-as leütési sebességnél a 285158. mintán változott a 0. chip 6-os
és 1-es burkológörbéje. A 285090–285180. minták között mindkét chip
kimenetén nulla csúcsértéket mértünk. Következik a két jel útjának
vizsgálata a betöltött DSP-programban a kimeneti írásokig, üresjárati
és nulla sebességű kontrollal. Hallható hang még nincs igazolva.

## RXD1 leütési sebesség és VOP3-írások — beolvadt (#513), 2026-12-20

A #512 beolvadt (0f95740). Mind a négy ellenőrzés sikerült a PR-on és a
főágon. A Codex nem jelzett hibát. A firmware a hangjegyet a memóriába
másolta. A vizsgált időszakban csak 100-as leütési sebességnél írt a
0x440056 címre. Mindkét lépésközzel egyeztek a mérések a MAME-mal.
Következik a kiválasztott VOP3-csatornák és a regiszterírások hatásának
követése az első mintavételig, üresjárati és nulla sebességű kontrollal.
Az alapbeállítás RXD0 marad. A fizikai bekötés és a hang még nincs igazolva.

## RXD1-megszakítások — beolvadt (#512), 2026-12-20

A #511 beolvadt (bf3d16b). Mind a négy ellenőrzés sikerült a PR-on és a
főágon. A Codex nem jelzett hibát. A bemenet előtti szakasztól az 57-es
vektor mindhárom visszatéréséig mindkét lépésközzel egyeztek a vizsgált
adatok a MAME-mal. Következik a Note On útja a firmware pufferétől az
első VOP3-írásokig, üresjárattal és nulla leütési sebességgel összevetve.
Az alapbeállítás RXD0 marad. A fizikai bekötés és a hang még nincs igazolva.

## MIDI-bemenetek összevetése — beolvadt (#511), 2026-12-20

A #510 beolvadt (815e8a8). Mind az öt ellenőrzés sikerült a PR-on és a
főágon. A Codex nem jelzett hibát. Mindkét futási lépésközzel egyezett
a MAME-mal az üresjárat, az RXD0 és az RXD1 vizsgált 61, 61 és 51
utasításindítása. A három SCI1-adatolvasás csak RXD1-en jelent meg.
Következik a bemenet előtti CPU-állapot, a megszakításkérés, az elfogadás
és a visszatérés közvetlen összevetése. A fizikai bekötés és a hang még
nincs igazolva. Az alapértelmezés továbbra is RXD0.

## Elkülönített RXD1-próba — beolvadt (#510), 2026-12-20

A #509 beolvadt (c124fac). Mind a négy ellenőrzés sikerült a PR-on és a
főágon. A Codex nem jelzett hibát. Csak az RXD1-en fogadta el a CPU
háromszor az 57-es vektort és olvasta ki a 90 3C 64 bájtokat. Az első
megszakításkezelő a 95 005 128. ciklusban indult. Az alapértelmezés RXD0
marad. Következik a három azonos időzítésű próba a rögzített, műszerezett
MAME-ban az első eltérésig. A fizikai bekötés és a hang még nincs igazolva.

## MIDI-bemenet — beolvadt (#509), 2026-12-19

A #508 beolvadt (2929a49). Mind az öt PR-ellenőrzés és a főág három
munkafolyamata sikerült. A Codex nem jelzett hibát. A [kapcsolási rajz](midi-input-milestone.md)
az RXD1-re utal, a lábkiosztási táblázat az RXD0-t jelöli. Az eredeti
MAME-ban nincs bekötve a MIDI. Mindkét mentett futásban 45 utasításindítás
és az SCI1 engedélyező írása egyezett a műszerezett MAME eredményével.

Következik a külön választható RXD1-próba más SCI1-forgalom nélkül.
Az üresjáratot és a két bemenetet azonos Note On időzítéssel az első
vételi eltérésig hasonlítjuk össze. Az alapbeállítás változatlan, hang még nincs igazolva.

## Megszakított hívások és ugrások — beolvadt (#508), 2026-12-19

A #507 beolvadt (90ee4ab). Az öt PR-ellenőrzés és a főág három munkafolyamata
sikeres volt. A Codex nem talált hibát. Mindkét helyi futás 21 238 utasításkezdete
egyezett a rögzített MAME adataival. A #505 hat tisztázatlan hívásából három
a 0x03D980, három a 0x03D582 címről indult. Mindkét megszakított ugrás a
0x03C79E címen folytatódott a 72 111 286. és a 73 628 058. ciklusban.
Három hosszabb út érintette a 0x000E68 címet. A regiszterek, a veremmutató
és a jelzőbitek mind a nyolc esetben a várt állapotba kerültek.

Beolvadás és sikeres főági ellenőrzés után külön kell vizsgálni az SCI0
beállítását. A következő vételi próba előtt össze kell vetni a MIDI-bemenet
bekötését a rögzített MAME és az elérhető hardverdokumentáció alapján.
A MIDI-vétel és a hang még nincs igazolva.

## Visszatérés a választófüggvényből — beolvadt (#507), 2026-12-19

A #506 beolvadt (cf44b90). Az öt PR-ellenőrzés és a főág három munkafolyamata
sikeres volt. A Codex nem talált hibát. Mind a 13 418 alternatív hívás öt
megfigyelési pontja egyezett a rögzített MAME és mindkét helyi futás között.
Az 5, 8, 10, 18, 27 és 28 értékekhez rendre 272, 296, 312, 316, 334 és 356
ciklus tartozott. Az utolsó visszatérés a 76 522 152. ciklusban történt.
Az 5 000 000–89 999 999. ciklus közötti 91 írás mind az SCI1-re irányult,
az első a 86 732 524. ciklusban. A hívások tehát közvetlenül nem írtak
SCI-regisztert. A RAM későbbi hatása és a 104 páratlan veremmutató fizikai
címzése még tisztázandó.

Beolvadás és sikeres főági ellenőrzés után a #505 hat megszakításból való
visszatérését és két megszakított folytatását kell tisztázni, majd külön
vizsgálni az SCI0 beállítását. A MIDI-vétel és a REAPER-hang még nyitott.

## A 8-as eset — beolvadt (#506), 2026-12-19

Az #505 beolvadt (8632710). Az öt PR-ellenőrzés és a főág három munkafolyamata
sikeres volt. A Codex a 775dfd9 változatban nem talált hibát. A javított
változathoz nem érkezett új automatikus értékelés. Nem maradt nyitott észrevétel,
és nem volt kötelező jóváhagyás.

Mindkét helyi futás 356 utasításkezdete egyezett a rögzített MAME adataival.
A 8-as eset a 76 520 816. ciklusban indult, a 0x03C826 címre ugrott, majd
296 ciklus után a 0x03D586 címen folytatódott. A regiszterek és az utasítások
alapján a két RAM-írás célja 0x2298DB (0x2A) és 0x2298DA (0x01).
A mérési időszakban egyik SCI-csatornán sem láttunk írást.

Beolvadás és sikeres főági ellenőrzés után az 5, 10, 18, 27 és 28 értékeket
kell követni az SCI-írásig vagy a visszatérésig. A megszakítások, a MIDI-vétel
és a hang vizsgálata még nyitott.

## A választófüggvény hívásai — beolvadt (#505), 2026-12-19

A #504 beolvadt (233899a). Az öt PR-ellenőrzés és a főág három munkafolyamata
sikeres volt. A Codex nem talált hibát. A 90 millió ciklus alatt a 0x03C734
címen mind a 65 549 belépés egyezett a rögzített MAME és mindkét helyi futás
között. Négy hívási helyről 65 543 belépés történt, hat esetben a megszakításból
visszatérés miatt a hívó még ismeretlen. Az 1 értéket 52 129 esetben a 0x03C79E
cím követte, kétszer a 0x0015B8. A további 13 418 esetben a végrehajtás
a 0x03C74A címen folytatódott (5, 8, 10, 18, 27 vagy 28).

Beolvadás és sikeres főági ellenőrzés után mind a hat értéknél követni kell az
SCI-írásokat vagy a visszatérést, elsőként az egyetlen 8-as esetet a 76 520 816.
ciklustól. A megszakításokat külön kell vizsgálni. Az SCI0-vétel és a hang még nyitott.

## Az SCI1 elágazását vezérlő bájt — beolvadt (#504), 2026-12-19

A #503 beolvadt (40e05a9). Mind az öt PR-ellenőrzés és a főág három munkafolyamata
sikeres volt. A Codex nem talált hibát. Mindkét helyi futás 276 utasításkezdete
egyezett a rögzített MAME adataival. A 76 549 136. ciklusban a 0x03D57E címen
az R0L az ER2 + 4 címről (0x0C7EF4) kapja az 1 értéket. Hat ciklussal később
az ER0 értéke 0x00007E01, és a visszatérésig változatlan. A címet az utasításból
és a regiszterekből számoltuk ki. Külön buszolvasási napló nem készült.

Beolvadás és sikeres főági ellenőrzés után a korlátos indítás során a 0x03C734
összes megfigyelt hívását kell összevetni a hívó, a bemeneti bájt és az ugrási cél
szerint. Az SCI0 elérése, a MIDI-vétel és a REAPER-hang még nyitott.

## SCI1-visszatérés és elágazás — beolvadt (#503), 2026-12-19

Az #502 beolvadt (7399ead). Az öt PR-ellenőrzés és a főág három munkafolyamata
sikeres volt. A Codex nem talált hibát. Mindkét helyi futás egyezett a rögzített
MAME nyolc utasításkezdetével a 76 549 244. és a 76 549 268. ciklus között.
Visszatéréskor az E0 már nulla volt. A 0x03C740 címen az E5 értéke nulla maradt.
Az R0L értéke az R5L-be, majd visszakerült. A 0x03C746 címen az 1-gyel való
összehasonlítás beállította a Z jelzőbitet, így az ugrás célja 0x03C79E lett.

Beolvadás és sikeres főági ellenőrzés után meg kell keresni az ER0 utolsó
írását a 0x09A6D4 visszatérés előtt, az azonos értékű írásokat is figyelve.
A visszatérési cím veremolvasása, az SCI0-vétel, a hardveregyezés és a REAPER-hang még nyitott.

## Az SCI1 veremírása — beolvadt (#502), 2026-12-19

Az #501 beolvadt (489e631). Mind az öt PR-ellenőrzés és a főág három
munkafolyamata sikeres volt. A Codex nem talált hibát. A rögzített MAME
és mindkét helyi futás szerint a 0x09A6C8 címen a 76 547 472. ciklusban
induló MOV.L az ER5 értékét (1) mentette az ER7 (0x23019A) + 16 címre.
A két szó 8 és 10 ciklus múlva került a 0x2301AA és 0x2301AC címre.
A végrehajtás a 0x09A6CE címen folytatódott változatlan regiszterekkel és 00 CCR-rel.

Beolvadás és sikeres főági ellenőrzés után az E0 eredetét kell követni
a 0x03C740 címen, ahol az E5 azonos értéket kap, majd ellenőrizni kell
a 0x03C748 elágazást. Az SCI0-vétel, a hardveregyezés és a REAPER-hang még nyitott.

## Az SCI1 veremszavainak írása — beolvadt (#501), 2026-12-19

Az #500 beolvadt (5ea3ab4), minden ellenőrzés sikeres, a Codex nem talált hibát.
A MAME és mindkét natív mérés szerint a 0x2301AA és 0x2301AC címre írt
0000 és 0001 szót 68 ciklussal később olvasta a processzor. A megfigyelt
PC 0x09A6CE. Beolvadás és sikeres főági tesztek után az író utasítás és
a bemeneti regiszterek azonosítása következik. Az SCI0 és a hang még nincs igazolva.

## Aktív következő lépés — az SCI1 veremszavak követése

A #499 beolvadt `ccf181dafe18883f53b0fd302480d4cc801a4d4f` commitként,
mindhárom főági ellenőrzés sikeres. Mindkét natív futtatás egyezik a
rögzített MAME-mel az E5 utolsó megfigyelt értékváltozásánál. A 0x09A694
hosszú betöltés a 0x2301AA és 0x2301AC címről 00000001 értéket olvas,
így E5=0000 és R5=0001. A 0x03C748 BEQ a 0x03C79E címre folytatódik.
[Mérési napló](DEVELOPMENT_LOG.md#sci1-e5-origin--2026-12-19-candidate).

A jelölt ellenőrzése és felülvizsgálata hátravan. A következő lépés a két
veremszó korábbi írásainak vagy kezdeti állapotának követése. A teljes
indítás, az SCI0, a MIDI feldolgozása, a fizikai időzítés és a REAPER-hang
még nincs igazolva. A ROM változatlan és helyi marad.

## Aktív következő lépés — az SCI1 forrásszó követése

A #498 beolvadt `f2c74a6a15673007fa2107f79daedec7e1ce3794` commitként,
a három főági ellenőrzés sikeres. A jelöltben öt utasításindítás és a
regiszterek mindkét natív futtatásban egyeznek a MAME-mel. Az E5 értéke
R0-ba kerül, az alsó bájtra 7F maszkolás következik, majd R0L-ből az ER4
címre történik az írás. A folytatás 0x03C8F8. A beolvadás után az E5
korábbi eredetét és az íráshoz vezető ágat kell követni. A teljes indítás,
az SCI0, a MIDI feldolgozása, a fizikai időzítés és a REAPER-hang még
nincs igazolva. A ROM változatlan és helyi marad.

## Aktív következő lépés — az SCI1 forrásbájt írója

A #497 beolvadt `72912a5d3357cb804fd0244da18f272bf71b904e` commitként,
a három főági ellenőrzés sikeres. A jelöltben mindkét natív futtatás és a
rögzített MAME egy 00 írást mutat a 0x2298FF címre a 76 549 276. ciklusban
(0x03C7A4 exponált PC), majd a kiválasztott olvasást a 86 732 206. ciklusban.
A beolvadás után az író utasítást és bemeneteit kell követni. A teljes
indítás, az SCI0, a MIDI feldolgozása, a fizikai időzítés és a REAPER-hang
még nincs igazolva. A ROM változatlan és helyi marad.

A #496 beolvadt `77d089eaa5ad5fd2d74b6fb3ec6a0fa7ccd62496` commitként,
a főági ellenőrzések sikeresek. A jelöltben négy utasításindítás és két
buszművelet egyezik a rögzített MAME-referenciával mindkét natív futtatásban.
A 0x00CE2A utasítás 00 bájtot olvas a 0x2298FF címről, majd a 0x00CE30
utasítás a 0x2301D1 címre írja. [Mérési napló](DEVELOPMENT_LOG.md#sci1-writer-input-and-continuation--2026-12-19-candidate).

A jelölt beolvadása és a főági ellenőrzések után vizsgáljuk meg a forrásbájt
korábbi írását vagy a kezdeti NVRAM-értéket. Az SCI0 engedélyezése, a teljes
indítás, a MIDI feldolgozása, a fizikai időzítés és a REAPER-hang még nincs
igazolva. A ROM maradjon változatlan és helyi.

## Aktív következő lépés — az SCI1 bemenet írójának követése

A #495 beolvadt, a főági ellenőrzések sikeresek. A jelölt mindkét natív
futtatásban 3 813 írást és az utolsó 00 értékű írást rögzítette. Az
exponált PC 0x00CE34, az írás ciklusa 86 732 212, az olvasásé 86 732 226.
[Mérési napló](DEVELOPMENT_LOG.md#sci1-caller-operand-origin--2026-12-19-candidate).

A beolvadás után az utolsó írás bemenetét és a tényleges író utasítás
címét kell követni. Az SCI0 engedélyezése, a teljes indítás és az első hang
még nincs igazolva.

## Aktív következő lépés — az SCI1 feltétel bemenete

A #494 beolvadt, a főági ellenőrzések sikeresek. A jelöltben öt
utasításindítás, a regiszterek és a 0x2301D1 címről olvasott 00 bájt mindkét
natív futtatásban egyezett a MAME-referenciával. A nulla jelző beállt, a
folytatás 0x00CE56. [Mérési napló](DEVELOPMENT_LOG.md#sci1-caller-condition-and-operand--2026-12-19-candidate).

A beolvadás után a bájt eredetét kell vizsgálni a megfelelő NVRAM-profilban.
Az SCI0 engedélyezése, a teljes indítás és az első hang még nincs igazolva.

# Az első REAPER-hang terve — magyar összefoglaló

## Aktív következő lépés — az SCI1 beállítás előtti feltétel

A #493 beolvadt, a főági ellenőrzések sikeresek. A jelöltben 85
utasításindítás és egy SCI1 SCR=70 írás egyezett mindkét natív futtatásban a
rögzített MAME-referenciával. Az írás ciklusa 86 732 524.
[Mérési napló](DEVELOPMENT_LOG.md#sci1-caller-path-before-setup--2026-12-18-candidate).

A jelölt beolvadása után a 0x00CE40 feltétel bemenetét és folytatását kell
összevetni. Az SCI0-hoz vezető út, a MIDI feldolgozása és a hang még nincs
igazolva.

## Aktív következő lépés — az SCI1 beállítás előtti hívó vizsgálata

A #492 beolvadt, a főági ellenőrzések sikeresek. A jelöltben 45
utasításindítás és az SCI1 SCR=70 írás mindkét natív futtatásban egyezett
a MAME-referenciával. Az írás a 86 732 524. ciklusban történt.
[Mérési napló](DEVELOPMENT_LOG.md#sci1-setup-dispatch-control--2026-12-18-candidate).

A jelölt beolvadása után a 0x00F124 előtti hívó feltételét kell összevetni.
Az SCI0 vételének engedélyezése, a MIDI feldolgozása és a hang továbbra
sincs igazolva.

A kétciklusos kontroll és a MAME mintavételezett nyoma 6,5 millió ciklusnál még egyezett, 6,6 milliónál már eltért. [Development log](DEVELOPMENT_LOG.md#startup-timing-gap-bracket--2026-12-03).

A kétciklusos kontroll és a rögzített MAME ugyanabban a ciklusban lépett ki a korai indítási ciklusból. Az időzítőindításig mért eltérés később keletkezik. [2026-12-02](DEVELOPMENT_LOG.md#early-startup-loop-exit--2026-12-02).

Az első TSTR-íráshoz igazított 43 utasításindítás egyezett a MAME-referenciával. Az eltérés már az írás előtt felhalmozódott. [2026-12-01](DEVELOPMENT_LOG.md#first-tstr-relative-timing--2026-12-01).

A kétciklusos kontroll és a rögzített MAME indítási nyoma a 4800. ciklusig egyezik. A következő mérés a korai ismétlődő szakaszból való kilépést és az első időzítőindítást hasonlítja össze. [2026-12-01](DEVELOPMENT_LOG.md#startup-loop-timing-comparison--2026-12-01).

A kétciklusos ROM- és NVRAM-kontrollban az első 367 utasításindítás címe, kódja, jelzőbitje és ciklusszáma egyezett a rögzített MAME-nyommal. [2026-12-01](DEVELOPMENT_LOG.md#two-cycle-startup-prefix-comparison--2026-12-01).

A 0x000A4A előtti utasítás az NVRAM-ba ír. A kétciklusos NVRAM-kontrollban az 53. index és a nyom utolsó bejegyzése időben is egyezett a MAME-referenciával. [2026-12-01](DEVELOPMENT_LOG.md#normal-startup-nvram-wait-control--2026-12-01).

A kétciklusos ROM-kontrollban az első MAME-időzítési eltérés a 10. indexről az 53. indexre került. Az első megszakítás jelzőbitjei egyeztek, a későbbi időzítési rés megmaradt. Következő lépés a 0x000A4A előtti hozzáférés vizsgálata. [2026-11-30](DEVELOPMENT_LOG.md#normal-startup-rom-wait-control--2026-11-30).

A friss MAME-összevetésben az első 128 utasítás címe, kódja és jelzőbitjei egyeztek. Az első időzítési eltérés a 0x0009F0 címen jelent meg. Következő lépés a ROM-várakozási idő hatásának elkülönítése. [2026-11-30](DEVELOPMENT_LOG.md#fresh-normal-startup-mame-comparison--2026-11-30).

Az F8-próba mindkét időzítő-megszakítást nyugtázta. Az SCI0 vezérlőregisztere a vizsgált indítás során nulla maradt. A következő mérés a normál indítás stabil állapotát és a hozzá vezető első eltérést keresi a MAME-referenciával. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-f8-timer-acknowledgment--2026-11-30).

Az F8-próbában az időzítő kétszer kérte a 26-os megszakítást, és a CPU mindkétszer elfogadta. A következő mérés az időzítőkezelőből folytatódó állapotot veti össze az SCI0 engedélyezésével. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-f8-timer-interrupt--2026-11-30).

Normál indításkor az SCI1-en fogadott A5 bájt RAM-ba került, az F8 pedig az időzítő megszakításvezérlését módosító ágra tért. Következő lépés az F8 utáni megszakításkérés és a firmware folytatásának mérése. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci1-first-byte-dispatch--2026-11-30).

Normál indításkor a firmware mindkét szintetikus SCI1-bájtsort kiolvasta. A megfigyelt ablakban nem írt az SCI0 vezérlőregiszterébe. Következő lépés az SCI1 fogadott bájtjainak követése a feldolgozó ágig. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci1-receive-control--2026-11-30).

A firmware SCI1-válasz nélkül is továbbfutott az első üzenet után, és elküldte a másodikat. Következő lépés a normál indítási SCI1-vétel mérése szintetikus bemenettel és bemenet nélküli kontrollal. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci1-send-continuation--2026-11-30).

Mindkét AN3-beállításnál azonos utasításnyom vezette be az első SCI1-adást. A következő mérés azt követi, hogyan folytatódik a firmware a küldés után, és hol jelenik meg az esetleges várakozás. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci1-send-site--2026-11-30).

Normál indításkor az AN3 értéke megváltoztatta a második SCI1-adás idejét. A két adás bájtjai egyeztek, és vételi adatregiszter-olvasás nem történt. A következő mérés az SCI1 indítási üzenetét küldő firmware-ágat követi. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci1-transmit-timing--2026-11-30).

Az SCI0 nullázó írását a 0x000AD2 firmware-utasításhoz kötöttük. A következő mérés azt vizsgálja, milyen állapotból érhető el az első tényleges vételengedélyezés. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci0-firmware-sites--2026-11-30).

Az SCI0 egyetlen vezérlőregiszter-írása nullát állított be, így a megfigyelt indításban a MIDI-vétel tiltva maradt. Következő lépés az engedélyezéshez vezető firmware-ág azonosítása. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci0-control-writes--2026-11-30).

A szintetikus AN3 bemenet felső értékével eltűnt a „Battery Low” üzenet, de 300 millió ciklusig továbbra sem látszott SCI0-vételi olvasás. A következő mérés az SCI0 engedélyezését keresi túlcsordulásmentes ablakokban. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-an3-control--2026-11-30).

A normál indítási próba végén a kijelzőn az „Battery Low” üzenet állt. A soros bemenet ütemezője átadta egy MIDI-státuszbájt jelét, a firmware SCI0-vételi olvasása még nem látszott. Következő lépés az üzenet feltételének és az SCI0 engedélyezésének összevetése a rögzített MAME-referenciával. [2026-11-30](DEVELOPMENT_LOG.md#normal-boot-sci0-receive-boundary--2026-11-30).

A T7-mérés a már ismert VOP3-íráspár előtt két MEG-írást rögzített. A két CPU-futtatási szelet azonos nyomot adott, a módosított SCI1-válasznál pedig egyik írás sem történt meg. [Fejlesztési napló](DEVELOPMENT_LOG.md#t7-post-reply-host-writes--2026-11-30). A következő mérés normál indításból követ egy SCI0 MIDI Note On üzenetet a firmware első megfigyelhető reakciójáig, majd változatlan bemenettel ellenőrzi a kontrollt.

A következő mérés a T7 indexét tápláló 2. DSP-regiszter íróját keresi. [2026-11-30](DEVELOPMENT_LOG.md#t7-reset-clock-and-index-operand--2026-11-30).

A következő mérés az állandó indexet adó 0x04 lépés bemenetét vizsgálja, indítástól futó mintaórával is. [2026-11-29](DEVELOPMENT_LOG.md#t7-constant-table-index--2026-11-29).

Ismert szintetikus táblázatértékekkel a T7 soros kimenete nem nulla. A következő próba a helyi táblázatképet és a skálázást vizsgálja. [2026-11-29](DEVELOPMENT_LOG.md#t7-table-address-and-stimulus-control--2026-11-29).

A következő mérés a három érintett DSP RAM-szó inicializálását követi. [2026-11-29](DEVELOPMENT_LOG.md#t7-delay-ram-capture--2026-11-29).

Következő lépés az 1. DSP-cella bemenetének mérése és követése a két soros kimenetig. [2026-11-29](DEVELOPMENT_LOG.md#t7-coefficient-state-and-serial-route--2026-11-29).

A következő mérés a VOP3 0x1A lépését és az együttható útját követi. [2026-11-29](DEVELOPMENT_LOG.md#t7-late-sample-clock--2026-11-29).

A két T7-regiszterírás egyezik. A következő mérés ROM nélküli kimeneti programmal ellenőrzi a mintaórát és a műveletek sorrendjét. [2026-11-29](DEVELOPMENT_LOG.md#paired-t7-register-writes--2026-11-29).

A következő mérés a T7 két VOP3-írását veti össze a rögzített MAME-mal a mintaóra ellenőrzése előtt. [2026-11-29](DEVELOPMENT_LOG.md#project-t7-vop3-write-boundary--2026-11-29).

Következő lépés a T7 kimeneti parancs követése és a normál SCI0 MIDI-bemenet külön igazolása. [2026-11-28](DEVELOPMENT_LOG.md#project-t6-echo-and-t7-transition--2026-11-28).

A következő próba a helyes és módosított SCI1 visszhangot hasonlítja össze. [2026-11-28](DEVELOPMENT_LOG.md#project-t6-request-and-timeout--2026-11-28).

Következő lépés az ADC és a kijelző műveleteinek összevetése, majd a gombok elengedésének és a tesztválasztásnak a próbája. [2026-11-28](DEVELOPMENT_LOG.md#direct-upper-adc-scan-in-service-mode--2026-11-28).

A következő összevetés a javított panelolvasás utáni `0xFFFFE8` című írás. [2026-11-28](DEVELOPMENT_LOG.md#service-panel-p6-mapping--2026-11-28).

Az egyező kitartott gombállapotnál a választók sorrendje eltért. A szervizmód döntése előtt a P6-írásokat és a választó leképezését vizsgáljuk. [2026-11-28](DEVELOPMENT_LOG.md#matched-held-panel-input--2026-11-28).

A kitartott projektpróbában az 5-ös választó értéke és az EA96–EAA6 közötti hat utasítás egyezik a korábbi MAME-méréssel. A következő összevetésben azonos gombidőzítést kell használni, és az EAA6 után követni a döntést. [Development log](DEVELOPMENT_LOG.md#held-panel-chord-control--2026-11-27).

A kanonikus részletes terv az angol [FIRST_REAPER_SOUND_PLAN.md](FIRST_REAPER_SOUND_PLAN.md). Ez az oldal elkülönítve foglalja össze a függőségi sorrendet.

## Aktív fejlesztési terv

A jelenlegi terv alapja a [102c5dbd főági commit](https://github.com/RobCZart82/YamAN1x/commit/102c5dbd1d34b411d5506f4fc63ab14b6fc44a13),
a [#364](https://github.com/RobCZart82/YamAN1x/pull/364) beolvadása után. A korábbi #331 alap a bizonyítékok történetében marad. A további eredmények az [állapotoldalon](STATUS_HUN.md) és a
[fejlesztési naplóban](DEVELOPMENT_LOG.md) követhetők.

Az első helyi elfogadás egy firmware-vezérelt hang natív Apple Silicon REAPER-ben.
Egy mentett MIDI-klip elindítja és elengedi ugyanazt a hangszínt a változatlan,
helyben hozzáférhető AN1x firmware-rel. Az önálló WAV-renderelő és a REAPER
ugyanazt az emulált jelutat használja. Az első helyi profilhoz használható a
VOP3 igazolt, MEG előtti belső kimenete. A Yamaha szervizkönyv nyomtatott
8–9. oldala szerint az eredeti D/A kimenetre mindkét VOP3 jele a MEG-en át jut.
A gyári kimenet egyezése, a hardveróra pontossága, a teljes effektmodell, az AU
és a nyilvános kiadás külön elfogadási pont.

### 1. Az első firmware-eltérés helye

A projekt és a `706dbb73281320c54d7c2f16262c1c3786f2be01` forrásra rögzített
MAME egyaránt eléri az `EA90` / `6A28` panelbeolvasást, de az első mért
beolvasás a projektben a 92 381 680., a MAME-ban a 63 025 100. ciklusban van.
Azonos, resethez igazított 4,2 másodperces gombütemezés mellett ezért a projekt
a felengedés után `FF`, a MAME még lenyomott gombbal `F7` értéket mintavételez.
A projektben a hosszabb gombnyomás sem lépteti tovább a Welcome kijelzőt. Ez
megfigyelt időzítés- és bemeneti különbség, még nem a szervizdöntés oka. A #362
korábbi MAME-időpontjai eltérnek; az akkori programazonosító hiányzik, ezért a
proveniencia kérdése nyitva marad.

Folytassuk a resethez igazított összevetést a jelenlegi 4,2 másodperces
gombütemezés mindkét gépen azonos futtatásával, majd egy második, a projekt
későbbi beolvasásáig lenyomva tartott, mindkét gépen azonos kontrollal.
Rögzítsük a beolvasási sorrendet, értéket, ciklust, utasításkörnyezetet,
elágazást, panel- és döntési állapotot, majd a folytatást. Minden program,
megfigyelőpatch, firmware, reset, tartós memória, ADC-bemenet és kezdőidő
azonosítója kerüljön a naplóba; a külön időalapokat jelöljük.

Ha a panelmérés nem találja meg az első firmware-eltérést, folytassuk az első
közös vagy eltérő állapottól. A #331 `0xFFFF60` TSTR-ablakában ezután mérjük a
címet, szélességet, értéket és ciklust, az ITU jelzőbitjeit, a megszakításkérést,
a CPU által elfogadott vektort, a kezelő címét, a nyers CCR-t és a folytatást.
Az eseménysorrendben legyen látható az ADC, a SCI1 beállítása és adása, valamint
az SCI0 vezérlésének változása.

Az ismétlések és két szeletméret az összevetett ablakokban eldobás nélkül adják
ugyanazt az eredményt. Az első jelentős eltérést vagy az utolsó közös állapotból
való továbblépés feltételét keressük. Igazolt eltérés esetén egy célzott javítás
kapjon független cím-, érték-, jelzőbit-, időzítés- és folytatási tesztet.
Ha mindkét modell ugyanazt a külső jelet várja, nevezzük meg a szükséges
hardvermegfigyelést. A PKS/PKSCLK akkor válik függőséggé, ha a firmware
várakozása ehhez köthető. [Aktív ITU](an1x-active-itu-contract.md)

### 2. Egy MIDI-hangjegyet feldolgoz a firmware

Az 1-es vételi csatornára beállított profil SCI0 bemenetére a
`90 3C 64` kerüljön, majd fél másodperc múlva a `80 3C 00`. Készüljön
MIDI nélküli kontroll és külön próba a `90 3C 00` elengedésre. Rögzítsük a
tényleges bájtidőket, mert a MAME jelenlegi fájllejátszása legkorábban a
10. másodpercben kezdődik. A firmware a vevő engedélyezése után olvassa ki
mindkét üzenet bájtjait, és legyen megfigyelhető a hozzájuk tartozó hangindítás
és elengedés. [Yamaha Data List, nyomtatott 12. oldal](https://data.yamaha.com/files/download/other_assets/5/317965/AN1XE2.PDF) · [SCI0 bemenet](midi-input-milestone.md)

### 3. Időzített DSP-kimenet a kijelölt hangszínhez

A CPU-regiszterírások és a két VOP3 közös idővonalon futnak. Egy ROM-mentes
teszt ismert mintákkal és néma kontrollal igazolja a soros kimeneti helyet,
előjelet, skálát és a chipek elkülönülését. Külön teszt ellenőrzi a táblacímet és
adatot, valamint az egyidejű írás és DSP-lépés sorrendjét szeletváltáskor is.
A DSP-óra be- és kikapcsolása mellett hasonlítsuk össze a firmware állapotát.
A kísérleti órát jelöljük a profilban. Ha a hanghoz szükséges, a MEG igazolt
részét építsük be. A gyári bal és jobb analóg kimenet későbbi ellenőrzéséhez
a szervizkönyv T7 és T8 próbája külön 1 kHz-es szinuszt ír elő.
[Órajel és táblák](an1x-clock-and-table-rom.md) · [VOP3-visszaolvasás](vop3-readback-contract.md)

### 4. Első firmware-vezérelt offline WAV

A 2. és 3. lépés eredménye együtt adjon ismételhető, véges és vágásmentes PCM-et.
Mérjük a hangkezdetet, a csúcsot, az alapzajt, a hangmagasságot és a lecsengést.
A hang leütéskor emelkedjen a MIDI nélküli kontroll fölé, elengedéskor csengjen
le. A DSP-események legyenek visszakövethetők a firmware MIDI-feldolgozásáig.
A toleranciát az átvételi futás előtt rögzítsük.

### 5. Közös motor és grafikus szerkesztő nélküli VST3

Az adapter ugyanazt a motort használja, mint az offline renderelő. Korlátos
SCI0-sor őrzi meg a MIDI-események helyét és sorrendjét a host blokkjában.
Próbáljuk ki a különböző blokkfelosztásokat, két példányt, a resetet, a sor
telítődését és a hiányzó helyi ROM esetén adott stabil csendet. A program
előkészítése a hangfeldolgozó szálon kívül történik, vagy méréssel igazolt,
korlátos interpreter fut. A mérés fedje le a DSP-programváltást is. A 48 kHz-es,
256 mintás blokk 5,33 ms-os keretén belül maradjon tartalék. A rögzített SDK
validatora fusson sikeresen. [Motorarchitektúra](ADR-0001-engine-boundary.md)

### 6. Első hang a REAPER-ben

Natív arm64 REAPER-ben a mentett klip szólaljon meg és a mérő jelezzen. Két
helyi render és a projekt újranyitása után is ismétlődjön meg az eredmény.
A REAPER-ben készült WAV egyezzen az offline próbával a rögzített tolerancián
belül, a késleltetés és az esetleges mintavételi konverzió figyelembevételével.
A jegyzőkönyvben szerepeljen a build, a REAPER-verzió, a hangbeállítás,
a profil és a mérési eredmény.

Az 1. lépést a 2. követi. A 3. lépés ROM-mentes próbája önállóan vizsgálható.
A 4. lépéshez mindkét eredmény kell, utána jöhet az 5. és a 6. Egyszerre egy PR
maradjon nyitva. Új változtatás a beolvadás és a főági kötelező ellenőrzések
sikere után indul. A naplóban a jelölt és a beolvadt eredmény külön szerepel.
A ROM, a nyers nyom és a WAV helyi marad. Az első hanghoz grafikus szerkesztő
és nyilvános terjesztési licenc nem szükséges.

## Korábbi bizonyítékok

Az alábbi szakaszok megőrzik az eredeti méréseket és az akkor javasolt
következő lépéseket. Az aktuális sorrendet a fenti terv adja meg.

## Friss, korlátozott SCI TX firmware-vizsgálat — 2026-11-20

A `746697354478a403af47f6438e7b9d3eb58b51ce` forrásból három csak olvasó
próba készült a változatlan AN1x 1.04 ROM-mal, `swap16` nézettel,
`lcd-meg-vop3-idle-panel-experiment-16mhz` projektprofillal és nyolc nulla
ADC-bemenettel. Mindegyik elérte a 600 millió ciklust CPU-hiba nélkül.
Az SCI-megfigyelő 1 000 000 és 4096 ciklusos szeleteléssel ugyanazt a 238,
1-es csatornához tartozó eseményt rögzítette, eldobás nélkül. Az első alacsony
szint a 127 846 336., az utolsó magas szint az 597 556 608. ciklusnál volt.
A szeletméret csak a befejezett callbackek számát változtatta; a megfigyelő
kikapcsolása csak a megfigyelési mezőt. A teljes mérési azonosságok és jelentés-
hash-ek az angol dokumentumban és a strukturált naplóban szerepelnek.
A ROM változatlan maradt. Ez szintetikus részprofil soros vonalszint-eredménye;
a MIDI-dekódolás, fizikai UART, teljes boot, hardveregyezés, DSP, hang és
REAPER-elfogadás továbbra is nyitott. Friss MAME-futás nem készült.

## Ellenőrzött főági alap — #314 — 2026-11-20

A [#314 PR](https://github.com/RobCZart82/YamAN1x/pull/314) squash módszerrel
olvadt be `2026-11-20T16:18:16Z` időpontban. A pontos PR-fej
`259575202cec7bec5452e7f17a756578c205fc69`, az új főági commit `ede7a1bc56a3502ad47b3e76127d0e1f83e3f870`. Mind az öt PR-fej-ellenőrzés
sikerült: ROM-mentes Ubuntu, macOS és Windows (futás `44199714607`;
feladatok `134450359393`, `134450359355`, `134450358989`), initial-decode
MSan (futás `44199714385`, feladat `134450358364`) és MAME-kutatás
(futás `44199714367`, feladat `134450358493`).

A pontos beolvasztott főági commiton `ede7a1bc56a3502ad47b3e76127d0e1f83e3f870` mind az öt ellenőrzés szintén
sikerült: ROM-mentes Ubuntu, macOS és Windows (futás `44772033660`;
feladatok `136411908454`, `136411908397`, `136411907847`), initial-decode
MSan (futás `44772033696`, feladat `136411907679`) és MAME-kutatás
(futás `44772033600`, feladat `136411908644`). Az Ubuntu ROM-mentes feladat
kiterjesztett UBSan- és ASan-lépései is sikerültek. Függő vagy hibás kötelező
ellenőrzés nem maradt.

Nem volt Codex-review-összefoglaló/megjegyzés, GitHub review-beküldés,
beágyazott review-megjegyzés vagy review-szál. A `25910947` aktív szabályzat
a három platformellenőrzést és a review-szálak lezárását követeli; jóváhagyásból
nullát ír elő. Kvótahiba nem jelent meg, megkerülés nem történt.

A #314 korlátozott, bekapcsolható SCI-kimenetiszint-megfigyelőt ad a firmware-
vizsgálóhoz. Legfeljebb 4096 csatorna/szint/ciklus/sorrend eseményt és
túlcsordulásszámot rögzít; az ismétlődő, azonos szintű hívásokat elnyomja. Ez
csak soros vonalszint-adat, nem MIDI-dekódolás vagy fizikai UART-ellenőrzés.
A PR-fejen a helyi CTest 140/140 eredménnyel, az adattár-audit és a
licenclefedettség sikerült. Ehhez a jelölthöz friss firmware-futás nem készült;
ROM-ot nem módosítottunk és nem töltöttünk fel.

Következő lépés: az új megfigyelőt friss, csak olvasó helyi firmware-próbában
használni a pontos főágon, változatlan külső képpel és rögzített projektprofillal.
A korlátos nyom, a szeletméret és a megfigyelő be/ki kapcsolása közötti
azonosságot ellenőrizni kell. A vonalszintek önmagukban nem MIDI-dekódolás,
boot-, hardver-, DSP-, hang- vagy REAPER-elfogadás.

## Friss szintetikus ADC-szkennelési firmware-vizsgálat — 2026-11-17

Négy csak olvasó futás készült a pontos
`51159e9aff95ae0a1f9d125998be3700f9e8ef7a` főági forrásból, a
`2938008f192d91eea014d2aba0933c87fc4840a6043f8542e6eed6f04fddd2fc` SHA-256
értékű vizsgálóval és a változatlan, külső AN1x 1.04 képpel
(`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`). A
`swap16` nézetet, a rögzített
`lcd-meg-vop3-idle-panel-experiment-16mhz` projektprofilt, az opt-in TSTR-
megfigyelőt, 600 000 000 ciklust és 100 000 000-es callback-korlátot használtuk.
Két szintetikus, nyolccsatornás állandó bemenetet (mind a nyolc csatornán 0,
majd 1023) 1 000 000 és 4 096 ciklusos szelettel is lefuttattunk. A négy JSON
jelentés az adattáron kívüli `/private/tmp/yaman1x-pr313-probes/` könyvtárban
van; SHA-256 értékük sorrendben:
`d63e69664372f17cce95c204119a163767a78b5ea2e62c0a133dff896d6a9c8b`,
`c7d730912c4f94d8321e0c49087416f16bca31c098176c1c775ae01d5a69a812`,
`7ad2aebe8c201ece4b6e91510c8761d05364b5286957bfe799e41201636b695c`,
`02fa28532909535e22c5b7453e621d23d11a55edda6177797fde1a14fecabaff`.

Minden jelentés elérte a cikluskorlátot CPU-hiba és jelzett memóriahiba nélkül.
Mindegyikben ugyanaz a három sikeres, egybájtos TSTR-írás szerepelt eldobás
nélkül: `0xFF` a 11 925 102. ciklusnál (nyers CCR `0x29`), `0xFB` a
92 381 419. ciklusnál (`0x25`), majd `0xFF` a 92 384 136. ciklusnál
(`0x00`). A nyom és a szeletméreten kívüli jelentésmezők bemeneti
profilonként változatlanok maradtak; csak a `completed_slice_callbacks`
értéke változott a csoportosítás miatt. A nullás bemenet csatornánkénti szkennelési mintaszámai:
`[339077,336933,334600,332833,159762,158697,157565,156655]`; az 1023-asé:
`[339199,337046,334672,332892,159723,158628,157459,156568]`. Az első
mintavételi ciklusok rendre
`[95707121,95707387,95707643,95707899,127793965,127794231,127794487,127794743]`
és `[95707121,95707387,95707643,95707899,127794154,127794420,127794676,127794932]`.

Az órajelélek száma nulla, a VOP3 mintameneteké `[0,0]`; az audio- és
firmware-boot-elfogadás hamis maradt. A szintetikus bemeneti profilok korlátozott
projektprofil-eredményt adnak: ezen a futási útvonalon a feldolgozás túljut az
FFFF60 környékén és eléri a kért cikluskorlátot. Nem igazolják az ADC
hardverviselkedését, timer/IRQ-okozati kapcsolatot, fizikai hardveregyezést,
teljes bootot, MIDI-t, DSP-t, hangot vagy REAPER-elfogadást. A ROM változatlan,
és az adattáron kívül maradt. Ez részprofil, nem teljes hardverelfogadás.

## #308 PR — korlátozott FFFF60 TSTR-nyom — beolvadt

Az új, kikapcsolható megfigyelő csak sikeres, egybájtos `0xFFFF60` írásokat
rögzít: címet, szélességet, értéket, buszciklust, nyers CCR-t, az írás előtti
PC/PPC/utasításállapotot és a következő befejezett CPU-dispatch állapotát. A
szintetikus próbák külön ellenőrzik a pontos címet/értéket/flaget/ciklust,
a folytatást, a szeletmérettől való függetlenséget, a megfigyelő nélküli és
bekapcsolt futás kimenetét, valamint a 64 elemű korlátot és túlcsordulást.
Az eredeti MAME-hivatkozás a rögzített
`706dbb73281320c54d7c2f16262c1c3786f2be01` commit; a forrásfájlok és a
`h8_timer16_device::tstr_w` metódus azonossága a kutatási szerződésben szerepel.
A forrás a TSTR bájtot eltárolja és a biteket a timer csatornák
`set_enable` metódusának adja át; ebből nem következtetünk IRQ-okozatra vagy
időzítő-egyezésre.

Két friss futás a változatlan, adattáron kívüli AN1x 1.04 képpel, a rögzített
nyugalmi panelprofillal, ADC-bemenet nélkül és azonos futási korlátokkal ugyanazt
a három írást adta: `0xFF` a 11 925 102 ciklusnál (`CCR=0x29`), `0xFB` a
92 381 419. ciklusnál (`CCR=0x25`), majd `0xFF` a 92 384 136. ciklusnál
(`CCR=0x00`). Mindhárom egybájtos FFFF60-írás; a nyom SHA-256 értéke
`005288d52f2ffa89b8b94428150e4191973e259db7e5021f579c74c46ae73c35`, eldobott
elem nem volt. Mindkét futás később megállt az ismert, nem támogatott
`0xFFFFE8` ADC/IRQ írásnál (`0x23` érték, `0x1B64` PC, 95 706 795 ciklus);
TX- és órajelél nem keletkezett. A ROM előtte és utána is ugyanazt a
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`
SHA-256 értéket adta.

A PR-fej és a pontos főág ellenőrzései sikeresek. A PR-fej ROM-mentes CI-je
(`43945292893`), initial-decode MSan-ja (`43945292933`) és MAME-kutatása
(`43945292892`) zöld lett. A pontos főág platformellenőrzései
`43952611646` (2. próbálkozás), az MSan `43952611673`, a MAME-kutatás
`43952611677` (2. próbálkozás) alatt sikerült; az Ubuntu ASan/UBSan lépései
is zöldek. Az első főági próbában a macOS és MAME-feladat futtató és lépések
nélkül megszakadt, a második próbálkozás mindkettőt sikeresen lezárta.

A pontos PR-fej Codex-áttekintése nem talált hibát (összefoglaló
`6927307633`, nyugta `6927714031`). A korábbi, elavult PR-fejre érkezett P2
észrevétel javítása bekerült; a review-szál lezárt és elavult. Két review-beküldés,
két beágyazott megjegyzés és egy lezárt/elavult szál van. A `25910947` szabályzat
három platformellenőrzést, nulla jóváhagyást és lezárt review-szálakat követelt;
kvótahiba vagy megkerülés nem történt. Ez a korlátozott megfigyelő nem igazol
időzítő- vagy IRQ-egyezést, hardveregyezést, teljes bootot, MIDI-t, DSP-t,
hangot vagy REAPER-elfogadást.

## Legutóbbi kódalap — #304 — 2026-11-15

A [#304 PR](https://github.com/RobCZart82/YamAN1x/pull/304)
2026-11-15 18:34:07 UTC-kor squash módszerrel olvadt be. A pontos PR-fej
`6e9380a6c01f2c645da7705942552fa96330f2a4`, az új főági commit
`217e8e1af87276ff52d6e7008d70303d3f624440`. A pontos PR-fejen a Linux,
macOS és Windows ellenőrzései sikerültek (ROM-mentes CI, `43743313289`);
az initial-decode MSan is sikerült (`43743313286`). A pontos főági
commiton a három platformellenőrzés sikerült (`43747490185`), ahogy az
initial-decode MSan is (`43747490162`). Az Ubuntu kiterjesztett UBSan/ASan
lépései szintén sikeresek.

A pontos PR-fejre vonatkozó Codex-áttekintés nem talált hibát
(összefoglaló megjegyzés: `6898697415`; kézi ellenőrzés nyugtája:
`6898711208`). GitHub review-beküldés, beágyazott megjegyzés és
review-szál nem volt. A `25910947` aktív szabályzat három
platformellenőrzést, nulla jóváhagyást és lezárt review-szálakat követel;
kvótahiba vagy megkerülés nem történt. A #304 korlátozott, csak olvasó
ellenőrzést ad a meglévő nyomkövetési rekordokhoz; nem igazol
adatjelentést, oksági kapcsolatot, hardveregyezést, indulást, MIDI-t, DSP-t,
hangot vagy REAPER-elfogadást.

## PKS-bemeneti szó korábbi írásainak ellenőrzése — beolvadt a #304 PR-ban — 2026-11-15

A beolvadt elemzés minden megfigyelt hívói olvasást összevet a rögzített
operandusesemények között talált legutóbbi korábbi írással, amely ugyanarra az
igazított szóra és a kiválasztott bájtsávra vonatkozik. Az értékbájtot és az
események sorrendjét is ellenőrzi. Teljes szavas vagy azonos bájtsávú írás
lehet megfelelő; az ellentétes bájtsáv írása nem. Ha a korlátozott felvételben
nincs megfelelő korábbi írás, az eredmény ezt mondja: `no preceding write
observed`. Ez nem állítja, hogy a felvételi ablakon kívül sem történt írás.
A szintetikus ellenőrzések lefedik a felső és alsó bájtot, a teljes szavas
írást, az eltérő értéket, a hibás címet, az ellentétes bájtsávot és a későbbi
írást.

A lépés a meglévő, csak olvasó nyomkövetési adatokat használja fel; új
megfigyelőt vagy MAME-módosítást nem ad hozzá. A célzott utasítás-elemző
tesztjei normál és Python `-O` módban is 11/11 arányban sikerülnek; a teljes
Python-teszt 143/143, az adattár-audit pedig sikeres (701 fájl, 201 upstream
azonosság). Ehhez a lépéshez nem készült új MAME-fordítás vagy futás. A
rögzített forrás továbbra is
`706dbb73281320c54d7c2f16262c1c3786f2be01`; a ROM változatlan, az adattáron
kívül marad. Ez a korlátozott ellenőrzés nem igazol adatjelentést, oksági
kapcsolatot, hardveregyezést, indulást, MIDI-t, DSP-t, hangot vagy REAPER-
elfogadást.

## Következő korlátozott lépés — helyi jelölt

Az opt-in, csak olvasó FFFF60 TSTR-megfigyelő kódja, szintetikus próbái és két
azonos firmware-nyom elkészültek. Következőként a `c37ac585` főágra épített
jelölt pontos PR-fejének CI-jét és review-ját, majd a beolvadás utáni főági
ellenőrzéseket kell rögzíteni. A megfigyelés nem állít timer/IRQ-okozatot,
hardveregyezést vagy teljes elfogadást.
## PKS-bemeneti utasításablakok — beolvadt a #301 PR-ban — 2026-11-15

A beolvadt fejlesztés új, csak olvasó utasításmegfigyelőt adott a két ismétlődő PKS
bemeneti olvasás köré. Négy, egyenként 2048 utasításnyi ablakban rögzíti a
programszámlálót, opkódot, időbélyeget, nyers CCR-t és az R0–R7/ER0–ER7
regisztereket. Két passzív, kilenc másodperces futás a rögzített MAME-forrással
és azonos műszerezett programmal azonos 8192 utasítássort adott
(`2938a16d4bad57c0eeffe404d26b4d01e62ef8c9aef853af9cc92aca9e3b84e5`),
teljes lábléccel, elveszett rekord nélkül és a jegyzék 26 egyéb mezőjében is
egyezően. A MAME-program kivonata:
`c7f3125bebfffd3e7f26ad8a33dab3a9abadc83f94e367850c1cda4cec8dd8ae`.

A független ellenőrzés a kiválasztott címet, értéket és bájtsávot a külön
buszmegfigyeléssel, az első CPU-pillanatképpel, a statikus és dinamikus
címsorrenddel, a közös forrásíró pont nyers CCR- és regiszterpillanatképeivel,
az R1L bájtjával, az időrenddel, folytatással és adatvesztés nélküli korlátokkal
veti össze. A `2349EA` olvasás `40` bájtot és nyers `84` CCR-t választott ki;
ezt `E0 00 20` forrásírás követte 12 625, 20 125 és 27 625 ns múlva. A `237204`
olvasás `00` bájtot és nyers `80` CCR-t választott ki; ezután `E0 00 00`
következett 10 375, 17 875 és 25 375 ns múlva. A CCR értelmezés nélkül
megőrzött adat. A ROM SHA-256 értéke továbbra is
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`, a kép
Git-en kívül maradt. Az eredeti MAME-forrás rögzített commitja továbbra is
`706dbb73281320c54d7c2f16262c1c3786f2be01`.

Ellenőrzés: a teljes Release-build sikeres; a teljes CTest-futás 139/139
esettel sikeres; a Python 138/138, a célzott optimalizált Python-ellenőrzés
6/6, a célzott CTest 2/2 eredménnyel zárult. A repository audit 701 fájlt és
201 upstream-azonosságot ellenőrzött; a forrás- és értesítés-lefedettség 232
fájlra és öt licencszövegre sikerült. Friss forrás-előellenőrzés mind a hat
rögzített bemeneti fájlt igazolta, mind a tizennégy patchet alkalmazta, hét
segédfejlécet ellenőrzött, és mind a tizenhárom előkészített fájlt egyezőnek
találta a helyi MAME-fával. Egy korábbi teljes CTest-futás jelezte, hogy az új
kutatási patch hiányzik az értesítés-nyilvántartásból; a sort a meglévő, már
ellenőrzött MAME-patch kategóriába vettük fel, projektlicenc kiválasztása
nélkül, majd a teljes újrafutás sikeres lett. A [#301 PR](https://github.com/RobCZart82/YamAN1x/pull/301) squash
módszerrel olvadt be a pontos
`c3f715ecaf8be26d0dd798e6de9bb1906c3d52d0` PR-fejről a
`7ce948d8c4fb7ee12cbfba5769047fd1e1a09aa2` főági commitba. A PR-fej platform-,
MSan- és MAME-ellenőrzései rendre a `43713392460`, `43713392310` és
`43713392395` futásokban, a pontos főági ellenőrzések a `43716702337`,
`43716702419` és `43716702349` futásokban sikerültek; az Ubuntu kiterjesztett
UBSan/ASan lépései is sikeresek. A végső, pontos PR-fejre vonatkozó Codex-
áttekintés nem talált hibát (összefoglaló: `6893288095`, kézi nyugta:
`6894257644`). GitHub review-beküldés, beágyazott megjegyzés és review-szál
nem volt. A `25910947` szabályzat három platformellenőrzést, nulla jóváhagyást
és lezárt szálakat követelt; kvótahiba vagy megkerülés nem történt. A
műszerezés továbbra is korlátozott kutatási bizonyíték: nem igazol okozatiságot,
szemantikát, hardveregyezést, indulást, MIDI-t, DSP-t, hangot vagy
REAPER-elfogadást.

## PKS hívói olvasások hosszabb előtörténete — beolvadt a #306 PR-ban — 2026-11-15

A rögzített MAME-forráson készült friss, csak olvasó felvétel mind a négy
megfigyelt hívói olvasás előtt 65 536, utána 2 048 H8-utasítás-pillanatképet
őriz meg. Két kilenc másodperces futás ugyanazzal a műszerezett programmal
(`8e87662234394eb9e8ebb69b870412e8e9be4e4e169a7512a34132ae305becc2`) és a
külső AN1x 1.04 képpel készült. Mindkét felvételben 270 336 utasításrekord,
négy teljes ablak, nulla elveszett rekord és 328 749 nyomvonal-sor volt. A
nyers nyom SHA-256 mindkét futásban
`482566f32ac2509db8dc0e06cef63fd77d71dcb8e4710730cfd16ba0ff5b9645`, a
kanonikus utasításesemények kivonata pedig
`56087248c4027da217d9dc84f7db9f83f7fc5451a35a453e67022c7c79e82c70` lett. A
jegyzék 26, nyomvonaltól független mezője is egyezett. A MAME-forrás rögzített
commitja `706dbb73281320c54d7c2f16262c1c3786f2be01`.

A hosszabb ablak tartalmazta mindkét olvasást megelőző, kiválasztott
bájtsávra írt korábbi értéket. A `2349EA` címnél a `40` bájtot
(`4000/FF00`, nyers CCR `84`) 36 875 ns-sal korábban megfelelő írás
előzte meg. A `237204` címnél a `00` bájtot (`FF00/00FF`, nyers CCR `80`)
7 340 375 ns-sal korábbi megfelelő írás előzte meg. Mindkét írásnál a CPU
PC/időpont szerinti pillanatképe egyezett a független operandus-környezeti
CCR- és ER0–ER7-rekorddal; a nyers flag értelmezése nem történt meg. Ez
korlátozott MAME-megfigyelés: nem igazol adatjelentést, okozatiságot,
hardveregyezést, indulást, MIDI-t, DSP-t, hangot vagy REAPER-elfogadást. A ROM
SHA-256 végig `4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`
maradt; a változatlan kép Git-en kívül van.

Helyi ellenőrzés: a rögzített forrás előkészítése 14 patch-et alkalmazott,
13 előkészített fájlt és minden segédfejlécet igazolt; a teljes MAME-cél
macOS-en lefordult. A teljes Release-build és CTest 139/139, a Python
146/146, a célzott optimalizált elemzés 14/14, az adattár-audit 701/201 és a
forrás/értesítés-lefedettség 232/5 eredménnyel sikerült. A `git diff --check`
is tiszta. ROM nem módosult és nem került Git-be.

## Korábbi, korlátozott firmware-megfigyelés — 2026-11-15

A projekt csak olvasó, saját diagnosztikai programja változatlan főági forráson
és változatlan, külső AN1x 1.04 képen futott. Bemenet nélküli futás 600 000 000
ciklust, 1 000 000 ciklusos szeletet és 125 000 000 callbackes korlátot kért,
de `95 706 795` perifériaciklusnál, `0x1B64` utólagos PC-nél megállt: a
`0xFFFFE8` címre írt egybájtos `0x23` értéket a program nem támogatott ADC-
konverzió/IRQ-engedélyezésként utasította el. `cpu_failed:true`, TX- és
órajel-él nem volt, az `audio_accepted` és `firmware_boot_accepted` hamis maradt.

Négy friss futás állandó, nyolccsatornás szintetikus pásztázási bemenettel
(minden csatorna 0 vagy 1023), 4 096 vagy 1 000 000 ciklusos szeletekkel
elérte a kért 600 000 000 ciklusos határt CPU- vagy hozzáférési hiba nélkül.
Az AN0–AN3 első pásztázási határidői mindkét bemenetnél és mindkét szeletméretnél
`[95707121,95707387,95707643,95707899]` voltak. Az AN4–AN7 határidői 0
bemenetnél `[127793965,127794231,127794487,127794743]`, 1023 bemenetnél
`[127794154,127794420,127794676,127794932]` voltak; ugyanazon bemenet két
szeletméretnél megismételhető eredményt adott. Mind a négy futásban a VOP3
mintaszám `[0,0]` maradt. A callback-összesítések szeletméret szerint eltértek.
Egyik futás sem állította igazra az `audio_accepted` vagy
`firmware_boot_accepted` mezőt.

A ROM SHA-256 értéke előtte és utána is
`4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`; a kép
változatlan, Git-en kívül maradt. A diagnosztikai program SHA-256 értéke
`b75b711ed425d08efa9cc837fbe9315efbeb98dbee3f928b1b09edac2f9de2ca`. A rögzített
MAME-forrás továbbra is `706dbb73281320c54d7c2f16262c1c3786f2be01`; új MAME-
build vagy futás nem készült. Ezek korlátozott eredmények szintetikus bemeneti
profilokkal, nem hardveregyezés, teljes indulás, MIDI, DSP, hang vagy REAPER-
elfogadás.

## Mérföldkövek

1. **Firmware és perifériák:** kis, bizonyítékhoz kötött H8, busz, MMIO és IRQ lépések; minden elfogadott profil után új firmware-futtatás. A konstans bemenetű szintetikus diagnosztika nem hardverkalibráció.
2. **Boot, PKS és MIDI:** a firmware további indulása, a PKS szerepe, majd a note-on/note-off üzenetek vétele külön-külön bizonyítandó.
3. **DSP:** az EG célérték-megtartása, az órajel és a hullámtáblák formátuma/címzése ellenőrzendő. Ezután közös időalapon kell léptetni a H8-at és a két VOP3 chipet.
4. **Első száraz hang:** rögzített patch, note-on, tartás és elengedés; dokumentált kétchipes jelút és kimeneti skála; reprodukálható WAV, majd összehasonlítás a hangszerből rögzített referenciával.
5. **Hosztintegráció:** csak a jelút igazolása után jöhet a motor, MIDI-időzítés és minimális VST3, majd a REAPER-ben lejátszott első hang.

A REAPER-elfogadás az utolsó lépés. Részprofil, teljes hardverhű indulás, MIDI, offline hang és REAPER-hang nem vonható össze egyetlen sikerállítássá.
