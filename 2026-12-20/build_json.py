import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/kaalinta-indheergaradka-soomaaliyeed-dhab-mise-dhalanteed"
UB = "https://maragmagazine.so/puntland-ma-gooni-isu-taag-mise-dib-u-dhiska-dawladnimadeena"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka19aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"

fa = {"issue": "Caddadka 19aad · Oct 2026", "short": "Indheergaradka · Mohamed Hussein Subeyr", "url": UA, "pages": [
 {"kicker": "Bulsho · Yaa indheergarad ah?",
  "title": "Indheergaradka Soomaaliyeed: kaalin dhab ah mise dhalanteed?",
  "blocks": [
   {"stats": [["39%", "carruurta da'da dugsiga hoose ee waxbarasho gashay (2022, Bangiga Adduunka)"],
              ["3", "nooc oo garwadeen: siyaasad, dhaqaale iyo fikir (Afrax, 2002)"],
              ["2", "nooc oo aqoonyahan sida uu u kala saaray Gramsci (1971)"]]},
   {"h2": "Qeexitaannada indheergaradka, sida ay mufakiriintu u arkaan"},
   {"timeline": [
     ["1927", "Julien Benda", "Indheergaradku waa damiirka bulshada; marka uu koox u adeego waa \"khiyaanada indheergaradka\"."],
     ["1967", "Noam Chomsky", "Waa qof runta u sheega cidda awoodda haysa, beenta dowladahana daaha ka qaada."],
     ["1971", "Antonio Gramsci", "Dadka oo dhan waa indheergarad, laakiin kaalintaas ma wada qabtaan: aqoonyahan soo-jireen ah iyo mid abaabulan."],
     ["1994", "Edward Said", "Runta u sheeg talada haya, difaac kuwa aan codka lahayn, kana madax-bannaanow lacag iyo sumcad."],
     ["2002", "Maxamed Daahir Afrax", "Bulshadu waa garwadeen iyo la-wadeen; masuuliyadda burburka waxaa leh garwadeenka."],
     ["2025", "Shiikh Cabdiraxmaan Bashiir", "Aqoon ballaaran + mawqif nololeed + aqoon aan suuqa la geyn = aqoonyahan.", True]]},
   {"note": "Su'aashu ma aha immisa qof ayaa wax bartay, ee waa immisa qof ayaa aqoontooda u beddelay damiir bulsho iyo xal."}],
  "caption": "🎓 Soomaaliya kuma yara dad wax bartay: jaamacadeysan, culimo, qorayaal iyo khubaro. Haddaba maxaa bulshadu weli u bukta?\n\nMaxamed Xuseen Subeyr wuxuu soo bandhigayaa sida mufakiriin kala duwan u qeexeen indheergaradka: Benda (damiirka bulshada), Chomsky iyo Said (runta u sheeg awoodda), Gramsci (soo-jireen iyo abaabulan) iyo Afrax (garwadeen iyo la-wadeen).\n\nGunaanadkiisu: aqoonyahanku waa qof aqoonta, damiirka iyo mas'uuliyadda isu geeya, ee ma aha qof shahaado keliya haysta." + SO_END},
 {"kicker": "Caqabadaha · Aqoonyahan kooxeed",
  "title": "Caqabadaha dabray indheergaradka Soomaaliyeed",
  "blocks": [
   {"cards": [["Aqoon aan waaqaca taaban", "Jaamacado badan, laakiin aqoonta looma beddelo xal; Summayo Shoole: aqoonyahanno badan waxay ka warramaan taariikh hore, waaqacana way ka cararaan."],
              ["Qabyaalad dabarta fikirka", "Halkii uu weydiin lahaa \"maxaa sax ah?\" wuxuu weydiiyaa \"yaa sameeyey?\"; gefka tolkiis wuu u cudurdaartaa."],
              ["Aqoon siyaasadda loo adeegsado", "Shahaado ma abuurto aqoonyahan; khabiirku wuxuu mararka qaar hadalkiisa ku qaabeeyaa mashruuca maalgelinta haysta."],
              ["Baraha bulshada oo laga maqan yahay", "Dad aan aqoon lahayn ayaa saameyn ka weyn culimada ku yeeshay TikTok iyo Facebook, halka aqoonyahannadu ka muquurteen."]]},
   {"quote": "Imtixaanka ugu adag ee indheergaradka waa inuu dhaliili karo bulshada, qaranka ama kooxda uu isagu ka tirsan yahay.", "who": "Edward Said, 1994 (macne ahaan)"},
   {"vs": {"left": {"label": "Aqoonyahan kooxeed", "color": "red", "points": ["U af noqda qabiil ama siyaasi", "Gefka saaxiibkiis qariya", "Natiijada horay loo iibsaday"]},
           "right": {"label": "Aqoonyahan madax-bannaan", "color": "green", "points": ["Hal halbeeg ku cabbira runta", "Ka hor yimaada qabiilkiisa marka uu gefo", "Runta u sheega xukuumadda"]}}},
   {"note": "Xuseen Bulxan (1980, The Captive Intelligentsia): indheergaradka la haysto ayaa abaabula siyaasadda qabiilka iyo musuqa xafiisyada."}],
  "caption": "⚖️ Maxaa indheergaradka Soomaaliyeed kaalintiisa ka xayiray? Qoraagu wuxuu tilmaamayaa saddex caqabadood: aqoon aan waaqaca taaban, qabyaalad dabarta madax-bannaanida fikirka, iyo aqoon loo adeegsado sharciyeynta go'aamada siyaasiyiinta.\n\nWuxuu soo qaadanayaa Xuseen Bulxan (1980) oo qoray in indheergaradka la haysto ay yihiin abaabulayaasha siyaasadda qabiilka, iyo Edward Said oo leh imtixaanka ugu adag waa inaad dhaliisho kooxdaada.\n\nSoomaaliya uma baahna aqoonyahan aan qabiil lahayn, ee waxay u baahan tahay mid aan qabiilku go'aankiisa lahayn." + SO_END},
 {"kicker": "Xalka · Indheergaradka loo baahan yahay",
  "title": "Aqoonyahanka ay Soomaaliya u baahan tahay: afar astaamood",
  "blocks": [
   {"table": {"head": ["Mufakir", "Fikradda", "Casharka"], "colors": ["navy", "blue", "green"], "rows": [
     ["Ahmet Kuru (2019)", "Isbahaysiga culimada iyo dowladda ayaa dib-u-dhac keenay", "Aqoonyahanku ha ka madax-bannaanaado talada"],
     ["Ibn Khaldun", "U dhowaanshaha madaxda wuxuu dhaawacaa runta", "Dowladda u sheeg waxa aysan jeclayn"],
     ["Paulo Freire", "Waxbarashadu waa wada-hadal, ma aha bangi", "Bulshada la hadal, ha ku shubin"]]}},
   {"h2": "Afarta astaamood ee indheergaradka loo baahan yahay"},
   {"chips": ["Dhisa wacyiga, aqoonta shisheyna u soo haltebiya baahida dalka", "Runta ku cabbira hal halbeeg oo ka sarreeya qabiil, xisbi iyo qof", "Cilmi-baare dhibaatada qeexa, xulashooyinna soo bandhiga", "Aqoonta cusub ku gudbiya afka hooyo ee Soomaaliga"]},
   {"questions": ["Indheergaradku ma ka gaabiyeen waajibaadkooda, mise way la jaanqaadi waayeen hababka casriga?", "Sidee aqoonta loogu gudbin karaa dhallinyarada TikTok iyo Facebook jooga?"]},
   {"author": {"initials": "MS", "name": "Mohamed Hussein Subeyr", "bio": "Agaasimaha Hawlgallada ee KAALO Aid & Development; MBA, Jaamacadda Jomo Kenyatta; 7+ sano khibrad maamul iyo mashaariic."}}],
  "caption": "💡 Gunaanadka maqaalka: Soomaaliya waxay u baahan tahay indheergarad dhisa wacyiga bulshada, runta hal halbeeg ku cabbira, cilmi-baaris ku saleeya xalka, aqoontana ku gudbiya af Soomaali.\n\nQoraagu wuxuu ugu baaqayaa culimada iyo aqoonyahanka inay soo galaan TikTok, Facebook iyo YouTube, kuna gudbiyaan aqoon kooban oo cad, si aysan meeshaas u buuxin dad aan aqoon iyo anshax lahayn.\n\nAdiguna: aqoonyahanka Soomaaliyeed ma iftiin baa mise cod-baahiye?" + SO_END},
]}

