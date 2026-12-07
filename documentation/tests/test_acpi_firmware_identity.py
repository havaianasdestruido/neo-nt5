"""Regression coverage for the firmware-visible ACPI _OS identity."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "base/busdrv/acpi/driver/nt/amlisupp.c"
FIXTURE = Path(__file__).parent / "fixtures/acpi_os_identity.asl"
EXPECTED_IDENTITY = "Microsoft Windows NT"


def preprocess_identity_region(source: str, branding: int) -> str:
    """Evaluate the small preprocessor subset used around gpszOSName."""
    start = source.index('#include "pch.h"')
    end = source.index("#ifdef ALLOC_PRAGMA", start)
    region = source[start:end].splitlines()
    macros = {"NEONT_BRANDING": branding}
    active = True
    stack = []
    output = []

    for line in region:
        directive = re.match(r"\s*#\s*(\w+)(?:\s+(.*?))?\s*$", line)
        if not directive:
            if active:
                output.append(line)
            continue

        command, argument = directive.group(1), directive.group(2) or ""
        argument = argument.strip()
        if command in ("if", "ifdef", "ifndef"):
            if command == "ifdef":
                condition = argument in macros
            elif command == "ifndef":
                condition = argument not in macros
            else:
                condition = bool(macros.get(argument, 0))
            stack.append((active, condition, False))
            active = active and condition
        elif command == "else":
            parent_active, condition, saw_else = stack[-1]
            if saw_else:
                raise AssertionError("duplicate #else around ACPI _OS identity")
            stack[-1] = (parent_active, condition, True)
            active = parent_active and not condition
        elif command == "endif":
            parent_active, _, _ = stack.pop()
            active = parent_active
        elif command == "define" and active:
            name, _, value = argument.partition(" ")
            macros[name] = int(value or "1", 0)
        elif command == "include":
            continue
        elif active:
            raise AssertionError(f"unsupported preprocessor directive: #{command}")

    if stack:
        raise AssertionError("unterminated preprocessor conditional in identity region")
    return "\n".join(output)


class AcpiFirmwareIdentityTests(unittest.TestCase):
    def test_aml_fixture_matches_os_in_both_branding_modes(self):
        source = SOURCE.read_text(encoding="utf-8")
        fixture = FIXTURE.read_text(encoding="utf-8")
        comparison = re.search(
            r'If\s*\(\\_OS\s*==\s*"([^"]+)"\)', fixture, re.IGNORECASE
        )
        self.assertIsNotNone(comparison, "fixture must compare the predefined ACPI \\_OS")
        fixture_identity = comparison.group(1)
        self.assertEqual(EXPECTED_IDENTITY, fixture_identity)

        for branding in (0, 1):
            with self.subTest(NEONT_BRANDING=branding):
                compiled_region = preprocess_identity_region(source, branding)
                declaration = re.search(
                    r'\bPSZ\s+gpszOSName\s*=\s*"([^"]+)"\s*;', compiled_region
                )
                self.assertIsNotNone(
                    declaration,
                    "gpszOSName must be defined for every branding configuration",
                )
                os_identity = declaration.group(1)
                self.assertEqual(EXPECTED_IDENTITY, os_identity)
                self.assertEqual(
                    1,
                    int(os_identity == fixture_identity),
                    "AML _OS comparison must take the true branch",
                )


if __name__ == "__main__":
    unittest.main()
