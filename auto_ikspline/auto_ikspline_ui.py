from auto_ikspline.auto_ikspline import AutoIKSpline
from window_manager import BaseWindow
from maya import cmds

class AutoIKSplineUI(BaseWindow):

	WINDOW_NAME = "Auto IKSpline"

	def __init__(self):
		super().__init__()
		self.auto_ikspline = AutoIKSpline()
		self.edge_set = False
		self.iksplin_joints = 7

	def build(self):
		super().build(400, 400)
		cmds.columnLayout(adjustableColumn=True)
		cmds.rowLayout(numberOfColumns=2, adjustableColumn=2)
    
		self.set_edge_text = cmds.text(label="No Edge Selected!")
		self.set_edge_button = cmds.button(label="Set Edge", command=self.handleSetEdge)

		cmds.setParent('..')

		cmds.text(label="Number of IK Spline joints")
		self.gear_slider = cmds.intSliderGrp(field=True,minValue=2, maxValue=50, value=self.iksplin_joints, step=1, dragCommand=self.updateIkSplineJoints)

		# cmds.button(label="Generate Gear", height=40, command=self.createGear)
		# cmds.text(label="Number of gears")
		# self.gear_slider = cmds.intSliderGrp(field=True,minValue=0, maxValue=50, value=self.gears, step=1, dragCommand=self.updateGears)
		# cmds.text(label="Length")
		# self.length_slider = cmds.floatSliderGrp(field=True, minValue=0, maxValue=10.0, value=self.length, step=0.1, dragCommand=self.updateLength)
		# cmds.button(label="Generate Gear", height=40, command=self.createGear)
	
	def updateIkSplineJoints(self, joints_count):
		self.auto_ikspline.create_joints(number=joints_count)

	def handleSetEdge(self, *args):
		if self.edge_set:
			self.edge_set = False
			self.auto_ikspline.clear_selection()
		else:		
			self.edge_set = self.auto_ikspline.init_selection()

		obj_name, edge_index = self.auto_ikspline.get_selection()
		cmds.button(self.set_edge_button, edit=True, label="Set Edge" if not self.edge_set else "Clear!")
		cmds.text(self.set_edge_text, edit=True, label="No Edge Selected!" if not self.edge_set else f"{obj_name} edge [{edge_index}]")
		


def init():
	window = AutoIKSplineUI()
	window.show()