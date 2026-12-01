"""Standard English Conventions, second batch (ids RW-SB-xx): about four more questions per
grammar rule, mostly Hard and Very hard, with the blank buried in longer sentences the way
the official Hard questions do it. The keyed choice is listed first here; the app shuffles."""
from .questions import Q, B, CONV

BND = "Boundaries"
FSS = "Form, Structure, and Sense"
_n = [0]


def S(rule, skill, diff, before, after, choices, explain):
    _n[0] += 1
    Q(id=f"RW-SB-{_n[0]:02d}", domain="SEC", skill=skill, diff=diff, rule=rule,
      passage=f"<p>{before}{B}{after}</p>", stem=CONV, choices=choices, answer="A", explain=explain)


# ------------------------------------------------------------------ joining sentences
S("clauses", BND, 2, "The Venus flytrap is native to a small region of the coastal Carolinas in the United ",
  " it grows in damp, sandy soil where nutrients are so scarce that catching insects helps it survive.",
  ["States;", "States,", "States", "States; and"],
  "Both parts are complete sentences, so a semicolon joins them: &ldquo;States;&rdquo;. A comma alone is a comma splice, no punctuation is a run-on, and a semicolon can't be followed by &ldquo;and&rdquo; here.")
S("clauses", BND, 3, "The Rosetta spacecraft, launched by the European Space Agency in 2004, spent ten years chasing comet 67P/Churyumov&ndash;Gerasimenko before finally reaching it in ",
  " in November of that year, its lander, Philae, became the first spacecraft to land on the surface of a comet.",
  ["2014;", "2014,", "2014", "2014, then"],
  "&ldquo;2014;&rdquo; is right: the first part is a complete sentence about Rosetta, and &ldquo;its lander, Philae, became the first spacecraft&hellip;&rdquo; is a complete sentence too, so they need a semicolon. "
  "A comma makes a comma splice, no punctuation makes a run-on, and &ldquo;then&rdquo; is an adverb, not a conjunction, so &ldquo;2014, then&rdquo; is still a comma splice. The long first clause is the distraction.")
S("clauses", BND, 2, "Most stars in the Milky Way are red dwarfs, small stars that are much cooler and dimmer than the ",
  " of them are too faint to be seen from Earth without a telescope.",
  ["Sun; most", "Sun, most", "Sun most", "Sun, and, most"],
  "&ldquo;Sun; most&rdquo; joins two complete sentences correctly. &ldquo;Most of them are too faint&hellip;&rdquo; can stand alone, so a comma alone is a splice and no punctuation is a run-on.")
S("clauses", BND, 3, "Some languages, such as Hawaiian, use only about a dozen distinct sounds, while others use dozens. Recent studies have asked whether the number of sounds in a language is related to the size of the population that speaks ",
  " evidence so far has been mixed.",
  ["it. The", "it? The", "it, the", "it the"],
  "The sentence <i>reports</i> what the studies asked; it isn't itself a question, so it ends with a period: &ldquo;it. The&rdquo;. A question mark is only for a direct question. The comma version is a splice, and no punctuation is a run-on.")

# ------------------------------------------------------------------ however, therefore & lists
S("however", BND, 2, "One museum had planned to reopen its renovated west wing, the result of its largest renovation in fifty years, in ",
  " delays in shipping the new display cases pushed the opening back to September.",
  ["May; however,", "May, however,", "May however", "May, however"],
  "&ldquo;May; however,&rdquo; is right: &ldquo;however&rdquo; can't join two complete sentences with commas alone, so a semicolon goes before it and a comma after. The comma versions are comma splices.")
S("however", BND, 2, "Wind power is one of the fastest-growing sources of electricity in the world. Wind turbines release no greenhouse gases while they ",
  " manufacturing, transporting, and installing the turbines does produce some emissions.",
  ["operate; nevertheless,", "operate, nevertheless,", "operate nevertheless", "operate, nevertheless"],
  "&ldquo;operate; nevertheless,&rdquo; correctly joins the two complete sentences. Like &ldquo;however,&rdquo; &ldquo;nevertheless&rdquo; needs a semicolon (or a period) before it; with commas alone, the sentence is a splice.")
