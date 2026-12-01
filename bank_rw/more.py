"""More Reading & Writing questions: enough for a full two-module section, and a Medium tier
for a student who is just starting.

The bank had only 13 Expression of Ideas questions (transitions and notes), too few for two
27-question modules, and almost no Medium grammar questions. This file adds 51 questions:
16 Expression of Ideas, 13 Standard English Conventions (including the two grammar topics the
official practice tests use that the bank didn't cover yet: a statement that reports a
question, and an essential clause that takes no commas), 10 Craft and Structure, and 12
Information and Ideas. Passages are original except the quoted public-domain literature;
the facts in them are well documented.
"""
from .questions import Q, B, CONV, TRANS, WORD, SYN, INFER, notes

SUPPORT = "Which finding, if true, would most directly support the {}?"
WEAKEN = "Which finding, if true, would most directly weaken the {}?"
MAIN = "Which choice best states the main idea of the text?"
T = "<table class='data'>"

# ====================================================================== Transitions
Q(id="RW-M-01", domain="EXPR", skill="Transitions", diff=1, rule="transitions",
  passage=f"<p>Many plants defend themselves against hungry insects with chemicals rather than with thorns or tough leaves. {B} the leaves of the tobacco plant contain nicotine, a compound that is toxic to many of the insects that try to eat them.</p>",
  stem=TRANS, choices=["For example,", "However,", "Instead,", "Therefore,"], answer="A",
  explain="The tobacco plant is a specific case of the general claim that plants defend themselves with chemicals, so the relationship is example: &ldquo;For example,&rdquo;.")

Q(id="RW-M-02", domain="EXPR", skill="Transitions", diff=1, rule="transitions",
  passage=f"<p>An inspection found that the steel cables supporting one city's old river bridge had corroded far more quickly than engineers had predicted. {B} the city closed the bridge to heavy trucks until the cables could be replaced.</p>",
  stem=TRANS, choices=["As a result,", "For instance,", "Nevertheless,", "Similarly,"], answer="A",
  explain="The corroded cables are the reason the bridge was closed to trucks. Cause, then effect: &ldquo;As a result,&rdquo;. &ldquo;Nevertheless&rdquo; would mean the city closed the bridge in spite of the corrosion.")

Q(id="RW-M-03", domain="EXPR", skill="Transitions", diff=1, rule="transitions",
  passage=f"<p>Most bats find insects in the dark by echolocation: they emit high-pitched calls and listen for the echoes. Flying foxes, the large fruit bats of the genus <i>Pteropus</i>, {B} rely mainly on their big eyes and keen sense of smell to find the fruit and flowers they eat.</p>",
  stem=TRANS, choices=["however,", "for example,", "therefore,", "moreover,"], answer="A",
  explain="Flying foxes find food differently from most bats, so the relationship is contrast: &ldquo;however,&rdquo;. They aren't an <i>example</i> of echolocating bats; they're the exception.")

Q(id="RW-M-04", domain="EXPR", skill="Transitions", diff=2, rule="transitions",
  passage=f"<p>Linguists classify Basque, which is spoken by several hundred thousand people in northern Spain and southwestern France, as a language isolate. {B} Basque has no demonstrated relationship to any other living language, including the Spanish and French spoken all around it.</p>",
  stem=TRANS, choices=["In other words,", "In contrast,", "Meanwhile,", "Regardless,"], answer="A",
  explain="The sentence with the blank explains what &ldquo;language isolate&rdquo; means; it says the same thing in plainer terms. That's restatement: &ldquo;In other words,&rdquo;.")

Q(id="RW-M-05", domain="EXPR", skill="Transitions", diff=2, rule="transitions",
  passage=f"<p>The first transatlantic telegraph cable, completed in 1858, carried messages painfully slowly, and it failed completely after about three weeks. {B} its brief success convinced investors that a lasting connection between Europe and North America was possible, and a durable cable was laid in 1866.</p>",
  stem=TRANS, choices=["Even so,", "As a result,", "For example,", "Likewise,"], answer="A",
  explain="The sentence before the blank gives the cable's failures; the sentence with the blank gives a positive outcome <i>despite</i> them. That's concession: &ldquo;Even so,&rdquo;. The failures didn't <i>cause</i> investors' confidence, so &ldquo;As a result&rdquo; is wrong.")

Q(id="RW-M-06", domain="EXPR", skill="Transitions", diff=2, rule="transitions",
  passage=f"<p>Planting trees along city streets lowers summer air temperatures, because the trees shade pavement that would otherwise absorb and radiate heat. {B} the trees' roots and leaves soak up rainwater that would otherwise rush into storm drains, which reduces flooding during heavy storms.</p>",
  stem=TRANS, choices=["Moreover,", "Similarly,", "Thus,", "Instead,"], answer="A",
  explain="The sentence with the blank adds a second, different benefit of street trees. That's addition: &ldquo;Moreover,&rdquo;. &ldquo;Similarly&rdquo; would need a parallel situation, not just another benefit, and nothing in the first benefit causes the second, so &ldquo;Thus&rdquo; is wrong.")

Q(id="RW-M-07", domain="EXPR", skill="Transitions", diff=2, rule="transitions",
  passage=f"<p>In a Shakespearean sonnet, the final two lines often deliver a twist that makes readers rethink the twelve lines before them. {B} many of O. Henry's short stories end with a surprise that changes the meaning of everything that came before it.</p>",
  stem=TRANS, choices=["Similarly,", "Consequently,", "In contrast,", "For instance,"], answer="A",
  explain="Both sentences describe a work that ends with a twist that reframes what came before: a true parallel, so &ldquo;Similarly,&rdquo;. O. Henry's stories aren't an <i>example</i> of sonnets, so &ldquo;For instance&rdquo; doesn't fit.")

Q(id="RW-M-08", domain="EXPR", skill="Transitions", diff=3, rule="transitions",
  passage=f"<p>One early theory held that the Moon formed elsewhere in the solar system and was later captured by Earth's gravity. Analyses of rocks returned by the Apollo missions did not support this view: the oxygen isotopes in lunar rocks closely match those in Earth's mantle, a match that would be unlikely for a body that formed far away. {B} most planetary scientists now favor the giant-impact hypothesis, in which the Moon formed from debris thrown off when a Mars-sized body collided with the young Earth.</p>",
  stem=TRANS, choices=["Instead,", "Specifically,", "For example,", "Similarly,"], answer="A",
  explain="The capture theory was rejected, and the last sentence gives the theory that replaced it. A replacement for something rejected calls for &ldquo;Instead,&rdquo;. "
          "The giant-impact hypothesis is not a detail of the capture theory (&ldquo;Specifically&rdquo;), an example of it, or a parallel to it.")

