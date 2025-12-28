import random
from flask import Flask

app = Flask(__name__)


@app.route("/generate")
def generate():
    # call your existing logic here
    return "Your loadout generator output"



app.run(host="0.0.0.0", port=8080)

kateg = [
"AR", "SMG", "Sniper", "DMR", "Shotgun", "Pistol", "Special", "Carbine"
]
num = random.randint(0,7)
print("Vypadá to že to bude:")
print(kateg[num])

print(input("Co to asi bude?..."))

if kateg[num] == "AR":
    kategAR=["AKM", "M4A1", "FAL", "H416",
     "MDR", "AK102", "AK74N", "AKS74U", "AUG", "F2000", "AR57", "ACE31", "AEK", "AN94",
    "SCAR-L", "T951", "T03", "SG550", "G3", "AK12", "MCX", "PCC-9", "CZ 807"
    ]
    num2 = random.randint(0, 22)
    print(kategAR[num2])

elif kateg[num] == "SMG":
    kategSMG = [
        "MP5", "MPX", "P90", "UZI", "UMP45", "MAC10", "M3A1", "T79",
        "MP40", "QC61", "MPF45", "T85", "Vector 45", "Vector 9", "PP19"
    ]
    num3 = random.randint(0, 14)
    print(kategSMG[num3])

elif kateg[num] == "Sniper":
    kategSniper = [
        "Mosin-Nagant", "M24", "SJ16"
    ]
    num4 = random.randint(0, 2)
    print(kategSniper[num4])

elif kateg[num] == "DMR":
    kategDMR = [
        "SVDS", "VSS", "MK14", "M110", "ML"
    ]
    num5 = random.randint(0, 4)
    print(kategDMR[num5])

elif kateg[num] == "Shotgun":
    kategShotgun = [
        "M870", "MP133", "S12K", "USAS12", "SPR310"
    ]
    num6 = random.randint(0, 4)
    print(kategShotgun[num6])

elif kateg[num] == "Pistol":
    kategPistol = [
        "G17", "M9A3", "G18C", "Deagle", "Gold Deagle", "T54",
        "M1911", "MP9", "T05", "M45A1", "CZ52", "F57"
    ]
    num7 = random.randint(0, 11)
    print(kategPistol[num7])

elif kateg[num] == "Special":
    kategSpecial = [
        "RPK16", "Grenades"
    ]
    num8 = random.randint(0, 1)
    print(kategSpecial[num8])

else:
    kategCarbine = [
        "SA85M", "SKS", "M14", "M96", "Mini14", "BM59", "SVTU", "M16"
    ]
    num9 = random.randint(0, 7)
    print(kategCarbine[num9])

print(input("Ještě armor a začneme s helmou..."))
helma= {
    "T1":["Kelsey Fire Helmet","Lightweight Safety Helmet", "Motorcycle Helmet", "Tanker Protective Cap"],
    "T2":[ "Retro Military Helmet", "Retro Steel Helmet", "Aviator Helmet",
    "Security Helmet", "Security Riot Helmet", "PAS Standard Helmet"],
    "T3":[ "PAS2 Helmet", "F70 Tactical Helmet", "SH12 Military Helmet",
    "6B4 Helmet", "6B4 Helmet Squad Camo", "6B5 Helmet"],
    "T4":[ "F80 Tactical Helmet", "IND Tactical Helmet", "SH18 Military Helmet",
    "KSS Tactical Helmet", "SH40 Military Helmet", "KSS2 Tactical Helmet",
    "IND200 Helmet", "56K Helicopter Helmet"],
    "T5":["FA Assault Tactical Helmet", "03 Heavy Tactical Helmet", "RSP Heavy Tactical Helmet",
    "SH50 Military Helmet", "SH Matzka 2 Helmet", "SH60 Military Helmet", "AN95 Heavy Blast Helmet"],
    "T6":["6BNT Helmet", "HG84 Offensive Helmet", "DOD9 Blast Helmet",
    "IND50 Heavy Tactical Helmet", "AS200 Heavy Tactical Helmet",
    "SH65 Military Mask A", "SH65 Military Mask B", "RST Special Forces Helmet"]
}

kategorie= random.choice(list(helma.keys()))
print(f"Helmet Level: {kategorie}")
helmet = random.choice(helma[kategorie])
print(f"Helmet: {helmet}")

print(input("Teď body armor..."))

armor = {
    "T1": [
        "Retro Sapper Bulletproof Chest Armor",
        "Old Security Body Armor",
        "Retro Bulletproof Vest"
    ],
    "T2": [
        "Retro Infantry Bulletproof Vest",
        "Security Body Armor",
        "220 Body Armor"
    ],
    "T3": [
        "H-Tac SWAT Body Armor",
        "KN Regulation Body Armor",
        "H-LC Lightweight Body Armor",
        "Standard SWAT Armor",
        "KN Assault Body Armor",
        "PCA350 Body Armor"
    ],
    "T4": [
        "SEK Fortress Body Armor",
        "6B23 Body Armor",
        "Spartan B Body Armor",
        "6B13 Body Armor",
        "IND401 Body Armor"
    ],
    "T5": [
        "H-LC Tactical Body Armor",
        "BT6 Heavy Body Armor",
        "IMTV Samurai Standard Body Armor",
        "IMTV Samurai Offensive Body Armor",
        "IMTV Samurai Full Protection Body Armor",
        "926 Composite Body Armor",
        "Defender M4 Heavy Body Armor",
        "Defender L4 Heavy Armor (Officer Camo)"
    ],
    "T6": [
        "Marshal Heavy Body Armor",
        "BT101 Tactical Body Armor",
        "KN Composite Body Armor",
        "6B45 Heavy Body Armor"
    ]
}
level = random.choice(list(armor.keys()))
print(f"Armor Level: {level}")

selected_armor = random.choice(armor[level])
print(f"Armor: {selected_armor}")

helmy_bez_sluchatek= "Kelsey Fire Helmet", "Motorcycle Helmet","Security Riot Helmet", "Tanker Protective Cap","Aviator Helmet","SH12 Military Helmet","SH18 Military Helmet","SH40 Military Helmet","56K Helicopter Helmet","RSP Heavy Tactical Helmet","SH50 Military Helmet","SH Matzka 2 Helmet","SH60 Military Helmet","AN95 Heavy Blast Helmet","6BNT Helmet","HG84 Offensive Helmet","DOD9 Blast Helmet","SH65 Military Helmet","RST Special Forces Helmet"
print(input("A na konec jěště sluchátka..."))
if helmet in helmy_bez_sluchatek:
    print("Ha ha sis myslel že něco uslišíš, co ty debile XD")
else:
    Headset = [
        "Com1 Tactical Headset", "M32 Tactical Headset", "Z038 Tactical Headset", "Commander A Tactical Headset", "GS2 Tactical Headset"
    ]
    num10 = random.randint(0, 4)
    print("A budou to:")
    print(Headset[num10])







