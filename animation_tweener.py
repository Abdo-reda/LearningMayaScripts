from maya import cmds
from window_manager import BaseWindow

class TweenWindow(BaseWindow):

	WINDOW_NAME = "Tweener"

	def build(self):
		super().build()
		column = cmds.columnLayout()
		cmds.text(label="Tween Amount")
		row = cmds.rowLayout(numberOfColumns=2)
		self.slider = cmds.floatSlider(min=0, max=100, value=50, step=1, changeCommand=tween)
		cmds.button(label="Reset", command=self.reset)

	def reset(self, *args):
		cmds.floatSlider(self.slider, edit=True, value=50)


def tween(percentage, attrs=[]):
	selection = cmds.ls(selection=True)
	if len(selection) == 0: 
		print("no object is selected!")
		return
	obj = selection[0]
	current_frame = cmds.currentTime(query=True)

	if not attrs: attrs = cmds.listAttr(obj, keyable=True)


	for attr in attrs:
		attr_name = f"{obj}.{attr}"
		key_frames = cmds.keyframe(attr_name, query=True)
		if not key_frames:
			continue

		prev_key_frames = [f for f in key_frames if f < current_frame]
		later_key_frames = [f for f in key_frames if f > current_frame]

		if not prev_key_frames or not later_key_frames:
			continue

		prev_frame = max(prev_key_frames) if prev_key_frames else None
		next_frame = min(later_key_frames) if later_key_frames else None

		prev_value = cmds.getAttr(attr_name, time=prev_frame)
		next_value = cmds.getAttr(attr_name, time=next_frame)

		diff = next_value - prev_value
		weighted_diff = (diff * percentage) / 100.0
		current_value = prev_value + weighted_diff

		#this creates a keyframe... please non :(
		cmds.setKeyFrame(attr_name, time=current_frame, value=current_value)

