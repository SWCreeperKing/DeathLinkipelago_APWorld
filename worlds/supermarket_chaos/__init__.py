from worlds.AutoWorld import *
from .Locations import *
from .Rules import *
from .Options import *
from .Items import *
from .Regions import *
from .Settings import *
from typing import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

class SupermarketChaos(World):
	"""
	Supermarket Chaos
	"""
	class SupermarketChaosWeb(WebWorld):
		tutorials = []


	game = "Supermarket Chaos"
	options_dataclass = SupermarketChaosOptions
	options: SupermarketChaosOptions
	settings: ClassVar[SupermarketChaosSettings]
	topology_present = True
	ut_can_gen_without_yaml = True
	gen_puml = False
	location_name_to_id = {value: location_dict.index(value) + 1 for value in location_dict}
	item_name_to_id = {value: raw_items.index(value) + 1 for value in raw_items}
	enable_local_fill = True

	def __init__(self, multiworld: "MultiWorld", player: int):
		super().__init__(multiworld, player)
		self.location_count = 0
		self.local_location_count = 0
		self.starting_item = ""
		self.local_fill_loc = []

	def generate_early(self):
		options = self.options
		if hasattr(self.multiworld, "re_gen_passthrough"):
			if "Supermarket Chaos" not in self.multiworld.re_gen_passthrough: return
			passthrough = self.multiworld.re_gen_passthrough["Supermarket Chaos"]
			if "map_4k" in passthrough:
				options.map_4k = Map4k(passthrough["map_4k"])
			
			if "map_2k" in passthrough:
				options.map_2k = Map2k(passthrough["map_2k"])
			
			if "map_9k" in passthrough:
				options.map_9k = Map9k(passthrough["map_9k"])
			
			if "starting_item" in passthrough:
				self.starting_item = passthrough["starting_item"]
			
		else: check_options(self)
		self.multiworld.push_precollected(self.create_item(self.starting_item))

	def create_regions(self):
		gen_create_regions(self)

	def create_item(self, name: str):
		return Item(name, item_table[name], self.item_name_to_id[name], self.player)

	def create_items(self):
		gen_create_items(self)

	def set_rules(self):
		player = self.player
		options = self.options
		goal_list = []
		if options.map_2k:
			goal_list = [*goal_list, "Unlock Bento / Onigiri / Sandwiches Items (Map 2k)","Unlock Canned Drinks / Alcohol Items (Map 2k)","Unlock Cleaning / Laundry Items (Map 2k)","Unlock Drinks Items (Map 2k)","Unlock Electronics / Tools Items (Map 2k)","Unlock Frozen Foods / Ice Cream Items (Map 2k)","Unlock Hair Care Items (Map 2k)","Unlock Magazines Items (Map 2k)","Unlock Ramen Items (Map 2k)","Unlock Snacks / Cereal Items (Map 2k)","Unlock Drinks Items (Map 2k)"]
		if options.map_4k:
			goal_list = [*goal_list, "Unlock Bathroom / Toiletries Items (Map 4k)","Unlock Bento / Onigiri / Sushi Items (Map 4k)","Unlock Books Items (Map 4k)","Unlock Cleaning / Laundry Items (Map 4k)","Unlock Dairy / Chilled Foods Items (Map 4k)","Unlock Drinks / Alcohol Items (Map 4k)","Unlock Electronics Items (Map 4k)","Unlock Fresh Bread Items (Map 4k)","Unlock Frozen Foods Items (Map 4k)","Unlock Fruits / Vegetables Items (Map 4k)","Unlock Grains / Condiments / Pasta / Canned Goods Items (Map 4k)","Unlock Home / Decor Items (Map 4k)","Unlock Meat / Seafood Items (Map 4k)","Unlock Ramen Items (Map 4k)","Unlock Snacks / Breakfast / Sliced Bread Items (Map 4k)","Unlock Tea / Coffee / Sugar Items (Map 4k)","Unlock Wine Items (Map 4k)"]
		if options.map_9k:
			goal_list = [*goal_list, "Unlock Drinks Items (Map 9k)","Unlock Fruits / Vegetables Items (Map 9k)","Unlock Ramen Items (Map 9k)","Unlock Snacks / Cereal Items (Map 9k)","Unlock Albums / LP's Items (Map 9k)","Unlock Shoes Items (Map 9k)","Unlock Large Appliances Items (Map 9k)","Unlock Sports Equipment Items (Map 9k)","Unlock Musical Instruments / Large Speakers Items (Map 9k)","Unlock Smart Small Appliances Bluetooth Devices / Accessories Items (Map 9k)","Unlock Medicine / Cosmetics Items (Map 9k)","Unlock Sausages Items (Map 9k)","Unlock Drinks Items (Map 9k)","Unlock Canned Beer Items (Map 9k)","Unlock Meat Items (Map 9k)","Unlock Bread Items (Map 9k)","Unlock Cheese Items (Map 9k)","Unlock Fish Items (Map 9k)"]
		self.multiworld.completion_condition[self.player] = lambda state: has_all(state, player, options, goal_list)

	def pre_fill(self):
		player = self.player
		options = self.options
		self.random.shuffle(self.local_fill_loc)
		for _ in range(self.local_location_count):
		    if len(self.local_fill_loc) == 0:
		        raise OptionError(
		            "ㄟ( ▔, ▔ )ㄏ blame other games for touching my speget (aka. other worlds are stealing Supermarket Chaos's prefill locations)\nbug the developers of the other worlds because they shouldn't be interfering with other worlds like this")
		    
		    location = self.local_fill_loc.pop()
		    try:
		        location.place_locked_item(self.create_item(self.get_filler_item_name()))
		    except:
		        pass

	def fill_slot_data(self):
		characters = [char for char in f"{self.multiworld.seed}{self.player_name}"]
		self.random.shuffle(characters)
		shuffled = f"ap_uuid_{''.join(characters).replace(" ", "_")}"
		slot_data = {
			"map_4k": bool(self.options.map_4k),
			"map_2k": bool(self.options.map_2k),
			"map_9k": bool(self.options.map_9k),
			"uuid": str(shuffled),
			"starting_item": str(self.starting_item)
		}
		return slot_data

	def get_filler_item_name(self):
		return "CVS Receipts"

	def generate_output(self, output_directory: str):
		if self.gen_puml: 
		    from Utils import visualize_regions
		    state = self.multiworld.get_all_state(False)
		    state.update_reachable_regions(self.player)
		    visualize_regions(self.get_region("Menu"), f"{self.player_name}_world.puml",
		                      show_entrance_names=True,
		                      regions_to_highlight=state.reachable_regions[self.player])