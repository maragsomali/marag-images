import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/maxaa-qofka-ku-riixa-guurka-qof-ajnabi-ah"
UB = "https://maragmagazine.so/soomaaliya-trump-firimbiga-mamnuucidda-garsoore-cartan-iyo-jiilka-cusub-ee-soomaalida"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka18aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"
AA_SO = {"initials": "CJ", "name": "Dr. Cabdulqaadir Maxamuud Cali (Dr. Jaylaani)", "bio": "Aqoonyahan, bare jaamacadeed iyo xildhibaan ka tirsan Golaha Deegaanka Garoowe; wuxuu ku takhasusay falanqaynta xeerarka sharciga, daryeelka bulshada iyo caddaaladda."}
AA_EN = {"initials": "CJ", "name": "Dr. Cabdulqaadir Maxamuud Cali (Dr. Jaylaani)", "bio": "Academic, university lecturer and member of Garowe's local council; he specialises in analysing legislation, social welfare and justice."}
AB_SO = {"initials": "CW", "name": "Cali Xaaji Warsame", "bio": "Agaasimaha Fulinta ee Hiil Institute for Governance, wasiirkii hore ee Waxbarashada Puntland, bare jaamacadeed iyo xisaabiye shahaado leh (CPA, CGMA)."}
AB_EN = {"initials": "CW", "name": "Ali Haji Warsame", "bio": "Executive Director of the Hiil Institute for Governance, former Puntland education minister, university lecturer and chartered accountant (CPA, CGMA)."}

