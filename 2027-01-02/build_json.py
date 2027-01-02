import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/hoggaanka-dhaqanka-soomaaliyeed-doorkii-soo-jireenka-ahaa-iyo-caqabadaha-maanta"
UB = "https://maragmagazine.so/taxanaha-diin-iyo-dawlad-qaybtii-4-aad"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka17aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"
ISO = "Cadadka 17-aad · Aug 2026"
IEN = "Issue 17 · Aug 2026"

AA_SO = {"initials": "CG", "name": "Caasha Geele Diiriye", "bio": "Siyaasiyad rug-caddaa ah; aas-aasayaashii Puntland; haweeneydii ugu horreysay ee Xildhibaan iyo Wasiir ka noqota Puntland."}
AA_EN = {"initials": "CG", "name": "Caasha Geele Diiriye", "bio": "Veteran writer and politician, a co-founder of Puntland and its first woman MP and minister; she chaired Somalia's Independent Constitutional Review Commission."}
AB_SO = {"initials": "MC", "name": "Dr. Maxamed Cali Faarax", "bio": "Ku-xigeenka Guddoomiyaha Guddiga Qaranka Tacliinta Sare (NCHE); hore u ahaa wasiir ku-xigeenka Waxbarashada iyo Caddaaladda Puntland; ka mid ah aas-aasayaasha Jaamacadda Boosaaso."}
AB_EN = {"initials": "MA", "name": "Dr. Mohamed Ali Farah", "bio": "Deputy chair of Somalia's National Commission for Higher Education (NCHE); former Puntland deputy minister of education and of justice; a co-founder of Bosaso University."}

