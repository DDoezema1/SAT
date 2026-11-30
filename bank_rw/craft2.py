"""Craft and Structure, second batch (ids RW-CB-xx): words in context, purpose and
structure, and cross-text questions. Keyed choice first; the app shuffles choices."""
from .questions import Q, B, WORD

_n = [0]
MEAN = "As used in the text, what does the {} &ldquo;{}&rdquo; most nearly mean?"
PURPOSE = "Which choice best states the main purpose of the text?"
STRUCT = "Which choice best describes the overall structure of the text?"
UFUNC = "Which choice best describes the function of the underlined sentence in the text as a whole?"
X2 = "Based on the texts, how would the author of Text 2 most likely respond to the {} in Text 1?"


def _q(skill, rule, diff, passage, stem, choices, explain):
    _n[0] += 1
    Q(id=f"RW-CB-{_n[0]:02d}", domain="CRAFT", skill=skill, diff=diff, rule=rule,
      passage=passage, stem=stem, choices=choices, answer="A", explain=explain)


def WC(diff, text, choices, explain):
    _q("Words in Context", "wordsincontext", diff, "<p>" + text.replace("{B}", B) + "</p>", WORD, choices, explain)


def WN(diff, text, word, choices, explain, kind="word"):
    _q("Words in Context", "wordsincontext", diff, text, MEAN.format(kind, word), choices, explain)


def ST(diff, text, stem, choices, explain):
    _q("Text Structure and Purpose", "structure", diff, text, stem, choices, explain)


def XT(diff, t1, t2, stem, choices, explain):
    _q("Cross-Text Connections", "crosstext", diff,
       f"<p class='txtlabel'>Text 1</p><p>{t1}</p><p class='txtlabel'>Text 2</p><p>{t2}</p>", stem, choices, explain)


# ====================================================================== words in context (fill in)
WC(1, "Doctors had expected the new medication to work quickly, but its effects turned out to be {B}: most patients showed no improvement at all until the third week of treatment.",
   ["gradual", "immediate", "permanent", "harmful"],
   "&ldquo;gradual&rdquo; fits the clue after the colon: no improvement until the third week means the effects came on slowly. &ldquo;Immediate&rdquo; is the opposite of what the text describes.")
WC(1, "The bakery's owner is known throughout the neighborhood as {B}: at the end of every day, she gives whatever bread is left to a shelter down the street.",
   ["generous", "cautious", "punctual", "secretive"],
   "&ldquo;generous&rdquo; matches the example after the colon, giving away her leftover bread every day.")
WC(1, "Because the island's only bridge was closed for repairs expected to take about three months, residents had to rely on a {B} ferry service that the city set up for the summer months.",
   ["temporary", "historic", "luxurious", "private"],
   "&ldquo;temporary&rdquo; fits because the ferry was set up only for the summer, while the bridge was being repaired.")
WC(1, "The vote on the downtown parking plan was closely watched. The mayor's plan received {B} support from the city council: all nine members voted for it, including several who usually oppose her proposals.",
   ["unanimous", "tentative", "partisan", "declining"],
   "&ldquo;unanimous&rdquo; is right because all nine members voted yes. &ldquo;Partisan&rdquo; would mean support from one side only, but even her usual opponents voted for it.")
WC(2, "The historian's account of the battle is notably {B}: rather than praising either army, she presents the strengths and failures of both sides with equal care.",
   ["evenhanded", "sentimental", "fragmentary", "exaggerated"],
   "&ldquo;evenhanded&rdquo; matches the explanation after the colon: she treats both sides with equal care rather than favoring one.")
WC(2, "Early reports predicted that the new bridge would cost about $40 million, but engineers later found these estimates to be far too {B}; by the time the bridge opened, its cost had passed $90 million.",
   ["optimistic", "detailed", "alarming", "precise"],
   "&ldquo;optimistic&rdquo; fits because the estimates were much lower than the real cost: they assumed things would go better than they did. &ldquo;Alarming&rdquo; would mean the estimates were too high.")
WC(2, "The scientist was careful not to {B} her results. In interviews, she described the drug's effect as &ldquo;modest but real&rdquo; and declined to call it a breakthrough.",
   ["overstate", "conceal", "replicate", "dismiss"],
   "&ldquo;overstate&rdquo; fits: describing the effect as &ldquo;modest&rdquo; and refusing to call it a breakthrough shows she avoided exaggerating. She did discuss the results, so she didn't conceal or dismiss them.")
WC(2, "Unlike her earlier novels, which sprawl across hundreds of pages and dozens of characters, the author's latest book is strikingly {B}: it follows a single family over a single weekend in fewer than 200 pages.",
   ["compact", "ambitious", "chaotic", "conventional"],
   "&ldquo;compact&rdquo; matches the contrast with the earlier novels that &ldquo;sprawl&rdquo; and the details after the colon: one family, one weekend, under 200 pages.")
WC(2, "The biologists had proposed that this effect appears in all mammals. New data from more than a hundred species did not overturn the biologists' theory, but the data did {B} it, showing that the effect held only for animals living in cold climates.",
   ["qualify", "confirm", "abandon", "popularize"],
   "&ldquo;qualify&rdquo; means to limit a claim, which is what the data did: the theory still stands, but only for cold-climate animals. &ldquo;Confirm&rdquo; misses the limit, and &ldquo;abandon&rdquo; contradicts &ldquo;did not overturn.&rdquo;")
WC(2, "Some critics found the painter's use of color {B}, but others argued that the clashing oranges and purples were exactly what gave the work its energy.",
   ["jarring", "subtle", "faded", "traditional"],
   "&ldquo;jarring&rdquo; fits: the other critics defend the &ldquo;clashing&rdquo; colors, so the first group must have found them harsh. &ldquo;Subtle&rdquo; and &ldquo;faded&rdquo; don't describe clashing oranges and purples.")
