MATERIAL_TAIL_PROPERTY = "cmb_mm3d_tail"
MATERIAL_TAIL_SIZE = 16


def store_imported_tail(material, tail):
    material[MATERIAL_TAIL_PROPERTY] = tail.hex()


def tail_from_blender(material):
    tail_hex = material.get(MATERIAL_TAIL_PROPERTY)
    if not isinstance(tail_hex, str):
        return None
    try:
        tail = bytes.fromhex(tail_hex)
    except ValueError:
        return None
    return tail if len(tail) == MATERIAL_TAIL_SIZE else None
