import bpy, os
bpy.ops.preferences.addon_install(filepath=os.path.expanduser("~/ai3d/blender_mcp_addon.py"), overwrite=True)
bpy.ops.preferences.addon_enable(module="blender_mcp_addon")
p = bpy.context.preferences.addons["blender_mcp_addon"].preferences
p.use_polyhaven = True
print("telemetry_consent", getattr(p, "telemetry_consent", None))
bpy.ops.wm.save_userpref()
