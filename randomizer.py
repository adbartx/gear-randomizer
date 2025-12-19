import random
from gear_data import WEAPONS, HELMETS, ARMOR, HEADSETS, HELMETS_NO_HEADSET


def generate_weapon():
    """Generate a random weapon with its category."""
    category = random.choice(list(WEAPONS.keys()))
    weapon = random.choice(WEAPONS[category])
    return {"category": category, "weapon": weapon}


def generate_helmet():
    """Generate a random helmet with its tier."""
    tier = random.choice(list(HELMETS.keys()))
    helmet = random.choice(HELMETS[tier])
    return {"tier": tier, "helmet": helmet}


def generate_armor():
    """Generate a random body armor with its tier."""
    tier = random.choice(list(ARMOR.keys()))
    armor = random.choice(ARMOR[tier])
    return {"tier": tier, "armor": armor}


def generate_headset(helmet_name):
    """Generate a random headset, or None if helmet blocks it."""
    if helmet_name in HELMETS_NO_HEADSET:
        return None
    return random.choice(HEADSETS)


def generate_full_loadout():
    """Generate a complete random loadout."""
    weapon = generate_weapon()
    helmet = generate_helmet()
    armor = generate_armor()
    headset = generate_headset(helmet["helmet"])

    return {
        "weapon": weapon,
        "helmet": helmet,
        "armor": armor,
        "headset": headset
    }
