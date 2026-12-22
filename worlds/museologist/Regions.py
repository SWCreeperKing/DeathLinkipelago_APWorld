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
		"Menu": Region("Menu", world.player, world.multiworld)
	}
	
	if options.enable_historical_museum:
		region_map["Historical Museum"] = Region("Historical Museum", world.player, world.multiworld)
		region_map["Historical Museum Mythical Statue"] = Region("Historical Museum Mythical Statue", world.player, world.multiworld)
		region_map["Historical Museum Medieval Axe"] = Region("Historical Museum Medieval Axe", world.player, world.multiworld)
		region_map["Historical Museum Viking Shield"] = Region("Historical Museum Viking Shield", world.player, world.multiworld)
		region_map["Historical Museum Victorian Vase"] = Region("Historical Museum Victorian Vase", world.player, world.multiworld)
		region_map["Historical Museum Aztec&Mayan Statue"] = Region("Historical Museum Aztec&Mayan Statue", world.player, world.multiworld)
		region_map["Historical Museum Egyptian Statue"] = Region("Historical Museum Egyptian Statue", world.player, world.multiworld)
		region_map["Historical Museum Medieval Mace"] = Region("Historical Museum Medieval Mace", world.player, world.multiworld)
		region_map["Historical Museum Mesopotamian Vase"] = Region("Historical Museum Mesopotamian Vase", world.player, world.multiworld)
		region_map["Historical Museum Medieval Two Handed Sword"] = Region("Historical Museum Medieval Two Handed Sword", world.player, world.multiworld)
		region_map["Historical Museum Medieval Instrument"] = Region("Historical Museum Medieval Instrument", world.player, world.multiworld)
		region_map["Historical Museum Victorian Statue"] = Region("Historical Museum Victorian Statue", world.player, world.multiworld)
		region_map["Historical Museum Mammoth Skeleton"] = Region("Historical Museum Mammoth Skeleton", world.player, world.multiworld)
		region_map["Historical Museum Norse Totem"] = Region("Historical Museum Norse Totem", world.player, world.multiworld)
		region_map["Historical Museum Africa Mask"] = Region("Historical Museum Africa Mask", world.player, world.multiworld)
		region_map["Historical Museum Chinese Vase"] = Region("Historical Museum Chinese Vase", world.player, world.multiworld)
		region_map["Historical Museum Egyptian Pillar"] = Region("Historical Museum Egyptian Pillar", world.player, world.multiworld)
		region_map["Historical Museum Rune Totem"] = Region("Historical Museum Rune Totem", world.player, world.multiworld)
		region_map["Historical Museum Japan Dagger"] = Region("Historical Museum Japan Dagger", world.player, world.multiworld)
		region_map["Historical Museum Medieval Hammer"] = Region("Historical Museum Medieval Hammer", world.player, world.multiworld)
		region_map["Historical Museum Hungarian Shield"] = Region("Historical Museum Hungarian Shield", world.player, world.multiworld)
		region_map["Historical Museum Egyptian Vase"] = Region("Historical Museum Egyptian Vase", world.player, world.multiworld)
		region_map["Historical Museum Victorian Sword"] = Region("Historical Museum Victorian Sword", world.player, world.multiworld)
		region_map["Historical Museum T-rex Skeleton"] = Region("Historical Museum T-rex Skeleton", world.player, world.multiworld)
		region_map["Historical Museum Knight Shield"] = Region("Historical Museum Knight Shield", world.player, world.multiworld)
		region_map["Historical Museum Japan Two Handed Sword"] = Region("Historical Museum Japan Two Handed Sword", world.player, world.multiworld)
		region_map["Historical Museum Aquatic Skeleton"] = Region("Historical Museum Aquatic Skeleton", world.player, world.multiworld)
		region_map["Historical Museum Baroque Sword"] = Region("Historical Museum Baroque Sword", world.player, world.multiworld)
		region_map["Historical Museum Medieval Polearm"] = Region("Historical Museum Medieval Polearm", world.player, world.multiworld)
		region_map["Historical Museum Egyptian Mask"] = Region("Historical Museum Egyptian Mask", world.player, world.multiworld)
		region_map["Historical Museum Medieval Tool"] = Region("Historical Museum Medieval Tool", world.player, world.multiworld)
		region_map["Historical Museum Japan Staff"] = Region("Historical Museum Japan Staff", world.player, world.multiworld)
		region_map["Historical Museum Spartan Shield"] = Region("Historical Museum Spartan Shield", world.player, world.multiworld)
		region_map["Historical Museum Viking Sword"] = Region("Historical Museum Viking Sword", world.player, world.multiworld)
		region_map["Historical Museum Japan Polearm"] = Region("Historical Museum Japan Polearm", world.player, world.multiworld)
		region_map["Historical Museum Japan Shuriken"] = Region("Historical Museum Japan Shuriken", world.player, world.multiworld)
		region_map["Historical Museum Medieval Arrow"] = Region("Historical Museum Medieval Arrow", world.player, world.multiworld)
		region_map["Historical Museum Victorian Hat"] = Region("Historical Museum Victorian Hat", world.player, world.multiworld)
		region_map["Historical Museum Medieval Sword"] = Region("Historical Museum Medieval Sword", world.player, world.multiworld)
		region_map["Historical Museum Japan Club"] = Region("Historical Museum Japan Club", world.player, world.multiworld)
		region_map["Historical Museum Medieval Hat"] = Region("Historical Museum Medieval Hat", world.player, world.multiworld)
		region_map["Historical Museum Special Two Handed Sword"] = Region("Historical Museum Special Two Handed Sword", world.player, world.multiworld)
		region_map["Historical Museum Japan Tool"] = Region("Historical Museum Japan Tool", world.player, world.multiworld)
		region_map["Historical Museum Mesopotamian Coin"] = Region("Historical Museum Mesopotamian Coin", world.player, world.multiworld)
		region_map["Historical Museum Japan Hat"] = Region("Historical Museum Japan Hat", world.player, world.multiworld)
		region_map["Historical Museum Medieval Dagger"] = Region("Historical Museum Medieval Dagger", world.player, world.multiworld)
		region_map["Historical Museum Medieval Bow"] = Region("Historical Museum Medieval Bow", world.player, world.multiworld)
		region_map["Historical Museum Japan Makibishi"] = Region("Historical Museum Japan Makibishi", world.player, world.multiworld)
		region_map["Historical Museum Japan Sword"] = Region("Historical Museum Japan Sword", world.player, world.multiworld)
		region_map["Historical Museum Japan Mask"] = Region("Historical Museum Japan Mask", world.player, world.multiworld)
		region_map["Historical Museum Spartan Helmet"] = Region("Historical Museum Spartan Helmet", world.player, world.multiworld)
		region_map["Historical Museum Baroque Hat"] = Region("Historical Museum Baroque Hat", world.player, world.multiworld)
	if options.enable_chinese_museum:
		region_map["Chinese Museum"] = Region("Chinese Museum", world.player, world.multiworld)
		region_map["Chinese Museum Mythical Statue"] = Region("Chinese Museum Mythical Statue", world.player, world.multiworld)
		region_map["Chinese Museum Buddhist Statue"] = Region("Chinese Museum Buddhist Statue", world.player, world.multiworld)
		region_map["Chinese Museum Curio Statue"] = Region("Chinese Museum Curio Statue", world.player, world.multiworld)
		region_map["Chinese Museum Bronze Ritual Vessel"] = Region("Chinese Museum Bronze Ritual Vessel", world.player, world.multiworld)
		region_map["Chinese Museum Porcelain Tableware"] = Region("Chinese Museum Porcelain Tableware", world.player, world.multiworld)
		region_map["Chinese Museum Tomb Statue"] = Region("Chinese Museum Tomb Statue", world.player, world.multiworld)
		region_map["Chinese Museum Porcelain Vase"] = Region("Chinese Museum Porcelain Vase", world.player, world.multiworld)
		region_map["Chinese Museum Scholar Seal"] = Region("Chinese Museum Scholar Seal", world.player, world.multiworld)
		region_map["Chinese Museum Curio Figurine"] = Region("Chinese Museum Curio Figurine", world.player, world.multiworld)
		region_map["Chinese Museum Scholar Box"] = Region("Chinese Museum Scholar Box", world.player, world.multiworld)
		region_map["Chinese Museum Bronze Instrument"] = Region("Chinese Museum Bronze Instrument", world.player, world.multiworld)
		region_map["Chinese Museum Tomb Sarcophagus"] = Region("Chinese Museum Tomb Sarcophagus", world.player, world.multiworld)
		region_map["Chinese Museum Bronze Censer"] = Region("Chinese Museum Bronze Censer", world.player, world.multiworld)
	connect_region("Menu", "Historical Museum", region_map, None, None, False)
	connect_region("Historical Museum", "Historical Museum Mythical Statue", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Mythical Statue"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Axe", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Axe"), False)
	connect_region("Historical Museum", "Historical Museum Viking Shield", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Viking Shield"), False)
	connect_region("Historical Museum", "Historical Museum Victorian Vase", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Victorian Vase"), False)
	connect_region("Historical Museum", "Historical Museum Aztec&Mayan Statue", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Aztec&Mayan Statue"), False)
	connect_region("Historical Museum", "Historical Museum Egyptian Statue", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Egyptian Statue"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Mace", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Mace"), False)
	connect_region("Historical Museum", "Historical Museum Mesopotamian Vase", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Mesopotamian Vase"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Two Handed Sword", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Two Handed Sword"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Instrument", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Instrument"), False)
	connect_region("Historical Museum", "Historical Museum Victorian Statue", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Victorian Statue"), False)
	connect_region("Historical Museum", "Historical Museum Mammoth Skeleton", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Mammoth Skeleton"), False)
	connect_region("Historical Museum", "Historical Museum Norse Totem", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Norse Totem"), False)
	connect_region("Historical Museum", "Historical Museum Africa Mask", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Africa Mask"), False)
	connect_region("Historical Museum", "Historical Museum Chinese Vase", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Chinese Vase"), False)
	connect_region("Historical Museum", "Historical Museum Egyptian Pillar", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Egyptian Pillar"), False)
	connect_region("Historical Museum", "Historical Museum Rune Totem", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Rune Totem"), False)
	connect_region("Historical Museum", "Historical Museum Japan Dagger", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Dagger"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Hammer", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Hammer"), False)
	connect_region("Historical Museum", "Historical Museum Hungarian Shield", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Hungarian Shield"), False)
	connect_region("Historical Museum", "Historical Museum Egyptian Vase", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Egyptian Vase"), False)
	connect_region("Historical Museum", "Historical Museum Victorian Sword", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Victorian Sword"), False)
	connect_region("Historical Museum", "Historical Museum T-rex Skeleton", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum T-rex Skeleton"), False)
	connect_region("Historical Museum", "Historical Museum Knight Shield", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Knight Shield"), False)
	connect_region("Historical Museum", "Historical Museum Japan Two Handed Sword", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Two Handed Sword"), False)
	connect_region("Historical Museum", "Historical Museum Aquatic Skeleton", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Aquatic Skeleton"), False)
	connect_region("Historical Museum", "Historical Museum Baroque Sword", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Baroque Sword"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Polearm", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Polearm"), False)
	connect_region("Historical Museum", "Historical Museum Egyptian Mask", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Egyptian Mask"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Tool", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Tool"), False)
	connect_region("Historical Museum", "Historical Museum Japan Staff", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Staff"), False)
	connect_region("Historical Museum", "Historical Museum Spartan Shield", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Spartan Shield"), False)
	connect_region("Historical Museum", "Historical Museum Viking Sword", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Viking Sword"), False)
	connect_region("Historical Museum", "Historical Museum Japan Polearm", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Polearm"), False)
	connect_region("Historical Museum", "Historical Museum Japan Shuriken", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Shuriken"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Arrow", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Arrow"), False)
	connect_region("Historical Museum", "Historical Museum Victorian Hat", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Victorian Hat"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Sword", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Sword"), False)
	connect_region("Historical Museum", "Historical Museum Japan Club", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Club"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Hat", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Hat"), False)
	connect_region("Historical Museum", "Historical Museum Special Two Handed Sword", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Special Two Handed Sword"), False)
	connect_region("Historical Museum", "Historical Museum Japan Tool", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Tool"), False)
	connect_region("Historical Museum", "Historical Museum Mesopotamian Coin", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Mesopotamian Coin"), False)
	connect_region("Historical Museum", "Historical Museum Japan Hat", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Hat"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Dagger", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Dagger"), False)
	connect_region("Historical Museum", "Historical Museum Medieval Bow", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Medieval Bow"), False)
	connect_region("Historical Museum", "Historical Museum Japan Makibishi", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Makibishi"), False)
	connect_region("Historical Museum", "Historical Museum Japan Sword", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Sword"), False)
	connect_region("Historical Museum", "Historical Museum Japan Mask", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Japan Mask"), False)
	connect_region("Historical Museum", "Historical Museum Spartan Helmet", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Spartan Helmet"), False)
	connect_region("Historical Museum", "Historical Museum Baroque Hat", region_map, None, lambda state: has(state, player, options, "Unlock: Historical Museum Baroque Hat"), False)
	connect_region("Menu", "Chinese Museum", region_map, None, None, False)
	connect_region("Chinese Museum", "Chinese Museum Mythical Statue", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Mythical Statue"), False)
	connect_region("Chinese Museum", "Chinese Museum Buddhist Statue", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Buddhist Statue"), False)
	connect_region("Chinese Museum", "Chinese Museum Curio Statue", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Curio Statue"), False)
	connect_region("Chinese Museum", "Chinese Museum Bronze Ritual Vessel", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Bronze Ritual Vessel"), False)
	connect_region("Chinese Museum", "Chinese Museum Porcelain Tableware", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Porcelain Tableware"), False)
	connect_region("Chinese Museum", "Chinese Museum Tomb Statue", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Tomb Statue"), False)
	connect_region("Chinese Museum", "Chinese Museum Porcelain Vase", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Porcelain Vase"), False)
	connect_region("Chinese Museum", "Chinese Museum Scholar Seal", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Scholar Seal"), False)
	connect_region("Chinese Museum", "Chinese Museum Curio Figurine", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Curio Figurine"), False)
	connect_region("Chinese Museum", "Chinese Museum Scholar Box", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Scholar Box"), False)
	connect_region("Chinese Museum", "Chinese Museum Bronze Instrument", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Bronze Instrument"), False)
	connect_region("Chinese Museum", "Chinese Museum Tomb Sarcophagus", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Tomb Sarcophagus"), False)
	connect_region("Chinese Museum", "Chinese Museum Bronze Censer", region_map, None, lambda state: has(state, player, options, "Unlock: Chinese Museum Bronze Censer"), False)
	for location in muse_objects:
		if location[1] in region_map:
			make_location(world, location[0], location[1], region_map, rule_map, False, location[0].split(' ')[-1] not in ['1', '2'])
	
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