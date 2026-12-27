import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = "Akhri maqaalka oo dhan: maragmagazine.so"
OUT_EN = "Read the full article: maragmagazine.so"
def build(scenes, step):
    return [dict(s, start=i*step, end=(i+1)*step) for i, s in enumerate(scenes)]
V = {}
# ---------- c15-a09 : Siyaasadda waxbarashada Puntland Q1 ----------
V["c15-a09"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "school", "kicker": "Waxbarasho · B. Suulay", "title": "Siyaasadda waxbarashada Puntland", "sub": "Dhan mise dhimman? Qaybta 1aad", "note": "Dib-u-eegistii Febraayo 2024"},
  {"type": "steps", "kicker": "Tusaalaha injineerka", "title": "Naqshadda ayaa ugu horraysa", "items": [["lightbulb", "Naqshad: sida gurigu noqonayo"], ["document", "Agabka loo baahan yahay"], ["people", "Xirfadda fuundiyaasha"], ["building", "Guri waara"]]},
  {"type": "icons", "kicker": "Qeexid", "title": "Siyaasaddu waxay qeexdaa", "items": [["book", "Waxa la dhigayo"], ["people", "Cidda la barayo"], ["chalkboard", "Sida loo barayo"], ["check", "Natiijada la doonayo"]]},
  {"type": "cards", "kicker": "Muhiimadda", "title": "Maxay siyaasaddu u taraa?", "items": [["flag", "Waxay mideysaa jihada"], ["check", "Tayada iyo heerarka"], ["people", "Qiyamka iyo aqoonsiga"], ["chart", "Shaqaale baahida dalka ah"], ["scales", "Sinnaan la'aan yar"]]},
  {"type": "steps", "kicker": "Helitaan adag", "title": "Raadinta siyaasadda", "items": [["computer", "Website-ka wasaaradda: ma shaqeeyo"], ["school", "Maamulayaasha dugsiyada"], ["building", "Jaamacado iyo xafiisyo"], ["person", "Ugu dambayn: sarkaal wasaaradda"]]},
  {"type": "icons", "kicker": "Siyaasadda 2024", "title": "Waxa ay daboolayso", "items": [["school", "Carruurnimo ilaa jaamacad"], ["lightbulb", "Farsamo iyo xirfado"], ["people", "Baahiyo gaar ah"], ["chalkboard", "Tababarka macallimiinta"], ["document", "Imtixaanaad iyo tayo"]]},
  {"type": "cards", "kicker": "Shan dhaliilood", "title": "Waxa ka dhimman", "items": [["robot", "Tiknoolajiyad iyo AI: mudnaan yar"], ["money", "Ilo dhaqaale aan la qeexin"], ["chart", "Xiriir daciif ah suuqa shaqada"], ["person", "Caafimaadka maskaxda"], ["lightbulb", "Cilmi-baaris iyo hal-abuur"]]},
  {"type": "steps", "kicker": "Talooyinka", "title": "Waxa loo baahan yahay", "items": [["computer", "STEM, coding, xirfad dhijitaal"], ["money", "Miisaaniyad la isku hallayn karo"], ["chart", "Xirfadaha 10-20 sano ee soo socda"], ["person", "La-taliyeyaal dugsiyada"]]},
  {"type": "hero", "icon": "school", "kicker": "Gunaanad", "title": "Diyaari jiilka mustaqbalka", "sub": "Siyaasad muhiim ah oo u baahan xoojin", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "school", "kicker": "Education · B. Suulay", "title": "Puntland's education policy", "sub": "Complete or incomplete? Part 1", "note": "Revised in February 2024"},
  {"type": "steps", "kicker": "The engineer's lesson", "title": "The design comes first", "items": [["lightbulb", "Design: how the house will look"], ["document", "The materials needed"], ["people", "The builders' skill"], ["building", "A house that lasts"]]},
  {"type": "icons", "kicker": "Definition", "title": "A policy defines", "items": [["book", "What is taught"], ["people", "Who is taught"], ["chalkboard", "How it is taught"], ["check", "The intended results"]]},
  {"type": "cards", "kicker": "Why it matters", "title": "What a policy does", "items": [["flag", "Unifies the direction"], ["check", "Sets quality and standards"], ["people", "Protects values and identity"], ["chart", "Trains the workers we need"], ["scales", "Reduces inequality"]]},
  {"type": "steps", "kicker": "Hard to find", "title": "Searching for the policy", "items": [["computer", "Ministry website: offline"], ["school", "School principals"], ["building", "Universities and offices"], ["person", "Finally: a ministry official"]]},
  {"type": "icons", "kicker": "The 2024 policy", "title": "What it covers", "items": [["school", "Early years to university"], ["lightbulb", "Technical skills"], ["people", "Special needs"], ["chalkboard", "Teacher training"], ["document", "Exams and quality"]]},
  {"type": "cards", "kicker": "Five gaps", "title": "What is missing", "items": [["robot", "Low priority for tech and AI"], ["money", "No clear funding sources"], ["chart", "Weak link to the job market"], ["person", "Student mental health"], ["lightbulb", "Research and innovation"]]},
  {"type": "steps", "kicker": "Recommendations", "title": "What is needed", "items": [["computer", "STEM, coding, digital skills"], ["money", "A reliable budget"], ["chart", "Skills for the next 10-20 years"], ["person", "School counsellors"]]},
  {"type": "hero", "icon": "school", "kicker": "Conclusion", "title": "Prepare the next generation", "sub": "An important policy that needs strengthening", "note": OUT_EN, "outro": True}]},
 0)
