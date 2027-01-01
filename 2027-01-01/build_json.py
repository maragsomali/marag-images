import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/tilmaamaha-bulsho-xor-ah"
UB = "https://maragmagazine.so/maxkamadda-dastuuriga-ah-muhiimadeeda-iyo-maqnaanshaheeda"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka17aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"
ISO = "Cadadka 17-aad · Aug 2026"
IEN = "Issue 17 · Aug 2026"

AA_SO = {"initials": "CC", "name": "Cabdiraxmaan Cabdirisaaq Cabdiraxmaan (Korshe)", "bio": "Aqoonyahan ka soo shaqeeyay gargaarka iyo waxbarashada; guddoomiyaha PUNSAA."}
AA_EN = {"initials": "AC", "name": "Abdirahman Abdirizak Abdirahman (Korshe)", "bio": "Long-time humanitarian and education professional; now chair of the Puntland Non-State Actors Association (PUNSAA), Puntland's civil-society umbrella."}
AB_SO = {"initials": "SM", "name": "Siciid Daauud Maxamed", "bio": "Aqoonyahan qora falanqaynno sharciga iyo garsoorka."}
AB_EN = {"initials": "SM", "name": "Said Daud Mohamed (Siciid Daauud Maxamed)", "bio": "Analyst who writes on law and Somalia's judicial system."}

