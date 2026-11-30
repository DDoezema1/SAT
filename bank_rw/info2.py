"""Information and Ideas, second batch (ids RW-IB-xx): evidence, data, inference, and
central-idea questions. Keyed choice first; the app shuffles choices. Tables use invented
data, as many official data questions do."""
from .questions import Q, B, INFER

_n = [0]
SUPPORT = "Which finding, if true, would most directly support the {}?"
WEAKEN = "Which finding, if true, would most directly weaken the {}?"
QUOTE = "Which quotation from the {} most effectively illustrates the claim?"
DATA = "Which choice most effectively uses data from the table to support the {}?"
MAIN = "Which choice best states the main idea of the text?"


def _q(skill, rule, diff, passage, stem, choices, explain):
    _n[0] += 1
    Q(id=f"RW-IB-{_n[0]:02d}", domain="INFO", skill=skill, diff=diff, rule=rule,
      passage=passage, stem=stem, choices=choices, answer="A", explain=explain)


def EV(diff, text, stem, choices, explain):
    _q("Command of Evidence", "evidence", diff, "<p>" + text + "</p>", stem, choices, explain)


def TB(head, rows):
    return ("<table class='data'><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>" +
            "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>")


def QT(diff, text, head, rows, who, choices, explain):
    _q("Command of Evidence", "quant", diff, "<p>" + text + "</p>" + TB(head, rows), DATA.format(who), choices, explain)


def IN(diff, text, choices, explain):
    _q("Inferences", "inference", diff, "<p>" + text + f" {B}</p>", INFER, choices, explain)


def MI(diff, text, stem, choices, explain):
    _q("Central Ideas and Details", "mainidea", diff, text if text.startswith("<p>") else "<p>" + text + "</p>", stem, choices, explain)


# ====================================================================== evidence: support / weaken
EV(2, "In autumn, the leaves of many trees turn brilliant red or yellow before they fall. Some biologists have proposed that these colors act as a warning signal to aphids, small insects that lay their eggs on trees in autumn: a tree that can afford to produce bright pigments, the reasoning goes, is likely to have strong chemical defenses as well, so aphids would do better to avoid it.",
   SUPPORT.format("biologists' proposal"),
   ["In experiments, aphids landed far less often on branches with bright red leaves than on branches with green leaves from trees of the same species.",
    "Some tree species keep their leaves green until they fall.",
    "Aphids lay their eggs on many kinds of plants besides trees.",
    "The pigments that produce red autumn colors are made in the leaves as the weather cools."],
   "The proposal predicts that aphids avoid brightly colored trees. A finding that aphids land less often on bright red branches is exactly what the proposal predicts. The other findings, even if true, don't test the warning-signal idea.")
EV(2, "African elephants have enormous ears, each up to about 2 meters long. Many biologists think the ears help the animals stay cool: blood flowing through the thin, wide ears can release heat into the air, especially when an elephant flaps them.",
   WEAKEN.format("biologists' view"),
   ["Elephants flap their ears no more often on hot days than on cool days, and blood flow to their ears does not increase as the air gets warmer.",
    "Asian elephants, which live in somewhat cooler forests, have smaller ears than African elephants.",
    "Elephants also cool off by spraying water and mud on their bodies.",
    "Elephants can hear sounds too low in pitch for humans to hear."],
   "If the ears release heat, elephants should use them more when it's hot. Finding no change in flapping or blood flow with temperature undercuts the idea. Smaller ears in a cooler habitat would support the view, and other ways of cooling or hearing are irrelevant.")
EV(3, "Green roofs, which are covered with soil and plants, are known to lower the cost of cooling the buildings beneath them in summer. Researchers have debated why. Some attribute the effect mainly to evaporation, as water evaporating from soil and leaves carries heat away. Others argue that the main reason is insulation: the layer of soil and plants simply slows the flow of heat from the sun-baked roof into the building.",
   SUPPORT.format("argument that insulation is the main reason"),
   ["During a dry summer, green roofs that were not watered lowered buildings' cooling costs nearly as much as green roofs that were watered regularly.",
    "Green roofs with more kinds of plants lowered cooling costs more than green roofs with fewer kinds of plants.",
    "Green roofs cost more to install than ordinary roofs did.",
    "Water evaporated faster from green roofs on hot days than on cool days."],
   "Evaporation needs water. If dry, unwatered roofs cut cooling costs almost as much as watered ones, evaporation can't be doing most of the work, which supports insulation. Faster evaporation on hot days fits the evaporation explanation instead, and installation cost says nothing about why the roofs cool buildings.")
EV(3, "In one well-known line of research, scientists wearing a particular rubber mask captured and released a number of wild crows. For years afterward, crows in the area scolded and dived at anyone wearing that mask, even though the people wearing it had never harmed them. The researchers concluded that crows can recognize and remember individual human faces that they associate with danger.",
   WEAKEN.format("researchers' conclusion"),
   ["Crows that had been captured by someone wearing the mask scolded people wearing a completely different mask just as often as people wearing the original one.",
    "Crows that had never been captured also scolded people wearing the mask.",
    "Crows live in family groups and can live for more than ten years.",
    "Crows scolded the masked researchers more often in spring than in autumn."],
   "The conclusion is that crows recognize a <i>specific</i> face. If they scolded any masked person equally, they weren't recognizing that face at all. Uncaptured crows joining in suggests crows learn from one another, which doesn't weaken face recognition.")
EV(2, "Dogs are unusually good at following a person's pointing gesture to find hidden food, something even chimpanzees often fail to do. Some researchers argue that this ability is largely inborn, the result of thousands of years of domestication, rather than something each dog learns from living with people.",
   SUPPORT.format("researchers' argument"),
   ["Eight-week-old puppies with very little experience with people followed human pointing to find hidden food about as well as adult dogs did.",
    "Wolves raised from birth by people followed human pointing about as well as dogs did.",
    "Adult dogs that had lived with families for many years followed pointing better than puppies did.",
    "Dogs can also learn to respond to spoken words such as &ldquo;sit&rdquo; and &ldquo;stay.&rdquo;"],
   "If puppies with almost no human contact already follow pointing well, the skill can't depend much on learning, which supports an inborn ability. Human-raised wolves succeeding would suggest learning matters, and adults outperforming puppies would point to experience.")
EV(3, "Over the past several decades, populations of a mountain frog have crashed across a large region. Some scientists blame pesticides drifting from farms in nearby valleys. Others argue that the main cause is chytrid, a fungal disease that has killed amphibians on several continents.",
   SUPPORT.format("argument that the fungal disease is the main cause"),
   ["Frog populations in remote lakes far from any farmland declined just as sharply as populations near farms, and dead frogs from both kinds of sites were infected with chytrid.",
    "Pesticide levels in valley streams have risen over the same decades that the frogs declined.",
    "The frogs lay their eggs in shallow water near lake shores.",
    "Some other amphibian species in the region have not declined."],
   "If frogs far from any farms declined just as much, and the fungus is present at both kinds of sites, pesticides can't explain the pattern but the fungus can. Rising pesticide levels would support the other argument.")