# ======================= A: Somali =======================
fa = {"issue": "Caddadka 18aad · Sept 2026", "short": "Bulsho · Dr. Jaylaani", "url": UA, "pages": [
 {"kicker": "Bulsho · Guurka iyo dunida isku dhowaatay",
  "title": "Maxaa qofka ku riixa guurka qof ajnabi ah?",
  "blocks": [
   {"stats": [["11", "sababood oo maqaalku si faahfaahsan u eegayo"], ["4", "barood: Facebook, TikTok, Instagram iyo WhatsApp"], ["Kumanaan", "qof oo internetka isku bartay kadibna is guursaday"]]},
   {"card": ["Dunida oo tuulo noqotay", "Dadku si fudud ayay isu bartaan iyadoo aan loo eegin dal, dhaqan ama af. Guurka ajnabigu wuxuu noqday arrin caadi ah, Soomaali badan oo rag iyo dumar ahna sidaas ayay yeelayaan; sababaha keenana waa in la fahmaa ka hor go'aanka."], "n": "?"},
   {"h2": "Sababaha 1–6: halka ay isbarashadu ka bilaabato"},
   {"cards": [
     ["Jacayl iyo isfaham", "Lammaane la wadaaga fikrado iyo himilooyin; jacaylku xuduud ma yaqaan."],
     ["Shaqo", "Shirkadaha caalamiga ah iyo mashaariicda wadajirka ah ayaa xiriir dhow dhaliya."],
     ["Waxbarasho", "Jaamacadaha caalamiga ah: iskaashi waxbarasho oo u gudba xiriir mustaqbal."],
     ["Safar iyo sadcaal", "Dalka la booqday ayaa laga helaa lammaane: \"calaf waa laba cagood\"."],
     ["Baraha bulshada", "Tiknoolajiyadu waxay fududaysay isbarashada iyo is-dhaafsiga xogta."],
     ["Ganacsi", "Wadashaqayn joogto ah oo isu beddesha xiriir shakhsi iyo qoys."]]}],
  "caption": "💍 Maxaa qofka ku riixa guurka qof ajnabi ah? Dr. Cabdulqaadir Maxamuud Cali (Dr. Jaylaani) wuxuu maqaalkan ku sharxayaa 11 sababood oo ka dambeeya guurka ajaanibta, arrin si gaar ah ugu soo badanaysa Soomaalida, rag iyo dumarba.\n\nDunidu way isku dhowaatay: shaqada caalamiga ah, jaamacadaha, safarka iyo ganacsiga ayaa dadka isu keena. Baraha bulshada sida Facebook, TikTok, Instagram iyo WhatsApp ayaa iyaguna kumanaan qof isku baray, kuwaas oo markii dambe is guursaday.\n\nLaakiin qoraagu wuxuu leeyahay: sababahan waa in la fahmaa ka hor inta aan go'aanka guurka la gaarin." + SO_END},
 {"kicker": "Sababaha 7–11 · Qoys, dhaqaale iyo diin",
  "title": "Ehel, dhaqan cusub, dhaqaale, diin iyo sir faaftay",
  "blocks": [
   {"cards": [
     ["Qoys iyo ehel", "Qaraabo ama saaxiibbo ayaa isbara laba qof oo ay u arkaan kuwo isku habboon."],
     ["Dhaqan iyo nolol cusub", "Xiisaha dhaqan iyo hab-nololeed kale ayaa horseeda xiriir iyo qoys."],
     ["Fursado dhaqaale", "Qaar waxay u arkaan hagaajin nololeed; laakiin keligeed kuma filna guur waara."],
     ["Diin iyo akhlaaq", "Diinta iyo dabeecadda ayaa laga hormariyaa dalka iyo qowmiyadda, gaar ahaan culimada iyo xufaadda."]]},
   {"card": ["Sir faaftay: bog cusub oo nolosha ah", "Marka sir qofka khusaysa ay bulshada ku faafto, wuxuu dareemi karaa ceeb, xishood ama go'doon, xitaa haddii aanay dembi ahayn. Qaar ayaa doorta nolol cusub iyo lammaane ajnabi ah oo aan aqoon xaaladdoodii hore. Qoraagu wuxuu ku talinayaa in tallaabadan aan degdeg lagu qaadin."], "n": 11},
   {"quote": "Maal iyo dhaqaale waa waxyaabaha qofka lagu raaco, balse waa in lala eegaa akhlaaqda, diinta, isfahamka iyo masuuliyadda.", "who": "Fikradda qoraaga (soo koobid)"},
   {"chips": ["Fursad dhaqaale keligeed: saldhig ma aha", "Diinta iyo akhlaaqda: saldhig adag", "Bog cusub: baaritaan iyo miyir"]}],
  "caption": "👨‍👩‍👧 Sababaha 7–11: mararka qaar qoyska iyo saaxiibbada ayaa isbara laba qof, kuwo kalena waxaa jiita xiisaha dhaqan iyo hab-nololeed cusub.\n\nQaar waxay guurka ajnabiga u arkaan fursad dhaqaale, laakiin qoraagu wuxuu ku nuuxnuuxsanayaa in taasi keligeed aanay ku filnayn guur nabdoon; waa in lala eegaa akhlaaqda, diinta, isfahamka iyo masuuliyadda. Qaar kale waxay doorbidaan qof ajnabi ah diintiisa iyo akhlaaqdiisa darteed.\n\nSababta 11aad: qof sir ka mid ahi bulshada ku faaftay ayaa raadin kara bog cusub, balse go'aankaas waa in lagu saleeyo baaritaan iyo miyir." + SO_END},
 {"kicker": "Faa'iido iyo caqabad · Gunaanad",
  "title": "Guurka ajnabiga: dhinaca togan iyo dhinaca taban",
  "blocks": [
   {"vs": {"left": {"label": "Dhinaca togan", "color": "green", "points": ["Dhaqan, af iyo aragti cusub", "Fursado tacliin, shaqo iyo dhaqaale", "Xiriirro caalami ah oo carruurta u roon", "Dulqaad iyo fikir furan"]},
           "right": {"label": "Dhinaca taban", "color": "red", "points": ["Khilaaf dhaqan iyo caado", "Caqabadda afka iyo isfaham la'aan", "Ka fogaanshaha dalka iyo qoyska", "Fiiso, deganaansho iyo shuruuc adag"]}}},
   {"note": "Digniin: qaar ayaa guurka u adeegsada fiiso ama faa'iido dhaqaale, jacayl dhab ahna ma jiro."},
   {"h2": "Shanta tiir ee guur nabdoon oo waara"},
   {"chips": ["Diin: caqiido iyo qiyam isku mid ah", "Akhlaaq: dabeecad wanaagsan iyo xushmad", "Isfaham: awoodda is fahamka", "Masuuliyad: diyaar u ahaanshaha qoyska", "Baaritaan: taariikhda iyo dabeecadda qofka"]},
   {"questions": ["Ma si wanaagsan baad isu barateen?", "Ma ka wada hadasheen diinta iyo qiyamka?"]},
   {"card": ["Gunaanadka qoraaga", "Dhalasho, dhaqaale ama xiiso ku-meel-gaar ah keligood kuma filna guur waara iyo mustaqbal adag; waa in la helo aasaas dhab ah."], "n": "!"},
   {"author": AA_SO}],
  "caption": "⚖️ Guurka qof ajnabi ah wuxuu leeyahay faa'iidooyin iyo caqabado labadaba. Dhinaca togan: dhaqan iyo af cusub, aragti ballaaran, fursado tacliin iyo shaqo, iyo xiriirro caalami ah. Dhinaca taban: khilaaf dhaqan, caqabadda afka, ka fogaanshaha qoyska, iyo arrimaha fiisaha iyo deganaanshaha.\n\nGunaanadka qoraagu waa cad: guurku kuma dhisna dhalasho, dhaqaale ama xiiso ku-meel-gaar ah. Wuxuu ku dhisan yahay diin, akhlaaq, isfaham, masuuliyad iyo baaritaan wanaagsan oo lagu sameeyo qofka la guursanayo." + SO_END}]}

