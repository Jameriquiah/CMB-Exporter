import re


BLENDER_NUMERIC_SUFFIX_PATTERN = re.compile(r"\.\d{3}$")

HUMAN_MESH_GROUP_VISIBILITY_IDS = {
    "Bottle": (0,),
    "FPSBow": (1,),
    "Bow": (2,),
    "HerosShieldB": (3,),
    "MirrorShieldB": (4,),
    "KokiriSheath": (5, 13),
    "KokiriSwordB": (5,),
    "RazorSheath": (6, 15),
    "RazorSwordB": (6,),
    "GildedSheath": (7, 17),
    "GildedSwordB": (7,),
    "FPSHookshot": (8,),
    "Hookshot": (9,),
    "HerosShieldA": (10,),
    "MirrorShieldA": (11,),
    "ShieldHand": (10, 11),
    "KokiriSwordA": (12,),
    "RazorSwordA": (14,),
    "GildedSwordA": (16,),
    "GreatFairySword": (18,),
    "SwordHand": (12, 14, 16, 18),
    "FPSArmL": (19,),
    "FistL": (20,),
    "HandL": (21,),
    "FistR": (22,),
    "HandR": (23,),
    "BottleLid": (24,),
    "Ocarina": (25,),
    "BowString": (26,),
    "DekuStick": (27,),
    "Body": (28,),
    "BodyInside": (29,),
    "FaceLowPoly": (30,),
    "HairLowPoly": (31,),
    "Hair": (32,),
    "Head": (33,),
}


def _base_mesh_group_name(name):
    return BLENDER_NUMERIC_SUFFIX_PATTERN.sub("", name).split("_", 1)[0]


def human_mesh_group_visibility_rules(name):
    visibility_ids = HUMAN_MESH_GROUP_VISIBILITY_IDS.get(_base_mesh_group_name(name))
    if visibility_ids is None:
        return None
    return tuple((visibility_id, (0.0, 0.0, 0.0)) for visibility_id in visibility_ids)


def human_mesh_group_names():
    return tuple(sorted(HUMAN_MESH_GROUP_VISIBILITY_IDS))
