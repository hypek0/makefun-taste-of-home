import os

os.umask(0o022)

line = "Mum's nasi goreng: let the kecap hit the bare hot wok for 10 seconds until it smokes, then toss the rice through — she calls it burning it; for 20 years we've called it home."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)

entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as entry_file:
    entry_file.write(line + "\n")

os.chmod(entry_path, 0o644)
