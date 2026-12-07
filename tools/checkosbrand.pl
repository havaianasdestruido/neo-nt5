use strict;
use File::Find;

#
# checkosbrand.pl
#
# Arguments: optional source-tree root (default: the current directory).
#
# Purpose: enforce the VER-003 contract that the machine-readable platform
#          identity never carries display branding:
#
#          1. SMSS writes OS=Windows_NT unconditionally, and that write does
#             not branch on NEONT_BRANDING.
#          2. SMSS publishes display branding under a separate name
#             (NEONT_BRAND) so nothing has to read it from OS.
#          3. No C/C++ source pairs the OS value name with a branded literal,
#             and no batch file compares %OS% against one.
#
#          This is a source-consistency gate, NOT a build: it never invokes the
#          compiler and it does not prove that the tree compiles or boots.
#
# Returns: 0 when the contract holds; 1 with one diagnostic per violation.
#

my $Root = @ARGV ? $ARGV[0] : ".";
my @Errors;
my ( $Sources, $Batches ) = ( 0, 0 );

# Checked-in binaries, generated output and external SDK drops.
my %Prune = map { $_ => 1 } qw( .git tools/x86 tools/win64 sdktools published );

sub IsPruned {
    my ( $Path ) = @_;
    foreach my $Skip ( keys %Prune ) {
        return 1 if $Path =~ m{\A(?:\./)?\Q$Skip\E(?:/|\z)};
    }
    return 0;
}

sub Slurp {
    my ( $Path ) = @_;
    local $/;
    open( my $Fh, "<", $Path ) or return undef;
    binmode( $Fh );
    my $Text = <$Fh>;
    close( $Fh );
    return $Text;
}

#
# Rule 1 and 2 - the SMSS OS write and the separate display-branding value.
#

my $Sminit = "base/subsys/sm/server/sminit.c";
my $SminitPath = ( $Root eq "." || $Root eq "./" ) ? $Sminit : "$Root/$Sminit";
my $Smss = Slurp( $SminitPath );

if ( !defined( $Smss ) ) {
    push( @Errors, "$Sminit: missing, so the OS environment contract cannot be verified" );
}
else {
    my $Offset = index( $Smss, 'L"OS"' );
    if ( $Offset < 0 ) {
        push( @Errors, "$Sminit: no OS environment value is written" );
    }
    else {
        # The literal is assigned to ValueData just above the value name and
        # passed to NtSetValueKey just below it; examine the whole write.
        my $From = $Offset > 480 ? $Offset - 480 : 0;
        my $Span = substr( $Smss, $From, 1120 );
        if ( $Span !~ /L"Windows_NT"/ ) {
            push( @Errors, "$Sminit: the OS environment value is not L\"Windows_NT\"" );
        }
        if ( $Span =~ /NEONT_BRANDING/ ) {
            push( @Errors, "$Sminit: the OS environment value still depends on NEONT_BRANDING" );
        }
    }

    # The write has to be the literal itself, not a variable that could be
    # repointed later by the Branding block.
    if ( $Smss !~ /ValueData\s*=\s*L"Windows_NT"\s*;/ ) {
        push( @Errors, "$Sminit: OS is not assigned the L\"Windows_NT\" literal directly" );
    }

    if ( $Smss !~ /L"NEONT_BRAND"/ ) {
        push( @Errors, "$Sminit: display branding is not published as NEONT_BRAND" );
    }

    # The branding toggle must not decide anything in SMSS (comments are not
    # directives, so only preprocessor lines count).
    if ( $Smss =~ /^\s*#\s*(?:if|ifdef|ifndef|elif)\b[^\n]*NEONT_BRANDING/m ) {
        push( @Errors, "$Sminit: SMSS still branches on the NEONT_BRANDING toggle" );
    }
}

#
# Rule 3 - source and batch consumers of the OS value.
#

my ( @Candidates, @Batches );
find(
    {
        no_chdir => 1,
        wanted   => sub {
            my $Path = $File::Find::name;
            if ( -d $Path ) {
                $File::Find::prune = 1 if IsPruned( $Path );
                return;
            }
            push( @Candidates, $Path ) if $Path =~ /\.( c|cpp|cxx|h|hpp|hxx|inc )\z/x;
            push( @Batches,    $Path ) if $Path =~ /\.( bat|cmd )\z/x;
        },
    },
    $Root
);

foreach my $Path ( sort @Candidates ) {
    next if $Path =~ m{\Q$Sminit\E\z};
    my $Text = Slurp( $Path );
    next if !defined( $Text );
    $Sources++;

    my $LineNo = 0;
    foreach my $Line ( split( /\n/, $Text ) ) {
        $LineNo++;
        next unless $Line =~ /L"OS"/;
        next unless $Line =~ /NEONT/i;
        push( @Errors, "$Path:$LineNo: pairs the OS value name with a branded literal" );
    }
}

foreach my $Path ( sort @Batches ) {
    my $Text = Slurp( $Path );
    next if !defined( $Text );
    $Batches++;

    my $LineNo = 0;
    foreach my $Line ( split( /\n/, $Text ) ) {
        $LineNo++;
        next unless $Line =~ /%OS%/;
        next unless $Line =~ /==/;
        while ( $Line =~ /"([^"]*)"/g ) {
            my $Literal = $1;
            next unless $Literal =~ /NEONT/i;
            push( @Errors, "$Path:$LineNo: compares %OS% against the branded literal \"$Literal\"" );
        }
    }
}

if ( @Errors ) {
    print STDERR "$_\n" foreach @Errors;
    print STDERR "checkosbrand: " . scalar( @Errors ) . " problem(s); %OS% must stay Windows_NT.\n";
    exit( 1 );
}

print "checkosbrand: OS=Windows_NT contract holds ($Sources sources, $Batches batch files checked)\n";
exit( 0 );