WC(3, "The report's authors acknowledge that their conclusions are {B}. Because data from several of the regions they studied were incomplete, they caution that later surveys may change the picture considerably.",
   ["provisional", "definitive", "controversial", "redundant"],
   "&ldquo;provisional&rdquo; means accepted for now but open to change, which matches the authors' caution that later surveys may change the picture. &ldquo;Definitive&rdquo; is the opposite, and nothing suggests the conclusions are disputed.")
WC(3, "Many of the stone tools found at the site were made from obsidian, a volcanic glass that does not occur naturally within 300 kilometers of it. This finding suggests that the people who lived there were far from isolated; they were part of an {B} network of trade.",
   ["extensive", "exclusive", "obsolete", "unreliable"],
   "&ldquo;extensive&rdquo; fits because obsidian came from at least 300 kilometers away, showing a far-reaching network that contradicts the idea of isolation.")
WC(3, "Economists had predicted that the city's new tax on sugary drinks would sharply reduce sales, but its effect proved more {B}: purchases fell by about 8 percent in the first year, less than half of what had been forecast.",
   ["modest", "immediate", "widespread", "permanent"],
   "&ldquo;modest&rdquo; fits: an 8 percent drop, less than half the forecast, is a smaller effect than predicted. The text says nothing about how fast, how widely, or how long the effect lasted.")
WC(3, "In her memoir, the architect is unusually {B} about her failures, devoting an entire chapter to a library she designed whose roof leaked so badly that part of the building had to be rebuilt.",
   ["candid", "defensive", "vague", "boastful"],
   "&ldquo;candid&rdquo; means open and honest. Devoting a whole chapter to a failure shows openness, not defensiveness or vagueness.")
WC(3, "When researchers first found a population of deep-sea snails with shells reinforced by iron minerals, some suspected that the trait was an {B}, a one-time oddity of a single population. Later surveys found the same iron-plated shells at several hydrothermal vents in the Indian Ocean.",
   ["anomaly", "adaptation", "ornament", "advantage"],
   "&ldquo;anomaly&rdquo; is defined right in the sentence: &ldquo;a one-time oddity.&rdquo; &ldquo;Adaptation&rdquo; and &ldquo;advantage&rdquo; may describe the shell, but they don't mean a one-time oddity.")
WC(3, "Though the senator's speech was {B} in tone, avoiding any direct criticism of her opponents, its proposals marked a sharp break from her party's long-standing positions.",
   ["conciliatory", "combative", "mournful", "sarcastic"],
   "&ldquo;conciliatory&rdquo; means aiming to calm or win over opponents, which fits a speech that avoided criticizing them. &ldquo;Though&rdquo; contrasts this gentle tone with the bold proposals.")
WC(3, "The fossil record of jellyfish is {B}. Because their bodies contain no bones or shells, jellyfish rarely leave traces in rock, and only a handful of fossil sites anywhere in the world preserve them.",
   ["sparse", "abundant", "recent", "misleading"],
   "&ldquo;sparse&rdquo; (thin, scattered) matches the explanation: jellyfish rarely fossilize, and only a handful of sites preserve them.")
WC(2, "The composer's early works were largely {B} of the Romantic composers she admired, borrowing their harmonies and forms, but by her thirties she had developed a style unmistakably her own.",
   ["derivative", "critical", "ignorant", "independent"],
   "&ldquo;derivative&rdquo; means imitating others' work, which matches &ldquo;borrowing their harmonies and forms&rdquo; and contrasts with her later original style.")
WC(2, "The film follows a mountain rescue team through a dangerous winter storm. The documentary's narrator speaks in a calm, {B} voice, describing even the most dramatic moments of the rescue without raising her tone.",
   ["measured", "frantic", "shrill", "hesitant"],
   "&ldquo;measured&rdquo; means steady and controlled, matching &ldquo;calm&rdquo; and &ldquo;without raising her tone.&rdquo;")
WC(2, "Reef-building corals depend on a {B} relationship: tiny algae living inside the coral's tissue supply it with food made through photosynthesis, while the coral provides the algae with shelter and nutrients.",
   ["mutually beneficial", "competitive", "temporary", "one-sided"],
   "&ldquo;mutually beneficial&rdquo; fits because each partner gives the other something, as the text after the colon explains.")

# ====================================================================== words in context (meaning of a word)
WN(2, "<p>The town council meeting drew a large crowd, but the budget proposal itself attracted little debate. Most residents seemed to have come to hear the mayor address the rumors that the town's largest factory would soon close.</p>",
   "address", ["speak about", "write to", "label", "aim at"],
   "Residents came to hear the mayor talk about the rumors, so &ldquo;address&rdquo; means &ldquo;speak about&rdquo;. &ldquo;Write to&rdquo; and &ldquo;label&rdquo; are other meanings of &ldquo;address&rdquo; that don't fit rumors.")
WN(2, "<p>After four years of drought and two failed harvests, the farmers' patience was finally exhausted, and they petitioned the state government for emergency aid.</p>",
   "exhausted", ["used up", "tired out", "examined thoroughly", "emptied of air"],
   "Patience can run out, so &ldquo;exhausted&rdquo; means &ldquo;used up&rdquo;. &ldquo;Tired out&rdquo; describes people, not patience.")
