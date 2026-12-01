"""Easy questions (ids RW-EZ-xx): College Board's Easy level, for the PSAT/NMSQT.

Calibrated on a sample of official Easy questions from the PSAT/NMSQT Question Bank: short
passages, a clear context clue right next to the blank, one rule per grammar question, and wrong
choices that are clearly wrong once the clue is noticed. No official question is copied; the
passages and contexts are new. The keyed choice is listed first here; the app shuffles choices.
"""
from .questions import Q, B, CONV, TRANS, WORD, SYN, INFER, notes

E = 0   # difficulty: Easy
_n = [0]
MAIN = "Which choice best states the main idea of the text?"
PURPOSE = "Which choice best states the main purpose of the text?"
DATA = "Which choice most effectively uses data from the table to complete the statement?"


def _q(domain, skill, rule, passage, stem, choices, explain, diff=E):
    _n[0] += 1
    Q(id=f"RW-EZ-{_n[0]:02d}", domain=domain, skill=skill, diff=diff, rule=rule,
      passage=passage, stem=stem, choices=choices, answer="A", explain=explain)


def WC(text, choices, explain):
    _q("CRAFT", "Words in Context", "wordsincontext", "<p>" + text.replace("{B}", B) + "</p>", WORD, choices, explain)


def SEC(rule, skill, text, choices, explain):
    _q("SEC", skill, rule, "<p>" + text.replace("{B}", B) + "</p>", CONV, choices, explain)


def TR(text, choices, explain):
    _q("EXPR", "Transitions", "transitions", "<p>" + text.replace("{B}", B) + "</p>", TRANS, choices, explain)


def TB(head, rows):
    return ("<table class='data'><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>" +
            "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>")


BND, FSS = "Boundaries", "Form, Structure, and Sense"

# ====================================================================== Words in Context
WC("Farmers in the valley have learned to plan around the region's {B} weather. A sunny morning can turn into a heavy rainstorm by noon, and a cold night can follow a hot afternoon.",
   ["unpredictable", "pleasant", "dry", "familiar"],
   "The next sentence describes sudden, surprising changes, so the weather is &ldquo;unpredictable.&rdquo; Nothing in the text says it is pleasant or dry, and &ldquo;familiar&rdquo; doesn't describe sudden swings from sun to storm.")
WC("The new library app is easy to use. Even people who rarely use phones can {B} it after a few minutes of practice: they find books, place holds, and renew loans without any help.",
   ["master", "avoid", "replace", "question"],
   "People quickly learn to use the app well, as the examples after the colon show, so they &ldquo;master&rdquo; it. They use the app rather than avoid or replace it.")
WC("Scientists who study bees noticed that a single hive can contain tens of thousands of insects. This {B} population works together to gather food, care for young bees, and protect the hive.",
   ["large", "lonely", "silent", "temporary"],
   "&ldquo;Tens of thousands of insects&rdquo; describes a &ldquo;large&rdquo; population. A group working together isn't lonely, and nothing in the text describes the hive as silent or temporary.")
WC("The museum's new exhibit was so {B} that the line to enter stretched around the block on the first weekend, and the museum added extra hours to fit in all the visitors.",
   ["popular", "expensive", "brief", "quiet"],
   "A long line and extra hours show that many people wanted to see it, so the exhibit was &ldquo;popular.&rdquo; The text says nothing about cost, and a crowded exhibit isn't quiet.")
WC("After the storm, volunteers worked to {B} the damaged trail. They removed fallen branches, filled holes, and rebuilt a wooden bridge so that hikers could use the trail again.",
   ["repair", "measure", "close", "describe"],
   "Removing branches, filling holes, and rebuilding a bridge so hikers could return all fix the trail, so the volunteers &ldquo;repair&rdquo; it. Closing the trail is the opposite of what they did.")
WC("Chef Lena Ortiz keeps her recipes {B}: most use five or six ingredients and take less than thirty minutes to prepare, so beginners can follow them easily.",
   ["simple", "secret", "ancient", "costly"],
   "The details after the colon, few ingredients and little time for beginners, describe recipes that are &ldquo;simple.&rdquo; Nothing suggests they are secret, old, or expensive.")