Q(id="RW-M-09", domain="EXPR", skill="Transitions", diff=2, rule="transitions",
  passage=f"<p>In 1956, physicists Tsung-Dao Lee and Chen-Ning Yang proposed that the weak nuclear force might not treat left and right identically. Within months, physicist Chien-Shiung Wu designed and carried out the experiment that confirmed their idea, and Lee and Yang received the 1957 Nobel Prize in Physics. {B} Wu herself was not included in the award, an omission that many physicists have since criticized.</p>",
  stem=TRANS, choices=["However,", "Therefore,", "Likewise,", "In addition,"], answer="A",
  explain="Wu's exclusion contrasts with the recognition her colleagues received for the idea her experiment confirmed: &ldquo;However,&rdquo;. &ldquo;In addition&rdquo; treats the omission as one more piece of the same good news.")

# ====================================================================== Rhetorical synthesis
Q(id="RW-M-10", domain="EXPR", skill="Rhetorical Synthesis", diff=1, rule="synthesis",
  passage=notes(["Bessie Coleman (1892&ndash;1926) was the first African American woman and the first Native American woman to earn a pilot's license.",
                 "Flight schools in the United States would not admit her.",
                 "She learned to fly in France and earned her license there in 1921.",
                 "She performed in air shows across the United States."]),
  stem="The student wants to explain where Coleman earned her pilot's license and why. " + SYN,
  choices=["Because flight schools in the United States would not admit her, Bessie Coleman earned her pilot's license in France in 1921.",
           "Bessie Coleman, who lived from 1892 to 1926, performed in air shows across the United States.",
           "Bessie Coleman was the first African American woman and the first Native American woman to earn a pilot's license.",
           "In 1921, Bessie Coleman became a licensed pilot who later performed in air shows."],
  answer="A",
  explain="The goal has two parts: <i>where</i> (France) and <i>why</i> (U.S. flight schools wouldn't admit her). Only the choice “Because flight schools in the United States…” gives both. The others are accurate, but none explains why she went abroad.")

Q(id="RW-M-11", domain="EXPR", skill="Rhetorical Synthesis", diff=1, rule="synthesis",
  passage=notes(["The Great Barrier Reef is the world's largest coral reef system.",
                 "It lies off the coast of Queensland, Australia.",
                 "It is made up of more than 2,900 individual reefs.",
                 "It stretches for about 2,300 kilometers."]),
  stem="The student wants to indicate the size of the Great Barrier Reef. " + SYN,
  choices=["The Great Barrier Reef, made up of more than 2,900 individual reefs, stretches for about 2,300 kilometers.",
           "The Great Barrier Reef lies off the coast of Queensland, Australia.",
           "Queensland, Australia, is home to the Great Barrier Reef.",
           "The Great Barrier Reef is a coral reef system off the coast of Australia."],
  answer="A",
  explain="The goal is <i>size</i>. Only the choice “The Great Barrier Reef, made up of…” gives size information: more than 2,900 reefs stretching about 2,300 kilometers. The others give only its location.")

Q(id="RW-M-12", domain="EXPR", skill="Rhetorical Synthesis", diff=2, rule="synthesis",
  passage=notes(["The Sahara is a desert in northern Africa.",
                 "It covers about 9.2 million square kilometers.",
                 "The Gobi is a desert in China and Mongolia.",
                 "It covers about 1.3 million square kilometers.",
                 "Winter temperatures in the Gobi can fall below &minus;40&deg;C."]),
  stem="The student wants to emphasize a difference in size between the two deserts. " + SYN,
  choices=["At about 9.2 million square kilometers, the Sahara is roughly seven times as large as the Gobi, which covers about 1.3 million square kilometers.",
           "The Sahara is in northern Africa, while the Gobi is in China and Mongolia.",
           "Winter temperatures in the Gobi, a desert in China and Mongolia, can fall below &minus;40&deg;C.",
           "Both the Sahara and the Gobi are deserts, and each covers more than a million square kilometers."],
  answer="A",
  explain="The goal is a <i>difference in size</i>. Only the choice “At about 9.2 million square kilometers, the…” compares the two areas (about seven times as large). The choice “The Sahara is in northern Africa, while…” states a difference in location, and the choice “Both the Sahara and the Gobi are…” states a similarity.")

Q(id="RW-M-13", domain="EXPR", skill="Rhetorical Synthesis", diff=2, rule="synthesis",
  passage=notes(["From 1856 to 1863, Gregor Mendel bred thousands of pea plants.",
                 "He tracked traits such as flower color and seed shape across generations.",
                 "Traits appeared in predictable ratios, such as 3 to 1.",
                 "Mendel concluded that traits are passed on as separate units, now called genes.",
                 "His work was largely ignored until 1900."]),
  stem="The student wants to present Mendel's conclusion. " + SYN,
  choices=["Mendel concluded that traits are passed from parents to offspring as separate units, which are now called genes.",
           "From 1856 to 1863, Mendel bred thousands of pea plants and tracked traits such as flower color and seed shape.",
           "In Mendel's experiments, traits appeared in predictable ratios, such as 3 to 1.",
           "Mendel's work on pea plants was largely ignored until 1900."],
  answer="A",
  explain="The goal is Mendel's <i>conclusion</i>, not his method, his data, or what happened to his work. Only the choice “Mendel concluded that traits are passed from…” states what he concluded. The 3-to-1 ratio is the evidence that led to it.")

Q(id="RW-M-14", domain="EXPR", skill="Rhetorical Synthesis", diff=2, rule="synthesis",
  passage=notes(["Louis Braille (1809&ndash;1852) lost his sight in a childhood accident.",
                 "At age 15, he developed a system of raised dots.",
                 "Each character is a cell of up to six dots.",
                 "The system allows people who are blind to read and write by touch."]),
  stem="The student wants to explain the purpose of Braille's system. " + SYN,
  choices=["Louis Braille developed his system of raised dots so that people who are blind could read and write by touch.",
           "Louis Braille, who lost his sight in a childhood accident, lived from 1809 to 1852.",
           "In the Braille system, each character is a cell of up to six raised dots.",
           "Louis Braille was only 15 years old when he developed his system."],
  answer="A",
  explain="A <i>purpose</i> answers &ldquo;what is it for?&rdquo; Only the choice “Louis Braille developed his system of raised…” says what the system does: it lets people who are blind read and write by touch. Describing how the cells work is not the same as explaining the purpose.")

