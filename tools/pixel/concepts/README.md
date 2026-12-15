One file per batch: `batch_N.py`. Start it with

    import os, sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from build_concept import canvas, box, arrow, credit, icon, FONT, BIG, INK, GREY, FILL, EDGE

and end it with `BUILDERS = {"<deck>-pN": function, ...}`. Each function returns an art-scale
PIL image; build_concept.py scales it 3x and saves figs/readings/<id>.png.