# ======================= A: English =======================
xa = {"issue": "Issue 18 · Sept 2026", "short": "Society · Dr. Jaylaani", "url": UA, "pages": [
 {"kicker": "Society · Marriage in a smaller world",
  "title": "What leads people to marry a foreigner?",
  "blocks": [
   {"stats": [["11", "reasons the article examines in detail"], ["4", "platforms named: Facebook, TikTok, Instagram, WhatsApp"], ["Thousands", "of people who met online and later married"]]},
   {"card": ["A world that has shrunk", "People now meet easily across countries, cultures and languages. Marrying a foreigner has become ordinary, and more and more Somali men and women are doing it; the author says the reasons deserve thought before any decision."], "n": "?"},
   {"h2": "Reasons 1–6: where people meet"},
   {"cards": [
     ["Love and understanding", "A partner who shares your ideas and goals; love does not respect borders."],
     ["Work", "International firms and joint projects can grow into close relationships."],
     ["Education", "International universities: study partnerships that turn into lasting bonds."],
     ["Travel", "Finding a spouse in a country you visit: \"fate travels on two feet\"."],
     ["Social media", "Technology has made it easy to meet and share across borders."],
     ["Business", "Regular business contact can become a personal and family bond."]]}],
  "caption": "Why are more Somalis marrying foreigners? Dr. Jaylaani sets out 11 reasons, from love and work to study, travel and social media, where thousands have met and later married.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "Reasons 7–11 · Family, money and faith",
  "title": "Family, new cultures, money, faith and a secret revealed",
  "blocks": [
   {"cards": [
     ["Family and relatives", "Relatives or friends introduce two people they think are well suited."],
     ["A new culture and life", "Interest in another culture and way of life can lead to a shared family."],
     ["Economic opportunity", "Some see a better life; the author says that alone cannot sustain a marriage."],
     ["Faith and character", "Religion and character placed above nationality, notably for scholars and Qur'an reciters."]]},
   {"card": ["A secret exposed: a fresh start", "When something private about a person spreads through the community, they may feel shame or isolation even if it is no crime. Some choose a new life with a foreign partner who does not know their past. The author warns against taking this step in haste."], "n": 11},
   {"quote": "Wealth is one reason people choose a spouse, but it must be weighed with character, faith, mutual understanding and responsibility.", "who": "The author's view (summarised)"},
   {"chips": ["Money alone: not a foundation", "Faith and character: a firm base", "A fresh start: needs care and checks"]}],
  "caption": "Reasons 7–11: family introductions, new cultures, economic hopes, shared faith, and a fresh start after a secret spreads. Money alone, the author warns, cannot hold a marriage together.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "Benefits and challenges · Conclusion",
  "title": "Marrying a foreigner: the upside and the downside",
  "blocks": [
   {"vs": {"left": {"label": "The upside", "color": "green", "points": ["New culture, language and outlook", "Openings in study, work and income", "Global ties that benefit children", "More tolerance, a more open mind"]},
           "right": {"label": "The downside", "color": "red", "points": ["Clashes of culture and custom", "Language barriers, misunderstanding", "Distance from home and family", "Tough visa, residency and marriage rules"]}}},
   {"note": "A warning: some use marriage only for a visa or money, with no real love behind it."},
   {"h2": "Five pillars of a lasting marriage"},
   {"chips": ["Faith: shared belief and values", "Character: good conduct and respect", "Understanding: the ability to connect", "Responsibility: readiness for family", "Due diligence: know the person's background"]},
   {"questions": ["Have you truly got to know each other?", "Have you discussed faith and values?"]},
   {"card": ["The author's conclusion", "Nationality, money or a passing fascination cannot on their own sustain a lasting marriage or a secure future; it needs a real foundation."], "n": "!"},
   {"author": AA_EN}],
  "caption": "Marrying a foreigner brings new cultures and openings, but also clashes, language barriers and visa hurdles. The verdict: a lasting marriage rests on faith, character, understanding, responsibility and checks.\n\nFull article in the first reply 👇\n\n#MaragMagazine"}]}

