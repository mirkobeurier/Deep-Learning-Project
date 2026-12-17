# Rapport du générateur d'erreurs

Généré par `src/inject_errors.py --version 2` (graine 13). Paires modifiées par split, type d'erreur et élément.

| Split | Type d'erreur | Élément | Paires |
|---|---|---|---|
| train | accuse_simple | — | 1 |
| train | chiffre_change | CAP | 21 |
| train | chiffre_change | FRÉQUENCE | 62 |
| train | chiffre_change | NIVEAU | 168 |
| train | chiffre_change | QNH | 8 |
| train | chiffre_change | TRANSPONDEUR | 10 |
| train | chiffre_change | VITESSE | 5 |
| train | confusion | CAP | 4 |
| train | confusion | NIVEAU | 64 |
| train | indicatif_proche | INDICATIF | 134 |
| train | inversion | CAP | 2 |
| train | inversion | FRÉQUENCE | 47 |
| train | inversion | NIVEAU | 64 |
| train | inversion | PISTE | 62 |
| train | inversion | QNH | 4 |
| train | inversion | TRANSPONDEUR | 9 |
| train | omission | CAP | 20 |
| train | omission | FRÉQUENCE | 52 |
| train | omission | NIVEAU | 137 |
| train | omission | PISTE | 51 |
| train | omission | QNH | 7 |
| train | omission | TRANSPONDEUR | 10 |
| train | omission | VITESSE | 5 |
| train | sens_inverse | CAP | 16 |
| train | wilco | CAP | 5 |
| train | wilco | FRÉQUENCE | 24 |
| train | wilco | NIVEAU | 31 |
| train | wilco | PISTE | 16 |
| train | wilco | QNH | 2 |
| train | wilco | ROUTE | 13 |
| train | wilco | TRANSPONDEUR | 2 |
| val | chiffre_change | CAP | 6 |
| val | chiffre_change | FRÉQUENCE | 12 |
| val | chiffre_change | NIVEAU | 26 |
| val | chiffre_change | QNH | 4 |
| val | chiffre_change | TRANSPONDEUR | 1 |
| val | confusion | CAP | 3 |
| val | confusion | NIVEAU | 13 |
| val | indicatif_proche | INDICATIF | 23 |
| val | inversion | CAP | 2 |
| val | inversion | FRÉQUENCE | 11 |
| val | inversion | NIVEAU | 7 |
| val | inversion | PISTE | 12 |
| val | inversion | QNH | 1 |
| val | inversion | TRANSPONDEUR | 1 |
| val | omission | CAP | 5 |
| val | omission | FRÉQUENCE | 12 |
| val | omission | NIVEAU | 22 |
| val | omission | PISTE | 10 |
| val | omission | QNH | 4 |
| val | omission | TRANSPONDEUR | 1 |
| val | sens_inverse | CAP | 5 |
| val | wilco | CAP | 2 |
| val | wilco | FRÉQUENCE | 5 |
| val | wilco | NIVEAU | 4 |
| val | wilco | PISTE | 1 |

## Répartition des statuts après enrichissement

| Split | CORRECT | INCOMPLET | ERREUR | Total |
|---|---|---|---|---|
| train | 1276 (51%) | 510 (21%) | 692 (28%) | 2478 |
| val | 228 (51%) | 91 (20%) | 128 (29%) | 447 |

## Échantillon à relire (20 paires du train)

**rb-00532_e3** · omission · FRÉQUENCE 120275 retiré · INCOMPLET ['FRÉQUENCE']

- clairance (réf.) : `beair five five one contact praha radar one two zero decimal two seven five`
- clairance (Whisper) : `Via the 551 contact na harinaar 120275 at Fisano.`
- collationnement réf. : `one two zero two seven five for praha radar beair five five o` → `for praha radar beair five five o`
- collationnement Whisper : `120275, Operator Radar, BF4.` → `Operator Radar, BF4.`

