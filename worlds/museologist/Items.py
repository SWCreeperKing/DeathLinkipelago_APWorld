import math
from BaseClasses import ItemClassification
from .Locations import *
from .Options import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

enable_historical_museum = [
	"Unlock: Historical Museum Mythical Statue",
	"Unlock: Historical Museum Medieval Axe",
	"Unlock: Historical Museum Viking Shield",
	"Unlock: Historical Museum Victorian Vase",
	"Unlock: Historical Museum Aztec&Mayan Statue",
	"Unlock: Historical Museum Egyptian Statue",
	"Unlock: Historical Museum Medieval Mace",
	"Unlock: Historical Museum Mesopotamian Vase",
	"Unlock: Historical Museum Medieval Two Handed Sword",
	"Unlock: Historical Museum Medieval Instrument",
	"Unlock: Historical Museum Victorian Statue",
	"Unlock: Historical Museum Mammoth Skeleton",
	"Unlock: Historical Museum Norse Totem",
	"Unlock: Historical Museum Africa Mask",
	"Unlock: Historical Museum Chinese Vase",
	"Unlock: Historical Museum Egyptian Pillar",
	"Unlock: Historical Museum Rune Totem",
	"Unlock: Historical Museum Japan Dagger",
	"Unlock: Historical Museum Medieval Hammer",
	"Unlock: Historical Museum Hungarian Shield",
	"Unlock: Historical Museum Egyptian Vase",
	"Unlock: Historical Museum Victorian Sword",
	"Unlock: Historical Museum T-rex Skeleton",
	"Unlock: Historical Museum Knight Shield",
	"Unlock: Historical Museum Japan Two Handed Sword",
	"Unlock: Historical Museum Aquatic Skeleton",
	"Unlock: Historical Museum Baroque Sword",
	"Unlock: Historical Museum Medieval Polearm",
	"Unlock: Historical Museum Egyptian Mask",
	"Unlock: Historical Museum Medieval Tool",
	"Unlock: Historical Museum Japan Staff",
	"Unlock: Historical Museum Spartan Shield",
	"Unlock: Historical Museum Viking Sword",
	"Unlock: Historical Museum Japan Polearm",
	"Unlock: Historical Museum Japan Shuriken",
	"Unlock: Historical Museum Medieval Arrow",
	"Unlock: Historical Museum Victorian Hat",
	"Unlock: Historical Museum Medieval Sword",
	"Unlock: Historical Museum Japan Club",
	"Unlock: Historical Museum Medieval Hat",
	"Unlock: Historical Museum Special Two Handed Sword",
	"Unlock: Historical Museum Japan Tool",
	"Unlock: Historical Museum Mesopotamian Coin",
	"Unlock: Historical Museum Japan Hat",
	"Unlock: Historical Museum Medieval Dagger",
	"Unlock: Historical Museum Medieval Bow",
	"Unlock: Historical Museum Japan Makibishi",
	"Unlock: Historical Museum Japan Sword",
	"Unlock: Historical Museum Japan Mask",
	"Unlock: Historical Museum Spartan Helmet",
	"Unlock: Historical Museum Baroque Hat"
]

enable_chinese_museum = [
	"Unlock: Chinese Museum Mythical Statue",
	"Unlock: Chinese Museum Buddhist Statue",
	"Unlock: Chinese Museum Curio Statue",
	"Unlock: Chinese Museum Bronze Ritual Vessel",
	"Unlock: Chinese Museum Porcelain Tableware",
	"Unlock: Chinese Museum Tomb Statue",
	"Unlock: Chinese Museum Porcelain Vase",
	"Unlock: Chinese Museum Scholar Seal",
	"Unlock: Chinese Museum Curio Figurine",
	"Unlock: Chinese Museum Scholar Box",
	"Unlock: Chinese Museum Bronze Instrument",
	"Unlock: Chinese Museum Tomb Sarcophagus",
	"Unlock: Chinese Museum Bronze Censer"
]

item_table = {
	**{item: ItemClassification.progression for item in enable_historical_museum},
	**{item: ItemClassification.progression for item in enable_chinese_museum},
	"Cobweb of Dust Bunnies": ItemClassification.filler
}

raw_items = [item for item, classification in item_table.items()]

def gen_create_items(world):
	pool = world.multiworld.itempool
	options = world.options
	if options.enable_historical_museum:
		for item in enable_historical_museum:
			world.location_count -= 1
			pool.append(world.create_item(item))
	if options.enable_chinese_museum:
		for item in enable_chinese_museum:
			world.location_count -= 1
			pool.append(world.create_item(item))
	for _ in range(world.location_count):
		pool.append(world.create_item("Cobweb of Dust Bunnies"))