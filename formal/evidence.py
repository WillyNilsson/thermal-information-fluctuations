#!/usr/bin/env python3
"""Reproduce and record the focused formal verification; standard library only.

Commands:
  evidence.py run [verification-directory]
  evidence.py audit audit-log
  evidence.py receipt verification-directory
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time

FORMAL = Path(__file__).resolve().parent
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_hashes() -> dict[str, str]:
    return {
        str(path.relative_to(FORMAL)): sha256(path)
        for path in sorted(FORMAL.rglob("*"))
        if path.is_file()
        and not ({".lake", "__pycache__"} & set(path.relative_to(FORMAL).parts))
    }


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def audit(log_path: Path) -> dict:
    expected = set(re.findall(r"^#print axioms\s+(\S+)\s*$",
                             (FORMAL / "Audit.lean").read_text(), re.M))
    if not expected:
        raise RuntimeError("Audit.lean contains no declared audit endpoints")
    text = log_path.read_text()
    found = {}
    for name, axioms in re.findall(r"'([^']+)' depends on axioms:\s*\[([^]]*)\]", text):
        if name in found:
            raise RuntimeError(f"Duplicate audit endpoint: {name}")
        dependencies = {x.strip() for x in axioms.split(",") if x.strip()}
        if unexpected := dependencies - ALLOWED_AXIOMS:
            raise RuntimeError(f"Unexpected axioms for {name}: {sorted(unexpected)}")
        found[name] = sorted(dependencies)
    for name in re.findall(r"'([^']+)' does not depend on any axioms", text):
        if name in found:
            raise RuntimeError(f"Duplicate audit endpoint: {name}")
        found[name] = []
    if set(found) != expected:
        raise RuntimeError(f"Audit endpoints mismatch: missing={sorted(expected-set(found))}, "
                           f"extra={sorted(set(found)-expected)}")
    return {"status": "pass", "endpoint_count": len(expected), "theorems": found}


def execution(directory: Path, phase: str, command: list[str]) -> dict:
    started = time.monotonic()
    print(f"Running {phase}: {' '.join(command)}", flush=True)
    with (directory / f"lean-{phase}.txt").open("w") as log:
        result = subprocess.run(command, cwd=FORMAL, text=True, stdout=log,
                                stderr=subprocess.STDOUT)
    record = {"command": " ".join(command), "exit_code": result.returncode,
              "seconds": round(time.monotonic()-started, 3)}
    write_json(directory / f"lean-{phase}-execution.json", record)
    if result.returncode:
        raise RuntimeError(f"{phase} failed; see lean-{phase}.txt")
    return record


def receipt(directory: Path) -> dict:
    for phase in ("build", "audit", "kernel"):
        execution_record = json.loads((directory / f"lean-{phase}-execution.json").read_text())
        if execution_record["exit_code"] != 0:
            raise RuntimeError(f"Cannot record passing evidence for failed {phase}")
    validated = audit(directory / "lean-audit.txt")
    write_json(directory / "lean-audit-validation.json", validated)
    manifest_path = FORMAL / "lake-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    mathlib = next(p for p in manifest["packages"] if p["name"] == "mathlib")
    mathlib_head = subprocess.run(
        ["git", "-C", str(FORMAL / ".lake/packages/mathlib"), "rev-parse", "HEAD"],
        check=True, capture_output=True, text=True).stdout.strip()
    if mathlib_head != mathlib["rev"]:
        raise RuntimeError("Installed Mathlib HEAD differs from the locked manifest")
    modules = ["FluctuationExtensions", "FluctuationExtensions/Scalar",
               "FluctuationExtensions/Tails", "FluctuationExtensions/ClassicalInteraction"]
    objects = {
        name: sha256(FORMAL / ".lake/build/lib/lean" / f"{name}.olean")
        for name in modules
    }
    result = {
        "status": "pass",
        "lean_toolchain": (FORMAL / "lean-toolchain").read_text().strip(),
        "lean_version": (directory / "lean-version.txt").read_text().strip(),
        "mathlib_revision": mathlib_head,
        "lake_manifest_sha256": sha256(manifest_path),
        "audited_endpoint_count": validated["endpoint_count"],
        "sources_sha256": source_hashes(),
        "compiled_modules_sha256": objects,
        "executions": {
            phase: json.loads((directory / f"lean-{phase}-execution.json").read_text())
            for phase in ("build", "audit", "kernel")
        },
        "logs_sha256": {
            f"lean-{phase}.txt": sha256(directory / f"lean-{phase}.txt")
            for phase in ("build", "audit", "kernel", "version")
        },
        "kernel_scope": "Root module and imports replayed from an empty environment by the same Lean kernel; not an independently implemented verifier.",
        "formal_scope": "Finite scalar and tail inequalities; actual finite positive joint-table cross-ratio, moment and variance bounds; actual normalized classical Gibbs interaction bounds. Quantum interaction theorems, canonical BMV transfer, optimality limits and infinite-system extensions remain written.",
    }
    write_json(directory / "formal-receipt.json", result)
    return result


def run(directory: Path) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    initial = source_hashes()
    execution(directory, "version", ["lean", "--version"])
    imports = sorted({match for path in FORMAL.rglob("*.lean")
                      if ".lake" not in path.relative_to(FORMAL).parts
                      for match in re.findall(r"^import (Mathlib\.\S+)\s*$", path.read_text(), re.M)})
    execution(directory, "cache", ["lake", "exe", "cache", "get", *imports])
    execution(directory, "build", ["lake", "build"])
    execution(directory, "audit", ["lake", "env", "lean", "-DwarningAsError=true", "Audit.lean"])
    write_json(directory / "lean-audit-validation.json", audit(directory / "lean-audit.txt"))
    execution(directory, "kernel", ["lake", "env", "leanchecker", "--fresh", "FluctuationExtensions"])
    if source_hashes() != initial:
        raise RuntimeError("Formal sources changed during verification")
    print(json.dumps(receipt(directory), indent=2, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    action = sys.argv[1]
    if action == "audit" and len(sys.argv) == 3:
        print(json.dumps(audit(Path(sys.argv[2])), indent=2, sort_keys=True))
    elif action == "receipt" and len(sys.argv) == 3:
        print(json.dumps(receipt(Path(sys.argv[2])), indent=2, sort_keys=True))
    elif action == "run" and len(sys.argv) <= 3:
        run(Path(sys.argv[2]).resolve() if len(sys.argv) == 3 else FORMAL.parent / "verification")
    else:
        raise SystemExit(__doc__)
