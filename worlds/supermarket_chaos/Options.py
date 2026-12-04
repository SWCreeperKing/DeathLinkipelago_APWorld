from dataclasses import dataclass
from Options import *
from .Locations import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

class Map4k(DefaultOnToggle):
	"""
	Enable the 4k item map
	"""
	display_name = "Map 4k"


class Map2k(Toggle):
	"""
	Enable the 2k item map
	"""
	display_name = "Map 2k"


class Map9k(Toggle):
	"""
	Enable the 9k item map
	"""
	display_name = "Map 9k"


class LocalFill(Range):
	"""
	% of filler to be made local
	"""
	display_name = "Local Fill"
	range_start = 10
	range_end = 97
	default = 45


@dataclass
class SupermarketChaosOptions(PerGameCommonOptions):
	map_4k: Map4k
	map_2k: Map2k
	map_9k: Map9k
	local_fill: LocalFill

	def get_options_map(self, option):
		match option:
			case "map_4k":
				return self.map_4k
			case "map_2k":
				return self.map_2k
			case "map_9k":
				return self.map_9k
			case "local_fill":
				return self.local_fill
		

def check_options(world):
	options = world.options
	random = world.random
	settings = world.settings
	if (not options.map_2k) and (not options.map_4k) and (not options.map_9k):
		raise_yaml_error(world.player, "You must have at least 1 map enabled")
	item_list = []
	if options.map_2k:
		item_list = [*item_list, "Unlock Bento / Onigiri / Sandwiches Items (Map 2k)","Unlock Canned Drinks / Alcohol Items (Map 2k)","Unlock Cleaning / Laundry Items (Map 2k)","Unlock Drinks Items (Map 2k)","Unlock Electronics / Tools Items (Map 2k)","Unlock Frozen Foods / Ice Cream Items (Map 2k)","Unlock Hair Care Items (Map 2k)","Unlock Magazines Items (Map 2k)","Unlock Ramen Items (Map 2k)","Unlock Snacks / Cereal Items (Map 2k)","Unlock Drinks Items (Map 2k)"]
	if options.map_4k:
		item_list = [*item_list, "Unlock Bathroom / Toiletries Items (Map 4k)","Unlock Bento / Onigiri / Sushi Items (Map 4k)","Unlock Books Items (Map 4k)","Unlock Cleaning / Laundry Items (Map 4k)","Unlock Dairy / Chilled Foods Items (Map 4k)","Unlock Drinks / Alcohol Items (Map 4k)","Unlock Electronics Items (Map 4k)","Unlock Fresh Bread Items (Map 4k)","Unlock Frozen Foods Items (Map 4k)","Unlock Fruits / Vegetables Items (Map 4k)","Unlock Grains / Condiments / Pasta / Canned Goods Items (Map 4k)","Unlock Home / Decor Items (Map 4k)","Unlock Meat / Seafood Items (Map 4k)","Unlock Ramen Items (Map 4k)","Unlock Snacks / Breakfast / Sliced Bread Items (Map 4k)","Unlock Tea / Coffee / Sugar Items (Map 4k)","Unlock Wine Items (Map 4k)"]
	if options.map_9k:
		item_list = [*item_list, "Unlock Drinks Items (Map 9k)","Unlock Fruits / Vegetables Items (Map 9k)","Unlock Ramen Items (Map 9k)","Unlock Snacks / Cereal Items (Map 9k)","Unlock Albums / LP's Items (Map 9k)","Unlock Shoes Items (Map 9k)","Unlock Large Appliances Items (Map 9k)","Unlock Sports Equipment Items (Map 9k)","Unlock Musical Instruments / Large Speakers Items (Map 9k)","Unlock Smart Small Appliances Bluetooth Devices / Accessories Items (Map 9k)","Unlock Medicine / Cosmetics Items (Map 9k)","Unlock Sausages Items (Map 9k)","Unlock Drinks Items (Map 9k)","Unlock Canned Beer Items (Map 9k)","Unlock Meat Items (Map 9k)","Unlock Bread Items (Map 9k)","Unlock Cheese Items (Map 9k)","Unlock Fish Items (Map 9k)"]
	world.starting_item = random.choice(item_list)

def raise_yaml_error(player_name, error):
	raise OptionError(f'\n\n=== Supermarket Chaos YAML ERROR ===\nSupermarket Chaos: {player_name} {error}, PLEASE FIX YOUR YAML\n\n')