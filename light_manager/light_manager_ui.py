from Qt import QtWidgets, QtCore, QtGui
import Qt
import pymel.core as pm
from  functools import partial
import logging
from maya import OpenMayaUI as omui

DOCK_NAME = 'LightManagerDock'

try: 
    if "PySide" in Qt.__binding__: #PySide, PySide2, PySide6
        shiboken = __import__(Qt.__binding__.lower().replace("pyside", "shiboken"))
        wrapInstance = shiboken.wrapInstance
except ImportError:
    wrapInstance = None

logging.basicConfig()
logger = logging.getLogger('LightManager')
logger.setLevel(logging.DEBUG)
logger.debug(Qt.__binding__)


def getMayaMainWindow():
	if not wrapInstance: return None
	win = omui.MQtUtil_mainWindow()
	ptr = wrapInstance(int(win), QtWidgets.QMainWindow)
	return ptr

def getMayaDock():
	ctrl = pm.workspaceControl(DOCK_NAME, dockToMainWindow=('right', 1), label="Light Manager")
	qt_ctrl = omui.MQtUtil_findControl(ctrl)
	ptr = wrapInstance(int(qt_ctrl), QtWidgets.QWidget)
	return ptr

def deleteMayaDock():
	if pm.workspaceControl(DOCK_NAME, query=True, exists=True):
		pm.deleteUI(DOCK_NAME)


class LightManagerUI(QtWidgets.QDialog):

	LIGHT_TYEPS = {
		"Point Light": pm.pointLight,
		"Spot Light": pm.spotLight,
		"Directional Light": pm.directionalLight,
		"Area Light": partial(pm.shadingNode, 'areaLight', asLight=True),
		"Volume Light": partial(pm.shadingNode, 'volumeLight', asLight=True)
	}


	def __init__(self, dock=True):

		parent = getMayaMainWindow()
		super().__init__(parent=parent)

		if not parent:
			logger.debug("Could not bind to maya main window!")
			self.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint)

		self.setWindowTitle("Light Manager")
		self.resize(400, 500)
		self.setFixedWidth(400)
		self.build()
		self.populate()

	def build(self):
		main_layout = QtWidgets.QGridLayout(self)

		self.light_select = QtWidgets.QComboBox()
		for light_type in sorted(self.LIGHT_TYEPS):
			self.light_select.addItem(light_type)
		main_layout.addWidget(self.light_select, 0, 0)

		create_button = QtWidgets.QPushButton("Create")
		create_button.clicked.connect(self.createLight)
		main_layout.addWidget(create_button, 0, 1)

		scroll_widget = QtWidgets.QWidget()
		scroll_widget.setSizePolicy(QtWidgets.QSizePolicy.Maximum, QtWidgets.QSizePolicy.Maximum)
		self.scroll_layout = QtWidgets.QVBoxLayout(scroll_widget)
		scroll_area = QtWidgets.QScrollArea()
		scroll_area.setWidgetResizable(True)
		scroll_area.setWidget(scroll_widget)
		main_layout.addWidget(scroll_area, 1, 0, 1, 2)

		refresh_button = QtWidgets.QPushButton("Refresh")
		refresh_button.clicked.connect(self.populate)
		main_layout.addWidget(refresh_button, 2, 1)

	def createLight(self):
		light_type = self.light_select.currentText()
		light_func = self.LIGHT_TYEPS[light_type]
		light = light_func()
		self.addLight(light)
	
	def addLight(self, light):
		light_widget = LightWidget(light)
		light_widget.onSolo.connect(self.handleSolo)
		self.scroll_layout.addWidget(light_widget)

	def populate(self):
		light_widgets = self.findChildren(LightWidget)
		for light_widget in light_widgets:
			light_widget.deleteWidget()
		
		scene_lights = pm.ls(type=["areaLight", "spotLight", "pointLight", "directionalLight", "volumeLight"])
		for light in scene_lights:
			self.addLight(light)

	def handleSolo(self, is_solo):
		light_widgets = self.findChildren(LightWidget)
		for light_widget in light_widgets:
			if light_widget == self.sender(): 
				light_widget.setLightVisibility(True)
				continue
			light_widget.setLightVisibility(not is_solo)
			light_widget.setSolo(False)
	


class LightWidget(QtWidgets.QWidget):

	onSolo = QtCore.Signal(bool)

	def __init__(self, light):
		super().__init__()
		self.setupLight(light)
		self.build()

	def build(self):
		light_layout = QtWidgets.QGridLayout(self)
		self.name_checkbox = QtWidgets.QCheckBox(self.light_name)
		self.name_checkbox.setChecked(self.light.getTransform().visibility.get())
		self.name_checkbox.toggled.connect(lambda val: self.light.getTransform().visibility.set(val))
		self.name_checkbox.setFixedWidth(100)
		light_layout.addWidget(self.name_checkbox, 0, 0)

		self.solo_button = QtWidgets.QPushButton("solo")
		self.solo_button.setCheckable(True)
		self.solo_button.toggled.connect(lambda val: self.onSolo.emit(val))
		light_layout.addWidget(self.solo_button, 0, 1)

		intensity_slider = QtWidgets.QSlider(QtCore.Qt.Horizontal)
		intensity_slider.setMinimum(1)
		intensity_slider.setMaximum(1000)
		intensity_slider.setValue(self.light.intensity.get())
		intensity_slider.valueChanged.connect(lambda val: self.light.intensity.set(val))
		light_layout.addWidget(intensity_slider, 0, 2)

		self.color_button = QtWidgets.QPushButton()
		self.color_button.setMaximumWidth(20)
		self.color_button.setMaximumHeight(20)
		self.color_button.clicked.connect(self.setColor)
		light_layout.addWidget(self.color_button, 0, 3)
		self.setButtonColor()

		self.delete_button = QtWidgets.QPushButton("X")
		self.delete_button.setMaximumWidth(20)
		self.delete_button.setMaximumHeight(20)
		self.delete_button.clicked.connect(self.deleteLight)
		light_layout.addWidget(self.delete_button, 0, 4)


	def setButtonColor(self, color=None):
		if not color: 
			color = self.light.color.get()
		
		r,g,b = [c*255 for c in color]
		self.color_button.setStyleSheet(f'background-color: rgba({r}, {g}, {b}, 1.0)')

	def deleteWidget(self):
		self.setParent(None)
		self.setVisible(False)
		self.deleteLater()

	def deleteLight(self):
		self.deleteWidget()
		pm.delete(self.light.getTransform())

	def setLightVisibility(self, isVisibile):
		self.name_checkbox.setChecked(isVisibile)

	def setColor(self):
		light_color = self.light.color.get()
		color = pm.colorEditor(rgbValue = light_color)
		r,g,b,a = [float(c) for c in color.split()]
		color = (r,g,b)
		self.light.color.set(color)
		self.setButtonColor(color)

	def setSolo(self, isSolo):
		self.solo_button.blockSignals(True)
		self.solo_button.setChecked(isSolo)
		self.solo_button.blockSignals(False)

	def setupLight(self, light):
		if isinstance(light, str):
			light = pm.PyNode(light)
		self.light = light
		self.light_name = str(self.light.getTransform())


def init():
	LightManagerUI().show()
