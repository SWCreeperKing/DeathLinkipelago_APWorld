from worlds.AutoWorld import *
from .Locations import *
from .Rules import *
from .Options import *
from .Items import *
from .Regions import *
from .Settings import *
from typing import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

class WandAndOrder(World):
	"""
	Wand And Order
	"""
	class WandAndOrderWeb(WebWorld):
		tutorials = []


	game = "Wand And Order"
	options_dataclass = WandAndOrderOptions
	options: WandAndOrderOptions
	settings: ClassVar[WandAndOrderSettings]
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
			if "Wand And Order" not in self.multiworld.re_gen_passthrough: return
			passthrough = self.multiworld.re_gen_passthrough["Wand And Order"]
			if "map" in passthrough:
				options.map = Map(passthrough["map"])
			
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
		self.multiworld.completion_condition[self.player] = lambda state: has(state, player, options, "Purple Tarots") and has(state, player, options, "Wand Tarots") and has(state, player, options, "Blue Tarots") and has(state, player, options, "Pentacle Tarots") and has(state, player, options, "Cup Tarots") and has(state, player, options, "Sword Tarots") and has(state, player, options, "Necromancy Wands") and has(state, player, options, "Destruction Wands") and has(state, player, options, "Alteration Wands") and has(state, player, options, "Illusion Wands") and has(state, player, options, "Restoration Wands") and has(state, player, options, "Conjuration Wands") and has(state, player, options, "Abyssal Ingredients") and has(state, player, options, "Anthropomorphic Ingredients") and has(state, player, options, "Aquatic Ingredients") and has(state, player, options, "Avian & Reptilian Ingredients") and has(state, player, options, "Beast Ingredients") and has(state, player, options, "Botany Ingredients") and has(state, player, options, "Celestial Ingredients") and has(state, player, options, "Chronomantic Ingredients") and has(state, player, options, "Cryogenic Ingredients") and has(state, player, options, "Divine Ingredients") and has(state, player, options, "Ehtereal Ingredients") and has(state, player, options, "Enchanted Ingredients") and has(state, player, options, "Geode Ingredients") and has(state, player, options, "Illusion Ingregients") and has(state, player, options, "Draconic Ingredients") and has(state, player, options, "Insectoid Ingredients") and has(state, player, options, "Metallic Ore Ingredients") and has(state, player, options, "Pyromantic Ingredients") and has(state, player, options, "Tempest Ingredients") and has(state, player, options, "Venom Ingredients")

	def pre_fill(self):
		player = self.player
		options = self.options
		self.random.shuffle(self.local_fill_loc)
		for _ in range(self.local_location_count):
		    if len(self.local_fill_loc) == 0:
		        raise OptionError(
		            "ㄟ( ▔, ▔ )ㄏ blame other games for touching my speget (aka. other worlds are stealing Wand And Order's prefill locations)\nbug the developers of the other worlds because they shouldn't be interfering with other worlds like this")
		    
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
			"map": int(self.options.map),
			"uuid": str(shuffled),
			"starting_item": str(self.starting_item)
		}
		return slot_data

	def get_filler_item_name(self):
		return "Dust Bnuy"

	def generate_output(self, output_directory: str):
		if self.gen_puml: 
		    from Utils import visualize_regions
		    state = self.multiworld.get_all_state(False)
		    state.update_reachable_regions(self.player)
		    visualize_regions(self.get_region("Menu"), f"{self.player_name}_world.puml",
		                      show_entrance_names=True,
		                      regions_to_highlight=state.reachable_regions[self.player])