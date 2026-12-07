# Firmware identities are excluded from branding

**Status:** policy + implemented behaviour (PLAN.md `VER-004`, finding `F-06`).
**Verified by:** `python3 agents/test_ver004_acpi_os.py` (extracted-code fixture;
see "Verification" below).

## What `_OS` is

`_OS` is an ACPI namespace object (ACPI Specification, §18.2.1) that holds a
string naming the operating system. Firmware — the DSDT/SSDT AML that ships
with the machine — reads it at boot and branches on the value, for example:

```asl
If (LEqual (_OS, "Microsoft Windows NT")) { /* NT-era device paths */ }
Else { /* legacy fallback paths */ }
```

In this tree the value comes from a single definition site:

- `base/busdrv/acpi/driver/nt/amlisupp.c` — `PSZ gpszOSName`, the one and only
  definition (declared `extern PCHAR gpszOSName;` in
  `base/busdrv/acpi/driver/amlinew/data.h`).
- `base/busdrv/acpi/driver/amlinew/amliapi.c` — `AMLIInitialize()` copies
  `gpszOSName` into the `\_OS` namespace object (`STRLEN` + `MEMCPY`).

## The bug (F-06)

The NEONT rebrand (PR #2) gated that definition on the display-branding macro:

```c
#if NEONT_BRANDING
PSZ gpszOSName = "NEONT";
#else
PSZ gpszOSName = "Microsoft Windows NT";
#endif
```

With branding on (the default), firmware saw `_OS == "NEONT"`, a string no
DSDT recognises. Machines therefore took legacy/fallback AML paths — or none —
instead of the NT 5.1 paths they take on a real Windows XP/2003 install. A
cosmetic change silently altered device behaviour.

## Policy

**Machine-readable identities never branch on display branding.** This covers
at least:

| Identity | Consumer | Task |
| --- | --- | --- |
| ACPI `_OS` string | Firmware AML (DSDT/SSDT) | `VER-004` (this document) |
| `OS` environment variable | `%OS%==Windows_NT` tests in scripts/installers | `VER-003` |
| Version resources / product strings | Installers, setup, version checks | `VER-005`, `VER-007` |

Display branding may appear only in user-visible strings (banners, dialog
text, product names shown to a person). Anything a machine parses — firmware,
scripts, installers, other software — must see the NT 5.1 compatibility value
in every build mode. The long-term direction is a single source of truth for
the product identity (`VER-007`); until then, each machine-readable identity
must be unconditional, as `_OS` now is.

Out of scope for this policy: `_OSI()` string matching
(`base/busdrv/acpi/driver/amlinew/type2op.c`, `OSInterface`) is a separate
finding (`F-28`, modern-OS strings) and is not changed by `VER-004`.

## Verification

The fixture test preprocesses the `gpszOSName` definition with
`NEONT_BRANDING=0`, `NEONT_BRANDING=1`, and unset, and asserts all three yield
the identical string `"Microsoft Windows NT"`, that no `"NEONT"` literal
remains in `amlisupp.c`, and that `\_OS` is still materialized from
`gpszOSName` in `amliapi.c`:

```sh
python3 agents/test_ver004_acpi_os.py
```

It is an extracted-code probe (same style as `agents/audit_reproduce.py`): it
does not build or boot the OS. A full build/boot check belongs to the Phase 0
build ledger (`BLD-002`/`BLD-003`) and the boot smoke test (`TST-003`).