# ======================= ARTICLE A : SOMALI =======================
fa = {"issue": ISO, "short": "Siyaasad · Cabdiraxmaan Korshe", "url": UA, "pages": [
 {"kicker": "Siyaasad · Isbarbardhig",
  "title": "Bulsho xor ah: Al-Ghazaali iyo Nigel Ashford",
  "blocks": [
   {"stats": [["1917–96", "Shiikh Maxamed Al-Ghazaali: caalim Masri ah oo Al-Azhar wax ku bartay"], ["1948", "10 Dec: QM waxay Paris ku dhawaaqday Baaqa Xuquuqda Aadanaha"], ["31", "qodob oo xuquuqeed: Cutubka 2aad ee Dastuurka Federaalka"]]},
   {"h2": "Labada mufakir iyo labada buug"},
   {"vs": {"left": {"label": "Maxamed Al-Ghazaali", "color": "green", "points": ["Hormuud dib-u-cusboonaysiinta fikirka Islaamka qarnigii 20aad", "Buugga: Xuquuqda Aadanaha iyo Mabaadi'da Islaamka iyo Baaqa QM", "Caddaalad bulsho, akhlaaq, diidmo kelitalisnimo"]},
           "right": {"label": "Nigel Ashford", "color": "blue", "points": ["Aqoonyahan Ingiriis ah; Professor of Politics, Staffordshire University", "Buugga: Principles for a Free Society", "Mashruuca Jarl Hjalmarson Foundation"]}}},
   {"card": ["Waa maxay bulsho xor ahi?", "Ma aha oo keliya wadarta xuquuqaha xubnaha iyo qoysaska; waa nidaam is-dhammaystiraya oo leh mabaadi' saldhig ah oo si dheellitiran u wada shaqeeya. Haddii mid maqnaado, kuwa kale way saameysmaan (Ashford)."], "n": "1"},
   {"chips": ["Xorriyadda qofka", "Wax-lahaanshaha", "Ganacsiga xorta ah", "Sarreynta sharciga", "Bulshada rayidka"]},
   {"note": "Qoraagu wuxuu Ashford ku tilmaamay inuu leeyahay aragtiyo gurracan iyo kuwo badan oo fidrada aadanaha waafaqsan."}],
  "caption": "⚖️ Maxay tahay bulsho xor ahi? Cabdiraxmaan Cabdirisaaq (Korshe) wuxuu isbarbardhigayaa laba buug: \"Xuquuqda Aadanaha iyo Mabaadi'da Islaamka iyo Baaqa QM\" oo uu qoray Shiikh Maxamed Al-Ghazaali (1917–1996), caalim Masri ah oo Al-Azhar wax ku bartay, iyo \"Principles for a Free Society\" oo uu qoray aqoonyahanka Ingiriiska ah ee Nigel Ashford.\n\nAshford wuxuu bulshada xorta ah u arkaa nidaam is-dhammaystiraya: xorriyadda qofka, wax-lahaanshaha, ganacsiga xorta ah, sarreynta sharciga iyo bulshada rayidka waa unugyo isku xiran; haddii mid maqnaado, kuwa kale way saameysmaan.\n\nQoraagu wuxuu leeyahay Ashford wuxuu leeyahay aragtiyo gurracan, balse sidoo kale aragtiyo badan oo waafaqsan fidrada aadanaha iyo mabaadi'da diinteenna." + SO_END},
 {"kicker": "Heshiis iyo khilaaf",
  "title": "Halkee ku kulmaan, halkeese ku kala tagaan?",
  "blocks": [
   {"h2": "Waxay isku waafaqeen"},
   {"chips": ["Qofka lama dulmin karo", "Sinnaanta sharciga hortiisa", "Nolosha iyo maalka oo la ilaaliyo", "Awoodda dowladda oo la xaddido", "Garsoor madax-bannaan", "Xorriyadda fikirka iyo ra'yiga", "Diidmada midab-takoorka"]},
   {"h2": "Waxay isku khilaafeen"},
   {"table": {"head": ["Arrinta", "Al-Ghazaali", "Ashford"], "colors": ["navy", "green", "blue"], "rows": [
     ["Isha xuquuqda", "Alle ayaa karaameeyey insaanka (Al-Israa: 70); asaas diimeed oo aan isbeddelin", "Akhlaaq caalami ah iyo xuquuq dabiici ah oo qofka laftiisa iska leh"],
     ["Hantida", "Waa sharci, balse leh masuuliyad bulsho; keli-koob iyo dulmi fuqarada lama oggola", "Suuq xor ah; hodanka iyo faqiirku wax ku jaban ma aha (hantigoosad)"],
     ["Caddaaladda bulshada", "Bulshada iyo dowladdu waa inay caawiyaan kuwa nugul", "Waa habab iyo qawaaniin keliya, ma aha natiijo la gaaro"]]}},
   {"quote": "Ma jiro xaq aan masuuliyad lahayn: qofku xaq ayuu leeyahay, haddana wuxuu masuul ka yahay xaqa kuwa kale.", "who": "Fikradda Al-Ghazaali ee maqaalka"}],
  "caption": "🤝 Labada buug waxay isku waafaqeen in aan qofka la dulmin karin, in sharciga hortiisa loo siman yahay, in nolosha iyo maalka la ilaaliyo, garsoorku madax-bannaanaado, awoodda dowladdana la xaddido si aysan shacabka ugu xadgudbin.\n\nKhilaafku wuxuu ku jiraa isha xuquuqda. Al-Ghazaali wuxuu ku salaynayaa in Alle karaameeyey insaanka (Al-Israa: 70), taas oo aan isbeddelin. Ashford wuxuu u arkaa xuquuq dabiici ah oo qofka laftiisa iska leh, kuna beddelmi karta sida shuruucdu isu beddelaan.\n\nHantida: Al-Ghazaali wuxuu leeyahay waa sharci laakiin waxay leedahay masuuliyad bulsho, halka Ashford uu diidayo sinnaanta bulshada oo uu caddaaladda u arko habab iyo qawaaniin oo keliya." + SO_END},
 {"kicker": "Soomaaliya maanta",
  "title": "Tilmaamaha bulshada xorta ah ee aan rabno",
  "blocks": [
   {"card": ["Islaamku wuu ka horreeyey", "Qur'aanka iyo Sunnaddu waxay xuquuqda insaanka sharciyeeyeen 1400 sano ka hor Baaqa QM ee 1948. Galbeedku isku si uguma dhaqmo mabaadi'diisa; Gaza waa tusaale."], "n": "!"},
   {"cards": [["Karaamada insaanka", "Dhowrista karaamada iyo ixtiraamka xuquuqda qofka."], ["Sharciga ayaa sarreeya", "Loo siman yahay, kana sarreeya madax iyo shacab."], ["Garsoor madax-bannaan", "Xukun caddaalad ku dhisan; dulmanuhu wuu dacwoon karaa."], ["Amni iyo karaamo", "Diidmada jirdilka iyo xadgudubka; asturnaanta iyo hantida."], ["Caddaalad bulsho", "Waxbarasho, caafimaad iyo shaqo; ilaalinta dadka nugul."], ["Xorriyad + masuuliyad", "Ra'yi iyo siyaasad xor ah, iyadoo aan la waxyeellayn xaqa kale."]]},
   {"questions": ["Muwaadinka Soomaaliyeed ma ku naaloonayaa 31-ka qodob ee dastuurka, mise dulmi ayaa weli jira?", "Qabyaaladda iyo kala-qoqobku ma u oggolaanayaan bulshada inay xuquuqdeeda dhowrto?"]},
   {"author": AA_SO}],
  "caption": "🇸🇴 Dastuurka Federaalka Soomaaliya, Cutubkiisa 2aad, wuxuu qeexayaa ilaa 31 qodob oo xuquuqeed: karaamada, sinnaanta, nolosha, xorriyadda hadalka, mamnuucidda jirdilka, waxbarashada, caafimaadka iyo garsoor caddaalad ah. Laakiin su'aashu waa: muwaadinku ma ku naaloonayaa?\n\nQoraagu wuxuu soo jeedinayaa tilmaamo ay ka mid yihiin: karaamada insaanka, sinnaanta sharciga, garsoor madax-bannaan, xaqa dacwada, ilaalinta dadka nugul, iyo in xorriyadda lagu xiro masuuliyad.\n\nWuxuu ku gunaanadayaa in tilmaamahan aan lagu gaari karin bulsho ku dhisan qabiil iyo kala-qoqob, oo fursad siisay dabaqadda siyaasadeed inay xuquuqda shacabka tuntaan; waxaa loo baahan yahay bulsho isku duuban oo leh cod mideysan." + SO_END}]}

