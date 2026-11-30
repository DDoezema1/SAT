"""Expression of Ideas, second batch (ids RW-EB-xx): 40 transitions questions and 31
student-notes (rhetorical synthesis) questions. The keyed choice is listed first; the app
shuffles choices."""
from .questions import Q, B, TRANS, SYN, notes

_n = [0]


def TR(diff, s1, s2, choices, explain):
    _n[0] += 1
    Q(id=f"RW-EB-{_n[0]:02d}", domain="EXPR", skill="Transitions", diff=diff, rule="transitions",
      passage=f"<p>{s1} {B} {s2}</p>", stem=TRANS, choices=choices, answer="A", explain=explain)


def SY(diff, items, goal, choices, explain):
    _n[0] += 1
    Q(id=f"RW-EB-{_n[0]:02d}", domain="EXPR", skill="Rhetorical Synthesis", diff=diff, rule="synthesis",
      passage=notes(items), stem=f"The student wants to {goal}. " + SYN, choices=choices, answer="A", explain=explain)


# ====================================================================== transitions
TR(1, "Parrots, mynas, and some crows have unusual control over the sound-producing organ in their throats. As a result, some birds can imitate human speech with remarkable accuracy.", "African grey parrots have been documented using hundreds of words.",
   ["For example,", "However,", "Instead,", "Similarly,"],
   "&ldquo;For example,&rdquo; fits because the parrots are a specific case of the general claim about birds that imitate speech.")
TR(1, "Apple trees bloom in spring, and each blossom that survives can become a fruit. A late frost in April damaged most of the apple blossoms in the valley's orchards.", "the autumn harvest was less than half its usual size.",
   ["As a result,", "For instance,", "Likewise,", "Nevertheless,"],
   "&ldquo;As a result,&rdquo; fits because the damaged blossoms caused the small harvest: cause, then effect.")
TR(1, "Spiders have many ways of catching food. Most spiders build webs to trap their prey. Jumping spiders,", "stalk insects and pounce on them, relying on their sharp eyesight.",
   ["however,", "for example,", "therefore,", "in addition,"],
   "&ldquo;however,&rdquo; fits because jumping spiders hunt differently from most spiders: contrast. They aren't an example of web-builders.")
TR(1, "To make sourdough bread, a baker first mixes flour and water with a spoonful of active starter and lets the dough rise for several hours.", "the dough is shaped into a loaf and baked.",
   ["Then,", "However,", "For example,", "Similarly,"],
   "&ldquo;Then,&rdquo; fits because the sentences describe steps in order: sequence.")
TR(2, "The new library branch offers free evening classes in computer skills for adults.", "it lends laptops and wireless hotspots to residents who don't have internet access at home.",
   ["In addition,", "In contrast,", "Consequently,", "For example,"],
   "&ldquo;In addition,&rdquo; fits because lending laptops is a second, separate service, not an example of the classes or a result of them.")
TR(2, "A new documentary about a mountaineering expedition runs nearly three hours, and its slow opening scenes test the viewer's patience.", "critics agree that its final hour, which follows the climbers' last push to the summit, is among the most gripping footage ever filmed on a mountain.",
   ["Still,", "Therefore,", "Similarly,", "For instance,"],
   "&ldquo;Still,&rdquo; fits because the sentence with the blank praises the film despite the drawbacks just mentioned: concession. The drawbacks don't cause the praise, so &ldquo;Therefore&rdquo; is wrong.")
TR(2, "The poet's later work is marked by extreme economy.", "her poems from that period rarely run longer than ten lines, and many contain only a few words per line.",
   ["That is,", "However,", "Similarly,", "Meanwhile,"],
   "&ldquo;That is,&rdquo; fits because the sentence with the blank spells out what &ldquo;extreme economy&rdquo; means: clarification.")
TR(2, "Early telescopes used glass lenses to bend light toward a focus. Isaac Newton's telescope,", "used a curved mirror, which avoided the colored fringes that lenses produced around bright objects.",
   ["by contrast,", "for example,", "as a result,", "likewise,"],
   "&ldquo;by contrast,&rdquo; fits because Newton's mirror design differs from the lens telescopes just described.")
TR(2, "A cat's whiskers are sensitive enough to detect slight changes in air currents, which helps the cat move through dark spaces.", "harbor seals use their whiskers to sense the trails of water left by swimming fish.",
   ["Similarly,", "Consequently,", "However,", "For example,"],
   "&ldquo;Similarly,&rdquo; fits because both animals use whiskers to sense movement in their surroundings: a true parallel. Seals aren't an example of cats.")
TR(2, "The bridge's open steel framework lets wind pass through it instead of pushing against a solid side.", "the structure has remained stable even during the region's frequent winter storms.",
   ["Consequently,", "Nevertheless,", "Instead,", "For instance,"],
   "&ldquo;Consequently,&rdquo; fits because the open design is the reason the bridge stays stable: cause and effect. &ldquo;Nevertheless&rdquo; would signal a contradiction.")
TR(2, "Many everyday products were invented by accident.", "the microwave oven was developed after engineer Percy Spencer noticed that a radar device had melted a candy bar in his pocket.",
   ["For instance,", "Nevertheless,", "Meanwhile,", "In contrast,"],
   "&ldquo;For instance,&rdquo; fits because the microwave oven is one example of an accidental invention.")