WC("Because the team's first plan for the science fair project did not work, the students had to {B} it. They changed the materials and tested a new design the following week.",
   ["revise", "celebrate", "ignore", "copy"],
   "Changing the materials and testing a new design means changing the plan, so the students &ldquo;revise&rdquo; it. They didn't celebrate a plan that failed, and they didn't ignore it.")
WC("Growing up in the same house doesn't mean two people will enjoy the same things. The two sisters have very {B} interests. One spends every weekend hiking in the mountains, while the other prefers to stay home and paint.",
   ["different", "similar", "recent", "shared"],
   "Hiking and staying home to paint are contrasting activities, so the interests are &ldquo;different.&rdquo; &ldquo;Similar&rdquo; and &ldquo;shared&rdquo; mean the opposite.")
WC("The town's annual festival is a {B} event. It has been held every summer for more than eighty years, and many families attend it together each year.",
   ["traditional", "sudden", "private", "unusual"],
   "An event held every summer for eighty years is long-established, so it is &ldquo;traditional.&rdquo; It isn't sudden or unusual, and families attending together suggests it isn't private.")
WC("Sea turtles spend almost their entire lives in the ocean, coming ashore mainly to lay eggs. They are {B} swimmers. Some travel thousands of miles across the ocean, and they can stay underwater for hours while they rest.",
   ["strong", "nervous", "careless", "slow"],
   "Traveling thousands of miles and staying underwater for hours show ability, so the turtles are &ldquo;strong&rdquo; swimmers. &ldquo;Slow&rdquo; and &ldquo;careless&rdquo; don't fit those details.")
WC("The coach was {B} about the team's chances. She told reporters that the players had trained hard all season and that she expected them to win the championship.",
   ["confident", "worried", "uncertain", "silent"],
   "Expecting to win shows that the coach was &ldquo;confident.&rdquo; She spoke to reporters, so she wasn't silent, and she expressed no worry or doubt.")
WC("Rainfall in the region was far below normal for the third year in a row. To {B} water during the dry summer, the city asked residents to water their lawns only twice a week and to fix leaking pipes quickly.",
   ["save", "heat", "sell", "test"],
   "Watering less and fixing leaks both keep water from being used up, so the city wanted to &ldquo;save&rdquo; it. Nothing in the text is about heating, selling, or testing water.")

# ====================================================================== Standard English Conventions
SEC("agreement", FSS, "Hands-on projects help students learn how plants grow. The students in Ms. Chen's biology class {B} a garden behind the school every spring. They plant tomatoes, beans, and sunflowers.",
    ["grow", "grows", "is growing", "has grown"],
    "&ldquo;grow&rdquo; agrees with the plural subject, &ldquo;The students.&rdquo; &ldquo;Grows,&rdquo; &ldquo;is growing,&rdquo; and &ldquo;has grown&rdquo; are singular forms; &ldquo;class&rdquo; is part of a phrase, not the subject.")
SEC("agreement", FSS, "The box of old photographs {B} in the attic for many years before the family found it while cleaning. Some of the pictures showed the house when it was first built.",
    ["sat", "were sitting", "have sat", "are sitting"],
    "&ldquo;sat&rdquo; works with the singular subject, &ldquo;The box.&rdquo; &ldquo;Of old photographs&rdquo; describes the box, so plural verbs such as &ldquo;were sitting&rdquo; don't fit, and the past time calls for the past tense.")
SEC("tense", FSS, "Maya has always loved animals. Last summer, she {B} a job at a local animal shelter. She fed the dogs and cats and helped families choose pets to adopt.",
    ["took", "takes", "will take", "is taking"],
    "&ldquo;Last summer&rdquo; and the past-tense verbs &ldquo;fed&rdquo; and &ldquo;helped&rdquo; show past time, so &ldquo;took&rdquo; is right. The other choices are present or future.")
SEC("tense", FSS, "The bakery on Main Street is famous for its warm loaves. Every morning, the baker {B} the ovens before sunrise so that fresh bread is ready when the shop opens.",
    ["turns on", "turned on", "had turned on", "will have turned on"],
    "&ldquo;Every morning&rdquo; describes a habit, and &ldquo;is ready&rdquo; and &ldquo;opens&rdquo; are in the present, so &ldquo;turns on&rdquo; fits. The past and future forms break the time pattern.")