EV(2, "After a city installed red-light cameras at twenty intersections, the number of accidents at those intersections fell by 15 percent the following year. City officials credited the cameras with the improvement.",
   WEAKEN.format("officials' conclusion"),
   ["During the same year, accidents also fell by about 15 percent at the city's intersections that had no cameras.",
    "The cameras issued thousands of tickets in their first year.",
    "Most of the twenty intersections had been among the city's busiest.",
    "Several other cities have installed red-light cameras."],
   "If intersections without cameras improved by the same amount, something other than the cameras probably caused the drop. The number of tickets and the busyness of the intersections don't show whether the cameras caused the decline.")
EV(3, "Psychologists have proposed that sleep does more than simply rest the brain: it actively strengthens memories formed during the preceding hours, so that what people learn shortly before sleeping is especially well preserved.",
   SUPPORT.format("psychologists' proposal"),
   ["Students who learned a list of words in the evening and then slept recalled more of the words twelve hours later than students who learned the list in the morning and stayed awake for the next twelve hours.",
    "Students who slept at least eight hours a night reported feeling more alert than students who slept less.",
    "Students recalled more words from short lists than from long lists, regardless of when they slept.",
    "Students who studied in quiet rooms recalled more words than students who studied in noisy rooms."],
   "The proposal is that sleep after learning strengthens memory. Comparing equal twelve-hour gaps with and without sleep isolates that effect, and the sleep group remembered more. Feeling alert, list length, and noise don't address it.")
EV(2, "Ecologists studying a lakeside plant whose stems are covered in sticky hairs have proposed that the hairs protect it from crawling insects, such as ants, that steal nectar from its flowers without pollinating them.",
   SUPPORT.format("ecologists' proposal"),
   ["When researchers removed the hairs from some stems, ants reached the flowers on those stems far more often than on stems with the hairs left in place.",
    "Bees, which pollinate the plant, visit its flowers mostly in the morning.",
    "The plant grows only in damp soil near the lake shore.",
    "Other plants near the lake also have hairy stems."],
   "Removing the hairs and seeing ants reach the flowers more often shows the hairs block crawling insects. The other choices don't connect the hairs to ants at all.")
EV(3, "Researchers studying how young children learn words have long counted how many words children hear from adults each day. More recent work suggests that a different measure may matter more: the number of conversational turns, back-and-forth exchanges in which an adult and a child take turns speaking.",
   SUPPORT.format("suggestion that conversational turns may matter more than the number of words heard"),
   ["Among children who heard similar numbers of words each day, those who took part in more conversational turns showed greater growth in vocabulary.",
    "Children who heard more words each day also tended to take part in more conversational turns.",
    "Children's vocabularies grow fastest between the ages of two and four.",
    "Adults speak more slowly to young children than to other adults."],
   "To show turns matter more than words heard, you need to compare children who heard the same number of words but differed in turns. The finding “Among children who heard similar numbers of…” does that. The finding “Children who heard more words each day…” links the two measures without separating their effects.")
EV(2, "Archaeologists studying a stone structure built more than 4,000 years ago have suggested that it was designed to mark the winter solstice, the shortest day of the year.",
   SUPPORT.format("archaeologists' suggestion"),
   ["On the winter solstice, sunlight enters a narrow opening in the structure's east wall and lights up a carved spiral on the back wall, which sunlight does not reach on any other day.",
    "The structure was built from stones carried from a site several kilometers away.",
    "People continued to visit the structure for centuries after it was built.",
    "Carved spirals have also been found on stones at other sites in the region."],
   "A beam of light that reaches a carving only on the solstice shows the structure is aligned to that day. Where the stones came from and how long people visited don't connect the structure to the solstice.")
EV(3, "When a town raised its minimum wage, employment at its restaurants fell by about 4 percent over the next year. Some economists concluded that the higher wage caused restaurants to cut jobs.",
   WEAKEN.format("economists' conclusion"),
   ["During the same year, restaurant employment fell by about 4 percent in a neighboring town that did not raise its minimum wage.",
    "Many restaurants in the town raised their menu prices after the wage increase.",
    "Restaurant employment had grown steadily in the town for the previous five years.",
    "Most restaurant workers in the town earned close to the minimum wage."],
   "If a similar town without a wage increase lost the same share of restaurant jobs, something else, such as the regional economy, probably caused the decline. Higher menu prices and a history of growth don't show what caused the drop.")
EV(2, "Starting in 2013, a disease called sea star wasting killed millions of sea stars along the Pacific coast of North America. Some ecologists have argued that unusually warm ocean water was the main cause.",
   WEAKEN.format("ecologists' argument"),
   ["Sea star populations declined just as sharply in places where the water stayed cooler than normal as in places where it warmed.",
    "Sea stars in warmer water died more quickly than sea stars in cooler water.",
    "Water temperatures along the coast were unusually high in 2014 and 2015.",
    "Sea stars eat mussels and other shellfish."],
   "If sea stars died just as much where the water didn't warm, warm water can't be the main cause. Faster deaths in warmer water and high temperatures in 2014 and 2015 would support the argument.")

# ====================================================================== evidence: quotations from public-domain literature
EV(2, "&ldquo;O Captain! My Captain!&rdquo; is an 1865 poem by Walt Whitman, written after the assassination of Abraham Lincoln. In the poem, the speaker contrasts the joy of the crowds celebrating the ship's safe return with his own grief.",
   QUOTE.format("poem"),
   ["&ldquo;Exult O shores, and ring O bells! / But I with mournful tread, / Walk the deck my Captain lies, / Fallen cold and dead.&rdquo;",
    "&ldquo;O Captain! my Captain! our fearful trip is done, / The ship has weather'd every rack, the prize we sought is won,&rdquo;",
    "&ldquo;The port is near, the bells I hear, the people all exulting,&rdquo;",
    "&ldquo;Here Captain! dear father! / This arm beneath your head!&rdquo;"],
   "The claim has two parts, the crowd's joy and the speaker's grief. The &ldquo;Exult O shores&rdquo; lines set the celebrating shore (&ldquo;ring O bells&rdquo;) against the speaker's &ldquo;mournful tread.&rdquo; The other quotations show only celebration or only grief.")