**rb-00325_e2** · omission · QNH 1019 retiré · INCOMPLET ['QNH']

- clairance (réf.) : `csa five papa charlie descend four thousand feet qnh one zero one nine report ready for visual`
- clairance (Whisper) : `C-SIFE 588, send 4000 feet to the 1019 report ready for visual.`
- collationnement réf. : `copy descend four thousand feet qnh one zero one nine call you when ready for visual csa five papa cha` → `copy descend four thousand feet call you when ready for visual csa five papa cha`
- collationnement Whisper : `Copy, descend 4000 feet, QNH1019, I call you on R24, we just see if I copy, check.` → `Copy, descend 4000 feet, I call you on R24, we just see if I copy, check.`

**rb-00594_e5** · wilco · collationnement remplacé par « roger » + indicatif · INCOMPLET ['NIVEAU']

- clairance (réf.) : `hello easy eight zero eight uniform praha radar contact climb flight level one six zero no speed limit`
- clairance (Whisper) : `Hello, Easy 808 Uniform, Praha radar contact on Flight 1160, no speed limit.`
- collationnement réf. : `climb flight level one six zero no speed easy eight zero eight uniform` → `roger easy eight zero eight uniform`
- collationnement Whisper : `Half level 160, no speed. Is he 808 uniforms?` → `Roger, he 808.`

**rb-01224_e1** · chiffre_change · TRANSPONDEUR 1447 → 1441 · ERREUR ['TRANSPONDEUR']

- clairance (réf.) : `sky travel six eight two ruzyne delivery startup approve time check five two cleared to destinations via one departure squawk one four four seven`
- clairance (Whisper) : `We share schedule 682, Rozier delivery, startup approved, time check 5-2, crew 2, destinations via Pogitse 1-Hotel departure, squawk 1447.`
- collationnement réf. : `runway one three for departure and follow one hotel squawk one four four seven startup approved sky travel six eight two` → `runway one three for departure and follow one hotel squawk one four four one startup approved sky travel six eight two`
- collationnement Whisper : `Turnway 1340 departure and follow Vojžicevan hotel, call 1447, start approved Skytrave 682` → `Turnway 1340 departure and follow Vojžicevan hotel, call 1441, start approved Skytrave 682`

**rb-00924_e3** · omission · NIVEAU 340 retiré · INCOMPLET ['NIVEAU']

- clairance (réf.) : `austrian three seven one quebec praha hello radar contact climb flight level three four zero`
- clairance (Whisper) : `I'm on Quebec, but I'll go to the airport, I'll go to the airport, I'll go to the airport, I'll go to the airport.`
- collationnement réf. : `climbing level three four zero and request level three eight zero please austrian three seven one quebec` → `and request level three eight zero please austrian three seven one quebec`
- collationnement Whisper : `Call number 340, and request number 380, please. I'll be back.` → `Call number, and request number 380, please. I'll be back.`

**rb-01425_e2** · inversion · FRÉQUENCE 120275 → 120725 · ERREUR ['FRÉQUENCE']

- clairance (réf.) : `lufthansa two juliett whiskey contact radar one two zero decimal two seven five good by`
- clairance (Whisper) : `Hello 222, Kentucky, contact radar 120.275. Goodbye.`
- collationnement réf. : `one two zero two seven five lufthansa two juliett whiskey bye` → `one two zero seven two five lufthansa two juliett whiskey bye`
- collationnement Whisper : `120275, Loftensor 2365.` → `120725, Loftensor 2365.`

**rb-00962_e4** · omission · CAP 330 retiré · INCOMPLET ['CAP']

- clairance (réf.) : `austrian seven one one zulu for clear of traffic turn right heading three three zero`
- clairance (Whisper) : `Austrian 711 ZULU for clear of traffic then right heading 330.`
- collationnement réf. : `right heading three three zero austrian seven one one zulu` → `austrian seven one one zulu`
- collationnement Whisper : `Right heading 330, train 711 to loop.` → `Train 711 to loop.`

