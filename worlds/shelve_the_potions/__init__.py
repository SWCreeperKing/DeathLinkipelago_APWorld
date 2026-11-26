from worlds.AutoWorld import *
from .Locations import *
from .Rules import *
from .Options import *
from .Items import *
from .Regions import *
from .Settings import *
from typing import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

class ShelvethePotions(World):
	"""
	Shelve the Potions
	"""
	class ShelvethePotionsWeb(WebWorld):
		tutorials = []


	game = "Shelve the Potions"
	options_dataclass = ShelvethePotionsOptions
	options: ShelvethePotionsOptions
	settings: ClassVar[ShelvethePotionsSettings]
	topology_present = True
	ut_can_gen_without_yaml = True
	gen_puml = False
	location_name_to_id = {value: location_dict.index(value) + 1 for value in location_dict}
	item_name_to_id = {value: raw_items.index(value) + 1 for value in raw_items}
	enable_local_fill = False

	def __init__(self, multiworld: "MultiWorld", player: int):
		super().__init__(multiworld, player)
		self.location_count = 0
		self.local_location_count = 0
		self.starting_color = ""
		self.starting_color2 = ""
		self.starting_puzzle = ""
		self.starting_puzzle2 = ""

	def generate_early(self):
		options = self.options
		if hasattr(self.multiworld, "re_gen_passthrough"):
			if "Shelve the Potions" not in self.multiworld.re_gen_passthrough: return
			passthrough = self.multiworld.re_gen_passthrough["Shelve the Potions"]
			if "starting_color" in passthrough:
				self.starting_color = passthrough["starting_color"]
			
			if "starting_color2" in passthrough:
				self.starting_color2 = passthrough["starting_color2"]
			
			if "starting_puzzle" in passthrough:
				self.starting_puzzle = passthrough["starting_puzzle"]
			
			if "starting_puzzle2" in passthrough:
				self.starting_puzzle2 = passthrough["starting_puzzle2"]
			
		else: check_options(self)
		self.multiworld.push_precollected(self.create_item(self.starting_color))
		self.multiworld.push_precollected(self.create_item(self.starting_color2))
		self.multiworld.push_precollected(self.create_item(self.starting_puzzle))
		self.multiworld.push_precollected(self.create_item(self.starting_puzzle2))

	def create_regions(self):
		gen_create_regions(self)

	def create_item(self, name: str):
		return Item(name, item_table[name], self.item_name_to_id[name], self.player)

	def create_items(self):
		gen_create_items(self)

	def set_rules(self):
		player = self.player
		options = self.options
		self.multiworld.completion_condition[self.player] = lambda state: has(state, player, options, "Unlock Spice Puzzles") and has(state, player, options, "Unlock Crow Puzzles") and has(state, player, options, "Unlock Number Puzzles") and has(state, player, options, "Unlock Liquid Puzzles") and has(state, player, options, "Unlock Adventure Puzzles") and has(state, player, options, "Unlock Color Puzzles") and has(state, player, options, "Unlock Greek Puzzles") and has(state, player, options, "Unlock Element Puzzles") and has(state, player, options, "Unlock Ingredient Puzzles") and has(state, player, options, "Unlock Crystal Puzzles") and has(state, player, options, "Unlock Chemical Puzzles") and has(state, player, options, "Unlock Weight Puzzles") and has(state, player, options, "Unlock Music Puzzles") and has(state, player, options, "Unlock Candle Puzzles") and has(state, player, options, "Unlock Shape Puzzles") and has(state, player, options, "Unlock Clock Puzzles") and has(state, player, options, "Unlock Compass Puzzles") and has(state, player, options, "Unlock Moon Puzzles") and has(state, player, options, "Unlock Numeral Puzzles") and has(state, player, options, "Unlock Content Puzzles") and has(state, player, options, "Unlock Animal Puzzles") and has(state, player, options, "Unlock Cork Puzzles") and has(state, player, options, "Unlock Size Puzzles") and has(state, player, options, "Unlock Card Puzzles") and has(state, player, options, "Unlock Chess Puzzles") and has(state, player, options, "Unlock Weather Puzzles") and has(state, player, options, "Unlock Notes Puzzles") and has(state, player, options, "Unlock Flower Puzzles") and has(state, player, options, "Unlock Blue Potions") and has(state, player, options, "Unlock Lime Potions") and has(state, player, options, "Unlock Red Potions") and has(state, player, options, "Unlock Green Potions") and has(state, player, options, "Unlock Black Potions") and has(state, player, options, "Unlock Gray Potions") and has(state, player, options, "Unlock Pink Potions") and has(state, player, options, "Unlock Beige Potions") and has(state, player, options, "Unlock Brown Potions") and has(state, player, options, "Unlock Yellow Potions") and has(state, player, options, "Unlock Cyan Potions") and has(state, player, options, "Unlock Orange Potions") and has(state, player, options, "Unlock Purple Potions")

	def fill_slot_data(self):
		characters = [char for char in f"{self.multiworld.seed}{self.player_name}"]
		self.random.shuffle(characters)
		shuffled = f"ap_uuid_{''.join(characters).replace(" ", "_")}"
		slot_data = {
			"uuid": str(shuffled),
			"starting_color": str(self.starting_color),
			"starting_color2": str(self.starting_color),
			"starting_puzzle": str(self.starting_puzzle),
			"starting_puzzle2": str(self.starting_puzzle)
		}
		return slot_data

	def get_filler_item_name(self):
		return "Cat Food"

	def generate_output(self, output_directory: str):
		if self.gen_puml: 
		    from Utils import visualize_regions
		    state = self.multiworld.get_all_state(False)
		    state.update_reachable_regions(self.player)
		    visualize_regions(self.get_region("Menu"), f"{self.player_name}_world.puml",
		                      show_entrance_names=True,
		                      regions_to_highlight=state.reachable_regions[self.player])