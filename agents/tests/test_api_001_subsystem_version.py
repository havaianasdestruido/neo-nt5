#!/usr/bin/env python3
"""Regression test for PLAN.md `API-001` (finding F-31).

Finding F-31: `BasepIsImageVersionOk` in `base/win32/client/process.c` rejected
every image whose PE subsystem version was greater than 5.1, which turned any
modern binary into an unconditional `ERROR_BAD_EXE_FORMAT` at
`CreateProcess` time.

This test does **not** build or run NEONT. It extracts the exact source text of
the three decision routines from `process.c`:

    BasepIsSubsystemVersionAtMost
    BasepIsImageSubsystemVersionStrict
    BasepIsImageVersionOk

and compiles them on the host (gcc) behind small stubs for the five NT
primitives they use (`USER_SHARED_DATA`, `UNICODE_STRING`,
`LdrQueryImageFileExecutionOptions`, `ARGUMENT_PRESENT`, `BOOL`). The extracted
text is never rewritten, so a regression in the real source fails this test.

Run (from the repository root, Python 3.11+ with gcc on PATH):

    python3 -m unittest discover -s agents/tests
    # or directly
    python3 agents/tests/test_api_001_subsystem_version.py
"""

from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROCESS_C = ROOT / "base" / "win32" / "client" / "process.c"

FUNCTIONS = (
    "BasepIsSubsystemVersionAtMost",
    "BasepIsImageSubsystemVersionStrict",
    "BasepIsImageVersionOk",
)

# The NT 5.1 identity the tests pretend the machine has. Mirrors NT 5.1 so the
# strict policy path is exercised against the same numbers the OS reports.
HOST_MAJOR = 5
HOST_MINOR = 1

PREAMBLE = f"""
#include <stdio.h>
#include <string.h>
#include <wchar.h>
#include <stdlib.h>

typedef int             BOOL;
typedef unsigned int    ULONG;   /* 4 bytes, as on Windows (LLP64) */
typedef int             NTSTATUS;
typedef unsigned short  USHORT;
typedef wchar_t         WCHAR;
typedef wchar_t        *PWSTR;

#define HOST_MAJOR {HOST_MAJOR}
#define HOST_MINOR {HOST_MINOR}

#ifndef TRUE
#define TRUE  1
#define FALSE 0
#endif

/* SAL annotations used by the production signatures. */
#define IN
#define OUT
#define OPTIONAL

#define ARGUMENT_PRESENT(x) ((x) != NULL)
#define NT_SUCCESS(status)  ((status) >= 0)
#define REG_DWORD           4

typedef struct _UNICODE_STRING {{
    USHORT Length;
    USHORT MaximumLength;
    PWSTR  Buffer;
}} UNICODE_STRING, *PUNICODE_STRING;
"""

