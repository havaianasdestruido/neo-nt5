use strict;
use warnings;
use File::Spec;
use FindBin qw($RealBin);

#
# genbldno.pl
#
# Arguments: none
#
# Purpose: generate __bldnum__ and __qfenum__ in the source tree from
#          published/sdk/inc/ntverp.h.
#
# Returns: 0 if success, non-zero otherwise
#

my $SdxRoot = $ENV{"SDXROOT"};
$SdxRoot = File::Spec->catdir($RealBin, "..") unless defined($SdxRoot) && length($SdxRoot);

my $VerFile = File::Spec->catfile($SdxRoot, "published", "sdk", "inc", "ntverp.h");
my $BldnumFileName = File::Spec->catfile($SdxRoot, "__bldnum__");
my $QfenumFileName = File::Spec->catfile($SdxRoot, "__qfenum__");

my $BuildNumber = GetNumber($VerFile, "VER_PRODUCTBUILD");
if (!defined($BuildNumber)) {
   print("Failed to generate build number, exiting ...\n");
   exit(1);
}

my $QfeNumber = GetNumber($VerFile, "VER_PRODUCTBUILD_QFE");
if (!defined($QfeNumber)) {
   print("Failed to generate qfe number, exiting ...\n");
   exit(1);
}

if (GenerateNumFile($BldnumFileName, $BuildNumber, "BUILDNUMBER")) {
   print("Failed to generate $BldnumFileName, exiting ...\n");
   exit(1);
}

if (GenerateNumFile($QfenumFileName, $QfeNumber, "QFEBUILDNUMBER")) {
   print("Failed to generate $QfenumFileName, exiting ...\n");
   exit(1);
}

exit(0);


# Parse the numeric replacement value for a named macro in ntverp.h.
sub GetNumber
{
   my ($VerFile, $Macro) = @_;

   if (!-e $VerFile) {
      print("$VerFile does not exist ...\n");
      return undef;
   }

   my $fh;
   if (!open($fh, "<", $VerFile)) {
      print("Failed to open $VerFile: $!\n");
      return undef;
   }

   while (my $line = <$fh>) {
      # VER_PRODUCTBUILD historically carries either branding comment before
      # its numeric value; the value itself, not the comment, is authoritative.
      if ($Macro eq "VER_PRODUCTBUILD"
          && $line =~ /^\s*#\s*define\s+\Q$Macro\E\b\s+(?:\/\*\s*(?:NT|NEONT)\s*\*\/\s*)?([0-9]+)\b/) {
         close($fh);
         return $1;
      }

      if ($Macro ne "VER_PRODUCTBUILD"
          && $line =~ /^\s*#\s*define\s+\Q$Macro\E\b\s+([0-9]+)\b/) {
         close($fh);
         return $1;
      }
   }

   close($fh);
   print("Failed to find a numeric $Macro value in $VerFile ...\n");
   return undef;
}


# Write a build number file in the format "$NumberType=2250\n".
sub GenerateNumFile
{
   my ($NumFileName, $Number, $NumberType) = @_;

   my $fh;
   if (!open($fh, ">", $NumFileName)) {
      print("Failed to write $NumFileName: $!\n");
      return 1;
   }

   if (!print($fh "$NumberType=$Number\n")) {
      print("Failed to write $NumFileName: $!\n");
      close($fh);
      return 1;
   }
   close($fh) or do {
      print("Failed to close $NumFileName: $!\n");
      return 1;
   };

   return 0;
}