**rb-00392_e2** · inversion · PISTE 31 → 13 · ERREUR ['PISTE']

- clairance (réf.) : `klm three five one turn right heading two eight zero runway three one`
- clairance (Whisper) : `Channel 135, Antena Rice heading 280 Intercept, class 0831.`
- collationnement réf. : `right turn heading two eight zero to localizer three one klm three five` → `right turn heading two eight zero to localizer one three klm three five`
- collationnement Whisper : `Right, turn heading 280 for the localizer, 3-1-K-1-3-5.` → `Right, turn heading 280 for the localizer, 1-3-K-1-3-5.`

**rb-01145_e1** · chiffre_change · NIVEAU 300 → 200 · ERREUR ['NIVEAU']

- clairance (réf.) : `air moldova eight six three descend to flight level three zero zero reach level by rapet`
- clairance (Whisper) : `Moldova 863, descend to 43300, reach level by rapid.`
- collationnement réf. : `descend three zero zero we ll be over rapet moldova eight six three` → `descend two zero zero we ll be over rapet moldova eight six three`
- collationnement Whisper : `Send 300, we'll be over, answer, Moldova 860` → `Send 200, we'll be over, answer, Moldova 860`

**rb-01428_e3** · inversion · NIVEAU 340 → 430 · ERREUR ['NIVEAU']

- clairance (réf.) : `russia two five eight squawk one four five zero and climb to flight level three four zero`
- clairance (Whisper) : `Russia, Russia 258, squawk 1450 and climb to flight level 340.`
- collationnement réf. : `climb flight level three four zero new squawk one four five zero russia two five eight` → `climb flight level four three zero new squawk one four five zero russia two five eight`
- collationnement Whisper : `Kwanfa T-Vol 340, Veskok 1450, Russia 258.` → `Kwanfa T-Vol 430, Veskok 1450, Russia 258.`

**rb-00247_e2** · indicatif_proche · indicatif 927 → 127 · ERREUR ['INDICATIF']

- clairance (réf.) : `csa nine two seven radar radar contact descend flight level one four zero`
- clairance (Whisper) : `Přesina 7, Dobrý den Radar, Radar Contact is on flight level 140.`
- collationnement réf. : `descend level one four zero csa nine two seven` → `descend level one four zero csa one two seven`
- collationnement Whisper : `I didn't follow 140C, say 927` → `I didn't follow 140C, say 127`

**rb-00799_e2** · omission · QNH 1018 retiré · INCOMPLET ['QNH']

- clairance (réf.) : `air france two four eight two descend four thousand feet qnh one zero one eight`
- clairance (Whisper) : `FAST 242, descent 4000 feet in each van, zero, nine.`
- collationnement réf. : `descending four thousand feet qnh one zero one eight air france two four eight two` → `descending four thousand feet air france two four eight two`
- collationnement Whisper : `Sending a photo, that's it. QNH 1018, I'm going to answer 2482.` → `Sending a photo, that's it. I'm going to answer 2482.`

**rb-00733_e1** · chiffre_change · NIVEAU 250 → 290 · ERREUR ['NIVEAU']

- clairance (réf.) : `air berlin three one seven ready descend flight level two five zero cross kolad at level`
- clairance (Whisper) : `I'm building 317 November, I'm ready to send 5 level 250 cross-coated level.`
- collationnement réf. : `air berlin three one seven descending level two five zero to be level` → `air berlin three one seven descending level two nine zero to be level`
- collationnement Whisper : `7.317, returning to level 250, to level 50.` → `7.317, returning to level 290, to level 50.`

**rb-00830_e1** · chiffre_change · FRÉQUENCE 118375 → 118315 · ERREUR ['FRÉQUENCE']

- clairance (réf.) : `lot five two six contact praha radar one one eight decimal three seven five`
- clairance (Whisper) : `Lot 526 contact with radar 119.375. Do slyšenia.`
- collationnement réf. : `one one eight three seven five lot five two six` → `one one eight three one five lot five two six`
- collationnement Whisper : `118375, slot 526, no слышional.` → `118315, slot 526, no слышional.`