# Stand-ins for the real NT headers. USER_SHARED_DATA is the only piece of
# global state BasepIsImageVersionOk consults, and each test case sets it.
STUBS = r"""
typedef struct _USER_SHARED_DATA_STUB {
    ULONG NtMajorVersion;
    ULONG NtMinorVersion;
} USER_SHARED_DATA_STUB;

static USER_SHARED_DATA_STUB g_UserSharedData = { 5, 1 };
#define USER_SHARED_DATA (&g_UserSharedData)

#define STATUS_SUCCESS                 0
#define STATUS_INFO_LENGTH_MISMATCH    0xC0000004
#define STATUS_BUFFER_OVERFLOW         0x80000005
#define STATUS_OBJECT_NAME_NOT_FOUND   ((NTSTATUS)0xC0000034)
#define STATUS_OBJECT_TYPE_MISMATCH    ((NTSTATUS)0xC0000024)

/*
 * Mirrors LdrpQueryImageFileKeyOption (base/ntdll/ldrinit.c) closely enough for
 * the policy:
 *   - missing value / missing key            -> failure, buffer untouched
 *   - REG_DWORD of the wrong size            -> STATUS_BUFFER_OVERFLOW
 *   - REG_SZ                                 -> parsed into the DWORD buffer
 *                                                and *ResultSize left alone
 *   - REG_DWORD, sizeof(ULONG)               -> written, *ResultSize set
 */
typedef enum { IFEO_MISSING, IFEO_DWORD, IFEO_DWORD_BAD_SIZE, IFEO_STRING } IFEO_KIND;

static IFEO_KIND g_IfeoKind;
static ULONG     g_IfeoValue;      /* DWORD payload, or the parsed REG_SZ value */
static const WCHAR *g_IfeoString;  /* REG_SZ payload, e.g. L"0"                 */
static int       g_IfeoCalls;
static WCHAR     g_IfeoOptionName[64];

static NTSTATUS
LdrQueryImageFileExecutionOptions (
    PUNICODE_STRING ImagePathName,
    PWSTR OptionName,
    ULONG Type,
    void *Buffer,
    ULONG BufferSize,
    ULONG *ResultSize
    )
{
    (void)ImagePathName;
    (void)Type;

    g_IfeoCalls++;
    wcsncpy(g_IfeoOptionName, OptionName, 63);
    g_IfeoOptionName[63] = 0;

    switch (g_IfeoKind) {
    case IFEO_DWORD:
        if (BufferSize != sizeof(ULONG)) {
            return STATUS_BUFFER_OVERFLOW;
        }
        *(ULONG *)Buffer = g_IfeoValue;
        if (ResultSize != NULL) {
            *ResultSize = sizeof(ULONG);
        }
        return STATUS_SUCCESS;

    case IFEO_DWORD_BAD_SIZE:
        return STATUS_BUFFER_OVERFLOW;

    case IFEO_STRING:
        /* RtlUnicodeStringToInteger(): "0" -> 0, "1" -> 1. Hoist above the
         * BufferSize test so the string path is reached. */
        if (BufferSize != sizeof(ULONG)) {
            return STATUS_INFO_LENGTH_MISMATCH;
        }
        *(ULONG *)Buffer = (ULONG)wcstoul(g_IfeoString, NULL, 10);
        return STATUS_SUCCESS;

    default:
        return STATUS_OBJECT_NAME_NOT_FOUND;
    }
}
"""