SEC("pronoun", FSS, "The city's parks department plants hundreds of trees each year. Workers choose species that can survive dry summers so that {B} roots will hold the soil in place.",
    ["their", "its", "it's", "they're"],
    "&ldquo;their&rdquo; refers to the plural &ldquo;species&rdquo; (the trees) and shows possession. &ldquo;Its&rdquo; is singular, &ldquo;it's&rdquo; means &ldquo;it is,&rdquo; and &ldquo;they're&rdquo; means &ldquo;they are.&rdquo;")
SEC("possessive", FSS, "The family spent two weekends painting their old farmhouse a pale yellow and fixing its broken shutters. The {B} new coat of paint made it look bright and cheerful again.",
    ["house's", "houses", "houses'", "house"],
    "The new coat of paint belongs to one house, so the singular possessive &ldquo;house's&rdquo; is right. &ldquo;Houses&rdquo; is a plain plural, &ldquo;houses'&rdquo; is plural possessive, and &ldquo;house&rdquo; shows no possession.")
SEC("verbform", FSS, "The nature center is busiest on weekends. A volunteer there, Jamal {B} visitors on guided walks every Saturday and points out birds along the trail.",
    ["leads", "leading", "to lead", "having led"],
    "The sentence needs a main verb for &ldquo;Jamal,&rdquo; and &ldquo;leads&rdquo; matches &ldquo;points&rdquo; later in the sentence. &ldquo;Leading,&rdquo; &ldquo;to lead,&rdquo; and &ldquo;having led&rdquo; can't be main verbs, so they leave a fragment.")
SEC("verbform", FSS, "The school spelling bee includes some very long words. To prepare for it, Priya studied a list of difficult words, practiced with her brother, and {B} herself every night before bed.",
    ["quizzed", "quizzing", "quizzes", "to quiz"],
    "The list is &ldquo;studied,&rdquo; &ldquo;practiced,&rdquo; and a third past-tense verb, so &ldquo;quizzed&rdquo; keeps the list parallel. The other forms break the pattern.")
SEC("modifier", FSS, "A group of hikers set out early on a cool morning. It had rained heavily all night, and the trail was still wet. Walking through the forest after the rain, {B}",
    ["the hikers noticed small mushrooms growing along the path.", "small mushrooms were noticed along the path by the hikers.", "the path had small mushrooms growing along it.", "there were small mushrooms along the path."],
    "The opening phrase describes someone walking, so the hikers must come right after the comma: &ldquo;the hikers noticed small mushrooms growing along the path.&rdquo; The other choices make the mushrooms, the path, or no one the walkers.")
SEC("clauses", BND, "Snow days are rare in the town, but this winter was colder than usual. The weather forecast called for heavy snow on {B} the school district canceled classes the night before to keep students safe.",
    ["Monday, so", "Monday so", "Monday,", "Monday, and so,"],
    "Two complete sentences can be joined with a comma and a conjunction: &ldquo;Monday, so&rdquo;. A comma alone makes a comma splice, and no comma before &ldquo;so&rdquo; makes a run-on here.")
SEC("clauses", BND, "Collecting can be a hobby that lasts a lifetime. My grandfather has collected stamps for more than fifty {B} he owns stamps from over one hundred countries.",
    ["years;", "years,", "years", "years, and,"],
    "Both parts are complete sentences, so a semicolon joins them: &ldquo;years;&rdquo;. A comma alone is a comma splice, and no punctuation makes a run-on.")
SEC("nopunct", BND, "Students had been rehearsing their songs for weeks. The poster in the school hallway announced that the spring {B} would be held in the gym on Friday night.",
    ["concert", "concert,", "concert:", "concert;"],
    "&ldquo;concert&rdquo; with no punctuation is right: the subject (&ldquo;the spring concert&rdquo;) flows directly into its verb (&ldquo;would be held&rdquo;), and nothing should separate them.")
SEC("nonessential", BND, "Small acts of courage can change history, and one ride on a city bus is a famous example. Rosa Parks, a civil rights activist from {B} refused to give up her seat on a Montgomery bus in 1955.",
    ["Alabama,", "Alabama", "Alabama;", "Alabama:"],
    "The phrase &ldquo;a civil rights activist from Alabama&rdquo; opens with a comma, so it must close with a comma: &ldquo;Alabama,&rdquo;. A semicolon or colon would cut the subject off from its verb, &ldquo;refused.&rdquo;")
