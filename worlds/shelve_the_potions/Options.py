from dataclasses import dataclass
from Options import *
from .Locations import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

@dataclass
class ShelvethePotionsOptions(PerGameCommonOptions):
	pass

def check_options(world):
	options = world.options
	random = world.random
	settings = world.settings
	items = random.choice(random_starting_config)
	items2 = random.choice(random_starting_config)
	world.starting_color = items[0]
	world.starting_puzzle = items[1]
	world.starting_color2 = items2[0]
	world.starting_puzzle2 = items2[1]

def raise_yaml_error(player_name, error):
	raise OptionError(f'\n\n=== Shelve the Potions YAML ERROR ===\nShelve the Potions: {player_name} {error}, PLEASE FIX YOUR YAML\n\n')