Q(id="RW-M-15", domain="EXPR", skill="Rhetorical Synthesis", diff=3, rule="synthesis",
  passage=notes(["Octavia E. Butler (1947&ndash;2006) wrote the novel <i>Kindred</i> (1979).",
                 "Ursula K. Le Guin (1929&ndash;2018) wrote the novel <i>The Left Hand of Darkness</i> (1969).",
                 "Both writers won the Hugo and Nebula awards for science fiction.",
                 "Butler's fiction often explores race and power.",
                 "Le Guin's fiction often explores gender and society.",
                 "Both used imagined worlds or situations to examine real social issues."]),
  stem="The student wants to emphasize a similarity in the themes of the two writers' work. " + SYN,
  choices=["Both Octavia E. Butler and Ursula K. Le Guin used imagined worlds or situations to examine real social issues, such as race and gender.",
           "Both Octavia E. Butler and Ursula K. Le Guin won the Hugo and Nebula awards for science fiction.",
           "Butler's fiction often explores race and power, whereas Le Guin's often explores gender and society.",
           "Le Guin's <i>The Left Hand of Darkness</i> was published ten years before Butler's <i>Kindred</i>."],
  answer="A",
  explain="The goal is a similarity in <i>themes</i>. Only the choice “Both Octavia E. Butler and Ursula K. Le Guin used…” names a shared theme: using imagined settings to examine real social issues. The awards are a similarity between the writers, but not between the themes of their work, and the choice “Butler's fiction often explores race and power,…” emphasizes a difference.")

Q(id="RW-M-16", domain="EXPR", skill="Rhetorical Synthesis", diff=2, rule="synthesis",
  passage=notes(["Tu Youyou is a Chinese pharmaceutical chemist.",
                 "In the 1970s, she searched ancient Chinese medical texts for possible malaria treatments.",
                 "She identified artemisinin, a compound from the sweet wormwood plant.",
                 "Artemisinin-based drugs have saved millions of lives.",
                 "She shared the 2015 Nobel Prize in Physiology or Medicine."]),
  stem="The student wants to introduce Tu Youyou's discovery to an audience unfamiliar with it. " + SYN,
  choices=["Chinese chemist Tu Youyou discovered artemisinin, a compound from the sweet wormwood plant that is used to treat malaria.",
           "In 2015, Tu Youyou shared the Nobel Prize in Physiology or Medicine.",
           "Artemisinin-based drugs have saved millions of lives.",
           "In the 1970s, Tu Youyou searched ancient Chinese medical texts."],
  answer="A",
  explain="An unfamiliar audience needs to know <i>who</i> made the discovery, <i>what</i> it is, and what it's <i>for</i>. Only the choice “Chinese chemist Tu Youyou discovered artemisinin, a…” gives all three. The others mention the prize, the drugs, or the search without saying what was discovered.")

# ====================================================================== Boundaries
Q(id="RW-M-17", domain="SEC", skill="Boundaries", diff=1, rule="clauses",
  passage=f"<p>The Atacama Desert in northern Chile is one of the driest places on {B} some of its weather stations have never recorded a single drop of rain since record keeping began.</p>",
  stem=CONV, choices=["Earth;", "Earth,", "Earth", "Earth, which"], answer="A",
  explain="Both sides are complete sentences (&ldquo;The Atacama Desert &hellip; is one of the driest places on Earth&rdquo; and &ldquo;some of its weather stations have never recorded &hellip; rain&rdquo;), so a semicolon joins them: &ldquo;Earth;&rdquo;. "
          "A comma alone is a comma splice, no punctuation is a run-on, and &ldquo;which&rdquo; makes the second part ungrammatical.")

Q(id="RW-M-18", domain="SEC", skill="Boundaries", diff=1, rule="colon",
  passage=f"<p>Traditional Neapolitan pizza dough is famously simple. According to the association that certifies Naples-style pizzerias, it contains only four {B} flour, water, salt, and yeast.</p>",
  stem=CONV, choices=["ingredients:", "ingredients;", "ingredients, such as:", "ingredients that are:"], answer="A",
  explain="&ldquo;It contains only four ingredients&rdquo; is a complete sentence, and a list follows, so use a colon: &ldquo;ingredients:&rdquo;. "
          "A semicolon must be followed by a complete sentence. A colon can't come after &ldquo;such as&rdquo; or after a verb like &ldquo;are.&rdquo;")

Q(id="RW-M-19", domain="SEC", skill="Boundaries", diff=2, rule="nonessential",
  passage=f"<p>Bacteria can share genes with one another, not just with their offspring. As a result, bacteria {B} resistance to an antibiotic can pass the genes for that resistance to neighboring cells, even to cells of other species.</p>",
  stem=CONV, choices=["that have developed", ", that have developed", "that have developed,", ", which have developed"], answer="A",
  explain="The clause tells us <i>which</i> bacteria can pass on resistance: only those that have developed it. Essential information takes no commas: &ldquo;that have developed&rdquo;. "
          "A comma before the clause would need a matching comma after &ldquo;antibiotic,&rdquo; and a comma after &ldquo;developed&rdquo; splits the verb from its object.")

Q(id="RW-M-20", domain="SEC", skill="Boundaries", diff=2, rule="clauses",
  passage=f"<p>Biologist Kenneth Lohmann wanted to know how newly hatched loggerhead sea turtles find their way across the open {B} experiments showed that the hatchlings can detect both the angle and the strength of Earth's magnetic field.</p>",
  stem=CONV, choices=["ocean. His", "ocean? His", "ocean, his", "ocean his"], answer="A",
  explain="&ldquo;Lohmann wanted to know how &hellip; turtles find their way&rdquo; <i>reports</i> a question, but the sentence itself is a statement, so it ends with a period: &ldquo;ocean. His&rdquo;. "
          "A question mark is only for a direct question (&ldquo;How do turtles find their way?&rdquo;). The comma version is a splice, and no punctuation is a run-on.")

Q(id="RW-M-21", domain="SEC", skill="Boundaries", diff=2, rule="however",
  passage=f"<p>Hummingbirds have one of the highest metabolic rates of any animal relative to their body {B} to survive cold nights without food, many species enter torpor, a deep, sleep-like state in which body temperature and heart rate drop sharply.</p>",
  stem=CONV, choices=["size; consequently,", "size, consequently,", "size consequently,", "size, consequently"], answer="A",
  explain="&ldquo;Consequently&rdquo; can't join two complete sentences with commas alone. Put a semicolon before it and a comma after: &ldquo;size; consequently,&rdquo;. The versions with only commas are comma splices, and &ldquo;size consequently,&rdquo; with no punctuation is a run-on.")

