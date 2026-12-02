
from rule_builder.rules import CanReachRegion, Has, True_
from .Locations import advancement_table


def set_rules(world) -> None:
    """Assign DustAET access rules using Archipelago's Rule Builder."""
    entrance_rules = {
        "To Aurora Village from The Glade P2": Has("Dust Storm"),
        "To The Glade P2 from The Glade P1": Has("Slash"),
        "To The Sorrowing Meadow from Cirromon Caverns P2": Has("RedKey"),
        "To Cirromon Caverns P2 from Cirromon Caverns P1": Has("Crouch Slide"),
        "To Everdawn Basin from Blackmoor Mountains": Has("Iron Grip") & Has("Double Jump") & Has("Fire Projectile") & Has("Lightning Projectile") & Has("Boost Jump") & Has("YellowKey"),
        "To Blackmoor Mountains from The Sorrowing Meadow": Has("CoraQuest01") & Has("CoraQuest02") & Has("CoraQuest03") & Has("CoraQuest04"),
    }

    # Group locations that share the same requirement to keep the rule table concise.
    location_rule_groups = (
        (Has("Double Jump") & Has("RedKey"), (
            "Ability 15",
            "Cave Key 15",
            "Cave Key 18",
            "Cave Wall 9",
        )),
        (Has("Double Jump") & Has("Iron Grip") & Has("RedKey"), (
            "Yellow Resonance Gem",
        )),
        (Has("Crouch Slide") | Has("WhiteKey"), (
            "White Resonance Gem",
            "Ivydale Wall 1",
            "Ivydale Wall 2",
        )),
        (Has("WhiteKey"), (
            "Ivydale Wall 3",
            "Ivydale Laundry",
        )),
        (Has("Iron Grip"), (
            "Forest Chest 4 Item 1",
            "Forest Chest 4 Item 2",
            "Cove Key 1",
            "Cove Key 2",
            "Cove Wall 1",
            "Cove Teleport Stone",
            "Meadow Key 7",
            "Meadow Key 8",
            "Meadow Key 9",
            "Meadow Key 10",
            "Meadow Key 11",
            "Meadow Key 12",
            "Meadow Key 13",
            "Meadow Key 14",
            "Meadow Chest 1 Item 1",
            "Meadow Chest 1 Item 2",
            "Meadow Chest 1 Item 3",
            "Village Birthday Cake 1",
            "Village Birthday Cake 2",
            "Glade Wall 11",
            "Glade Wall 12",
            "Challenge 3 Spectral Vest",
            "Challenge 4 Warrior Pendant",
            "Challenge 5 Ring",
            "Meadow Wall 10",
            "Meadow Wall 11",
            "Meadow Wall 12",
            "Meadow Wall 13",
            "Meadow Wall 14",
            "Meadow Wall 15",
            "Meadow Wall 16",
            "Meadow Wall 17",
            "Meadow Wall 18",
            "Meadow Wall 19",
            "Meadow Wall 20",
            "Meadow Wall 21",
            "Meadow Wall 22",
            "Meadow Wall 23",
            "Meadow Wall 24",
            "Meadow Wall 25",
            "Meadow Wall 26",
            "Mountain Key 6",
            "Mountain Key 7",
            "Mountain Chest 4 Item 1",
            "Mountain Chest 12 Item 1",
        )),
        (Has("Double Jump"), (
            "Forest Chest 3 Item 1",
            "Forest Chest 3 Item 2",
            "Forest Chest 3 Item 3",
            "Forest Chest 3 Item 4",
            "Forest Chest 3 Item 5",
            "Forest Chest 3 Item 6",
            "Smith Key 7",
            "Smith Key 6",
            "Smith Key 8",
            "Challenge 2 Key 1",
        )),
        (Has("Double Jump") & Has("Iron Grip"), (
            "Forest Chest 2 Item 1",
            "Forest Chest 2 Item 2",
        )),
        (Has("CoolerSnow"), (
            "Rainbow Resonance Gem",
        )),
        (Has("GreenKey"), (
            "Meadow Key 5",
            "Meadow Key 6",
            "Meadow Chest 7 Item 1",
            "Meadow Chest 5 Item 1",
            "Meadow Wall 4",
            "Meadow Wall 5",
            "Meadow Wall 6",
            "Meadow Wall 7",
            "Meadow Wall 8",
            "Meadow Wall 9",
        )),
        (Has("BlueKey"), (
            "Forest Wall 1",
            "Forest Haley Device",
        )),
        (Has("Double Jump") & Has("BlueKey"), (
            "Smith Wall 1",
            "Smith Key 1",
        )),
        (Has("Boost Jump") & Has("RedKey"), (
            "Cave Key 14",
            "Cave Chest 6 Item 1",
        )),
        (Has("Iron Grip") & Has("RedKey"), (
            "Cave Wall 7",
            "Meadow Chest 11 Item 1",
            "Meadow Chest 11 Item 2",
            "Meadow Chest 11 Item 3",
            "Meadow Chest 11 Item 4",
            "Meadow Chest 11 Item 5",
            "Meadow Chest 11 Item 6",
            "Meadow Chest 10 Item 1",
            "Meadow Chest 10 Item 2",
            "Meadow Chest 10 Item 3",
            "Meadow Chest 10 Item 4",
            "Meadow Chest 10 Item 5",
            "Meadow Chest 10 Item 6",
            "Meadow Chest 9 Item 1",
            "Meadow Chest 9 Item 2",
            "Meadow Chest 8 Item 1",
            "Meadow Chest 8 Item 2",
            "Meadow Chest 8 Item 3",
            "Meadow Chest 8 Item 4",
        )),
        (Has("Iron Grip") & Has("RedKey") & Has("GreenKey"), (
            "Meadow Chest 4 Item 1",
        )),
        (Has("ReedBox"), (
            "Village Revival Stone 1",
            "Village Revival Stone 2",
        )),
        (Has("GreenKey") & Has("CoraQuest01"), (
            "Mansion A Item",
        )),
        (Has("Iron Grip") & Has("CoraQuest02"), (
            "Mansion B Item",
            "Mansion B Chest 1 Item 1",
            "Mansion B Key 1",
            "Mansion B Key 2",
            "Mansion B Wall 1",
            "Mansion B Wall 2",
            "Mansion B Wall 3",
            "Mansion B Wall 4",
            "Mansion B Wall 5",
            "Mansion B Wall 6",
            "Mansion B Wall 7",
            "Mansion B Wall 8",
        )),
        (Has("Iron Grip") & Has("CoraQuest03"), (
            "Mansion C Item",
            "Mansion C Chest 1 Item 1",
            "Mansion C Key 1",
            "Mansion C Key 2",
            "Mansion C Key 3",
            "Mansion C Key 4",
            "Mansion C Wall 1",
            "Mansion C Wall 2",
            "Mansion C Wall 3",
            "Mansion C Wall 4",
            "Mansion C Wall 5",
            "Mansion C Wall 6",
            "Mansion C Wall 7",
            "Mansion C Wall 8",
            "Mansion C Wall 9",
        )),
        (Has("Iron Grip") & Has("CoraQuest04"), (
            "Mansion D Item",
            "Mansion D Key 1",
            "Mansion D Wall 1",
            "Mansion D Wall 2",
            "Mansion D Wall 3",
            "Mansion D Wall 4",
            "Mansion D Wall 5",
            "Mansion D Wall 6",
            "Mansion D Wall 7",
            "Mansion D Wall 8",
            "Mansion D Wall 9",
            "Mansion D Chest 1 Item 1",
            "Mansion D Chest 2 Item 1",
        )),
        (Has("RedMoss"), (
            "Cave Doenjang 1",
            "Cave Doenjang 2",
            "Cave Doenjang 3",
        )),
        (Has("FidgetDoll"), (
            "Cave Reed's Box",
        )),
        (Has("RedKey"), (
            "Cave Sheep 5",
        )),
        (Has("GeehanWatch"), (
            "Village Key Gift 1",
            "Village Key Gift 2",
            "Village Key Gift 3",
        )),
        (Has("TreasureKey", count=116), (
            "Sanctuary Standing Item",
        )),
        (Has("RedKey") & Has("Iron Grip"), (
            "Cave Red Orb",
        )),
        (Has("Double Jump") | Has("Aerial Dust Storm"), (
            "Farm Wall 1",
            "Farm Wall 2",
            "Farm Wall 3",
            "Farm Wall 4",
            "Farm Wall 5",
            "Farm Wall 6",
            "Farm Watch",
        )),
        (Has("Iron Grip") & Has("Boost Jump"), (
            "Meadow Key 15",
            "Meadow Key 16",
            "Meadow Key 17",
            "Meadow Key 18",
            "Meadow Key 19",
            "Meadow Key 20",
            "Meadow Key 21",
        )),
        (Has("Aerial Dust Storm"), (
            "Lava Chest 12 Item 1",
        )),
        (Has("Cooler"), (
            "Snow-filled Cooler",
        )),
        (Has("Iron Grip") & Has("CoraQuest01") & Has("GreenKey"), (
            "Mansion A Key 1",
        )),
        (Has("CoraQuest01") & Has("GreenKey"), (
            "Mansion A Wall 1",
            "Mansion A Wall 2",
            "Mansion A Wall 3",
            "Mansion A Wall 4",
            "Mansion A Wall 5",
            "Mansion A Wall 6",
            "Mansion A Wall 7",
        )),
        (Has("RedKey") & Has("GreenKey") & Has("YellowKey") & Has("BlueKey"), (
            "Smith Key 3",
        )),
        (Has("RedKey") & Has("GreenKey") & Has("BlueKey"), (
            "Smith Key 4",
        )),
        (Has("Iron Grip") & Has("CoraQuest01"), (
            "Ability 16",
        )),
        (Has("Fire Projectile") & Has("Boost Jump") & Has("Lightning Projectile") & Has("Double Jump") & Has("Iron Grip") & Has("RedKey"), (
            "Ability 17",
        )),
    )
    location_rules = {}
    for rule, location_names in location_rule_groups:
        for location_name in location_names:
            location_rules[location_name] = rule

    # Every chest also requires access to the Glade P2 and 116 Treasure Keys.
    chest_rule = CanReachRegion("The Glade P2") & Has("TreasureKey", count=116)
    for location_name in advancement_table:
        if "Chest" in location_name:
            location_rules[location_name] = location_rules.get(location_name, True_()) & chest_rule

    for entrance_name, rule in entrance_rules.items():
        world.set_rule(world.multiworld.get_entrance(entrance_name, world.player), rule)

    for location_name, rule in location_rules.items():
        world.set_rule(world.multiworld.get_location(location_name, world.player), rule)