WN(3, "<p>The critic praised the novel's inventive plot but found its characters flat: none of them, she wrote, seemed capable of changing or of surprising the reader at any point in the story.</p>",
   "flat", ["lacking depth", "level", "horizontal", "dull in color"],
   "The critic explains that the characters never change or surprise the reader, so &ldquo;flat&rdquo; means &ldquo;lacking depth&rdquo;. The other choices are physical meanings of the word.")
WN(2, "<p>The new measurements do not settle the question of where Earth's water came from. They do, however, lend weight to the hypothesis that much of it was delivered by asteroids that formed in the outer solar system.</p>",
   "lend weight to", ["support", "burden", "borrow from", "measure"],
   "The measurements make the hypothesis more convincing without settling the question, so &ldquo;lend weight to&rdquo; means &ldquo;support&rdquo;.", kind="phrase")
WN(2, "<p>The following text is from Mary Shelley's 1818 novel <i>Frankenstein</i>. Victor Frankenstein, having brought his creature to life, has fled to his bedroom and fallen into a troubled sleep. He wakes to find the creature standing over his bed.</p><p>I beheld the wretch&mdash;the miserable monster whom I had created.</p>",
   "beheld", ["saw", "held", "owned", "grasped"],
   "Victor wakes and finds the creature standing over him, so &ldquo;beheld&rdquo; means &ldquo;saw&rdquo;. Despite the spelling, it doesn't mean holding or grasping here.")
WN(3, "<p>The following text is from Charles Dickens's 1861 novel <i>Great Expectations</i>. The narrator explains how he came by his name.</p><p>My father's family name being Pirrip, and my Christian name Philip, my infant tongue could make of both names nothing longer or more explicit than Pip. So, I called myself Pip, and came to be called Pip.</p>",
   "explicit", ["clear", "rude", "colorful", "forbidden"],
   "As a small child, the narrator could only manage the short sound &ldquo;Pip&rdquo; instead of saying his names fully and clearly, so &ldquo;explicit&rdquo; means &ldquo;clear&rdquo;. The modern sense of &ldquo;rude&rdquo; or &ldquo;forbidden&rdquo; doesn't fit, and nothing suggests he wanted a more &ldquo;colorful&rdquo; name.")
WN(2, "<p>The following text is from Henry David Thoreau's 1854 book <i>Walden</i>.</p><p>I went to the woods because I wished to live deliberately, to front only the essential facts of life, and see if I could not learn what it had to teach, and not, when I came to die, discover that I had not lived.</p>",
   "deliberately", ["with careful purpose", "slowly", "stubbornly", "in order to cause harm"],
   "Thoreau wanted to live thoughtfully, facing &ldquo;only the essential facts of life,&rdquo; so &ldquo;deliberately&rdquo; means &ldquo;with careful purpose&rdquo;. Nothing suggests he meant slowly or with intent to harm.")
WN(3, "<p>The mayor's announcement of the new parking fees met with a reception that could only be described as cool: few people in the audience applauded, and several council members left the room before she had finished speaking.</p>",
   "cool", ["unenthusiastic", "breezy", "fashionable", "calm"],
   "Little applause and people walking out show a lack of enthusiasm, so &ldquo;cool&rdquo; means &ldquo;unenthusiastic&rdquo;. &ldquo;Breezy&rdquo; means lighthearted, &ldquo;calm&rdquo; describes a mood rather than a reaction, and &ldquo;fashionable&rdquo; is slang.")
WN(3, "<p>The laboratory's new electron microscope can resolve structures only a few nanometers across, revealing details of the cell's machinery that earlier instruments blurred together.</p>",
   "resolve", ["distinguish", "settle", "decide", "dissolve"],
   "The microscope shows separate details that older instruments &ldquo;blurred together,&rdquo; so &ldquo;resolve&rdquo; means &ldquo;distinguish.&rdquo; &ldquo;Settle&rdquo; and &ldquo;decide&rdquo; are meanings used for problems or disputes.")
WN(1, "<p>The museum's collection of ancient coins is modest in size, but it includes several pieces so rare that scholars travel from around the world to study them.</p>",
   "modest", ["small", "humble", "shy", "decent"],
   "&ldquo;Modest in size&rdquo; contrasts with the rare, important pieces, so &ldquo;modest&rdquo; means &ldquo;small&rdquo;. &ldquo;Humble&rdquo; and &ldquo;shy&rdquo; describe people.")

# ====================================================================== purpose and structure
ST(2, "<p>A lichen looks like a single plant, a crusty patch of gray, green, or orange on a rock or tree trunk. In fact, every lichen is a partnership between two very different organisms: a fungus and an alga (or a photosynthetic bacterium). The fungus provides a sheltered home and absorbs water and minerals, while its partner makes food from sunlight. Together they can survive on bare rock, in deserts, and in the Arctic, places where neither could live alone.</p>",
   PURPOSE,
   ["To explain that a lichen is not a single organism but a partnership between two kinds of organisms",
    "To argue that lichens should be classified as plants",
    "To describe the different colors that lichens can have",
    "To compare lichens that grow on rocks with lichens that grow on trees"],
   "The text corrects the impression that a lichen is one plant (&ldquo;In fact, every lichen is a partnership&rdquo;) and explains how the partnership works. Colors and surfaces are mentioned only in passing, and the text never argues that lichens are plants.")
ST(2, "<p>How do young songbirds on their first migration know which direction to fly? One hypothesis is that they inherit a sense of direction rather than learning it from older birds. To test this idea, researchers raised garden warblers in a laboratory, where the birds never saw an adult migrate. When autumn came, the young birds became restless and repeatedly hopped toward the southwest, the direction their species normally migrates.</p>",
   STRUCT,
   ["It poses a question, describes an experiment designed to test one answer to it, and reports the result.",
    "It describes a common belief, explains why the belief is mistaken, and proposes an alternative.",
    "It compares two species of songbirds and explains why their migrations differ.",
    "It summarizes several studies and then explains why they reached different conclusions."],
   "The text opens with a question, offers a hypothesis, describes the lab experiment that tests it, and ends with what the birds did. Nothing is called mistaken, and only one species and one experiment appear.")