Q(id="RW-M-22", domain="SEC", skill="Form, Structure, and Sense", diff=2, rule="possessive",
  passage=f"<p>Two research teams, one in Brazil and one in Kenya, independently tested the same drought-resistant variety of beans. Both {B} findings were published in the same issue of a scientific journal, and the results were strikingly similar.</p>",
  stem=CONV, choices=["teams'", "team's", "teams", "teams's"], answer="A",
  explain="The findings belong to the teams (more than one, as &ldquo;Both&rdquo; shows), so use the plural possessive: &ldquo;teams'&rdquo;. &ldquo;team's&rdquo; is singular, and &ldquo;teams&rdquo; with no apostrophe isn't possessive.")

Q(id="RW-M-23", domain="SEC", skill="Boundaries", diff=3, rule="nonessential",
  passage=f"<p>Ada Lovelace's notes on Charles Babbage's proposed Analytical {B} which she published in 1843 as an appendix to her translation of an Italian engineer's article about the machine, include what is often described as the first published computer program.</p>",
  stem=CONV, choices=["Engine,", "Engine", "Engine&mdash;", "Engine;"], answer="A",
  explain="&ldquo;which she published in 1843 &hellip; about the machine&rdquo; is extra information, and it closes with the comma before &ldquo;include.&rdquo; So it must open with a comma: &ldquo;Engine,&rdquo;. "
          "A dash would mismatch the closing comma, and a semicolon would cut the subject (&ldquo;notes&rdquo;) off from its verb (&ldquo;include&rdquo;).")

# ====================================================================== Form, Structure, and Sense
Q(id="RW-M-24", domain="SEC", skill="Form, Structure, and Sense", diff=1, rule="pronoun",
  passage=f"<p>One city's symphony orchestra announced on Monday that {B} next season will include three new works by living composers, along with free concerts in neighborhood parks.</p>",
  stem=CONV, choices=["its", "their", "it's", "they're"], answer="A",
  explain="&ldquo;Orchestra&rdquo; is a single group, so the possessive pronoun is &ldquo;its&rdquo;. &ldquo;It's&rdquo; means &ldquo;it is,&rdquo; and &ldquo;their&rdquo; is plural.")

Q(id="RW-M-25", domain="SEC", skill="Form, Structure, and Sense", diff=1, rule="agreement",
  passage=f"<p>Food labels are easy to read once you know how they are organized. On most packaged foods, the list of ingredients {B} ordered by weight, with the heaviest ingredient first.</p>",
  stem=CONV, choices=["is", "are", "were", "have been"], answer="A",
  explain="The subject is &ldquo;the list,&rdquo; which is singular. &ldquo;Of ingredients&rdquo; is a prepositional phrase and doesn't change the subject. So the verb is &ldquo;is&rdquo;.")

Q(id="RW-M-26", domain="SEC", skill="Form, Structure, and Sense", diff=1, rule="tense",
  passage=f"<p>The Apollo 11 mission launched from Florida on July 16, 1969. Four days later, astronauts Neil Armstrong and Buzz Aldrin {B} the first people to walk on the surface of the Moon.</p>",
  stem=CONV, choices=["became", "become", "have become", "will become"], answer="A",
  explain="The event happened at a specific time in the past (July 1969), so use the simple past: &ldquo;became&rdquo;. &ldquo;Have become&rdquo; is for something that continues into the present.")

Q(id="RW-M-27", domain="SEC", skill="Form, Structure, and Sense", diff=1, rule="modifier",
  passage=f"<p>The beach was nearly empty at sunrise except for a few gulls hunting in the shallows. Walking along the waterline with her camera, {B} just beyond the breaking waves.</p>",
  stem=CONV, choices=["Ana spotted a pod of dolphins", "a pod of dolphins was spotted by Ana", "the dolphins were spotted by Ana", "there was a pod of dolphins that Ana spotted"], answer="A",
  explain="Who was walking along the waterline with a camera? Ana, so her name must come right after the comma: &ldquo;Ana spotted a pod of dolphins&rdquo;. The other choices make it sound as if the dolphins were walking with a camera.")

Q(id="RW-M-28", domain="SEC", skill="Form, Structure, and Sense", diff=2, rule="agreement",
  passage=f"<p>Antarctica's ice sheet hides a surprising amount of liquid water. Beneath the ice {B} hundreds of lakes, the largest of which, Lake Vostok, is roughly the size of Lake Ontario.</p>",
  stem=CONV, choices=["lie", "lies", "has lain", "is lying"], answer="A",
  explain="The sentence is inverted: the subject comes after the verb. What lies beneath the ice? &ldquo;Hundreds of lakes,&rdquo; which is plural, so the verb is &ldquo;lie&rdquo;. &ldquo;The ice&rdquo; is in a prepositional phrase and can't be the subject.")

Q(id="RW-M-29", domain="SEC", skill="Form, Structure, and Sense", diff=3, rule="tense",
  passage=f"<p>By the time she died in 1934, Marie Curie, who shared the 1903 Nobel Prize in Physics and then won the 1911 Nobel Prize in Chemistry on her own, {B} the first person to win Nobel Prizes in two different sciences, a distinction that no one else has matched.</p>",
  stem=CONV, choices=["had become", "has become", "becomes", "is becoming"], answer="A",
  explain="&ldquo;By the time she died in 1934&rdquo; sets a point in the past, and becoming a two-time winner happened before it. An action completed before another past event takes the past perfect: &ldquo;had become&rdquo;. "
          "&ldquo;Has become&rdquo; connects to the present, which doesn't fit an event that ended in 1934.")

# ====================================================================== Craft and Structure
Q(id="RW-M-30", domain="CRAFT", skill="Words in Context", diff=1, rule="wordsincontext",
  passage=f"<p>Although the bridge's unusual design was {B} when it was first proposed, critics who had called it impractical were won over once engineers demonstrated that a scale model could support many times its expected load.</p>",
  stem=WORD, choices=["controversial", "admired", "ignored", "inexpensive"], answer="A",
  explain="&ldquo;Although&rdquo; sets up a contrast with critics later being won over, so at first the design must have been criticized and debated: &ldquo;controversial&rdquo;. If it had been admired, no one would have needed winning over.")