S("however", BND, 3, "Tickets for the book festival sold out within an hour of the announcement. The festival's three featured speakers were Ruth Wilson Gilmore, a ",
  " Rebecca Solnit, an essayist; and Ted Chiang, a science fiction writer.",
  ["geographer;", "geographer,", "geographer:", "geographer"],
  "&ldquo;geographer;&rdquo; is needed because each item in the list already contains a comma (name, description), so the items are separated by semicolons, as the rest of the list shows. "
  "A comma would make it impossible to tell where one item ends and the next begins.")
S("however", BND, 3, "The first powered flight by Orville and Wilbur Wright, in December 1903, lasted only twelve seconds and covered about 120 ",
  " it showed that a heavier-than-air machine could take off under its own power and be controlled in flight.",
  ["feet; still,", "feet, still,", "feet still,", "feet, still"],
  "&ldquo;feet; still,&rdquo; is right. &ldquo;Still&rdquo; (meaning &ldquo;even so&rdquo;) works like &ldquo;however&rdquo;: it can't join two complete sentences with commas alone. Put a semicolon before it and a comma after.")

# ------------------------------------------------------------------ colons
S("colon", BND, 1, "New members are often surprised by how short the list is. The hiking club's checklist names only three items that every member must bring on every ",
  " water, a paper map, and a rain jacket.",
  ["trip:", "trip;", "trip, such as:", "trip, these are"],
  "&ldquo;trip:&rdquo; is right: a complete sentence introduces a list. A semicolon needs a complete sentence after it, a colon can't follow &ldquo;such as,&rdquo; and &ldquo;these are&rdquo; after a comma makes a comma splice.")
S("colon", BND, 2, "Marie Tharp's maps of the ocean floor, drawn in the 1950s from thousands of depth measurements, revealed a feature that many geologists had not expected to ",
  " a deep rift valley running down the center of the Mid-Atlantic Ridge.",
  ["find:", "find;", "find, and", "find, it was"],
  "&ldquo;find:&rdquo; is right: the first part is a complete sentence that promises &ldquo;a feature,&rdquo; and the phrase after the colon names it. A semicolon can't introduce a phrase, &ldquo;and&rdquo; leaves the phrase after it without a verb, and &ldquo;it was&rdquo; makes a comma splice.")
S("colon", BND, 3, "During a winter walk in 1938, physicist Lise Meitner and her nephew Otto Frisch worked out an explanation for a puzzling result reported by chemist Otto ",
  " the uranium nucleus had not merely lost a small fragment but had split into two lighter nuclei.",
  ["Hahn:", "Hahn,", "Hahn", "Hahn, which"],
  "&ldquo;Hahn:&rdquo; is right. The second part is a complete sentence that states the explanation the first part mentions, which is exactly what a colon introduces. "
  "A comma makes a comma splice, no punctuation is a run-on, and &ldquo;which&rdquo; makes the second part ungrammatical.")
S("colon", BND, 2, "The winning entry looked like an ordinary chocolate layer cake. The recipe's secret ingredient surprised every judge at the regional baking ",
  " a pinch of black pepper stirred into the chocolate frosting.",
  ["contest:", "contest;", "contest, it was", "contest, that was"],
  "&ldquo;contest:&rdquo; is right: the complete sentence before the colon is followed by a phrase that names the secret ingredient. A semicolon can't introduce a phrase, and the two comma versions are comma splices.")

# ------------------------------------------------------------------ extra information
S("nonessential", BND, 2, "Wangari Maathai, the Kenyan environmentalist who founded the Green Belt ",
  " became the first African woman to receive the Nobel Peace Prize in 2004.",
  ["Movement,", "Movement", "Movement;", "Movement&mdash;"],
  "&ldquo;Movement,&rdquo; closes the description of Maathai, which opened with a comma after her name. A dash would mismatch the pair, a semicolon would separate the subject from its verb, and no punctuation leaves the description unclosed.")
S("nonessential", BND, 3, "The aye-aye&mdash;a nocturnal lemur found only on the island of ",
  " taps on tree bark with its long, thin middle finger and listens for the hollow sounds of insect larvae tunneling inside.",
  ["Madagascar&mdash;", "Madagascar,", "Madagascar", "Madagascar;"],
  "&ldquo;Madagascar&mdash;&rdquo; is right because the extra information opened with a dash, so it must close with one. A comma would mismatch the pair, and a semicolon would cut the subject off from its verb, &ldquo;taps.&rdquo;")