EV(2, "&ldquo;Remember&rdquo; is a sonnet by Christina Rossetti, first published in 1862. In the poem, the speaker ultimately values the happiness of the person she is addressing more than being remembered after her death.",
   QUOTE.format("poem"),
   ["&ldquo;Better by far you should forget and smile / Than that you should remember and be sad.&rdquo;",
    "&ldquo;Remember me when I am gone away, / Gone far away into the silent land;&rdquo;",
    "&ldquo;When you can no more hold me by the hand,&rdquo;",
    "&ldquo;Only remember me; you understand / It will be late to counsel then or pray.&rdquo;"],
   "Only the lines about forgetting and smiling put the listener's happiness above being remembered. The other quotations ask to be remembered or describe parting.")
EV(3, "Sonnet 18 is a poem by William Shakespeare, first published in 1609. In the poem, the speaker claims that the beauty of the person he addresses will last as long as the poem itself is read.",
   QUOTE.format("poem"),
   ["&ldquo;So long as men can breathe or eyes can see, / So long lives this, and this gives life to thee.&rdquo;",
    "&ldquo;Shall I compare thee to a summer's day? / Thou art more lovely and more temperate:&rdquo;",
    "&ldquo;Rough winds do shake the darling buds of May, / And summer's lease hath all too short a date;&rdquo;",
    "&ldquo;Sometime too hot the eye of heaven shines,&rdquo;"],
   "The claim links the beauty's survival to the poem being read. Only the final couplet does that: as long as people read &ldquo;this&rdquo; poem, it gives life to the beloved. The other lines praise the beloved or describe summer's flaws.")

# ====================================================================== data tables
QT(1, "For a school newspaper article about study habits, a student surveyed 200 classmates about where they prefer to study. The student claims that the library was the most popular choice.",
   ["Location", "Percent of students"], [["Library", "42%"], ["Home", "35%"], ["Caf&eacute;", "15%"], ["Park", "8%"]], "student's claim",
   ["42% of students chose the library, more than chose any other location.",
    "35% of students chose to study at home.",
    "Fewer students chose the park than chose any other location.",
    "Together, the caf&eacute; and the park were chosen by 23% of students."],
   "The claim is that the library was the <i>most popular</i>, so the support must show the library beat every other choice. Only the choice “42% of students chose the library, more…” does.")
QT(1, "Farmers in the area pay close attention to spring rain, which affects when they can plant. A town's weather station recorded rainfall during the spring. A local reporter claims that April was the wettest month of the spring.",
   ["Month", "Rainfall (inches)"], [["March", "3.1"], ["April", "4.6"], ["May", "3.8"]], "reporter's claim",
   ["April had 4.6 inches of rain, more than March (3.1 inches) or May (3.8 inches).",
    "May had 3.8 inches of rain.",
    "March had less rain than May.",
    "The total rainfall for the spring was 11.5 inches."],
   "Showing April was the <i>wettest</i> requires comparing it with both other months, as the choice “April had 4.6 inches of rain, more…” does.")
QT(2, "A city transit agency is replacing its diesel buses with electric ones. An agency official claims that the number of electric buses more than doubled from 2018 to 2023 while the number of diesel buses fell.",
   ["Year", "Electric buses", "Diesel buses"], [["2018", "40", "310"], ["2023", "85", "240"]], "official's claim",
   ["Electric buses increased from 40 to 85, while diesel buses decreased from 310 to 240.",
    "Electric buses increased from 40 to 85.",
    "In 2023, the agency had 240 diesel buses and 85 electric buses.",
    "In both years, the agency had more diesel buses than electric buses."],
   "The claim has two parts: electric buses more than doubled (40 to 85) <i>and</i> diesel buses fell (310 to 240). Only the choice “Electric buses increased from 40 to 85,…” supports both.")
QT(2, "Like many museums, one city's history museum closed for several months in 2020 and then reopened gradually. It tracked its annual attendance. The museum's director claims that the largest one-year increase in attendance came between 2021 and 2022.",
   ["Year", "Attendance"], [["2019", "12,400"], ["2020", "3,100"], ["2021", "7,900"], ["2022", "13,200"], ["2023", "14,000"]], "director's claim",
   ["Attendance rose by 5,300 from 2021 to 2022, more than it rose from 2020 to 2021 (4,800) or from 2022 to 2023 (800).",
    "Attendance in 2022 was higher than in any earlier year.",
    "Attendance fell from 12,400 in 2019 to 3,100 in 2020.",
    "Attendance in 2023 was 14,000, the highest of any year shown."],
   "The claim is about the largest <i>increase</i>, so the support must compare year-to-year changes. Only the choice “Attendance rose by 5,300 from 2021 to…” does; the others describe levels, not increases.")
QT(2, "Ecologists studying a river valley counted bird species at four sites with different amounts of tree cover. They claim that sites with more tree cover had more bird species.",
   ["Site", "Tree cover", "Bird species"], [["A", "20%", "12"], ["B", "45%", "19"], ["C", "70%", "27"], ["D", "85%", "31"]], "ecologists' claim",
   ["As tree cover increased from 20% at Site A to 85% at Site D, the number of bird species rose steadily from 12 to 31.",
    "Site D had 31 bird species.",
    "Site B had 45% tree cover.",
    "Site A had both the least tree cover and the fewest bird species."],
   "The claim describes a pattern across sites. The choice “As tree cover increased from 20% at…” shows species rising steadily as tree cover rises across all four sites; one site alone can't show a pattern.")
QT(3, "A student grew tomatoes in four plots that received different amounts of water. The student claims that, in general, plots that received more water produced more tomatoes, but the plot with the most water did not produce the most.",
   ["Plot", "Water (liters per day)", "Tomatoes harvested (kilograms)"], [["1", "10", "4.1"], ["2", "15", "5.6"], ["3", "20", "6.8"], ["4", "25", "6.2"]], "student's claim",
   ["Yields rose from 4.1 to 6.8 kilograms as water increased from 10 to 20 liters, but Plot 4, which got the most water (25 liters), produced only 6.2 kilograms.",
    "Plot 3 produced 6.8 kilograms of tomatoes, the most of any plot.",
    "Plot 1 received the least water and produced the fewest tomatoes.",
    "Each plot received 5 more liters of water per day than the plot before it."],
   "The claim has a general trend <i>and</i> an exception. Only the choice “Yields rose from 4.1 to 6.8 kilograms…” shows both: rising yields up to 20 liters, then a lower yield for the 25-liter plot.")
