import pygfxdawn


MAX_TEXTURE_SIZE = 1024
MAX_TEXTURE_SIZE_3D = 128


def pytest_sessionstart(session):
    # Requesting these limits for the device has no effect: as WebGPU specifies,
    # Dawn never gives a device lower limits than the defaults (8192 and 2048).
    # So that small data is tiled too, change what the device reports instead.
    limits = pygfxdawn.renderers.wgpu.get_shared().device.limits
    limits["max-texture-dimension-2d"] = MAX_TEXTURE_SIZE
    limits["max-texture-dimension-3d"] = MAX_TEXTURE_SIZE_3D
