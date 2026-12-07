use strict;
use warnings;
use File::Copy qw(copy);
use File::Path qw(make_path);
use File::Spec;
use File::Temp qw(tempdir);
use Test::More;

my $TestDir = File::Spec->rel2abs(File::Spec->curdir());
my ($Volume, $Dirs) = File::Spec->splitpath(File::Spec->rel2abs(__FILE__));
$TestDir = File::Spec->catpath($Volume, $Dirs, "");
my $Script = File::Spec->catfile($TestDir, "..", "..", "genbldno.pl");
my $FixtureDir = File::Spec->catdir($TestDir, "fixtures");

sub run_fixture
{
   my ($fixture) = @_;
   my $root = tempdir(CLEANUP => 1);
   my $headerDir = File::Spec->catdir($root, "published", "sdk", "inc");
   make_path($headerDir);
   copy(File::Spec->catfile($FixtureDir, $fixture),
        File::Spec->catfile($headerDir, "ntverp.h")) or die "copy fixture: $!";

   local $ENV{SDXROOT} = $root;
   open(my $output, "-|", $^X, $Script) or die "run $Script: $!";
   my $text = do { local $/; <$output> };
   close($output);
   my $status = $? >> 8;
   return ($root, $status, $text);
}

for my $fixture ("nt-comment.h", "neont-comment.h") {
   my ($root, $status, $text) = run_fixture($fixture);
   is($status, 0, "$fixture exits successfully") or diag($text);

   my $buildFile = File::Spec->catfile($root, "__bldnum__");
   my $qfeFile = File::Spec->catfile($root, "__qfenum__");
   open(my $build, "<", $buildFile) or die "open $buildFile: $!";
   is(do { local $/; <$build> }, "BUILDNUMBER=2600\n", "$fixture emits build value, not comment text");
   close($build);
   open(my $qfe, "<", $qfeFile) or die "open $qfeFile: $!";
   is(do { local $/; <$qfe> }, "QFEBUILDNUMBER=1106\n", "$fixture emits QFE value");
   close($qfe);
}

my (undef, $badStatus, $badOutput) = run_fixture("malformed.h");
ok($badStatus != 0, "malformed build macro fails") or diag($badOutput);
like($badOutput, qr/Failed to find a numeric VER_PRODUCTBUILD value/, "malformed macro reports missing numeric value");

my (undef, $missingStatus, $missingOutput) = run_fixture("missing-build.h");
ok($missingStatus != 0, "missing build macro fails") or diag($missingOutput);
like($missingOutput, qr/Failed to find a numeric VER_PRODUCTBUILD value/, "missing macro reports the expected failure");

done_testing();