SEC("colon", BND, "The science class held a contest to see whose paper airplane could fly the farthest. To make the airplanes, students needed only three {B} paper, a ruler, and a pencil.",
    ["supplies:", "supplies;", "supplies", "supplies, such as:"],
    "A complete sentence that introduces a list takes a colon: &ldquo;supplies:&rdquo;. A semicolon must join two complete sentences, and the version with no punctuation runs the list into the sentence.")
SEC("however", BND, "The soccer team wanted to win the city tournament. The players practiced every day for a month. On the day of the tournament, {B} two players were sick and couldn't play.",
    ["however,", "however;", "however", "however:"],
    "&ldquo;however,&rdquo; with a comma is right: &ldquo;However&rdquo; sits in the middle of a single sentence here, so commas set it off. A semicolon or colon after it would break the sentence apart.")
SEC("possessive", FSS, "The museum held an exhibit about two painters who were friends. The two {B} paintings were displayed side by side so that visitors could compare their styles.",
    ["artists'", "artist's", "artists", "artist"],
    "The paintings belong to two artists, so the plural possessive &ldquo;artists'&rdquo; is right. &ldquo;Artist's&rdquo; is singular, and &ldquo;artists&rdquo; and &ldquo;artist&rdquo; show no possession.")

# ====================================================================== Transitions
TR("Penguins are birds, and like other birds, they have wings and feathers. Unlike most birds, penguins cannot fly. {B} they are excellent swimmers, using their wings like flippers to move quickly through the water.",
   ["However,", "Therefore,", "For example,", "Similarly,"],
   "&ldquo;However,&rdquo; sets up a contrast: penguins can't fly, but they swim well. &ldquo;Therefore&rdquo; would mean swimming results from not flying, and nothing here is an example or a similarity.")
TR("This vegetable soup takes about thirty minutes to make. To make the soup, first chop the onions and carrots. {B} cook them in a large pot with a little oil until they are soft.",
   ["Next,", "However,", "For instance,", "In contrast,"],
   "The text gives steps in order, so &ldquo;Next,&rdquo; introduces the second step. The other transitions signal a contrast or an example, not a sequence.")
TR("Students had asked for more evening study space. The library extended its hours to stay open until 10:00 p.m. {B} many more students now study there in the evening.",
   ["As a result,", "In contrast,", "Nevertheless,", "For example,"],
   "Longer hours cause more evening visits, so &ldquo;As a result,&rdquo; fits. There is no contrast here, and the sentence with the blank isn't an example of the one before it.")
TR("Deserts can be very hot during the day and cool at night. Many desert animals avoid the heat of the day. {B} the fennec fox sleeps in a cool underground den and hunts at night.",
   ["For example,", "However,", "In addition,", "Finally,"],
   "The fennec fox is one desert animal that avoids the heat, so &ldquo;For example,&rdquo; fits. &ldquo;However&rdquo; would signal a contrast, and nothing in the text is a list or a series of steps.")
TR("The town replaced its bridge over the river last year. The old bridge was narrow and could carry only a few cars at a time. {B} the new bridge has four wide lanes and can handle heavy traffic.",
   ["In contrast,", "Similarly,", "As a result,", "For example,"],
   "The sentences compare a narrow old bridge with a wide new one, so &ldquo;In contrast,&rdquo; fits. &ldquo;Similarly&rdquo; signals a likeness, and the new bridge's lanes aren't a result of the old bridge being narrow.")
TR("Doctors recommend that most people be active for at least thirty minutes a day. Regular exercise strengthens the heart. {B} it can improve sleep and help people manage stress.",
   ["In addition,", "Instead,", "In contrast,", "For instance,"],
   "The sentence with the blank adds more benefits, so &ldquo;In addition,&rdquo; fits. &ldquo;Instead&rdquo; and &ldquo;In contrast&rdquo; signal opposition, and better sleep isn't an example of a stronger heart.")
