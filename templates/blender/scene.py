# Din Blender 科普影片模板：在 Blender 的 Scripting 執行
# 只建場景和旋轉動畫，不連外、不讀帳號
import bpy, math

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()

# 產品方塊（換成你的模型）
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1))
obj = bpy.context.active_object
obj.scale = (1, 0.4, 1.5)

# 燈光
bpy.ops.object.light_add(type='AREA', location=(3, -3, 5))
bpy.context.active_object.data.energy = 800

# 相機
bpy.ops.object.camera_add(location=(0, -8, 2))
cam = bpy.context.active_object
cam.rotation_euler = (math.radians(80), 0, 0)
bpy.context.scene.camera = cam

# 旋轉動畫 1-150 格（30fps 約 5 秒）
obj.rotation_euler = (0, 0, 0)
obj.keyframe_insert(data_path="rotation_euler", frame=1)
obj.rotation_euler = (0, 0, math.radians(360))
obj.keyframe_insert(data_path="rotation_euler", frame=150)

scene = bpy.context.scene
scene.frame_start, scene.frame_end = 1, 150
scene.render.resolution_x, scene.render.resolution_y = 1080, 1920
scene.render.fps = 30
print("Din 模板場景完成，改物件和文字後再渲染")
