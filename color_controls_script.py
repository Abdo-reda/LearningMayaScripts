from maya import cmds


def get_selected(returnAll = True):
	selection = cmds.ls(selection=True)
	if len(selection) == 0 and returnAll: 
		selection = cmds.ls(dag=True, long=True)
	selection.sort(key=len, reverse=True)
	return selection

def get_core_type(cur_obj):
	obj_type = cmds.objectType(cur_obj)
	children = cmds.listRelatives(cur_obj, children=True, fullPath=True) or [] 
	for cur_child in children:
		obj_type = cmds.objectType(cur_child)
		if obj_type != "transform":
			return obj_type

	return obj_type

def recolor():
	objects = get_selected()

	for cur_obj in objects:
		obj_name = cur_obj.split("|")[-1]
		obj_type = cmds.objectType(cur_obj)
		obj_core_type = get_core_type(cur_obj)
		
		if obj_core_type != "nurbsCurve" or obj_type != "transform":
			continue
					
		xPos = cmds.xform(cur_obj, query=True, translation=True, worldSpace=True)[0]

		curveColor = 14 #green
		if xPos > 0:
			curveColor = 18 #blue/left
		elif xPos < 0:
			curveColor = 13 #red/right
		
		cmds.setAttr(cur_obj + ".overrideEnabled", True)
		cmds.setAttr(cur_obj + ".overrideColor", curveColor)
	

recolor()