TR(2, "The ancient Romans valued salt highly.", "the Latin word for a soldier&rsquo;s pay, <i>salarium</i>, comes from <i>sal</i>, the word for salt, and it is the source of the English word &ldquo;salary.&rdquo;",
   ["In fact,", "However,", "Instead,", "Second,"],
   "&ldquo;In fact,&rdquo; fits because the sentence with the blank strengthens the sentence before it with striking evidence of how much the Romans valued salt.")
TR(2, "The architect didn't hide the building's heating pipes and air ducts behind walls and ceilings.", "she painted them bright colors and left them exposed as part of the design.",
   ["Instead,", "Similarly,", "Therefore,", "For example,"],
   "&ldquo;Instead,&rdquo; fits because the sentence with the blank says what she did in place of the thing she didn't do.")
TR(2, "Laboratory studies have shown that a compound found in green tea slows the growth of certain cancer cells in petri dishes.", "large studies of people who drink green tea regularly have not found clear evidence that the beverage prevents cancer.",
   ["However,", "Therefore,", "Moreover,", "For example,"],
   "&ldquo;However,&rdquo; fits because the studies of people don't confirm the promising lab results: contrast.")
TR(2, "Ice is less dense than liquid water, so it floats. As a lake cools in winter, ice forms at the surface and acts as an insulating layer over the water below.", "even in very cold climates, many lakes stay liquid beneath the ice, and fish can survive until spring.",
   ["Thus,", "Nevertheless,", "Previously,", "Similarly,"],
   "&ldquo;Thus,&rdquo; fits because the insulating ice explains why the water below stays liquid: a result of what came before.")
TR(2, "Many scholars long assumed that the medieval Norse settlers of Greenland died out because they refused to adapt to the Arctic environment.", "chemical analyses of bones from Norse settlements show that the settlers ate more and more seal meat over time, a sign that they did change their diet to suit local conditions.",
   ["However,", "Moreover,", "For this reason,", "Similarly,"],
   "&ldquo;However,&rdquo; fits because the new evidence challenges the old assumption: contrast. It doesn't add to the assumption or follow from it.")
TR(3, "An evaluation found that the new reading program helped some students much more than others.", "students who began the year reading below grade level improved twice as much as students who began at or above grade level.",
   ["Specifically,", "Nevertheless,", "In contrast,", "Meanwhile,"],
   "&ldquo;Specifically,&rdquo; fits because the sentence with the blank gives the details of the general finding (which students gained more). &ldquo;In contrast&rdquo; is tempting because two groups are compared, but the sentence as a whole elaborates on the sentence before it rather than opposing it.")
TR(3, "The first smallpox vaccinations, given in the late 1790s, were crude by modern standards and occasionally caused serious infections.", "they saved so many lives that vaccination spread across Europe within a few years.",
   ["Even so,", "Therefore,", "In other words,", "For example,"],
   "&ldquo;Even so,&rdquo; fits because vaccination spread despite its problems: concession. The problems didn't cause the spread, so &ldquo;Therefore&rdquo; is wrong.")
TR(3, "In 1858, Charles Darwin was still at work on the long book in which he planned to present his theory of evolution by natural selection.", "on the other side of the world, the naturalist Alfred Russel Wallace had independently arrived at nearly the same theory and mailed Darwin an essay describing it.",
   ["Meanwhile,", "Consequently,", "For instance,", "Instead,"],
   "&ldquo;Meanwhile,&rdquo; fits because the sentence with the blank describes something happening at the same time elsewhere. Wallace's work didn't result from Darwin's, so &ldquo;Consequently&rdquo; is wrong.")
TR(2, "Hospitals that adopted simple surgical checklists saw fewer complications after operations.", "airlines that require pilots to work through preflight checklists have reduced errors before takeoff.",
   ["Likewise,", "However,", "As a result,", "For example,"],
   "&ldquo;Likewise,&rdquo; fits because the airline case parallels the hospital case: checklists reduce errors in both. The hospitals' results didn't cause the airlines' results.")
TR(1, "The recipe has three steps. First, whisk the eggs and sugar together until pale. Second, gently fold in the flour.", "bake the batter for twenty minutes.",
   ["Finally,", "However,", "For example,", "Instead,"],
   "&ldquo;Finally,&rdquo; fits because baking is the last of the three steps the passage announced.")
TR(2, "Today, many commercial airliners can fly across the Pacific Ocean without stopping.", "planes flying from the United States to Asia often had to land on islands such as Hawaii and Guam to refuel.",
   ["Previously,", "Consequently,", "Similarly,", "In addition,"],
   "&ldquo;Previously,&rdquo; fits because the sentence with the blank describes how things were before: a contrast in time.")
TR(1, "The three angles of a triangle always add up to 180 degrees. In this triangle, two of the angles measure 70 degrees and 60 degrees.", "the third angle must measure 50 degrees.",
   ["Therefore,", "However,", "For example,", "Similarly,"],
   "&ldquo;Therefore,&rdquo; fits because the third angle's measure follows logically from the facts before it.")
