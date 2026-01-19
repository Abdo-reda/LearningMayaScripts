from maya import cmds

def get_selected(returnAll = True):
	selection = cmds.ls(selection=True)
	if len(selection) == 0 and returnAll: 
		selection = cmds.ls(dag=True, long=True)
	selection.sort(key=len, reverse=True)
	return selection

def can_edit_node(node):
    if cmds.ls(node, readOnly=True):
        return False
 
    if cmds.lockNode(node, query=True)[0]:
        return False
        
    return True

def remove_suffix():
	selection = get_selected()
	for cur_sel in selection:
		short_name = cur_sel.split("|")[-1]
		print(short_name)
		base_name = short_name.rsplit("_", 1)[0]
		if base_name != short_name and can_edit_node(cur_sel):
			cmds.rename(cur_sel, base_name)


remove_suffix()