# ======================= ARTICLE A : ENGLISH =======================
ea = {"issue": IEN, "short": "Politics · Abdirahman Korshe", "url": UA, "pages": [
 {"kicker": "Politics · Comparison",
  "title": "A free society: Al-Ghazali vs Nigel Ashford",
  "blocks": [
   {"stats": [["1917–96", "Sheikh Muhammad al-Ghazali: Egyptian scholar trained at Al-Azhar"], ["1948", "10 Dec: the UN proclaims the Universal Declaration of Human Rights in Paris"], ["31", "rights articles in Chapter 2 of Somalia's Federal Constitution"]]},
   {"h2": "Two thinkers, two books"},
   {"vs": {"left": {"label": "Muhammad al-Ghazali", "color": "green", "points": ["Leader of 20th-century Islamic renewal thought", "Book: Human Rights between Islam and the UN Declaration", "Social justice, ethics, opposing tyranny"]},
           "right": {"label": "Nigel Ashford", "color": "blue", "points": ["British scholar; former Professor of Politics, Staffordshire University", "Book: Principles for a Free Society", "Project of the Jarl Hjalmarson Foundation"]}}},
   {"card": ["What is a free society?", "Not just the sum of its members' and families' rights, but a self-reinforcing system of core principles working in balance. Remove one and the others suffer (Ashford)."], "n": "1"},
   {"chips": ["Individual liberty", "Property", "Free enterprise", "Rule of law", "Civil society"]},
   {"note": "The author says Ashford holds some views that overstep freedom, but many that fit human nature and Islamic principles."}],
  "caption": "What makes a society free? Abdirahman Korshe compares Sheikh Muhammad al-Ghazali's Islamic view of rights with Nigel Ashford's Principles for a Free Society: liberty, property, free enterprise, rule of law.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "Agreement and disagreement",
  "title": "Where they meet, and where they part",
  "blocks": [
   {"h2": "They agree on"},
   {"chips": ["No one may be oppressed", "Equality before the law", "Protect life and property", "Limit state power", "Independent judiciary", "Freedom of thought and opinion", "Reject discrimination"]},
   {"h2": "They disagree on"},
   {"table": {"head": ["Issue", "Al-Ghazali", "Ashford"], "colors": ["navy", "green", "blue"], "rows": [
     ["Source of rights", "God honoured humankind (Al-Isra 17:70); a religious basis that does not change", "Universal ethics and natural rights that belong to the individual"],
     ["Property", "Lawful, but carries social duty; monopoly and exploiting the poor are wrong", "Free market; rich and poor outcomes are no injustice (capitalism)"],
     ["Social justice", "Society and state must support the vulnerable", "Only fair rules and procedures, not a result to reach"]]}},
   {"quote": "There is no right without responsibility: you hold rights, and you answer for the rights of others.", "who": "Al-Ghazali's idea, as the article puts it"}],
  "caption": "Both books agree no one may be oppressed, all are equal before the law and state power must be limited. They split on where rights come from (God vs natural rights), on property and on social justice.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "Somalia today",
  "title": "The free society Somalia needs",
  "blocks": [
   {"card": ["Islam came first", "The Qur'an and Sunnah set out human rights 1,400 years before the 1948 UN Declaration. The West does not apply its principles evenly; Gaza is an example."], "n": "!"},
   {"cards": [["Human dignity", "Protect every person's dignity and respect their rights."], ["Law above all", "Equal for all, above leaders and citizens alike."], ["Independent courts", "Just rulings; anyone wronged can sue and hold others to account."], ["Security", "No torture or abuse; privacy and property protected."], ["Social justice", "Education, health and work; protect the vulnerable and minorities."], ["Freedom + duty", "Free speech and politics, without harming others' rights."]]},
   {"questions": ["Do Somali citizens actually enjoy the 31 constitutional rights, or does injustice persist?", "Can a society split by clan and division ever protect its people's rights?"]},
   {"author": AA_EN}],
  "caption": "Somalia's constitution lists 31 rights articles. But do citizens enjoy them? Korshe argues clan division lets the political class trample rights; only a united society with one voice can make them real.\n\nFull article in the first reply 👇\n\n#MaragMagazine"}]}

