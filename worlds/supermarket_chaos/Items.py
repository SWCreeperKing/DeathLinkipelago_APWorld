import math
from BaseClasses import ItemClassification
from .Locations import *
from .Options import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

map_4k_items = [
	"Unlock Bathroom / Toiletries Items (Map 4k)",
	"Unlock Bento / Onigiri / Sushi Items (Map 4k)",
	"Unlock Books Items (Map 4k)",
	"Unlock Cleaning / Laundry Items (Map 4k)",
	"Unlock Dairy / Chilled Foods Items (Map 4k)",
	"Unlock Drinks / Alcohol Items (Map 4k)",
	"Unlock Electronics Items (Map 4k)",
	"Unlock Fresh Bread Items (Map 4k)",
	"Unlock Frozen Foods Items (Map 4k)",
	"Unlock Fruits / Vegetables Items (Map 4k)",
	"Unlock Grains / Condiments / Pasta / Canned Goods Items (Map 4k)",
	"Unlock Home / Decor Items (Map 4k)",
	"Unlock Meat / Seafood Items (Map 4k)",
	"Unlock Ramen Items (Map 4k)",
	"Unlock Snacks / Breakfast / Sliced Bread Items (Map 4k)",
	"Unlock Tea / Coffee / Sugar Items (Map 4k)",
	"Unlock Wine Items (Map 4k)"
]

map_2k_items = [
	"Unlock Bento / Onigiri / Sandwiches Items (Map 2k)",
	"Unlock Canned Drinks / Alcohol Items (Map 2k)",
	"Unlock Cleaning / Laundry Items (Map 2k)",
	"Unlock Drinks Items (Map 2k)",
	"Unlock Electronics / Tools Items (Map 2k)",
	"Unlock Frozen Foods / Ice Cream Items (Map 2k)",
	"Unlock Hair Care Items (Map 2k)",
	"Unlock Magazines Items (Map 2k)",
	"Unlock Ramen Items (Map 2k)",
	"Unlock Snacks / Cereal Items (Map 2k)",
	"Unlock Drinks Items (Map 2k)"
]

map_9k_items = [
	"Unlock Drinks Items (Map 9k)",
	"Unlock Fruits / Vegetables Items (Map 9k)",
	"Unlock Ramen Items (Map 9k)",
	"Unlock Snacks / Cereal Items (Map 9k)",
	"Unlock Albums / LP's Items (Map 9k)",
	"Unlock Shoes Items (Map 9k)",
	"Unlock Large Appliances Items (Map 9k)",
	"Unlock Sports Equipment Items (Map 9k)",
	"Unlock Musical Instruments / Large Speakers Items (Map 9k)",
	"Unlock Smart Small Appliances Bluetooth Devices / Accessories Items (Map 9k)",
	"Unlock Medicine / Cosmetics Items (Map 9k)",
	"Unlock Sausages Items (Map 9k)",
	"Unlock Drinks Items (Map 9k)",
	"Unlock Canned Beer Items (Map 9k)",
	"Unlock Meat Items (Map 9k)",
	"Unlock Bread Items (Map 9k)",
	"Unlock Cheese Items (Map 9k)",
	"Unlock Fish Items (Map 9k)"
]

item_table = {
	**{item: ItemClassification.progression for item in map_4k_items},
	**{item: ItemClassification.progression for item in map_2k_items},
	**{item: ItemClassification.progression for item in map_9k_items},
	"CVS Receipts": ItemClassification.filler
}

raw_items = [item for item, classification in item_table.items()]

def gen_create_items(world):
	pool = world.multiworld.itempool
	options = world.options
	if options.map_4k:
		for item in map_4k_items:
			if item == world.starting_item:
				continue
			world.location_count -= 1
			pool.append(world.create_item(item))
	if options.map_2k:
		for item in map_2k_items:
			if item == world.starting_item:
				continue
			world.location_count -= 1
			pool.append(world.create_item(item))
	if options.map_9k:
		for item in map_9k_items:
			if item == world.starting_item:
				continue
			world.location_count -= 1
			pool.append(world.create_item(item))
	if world.enable_local_fill:
		fill = min(math.ceil(world.location_count * (options.local_fill.value/100)), len(world.local_fill_loc))
		world.location_count -= fill
		world.local_location_count += fill
	for _ in range(world.location_count):
		pool.append(world.create_item("CVS Receipts"))