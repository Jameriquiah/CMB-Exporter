from ..cmb_layout import CmbLayout
from .constants import CMB_VERSION


OOT3D_LAYOUT = CmbLayout(
    version=CMB_VERSION,
    game="OOT3D",
    has_qtrs=False,
    pointer_offsets=(
        ("skl", 0x24),
        ("mats", 0x28),
        ("tex", 0x2C),
        ("sklm", 0x30),
        ("luts", 0x34),
        ("vatr", 0x38),
        ("indices", 0x3C),
        ("textures", 0x40),
    ),
    header_size=0x44,
    bone_size=40,
    material_size=0x15C,
    mesh_entry_size=4,
    slots=(
        "position",
        "normal",
        "color",
        "uv0",
        "uv1",
        "uv2",
        "bone_indices",
        "bone_weights",
    ),
    flags=(
        ("position", 0x01),
        ("normal", 0x02),
        ("tangent", 0x00),
        ("color", 0x04),
        ("uv0", 0x08),
        ("uv1", 0x10),
        ("uv2", 0x20),
        ("bone_indices", 0x40),
        ("bone_weights", 0x80),
    ),
    vertex_list_constant=(0.0, 0.0, 0.0, 1.0),
    texture_data_alignment=4,
)
