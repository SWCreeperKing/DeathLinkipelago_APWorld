import math
from BaseClasses import ItemClassification
from .Locations import *
from .Options import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

region_unlocks = [
	"Region Unlock: Dry Reef",
	"Region Unlock: Indigo Quarry",
	"Region Unlock: Moss Blanket",
	"Region Unlock: Glass Desert",
	"Region Unlock: Ancient Ruins",
	"Region Unlock: Ancient Ruins Transition",
	"Region Unlock: The Wilds",
	"Region Unlock: Ogden's Retreat",
	"Region Unlock: Nimble Valley",
	"Region Unlock: Mochi's Manor",
	"Region Unlock: The Slimeulations",
	"Region Unlock: Viktor's Workshop",
	"Region Unlock: The Grotto",
	"Region Unlock: The Overgrowth",
	"Region Unlock: The Lab",
	"Region Unlock: The Docks"
]

gadget_Progression_item_count = {
	"Novice Drill": 1,
	"Advanced Drill": 1,
	"Master Drill": 1,
	"Titan Drill": 1,
	"Novice Pump": 1,
	"Advanced Pump": 1,
	"Master Pump": 1,
	"Abyssal Pump": 1,
	"Novice Apiary": 1,
	"Advanced Apiary": 1,
	"Master Apiary": 1,
	"Royal Apiary": 1
}

gadget_Useful_item_count = {
	"Drone": 0,
	"Advanced Drone": 0,
	"Med Station": 1,
	"Hydro Turret": 1,
	"Super Hyrdo Turret": 1,
	"Taming Bell": 1,
	"Spring Pad": 1,
	"Potted Tactus": 1,
	"Novice Gordo Snare": 1,
	"Advanced Gordo Snare": 1,
	"Master Gordo Snare": 1,
	"Chicken Cloner": 1,
	"Portable Water Tap": 1,
	"Portable Scareslime": 1,
	"Dash Pad": 1,
	"Fruit Slime Bait": 1,
	"Veggie Slime Bait": 1,
	"Meat Slime Bait": 1,
	"Pink Teleporter": 1,
	"Blue Teleporter": 1,
	"Grey Teleporter": 1,
	"Violet Teleporter": 1,
	"Green Teleporter": 1,
	"Red Teleporter": 1,
	"Amber Teleporter": 1,
	"Berry Teleporter": 1,
	"Cocoa Teleporter": 1,
	"Butterscotch Teleporter": 1,
	"Gold Teleporter": 1,
	"Pink Warp Depot": 1,
	"Blue Warp Depot": 1,
	"Grey Warp Depot": 1,
	"Violet Warp Depot": 1,
	"Green Warp Depot": 1,
	"Red Warp Depot": 1,
	"Amber Warp Depot": 1,
	"Berry Warp Depot": 1,
	"Cocoa Warp Depot": 1,
	"Butterscotch Warp Depot": 1,
	"Gold Warp Depot": 1,
	"Refinery Link": 1,
	"Market Link": 0,
	"Pink Slime Lamp": 1,
	"Blue Slime Lamp": 1,
	"Grey Slime Lamp": 1,
	"Violet Slime Lamp": 1,
	"Green Slime Lamp": 1,
	"Red Slime Lamp": 1,
	"Amber Slime Lamp": 1,
	"Berry Slime Lamp": 1,
	"Cocoa Slime Lamp": 1,
	"Butterscotch Slime Lamp": 1,
	"Gold Slime Lamp": 1,
	"Sponge Tree": 1,
	"Sponge Shrub": 1,
	"Pink Coral Columns": 1,
	"Coral Grass Patch": 1,
	"Mossy Tree": 1,
	"Mossy Tree Stump": 1,
	"Glow Cones": 1,
	"Wildflower Patch": 1,
	"Jumbo Shroom": 1,
	"Minty Grass Patch": 1,
	"Blue Coral Columns": 1,
	"Hexium Formation": 1,
	"Crystal Cluster": 1,
	"Fireflower Patch": 1,
	"Sunburst Tree": 1,
	"Verdant Grass Patch": 1,
	"Star Flower Patch": 1,
	"Ruined Pillar": 1,
	"Glow Sticks": 1,
	"Crystal Sconce": 1,
	"Firey Glass Sculpture": 1,
	"Thundering Glass Sculpture": 1,
	"Towering Glass Sculpture": 1,
	"Palm Tree": 1,
	"Palm Sprout": 1,
	"Coil Grass": 1,
	"Ruined Desert Column": 1,
	"Ruined Desert Blocks": 1,
	"Cave Rocks": 1,
	"Glow Rocks": 1,
	"Carved Rocks": 1,
	"Peach Cloud Tree": 1,
	"Wild Coral Columns": 1,
	"Wild Grass Patch": 1,
	"Cotton Flower Patch": 1,
	"Nimble Grass Patch": 1,
	"Nimble Needle Tree": 1,
	"Small Magneticore Array": 1,
	"Tall Magneticore Array": 1,
	"Sturdy Magneticore Array": 1,
	"Ornate Magneticore Array": 1,
	"Battery Tower": 1,
	"Digi Panel": 1,
	"Digi Shrub": 1,
	"Digi Tree": 1,
	"Field Kit": 1,
	"Supply Drop": 1,
	"Slimeball Hoop": 1,
	"#1 Slime Stage": 1,
	"Echo Net": 1,
	"Handlebar Fashion Pod": 1,
	"Shady Fashion Pod": 1,
	"Clip-On Fashion Pod": 1,
	"Googly Fashion Pod": 1,
	"Smart Fashion Pod": 1,
	"Serious Fashion Pod": 1,
	"Dandy Fashion Pod": 1,
	"Cute Fashion Pod": 1,
	"Royal Fashion Pod": 1,
	"Fashion Pod Remover": 1,
	"Scuba Fashion Pod": 1,
	"Party Fashion Pod": 1,
	"Galactic Fashion Pod": 1
}

