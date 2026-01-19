from maya import cmds
import os
import json
import pprint

# user_append_dir = 
STORAGE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "storage")
MAYA_FILES_PATH = os.path.join(STORAGE_PATH, "files")

print(STORAGE_PATH)

def initDirectory(directory):
	if not os.path.exists(directory):
		os.makedirs(directory)


class ControllerLibrary(dict):


	def _getStoragePath(self, file):
		return os.path.join(MAYA_FILES_PATH, file)
	
	def saveInfoFile(self, file_name, **data):
		info_file_path = self._getStoragePath(f"{file_name}.json") 
		maya_file_path = self._getStoragePath(f"{file_name}.ma")
		data['name']=file_name
		data['path']=maya_file_path
		
		pprint.pprint(data)

		with open(info_file_path, 'w') as file:
			json.dump(data, file, indent=4)
		
		self[file_name]=data

	def saveScreenshot(self, file_name):
		screenshot_path = self._getStoragePath(f"{file_name}.jpg")
		original_format = cmds.getAttr('defaultRenderGlobals.imageFormat')
		cmds.viewFit()
		cmds.setAttr('defaultRenderGlobals.imageFormat', 8)
		cmds.playblast(completeFilename=screenshot_path, forceOverwrite=True, format='image', width=200, height=200, percent=100, showOrnaments=False, startTime=1, endTime=1, viewer=False)
		cmds.setAttr('defaultRenderGlobals.imageFormat', original_format)
		return screenshot_path
		

	def saveMayaFile(self, file_name, screenshot=True, **data):
		initDirectory(MAYA_FILES_PATH)
		file_path = self._getStoragePath(f"{file_name}.ma")

		if cmds.ls(selection=True):
			cmds.file(file_path, force=True, type='mayaAscii', exportSelected=True)
		else:
			cmds.file(file_path, force=True, type='mayaAscii', exportAll=True)

		if screenshot:
			data['screenshot'] = self.saveScreenshot(file_name)

		self.saveInfoFile(file_name, **data)


	def findMayaFiles(self):
		self.clear()

		if not os.path.exists(MAYA_FILES_PATH):
			return
		
		files = os.listdir(MAYA_FILES_PATH)
		maya_files = [f for f in files if f.endswith('.ma')]

		for ma in maya_files:
			file_name, ext = os.path.splitext(ma)
			info_file = f"{file_name}.json"
			info_file_path = self._getStoragePath(info_file) 

			if info_file in files:
				with open(info_file_path, 'r') as file:
					self[file_name]=json.load(file)
			else:
				self.saveInfoFile(file_name)

		pprint.pprint(self)

	def loadMayaFile(self, file_name, use_namespace=False):
		self.findMayaFiles()
		file_data = self.get(file_name)

		if not file_data:
			cmds.warning(f"file {file_name}.ma not found!")
			return
		
		namespace = file_name if use_namespace else ":"

		cmds.file(file_data['path'], i=True, namespace=namespace, ignoreVersion=True, preserveReferences=True)
			