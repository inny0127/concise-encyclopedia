import re
s = open('p_180_work.py', encoding='utf-8').read()
def blk(s, k1, k2, fn, h, sk):
    a = s.index('add("' + k1); b = s.index('add("' + k2)
    txt = open(fn, encoding='utf-8').read().strip()
    return s[:a] + 'add("%s", "%s", "%s",\n"""%s""")\n\n' % (s[a+5:s.index('"', a+5)], h, sk, txt) + s[b:]
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:50]
    s = s.replace(a, b)
rep(" Mating and birth occur in water.", "")
rep("nearly hairless bodies, and short legs;", "and nearly hairless bodies;")
rep("In 1931 he raised no objection when the Kwantung Army staged the Mukden incident as a pretext for the invasion of Manchuria, and on December 1, 1941, he formally sanctioned the decision to go to war against the United States. After the [[Atomic bombings of Hiroshima and Nagasaki|atomic bombings]] and the Soviet invasion of Manchuria and Korea, he called",
    "He raised no objection to the 1931 Mukden incident, staged as a pretext for invading Manchuria, and formally sanctioned the decision to go to war against the United States on December 1, 1941. After the [[Atomic bombings of Hiroshima and Nagasaki|atomic bombings]], he called")
rep(" [[Henryk Sienkiewicz]], winner of the 1905 Nobel Prize in literature, wrote popular novels on Polish history.", "")
rep("Branch of linguistics that is the scientific study", "Scientific study")
s = blk(s, 'Historical_method_694d73', 'Histories_Herodotus', 'hm.txt', 'Historical method', 'historical method')
rep(" Herodotus claims to have traveled extensively, interviewing people and collecting stories, almost all about territories of the Persian Empire. He states his purpose", " Herodotus states his purpose")
rep("[[Athens|the Athenians]] and the Greek city-states that united against the invaders", "[[Athens|the Athenians]] and their Greek allies")
s = blk(s, 'Historiography_4850a2', 'History_of_Afghanistan', 'hg.txt', 'Historiography', 'historiography')
rep("[[Alexander the Great]], the Mongols, the Mughals, the British, and the Soviet Union, and became", "[[Alexander the Great]], the Mongols, and the British, and became")
rep("After its decline the region split into kingdoms based at Herat, Kandahar, and Kabul, and Dost Mohammad Khan reunited much of it from 1823 to 1863. Afghanistan became a buffer in the [[Great Game]] between the British Raj and the Russian Empire, and after the Third Anglo-Afghan War of 1919 it emerged as an independent kingdom in 1926 under Amanullah Khan.",
    "After its decline Dost Mohammad Khan reunited much of the region from 1823 to 1863. Afghanistan was a buffer in the [[Great Game]] between the British Raj and the Russian Empire and became an independent kingdom in 1926 under Amanullah Khan.")
rep(", and in the late 15th century the Inca Empire conquered peoples of the Quebrada de Humahuaca", "")
rep(" The ancestors of the Torres Strait Islanders arrived from what is now Papua New Guinea around 2,500 years ago.", "")
rep("; transportation of convicts was phased out from 1840 to 1868", "")
rep(", after conquests led by Bakhtiyar Khalji and the activities of missionaries such as Shah Jalal", "")
rep(" Hindu and Buddhist kingdoms fought for control of Bengal.", "")
open('p_180_work.py', 'w', encoding='utf-8').write(s)