QT(3, "A transportation researcher compared commuting by bicycle in two cities. She claims that although City B has more bicycle commuters, a larger share of City A's commuters ride bicycles.",
   ["City", "Total commuters", "Bicycle commuters", "Share who cycle"], [["A", "80,000", "9,600", "12%"], ["B", "400,000", "20,000", "5%"]], "researcher's claim",
   ["City B has more bicycle commuters (20,000 to 9,600), but 12% of City A's commuters cycle, compared with 5% of City B's.",
    "City B has 400,000 commuters, five times as many as City A.",
    "12% of City A's commuters ride bicycles.",
    "City B has 20,000 bicycle commuters."],
   "The claim contrasts the <i>number</i> of cyclists with the <i>share</i> who cycle. Only the choice “City B has more bicycle commuters (20,000…” gives both comparisons.")
QT(2, "In a sleep study, 120 adults kept a daily record for one month of when they exercised and how long they slept. A researcher claims that participants who exercised in the morning slept longer, on average, than those who exercised in the evening.",
   ["Exercise time", "Average sleep (hours)"], [["Morning", "7.4"], ["Afternoon", "7.2"], ["Evening", "6.8"], ["No exercise", "6.9"]], "researcher's claim",
   ["Morning exercisers slept an average of 7.4 hours, compared with 6.8 hours for evening exercisers.",
    "Afternoon exercisers slept an average of 7.2 hours.",
    "Participants who did not exercise slept an average of 6.9 hours.",
    "Evening exercisers slept less than participants who did not exercise."],
   "The claim compares morning and evening exercisers, and only the choice “Morning exercisers slept an average of 7.4…” gives both of those averages.")
QT(3, "An agricultural researcher tested a new fertilizer on three crops, measuring yields in bushels per acre on matched test plots. She claims that the new fertilizer increased yields for corn but not for wheat.",
   ["Crop", "Yield with old fertilizer", "Yield with new fertilizer"], [["Corn", "150", "172"], ["Wheat", "61", "60"], ["Soybeans", "48", "55"]], "researcher's claim",
   ["Corn yields rose from 150 to 172 with the new fertilizer, while wheat yields stayed about the same (61 compared with 60).",
    "Soybean yields rose from 48 to 55 with the new fertilizer.",
    "Corn had the highest yields of the three crops with both fertilizers.",
    "Wheat yields were higher than soybean yields with both fertilizers."],
   "The claim names two crops: corn improved and wheat didn't. Only the choice “Corn yields rose from 150 to 172…” addresses both. Soybeans aren't part of the claim.")
QT(2, "Public libraries have been adding services beyond lending books. One library surveyed visitors about the main reason for their visit in 2023. The librarian claims that most visitors came to use computers or attend events rather than to borrow books.",
   ["Main reason for visit", "Percent of visitors"], [["Borrow books", "38%"], ["Use computers", "27%"], ["Attend an event", "24%"], ["Study", "11%"]], "librarian's claim",
   ["Together, 51% of visitors came to use computers (27%) or attend an event (24%), compared with 38% who came to borrow books.",
    "38% of visitors came to borrow books, more than came for any other single reason.",
    "Only 11% of visitors came to study.",
    "More visitors came to use computers than to attend an event."],
   "&ldquo;Most&rdquo; means more than half. Computers and events together account for 51%, a majority, as the choice “Together, 51% of visitors came to use…” shows. The choice “38% of visitors came to borrow books,…” is accurate but cuts against the claim.")
QT(3, "Using old photographs and satellite images, scientists measured how far a mountain glacier's front edge retreated in each decade. They claim that the glacier's retreat has sped up over time.",
   ["Decade", "Retreat (meters)"], [["1980s", "120"], ["1990s", "180"], ["2000s", "260"], ["2010s", "410"]], "scientists' claim",
   ["The glacier retreated more in each decade than in the one before, rising from 120 meters in the 1980s to 410 meters in the 2010s.",
    "The glacier retreated a total of 970 meters from the 1980s through the 2010s.",
    "The glacier retreated 410 meters in the 2010s.",
    "The glacier retreated 260 meters in the 2000s."],
   "&ldquo;Sped up&rdquo; means the retreat in each decade grew, as the choice “The glacier retreated more in each decade…” shows. A total distance or one decade's figure can't show acceleration.")
QT(2, "A grocery chain tested where on its shelves to place a new cereal. A marketing analyst claims that shoppers were most likely to buy the cereal when it was placed at eye level.",
   ["Shelf position", "Percent of shoppers who bought the cereal"], [["Top shelf", "4.2%"], ["Eye level", "9.8%"], ["Waist level", "6.1%"], ["Bottom shelf", "2.3%"]], "analyst's claim",
   ["9.8% of shoppers bought the cereal at eye level, a higher rate than at any other shelf position.",
    "Only 2.3% of shoppers bought the cereal when it was on the bottom shelf.",
    "More shoppers bought the cereal at waist level than on the top shelf.",
    "4.2% of shoppers bought the cereal on the top shelf."],
   "The claim says eye level was <i>best</i>, so the support must compare it with every other position, as the choice “9.8% of shoppers bought the cereal at…” does.")
QT(3, "A university tracked graduates of its engineering program. An administrator claims that women made up a growing share of the program's graduates even though the total number of graduates declined.",
   ["Year", "Total graduates", "Women graduates"], [["2015", "400", "120"], ["2019", "360", "144"], ["2023", "320", "160"]], "administrator's claim",
   ["Total graduates fell from 400 to 320, while the share who were women rose from 30% (120 of 400) to 50% (160 of 320).",
    "The number of women graduates rose from 120 in 2015 to 160 in 2023.",
    "The program had 80 fewer graduates in 2023 than in 2015.",
    "In 2019, 144 of the program's 360 graduates were women."],
   "The claim has two parts: total graduates declined <i>and</i> women's share grew. The choice “Total graduates fell from 400 to 320,…” shows both. A rising number of women alone doesn't prove a rising share.")
QT(2, "A conservation group restored a wetland next to a lake in 2019 and counted the bird species seen at the lake each year. The group claims that more bird species were seen at the lake after the restoration than before it.",
   ["Year", "Bird species seen"], [["2016", "41"], ["2017", "38"], ["2018", "44"], ["2020", "57"], ["2021", "61"], ["2022", "63"]], "group's claim",
   ["Before the restoration, 38 to 44 species were seen each year; afterward, 57 to 63 species were seen each year.",
    "63 species were seen in 2022.",
    "Fewer species were seen in 2017 than in 2016.",
    "More species were seen in 2021 than in 2020."],
   "The claim compares before and after the restoration. Only the choice “Before the restoration, 38 to 44 species…” gives both ranges, showing every later year beat every earlier one.")
