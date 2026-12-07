#!/usr/bin/env python3
"""Regression test for VER-004 / F-06: ACPI \\_OS firmware identity.

Verifies that:
1. base/busdrv/acpi/driver/nt/amlisupp.c compiles verbatim (against a minimal
   stub pch.h) and defines the exact same gpszOSName ("Microsoft Windows NT")
   across default (unset NEONT_BRANDING), NEONT_BRANDING=0, and
   NEONT_BRANDING=1 build modes.
2. Linking amlisupp.o with the exact \\_OS namespace-object creation block from
   base/busdrv/acpi/driver/amlinew/amliapi.c populates \\_OS_ as OBJTYPE_STRDATA
   with dwDataLen == 21 and bytes b"Microsoft Windows NT\\x00" in every mode.
3. Evaluating an ACPI 1.0b SSDT/AML fixture matching fixtures/os_identity.asl
   (opcodes parsed from base/busdrv/acpi/driver/inc/aml.h; semantics matching
   amlinew's integer-only LogOp2, SizeOf, CopyObjBuffer, Index, and DerefOf)
   takes the identical NT branch (1) in all build modes, and takes the fallback
   branch (0) for negative controls such as "NEONT".
4. If ACPICA's `iasl` is installed on PATH, compiles fixtures/os_identity.asl
   and executes the compiler-emitted AML table through the same evaluator.
5. docs/compat/firmware-identity.md exists and documents that firmware
   identities are excluded from display branding.

Note: This is a Linux host probe using GCC and a Python ACPI 1.0b AML subset
evaluator. It does NOT replace a full Windows Razzle / cl.exe acpi.sys build
or booted DSDT evaluation.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import shutil
import struct
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
AMLISUPP_C = ROOT / "base/busdrv/acpi/driver/nt/amlisupp.c"
AMLIAPI_C = ROOT / "base/busdrv/acpi/driver/amlinew/amliapi.c"
AML_H = ROOT / "base/busdrv/acpi/driver/inc/aml.h"
ASL_FIXTURE = Path(__file__).resolve().parent / "fixtures/os_identity.asl"
COMPAT_DOC = ROOT / "docs/compat/firmware-identity.md"

EXPECTED_OS_STR = "Microsoft Windows NT"
EXPECTED_OS_BYTES = EXPECTED_OS_STR.encode("ascii") + b"\x00"
BUILD_MODES: tuple[tuple[str, list[str]], ...] = (
    ("default", []),
    ("NEONT_BRANDING=0", ["-DNEONT_BRANDING=0"]),
    ("NEONT_BRANDING=1", ["-DNEONT_BRANDING=1"]),
)

STUB_PCH_H = r"""
#ifndef _VER004_STUB_PCH_H_
#define _VER004_STUB_PCH_H_

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stddef.h>
#include <stdarg.h>

typedef void VOID, *PVOID;
typedef char CHAR, *PCHAR, *PSZ;
typedef unsigned char UCHAR, *PUCHAR, BOOLEAN;
typedef unsigned short USHORT;
typedef wchar_t WCHAR, *PWCHAR;
typedef unsigned long ULONG;
typedef long NTSTATUS;
typedef uint32_t NAMESEG;
typedef int KEVENT, *PRKEVENT;

#define IN
#define OUT
#define EXPORT
#define FALSE 0
#define IO_NO_INCREMENT 0
#define NSF_LOCAL_SCOPE 1
#define OBJTYPE_DEVICE 6
#define NonPagedPool 0
#define ACPI_STRING_POOLTAG 0x53706341U

#define STATUS_SUCCESS ((NTSTATUS)0L)
#define STATUS_OBJECT_NAME_NOT_FOUND ((NTSTATUS)0xC0000034L)
#define STATUS_INSUFFICIENT_RESOURCES ((NTSTATUS)0xC000009AL)
#define NT_SUCCESS(Status) ((NTSTATUS)(Status) >= 0)

typedef struct _LIST {
    struct _LIST *plistPrev;
    struct _LIST *plistNext;
} LIST, *PLIST;

typedef struct _OBJDATA {
    ULONG dwDataType;
    ULONG dwDataLen;
    PUCHAR pbDataBuff;
} OBJDATA, *POBJDATA;

