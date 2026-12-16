# Rapport du générateur d'erreurs

Généré par `src/inject_errors.py`. Paires modifiées par split, type d'erreur et élément.

| Split | Type d'erreur | Élément | Paires |
|---|---|---|---|
| train | chiffre_change | NIVEAU | 168 |
| val | chiffre_change | NIVEAU | 26 |

## Répartition des statuts après enrichissement

| Split | CORRECT | INCOMPLET | ERREUR | Total |
|---|---|---|---|---|
| train | 1275 (80%) | 145 (9%) | 180 (11%) | 1600 |
| val | 228 (81%) | 27 (10%) | 27 (10%) | 282 |

## Échantillon à relire (20 paires du train)

**rb-00100_e1** · one three zero → one two zero

- clairance (réf.) : `csa five victor papa praha radar contact descend flight level one three zero information oscar high speed approved`
- clairance (Whisper) : `CSEF, I'm Victor Papa. Dobrý den, Praha, radar contact. This is Flight 1130, information, Oscar, high speed approved.`
- collationnement réf. : `descend flight level one three zero high speed approved csa five vi` → `descend flight level one two zero high speed approved csa five vi`
- collationnement Whisper : `Distance order 130 high speed approved TSA 5.` → `Distance order 120 high speed approved TSA 5.`

**rb-00742_e1** · six zero → seven zero

- clairance (réf.) : `sky travel one zero one zero climb to flight level six zero`
- clairance (Whisper) : `SkyTable 1010, climb to flight level 630.`
- collationnement réf. : `climb level six zero sky travel one zero one zero` → `climb level seven zero sky travel one zero one zero`
- collationnement Whisper : `Climb letter 60, SkyTravel 1010.` → `Climb letter 70, SkyTravel 1010.`

**rb-00384_e1** · one six zero → one seven zero

- clairance (réf.) : `speed bird eight six one good morning radar radar contact roger straight ahead expect vectors for shortcut flight level one six zero`
- clairance (Whisper) : `Spirbate, six one. Good morning, radar contact. Roger. Stay ahead. Expect vectors for shortcuts. Flight level one, six zero.`
- collationnement réf. : `ok straight ahead expecting vectors for shortcut climbing level one six zero speed bird eight six` → `ok straight ahead expecting vectors for shortcut climbing level one seven zero speed bird eight six`
- collationnement Whisper : `Okay, straight ahead. Expecting vectors for shortcut climbing level 160 speed bird 865.` → `Okay, straight ahead. Expecting vectors for shortcut climbing level 170 speed bird 865.`

**rb-01176_e1** · three three zero → three two zero

- clairance (réf.) : `sky travel eight two four climb flight level three three zero`
- clairance (Whisper) : `SkyTraddle 824, ConfLawLawL330.`
- collationnement réf. : `climb level three three zero sky travel eight two fou` → `climb level three two zero sky travel eight two fou`
- collationnement Whisper : `I'll link over 330-Sky-3824.` → `I'll link over 320-Sky-3824.`

**rb-00276_e1** · three four zero → two four zero

- clairance (réf.) : `germania eight nine seven zero praha radar contact climb flight level three four zero`
- clairance (Whisper) : `VYMANENENA 70PRAHA DEJDA CONTACT CONFIDO 340`
- collationnement réf. : `climb flight level three four zero germania eight nine seven zero` → `climb flight level two four zero germania eight nine seven zero`
- collationnement Whisper : `Climb flight level 340, Germania 8970.` → `Climb flight level 240, Germania 8970.`

**rb-00016_e1** · three three zero → two three zero

- clairance (réf.) : `donavia three zero six praha radar contact climb flight level three three zero`
- clairance (Whisper) : `Donavia 306 Praha Holiday D'Arc Contact Clown Flight Level 330.`
- collationnement réf. : `climbing flight level three three zero donavia three zero six thank you` → `climbing flight level two three zero donavia three zero six thank you`
- collationnement Whisper : `Climbing, flat level 330, Donald 306, thank you.` → `Climbing, flat level 230, Donald 306, thank you.`

**rb-00588_e1** · one six zero → one seven zero

- clairance (réf.) : `good day beline nine nine zero eight radar radar contact climb to flight level one six zero`
- clairance (Whisper) : `Good day, Beeline 90908, radar contact, climb to flight level 160.`
- collationnement réf. : `climb to flight level one six zero beline nine nine zero eight` → `climb to flight level one seven zero beline nine nine zero eight`
- collationnement Whisper : `Time to flight level 160, B-LINE 9908.` → `Time to flight level 170, B-LINE 9908.`

**rb-00337_e1** · eight zero → three zero

- clairance (réf.) : `csa three kilo foxtrot radar radar contact climb flight level eight zero`
- clairance (Whisper) : `VIEČES, JESSEI, TRIKILO FOX RAIDARIA, CONTACTUVÁM FLIGHT LEVEL A0`
- collationnement réf. : `climb flight level eight zero csa three kilo foxtrot` → `climb flight level three zero csa three kilo foxtrot`
- collationnement Whisper : `On flight low 80, CSC, take a look.` → `On flight low 30, CSC, take a look.`

**rb-00214_e1** · one zero zero → one four zero

- clairance (réf.) : `csa three charlie zulu radar radar contact descend flight level one zero zero high speed approved and oscar`
- clairance (Whisper) : `Good morning, I'm C3 Charizard Radar and Contact Decent Flight Law 100 High Speed Approved.`
- collationnement réf. : `descending flight level one zero zero high speed approved check oscar csa three charlie zulu` → `descending flight level one four zero high speed approved check oscar csa three charlie zulu`
- collationnement Whisper : `Disending cloud 100, high speed at root, Czechoskars, CSA 3, Charly.` → `Disending cloud 140, high speed at root, Czechoskars, CSA 3, Charly.`