Q(id="RW-M-31", domain="CRAFT", skill="Words in Context", diff=2, rule="wordsincontext",
  passage=f"<p>The archivist's catalog of the collection was so {B} that researchers could locate a single letter among thousands of boxes in minutes: every item was numbered, dated, and cross-referenced by sender and recipient.</p>",
  stem=WORD, choices=["meticulous", "ambiguous", "provisional", "extravagant"], answer="A",
  explain="After the colon, the text explains that every item was numbered, dated, and cross-referenced. That describes extreme care and precision: &ldquo;meticulous&rdquo;.")

Q(id="RW-M-32", domain="CRAFT", skill="Words in Context", diff=2, rule="wordsincontext",
  passage="<p>The following text is from Jane Austen's 1815 novel <i>Emma</i>.</p><p>Emma Woodhouse, handsome, clever, and rich, with a comfortable home and happy disposition, seemed to unite some of the best blessings of existence; and had lived nearly twenty-one years in the world with very little to distress or vex her.</p>",
  stem="As used in the text, what does the word &ldquo;unite&rdquo; most nearly mean?",
  choices=["combine", "marry", "reconcile", "organize"], answer="A",
  explain="Emma has many advantages at once (looks, intelligence, wealth, a good home, a happy nature), so she seems to bring together, or &ldquo;combine,&rdquo; many of life's blessings in one person. "
          "&ldquo;Marry&rdquo; is a common meaning of &ldquo;unite&rdquo; that doesn't fit blessings, and nothing needed reconciling.")

Q(id="RW-M-33", domain="CRAFT", skill="Words in Context", diff=3, rule="wordsincontext",
  passage=f"<p>The restoration of the wetland was meant to bring back native grasses and the birds that depend on them. In her report on the project's first three years, the ecologist hired to evaluate it offered only a {B} endorsement. She praised the return of several native grasses and noted that two bird species had begun nesting on the site again, but she cautioned that invasive reeds were spreading along the northern edge and that at least two more years of monitoring would be needed before the project could be called a success.</p>",
  stem=WORD, choices=["qualified", "certified", "competent", "eligible"], answer="A",
  explain="The ecologist praises some results but adds serious reservations (spreading reeds, more monitoring needed). An endorsement with limits is &ldquo;qualified&rdquo;. "
          "The other choices are synonyms for the <i>other</i> meaning of &ldquo;qualified&rdquo; (having the right credentials), which is the trap.")

Q(id="RW-M-34", domain="CRAFT", skill="Text Structure and Purpose", diff=2, rule="structure",
  passage="<p>For decades, loggers cleared the Pacific yew from forests in the northwestern United States as a worthless &ldquo;trash tree.&rdquo; In the 1960s, however, a government program that screened plant extracts for anticancer activity found that the yew's bark contained a compound, later named paclitaxel, that stops cancer cells from dividing. The once-ignored tree became so valuable that conservationists worried it would be stripped from the forests, a concern that faded only after chemists found ways to make the drug from more plentiful sources.</p>",
  stem="Which choice best describes the overall structure of the text?",
  choices=["It describes how a plant came to be valued very differently, then presents a problem that this change created and how the problem was eased.",
           "It explains how a cancer drug works, then compares it with other cancer drugs made from plants.",
           "It presents a debate between loggers and conservationists, then explains which side scientists supported.",
           "It describes a scientific discovery, then argues that the discovery was less important than it first seemed."],
  answer="A",
  explain="The text moves from &ldquo;trash tree&rdquo; to valuable source of a cancer drug (a change in how the plant was valued), then to the overharvesting worry that change caused, and finally to how that worry faded. "
          "The text never compares drugs, presents a debate, or downplays the discovery.")

Q(id="RW-M-35", domain="CRAFT", skill="Text Structure and Purpose", diff=1, rule="structure",
  passage="<p>Many people picture a glacier as a frozen, motionless mass of ice. In fact, glaciers flow. Under the pressure of its own enormous weight, the ice deep inside a glacier slowly deforms, like extremely thick putty, and the whole glacier may also slide over a thin layer of meltwater at its base. Some of the fastest glaciers in Greenland have moved as much as 40 meters in a single day.</p>",
  stem="Which choice best states the main purpose of the text?",
  choices=["To correct a common misconception about glaciers by explaining how they move",
           "To argue that glaciers in Greenland are melting faster than glaciers elsewhere",
           "To compare the movement of glacier ice with the movement of other solids",
           "To describe the conditions under which glaciers first form"],
  answer="A",
  explain="The text opens with a common belief (glaciers are motionless), says it's wrong (&ldquo;In fact, glaciers flow&rdquo;), and explains the two ways glaciers move. "
          "The Greenland figure illustrates speed; it isn't about melting, and the text never explains how glaciers form.")

Q(id="RW-M-36", domain="CRAFT", skill="Text Structure and Purpose", diff=3, rule="structure",
  passage="<p>Mapmakers have long known that every flat map of Earth distorts something. The Mercator projection, published in 1569, preserves the angles between directions, which made it invaluable to sailors steering a constant compass course. That same property, however, forces the map to stretch regions more and more as they approach the poles, so that Greenland appears about as large as Africa, even though Africa is roughly fourteen times larger. Later projections, such as the Gall-Peters projection, preserve the relative sizes of regions instead, but only by distorting their shapes. Each projection, in other words, reflects a choice about which kind of accuracy matters most.</p>",
  stem="Which choice best describes the function of the third sentence in the overall structure of the text?",
  choices=["It identifies a drawback of the feature that the previous sentence presents as an advantage.",
           "It offers evidence that the Mercator projection was more accurate than sailors realized.",
           "It explains why later mapmakers abandoned the Mercator projection entirely.",
           "It introduces the main claim of the text, which the rest of the text supports with examples."],
  answer="A",
  explain="The second sentence praises the Mercator projection's preserved angles; the third (&ldquo;That same property, however&hellip;&rdquo;) shows the cost of that same feature, the stretching near the poles. "
          "The text's main claim comes first and last (every map distorts something; each reflects a choice), and it never says Mercator was abandoned.")

