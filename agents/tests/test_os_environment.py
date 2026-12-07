"""Regression checks for the SMSS OS/branding environment contract.

These source-level checks run on hosts that cannot build or boot this NT tree.
They guard the producer and its checked-in batch-script consumers; they do not
replace a Windows integration test.
"""

from __future__ import annotations

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]
SMSS_SOURCE = ROOT / "base/subsys/sm/server/sminit.c"


class OsEnvironmentContractTests(unittest.TestCase):
    def test_build_brand_only_changes_neont_brand_not_os(self) -> None:
        source = SMSS_SOURCE.read_text(encoding="utf-8", errors="replace")
        start = source.index("// Keep the OS environment variable as a stable platform discriminator.")
        end = source.index("    if (!NT_SUCCESS( Status ))", start)
        block = source[start:end]

        # Exercise the source's two build-time fallback branches and verify that
        # both flow through the same, unconditional OS assignment.
        self.assertRegex(
            block,
            re.compile(
                r"#if\s+NEONT_BRANDING\s+ValueData\s*=\s*L\"NEONT\";"
                r"\s*#else\s+ValueData\s*=\s*L\"Windows_NT\";\s*#endif",
                re.S,
            ),
        )
        self.assertRegex(block, r'RtlInitUnicodeString\(\s*&ValueName,\s*L"NEONT_BRAND"\s*\)')
        self.assertRegex(
            block,
            re.compile(
                r'ValueData\s*=\s*L"Windows_NT";\s*'
                r'RtlInitUnicodeString\(\s*&ValueName,\s*L"OS"\s*\);',
                re.S,
            ),
        )

    def test_os_gated_batch_scripts_expect_the_stable_nt_token(self) -> None:
        scripts = set((ROOT / "tools").rglob("*.bat"))
        scripts.update((ROOT / "tools").rglob("*.cmd"))
        scripts.update(ROOT.rglob("prop.bat"))
        consumer_lines: list[tuple[Path, int, str]] = []

        for path in sorted(scripts):
            text = path.read_text(encoding="utf-8", errors="replace")
            for number, line in enumerate(text.splitlines(), 1):
                if re.search(r"%OS%", line, re.IGNORECASE):
                    consumer_lines.append((path, number, line))
                    self.assertRegex(
                        line,
                        re.compile(r"Windows_NT", re.IGNORECASE),
                        f"Unexpected OS environment use at {path.relative_to(ROOT)}:{number}",
                    )

        relative_consumers = {path.relative_to(ROOT).as_posix() for path, _, _ in consumer_lines}
        self.assertIn("tools/x86/perl/bin/pl2bat.bat", relative_consumers)
        self.assertIn("inetcore/outlookexpress/prop.bat", relative_consumers)


if __name__ == "__main__":
    unittest.main()
