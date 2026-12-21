# Cadadyada cusub → maragmagazine.so

Bil kasta, cadadka cusub halkan ayaa lagu dhigaa. Folder cusub u samee cadad kasta:

```
cadadyo-cusub/
  cadadka-21/
    cadad.txt          ← lambarka, taariikhda (eeg tusaalaha)
    cadadka-21.pdf     ← PDF-ka cadadka (hal fayl)
    jald.jpg           ← sawirka jaldiga (ikhtiyaari)
    01-magaca-maqaalka.docx   ← maqaal kasta hal fayl; lambarku waa tartiibta
    02-....docx
    ...
    DIYAAR.txt         ← ku dar KALIYA marka cadadku diyaar u yahay in la daabaco
```

## cadad.txt
```
lambar: 21
taariikh: 28 December 2026
magac: Caddadka 21aad Dec 2026      (ikhtiyaari)
hordhac: Hal ama laba weedhood oo cadadka ku saabsan   (ikhtiyaari)
```

## Fayl kasta oo maqaal ah (Word .docx, ama .md / .txt)
Bilowga faylka qor xariiqyadan, kadib xariiq ay ku qoran tahay `---` oo keliya, kadibna qoraalka maqaalka:
```
qayb: Siyaasad
cinwaan: Cinwaanka maqaalka
qoraa: Magaca qoraaga
soo-koobid: Hal ama laba weedhood oo maqaalka soo koobaya
---
(qoraalka maqaalka)

QORAAGA
(warbixin gaaban oo qoraaga ku saabsan, ikhtiyaari)
```
Word-ka: cinwaannada hoose u isticmaal "Heading 2", liisaskana "List Bullet". Qoraal adag (bold) iyo janjeedh (italic) waa la ilaalinayaa.

## Sida uu u shaqeeyo
Website-ka maragmagazine.so (Firebase iyo Lovable labaduba) wuxuu xogta ka akhriyaa hal database. Marka folder-ka la soo geliyo (push), GitHub Action **"Daabac cadadka"** ayaa:
1. akhriya faylasha oo hubiya in wax maqan yihiin (warbixinta: Actions → Daabac cadadka → Summary);
2. haddii **DIYAAR.txt aanu jirin**: maqaallada waxay galaan **/admin** iyagoo *qabyo* ah (website-ka kama muuqdaan), si loo eego;
3. haddii **DIYAAR.txt jiro**: cadadka, PDF-ka, jaldiga iyo maqaallada **si toos ah ayay ugu baxaan website-ka**. Tarjumaadda English iyo Carabi si toos ah ayay u timaadaa (dhowr daqiiqo ilaa saacad);
4. kadib wuxuu folder-ka ku daraa **DAABACAY.txt**, si aan cadadka mar labaad loo daabicin. Wixii sixid ah kadib **/admin** ayaa lagu sameeyaa.

Qorayaasha: magaca qoraaga waxaa lagu raadiyaa liiska qorayaasha; haddii uusan jirin, qoraa cusub ayaa la abuuraa (warbixinta "QORAAGA" ayaa bio u noqota).

Qaybaha jira: Siyaasad, Bulsho, Dhaqaale, Taariikh, Sharci, Dhaqanka & Deegaanka, Teknoolojiyad, Cilmi-baaris, Caalamka.

Hubin gacanta ah: `python3 website/tools/publish_issue_db.py --check cadadyo-cusub/cadadka-21`

Tusaale buuxa: `cadadyo-cusub/_tusaale/` (folder-ka `_tusaale` lama daabaco).