TR(3, "Sylvia Plath's novel <i>The Bell Jar</i> was first published in 1963 under a pseudonym, and early reviews were mixed.", "the book has since become a classic, widely praised for its candid portrayal of a young woman's struggle with depression.",
   ["Nonetheless,", "Therefore,", "Similarly,", "For example,"],
   "&ldquo;Nonetheless,&rdquo; fits because the book became a classic despite its uncertain start: concession. The mixed reviews didn't cause its later success.")
TR(3, "To reach the island, visitors can take the ferry, which runs twice a day and takes about three hours.", "they can book a seat on one of the small planes that land on the island's grass airstrip, a flight of about forty minutes.",
   ["Alternatively,", "Consequently,", "In fact,", "Similarly,"],
   "&ldquo;Alternatively,&rdquo; fits because the plane is another option for making the same trip.")
TR(3, "Economists describe the demand for insulin as highly inelastic.", "people who need the medication keep buying about the same amount of it even when its price rises sharply.",
   ["In other words,", "However,", "For instance,", "As a result,"],
   "&ldquo;In other words,&rdquo; fits because the sentence with the blank explains what &ldquo;inelastic demand&rdquo; means in plain terms: restatement. It isn't a result of the label or a contrast with it.")
TR(3, "The octopus has a remarkably decentralized nervous system.", "about two-thirds of its neurons are located in its arms rather than in its brain, which allows each arm to respond to touch and taste on its own.",
   ["Indeed,", "However,", "Instead,", "Even so,"],
   "&ldquo;Indeed,&rdquo; fits because the sentence with the blank confirms and strengthens the sentence before it with specific evidence.")
TR(2, "The committee gave two reasons for rejecting the proposal. First, the plan would cost far more than the city's budget allowed.", "it would have required closing the main road through downtown for nearly a year.",
   ["Second,", "For example,", "In contrast,", "Similarly,"],
   "&ldquo;Second,&rdquo; fits because the passage announced two reasons and gave the first; this sentence gives the other one.")
TR(2, "When the price of coffee beans rises, many caf&eacute;s quickly raise the price of a cup of coffee.", "when bean prices fall, caf&eacute;s rarely lower their prices by the same amount.",
   ["Conversely,", "Similarly,", "For example,", "As a result,"],
   "&ldquo;Conversely,&rdquo; fits because the sentence with the blank describes the opposite situation and a different response.")
TR(3, "Unlike most metals, gold does not react with oxygen, so it does not tarnish or rust.", "gold objects thousands of years old can still look almost new when archaeologists dig them up.",
   ["For this reason,", "Nevertheless,", "In contrast,", "Meanwhile,"],
   "&ldquo;For this reason,&rdquo; fits because gold's resistance to tarnish explains why ancient gold objects look new: cause and effect.")
TR(2, "Cycling to work saves commuters money on gas and parking.", "regular cycling lowers a person's risk of heart disease.",
   ["Moreover,", "Instead,", "Thus,", "However,"],
   "&ldquo;Moreover,&rdquo; fits because the sentence with the blank adds another benefit of cycling: addition.")
TR(1, "The engineers tested more than a dozen designs for the solar car's body, adjusting its shape after each round of wind tunnel tests.", "they chose a teardrop-shaped design that produced the least air resistance.",
   ["Ultimately,", "For example,", "Similarly,", "In contrast,"],
   "&ldquo;Ultimately,&rdquo; fits because the sentence with the blank gives the final outcome of a long process.")
TR(2, "The museum's new wing is undeniably beautiful, with soaring ceilings and walls of glass.", "visitors have complained that the new galleries are hard to find from the main entrance.",
   ["That said,", "As a result,", "For example,", "Likewise,"],
   "&ldquo;That said,&rdquo; fits because the sentence with the blank introduces a drawback after the praise: concession.")
TR(2, "For centuries, sailors feared the doldrums, a band of ocean near the equator where winds can die away for days. Ships that depended on sails could be stranded there, drifting while their supplies of food and water ran low.", "the arrival of steamships in the nineteenth century made the doldrums far less dangerous to cross.",
   ["Eventually,", "Similarly,", "For example,", "In other words,"],
   "&ldquo;Eventually,&rdquo; fits because the last sentence describes a later development that changed the situation.")
TR(3, "The clinical trial followed patients for only six weeks, and it found no clear improvement. The researchers did not conclude that the medication was ineffective.", "they argued that the trial had been too short to detect its benefits.",
   ["Rather,", "Similarly,", "Therefore,", "Furthermore,"],
   "&ldquo;Rather,&rdquo; fits because it introduces what the researchers did conclude in place of what they didn't, after a negative statement.")
TR(1, "The modern Olympic Games were revived by the French educator Pierre de Coubertin. The first modern Games were held in Athens, Greece, in 1896.", "the Games were held in Paris in 1900, as part of a world's fair.",
   ["Subsequently,", "However,", "For instance,", "Similarly,"],
   "&ldquo;Subsequently,&rdquo; fits because the 1900 Games came next in time: sequence.")
TR(2, "Large volcanic eruptions can affect weather around the world. Ash and gas from the 1991 eruption of Mount Pinatubo in the Philippines spread through the upper atmosphere and reflected some sunlight back into space.", "average global temperatures dropped by about half a degree Celsius over the following year.",
   ["As a result,", "However,", "For example,", "Similarly,"],
   "&ldquo;As a result,&rdquo; fits because the reflected sunlight caused the cooling: cause and effect.")
