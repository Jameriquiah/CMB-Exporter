import zlib

from .constants import QTRS_MAGIC
from .materials import MATERIAL_TAIL_SIZE


DEFAULT_STENCIL = bytes.fromhex("0000ff00" "0000" "001e" "001e" "001e")
def name_hash(name):
    return zlib.crc32(name.encode("utf-8", errors="replace")) & 0xFFFFFFFF


def material_tail(material):
    tail = material.mm3d_tail
    if tail is not None and len(tail) == MATERIAL_TAIL_SIZE:
        return tail
    return DEFAULT_STENCIL + name_hash(material.name).to_bytes(4, "little")


def write_qtrs_chunk(writer, model):
    writer.align(4)
    start = writer.offset
    writer.write_magic(QTRS_MAGIC)
    size_offset = writer.reserve_u32()
    writer.write_u32(1)
    writer.write_u32(0)
    writer.write_u32(0)
    positions = [vertex.position for vertex in model.vertices]
    mins = tuple(min(position[axis] for position in positions) for axis in range(3))
    maxs = tuple(max(position[axis] for position in positions) for axis in range(3))
    writer.write_vector3(mins)
    writer.write_vector3(maxs)
    writer.write_s32(-1)
    writer.write_s32(-1)
    writer.write_u32(0)
    writer.patch_u32(size_offset, 0x34)
    return start


def patch_material_chunk_size(writer, size_offset, material_count):
    writer.patch_u32(size_offset, 12 + material_count * 0x190)


def patch_mesh_chunk_size(writer, size_offset, mesh_count):
    writer.patch_u32(size_offset, 16 + mesh_count * 4)


def write_mesh_entry_tail(writer, mesh_hash):
    writer.write_u32(mesh_hash)
    writer.write_u32(mesh_hash)
