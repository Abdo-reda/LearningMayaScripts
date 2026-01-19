from maya import cmds

class BaseWindow:
	WINDOW_NAME = "BaseWindow"

	def __init__(self):
		self.window = None

	def build(self, width = 200, height=100):
		self.window = cmds.window(self.WINDOW_NAME, widthHeight=(width, height))

	def reset(self, *args):
		pass

	def show(self):
		if cmds.window(self.WINDOW_NAME, query=True, exists=True):
			self.window = self.WINDOW_NAME
		if not self.window:
			self.build()
		cmds.showWindow(self.window)

	def close(self):
		if self.window:
			cmds.deleteUI(self.window, window=True)