DRIVER = r"""
typedef struct { const char *name; unsigned major, minor; } CASE;

static int failures;

static void
SetIfeo (IFEO_KIND kind, ULONG value, const WCHAR *text)
{
    g_IfeoKind       = kind;
    g_IfeoValue      = value;
    g_IfeoString     = text;
    g_IfeoCalls      = 0;
    g_IfeoOptionName[0] = 0;
}

int
main (void)
{
    int i;
    UNICODE_STRING image;
    static const CASE relaxedAccept[] = {
        { "NT 3.10 (floor)",               3,  10 },
        { "NT 3.51",                       3,  51 },
        { "NT 4.0",                        4,   0 },
        { "NT 5.0",                        5,   0 },
        { "NT 5.1 (host)",                 5,   1 },
        { "NT 6.0 (Vista /SUBSYSTEM:6.0)", 6,   0 },
        { "NT 6.1",                        6,   1 },
        { "NT 6.2",                        6,   2 },
        { "NT 6.3",                        6,   3 },
        { "NT 10.0 (ceiling)",            10,   0 },
    };
    static const CASE relaxedReject[] = {
        { "NT 3.0 (too old)",              3,   0 },
        { "NT 2.10 (too old)",             2,  10 },
        { "NT 0.0 (garbage)",              0,   0 },
        { "NT 10.1 (> ceiling)",          10,   1 },
        { "NT 11.0 (> ceiling)",          11,   0 },
        { "NT 65535.65535 (corrupt)",  65535, 65535 },
    };
    static const CASE strictAccept[] = {
        { "NT 3.10",                       3,  10 },
        { "NT 5.1 (host)",                 5,   1 },
    };
    static const CASE strictReject[] = {
        { "NT 6.0",                        6,   0 },
        { "NT 6.1",                        6,   1 },
        { "NT 10.0",                      10,   0 },
        { "NT 3.0",                        3,   0 },
    };

    g_UserSharedData.NtMajorVersion = HOST_MAJOR;
    g_UserSharedData.NtMinorVersion = HOST_MINOR;

    image.Length        = 0;
    image.MaximumLength = 0;
    image.Buffer        = (PWSTR)L"C:\\test\\app.exe";

    /* ---- default policy: the image has no IFEO key / no value ---- */
    printf("1. relaxed policy (IFEO value missing)\n");
    for (i = 0; i < (int)(sizeof(relaxedAccept)/sizeof(relaxedAccept[0])); i++) {
        SetIfeo(IFEO_MISSING, 0, NULL);
        if (!BasepIsImageVersionOk(relaxedAccept[i].major, relaxedAccept[i].minor, &image)) {
            printf("   FAIL  %-32s (%u.%u) should be accepted\n",
                   relaxedAccept[i].name, relaxedAccept[i].major, relaxedAccept[i].minor);
            failures++;
        } else {
            printf("   ok    %-32s (%u.%u) accepted\n",
                   relaxedAccept[i].name, relaxedAccept[i].major, relaxedAccept[i].minor);
        }
        if (g_IfeoCalls != 1) {
            printf("   FAIL  IFEO queried %d times, expected 1\n", g_IfeoCalls);
            failures++;
        }
    }
    for (i = 0; i < (int)(sizeof(relaxedReject)/sizeof(relaxedReject[0])); i++) {
        SetIfeo(IFEO_MISSING, 0, NULL);
        if (BasepIsImageVersionOk(relaxedReject[i].major, relaxedReject[i].minor, &image)) {
            printf("   FAIL  %-32s (%u.%u) should be rejected\n",
                   relaxedReject[i].name, relaxedReject[i].major, relaxedReject[i].minor);
            failures++;
        } else {
            printf("   ok    %-32s (%u.%u) rejected\n",
                   relaxedReject[i].name, relaxedReject[i].major, relaxedReject[i].minor);
        }
    }

    /* ---- a REG_DWORD of 1 asks for the relaxed policy explicitly ---- */
    printf("2. relaxed policy requested explicitly (SubsystemVersionPolicy=1, REG_DWORD)\n");
    for (i = 0; i < (int)(sizeof(relaxedAccept)/sizeof(relaxedAccept[0])); i++) {
        SetIfeo(IFEO_DWORD, 1, NULL);
        if (!BasepIsImageVersionOk(relaxedAccept[i].major, relaxedAccept[i].minor, &image)) {
            printf("   FAIL  %-32s (%u.%u) should be accepted\n",
                   relaxedAccept[i].name, relaxedAccept[i].major, relaxedAccept[i].minor);
            failures++;
        }
    }

    /* ---- strict opt-out: exactly the historic NT 5.1 ceiling ---- */
    printf("3. strict policy (SubsystemVersionPolicy=0, REG_DWORD)\n");
    for (i = 0; i < (int)(sizeof(strictAccept)/sizeof(strictAccept[0])); i++) {
        SetIfeo(IFEO_DWORD, 0, NULL);
        if (!BasepIsImageVersionOk(strictAccept[i].major, strictAccept[i].minor, &image)) {
            printf("   FAIL  %-32s (%u.%u) should be accepted in strict mode\n",
                   strictAccept[i].name, strictAccept[i].major, strictAccept[i].minor);
            failures++;
        } else {
            printf("   ok    %-32s (%u.%u) accepted (strict)\n",
                   strictAccept[i].name, strictAccept[i].major, strictAccept[i].minor);
        }
    }
    for (i = 0; i < (int)(sizeof(strictReject)/sizeof(strictReject[0])); i++) {
        SetIfeo(IFEO_DWORD, 0, NULL);
        if (BasepIsImageVersionOk(strictReject[i].major, strictReject[i].minor, &image)) {
            printf("   FAIL  %-32s (%u.%u) should be rejected in strict mode\n",
                   strictReject[i].name, strictReject[i].major, strictReject[i].minor);
            failures++;
        } else {
            printf("   ok    %-32s (%u.%u) rejected (strict)\n",
                   strictReject[i].name, strictReject[i].major, strictReject[i].minor);
        }
    }

    /* ---- REG_SZ values go through RtlUnicodeStringToInteger in ntdll ---- */
    printf("4. REG_SZ policy values (\"0\" strict, \"1\" relaxed)\n");
    SetIfeo(IFEO_STRING, 0, L"0");
    if (BasepIsImageVersionOk(6, 1, &image)) {
        printf("   FAIL  REG_SZ \"0\" did not restore the strict ceiling\n");
        failures++;
    } else {
        printf("   ok    REG_SZ \"0\" -> strict\n");
    }
    SetIfeo(IFEO_STRING, 0, L"1");
    if (!BasepIsImageVersionOk(6, 1, &image)) {
        printf("   FAIL  REG_SZ \"1\" did not keep the relaxed ceiling\n");
        failures++;
    } else {
        printf("   ok    REG_SZ \"1\" -> relaxed\n");
    }

    /* ---- a query failure must never tighten the policy ---- */
    printf("5. IFEO failures fall back to the relaxed policy\n");
    {
        static const IFEO_KIND kinds[] = { IFEO_MISSING, IFEO_DWORD_BAD_SIZE };
        for (i = 0; i < (int)(sizeof(kinds)/sizeof(kinds[0])); i++) {
            SetIfeo(kinds[i], 0, NULL);
            if (!BasepIsImageVersionOk(6, 1, &image)) {
                printf("   FAIL  6.1 rejected when the IFEO query kind is %d\n", (int)kinds[i]);
                failures++;
            } else {
                printf("   ok    IFEO query kind %d ignored\n", (int)kinds[i]);
            }
        }
    }

    /* ---- an image with no path (e.g. a native boot image) uses the default ---- */
    printf("6. no image path available\n");
    SetIfeo(IFEO_DWORD, 0, NULL);
    if (!BasepIsImageVersionOk(6, 1, NULL)) {
        printf("   FAIL  6.1 rejected when ImagePathName is NULL\n");
        failures++;
    }
    if (g_IfeoCalls != 0) {
        printf("   FAIL  IFEO queried %d times with a NULL path, expected 0\n", g_IfeoCalls);
        failures++;
    }

    /* ---- the helper the ceiling test is built on ---- */
    printf("7. BasepIsSubsystemVersionAtMost ordering\n");
    {
        struct { unsigned mj, mn, lj, ln; BOOL expect; } cases[] = {
            { 6, 0, 10, 0, TRUE  },
            { 10, 0, 10, 0, TRUE  },
            { 10, 1, 10, 0, FALSE },
            { 11, 0, 10, 0, FALSE },
            { 5, 2, 6, 0, TRUE  },
            { 10, 0, 6, 0, FALSE },
        };
        for (i = 0; i < (int)(sizeof(cases)/sizeof(cases[0])); i++) {
            BOOL got = BasepIsSubsystemVersionAtMost(cases[i].mj, cases[i].mn,
                                                     cases[i].lj, cases[i].ln);
            if (got != cases[i].expect) {
                printf("   FAIL  %u.%u <= %u.%u returned %d\n",
                       cases[i].mj, cases[i].mn, cases[i].lj, cases[i].ln, (int)got);
                failures++;
            }
        }
    }

    /* the IFEO value name is part of the documented interface */
    SetIfeo(IFEO_MISSING, 0, NULL);
    BasepIsImageVersionOk(5, 1, &image);
    if (wcscmp(g_IfeoOptionName, L"SubsystemVersionPolicy") != 0) {
        printf("   FAIL  IFEO option name is \"%ls\", expected \"SubsystemVersionPolicy\"\n",
               g_IfeoOptionName);
        failures++;
    }

    if (failures != 0) {
        printf("\n%d check(s) failed\n", failures);
        return 1;
    }
    printf("\nall checks passed\n");
    return 0;
}
"""