**rb-00225_e1** · chiffre_change · CAP 300 → 340 · ERREUR ['CAP']

- clairance (réf.) : `austrian seven one one zulu descend flight level nine zero turn left heading three zero zero`
- clairance (Whisper) : `Austria, I'm on Manuzulu, Defend Flight Level 9, to the level 3, 0, 0.`
- collationnement réf. : `left heading three zero zero descending level nine zero austrian seven one one zulu` → `left heading three four zero descending level nine zero austrian seven one one zulu`
- collationnement Whisper : `Lieutenant 300, Lieutenant level 90, 711, sir.` → `Lieutenant 340, Lieutenant level 90, 711, sir.`

**rb-01015_e1** · chiffre_change · FRÉQUENCE 134590 → 134550 · ERREUR ['FRÉQUENCE']

- clairance (réf.) : `germania eight nine seven zero for higher level contact praha one three four decimal five nine zero good bye`
- clairance (Whisper) : `GEMANI 170 FOR HALAVAL KONTACT PRAHA 1 3 4.590 GOODBYE`
- collationnement réf. : `one three four five nine zero germania eight nine seven zero by` → `one three four five five zero germania eight nine seven zero by`
- collationnement Whisper : `134590, Gamania 89705.` → `134550, Gamania 89705.`

**rb-00161_e3** · inversion · NIVEAU 310 → 130 · ERREUR ['NIVEAU']

- clairance (réf.) : `sky shuttle one one four zero hello radar contact descend flight level three one zero`
- clairance (Whisper) : `SK shuttle one one four zero low regular contact distance five three one zero`
- collationnement réf. : `ing flight level three one zero shuttle one one four ze and sky shuttle one one four zero what is the reason for we already descen` → `ing flight level one three zero shuttle one one four ze and sky shuttle one one four zero what is the reason for we already descen`
- collationnement Whisper : `And then, in the light level, 310, national 1140. And, Kass, I don't want to go. What is the reason for the ODD 10?` → `And then, in the light level, 130, national 1140. And, Kass, I don't want to go. What is the reason for the ODD 10?`

**rb-00708_e1** · sens_inverse · CAP left → right · ERREUR ['CAP']

- clairance (réf.) : `csa six one eight turn left heading two nine zero`
- clairance (Whisper) : `CSI 618 to 10 laveringca 290.`
- collationnement réf. : `turn left heading two nine zero csa six one eight` → `turn right heading two nine zero csa six one eight`
- collationnement Whisper : `and left heading to 9063618.` → `and right heading to 9063618.`

**rb-01323_e3** · omission · NIVEAU 250 retiré · INCOMPLET ['NIVEAU']

- clairance (réf.) : `lufthansa two five three one descend flight level two five zero kolad at level`
- clairance (Whisper) : `Zanzar 2531, descend flight level 250, call at level.`
- collationnement réf. : `lufthansa two five three one descending two five zero to be kolad at level` → `lufthansa two five three one to be kolad at level`
- collationnement Whisper : `Post on the 253-1, visiting 250 to the call added levels.` → `Post on the 253-1, visiting to the call added levels.`

**rb-01396_e1** · indicatif_proche · indicatif bravo charlie → charlie bravo · ERREUR ['INDICATIF']

- clairance (réf.) : `csa six bravo charlie runway three one clear to land wind one nine zero degrees five knots`
- clairance (Whisper) : `This is 6 Bravo Charrier, runway 3-1-Q2-1, wind 190 degrees, 5 knots.`
- collationnement réf. : `clear to land runway three one csa six bravo charlie` → `clear to land runway three one csa six charlie bravo`
- collationnement Whisper : `88831, CSE6, Bravo, Charlie.` → `88831, CSE6, Charlie, Bravo.`