fb = {"issue": "Caddadka 19aad · Oct 2026", "short": "Puntland · Zakaria Axmed Maxamed (Rabiica)", "url": UB, "pages": [
 {"kicker": "Siyaasad · Puntland 1998 – 2026",
  "title": "Puntland: gooni-isu-taag mise dib-u-dhiska dawladnimada?",
  "blocks": [
   {"stats": [["1998", "sannadkii Puntland la aasaasay"], ["28", "sano oo dawladnimo ah oo u baahan qiimeyn daacad ah"], ["4(3)", "qodobka dastuurka ee masiirka gaarka ah"]]},
   {"timeline": [
     ["1998", "Aasaaska Puntland", "Ujeeddadu: maamul goboleed shaqeeya iyo dib-u-dhiska Soomaaliya federaal ah, ee ma ahayn go'itaan."],
     ["2012", "Dastuurka la dhammaystiray", "Puntland waxay yeelanaysaa dawladnimo u gaar ah inta laga helayo dastuur federaal oo heshiis lagu yahay."],
     ["2012+", "Qodobka 4aad, farqadda 3aad", "Haddii federaalku dumo ama midnimada la ilaalin waayo, Puntland waxay dib u eegi kartaa masiirkeeda."],
     ["Maanta", "Aragtida gooni-isu-taagga", "Dhallinyaro iyo siyaasiyiin qaar ayaa u arka go'itaan inuu xal u yahay caqabadaha.", True]]},
   {"h2": "28 sano kadib: maxaa la gaaray?"},
   {"vs": {"left": {"label": "Waxa la qabtay", "color": "green", "points": ["Hay'ado, goleyaal iyo nidaam maamul", "Amni ka wanaagsan qaybo badan oo koonfureed"]},
           "right": {"label": "Waxa dhiman", "color": "red", "points": ["Hay'ado aan madax-bannaanayn", "Maamul-daadejin aan dhammaystirnayn"]}}}],
  "caption": "🏛️ Puntland ma loo aasaasay inay ka go'do Soomaaliya? Zakaria Axmed Maxamed (Rabiica) wuxuu muujinayaa in aasaaskii 1998 iyo dastuurkii 2012 ay ku dhisnaayeen maamul shaqeeya iyo dib-u-dhiska Soomaaliya federaal ah.\n\nQodobka 4aad, farqadda 3aad ee dastuurka ayaa Puntland u oggolaanaya inay dib u eegto masiirkeeda haddii federaalku dumo, waxaana sannadihii dambe soo xoogaystay aragtida gooni-isu-taagga.\n\n28 sano kadib: hay'ado iyo amni waa la helay, laakiin tayada adeegga iyo caddaaladdu weli ma gaarin rajada shacabka." + SO_END},
 {"kicker": "Doodda · Dhibaatadu waa tayada",
  "title": "Gooni-isu-taaggu xal ma aha; dhibaatadu waa tayada dowladnimada",
  "blocks": [
   {"h2": "Maxay aragtida go'itaanku u soo baxday?"},
   {"cards": [["Federaal aan hirgelin", "Nidaamka federaalka oo aan si buuxda loo dhaqangelin"],
              ["Khilaaf FG iyo DG", "Muran joogto ah oo u dhexeeya dowladda federaalka iyo dowlad-goboleedyada"],
              ["Caqabado gudaha", "Adeegyo iyo natiijooyin aan ka jawaabin baahida bulshada"],
              ["Niyad-jab siyaasadeed", "Dareen ah in nidaamku aanu keenin wixii laga filayay"]]},
   {"quote": "Magac, xuduud ama xaalad siyaasadeed oo la beddelo keligood ma keenaan dowlad-wanaag, caddaalad iyo adeeg tayo leh.", "who": "Zakaria Axmed Maxamed (macne ahaan)"},
   {"vs": {"left": {"label": "Eedda dibadda", "color": "red", "points": ["Muqdisho ayaa sabab ah", "Khilaafka federaalka", "Siyaasadaha shisheeye"]},
           "right": {"label": "Isla-xisaabtan gudaha", "color": "green", "points": ["Masuuliyadda hoggaanka", "Waxqabadka hay'adaha", "Go'aannada gudaha"]}}},
   {"chips": ["Eedda dibadda oo keli ah waxay meesha ka saartaa isla-xisaabtanka", "Puntland waxay leedahay awood iyo fursad ay hay'adaheeda ku hagaajiso"]}],
  "caption": "⚖️ Maxay dhallinyaro iyo siyaasiyiin Puntland ah u arkaan go'itaan inuu xal yahay? Qoraagu wuxuu sheegayaa in fikirkaas ka dhashay niyad-jab: federaal aan hirgelin, khilaaf u dhexeeya dowladda federaalka iyo dowlad-goboleedyada, iyo caqabado gudaha.\n\nLaakiin wuxuu ku doodayaa in dhibaatooyinka asalka ahi yihiin tayada maamulka, hay'adaha, caddaaladda iyo adeegyada, kuwaas oo aan lagu xallin karin magac ama xuduud cusub.\n\nWuxuu kaloo ka digayaa in dhib kasta loo raadiyo sabab dibadeed, taasoo meesha ka saarta isla-xisaabtanka gudaha." + SO_END},
 {"kicker": "Gunaanad · Talooyin",
  "title": "Mustaqbalka Puntland wuxuu ka bilaabmaa gudaha",
  "blocks": [
   {"table": {"head": ["Ka guur", "U gudub", "Natiijada"], "colors": ["red", "green", "navy"], "rows": [
     ["Dawladnimo qofeed", "Dawladnimo hay'adeed", "Hay'ado xooggan"],
     ["Siyaasad dano gaar ah", "Siyaasad danta guud", "Kalsooni shacab"],
     ["Eedda joogtada ah ee dibadda", "Isla-xisaabtan gudaha", "Xalal waara"]]}},
   {"h2": "Talooyinka qoraaga"},
   {"chips": ["Xoojinta madax-bannaanida iyo awoodda hay'adaha", "Maamul maaliyadeed iyo kharash dadweyne oo hufan", "Shaqaale lagu xusho karti, aqoon iyo isla-xisaabtan", "Adeegyo aasaasi ah oo tayo leh lana daadejiyo"]},
   {"card": ["Xuquuq iyo go'itaan isku mid ma aha", "Puntland waxay sharci iyo dastuur ku difaaci kartaa danaheeda iyadoo qayb ka ah Soomaaliya, una noqon kartaa tusaale dowladnimo shaqaysa."], "n": "!"},
   {"questions": ["Ma la qiran karaa waxa la qabtay iyo waxa dhiman labadaba?", "Sidee niyad-jabka dhallinyarada loogu beddeli karaa hay'ad-dhisid?"]},
   {"author": {"initials": "ZM", "name": "Zakaria Axmed Maxamed (Rabiica)", "bio": "Qoraa iyo sharciyaqaan, SIDRA Institute; caddaaladda, xuquuqda aadanaha iyo dawlad-dhiska."}}],
  "caption": "🔑 Gunaanadka: Puntland dhibaatadeeda laguma xallin karo go'itaan, ee waxaa lagu xallin karaa in dawladnimadu ay si dhab ah uga shaqayso gudaha.\n\nQoraagu wuxuu ku baaqayaa in laga guuro dawladnimo qofeed loona gudbo mid hay'adeed, siyaasad dano gaar ah loona gudbo danta guud, eedda dibaddana loo beddelo isla-xisaabtan gudaha. Talooyinkiisa: hay'ado madax-bannaan, maaliyad hufan, shaqaale karti leh iyo adeegyo la daadejiyo.\n\nDifaaca xuquuqda Puntland iyo ka go'itaanka Soomaaliya isku mid ma aha." + SO_END},
]}

