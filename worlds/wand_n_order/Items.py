import math
from BaseClasses import ItemClassification
from .Locations import *
from .Options import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

containers = [
	"Purple Tarots",
	"Wand Tarots",
	"Blue Tarots",
	"Pentacle Tarots",
	"Cup Tarots",
	"Sword Tarots",
	"Necromancy Wands",
	"Destruction Wands",
	"Alteration Wands",
	"Illusion Wands",
	"Restoration Wands",
	"Conjuration Wands",
	"Abyssal Ingredients",
	"Anthropomorphic Ingredients",
	"Aquatic Ingredients",
	"Avian & Reptilian Ingredients",
	"Beast Ingredients",
	"Botany Ingredients",
	"Celestial Ingredients",
	"Chronomantic Ingredients",
	"Cryogenic Ingredients",
	"Divine Ingredients",
	"Ehtereal Ingredients",
	"Enchanted Ingredients",
	"Geode Ingredients",
	"Illusion Ingregients",
	"Draconic Ingredients",
	"Insectoid Ingredients",
	"Metallic Ore Ingredients",
	"Pyromantic Ingredients",
	"Tempest Ingredients",
	"Venom Ingredients"
]

item_table = {
	**{item: ItemClassification.progression for item in containers},
	"Dust Bnuy": ItemClassification.filler
}

raw_items = [item for item, classification in item_table.items()]

def gen_create_items(world):
	pool = world.multiworld.itempool
	options = world.options
	for item in containers:
		if item == world.starting_item:
			continue
		world.location_count -= 1
		pool.append(world.create_item(item))
	if world.enable_local_fill:
		fill = min(math.ceil(world.location_count * (options.local_fill.value/100)), len(world.local_fill_loc))
		world.location_count -= fill
		world.local_location_count += fill
	for _ in range(world.location_count):
		pool.append(world.create_item("Dust Bnuy"))