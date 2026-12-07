/*
 * Fixture for tools/genbldno_test.pl (VER-006 / F-01).
 *
 * Malformed header: the build macro is defined, but its value is a
 * symbolic name rather than a number.
 * Expected: exit non-zero, "Malformed definition of VER_PRODUCTBUILD".
 */

#define VER_PRODUCTBUILD            /* NEONT */   UNDEFINED_BUILD_VALUE
#define VER_PRODUCTBUILD_QFE        1106