# ======================= ARTICLE A : SOMALI =======================
fa = {"issue": ISO, "short": "Dhaqan · Caasha Geele Diiriye", "url": UA, "pages": [
 {"kicker": "Dhaqan · Hoggaanka dhaqanka",
  "title": "Sidee loo dooran jiray isimka Soomaaliyeed?",
  "blocks": [
   {"stats": [["3", "heer oo ansixin: beelweynta, garboodka iyo beel-wadaagga"], ["10", "dhaawac oo maqaalku ku tilmaamay hoggaanka dhaqanka maanta"], ["10", "talo-soojeedin oo lagu soo celinayo doorkiisii"]]},
   {"h2": "Hannaanka soo jireenka ah: wada-tashi iyo heshiis bulsho"},
   {"timeline": [["1", "Beelweynta ayaa soo xulata", "Isim soo jireen ah ama xulasho cusub, iyadoo la eegayo tayada qofka."],
                 ["2", "Garboodka iyo nabadoonnada", "Waxay qaataan xulashada iyo soo jeedinta beelweynta."],
                 ["3", "Beel-wadaagga", "Go'aanka waa la horgeeyaa oo way gudoomaan, si dhammaan ay ugu qanacsanaadaan."],
                 ["4", "Caleemo-saar iyo caano-shub", "Xaflad weyn oo dhaqanka lagu markhaati-furo; isimka cusub waa la shaaciyaa.", True],
                 ["5", "Xoolo-goyn iyo fadhi", "Beeshu waxay siisaa xoolo ku filan; wuxuu fariistaa deegaanka beesha."]]},
   {"h2": "Shuruudaha lagu xusho isimka"},
   {"chips": ["Aqoon diineed iyo mid maadi ah", "Karti iyo xilkasnimo", "Akhlaaq iyo dadnimo", "Deeqsinimo", "Matalidda danaha beesha", "Xiriir wanaagsan beelaha kale"]}],
  "caption": "🌳 Hoggaanka dhaqanka Soomaaliyeed ma aha xil qof keliya looga haro. Caasha Geele Diiriye waxay sharraxaysaa hannaankii soo jireenka ahaa: beelweynta ayaa soo xulata isimka iyadoo eegaysa aqoontiisa diineed iyo maadiga, kartidiisa, akhlaaqdiisa iyo deeqsinimadiisa.\n\nXulashadaas waxay martaa garboodka iyo nabadoonnada beesha, kadibna beel-wadaagga ay taladu ka dhaxayso, ka hor caleemo-saarka iyo caano-shubka lagu markhaati-furo dhaqanka.\n\nKadib beeshu waxay kafaala qaaddaa dejintiisa iyo xoolo-goyntiisa si uu u noqdo isim baahi-tiran oo awood u leh inuu colaadaha damiyo, khilaafaadkana xalliyo." + SO_END},
 {"kicker": "Isbeddelka",
  "title": "Markii isimku magaalada u soo guuray",
  "blocks": [
   {"vs": {"left": {"label": "Doorkii soo jireenka", "color": "green", "points": ["Fadhi ku yaal deegaanka beesha, dhexda u ah", "Dhexdhexaad u ah beesha oo dhan", "Marjac xaajada murugsan looga dambeeyo", "Go'aan wada-tashi ku dhisan"]},
           "right": {"label": "Maanta", "color": "red", "points": ["Magaalooyinka ay dawladuhu fadhiyaan", "Guri, gaadiid, kulamo iyo hay'ado", "Garab siyaasadeed oo siyaasiyiinta u dhow", "Go'aan kali ah, gaar ahaan xilliga siyaasadda"]}}},
   {"h2": "Waxa ku dhaca isimka siyaasadda ku milma"},
   {"cards": [["Kalsoonida oo dhacda", "Beeshu waxay dareentaa inuusan si dhexdhexaad ah u matali karin."],
              ["Kala qaybsanaan beeleed", "Taageerada siyaasadeed waxaa loo fasiraa mowqifka beesha oo dhan."],
              ["Nabadaynta oo wiiqanta", "Awooddiisa uu bulshada ku dhexdhexaadin lahaa ayaa dhaawacanta."],
              ["Isimo badan oo la abuuray", "Siyaasiyiintu waxay sameeyaan isim aanay beeshu dooran; beel walba dhawr isim."]]},
   {"chips": ["Is-qadarintii isimada oo lumay", "Marjacnimadii oo lumay", "Wada-tashigii oo wiiqmay", "Kooxaysi iyo shirar kala duwan"]}],
  "caption": "🏙️ Isbeddelka ugu horreeya wuxuu yimid markii isimku ka wareegay deegaankii beesha dhexda u ahaa, una soo guuray magaalooyinka waaweyn ee dawladuhu fadhiyaan. Halkaas wuxuu u baahday guri, gaadiid, kulamo iyo la macaamilka hay'adaha, wuxuuna u dhawaaday siyaasiyiinta.\n\nCaasha Geele Diiriye waxay tirisay dhaawacyo ay ka mid yihiin: kalsoonida bulshada oo dhacda, kala qaybsanaan beeleed, wiiqanka doorka nabadaynta iyo in magaca beesha lala xiriiriyo siyaasi gaar ah.\n\nUgu daran: siyaasiyiintu waxay abuuraan isimo aanay beeshu dooran, dawladuhuna way aqoonsadaan, taasoo keentay in beel walba dhawr isim sheeganayso, isimadiina ay lumiyaan marjacnimadoodii." + SO_END},
 {"kicker": "Talo-soojeedin",
  "title": "Sidee isimadu doorkoodii u soo ceshan karaan?",
  "blocks": [
   {"cards": [["Dawladaha", "Ha faraha kala baxaan hoggaanka dhaqanka; ha kala laabtaan sharciyadda isim kasta oo aan beeshu dooran."],
              ["Qabiillada", "Ha shaaciyaan isimka ay si sharci ah u doorteen, cod dheerna ha ku diidaan kuwa loo magacaabay."],
              ["Saldhigga beesha", "Isimadu ha u fariistaan saldhigyadoodii, ha ku yaraadaan magaalooyinka waaweyn."],
              ["Hal mar, hal xil", "Isimka hanka siyaasadeed leh ha kala saaro labada; haddii kale xilka ha u celiyo beesha."]]},
   {"chips": ["Siyaasiyiinta beesha si siman ula dhaqan", "Nabadda iyo midnimada hormari", "Hadalka danta guud ku saleey"]},
   {"quote": "Xilka hoggaanka dhaqanku wuxuu ka sarreeyaa loollanka siyaasadeed; isimku waa inuu bulshada u noqdaa rukun adag oo dhexdhexaad ah.", "who": "Fikradda qoraaga"},
   {"questions": ["Haddii beel walba dhawr isim leedahay, yaa xaajada murugsan looga dambayn doonaa?", "Dawladuhu ma diyaar u yihiin inay faraha kala baxaan hoggaanka dhaqanka?"]},
   {"author": AA_SO}],
  "caption": "✅ Qoraagu waxay rumaysan tahay in isimadu, maadaama aysan cidina magacaabin ee beeshoodu cimaamadday, ay doorkoodii soo ceshan karaan. Talooyinkeeda waxaa ka mid ah: in dawladuhu faraha kala baxaan hoggaanka dhaqanka oo kala laabtaan sharciyadda isim kasta oo aan beeshu dooran.\n\nIn qabiillada ay shaaciyaan isimka ay si sharci ah u doorteen, isimaduna ay u fariistaan saldhigyadoodii, ku yaraadaan magaalooyinka, siyaasiyiinta beeshana si siman ula dhaqmaan.\n\nIsimka hanka siyaasadeed leh waa inuu kala saaraa labada; haddii uu siyaasadda aad u xiiseeyo, xilka dhaqanka ha u celiyo beesha. Xilka hoggaanka dhaqanku wuxuu ka sarreeyaa loollanka siyaasadeed." + SO_END}]}

