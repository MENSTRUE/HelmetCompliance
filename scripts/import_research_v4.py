from pathlib import Path, PurePosixPath
from collections import Counter
from datetime import datetime, timezone
import hashlib
import tempfile
import zipfile
import shutil
import json
import csv
import sys
import re
import stat

ROOT = Path(sys.argv[1]).resolve()
ARCHIVE = Path(sys.argv[2]).resolve()
NOTEBOOK = Path(sys.argv[3]).resolve()

VERSION = "v4"

REPORTS = ROOT / "reports" / VERSION
MODELS = ROOT / "models" / VERSION
NOTEBOOKS = ROOT / "notebooks" / VERSION
PLOTS = ROOT / "assets" / "plots" / VERSION
EXAMPLES = ROOT / "assets" / "examples" / VERSION

for directory in [
    REPORTS, MODELS, NOTEBOOKS,
    PLOTS, EXAMPLES
]:
    directory.mkdir(parents=True, exist_ok=True)

inventory = []
skipped = []
collisions = []
model_files = []
manifest_checks = []

def log(message):
    print(message, flush=True)

def sha256(path):
    h = hashlib.sha256()

    with path.open("rb") as f:
        for block in iter(
            lambda: f.read(4 * 1024 * 1024), b""
        ):
            h.update(block)

    return h.hexdigest()

def save_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)

    temporary = path.with_suffix(
        path.suffix + ".tmp"
    )

    temporary.write_text(
        json.dumps(
            data,
            indent=2,
            ensure_ascii=False,
            default=str
        ),
        encoding="utf-8"
    )

    temporary.replace(path)

def safe_copy(source, destination, kind, origin):

    source = Path(source)
    destination = Path(destination)

    destination.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    source_hash = sha256(source)

    if destination.exists():

        current_hash = sha256(destination)

        if source_hash == current_hash:
            status = "EXISTING_IDENTICAL"

        else:
            original_destination = destination

            destination = destination.with_name(
                destination.stem
                + "__"
                + source_hash[:12]
                + destination.suffix
            )

            collisions.append({
                "original_destination":
                    str(original_destination.relative_to(ROOT)),
                "alternative":
                    str(destination.relative_to(ROOT)),
                "reason": "different_content"
            })

            if destination.exists():
                if sha256(destination) != source_hash:
                    raise RuntimeError(
                        f"Unresolved collision: {destination}"
                    )

                status = "EXISTING_IDENTICAL"
            else:
                shutil.copy2(source, destination)
                status = "COPIED_WITH_SUFFIX"

    else:
        shutil.copy2(source, destination)
        status = "COPIED"

    destination_hash = sha256(destination)

    if destination_hash != source_hash:
        raise RuntimeError(
            f"Checksum mismatch: {destination}"
        )

    row = {
        "kind": kind,
        "source": str(origin),
        "destination":
            destination.relative_to(ROOT).as_posix(),
        "bytes": destination.stat().st_size,
        "sha256": destination_hash,
        "status": status
    }

    inventory.append(row)

    log(
        f"[{status}] "
        f"{destination.relative_to(ROOT)}"
    )

    return destination

# ==========================================
# 01. SOURCE FILE AUDIT
# ==========================================

log("\n=== SOURCE FILE AUDIT ===")

source_record = {
    "project": "HelmetCompliance",
    "day": 51,
    "version": "V4",
    "imported_at": datetime.now(
        timezone.utc
    ).isoformat(),
    "archive": {
        "name": ARCHIVE.name,
        "bytes": ARCHIVE.stat().st_size,
        "sha256": sha256(ARCHIVE)
    },
    "notebook": {
        "name": NOTEBOOK.name,
        "bytes": NOTEBOOK.stat().st_size,
        "sha256": sha256(NOTEBOOK)
    },
    "kaggle_notebook":
        "https://www.kaggle.com/code/wafabila/helmetcompliance",
    "kaggle_dataset":
        "https://www.kaggle.com/datasets/wafabila/day-51-dataset",
    "github":
        "https://github.com/MENSTRUE/HelmetCompliance"
}

save_json(
    REPORTS / "import_source_registry.json",
    source_record
)

# ==========================================
# 02. NOTEBOOK INTEGRITY
# ==========================================

log("\n=== NOTEBOOK VALIDATION ===")

notebook_data = json.loads(
    NOTEBOOK.read_text(encoding="utf-8-sig")
)

if "cells" not in notebook_data:
    raise RuntimeError("Invalid notebook structure")

code_cells = [
    c for c in notebook_data["cells"]
    if c.get("cell_type") == "code"
]

executed_cells = [
    c for c in code_cells
    if c.get("execution_count") is not None
]

