def __getattr__(name):
    if name == "MM3D_LAYOUT":
        from .format import MM3D_LAYOUT

        return MM3D_LAYOUT
    raise AttributeError(name)

__all__ = ("MM3D_LAYOUT",)
