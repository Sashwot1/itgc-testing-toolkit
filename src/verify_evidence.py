import hashlib
import json
from pathlib import Path

output_dir = Path("output")
manifest = json.loads((output_dir / "manifest.json").read_text())

all_ok = True
for name, recorded_hash in manifest["files"].items():
    current_hash = hashlib.sha256((output_dir / name).read_bytes()).hexdigest()
    if current_hash == recorded_hash:
        print(f"OK: {name} {current_hash}")
    else:
        print(f"Modified {name}")
        all_ok = False

print("\nAll evidence intact." if all_ok else "\nWarning: Evidence has been modified since it was hashed.")