S("nonessential", BND, 3, "Many people are surprised to learn that the physicist ",
  " won the 1921 Nobel Prize in Physics for explaining the photoelectric effect, not for his theory of relativity.",
  ["Albert Einstein", ", Albert Einstein,", "Albert Einstein,", ", Albert Einstein"],
  "&ldquo;Albert Einstein&rdquo; with no commas is right because the name is essential: it tells us <i>which</i> physicist. Without it, &ldquo;the physicist won the 1921 Nobel Prize&rdquo; wouldn't identify anyone. Essential information takes no commas.")
S("nonessential", BND, 2, "Many of the highest peaks outside Asia belong to a single range. The Andes (the longest continental mountain range in the ",
  " stretch about 7,000 kilometers along the western edge of South America.",
  ["world)", "world),", "world", "world&mdash;"],
  "&ldquo;world)&rdquo; closes the parenthesis that opened before &ldquo;the longest.&rdquo; Adding a comma after it would separate the subject from its verb, and a dash or nothing leaves the parentheses unmatched.")
S("nonessential", BND, 3, "The ancient city of Petra, carved into the rose-colored sandstone cliffs of what is now southern ",
  " home to as many as 20,000 people at its height in the first century CE.",
  ["Jordan, was", "Jordan was", "Jordan; was", "Jordan, it was"],
  "&ldquo;Jordan, was&rdquo; is right: the description &ldquo;carved into &hellip; southern Jordan&rdquo; opened with a comma after &ldquo;Petra,&rdquo; so a comma must close it before the verb &ldquo;was.&rdquo; "
  "Adding &ldquo;it&rdquo; gives the sentence two subjects for one verb.")

# ------------------------------------------------------------------ no punctuation in the core
S("nopunct", BND, 2, "The most surprising result of the decade-long study of urban foxes ",
  " the animals had learned to time their nightly foraging to the city's garbage collection schedule.",
  ["was that", "was, that", "was: that", "was that,"],
  "&ldquo;was that&rdquo; with no punctuation is right. The verb &ldquo;was&rdquo; flows straight into what the result was; no punctuation goes between a verb and its complement or right after &ldquo;that.&rdquo;")
S("nopunct", BND, 2, "Many of the letters that the poet Elizabeth Bishop wrote to her friend and fellow poet Robert Lowell over three ",
  " candid discussions of the poems each of them was working on.",
  ["decades contain", "decades, contain", "decades; contain", "decades&mdash;contain"],
  "&ldquo;decades contain&rdquo; is right. The long subject (&ldquo;Many of the letters &hellip; over three decades&rdquo;) must connect directly to its verb, &ldquo;contain.&rdquo; Any single mark between a subject and its verb is an error, however long the subject.")
S("nopunct", BND, 3, "Researchers studying honeybee navigation wanted to test ",
  " bees could still find their way back to the hive after being carried to an unfamiliar spot in a closed box.",
  ["whether", "whether,", ", whether", ": whether"],
  "&ldquo;whether&rdquo; with no punctuation is right: &ldquo;whether bees could still find their way back&rdquo; is the object of &ldquo;test,&rdquo; and nothing goes between a verb and its object.")
S("nopunct", BND, 3, "Drawing on sediment layers and the shapes of ancient riverbeds, a team of geologists has proposed ",
  " one desert canyon was carved in a few thousand years by a catastrophic flood rather than over millions of years by a slowly flowing river.",
  ["that", "that,", ": that", ", that"],
  "&ldquo;that&rdquo; with no punctuation is right: the that-clause is what the geologists proposed, the object of the verb. No punctuation goes before or right after &ldquo;that&rdquo; here.")

# ------------------------------------------------------------------ possessives
S("possessive", FSS, 1, "Several pairs of bald eagles nest along the river each spring. The ",
  " enormous nests, some of which weigh more than a ton, are reused and enlarged year after year.",
  ["eagles'", "eagle's", "eagles", "eagles's"],
  "&ldquo;eagles'&rdquo; is right: the nests belong to several eagles, so the plural possessive puts the apostrophe after the s. &ldquo;eagle's&rdquo; is singular, and &ldquo;eagles&rdquo; with no apostrophe isn't possessive.")