error_outputs = [
    {
        "cell": i,
        "ename": output.get("ename"),
        "evalue": output.get("evalue")
    }
    for i, cell in enumerate(notebook_data["cells"])
    for output in cell.get("outputs", [])
    if output.get("output_type") == "error"
]

notebook_audit = {
    "nbformat": notebook_data.get("nbformat"),
    "total_cells": len(notebook_data["cells"]),
    "code_cells": len(code_cells),
    "executed_code_cells": len(executed_cells),
    "error_outputs": error_outputs,
    "contains_outputs": any(
        c.get("outputs") for c in code_cells
    )
}

save_json(
    REPORTS / "notebook_integrity.json",
    notebook_audit
)

log(json.dumps(notebook_audit, indent=2))

if not notebook_audit["contains_outputs"]:
    raise RuntimeError(
        "Notebook has no execution outputs. "
        "Download the executed Kaggle version."
    )

if error_outputs:
    log(
        "[WARNING] Notebook contains error outputs. "
        "Review notebook_integrity.json."
    )

safe_copy(
    NOTEBOOK,
    NOTEBOOKS / "helmetcompliance_v4_executed.ipynb",
    "executed_notebook",
    NOTEBOOK.name
)

# ==========================================
# 03. ZIP INTEGRITY AND SAFE EXTRACTION
# ==========================================

