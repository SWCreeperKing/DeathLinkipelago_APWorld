import math
from BaseClasses import ItemClassification
from .Locations import *
from .Options import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

potions = [
	"Unlock Blue Potions",
	"Unlock Lime Potions",
	"Unlock Red Potions",
	"Unlock Green Potions",
	"Unlock Black Potions",
	"Unlock Gray Potions",
	"Unlock Pink Potions",
	"Unlock Beige Potions",
	"Unlock Brown Potions",
	"Unlock Yellow Potions",
	"Unlock Cyan Potions",
	"Unlock Orange Potions",
	"Unlock Purple Potions"
]

puzzles = [
	"Unlock Spice Puzzles",
	"Unlock Crow Puzzles",
	"Unlock Number Puzzles",
	"Unlock Liquid Puzzles",
	"Unlock Adventure Puzzles",
	"Unlock Color Puzzles",
	"Unlock Greek Puzzles",
	"Unlock Element Puzzles",
	"Unlock Ingredient Puzzles",
	"Unlock Crystal Puzzles",
	"Unlock Chemical Puzzles",
	"Unlock Weight Puzzles",
	"Unlock Music Puzzles",
	"Unlock Candle Puzzles",
	"Unlock Shape Puzzles",
	"Unlock Clock Puzzles",
	"Unlock Compass Puzzles",
	"Unlock Moon Puzzles",
	"Unlock Numeral Puzzles",
	"Unlock Content Puzzles",
	"Unlock Animal Puzzles",
	"Unlock Cork Puzzles",
	"Unlock Size Puzzles",
	"Unlock Card Puzzles",
	"Unlock Chess Puzzles",
	"Unlock Weather Puzzles",
	"Unlock Notes Puzzles",
	"Unlock Flower Puzzles"
]

item_table = {
	**{item: ItemClassification.progression for item in potions},
	**{item: ItemClassification.progression for item in puzzles},
	"Cat Food": ItemClassification.filler
}

raw_items = [item for item, classification in item_table.items()]

def gen_create_items(world):
	pool = world.multiworld.itempool
	options = world.options
	for item in potions:
		if item == world.starting_color or item == world.starting_color2:
			continue
		world.location_count -= 1
		pool.append(world.create_item(item))
	for item in puzzles:
		if item == world.starting_puzzle or item == world.starting_puzzle2:
			continue
		world.location_count -= 1
		pool.append(world.create_item(item))
	for _ in range(world.location_count):
		pool.append(world.create_item("Cat Food"))