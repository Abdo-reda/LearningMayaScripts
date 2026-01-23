from maya import cmds
import logging
from common_utils.common_errors import MayaScriptCriticalError, MayaScriptCriticalWarning

SCRIPT_NAME = "Auto_IKSpline"
logging.basicConfig()
logger = logging.getLogger(SCRIPT_NAME)
logger.setLevel(logging.DEBUG)


# NO EDGE IS SELECTED [SET EDGE] [UNSET]
# IK SPLINE JOINTS SECTION
	# SLIDER FOR NUMBER OF JOINTS (Min 2, Max 100) //default 7
	# NAME
	# RADIUS
	# Orient last joint
# IK HANDLER SECTION
	# Number of Spans min 1-4
# IK Joints Section
	# Slider for number of joints (Min 2, Max 50) //default 3
	# NAME
	# RADIUS
# Controls Section
	# SHAPE DROPDOWN
	# SIZE
	# COLOR
#//generate button?

class AutoIKSpline():

	def __init__(self):
		self.clear_selection()

	def clear_selection(self):
		self.obj_name = None
		self.edge_index = None
		self.temp_curve = None
		self.existing_joints = []

	def get_selection(self):
		return (self.obj_name, self.edge_index)
	

	def set_selection(self):
		selected_edges = cmds.filterExpand(selectionMask=32)
		if not selected_edges:
			cmds.warning(f"{SCRIPT_NAME}: No Edge is selected!. Please select at least one edge.")
			return False
		
		first_edge = selected_edges[0]
		obj_name = first_edge.split('.')[0]
		edge_index = int(first_edge.split('[')[-1].split(']')[0])
		logger.debug(f"Parsed selection obj: {obj_name}, edge: {edge_index}")
		self.obj_name = obj_name
		self.edge_index = edge_index
		return True
	

	def init_selection(self):
		is_success = self.set_selection()
		self.create_spline_curve()
		return is_success
	

	def create_spline_curve(self):
		if not self.obj_name: return 
		selected_ring = cmds.polySelect(self.obj_name, edgeRing=self.edge_index)
		loop_centers = self.get_ring_centers(self.obj_name, selected_ring)
		self.temp_curve = cmds.curve(p=loop_centers, degree=1)


	# def get_loop_center(self, edge_loop_selection):
	# 	verts = cmds.polyListComponentConversion(edge_loop_selection, toVertex=True)
	# 	verts = cmds.ls(verts, flatten=True)

	# 	total_x = total_y = total_z = 0
	# 	num_verts = len(verts)

	# 	for vtx in verts:
	# 		pos = cmds.xform(vtx, query=True, translation=True, worldSpace=True)
	# 		total_x += pos[0]
	# 		total_y += pos[1]
	# 		total_z += pos[2]

	# 	center = (total_x / num_verts, total_y / num_verts, total_z / num_verts)
	# 	return center


	def get_ring_centers(self, obj_name, selected_ring):
		loop_centers = []
		for edge in selected_ring:
			selection = cmds.polySelect(obj_name, edgeLoop=edge, asSelectString=True, add=True)
			center = self.get_selection_center(selection)
			loop_centers.append(center)
		return loop_centers

	def get_selection_center(self, selection):
		bbox = cmds.exactWorldBoundingBox(selection)

		center_x = (bbox[0] + bbox[3]) / 2
		center_y = (bbox[1] + bbox[4]) / 2
		center_z = (bbox[2] + bbox[5]) / 2

		center = (center_x, center_y, center_z)
		return center

	def create_joints(self, number=7, name="spline", radius=0.4):
		if not self.temp_curve: return
		gap = 1/(number-1)
		joint_positions = [t*gap for t in range(number)]
		cmds.select(clear=True)

		if self.existing_joints:
			cmds.delete(self.existing_joints)

		self.existing_joints = []
		for i, joint_pos in enumerate(joint_positions):
			point = cmds.pointOnCurve(self.temp_curve, pr=joint_pos, turnOnPercentage=True, top=True)
			new_joint = cmds.joint(p=point, name=f"{name}_jnt{i}")
			self.existing_joints.append(new_joint)
			cmds.setAttr(f"{new_joint}.radius", radius)


		#TODO: orientation stuff
		#TODO: handle last joint orientation
		# cmds.joint("chain_0_JNT", edit=True, oj='xyz', secondaryAxisOrient='yup', ch=True, zso=True)

		# TODO: delete curve cmds.delete(tmp_curve) //make it hidden?



# def init():
# 	try:
# 		print("test")
# 		generate_joints()
# 	except MayaScriptCriticalWarning as e:
# 		cmds.warning(e)
# 	except MayaScriptCriticalError as e:
# 		cmds.error(e)
	


