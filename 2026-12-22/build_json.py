import json, os
D = os.path.dirname(os.path.abspath(__file__))
UA = "https://maragmagazine.so/soomaaliya-iyo-dunida-quwadaha-badan-qiimeynta-isbahaysiyada-sii-beddelmaya"
UB = "https://maragmagazine.so/taxana-diin-iyo-dawlad-calmaaniyadda-iyo-shareecada-qaybtii-6-aad"
SO_END = "\n\nMaqaalka oo dhamaystiran ka eeg faallada koowaad 👇\n\n#MajaladdaMarag #Caddadka19aad"
EN_END = "\n\nFull article in the first reply 👇\n\n#MaragMagazine"

# ======================= A: Somali =======================
fa = {"issue": "Caddadka 19aad · Oct 2026", "short": "Siyaasadda dibadda · Cabdiraxmaan Muxumed Cabdi", "url": UA, "pages": [
 {"kicker": "Siyaasad · Geeska Afrika",
  "title": "Soomaaliya iyo dunida quwadaha badan: fursad mise khatar?",
  "blocks": [
   {"stats": [["10", "dal iyo isbahaysi oo maqaalku xusay inay dan ku leeyihiin Soomaaliya"],
              ["2", "badood oo Soomaaliya ku teedsan: Gacanka Cadmeed iyo Badweynta Hindiya"],
              ["2026", "sannad ay xiriirrada dibadda ee Soomaaliya si degdeg ah isu beddelayaan"]]},
   {"h2": "Sidee buu nidaamka caalamku isu beddelay?"},
   {"timeline": [
     ["Hore", "Nidaam hal xarun leh", "Dagaalkii Qaboobaa kadib, Maraykanka ayaa hoggaaminayay."],
     ["Kadib", "Xarumo awood oo badan", "Kororka Shiinaha, soo noqoshada Ruushka iyo quwadaha dhexe: Turkiga, Imaaraadka, Sacuudiga iyo Hindiya."],
     ["2026", "Sannad go'aan leh", "Aqoonsiga Somaliland, heshiisyada dekedaha iyo amniga, maalgelinta caalamka iyo howlgalka militari ee Turkiga.", True]]},
   {"h2": "Quwadaha waaweyn iyo doorkooda"},
   {"cards": [["Maraykanka", "Door weyn oo amni: dagaalka Al-Shabaab iyo ISIS. Maalgelin qaar ayaa yaraatay, iskaashiga amnigase wuu socdaa."],
              ["Shiinaha", "Si cad ayuu u taageeraa midnimada Soomaaliya; dan ayuu ku leeyahay amniga Badda Cas iyo Bab-el-Mandeb."],
              ["Ruushka", "Xiriir diblomaasiyadeed ayuu kordhinayaa, inkastoo saameyntiisa tooska ahi weli xaddidan tahay."],
              ["Midowga Yurub", "Muddo dheer ayuu ahaa taageere muhiim ah oo amniga iyo maalgelinta howlgallada Afrika."]]}],
  "caption": "🌍 Dagaalkii Qaboobaa kadib, Maraykanka ayaa muddo dheer hoggaaminayay nidaamka caalamka. Maanta kororka Shiinaha, soo noqoshada Ruushka iyo quwadaha dhexe sida Turkiga, Imaaraadka, Sacuudiga iyo Hindiya ayaa dunida ka dhigay mid xarumo badan oo awood ah ku tartamaan, Geeska Afrikana si gaar ah ayuu u dareemayaa.\n\nCabdiraxmaan Muxumed Cabdi wuxuu tilmaamayaa in 2026 ay muhiimad gaar ah leedahay: aqoonsiga Somaliland, heshiisyada dekedaha iyo amniga, iyo kordhinta howlgalka militari ee Turkiga. Maraykanku wuxuu weli iskaashi amni la leeyahay Soomaaliya, Shiinuhu wuxuu taageeraa midnimada dalka, Ruushkuna diblomaasiyad ayuu kordhinayaa.\n\nSu'aasha maqaalku: isbahaysiyadan cusub sidee bay u saameynayaan madaxbannaanida iyo amniga Soomaaliya?" + SO_END},
 {"kicker": "Quwadaha gobolka · Booska Soomaaliya",
  "title": "Yaa maxay ka doonayaa Soomaaliya?",
  "blocks": [
   {"table": {"head": ["Dalka", "Danta iyo doorka", "Fursad / khatar"], "colors": ["navy", "blue", "red"], "rows": [
     ["Turkiga", "Gargaar, kadib tababar ciidan, dekedo, maalgashi, difaac iyo shidaal", "Tababar iyo maalgashi; ku-tiirsanaan haddii si xun loo maamulo"],
     ["Imaaraadka", "Dano dhaqaale: dekedda Berbera iyo marinnada ganacsiga", "Saameyn ku salaysan dekedaha"],
     ["Itoobiya", "Waxay raadinaysaa marin badeed", "Arrinta badda oo muhiimad dheeraad ah yeelatay"],
     ["Pakistan", "Iskaashi difaac: tababar iyo taageero farsamo oo badeed", "Xoojinta awoodda badda"]]}},
   {"chips": ["Sacuudiga: wuxuu taageeraa midnimada Soomaaliya", "Masar: waxay xoojisay xiriirka ay la leedahay Muqdisho"]},
   {"h2": "Juqraafiga: awood gorgortan mise goob tartan?"},
   {"vs": {"left": {"label": "Fursadda", "color": "green", "points": ["Xeeb dheer oo u dhow Bab-el-Mandeb", "Muhiimad ganacsi iyo amni badeed", "Awood gorgortan oo dalka u adeegta"]},
           "right": {"label": "Khatarta", "color": "red", "points": ["Weerarada ka dhaca Badda Cas", "Burcad-badeednimo", "Goob ay quwadaha dibaddu ku tartamaan"]}}},
   {"quote": "Tartanka quwaduhu wuxuu keenaa saaxiibbo iyo maalgelin, balse wuxuu khatar ku yahay in dalka loo adeegsado.", "who": "Cabdiraxmaan Muxumed Cabdi (macne ahaan)"}],
  "caption": "⚓ Turkigu wuxuu Soomaaliya ka bilaabay gargaar bani'aadantinimo, kadibna wuxuu u gudbay tababar ciidan, dekedo, maalgashi, iskaashi difaac, dhismaha ciidamada badda iyo raadinta shidaalka. Imaaraadku wuxuu dan weyn ku leeyahay dekedda Berbera, Itoobiya waxay raadinaysaa marin badeed, Pakistan-na iskaashi difaac ayay la leedahay Soomaaliya.\n\nSacuudiga wuxuu taageeraa midnimada Soomaaliya, Masarna waxay xoojisay xiriirka Muqdisho.\n\nSababta ugu weyn ee danahan: xeebta dheer iyo u dhowaanshaha Bab-el-Mandeb. Booskani wuxuu noqon karaa awood gorgortan, balse wuxuu dalka ka dhigi karaa goob ay quwaduhu ku tartamaan." + SO_END},
 {"kicker": "Amni, dhaqaale · Gunaanad",
  "title": "Sidee Soomaaliya u ilaalin kartaa madaxbannaanideeda?",
  "blocks": [
   {"card": ["AUSSOM: mustaqbal aan hubanti lahayn", "Howlgalkan wuxuu yimid ATMIS kadib; qorshuhu waa in ciidamada la yareeyo iyadoo Soomaaliya qaadanayso amniga. Dhibaatooyinka maalgelinta ayaa keenay khatar ah ku-tiirsanaan laba-geesood ah."], "n": "!"},
   {"chips": ["Khilaafka Somaliland: siyaasad iyo juqraafi", "Khilaafaadka federaalka iyo dowlad-goboleedyada", "Maalgelin ku xiran shuruud siyaasadeed"]},
   {"h2": "Talooyinka qoraaga"},
   {"cards": [["Istaraatiijiyad qaran", "Mudnaan siisa midnimada dhuleed, amniga badda, kobaca dhaqaalaha iyo madaxbannaanida."],
              ["Heshiisyo hufan", "Si cad u qeexa muddada, qaybinta dakhliga iyo waajibaadka dhinacyada."],
              ["Dib-u-eegis baarlamaan", "Heshiisyada khayraadka, dekedaha iyo saldhigyada oo hubin sharci madax-bannaan mara."],
              ["Awood qaran", "Xoojinta Ciidanka Xoogga Dalka, ciidamada badda iyo awoodda diblomaasiyadeed."]]},
   {"questions": ["Soomaaliya ma ku tiirsanaan kartaa hal quwad?", "Yaa hubiya heshiisyada dekedaha iyo saldhigyada?"]},
   {"author": {"initials": "CM", "name": "Cabdiraxmaan Muxumed Cabdi", "bio": "Aqoonyahan ku takhasusay Dhaqaalaha (Accounting), faalleeye iyo qoraa falanqeeya siyaasadda Soomaaliya."}}],
  "caption": "🛡️ Mustaqbalka AUSSOM, oo yimid ATMIS kadib, ayaa ah isbeddelka ugu weyn ee amniga. Haddii taageerada caalamku yaraato iyadoo ciidamada Soomaaliya aan si ku filan loo xoojin, dalku wuxuu mar kale ku tiirsanaan karaa taageero laba-geesood ah.\n\nQoraagu wuxuu ku baaqayaa siyaasad dibadeed dheellitiran oo aan hal quwad ku tiirsanayn; istaraatiijiyad qaran oo mudnaanta siisa midnimada dhuleed iyo amniga badda; heshiisyo hufan oo qeexa muddada iyo qaybinta dakhliga; iyo dib-u-eegis baarlamaan oo lagu sameeyo heshiisyada dekedaha, khayraadka iyo saldhigyada.\n\nFuruhu: awood lagu ilaaliyo danta qaranka iyo madaxbannaanida." + SO_END},
]}

