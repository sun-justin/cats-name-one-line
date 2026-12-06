import os

LINE = "Biscuit \u2014 because every morning he kneads the sofa like he's proving dough, then marches off with the toast crusts still in his teeth."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