# ======================= ARTICLE A : ENGLISH =======================
ea = {"issue": IEN, "short": "Culture · Caasha Geele Diiriye", "url": UA, "pages": [
 {"kicker": "Culture · Traditional leaders",
  "title": "How a Somali clan chief (isim) was chosen",
  "blocks": [
   {"stats": [["3", "levels of approval: clan elders, local notables and allied clans"], ["10", "harms the author lists to traditional leadership today"], ["10", "recommendations to restore its role"]]},
   {"h2": "The traditional process: consultation and social consensus"},
   {"timeline": [["1", "Clan elders nominate", "A hereditary chief or a new pick, judged on personal qualities."],
                 ["2", "Notables and peacemakers", "The clan's garboodka and nabadoonno accept the nomination."],
                 ["3", "Allied clans endorse", "Neighbouring clans that share decisions give their approval."],
                 ["4", "Crowning and milk-pouring", "A large ceremony witnessed by custom announces the new chief.", True],
                 ["5", "Livestock and a seat", "The clan gives enough livestock; he settles in the clan's area."]]},
   {"h2": "Qualities looked for in a chief"},
   {"chips": ["Religious and worldly knowledge", "Ability and responsibility", "Good character and humanity", "Generosity", "Can represent the clan's interests", "Good ties with other clans"]}],
  "caption": "A Somali clan chief was never one man's choice. Caasha Geele Diiriye explains: elders nominate, notables and allied clans endorse, a crowning ceremony follows, and the clan gives him livestock so he needs no one.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "What changed",
  "title": "When the chief moved to the city",
  "blocks": [
   {"vs": {"left": {"label": "The traditional role", "color": "green", "points": ["Seated in the clan's own, central area", "Neutral towards the whole clan", "The final reference on hard disputes", "Decisions made by consultation"]},
           "right": {"label": "Today", "color": "red", "points": ["Living in cities where governments sit", "Needs a house, cars, meetings, offices", "A political ally close to politicians", "Decides alone, above all in politics"]}}},
   {"h2": "What happens when a chief enters politics"},
   {"cards": [["Trust falls", "Clan members feel he can no longer represent them neutrally."],
              ["Clan divisions", "His political backing is read as the whole clan's position."],
              ["Peacemaking weakens", "He loses the standing needed to mediate when disputes arise."],
              ["Rival chiefs created", "Politicians install chiefs the clan never chose; many clans now claim several."]]},
   {"chips": ["Mutual respect among chiefs lost", "Role as final arbiter lost", "Consultation weakened", "Factions and rival councils"]}],
  "caption": "Chiefs left their clans' home areas for the cities where governments sit and grew close to politicians. The result, she argues: lost trust, clan splits and rival chiefs installed by politicians.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "Recommendations",
  "title": "How chiefs can win back their role",
  "blocks": [
   {"cards": [["Governments", "Stop interfering, and withdraw recognition from any chief his clan did not choose."],
              ["Clans", "Announce the chiefs they lawfully chose and openly reject those merely appointed."],
              ["Back to the clan seat", "Chiefs should return to their traditional seats and spend less time in big cities."],
              ["One role at a time", "A chief with political ambitions must keep them apart, or hand the title back."]]},
   {"chips": ["Treat all the clan's politicians equally", "Put peace and unity first", "Speak for the common good", "Guard the clan's trust"]},
   {"quote": "The duty of traditional leadership stands above political rivalry; a chief must be a firm, neutral pillar for the whole community.", "who": "The author's argument"},
   {"questions": ["If every clan has several chiefs, who settles the hardest disputes?", "Are governments ready to stop interfering in traditional leadership?"]},
   {"author": AA_EN}],
  "caption": "Her advice: governments should stop interfering and drop chiefs clans never chose; chiefs should return home, stay neutral and hand back the title if they want a political career.\n\nFull article in the first reply 👇\n\n#MaragMagazine"}]}