TR("The history test covered three chapters about the American Revolution. Jordan studied for the history test every night for a week. {B} he earned the highest score in the class.",
   ["Consequently,", "However,", "Similarly,", "For example,"],
   "The high score followed from all the studying, so &ldquo;Consequently,&rdquo; fits. &ldquo;However&rdquo; would suggest the studying didn't help.")

# ====================================================================== Rhetorical Synthesis
_q("EXPR", "Rhetorical Synthesis", "synthesis",
   notes(["The Mississippi River flows through or along ten US states.", "It begins at Lake Itasca in Minnesota.", "It ends at the Gulf of Mexico.", "It is about 2,340 miles long."]),
   "The student wants to state where the Mississippi River begins. " + SYN,
   ["The Mississippi River begins at Lake Itasca in Minnesota.", "The Mississippi River is about 2,340 miles long.",
    "The Mississippi River ends at the Gulf of Mexico.", "The Mississippi River flows through or along ten US states."],
   "The goal is where the river <i>begins</i>, and only the choice “The Mississippi River begins at Lake Itasca in Minnesota.” says that. The others give its length, its end, or the states it passes.")
_q("EXPR", "Rhetorical Synthesis", "synthesis",
   notes(["The cheetah is the fastest land animal.", "It can run up to about 70 miles per hour.", "It can reach top speed in only a few seconds.", "Cheetahs live mainly in Africa."]),
   "The student wants to emphasize how fast the cheetah is. " + SYN,
   ["The cheetah, the fastest land animal, can run up to about 70 miles per hour.", "Cheetahs live mainly in Africa.",
    "Cheetahs are large cats with spotted coats.", "The cheetah is one of many animals that live in Africa."],
   "The goal is speed. Only the choice “The cheetah, the fastest land animal, can run…” gives the speed, about 70 miles per hour, and calls it the fastest land animal. The others describe where cheetahs live or what they look like, not their speed.")

# ====================================================================== Central Ideas and Details
_q("INFO", "Central Ideas and Details", "mainidea",
   "<p>Many people think of honey only as a sweet food, but people have used it in other ways for thousands of years. Ancient Egyptians put honey on wounds, and some modern hospitals use special honey in bandages because it can help keep wounds clean.</p>",
   MAIN,
   ["People have used honey for purposes other than food for a long time.", "Honey is sweeter than any other natural food.",
    "Ancient Egyptians ate more honey than people do today.", "Most hospitals no longer use bandages."],
   "The text says honey has long had uses beyond food and gives examples from ancient and modern times, so the main idea is the choice “People have used honey for purposes other than food…”. The other choices aren't supported.")
_q("INFO", "Central Ideas and Details", "mainidea",
   "<p>The following text is adapted from a short story. Nora has just moved to a new town.</p><p>On her first morning, Nora stood at the edge of the schoolyard, holding her backpack straps tightly. Everyone else seemed to know where to go. Then a girl with a green scarf waved and called, &ldquo;You can sit with us!&rdquo; Nora smiled for the first time all day.</p>",
   "Based on the text, how does Nora most likely feel after the girl invites her to sit with the group?",
   ["Happier and more welcome", "Angry and embarrassed", "Bored and sleepy", "Confused about the schedule"],
   "Nora &ldquo;smiled for the first time all day&rdquo; after being invited to sit with the group, so she feels “Happier and more welcome”. Nothing in the text suggests anger, boredom, or confusion about a schedule.")
_q("INFO", "Central Ideas and Details", "mainidea",
   "<p>Community gardens give city residents a place to grow their own fruits and vegetables. Researchers who studied several of these gardens found that they also bring neighbors together: gardeners often share tools, trade advice, and become friends while they work.</p>",
   MAIN,
   ["Community gardens provide food and also help build friendships among neighbors.", "City residents cannot grow vegetables at home.",
    "Gardeners should not share their tools.", "Researchers prefer to grow fruits rather than vegetables."],
   "The text describes two benefits, homegrown food and neighbors getting to know each other, so the main idea is the choice “Community gardens provide food and also help build…”. The other choices aren't stated or contradict the text.")