# ======================= B: Somali =======================
fb = {"issue": "Caddadka 19aad · Oct 2026", "short": "Diin iyo Dawlad · Dr Mohamed Ali", "url": UB, "pages": [
 {"kicker": "Sharci · Taxanaha Diin iyo Dawlad (6)",
  "title": "Calmaaniyadda iyo Shareecada: halkee bay iska horyimaadaan?",
  "blocks": [
   {"stats": [["6aad", "qaybta taxanaha \"Diin iyo Dawlad\" ee Dr Mohamed Ali"],
              ["1aad", "Calmaaniyaddii Atatürk: tii ugu horreysay uguna saamaynta badnayd dalalka Islaamka"],
              ["14", "qarni ka hor ayaa Shareecada la dejiyey; qoraagu wuxuu leeyahay waxay ku habboon tahay waqti kasta"]]},
   {"card": ["Qaybihii hore ee taxanaha", "Asaaska calmaaniyadda iyo meesha laga soo min-guuriyey, sababaheeda, kala soocidda diinta iyo siyaasadda, iyo fashilkeeda dalalka Muslimiinta sida Turkiga."], "n": "1–5"},
   {"h2": "Laba aragti oo calmaaniyiinta dhexdooda ah"},
   {"vs": {"left": {"label": "Calmaaniyiinta qaar", "color": "blue", "points": ["Islaamka waxay u daayaan Axwaalka Shakhsiga: guur, furriin, dhaxal", "Waxay ku saleeyaan xorriyadda diinta iyo shakhsiga", "Waxay u arkaan tanaasul ay Islaamka u sameeyeen"]},
           "right": {"label": "Asalka calmaaniyadda", "color": "red", "points": ["Islaamku door kuma laha sharci-dejinta, xitaa qoyska", "Diintu waa damiirka qofka iyo masaajidka", "Laga soo min-guuriyey reer Galbeedka masiixiga"]}}},
   {"quote": "Dhinaca ay calmaaniyaddu sida ugu cad uga soo horjeeddo tacaaliimta Islaamka waa Shareecada: sharci-dejinta iyo nidaamka sharci ee Islaamka.", "who": "Dr Mohamed Ali (macne ahaan)"}],
  "caption": "📜 Qaybta 6aad ee taxanaha \"Diin iyo Dawlad\", Dr Mohamed Ali wuxuu eegayaa sida calmaaniyaddu ula dagaallantay ku dhaqanka Shareecada Islaamka, xitaa sharciga qoyska.\n\nWuxuu sharxayaa in calmaaniyiinta qaar ay Islaamka u daayaan Axwaalka Shakhsiga (guurka, furriinka iyo dhaxalka), iyagoo ku saleeya xorriyadda diinta oo u arka tanaasul ay sameeyeen. Laakiin asalka calmaaniyadda, sida uu qoraagu qabo, ma oggola in Islaamku door ku yeesho sharci-dejinta; diinta meesheedu waa damiirka qofka iyo masaajidka oo keliya, aragti laga soo min-guuriyey reer Galbeedka masiixiga.\n\nQaybahii hore waxay ka hadleen asaaska calmaaniyadda iyo fashilkeeda dalalka Muslimiinta." + SO_END},
 {"kicker": "Tusaale · Turkigii Atatürk",
  "title": "Atatürk iyo la dagaallanka Shareecada",
  "blocks": [
   {"h2": "Tallaabooyinkii Turkiga calmaaniga ahi qaaday"},
   {"chips": ["Furriinka iyo guurka afar xaas oo la mamnuucay", "Dhaxalka oo wiilasha iyo gabdhaha loo simay", "Qoraalka af-Turkiga ee xarfaha Carabiga oo la mamnuucay", "Aadaanka af-Carabiga oo la mamnuucay", "Quraanka oo af-Turki lagu qoray ama lagu turjumay", "Masaajid la xaddiday, la xiray ama loo beddelay adeegsi kale, sida Ayasofya", "Wasaaradda Awqaafta oo la baabi'iyey"]},
   {"quote": "Ma rabno sharci ay ku jiraan 'wuxuu yiri' iyo 'waxay yiraahdeen'; waxaan rabnaa sharci ku dhisan 'annagaa niri'.", "who": "Mustafa Kemal Atatürk, sida uu xusay Dr. Safar Alxawaali"},
   {"cards": [["Dr. Safar Alxawaali", "Atatürk wuxuu isku daray xeer laga soo min-guuriyey sharciga Switzerland iyo Talyaaniga, isagoo sheegtay inuu isagu dejiyey."],
              ["Shakiib Araslaan", "Dawladdu ma ahayn oo keliya mid aan diin ku dhisnayn, ee waxay ahayd mid diinta ka soo horjeedda, sida Bolshevik-ga Ruushka."],
              ["Reer Galbeedka", "Dawladahooda calmaaniga ahi ma baabi'in kaniisadaha, mana faragelin cibaadada iyo labiska wadaaddada."],
              ["Waqooyiga Afrika", "Nidaamyo qaar ayaa ku daydeen guurka iyo furriinka, ku dhowaadeenna dhaxalka, haddii aanay jirin diidmada bulshada."]]}],
  "caption": "🕌 Qoraagu wuxuu tusaale u soo qaadanayaa calmaaniyaddii Mustafa Kemal Atatürk, oo uu ku tilmaamay tii ugu horreysay uguna saamaynta badnayd dalalka Islaamka. Waxay mamnuucday furriinka iyo guurka afar xaas, waxay dhaxalka u simtay wiilasha iyo gabdhaha, waxayna mamnuucday xarfaha Carabiga iyo aadaanka af-Carabiga.\n\nWaxaa kale oo la xaddiday masaajidda, qaarna waa la xiray ama loo beddelay adeegsi kale sida Ayasofya, Wasaaradda Awqaaftana waa la baabi'iyey. Dr. Safar Alxawaali wuxuu sheegay in Atatürk uu xeer ka soo min-guuriyey Switzerland iyo Talyaaniga.\n\nShakiib Araslaan wuxuu dawladdaas ku tilmaamay mid diinta ka soo horjeedda, xitaa ka badan dawladaha reer Yurub ee masiixiga ahaa." + SO_END},
 {"kicker": "Doodda aasaasiga · Gunaanad",
  "title": "Yaa leh xaqa sharci-dejinta?",
  "blocks": [
   {"vs": {"left": {"label": "Aragtida calmaaniga", "color": "red", "points": ["Sharci-dejintu waa xuquuq bulshada u gaar ah", "Alle waa la aqoonsan karaa inuu abuure yahay, balse amarka looma aqoonsado", "Baarlamaanno xalaaleeya waxa la xarrimay, sida khamriga"]},
           "right": {"label": "Aragtida qoraaga", "color": "green", "points": ["Abuuridda iyo amarkaba Alle ayaa leh (Al-Acraaf: 54)", "Cilmiga Alle wuxuu koobaa wixii tagay, jira iyo iman doona (Yuunus: 61)", "Shareecadu waxay ku habboon tahay waqti iyo goob kasta"]}}},
   {"card": ["Gunaanadka qoraaga", "Calmaaniyiintu Shareecada waxay u arkaan cadowga koowaad, maxaa yeelay waxay fikradaha ka dhigtaa xaqiiqo la hirgelin karo, bulshadana waxay siisaa xayndaab sharciyeed oo ka ilaaliya gardarrada."], "n": "!"},
   {"quote": "Ilaahay wuxuu awoodda iyo maamulka ku joojiyaa wax aanu Qur'aanku ku joojin.", "who": "Cumar bin Al-Khaddaab"},
   {"note": "Macnaha: sharciga iyo awoodda fulintu waxay xakameeyaan qofka aanu iimaanka iyo damiirku celin."},
   {"questions": ["Sharci-dejinta, yaa xaq u leh: bulshada mise Alle?", "Maxay calmaaniyiinta qaar uga tanaasulaan sharciga qoyska oo keliya?"]},
   {"author": {"initials": "MC", "name": "Dr Mohamed Ali (Dr. Maxamed Cali Faarax)", "bio": "Aqoonyahan waxbarasho, sharci iyo maamul dadweyne; Guddoomiye Ku-xigeenka Guddiga Qaranka Tacliinta Sare (NCHE)."}}],
  "caption": "⚖️ Su'aasha aasaasiga ah ee maqaalku waa: yaa leh xaqa sharci-dejinta? Calmaaniyaddu waxay qabtaa inay tahay xuquuq bulshada u gaar ah, baarlamaannaduna ay xalaaleyn karaan waxa Alle xarrimay sida khamriga. Dr Mohamed Ali wuxuu ku doodayaa in Islaamku ku dhisan yahay in Alle leeyahay abuuridda iyo amarkaba (Al-Acraaf: 54), cilmigiisuna uu koobayo wixii tagay iyo waxa iman doona, sidaas darteedna Shareecadu ay ku habboon tahay waqti kasta.\n\nGunaanadkiisa: calmaaniyiintu Shareecada waxay u arkaan cadowga koowaad, maxaa yeelay waxay bulshada siisaa xayndaab sharciyeed oo ka ilaaliya gardarrada. Wuxuu ku soo xiray hadalka Cumar bin Al-Khaddaab ee ku saabsan awoodda iyo maamulka." + SO_END},
]}

