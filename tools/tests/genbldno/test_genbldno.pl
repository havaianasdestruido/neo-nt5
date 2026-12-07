#
# test_genbldno.pl — regression tests for tools/genbldno.pl (VER-006 / F-01)
#
# Run from anywhere with Perl (Test::More is a core module):
#   perl tools/tests/genbldno/test_genbldno.pl
# or:
#   prove tools/tests/genbldno/test_genbldno.pl
#
# Each case runs the real genbldno.pl as a subprocess against a temporary
# SDXROOT containing a fixture ntverp.h, and checks the exit code plus the
# generated __bldnum__ / __qfenum__ contents.
#

use strict;
use warnings;
use Test::More;
use File::Spec;
use File::Path qw(make_path remove_tree);
use File::Temp qw(tempdir);
use File::Basename qw(dirname);
use Cwd qw(abs_path);

my $TestDir = dirname( abs_path( __FILE__ ) );
my $RepoRoot = dirname( dirname( dirname( $TestDir ) ) );
my $Script = File::Spec->catfile( $RepoRoot, "tools", "genbldno.pl" );
my $Fixtures = File::Spec->catdir( $TestDir, "fixtures" );

ok( -f $Script, "genbldno.pl exists at $Script" );

sub slurp {
   my( $Path ) = @_;
   open( my $fh, "<", $Path ) or return undef;
   local $/;
   my( $Data ) = <$fh>;
   close( $fh );
   return $Data;
}

# Run genbldno.pl with the given SDXROOT (undef = unset). Returns
# ( exit_code, combined_output ).
sub run_genbldno {
   my( $SdxRoot ) = @_;
   my $Out;
   {
      local $ENV{ "SDXROOT" } = $SdxRoot;
      delete $ENV{ "SDXROOT" } if ( ! defined( $SdxRoot ) );
      $Out = qx{perl "$Script" 2>&1};
   }
   my $Exit = $? >> 8;
   return( $Exit, $Out );
}

# Build a temporary SDXROOT whose published/sdk/inc/ntverp.h is the
# named fixture. Returns the SDXROOT path.
sub make_sdxroot {
   my( $FixtureName ) = @_;
   my $Dir = tempdir( CLEANUP => 1 );
   my $IncDir = File::Spec->catdir( $Dir, "published", "sdk", "inc" );
   make_path( $IncDir );
   my $Fixture = File::Spec->catfile( $Fixtures, $FixtureName );
   open( my $in, "<", $Fixture ) or die "cannot read $Fixture: $!";
   open( my $out, ">", File::Spec->catfile( $IncDir, "ntverp.h" ) ) or die "cannot write fixture: $!";
   while ( my $Line = <$in> ) { print( $out $Line ); }
   close( $in );
   close( $out );
   return $Dir;
}

sub read_num_file {
   my( $SdxRoot, $Name ) = @_;
   return slurp( File::Spec->catfile( $SdxRoot, $Name ) );
}

# --- Good headers: exit 0 and 2600/1106 ---------------------------------

for my $Fixture ( qw( ntverp-nt.h ntverp-neont.h ntverp-nocomment.h ntverp-whitespace.h ) ) {
   my $SdxRoot = make_sdxroot( $Fixture );
   my( $Exit, $Out ) = run_genbldno( $SdxRoot );
   is( $Exit, 0, "$Fixture: exit 0" );
   is( read_num_file( $SdxRoot, "__bldnum__" ), "BUILDNUMBER=2600\n", "$Fixture: __bldnum__ is 2600" );
   is( read_num_file( $SdxRoot, "__qfenum__" ), "QFEBUILDNUMBER=1106\n", "$Fixture: __qfenum__ is 1106" );
}

# --- The real checked-in header ------------------------------------------

{
   my( $Exit, $Out ) = run_genbldno( $RepoRoot );
   is( $Exit, 0, "real published/sdk/inc/ntverp.h: exit 0" );
   is( read_num_file( $RepoRoot, "__bldnum__" ), "BUILDNUMBER=2600\n", "real header: __bldnum__ is 2600" );
   is( read_num_file( $RepoRoot, "__qfenum__" ), "QFEBUILDNUMBER=1106\n", "real header: __qfenum__ is 1106" );
   unlink( File::Spec->catfile( $RepoRoot, "__bldnum__" ) );
   unlink( File::Spec->catfile( $RepoRoot, "__qfenum__" ) );
}

# --- Malformed headers: loud failure, no output files ---------------------

for my $Fixture ( qw( ntverp-missing.h ntverp-empty.h ntverp-nonnumeric.h ) ) {
   my $SdxRoot = make_sdxroot( $Fixture );
   my( $Exit, $Out ) = run_genbldno( $SdxRoot );
   isnt( $Exit, 0, "$Fixture: non-zero exit" );
   like( $Out, qr/VER_PRODUCTBUILD/, "$Fixture: error names VER_PRODUCTBUILD" );
   ok( ! defined( read_num_file( $SdxRoot, "__bldnum__" ) ), "$Fixture: no __bldnum__ written" );
}

# --- public/ fallback when published/ is absent ---------------------------

{
   my $Dir = tempdir( CLEANUP => 1 );
   my $IncDir = File::Spec->catdir( $Dir, "public", "sdk", "inc" );
   make_path( $IncDir );
   my $Fixture = File::Spec->catfile( $Fixtures, "ntverp-neont.h" );
   open( my $in, "<", $Fixture ) or die "cannot read $Fixture: $!";
   open( my $out, ">", File::Spec->catfile( $IncDir, "ntverp.h" ) ) or die "cannot write fixture: $!";
   while ( my $Line = <$in> ) { print( $out $Line ); }
   close( $in );
   close( $out );
   my( $Exit, $Out ) = run_genbldno( $Dir );
   is( $Exit, 0, "public/ fallback: exit 0" );
   is( read_num_file( $Dir, "__bldnum__" ), "BUILDNUMBER=2600\n", "public/ fallback: __bldnum__ is 2600" );
}

# --- SDXROOT unset: fall back to the repository root ----------------------

{
   my $Bldnum = File::Spec->catfile( $RepoRoot, "__bldnum__" );
   my $Qfenum = File::Spec->catfile( $RepoRoot, "__qfenum__" );
   my $PriorBldnum = slurp( $Bldnum );
   my $PriorQfenum = slurp( $Qfenum );
   my( $Exit, $Out ) = run_genbldno( undef );
   is( $Exit, 0, "SDXROOT unset: exit 0 (repository-root fallback)" );
   is( read_num_file( $RepoRoot, "__bldnum__" ), "BUILDNUMBER=2600\n", "SDXROOT unset: __bldnum__ is 2600" );
   # Restore the tree exactly as the test found it.
   if ( defined( $PriorBldnum ) ) {
      open( my $fh, ">", $Bldnum ) or die "cannot restore $Bldnum: $!";
      print( $fh $PriorBldnum );
      close( $fh );
   } else {
      unlink( $Bldnum );
   }
   if ( defined( $PriorQfenum ) ) {
      open( my $fh, ">", $Qfenum ) or die "cannot restore $Qfenum: $!";
      print( $fh $PriorQfenum );
      close( $fh );
   } else {
      unlink( $Qfenum );
   }
}

done_testing();