TR(3, "A hummingbird's heart can beat more than 1,200 times per minute during flight.", "a resting adult human's heart beats about 60 to 100 times per minute.",
   ["By comparison,", "As a result,", "In other words,", "For instance,"],
   "&ldquo;By comparison,&rdquo; fits because the sentence with the blank gives a figure to compare with the sentence before it, making the hummingbird's rate more striking.")
TR(2, "The four-day school week has clear benefits for some rural districts, which save money on bus routes and find it easier to hire teachers.", "some studies have found that students in these districts learn slightly less over the course of a year.",
   ["Admittedly,", "Therefore,", "Similarly,", "In other words,"],
   "&ldquo;Admittedly,&rdquo; fits because the writer acknowledges a drawback after listing benefits: concession.")
TR(2, "Dictionaries record how words are used, and they are revised constantly because the meanings of words can change dramatically over time.", "the English word &ldquo;nice&rdquo; once meant &ldquo;foolish.&rdquo;",
   ["To illustrate,", "In contrast,", "As a result,", "Nevertheless,"],
   "&ldquo;To illustrate,&rdquo; fits because &ldquo;nice&rdquo; is an example of a word whose meaning changed.")

# ====================================================================== student notes
SY(1, ["Angkor Wat is a temple complex in Cambodia.", "It was built in the twelfth century.", "It was originally dedicated to the Hindu god Vishnu.", "It later became a Buddhist temple."],
   "indicate where Angkor Wat is located",
   ["Angkor Wat, a temple complex built in the twelfth century, is located in Cambodia.", "Angkor Wat was built in the twelfth century.",
    "Angkor Wat was originally dedicated to the Hindu god Vishnu.", "Angkor Wat later became a Buddhist temple."],
   "The goal is <i>location</i>. Only the choice “Angkor Wat, a temple complex built in…” says where Angkor Wat is (Cambodia). The others give its date or its religious history.")
SY(1, ["Ida B. Wells (1862&ndash;1931) was an investigative journalist.", "In 1892, she published <i>Southern Horrors</i>, a pamphlet documenting lynchings in the American South.", "She was one of the founders of the NAACP in 1909."],
   "state when Wells published <i>Southern Horrors</i>",
   ["Ida B. Wells published her pamphlet <i>Southern Horrors</i> in 1892.", "Ida B. Wells, an investigative journalist, lived from 1862 to 1931.",
    "Ida B. Wells was one of the founders of the NAACP in 1909.", "<i>Southern Horrors</i> documented lynchings in the American South."],
   "The goal asks <i>when</i> the pamphlet was published. Only the choice “Ida B. Wells published her pamphlet Southern…” gives that year. The others give her lifespan, a different event, or the pamphlet's subject.")
SY(2, ["Alligators have wide, U-shaped snouts.", "Crocodiles have narrower, V-shaped snouts.", "When a crocodile's mouth is closed, some of its lower teeth are visible.", "Alligators live mostly in fresh water.", "Many crocodiles can tolerate salt water."],
   "emphasize a difference in the shape of the two animals' snouts",
   ["Alligators have wide, U-shaped snouts, whereas crocodiles have narrower, V-shaped snouts.", "Alligators live mostly in fresh water, while many crocodiles can tolerate salt water.",
    "When a crocodile closes its mouth, some of its lower teeth remain visible.", "Both alligators and crocodiles have snouts, though their habitats differ."],
   "The goal is a difference in <i>snout shape</i>. Only the choice “Alligators have wide, U-shaped snouts, whereas crocodiles…” contrasts the shapes. The choice “Alligators live mostly in fresh water, while…” states a difference, but in habitat, not shape.")
SY(2, ["The Nile flows north through northeastern Africa into the Mediterranean Sea.", "It is about 6,650 kilometers long.", "The Amazon flows east across South America into the Atlantic Ocean.", "It is about 6,400 kilometers long.", "The Amazon carries more water than any other river."],
   "emphasize a similarity between the two rivers",
   ["The Nile and the Amazon are both more than 6,000 kilometers long.", "The Nile flows north into the Mediterranean, while the Amazon flows east into the Atlantic.",
    "The Amazon carries more water than any other river, including the Nile.", "At about 6,650 kilometers, the Nile is longer than the Amazon."],
   "A <i>similarity</i> needs something the rivers share: both are more than 6,000 kilometers long. The other choices each emphasize a difference.")
SY(2, ["Hedy Lamarr (1914&ndash;2000) starred in Hollywood films in the 1930s and 1940s.", "In 1942, she and composer George Antheil patented a &ldquo;frequency-hopping&rdquo; radio system.",
       "It was designed to keep enemies from jamming the signals that guided torpedoes.", "Frequency hopping is a forerunner of techniques used in some wireless technologies today, such as Bluetooth."],
   "introduce Lamarr's invention to an audience unfamiliar with her",
   ["Hollywood actress Hedy Lamarr co-invented a frequency-hopping radio system in 1942 that was meant to keep torpedo signals from being jammed.",
    "Hedy Lamarr starred in Hollywood films in the 1930s and 1940s.", "Frequency hopping is a forerunner of techniques used in some wireless technologies today.",
    "In 1942, Lamarr and Antheil received a patent."],
   "An unfamiliar audience needs to know who Lamarr was (an actress) and what she invented. The choice “Hollywood actress Hedy Lamarr co-invented a frequency-hopping…” gives both. The others leave out the invention, leave out Lamarr, or don't say what was patented.")