# ======================= ARTICLE B : SOMALI =======================
fb = {"issue": ISO, "short": "Siyaasad · Dr. Maxamed Cali", "url": UB, "pages": [
 {"kicker": "Diin iyo Dawlad · Qaybta 4aad",
  "title": "Diinta iyo siyaasadda: ma kala go'i karaan?",
  "blocks": [
   {"stats": [["4aad", "qaybta taxanaha \"Diin iyo Dawlad\"; qaybtii hore Cadadka 16aad"], ["5", "tiir oo ay calmaaniyiintu aragtidooda ku dhiseen"], ["1980", "19 Dec: siminaar Israa'iil lagu qabtay oo Masar ka qayb gashay"]]},
   {"h2": "Saddex nooc oo xiriir ah oo suurtagal ah"},
   {"chips": ["Iska hor imaad: mid jiraa kan kale wuu baabi'iyaa", "Is-dhexgal: midna kan kale kama maarmo", "Wada-noolaansho iyo is-faham"]},
   {"h2": "Sida calmaaniyiintu u kala saaraan"},
   {"table": {"head": ["Arrinta", "Diinta", "Siyaasadda"], "colors": ["navy", "green", "red"], "rows": [
     ["Isha", "Waxay ka timid xag Alle", "Waxay ka timid bani'aadamka"],
     ["Dabeecadda", "Daahirnimo, toosnaan, hufnaan", "Khiyaano, leex-leexad, dhagar"],
     ["Ujeeddada", "Aakhiro", "Danaha adduunyada"],
     ["Meesheeda", "Wadaadada iyo masaajidka", "Maaraynta nolosha oo dhan"]]}},
   {"note": "Qoraagu wuxuu leeyahay hordhacyadaas lama aqbali karo: siyaasad toosan oo akhlaaq iyo ajar-doon ku dhisan ayaa jirta."}],
  "caption": "🕌 Qaybta 4aad ee taxanaha \"Diin iyo Dawlad\", Dr. Maxamed Cali Faarax wuxuu eegayaa xiriirka diinta iyo siyaasadda: ma iska hor imaad baa, is-dhexgal, mise wada-noolaansho?\n\nCalmaaniyiintu waxay qabaan inay kala duwan yihiin isha, dabeecadda iyo ujeeddada: diintu waxay ka timid Alle oo aakhiro hiigsataa, siyaasadduna bani'aadam bay ka timid oo adduunyo ku foogan tahay. Sidaas darteed diinta waxay u daayaan wadaadada iyo masaajidka.\n\nQoraagu wuu diidayaa hordhacyadaas: siyaasaddu dhammaanteed khiyaano ma aha, waxaana jirta siyaasad ku dhisan toosnaan, akhlaaq wanaagsan iyo doonista raalli ahaanshaha Eebbe." + SO_END},
 {"kicker": "Dooda calmaaniyadda",
  "title": "\"Siyaasadda diin kuma jirto\": maxay ka dhigan tahay?",
  "blocks": [
   {"vs": {"left": {"label": "Dr. Mustafa Khalil (Masar)", "color": "blue", "points": ["Ra'iisul wasaarihii hore ee Masar", "Masriyiintu waxay kala saaraan diinta iyo qowmiyadda", "Hoggaamiyayaashu kama shidaal qaataan caqiidada"]},
           "right": {"label": "Prof. David (Israa'iil)", "color": "navy", "points": ["Wuxuu ugu jawaabay siminaarka 1980", "Yuhuudnimadu ma aha diin oo keliya", "Waa diin, shacab iyo waddan"]}}},
   {"h2": "Shanta tiir ee aragtida calmaaniyadda"},
   {"cards": [["Diidmo dhammaystir", "Inkirka in Islaamku yahay diin dhammaystiran oo nolosha oo dhan koobaysa."], ["Kala soocid", "\"Siyaasadda diin kuma jirto, diintana siyaasad kuma jirto.\""], ["Ceebayn", "Kuwa shareecada ku baaqa waxaa lagu magacaabaa \"Islaam siyaasadeed\"."], ["Xaraf-raac iyo isbeddel", "Sheegashada in diintu aysan tixgelin danaha guud (maslaxadda), iyo in siyaasad isbeddesha aysan la jaanqaadi karin diin sugan."]]},
   {"card": ["Falsafadda Machiavelli", "Oraahdu waxay ku dambaysaa siyaasad akhlaaq ka arradan: \"ujeeddadu waxay qiil u samaysaa habka\". Dawladaha keli-taliska ah ayaa sidaas ugu marmarsiyooda xasuuqa mucaaradka iyo cadaadiska shacabka."], "n": "!"},
   {"note": "Dr. Cabdul-Wahaab al-Masiiri: diinta oo nolosha oo dhan laga saaro waa \"calmaaniyadda dhammaystiran\"."}],
  "caption": "🗣️ Siminaar Israa'iil lagu qabtay 19 Diseembar 1980, Dr. Mustafa Khalil, ra'iisul wasaarihii hore ee Masar, wuxuu yiri Masriyiintu waxay kala saaraan diinta iyo qowmiyadda. Professor David ayaa ugu jawaabay: Yuhuudnimadu waa diin, shacab iyo waddan.\n\nQoraagu wuxuu sharraxayaa shanta tiir ee calmaaniyadda, oo ay ugu horreyso oraahda \"siyaasadda diin kuma jirto\". Wuxuu leeyahay oraahdaasi waxay ku dambaysaa falsafadda Machiavelli ee \"ujeeddadu waxay qiil u samaysaa habka\", taas oo dawladaha keli-taliska ah ugu marmarsiyoodaan dambiyada ay shacabka ka galaan.\n\nAl-Masiiri wuxuu diinta oo nolosha oo dhan laga saaro ugu yeeray \"calmaaniyadda dhammaystiran\"." + SO_END},
 {"kicker": "Aragtida Islaamka",
  "title": "Abuurka iyo amarkaba Alle ayaa leh",
  "blocks": [
   {"h2": "Marka siyaasadda lagu xiro diinta, waxay ka dhigan tahay"},
   {"chips": ["Caddaalad loogu dhaqmo dadka la maamulo", "Wax loo qaybiyo si siman", "Dulmanaha looga xaqsooro dulmiga", "Fursado siman", "Daryeelka agoonta, masaakiinta iyo musaafiriinta", "Madaxda oo talo la siiyo, lana xisaabtamo"]},
   {"vs": {"left": {"label": "Sharciga Galbeedka", "color": "blue", "points": ["Isha: rabitaanka shacabka", "Ujeeddo: nidaam iyo caddaalad bulsho"]},
           "right": {"label": "Shareecada Islaamka", "color": "green", "points": ["Isha: Alle", "Ujeeddo: mu'minka oo u dhowaada Alle"]}}},
   {"note": "Farqigan waxaa tilmaamay aqoonyahanka Iswiiserlaand ee Marcel Boisard (Orientalist)."},
   {"quote": "Aqoonyahannada iyo mufakiriintu waa waayeelka bulshada ka ilaaliya fikradaha dhaawacaya danaheeda, sida ciidamadu xuduudda u ilaaliyaan.", "who": "Dr. Saadiq, sida maqaalku u soo xigtay"},
   {"questions": ["Aqoonyahanka Soomaaliyeed ma ka baraarugsan yahay afkaarta faafaysa?", "Sidee loo ilaalin karaa da'yarta soo koraysa?"]},
   {"author": AB_SO}],
  "caption": "📖 Aragtida Islaamku waxay ku salaysan tahay in Alle yahay Abuuraha iyo Maamulaha wax kasta: \"Ogaada! Abuuridda iyo amarkaba Isagaa iska leh\" (Al-Acraaf: 54). Bani'aadamku waa khaliifka Alle ee dhulka, wuxuuna ku shaqeeyaa shareecadiisa. Sidaas darteed qoraagu wuxuu leeyahay calmaaniyaddu saldhig kuma laha qalbiga Muslimka.\n\nSiyaasadda oo diinta lagu xiro waxay ka dhigan tahay caddaalad, qaybsi siman, xaqsoor, fursado siman iyo daryeelka agoonta iyo masaakiinta. Marcel Boisard wuxuu tilmaamay in sharciga Galbeedku ka yimaado rabitaanka shacabka, shareecaduna ka timaaddo Alle.\n\nGunaanadku: burburka Soomaaliya wuxuu sahlay in afkaar kharriban ay da'yarta ku dhex faafaan; \"Warhooy, fadhiga halaga kaco.\"" + SO_END}]}

