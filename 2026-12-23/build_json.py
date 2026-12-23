import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/buugga-heshiis-doon-raadinta-nabadda-iyo-awoodda-midnimada-bulshada"
UB = "https://maragmagazine.so/dr-cumar-cismaan-raabi-1988-kii-iyo-digniintii-damaca-itoobiya-ee-badda"
SO_END_A = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka19aad"
SO_END_B = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka18aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"
AUTH_SO = {"initials": "MC", "name": "Muxyadiin Xuseen Ciid", "bio": "Qoraa iyo abwaan ku nool London, Agaasimaha Ciid Publishing; qoraaga Godob iyo Geeri, Qori Ismaris iyo Xasuustii Habeenkii Madoobaa."}
AUTH_EN = {"initials": "MC", "name": "Muxyadiin Xuseen Ciid", "bio": "Somali writer and poet in London, director of Ciid Publishing; author of Godob iyo Geeri, Qori Ismaris and Xasuustii Habeenkii Madoobaa."}

# ======================= A: Somali =======================
fa = {"issue": "Caddadka 19aad · Oct 2026", "short": "Bulsho · Muxyadiin Xuseen Ciid", "url": UA, "pages": [
 {"kicker": "Bulsho · Dib-u-eegis buug",
  "title": "Heshiis-doon: nabaddu ma aha maqnaanshaha dagaalka oo keliya",
  "blocks": [
   {"stats": [["1", "buug suugaaneed oo colaadda, cabsida iyo nabadda falanqeeya"],
              ["2", "eey oo astaan u ah hubka: Miciya Weyne iyo Qaylo Weyne"],
              ["1", "jirid oo laamo badan haysa: sarbeebta midnimada bulshada"]]},
   {"h2": "Waa maxay farriinta buugga?"},
   {"cards": [["Nabad waa dan wadaag", "Ma jiri karto iyadoo qayb bulshada ka mid ahi cabsi, dulmi ama amni-darro ku nooshahay."],
              ["Kala-duwanaanshaha", "Ma dhalo colaad: diimo iyo aragtiyo kala duwan way wada noolaan karaan."],
              ["Heshiis ≠ isku-mid", "Heshiisku waa awoodda lagu wada noolaado iyadoo la kala duwan yahay."],
              ["Hab suugaaneed", "Sheeko, jilayaal, safarro, wada-hadallo iyo sarbeebo ayuu ku dhisan yahay."]]},
   {"h2": "Sheekada Cirfiid iyo Ciil-qabe"},
   {"timeline": [
     ["1", "Cirfiid wuxuu helaa Miciya Weyne", "Awood uu isaga iyo beeshiisu isku difaacaan."],
     ["2", "Dhinaca kale wuxuu helaa Qaylo Weyne", "Awood la mid ah oo uu u arko difaac."],
     ["3", "Cabsidaa korodha, amnigu ma yimaado", "Amni ku dhisan cabsida deriska ma dhalo nabad waarta.", True]]}],
  "caption": "📖 Heshiis-doon, buugga qoraaga Warsame Axmed Camalle, waa sheeko suugaaneed oo falanqaysa colaadda, kala-qaybsanaanta, cabsida iyo waddada nabad waarta. Muxyadiin Xuseen Ciid oo buugga dhowr jeer akhriyey ayaa nuxurkiisa inala wadaagaya.\n\nFarriinta ugu horreysa: nabaddu ma aha maqnaanshaha dagaalka oo keliya; waa dan la wada leeyahay. Kala-duwanaanshuhu colaad ma dhalo, heshiiskuna ma aha isku-mid-noqosho.\n\nSheekada Cirfiid iyo eeyaha Miciya Weyne iyo Qaylo Weyne, oo astaan u ah hubka, waxay muujinaysaa in marka dhinac walba awood helo, cabsidu korodho, amnigiina uusan iman." + SO_END_A},
 {"kicker": "Doodda buugga · Xusuus iyo midnimo",
  "title": "Nabad ma la wadaagi karaa, markay qaybsan tahay?",
  "blocks": [
   {"vs": {"left": {"label": "Amni ku dhisan cabsi", "color": "red", "points": ["Hub iyo cabsi-gelin deriska", "Dhinaca kale isna awood buu raadiyaa", "Amni-darro ka weyn tii hore"]},
           "right": {"label": "Nabad wadaag ah", "color": "green", "points": ["Xaalad bulsheed oo wadajir ah", "Aqoonsiga xanuunka labada dhinac", "Masuuliyadda dhinac walba"]}}},
   {"h2": "Afarta fikradood ee ugu muhiimsan"},
   {"cards": [["Silsiladda aargoosiga", "Dhinac walba wuxuu xasuustaa dhibkii loo geystay, wuxuuna illoobaa kii uu geystay."],
              ["Awoodda Midnimada Bulshada", "Dadkii kala cabsanayey way isku soo dhowaadaan; cabsidu waa daciiftaa."],
              ["Geeddi Dheere iyo \"annaga\"", "Dadka dhimanaya waa dadkeenna; \"annaga\" waa bulshada oo dhan, ma aha beel."],
              ["Sarbeebta geedka", "Laamo, caleemo iyo miro kala duwan, balse hal jirid oo la wadaago."]]},
   {"quote": "Diyaaraduhu eeyo iyo hub bey noo keenayaan, balse nabad nooma keenayaan.", "who": "Heshiis-doon · Warsame Axmed Camalle"},
   {"note": "Qoraagu masuuliyadda oo dhan dibadda ma saarayo: waxaa jira dad gudaha ah oo colaadda huriya kana faa'iidaysta."}],
  "caption": "⚖️ Su'aasha furaha u ah buugga: nabad ma la wadaagi karaa markay qaybsan tahay? Waxa adiga amni kuu ah haddii uu kan kale u yahay hanjabaad, isna awood buu raadiyaa, labadiinuna waxaad ku dambaysaan amni-darro ka weyn tii hore.\n\nBuuggu wuxuu taabanayaa xusuusta aargoosiga: dhinac walba dhibkii loo geystay ayuu xasuustaa, kii uu geystayse wuu illoobaa. Heshiis dhab ahi wuxuu u baahan yahay aqoonsiga xanuunka labada dhinac.\n\nMarka dadku ogaadaan in khasaaraha ay wadaagaan ka weyn yahay waxa kala qaybinaya, waxaa dhalata \"Awoodda Midnimada Bulshada\". Geeddi Dheere wuxuu \"annaga\" ka saarayaa xayndaabka beelaha." + SO_END_A},
 {"kicker": "Qiimeyn · Dal-dhis · Gunaanad",
  "title": "Maxay Soomaalidu ka baran kartaa Heshiis-doon?",
  "blocks": [
   {"table": {"head": ["Dhinac", "Qiimaha buugga", "Dhaliil / xad"], "colors": ["navy", "green", "red"], "rows": [
     ["Habka", "Fikrado culus oo lagu sharraxay sheeko iyo sawir fudud", "Ma aha daraasad tiro-koob iyo tixraacyo leh"],
     ["Codka", "Akhristaha wuxuu ka dhigayaa qayb ka mid ah doodda", "Khudbadaha qaar waa qoraaga oo toos u hadlaya"],
     ["Dal-dhis", "Wuxuu dhigaa saldhigga: dan, dal iyo mustaqbal wadaag", "Caddaalad, sharci iyo hay'ado si faahfaahsan uma falanqeeyo"]]}},
   {"card": ["Dal laguma dhiso hay'ado oo keliya", "Dowlad, dastuur iyo ciidan waa lagama maarmaan, balse waxaa loo baahan yahay bulsho \"annaga\" ka dhigta wax ka ballaaran qabiil ama koox."], "n": "!"},
   {"quote": "Waxaan helnay raadkii nabaddee… raadinta nabadda yaanan ka daalin.", "who": "Geeddi Dheere · Heshiis-doon"},
   {"questions": ["Maxaynu jiilka naga dambeeya dhaxal uga tagaynaa: colaad mise nabad?", "Sidee loo jebiyaa silsiladda aargoosiga ee jiilba jiil loo gudbiyo?"]},
   {"author": AUTH_SO}],
  "caption": "🌱 Muxyadiin Xuseen Ciid wuxuu buugga ku ammaanayaa inuu fikrado culus sida hub-uruursiga, faragelinta dibadda iyo dib-u-heshiisiinta ku sharraxo sheeko qof kasta fahmi karo. Haddana wuxuu xusayaa in midnimada iyo rabitaanka nabaddu ay bilow yihiin: dal-dhis dhab ahi wuxuu u baahan yahay caddaalad, sharci, hay'ado la isku halleyn karo iyo isla-xisaabtan.\n\nGunaanadku: hubku cabsi buu keenaa, kalsooni ma abuuro. Colaadda jiilba jiil ayaa loo gudbiyaa, jiil go'aansadayse silsiladdeeda wuu jebin karaa. Nabaddu ma aha hadiyad meel kale laga sugayo; waa masuuliyad bulshadu wada leedahay.\n\nMahad gaar ah ayuu u jeedinayaa qoraaga buugga, Warsame Axmed Camalle." + SO_END_A},
]}