# ---------- c15-a10 : Dastuur mise hoggaamiye ----------
V["c15-a10"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "scales", "kicker": "Siyaasad · Z. Rabiica", "title": "Dastuur mise hoggaamiye?", "sub": "Marka hay'aduhu daciifaan oo taladu hal qof ku ururto", "note": "Su'aal ilbaxnimooyin badan soo martay"},
  {"type": "cards", "kicker": "Mufakiriinta", "title": "Awoodda iyo xadkeeda", "items": [["book", "Montesquieu: awood xad la'aan waa la takri falaa"], ["book", "Al-Kawaakibi: kelitalisku akhlaaqda ayuu kharribaa"], ["book", "Ibn Taymiyyah: Ilaahay wuxuu taageeraa dowlad caddaalad ah"], ["book", "Madison: haddii dadku malaa'ig ahaan lahaayeen..."]]},
  {"type": "compare", "kicker": "Taariikhda adduunka", "title": "Markay hay'aduhu daciifeen", "left": {"label": "Rooma", "icon": "building", "color": "blue", "points": ["Khilaaf iyo dagaal sokeeye", "Awoodda Julius Caesar", "Jamhuuriyaddii way dhimatay"]}, "right": {"label": "Jarmalka Weimar", "icon": "warning", "color": "red", "points": ["Qalalaase dhaqaale", "Hitler: awood sharci ah", "Hay'adihii la burburiyey"]}},
  {"type": "cards", "kicker": "Hannah Arendt", "title": "Amni mise xorriyad?", "items": [["lock", "Dadku marka hore waxay jecel yihiin amniga"], ["warning", "Kelitalisku wuxuu dhashaa marka xorriyadda loo huro amniga"], ["people", "Bulshooyinka dagaal ka soo kabanaya ayaa u nugul"]]},
  {"type": "timeline", "kicker": "Casharka Soomaaliya", "title": "Laga bilaabo 1969", "items": [["1969", "Dilkii Sharmaarke, taliskii militariga"], ["20+", "Sano oo awood hal meel ku ururtay"], ["1991", "Dawladdii iyo hay'adihii way dumeen"]]},
  {"type": "compare", "kicker": "Taliskii militariga", "title": "Bilow iyo ururin", "left": {"label": "Bilowgii", "icon": "check", "color": "green", "points": ["Taageero ballaaran", "La dagaallan musuqmaasuq", "Mashaariic dowladeed"]}, "right": {"label": "Ururinta awoodda", "icon": "cross", "color": "red", "points": ["Xisbiyo la mamnuucay", "Saxaafad la xiray", "Mucaarad cadow loo arkay"]}},
  {"type": "icons", "kicker": "Calaamadaha maanta", "title": "Feejignaan siyaasadeed", "items": [["lock", "Awood hal xarun ku ururta"], ["building", "Hay'ado la wiiqo"], ["document", "Dastuur dan gaar loo fasiro"], ["people", "Mucaarad khatar loo arko"]]},
  {"type": "steps", "kicker": "Jawaabta taariikhda", "title": "Maxaa dalka badbaadiya?", "items": [["building", "Hay'ado adag"], ["scales", "Sharci la wada ixtiraamo"], ["lock", "Awood la xaddiday"], ["document", "Dastuur ka sarreeya qof kasta"]]},
  {"type": "hero", "icon": "document", "kicker": "Gunaanad", "title": "Dawlad ku nool qaanuun, ma aha qof", "sub": "Qofku wuu tagaa; hay'aduhu way sii jiraan", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "scales", "kicker": "Politics · Z. Rabiica", "title": "Constitution or strongman?", "sub": "When institutions weaken and power gathers in one person", "note": "A question many civilisations faced"},
  {"type": "cards", "kicker": "The thinkers", "title": "Power and its limits", "items": [["book", "Montesquieu: unchecked power is abused"], ["book", "Al-Kawakibi: tyranny corrupts morals"], ["book", "Ibn Taymiyyah: God supports a just state"], ["book", "Madison: if men were angels..."]]},
  {"type": "compare", "kicker": "World history", "title": "When institutions weakened", "left": {"label": "Rome", "icon": "building", "color": "blue", "points": ["Strife and civil wars", "Power to Julius Caesar", "The republic died"]}, "right": {"label": "Weimar Germany", "icon": "warning", "color": "red", "points": ["Economic crisis", "Hitler gained legal power", "Institutions destroyed"]}},
  {"type": "cards", "kicker": "Hannah Arendt", "title": "Security or freedom?", "items": [["lock", "People first want security"], ["warning", "Tyranny is born when freedom is traded for security"], ["people", "Post-war societies are most at risk"]]},
  {"type": "timeline", "kicker": "Somalia's lesson", "title": "From 1969 onwards", "items": [["1969", "Sharmarke killed, military takes over"], ["20+", "Years of power held in one centre"], ["1991", "The state and its institutions collapse"]]},
  {"type": "compare", "kicker": "The military regime", "title": "Promise and concentration", "left": {"label": "The start", "icon": "check", "color": "green", "points": ["Broad public support", "Fight against corruption", "State projects"]}, "right": {"label": "Power concentrated", "icon": "cross", "color": "red", "points": ["Parties banned", "Free press shut", "Opposition seen as enemies"]}},
  {"type": "icons", "kicker": "Warning signs today", "title": "Political vigilance", "items": [["lock", "Power in one centre"], ["building", "Institutions weakened"], ["document", "Constitution bent for interests"], ["people", "Opposition seen as a threat"]]},
  {"type": "steps", "kicker": "History's answer", "title": "What saves a country?", "items": [["building", "Strong institutions"], ["scales", "Law respected by all"], ["lock", "Limited power"], ["document", "A constitution above everyone"]]},
  {"type": "hero", "icon": "document", "kicker": "Conclusion", "title": "A state of laws, not of one man", "sub": "Leaders leave; institutions endure", "note": OUT_EN, "outro": True}]},
 1)