QT(1, "A community center is deciding which day to close early for staff training. It counted its visitors each weekday for one week. The center's manager claims that Tuesday was the least busy day.",
   ["Day", "Visitors"], [["Monday", "310"], ["Tuesday", "185"], ["Wednesday", "240"], ["Thursday", "260"], ["Friday", "420"]], "manager's claim",
   ["Tuesday had 185 visitors, fewer than any other weekday.",
    "Friday had 420 visitors, more than any other weekday.",
    "Wednesday had 240 visitors.",
    "Monday had more visitors than Thursday."],
   "&ldquo;Tuesday had 185 visitors, fewer than any other weekday.&rdquo; is right: showing Tuesday was the least busy requires comparing it with every other day.")
QT(3, "Researchers measured how well a vaccine prevented illness in three age groups. They claim that the vaccine's effectiveness was similar across all three groups.",
   ["Age group", "Effectiveness"], [["18&ndash;39", "91%"], ["40&ndash;64", "89%"], ["65 and older", "87%"]], "researchers' claim",
   ["Effectiveness ranged only from 87% to 91% across the three age groups.",
    "The vaccine was 91% effective for people aged 18 to 39.",
    "The vaccine was least effective for people 65 and older.",
    "Effectiveness was lower for each older age group."],
   "&ldquo;Similar across all three groups&rdquo; is best shown by the narrow range in the choice “Effectiveness ranged only from 87% to 91%…”. The choices “The vaccine was least effective for people…” and “Effectiveness was lower for each older age…” are accurate but emphasize differences, which cuts against the claim.")
QT(2, "An energy analyst compared changes in the cost of solar panels and wind turbines, using a cost index that sets each technology's 2010 cost at 100. The analyst claims that the cost of solar panels fell faster than the cost of wind turbines.",
   ["Year", "Solar panels", "Wind turbines"], [["2010", "100", "100"], ["2015", "45", "80"], ["2020", "18", "62"]], "analyst's claim",
   ["From 2010 to 2020, the solar index fell from 100 to 18, while the wind index fell only to 62.",
    "The wind index fell from 100 to 80 between 2010 and 2015.",
    "Both indexes were lower in 2020 than in 2010.",
    "The solar index was 45 in 2015."],
   "The claim compares how fast the two costs fell. Only the choice “From 2010 to 2020, the solar index…” gives both changes over the same period.")
QT(3, "A school district compared students' reading scores with the time they spent reading for pleasure each day. A researcher claims that students who read for pleasure scored higher, but that reading for more than two hours a day brought no further gain.",
   ["Daily reading for pleasure", "Average reading score"], [["None", "480"], ["Less than 1 hour", "505"], ["1&ndash;2 hours", "540"], ["More than 2 hours", "538"]], "researcher's claim",
   ["Scores rose from 480 for students who didn't read for pleasure to 540 for those who read 1&ndash;2 hours, but students who read more than 2 hours averaged 538.",
    "Students who read 1&ndash;2 hours a day had the highest average score, 540.",
    "Students who didn't read for pleasure had the lowest average score, 480.",
    "Students who read less than 1 hour a day averaged 505."],
   "The claim has two parts: reading helps, and more than two hours adds nothing. Only the choice “Scores rose from 480 for students who…” shows the rise and then the leveling off.")

# ====================================================================== inferences
IN(1, "Nearly all bananas sold in supermarkets belong to a single variety, the Cavendish. Because Cavendish plants are grown from cuttings rather than seeds, they are genetically identical to one another. A disease able to kill one Cavendish plant could therefore",
   ["kill many Cavendish plants, putting much of the world's supply of bananas at risk.", "make the remaining Cavendish plants more resistant to disease.",
    "be stopped by planting Cavendish seeds instead of cuttings.", "affect only the plants grown on a single farm."],
   "Identical plants share the same weaknesses, so a disease that kills one could kill many, and nearly all supermarket bananas are Cavendish. The text says Cavendish plants aren't grown from seeds, and nothing supports the other conclusions.")
IN(1, "Hummingbirds have a poor sense of smell, but their eyes are especially sensitive to red. Many of the flowers that hummingbirds pollinate are bright red and have little or no scent. This pattern suggests that",
   ["the color of these flowers, rather than their scent, is what draws hummingbirds to them.", "hummingbirds avoid flowers that have a strong scent.",
    "red flowers produce more nectar than flowers of other colors.", "hummingbirds cannot see flowers that are not red."],
   "Hummingbirds see red well but can't smell much, and their flowers are red with little scent, so color is what attracts them. The text doesn't say they avoid scented flowers, compare nectar, or say they can't see other colors.")
IN(2, "In a study, people tasted the same wine twice: once after being told it cost $90 a bottle and once after being told it cost $10. They rated the wine as more pleasant when they believed it was expensive, and brain scans showed more activity in a region linked to pleasure during the $90 tasting. These results suggest that",
   ["what people expect about a product's price can change how much they actually enjoy it.", "expensive wines are made with better grapes than inexpensive wines.",
    "people can easily tell the difference between expensive and inexpensive wines.", "brain scans are not useful for studying how people experience taste."],
   "The wine was identical, so the only difference was the price people were told, and that changed both their ratings and their brain activity. The study used the same wine, so it says nothing about grape quality and shows people <i>couldn't</i> tell.")
IN(2, "The cones of some pine species stay tightly sealed, holding their seeds inside, until the heat of a fire melts the resin that seals them. Forests of these pines often regrow quickly after a fire. Preventing every fire in such a forest might therefore",
   ["make it harder for these pines to reproduce.", "help these pines produce more seeds.",
    "cause these pines to grow more quickly.", "have no effect on how these pines reproduce."],
   "&ldquo;make it harder for these pines to reproduce.&rdquo; is right: these pines release seeds only after fire, so without fire their seeds stay locked in the cones, and new trees are less likely to grow.")
IN(2, "Deep-sea anglerfish live where little or no sunlight reaches. Many species have a glowing lure, lit by light-producing bacteria, that dangles in front of the fish's mouth. Researchers filming anglerfish saw small fish and shrimp swim toward the lure just before being swallowed. The researchers concluded that the lure most likely",
   ["draws prey close to the anglerfish in the darkness.", "helps the anglerfish see where it is swimming.",
    "warns predators to stay away from the anglerfish.", "provides the bacteria with food."],
   "&ldquo;draws prey close to the anglerfish in the darkness.&rdquo; is right: the researchers saw prey approach the lure right before being eaten, which points to the lure attracting prey. Nothing they observed concerns navigation, warning predators, or feeding the bacteria.")
