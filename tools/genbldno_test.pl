use strict;

#
# genbldno_test.pl
#
# Regression test for genbldno.pl (VER-006 / F-01).
#
# Runs genbldno.pl against fixture headers in genbldno_fixtures\ and
# against the real published\sdk\inc\ntverp.h, covering:
#   - the historical /* NT */ comment spelling
#   - the current /* NEONT */ comment spelling (QFE line first)
#   - extra whitespace (tabs, leading whitespace, trailing comment)
#     and a CRLF copy of that fixture
#   - malformed headers: missing build macro, non-numeric build
#     value, missing QFE macro (all must fail loudly, naming the macro)
#   - a missing ntverp.h and a missing SDXROOT (must fail loudly)
#
# The test is plain Perl (no Test::More) so it runs under both a
# modern perl and the in-tree perl 5.005.  All scratch files are
# created under .\__genbldno_test_<pid>\ and removed afterwards.
#
# Usage: perl tools\genbldno_test.pl
# Returns: 0 if every check passed, non-zero otherwise
#

my( $DirSep ) = ( $^O eq "MSWin32" ) ? "\\" : "/";

# locate genbldno.pl and the fixtures relative to this script
my( $ScriptDir ) = $0;
if ( $ScriptDir =~ /^(.*)[\\\/][^\\\/]+$/ ) {
   $ScriptDir = $1;
} else {
   $ScriptDir = ".";
}
my( $GenBldNo )   = &JoinPath( $ScriptDir, "genbldno.pl" );
my( $FixturesDir ) = &JoinPath( $ScriptDir, "genbldno_fixtures" );
my( $RealHeader ) = &JoinPath( $ScriptDir, "..", "published", "sdk", "inc", "ntverp.h" );

my( $TempRoot ) = &JoinPath( ".", "__genbldno_test_$$" );

my( $TestCount ) = 0;
my( $FailCount ) = 0;

END {
   if ( defined( $TempRoot ) && ( $TempRoot ne "" ) ) {
      &RemoveTree( $TempRoot );
   }
}



# ---------------------------------------------------------------- success cases

&RunGoodCase( "real-header",    $RealHeader, 0, "2600", "1106" );
&RunGoodCase( "nt-comment",     &JoinPath( $FixturesDir, "ntverp-nt.h" ), 0, "2600", "1106" );
&RunGoodCase( "neont-comment",  &JoinPath( $FixturesDir, "ntverp-neont.h" ), 0, "2600", "1106" );
&RunGoodCase( "whitespace",     &JoinPath( $FixturesDir, "ntverp-whitespace.h" ), 0, "2601", "1107" );
&RunGoodCase( "whitespace-crlf", &JoinPath( $FixturesDir, "ntverp-whitespace.h" ), 1, "2601", "1107" );



# ---------------------------------------------------------------- failure cases
# (each must exit non-zero and print a diagnostic naming the problem)

&RunBadCase( "missing-build", &JoinPath( $FixturesDir, "ntverp-missing-build.h" ), 0,
             "VER_PRODUCTBUILD", 1 );
&RunBadCase( "nonnumeric-build", &JoinPath( $FixturesDir, "ntverp-nonnumeric-build.h" ), 0,
             "Malformed definition of VER_PRODUCTBUILD", 1 );
&RunBadCase( "missing-qfe", &JoinPath( $FixturesDir, "ntverp-missing-qfe.h" ), 0,
             "VER_PRODUCTBUILD_QFE", 0 );
&RunBadCase( "missing-header", undef, 0, "does not exist", 1 );



# ---------------------------------------------------------------- no SDXROOT

{
   my( $SavedSdxRoot ) = $ENV{ "SDXROOT" };
   delete( $ENV{ "SDXROOT" } );
   my( $Output ) = &RunGenBldNo;
   my( $ExitStatus ) = $?;
   &Check( $ExitStatus != 0, "no-sdxroot: exits non-zero" );
   &Check( index( $Output, "SDXROOT" ) >= 0, "no-sdxroot: diagnostic names SDXROOT" );
   if ( defined( $SavedSdxRoot ) ) {
      $ENV{ "SDXROOT" } = $SavedSdxRoot;
   }
}



