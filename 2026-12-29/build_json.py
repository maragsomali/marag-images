import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/fashilka-calmaaniyadda-ee-dalalka-muslimiinta-qaybtii-5aad"
UB = "https://maragmagazine.so/yaa-hortaagan-dawladnimo-ka-hana-qaadda-dhul-udug-puntland-qaybta-1-aad"
SO_END_A = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka18aad"
SO_END_B = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka17aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"
AA_SO = {"initials": "MC", "name": "Dr Mohamed Ali (Dr. Maxamed Cali Faarax)", "bio": "Ku-xigeenka Guddoomiyaha Guddiga Qaranka Tacliinta Sare (NCHE); hore u ahaa wasiir ku-xigeenka Waxbarashada iyo Cadaaladda Puntland, guddoomiyihii Ururka Jaamacadaha Puntland, iyo mid ka mid ah aasaasayaasha Jaamacadda Boosaaso."}
AA_EN = {"initials": "MA", "name": "Dr Mohamed Ali (Dr. Mohamed Ali Farah)", "bio": "Deputy Chair of Somalia's National Commission for Higher Education (NCHE); former Puntland deputy minister of Education and of Justice, former chair of the Puntland universities association and a co-founder of Bosaso University."}
AB_SO = {"initials": "MY", "name": "Maxamed Yuusuf Cali", "bio": "Aqoonyahan, sharci-yaqaan iyo siyaasi; wuxuu haystaa LLM (Sharciga Caalamiga iyo Xuquuqul Insaanka), waa xubin aasaase ah Jaamacadda Boosaaso, wuxuuna ahaa Difaacihii ugu horreeyay ee Xuquuqul Insaanka Puntland (2014–2020)."}
AB_EN = {"initials": "MY", "name": "Mohamed Yusuf Ali (Maxamed Yuusuf Cali)", "bio": "Scholar, lawyer and politician with an LLM in International Law and Human Rights, a founding member of Bosaso University and Puntland's first Human Rights Defender (2014–2020)."}