IN(3, "A historian studying the letters of an eighteenth-century merchant in Boston notices that, for years, the merchant's letters to his partner in London discussed little besides cargoes, prices, and shipping dates. Beginning in 1774, however, the letters discuss only political events, and the merchant's account books record no shipments to or from London after that year. Taken together, this evidence suggests that",
   ["the merchant's trade with London probably stopped around 1774.", "the merchant had never been interested in politics before 1774.",
    "the merchant's partner in London had died in 1774.", "the merchant's account books for the years after 1774 were lost."],
   "Business talk disappears from the letters and the account books record no London shipments after 1774, which most modestly suggests the trade stopped. The other choices go beyond the evidence: letters focused on business don't prove he had no interest in politics, and nothing mentions a death or lost records.")
IN(3, "Researchers fed two groups of honeybee colonies sugar syrup for two months. One group's syrup contained a small amount of a common pesticide; the other group's did not. At the end of the study, colonies in both groups had similar numbers of worker bees, but the pesticide-exposed colonies had raised far fewer new queens. Because a colony's survival over several years depends on producing new queens, the researchers concluded that the pesticide",
   ["could threaten colonies' long-term survival even though it did not reduce their numbers of workers.", "has no harmful effect on honeybee colonies.",
    "kills worker bees within two months of exposure.", "causes colonies to raise more queens than usual."],
   "Worker numbers were unaffected, but fewer queens were raised, and the text says long-term survival depends on queens. So the pesticide may harm colonies over time even without killing workers.")
IN(2, "The flavor of olive oil depends heavily on how ripe the olives are when they are picked: early-harvest oils tend to taste sharp and peppery, while late-harvest oils taste mild and buttery. A taster notices that two oils pressed from the same variety of olive, grown in the same grove, taste very different. The taster could reasonably conclude that",
   ["the olives for the two oils were probably picked at different stages of ripeness.", "the two oils were made from different varieties of olive.",
    "one of the oils was made from olives grown in a different grove.", "olive oil loses its flavor quickly after it is pressed."],
   "Variety and grove were the same, and the text says ripeness strongly affects flavor, so a difference in ripeness is the best explanation. The variety and grove choices contradict the passage, and nothing suggests that either oil lost its flavor after pressing.")
IN(3, "After the Norman Conquest of 1066, French-speaking Normans formed England's ruling class, while most English-speaking people worked the land and raised livestock. Modern English reflects this division: the names of many living animals (cow, pig, sheep) come from Old English, while the words for their meat as it is served at the table (beef, pork, mutton) come from French. This pattern suggests that",
   ["the words people used depended on whether they raised the animals or ate the meat at their tables.", "the Normans did not raise any animals of their own.",
    "English speakers never ate beef, pork, or mutton.", "Old English had no words for meat."],
   "The English-speaking farmers raised the animals and named them; the French-speaking upper class ate the meat and named it. The other choices are extreme claims the text doesn't support.")
IN(2, "For sea turtles, the temperature of the sand around their eggs determines the sex of the hatchlings: warmer nests produce more females, and cooler nests produce more males. Researchers studying a beach where sand temperatures have risen over several decades would most likely expect",
   ["an increasing share of the hatchlings on that beach to be female.", "fewer turtles to lay eggs on that beach.",
    "an increasing share of the hatchlings on that beach to be male.", "the eggs on that beach to hatch more slowly."],
   "Warmer sand produces more females, so rising sand temperatures should increase the share of females. The text doesn't discuss nesting rates or hatching speed.")
IN(3, "In a well-known experiment, children solved a set of puzzles and then were praised either for being smart or for working hard. When later offered a choice between an easy puzzle and a challenging one, most children praised for being smart chose the easy puzzle, while most praised for effort chose the challenge. The researchers suggested that praising children's intelligence",
   ["may lead them to avoid tasks that could make them look less smart.", "makes children more intelligent.",
    "has no effect on the choices children make.", "causes children to work harder on difficult puzzles."],
   "Children praised for being smart picked the easy puzzle, a way to avoid failing and looking less smart. That's the modest conclusion; the study didn't measure intelligence, and praise clearly did affect choices.")
IN(2, "Meteorites fall fairly evenly over Earth's surface, yet most of the meteorites that scientists have collected were found in Antarctica. Dark meteorites are easy to spot against white ice, and in some areas the slow flow of the ice sheet carries meteorites together and leaves them exposed at the surface. This suggests that the large number of meteorites found in Antarctica mainly reflects",
   ["how easy meteorites are to find there, not how many fall there.", "an unusually large number of meteorites falling on Antarctica.",
    "the strong pull of Earth's magnetic field near the South Pole.", "the fact that meteorites are attracted to ice."],
   "The text says meteorites fall evenly, then explains why they're easy to spot and gather in Antarctica, so the large count reflects “how easy meteorites are to find there, not how many fall there.” The choice “an unusually large number of meteorites falling…” contradicts the first sentence.")
IN(3, "An astronomer observing a distant star notices that its brightness dips by about 1 percent for roughly three hours, and that the dip repeats exactly every 9.6 days. The star is otherwise steady. The most likely explanation for this pattern is that",
   ["an object, probably a planet, passes in front of the star once every 9.6 days.", "the star is about to explode.",
    "the star's brightness is changing randomly.", "the astronomer's telescope is malfunctioning every few hours."],
   "A small dip that repeats on an exact schedule fits an orbiting object blocking a little of the star's light each time it passes in front. Random changes wouldn't repeat exactly, and a telescope problem wouldn't follow a 9.6-day cycle.")
IN(2, "African elephants often raid farms, eating and trampling crops. Researchers noticed that elephants avoid trees with beehives, apparently because they fear bee stings. When farmers in Kenya hung beehives along the fences around their fields, elephants entered those fields far less often than fields with ordinary fences. These findings suggest that",
   ["beehive fences could help reduce conflicts between farmers and elephants.", "elephants are no longer a threat to farms in Kenya.",
    "bees are more dangerous to elephants than to people.", "elephants prefer to eat crops grown near beehives."],
   "Elephants entered beehive-fenced fields far less often, so beehive fences could help protect crops. The other choices overstate the findings or contradict them.")
IN(2, "Bats that eat insects can consume hundreds of them in an hour. In one study, researchers covered some cornfields at night with netting that kept bats out but let insects in. The netted fields had more caterpillars that feed on corn and more damaged ears of corn than unnetted fields. These results suggest that bats",
   ["help protect corn crops from insect damage.", "damage corn crops by eating the ears of corn.",
    "are attracted to cornfields more than to other crops.", "eat only the caterpillars that feed on corn."],
   "&ldquo;help protect corn crops from insect damage.&rdquo; is right: keeping bats out led to more caterpillars and more crop damage, so bats eating insects helps protect the corn. The text doesn't support the other claims.")