SY(2, ["The Dust Bowl struck the southern Great Plains in the 1930s.", "Farmers had plowed up millions of acres of native grasses whose roots held the soil in place.", "A severe drought dried out the exposed topsoil.", "Strong winds lifted the soil into enormous dust storms."],
   "explain a cause of the Dust Bowl's dust storms",
   ["Because farmers had plowed up the native grasses that held the soil in place, drought-dried topsoil was easily lifted by the wind.",
    "The Dust Bowl struck the southern Great Plains in the 1930s.", "Enormous dust storms swept across the southern Great Plains.", "Farmers in the 1930s faced a severe drought."],
   "The goal is a <i>cause</i>. Only the choice “Because farmers had plowed up the native…” explains why the soil blew away: the grasses that anchored it were gone, and drought dried it out. The others describe when, where, or what happened, not why.")
SY(2, ["The Panama Canal opened in 1914.", "It connects the Atlantic and Pacific Oceans.", "Before it opened, ships sailing between New York and San Francisco had to travel around the southern tip of South America.", "The canal shortened that voyage by about 8,000 miles."],
   "emphasize the canal's effect on shipping distances",
   ["The Panama Canal, which opened in 1914, shortened the sea voyage between New York and San Francisco by about 8,000 miles.",
    "The Panama Canal connects the Atlantic and Pacific Oceans.", "The Panama Canal opened in 1914.", "Ships once had to sail around the southern tip of South America."],
   "The goal is the canal's <i>effect</i> on distances. Only the choice “The Panama Canal, which opened in 1914,…” gives the effect: about 8,000 miles saved. The others describe the canal or the old route without stating the change.")
SY(3, ["The Arecibo telescope in Puerto Rico had a dish 305 meters across.", "It detected radio waves from space.", "It collapsed in 2020.", "The two Keck telescopes in Hawaii each have a mirror 10 meters across.", "They observe visible and infrared light."],
   "emphasize a difference in the kinds of light the telescopes detect",
   ["Whereas the Arecibo telescope detected radio waves, the Keck telescopes observe visible and infrared light.",
    "Arecibo's 305-meter dish was much larger than either of the Keck telescopes' 10-meter mirrors.",
    "The Arecibo telescope, which collapsed in 2020, was located in Puerto Rico, while the Keck telescopes are in Hawaii.",
    "Both Arecibo and Keck have been important tools for astronomers."],
   "The goal is a difference in <i>kinds of light</i>. Only the choice “Whereas the Arecibo telescope detected radio waves,…” contrasts radio waves with visible and infrared light. The choice “Arecibo's 305-meter dish was much larger than…” contrasts size and the choice “The Arecibo telescope, which collapsed in 2020,…” contrasts location, which are differences too, but not the one the goal asks for.")
SY(3, ["In the 1950s, psychologist Solomon Asch asked participants to say which of three lines matched the length of a fourth.", "Each participant sat with a group of people secretly working with Asch, who sometimes all gave the same obviously wrong answer.",
       "About three-quarters of participants went along with the group's wrong answer at least once.", "Overall, participants conformed on about one-third of these trials."],
   "present the main finding of Asch's experiments",
   ["In Asch's experiments, about three-quarters of participants went along with a group's obviously wrong answer at least once.",
    "In the 1950s, Solomon Asch asked participants to compare the lengths of lines.", "Asch's participants sat with people who were secretly working with him.",
    "Solomon Asch was a psychologist who conducted experiments in the 1950s."],
   "A <i>finding</i> is what the experiments showed. The choice “In Asch's experiments, about three-quarters of participants…” reports it: most participants conformed at least once. The others describe the setup or the researcher.")
SY(3, ["The fennec fox, which lives in the Sahara, has very large ears that release body heat.", "The black-tailed jackrabbit of the American Southwest also has large ears that help it shed heat.", "The Arctic fox has short, rounded ears that lose little heat."],
   "make a generalization about ear size and climate",
   ["Mammals in hot places often have large ears that help release body heat, while those in cold places tend to have small ears that conserve it.",
    "The fennec fox, which lives in the Sahara, has very large ears.", "The Arctic fox has short, rounded ears.",
    "Both the fennec fox and the black-tailed jackrabbit have large ears that help them shed heat."],
   "A <i>generalization</i> states a pattern across the examples. Only the choice “Mammals in hot places often have large…” does: ear size tracks climate. The others describe one or two animals without stating the pattern.")
SY(2, ["The Human Genome Project ran from 1990 to 2003.", "It was an international research effort.", "Its aim was to determine the order of the roughly three billion base pairs that make up human DNA.", "Its data were made freely available to researchers."],
   "describe the aim of the Human Genome Project",
   ["The Human Genome Project aimed to determine the order of the roughly three billion base pairs that make up human DNA.",
    "The Human Genome Project ran from 1990 to 2003.", "The Human Genome Project was an international research effort.", "The Human Genome Project's data were made freely available."],
   "The goal is the project's <i>aim</i>. Only the choice “The Human Genome Project aimed to determine…” states what it set out to do.")
