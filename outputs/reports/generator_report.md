# Rapport du générateur d'erreurs

Généré par `src/inject_errors.py --version 1` (graine 13). Paires modifiées par split, type d'erreur et élément.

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

**rb-00455_e1** · chiffre_change · NIVEAU 290 → 390 · ERREUR ['NIVEAU']

- clairance (réf.) : `klm one eight four nine praha good evening radar contact descend to flight level two nine zero level by abrax`
- clairance (Whisper) : `Callan 1849, Praha, good evening, radar contact descent to flight level 290 level by Abrax.`
- collationnement réf. : `descend level two nine zero be level abrax klm one ni` → `descend level three nine zero be level abrax klm one ni`
- collationnement Whisper : `Send level 290, be leveled, bro.` → `Send level 390, be leveled, bro.`

**rb-00262_e1** · chiffre_change · NIVEAU 230 → 330 · ERREUR ['NIVEAU']

- clairance (réf.) : `csa nine two one descend to flight level two three zero`
- clairance (Whisper) : `CSI 921, descend to fly level 230.`
- collationnement réf. : `descending flight level two three zero csa nine two one` → `descending flight level three three zero csa nine two one`
- collationnement Whisper : `I'm going to go to 230, I'm going to go to 1.` → `I'm going to go to 330, I'm going to go to 1.`

**rb-00471_e1** · chiffre_change · NIVEAU 100 → 140 · ERREUR ['NIVEAU']

- clairance (réf.) : `csa six three three radar radar contact descend flight level one zero zero and speed two eighty or greater`
- clairance (Whisper) : `633H radar contact, descent flight level 1, 0, 0 and speed 280 or greater.`
- collationnement réf. : `one zero zero descending and increasing speed two eighty csa six` → `one four zero descending and increasing speed two eighty csa six`
- collationnement Whisper : `1-0-0, descending and increasing speed 280, CSA 60.` → `1-4-0, descending and increasing speed 280, CSA 60.`

**rb-00981_e1** · chiffre_change · NIVEAU 310 → 210 · ERREUR ['NIVEAU']

- clairance (réf.) : `air berlin two two zero zero cross cerno flight level three one zero above`
- clairance (Whisper) : `Air Berlin 2200 Cross Cerno Flight Level 310 above`
- collationnement réf. : `cerno three one zero or above air berlin two two zero zero` → `cerno two one zero or above air berlin two two zero zero`
- collationnement Whisper : `Cerno 310, BASA Berlin, 2200.` → `Cerno 210, BASA Berlin, 2200.`

**rb-00733_e1** · chiffre_change · NIVEAU 250 → 290 · ERREUR ['NIVEAU']

- clairance (réf.) : `air berlin three one seven ready descend flight level two five zero cross kolad at level`
- clairance (Whisper) : `I'm building 317 November, I'm ready to send 5 level 250 cross-coated level.`
- collationnement réf. : `air berlin three one seven descending level two five zero to be level` → `air berlin three one seven descending level two nine zero to be level`
- collationnement Whisper : `7.317, returning to level 250, to level 50.` → `7.317, returning to level 290, to level 50.`

**rb-01093_e1** · chiffre_change · NIVEAU 290 → 390 · ERREUR ['NIVEAU']

- clairance (réf.) : `lot three seven kilo descend flight level two nine zero`
- clairance (Whisper) : `LOT 37 KILODESCEN SLIDE LOT 290`
- collationnement réf. : `descending flight level two nine zero lot three seven kilo thank you` → `descending flight level three nine zero lot three seven kilo thank you`
- collationnement Whisper : `This is Black number 290, log 272, thank you.` → `This is Black number 390, log 272, thank you.`

**rb-01347_e1** · chiffre_change · NIVEAU 310 → 390 · ERREUR ['NIVEAU']

- clairance (réf.) : `sky travel six eight two radar contact climb to flight level three one zero direct pisam`
- clairance (Whisper) : `SkyTL 6A2, Praha radar, Dobrý večer, radar contact. Clam2Flight Level 310, direct PISAM.`
- collationnement réf. : `climb level three one zero direct to pisam sky travel six eight two` → `climb level three nine zero direct to pisam sky travel six eight two`
- collationnement Whisper : `I know, 310 direct to Pisa, Mascara, Tava, Zasuzay, 2.` → `I know, 390 direct to Pisa, Mascara, Tava, Zasuzay, 2.`