# ======================= A: English =======================
xa = {"issue": "Issue 19 · Oct 2026", "short": "Foreign policy · Abdirahman Muhumed Abdi", "url": UA, "pages": [
 {"kicker": "Politics · The Horn of Africa",
  "title": "Somalia in a multipolar world: opportunity or risk?",
  "blocks": [
   {"stats": [["10", "countries and blocs the article names as having interests in Somalia"],
              ["2", "waters on Somalia's coast: the Gulf of Aden and the Indian Ocean"],
              ["2026", "a year of fast-changing foreign relations for Somalia"]]},
   {"h2": "How has the world order changed?"},
   {"timeline": [
     ["Before", "A single centre of power", "After the Cold War, the order was long seen as US-led."],
     ["Then", "Many centres of power", "China's rise, Russia's return and middle powers: Turkey, the UAE, Saudi Arabia and India."],
     ["2026", "A decisive year", "Somaliland recognition, port and security deals, shifting global funding and Turkey's growing military role.", True]]},
   {"h2": "The major powers and their roles"},
   {"cards": [["United States", "A key security role against al-Shabaab and ISIS-Somalia. Some funding has fallen, but security cooperation continues."],
              ["China", "Openly backs Somalia's unity; has strategic interests in Red Sea and Bab el-Mandeb security."],
              ["Russia", "Expanding diplomatic ties, though its direct influence in Somalia is still limited."],
              ["European Union", "A long-standing supporter of security and of funding for African missions."]]}],
  "caption": "The US-led order is giving way to many centres of power: China, Russia, Turkey, the UAE, Saudi Arabia, India. For Somalia, on the Gulf of Aden and Indian Ocean, 2026 brings new partners and new risks." + EN_END},
 {"kicker": "Regional powers · Somalia's location",
  "title": "Who wants what from Somalia?",
  "blocks": [
   {"table": {"head": ["Country", "Interest and role", "Opportunity / risk"], "colors": ["navy", "blue", "red"], "rows": [
     ["Turkey", "Aid, then army training, ports, investment, defence, a navy and oil exploration", "Training and investment; dependence if deals are badly managed"],
     ["UAE", "Major economic interests: Berbera port and regional trade routes", "Influence built on ports"],
     ["Ethiopia", "Seeking access to the sea", "Somalia's sea became even more important"],
     ["Pakistan", "Defence cooperation: training and naval technical support", "Stronger naval capacity"]]}},
   {"chips": ["Saudi Arabia: supports Somalia's unity", "Egypt: has strengthened ties with Mogadishu"]},
   {"h2": "Geography: bargaining power or battleground?"},
   {"vs": {"left": {"label": "The opportunity", "color": "green", "points": ["A long coast near Bab el-Mandeb", "Key to trade and maritime security", "Bargaining power for Somalia"]},
           "right": {"label": "The risk", "color": "red", "points": ["Attacks in the Red Sea", "The threat of piracy", "An arena for foreign rivalry"]}}},
   {"note": "Somalia's location is the main reason so many different powers are interested in the country."},
   {"quote": "Great-power rivalry gives Somalia more partners and funding to choose from, but also risks the country being used in that rivalry.", "who": "Abdirahman Muhumed Abdi (paraphrased)"}],
  "caption": "Turkey went from aid to army training, ports, a navy and oil. The UAE eyes Berbera, Ethiopia wants sea access, Pakistan offers naval help. Somalia's coast near Bab el-Mandeb is leverage, and a battleground." + EN_END},
 {"kicker": "Security, economy · Conclusion",
  "title": "How can Somalia protect its sovereignty?",
  "blocks": [
   {"card": ["AUSSOM: an uncertain future", "The mission followed ATMIS; the plan is to draw down troops as Somalia takes over security. Funding problems raise the risk of renewed reliance on bilateral support."], "n": "!"},
   {"chips": ["The Somaliland dispute: political and geographic", "Disputes between the federal government and some member states", "Foreign funding tied to political conditions"]},
   {"h2": "The author's recommendations"},
   {"cards": [["A national strategy", "Prioritising territorial unity, maritime security, economic growth and sovereignty."],
              ["Transparent deals", "Clearly defining duration, revenue sharing and each side's obligations."],
              ["Parliamentary review", "Independent legal scrutiny of deals on resources, ports and bases."],
              ["National capacity", "Strengthening the Somali National Army, the navy and diplomacy."]]},
   {"questions": ["Can Somalia rely on a single power?", "Who should scrutinise port and base deals?"]},
   {"author": {"initials": "AM", "name": "Abdirahman Muhumed Abdi", "bio": "Economics (accounting) specialist, commentator and writer analysing Somali politics."}}],
  "caption": "With AUSSOM's funding uncertain, Somalia risks new dependence. The author's advice: a balanced foreign policy, a clear national strategy, transparent deals and parliamentary review of port and base agreements." + EN_END},
]}

