from maya import cmds


def get_selected(returnAll = True):
	selection = cmds.ls(selection=True)
	if len(selection) == 0 and returnAll: 
		selection = cmds.ls(dag=True, long=True)
	selection.sort(key=len, reverse=True)
	return selection

def get_suffix(obj_type):
	suffix = ""
	if obj_type == "mesh":
		suffix = "geo"
	elif obj_type == "joint":
		suffix = "jnt"
	elif obj_type == "nurbsCurve":
		suffix = "ctrl"
	elif obj_type == "transform":
		suffix = "grp"
	return suffix
	
def can_edit_node(node):
    if cmds.ls(node, readOnly=True):
        return False
    
    if cmds.lockNode(node, query=True)[0]:
        return False
        
    return True

def rename():
	objects = get_selected()

	for cur_obj in objects:
		short_name = cur_obj.split("|")[-1]
		children = cmds.listRelatives(cur_obj, children=True, fullPath=True) or [] 
		obj_type = cmds.objectType(cur_obj)
		suffix = get_suffix(obj_type)
		
		if obj_type == "transform":
			for cur_child in children:
				obj_type = cmds.objectType(cur_child)
				suffix = get_suffix(obj_type)
				if obj_type != "transform":
					break
				
		if suffix == "": 
			continue

		existing_suffix = short_name.split("_")[-1]
		
		if existing_suffix == suffix:
			continue
			
		new_name = short_name + "_" + suffix
		
		if new_name != cur_obj and can_edit_node(cur_obj):
			cmds.rename(cur_obj, new_name)
			print("== renamed [[" + cur_obj + "]] to [[" + new_name + "]]")
	

rename()