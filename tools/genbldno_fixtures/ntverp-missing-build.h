/*
 * Fixture for tools/genbldno_test.pl (VER-006 / F-01).
 *
 * Malformed header: the build macro is not defined at all.
 * Expected: exit non-zero, diagnostic naming VER_PRODUCTBUILD.
 */

#define VER_PRODUCTBUILD_QFE        1106