IN(3, "Some concrete harbor walls built by the ancient Romans have stood in seawater for about 2,000 years, while modern concrete exposed to seawater often begins to crack within decades. Researchers found that seawater seeping into Roman concrete reacted with the volcanic ash it contains, forming new minerals that gradually filled cracks and bound the material together. This suggests that",
   ["seawater, which damages modern concrete, may have helped strengthen Roman concrete over time.", "Roman concrete was never exposed to seawater.",
    "modern concrete contains more volcanic ash than Roman concrete.", "Roman builders understood the chemistry of mineral formation."],
   "Seawater's reaction with the volcanic ash formed minerals that filled cracks, so the same seawater that harms modern concrete helped Roman concrete last. Nothing says the Romans understood the chemistry, and the text implies modern concrete lacks this ash.")
IN(1, "Cacti have thick, waxy skin and sharp spines instead of broad, flat leaves. These features help the plants lose very little water. Plants with features like these would most likely be found",
   ["in dry environments, such as deserts.", "on the floors of rainforests.",
    "in shallow lakes and ponds.", "in places with heavy rainfall all year."],
   "&ldquo;in dry environments, such as deserts.&rdquo; is right: features that save water are most useful where water is scarce, so these plants are most likely found in dry places.")

# ====================================================================== central ideas and details
MI(1, "Emperor penguins breed during the Antarctic winter, when temperatures can fall below &minus;40&deg;C. After the female lays a single egg, the male balances it on his feet beneath a warm fold of skin for about two months, eating nothing the entire time, while the female feeds at sea. To survive the cold, the males huddle together in large groups, slowly shifting so that each bird takes a turn on the windy outer edge.",
   MAIN,
   ["Male emperor penguins endure extreme conditions to keep their eggs warm through the Antarctic winter.",
    "Female emperor penguins spend the winter feeding at sea.", "Emperor penguins lay only one egg at a time.",
    "Temperatures in Antarctica can fall below &minus;40&deg;C."],
   "Most of the text describes what males do to keep the eggs warm in harsh conditions. The other choices are single details.")
MI(2, "The Silk Road was not a single road but a vast network of overland and sea routes that linked China with Central Asia, the Middle East, and the Mediterranean for more than 1,500 years. Silk, spices, and porcelain moved west along these routes, while horses, glassware, and silver moved east. Just as important were the things that could not be loaded onto a camel: religions such as Buddhism spread along the routes, as did technologies like papermaking and, centuries later, the bubonic plague.",
   MAIN,
   ["The Silk Road was a long-lasting network of routes that spread ideas, technologies, and diseases as well as goods.",
    "Silk was the most valuable product traded along the Silk Road.",
    "Camels were the main way goods were carried along the Silk Road.",
    "Buddhism spread from China to the Mediterranean along the Silk Road."],
   "The text describes the Silk Road as a network and stresses that it carried ideas, technologies, and disease as well as goods. The other choices are single details or claims the text doesn't make (it doesn't say silk was most valuable or where Buddhism spread to).")
MI(2, "Monarch caterpillars feed only on milkweed, a plant that contains toxic chemicals. The caterpillars aren't harmed by these chemicals; instead, they store them in their bodies, and the chemicals remain in the adult butterflies. A bird that eats a monarch often becomes sick and vomits, and many birds that have had this experience avoid monarchs afterward.",
   "According to the text, why do many birds avoid eating monarch butterflies?",
   ["Monarchs contain toxic chemicals from the milkweed they ate as caterpillars.", "Monarchs fly too quickly for most birds to catch.",
    "Monarchs live only in places where birds rarely feed.", "Monarchs feed only on plants that birds avoid."],
   "The text explains that monarchs store milkweed's toxins and that birds that get sick from eating them avoid them afterward.")
MI(3, "When a ceramic bowl breaks, most people either throw it away or glue it back together as invisibly as possible. The Japanese art of kintsugi takes the opposite approach. A craftsperson rejoins the broken pieces with lacquer mixed with powdered gold, so that each crack becomes a bright, shining seam. Rather than disguising the damage, kintsugi highlights it, and many practitioners describe the repaired object as more beautiful than the original. The practice reflects the view that breakage and repair are part of an object's history, not something to hide.",
   MAIN,
   ["Kintsugi treats the breaking and repair of an object as part of its history and makes the repair visible rather than hiding it.",
    "Kintsugi uses lacquer mixed with powdered gold to repair broken ceramics.",
    "Most people throw away broken ceramic bowls.",
    "Repaired ceramics are more valuable than unbroken ones."],
   "The text's central point is kintsugi's philosophy: breakage is part of an object's history, so the repair is highlighted. The gold lacquer is the method, a supporting detail, and the text never discusses value.")
MI(2, "<p>The following text is from Jack London's 1908 short story &ldquo;To Build a Fire.&rdquo;</p><p>Day had broken cold and grey, exceedingly cold and grey, when the man turned aside from the main Yukon trail and climbed the high earth-bank, where a dim and little-travelled trail led eastward through the fat spruce timberland.</p>",
   "Based on the text, what is true about the man?",
   ["He is leaving a main trail to follow one that few people use.", "He is lost and cannot find the main Yukon trail.",
    "He is traveling at night to avoid the cold.", "He is returning home after a long journey."],
   "The man &ldquo;turned aside from the main Yukon trail&rdquo; onto a &ldquo;dim and little-travelled trail.&rdquo; Nothing suggests he is lost or returning home, and &ldquo;Day had broken&rdquo; means it's morning, not night.")
MI(3, "Daylight saving time was first adopted widely during World War I, when several countries moved their clocks forward in summer to save fuel by making better use of evening daylight. More than a century later, studies have found that the energy savings are small at best; one study in Indiana found that the time change slightly increased electricity use, as households ran more air conditioning on long, hot evenings. Meanwhile, health researchers have linked the spring shift, when clocks jump ahead an hour, to short-term increases in heart attacks and car accidents.",
   MAIN,
   ["Daylight saving time, adopted to save energy, appears to deliver little of that benefit and may carry health costs.",
    "Daylight saving time was first adopted during World War I.",
    "Air conditioning uses more electricity than lighting.",
    "Car accidents increase whenever people lose sleep."],
   "The text moves from daylight saving time's original purpose (saving fuel) to evidence that it saves little energy and may harm health. The other choices are details or claims broader than the text.")
MI(2, "Engineers have borrowed ideas from origami, the Japanese art of paper folding, to solve a recurring problem: how to make a large object small enough to transport and then unfold it once it arrives. Folding patterns developed by origami artists have guided the design of solar panels for satellites, which must fit inside a rocket, and of tiny medical devices called stents, which are folded to pass through blood vessels and then expanded to hold them open.",
   MAIN,
   ["Origami folding patterns have helped engineers design objects that can be packed small and then unfolded.",
    "Origami is a traditional Japanese art form.",
    "Solar panels for satellites must fit inside rockets.",
    "Stents are used to hold blood vessels open."],
   "The text's main point is how origami patterns help engineers make large objects compact. The other choices are details from the text.")