# ======================= B: Somali =======================
fb = {"issue": "Caddadka 18aad · Sept 2026", "short": "Siyaasad · Muxyadiin Xuseen Ciid", "url": UB, "pages": [
 {"kicker": "Siyaasad · Juqraafi-siyaasadeed",
  "title": "Dr. Cumar Cismaan Raabi: digniintii 1988 ee badda",
  "blocks": [
   {"stats": [["1988", "sannadka la daabacay buugga L'État et le Pan-Somalisme"],
              ["186–191", "bogagga uu Raabi kaga hadlay \"mashruuca Abyssinia\""],
              ["187", "bogga uu ku qoray in hamigu yahay awood baddeed"]]},
   {"h2": "Doodda Raabi oo qodobbo ah"},
   {"cards": [["Dhulka gudaha", "Qabsashadiisu ma ahayn yoolka ugu dambeeya, ee waa marxalad loo maro awood goboleed."],
              ["Ka gudubka buuraleyda", "Damac saamayn iyo awood ka ballaaran halkii taariikh ahaan saldhigga u ahayd."],
              ["Dhul iyo bad", "Loollanka dhulku kama go'na loollanka marin-biyoodka iyo xeebaha."],
              ["Taageero shisheeye", "Awoodda gobolka marar badan waxay ka faa'iidaysatay kaalmo dibadeed."]]},
   {"h2": "Xilligii uu wax qoray"},
   {"timeline": [
     ["77–78", "Dagaalkii Soomaaliya iyo Itoobiya", "Soofiyeetka iyo Kuuba ayaa taageero siiyay Itoobiya."],
     ["1988", "Buugga Raabi oo soo baxa", "Gobolku wuxuu ku jiray loollankii Dagaalkii Qaboobaa."],
     ["Maanta", "Doodda marin-badeedka", "Dekedo, Badda Cas iyo Gacanka Cadmeed ayaa mar kale miiska saaran.", True]]}],
  "caption": "🌊 Doodda maanta ee Itoobiya, marin-badeedka iyo dekedaha Badda Cas iyo Gacanka Cadmeed ma aha mid cusub. Dr. Cumar Cismaan Raabi ayaa 1988 buuggiisa L'État et le Pan-Somalisme kaga hadlay waxa uu ugu yeeray \"mashruuca Abyssinia\".\n\nBogagga 186–191 wuxuu ku dooday in qabsashada dhulka gudaha aysan ahayn yoolka ugu dambeeya, balse ay tahay marxalad loo maro awood goboleed, iyo in loollanka dhulku uusan ka go'nayn loollanka xeebaha iyo marin-biyoodka.\n\nMuxyadiin Xuseen Ciid ayaa dib u akhrinaya qoraalkaas, kaas oo la qoray tobaneeyo sano kadib dagaalkii 1977–78 iyo xilligii Dagaalkii Qaboobaa." + SO_END_B},
 {"kicker": "Bogga 187 · Badda Cas · Soomaaliya",
  "title": "Quwad qaaradeed, muddada fogna quwad baddeed",
  "blocks": [
   {"quote": "Hamiga aan la sheegin: inay noqoto quwad qaaradeed, muddada fogna quwad baddeed.", "who": "Dr. Cumar Cismaan Raabi, bogga 187 (macne ahaan)"},
   {"h2": "Badda Cas: ka weyn marin ganacsi"},
   {"cards": [["Bariga Afrika", "Isbeddelka awoodda Geeska wuxuu saamayn ku yeelan karaa gobolka oo dhan."],
              ["Dunida Carabta iyo Bariga Dhexe", "Marinnadu waxay isku xiraan qaarado, suuqyo iyo dano amni."]]},
   {"h2": "Taariikhda uu Raabi ku xoojiyay doodda"},
   {"chips": ["Xiriirkii Itoobiya iyo Constantinople", "Faragelintii Bortuqiiska", "Xilligii gumaysiga Yurub", "Taageeradii Soofiyeetka iyo Kuuba 1977–78"]},
   {"h2": "Soomaaliya bartamaha falanqaynta (bogga 191)"},
   {"table": {"head": ["Arrinta", "Sida Raabi u arkay", "Macnaha Soomaaliya"], "colors": ["navy", "blue", "red"], "rows": [
     ["Murannada dhulka", "Itoobiya waxay Soomaaliya u aragtay cadowgeeda ugu weyn", "Xuduud iyo dhul la isku haysto"],
     ["Xeebaha", "Meesha Soomaaliya kaga taallo xeebaha gobolka", "Amni, madax-bannaani iyo miisaan istaraatiiji"]]}}],
  "caption": "⚓ Bogga 187, Raabi wuxuu qoray in hamiga Itoobiya aan la sheegin uusan ku ekayn inay noqoto quwad qaaradeed, balse muddada fog ay raadin doonto awood baddeed.\n\nRaabi Badda Cas uma arkin marin ganacsi oo keliya: isbeddelka awoodda Geeska wuxuu saameyn karaa Bariga Afrika, dunida Carabta iyo Bariga Dhexe. Doodda wuxuu ku xoojiyay taariikhda: Constantinople, Bortuqiiska, gumaysiga Yurub iyo taageeradii Soofiyeetka iyo Kuuba 1977–78.\n\nBogga 191 wuxuu Soomaaliya dhigay bartamaha: murannada dhulka iyo xeebaha ayaa ka dhigaya Gacanka Cadmeed qayb ka mid ah amniga iyo madax-bannaanida." + SO_END_B},
 {"kicker": "Maanta · Su'aalaha · Gunaanad",
  "title": "Baahi marin-badeed mise damac dhuleed?",
  "blocks": [
   {"vs": {"left": {"label": "Dal aan bad lahayn", "color": "blue", "points": ["Si sharci ah buu u raadin karaa marin ganacsi", "Heshiisyo dekadeed", "Isku xidh dhaqaale"]},
           "right": {"label": "Dal xeeb leh", "color": "green", "points": ["Xaq u leh ilaalinta madax-bannaanida", "Go'aanka dhulkiisa iyo biyihiisa", "Tallaabo kasta caddayn gaar ah"]}}},
   {"chips": ["Xeebtu waa marin ganacsi", "Dekeddu waa xarun dhaqaale", "Marin-biyoodku waa awood siyaasadeed"]},
   {"quote": "Dhulku wuxuu ahaa marxalad; baddu waxay ahayd halka uu hamigu ku dambayn lahaa.", "who": "Soo koobidda qoraaga ee aragtida Raabi (ma aha xigasho toos ah)"},
   {"questions": ["Sidee dawlad weyn oo aan bad lahayn u wajahdaa baahida marin-badeed?", "Goorma ayay baahi dhaqaale isu beddeshaa arrin amni?"]},
   {"card": ["Turjumaadda: Maxamed Cabdi Caynab", "Buugga wuxuu u turjumay Ingiriisi, isagoo fikirka Raabi u furay jiil cusub iyo akhristayaal caalami ah."], "n": "✓"},
   {"author": AUTH_SO}],
  "caption": "🧭 Qoraagu wuxuu ka digayaa in \"baahi marin-badeed\" iyo \"damac dhuleed\" si otomaatig ah la isugu mid dhigo. Dal aan bad lahayn wuxuu si sharci ah u raadin karaa marin ganacsi iyo heshiisyo dekadeed; dalka xeebta leh wuxuu xaq u leeyahay inuu ilaashado madax-bannaanidiisa. Heshiis kasta iyo tallaabo kasta waa in caddayntooda gaarka ah lagu qiimeeyo.\n\nQiimaha buuggu waa inuu akhristaha ku khasbo inuu taariikhda iyo juqraafiga isku mar eego, si loo fahmo sababta xeebaha, dekedaha iyo madax-bannaanidu u yihiin arrimo xasaasi ah.\n\nMahad gaar ah: Maxamed Cabdi Caynab oo buugga u turjumay Ingiriisi." + SO_END_B},
]}

