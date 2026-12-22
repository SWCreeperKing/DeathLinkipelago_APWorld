from worlds.AutoWorld import *
from .Locations import *
from .Rules import *
from .Options import *
from .Items import *
from .Regions import *
from .Settings import *
from typing import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

class MuseologistTidyUptheMuseum(World):
	"""
	Museologist Tidy Up the Museum
	"""
	class MuseologistTidyUptheMuseumWeb(WebWorld):
		tutorials = []


	game = "Museologist Tidy Up the Museum"
	options_dataclass = MuseologistTidyUptheMuseumOptions
	options: MuseologistTidyUptheMuseumOptions
	settings: ClassVar[MuseologistTidyUptheMuseumSettings]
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
			if "Museologist Tidy Up the Museum" not in self.multiworld.re_gen_passthrough: return
			passthrough = self.multiworld.re_gen_passthrough["Museologist Tidy Up the Museum"]
			if "enable_historical_museum" in passthrough:
				options.enable_historical_museum = EnableHistoricalMuseum(passthrough["enable_historical_museum"])
			
			if "enable_chinese_museum" in passthrough:
				options.enable_chinese_museum = EnableChineseMuseum(passthrough["enable_chinese_museum"])
			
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
		if options.enable_historical_museum:
			goal_list = [*goal_list, "Unlock: Historical Museum Mythical Statue","Unlock: Historical Museum Medieval Axe","Unlock: Historical Museum Viking Shield","Unlock: Historical Museum Victorian Vase","Unlock: Historical Museum Aztec&Mayan Statue","Unlock: Historical Museum Egyptian Statue","Unlock: Historical Museum Medieval Mace","Unlock: Historical Museum Mesopotamian Vase","Unlock: Historical Museum Medieval Two Handed Sword","Unlock: Historical Museum Medieval Instrument","Unlock: Historical Museum Victorian Statue","Unlock: Historical Museum Mammoth Skeleton","Unlock: Historical Museum Norse Totem","Unlock: Historical Museum Africa Mask","Unlock: Historical Museum Chinese Vase","Unlock: Historical Museum Egyptian Pillar","Unlock: Historical Museum Rune Totem","Unlock: Historical Museum Japan Dagger","Unlock: Historical Museum Medieval Hammer","Unlock: Historical Museum Hungarian Shield","Unlock: Historical Museum Egyptian Vase","Unlock: Historical Museum Victorian Sword","Unlock: Historical Museum T-rex Skeleton","Unlock: Historical Museum Knight Shield","Unlock: Historical Museum Japan Two Handed Sword","Unlock: Historical Museum Aquatic Skeleton","Unlock: Historical Museum Baroque Sword","Unlock: Historical Museum Medieval Polearm","Unlock: Historical Museum Egyptian Mask","Unlock: Historical Museum Medieval Tool","Unlock: Historical Museum Japan Staff","Unlock: Historical Museum Spartan Shield","Unlock: Historical Museum Viking Sword","Unlock: Historical Museum Japan Polearm","Unlock: Historical Museum Japan Shuriken","Unlock: Historical Museum Medieval Arrow","Unlock: Historical Museum Victorian Hat","Unlock: Historical Museum Medieval Sword","Unlock: Historical Museum Japan Club","Unlock: Historical Museum Medieval Hat","Unlock: Historical Museum Special Two Handed Sword","Unlock: Historical Museum Japan Tool","Unlock: Historical Museum Mesopotamian Coin","Unlock: Historical Museum Japan Hat","Unlock: Historical Museum Medieval Dagger","Unlock: Historical Museum Medieval Bow","Unlock: Historical Museum Japan Makibishi","Unlock: Historical Museum Japan Sword","Unlock: Historical Museum Japan Mask","Unlock: Historical Museum Spartan Helmet","Unlock: Historical Museum Baroque Hat"]
		if options.enable_chinese_museum:
			goal_list = [*goal_list, "Unlock: Chinese Museum Mythical Statue","Unlock: Chinese Museum Buddhist Statue","Unlock: Chinese Museum Curio Statue","Unlock: Chinese Museum Bronze Ritual Vessel","Unlock: Chinese Museum Porcelain Tableware","Unlock: Chinese Museum Tomb Statue","Unlock: Chinese Museum Porcelain Vase","Unlock: Chinese Museum Scholar Seal","Unlock: Chinese Museum Curio Figurine","Unlock: Chinese Museum Scholar Box","Unlock: Chinese Museum Bronze Instrument","Unlock: Chinese Museum Tomb Sarcophagus","Unlock: Chinese Museum Bronze Censer"]
		self.multiworld.completion_condition[self.player] = lambda state: has_all(state, player, options, goal_list)

	def pre_fill(self):
		player = self.player
		options = self.options
		self.random.shuffle(self.local_fill_loc)
		for _ in range(self.local_location_count):
			if len(self.local_fill_loc) == 0:
				raise OptionError("ㄟ( ▔, ▔ )ㄏ blame other games for touching my speget (aka. other worlds are stealing Museologist Tidy Up the Museum's prefill locations)\nbug the developers of the other worlds because they shouldn't be interfering with other worlds like this")
			location = self.local_fill_loc.pop()
			if location.progress_type is not LocationProgressType.DEFAULT:
				continue
			try:
				location.progress_type = LocationProgressType.EXCLUDED
			except:
				pass
			

	def fill_slot_data(self):
		characters = [char for char in f"{self.multiworld.seed}{self.player_name}"]
		self.random.shuffle(characters)
		shuffled = f"ap_uuid_{''.join(characters).replace(" ", "_")}"
		slot_data = {
			"enable_historical_museum": bool(self.options.enable_historical_museum),
			"enable_chinese_museum": bool(self.options.enable_chinese_museum),
			"uuid": str(shuffled),
			"starting_item": str(self.starting_item)
		}
		return slot_data

	def get_filler_item_name(self):
		return "Cobweb of Dust Bunnies"

	def generate_output(self, output_directory: str):
		if self.gen_puml: 
		    from Utils import visualize_regions
		    state = self.multiworld.get_all_state(False)
		    state.update_reachable_regions(self.player)
		    visualize_regions(self.get_region("Menu"), f"{self.player_name}_world.puml",
		                      show_entrance_names=True,
		                      regions_to_highlight=state.reachable_regions[self.player])