**rb-00758_e1** · chiffre_change · NIVEAU 290 → 250 · ERREUR ['NIVEAU']

- clairance (réf.) : `wizz air five three five praha hello radar contact descend flight level two nine zero level by tomti`
- clairance (Whisper) : `WIZER 535, Praha, HALAU, RIDA, CONTEXT, DESCENFLY LEVEL 290, LEVEL BY TOMTY.`
- collationnement réf. : `descending flight level two nine zero be level over tomti wizz air five three five` → `descending flight level two five zero be level over tomti wizz air five three five`
- collationnement Whisper : `Standing fight level 290B level over Tom T with FIT-590B.` → `Standing fight level 250B level over Tom T with FIT-590B.`

**rb-00286_e1** · chiffre_change · NIVEAU 140 → 100 · ERREUR ['NIVEAU']

- clairance (réf.) : `jobair zero eighty one now climb to flight level one four zero`
- clairance (Whisper) : `081 now go on to flight level 140.`
- collationnement réf. : `climbing now one four zero jobair zero eight o` → `climbing now one zero zero jobair zero eight o`
- collationnement Whisper : `Cleaning now 140-081.` → `Cleaning now 100-081.`

**rb-00928_e1** · chiffre_change · NIVEAU 310 → 390 · ERREUR ['NIVEAU']

- clairance (réf.) : `lot three five four descend flight level three one zero`
- clairance (Whisper) : `LAT 3 5 4 DESCENES FLIGHT LEVEL 3 1 0`
- collationnement réf. : `thank you very much flight level three one zero lot three five four` → `thank you very much flight level three nine zero lot three five four`
- collationnement Whisper : `Thank you very much. Airflagway 310-Lot 354.` → `Thank you very much. Airflagway 390-Lot 354.`

**rb-01094_e1** · chiffre_change · NIVEAU 340 → 300 · ERREUR ['NIVEAU']

- clairance (réf.) : `easy six one three golf climb flight level three four zero`
- clairance (Whisper) : `Easy 613, Gulfclown Flight Level 340.`
- collationnement réf. : `climb flight level three four zero request flight level three seven zero as final easy six one three golf` → `climb flight level three zero zero request flight level three seven zero as final easy six one three golf`
- collationnement Whisper : `Kinnah Translator 340, Kinnah Translator 370S final, EC613 Gulf.` → `Kinnah Translator 300, Kinnah Translator 370S final, EC613 Gulf.`

**rb-00162_e1** · chiffre_change · NIVEAU 130 → 120 · ERREUR ['NIVEAU']

- clairance (réf.) : `hello lufthansa two hotel tango praha radar radar contact descend flight level one three zero information kilo`
- clairance (Whisper) : `hello Lufthansa 2 hotel Tango Praha radar radar contact descent flight level one three zero information kill`
- collationnement réf. : `descending level one three zero kilo is on board lufthansa two hotel tango and are there any shortcuts possible we are little bit behind` → `descending level one two zero kilo is on board lufthansa two hotel tango and are there any shortcuts possible we are little bit behind`
- collationnement Whisper : `Sending level 130, Kilo is on board of sensor to Tango. And are there any shortcuts possible? We're a little bit behind.` → `Sending level 120, Kilo is on board of sensor to Tango. And are there any shortcuts possible? We're a little bit behind.`

**rb-00635_e1** · chiffre_change · NIVEAU 280 → 230 · ERREUR ['NIVEAU']

- clairance (réf.) : `cimber five one eight when ready descend flight level two eight zero level by hotel delta oscar`
- clairance (Whisper) : `Kimber 518 when ready. Decentral level 280. Label by Hotel Delta Oscar.`
- collationnement réf. : `descend to flight level two eight zero by hotel delta oscar cimber five one eight` → `descend to flight level two three zero by hotel delta oscar cimber five one eight`
- collationnement Whisper : `Attempt flight level 280 by Hotel Delta Oscar, Canberra 518.` → `Attempt flight level 230 by Hotel Delta Oscar, Canberra 518.`

**rb-00585_e1** · chiffre_change · NIVEAU 90 → 50 · ERREUR ['NIVEAU']

- clairance (réf.) : `csa four eight one descend flight level nine zero contact ruzyne radar one one nine decimal zero`
- clairance (Whisper) : `I can see you in the flight level. Good evening.`
- collationnement réf. : `descend flight level nine zero and one one nine decimal zero csa four eight one` → `descend flight level five zero and one one nine decimal zero csa four eight one`
- collationnement Whisper : `BASAN PLATER 90 and 119.0 CSA 482 NOS, WHA` → `BASAN PLATER 50 and 119.0 CSA 482 NOS, WHA`

