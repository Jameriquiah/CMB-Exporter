def bone_metadata(reader, offset):
    return reader.u8(offset + 1), reader.u32(offset + 40)


def mesh_hash(reader, offset):
    return reader.u32(offset + 4)


def store_bone_metadata(data_bone, flags, hash_value):
    data_bone["cmb_hash"] = hash_value if hash_value < 0x80000000 else hash_value - 0x100000000
    data_bone["cmb_flags"] = flags


def store_mesh_metadata(obj, hash_value):
    obj["cmb_mesh_hash"] = hash_value if hash_value < 0x80000000 else hash_value - 0x100000000