def extract_functions(source: str) -> dict[str, str]:
    """Return the verbatim definition of each function in FUNCTIONS.

    The slices are cut from the real file, so any edit to the production code
    is exercised here without a copy that could silently drift.
    """
    out: dict[str, str] = {}
    for name in FUNCTIONS:
        # A definition starts at column 0 with `Name(` on its own line.
        match = re.search(rf"^{re.escape(name)}\s*\(\n", source, re.MULTILINE)
        if match is None:
            raise AssertionError(f"{name} not found in {PROCESS_C}")
        name_start = match.start()
        # The name line is preceded by the return type (and possibly a
        # `static` qualifier), each on its own line at column 0. Slice back to
        # the blank line above that block so the extracted text is a complete
        # definition.
        start = name_start
        while True:
            previous_end = start - 1
            if previous_end <= 0:
                break
            previous_start = source.rfind("\n", 0, previous_end) + 1
            previous = source[previous_start:previous_end]
            if previous.strip() and not previous.startswith((" ", "\t", "/", "#")):
                start = previous_start
            else:
                break
        # The function body ends at the first line that is exactly "}" at
        # column 0 after the opening brace.
        body_start = source.index("\n{", name_start)
        end = source.index("\n}\n", body_start) + len("\n}\n")
        out[name] = source[start:end]
    return out


