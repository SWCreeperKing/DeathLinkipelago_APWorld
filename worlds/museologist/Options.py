from dataclasses import dataclass
from Options import *
from .Locations import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

class EnableHistoricalMuseum(DefaultOnToggle):
	"""
	Enable Historical Museum Checks
	"""
	display_name = "Enable Historical Museum"


class EnableChineseMuseum(Toggle):
	"""
	Enable Chinese Museum Checks
	"""
	display_name = "Enable Chinese Museum"


class LocalFill(Range):
	"""
	% of filler to be made local
	"""
	display_name = "Local Fill"
	range_start = 10
	range_end = 97
	default = 65


@dataclass
class MuseologistTidyUptheMuseumOptions(PerGameCommonOptions):
	enable_historical_museum: EnableHistoricalMuseum
	enable_chinese_museum: EnableChineseMuseum
	local_fill: LocalFill

	def get_options_map(self, option):
		match option:
			case "enable_historical_museum":
				return self.enable_historical_museum
			case "enable_chinese_museum":
				return self.enable_chinese_museum
			case "local_fill":
				return self.local_fill
		

def check_options(world):
	options = world.options
	random = world.random
	settings = world.settings
	starting_items = []
	if options.enable_historical_museum:
		starting_items = [*starting_items, "Unlock: Historical Museum Mythical Statue","Unlock: Historical Museum Medieval Axe","Unlock: Historical Museum Viking Shield","Unlock: Historical Museum Victorian Vase","Unlock: Historical Museum Aztec&Mayan Statue","Unlock: Historical Museum Egyptian Statue","Unlock: Historical Museum Medieval Mace","Unlock: Historical Museum Mesopotamian Vase","Unlock: Historical Museum Medieval Two Handed Sword","Unlock: Historical Museum Medieval Instrument","Unlock: Historical Museum Victorian Statue","Unlock: Historical Museum Mammoth Skeleton","Unlock: Historical Museum Norse Totem","Unlock: Historical Museum Africa Mask","Unlock: Historical Museum Chinese Vase","Unlock: Historical Museum Egyptian Pillar","Unlock: Historical Museum Rune Totem","Unlock: Historical Museum Japan Dagger","Unlock: Historical Museum Medieval Hammer","Unlock: Historical Museum Hungarian Shield","Unlock: Historical Museum Egyptian Vase","Unlock: Historical Museum Victorian Sword","Unlock: Historical Museum T-rex Skeleton","Unlock: Historical Museum Knight Shield","Unlock: Historical Museum Japan Two Handed Sword","Unlock: Historical Museum Aquatic Skeleton","Unlock: Historical Museum Baroque Sword","Unlock: Historical Museum Medieval Polearm","Unlock: Historical Museum Egyptian Mask","Unlock: Historical Museum Medieval Tool","Unlock: Historical Museum Japan Staff","Unlock: Historical Museum Spartan Shield","Unlock: Historical Museum Viking Sword","Unlock: Historical Museum Japan Polearm","Unlock: Historical Museum Japan Shuriken","Unlock: Historical Museum Medieval Arrow","Unlock: Historical Museum Victorian Hat","Unlock: Historical Museum Medieval Sword","Unlock: Historical Museum Japan Club","Unlock: Historical Museum Medieval Hat","Unlock: Historical Museum Special Two Handed Sword","Unlock: Historical Museum Japan Tool","Unlock: Historical Museum Mesopotamian Coin","Unlock: Historical Museum Japan Hat","Unlock: Historical Museum Medieval Dagger","Unlock: Historical Museum Medieval Bow","Unlock: Historical Museum Japan Makibishi","Unlock: Historical Museum Japan Sword","Unlock: Historical Museum Japan Mask","Unlock: Historical Museum Spartan Helmet","Unlock: Historical Museum Baroque Hat"]
	if options.enable_chinese_museum:
		starting_items = [*starting_items, "Unlock: Chinese Museum Mythical Statue","Unlock: Chinese Museum Buddhist Statue","Unlock: Chinese Museum Curio Statue","Unlock: Chinese Museum Bronze Ritual Vessel","Unlock: Chinese Museum Porcelain Tableware","Unlock: Chinese Museum Tomb Statue","Unlock: Chinese Museum Porcelain Vase","Unlock: Chinese Museum Scholar Seal","Unlock: Chinese Museum Curio Figurine","Unlock: Chinese Museum Scholar Box","Unlock: Chinese Museum Bronze Instrument","Unlock: Chinese Museum Tomb Sarcophagus","Unlock: Chinese Museum Bronze Censer"]
	if len(starting_items) == 0:
		raise_yaml_error(world.player, "You must have at least one of [enable_historical_museum, enable_chinese_museum] enabled")
	world.starting_item = random.choice(starting_items)

def raise_yaml_error(player_name, error):
	raise OptionError(f'\n\n=== Museologist Tidy Up the Museum YAML ERROR ===\nMuseologist Tidy Up the Museum: {player_name} {error}, PLEASE FIX YOUR YAML\n\n')