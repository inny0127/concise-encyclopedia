import json,re
E={e["key"]:e for e in json.load(open("p_184.json"))}
def R(k,pairs):
    t=E[k]["entry"]
    for a,b in pairs:
        assert a in t,(k,a)
        t=t.replace(a,b)
    E[k]["entry"]=t
R("History_of_human_sexuality_7ea54d",[("its taboos and","its [[Taboo|taboos]] and"),(", diaries and letters","")])
R("History_of_painting_51adff",[(" on walls and portable media,"," on walls,"),(" and conceptual","")])
R("History_of_political_thought_123ce3",[(" rather than virtue",""),("In the 19th century John Stuart Mill advanced utilitarian approaches, and [[Karl Marx]] critiqued capitalism.","In the 19th century [[Karl Marx]] critiqued capitalism.")])
R("History_of_psychology_7c479c",[("Applied psychology appeared in the 1890s, including the first psychological clinic and the first program of mental testing.","Applied psychology appeared in the 1890s, including the first psychological clinic.")])
R("History_of_spaceflight_6211d5",[(", and interplanetary probes have visited all the planets of the Solar System","")])
R("History_of_the_British_Isles_73b896",[(", shown by stone tools and footprints near Happisburgh in Norfolk, England, and"," and"),(" and sedentary living","")])
R("History_of_the_Caribbean_bcb8a9",[("In the 20th century the region was important in World War II, in the decolonization wave, and in the tension between Communist Cuba and the United States.","In the 20th century the region saw decolonization and tension between Communist Cuba and the United States.")])
R("History_of_the_Democratic_Republic_of_the_Congo_242f73",[("The earliest known human settlements date to the Middle Stone Age, approximately 90,000 years ago. ",""),
("; Kongo controlled much of western and central Africa until the early 19th century",""),
("In the [[Atlantic slave trade]], the region around the mouth of the Congo River suffered the most intensive enslavement, with about 4 million people enslaved along a coastal strip about 400 km (250 mi) long.","The region around the mouth of the Congo River suffered the most intensive enslavement of the [[Atlantic slave trade]], with about 4 million people enslaved along a coastal strip about 400 km (250 mi) long."),
("Prime Minister [[Patrice Lumumba]]","[[Patrice Lumumba]]")])
R("History_of_the_Mediterranean_region_2c7b1d",[("among Western Asia, Northern Africa, and Southern Europe","among three continents"),
("Paleolithic sites around the basin include Orce in Spain and Kozarnika in Bulgaria, and stone tools","Stone tools"),
(" The first gold artifacts appear from the 5th millennium BC, including those of the Varna Necropolis in Bulgaria.","")])
R("History_of_the_Middle_East_656c69",[(" Britain gained control over the Persian Gulf, and France extended into Lebanon and Syria.","")])
R("History_of_the_People_s_Republic_of_China_b9986f",[(" Relations with the Soviet Union deteriorated, and China developed its own nuclear weapons, detonating its first atomic bomb in 1964."," China detonated its first atomic bomb in 1964."),
(" Protests in 1989 included those in [[Tiananmen Square]].",""),(", and China joined the World Trade Organization in 2001","")])
R("History_of_the_Philippines_203da0",[("Negrito groups were the first inhabitants, followed by Austroasiatics, Papuans, and Austronesians; seafaring","Seafaring"),(" and introduced Christianity and a code of law","")])
R("History_of_theatre_69684b",[(" In the 19th century realism emerged as a dominant force, with playwrights such as Ibsen (*[[A Doll's House]]*, 1879).",""),(", most developed in Athens,","")])
E["History_of_the_United_Kingdom_e93fdb"]["entry"]="Political and imperial history of the state formed by the union of England and Scotland as Great Britain in 1707. Victory in the [[Seven Years' War]] in 1763 led to the growth of the First [[British Empire|British Empire]]; after losing its 13 American colonies, Britain rebuilt a second empire in Asia and Africa. Coalitions finally defeated [[Napoleon]] in 1815 after the French Revolution and its Napoleonic aftermath. The Acts of Union 1800 added Ireland, creating the [[United Kingdom of Great Britain and Ireland]]. In the [[Victorian era]] Britain dominated the world economy, and reforms broadened the ballot and opened the economy to free trade. In 1922, 26 counties of Ireland seceded to become the Irish Free State, and Northern Ireland returned to the United Kingdom. After the Second World War Britain was no longer a superpower, as seen in the [[Suez Crisis]] of 1956, and it granted independence to almost all its possessions. From 1945 to 1950 the [[Labour Party (UK)|Labour Party]] built a welfare state and created the National Health Service. A 2016 referendum led to [[Brexit]] in 2020, after membership of the European Economic Community from 1973."
E["History_of_the_United_States_aaf57f"]["entry"]="Political and social history of the United States. Indigenous civilizations inhabited the continent for tens of thousands of years before European colonization began in the late 15th century; the history of the present-day country begins with [[Jamestown]] in 1607. The [[Thirteen Colonies]] won independence in a revolutionary war begun in 1775, and the [[United States Declaration of Independence]] followed in 1776. The Constitution was signed in 1787, and [[George Washington]] became the first president. The [[Louisiana Purchase]] of 1803 doubled the country's size, and westward expansion brought conflict with Indigenous peoples. Disputes over slavery led southern states to secede, and the Civil War began in 1861; the Union's victory in 1865 preserved the nation and abolished slavery. The country emerged as the world's leading industrial power in the Gilded Age. The [[Great Depression]] followed the 1929 Wall Street crash, and the [[New Deal]] responded. The U.S. entered World War II after the attack on Pearl Harbor in 1941. During the [[Cold War]] it competed with the Soviet Union in an arms race and the Space Race, and the Soviet dissolution in 1991 left it the world's sole superpower."
out=list(E.values())
for e in out:
    t=e["entry"]
    n=len(re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]",r"\1",t).split())
    print(n,len(re.findall(r"\[\[",t)),e["key"])
json.dump(out,open("p_184.json","w"),ensure_ascii=False,indent=1)
