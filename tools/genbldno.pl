use strict;
use IO::File;

#
# genbldno.pl
#
# Arguments: none
#
# Purpose: generate a file called __bldnum__ and binplace to the source tree.
#          the contents of this file will be a reference to the master build
#          build number as specified by %SDXROOT%\published\sdk\inc\ntverp.h
#          in the form "BUILDNUMBER=2257\n"
#
# The build and QFE numbers are parsed from ntverp.h by macro value
# (#define VER_PRODUCTBUILD / VER_PRODUCTBUILD_QFE), not from the
# branding comment that precedes the value.  The historical
# "/* NT */" spelling, the current "/* NEONT */" spelling, any other
# /* ... */ comment, or no comment at all are all accepted, because
# that comment is display branding, not part of the machine-readable
# value (VER-006 / F-01).  A missing or non-numeric macro is a hard
# error: the macro name is reported on STDERR and the script exits
# non-zero instead of guessing a number.
#
# Regression fixtures and a test runner live next to this script:
# tools\genbldno_test.pl and tools\genbldno_fixtures\.
#
# Returns: 0 if success, non-zero otherwise
#

my( $DirSep ) = ( $^O eq "MSWin32" ) ? "\\" : "/";

my( $SdxRoot ) = $ENV{ "SDXROOT" };
if ( !defined( $SdxRoot ) || ( $SdxRoot eq "" ) ) {
   print( STDERR "genbldno.pl: SDXROOT environment variable is not set, exiting ...\n" );
   exit( 1 );
}

my( $BuildNumber, $QfeNumber );
my( $BldnumFileName ) = &JoinPath( $SdxRoot, "__bldnum__" );
my( $QfenumFileName ) = &JoinPath( $SdxRoot, "__qfenum__" );

# use defined as GetBuildNumber returns undef on failure
# (a build/QFE number of 0 is a legitimate, defined value)
unless ( defined( $BuildNumber = &GetBuildNumber ) ) {
   print( STDERR "Failed to generate build number, exiting ...\n" );
   exit( 1 );
}

# use if as GenerateNumFile returns zero for success
if ( &GenerateNumFile( $BldnumFileName, $BuildNumber, "BUILDNUMBER" ) ) {
   print( STDERR "Failed to generate $BldnumFileName, exiting ...\n" );
   exit( 1 );
}

# use defined as GetQfeNumber returns undef on failure
unless ( defined( $QfeNumber = &GetQfeNumber ) ) {
   print( STDERR "Failed to generate qfe number, exiting ...\n" );
   exit( 1 );
}

# Generate the qfe number file from ntverp.h
if ( &GenerateNumFile( $QfenumFileName, $QfeNumber, "QFEBUILDNUMBER" ) ) {
   print( STDERR "Failed to generate $QfenumFileName, exiting ...\n" );
   exit( 1 );
}

# if we're here, we returned successfully
exit( 0 );



#
# JoinPath
#
# Arguments: one or more path components
#
# Purpose: join path components with the platform directory separator,
#          tolerating redundant separators at the component edges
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
# GetVerFileName
#
# Arguments: none
#
# Purpose: return the path of the version header in the published tree
#
# Returns: the ntverp.h path under %SDXROOT%
#
sub GetVerFileName
{

   return( &JoinPath( $SdxRoot, "published", "sdk", "inc", "ntverp.h" ) );

}



#
# GetBuildNumber
#
# Arguments: none
#
# Purpose: parse ntverp.h from published, return the build number
#
# Returns: the build number if successful, undef otherwise
#
sub GetBuildNumber
{

   return( &GetMacroNumber( "VER_PRODUCTBUILD" ) );

}



#
# GetQfeNumber
#
# Arguments: none
#
# Purpose: parse ntverp.h from published, return the qfe number
#
# Returns: the qfe number if successful, undef otherwise
#
sub GetQfeNumber
{

   return( &GetMacroNumber( "VER_PRODUCTBUILD_QFE" ) );

}



#
# GetMacroNumber
#
# Arguments: $MacroName (e.g. "VER_PRODUCTBUILD")
#
# Purpose: parse ntverp.h from published, return the numeric value of
#          the given #define macro.  The value is taken from the macro
#          body itself; any /* ... */ comment before or after the value
#          (/* NT */, /* NEONT */, anything else, or no comment) and any
#          amount of whitespace, including CRLF line endings, is
#          accepted.  The macro name must be followed by a word
#          boundary, so VER_PRODUCTBUILD never matches the
#          VER_PRODUCTBUILD_QFE line (and vice versa).
#
# Returns: the macro value as a string (preserving leading zeros) if
#          successful, undef otherwise.  Every failure is reported on
#          STDERR naming the macro, distinguishing a missing header, a
#          missing macro, and a present-but-malformed (non-numeric)
#          macro definition.
#
sub GetMacroNumber
{

   my( $MacroName ) = @_;
   my( $VerFile ) = &GetVerFileName;

   # find the file
   if ( ! -e $VerFile ) {
      print( STDERR "$VerFile does not exist ...\n" );
      return( undef );
   }

   # open the file
   my( $fh );
   if ( !defined( $fh = new IO::File $VerFile, "r" ) ) {
      print( STDERR "Failed to open $VerFile ...\n" );
      return( undef );
   }

   my( $DefinePattern ) = qr/^\s*#define\s+$MacroName\b/;
   my( $ValuePattern )  = qr/^\s*#define\s+$MacroName\b\s*(?:\/\*.*?\*\/\s*)*(\d+)\s*(?:\/\*.*?\*\/)?\s*$/;

   # read through the file
   my( $ThisLine );
   while ( $ThisLine = <$fh> ) {
      # see if this is the numeric defining line for this macro
      if ( $ThisLine =~ $ValuePattern ) {
         # $1 is now the macro value
         my( $Value ) = $1;
         undef( $fh );
         return( $Value );
      }
      # see if this macro is defined here in some other form
      if ( $ThisLine =~ $DefinePattern ) {
         # the macro is defined on this line, but not as a plain
         # number: fail loudly instead of scanning on for a guess
         my( $OffendingLine ) = $ThisLine;
         $OffendingLine =~ s/^\s+//;
         $OffendingLine =~ s/\s+$//;
         undef( $fh );
         print( STDERR "Malformed definition of $MacroName in $VerFile: $OffendingLine\n" );
         return( undef );
      }
   }
   undef( $fh );

   # if we're here, we didn't find the macro in the VerFile
   print( STDERR "Failed to find a definition of $MacroName in $VerFile ...\n" );
   return( undef );

}



#
# GenerateNumFile
#
# Arguments: $NumFileName, $Number, $NumberType
#
# Purpose: write the build number to the binplaced build number file, in
#          the following format: "$NumberType=2250"
#
# Returns: 0 if successful, non-zero otherwise
#
sub GenerateNumFile
{

   # get passed args
   my( $NumFileName, $Number, $NumberType ) = @_;

   # open the file for write
   if ( defined( my $fh = new IO::File $NumFileName, "w" ) ) {
      print( $fh "$NumberType=$Number\n" );
      # success
      undef( $fh );
      return( 0 );
   }

   # if we're here, we didn't create the file
   print( STDERR "Failed to write $NumFileName ...\n" );
   return( 1 );

}