with tempfile.TemporaryDirectory(
    prefix="helmet_day51_v4_"
) as temp:

    EXTRACTED = Path(temp)

    log("\n=== ZIP INTEGRITY TEST ===")

    with zipfile.ZipFile(ARCHIVE, "r") as z:

        members = z.infolist()

        names = set()

        for item in members:

            name = item.filename.replace("\\", "/")
            path = PurePosixPath(name)

            if (
                path.is_absolute()
                or ".." in path.parts
                or ":" in name
            ):
                raise RuntimeError(
                    f"Unsafe ZIP path: {name}"
                )

            mode = item.external_attr >> 16

            if stat.S_ISLNK(mode):
                raise RuntimeError(
                    f"ZIP symlink rejected: {name}"
                )

            key = name.rstrip("/").casefold()

            if key in names:
                raise RuntimeError(
                    f"Duplicate ZIP path: {name}"
                )

            names.add(key)

        total_size = sum(
            item.file_size for item in members
        )

        if total_size > 5 * 1024**3:
            raise RuntimeError(
                "Unexpected uncompressed archive size."
            )

        if shutil.disk_usage(EXTRACTED).free < (
            total_size * 2 + 512 * 1024**2
        ):
            raise RuntimeError(
                "Insufficient disk space."
            )

        bad_file = z.testzip()

        if bad_file is not None:
            raise RuntimeError(
                f"CRC FAILED: {bad_file}"
            )

        log("[PASS] ZIP CRC integrity")

        archive_inventory = [
            {
                "path": item.filename,
                "bytes": item.file_size,
                "compressed_bytes": item.compress_size,
                "crc32": f"{item.CRC:08x}"
            }
            for item in members
            if not item.is_dir()
        ]

        save_json(
            REPORTS / "archive_inventory.json",
            archive_inventory
        )

        z.extractall(EXTRACTED)

    files = sorted(
        p for p in EXTRACTED.rglob("*")
        if p.is_file()
    )

    log(f"Extracted files: {len(files):,}")

    log("\n=== EXTRACTED FILE INVENTORY ===")

    for p in files:
        log(
            f"{p.relative_to(EXTRACTED)} | "
            f"{p.stat().st_size:,} bytes"
        )

    # ==========================================
    # 04. ORIGINAL MANIFEST CHECK
    # ==========================================

    log("\n=== ORIGINAL MANIFEST CHECK ===")

    manifests = [
        p for p in files
        if p.name == "artifact_manifest.json"
    ]

    for manifest in manifests:

        try:
            data = json.loads(
                manifest.read_text(
                    encoding="utf-8-sig"
                )
            )

            if isinstance(data, list):
                entries = data
            elif isinstance(data, dict):
                entries = data.get(
                    "files",
                    data.get("artifacts", [])
                )
            else:
                entries = []

            if not isinstance(entries, list):
                entries = []

            for item in entries:

                if not isinstance(item, dict):
                    continue

                path = item.get(
                    "path",
                    item.get("file")
                )

                expected = item.get("sha256")

                if not path or not expected:
                    continue

                name = str(path).replace("\\", "/")

                matches = [
                    f for f in files
                    if (
                        f.relative_to(EXTRACTED).as_posix()
                        == name
                        or name.endswith(
                            "/" + f.relative_to(
                                EXTRACTED
                            ).as_posix()
                        )
                    )
                ]

                if len(matches) != 1:
                    status = "UNRESOLVED_PATH"
                else:
                    actual = sha256(matches[0])

                    status = (
                        "PASS"
                        if actual.lower()
                        == str(expected).lower()
                        else "HASH_MISMATCH"
                    )

                manifest_checks.append({
                    "path": path,
                    "expected_sha256": expected,
                    "status": status
                })

        except Exception as exc:

            manifest_checks.append({
                "manifest": manifest.name,
                "status": "PARSE_ERROR",
                "error": str(exc)
            })

    save_json(
        REPORTS / "original_manifest_verification.json",
        manifest_checks
    )

    mismatches = [
        x for x in manifest_checks
        if x.get("status") == "HASH_MISMATCH"
    ]

    if mismatches:
        raise RuntimeError(
            "Original manifest checksum mismatch."
        )

    log(
        "Manifest check: "
        + str(
            dict(
                Counter(
                    x["status"]
                    for x in manifest_checks
                )
            )
        )
    )

    if not manifest_checks:
        log(
            "[WARNING] No supported manifest "
            "checksum entries found."
        )

    # ==========================================
    # 05. DISTRIBUTE ARTIFACTS
    # ==========================================

    log("\n=== ORGANIZE RESEARCH ARTIFACTS ===")

    image_extensions = {
        ".png", ".jpg", ".jpeg",
        ".webp", ".svg", ".pdf"
    }

    report_extensions = {
        ".json", ".csv", ".yaml", ".yml",
        ".txt", ".md", ".parquet", ".xlsx",
        ".log"
    }

    model_extensions = {
        ".pt", ".pth", ".onnx",
        ".engine", ".safetensors"
    }

    for source in files:

        relative = source.relative_to(EXTRACTED)
        lower = relative.as_posix().lower()
        suffix = source.suffix.lower()

        # Preserve nested paths to prevent collisions.

        if suffix in model_extensions:

            destination = safe_copy(
                source,
                MODELS / "original" / relative,
                "model",
                relative.as_posix()
            )

            model_files.append({
                "name": source.name,
                "original_path": relative.as_posix(),
                "local_path":
                    destination.relative_to(ROOT).as_posix(),
                "bytes": destination.stat().st_size,
                "sha256": sha256(destination)
            })

        elif suffix == ".ipynb":

            safe_copy(
                source,
                NOTEBOOKS / "archive" / relative,
                "notebook",
                relative.as_posix()
            )

        elif suffix in image_extensions:

            # Raw prepared dataset images are excluded.
            if any(
                p.lower() in {
                    "prepared", "datasets", "dataset"
                }
                for p in relative.parts[:-1]
            ):
                skipped.append({
                    "path": relative.as_posix(),
                    "reason": "raw_dataset_image"
                })
                continue

            is_example = any(
                token in lower
                for token in [
                    "preview",
                    "sample",
                    "pred",
                    "train_batch",
                    "val_batch",
                    "test_batch",
                    "ground_truth",
                    "labels.jpg",
                    "labels.png",
                    "example"
                ]
            )

            target = EXAMPLES if is_example else PLOTS

            safe_copy(
                source,
                target / relative,
                "example" if is_example else "plot",
                relative.as_posix()
            )

        elif suffix in report_extensions:

            if (
                "prepared" in relative.parts
                and "labels" in relative.parts
                and suffix == ".txt"
            ):
                skipped.append({
                    "path": relative.as_posix(),
                    "reason": "raw_training_label"
                })
                continue

            safe_copy(
                source,
                REPORTS / "original" / relative,
                "research_report",
                relative.as_posix()
            )

        else:

            skipped.append({
                "path": relative.as_posix(),
                "reason": "unsupported_or_unclassified"
            })

    # ==========================================
    # 06. IDENTIFY CHAMPION CHECKPOINT
    # ==========================================

    log("\n=== MODEL CHECKPOINT DISCOVERY ===")

    save_json(
        REPORTS / "model_inventory.json",
        model_files
    )

    for item in model_files:
        log(
            f"{item['original_path']} | "
            f"{item['bytes']:,} bytes"
        )

    pt_candidates = [
        x for x in model_files
        if x["name"].lower()
        in {"champion_best.pt", "best.pt"}
    ]

    explicit_champions = [
        x for x in pt_candidates
        if x["name"].lower() == "champion_best.pt"
    ]

    baseline_best = [
        x for x in pt_candidates
        if (
            "baseline_yolo11n"
            in x["original_path"].lower()
        )
    ]

    selection = (
        explicit_champions
        or baseline_best
        or pt_candidates
    )

    unique = {
        x["sha256"]: x
        for x in selection
    }

    canonical = {}

    if len(unique) == 1:

        selected = next(iter(unique.values()))

        champion = safe_copy(
            ROOT / selected["local_path"],
            MODELS / "champion_best.pt",
            "serving_checkpoint_candidate",
            selected["original_path"]
        )

        canonical["pytorch"] = {
            "path":
                champion.relative_to(ROOT).as_posix(),
            "sha256": sha256(champion),
            "selection":
                "unique eligible best checkpoint",
            "runtime_verified": False
        }

    else:

        log(
            "[WARNING] Champion checkpoint is "
            "missing or ambiguous."
        )

    onnx_candidates = [
        x for x in model_files
        if x["name"].lower().endswith(".onnx")
    ]

    unique_onnx = {
        x["sha256"]: x
        for x in onnx_candidates
    }

    if len(unique_onnx) == 1:

        selected = next(
            iter(unique_onnx.values())
        )

        exported = safe_copy(
            ROOT / selected["local_path"],
            MODELS / "champion.onnx",
            "onnx_candidate",
            selected["original_path"]
        )

        canonical["onnx"] = {
            "path":
                exported.relative_to(ROOT).as_posix(),
            "sha256": sha256(exported),
            "runtime_verified": False,
            "pytorch_parity_verified": False
        }

    elif len(unique_onnx) > 1:
        log("[WARNING] Multiple distinct ONNX models.")

    save_json(
        REPORTS / "checkpoint_selection.json",
        canonical
    )

