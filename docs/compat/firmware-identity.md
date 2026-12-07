# Firmware Identity Compatibility Policy

**Status:** Active policy (`VER-004` / finding `F-06`)
**Applies to:** ACPI driver (`base/busdrv/acpi/`), HALs, and boot/firmware interfaces

## Rule

**Firmware-visible OS identity strings are part of the OS/firmware ABI contract
and MUST be excluded from cosmetic display branding (`NEONT_BRANDING`).**

Display branding (product banners, dialog captions, user-facing labels, and
descriptive version strings) may switch on `NEONT_BRANDING`. Identifiers read by
platform firmware or AML tables must remain stable compatibility strings
regardless of whether `NEONT_BRANDING` is unset, `0`, or `1`.

## ACPI `\_OS` (`gpszOSName`)

- **Definition:** `PSZ gpszOSName = "Microsoft Windows NT";` in
  `base/busdrv/acpi/driver/nt/amlisupp.c` (declared `extern PCHAR gpszOSName;`
  in `base/busdrv/acpi/driver/amlinew/data.h:95`).
- **Namespace registration:** `AMLIInitialize` in
  `base/busdrv/acpi/driver/amlinew/amliapi.c:166-184` creates the root namespace
  object `\_OS` (`_OS_`) with type `OBJTYPE_STRDATA`, length
  `STRLEN(gpszOSName) + 1` (21 bytes including the terminating NUL), and raw
  data `"Microsoft Windows NT\0"`.
- **Required value:** `"Microsoft Windows NT"` unconditionally in all build
  modes.

### Why `\_OS` must not be rebranded

Real-world ACPI DSDT and SSDT tables inspect `\_OS` during boot and device
initialization to select interrupt routing, power-state transitions, thermal
behaviour, and chipset workarounds intended for the Windows NT kernel family.
Because NT 5.1's `amlinew` interpreter implements ACPI 1.0b integer-only
`LEqual` (`LogOp2` validates `"II"` in
`base/busdrv/acpi/driver/amlinew/type2op.c`), NT/2000/XP-era firmware typically
performs a strict byte-for-byte string comparison (e.g., copying `\_OS` and
`"Microsoft Windows NT"` into buffers via an `MCTH` helper).

Changing `gpszOSName` to `"NEONT"` causes every such check to take a non-NT
branch — altering hardware initialization relative to a standard NT 5.1 system
without changing any underlying kernel capability. Even newer generations of
Windows kept `\_OS` fixed at `"Microsoft Windows NT"` for backward compatibility
and introduced `\_OSI` for fine-grained feature/version negotiation.

## ACPI `\_OSI` (`OSInterface`)

- **Implementation:** `OSInterface` in
  `base/busdrv/acpi/driver/amlinew/type2op.c:1504-1577`.
- **Policy:** `\_OSI` queries are likewise a firmware compatibility interface
  and must never be gated on or renamed by `NEONT_BRANDING`.
- **Baseline:** Currently responds to `"Windows 2000"`, `"Windows 2001"`, and
  `"Windows 2001 SP1"`. Expanding `\_OSI` to advertise newer Windows strings is
  tracked separately as finding `F-28` in `PLAN.md` and requires matching ACPI
  interpreter behaviour rather than a branding change.

## Scope boundary: display branding vs. compatibility identities

| Category | Examples | Controlled by `NEONT_BRANDING`? |
| --- | --- | --- |
| Firmware identities | ACPI `\_OS`, ACPI `\_OSI` | **No** — always compatibility strings |
| Machine-consumed OS tokens | `%OS%` environment variable (`VER-003`) | **No** — see `VER-003` / `VER-008` |
| User-facing display strings | UI titles, banners, descriptive labels | **Yes** — consolidated under `VER-007` |

## Verification

Run the regression fixture suite from the repository root:

```sh
python3 tools/tests/acpi_os/test_acpi_os.py
```

The suite compiles the verbatim `base/busdrv/acpi/driver/nt/amlisupp.c` source
with `gcc` (using a minimal stub `pch.h`) across default (unset),
`NEONT_BRANDING=0`, and `NEONT_BRANDING=1` modes, runs the exact `\_OS`
namespace-object initialization block from
`base/busdrv/acpi/driver/amlinew/amliapi.c`, and evaluates the ACPI 1.0b AML
fixture corresponding to `tools/tests/acpi_os/fixtures/os_identity.asl` (plus
`iasl` compilation when `iasl` is available on `PATH`).

**Limitation:** On a Linux host there is no Windows Razzle / `cl.exe` toolchain
to link `acpi.sys` or boot a real machine/hypervisor DSDT; full driver build and
boot-time DSDT verification remain gated on a Windows build host (`ENV-001` /
`TST-040`).
