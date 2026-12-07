/*
 * ACPI 1.0b-compatible \_OS firmware identity fixture (VER-004 / F-06).
 *
 * NT 5.1's amlinew interpreter implements ACPI 1.0b integer-only LEqual
 * (base/busdrv/acpi/driver/amlinew/type2op.c, LogOp2 validates "II"), so
 * firmware DSDTs targeting Windows NT/2000/XP compare \_OS byte-by-byte
 * through buffers (the standard MCTH pattern) rather than passing string
 * objects directly to LEqual.
 *
 * Expected evaluation of \CHKO:
 *   - Returns One (1) when \_OS equals "Microsoft Windows NT".
 *   - Returns Zero (0) for any other \_OS string (e.g. "NEONT").
 */
DefinitionBlock ("os_identity.aml", "SSDT", 1, "NEONT ", "OSIDTEST", 1)
{
    Method (MCTH, 2, Serialized)
    {
        If (LNotEqual (SizeOf (Arg0), SizeOf (Arg1)))
        {
            Return (Zero)
        }

        Add (SizeOf (Arg0), One, Local0)
        Name (BUF0, Buffer (Local0) {})
        Name (BUF1, Buffer (Local0) {})
        Store (Arg0, BUF0)
        Store (Arg1, BUF1)

        While (Local0)
        {
            Decrement (Local0)
            If (LNotEqual (DerefOf (Index (BUF0, Local0)),
                           DerefOf (Index (BUF1, Local0))))
            {
                Return (Zero)
            }
        }

        Return (One)
    }

    Method (CHKO, 0, NotSerialized)
    {
        If (MCTH (\_OS, "Microsoft Windows NT"))
        {
            Return (One)
        }
        Else
        {
            Return (Zero)
        }
    }
}
