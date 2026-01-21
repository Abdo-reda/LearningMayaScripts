import pprint
from maya import cmds
from mesh_library.mesh_library import MeshLibrary
from Qt import QtWidgets, QtCore, QtGui

class MeshLibraryUI(QtWidgets.QDialog):


	def __init__(self):
		super().__init__()
		self.library = MeshLibrary()
		self.setWindowTitle("Mesh Library")
		self.setWindowFlags(QtCore.Qt.WindowStaysOnTopHint)
		self.build()
		self.populate()

	def build(self):
		main_layout = QtWidgets.QVBoxLayout(self)

		save_widget = QtWidgets.QWidget()
		save_layout = QtWidgets.QHBoxLayout(save_widget)
		main_layout.addWidget(save_widget)

		self.save_name_field = QtWidgets.QLineEdit()
		save_layout.addWidget(self.save_name_field)

		save_button = QtWidgets.QPushButton('Save')
		save_button.clicked.connect(self.save)
		save_layout.addWidget(save_button)

		size = 64
		buffer = 12
		self.list_widget = QtWidgets.QListWidget()
		self.list_widget.setViewMode(QtWidgets.QListWidget.IconMode)
		self.list_widget.setIconSize(QtCore.QSize(size, size))
		self.list_widget.setResizeMode(QtWidgets.QListWidget.Adjust)
		self.list_widget.setGridSize(QtCore.QSize(size+buffer, size+buffer))
		main_layout.addWidget(self.list_widget)

		footer_widget = QtWidgets.QWidget()
		footer_layout = QtWidgets.QHBoxLayout(footer_widget)
		main_layout.addWidget(footer_widget)

		import_button = QtWidgets.QPushButton('Import')
		import_button.clicked.connect(self.load)
		footer_layout.addWidget(import_button)

		delete_button = QtWidgets.QPushButton('Delete')
		delete_button.clicked.connect(self.delete)
		footer_layout.addWidget(delete_button)

		refresh_button = QtWidgets.QPushButton('Refresh')
		refresh_button.clicked.connect(self.populate)
		footer_layout.addWidget(refresh_button)

		close_button = QtWidgets.QPushButton('Close')
		close_button.clicked.connect(self.close)
		footer_layout.addWidget(close_button)

	def load(self):
		current_item = self.list_widget.currentItem()
		if not current_item:
			return
		name = current_item.text()
		self.library.loadMayaFile(name)

	
	def delete(self):
		current_item = self.list_widget.currentItem()
		if not current_item:
			return
		name = current_item.text()
		self.library.deleteMayaFile(name)
		self.populate()

	def save(self):
		name = self.save_name_field.text()
		if not name.strip():
			cmds.warning("Name can't be empty")
			return
		
		self.library.saveMayaFile(name)
		self.populate()
		self.save_name_field.setText('')
		
	def populate(self):
		self.library.findMayaFiles()
		self.list_widget.clear()
		for name, data in self.library.items():
			item = QtWidgets.QListWidgetItem(name)
			self.list_widget.addItem(item)

			screenshot = data.get('screenshot')
			if screenshot:
				icon = QtGui.QIcon(screenshot)
				item.setIcon(icon)

			item.setToolTip(pprint.pformat(data))


def init():
	window = MeshLibraryUI()
	window.show()
	return window