# ======================= ARTICLE B : SOMALI =======================
fb = {"issue": ISO, "short": "Sharci · Siciid Daauud Maxamed", "url": UB, "pages": [
 {"kicker": "Sharci · Garsoor",
  "title": "Maxkamadda Dastuuriga ah: maxay u maqan tahay?",
  "blocks": [
   {"stats": [["3", "heer oo garsoor ah (Qodobka 108aad ee Dastuurka)"], ["5", "garsoore oo ay ka koobnaato (Qodobka 109B)"], ["2012", "dastuurka la ansixiyay; maxkamaddu weli si buuxda uma shaqayso"]]},
   {"h2": "Saddexda heer ee garsoorka qaranka"},
   {"cards": [["Maxkamadda Dastuurka", "Heerka ugu sarreeya; waxay hubisaa in sharciyadu dastuurka waafaqsan yihiin."], ["Heerka Federaalka", "Maxkamadaha Dowladda Federaalka."], ["Dowladaha Xubnaha", "Maxkamadaha heerka Dowladaha Xubinta ka ah Federaalka."], ["Garsoorayaasha", "Garsooraha Sare, Ku-xigeenkiisa iyo saddex kale."]]},
   {"h2": "Sida garsoorayaasha loo magacaabo"},
   {"timeline": [["1", "Guddiga Adeegga Garsoorka (GAG)", "Wuxuu soo jeediyaa magacyada garsoorayaasha."], ["2", "Aqalka Hoose ee Baarlamaanka", "Wuxuu ansixiyaa magacyada."], ["3", "Madaxweynaha Jamhuuriyadda", "Ugu dambayn wuxuu magacaabaa garsoorayaasha.", True]]}],
  "caption": "⚖️ Tan iyo 2012, Dastuurka Ku-meel-gaarka ah wuxuu dhigayaa Maxkamad Dastuuri ah, haddana ilaa maanta Soomaaliya ma yeelan mid si buuxda u shaqaynaysa. Siciid Daauud Maxamed ayaa sharxaya muhiimadeeda iyo maqnaanshaheeda.\n\nQodobka 108aad wuxuu garsoorka u kala saaraa saddex heer: Maxkamadda Dastuurka (heerka ugu sarreeya), maxkamadaha Dowladda Federaalka iyo kuwa Dowladaha Xubnaha. Qodobka 109B wuxuu sheegayaa in Maxkamadda Dastuurku ka koobnaato shan garsoore, oo ay ku jiraan Garsooraha Sare iyo Ku-xigeenkiisa.\n\nMagacyadooda waxaa soo jeediya Guddiga Adeegga Garsoorka, waxaa ansixiya Aqalka Hoose, waxaana magacaaba Madaxweynaha." + SO_END},
 {"kicker": "Doorka iyo caqabadaha",
  "title": "Waxa ay qabato iyo waxa hor taagan",
  "blocks": [
   {"vs": {"left": {"label": "Doorkeeda dastuuriga ah", "color": "green", "points": ["Fasiraadda Dastuurka", "Xallinta khilaafka Federaalka iyo Dowladaha Xubnaha", "Hubinta sharciyada Baarlamaanka", "Dacwadaha xil-ka-qaadista Madaxweynaha"]},
           "right": {"label": "Maqnaanshaheeda", "color": "red", "points": ["Khilaafaad dastuuri ah oo aan xal lahayn", "Boos madhan oo go'aanno siyaasadeed buuxiyaan", "Isu-dheellitirka 3-da laamood oo wiiqan", "Dastuurka oo loo adeegsado dano siyaasadeed"]}}},
   {"h2": "Sababaha dib-u-dhaca"},
   {"timeline": [["1991", "Burburka dowladdii dhexe", "Garsoorka waxaa dib loo dhisay marar badan."], ["2000", "TNG-dii Carta", "Dadaal garsoor rasmi ah; maxkamad dastuuri ah lama gaarin."], ["14+ sano", "Dib-u-eegista Dastuurka", "Waxay dib u dhigtay hay'adaha uu dastuurku jideeyay."], ["03/2026", "Baarlamaanka: xeer-ku-darka ugu dambeeya", "Weli waxaa dhiman afti dadweyne.", True], ["2026", "Guddoomiyaha Aqalka Sare", "Wuxuu ku baaqay in la dedejiyo GAG iyo Maxkamadda Dastuurka."]]},
   {"chips": ["GAG oo aan si buuxda u shaqayn", "Xiisadaha Federaalka iyo Dowladaha Xubnaha", "Sharci garsoor oo loo sameeyay nidaam dhexe, ma aha federaal"]}],
  "caption": "🏛️ Maxkamadda Dastuurku waa hay'adda ugu sarreysa ee fasirta Dastuurka, xallisa khilaafaadka Dowladda Federaalka iyo Dowladaha Xubnaha, hubisa sharciyada Baarlamaanka, go'aanna ka gaarta xil-ka-qaadista Madaxweynaha.\n\nMaqnaanshaheedu wuxuu abuuray boos madhan oo ay buuxiyaan go'aanno siyaasadeed. Sababaha: Guddiga Adeegga Garsoorka oo aan si buuxda u shaqayn, dib-u-eegista Dastuurka oo qaadatay in ka badan 14 sano, iyo xiisadaha siyaasadeed ee soo noqnoqda.\n\nInkastoo Baarlamaanku Maarso 2026 ansixiyay xeer-ku-darkii ugu dambeeyay, afti dadweyne ayaa weli dhiman. Isla 2026, Guddoomiyaha Aqalka Sare wuxuu ku baaqay in la dedejiyo dhismaha labadan hay'adood." + SO_END},
 {"kicker": "Waddada hore",
  "title": "Shanta shuruudood ee lagu dhisayo maxkamadda",
  "blocks": [
   {"cards": [["Hawlgeli GAG", "Guddiga Adeegga Garsoorka waa hay'adda keliya ee soo jeedisa garsoorayaasha."], ["Dhammaystir Dastuurka", "Dib-u-eegis iyo afti dadweyne oo ay ku heshiiyaan dhammaan dhinacyadu."], ["Is-afgarad siyaasadeed", "Maxkamad dhexdhexaad ah oo aan loo arkin inay dhinac u janjeerto."], ["Garsoorayaal aqoon leh", "Sharciga, Shareecada iyo dhaqanka; kana xor ah cadaadis siyaasadeed."]]},
   {"card": ["Wacyiga iyo kalsoonida bulshada", "In lagu xiriiriyo Shareecada Islaamka iyo Xeer Dhaqameedka, si ay uga tarjunto qiyamka bulshada Soomaaliyeed."], "n": "5"},
   {"quote": "Maxkamadda Dastuurka lama sugi karo ilaa xasillooni buuxda; waa aasaaska xasilloonida laftigeeda.", "who": "Gunaanadka maqaalka"},
   {"questions": ["Yaa ka faa'iidaya in Maxkamadda Dastuurku maqnaato?", "Ma la dhisi karaa iyadoo aftidu dhiman tahay?"]},
   {"author": AB_SO}],
  "caption": "🔑 Qoraagu wuxuu soo jeedinayaa shan shuruudood: (1) in la hawlgeliyo Guddiga Adeegga Garsoorka; (2) in la dhammaystiro dib-u-eegista Dastuurka oo afti dadweyne lagu ansixiyo; (3) is-afgarad dhab ah oo u dhexeeya Federaalka iyo Dowladaha Xubnaha; (4) garsoorayaal aqoon u leh sharciga, Shareecada iyo dhaqanka, kana xor ah cadaadis siyaasadeed; (5) kor u qaadidda kalsoonida bulshada.\n\nGunaanadkiisu waa: Maxkamadda Dastuurku waa tiirka ugu muhiimsan ee garsoorka casriga ah. Dhismaheedu ma aha arrin la sugo ilaa xasillooni buuxda laga gaaro; waa mid ka mid ah aasaasyada xasilloonida, sarreynta sharciga iyo dowladnimo ku dhisan Dastuur." + SO_END}]}