**rb-00659_e1** · chiffre_change · NIVEAU 100 → 140 · ERREUR ['NIVEAU']

- clairance (réf.) : `nor shuttle three five eight zero descend flight level one zero zero`
- clairance (Whisper) : `So,`
- collationnement réf. : `descend flight level one zero zero nor shuttle three five` → `descend flight level one four zero nor shuttle three five`
- collationnement Whisper : `Decentral 1-0-0, North Shuttle 3-5.` → `Decentral 1-4-0, North Shuttle 3-5.`

**rb-01329_e1** · chiffre_change · NIVEAU 290 → 390 · ERREUR ['NIVEAU']

- clairance (réf.) : `air berlin three six zero five descend flight level two nine zero rate one thousand five hundred feet per minute or greater`
- clairance (Whisper) : `Erdogan 3605, descend flight level 2, 900, rate 1500, PPM, getra.`
- collationnement réf. : `descending level two nine zero rate of descend one thousand five hundred or more air berlin three six zero` → `descending level three nine zero rate of descend one thousand five hundred or more air berlin three six zero`
- collationnement Whisper : `Sending level 290 with a rate of descent 1500, more early 360.` → `Sending level 390 with a rate of descent 1500, more early 360.`

**rb-00157_e1** · chiffre_change · NIVEAU 300 → 200 · ERREUR ['NIVEAU']

- clairance (réf.) : `airbridge cargo three eight nine descend flight level three zero zero rate one thousand five hundred feet per minute or greater`
- clairance (Whisper) : `Airbridge Cargo 38900, I'm flight level 300, rate 1500 feet per meter, Gator.`
- collationnement réf. : `leaving flight level three four zero descending flight level three zero zero rate one thousand five hundred or greater airbridge cargo three eight nine` → `leaving flight level three four zero descending flight level two zero zero rate one thousand five hundred or greater airbridge cargo three eight nine`
- collationnement Whisper : `I live in flat level 340, descending flat level 3-0-0, east 1-2-5-9-0, right side wish character 389.` → `I live in flat level 340, descending flat level 2-0-0, east 1-2-5-9-0, right side wish character 389.`

**rb-00820_e1** · chiffre_change · NIVEAU 100 → 140 · ERREUR ['NIVEAU']

- clairance (réf.) : `emirates one three nine heavy praha radar radar contact descend flight level one zero zero intercept llz runway three one information papa`
- clairance (Whisper) : `AMH 139 Heavy, Praha radar radar contact descent flight level 100 interceptor Klajeza runway 31, information papa.`
- collationnement réf. : `cend flight level one zero zero intercept the llz runway three one emirates one three nine` → `cend flight level one four zero intercept the llz runway three one emirates one three nine`
- collationnement Whisper : `Send flight level 100, intercept the localizer, runway 31, Emirates 139.` → `Send flight level 140, intercept the localizer, runway 31, Emirates 139.`

**rb-00123_e1** · chiffre_change · NIVEAU 290 → 390 · ERREUR ['NIVEAU']

- clairance (réf.) : `austrian three zero six mike praha good evening radar contact descend to flight level two nine zero level by abrak`
- clairance (Whisper) : `Australian 306 Mike Praha, good evening. Reda Contact Descent to Flight Level 290 Level by Abrax.`
- collationnement réf. : `descend two nine zero level by abrak austrian three zero six mike` → `descend three nine zero level by abrak austrian three zero six mike`
- collationnement Whisper : `Sir, 290-LEVEL-PAIO-FLAG-470-306-SEC.` → `Sir, 390-LEVEL-PAIO-FLAG-470-306-SEC.`

**rb-00567_e1** · chiffre_change · NIVEAU 340 → 300 · ERREUR ['NIVEAU']

- clairance (réf.) : `air berlin two two zero zero praha radar contact climb flight level three four zero`
- clairance (Whisper) : `Air Berlin 2200 Praha, ahoj radar contact, clown flight level 340`
- collationnement réf. : `climb level three four zero air berlin two two zero zero` → `climb level three zero zero air berlin two two zero zero`
- collationnement Whisper : `Flight level 340, I will be in 2200.` → `Flight level 300, I will be in 2200.`
