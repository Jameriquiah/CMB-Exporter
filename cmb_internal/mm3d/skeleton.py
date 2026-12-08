from .writer import name_hash


def write_bone_prefix(writer, bone_index, bone):
    flags = bone.cmb_flags
    if flags is None:
        flags = 0x00 if bone.parent_index < 0 else 0x10
    writer.write_u8(bone_index & 0xFF)
    writer.write_u8(flags & 0xFF)


def write_bone_suffix(writer, bone):
    bone_hash = bone.cmb_hash if bone.cmb_hash is not None else name_hash(bone.name)
    writer.write_u32(bone_hash & 0xFFFFFFFF)
