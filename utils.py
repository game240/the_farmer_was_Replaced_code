def harvest_it():
	if can_harvest():
		harvest()
		
def clarify_soil():
	if get_ground_type() != Grounds.Soil:
		till()
		
def use_water():
	if get_water() < 0.1:
		use_item(Items.Water)
		
def check_tree_position():
	x = get_pos_x()
	y = get_pos_y()
	# (0, 0), (2, 0), (0, 2) -> x % 2 == 0 and y % 2 == 0
	if ((x % 2 == 0) and (y % 2 == 0)) or ((x % 2 == 1) and (y % 2 == 1)):
		return True
	return False