# ======================= B: English =======================
xb = {"issue": "Issue 19 · Oct 2026", "short": "Religion and State · Dr Mohamed Ali", "url": UB, "pages": [
 {"kicker": "Law · Religion and State series (6)",
  "title": "Secularism and Sharia: where do they clash?",
  "blocks": [
   {"stats": [["Part 6", "of Dr Mohamed Ali's series \"Religion and State\""],
              ["1st", "Atatürk's secularism: the first and most influential in Muslim countries"],
              ["14", "centuries since Sharia was laid down; the author says it fits every age"]]},
   {"card": ["Earlier parts of the series", "Secularism's origins and roots, its causes, the separation of religion and politics, and its failure in Muslim countries such as Turkey."], "n": "1–5"},
   {"h2": "Two views among secularists"},
   {"vs": {"left": {"label": "Some secularists", "color": "blue", "points": ["Leave family law (marriage, divorce, inheritance) to Islam", "Base this on religious and personal freedom", "See it as a concession they made"]},
           "right": {"label": "Secularism at its root", "color": "red", "points": ["No role for Islam in law-making, even family law", "Religion belongs in conscience and the mosque", "Taken from the Christian West"]}}},
   {"quote": "What secularism opposes most openly in Islam's teachings is Sharia: Islamic law-making and its legal system.", "who": "Dr Mohamed Ali (paraphrased)"},
   {"note": "Next in the series, part 7: secularism and atheism."}],
  "caption": "Part 6 of Dr Mohamed Ali's \"Religion and State\" series asks how secularism has fought Islamic law. Some secularists leave family law to Islam; at its root, he argues, secularism allows no role at all." + EN_END},
 {"kicker": "Case study · Atatürk's Turkey",
  "title": "Atatürk and the campaign against Sharia",
  "blocks": [
   {"h2": "Steps taken by secular Turkey"},
   {"chips": ["Divorce and polygamy banned", "Equal inheritance for sons and daughters", "Turkish in Arabic script banned", "The Arabic call to prayer banned", "The Quran written or translated in Turkish", "Mosques limited, closed or repurposed, such as Hagia Sophia", "The Ministry of Religious Endowments abolished"]},
   {"quote": "We do not want laws of 'he said' and 'they said'; we want laws of 'we said'.", "who": "Mustafa Kemal Atatürk, as cited by Dr. Safar al-Hawali"},
   {"cards": [["Dr. Safar al-Hawali", "Atatürk assembled a code borrowed largely from Swiss and Italian law, then claimed it as his own."],
              ["Shakib Arslan", "Not just a non-religious state but an anti-religious one, like Russia's Bolshevik government."],
              ["The West", "Western secular states did not abolish churches or interfere with clergy and worship."],
              ["North Africa", "Some regimes copied the marriage and divorce rules and nearly the inheritance law, but for public opposition."]]}],
  "caption": "Atatürk's Turkey banned divorce and polygamy, equalised inheritance, banned the Arabic call to prayer and closed or repurposed mosques like Hagia Sophia. Shakib Arslan called it anti-religious, like the Bolsheviks." + EN_END},
 {"kicker": "The core question · Conclusion",
  "title": "Who has the right to make law?",
  "blocks": [
   {"vs": {"left": {"label": "The secular view", "color": "red", "points": ["Law-making is society's own right", "God may be accepted as Creator, but not as lawgiver", "Parliaments permit what Islam forbids, such as alcohol"]},
           "right": {"label": "The author's view", "color": "green", "points": ["Creation and command both belong to God (Al-A'raf 54)", "God's knowledge covers past, present and future (Yunus 61)", "Sharia fits every time and place"]}}},
   {"card": ["The author's conclusion", "Secularists see Sharia as their main obstacle because it turns ideas into workable reality and gives society a legal shield against wrongdoing."], "n": "!"},
   {"quote": "God restrains through authority what He does not restrain through the Quran.", "who": "Umar ibn al-Khattab"},
   {"note": "Meaning: law and enforcement restrain those whom faith and conscience do not."},
   {"questions": ["Who should hold the right to make law: society or God?", "Why do some secularists concede only family law?"]},
   {"author": {"initials": "MA", "name": "Dr Mohamed Ali (Dr. Mohamed Ali Farah)", "bio": "Scholar of education, law and public administration; Deputy Chair of Somalia's National Commission for Higher Education."}}],
  "caption": "Who has the right to make law? Secularism says society; Dr Mohamed Ali argues creation and command both belong to God and that Sharia fits every age, giving society a legal shield against wrongdoing." + EN_END},
]}

for obj, sub in [(fa, "fb-big/a"), (fb, "fb-big/b"), (xa, "x-big/a"), (xb, "x-big/b")]:
    os.makedirs(os.path.join(D, sub), exist_ok=True)
    json.dump(obj, open(os.path.join(D, sub, "big.json"), "w"), ensure_ascii=False, indent=1)
    for p in obj["pages"]:
        c = p["caption"]
        if sub.startswith("x"):
            print(sub, len(c)); assert len(c) <= 270, sub
        assert "http" not in c and "maragmagazine" not in c and "link" not in c.lower(), sub
