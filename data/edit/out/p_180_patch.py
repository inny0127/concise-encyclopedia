import re
s = open('p_180_work.py', encoding='utf-8').read()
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
# historical method
a = s.index('add("Historical_method_694d73"'); b = s.index('add("Histories_Herodotus')
s = s[:a] + '''add("Historical_method_694d73", "Historical method", "historical method",
"""Collection of techniques and guidelines that historians use to research and write histories of the past. Historians draw on secondary sources, primary sources, and material evidence, such as that from [[Archaeology|archaeology]], evaluating their relative authority and combining their testimony into an accurate picture. Central is source criticism, the evaluation of a source's validity, reliability, and relevance. External criticism asks when, where, by whom, and in what form a source was produced; internal criticism assesses the credibility of its contents. Agreement between independent sources enhances the reliability of each, but majority does not rule: a version prevails only if it passes critical textual analysis. Whether a sound method is possible is a question for [[Epistemology|epistemology]], and the study of ways of writing history is called [[Historiography|historiography]]. Historians agree on general principles, but "specific canons of historical proof are neither widely observed nor generally agreed upon." The modern form emerged in the 19th century under [[Leopold von Ranke]], who sought to recount events "as they actually happened."""" + '"""' + ''')

''' + s[b:]
rep(" Herodotus claims to have traveled extensively, interviewing people and collecting stories, almost all about territories of the Persian Empire. He states his purpose", " Herodotus states his purpose")
rep("[[Athens|the Athenians]] and the Greek city-states that united against the invaders", "[[Athens|the Athenians]] and their Greek allies")
a = s.index('add("Historiography_4850a2"'); b = s.index('add("History_of_Afghanistan')
s = s[:a] + '''add("Historiography_4850a2", "Historiography", "historiography",
"""Study of the methods historians use to develop history as an academic discipline; by extension, any body of historical work on a particular subject, such as the historiography of China. In Europe it was established in the 5th century BC with the *Histories* of [[Herodotus]], and in Asia Sima Tan and [[Sima Qian]] established Chinese historiography with the *Shiji* in the Han Empire. Medieval historiography included chronicles in Europe, histories from the Ethiopian Empire and Muslim historians, and Korean and Japanese histories based on the Chinese model. In the 18th century, [[Voltaire]], [[David Hume]], and [[Edward Gibbon]] set foundations for the modern discipline. In the 19th century historical studies became professionalized at universities, and [[Leopold von Ranke]] advocated recounting events "as they actually happened." In the 20th century historians incorporated social science dimensions. How far historians are influenced by their own groups and loyalties, such as to their nation state, remains debated.""")

''' + s[b:]
rep("[[Alexander the Great]], the Mongols, the Mughals, the British, and the Soviet Union, and became", "[[Alexander the Great]], the Mongols, and the British, and became")
rep("After its decline the region split into kingdoms based at Herat, Kandahar, and Kabul, and Dost Mohammad Khan reunited much of it from 1823 to 1863. Afghanistan became a buffer in the [[Great Game]] between the British Raj and the Russian Empire, and after the Third Anglo-Afghan War of 1919 it emerged as an independent kingdom in 1926 under Amanullah Khan.",
    "After its decline Dost Mohammad Khan reunited much of the region from 1823 to 1863. Afghanistan was a buffer in the [[Great Game]] between the British Raj and the Russian Empire and became an independent kingdom in 1926 under Amanullah Khan.")
rep(", and in the late 15th century the Inca Empire conquered peoples of the Quebrada de Humahuaca", "")
rep(" The ancestors of the Torres Strait Islanders arrived from what is now Papua New Guinea around 2,500 years ago.", "")
rep("; transportation of convicts was phased out from 1840 to 1868", "")
rep(", after conquests led by Bakhtiyar Khalji and the activities of missionaries such as Shah Jalal", "")
rep(" Hindu and Buddhist kingdoms fought for control of Bengal.", "")
open('p_180_work.py', 'w', encoding='utf-8').write(s)
