from maya import cmds


def create_single_rig(obj_name):
	cmds.select(clear=True) 
	cur_joint = cmds.joint(name=f"{obj_name}_jnt")
	cmds.matchTransform(cur_joint, obj_name)
	cmds.skinCluster(cur_joint, obj_name)

	control = cmds.circle(name=f"{obj_name}_ctrl")
	control_group = cmds.group(control, name=f"{obj_name}_ctrl_grp")
	cmds.matchTransform(control_group, cur_joint)
	
	cmds.parentConstraint(control, cur_joint)


def create_simple_rig():
	selection = cmds.ls(selection=True)

	if len(selection) == 0: 
		cmds.warning("no object is selected!")
		return
	
	for cur_select in selection:
		create_single_rig(cur_select)


create_simple_rig()