Q(id="RW-M-37", domain="CRAFT", skill="Cross-Text Connections", diff=2, rule="crosstext",
  passage="<p class='txtlabel'>Text 1</p><p>Some managers argue that working from home lowers employees' productivity. Without a supervisor nearby and without the structure of an office, they reason, workers are easily distracted and get less done.</p>"
          "<p class='txtlabel'>Text 2</p><p>In a 2015 study, economists randomly assigned some call-center employees at a large Chinese travel company to work from home for nine months while others stayed in the office. The employees who worked from home completed about 13 percent more work, partly because they took fewer breaks and sick days.</p>",
  stem="Based on the texts, how would the economists in Text 2 most likely respond to the reasoning in Text 1?",
  choices=["By pointing out that, at least for some kinds of work, working from home has been found to increase productivity",
           "By agreeing that employees who work from home are more easily distracted than office workers",
           "By arguing that every company should require its employees to work from home",
           "By suggesting that productivity is impossible to measure reliably"],
  answer="A",
  explain="Text 1 predicts that working from home lowers productivity. The Text 2 study found the opposite for call-center workers, so the economists would offer it as a counterexample, with the modest scope (&ldquo;at least for some kinds of work&rdquo;) that one study supports. "
          "Requiring every company to switch overstates what one study shows, and the study did measure productivity.")

Q(id="RW-M-38", domain="CRAFT", skill="Cross-Text Connections", diff=3, rule="crosstext",
  passage="<p class='txtlabel'>Text 1</p><p>In 2018, a team of researchers dated thin mineral crusts that had formed on top of red cave paintings in three Spanish caves. The crusts were at least 64,000 years old, so the paintings beneath them must be older still. Because modern humans are not known to have reached Europe until tens of thousands of years later, the researchers concluded that Neanderthals made the paintings.</p>"
          "<p class='txtlabel'>Text 2</p><p>Other scientists have questioned the dates. The method the team used measures the decay of uranium in the crusts, and if water later washed some of the uranium out, the crusts would appear older than they really are.</p>",
  stem="Based on the texts, how would the scientists in Text 2 most likely respond to the conclusion in Text 1?",
  choices=["They would argue that the conclusion rests on age estimates that may be too old.",
           "They would argue that the paintings were made by modern humans who reached Europe earlier than previously thought.",
           "They would agree with the conclusion but question whether the markings should be considered paintings.",
           "They would argue that mineral crusts cannot form on top of cave paintings."],
  answer="A",
  explain="Text 1's conclusion depends on the crusts being at least 64,000 years old. Text 2 says the dating method can make crusts look older than they are, so its scientists would say the conclusion may rest on dates that are too old. "
          "Text 2 doesn't say who made the paintings or deny that crusts formed; it questions only the dates.")

Q(id="RW-M-39", domain="CRAFT", skill="Cross-Text Connections", diff=3, rule="crosstext",
  passage="<p class='txtlabel'>Text 1</p><p>In the ninth century CE, many of the great Maya cities of the southern lowlands were abandoned. Historians have traditionally explained this collapse as the result of political causes: rivalries between dynasties, constant warfare, and rulers who lost the confidence of their people.</p>"
          "<p class='txtlabel'>Text 2</p><p>Layers of sediment from Lake Chichancanab, in Mexico's Yucat&aacute;n Peninsula, record the region's past climate. Analyses of these layers indicate that rainfall dropped by roughly 40 to 50 percent during the period of the collapse. A drought that severe would have caused repeated crop failures, which could have deepened the very conflicts that historians describe.</p>",
  stem="Based on the texts, how would the author of Text 2 most likely characterize the explanation in Text 1?",
  choices=["As incomplete, because it overlooks an environmental factor that may have contributed to the political problems it describes",
           "As mistaken, because the evidence shows that warfare played no role in the collapse",
           "As fully adequate, because environmental evidence cannot explain historical events",
           "As exaggerated, because the Maya cities were not actually abandoned"],
  answer="A",
  explain="Text 2 doesn't reject the political causes; its last sentence says the drought &ldquo;could have deepened the very conflicts that historians describe.&rdquo; So it treats Text 1's account as incomplete rather than wrong. "
          "Saying warfare played no role overstates Text 2, and Text 2 never questions that the cities were abandoned.")

# ====================================================================== Information and Ideas
Q(id="RW-M-40", domain="INFO", skill="Command of Evidence", diff=2, rule="evidence",
  passage="<p><i>Narrative of the Life of Frederick Douglass, an American Slave</i> is an 1845 autobiography by Frederick Douglass. In the book, Douglass presents learning to read as the turning point at which he first understood how he might one day become free.</p>",
  stem="Which quotation from the <i>Narrative</i> most effectively illustrates the claim?",
  choices=["&ldquo;From that moment, I understood the pathway from slavery to freedom.&rdquo;",
           "&ldquo;I have no accurate knowledge of my age, never having seen any authentic record containing it.&rdquo;",
           "&ldquo;I was born in Tuckahoe, near Hillsborough, and about twelve miles from Easton, in Talbot county, Maryland.&rdquo;",
           "&ldquo;My mother and I were separated when I was but an infant&mdash;before I knew her as my mother.&rdquo;"],
  answer="A",
  explain="The claim is about a turning point when Douglass understood how he might become free. The quotation about a &ldquo;moment&rdquo; when he understood &ldquo;the pathway from slavery to freedom&rdquo; shows exactly that (it comes right after he realizes why reading was kept from him). "
          "The other quotations describe his birth, his age, and his separation from his mother, not freedom.")

Q(id="RW-M-41", domain="INFO", skill="Command of Evidence", diff=3, rule="evidence",
  passage="<p>After wolves were reintroduced to Yellowstone National Park in 1995, willow shrubs along some of the park's streams began to grow taller for the first time in decades. Some ecologists attribute the recovery to a &ldquo;landscape of fear.&rdquo; In their view, wolves did more than reduce the number of elk, which eat young willows: they also changed elk behavior. Elk, the ecologists propose, began avoiding places where approaching wolves would be hard to see or escape, such as narrow stream banks hemmed in by steep slopes, and those are the places where willows recovered.</p>",
  stem=SUPPORT.format("ecologists' proposal"),
  choices=["Among streamside sites with similar numbers of elk, willows grew taller at sites with limited views and escape routes than at sites with open views.",
           "The number of elk in the park declined steadily in the years after wolves were reintroduced.",
           "Willows grew taller at streamside sites in years with above-average rainfall than in dry years.",
           "Elk in the park eat a wide variety of plants besides willows, including grasses and aspen."],
  answer="A",
  explain="The proposal is about elk <i>behavior</i>: elk avoid risky places, so willows recover there even if elk numbers don't change. Holding elk numbers constant and finding taller willows only at risky sites isolates that behavioral effect. "
          "A drop in elk numbers could explain the recovery without any change in behavior, so it doesn't specifically support the proposal. Rainfall and elk diet don't address it.")