S("possessive", FSS, 2, "Halley's Comet passes close enough to the Sun to be seen from Earth only about once every 76 years. It last appeared in 1986, and ",
  " expected to return in 2061.",
  ["it's", "its", "its'", "they're"],
  "&ldquo;it's&rdquo; (it is) is right: &ldquo;it is expected to return.&rdquo; &ldquo;Its&rdquo; is possessive, &ldquo;its'&rdquo; is never correct, and &ldquo;they're&rdquo; is plural.")
S("possessive", FSS, 2, "Agricultural researchers had waited years for a clear answer about the product, and two independent studies finally tested it. The two ",
  " findings, published within a week of each other, reached opposite conclusions about whether the new fertilizer increased crop yields.",
  ["studies'", "study's", "studies", "studys'"],
  "&ldquo;studies'&rdquo; is the plural possessive: the findings belong to two studies. &ldquo;study's&rdquo; is singular, &ldquo;studies&rdquo; isn't possessive, and &ldquo;studys'&rdquo; misspells the plural.")
S("possessive", FSS, 2, "Arctic terns migrate farther than any other animal, as scientists have learned by tracking them with tiny geolocators. A single Arctic ",
  " yearly round trip between its breeding grounds in the Arctic and its feeding grounds in Antarctica can cover more than 70,000 kilometers.",
  ["tern's", "terns'", "terns", "terns's"],
  "&ldquo;tern's&rdquo; is the singular possessive: &ldquo;A single&rdquo; and &ldquo;its&rdquo; show there is one tern. &ldquo;terns'&rdquo; is plural, and &ldquo;terns&rdquo; isn't possessive.")

# ------------------------------------------------------------------ subject-verb agreement
S("agreement", FSS, 2, "The number of electric vehicles registered in one state ",
  " more than tripled since 2019, prompting officials to plan hundreds of new charging stations.",
  ["has", "have", "are", "were"],
  "&ldquo;has&rdquo; agrees with the subject, &ldquo;The number,&rdquo; which is singular. (&ldquo;Of electric vehicles&rdquo; is a prepositional phrase.) Note the difference: <i>the</i> number is singular, but &ldquo;<i>a</i> number of vehicles&rdquo; would be plural.")
S("agreement", FSS, 3, "The laboratory freezer had been working normally all week. Neither the lead researcher nor her two assistants ",
  " able to explain why the samples had changed color overnight.",
  ["were", "was", "has been", "is"],
  "&ldquo;were&rdquo; is right. With &ldquo;neither &hellip; nor,&rdquo; the verb agrees with the nearer subject, &ldquo;her two assistants,&rdquo; which is plural.")
S("agreement", FSS, 3, "One library's collection of more than 4,000 handwritten recipes, many of them annotated by the cooks who used them over several generations, ",
  " now available to researchers through the library's digital archive.",
  ["is", "are", "were", "have been"],
  "&ldquo;is&rdquo; agrees with the subject, &ldquo;The collection,&rdquo; which is singular. &ldquo;Of &hellip; recipes&rdquo; and the long description between the commas don't change the subject. The plural nouns right before the blank are the trap.")
S("agreement", FSS, 2, "Among the oldest known musical instruments ",
  " a set of flutes carved from bird bone and mammoth ivory more than 35,000 years ago, discovered in caves in southern Germany.",
  ["is", "are", "were", "have been"],
  "&ldquo;is&rdquo; is right. The sentence is inverted; the subject comes after the verb: &ldquo;a set of flutes &hellip; is among the oldest.&rdquo; &ldquo;A set&rdquo; is singular, so the verb is singular. &ldquo;Instruments&rdquo; is in a prepositional phrase and isn't the subject.")

# ------------------------------------------------------------------ pronouns
S("pronoun", FSS, 1, "Residents had packed public hearings on the proposal for months. The city council debated the new transit plan for more than two years before finally approving ",
  " in a close vote last spring.",
  ["it", "them", "they", "those"],
  "&ldquo;it&rdquo; is right: the pronoun refers to &ldquo;the new transit plan,&rdquo; which is singular. &ldquo;Them,&rdquo; &ldquo;they,&rdquo; and &ldquo;those&rdquo; are plural.")
