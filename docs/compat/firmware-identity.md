# Firmware identity compatibility

Firmware-facing operating-system identities are compatibility interfaces, not display branding.
ACPI firmware can evaluate AML against the predefined `\_OS` object during device discovery and
power-management decisions. The ACPI driver therefore always exposes the established string
`Microsoft Windows NT`, regardless of `NEONT_BRANDING`. Cosmetic branding belongs in user-visible
resources; it must not change values consumed by firmware, installers, drivers, or other
machine-readable interfaces.

The regression fixture at
[`documentation/tests/fixtures/acpi_os_identity.asl`](../../documentation/tests/fixtures/acpi_os_identity.asl)
compares `\_OS` with the compatibility string. The test evaluates the ACPI driver's
`gpszOSName` declaration with branding enabled and disabled and checks that the fixture comparison
succeeds in both modes. This is a source-level fixture regression test; it does not claim to compile
or execute AML in a firmware interpreter.