# ======================= ARTICLE B : ENGLISH =======================
eb = {"issue": IEN, "short": "Politics · Dr. Mohamed Ali", "url": UB, "pages": [
 {"kicker": "Religion and State · Part 4",
  "title": "Religion and politics: can they be separated?",
  "blocks": [
   {"stats": [["Part 4", "of the \"Religion and State\" series; the previous part ran in Issue 16"], ["5", "pillars on which, the author says, secularists build their view"], ["1980", "19 Dec: a seminar in Israel attended by Egyptian officials"]]},
   {"h2": "Three possible relationships"},
   {"chips": ["Conflict: where one exists, the other must go", "Integration: neither can do without the other", "Coexistence and mutual understanding"]},
   {"h2": "How secularists separate the two"},
   {"table": {"head": ["Aspect", "Religion", "Politics"], "colors": ["navy", "green", "red"], "rows": [
     ["Source", "Comes from God", "Comes from human beings"],
     ["Nature", "Purity, honesty, integrity", "Deceit, evasion, treachery"],
     ["Goal", "The hereafter", "Worldly interests"],
     ["Its place", "Clerics and the mosque", "Managing all of life"]]}},
   {"note": "The author rejects these premises: politics can also be honest, ethical and done to seek God's pleasure."}],
  "caption": "Part 4 of Dr. Mohamed Ali's \"Religion and State\" series: are religion and politics in conflict, integrated or coexisting? Secularists say they differ in source, nature and goal; he says politics can be ethical.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "The secular argument",
  "title": "\"No religion in politics\": what does it mean?",
  "blocks": [
   {"vs": {"left": {"label": "Dr. Mustafa Khalil (Egypt)", "color": "blue", "points": ["Former prime minister of Egypt", "Egyptians separate religion from nationhood", "Leaders must not exploit religious belief"]},
           "right": {"label": "Prof. David (Israel)", "color": "navy", "points": ["Replied at the 1980 seminar", "Judaism is not only a religion", "It is a religion, a people and a country"]}}},
   {"h2": "The five pillars of the secular view"},
   {"cards": [["Denying completeness", "Rejecting that Islam is a complete way of life covering every field."], ["Separation", "\"No religion in politics, and no politics in religion.\""], ["Stigma", "Those calling for Sharia are branded as \"political Islam\"."], ["Literalism and change", "Claims that religion ignores the public interest, and that fixed faith cannot fit ever-changing politics."]]},
   {"card": ["Machiavelli's philosophy", "The slogan ends in politics without ethics: \"the end justifies the means\". Authoritarian states use it to excuse massacring opponents and crushing their people."], "n": "!"},
   {"note": "Abdel-Wahab al-Messiri called removing religion from all of life \"comprehensive secularism\"."}],
  "caption": "At a 1980 seminar in Israel, Egypt's ex-PM Mustafa Khalil said Egyptians separate faith and nation; Prof. David replied Judaism is faith, people and country. The author ties secularism to Machiavelli.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "The Islamic view",
  "title": "Creation and command both belong to God",
  "blocks": [
   {"h2": "Linking politics to religion means"},
   {"chips": ["Justice for the governed", "Fair distribution", "Redress for the wronged", "Equal opportunity", "Care for orphans, the poor and travellers", "Advising leaders and holding them to account"]},
   {"vs": {"left": {"label": "Western law", "color": "blue", "points": ["Source: the will of the people", "Goal: order and social justice"]},
           "right": {"label": "Islamic Sharia", "color": "green", "points": ["Source: God", "Goal: the believer drawing near to God"]}}},
   {"note": "This contrast was drawn by the Swiss orientalist Marcel Boisard."},
   {"quote": "Thinkers guard a society against harmful ideas just as armies guard its borders.", "who": "Dr. Saadiq, as quoted in the article"},
   {"questions": ["Are Somali intellectuals aware of the ideas spreading among youth?", "How can the rising generation be protected?"]},
   {"author": AB_EN}],
  "caption": "In Islam, God is Creator and Ruler of all (Al-A'raf 54). Tied to faith, politics means justice and care for the weak. Boisard: Western law comes from the people, Sharia from God. A call to Somali thinkers.\n\nFull article in the first reply 👇\n\n#MaragMagazine"}]}

for sub, d in [("fb-big/a", fa), ("fb-big/b", fb), ("x-big/a", ea), ("x-big/b", eb)]:
    os.makedirs(f"{D}/{sub}", exist_ok=True)
    json.dump(d, open(f"{D}/{sub}/big.json", "w"), ensure_ascii=False, indent=1)
    for p in d["pages"]:
        if sub.startswith("x"): print(sub, len(p["caption"]))
print("ok")
