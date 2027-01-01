import numpy as np
import pygfxdawn
from pygfxdawn.resources import Buffer, Texture

_HIGHLIGHT_UNIFORM_FIELDS = dict(highlight_alpha="f4")

_IMAGE_HIGHLIGHT_UNIFORM_FIELDS = dict(
    highlight_alpha="f4",
    fpl_n_visible="u4",  # 0 = visibility disabled; >0 = number of visible rows/cols
    fpl_vis_axis_y="u4",  # 1 = rows (y-axis), 0 = cols (x-axis)
)


class HighlightableLineMaterial(pygfxdawn.LineMaterial):
    uniform_type = dict(
        pygfxdawn.LineMaterial.uniform_type, **_HIGHLIGHT_UNIFORM_FIELDS
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._highlight_ids_buffer = Buffer(np.zeros(1, dtype=np.uint32))
        self._highlight_lut_buffer = Buffer(np.zeros((1, 4), dtype=np.float32))
        self.uniform_buffer.data["highlight_alpha"] = 1.0
        self.uniform_buffer.update_range()


class HighlightableLineThinMaterial(pygfxdawn.LineThinMaterial):
    uniform_type = dict(
        pygfxdawn.LineThinMaterial.uniform_type, **_HIGHLIGHT_UNIFORM_FIELDS
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._highlight_ids_buffer = Buffer(np.zeros(1, dtype=np.uint32))
        self._highlight_lut_buffer = Buffer(np.zeros((1, 4), dtype=np.float32))
        self.uniform_buffer.data["highlight_alpha"] = 1.0
        self.uniform_buffer.update_range()


class HighlightablePointsMaterial(pygfxdawn.PointsMaterial):
    uniform_type = dict(
        pygfxdawn.PointsMaterial.uniform_type, **_HIGHLIGHT_UNIFORM_FIELDS
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._highlight_ids_buffer = Buffer(np.zeros(1, dtype=np.uint32))
        self._highlight_lut_buffer = Buffer(np.zeros((1, 4), dtype=np.float32))
        self.uniform_buffer.data["highlight_alpha"] = 1.0
        self.uniform_buffer.update_range()


class HighlightablePointsMarkerMaterial(pygfxdawn.PointsMarkerMaterial):
    uniform_type = dict(
        pygfxdawn.PointsMarkerMaterial.uniform_type, **_HIGHLIGHT_UNIFORM_FIELDS
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._highlight_ids_buffer = Buffer(np.zeros(1, dtype=np.uint32))
        self._highlight_lut_buffer = Buffer(np.zeros((1, 4), dtype=np.float32))
        self.uniform_buffer.data["highlight_alpha"] = 1.0
        self.uniform_buffer.update_range()


class HighlightablePointsSpriteMaterial(pygfxdawn.PointsSpriteMaterial):
    uniform_type = dict(
        pygfxdawn.PointsSpriteMaterial.uniform_type, **_HIGHLIGHT_UNIFORM_FIELDS
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._highlight_ids_buffer = Buffer(np.zeros(1, dtype=np.uint32))
        self._highlight_lut_buffer = Buffer(np.zeros((1, 4), dtype=np.float32))
        self.uniform_buffer.data["highlight_alpha"] = 1.0
        self.uniform_buffer.update_range()


class HighlightablePointsGaussianBlobMaterial(pygfxdawn.PointsGaussianBlobMaterial):
    uniform_type = dict(
        pygfxdawn.PointsGaussianBlobMaterial.uniform_type, **_HIGHLIGHT_UNIFORM_FIELDS
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._highlight_ids_buffer = Buffer(np.zeros(1, dtype=np.uint32))
        self._highlight_lut_buffer = Buffer(np.zeros((1, 4), dtype=np.float32))
        self.uniform_buffer.data["highlight_alpha"] = 1.0
        self.uniform_buffer.update_range()


class HighlightableImageMaterial(pygfxdawn.ImageBasicMaterial):
    uniform_type = dict(
        pygfxdawn.ImageBasicMaterial.uniform_type, **_IMAGE_HIGHLIGHT_UNIFORM_FIELDS
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Store through _store so the PropTracker detects replacement and re-calls get_bindings().
        self._store.highlight_mask_texture = Texture(
            np.zeros((1, 1), dtype=np.uint16), dim=2
        )
        self._highlight_lut_buffer = Buffer(np.zeros((1, 4), dtype=np.float32))
        self._vis_lut_buffer = Buffer(np.zeros(65535, dtype=np.uint32))
        self.uniform_buffer.data["highlight_alpha"] = 1.0
        self.uniform_buffer.data["fpl_n_visible"] = np.uint32(0)
        self.uniform_buffer.data["fpl_vis_axis_y"] = np.uint32(1)
        self.uniform_buffer.update_range()

    @property
    def _highlight_mask_texture(self):
        return self._store.highlight_mask_texture

    @_highlight_mask_texture.setter
    def _highlight_mask_texture(self, texture):
        self._store.highlight_mask_texture = texture