typedef struct _NSOBJ {
    LIST list;
    struct _NSOBJ *pnsParent;
    struct _NSOBJ *pnsFirstChild;
    NAMESEG dwNameSeg;
    OBJDATA ObjData;
} NSOBJ, *PNSOBJ;

typedef struct _AMLISUPP_CONTEXT_PASSIVE {
    KEVENT Event;
    NTSTATUS Status;
} AMLISUPP_CONTEXT_PASSIVE, *PAMLISUPP_CONTEXT_PASSIVE;

#define NSGETPARENT(p) ((p)->pnsParent)
#define NSGETFIRSTCHILD(p) ((p)->pnsFirstChild)
#define NSGETNEXTSIBLING(p) \
    (((p)->pnsParent != NULL && (p)->pnsParent->pnsFirstChild != (p)) \
         ? (PNSOBJ)((p)->list.plistNext) : NULL)
#define NSGETOBJTYPE(p) ((p)->ObjData.dwDataType)

#define ASSERT(x) ((void)(x))
#define PAGED_CODE() ((void)0)
#define RtlCopyMemory(dst, src, len) memcpy((dst), (src), (len))
#define KeSetEvent(evt, inc, wait) ((void)(evt), (void)(inc), (void)(wait))
#define ExAllocatePoolWithTag(type, size, tag) ((void)(type), (void)(tag), malloc(size))

static int acpi_stub_swprintf(PWCHAR buf, const WCHAR *fmt, ...) {
    (void)buf;
    (void)fmt;
    return 0;
}
#define swprintf acpi_stub_swprintf

static NTSTATUS AMLIGetNameSpaceObject(
    PUCHAR name, PNSOBJ scope, PNSOBJ *out, ULONG flags) {
    (void)name;
    (void)scope;
    (void)flags;
    *out = NULL;
    return STATUS_OBJECT_NAME_NOT_FOUND;
}