# ---------------------------------------------------------------- summary

print( "1..$TestCount\n" );
if ( $FailCount == 0 ) {
   print( "PASS: all $TestCount genbldno checks passed\n" );
   exit( 0 );
} else {
   print( "FAIL: $FailCount of $TestCount genbldno checks failed\n" );
   exit( 1 );
}



#
# Check
#
# Arguments: $Ok, $Description
#
# Purpose: record one TAP-style check result
#
sub Check
{

   my( $Ok, $Description ) = @_;
   $TestCount++;
   if ( $Ok ) {
      print( "ok $TestCount - $Description\n" );
   } else {
      $FailCount++;
      print( "not ok $TestCount - $Description\n" );
   }

}



#
# RunGoodCase
#
# Arguments: $Name, $FixtureFile, $MakeCrlf, $ExpectBuild, $ExpectQfe
#
# Purpose: run genbldno.pl against a copy of $FixtureFile installed as
#          ntverp.h under a scratch SDXROOT; expect exit 0 and exact
#          __bldnum__ / __qfenum__ contents
#
sub RunGoodCase
{

   my( $Name, $FixtureFile, $MakeCrlf, $ExpectBuild, $ExpectQfe ) = @_;

   my( $SdxRoot ) = &SetupCase( $Name, $FixtureFile, $MakeCrlf );
   my( $Output ) = &RunGenBldNo;
   my( $ExitStatus ) = $?;

   &Check( $ExitStatus == 0, "$Name: exits 0" );
   if ( $ExitStatus != 0 ) {
      print( "    genbldno.pl output: $Output\n" );
   }
   &Check( &ReadWholeFile( &JoinPath( $SdxRoot, "__bldnum__" ) ) eq "BUILDNUMBER=$ExpectBuild\n",
           "$Name: __bldnum__ is BUILDNUMBER=$ExpectBuild" );
   &Check( &ReadWholeFile( &JoinPath( $SdxRoot, "__qfenum__" ) ) eq "QFEBUILDNUMBER=$ExpectQfe\n",
           "$Name: __qfenum__ is QFEBUILDNUMBER=$ExpectQfe" );

}



#
# RunBadCase
#
# Arguments: $Name, $FixtureFile (undef for no header at all),
#            $MakeCrlf, $ExpectSubstring, $ExpectNoBldnum
#
# Purpose: run genbldno.pl against a malformed setup; expect a
#          non-zero exit and a diagnostic containing $ExpectSubstring
#
sub RunBadCase
{

   my( $Name, $FixtureFile, $MakeCrlf, $ExpectSubstring, $ExpectNoBldnum ) = @_;

   my( $SdxRoot ) = &SetupCase( $Name, $FixtureFile, $MakeCrlf );
   my( $Output ) = &RunGenBldNo;
   my( $ExitStatus ) = $?;

   &Check( $ExitStatus != 0, "$Name: exits non-zero" );
   &Check( index( $Output, $ExpectSubstring ) >= 0,
           "$Name: diagnostic contains \"$ExpectSubstring\"" );
   if ( $ExpectNoBldnum ) {
      &Check( ! -e &JoinPath( $SdxRoot, "__bldnum__" ), "$Name: no __bldnum__ written" );
   }

}



#
# SetupCase
#
# Arguments: $Name, $FixtureFile (undef for no header at all), $MakeCrlf
#
# Purpose: create the scratch SDXROOT for a case and install the
#          fixture as published\sdk\inc\ntverp.h inside it
#
# Returns: the scratch SDXROOT path (also left in $ENV{SDXROOT})
#
sub SetupCase
{

   my( $Name, $FixtureFile, $MakeCrlf ) = @_;

   my( $SdxRoot ) = &JoinPath( $TempRoot, $Name );
   &MakeDirs( $TempRoot );
   my( $HeaderDir ) = &MakeDirs( $SdxRoot, "published", "sdk", "inc" );

   if ( defined( $FixtureFile ) ) {
      &CopyFile( $FixtureFile, &JoinPath( $HeaderDir, "ntverp.h" ), $MakeCrlf );
   }

   $ENV{ "SDXROOT" } = $SdxRoot;
   return( $SdxRoot );

}