ST(3, "<p>A popular story holds that the great Library of Alexandria, the largest collection of books in the ancient world, was destroyed in a single catastrophic fire, often blamed on Julius Caesar's troops in 48 BCE. The story makes for dramatic history, and it has been retold for centuries. <u>Most historians now think the library's decline was gradual: royal funding dwindled, scholars left for other cities, and the collection shrank over several centuries.</u> If they are right, the loss of the library was less a single disaster than a long period of neglect.</p>",
   UFUNC,
   ["It presents an explanation that most historians now favor and that challenges the popular story described earlier.",
    "It offers evidence that supports the popular story described in the first sentence.",
    "It explains why the popular story has been retold for centuries.",
    "It introduces a question that the final sentence leaves unanswered."],
   "The underlined sentence gives the account most historians now accept (a gradual decline), which challenges the single-fire story. The final sentence draws out what that alternative means.")
ST(3, "<p>In the 1960s, Margaret Hamilton led the team at the Massachusetts Institute of Technology that wrote the onboard flight software for NASA's Apollo missions. Her group designed the software to keep track of which tasks mattered most and to drop less important ones if the computer became overloaded. That design was tested in July 1969, minutes before Apollo 11 landed on the Moon, when a flood of unneeded data triggered a series of alarms. <u>Instead of crashing, the computer set aside its lower-priority work and kept running the tasks needed to land.</u></p>",
   UFUNC,
   ["It shows that a feature described earlier in the text worked as intended in a critical moment.",
    "It explains why the alarms described in the previous sentence were triggered.",
    "It suggests that the software's design was more complicated than it needed to be.",
    "It introduces a problem that Hamilton's team later solved."],
   "The second sentence describes the software's design (drop less important tasks when overloaded); the underlined sentence shows that design succeeding during the Apollo 11 landing. It doesn't explain the cause of the alarms or criticize the design.")
ST(2, "<p>If the universe were infinitely old and filled with stars in every direction, every line of sight would eventually end at the surface of a star, and the night sky would blaze as brightly as the Sun. Yet the night sky is dark. Astronomers resolved this puzzle by recognizing that the universe has a finite age: light from very distant stars has not had time to reach us, so most lines of sight end in darkness.</p>",
   PURPOSE,
   ["To present a puzzle about the night sky and explain how astronomers resolved it",
    "To argue that the universe is infinitely old",
    "To describe how astronomers measure the distances to stars",
    "To explain why the Sun is brighter than other stars"],
   "The text sets up a puzzle (why isn't the night sky bright?) and gives the solution (the universe's finite age). It argues against an infinitely old universe, not for one.")
ST(3, "<p>For 76 years after its discovery in 1930, Pluto was counted as the ninth planet. Then, in 2005, astronomers found Eris, an icy body in the outer solar system about the same size as Pluto but somewhat more massive. If Pluto was a planet, it seemed, Eris should be one too, and there were likely many more such bodies waiting to be found. In 2006 the International Astronomical Union responded by adopting a formal definition of &ldquo;planet&rdquo; that requires a body to have cleared the neighborhood around its orbit. Pluto, which shares its region with many other icy objects, did not qualify.</p>",
   STRUCT,
   ["It describes a long-standing classification, explains a discovery that called it into question, and reports how a scientific body resolved the issue.",
    "It argues that Pluto should be restored to the list of planets and explains why.",
    "It compares Pluto and Eris in detail and concludes that Eris is the larger body.",
    "It describes how Pluto was discovered and why astronomers were surprised by it."],
   "The text moves from Pluto's status as a planet, to the discovery of Eris that challenged it, to the 2006 definition that settled the question. It doesn't argue for restoring Pluto, and the comparison with Eris is only one step.")
ST(2, "<p>Visitors to most art museums are told not to touch anything. At the city's history museum, a new gallery takes the opposite approach. It holds detailed replicas of objects from the permanent collection, from carved masks to bronze tools, and visitors are encouraged to handle them. The gallery was designed with blind and low-vision visitors in mind, but museum staff report that children and adults of all abilities spend more time there than in almost any other room.</p>",
   PURPOSE,
   ["To describe an unusual museum gallery and the response it has received",
    "To argue that all museums should allow visitors to touch original artworks",
    "To explain how museums make replicas of objects in their collections",
    "To compare the city's history museum with its art museums"],
   "The text describes a gallery where touching is encouraged and reports how visitors have responded. It never argues that original works should be touched; the gallery uses replicas.")
ST(3, "<p>In 1964, a New York newspaper reported that 38 neighbors had watched or heard a young woman, Kitty Genovese, being attacked outside her apartment building and that none of them had called the police. The story became the standard illustration of the &ldquo;bystander effect,&rdquo; the idea that people are less likely to help in an emergency when many others are present. <u>Later investigations found that the original account was badly exaggerated: few people actually saw the attack, and at least one person did call the police.</u> Psychologists still study the bystander effect, but they no longer rely on this case to illustrate it.</p>",
   UFUNC,
   ["It reveals that a famous example used to illustrate an idea was inaccurate.",
    "It provides new evidence that the bystander effect does not exist.",
    "It explains why the newspaper's reporters exaggerated their story.",
    "It describes how psychologists first discovered the bystander effect."],
   "The underlined sentence shows that the famous Genovese account was wrong in key details. The last sentence makes clear that psychologists still study the effect, so the sentence doesn't show that the effect isn't real.")