xa = {"issue": "Issue 19 · Oct 2026", "short": "Somali intellectuals · Mohamed Hussein Subeyr", "url": UA, "pages": [
 {"kicker": "Society · Who is an intellectual?",
  "title": "Somali intellectuals: a real role or an illusion?",
  "blocks": [
   {"stats": [["39%", "of primary-age children were in school in 2022 (World Bank)"],
              ["3", "kinds of elite: political, economic, intellectual (Afrax, 2002)"],
              ["2", "kinds of intellectual, as Gramsci (1971) divided them"]]},
   {"h2": "How thinkers have defined the intellectual"},
   {"timeline": [
     ["1927", "Julien Benda", "The intellectual is society's conscience; serving a faction is \"the treason of the intellectuals\"."],
     ["1967", "Noam Chomsky", "Someone who speaks truth to those in power and exposes the lies of governments."],
     ["1971", "Antonio Gramsci", "Everyone is an intellectual, but not all play the role: traditional versus organic intellectuals."],
     ["1994", "Edward Said", "Tell rulers the truth, defend the voiceless, stay free of money and status."],
     ["2002", "Maxamed Daahir Afrax", "Society is elite and followers; the elite carries responsibility for the collapse."],
     ["2025", "Sheikh Abdirahman Bashiir", "Deep knowledge + a stand in life + knowledge not put up for sale = an intellectual.", True]]},
   {"note": "The question is not how many Somalis studied, but how many turned their knowledge into public conscience and solutions."}],
  "caption": "Somalia has thousands of graduates, scholars and experts, so why does society still suffer? Mohamed Hussein Subeyr reviews how Benda, Chomsky, Gramsci, Said and Afrax define the intellectual." + EN_END},
 {"kicker": "Obstacles · Faction intellectuals",
  "title": "What holds back Somali intellectuals",
  "blocks": [
   {"cards": [["Knowledge cut off from reality", "Many universities, yet knowledge is not turned into solutions; Summayo Shoole says many prefer past glories to present problems."],
              ["Clanism that binds thinking", "Instead of asking \"what is right?\" they ask \"who did it?\" and excuse their own clan's wrongs."],
              ["Knowledge serving politics", "A degree does not make an intellectual; experts sometimes shape their words to the project funding them."],
              ["Absent from social media", "People without knowledge now outweigh scholars on TikTok and Facebook, while intellectuals stay away."]]},
   {"quote": "The hardest test for an intellectual is being able to criticise his own society, nation or group.", "who": "Edward Said, 1994 (paraphrased)"},
   {"vs": {"left": {"label": "Faction intellectual", "color": "red", "points": ["Speaks for a clan or politician", "Hides a friend's wrongs", "Conclusions bought in advance"]},
           "right": {"label": "Independent intellectual", "color": "green", "points": ["One standard for the truth", "Stands up to his clan when it errs", "Tells government hard truths"]}}},
   {"note": "Hussein Bulhan (1980, The Captive Intelligentsia): captive intellectuals organise clan politics and office corruption."}],
  "caption": "What keeps Somali intellectuals from their role? Knowledge cut off from reality, clanism, and expertise that serves politicians. As Edward Said put it, the real test is criticising your own group." + EN_END},
 {"kicker": "The way forward",
  "title": "The intellectuals Somalia needs: four qualities",
  "blocks": [
   {"table": {"head": ["Thinker", "Idea", "Lesson"], "colors": ["navy", "blue", "green"], "rows": [
     ["Ahmet Kuru (2019)", "The alliance of clerics and the state caused decline", "Stay independent of rulers"],
     ["Ibn Khaldun", "Closeness to rulers damages the truth", "Tell the state what it dislikes"],
     ["Paulo Freire", "Education is dialogue, not banking", "Talk with people, not at them"]]}},
   {"h2": "Four qualities of the intellectual Somalia needs"},
   {"chips": ["Builds public awareness and adapts foreign knowledge to local needs", "Measures truth by one standard above clan, party and person", "A researcher who defines problems and offers options", "Carries new knowledge in the Somali mother tongue"]},
   {"questions": ["Did intellectuals neglect their duty, or fail to adapt to modern platforms?", "How can knowledge reach the youth on TikTok and Facebook?"]},
   {"author": {"initials": "MS", "name": "Mohamed Hussein Subeyr", "bio": "Director of Operations, KAALO Aid & Development; MBA, Jomo Kenyatta University; 7+ years in management and projects."}}],
  "caption": "Somalia needs intellectuals who build awareness, judge truth by one standard, research real solutions and write in Somali. The author urges scholars to bring clear, short content to TikTok, Facebook and YouTube." + EN_END},
]}

