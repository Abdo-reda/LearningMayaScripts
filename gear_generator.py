from maya import cmds
from window_manager import BaseWindow

class GearWindow(BaseWindow):

	WINDOW_NAME = "Gear Generator"

	def __init__(self):
		super().__init__()
		self.gear = None
		self.gears = 5
		self.length = 0.4

	def build(self):
		super().build(200, 200)
		column = cmds.columnLayout(adjustableColumn=True)
		cmds.text(label="Number of gears")
		self.gear_slider = cmds.intSliderGrp(field=True,minValue=0, maxValue=50, value=self.gears, step=1, dragCommand=self.updateGears)
		cmds.text(label="Length")
		self.length_slider = cmds.floatSliderGrp(field=True, minValue=0, maxValue=10.0, value=self.length, step=0.1, dragCommand=self.updateLength)
		cmds.button(label="Generate Gear", height=40, command=self.createGear)

	def createGear(self, *args):
		self.gear = Gear()
		self.gear.generate(self.gears, self.length)

	def updateGears(self, gears):
		self.gears = gears
		if self.gear:
			self.gear.update(self.gears, self.length)
	
	def updateLength(self, length):
		self.length = length
		if self.gear:
			self.gear.update(self.gears, self.length)

	
	


class Gear():
	"""
	The Gear class allows you to create and update gear objects.
	"""

	def __init__(self):
		self.transform = None
		self.shape = None
		self.extrude_node = None

	def generate(self, gears = 5, length = 0.4):
		"""
		This function will create a gear with the given parameters
		
		:param gears: number of gears
		:param length: length of the extuded gears

		:return: Gear instance
		"""
		print(f"Generating Gear with {gears} gears and a length of {length}")
		
		if gears <= 1:
			gears = 0

		subdivisions = gears * 2
		self.transform, self.shape = cmds.polyPipe(subdivisionsAxis=subdivisions)
		side_faces = range(subdivisions*2, subdivisions*3, 2)
		side_faces_names = [f"{self.transform}.f[{i}]" for i in side_faces]
		# do I need to select them?
		# cmds.select(clear=True)

		# for face in side_faces:
			# cmds.select("{}.f[{}]".format(gear_transform, face), add=True)

		self.extrude_node = cmds.polyExtrudeFacet(side_faces_names, localTranslateZ=length)[0]

		cmds.select(self.transform)
		return self

	def update(self, gears = 5, length = 0.4):
		"""
		This function will update an existing gear with the given paremeters
		
		:param gears: number of gears
		:param length: length of the extruded gears

		:return: Gear instance
		"""
		if self.extrude_node is None: return
		
		if gears <= 1:
			gears = 0

		subdivisions = gears * 2
		cmds.polyPipe(self.shape, edit=True, subdivisionsAxis=subdivisions)
		side_faces = range(subdivisions*2, subdivisions*3, 2)
		side_faces_names = [f"f[{i}]" for i in side_faces]

		cmds.setAttr(f"{self.extrude_node}.inputComponents", len(side_faces_names), *side_faces_names, type="componentList")
		cmds.setAttr(f"{self.extrude_node}.localTranslateZ", length)
		return self


def spawn_window():
	window = GearWindow()
	window.show()

spawn_window()