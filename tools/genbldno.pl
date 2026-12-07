use strict;
use IO::File;
use File::Spec;
use File::Basename qw(dirname);
use Cwd qw(abs_path);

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
#          The build and QFE numbers are parsed from ntverp.h by macro
#          value, not by comment text: the branding comment (/* NT */ or
#          /* NEONT */) is ignored, as is any other comment on the line.
#          A missing macro, or a macro with an empty/non-numeric/zero
#          value, is a loud failure (non-zero exit), never a silent zero.
#
#          The version header is read from %SDXROOT%\published\sdk\inc\
#          ntverp.h, falling back to %SDXROOT%\public\sdk\inc\ntverp.h
#          when the published tree is absent. If SDXROOT is not set, the
#          repository root (the parent of this script's tools/ directory)
#          is used, so `perl tools/genbldno.pl` works from a plain
#          checkout without a build environment.
#
# Returns: 0 if success, non-zero otherwise
#

my( $SdxRoot ) = $ENV{ "SDXROOT" };
if ( ! defined( $SdxRoot ) || $SdxRoot eq "" ) {
   $SdxRoot = dirname( dirname( abs_path( __FILE__ ) ) );
}

my( $BuildNumber, $QfeNumber );
my( $BldnumFileName ) = File::Spec->catfile( $SdxRoot, "__bldnum__" );
my( $QfenumFileName ) = File::Spec->catfile( $SdxRoot, "__qfenum__" );

# use unless as GetBuildNumber returns zero on failure
unless ( $BuildNumber = &GetBuildNumber ) {
   print( "Failed to generate build number, exiting ...\n" );
   exit( 1 );
}

# use if as GenerateBldnumFile returns zero for success
if ( &GenerateNumFile( $BldnumFileName, $BuildNumber, "BUILDNUMBER" ) ) {
   print( "Failed to generate $BldnumFileName, exiting ...\n" );
   exit( 1 );
}


# use unless as GetQfeNumber returns zero on failure
unless ( $QfeNumber = &GetQfeNumber ) {
   print( "Failed to generate qfe number, exiting ...\n" );
   exit( 1 );
}

# Generate the qfe number file from ntverp.h
if ( &GenerateNumFile( $QfenumFileName, $QfeNumber, "QFEBUILDNUMBER" ) ) {
   print( "Failed to generate $QfenumFileName, exiting ...\n" );
   exit( 1 );
}

# if we're here, we returned successfully
exit( 0 );



#
# FindVersionFile
#
# Arguments: none
#
# Purpose: locate ntverp.h under SDXROOT, preferring the published tree
#          and falling back to the public tree
#
# Returns: the path to ntverp.h if found, undef otherwise
#
sub FindVersionFile
{

   my( $Published ) = File::Spec->catfile( $SdxRoot, "published", "sdk", "inc", "ntverp.h" );
   if ( -e $Published ) {
      return( $Published );
   }

   my( $Public ) = File::Spec->catfile( $SdxRoot, "public", "sdk", "inc", "ntverp.h" );
   if ( -e $Public ) {
      return( $Public );
   }

   print( "Failed to find ntverp.h: neither $Published nor $Public exists ...\n" );
   return( undef );

}



#
# FindMacroValue
#
# Arguments: $VerFile, $MacroName
#
# Purpose: parse a numeric #define value from ntverp.h by value, not by
#          comment text. Comments (/* ... */ and // ...) are stripped
#          before matching, so /* NT */, /* NEONT */, no comment, and
#          trailing comments all parse identically. Extra whitespace,
#          tabs, and a parenthesised value are accepted.
#
# Returns: ( $Value, undef ) on success, ( undef, $Error ) on failure
#
sub FindMacroValue
{

   my( $VerFile, $MacroName ) = @_;

   if ( ! -e $VerFile ) {
      return( undef, "$VerFile does not exist" );
   }

   my $fh = new IO::File $VerFile, "r";
   if ( ! defined( $fh ) ) {
      return( undef, "Failed to open $VerFile" );
   }

   my( $ThisLine, $SawMacroLine );
   while ( $ThisLine = <$fh> ) {
      # Strip comments so the branding comment cannot affect parsing.
      my( $Code ) = $ThisLine;
      $Code =~ s{/\*.*?\*/}{ }g;
      $Code =~ s{//.*$}{ };

      # Match: #define MACRO <value>
      # The \b after the macro name keeps VER_PRODUCTBUILD from
      # matching the VER_PRODUCTBUILD_QFE line (and vice versa).
      if ( $Code =~ /^\s*#\s*define\s+\Q$MacroName\E\b\s*(\S+)\s*$/ ) {
         my( $Value ) = $1;
         $Value =~ s/^\(//;
         $Value =~ s/\)$//;
         undef( $fh );
         if ( $Value !~ /^\d+$/ ) {
            return( undef, "Macro $MacroName in $VerFile has a non-numeric value '$Value'" );
         }
         if ( $Value == 0 ) {
            return( undef, "Macro $MacroName in $VerFile has an invalid zero value" );
         }
         return( $Value, undef );
      }

      # Remember a macro line with no parseable value so the error
      # below names the offending line instead of a bare "not found".
      if ( $Code =~ /^\s*#\s*define\s+\Q$MacroName\E\b/ ) {
         $SawMacroLine = $ThisLine;
      }
   }
   undef( $fh );

   if ( defined( $SawMacroLine ) ) {
      return( undef, "Macro $MacroName in $VerFile has no numeric value: $SawMacroLine" );
   }
   return( undef, "Failed to find $MacroName in $VerFile" );

}



#
# GetBuildNumber
#
# Arguments: none
#
# Purpose: parse ntverp.h from published, return the build number
#
# Returns: the build number if successful, zero otherwise
#
sub GetBuildNumber
{

   my( $VerFile ) = &FindVersionFile;
   return( 0 ) if ( ! defined( $VerFile ) );

   my( $Value, $Error ) = &FindMacroValue( $VerFile, "VER_PRODUCTBUILD" );
   if ( defined( $Error ) ) {
      print( "$Error ...\n" );
      return( 0 );
   }
   return( $Value );

}



#
# GetQfeNumber
#
# Arguments: none
#
# Purpose: parse ntverp.h from published, return the qfe number
#
# Returns: the qfe number if successful, zero otherwise
#
sub GetQfeNumber
{

   my( $VerFile ) = &FindVersionFile;
   return( 0 ) if ( ! defined( $VerFile ) );

   my( $Value, $Error ) = &FindMacroValue( $VerFile, "VER_PRODUCTBUILD_QFE" );
   if ( defined( $Error ) ) {
      print( "$Error ...\n" );
      return( 0 );
   }
   return( $Value );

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
   print( "Failed to write $NumFileName ..." );
   return( 1 );

}