SY(1, ["A haiku is a form of Japanese poetry.", "Traditional haiku have three lines.", "Haiku often focus on nature and the seasons.", "Matsuo Bash&omacr; (1644&ndash;1694) is among the most famous writers of haiku."],
   "explain what a haiku is",
   ["A haiku is a short Japanese poetic form, traditionally three lines long, that often focuses on nature.",
    "Matsuo Bash&omacr; is among the most famous writers of haiku.", "Matsuo Bash&omacr; lived from 1644 to 1694.", "Haiku and other poems can focus on the seasons."],
   "To explain <i>what</i> a haiku is, the sentence must define it. Only the choice “A haiku is a short Japanese poetic…” does: a short, three-line Japanese form that often focuses on nature.")
SY(2, ["Satellites can measure the temperature of the ocean's surface.", "About 4,000 robotic Argo floats drift through the world's oceans.", "Argo floats dive as deep as 2,000 meters and record temperatures as they rise.", "The Argo program began in the early 2000s."],
   "contrast the depths at which satellites and Argo floats measure ocean temperature",
   ["Satellites measure only the ocean's surface temperature, but Argo floats record temperatures as deep as 2,000 meters.",
    "About 4,000 Argo floats drift through the world's oceans.", "The Argo program, which began in the early 2000s, uses robotic floats.", "Both satellites and Argo floats measure ocean temperature."],
   "The goal is a <i>contrast in depth</i>. Only the choice “Satellites measure only the ocean's surface temperature,…” contrasts the surface with depths of 2,000 meters. The choice “Both satellites and Argo floats measure ocean…” states a similarity.")
SY(3, ["&ldquo;Lucy&rdquo; is a fossil skeleton of <i>Australopithecus afarensis</i> found in Ethiopia in 1974.", "She lived about 3.2 million years ago.", "Her hip and leg bones show that she walked upright.", "Her brain was about the size of a chimpanzee's.", "Many scientists had assumed that large brains evolved before upright walking."],
   "explain the significance of Lucy's skeleton",
   ["Because Lucy walked upright but had a brain about the size of a chimpanzee's, her skeleton showed that upright walking evolved before large brains.",
    "Lucy, a fossil skeleton found in Ethiopia in 1974, lived about 3.2 million years ago.", "Lucy's hip and leg bones show that she walked upright.",
    "Lucy is a fossil skeleton of <i>Australopithecus afarensis</i>."],
   "<i>Significance</i> means why the find mattered. The choice “Because Lucy walked upright but had a…” explains it: Lucy combined upright walking with a small brain, overturning the assumption that big brains came first. The choice “Lucy's hip and leg bones show that…” gives one fact but not why it mattered.")
SY(2, ["Sally Ride became the first American woman in space in 1983.", "Mae Jemison became the first African American woman in space in 1992.", "After leaving NASA, Ride founded a company that created science programs for students.", "After leaving NASA, Jemison founded an international science camp for students."],
   "emphasize a similarity in the two astronauts' work after leaving NASA",
   ["After leaving NASA, both Sally Ride and Mae Jemison founded organizations that offered science programs to students.",
    "Sally Ride became the first American woman in space in 1983, and Mae Jemison became the first African American woman in space in 1992.",
    "Mae Jemison flew in space nine years after Sally Ride did.", "Sally Ride and Mae Jemison were both NASA astronauts."],
   "The goal is a similarity in their work <i>after NASA</i>. Only the choice “After leaving NASA, both Sally Ride and…” addresses that period. The other choices concern their time at NASA.")
SY(3, ["Eastern North American monarch butterflies migrate up to 3,000 miles each fall.", "They spend the winter in fir forests in the mountains of central Mexico.", "Monarchs west of the Rocky Mountains migrate shorter distances.", "They spend the winter in groves of trees along the California coast."],
   "emphasize a difference between where the two populations spend the winter",
   ["Eastern monarchs spend the winter in fir forests in Mexico, while western monarchs winter in groves along the California coast.",
    "Eastern monarchs migrate up to 3,000 miles, farther than western monarchs do.", "Both eastern and western monarchs migrate in the fall.",
    "Monarch butterflies live on both sides of the Rocky Mountains."],
   "The goal is a difference in <i>where they spend the winter</i>. Only the choice “Eastern monarchs spend the winter in fir…” contrasts the two winter locations. The choice “Eastern monarchs migrate up to 3,000 miles,…” states a difference in distance instead.")
SY(2, ["The Voynich manuscript is an illustrated book handwritten on parchment.", "Radiocarbon dating places it in the early 1400s.", "It is written in an unknown script that no one has deciphered.", "It is held at Yale University's Beinecke Library."],
   "introduce the Voynich manuscript to an audience unfamiliar with it",
   ["The Voynich manuscript, an illustrated book from the early 1400s, is written in an unknown script that no one has been able to decipher.",
    "The Voynich manuscript is held at Yale University's Beinecke Library.", "Radiocarbon dating places the manuscript in the early 1400s.", "No one has deciphered the manuscript's script."],
   "An unfamiliar audience needs to know what the manuscript is and why it's notable. The choice “The Voynich manuscript, an illustrated book from…” gives both: an illustrated fifteenth-century book in an undeciphered script.")
