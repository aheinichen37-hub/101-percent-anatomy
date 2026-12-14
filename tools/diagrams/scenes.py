"""All diagram scenes by name."""
import importlib

SCENES = {}
for name in ("scenes_a", "scenes_b", "scenes_c"):
    try:
        mod = importlib.import_module("diagrams." + name)
    except ModuleNotFoundError as e:
        if e.name != "diagrams." + name:
            raise
        continue
    for k, v in vars(mod).items():
        if callable(v) and not k.startswith("_") and getattr(v, "__module__", "") == mod.__name__:
            SCENES[k] = v