#
# RunGenBldNo
#
# Arguments: none (uses $ENV{SDXROOT})
#
# Purpose: run genbldno.pl once, capturing combined stdout+STDERR;
#          the exit status is left in $? for the caller
#
# Returns: the combined output
#
sub RunGenBldNo
{

   my( $Command ) = "\"$^X\" \"$GenBldNo\" 2>&1";
   my( $Output ) = `$Command`;
   $Output = "" if ( !defined( $Output ) );
   return( $Output );

}



#
# JoinPath
#
# Arguments: one or more path components
#
# Purpose: join path components with the platform directory separator
#
# Returns: the joined path
#
sub JoinPath
{

   my( @Parts ) = @_;
   my( $Path ) = shift( @Parts );
   $Path =~ s/[\\\/]+$//;

   foreach my $Part ( @Parts ) {
      $Part =~ s/^[\\\/]+//;
      $Part =~ s/[\\\/]+$//;
      $Path .= $DirSep . $Part;
   }

   return( $Path );

}



#
# MakeDirs
#
# Arguments: one or more path components
#
# Purpose: create each directory along the joined path
#
# Returns: the full joined path
#
sub MakeDirs
{

   my( @Parts ) = @_;
   my( $Path ) = shift( @Parts );
   if ( ! -d $Path ) {
      mkdir( $Path ) or die( "genbldno_test.pl: cannot create directory $Path: $!" );
   }

   foreach my $Part ( @Parts ) {
      $Path = &JoinPath( $Path, $Part );
      if ( ! -d $Path ) {
         mkdir( $Path ) or die( "genbldno_test.pl: cannot create directory $Path: $!" );
      }
   }

   return( $Path );

}



#
# CopyFile
#
# Arguments: $Source, $Destination, $MakeCrlf
#
# Purpose: copy a file byte-for-byte, optionally rewriting LF line
#          endings as CRLF (to exercise CRLF headers)
#
sub CopyFile
{

   my( $Source, $Destination, $MakeCrlf ) = @_;

   open( my $In, "<$Source" ) or die( "genbldno_test.pl: cannot read $Source: $!" );
   binmode( $In );
   my( $Contents ) = join( "", <$In> );
   close( $In );

   if ( $MakeCrlf ) {
      $Contents =~ s/\r?\n/\r\n/g;
   }

   open( my $Out, ">$Destination" ) or die( "genbldno_test.pl: cannot write $Destination: $!" );
   binmode( $Out );
   print( $Out $Contents );
   close( $Out );

}



#
# ReadWholeFile
#
# Arguments: $FileName
#
# Returns: the file contents, or "" if the file cannot be read
#
sub ReadWholeFile
{

   my( $FileName ) = @_;

   my( $fh );
   if ( !open( $fh, "<$FileName" ) ) {
      return( "" );
   }
   my( $Contents ) = join( "", <$fh> );
   close( $fh );
   return( $Contents );

}



#
# RemoveTree
#
# Arguments: $Path
#
# Purpose: recursively delete a file or directory tree
#
sub RemoveTree
{

   my( $Path ) = @_;

   if ( -d $Path ) {
      if ( opendir( my $Dir, $Path ) ) {
         my( @Entries ) = grep( $_ ne "." && $_ ne "..", readdir( $Dir ) );
         closedir( $Dir );
         foreach my $Entry ( @Entries ) {
            &RemoveTree( &JoinPath( $Path, $Entry ) );
         }
      }
      rmdir( $Path );
   } elsif ( -e $Path ) {
      unlink( $Path );
   }

}
