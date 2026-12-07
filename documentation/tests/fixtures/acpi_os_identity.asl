/* Minimal AML/ASL fixture for the firmware-visible _OS identity contract. */
DefinitionBlock ("", "SSDT", 2, "NEONT", "OSIDTEST", 0x00000001)
{
    Scope (\_SB)
    {
        Method (OSOK, 0, NotSerialized)
        {
            If (\_OS == "Microsoft Windows NT")
            {
                Return (One)
            }

            Return (Zero)
        }
    }
}