# ======================= A: Somali =======================
fa = {"issue": "Caddadka 18aad · Sept 2026", "short": "Diin iyo Dawlad · Dr Mohamed Ali", "url": UA, "pages": [
 {"kicker": "Siyaasad · Qaybtii 5aad",
  "title": "Maxay calmaaniyaddu ugu fashilantay dalalka Muslimiinta?",
  "blocks": [
   {"stats": [["1924", "sannadkii la riday Khilaafadii ugu dambaysay (Turkiga)"], ["1925", "dugsiyada Qur'aanka iyo zaawiyooyinka oo sharci-darro laga dhigay"], ["Qaybta 5", "taxanaha Diin iyo Dawlad"]]},
   {"card": ["Doodda qoraaga", "Qaybihii hore waxay sharxeen waxa calmaaniyaddu tahay, sababihii keenay iyo kala soocidda diinta iyo siyaasadda. Qaybtan wuxuu ku doodayaa in calmaaniyaddu ku guuldarraysato dal Muslim ah, maadaama ay ka hor imanayso caqiidada, hab-dhaqanka iyo taariikhda dadkiisa."], "n": "1"},
   {"h2": "Afar sababood oo qoraagu tilmaamay"},
   {"cards": [
     ["Ka duwan Galbeedka", "Duruufihii calmaaniyadda ku keenay Galbeedka Masiixiga ah kama jiraan dalalka Muslimiinta; cudurdaar u ah ma jiro."],
     ["Jir shisheeye", "Ummaddu waxay u diiddaa sida jirku u diido wax shisheeye oo lagu tallaalo; difaaceeda gudaha ayaa ka hortaga."],
     ["Loollan joogto ah", "Khilaaf u dhexeeya xukunka calmaaniga iyo ummadda: mar muuqda, mar qarsoon, mar xoogaysta, mar yaraada."],
     ["Awood la xannibay", "Fikrad dibadda ka timid oo aan dareenka ummadda kicin, sidaas darteed ummadda ka hor istaagta inay awoodeeda ka faa'iidaysato."]]},
   {"note": "Qoraagu wuxuu loollankan u ekaysiiyey dab ku qarsoon foolkaan gudihiis: maalin uun waa inuu qarxo."}],
  "caption": "🕌 Maxay calmaaniyaddu ugu fashilantay dalalka Muslimiinta? Dr Mohamed Ali (Dr. Maxamed Cali Faarax) wuxuu qaybta 5aad ee taxanaha \"Diin iyo Dawlad\" ku doodayaa in calmaaniyaddu aysan ku guulaysan karin dal Islaam ah, maadaama ay ka hor imanayso caqiidada, hab-dhaqanka iyo taariikhda dadkiisa.\n\nQoraagu wuxuu sheegayaa in duruufihii calmaaniyadda ku keenay Galbeedka Masiixiga ah aysan ka jirin dalalka Muslimiinta. Ummaddu waxay u diiddaa sida jirku u diido wax shisheeye, waxaana ka dhasha loollan joogto ah oo mar muuqda, mar qarsoon.\n\nWuxuu loollankaas u ekaysiiyey dab ku qarsoon foolkaan gudihiis oo maalin uun qarxaya, isagoo tusaale u soo qaadanaya Turkiga, halkaas oo 1924 la riday Khilaafadii ugu dambaysay." + SO_END_A},
 {"kicker": "Tusaalaha Turkiga",
  "title": "Atatürk: calmaaniyad lagu khasbay, Islaam aan dabar go'in",
  "blocks": [
   {"timeline": [
     ["1924", "Khilaafadii oo la riday", "Atatürk iyo xisbigiisu waxay Turkiga ku khasbeen hab-nololeedka Galbeedka: siyaasad, dhaqaale, waxbarasho iyo dhaqan."],
     ["1925", "Dugsiyada Qur'aanka la mamnuucay", "Dugsiyada Qur'aanka iyo zaawiyooyinka suufiyada waxaa loo aqoonsaday kuwo sharci-darro ah.", True],
     ["1983", "Le Monde Diplomatique", "18/1/1983: laba qarni dib-u-habayn iyo nus qarni xukun calmaani kaddib, waxaa laga hadlayaa soo-noqoshada Islaamka."],
     ["Maanta", "Baraarug Islaami", "Masaajid buuxa, kumannaan dugsi Qur'aan, machadyo imaamyo iyo kutub Islaami ah oo faafay.", True]]},
   {"vs": {"left": {"label": "Qalabka calmaaniyadda", "color": "red", "points": ["Dastuur aan diin ku dhisnayn", "Sharciyo xitaa qoyska taabtay", "Waxbarasho, warbaahin, ciidan, boolis", "Taageerada Galbeedka"]},
           "right": {"label": "Natiijada dhabta ah", "color": "green", "points": ["Islaamku wuxuu noqday xudunta doorashooyinka", "Ururradii diinta oo helay taageerayaal cusub", "Turkida Jarmalka iyo Yurub oo diintooda ilaashaday"]}}},
   {"quote": "Kala soocidda Islaamka iyo siyaasadda ee dal Muslim ah waxay ahayd tijaabo taariikhi ah oo gaar ah, laakiin Islaamka kama tirtirin bulshada Turkiga.", "who": "Fikradda qoraaga (soo koobid)"},
   {"note": "Islaamku wuxuu u guuray miyiga iyo beeralayda, kaddibna xudunta siyaasadda."}],
  "caption": "🇹🇷 Turkiga waa tusaalaha ugu caansan. 1924 Khilaafadii ugu dambaysay waa la riday; Atatürk iyo xisbigiisuna waxay dalka ku khasbeen hab-nololeedka Galbeedka, dastuur aan diin ku dhisnayn iyo sharciyo xitaa qoyska taabtay. 1925 dugsiyada Qur'aanka iyo zaawiyooyinka suufiyada waa la mamnuucay.\n\nLaakiin qoraagu wuxuu leeyahay natiijadu waxay noqotay mid ka duwan: Islaamku wuxuu u guuray miyiga iyo beeralayda, kaddibna wuxuu noqday xudunta doorashooyinka. Wargeyska Le Monde Diplomatique (18/1/1983) wuxuu qoray in laba qarni dib-u-habayn iyo nus qarni xukun calmaani kaddib laga hadlayo soo-noqoshada Islaamka.\n\nMaanta waxaa markhaati ka ah masaajidda buuxa, kumannaanka dugsi Qur'aan, machadyada imaamyada iyo Turkida ku nool Jarmalka iyo Yurub." + SO_END_A},
 {"kicker": "Siyaasadda Turkiga · Gunaanad",
  "title": "Doorashooyinka ayaa muujiyey awoodda Islaamka",
  "blocks": [
   {"table": {"head": ["Marxaladda", "Waxa dhacay", "Muxuu muujiyey?"], "colors": ["navy", "red", "green"], "rows": [
     ["Kemal Atatürk", "Calmaaniyad saldhig u ah dawladda; dawladdu waxay la wareegtay maamulka diinta", "Islaamka oo lagu koobay damiirka qofka"],
     ["Necmettin Erbakan", "Xisbiga Badbaadada Qaranka; xabsi, eedeyn ah inuu jebiyey Qodobka 163aad", "Codadka xisbiga: sawir guud oo taageerada Islaamka"],
     ["Erdoğan", "Isbeddello waaweyn oo shuruucda ah; dadka oo xor u ah ku dhaqanka diintooda", "Awoodda Islaamka ee Turkiga oo cad"]]}},
   {"chips": ["Naqshbandiya", "Qaadiriya", "Dugsiyo Islaami ah oo qarsoodi ahaa", "Welwel laga qabo hab-nololeedka Galbeedka"]},
   {"note": "Qodobka 163aad wuxuu mamnuucayey in diinta lala xiriiriyo nolosha dhaqaale ama siyaasadeed."},
   {"questions": ["Haddii calmaaniyaddu Turkiga ku guuldarraysatay, maxay dalalka kale uga duwanaan lahayd?"]},
   {"note": "Tixraac: Yusuf al-Qaradawi (1997) · Muhammad Imara (1996) · Dr. Saadiq Eenow"},
   {"author": AA_SO}],
  "caption": "🗳️ Way adag tahay in la tiriyo dadka raacsan ururrada diinta ee Turkiga, laakiin qoraagu wuxuu leeyahay codadkii Xisbiga Badbaadada Qaranka ee Necmettin Erbakan ayaa sawir guud bixiyey. Erbakan waxaa loo taxaabay xabsiga, waxaana lagu eedeeyey inuu jebiyey Qodobka 163aad, kaas oo mamnuucayey in diinta lala xiriiriyo siyaasadda.\n\nMaanta, isbeddelladii shuruucda ee xilligii Madaxweyne Erdoğan kaddib, dadka Turkigu waxay xor u yihiin ku dhaqanka diintooda. Dr Mohamed Ali wuxuu ku soo gunaanadayaa in dadaal kasta oo Muslimiinta looga fogeeyo diintooda iyo dhaqankooda aanu guulaysan doonin.\n\nTixraacyada qoraaga waxaa ka mid ah Yusuf al-Qaradawi (1997), Muhammad Imara (1996) iyo Dr. Saadiq Eenow." + SO_END_A}]}

