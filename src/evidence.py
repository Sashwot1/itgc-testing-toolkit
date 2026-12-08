import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

output_dir = Path("output")

manifest = {
    "generated_at": datetime.now(timezone.utc).isoformat(),
    "algorithm": "SHA-256",
    "files": {}
}

for file in sorted(output_dir.glob("*.csv")):
    file_hash = hashlib.sha256(file.read_bytes()).hexdigest()
    manifest["files"][file.name] = file_hash
    print(f"{file.name} {file_hash}")

(output_dir / "manifest.json").write_text(json.dumps(manifest, indent=2))
print("\nManifest saved to output/manifest.json")