#endif
"""


def extract_os_init_block(amliapi_text: str) -> str:
    """Extract the exact \\_OS CreateNameSpaceObject if-block from amliapi.c."""
    marker = 'CreateNameSpaceObject(gpheapGlobal, "_OS"'
    idx = amliapi_text.index(marker)
    start = amliapi_text.rindex("if ((rc == STATUS_SUCCESS)", 0, idx)
    brace_start = amliapi_text.index("{", idx)
    depth = 0
    for pos in range(brace_start, len(amliapi_text)):
        ch = amliapi_text[pos]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return amliapi_text[start : pos + 1]
    raise RuntimeError("unterminated _OS init block in amliapi.c")


def parse_aml_opcodes(aml_h_text: str) -> dict[str, int]:
    """Read OP_* constants directly from base/busdrv/acpi/driver/inc/aml.h."""
    opcodes: dict[str, int] = {}
    for m in re.finditer(r"^\s*#define\s+(OP_[A-Z0-9_]+)\s+(0x[0-9a-fA-F]+)\b", aml_h_text, re.M):
        opcodes[m.group(1)] = int(m.group(2), 16)
    return opcodes


def encode_pkg_length(payload: bytes) -> bytes:
    """Encode an ACPI AML PkgLength (ACPI spec §20.2.4) covering itself + payload."""
    n = len(payload)
    if n + 1 <= 0x3F:
        return bytes([n + 1]) + payload
    if n + 2 <= 0x0FFF:
        total = n + 2
        return bytes([0x40 | (total & 0x0F), (total >> 4) & 0xFF]) + payload
    if n + 3 <= 0x0FFFFF:
        total = n + 3
        return bytes([0x80 | (total & 0x0F), (total >> 4) & 0xFF, (total >> 12) & 0xFF]) + payload
    total = n + 4
    return (
        bytes([
            0xC0 | (total & 0x0F),
            (total >> 4) & 0xFF,
            (total >> 12) & 0xFF,
            (total >> 20) & 0xFF,
        ])
        + payload
    )


def build_os_identity_ssdt(op: dict[str, int]) -> bytes:
    """Assemble the ACPI 1.0b SSDT corresponding to fixtures/os_identity.asl."""
    # If (LNotEqual (SizeOf (Arg0), SizeOf (Arg1))) { Return (Zero) }
    len_check = bytes([op["OP_IF"]]) + encode_pkg_length(bytes([
        op["OP_LNOT"], op["OP_LEQ"],
        op["OP_SIZEOF"], op["OP_ARG0"],
        op["OP_SIZEOF"], op["OP_ARG1"],
        op["OP_RETURN"], op["OP_ZERO"],
    ]))

    # Add (SizeOf (Arg0), One, Local0)
    add_len = bytes([
        op["OP_ADD"], op["OP_SIZEOF"], op["OP_ARG0"], op["OP_ONE"], op["OP_LOCAL0"],
    ])

    # Name (BUF0, Buffer (Local0) {})
    # Name (BUF1, Buffer (Local0) {})
    name_buf0 = (
        bytes([op["OP_NAME"]])
        + b"BUF0"
        + bytes([op["OP_BUFFER"]])
        + encode_pkg_length(bytes([op["OP_LOCAL0"]]))
    )
    name_buf1 = (
        bytes([op["OP_NAME"]])
        + b"BUF1"
        + bytes([op["OP_BUFFER"]])
        + encode_pkg_length(bytes([op["OP_LOCAL0"]]))
    )

    # Store (Arg0, BUF0); Store (Arg1, BUF1)
    store_buf0 = bytes([op["OP_STORE"], op["OP_ARG0"]]) + b"BUF0"
    store_buf1 = bytes([op["OP_STORE"], op["OP_ARG1"]]) + b"BUF1"

    # If (LNotEqual (DerefOf (Index (BUF0, Local0)), DerefOf (Index (BUF1, Local0)))) { Return (Zero) }
    byte_cmp_if = bytes([op["OP_IF"]]) + encode_pkg_length(
        bytes([op["OP_LNOT"], op["OP_LEQ"]])
        + bytes([op["OP_DEREFOF"], op["OP_INDEX"]]) + b"BUF0" + bytes([op["OP_LOCAL0"], 0x00])
        + bytes([op["OP_DEREFOF"], op["OP_INDEX"]]) + b"BUF1" + bytes([op["OP_LOCAL0"], 0x00])
        + bytes([op["OP_RETURN"], op["OP_ZERO"]])
    )

    # While (Local0) { Decrement (Local0); <byte_cmp_if> }
    loop = bytes([op["OP_WHILE"]]) + encode_pkg_length(
        bytes([op["OP_LOCAL0"], op["OP_DECREMENT"], op["OP_LOCAL0"]]) + byte_cmp_if
    )

    # Method (MCTH, 2, Serialized)  -> flags = 0x02 (2 args) | 0x08 (Serialized) = 0x0A
    mcth = bytes([op["OP_METHOD"]]) + encode_pkg_length(
        b"MCTH"
        + bytes([0x0A])
        + len_check
        + add_len
        + name_buf0
        + name_buf1
        + store_buf0
        + store_buf1
        + loop
        + bytes([op["OP_RETURN"], op["OP_ONE"]])
    )

    # Method (CHKO, 0, NotSerialized)
    chko_if = bytes([op["OP_IF"]]) + encode_pkg_length(
        b"MCTH"
        + bytes([op["OP_ROOT_PREFIX"]]) + b"_OS_"
        + bytes([op["OP_STRING"]]) + EXPECTED_OS_BYTES
        + bytes([op["OP_RETURN"], op["OP_ONE"]])
    )
    chko_else = bytes([op["OP_ELSE"]]) + encode_pkg_length(
        bytes([op["OP_RETURN"], op["OP_ZERO"]])
    )
    chko = bytes([op["OP_METHOD"]]) + encode_pkg_length(
        b"CHKO" + bytes([0x00]) + chko_if + chko_else
    )

    aml_body = mcth + chko
    total_len = 36 + len(aml_body)
    header_wo_cksum = struct.pack(
        "<4sIBB6s8sI4sI",
        b"SSDT",
        total_len,
        1,
        0,
        b"NEONT ",
        b"OSIDTEST",
        1,
        b"NEOT",
        1,
    )
    checksum = (-sum(header_wo_cksum + aml_body)) & 0xFF
    header = header_wo_cksum[:9] + bytes([checksum]) + header_wo_cksum[10:]
    return header + aml_body


@dataclass
class AmlMethod:
    name: str
    arg_count: int
    serialized: bool
    code: bytes


@dataclass
class AmlString:
    """Mirrors amlinew OBJTYPE_STRDATA: NUL-terminated buffer, dwDataLen = len + 1."""
    raw: bytes

    @property
    def data_len(self) -> int:
        return len(self.raw)

    @property
    def size_of(self) -> int:
        # Matches base/busdrv/acpi/driver/amlinew/type2op.c (ObjTypeSizeOf): dwDataLen - 1
        return self.data_len - 1


@dataclass
class AmlBufferField:
    buf: bytearray
    index: int


class _MethodReturn(Exception):
    def __init__(self, value: object) -> None:
        self.value = value


def _is_lead_name_char(b: int) -> bool:
    return (0x41 <= b <= 0x5A) or b == 0x5F


def _is_name_char(b: int) -> bool:
    return _is_lead_name_char(b) or (0x30 <= b <= 0x39)


class Aml10Evaluator:
    """Minimal ACPI 1.0b AML bytecode subset evaluator matching amlinew rules.

    Enforces amlinew's actual ACPI 1.0b semantics:
    - SizeOf(OBJTYPE_STRDATA) == dwDataLen - 1.
    - Store(OBJTYPE_STRDATA, OBJTYPE_BUFFDATA) zero-fills destination and copies
      min(dst_len, src.dwDataLen - 1) bytes (CopyObjBuffer in misc.c).
    - LEqual / LNot require integer operands (LogOp2 validates "II" in type2op.c).
    """

    def __init__(self, op: dict[str, int], ssdt: bytes, os_obj: AmlString) -> None:
        self.op = op
        if len(ssdt) < 36:
            raise ValueError("SSDT shorter than 36-byte DESCRIPTION_HEADER")
        sig, length, rev, _cksum = struct.unpack_from("<4sIBB", ssdt, 0)
        if sig != b"SSDT":
            raise ValueError(f"unexpected signature: {sig!r}")
        if length != len(ssdt):
            raise ValueError(f"header length {length} != actual {len(ssdt)}")
        if sum(ssdt) & 0xFF != 0:
            raise ValueError("invalid ACPI table checksum")
        if rev != 1:
            raise ValueError(f"expected ACPI 1.0b table revision 1, got {rev}")

        self.ns: dict[str, object] = {"_OS_": os_obj}
        self._load_block(ssdt[36:])

    def _read_pkg_length(self, code: bytes, pos: int) -> tuple[int, int]:
        lead = code[pos]
        byte_count = lead >> 6
        if byte_count == 0:
            return pos + 1, pos + (lead & 0x3F)
        length = lead & 0x0F
        for i in range(byte_count):
            length |= code[pos + 1 + i] << (4 + 8 * i)
        return pos + 1 + byte_count, pos + length

    def _read_name_string(self, code: bytes, pos: int) -> tuple[str, int]:
        is_root = False
        if code[pos] == self.op["OP_ROOT_PREFIX"]:
            is_root = True
            pos += 1
        seg = code[pos : pos + 4]
        if len(seg) != 4 or not _is_lead_name_char(seg[0]) or not all(_is_name_char(b) for b in seg[1:]):
            raise ValueError(f"invalid NameSeg at offset {pos}: {seg!r}")
        name = seg.decode("ascii")
        return ("\\" + name if is_root else name), pos + 4

    def _load_block(self, code: bytes) -> None:
        pos = 0
        while pos < len(code):
            b = code[pos]
            if b != self.op["OP_METHOD"]:
                raise ValueError(f"unsupported top-level opcode 0x{b:02x} at {pos}")
            pos, end = self._read_pkg_length(code, pos + 1)
            name, pos = self._read_name_string(code, pos)
            flags = code[pos]
            pos += 1
            self.ns[name.lstrip("\\")] = AmlMethod(
                name=name.lstrip("\\"),
                arg_count=flags & 0x07,
                serialized=bool(flags & 0x08),
                code=code[pos:end],
            )
            pos = end

    def call(self, method_name: str, args: list[object]) -> object:
        method = self.ns[method_name]
        if not isinstance(method, AmlMethod):
            raise TypeError(f"{method_name} is not a method")
        if len(args) != method.arg_count:
            raise ValueError(f"{method_name} expects {method.arg_count} args, got {len(args)}")
        env = {
            "args": list(args),
            "locals": [0] * 8,
            "named": {},
        }
        try:
            self._exec_range(method.code, 0, len(method.code), env)
        except _MethodReturn as ret:
            return ret.value
        return 0

    def _exec_range(self, code: bytes, pos: int, end: int, env: dict[str, object]) -> None:
        last_if_taken: bool | None = None
        while pos < end:
            b = code[pos]
            if b == self.op["OP_IF"]:
                body_pos, body_end = self._read_pkg_length(code, pos + 1)
                pred, body_pos = self._eval_expr(code, body_pos, env)
                if not isinstance(pred, int):
                    raise TypeError("If predicate must be integer")
                last_if_taken = pred != 0
                if last_if_taken:
                    self._exec_range(code, body_pos, body_end, env)
                pos = body_end
            elif b == self.op["OP_ELSE"]:
                body_pos, body_end = self._read_pkg_length(code, pos + 1)
                if last_if_taken is None:
                    raise ValueError("Else without preceding If")
                if not last_if_taken:
                    self._exec_range(code, body_pos, body_end, env)
                last_if_taken = None
                pos = body_end
            elif b == self.op["OP_WHILE"]:
                last_if_taken = None
                body_pos, body_end = self._read_pkg_length(code, pos + 1)
                guard = 0
                while True:
                    guard += 1
                    if guard > 4096:
                        raise RuntimeError("While loop exceeded iteration guard")
                    pred, stmt_pos = self._eval_expr(code, body_pos, env)
                    if not isinstance(pred, int):
                        raise TypeError("While predicate must be integer")
                    if pred == 0:
                        break
                    self._exec_range(code, stmt_pos, body_end, env)
                pos = body_end
            elif b == self.op["OP_RETURN"]:
                last_if_taken = None
                val, pos = self._eval_expr(code, pos + 1, env)
                raise _MethodReturn(val)
            elif b == self.op["OP_NAME"]:
                last_if_taken = None
                name, pos = self._read_name_string(code, pos + 1)
                val, pos = self._eval_expr(code, pos, env)
                env["named"][name] = val
            else:
                last_if_taken = None
                _, pos = self._eval_expr(code, pos, env)

    def _store_target(self, code: bytes, pos: int, value: object, env: dict[str, object]) -> int:
        b = code[pos]
        if b == 0x00:  # NullName
            return pos + 1
        if self.op["OP_LOCAL0"] <= b <= self.op["OP_LOCAL7"]:
            env["locals"][b - self.op["OP_LOCAL0"]] = value
            return pos + 1
        name, pos = self._read_name_string(code, pos)
        named: dict[str, object] = env["named"]
        existing = named.get(name)
        if isinstance(existing, bytearray):
            # Matches WriteObject -> CopyObjBuffer in amlinew/object.c & misc.c
            for i in range(len(existing)):
                existing[i] = 0
            if isinstance(value, AmlString):
                src = value.raw[: value.size_of]
            elif isinstance(value, (bytes, bytearray)):
                src = bytes(value)
            else:
                raise TypeError(f"cannot Store {type(value).__name__} into Buffer")
            copy_len = min(len(existing), len(src))
            existing[:copy_len] = src[:copy_len]
        else:
            named[name] = value
        return pos

    def _eval_expr(self, code: bytes, pos: int, env: dict[str, object]) -> tuple[object, int]:
        b = code[pos]
        op = self.op
        if b == op["OP_ZERO"]:
            return 0, pos + 1
        if b == op["OP_ONE"]:
            return 1, pos + 1
        if b == op["OP_ONES"]:
            return 0xFFFFFFFF, pos + 1
        if b == op["OP_BYTE"]:
            return code[pos + 1], pos + 2
        if b == op["OP_STRING"]:
            nul = code.index(0, pos + 1)
            return AmlString(code[pos + 1 : nul + 1]), nul + 1
        if op["OP_LOCAL0"] <= b <= op["OP_LOCAL7"]:
            return env["locals"][b - op["OP_LOCAL0"]], pos + 1
        if op["OP_ARG0"] <= b <= op["OP_ARG6"]:
            return env["args"][b - op["OP_ARG0"]], pos + 1
        if b == op["OP_BUFFER"]:
            body_pos, body_end = self._read_pkg_length(code, pos + 1)
            size, body_pos = self._eval_expr(code, body_pos, env)
            if not isinstance(size, int) or size < 0:
                raise ValueError(f"invalid Buffer size: {size!r}")
            init = code[body_pos:body_end]
            buf = bytearray(size)
            buf[: min(size, len(init))] = init[:size]
            return buf, body_end
        if b == op["OP_SIZEOF"]:
            target, pos = self._eval_expr(code, pos + 1, env)
            if isinstance(target, AmlString):
                return target.size_of, pos
            if isinstance(target, (bytes, bytearray)):
                return len(target), pos
            raise TypeError(f"unsupported SizeOf target: {type(target).__name__}")
        if b == op["OP_ADD"]:
            lhs, pos = self._eval_expr(code, pos + 1, env)
            rhs, pos = self._eval_expr(code, pos, env)
            if not isinstance(lhs, int) or not isinstance(rhs, int):
                raise TypeError("Add requires integers")
            res = (lhs + rhs) & 0xFFFFFFFF
            pos = self._store_target(code, pos, res, env)
            return res, pos
        if b == op["OP_DECREMENT"]:
            reg = code[pos + 1]
            if not (op["OP_LOCAL0"] <= reg <= op["OP_LOCAL7"]):
                raise ValueError(f"unsupported Decrement target 0x{reg:02x}")
            idx = reg - op["OP_LOCAL0"]
            env["locals"][idx] = (env["locals"][idx] - 1) & 0xFFFFFFFF
            return env["locals"][idx], pos + 2
        if b == op["OP_STORE"]:
            val, pos = self._eval_expr(code, pos + 1, env)
            pos = self._store_target(code, pos, val, env)
            return val, pos
        if b == op["OP_INDEX"]:
            obj, pos = self._eval_expr(code, pos + 1, env)
            idx, pos = self._eval_expr(code, pos, env)
            if not isinstance(obj, bytearray):
                raise TypeError("Index requires Buffer (amlinew ARGOBJ_COMPLEXDATA)")
            if not isinstance(idx, int) or not (0 <= idx < len(obj)):
                raise IndexError(f"Index out of bounds: {idx} (len={len(obj)})")
            field = AmlBufferField(obj, idx)
            pos = self._store_target(code, pos, field, env)
            return field, pos
        if b == op["OP_DEREFOF"]:
            ref, pos = self._eval_expr(code, pos + 1, env)
            if not isinstance(ref, AmlBufferField):
                raise TypeError(f"unsupported DerefOf target: {type(ref).__name__}")
            return ref.buf[ref.index], pos
        if b == op["OP_LNOT"]:
            val, pos = self._eval_expr(code, pos + 1, env)
            if not isinstance(val, int):
                raise TypeError("LNot requires integer operand")
            return (0xFFFFFFFF if val == 0 else 0), pos
        if b == op["OP_LEQ"]:
            lhs, pos = self._eval_expr(code, pos + 1, env)
            rhs, pos = self._eval_expr(code, pos, env)
            # Strict ACPI 1.0b check matching amlinew LogOp2 ValidateArgTypes("II")
            if not isinstance(lhs, int) or not isinstance(rhs, int):
                raise TypeError("LEqual requires integer operands in ACPI 1.0b amlinew")
            return (0xFFFFFFFF if lhs == rhs else 0), pos
        if b == op["OP_ROOT_PREFIX"] or _is_lead_name_char(b):
            name, pos = self._read_name_string(code, pos)
            if not name.startswith("\\") and name in env["named"]:
                return env["named"][name], pos
            obj = self.ns[name.lstrip("\\")]
            if isinstance(obj, AmlMethod):
                call_args = []
                for _ in range(obj.arg_count):
                    arg, pos = self._eval_expr(code, pos, env)
                    call_args.append(arg)
                return self.call(obj.name, call_args), pos
            return obj, pos
        raise ValueError(f"unsupported AML opcode 0x{b:02x} at offset {pos}")


def probe_compiled_os_object(extra_cflags: list[str]) -> tuple[bytes, int, bytes]:
    """Compile verbatim amlisupp.c and run amliapi.c's _OS registration block."""
    os_init_block = extract_os_init_block(AMLIAPI_C.read_text(encoding="utf-8"))
    driver_c = rf"""
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef void *PHEAP, *PVOID;
typedef char *PCHAR, *PSZ;
typedef unsigned char *PUCHAR;
typedef unsigned long ULONG;
typedef long NTSTATUS;
typedef uint32_t NAMESEG;

#define STATUS_SUCCESS ((NTSTATUS)0L)
#define AMLIERR_OUT_OF_MEM ((NTSTATUS)0xC000009AL)
#define OBJTYPE_STRDATA 2
#define NAMESEG_BLANK 0x5f5f5f5fU
#define STRLEN(s) ((ULONG)strlen(s))
#define MEMCPY(d, s, n) memcpy((d), (s), (n))
#define NEWSDOBJ(h, n) ((PUCHAR)malloc(n))
#define AMLI_LOGERR(code, msg) (code)

/* Matches base/busdrv/acpi/driver/amlinew/data.h:95 */
extern PCHAR gpszOSName;

typedef struct _OBJDATA {{
    ULONG dwDataType;
    ULONG dwDataLen;
    PUCHAR pbDataBuff;
}} OBJDATA;

typedef struct _NSOBJ {{
    NAMESEG dwNameSeg;
    OBJDATA ObjData;
}} NSOBJ, *PNSOBJ;

static NSOBJ gOsObj;
static PHEAP gpheapGlobal = NULL;

static NTSTATUS CreateNameSpaceObject(
    PHEAP pheap, PSZ pszName, PNSOBJ pnsScope, PVOID powner, PNSOBJ *ppns, ULONG flags) {{
    size_t len = strlen(pszName);
    (void)pheap; (void)pnsScope; (void)powner; (void)flags;
    if (len > 4) return -1;
    memset(&gOsObj, 0, sizeof(gOsObj));
    gOsObj.dwNameSeg = NAMESEG_BLANK;
    memcpy(&gOsObj.dwNameSeg, pszName, len);
    *ppns = &gOsObj;
    return STATUS_SUCCESS;
}}

int main(void) {{
    NTSTATUS rc = STATUS_SUCCESS;
    PNSOBJ pns = NULL;
    {os_init_block}
    if (rc != STATUS_SUCCESS || pns == NULL) {{
        fprintf(stderr, "AMLIInitialize _OS block failed: rc=%ld\n", rc);
        return 2;
    }}
    printf("%.4s\n%lu\n%lu\n", (const char *)&pns->dwNameSeg,
           pns->ObjData.dwDataType, pns->ObjData.dwDataLen);
    for (ULONG i = 0; i < pns->ObjData.dwDataLen; ++i) {{
        printf("%02x", pns->ObjData.pbDataBuff[i]);
    }}
    printf("\n");
    free(pns->ObjData.pbDataBuff);
    return 0;
}}
"""
    with tempfile.TemporaryDirectory(prefix="ver004-acpi-os-") as td:
        tmp = Path(td)
        (tmp / "pch.h").write_text(STUB_PCH_H, encoding="utf-8")
        # Copy amlisupp.c verbatim so GCC compiles the exact tracked source bytes.
        (tmp / "amlisupp.c").write_bytes(AMLISUPP_C.read_bytes())
        (tmp / "driver.c").write_text(driver_c, encoding="utf-8")

        subprocess.run(
            [
                "gcc",
                "-Wall",
                "-Wextra",
                "-Wno-pointer-sign",
                "-c",
                *extra_cflags,
                str(tmp / "amlisupp.c"),
                "-o",
                str(tmp / "amlisupp.o"),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        subprocess.run(
            [
                "gcc",
                "-Wall",
                "-Wextra",
                str(tmp / "driver.c"),
                str(tmp / "amlisupp.o"),
                "-o",
                str(tmp / "probe"),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        out = subprocess.check_output([str(tmp / "probe")], text=True).splitlines()
        name_seg = out[0].encode("ascii")
        data_type = int(out[1])
        data_len = int(out[2])
        raw_bytes = bytes.fromhex(out[3])
        assert data_len == len(raw_bytes), f"dwDataLen {data_len} != {len(raw_bytes)}"
        return name_seg, data_type, raw_bytes


class TestAcpiOsIdentity(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.opcodes = parse_aml_opcodes(AML_H.read_text(encoding="utf-8"))
        cls.ssdt = build_os_identity_ssdt(cls.opcodes)

    def test_amlisupp_does_not_branch_on_neont_branding(self) -> None:
        src = AMLISUPP_C.read_text(encoding="utf-8")
        self.assertIsNone(
            re.search(r"^\s*#\s*(?:if|ifdef|ifndef|elif|define)\b.*\bNEONT_BRANDING\b", src, re.M),
            "amlisupp.c must not define or branch on NEONT_BRANDING",
        )
        self.assertIn(
            'PSZ gpszOSName = "Microsoft Windows NT";',
            src,
            "amlisupp.c must initialize gpszOSName to Microsoft Windows NT",
        )

    def test_os_object_and_aml_fixture_identical_across_build_modes(self) -> None:
        results: dict[str, tuple[bytes, int, bytes, object]] = {}
        for label, cflags in BUILD_MODES:
            name_seg, data_type, raw_bytes = probe_compiled_os_object(cflags)
            self.assertEqual(name_seg, b"_OS_", f"{label}: unexpected NameSeg")
            self.assertEqual(data_type, 2, f"{label}: expected OBJTYPE_STRDATA (2)")
            self.assertEqual(
                raw_bytes,
                EXPECTED_OS_BYTES,
                f"{label}: expected {EXPECTED_OS_BYTES!r}, got {raw_bytes!r}",
            )
            ev = Aml10Evaluator(self.opcodes, self.ssdt, AmlString(raw_bytes))
            branch = ev.call("CHKO", [])
            self.assertEqual(branch, 1, f"{label}: AML \\CHKO took non-NT branch")
            results[label] = (name_seg, data_type, raw_bytes, branch)

        baseline = results["default"]
        for label, value in results.items():
            self.assertEqual(value, baseline, f"{label} diverged from default build mode")

    def test_aml_fixture_negative_controls(self) -> None:
        for bad in (
            "NEONT",
            "",
            "Microsoft Windows",
            "Microsoft Windows NT ",
            "microsoft windows nt",
            "Windows NT",
        ):
            raw = bad.encode("ascii") + b"\x00"
            ev = Aml10Evaluator(self.opcodes, self.ssdt, AmlString(raw))
            self.assertEqual(
                ev.call("CHKO", []),
                0,
                f"expected AML \\CHKO to return 0 for {bad!r}",
            )

    def test_asl_fixture_and_optional_iasl_compile(self) -> None:
        asl_text = ASL_FIXTURE.read_text(encoding="utf-8")
        self.assertIn("Method (MCTH, 2, Serialized)", asl_text)
        self.assertIn("Method (CHKO, 0, NotSerialized)", asl_text)
        self.assertIn('MCTH (\\_OS, "Microsoft Windows NT")', asl_text)

        iasl = shutil.which("iasl")
        if iasl:
            with tempfile.TemporaryDirectory(prefix="ver004-iasl-") as td:
                aml_out = Path(td) / "os_identity.aml"
                subprocess.run(
                    [iasl, "-p", str(aml_out.with_suffix("")), str(ASL_FIXTURE)],
                    check=True,
                    capture_output=True,
                    text=True,
                )
                compiled = aml_out.read_bytes()
                self.assertEqual(
                    Aml10Evaluator(self.opcodes, compiled, AmlString(EXPECTED_OS_BYTES)).call("CHKO", []),
                    1,
                )
                self.assertEqual(
                    Aml10Evaluator(self.opcodes, compiled, AmlString(b"NEONT\x00")).call("CHKO", []),
                    0,
                )

    def test_ssdt_checksum_and_header(self) -> None:
        self.assertEqual(self.ssdt[:4], b"SSDT")
        self.assertEqual(struct.unpack_from("<I", self.ssdt, 4)[0], len(self.ssdt))
        self.assertEqual(sum(self.ssdt) & 0xFF, 0)

    def test_firmware_identity_doc_present(self) -> None:
        doc = COMPAT_DOC.read_text(encoding="utf-8")
        self.assertIn("Microsoft Windows NT", doc)
        self.assertIn("_OS", doc)
        self.assertIn("NEONT_BRANDING", doc)
        self.assertIn("gpszOSName", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
