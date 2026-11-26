from BaseClasses import Location, Region, Item, ItemClassification, LocationProgressType
from .Locations import *
from .Rules import *

# File is Auto-generated, see: [https://github.com/SWCreeperKing/ApWorldFactories/tree/master/ApWorldFactories/Games]

priority_map = []

def gen_create_regions(world):
	player = world.player
	options = world.options
	rule_map = get_rule_map(player, options)
	
	region_map = {
		"Menu": Region("Menu", world.player, world.multiworld),
		"Blue": Region("Blue", world.player, world.multiworld),
		"Lime": Region("Lime", world.player, world.multiworld),
		"Red": Region("Red", world.player, world.multiworld),
		"Green": Region("Green", world.player, world.multiworld),
		"Black": Region("Black", world.player, world.multiworld),
		"Gray": Region("Gray", world.player, world.multiworld),
		"Pink": Region("Pink", world.player, world.multiworld),
		"Beige": Region("Beige", world.player, world.multiworld),
		"Brown": Region("Brown", world.player, world.multiworld),
		"Yellow": Region("Yellow", world.player, world.multiworld),
		"Cyan": Region("Cyan", world.player, world.multiworld),
		"Orange": Region("Orange", world.player, world.multiworld),
		"Purple": Region("Purple", world.player, world.multiworld)
	}
	
	connect_region("Menu", "Blue", region_map, None, lambda state: has(state, player, options, "Unlock Blue Potions"), False)
	connect_region("Menu", "Lime", region_map, None, lambda state: has(state, player, options, "Unlock Lime Potions"), False)
	connect_region("Menu", "Red", region_map, None, lambda state: has(state, player, options, "Unlock Red Potions"), False)
	connect_region("Menu", "Green", region_map, None, lambda state: has(state, player, options, "Unlock Green Potions"), False)
	connect_region("Menu", "Black", region_map, None, lambda state: has(state, player, options, "Unlock Black Potions"), False)
	connect_region("Menu", "Gray", region_map, None, lambda state: has(state, player, options, "Unlock Gray Potions"), False)
	connect_region("Menu", "Pink", region_map, None, lambda state: has(state, player, options, "Unlock Pink Potions"), False)
	connect_region("Menu", "Beige", region_map, None, lambda state: has(state, player, options, "Unlock Beige Potions"), False)
	connect_region("Menu", "Brown", region_map, None, lambda state: has(state, player, options, "Unlock Brown Potions"), False)
	connect_region("Menu", "Yellow", region_map, None, lambda state: has(state, player, options, "Unlock Yellow Potions"), False)
	connect_region("Menu", "Cyan", region_map, None, lambda state: has(state, player, options, "Unlock Cyan Potions"), False)
	connect_region("Menu", "Orange", region_map, None, lambda state: has(state, player, options, "Unlock Orange Potions"), False)
	connect_region("Menu", "Purple", region_map, None, lambda state: has(state, player, options, "Unlock Purple Potions"), False)
	for location in shelves:
		if location[1] in region_map:
			make_location(world, location[0], location[1], region_map, rule_map, False, True)
	
	for region in region_map.values():
		world.multiworld.regions.append(region)

def connect_region(from_region, to_region, region_map, name, rule, is_connection_crucial):
	if from_region not in region_map:
	   if is_connection_crucial: throw_needed_region_error(from_region, f"connect_region, from: [{from_region}]")
	   return
	if to_region not in region_map:
	   if is_connection_crucial: throw_needed_region_error(to_region, f"connect_region, to: [{to_region}]")
	   return
	region_map[from_region].connect(region_map[to_region], name, rule = rule)

def make_location(world, location_name, region_name, region_map, rule_map, is_location_crucial, is_location_local):
	loc = make_location_adv(world, location_name, location_name, world.location_name_to_id[location_name], region_name, region_map, rule_map, is_location_crucial)
	if loc is not None: 
	   world.location_count += 1
	   
	   if world.enable_local_fill and is_location_local:
	       world.local_fill_loc.append(loc)
	return loc

def make_event_location(world, location_name_a, location_name_b, item_name, id, region_name, region_map, rule_map, is_location_crucial):
	location = make_location_adv(world, location_name_a, location_name_b, id, region_name, region_map, rule_map, is_location_crucial)
	if location is None: return None
	return location.place_locked_item(Item(item_name, ItemClassification.progression, None, world.player))

def make_location_adv(world, location_name_a, location_name_b, id, region_name, region_map, rule_map, is_location_crucial):
	if region_name not in region_map:
	   if is_location_crucial: throw_needed_region_error(region_name, f"make_location_adv, [{location_name_a}]")
	   return None
	
	location = Location(world.player, location_name_a, id, region_map[region_name])
	region_map[region_name].locations.append(location)
	
	if location_name_b in rule_map:
	   location.access_rule = rule_map[location_name_b]
	
	if location_name_a in priority_map:
	   location.progress_type = priority_map[location_name_a]
	
	return location

def throw_needed_region_error(region_name, sender):
	raise ValueError(f"For an unknown reason the region, [{region_name}] was not added as a region, it is required for [{sender}]")