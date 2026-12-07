"""Regression checks for VER-003: OS is a platform indicator, not product branding."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


class Ver003Tests(unittest.TestCase):
    def test_smss_writes_windows_os_and_separate_brand(self):
        source = (ROOT / "base/subsys/sm/server/sminit.c").read_text(encoding="latin-1")
        start = source.index('RtlInitUnicodeString( &ValueName, L"OS" );')
        section = source[start:source.index('RtlInitUnicodeString( &ValueName, L"PROCESSOR_ARCHITECTURE" );', start)]
        self.assertIn('REG_SZ,\n                                L"Windows_NT"', section)
        self.assertIn('L"NEONT_BRAND"', section)
        self.assertNotIn('L"NEONT"', section)

    def test_windows_batch_consumers_keep_platform_check(self):
        pl2bat = (ROOT / "tools/x86/perl/bin/pl2bat.bat").read_text(encoding="latin-1")
        prop = (ROOT / "inetcore/outlookexpress/prop.bat").read_text(encoding="latin-1")
        self.assertIn('if "%OS%" == "Windows_NT" goto WinNT', pl2bat)
        self.assertIn('if not "%OS%"=="Windows_NT" goto e_badplt', prop)


if __name__ == "__main__":
    unittest.main()