_q("INFO", "Central Ideas and Details", "mainidea",
   "<p>Each fall, the town of Maple Ridge holds a contest for the largest pumpkin. This year's winner weighed more than 1,000 pounds. The farmer who grew it said she watered the pumpkin every day and protected it from frost with blankets.</p>",
   "According to the text, what did the farmer do to help her pumpkin grow?",
   ["She watered it every day and protected it from frost.", "She planted it in the spring with a group of friends.",
    "She moved it to a greenhouse in the winter.", "She fed it a special fertilizer from another town."],
   "The farmer &ldquo;watered the pumpkin every day and protected it from frost with blankets,&rdquo; which matches the choice “She watered it every day and protected it from frost.” The other actions aren't mentioned.")
_q("INFO", "Central Ideas and Details", "mainidea",
   "<p>Some birds use tools. Researchers have watched certain crows bend twigs into hooks and use them to pull insects out of holes in trees. This behavior shows that the birds can plan ahead and solve problems.</p>",
   MAIN,
   ["Some crows make and use tools, which shows they can solve problems.", "Crows eat only insects that live inside trees.",
    "Researchers taught crows how to bend twigs.", "Most birds build their nests inside tree holes."],
   "The text describes crows making hook tools and says this shows planning and problem solving, which is the choice “Some crows make and use tools, which shows…”. It never says crows eat only insects, that researchers taught them, or anything about nests.")

# ====================================================================== Command of Evidence
_q("INFO", "Command of Evidence", "evidence",
   "<p>Many parents read to their young children, and researchers have studied whether this helps the children learn. A student claims that reading aloud to young children helps them learn new words.</p>",
   "Which finding, if true, would most directly support the student's claim?",
   ["Children who were read to aloud every day learned more new words in a year than children who were not.", "Many parents read aloud to their children at bedtime.",
    "Some children prefer picture books to chapter books.", "Libraries in many cities offer free story time for families."],
   "The claim connects reading aloud with learning words. Only the finding “Children who were read to aloud every day learned more new words…” compares word learning between children who were read to and those who weren't. The others don't mention word learning.")
_q("INFO", "Command of Evidence", "evidence",
   "<p>Mosses are small plants that often grow on rocks, logs, and the ground in forests. A scientist claims that a certain kind of moss grows best in shady places.</p>",
   "Which finding, if true, would most directly support the scientist's claim?",
   ["Moss planted in the shade grew twice as much as moss planted in full sun.", "The moss is found on several continents.",
    "Some insects live in patches of the moss.", "The moss turns brown in very cold weather."],
   "The claim is about shade and growth, so the support must compare growth in shade with growth in sun: “Moss planted in the shade grew twice as much…”. The other findings say nothing about shade.")
_q("INFO", "Command of Evidence", "evidence",
   "<p>In the poem &ldquo;The Rainy Day&rdquo; by Henry Wadsworth Longfellow, the speaker describes a gloomy day. In the first lines, the speaker emphasizes how cold and dark the weather is.</p>",
   "Which quotation from the poem most effectively illustrates the claim?",
   ["&ldquo;The day is cold, and dark, and dreary; / It rains, and the wind is never weary;&rdquo;", "&ldquo;Be still, sad heart! and cease repining;&rdquo;",
    "&ldquo;Thy fate is the common fate of all,&rdquo;", "&ldquo;Some days must be dark and dreary.&rdquo;"],
   "The claim is about the weather being cold and dark in the first lines. The quotation “The day is cold, and dark, and dreary; / It rains…” names both. The others speak to the sad heart or to fate, and &ldquo;Some days must be dark and dreary&rdquo; is a general statement that never mentions cold.")
_q("INFO", "Command of Evidence", "quant",
   "<p>A school wanted to know which clubs and teams to fund next year, so it surveyed students about their favorite after-school activity. The student council claims that sports were the most popular choice.</p>" +
   TB(["Activity", "Number of students"], [["Sports", "142"], ["Music", "96"], ["Art club", "61"], ["Robotics", "54"]]),
   "Which choice most effectively uses data from the table to support the student council's claim?",
   ["More students chose sports (142) than any other activity.", "Music was chosen by 96 students.",
    "Robotics was chosen by 54 students.", "Art club was chosen by fewer students than music."],
   "To show sports was the <i>most</i> popular, the support must compare sports with the other activities: “More students chose sports (142) than any other activity.” The other choices describe other activities only.")
