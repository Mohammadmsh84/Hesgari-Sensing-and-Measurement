from pathlib import Path
import json, gzip, hashlib
folder = Path(__file__).resolve().parent
manifest = json.loads((folder / "waveform.json").read_text())
parts = sorted(folder.glob(manifest["filename"] + ".gz.part*"))
assert len(parts) == manifest["parts"], "Missing waveform parts"
data = gzip.decompress(b"".join(p.read_bytes() for p in parts))
assert len(data) == manifest["size"], "Unexpected waveform size"
assert hashlib.sha256(data).hexdigest() == manifest["sha256"], "Checksum mismatch"
target = folder.parent / manifest["filename"]
target.write_bytes(data)
print("Restored", target.name)