ST(2, "<p>Forest managers once tried to put out every wildfire as quickly as possible. In many dry forests, though, decades of fire suppression allowed dead wood and dense young trees to build up, so that when fires did break out, they burned far hotter and spread farther than before. Today many managers use prescribed burns, small fires set deliberately under controlled conditions, to clear away that fuel and make large, destructive fires less likely.</p>",
   STRUCT,
   ["It describes an earlier practice, explains an unintended consequence of it, and presents a newer approach.",
    "It compares two forests and explains why fires are more common in one of them.",
    "It describes a problem and argues that it cannot be solved.",
    "It presents a scientific debate and explains which side is supported by evidence."],
   "The text moves from fire suppression (the old practice), to the fuel buildup it caused (unintended consequence), to prescribed burns (the newer approach).")
ST(3, "<p>The earliest known writing, which appeared in Mesopotamia more than 5,000 years ago, recorded not poems or prayers but quantities of grain, livestock, and beer. Archaeologist Denise Schmandt-Besserat has proposed that writing grew out of an even older accounting system: small clay tokens, each shaped to stand for a particular good, that people used to keep track of trades and debts. Over time, she argues, people began sealing the tokens inside hollow clay envelopes and pressing them into the outside to record what was inside, and eventually they drew the marks directly on clay tablets, doing away with the tokens altogether.</p>",
   PURPOSE,
   ["To describe a theory that writing developed from a practical system of record keeping",
    "To argue that the earliest writing was mainly used for poetry and religion",
    "To explain how archaeologists date ancient clay tablets",
    "To compare writing in Mesopotamia with writing in other early civilizations"],
   "The text presents Schmandt-Besserat's theory that writing grew out of clay accounting tokens. The first sentence explicitly says early writing recorded goods, not poems or prayers.")
ST(1, "<p>Last spring, the city built protected bicycle lanes along four of its busiest streets. In the six months that followed, the number of people cycling on those streets nearly doubled, and the number of crashes involving cyclists fell by about a third. City officials now plan to add protected lanes to ten more streets next year.</p>",
   PURPOSE,
   ["To report the results of a city program and the city's plans to expand it",
    "To argue that cycling is safer than driving",
    "To explain why some residents opposed the new bicycle lanes",
    "To describe the history of cycling in the city"],
   "The text reports what happened after the lanes were added (more cyclists, fewer crashes) and the plan to add more. It doesn't compare cycling with driving or mention opposition.")
ST(2, "<p>Engineers often borrow ideas from nature, a practice known as biomimicry. <u>In 1941, the Swiss engineer George de Mestral noticed how burrs from a burdock plant clung to his dog's fur with tiny hooks, and he went on to invent the hook-and-loop fastener now known as Velcro.</u> More recently, designers of high-speed trains in Japan reshaped the trains' noses to resemble the long, narrow beak of the kingfisher, a bird that dives into water with barely a splash, which made the trains quieter when exiting tunnels.</p>",
   UFUNC,
   ["It provides an example of the practice described in the first sentence.",
    "It presents an exception to the practice described in the first sentence.",
    "It explains why the practice described in the first sentence is becoming more common.",
    "It introduces a criticism of the practice described in the first sentence."],
   "The first sentence describes biomimicry; Velcro, inspired by burrs, is an example of it (as is the kingfisher-shaped train that follows).")
ST(3, "<p>Scientists long debated whether early modern humans and Neanderthals, who lived in Europe and western Asia until about 40,000 years ago, ever had children together. In 2010, researchers who had sequenced the Neanderthal genome found the answer: people of non-African ancestry today carry a small amount of Neanderthal DNA, roughly 1 to 2 percent of their genomes. The finding settled the question of whether the two groups interbred, but it raised new ones, such as which inherited Neanderthal genes affect people's health today.</p>",
   STRUCT,
   ["It describes a long-standing question, presents evidence that answered it, and notes that the evidence raised further questions.",
    "It describes a theory, presents evidence against it, and concludes that the theory should be abandoned.",
    "It compares two human species and argues that they were more alike than scientists believed.",
    "It describes how the Neanderthal genome was sequenced and why the process took so long."],
   "The text moves from the debate about interbreeding, to the 2010 genetic evidence that settled it, to the new questions that evidence raised.")
ST(2, "<p>The Leaning Tower of Pisa began to tilt in the 1170s, before its third floor was even finished, because the soft, sandy soil beneath one side could not support the tower's weight. Construction paused for decades, and the tilt slowly worsened over the following centuries. In the 1990s, engineers stabilized the tower by carefully removing soil from beneath its higher side, allowing it to settle back by about 40 centimeters. Today the tower still leans, but it is no longer in danger of falling.</p>",
   PURPOSE,
   ["To explain why a famous tower leans and how engineers kept it from falling",
    "To argue that the Leaning Tower of Pisa should be straightened completely",
    "To describe the architecture of the Leaning Tower of Pisa",
    "To compare the Leaning Tower of Pisa with other leaning buildings"],
   "The text explains the cause of the tilt (soft soil) and how engineers stabilized the tower. It says the tower still leans, so it doesn't argue for straightening it.")
ST(3, "<p>The placebo effect is usually explained by expectation: patients who believe they are receiving a real treatment feel better because they expect to. <u>Yet in a 2010 study, patients with irritable bowel syndrome who were openly told that their pills were placebos, containing no medicine at all, still reported greater improvement than patients who received no pills.</u> Researchers are now trying to understand how a treatment can help even when patients know it is inactive.</p>",
   UFUNC,
   ["It presents a finding that complicates the common explanation described in the previous sentence.",
    "It provides evidence that confirms the common explanation described in the previous sentence.",
    "It explains why placebos are no longer used in medical studies.",
    "It describes a flaw in the design of the 2010 study."],
   "The common explanation is that placebos work because patients expect real medicine. The study found improvement even when patients knew the pills were placebos, which complicates that explanation; the last sentence says researchers are still trying to account for it.")