_q("INFO", "Command of Evidence", "quant",
   "<p>Parks often get more visitors in warm weather. A park ranger recorded the number of visitors to a state park in four months. The ranger notes that the park had the most visitors in ______</p>".replace("______", B) +
   TB(["Month", "Visitors"], [["April", "3,200"], ["May", "4,800"], ["June", "7,100"], ["July", "6,500"]]),
   DATA,
   ["June.", "April.", "May.", "July."],
   "The largest number in the table is 7,100, in June, so “June.” completes the statement. July is close, with 6,500, but smaller.")
_q("INFO", "Command of Evidence", "quant",
   "<p>For a science project, a student planted four types of seeds in the same soil and recorded how long each type took to sprout. The student says that the seeds that sprouted fastest were the ______</p>".replace("______", B) +
   TB(["Seed type", "Days to sprout"], [["Bean", "6"], ["Radish", "3"], ["Squash", "8"], ["Carrot", "14"]]),
   DATA,
   ["radish seeds.", "bean seeds.", "squash seeds.", "carrot seeds."],
   "The fastest seeds took the fewest days. Radish seeds sprouted in 3 days, fewer than any other type, so “radish seeds.” is right. Carrot seeds took the longest.")
_q("INFO", "Command of Evidence", "quant",
   "<p>A town started a program to plant more shade trees. It counted the trees planted in its parks over four years. A town official says the number of trees planted went up every year.</p>" +
   TB(["Year", "Trees planted"], [["2021", "120"], ["2022", "185"], ["2023", "240"], ["2024", "310"]]),
   "Which choice most effectively uses data from the table to support the official's statement?",
   ["The number of trees planted rose from 120 in 2021 to 185, 240, and then 310 in the following years.", "The town planted 310 trees in 2024.",
    "The town planted 120 trees in 2021.", "The town planted 240 trees in 2023 and 310 in 2024."],
   "&ldquo;Went up every year&rdquo; needs every year's number, so the choice “The number of trees planted rose from 120 in 2021…” is right. Single years, or just two of them, can't show a rise every year.")

# ====================================================================== Inferences
_q("INFO", "Inferences", "inference",
   f"<p>A gardener planted the same kind of tomato in two beds. One bed got full sun all day, and the other was shaded by a tall fence for most of the day. By the end of the summer, the plants in the sunny bed had produced many more tomatoes. This suggests that these tomato plants {B}</p>",
   INFER,
   ["produce more fruit when they get more sunlight.", "grow best when they are planted near a fence.", "need less water than other kinds of plants.", "produce the same amount of fruit in any location."],
   "The only difference between the beds was sunlight, and the sunny bed produced more, so the plants likely “produce more fruit when they get more sunlight.” Nothing in the text tests water, and the fence bed did worse, not better.")
_q("INFO", "Inferences", "inference",
   f"<p>A bakery sells out of its blueberry muffins by 9:00 a.m. almost every day, while its other muffins are often still available in the afternoon. The owner could reasonably conclude that {B}</p>",
   INFER,
   ["blueberry muffins are the most popular muffins at the bakery.", "the bakery should stop selling blueberry muffins.",
    "customers do not like any muffins in the afternoon.", "the other muffins are more expensive than blueberry muffins."],
   "Selling out early every day while other kinds remain suggests customers want blueberry muffins most: “blueberry muffins are the most popular muffins at the bakery.” Nothing supports stopping sales or a difference in price.")
_q("INFO", "Inferences", "inference",
   f"<p>Students in a class measured the temperature of a cup of hot water every five minutes. The temperature dropped quickly at first and then more slowly as the water got closer to the temperature of the room. Based on these results, the water will most likely {B}</p>",
   INFER,
   ["keep cooling until it reaches about room temperature.", "start to heat up again after an hour.", "freeze if it is left on the table overnight.", "stay at its starting temperature."],
   "The water cools more and more slowly as it nears room temperature, so it will likely “keep cooling until it reaches about room temperature.” Water on a table in a room won't freeze or heat up on its own, and it already cooled from the start.")

