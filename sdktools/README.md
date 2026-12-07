# sdktools/

`sdktools/` contains **hundreds of independent tool projects** (the `build.exe` source is one of them). It is not a single library or runtime OS layer. [`sdktools/dirs`](../../sdktools/dirs) chooses many tools and architecture variants; other checked-in tool folders may be outside that traversal. The [sdktools catalog](../catalog/sdktools.md) gives an entry for **every nested directory**, including each tool's `sources`, declared target and direct file count. Use that index rather than interpreting a cryptic command name as a feature description. Build-environment scripts and tool payloads live separately in [`tools/`](tools.md).

For the detailed component guide, see [agents/components/sdktools.md](../agents/components/sdktools.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
sdktools/
├── actools/
│   └── qshimapp/
│       └── qshimapp.c
├── addsect/
│   ├── addsect.cpp
│   ├── addsect.rc
│   ├── makefile
│   └── sources
├── adduser/
│   ├── adduser.c
│   ├── adduser.rc
│   ├── makefile
│   └── sources
├── alias/
│   ├── alias.c
│   ├── alias.rc
│   ├── makefile
│   └── sources
├── apimon/
│   ├── apidll/
│   │   ├── i386/
│   │   │   ├── machine.cpp
│   │   │   ├── sources
│   │   │   └── thunk.asm
│   │   ├── apidll.cpp
│   │   ├── apidll.rc
│   │   ├── apidll.src
│   │   ├── apidllp.h
│   │   ├── apitable.cpp
│   │   ├── makefile
│   │   └── sources
│   ├── apimon/
│   │   ├── i386/
│   │   │   ├── disasm.cpp
│   │   │   ├── disasm.h
│   │   │   ├── machine.cpp
│   │   │   ├── reg.h
│   │   │   └── sources
│   │   ├── alias.cpp
│   │   ├── alias.h
│   │   ├── apimon.cpp
│   │   ├── apimon.ico
│   │   ├── apimon.rc
│   │   ├── apimonp.h
│   │   ├── apimonwn.cpp
│   │   ├── apimonwn.h
│   │   ├── apitable.cpp
│   │   ├── browse.cpp
│   │   ├── chkboxs.bmp
│   │   ├── cntrs.cpp
│   │   ├── condebug.cpp
│   │   ├── debug.cpp
│   │   ├── dlllist.cpp
│   │   ├── expr.cpp
│   │   ├── graph.cpp
│   │   ├── hand.cur
│   │   ├── help.cpp
│   │   ├── hsplit.cur
│   │   ├── makefile
│   │   ├── ntheap.c
│   │   ├── optdlgs.cpp
│   │   ├── pageflt.cpp
│   │   ├── registry.cpp
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── toolbar.bmp
│   │   ├── tracevw.cpp
│   │   └── ui.cpp
│   ├── help/
│   │   ├── apimon.cnt
│   │   ├── apimon.doc
│   │   ├── apimon.err
│   │   ├── apimon.fts
│   │   ├── apimon.hh
│   │   ├── apimon.hlp
│   │   ├── apimon.hpj
│   │   ├── apimon.rbh
│   │   ├── apimon.rtf
│   │   ├── apimon.rtk
│   │   ├── apimon.rts
│   │   ├── bullet.bmp
│   │   ├── dlg1.bmp
│   │   ├── dlg2.bmp
│   │   ├── dlg3.bmp
│   │   ├── rhhc.bat
│   │   └── rhhc.pif
│   ├── include/
│   │   ├── apictrl.h
│   │   └── apimon.h
│   ├── test/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── test.c
│   │   └── test.rc
│   ├── apitab.awk
│   ├── dirs
│   ├── setenv.cmd
│   └── winapi.awk
├── appcompat/
│   ├── appcompat.c
│   ├── appcompat.h
│   ├── appcompat.rc
│   ├── apphacks.c
│   ├── makefile
│   └── sources
├── appparse/
│   ├── appparseweb/
│   │   ├── acfileattr.h
│   │   ├── appparse.bmp
│   │   ├── appparse.ddf
│   │   ├── appparse.h
│   │   ├── appparse.inf
│   │   ├── appparse.mdb
│   │   ├── appparse.rgs
│   │   ├── appparseweb.cpp
│   │   ├── appparseweb.def
│   │   ├── appparseweb.h
│   │   ├── appparseweb.idl
│   │   ├── appparseweb.rc
│   │   ├── appparseweb.tlb
│   │   ├── appparseweb_i.c
│   │   ├── appparsewrapper.cpp
│   │   ├── appparsewrapper.h
│   │   ├── browsedlg.cpp
│   │   ├── comsupp.lib
│   │   ├── filebrowser.h
│   │   ├── findcomp.avi
│   │   ├── index.html
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── progdialog.cpp
│   │   ├── querydb.cpp
│   │   ├── querydb.html
│   │   ├── resource.h
│   │   ├── sources
│   │   └── stdafx.h
│   ├── acfileattr.h
│   ├── appparse.cpp
│   ├── appparse.doc
│   ├── appparse.h
│   ├── appparsecui.cpp
│   ├── makefile
│   ├── sources
│   └── stdafx.h
├── appverif/
│   ├── res/
│   │   ├── appverif.ico
│   │   └── appverif.rc2
│   ├── appverif.cpp
│   ├── appverif.h
│   ├── appverif.manifest
│   ├── appverif.rc
│   ├── avglobal.cpp
│   ├── avglobal.h
│   ├── avpage.cpp
│   ├── avpage.h
│   ├── avsheet.cpp
│   ├── avsheet.h
│   ├── avutil.cpp
│   ├── avutil.h
│   ├── chooseexe.cpp
│   ├── chooseexe.h
│   ├── cmdline.cpp
│   ├── cmdline.h
│   ├── dbsupport.cpp
│   ├── dbsupport.h
│   ├── debugger.cpp
│   ├── debugger.h
│   ├── log.cpp
│   ├── log.h
│   ├── logevents.h
│   ├── makefile
│   ├── options.cpp
│   ├── options.h
│   ├── resource.h
│   ├── selapp.cpp
│   ├── selapp.h
│   ├── setting.cpp
│   ├── setting.h
│   ├── sources
│   ├── startapp.cpp
│   ├── startapp.h
│   ├── stdafx.h
│   ├── taskpage.cpp
│   ├── taskpage.h
│   ├── userdump.cpp
│   ├── userdump.h
│   ├── userdumpp.h
│   ├── viewlog.cpp
│   ├── viewlog.h
│   ├── viewsett.cpp
│   └── viewsett.h
├── asn1/
│   ├── asn1all/
│   │   ├── all.c
│   │   ├── all.rc
│   │   ├── defs.h
│   │   ├── makefile
│   │   ├── parser.c
│   │   ├── parser.h
│   │   ├── scanner.c
│   │   └── sources
│   ├── asn1c/
│   │   ├── asn1.c
│   │   ├── asn1c.rc
│   │   ├── ber.c
│   │   ├── builtin.c
│   │   ├── builtin.h
│   │   ├── char.c
│   │   ├── chrmodul.c
│   │   ├── constrai.ll
│   │   ├── createpa.cmd
│   │   ├── createpa.pl
│   │   ├── defs.c
│   │   ├── defs.h
│   │   ├── directiv.ll
│   │   ├── error.c
│   │   ├── error.h
│   │   ├── examine.c
│   │   ├── future.ll
│   │   ├── genber.c
│   │   ├── geninc.c
│   │   ├── genper.c
│   │   ├── genprg.c
│   │   ├── hackdir.c
│   │   ├── hackdir.h
│   │   ├── ident.c
│   │   ├── intx.c
│   │   ├── libasn1.h
│   │   ├── list.c
│   │   ├── main.ll
│   │   ├── makefile
│   │   ├── object.ll
│   │   ├── objid.c
│   │   ├── optcase.c
│   │   ├── optcase.h
│   │   ├── parser.c
│   │   ├── parser.h
│   │   ├── parser.ll
│   │   ├── per.c
│   │   ├── percons.c
│   │   ├── precomp.h
│   │   ├── scanner.c
│   │   ├── scanner.h
│   │   ├── scanner.l
│   │   ├── sources
│   │   ├── type.ll
│   │   ├── types.c
│   │   ├── undefine.c
│   │   ├── util.c
│   │   ├── util.h
│   │   ├── value.ll
│   │   ├── write.c
│   │   ├── write.h
│   │   └── yywrap.c
│   ├── asn1cpp/
│   │   ├── asn1cpp.cpp
│   │   ├── asn1cpp.rc
│   │   ├── cntlist.cpp
│   │   ├── cntlist.h
│   │   ├── getsym.cpp
│   │   ├── getsym.h
│   │   ├── macro.cpp
│   │   ├── macro.h
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── typeid.cpp
│   │   ├── typeid.h
│   │   ├── utils.cpp
│   │   └── utils.h
│   └── dirs
├── avrf/
│   ├── avrf.cxx
│   ├── makefile
│   ├── sources
│   └── version.rc
├── bin2c/
│   ├── bin2c.c
│   ├── bin2c.rc
│   ├── makefile
│   └── sources
├── bootstat/
│   ├── bootstat.c
│   ├── bootstat.rc
│   ├── makefile
│   └── sources
├── buggy/
│   ├── control/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tcontrol.cxx
│   │   └── version.rc
│   ├── driver/
│   │   ├── active.h
│   │   ├── bugcheck.c
│   │   ├── bugcheck.h
│   │   ├── contmem.c
│   │   ├── contmem.h
│   │   ├── deadlock.c
│   │   ├── deadlock.h
│   │   ├── funs.h
│   │   ├── locktest.c
│   │   ├── locktest.h
│   │   ├── makefile
│   │   ├── mapview.c
│   │   ├── mapview.h
│   │   ├── mmtests.c
│   │   ├── mmtests.h
│   │   ├── newstuff.c
│   │   ├── newstuff.h
│   │   ├── physmem.c
│   │   ├── physmem.h
│   │   ├── resrvmap.c
│   │   ├── resrvmap.h
│   │   ├── sectmap.c
│   │   ├── sectmap.h
│   │   ├── sources
│   │   ├── tdriver.c
│   │   ├── tdriver.h
│   │   ├── tracedb.c
│   │   ├── tracedb.h
│   │   └── version.rc
│   ├── dirs
│   └── readme
├── build/
│   ├── docs/
│   │   ├── build.cnt
│   │   ├── build.doc
│   │   ├── build.hlp
│   │   ├── build.hpj
│   │   ├── build.rbh
│   │   ├── build.rta
│   │   ├── build.rtf
│   │   ├── build.rtk
│   │   └── build.rts
│   ├── build.c
│   ├── build.h
│   ├── build.htm
│   ├── build.rc
│   ├── builddb.c
│   ├── buildexe.c
│   ├── buildinc.c
│   ├── buildmak.c
│   ├── buildscn.c
│   ├── buildscr.cpp
│   ├── buildscr.h
│   ├── buildsrc.c
│   ├── buildutl.c
│   ├── makefile
│   ├── makefile.inc
│   ├── scrproc.h
│   └── sources
├── buildnum/
│   ├── buildnum.c
│   ├── buildnum.rc
│   ├── makefile
│   └── sources
├── bvtsigvf/
│   ├── advanced.c
│   ├── browse.c
│   ├── corelist.inf
│   ├── devnode.c
│   ├── filelist.c
│   ├── listview.c
│   ├── logfile.c
│   ├── makefile
│   ├── progress.c
│   ├── resource.h
│   ├── siglogo.bmp
│   ├── sigverif.c
│   ├── sigverif.h
│   ├── sigverif.ico
│   ├── sigverif.mk
│   ├── sigverif.rc
│   ├── sources
│   ├── verify.c
│   └── walkpath.c
├── cabs/
│   ├── symbolcd/
│   │   ├── cd/
│   │   │   ├── cdroot/
│   │   │   │   ├── advpack.dll
│   │   │   │   ├── autorun.inf
│   │   │   │   ├── dbg.htm
│   │   │   │   ├── dbg_ia64.msi
│   │   │   │   ├── dbg_x86.msi
│   │   │   │   ├── makefile
│   │   │   │   ├── setup_ia64.exe
│   │   │   │   ├── setup_x86.exe
│   │   │   │   ├── shelexec.exe
│   │   │   │   ├── sources
│   │   │   │   ├── symbols.exe
│   │   │   │   ├── symbols.pdb
│   │   │   │   └── winxp_logo_horiz_sm.gif
│   │   │   ├── eulas/
│   │   │   │   ├── csd/
│   │   │   │   │   ├── eula.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── placefil.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── upd/
│   │   │   │   │   ├── eula.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── placefil.txt
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── symsetup/
│   │   │   ├── commandline.c
│   │   │   ├── commandline.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── runmyinf.c
│   │   │   ├── runmyinf.h
│   │   │   ├── runmyinf.ico
│   │   │   ├── runmyinf.rc
│   │   │   └── sources
│   │   ├── tools/
│   │   │   ├── msi/
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── instmsi.exe
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msizap.exe
│   │   │   │   │   ├── placefil.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── winnt/
│   │   │   │   │   ├── myalpha/
│   │   │   │   │   │   ├── instmsi.exe
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── msizap.exe
│   │   │   │   │   │   ├── placefil.txt
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── myi386/
│   │   │   │   │   │   ├── instmsi.exe
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── msizap.exe
│   │   │   │   │   │   ├── placefil.txt
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── dirs
│   │   ├── place.inc
│   │   └── placefil.txt
│   └── dirs
├── cacls/
│   ├── sdk/
│   │   ├── cacls.rc
│   │   ├── makefile
│   │   └── readme.txt
│   ├── utest/
│   │   ├── c-all.cmd
│   │   ├── c-fail.cmd
│   │   ├── c-scs1.cmd
│   │   ├── c-tree.cmd
│   │   ├── caclstst.doc
│   │   ├── main.cxx
│   │   ├── makefile
│   │   └── sources
│   ├── accacc.cxx
│   ├── accacc.hxx
│   ├── account.cxx
│   ├── account.hxx
│   ├── cacls.rc
│   ├── caclsmsg.mc
│   ├── daclwrap.cxx
│   ├── daclwrap.hxx
│   ├── dumpsec.cxx
│   ├── dumpsec.hxx
│   ├── fileenum.cxx
│   ├── fileenum.hxx
│   ├── filesec.cxx
│   ├── filesec.hxx
│   ├── interfac.doc
│   ├── makefile
│   ├── makefile.inc
│   ├── sources
│   ├── t2.cxx
│   └── t2.hxx
├── cat/
│   ├── cat.cpp
│   ├── cat.rc
│   ├── cat1.man
│   ├── fnreg.cpp
│   ├── fnreg.h
│   ├── makefile
│   ├── precomp.h
│   ├── sources
│   └── version.cpp
├── cddump/
│   ├── cddb.c
│   ├── cddump.c
│   ├── cddump.rc
│   ├── common.h
│   ├── debug.c
│   ├── makefile
│   ├── read.c
│   ├── sources
│   ├── wav.c
│   └── wav.h
├── checkrel/
│   ├── checkrel.c
│   ├── checkrel.rc
│   ├── makefile
│   ├── newcheck.c
│   └── sources
├── checksym/
│   ├── checksym.dsp
│   ├── checksym.dsw
│   ├── checksym.rc
│   ├── dbghelpfunctions.cpp
│   ├── dbghelpfunctions.h
│   ├── delayload.cpp
│   ├── delayload.h
│   ├── dmpfile.cpp
│   ├── dmpfile.h
│   ├── filedata.cpp
│   ├── filedata.h
│   ├── globals.cpp
│   ├── globals.h
│   ├── main.cpp
│   ├── main.h
│   ├── makefile
│   ├── moduleinfo.cpp
│   ├── moduleinfo.h
│   ├── moduleinfocache.cpp
│   ├── moduleinfocache.h
│   ├── moduleinfonode.cpp
│   ├── moduleinfonode.h
│   ├── modules.cpp
│   ├── modules.h
│   ├── msado15.tlh
│   ├── msado15.tli
│   ├── newtypes.h
│   ├── processes.cpp
│   ├── processes.h
│   ├── processinfo.cpp
│   ├── processinfo.h
│   ├── processinfonode.cpp
│   ├── processinfonode.h
│   ├── programoptions.cpp
│   ├── programoptions.h
│   ├── resource.h
│   ├── sources
│   ├── symbolverification.cpp
│   ├── symbolverification.h
│   ├── utilityfunctions.cpp
│   ├── utilityfunctions.h
│   └── version.h
├── chksum/
│   ├── chksum.c
│   ├── chksum.rc
│   ├── chkverfy.c
│   ├── chkverfy.rc
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── chmode/
│   ├── chmode.c
│   ├── chmode.rc
│   ├── makefile
│   └── sources
├── clearmem/
│   ├── clearmem.c
│   ├── clearmem.h
│   ├── clearmem.rc
│   ├── cmutl.c
│   ├── cmutl.h
│   ├── makefile
│   ├── readme
│   └── sources
├── cmdevent/
│   ├── cmdevent.c
│   ├── cmdevent.rc
│   ├── makefile
│   └── sources
├── cmdline/
│   ├── kill/
│   │   ├── init.cpp
│   │   ├── makefile
│   │   ├── parse.cpp
│   │   ├── pch.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── taskkill.cpp
│   │   ├── taskkill.h
│   │   ├── taskkill.rc
│   │   ├── terminate.cpp
│   │   ├── wmi.cpp
│   │   └── wmi.h
│   ├── systeminfo/
│   │   ├── init.cpp
│   │   ├── makefile
│   │   ├── parseandshow.cpp
│   │   ├── pch.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── systeminfo.cpp
│   │   ├── systeminfo.h
│   │   ├── systeminfo.rc
│   │   ├── wmi.cpp
│   │   └── wmi.h
│   ├── tasklist/
│   │   ├── init.cpp
│   │   ├── makefile
│   │   ├── parse.cpp
│   │   ├── pch.h
│   │   ├── resource.h
│   │   ├── showtasks.cpp
│   │   ├── sources
│   │   ├── tasklist.cpp
│   │   ├── tasklist.h
│   │   ├── tasklist.rc
│   │   ├── wmi.cpp
│   │   └── wmi.h
│   └── dirs
├── cntrtext/
│   ├── common/
│   │   ├── common.c
│   │   ├── common.h
│   │   ├── dumpload.c
│   │   ├── ldprfmsg.mc
│   │   ├── loadperf.def
│   │   ├── loadperf.rc
│   │   ├── lodctr.c
│   │   ├── lodctr.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mofcomp.cpp
│   │   ├── mofcomp.h
│   │   ├── sources
│   │   ├── unlodctr.c
│   │   ├── unlodctr.h
│   │   ├── wbemutil.c
│   │   └── wbemutil.h
│   ├── ctrlist/
│   │   ├── ctrlist.c
│   │   ├── ctrlist.rc
│   │   ├── makefile
│   │   └── sources
│   ├── initodat/
│   │   ├── common.c
│   │   ├── common.h
│   │   ├── fileutl.c
│   │   ├── initodat.c
│   │   ├── initodat.h
│   │   ├── initodat.rc
│   │   ├── makefile
│   │   ├── readme.txt
│   │   ├── sources
│   │   └── strids.h
│   ├── lodctr/
│   │   ├── lodctr.c
│   │   ├── lodctr.rc
│   │   ├── makefile
│   │   └── sources
│   ├── perfini/
│   │   ├── ara/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── br/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── chs/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── perfc004.ini
│   │   │   ├── perfh004.ini
│   │   │   └── sources
│   │   ├── cht/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── perfc004.ini
│   │   │   ├── perfh004.ini
│   │   │   └── sources
│   │   ├── cs/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── da/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── el/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── es/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── fi/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── fr/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ger/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── perfc007.ini
│   │   │   ├── perfh007.ini
│   │   │   └── sources
│   │   ├── heb/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── hu/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── it/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── jpn/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── perfc011.ini
│   │   │   ├── perfh011.ini
│   │   │   └── sources
│   │   ├── kor/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── perfc012.ini
│   │   │   ├── perfh012.ini
│   │   │   └── sources
│   │   ├── nl/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── no/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── pl/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── psu/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── pt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ru/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── sv/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── tr/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── tst/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── usa/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── perfc009.ini
│   │   │   ├── perfc009.txt
│   │   │   ├── perfh009.ini
│   │   │   ├── perfh009.txt
│   │   │   └── sources
│   │   ├── common.mk
│   │   ├── dirs
│   │   ├── readme.txt
│   │   └── sources.inc
│   ├── showperf/
│   │   ├── maindlg.c
│   │   ├── maindlg.h
│   │   ├── mainwnd.c
│   │   ├── mainwnd.h
│   │   ├── makefile
│   │   ├── perfdata.c
│   │   ├── perfdata.h
│   │   ├── resource.h
│   │   ├── showperf.c
│   │   ├── showperf.dlg
│   │   ├── showperf.h
│   │   ├── showperf.ico
│   │   ├── showperf.rc
│   │   ├── showperf.res
│   │   └── sources
│   ├── unlodctr/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── unlodctr.c
│   │   └── unlodctr.rc
│   ├── cntrtext.txt
│   ├── cookie.cnf
│   └── dirs
├── compdir/
│   ├── compdir.c
│   ├── compdir.h
│   ├── compdir.rc
│   ├── comtoolz.c
│   ├── doscopy.c
│   ├── link.c
│   ├── makefile
│   ├── multithd.c
│   └── sources
├── consume/
│   ├── _history_
│   ├── _readme_
│   ├── consume.cxx
│   ├── consume.hxx
│   ├── cputime.cxx
│   ├── cputime.hxx
│   ├── disk.cxx
│   ├── disk.hxx
│   ├── error.cxx
│   ├── error.hxx
│   ├── makefile
│   ├── pagefile.cxx
│   ├── pagefile.hxx
│   ├── physmem.cxx
│   ├── physmem.hxx
│   ├── pool.cxx
│   ├── pool.hxx
│   ├── sources
│   └── version.rc
├── copyfapi/
│   ├── copyfapi.cxx
│   ├── copyfapi.rc
│   ├── makefile
│   └── sources
├── cp/
│   ├── cp.c
│   ├── cp.rc
│   ├── makefile
│   └── sources
├── cpuid/
│   ├── i386/
│   │   └── cpuidsup.asm
│   ├── ia64/
│   │   └── cpuidsup.s
│   ├── cpuid.c
│   ├── cpuid.rc
│   ├── makefile
│   └── sources
├── cpustres/
│   ├── cpustres.cpp
│   ├── cpustres.h
│   ├── cpustres.ico
│   ├── cpustres.rc
│   ├── cpustres.rc2
│   ├── makefile
│   ├── resource.h
│   ├── sources
│   ├── stdafx.cpp
│   ├── stdafx.h
│   ├── stresdlg.cpp
│   └── stresdlg.h
├── crash/
│   ├── crash/
│   │   ├── i386/
│   │   │   └── crashdrv.sys
│   │   ├── ia64/
│   │   │   └── crashdrv.sys
│   │   ├── crash.c
│   │   ├── crash.rc
│   │   ├── crashrc.h
│   │   ├── makefile
│   │   └── sources
│   ├── driver/
│   │   ├── crashdrv.c
│   │   ├── crashdrv.h
│   │   ├── crashdrv.rc
│   │   ├── makefile
│   │   ├── sources
│   │   └── tests.c
│   ├── dirs
│   └── readme.txt
├── creatfil/
│   ├── creatf.c
│   ├── creatf.h
│   ├── creatfil.c
│   ├── creatfil.h
│   ├── makefile
│   ├── readme.txt
│   └── sources
├── ctlcode/
│   ├── ctlcode.c
│   ├── ctlcode.h
│   ├── ctlcode.rc
│   ├── makefile
│   ├── sdkioctl.h
│   └── sources
├── custcon/
│   ├── res/
│   │   ├── custcon.ico
│   │   └── custcon.rc2
│   ├── aboutdlg.cpp
│   ├── aboutdlg.h
│   ├── custcon.cpp
│   ├── custcon.h
│   ├── custcon.rc
│   ├── custcondlg.cpp
│   ├── custcondlg.h
│   ├── keydef.cpp
│   ├── keydef.h
│   ├── makefile
│   ├── registry.cpp
│   ├── registry.h
│   ├── resource.h
│   ├── sources
│   ├── stdafx.cpp
│   └── stdafx.h
├── dbmon/
│   ├── sdk/
│   │   └── makefile
│   ├── dbmon.c
│   ├── dbmon.rc
│   ├── makefile
│   ├── readme.txt
│   └── sources
├── dbwin32/
│   ├── res/
│   │   ├── dbwin32.ico
│   │   ├── dbwin32.rc2
│   │   └── dbwindoc.ico
│   ├── child.ico
│   ├── dbdbg32.cpp
│   ├── dbdlg32.cpp
│   ├── dbwin32.cpp
│   ├── dbwin32.h
│   ├── dbwin32.ico
│   ├── dbwin32.rc
│   ├── dbwin32.ver
│   ├── makefile
│   ├── resource.h
│   └── sources
├── dc/
│   ├── dc.cpp
│   ├── makefile
│   └── sources
├── debuggers/
│   ├── autodumpplus/
│   │   ├── adplus.vbs
│   │   ├── makefile
│   │   └── sources
│   ├── breakin/
│   │   ├── breakin.c
│   │   ├── breakin.rc
│   │   ├── makefile
│   │   └── sources
│   ├── condbg/
│   │   ├── cdb/
│   │   │   ├── cdb.ico
│   │   │   ├── cdb.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── i386kd/
│   │   │   ├── i386kd.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ia64kd/
│   │   │   ├── ia64kd.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── kd/
│   │   │   ├── kd.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ntsd/
│   │   │   ├── makefile
│   │   │   ├── ntsd.ico
│   │   │   ├── ntsd.rc
│   │   │   └── sources
│   │   ├── conio.cpp
│   │   ├── conio.hpp
│   │   ├── dirs
│   │   ├── engine.cpp
│   │   ├── engine.hpp
│   │   ├── ini.cpp
│   │   ├── ini.hpp
│   │   ├── main.cpp
│   │   ├── main.hpp
│   │   ├── pch.cpp
│   │   └── sources.inc
│   ├── dbg-common/
│   │   ├── nt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── w32/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cab.cpp
│   │   ├── cmnutil.cpp
│   │   ├── cmnutil.hpp
│   │   ├── cvconst.h
│   │   ├── dbgimage.h
│   │   ├── dbgver.h
│   │   ├── dbhpriv.h
│   │   ├── dhhelp.cpp
│   │   ├── dhhelp.h
│   │   ├── dhtopics.h
│   │   ├── dirs
│   │   ├── dllimp.cpp
│   │   ├── dllimp.h
│   │   ├── emver.h
│   │   ├── float10.cpp
│   │   ├── float10.h
│   │   ├── ntnative.cpp
│   │   ├── ntnative.h
│   │   ├── pch.hpp
│   │   ├── pparse.cpp
│   │   ├── pparse.hpp
│   │   ├── rremgen.pl
│   │   └── wcecompat.h
│   ├── dbgrpc/
│   │   ├── nt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── w32/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dbgrpc.cpp
│   │   ├── dbgrpc.hpp
│   │   ├── dirs
│   │   ├── pch.hpp
│   │   ├── portio.cpp
│   │   ├── portio.h
│   │   ├── schan.cpp
│   │   └── trans.cpp
│   ├── dbgsrv/
│   │   ├── dbgsrv.cpp
│   │   ├── dbgsrv.rc
│   │   ├── makefile
│   │   └── sources
│   ├── dbgsvc/
│   │   ├── nt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── w32/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dbgsvc.cpp
│   │   ├── dbgsvc.h
│   │   ├── dbgsvc.hpp
│   │   ├── dirs
│   │   ├── makefile.inc
│   │   └── pch.hpp
│   ├── drwatson/
│   │   ├── browse.cpp
│   │   ├── controls.cpp
│   │   ├── debug.cpp
│   │   ├── dialogs.dlg
│   │   ├── drwatson.h
│   │   ├── drwatson.ico
│   │   ├── drwatson.rc
│   │   ├── drwtsn32.cpp
│   │   ├── error.cpp
│   │   ├── eventlog.cpp
│   │   ├── log.cpp
│   │   ├── makefile
│   │   ├── messages.mc
│   │   ├── notify.cpp
│   │   ├── pch.cpp
│   │   ├── process.cpp
│   │   ├── proto.h
│   │   ├── registry.cpp
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── triangle.ico
│   │   ├── ui.cpp
│   │   └── util.cpp
│   ├── dumpchk/
│   │   ├── dumpchk.cpp
│   │   ├── dumpchk.rc
│   │   ├── makefile
│   │   └── sources
│   ├── dumpconv/
│   │   ├── exe/
│   │   │   ├── dumpconv.cpp
│   │   │   ├── dumpconv.rc
│   │   │   ├── makefile
│   │   │   ├── parsetables.c
│   │   │   └── sources
│   │   ├── lib/
│   │   │   ├── convert.cpp
│   │   │   ├── data.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   ├── dumpexam/
│   │   ├── dumpexam.c
│   │   ├── dumpexam.rc
│   │   ├── makefile
│   │   └── sources
│   ├── excepmon/
│   │   ├── emshell/
│   │   │   ├── res/
│   │   │   │   ├── emopts.ico
│   │   │   │   ├── emshell.ico
│   │   │   │   ├── emshell.rc2
│   │   │   │   ├── emshelldoc.ico
│   │   │   │   ├── icon_sys.ico
│   │   │   │   ├── refresh.ico
│   │   │   │   ├── status_b.bmp
│   │   │   │   └── toolbar.bmp
│   │   │   ├── automaticsessdlg.cpp
│   │   │   ├── automaticsessdlg.h
│   │   │   ├── connectiondlg.cpp
│   │   │   ├── connectiondlg.h
│   │   │   ├── emlistctrl.cpp
│   │   │   ├── emlistctrl.h
│   │   │   ├── emobjdef.h
│   │   │   ├── emoptions.cpp
│   │   │   ├── emoptions.h
│   │   │   ├── emshell.cpp
│   │   │   ├── emshell.dsp
│   │   │   ├── emshell.dsw
│   │   │   ├── emshell.h
│   │   │   ├── emshell.rc
│   │   │   ├── emshelldoc.cpp
│   │   │   ├── emshelldoc.h
│   │   │   ├── emshellnt.dsp
│   │   │   ├── emshellview.cpp
│   │   │   ├── emshellview.h
│   │   │   ├── genlistctrl.cpp
│   │   │   ├── genlistctrl.h
│   │   │   ├── mainfrm.cpp
│   │   │   ├── mainfrm.h
│   │   │   ├── makefile
│   │   │   ├── msinfodlg.cpp
│   │   │   ├── msinfodlg.h
│   │   │   ├── propertiesdlg.cpp
│   │   │   ├── propertiesdlg.h
│   │   │   ├── proppagedumpfiles.cpp
│   │   │   ├── proppagedumpfiles.h
│   │   │   ├── proppagegeneral.cpp
│   │   │   ├── proppagegeneral.h
│   │   │   ├── proppagegenlogdump.cpp
│   │   │   ├── proppagegenlogdump.h
│   │   │   ├── proppagelogfiles.cpp
│   │   │   ├── proppagelogfiles.h
│   │   │   ├── readlogsdlg.cpp
│   │   │   ├── readlogsdlg.h
│   │   │   ├── remotesessdlg.cpp
│   │   │   ├── remotesessdlg.h
│   │   │   ├── resource.h
│   │   │   ├── resource.hm
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── emsvc/
│   │   │   ├── em/
│   │   │   │   ├── ecx/
│   │   │   │   │   ├── av.ecx
│   │   │   │   │   ├── basic.ecx
│   │   │   │   │   ├── cplus.ecx
│   │   │   │   │   └── hang.ecx
│   │   │   │   └── misc/
│   │   │   │       ├── em.chm
│   │   │   │       ├── emdbg.dll
│   │   │   │       ├── emdbg.pdb
│   │   │   │       ├── emreadme.txt
│   │   │   │       ├── userdump.exe
│   │   │   │       └── userdump.pdb
│   │   │   ├── cdonts.tlh
│   │   │   ├── cdonts.tli
│   │   │   ├── email.cpp
│   │   │   ├── emdebugsession.cpp
│   │   │   ├── emdebugsession.h
│   │   │   ├── emdebugsession.rgs
│   │   │   ├── emerr.h
│   │   │   ├── emfile.cpp
│   │   │   ├── emfile.h
│   │   │   ├── emfile.rgs
│   │   │   ├── emmanager.cpp
│   │   │   ├── emmanager.h
│   │   │   ├── emmanager.rgs
│   │   │   ├── emsvc.cpp
│   │   │   ├── emsvc.dsp
│   │   │   ├── emsvc.dsw
│   │   │   ├── emsvc.idl
│   │   │   ├── emsvc.rc
│   │   │   ├── emsvc.rgs
│   │   │   ├── evenhand.cpp
│   │   │   ├── evenhand.h
│   │   │   ├── genlog.cpp
│   │   │   ├── genlog.h
│   │   │   ├── kwa.cpp
│   │   │   ├── makefile
│   │   │   ├── notify.cpp
│   │   │   ├── notify.h
│   │   │   ├── processes.cpp
│   │   │   ├── processes.h
│   │   │   ├── resource.h
│   │   │   ├── rwfile.cpp
│   │   │   ├── rwfile.h
│   │   │   ├── sessmgr.cpp
│   │   │   ├── sessthrd.cpp
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── svcobjdef.h
│   │   │   ├── trace.cpp
│   │   │   └── trace.h
│   │   ├── include/
│   │   │   ├── gencriticalsection.h
│   │   │   ├── genlistctrl.h
│   │   │   ├── genobjdef.h
│   │   │   ├── genparse.h
│   │   │   ├── genthread.h
│   │   │   └── sahlp.h
│   │   └── dirs
│   ├── exdi/
│   │   ├── exdi.h
│   │   ├── exdi.idl
│   │   ├── exdi_x86_64.h
│   │   ├── exdi_x86_64.idl
│   │   └── runmidl.bat
│   ├── exts/
│   │   ├── eng/
│   │   │   ├── engexts/
│   │   │   │   ├── engexts.cpp
│   │   │   │   ├── engexts.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── test.cpp
│   │   │   │   └── test.def
│   │   │   └── dirs
│   │   ├── extdll/
│   │   │   ├── ext.cpp
│   │   │   ├── ext.def
│   │   │   ├── ext.rc
│   │   │   ├── extapis.cpp
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── extsdll/
│   │   │   ├── atom.c
│   │   │   ├── critsect.c
│   │   │   ├── dlls.cpp
│   │   │   ├── exts.cpp
│   │   │   ├── exts.def
│   │   │   ├── exts.rc
│   │   │   ├── gflagext.c
│   │   │   ├── heap.c
│   │   │   ├── heap.h
│   │   │   ├── heapfind.c
│   │   │   ├── heapleak.c
│   │   │   ├── heappagx.c
│   │   │   ├── help.c
│   │   │   ├── image.c
│   │   │   ├── kuser.c
│   │   │   ├── makefile
│   │   │   ├── peb.c
│   │   │   ├── precomp.h
│   │   │   ├── psr.c
│   │   │   ├── sddump.c
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   └── verifier.c
│   │   ├── i386/
│   │   │   ├── nt4chk/
│   │   │   │   ├── gdikdx.dll
│   │   │   │   ├── gdikdx.pdb
│   │   │   │   ├── kdextx86.dll
│   │   │   │   ├── kdextx86.pdb
│   │   │   │   ├── makefile
│   │   │   │   ├── ntsdexts.dll
│   │   │   │   ├── ntsdexts.pdb
│   │   │   │   ├── sources
│   │   │   │   ├── userexts.dll
│   │   │   │   ├── userexts.pdb
│   │   │   │   ├── userkdx.dll
│   │   │   │   ├── userkdx.pdb
│   │   │   │   ├── vdmexts.dll
│   │   │   │   └── vdmexts.pdb
│   │   │   ├── nt4fre/
│   │   │   │   ├── gdikdx.dll
│   │   │   │   ├── gdikdx.pdb
│   │   │   │   ├── kdex2x86.dll
│   │   │   │   ├── kdex2x86.pdb
│   │   │   │   ├── kdextx86.dll
│   │   │   │   ├── kdextx86.pdb
│   │   │   │   ├── makefile
│   │   │   │   ├── ntsdexts.dll
│   │   │   │   ├── ntsdexts.pdb
│   │   │   │   ├── sources
│   │   │   │   ├── userexts.dll
│   │   │   │   ├── userexts.pdb
│   │   │   │   ├── userkdx.dll
│   │   │   │   ├── userkdx.pdb
│   │   │   │   ├── vdmexts.dll
│   │   │   │   └── vdmexts.pdb
│   │   │   ├── w2kchk/
│   │   │   │   ├── acpikd.dll
│   │   │   │   ├── acpikd.pdb
│   │   │   │   ├── gdikdx.dll
│   │   │   │   ├── gdikdx.pdb
│   │   │   │   ├── kdextx86.dll
│   │   │   │   ├── kdextx86.pdb
│   │   │   │   ├── makefile
│   │   │   │   ├── ndiskd.dll
│   │   │   │   ├── ndiskd.pdb
│   │   │   │   ├── ntsdexts.dll
│   │   │   │   ├── ntsdexts.pdb
│   │   │   │   ├── rpcexts.dll
│   │   │   │   ├── rpcexts.pdb
│   │   │   │   ├── scsikd.dll
│   │   │   │   ├── scsikd.pdb
│   │   │   │   ├── sources
│   │   │   │   ├── userexts.dll
│   │   │   │   ├── userexts.pdb
│   │   │   │   ├── userkdx.dll
│   │   │   │   ├── userkdx.pdb
│   │   │   │   ├── vdmexts.dll
│   │   │   │   └── vdmexts.pdb
│   │   │   ├── w2kfre/
│   │   │   │   ├── acpikd.dll
│   │   │   │   ├── acpikd.pdb
│   │   │   │   ├── gdikdx.dll
│   │   │   │   ├── gdikdx.pdb
│   │   │   │   ├── kdex2x86.dll
│   │   │   │   ├── kdex2x86.pdb
│   │   │   │   ├── kdextx86.dll
│   │   │   │   ├── kdextx86.pdb
│   │   │   │   ├── makefile
│   │   │   │   ├── ndiskd.dll
│   │   │   │   ├── ndiskd.pdb
│   │   │   │   ├── ntsdexts.dll
│   │   │   │   ├── ntsdexts.pdb
│   │   │   │   ├── rpcexts.dll
│   │   │   │   ├── rpcexts.pdb
│   │   │   │   ├── scsikd.dll
│   │   │   │   ├── scsikd.pdb
│   │   │   │   ├── sources
│   │   │   │   ├── userexts.dll
│   │   │   │   ├── userexts.pdb
│   │   │   │   ├── userkdx.dll
│   │   │   │   ├── userkdx.pdb
│   │   │   │   ├── vdmexts.dll
│   │   │   │   └── vdmexts.pdb
│   │   │   └── dirs
│   │   ├── kextdll/
│   │   │   ├── bugcheck.cpp
│   │   │   ├── bugcheck.h
│   │   │   ├── gnbugcds.pl
│   │   │   ├── kext.cpp
│   │   │   ├── kext.def
│   │   │   ├── kext.rc
│   │   │   ├── kextfn.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mts.cpp
│   │   │   ├── pci.cpp
│   │   │   ├── pci.h
│   │   │   ├── pcskthw.h
│   │   │   ├── physical.cpp
│   │   │   ├── pooltag.cpp
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── uextdll/
│   │   │   ├── handle.cpp
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── uext.cpp
│   │   │   ├── uext.def
│   │   │   ├── uext.rc
│   │   │   └── vmem.cpp
│   │   ├── dirs
│   │   ├── getnt4ex.bat
│   │   └── getw2kex.bat
│   ├── ia64tools/
│   │   ├── copyright/
│   │   │   └── external/
│   │   │       └── c_file
│   │   ├── decem/
│   │   │   ├── build/
│   │   │   │   ├── build_ignored_flds.pl
│   │   │   │   ├── build_static_info.pl
│   │   │   │   ├── dec_priv_col.h
│   │   │   │   ├── decision_tree.h
│   │   │   │   ├── func_build_1.pl
│   │   │   │   ├── func_build_2.pl
│   │   │   │   ├── hard_coded_fields_h.perl
│   │   │   │   ├── inst_cpu_clmn.perl
│   │   │   │   ├── inst_id.perl
│   │   │   │   ├── makefile.i
│   │   │   │   ├── tree.h
│   │   │   │   ├── tree_builder.c
│   │   │   │   └── tree_builder.perl
│   │   │   ├── decision_tree.c
│   │   │   ├── decoder.c
│   │   │   ├── decoder.def
│   │   │   ├── decoder.h
│   │   │   ├── decoder.rc
│   │   │   ├── decoder_priv.h
│   │   │   ├── frmt_mac.h
│   │   │   ├── makefile
│   │   │   ├── makefile.i
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── emdb/
│   │   │   ├── dec_private.perl
│   │   │   ├── dec_stat.txt
│   │   │   ├── emdb.txt
│   │   │   ├── emdb_cut.pl
│   │   │   ├── emdb_formats.txt
│   │   │   └── regalias.csv
│   │   ├── iel/
│   │   │   ├── iel.c
│   │   │   ├── iel_glob.c
│   │   │   ├── iel_ver.c
│   │   │   ├── makefile
│   │   │   ├── makefile.i
│   │   │   └── sources
│   │   ├── include/
│   │   │   ├── em.h
│   │   │   ├── em_perl.h
│   │   │   ├── em_tools.h
│   │   │   ├── emdb_types.h
│   │   │   ├── iel.h
│   │   │   ├── make_arch.inc
│   │   │   ├── makefile.inc
│   │   │   └── makehdr.pl
│   │   ├── dirs
│   │   ├── makefile.inc
│   │   └── sources.inc
│   ├── imagehlp/
│   │   ├── amd64/
│   │   │   ├── chksum.asm
│   │   │   ├── diaguids.lib
│   │   │   ├── diaguidsd.lib
│   │   │   ├── libcp.lib
│   │   │   ├── libcp.pdb
│   │   │   ├── libcpd.lib
│   │   │   ├── libcpd.pdb
│   │   │   ├── libcpmt.lib
│   │   │   ├── libcpmt.pdb
│   │   │   ├── libcpmtd.lib
│   │   │   ├── libcpmtd.pdb
│   │   │   ├── msdbi60l.lib
│   │   │   ├── msdia20-msvcrt.lib
│   │   │   ├── msdia20d-msvcrt.lib
│   │   │   ├── msobj10-msvcrt.lib
│   │   │   ├── msobj10d-msvcrt.lib
│   │   │   ├── mspdb70-msvcrt.lib
│   │   │   └── mspdb70d-msvcrt.lib
│   │   ├── amd64lib/
│   │   │   ├── fakeit.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dbghelp/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dbhtools/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── i386/
│   │   │   ├── chksum.asm
│   │   │   ├── diaguids.lib
│   │   │   ├── diaguidsd.lib
│   │   │   ├── libcp.lib
│   │   │   ├── libcp.pdb
│   │   │   ├── libcpd.lib
│   │   │   ├── libcpd.pdb
│   │   │   ├── libcpmt.lib
│   │   │   ├── libcpmt.pdb
│   │   │   ├── libcpmtd.lib
│   │   │   ├── libcpmtd.pdb
│   │   │   ├── msdbi60l.lib
│   │   │   ├── msdia20-msvcrt.lib
│   │   │   ├── msdia20d-msvcrt.lib
│   │   │   ├── msobj10-msvcrt.lib
│   │   │   ├── msobj10d-msvcrt.lib
│   │   │   ├── mspdb70-msvcrt.lib
│   │   │   ├── mspdb70.dll
│   │   │   ├── mspdb70d-msvcrt.lib
│   │   │   ├── msvcprt.lib
│   │   │   ├── msvcrtd.dll
│   │   │   ├── msvcrtd.lib
│   │   │   └── vc70.pdb
│   │   ├── ia64/
│   │   │   ├── chksum.s
│   │   │   ├── diaguids.lib
│   │   │   ├── diaguidsd.lib
│   │   │   ├── libcp.lib
│   │   │   ├── libcp.pdb
│   │   │   ├── libcpmt.lib
│   │   │   ├── libcpmt.pdb
│   │   │   ├── libcpmtd.lib
│   │   │   ├── libcpmtd.pdb
│   │   │   ├── msdbi60l.lib
│   │   │   ├── msdia20-msvcrt.lib
│   │   │   ├── msdia20d-msvcrt.lib
│   │   │   ├── msobj10-msvcrt.lib
│   │   │   ├── msobj10d-msvcrt.lib
│   │   │   ├── mspdb70-msvcrt.lib
│   │   │   └── mspdb70d-msvcrt.lib
│   │   ├── imagehlp/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── removesym/
│   │   │   ├── makefile
│   │   │   ├── removesym.c
│   │   │   ├── removesym.rc
│   │   │   └── sources
│   │   ├── symchk/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── tools/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── vc/
│   │   │   ├── cvexefmt.h
│   │   │   ├── cvinfo.h
│   │   │   ├── cvtypes.h
│   │   │   ├── dia2.h
│   │   │   ├── diacreate.h
│   │   │   ├── diacreate_int.h
│   │   │   ├── diasdk.chm
│   │   │   ├── exe_vxd.h
│   │   │   ├── pdb.h
│   │   │   ├── sapi.h
│   │   │   ├── shapi.h
│   │   │   ├── sherror.h
│   │   │   └── types.h
│   │   ├── _qsort.c
│   │   ├── bind.c
│   │   ├── bind.rc
│   │   ├── bindi.c
│   │   ├── binplace.c
│   │   ├── binplace.rc
│   │   ├── certify.cxx
│   │   ├── certify.rc
│   │   ├── checkfix.c
│   │   ├── checkfix.rc
│   │   ├── checksum.c
│   │   ├── checksum.h
│   │   ├── copypdb.c
│   │   ├── copypdbx.c
│   │   ├── crt.c
│   │   ├── dbgdump.c
│   │   ├── dbgdump.rc
│   │   ├── dbgexts.c
│   │   ├── dbghelp.rc
│   │   ├── dbh.c
│   │   ├── dbh.rc
│   │   ├── debug.c
│   │   ├── dia.c
│   │   ├── diadrop.cmd
│   │   ├── dice.cxx
│   │   ├── dirs
│   │   ├── dload.c
│   │   ├── dumpsym.c
│   │   ├── dumpsym.rc
│   │   ├── editsym.c
│   │   ├── editsym.rc
│   │   ├── ext.c
│   │   ├── ext.h
│   │   ├── fecache.c
│   │   ├── fecache.hpp
│   │   ├── findreg.c
│   │   ├── getpauldia.cmd
│   │   ├── globals.c
│   │   ├── globals.h
│   │   ├── imagecfg.c
│   │   ├── imagecfg.rc
│   │   ├── imagechk.c
│   │   ├── imagechk.rc
│   │   ├── imagedir.c
│   │   ├── imagehlp.c
│   │   ├── imagehlp.rc
│   │   ├── imagehlp.src
│   │   ├── imhlptst.c
│   │   ├── imhlptst.rc
│   │   ├── impchk.cxx
│   │   ├── impchk.rc
│   │   ├── linesym.c
│   │   ├── map.c
│   │   ├── mapdebug.c
│   │   ├── mapdebugtst.c
│   │   ├── mapdebugtst.rc
│   │   ├── msg.mc
│   │   ├── msvcrtp.c
│   │   ├── pdbp.h
│   │   ├── private.h
│   │   ├── rebase.c
│   │   ├── rebase.rc
│   │   ├── rebasei.c
│   │   ├── setnt351.cmd
│   │   ├── setnt400.cmd
│   │   ├── setwin95.cmd
│   │   ├── smashlck.c
│   │   ├── smashlck.rc
│   │   ├── sources.inc
│   │   ├── splitsym.c
│   │   ├── splitsym.rc
│   │   ├── splitsymi.c
│   │   ├── splitsymx.c
│   │   ├── splitsymx.h
│   │   ├── stripcv.cxx
│   │   ├── stripcv.rc
│   │   ├── symbols.c
│   │   ├── symbols.h
│   │   ├── symchk.c
│   │   ├── symchk.rc
│   │   ├── sympriv.c
│   │   ├── symutil.c
│   │   ├── symutil.h
│   │   ├── symutilx.c
│   │   ├── tracepdb.c
│   │   ├── tracepdb.rc
│   │   ├── undname.c
│   │   ├── undname.rc
│   │   ├── upddbg.c
│   │   ├── upddbg.rc
│   │   ├── upddbgi.c
│   │   ├── userdump.c
│   │   ├── verfix.c
│   │   ├── verfix.rc
│   │   ├── vwndia64.c
│   │   ├── walk.c
│   │   ├── walkalp.c
│   │   ├── walkamd64.c
│   │   ├── walki64.c
│   │   ├── walkx86.c
│   │   ├── whackdbg.c
│   │   ├── wppfmt.c
│   │   └── wppfmt.h
│   ├── minidump/
│   │   ├── dbghelp/
│   │   │   ├── i386/
│   │   │   │   └── sources
│   │   │   ├── ia64/
│   │   │   │   └── sources
│   │   │   ├── makefile
│   │   │   ├── mprivate.h
│   │   │   └── sources
│   │   ├── libonly/
│   │   │   ├── makefile
│   │   │   ├── mprivate.h
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── gen.c
│   │   ├── gen.h
│   │   ├── imagedir.c
│   │   ├── impl.c
│   │   ├── impl.h
│   │   ├── mdump.h
│   │   ├── minidump.c
│   │   ├── minidump.h
│   │   ├── minidump.rc
│   │   ├── nt4.c
│   │   ├── nt4.h
│   │   ├── nt4p.h
│   │   ├── ntx.c
│   │   ├── ntx.h
│   │   ├── pch.h
│   │   ├── platform.h
│   │   ├── sources.inc
│   │   ├── wce.c
│   │   ├── wce.h
│   │   ├── win.c
│   │   └── win.h
│   ├── msi/
│   │   ├── dbgemx_idts/
│   │   │   ├── appid.idt
│   │   │   ├── class.idt
│   │   │   ├── createfo.idt
│   │   │   ├── director.idt
│   │   │   ├── progid.idt
│   │   │   ├── servicec.idt
│   │   │   ├── servicei.idt
│   │   │   └── typelib.idt
│   │   ├── dbgx_idts/
│   │   │   ├── binary/
│   │   │   │   ├── folder.ico.ibd
│   │   │   │   ├── header.bmp.ibd
│   │   │   │   ├── maingraphic.bmp.ibd
│   │   │   │   ├── newfolder.bmp.ibd
│   │   │   │   ├── optionsdirectories.bmp.ibd
│   │   │   │   └── upfolder.bmp.ibd
│   │   │   ├── i386/
│   │   │   │   ├── _summaryinformation.idt
│   │   │   │   ├── complocator.idt
│   │   │   │   ├── component.idt
│   │   │   │   ├── control.idt
│   │   │   │   ├── createfolder.idt
│   │   │   │   ├── directory.idt
│   │   │   │   ├── featurecomponents.idt
│   │   │   │   ├── launchcondition.idt
│   │   │   │   ├── property.idt
│   │   │   │   ├── registry.idt
│   │   │   │   ├── removefile.idt
│   │   │   │   ├── shortcut.idt
│   │   │   │   └── upgrade.idt
│   │   │   ├── ia64/
│   │   │   │   ├── _summaryinformation.idt
│   │   │   │   ├── complocator.idt
│   │   │   │   ├── component.idt
│   │   │   │   ├── control.idt
│   │   │   │   ├── createfolder.idt
│   │   │   │   ├── directory.idt
│   │   │   │   ├── featurecomponents.idt
│   │   │   │   ├── launchcondition.idt
│   │   │   │   ├── property.idt
│   │   │   │   ├── registry.idt
│   │   │   │   ├── removefile.idt
│   │   │   │   ├── shortcut.idt
│   │   │   │   └── upgrade.idt
│   │   │   ├── icon/
│   │   │   │   └── help.ico.ibd
│   │   │   ├── _validation.idt
│   │   │   ├── actiontext.idt
│   │   │   ├── adminexecutesequence.idt
│   │   │   ├── adminuisequence.idt
│   │   │   ├── advtexecutesequence.idt
│   │   │   ├── advtuisequence.idt
│   │   │   ├── appid.idt
│   │   │   ├── appsearch.idt
│   │   │   ├── bbcontrol.idt
│   │   │   ├── billboard.idt
│   │   │   ├── binary.idt
│   │   │   ├── bindimage.idt
│   │   │   ├── ccpsearch.idt
│   │   │   ├── checkbox.idt
│   │   │   ├── class.idt
│   │   │   ├── combobox.idt
│   │   │   ├── complus.idt
│   │   │   ├── condition.idt
│   │   │   ├── controlcondition.idt
│   │   │   ├── controlevent.idt
│   │   │   ├── customaction.idt
│   │   │   ├── dialog.idt
│   │   │   ├── drlocator.idt
│   │   │   ├── duplicatefile.idt
│   │   │   ├── environment.idt
│   │   │   ├── error.idt
│   │   │   ├── eventmapping.idt
│   │   │   ├── extension.idt
│   │   │   ├── feature.idt
│   │   │   ├── file.idt
│   │   │   ├── font.idt
│   │   │   ├── icon.idt
│   │   │   ├── inifile.idt
│   │   │   ├── inilocator.idt
│   │   │   ├── installexecutesequence.idt
│   │   │   ├── installuisequence.idt
│   │   │   ├── isolatedcomponent.idt
│   │   │   ├── listbox.idt
│   │   │   ├── listview.idt
│   │   │   ├── lockpermissions.idt
│   │   │   ├── media.idt
│   │   │   ├── mime.idt
│   │   │   ├── modulecomponents.idt
│   │   │   ├── moduledependency.idt
│   │   │   ├── modulesignature.idt
│   │   │   ├── movefile.idt
│   │   │   ├── odbcattribute.idt
│   │   │   ├── odbcdatasource.idt
│   │   │   ├── odbcdriver.idt
│   │   │   ├── odbcsourceattribute.idt
│   │   │   ├── odbctranslator.idt
│   │   │   ├── patch.idt
│   │   │   ├── patchpackage.idt
│   │   │   ├── progid.idt
│   │   │   ├── publishcomponent.idt
│   │   │   ├── radiobutton.idt
│   │   │   ├── reglocator.idt
│   │   │   ├── removeinifile.idt
│   │   │   ├── removeregistry.idt
│   │   │   ├── reservecost.idt
│   │   │   ├── selfreg.idt
│   │   │   ├── servicecontrol.idt
│   │   │   ├── serviceinstall.idt
│   │   │   ├── signature.idt
│   │   │   ├── textstyle.idt
│   │   │   ├── typelib.idt
│   │   │   ├── uitext.idt
│   │   │   └── verb.idt
│   │   ├── eulas/
│   │   │   ├── beta/
│   │   │   │   └── usa/
│   │   │   │       └── eula.rtf
│   │   │   └── retail/
│   │   │       └── usa/
│   │   │           └── eula.rtf
│   │   ├── msiidts/
│   │   │   └── binary/
│   │   │       ├── explain.bmp.ibd
│   │   │       ├── folder.ico.ibd
│   │   │       ├── header.bmp.ibd
│   │   │       ├── maingraphic.bmp.ibd
│   │   │       ├── newfolder.bmp.ibd
│   │   │       ├── optionsdirectories.bmp.ibd
│   │   │       └── upfolder.bmp.ibd
│   │   ├── createdbgxmsi.cmd
│   │   ├── dbgdata.txt
│   │   ├── dbginstall.cmd
│   │   ├── dbgprop.cmd
│   │   ├── dbgx.msm
│   │   ├── dbgx.sed
│   │   ├── eula.beta.rtf
│   │   ├── eula.v1_rtm.rtf
│   │   ├── eula.v2_rtm.rtf
│   │   ├── list.txt
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── msizap.exe
│   │   ├── rep.exe
│   │   └── sources
│   ├── ntdbgsrv/
│   │   ├── dbgsrv.cpp
│   │   ├── dbgsrv.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ntsd64/
│   │   ├── addr.cpp
│   │   ├── addr.h
│   │   ├── alpha_asm.cpp
│   │   ├── alpha_dis.cpp
│   │   ├── alpha_dis.h
│   │   ├── alpha_mach.hpp
│   │   ├── alpha_optable.cpp
│   │   ├── alpha_optable.h
│   │   ├── alpha_reg.cpp
│   │   ├── alpha_reg.h
│   │   ├── alpha_strings.h
│   │   ├── amd64_dis.cpp
│   │   ├── amd64_mach.hpp
│   │   ├── amd64_reg.cpp
│   │   ├── amd64_reg.h
│   │   ├── brkpt.cpp
│   │   ├── brkpt.hpp
│   │   ├── callback.cpp
│   │   ├── callback.h
│   │   ├── dbgadv.cpp
│   │   ├── dbgclt.cpp
│   │   ├── dbgclt.hpp
│   │   ├── dbgctrl.cpp
│   │   ├── dbgdata.cpp
│   │   ├── dbgeng.def
│   │   ├── dbgeng.rc
│   │   ├── dbgkdapi.cpp
│   │   ├── dbgkdapi.h
│   │   ├── dbgkdtrans.cpp
│   │   ├── dbgkdtrans.hpp
│   │   ├── dbgreg.cpp
│   │   ├── dbgsym.cpp
│   │   ├── dbgsym.hpp
│   │   ├── dbgsys.cpp
│   │   ├── dump.cpp
│   │   ├── dump.hpp
│   │   ├── dumpwrite.cpp
│   │   ├── event.cpp
│   │   ├── event.h
│   │   ├── exts.cpp
│   │   ├── exts.h
│   │   ├── i386_asm.cpp
│   │   ├── i386_asm.h
│   │   ├── i386_asmexp.cpp
│   │   ├── i386_asmtpl.cpp
│   │   ├── i386_dis.cpp
│   │   ├── i386_dis.h
│   │   ├── i386_mach.hpp
│   │   ├── i386_reg.cpp
│   │   ├── i386_reg.h
│   │   ├── ia64_asm.cpp
│   │   ├── ia64_dis.cpp
│   │   ├── ia64_dis.h
│   │   ├── ia64_mach.hpp
│   │   ├── ia64_reg.cpp
│   │   ├── ia64_reg.h
│   │   ├── instr.cpp
│   │   ├── instr.h
│   │   ├── machine.cpp
│   │   ├── machine.hpp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mcache.cpp
│   │   ├── mcache.hpp
│   │   ├── memcmd.cpp
│   │   ├── memcmd.h
│   │   ├── mmap.cpp
│   │   ├── mmap.h
│   │   ├── ntalias.cpp
│   │   ├── ntalias.hpp
│   │   ├── ntcmd.cpp
│   │   ├── ntcmd.h
│   │   ├── ntexpr.cpp
│   │   ├── ntexpr.h
│   │   ├── ntsdp.hpp
│   │   ├── ntsdtok.h
│   │   ├── ntsrc.cpp
│   │   ├── ntsrc.h
│   │   ├── ntsym.cpp
│   │   ├── ntsym.h
│   │   ├── procthrd.cpp
│   │   ├── procthrd.h
│   │   ├── register.cpp
│   │   ├── register.h
│   │   ├── rpc_dbgeng.cpp
│   │   ├── sources
│   │   ├── splay.cpp
│   │   ├── stepgo.cpp
│   │   ├── stepgo.hpp
│   │   ├── stkwalk.cpp
│   │   ├── stkwalk.h
│   │   ├── symtype.cpp
│   │   ├── symtype.h
│   │   ├── target.cpp
│   │   ├── target.hpp
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── vdm.cpp
│   │   └── vdm.h
│   ├── published/
│   │   ├── dbgeng.w
│   │   ├── extsfns.w
│   │   ├── imagehlp.x
│   │   ├── kdbg1394.w
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── minidump.x
│   │   ├── ntdbg.w
│   │   ├── ntiodump.w
│   │   ├── ntsdexts.w
│   │   ├── sources
│   │   └── wdbgexts.w
│   ├── redist/
│   │   ├── docs/
│   │   │   ├── 32/
│   │   │   │   └── relnotes.txt
│   │   │   ├── 64/
│   │   │   │   └── relnotes.txt
│   │   │   ├── debugger.chi
│   │   │   ├── debugger.chm
│   │   │   └── symbolserverspec.doc
│   │   ├── i386/
│   │   │   └── cvdump.exe
│   │   ├── makefile
│   │   ├── redist.txt
│   │   ├── sources
│   │   └── triage.ini
│   ├── rtlist/
│   │   ├── makefile
│   │   ├── rtlist.cpp
│   │   ├── rtlist.rc
│   │   └── sources
│   ├── samples/
│   │   ├── adp_ext/
│   │   │   ├── adp_ext.cpp
│   │   │   ├── adp_ext.def
│   │   │   ├── adp_ext.rc
│   │   │   ├── dbgexts.cpp
│   │   │   ├── dbgexts.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dumpstk/
│   │   │   ├── dumpstk.cpp
│   │   │   ├── makefile
│   │   │   ├── out.cpp
│   │   │   ├── out.hpp
│   │   │   └── sources
│   │   ├── exts/
│   │   │   ├── dbgexts.cpp
│   │   │   ├── dbgexts.def
│   │   │   ├── dbgexts.h
│   │   │   ├── dbgexts.rc
│   │   │   ├── exts.cpp
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   └── sources
│   │   ├── healer/
│   │   │   ├── test/
│   │   │   │   ├── healtest.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── healer.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── simplext/
│   │       ├── exts.c
│   │       ├── makefile
│   │       ├── readme.txt
│   │       ├── simple.c
│   │       ├── simple.def
│   │       ├── simple.h
│   │       ├── simple.rc
│   │       └── sources
│   ├── savedump/
│   │   ├── erdirty.cpp
│   │   ├── erdirty.h
│   │   ├── erwatch.cpp
│   │   ├── erwatch.h
│   │   ├── makefile
│   │   ├── res.rc
│   │   ├── savedump.cpp
│   │   ├── savedump.h
│   │   ├── sdevents.mc
│   │   └── sources
│   ├── scripts/
│   │   └── symsrvtools/
│   │       ├── echotime.exe
│   │       ├── getp.pm
│   │       ├── rel_con.cmd
│   │       ├── sleep.exe
│   │       ├── symbols.ini
│   │       ├── symchk.exe
│   │       ├── symsrv.cmd
│   │       ├── symstore.exe
│   │       └── whatsnew.pl
│   ├── setup/
│   │   ├── setup_ia64/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── setup_x86/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── msisetup.c
│   │   ├── msisetup.rc
│   │   ├── resource.h
│   │   └── sources.inc
│   ├── snapshot/
│   │   ├── test/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── testsnap.c
│   │   ├── makefile
│   │   ├── snapshot.cpp
│   │   ├── snapshot.def
│   │   ├── snapshot.rc
│   │   └── sources
│   ├── symsrv/
│   │   ├── symsrv/
│   │   │   ├── dload.c
│   │   │   ├── globals.c
│   │   │   ├── inet.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── symsrv.c
│   │   │   ├── symsrv.def
│   │   │   ├── symsrv.rc
│   │   │   └── symsrvp.h
│   │   ├── symstore/
│   │   │   ├── bin/
│   │   │   │   └── mspdb70.dll
│   │   │   ├── inc/
│   │   │   │   └── pdb.h
│   │   │   ├── lib/
│   │   │   │   ├── i386/
│   │   │   │   │   └── mspdb.lib
│   │   │   │   └── ia64/
│   │   │   │       └── mspdb.lib
│   │   │   ├── scripts/
│   │   │   │   └── symsrv.cmd
│   │   │   ├── makefile
│   │   │   ├── msvcrtp.c
│   │   │   ├── sources
│   │   │   ├── symstore.c
│   │   │   ├── symstore.rc
│   │   │   ├── symutil.c
│   │   │   └── symutil.h
│   │   ├── dirs
│   │   └── symsrv.h
│   ├── symtodbg/
│   │   ├── cvtodbg/
│   │   │   ├── cvtodbg.cpp
│   │   │   ├── cvtodbg.rc
│   │   │   ├── cvtodbg.rcv
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── include/
│   │   │   ├── cv.h
│   │   │   ├── cvcommon.h
│   │   │   ├── cvexefmt.h
│   │   │   ├── cvinfo.h
│   │   │   ├── strings.h
│   │   │   └── symcvt.h
│   │   ├── matchsym/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── matchsym.cpp
│   │   │   ├── matchsym.rc
│   │   │   ├── matchsym.rcv
│   │   │   ├── sources
│   │   │   ├── symdef.h
│   │   │   ├── symres.cpp
│   │   │   └── symres.h
│   │   ├── symcvt/
│   │   │   ├── cofftocv.c
│   │   │   ├── cvcommon.c
│   │   │   ├── file.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── symcvt.c
│   │   │   ├── symcvt.def
│   │   │   ├── symcvt.rc
│   │   │   ├── symcvt.rcv
│   │   │   └── symtocv.c
│   │   ├── symedit/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── symedit.c
│   │   │   ├── symedit.rc
│   │   │   └── symedit.rcv
│   │   ├── txtfiles/
│   │   │   ├── makefile
│   │   │   ├── s2d.cmd
│   │   │   ├── s2d_readme.txt
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── s2d.cmd
│   │   └── sources.inc
│   ├── windbg/
│   │   ├── bitmaps/
│   │   │   ├── asm.ico
│   │   │   ├── help.cur
│   │   │   ├── local.ico
│   │   │   ├── memory.ico
│   │   │   ├── ncmdwin.ico
│   │   │   ├── procthrd.ico
│   │   │   ├── reg.ico
│   │   │   ├── source.ico
│   │   │   ├── spad.ico
│   │   │   ├── stack.ico
│   │   │   ├── toolbar.bmp
│   │   │   ├── watch.ico
│   │   │   └── windbg.ico
│   │   ├── arrange.cpp
│   │   ├── callswin.cpp
│   │   ├── callswin.h
│   │   ├── cmdwin.cpp
│   │   ├── cmdwin.h
│   │   ├── cmnwin.cpp
│   │   ├── cmnwin.h
│   │   ├── cwcreate.cpp
│   │   ├── dialogs.dlg
│   │   ├── dialogs.h
│   │   ├── docwin.cpp
│   │   ├── docwin.h
│   │   ├── dualwin.cpp
│   │   ├── dualwin.h
│   │   ├── engine.cpp
│   │   ├── engine.h
│   │   ├── fncdefs.h
│   │   ├── format.cpp
│   │   ├── format.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── memlist.h
│   │   ├── memopts.cpp
│   │   ├── memwin.cpp
│   │   ├── memwin.h
│   │   ├── menu.cpp
│   │   ├── menu.h
│   │   ├── miscdbg.cpp
│   │   ├── miscdbg.h
│   │   ├── prcdlg.cpp
│   │   ├── prcdlg.h
│   │   ├── prcmain.cpp
│   │   ├── precomp.hxx
│   │   ├── res_str.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── statebuf.cpp
│   │   ├── statebuf.h
│   │   ├── status.cpp
│   │   ├── status.h
│   │   ├── toolbar.cpp
│   │   ├── toolbar.h
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── windbg.cpp
│   │   ├── windbg.h
│   │   ├── windbg.rc
│   │   ├── wrkspace.cpp
│   │   └── wrkspace.h
│   ├── dbgver.cmd
│   ├── debuggers.cmd
│   ├── dirs
│   ├── placefil.txt
│   ├── project.mk
│   └── prop.cmd
├── delnode/
│   ├── delnode.c
│   ├── delnode.rc
│   ├── makefile
│   └── sources
├── delrp/
│   ├── delrp.c
│   ├── delrp.rc
│   ├── delrpmsg.mc
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── depends/
│   ├── bins.20/
│   │   ├── amd64/
│   │   │   ├── depends.cnt
│   │   │   ├── depends.dll
│   │   │   ├── depends.exe
│   │   │   └── depends.hlp
│   │   ├── i386/
│   │   │   ├── depends.cnt
│   │   │   ├── depends.dll
│   │   │   ├── depends.exe
│   │   │   └── depends.hlp
│   │   ├── ia64/
│   │   │   ├── depends.cnt
│   │   │   ├── depends.dll
│   │   │   ├── depends.exe
│   │   │   └── depends.hlp
│   │   ├── binplace.txt
│   │   ├── makefile
│   │   └── sources
│   └── dirs
├── devmap/
│   ├── devmap.c
│   ├── devmap.rc
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── diff/
│   ├── diff.c
│   ├── diff.rc
│   ├── makefile
│   └── sources
├── diskmon/
│   ├── diskmon.c
│   ├── diskmon.dlg
│   ├── diskmon.h
│   ├── diskmon.ico
│   ├── diskmon.rc
│   ├── gauge.c
│   ├── gauge.h
│   ├── id.h
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── diskperf/
│   ├── diskperf.c
│   ├── diskperf.h
│   ├── diskperf.rc
│   ├── makefile
│   └── sources
├── dload/
│   ├── imagehlp.c
│   ├── makefile
│   ├── sdktoolspch.h
│   └── sources
├── dosdev/
│   ├── dosdev.c
│   ├── dosdev.rc
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── drivemap/
│   ├── drivemap.c
│   ├── drivemap.rc
│   ├── makefile
│   └── sources
├── dskbench/
│   ├── dskbench.c
│   ├── dskbench.h
│   ├── dskbench.rc
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── dskdump/
│   ├── dskdump.c
│   ├── dskdump.h
│   ├── dskdump.rc
│   ├── makefile
│   └── sources
├── du/
│   ├── du.c
│   ├── du.rc
│   ├── makefile
│   └── sources
├── dumpclip/
│   ├── dumpclip.c
│   ├── dumpclip.rc
│   ├── makefile
│   └── sources
├── dumppo/
│   ├── dumppo.c
│   ├── makefile
│   └── sources
├── ech/
│   ├── ech.c
│   ├── ech.rc
│   ├── makefile
│   └── sources
├── echotime/
│   ├── echotime.c
│   ├── echotime.rc
│   ├── makefile
│   └── sources
├── efinvram/
│   ├── efinvram.c
│   ├── efinvram.h
│   ├── efinvram.rc
│   ├── makefile
│   ├── memory.c
│   ├── menu.c
│   └── sources
├── emptydirs/
│   ├── exe/
│   │   ├── emptydirs.c
│   │   ├── emptydirs.rc
│   │   ├── makefile
│   │   ├── precomp.h
│   │   └── sources
│   ├── scanlib/
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── scan.c
│   │   ├── scan.h
│   │   ├── sources
│   │   └── utils.c
│   └── dirs
├── ethstat/
│   ├── ethstat.c
│   ├── ethstat.h
│   ├── ethstat.rc
│   ├── makefile
│   ├── netstats.c
│   └── sources
├── exctrlst/
│   ├── exctrdlg.cpp
│   ├── exctrdlg.h
│   ├── exctrlst.cpp
│   ├── exctrlst.doc
│   ├── exctrlst.h
│   ├── exctrlst.ico
│   ├── exctrlst.rc
│   ├── exctrlst.rc2
│   ├── exctrlst.txt
│   ├── makefile
│   ├── resource.h
│   ├── sources
│   ├── stdafx.cpp
│   └── stdafx.h
├── exp/
│   ├── exp.c
│   ├── exp.rc
│   ├── makefile
│   └── sources
├── extag/
│   ├── extag.c
│   ├── makefile
│   ├── res.rc
│   └── sources
├── fcom/
│   ├── fcom.c
│   ├── fcom.rc
│   ├── makefile
│   └── sources
├── filever/
│   ├── filever.c
│   ├── filever.h
│   ├── filever.rc
│   ├── makefile
│   └── sources
├── frespace/
│   ├── frespace.cpp
│   ├── frespace.rc
│   ├── makefile
│   └── sources
├── fsdump/
│   ├── cli/
│   │   ├── fsdump.cpp
│   │   ├── fsdump.rc
│   │   ├── makefile
│   │   └── sources
│   ├── inc/
│   │   ├── bsfixalloc.h
│   │   ├── bsstring.h
│   │   ├── direntrs.h
│   │   ├── engine.h
│   │   ├── exclproc.h
│   │   ├── params.h
│   │   ├── volstate.h
│   │   ├── vs_hash.h
│   │   └── vs_list.h
│   ├── lib/
│   │   ├── bsfixalloc.cpp
│   │   ├── bsstring.cpp
│   │   ├── direntrs.cpp
│   │   ├── engine.cpp
│   │   ├── exclproc.cpp
│   │   ├── extattr.cpp
│   │   ├── extattr.h
│   │   ├── hardlink.cpp
│   │   ├── hardlink.h
│   │   ├── makefile
│   │   ├── match.cpp
│   │   ├── match.h
│   │   ├── params.cpp
│   │   ├── sources
│   │   ├── stdafx.h
│   │   └── volstate.cpp
│   ├── dirs
│   ├── fsdump.doc
│   ├── fsdump.mk
│   └── owner.txt
├── ftc/
│   ├── app.rc
│   ├── ftc.cxx
│   ├── makefile
│   └── sources
├── generr/
│   ├── generr.c
│   ├── generr.rc
│   ├── makefile
│   └── sources
├── genlvl/
│   ├── genlvl.c
│   ├── genlvl.rc
│   ├── makefile
│   └── sources
├── gensrv/
│   ├── gensrv.c
│   ├── gensrv.rc
│   ├── makefile
│   └── sources
├── getbin/
│   ├── dialogs.dlg
│   ├── getbin.c
│   ├── getbin.h
│   ├── getbin.rc
│   ├── makefile
│   └── sources
├── gflags/
│   ├── gflags.cxx
│   ├── gflags.dlg
│   ├── gflags.h
│   ├── gflags.rc
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── gutils/
│   ├── gbit.c
│   ├── gdate.c
│   ├── gfile.c
│   ├── gmem.c
│   ├── gutils.c
│   ├── gutils.def
│   ├── gutils.dlg
│   ├── gutils.h
│   ├── gutils.rc
│   ├── gutilsrc.h
│   ├── horzline.cur
│   ├── libentry.asm
│   ├── list
│   ├── list.c
│   ├── list.h
│   ├── make.nt
│   ├── make.w16
│   ├── makefile
│   ├── sockets.c
│   ├── sources
│   ├── status.c
│   ├── table.c
│   ├── table.h
│   ├── tpaint.c
│   ├── tprint.c
│   ├── tpriv.h
│   ├── tree.c
│   ├── tree.h
│   ├── tscroll.c
│   ├── utils.c
│   └── vertline.cur
├── hd/
│   ├── hd.c
│   ├── hd.h
│   ├── hd.rc
│   ├── makefile
│   └── sources
├── hdivide/
│   ├── getopt.c
│   ├── hdivide.cpp
│   ├── hdivide.htm
│   ├── hdivide.rc
│   ├── makefile
│   └── sources
├── he/
│   ├── he.c
│   ├── he.rc
│   ├── hexedit.c
│   ├── hexedit.h
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── head/
│   ├── head.c
│   ├── head.rc
│   ├── makefile
│   └── sources
├── hextract/
│   ├── hextract.c
│   ├── hextract.def
│   ├── hextract.rc
│   ├── makefile
│   └── sources
├── hivepp/
│   ├── charmap.c
│   ├── charmap.h
│   ├── error.c
│   ├── getflags.c
│   ├── getflags.h
│   ├── getmsg.c
│   ├── getmsg.h
│   ├── globals.c
│   ├── grammar.h
│   ├── hivepp.c
│   ├── ltoa.c
│   ├── makefile
│   ├── msgs.h
│   ├── p0defs.h
│   ├── p0expr.c
│   ├── p0gettok.c
│   ├── p0io.c
│   ├── p0io.h
│   ├── p0keys.c
│   ├── p0macros.c
│   ├── p0prepro.c
│   ├── p1sup.c
│   ├── p1types.h
│   ├── pkeyw.ind
│   ├── pkeyw.inf
│   ├── pkeyw.key
│   ├── pkeyw.tab
│   ├── rcpp.rc
│   ├── rcppdecl.h
│   ├── rcppext.h
│   ├── rcpptype.h
│   ├── rcpputil.c
│   ├── rcunicod.c
│   ├── rcunicod.h
│   ├── scanner.c
│   ├── sources
│   ├── strings.h
│   ├── symbols.h
│   ├── tokdat.h
│   ├── tokens.c
│   └── trees.h
├── hotfixmanager/
│   ├── ocx/
│   │   ├── clistviews.cpp
│   │   ├── clistviews.h
│   │   ├── database.cpp
│   │   ├── database.h
│   │   ├── dlldata.c
│   │   ├── hotfixmanager.aps
│   │   ├── hotfixmanager.cpp
│   │   ├── hotfixmanager.def
│   │   ├── hotfixmanager.edb
│   │   ├── hotfixmanager.h
│   │   ├── hotfixmanager.idl
│   │   ├── hotfixmanager.ncb
│   │   ├── hotfixmanager.opt
│   │   ├── hotfixmanager.rc
│   │   ├── hotfixmanager.tlb
│   │   ├── hotfixmanager_i.c
│   │   ├── hotfixmanager_p.c
│   │   ├── hotfixmanagerps.def
│   │   ├── hotfixmanagerps.mk
│   │   ├── hotfixoc.bmp
│   │   ├── hotfixocx.cpp
│   │   ├── hotfixocx.h
│   │   ├── hotfixocx.rgs
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   └── template.tpl
│   └── snapin/
│       ├── bmp00001.bmp
│       ├── dlldatax.c
│       ├── dlldatax.h
│       ├── hotfix_m.bmp
│       ├── hotfix_manager.cpp
│       ├── hotfix_manager.def
│       ├── hotfix_manager.h
│       ├── hotfix_manager.rgs
│       ├── hotfix_snapin.aps
│       ├── hotfix_snapin.rc
│       ├── hotfix_snapin.tlb
│       ├── hotfixma.bmp
│       ├── hotfixmanager.aps
│       ├── hotfixmanager.cpp
│       ├── hotfixmanager.def
│       ├── hotfixmanager.h
│       ├── hotfixmanager.idl
│       ├── hotfixmanager.ncb
│       ├── hotfixmanager.opt
│       ├── hotfixmanager.tlb
│       ├── hotfixmanager_i.c
│       ├── hotfixmanagerps.def
│       ├── hotfixmanagerps.mk
│       ├── makefile
│       ├── resource.h
│       ├── sources
│       ├── stdafx.cpp
│       └── stdafx.h
├── hsplit/
│   ├── hsfile.c
│   ├── hsglobal.c
│   ├── hsparse.c
│   ├── hsplit.c
│   ├── hsplit.h
│   ├── hsplit.rc
│   ├── hsutil.c
│   ├── makefile
│   ├── readme.txt
│   └── sources
├── ia64/
│   ├── inc/
│   │   └── vxchange.h
│   ├── sscget/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── sscget.c
│   │   └── sscget.rc
│   ├── sscput/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── sscput.c
│   │   └── sscput.rc
│   └── dirs
├── iasinfdb/
│   ├── bitvec.h
│   ├── command.cpp
│   ├── command.h
│   ├── database.cpp
│   ├── database.h
│   ├── helper.cpp
│   ├── iasinfdb.rc
│   ├── inf2db.cpp
│   ├── inf2db.h
│   ├── makefile
│   ├── precomp.hpp
│   ├── simpletableex.cpp
│   ├── simpletableex.h
│   ├── simtable.cpp
│   ├── simtable.h
│   └── sources
├── idlemon/
│   ├── idlemon.c
│   ├── idlemon.rc
│   ├── makefile
│   └── sources
├── idwlog/
│   ├── files.cpp
│   ├── files.h
│   ├── idw_dbg.cpp
│   ├── idw_dbg.h
│   ├── idwlog.cpp
│   ├── idwlog.dsp
│   ├── idwlog.dsw
│   ├── idwlog.h
│   ├── idwlog.opt
│   ├── idwlog.plg
│   ├── idwlog.rc
│   ├── machines.cpp
│   ├── machines.h
│   ├── makefile
│   ├── netinfo.cpp
│   ├── netinfo.h
│   ├── network.cpp
│   ├── network.h
│   ├── resource.h
│   ├── server.h
│   ├── servers.cpp
│   ├── service.cpp
│   ├── service.h
│   └── sources
├── infgen/
│   ├── samples/
│   │   ├── sample.cmd
│   │   └── sample.js
│   ├── factory.cpp
│   ├── infgen.cpp
│   ├── infgen.def
│   ├── infgen.h
│   ├── infgen.rc
│   ├── interface.idl
│   ├── makefile
│   ├── message.mc
│   ├── simpledb.cpp
│   ├── simpledb.h
│   └── sources
├── ini/
│   ├── ini.c
│   ├── ini.h
│   ├── ini.rc
│   ├── makefile
│   └── sources
├── ioverify/
│   ├── ioverify.rc
│   ├── main.cxx
│   ├── makefile
│   ├── regutil.cxx
│   ├── regutil.hxx
│   ├── resid.hxx
│   ├── resutil.cxx
│   ├── resutil.hxx
│   └── sources
├── job/
│   ├── job.c
│   ├── job.rc
│   ├── jobmgr.h
│   ├── makefile
│   ├── proc.c
│   ├── query.c
│   ├── sources
│   └── utils.c
├── kbdtool/
│   ├── getopt.c
│   ├── kbdtool.rc
│   ├── kbdtxt2c.c
│   ├── kbdx.h
│   ├── makefile
│   ├── sources
│   └── syntax.txt
├── kerntwk/
│   ├── dialogs.dlg
│   ├── dialogs.h
│   ├── kerntwk.c
│   ├── kerntwk.ico
│   ├── kerntwk.rc
│   ├── makefile
│   ├── makefile.inc
│   ├── sockpage.h
│   ├── sources
│   ├── tcppage.h
│   ├── twkeng.c
│   └── twkeng.h
├── kverify/
│   ├── genutil.cxx
│   ├── genutil.hxx
│   ├── kverify.rc
│   ├── main.cxx
│   ├── makefile
│   ├── makefile.inc
│   ├── regutil.cxx
│   ├── regutil.hxx
│   ├── resid.hxx
│   ├── resutil.cxx
│   ├── resutil.hxx
│   └── sources
├── leakyapp/
│   ├── res/
│   │   ├── leakyapp.ico
│   │   └── leakyapp.rc2
│   ├── leakyapp.cpp
│   ├── leakyapp.h
│   ├── leakyapp.rc
│   ├── leakyapp.txt
│   ├── leakydlg.cpp
│   ├── leakydlg.h
│   ├── makefile
│   ├── resource.h
│   ├── sources
│   ├── stdafx.cpp
│   └── stdafx.h
├── link16/
│   ├── implib/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── link16/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── bndrel.h
│   ├── bndtrn.h
│   ├── comdat.c
│   ├── config.h
│   ├── dirs
│   ├── errors.c
│   ├── extern.h
│   ├── hsort.c
│   ├── impexp.c
│   ├── impexp.h
│   ├── implib.c
│   ├── implib.rc
│   ├── implib.y
│   ├── impliber.c
│   ├── impliber.h
│   ├── impliber.txt
│   ├── isymfile.h
│   ├── l3216msg.c
│   ├── link16.def
│   ├── link16.rc
│   ├── lnk5msg.lst
│   ├── lnkio.h
│   ├── lnkmsg.eng
│   ├── lnkmsg.h
│   ├── minlit.h
│   ├── mkmsg.exe
│   ├── myacc.exe
│   ├── myypars.c
│   ├── newadr.c
│   ├── newcmd.c
│   ├── newdeb.c
│   ├── newdeb.h
│   ├── newdef.c
│   ├── newdef.y
│   ├── newent.c
│   ├── newexe.h
│   ├── newfix.c
│   ├── newflg.c
│   ├── newini.c
│   ├── newlib.c
│   ├── newmap3.c
│   ├── newmap5.c
│   ├── newout3.c
│   ├── newout5.c
│   ├── newpar.c
│   ├── newpri.c
│   ├── newsta.c
│   ├── newstr.c
│   ├── newsym.c
│   ├── newtp1.c
│   ├── newtp2.c
│   ├── newtrn.c
│   ├── newutl.c
│   ├── nmsg.h
│   ├── pack.c
│   ├── qbsym.c
│   ├── stdio20.c
│   ├── stdio20.h
│   ├── undname.cxx
│   ├── undname.h
│   ├── undname.hxx
│   ├── undname.inl
│   ├── ver3216.c
│   ├── ver3216.h
│   ├── verimp.h
│   ├── version.h
│   └── vm.h
├── linkd/
│   ├── linkd.c
│   ├── linkd.rc
│   ├── linkdmsg.mc
│   ├── makefile
│   └── sources
├── links/
│   ├── link.c
│   ├── links.c
│   ├── links.rc
│   ├── makefile
│   └── sources
├── list/
│   ├── lcut.c
│   ├── ldisp.c
│   ├── linit.c
│   ├── list.c
│   ├── list.h
│   ├── list.rc
│   ├── lmisc.c
│   ├── lread.c
│   ├── lsearch.c
│   ├── makefile
│   ├── newldis.c
│   └── sources
├── listmung/
│   ├── list
│   ├── listmung.c
│   ├── listmung.def
│   ├── listmung.new
│   ├── listmung.rc
│   ├── makefile
│   ├── sources
│   └── template
├── loc/
│   ├── loc.c
│   ├── loc.h
│   ├── loc.rc
│   ├── makefile
│   └── sources
├── logerr/
│   ├── logerr.cpp
│   ├── logerr.rc
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── ls/
│   ├── ls.c
│   ├── ls.rc
│   ├── makefile
│   └── sources
├── m4/
│   ├── assert.c
│   ├── at.c
│   ├── builtin.c
│   ├── crackle.c
│   ├── data.c
│   ├── define.c
│   ├── divert.c
│   ├── divert.h
│   ├── each.c
│   ├── eval.c
│   ├── gc.c
│   ├── hash.c
│   ├── io.c
│   ├── io.h
│   ├── m4.h
│   ├── m4.man
│   ├── m4.rc
│   ├── m4.txt
│   ├── m4ctype.h
│   ├── main.c
│   ├── makefile
│   ├── makefile.x
│   ├── mem.c
│   ├── mem.h
│   ├── obj.c
│   ├── predef.c
│   ├── sources
│   ├── stream.c
│   ├── stream.h
│   ├── string.c
│   ├── tok.h
│   ├── token.c
│   └── xtoken.c
├── mapmsg/
│   ├── makefile
│   ├── mapmsg.c
│   ├── mapmsg.def
│   ├── mapmsg.h
│   ├── mapmsg.rc
│   └── sources
├── mapsym/
│   ├── makefile
│   ├── mapsym.c
│   ├── mapsym.h
│   ├── mapsym.rc
│   └── sources
├── masm/
│   ├── masmqa/
│   │   ├── m386/
│   │   │   ├── m386err/
│   │   │   │   ├── checknt.cmd
│   │   │   │   ├── checknt0.cmd
│   │   │   │   ├── testnt.cmd
│   │   │   │   └── testnt0.cmd
│   │   │   ├── m386misc/
│   │   │   │   ├── checknt.cmd
│   │   │   │   ├── testnt.cmd
│   │   │   │   └── testnt0.cmd
│   │   │   ├── m386ops/
│   │   │   │   ├── checknt.cmd
│   │   │   │   ├── testnt.cmd
│   │   │   │   └── testnt0.cmd
│   │   │   └── win386/
│   │   │       ├── init/
│   │   │       │   ├── checknt.cmd
│   │   │       │   ├── testnt.cmd
│   │   │       │   └── testnt0.cmd
│   │   │       ├── mmgr/
│   │   │       │   ├── checknt.cmd
│   │   │       │   ├── testnt.cmd
│   │   │       │   └── testnt0.cmd
│   │   │       ├── vdmm/
│   │   │       │   ├── checknt.cmd
│   │   │       │   ├── testnt.cmd
│   │   │       │   └── testnt0.cmd
│   │   │       ├── vemmd/
│   │   │       │   ├── checknt.cmd
│   │   │       │   ├── testnt.cmd
│   │   │       │   └── testnt0.cmd
│   │   │       ├── vmdm/
│   │   │       │   ├── checknt.cmd
│   │   │       │   ├── testnt.cmd
│   │   │       │   └── testnt0.cmd
│   │   │       ├── vmdosapp/
│   │   │       │   ├── checknt.cmd
│   │   │       │   ├── testnt.cmd
│   │   │       │   └── testnt0.cmd
│   │   │       └── winemm/
│   │   │           ├── checknt.cmd
│   │   │           ├── testnt.cmd
│   │   │           └── testnt0.cmd
│   │   ├── masm500/
│   │   │   ├── checknt.cmd
│   │   │   ├── checknt0.cmd
│   │   │   ├── testnt.cmd
│   │   │   └── testnt0.cmd
│   │   ├── opcodes/
│   │   │   ├── checknt.cmd
│   │   │   ├── testnt.cmd
│   │   │   └── testnt0.cmd
│   │   ├── operator/
│   │   │   ├── checknt.cmd
│   │   │   ├── checknt0.cmd
│   │   │   ├── testnt.cmd
│   │   │   └── testnt0.cmd
│   │   ├── regress/
│   │   │   ├── 8087/
│   │   │   │   ├── checknt.cmd
│   │   │   │   ├── testnt.cmd
│   │   │   │   └── testnt0.cmd
│   │   │   ├── basic/
│   │   │   │   ├── checknt.cmd
│   │   │   │   ├── testnt.cmd
│   │   │   │   └── testnt0.cmd
│   │   │   ├── cobol/
│   │   │   │   ├── checknt.cmd
│   │   │   │   ├── testnt.cmd
│   │   │   │   └── testnt0.cmd
│   │   │   ├── msdos/
│   │   │   │   ├── checknt.cmd
│   │   │   │   ├── testnt.cmd
│   │   │   │   └── testnt0.cmd
│   │   │   ├── mtdos/
│   │   │   │   ├── checknt.cmd
│   │   │   │   ├── testnt.cmd
│   │   │   │   └── testnt0.cmd
│   │   │   └── os2/
│   │   │       └── dos/
│   │   │           ├── checknt.cmd
│   │   │           ├── testnt.cmd
│   │   │           ├── testnt0.cmd
│   │   │           └── testnt5.cmd
│   │   ├── checknt.cmd
│   │   ├── chknt10.cmd
│   │   ├── chknt11.cmd
│   │   ├── chknt20.cmd
│   │   └── testnt.cmd
│   ├── asm86.h
│   ├── asmalloc.c
│   ├── asmchksp.c
│   ├── asmcond.c
│   ├── asmconf.h
│   ├── asmcref.c
│   ├── asmctype.h
│   ├── asmdata.c
│   ├── asmdebug.h
│   ├── asmdir.c
│   ├── asmemit.c
│   ├── asmequ.c
│   ├── asmerr.c
│   ├── asmerrtb.c
│   ├── asmeval.c
│   ├── asmexpr.c
│   ├── asmexpr.h
│   ├── asmfcn.h
│   ├── asmflt.c
│   ├── asmhelp.asm
│   ├── asmindex.h
│   ├── asminp.c
│   ├── asminptb.c
│   ├── asmirp.c
│   ├── asmkeys.h
│   ├── asmkeys.src
│   ├── asmlst.c
│   ├── asmmac.c
│   ├── asmmsg.asm
│   ├── asmmsg.h
│   ├── asmmsg.txt
│   ├── asmmsg2.h
│   ├── asmopc.c
│   ├── asmopcod.c
│   ├── asmopcod.h
│   ├── asmpars.c
│   ├── asmrec.c
│   ├── asmsym.c
│   ├── asmtab.c
│   ├── asmtab.h
│   ├── asmtabt2.c
│   ├── asmtabtb.c
│   ├── asmutl.c
│   ├── cmacros.inc
│   ├── crefmsg.txt
│   ├── fmsghdr.asm
│   ├── genkey.c
│   ├── hash.c
│   ├── makefile
│   ├── makefile.inc
│   ├── makefile.os2
│   ├── makefile.x
│   ├── makev.c
│   ├── masm.def
│   ├── masm386.c
│   ├── masm386.lnk
│   ├── masm386.rc
│   ├── masm5p.lnk
│   ├── mixed.inc
│   ├── mkmsg.c
│   ├── msdos.inc
│   ├── msghdr.c
│   ├── nmsghdr.asm
│   ├── readme
│   ├── sources
│   ├── ui.c
│   ├── version.c
│   └── version.inc
├── mc/
│   ├── makefile
│   ├── mc.c
│   ├── mc.h
│   ├── mc.rc
│   ├── mc.txt
│   ├── mclex.c
│   ├── mcout.c
│   ├── mcparse.c
│   ├── mcutil.c
│   ├── sources
│   └── version.h
├── memavail/
│   ├── makefile
│   ├── makefile.inc
│   ├── memavail.c
│   ├── memavail.rc
│   └── sources
├── memsnap/
│   ├── makefile
│   ├── makefile.inc
│   ├── memfilt.cpp
│   ├── memfilt.rc
│   ├── memfiltres.h
│   ├── memsnap.c
│   ├── memsnap.doc
│   ├── memsnap.rc
│   ├── poolfilt.cpp
│   ├── poolfilt.rc
│   ├── poolfiltres.h
│   ├── poolsnap.c
│   ├── poolsnap.rc
│   ├── sortlog.c
│   ├── sortlog.rc
│   ├── sources
│   └── tags.c
├── mep/
│   ├── browser/
│   │   ├── bsc/
│   │   │   ├── bsc.c
│   │   │   ├── bscdump.c
│   │   │   ├── calltree.c
│   │   │   ├── dump.c
│   │   │   ├── filter.c
│   │   │   ├── format.c
│   │   │   ├── listref.c
│   │   │   ├── makefile
│   │   │   ├── outline.c
│   │   │   ├── printf.c
│   │   │   ├── query.c
│   │   │   ├── revtree.c
│   │   │   ├── sources
│   │   │   ├── stats.c
│   │   │   └── wild.c
│   │   ├── bscdump/
│   │   │   ├── bscdump.c
│   │   │   ├── bscdump.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── thunk.c
│   │   ├── inc/
│   │   │   ├── bsc.h
│   │   │   ├── bscsup.h
│   │   │   ├── hungary.h
│   │   │   ├── mbrcache.h
│   │   │   ├── sbrbsc.h
│   │   │   ├── sbrfdef.h
│   │   │   └── sbrvers.h
│   │   ├── mbrmake/
│   │   │   ├── addtolst.c
│   │   │   ├── casts.h
│   │   │   ├── convert.c
│   │   │   ├── dcodesbr.c
│   │   │   ├── errors.h
│   │   │   ├── extern.h
│   │   │   ├── getsbrec.c
│   │   │   ├── list.c
│   │   │   ├── list.h
│   │   │   ├── makefile
│   │   │   ├── mbrhash.c
│   │   │   ├── mbrmake.c
│   │   │   ├── mbrmake.h
│   │   │   ├── mbrwbsc.c
│   │   │   ├── ord.c
│   │   │   ├── owner.c
│   │   │   ├── profile.h
│   │   │   ├── readbsc.c
│   │   │   ├── sbrproto.h
│   │   │   ├── sbrx.c
│   │   │   ├── sources
│   │   │   ├── vm.c
│   │   │   └── vm.h
│   │   └── dirs
│   ├── extens/
│   │   ├── exthdr/
│   │   │   ├── exthdr.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── filter/
│   │   │   ├── filter.c
│   │   │   ├── filter.def
│   │   │   ├── filter.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── justify/
│   │   │   ├── justify.c
│   │   │   ├── justify.def
│   │   │   ├── justify.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── mbrowse/
│   │   │   ├── calbak.c
│   │   │   ├── makefile
│   │   │   ├── mbr.h
│   │   │   ├── mbrcore.c
│   │   │   ├── mbrdlg.c
│   │   │   ├── mbrevt.c
│   │   │   ├── mbrfile.c
│   │   │   ├── mbrowse.def
│   │   │   ├── mbrqry.c
│   │   │   ├── mbrutil.c
│   │   │   ├── mbrwin.c
│   │   │   └── sources
│   │   ├── mepparty/
│   │   │   ├── makefile
│   │   │   ├── mepparty.c
│   │   │   ├── mepparty.def
│   │   │   ├── mepparty.rc
│   │   │   └── sources
│   │   ├── mhelp/
│   │   │   ├── helphck.c
│   │   │   ├── makefile
│   │   │   ├── mep.hlp
│   │   │   ├── mh.h
│   │   │   ├── mhcore.c
│   │   │   ├── mhdisp.c
│   │   │   ├── mhelp.def
│   │   │   ├── mhelp.rc
│   │   │   ├── mhevt.c
│   │   │   ├── mhfile.c
│   │   │   ├── mhlook.c
│   │   │   ├── mhutil.c
│   │   │   ├── mhwin.c
│   │   │   └── sources
│   │   ├── pmatch/
│   │   │   ├── makefile
│   │   │   ├── pmatch.c
│   │   │   ├── pmatch.def
│   │   │   ├── pmatch.rc
│   │   │   └── sources
│   │   ├── skel/
│   │   │   ├── makefile
│   │   │   ├── skel.c
│   │   │   ├── skel.def
│   │   │   └── sources
│   │   ├── tglcase/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tglcase.c
│   │   │   ├── tglcase.def
│   │   │   └── tglcase.rc
│   │   ├── ulcase/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── ulcase.c
│   │   │   ├── ulcase.def
│   │   │   └── ulcase.rc
│   │   ├── winclip/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── winclip.c
│   │   │   ├── winclip.def
│   │   │   └── winclip.rc
│   │   └── dirs
│   ├── help/
│   │   ├── enginlib/
│   │   │   ├── hback.c
│   │   │   ├── hctl.c
│   │   │   ├── hdata.c
│   │   │   ├── help.c
│   │   │   ├── helpcell.c
│   │   │   ├── helpcnt.c
│   │   │   ├── helpdec.c
│   │   │   ├── helpdll.c
│   │   │   ├── helpif.c
│   │   │   ├── hinfo.c
│   │   │   ├── hline.c
│   │   │   ├── hloc.c
│   │   │   ├── makefile
│   │   │   ├── mshelp.def
│   │   │   ├── mshelp.rc
│   │   │   ├── mshelp1.def
│   │   │   └── sources
│   │   ├── htest/
│   │   │   ├── cons.c
│   │   │   ├── cons.h
│   │   │   ├── htest.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── farutil.h
│   │   │   ├── help.h
│   │   │   ├── helpfile.h
│   │   │   ├── helpmake.h
│   │   │   ├── helpsys.h
│   │   │   ├── huffman.h
│   │   │   ├── rtf.h
│   │   │   ├── vm.h
│   │   │   └── zlib.h
│   │   ├── mshelp/
│   │   │   ├── help.c
│   │   │   ├── makefile
│   │   │   ├── mshelp.def
│   │   │   ├── mshelp.rc
│   │   │   ├── mshelp1.def
│   │   │   └── sources
│   │   └── dirs
│   ├── inc/
│   │   ├── cmds.h
│   │   ├── console.h
│   │   ├── ext.h
│   │   ├── extint.h
│   │   ├── keyboard.h
│   │   ├── keys.h
│   │   ├── menu.h
│   │   ├── mep.h
│   │   ├── mepext.h
│   │   ├── meptype.h
│   │   ├── mouse.h
│   │   ├── msg.h
│   │   └── version.h
│   ├── src/
│   │   ├── arg.c
│   │   ├── assign.c
│   │   ├── build.c
│   │   ├── cdelete.c
│   │   ├── cmd.c
│   │   ├── compile.c
│   │   ├── console.c
│   │   ├── cursor.c
│   │   ├── delete.c
│   │   ├── display.c
│   │   ├── dline.c
│   │   ├── env.c
│   │   ├── event.c
│   │   ├── file.c
│   │   ├── fileio.c
│   │   ├── fscan.c
│   │   ├── getstr.c
│   │   ├── graphic.c
│   │   ├── hilite.c
│   │   ├── insert.c
│   │   ├── key.c
│   │   ├── keyboard.c
│   │   ├── lang.c
│   │   ├── ldelete.c
│   │   ├── linsert.c
│   │   ├── list.c
│   │   ├── load.c
│   │   ├── macro.c
│   │   ├── makefile
│   │   ├── mark.c
│   │   ├── mep.c
│   │   ├── mep.ico
│   │   ├── mep.rc
│   │   ├── mepstr.c
│   │   ├── mouse.c
│   │   ├── newline.c
│   │   ├── pbal.c
│   │   ├── pick.c
│   │   ├── record.c
│   │   ├── replace.c
│   │   ├── search.c
│   │   ├── setfile.c
│   │   ├── show.c
│   │   ├── sources
│   │   ├── statfile.c
│   │   ├── tab.c
│   │   ├── table.c
│   │   ├── textline.c
│   │   ├── transkey.c
│   │   ├── undo.c
│   │   ├── untab.c
│   │   ├── window.c
│   │   ├── word.c
│   │   ├── z19.c
│   │   ├── zaux.c
│   │   ├── zdebug.c
│   │   ├── zexit.c
│   │   ├── zinit.c
│   │   ├── zprint.c
│   │   ├── zspawn.c
│   │   ├── zthread.c
│   │   └── zutil.c
│   └── dirs
├── mkmsg/
│   ├── i386/
│   │   └── mkmsg.exe
│   ├── makefile
│   ├── mkmsg.c
│   ├── mkmsg.rc
│   └── sources
├── mkupdate/
│   ├── makefile
│   ├── mkupdate.c
│   ├── mkupdate.h
│   ├── mkupdate.rc
│   └── sources
├── mrc/
│   ├── makefile
│   ├── mrc.c
│   ├── mrc.rc
│   ├── sources
│   └── sources.txt
├── mtscript/
│   ├── docs/
│   │   ├── config_schema.xml
│   │   ├── config_template.xml
│   │   ├── env_template.xml
│   │   ├── enviro_schema.xml
│   │   ├── exec_commands.txt
│   │   ├── mtscript architecture.vsd
│   │   ├── protocols.txt
│   │   ├── publish public files.doc
│   │   └── usage.txt
│   ├── exe/
│   │   ├── x86/
│   │   │   └── mshtmdbg.lib
│   │   ├── config.dlg
│   │   ├── config.res
│   │   ├── dialogs.cxx
│   │   ├── factory.cxx
│   │   ├── machine.cxx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── msgbox.dlg
│   │   ├── msgbox.res
│   │   ├── mtscript.cxx
│   │   ├── mtscript.ico
│   │   ├── mtscript.rc
│   │   ├── mtscript_small.ico
│   │   ├── proccomm.cxx
│   │   ├── resizer.cxx
│   │   ├── selfreg.inx
│   │   ├── sources
│   │   ├── status.dlg
│   │   ├── status.res
│   │   └── statusdialog.cxx
│   ├── external/
│   │   └── x86/
│   │       ├── mshtmdbg.dll
│   │       └── mtrcopy.dll
│   ├── inc/
│   │   ├── config.h
│   │   ├── cstr.h
│   │   ├── dialogs.h
│   │   ├── dispid.h
│   │   ├── dynary.h
│   │   ├── empty.cxx
│   │   ├── f3debug.h
│   │   ├── factory.h
│   │   ├── headers.hxx
│   │   ├── hostobj.h
│   │   ├── localobj.h
│   │   ├── machine.h
│   │   ├── makefile
│   │   ├── mem.h
│   │   ├── msgbox.h
│   │   ├── mshtmdbg.h
│   │   ├── mtscript.idl
│   │   ├── mtverp.h
│   │   ├── proccomm.h
│   │   ├── process.h
│   │   ├── regsettingsio.h
│   │   ├── resizer.h
│   │   ├── script.h
│   │   ├── sources
│   │   ├── statusdialog.h
│   │   ├── thrdcomm.h
│   │   ├── threadlock.h
│   │   ├── types.h
│   │   └── w4warn.h
│   ├── localobj/
│   │   ├── factory.cxx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mtlocal.def
│   │   ├── mtlocal.rc
│   │   ├── object.cxx
│   │   ├── selfreg.inx
│   │   └── sources
│   ├── proxy/
│   │   ├── makefile
│   │   ├── mtscrprx.def
│   │   ├── scrproc.idl
│   │   ├── scrproc.rc
│   │   └── sources
│   ├── scrhost/
│   │   ├── automation.cxx
│   │   ├── evtsink.cxx
│   │   ├── makefile
│   │   ├── process.cxx
│   │   ├── script.cxx
│   │   ├── smtp.cxx
│   │   ├── sources
│   │   └── ssite.cxx
│   ├── scripts/
│   │   ├── buildreport.js
│   │   ├── config_schema.xml
│   │   ├── enviro_schema.xml
│   │   ├── harness.js
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── master.js
│   │   ├── msgqueue.js
│   │   ├── mtscript.js
│   │   ├── pingtest.js
│   │   ├── publicdataupdate.js
│   │   ├── remotetst.js
│   │   ├── robocopy.js
│   │   ├── sendmail.js
│   │   ├── slave.js
│   │   ├── slaveproxy.js
│   │   ├── slavetask.js
│   │   ├── sources
│   │   ├── staticstrings.js
│   │   ├── stopwatch.js
│   │   ├── stress.js
│   │   ├── task.js
│   │   ├── test.js
│   │   ├── threadstest.js
│   │   ├── types.js
│   │   ├── types.xml
│   │   ├── updatestatusvalue.js
│   │   ├── utils.js
│   │   ├── utilthrd.js
│   │   └── xmltypes.js
│   ├── ui/
│   │   └── remotetst.htm
│   ├── util/
│   │   ├── cstr.cxx
│   │   ├── dbgstk.cxx
│   │   ├── dynary.cxx
│   │   ├── makefile
│   │   ├── memutils.cxx
│   │   ├── regdcom.cxx
│   │   ├── regsettingsio.cxx
│   │   ├── sources
│   │   └── thrdcomm.cxx
│   ├── common.inc
│   ├── dirs
│   ├── makefil0
│   └── nuke.bat
├── mttf/
│   ├── main/
│   │   ├── makefile
│   │   ├── mttf.c
│   │   ├── mttf.h
│   │   ├── mttf.ico
│   │   ├── mttf.ini
│   │   ├── mttf.rc
│   │   └── sources
│   ├── setup/
│   │   ├── cmnds.h
│   │   ├── comstf.h
│   │   ├── dospif.h
│   │   ├── getmttf.c
│   │   ├── ids.h
│   │   ├── install.h
│   │   ├── makefile
│   │   ├── progcm.c
│   │   ├── setup.h
│   │   ├── setup.ico
│   │   ├── setup.rc
│   │   ├── setupdef.h
│   │   ├── sources
│   │   └── uilstf.h
│   ├── vwr/
│   │   ├── makefile
│   │   ├── mttfvwr.c
│   │   ├── mttfvwr.rc
│   │   └── sources
│   └── dirs
├── munge/
│   ├── datefix.c
│   ├── makefile
│   ├── munge.c
│   ├── munge.h
│   ├── munge.rc
│   ├── sources
│   └── touni.scr
├── munger/
│   ├── inc/
│   │   ├── debug.h
│   │   ├── locale.h
│   │   ├── regclient.h
│   │   └── struct.h
│   ├── munger/
│   │   ├── comrun.c
│   │   ├── comsub.c
│   │   ├── instlpk.c
│   │   ├── instlpk.h
│   │   ├── makefile
│   │   ├── munger.c
│   │   ├── munger.h
│   │   ├── munger.rc
│   │   ├── resource.h
│   │   ├── sources
│   │   └── syspart.c
│   └── dirs
├── mv/
│   ├── makefile
│   ├── mv.c
│   ├── mv.rc
│   └── sources
├── netjoin/
│   ├── makefile
│   ├── netjoin.c
│   ├── netjoin.rc
│   └── sources
├── netperm/
│   ├── makefile
│   ├── netperm.c
│   ├── netperm.rc
│   └── sources
├── nmake/
│   ├── action.cpp
│   ├── build.cpp
│   ├── charmap.cpp
│   ├── charmap.h
│   ├── command.cpp
│   ├── def.mak
│   ├── error.cpp
│   ├── exec.cpp
│   ├── file.cpp
│   ├── getmsg.h
│   ├── getrcmsg.c
│   ├── globals.cpp
│   ├── globals.h
│   ├── grammar.h
│   ├── ifexpr.cpp
│   ├── init.cpp
│   ├── inline.cpp
│   ├── lexer.cpp
│   ├── macro.cpp
│   ├── makefile
│   ├── makefile.inc
│   ├── nmake.cpp
│   ├── nmake.h
│   ├── nmake.rc
│   ├── nmmsg.jp
│   ├── nmmsg.us
│   ├── nmtime.h
│   ├── parser.cpp
│   ├── precomp.h
│   ├── print.cpp
│   ├── proto.h
│   ├── register.h
│   ├── rpn.cpp
│   ├── rpn.h
│   ├── rule.cpp
│   ├── sources
│   ├── table.h
│   ├── util.cpp
│   ├── utilp.cpp
│   ├── version.h
│   ├── verstamp.h
│   └── win32.cpp
├── nvram/
│   ├── makefile
│   ├── nvram.c
│   ├── nvram.h
│   ├── nvram.rc
│   ├── setnvram.c
│   └── sources
├── objdir/
│   ├── makefile
│   ├── objdir.c
│   ├── objdir.rc
│   └── sources
├── opprec/
│   ├── makefile
│   ├── mat.c
│   ├── opprec.c
│   ├── opprec.h
│   ├── opprec.rc
│   └── sources
├── order/
│   ├── makefile
│   ├── order.c
│   ├── order.rc
│   └── sources
├── packer/
│   ├── makefile
│   ├── packer.c
│   ├── packer.rc
│   └── sources
├── pageheap/
│   ├── _to_do
│   ├── makefile
│   ├── makefile.inc
│   ├── pageheap.cxx
│   ├── sources
│   └── version.rc
├── paranoia/
│   ├── makefile
│   ├── paranoia.c
│   ├── paranoia.rc
│   └── sources
├── parcomp/
│   ├── makefile
│   ├── makefile.inc
│   ├── parcomp.c
│   ├── parcomp.rc
│   ├── parsync.c
│   ├── parsync.rc
│   └── sources
├── passprop/
│   ├── makefile
│   ├── passp.mc
│   ├── passprop.cxx
│   ├── passprop.rc
│   └── sources
├── pcmcmd/
│   ├── getopt.c
│   ├── makefile
│   ├── pch.h
│   ├── pcmcmd.c
│   ├── pcmcmd.h
│   ├── pcmcmd.rc
│   ├── registry.c
│   ├── sources
│   └── tuples.c
├── pcopy/
│   ├── makefile
│   ├── pcopy.c
│   ├── pcopy.rc
│   └── sources
├── pdh/
│   ├── dll/
│   │   └── compose.c
│   ├── inc/
│   │   ├── makefile
│   │   ├── pdh.h
│   │   ├── pdhdefs.txt
│   │   ├── pdhidef.h
│   │   ├── pdhitype.h
│   │   ├── pdhp.h
│   │   ├── perfdata.h
│   │   ├── perftype.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── strings.h
│   │   └── wbemdef.h
│   ├── pdhcalc/
│   │   ├── calcfuns.c
│   │   ├── makefile
│   │   ├── pdhicalc.h
│   │   ├── sources
│   │   └── statfuns.c
│   ├── pdhdll/
│   │   ├── counter.c
│   │   ├── cutils.c
│   │   ├── dllinit.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── pdh.def
│   │   ├── pdh.sld
│   │   ├── pdhdll.rc
│   │   ├── pdhmsg.mc
│   │   ├── perfdata.c
│   │   ├── perfname.c
│   │   ├── perfutil.c
│   │   ├── query.c
│   │   ├── qutils.c
│   │   ├── sources
│   │   ├── strings.c
│   │   └── vbfuncs.c
│   ├── pdhlog/
│   │   ├── log.c
│   │   ├── log_bin.c
│   │   ├── log_bin.h
│   │   ├── log_ctrl.c
│   │   ├── log_pm.c
│   │   ├── log_pm.h
│   │   ├── log_sql.c
│   │   ├── log_sql.h
│   │   ├── log_text.c
│   │   ├── log_text.h
│   │   ├── log_wmi.c
│   │   ├── log_wmi.h
│   │   ├── makefile
│   │   ├── relog.c
│   │   └── sources
│   ├── pdhpla/
│   │   ├── makefile
│   │   ├── pdhpla.dsp
│   │   ├── plogman.cpp
│   │   ├── plogman.h
│   │   ├── regutil.cpp
│   │   ├── sources
│   │   └── wmiutil.cpp
│   ├── pdhui/
│   │   ├── browsdlg.c
│   │   ├── browsdlg.h
│   │   ├── browser.c
│   │   ├── datasrc.c
│   │   ├── datasrc.h
│   │   ├── expldlg.c
│   │   ├── expldlg.h
│   │   ├── makefile
│   │   ├── pdh.rc
│   │   ├── pdhdlgs.h
│   │   ├── pdhui.h
│   │   ├── sources
│   │   └── wildcard.c
│   ├── pdhwmi/
│   │   ├── makefile
│   │   ├── sources
│   │   └── wbem.cpp
│   ├── perfmon5/
│   │   ├── makefile
│   │   ├── perfmon.ico
│   │   ├── perfmon5.c
│   │   ├── perfmon5.h
│   │   ├── perfmon5.rc
│   │   └── sources
│   ├── tests/
│   │   ├── bvt/
│   │   │   ├── makefile
│   │   │   ├── perfval.c
│   │   │   ├── perfval.h
│   │   │   ├── perfval.rc
│   │   │   ├── sources
│   │   │   ├── strings.cpp
│   │   │   └── strings.h
│   │   ├── ctrtest/
│   │   │   ├── bcvc5.tsf
│   │   │   ├── ctrtest.aps
│   │   │   ├── ctrtest.c
│   │   │   ├── ctrtest.dsp
│   │   │   ├── ctrtest.dsw
│   │   │   ├── ctrtest.h
│   │   │   ├── ctrtest.ini
│   │   │   ├── ctrtest.opt
│   │   │   ├── ctrtest.rc
│   │   │   ├── ctrtest_0.ini
│   │   │   ├── ctrtest_information.htm
│   │   │   ├── strings.cpp
│   │   │   └── strings.h
│   │   ├── pdh_test/
│   │   │   ├── res/
│   │   │   │   ├── dph_test.ico
│   │   │   │   └── dph_test.rc2
│   │   │   ├── browsctr.cpp
│   │   │   ├── browsctr.h
│   │   │   ├── brwsctrs.cpp
│   │   │   ├── brwsctrs.h
│   │   │   ├── dph_tdlg.cpp
│   │   │   ├── dph_tdlg.h
│   │   │   ├── dph_test.aps
│   │   │   ├── dph_test.bak
│   │   │   ├── dph_test.clw
│   │   │   ├── dph_test.cpp
│   │   │   ├── dph_test.dsp
│   │   │   ├── dph_test.dsw
│   │   │   ├── dph_test.h
│   │   │   ├── dph_test.mak
│   │   │   ├── dph_test.mdp
│   │   │   ├── dph_test.ncb
│   │   │   ├── dph_test.opt
│   │   │   ├── dph_test.plg
│   │   │   ├── dph_test.rc
│   │   │   ├── dph_test.vcp
│   │   │   ├── dphcidlg.cpp
│   │   │   ├── dphcidlg.h
│   │   │   ├── dphtest.bak
│   │   │   ├── dphtest.vcp
│   │   │   ├── makefile
│   │   │   ├── nolib.cpp
│   │   │   ├── pdhpathtestdialog.cpp
│   │   │   ├── pdhpathtestdialog.h
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── pdhstress/
│   │   │   ├── errormessages.cpp
│   │   │   ├── pdh.h
│   │   │   ├── pdhstress.cpp
│   │   │   ├── pdhstress.dsp
│   │   │   ├── pdhstress.dsw
│   │   │   ├── pdhstress.opt
│   │   │   ├── pdhtest.cpp
│   │   │   ├── pdhtest.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── stuff.cpp
│   │   │   └── stuff.h
│   │   ├── regress/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── showperflib/
│   │   │   ├── bcvc5.tsf
│   │   │   ├── countervaldlg.cpp
│   │   │   ├── countervaldlg.h
│   │   │   ├── default.sup
│   │   │   ├── listperf.cpp
│   │   │   ├── listperf.h
│   │   │   ├── ntreg.cpp
│   │   │   ├── ntreg.h
│   │   │   ├── perfselection.cpp
│   │   │   ├── perfselection.h
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── showperflib.aps
│   │   │   ├── showperflib.clw
│   │   │   ├── showperflib.cpp
│   │   │   ├── showperflib.dsp
│   │   │   ├── showperflib.dsw
│   │   │   ├── showperflib.h
│   │   │   ├── showperflib.rc
│   │   │   ├── showperflibdlg.cpp
│   │   │   ├── showperflibdlg.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── titledb.cpp
│   │   │   └── titledb.h
│   │   └── dirs
│   ├── wbemperf/
│   │   ├── mofs/
│   │   │   ├── perfbase.mof
│   │   │   ├── perfctrs.mof
│   │   │   ├── perfdisk.mof
│   │   │   ├── perfnet.mof
│   │   │   ├── perfos.mof
│   │   │   ├── perfproc.mof
│   │   │   └── wbemperf.mof
│   │   ├── classmap.cpp
│   │   ├── classmap.h
│   │   ├── flexarry.cpp
│   │   ├── flexarry.h
│   │   ├── makefile
│   │   ├── ntperf.cpp
│   │   ├── ntperf.h
│   │   ├── oahelp.inl
│   │   ├── perfacc.cpp
│   │   ├── perfacc.h
│   │   ├── perfhelp.cpp
│   │   ├── perfhelp.h
│   │   ├── refreshr.cpp
│   │   ├── refreshr.h
│   │   ├── server.cpp
│   │   ├── sources
│   │   ├── strings.cpp
│   │   ├── strings.h
│   │   ├── utils.c
│   │   ├── utils.h
│   │   ├── wbemint.idl
│   │   ├── wbemperf.def
│   │   ├── wbemperf.rc
│   │   ├── wbemperf.sld
│   │   ├── wbprfmsg.mc
│   │   ├── wpheader.cpp
│   │   └── wpheader.h
│   └── dirs
├── perflog/
│   ├── mmc/
│   │   ├── makefile
│   │   ├── ntdisk.gif
│   │   ├── pc32.gif
│   │   ├── pdlcnfig.htm
│   │   ├── question.gif
│   │   ├── sources
│   │   └── sysmon.lnk
│   ├── pdlcnfig/
│   │   ├── hlp/
│   │   │   ├── pdlcnfig.cnt
│   │   │   ├── pdlcnfig.hlp
│   │   │   ├── pdlcnfig.hm
│   │   │   ├── pdlcnfig.hpj
│   │   │   ├── pdlcnfig.ph
│   │   │   └── pdlcnfig.rtf
│   │   ├── common.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── makehelp.bat
│   │   ├── outpage.cpp
│   │   ├── outpage.h
│   │   ├── pdlcnfig.cpp
│   │   ├── pdlcnfig.h
│   │   ├── pdlcnfig.ico
│   │   ├── pdlcnfig.rc
│   │   ├── resource.h
│   │   ├── setpage.cpp
│   │   ├── setpage.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── pdlsvc/
│   │   ├── logthred.c
│   │   ├── logutils.h
│   │   ├── makefile
│   │   ├── pdlmsg.mc
│   │   ├── pdlsvc.c
│   │   ├── pdlsvc.h
│   │   ├── pdlsvc.rc
│   │   └── sources
│   └── dirs
├── perfmon/
│   ├── addline.c
│   ├── addline.dlg
│   ├── addline.h
│   ├── addlog.c
│   ├── addlog.dlg
│   ├── addlog.h
│   ├── alert.c
│   ├── alert.h
│   ├── alerts.bmp
│   ├── alrtdisp.dlg
│   ├── alrtoptn.dlg
│   ├── bookmark.c
│   ├── bookmark.h
│   ├── chosecom.c
│   ├── chosecom.dlg
│   ├── command.c
│   ├── command.h
│   ├── counters.c
│   ├── counters.h
│   ├── datasrc.c
│   ├── datasrc.dlg
│   ├── datasrc.h
│   ├── dialogs.c
│   ├── dialogs.h
│   ├── dispoptn.h
│   ├── dlgids.h
│   ├── export.c
│   ├── export.dlg
│   ├── fileopen.c
│   ├── fileopen.h
│   ├── filesave.c
│   ├── fileutil.c
│   ├── fileutil.h
│   ├── globals.h
│   ├── grafdata.c
│   ├── grafdata.h
│   ├── grafdisp.c
│   ├── grafdisp.h
│   ├── graph.c
│   ├── graph.h
│   ├── helpline.rc
│   ├── init.c
│   ├── init.h
│   ├── intrline.c
│   ├── intrline.h
│   ├── legend.c
│   ├── legend.h
│   ├── line.c
│   ├── line.h
│   ├── log.c
│   ├── log.h
│   ├── logdisp.dlg
│   ├── logoptns.c
│   ├── logoptns.dlg
│   ├── logoptns.h
│   ├── logs.bmp
│   ├── makefile
│   ├── menuids.h
│   ├── menus.rc
│   ├── owndraw.h
│   ├── perfdata.c
│   ├── perfdata.h
│   ├── perferr.h
│   ├── perfmon.bmp
│   ├── perfmon.c
│   ├── perfmon.h
│   ├── perfmon.ico
│   ├── perfmon.prf
│   ├── perfmon.rc
│   ├── perfmon4.hlp
│   ├── perfmon4.prf
│   ├── perfmops.c
│   ├── perfmops.h
│   ├── perfmrc.h
│   ├── perfmsg.mc
│   ├── playback.c
│   ├── playback.h
│   ├── pmemory.h
│   ├── pmhelpid.h
│   ├── pmrc.dlg
│   ├── print.h
│   ├── readme.txt
│   ├── registry.c
│   ├── registry.h
│   ├── report.c
│   ├── report.h
│   ├── rptfct.c
│   ├── rptoptns.c
│   ├── rptoptns.dlg
│   ├── rptoptns.h
│   ├── sizes.h
│   ├── sources
│   ├── status.c
│   ├── status.h
│   ├── strids.h
│   ├── strings.rc
│   ├── system.c
│   ├── system.h
│   ├── timefrm.c
│   ├── timefrm.dlg
│   ├── timefrm.h
│   ├── timeline.c
│   ├── timeline.h
│   ├── toolbar.c
│   ├── toolbar.h
│   ├── typedefs.h
│   ├── utils.c
│   ├── utils.h
│   ├── valuebar.c
│   ├── valuebar.h
│   └── winhelpr.h
├── perfmtr/
│   ├── drivers.c
│   ├── lookmon.c
│   ├── makefile
│   ├── memmon.c
│   ├── mminfo.c
│   ├── perfmtr.c
│   ├── perfmtr.rc
│   ├── perfmtrp.h
│   ├── pmon.c
│   ├── poolmon.c
│   ├── sources
│   └── top.c
├── perftool/
│   ├── inc/
│   │   ├── fastctrs.h
│   │   ├── teststat.h
│   │   └── timing.h
│   ├── stat/
│   │   ├── i386/
│   │   │   └── 87ftol.asm
│   │   ├── makefile
│   │   ├── readme
│   │   ├── sources
│   │   ├── stat.c
│   │   └── statw32.def
│   ├── timer/
│   │   ├── makefile
│   │   ├── readme
│   │   ├── sources
│   │   ├── timer.c
│   │   ├── timerw32.def
│   │   └── updlib.cmd
│   ├── wait/
│   │   ├── makefile
│   │   ├── sources
│   │   └── wait.c
│   └── dirs
├── pfmon/
│   ├── debug.c
│   ├── error.c
│   ├── errormsg.mc
│   ├── init.c
│   ├── makefile
│   ├── module.c
│   ├── pfmon.c
│   ├── pfmon.rc
│   ├── pfmonp.h
│   ├── process.c
│   └── sources
├── plperf/
│   ├── makefile
│   ├── plperf.c
│   ├── plperf.rc
│   └── sources
├── pnpinit/
│   ├── makefile
│   ├── makefile.inc
│   ├── pnpinit.c
│   ├── pnpinit.rc
│   └── sources
├── ppr/
│   ├── lpfile.c
│   ├── lplow.c
│   ├── lppage.c
│   ├── lpprint.c
│   ├── lpr.h
│   ├── makefile
│   ├── ppr.c
│   ├── ppr.rc
│   ├── pspage.c
│   └── sources
├── pretty/
│   ├── makefile
│   ├── pretty.c
│   ├── pretty.rc
│   └── sources
├── proccon/
│   ├── clitool/
│   │   ├── clitool.cpp
│   │   ├── clitool.def
│   │   ├── clitool.rc
│   │   ├── makefile
│   │   ├── proccon.msc
│   │   ├── procconcli.ico
│   │   ├── resource.h
│   │   └── sources
│   ├── console/
│   │   ├── proccon.inf
│   │   └── proccon.msc
│   ├── library/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── procconapi.h
│   │   ├── procconclnt.h
│   │   ├── procconlib.cpp
│   │   ├── procconlibmsg.mc
│   │   └── sources
│   ├── mediate/
│   │   ├── makefile
│   │   ├── mediate.ico
│   │   ├── mediate.rc
│   │   ├── pcmediate.cpp
│   │   ├── procconmd8.h
│   │   ├── resource.h
│   │   └── sources
│   ├── service/
│   │   ├── cproccon.cpp
│   │   ├── cprocconclient.cpp
│   │   ├── cproccondb.cpp
│   │   ├── cprocconmgr.cpp
│   │   ├── cprocconuser.cpp
│   │   ├── makefile
│   │   ├── procconmain.cpp
│   │   ├── procconservice.cpp
│   │   ├── procconservice.ico
│   │   ├── procconservice.rc
│   │   ├── procconstrt.cpp
│   │   ├── procconsvc.h
│   │   ├── resource.h
│   │   └── sources
│   ├── snapin/
│   │   ├── res/
│   │   │   ├── aliasrules.ico
│   │   │   ├── header1.bmp
│   │   │   ├── jobhasrule.ico
│   │   │   ├── jobnorule.ico
│   │   │   ├── jobrules.ico
│   │   │   ├── jobs.ico
│   │   │   ├── nodes16.bmp
│   │   │   ├── nodes32.bmp
│   │   │   ├── procconservice.ico
│   │   │   ├── procconsnapin.ico
│   │   │   ├── processes.ico
│   │   │   ├── prochasrule.ico
│   │   │   ├── procnorule.ico
│   │   │   ├── procrules.ico
│   │   │   ├── rarrow.ico
│   │   │   ├── rules.ico
│   │   │   ├── viewtoolbar.bmp
│   │   │   └── watermark1.bmp
│   │   ├── about.cpp
│   │   ├── about.h
│   │   ├── basenode.cpp
│   │   ├── basenode.h
│   │   ├── component.cpp
│   │   ├── component.h
│   │   ├── componentdata.cpp
│   │   ├── componentdata.h
│   │   ├── container.h
│   │   ├── dataobj.cpp
│   │   ├── dataobj.h
│   │   ├── globals.cpp
│   │   ├── globals.h
│   │   ├── helptopics.h
│   │   ├── jobfolder.cpp
│   │   ├── jobitemfolder.cpp
│   │   ├── jobpages.cpp
│   │   ├── jobpages.h
│   │   ├── jobrulefolder.cpp
│   │   ├── makefile
│   │   ├── managementpages.cpp
│   │   ├── managementpages.h
│   │   ├── managementrulewizards.cpp
│   │   ├── managementrulewizards.h
│   │   ├── namerulefolder.cpp
│   │   ├── namerulepages.cpp
│   │   ├── namerulepages.h
│   │   ├── ppage.h
│   │   ├── proccon.cpp
│   │   ├── proccon.def
│   │   ├── proccon.idl
│   │   ├── proccon.rgs
│   │   ├── processfolder.cpp
│   │   ├── processpages.cpp
│   │   ├── processpages.h
│   │   ├── processrulefolder.cpp
│   │   ├── procont_helpids.h
│   │   ├── resource.h
│   │   ├── resource.hm
│   │   ├── rootfolder.cpp
│   │   ├── rootpages.cpp
│   │   ├── rootpages.h
│   │   ├── rulefolder.cpp
│   │   ├── snapin.rc
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── version.cpp
│   │   └── version.h
│   ├── svclib/
│   │   ├── makefile
│   │   ├── procconsvcmsg.mc
│   │   ├── procconutility.cpp
│   │   ├── procconversion.cpp
│   │   ├── procconversion.h
│   │   ├── sources
│   │   └── sources.inc
│   └── dirs
├── procmon/
│   ├── makefile
│   ├── procmon.c
│   ├── procmon.rc
│   └── sources
├── profile/
│   ├── makefile
│   ├── profile.c
│   ├── profile.rc
│   ├── readme.txt
│   └── sources
├── profiler/
│   ├── dll/
│   │   ├── makefile
│   │   ├── profiler.def
│   │   └── sources
│   ├── exe/
│   │   ├── makefile
│   │   └── sources
│   ├── makediff/
│   │   ├── dump.h
│   │   ├── main.c
│   │   ├── main.h
│   │   ├── makefile
│   │   └── sources
│   ├── vxd/
│   │   ├── bin/
│   │   │   └── exvector.vxd
│   │   ├── inc/
│   │   │   ├── devioctl.h
│   │   │   ├── ntddpack.h
│   │   │   ├── packoff.h
│   │   │   └── packon.h
│   │   ├── debug.c
│   │   ├── dispatch.c
│   │   ├── except.h
│   │   ├── exvector.asm
│   │   ├── exvector.def
│   │   ├── exvector.h
│   │   ├── exvector.inc
│   │   ├── exvector.mk
│   │   ├── exvector.rc
│   │   ├── makefile
│   │   └── sources
│   ├── 86dis.c
│   ├── 86dis.h
│   ├── cap.c
│   ├── cap.h
│   ├── clevel.c
│   ├── clevel.h
│   ├── dirs
│   ├── disasm.h
│   ├── dump.c
│   ├── dump.h
│   ├── except.c
│   ├── except.h
│   ├── filter.c
│   ├── filter.h
│   ├── hooks.c
│   ├── hooks.h
│   ├── inject.c
│   ├── inject.h
│   ├── memory.c
│   ├── memory.h
│   ├── profiler.c
│   ├── profiler.h
│   ├── shim2.c
│   ├── shim2.h
│   ├── shimhapi.h
│   ├── thread.c
│   ├── thread.h
│   ├── view.c
│   └── view.h
├── psapi/
│   ├── driver.c
│   ├── makefile
│   ├── mapfile.c
│   ├── module.c
│   ├── perf.c
│   ├── process.c
│   ├── profile.c
│   ├── psapi.def
│   ├── psapi.h
│   ├── psapi.rc
│   ├── sources
│   └── ws.c
├── pstat/
│   ├── makefile
│   ├── makefile.inc
│   ├── ntimer.c
│   ├── pcall.c
│   ├── pstat.c
│   ├── pstat.rc
│   ├── sortcall.c
│   ├── sources
│   ├── svcnames.c
│   ├── syssvc.stb
│   ├── timeit.c
│   └── w32svc.stb
├── pview/
│   ├── acledit.c
│   ├── acledit.h
│   ├── explode.dlg
│   ├── explode.h
│   ├── explode.res
│   ├── lsa.c
│   ├── lsa.h
│   ├── makefile
│   ├── makefile.inc
│   ├── mytoken.c
│   ├── mytoken.h
│   ├── pview.c
│   ├── pview.def
│   ├── pviewp.h
│   ├── pviewrc.rc
│   ├── sources
│   ├── tokedit.c
│   ├── tokedit.h
│   ├── util.c
│   ├── util.h
│   └── vastat.c
├── pviewer/
│   ├── cntrdata.c
│   ├── instdata.c
│   ├── makefile
│   ├── ntwin32.mak
│   ├── objdata.c
│   ├── perfdata.c
│   ├── perfdata.h
│   ├── pview.ico
│   ├── pview.rc
│   ├── pviewdat.c
│   ├── pviewdat.h
│   ├── pviewdlg.dlg
│   ├── pviewdlg.h
│   ├── pviewdlg.rc
│   ├── pviewdlg.res
│   ├── pviewer
│   ├── pviewer.c
│   ├── pviewver.rc
│   └── sources
├── qfecheck/
│   ├── makefile
│   ├── qfecheck.c
│   ├── qfecheck.h
│   ├── qfecheck.rc
│   ├── sources
│   └── spapip.h
├── qgrep/
│   ├── makefile
│   ├── qgrep.c
│   ├── qgrep.rc
│   ├── qmatch.c
│   └── sources
├── ramdiskctrl/
│   ├── makefile
│   ├── ramdiskctrl.c
│   ├── ramdiskctrl.rc
│   └── sources
├── rasdiag/
│   ├── common/
│   │   ├── capture.h
│   │   ├── diagcommon.h
│   │   ├── rasdiag.h
│   │   ├── rasdiag_p.h
│   │   └── rsniffclnt.h
│   ├── private/
│   │   ├── dbgflags.h
│   │   ├── diag.h
│   │   ├── diagctx.h
│   │   ├── ncdebug.h
│   │   ├── ncdefine.h
│   │   ├── ncmem.h
│   │   ├── ncmsz.h
│   │   ├── ncstl.h
│   │   ├── ncstlstr.h
│   │   ├── ncstring.h
│   │   ├── ncvalid.h
│   │   ├── stldeque.h
│   │   ├── stlexcep.h
│   │   ├── stlfunc.h
│   │   ├── stliter.h
│   │   ├── stllist.h
│   │   ├── stlmem.h
│   │   ├── stlnew.h
│   │   ├── stlutil.h
│   │   ├── stlvec.h
│   │   ├── stlxmem.h
│   │   ├── stlxstdd.h
│   │   ├── stlxutil.h
│   │   ├── trace.h
│   │   └── tracetag.h
│   ├── rasdiag/
│   │   ├── capture.cpp
│   │   ├── event.cpp
│   │   ├── event.h
│   │   ├── makefile
│   │   ├── rasdiag.aps
│   │   ├── rasdiag.cpp
│   │   ├── rasdiag.doc
│   │   ├── rasdiag.ico
│   │   ├── rasdiag.rc
│   │   ├── rasdiag2.ico
│   │   ├── rasdiag3.ico
│   │   ├── resource.h
│   │   ├── rsniffclnt.cpp
│   │   └── sources
│   ├── rsniffsvc/
│   │   ├── makefile
│   │   ├── rsniff.cpp
│   │   ├── rsniffsvc.doc
│   │   └── sources
│   ├── dirs
│   └── placefil.txt
├── rc/
│   ├── makefile
│   ├── rc.c
│   ├── rc.rc
│   └── sources
├── rcdll/
│   ├── charmap.c
│   ├── charmap.h
│   ├── common.h
│   ├── error.c
│   ├── getflags.c
│   ├── getflags.h
│   ├── getmsg.c
│   ├── globals.c
│   ├── grammar.h
│   ├── ltoa.c
│   ├── makefile
│   ├── makefile.inc
│   ├── mktable.c
│   ├── newexe.h
│   ├── p0defs.h
│   ├── p0expr.c
│   ├── p0gettok.c
│   ├── p0io.c
│   ├── p0io.h
│   ├── p0keys.c
│   ├── p0macros.c
│   ├── p0prepro.c
│   ├── p1sup.c
│   ├── p1types.h
│   ├── pkeyw.ind
│   ├── pkeyw.inf
│   ├── pkeyw.key
│   ├── pkeyw.tab
│   ├── prerc.c
│   ├── rc.c
│   ├── rc.h
│   ├── rcdefs.h
│   ├── rcdll.c
│   ├── rcdll.def
│   ├── rcdll.rc
│   ├── rcfutil.c
│   ├── rcl.c
│   ├── rcmac.txt
│   ├── rcmenu.c
│   ├── rcmsgs.mc
│   ├── rcnewres.h
│   ├── rcp.c
│   ├── rcpp.c
│   ├── rcpp.err
│   ├── rcppdecl.h
│   ├── rcppext.h
│   ├── rcpptype.h
│   ├── rcpputil.c
│   ├── rcppx.c
│   ├── rcppx.h
│   ├── rcstring.c
│   ├── rctg.c
│   ├── rctp.c
│   ├── rcunicod.c
│   ├── rcunicod.h
│   ├── rcutil.c
│   ├── rcx.c
│   ├── resfile.h
│   ├── scanner.c
│   ├── sources
│   ├── strings.h
│   ├── symbols.h
│   ├── tokdat.h
│   ├── tokens.c
│   └── trees.h
├── rcdump/
│   ├── makefile
│   ├── rcdump.c
│   ├── rcdump.rc
│   └── sources
├── readline/
│   ├── makefile
│   ├── readline.c
│   ├── readline.rc
│   └── sources
├── reducer/
│   ├── makefile
│   ├── reducer.c
│   ├── reducer.rc
│   └── sources
├── regdiff/
│   ├── makefile
│   ├── regdiff.c
│   ├── regdiff.rc
│   ├── regdiff.txt
│   └── sources
├── regini/
│   ├── common/
│   │   ├── makefile
│   │   └── sources
│   ├── hiveini/
│   │   ├── makefile
│   │   └── sources
│   ├── regback/
│   │   ├── makefile
│   │   └── sources
│   ├── regdir/
│   │   ├── makefile
│   │   └── sources
│   ├── regdmp/
│   │   ├── makefile
│   │   └── sources
│   ├── regfind/
│   │   ├── makefile
│   │   └── sources
│   ├── regini/
│   │   ├── makefile
│   │   └── sources
│   ├── tsext/
│   │   ├── makefile
│   │   └── sources
│   ├── dirs
│   ├── regacl.c
│   ├── regback.c
│   ├── regback.rc
│   ├── regdir.c
│   ├── regdir.rc
│   ├── regdmp.c
│   ├── regdmp.rc
│   ├── regfind.c
│   ├── regfind.rc
│   ├── regini.c
│   ├── regini.rc
│   ├── regtool.c
│   ├── regtool.h
│   ├── regutil.c
│   └── regutil.h
├── regsvr32/
│   ├── makefile
│   ├── regsvr32.cpp
│   ├── regsvr32.rc
│   ├── resource.h
│   └── sources
├── relstat/
│   ├── client/
│   │   ├── client.c
│   │   ├── client.rc
│   │   ├── makefile
│   │   └── sources
│   ├── inc/
│   │   └── server.h
│   ├── server/
│   │   ├── makefile
│   │   ├── rssvc.c
│   │   ├── rssvc.rc
│   │   ├── service.c
│   │   ├── service.h
│   │   └── sources
│   ├── dirs
│   ├── readme.txt
│   ├── relstat.acf
│   └── relstat.idl
├── remote/
│   ├── sdk/
│   │   ├── common.ver
│   │   ├── makefile
│   │   ├── remote.rc
│   │   ├── remote.rcv
│   │   ├── remoteds.rc
│   │   └── remoteds.rcv
│   ├── client.c
│   ├── makefile
│   ├── makefile.inc
│   ├── pipeex.c
│   ├── rdsrelay.c
│   ├── rdsrelay.rc
│   ├── remote.c
│   ├── remote.h
│   ├── remote.ico
│   ├── remote.rc
│   ├── remoteds.c
│   ├── remoteds.rc
│   ├── server.h
│   ├── sources
│   ├── srvad.c
│   ├── srvchild.c
│   ├── srvctos.c
│   ├── srvhshak.c
│   ├── srvlist.c
│   ├── srvlist.h
│   ├── srvmain.c
│   ├── srvquery.c
│   ├── srvstoc.c
│   └── srvutil.c
├── rescan/
│   ├── makefile
│   ├── makefile.inc
│   ├── remove.c
│   ├── remove.rc
│   ├── rescan.c
│   ├── rescan.rc
│   ├── setpriv.c
│   ├── setpriv.rc
│   └── sources
├── restools/
│   ├── inc/
│   │   ├── common.h
│   │   ├── newexe.h
│   │   ├── rc.h
│   │   └── rcunicod.h
│   ├── mui/
│   │   ├── infparser/
│   │   │   ├── bateau.txt
│   │   │   ├── component.h
│   │   │   ├── componentlist.h
│   │   │   ├── file.h
│   │   │   ├── filelayout.h
│   │   │   ├── filelayoutexceptionlist.h
│   │   │   ├── filelist.h
│   │   │   ├── infparser.cpp
│   │   │   ├── infparser.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   └── uuid.h
│   │   ├── msi/
│   │   │   ├── candle.wsf
│   │   │   ├── guidlang.txt
│   │   │   ├── light.wsf
│   │   │   ├── makefile
│   │   │   ├── mmschema.xml
│   │   │   ├── muimsi_template.wim
│   │   │   ├── placefil.txt
│   │   │   ├── ritables.inc
│   │   │   ├── sources
│   │   │   ├── val.wsf
│   │   │   ├── vbsconst.inc
│   │   │   ├── wiconst.inc
│   │   │   ├── widir.inc
│   │   │   ├── wischema.xml
│   │   │   ├── witables.inc
│   │   │   ├── wival.inc
│   │   │   ├── wixerror.inc
│   │   │   ├── wixload.inc
│   │   │   ├── xmlconst.inc
│   │   │   └── xmlvar.bat
│   │   ├── muibld/
│   │   │   ├── makefile
│   │   │   ├── muibld.c
│   │   │   ├── muibld.h
│   │   │   ├── muibld.rc
│   │   │   └── sources
│   │   ├── muisetup/
│   │   │   ├── diamond.cpp
│   │   │   ├── installer.cpp
│   │   │   ├── installer.h
│   │   │   ├── makefile
│   │   │   ├── mui.ico
│   │   │   ├── muisetup.cpp
│   │   │   ├── muisetup.h
│   │   │   ├── muisetup.rc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── welcome.cpp
│   │   ├── other/
│   │   │   ├── autorun.inf
│   │   │   ├── compexclude.txt
│   │   │   ├── copyfile.txt
│   │   │   ├── delfile.txt
│   │   │   ├── eula.txt
│   │   │   ├── extracts.txt
│   │   │   ├── genfilelayout.pl
│   │   │   ├── makefile
│   │   │   ├── mui.inf
│   │   │   ├── muisetup.hlp
│   │   │   ├── muisetup.rtf
│   │   │   ├── placefil.txt
│   │   │   ├── readme.txt
│   │   │   ├── relnotes.txt
│   │   │   ├── renfile.txt
│   │   │   └── sources
│   │   ├── tools/
│   │   │   └── muiver/
│   │   │       ├── makefile
│   │   │       ├── muiver.cpp
│   │   │       └── sources
│   │   └── dirs
│   ├── resonexe/
│   │   ├── test/
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   ├── sources
│   │   │   ├── t.bat
│   │   │   ├── test.c
│   │   │   ├── test.rc
│   │   │   ├── test000.rc
│   │   │   ├── test1009.rc
│   │   │   ├── test1409.rc
│   │   │   ├── test1c09.rc
│   │   │   ├── test409.rc
│   │   │   ├── test809.rc
│   │   │   └── testc09.rc
│   │   ├── makefile
│   │   ├── read.c
│   │   ├── resonexe.c
│   │   ├── resonexe.h
│   │   └── sources
│   ├── rlt32/
│   │   ├── bingen/
│   │   │   ├── bingen.cpp
│   │   │   ├── bingen.mak
│   │   │   ├── bingen.rc
│   │   │   ├── main.cpp
│   │   │   ├── main.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── token.cpp
│   │   │   ├── token.h
│   │   │   ├── tokgen.cpp
│   │   │   ├── vktbl.cpp
│   │   │   └── vktbl.h
│   │   ├── delcert/
│   │   │   ├── afxres.h
│   │   │   ├── delcert.cpp
│   │   │   ├── delcert.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── inc/
│   │   │   └── iodll.h
│   │   ├── io/
│   │   │   ├── iodll.cpp
│   │   │   ├── iodll.def
│   │   │   ├── iodll.mak
│   │   │   ├── iodll.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── rsrc/
│   │   │   ├── afxres.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── rsrc.cpp
│   │   │   ├── rsrc.html
│   │   │   ├── rsrc.rc
│   │   │   └── sources
│   │   ├── rw/
│   │   │   ├── common/
│   │   │   │   ├── helper.cpp
│   │   │   │   ├── helper.h
│   │   │   │   ├── m68k.cpp
│   │   │   │   ├── m68k.h
│   │   │   │   ├── makefile
│   │   │   │   ├── rcdata.def
│   │   │   │   ├── rw32hlpr.cpp
│   │   │   │   ├── rw32hlpr.h
│   │   │   │   ├── rwdll.h
│   │   │   │   └── sources
│   │   │   ├── inf/
│   │   │   │   ├── inf.cpp
│   │   │   │   ├── inf.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── rwinf.cpp
│   │   │   │   ├── rwinf.def
│   │   │   │   ├── rwinf.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── mac/
│   │   │   │   ├── mac.cpp
│   │   │   │   ├── mac.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── rwmac.def
│   │   │   │   ├── rwmac.rc
│   │   │   │   └── sources
│   │   │   ├── rcdata/
│   │   │   │   ├── kernel32/
│   │   │   │   │   ├── krnl32.cpp
│   │   │   │   │   ├── krnl32.mak
│   │   │   │   │   ├── krnl32.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rcdata1.def
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   └── dirs
│   │   │   ├── res32/
│   │   │   │   ├── makefile
│   │   │   │   ├── res32.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── rwres32.def
│   │   │   │   ├── rwres32.rc
│   │   │   │   └── sources
│   │   │   ├── win16/
│   │   │   │   ├── makefile
│   │   │   │   ├── newexe.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rwwin16.def
│   │   │   │   ├── rwwin16.rc
│   │   │   │   ├── sources
│   │   │   │   └── win16.cpp
│   │   │   ├── win32/
│   │   │   │   ├── checkfix.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── restok.hxx
│   │   │   │   ├── rwwin32.def
│   │   │   │   ├── rwwin32.mak
│   │   │   │   ├── rwwin32.rc
│   │   │   │   ├── sources
│   │   │   │   └── win32.cpp
│   │   │   └── dirs
│   │   └── dirs
│   ├── rltools/
│   │   ├── common/
│   │   │   ├── checkfix.c
│   │   │   ├── checksum.c
│   │   │   ├── checksum.h
│   │   │   ├── commbase.c
│   │   │   ├── commbase.h
│   │   │   ├── custres.c
│   │   │   ├── custres.h
│   │   │   ├── dosdefs.h
│   │   │   ├── exe2res.c
│   │   │   ├── exe2res.h
│   │   │   ├── exentres.c
│   │   │   ├── exentres.h
│   │   │   ├── langids.rc
│   │   │   ├── langlist.h
│   │   │   ├── makefile
│   │   │   ├── newexe.h
│   │   │   ├── ntmsgtbl.c
│   │   │   ├── ntmsgtbl.h
│   │   │   ├── projdata.c
│   │   │   ├── projdata.h
│   │   │   ├── resourc2.h
│   │   │   ├── resource.h
│   │   │   ├── resread.c
│   │   │   ├── resread.h
│   │   │   ├── restok.c
│   │   │   ├── restok.h
│   │   │   ├── reswin16.c
│   │   │   ├── reswin16.h
│   │   │   ├── rlmsgtbl.mc
│   │   │   ├── rlstrngs.h
│   │   │   ├── rlstrngs.rc
│   │   │   ├── showerrs.c
│   │   │   ├── showerrs.h
│   │   │   ├── sources
│   │   │   ├── tokenapi.c
│   │   │   ├── tokenapi.h
│   │   │   ├── toklist.c
│   │   │   ├── toklist.h
│   │   │   ├── toktrans.c
│   │   │   ├── update.c
│   │   │   ├── update.h
│   │   │   ├── version.h
│   │   │   ├── wincomon.c
│   │   │   ├── wincomon.h
│   │   │   └── windefs.h
│   │   ├── doc/
│   │   │   ├── devspec.doc
│   │   │   ├── piglatin.txt
│   │   │   ├── readme.txt
│   │   │   ├── rlman.doc
│   │   │   ├── rlman.hlp
│   │   │   ├── rlman.txt
│   │   │   ├── rltools.doc
│   │   │   ├── rltools.hlp
│   │   │   ├── rltools.txt
│   │   │   ├── tutor32.doc
│   │   │   └── tutorial.doc
│   │   ├── rladmin/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── rladmin.c
│   │   │   ├── rladmin.h
│   │   │   ├── rladmin.hpj
│   │   │   ├── rladmin.ico
│   │   │   ├── rladmin.rc
│   │   │   ├── rladmin.rtf
│   │   │   └── sources
│   │   ├── rledit/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── rledit.c
│   │   │   ├── rledit.h
│   │   │   ├── rledit.hpj
│   │   │   ├── rledit.ico
│   │   │   ├── rledit.rc
│   │   │   ├── rledit.rtf
│   │   │   └── sources
│   │   ├── rlman/
│   │   │   ├── help.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── rlman.c
│   │   │   ├── rlman.h
│   │   │   ├── rlman.hlp
│   │   │   ├── rlman.pif
│   │   │   ├── rlman.rc
│   │   │   └── sources
│   │   ├── rlquiked/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── rlquiked.c
│   │   │   ├── rlquiked.h
│   │   │   ├── rlquiked.hpj
│   │   │   ├── rlquiked.ico
│   │   │   ├── rlquiked.rc
│   │   │   ├── rlquiked.rtf
│   │   │   └── sources
│   │   └── dirs
│   ├── tct/
│   │   ├── display.c
│   │   ├── display.h
│   │   ├── display.rc
│   │   ├── makefile
│   │   ├── moor.cmd
│   │   ├── moor.rc
│   │   ├── one.bmp
│   │   ├── readme.txt
│   │   ├── sources
│   │   ├── test.cmd
│   │   └── two.bmp
│   ├── unicode/
│   │   ├── makefile
│   │   ├── nlsdata.c
│   │   ├── nlsxlat.c
│   │   ├── rcunicod.c
│   │   └── sources
│   └── dirs
├── rm/
│   ├── makefile
│   ├── rm.c
│   ├── rm.rc
│   └── sources
├── roshare/
│   ├── makefile
│   ├── roshare.c
│   ├── roshare.rc
│   └── sources
├── sclist/
│   ├── makefile
│   ├── sclist.c
│   ├── sclist.rc
│   └── sources
├── sdv/
│   ├── buffer.cpp
│   ├── changes.cpp
│   ├── describe.cpp
│   ├── filelog.cpp
│   ├── images.bmp
│   ├── lvframe.cpp
│   ├── makefile
│   ├── match.cpp
│   ├── opened.cpp
│   ├── parse.cpp
│   ├── pipe.cpp
│   ├── plus.bmp
│   ├── sdv.ico
│   ├── sdview.cpp
│   ├── sdview.h
│   ├── sdview.rc
│   ├── sdview.rcv
│   ├── sources
│   ├── string.cpp
│   ├── tips.htm
│   ├── tlframe.cpp
│   ├── treelist.cpp
│   └── window.cpp
├── secedit/
│   ├── app/
│   │   ├── acledit.c
│   │   ├── acledit.h
│   │   ├── dlg.dlg
│   │   ├── dlg.h
│   │   ├── dlg.res
│   │   ├── lsa.c
│   │   ├── lsa.h
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── secedit.c
│   │   ├── secedit.def
│   │   ├── secedit.h
│   │   ├── secedit.ico
│   │   ├── secedit.rc
│   │   ├── sources
│   │   ├── token.c
│   │   ├── token.h
│   │   ├── util.c
│   │   └── util.h
│   ├── dll/
│   │   ├── hookdll.c
│   │   ├── hookdll.h
│   │   ├── makefile
│   │   ├── secedit.def
│   │   ├── secedit.rc
│   │   └── sources
│   ├── dirs
│   └── global.h
├── setedit/
│   ├── addline.c
│   ├── addline.dlg
│   ├── addline.h
│   ├── command.c
│   ├── command.h
│   ├── counters.c
│   ├── counters.h
│   ├── dialogs.c
│   ├── dialogs.h
│   ├── dlgids.h
│   ├── fileopen.c
│   ├── fileopen.h
│   ├── fileutil.c
│   ├── fileutil.h
│   ├── globals.h
│   ├── grafdata.c
│   ├── grafdata.h
│   ├── graph.c
│   ├── graph.h
│   ├── helpline.rc
│   ├── init.c
│   ├── init.h
│   ├── legend.c
│   ├── legend.h
│   ├── line.c
│   ├── line.h
│   ├── makefile
│   ├── memory.c
│   ├── menuids.h
│   ├── menus.rc
│   ├── options.h
│   ├── owndraw.h
│   ├── perfdata.c
│   ├── perfdata.h
│   ├── perfmops.c
│   ├── perfmops.h
│   ├── perfmrc.h
│   ├── pmemory.h
│   ├── pmhelpid.h
│   ├── pmrc.dlg
│   ├── readme.txt
│   ├── registry.c
│   ├── registry.h
│   ├── setedit.bmp
│   ├── setedit.c
│   ├── setedit.h
│   ├── setedit.ico
│   ├── setedit.rc
│   ├── sizes.h
│   ├── sources
│   ├── status.c
│   ├── status.h
│   ├── strids.h
│   ├── strings.rc
│   ├── system.c
│   ├── system.h
│   ├── toolbar.c
│   ├── toolbar.h
│   ├── typedefs.h
│   ├── utils.c
│   ├── utils.h
│   └── winhelpr.h
├── seterror/
│   ├── makefile
│   ├── seterror.c
│   ├── seterror.rc
│   └── sources
├── setlink/
│   ├── makefile
│   ├── setlink.c
│   ├── setlink.rc
│   └── sources
├── setuplog/
│   ├── dll/
│   │   ├── main.c
│   │   ├── makefile
│   │   ├── setuplog.def
│   │   ├── sources
│   │   └── ver.rc
│   ├── exe/
│   │   ├── makefile
│   │   ├── servers.c
│   │   ├── setuplog.c
│   │   ├── setuplogexe.h
│   │   ├── sources
│   │   └── ver.rc
│   ├── inc/
│   │   ├── setuplib.h
│   │   └── setuplog.h
│   ├── lib/
│   │   ├── makefile
│   │   ├── netinfo.c
│   │   ├── pnpstuff.h
│   │   ├── setuplib.c
│   │   └── sources
│   └── noblddirs
├── sfp/
│   ├── makefile
│   ├── sfp.c
│   ├── sfp.rc
│   └── sources
├── sleep/
│   ├── beep.c
│   ├── makefile
│   ├── sleep.c
│   ├── sleep.rc
│   └── sources
├── spt/
│   ├── cdburn/
│   │   ├── burn.c
│   │   ├── burn.h
│   │   ├── burn.rc
│   │   ├── makefile
│   │   └── sources
│   ├── cdp/
│   │   ├── cdp.c
│   │   ├── cdp.rc
│   │   ├── makefile
│   │   └── sources
│   ├── cmdhelp/
│   │   ├── cmdhelp.c
│   │   ├── cmdhelp.def
│   │   ├── cmdhelp.rc
│   │   ├── cmdhelp.w
│   │   ├── cmdhelpp.h
│   │   ├── makefile
│   │   └── sources
│   ├── dvdburn/
│   │   ├── burn.c
│   │   ├── burn.h
│   │   ├── burn.rc
│   │   ├── makefile
│   │   └── sources
│   ├── lib/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── sptlib.c
│   │   ├── sptlib.def
│   │   ├── sptlib.rc
│   │   ├── sptlib.w
│   │   └── sptlibp.h
│   ├── dirs
│   └── readme.txt
├── srvname/
│   ├── makefile
│   ├── sources
│   ├── srvname.cxx
│   └── srvname.rc
├── startpgm/
│   ├── makefile
│   ├── sources
│   ├── startpgm.c
│   └── startpgm.rc
├── strings/
│   ├── makefile
│   ├── sources
│   ├── strings.c
│   └── strings.rc
├── structo/
│   ├── makefile
│   ├── socode.c
│   ├── sofile.c
│   ├── soglobal.c
│   ├── soparse.c
│   ├── sources
│   ├── soutil.c
│   ├── structo.c
│   ├── structo.h
│   └── structo.rc
├── suck/
│   ├── makefile
│   ├── sources
│   ├── suck.c
│   └── suck.rc
├── supporttools/
│   ├── 32bit/
│   │   ├── bin/
│   │   │   ├── activate.exe
│   │   │   ├── bindiff.exe
│   │   │   ├── comctl32.ocx
│   │   │   ├── comdlg32.ocx
│   │   │   ├── dllfind.exe
│   │   │   ├── iadstools.dll
│   │   │   ├── makefile
│   │   │   ├── ntdetect.chk
│   │   │   ├── placesup.txt
│   │   │   ├── replmon.exe
│   │   │   ├── sources
│   │   │   └── spcheck.exe
│   │   ├── cab/
│   │   │   ├── makefile
│   │   │   ├── makefile.support
│   │   │   ├── placesup.txt
│   │   │   ├── readme.txt
│   │   │   └── sources
│   │   ├── docs/
│   │   │   ├── activate.doc
│   │   │   ├── clonepr.doc
│   │   │   ├── eula.txt
│   │   │   ├── iadstools.doc
│   │   │   ├── ldp.doc
│   │   │   ├── makefile
│   │   │   ├── placesup.txt
│   │   │   ├── sources
│   │   │   ├── st.xml
│   │   │   └── suptools.chm
│   │   ├── msi/
│   │   │   ├── header.bmp
│   │   │   ├── installcab.vbs
│   │   │   ├── installsuptoolschm.vbs
│   │   │   ├── maingraphic.bmp
│   │   │   ├── makefile
│   │   │   ├── placesup.txt
│   │   │   ├── readme.htm
│   │   │   ├── sources
│   │   │   ├── steula.rtf
│   │   │   ├── sup_pro.cab
│   │   │   ├── sup_srv.cab
│   │   │   ├── suptools.msi
│   │   │   ├── uninstallcab.vbs
│   │   │   └── uninstallsuptoolschm.vbs
│   │   └── dirs
│   ├── 64bit/
│   │   ├── bin/
│   │   │   ├── activate.exe
│   │   │   ├── dllfind.exe
│   │   │   ├── makefile
│   │   │   ├── placesup.txt
│   │   │   └── sources
│   │   ├── cab/
│   │   │   ├── makefile
│   │   │   ├── makefile.support
│   │   │   ├── placesup.txt
│   │   │   ├── readme.txt
│   │   │   └── sources
│   │   ├── docs/
│   │   │   ├── activate.doc
│   │   │   ├── clonepr.doc
│   │   │   ├── eula.txt
│   │   │   ├── iadstools.doc
│   │   │   ├── ldp.doc
│   │   │   ├── makefile
│   │   │   ├── placesup.txt
│   │   │   ├── sources
│   │   │   ├── st.xml
│   │   │   └── suptools.chm
│   │   ├── msi/
│   │   │   ├── header.bmp
│   │   │   ├── installcab.vbs
│   │   │   ├── installsuptoolschm.vbs
│   │   │   ├── maingraphic.bmp
│   │   │   ├── makefile
│   │   │   ├── placesup.txt
│   │   │   ├── readme.htm
│   │   │   ├── sources
│   │   │   ├── steula.rtf
│   │   │   ├── sup_pro.cab
│   │   │   ├── sup_srv.cab
│   │   │   ├── suptools.msi
│   │   │   ├── uninstallcab.vbs
│   │   │   └── uninstallsuptoolschm.vbs
│   │   └── dirs
│   ├── setup/
│   │   ├── makefile
│   │   ├── placesup.txt
│   │   ├── setup.cpp
│   │   └── sources
│   ├── source/
│   │   ├── devcfg/
│   │   │   ├── devcfg.c
│   │   │   ├── devcfg.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   └── dirs
├── symlink/
│   ├── common.c
│   ├── common.h
│   ├── makefile
│   ├── makefile.inc
│   ├── sources
│   ├── symlink.c
│   └── symlink.rc
├── sync/
│   ├── makefile
│   ├── sources
│   ├── sync.c
│   ├── sync.h
│   └── sync.rc
├── sysparse/
│   ├── cmdline.cpp
│   ├── cmdline.h
│   ├── cmdlines.txt
│   ├── devdump.exe
│   ├── devwalk.cpp
│   ├── genapwlk.cpp
│   ├── geninfo.cpp
│   ├── globals.h
│   ├── logger.cpp
│   ├── makefile
│   ├── nt4dev.cpp
│   ├── nt5net.cpp
│   ├── resource.h
│   ├── sources
│   ├── syspar16.exe
│   ├── syspar32.exe
│   ├── sysparse.cpp
│   └── sysparse.rc
├── systrack/
│   ├── _coding
│   ├── assert.hxx
│   ├── debug.hxx
│   ├── history.hxx
│   ├── makefile
│   ├── makefile.inc
│   ├── memory.cxx
│   ├── memory.hxx
│   ├── pooltag.cxx
│   ├── pooltag.hxx
│   ├── process.cxx
│   ├── process.hxx
│   ├── sources
│   ├── systrack.cxx
│   ├── systrack.doc
│   ├── systrack.hxx
│   ├── table.hxx
│   ├── version.hxx
│   └── version.rc
├── tags/
│   ├── ct/
│   │   ├── ct.c
│   │   ├── ct.def
│   │   ├── ct.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ctui/
│   │   ├── ctui.c
│   │   ├── ctui.rc
│   │   ├── icon.ico
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sources
│   │   └── tvutil.c
│   ├── ct.h
│   ├── ctfile.c
│   ├── ctutil.c
│   ├── dirs
│   └── parser.c
├── tail/
│   ├── makefile
│   ├── sources
│   ├── tail.c
│   └── tail.rc
├── takeown/
│   ├── makefile
│   ├── sources
│   ├── takeown.c
│   └── takeown.rc
├── tc/
│   ├── makefile
│   ├── sources
│   ├── tc.c
│   └── tc.rc
├── tee/
│   ├── makefile
│   ├── sources
│   ├── tee.c
│   └── tee.rc
├── thunk32/
│   ├── makefile
│   ├── sources
│   ├── thunk32.c
│   ├── thunk32.def
│   └── thunk32.rc
├── timer/
│   ├── makefile
│   ├── sources
│   ├── timer.c
│   └── timer.rc
├── tlist/
│   ├── common.c
│   ├── common.h
│   ├── empty.c
│   ├── empty.rc
│   ├── emptyq.c
│   ├── emptyq.rc
│   ├── kill.c
│   ├── kill.rc
│   ├── makefile
│   ├── makefile.inc
│   ├── pch.h
│   ├── sources
│   ├── tlist.c
│   └── tlist.rc
├── tolower/
│   ├── makefile
│   ├── sources
│   ├── tolower.c
│   └── tolower.rc
├── touch/
│   ├── makefile
│   ├── sources
│   ├── touch.c
│   └── touch.rc
├── trace/
│   ├── evntrprv/
│   │   ├── evntrprv.cpp
│   │   ├── evntrprv.def
│   │   ├── evntrprv.dsp
│   │   ├── evntrprv.h
│   │   ├── evntrprv.mof
│   │   ├── evntrprv.rc
│   │   ├── glogger.cpp
│   │   ├── maindll.cpp
│   │   ├── makefile
│   │   ├── perf_evntrprv.sld
│   │   ├── smlogprv.cpp
│   │   ├── smlogprv.h
│   │   └── sources
│   ├── inc/
│   │   ├── varg.c
│   │   ├── varg.h
│   │   └── varg.rc
│   ├── logman/
│   │   ├── win2000/
│   │   │   ├── common.h
│   │   │   ├── logman.cpp
│   │   │   ├── logman.dsp
│   │   │   ├── logman.h
│   │   │   ├── logman.rc
│   │   │   ├── logmmsg.h
│   │   │   ├── logmmsg.mc
│   │   │   ├── logmmsg.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── propbag.cpp
│   │   │   ├── propbag.h
│   │   │   ├── proputil.cpp
│   │   │   ├── proputil.h
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.h
│   │   │   ├── strids.h
│   │   │   ├── strings.cpp
│   │   │   ├── strings.h
│   │   │   ├── unihelpr.h
│   │   │   ├── utils.cpp
│   │   │   └── utils.h
│   │   ├── logman.cpp
│   │   ├── logman.dsp
│   │   ├── logman.rc
│   │   ├── logmmsg.mc
│   │   ├── makefile
│   │   ├── perf_cmd.sld
│   │   ├── resource.h
│   │   └── sources
│   ├── relog/
│   │   ├── win2000/
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   ├── relog.c
│   │   │   ├── relog.dsp
│   │   │   ├── relog.h
│   │   │   ├── relog.rc
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── makefile
│   │   ├── relog.rc
│   │   ├── relogger.cpp
│   │   ├── relogger.dsp
│   │   ├── resource.h
│   │   └── sources
│   ├── samples/
│   │   ├── hello/
│   │   │   ├── hello.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── tracewpp.ini
│   │   ├── tracedmp/
│   │   │   └── tracedmp.mak
│   │   ├── tracedp/
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   ├── sources
│   │   │   ├── tracedp.c
│   │   │   ├── tracedp.mak
│   │   │   ├── tracedp.mof
│   │   │   └── tracedp.rc
│   │   ├── tracekmp/
│   │   │   ├── umioctl/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── umioctl.c
│   │   │   ├── kmpioctl.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── tracekmp.c
│   │   │   ├── tracekmp.mof
│   │   │   └── tracekmp.rc
│   │   ├── tracelog/
│   │   │   └── tracelog.mak
│   │   └── wml/
│   │       ├── inc/
│   │       │   ├── wmlkm.h
│   │       │   └── wmlum.h
│   │       ├── km/
│   │       │   ├── makefile
│   │       │   ├── sources
│   │       │   └── wmlkm.c
│   │       ├── um/
│   │       │   ├── test/
│   │       │   │   ├── makefile
│   │       │   │   ├── sources
│   │       │   │   └── wmltest.cpp
│   │       │   ├── makefile
│   │       │   ├── sources
│   │       │   ├── wmlum.cpp
│   │       │   ├── wmlum.def
│   │       │   └── wmlum.rc
│   │       └── dirs
│   ├── sdksamples/
│   │   ├── tracedmp/
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   └── tracedmp.cpp
│   │   ├── tracedp/
│   │   │   ├── control.guid
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   ├── tracedp.c
│   │   │   ├── tracedp.mof
│   │   │   └── tracedp.rc
│   │   └── tracelog/
│   │       ├── makefile
│   │       ├── readme.txt
│   │       ├── tracelog.c
│   │       └── tracelog.rc
│   ├── tracectr/
│   │   ├── api.c
│   │   ├── callbacks.cpp
│   │   ├── cpdata.h
│   │   ├── guids.h
│   │   ├── item.h
│   │   ├── list.h
│   │   ├── main.c
│   │   ├── makefile
│   │   ├── mergetl.c
│   │   ├── process.c
│   │   ├── report.c
│   │   ├── sources
│   │   ├── tracectr.dsp
│   │   ├── tracectr.h
│   │   └── workload.h
│   ├── tracedmp/
│   │   ├── cpguids.txt
│   │   ├── makefile
│   │   ├── readme.txt
│   │   ├── sources
│   │   ├── tracedmp.cpp
│   │   └── tracedmp.rc
│   ├── tracefmt/
│   │   ├── default.tmf
│   │   ├── eye.ico
│   │   ├── fmtdata.guid
│   │   ├── lighton.ico
│   │   ├── makefile
│   │   ├── sources
│   │   ├── system.tmf
│   │   ├── tracefmt.c
│   │   └── tracefmt.rc
│   ├── tracelog/
│   │   ├── control.guid
│   │   ├── makefile
│   │   ├── readme.txt
│   │   ├── sources
│   │   ├── tracelog.c
│   │   └── tracelog.rc
│   ├── tracepdb/
│   │   └── lookat.me
│   ├── traceprt/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── traceint.h
│   │   ├── traceprt.c
│   │   ├── traceprt.def
│   │   ├── traceprt.h
│   │   ├── traceprt.rc
│   │   └── trfmtmsg.c
│   ├── tracerpt/
│   │   ├── makefile
│   │   ├── mofdata.guid
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── tracerpt.c
│   │   ├── tracerpt.dsp
│   │   └── tracerpt.rc
│   ├── tracewpp/
│   │   ├── crc32.c
│   │   ├── crc32.h
│   │   ├── ezparse.cpp
│   │   ├── ezparse.h
│   │   ├── fieldtable.h
│   │   ├── makefile
│   │   ├── md5.h
│   │   ├── md5c.c
│   │   ├── parsed-string.hxx
│   │   ├── sources
│   │   ├── tpl.cpp
│   │   ├── tpl.h
│   │   ├── tracewpp.cpp
│   │   └── tracewpp.rc
│   ├── typeperf/
│   │   ├── counters.txt
│   │   ├── makefile
│   │   ├── pdqpdh.cpp
│   │   ├── pdqpdh.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── typeperf.cpp
│   │   ├── typeperf.dsp
│   │   └── typeperf.rc
│   ├── ddk_read.me
│   ├── dirs
│   └── makefil0
├── trans/
│   ├── makefile
│   ├── sources
│   ├── trans.c
│   └── trans.rc
├── tweakui/
│   ├── addrm.cpp
│   ├── altlink.ico
│   ├── assoc.ico
│   ├── blank.ico
│   ├── boot.cpp
│   ├── chk.bmp
│   ├── cmd.cpp
│   ├── comdlg32.cpp
│   ├── common.cpp
│   ├── control.cpp
│   ├── desktop.cpp
│   ├── expire.cpp
│   ├── explorer.cpp
│   ├── fntflder.ico
│   ├── fontfldr.ini
│   ├── general.cpp
│   ├── genthunk.cpp
│   ├── history.ini
│   ├── icons.ico
│   ├── ie4.cpp
│   ├── link.cpp
│   ├── lv.cpp
│   ├── lvchk.cpp
│   ├── makefile
│   ├── misc.cpp
│   ├── mkstr.pl
│   ├── mouse.cpp
│   ├── mycomp.cpp
│   ├── network.cpp
│   ├── ole.cpp
│   ├── paranoia.cpp
│   ├── pickicon.cpp
│   ├── pidl.cpp
│   ├── prsht.cpp
│   ├── reg.cpp
│   ├── regedit.ico
│   ├── repair.cpp
│   ├── secret.cpp
│   ├── setup.exe
│   ├── sources
│   ├── strings.cpp
│   ├── strings.h
│   ├── sysfiles.ico
│   ├── tempinet.ini
│   ├── tools.cpp
│   ├── tweak01.ico
│   ├── tweak02.ico
│   ├── tweakhlp.h
│   ├── tweakui.cnt
│   ├── tweakui.cpp
│   ├── tweakui.def
│   ├── tweakui.h
│   ├── tweakui.hlp
│   ├── tweakui.hpj
│   ├── tweakui.ico
│   ├── tweakui.inf
│   ├── tweakui.mk
│   ├── tweakui.rc
│   ├── tweakui.rcv
│   ├── tweakui.rtf
│   ├── tweakui.txt
│   └── with.cpp
├── tz/
│   ├── makefile
│   ├── sources
│   ├── tz.c
│   ├── tz.h
│   └── tz.rc
├── tztool/
│   ├── afxres.h
│   ├── makefile
│   ├── resource.h
│   ├── sources
│   ├── tztool.aps
│   ├── tztool.c
│   └── tztool.rc
├── uixport/
│   ├── makefile
│   ├── sources
│   ├── uixport.c
│   └── uixport.rc
├── undel/
│   ├── makefile
│   ├── sources
│   ├── undel.c
│   └── undel.rc
├── unicows/
│   ├── delay/
│   │   ├── apithnk.lst
│   │   ├── genstubs.cmd
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── resolve.c
│   │   ├── sources
│   │   └── thunk_stub.c
│   ├── godot/
│   │   ├── api.lst
│   │   ├── bldfiles.pl
│   │   ├── callback.c
│   │   ├── callback.h
│   │   ├── convert.c
│   │   ├── convert.h
│   │   ├── crtwrap.c
│   │   ├── crtwrap.h
│   │   ├── failure.tpl
│   │   ├── globals.h
│   │   ├── headers.h
│   │   ├── helpapis.c
│   │   ├── helpapis.h
│   │   ├── hook.c
│   │   ├── hook.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── subclass.c
│   │   ├── subclass.h
│   │   ├── threads.c
│   │   ├── threads.h
│   │   ├── unicows.rc
│   │   ├── unicows.tpl
│   │   ├── updres.c
│   │   ├── updres.h
│   │   ├── usermsgs.c
│   │   ├── usermsgs.h
│   │   ├── utf.c
│   │   ├── utf.h
│   │   ├── util.c
│   │   ├── util.h
│   │   └── winincs.cpp
│   ├── samples/
│   │   ├── ctrltest/
│   │   │   ├── godot/
│   │   │   │   ├── l.jpn/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── ctrltest.rc2
│   │   │   │   │   │   └── ctrltest.rc3
│   │   │   │   │   └── ctrltest.rc
│   │   │   │   ├── res/
│   │   │   │   │   ├── canceld.bmp
│   │   │   │   │   ├── cancelf.bmp
│   │   │   │   │   ├── cancelu.bmp
│   │   │   │   │   ├── ctrltest.ico
│   │   │   │   │   ├── ctrltest.rc2
│   │   │   │   │   ├── ctrltest.rc3
│   │   │   │   │   ├── image1d.bmp
│   │   │   │   │   ├── image1f.bmp
│   │   │   │   │   ├── image1u.bmp
│   │   │   │   │   ├── image2d.bmp
│   │   │   │   │   ├── image2f.bmp
│   │   │   │   │   ├── image2u.bmp
│   │   │   │   │   ├── nextd.bmp
│   │   │   │   │   ├── nextf.bmp
│   │   │   │   │   ├── nextu.bmp
│   │   │   │   │   ├── nextx.bmp
│   │   │   │   │   ├── okd.bmp
│   │   │   │   │   ├── okf.bmp
│   │   │   │   │   ├── oku.bmp
│   │   │   │   │   ├── otherids.h
│   │   │   │   │   ├── prevd.bmp
│   │   │   │   │   ├── prevf.bmp
│   │   │   │   │   ├── prevu.bmp
│   │   │   │   │   └── prevx.bmp
│   │   │   │   ├── bbutton.cpp
│   │   │   │   ├── ctrltest.clw
│   │   │   │   ├── ctrltest.cpp
│   │   │   │   ├── ctrltest.dsp
│   │   │   │   ├── ctrltest.dsw
│   │   │   │   ├── ctrltest.h
│   │   │   │   ├── ctrltest.mak
│   │   │   │   ├── ctrltest.rc
│   │   │   │   ├── custlist.cpp
│   │   │   │   ├── custmenu.cpp
│   │   │   │   ├── dertest.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── paredit.cpp
│   │   │   │   ├── paredit.h
│   │   │   │   ├── paredit2.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── spintest.cpp
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── subtest.cpp
│   │   │   │   └── wclstest.cpp
│   │   │   └── old/
│   │   │       ├── l.jpn/
│   │   │       │   ├── res/
│   │   │       │   │   ├── ctrltest.rc2
│   │   │       │   │   └── ctrltest.rc3
│   │   │       │   └── ctrltest.rc
│   │   │       ├── res/
│   │   │       │   ├── canceld.bmp
│   │   │       │   ├── cancelf.bmp
│   │   │       │   ├── cancelu.bmp
│   │   │       │   ├── ctrltest.ico
│   │   │       │   ├── ctrltest.rc2
│   │   │       │   ├── ctrltest.rc3
│   │   │       │   ├── image1d.bmp
│   │   │       │   ├── image1f.bmp
│   │   │       │   ├── image1u.bmp
│   │   │       │   ├── image2d.bmp
│   │   │       │   ├── image2f.bmp
│   │   │       │   ├── image2u.bmp
│   │   │       │   ├── nextd.bmp
│   │   │       │   ├── nextf.bmp
│   │   │       │   ├── nextu.bmp
│   │   │       │   ├── nextx.bmp
│   │   │       │   ├── okd.bmp
│   │   │       │   ├── okf.bmp
│   │   │       │   ├── oku.bmp
│   │   │       │   ├── otherids.h
│   │   │       │   ├── prevd.bmp
│   │   │       │   ├── prevf.bmp
│   │   │       │   ├── prevu.bmp
│   │   │       │   └── prevx.bmp
│   │   │       ├── bbutton.cpp
│   │   │       ├── ctrltest.clw
│   │   │       ├── ctrltest.cpp
│   │   │       ├── ctrltest.dsp
│   │   │       ├── ctrltest.dsw
│   │   │       ├── ctrltest.h
│   │   │       ├── ctrltest.mak
│   │   │       ├── ctrltest.rc
│   │   │       ├── custlist.cpp
│   │   │       ├── custmenu.cpp
│   │   │       ├── dertest.cpp
│   │   │       ├── makefile
│   │   │       ├── paredit.cpp
│   │   │       ├── paredit.h
│   │   │       ├── paredit2.cpp
│   │   │       ├── resource.h
│   │   │       ├── spintest.cpp
│   │   │       ├── stdafx.cpp
│   │   │       ├── stdafx.h
│   │   │       ├── subtest.cpp
│   │   │       └── wclstest.cpp
│   │   ├── hello/
│   │   │   ├── godot/
│   │   │   │   ├── l.jpn/
│   │   │   │   │   └── hello.rc
│   │   │   │   ├── hello.clw
│   │   │   │   ├── hello.cpp
│   │   │   │   ├── hello.dsp
│   │   │   │   ├── hello.dsw
│   │   │   │   ├── hello.h
│   │   │   │   ├── hello.ico
│   │   │   │   ├── hello.mak
│   │   │   │   ├── hello.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   └── old/
│   │   │       ├── l.jpn/
│   │   │       │   └── hello.rc
│   │   │       ├── hello.clw
│   │   │       ├── hello.cpp
│   │   │       ├── hello.dsp
│   │   │       ├── hello.dsw
│   │   │       ├── hello.h
│   │   │       ├── hello.ico
│   │   │       ├── hello.mak
│   │   │       ├── hello.rc
│   │   │       ├── makefile
│   │   │       ├── resource.h
│   │   │       ├── stdafx.cpp
│   │   │       └── stdafx.h
│   │   ├── helloapp/
│   │   │   ├── godot/
│   │   │   │   ├── helloapp.cpp
│   │   │   │   ├── helloapp.dsp
│   │   │   │   ├── helloapp.dsw
│   │   │   │   ├── helloapp.mak
│   │   │   │   └── makefile
│   │   │   └── old/
│   │   │       ├── helloapp.cpp
│   │   │       ├── helloapp.dsp
│   │   │       ├── helloapp.dsw
│   │   │       ├── helloapp.mak
│   │   │       └── makefile
│   │   ├── mdidocvw/
│   │   │   ├── godot/
│   │   │   │   ├── res/
│   │   │   │   │   ├── hellodoc.ico
│   │   │   │   │   ├── idr_boun.ico
│   │   │   │   │   ├── mdi.ico
│   │   │   │   │   ├── mdi.rc2
│   │   │   │   │   └── toolbar.bmp
│   │   │   │   ├── bncdoc.cpp
│   │   │   │   ├── bncdoc.h
│   │   │   │   ├── bncfrm.cpp
│   │   │   │   ├── bncfrm.h
│   │   │   │   ├── bncvw.cpp
│   │   │   │   ├── bncvw.h
│   │   │   │   ├── hellodoc.cpp
│   │   │   │   ├── hellodoc.h
│   │   │   │   ├── hellofrm.cpp
│   │   │   │   ├── hellofrm.h
│   │   │   │   ├── hellovw.cpp
│   │   │   │   ├── hellovw.h
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mdi.aps
│   │   │   │   ├── mdi.clw
│   │   │   │   ├── mdi.cpp
│   │   │   │   ├── mdi.dsp
│   │   │   │   ├── mdi.dsw
│   │   │   │   ├── mdi.h
│   │   │   │   ├── mdi.ico
│   │   │   │   ├── mdi.mak
│   │   │   │   ├── mdi.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   └── old/
│   │   │       ├── res/
│   │   │       │   ├── hellodoc.ico
│   │   │       │   ├── idr_boun.ico
│   │   │       │   ├── mdi.ico
│   │   │       │   ├── mdi.rc2
│   │   │       │   └── toolbar.bmp
│   │   │       ├── bncdoc.cpp
│   │   │       ├── bncdoc.h
│   │   │       ├── bncfrm.cpp
│   │   │       ├── bncfrm.h
│   │   │       ├── bncvw.cpp
│   │   │       ├── bncvw.h
│   │   │       ├── hellodoc.cpp
│   │   │       ├── hellodoc.h
│   │   │       ├── hellofrm.cpp
│   │   │       ├── hellofrm.h
│   │   │       ├── hellovw.cpp
│   │   │       ├── hellovw.h
│   │   │       ├── mainfrm.cpp
│   │   │       ├── mainfrm.h
│   │   │       ├── makefile
│   │   │       ├── mdi.clw
│   │   │       ├── mdi.cpp
│   │   │       ├── mdi.dsp
│   │   │       ├── mdi.dsw
│   │   │       ├── mdi.h
│   │   │       ├── mdi.ico
│   │   │       ├── mdi.mak
│   │   │       ├── mdi.rc
│   │   │       ├── resource.h
│   │   │       ├── stdafx.cpp
│   │   │       └── stdafx.h
│   │   ├── oclient/
│   │   │   ├── godot/
│   │   │   │   ├── hlp/
│   │   │   │   │   ├── afxcore.rtf
│   │   │   │   │   ├── afxcrmac.rtf
│   │   │   │   │   ├── afxprint.rtf
│   │   │   │   │   ├── afxptmac.rtf
│   │   │   │   │   ├── appexit.bmp
│   │   │   │   │   ├── bullet.bmp
│   │   │   │   │   ├── curarw2.bmp
│   │   │   │   │   ├── curarw4.bmp
│   │   │   │   │   ├── curhelp.bmp
│   │   │   │   │   ├── editcopy.bmp
│   │   │   │   │   ├── editcut.bmp
│   │   │   │   │   ├── editpast.bmp
│   │   │   │   │   ├── editundo.bmp
│   │   │   │   │   ├── filenew.bmp
│   │   │   │   │   ├── fileopen.bmp
│   │   │   │   │   ├── fileprnt.bmp
│   │   │   │   │   ├── filesave.bmp
│   │   │   │   │   ├── hlpsbar.bmp
│   │   │   │   │   ├── hlptbar.bmp
│   │   │   │   │   ├── maccmd.bmp
│   │   │   │   │   ├── oclient.hpj
│   │   │   │   │   ├── oclimac.hpj
│   │   │   │   │   ├── scmax.bmp
│   │   │   │   │   ├── scmenu.bmp
│   │   │   │   │   └── scmin.bmp
│   │   │   │   ├── l.jpn/
│   │   │   │   │   ├── hlp/
│   │   │   │   │   │   ├── afxcore.rtf
│   │   │   │   │   │   └── afxprint.rtf
│   │   │   │   │   └── oclient.rc
│   │   │   │   ├── res/
│   │   │   │   │   ├── oclient.ico
│   │   │   │   │   └── toolbar.bmp
│   │   │   │   ├── frame.cpp
│   │   │   │   ├── frame.h
│   │   │   │   ├── maindoc.cpp
│   │   │   │   ├── maindoc.h
│   │   │   │   ├── mainview.cpp
│   │   │   │   ├── mainview.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makehelp.bat
│   │   │   │   ├── oclient.clw
│   │   │   │   ├── oclient.cpp
│   │   │   │   ├── oclient.dsp
│   │   │   │   ├── oclient.dsw
│   │   │   │   ├── oclient.h
│   │   │   │   ├── oclient.mak
│   │   │   │   ├── oclient.rc
│   │   │   │   ├── oclient.reg
│   │   │   │   ├── rectitem.cpp
│   │   │   │   ├── rectitem.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── splitfra.cpp
│   │   │   │   ├── splitfra.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── uss.cpp
│   │   │   └── old/
│   │   │       ├── hlp/
│   │   │       │   ├── afxcore.rtf
│   │   │       │   ├── afxcrmac.rtf
│   │   │       │   ├── afxprint.rtf
│   │   │       │   ├── afxptmac.rtf
│   │   │       │   ├── appexit.bmp
│   │   │       │   ├── bullet.bmp
│   │   │       │   ├── curarw2.bmp
│   │   │       │   ├── curarw4.bmp
│   │   │       │   ├── curhelp.bmp
│   │   │       │   ├── editcopy.bmp
│   │   │       │   ├── editcut.bmp
│   │   │       │   ├── editpast.bmp
│   │   │       │   ├── editundo.bmp
│   │   │       │   ├── filenew.bmp
│   │   │       │   ├── fileopen.bmp
│   │   │       │   ├── fileprnt.bmp
│   │   │       │   ├── filesave.bmp
│   │   │       │   ├── hlpsbar.bmp
│   │   │       │   ├── hlptbar.bmp
│   │   │       │   ├── maccmd.bmp
│   │   │       │   ├── oclient.hpj
│   │   │       │   ├── oclimac.hpj
│   │   │       │   ├── scmax.bmp
│   │   │       │   ├── scmenu.bmp
│   │   │       │   └── scmin.bmp
│   │   │       ├── l.jpn/
│   │   │       │   ├── hlp/
│   │   │       │   │   ├── afxcore.rtf
│   │   │       │   │   └── afxprint.rtf
│   │   │       │   └── oclient.rc
│   │   │       ├── res/
│   │   │       │   ├── oclient.ico
│   │   │       │   └── toolbar.bmp
│   │   │       ├── frame.cpp
│   │   │       ├── frame.h
│   │   │       ├── maindoc.cpp
│   │   │       ├── maindoc.h
│   │   │       ├── mainview.cpp
│   │   │       ├── mainview.h
│   │   │       ├── makefile
│   │   │       ├── makehelp.bat
│   │   │       ├── oclient.clw
│   │   │       ├── oclient.cpp
│   │   │       ├── oclient.dsp
│   │   │       ├── oclient.dsw
│   │   │       ├── oclient.h
│   │   │       ├── oclient.mak
│   │   │       ├── oclient.rc
│   │   │       ├── oclient.reg
│   │   │       ├── rectitem.cpp
│   │   │       ├── rectitem.h
│   │   │       ├── resource.h
│   │   │       ├── splitfra.cpp
│   │   │       ├── splitfra.h
│   │   │       ├── stdafx.cpp
│   │   │       └── stdafx.h
│   │   └── readme.txt
│   ├── dirs
│   ├── msg_overlap.xls
│   ├── readme.txt
│   └── win9x_dllbase.txt
├── units/
│   ├── makefile
│   ├── sources
│   ├── units.c
│   ├── units.rc
│   └── unittab.c
├── upd/
│   ├── makefile
│   ├── sources
│   ├── upd.c
│   └── upd.rc
├── updrn/
│   ├── makefile
│   ├── sources
│   ├── updrn.c
│   └── updrn.rc
├── uwdump/
│   ├── makefile
│   ├── sources
│   └── uwdump.c
├── vdmperf/
│   ├── calcperf.c
│   ├── calcperf.h
│   ├── draw.c
│   ├── makefile
│   ├── sources
│   ├── vdmperf.c
│   ├── vdmperf.h
│   ├── vdmperf.ico
│   └── vdmperf.rc
├── verifier/
│   ├── res/
│   │   ├── verifier.ico
│   │   └── verifier.rc2
│   ├── win2k/
│   │   ├── res/
│   │   │   ├── drvvctrl.ico
│   │   │   └── drvvctrl.rc2
│   │   ├── cntpage.cxx
│   │   ├── cntpage.hxx
│   │   ├── crtspage.cxx
│   │   ├── crtspage.hxx
│   │   ├── drvcsht.cxx
│   │   ├── drvcsht.hxx
│   │   ├── drvvctrl.cxx
│   │   ├── drvvctrl.hxx
│   │   ├── drvvctrl.rc
│   │   ├── helpids.hxx
│   │   ├── image.cxx
│   │   ├── image.hxx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── modspage.cxx
│   │   ├── modspage.hxx
│   │   ├── pcntpage.cxx
│   │   ├── pcntpage.hxx
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stdafx.cxx
│   │   ├── stdafx.h
│   │   ├── verify.cxx
│   │   ├── verify.hxx
│   │   ├── vsetpage.cxx
│   │   └── vsetpage.hxx
│   ├── cdlpage.cpp
│   ├── cdlpage.h
│   ├── cmdline.cpp
│   ├── cmdline.h
│   ├── csetpage.cpp
│   ├── csetpage.h
│   ├── dcntpage.cpp
│   ├── dcntpage.h
│   ├── dsetpage.cpp
│   ├── dsetpage.h
│   ├── dstspage.cpp
│   ├── dstspage.h
│   ├── flpage.cpp
│   ├── flpage.h
│   ├── gcntpage.cpp
│   ├── gcntpage.h
│   ├── helpids.h
│   ├── makefile
│   ├── progctrl.cpp
│   ├── progctrl.h
│   ├── regpage.cpp
│   ├── regpage.h
│   ├── resource.h
│   ├── sdrvpage.cpp
│   ├── sdrvpage.h
│   ├── slowdlg.cpp
│   ├── slowdlg.h
│   ├── sources
│   ├── stdafx.h
│   ├── taspage.cpp
│   ├── taspage.h
│   ├── vbitsdlg.cpp
│   ├── vbitsdlg.h
│   ├── verfpage.cpp
│   ├── verfpage.h
│   ├── verifier.cpp
│   ├── verifier.h
│   ├── verifier.manifest
│   ├── verifier.rc
│   ├── vglobal.cpp
│   ├── vglobal.h
│   ├── vrfutil.cpp
│   ├── vrfutil.h
│   ├── vsetting.cpp
│   ├── vsetting.h
│   ├── vsheet.cpp
│   └── vsheet.h
├── vi/
│   ├── alloc.c
│   ├── ascii.h
│   ├── cmdline.c
│   ├── edit.c
│   ├── env.h
│   ├── fileio.c
│   ├── help.c
│   ├── hexchars.c
│   ├── keymap.h
│   ├── linefunc.c
│   ├── makefile
│   ├── mark.c
│   ├── misccmds.c
│   ├── normal.c
│   ├── nt.c
│   ├── ops.c
│   ├── ops.h
│   ├── param.c
│   ├── param.h
│   ├── ptrfunc.c
│   ├── readme
│   ├── regexp.c
│   ├── regexp.h
│   ├── regmagic.h
│   ├── regsub.c
│   ├── screen.c
│   ├── search.c
│   ├── sources
│   ├── stevie.h
│   ├── undo.c
│   ├── version.c
│   ├── vi.c
│   └── vi.rc
├── vmmreg32/
│   ├── i386/
│   │   └── sources
│   ├── dllentry.c
│   ├── makefile
│   ├── makefile.inc
│   ├── pch.c
│   ├── pch.h
│   ├── regdblk.c
│   ├── regdblk.h
│   ├── regdebug.c
│   ├── regdebug.h
│   ├── regdkey.c
│   ├── regdval.c
│   ├── regdykey.c
│   ├── regekey.c
│   ├── regeval.c
│   ├── regffmt.h
│   ├── regfinfo.c
│   ├── regfinfo.h
│   ├── regfkey.c
│   ├── regfsio.h
│   ├── reghive.c
│   ├── reginit.c
│   ├── regkey.c
│   ├── regknode.c
│   ├── regknode.h
│   ├── regkylst.c
│   ├── regkylst.h
│   ├── regmem.c
│   ├── regmem.h
│   ├── regmisc.c
│   ├── regnckey.h
│   ├── regqkey.c
│   ├── regqmval.c
│   ├── regqval.c
│   ├── regsval.c
│   ├── sources
│   ├── utilw32c.c
│   ├── utilwinc.c
│   ├── vmmreg32.def
│   ├── vmmreg32.rc
│   └── vmmreg32.rcv
├── vmtests/
│   ├── color.c
│   ├── makefile
│   ├── mem64.c
│   ├── pageit.c
│   ├── poolkill.c
│   ├── sources
│   ├── tfork.c
│   ├── vmperf.c
│   ├── vmperf32.c
│   ├── vmquery.c
│   ├── vmread.c
│   ├── vmstress.c
│   ├── vmtest.c
│   └── vmtest.rc
├── walk/
│   ├── makefile
│   ├── sources
│   ├── walk.c
│   └── walk.rc
├── wav-gen/
│   ├── gen-wav.c
│   ├── gen-wav.rc
│   ├── makefile
│   └── sources
├── wc/
│   ├── makefile
│   ├── sources
│   ├── wc.c
│   └── wc.rc
├── wcache/
│   ├── makefile
│   ├── scsi.h
│   ├── sources
│   ├── wcache.c
│   └── wcache.rc
├── wcshdr/
│   ├── makefile
│   ├── sources
│   ├── wcshdr.c
│   └── wcshdr.rc
├── where/
│   ├── makefile
│   ├── sources
│   ├── where.c
│   └── where.rc
├── who/
│   ├── makefile
│   ├── sources
│   ├── who.cpp
│   └── who.rc
├── windiff/
│   ├── client/
│   │   ├── makefile
│   │   ├── sendquit.c
│   │   ├── sources
│   │   ├── ssclient.c
│   │   ├── ssclient.h
│   │   ├── sum.c
│   │   └── sumcopy.c
│   ├── server/
│   │   ├── debug.c
│   │   ├── errlog.c
│   │   ├── errlog.h
│   │   ├── file.c
│   │   ├── files.c
│   │   ├── makefile
│   │   ├── queue.c
│   │   ├── queue.h
│   │   ├── scan.c
│   │   ├── server.h
│   │   ├── service.c
│   │   ├── sources
│   │   ├── sumserve.c
│   │   └── sumserve.h
│   ├── windiff/
│   │   ├── bar.c
│   │   ├── compitem.c
│   │   ├── compitem.h
│   │   ├── complist.c
│   │   ├── complist.h
│   │   ├── document.doc
│   │   ├── file.c
│   │   ├── file.h
│   │   ├── findgoto.c
│   │   ├── findgoto.h
│   │   ├── line.c
│   │   ├── line.h
│   │   ├── make.nt
│   │   ├── make.w16
│   │   ├── makefile
│   │   ├── profile.c
│   │   ├── profile.h
│   │   ├── profile.key
│   │   ├── regexp.c
│   │   ├── regexp.h
│   │   ├── resource.h
│   │   ├── scandir.c
│   │   ├── scandir.h
│   │   ├── section.c
│   │   ├── section.h
│   │   ├── slmmgr.c
│   │   ├── slmmgr.h
│   │   ├── sources
│   │   ├── state.h
│   │   ├── view.c
│   │   ├── view.h
│   │   ├── wdiffrc.h
│   │   ├── windiff.c
│   │   ├── windiff.def
│   │   ├── windiff.dlg
│   │   ├── windiff.doc
│   │   ├── windiff.h
│   │   ├── windiff.hlp
│   │   ├── windiff.hpj
│   │   ├── windiff.ico
│   │   ├── windiff.mai
│   │   ├── windiff.rc
│   │   ├── windiff.rtf
│   │   ├── windiff.txt
│   │   └── windiff.wsh
│   └── dirs
├── winobj/
│   ├── bitmap.bmp
│   ├── bullet.bmp
│   ├── dbg.c
│   ├── dbg.h
│   ├── dlg.dlg
│   ├── dlg.h
│   ├── dlg.res
│   ├── dosfunc.h
│   ├── fontsel.c
│   ├── fontsel.h
│   ├── lfn.c
│   ├── lfn.h
│   ├── makefile
│   ├── mcopy.cur
│   ├── migrate.bat
│   ├── mmove.cur
│   ├── object.c
│   ├── object.h
│   ├── scopy.cur
│   ├── smove.cur
│   ├── sources
│   ├── split.cur
│   ├── treectl.c
│   ├── treectl.h
│   ├── wfcomman.c
│   ├── wfcopy.c
│   ├── wfcopy.h
│   ├── wfdcopy.c
│   ├── wfdir.c
│   ├── wfdir.ico
│   ├── wfdirsrc.c
│   ├── wfdisk.c
│   ├── wfdisk.h
│   ├── wfdlgs.c
│   ├── wfdlgs.h
│   ├── wfdlgs2.c
│   ├── wfdlgs3.c
│   ├── wfdos.c
│   ├── wfdrives.c
│   ├── wfext.c
│   ├── wfext.h
│   ├── wffile.c
│   ├── wfformat.c
│   ├── wffsc.c
│   ├── wfgwl.h
│   ├── wfhelp.h
│   ├── wfinit.c
│   ├── wflabel.c
│   ├── wfprint.c
│   ├── wfsearch.c
│   ├── wfsys.c
│   ├── wftrdir.ico
│   ├── wftree.c
│   ├── wftree.ico
│   ├── wfutil.c
│   ├── windows.ico
│   ├── winexp.h
│   ├── winfile.dlg
│   ├── winfile.h
│   ├── winfile.ico
│   ├── winnet.c
│   ├── winnet.h
│   ├── winobj.c
│   ├── winobj.rc
│   ├── wnetcaps.c
│   └── wnetcaps.h
├── wperf/
│   ├── calcperf.c
│   ├── calcperf.h
│   ├── draw.c
│   ├── makefile
│   ├── sources
│   ├── wperf.c
│   ├── wperf.h
│   ├── wperf.ico
│   └── wperf.rc
├── ws/
│   ├── makefile
│   ├── sources
│   ├── ws.c
│   └── ws.rc
├── ws2hdr/
│   ├── makefile
│   ├── sources
│   ├── ws2hdr.c
│   └── ws2hdr.rc
├── wsremote/
│   ├── advert.c
│   ├── client.c
│   ├── makefile
│   ├── remote.c
│   ├── remote.dsp
│   ├── remote.dsw
│   ├── remote.h
│   ├── remote.rc
│   ├── resource.h
│   ├── server.c
│   ├── sources
│   └── wsremote.rc
├── wst/
│   ├── wsfslib/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wsdata.h
│   │   ├── wserror.h
│   │   ├── wsexport.h
│   │   ├── wsfslib.c
│   │   └── wsfslib.h
│   ├── wstcat/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wsdata.h
│   │   ├── wstcat.c
│   │   └── wstcat.rc
│   ├── wstdll/
│   │   ├── ia64/
│   │   │   └── wstutl.s
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wst.c
│   │   ├── wst.def
│   │   ├── wst.h
│   │   ├── wst.rc
│   │   ├── wst386.def
│   │   ├── wstexp.h
│   │   ├── wstmips.def
│   │   └── wstppc.def
│   ├── wstdump/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wstdump.c
│   │   ├── wstdump.def
│   │   ├── wstdump.dlg
│   │   ├── wstdump.h
│   │   ├── wstdump.ico
│   │   └── wstdump.rc
│   ├── wstune/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wsdata.h
│   │   ├── wspdump.c
│   │   ├── wsreduce.c
│   │   ├── wstune.c
│   │   ├── wstune.h
│   │   └── wstune.rc
│   ├── dirs
│   ├── readme
│   └── wst.ini
├── xerox/
│   ├── dlg.dlg
│   ├── dlg.h
│   ├── group.c
│   ├── group.h
│   ├── makefile
│   ├── pos.c
│   ├── pos.h
│   ├── sources
│   ├── util.c
│   ├── util.h
│   ├── xerox.c
│   ├── xerox.def
│   ├── xerox.dlg
│   ├── xerox.h
│   ├── xerox.ico
│   └── xerox.rc
├── yapt/
│   ├── makefile
│   ├── makefile.inc
│   ├── sources
│   ├── yapt.c
│   ├── yapt.h
│   └── yapt.rc
├── ync/
│   ├── makefile
│   ├── sources
│   ├── ync.c
│   └── ync.rc
├── z/
│   ├── extens/
│   │   ├── exthdr/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── zexthdr.c
│   │   ├── zextens/
│   │   │   ├── filter.c
│   │   │   ├── init.c
│   │   │   ├── justify.c
│   │   │   ├── makefile
│   │   │   ├── party.c
│   │   │   ├── pmatch.c
│   │   │   ├── sources
│   │   │   ├── tglcase.c
│   │   │   ├── ulcase.c
│   │   │   ├── winclip.c
│   │   │   ├── zextens.def
│   │   │   └── zextens.rc
│   │   └── dirs
│   ├── inc/
│   │   ├── cmds.h
│   │   ├── console.h
│   │   ├── extint.h
│   │   ├── keyboard.h
│   │   ├── keys.h
│   │   ├── menu.h
│   │   ├── mouse.h
│   │   ├── msg.h
│   │   ├── version.h
│   │   ├── zext.h
│   │   └── ztype.h
│   ├── src/
│   │   ├── arg.c
│   │   ├── assign.c
│   │   ├── build.c
│   │   ├── cdelete.c
│   │   ├── cmd.c
│   │   ├── compile.c
│   │   ├── console.c
│   │   ├── cursor.c
│   │   ├── delete.c
│   │   ├── display.c
│   │   ├── dline.c
│   │   ├── env.c
│   │   ├── event.c
│   │   ├── file.c
│   │   ├── fileio.c
│   │   ├── fscan.c
│   │   ├── getstr.c
│   │   ├── graphic.c
│   │   ├── hilite.c
│   │   ├── insert.c
│   │   ├── key.c
│   │   ├── keyboard.c
│   │   ├── lang.c
│   │   ├── ldelete.c
│   │   ├── linsert.c
│   │   ├── list.c
│   │   ├── load.c
│   │   ├── macro.c
│   │   ├── makefile
│   │   ├── mark.c
│   │   ├── mepstr.c
│   │   ├── mouse.c
│   │   ├── newline.c
│   │   ├── pbal.c
│   │   ├── pick.c
│   │   ├── record.c
│   │   ├── replace.c
│   │   ├── search.c
│   │   ├── setfile.c
│   │   ├── show.c
│   │   ├── sources
│   │   ├── statfile.c
│   │   ├── tab.c
│   │   ├── table.c
│   │   ├── textline.c
│   │   ├── transkey.c
│   │   ├── undo.c
│   │   ├── untab.c
│   │   ├── window.c
│   │   ├── word.c
│   │   ├── z.c
│   │   ├── z.h
│   │   ├── z.ico
│   │   ├── z.rc
│   │   ├── z19.c
│   │   ├── zaux.c
│   │   ├── zdebug.c
│   │   ├── zexit.c
│   │   ├── zinit.c
│   │   ├── zprint.c
│   │   ├── zspawn.c
│   │   ├── zthread.c
│   │   └── zutil.c
│   └── dirs
├── zoomin/
│   ├── makefile
│   ├── sources
│   ├── zoomin.c
│   ├── zoomin.def
│   ├── zoomin.h
│   ├── zoomin.ico
│   └── zoomin.rc
├── ztools/
│   ├── inc/
│   │   ├── config.h
│   │   ├── cvtoem.h
│   │   ├── dir.h
│   │   ├── exe.h
│   │   ├── fcb.h
│   │   ├── newstat.h
│   │   ├── parse.h
│   │   ├── re.h
│   │   ├── remi.h
│   │   ├── rm.h
│   │   ├── times.h
│   │   ├── tools.h
│   │   └── ttypes.h
│   ├── src/
│   │   ├── ctime2l.c
│   │   ├── curdir.c
│   │   ├── cvtoem.c
│   │   ├── dodel.c
│   │   ├── error.c
│   │   ├── exetype.c
│   │   ├── fappend.c
│   │   ├── fastcopy.c
│   │   ├── fcopy.c
│   │   ├── fdelete.c
│   │   ├── fexpunge.c
│   │   ├── fgetl.c
│   │   ├── find.c
│   │   ├── fmove.c
│   │   ├── forfile.c
│   │   ├── forsemi.c
│   │   ├── fputl.c
│   │   ├── freespac.c
│   │   ├── init.c
│   │   ├── makefile
│   │   ├── match.c
│   │   ├── mgetl.c
│   │   ├── ntoi.c
│   │   ├── pathcat.c
│   │   ├── pathchr.c
│   │   ├── pathopen.c
│   │   ├── pname.c
│   │   ├── re_mi.c
│   │   ├── reparse.c
│   │   ├── root.c
│   │   ├── sources
│   │   ├── strcmps.c
│   │   ├── string.c
│   │   ├── swchng.c
│   │   ├── update.c
│   │   ├── vector.c
│   │   ├── xtab.c
│   │   ├── zalloc.c
│   │   └── ztoolasm.c
│   └── dirs
├── zwapi/
│   ├── makefile
│   ├── sources
│   ├── zwapi.c
│   ├── zwapi.h
│   └── zwapi.rc
├── dirs
└── project.mk
```
