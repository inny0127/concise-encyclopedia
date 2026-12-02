import json,re
E={e["key"]:e for e in json.load(open("p_184.json"))}
def R(k,pairs):
    t=E[k]["entry"]
    for a,b in pairs:
        assert a in t,(k,a)
        t=t.replace(a,b)
    E[k]["entry"]=t
R("History_of_the_Democratic_Republic_of_the_Congo_242f73",[(", with about 4 million people enslaved along a coastal strip about 400 km (250 mi) long","")])
R("History_of_the_United_Kingdom_e93fdb",[(" after the French Revolution and its Napoleonic aftermath",""),(", after membership of the European Economic Community from 1973",""),(", and reforms broadened the ballot and opened the economy to free trade",", and reforms broadened the ballot")])
R("History_of_the_United_States_aaf57f",[(" The country emerged as the world's leading industrial power in the Gilded Age.",""),("preserved the nation and abolished","abolished"),("Indigenous civilizations inhabited","Indigenous peoples inhabited"),("European colonization began in the late 15th century","European colonization from the late 15th century"),(" and the Space Race",""),("of 1803 ","")])
R("History_of_spaceflight_6211d5",[("large-scale ",""),("early [[Space Race]]","[[Space Race]]")])
out=list(E.values())
for e in out:
    t=e["entry"]
    n=len(re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]",r"\1",t).split())
    print(n,len(re.findall(r"\[\[",t)),e["key"])
json.dump(out,open("p_184.json","w"),ensure_ascii=False,indent=1)