# ======================= A: English =======================
xa = {"issue": "Issue 18 · Sept 2026", "short": "Religion and State · Dr Mohamed Ali", "url": UA, "pages": [
 {"kicker": "Politics · Part 5",
  "title": "Why has secularism failed in Muslim countries?",
  "blocks": [
   {"stats": [["1924", "the year the last caliphate was abolished (Turkey)"], ["1925", "Quran schools and Sufi lodges declared illegal"], ["Part 5", "of the Religion and State series"]]},
   {"card": ["The author's argument", "Earlier parts explained what secularism is, what produced it and the separation of religion and politics. Here he argues secularism cannot succeed in a Muslim country because it clashes with its people's faith, practice and history."], "n": "1"},
   {"h2": "Reasons the author gives"},
   {"cards": [
     ["Not the West", "The conditions that produced secularism in the Christian West do not exist in Muslim lands, so nothing justifies importing it."],
     ["A foreign body", "The community rejects it the way a body rejects a foreign graft; its inner defences resist."],
     ["Constant struggle", "A lasting conflict between secular rule and a Muslim public: sometimes open, sometimes hidden, rising and falling."],
     ["Blocked potential", "An imported idea that does not stir the nation's feeling, so it stops the nation using its full strength."]]},
   {"note": "He compares the struggle to fire hidden inside a volcano: one day it must erupt."},
   {"chips": ["Part 1-4: what secularism is", "Its causes", "Separating religion and politics"]}],
  "caption": "Why has secularism failed in Muslim countries? Dr Mohamed Ali argues it clashes with people's faith and history, lacks the causes it had in the Christian West, and is resisted like a foreign body." + EN_END},
 {"kicker": "The case of Turkey",
  "title": "Atatürk imposed secularism, but Islam did not disappear",
  "blocks": [
   {"timeline": [
     ["1924", "Caliphate abolished", "Atatürk and his party forced Western ways on politics, the economy, education and culture."],
     ["1925", "Quran schools banned", "Quran schools and Sufi lodges (zawiyas) were declared illegal.", True],
     ["1983", "Le Monde Diplomatique", "18 Jan 1983: after two centuries of reform and half a century of secular rule, people speak of Islam's return."],
     ["Today", "Islamic revival", "Full mosques, thousands of Quran schools, institutes for imams and widely read Islamic books.", True]]},
   {"vs": {"left": {"label": "Secularism's tools", "color": "red", "points": ["A constitution not based on religion", "Laws reaching even family life", "Schools, media, army and police", "Western backing"]},
           "right": {"label": "What actually happened", "color": "green", "points": ["Islam became central to elections", "Religious groups won new followers", "Turks in Germany and Europe kept their faith"]}}},
   {"quote": "Separating Islam from politics in a Muslim country was a unique historical experiment, but it did not erase Islam from Turkish society.", "who": "The author's view (paraphrased)"},
   {"note": "Pushed from power, Islam retreated to rural farming communities and faced pressure, before returning to the centre of politics."}],
  "caption": "Turkey: the caliphate fell in 1924 and Quran schools were banned in 1925. Yet, Dr Mohamed Ali notes, Islam moved to the countryside and then to the centre of elections; mosques and Quran schools are full today." + EN_END},
 {"kicker": "Turkish politics · Conclusion",
  "title": "Elections revealed the strength of Islam",
  "blocks": [
   {"table": {"head": ["Era", "What happened", "What it showed"], "colors": ["navy", "red", "green"], "rows": [
     ["Kemal Atatürk", "Secularism as the state's foundation; the state took over religious affairs", "Islam confined to private conscience"],
     ["Necmettin Erbakan", "National Salvation Party; jailed, accused of breaking Article 163", "Its vote share hinted at Islam's support"],
     ["Erdoğan", "Major legal changes; people free to practise their faith", "Islam's strength in Turkey is plain"]]}},
   {"chips": ["Naqshbandi order", "Qadiri order", "Once-secret Islamic schools", "Worry about Western lifestyles"]},
   {"note": "Article 163 banned linking religion with economic or political life."},
   {"chips": ["Le Monde Diplomatique (1983)", "Quoted by Al-Raa'id, Aachen (Germany)"]},
   {"questions": ["If secularism failed in Turkey, why would it fare differently elsewhere?"]},
   {"note": "Sources: Yusuf al-Qaradawi (1997) · Muhammad Imara (1996) · Dr. Saadiq Eenow"},
   {"author": AA_EN}],
  "caption": "Erbakan was jailed for allegedly breaking Article 163, yet his party's votes showed Islam's pull. Under Erdoğan Turks practise freely. Dr Mohamed Ali concludes efforts to pull Muslims from their faith will fail." + EN_END}]}

