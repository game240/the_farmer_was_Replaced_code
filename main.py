import utils

clear()

while True:
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			utils.harvest_it()				
			if utils.check_tree_position():
				utils.clarify_soil()
				plant(Entities.Tree)
				utils.use_water()
			elif i >= get_world_size() // 2:
				utils.clarify_soil()
				plant(Entities.Carrot)
				utils.use_water()
			move(North)
		move(East)