S("pronoun", FSS, 2, "After three years of fieldwork in the rainforest canopy, the research team published ",
  " findings on the region's tree frogs in a leading biology journal.",
  ["its", "their", "it's", "they're"],
  "&ldquo;its&rdquo; is right: a team is a single group, so the possessive pronoun is singular. &ldquo;It's&rdquo; means &ldquo;it is,&rdquo; and &ldquo;their&rdquo; and &ldquo;they're&rdquo; are plural.")
S("pronoun", FSS, 3, "After the project's architect met with its structural engineer to review the final drawings of the pedestrian bridge, ",
  " recommended adding a second support tower near the riverbank.",
  ["the engineer", "she", "they", "it"],
  "&ldquo;the engineer&rdquo; is the only clear choice. &ldquo;She&rdquo; could refer to either the architect or the engineer, &ldquo;they&rdquo; has no plural antecedent (the two are named separately), so it's unclear who made the recommendation, and &ldquo;it&rdquo; would mean the bridge or the drawings.")
S("pronoun", FSS, 2, "Honeybees regulate the temperature of the comb where their young develop. On hot days, worker bees cool the comb by fanning ",
  " wings, and on cold days they warm it by shivering their flight muscles.",
  ["their", "its", "it's", "there"],
  "&ldquo;their&rdquo; is right because the wings belong to the worker bees, a plural noun. &ldquo;Its&rdquo; is singular, &ldquo;it's&rdquo; means &ldquo;it is,&rdquo; and &ldquo;there&rdquo; is a place.")

# ------------------------------------------------------------------ verb tense
S("tense", FSS, 2, "Since it was first protected under federal law in 1967, the American alligator ",
  " recovered so dramatically that more than a million now live in Florida alone.",
  ["has", "had", "will have", "is"],
  "&ldquo;has&rdquo; fits &ldquo;Since&rdquo;: the recovery began in the past and continues to the present, so the present perfect, &ldquo;has recovered,&rdquo; is right; &ldquo;now live&rdquo; confirms that the result reaches the present. &ldquo;Had&rdquo; would place the whole recovery before some earlier past moment, &ldquo;will have&rdquo; is future, and &ldquo;is recovered&rdquo; changes the meaning.")
S("tense", FSS, 2, "The miners survived on emergency supplies and food sent down a narrow borehole. In October 2010, rescuers finally pulled all 33 miners to the surface. By then, the men ",
  " trapped underground for 69 days.",
  ["had been", "have been", "are", "will be"],
  "&ldquo;had been&rdquo; is right: &ldquo;By then&rdquo; points to a moment in the past (the rescue), and the men's time underground came before it. An action completed before another past event takes the past perfect.")
S("tense", FSS, 3, "Scientists estimate that by the end of this century, rising seas ",
  " many coastal wetlands unless the wetlands can build up sediment quickly enough to keep pace with the water.",
  ["will have submerged", "had submerged", "have submerged", "submerged"],
  "&ldquo;will have submerged&rdquo; is right: &ldquo;by the end of this century&rdquo; sets a deadline in the future, and an action completed before a future point takes the future perfect. The other choices place the flooding in the past.")
S("tense", FSS, 3, "The novelist, who had published nothing for nearly a decade, suddenly ",
  " three books in the next two years, including the one that later won a major national award.",
  ["released", "releases", "has released", "will release"],
  "&ldquo;released&rdquo; matches the passage's past-tense timeline (&ldquo;had published,&rdquo; &ldquo;later won&rdquo;): the simple past is right. The present, present perfect, and future break that timeline.")

# ------------------------------------------------------------------ modifiers
S("modifier", FSS, 2, "Discovered in 1922 by the archaeologist Howard Carter and his team, ",
  " more than 5,000 objects, including furniture, jewelry, and a solid gold coffin.",
  ["the tomb of Tutankhamun contained", "Howard Carter found that the tomb of Tutankhamun contained", "there were, in the tomb of Tutankhamun,", "the excavation team catalogued"],
  "&ldquo;the tomb of Tutankhamun contained&rdquo; is right. What was discovered in 1922? The tomb, so it must come right after the comma. Putting Carter or the excavation team there says <i>they</i> were discovered in 1922, and &ldquo;there were&rdquo; leaves the opening phrase with nothing to describe.")