# ---------- c15-a11 : Dal qalaad iyo da'yarta Q1 ----------
V["c15-a11"] = (
 {"issue": "Cadadka 15-aad · Jun 2026", "scenes": [
  {"type": "hero", "icon": "globe", "kicker": "Dhaqan · C. Muumin", "title": "Dal qalaad iyo da'yarta Soomaaliyeed", "sub": "Qaybta 1aad: hiddaha, qaxa iyo qurbaha", "note": "Gogoldhigga taxanaha"},
  {"type": "cards", "kicker": "Asalka", "title": "Islaam guun ah", "items": [["book", "Islaamku wuxuu yimid ka hor Madiina"], ["globe", "Hijradii Xabashida iyo Najaashi"], ["people", "Reer miyi iyo beelo qabiil"], ["building", "Magaalaysi dheeh sare ah"]]},
  {"type": "icons", "kicker": "Doorka dawladda", "title": "Dawladdu waa waayeelka dadka", "items": [["lock", "Xuduudo iyo dekedo"], ["document", "Baasaboor iyo dal-ku-gal"], ["eye", "La socodka dhaqdhaqaaqa"], ["people", "Ilaalinta nugulka"]]},
  {"type": "cards", "kicker": "Qaran-jabka", "title": "Burburka dawladda kadib", "items": [["warning", "Dayac, hoog iyo halaag"], ["globe", "Xuduudaha Kenya iyo Itoobiya"], ["building", "Xeryaha Utange iyo Majengo, Mombasa"], ["people", "Boqollaal kun oo qof"]]},
  {"type": "steps", "kicker": "Qaxa", "title": "Xeryahii ilaa qurbaha", "items": [["building", "Xeryo qaxooti"], ["document", "'Isboonsar' baan helay!"], ["globe", "Yurub iyo Maraykan"], ["cross", "Dad aan soo laaban"], ["clock", "Dhadhaab iyo Xagar-dheer: weli jira"]]},
  {"type": "timeline", "kicker": "Gumeysiga Ingiriiska", "title": "Saamayn yar oo dhaqan", "items": [["1884", "Ingiriisku Bariga Afrika ayuu yimid"], ["1938", "Dugsi laga furay Berbera"], ["1958", "Dugsiyo cusub oo waqooyiga"]]},
  {"type": "compare", "kicker": "Afka iyo dhaqanka", "title": "Soomaalida iyo dalal kale", "left": {"label": "Soomaalida", "icon": "check", "color": "green", "points": ["Diidmo bulsho iyo diin", "Halgankii Daraawiishta", "Hal af shisheeye ma qaadan"]}, "right": {"label": "Dalal kale", "icon": "globe", "color": "red", "points": ["Kenya, Nigeria: Ingiriisi", "Jabuuti, Ghana: Faransiis", "Angola, Mozambique: dhaqan lumay"]}},
  {"type": "cards", "kicker": "Dhaawac cusub", "title": "Bulsho aan u diyaarsanayn", "items": [["person", "Dhir-yaqaan: garo dhaawaca iyo sababta"], ["people", "Waalidiin hab barbaarin lahaa"], ["globe", "Badmaaxiin ka yar 1,000 qof"], ["cross", "Haween la'aan: milan dhaqan"]], "big": "100+", "big_label": "sano oo Soomaali Yurub iyo Maraykan timid"},
  {"type": "hero", "icon": "people", "kicker": "Gunaanad", "title": "Da'yarta qurbaha iyo dhaxalka", "sub": "Diin iyo dhaqan u baahan ilaalin", "note": OUT, "outro": True}]},
 {"issue": "Issue 15 · Jun 2026", "scenes": [
  {"type": "hero", "icon": "globe", "kicker": "Culture · C. Muumin", "title": "Foreign lands and Somali youth", "sub": "Part 1: heritage, flight and diaspora", "note": "Opening of a series"},
  {"type": "cards", "kicker": "Roots", "title": "An early Muslim people", "items": [["book", "Islam arrived before Medina"], ["globe", "The flight to Abyssinia and the Negus"], ["people", "Nomads and clan-based groups"], ["building", "Urban life only skin-deep"]]},
  {"type": "icons", "kicker": "The state's role", "title": "The state guards its people", "items": [["lock", "Borders and ports"], ["document", "Passports and visas"], ["eye", "Tracking movement"], ["people", "Protecting the vulnerable"]]},
  {"type": "cards", "kicker": "State collapse", "title": "After the state fell", "items": [["warning", "Neglect, grief and ruin"], ["globe", "Kenyan and Ethiopian borders"], ["building", "Utange and Majengo camps, Mombasa"], ["people", "Hundreds of thousands of people"]]},
  {"type": "steps", "kicker": "The exodus", "title": "From camps to the West", "items": [["building", "Refugee camps"], ["document", "'I got a sponsor!'"], ["globe", "Europe and America"], ["cross", "Many never returned"], ["clock", "Dadaab and Hagadera still open"]]},
  {"type": "timeline", "kicker": "British colonialism", "title": "Little cultural impact", "items": [["1884", "Britain arrives in East Africa"], ["1938", "A school opens in Berbera"], ["1958", "New schools in the north"]]},
  {"type": "compare", "kicker": "Language and culture", "title": "Somalis and others", "left": {"label": "Somalis", "icon": "check", "color": "green", "points": ["Social and religious refusal", "The Dervish resistance", "No single foreign language"]}, "right": {"label": "Other countries", "icon": "globe", "color": "red", "points": ["Kenya, Nigeria: English", "Djibouti, Ghana: French", "Angola, Mozambique: culture lost"]}},
  {"type": "cards", "kicker": "A new wound", "title": "A society unprepared", "items": [["person", "The healer knew wound and cause"], ["people", "Parents had ways to raise children"], ["globe", "Early sailors: under 1,000 men"], ["cross", "No Somali wives: assimilation"]], "big": "100+", "big_label": "years of Somalis in Europe and America"},
  {"type": "hero", "icon": "people", "kicker": "Conclusion", "title": "Diaspora youth and their heritage", "sub": "Faith and culture that need protecting", "note": OUT_EN, "outro": True}]},
 2)
for key, (so, en, var) in V.items():
    so["scenes"] = build(so["scenes"], 20); en["scenes"] = build(en["scenes"], 15)
    so["music_variant"] = var; en["music_variant"] = var
    json.dump(so, open(f"{R}/tiktok/{key}.json", "w"), ensure_ascii=False, indent=1)
    json.dump(en, open(f"{R}/tiktok/en/{key}-en.json", "w"), ensure_ascii=False, indent=1)
    print(key, var)