# ======================= A: English =======================
xa = {"issue": "Issue 19 · Oct 2026", "short": "Society · Muxyadiin Xuseen Ciid", "url": UA, "pages": [
 {"kicker": "Society · Book review",
  "title": "Heshiis-doon: peace is more than the absence of war",
  "blocks": [
   {"stats": [["1", "literary book on conflict, fear and the road to lasting peace"],
              ["2", "dogs that stand for weapons: Miciya Weyne and Qaylo Weyne"],
              ["1", "trunk with many branches: the book's image of a united society"]]},
   {"h2": "What is the book's message?"},
   {"cards": [["Peace is shared", "It cannot exist while part of society lives in fear, injustice or insecurity."],
              ["Difference", "Does not have to mean conflict: different faiths and views can live together."],
              ["Agreement ≠ sameness", "Agreement is the ability to live together while staying different."],
              ["A literary method", "Built on story, characters, journeys, dialogue and metaphor."]]},
   {"h2": "The story of Cirfiid and Ciil-qabe"},
   {"timeline": [
     ["1", "Cirfiid gets Miciya Weyne", "A force he and his clan can defend themselves with."],
     ["2", "The other side gets Qaylo Weyne", "An equal force that it, too, sees as defence."],
     ["3", "Fear grows, security never comes", "Security built on a neighbour's fear cannot bring lasting peace.", True]]}],
  "caption": "Heshiis-doon, by Warsame Axmed Camalle, is a literary work about conflict, fear and lasting peace. Its message: peace is shared, difference need not mean war, and arming against your neighbour only multiplies fear." + EN_END},
 {"kicker": "The argument · Memory and unity",
  "title": "Can peace be shared when it is divided?",
  "blocks": [
   {"vs": {"left": {"label": "Security through fear", "color": "red", "points": ["Weapons and threats against neighbours", "The other side arms in turn", "Worse insecurity than before"]},
           "right": {"label": "Shared peace", "color": "green", "points": ["A condition society holds together", "Recognising both sides' pain", "Each side owns its share"]}}},
   {"h2": "Four key ideas"},
   {"cards": [["The cycle of revenge", "Each side remembers the harm done to it and forgets the harm it did."],
              ["The power of social unity", "People who feared each other draw together, and fear loses its grip."],
              ["Geeddi Dheere and \"we\"", "The dead are our people; \"we\" means the whole society, not one clan."],
              ["The tree metaphor", "Different branches, leaves and fruit, but one shared trunk."]]},
   {"quote": "The planes bring us dogs and weapons, but they do not bring us peace.", "who": "Heshiis-doon · Warsame Axmed Camalle"},
   {"note": "The author does not blame outsiders alone: insiders also fuel conflict and profit from division."}],
  "caption": "Can peace be shared when it is divided? Heshiis-doon shows how each side remembers only its own wounds, and how unity grows once people see their shared losses outweigh what divides them." + EN_END},
 {"kicker": "Assessment · Nation-building · Conclusion",
  "title": "What can Somalis learn from Heshiis-doon?",
  "blocks": [
   {"table": {"head": ["Aspect", "Strength", "Limit"], "colors": ["navy", "green", "red"], "rows": [
     ["Method", "Heavy ideas made clear through story and simple images", "Not a study built on data and references"],
     ["Voice", "Makes the reader part of the debate", "Some speeches feel like the author talking directly"],
     ["Nation-building", "Lays the base: a shared interest, country and future", "Justice, law and institutions are not explored in detail"]]}},
   {"card": ["A nation is not built by institutions alone", "A state, constitution and army are needed, but so is a society whose \"we\" is wider than a clan or group."], "n": "!"},
   {"quote": "We have found the trail of peace… let us not tire of seeking peace.", "who": "Geeddi Dheere · Heshiis-doon"},
   {"questions": ["What will we leave the next generation: conflict or peace?", "How can the cycle of inherited revenge be broken?"]},
   {"author": AUTH_EN}],
  "caption": "Weapons bring fear, not trust. Muxyadiin Xuseen Ciid praises Heshiis-doon's clarity but notes that real nation-building also needs justice, law and institutions. Peace is a shared duty, not a gift from abroad." + EN_END},
]}