Q(id="RW-M-42", domain="INFO", skill="Command of Evidence", diff=2, rule="evidence",
  passage="<p>Poison dart frogs, which live in the rainforests of Central and South America, are toxic, and many species are brightly colored in shades of blue, yellow, or red. Biologists have long hypothesized that the bright colors serve as a warning: predators that become sick after eating one brightly colored frog learn to avoid similar-looking frogs in the future.</p>",
  stem=WEAKEN.format("biologists' hypothesis"),
  choices=["Birds that had become sick after eating a toxic, brightly colored frog later attacked brightly colored frog models just as often as dull-colored ones.",
           "Some species of poison dart frogs are more toxic than others.",
           "Brightly colored frogs are easier for human researchers to find in the forest than dull-colored frogs are.",
           "Predators that had never encountered poison dart frogs attacked brightly colored and dull-colored frog models at similar rates."],
  answer="A",
  explain="The hypothesis says predators <i>learn</i> to avoid bright colors after a bad experience. If birds that had been sickened kept attacking bright models as often as dull ones, they didn't learn that avoidance, which weakens the hypothesis. "
          "Inexperienced predators attacking both equally is what the hypothesis predicts, since they haven't learned yet. Differences in toxicity or how easily people spot the frogs are irrelevant.")

Q(id="RW-M-43", domain="INFO", skill="Command of Evidence", diff=1, rule="quant",
  passage="<p>A librarian at a branch library tracked how many print books and e-books were borrowed each year. She claims that the number of e-books borrowed increased every year from 2019 to 2022.</p>"
          + T + "<tr><th>Year</th><th>Print books borrowed</th><th>E-books borrowed</th></tr>"
          "<tr><td>2019</td><td>4,200</td><td>1,100</td></tr><tr><td>2020</td><td>3,900</td><td>2,300</td></tr>"
          "<tr><td>2021</td><td>3,700</td><td>2,900</td></tr><tr><td>2022</td><td>3,650</td><td>3,400</td></tr></table>",
  stem="Which choice most effectively uses data from the table to support the librarian's claim?",
  choices=["E-book loans rose from 1,100 in 2019 to 2,300 in 2020, 2,900 in 2021, and 3,400 in 2022.",
           "Print book loans fell from 4,200 in 2019 to 3,650 in 2022.",
           "In 2022, the library lent 3,650 print books and 3,400 e-books.",
           "In every year from 2019 to 2022, more print books than e-books were borrowed."],
  answer="A",
  explain="The claim is that e-book loans increased <i>every year</i>, so the support must show each year's e-book number going up. Only the choice “E-book loans rose from 1,100 in 2019…” does: 1,100, then 2,300, 2,900, and 3,400. "
          "The other choices are accurate but describe print books or a single year.")

Q(id="RW-M-44", domain="INFO", skill="Command of Evidence", diff=2, rule="quant",
  passage="<p>A city's environmental office reported how much of each material collected from households was recycled in 2015 and 2023. A council member claims that the recycling rate for plastic more than doubled over that period, yet plastic was still recycled at a lower rate than any other material in the report.</p>"
          + T + "<tr><th>Material</th><th>2015 (% recycled)</th><th>2023 (% recycled)</th></tr>"
          "<tr><td>Paper</td><td>52</td><td>61</td></tr><tr><td>Plastic</td><td>9</td><td>21</td></tr>"
          "<tr><td>Glass</td><td>33</td><td>30</td></tr><tr><td>Metal</td><td>40</td><td>48</td></tr></table>",
  stem="Which choice most effectively uses data from the table to support the council member's claim?",
  choices=["The plastic recycling rate rose from 9% in 2015 to 21% in 2023, but in 2023 it was still below the rates for paper (61%), glass (30%), and metal (48%).",
           "The plastic recycling rate rose from 9% in 2015 to 21% in 2023, the largest increase of any material.",
           "In 2023, paper had the highest recycling rate of any material, at 61%.",
           "The glass recycling rate fell from 33% in 2015 to 30% in 2023."],
  answer="A",
  explain="The claim has two parts: plastic's rate more than doubled, <i>and</i> it stayed the lowest. Only the choice “The plastic recycling rate rose from 9% in 2015 to 21% in 2023, but…” supports both (9% to 21%, and 21% is below every other 2023 rate). "
          "The choice “The plastic recycling rate rose from 9% in 2015 to 21% in 2023, the…” shows the increase but not that plastic stayed lowest.")

Q(id="RW-M-45", domain="INFO", skill="Command of Evidence", diff=3, rule="quant",
  passage="<p>A student grew bean plants in three types of soil, giving half the plants in each soil type a fertilizer and the other half none, and measured their growth after six weeks. The student concludes that the fertilizer's effect on growth depended strongly on the type of soil.</p>"
          + T + "<tr><th>Soil type</th><th>Without fertilizer (cm)</th><th>With fertilizer (cm)</th></tr>"
          "<tr><td>Sandy</td><td>12</td><td>21</td></tr><tr><td>Loam</td><td>18</td><td>24</td></tr><tr><td>Clay</td><td>15</td><td>16</td></tr></table>",
  stem="Which choice most effectively uses data from the table to support the student's conclusion?",
  choices=["In sandy soil, fertilized plants grew 9 centimeters more than unfertilized plants, whereas in clay soil they grew only 1 centimeter more.",
           "Fertilized plants grew more than unfertilized plants in all three types of soil.",
           "Unfertilized plants grew the most in loam, reaching 18 centimeters.",
           "Fertilized plants in loam grew 24 centimeters, more than any other group of plants."],
  answer="A",
  explain="&ldquo;Depended on the type of soil&rdquo; means the fertilizer's <i>effect</i> (the difference it made) varied from soil to soil. Only the choice “In sandy soil, fertilized plants grew 9…” compares those effects: 9 centimeters in sandy soil but just 1 in clay. "
          "Fertilized plants growing more in every soil shows the fertilizer helped, not that its effect varied, and the choices “Unfertilized plants grew the most in loam,…” and “Fertilized plants in loam grew 24 centimeters,…” describe single groups.")

Q(id="RW-M-46", domain="INFO", skill="Inferences", diff=1, rule="inference",
  passage=f"<p>Sloths move so slowly that algae grow in their fur, giving them a greenish tint. In the forest canopy where sloths live, this greenish coloring makes them harder to pick out among the leaves. Since harpy eagles, one of the sloth's main predators, hunt largely by sight, the algae in a sloth's fur {B}</p>",
  stem=INFER,
  choices=["may help protect the sloth from predators.", "provide the sloth with most of its food.", "make the sloth move even more slowly.", "attract harpy eagles to the forest canopy."],
  answer="A",
  explain="The text links the algae to camouflage, and camouflage to a predator that hunts by sight. The modest conclusion is that the algae &ldquo;may help protect the sloth from predators.&rdquo; Nothing in the text is about food or movement.")