SY(2, ["A hot-air balloon has a burner beneath an opening in its fabric envelope.", "The burner heats the air inside the envelope.", "Hot air is less dense than cooler air.", "This difference in density produces lift."],
   "explain why a hot-air balloon rises",
   ["A hot-air balloon rises because heated air inside it is less dense than the cooler air around it, which produces lift.",
    "A hot-air balloon has a burner beneath an opening in its envelope.", "Hot air is less dense than cooler air.", "The burner on a hot-air balloon heats air."],
   "The goal asks <i>why</i> the balloon rises. Only the choice “A hot-air balloon rises because heated air…” connects the heated air, the difference in density, and the lift. The others give pieces without the explanation.")
SY(3, ["Cattle release methane, a potent greenhouse gas, mostly through belching.", "In a 2021 study, researchers added a small amount of the red seaweed <i>Asparagopsis taxiformis</i> to cattle feed.", "The cattle's methane emissions fell by more than 80 percent.", "The researchers say longer studies are needed."],
   "present the study's finding while acknowledging a limitation",
   ["A 2021 study found that adding a small amount of seaweed to cattle feed cut methane emissions by more than 80 percent, though the researchers say longer studies are needed.",
    "Adding seaweed to cattle feed cut methane emissions by more than 80 percent in a 2021 study.", "Cattle release methane, a potent greenhouse gas.",
    "The researchers who studied seaweed in cattle feed say longer studies are needed."],
   "The goal has two parts: the finding <i>and</i> a limitation. Only the choice “A 2021 study found that adding a…” includes both. The choice “Adding seaweed to cattle feed cut methane…” gives the finding alone, and the choice “The researchers who studied seaweed in cattle…” gives the limitation alone.")
SY(2, ["General Sherman is a giant sequoia in Sequoia National Park, California.", "It is the largest tree on Earth by volume.", "It is about 83 meters tall.", "It is estimated to be more than 2,000 years old."],
   "emphasize the tree's age",
   ["General Sherman, a giant sequoia in California, is estimated to be more than 2,000 years old.",
    "General Sherman is the largest tree on Earth by volume.", "General Sherman is about 83 meters tall.", "General Sherman grows in Sequoia National Park, California."],
   "The goal is the tree's <i>age</i>. Only the choice “General Sherman, a giant sequoia in California,…” gives it.")
SY(3, ["American Sign Language (ASL) is used by hundreds of thousands of people in the United States and Canada.", "ASL has its own grammar and word order.", "It is not a signed version of English.", "ASL developed in the early 1800s and was influenced by French Sign Language."],
   "correct a common misconception about ASL",
   ["Although many people assume ASL is simply English expressed with the hands, it is a complete language with its own grammar.",
    "ASL is used by hundreds of thousands of people in the United States and Canada.", "ASL developed in the early 1800s.",
    "ASL was influenced by French Sign Language."],
   "To <i>correct a misconception</i>, the sentence must name the mistaken belief and correct it. Only the choice “Although many people assume ASL is simply…” does both.")
SY(2, ["Jupiter's diameter is about 143,000 kilometers.", "Earth's diameter is about 12,700 kilometers.", "About 1,300 Earths could fit inside Jupiter.", "Jupiter is the fifth planet from the Sun."],
   "emphasize how much larger Jupiter is than Earth",
   ["Jupiter is so large that about 1,300 Earths could fit inside it.", "Jupiter's diameter is about 143,000 kilometers.",
    "Jupiter is the fifth planet from the Sun.", "Earth's diameter is about 12,700 kilometers."],
   "The goal is a <i>comparison</i> of size. Only the choice “Jupiter is so large that about 1,300…” compares the planets directly. Each diameter on its own doesn't make the comparison.")
SY(2, ["The Nineteenth Amendment, which guaranteed women the right to vote in the United States, was ratified in 1920.", "Wyoming Territory gave women the right to vote in 1869.", "New Zealand gave women the right to vote in national elections in 1893."],
   "emphasize that a place in the United States gave women the vote decades before the Nineteenth Amendment",
   ["Wyoming Territory gave women the right to vote in 1869, more than fifty years before the Nineteenth Amendment was ratified in 1920.",
    "New Zealand gave women the right to vote in national elections in 1893.", "The Nineteenth Amendment was ratified in 1920.",
    "Both New Zealand and Wyoming Territory gave women the right to vote in the 1800s."],
   "The goal is about a place <i>in the United States</i> acting decades before 1920. Only the choice “Wyoming Territory gave women the right to…” compares Wyoming's 1869 law with the 1920 amendment. New Zealand isn't in the United States.")
SY(3, ["Naked mole-rats live in underground colonies in East Africa.", "They can live more than 30 years.", "Mice, which are about the same size, typically live two or three years.", "Naked mole-rats show few signs of aging and rarely develop cancer."],
   "emphasize how unusual the naked mole-rat's lifespan is",
   ["Naked mole-rats can live more than 30 years, while mice of about the same size typically live only two or three years.",
    "Naked mole-rats live in underground colonies in East Africa.", "Naked mole-rats rarely develop cancer.",
    "Naked mole-rats can live more than 30 years."],
   "To show how <i>unusual</i> the lifespan is, the sentence needs a comparison. The choice “Naked mole-rats can live more than 30 years,…” compares it with mice. The choice “Naked mole-rats can live more than 30 years” gives the lifespan but nothing to judge it against.")
