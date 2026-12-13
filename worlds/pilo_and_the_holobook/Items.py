import math
from BaseClasses import ItemClassification
from .Locations import *
from .Options import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

region_unlocks = [
	"Island Unlock: Vast Desert",
	"Island Unlock: Broken Planet",
	"Island Unlock: Mysterious Ecosystem",
	"Island Unlock: Marsh of Darkness"
]

progression_items = [
	"Sticker Sonar",
	"Essence Pump",
	"Tar Absorbtion",
	"Memory Scanner"
]

item_table = {
	**{item: ItemClassification.progression for item in region_unlocks},
	**{item: ItemClassification.progression for item in progression_items},
	"Sticker": ItemClassification.filler
}

raw_items = [item for item, classification in item_table.items()]

def gen_create_items(world):
	pool = world.multiworld.itempool
	options = world.options
	for item in region_unlocks:
		world.location_count -= 1
		pool.append(world.create_item(item))
	for item in progression_items:
		world.location_count -= 1
		pool.append(world.create_item(item))
	if world.enable_local_fill:
		fill = min(math.ceil(world.location_count * (options.local_fill.value/100)), len(world.local_fill_loc))
		world.location_count -= fill
		world.local_location_count += fill
	for _ in range(world.location_count):
		pool.append(world.create_item("Sticker"))