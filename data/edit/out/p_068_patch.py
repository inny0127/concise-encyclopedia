s=open('p_068_work.py').read()
R=[
("Played sitting down, it has a large solo repertoire with and without accompaniment, as well as numerous concertos.","It has a large solo repertoire and numerous concertos."),
(" The name comes from the ending of the Italian *violoncello*, \"little violone.\"",""),
# Celsius
(" His scale was the reverse of the modern one, with 0 for the boiling point of water and 100 for the freezing point; it was inverted in 1743 by Jean-Pierre Christin and in 1744 by [[Carl Linnaeus]], among others credited."," His scale was the reverse of the modern one, with 0 for water's boiling point; it was inverted in 1743 by Jean-Pierre Christin and in 1744 by [[Carl Linnaeus]], among others credited."),
("Throughout the 19th century and the first half of the 20th, the scale was based on 0 °C for the freezing point of water and 100 °C for its boiling point at 1 atm.","Through the first half of the 20th century it was based on 0 °C for water's freezing point and 100 °C for its boiling point at 1 atm."),
("The International Committee for Weights and Measures renamed the unit in 1948 to honor Celsius. ","The International Committee for Weights and Measures renamed the unit in 1948 to honor him. "),
# Celts
("; the Celtiberians and Gallaeci of [[Iberian Peninsula|Iberia]]; the Britons, Picts, and Gaels of Britain and Ireland; the Boii; and the Galatians.","; the Celtiberians of [[Iberian Peninsula|Iberia]]; the Britons, Picts, and Gaels of Britain and Ireland; and the Galatians."),
(" Most written evidence comes from Greco-Roman writers; the Celts followed a religion overseen by [[Druid|druids]]."," Their religion was overseen by [[Druid|druids]]."),
# Cement
("Cements are usually inorganic, often lime- or calcium silicate-based, and either hydraulic or, less commonly, non-hydraulic. ",""),
(", followed by India and Vietnam",""),
(" that yields mineral hydrates not very water-soluble, so they can harden underwater"," that lets them harden underwater"),
# Cemetery
(" Remains may be interred in a grave, a tomb, a mausoleum, a columbarium, or a niche.",""),
(" A graveyard is often treated as interchangeable with a cemetery but primarily means a burial ground within a churchyard."," A graveyard primarily means a burial ground within a churchyard."),
(", with at least 34 individuals dated to 15,100 to 14,000 years ago,",", with at least 34 individuals dated to 15,100–14,000 years ago,"),
# Cenozoic
(" Its name, from Greek words for \"new\" and \"life,\" was proposed in 1840 by the British geologist John Phillips."," Its name means \"new life.\""),
(" and which most experts attribute to the impact of a large asteroid or other celestial body, the Chicxulub impactor"," which most experts attribute to the Chicxulub impactor"),
(" and the continents moved into their present positions"," and the continents moved into their present positions"),
# Censorship
(" It applies to speech, books, music, films, the press, broadcasting, and the [[Internet|Internet]]."," It applies to books, music, films, the press, broadcasting, and the [[Internet|Internet]]."),
(" Rules differ between legal jurisdictions and private organizations.",""),
# Census
(" Most censuses are national population and housing counts, though others cover agriculture, businesses, and traffic."," Most are national population and housing counts."),
("; the earliest Egyptian census counted cattle for taxation",""),
(" and are used for research, marketing, and planning, and as a baseline for [[Sampling (statistics)|sampling]] surveys."," and provide a baseline for [[Sampling (statistics)|sampling]] surveys."),
# Centaur
(" Centaurs were usually said to be born of Ixion and Nephele; in another version they were children of Centaurus, a deformed man who mated with the Magnesian mares."," Centaurs were usually said to be born of Ixion and Nephele."),
# Centaurus
(", possibly a remnant of a [[Dwarf galaxy|dwarf galaxy]]",", possibly a remnant of a dwarf galaxy"),
# Cen A
(" In 1949 it was localized as one of the first extragalactic radio sources.",""),
# Central Africa
(" Bantu migrants reached the Great Lakes region by around 2500 BC.",""),
# Central Park
(" Attractions include the Ramble and Lake, Sheep Meadow, Bethesda Terrace, and the Central Park Zoo."," Attractions include the Ramble, Sheep Meadow, and Bethesda Terrace."),
(" A large park in Manhattan was first proposed in the 1840s.",""),
# CBD
(" In the New World, rapid growth after the emergence of modern transport meant that a single center often held many of the region's tallest buildings and served as both commercial and cultural center.",""),
(", though the concepts are not necessarily synonymous, and many cities have one located away from the traditional center",", though many cities have one located away from the traditional center"),
(" São Paulo has several.",""),
# heating
(", such as a furnace room or basement",""),
(" Forced hot air is cheaper than water or steam because it needs ducts rather than pipes."," Forced hot air is cheaper than water or steam."),
(" usually with automatic control of the furnace",""),
]
for a,b in R:
    assert a in s,a
    s=s.replace(a,b)
open('p_068_work.py','w').write(s)