xb = {"issue": "Issue 19 · Oct 2026", "short": "Puntland · Zakaria Axmed Maxamed (Rabiica)", "url": UB, "pages": [
 {"kicker": "Politics · Puntland 1998 – 2026",
  "title": "Puntland: secession or rebuilding the state?",
  "blocks": [
   {"stats": [["1998", "the year Puntland was founded"], ["28", "years of statehood that need an honest review"], ["4(3)", "the constitutional clause on its own destiny"]]},
   {"timeline": [
     ["1998", "Puntland founded", "Aim: a working regional government and a rebuilt federal Somalia, not secession."],
     ["2012", "Constitution completed", "Puntland governs itself until an agreed federal constitution for Somalia exists."],
     ["2012+", "Article 4, clause 3", "If federalism collapses or unity cannot be kept, Puntland may reconsider its own destiny."],
     ["Today", "The secession view", "Some youth and politicians now see breaking away as the answer.", True]]},
   {"h2": "After 28 years: what was achieved?"},
   {"vs": {"left": {"label": "Achieved", "color": "green", "points": ["Institutions, councils, administration", "Safer than much of the south"]},
           "right": {"label": "Still missing", "color": "red", "points": ["Institutions lack independence", "Decentralisation incomplete"]}}}],
  "caption": "Was Puntland founded to leave Somalia? Zakaria Axmed Maxamed (Rabiica) shows its 1998 founding and 2012 constitution aimed at a working government inside a federal Somalia, yet a secession view is growing." + EN_END},
 {"kicker": "The argument",
  "title": "Secession is not the answer; the problem is the quality of the state",
  "blocks": [
   {"h2": "Why has the secession view grown?"},
   {"cards": [["Federalism not implemented", "The federal system has never been fully put into practice"],
              ["Federal vs state disputes", "Constant friction between the federal government and member states"],
              ["Internal problems", "Services and results that do not meet people's needs"],
              ["Political frustration", "A sense that the system has not delivered what was promised"]]},
   {"quote": "Changing a name, borders or political status alone does not bring good governance, justice or quality services.", "who": "Zakaria Axmed Maxamed (paraphrased)"},
   {"vs": {"left": {"label": "Blaming outsiders", "color": "red", "points": ["Mogadishu is the cause", "Federal disputes", "Foreign policies"]},
           "right": {"label": "Internal accountability", "color": "green", "points": ["Leadership's responsibility", "Performance of institutions", "Decisions made at home"]}}},
   {"chips": ["Blaming outsiders alone removes accountability at home", "Puntland has the power and chance to fix its own institutions"]}],
  "caption": "Frustration over stalled federalism fuels talk of Puntland leaving. The author argues the real issues are weak institutions, justice and services, which new borders cannot fix, and warns against blaming only outsiders." + EN_END},
 {"kicker": "Conclusion · Recommendations",
  "title": "Puntland's future starts at home",
  "blocks": [
   {"table": {"head": ["Move from", "Move to", "Result"], "colors": ["red", "green", "navy"], "rows": [
     ["Personal rule", "Institutional state", "Strong institutions"],
     ["Politics of private interest", "Politics of the public good", "Public trust"],
     ["Constant blame on outsiders", "Accountability at home", "Lasting solutions"]]}},
   {"h2": "The author's recommendations"},
   {"chips": ["Strengthen the independence and capacity of institutions", "Transparent public finance and spending", "Civil service based on merit, skill and accountability", "Quality basic services, delivered locally"]},
   {"card": ["Defending rights is not the same as leaving", "Puntland can defend its interests through law and the constitution while staying part of Somalia, and become a model of a working state."], "n": "!"},
   {"questions": ["Can both the achievements and the gaps be openly admitted?", "How can youth frustration be turned into institution-building?"]},
   {"author": {"initials": "ZM", "name": "Zakaria Axmed Maxamed (Rabiica)", "bio": "Writer and lawyer, SIDRA Institute; justice, human rights and state-building."}}],
  "caption": "Puntland's problems will not be solved by leaving Somalia but by making its own state work: from personal to institutional rule, private to public interest, outside blame to accountability at home." + EN_END},
]}

for obj, sub in [(fa, "fb-big/a"), (fb, "fb-big/b"), (xa, "x-big/a"), (xb, "x-big/b")]:
    os.makedirs(os.path.join(D, sub), exist_ok=True)
    json.dump(obj, open(os.path.join(D, sub, "big.json"), "w"), ensure_ascii=False, indent=1)
    for p in obj["pages"]:
        c = p["caption"]
        if sub.startswith("x"):
            print(sub, len(c))
        assert "http" not in c and "maragmagazine" not in c and "link" not in c.lower(), sub
