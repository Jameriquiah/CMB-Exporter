"""Shared CMB layout interface and game-layout routing."""

from dataclasses import dataclass

class UnsupportedCmbVersion(ValueError):
    pass


@dataclass(frozen=True)
class CmbLayout:
    version: int
    game: str
    has_qtrs: bool
    # Header: byte offset of every chunk pointer, and total header size.
    pointer_offsets: tuple
    header_size: int
    # Record sizes.
    bone_size: int
    material_size: int
    mesh_entry_size: int
    # VATR streams / SEPD vertex lists share one slot order.
    slots: tuple
    # SEPD flag bit values by name.
    flags: tuple
    vertex_list_constant: tuple[float, float, float, float]
    # Alignment of the texture data block inside the file.
    texture_data_alignment: int

    @property
    def vertex_list_count(self):
        return len(self.slots)

    def slot(self, name):
        return self.slots.index(name)

    def flag(self, name):
        return dict(self.flags)[name]

    def pointer_offset(self, name):
        return dict(self.pointer_offsets)[name]

    # SEPD: 36 bytes of header, then the vertex lists (28 bytes each), then the
    # bone dimension / auto-generation flags / PRMS offset table.
    @property
    def sepd_bone_dimension_offset(self):
        return 36 + self.vertex_list_count * 28

    @property
    def sepd_prms_offsets_start(self):
        return self.sepd_bone_dimension_offset + 4

    # VATR: 12 byte header, then one (size, offset) pair per stream.
    @property
    def vatr_data_start(self):
        return 12 + self.vertex_list_count * 8

    @property
    def material_stage_table_stride(self):
        return 40


from .oot3d import OOT3D_LAYOUT
from .mm3d import MM3D_LAYOUT


LAYOUTS_BY_VERSION = {
    OOT3D_LAYOUT.version: OOT3D_LAYOUT,
    MM3D_LAYOUT.version: MM3D_LAYOUT,
}

# Values for the "target game" export setting.
LAYOUTS_BY_GAME = {
    "OOT3D": OOT3D_LAYOUT,
    "MM3D": MM3D_LAYOUT,
}


def layout_for_version(version):
    layout = LAYOUTS_BY_VERSION.get(version)
    if layout is None:
        supported = ", ".join(f"{v:#x}" for v in sorted(LAYOUTS_BY_VERSION))
        raise UnsupportedCmbVersion(
            f"Unsupported CMB version: {version:#x} (supported: {supported})"
        )
    return layout