SY(2, ["Sunlight contains all the colors of visible light.", "When sunlight enters a raindrop, it bends.", "It reflects off the back of the drop and bends again as it leaves.", "Each color bends by a slightly different amount, so the colors separate."],
   "explain how a rainbow forms",
   ["A rainbow forms when sunlight is bent and reflected inside raindrops, which separates it into its colors.",
    "Sunlight contains all the colors of visible light.", "Sunlight bends when it enters a raindrop.", "Each color of light bends by a slightly different amount."],
   "The goal asks <i>how</i> a rainbow forms. Only the choice “A rainbow forms when sunlight is bent…” describes the whole process. The others give single steps.")
SY(1, ["Garrett Morgan (1877&ndash;1963) was an American inventor.", "In 1923, he patented a three-position traffic signal.", "He also invented a safety hood that protected wearers from smoke."],
   "describe one of Morgan's inventions",
   ["In 1923, Garrett Morgan patented a three-position traffic signal.", "Garrett Morgan was an American inventor.",
    "Garrett Morgan lived from 1877 to 1963.", "Garrett Morgan received a patent in 1923."],
   "The goal is to <i>describe an invention</i>. The choice “In 1923, Garrett Morgan patented a three-position…” names one (a three-position traffic signal). The choice “Garrett Morgan received a patent in 1923” mentions a patent but not what it was for.")
SY(2, ["The Day of the Dead, celebrated in Mexico on November 1 and 2, honors relatives who have died.", "Obon, a summer festival in Japan, honors the spirits of ancestors.", "Chuseok, a harvest festival in Korea, includes ceremonies honoring ancestors."],
   "emphasize a similarity among the three celebrations",
   ["The Day of the Dead, Obon, and Chuseok all include ways of honoring ancestors or relatives who have died.",
    "The Day of the Dead is celebrated in Mexico on November 1 and 2.", "Obon takes place in summer, while Chuseok is a harvest festival.",
    "Chuseok is a harvest festival celebrated in Korea."],
   "The goal is a <i>similarity</i>. Only the choice “The Day of the Dead, Obon, and…” names what the three share. The choice “Obon takes place in summer, while Chuseok…” emphasizes a difference.")
SY(3, ["World War I (1914&ndash;1918) killed an estimated 20 million people.", "The influenza pandemic of 1918&ndash;1919 infected about one-third of the world's population.", "It killed an estimated 50 million people."],
   "support the claim that the 1918 influenza pandemic was deadlier than World War I",
   ["The 1918 influenza pandemic killed an estimated 50 million people, more than twice as many as the roughly 20 million killed in World War I.",
    "The 1918 influenza pandemic infected about one-third of the world's population.", "World War I lasted from 1914 to 1918.",
    "Both World War I and the 1918 influenza pandemic killed millions of people."],
   "Supporting the claim requires comparing the death tolls. Only the choice “The 1918 influenza pandemic killed an estimated…” gives both numbers. Infection rates and a general statement that both killed millions don't show which was deadlier.")
SY(1, ["In 1610, Galileo Galilei observed four moons orbiting Jupiter.", "They are now called the Galilean moons: Io, Europa, Ganymede, and Callisto.", "Ganymede is the largest moon in the solar system."],
   "identify the largest of the moons Galileo observed",
   ["Ganymede, one of the four moons Galileo observed in 1610, is the largest moon in the solar system.",
    "In 1610, Galileo observed four moons orbiting Jupiter.", "The Galilean moons are Io, Europa, Ganymede, and Callisto.",
    "Galileo Galilei observed Jupiter's moons in 1610."],
   "The goal is to <i>identify the largest</i>. Only the choice “Ganymede, one of the four moons Galileo…” names Ganymede as the largest.")
SY(2, ["Desalination removes salt from seawater to produce fresh water.", "Distillation boils seawater and collects the vapor, which leaves the salt behind.", "Reverse osmosis pushes seawater through membranes that block salt.", "Reverse osmosis is now the most common method and usually uses less energy."],
   "emphasize a difference in how the two methods remove salt",
   ["Distillation removes salt by boiling seawater and collecting the vapor, whereas reverse osmosis pushes seawater through membranes that block the salt.",
    "Reverse osmosis, now the most common method, usually uses less energy than distillation.", "Both distillation and reverse osmosis remove salt from seawater.",
    "Desalination produces fresh water from seawater."],
   "The goal is a difference in <i>how</i> the methods remove salt. Only the choice “Distillation removes salt by boiling seawater and…” contrasts the two processes. The choice “Reverse osmosis, now the most common method,…” contrasts energy use and popularity, a different difference.")
SY(1, ["The Endangered Species Act became law in the United States in 1973.", "Its purpose is to protect species at risk of extinction and the ecosystems they depend on.", "The bald eagle was removed from the endangered species list in 2007."],
   "state the purpose of the Endangered Species Act",
   ["The Endangered Species Act of 1973 was designed to protect species at risk of extinction and the ecosystems they depend on.",
    "The Endangered Species Act became law in 1973.", "The bald eagle was removed from the endangered species list in 2007.",
    "The bald eagle was once protected under the Endangered Species Act."],
   "The goal is the law's <i>purpose</i>. Only the choice “The Endangered Species Act of 1973 was…” states it.")