# ====================================================================== Text Structure and Purpose
_q("CRAFT", "Text Structure and Purpose", "structure",
   "<p>Each spring, the town of Riverside holds a cleanup day. Volunteers pick up litter along the river, plant flowers in public spaces, and repaint park benches. Last year, more than three hundred people took part, and the town collected over two tons of trash.</p>",
   PURPOSE,
   ["To describe a yearly community event and what it accomplishes", "To argue that rivers should be closed to the public",
    "To explain how flowers are grown", "To compare two different towns"],
   "The text describes the cleanup day, what volunteers do, and the results, so its purpose is the choice “To describe a yearly community event and what it…”. It makes no argument about closing rivers and compares no towns.")
_q("CRAFT", "Text Structure and Purpose", "structure",
   "<p>Bats are often thought of as pests, but they are helpful to people. Many bats eat huge numbers of insects, including mosquitoes, each night. Other bats spread seeds and pollinate plants such as bananas and mangoes.</p>",
   PURPOSE,
   ["To explain ways that bats are helpful to people", "To describe how bats find their way in the dark",
    "To argue that people should keep bats as pets", "To list the foods that people grow"],
   "The text says bats are helpful and gives examples: eating insects and spreading seeds and pollen. Its purpose is the choice “To explain ways that bats are helpful to people”. It never discusses how bats navigate or keeping them as pets.")
_q("CRAFT", "Text Structure and Purpose", "structure",
   "<p>Recycling paper saves trees and energy. <u>However, paper can be recycled only a limited number of times, because its fibers get shorter and weaker each time.</u> For this reason, recycled paper is often mixed with new fibers.</p>",
   "Which choice best describes the function of the underlined sentence in the text as a whole?",
   ["It presents a limit on recycling paper that explains the practice described in the next sentence.", "It argues that people should stop recycling paper.",
    "It describes how trees are grown for paper.", "It gives an example of how recycling saves energy."],
   "The underlined sentence names a limit (fibers weaken), and the next sentence explains what people do about it (mix in new fibers). So it is the choice “It presents a limit on recycling paper that explains…”. It doesn't argue against recycling.")

# ====================================================================== Cross-Text Connections
_q("CRAFT", "Cross-Text Connections", "crosstext",
   "<p class='txtlabel'>Text 1</p><p>Some people think homework should be banned in elementary school. They say young children need time to play, rest, and spend time with their families after a full day of classes.</p>"
   "<p class='txtlabel'>Text 2</p><p>A small amount of homework can help young students. Short reading assignments, for example, build good habits and let families see what children are learning, as long as the work takes only a few minutes.</p>",
   "Based on the texts, how would the author of Text 2 most likely respond to the people described in Text 1?",
   ["By suggesting that a little homework can be useful if it doesn't take much time", "By agreeing that all homework should be banned",
    "By arguing that children should have more homework than older students", "By claiming that families never help with homework"],
   "Text 2 supports short, small assignments, so its author would answer the call for a ban “By suggesting that a little homework can be useful…”. Text 2 doesn't agree with a ban or call for more homework.")

# ====================================================================== Standard English Conventions (more)
SEC("pronoun", FSS, "Kai and his sister spent a Saturday building a wooden birdhouse from a kit. When they finished, {B} hung it on a branch outside the kitchen window.",
    ["they", "he", "it", "she"],
    "&ldquo;they&rdquo; refers to both people who finished the birdhouse, Kai and his sister. &ldquo;He&rdquo; or &ldquo;she&rdquo; would name only one of them, and &ldquo;it&rdquo; would mean the birdhouse.")
SEC("agreement", FSS, "More than two hundred people have signed up for the town's charity race, which raises money for the local food bank. Each of the runners {B} a water bottle at the start of the race.",
    ["receives", "receive", "are receiving", "have received"],
    "The subject is &ldquo;Each,&rdquo; which is singular, so &ldquo;receives&rdquo; is right. &ldquo;Runners&rdquo; is in a phrase that describes &ldquo;each&rdquo;; plural verbs are the trap.")

# ====================================================================== Words in Context (more)
WC("The park has trails for every skill level. The Lakeside Trail is {B} for beginners. It is flat, well marked, and only two miles long, so most families can finish it in about an hour.",
   ["suitable", "dangerous", "closed", "confusing"],
   "A flat, well-marked, short trail is right for beginners, so it is &ldquo;suitable.&rdquo; Those same details show it isn't dangerous or confusing.")
