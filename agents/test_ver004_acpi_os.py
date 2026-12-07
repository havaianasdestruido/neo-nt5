#!/usr/bin/env python3
"""VER-004 / F-06 fixture: ACPI _OS must stay "Microsoft Windows NT" in both build modes.

The ACPI _OS string is firmware-visible: DSDT/SSDT AML branches on it
(e.g. If (_OS == "Microsoft Windows NT")). Branding it as "NEONT" when
NEONT_BRANDING=1 changes device behaviour versus real NT 5.1 hardware.

This is an extracted-code probe in the style of agents/audit_reproduce.py:
it does NOT build or boot the OS. It verifies, from the checked-in sources:

  1. base/busdrv/acpi/driver/nt/amlisupp.c defines gpszOSName exactly once,
     initialized to "Microsoft Windows NT".
  2. No "NEONT" string literal remains in amlisupp.c.
  3. Preprocessing the gpszOSName definition with NEONT_BRANDING=0, =1 and
     unset (gcc -E) yields identical output containing
     "Microsoft Windows NT" and no "NEONT".
  4. base/busdrv/acpi/driver/amlinew/amliapi.c still materializes the _OS
     namespace object from gpszOSName (STRLEN + MEMCPY).
  5. base/busdrv/acpi/driver/amlinew/data.h declares extern PCHAR gpszOSName
     (single definition site across the ACPI tree).

Run from anywhere with Python 3 (and gcc for check 3):
    python3 agents/test_ver004_acpi_os.py
Exit 0 = all checks pass; exit 1 = any check fails.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AMLISUPP = ROOT / "base/busdrv/acpi/driver/nt/amlisupp.c"
AMLIAPI = ROOT / "base/busdrv/acpi/driver/amlinew/amliapi.c"
DATA_H = ROOT / "base/busdrv/acpi/driver/amlinew/data.h"
ACPI_TREE = ROOT / "base/busdrv/acpi"

EXPECTED_OS = "Microsoft Windows NT"
INIT_RE = re.compile(r'gpszOSName\s*=\s*"([^"]*)"')
EXTERN_RE = re.compile(r"extern\s+PCHAR\s+gpszOSName\s*;")

failures: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name}" + (f" -- {detail}" if detail else ""))
    if not ok:
        failures.append(name)


def extract_osname_block(source: str) -> str:
    """Return the source lines that define gpszOSName, including any
    surrounding preprocessor conditional, so gcc -E can evaluate both
    branding modes. Handles the pre-fix conditional form and the fixed
    unconditional form."""
    lines = source.splitlines()
    init_idx = [i for i, l in enumerate(lines) if re.search(r"gpszOSName\s*=", l)]
    if not init_idx:
        return ""
    first_init, last_init = init_idx[0], init_idx[-1]
    # Start: earliest NEONT_BRANDING / initializer line within 10 lines
    # above the first initializer (covers the pre-fix #ifndef/#if block).
    start = first_init
    for i in range(max(0, first_init - 10), first_init):
        if "NEONT_BRANDING" in lines[i]:
            start = min(start, i)
    # Include immediately preceding // comment lines (harmless for -E).
    while start > 0 and lines[start - 1].strip().startswith("//"):
        start -= 1
    # End: first #endif at/after the last initializer, else last_init.
    end = last_init
    for i in range(last_init + 1, min(len(lines), last_init + 6)):
        stripped = lines[i].strip()
        if stripped.startswith("#endif"):
            end = i
            break
        if stripped.startswith("#else"):
            continue
    return "\n".join(lines[start : end + 1])


def main() -> int:
    for path in (AMLISUPP, AMLIAPI, DATA_H):
        if not path.exists():
            print(f"FAIL: expected source file missing: {path.relative_to(ROOT)}")
            return 1

    source = AMLISUPP.read_text(encoding="utf-8", errors="replace")
    api_source = AMLIAPI.read_text(encoding="utf-8", errors="replace")
    data_source = DATA_H.read_text(encoding="utf-8", errors="replace")

    # 1. Single unconditional definition with the compatibility string.
    inits = INIT_RE.findall(source)
    check(
        "amlisupp.c defines gpszOSName exactly once",
        len(inits) == 1,
        f"found {len(inits)} initializer(s): {inits!r}",
    )
    check(
        "gpszOSName is the compatibility string",
        inits == [EXPECTED_OS],
        f"expected [{EXPECTED_OS!r}], got {inits!r}",
    )

    # 2. No branded string literal left in the file.
    check(
        'no "NEONT" string literal in amlisupp.c',
        '"NEONT"' not in source,
    )

    # 3. Both branding modes preprocess to the identical _OS string.
    block = extract_osname_block(source)
    check("extracted gpszOSName definition block", bool(block))
    if block and shutil.which("gcc"):
        stub = "typedef char *PSZ;\n" + block + "\n"
        outputs: dict[str, str] = {}
        with tempfile.TemporaryDirectory(prefix="ver004-") as tmp:
            src = Path(tmp) / "osname.c"
            src.write_text(stub, encoding="utf-8")
            for label, args in (
                ("NEONT_BRANDING=0", ["-DNEONT_BRANDING=0"]),
                ("NEONT_BRANDING=1", ["-DNEONT_BRANDING=1"]),
                ("NEONT_BRANDING unset", []),
            ):
                proc = subprocess.run(
                    ["gcc", "-E", "-P", "-x", "c", *args, str(src)],
                    text=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                )
                outputs[label] = proc.stdout.strip()
        for label, out in outputs.items():
            check(
                f"preprocess ({label}) yields compatibility string",
                EXPECTED_OS in out and '"NEONT"' not in out,
                f"output: {out!r}",
            )
        distinct = set(outputs.values())
        check(
            "_OS identical in both build modes",
            len(distinct) == 1,
            f"{len(distinct)} distinct preprocessed output(s)",
        )
    elif block:
        print("[SKIP] gcc not found; preprocess check skipped (static checks still apply)")

    # 4. Consumer: AMLIInitialize materializes _OS from gpszOSName.
    check(
        'amliapi.c creates the "_OS" object from gpszOSName',
        '"_OS"' in api_source
        and "STRLEN(gpszOSName)" in api_source
        and "MEMCPY(pns->ObjData.pbDataBuff, gpszOSName" in api_source,
    )

    # 5. Single definition site: one extern declaration, one initializer
    # across the whole ACPI tree.
    init_count = 0
    extern_count = 0
    for path in ACPI_TREE.rglob("*"):
        if path.suffix.lower() not in (".c", ".h", ".cpp", ".hpp", ".cxx", ".hxx"):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        init_count += len(re.findall(r"gpszOSName\s*=", text))
        extern_count += len(EXTERN_RE.findall(text))
    check(
        "single gpszOSName definition site in ACPI tree",
        init_count == 1 and extern_count == 1,
        f"initializers={init_count}, extern declarations={extern_count}",
    )
    check(
        "data.h declares extern PCHAR gpszOSName",
        bool(EXTERN_RE.search(data_source)),
    )

    print()
    if failures:
        print(f"VER-004 fixture: {len(failures)} check(s) FAILED")
        return 1
    print("VER-004 fixture: all checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
