/*
 * Fixture for tools/genbldno_test.pl (VER-006 / F-01).
 *
 * Malformed header: the QFE macro is not defined at all.
 * Expected: exit non-zero, diagnostic naming VER_PRODUCTBUILD_QFE.
 */

#define VER_PRODUCTBUILD            /* NEONT */   2600