def extract_defines(source: str) -> str:
    """Return the BASE_SUBSYS_VERSION_* macro block that precedes the helpers."""
    lines = [
        line
        for line in source.splitlines()
        if line.startswith("#define BASE_SUBSYS_VERSION_")
    ]
    if not lines:
        raise AssertionError("BASE_SUBSYS_VERSION_* macros not found in process.c")
    return "\n".join(lines)


def build_translation_unit() -> str:
    source = PROCESS_C.read_text(encoding="utf-8", errors="replace")
    functions = extract_functions(source)
    defines = extract_defines(source)
    return "\n".join(
        [
            PREAMBLE,
            defines,
            STUBS,
            "\n".join(functions[name] for name in FUNCTIONS),
            DRIVER,
        ]
    )


@unittest.skipIf(shutil.which("gcc") is None, "gcc is required for the host compile check")
class SubsystemVersionPolicyTests(unittest.TestCase):
    def test_extracted_policy_accepts_modern_subsystem_versions(self) -> None:
        with tempfile.TemporaryDirectory(prefix="api001-") as tmp:
            tmp_path = Path(tmp)
            c_file = tmp_path / "subsysver.c"
            exe = tmp_path / "subsysver"
            c_file.write_text(textwrap.dedent(build_translation_unit()), encoding="utf-8")

            compile_run = subprocess.run(
                ["gcc", "-std=c99", "-Wall", "-Wextra", "-Wno-unused-parameter",
                 "-o", str(exe), str(c_file)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(
                compile_run.returncode,
                0,
                "extraction from process.c did not compile:\n" + compile_run.stderr,
            )

            run = subprocess.run([str(exe)], capture_output=True, text=True)
            self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_source_keeps_the_documented_ceiling_and_option_name(self) -> None:
        source = PROCESS_C.read_text(encoding="utf-8", errors="replace")
        self.assertIn("#define BASE_SUBSYS_VERSION_MAX_MAJOR    10", source)
        self.assertIn("#define BASE_SUBSYS_VERSION_MAX_MINOR    0", source)
        self.assertIn('L"SubsystemVersionPolicy"', source)
        # The historic NT 5.1 gate must survive inside the strict branch only.
        self.assertIn("BasepIsImageSubsystemVersionStrict", source)

    def test_create_process_passes_the_image_path_to_the_check(self) -> None:
        source = PROCESS_C.read_text(encoding="utf-8", errors="replace")
        self.assertRegex(
            source,
            r"BasepIsImageVersionOk\(\s*ImageInformation\.SubSystemMajorVersion,\s*"
            r"ImageInformation\.SubSystemMinorVersion,\s*&PathName\s*\)",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
