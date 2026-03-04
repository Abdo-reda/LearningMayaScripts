from maya import cmds

def create_obj_clone(obj_name, cur_frame):
	cur_frame = int(cur_frame)
	rotate_angle = 360/cur_frame
	cmds.move(0,0,0, absolute=True, rotatePivotRelative=True, scalePivotRelative=True, preserveGeometryPosition=True)
	clones_group = cmds.group(name=f"{obj_name}_clones_grp", empty=True)
	for cur in range(1, cur_frame):
		cur_object = cmds.duplicate(obj_name, name=f"{obj_name}_clone_{cur}")
		cmds.rotate(rotate_angle*cur, 0 , 0, cur_object)
		cmds.parent(cur_object, clones_group)
	

def create_frames_clone():
	selection = cmds.ls(selection=True)

	if len(selection) == 0: 
		cmds.warning("no object is selected!")
		return
	
	current_frame = cmds.currentTime(query=True)
	for cur_select in selection:
		create_obj_clone(cur_select, current_frame)


create_frames_clone()