# ======================= B: Somali =======================
fb = {"issue": "Caddadka 17aad · Aug 2026", "short": "Puntland · Maxamed Yuusuf Cali", "url": UB, "pages": [
 {"kicker": "Siyaasad · Qaybta 1aad",
  "title": "Yaa hortaagan dawladnimo ka hana-qaadda Puntland?",
  "blocks": [
   {"stats": [["15 May 1998", "Axdiga lagu aasaasay Puntland"], ["1991", "burburkii dawladdii dhexe"], ["28 sano", "dawladnimo iyo hay'ado"]]},
   {"card": ["Dawladnimo: bilow leh, dhammaad ma leh", "Qoraagu wuxuu dawladnimada u arkaa hannaan joogto ah oo dhisid, horumarin iyo isbeddel ah: sarraynta sharciga iyo ku dhaqanka xeerarka ay dadku ku heshiiyeen. Hay'aduhu waa halbeegga lagu cabbiro korriimada iyo waxqabadka."], "n": "1"},
   {"h2": "Himilooyinkii aasaasayaasha (1998)"},
   {"cards": [
     ["Amni iyo kala dambayn", "Sugidda amniga, xasilloonida bulshada iyo ku dhaqanka sharciga."],
     ["Dakhli", "Ururinta dakhliga iyo canshuuraha si dawladdu u shaqayso."],
     ["Kaabayaal", "Jidad, garoomo diyaaradeed iyo dekedo."],
     ["Adeegyo", "Caafimaad, waxbarasho, biyo iyo tamar."]]},
   {"quote": "Axdigu wuxuu ku bilowday go'aan ah in waa cusub la ambaqaado, laga gudbo dhaxalkii kelitalisnimada iyo dagaallada sokeeye, lagana shaqeeyo dawlad Soomaaliyeed oo federaal ah oo ku dhisan nabad iyo caddaalad.", "who": "Ararta Axdiga Puntland (soo koobid)"}],
  "caption": "🏛️ Yaa hortaagan dawladnimo ka hana-qaadda Puntland? Qaybta 1aad ee taxanahan, Maxamed Yuusuf Cali wuxuu dib u eegayaa aasaaskii Puntland iyo waxa hirgalay iyo waxa lagu hungoobay.\n\nAxdigii 15 May 1998 wuxuu himilo u lahaa in Waqooyi-bari Soomaaliya laga dhiso maamul qabta hawlihii dawladdii dhexe ee burburtay 1991: amni, kala dambayn, ururinta canshuuraha, jidad, garoomo iyo dekedo, iyo adeegyo caafimaad, waxbarasho, biyo iyo tamar. Ararta Axdigu waxay ku baaqday waa cusub iyo dawlad federaal ah oo ku dhisan nabad iyo caddaalad.\n\nQoraagu wuxuu leeyahay dawladnimadu bilow bay leedahay, dhammaad ma leh: waa sarraynta sharciga iyo hay'ado si joogto ah u kora." + SO_END_B},
 {"kicker": "Taxanaha dawladnimada · Tirooyin",
  "title": "28 sano oo hay'ado ah: maxaa koray?",
  "blocks": [
   {"vs": {"left": {"label": "3da hay'adood ee xilka loo idmaday", "color": "blue", "points": ["Xukuumadda", "Baarlamaanka", "Garsoorka"]},
           "right": {"label": "3da awood-bulsho ee is xilqaamay", "color": "navy", "points": ["Isimada", "Culimada", "Ganacsatada"]}}},
   {"table": {"head": ["Tirada", "1998", "Maanta"], "colors": ["navy", "blue", "green"], "rows": [
     ["Golaha xukuumadda", "15 xubnood · 9 wasaaradood", "66 xubnood · 21 wasaaradood (2026)"],
     ["Shaqaalaha dawladda", "700 oo boolis ah", "7,500 rayid + 3,800 boolis (2018)"],
     ["Miisaaniyadda", "8.4 bilyan Sh. So. (1$ = 8,500)", "132 milyan $ sannadkii (2026)"],
     ["Doorashada degmooyinka", "Ma jirin", "36 degmo: 3 (2021), 30 (2023), 3 (2024)"]]}},
   {"chips": ["1 Axdi + 2 Dastuur (1998 · 2005 · 2012)", "6 xukuumadood oo dhammaaday", "5 baarlamaan oo dhammaaday", "6 gole garsoor oo dhammaaday", "5 qorshe horumarineed", "4 shirweyne: Qardho 1994 · Garoowe 1998 · Gaalkacyo 2015 · Garoowe 2020"]},
   {"note": "Hay'aduhu hal mar ma wada samaysmin; mid kastaa waxay timid markii baahi cusubi soo korortay."},
   {"chips": ["Aasaaska: 5 gobol + degmada Buuhoodle", "Qaar waxaa la wareegay maamulka Waqooyi Bari"]}],
  "caption": "📊 Puntland waxay ku taagan tahay laba saddexle: saddexda hay'adood ee xilka loo idmaday (xukuumadda, baarlamaanka, garsoorka) iyo saddexda awood-bulsho ee is xilqaamay (isimada, culimada, ganacsatada). Qoraagu wuxuu weydiinayaa: labadaas saddexle ma isku si bay u koreen?\n\nTirooyinka: golaha xukuumadda wuxuu ka koray 15 xubnood (1998) ilaa 66 xubnood (2026); shaqaalaha dawladdu 700 boolis ah ayay ahaayeen 1998, 2018-kii 7,500 rayid iyo 3,800 boolis; miisaaniyadduna 2026 waa 132 milyan oo doolar sannadkii. Hal axdi iyo laba dastuur, lix xukuumadood iyo shan baarlamaan ayaa dhammaaday.\n\nMarkii ugu horraysay 24 sano kaddib aasaaskii, 36 degmo ayaa doorasho toos ah ku doortay golayaashooda (2021–2024)." + SO_END_B},
 {"kicker": "Caqabadaha · Gunaanad",
  "title": "Waxa lagu hungoobay iyo dhibaatooyinka bulshada",
  "blocks": [
   {"cards": [
     ["Amniga", "Ciidan beelaysan oo madaxweyne kastaa beeshiisa ka dhiso; hub shacab; isku-dhacyo xuduudeed."],
     ["Dhaqaalaha", "Canshuur iyo deeq ku tiirsan; musuqmaasuq baahsan; bangi la'aan; dekedda Boosaaso oo dib u dhacday."],
     ["Adeegyada", "Caafimaad aad u hooseeya (safar caafimaad dibadda); 95% waxbarashada shacabka ayaa haya."],
     ["Siyaasadda", "Axdiga oo dastuur noqday 14 sano kaddib; maxkamad dastuuri ah oo aan hufnayn; saamayn yar oo federaalka ah."]]},
   {"h2": "Dhibaatooyinka bulshada"},
   {"chips": ["Shaqo la'aanta dhallinyarada", "Tahriibta", "Burcad-badeedda oo soo laba-kacleysay", "Argagixiso iyo ciidan beeleed", "Qaadka", "Qabyaalad iyo takoor"]},
   {"note": "Xeebaha iyo deegaannada laamiga ka fog weli ma helin jidad, amni, tamar, waxbarasho iyo caafimaad."},
   {"questions": ["Labada saddexle ee Puntland ma isku si bay u koreen, mise way kala dheereeyeen?"]},
   {"author": AB_SO}],
  "caption": "⚠️ Maxaa lagu hungoobay? Qoraagu wuxuu tilmaamayaa ciidan beelaysan oo madaxweyne kastaa beeshiisa ka dhiso, hub aan shacabka laga ururin, musuqmaasuq ku baahsan canshuuraha iyo deeqaha, Puntland oo aan bangi lahayn, iyo dekedda Boosaaso oo luntay kaalinteedii.\n\nAdeegga caafimaadku aad buu u hooseeyaa, safarka ugu badan ee dibaddana waa mid caafimaad; 95% waxbarashada waxaa haya shacabka. Axdiga in dastuur loo beddelo waxay qaadatay 14 sano, maxkamadda dastuuriguna si hufan looma dhisin.\n\nDhibaatooyinka bulshada: shaqo la'aanta dhallinyarada, tahriibta, burcad-badeedda, argagixisada, qaadka iyo qabyaaladda. Qaybta 2aad ayaa soo socota." + SO_END_B}]}

