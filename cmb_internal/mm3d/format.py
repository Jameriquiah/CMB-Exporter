from ..cmb_layout import CmbLayout
from .constants import CMB_VERSION


MM3D_LAYOUT = CmbLayout(
    version=CMB_VERSION,
    game="MM3D",
    has_qtrs=True,
    pointer_offsets=(
        ("skl", 0x24),
        ("qtrs", 0x28),
        ("mats", 0x2C),
        ("tex", 0x30),
        ("sklm", 0x34),
        ("luts", 0x38),
        ("vatr", 0x3C),
        ("indices", 0x40),
        ("textures", 0x44),
    ),
    header_size=0x4C,
    bone_size=44,
    material_size=0x16C,
    mesh_entry_size=12,
    slots=(
        "position",
        "normal",
        "tangent",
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
        ("tangent", 0x04),
        ("color", 0x08),
        ("uv0", 0x10),
        ("uv1", 0x20),
        ("uv2", 0x40),
        ("bone_indices", 0x80),
        ("bone_weights", 0x100),
    ),
    vertex_list_constant=(0.0, 0.0, 0.0, 0.0),
    texture_data_alignment=0x80,
)
