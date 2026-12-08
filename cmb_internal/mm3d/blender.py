def _stored_u32(value):
    return None if value is None else int(value) & 0xFFFFFFFF


def bone_metadata_from_blender(bone):
    return _stored_u32(bone.get("cmb_hash")), _stored_u32(bone.get("cmb_flags"))


def mesh_hash_from_blender(obj, visibility_rule_count):
    if visibility_rule_count != 1:
        return None
    return _stored_u32(obj.get("cmb_mesh_hash"))