non_progressive_useful_items = {
	"Air Burst": 1,
	"Liquid Slot": 1,
	"Golden Sure Shot": 1,
	"Drone": 4,
	"Advanced Drone": 4,
	"Market Link": 3
}

progressive_useful_item_count = {
	"Progressive Max Health": 4,
	"Progressive Max Ammo": 4,
	"Progressive Run Efficiency": 2,
	"Progressive Market Stonks": 5
}

progressive_progression_item_count = {
	"Progressive Max Energy": 3,
	"Progressive Jetpack": 2,
	"Progressive Treasure Cracker": 3
}

filler_items = [
	"75x Newbucks",
	"81x Newbucks",
	"99x Newbucks",
	"100x Newbucks"
]

blueprint_items = [
	"Baby's First Extraction Setup",
	"Advanced Extracting and Me: Starter Kit",
	"Guide to Starting a Extraction Factory",
	"Extraction Kingpins of 2026",
	"How to Build Automated Slaves - Now with Less Wages!",
	"Maintaining Selfcare Anywhere, Anytime",
	"Guide to Keeping A Peaceful Workplace Environment",
	"Stop Losing Things With this One Trick",
	"Top 10 Ways 2 Catfish Slimes",
	"Farming is Easy - Start Today!",
	"#1 Pink Fan: WE LOVE PINK",
	"Cool Blues Inc. Employee Magazine",
	"Noir Grey Cat Cafe Menu",
	"Violet Dusk till Dawn Everynightly",
	"Totally Radical Green Outifts - The Old is In!",
	"100% Stable Definitely Defused Red TnT Furniture",
	"How to Transform Confections into Decor - Give Your Room an Amber Glow!",
	"The Shocking Connections Between Berries and Crystals",
	"Mundane Adventure of the Cocoa Pants Person",
	"Schrodinger's Butterscotch and Other Cooking Marvels",
	"How To Be Rich: A Guide to Finding Gold",
	"How To Create Multidimensional Wormholes For Idiots",
	"Tree Huggers and You",
	"Gardening 101",
	"Gaslighting Coral into Thinking It's Underwater - Keeping The Aquatic Alive",
	"Mycology of The Far, Far Range: It's All Deadly",
	"How 2 Steal Rocks Without Getting Caught",
	"Guide to Being Old Without Aging",
	"We Lit Up These Rocks And So Can You!",
	"Glassworks: Or Does It? Government Conspiracies Volume 168",
	"You Wouldn't Pirate A Tree",
	"How To Clean Your Workplace: Don't.",
	"Treating Slimes With Less Respect for Empathetic People",
	"IT'S TOO BRIGHT - SUMMONING THE SUN",
	"Fashionable Summer For Slimes - Now in Winter!",
	"How To Stop People From Having Fun",
	"DLC And Me"
]

