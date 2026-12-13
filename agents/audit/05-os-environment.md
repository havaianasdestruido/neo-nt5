# bug: default OS=NEONT breaks existing Windows_NT batch branches

Status: **fixed in `arena/4c716a9b-neo-nt5` (VER-003)** — never published, because repository Issues are disabled. Local finding A05.

## Summary

Branding changes a machine-consumed OS environment discriminator, causing checked-in NT batch wrappers to select their non-NT paths.

## Evidence and reproduction

`base/subsys/sm/server/sminit.c:1562–1577`:

```c
        if (ValueData == NULL) {
#if NEONT_BRANDING
            ValueData = L"NEONT";
#else
            ValueData = L"Windows_NT";
#endif
        }

        RtlInitUnicodeString( &ValueName, L"OS" );
        Status = NtSetValueKey( Key,
                                &ValueName,
                                0,
                                REG_SZ,
                                ValueData,
                                (wcslen( ValueData ) + 1) * sizeof( WCHAR )
                              );
```

`tools/x86/perl/bin/pl2bat.bat:1–10`:

```bat
@rem = '--*-Perl-*--
@echo off
if "%OS%" == "Windows_NT" goto WinNT
perl -x -S "%0" %1 %2 %3 %4 %5 %6 %7 %8 %9
goto endofperl
:WinNT
perl -x -S "%0" %*
if NOT "%COMSPEC%" == "%SystemRoot%\system32\cmd.exe" goto endofperl
if %errorlevel% == 9009 echo You do not have Perl in your PATH.
goto endofperl
```

`inetcore/outlookexpress/prop.bat:1–8`:

```bat
@echo off

::
:: First we must test the OS.
:: NT provides command line extensions we need
::
if not "%OS%"=="Windows_NT" goto e_badplt

```

Static producer/consumer trace: default NEONT_BRANDING is 1 (`sminit.c:39–41`), producing `OS=NEONT`; the batch comparisons shown require `Windows_NT`. The Perl wrapper then passes only `%1` through `%9` instead of `%*`; Outlook Express propagation immediately takes `e_badplt`. Expected: branding must not invalidate OS capability detection. This is independent of A03: it remains after the pointer is initialized.

## Root cause

A stable compatibility token was treated as a display brand. Consumers use it as a Windows NT platform contract.

## Impact and severity

**Medium** — OS environment / tool compatibility.

## Recommended fix

Keep OS=Windows_NT independently of branding. Expose display branding through a separate variable/value instead of changing this discriminator.

## Acceptance criteria

- [x] Both branding build modes preserve the Windows_NT environment discriminator.
- [x] With more than nine arguments the Perl batch wrapper selects the NT forwarding branch.
- [x] Checked-in OS-gated batch scripts do not reject the branded OS.

## Resolution (2026-12-07)

`base/subsys/sm/server/sminit.c`: `SmpCreateDynamicEnvironmentVariables` writes
`OS=Windows_NT` unconditionally, before and independently of the optional `Branding`
registry value. Branding, when present, is published only as the new display-only
`NEONT_BRAND` variable and never as a platform discriminator; SMSS no longer defaults
`NEONT_BRANDING` in either of its former copies.

`tools/checkosbrand.pl` is the enforcement gate (`makefil0`: `check_os_brand`, and
`.github/workflows/source-checks.yml`). It fails on the pre-fix `sminit.c` and passes on
the fixed tree, and it rejects any future batch comparison of `%OS%` against a branded
literal. The 42 in-tree `%OS%==` consumers needed no change: they already test
`Windows_NT`, which the producer now emits again.

Not verified: no Windows build, no boot, no `cmd.exe` execution in this sandbox.
