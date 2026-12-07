import bpy, sys
src, dst, size = sys.argv[-3], sys.argv[-2], int(sys.argv[-1])
im = bpy.data.images.load(src)
im.scale(size, size)
s = bpy.context.scene.render.image_settings
s.file_format = 'JPEG'; s.quality = 90; s.color_mode = 'RGB'
im.save_render(dst)