ST(2, "<p>Some species have an influence on their ecosystems far out of proportion to their numbers. Along the Pacific coast, sea otters eat sea urchins, which graze on kelp; where otters disappear, urchins multiply and can strip whole kelp forests bare. In Yellowstone National Park, the return of wolves changed where elk fed, which allowed streamside willows to recover in some areas. Ecologists call such animals keystone species: remove one, and the whole structure of the community can shift.</p>",
   STRUCT,
   ["It makes a general claim, supports it with two examples, and then names the concept the examples illustrate.",
    "It describes two ecosystems and explains why one is healthier than the other.",
    "It presents a problem in one ecosystem and proposes a solution based on another.",
    "It defines a term and then argues that the term is misleading."],
   "The first sentence makes the general claim, the sea otter and wolf cases are examples, and the last sentence names the idea (keystone species).")
ST(3, "<p>Translators of poetry face choices that translators of instruction manuals rarely do. A poem's meaning is bound up with its sound: its rhythm, its rhymes, the way certain words echo one another. A translation that keeps the literal meaning of every line may lose all of the music; one that recreates the rhyme and rhythm may have to change what the lines say. Many translators conclude that no single version can capture everything, which is why some famous poems have been translated into English dozens of times.</p>",
   PURPOSE,
   ["To explain why translating poetry involves difficult trade-offs",
    "To argue that poetry should never be translated",
    "To describe the history of translating poetry into English",
    "To compare the rhythms of poems in different languages"],
   "The text explains the tension between keeping a poem's meaning and keeping its sound, and how that leads to many different translations. It never says poems shouldn't be translated.")
ST(1, "<p>Three years ago, a neighborhood group turned an empty lot into a community garden with forty raised beds. Residents who rent the beds now grow vegetables, herbs, and flowers there, and the garden donates part of each harvest to a local food bank. The group plans to add a small greenhouse so that gardeners can start seedlings in early spring.</p>",
   PURPOSE,
   ["To describe a community garden and its plans for the future",
    "To argue that every neighborhood should have a community garden",
    "To explain how to grow vegetables in raised beds",
    "To describe the history of the food bank"],
   "&ldquo;To describe a community garden and its plans for the future&rdquo; fits: the text describes the garden (what it is, how it's used, its donations) and its plan for a greenhouse. It doesn't argue that every neighborhood should have one or give growing instructions.")

# ====================================================================== cross-text connections
XT(2, "Many parents and teachers believe that homework helps children of all ages do better in school. Practicing at home, they reason, reinforces what students learn in class.",
   "In a review of dozens of studies, psychologist Harris Cooper and his colleagues found a clear link between homework and achievement for high school students. For elementary school students, however, the link was weak or absent.",
   X2.format("belief"),
   ["By noting that the evidence for a benefit is strong for older students but weak for younger ones",
    "By agreeing that homework helps students of all ages equally",
    "By arguing that homework harms high school students",
    "By claiming that achievement cannot be measured reliably"],
   "Text 1 claims homework helps at every age. Text 2's review supports that for high school students but not for elementary students, so its author would accept the belief only in part.")
XT(2, "Some commentators argue that social media is the main cause of rising rates of anxiety and depression among teenagers. They point out that these rates began climbing at about the same time smartphones became widespread.",
   "Analyzing data from hundreds of thousands of adolescents, psychologists Amy Orben and Andrew Przybylski found that the statistical link between screen time and teenagers' well-being was very small, explaining less than half of one percent of the differences in well-being between teens.",
   X2.format("argument"),
   ["By pointing out that the measured link between screen use and well-being is too small to support the claim that it is the main cause",
    "By agreeing that social media is the main cause of teenagers' anxiety",
    "By arguing that smartphones became widespread later than commentators believe",
    "By claiming that teenagers' anxiety rates have not changed"],
   "Text 1 says social media is the <i>main</i> cause. Text 2 found only a very small link, which undercuts &ldquo;main cause&rdquo; without denying any effect at all.")
XT(3, "Some researchers have argued that the smaller &ldquo;bluestones&rdquo; at Stonehenge, which come from hills in western Wales about 225 kilometers away, were carried most of the distance by glaciers during an ice age, long before people arranged them in a circle.",
   "Archaeologist Mike Parker Pearson and his team excavated two rocky outcrops in Wales that match the bluestones' geology. At both sites they found stone wedges, earth platforms, and other signs of quarrying, along with remains of campfires dated to about 3000 BCE, around the time the first stones were raised at Stonehenge.",
   X2.format("argument"),
   ["By pointing to evidence that people quarried the stones in Wales at about the time Stonehenge was begun",
    "By agreeing that glaciers moved the stones from Wales to Stonehenge",
    "By arguing that the bluestones did not come from Wales",
    "By claiming that Stonehenge was built long before 3000 BCE"],
   "Text 1 says glaciers moved the stones long before people used them. Text 2 found signs that people quarried them in Wales around 3000 BCE, which suggests people, not glaciers, moved them. Text 2 agrees the stones came from Wales.")