S("modifier", FSS, 2, "Having studied these overwintering monarchs for decades, ",
  " that logging in their mountain forests threatened the species.",
  ["biologist Lincoln Brower warned", "the threat that logging posed was clear to biologist Lincoln Brower,", "it was biologist Lincoln Brower's warning", "the forests, according to biologist Lincoln Brower, showed"],
  "&ldquo;biologist Lincoln Brower warned&rdquo; is right because Brower is the one who studied the butterflies, so his name must come right after the opening phrase. The other choices make the threat, a warning, or the forests the ones that studied the butterflies.")
S("modifier", FSS, 3, "The rock seems to change color at sunrise and sunset. Rising from the flat desert of central Australia to a height of nearly 350 meters, ",
  " is sacred to the Anangu, the Aboriginal people of the area.",
  ["Uluru, a vast sandstone monolith,", "the Anangu consider the vast sandstone monolith Uluru, which", "a vast sandstone monolith called Uluru by the Anangu, it", "the Anangu people's sacred monolith Uluru, which"],
  "&ldquo;Uluru, a vast sandstone monolith,&rdquo; is right. What rises from the desert to nearly 350 meters? Uluru, so it must come right after the comma, and the sentence then needs a verb: &ldquo;Uluru &hellip; is sacred.&rdquo; "
  "Putting &ldquo;the Anangu&rdquo; first says the people rise 350 meters; the other choices also leave the sentence without a working subject and verb.")
S("modifier", FSS, 1, "The trail climbed steadily for six miles to the edge of a mountain lake. Tired after the long hike, ",
  " beside the water for nearly an hour before starting back.",
  ["the students rested", "the lake was where the students rested", "the students' rest lasted", "resting was what the students did"],
  "&ldquo;the students rested&rdquo; is right. Who was tired? The students, so they must come right after the comma. The other choices make the lake, a rest, or &ldquo;resting&rdquo; the thing that was tired.")

# ------------------------------------------------------------------ complete sentences & parallel forms
S("verbform", FSS, 2, "The race was held on a cool, windless morning. The winner, who had trained at high altitude in Kenya for several months before the race, ",
  " the course in just over two hours.",
  ["finished", "finishing", "having finished", "to finish"],
  "&ldquo;finished&rdquo; gives the subject, &ldquo;The winner,&rdquo; a main verb. Without it the sentence is a fragment: &ldquo;finishing,&rdquo; &ldquo;having finished,&rdquo; and &ldquo;to finish&rdquo; can't be main verbs.")
S("verbform", FSS, 1, "The city's new transportation plan aims to reduce traffic in the downtown core, to improve air quality near schools, and ",
  " more residents to walk or ride bicycles for short trips.",
  ["to encourage", "encouraging", "encourages", "it will encourage"],
  "&ldquo;to encourage&rdquo; keeps the list parallel: &ldquo;to reduce &hellip;, to improve &hellip;, and to encourage.&rdquo; Every item in a list must have the same form.")
S("verbform", FSS, 3, "Mangrove forests, which grow along tropical coastlines and shelter young fish among their tangled roots, ",
  " more carbon per acre than most tropical rainforests do, much of it in the waterlogged soil beneath them.",
  ["store", "storing", "which store", "having stored"],
  "&ldquo;store&rdquo; is the main verb the subject, &ldquo;Mangrove forests,&rdquo; needs after the long &ldquo;which&rdquo; clause. The other choices leave the sentence without a main verb.")
S("verbform", FSS, 2, "Researchers analyzed recordings of fin whale songs collected off the Pacific Northwest over more than a decade, ",
  " that the songs had gradually dropped in pitch.",
  ["finding", "found", "they found", "and finding"],
  "&ldquo;finding&rdquo; is right: after a comma, an <i>-ing</i> phrase can describe the result of the main clause (&ldquo;Researchers analyzed &hellip;, finding that &hellip;&rdquo;). "
  "&ldquo;found&rdquo; would give the sentence two verbs with no conjunction, &ldquo;they found&rdquo; makes a comma splice, and &ldquo;and finding&rdquo; isn't grammatical.")
