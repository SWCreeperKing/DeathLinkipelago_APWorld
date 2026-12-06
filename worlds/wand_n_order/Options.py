from dataclasses import dataclass
from Options import *
from .Locations import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

class Map(Choice):
	"""
	Which map to do
	"""
	display_name = "Map"
	option_Normal = 0
	option_Mega = 1
	default = 0


class LocalFill(Range):
	"""
	% of filler to be made local
	"""
	display_name = "Local Fill"
	range_start = 10
	range_end = 100
	default = 35


@dataclass
class WandAndOrderOptions(PerGameCommonOptions):
	map: Map
	local_fill: LocalFill

	def get_options_map(self, option):
		match option:
			case "map":
				return self.map
			case "local_fill":
				return self.local_fill
		

def check_options(world):
	options = world.options
	random = world.random
	settings = world.settings
	world.starting_item = random.choice(["Purple Tarots", "Wand Tarots", "Blue Tarots", "Pentacle Tarots", "Cup Tarots", "Sword Tarots"])

def raise_yaml_error(player_name, error):
	raise OptionError(f'\n\n=== Wand And Order YAML ERROR ===\nWand And Order: {player_name} {error}, PLEASE FIX YOUR YAML\n\n')