XT(2, "For most of the twentieth century, artists and museums showed dinosaurs as scaly, lizard-like animals, and many people still picture them that way.",
   "Since the 1990s, paleontologists working in northeastern China have uncovered dozens of dinosaur fossils with clear impressions of feathers or simple filaments. Many of these dinosaurs could not fly, which suggests that feathers first evolved for purposes such as warmth or display.",
   X2.format("picture of dinosaurs"),
   ["By noting that fossil evidence shows that many dinosaurs had feathers rather than only scales",
    "By agreeing that dinosaurs were covered entirely in scales",
    "By arguing that all dinosaurs could fly",
    "By claiming that the fossils from China are not dinosaurs"],
   "Text 2's fossils show feathers on many dinosaurs, which contradicts the scaly picture in Text 1. Text 2 says many of these dinosaurs could not fly.")
XT(3, "In his book <i>Outliers</i>, journalist Malcolm Gladwell popularized the idea that roughly 10,000 hours of practice is the key to world-class performance in almost any field.",
   "Psychologists Brooke Macnamara, David Hambrick, and Frederick Oswald analyzed 88 studies of practice and performance in areas such as music, games, and sports. They found that practice explained only about 12 percent of the differences in people's performance overall, suggesting that other factors, such as the age at which people start, also matter.",
   X2.format("idea"),
   ["By arguing that practice matters but accounts for only a modest share of differences in performance",
    "By agreeing that practice alone determines how well people perform",
    "By claiming that practice has no effect on performance",
    "By arguing that 10,000 hours is too few hours of practice"],
   "Text 2 found that practice explains about 12 percent of performance differences: real but modest. That challenges the idea that practice is <i>the</i> key without saying it doesn't matter.")
XT(2, "Several cities have banned plastic straws, and supporters of the bans say they will greatly reduce the amount of plastic polluting the oceans.",
   "A 2018 study of the Great Pacific Garbage Patch found that nearly half of the plastic by weight was discarded fishing nets. Straws, by contrast, make up a tiny share of the plastic entering the ocean.",
   X2.format("supporters' claim"),
   ["By pointing out that straws are a very small part of ocean plastic, so the bans are unlikely to reduce it greatly",
    "By agreeing that straw bans will greatly reduce ocean plastic",
    "By arguing that fishing nets are not made of plastic",
    "By claiming that the Great Pacific Garbage Patch contains no straws"],
   "Text 2 shows that straws are a tiny share of ocean plastic, which undercuts the claim that banning them will <i>greatly</i> reduce it.")
XT(3, "Some skeptics doubt that William Shakespeare, a glove maker's son from a small market town, could have written the plays credited to him. They argue that the plays' detailed portrayals of royal courts could only have come from an aristocrat with firsthand experience of court life.",
   "Shakespeare's acting company, known after 1603 as the King's Men, performed regularly at the royal court, and many of the plays' details about courts and foreign countries could be found in books and histories that were widely available in London at the time.",
   X2.format("skeptics' argument"),
   ["By pointing out that Shakespeare had access to court life and to written sources, so an aristocratic author isn't needed to explain the plays' details",
    "By agreeing that only an aristocrat could have written the plays",
    "By arguing that the plays contain few details about court life",
    "By claiming that Shakespeare never performed at the royal court"],
   "Text 1 says only an aristocrat could know court life. Text 2 offers other sources for that knowledge, his company's performances at court and widely available books, which weakens the skeptics' reasoning.")
XT(2, "Some educators argue that because students now take notes on laptops, there is little reason to spend class time on handwriting.",
   "In a 2014 study, psychologists Pam Mueller and Daniel Oppenheimer found that college students who took notes by hand answered conceptual questions about a lecture better than students who typed their notes. The typists tended to copy the lecture word for word, while the handwriters had to summarize in their own words.",
   X2.format("educators' argument"),
   ["By suggesting that writing by hand may have learning benefits that typing lacks",
    "By agreeing that handwriting has no remaining purpose",
    "By arguing that laptops should be banned from all schools",
    "By claiming that typed notes are always more complete"],
   "Text 2's study suggests handwriting helps students understand lectures, a reason to keep teaching it. It doesn't call for banning laptops, and it found typed notes were more word-for-word, not less complete, so it gives no reason to say typed notes are &ldquo;always more complete.&rdquo;")
XT(3, "For most of the twentieth century, doctors believed that stomach ulcers were caused mainly by stress and excess stomach acid, and patients were treated with bland diets and antacids.",
   "In the early 1980s, Australian researchers Barry Marshall and Robin Warren reported that most ulcers were caused by a bacterium, <i>Helicobacter pylori</i>. To convince skeptical colleagues, Marshall drank a culture of the bacteria and developed stomach inflammation. Ulcers are now commonly cured with antibiotics, and the two researchers received the 2005 Nobel Prize in Physiology or Medicine.",
   X2.format("belief described"),
   ["By noting that most ulcers turned out to be caused by bacteria and can be cured with antibiotics",
    "By agreeing that stress is the main cause of stomach ulcers",
    "By arguing that bland diets are the most effective treatment for ulcers",
    "By claiming that stomach acid has no connection to digestion"],
   "Text 2 reports that most ulcers are caused by bacteria and are now cured with antibiotics, which overturns the belief in Text 1.")
XT(2, "In 1887, a group of prominent Parisian artists and writers published a protest against the tower that Gustave Eiffel was building for the coming world's fair. They called it a monstrous iron structure that would disfigure the beauty of Paris.",
   "Today the Eiffel Tower is the best-known symbol of Paris and draws millions of visitors every year, many of whom come to the city partly to see it.",
   "Based on the texts, how would the author of Text 2 most likely regard the prediction made by the critics in Text 1?",
   ["As not borne out, since the tower became a beloved symbol of the city",
    "As accurate, since the tower has damaged the beauty of Paris",
    "As irrelevant, since the critics were not from Paris",
    "As exaggerated, since the tower was never completed"],
   "The critics predicted the tower would disfigure Paris; Text 2 shows it became the city's beloved symbol, so the prediction didn't come true.")