# ======================= ARTICLE B : ENGLISH =======================
eb = {"issue": IEN, "short": "Law · Said Daud Mohamed", "url": UB, "pages": [
 {"kicker": "Law · Judiciary",
  "title": "Somalia's Constitutional Court: why is it still missing?",
  "blocks": [
   {"stats": [["3", "tiers of courts (Article 108 of the Constitution)"], ["5", "judges on the Constitutional Court (Article 109B)"], ["2012", "constitution adopted; the court still isn't fully working"]]},
   {"h2": "The three tiers of the national judiciary"},
   {"cards": [["Constitutional Court", "The top tier; checks that laws comply with the constitution."], ["Federal level", "Courts of the Federal Government."], ["Member states", "Courts of the Federal Member States."], ["The judges", "A Chief Justice, a Deputy and three others."]]},
   {"h2": "How the judges are appointed"},
   {"timeline": [["1", "Judicial Service Commission (JSC)", "Nominates the candidate judges."], ["2", "Lower House of Parliament", "Approves the nominees."], ["3", "President of the Republic", "Formally appoints the judges.", True]]}],
  "caption": "Somalia's 2012 constitution created a Constitutional Court, yet none fully works today. Said Daud Mohamed explains: 3 court tiers, 5 judges, nominated by the JSC, approved by Parliament, appointed by the President.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "Role and obstacles",
  "title": "What it should do, and what stands in the way",
  "blocks": [
   {"vs": {"left": {"label": "Its constitutional role", "color": "green", "points": ["Interpret the constitution", "Settle federal vs member-state disputes", "Review laws passed by Parliament", "Rule on impeaching the President"]},
           "right": {"label": "Its absence", "color": "red", "points": ["Constitutional disputes left unresolved", "A vacuum filled by political decisions", "Weak balance between the 3 branches", "Constitution bent to political interests"]}}},
   {"h2": "Why it keeps being delayed"},
   {"timeline": [["1991", "Central state collapses", "Repeated attempts to rebuild the judiciary follow."], ["2000", "TNG formed at Arta", "A push for formal courts; no working constitutional court."], ["14+ yrs", "Constitutional review", "Delayed the institutions the constitution created."], ["03/2026", "Parliament passes final amendments", "A public referendum is still pending.", True], ["2026", "Upper House Speaker", "Calls to speed up the JSC and the Constitutional Court."]]},
   {"chips": ["JSC not fully functioning", "Federal vs member-state tensions", "Judiciary law written for a central, not federal, state"]}],
  "caption": "The Constitutional Court should interpret the constitution, settle federal-state disputes and review laws. Its absence leaves a vacuum filled by politics. Causes: an idle JSC, a 14+ year review and recurring tensions.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "The way forward",
  "title": "Five conditions to build the court",
  "blocks": [
   {"cards": [["Activate the JSC", "The Judicial Service Commission is the only body that can nominate judges."], ["Finish the constitution", "Complete the review and a referendum that all sides accept."], ["Political consensus", "A neutral court that no side sees as leaning the other way."], ["Qualified judges", "Versed in law, Sharia and custom; free of political pressure."]]},
   {"card": ["Public awareness and trust", "Link the Constitutional Court with Islamic Sharia and customary law (xeer) so it reflects Somali society's values and needs."], "n": "5"},
   {"quote": "Building the Constitutional Court cannot wait for full political stability; it is one of the foundations of that stability.", "who": "The article's conclusion"},
   {"questions": ["Who benefits while the Constitutional Court stays absent?", "Can the court be built while the public referendum is still pending?"]},
   {"author": AB_EN}],
  "caption": "Five conditions: an active JSC, a finished constitution approved by referendum, real political consensus, qualified independent judges and public trust. The court can't wait for stability; it helps create it.\n\nFull article in the first reply 👇\n\n#MaragMagazine"}]}

for sub, d in [("fb-big/a", fa), ("fb-big/b", fb), ("x-big/a", ea), ("x-big/b", eb)]:
    os.makedirs(f"{D}/{sub}", exist_ok=True)
    json.dump(d, open(f"{D}/{sub}/big.json", "w"), ensure_ascii=False, indent=1)
    for p in d["pages"]:
        if sub.startswith("x"): print(sub, len(p["caption"]))
print("ok")
