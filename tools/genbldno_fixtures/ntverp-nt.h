/*
 * Fixture for tools/genbldno_test.pl (VER-006 / F-01).
 *
 * Historical spelling: the build number is preceded by the literal
 * NT product comment that the original genbldno.pl required.
 * Expected: BUILDNUMBER=2600, QFEBUILDNUMBER=1106, exit 0.
 */

#define VER_PRODUCTBUILD            /* NT */   2600
#define VER_PRODUCTBUILD_QFE        1106