# ======================= B: Somali =======================
fb = {"issue": "Caddadka 18aad · Sept 2026", "short": "Siyaasad · Cali Xaaji Warsame", "url": UB, "pages": [
 {"kicker": "Siyaasad · Garsoore Cumar Cartan",
  "title": "Firimbiga Salzburg: garsoorihii Maraykanku celiyey",
  "blocks": [
   {"stats": [["34", "jir: Garsoore Cumar Cabdulqaadir Cartan"], ["~11", "saacadood oo su'aalo ah garoonka Miami"], ["~40", "waddan oo ku jira liiska mamnuucidda safarka"]]},
   {"timeline": [
     ["Juun", "Miami: baasaboor diblomaasi iyo fiiso sax ah", "Waxaa loo xushay Koobka Adduunka 2026 ee FIFA, Soomaaligii ugu horreeyey; waxaa lagu celiyey Istanbul \"tuhun amni\" awgii, eedeyn aan caddayn lahayn oo uu diiday.", True],
     ["FIFA", "Masuuliyadda waxay saartay dalka martida ah", "FIFA wax badan kama qaban; waxay sheegtay in go'aanka soo gelitaanka uu leeyahay waddanka martida loo yahay."],
     ["Muqdisho", "Soo dhoweyn geesi qaran", "Garoonka Aadan Cabdulle iyo istaadiyamka Muqdisho ayaa kumanaan qof ka buuxiyeen; Soomaali qurbaha ah oo ka badan 2 milyan ayaa sawirkiisa isticmaashay."],
     ["12 Ogo", "UEFA Super Cup 2026, Salzburg", "PSG iyo Aston Villa: garsoorihii ugu horreeyey ee aan Yurub u dhalan ee ciyaartan garsoora."]]},
   {"quote": "Tani waxay iiga dhigan tahay Koobkiisii Adduunka.", "who": "Cumar Cartan, farriintii uu ku qoray kubadda"},
   {"chips": ["Hore: Garsooraha Sannadka ee CAF", "10 sano oo dadaal ah ilaa heerkan", "Afrika oo dhan ayaa taageertay"]},
   {"note": "Soomaaliya oo dibadda inta badan loogu yaqaan dagaal sokeeye, soo laabashadiisu waxay noqotay xilli sharaf leh oo warbaahinta adduunka laga baahiyey."}],
  "caption": "⚽ Bishii Juun 2026, Garsoore Cumar Cabdulqaadir Cartan (34 jir), Soomaaligii ugu horreeyey ee loo xusho Koobka Adduunka ee FIFA, ayaa lagu hayey garoonka Miami ku dhawaad 11 saacadood, kadibna dib loogu celiyey Istanbul \"tuhun amni\" awgii, eedeyn aan caddayn loo keenin. Soomaaliya waa mid ka mid ah ku dhawaad 40 waddan oo ku jira liiska mamnuucidda safarka.\n\nMuqdisho waxay u soo dhoweysay sidii geesi qaran, kumanaan qofna istaadiyamka ayay buuxiyeen. Laba bilood kadib, 12-kii Ogosto, UEFA ayaa u doortay inuu garsooro UEFA Super Cup-ka 2026 ee Salzburg, PSG iyo Aston Villa.\n\nCali Xaaji Warsame wuxuu leeyahay: xirfadda iyo daacadnimadu way ka xoog badan yihiin xannibaad kasta." + SO_END},
 {"kicker": "\"Qashin\" · Tirada iyo jawaabta Soomaalida",
  "title": "Erey aflagaado ah iyo jawaab kaftan iyo xog ku dhisan",
  "blocks": [
   {"stats": [["~260K", "qof oo asalkoodu Soomaali yahay oo Maraykanka ku nool"], ["90%+", "waa muwaadiniin Maraykan ah"], ["$8B+", "dhaqdhaqaaq dhaqaale gobolka (Bruce Corrie)"]]},
   {"table": {"head": ["Tirada", "Xogta", "Macnaha"], "colors": ["navy", "blue", "green"], "rows": [
     ["61K–107K", "Soomaalida Minnesota", "84,000 ayaa ku nool Twin Cities"],
     ["58%", "Minnesota: ku dhashay Maraykanka", "Jiil Maraykan ku koray"],
     ["87%", "Kuwa dibadda ku dhashay oo jinsiyad qaatay", "Heerka ugu sarreeya qowmiyadaha"],
     ["$500M / $67M", "Dakhli qoys sannadle / canshuur", "Wax-ku-biirin dhaqaale oo cad"]]}},
   {"quote": "Haddii lagu sheego waa la is-sheelaa, haddiise lagu sheelo waa la is-sheegaa.", "who": "Maahmaah Soomaaliyeed oo qoraagu xusay"},
   {"chips": ["1 Luulyo 2026: 66 sano midnimo", "London: Oxford Street, Peckham, Camden, Woolwich", "Minneapolis, Toronto, Stockholm, Nairobi", "Birmingham: calanka oo la taagay"]},
   {"note": "Qurba-joogtu waxay kale oo dhiseen xarumo ganacsi oo caan ah, sida Karmel-ka Minneapolis iyo Columbus."}],
  "caption": "🗣️ Madaxweyne Trump wuxuu Soomaalida Minnesota iyo Maraykanka ku tilmaamay \"qashin\" oo aan dalka waxba ku darsan. Xogtu se waxay sheegaysaa: ku dhawaad 260,000 qof oo Soomaali ah ayaa Maraykanka ku nool, in ka badan 90% waa muwaadiniin, 87% kuwa dibadda ku dhashayna jinsiyadda ayay qaateen.\n\nDhaqaale-yaqaan Bruce Corrie wuxuu ku qiyaasay $500 milyan oo dakhli qoys sannadle ah, $67 milyan oo canshuur ah iyo dhaqdhaqaaq dhaqaale oo ka badan $8 bilyan. Soomaalidu waxay caydii uga jawaabeen kaftan iyo faan baraha bulshada.\n\n1-da Luulyo 2026, 66 sano kadib midnimadii, qurba-joogtu waxay calanka ka taageen London, Birmingham, Minneapolis, Toronto, Stockholm iyo Nairobi." + SO_END},
 {"kicker": "Dhallinyarada · Talooyin · Gunaanad",
  "title": "Jiilka cusub: aqlabiyadda dalka iyo rajada mustaqbalka",
  "blocks": [
   {"stats": [["16", "sano: celceliska da'da dhexe ee Soomaalida"], ["70%", "Soomaalida da'doodu way ka yar tahay 30 sano"], ["35+", "sano (1991–2026) oo aan dowlad casri ah lagu heshiin"]]},
   {"chips": ["Siyaasad jahwareersan iyo khilaaf joogto ah", "Hay'ado daciif ah iyo musuqmaasuq baahsan", "Qabyaalad iyo ku-tiirsanaanta gargaarka", "Ciidan qaran oo aan dhismin"]},
   {"h2": "Shanta talo ee qoraaga"},
   {"cards": [
     ["Doorasho la isku halleyn karo", "Awoodda oo si nabad ah ugu wareegta sanduuqa codbixinta."],
     ["Ciidan qaran oo midaysan", "Xirfad leh, aan qabiil ku dhisnayn, kana dhisan qorshaha amniga qaranka."],
     ["La dagaal musuqmaasuqa", "Hantidhawr madax-bannaan si kheyraadku u gaaro dugsiyada iyo cisbitaallada."],
     ["Hay'ado daah-furan", "Isla-xisaabtan dowladda dhexe iyo maamul-goboleedyada."]]},
   {"card": ["Qurba-joogta oo laga qayb geliyo", "Ma aha xawaalad keliya: maalgashi, xirfado, siyaasad iyo adeeg bulsho."], "n": 5},
   {"author": AB_SO}],
  "caption": "🌱 Soomaaliya waa mid ka mid ah waddamada ugu dhallinyarsan adduunka: celceliska da'da dhexe waa 16 sano, 70% Soomaalidana waxay ka yar yihiin 30 sano. Laakiin muddo ka badan 35 sano (1991–2026) siyaasiyiintu kuma heshiin dowlad casri ah.\n\nCali Xaaji Warsame wuxuu soo jeedinayaa shan talo: doorasho la isku halleyn karo, ciidan qaran oo midaysan, la dagaallanka musuqmaasuqa, hay'ado daah-furan oo isla-xisaabtan leh, iyo in qurba-joogta laga qayb geliyo dib-u-dhiska.\n\nHaddii sidaas la yeelo, firimbiga Salzburg iyo calanka Oxford Street waxay noqon doonaan calaamadihii ugu horreeyey ee rajada jiilka cusub." + SO_END}]}