Q(id="RW-M-47", domain="INFO", skill="Inferences", diff=2, rule="inference",
  passage=f"<p>When snow falls on Antarctica and is slowly compressed into ice, tiny bubbles of air become trapped inside, preserving samples of the atmosphere from the time the snow fell. Because each year's snow is buried under later snowfall, deeper ice is older ice, and the deepest ice cores drilled in Antarctica contain ice about 800,000 years old. Measurements of the carbon dioxide in these bubbles therefore {B}</p>",
  stem=INFER,
  choices=["allow scientists to reconstruct how carbon dioxide levels in the atmosphere changed over the past 800,000 years.",
           "prove that carbon dioxide levels have never been higher than they are today.",
           "show that more snow fell on Antarctica in the past than falls today.",
           "indicate that the oldest ice in Antarctica is younger than 800,000 years."],
  answer="A",
  explain="Bubbles preserve old air, and deeper ice is older, back to about 800,000 years. So measuring the carbon dioxide in the bubbles lets scientists track how its level changed over that span. "
          "&ldquo;Prove&rdquo; about today's levels goes beyond the text, which says nothing about today, and nothing is said about how much snow fell.")

Q(id="RW-M-48", domain="INFO", skill="Inferences", diff=3, rule="inference",
  passage=f"<p>Biologists studying medium ground finches on Daphne Major, a small island in the Gal&aacute;pagos, measured the birds' beaks before and after a severe drought in 1977. During the drought, small, soft seeds became scarce, and the remaining food consisted mostly of large, hard seeds that only birds with deep beaks could crack open. Many finches died. The survivors had beaks about 4 percent deeper, on average, than the population had before the drought, and the offspring of those survivors also had deeper beaks than birds hatched before the drought. Taken together, these findings suggest that {B}</p>",
  stem=INFER,
  choices=["the drought produced an inherited shift in the population's average beak depth.",
           "individual finches grew deeper beaks during the drought in order to crack hard seeds.",
           "finches with deep beaks are better suited than other finches to every environment.",
           "large, hard seeds became more abundant on the island during the drought."],
  answer="A",
  explain="Birds with deep beaks were more likely to survive, and their offspring inherited deep beaks, so the population's average changed and the change was passed on: an inherited shift. "
          "Nothing suggests that individual birds' beaks grew during the drought; the change came from which birds survived. &ldquo;Every environment&rdquo; is too broad, and large seeds were what remained, not more abundant.")

Q(id="RW-M-49", domain="INFO", skill="Central Ideas and Details", diff=1, rule="mainidea",
  passage="<p>The Komodo dragon, found on a few islands in Indonesia, is the largest living lizard, growing up to 3 meters long. Despite its size, it rarely chases its prey. Instead, it waits beside a trail until a deer or pig passes, then lunges. Its bite delivers venom that keeps blood from clotting, so even an animal that escapes may soon weaken and be tracked down.</p>",
  stem=MAIN,
  choices=["The Komodo dragon is a large lizard that hunts effectively by ambushing prey and relying on its venom.",
           "The Komodo dragon is found only on a few islands in Indonesia.",
           "Komodo dragons are the largest lizards in the world, growing up to 3 meters long.",
           "Deer and pigs often escape from Komodo dragons."],
  answer="A",
  explain="Most of the text describes how the Komodo dragon hunts: ambush, then venom that weakens prey. The choice “The Komodo dragon is a large lizard…” covers the whole text. Its location and its size are single details, and the text says escaped prey may still be tracked down.")

Q(id="RW-M-50", domain="INFO", skill="Central Ideas and Details", diff=2, rule="mainidea",
  passage="<p>The following text is from Louisa May Alcott's 1868 novel <i>Little Women</i>.</p>"
          "<p>&ldquo;Christmas won't be Christmas without any presents,&rdquo; grumbled Jo, lying on the rug.</p>"
          "<p>&ldquo;It's so dreadful to be poor!&rdquo; sighed Meg, looking down at her old dress.</p>"
          "<p>&ldquo;I don't think it's fair for some girls to have plenty of pretty things, and other girls nothing at all,&rdquo; added little Amy, with an injured sniff.</p>"
          "<p>&ldquo;We've got Father and Mother, and each other,&rdquo; said Beth contentedly from her corner.</p>",
  stem=MAIN,
  choices=["While three of the sisters complain about being poor, the fourth points out what they still have.",
           "The sisters are excited about the presents they expect to receive for Christmas.",
           "Amy is the only sister who feels that the family's situation is unfair.",
           "The sisters argue about how to spend the little money the family has."],
  answer="A",
  explain="Jo, Meg, and Amy each complain about having no money or pretty things, and Beth answers that they have their parents and one another. The choice “While three of the sisters complain about…” captures that contrast. "
          "There are no presents to expect, Jo and Meg complain too, and no one discusses how to spend money.")

Q(id="RW-M-51", domain="INFO", skill="Central Ideas and Details", diff=3, rule="mainidea",
  passage="<p>In the late 1940s, geochemist Clair Patterson set out to determine the age of Earth by measuring lead in tiny samples of ancient rock and, later, meteorites. His early measurements made no sense: his samples kept showing far more lead than they should have. Patterson traced the problem to contamination. Lead was everywhere, in the air, the water, and the dust of his laboratory, so he built one of the first ultraclean laboratories to keep it out. In 1956 he published an age for Earth of about 4.55 billion years, a figure still accepted today. The contamination puzzle stayed with him, though. He went on to show that most of the lead in the environment came from leaded gasoline, and his decades of campaigning helped lead to the fuel's eventual ban.</p>",
  stem=MAIN,
  choices=["A problem that Patterson encountered while measuring Earth's age led him both to solve that problem and to expose a widespread environmental hazard.",
           "Patterson's estimate of Earth's age is still accepted today.",
           "Lead contamination made it impossible for scientists in the 1940s to measure the age of Earth.",
           "Leaded gasoline was banned because it interfered with scientific measurements."],
  answer="A",
  explain="The text follows one thread: contamination first blocked Patterson's measurement, he solved it to date Earth, and the same puzzle led him to expose lead pollution from gasoline. The choice “A problem that Patterson encountered while measuring…” covers all of that. "
          "The accepted age is one detail; contamination didn't make the measurement impossible (he succeeded), and the gasoline ban was about pollution, not lab measurements.")