# ==========================================
# 07. ORIGINAL DATASET PROVENANCE
# ==========================================

sources = [
    {
        "name":
            "Helmet and Number Plate Detection for Motorbike Safety",
        "version": 3,
        "role": "V4 training source D",
        "url":
            "https://universe.roboflow.com/helmet-and-number-plate-detection-project/helmet-and-number-plate-detection-for-motorbike-safety-iityz/dataset/3"
    },
    {
        "name":
            "Helmet and No Helmet Rider Detection",
        "version": 1,
        "role": "Discovered, not pooled in V4",
        "url":
            "https://universe.roboflow.com/heenas-workspace/helmet-and-no-helmet-rider-detection-a8ath/dataset/1"
    },
    {
        "name": "Motorcycle Riders and Helmets",
        "version": 15,
        "role": "Discovered, not pooled in V4",
        "url":
            "https://universe.roboflow.com/mapua-ljzew/motorcycle-riders-and-helmets/dataset/15"
    },
    {
        "name": "Motorcycle Riders",
        "version": 1,
        "role": "Discovered, not pooled in V4",
        "url":
            "https://universe.roboflow.com/object-detection-bf2ne/motorcycle-riders/dataset/1"
    }
]

save_json(
    REPORTS / "dataset_provenance.json",
    {
        "sources": sources,
        "provenance_status":
            "URLs recorded from previous source discovery",
        "external_url_verification": False,
        "license_verification": False,
        "annotation_semantics_human_verified": False,
        "working_dataset":
            "https://www.kaggle.com/datasets/wafabila/day-51-dataset"
    }
)

# ==========================================
# 08. IMPORT REPORTS
# ==========================================

log("\n=== FINAL IMPORT REPORT ===")

with (
    REPORTS / "import_inventory.csv"
).open(
    "w",
    encoding="utf-8-sig",
    newline=""
) as f:

    fields = [
        "kind",
        "source",
        "destination",
        "bytes",
        "sha256",
        "status"
    ]

    writer = csv.DictWriter(
        f,
        fieldnames=fields
    )

    writer.writeheader()
    writer.writerows(inventory)

save_json(
    REPORTS / "import_inventory.json",
    inventory
)

save_json(
    REPORTS / "import_skipped_files.json",
    skipped
)

save_json(
    REPORTS / "import_collisions.json",
    collisions
)

summary = {
    "project": "HelmetCompliance",
    "version": "V4",
    "archive_crc": "PASS",
    "notebook_json": "PASS",
    "notebook_contains_outputs":
        notebook_audit["contains_outputs"],
    "notebook_error_outputs":
        len(error_outputs),
    "original_manifest_checks":
        dict(
            Counter(
                x["status"]
                for x in manifest_checks
            )
        ),
    "imported_artifact_entries": len(inventory),
    "imported_bytes": sum(
        x["bytes"] for x in inventory
    ),
    "artifact_types":
        dict(Counter(x["kind"] for x in inventory)),
    "skipped_files": len(skipped),
    "filename_collisions": len(collisions),
    "canonical_models": canonical,
    "original_downloads_preserved": True,
    "dataset_retraining_performed": False,
    "local_model_inference_verified": False,
    "backend_implemented": False,
    "frontend_implemented": False
}

save_json(
    REPORTS / "import_summary.json",
    summary
)

log(json.dumps(summary, indent=2))

log("\n============================================")
log("DAY 51 - ARTIFACT IMPORT COMPLETE")
log("NEXT: VERIFY ACTUAL MODEL INFERENCE")
log("============================================")

if "pytorch" not in canonical:
    log(
        "[REVIEW REQUIRED] "
        "Canonical checkpoint not selected."
    )