# ======================= B: English =======================
xb = {"issue": "Issue 18 · Sept 2026", "short": "Politics · Ali Haji Warsame", "url": UB, "pages": [
 {"kicker": "Politics · Referee Omar Artan",
  "title": "The Salzburg whistle: the referee the US turned away",
  "blocks": [
   {"stats": [["34", "the age of referee Omar Abdulkadir Artan"], ["~11", "hours of questioning at Miami airport"], ["~40", "countries on the Trump travel-ban list"]]},
   {"timeline": [
     ["June", "Miami: diplomatic passport, valid visa", "Picked for the 2026 FIFA World Cup, the first Somali ever; sent back to Istanbul over a \"security concern\", an unproven claim he firmly denied.", True],
     ["FIFA", "Left it to the host country", "FIFA did little, saying entry decisions belong to the host nation."],
     ["Mogadishu", "A national hero's welcome", "Thousands filled the airport and stadium; over 2 million Somalis abroad used his photo online."],
     ["12 Aug", "UEFA Super Cup 2026, Salzburg", "PSG v Aston Villa: the first referee born outside Europe to take charge of the match."]]},
   {"quote": "This is my World Cup.", "who": "Omar Artan, the message he wrote on the match ball"},
   {"chips": ["Earlier: CAF Referee of the Year", "Ten years of work to reach this level", "Backed by the whole of Africa"]},
   {"note": "Somalia is mostly known abroad for civil war; Artan's return became a moment of national pride, shared across world media."}],
  "caption": "Turned back at Miami after 11 hours of questioning, Somali referee Omar Artan missed the 2026 World Cup. Two months later UEFA gave him the Super Cup final in Salzburg. Ali Haji Warsame on what it says about Somalis.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "\"Garbage\" · The numbers and the reply",
  "title": "An insult, and a reply built on humour and facts",
  "blocks": [
   {"stats": [["~260K", "people of Somali origin living in the US"], ["90%+", "of them are US citizens"], ["$8B+", "in economic activity in the state (Bruce Corrie)"]]},
   {"table": {"head": ["Figure", "What it measures", "Meaning"], "colors": ["navy", "blue", "green"], "rows": [
     ["61K–107K", "Somalis in Minnesota", "84,000 live in the Twin Cities"],
     ["58%", "Minnesota Somalis born in the US", "An American-raised generation"],
     ["87%", "Foreign-born who naturalised", "Highest rate of any group"],
     ["$500M / $67M", "Yearly household income / taxes", "A clear economic contribution"]]}},
   {"quote": "If you are spoken of, you take care; if you are mocked, you speak up.", "who": "Somali proverb cited by the author (paraphrased)"},
   {"chips": ["1 July 2026: 66 years of union", "London: Oxford Street, Peckham, Camden, Woolwich", "Minneapolis, Toronto, Stockholm, Nairobi", "Birmingham: the flag raised downtown"]},
   {"note": "Diaspora Somalis also built major business hubs, such as the Karmel centres in Minneapolis and Columbus."}],
  "caption": "Trump called Somalis \"garbage\". The data: about 260,000 Somali Americans, over 90% citizens, $500M in yearly household income, $8B+ in activity. Somalis replied with humour, and on 1 July flew the flag worldwide.\n\nFull article in the first reply 👇\n\n#MaragMagazine"},
 {"kicker": "Youth · Recommendations · Conclusion",
  "title": "The new generation: Somalia's majority and its hope",
  "blocks": [
   {"stats": [["16", "years: the median age of Somalis"], ["70%", "of Somalis are under 30"], ["35+", "years (1991–2026) without agreeing a modern state"]]},
   {"chips": ["Confused politics and constant disputes", "Weak institutions, widespread corruption", "Clannism and dependence on aid", "No unified national army"]},
   {"h2": "The author's five recommendations"},
   {"cards": [
     ["Credible elections", "Power handed over peacefully through the ballot box."],
     ["A unified national army", "Professional, not clan-based, built on the national security architecture."],
     ["Fight corruption", "An independent auditor so resources reach schools and hospitals."],
     ["Transparent institutions", "Accountability for the federal and state governments."]]},
   {"card": ["Involve the diaspora", "Not only remittances: investment, skills, politics and public service."], "n": 5},
   {"author": AB_EN}],
  "caption": "With a median age of 16 and 70% under 30, Somalia's youth are its majority. Ali Haji Warsame urges credible elections, a unified army, a war on corruption, accountable institutions and a real role for the diaspora.\n\nFull article in the first reply 👇\n\n#MaragMagazine"}]}

for path, cfg in [("fb-big/a", fa), ("x-big/a", xa), ("fb-big/b", fb), ("x-big/b", xb)]:
    os.makedirs(f"{D}/{path}", exist_ok=True)
    json.dump(cfg, open(f"{D}/{path}/big.json", "w"), ensure_ascii=False, indent=1)
for c in (xa, xb):
    for p in c["pages"]: print(len(p["caption"]))