# ======================= B: English =======================
xb = {"issue": "Issue 18 · Sep 2026", "short": "Politics · Muxyadiin Xuseen Ciid", "url": UB, "pages": [
 {"kicker": "Politics · Geopolitics",
  "title": "Dr Cumar Cismaan Raabi: the 1988 warning about the sea",
  "blocks": [
   {"stats": [["1988", "the year L'État et le Pan-Somalisme was published"],
              ["186–191", "the pages on what Raabi called the \"Abyssinia project\""],
              ["187", "the page naming a long-term maritime ambition"]]},
   {"h2": "Raabi's argument, point by point"},
   {"cards": [["Inland territory", "Taking it was not the final goal, but a stage towards wider regional power."],
              ["Beyond the highlands", "An ambition for influence well beyond the historic highland base."],
              ["Land and sea", "The contest for land cannot be separated from the contest for coasts."],
              ["Outside backing", "Regional power has often drawn on foreign help or intervention."]]},
   {"h2": "When he was writing"},
   {"timeline": [
     ["77–78", "The Somali–Ethiopian war", "The Soviet Union and Cuba backed Ethiopia."],
     ["1988", "Raabi's book appears", "The region was caught up in Cold War rivalry."],
     ["Today", "The sea-access debate", "Ports, the Red Sea and the Gulf of Aden are back on the table.", True]]}],
  "caption": "Today's debate over Ethiopia, sea access and Red Sea ports is not new. In 1988 Dr Cumar Cismaan Raabi argued that inland territory was only a stage, and that the real contest was for coasts." + EN_END},
 {"kicker": "Page 187 · The Red Sea · Somalia",
  "title": "A continental power, and in the long term a maritime one",
  "blocks": [
   {"quote": "Abyssinia's unspoken ambition is not only to establish itself as a continental power but, in the long term, as a maritime one as well.", "who": "Dr Cumar Cismaan Raabi, page 187"},
   {"h2": "The Red Sea: more than a trade route"},
   {"cards": [["East Africa", "A shift in power in the Horn could affect the whole region."],
              ["The Arab world and Middle East", "These waters link continents, markets and security interests."]]},
   {"h2": "The history Raabi drew on"},
   {"chips": ["Ethiopia's ties with Constantinople", "Portuguese intervention", "The era of European colonialism", "Soviet and Cuban support in 1977–78"]},
   {"h2": "Somalia at the centre (page 191)"},
   {"table": {"head": ["Issue", "Raabi's reading", "What it means"], "colors": ["navy", "blue", "red"], "rows": [
     ["Territorial disputes", "Ethiopia saw the Somali Republic as its main rival", "Contested borders and land"],
     ["The coastline", "Somalia's place on the region's coasts", "Security, sovereignty and strategic weight"]]}}],
  "caption": "\"Not only a continental power but, in the long term, a maritime one.\" Raabi saw the Red Sea as more than trade: it connects East Africa, the Arab world and the Middle East, with Somalia's coast at the centre." + EN_END},
 {"kicker": "Today · Questions · Conclusion",
  "title": "Need for sea access, or territorial ambition?",
  "blocks": [
   {"vs": {"left": {"label": "A landlocked state", "color": "blue", "points": ["May lawfully seek trade routes", "Port agreements", "Economic links"]},
           "right": {"label": "A coastal state", "color": "green", "points": ["Has the right to guard its sovereignty", "Decides over its land and waters", "Judge each step on its own evidence"]}}},
   {"chips": ["A coast is a trade route", "A port is an economic hub", "A sea lane is political power"]},
   {"quote": "The land was a stage; the sea was where the ambition would end.", "who": "The author's summary of Raabi's view (not a direct quote)"},
   {"questions": ["How does a large landlocked state meet its need for sea access?", "When does an economic need become a security issue?"]},
   {"card": ["The book's value today", "It makes the reader see history and geography together: wars, borders, foreign powers and sea lanes."], "n": "!"},
   {"card": ["Translation: Maxamed Cabdi Caynab", "He translated the book into English, opening Raabi's thought to a new generation and to readers worldwide."], "n": "✓"},
   {"author": AUTH_EN}],
  "caption": "Need for sea access is not the same as territorial ambition, the author warns: every deal and step must be judged on its own evidence. Credit to Maxamed Cabdi Caynab for translating Raabi's book into English." + EN_END},
]}

for obj, sub in [(fa, "fb-big/a"), (fb, "fb-big/b"), (xa, "x-big/a"), (xb, "x-big/b")]:
    os.makedirs(os.path.join(D, sub), exist_ok=True)
    json.dump(obj, open(os.path.join(D, sub, "big.json"), "w"), ensure_ascii=False, indent=1)
    for p in obj["pages"]:
        c = p["caption"]
        if sub.startswith("x"):
            print(sub, len(c)); assert len(c) <= 270, sub
        assert "http" not in c and "maragmagazine" not in c and "link" not in c.lower(), sub