**rb-01063_e1** · three four zero → two four zero

- clairance (réf.) : `good afternoon turkish one seven seven zero praha radar contact climb flight level three four zero`
- clairance (Whisper) : `Good afternoon to Kishwam 770, Praha radar contact. Clown flight level 340.`
- collationnement réf. : `climbing three four zero turkish one seven seven zero` → `climbing two four zero turkish one seven seven zero`
- collationnement Whisper : `Kalamin 340 Turkish 1770.` → `Kalamin 240 Turkish 1770.`

**rb-00861_e1** · two nine zero → two five zero

- clairance (réf.) : `csa two eight seven descend to flight level two nine zero`
- clairance (Whisper) : `68287 descent to flight level 290.`
- collationnement réf. : `descend flight level two nine zero csa two eight` → `descend flight level two five zero csa two eight`
- collationnement Whisper : `Decent, Fodula 290, CZ-828.` → `Decent, Fodula 250, CZ-828.`

**rb-00156_e1** · one three zero → one two zero

- clairance (réf.) : `csa six three one praha radar contact descend flight level one three zero info oscar standard speed`
- clairance (Whisper) : `Good morning, I'm from Praha, radar contact distance flyable 130, info OSCAR, standard speed.`
- collationnement réf. : `scending flight level one three zero and keeping standard speed csa six three one` → `scending flight level one two zero and keeping standard speed csa six three one`
- collationnement Whisper : `Send a name by the 130 and keep standard speed, CSA 631.` → `Send a name by the 120 and keep standard speed, CSA 631.`

**rb-00768_e1** · one seven zero → one one zero

- clairance (réf.) : `and csa nine zero five descend to flight level one seven zero`
- clairance (Whisper) : `CSI 905 descent to 50170.`
- collationnement réf. : `flight level one seven zero direct evemi csa nine zero five` → `flight level one one zero direct evemi csa nine zero five`
- collationnement Whisper : `I'm the pilot 170, direct FMC, plane 905` → `I'm the pilot 110, direct FMC, plane 905`

**rb-00617_e1** · six zero → seven zero

- clairance (réf.) : `csa six one eight radar radar contact climb to flight level six zero`
- clairance (Whisper) : `Good evening, CSC 618, radar contact, climb to flight level 6.0.`
- collationnement réf. : `climb to flight level six zero csa six one eight` → `climb to flight level seven zero csa six one eight`
- collationnement Whisper : `Client flight level 60, CSH 618.` → `Client flight level 70, CSH 618.`

**rb-00487_e1** · one three zero → one two zero

- clairance (réf.) : `good day turkish one seven six nine radar radar contact descend flight level one three zero oscar correct`
- clairance (Whisper) : `Good day, Turkish one seven six nine radar radar contact, I'm flight level one three zero, Oscar correct.`
- collationnement réf. : `descend flight level one three zero turkish one seven six nine` → `descend flight level one two zero turkish one seven six nine`
- collationnement Whisper : `Flight level 130, Turkish 17690.` → `Flight level 120, Turkish 17690.`

**rb-00567_e1** · three four zero → three zero zero

- clairance (réf.) : `air berlin two two zero zero praha radar contact climb flight level three four zero`
- clairance (Whisper) : `Air Berlin 2200 Praha, ahoj radar contact, clown flight level 340`
- collationnement réf. : `climb level three four zero air berlin two two zero zero` → `climb level three zero zero air berlin two two zero zero`
- collationnement Whisper : `Flight level 340, I will be in 2200.` → `Flight level 300, I will be in 2200.`

**rb-00575_e1** · nine zero → five zero

- clairance (réf.) : `csa two mike charlie descend flight level nine zero and contact radar one one nine zero`
- clairance (Whisper) : `CSA2 Mike Charlie, descent flight level M90 and contact radar 1100.`
- collationnement réf. : `descending nine zero and radar one one nine zero two mike charlie` → `descending five zero and radar one one nine zero two mike charlie`
- collationnement Whisper : `This is an Inc. 90 and radar 1100. They're on a station, also Mike Charlie.` → `This is an Inc. 50 and radar 1100. They're on a station, also Mike Charlie.`

**rb-01123_e1** · one three zero → one two zero

- clairance (réf.) : `csa five one seven radar contact descend flight level one three zero`
- clairance (Whisper) : `I'm sorry, good morning, real contact, this is flight double one three zero.`
- collationnement réf. : `continue down flight level one three zero with oscar csa five one` → `continue down flight level one two zero with oscar csa five one`
- collationnement Whisper : `I'll continue down for a low one three zero with of gas here safe hours.` → `I'll continue down for a low one two zero with of gas here safe hours.`

**rb-00981_e1** · three one zero → two one zero

- clairance (réf.) : `air berlin two two zero zero cross cerno flight level three one zero above`
- clairance (Whisper) : `Air Berlin 2200 Cross Cerno Flight Level 310 above`
- collationnement réf. : `cerno three one zero or above air berlin two two zero zero` → `cerno two one zero or above air berlin two two zero zero`
- collationnement Whisper : `Cerno 310, BASA Berlin, 2200.` → `Cerno 210, BASA Berlin, 2200.`

**rb-00460_e1** · eight zero → three zero

- clairance (réf.) : `beair one four zero descend flight level eight zero`
- clairance (Whisper) : `We are 140, distance flight over 80.`
- collationnement réf. : `descend flight level eight zero beair one four` → `descend flight level three zero beair one four`
- collationnement Whisper : `It's a flight or 80B at 1.5.` → `It's a flight or 30B at 1.5.`
