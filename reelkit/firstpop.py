"""Show the first item of each strip overlay together with its box (no empty box while waiting for the first pop)."""
def first_with_box(overlays):
    for o in overlays:
        parts = o["js"].split(";")
        if len(parts) > 3:  # 2 box statements + pops
            del parts[2]
        o["js"] = ";".join(parts)
    return overlays
