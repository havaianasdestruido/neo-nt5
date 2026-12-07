/*
 * Fixture for tools/genbldno_test.pl (VER-006 / F-01).
 *
 * Current branding spelling, as in the real ntverp.h.  The QFE line
 * deliberately precedes the build line, so looking up the build
 * macro must skip the QFE macro (word-boundary check).
 * Expected: BUILDNUMBER=2600, QFEBUILDNUMBER=1106, exit 0.
 */

#define VER_PRODUCTBUILD_QFE        1106
#define VER_PRODUCTBUILD            /* NEONT */   2600