XT(3, "Some linguists have argued that the language a person speaks shapes how that person perceives the world, so that speakers of a language without separate words for two colors would struggle to tell those colors apart.",
   "Russian has separate basic words for light blue and dark blue, while English uses one word, &ldquo;blue.&rdquo; In a 2007 experiment, Russian speakers were slightly faster than English speakers at telling light and dark blues apart. Both groups, however, could distinguish the shades accurately.",
   X2.format("argument"),
   ["By suggesting that language may influence perception somewhat but does not prevent people from perceiving differences",
    "By agreeing that English speakers cannot tell light blue from dark blue",
    "By arguing that language has no effect on perception at all",
    "By claiming that Russian has fewer color words than English"],
   "Text 2 found a small speed advantage for Russian speakers (some influence) while both groups distinguished the shades (no struggle). That supports only a weak version of Text 1's claim.")
XT(3, "In 2022, more than 60 companies in the United Kingdom took part in a six-month trial of a four-day workweek with no cut in pay. Most companies reported that productivity held steady, and the large majority chose to keep the shorter week after the trial ended.",
   "Economists who study workplace experiments caution that the companies in such trials volunteered to take part. Firms that expect a shorter week to suit their work are the most likely to sign up, so their results may not tell us how a typical company would fare.",
   X2.format("results described"),
   ["By cautioning that the results may not apply to companies that would not have volunteered for the trial",
    "By agreeing that every company would benefit from a four-day week",
    "By arguing that the trial lasted too long to be useful",
    "By claiming that productivity fell at most of the companies"],
   "Text 2 doesn't dispute the trial's results; it questions whether they generalize, because the companies chose to take part.")
XT(2, "For many years, scientists assumed that the round craters on the Moon and the large crater in the Arizona desert had been formed by volcanoes.",
   "In 1960, geologist Eugene Shoemaker and his colleagues found a mineral at the Arizona crater, now called Meteor Crater, that forms only under extreme pressure, the kind produced by a high-speed impact. His work helped convince scientists that such craters were formed by impacts from space, not by volcanoes.",
   X2.format("assumption"),
   ["By noting that evidence of extreme pressure showed the Arizona crater was formed by an impact rather than a volcano",
    "By agreeing that volcanoes formed the craters on the Moon",
    "By arguing that the Arizona crater is not round",
    "By claiming that quartz forms only inside volcanoes"],
   "The discovery of a mineral formed only under impact-level pressure showed the crater came from an impact, which contradicts the volcanic assumption in Text 1.")
XT(3, "Archaeologists long held that people began building large monuments only after they started farming, because farming produced the food surpluses and settled communities that big construction projects required.",
   "G&ouml;bekli Tepe, in southeastern Turkey, features massive carved stone pillars arranged in circular enclosures. The oldest parts were built around 9500 BCE, before farming had taken hold in the region, by people who appear to have lived mainly by hunting and gathering.",
   X2.format("view"),
   ["By pointing to a site where monumental building began before farming had taken hold",
    "By agreeing that monuments were built only after farming began",
    "By arguing that the people who built G&ouml;bekli Tepe were farmers",
    "By claiming that G&ouml;bekli Tepe was built after 5000 BCE"],
   "Text 2's site was built by hunter-gatherers before farming took hold, a counterexample to Text 1's view that monuments required farming.")
XT(2, "When e-readers became popular in the late 2000s, some commentators predicted that printed books would soon become a rarity.",
   "More than a decade later, printed books still outsell e-books in the United States by a wide margin, and sales of e-books leveled off after their early surge.",
   X2.format("prediction"),
   ["By pointing out that printed books have remained far more popular than the prediction suggested",
    "By agreeing that printed books have become a rarity",
    "By arguing that e-readers were never popular",
    "By claiming that e-book sales are still rising rapidly"],
   "Text 2 shows printed books still outsell e-books by a wide margin, so the prediction didn't come true. Text 2 says e-book sales leveled off, not that they're rising rapidly.")
XT(3, "Because larger brains contain more neurons, many researchers long assumed that animals with bigger brains are generally capable of more complex thinking.",
   "Parrots and crows have brains the size of a walnut, yet they make tools, solve multistep puzzles, and plan for the future. A 2016 study found that their neurons are packed far more densely than those of mammals, so that some birds' small brains hold as many neurons as the much larger brains of some monkeys.",
   X2.format("assumption"),
   ["By noting that brain size alone is a poor guide, because small bird brains can contain very many densely packed neurons",
    "By agreeing that bigger brains always produce more complex thinking",
    "By arguing that birds cannot solve complex problems",
    "By claiming that monkeys have fewer neurons than birds"],
   "Text 2 shows that small bird brains can hold as many neurons as some larger monkey brains and support complex thinking, so size alone is a poor guide. It doesn't say monkeys in general have fewer neurons.")
XT(2, "Birds that fly in V formations are often said to do so mainly for social reasons, such as keeping track of one another.",
   "In a 2014 study, researchers fitted northern bald ibises with tiny data loggers. The birds positioned themselves to catch the rising air from the wingtips of the bird ahead and timed their wingbeats to match it, saving energy on long flights.",
   X2.format("explanation"),
   ["By noting that the formation also has an energy-saving benefit",
    "By agreeing that the formation has no physical benefit",
    "By arguing that ibises do not fly in V formations",
    "By claiming that birds cannot keep track of one another in flight"],
   "Text 2's data show the birds save energy by catching rising air from the bird ahead, an aerodynamic reason that Text 1's social explanation leaves out.")
