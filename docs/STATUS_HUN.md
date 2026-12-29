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

## Az SCI1 E5 eredete — jelölt, 2026-12-19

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

## Az SCI1 forrásbájt író utasítása — jelölt, 2026-12-19

A #498 beolvadt `f2c74a6a15673007fa2107f79daedec7e1ce3794` commitként,
mindhárom főági ellenőrzés sikeres. Mindkét natív futtatásban öt
utasításindítás, a regiszterek és a jelzőbitek egyeznek a MAME-mel. A
0x03C7A2 utasítás R0L-ből 00 értéket ír az ER4=0x2298FF címre a
76 549 276. ciklusban. A folytatás 0x03C8F8.
[Mérési napló](DEVELOPMENT_LOG.md#sci1-source-writer-context--2026-12-19-candidate).

A jelölt ellenőrzése és felülvizsgálata hátravan. Az E5 korábbi eredete,
az SCI0, a teljes indítás, a MIDI feldolgozása, a fizikai időzítés és a
REAPER-hang még nincs igazolva.

## Az SCI1 forrásbájt eredete — jelölt, 2026-12-19

A #497 beolvadt `72912a5d3357cb804fd0244da18f272bf71b904e` commitként,
mindhárom főági ellenőrzés sikeres. Mindkét natív futtatásban a MAME-mel
egyezik az egyetlen 00 írás a 0x2298FF címre a 76 549 276. ciklusban
(0x03C7A4 exponált PC, 04 jelzőbitek), majd a 00 olvasása a 86 732 206.
ciklusban. [Mérési napló](DEVELOPMENT_LOG.md#sci1-source-byte-origin--2026-12-19-candidate).

A jelölt ellenőrzése és felülvizsgálata hátravan. Az író utasítás és bemenetei,
az SCI0 engedélyezése, a teljes indítás, a MIDI feldolgozása, a fizikai
időzítés és a REAPER-hang még nincs igazolva.

A #496 beolvadt `77d089eaa5ad5fd2d74b6fb3ec6a0fa7ccd62496` commitként,
a három főági ellenőrzés sikeres. Mindkét natív futtatásban négy
utasításindítás, 16 regiszterérték és két buszművelet egyezik a MAME-referenciával.
A 0x2298FF címről olvasott 00 bájt ciklusa 86 732 206, a 0x2301D1 címre
írásé 86 732 212. A folytatás 0x00CE34.
[Mérési napló](DEVELOPMENT_LOG.md#sci1-writer-input-and-continuation--2026-12-19-candidate).

A jelölt ellenőrzése és review-ja még hátravan. A forrásbájt korábbi eredete,
az SCI0 engedélyezése, a teljes indítás, a MIDI feldolgozása, a fizikai
időzítés és a REAPER-hang még nincs igazolva.

## SCI1 bemenet eredete — jelölt, 2026-12-19

A #495 beolvadt, a főági ellenőrzések sikeresek. Mindkét natív futtatásban
egyezett a 3 813 írás száma, az utolsó 00 értékű írás és az ezt követő
olvasás. Az exponált PC 0x00CE34.
[Mérési napló](DEVELOPMENT_LOG.md#sci1-caller-operand-origin--2026-12-19-candidate).

A jelölt ellenőrzése és felülvizsgálata hátravan. Az SCI0 engedélyezése,
a teljes indítás, a MIDI feldolgozása és a hang még nincs igazolva.

## SCI1 feltétel — jelölt, 2026-12-19

A #494 beolvadt, a főági ellenőrzések sikeresek. Öt utasításindítás,
a regiszterek és a 0x2301D1 bájt olvasása mindkét futtatásban egyezett a
MAME-referenciával. A nulla jelző beállt, a folytatás 0x00CE56.
[Mérési napló](DEVELOPMENT_LOG.md#sci1-caller-condition-and-operand--2026-12-19-candidate).

A jelölt ellenőrzése és felülvizsgálata hátravan. Az SCI0 engedélyezése,
a teljes indítás, a MIDI feldolgozása és a hang még nincs igazolva.

# Fejlesztési állapot — magyar összefoglaló

## SCI1 hívóút — jelölt, 2026-12-18

A #493 beolvadt, a főági ellenőrzések sikeresek. A jelöltben 85
utasításindítás és egy SCI1 SCR=70 írás egyezett mindkét natív futtatásban.
Az SCI0 engedélyezése, a teljes indítás és a hang még nincs igazolva.
[Mérési napló](DEVELOPMENT_LOG.md#sci1-caller-path-before-setup--2026-12-18-candidate).

A #492 beolvadt, a főági ellenőrzések sikeresek. A jelöltben 45
utasításindítás és az SCI1 SCR=70 írás egyezett a MAME-referenciával
mindkét natív futtatásban. A 0x00F7C6 írás ciklusa 86 732 524.
Az SCI0 vételének engedélyezése és az első hang még nincs igazolva.
[Mérési napló](DEVELOPMENT_LOG.md#sci1-setup-dispatch-control--2026-12-18-candidate).

A #491 beolvadt, a főági ellenőrzések sikeresek. A jelöltben a 300–550.
ciklus hat kiválasztott írása mindkét natív futtatásban egyezett a
MAME-referenciával. Az SCI0 vezérlő nullázása a 366. ciklusban történt.
A vétel engedélyezésének feltétele még ismeretlen, hang és teljes
hardverelfogadás nincs igazolva.
[Mérési napló](DEVELOPMENT_LOG.md#sci0-reset-write-and-dispatch-context--2026-12-18-candidate).
A jelölt ellenőrzése folyamatban lesz.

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

A T7-mérés a már ismert VOP3-íráspár előtt két MEG-írást rögzített. A két CPU-futtatási szelet azonos nyomot adott, a módosított SCI1-válasznál pedig egyik írás sem történt meg. [Fejlesztési napló](DEVELOPMENT_LOG.md#t7-post-reply-host-writes--2026-11-30).

A T7 indexe a resettől futó mintaórával is állandó. [2026-11-30](DEVELOPMENT_LOG.md#t7-reset-clock-and-index-operand--2026-11-30).

A helyi táblával a T7 állandó mintákat ad. A figyelt indexírás értéke 7 maradt. [2026-11-29](DEVELOPMENT_LOG.md#t7-constant-table-index--2026-11-29).

Ismert szintetikus táblázatértékekkel a T7 soros kimenete nem nulla. A következő próba a helyi táblázatképet és a skálázást vizsgálja. [2026-11-29](DEVELOPMENT_LOG.md#t7-table-address-and-stimulus-control--2026-11-29).

A T7 figyelt RAM-olvasásai, szorzatai és soros kimenetei nullát adtak. [2026-11-29](DEVELOPMENT_LOG.md#t7-delay-ram-capture--2026-11-29).

A pillanatkép a T7 együtthatójának egyetlen változását mutatja. A dekódolt út a 0. és 2. soros kimenetre vezet. [2026-11-29](DEVELOPMENT_LOG.md#t7-coefficient-state-and-serial-route--2026-11-29).

A T7 próbában chipenként 33 000 mintalépés futott, a soros kimenet végig nulla volt. [2026-11-29](DEVELOPMENT_LOG.md#t7-late-sample-clock--2026-11-29).

A rögzített MAME megismétli a két T7-regiszterírást és a módosított válasz kontrollját. [2026-11-29](DEVELOPMENT_LOG.md#paired-t7-register-writes--2026-11-29).

A T7 két szóírást küld az első VOP3-nak. A jelenlegi próbaprofilban a mintaszámláló nulla maradt. [2026-11-29](DEVELOPMENT_LOG.md#project-t7-vop3-write-boundary--2026-11-29).

A helyes T6-válasz után a projekt továbblép a T7 kimeneti tesztre. [2026-11-28](DEVELOPMENT_LOG.md#project-t6-echo-and-t7-transition--2026-11-28).

A projekt eléri a T6 tesztet, SCI1-en elküldi az AA 50 5F bájtokat, majd válasz nélkül NG-t jelez. [2026-11-28](DEVELOPMENT_LOG.md#project-t6-request-and-timeout--2026-11-28).

A szervizmód próbája a felső ADC-pásztázás után megszakítás nélkül eléri a ciklushatárt. [2026-11-28](DEVELOPMENT_LOG.md#direct-upper-adc-scan-in-service-mode--2026-11-28).

A javított P6-leképezéssel megjelenik a szervizmód feliratának eleje, majd a próba megáll egy `0xFFFFE8` című írásnál. [2026-11-28](DEVELOPMENT_LOG.md#service-panel-p6-mapping--2026-11-28).

Az azonos kitartott gombállapot mellett eltért a panelolvasások sorrendje, az 5-ös választótól pedig 55 utasítás egyezett. Következő lépés a P6-írások és a választó leképezésének összevetése. [2026-11-28](DEVELOPMENT_LOG.md#matched-held-panel-input--2026-11-28).

Kitartott gombkombinációval az 5-ös választó beolvasott értéke és az EAA6-ig következő hat utasítás egyezik a rögzített MAME-méréssel. A projekt kijelzőjén továbbra is Welcome látható. A következő mérés mindkét emulátorban azonos gombidőzítéssel követi a szervizmód döntését. [Development log](DEVELOPMENT_LOG.md#held-panel-chord-control--2026-11-27).

A műszaki státusz kanonikus dokumentuma az angol [STATUS.md](STATUS.md). Ez a magyar oldal a fő eredményeket és nyitott elfogadási pontokat foglalja össze.

## Jelenlegi eredmények és következő lépés — 2026-11-27

A [korlátos panelbeolvasási és utasításkörnyezeti összevetés](DEVELOPMENT_LOG.md#project-and-pinned-mame-panel-scan-contexts--2026-11-27) mindkét megvalósításban rögzíti a kiválasztott paneljelet, a visszaadott értéket, a ciklust és a CPU közeli állapotát. Azonos, resethez igazított gombütemezés mellett az első projektbeli beolvasás a 92 381 680. ciklusban történik; a rögzített forrású MAME-futásban a 63 025 100. ciklusban. Mindkettő eléri az `EA90` / `6A28` beolvasási utasítást, de a 4,2 másodperces felengedés két oldalán mintavételez: a projekt `FF`, a MAME `F7` értéket lát. A projektben a gomb hosszabb nyomva tartása sem lépteti tovább a kijelzőt a Welcome képernyőről, tehát a beolvasás késése önmagában nem magyarázza a későbbi szervizdöntést. A #362 SF/SG-időpontjai 354 392 ciklussal későbbiek az új, rögzített forrású MAME-futásokhoz képest; a régi bináris azonosító hiányzik, ezért a különbség magyarázata nyitott.

Következő lépés a teljes beolvasási és döntési utasításkörnyezet összevetése egyező paneljel-alak és felengedési idő mellett. Csak a ténylegesen mért események alapján állítsunk eltérést; a gépmodellt csak elkülönített viselkedési hiba esetén módosítsuk. A firmware helyben marad és változatlan. Normál MIDI- vagy hangelfogadás még nincs.

A [T6 visszhangpróba](DEVELOPMENT_LOG.md#t6-accepts-a-synthetic-sci1-echo--2026-11-27) az AA 50 5F válaszra OK, módosított vagy hiányzó válaszra NG eredményt ad a rögzített MAME-on. Következő lépés a korlátos próbák megismétlése a projekt gépén. A normál MIDI útvonal még nem igazolt.

A [T6 vételi nyom](DEVELOPMENT_LOG.md#t6-diagnostic-sci1-receive-handoff--2026-11-26) rögzíti a fogadott bájt átadását a RAM-ba. A következő mérés a vételi állapotgép feltételeit keresi.

A [T6 időtúllépési nyom](DEVELOPMENT_LOG.md#t6-result-timeout-counter-measured--2026-11-26) rögzíti a húszról nullára számlálás végét és az NG előtti jelzőbitet. A következő mérés a szervizállapot SCI1 vételi ágát követi.

A [T6 eredményállapot-mérés](DEVELOPMENT_LOG.md#t6-result-state-reads-reproduced-on-the-restored-reference--2026-11-26) reprodukálja a korábbi soros és LCD-időzítést. Következő lépés az eredménybájtok íróinak azonosítása.

A [T6 soros nyoma](DEVELOPMENT_LOG.md#t6-sends-three-bytes-on-sci1-before-ng--2026-11-25) három SCI1-adásbájtot rögzít az NG kijelzése előtt. A következő mérés az adás után ellenőrzött vételi vagy időtúllépési feltételt keresi.

A [T6 próba](DEVELOPMENT_LOG.md#t6-executes-and-reports-ng-without-midi-loopback--2026-11-25) kiválasztja és elindítja a MIDI-tesztet. Visszacsatolás nélkül NG az eredmény, az SCI0 vezérlőregisztere alapértéken marad. Következő lépés az első hibafeltétel követése.

A [panelgombos próba](DEVELOPMENT_LOG.md#the-panel-chord-enters-test-mode-in-mame--2026-11-25) reprodukálta a tesztmódba lépést a rögzített MAME-on. Következő lépés a gombok felengedése, majd a T6 kiválasztása és indítása.

A [megszakításkezelő inicializálási nyoma](DEVELOPMENT_LOG.md#sci0-dispatcher-initialization-and-a-service-mode-control--2026-11-25) két futásban egyezik. A következő próba a szervizkönyvben dokumentált tesztmód indítása, majd az SCI0 figyelése a T6 MIDI-teszt alatt.

Az [SCI0 jelöltek ellenőrzése](DEVELOPMENT_LOG.md#sci0-enable-candidate-check-after-the-sci1-control--2026-11-25) szerint a két azonosított közvetlen írás nullázza a vezérlőregisztert. A következő vizsgálat az SCI0 megszakításainak közös rutinját és annak inicializálását követi.

A [YamAN1x SCI1 F8 próbája](DEVELOPMENT_LOG.md#yaman1x-reproduces-the-sci1-f8-overflow-path--2026-11-25) reprodukálja a vételt, az időzítő beállítását és a túlcsordulás nyugtázását. A következő lépés az SCI0 vevőt engedélyező írások és előfeltételeik felkutatása.

Az [F8 túlcsordulási mérése](DEVELOPMENT_LOG.md#sci1-f8-leads-to-an-accepted-itu-overflow-interrupt-in-mame--2026-11-25) rögzíti a 26-os megszakítás kérését, elfogadását és nyugtázását. Az SCI0 letiltva maradt. A következő lépés ugyanezt a vételi próbát futtatja a projektben.

Az [SCI1 F8 utáni TIER-mérés](DEVELOPMENT_LOG.md#sci1-f8-changes-the-itu-overflow-interrupt-enable--2026-11-25) szerint az első írás érintetlenül hagyja a törölt 2-es bitet, a meghívott rutin pedig beállítja. A következő mérés az időzítő állapotát és a CPU által elfogadott vektort követi.

Az [SCI1 F8 kontroll](DEVELOPMENT_LOG.md#sci1-f8-selects-a-distinct-firmware-receive-branch--2026-11-25) külön vételi ágat ér el. A következő mérés az ITU TIER bit törlésének hatását és az utána meghívott rutint követi.

Az [SCI1 vételi kontrollban](DEVELOPMENT_LOG.md#sci1-receives-a-diagnostic-byte-in-the-mame-control--2026-11-25) a firmware az 57-es vektoron keresztül beolvasott egy próbabájtot. Az SCI0 letiltva maradt. A következő mérés a beolvasott bájt feldolgozását követi.

Az [SCI1 küldő rutin RAM-összevetésében](DEVELOPMENT_LOG.md#matched-sci1-fe-caller-ram-accesses--2026-11-25) mind az 526 hozzáférés egyezett. A következő vizsgálat az SCI1 57-es vételi vektorától követi a firmware útját az SCI0 esetleges engedélyezéséig.

Az [SCI1 FE küldő rutinja](DEVELOPMENT_LOG.md#the-sci1-fe-transmit-caller-checks-two-ram-bytes--2026-11-25) két RAM-bájtot ellenőriz sorba állítás előtt. A következő mérés e bájtok íróit és a vételtől való esetleges függést vizsgálja.

Az [első SCI1 FE utáni folytatás](DEVELOPMENT_LOG.md#first-sci1-fe-transmit-continuation--2026-11-25) során 50 utasítás végrehajtása egyezett. A következő mérés az ismétlődő FE küldést ütemező rutint és az általa ellenőrzött állapotot keresi.

Az [SCI1 összevetésben](DEVELOPMENT_LOG.md#matched-sci1-startup-writes-through-88-million-cycles--2026-11-24) mind a 48 sorosregiszter-írás egyezik 88 millió ciklusig, köztük az SCI1 első hat adásbájtja. A következő mérés az első SCI1 `FE` küldés körüli olvasásokat és megszakításokat vizsgálja.

Az [ADC és SCI0 összevetésében](DEVELOPMENT_LOG.md#matched-adc-and-sci0-startup-through-112-million-cycles--2026-11-24) mind az 1 725 rögzített értékváltozás egyezik 112 millió ciklusig. Az SCI0 vevő ebben az ablakban letiltva marad. Következő lépés a későbbi vevőengedélyezés firmware-feltételének vizsgálata.

A [nyugalmi panelbemenettel végzett MAME-kontroll](DEVELOPMENT_LOG.md#idle-panel-input-accounts-for-the-observed-tstr-branch-split--2026-11-24) reprodukálta a projekt elágazását, a harmadik TSTR időpontját és az első megszakításkezelő CCR-értékét. Következő lépés az ADC befejezésének és az SCI0 vevőbeállításának összevetése egyező bemenettel.

A [mérés](DEVELOPMENT_LOG.md#branch-split-before-the-third-tstr-write--2026-11-23) a tartós 16 ciklusos eltérést a `0x00EAD0` elágazáshoz köti. A két modell eltérő CCR-rel érkezik ide. A következő mérés az elágazás előtti adatolvasás címét és értékét veti össze.

A [páros utasításnyom](DEVELOPMENT_LOG.md#paired-dispatch-windows-around-tstr-and-irq--2026-11-23) szerint a 16 ciklusos eltérés már a harmadik TSTR-írás előtt jelen van. A MAME négy további utasítást hajt végre a megszakításkezelő előtt.

A kétciklusos kontroll már rögzíti a harmadik TSTR-írás és az első, 40-es
megszakítás körüli utasításokat. A [napló](DEVELOPMENT_LOG.md#boot-dispatch-windows-around-tstr-and-irq--2026-11-23)
tartalmazza a következő MAME-összevetés projektoldali adatait.

A kétciklusos buszkontroll 16 MHz-es átszámítással egyezik a MAME első két
TSTR-időpontjával és első megszakításkérésével. A harmadik TSTR-időpont és
a belépéskori CCR továbbra is eltér. Lásd a [kontroll eredményét](DEVELOPMENT_LOG.md#fixed-cost-bus-startup-control--2026-11-23).

Az első 128 utasítás címe, műveleti kódja és CCR-értéke megegyezik a két
modellben. A ciklusmegfigyelések közvetlenül az ASTCR beállítása után
térnek el. A [mérés](DEVELOPMENT_LOG.md#startup-instruction-prefix-and-first-timing-split--2026-11-22)
a külső busz várakozási profiljára szűkíti a következő kontrollpróbát.

A rögzített MAME és a projekt részprofilja ugyanazt a három TSTR-írást és első,
40-es megszakításvektort mutatta. Az első TSTR időbélyege és az első IRQ-belépés
CCR-értéke eltér. A [páros megfigyelés](DEVELOPMENT_LOG.md#mame-and-project-boot-irq-comparison--2026-11-22)
rögzíti a korlátokat és a TSTR előtti indulás, illetve a kezelő folytatásának
következő mérését.

Korábbi tervezési állapot:

A firmware-vizsgáló új jelöltje a korlátozott projektprofilban már rögzíti
az első elfogadott megszakítást. A kérés és a kezelő adatai a
[fejlesztési naplóban](DEVELOPMENT_LOG.md#boot-probe-irq-observations--2026-11-22)
szerepelnek. Az egyeztetett MAME-futás még hátravan.

A terv alapja a [#331 beolvasztása a főágon](https://github.com/RobCZart82/YamAN1x/commit/d025f4231c37b268ea10dd0a7c8ba5b9927eec37).
Ugyanezen a változaton sikeres volt a [ROM nélküli Linux-, macOS- és Windows-ellenőrzés](https://github.com/RobCZart82/YamAN1x/actions/runs/45026812706)
és az [initial-decode MSan](https://github.com/RobCZart82/YamAN1x/actions/runs/45026812719).

- Az [aktív ITU-profil](an1x-active-itu-contract.md) támogatott belső időzítői
  be vannak kötve a gépütemezőbe és a CPU megszakításkezelésébe. A
  [TSTR-ellenőrzés](DEVELOPMENT_LOG.md#tstr-continuation-recheck--2026-11-22)
  megismételte a három `0xFFFF60` írást és a CPU folytatását. Ebben a
  firmware-futásban a megszakítás továbbítását és elfogadását még nem mértük.
- Az [SCI0-próbák](DEVELOPMENT_LOG.md#late-sci0-receive-probe-and-mame-comparison--2026-11-22)
  a bemeneti jelváltásokat, az [SCI1-próba](DEVELOPMENT_LOG.md#sci1-status-read-and-write-pairs--2026-11-22)
  az adás nyugtázását figyelte meg. Továbbra is nyitott annak bizonyítása,
  hogy a firmware az SCI0-n beolvassa a Note On és Note Off üzeneteket.
- A DSP-regiszterek megfigyelése és az időzített DSP-léptetés külön
  kísérleti profilokban működik. A firmware által előállított hang, a közös
  offline és valós idejű motor, a VST3 és a REAPER-próba még igazolásra vár.

A következő fejlesztés párosított indulási mérés a projekt gépén és a
`706dbb73281320c54d7c2f16262c1c3786f2be01` verzióra rögzített eredeti MAME
forráson. A TSTR-határnál a megszakítási kérést és a CPU általi elfogadást
kell megfigyelni, majd követni az ADC és az SCI inicializálását. Az első
reprodukálható eltérés alapján következik a célzott javítás. Ha mindkét futás
azonos feltételnél áll meg, a hiányzó konkrét bemenetet kell azonosítani.
Lásd az [aktív fejlesztési tervet](FIRST_REAPER_SOUND_PLAN_HUN.md#aktív-fejlesztési-terv)
és az [angol fejlesztési naplót](DEVELOPMENT_LOG.md).

Az alábbi bejegyzések a korábbi méréseket és az akkori fejlesztési
sorrendet őrzik. Ez a „Következő” és „Legutóbbi” címekre is vonatkozik.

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

## Következő korlátozott vizsgálati irány — jelölt

Érdemes lehet új, csak olvasó felvételt készíteni hosszabb előtörténettel a két
PKS-hívói olvasás körül, hogy láthatóvá válhat-e olyan adat-előállító írás,
amely a jelenlegi korlátozott operandusesemény-ablakon kívül esik. A cím,
bájtsáv, érték, nyers flag, időzítés és folytathatóság ellenőrzése maradjon
független; ebből ne következtessünk adatjelentésre vagy okságra. Ez csak
jelölt irány, még nem megvalósítás vagy elfogadási állítás.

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

## Következő korlátozott lépés — helyi jelöltirány

A következő kis fejlesztés legyen egy csak olvasó, korlátos megfigyelés a
firmware FFFF60 TSTR-írásairól: cím, bájtérték, ciklus/idő, nyers CPU-flag és
a folytatás rögzítésével. Az értéket és az időrendet a rögzített MAME-forrás
független ellenőrzésével kell összevetni. Az FFFF60 útvonal a friss, rögzített
ITU-profil mellett átjutott, de a jelenlegi végállapot-vizsgáló nem rögzíti a
TSTR eseményt; ezért pontos írási és IRQ-állítást még nem teszünk. A
szintetikus bemenet nem hardverkalibráció, az eredmény nem boot-, audio- vagy
REAPER-elfogadás.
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

## PKS-bemeneti időablakok — korábbi helyi alap, kibővítve a #306-ban — 2026-11-14

A csak olvasó megfigyelő a korábban látott címek mellett a statikusan
azonosított, igazított `2349EA` szót is rögzíti. A rögzített MAME-forrással
két friss, kilenc másodperces, passzív alapbeállítású próba készült; mindkettő
hat `39AC` forrás-pufferírást fogott meg. A `002A08` utólagos programszámláló-
értéknél olvasott `2349EA` adat `4000/FF00` volt (kijelölt felső bájt: `40`);
az első három írást 12 625, 20 125 és 27 625 ns-mal előzte meg. Az írt bájtok
`E0 00 20` voltak. A `001FD8` utólagos értéknél olvasott `237204` igazított szó
adata `FF00/00FF` volt (kijelölt alsó bájt: `00`); a következő három írást
10 375, 17 875 és 25 375 ns-mal előzte meg. Az írt bájtok `E0 00 00` voltak.
A CCR-pillanatképek nyers adatként maradnak meg, értelmezés nélkül. A két futás
26 nem trace-jellegű mezője egyezett. Az időbeli közelség nem bizonyít okozati
kapcsolatot vagy adatjelentést; hardveregyezés, teljes indulás, MIDI, DSP-minta,
hang és REAPER-elfogadás sincs igazolva. A ROM változatlan maradt, és a Git-en
kívül van. A következő jelölt lépés a korábbi utasítás/adatérték út követése,
független cím-, érték-, bájt-lane-, flag-, időzítési és folytathatósági
ellenőrzéssel.

## Beolvadt korlátozott firmware-diagnosztika — #286 — 2026-11-14

A #286 PR a véges próbakeretet 600 millió H8-ciklusra és 125 millió
visszahívásra emelte; a szeletmaximum 1 millió marad. Négy friss, csak olvasó AN1x
1.04 futás (AN3 0/1023, 4096/1 millió ciklusos szeletek) elérte a ciklushatárt
hozzáférési hiba nélkül. Az első AN3-konverzió ciklusa `95 706 795`, az AN0–AN3
pásztázás kezdete `95 707 121`, az AN4–AN7 pásztázásé `127 793 965`; az időpontok
mind a négy futásban egyeztek. A végső PC AN3=0 esetén `62010`, AN3=1023
esetén `1896`; a visszahívások száma szeletfüggő. Mindegyik futásnál nulla
VOP3-minta, `audio_accepted:false` és `firmware_boot_accepted:false`. Ez
szintetikus korlátozott profil, nem teljes hardver-, indulási, MIDI-, hang- vagy
REAPER-elfogadás. A ROM változatlan és a repositoryn kívül maradt.

## Nyitott elfogadási pontok

- A 39A4 rutinba írt értékek forrásának és hívóinak követése, független érték-, cím-, flag-, időzítési és folytathatósági ellenőrzéssel.
- Az indulás folytatása, a PKS-szerep és a MIDI note-on/note-off feldolgozás igazolása.
- DSP burkológörbe-, órajel- és táblázatadatok ellenőrzése; közös H8–VOP3 időalap.
- Reprodukálható első hang és WAV-összehasonlítás valódi AN1x felvétellel.
- Hosztadapter, VST3 és végül REAPER-próba.

A diagnosztikai profil és a teljes Yamaha-hardverelfogadás külön állapot. A helyi 1.04 ROM változatlan és a repositoryn kívül maradt; SHA-256: `4f72c8c595258ec9de83006287cc9b14f1450349a2253ebbf4d7437c22f95cbe`.