MI(2, "In a 1995 study, researchers trained pigeons to peck a key when shown paintings by Claude Monet but not when shown paintings by Pablo Picasso. The pigeons were then shown paintings by the two artists that they had never seen before. They still pecked mostly for the Monets and rarely for the Picassos, sorting the new paintings far more accurately than chance would allow.",
   "According to the text, what did the pigeons do when shown unfamiliar paintings?",
   ["They mostly distinguished correctly between the paintings by Monet and those by Picasso.", "They pecked at every painting they were shown.",
    "They refused to peck at any of the new paintings.", "They preferred the paintings by Picasso."],
   "The pigeons pecked mostly for the new Monets and rarely for the new Picassos, sorting them far better than chance.")
MI(3, "In 1991, hikers in the Alps between Austria and Italy found the body of a man who had died about 5,300 years ago, preserved in ice. Scientists have studied the man, nicknamed &Ouml;tzi, ever since. X-rays taken in 2001 revealed a stone arrowhead lodged in his shoulder, showing that he was killed rather than dying of cold. Analysis of his stomach has shown that his last meal included wild goat meat, and the dozens of tattoos on his body are mostly lines and crosses over his joints, which some researchers think may have been a treatment for pain.",
   MAIN,
   ["Studies of a naturally preserved body have revealed many details about how a man lived and died thousands of years ago.",
    "&Ouml;tzi was killed by an arrow rather than dying of cold.",
    "Hikers often find ancient remains in the ice of the Alps.",
    "Tattoos were used as a medical treatment about 5,300 years ago."],
   "The text lists several discoveries (how he died, what he ate, what his tattoos may mean), so the main idea is what studies of &Ouml;tzi have revealed. The arrow is one detail, and the text says only that the tattoos <i>may</i> have been a treatment.")
MI(2, "Most animals in the deep ocean can produce their own light. A 2017 survey of animals filmed off the coast of California found that about three-quarters of the animals observed were bioluminescent. They use the light in many ways: some fish dangle glowing lures to attract prey, some shrimp release clouds of glowing fluid to confuse predators, and some species flash patterns to find mates in the dark.",
   MAIN,
   ["Most deep-sea animals produce light, which they use for a variety of purposes.",
    "Some shrimp release glowing fluid to confuse predators.",
    "Scientists filmed deep-sea animals off the coast of California in 2017.",
    "Deep-sea fish use light mainly to find mates."],
   "The text says most deep-sea animals make light and then lists several uses for it, which is the choice “Most deep-sea animals produce light, which they…”. The choice “Deep-sea fish use light mainly to find…” is wrong because mate-finding is just one of several uses.")
MI(3, "More than ninety years after her death, many of Marie Curie's notebooks, papers, and even her cookbook remain radioactive, contaminated by the radium she handled for years without protection. In France, they are kept in lead-lined boxes, and researchers who wish to consult them must sign a waiver and wear protective clothing. Radium-226, the form she worked with most, takes about 1,600 years for half of it to decay, so the materials will remain hazardous for centuries to come.",
   MAIN,
   ["Because of the radium Marie Curie handled, many of her personal materials remain radioactive and must be handled with special precautions.",
    "Marie Curie handled radium for years without protection.",
    "Radium-226 takes about 1,600 years for half of it to decay.",
    "Researchers in France study Marie Curie's notebooks."],
   "The text's focus is that Curie's materials are still radioactive and require precautions; the half-life explains why this will last. The other choices are supporting details.")
MI(2, "Many cities have replaced their old streetlights with LED lights, which use far less electricity and last much longer. The first LEDs that cities installed, however, gave off a harsh, bluish-white glare, and residents in several cities complained that it made streets feel cold and interfered with their sleep. In response, many cities now choose LED streetlights with a warmer, yellower color, which keep most of the energy savings while drawing fewer complaints.",
   MAIN,
   ["Cities switching to energy-saving LED streetlights have changed the lights' color in response to residents' complaints.",
    "LED lights use less electricity than older streetlights.",
    "Bright light at night can interfere with sleep.",
    "Some residents dislike all LED streetlights."],
   "The text moves from the switch to LEDs, to complaints about their harsh light, to cities choosing warmer LEDs. The other choices are details or overstatements.")
MI(3, "Astronauts who see Earth from orbit often describe a sudden shift in how they think about the planet. Seen whole, hanging in black space, Earth looks small and fragile, its borders invisible and its thin atmosphere a narrow blue line. Writer Frank White named this experience the &ldquo;overview effect&rdquo; in 1987, after interviewing dozens of astronauts. Several astronauts have said the experience changed their priorities, and some devoted much of their later lives to environmental causes.",
   MAIN,
   ["Seeing Earth from space has led many astronauts to view the planet differently, sometimes changing how they live afterward.",
    "Frank White interviewed dozens of astronauts in the 1980s.",
    "Earth's atmosphere looks like a thin blue line from space.",
    "All astronauts become environmental activists after returning to Earth."],
   "The text describes the shift in perspective astronauts experience and its lasting effects on some of them, as the choice “Seeing Earth from space has led many…” says. The choice “All astronauts become environmental activists after returning…” overstates (&ldquo;all&rdquo;); the others are details.")
MI(2, "When an octopus is threatened, it can squirt a cloud of dark ink into the water. The ink hides the octopus as it escapes, and some scientists think the dark blob may also distract a predator, which attacks the cloud instead of the fleeing animal. The ink also contains a chemical that can irritate a predator's eyes and dull its sense of smell, making the octopus harder to track.",
   "According to the text, what is one way octopus ink helps an octopus escape?",
   ["It can dull a predator's sense of smell, making the octopus harder to track.", "It makes the octopus swim faster.",
    "It poisons and kills predators.", "It changes the color of the octopus's skin."],
   "The text says the ink contains a chemical that can dull a predator's sense of smell, making the octopus harder to follow. It never says the ink kills predators or speeds up the octopus.")
IN(2, "A scholar examining one poet's handwritten drafts finds that the final line of nearly every one of her poems was rewritten many times, sometimes more than a dozen, while the other lines were rarely changed after the first draft. The scholar concludes that the poet",
   ["probably considered the endings of her poems especially important.", "never revised any of her poems.",
    "wrote the final lines of her poems first.", "was dissatisfied with most of her published poems."],
   "&ldquo;probably considered the endings of her poems especially important.&rdquo; is the modest conclusion: she reworked final lines far more than any others. The drafts show heavy revision, so &ldquo;never revised&rdquo; is false, and nothing shows the order she wrote lines in or how she felt about published work.")
