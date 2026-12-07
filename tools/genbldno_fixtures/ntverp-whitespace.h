/*
 * Fixture for tools/genbldno_test.pl (VER-006 / F-01).
 *
 * Extra whitespace everywhere: tabs, leading whitespace before the
 * directive, no space around the comment, and a trailing comment
 * after the value.  The values differ from the real header (2601 /
 * 1107) to prove the parser returns the macro value, not a constant.
 * The test runner also exercises a CRLF copy of this fixture.
 * Expected: BUILDNUMBER=2601, QFEBUILDNUMBER=1107, exit 0.
 */

	#define	VER_PRODUCTBUILD	/*NEONT*/	2601 /* build */
#define VER_PRODUCTBUILD_QFE		  1107