# ======================= B: English =======================
xb = {"issue": "Issue 17 · Aug 2026", "short": "Puntland · Mohamed Yusuf Ali", "url": UB, "pages": [
 {"kicker": "Politics · Part 1",
  "title": "What is holding back lasting statehood in Puntland?",
  "blocks": [
   {"stats": [["15 May 1998", "Puntland's founding charter"], ["1991", "collapse of the central state"], ["28 years", "of statehood and institutions"]]},
   {"card": ["Statehood: a start, but no finish", "The author sees statehood as a continuous process of building, improving and changing: the rule of law and living by rules people agreed on. Institutions are the yardstick of its growth and performance."], "n": "1"},
   {"h2": "The founders' goals (1998)"},
   {"cards": [
     ["Security and order", "Securing peace, social stability and the rule of law."],
     ["Revenue", "Collecting revenue and taxes so the state can function."],
     ["Infrastructure", "Roads, airports and seaports."],
     ["Services", "Health, education, water and energy."]]},
   {"quote": "The charter opens with a resolve to begin anew, to leave behind the legacy of dictatorship and civil war, and to work for a federal Somali state built on peace and justice.", "who": "Preamble of the Puntland Charter (paraphrased)"}],
  "caption": "What is holding back lasting statehood in Puntland? Mohamed Yusuf Ali revisits the 15 May 1998 charter: security, revenue, roads, ports and services, and a federal Somalia built on peace and justice." + EN_END},
 {"kicker": "Statehood timeline · Numbers",
  "title": "28 years of institutions: what has grown?",
  "blocks": [
   {"vs": {"left": {"label": "3 mandated institutions", "color": "blue", "points": ["Government", "Parliament", "Judiciary"]},
           "right": {"label": "3 self-appointed social powers", "color": "navy", "points": ["Traditional elders", "Religious scholars", "Business community"]}}},
   {"table": {"head": ["Measure", "1998", "Now"], "colors": ["navy", "blue", "green"], "rows": [
     ["Cabinet", "15 members · 9 ministries", "66 members · 21 ministries (2026)"],
     ["Public staff", "700 police", "7,500 civil servants + 3,800 police (2018)"],
     ["Budget", "8.4bn Somali shillings ($1 = 8,500)", "$132m a year (2026)"],
     ["District elections", "None", "36 districts: 3 (2021), 30 (2023), 3 (2024)"]]}},
   {"chips": ["1 charter + 2 constitutions (1998 · 2005 · 2012)", "6 governments completed", "5 parliaments completed", "6 judicial councils completed", "5 development plans", "4 conferences: Qardho 1994 · Garowe 1998 · Galkayo 2015 · Garowe 2020"]},
   {"note": "Institutions were not built at once; each came when a new need arose."},
   {"chips": ["Founded with 5 regions + Buuhoodle", "Some areas passed to the North-Eastern State"]}],
  "caption": "Puntland's cabinet grew from 15 members (1998) to 66 (2026); its budget is now $132m a year. Six governments and five parliaments have come and gone, and 36 districts held direct council elections (2021–2024)." + EN_END},
 {"kicker": "Challenges · Conclusion",
  "title": "Where Puntland fell short, and society's problems",
  "blocks": [
   {"cards": [
     ["Security", "Clan-based forces each president builds from his own clan; armed civilians; border clashes."],
     ["Economy", "Reliance on taxes and aid; widespread corruption; no bank; Bosaso port has lost ground."],
     ["Services", "Very weak health care (people travel abroad for treatment); 95% of education run by the public."],
     ["Politics", "14 years to turn the charter into a constitution; no independent constitutional court; little federal influence."]]},
   {"h2": "Social problems"},
   {"chips": ["Youth unemployment", "Irregular migration (tahriib)", "Resurgent piracy", "Terrorism and clan militias", "Khat", "Clannism and discrimination"]},
   {"note": "Coastal communities and areas off the main road still lack roads, security, power, schools and clinics."},
   {"questions": ["Have Puntland's two triads grown together, or drifted apart?"]},
   {"author": AB_EN}],
  "caption": "Clan-based forces, corruption, no bank, a fading Bosaso port, weak health care and 95% of schooling left to the public: Mohamed Yusuf Ali lists where Puntland fell short, plus jobless youth, migration, piracy and khat." + EN_END}]}

for path, cfg in [("fb-big/a", fa), ("x-big/a", xa), ("fb-big/b", fb), ("x-big/b", xb)]:
    os.makedirs(f"{D}/{path}", exist_ok=True)
    json.dump(cfg, open(f"{D}/{path}/big.json", "w"), ensure_ascii=False, indent=1)
for c in (xa, xb):
    for p in c["pages"]: print(len(p["caption"]))