credits_unlocks = [
	"Region Unlock: Dry Reef",
	"Region Unlock: Indigo Quarry",
	"Region Unlock: Moss Blanket",
	"Region Unlock: Glass Desert",
	"Region Unlock: Ancient Ruins",
	"Region Unlock: Ancient Ruins Transition"
]

item_table = {
	**{item: ItemClassification.progression for item in region_unlocks},
	**{item: ItemClassification.progression for item in gadget_Progression_item_count},
	**{item: ItemClassification.useful for item in gadget_Useful_item_count},
	**{item: ItemClassification.useful for item in non_progressive_useful_items},
	**{item: ItemClassification.useful for item in progressive_useful_item_count},
	**{item: ItemClassification.progression for item in progressive_progression_item_count},
	**{item: ItemClassification.filler for item in filler_items},
	**{item: ItemClassification.progression for item in blueprint_items},
	"Trap Slime": ItemClassification.trap,
	"Casey's Letter": ItemClassification.progression_skip_balancing
}

raw_items = [item for item, classification in item_table.items()]

def gen_create_items(world):
	pool = world.multiworld.itempool
	options = world.options
	for zone in region_unlocks:
	    if "Reef" in zone and options.start_with_dry_reef: continue
	    if "Wilds" in zone and not options.include_ogden: continue
	    if "Retreat" in zone and not options.include_ogden: continue
	    if "Nimble" in zone and not options.include_mochi: continue
	    if "Manor" in zone and not options.include_mochi: continue
	    if "Slimeulations" in zone and not options.include_viktor: continue
	    if "Workshop" in zone and not options.include_viktor: continue
	    world.location_count -= 1
	    pool.append(world.create_item(zone))
	
	if options.gadgetsanity:
		for item, amt in gadget_Progression_item_count.items():
			world.location_count -= amt
			for _ in range(amt):
				pool.append(world.create_item(item))
		for item, amt in gadget_Useful_item_count.items():
			world.location_count -= amt
			for _ in range(amt):
				pool.append(world.create_item(item))
	for item, amt in non_progressive_useful_items.items():
		world.location_count -= amt
		for _ in range(amt):
			pool.append(world.create_item(item))
	
	for item, amt in progressive_useful_item_count.items():
		world.location_count -= amt
		for _ in range(amt):
			pool.append(world.create_item(item))
	
	for item, amt in progressive_progression_item_count.items():
		world.location_count -= amt
		for _ in range(amt):
			pool.append(world.create_item(item))
	
	if options.gadgetsanity:
		for item in blueprint_items:
			world.location_count -= 1
			pool.append(world.create_item(item))
	if options.goal_type == 3:
		for _ in range(options.mail_count):
			world.location_count -= 1
			pool.append(world.create_item("Casey's Letter"))
	
	for _ in range(int(world.location_count * (options.trap_percent / 100))):
		world.location_count -= 1
		pool.append(world.create_item("Trap Slime"))
	for _ in range(world.location_count):
		pool.append(world.create_item(world.random.choice(filler_items)))