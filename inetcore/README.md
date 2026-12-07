# inetcore/

This tree contains HTML/browser, URL/protocol and HTTP clients, Outlook Express and connection setup. It is **not** IIS: servers live in [`inetsrv/`](inetsrv.md). Browser UI is also split across [`shell/shdocvw`](../../shell/shdocvw), `browseui` and `iexplore`. [`inetcore/dirs`](../../inetcore/dirs) determines build traversal; [the full catalog](../catalog/inetcore.md) covers all checked-in paths.

For the detailed component guide, see [agents/components/inetcore.md](../agents/components/inetcore.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
inetcore/
├── connectionwizard/
│   ├── cab/
│   │   ├── cabicw.bat
│   │   ├── icw.inf
│   │   ├── icw.sed
│   │   ├── icw50.sed
│   │   ├── icw97.inf
│   │   ├── icwscrpt.exe
│   │   ├── makefile
│   │   └── sources
│   ├── data/
│   │   ├── win32/
│   │   │   ├── win95/
│   │   │   │   ├── connect.cnt
│   │   │   │   ├── connect.hlp
│   │   │   │   ├── icw.inf
│   │   │   │   ├── ohare.inf
│   │   │   │   ├── readme.txt
│   │   │   │   ├── rnaph.dll
│   │   │   │   └── rnaph.sym
│   │   │   ├── winnt/
│   │   │   │   ├── i386/
│   │   │   │   │   └── rasapi32.dll
│   │   │   │   ├── connect.cnt
│   │   │   │   └── connect.hlp
│   │   │   ├── icwip.dun
│   │   │   ├── icwx25a.dun
│   │   │   ├── icwx25b.dun
│   │   │   └── icwx25c.dun
│   │   ├── connect.cnt
│   │   ├── connect.hlp
│   │   ├── icwbeta.icw
│   │   ├── icwdial.chm
│   │   ├── icwip.dun
│   │   ├── icwnt5.inf_{5dd691fe-3cb4-40c9-b5e5-207a58d6df49}.sld
│   │   ├── icwx25a.dun
│   │   ├── icwx25b.dun
│   │   ├── icwx25c.dun
│   │   ├── makefile
│   │   ├── msicw.isp
│   │   ├── msn.isp
│   │   ├── phone.icw
│   │   ├── phone.ver
│   │   ├── sources
│   │   ├── state.icw
│   │   └── support.icw
│   ├── icfgnt5/
│   │   ├── cfgapi.h
│   │   ├── icfg32.cpp
│   │   ├── icfgnt5.def
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tapi.cpp
│   │   └── version.rc
│   ├── icwcab/
│   │   ├── icw.inf
│   │   ├── icwscrpt.exe
│   │   ├── makefile
│   │   ├── makefile.icw
│   │   ├── placefil.txt
│   │   └── sources
│   ├── icwconn/
│   │   ├── dlla/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── dllu/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── icwresa/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── icwresu/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── res/
│   │   │   ├── cns.ico
│   │   │   ├── globe.avi
│   │   │   └── phone.ico
│   │   ├── acfgnoff.cpp
│   │   ├── billopt.cpp
│   │   ├── ccsv.cpp
│   │   ├── ccsv.h
│   │   ├── connect.cpp
│   │   ├── connect.h
│   │   ├── dialerr.cpp
│   │   ├── dirs
│   │   ├── dllentry.cpp
│   │   ├── dllsrcs.inc
│   │   ├── factory.cpp
│   │   ├── gendlg.cpp
│   │   ├── icwaprtc.cpp
│   │   ├── icwaprtc.h
│   │   ├── icwconn.cpp
│   │   ├── icwconn.def
│   │   ├── icwconn.rc
│   │   ├── icwconn.rcv
│   │   ├── icwhelp.cpp
│   │   ├── icwres.cpp
│   │   ├── icwres.def
│   │   ├── icwres.rcv
│   │   ├── isdnnoff.cpp
│   │   ├── ispasel.cpp
│   │   ├── ispcsv.cpp
│   │   ├── ispcsv.h
│   │   ├── ispdial.cpp
│   │   ├── isppage.cpp
│   │   ├── ispsel.cpp
│   │   ├── nooffer.cpp
│   │   ├── oemoffer.cpp
│   │   ├── ols.cpp
│   │   ├── pagefcns.h
│   │   ├── paycsv.cpp
│   │   ├── paycsv.h
│   │   ├── payment.cpp
│   │   ├── pre.h
│   │   ├── resource.h
│   │   ├── ressrcs.inc
│   │   ├── serverr.cpp
│   │   ├── storage.cpp
│   │   ├── storage.h
│   │   ├── timeout.cpp
│   │   ├── userinfo.cpp
│   │   ├── util.cpp
│   │   ├── wizard.h
│   │   └── wizdef.h
│   ├── icwconn1/
│   │   ├── client/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── clienta/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── clientu/
│   │   │   ├── icwconn1.manifest
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── icwdbga/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── icwdbgu/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── appwnd.cpp
│   │   ├── appwnd.h
│   │   ├── areacode.cpp
│   │   ├── banner.bmp
│   │   ├── branded.cpp
│   │   ├── button.cpp
│   │   ├── button.h
│   │   ├── clntsrcs.inc
│   │   ├── cns.ico
│   │   ├── connect.cpp
│   │   ├── connect.h
│   │   ├── dbgsrcs.inc
│   │   ├── debug.cpp
│   │   ├── desktop.cpp
│   │   ├── dialerr.cpp
│   │   ├── dirs
│   │   ├── end.cpp
│   │   ├── fdi.cpp
│   │   ├── gendlg.cpp
│   │   ├── globe.bmp
│   │   ├── ico2660.ico
│   │   ├── icw.ico
│   │   ├── icwconn1.cpp
│   │   ├── icwconn1.def
│   │   ├── icwconn1.h
│   │   ├── icwconn1.rc
│   │   ├── icwconn1.rcv
│   │   ├── icwdebug.cpp
│   │   ├── icwdebug.rcv
│   │   ├── icwext.cpp
│   │   ├── icwextsn.cpp
│   │   ├── icwextsn.h
│   │   ├── icwhelp.cpp
│   │   ├── icwsupr.cpp
│   │   ├── intro.cpp
│   │   ├── isperr.cpp
│   │   ├── lookups.h
│   │   ├── manual.cpp
│   │   ├── multinum.cpp
│   │   ├── pagefcns.h
│   │   ├── pre.h
│   │   ├── reboot.cpp
│   │   ├── refdial.cpp
│   │   ├── resource.h
│   │   ├── sbsintro.cpp
│   │   ├── serverr.cpp
│   │   ├── tutor.cpp
│   │   ├── tutor.h
│   │   ├── util.cpp
│   │   ├── wizard.bmp
│   │   └── wizdef.h
│   ├── icwconn2/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── bmp.h
│   │   ├── debug.cpp
│   │   ├── debug.h
│   │   ├── dialcan.cpp
│   │   ├── dialdlg.cpp
│   │   ├── dialerr.cpp
│   │   ├── dirs
│   │   ├── globals.h
│   │   ├── icwconn2.rc
│   │   ├── icwconn2.rcv
│   │   ├── icwerr.cpp
│   │   ├── main.cpp
│   │   ├── pch.hpp
│   │   ├── phone.ico
│   │   ├── ras2.h
│   │   ├── resource.h
│   │   ├── rnaapi.cpp
│   │   ├── rnaapi.h
│   │   ├── rnawnd.cpp
│   │   ├── sources.inc
│   │   └── w_bordr.bmp
│   ├── icwdial/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── autodial.cpp
│   │   ├── dialdlg.cpp
│   │   ├── dialerr.cpp
│   │   ├── dialutil.cpp
│   │   ├── dialutil.h
│   │   ├── dirs
│   │   ├── dlapi.cpp
│   │   ├── dlapi.h
│   │   ├── globals.h
│   │   ├── icwdial.def
│   │   ├── icwdial.rc
│   │   ├── icwdial.rcv
│   │   ├── icwerr.cpp
│   │   ├── import.cpp
│   │   ├── mimedl.cpp
│   │   ├── pch.hpp
│   │   ├── phone.ico
│   │   ├── resource.h
│   │   ├── rnaapi.cpp
│   │   ├── rnawnd.cpp
│   │   ├── sources.inc
│   │   ├── support.h
│   │   ├── w_bordr.bmp
│   │   └── warning.ico
│   ├── icwdl/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── boyer.cpp
│   │   ├── boyer.h
│   │   ├── cabhandler.cpp
│   │   ├── dirs
│   │   ├── download.cpp
│   │   ├── download.h
│   │   ├── download.rcv
│   │   ├── icwdl.def
│   │   ├── icwdl.rc
│   │   ├── mydefs.h
│   │   ├── pch.hpp
│   │   ├── resource.h
│   │   └── sources.inc
│   ├── icwhelp/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cpicwhelp.h
│   │   ├── credits.htm
│   │   ├── debug.cpp
│   │   ├── dialerr.cpp
│   │   ├── dialerr.h
│   │   ├── dialerr.htm
│   │   ├── dialerr.rgs
│   │   ├── dirs
│   │   ├── enumodem.cpp
│   │   ├── enumodem.h
│   │   ├── icwcfg.cpp
│   │   ├── icwcfg.h
│   │   ├── icwcfg.htm
│   │   ├── icwcfg.rgs
│   │   ├── icwerr.cpp
│   │   ├── icwglob.h
│   │   ├── icwhelp.cpp
│   │   ├── icwhelp.def
│   │   ├── icwhelp.idl
│   │   ├── icwhelp.rc
│   │   ├── icwhelp.rcv
│   │   ├── ie.ico
│   │   ├── import.cpp
│   │   ├── import.h
│   │   ├── inshandler.cpp
│   │   ├── inshandler.h
│   │   ├── inshandler.htm
│   │   ├── inshandler.rgs
│   │   ├── mcreg.cpp
│   │   ├── misc.cpp
│   │   ├── phone.ico
│   │   ├── progress.cpp
│   │   ├── refdial.cpp
│   │   ├── refdial.h
│   │   ├── refdial.htm
│   │   ├── refdial.rgs
│   │   ├── resource.h
│   │   ├── rnaapi.cpp
│   │   ├── smstart.cpp
│   │   ├── smstart.h
│   │   ├── smstart.htm
│   │   ├── smstart.rgs
│   │   ├── sources.inc
│   │   ├── stdafx.h
│   │   ├── stdatl.cpp
│   │   ├── support.cpp
│   │   ├── support.h
│   │   ├── tapiloc.cpp
│   │   ├── tapiloc.h
│   │   ├── tapilocationinfo.htm
│   │   ├── tapilocationinfo.rgs
│   │   ├── userinfo.cpp
│   │   ├── userinfo.h
│   │   ├── userinfo.htm
│   │   ├── userinfo.rgs
│   │   ├── webgate.cpp
│   │   ├── webgate.h
│   │   ├── webgate.htm
│   │   └── webgate.rgs
│   ├── icwphbk/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── bmp.c
│   │   ├── bmp.h
│   │   ├── ccsv.cpp
│   │   ├── ccsv.h
│   │   ├── dirs
│   │   ├── icwphbk.def
│   │   ├── icwphbk.rc
│   │   ├── icwphbk.rcv
│   │   ├── icwsupport.cpp
│   │   ├── icwsupport.h
│   │   ├── main.cpp
│   │   ├── misc.cpp
│   │   ├── misc.h
│   │   ├── pch.h
│   │   ├── pch.hpp
│   │   ├── phbk.cpp
│   │   ├── phbk.h
│   │   ├── phbkex.h
│   │   ├── phbkrc.h
│   │   ├── rnaapi.cpp
│   │   ├── rnaapi.h
│   │   ├── sources.inc
│   │   ├── suapi.cpp
│   │   ├── suapi.h
│   │   ├── w_bordr.bmp
│   │   ├── win32fn.c
│   │   ├── win32fn.h
│   │   └── world.bmp
│   ├── icwrmind/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── design.doc
│   │   ├── dirs
│   │   ├── icwrmind.cpp
│   │   ├── icwrmind.h
│   │   ├── icwrmind.rc
│   │   ├── icwrmind.rcv
│   │   ├── mcreg.cpp
│   │   ├── mcreg.h
│   │   ├── regdata.cpp
│   │   ├── regdata.h
│   │   ├── resource.h
│   │   └── sources.inc
│   ├── icwtutor/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── res/
│   │   │   ├── arrow_dwn.gif
│   │   │   ├── default.hta
│   │   │   ├── default.htm
│   │   │   ├── hm_globe.jpg
│   │   │   ├── icw.css
│   │   │   ├── icw.js
│   │   │   ├── icwhd2.gif
│   │   │   ├── linefade_hrz.gif
│   │   │   ├── nvlinfad.gif
│   │   │   └── toccolor.gif
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── icwtutor.cpp
│   │   ├── icwtutor.rc
│   │   └── sources.inc
│   ├── icwutil/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── bkgndbmp.cpp
│   │   ├── dirs
│   │   ├── dllentry.cpp
│   │   ├── factory.cpp
│   │   ├── factory.h
│   │   ├── gifcon.cpp
│   │   ├── gifcon.h
│   │   ├── icwutil.def
│   │   ├── icwutil.h
│   │   ├── icwutil.rc
│   │   ├── icwutil.rcv
│   │   ├── icwwalk.cpp
│   │   ├── icwwalk.h
│   │   ├── icwwebvw.cpp
│   │   ├── icwwebvw.h
│   │   ├── iocs.cpp
│   │   ├── iocs.h
│   │   ├── ioipf.cpp
│   │   ├── ioipf.h
│   │   ├── ioips.cpp
│   │   ├── ioips.h
│   │   ├── ispdata.cpp
│   │   ├── ispdata.h
│   │   ├── pre.h
│   │   ├── registry.cpp
│   │   ├── registry.h
│   │   ├── resource.h
│   │   ├── server.cpp
│   │   ├── server.h
│   │   ├── site.cpp
│   │   ├── site.h
│   │   ├── sources.inc
│   │   ├── util.cpp
│   │   ├── validate.cpp
│   │   ├── validate.h
│   │   ├── walker.cpp
│   │   ├── walker.h
│   │   └── weboc.cpp
│   ├── inc/
│   │   ├── appdefs.h
│   │   ├── ccstock.h
│   │   ├── cfgapi.h
│   │   ├── debug.h
│   │   ├── helpids.h
│   │   ├── icwacct.h
│   │   ├── icwcfg.h
│   │   ├── icwcmn.h
│   │   ├── icwconn.h
│   │   ├── icwdial.h
│   │   ├── icwdl.h
│   │   ├── icwerr.h
│   │   ├── icwerr.rc
│   │   ├── icwhelp.h
│   │   ├── icwhelp_i.c
│   │   ├── icwunicd.h
│   │   ├── inetapi.h
│   │   ├── inetcfg.h
│   │   ├── mcreg.h
│   │   ├── netmpr.h
│   │   ├── occimpl.h
│   │   ├── ocdb.h
│   │   ├── ocdbid.h
│   │   ├── oharestr.h
│   │   ├── olebind.h
│   │   ├── port32.h
│   │   ├── ras2.h
│   │   ├── rnaapi.h
│   │   ├── semaphor.h
│   │   ├── struct.h
│   │   ├── tapi.h
│   │   ├── validate.h
│   │   ├── webview.h
│   │   ├── webvwids.h
│   │   ├── wizdebug.h
│   │   └── wizglob.h
│   ├── inet32/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── i386/
│   │   │   ├── fltthk.inc
│   │   │   ├── wizthk.asm
│   │   │   └── wizthk.inc
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── callout.cpp
│   │   ├── cfgapi.cpp
│   │   ├── cfgdll.cpp
│   │   ├── cfgdll.dlg
│   │   ├── cfgdll.rc
│   │   ├── cfgdll.rcv
│   │   ├── cfgtcp.cpp
│   │   ├── clsutil.cpp
│   │   ├── clsutil.h
│   │   ├── debug.cpp
│   │   ├── debug.h
│   │   ├── dirs
│   │   ├── global.h
│   │   ├── ids.h
│   │   ├── inet32.def
│   │   ├── pch.c
│   │   ├── pch.hpp
│   │   ├── sources.inc
│   │   ├── strings.cpp
│   │   ├── strings.h
│   │   ├── tcpcmn.h
│   │   ├── types.thk
│   │   ├── util.cpp
│   │   ├── wizthk.thk
│   │   └── world.ico
│   ├── inetcfg/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── callout.cpp
│   │   ├── clsutil.cpp
│   │   ├── clsutil.h
│   │   ├── dirs
│   │   ├── endui.cpp
│   │   ├── export.cpp
│   │   ├── factory.cpp
│   │   ├── globe.bmp
│   │   ├── icfgcall.cpp
│   │   ├── icfgcall.h
│   │   ├── iclient.cpp
│   │   ├── icwaprtc.cpp
│   │   ├── icwaprtc.h
│   │   ├── icwextsn.cpp
│   │   ├── icwextsn.h
│   │   ├── ids.h
│   │   ├── ienews.cpp
│   │   ├── ifcbase.h
│   │   ├── imnact.h
│   │   ├── imnext.cpp
│   │   ├── imnext.h
│   │   ├── inetapi.cpp
│   │   ├── inetcfg.def
│   │   ├── inetcfg2.def
│   │   ├── inetris2.def
│   │   ├── inetrisc.def
│   │   ├── init.cpp
│   │   ├── interwiz.h
│   │   ├── introui.cpp
│   │   ├── ispupgui.cpp
│   │   ├── mailbox.ico
│   │   ├── mailui.cpp
│   │   ├── mapicall.cpp
│   │   ├── mapicall.h
│   │   ├── modem.ico
│   │   ├── pagefcns.h
│   │   ├── pch.cpp
│   │   ├── phone.ico
│   │   ├── propmgr.cpp
│   │   ├── registry.cpp
│   │   ├── registry.h
│   │   ├── rnacall.cpp
│   │   ├── rnacall.h
│   │   ├── sources.inc
│   │   ├── strings.cpp
│   │   ├── strings.h
│   │   ├── tcpcfg.cpp
│   │   ├── tcpcmn.h
│   │   ├── tcpui.cpp
│   │   ├── uninstal.cpp
│   │   ├── util.cpp
│   │   ├── w_bordr.bmp
│   │   ├── waitcfg.avi
│   │   ├── wizard.bmp
│   │   ├── wizard.dlg
│   │   ├── wizard.h
│   │   ├── wizard.rc
│   │   ├── wizard.rcv
│   │   ├── wizbmp.bmp
│   │   ├── wizdef.h
│   │   ├── wizdll.cpp
│   │   ├── wizdll.h
│   │   ├── wizthk.inc
│   │   └── world.ico
│   ├── inetwiz/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── ids.h
│   │   ├── inetwiz.def
│   │   ├── inetwiz.rc
│   │   ├── inetwiz.rcv
│   │   ├── init.cpp
│   │   ├── reboot.cpp
│   │   ├── sources.inc
│   │   ├── wizard.h
│   │   └── world.ico
│   ├── isign32/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── arrow.bmp
│   │   ├── autodial.cpp
│   │   ├── autodial.dlg
│   │   ├── autodial.h
│   │   ├── autodial.inc
│   │   ├── client.cpp
│   │   ├── custom.cpp
│   │   ├── dialutil.cpp
│   │   ├── dialutil.h
│   │   ├── dialutil.inc
│   │   ├── dirs
│   │   ├── enumodem.cpp
│   │   ├── enumodem.h
│   │   ├── exdispid.h
│   │   ├── extfunc.cpp
│   │   ├── extfunc.h
│   │   ├── icw.cpp
│   │   ├── icw.h
│   │   ├── icwerr.cpp
│   │   ├── iedde.cpp
│   │   ├── impfile.cpp
│   │   ├── import.cpp
│   │   ├── isignole.cpp
│   │   ├── isignole.h
│   │   ├── isignup.cpp
│   │   ├── isignup.def
│   │   ├── isignup.h
│   │   ├── isignup.rc
│   │   ├── isignup.rcv
│   │   ├── isignup2.def
│   │   ├── launch.dlg
│   │   ├── logon.cpp
│   │   ├── phone.ico
│   │   ├── progress.cpp
│   │   ├── progress.dlg
│   │   ├── rsrc.h
│   │   ├── sources.inc
│   │   ├── splash.cpp
│   │   ├── strings.inc
│   │   ├── utils.cpp
│   │   ├── warning.ico
│   │   └── world.ico
│   ├── isignup/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── isignup.def
│   │   ├── isignup.h
│   │   ├── isignup.rc
│   │   ├── isignup.rcv
│   │   ├── isignupx.cpp
│   │   ├── sources.inc
│   │   └── world.ico
│   ├── lib/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── proj.h
│   │   └── sources.inc
│   ├── mapi/
│   │   ├── inc/
│   │   │   ├── inetprop.h
│   │   │   ├── mapicode.h
│   │   │   ├── mapidbg.h
│   │   │   ├── mapidefs.h
│   │   │   ├── mapiguid.h
│   │   │   ├── mapinls.h
│   │   │   ├── mapispi.h
│   │   │   ├── mapitags.h
│   │   │   ├── mapiutil.h
│   │   │   ├── mapiwin.h
│   │   │   ├── mapix.h
│   │   │   ├── msfs.h
│   │   │   ├── mspab.h
│   │   │   └── mspst.h
│   │   └── lib/
│   │       ├── mapiu32.lib
│   │       └── mapix32.lib
│   ├── nt5inf/
│   │   └── placeholder.txt
│   ├── trialoc/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── debug.cpp
│   │   ├── dirs
│   │   ├── resource.h
│   │   ├── sources.inc
│   │   ├── stdafx.h
│   │   ├── stdatl.cpp
│   │   ├── trialend.cpp
│   │   ├── trialend.h
│   │   ├── trialend.rgs
│   │   ├── trialoc.cpp
│   │   ├── trialoc.def
│   │   ├── trialoc.idl
│   │   ├── trialoc.rc
│   │   └── trialoc.rcv
│   ├── common.inc
│   ├── dirs
│   ├── ispkit.cmd
│   └── project.mk
├── datacab/
│   ├── cabstuff/
│   │   ├── infsed/
│   │   │   ├── iedata.inf
│   │   │   ├── iedata.sed
│   │   │   ├── iedata16.inf
│   │   │   ├── iedatax.inf
│   │   │   └── iedatax.sed
│   │   ├── doiedata.bat
│   │   ├── makefile
│   │   ├── osp.cat
│   │   ├── osp.cdf
│   │   ├── osp.zip
│   │   └── sources
│   ├── tdc/
│   │   ├── common.inc
│   │   ├── makefile
│   │   ├── makefile.foo
│   │   ├── makefile.inc
│   │   ├── notify.cpp
│   │   ├── notify.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── std.idl
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── tarray.h
│   │   ├── tdc.cpp
│   │   ├── tdc.def
│   │   ├── tdc.idl
│   │   ├── tdc.rc
│   │   ├── tdcarr.cpp
│   │   ├── tdcarr.h
│   │   ├── tdcctl.cpp
│   │   ├── tdcctl.h
│   │   ├── tdcctl.rgs
│   │   ├── tdcctrl.ico
│   │   ├── tdcids.h
│   │   ├── tdcparse.cpp
│   │   ├── tdcparse.h
│   │   ├── wch.cpp
│   │   ├── wch.h
│   │   └── winres.h
│   ├── viaduct/
│   │   ├── bins/
│   │   │   ├── makefile
│   │   │   ├── msr2c.dll
│   │   │   ├── msr2cenu.dll
│   │   │   └── sources
│   │   ├── msr2c/
│   │   │   ├── 83convrt.txt
│   │   │   ├── array_p.cpp
│   │   │   ├── array_p.h
│   │   │   ├── array_p.inl
│   │   │   ├── bookmark.cpp
│   │   │   ├── bookmark.h
│   │   │   ├── clssfcty.h
│   │   │   ├── cmsr2c.cpp
│   │   │   ├── cmsr2c.h
│   │   │   ├── colupdat.cpp
│   │   │   ├── colupdat.h
│   │   │   ├── common.inc
│   │   │   ├── crerror.cpp
│   │   │   ├── cursbase.cpp
│   │   │   ├── cursbase.h
│   │   │   ├── cursmain.cpp
│   │   │   ├── cursmain.h
│   │   │   ├── cursmeta.cpp
│   │   │   ├── cursmeta.h
│   │   │   ├── cursor.cpp
│   │   │   ├── cursor.h
│   │   │   ├── curspos.cpp
│   │   │   ├── curspos.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── entryid.cpp
│   │   │   ├── entryid.h
│   │   │   ├── enumcnpt.cpp
│   │   │   ├── enumcnpt.h
│   │   │   ├── errorinf.cpp
│   │   │   ├── errorinf.h
│   │   │   ├── fastguid.h
│   │   │   ├── fromvar.cpp
│   │   │   ├── fromvar.h
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── guids.cpp
│   │   │   ├── ipserver.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── msdadc.h
│   │   │   ├── msr2c.cpp
│   │   │   ├── msr2c.def
│   │   │   ├── msr2c.doc
│   │   │   ├── msr2c.dsp
│   │   │   ├── msr2c.dsw
│   │   │   ├── msr2c.h
│   │   │   ├── msr2c.mak
│   │   │   ├── msr2c.rc
│   │   │   ├── msr2c.rc2
│   │   │   ├── nconnpt.cpp
│   │   │   ├── nconnpt.h
│   │   │   ├── nconnptc.cpp
│   │   │   ├── nconnptc.h
│   │   │   ├── notifier.cpp
│   │   │   ├── notifier.h
│   │   │   ├── ocdb.h
│   │   │   ├── ocdbid.h
│   │   │   ├── olebind.h
│   │   │   ├── oledbtyp.h
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── rscolumn.cpp
│   │   │   ├── rscolumn.h
│   │   │   ├── rssource.cpp
│   │   │   ├── rssource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── stream.cpp
│   │   │   ├── stream.h
│   │   │   ├── timeconv.cpp
│   │   │   ├── timeconv.h
│   │   │   ├── transact.h
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── version.h
│   │   │   ├── version.rc
│   │   │   └── versstr.h
│   │   ├── msr2cenu/
│   │   │   ├── common.inc
│   │   │   ├── makefile
│   │   │   ├── msr2cenu.cpp
│   │   │   ├── msr2cenu.def
│   │   │   ├── msr2cenu.dsp
│   │   │   ├── msr2cenu.mak
│   │   │   ├── msr2cenu.rc
│   │   │   ├── msr2cenu.rc2
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── version.h
│   │   │   ├── version.rc
│   │   │   └── versstr.h
│   │   └── dirs
│   └── dirs
├── digest/
│   ├── test/
│   │   ├── stress/
│   │   │   ├── library.cxx
│   │   │   ├── lists.hxx
│   │   │   ├── main.hxx
│   │   │   └── monkey.cpp
│   │   ├── poptest.cxx
│   │   └── test.cxx
│   ├── afxres.h
│   ├── cache.cxx
│   ├── cache.hxx
│   ├── cred.cxx
│   ├── cred.hxx
│   ├── digest.cxx
│   ├── digest.def
│   ├── digest.hxx
│   ├── digest.rc
│   ├── digesta.cxx
│   ├── digestui.cxx
│   ├── digestui.hxx
│   ├── digestw.cxx
│   ├── dummy.rc
│   ├── include.hxx
│   ├── init.cxx
│   ├── key.ico
│   ├── makefile
│   ├── md5c.c
│   ├── mmfile.cxx
│   ├── mmfile.hxx
│   ├── notes.txt
│   ├── params.cxx
│   ├── params.hxx
│   ├── persist.cxx
│   ├── persist.hxx
│   ├── res.rc
│   ├── resource.h
│   └── sources
├── ietools/
│   ├── dirs
│   └── readme.txt
├── javahlp/
│   ├── ara/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   ├── readme.txt
│   │   └── sources
│   ├── br/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── chh/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── chp/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── chs/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── cht/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── cs/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── da/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── el/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── es/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── eu/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   └── readme.txt
│   ├── fi/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── fr/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── ger/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── heb/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   ├── readme.txt
│   │   └── sources
│   ├── hu/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── it/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── jpn/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── kor/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── nl/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── no/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── pl/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── pt/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── ru/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── sk/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   └── readme.txt
│   ├── sl/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   └── readme.txt
│   ├── sv/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── tr/
│   │   ├── javaperm.hlp
│   │   ├── javasec.hlp
│   │   ├── makefile
│   │   └── sources
│   ├── dirs
│   └── sources.inc
├── lcinf/
│   ├── acmsetup.exe.lc
│   ├── admparse.dll.lc
│   ├── cdsetup.exe.lc
│   ├── grpconv.exe.lc
│   ├── ie3inst.exe.lc
│   ├── ieakeng.dll.lc
│   ├── ieakinst.exe.lc
│   ├── ieaksie.dll.lc
│   ├── ieakui.dll.lc
│   ├── iecd.exe.lc
│   ├── iedkcs32.dll.lc
│   ├── ieinfo5.ocx.lc
│   ├── iepeers.dll.lc
│   ├── iexpress.exe.lc
│   ├── mshtml.dll.lc
│   ├── mshtmled.dll.lc
│   ├── mshtmler.dll.lc
│   ├── proctexe.ocx.lc
│   ├── setupapi.dll.lc
│   ├── shd401lc.dll.lc
│   ├── shdoc401.dll.lc
│   ├── urlmon.dll.lc
│   └── wininet.dll.lc
├── mshtml/
│   ├── browseinfo/
│   │   ├── gensbrlists.pl
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── btools/
│   │   ├── ascparse/
│   │   │   ├── ascinit.cxx
│   │   │   ├── ascparse.cxx
│   │   │   ├── headers.hxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── bin/
│   │   │   ├── i386/
│   │   │   │   ├── ascparse.exe
│   │   │   │   ├── nfparse.exe
│   │   │   │   ├── pdlparse.exe
│   │   │   │   ├── tldiff.bat
│   │   │   │   ├── tldiff.exe
│   │   │   │   └── tlviewer.exe
│   │   │   └── ia64/
│   │   │       ├── ascparse.exe
│   │   │       ├── nfparse.exe
│   │   │       ├── pdlparse.exe
│   │   │       └── tldiff.exe
│   │   ├── nfparse/
│   │   │   ├── headers.hxx
│   │   │   ├── makefile
│   │   │   ├── nfinit.cxx
│   │   │   ├── nfparse.cxx
│   │   │   └── sources
│   │   ├── pdlparse/
│   │   │   ├── data.cxx
│   │   │   ├── data.hxx
│   │   │   ├── headers.hxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── parser.cxx
│   │   │   ├── pdlinit.cxx
│   │   │   ├── pdlparse.hxx
│   │   │   └── sources
│   │   ├── tldiff/
│   │   │   ├── array.hxx
│   │   │   ├── cocomp.cxx
│   │   │   ├── cocomp.hxx
│   │   │   ├── errors.hxx
│   │   │   ├── icomp.cxx
│   │   │   ├── icomp.hxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tldiff.cxx
│   │   │   ├── tldiff.dsp
│   │   │   ├── tldiff.dsw
│   │   │   ├── tldiff.ini
│   │   │   ├── types.h
│   │   │   └── utils.cxx
│   │   ├── tlviewer/
│   │   │   ├── apglobal.cpp
│   │   │   ├── apglobal.h
│   │   │   ├── cmallspy.cpp
│   │   │   ├── cmallspy.h
│   │   │   ├── hostenv.h
│   │   │   ├── makefile
│   │   │   ├── osutil32.cpp
│   │   │   ├── osutil32.hxx
│   │   │   ├── sources
│   │   │   ├── tlviewer.cpp
│   │   │   ├── tlviewer.def
│   │   │   ├── tlviewer.hxx
│   │   │   ├── tlviewer.ico
│   │   │   └── tlviewer.rc
│   │   ├── nuke.bat
│   │   └── update.bat
│   ├── cab/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── trisetup.inf
│   │   └── trisetup.sed
│   ├── external/
│   │   ├── inc/
│   │   │   ├── msls/
│   │   │   │   ├── breakrec.h
│   │   │   │   ├── brkcls.h
│   │   │   │   ├── brkcond.h
│   │   │   │   ├── brkkind.h
│   │   │   │   ├── brko.h
│   │   │   │   ├── brkpos.h
│   │   │   │   ├── dispi.h
│   │   │   │   ├── endres.h
│   │   │   │   ├── exptype.h
│   │   │   │   ├── fmti.h
│   │   │   │   ├── fmtres.h
│   │   │   │   ├── gmap.h
│   │   │   │   ├── gprop.h
│   │   │   │   ├── heights.h
│   │   │   │   ├── hih.h
│   │   │   │   ├── kamount.h
│   │   │   │   ├── locchnk.h
│   │   │   │   ├── lsact.h
│   │   │   │   ├── lsbrjust.h
│   │   │   │   ├── lsbrk.h
│   │   │   │   ├── lscbk.h
│   │   │   │   ├── lscell.h
│   │   │   │   ├── lschnke.h
│   │   │   │   ├── lschp.h
│   │   │   │   ├── lscontxt.h
│   │   │   │   ├── lscrline.h
│   │   │   │   ├── lscrsubl.h
│   │   │   │   ├── lsdefs.h
│   │   │   │   ├── lsdevice.h
│   │   │   │   ├── lsdevres.h
│   │   │   │   ├── lsdnfin.h
│   │   │   │   ├── lsdnset.h
│   │   │   │   ├── lsdocinf.h
│   │   │   │   ├── lsdsply.h
│   │   │   │   ├── lsdssubl.h
│   │   │   │   ├── lsems.h
│   │   │   │   ├── lsensubl.h
│   │   │   │   ├── lsenum.h
│   │   │   │   ├── lsesc.h
│   │   │   │   ├── lsexpan.h
│   │   │   │   ├── lsexpinf.h
│   │   │   │   ├── lsffi.h
│   │   │   │   ├── lsfgi.h
│   │   │   │   ├── lsfrun.h
│   │   │   │   ├── lshyph.h
│   │   │   │   ├── lsimeth.h
│   │   │   │   ├── lskalign.h
│   │   │   │   ├── lskeop.h
│   │   │   │   ├── lskjust.h
│   │   │   │   ├── lsksplat.h
│   │   │   │   ├── lsktab.h
│   │   │   │   ├── lskysr.h
│   │   │   │   ├── lslinfo.h
│   │   │   │   ├── lspairac.h
│   │   │   │   ├── lspap.h
│   │   │   │   ├── lspract.h
│   │   │   │   ├── lsqin.h
│   │   │   │   ├── lsqline.h
│   │   │   │   ├── lsqout.h
│   │   │   │   ├── lsqsinfo.h
│   │   │   │   ├── lsqsubl.h
│   │   │   │   ├── lssetdoc.h
│   │   │   │   ├── lsstinfo.h
│   │   │   │   ├── lssubset.h
│   │   │   │   ├── lstabs.h
│   │   │   │   ├── lstflow.h
│   │   │   │   ├── lstfset.h
│   │   │   │   ├── lstxm.h
│   │   │   │   ├── lstxtcfg.h
│   │   │   │   ├── lsulinfo.h
│   │   │   │   ├── mwcls.h
│   │   │   │   ├── objdim.h
│   │   │   │   ├── pbrko.h
│   │   │   │   ├── pcelldet.h
│   │   │   │   ├── pdispi.h
│   │   │   │   ├── pdobj.h
│   │   │   │   ├── pfmti.h
│   │   │   │   ├── pheights.h
│   │   │   │   ├── pilsobj.h
│   │   │   │   ├── plnobj.h
│   │   │   │   ├── plocchnk.h
│   │   │   │   ├── plscbk.h
│   │   │   │   ├── plscell.h
│   │   │   │   ├── plschp.h
│   │   │   │   ├── plsdnode.h
│   │   │   │   ├── plsdocin.h
│   │   │   │   ├── plsems.h
│   │   │   │   ├── plsfgi.h
│   │   │   │   ├── plsfrun.h
│   │   │   │   ├── plshyph.h
│   │   │   │   ├── plsline.h
│   │   │   │   ├── plspap.h
│   │   │   │   ├── plsqin.h
│   │   │   │   ├── plsqout.h
│   │   │   │   ├── plsqsinf.h
│   │   │   │   ├── plsrun.h
│   │   │   │   ├── plsstinf.h
│   │   │   │   ├── plssubl.h
│   │   │   │   ├── plstabs.h
│   │   │   │   ├── plstxm.h
│   │   │   │   ├── plstxtcf.h
│   │   │   │   ├── plsulinf.h
│   │   │   │   ├── pobjdim.h
│   │   │   │   ├── posichnk.h
│   │   │   │   ├── pposichn.h
│   │   │   │   ├── robj.h
│   │   │   │   ├── ruby.h
│   │   │   │   ├── tatenak.h
│   │   │   │   ├── vruby.h
│   │   │   │   ├── warichu.h
│   │   │   │   └── zqfromza.h
│   │   │   ├── vbcursor/
│   │   │   │   ├── msc2r.h
│   │   │   │   ├── msr2c.h
│   │   │   │   ├── ocdb.h
│   │   │   │   ├── ocdbid.h
│   │   │   │   ├── olebind.h
│   │   │   │   └── vbdsc.h
│   │   │   ├── f3ctx.h
│   │   │   ├── handler.h
│   │   │   ├── jgdw.h
│   │   │   ├── jgplay.h
│   │   │   ├── jgtypes.h
│   │   │   ├── msdaipper.h
│   │   │   ├── mshtmsvr.h
│   │   │   ├── multinfo.h
│   │   │   ├── objext.h
│   │   │   ├── oleacc.h
│   │   │   ├── oledbtri.h
│   │   │   ├── plugin_i.h
│   │   │   ├── pstat.h
│   │   │   ├── scrptlet.h
│   │   │   ├── shlwrap.h
│   │   │   └── w95fiber.h
│   │   ├── lib/
│   │   │   ├── icecap.lib
│   │   │   ├── msls2.lib
│   │   │   ├── msls2d.lib
│   │   │   ├── vc40.pdb
│   │   │   ├── vxdcalls.def
│   │   │   ├── vxdcalls.lib
│   │   │   └── w95fbrst.lib
│   │   └── oleaut/
│   │       └── 4124.dbg/
│   │           ├── asycfilt.dll
│   │           ├── asycfilt.map
│   │           ├── asycfilt.sym
│   │           ├── oleaut32.dll
│   │           ├── oleaut32.map
│   │           ├── oleaut32.sym
│   │           ├── olepro32.dll
│   │           ├── olepro32.map
│   │           ├── olepro32.sym
│   │           ├── readme.txt
│   │           └── stdole2.tlb
│   ├── help/
│   │   ├── f3ctx.h
│   │   ├── fm20.cnt
│   │   ├── fm20.hlp
│   │   ├── fm30.cnt
│   │   ├── fm30.hlp
│   │   └── fm30user.hlp
│   ├── iextag/
│   │   ├── test/
│   │   │   └── clientcap.htm
│   │   ├── ancrclk.cxx
│   │   ├── ancrclk.h
│   │   ├── ancrclk.rgs
│   │   ├── basectl.cxx
│   │   ├── basectl.hxx
│   │   ├── ccaps.cxx
│   │   ├── ccaps.h
│   │   ├── ccaps.rgs
│   │   ├── checkbase.cxx
│   │   ├── checkbase.hxx
│   │   ├── checkbox.cxx
│   │   ├── checkbox.hxx
│   │   ├── checkbox.rgs
│   │   ├── combobox.cxx
│   │   ├── combobox.hxx
│   │   ├── combobox.rgs
│   │   ├── cvariant.cxx
│   │   ├── devicerect.cxx
│   │   ├── devicerect.hxx
│   │   ├── devicerect.rgs
│   │   ├── download.cxx
│   │   ├── download.h
│   │   ├── download.rgs
│   │   ├── expandtofull.jpg
│   │   ├── favorite.rgs
│   │   ├── headers.h
│   │   ├── headfoot.cxx
│   │   ├── headfoot.hxx
│   │   ├── headfoot.rgs
│   │   ├── history.rgs
│   │   ├── home.ico
│   │   ├── homepg.cxx
│   │   ├── homepg.h
│   │   ├── homepg.rgs
│   │   ├── htmlarea.cxx
│   │   ├── htmlarea.hxx
│   │   ├── htmlarea.rgs
│   │   ├── httpwf.cxx
│   │   ├── httpwf.rgs
│   │   ├── httpwfh.h
│   │   ├── iextag.cxx
│   │   ├── iextag.def
│   │   ├── iextag.rc
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── peerfact.cxx
│   │   ├── peerfact.h
│   │   ├── peerfact.rgs
│   │   ├── persist.cxx
│   │   ├── persist.hxx
│   │   ├── radio.cxx
│   │   ├── radio.hxx
│   │   ├── radio.rgs
│   │   ├── rectpeer.cxx
│   │   ├── rectpeer.hxx
│   │   ├── rectpeer.rgs
│   │   ├── resource.h
│   │   ├── scrllbar.cxx
│   │   ├── scrllbar.hxx
│   │   ├── scrllbar.rgs
│   │   ├── search.avi
│   │   ├── select.cxx
│   │   ├── select.hxx
│   │   ├── select.rgs
│   │   ├── selitem.cxx
│   │   ├── selitem.hxx
│   │   ├── selitem.rgs
│   │   ├── shrinktofit.jpg
│   │   ├── slidebar.cxx
│   │   ├── slidebar.hxx
│   │   ├── slidebar.rgs
│   │   ├── snapshot.rgs
│   │   ├── sources
│   │   ├── spinbttn.cxx
│   │   ├── spinbttn.hxx
│   │   ├── spinbttn.rgs
│   │   ├── tmpprint.cxx
│   │   ├── tmpprint.hxx
│   │   ├── tmpprint.rgs
│   │   ├── unix.sed
│   │   ├── unixrgs.sed
│   │   ├── userdata.cxx
│   │   ├── userdata.hxx
│   │   ├── userdata.rgs
│   │   ├── utbutton.cxx
│   │   ├── utbutton.hxx
│   │   ├── utbutton.rgs
│   │   ├── utils.cxx
│   │   ├── utils.hxx
│   │   ├── windowsshell.manifest
│   │   └── winres.h
│   ├── imgfilt/
│   │   ├── imgutil/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── imgfilt.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── align.h
│   │   │   ├── apis.cpp
│   │   │   ├── cddsurf.cpp
│   │   │   ├── cddsurf.h
│   │   │   ├── cdith8.cpp
│   │   │   ├── cdith8.h
│   │   │   ├── cdithtbl.cpp
│   │   │   ├── cdithtbl.h
│   │   │   ├── cmapmime.cpp
│   │   │   ├── cmapmime.h
│   │   │   ├── cmimeid.cpp
│   │   │   ├── cmimeid.h
│   │   │   ├── csnfstrm.cpp
│   │   │   ├── csnfstrm.h
│   │   │   ├── dirs
│   │   │   ├── dithers.cpp
│   │   │   ├── dithers.h
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── imgutil.cpp
│   │   │   ├── imgutil.def
│   │   │   ├── imgutil.rc
│   │   │   ├── minreg.inf
│   │   │   ├── resource.h
│   │   │   ├── selfreg.inf
│   │   │   └── stdafx.h
│   │   ├── pngfilt/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── pngfilt.idl
│   │   │   │   └── sources
│   │   │   ├── cpngfilt.cpp
│   │   │   ├── cpngfilt.h
│   │   │   ├── dirs
│   │   │   ├── pngcrc.cpp
│   │   │   ├── pngfilt.cpp
│   │   │   ├── pngfilt.def
│   │   │   ├── pngfilt.rc
│   │   │   ├── resource.h
│   │   │   ├── scanline.cpp
│   │   │   ├── scanline.h
│   │   │   ├── selfreg.inf
│   │   │   └── stdafx.h
│   │   ├── atlbase.h
│   │   ├── atlcom.h
│   │   ├── atlimpl.cpp
│   │   ├── atlutil.h
│   │   ├── base.txt
│   │   └── dirs
│   ├── inc/
│   │   └── dxtpriv.h
│   ├── specs/
│   │   └── animate/
│   │       └── bitmaps.htm
│   ├── src/
│   │   ├── core/
│   │   │   ├── cdbase/
│   │   │   │   ├── base.cxx
│   │   │   │   ├── baseerr.cxx
│   │   │   │   ├── basemso.cxx
│   │   │   │   ├── baseprop.cxx
│   │   │   │   ├── cache.cxx
│   │   │   │   ├── cnct.cxx
│   │   │   │   ├── colorval.cxx
│   │   │   │   ├── connect.cxx
│   │   │   │   ├── ipobj2.cxx
│   │   │   │   ├── ippaint.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── olectrl.cxx
│   │   │   │   ├── prophelp.cxx
│   │   │   │   ├── recalchlp.cxx
│   │   │   │   ├── sctrl.cxx
│   │   │   │   ├── sdocobj.cxx
│   │   │   │   ├── sdv.cxx
│   │   │   │   ├── server.hxx
│   │   │   │   ├── sinpl.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── undo.cxx
│   │   │   │   └── verb.cxx
│   │   │   ├── cdutil/
│   │   │   │   ├── amd64/
│   │   │   │   │   └── thunks.asm
│   │   │   │   ├── ia64/
│   │   │   │   │   └── thunks.s
│   │   │   │   ├── unix/
│   │   │   │   │   ├── hp700/
│   │   │   │   │   │   └── thunks.s
│   │   │   │   │   ├── sparc/
│   │   │   │   │   │   ├── thunks.s
│   │   │   │   │   │   └── thunks_c.h
│   │   │   │   │   └── teartest.cxx
│   │   │   │   ├── alpha.asm
│   │   │   │   ├── assoc.cxx
│   │   │   │   ├── atomtbl.cxx
│   │   │   │   ├── baseprot.cxx
│   │   │   │   ├── border.cxx
│   │   │   │   ├── brush.cxx
│   │   │   │   ├── brushbmp.cxx
│   │   │   │   ├── buffer.cxx
│   │   │   │   ├── buttutil.cxx
│   │   │   │   ├── cbufstr.cxx
│   │   │   │   ├── cenum.cxx
│   │   │   │   ├── color.cxx
│   │   │   │   ├── color3d.cxx
│   │   │   │   ├── cputil.cxx
│   │   │   │   ├── csimutil.cxx
│   │   │   │   ├── csimutil.hxx
│   │   │   │   ├── cstr.cxx
│   │   │   │   ├── datastm.cxx
│   │   │   │   ├── disputil.cxx
│   │   │   │   ├── disputl2.cxx
│   │   │   │   ├── dvutils.cxx
│   │   │   │   ├── errinfo.cxx
│   │   │   │   ├── errtbl.cxx
│   │   │   │   ├── fatstg.cxx
│   │   │   │   ├── fbstr.cxx
│   │   │   │   ├── file.cxx
│   │   │   │   ├── format.cxx
│   │   │   │   ├── formsary.cxx
│   │   │   │   ├── genutil.cxx
│   │   │   │   ├── gwnd.cxx
│   │   │   │   ├── hashatomtbl.cxx
│   │   │   │   ├── help.cxx
│   │   │   │   ├── himetric.cxx
│   │   │   │   ├── hlink16.cxx
│   │   │   │   ├── htpvpv.cxx
│   │   │   │   ├── identpal.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── memutils.cxx
│   │   │   │   ├── misc.cxx
│   │   │   │   ├── misccom.cxx
│   │   │   │   ├── offscrn.cxx
│   │   │   │   ├── perfdbg.cxx
│   │   │   │   ├── proppage.cxx
│   │   │   │   ├── regdbhlp.cxx
│   │   │   │   ├── rostm.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── specpage.cxx
│   │   │   │   ├── stdenum.cxx
│   │   │   │   ├── stdfact.cxx
│   │   │   │   ├── stgutils.cxx
│   │   │   │   ├── stmbuff.cxx
│   │   │   │   ├── strtype1.cxx
│   │   │   │   ├── strtype3.cxx
│   │   │   │   ├── substm.cxx
│   │   │   │   ├── taskman.cxx
│   │   │   │   ├── tearoff.cxx
│   │   │   │   ├── tearunix.cxx
│   │   │   │   ├── themehlp.cxx
│   │   │   │   ├── thunks_c.h
│   │   │   │   ├── thunks_s.h
│   │   │   │   ├── timer.cxx
│   │   │   │   ├── tooltip.cxx
│   │   │   │   ├── tooltip.hxx
│   │   │   │   ├── triapi.cxx
│   │   │   │   ├── triapi.hxx
│   │   │   │   ├── unixctls.hxx
│   │   │   │   ├── unixtearoff.cxx
│   │   │   │   ├── vmem.cxx
│   │   │   │   ├── wndclass.cxx
│   │   │   │   ├── wraprect.cxx
│   │   │   │   └── wutils.cxx
│   │   │   ├── dbglite/
│   │   │   │   ├── dbglite.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── debug/
│   │   │   │   ├── _f3debug.h
│   │   │   │   ├── allocspy.cxx
│   │   │   │   ├── assert.cxx
│   │   │   │   ├── assertui.cxx
│   │   │   │   ├── dbgalloc.cxx
│   │   │   │   ├── dbgstk.cxx
│   │   │   │   ├── debug.cxx
│   │   │   │   ├── debugui.cxx
│   │   │   │   ├── f3debug.def
│   │   │   │   ├── f3debug.dlg
│   │   │   │   ├── f3debug.rc
│   │   │   │   ├── ffail.cxx
│   │   │   │   ├── headers.hxx
│   │   │   │   ├── heapmon.ico
│   │   │   │   ├── iwatch.cxx
│   │   │   │   ├── magic.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── meter.cxx
│   │   │   │   ├── othrthrd.cxx
│   │   │   │   ├── perftags.cxx
│   │   │   │   ├── resource.h
│   │   │   │   ├── simfail.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── viewer.cxx
│   │   │   │   └── ws.cxx
│   │   │   ├── debuglib/
│   │   │   │   ├── debuglib.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dlc/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── typenav.cxx
│   │   │   ├── include/
│   │   │   │   ├── always.h
│   │   │   │   ├── assoc.hxx
│   │   │   │   ├── atom.hxx
│   │   │   │   ├── atomtbl.hxx
│   │   │   │   ├── baseprot.hxx
│   │   │   │   ├── buffer.hxx
│   │   │   │   ├── buttutil.hxx
│   │   │   │   ├── cbufstr.hxx
│   │   │   │   ├── cdbase.hxx
│   │   │   │   ├── cdutil.hxx
│   │   │   │   ├── clsfac3.hxx
│   │   │   │   ├── color3d.hxx
│   │   │   │   ├── connect.hxx
│   │   │   │   ├── coredisp.h
│   │   │   │   ├── coreguid.h
│   │   │   │   ├── corerc.h
│   │   │   │   ├── cstr.hxx
│   │   │   │   ├── ctrlcnst.hxx
│   │   │   │   ├── ctrldisp.h
│   │   │   │   ├── ctrlutil.hxx
│   │   │   │   ├── datastm.hxx
│   │   │   │   ├── dithers.h
│   │   │   │   ├── dll.hxx
│   │   │   │   ├── empty.cxx
│   │   │   │   ├── f3debug.h
│   │   │   │   ├── f3util.hxx
│   │   │   │   ├── fatstg.hxx
│   │   │   │   ├── formsary.hxx
│   │   │   │   ├── hashatomtbl.hxx
│   │   │   │   ├── headers.hxx
│   │   │   │   ├── himetric.hxx
│   │   │   │   ├── htpvpv.hxx
│   │   │   │   ├── locks.hxx
│   │   │   │   ├── lsfuncwrap.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── markcode.hxx
│   │   │   │   ├── matrix.hxx
│   │   │   │   ├── mfmwrap.h
│   │   │   │   ├── msrating.hxx
│   │   │   │   ├── mstdwrap.h
│   │   │   │   ├── ncache.hxx
│   │   │   │   ├── ndump.hxx
│   │   │   │   ├── platrisc.h
│   │   │   │   ├── point.hxx
│   │   │   │   ├── pointuv.hxx
│   │   │   │   ├── privcid.h
│   │   │   │   ├── propns.hxx
│   │   │   │   ├── proputil.hxx
│   │   │   │   ├── qi_impl.h
│   │   │   │   ├── rect.hxx
│   │   │   │   ├── rostm.hxx
│   │   │   │   ├── scrollpin.hxx
│   │   │   │   ├── shell.h
│   │   │   │   ├── size.hxx
│   │   │   │   ├── sizeuv.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── strtype.hxx
│   │   │   │   ├── substm.hxx
│   │   │   │   ├── taskman.hxx
│   │   │   │   ├── tearoff.hxx
│   │   │   │   ├── themehlp.hxx
│   │   │   │   ├── timer.hxx
│   │   │   │   ├── transform.hxx
│   │   │   │   ├── typenav.hxx
│   │   │   │   ├── undo.hxx
│   │   │   │   ├── unicwrap.hxx
│   │   │   │   ├── unixtoff.hxx
│   │   │   │   ├── user32.hxx
│   │   │   │   ├── usp.hxx
│   │   │   │   ├── uwininet.h
│   │   │   │   ├── vmem.hxx
│   │   │   │   ├── vtable.hxx
│   │   │   │   ├── w4warn.h
│   │   │   │   ├── wintoff.hxx
│   │   │   │   ├── wrapdefs.h
│   │   │   │   ├── wrapfns.h
│   │   │   │   ├── xgdi.hxx
│   │   │   │   └── xgdiwrap.hxx
│   │   │   ├── misc/
│   │   │   │   ├── coreid.c
│   │   │   │   ├── coreidpr.c
│   │   │   │   ├── dbuuid.c
│   │   │   │   ├── docobj.c
│   │   │   │   ├── makefile
│   │   │   │   ├── multimon.c
│   │   │   │   ├── objextid.c
│   │   │   │   ├── sources
│   │   │   │   └── uuid16.c
│   │   │   ├── types/
│   │   │   │   ├── dataobj.pdl
│   │   │   │   ├── makefile
│   │   │   │   ├── return.pdl
│   │   │   │   └── types.pdl
│   │   │   ├── wrappers/
│   │   │   │   ├── comctl32.cxx
│   │   │   │   ├── comdlg32.cxx
│   │   │   │   ├── dynwrap.cxx
│   │   │   │   ├── hlink.cxx
│   │   │   │   ├── imgutil.cxx
│   │   │   │   ├── imm32.cxx
│   │   │   │   ├── inetcomm.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── msjava.cxx
│   │   │   │   ├── msls.cxx
│   │   │   │   ├── msrating.cxx
│   │   │   │   ├── oleaut32.cxx
│   │   │   │   ├── olepro32.cxx
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── shell32.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── theme.cxx
│   │   │   │   ├── unicwrap.cxx
│   │   │   │   ├── urlmon.cxx
│   │   │   │   ├── usp.cxx
│   │   │   │   ├── wininet.cxx
│   │   │   │   ├── winmm.cxx
│   │   │   │   └── winspool.cxx
│   │   │   └── dirs
│   │   ├── ctrl/
│   │   │   ├── base/
│   │   │   │   └── makefile
│   │   │   ├── dirs
│   │   │   └── project.inc
│   │   ├── dlay/
│   │   │   ├── dl/
│   │   │   │   ├── bookmark.cxx
│   │   │   │   ├── dbllink.cxx
│   │   │   │   ├── dbllink.hxx
│   │   │   │   ├── dlcursor.cxx
│   │   │   │   ├── dlcursor.hxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── dlaypch.hxx
│   │   │   │   ├── dlayrc.h
│   │   │   │   ├── empty.cxx
│   │   │   │   ├── fixedbmk.hxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── nile2std/
│   │   │   │   ├── async.cxx
│   │   │   │   ├── change.cxx
│   │   │   │   ├── coerce.cxx
│   │   │   │   ├── colinfo.cxx
│   │   │   │   ├── delete.cxx
│   │   │   │   ├── locate.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── newrow.cxx
│   │   │   │   ├── property.cxx
│   │   │   │   ├── rowhndl.cxx
│   │   │   │   ├── rowhndl.hxx
│   │   │   │   ├── rowset.cxx
│   │   │   │   ├── rowset.hxx
│   │   │   │   ├── scroll.cxx
│   │   │   │   ├── seek.cxx
│   │   │   │   ├── sources
│   │   │   │   └── stdevent.cxx
│   │   │   ├── dirs
│   │   │   └── w16dirs
│   │   ├── dxt/
│   │   │   ├── core/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── dxtrans.cpp
│   │   │   │   │   ├── dxtrans.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.cpp
│   │   │   │   ├── inc/
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── dassert.h
│   │   │   │   │   └── resource.h
│   │   │   │   ├── mscanner/
│   │   │   │   │   ├── _tarray.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mcoverage.cpp
│   │   │   │   │   ├── mcoverage.h
│   │   │   │   │   ├── mlinescan.cpp
│   │   │   │   │   ├── mlinescan.h
│   │   │   │   │   ├── mscanner2d.cpp
│   │   │   │   │   ├── mscanner2d.h
│   │   │   │   │   ├── mstroke.cpp
│   │   │   │   │   ├── mstroke.h
│   │   │   │   │   ├── msupport.h
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   └── sources
│   │   │   │   ├── rsrc/
│   │   │   │   │   ├── dxraster.rgs
│   │   │   │   │   ├── dxsurf.rgs
│   │   │   │   │   ├── dxt.bmp
│   │   │   │   │   ├── dxtfilter.rgs
│   │   │   │   │   ├── dxtfilterbehavior.rgs
│   │   │   │   │   ├── dxtfiltercollection.rgs
│   │   │   │   │   ├── dxtfilterfactory.rgs
│   │   │   │   │   ├── dxtrans.rc
│   │   │   │   │   ├── geo2d.rgs
│   │   │   │   │   ├── gradient.rgs
│   │   │   │   │   ├── label.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── scale.rgs
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── surfmod.rgs
│   │   │   │   │   ├── taskmgr.rgs
│   │   │   │   │   └── tranfact.rgs
│   │   │   │   ├── core.inc
│   │   │   │   └── dirs
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── proctexe.idl
│   │   │   │   └── sources
│   │   │   ├── msft/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── debughelpers.c
│   │   │   │   │   ├── dxtmsft.cpp
│   │   │   │   │   ├── dxtmsft.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── objmap1.cpp
│   │   │   │   │   ├── objmap2.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── inc/
│   │   │   │   │   ├── debughelpers.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── stdafx_common.h
│   │   │   │   ├── rsrc/
│   │   │   │   │   ├── alpha.rgs
│   │   │   │   │   ├── alphaimageloader.rgs
│   │   │   │   │   ├── barn.rgs
│   │   │   │   │   ├── barnopt.rgs
│   │   │   │   │   ├── blinds.rgs
│   │   │   │   │   ├── blindsopt.rgs
│   │   │   │   │   ├── checkerboard.rgs
│   │   │   │   │   ├── chroma.rgs
│   │   │   │   │   ├── coloradj.rgs
│   │   │   │   │   ├── colormanagement.rgs
│   │   │   │   │   ├── composit.rgs
│   │   │   │   │   ├── convolve.rgs
│   │   │   │   │   ├── crblur.rgs
│   │   │   │   │   ├── cremboss.rgs
│   │   │   │   │   ├── crengrav.rgs
│   │   │   │   │   ├── dropshadow.rgs
│   │   │   │   │   ├── dxt.bmp
│   │   │   │   │   ├── dxtmsft.rc
│   │   │   │   │   ├── dxtwipe.rgs
│   │   │   │   │   ├── fade.rgs
│   │   │   │   │   ├── glow.rgs
│   │   │   │   │   ├── graddsp.rgs
│   │   │   │   │   ├── gradientwipe.rgs
│   │   │   │   │   ├── image.rgs
│   │   │   │   │   ├── inset.rgs
│   │   │   │   │   ├── insetopt.rgs
│   │   │   │   │   ├── iris.rgs
│   │   │   │   │   ├── irisopt.rgs
│   │   │   │   │   ├── light.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── maskfilter.rgs
│   │   │   │   │   ├── matrix.rgs
│   │   │   │   │   ├── motionblur.rgs
│   │   │   │   │   ├── pixelate.rgs
│   │   │   │   │   ├── randombars.rgs
│   │   │   │   │   ├── randomdissolve.rgs
│   │   │   │   │   ├── redirect.rgs
│   │   │   │   │   ├── revealtrans.rgs
│   │   │   │   │   ├── rwipe.rgs
│   │   │   │   │   ├── rwipeopt.rgs
│   │   │   │   │   ├── shadow.rgs
│   │   │   │   │   ├── slide.rgs
│   │   │   │   │   ├── slideopt.rgs
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spiral.rgs
│   │   │   │   │   ├── spiralopt.rgs
│   │   │   │   │   ├── stretch.rgs
│   │   │   │   │   ├── stretchopt.rgs
│   │   │   │   │   ├── strips.rgs
│   │   │   │   │   ├── wave.rgs
│   │   │   │   │   ├── wheel.rgs
│   │   │   │   │   ├── zigzag.rgs
│   │   │   │   │   └── zigzagopt.rgs
│   │   │   │   ├── src/
│   │   │   │   │   ├── alpha.cpp
│   │   │   │   │   ├── alpha.h
│   │   │   │   │   ├── alphaimageloader.cpp
│   │   │   │   │   ├── alphaimageloader.h
│   │   │   │   │   ├── barn.cpp
│   │   │   │   │   ├── barn.h
│   │   │   │   │   ├── blinds.cpp
│   │   │   │   │   ├── blinds.h
│   │   │   │   │   ├── checkerboard.cpp
│   │   │   │   │   ├── checkerboard.h
│   │   │   │   │   ├── chroma.cpp
│   │   │   │   │   ├── chroma.h
│   │   │   │   │   ├── coloradj.cpp
│   │   │   │   │   ├── coloradj.h
│   │   │   │   │   ├── colormanagement.cpp
│   │   │   │   │   ├── colormanagement.h
│   │   │   │   │   ├── composit.cpp
│   │   │   │   │   ├── composit.h
│   │   │   │   │   ├── convolve.cpp
│   │   │   │   │   ├── convolve.h
│   │   │   │   │   ├── crblur.cpp
│   │   │   │   │   ├── crblur.h
│   │   │   │   │   ├── dropshadow.cpp
│   │   │   │   │   ├── dropshadow.h
│   │   │   │   │   ├── dxtwipe.cpp
│   │   │   │   │   ├── dxtwipe.h
│   │   │   │   │   ├── dynarray.h
│   │   │   │   │   ├── fade.cpp
│   │   │   │   │   ├── fade.h
│   │   │   │   │   ├── filterhelpers.cpp
│   │   │   │   │   ├── filterhelpers.h
│   │   │   │   │   ├── glow.cpp
│   │   │   │   │   ├── glow.h
│   │   │   │   │   ├── graddsp.cpp
│   │   │   │   │   ├── graddsp.h
│   │   │   │   │   ├── gridbase.cpp
│   │   │   │   │   ├── gridbase.h
│   │   │   │   │   ├── guids.c
│   │   │   │   │   ├── image.cpp
│   │   │   │   │   ├── image.h
│   │   │   │   │   ├── inset.cpp
│   │   │   │   │   ├── inset.h
│   │   │   │   │   ├── iris.cpp
│   │   │   │   │   ├── iris.h
│   │   │   │   │   ├── light.cpp
│   │   │   │   │   ├── light.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── maskfilter.cpp
│   │   │   │   │   ├── maskfilter.h
│   │   │   │   │   ├── matrix.cpp
│   │   │   │   │   ├── matrix.h
│   │   │   │   │   ├── motionblur.cpp
│   │   │   │   │   ├── motionblur.h
│   │   │   │   │   ├── pixelate.cpp
│   │   │   │   │   ├── pixelate.h
│   │   │   │   │   ├── randombars.cpp
│   │   │   │   │   ├── randombars.h
│   │   │   │   │   ├── randomdissolve.cpp
│   │   │   │   │   ├── randomdissolve.h
│   │   │   │   │   ├── redirect.cpp
│   │   │   │   │   ├── redirect.h
│   │   │   │   │   ├── revealtrans.cpp
│   │   │   │   │   ├── revealtrans.h
│   │   │   │   │   ├── rwipe.cpp
│   │   │   │   │   ├── rwipe.h
│   │   │   │   │   ├── shadow.cpp
│   │   │   │   │   ├── shadow.h
│   │   │   │   │   ├── slide.cpp
│   │   │   │   │   ├── slide.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spiral.cpp
│   │   │   │   │   ├── spiral.h
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── stretch.cpp
│   │   │   │   │   ├── stretch.h
│   │   │   │   │   ├── strips.cpp
│   │   │   │   │   ├── strips.h
│   │   │   │   │   ├── wave.cpp
│   │   │   │   │   ├── wave.h
│   │   │   │   │   ├── wheel.cpp
│   │   │   │   │   ├── wheel.h
│   │   │   │   │   ├── zigzag.cpp
│   │   │   │   │   └── zigzag.h
│   │   │   │   ├── dirs
│   │   │   │   ├── msft.inc
│   │   │   │   └── progidchanges.htm
│   │   │   ├── proctexe/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── proctexe.cpp
│   │   │   │   │   ├── proctexe.def
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── rsrc/
│   │   │   │   │   ├── additive.rgs
│   │   │   │   │   ├── dxt.bmp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── proctexe.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── src/
│   │   │   │   │   ├── additive.cpp
│   │   │   │   │   ├── additive.h
│   │   │   │   │   ├── defines.h
│   │   │   │   │   ├── guids.c
│   │   │   │   │   ├── iutility.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mmx.cpp
│   │   │   │   │   ├── mmx.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tables.cpp
│   │   │   │   │   ├── urlarchv.cpp
│   │   │   │   │   ├── urlarchv.h
│   │   │   │   │   └── utility.h
│   │   │   │   ├── dirs
│   │   │   │   └── proctexe.inc
│   │   │   ├── uuid/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── edit/
│   │   │   ├── autourl.cxx
│   │   │   ├── autourl.hxx
│   │   │   ├── blockcmd.cxx
│   │   │   ├── blockcmd.hxx
│   │   │   ├── cartrack.cxx
│   │   │   ├── cartrack.hxx
│   │   │   ├── charcmd.cxx
│   │   │   ├── charcmd.hxx
│   │   │   ├── copycmd.cxx
│   │   │   ├── copycmd.hxx
│   │   │   ├── ctltrack.cxx
│   │   │   ├── ctltrack.hxx
│   │   │   ├── cutcmd.cxx
│   │   │   ├── cutcmd.hxx
│   │   │   ├── delcmd.cxx
│   │   │   ├── delcmd.hxx
│   │   │   ├── dlgcmd.cxx
│   │   │   ├── dlgcmd.hxx
│   │   │   ├── dlghelpr.cxx
│   │   │   ├── dlghelpr.h
│   │   │   ├── dlghelpr.rgs
│   │   │   ├── dlgshlpr.rgs
│   │   │   ├── dllmap.c
│   │   │   ├── edadorn.cxx
│   │   │   ├── edadorn.hxx
│   │   │   ├── edcmd.cxx
│   │   │   ├── edcmd.hxx
│   │   │   ├── edtrack.cxx
│   │   │   ├── edtrack.hxx
│   │   │   ├── edundo.cxx
│   │   │   ├── edundo.hxx
│   │   │   ├── edutil.cxx
│   │   │   ├── edutil.hxx
│   │   │   ├── fontname.rgs
│   │   │   ├── formcmd.cxx
│   │   │   ├── formcmd.hxx
│   │   │   ├── hatch.bmp
│   │   │   ├── htmled.cxx
│   │   │   ├── htmled.hxx
│   │   │   ├── htmled.rgs
│   │   │   ├── ime.cxx
│   │   │   ├── ime.hxx
│   │   │   ├── imedesgn.cxx
│   │   │   ├── imedesgn.hxx
│   │   │   ├── inscmd.cxx
│   │   │   ├── inscmd.hxx
│   │   │   ├── isclist.cxx
│   │   │   ├── iscsa.h
│   │   │   ├── libmain.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── misccmd.cxx
│   │   │   ├── misccmd.hxx
│   │   │   ├── mshtmled.cxx
│   │   │   ├── mshtmled.def
│   │   │   ├── mshtmled.hxx
│   │   │   ├── mshtmled.rc
│   │   │   ├── mshtmled.rgs
│   │   │   ├── newfile2.txt
│   │   │   ├── optshold.idl
│   │   │   ├── optshold.rc
│   │   │   ├── pastecmd.cxx
│   │   │   ├── pastecmd.hxx
│   │   │   ├── resource.h
│   │   │   ├── selcmd.cxx
│   │   │   ├── selcmd.hxx
│   │   │   ├── selecth.bmp
│   │   │   ├── selectv.bmp
│   │   │   ├── selman.cxx
│   │   │   ├── selman.hxx
│   │   │   ├── selman.rgs
│   │   │   ├── selserv.cxx
│   │   │   ├── selserv.hxx
│   │   │   ├── selstate.hxx
│   │   │   ├── seltrack.bmp
│   │   │   ├── seltrack.cxx
│   │   │   ├── seltrack.hxx
│   │   │   ├── sload.cxx
│   │   │   ├── sload.hxx
│   │   │   ├── sources
│   │   │   ├── stdafx.cxx
│   │   │   ├── stdafx.h
│   │   │   ├── unix.sed
│   │   │   ├── unixrgs.sed
│   │   │   └── winres.h
│   │   ├── editres/
│   │   │   ├── abspos.gif
│   │   │   ├── area.gif
│   │   │   ├── br.gif
│   │   │   ├── centeralign.gif
│   │   │   ├── comment.gif
│   │   │   ├── comments.gif
│   │   │   ├── dialogs.dh
│   │   │   ├── dlg.pl
│   │   │   ├── dlg.sed
│   │   │   ├── edbook.dlg
│   │   │   ├── edlink.dlg
│   │   │   ├── forchar.dlg
│   │   │   ├── insimage.dlg
│   │   │   ├── leftalign.gif
│   │   │   ├── libmain.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mshtmled.def
│   │   │   ├── mshtmler.rc
│   │   │   ├── palette.gif
│   │   │   ├── rightalign.gif
│   │   │   ├── script.gif
│   │   │   ├── sources
│   │   │   ├── style.gif
│   │   │   ├── unknown.gif
│   │   │   └── wordbreak.gif
│   │   ├── edutil/
│   │   │   ├── edcom.cxx
│   │   │   ├── edcom.hxx
│   │   │   ├── edevent.cxx
│   │   │   ├── edevent.hxx
│   │   │   ├── edptr.cxx
│   │   │   ├── edptr.hxx
│   │   │   ├── edunhlpr.cxx
│   │   │   ├── edunhlpr.hxx
│   │   │   ├── edunits.cxx
│   │   │   ├── edunits.hxx
│   │   │   ├── flatptr.cxx
│   │   │   ├── flatptr.hxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── stdafx.h
│   │   ├── f3/
│   │   │   ├── dll/
│   │   │   │   ├── dllmap.c
│   │   │   │   ├── dllreg.cxx
│   │   │   │   ├── factory.cxx
│   │   │   │   ├── forms3.def
│   │   │   │   ├── hook.cxx
│   │   │   │   ├── libmain.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dload/
│   │   │   │   ├── comctl32.c
│   │   │   │   ├── comdlg32.c
│   │   │   │   ├── dload.h
│   │   │   │   ├── hlink.c
│   │   │   │   ├── imgutil.c
│   │   │   │   ├── imm32.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mpr.c
│   │   │   │   ├── msjava.c
│   │   │   │   ├── msrating.c
│   │   │   │   ├── oleaut32.c
│   │   │   │   ├── pch.h
│   │   │   │   ├── shell32.c
│   │   │   │   ├── sources
│   │   │   │   ├── urlmon.c
│   │   │   │   ├── usp10.c
│   │   │   │   ├── uxtheme.c
│   │   │   │   └── wininet.c
│   │   │   ├── htmlpad/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── exe/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── padexe.cxx
│   │   │   │   │   ├── padexe.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── p6cnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── 2dsite.bmp
│   │   │   │   ├── afxres.h
│   │   │   │   ├── allstrs.ico
│   │   │   │   ├── arrow.bmp
│   │   │   │   ├── base.js
│   │   │   │   ├── buildid.hxx
│   │   │   │   ├── cenum.cxx
│   │   │   │   ├── chsfld.cpp
│   │   │   │   ├── chsfld.h
│   │   │   │   ├── clsfld.ico
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmap.c
│   │   │   │   ├── frmsite.bmp
│   │   │   │   ├── htmlpad.def
│   │   │   │   ├── htmlpad.map
│   │   │   │   ├── initguid.h
│   │   │   │   ├── mapi.cxx
│   │   │   │   ├── msg.cfg
│   │   │   │   ├── msg.hxx
│   │   │   │   ├── msgaddr.cxx
│   │   │   │   ├── msgcidx.cxx
│   │   │   │   ├── msgcidx.h
│   │   │   │   ├── msgdoc.cxx
│   │   │   │   ├── msgerr.cxx
│   │   │   │   ├── msgerr.hxx
│   │   │   │   ├── msgform.h
│   │   │   │   ├── msgguid.cxx
│   │   │   │   ├── msgguid.h
│   │   │   │   ├── msghost.cxx
│   │   │   │   ├── msgreg.cxx
│   │   │   │   ├── msgreply.cxx
│   │   │   │   ├── msgtool.bmp
│   │   │   │   ├── msgtripl.cxx
│   │   │   │   ├── msgtripl.hxx
│   │   │   │   ├── msgutil.cxx
│   │   │   │   ├── msgvwsnk.cxx
│   │   │   │   ├── msgwnd.cxx
│   │   │   │   ├── openfld.ico
│   │   │   │   ├── p6cnt.cxx
│   │   │   │   ├── pad.hxx
│   │   │   │   ├── pad.odl
│   │   │   │   ├── pad.rc
│   │   │   │   ├── pad.rc2
│   │   │   │   ├── pad.rcv
│   │   │   │   ├── pad_wrap.c
│   │   │   │   ├── padauto.cxx
│   │   │   │   ├── padbox.cxx
│   │   │   │   ├── padbsc.cxx
│   │   │   │   ├── padconst.cxx
│   │   │   │   ├── paddebug.cxx
│   │   │   │   ├── paddebug.hxx
│   │   │   │   ├── paddisp.h
│   │   │   │   ├── paddoc.cxx
│   │   │   │   ├── padfact.cxx
│   │   │   │   ├── padfmt.bmp
│   │   │   │   ├── padframe.cxx
│   │   │   │   ├── padguid.cxx
│   │   │   │   ├── padhead.hxx
│   │   │   │   ├── padicon.ico
│   │   │   │   ├── padmain.cxx
│   │   │   │   ├── padole.cxx
│   │   │   │   ├── padrc.h
│   │   │   │   ├── padrc2.h
│   │   │   │   ├── padreg.cxx
│   │   │   │   ├── padscrub.cxx
│   │   │   │   ├── padsend.cxx
│   │   │   │   ├── padsite.cxx
│   │   │   │   ├── padsmall.ico
│   │   │   │   ├── padssite.cxx
│   │   │   │   ├── padstd.bmp
│   │   │   │   ├── padtool.bmp
│   │   │   │   ├── padurl.cxx
│   │   │   │   ├── padws.cxx
│   │   │   │   ├── privacy.cxx
│   │   │   │   ├── privacy.hxx
│   │   │   │   ├── rootfld.ico
│   │   │   │   ├── scripter.cxx
│   │   │   │   ├── scripter.hxx
│   │   │   │   ├── send.bmp
│   │   │   │   ├── stdenum.cxx
│   │   │   │   ├── testevnt.hxx
│   │   │   │   ├── textsite.bmp
│   │   │   │   ├── thread.hxx
│   │   │   │   ├── trident.bmp
│   │   │   │   ├── tvdlg.h
│   │   │   │   ├── tvnode.cpp
│   │   │   │   └── tvstack.h
│   │   │   ├── include/
│   │   │   │   ├── hook.hxx
│   │   │   │   └── trirt.h
│   │   │   ├── rsrc/
│   │   │   │   ├── about.moz
│   │   │   │   ├── access.ico
│   │   │   │   ├── authfla.gif
│   │   │   │   ├── back.bmp
│   │   │   │   ├── backgrnd.jpg
│   │   │   │   ├── backgrnd.ppg
│   │   │   │   ├── blank.htm
│   │   │   │   ├── cforms.ico
│   │   │   │   ├── chkbox.bmp
│   │   │   │   ├── clouds.gif
│   │   │   │   ├── cmbobx.bmp
│   │   │   │   ├── cmdbtn.bmp
│   │   │   │   ├── connto.ico
│   │   │   │   ├── cross.bmp
│   │   │   │   ├── csimtool.bmp
│   │   │   │   ├── dialogs.dh
│   │   │   │   ├── dither.bmp
│   │   │   │   ├── dlg.pl
│   │   │   │   ├── dlg.sed
│   │   │   │   ├── dmyctrl.bmp
│   │   │   │   ├── docsec.ppg
│   │   │   │   ├── east.cur
│   │   │   │   ├── edbook.dlg
│   │   │   │   ├── edlink.dlg
│   │   │   │   ├── finding.ico
│   │   │   │   ├── folder_c.ico
│   │   │   │   ├── folder_o.ico
│   │   │   │   ├── forback.dlg
│   │   │   │   ├── forchar.dlg
│   │   │   │   ├── form.bmp
│   │   │   │   ├── forms3r.rc
│   │   │   │   ├── forpage.dlg
│   │   │   │   ├── forpar.dlg
│   │   │   │   ├── genpage.dlg
│   │   │   │   ├── gobook.dlg
│   │   │   │   ├── grpbox.bmp
│   │   │   │   ├── hatch.bmp
│   │   │   │   ├── hibeam.cur
│   │   │   │   ├── hlnocach.cur
│   │   │   │   ├── hlwait.cur
│   │   │   │   ├── html.bmp
│   │   │   │   ├── html.ico
│   │   │   │   ├── hyperlnk.cur
│   │   │   │   ├── image.bmp
│   │   │   │   ├── insimage.dlg
│   │   │   │   ├── insmarq.dlg
│   │   │   │   ├── internet.ico
│   │   │   │   ├── label.bmp
│   │   │   │   ├── lstbox.bmp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── missing.bmp
│   │   │   │   ├── mpc.bmp
│   │   │   │   ├── ne.cur
│   │   │   │   ├── newgroup.bmp
│   │   │   │   ├── news.ico
│   │   │   │   ├── noicon.ico
│   │   │   │   ├── nomove2d.cur
│   │   │   │   ├── nomoveh.cur
│   │   │   │   ├── nomovev.cur
│   │   │   │   ├── north.cur
│   │   │   │   ├── notload.bmp
│   │   │   │   ├── nw.cur
│   │   │   │   ├── optbtn.bmp
│   │   │   │   ├── pagesel.bmp
│   │   │   │   ├── palette.bmp
│   │   │   │   ├── pgstup16.dlg
│   │   │   │   ├── rc.sed
│   │   │   │   ├── rc_find.ico
│   │   │   │   ├── rc_frame.ico
│   │   │   │   ├── rc_gif.ico
│   │   │   │   ├── rc_goto.ico
│   │   │   │   ├── rc_home.ico
│   │   │   │   ├── rc_html.ico
│   │   │   │   ├── rc_jpeg.ico
│   │   │   │   ├── rc_o_adv.ico
│   │   │   │   ├── rc_o_app.ico
│   │   │   │   ├── rc_sec.ico
│   │   │   │   ├── rc_u_ft.ico
│   │   │   │   ├── receive.ico
│   │   │   │   ├── replace.dlg
│   │   │   │   ├── repost.htm
│   │   │   │   ├── resizecol.cur
│   │   │   │   ├── resizerow.cur
│   │   │   │   ├── sdv16.rc
│   │   │   │   ├── se.cur
│   │   │   │   ├── security.gif
│   │   │   │   ├── selbar.cur
│   │   │   │   ├── selectcell.cur
│   │   │   │   ├── selectcell_rtl.cur
│   │   │   │   ├── selectcolumn.cur
│   │   │   │   ├── selectrow.cur
│   │   │   │   ├── selectrow_rtl.cur
│   │   │   │   ├── selfreg.inx
│   │   │   │   ├── seltool.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── south.cur
│   │   │   │   ├── spinbtn.bmp
│   │   │   │   ├── sw.cur
│   │   │   │   ├── taborder.dlg
│   │   │   │   ├── tb_fmt.bmp
│   │   │   │   ├── tb_std.bmp
│   │   │   │   ├── thkhatch.bmp
│   │   │   │   ├── togbtn.bmp
│   │   │   │   ├── txtbox.bmp
│   │   │   │   ├── unixdialogs.dh
│   │   │   │   ├── unixdlg.sed
│   │   │   │   ├── unknown.bmp
│   │   │   │   ├── urlfile.ico
│   │   │   │   ├── vrml.ico
│   │   │   │   ├── vscroll.bmp
│   │   │   │   ├── waves.gif
│   │   │   │   ├── west.cur
│   │   │   │   ├── white.gif
│   │   │   │   ├── zoom.dlg
│   │   │   │   ├── zoomdown.gif
│   │   │   │   └── zoomup.gif
│   │   │   ├── tlb/
│   │   │   │   ├── makefile
│   │   │   │   ├── mshtmtlb.rc
│   │   │   │   └── sources
│   │   │   ├── trirt/
│   │   │   │   ├── critsec.cxx
│   │   │   │   ├── dbgstk.cxx
│   │   │   │   ├── dllmain.cxx
│   │   │   │   ├── dllmain1.cxx
│   │   │   │   ├── dllmain2.cxx
│   │   │   │   ├── dllmain3.cxx
│   │   │   │   ├── dllmain4.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── sbheap.c
│   │   │   │   ├── sources
│   │   │   │   ├── strutil.cxx
│   │   │   │   ├── trirt0.c
│   │   │   │   └── winheap.h
│   │   │   └── dirs
│   │   ├── intl/
│   │   │   ├── fontlinkcore/
│   │   │   │   ├── fontlinkcf.cxx
│   │   │   │   ├── fontlinkcf.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── unicoderanges.cxx
│   │   │   │   └── unicoderanges.hxx
│   │   │   ├── idl/
│   │   │   │   ├── fontlink.idl
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── fontlinkcore.hxx
│   │   │   │   └── intlcore.hxx
│   │   │   ├── intlcore/
│   │   │   │   ├── altfont.cxx
│   │   │   │   ├── altfont.hxx
│   │   │   │   ├── codepage.hxx
│   │   │   │   ├── fontcoverage.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── multilang.cxx
│   │   │   │   ├── multilang.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── unicodescripts.hxx
│   │   │   │   ├── unipart.cxx
│   │   │   │   ├── unipart.hxx
│   │   │   │   ├── unisid.cxx
│   │   │   │   └── unisid.hxx
│   │   │   ├── dirs
│   │   │   └── intl.inc
│   │   ├── other/
│   │   │   ├── hta/
│   │   │   │   ├── headers.hxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mshta.rc
│   │   │   │   └── sources
│   │   │   ├── htmlapp/
│   │   │   │   ├── app.cxx
│   │   │   │   ├── app.hxx
│   │   │   │   ├── app.rc
│   │   │   │   ├── app.rc2
│   │   │   │   ├── appicon.ico
│   │   │   │   ├── apprc.h
│   │   │   │   ├── apprc2.h
│   │   │   │   ├── appsmall.ico
│   │   │   │   ├── client.cxx
│   │   │   │   ├── client.hxx
│   │   │   │   ├── factory.cxx
│   │   │   │   ├── factory.hxx
│   │   │   │   ├── frame.cxx
│   │   │   │   ├── frame.hxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.hxx
│   │   │   │   ├── peerfact.cxx
│   │   │   │   ├── peerfact.hxx
│   │   │   │   ├── peers.cxx
│   │   │   │   ├── peers.hxx
│   │   │   │   ├── regkey.cxx
│   │   │   │   ├── regkey.hxx
│   │   │   │   ├── server.cxx
│   │   │   │   ├── server.hxx
│   │   │   │   ├── site.cxx
│   │   │   │   └── sources
│   │   │   ├── htmldlg/
│   │   │   │   ├── dlgframe.cxx
│   │   │   │   ├── dlgmodel.cxx
│   │   │   │   ├── dlgsink.cxx
│   │   │   │   ├── dlgsite.cxx
│   │   │   │   ├── htmldlg.cxx
│   │   │   │   ├── htmldlg.hxx
│   │   │   │   ├── htmldlg.pdl
│   │   │   │   ├── htmlpop.cxx
│   │   │   │   ├── htmlpop.hxx
│   │   │   │   ├── htmlpop.pdl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── modeless.cxx
│   │   │   │   ├── popframe.cxx
│   │   │   │   ├── popsite.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── unixmodeless.cxx
│   │   │   │   └── unixmodeless.hxx
│   │   │   ├── include/
│   │   │   │   ├── empty.cxx
│   │   │   │   ├── framet.h
│   │   │   │   ├── frameweboc.hxx
│   │   │   │   ├── headers.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── otherrc.h
│   │   │   │   ├── othrdisp.h
│   │   │   │   ├── othrguid.h
│   │   │   │   ├── sources
│   │   │   │   ├── weboc.hxx
│   │   │   │   └── webocutil.h
│   │   │   ├── misc/
│   │   │   │   ├── browsersvc.cxx
│   │   │   │   ├── framet.cxx
│   │   │   │   ├── frameweboc.cxx
│   │   │   │   ├── hlinkfrm.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── otherid.c
│   │   │   │   ├── othridpr.c
│   │   │   │   ├── sources
│   │   │   │   ├── weboc.cxx
│   │   │   │   └── webocutil.cxx
│   │   │   ├── moniker/
│   │   │   │   ├── abtprot.cxx
│   │   │   │   ├── abtprot.hxx
│   │   │   │   ├── mailprot.cxx
│   │   │   │   ├── mailprot.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── resprot.cxx
│   │   │   │   ├── resprot.hxx
│   │   │   │   ├── shelprot.cxx
│   │   │   │   ├── simgprot.cxx
│   │   │   │   ├── simgprot.hxx
│   │   │   │   ├── sources
│   │   │   │   └── unixprot.cxx
│   │   │   ├── proppage/
│   │   │   │   ├── allpage.cxx
│   │   │   │   ├── allpage.hxx
│   │   │   │   ├── commit.cxx
│   │   │   │   ├── commit.hxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── project.inc
│   │   ├── site/
│   │   │   ├── acc/
│   │   │   │   ├── accanch.cxx
│   │   │   │   ├── accanch.hxx
│   │   │   │   ├── accarea.cxx
│   │   │   │   ├── accarea.hxx
│   │   │   │   ├── accbase.cxx
│   │   │   │   ├── accbase.hxx
│   │   │   │   ├── accbhave.cxx
│   │   │   │   ├── accbhave.hxx
│   │   │   │   ├── accbody.cxx
│   │   │   │   ├── accbody.hxx
│   │   │   │   ├── accbtn.cxx
│   │   │   │   ├── accbtn.hxx
│   │   │   │   ├── acccheck.cxx
│   │   │   │   ├── acccheck.hxx
│   │   │   │   ├── accedit.cxx
│   │   │   │   ├── accedit.hxx
│   │   │   │   ├── accelem.cxx
│   │   │   │   ├── accelem.hxx
│   │   │   │   ├── accfile.cxx
│   │   │   │   ├── accfile.hxx
│   │   │   │   ├── accframe.cxx
│   │   │   │   ├── accframe.hxx
│   │   │   │   ├── acchdrs.hxx
│   │   │   │   ├── accimg.cxx
│   │   │   │   ├── accimg.hxx
│   │   │   │   ├── accinimg.cxx
│   │   │   │   ├── accinimg.hxx
│   │   │   │   ├── accmarq.cxx
│   │   │   │   ├── accmarq.hxx
│   │   │   │   ├── accobj.cxx
│   │   │   │   ├── accobj.hxx
│   │   │   │   ├── accpswrd.hxx
│   │   │   │   ├── accradio.cxx
│   │   │   │   ├── accradio.hxx
│   │   │   │   ├── accsel.cxx
│   │   │   │   ├── accsel.hxx
│   │   │   │   ├── acctab.cxx
│   │   │   │   ├── acctab.hxx
│   │   │   │   ├── acctable.cxx
│   │   │   │   ├── acctable.hxx
│   │   │   │   ├── accutil.cxx
│   │   │   │   ├── accutil.hxx
│   │   │   │   ├── accwind.cxx
│   │   │   │   ├── accwind.hxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── base/
│   │   │   │   ├── attr.cxx
│   │   │   │   ├── avundo.cxx
│   │   │   │   ├── avundo.hxx
│   │   │   │   ├── bindhost.cxx
│   │   │   │   ├── breaker.cxx
│   │   │   │   ├── breaker.hxx
│   │   │   │   ├── chnglog.cxx
│   │   │   │   ├── chnglog.hxx
│   │   │   │   ├── csite.cxx
│   │   │   │   ├── csite.hxx
│   │   │   │   ├── ctxmenu.cxx
│   │   │   │   ├── cutil.cxx
│   │   │   │   ├── cutil.hxx
│   │   │   │   ├── debugger.cxx
│   │   │   │   ├── debugger.hxx
│   │   │   │   ├── debugwindow.idl
│   │   │   │   ├── debugwindowguids.c
│   │   │   │   ├── dispserv.cxx
│   │   │   │   ├── dispserv.hxx
│   │   │   │   ├── docdata.cxx
│   │   │   │   ├── docglbs.hxx
│   │   │   │   ├── doclyout.cxx
│   │   │   │   ├── dom.cxx
│   │   │   │   ├── dom.hxx
│   │   │   │   ├── dragdrop.hxx
│   │   │   │   ├── drawinfo.hxx
│   │   │   │   ├── dump.cxx
│   │   │   │   ├── edrouter.cxx
│   │   │   │   ├── edrouter.hxx
│   │   │   │   ├── elemdb.cxx
│   │   │   │   ├── elemdb.hxx
│   │   │   │   ├── element.cxx
│   │   │   │   ├── element.hxx
│   │   │   │   ├── element2.cxx
│   │   │   │   ├── element3.cxx
│   │   │   │   ├── elementp.cxx
│   │   │   │   ├── elementp.hxx
│   │   │   │   ├── elemlyt.cxx
│   │   │   │   ├── fframe.cxx
│   │   │   │   ├── fframe.hxx
│   │   │   │   ├── folectrl.cxx
│   │   │   │   ├── formats.cxx
│   │   │   │   ├── formcoll.cxx
│   │   │   │   ├── formkrnl.cxx
│   │   │   │   ├── formkrnl.hxx
│   │   │   │   ├── formmso.cxx
│   │   │   │   ├── fpersist.cxx
│   │   │   │   ├── fpropdlg.cxx
│   │   │   │   ├── fscroll.cxx
│   │   │   │   ├── getid.cxx
│   │   │   │   ├── grab.cxx
│   │   │   │   ├── gsecdn16.cxx
│   │   │   │   ├── hedelems.cxx
│   │   │   │   ├── hedelems.hxx
│   │   │   │   ├── history.cxx
│   │   │   │   ├── hlink.cxx
│   │   │   │   ├── htc.cxx
│   │   │   │   ├── htc.hxx
│   │   │   │   ├── inplace.cxx
│   │   │   │   ├── ipwnd.cxx
│   │   │   │   ├── jsprot.cxx
│   │   │   │   ├── jsprot.hxx
│   │   │   │   ├── krnldisp.cxx
│   │   │   │   ├── krnlundo.cxx
│   │   │   │   ├── krnlundo.hxx
│   │   │   │   ├── logmgr.cxx
│   │   │   │   ├── logmgr.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── markup.cxx
│   │   │   │   ├── markup.hxx
│   │   │   │   ├── markupctx.cxx
│   │   │   │   ├── markupctx.hxx
│   │   │   │   ├── markupundo.cxx
│   │   │   │   ├── markupundo.hxx
│   │   │   │   ├── meta.cxx
│   │   │   │   ├── metarefresh.cxx
│   │   │   │   ├── mshtmsvr.cxx
│   │   │   │   ├── mshtmsvr.hxx
│   │   │   │   ├── notify.cxx
│   │   │   │   ├── notify.hxx
│   │   │   │   ├── omdoc.cxx
│   │   │   │   ├── optnobj.cxx
│   │   │   │   ├── optshold.cxx
│   │   │   │   ├── optshold.hxx
│   │   │   │   ├── paint.cxx
│   │   │   │   ├── peer.cxx
│   │   │   │   ├── peer.hxx
│   │   │   │   ├── peerdoc.cxx
│   │   │   │   ├── peerelem.cxx
│   │   │   │   ├── peerfact.cxx
│   │   │   │   ├── peerfact.hxx
│   │   │   │   ├── peermarkup.cxx
│   │   │   │   ├── peermgr.cxx
│   │   │   │   ├── peermgr.hxx
│   │   │   │   ├── peermisc.cxx
│   │   │   │   ├── peersite.cxx
│   │   │   │   ├── peerurlmap.cxx
│   │   │   │   ├── peerurlmap.hxx
│   │   │   │   ├── peerxtag.cxx
│   │   │   │   ├── peerxtag.hxx
│   │   │   │   ├── perhist.cxx
│   │   │   │   ├── perhist.hxx
│   │   │   │   ├── privacy.cxx
│   │   │   │   ├── privacy.hxx
│   │   │   │   ├── progsink.cxx
│   │   │   │   ├── progsink.hxx
│   │   │   │   ├── recalchost.cxx
│   │   │   │   ├── rootelem.cxx
│   │   │   │   ├── rootelem.hxx
│   │   │   │   ├── rtftohtm.cxx
│   │   │   │   ├── rtftohtm.hxx
│   │   │   │   ├── saver.cxx
│   │   │   │   ├── saver.hxx
│   │   │   │   ├── scollect.cxx
│   │   │   │   ├── script.hxx
│   │   │   │   ├── secmgr.cxx
│   │   │   │   ├── security.cxx
│   │   │   │   ├── selecobj.cxx
│   │   │   │   ├── selecobj.hxx
│   │   │   │   ├── sholder.cxx
│   │   │   │   ├── sholder.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── stable.cxx
│   │   │   │   ├── stdform.cxx
│   │   │   │   ├── sui.cxx
│   │   │   │   ├── tempfile.cxx
│   │   │   │   ├── tempfile.hxx
│   │   │   │   ├── treeiter.cxx
│   │   │   │   ├── treeiter.hxx
│   │   │   │   ├── treenode.cxx
│   │   │   │   ├── treeserv.cxx
│   │   │   │   ├── unitmeas.cxx
│   │   │   │   ├── unitmeas.hxx
│   │   │   │   ├── unixbase.cxx
│   │   │   │   ├── unknown.cxx
│   │   │   │   ├── unknownp.cxx
│   │   │   │   ├── unknownp.hxx
│   │   │   │   ├── updsink.hxx
│   │   │   │   ├── urlcomp.cxx
│   │   │   │   ├── verifycallstack.cxx
│   │   │   │   ├── verifycallstack.hxx
│   │   │   │   ├── viewserv.cxx
│   │   │   │   ├── window.cxx
│   │   │   │   ├── window.hxx
│   │   │   │   ├── window2.cxx
│   │   │   │   ├── wscript.cxx
│   │   │   │   ├── wsmgr.cxx
│   │   │   │   ├── xbag.cxx
│   │   │   │   └── xbag.hxx
│   │   │   ├── builtin/
│   │   │   │   ├── btnhlper.cxx
│   │   │   │   ├── btnhlper.hxx
│   │   │   │   ├── eoption.cxx
│   │   │   │   ├── eoption.hxx
│   │   │   │   ├── eselect.cxx
│   │   │   │   ├── eselect.hxx
│   │   │   │   ├── hisvenc.cxx
│   │   │   │   ├── hisvenc.hxx
│   │   │   │   ├── imganim.cxx
│   │   │   │   ├── imganim.hxx
│   │   │   │   ├── imgelem.cxx
│   │   │   │   ├── imgelem.hxx
│   │   │   │   ├── imghlper.cxx
│   │   │   │   ├── imghlper.hxx
│   │   │   │   ├── imgsize.cxx
│   │   │   │   ├── inputbtn.cxx
│   │   │   │   ├── inputbtn.hxx
│   │   │   │   ├── inputtxt.cxx
│   │   │   │   ├── inputtxt.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── marquee.cxx
│   │   │   │   ├── marquee.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── table.cxx
│   │   │   │   ├── table.hxx
│   │   │   │   ├── tableom.cxx
│   │   │   │   ├── tcalc.cxx
│   │   │   │   ├── tcell.cxx
│   │   │   │   ├── tcell.hxx
│   │   │   │   ├── tdata.cxx
│   │   │   │   ├── tdraw.cxx
│   │   │   │   ├── textarea.cxx
│   │   │   │   ├── textarea.hxx
│   │   │   │   ├── trow.hxx
│   │   │   │   ├── trowcol.cxx
│   │   │   │   ├── tsection.hxx
│   │   │   │   ├── wselect.cxx
│   │   │   │   └── wselect.h
│   │   │   ├── dbind/
│   │   │   │   ├── adosecur.h
│   │   │   │   ├── binder.cxx
│   │   │   │   ├── binder.hxx
│   │   │   │   ├── bmkcoll.cxx
│   │   │   │   ├── bmkcoll.hxx
│   │   │   │   ├── consumer.cxx
│   │   │   │   ├── convert.cxx
│   │   │   │   ├── currec.cxx
│   │   │   │   ├── dbinding.cxx
│   │   │   │   ├── dbinding.hxx
│   │   │   │   ├── dbtask.cxx
│   │   │   │   ├── dbtask.hxx
│   │   │   │   ├── detail.cxx
│   │   │   │   ├── detail.hxx
│   │   │   │   ├── dispbind.hxx
│   │   │   │   ├── dmembmgr.cxx
│   │   │   │   ├── dmembmgr.hxx
│   │   │   │   ├── drecgen.cxx
│   │   │   │   ├── drecgen.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── ospmrshl.cxx
│   │   │   │   ├── provider.cxx
│   │   │   │   ├── rowbind.hxx
│   │   │   │   ├── simpdc.cxx
│   │   │   │   ├── simpdc.h
│   │   │   │   ├── simpdc.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── trdntosp.cxx
│   │   │   │   ├── unixposition.cxx
│   │   │   │   └── unixposition.hxx
│   │   │   ├── display/
│   │   │   │   ├── advdisp.cxx
│   │   │   │   ├── basictree.xsl
│   │   │   │   ├── basictreenode.cxx
│   │   │   │   ├── basictreeparentnode.cxx
│   │   │   │   ├── dbgmetaf.cxx
│   │   │   │   ├── dbgmetaf.hxx
│   │   │   │   ├── debugpaint.cxx
│   │   │   │   ├── debugpaint.hxx
│   │   │   │   ├── dibrot.cxx
│   │   │   │   ├── dibrot.hxx
│   │   │   │   ├── dispclient.hxx
│   │   │   │   ├── dispclipnode.cxx
│   │   │   │   ├── dispclipnode.hxx
│   │   │   │   ├── dispcontainer.cxx
│   │   │   │   ├── dispcontainer.hxx
│   │   │   │   ├── dispcontext.cxx
│   │   │   │   ├── dispcontext.hxx
│   │   │   │   ├── dispdefs.hxx
│   │   │   │   ├── dispfilter.hxx
│   │   │   │   ├── dispgdi16bit.hxx
│   │   │   │   ├── dispinfo.hxx
│   │   │   │   ├── displaytree.xsl
│   │   │   │   ├── displeafnode.cxx
│   │   │   │   ├── displeafnode.hxx
│   │   │   │   ├── dispnode.cxx
│   │   │   │   ├── dispnode.hxx
│   │   │   │   ├── dispobserver.hxx
│   │   │   │   ├── dispparent.cxx
│   │   │   │   ├── dispparent.hxx
│   │   │   │   ├── disproot.cxx
│   │   │   │   ├── disproot.hxx
│   │   │   │   ├── dispscroller.cxx
│   │   │   │   ├── dispscroller.hxx
│   │   │   │   ├── dispsizingnode.cxx
│   │   │   │   ├── dispsizingnode.hxx
│   │   │   │   ├── dispstructurenode.cxx
│   │   │   │   ├── dispstructurenode.hxx
│   │   │   │   ├── dispsurface.cxx
│   │   │   │   ├── dispsurface.hxx
│   │   │   │   ├── disptransform.cxx
│   │   │   │   ├── disptransform.hxx
│   │   │   │   ├── float2int.cxx
│   │   │   │   ├── float2int.hxx
│   │   │   │   ├── grafrot.cxx
│   │   │   │   ├── grafrot.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── matrix.cxx
│   │   │   │   ├── overlay.cxx
│   │   │   │   ├── pubprint.cxx
│   │   │   │   ├── pubprint.hxx
│   │   │   │   ├── pubrot.hxx
│   │   │   │   ├── rect.cxx
│   │   │   │   ├── region.cxx
│   │   │   │   ├── region.hxx
│   │   │   │   ├── region2.cxx
│   │   │   │   ├── region2.hxx
│   │   │   │   ├── regionstack.cxx
│   │   │   │   ├── regionstack.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── transform.cxx
│   │   │   │   ├── xgdi.cxx
│   │   │   │   ├── xgdi2.hxx
│   │   │   │   ├── xtextout.cxx
│   │   │   │   └── xtextout.hxx
│   │   │   ├── download/
│   │   │   │   ├── jpglib6a/
│   │   │   │   │   ├── jcomapi.c
│   │   │   │   │   ├── jconfig.h
│   │   │   │   │   ├── jdapimin.c
│   │   │   │   │   ├── jdapistd.c
│   │   │   │   │   ├── jdcoefct.c
│   │   │   │   │   ├── jdcolor.c
│   │   │   │   │   ├── jdct.h
│   │   │   │   │   ├── jddctmgr.c
│   │   │   │   │   ├── jdhuff.c
│   │   │   │   │   ├── jdhuff.h
│   │   │   │   │   ├── jdinput.c
│   │   │   │   │   ├── jdmainct.c
│   │   │   │   │   ├── jdmarker.c
│   │   │   │   │   ├── jdmaster.c
│   │   │   │   │   ├── jdmerge.c
│   │   │   │   │   ├── jdphuff.c
│   │   │   │   │   ├── jdpostct.c
│   │   │   │   │   ├── jdsample.c
│   │   │   │   │   ├── jdtrans.c
│   │   │   │   │   ├── jerror.h
│   │   │   │   │   ├── jidctflt.c
│   │   │   │   │   ├── jidctfst.c
│   │   │   │   │   ├── jidctint.c
│   │   │   │   │   ├── jidctred.c
│   │   │   │   │   ├── jinclude.h
│   │   │   │   │   ├── jmemmgr.c
│   │   │   │   │   ├── jmemnobs.c
│   │   │   │   │   ├── jmemsys.h
│   │   │   │   │   ├── jmorecfg.h
│   │   │   │   │   ├── jpegint.h
│   │   │   │   │   ├── jpeglib.h
│   │   │   │   │   ├── jquant1.c
│   │   │   │   │   ├── jquant2.c
│   │   │   │   │   ├── jutils.c
│   │   │   │   │   ├── jversion.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mifst.c
│   │   │   │   │   ├── miint.c
│   │   │   │   │   ├── pifst.c
│   │   │   │   │   ├── piint.c
│   │   │   │   │   └── sources
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── bits.cxx
│   │   │   │   ├── bits.hxx
│   │   │   │   ├── bitsctx.cxx
│   │   │   │   ├── bodyctx.cxx
│   │   │   │   ├── css.cxx
│   │   │   │   ├── css.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── dither.cxx
│   │   │   │   ├── dwn.hxx
│   │   │   │   ├── dwnbind.cxx
│   │   │   │   ├── dwncache.cxx
│   │   │   │   ├── dwndoc.cxx
│   │   │   │   ├── dwnpost.cxx
│   │   │   │   ├── dwntask.cxx
│   │   │   │   ├── dwnutil.cxx
│   │   │   │   ├── htm.hxx
│   │   │   │   ├── htmctx.cxx
│   │   │   │   ├── htmdesc.cxx
│   │   │   │   ├── htmload.cxx
│   │   │   │   ├── htmparse.cxx
│   │   │   │   ├── htmpost.cxx
│   │   │   │   ├── htmpre.cxx
│   │   │   │   ├── htmsrc.cxx
│   │   │   │   ├── htmtag.cxx
│   │   │   │   ├── htmtok.cxx
│   │   │   │   ├── htmtok.hxx
│   │   │   │   ├── htmver.cxx
│   │   │   │   ├── htmver.hxx
│   │   │   │   ├── img.hxx
│   │   │   │   ├── imgart.cxx
│   │   │   │   ├── imgart.hxx
│   │   │   │   ├── imgbits.cxx
│   │   │   │   ├── imgbmp.cxx
│   │   │   │   ├── imgctx.cxx
│   │   │   │   ├── imgemf.cxx
│   │   │   │   ├── imggif.cxx
│   │   │   │   ├── imgico.cxx
│   │   │   │   ├── imginfo.cxx
│   │   │   │   ├── imgjpg.cxx
│   │   │   │   ├── imgload.cxx
│   │   │   │   ├── imgpeg.cxx
│   │   │   │   ├── imgplug.cxx
│   │   │   │   ├── imgpng.cxx
│   │   │   │   ├── imgutil.cxx
│   │   │   │   ├── imgwmf.cxx
│   │   │   │   ├── imgxbm.cxx
│   │   │   │   ├── rootctx.cxx
│   │   │   │   ├── rootctx.hxx
│   │   │   │   └── spacectx.cxx
│   │   │   ├── encode/
│   │   │   │   ├── encode.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── unicode.cxx
│   │   │   ├── include/
│   │   │   │   ├── _invar.h
│   │   │   │   ├── array.hxx
│   │   │   │   ├── bookmark.hxx
│   │   │   │   ├── cfpf.hxx
│   │   │   │   ├── datcache.hxx
│   │   │   │   ├── docprint.hxx
│   │   │   │   ├── downbase.hxx
│   │   │   │   ├── download.hxx
│   │   │   │   ├── empty.cxx
│   │   │   │   ├── encode.hxx
│   │   │   │   ├── enum.hxx
│   │   │   │   ├── evntprm.hxx
│   │   │   │   ├── fcache.hxx
│   │   │   │   ├── fillcode.hxx
│   │   │   │   ├── fontinfo.hxx
│   │   │   │   ├── headers.hxx
│   │   │   │   ├── htmtags.hxx
│   │   │   │   ├── imgbits.hxx
│   │   │   │   ├── intl.hxx
│   │   │   │   ├── listhlp.hxx
│   │   │   │   ├── lscache.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mime64.hxx
│   │   │   │   ├── numconv.hxx
│   │   │   │   ├── postdata.hxx
│   │   │   │   ├── props.hxx
│   │   │   │   ├── sitecnst.hxx
│   │   │   │   ├── sitedisp.h
│   │   │   │   ├── siteguid.h
│   │   │   │   ├── siterc.h
│   │   │   │   ├── sources
│   │   │   │   ├── strbuf.hxx
│   │   │   │   ├── switches.hxx
│   │   │   │   ├── textedit.h
│   │   │   │   ├── textxfrm.hxx
│   │   │   │   ├── tomconst.h
│   │   │   │   ├── unidir.h
│   │   │   │   ├── uniprop.h
│   │   │   │   ├── uniwbk.h
│   │   │   │   ├── urlcomp.hxx
│   │   │   │   ├── wchdefs.h
│   │   │   │   └── wsmgr.hxx
│   │   │   ├── layout/
│   │   │   │   ├── bodylyt.cxx
│   │   │   │   ├── bodylyt.hxx
│   │   │   │   ├── brktbl.cxx
│   │   │   │   ├── brktbl.hxx
│   │   │   │   ├── btnlyt.cxx
│   │   │   │   ├── btnlyt.hxx
│   │   │   │   ├── ckboxlyt.cxx
│   │   │   │   ├── ckboxlyt.hxx
│   │   │   │   ├── contlyt.cxx
│   │   │   │   ├── contlyt.hxx
│   │   │   │   ├── e1dlyt.cxx
│   │   │   │   ├── flowlyt.cxx
│   │   │   │   ├── flowlyt.hxx
│   │   │   │   ├── framelyt.cxx
│   │   │   │   ├── framelyt.hxx
│   │   │   │   ├── fslyt.cxx
│   │   │   │   ├── fslyt.hxx
│   │   │   │   ├── hrlyt.cxx
│   │   │   │   ├── hrlyt.hxx
│   │   │   │   ├── htmllyt.cxx
│   │   │   │   ├── htmllyt.hxx
│   │   │   │   ├── imglyt.cxx
│   │   │   │   ├── imglyt.hxx
│   │   │   │   ├── inputlyt.cxx
│   │   │   │   ├── inputlyt.hxx
│   │   │   │   ├── layout.cxx
│   │   │   │   ├── layout.hxx
│   │   │   │   ├── lrreg.cxx
│   │   │   │   ├── lrreg.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── marqlyt.cxx
│   │   │   │   ├── marqlyt.hxx
│   │   │   │   ├── olelyt.cxx
│   │   │   │   ├── olelyt.hxx
│   │   │   │   ├── scrollbar.cxx
│   │   │   │   ├── scrollbar.hxx
│   │   │   │   ├── scrollbarcontroller.cxx
│   │   │   │   ├── scrollbarcontroller.hxx
│   │   │   │   ├── sellyt.cxx
│   │   │   │   ├── sellyt.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── tarealyt.cxx
│   │   │   │   ├── tarealyt.hxx
│   │   │   │   ├── viewchain.cxx
│   │   │   │   └── viewchain.hxx
│   │   │   ├── misc/
│   │   │   │   ├── makefile
│   │   │   │   ├── siteid.c
│   │   │   │   ├── siteidpr.c
│   │   │   │   └── sources
│   │   │   ├── miscelem/
│   │   │   │   ├── comment.cxx
│   │   │   │   ├── comment.hxx
│   │   │   │   ├── div.cxx
│   │   │   │   ├── div.hxx
│   │   │   │   ├── eanchor.cxx
│   │   │   │   ├── eanchor.hxx
│   │   │   │   ├── earea.cxx
│   │   │   │   ├── earea.hxx
│   │   │   │   ├── ebgsound.cxx
│   │   │   │   ├── ebgsound.hxx
│   │   │   │   ├── eblock.cxx
│   │   │   │   ├── eblock.hxx
│   │   │   │   ├── ebr.cxx
│   │   │   │   ├── ebr.hxx
│   │   │   │   ├── edd.cxx
│   │   │   │   ├── edd.hxx
│   │   │   │   ├── edlist.cxx
│   │   │   │   ├── edlist.hxx
│   │   │   │   ├── edt.cxx
│   │   │   │   ├── edt.hxx
│   │   │   │   ├── efont.cxx
│   │   │   │   ├── efont.hxx
│   │   │   │   ├── eform.cxx
│   │   │   │   ├── eform.hxx
│   │   │   │   ├── eheader.cxx
│   │   │   │   ├── eheader.hxx
│   │   │   │   ├── elabel.cxx
│   │   │   │   ├── elabel.hxx
│   │   │   │   ├── eli.cxx
│   │   │   │   ├── eli.hxx
│   │   │   │   ├── elink.cxx
│   │   │   │   ├── elink.hxx
│   │   │   │   ├── elist.cxx
│   │   │   │   ├── elist.hxx
│   │   │   │   ├── emap.cxx
│   │   │   │   ├── emap.hxx
│   │   │   │   ├── enoshow.cxx
│   │   │   │   ├── enoshow.hxx
│   │   │   │   ├── eolist.cxx
│   │   │   │   ├── eolist.hxx
│   │   │   │   ├── epara.cxx
│   │   │   │   ├── epara.hxx
│   │   │   │   ├── ephrase.cxx
│   │   │   │   ├── ephrase.hxx
│   │   │   │   ├── escript.cxx
│   │   │   │   ├── escript.hxx
│   │   │   │   ├── estyle.cxx
│   │   │   │   ├── estyle.hxx
│   │   │   │   ├── eulist.cxx
│   │   │   │   ├── eulist.hxx
│   │   │   │   ├── generic.cxx
│   │   │   │   ├── generic.hxx
│   │   │   │   ├── hyplnk.cxx
│   │   │   │   ├── hyplnk.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mmplay.cxx
│   │   │   │   ├── mmplay.hxx
│   │   │   │   └── sources
│   │   │   ├── miscsite/
│   │   │   │   ├── e1d.cxx
│   │   │   │   ├── e1d.hxx
│   │   │   │   ├── ehr.cxx
│   │   │   │   ├── ehr.hxx
│   │   │   │   ├── frameset.cxx
│   │   │   │   ├── frameset.hxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ole/
│   │   │   │   ├── bag16.cxx
│   │   │   │   ├── clstab.cxx
│   │   │   │   ├── clstab.hxx
│   │   │   │   ├── codeload.cxx
│   │   │   │   ├── codeload.hxx
│   │   │   │   ├── eobject.cxx
│   │   │   │   ├── eobject.hxx
│   │   │   │   ├── frame.cxx
│   │   │   │   ├── frame.hxx
│   │   │   │   ├── frmsite.cxx
│   │   │   │   ├── iframe.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── olebindh.cxx
│   │   │   │   ├── oleclnt.cxx
│   │   │   │   ├── olecpc.cxx
│   │   │   │   ├── oleobj.cxx
│   │   │   │   ├── olesitdb.cxx
│   │   │   │   ├── olesite.cxx
│   │   │   │   ├── olesite.hxx
│   │   │   │   ├── olexobj.cxx
│   │   │   │   ├── pluginst.cxx
│   │   │   │   ├── pluginst.hxx
│   │   │   │   ├── safety.cxx
│   │   │   │   ├── safety.hxx
│   │   │   │   ├── scrpctrl.cxx
│   │   │   │   ├── scrpctrl.hxx
│   │   │   │   ├── scrptlet.cxx
│   │   │   │   ├── scrptlet.hxx
│   │   │   │   ├── scrsbobj.cxx
│   │   │   │   ├── scrsbobj.hxx
│   │   │   │   └── sources
│   │   │   ├── print/
│   │   │   │   ├── makefile
│   │   │   │   ├── putil.cxx
│   │   │   │   ├── putil.hxx
│   │   │   │   └── sources
│   │   │   ├── style/
│   │   │   │   ├── atblocks.cxx
│   │   │   │   ├── atblocks.hxx
│   │   │   │   ├── curstyle.cxx
│   │   │   │   ├── curstyle.hxx
│   │   │   │   ├── custcur.cxx
│   │   │   │   ├── custcur.hxx
│   │   │   │   ├── fontface.cxx
│   │   │   │   ├── fontface.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── pagescol.cxx
│   │   │   │   ├── pagescol.hxx
│   │   │   │   ├── prob.hxx
│   │   │   │   ├── rendstyl.cxx
│   │   │   │   ├── rendstyl.hxx
│   │   │   │   ├── ruleid.hxx
│   │   │   │   ├── rulescol.cxx
│   │   │   │   ├── rulescol.hxx
│   │   │   │   ├── rulestyl.cxx
│   │   │   │   ├── rulestyl.hxx
│   │   │   │   ├── sheetcol.cxx
│   │   │   │   ├── sheets.cxx
│   │   │   │   ├── sheets.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── sprop.cxx
│   │   │   │   ├── ssheets.cxx
│   │   │   │   ├── style.cxx
│   │   │   │   ├── style.hxx
│   │   │   │   ├── t2embapi.h
│   │   │   │   ├── t2emwrap.cxx
│   │   │   │   ├── t2emwrap.hxx
│   │   │   │   ├── tokenz.cxx
│   │   │   │   └── tokenz.hxx
│   │   │   ├── table/
│   │   │   │   ├── ltable.cxx
│   │   │   │   ├── ltable.hxx
│   │   │   │   ├── ltablekb.cxx
│   │   │   │   ├── ltableom.cxx
│   │   │   │   ├── ltcalc.cxx
│   │   │   │   ├── ltcell.cxx
│   │   │   │   ├── ltcell.hxx
│   │   │   │   ├── ltdata.cxx
│   │   │   │   ├── ltdraw.cxx
│   │   │   │   ├── ltpos.cxx
│   │   │   │   ├── ltrow.hxx
│   │   │   │   ├── ltrowcol.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── text/
│   │   │   │   ├── _disp.h
│   │   │   │   ├── _doc.h
│   │   │   │   ├── _dxfrobj.h
│   │   │   │   ├── _font.h
│   │   │   │   ├── _fontlnk.h
│   │   │   │   ├── _ime.h
│   │   │   │   ├── _line.h
│   │   │   │   ├── _runptr.h
│   │   │   │   ├── _text.h
│   │   │   │   ├── _txtsave.h
│   │   │   │   ├── caret.cxx
│   │   │   │   ├── caret.hxx
│   │   │   │   ├── cglyph.cxx
│   │   │   │   ├── cglyph.hxx
│   │   │   │   ├── ctlrange.cxx
│   │   │   │   ├── ctlrange.hxx
│   │   │   │   ├── disp.cxx
│   │   │   │   ├── disp2.cxx
│   │   │   │   ├── doc.cxx
│   │   │   │   ├── doc2.cxx
│   │   │   │   ├── dxfrobj.cxx
│   │   │   │   ├── ebody.cxx
│   │   │   │   ├── ebody.hxx
│   │   │   │   ├── flownode.cxx
│   │   │   │   ├── font.cxx
│   │   │   │   ├── fontcache.cxx
│   │   │   │   ├── fontcache.hxx
│   │   │   │   ├── fontlink.cxx
│   │   │   │   ├── fontlink.hxx
│   │   │   │   ├── fontlnk.cxx
│   │   │   │   ├── irange.cxx
│   │   │   │   ├── irange.hxx
│   │   │   │   ├── keynav.cxx
│   │   │   │   ├── line.cxx
│   │   │   │   ├── linesrv.cxx
│   │   │   │   ├── linesrv.hxx
│   │   │   │   ├── loi.hxx
│   │   │   │   ├── lsbreak.cxx
│   │   │   │   ├── lscache.cxx
│   │   │   │   ├── lscomplx.cxx
│   │   │   │   ├── lsconst.cxx
│   │   │   │   ├── lsdraw.cxx
│   │   │   │   ├── lsfecbk.cxx
│   │   │   │   ├── lsm.cxx
│   │   │   │   ├── lsm.hxx
│   │   │   │   ├── lsm2.cxx
│   │   │   │   ├── lsmisc.cxx
│   │   │   │   ├── lsobj.cxx
│   │   │   │   ├── lsobj.hxx
│   │   │   │   ├── lsrender.cxx
│   │   │   │   ├── lsrender.hxx
│   │   │   │   ├── lswidth.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── margin.hxx
│   │   │   │   ├── mflags.hxx
│   │   │   │   ├── miscprot.h
│   │   │   │   ├── onerun.cxx
│   │   │   │   ├── onerun.hxx
│   │   │   │   ├── paste.cxx
│   │   │   │   ├── qpiddata.txt
│   │   │   │   ├── rclclptr.cxx
│   │   │   │   ├── rclclptr.hxx
│   │   │   │   ├── rel.cxx
│   │   │   │   ├── runptr.cxx
│   │   │   │   ├── seglist.cxx
│   │   │   │   ├── seglist.hxx
│   │   │   │   ├── segment.cxx
│   │   │   │   ├── segment.hxx
│   │   │   │   ├── seldrag.cxx
│   │   │   │   ├── seldrag.hxx
│   │   │   │   ├── selrensv.cxx
│   │   │   │   ├── selrensv.hxx
│   │   │   │   ├── slist.cxx
│   │   │   │   ├── slist.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── splice.cxx
│   │   │   │   ├── text.cxx
│   │   │   │   ├── tinfo.cxx
│   │   │   │   ├── tpointer.cxx
│   │   │   │   ├── tpointer.hxx
│   │   │   │   ├── treepos.cxx
│   │   │   │   ├── treepos.hxx
│   │   │   │   ├── txtdefs.h
│   │   │   │   ├── txtelems.cxx
│   │   │   │   ├── txtelems.hxx
│   │   │   │   ├── txtparse.cxx
│   │   │   │   ├── txtsaver.cxx
│   │   │   │   ├── txtsite.cxx
│   │   │   │   ├── txtsite.hxx
│   │   │   │   ├── util.cxx
│   │   │   │   └── uuid.cxx
│   │   │   ├── types/
│   │   │   │   ├── anchor.pdl
│   │   │   │   ├── area.pdl
│   │   │   │   ├── basecoll.pdl
│   │   │   │   ├── basedb.pdl
│   │   │   │   ├── basedom.pdl
│   │   │   │   ├── basefont.pdl
│   │   │   │   ├── behavior.pdl
│   │   │   │   ├── bgsound.pdl
│   │   │   │   ├── block.pdl
│   │   │   │   ├── bmkcoll.pdl
│   │   │   │   ├── body.pdl
│   │   │   │   ├── br.pdl
│   │   │   │   ├── caption.pdl
│   │   │   │   ├── collect.pdl
│   │   │   │   ├── comment.pdl
│   │   │   │   ├── complus.pdl
│   │   │   │   ├── csite.pdl
│   │   │   │   ├── curstyle.pdl
│   │   │   │   ├── dd.pdl
│   │   │   │   ├── div.pdl
│   │   │   │   ├── dlist.pdl
│   │   │   │   ├── document.pdl
│   │   │   │   ├── dom.pdl
│   │   │   │   ├── domcoll.pdl
│   │   │   │   ├── dt.pdl
│   │   │   │   ├── e1d.pdl
│   │   │   │   ├── eform.pdl
│   │   │   │   ├── element.pdl
│   │   │   │   ├── elementp.pdl
│   │   │   │   ├── entity.asc
│   │   │   │   ├── espan.pdl
│   │   │   │   ├── estyle.pdl
│   │   │   │   ├── eventobj.pdl
│   │   │   │   ├── extlyt.pdl
│   │   │   │   ├── filter.pdl
│   │   │   │   ├── font.pdl
│   │   │   │   ├── fontface.pdl
│   │   │   │   ├── frame.pdl
│   │   │   │   ├── frameset.pdl
│   │   │   │   ├── frmsite.pdl
│   │   │   │   ├── funcsig.dat
│   │   │   │   ├── generic.pdl
│   │   │   │   ├── header.pdl
│   │   │   │   ├── hedelems.pdl
│   │   │   │   ├── history.pdl
│   │   │   │   ├── hr.pdl
│   │   │   │   ├── htc.pdl
│   │   │   │   ├── htmlapp.pdl
│   │   │   │   ├── iframe.pdl
│   │   │   │   ├── img.pdl
│   │   │   │   ├── inputbtn.pdl
│   │   │   │   ├── inputtxt.pdl
│   │   │   │   ├── internal.pdl
│   │   │   │   ├── label.pdl
│   │   │   │   ├── li.pdl
│   │   │   │   ├── link.pdl
│   │   │   │   ├── list.pdl
│   │   │   │   ├── location.pdl
│   │   │   │   ├── makefile
│   │   │   │   ├── map.pdl
│   │   │   │   ├── markup.pdl
│   │   │   │   ├── marquee.pdl
│   │   │   │   ├── mshtmext.pdl
│   │   │   │   ├── noshow.pdl
│   │   │   │   ├── notifytype.nf
│   │   │   │   ├── object.pdl
│   │   │   │   ├── ocmm.sed
│   │   │   │   ├── olesite.pdl
│   │   │   │   ├── olist.pdl
│   │   │   │   ├── om.sed
│   │   │   │   ├── omrect.pdl
│   │   │   │   ├── option.pdl
│   │   │   │   ├── optshold.pdl
│   │   │   │   ├── pagescol.pdl
│   │   │   │   ├── painter.pdl
│   │   │   │   ├── para.pdl
│   │   │   │   ├── peerxtag.pdl
│   │   │   │   ├── phrase.pdl
│   │   │   │   ├── pluginst.pdl
│   │   │   │   ├── pre.pdl
│   │   │   │   ├── print.pdl
│   │   │   │   ├── privacy.pdl
│   │   │   │   ├── range.pdl
│   │   │   │   ├── rendstyl.pdl
│   │   │   │   ├── rulescol.pdl
│   │   │   │   ├── script.pdl
│   │   │   │   ├── scrptlet.pdl
│   │   │   │   ├── selecobj.pdl
│   │   │   │   ├── select.pdl
│   │   │   │   ├── sheet.pdl
│   │   │   │   ├── sheetcol.pdl
│   │   │   │   ├── siterang.pdl
│   │   │   │   ├── style.pdl
│   │   │   │   ├── table.pdl
│   │   │   │   ├── tags.asc
│   │   │   │   ├── tagset.ts
│   │   │   │   ├── textarea.pdl
│   │   │   │   ├── textelem.pdl
│   │   │   │   ├── treeiter.pdl
│   │   │   │   ├── txtedit.pdl
│   │   │   │   ├── ulist.pdl
│   │   │   │   ├── unitmeas.pdl
│   │   │   │   ├── unknown.pdl
│   │   │   │   ├── urncoll.pdl
│   │   │   │   └── window.pdl
│   │   │   ├── util/
│   │   │   │   ├── array.cpp
│   │   │   │   ├── cfpf.cxx
│   │   │   │   ├── clrngprs.cxx
│   │   │   │   ├── clrngprs.hxx
│   │   │   │   ├── collbase.cxx
│   │   │   │   ├── collbase.hxx
│   │   │   │   ├── collect.cxx
│   │   │   │   ├── collect.hxx
│   │   │   │   ├── datcache.cxx
│   │   │   │   ├── dimm.cxx
│   │   │   │   ├── domcoll.cxx
│   │   │   │   ├── domcoll.hxx
│   │   │   │   ├── eventobj.cxx
│   │   │   │   ├── eventobj.hxx
│   │   │   │   ├── extdl.cxx
│   │   │   │   ├── extdl.hxx
│   │   │   │   ├── filtcol.cxx
│   │   │   │   ├── filtcol.hxx
│   │   │   │   ├── fontinfo.cxx
│   │   │   │   ├── intl.cxx
│   │   │   │   ├── listhlp.cxx
│   │   │   │   ├── lstcache.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mime64.cpp
│   │   │   │   ├── numconv.cxx
│   │   │   │   ├── omrect.cxx
│   │   │   │   ├── omrect.hxx
│   │   │   │   ├── optshold.cxx
│   │   │   │   ├── optshold.hxx
│   │   │   │   ├── postdata.cxx
│   │   │   │   ├── propbag.cxx
│   │   │   │   ├── propbag.hxx
│   │   │   │   ├── recalc.cxx
│   │   │   │   ├── recalc.hxx
│   │   │   │   ├── shape.cxx
│   │   │   │   ├── shape.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── strbuf.cxx
│   │   │   │   ├── switches.cxx
│   │   │   │   ├── textxfrm.cxx
│   │   │   │   ├── unidir.cxx
│   │   │   │   ├── uniprop.cxx
│   │   │   │   ├── uniwbk.cxx
│   │   │   │   ├── xmlns.cxx
│   │   │   │   └── xmlns.hxx
│   │   │   ├── view/
│   │   │   │   ├── adorner.cxx
│   │   │   │   ├── adorner.hxx
│   │   │   │   ├── focus.cxx
│   │   │   │   ├── focus.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── view.cxx
│   │   │   │   └── view.hxx
│   │   │   ├── dirs
│   │   │   ├── project.inc
│   │   │   └── w16dirs
│   │   ├── srv/
│   │   │   ├── ext.cxx
│   │   │   ├── filter.cxx
│   │   │   ├── makefile
│   │   │   ├── mshtmsrv.cxx
│   │   │   ├── mshtmsrv.def
│   │   │   ├── mshtmsrv.hxx
│   │   │   ├── server.cxx
│   │   │   ├── sources
│   │   │   └── stdafx.cxx
│   │   ├── time/
│   │   │   ├── anim/
│   │   │   │   ├── animattr.cpp
│   │   │   │   ├── animbase.cpp
│   │   │   │   ├── animbase.h
│   │   │   │   ├── animcolor.cpp
│   │   │   │   ├── animcolor.h
│   │   │   │   ├── animcomp.cpp
│   │   │   │   ├── animcomp.h
│   │   │   │   ├── animelm.h
│   │   │   │   ├── animfilter.cpp
│   │   │   │   ├── animfilter.h
│   │   │   │   ├── animfrag.cpp
│   │   │   │   ├── animfrag.h
│   │   │   │   ├── animmotion.cpp
│   │   │   │   ├── animmotion.h
│   │   │   │   ├── animset.cpp
│   │   │   │   ├── animset.h
│   │   │   │   ├── animutil.h
│   │   │   │   ├── colorcomp.cpp
│   │   │   │   ├── colorcomp.h
│   │   │   │   ├── colorutil.cpp
│   │   │   │   ├── colorutil.h
│   │   │   │   ├── compfact.cpp
│   │   │   │   ├── compfact.h
│   │   │   │   ├── compsite.cpp
│   │   │   │   ├── compsite.h
│   │   │   │   ├── defcomp.cpp
│   │   │   │   ├── defcomp.h
│   │   │   │   ├── filtercomp.cpp
│   │   │   │   ├── filtercomp.h
│   │   │   │   ├── filterpxy.cpp
│   │   │   │   ├── filterpxy.h
│   │   │   │   ├── fragenum.cpp
│   │   │   │   ├── fragenum.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sitefact.cpp
│   │   │   │   ├── sitefact.h
│   │   │   │   ├── smilpath.cpp
│   │   │   │   ├── smilpath.h
│   │   │   │   ├── sources
│   │   │   │   ├── std.lnt
│   │   │   │   ├── targetpxy.cpp
│   │   │   │   └── targetpxy.h
│   │   │   ├── dll/
│   │   │   │   ├── datime.def
│   │   │   │   ├── init.cpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mstime.def
│   │   │   │   ├── oleobj.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── std.lnt
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── transsiteguid.h
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mediaprivate.idl
│   │   │   │   ├── sources
│   │   │   │   ├── timeeng.idl
│   │   │   │   └── walker.idl
│   │   │   ├── idlproxy/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mstimep.idl
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── array.h
│   │   │   │   ├── atlutil.h
│   │   │   │   ├── atomtable.h
│   │   │   │   ├── attr.h
│   │   │   │   ├── basebvr.h
│   │   │   │   ├── bindstatuscallback.h
│   │   │   │   ├── clock.h
│   │   │   │   ├── comutil.h
│   │   │   │   ├── daatl.h
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── empty.cpp
│   │   │   │   ├── eventmgr.h
│   │   │   │   ├── eventmgrmacros.h
│   │   │   │   ├── headers.h
│   │   │   │   ├── importman.h
│   │   │   │   ├── loader.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mmutil.h
│   │   │   │   ├── pbagimp.cpp
│   │   │   │   ├── playerbase.h
│   │   │   │   ├── playerinterfaces.h
│   │   │   │   ├── playlist.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── std.lnt
│   │   │   │   ├── threadsafelist.h
│   │   │   │   ├── timeelmimpl.h
│   │   │   │   ├── timeparser.h
│   │   │   │   ├── timer.h
│   │   │   │   ├── timetoken.h
│   │   │   │   ├── timevalue.h
│   │   │   │   ├── tokens.h
│   │   │   │   ├── trans.h
│   │   │   │   ├── transsite.h
│   │   │   │   ├── transworker.h
│   │   │   │   └── util.h
│   │   │   ├── media/
│   │   │   │   ├── codec.cpp
│   │   │   │   ├── codec.h
│   │   │   │   ├── containerobj.cpp
│   │   │   │   ├── containerobj.h
│   │   │   │   ├── containersite.cpp
│   │   │   │   ├── containersite.h
│   │   │   │   ├── decibels.cpp
│   │   │   │   ├── decibels.h
│   │   │   │   ├── dmusicproxy.cpp
│   │   │   │   ├── dmusicproxy.h
│   │   │   │   ├── dshowcdproxy.cpp
│   │   │   │   ├── dshowcdproxy.h
│   │   │   │   ├── dshowproxy.cpp
│   │   │   │   ├── dshowproxy.h
│   │   │   │   ├── externuuids.cpp
│   │   │   │   ├── externuuids.h
│   │   │   │   ├── hwproxy.cpp
│   │   │   │   ├── hwproxy.h
│   │   │   │   ├── imagedownload.cpp
│   │   │   │   ├── imagedownload.h
│   │   │   │   ├── loadgif.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mediaattr.cpp
│   │   │   │   ├── mediaelm.cpp
│   │   │   │   ├── mediaelm.h
│   │   │   │   ├── mixerocx.h
│   │   │   │   ├── mixerocx_i.c
│   │   │   │   ├── mpctnsite.cpp
│   │   │   │   ├── mpctnsite.h
│   │   │   │   ├── player.cpp
│   │   │   │   ├── player.h
│   │   │   │   ├── player2.cpp
│   │   │   │   ├── player2.h
│   │   │   │   ├── playerbase.cpp
│   │   │   │   ├── playercd.cpp
│   │   │   │   ├── playercd.h
│   │   │   │   ├── playerdmusic.cpp
│   │   │   │   ├── playerdmusic.h
│   │   │   │   ├── playerdshow.cpp
│   │   │   │   ├── playerdshow.h
│   │   │   │   ├── playerdshowbase.cpp
│   │   │   │   ├── playerdshowbase.h
│   │   │   │   ├── playerdshowtest.cpp
│   │   │   │   ├── playerdshowtest.h
│   │   │   │   ├── playerdvd.cpp
│   │   │   │   ├── playerdvd.h
│   │   │   │   ├── playerhwdshow.cpp
│   │   │   │   ├── playerhwdshow.h
│   │   │   │   ├── playerimage.cpp
│   │   │   │   ├── playerimage.h
│   │   │   │   ├── playermc.cpp
│   │   │   │   ├── playermc.h
│   │   │   │   ├── playernative.cpp
│   │   │   │   ├── playernative.h
│   │   │   │   ├── playerproxy.cpp
│   │   │   │   ├── playerproxy.h
│   │   │   │   ├── playlist.cpp
│   │   │   │   ├── playlistdelegator.cpp
│   │   │   │   ├── playlistdelegator.h
│   │   │   │   ├── sources
│   │   │   │   ├── std.lnt
│   │   │   │   ├── stopstream.h
│   │   │   │   ├── wmpcd.h
│   │   │   │   └── wmsbuffer.h
│   │   │   ├── proxy/
│   │   │   │   ├── flash/
│   │   │   │   │   ├── flashproxyplayer.cpp
│   │   │   │   │   ├── flashproxyplayer.h
│   │   │   │   │   ├── flashpxy.cpp
│   │   │   │   │   ├── flashpxy.def
│   │   │   │   │   ├── flashpxy.idl
│   │   │   │   │   ├── flashpxy.rc
│   │   │   │   │   ├── flashpxy.rcv
│   │   │   │   │   ├── flashpxy.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nstdafx.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── std.lnt
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── wmp/
│   │   │   │   │   ├── array.cpp
│   │   │   │   │   ├── array.h
│   │   │   │   │   ├── browsewm.cpp
│   │   │   │   │   ├── browsewm.def
│   │   │   │   │   ├── browsewm.idl
│   │   │   │   │   ├── browsewm.rc
│   │   │   │   │   ├── browsewm.rcv
│   │   │   │   │   ├── browsewm.rgs
│   │   │   │   │   ├── comutil.cpp
│   │   │   │   │   ├── comutil.h
│   │   │   │   │   ├── contentproxy.cpp
│   │   │   │   │   ├── contentproxy.h
│   │   │   │   │   ├── errbase.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nstdafx.cpp
│   │   │   │   │   ├── playlist.cpp
│   │   │   │   │   ├── playlist.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── wmp.idl
│   │   │   │   │   ├── wmpids.h
│   │   │   │   │   ├── wmpproxyplayer.cpp
│   │   │   │   │   └── wmpproxyplayer.h
│   │   │   │   ├── dirs
│   │   │   │   └── proxybaseimpl.h
│   │   │   ├── rsrc/
│   │   │   │   ├── datime.rc
│   │   │   │   ├── datime.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── tags/
│   │   │   │   ├── bodyelm.cpp
│   │   │   │   ├── bodyelm.h
│   │   │   │   ├── factory.cpp
│   │   │   │   ├── factory.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── std.lnt
│   │   │   │   └── tagsattr.cpp
│   │   │   ├── timebvr/
│   │   │   │   ├── activeele.cpp
│   │   │   │   ├── activeele.h
│   │   │   │   ├── collect.cpp
│   │   │   │   ├── collect.h
│   │   │   │   ├── currtimestate.cpp
│   │   │   │   ├── currtimestate.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mmexcl.cpp
│   │   │   │   ├── mmexcl.h
│   │   │   │   ├── mmmedia.cpp
│   │   │   │   ├── mmmedia.h
│   │   │   │   ├── mmplayer.h
│   │   │   │   ├── mmseq.cpp
│   │   │   │   ├── mmseq.h
│   │   │   │   ├── mmtimeline.cpp
│   │   │   │   ├── mmtimeline.h
│   │   │   │   ├── mmutil.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── std.lnt
│   │   │   │   ├── tebcollect.cpp
│   │   │   │   ├── timeaction.cpp
│   │   │   │   ├── timeaction.h
│   │   │   │   ├── timeattr.cpp
│   │   │   │   ├── timeelm.cpp
│   │   │   │   ├── timeelm.h
│   │   │   │   ├── timeelmbase.cpp
│   │   │   │   ├── timeelmbase.h
│   │   │   │   ├── transdepend.cpp
│   │   │   │   └── transdepend.h
│   │   │   ├── timeeng/
│   │   │   │   ├── beginend.cpp
│   │   │   │   ├── container.cpp
│   │   │   │   ├── container.h
│   │   │   │   ├── ease.cpp
│   │   │   │   ├── factory.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── methods.cpp
│   │   │   │   ├── node.cpp
│   │   │   │   ├── node.h
│   │   │   │   ├── nodebvr.cpp
│   │   │   │   ├── nodebvr.h
│   │   │   │   ├── nodecontainer.h
│   │   │   │   ├── nodemgr.cpp
│   │   │   │   ├── nodemgr.h
│   │   │   │   ├── notify.cpp
│   │   │   │   ├── props.cpp
│   │   │   │   ├── runtimeprops.cpp
│   │   │   │   ├── seek.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── std.lnt
│   │   │   │   ├── sync.cpp
│   │   │   │   ├── tick.cpp
│   │   │   │   ├── tickevent.cpp
│   │   │   │   ├── timebase.cpp
│   │   │   │   ├── timebase.h
│   │   │   │   ├── timeconv.cpp
│   │   │   │   └── util.cpp
│   │   │   ├── timescal/
│   │   │   │   ├── makefile
│   │   │   │   ├── nstdafx.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── scaleplayer.cpp
│   │   │   │   ├── scaleplayer.h
│   │   │   │   ├── scaleplayer.rgs
│   │   │   │   ├── sources
│   │   │   │   ├── std.lnt
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── timescale.cpp
│   │   │   │   ├── timescale.def
│   │   │   │   ├── timescale.idl
│   │   │   │   ├── timescale.rc
│   │   │   │   └── timescale.rcv
│   │   │   ├── transitions/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── transbase.cpp
│   │   │   │   ├── transbase.h
│   │   │   │   ├── transin.cpp
│   │   │   │   ├── transmap.cpp
│   │   │   │   ├── transmap.h
│   │   │   │   ├── transout.cpp
│   │   │   │   ├── transsink.cpp
│   │   │   │   ├── transsink.h
│   │   │   │   └── transworker.cpp
│   │   │   ├── util/
│   │   │   │   ├── array.cpp
│   │   │   │   ├── atomtable.cpp
│   │   │   │   ├── attr.cpp
│   │   │   │   ├── basebvr.cpp
│   │   │   │   ├── clock.cpp
│   │   │   │   ├── comutil.cpp
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── eventmgr.cpp
│   │   │   │   ├── importman.cpp
│   │   │   │   ├── loader.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── std.lnt
│   │   │   │   ├── threadsafelist.cpp
│   │   │   │   ├── timeparser.cpp
│   │   │   │   ├── timetoken.cpp
│   │   │   │   ├── timevalue.cpp
│   │   │   │   ├── tokens.cpp
│   │   │   │   └── util.cpp
│   │   │   ├── co-msc50.lnt
│   │   │   ├── dirs
│   │   │   ├── gauntletlist.pl
│   │   │   ├── lib-atl.lnt
│   │   │   ├── lib-stl.lnt
│   │   │   ├── lib-w32.lnt
│   │   │   ├── lib-wnt.lnt
│   │   │   ├── lint.bat
│   │   │   ├── time.inc
│   │   │   └── time.lnt
│   │   ├── build.smp
│   │   ├── dirs
│   │   ├── docdata.txt
│   │   ├── guids.txt
│   │   ├── makefile
│   │   └── names.txt
│   ├── test/
│   │   └── reflectr/
│   │       ├── base.cxx
│   │       ├── base.h
│   │       ├── debug.cxx
│   │       ├── debug.h
│   │       ├── dllmain.cxx
│   │       ├── makefile
│   │       ├── multpars.cxx
│   │       ├── multpars.h
│   │       ├── pch.h
│   │       ├── readdata.cxx
│   │       ├── readdata.h
│   │       ├── reflectr.def
│   │       ├── reflectr.h
│   │       ├── response.cxx
│   │       ├── response.h
│   │       ├── sources
│   │       ├── textpars.cxx
│   │       └── textpars.h
│   ├── tools/
│   │   ├── bin/
│   │   │   └── x86/
│   │   │       ├── bscmake.err
│   │   │       ├── bscmake.exe
│   │   │       ├── dbghelp.dll
│   │   │       ├── dbmon.exe
│   │   │       ├── gutils.dll
│   │   │       ├── mshtml.rul
│   │   │       ├── mspdb50.dll
│   │   │       ├── rterm.exe
│   │   │       ├── rterm32.exe
│   │   │       ├── sdv.exe
│   │   │       ├── wc.exe
│   │   │       ├── who.exe
│   │   │       ├── windiff.exe
│   │   │       └── zoomin.exe
│   │   ├── autoexp.dat
│   │   ├── gauntlet.bat
│   │   ├── make_altfont.cxx
│   │   ├── mshtmdbg.ini
│   │   ├── outlist.pl
│   │   ├── qpidpars.pl
│   │   ├── sdmirror.cmd
│   │   ├── treeshrink.pl
│   │   ├── unicodedirection_extract.pl
│   │   ├── unicodedirection_maketable.pl
│   │   ├── unicodedirection_verify.pl
│   │   ├── unicodepartition_analyze.pl
│   │   ├── unicodepartition_extract.pl
│   │   ├── unicodepartition_makeheader.pl
│   │   ├── unicodepartition_maketables.pl
│   │   └── whistgaunt.hta
│   ├── tried/
│   │   ├── inc/
│   │   │   ├── designer.h
│   │   │   ├── msstkppg.h
│   │   │   ├── triediid.h
│   │   │   ├── trixacc.h
│   │   │   ├── version.h
│   │   │   ├── vidcomn.ver
│   │   │   ├── vidstamp.h
│   │   │   └── winres.h
│   │   ├── triedctl/
│   │   │   ├── ambients.cpp
│   │   │   ├── atlctl.h
│   │   │   ├── cpdhtmled.h
│   │   │   ├── degbfnp.rgs
│   │   │   ├── deinstab.cpp
│   │   │   ├── deinstab.h
│   │   │   ├── deitp.rgs
│   │   │   ├── denames.cpp
│   │   │   ├── denames.h
│   │   │   ├── dhshwui.cpp
│   │   │   ├── dhtmled.cpp
│   │   │   ├── dhtmled.def
│   │   │   ├── dhtmled.idl
│   │   │   ├── dhtmled.rc
│   │   │   ├── dhtmled.rc2
│   │   │   ├── dhtmledit.cpp
│   │   │   ├── dhtmledit.h
│   │   │   ├── dhtmledit.rgs
│   │   │   ├── dhtmledsfs.rgs
│   │   │   ├── dhuihndl.cpp
│   │   │   ├── dispexa.cpp
│   │   │   ├── dispexa.h
│   │   │   ├── iadvsink.cpp
│   │   │   ├── iclisite.cpp
│   │   │   ├── idocsite.cpp
│   │   │   ├── iipsite.cpp
│   │   │   ├── inc.cpp
│   │   │   ├── ioleobj.cpp
│   │   │   ├── ipropsink.cpp
│   │   │   ├── makefile
│   │   │   ├── plgprot.cpp
│   │   │   ├── plgprot.h
│   │   │   ├── private.h
│   │   │   ├── proxyframe.cpp
│   │   │   ├── proxyframe.h
│   │   │   ├── resource.h
│   │   │   ├── sfs.bmp
│   │   │   ├── site.cpp
│   │   │   ├── site.h
│   │   │   ├── sources
│   │   │   ├── stdafx.h
│   │   │   ├── triedcmdg.h
│   │   │   ├── triedit.bmp
│   │   │   ├── triedsnk.h
│   │   │   ├── triedtctlid.h
│   │   │   ├── trifilter.cpp
│   │   │   ├── whoswho.txt
│   │   │   ├── win95wrp.cpp
│   │   │   └── win95wrp.h
│   │   ├── triedit/
│   │   │   ├── anchor.gif
│   │   │   ├── br.gif
│   │   │   ├── cltscrpt.gif
│   │   │   ├── comments.gif
│   │   │   ├── dispatch.cpp
│   │   │   ├── dispatch.h
│   │   │   ├── divbgn.gif
│   │   │   ├── divend.gif
│   │   │   ├── document.cpp
│   │   │   ├── document.h
│   │   │   ├── filter.cpp
│   │   │   ├── fmtinfo.h
│   │   │   ├── formbgn.gif
│   │   │   ├── formend.gif
│   │   │   ├── guids.h
│   │   │   ├── guids.txt
│   │   │   ├── htmparse.cpp
│   │   │   ├── htmparse.h
│   │   │   ├── htmparse.rgs
│   │   │   ├── icmdtgt.cpp
│   │   │   ├── idhuihnd.cpp
│   │   │   ├── idroptgt.cpp
│   │   │   ├── ioleobj.cpp
│   │   │   ├── lex.h
│   │   │   ├── lexer.cpp
│   │   │   ├── lexer.h
│   │   │   ├── lexhtml.h
│   │   │   ├── makefile
│   │   │   ├── pbgn.gif
│   │   │   ├── pend.gif
│   │   │   ├── privcid.h
│   │   │   ├── resource.h
│   │   │   ├── seltrack.bmp
│   │   │   ├── sources
│   │   │   ├── spanbgn.gif
│   │   │   ├── spanend.gif
│   │   │   ├── stdafx.h
│   │   │   ├── style.gif
│   │   │   ├── table.cpp
│   │   │   ├── table.h
│   │   │   ├── token.h
│   │   │   ├── tokhtml.h
│   │   │   ├── trace.cpp
│   │   │   ├── trace.h
│   │   │   ├── triedcid.h
│   │   │   ├── triedit.cpp
│   │   │   ├── triedit.def
│   │   │   ├── triedit.idl
│   │   │   ├── triedit.rc
│   │   │   ├── triedit.rc2
│   │   │   ├── triedit.rgs
│   │   │   ├── undo.cpp
│   │   │   ├── undo.h
│   │   │   ├── unknown.gif
│   │   │   ├── util.h
│   │   │   ├── win95wrp.cpp
│   │   │   ├── win95wrp.h
│   │   │   ├── zorder.cpp
│   │   │   └── zorder.h
│   │   └── dirs
│   ├── types/
│   │   ├── comphtml.bat
│   │   ├── interpre.idl
│   │   ├── interpst.idl
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mkhtml.sed
│   │   ├── mshtml.ref
│   │   ├── mshtmpre.idl
│   │   ├── mshtmpst.idl
│   │   ├── pre16.idl
│   │   ├── sources
│   │   ├── stub.cxx
│   │   └── tldiff.ini
│   ├── common.inc
│   ├── commonmk.inc
│   ├── dirs
│   ├── mshtmenv.bat
│   └── mshtmenv2.bat
├── outlookexpress/
│   ├── acctreg/
│   │   ├── acctreg.cpp
│   │   ├── acctreg.def
│   │   ├── acctreg.h
│   │   ├── acctreg.rc
│   │   ├── acctreg.rcv
│   │   ├── dllmain.cpp
│   │   ├── dllmain.h
│   │   ├── factory.cpp
│   │   ├── guids.h
│   │   ├── initguid.cpp
│   │   ├── makefile
│   │   ├── selfreg.inf
│   │   └── sources
│   ├── acctres/
│   │   ├── folders.bmp
│   │   ├── globe.bmp
│   │   ├── icw.bmp
│   │   ├── imnacct.rc
│   │   ├── imnacct.rcv
│   │   ├── ldap2.ico
│   │   ├── mailsvr.ico
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── msn32.ico
│   │   ├── res.inc
│   │   ├── server.dlg
│   │   ├── sources
│   │   ├── wizard.bmp
│   │   └── wizard.dlg
│   ├── autodiscovery/
│   │   ├── client/
│   │   │   ├── acemail.cpp
│   │   │   ├── autodisc.def
│   │   │   ├── autodiscbase.cpp
│   │   │   ├── autodiscmail.cpp
│   │   │   ├── autodiscover.cpp
│   │   │   ├── autodiscover.h
│   │   │   ├── banner.bmp
│   │   │   ├── classfactory.cpp
│   │   │   ├── cobjsafe.cpp
│   │   │   ├── cobjsafe.h
│   │   │   ├── cowsite.cpp
│   │   │   ├── cowsite.h
│   │   │   ├── crtfree.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dllload.cpp
│   │   │   ├── dllload.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── dllreg.cpp
│   │   │   ├── dpa.h
│   │   │   ├── dspsprt.cpp
│   │   │   ├── dspsprt.h
│   │   │   ├── emailassoc.cpp
│   │   │   ├── emailassoc.h
│   │   │   ├── fromshell.h
│   │   │   ├── godef.bmp
│   │   │   ├── gohot.bmp
│   │   │   ├── guids.cpp
│   │   │   ├── guids.h
│   │   │   ├── instoxml.cpp
│   │   │   ├── instoxml.h
│   │   │   ├── mailbox.cpp
│   │   │   ├── mailbox.h
│   │   │   ├── mailboxui.cpp
│   │   │   ├── mailprotocol.cpp
│   │   │   ├── mailprotocol.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mbdeskbar.cpp
│   │   │   ├── netprogress.avi
│   │   │   ├── objcache.cpp
│   │   │   ├── objcache.h
│   │   │   ├── objctors.h
│   │   │   ├── priv.h
│   │   │   ├── resource.h
│   │   │   ├── resource.rc
│   │   │   ├── resource.rcv
│   │   │   ├── selfreg.inx
│   │   │   ├── sources
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── wizard.cpp
│   │   │   └── wizard.h
│   │   ├── docs/
│   │   │   ├── adserviceproposal.htm
│   │   │   ├── auth.jpg
│   │   │   ├── autodiscovery.htm
│   │   │   ├── default.htm
│   │   │   ├── email_addresss.jpg
│   │   │   ├── image002.gif
│   │   │   ├── image010.gif
│   │   │   ├── image012.gif
│   │   │   ├── image020.gif
│   │   │   ├── image022.gif
│   │   │   ├── inbox.jpg
│   │   │   ├── internal.htm
│   │   │   ├── nepstyles.css
│   │   │   ├── overviewspec.htm
│   │   │   ├── password.jpg
│   │   │   ├── pop__smtp.jpg
│   │   │   ├── rfc.doc
│   │   │   ├── rfc.htm
│   │   │   ├── start_page_read_mail.jpg
│   │   │   ├── testoe.htm
│   │   │   ├── top.gif
│   │   │   └── user_name.jpg
│   │   ├── msservice/
│   │   │   ├── wwwroot/
│   │   │   │   ├── ad/
│   │   │   │   │   ├── xml/
│   │   │   │   │   │   ├── aol.com.xml
│   │   │   │   │   │   ├── att.net.xml
│   │   │   │   │   │   ├── blarg.net.xml
│   │   │   │   │   │   ├── compuserve.com.xml
│   │   │   │   │   │   ├── cs.com.xml
│   │   │   │   │   │   ├── earthlink.net.xml
│   │   │   │   │   │   ├── email.msn.com.xml
│   │   │   │   │   │   ├── hotmail.com.xml
│   │   │   │   │   │   ├── hotpop.com.xml
│   │   │   │   │   │   ├── juno.com.xml
│   │   │   │   │   │   ├── microsoft.com.xml
│   │   │   │   │   │   ├── mindspring.net.xml
│   │   │   │   │   │   ├── msn.com.xml
│   │   │   │   │   │   ├── netscape.net.xml
│   │   │   │   │   │   ├── nwlink.com.xml
│   │   │   │   │   │   ├── prodigy.net.xml
│   │   │   │   │   │   ├── sprintmail.com.xml
│   │   │   │   │   │   ├── usa.net.xml
│   │   │   │   │   │   ├── webtv.net.xml
│   │   │   │   │   │   └── yahoo.com.xml
│   │   │   │   │   ├── admin.asp
│   │   │   │   │   ├── default.asp
│   │   │   │   │   └── login.asp
│   │   │   │   ├── default.asp
│   │   │   │   └── global.asa
│   │   │   └── services.xls
│   │   ├── server/
│   │   │   ├── admin/
│   │   │   │   ├── default.asp
│   │   │   │   └── results.xml
│   │   │   └── adminssl/
│   │   │       ├── default.asp
│   │   │       ├── readme.txt
│   │   │       ├── results.xml
│   │   │       └── secure.asp
│   │   ├── test/
│   │   │   ├── adstress/
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── priv.h
│   │   │   │   ├── resource.def
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── sources
│   │   │   │   ├── util.cpp
│   │   │   │   └── util.h
│   │   │   └── dirs
│   │   ├── dirs
│   │   └── readme.htm
│   ├── cryptdlg/
│   │   ├── obj/
│   │   │   └── i386/
│   │   │       └── wintrust.lib
│   │   ├── res/
│   │   │   ├── cross.bmp
│   │   │   ├── quest.bmp
│   │   │   ├── tick.bmp
│   │   │   └── trust.bmp
│   │   ├── test/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── test.cpp
│   │   │   └── test.rc
│   │   ├── builds.txt
│   │   ├── certfram.cpp
│   │   ├── crypt32.lib
│   │   ├── cryptd16.def
│   │   ├── cryptdlg.def
│   │   ├── cryptdlg.rc
│   │   ├── cryptdlg.rcv
│   │   ├── demand.cpp
│   │   ├── demand.h
│   │   ├── fineprnt.cpp
│   │   ├── internal.h
│   │   ├── ltrust.cpp
│   │   ├── makefile
│   │   ├── pch.hxx
│   │   ├── resource.h
│   │   ├── select.cpp
│   │   ├── sources
│   │   ├── trust.cpp
│   │   ├── util.cpp
│   │   ├── view.cpp
│   │   └── wxptrust.cpp
│   ├── directdb/
│   │   ├── build/
│   │   │   ├── directdb.def
│   │   │   ├── empty.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── dllmain.cpp
│   │   │   ├── dllmain.h
│   │   │   ├── factory.cpp
│   │   │   ├── factory.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── engine/
│   │   │   ├── database.cpp
│   │   │   ├── database.h
│   │   │   ├── listen.cpp
│   │   │   ├── listen.h
│   │   │   ├── makefile
│   │   │   ├── query.cpp
│   │   │   ├── query.h
│   │   │   ├── repair.cpp
│   │   │   ├── repair.h
│   │   │   ├── session.cpp
│   │   │   ├── session.h
│   │   │   ├── sources
│   │   │   ├── stream.h
│   │   │   ├── threads.cpp
│   │   │   ├── types.cpp
│   │   │   ├── types.h
│   │   │   ├── utility.cpp
│   │   │   ├── utility.h
│   │   │   ├── wrapwide.cpp
│   │   │   └── wrapwide.h
│   │   ├── guids/
│   │   │   ├── defguid.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.hxx
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── directdb.idl
│   │   │   ├── empty.cxx
│   │   │   ├── makefile
│   │   │   ├── pch.hxx
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── strconst.h
│   │   ├── res/
│   │   │   ├── directdb.rc
│   │   │   ├── directdb.rcv
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── reg.src
│   │   │   ├── repair.ico
│   │   │   ├── selfreg.src
│   │   │   ├── sources
│   │   │   └── strings.src
│   │   ├── sample/
│   │   │   ├── dbsample
│   │   │   ├── dbsample.cpp
│   │   │   ├── dbsample.h
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   └── sources
│   │   ├── common.inc
│   │   └── dirs
│   ├── envhost/
│   │   ├── common.inc
│   │   ├── defguid.cpp
│   │   ├── envhost.cpp
│   │   ├── envhost.h
│   │   ├── envhost.rc
│   │   ├── envhost.rcv
│   │   ├── main.cpp
│   │   ├── main.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── pch.hxx
│   │   ├── resource.h
│   │   ├── selfreg.inf
│   │   └── sources
│   ├── exploder/
│   │   ├── exploder.cpp
│   │   ├── exploder.rc
│   │   ├── exploder.rcv
│   │   ├── makefile
│   │   ├── pch.hxx
│   │   ├── resource.h
│   │   ├── selfreg.inx
│   │   └── sources
│   ├── external/
│   │   ├── inc/
│   │   │   ├── cryptdlg.h
│   │   │   ├── cryptui.h
│   │   │   ├── lid.h
│   │   │   ├── proofbse.h
│   │   │   ├── softpub.h
│   │   │   ├── spellapi.h
│   │   │   ├── vendor.h
│   │   │   └── wintrust.h
│   │   ├── obj/
│   │   │   └── i386/
│   │   │       ├── 9xmig.dll
│   │   │       ├── csapi3t1.dll
│   │   │       ├── csapi3t1.pdb
│   │   │       ├── fixmapi.exe
│   │   │       ├── mapistub.dll
│   │   │       ├── newfix.exe
│   │   │       ├── newstub.dll
│   │   │       └── polmod.exe
│   │   ├── objd/
│   │   │   └── i386/
│   │   │       ├── 9xmig.dll
│   │   │       ├── 9xmig.pdb
│   │   │       ├── csapi3t1.dll
│   │   │       ├── csapi3t1.pdb
│   │   │       ├── fixmapi.exe
│   │   │       ├── mapistub.dll
│   │   │       ├── newfix.exe
│   │   │       ├── newstub.dll
│   │   │       └── polmod.exe
│   │   ├── objp/
│   │   │   └── i386/
│   │   │       ├── crypt32.dll
│   │   │       ├── crypt32.lib
│   │   │       ├── msoemapi.bdb
│   │   │       ├── msoemapi.dbg
│   │   │       ├── msoemapi.dll
│   │   │       ├── msoemapi.dll.prebbt
│   │   │       ├── msoemapi.map
│   │   │       ├── msoemapi.map.prebbt
│   │   │       ├── msoemapi.pdb
│   │   │       ├── msoemapi.sym
│   │   │       └── pstorec.lib
│   │   ├── external.csv
│   │   ├── external.htm
│   │   ├── makefile
│   │   └── sources
│   ├── files/
│   │   ├── mailnews/
│   │   │   ├── msoe.chm
│   │   │   └── msoe.hlp
│   │   └── wab/
│   │       ├── msoeacct.hlp
│   │       ├── wab.chm
│   │       └── wab.hlp
│   ├── gwnote/
│   │   ├── common.inc
│   │   ├── defguid.cpp
│   │   ├── dllmain.cpp
│   │   ├── dllmain.h
│   │   ├── envhost.cpp
│   │   ├── envhost.h
│   │   ├── factory.cpp
│   │   ├── factory.h
│   │   ├── gwnote.def
│   │   ├── gwnote.rc
│   │   ├── gwnote.rcv
│   │   ├── init.cpp
│   │   ├── init.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── pch.hxx
│   │   ├── privunk.cpp
│   │   ├── privunk.h
│   │   ├── razbld.bat
│   │   ├── resource.h
│   │   ├── selfreg.inf
│   │   └── sources
│   ├── iecont/
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── resdll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── abhot.bmp
│   │   ├── bactrl.idl
│   │   ├── badata.cpp
│   │   ├── badata.h
│   │   ├── baprop.cpp
│   │   ├── baprop.h
│   │   ├── basicim2.idl
│   │   ├── baui.cpp
│   │   ├── baui.h
│   │   ├── blctl.def
│   │   ├── blctl.ico
│   │   ├── blctl.rc
│   │   ├── blframe.cpp
│   │   ├── blframe.h
│   │   ├── blframe.ico
│   │   ├── blframehot.ico
│   │   ├── blhost.cpp
│   │   ├── blhost.h
│   │   ├── bllist.cpp
│   │   ├── bllist.h
│   │   ├── blobevnt.cpp
│   │   ├── blobevnt.h
│   │   ├── blview.rgs
│   │   ├── blwhist.ico
│   │   ├── clsfact.cpp
│   │   ├── clsfact.h
│   │   ├── clutil.cpp
│   │   ├── clutil.h
│   │   ├── dirs
│   │   ├── dispid.h
│   │   ├── face.bmp
│   │   ├── fl.cmd
│   │   ├── globals.h
│   │   ├── guid.h
│   │   ├── hotlinks.cpp
│   │   ├── hotlinks.h
│   │   ├── iecont.rc
│   │   ├── mdispid.h
│   │   ├── ourguid.h
│   │   ├── pch.hxx
│   │   ├── resource.h
│   │   └── stdafx.cpp
│   ├── import/
│   │   ├── athena16/
│   │   │   ├── ath16imp.cpp
│   │   │   ├── ath16imp.h
│   │   │   ├── impath16.cpp
│   │   │   ├── impath16.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── eudora/
│   │   │   ├── eudora.txt
│   │   │   ├── eudrimp.cpp
│   │   │   ├── eudrimp.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── exchange/
│   │   │   ├── exchimp.cpp
│   │   │   ├── makefile
│   │   │   ├── mapiconv.cpp
│   │   │   ├── mapiconv.h
│   │   │   └── sources
│   │   ├── netscape/
│   │   │   ├── commimp.cpp
│   │   │   ├── commimp.h
│   │   │   ├── makefile
│   │   │   ├── netscape.txt
│   │   │   ├── netsimp.cpp
│   │   │   ├── netsimp.h
│   │   │   ├── nscp.doc
│   │   │   └── sources
│   │   ├── oe4/
│   │   │   ├── makefile
│   │   │   ├── oe4imp.cpp
│   │   │   ├── oe4imp.h
│   │   │   └── sources
│   │   ├── pch/
│   │   │   ├── empty.cxx
│   │   │   ├── makefile
│   │   │   ├── pch.hxx
│   │   │   └── sources
│   │   ├── abimport.cpp
│   │   ├── abimport.h
│   │   ├── comconv.cpp
│   │   ├── comconv.h
│   │   ├── common.inc
│   │   ├── dirs
│   │   ├── dllmain.cpp
│   │   ├── dllmain.h
│   │   ├── export.cpp
│   │   ├── factory.cpp
│   │   ├── factory.h
│   │   ├── folders.bmp
│   │   ├── imnimp.def
│   │   ├── imnimp.mk
│   │   ├── imnimp.rc
│   │   ├── import.bmp
│   │   ├── import.cpp
│   │   ├── import.h
│   │   ├── migrate.ico
│   │   ├── newdel.cpp
│   │   ├── newdel.h
│   │   ├── reg.src
│   │   ├── selfreg.src
│   │   ├── strconst.h
│   │   └── strings.src
│   ├── inc/
│   │   ├── athena16.h
│   │   ├── bmapi.h
│   │   ├── bytestm.h
│   │   ├── capiutil.h
│   │   ├── demand.h
│   │   ├── envcid.h
│   │   ├── envguid.h
│   │   ├── error.h
│   │   ├── hotdisp.h
│   │   ├── hotwiz.idl
│   │   ├── icwacct.h
│   │   ├── list.h
│   │   ├── macdupls.h
│   │   ├── makefile
│   │   ├── migerror.h
│   │   ├── mimeolep.h
│   │   ├── mirror.h
│   │   ├── msoedbg.h
│   │   ├── msoejunk.idl
│   │   ├── msoeopt.h
│   │   ├── msoeprop.idl
│   │   ├── msoert.h
│   │   ├── newimp.h
│   │   ├── notify.h
│   │   ├── privunk.h
│   │   ├── qstrcmpi.h
│   │   ├── shared.h
│   │   ├── sources
│   │   ├── sterror.h
│   │   ├── strparse.h
│   │   ├── wstrpar.h
│   │   └── x16menu.h
│   ├── inetcomm/
│   │   ├── apitest/
│   │   │   ├── iconsole/
│   │   │   │   ├── iconsole.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── main.h
│   │   │   │   ├── makefile
│   │   │   │   ├── nntpcall.cpp
│   │   │   │   ├── nntpcall.h
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── pch.h
│   │   │   │   ├── pop3call.cpp
│   │   │   │   ├── pop3call.h
│   │   │   │   ├── rascall.cpp
│   │   │   │   ├── rascall.h
│   │   │   │   ├── smtpcall.cpp
│   │   │   │   ├── smtpcall.h
│   │   │   │   └── sources
│   │   │   ├── moletest/
│   │   │   │   ├── moletest.cpp
│   │   │   │   ├── moletest.rc
│   │   │   │   └── resource.h
│   │   │   ├── oedump/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── main.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── trawl/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── main.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── trawler.cpp
│   │   │   │   └── trawler.h
│   │   │   └── dirs
│   │   ├── build/
│   │   │   ├── icomm16.def
│   │   │   ├── inetcomm.def
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── common/
│   │   │   ├── attach.cpp
│   │   │   ├── attmenu.cpp
│   │   │   ├── attmenu.h
│   │   │   ├── makefile
│   │   │   ├── pch.hxx
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── defguid.cpp
│   │   │   ├── dllmain.cpp
│   │   │   ├── dllmain.h
│   │   │   ├── factory.cpp
│   │   │   ├── factory.h
│   │   │   ├── icomm16.def
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ess/
│   │   │   ├── nmasn/
│   │   │   │   ├── crypttls.h
│   │   │   │   ├── dbgdef.h
│   │   │   │   ├── msasn1.h
│   │   │   │   ├── msber.h
│   │   │   │   ├── msber.inl
│   │   │   │   ├── msper.h
│   │   │   │   ├── pkialloc.h
│   │   │   │   ├── pkiasn1.h
│   │   │   │   └── utf8.h
│   │   │   ├── oss/
│   │   │   │   ├── certprot.h
│   │   │   │   ├── crtem.h
│   │   │   │   ├── crypthlp.h
│   │   │   │   ├── crypttls.h
│   │   │   │   ├── dbgdef.h
│   │   │   │   ├── global.hxx
│   │   │   │   ├── ossconv.h
│   │   │   │   ├── ossutil.h
│   │   │   │   ├── pkialloc.h
│   │   │   │   ├── unicode.h
│   │   │   │   └── utf8.h
│   │   │   ├── asn1.bat
│   │   │   ├── debug.cpp
│   │   │   ├── demand2.cpp
│   │   │   ├── demand2.h
│   │   │   ├── dir.asn
│   │   │   ├── ess.asn
│   │   │   ├── ess.cpp
│   │   │   ├── ess.h
│   │   │   ├── essasn.cpp
│   │   │   ├── essmime.cpp
│   │   │   ├── essout.h
│   │   │   ├── makefile
│   │   │   ├── ossconv.cpp
│   │   │   ├── ossutil.cpp
│   │   │   ├── pkialloc.cpp
│   │   │   ├── pkiasn1.cpp
│   │   │   ├── sources
│   │   │   └── utf8.cpp
│   │   ├── exrwlck/
│   │   │   ├── exrwlck.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── fntcache/
│   │   │   ├── fontcash.cpp
│   │   │   ├── fontcash.h
│   │   │   ├── list.h
│   │   │   ├── makefile
│   │   │   ├── pch.hxx
│   │   │   └── sources
│   │   ├── imnxport/
│   │   │   ├── asynconn.cpp
│   │   │   ├── asynconn.h
│   │   │   ├── davdef.h
│   │   │   ├── davparse.cpp
│   │   │   ├── davparse.h
│   │   │   ├── davprops.h
│   │   │   ├── davstrs.h
│   │   │   ├── imap4.cpp
│   │   │   ├── imap4.h
│   │   │   ├── imap4.rtf
│   │   │   ├── imnxport.rtf
│   │   │   ├── ixpbase.cpp
│   │   │   ├── ixpbase.h
│   │   │   ├── ixphttpm.cpp
│   │   │   ├── ixphttpm.h
│   │   │   ├── ixpnntp.cpp
│   │   │   ├── ixpnntp.h
│   │   │   ├── ixppop3.cpp
│   │   │   ├── ixppop3.h
│   │   │   ├── ixpras.cpp
│   │   │   ├── ixpras.h
│   │   │   ├── ixpsmtp.cpp
│   │   │   ├── ixpsmtp.h
│   │   │   ├── ixpurl.cpp
│   │   │   ├── ixpurl.h
│   │   │   ├── ixputil.cpp
│   │   │   ├── ixputil.h
│   │   │   ├── lookup.cpp
│   │   │   ├── lookup.h
│   │   │   ├── makefile
│   │   │   ├── pch.hxx
│   │   │   ├── propfind.cpp
│   │   │   ├── propfind.h
│   │   │   ├── range.cpp
│   │   │   ├── range.h
│   │   │   ├── range.rtf
│   │   │   ├── sicily.cpp
│   │   │   ├── sicily.h
│   │   │   ├── sources
│   │   │   ├── strtokex.c
│   │   │   ├── thorsspi.cpp
│   │   │   └── thorsspi.h
│   │   ├── inc/
│   │   │   ├── empty.cxx
│   │   │   ├── exrwlck.h
│   │   │   ├── htmlstr.h
│   │   │   ├── icdebug.h
│   │   │   ├── icoint.h
│   │   │   ├── icutil.h
│   │   │   ├── makefile
│   │   │   ├── pch.hxx
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── strconst.h
│   │   ├── mepad/
│   │   │   ├── defguid.cpp
│   │   │   ├── demand.cpp
│   │   │   ├── demand.h
│   │   │   ├── dochost.cpp
│   │   │   ├── dochost.h
│   │   │   ├── frame.cpp
│   │   │   ├── frame.h
│   │   │   ├── globals.h
│   │   │   ├── makefile
│   │   │   ├── mehost.cpp
│   │   │   ├── mehost.h
│   │   │   ├── mepad.cpp
│   │   │   ├── mepad.dsp
│   │   │   ├── mepad.dsw
│   │   │   ├── mepad.ico
│   │   │   ├── mepad.rc
│   │   │   ├── mepadrt.h
│   │   │   ├── pch.cpp
│   │   │   ├── pch.hxx
│   │   │   ├── resource.h
│   │   │   ├── toolbar.bmp
│   │   │   ├── util.cpp
│   │   │   └── util.h
│   │   ├── mimeedit/
│   │   │   ├── attrun.h
│   │   │   ├── basemht.cpp
│   │   │   ├── basemht.h
│   │   │   ├── body.cpp
│   │   │   ├── body.h
│   │   │   ├── bodyutil.cpp
│   │   │   ├── bodyutil.h
│   │   │   ├── doc.cpp
│   │   │   ├── doc.h
│   │   │   ├── dochost.cpp
│   │   │   ├── dochost.h
│   │   │   ├── fmtbar.cpp
│   │   │   ├── fmtbar.h
│   │   │   ├── frames.cpp
│   │   │   ├── frames.h
│   │   │   ├── hash.cpp
│   │   │   ├── hash.h
│   │   │   ├── makefile
│   │   │   ├── mhtml.cpp
│   │   │   ├── mhtml.h
│   │   │   ├── mimeapi.cpp
│   │   │   ├── mimeutil.cpp
│   │   │   ├── mimeutil.h
│   │   │   ├── oleutil.cpp
│   │   │   ├── oleutil.h
│   │   │   ├── pch.hxx
│   │   │   ├── plainstm.cpp
│   │   │   ├── plainstm.h
│   │   │   ├── saferun.cpp
│   │   │   ├── saferun.h
│   │   │   ├── saveatt.cpp
│   │   │   ├── saveatt.h
│   │   │   ├── secmgr.cpp
│   │   │   ├── secmgr.h
│   │   │   ├── sources
│   │   │   ├── spell.cpp
│   │   │   ├── spell.h
│   │   │   ├── tags.cpp
│   │   │   ├── tags.h
│   │   │   ├── triutil.cpp
│   │   │   ├── triutil.h
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── viewsrc.cpp
│   │   │   ├── viewsrc.h
│   │   │   ├── wvt.cpp
│   │   │   └── wvtp.h
│   │   ├── mimeole/
│   │   │   ├── mimetest/
│   │   │   │   ├── makefile
│   │   │   │   ├── mimetest.cpp
│   │   │   │   ├── mimetest.h
│   │   │   │   ├── pch.h
│   │   │   │   └── sources
│   │   │   ├── smimetst/
│   │   │   │   ├── assert.cpp
│   │   │   │   ├── attrib.cpp
│   │   │   │   ├── attrib.h
│   │   │   │   ├── data.h
│   │   │   │   ├── dbgutil.cpp
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── demand.cpp
│   │   │   │   ├── demand.h
│   │   │   │   ├── encode.cpp
│   │   │   │   ├── encode.h
│   │   │   │   ├── encrypt.cpp
│   │   │   │   ├── instring.cpp
│   │   │   │   ├── instring.h
│   │   │   │   ├── instring.rc
│   │   │   │   ├── item.h
│   │   │   │   ├── maillist.cpp
│   │   │   │   ├── maillist.h
│   │   │   │   ├── makefile
│   │   │   │   ├── myassert.h
│   │   │   │   ├── receipt.cpp
│   │   │   │   ├── receipt.h
│   │   │   │   ├── reg.cpp
│   │   │   │   ├── reg.h
│   │   │   │   ├── sign.cpp
│   │   │   │   ├── sign.h
│   │   │   │   ├── smimetst.cpp
│   │   │   │   ├── smimetst.def
│   │   │   │   ├── smimetst.h
│   │   │   │   ├── smimetst.rc
│   │   │   │   ├── smtpcall.cpp
│   │   │   │   ├── smtpcall.h
│   │   │   │   ├── sources
│   │   │   │   ├── wabstuff.cpp
│   │   │   │   └── wabstuff.h
│   │   │   ├── addparse.cpp
│   │   │   ├── addparse.h
│   │   │   ├── addrenum.cpp
│   │   │   ├── addrenum.h
│   │   │   ├── addressx.cpp
│   │   │   ├── addressx.h
│   │   │   ├── bindstm.cpp
│   │   │   ├── bindstm.h
│   │   │   ├── binhex.cpp
│   │   │   ├── binhex.h
│   │   │   ├── bookbody.cpp
│   │   │   ├── bookbody.h
│   │   │   ├── booktre2.cpp
│   │   │   ├── booktree.cpp
│   │   │   ├── booktree.h
│   │   │   ├── bytebuff.cpp
│   │   │   ├── bytebuff.h
│   │   │   ├── capistm.cpp
│   │   │   ├── capistm.h
│   │   │   ├── capistm4.doc
│   │   │   ├── capitype.h
│   │   │   ├── contain2.cpp
│   │   │   ├── containx.cpp
│   │   │   ├── containx.h
│   │   │   ├── cryptdbg.cpp
│   │   │   ├── cryptdbg.h
│   │   │   ├── enriched.cpp
│   │   │   ├── enriched.h
│   │   │   ├── enumhead.cpp
│   │   │   ├── enumhead.h
│   │   │   ├── enumprop.cpp
│   │   │   ├── enumprop.h
│   │   │   ├── ibdylock.cpp
│   │   │   ├── ibdylock.h
│   │   │   ├── ibdystm.cpp
│   │   │   ├── ibdystm.h
│   │   │   ├── inetcode.cpp
│   │   │   ├── inetconv.cpp
│   │   │   ├── inetconv.h
│   │   │   ├── inetdate.cpp
│   │   │   ├── inetprot.cpp
│   │   │   ├── inetprot.h
│   │   │   ├── inetstm.cpp
│   │   │   ├── inetstm.h
│   │   │   ├── internat.cpp
│   │   │   ├── internat.h
│   │   │   ├── macapi.cpp
│   │   │   ├── makefile
│   │   │   ├── mhtmlurl.cpp
│   │   │   ├── mhtmlurl.h
│   │   │   ├── mimeapi.cpp
│   │   │   ├── mimeapi.h
│   │   │   ├── mimeole.doc
│   │   │   ├── mimeole.old
│   │   │   ├── msgmon.cpp
│   │   │   ├── msgmon.h
│   │   │   ├── objheap.cpp
│   │   │   ├── objheap.h
│   │   │   ├── objpool.h
│   │   │   ├── objres.cpp
│   │   │   ├── objres.h
│   │   │   ├── olealloc.cpp
│   │   │   ├── olealloc.h
│   │   │   ├── partial.cpp
│   │   │   ├── partial.h
│   │   │   ├── pch.hxx
│   │   │   ├── rfc1522.cpp
│   │   │   ├── security.doc
│   │   │   ├── smime.cpp
│   │   │   ├── smime.doc
│   │   │   ├── smime.h
│   │   │   ├── smimecap.cpp
│   │   │   ├── sources
│   │   │   ├── stackstr.h
│   │   │   ├── stmlock.cpp
│   │   │   ├── stmlock.h
│   │   │   ├── symcache.cpp
│   │   │   ├── symcache.h
│   │   │   ├── textstm.cpp
│   │   │   ├── textstm.h
│   │   │   ├── trigger.cpp
│   │   │   ├── variantx.cpp
│   │   │   ├── variantx.h
│   │   │   ├── vstream.cpp
│   │   │   ├── vstream.h
│   │   │   ├── webdocs.cpp
│   │   │   ├── webdocs.h
│   │   │   ├── webpage.cpp
│   │   │   ├── webpage.h
│   │   │   └── wraptext.cpp
│   │   ├── res/
│   │   │   ├── athver.tmp
│   │   │   ├── attrun.dlg
│   │   │   ├── csfmtpar.dlg
│   │   │   ├── default.ico
│   │   │   ├── fmtbar.bmp
│   │   │   ├── fmtbarht.bmp
│   │   │   ├── fmtpar.dlg
│   │   │   ├── font.bmp
│   │   │   ├── inetcomm.rc
│   │   │   ├── inetcomm.rcv
│   │   │   ├── inetres.h
│   │   │   ├── inline.htm
│   │   │   ├── ldap2.ico
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── msgprop.dlg
│   │   │   ├── pane32ht.bmp
│   │   │   ├── pane32nm.bmp
│   │   │   ├── reg.src
│   │   │   ├── saveatt.dlg
│   │   │   ├── selfreg.src
│   │   │   ├── sound.dlg
│   │   │   ├── sound.ico
│   │   │   ├── sources
│   │   │   ├── spell.dlg
│   │   │   ├── strings.src
│   │   │   ├── token.per
│   │   │   └── wizard.bmp
│   │   ├── resdummy/
│   │   │   ├── inetcomm.rcv
│   │   │   ├── inetdum.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── common.inc
│   │   ├── dirs
│   │   ├── icprop.bat
│   │   └── msoe.manifest
│   ├── logwatch/
│   │   ├── logwatch.cpp
│   │   ├── logwatch.rc
│   │   ├── makefile
│   │   ├── pch.hxx
│   │   ├── resource.h
│   │   └── sources
│   ├── macbuild/
│   │   ├── debug/
│   │   │   ├── cryptdlg.rlb
│   │   │   └── inetcomm.rlb
│   │   ├── retail/
│   │   │   ├── cryptdlg.rlb
│   │   │   └── inetcomm.rlb
│   │   ├── dirs
│   │   └── makefil0
│   ├── mailnews/
│   │   ├── bactrl/
│   │   │   ├── bactrl.idl
│   │   │   ├── badata.cpp
│   │   │   ├── badata.h
│   │   │   ├── baprop.cpp
│   │   │   ├── baprop.h
│   │   │   ├── baui.cpp
│   │   │   ├── baui.h
│   │   │   ├── bllist.cpp
│   │   │   ├── bllist.h
│   │   │   ├── blobevnt.cpp
│   │   │   ├── blobevnt.h
│   │   │   ├── clutil.cpp
│   │   │   ├── clutil.h
│   │   │   ├── makefile
│   │   │   ├── mdisp.idl
│   │   │   ├── mdispid.h
│   │   │   └── sources
│   │   ├── build/
│   │   │   ├── browse.inc
│   │   │   ├── dummy16.cpp
│   │   │   ├── mailnews.def
│   │   │   ├── mailnews.exe
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── msoe.manifest
│   │   │   ├── msoe.rc
│   │   │   ├── msoe.rcv
│   │   │   ├── razbld.bat
│   │   │   ├── reg.src
│   │   │   ├── selfreg.src
│   │   │   ├── sources
│   │   │   └── strings.src
│   │   ├── common/
│   │   │   ├── about.cpp
│   │   │   ├── acctcach.cpp
│   │   │   ├── acctcach.h
│   │   │   ├── acctutil.cpp
│   │   │   ├── acctutil.h
│   │   │   ├── attman.cpp
│   │   │   ├── attman.h
│   │   │   ├── cererdlg.cpp
│   │   │   ├── columns.cpp
│   │   │   ├── columns.h
│   │   │   ├── conman.cpp
│   │   │   ├── conman.h
│   │   │   ├── ddfldbar.h
│   │   │   ├── dragdrop.cpp
│   │   │   ├── dragdrop.h
│   │   │   ├── envfact.cpp
│   │   │   ├── envfact.h
│   │   │   ├── find.cpp
│   │   │   ├── find.h
│   │   │   ├── finder.cpp
│   │   │   ├── finder.h
│   │   │   ├── flagconv.cpp
│   │   │   ├── flagconv.h
│   │   │   ├── fldbar.cpp
│   │   │   ├── fldbar.h
│   │   │   ├── fldrprop.cpp
│   │   │   ├── fldrprop.h
│   │   │   ├── fontnsc.cpp
│   │   │   ├── fontnsc.h
│   │   │   ├── fonts.cpp
│   │   │   ├── fonts.h
│   │   │   ├── goptions.cpp
│   │   │   ├── goptions.h
│   │   │   ├── grplist2.cpp
│   │   │   ├── grplist2.h
│   │   │   ├── hotlinks.cpp
│   │   │   ├── hotlinks.h
│   │   │   ├── imagelst.cpp
│   │   │   ├── imagelst.h
│   │   │   ├── imnapi.cpp
│   │   │   ├── imnapi.h
│   │   │   ├── impapi.cpp
│   │   │   ├── impapi.h
│   │   │   ├── imsgcont.h
│   │   │   ├── inetcfg.cpp
│   │   │   ├── inetcfg.h
│   │   │   ├── inetdef.cpp
│   │   │   ├── inetdef.h
│   │   │   ├── infcolum.cpp
│   │   │   ├── infcolum.h
│   │   │   ├── inireg.cpp
│   │   │   ├── inpobj.cpp
│   │   │   ├── inpobj.h
│   │   │   ├── ipab.cpp
│   │   │   ├── ipab.h
│   │   │   ├── iso8601.cpp
│   │   │   ├── iso8601.h
│   │   │   ├── itbar.cpp
│   │   │   ├── itbar.h
│   │   │   ├── layout.cpp
│   │   │   ├── layout.h
│   │   │   ├── makefile
│   │   │   ├── mbcallbk.cpp
│   │   │   ├── mbcallbk.h
│   │   │   ├── menuutil.cpp
│   │   │   ├── menuutil.h
│   │   │   ├── mimeutil.cpp
│   │   │   ├── mimeutil.h
│   │   │   ├── mru.cpp
│   │   │   ├── mru.h
│   │   │   ├── multlang.cpp
│   │   │   ├── multlang.h
│   │   │   ├── oetag.cpp
│   │   │   ├── oetag.h
│   │   │   ├── oleutil.cpp
│   │   │   ├── oleutil.h
│   │   │   ├── optbckt.cpp
│   │   │   ├── optbckt.h
│   │   │   ├── outbar.cpp
│   │   │   ├── outbar.h
│   │   │   ├── passdlg.cpp
│   │   │   ├── passdlg.h
│   │   │   ├── password.h
│   │   │   ├── propbckt.cpp
│   │   │   ├── propbckt.h
│   │   │   ├── rasapi.cpp
│   │   │   ├── rasapi.h
│   │   │   ├── regutil.cpp
│   │   │   ├── regutil.h
│   │   │   ├── reutil.cpp
│   │   │   ├── reutil.h
│   │   │   ├── safepnt.h
│   │   │   ├── sechtml.cpp
│   │   │   ├── sechtml.h
│   │   │   ├── seclabel.cpp
│   │   │   ├── seclabel.h
│   │   │   ├── secutil.cpp
│   │   │   ├── secutil.h
│   │   │   ├── serverq.cpp
│   │   │   ├── serverq.h
│   │   │   ├── sigs.cpp
│   │   │   ├── sigs.h
│   │   │   ├── simpstr.cpp
│   │   │   ├── simpstr.h
│   │   │   ├── sources
│   │   │   ├── spell.cpp
│   │   │   ├── spell.h
│   │   │   ├── srtarray.cpp
│   │   │   ├── srtarray.h
│   │   │   ├── statbar.cpp
│   │   │   ├── statbar.h
│   │   │   ├── statnery.cpp
│   │   │   ├── statnery.h
│   │   │   ├── statwiz.cpp
│   │   │   ├── statwiz.h
│   │   │   ├── storfldr.cpp
│   │   │   ├── storfldr.h
│   │   │   ├── strtokex.c
│   │   │   ├── subscr.cpp
│   │   │   ├── subscr.h
│   │   │   ├── tbbands.cpp
│   │   │   ├── tbbands.h
│   │   │   ├── tbinfo.cpp
│   │   │   ├── tbinfo.h
│   │   │   ├── thumb.cpp
│   │   │   ├── thumb.h
│   │   │   ├── tmap.h
│   │   │   ├── treeview.cpp
│   │   │   ├── treeview.h
│   │   │   ├── url.cpp
│   │   │   ├── url.h
│   │   │   ├── urltest.h
│   │   │   ├── useragnt.cpp
│   │   │   ├── useragnt.h
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── xpcomm.cpp
│   │   │   ├── xpcomm.h
│   │   │   ├── xputil.cpp
│   │   │   └── xputil.h
│   │   ├── extinc/
│   │   │   ├── envelope.h
│   │   │   ├── mso.h
│   │   │   ├── msoci.h
│   │   │   ├── msodebug.h
│   │   │   ├── msostd.h
│   │   │   └── msouser.h
│   │   ├── fechrcnv/
│   │   │   ├── convbase.cpp
│   │   │   ├── convbase.h
│   │   │   ├── detjpncs.c
│   │   │   ├── euc2sjis.c
│   │   │   ├── fechrcnv.h
│   │   │   ├── hzgbin.cpp
│   │   │   ├── hzgbin.h
│   │   │   ├── hzgbout.cpp
│   │   │   ├── hzgbout.h
│   │   │   ├── jisin.cpp
│   │   │   ├── jisin.h
│   │   │   ├── kscin.cpp
│   │   │   ├── kscin.h
│   │   │   ├── kscout.cpp
│   │   │   ├── kscout.h
│   │   │   ├── makefile
│   │   │   ├── pc2unix.c
│   │   │   ├── pch.hxx
│   │   │   ├── pch_c.h
│   │   │   ├── sjis2euc.c
│   │   │   ├── sjis2jis.c
│   │   │   ├── sources
│   │   │   ├── status.c
│   │   │   └── unix2pc.c
│   │   ├── help/
│   │   │   ├── mailnews.h
│   │   │   ├── msoe.chm
│   │   │   ├── msoe.cnt
│   │   │   └── msoe.hlp
│   │   ├── http/
│   │   │   ├── httpserv.cpp
│   │   │   ├── httpserv.h
│   │   │   ├── httputil.cpp
│   │   │   ├── httputil.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── imap/
│   │   │   ├── imapsync.cpp
│   │   │   ├── imapsync.h
│   │   │   ├── imapute.cpp
│   │   │   ├── imapute.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── addrlist.h
│   │   │   ├── cmdtargt.h
│   │   │   ├── empty.cxx
│   │   │   ├── htmlstr.h
│   │   │   ├── imaildlg.h
│   │   │   ├── imnglobl.h
│   │   │   ├── listtemp.h
│   │   │   ├── makefile
│   │   │   ├── mpropdlg.h
│   │   │   ├── msoedisp.h
│   │   │   ├── msoeobj.idl
│   │   │   ├── oerules.idl
│   │   │   ├── oestore.idl
│   │   │   ├── optdlg.h
│   │   │   ├── ourguid.h
│   │   │   ├── papres.h
│   │   │   ├── pch.hxx
│   │   │   ├── rasdlgsp.h
│   │   │   ├── rulesdlg.h
│   │   │   ├── sources
│   │   │   ├── strconst.h
│   │   │   ├── syncop.h
│   │   │   ├── tbcustom.h
│   │   │   ├── thormsgs.h
│   │   │   ├── wabp.h
│   │   │   └── workoff.h
│   │   ├── lib/
│   │   │   └── icap.lib
│   │   ├── mail/
│   │   │   ├── adbar.cpp
│   │   │   ├── adbar.h
│   │   │   ├── addrobj.cpp
│   │   │   ├── addrobj.h
│   │   │   ├── bodybar.cpp
│   │   │   ├── bodybar.h
│   │   │   ├── bodyutil.cpp
│   │   │   ├── bodyutil.h
│   │   │   ├── frntbody.cpp
│   │   │   ├── frntbody.h
│   │   │   ├── header.cpp
│   │   │   ├── header.h
│   │   │   ├── ibodyobj.h
│   │   │   ├── ibodyopt.h
│   │   │   ├── iheader.h
│   │   │   ├── imailcmn.h
│   │   │   ├── imsgsite.h
│   │   │   ├── mailfldr.cpp
│   │   │   ├── mailfldr.h
│   │   │   ├── mailopt.h
│   │   │   ├── mailutil.cpp
│   │   │   ├── mailutil.h
│   │   │   ├── makefile
│   │   │   ├── mapiutil.cpp
│   │   │   ├── mapiutil.h
│   │   │   ├── mehost.cpp
│   │   │   ├── mehost.h
│   │   │   ├── msgprop.cpp
│   │   │   ├── msgprop.h
│   │   │   ├── msgsite.cpp
│   │   │   ├── msgsite.h
│   │   │   ├── note.cpp
│   │   │   ├── note.h
│   │   │   ├── options.cpp
│   │   │   ├── options.h
│   │   │   ├── optres.h
│   │   │   ├── receipts.cpp
│   │   │   ├── receipts.h
│   │   │   ├── rtf2html.h
│   │   │   ├── sources
│   │   │   ├── uidlcmn.h
│   │   │   ├── wells.cpp
│   │   │   └── wells.h
│   │   ├── news/
│   │   │   ├── grpdlg.h
│   │   │   ├── makefile
│   │   │   ├── newsdlgs.h
│   │   │   ├── newsstor.cpp
│   │   │   ├── newsstor.h
│   │   │   ├── newsutil.cpp
│   │   │   ├── newsutil.h
│   │   │   ├── order.cpp
│   │   │   ├── order.h
│   │   │   ├── pickgrp.cpp
│   │   │   ├── pickgrp.h
│   │   │   ├── range.cpp
│   │   │   ├── range.h
│   │   │   ├── rangetst.h
│   │   │   └── sources
│   │   ├── om/
│   │   │   ├── basedisp.cpp
│   │   │   ├── basedisp.h
│   │   │   ├── folders.cpp
│   │   │   ├── folders.h
│   │   │   ├── makefile
│   │   │   ├── message.cpp
│   │   │   ├── message.h
│   │   │   ├── oedocs.cpp
│   │   │   ├── oedocs.h
│   │   │   ├── session.cpp
│   │   │   ├── session.h
│   │   │   ├── sources
│   │   │   ├── table.cpp
│   │   │   └── table.h
│   │   ├── onestop/
│   │   │   ├── makefile
│   │   │   ├── offsync.cpp
│   │   │   ├── onestop.h
│   │   │   ├── sources
│   │   │   ├── syncenum.cpp
│   │   │   ├── syncenum.h
│   │   │   ├── synchndl.cpp
│   │   │   ├── synchndl.h
│   │   │   ├── syncprop.cpp
│   │   │   └── syncprop.h
│   │   ├── resdummy/
│   │   │   ├── maildummy.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── thor.rcv
│   │   ├── rules/
│   │   │   ├── actions.cpp
│   │   │   ├── actions.h
│   │   │   ├── addrrule.cpp
│   │   │   ├── addrrule.h
│   │   │   ├── aplyrule.cpp
│   │   │   ├── aplyrule.h
│   │   │   ├── criteria.cpp
│   │   │   ├── criteria.h
│   │   │   ├── editrule.cpp
│   │   │   ├── editrule.h
│   │   │   ├── junkrule.cpp
│   │   │   ├── junkrule.h
│   │   │   ├── makefile
│   │   │   ├── rule.cpp
│   │   │   ├── rule.h
│   │   │   ├── ruledesc.cpp
│   │   │   ├── ruledesc.h
│   │   │   ├── rulesmgr.cpp
│   │   │   ├── rulesmgr.h
│   │   │   ├── rulesui.cpp
│   │   │   ├── rulesui.h
│   │   │   ├── ruleutil.cpp
│   │   │   ├── ruleutil.h
│   │   │   ├── sources
│   │   │   ├── spamui.cpp
│   │   │   ├── spamui.h
│   │   │   ├── viewsui.cpp
│   │   │   └── viewsui.h
│   │   ├── shell/
│   │   │   ├── acctview.cpp
│   │   │   ├── acctview.h
│   │   │   ├── bmapi.cpp
│   │   │   ├── browser.cpp
│   │   │   ├── browser.h
│   │   │   ├── cdrptrgt.h
│   │   │   ├── cexticon.cpp
│   │   │   ├── cexticon.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── dllmain.h
│   │   │   ├── factory.cpp
│   │   │   ├── factory.h
│   │   │   ├── fidcpriv.h
│   │   │   ├── frntpage.cpp
│   │   │   ├── frntpage.h
│   │   │   ├── init.h
│   │   │   ├── instance.cpp
│   │   │   ├── instance.h
│   │   │   ├── makefile
│   │   │   ├── migrate.cpp
│   │   │   ├── migrate.h
│   │   │   ├── multiusr.cpp
│   │   │   ├── multiusr.h
│   │   │   ├── navpane.cpp
│   │   │   ├── navpane.h
│   │   │   ├── rundll.cpp
│   │   │   ├── smapi.cpp
│   │   │   ├── smapi16.cpp
│   │   │   ├── smapimem.h
│   │   │   ├── sources
│   │   │   ├── tipday.cpp
│   │   │   └── tipday.h
│   │   ├── spooler/
│   │   │   ├── enginit.cpp
│   │   │   ├── httptask.cpp
│   │   │   ├── httptask.h
│   │   │   ├── imaptask.cpp
│   │   │   ├── imaptask.h
│   │   │   ├── makefile
│   │   │   ├── newstask.cpp
│   │   │   ├── newstask.h
│   │   │   ├── ontask.cpp
│   │   │   ├── ontask.h
│   │   │   ├── pop3task.cpp
│   │   │   ├── pop3task.h
│   │   │   ├── smtptask.cpp
│   │   │   ├── smtptask.h
│   │   │   ├── sources
│   │   │   ├── spengine.cpp
│   │   │   ├── spengine.h
│   │   │   ├── spoolapi.h
│   │   │   ├── spoolui.cpp
│   │   │   ├── spoolui.h
│   │   │   ├── taskutil.cpp
│   │   │   ├── taskutil.h
│   │   │   ├── watchtsk.cpp
│   │   │   └── watchtsk.h
│   │   ├── store/
│   │   │   ├── cleanup.cpp
│   │   │   ├── cleanup.h
│   │   │   ├── dbimpl.h
│   │   │   ├── enumfold.cpp
│   │   │   ├── enumfold.h
│   │   │   ├── enummsgs.cpp
│   │   │   ├── enummsgs.h
│   │   │   ├── enumsync.cpp
│   │   │   ├── enumsync.h
│   │   │   ├── findfold.cpp
│   │   │   ├── findfold.h
│   │   │   ├── fldrsync.cpp
│   │   │   ├── fldrsync.h
│   │   │   ├── istore.cpp
│   │   │   ├── istore.h
│   │   │   ├── locstore.cpp
│   │   │   ├── locstore.h
│   │   │   ├── makefile
│   │   │   ├── msgfldr.cpp
│   │   │   ├── msgfldr.h
│   │   │   ├── msgtable.cpp
│   │   │   ├── msgtable.h
│   │   │   ├── newfldr.cpp
│   │   │   ├── newfldr.h
│   │   │   ├── playback.cpp
│   │   │   ├── playback.h
│   │   │   ├── sources
│   │   │   ├── store.cpp
│   │   │   ├── store.h
│   │   │   ├── storecb.cpp
│   │   │   ├── storecb.h
│   │   │   ├── storsync.cpp
│   │   │   ├── storsync.h
│   │   │   ├── storutil.cpp
│   │   │   ├── storutil.h
│   │   │   ├── sync.cpp
│   │   │   └── sync.h
│   │   ├── util/
│   │   │   ├── exchrep/
│   │   │   │   ├── defguid.h
│   │   │   │   ├── exchole.cpp
│   │   │   │   ├── exchrep.cpp
│   │   │   │   ├── exchrep.def
│   │   │   │   ├── exchrep.h
│   │   │   │   ├── exchrep.mak
│   │   │   │   ├── exchrep.mdp
│   │   │   │   ├── exchrep.ncb
│   │   │   │   ├── mapiconv.cpp
│   │   │   │   └── mapiconv.h
│   │   │   ├── imntnef/
│   │   │   │   ├── imntnef.cpp
│   │   │   │   ├── imntnef.def
│   │   │   │   ├── imntnef.h
│   │   │   │   ├── imntnef.mak
│   │   │   │   ├── imntnef.mdp
│   │   │   │   └── imntnef.ncb
│   │   │   ├── thormail.bat
│   │   │   └── thornews.bat
│   │   ├── view/
│   │   │   ├── listevt.h
│   │   │   ├── makefile
│   │   │   ├── msglist.cpp
│   │   │   ├── msglist.h
│   │   │   ├── msgview.cpp
│   │   │   ├── msgview.h
│   │   │   └── sources
│   │   ├── common.inc
│   │   ├── dirs
│   │   ├── m.bat
│   │   └── w16dirs
│   ├── mapitest/
│   │   ├── sample.cli/
│   │   │   ├── _scode.h
│   │   │   ├── _tags.h
│   │   │   ├── bitmap.c
│   │   │   ├── bitmap.h
│   │   │   ├── client.c
│   │   │   ├── client.h
│   │   │   ├── client.ico
│   │   │   ├── client.rc
│   │   │   ├── client2.ico
│   │   │   ├── envelope.bmp
│   │   │   ├── makefile
│   │   │   ├── mapidbg.c
│   │   │   ├── pdkver.h
│   │   │   ├── pvalloc.c
│   │   │   ├── pvalloc.h
│   │   │   ├── readme.txt
│   │   │   ├── smapi.h
│   │   │   └── sources
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mapitest.c
│   │   ├── mapitest.rc
│   │   ├── pch.h
│   │   ├── resource.h
│   │   ├── resrc1.h
│   │   └── sources
│   ├── migrate/
│   │   ├── downoe5.cpp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── migrate.cpp
│   │   ├── migrate.h
│   │   ├── migrate.ico
│   │   ├── migrate.rc
│   │   ├── migrate.rcv
│   │   ├── oe5beta1.cpp
│   │   ├── pch.hxx
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── structs.h
│   │   ├── upoe5.cpp
│   │   ├── utility.cpp
│   │   └── utility.h
│   ├── mirlib/
│   │   ├── makefile
│   │   ├── mirport.h
│   │   ├── pch.hxx
│   │   ├── rtlmir.cpp
│   │   └── sources
│   ├── msoeacct/
│   │   ├── accthelp.h
│   │   ├── acctimp.h
│   │   ├── acctman.cpp
│   │   ├── acctman.h
│   │   ├── acctui.cpp
│   │   ├── acctui.h
│   │   ├── agntnews.cpp
│   │   ├── agntnews.h
│   │   ├── autodiscovery.cpp
│   │   ├── autodiscoveryui.h
│   │   ├── commact.cpp
│   │   ├── commact.h
│   │   ├── commnews.cpp
│   │   ├── commnews.h
│   │   ├── conn_oe.cnt
│   │   ├── conn_oe.h
│   │   ├── conn_oe.hlp
│   │   ├── connect.cpp
│   │   ├── connect.h
│   │   ├── crypt16.c
│   │   ├── crypt16.h
│   │   ├── defguid.cpp
│   │   ├── dllmain.cpp
│   │   ├── dllmain.h
│   │   ├── eudora.cpp
│   │   ├── eudora.h
│   │   ├── exchacct.cpp
│   │   ├── exchacct.h
│   │   ├── factory.cpp
│   │   ├── factory.h
│   │   ├── hotwizom.cpp
│   │   ├── hotwizom.h
│   │   ├── hotwizui.cpp
│   │   ├── hotwizui.h
│   │   ├── icwacct.cpp
│   │   ├── icwwiz.h
│   │   ├── ids.h
│   │   ├── imnacct.def
│   │   ├── imnacct.rc
│   │   ├── imnacct.rcv
│   │   ├── ipropobj.cpp
│   │   ├── ipropobj.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mimedem.cpp
│   │   ├── mimedem.h
│   │   ├── msoe.manifest
│   │   ├── msoeacct.hlp
│   │   ├── navnews.cpp
│   │   ├── navnews.h
│   │   ├── netscape.cpp
│   │   ├── netscape.h
│   │   ├── nexpress.cpp
│   │   ├── nexpress.h
│   │   ├── oeacct16.def
│   │   ├── oeconprp.cpp
│   │   ├── oeconprp.h
│   │   ├── pch.hxx
│   │   ├── propcryp.cpp
│   │   ├── propcryp.h
│   │   ├── reg.src
│   │   ├── reg2.src
│   │   ├── resource.h
│   │   ├── selfreg.src
│   │   ├── server.cpp
│   │   ├── server.h
│   │   ├── silent.cpp
│   │   ├── sources
│   │   ├── strconst.h
│   │   ├── strings.src
│   │   └── wizproc.cpp
│   ├── msoemapi/
│   │   └── pch.hxx
│   ├── msoeres/
│   │   ├── 16x16.bmp
│   │   ├── 16x16st.bmp
│   │   ├── abhot.bmp
│   │   ├── attrun1.dlg
│   │   ├── attrun1.h
│   │   ├── badlg.dlg
│   │   ├── bodybg.jpg
│   │   ├── bodyotlk.jpg
│   │   ├── brand22.bmp
│   │   ├── brand26.bmp
│   │   ├── brand38.bmp
│   │   ├── brhand.cur
│   │   ├── bullet.gif
│   │   ├── certerr.dlg
│   │   ├── charset.dlg
│   │   ├── check.gif
│   │   ├── close.bmp
│   │   ├── close.gif
│   │   ├── closeup.gif
│   │   ├── columns.dlg
│   │   ├── compact.avi
│   │   ├── compact.ico
│   │   ├── decode.avi
│   │   ├── decode.dlg
│   │   ├── decode.h
│   │   ├── default.ico
│   │   ├── denied.htx
│   │   ├── deterr.dlg
│   │   ├── deterr.h
│   │   ├── digsig.gif
│   │   ├── diskfull.htx
│   │   ├── dlcancel.htx
│   │   ├── dlg.pl
│   │   ├── dlgroups.avi
│   │   ├── dlmail.ico
│   │   ├── dlnews.avi
│   │   ├── dlnews.ico
│   │   ├── dot.gif
│   │   ├── down.ico
│   │   ├── eks.gif
│   │   ├── enchelp.htx
│   │   ├── encrypt.gif
│   │   ├── error.ico
│   │   ├── example.eml
│   │   ├── expired.htx
│   │   ├── fexist.dlg
│   │   ├── fexist.h
│   │   ├── fileatt.ico
│   │   ├── filecopy.avi
│   │   ├── filedel.avi
│   │   ├── filemove.avi
│   │   ├── filenuke.avi
│   │   ├── find.avi
│   │   ├── find.dlg
│   │   ├── find.ico
│   │   ├── findmsg.dlg
│   │   ├── findres.h
│   │   ├── findtext.dlg
│   │   ├── fldrfail.htx
│   │   ├── fldrprop.dlg
│   │   ├── fldrtree.dlg
│   │   ├── folder.ico
│   │   ├── folder32.bmp
│   │   ├── folders.bmp
│   │   ├── framedlg.dlg
│   │   ├── frntnews.htx
│   │   ├── frntpage.htx
│   │   ├── genfail.htx
│   │   ├── genmail.ico
│   │   ├── globe.bmp
│   │   ├── gomsn.gif
│   │   ├── gray.gif
│   │   ├── groups.gif
│   │   ├── grplist.dlg
│   │   ├── h_qlogo.gif
│   │   ├── hand.cur
│   │   ├── hdrbtn.bmp
│   │   ├── hdrstat.bmp
│   │   ├── hibran22.bmp
│   │   ├── hibran26.bmp
│   │   ├── hibran38.bmp
│   │   ├── hotmail.gif
│   │   ├── imaplist.dlg
│   │   ├── imaptest.dlg
│   │   ├── imapupld.dlg
│   │   ├── impdlg.h
│   │   ├── import.dlg
│   │   ├── inbox.avi
│   │   ├── inetmail.dlg
│   │   ├── infobeat.gif
│   │   ├── inline.htx
│   │   ├── insfile.dlg
│   │   ├── keys.ico
│   │   ├── kiosk.dlg
│   │   ├── langpref.dlg
│   │   ├── langpref.h
│   │   ├── layout.dlg
│   │   ├── m_sent.ico
│   │   ├── m_ssent.ico
│   │   ├── m_sunsnt.ico
│   │   ├── m_unsent.ico
│   │   ├── mailbomb.htx
│   │   ├── mailfldr.dlg
│   │   ├── mailwiz.dlg
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mapi.dlg
│   │   ├── mapidlg.h
│   │   ├── menures.h
│   │   ├── menures.rc
│   │   ├── message.ico
│   │   ├── messtate.bmp
│   │   ├── mini-in.avi
│   │   ├── mini-out.avi
│   │   ├── minis&r.avi
│   │   ├── mon.gif
│   │   ├── msgoff.htx
│   │   ├── msgprop.dlg
│   │   ├── msgr.ico
│   │   ├── msnlink.gif
│   │   ├── msoeres.rc
│   │   ├── msoeres.rcv
│   │   ├── multiusr.dlg
│   │   ├── n_post.ico
│   │   ├── n_spost.ico
│   │   ├── n_sunpst.ico
│   │   ├── n_unpost.ico
│   │   ├── nclose.gif
│   │   ├── ncloseup.gif
│   │   ├── newfldr.dlg
│   │   ├── newmail.gif
│   │   ├── newmail.ico
│   │   ├── newnews.gif
│   │   ├── newreader.gif
│   │   ├── newsbook.ico
│   │   ├── newsdlgs.dlg
│   │   ├── newsgrp.ico
│   │   ├── newsgrps.gif
│   │   ├── newssetu.dlg
│   │   ├── newssvr.ico
│   │   ├── newswiz.dlg
│   │   ├── next.gif
│   │   ├── next_w.gif
│   │   ├── ngroups.gif
│   │   ├── nnews.gif
│   │   ├── nnext.gif
│   │   ├── nnext_w.gif
│   │   ├── nosecure.ico
│   │   ├── notdown.htx
│   │   ├── nprev.gif
│   │   ├── nprev_w.gif
│   │   ├── ntdef16.bmp
│   │   ├── ntdefhi.bmp
│   │   ├── ntdeflo.bmp
│   │   ├── nthot16.bmp
│   │   ├── nthothi.bmp
│   │   ├── nthotlo.bmp
│   │   ├── ntips_w.gif
│   │   ├── ntips_y.gif
│   │   ├── oelogo.bmp
│   │   ├── oelogo.gif
│   │   ├── oelogo1.gif
│   │   ├── oelogo2.gif
│   │   ├── oeres.h
│   │   ├── oesplash.bmp
│   │   ├── oestyle.css
│   │   ├── offline.ico
│   │   ├── options.bmp
│   │   ├── options.dlg
│   │   ├── order.dlg
│   │   ├── outbox.avi
│   │   ├── outlook.gif
│   │   ├── pagerror.gif
│   │   ├── pane32ht.bmp
│   │   ├── pane32nm.bmp
│   │   ├── para.dlg
│   │   ├── passdlg.dlg
│   │   ├── phone.ico
│   │   ├── pickdlg.dlg
│   │   ├── pickgrp.dlg
│   │   ├── pickr16.ico
│   │   ├── pickrec.ico
│   │   ├── pmhead.gif
│   │   ├── prepane.ico
│   │   ├── prev.gif
│   │   ├── prev_w.gif
│   │   ├── print.dlg
│   │   ├── progress.dlg
│   │   ├── progress.h
│   │   ├── pttest.dlg
│   │   ├── pttest.h
│   │   ├── pwdkeys.ico
│   │   ├── quest.gif
│   │   ├── quest2.gif
│   │   ├── rangetst.dlg
│   │   ├── ras.dlg
│   │   ├── rcpt32.ico
│   │   ├── recerr2.htx
│   │   ├── recerr3.htx
│   │   ├── redline.gif
│   │   ├── res.inc
│   │   ├── resource.h
│   │   ├── rsec32.ico
│   │   ├── rules.bmp
│   │   ├── rules.dlg
│   │   ├── s&r.avi
│   │   ├── s&r.ico
│   │   ├── sandehlp.htx
│   │   ├── saveatt.dlg
│   │   ├── secrec.htx
│   │   ├── secure.gif
│   │   ├── secure.ico
│   │   ├── secwarn.dlg
│   │   ├── secwarn.h
│   │   ├── secwarn1.htx
│   │   ├── secwarn2.htx
│   │   ├── send.avi
│   │   ├── servpage.htx
│   │   ├── setup.dlg
│   │   ├── sighelp.htx
│   │   ├── smime.htx
│   │   ├── sources
│   │   ├── spell.dlg
│   │   ├── spl256.bmp
│   │   ├── splash16.bmp
│   │   ├── splithz.cur
│   │   ├── splitvt.cur
│   │   ├── spooler.bmp
│   │   ├── spooler.dlg
│   │   ├── spoolui.dlg
│   │   ├── srecerr.htx
│   │   ├── srsentit.htx
│   │   ├── stathdr.bmp
│   │   ├── status.bmp
│   │   ├── statwiz.bmp
│   │   ├── statwiz.dlg
│   │   ├── store.dlg
│   │   ├── storfldr.dlg
│   │   ├── subscr.dlg
│   │   ├── syncprop.dlg
│   │   ├── tbcustom.dlg
│   │   ├── tbd25616.bmp
│   │   ├── tbd256hi.bmp
│   │   ├── tbd256lo.bmp
│   │   ├── tbd32h.bmp
│   │   ├── tbd32l.bmp
│   │   ├── tbdef16.bmp
│   │   ├── tbdefhi.bmp
│   │   ├── tbdeflo.bmp
│   │   ├── tbdescrp.txt
│   │   ├── tbh25616.bmp
│   │   ├── tbh256hi.bmp
│   │   ├── tbh256lo.bmp
│   │   ├── tbh32h.bmp
│   │   ├── tbh32l.bmp
│   │   ├── tbhot16.bmp
│   │   ├── tbhothi.bmp
│   │   ├── tbhotlo.bmp
│   │   ├── ticker.htx
│   │   ├── timeout.dlg
│   │   ├── timeout.h
│   │   ├── tips_w.gif
│   │   ├── tips_y.gif
│   │   ├── toolbar.ico
│   │   ├── uidlerr.dlg
│   │   ├── uidlerr.h
│   │   ├── unread.gif
│   │   ├── up.ico
│   │   ├── urltest.dlg
│   │   ├── user.ico
│   │   ├── verisign.gif
│   │   ├── wab.gif
│   │   ├── wabfind.gif
│   │   ├── welcome.htx
│   │   ├── welcome2.htx
│   │   ├── window.ico
│   │   ├── winlogo.bmp
│   │   ├── workoff.dlg
│   │   ├── xputil.dlg
│   │   └── zones.gif
│   ├── msoert/
│   │   ├── _regutil.cpp
│   │   ├── athena.cpp
│   │   ├── bstr.cpp
│   │   ├── bstr.h
│   │   ├── capiutil.cpp
│   │   ├── clogfile.cpp
│   │   ├── clogfile.h
│   │   ├── dataobj.cpp
│   │   ├── dataobj.h
│   │   ├── datetime.cpp
│   │   ├── debug.c
│   │   ├── defguid.cpp
│   │   ├── dllmain.cpp
│   │   ├── dllmain.h
│   │   ├── dt.h
│   │   ├── enumfmt.cpp
│   │   ├── enumfmt.h
│   │   ├── hfilestm.cpp
│   │   ├── hfilestm.h
│   │   ├── htmlcset.cpp
│   │   ├── list.cpp
│   │   ├── listintr.h
│   │   ├── makefile
│   │   ├── memcache.cpp
│   │   ├── memcache.h
│   │   ├── mshtutil.cpp
│   │   ├── mshtutil.h
│   │   ├── msoe.manifest
│   │   ├── msoedbg.cpp
│   │   ├── msoert.def
│   │   ├── msoert.rc
│   │   ├── msoert.rcv
│   │   ├── oenotify.cpp
│   │   ├── oenotify.h
│   │   ├── oertpriv.h
│   │   ├── oertutil.cpp
│   │   ├── pch.hxx
│   │   ├── protstor.cpp
│   │   ├── rasutil.cpp
│   │   ├── sources
│   │   ├── stmutil.cpp
│   │   ├── strconst.h
│   │   ├── strutil.cpp
│   │   ├── unicnvrt.cpp
│   │   ├── unicnvrt.h
│   │   ├── unknlist.cpp
│   │   ├── unknlist.h
│   │   ├── voidlist.cpp
│   │   ├── voidlist.h
│   │   ├── w16stub.cpp
│   │   ├── wstrings.c
│   │   └── wstrings.h
│   ├── oeguids/
│   │   ├── makefile
│   │   ├── oeguids.cpp
│   │   └── sources
│   ├── oejunk/
│   │   ├── original/
│   │   │   ├── junkmailassistant.lko
│   │   │   ├── svmhandler.cpp
│   │   │   ├── svmhandler.h
│   │   │   ├── svmutil.cpp
│   │   │   └── svmutil.h
│   │   ├── junkeng.cpp
│   │   ├── junkeng.h
│   │   ├── junkutil.cpp
│   │   ├── junkutil.h
│   │   ├── makefile
│   │   ├── oejunk.cpp
│   │   ├── oejunk.def
│   │   ├── oejunk.h
│   │   ├── oejunk.rc
│   │   ├── oejunk.rcv
│   │   ├── parsestm.cpp
│   │   ├── parsestm.h
│   │   ├── pch.hxx
│   │   ├── sources
│   │   └── strtodbl.c
│   ├── oemiglib/
│   │   ├── defguid.cpp
│   │   ├── dllmain.cpp
│   │   ├── dllmain.h
│   │   ├── factory.cpp
│   │   ├── factory.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── oe5imp.cpp
│   │   ├── oe5imp.h
│   │   ├── oemiglib.def
│   │   ├── oemiglib.rc
│   │   ├── oemiglib.rcv
│   │   ├── pch.hxx
│   │   ├── reg.src
│   │   ├── resource.h
│   │   ├── selfreg.src
│   │   ├── sources
│   │   └── strings.src
│   ├── prf/
│   │   └── win95/
│   │       ├── cryptdlg.prf
│   │       ├── inetcomm.prf
│   │       ├── msoe.prf
│   │       ├── msoeacct.prf
│   │       ├── msoert2.prf
│   │       └── wab32.prf
│   ├── public/
│   │   ├── inc/
│   │   │   ├── cryptdlg.h
│   │   │   ├── imnact.idl
│   │   │   ├── imnxport.idl
│   │   │   ├── makefile
│   │   │   ├── mimedisp.h
│   │   │   ├── mimeedit.idl
│   │   │   ├── mimeole.idl
│   │   │   ├── msoeapi.idl
│   │   │   ├── smimepol.idl
│   │   │   ├── sources
│   │   │   ├── wab.h
│   │   │   ├── wabapi.h
│   │   │   ├── wabcode.h
│   │   │   ├── wabdefs.h
│   │   │   ├── wabiab.h
│   │   │   ├── wabmem.h
│   │   │   ├── wabnot.h
│   │   │   ├── wabtags.h
│   │   │   ├── wabutil.h
│   │   │   └── wincrypt.idl
│   │   └── dirs
│   ├── sendfile/
│   │   ├── main.cpp
│   │   ├── main.h
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sendfile.dsp
│   │   ├── sendfile.dsw
│   │   ├── sendfile.ncb
│   │   ├── sendfile.opt
│   │   ├── sendfile.plg
│   │   ├── smtpcb.cpp
│   │   ├── smtpcb.h
│   │   └── sources
│   ├── setup/
│   │   ├── cab/
│   │   │   ├── astub.cpp
│   │   │   ├── astub.rc
│   │   │   ├── athena.src
│   │   │   ├── athver.tmp
│   │   │   ├── ic.inx
│   │   │   ├── ic.se2
│   │   │   ├── internal.inx
│   │   │   ├── internal.sed
│   │   │   ├── internal.txt
│   │   │   ├── junkmail.lko
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mkintl.bat
│   │   │   ├── mkintl.pl
│   │   │   ├── msimn.src
│   │   │   ├── msoe.txt
│   │   │   ├── oecab.src
│   │   │   ├── sources
│   │   │   └── token.per
│   │   ├── win9xupg/
│   │   │   ├── detect.cpp
│   │   │   ├── detect.h
│   │   │   ├── main.cpp
│   │   │   ├── main.h
│   │   │   ├── makefile
│   │   │   ├── migoewab.rc
│   │   │   ├── migoewab.rcv
│   │   │   ├── migrate.def
│   │   │   ├── pch.hxx
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── strings.cpp
│   │   │   ├── util.cpp
│   │   │   └── util.h
│   │   ├── wizard/
│   │   │   ├── ids.h
│   │   │   ├── init.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── menu.cpp
│   │   │   ├── pch.hxx
│   │   │   ├── propmgr.cpp
│   │   │   ├── setup.def
│   │   │   ├── setup.rc
│   │   │   ├── setup.rcv
│   │   │   ├── sources
│   │   │   ├── strings.cpp
│   │   │   ├── strings.h
│   │   │   ├── uninstal.cpp
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── wizard.dlg
│   │   │   ├── wizard.h
│   │   │   ├── wizbmp.bmp
│   │   │   └── wizdef.h
│   │   ├── autoie.cmd
│   │   ├── cabic.bat
│   │   ├── cabint.bat
│   │   ├── cabme.bat
│   │   ├── caboe.bat
│   │   ├── cp_20866.nls
│   │   ├── cp_28592.nls
│   │   ├── cp_28593.nls
│   │   ├── cp_28594.nls
│   │   ├── cp_28597.nls
│   │   ├── dirs
│   │   ├── mail.txt
│   │   ├── mailnews.ddf
│   │   ├── mkcabdir.bat
│   │   ├── mnreadme.txt
│   │   ├── nashhtml.cnv
│   │   ├── news.txt
│   │   ├── regfix.bat
│   │   ├── regrel.inf
│   │   └── sendfile.exe
│   ├── shell/
│   │   ├── genmail.ico
│   │   ├── imn.ico
│   │   ├── m_sent.ico
│   │   ├── mailbook.ico
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── msimn.c
│   │   ├── msimn.exe.manifest
│   │   ├── msimn.rc
│   │   ├── msimn.rcv
│   │   ├── msimnp.h
│   │   ├── n_post.ico
│   │   ├── newsbook.ico
│   │   ├── pch.h
│   │   ├── reg.src
│   │   ├── reg2.src
│   │   ├── res.h
│   │   ├── resource.h
│   │   ├── selfreg.src
│   │   ├── sources
│   │   ├── strings.src
│   │   └── welcome.bmp
│   ├── staticrt/
│   │   ├── bytestm.cpp
│   │   ├── debug.c
│   │   ├── demand.cpp
│   │   ├── lang.cpp
│   │   ├── makefile
│   │   ├── memutil.cpp
│   │   ├── msoedbg.cpp
│   │   ├── pch.hxx
│   │   ├── privunk.cpp
│   │   ├── shared.cpp
│   │   ├── sources
│   │   ├── strparse.cpp
│   │   └── wstrpar.cpp
│   ├── statnery/
│   │   ├── aleabanr.gif
│   │   ├── amaizrul.gif
│   │   ├── anabnr2.gif
│   │   ├── aswrule.gif
│   │   ├── blank.htx
│   │   ├── blankbkg.gif
│   │   ├── btzhsepa.gif
│   │   ├── citbanna.gif
│   │   ├── citrbkg.gif
│   │   ├── citrpun.htx
│   │   ├── clearday.htx
│   │   ├── clrdaybg.jpg
│   │   ├── fieruld.gif
│   │   ├── fiesta.htx
│   │   ├── fiestabg.jpg
│   │   ├── glacier.htx
│   │   ├── glacrbkg.jpg
│   │   ├── ivy.gif
│   │   ├── ivy.htx
│   │   ├── leaves.htx
│   │   ├── leavesbg.jpg
│   │   ├── maize.htx
│   │   ├── maizebkg.jpg
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── nature.htx
│   │   ├── naturebg.jpg
│   │   ├── netblitz.htx
│   │   ├── netblzbg.gif
│   │   ├── piechtbg.jpg
│   │   ├── piechts.htx
│   │   ├── sources
│   │   ├── sunbanna.gif
│   │   ├── sunfbkg.jpg
│   │   ├── sunflowr.htx
│   │   ├── sweets.htx
│   │   ├── sweetsbg.gif
│   │   ├── tech.gif
│   │   └── tech.htx
│   ├── statnery.ext/
│   │   ├── alltogether/
│   │   │   ├── advpack.dll
│   │   │   ├── aliens moving bkgrd.gif
│   │   │   ├── aliens moving.htm
│   │   │   ├── aliens.gif
│   │   │   ├── angel framed left border.htm
│   │   │   ├── angel framed left border.jpg
│   │   │   ├── angel prayer left border.gif
│   │   │   ├── angel prayer left border.htm
│   │   │   ├── angel rose left border.htm
│   │   │   ├── angel rose left border.jpg
│   │   │   ├── angel.htm
│   │   │   ├── angel.jpg
│   │   │   ├── aniban.gif
│   │   │   ├── anighost.gif
│   │   │   ├── animated ghost.htm
│   │   │   ├── animated happy halloween.htm
│   │   │   ├── anniversary hearts.htm
│   │   │   ├── apple blossom left border.htm
│   │   │   ├── apple blossom left border.jpg
│   │   │   ├── art deco left border.htm
│   │   │   ├── art deco left border.jpg
│   │   │   ├── art deco.html
│   │   │   ├── art deco.jpg
│   │   │   ├── b-cat2.gif
│   │   │   ├── baby announcement bkgrd.gif
│   │   │   ├── baby announcement.htm
│   │   │   ├── baby bear.gif
│   │   │   ├── baby news bkgrd.gif
│   │   │   ├── baby news.htm
│   │   │   ├── baby pin.gif
│   │   │   ├── baby rock-a-bye.htm
│   │   │   ├── baby rock-a-bye.jpg
│   │   │   ├── baby_angel.htm
│   │   │   ├── baby_angel.jpg
│   │   │   ├── balloon party invitation bkgrd.jpg
│   │   │   ├── balloon party invitation.htm
│   │   │   ├── bat3.gif
│   │   │   ├── bath time.htm
│   │   │   ├── bath time.jpg
│   │   │   ├── beach.htm
│   │   │   ├── beach.jpg
│   │   │   ├── bear and roses left border.htm
│   │   │   ├── bear and roses left border.jpg
│   │   │   ├── bear.jpg
│   │   │   ├── bees and honey top border.htm
│   │   │   ├── bees and honey top border.jpg
│   │   │   ├── big bat.htm
│   │   │   ├── bird.htm
│   │   │   ├── bird.jpg
│   │   │   ├── birdhouse.gif
│   │   │   ├── birthday candles bkgrd.gif
│   │   │   ├── birthday candles.htm
│   │   │   ├── black border.html
│   │   │   ├── black left border hands.htm
│   │   │   ├── black left border hands.jpg
│   │   │   ├── black on orange.html
│   │   │   ├── black textured.html
│   │   │   ├── blackback.gif
│   │   │   ├── blackorange pumpkin.htm
│   │   │   ├── blacktexture.gif
│   │   │   ├── blast.htm
│   │   │   ├── blastside22.gif
│   │   │   ├── blue border.html
│   │   │   ├── blue flower.htm
│   │   │   ├── blue flower.jpg
│   │   │   ├── blue gradient.htm
│   │   │   ├── blue gradient.jpg
│   │   │   ├── blue parchment.gif
│   │   │   ├── blue parchment.htm
│   │   │   ├── blue plaid.gif
│   │   │   ├── blue plaid.htm
│   │   │   ├── blue rain.gif
│   │   │   ├── blue rain.htm
│   │   │   ├── blue scribble.gif
│   │   │   ├── blue scribble.htm
│   │   │   ├── blue sky.htm
│   │   │   ├── blue sky.jpg
│   │   │   ├── blue speckled.gif
│   │   │   ├── blue speckled.htm
│   │   │   ├── blue sribble.htm
│   │   │   ├── blue swirl.gif
│   │   │   ├── blue swirl.htm
│   │   │   ├── blue textured.html
│   │   │   ├── blueback.gif
│   │   │   ├── bluebox.htm
│   │   │   ├── bluegrad.gif
│   │   │   ├── bluegrad.htm
│   │   │   ├── bluetexture.gif
│   │   │   ├── blueweave.gif
│   │   │   ├── blueweave.htm
│   │   │   ├── bluwhite.gif
│   │   │   ├── bluwhite.htm
│   │   │   ├── bookworm puppy left border.htm
│   │   │   ├── bookworm puppy left border.jpg
│   │   │   ├── bouquet.htm
│   │   │   ├── bouquet.jpg
│   │   │   ├── boxed.gif
│   │   │   ├── boxed.htm
│   │   │   ├── bubbles top border.htm
│   │   │   ├── bubbles top border.jpg
│   │   │   ├── bubbles.htm
│   │   │   ├── bubbles.jpg
│   │   │   ├── buns.gif
│   │   │   ├── buns.htm
│   │   │   ├── buttons.htm
│   │   │   ├── buttons.jpg
│   │   │   ├── cameo left border.gif
│   │   │   ├── cameo left border.htm
│   │   │   ├── candles.gif
│   │   │   ├── cardboard box.html
│   │   │   ├── cardboard box.jpg
│   │   │   ├── carib roses.htm
│   │   │   ├── caribbean roses.jpg
│   │   │   ├── carousel horse.htm
│   │   │   ├── carousel horse.jpg
│   │   │   ├── castle wall.htm
│   │   │   ├── castle wall.jpg
│   │   │   ├── cat serenade left border.htm
│   │   │   ├── cat serenade left border.jpg
│   │   │   ├── cd.htm
│   │   │   ├── cd.jpg
│   │   │   ├── celebrate.gif
│   │   │   ├── celebrate.htm
│   │   │   ├── chess.gif
│   │   │   ├── chess.htm
│   │   │   ├── chicken soup bkgrd.gif
│   │   │   ├── chicken soup.htm
│   │   │   ├── chicken.gif
│   │   │   ├── chicken.htm
│   │   │   ├── christmas trees.gif
│   │   │   ├── christmas wishes.gif
│   │   │   ├── christmas wishes.htm
│   │   │   ├── chrome metal.html
│   │   │   ├── chrome metal.jpg
│   │   │   ├── chuck-s.gif
│   │   │   ├── chuckie-2.jpg
│   │   │   ├── chuckie.gif
│   │   │   ├── cinder wall.htm
│   │   │   ├── cinder wall.jpg
│   │   │   ├── circles.gif
│   │   │   ├── circles.htm
│   │   │   ├── clipart.gif
│   │   │   ├── clipart.htm
│   │   │   ├── clouds.htm
│   │   │   ├── clouds.jpg
│   │   │   ├── congratulations top border.htm
│   │   │   ├── congratulations top border.jpg
│   │   │   ├── connectivity.gif
│   │   │   ├── connectivity.htm
│   │   │   ├── cougar left border.htm
│   │   │   ├── cougar left border.jpg
│   │   │   ├── creme.gif
│   │   │   ├── creme.htm
│   │   │   ├── currency.gif
│   │   │   ├── currency.htm
│   │   │   ├── cut out hearts left border.htm
│   │   │   ├── cut out hearts left border.jpg
│   │   │   ├── cutie pie.htm
│   │   │   ├── cutie pie.jpg
│   │   │   ├── d-witch.gif
│   │   │   ├── dad's shirt.gif
│   │   │   ├── dad's shirt.htm
│   │   │   ├── dalmation left border.htm
│   │   │   ├── dalmation left border.jpg
│   │   │   ├── dances with wolves.htm
│   │   │   ├── dances with wolves.jpg
│   │   │   ├── dark blue back.htm
│   │   │   ├── dark decor.html
│   │   │   ├── dark decor.jpg
│   │   │   ├── dark gray marble.htm
│   │   │   ├── dark gray marble.jpg
│   │   │   ├── dark.gif
│   │   │   ├── dark.htm
│   │   │   ├── darkness.gif
│   │   │   ├── darkness.htm
│   │   │   ├── deep blue.html
│   │   │   ├── deep blue.jpg
│   │   │   ├── desert.gif
│   │   │   ├── desert.htm
│   │   │   ├── dolphins.htm
│   │   │   ├── dolphins.jpg
│   │   │   ├── doom and gloom.htm
│   │   │   ├── doom and gloom.jpg
│   │   │   ├── doves left border.htm
│   │   │   ├── doves left border.jpg
│   │   │   ├── dragon left border.htm
│   │   │   ├── dragon left border.jpg
│   │   │   ├── easter bunny.htm
│   │   │   ├── easter bunny.jpg
│   │   │   ├── email1.gif
│   │   │   ├── email1.htm
│   │   │   ├── email2.htm
│   │   │   ├── email2.jpg
│   │   │   ├── embossed rose green background.gif
│   │   │   ├── embossed rose green background.htm
│   │   │   ├── embroidered heart with wallpaper.htm
│   │   │   ├── embroidered heart with wallpaper.jpg
│   │   │   ├── fairies.gif
│   │   │   ├── family reunion1.htm
│   │   │   ├── family reunion2.htm
│   │   │   ├── fassion foil.html
│   │   │   ├── fassion foil.jpg
│   │   │   ├── fast friends.htm
│   │   │   ├── fast friends.jpg
│   │   │   ├── fishing girl.htm
│   │   │   ├── fishing girl.jpg
│   │   │   ├── fishing left border.gif
│   │   │   ├── fishing left border.htm
│   │   │   ├── fishing.htm
│   │   │   ├── fishing.jpg
│   │   │   ├── flakes.htm
│   │   │   ├── flakes.jpg
│   │   │   ├── floral purple left border.htm
│   │   │   ├── floral purple left border.jpg
│   │   │   ├── floral top border.htm
│   │   │   ├── floral top border.jpg
│   │   │   ├── floral.htm
│   │   │   ├── floral.jpg
│   │   │   ├── floral1.htm
│   │   │   ├── flower letter bkgrd.gif
│   │   │   ├── flower letter.htm
│   │   │   ├── fluid purple.html
│   │   │   ├── fluid purple.jpg
│   │   │   ├── flying dolphins.htm
│   │   │   ├── flying dolphins.jpg
│   │   │   ├── for sale bkgrd.gif
│   │   │   ├── for sale.htm
│   │   │   ├── formal announcement bkgrd.gif
│   │   │   ├── formal announcement.htm
│   │   │   ├── framed flower left border.htm
│   │   │   ├── framed flower left border.jpg
│   │   │   ├── frog witch left border.gif
│   │   │   ├── frog witch left border.htm
│   │   │   ├── frogs in the pond.htm
│   │   │   ├── frogs in the pond.jpg
│   │   │   ├── fruit and watering can.htm
│   │   │   ├── fruit and watering can.jpg
│   │   │   ├── fun bus.htm
│   │   │   ├── funbus.gif
│   │   │   ├── garage sale.gif
│   │   │   ├── garage sale.htm
│   │   │   ├── gathering invitation bkgrd.jpg
│   │   │   ├── gathering invitation.htm
│   │   │   ├── gb.gif
│   │   │   ├── general thank you.htm
│   │   │   ├── geometric left border.htm
│   │   │   ├── geometric left border.jpg
│   │   │   ├── geranimum left border wood wallpaper.htm
│   │   │   ├── geranimum left border wood wallpaper.jpg
│   │   │   ├── ghosts left border.gif
│   │   │   ├── ghosts left border.htm
│   │   │   ├── glowtip.gif
│   │   │   ├── glowtips.htm
│   │   │   ├── gold parchment.gif
│   │   │   ├── gold parchment.htm
│   │   │   ├── gradient lime sidebar.gif
│   │   │   ├── gradient lime sidebar.htm
│   │   │   ├── gray brick.gif
│   │   │   ├── gray brick.htm
│   │   │   ├── gray marble.gif
│   │   │   ├── gray marble.htm
│   │   │   ├── gray rain.gif
│   │   │   ├── gray rain.htm
│   │   │   ├── gray sky.htm
│   │   │   ├── gray sky.jpg
│   │   │   ├── gray stone.htm
│   │   │   ├── gray stone.jpg
│   │   │   ├── gray swirl.gif
│   │   │   ├── gray swirl.htm
│   │   │   ├── gray wood.htm
│   │   │   ├── gray wood.jpg
│   │   │   ├── gray wrinkled.gif
│   │   │   ├── gray wrinkled.htm
│   │   │   ├── gray.gif
│   │   │   ├── gray.htm
│   │   │   ├── green water.gif
│   │   │   ├── green water.htm
│   │   │   ├── greenbraised.htm
│   │   │   ├── greenbraised.jpg
│   │   │   ├── greenmushroom.htm
│   │   │   ├── greenmushroom.jpg
│   │   │   ├── grey swirl.html
│   │   │   ├── grey swirl.jpg
│   │   │   ├── griffen left border.htm
│   │   │   ├── griffen left border.jpg
│   │   │   ├── grooves.gif
│   │   │   ├── grooves.htm
│   │   │   ├── halloween border.htm
│   │   │   ├── halloween simple.htm
│   │   │   ├── halloween.jpg
│   │   │   ├── hallown.ttf
│   │   │   ├── happy face left border.gif
│   │   │   ├── happy face left border.htm
│   │   │   ├── happy halloween left border.htm
│   │   │   ├── happy halloween left border.jpg
│   │   │   ├── happy holidays.htm
│   │   │   ├── happy left border.htm
│   │   │   ├── happy left border.jpg
│   │   │   ├── happyhol.gif
│   │   │   ├── haunted house left border.gif
│   │   │   ├── haunted house left border.htm
│   │   │   ├── heart arrow.gif
│   │   │   ├── heart border.gif
│   │   │   ├── hearts top border cyan wallpaper.htm
│   │   │   ├── hearts top border cyan wallpaper.jpg
│   │   │   ├── hearts.bmp
│   │   │   ├── hello.gif
│   │   │   ├── holding hands 01.gif
│   │   │   ├── holding hands 02.gif
│   │   │   ├── holiday letter bkgrd.gif
│   │   │   ├── holiday letter.htm
│   │   │   ├── holiday symbols bkgrd.gif
│   │   │   ├── holiday symbols.htm
│   │   │   ├── home heart.htm
│   │   │   ├── home heart.jpg
│   │   │   ├── homey things left border.htm
│   │   │   ├── homey things left border.jpg
│   │   │   ├── horse left border gradient wallpaper.htm
│   │   │   ├── horse left border gradient wallpaper.jpg
│   │   │   ├── hummingbird left border.htm
│   │   │   ├── hummingbird left border.jpg
│   │   │   ├── hummingbirds and butterflies left border.htm
│   │   │   ├── hummingbirds and butterflies left border.jpg
│   │   │   ├── indian rug left border.htm
│   │   │   ├── indian rug left border.jpg
│   │   │   ├── ivy.gif
│   │   │   ├── ivy.htm
│   │   │   ├── jellybeans.gif
│   │   │   ├── jellybeans.htm
│   │   │   ├── judge's chambers.gif
│   │   │   ├── judge's chambers.htm
│   │   │   ├── jungle.gif
│   │   │   ├── jungle.htm
│   │   │   ├── just hello.htm
│   │   │   ├── k-witch3.gif
│   │   │   ├── kitten and rose left border.htm
│   │   │   ├── kitten and rose left border.jpg
│   │   │   ├── kitten hammock left border.htm
│   │   │   ├── kitten hammock left border.jpg
│   │   │   ├── lace left border.htm
│   │   │   ├── lace left border.jpg
│   │   │   ├── leafy thanks bkgrd.gif
│   │   │   ├── leafy thanks.htm
│   │   │   ├── left border victorian.htm
│   │   │   ├── left border victorian.jpg
│   │   │   ├── light blue floral wallpaper.htm
│   │   │   ├── light blue floral wallpaper.jpg
│   │   │   ├── lighthouse right.htm
│   │   │   ├── lighthouse right.jpg
│   │   │   ├── lime sidebar.gif
│   │   │   ├── lime sidebar.htm
│   │   │   ├── lion and mate.htm
│   │   │   ├── lion and mate.jpg
│   │   │   ├── lions and unicorns top border.htm
│   │   │   ├── lions and unicorns top border.jpg
│   │   │   ├── mabel.htm
│   │   │   ├── mabelb.gif
│   │   │   ├── mabelt.gif
│   │   │   ├── mauve textured.html
│   │   │   ├── mauveback.gif
│   │   │   ├── mauvetexture.gif
│   │   │   ├── mavue border.html
│   │   │   ├── monet.html
│   │   │   ├── monet.jpg
│   │   │   ├── monetsummer.htm
│   │   │   ├── monetsummer.jpg
│   │   │   ├── mountain view left border.htm
│   │   │   ├── mountain view left border.jpg
│   │   │   ├── mouse left border.htm
│   │   │   ├── mouse left border.jpg
│   │   │   ├── mouse raised left border.htm
│   │   │   ├── mouse raised left border.jpg
│   │   │   ├── moving birdhouses.htm
│   │   │   ├── mpumpkin.gif
│   │   │   ├── neon.htm
│   │   │   ├── neongrad.gif
│   │   │   ├── notebook.htm
│   │   │   ├── notebook.jpg
│   │   │   ├── octopus.htm
│   │   │   ├── octopus.jpg
│   │   │   ├── odds and ends.htm
│   │   │   ├── oddsandends.bmp
│   │   │   ├── office supplies.gif
│   │   │   ├── office supplies.htm
│   │   │   ├── old farm left border.htm
│   │   │   ├── old farm left border.jpg
│   │   │   ├── one green balloon.gif
│   │   │   ├── orange haze roses.jpg
│   │   │   ├── orange rose.htm
│   │   │   ├── orange roses.jpg
│   │   │   ├── orangeblur.htm
│   │   │   ├── orangebrick.htm
│   │   │   ├── orangeline.htm
│   │   │   ├── orgline.gif
│   │   │   ├── orngblur.gif
│   │   │   ├── orngneed.htm
│   │   │   ├── ornnedle.gif
│   │   │   ├── parched paper.html
│   │   │   ├── parched paper.jpg
│   │   │   ├── parchment purple.html
│   │   │   ├── parchment purple.jpg
│   │   │   ├── passion fruit.html
│   │   │   ├── passion fruit.jpg
│   │   │   ├── pastel monet.bmp
│   │   │   ├── pastel monet.htm
│   │   │   ├── pastel plaid.gif
│   │   │   ├── pastel plaid.htm
│   │   │   ├── pastel top border.htm
│   │   │   ├── pastel top border.jpg
│   │   │   ├── pastelplaid.gif
│   │   │   ├── paw print --- small.gif
│   │   │   ├── paw print --- small.htm
│   │   │   ├── paw print.gif
│   │   │   ├── paw print.htm
│   │   │   ├── pcfrustration.htm
│   │   │   ├── pcfrustration.jpg
│   │   │   ├── peace rose.jpg
│   │   │   ├── peach paper.html
│   │   │   ├── peach rose.htm
│   │   │   ├── peach roses.htm
│   │   │   ├── peach roses.jpg
│   │   │   ├── pierre lepeu.htm
│   │   │   ├── pierre lepeu.jpg
│   │   │   ├── pimpernel left border.htm
│   │   │   ├── pimpernel left border.jpg
│   │   │   ├── pine lumber.htm
│   │   │   ├── pine lumber.jpg
│   │   │   ├── pink embossed roses.htm
│   │   │   ├── pink embossed roses.jpg
│   │   │   ├── pink flamingo left border.htm
│   │   │   ├── pink flamingo left border.jpg
│   │   │   ├── pink floral wallpaper.htm
│   │   │   ├── pink floral wallpaper.jpg
│   │   │   ├── pink haze roses.jpg
│   │   │   ├── pink haze.htm
│   │   │   ├── pink heart wallpaper.gif
│   │   │   ├── pink heart wallpaper.htm
│   │   │   ├── pink marble.gif
│   │   │   ├── pink marble.htm
│   │   │   ├── pink roses.htm
│   │   │   ├── pink roses.jpg
│   │   │   ├── pink.gif
│   │   │   ├── pink.htm
│   │   │   ├── pinkrose.htm
│   │   │   ├── pinkrose.jpg
│   │   │   ├── pirate theme.htm
│   │   │   ├── pirate theme.jpg
│   │   │   ├── popup boo!.html
│   │   │   ├── pretty peacock.html
│   │   │   ├── pretty peacock.jpg
│   │   │   ├── psych start left border.htm
│   │   │   ├── psych start left border.jpg
│   │   │   ├── psychedelic left border.htm
│   │   │   ├── psychedelic left border.jpg
│   │   │   ├── psychedelic.htm
│   │   │   ├── psychedelic.jpg
│   │   │   ├── psychedelic2.htm
│   │   │   ├── psychedelic2.jpg
│   │   │   ├── psychedelic3.htm
│   │   │   ├── psychedelic3.jpg
│   │   │   ├── pumpkin trolls.htm
│   │   │   ├── pumpkin-light-b2.gif
│   │   │   ├── pumpkins illuminated left border.gif
│   │   │   ├── pumpkins illuminated left border.htm
│   │   │   ├── pumpkins left border.gif
│   │   │   ├── pumpkins left border.htm
│   │   │   ├── purple blush.gif
│   │   │   ├── purple blush.htm
│   │   │   ├── purple border.html
│   │   │   ├── purple cyan.htm
│   │   │   ├── purple cyan.jpg
│   │   │   ├── purple sky.gif
│   │   │   ├── purple sky.htm
│   │   │   ├── purple speckled.gif
│   │   │   ├── purple speckled.htm
│   │   │   ├── purple textured.html
│   │   │   ├── purple wave.jpg
│   │   │   ├── purpleback.gif
│   │   │   ├── purpletexture.gif
│   │   │   ├── purplishparchment.gif
│   │   │   ├── purplishparchment.htm
│   │   │   ├── pushpins and paper clips left border.gif
│   │   │   ├── pushpins and paper clips left border.htm
│   │   │   ├── red border.html
│   │   │   ├── red flower left border.htm
│   │   │   ├── red flower left border.jpg
│   │   │   ├── red roses.htm
│   │   │   ├── red roses.jpg
│   │   │   ├── red textured.html
│   │   │   ├── redback.gif
│   │   │   ├── redtexture.gif
│   │   │   ├── redvanilla.gif
│   │   │   ├── redvanilla.htm
│   │   │   ├── riverrocks.htm
│   │   │   ├── riverrocks.jpg
│   │   │   ├── rock.gif
│   │   │   ├── romantic dinner invite bkgrd.gif
│   │   │   ├── romantic dinner invite.htm
│   │   │   ├── rose framed left border wallpaper.htm
│   │   │   ├── rose framed left border wallpaper.jpg
│   │   │   ├── rose music top border.htm
│   │   │   ├── rose music top border.jpg
│   │   │   ├── rose wallpaper.htm
│   │   │   ├── rose wallpaper.jpg
│   │   │   ├── rose.htm
│   │   │   ├── roseback.jpg
│   │   │   ├── roses and fan left border.htm
│   │   │   ├── roses and fan left border.jpg
│   │   │   ├── roses.htm
│   │   │   ├── roseweave.htm
│   │   │   ├── roseweave.jpg
│   │   │   ├── rosewood left border.htm
│   │   │   ├── rosewood left border.jpg
│   │   │   ├── rugrats- angelica 2.htm
│   │   │   ├── rugrats- angelica.jpg
│   │   │   ├── rugrats- tommy 3.htm
│   │   │   ├── rugrats- tommy and chuckie.jpg
│   │   │   ├── rugrats- toy dog.htm
│   │   │   ├── rugrats- toy dog.jpg
│   │   │   ├── rugrats-chuckie 2.htm
│   │   │   ├── rugrats-chuckie.htm
│   │   │   ├── rugrats-tommy 2.htm
│   │   │   ├── rugrats-tommy 2.jpg
│   │   │   ├── rugrats-tommy and chuckie.htm
│   │   │   ├── rugrats-tommy.gif
│   │   │   ├── rugrats-tommy.htm
│   │   │   ├── rugrats-twins.htm
│   │   │   ├── rugrats.bmp
│   │   │   ├── rugrats.htm
│   │   │   ├── running birthday.htm
│   │   │   ├── running.gif
│   │   │   ├── rustfoil.htm
│   │   │   ├── rustfoil.jpg
│   │   │   ├── samba roses.htm
│   │   │   ├── samba roses.jpg
│   │   │   ├── sand bkgrd.gif
│   │   │   ├── sand left border hands.htm
│   │   │   ├── sand left border hands.jpg
│   │   │   ├── sand parchment.gif
│   │   │   ├── sand parchment.htm
│   │   │   ├── sand tile weave.gif
│   │   │   ├── sand tile weave.htm
│   │   │   ├── sand.gif
│   │   │   ├── sand.htm
│   │   │   ├── santa and snowball left border.htm
│   │   │   ├── santa and snowball left border.jpg
│   │   │   ├── santa workshop.gif
│   │   │   ├── satin roses.htm
│   │   │   ├── satin roses.jpg
│   │   │   ├── scalegreenborder.htm
│   │   │   ├── scribble hearts 01.gif
│   │   │   ├── scribble hearts 02.gif
│   │   │   ├── scribble hearts bkgrd.gif
│   │   │   ├── scribble hearts.htm
│   │   │   ├── sea marble.htm
│   │   │   ├── sea marble.jpg
│   │   │   ├── sea shells left border.htm
│   │   │   ├── sea shells left border.jpg
│   │   │   ├── setup.inf
│   │   │   ├── sidewalk art thank you.gif
│   │   │   ├── sidewalk art thank you.htm
│   │   │   ├── small news.htm
│   │   │   ├── small news.jpg
│   │   │   ├── snowflake.gif
│   │   │   ├── snowy greetings bkgrd.gif
│   │   │   ├── snowy greetings.htm
│   │   │   ├── soup bowl.gif
│   │   │   ├── speckled.html
│   │   │   ├── speckled.jpg
│   │   │   ├── spooky tree left border.htm
│   │   │   ├── spooky tree left border.jpg
│   │   │   ├── spring.jpg
│   │   │   ├── springcolumns.htm
│   │   │   ├── springcolumns.jpg
│   │   │   ├── springmonet.htm
│   │   │   ├── springmonet.jpg
│   │   │   ├── sprite.gif
│   │   │   ├── sprite.htm
│   │   │   ├── squiggles.gif
│   │   │   ├── starburst.gif
│   │   │   ├── starburst.htm
│   │   │   ├── stars.htm
│   │   │   ├── stars.jpg
│   │   │   ├── stoneborder.htm
│   │   │   ├── story book.htm
│   │   │   ├── storybook.gif
│   │   │   ├── stucco.gif
│   │   │   ├── stucco.htm
│   │   │   ├── sun and moon.htm
│   │   │   ├── sun and moon.jpg
│   │   │   ├── sun.gif
│   │   │   ├── sun.htm
│   │   │   ├── sunflower love.gif
│   │   │   ├── sunflower love.htm
│   │   │   ├── sunflowers top border.gif
│   │   │   ├── sunflowers top border.htm
│   │   │   ├── tan marble.htm
│   │   │   ├── tan marble.jpg
│   │   │   ├── tan paper.gif
│   │   │   ├── tan paper.htm
│   │   │   ├── tan wallpaper.htm
│   │   │   ├── tan wallpaper.jpg
│   │   │   ├── tanspecks.htm
│   │   │   ├── tanspecks.jpg
│   │   │   ├── tech tools.gif
│   │   │   ├── tech tools.htm
│   │   │   ├── tech.gif
│   │   │   ├── technical.htm
│   │   │   ├── techtile.jpg
│   │   │   ├── techtiles.htm
│   │   │   ├── teddy bear left border.htm
│   │   │   ├── teddy bear left border.jpg
│   │   │   ├── teddy left border.htm
│   │   │   ├── teddy left border.jpg
│   │   │   ├── thank you.gif
│   │   │   ├── tie dye.htm
│   │   │   ├── tie dye.jpg
│   │   │   ├── tiger.jpg
│   │   │   ├── tigereye.htm
│   │   │   ├── tiki lounge.htm
│   │   │   ├── tiki.gif
│   │   │   ├── tolkien.htm
│   │   │   ├── tolkien.jpg
│   │   │   ├── tommy-s.gif
│   │   │   ├── tornsheet.gif
│   │   │   ├── tornsheet.htm
│   │   │   ├── transback.htm
│   │   │   ├── transback.jpg
│   │   │   ├── trick or treat.htm
│   │   │   ├── trick-r-treat left border.gif
│   │   │   ├── trick-r-treat left border.htm
│   │   │   ├── trick-t2.gif
│   │   │   ├── twins-s.gif
│   │   │   ├── two green balloons.gif
│   │   │   ├── valentine balloon.htm
│   │   │   ├── valentine balloon.jpg
│   │   │   ├── valentine chimes.htm
│   │   │   ├── valentine chimes.jpg
│   │   │   ├── valentine cupid.htm
│   │   │   ├── valentine cupid.jpg
│   │   │   ├── valentine girl.htm
│   │   │   ├── valentine girl.jpg
│   │   │   ├── valentine stamps bkgrd.gif
│   │   │   ├── valentine stamps.htm
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   ├── walnut.gif
│   │   │   ├── walnut.htm
│   │   │   ├── water.gif
│   │   │   ├── water.htm
│   │   │   ├── wavy blue.html
│   │   │   ├── wavy blue.jpg
│   │   │   ├── white chocolate.html
│   │   │   ├── white chocolate.jpg
│   │   │   ├── white roses.htm
│   │   │   ├── white roses.jpg
│   │   │   ├── wine cork.html
│   │   │   ├── wine cork.jpg
│   │   │   ├── wire hearts left border.gif
│   │   │   ├── wire hearts left border.htm
│   │   │   ├── witch background.htm
│   │   │   ├── witches hat left border.gif
│   │   │   ├── witches hat left border.htm
│   │   │   ├── wrinkled paper.gif
│   │   │   ├── wrinkled paper.htm
│   │   │   ├── yarn.html
│   │   │   ├── yarn.jpg
│   │   │   ├── yellow angel heart left border.htm
│   │   │   ├── yellow angel heart left border.jpg
│   │   │   ├── yellow roses.htm
│   │   │   ├── yellow roses.jpg
│   │   │   ├── yellow stone.gif
│   │   │   └── yellow stone.htm
│   │   ├── angels/
│   │   │   ├── angel framed left border.htm
│   │   │   ├── angel framed left border.jpg
│   │   │   ├── angel prayer left border.gif
│   │   │   ├── angel prayer left border.htm
│   │   │   ├── angel rose left border.htm
│   │   │   ├── angel rose left border.jpg
│   │   │   ├── angel.htm
│   │   │   ├── angel.jpg
│   │   │   ├── angels.inf
│   │   │   ├── angles.inf
│   │   │   ├── baby_angel.htm
│   │   │   ├── baby_angel.jpg
│   │   │   ├── yellow angel heart left border.htm
│   │   │   └── yellow angel heart left border.jpg
│   │   ├── animals/
│   │   │   ├── animals.inf
│   │   │   ├── bear and roses left border.htm
│   │   │   ├── bear and roses left border.jpg
│   │   │   ├── bird.htm
│   │   │   ├── bird.jpg
│   │   │   ├── bookworm puppy left border.htm
│   │   │   ├── bookworm puppy left border.jpg
│   │   │   ├── cat serenade left border.htm
│   │   │   ├── cat serenade left border.jpg
│   │   │   ├── chicken.gif
│   │   │   ├── chicken.htm
│   │   │   ├── cougar left border.htm
│   │   │   ├── cougar left border.jpg
│   │   │   ├── dances with wolves.htm
│   │   │   ├── dances with wolves.jpg
│   │   │   ├── dolphins.htm
│   │   │   ├── dolphins.jpg
│   │   │   ├── doves left border.htm
│   │   │   ├── doves left border.jpg
│   │   │   ├── flying dolphins.htm
│   │   │   ├── flying dolphins.jpg
│   │   │   ├── horse left border gradient wallpaper.htm
│   │   │   ├── horse left border gradient wallpaper.jpg
│   │   │   ├── hummingbird left border.htm
│   │   │   ├── hummingbird left border.jpg
│   │   │   ├── jungle.gif
│   │   │   ├── jungle.htm
│   │   │   ├── kitten hammock left border.htm
│   │   │   ├── kitten hammock left border.jpg
│   │   │   ├── lion and mate.htm
│   │   │   ├── lion and mate.jpg
│   │   │   ├── lions and unicorns top border.htm
│   │   │   ├── lions and unicorns top border.jpg
│   │   │   ├── mouse left border.htm
│   │   │   ├── mouse left border.jpg
│   │   │   ├── mouse raised left border.htm
│   │   │   ├── mouse raised left border.jpg
│   │   │   ├── octopus.htm
│   │   │   ├── octopus.jpg
│   │   │   ├── paw print --- small.gif
│   │   │   ├── paw print --- small.htm
│   │   │   ├── paw print.gif
│   │   │   ├── paw print.htm
│   │   │   ├── teddy bear left border.htm
│   │   │   ├── teddy bear left border.jpg
│   │   │   ├── teddy left border.htm
│   │   │   └── teddy left border.jpg
│   │   ├── artsy/
│   │   │   ├── art deco left border.htm
│   │   │   ├── art deco left border.jpg
│   │   │   ├── art deco.html
│   │   │   ├── art deco.jpg
│   │   │   ├── artsy.inf
│   │   │   ├── buttons.htm
│   │   │   ├── buttons.jpg
│   │   │   ├── fun bus.htm
│   │   │   ├── funbus.gif
│   │   │   ├── geometric left border.htm
│   │   │   ├── geometric left border.jpg
│   │   │   ├── grooves.gif
│   │   │   ├── grooves.htm
│   │   │   ├── jellybeans.gif
│   │   │   ├── jellybeans.htm
│   │   │   ├── monet.html
│   │   │   ├── monet.jpg
│   │   │   ├── monetsummer.htm
│   │   │   ├── monetsummer.jpg
│   │   │   ├── pastel monet.bmp
│   │   │   ├── pastel monet.htm
│   │   │   ├── pastel plaid.gif
│   │   │   ├── pastel plaid.htm
│   │   │   ├── pastelplaid.gif
│   │   │   ├── pretty peacock.html
│   │   │   ├── pretty peacock.jpg
│   │   │   ├── rustfoil.htm
│   │   │   ├── rustfoil.jpg
│   │   │   ├── springcolumns.htm
│   │   │   ├── springcolumns.jpg
│   │   │   ├── springmonet.htm
│   │   │   ├── springmonet.jpg
│   │   │   ├── white chocolate.html
│   │   │   └── white chocolate.jpg
│   │   ├── black or dark/
│   │   │   ├── black border.html
│   │   │   ├── black textured.html
│   │   │   ├── blackback.gif
│   │   │   ├── blacktexture.gif
│   │   │   ├── blast.htm
│   │   │   ├── blastside22.gif
│   │   │   ├── bod.inf
│   │   │   ├── boxed.gif
│   │   │   ├── boxed.htm
│   │   │   ├── dark decor.html
│   │   │   ├── dark decor.jpg
│   │   │   ├── dark.gif
│   │   │   ├── dark.htm
│   │   │   ├── darkness.gif
│   │   │   ├── darkness.htm
│   │   │   ├── doom and gloom.htm
│   │   │   ├── doom and gloom.jpg
│   │   │   ├── glowtip.gif
│   │   │   ├── glowtips.htm
│   │   │   ├── indian rug left border.htm
│   │   │   ├── indian rug left border.jpg
│   │   │   ├── judge's chambers.gif
│   │   │   ├── judge's chambers.htm
│   │   │   ├── neon.htm
│   │   │   ├── neongrad.gif
│   │   │   ├── orangeblur.htm
│   │   │   ├── orangebrick.htm
│   │   │   ├── orangeline.htm
│   │   │   ├── orgline.gif
│   │   │   ├── orngblur.gif
│   │   │   ├── orngneed.htm
│   │   │   ├── ornnedle.gif
│   │   │   ├── pirate theme.htm
│   │   │   ├── pirate theme.jpg
│   │   │   ├── riverrocks.htm
│   │   │   ├── riverrocks.jpg
│   │   │   ├── rock.gif
│   │   │   ├── stars.htm
│   │   │   ├── stars.jpg
│   │   │   ├── stoneborder.htm
│   │   │   ├── sun.gif
│   │   │   ├── sun.htm
│   │   │   ├── techtile.jpg
│   │   │   └── techtiles.htm
│   │   ├── blue/
│   │   │   ├── blue border.html
│   │   │   ├── blue flower.htm
│   │   │   ├── blue flower.jpg
│   │   │   ├── blue gradient.htm
│   │   │   ├── blue gradient.jpg
│   │   │   ├── blue parchment.gif
│   │   │   ├── blue parchment.htm
│   │   │   ├── blue plaid.gif
│   │   │   ├── blue plaid.htm
│   │   │   ├── blue rain.gif
│   │   │   ├── blue rain.htm
│   │   │   ├── blue scribble.gif
│   │   │   ├── blue scribble.htm
│   │   │   ├── blue sky.htm
│   │   │   ├── blue sky.jpg
│   │   │   ├── blue speckled.gif
│   │   │   ├── blue speckled.htm
│   │   │   ├── blue sribble.htm
│   │   │   ├── blue swirl.gif
│   │   │   ├── blue swirl.htm
│   │   │   ├── blue textured.html
│   │   │   ├── blue.inf
│   │   │   ├── blueback.gif
│   │   │   ├── bluebox.htm
│   │   │   ├── bluegrad.gif
│   │   │   ├── bluegrad.htm
│   │   │   ├── bluetexture.gif
│   │   │   ├── blueweave.gif
│   │   │   ├── blueweave.htm
│   │   │   ├── bluwhite.gif
│   │   │   ├── bluwhite.htm
│   │   │   ├── bubbles top border.htm
│   │   │   ├── bubbles top border.jpg
│   │   │   ├── bubbles.htm
│   │   │   ├── bubbles.jpg
│   │   │   ├── cinder wall.htm
│   │   │   ├── cinder wall.jpg
│   │   │   ├── deep blue.html
│   │   │   ├── deep blue.jpg
│   │   │   ├── embroidered heart with wallpaper.htm
│   │   │   ├── embroidered heart with wallpaper.jpg
│   │   │   ├── happy face left border.gif
│   │   │   ├── happy face left border.htm
│   │   │   ├── hearts top border cyan wallpaper.htm
│   │   │   ├── hearts top border cyan wallpaper.jpg
│   │   │   ├── lace left border.htm
│   │   │   ├── lace left border.jpg
│   │   │   ├── pastel top border.htm
│   │   │   ├── pastel top border.jpg
│   │   │   ├── tech.gif
│   │   │   ├── technical.htm
│   │   │   ├── water.gif
│   │   │   ├── water.htm
│   │   │   ├── wavy blue.html
│   │   │   └── wavy blue.jpg
│   │   ├── brown/
│   │   │   ├── brown.inf
│   │   │   ├── cardboard box.html
│   │   │   ├── cardboard box.jpg
│   │   │   ├── currency.gif
│   │   │   ├── currency.htm
│   │   │   ├── desert.gif
│   │   │   ├── desert.htm
│   │   │   ├── hummingbirds and butterflies left border.htm
│   │   │   ├── hummingbirds and butterflies left border.jpg
│   │   │   ├── tan marble.htm
│   │   │   ├── tan marble.jpg
│   │   │   ├── tan paper.gif
│   │   │   ├── tan paper.htm
│   │   │   ├── tan wallpaper.htm
│   │   │   ├── tan wallpaper.jpg
│   │   │   ├── tanspecks.htm
│   │   │   ├── tanspecks.jpg
│   │   │   ├── tiger.jpg
│   │   │   ├── tigereye.htm
│   │   │   ├── tornsheet.gif
│   │   │   ├── tornsheet.htm
│   │   │   ├── walnut.gif
│   │   │   └── walnut.htm
│   │   ├── deleted/
│   │   │   ├── backgrounds/
│   │   │   │   ├── aqua textured.jpg
│   │   │   │   ├── ash blue curtain.jpg
│   │   │   │   ├── beaded.gif
│   │   │   │   ├── beaded.htm
│   │   │   │   ├── blue flourescent lights.jpg
│   │   │   │   ├── blue-dark textured.jpg
│   │   │   │   ├── blue-medium textured.jpg
│   │   │   │   ├── checkerboard-pastel.jpg
│   │   │   │   ├── cyan heavy textured.jpg
│   │   │   │   ├── cyan textured.jpg
│   │   │   │   ├── grass like textured.jpg
│   │   │   │   ├── gray textured.jpg
│   │   │   │   ├── green flourescent lights.jpg
│   │   │   │   ├── lime texture.jpg
│   │   │   │   ├── pea textured.jpg
│   │   │   │   ├── pink flourescent lights.jpg
│   │   │   │   ├── purple textured.jpg
│   │   │   │   └── tan textured.jpg
│   │   │   ├── cartoon char/
│   │   │   │   ├── chuck-s.gif
│   │   │   │   ├── chuckie-2.jpg
│   │   │   │   ├── chuckie.gif
│   │   │   │   ├── pierre lepeu.htm
│   │   │   │   ├── pierre lepeu.jpg
│   │   │   │   ├── rugrats- angelica 2.htm
│   │   │   │   ├── rugrats- angelica.jpg
│   │   │   │   ├── rugrats- tommy 3.htm
│   │   │   │   ├── rugrats- tommy and chuckie.jpg
│   │   │   │   ├── rugrats- toy dog.htm
│   │   │   │   ├── rugrats- toy dog.jpg
│   │   │   │   ├── rugrats-chuckie 2.htm
│   │   │   │   ├── rugrats-chuckie.htm
│   │   │   │   ├── rugrats-tommy 2.htm
│   │   │   │   ├── rugrats-tommy 2.jpg
│   │   │   │   ├── rugrats-tommy and chuckie.htm
│   │   │   │   ├── rugrats-tommy.gif
│   │   │   │   ├── rugrats-tommy.htm
│   │   │   │   ├── rugrats-twins.htm
│   │   │   │   ├── rugrats.bmp
│   │   │   │   ├── rugrats.htm
│   │   │   │   ├── tolkien.htm
│   │   │   │   ├── tolkien.jpg
│   │   │   │   ├── tommy-s.gif
│   │   │   │   └── twins-s.gif
│   │   │   ├── vintage/
│   │   │   │   ├── girl butterfly left border.htm
│   │   │   │   ├── girl butterfly left border.jpg
│   │   │   │   ├── girl fairies.htm
│   │   │   │   ├── girl fairies.jpg
│   │   │   │   ├── girl fairy hugging rose left border.htm
│   │   │   │   ├── girl fairy hugging rose left border.jpg
│   │   │   │   ├── girl vintage left border.htm
│   │   │   │   ├── girl vintage left border.jpg
│   │   │   │   ├── girl.htm
│   │   │   │   ├── girl.jpg
│   │   │   │   ├── little girl.htm
│   │   │   │   ├── little girl.jpg
│   │   │   │   ├── milk bones.htm
│   │   │   │   └── milk bones.jpg
│   │   │   ├── anniversary invitation bkgrd.gif
│   │   │   ├── anniversary invitation.htm
│   │   │   ├── bggraywhite.gif
│   │   │   ├── birthday party invite bkgrd.gif
│   │   │   ├── birthday party invite.htm
│   │   │   ├── bkgnd4.gif
│   │   │   ├── blood.gif
│   │   │   ├── blood.htm
│   │   │   ├── box.gif
│   │   │   ├── boxblue.gif
│   │   │   ├── brick.gif
│   │   │   ├── galahad.htm
│   │   │   ├── galahad.jpg
│   │   │   ├── garden baby button left border.jpg
│   │   │   ├── gradbluwhite.gif
│   │   │   ├── gray sidebar.htm
│   │   │   ├── gray textured.htm
│   │   │   ├── guinevere.htm
│   │   │   ├── guinevere.jpg
│   │   │   ├── juliet.htm
│   │   │   ├── juliet.jpg
│   │   │   ├── ltlgrwht.gif
│   │   │   ├── ophelia.htm
│   │   │   ├── ophelia.jpg
│   │   │   ├── peach paper.jpg
│   │   │   ├── purple dakota theme.jpg
│   │   │   ├── snot.htm
│   │   │   ├── woodstock wedding left border.htm
│   │   │   ├── woodstock wedding left border.jpg
│   │   │   ├── zodiac symbols top border.htm
│   │   │   └── zodiac symbols top border.jpg
│   │   ├── flowers/
│   │   │   ├── apple blossom left border.htm
│   │   │   ├── apple blossom left border.jpg
│   │   │   ├── bouquet.htm
│   │   │   ├── bouquet.jpg
│   │   │   ├── carib roses.htm
│   │   │   ├── caribbean roses.jpg
│   │   │   ├── embossed rose green background.gif
│   │   │   ├── embossed rose green background.htm
│   │   │   ├── floral purple left border.htm
│   │   │   ├── floral purple left border.jpg
│   │   │   ├── floral top border.htm
│   │   │   ├── floral top border.jpg
│   │   │   ├── floral.htm
│   │   │   ├── floral.jpg
│   │   │   ├── floral1.htm
│   │   │   ├── flower letter bkgrd.gif
│   │   │   ├── flower letter.htm
│   │   │   ├── flowers.inf
│   │   │   ├── framed flower left border.htm
│   │   │   ├── framed flower left border.jpg
│   │   │   ├── geranimum left border wood wallpaper.htm
│   │   │   ├── geranimum left border wood wallpaper.jpg
│   │   │   ├── left border victorian.htm
│   │   │   ├── left border victorian.jpg
│   │   │   ├── light blue floral wallpaper.htm
│   │   │   ├── light blue floral wallpaper.jpg
│   │   │   ├── orange haze roses.jpg
│   │   │   ├── orange rose.htm
│   │   │   ├── orange roses.jpg
│   │   │   ├── peace rose.jpg
│   │   │   ├── peach paper.html
│   │   │   ├── peach rose.htm
│   │   │   ├── peach roses.htm
│   │   │   ├── peach roses.jpg
│   │   │   ├── pimpernel left border.htm
│   │   │   ├── pimpernel left border.jpg
│   │   │   ├── pink floral wallpaper.htm
│   │   │   ├── pink floral wallpaper.jpg
│   │   │   ├── pink haze roses.jpg
│   │   │   ├── pink haze.htm
│   │   │   ├── pink roses.htm
│   │   │   ├── pink roses.jpg
│   │   │   ├── red flower left border.htm
│   │   │   ├── red flower left border.jpg
│   │   │   ├── red roses.htm
│   │   │   ├── red roses.jpg
│   │   │   ├── rose framed left border wallpaper.htm
│   │   │   ├── rose framed left border wallpaper.jpg
│   │   │   ├── rose music top border.htm
│   │   │   ├── rose music top border.jpg
│   │   │   ├── rose wallpaper.htm
│   │   │   ├── rose wallpaper.jpg
│   │   │   ├── rose.htm
│   │   │   ├── roseback.jpg
│   │   │   ├── roses and fan left border.htm
│   │   │   ├── roses and fan left border.jpg
│   │   │   ├── roses.htm
│   │   │   ├── roseweave.htm
│   │   │   ├── roseweave.jpg
│   │   │   ├── samba roses.htm
│   │   │   ├── samba roses.jpg
│   │   │   ├── satin roses.htm
│   │   │   ├── satin roses.jpg
│   │   │   ├── sunflower love.gif
│   │   │   ├── sunflower love.htm
│   │   │   ├── sunflowers top border.gif
│   │   │   ├── sunflowers top border.htm
│   │   │   ├── white roses.htm
│   │   │   ├── white roses.jpg
│   │   │   ├── yellow roses.htm
│   │   │   └── yellow roses.jpg
│   │   ├── gold and yellows/
│   │   │   ├── chrome metal.html
│   │   │   ├── chrome metal.jpg
│   │   │   ├── gold parchment.gif
│   │   │   ├── gold parchment.htm
│   │   │   ├── gyellow.inf
│   │   │   ├── pine lumber.htm
│   │   │   ├── pine lumber.jpg
│   │   │   ├── sand bkgrd.gif
│   │   │   ├── sand parchment.gif
│   │   │   ├── sand parchment.htm
│   │   │   ├── sand tile weave.gif
│   │   │   ├── sand tile weave.htm
│   │   │   ├── sand.gif
│   │   │   ├── sand.htm
│   │   │   ├── starburst.gif
│   │   │   ├── starburst.htm
│   │   │   ├── tiki lounge.htm
│   │   │   ├── tiki.gif
│   │   │   ├── transback.htm
│   │   │   ├── transback.jpg
│   │   │   ├── wine cork.html
│   │   │   ├── wine cork.jpg
│   │   │   ├── yellow stone.gif
│   │   │   └── yellow stone.htm
│   │   ├── gray/
│   │   │   ├── chess.gif
│   │   │   ├── chess.htm
│   │   │   ├── dark gray marble.htm
│   │   │   ├── dark gray marble.jpg
│   │   │   ├── gray brick.gif
│   │   │   ├── gray brick.htm
│   │   │   ├── gray marble.gif
│   │   │   ├── gray marble.htm
│   │   │   ├── gray rain.gif
│   │   │   ├── gray rain.htm
│   │   │   ├── gray sky.htm
│   │   │   ├── gray sky.jpg
│   │   │   ├── gray stone.htm
│   │   │   ├── gray stone.jpg
│   │   │   ├── gray swirl.gif
│   │   │   ├── gray swirl.htm
│   │   │   ├── gray wood.htm
│   │   │   ├── gray wood.jpg
│   │   │   ├── gray wrinkled.gif
│   │   │   ├── gray wrinkled.htm
│   │   │   ├── gray.gif
│   │   │   ├── gray.htm
│   │   │   ├── gray.inf
│   │   │   ├── grey swirl.html
│   │   │   ├── grey swirl.jpg
│   │   │   ├── parched paper.html
│   │   │   ├── parched paper.jpg
│   │   │   ├── small news.htm
│   │   │   ├── small news.jpg
│   │   │   ├── speckled.html
│   │   │   ├── speckled.jpg
│   │   │   ├── wrinkled paper.gif
│   │   │   ├── wrinkled paper.htm
│   │   │   ├── yarn.html
│   │   │   └── yarn.jpg
│   │   ├── green/
│   │   │   ├── creme.gif
│   │   │   ├── creme.htm
│   │   │   ├── dad's shirt.gif
│   │   │   ├── dad's shirt.htm
│   │   │   ├── frogs in the pond.htm
│   │   │   ├── frogs in the pond.jpg
│   │   │   ├── gb.gif
│   │   │   ├── gradient lime sidebar.gif
│   │   │   ├── gradient lime sidebar.htm
│   │   │   ├── green water.gif
│   │   │   ├── green water.htm
│   │   │   ├── green.inf
│   │   │   ├── greenbraised.htm
│   │   │   ├── greenbraised.jpg
│   │   │   ├── greenmushroom.htm
│   │   │   ├── greenmushroom.jpg
│   │   │   ├── griffen left border.htm
│   │   │   ├── griffen left border.jpg
│   │   │   ├── ivy.gif
│   │   │   ├── ivy.htm
│   │   │   ├── lime sidebar.gif
│   │   │   ├── lime sidebar.htm
│   │   │   ├── scalegreenborder.htm
│   │   │   ├── spring.jpg
│   │   │   ├── sprite.gif
│   │   │   └── sprite.htm
│   │   ├── hands and people/
│   │   │   ├── sand left border hands.htm
│   │   │   └── sand left border hands.jpg
│   │   ├── holidays/
│   │   │   ├── christmas/
│   │   │   │   ├── bear.jpg
│   │   │   │   ├── christmas trees.gif
│   │   │   │   ├── christmas wishes.gif
│   │   │   │   ├── christmas wishes.htm
│   │   │   │   ├── christmas.inf
│   │   │   │   ├── flakes.htm
│   │   │   │   ├── flakes.jpg
│   │   │   │   ├── happy holidays.htm
│   │   │   │   ├── happyhol.gif
│   │   │   │   ├── holiday letter bkgrd.gif
│   │   │   │   ├── holiday letter.htm
│   │   │   │   ├── holiday symbols bkgrd.gif
│   │   │   │   ├── holiday symbols.htm
│   │   │   │   ├── santa and snowball left border.htm
│   │   │   │   ├── santa and snowball left border.jpg
│   │   │   │   ├── santa workshop.gif
│   │   │   │   ├── snowflake.gif
│   │   │   │   ├── snowy greetings bkgrd.gif
│   │   │   │   └── snowy greetings.htm
│   │   │   ├── easter/
│   │   │   │   ├── easter bunny.htm
│   │   │   │   ├── easter bunny.jpg
│   │   │   │   └── easter.inf
│   │   │   ├── father's day/
│   │   │   │   ├── fathers.inf
│   │   │   │   ├── fishing left border.gif
│   │   │   │   └── fishing left border.htm
│   │   │   ├── halloween/
│   │   │   │   ├── aniban.gif
│   │   │   │   ├── anighost.gif
│   │   │   │   ├── animated ghost.htm
│   │   │   │   ├── animated happy halloween.htm
│   │   │   │   ├── b-cat2.gif
│   │   │   │   ├── bat3.gif
│   │   │   │   ├── big bat.htm
│   │   │   │   ├── black on orange.html
│   │   │   │   ├── blackorange pumpkin.htm
│   │   │   │   ├── d-witch.gif
│   │   │   │   ├── dark blue back.htm
│   │   │   │   ├── fairies.gif
│   │   │   │   ├── frog witch left border.gif
│   │   │   │   ├── frog witch left border.htm
│   │   │   │   ├── ghosts left border.gif
│   │   │   │   ├── ghosts left border.htm
│   │   │   │   ├── halloween border.htm
│   │   │   │   ├── halloween simple.htm
│   │   │   │   ├── halloween.inf
│   │   │   │   ├── halloween.jpg
│   │   │   │   ├── hallown.ttf
│   │   │   │   ├── happy halloween left border.htm
│   │   │   │   ├── happy halloween left border.jpg
│   │   │   │   ├── happyhol.gif
│   │   │   │   ├── haunted house left border.gif
│   │   │   │   ├── haunted house left border.htm
│   │   │   │   ├── k-witch3.gif
│   │   │   │   ├── mpumpkin.gif
│   │   │   │   ├── popup boo!.html
│   │   │   │   ├── pumpkin trolls.htm
│   │   │   │   ├── pumpkin-light-b2.gif
│   │   │   │   ├── pumpkins illuminated left border.gif
│   │   │   │   ├── pumpkins illuminated left border.htm
│   │   │   │   ├── pumpkins left border.gif
│   │   │   │   ├── pumpkins left border.htm
│   │   │   │   ├── spooky tree left border.htm
│   │   │   │   ├── spooky tree left border.jpg
│   │   │   │   ├── trick or treat.htm
│   │   │   │   ├── trick-r-treat left border.gif
│   │   │   │   ├── trick-r-treat left border.htm
│   │   │   │   ├── trick-t2.gif
│   │   │   │   ├── witch background.htm
│   │   │   │   ├── witches hat left border.gif
│   │   │   │   └── witches hat left border.htm
│   │   │   └── valentines day/
│   │   │       ├── pierre lepeu.htm
│   │   │       ├── pierre lepeu.jpg
│   │   │       ├── scribble hearts 01.gif
│   │   │       ├── scribble hearts 02.gif
│   │   │       ├── scribble hearts bkgrd.gif
│   │   │       ├── scribble hearts.htm
│   │   │       ├── valentine balloon.htm
│   │   │       ├── valentine balloon.jpg
│   │   │       ├── valentine chimes.htm
│   │   │       ├── valentine chimes.jpg
│   │   │       ├── valentine cupid.htm
│   │   │       ├── valentine cupid.jpg
│   │   │       ├── valentine girl.htm
│   │   │       ├── valentine girl.jpg
│   │   │       ├── valentine stamps bkgrd.gif
│   │   │       ├── valentine stamps.htm
│   │   │       └── valentines.inf
│   │   ├── iexpress/
│   │   │   ├── advpack.dll
│   │   │   ├── advpack.sym
│   │   │   ├── angles.sed
│   │   │   ├── animals.sed
│   │   │   ├── anniversaries.sed
│   │   │   ├── artsy.sed
│   │   │   ├── babies.sed
│   │   │   ├── birthdays.sed
│   │   │   ├── blackordark.sed
│   │   │   ├── blue.sed
│   │   │   ├── brown.sed
│   │   │   ├── christmas.sed
│   │   │   ├── easter.sed
│   │   │   ├── family.sed
│   │   │   ├── fathers.sed
│   │   │   ├── flowers.sed
│   │   │   ├── getwell.sed
│   │   │   ├── gray.sed
│   │   │   ├── green.sed
│   │   │   ├── gyellow.sed
│   │   │   ├── halloween.sed
│   │   │   ├── iexpress.dbg
│   │   │   ├── iexpress.exe
│   │   │   ├── iexpress.sym
│   │   │   ├── iexpress.tif
│   │   │   ├── invitations.sed
│   │   │   ├── literary.sed
│   │   │   ├── makecab.exe
│   │   │   ├── moving.sed
│   │   │   ├── natrure.sed
│   │   │   ├── pinks.sed
│   │   │   ├── purple.sed
│   │   │   ├── readme.txt
│   │   │   ├── setup.inf
│   │   │   ├── summer.sed
│   │   │   ├── thankyou.sed
│   │   │   ├── updfile.dbg
│   │   │   ├── updfile.exe
│   │   │   ├── updfile.sym
│   │   │   ├── valentines.sed
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf16.sym
│   │   │   ├── w95inf32.dll
│   │   │   ├── w95inf32.sym
│   │   │   ├── wextract.dbg
│   │   │   ├── wextract.exe
│   │   │   ├── wextract.sym
│   │   │   ├── wild.sed
│   │   │   └── work.sed
│   │   ├── literary/
│   │   │   ├── black left border hands.htm
│   │   │   ├── black left border hands.jpg
│   │   │   ├── cameo left border.gif
│   │   │   ├── cameo left border.htm
│   │   │   ├── dragon left border.htm
│   │   │   ├── dragon left border.jpg
│   │   │   └── literary.inf
│   │   ├── nature/
│   │   │   ├── bees and honey top border.htm
│   │   │   ├── bees and honey top border.jpg
│   │   │   ├── clouds.htm
│   │   │   ├── clouds.jpg
│   │   │   ├── fruit and watering can.htm
│   │   │   ├── fruit and watering can.jpg
│   │   │   ├── home heart.htm
│   │   │   ├── home heart.jpg
│   │   │   ├── lighthouse right.htm
│   │   │   ├── lighthouse right.jpg
│   │   │   ├── mountain view left border.htm
│   │   │   ├── mountain view left border.jpg
│   │   │   ├── nature.inf
│   │   │   ├── old farm left border.htm
│   │   │   ├── old farm left border.jpg
│   │   │   ├── sea shells left border.htm
│   │   │   └── sea shells left border.jpg
│   │   ├── pinks and reds/
│   │   │   ├── cut out hearts left border.htm
│   │   │   ├── cut out hearts left border.jpg
│   │   │   ├── homey things left border.htm
│   │   │   ├── homey things left border.jpg
│   │   │   ├── kitten and rose left border.htm
│   │   │   ├── kitten and rose left border.jpg
│   │   │   ├── mabel.htm
│   │   │   ├── mabelb.gif
│   │   │   ├── mabelt.gif
│   │   │   ├── mauve textured.html
│   │   │   ├── mauveback.gif
│   │   │   ├── mauvetexture.gif
│   │   │   ├── mavue border.html
│   │   │   ├── passion fruit.html
│   │   │   ├── passion fruit.jpg
│   │   │   ├── pink embossed roses.htm
│   │   │   ├── pink embossed roses.jpg
│   │   │   ├── pink flamingo left border.htm
│   │   │   ├── pink flamingo left border.jpg
│   │   │   ├── pink heart wallpaper.gif
│   │   │   ├── pink heart wallpaper.htm
│   │   │   ├── pink marble.gif
│   │   │   ├── pink marble.htm
│   │   │   ├── pink.gif
│   │   │   ├── pink.htm
│   │   │   ├── pinkrose.htm
│   │   │   ├── pinkrose.jpg
│   │   │   ├── pinks.inf
│   │   │   ├── red border.html
│   │   │   ├── red textured.html
│   │   │   ├── redback.gif
│   │   │   ├── redtexture.gif
│   │   │   ├── redvanilla.gif
│   │   │   ├── redvanilla.htm
│   │   │   ├── rosewood left border.htm
│   │   │   ├── rosewood left border.jpg
│   │   │   ├── story book.htm
│   │   │   ├── storybook.gif
│   │   │   ├── wire hearts left border.gif
│   │   │   └── wire hearts left border.htm
│   │   ├── purple/
│   │   │   ├── castle wall.htm
│   │   │   ├── castle wall.jpg
│   │   │   ├── dalmation left border.htm
│   │   │   ├── dalmation left border.jpg
│   │   │   ├── fassion foil.html
│   │   │   ├── fassion foil.jpg
│   │   │   ├── fluid purple.html
│   │   │   ├── fluid purple.jpg
│   │   │   ├── happy left border.htm
│   │   │   ├── happy left border.jpg
│   │   │   ├── parchment purple.gif
│   │   │   ├── parchment purple.html
│   │   │   ├── parchment purple.jpg
│   │   │   ├── purple blush.gif
│   │   │   ├── purple blush.htm
│   │   │   ├── purple border.html
│   │   │   ├── purple cyan.htm
│   │   │   ├── purple cyan.jpg
│   │   │   ├── purple sky.gif
│   │   │   ├── purple sky.htm
│   │   │   ├── purple speckled.gif
│   │   │   ├── purple speckled.htm
│   │   │   ├── purple textured.html
│   │   │   ├── purple wave.jpg
│   │   │   ├── purple.inf
│   │   │   ├── purpleback.gif
│   │   │   ├── purpletexture.gif
│   │   │   ├── purplishparchment.gif
│   │   │   ├── purplishparchment.htm
│   │   │   ├── sea marble.htm
│   │   │   ├── sea marble.jpg
│   │   │   ├── stucco.gif
│   │   │   └── stucco.htm
│   │   ├── seasons/
│   │   │   └── summer/
│   │   │       ├── beach.htm
│   │   │       ├── beach.jpg
│   │   │       ├── fishing girl.htm
│   │   │       ├── fishing girl.jpg
│   │   │       ├── fishing.htm
│   │   │       ├── fishing.jpg
│   │   │       └── summer.inf
│   │   ├── special occasions and invitations/
│   │   │   ├── anniversaries/
│   │   │   │   ├── anniversaries.inf
│   │   │   │   ├── anniversary hearts.htm
│   │   │   │   ├── heart arrow.gif
│   │   │   │   ├── heart border.gif
│   │   │   │   ├── hearts.bmp
│   │   │   │   ├── romantic dinner invite bkgrd.gif
│   │   │   │   └── romantic dinner invite.htm
│   │   │   ├── babies and childrens/
│   │   │   │   ├── babies.inf
│   │   │   │   ├── baby announcement bkgrd.gif
│   │   │   │   ├── baby announcement.htm
│   │   │   │   ├── baby bear.gif
│   │   │   │   ├── baby news bkgrd.gif
│   │   │   │   ├── baby news.htm
│   │   │   │   ├── baby pin.gif
│   │   │   │   ├── baby rock-a-bye.htm
│   │   │   │   ├── baby rock-a-bye.jpg
│   │   │   │   ├── bath time.htm
│   │   │   │   ├── bath time.jpg
│   │   │   │   ├── carousel horse.htm
│   │   │   │   ├── carousel horse.jpg
│   │   │   │   ├── cutie pie.htm
│   │   │   │   ├── cutie pie.jpg
│   │   │   │   ├── fast friends.htm
│   │   │   │   └── fast friends.jpg
│   │   │   ├── birthdays/
│   │   │   │   ├── balloon party invitation bkgrd.jpg
│   │   │   │   ├── balloon party invitation.htm
│   │   │   │   ├── birthday candles bkgrd.gif
│   │   │   │   ├── birthday candles.htm
│   │   │   │   ├── birthdays.inf
│   │   │   │   ├── candles.gif
│   │   │   │   ├── one green balloon.gif
│   │   │   │   ├── running birthday.htm
│   │   │   │   ├── running.gif
│   │   │   │   └── two green balloons.gif
│   │   │   ├── family events/
│   │   │   │   ├── celebrate.gif
│   │   │   │   ├── celebrate.htm
│   │   │   │   ├── family reunion1.htm
│   │   │   │   ├── family reunion2.htm
│   │   │   │   ├── family.inf
│   │   │   │   ├── holding hands 01.gif
│   │   │   │   └── holding hands 02.gif
│   │   │   ├── get well/
│   │   │   │   ├── chicken soup bkgrd.gif
│   │   │   │   ├── chicken soup.htm
│   │   │   │   ├── getwell.inf
│   │   │   │   └── soup bowl.gif
│   │   │   ├── moving/
│   │   │   │   ├── aliens moving bkgrd.gif
│   │   │   │   ├── aliens moving.htm
│   │   │   │   ├── aliens.gif
│   │   │   │   ├── birdhouse.gif
│   │   │   │   ├── moving birdhouses.htm
│   │   │   │   └── moving.inf
│   │   │   ├── thank you/
│   │   │   │   ├── general thank you.htm
│   │   │   │   ├── leafy thanks bkgrd.gif
│   │   │   │   ├── leafy thanks.htm
│   │   │   │   ├── sidewalk art thank you.gif
│   │   │   │   ├── sidewalk art thank you.htm
│   │   │   │   ├── thank you.gif
│   │   │   │   └── thankyou.inf
│   │   │   ├── congratulations top border.htm
│   │   │   ├── congratulations top border.jpg
│   │   │   ├── for sale bkgrd.gif
│   │   │   ├── for sale.htm
│   │   │   ├── formal announcement bkgrd.gif
│   │   │   ├── formal announcement.htm
│   │   │   ├── garage sale.gif
│   │   │   ├── garage sale.htm
│   │   │   ├── gathering invitation bkgrd.jpg
│   │   │   ├── gathering invitation.htm
│   │   │   ├── hello.gif
│   │   │   ├── invitations.inf
│   │   │   ├── just hello.htm
│   │   │   ├── pcfrustration.htm
│   │   │   ├── pcfrustration.jpg
│   │   │   └── squiggles.gif
│   │   ├── wild/
│   │   │   ├── psych start left border.htm
│   │   │   ├── psych start left border.jpg
│   │   │   ├── psychedelic left border.htm
│   │   │   ├── psychedelic left border.jpg
│   │   │   ├── psychedelic.htm
│   │   │   ├── psychedelic.jpg
│   │   │   ├── psychedelic2.htm
│   │   │   ├── psychedelic2.jpg
│   │   │   ├── psychedelic3.htm
│   │   │   ├── psychedelic3.jpg
│   │   │   ├── sun and moon.htm
│   │   │   ├── sun and moon.jpg
│   │   │   ├── tie dye.htm
│   │   │   ├── tie dye.jpg
│   │   │   └── wild.inf
│   │   ├── work type things/
│   │   │   ├── buns.gif
│   │   │   ├── buns.htm
│   │   │   ├── cd.htm
│   │   │   ├── cd.jpg
│   │   │   ├── circles.gif
│   │   │   ├── circles.htm
│   │   │   ├── clipart.gif
│   │   │   ├── clipart.htm
│   │   │   ├── connectivity.gif
│   │   │   ├── connectivity.htm
│   │   │   ├── email1.gif
│   │   │   ├── email1.htm
│   │   │   ├── email2.htm
│   │   │   ├── email2.jpg
│   │   │   ├── notebook.htm
│   │   │   ├── notebook.jpg
│   │   │   ├── odds and ends.htm
│   │   │   ├── oddsandends.bmp
│   │   │   ├── office supplies.gif
│   │   │   ├── office supplies.htm
│   │   │   ├── pcfrustration.htm
│   │   │   ├── pcfrustration.jpg
│   │   │   ├── pushpins and paper clips left border.gif
│   │   │   ├── pushpins and paper clips left border.htm
│   │   │   ├── tech tools.gif
│   │   │   ├── tech tools.htm
│   │   │   └── work.inf
│   │   ├── angels.exe
│   │   ├── animals.exe
│   │   ├── anniversaries.exe
│   │   ├── artsy.exe
│   │   ├── babies.exe
│   │   ├── birthdays.exe
│   │   ├── blackordark.exe
│   │   ├── blue.exe
│   │   ├── brown.exe
│   │   ├── christmas.exe
│   │   ├── easter.exe
│   │   ├── family.exe
│   │   ├── fathers.exe
│   │   ├── flowers.exe
│   │   ├── getwell.exe
│   │   ├── goldnyellow.exe
│   │   ├── gray.exe
│   │   ├── green.exe
│   │   ├── halloween.exe
│   │   ├── invitations.exe
│   │   ├── list.txt
│   │   ├── literary.exe
│   │   ├── moving.exe
│   │   ├── nature.exe
│   │   ├── pinksandreds.exe
│   │   ├── purple.exe
│   │   ├── summer.exe
│   │   ├── thankyou.exe
│   │   ├── valentines.exe
│   │   ├── wild.exe
│   │   └── work.exe
│   ├── wabw/
│   │   ├── bbt/
│   │   │   └── bvt160/
│   │   │       └── wab32.bbi
│   │   ├── build/
│   │   │   ├── tools/
│   │   │   │   ├── bat/
│   │   │   │   │   └── mkdrop.bat
│   │   │   │   └── bin/
│   │   │   │       ├── chmode.exe
│   │   │   │       ├── ctags.exe
│   │   │   │       ├── exp.exe
│   │   │   │       ├── grep.exe
│   │   │   │       ├── mkdep.exe
│   │   │   │       ├── mv.exe
│   │   │   │       ├── rm.exe
│   │   │   │       └── walk.exe
│   │   │   ├── wab/
│   │   │   │   ├── 1awk.tmp
│   │   │   │   ├── awk.exe
│   │   │   │   ├── bat.tmp
│   │   │   │   ├── bld.awk
│   │   │   │   ├── bld.bat
│   │   │   │   ├── bldproj.bat
│   │   │   │   ├── bt.bat
│   │   │   │   ├── build.bat
│   │   │   │   ├── checkerr.bat
│   │   │   │   ├── checkwrn.bat
│   │   │   │   ├── coreset.awk
│   │   │   │   ├── coreset.bat
│   │   │   │   ├── dcopy.bat
│   │   │   │   ├── del.awk
│   │   │   │   ├── del1.awk
│   │   │   │   ├── drop.awk
│   │   │   │   ├── drop.bat
│   │   │   │   ├── dsed.tmp
│   │   │   │   ├── dumpdat.awk
│   │   │   │   ├── dumpdat.bat
│   │   │   │   ├── email.bat
│   │   │   │   ├── error.awk
│   │   │   │   ├── error.bat
│   │   │   │   ├── gethist.awk
│   │   │   │   ├── makeall.bat
│   │   │   │   ├── makealld.awk
│   │   │   │   ├── makeallr.awk
│   │   │   │   ├── makeallt.awk
│   │   │   │   ├── makego.bat
│   │   │   │   ├── makego1.awk
│   │   │   │   ├── makego2.awk
│   │   │   │   ├── missing.awk
│   │   │   │   ├── missing.bat
│   │   │   │   ├── missing1.awk
│   │   │   │   ├── mkbat.bat
│   │   │   │   ├── myssync.bat
│   │   │   │   ├── release.awk
│   │   │   │   ├── rsed.tmp
│   │   │   │   ├── setrel.bat
│   │   │   │   ├── settools.bat
│   │   │   │   ├── ssync1.awk
│   │   │   │   ├── ssync2.awk
│   │   │   │   ├── tmplate1.awk
│   │   │   │   ├── tmplate2.awk
│   │   │   │   ├── tryerr.awk
│   │   │   │   ├── tryerr.bat
│   │   │   │   ├── tryerr.sed
│   │   │   │   ├── tsed.tmp
│   │   │   │   ├── txt2dat.bat
│   │   │   │   ├── txt2dat.sed
│   │   │   │   ├── txt2datd.awk
│   │   │   │   ├── txt2datr.awk
│   │   │   │   ├── txt2datt.awk
│   │   │   │   ├── uniq.awk
│   │   │   │   ├── ver1.awk
│   │   │   │   ├── ver2.awk
│   │   │   │   ├── verdump.awk
│   │   │   │   ├── version.bat
│   │   │   │   ├── version.txt
│   │   │   │   ├── w.bat
│   │   │   │   ├── wab.env
│   │   │   │   ├── wab.txt
│   │   │   │   ├── wabd.sed
│   │   │   │   ├── wabr.sed
│   │   │   │   ├── wabt.sed
│   │   │   │   ├── warning.awk
│   │   │   │   └── warning.bat
│   │   │   ├── razbld.bat
│   │   │   └── wabdrop.bat
│   │   ├── common/
│   │   │   ├── h/
│   │   │   │   ├── debug.h
│   │   │   │   ├── sdk.mak
│   │   │   │   ├── version.h
│   │   │   │   ├── wabdbg.h
│   │   │   │   ├── wabguid.h
│   │   │   │   └── wabmig.h
│   │   │   ├── lib/
│   │   │   │   └── x86/
│   │   │   │       ├── crypt32.lib
│   │   │   │       ├── sdk.mak
│   │   │   │       ├── wab32.lib
│   │   │   │       └── wmcserve.lib
│   │   │   ├── baseaddr.txt
│   │   │   ├── cmntgt.mak
│   │   │   ├── common.mak
│   │   │   ├── depends.sed
│   │   │   ├── rules.mak
│   │   │   ├── stdtgt.mak
│   │   │   ├── wab.mk
│   │   │   └── wabcommn.mk
│   │   ├── convert/
│   │   │   ├── cserve/
│   │   │   │   ├── dbgutil.c
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── wmcserve.c
│   │   │   │   ├── wmcserve.def
│   │   │   │   └── wmcserve.rc
│   │   │   ├── wabmig/
│   │   │   │   ├── _comctl.h
│   │   │   │   ├── _wabmig.h
│   │   │   │   ├── dbgutil.c
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── emsabtag.h
│   │   │   │   ├── export.c
│   │   │   │   ├── import.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wabguid.c
│   │   │   │   ├── wabmig.c
│   │   │   │   ├── wabmig.def
│   │   │   │   └── wabmig.rc
│   │   │   ├── wmnets/
│   │   │   │   ├── _comctl.h
│   │   │   │   ├── checks.bmp
│   │   │   │   ├── csv.c
│   │   │   │   ├── csvparse.c
│   │   │   │   ├── csvpick.c
│   │   │   │   ├── dbgutil.c
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── emsabtag.h
│   │   │   │   ├── ldif.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mapilayr.c
│   │   │   │   ├── messengr.c
│   │   │   │   ├── pab.c
│   │   │   │   ├── reg.src
│   │   │   │   ├── selfreg.src
│   │   │   │   ├── sources
│   │   │   │   ├── strings.src
│   │   │   │   ├── wabguid.c
│   │   │   │   ├── wabimp.c
│   │   │   │   ├── wabimp.def
│   │   │   │   ├── wabimp.h
│   │   │   │   ├── wabimp.rc
│   │   │   │   ├── wabimp.reg
│   │   │   │   └── wizard.bmp
│   │   │   └── dirs
│   │   ├── external/
│   │   │   ├── bin/
│   │   │   │   └── objd/
│   │   │   │       └── readme.txt
│   │   │   ├── services/
│   │   │   │   ├── bigfoot.bmp
│   │   │   │   ├── infospbz.bmp
│   │   │   │   ├── infospce.bmp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── swtchbrd.bmp
│   │   │   │   ├── verisign.bmp
│   │   │   │   ├── whowhere.bmp
│   │   │   │   └── yahoo.bmp
│   │   │   └── dirs
│   │   ├── ldapcli/
│   │   │   ├── bin/
│   │   │   │   ├── ldapcli.dll
│   │   │   │   └── msapsspc.dll
│   │   │   ├── at.cpp
│   │   │   ├── cldbg.cpp
│   │   │   ├── cldbg.h
│   │   │   ├── lcli1823.cpp
│   │   │   ├── lclilist.cpp
│   │   │   ├── lclilist.h
│   │   │   ├── lclityp.h
│   │   │   ├── lclixd.cpp
│   │   │   ├── lclixd.h
│   │   │   ├── ldap.h
│   │   │   ├── ldapber.cpp
│   │   │   ├── ldapber.cxx
│   │   │   ├── ldapber.h
│   │   │   ├── ldapcli.cpp
│   │   │   ├── ldapcli.exp
│   │   │   ├── ldapcli.h
│   │   │   ├── ldapcli.mak
│   │   │   ├── ldapcli.mdp
│   │   │   ├── ldapcli.ncb
│   │   │   ├── ldapcli.rc
│   │   │   ├── ldapclip.h
│   │   │   ├── ldaperr.h
│   │   │   ├── ldapmain.cpp
│   │   │   ├── ldapsspi.cpp
│   │   │   ├── ldapsspi.h
│   │   │   ├── lt.cpp
│   │   │   ├── lt18.cpp
│   │   │   ├── lt18.h
│   │   │   ├── lwinsock.cpp
│   │   │   ├── lwinsock.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── setup/
│   │   │   ├── cabwab.bat
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── setup.doc
│   │   │   ├── sources
│   │   │   ├── token.per
│   │   │   ├── wab.inf
│   │   │   ├── wab.src
│   │   │   ├── wabcab.src
│   │   │   └── wabver.tmp
│   │   ├── test/
│   │   │   ├── apitest/
│   │   │   │   ├── _layguid.h
│   │   │   │   ├── apitest.c
│   │   │   │   ├── apitest.def
│   │   │   │   ├── apitest.h
│   │   │   │   ├── apitest.rc
│   │   │   │   ├── dbgutil.c
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── instring.c
│   │   │   │   ├── instring.h
│   │   │   │   ├── instring.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── mapi.c
│   │   │   │   ├── sdk.mak
│   │   │   │   ├── sources
│   │   │   │   └── wabguid.c
│   │   │   ├── luieng.dll/
│   │   │   │   ├── luieng.h
│   │   │   │   └── resource.h
│   │   │   ├── mfcext/
│   │   │   │   ├── 1mfcext.rc
│   │   │   │   ├── icon1.ico
│   │   │   │   ├── mfcext.aps
│   │   │   │   ├── mfcext.clw
│   │   │   │   ├── mfcext.cpp
│   │   │   │   ├── mfcext.def
│   │   │   │   ├── mfcext.dsp
│   │   │   │   ├── mfcext.dsw
│   │   │   │   ├── mfcext.h
│   │   │   │   ├── mfcext.opt
│   │   │   │   ├── mfcext.plg
│   │   │   │   ├── mfcext.rc
│   │   │   │   ├── mfcext.rc2
│   │   │   │   ├── mfcext.reg
│   │   │   │   ├── propid.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── wabapp/
│   │   │   │   ├── res/
│   │   │   │   │   ├── wabapp.ico
│   │   │   │   │   └── wabapp.rc2
│   │   │   │   ├── _wabapp.h
│   │   │   │   ├── caldlg.cpp
│   │   │   │   ├── caldlg.h
│   │   │   │   ├── calendar.cpp
│   │   │   │   ├── calendar.h
│   │   │   │   ├── font.cpp
│   │   │   │   ├── font.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── wabapp.cpp
│   │   │   │   ├── wabapp.h
│   │   │   │   ├── wabapp.rc
│   │   │   │   ├── wabappdlg.cpp
│   │   │   │   ├── wabappdlg.h
│   │   │   │   ├── wabobject.cpp
│   │   │   │   ├── wabobject.h
│   │   │   │   ├── webbrwsr.cpp
│   │   │   │   └── webbrwsr.h
│   │   │   ├── wabext/
│   │   │   │   ├── icon1.ico
│   │   │   │   ├── resource.h
│   │   │   │   ├── script1.rc
│   │   │   │   ├── wabex.c
│   │   │   │   ├── wabex.def
│   │   │   │   └── wabext.reg
│   │   │   ├── wabtests/
│   │   │   │   ├── afxres.h
│   │   │   │   ├── afxres.rc
│   │   │   │   ├── bin.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mutil.cpp
│   │   │   │   ├── mutil.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── wabguid.c
│   │   │   │   ├── wabsub.cpp
│   │   │   │   ├── wabtest.cpp
│   │   │   │   ├── wabtest.h
│   │   │   │   ├── wabtest.rc
│   │   │   │   ├── wabtests.def
│   │   │   │   ├── wabtests.mak
│   │   │   │   └── winres.h
│   │   │   └── wabtool/
│   │   │       ├── res/
│   │   │       │   ├── wabtool.ico
│   │   │       │   └── wabtool.rc2
│   │   │       ├── dlgprop.cpp
│   │   │       ├── dlgprop.h
│   │   │       ├── readme.txt
│   │   │       ├── resource.h
│   │   │       ├── stdafx.cpp
│   │   │       ├── stdafx.h
│   │   │       ├── wabobject.cpp
│   │   │       ├── wabobject.h
│   │   │       ├── wabtool.cpp
│   │   │       ├── wabtool.dsp
│   │   │       ├── wabtool.h
│   │   │       ├── wabtool.ico
│   │   │       ├── wabtool.mak
│   │   │       ├── wabtool.rc
│   │   │       ├── wabtool.rc2
│   │   │       ├── wabtooldlg.cpp
│   │   │       └── wabtooldlg.h
│   │   ├── tools/
│   │   │   └── bin/
│   │   │       ├── chmode.exe
│   │   │       ├── ctags.exe
│   │   │       ├── exp.exe
│   │   │       ├── grep.exe
│   │   │       ├── mkdep.exe
│   │   │       ├── mv.exe
│   │   │       ├── rm.exe
│   │   │       └── walk.exe
│   │   ├── vcard/
│   │   │   └── versit/
│   │   │       └── 2.0/
│   │   │           ├── 4bt161~1.bmp
│   │   │           ├── 4bt162~1.bmp
│   │   │           ├── 4bt163~1.bmp
│   │   │           ├── 4bt321~1.bmp
│   │   │           ├── 4bt322~1.bmp
│   │   │           ├── 4bt323~1.bmp
│   │   │           ├── adaptec.gif
│   │   │           ├── alden.vcf
│   │   │           ├── amp.gif
│   │   │           ├── apple.gif
│   │   │           ├── att.gif
│   │   │           ├── bartlett.vcf
│   │   │           ├── bnf.txt
│   │   │           ├── callcntr.cpp
│   │   │           ├── callcntr.h
│   │   │           ├── canon.gif
│   │   │           ├── childfrm.cpp
│   │   │           ├── childfrm.h
│   │   │           ├── clist.cpp
│   │   │           ├── clist.h
│   │   │           ├── compaq.gif
│   │   │           ├── dawson.gif
│   │   │           ├── dawson.vcf
│   │   │           ├── default.gif
│   │   │           ├── filestf.cpp
│   │   │           ├── filestf.h
│   │   │           ├── gifread.cpp
│   │   │           ├── gifread.h
│   │   │           ├── hp.gif
│   │   │           ├── ibm.gif
│   │   │           ├── icons.ico
│   │   │           ├── itoolbar.bmp
│   │   │           ├── kaplan.gif
│   │   │           ├── knick.gif
│   │   │           ├── knick.vcf
│   │   │           ├── letuan.vcf
│   │   │           ├── lexmark.gif
│   │   │           ├── license.txt
│   │   │           ├── mainfrm.cpp
│   │   │           ├── mainfrm.h
│   │   │           ├── mime.h
│   │   │           ├── mime.y
│   │   │           ├── mime_out.yy
│   │   │           ├── mime_tab.cpp
│   │   │           ├── msft.gif
│   │   │           ├── msv.h
│   │   │           ├── msv.y
│   │   │           ├── msv_out.yy
│   │   │           ├── msv_tab.cpp
│   │   │           ├── natsemi.gif
│   │   │           ├── nec.gif
│   │   │           ├── ntscp3~1.bmp
│   │   │           ├── ntscp3~2.bmp
│   │   │           ├── ntscp3~3.bmp
│   │   │           ├── ntscp4~1.bmp
│   │   │           ├── ntscp4~2.bmp
│   │   │           ├── ntscp4~3.bmp
│   │   │           ├── panasoni.gif
│   │   │           ├── parse.h
│   │   │           ├── pronun_d.bmp
│   │   │           ├── pronun_u.bmp
│   │   │           ├── propemal.cpp
│   │   │           ├── propemal.h
│   │   │           ├── proplocb.cpp
│   │   │           ├── proplocb.h
│   │   │           ├── proplocx.cpp
│   │   │           ├── proplocx.h
│   │   │           ├── proptel.cpp
│   │   │           ├── proptel.h
│   │   │           ├── prp_comp.cpp
│   │   │           ├── prp_comp.h
│   │   │           ├── prp_pers.cpp
│   │   │           ├── prp_pers.h
│   │   │           ├── readme.txt
│   │   │           ├── ref.h
│   │   │           ├── resource.h
│   │   │           ├── rosen.gif
│   │   │           ├── rosen.vcf
│   │   │           ├── siemens.gif
│   │   │           ├── stdafx.cpp
│   │   │           ├── stdafx.h
│   │   │           ├── streeter.gif
│   │   │           ├── streeter.vcf
│   │   │           ├── streeter.wav
│   │   │           ├── template.vcf
│   │   │           ├── ti.gif
│   │   │           ├── toolbar.bmp
│   │   │           ├── toshiba.gif
│   │   │           ├── vc.aps
│   │   │           ├── vc.clw
│   │   │           ├── vc.cpp
│   │   │           ├── vc.def
│   │   │           ├── vc.dll
│   │   │           ├── vc.exe
│   │   │           ├── vc.h
│   │   │           ├── vc.ico
│   │   │           ├── vc.lib
│   │   │           ├── vc.mak
│   │   │           ├── vc.mdp
│   │   │           ├── vc.ncb
│   │   │           ├── vc.odl
│   │   │           ├── vc.rc
│   │   │           ├── vc.rc2
│   │   │           ├── vc.vcw
│   │   │           ├── vc.wsp
│   │   │           ├── vc32.clw
│   │   │           ├── vc32.def
│   │   │           ├── vc32.dll
│   │   │           ├── vc32.exp
│   │   │           ├── vc32.h
│   │   │           ├── vc32.lib
│   │   │           ├── vc32.mak
│   │   │           ├── vc32.mdp
│   │   │           ├── vc32.rc
│   │   │           ├── vc32.rc2
│   │   │           ├── vc48.gif
│   │   │           ├── vcard-20.doc
│   │   │           ├── vcard-20.rtf
│   │   │           ├── vcard.cpp
│   │   │           ├── vcard.gif
│   │   │           ├── vcard.h
│   │   │           ├── vcard.sbt
│   │   │           ├── vcclp48.gif
│   │   │           ├── vcdatsrc.cpp
│   │   │           ├── vcdatsrc.h
│   │   │           ├── vcdll.cpp
│   │   │           ├── vcdll.h
│   │   │           ├── vcdoc.cpp
│   │   │           ├── vcdoc.h
│   │   │           ├── vcdoc.ico
│   │   │           ├── vcenv.h
│   │   │           ├── vcicon.bmp
│   │   │           ├── vcir.cpp
│   │   │           ├── vcir.h
│   │   │           ├── vcsnd.bmp
│   │   │           ├── vcsnd48.gif
│   │   │           ├── vcview.cpp
│   │   │           ├── vcview.h
│   │   │           ├── vcviewer.cpp
│   │   │           ├── vcviewer.h
│   │   │           ├── vcwin.zip
│   │   │           ├── versit.gif
│   │   │           ├── viewprop.cpp
│   │   │           ├── wchar.cpp
│   │   │           ├── wchar.h
│   │   │           ├── widlewsk.vcf
│   │   │           └── widlewsk.wav
│   │   ├── wab32res/
│   │   │   ├── ui/
│   │   │   │   ├── _adrbook.ico
│   │   │   │   ├── _bsness.ico
│   │   │   │   ├── _cert.bmp
│   │   │   │   ├── _cert.ico
│   │   │   │   ├── _check.ico
│   │   │   │   ├── _contact.ico
│   │   │   │   ├── _group.ico
│   │   │   │   ├── _home.ico
│   │   │   │   ├── _ie.ico
│   │   │   │   ├── _notes.ico
│   │   │   │   ├── _org.ico
│   │   │   │   ├── _uncheck.ico
│   │   │   │   ├── _wabfind.avi
│   │   │   │   ├── bcolor.bmp
│   │   │   │   ├── bdef.bmp
│   │   │   │   ├── bdis.bmp
│   │   │   │   ├── bhot.bmp
│   │   │   │   ├── bitmap1.bmp
│   │   │   │   ├── bmp00001.bmp
│   │   │   │   ├── bmp00002.bmp
│   │   │   │   ├── bmp00012.bmp
│   │   │   │   ├── brhand.cur
│   │   │   │   ├── buttons.bmp
│   │   │   │   ├── certvld.bmp
│   │   │   │   ├── checks.bmp
│   │   │   │   ├── defemai2.bmp
│   │   │   │   ├── defemail.bmp
│   │   │   │   ├── family.ico
│   │   │   │   ├── find.ico
│   │   │   │   ├── folder.ico
│   │   │   │   ├── grpother.ico
│   │   │   │   ├── hand_pnt.cur
│   │   │   │   ├── htoolbr.bmp
│   │   │   │   ├── keys.ico
│   │   │   │   ├── netmtg.ico
│   │   │   │   ├── personal.ico
│   │   │   │   ├── syncop.bmp
│   │   │   │   ├── vcard.ico
│   │   │   │   ├── wabmig.ico
│   │   │   │   ├── wabprint.ico
│   │   │   │   ├── wabsync.ico
│   │   │   │   ├── wbdef16.bmp
│   │   │   │   ├── wbdefhi.bmp
│   │   │   │   ├── wbhot16.bmp
│   │   │   │   ├── wbhothi.bmp
│   │   │   │   └── wizard.bmp
│   │   │   ├── commonrc.h
│   │   │   ├── coolui.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── resrc1.h
│   │   │   ├── resrc2.h
│   │   │   ├── sources
│   │   │   ├── ui.rc
│   │   │   ├── wab32res.rc
│   │   │   └── wabres.rc
│   │   ├── wabapi/
│   │   │   ├── dead/
│   │   │   │   ├── btnbar.c
│   │   │   │   ├── coguid.c
│   │   │   │   ├── image.c
│   │   │   │   ├── oldstuff.c
│   │   │   │   ├── ui_cert.c
│   │   │   │   ├── ui_modfy.c
│   │   │   │   └── uidsprop.c
│   │   │   ├── lego/
│   │   │   │   ├── bbt1.bat
│   │   │   │   ├── bbt2.bat
│   │   │   │   └── splitsym.exe
│   │   │   ├── _abcont.h
│   │   │   ├── _abroot.h
│   │   │   ├── _apipch.h
│   │   │   ├── _contabl.h
│   │   │   ├── _distlst.h
│   │   │   ├── _dochost.h
│   │   │   ├── _entryid.h
│   │   │   ├── _errctx.h
│   │   │   ├── _glheap.h
│   │   │   ├── _huntype.h
│   │   │   ├── _iab.h
│   │   │   ├── _idrgdrp.h
│   │   │   ├── _imem.h
│   │   │   ├── _imemx.h
│   │   │   ├── _iprop.h
│   │   │   ├── _itable.h
│   │   │   ├── _layguid.h
│   │   │   ├── _ldapcnt.h
│   │   │   ├── _mailusr.h
│   │   │   ├── _mapiprv.h
│   │   │   ├── _mapiu.h
│   │   │   ├── _memcpy.h
│   │   │   ├── _notify.h
│   │   │   ├── _printex.h
│   │   │   ├── _profile.h
│   │   │   ├── _runt.h
│   │   │   ├── _vcard.h
│   │   │   ├── _wabapi.h
│   │   │   ├── _wabobj.h
│   │   │   ├── _wabtags.h
│   │   │   ├── _wrap.h
│   │   │   ├── abcont.c
│   │   │   ├── abroot.c
│   │   │   ├── advise.c
│   │   │   ├── ansiwrap.c
│   │   │   ├── ansiwrap.h
│   │   │   ├── btnbar.h
│   │   │   ├── certs.c
│   │   │   ├── certs.h
│   │   │   ├── cntxtmnu.c
│   │   │   ├── common.h
│   │   │   ├── contable.c
│   │   │   ├── debug.c
│   │   │   ├── demand.c
│   │   │   ├── demand.h
│   │   │   ├── depend.mk
│   │   │   ├── dial.c
│   │   │   ├── dial.h
│   │   │   ├── distlist.c
│   │   │   ├── dllload.c
│   │   │   ├── dochost.c
│   │   │   ├── entry.c
│   │   │   ├── entryid.c
│   │   │   ├── fonts.c
│   │   │   ├── fonts.h
│   │   │   ├── glheap.h
│   │   │   ├── gllocal.c
│   │   │   ├── globals.c
│   │   │   ├── globals.h
│   │   │   ├── hotsync.c
│   │   │   ├── hotsync.h
│   │   │   ├── iadrbook.c
│   │   │   ├── iadrbook.h
│   │   │   ├── idrgdrp.c
│   │   │   ├── image.h
│   │   │   ├── imem.c
│   │   │   ├── imemx.c
│   │   │   ├── initguid.c
│   │   │   ├── iprop.c
│   │   │   ├── iso8601.c
│   │   │   ├── iso8601.h
│   │   │   ├── itable.c
│   │   │   ├── ldapcont.c
│   │   │   ├── loalloc.c
│   │   │   ├── localeui.c
│   │   │   ├── mailuser.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mapidbg.c
│   │   │   ├── mapiperf.h
│   │   │   ├── mapiutil.c
│   │   │   ├── me.c
│   │   │   ├── memory.c
│   │   │   ├── mpsmisc.c
│   │   │   ├── mpswab.c
│   │   │   ├── mpswab.h
│   │   │   ├── msvalid.c
│   │   │   ├── mutil.c
│   │   │   ├── mutil.h
│   │   │   ├── nlstabs.c
│   │   │   ├── notify.c
│   │   │   ├── ntfy.c
│   │   │   ├── profiles.c
│   │   │   ├── proputil.c
│   │   │   ├── reg.src
│   │   │   ├── reg2.src
│   │   │   ├── rk.c
│   │   │   ├── runt.c
│   │   │   ├── scs.c
│   │   │   ├── selfreg.src
│   │   │   ├── sources
│   │   │   ├── strings.src
│   │   │   ├── strtype.c
│   │   │   ├── structs.h
│   │   │   ├── ui_abook.c
│   │   │   ├── ui_abort.c
│   │   │   ├── ui_addr.c
│   │   │   ├── ui_addr.h
│   │   │   ├── ui_cflct.c
│   │   │   ├── ui_cflct.h
│   │   │   ├── ui_clbar.c
│   │   │   ├── ui_clbar.h
│   │   │   ├── ui_detls.c
│   │   │   ├── ui_detls.h
│   │   │   ├── ui_dl.c
│   │   │   ├── ui_ext.c
│   │   │   ├── ui_pwd.c
│   │   │   ├── ui_pwd.h
│   │   │   ├── ui_reslv.c
│   │   │   ├── ui_reslv.h
│   │   │   ├── ui_srch.c
│   │   │   ├── uimisc.c
│   │   │   ├── uimisc.h
│   │   │   ├── unkobj.c
│   │   │   ├── unkobj.h
│   │   │   ├── useragnt.c
│   │   │   ├── useragnt.h
│   │   │   ├── valcopy.c
│   │   │   ├── validate.c
│   │   │   ├── vcard.c
│   │   │   ├── w9xwraps.h
│   │   │   ├── wab16.c
│   │   │   ├── wab16.def
│   │   │   ├── wab16.h
│   │   │   ├── wabapi.c
│   │   │   ├── wabapi.def
│   │   │   ├── wabapi.rc
│   │   │   ├── wabguid.c
│   │   │   ├── wabimprt.c
│   │   │   ├── wabprint.c
│   │   │   ├── wabprint.h
│   │   │   ├── wabspi.h
│   │   │   ├── wabval.h
│   │   │   └── wrap.c
│   │   ├── wabexe/
│   │   │   ├── certprop.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── vcard.ico
│   │   │   ├── wab.exe.manifest
│   │   │   ├── wabexe.c
│   │   │   ├── wabexe.def
│   │   │   ├── wabexe.h
│   │   │   └── wabexe.rc
│   │   ├── wabfind/
│   │   │   ├── common.c
│   │   │   ├── fnd.c
│   │   │   ├── fnd.h
│   │   │   ├── fndcf.c
│   │   │   ├── fndcm.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mem.c
│   │   │   ├── reg.src
│   │   │   ├── reg2.src
│   │   │   ├── resource.h
│   │   │   ├── selfreg.src
│   │   │   ├── sources
│   │   │   ├── wabfind.def
│   │   │   ├── wabfind.rc
│   │   │   └── wabfind.reg
│   │   ├── wabhelp/
│   │   │   ├── adcs_ids.h
│   │   │   ├── oe_msgr.chm
│   │   │   ├── wab.chm
│   │   │   ├── wab.cnt
│   │   │   └── wab.hlp
│   │   ├── common.inc
│   │   ├── dirs
│   │   └── wabdbg.ini
│   ├── athena.inc
│   ├── athenant.bat
│   ├── dirs
│   ├── m.bat
│   ├── makefil0
│   ├── mkdrop.bat
│   ├── ntplace.txt
│   ├── oediet.cmd
│   ├── prop.bat
│   ├── proprset.bat
│   └── w16dirs
├── passport/
│   ├── httpsess.cpp
│   ├── inetsess.cpp
│   ├── loadgif.cpp
│   ├── logon.cpp
│   ├── logon.h
│   ├── makefile
│   ├── passport.cpp
│   ├── passport.h
│   ├── ppdefs.h
│   ├── session.h
│   └── sources
├── published/
│   ├── dload/
│   │   ├── advpack.c
│   │   ├── imgutil.c
│   │   ├── inetcomm.c
│   │   ├── inetcorepch.h
│   │   ├── makefile
│   │   ├── mshtml.c
│   │   ├── sources
│   │   ├── urlmon.c
│   │   └── wininet.c
│   ├── inc/
│   │   ├── activaut.idl
│   │   ├── activdbg.idl
│   │   ├── activscp.idl
│   │   ├── ad1ex.idl
│   │   ├── advpub.h
│   │   ├── alphbase.txt
│   │   ├── autodiscovery.idl
│   │   ├── autodiscoveryid.h
│   │   ├── callback.idl
│   │   ├── capi.h
│   │   ├── cryptdlg.h
│   │   ├── dbgprop.idl
│   │   ├── dimm.idl
│   │   ├── dispex.idl
│   │   ├── dlmgridl.idl
│   │   ├── docobj.idl
│   │   ├── downloadmgr.idl
│   │   ├── dslisten.idl
│   │   ├── dtbase.cpp
│   │   ├── dtbase.h
│   │   ├── dwnnot.idl
│   │   ├── dxatlpb.h
│   │   ├── dxbounds.h
│   │   ├── dxclrhlp.h
│   │   ├── dxhelp3.cpp
│   │   ├── dxhelp3.h
│   │   ├── dxhelper.h
│   │   ├── dxsurfb.cpp
│   │   ├── dxsurfb.h
│   │   ├── dxtdbg.h
│   │   ├── dxterror.h
│   │   ├── dxtguid.c
│   │   ├── dxtmpl.h
│   │   ├── dxtmsft.idl
│   │   ├── dxtmsft.tlb
│   │   ├── dxtmsft3.idl
│   │   ├── dxtmsft3.tlb
│   │   ├── dxtpriv.w
│   │   ├── dxtrans.idl
│   │   ├── dxtransp.idl
│   │   ├── dxvector.w
│   │   ├── exdisp.idl
│   │   ├── exdispid.h
│   │   ├── gaunt.h
│   │   ├── hlguids.h
│   │   ├── hlinkez.h
│   │   ├── htiface.idl
│   │   ├── htiframe.idl
│   │   ├── htmlfilter.idl
│   │   ├── htprivwn.idl
│   │   ├── httprequest.idl
│   │   ├── httprequestid.h
│   │   ├── icwcfg.h
│   │   ├── idispids.h
│   │   ├── iedial.idl
│   │   ├── iehelpid.h
│   │   ├── iert.h
│   │   ├── ieverp.h
│   │   ├── iextag.idl
│   │   ├── iimgctx.h
│   │   ├── imgutil.idl
│   │   ├── imnact.idl
│   │   ├── imnxport.idl
│   │   ├── inc.mk
│   │   ├── inethelp.h
│   │   ├── inetreg.h
│   │   ├── inetsdk.idl
│   │   ├── inseng.h
│   │   ├── interned.idl
│   │   ├── jobexec.h
│   │   ├── lendian.hpp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── marqinfo.h
│   │   ├── mimedisp.h
│   │   ├── mimeedit.idl
│   │   ├── mimeinfo.idl
│   │   ├── mimeole.idl
│   │   ├── mshtmcid.h
│   │   ├── mshtmdbg.h
│   │   ├── mshtmdid.h
│   │   ├── mshtmhst.idl
│   │   ├── mshtml.idl
│   │   ├── mshtmlp.c
│   │   ├── mshtmlrc.h
│   │   ├── msiehost.h
│   │   ├── msnotify.idl
│   │   ├── msoav.h
│   │   ├── msoeapi.idl
│   │   ├── mstime.idl
│   │   ├── mstimeid.h
│   │   ├── msxml.idl
│   │   ├── msxmldid.h
│   │   ├── newimp.h
│   │   ├── notftn.idl
│   │   ├── nt4base.txt
│   │   ├── objsafe.idl
│   │   ├── ocmm.idl
│   │   ├── omscript.idl
│   │   ├── optary.idl
│   │   ├── perftags.h
│   │   ├── perhist.idl
│   │   ├── pkgguid.h
│   │   ├── pkgmgr.h
│   │   ├── platform.h
│   │   ├── prgsnk.idl
│   │   ├── propbag2.idl
│   │   ├── qmm.idl
│   │   ├── ratings.h
│   │   ├── ratingsp.idl
│   │   ├── recalc.idl
│   │   ├── rowpos.h
│   │   ├── safeocx.idl
│   │   ├── scrptids.h
│   │   ├── servprov.idl
│   │   ├── setarget.idl
│   │   ├── sources
│   │   ├── splthdr.pl
│   │   ├── splthdr.sed
│   │   ├── subsmgr.idl
│   │   ├── unaligned.hpp
│   │   ├── unixdef.h
│   │   ├── urlcache.w
│   │   ├── urlhist.idl
│   │   ├── urlmki.idl
│   │   ├── urlmon.idl
│   │   ├── urltrack.idl
│   │   ├── vervec.idl
│   │   ├── w95base.txt
│   │   ├── wab.h
│   │   ├── wabapi.h
│   │   ├── wabcode.h
│   │   ├── wabdefs.h
│   │   ├── wabiab.h
│   │   ├── wabmem.h
│   │   ├── wabnot.h
│   │   ├── wabtags.h
│   │   ├── wabutil.h
│   │   ├── webcheck.idl
│   │   ├── winhttp.w
│   │   ├── wininet.w
│   │   ├── xmldom.idl
│   │   ├── xmldomdid.h
│   │   ├── xmldso.idl
│   │   ├── xmldsodid.h
│   │   └── xmlparser.idl
│   ├── uuid/
│   │   ├── unix/
│   │   │   ├── clsid.h
│   │   │   ├── guids.h
│   │   │   └── obguid.h
│   │   ├── ieguids.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── sources
│   │   └── unixguids.cxx
│   └── dirs
├── setup/
│   ├── active/
│   │   ├── asctrls/
│   │   │   ├── asctrl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── asctrlex/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── asctrls/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── $window3.slk
│   │   │   ├── asctlpch.cpp
│   │   │   ├── asctlpch.h
│   │   │   ├── asctrls.cpp
│   │   │   ├── asctrls.def
│   │   │   ├── asctrls.odl
│   │   │   ├── asctrls.prf
│   │   │   ├── asctrls.rc
│   │   │   ├── asinsctl.cpp
│   │   │   ├── asinsctl.h
│   │   │   ├── cathelp.cpp
│   │   │   ├── dirs
│   │   │   ├── dispids.h
│   │   │   ├── drivecd.ico
│   │   │   ├── filecopy.avi
│   │   │   ├── icon1.ico
│   │   │   ├── iguids.cpp
│   │   │   ├── progdlg.cpp
│   │   │   ├── progdlg.h
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   ├── util2.h
│   │   │   └── utils2.cpp
│   │   ├── basectl/
│   │   │   ├── autoobj.cpp
│   │   │   ├── classf.cpp
│   │   │   ├── classf.h
│   │   │   ├── ctlembed.cpp
│   │   │   ├── ctlhelp.cpp
│   │   │   ├── ctlhelp.h
│   │   │   ├── ctlmisc.cpp
│   │   │   ├── ctlocx96.cpp
│   │   │   ├── ctlpch.cpp
│   │   │   ├── ctlpsst.cpp
│   │   │   ├── ctlview.cpp
│   │   │   ├── ctlwrap.cpp
│   │   │   ├── debug.cpp
│   │   │   ├── dwinvers.h
│   │   │   ├── extobj.cpp
│   │   │   ├── globals.cpp
│   │   │   ├── internet.cpp
│   │   │   ├── ipserver.cpp
│   │   │   ├── makefile
│   │   │   ├── proppage.cpp
│   │   │   ├── sources
│   │   │   ├── stdenum.cpp
│   │   │   ├── unknown.cpp
│   │   │   └── util.cpp
│   │   ├── cabs/
│   │   │   ├── $window3.slk
│   │   │   ├── actsetup.cdx
│   │   │   ├── actsetup.inx
│   │   │   ├── content.inf
│   │   │   ├── iesetup.hlp
│   │   │   ├── iesetup.ini
│   │   │   ├── iesetup.inx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── this.txt
│   │   ├── ie40/
│   │   │   ├── html/
│   │   │   │   ├── ieverdef.h
│   │   │   │   ├── related.htm
│   │   │   │   ├── start.wav
│   │   │   │   ├── tip.htm
│   │   │   │   └── tips.gif
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ie4uinit/
│   │   │   ├── convert.cpp
│   │   │   ├── convert.h
│   │   │   ├── ie4uinit.cpp
│   │   │   ├── ie4uinit.rc
│   │   │   ├── ie4uinit.rcv
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── path.cpp
│   │   │   ├── priv.h
│   │   │   ├── reg.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── utils.h
│   │   ├── iedetect/
│   │   │   ├── iedetect.cpp
│   │   │   ├── iedetect.def
│   │   │   ├── iedetect.h
│   │   │   ├── iedetect.rc
│   │   │   ├── iedetect.rcv
│   │   │   ├── ime.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.cpp
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── utils.cpp
│   │   ├── iernonce/
│   │   │   ├── iernonce.cpp
│   │   │   ├── iernonce.def
│   │   │   ├── iernonce.h
│   │   │   ├── iernonce.mak
│   │   │   ├── iernonce.rc
│   │   │   ├── iernonce.rcv
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── roexui.cpp
│   │   │   ├── setup.ico
│   │   │   ├── sources
│   │   │   └── utils.cpp
│   │   ├── iesetup/
│   │   │   ├── fixie.cpp
│   │   │   ├── fixie.h
│   │   │   ├── guids.cpp
│   │   │   ├── iesetup.def
│   │   │   ├── iesetup.h
│   │   │   ├── iesetup.rc
│   │   │   ├── iesetup.rcv
│   │   │   ├── inetcpl.ico
│   │   │   ├── iodver.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── pch.cpp
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── selfreg.inx
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── $window3.slk
│   │   │   ├── autoobj.h
│   │   │   ├── ctrlobj.h
│   │   │   ├── debug.h
│   │   │   ├── extobj.h
│   │   │   ├── globals.h
│   │   │   ├── internet.h
│   │   │   ├── ipserver.h
│   │   │   ├── localsrv.h
│   │   │   ├── myocidl.h
│   │   │   ├── proppage.h
│   │   │   ├── prsht.h
│   │   │   ├── stdenum.h
│   │   │   ├── strcoll.h
│   │   │   ├── unknown.h
│   │   │   ├── urlhlink.h
│   │   │   ├── util.h
│   │   │   └── vc41warn.h
│   │   ├── inseng/
│   │   │   ├── $window3.slk
│   │   │   ├── cifcomp.cpp
│   │   │   ├── cifcomp.h
│   │   │   ├── ciffile.cpp
│   │   │   ├── ciffile.h
│   │   │   ├── cifgroup.cpp
│   │   │   ├── cifgroup.h
│   │   │   ├── cifmode.cpp
│   │   │   ├── cifmode.h
│   │   │   ├── dialmon.cpp
│   │   │   ├── diskspac.cpp
│   │   │   ├── diskspac.h
│   │   │   ├── download.cpp
│   │   │   ├── download.h
│   │   │   ├── enum.cpp
│   │   │   ├── enum.h
│   │   │   ├── extract.cpp
│   │   │   ├── extract.h
│   │   │   ├── iguids.cpp
│   │   │   ├── insdown.cpp
│   │   │   ├── inseng.def
│   │   │   ├── inseng.prf
│   │   │   ├── inseng.rc
│   │   │   ├── insengmn.cpp
│   │   │   ├── insengmn.h
│   │   │   ├── insfact.cpp
│   │   │   ├── insfact.h
│   │   │   ├── insobj.h
│   │   │   ├── inspch.cpp
│   │   │   ├── inspch.h
│   │   │   ├── install.cpp
│   │   │   ├── install.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── selfreg.inx
│   │   │   ├── site.cpp
│   │   │   ├── site.h
│   │   │   ├── sitefact.cpp
│   │   │   ├── sitefact.h
│   │   │   ├── sitemgr.cpp
│   │   │   ├── sitemgr.h
│   │   │   ├── sources
│   │   │   ├── timetrak.cpp
│   │   │   ├── timetrak.h
│   │   │   ├── util2.h
│   │   │   └── utils2.cpp
│   │   ├── jobexec/
│   │   │   ├── $window3.slk
│   │   │   ├── arrow2.bmp
│   │   │   ├── check.bmp.org
│   │   │   ├── check2.bmp
│   │   │   ├── down2.bmp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── up2.bmp
│   │   │   └── x2.bmp
│   │   ├── ntmigrat/
│   │   │   ├── dllmain.cpp
│   │   │   ├── makefile
│   │   │   ├── migrate.cpp
│   │   │   ├── migrate.def
│   │   │   ├── migrate.h
│   │   │   ├── migrate.rc
│   │   │   ├── migrate.rcv
│   │   │   ├── migrate.txt
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── utils.cpp
│   │   │   └── utils.h
│   │   ├── actbase.txt
│   │   ├── active.inc
│   │   ├── dirs
│   │   └── makefile
│   ├── common/
│   │   ├── inc/
│   │   │   └── excppkg.h
│   │   └── lib/
│   │       └── excppkg.lib
│   ├── ie40/
│   │   ├── iedl/
│   │   │   ├── acme/
│   │   │   │   ├── alpha/
│   │   │   │   │   ├── debug/
│   │   │   │   │   │   ├── acmsetup.exe
│   │   │   │   │   │   ├── mssetup.dll
│   │   │   │   │   │   ├── setup.exe
│   │   │   │   │   │   ├── setup.ini
│   │   │   │   │   │   └── setup.tdf
│   │   │   │   │   └── ship/
│   │   │   │   │       ├── acmsetup.exe
│   │   │   │   │       ├── acmsetup.hlp
│   │   │   │   │       ├── mssetup.dll
│   │   │   │   │       ├── setup.exe
│   │   │   │   │       ├── setup.ini
│   │   │   │   │       └── setup.tdf
│   │   │   │   └── lib/
│   │   │   │       └── alpha/
│   │   │   │           └── mssetup.lib
│   │   │   ├── frost/
│   │   │   │   └── alpha/
│   │   │   │       ├── makefile
│   │   │   │       └── sources
│   │   │   ├── ie3actx/
│   │   │   │   └── alpha/
│   │   │   │       ├── urlmon.dll
│   │   │   │       ├── urlmon3.dll
│   │   │   │       ├── wininet.dll
│   │   │   │       └── wininet3.dll
│   │   │   ├── perl/
│   │   │   │   └── alpha/
│   │   │   │       ├── perl.exe
│   │   │   │       ├── perlglob.exe
│   │   │   │       └── rexx.exe
│   │   │   └── tools/
│   │   │       └── alpha/
│   │   │           ├── diamond.exe
│   │   │           ├── extract.nt
│   │   │           ├── header.txt
│   │   │           ├── inf.exe
│   │   │           ├── layout.exe
│   │   │           ├── perl.exe
│   │   │           ├── perl100.dll
│   │   │           └── perlglob.exe
│   │   ├── inf/
│   │   │   ├── embedded/
│   │   │   │   ├── advpack.sld
│   │   │   │   ├── comcat.sld
│   │   │   │   ├── ie6_group_policy_{b4bd1832-328c-4b52-ba68-82798b5c2432}.sld
│   │   │   │   ├── ie6_help_{f203e261-3cba-4b08-aec7-2f25f34f8d30}.sld
│   │   │   │   ├── internet_explorer_6_{a2941be0-c827-4acf-99b0-9070a9bc0329}.sld
│   │   │   │   ├── mapi32_{f917e8cf-8a4d-4bfa-81f7-9f6be02b1d15}.sld
│   │   │   │   ├── offlinebrowsing{1ee23e2a-426c-4b3e-830d-9c6d5dd79690}.sld
│   │   │   │   ├── outlookexpress_{64db22f2-89af-4578-a3db-979e451f55c3}.sld
│   │   │   │   ├── swflash.sld
│   │   │   │   ├── urlmon.sld
│   │   │   │   └── wininet.sld
│   │   │   ├── funfork/
│   │   │   │   ├── funfork.inf
│   │   │   │   └── funfork.sed
│   │   │   ├── mem/
│   │   │   │   ├── aacatsrc.txt
│   │   │   │   ├── crypto.inx
│   │   │   │   ├── iecatsrc.txt
│   │   │   │   ├── iedat16.inx
│   │   │   │   ├── iefiles.inx
│   │   │   │   ├── ieshell.inx
│   │   │   │   ├── mpcatsrc.txt
│   │   │   │   ├── mscatsrc.txt
│   │   │   │   ├── strings.inx
│   │   │   │   └── vbcatsrc.txt
│   │   │   ├── $window3.slk
│   │   │   ├── advauth.cdx
│   │   │   ├── advauth.inx
│   │   │   ├── aolsupp.cdx
│   │   │   ├── aolsupp.inx
│   │   │   ├── deliebak.inf
│   │   │   ├── emptycab.cdx
│   │   │   ├── fixie.inx
│   │   │   ├── gensetup.cdx
│   │   │   ├── gensetup.inx
│   │   │   ├── helpcont.cdx
│   │   │   ├── helpcont.inx
│   │   │   ├── homepage.inx
│   │   │   ├── ie.inx
│   │   │   ├── ie_extra.cdx
│   │   │   ├── ie_extra.inx
│   │   │   ├── ieclean.inx
│   │   │   ├── iedata.cdx
│   │   │   ├── iedata.inx
│   │   │   ├── iedataja.cdx
│   │   │   ├── iedataja.inf
│   │   │   ├── ieex.inx
│   │   │   ├── ieex.sed
│   │   │   ├── ieex2.sed
│   │   │   ├── ieexcep.inx
│   │   │   ├── ieexinst.inx
│   │   │   ├── ieexinst.sed
│   │   │   ├── iemil_1.sed
│   │   │   ├── iemil_2.sed
│   │   │   ├── iemil_3.sed
│   │   │   ├── iemil_4.sed
│   │   │   ├── iemillen.inx
│   │   │   ├── iereadme.inx
│   │   │   ├── iereadme.sed
│   │   │   ├── iereset.inf
│   │   │   ├── iereset.inx
│   │   │   ├── ieuinit.inx
│   │   │   ├── ieupdate.dax
│   │   │   ├── iew2k_1.sed
│   │   │   ├── iew2k_2.sed
│   │   │   ├── iew2k_3.sed
│   │   │   ├── iew2k_4.sed
│   │   │   ├── iew2kuni.inx
│   │   │   ├── makefile
│   │   │   ├── mobilepk.cdx
│   │   │   ├── mobilepk.inx
│   │   │   ├── msoe5pat.cdx
│   │   │   ├── msoe5pat.inx
│   │   │   ├── msxml.inf
│   │   │   ├── oeexcep.inx
│   │   │   ├── oeexcep.sed
│   │   │   ├── patbasef.inx
│   │   │   ├── patchcab.cdx
│   │   │   ├── patchsites.dax
│   │   │   ├── patsetup.cdx
│   │   │   ├── patsetup.inx
│   │   │   ├── removbak.inf
│   │   │   ├── rsaci.bak
│   │   │   ├── rsaci.inf
│   │   │   ├── rsaci.rax
│   │   │   ├── setupapi.inf
│   │   │   ├── sources
│   │   │   ├── unie5bak.inx
│   │   │   ├── vbscript.cdx
│   │   │   └── vbscript.inx
│   │   └── dirs
│   ├── ieak5/
│   │   ├── brandll/
│   │   │   ├── apply.cpp
│   │   │   ├── apply.h
│   │   │   ├── brand.cpp
│   │   │   ├── brand.def
│   │   │   ├── brand.h
│   │   │   ├── brand.rc
│   │   │   ├── brand.rcv
│   │   │   ├── brandad4.cpp
│   │   │   ├── brandaux.cpp
│   │   │   ├── brandchl.cpp
│   │   │   ├── brandcs.cpp
│   │   │   ├── brandfav.cpp
│   │   │   ├── brandfav.h
│   │   │   ├── cabver.h
│   │   │   ├── clear.cpp
│   │   │   ├── clear.h
│   │   │   ├── cmdline.cpp
│   │   │   ├── defines.h
│   │   │   ├── dllmap.cpp
│   │   │   ├── download.cpp
│   │   │   ├── exports.cpp
│   │   │   ├── exports.h
│   │   │   ├── favs.cpp
│   │   │   ├── favs.h
│   │   │   ├── globals.cpp
│   │   │   ├── globalsr.h
│   │   │   ├── globalsw.h
│   │   │   ├── makefile
│   │   │   ├── notes.doc
│   │   │   ├── precomp.h
│   │   │   ├── reghash.cpp
│   │   │   ├── reghash.h
│   │   │   ├── resource.h
│   │   │   ├── rsop.cpp
│   │   │   ├── rsop.h
│   │   │   ├── rsopadm.cpp
│   │   │   ├── rsopcs.cpp
│   │   │   ├── rsopsec.cpp
│   │   │   ├── sources
│   │   │   ├── utils.cpp
│   │   │   └── utils.h
│   │   ├── cd/
│   │   │   ├── autorun/
│   │   │   │   ├── res/
│   │   │   │   │   ├── 4bpp.bmp
│   │   │   │   │   ├── 8bpp.bmp
│   │   │   │   │   ├── blip.wav
│   │   │   │   │   ├── buttons.bmp
│   │   │   │   │   ├── elogo.ico
│   │   │   │   │   ├── install.wav
│   │   │   │   │   └── start.wav
│   │   │   │   ├── autorun.c
│   │   │   │   ├── autorun.h
│   │   │   │   ├── autorun.rc
│   │   │   │   ├── autorun.rcv
│   │   │   │   ├── helpers.c
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── closeie/
│   │   │   │   ├── closeie.c
│   │   │   │   ├── closeie.rc
│   │   │   │   ├── closeie.rcv
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── detect/
│   │   │   │   ├── detect.c
│   │   │   │   ├── detect.rc
│   │   │   │   ├── detect.rcv
│   │   │   │   ├── locale.ini
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── setup.ico
│   │   │   │   └── sources
│   │   │   ├── iecd/
│   │   │   │   ├── iecd.c
│   │   │   │   ├── iecd.rc
│   │   │   │   ├── iecd.rcv
│   │   │   │   ├── isk3.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── isk3ro/
│   │   │   │   ├── isk3ro.c
│   │   │   │   ├── isk3ro.rc
│   │   │   │   ├── isk3ro.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── iskrun/
│   │   │   │   ├── iskrun.c
│   │   │   │   ├── iskrun.rc
│   │   │   │   ├── iskrun.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── readme/
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.c
│   │   │   │   ├── readme.rc
│   │   │   │   ├── readme.rcv
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── runisp32/
│   │   │   │   ├── makefile
│   │   │   │   ├── runisp32.c
│   │   │   │   ├── runisp32.rc
│   │   │   │   ├── runisp32.rcv
│   │   │   │   └── sources
│   │   │   ├── setup/
│   │   │   │   ├── build.bat
│   │   │   │   ├── common.ver
│   │   │   │   ├── setme.bat
│   │   │   │   ├── setup.c
│   │   │   │   ├── setup.def
│   │   │   │   ├── setup.ico
│   │   │   │   ├── setup.mak
│   │   │   │   ├── setup.rc
│   │   │   │   ├── undome.bat
│   │   │   │   └── version.h
│   │   │   └── dirs
│   │   ├── cdinst/
│   │   │   ├── cdinst.cpp
│   │   │   ├── cdinst.h
│   │   │   ├── cdinst.rc
│   │   │   ├── cdinst.rcv
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── utils.cpp
│   │   ├── help/
│   │   │   ├── ieakhelp.chm
│   │   │   ├── ieakmmc.chm
│   │   │   ├── makefile
│   │   │   ├── popups.hlp
│   │   │   └── sources
│   │   ├── icwicofx/
│   │   │   ├── icwicofx.exe
│   │   │   ├── icwicofx.inf
│   │   │   └── icwicofx.sed
│   │   ├── ieakeng/
│   │   │   ├── adm.cpp
│   │   │   ├── adm.h
│   │   │   ├── btoolbar.cpp
│   │   │   ├── btoolbar.h
│   │   │   ├── channels.cpp
│   │   │   ├── channels.h
│   │   │   ├── connset.cpp
│   │   │   ├── convert.cpp
│   │   │   ├── desktop.cpp
│   │   │   ├── dlgprocs.cpp
│   │   │   ├── exports.h
│   │   │   ├── favsproc.cpp
│   │   │   ├── favsproc.h
│   │   │   ├── ieakeng.cpp
│   │   │   ├── ieakeng.def
│   │   │   ├── ieakeng.h
│   │   │   ├── ieakeng.rc
│   │   │   ├── ieakeng.rcv
│   │   │   ├── makefile
│   │   │   ├── mccphtt.cpp
│   │   │   ├── oe.cpp
│   │   │   ├── precomp.h
│   │   │   ├── programs.cpp
│   │   │   ├── resource.h
│   │   │   ├── seccerts.cpp
│   │   │   ├── seczones.cpp
│   │   │   ├── sources
│   │   │   ├── toolbar.cpp
│   │   │   ├── urls.cpp
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   └── version.cpp
│   │   ├── ieakfont/
│   │   │   ├── ieakfont.cpp
│   │   │   ├── ieakfont.ini
│   │   │   ├── ieakfont.rc
│   │   │   ├── ieakfont.rcv
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── ieakinst/
│   │   │   ├── ieakinst.cpp
│   │   │   ├── ieakinst.dsp
│   │   │   ├── ieakinst.dsw
│   │   │   ├── ieakinst.rc
│   │   │   ├── ieakinst.rcv
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── ieaksie/
│   │   │   ├── res/
│   │   │   │   ├── buttons.bmp
│   │   │   │   ├── congen.ico
│   │   │   │   ├── down.ico
│   │   │   │   ├── helpabt.ico
│   │   │   │   ├── hlpabt16.bmp
│   │   │   │   ├── hlpabt32.bmp
│   │   │   │   ├── keys.bmp
│   │   │   │   ├── lanncon.ico
│   │   │   │   ├── locks.bmp
│   │   │   │   ├── logo16.bmp
│   │   │   │   ├── logo32.bmp
│   │   │   │   ├── message.ico
│   │   │   │   ├── nottrust.ico
│   │   │   │   ├── rascon.ico
│   │   │   │   ├── trusted.ico
│   │   │   │   ├── up.ico
│   │   │   │   └── zone.ico
│   │   │   ├── about.cpp
│   │   │   ├── about.h
│   │   │   ├── adm.cpp
│   │   │   ├── animbmp.cpp
│   │   │   ├── btoolbar.cpp
│   │   │   ├── cabsign.cpp
│   │   │   ├── channels.cpp
│   │   │   ├── compdata.cpp
│   │   │   ├── compdata.h
│   │   │   ├── context.cpp
│   │   │   ├── cookie.h
│   │   │   ├── cs.cpp
│   │   │   ├── dataobj.cpp
│   │   │   ├── dataobj.h
│   │   │   ├── favs.cpp
│   │   │   ├── ieaksie.cpp
│   │   │   ├── ieaksie.def
│   │   │   ├── ieaksie.rc
│   │   │   ├── ieaksie.rcv
│   │   │   ├── layout.cpp
│   │   │   ├── layout.h
│   │   │   ├── logo.cpp
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── privacy.cpp
│   │   │   ├── programs.cpp
│   │   │   ├── resource.h
│   │   │   ├── rsop.cpp
│   │   │   ├── rsop.h
│   │   │   ├── rsoprat.cpp
│   │   │   ├── rsopsec.h
│   │   │   ├── secauth.cpp
│   │   │   ├── seczones.cpp
│   │   │   ├── snapin.cpp
│   │   │   ├── snapin.h
│   │   │   ├── sources
│   │   │   ├── title.cpp
│   │   │   ├── treeopt.cpp
│   │   │   ├── urls.cpp
│   │   │   ├── useragnt.cpp
│   │   │   ├── util.cpp
│   │   │   └── util.h
│   │   ├── ieakui/
│   │   │   ├── res/
│   │   │   │   ├── admclose.ico
│   │   │   │   ├── admopen.ico
│   │   │   │   ├── bitmap2.bmp
│   │   │   │   ├── blue.ico
│   │   │   │   ├── blue2.ico
│   │   │   │   ├── brhand.cur
│   │   │   │   ├── brown.ico
│   │   │   │   ├── brown2.ico
│   │   │   │   ├── category.ico
│   │   │   │   ├── chan.bmp
│   │   │   │   ├── check.bmp
│   │   │   │   ├── cmak.ico
│   │   │   │   ├── download.avi
│   │   │   │   ├── error.ico
│   │   │   │   ├── flag.bmp
│   │   │   │   ├── flagsm.bmp
│   │   │   │   ├── gears.avi
│   │   │   │   ├── greenn.ico
│   │   │   │   ├── legend.bmp
│   │   │   │   ├── legend2.bmp
│   │   │   │   ├── red.ico
│   │   │   │   ├── select.bmp
│   │   │   │   ├── unselect.bmp
│   │   │   │   ├── wizard.bmp
│   │   │   │   ├── x.bmp
│   │   │   │   └── yellow.ico
│   │   │   ├── common.h
│   │   │   ├── ieaksie.rc
│   │   │   ├── ieaksier.h
│   │   │   ├── ieakui.def
│   │   │   ├── ieakui.h
│   │   │   ├── ieakui.rc
│   │   │   ├── ieakui.rcv
│   │   │   ├── insdll.h
│   │   │   ├── insdll.rc
│   │   │   ├── insexe.h
│   │   │   ├── insexe.rc
│   │   │   ├── legacy.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── wizard.h
│   │   │   └── wizard.rc
│   │   ├── ieakutil/
│   │   │   ├── srca/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── srcw/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── crtfree.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── dlgctrl.cpp
│   │   │   ├── dload.cpp
│   │   │   ├── dload.h
│   │   │   ├── file.cpp
│   │   │   ├── ieakutil.h
│   │   │   ├── ieakutil.inc
│   │   │   ├── insio.cpp
│   │   │   ├── logitem.cpp
│   │   │   ├── logitem.h
│   │   │   ├── misc.cpp
│   │   │   ├── newcur.h
│   │   │   ├── path.cpp
│   │   │   ├── precomp.h
│   │   │   ├── ras.cpp
│   │   │   ├── rashelp.h
│   │   │   ├── reg.cpp
│   │   │   ├── regins.cpp
│   │   │   ├── regins.h
│   │   │   ├── str.cpp
│   │   │   ├── unicwrap.cpp
│   │   │   └── unicwrap.h
│   │   ├── ieinst/
│   │   │   ├── atl.inc
│   │   │   ├── dispids.h
│   │   │   ├── dlldatax.h
│   │   │   ├── ieinst.cpp
│   │   │   ├── ieinst.def
│   │   │   ├── ieinst.idl
│   │   │   ├── ieinst.rc
│   │   │   ├── ieinstallctrl.cpp
│   │   │   ├── ieinstallctrl.h
│   │   │   ├── ieinstallctrl.rgs
│   │   │   ├── ieinstps.def
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   └── winres.h
│   │   ├── inc/
│   │   │   ├── admparse.h
│   │   │   ├── all.h
│   │   │   ├── crypto.h
│   │   │   ├── extract.h
│   │   │   ├── iclientp.h
│   │   │   ├── ieakdl.h
│   │   │   ├── ieaksie.h
│   │   │   ├── iedkbrnd.h
│   │   │   ├── inetcfg.h
│   │   │   ├── intrawiz.h
│   │   │   ├── msgout.h
│   │   │   ├── ohareinc.h
│   │   │   ├── raserr.h
│   │   │   ├── ratings.h
│   │   │   ├── scomptr.h
│   │   │   ├── setup31.h
│   │   │   ├── test.h
│   │   │   ├── version.h
│   │   │   ├── vwin32.h
│   │   │   ├── warning.h
│   │   │   ├── winsav.h
│   │   │   ├── wintreg.h
│   │   │   └── wizard.h
│   │   ├── insedit/
│   │   │   ├── dll/
│   │   │   │   ├── adjustui.cpp
│   │   │   │   ├── autocnfg.cpp
│   │   │   │   ├── btoolbar.cpp
│   │   │   │   ├── customoe.cpp
│   │   │   │   ├── dlgprocs.cpp
│   │   │   │   ├── favsproc.cpp
│   │   │   │   ├── ie4chnl.cpp
│   │   │   │   ├── insdll.cpp
│   │   │   │   ├── insdll.h
│   │   │   │   ├── insdll.rc
│   │   │   │   ├── insedit.def
│   │   │   │   ├── insedit.dsp
│   │   │   │   ├── insedit.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   ├── programs.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── seccerts.cpp
│   │   │   │   ├── seczones.cpp
│   │   │   │   ├── sources
│   │   │   │   └── utils.h
│   │   │   ├── exe/
│   │   │   │   ├── admclose.ico
│   │   │   │   ├── admopen.ico
│   │   │   │   ├── custom.rcv
│   │   │   │   ├── insclose.ico
│   │   │   │   ├── insedit.cpp
│   │   │   │   ├── insedit.h
│   │   │   │   ├── insedit.ico
│   │   │   │   ├── insedit.rc
│   │   │   │   ├── insleaf.ico
│   │   │   │   ├── insopen.ico
│   │   │   │   ├── leafitem.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── policycl.ico
│   │   │   │   ├── policyop.ico
│   │   │   │   ├── profmgr.manifest
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── treeview.cpp
│   │   │   │   └── treeview.h
│   │   │   └── dirs
│   │   ├── keymaker/
│   │   │   ├── keymake.c
│   │   │   ├── keymake.rc
│   │   │   ├── kmmain.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── keyocx/
│   │   │   ├── atl.inc
│   │   │   ├── dispids.h
│   │   │   ├── dlldata.c
│   │   │   ├── dlldatax.h
│   │   │   ├── keyocx.cpp
│   │   │   ├── keyocx.def
│   │   │   ├── keyocx.h
│   │   │   ├── keyocx.idl
│   │   │   ├── keyocx.rc
│   │   │   ├── keyocx_i.c
│   │   │   ├── keyocx_p.c
│   │   │   ├── keyocxctrl.cpp
│   │   │   ├── keyocxctrl.h
│   │   │   ├── keyocxctrl.rgs
│   │   │   ├── keyocxps.def
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   └── winres.h
│   │   ├── ociw/
│   │   │   └── cdinst.ini
│   │   ├── other/
│   │   │   ├── alpha/
│   │   │   │   ├── cabarc.exe
│   │   │   │   ├── cabbench.exe
│   │   │   │   └── extrac16.exe
│   │   │   ├── x86/
│   │   │   │   ├── cabarc.exe
│   │   │   │   ├── cabbench.exe
│   │   │   │   └── extrac16.exe
│   │   │   ├── addreg.inf
│   │   │   ├── brndonly.cdf
│   │   │   ├── cdinst.inx
│   │   │   ├── channels.inf
│   │   │   ├── cmakinst.exe
│   │   │   ├── deffav.inf
│   │   │   ├── finstall.inf
│   │   │   ├── fixieico.inf
│   │   │   ├── folder.ddf
│   │   │   ├── fontinst.exe
│   │   │   ├── fontinst.inf
│   │   │   ├── ie4chnls.inf
│   │   │   ├── ie55urd.exe
│   │   │   ├── ie55urd.ipf
│   │   │   ├── ieak.htx
│   │   │   ├── ieak.inx
│   │   │   ├── ieak6.cdx
│   │   │   ├── ieak6.cif
│   │   │   ├── ieak6.inx
│   │   │   ├── ieak6cif.cdx
│   │   │   ├── ieak6opt.cdx
│   │   │   ├── ieakeula.txt
│   │   │   ├── ieakread.txt
│   │   │   ├── iesetup.iak
│   │   │   ├── iesetup.ini
│   │   │   ├── inetres.inf
│   │   │   ├── inst16.dll
│   │   │   ├── inst32.dll
│   │   │   ├── install.inx
│   │   │   ├── instmsiw.exe
│   │   │   ├── locale.ini
│   │   │   ├── locmap.inf
│   │   │   ├── makefile
│   │   │   ├── mms.cdf
│   │   │   ├── mmsinst.inf
│   │   │   ├── postinst.inf
│   │   │   ├── smsprep.exe
│   │   │   ├── sources
│   │   │   └── welc.exe
│   │   ├── parser/
│   │   │   ├── admparse.cpp
│   │   │   ├── admparse.def
│   │   │   ├── admparse.rc
│   │   │   ├── admparse.rcv
│   │   │   ├── admui.cpp
│   │   │   ├── controls.cpp
│   │   │   ├── controls.h
│   │   │   ├── machine.ico
│   │   │   ├── makefile
│   │   │   ├── parse.h
│   │   │   ├── resource.h
│   │   │   ├── rsop.cpp
│   │   │   ├── rsop.h
│   │   │   ├── sources
│   │   │   └── user.ico
│   │   ├── policies/
│   │   │   ├── samples/
│   │   │   │   └── ieak.adm
│   │   │   ├── axaa.adm
│   │   │   ├── inetcorp.adm
│   │   │   ├── inetres.adm
│   │   │   ├── inetset.adm
│   │   │   ├── makefile
│   │   │   ├── oe.adm
│   │   │   ├── shell.adm
│   │   │   ├── shell.old
│   │   │   ├── sources
│   │   │   ├── sp1shell.adm
│   │   │   ├── subs.adm
│   │   │   └── wmp.adm
│   │   ├── reskit/
│   │   │   ├── addons/
│   │   │   │   ├── html/
│   │   │   │   │   ├── addon2.htm
│   │   │   │   │   ├── head2.htm
│   │   │   │   │   ├── info.htm
│   │   │   │   │   └── main.htm
│   │   │   │   ├── cert2spc.exe
│   │   │   │   ├── chktrust.exe
│   │   │   │   ├── dumpcert.exe
│   │   │   │   ├── makecert.exe
│   │   │   │   ├── setreg.exe
│   │   │   │   ├── signcode.exe
│   │   │   │   └── signer.dll
│   │   │   ├── corp/
│   │   │   │   ├── asphelp.txt
│   │   │   │   ├── autocfg.asp
│   │   │   │   ├── ie_def.ins
│   │   │   │   ├── ie_mark.ins
│   │   │   │   ├── ie_prod.ins
│   │   │   │   ├── response.asp
│   │   │   │   ├── tour.cab
│   │   │   │   ├── tour.exe
│   │   │   │   ├── tour.inf
│   │   │   │   └── tour.sed
│   │   │   ├── graphics/
│   │   │   │   ├── samples/
│   │   │   │   │   ├── cd_auto/
│   │   │   │   │   │   ├── readme2.txt
│   │   │   │   │   │   ├── sampbtn.bmp
│   │   │   │   │   │   ├── sample.bmp
│   │   │   │   │   │   ├── sample.pal
│   │   │   │   │   │   └── template.bmp
│   │   │   │   │   ├── cpyr_art/
│   │   │   │   │   │   ├── g_ie4_m.eps
│   │   │   │   │   │   ├── g_ie4_p.eps
│   │   │   │   │   │   ├── g_ie4inc.bmp
│   │   │   │   │   │   ├── g_iein_b.art
│   │   │   │   │   │   ├── g_iein_b.fh5
│   │   │   │   │   │   ├── g_iein_c.art
│   │   │   │   │   │   ├── g_iein_c.fh5
│   │   │   │   │   │   ├── g_ieinbp.eps
│   │   │   │   │   │   ├── g_ieincp.eps
│   │   │   │   │   │   ├── ie_anim.gif
│   │   │   │   │   │   ├── ie_statc.gif
│   │   │   │   │   │   ├── logos.doc
│   │   │   │   │   │   └── logos.htm
│   │   │   │   │   ├── ie_logo/
│   │   │   │   │   │   ├── 22x22.bmp
│   │   │   │   │   │   ├── 22x22ani.bmp
│   │   │   │   │   │   ├── 26x26.bmp
│   │   │   │   │   │   ├── 26x26ani.bmp
│   │   │   │   │   │   ├── 38x38.bmp
│   │   │   │   │   │   ├── 38x38ani.bmp
│   │   │   │   │   │   └── palette.bmp
│   │   │   │   │   ├── anim22.bmp
│   │   │   │   │   ├── anim38.bmp
│   │   │   │   │   ├── cdbutton.bmp
│   │   │   │   │   ├── cdsplash.bmp
│   │   │   │   │   ├── icwleft.bmp
│   │   │   │   │   ├── icwtop.bmp
│   │   │   │   │   ├── ldap.bmp
│   │   │   │   │   ├── setuplft.bmp
│   │   │   │   │   ├── setuptop.bmp
│   │   │   │   │   ├── static22.bmp
│   │   │   │   │   ├── static38.bmp
│   │   │   │   │   └── toolbar.bmp
│   │   │   │   ├── tools/
│   │   │   │   │   ├── animate/
│   │   │   │   │   │   ├── animbmp.exe
│   │   │   │   │   │   └── makebmp.exe
│   │   │   │   │   └── bitedit/
│   │   │   │   │       ├── bitedit.exe
│   │   │   │   │       ├── bitedit.hlp
│   │   │   │   │       ├── medbits.mmh
│   │   │   │   │       ├── mediaman.dll
│   │   │   │   │       ├── medimp.mmh
│   │   │   │   │       ├── medmidi.mmh
│   │   │   │   │       ├── medwave.mmh
│   │   │   │   │       ├── paledit.exe
│   │   │   │   │       ├── paledit.hlp
│   │   │   │   │       ├── wincom.dll
│   │   │   │   │       └── wrkbench.dll
│   │   │   │   ├── cdauto.inf
│   │   │   │   ├── cdinfo.txt
│   │   │   │   ├── cdloc.ini
│   │   │   │   ├── cdsetup.exe
│   │   │   │   ├── cdstart.htm
│   │   │   │   ├── closeie.isk
│   │   │   │   ├── icw.isk
│   │   │   │   ├── isk3.ico
│   │   │   │   ├── isk3ro2.exe
│   │   │   │   └── isp.isk
│   │   │   ├── isp/
│   │   │   │   ├── netlogn/
│   │   │   │   │   ├── inetlogn.exe
│   │   │   │   │   ├── inetlogn.inf
│   │   │   │   │   ├── netlogon.exe
│   │   │   │   │   └── readme.doc
│   │   │   │   ├── server/
│   │   │   │   │   ├── icw/
│   │   │   │   │   │   ├── manyisp.htm
│   │   │   │   │   │   ├── reconfg1.asp
│   │   │   │   │   │   ├── reconfg1.pl
│   │   │   │   │   │   ├── reconfg2.asp
│   │   │   │   │   │   ├── reconfg2.pl
│   │   │   │   │   │   ├── reconfg3.asp
│   │   │   │   │   │   ├── reconfg3.pl
│   │   │   │   │   │   ├── reconfg4.asp
│   │   │   │   │   │   ├── reconfg4.pl
│   │   │   │   │   │   ├── signold.htm
│   │   │   │   │   │   ├── signold.isp
│   │   │   │   │   │   ├── signup01.asp
│   │   │   │   │   │   ├── signup01.pl
│   │   │   │   │   │   ├── signup02.asp
│   │   │   │   │   │   ├── signup02.pl
│   │   │   │   │   │   ├── signup03.asp
│   │   │   │   │   │   ├── signup03.pl
│   │   │   │   │   │   ├── signup04.asp
│   │   │   │   │   │   ├── signup04.pl
│   │   │   │   │   │   ├── signup05.asp
│   │   │   │   │   │   ├── signup05.pl
│   │   │   │   │   │   ├── signup06.asp
│   │   │   │   │   │   ├── signup06.pl
│   │   │   │   │   │   ├── signup07.asp
│   │   │   │   │   │   ├── signup07.pl
│   │   │   │   │   │   ├── signup08.asp
│   │   │   │   │   │   └── signup08.pl
│   │   │   │   │   └── kiosk/
│   │   │   │   │       ├── cancel.ins
│   │   │   │   │       ├── signup1.htm
│   │   │   │   │       └── signup1.isp
│   │   │   │   └── servless/
│   │   │   │       ├── advanced/
│   │   │   │       │   ├── 4567.ins
│   │   │   │       │   ├── 4568.ins
│   │   │   │       │   ├── 7890.ins
│   │   │   │       │   ├── 7891.ins
│   │   │   │       │   ├── area1.htm
│   │   │   │       │   ├── area2.htm
│   │   │   │       │   ├── areas.htm
│   │   │   │       │   ├── cancelad.ins
│   │   │   │       │   ├── cookie.js
│   │   │   │       │   ├── signupad.htm
│   │   │   │       │   └── signupad.isp
│   │   │   │       ├── basic/
│   │   │   │       │   ├── cancel2.ins
│   │   │   │       │   ├── sample.ins
│   │   │   │       │   ├── signup2.htm
│   │   │   │       │   └── signup2.isp
│   │   │   │       └── installx.exe
│   │   │   ├── filewiz.exe
│   │   │   ├── ieupdate.htm
│   │   │   ├── insref.xls
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── uncheck.inf
│   │   ├── sms/
│   │   │   └── iesetup.ipf
│   │   ├── update/
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── update.cpp
│   │   │   ├── update.rc
│   │   │   └── update.rcv
│   │   ├── wizard/
│   │   │   ├── res/
│   │   │   │   └── wizard.ico
│   │   │   ├── adjustui.cpp
│   │   │   ├── adjustui.h
│   │   │   ├── admwizpg.cpp
│   │   │   ├── autorun.cpp
│   │   │   ├── banner.bmp
│   │   │   ├── btoolbar.cpp
│   │   │   ├── buildie.cpp
│   │   │   ├── cabclass.cpp
│   │   │   ├── cabclass.h
│   │   │   ├── custmsgr.cpp
│   │   │   ├── customoe.cpp
│   │   │   ├── guids.cpp
│   │   │   ├── ie4chnl.cpp
│   │   │   ├── ie4comp.cpp
│   │   │   ├── ie4comp.h
│   │   │   ├── ie4desk.cpp
│   │   │   ├── ieaklite.h
│   │   │   ├── ieakwiz.dsp
│   │   │   ├── ieakwiz.dsw
│   │   │   ├── ieakwiz.manifest
│   │   │   ├── insengt.cpp
│   │   │   ├── insengt.h
│   │   │   ├── intrawiz.cpp
│   │   │   ├── keymake.cpp
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── programs.cpp
│   │   │   ├── resource.h
│   │   │   ├── security.cpp
│   │   │   ├── signup.cpp
│   │   │   ├── sources
│   │   │   ├── status.cpp
│   │   │   ├── update.cpp
│   │   │   ├── updates.cpp
│   │   │   ├── updates.h
│   │   │   ├── updates.ppt
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── wizard.cpp
│   │   │   ├── wizard.h
│   │   │   ├── wizard.rc
│   │   │   └── wizard.rcv
│   │   ├── common.inc
│   │   └── dirs
│   ├── ieproj/
│   │   ├── msinfo/
│   │   │   ├── filefind.cpp
│   │   │   ├── filefind.h
│   │   │   ├── iefiles5.inf
│   │   │   ├── ieinfo5.mof
│   │   │   ├── makefile
│   │   │   ├── msie.cpp
│   │   │   ├── msie.def
│   │   │   ├── msie.h
│   │   │   ├── msie.odl
│   │   │   ├── msie.rc
│   │   │   ├── msie.rcv
│   │   │   ├── msiectl.bmp
│   │   │   ├── msiectl.cpp
│   │   │   ├── msiectl.h
│   │   │   ├── msiedata.cpp
│   │   │   ├── msiedata.h
│   │   │   ├── msieppg.cpp
│   │   │   ├── msieppg.h
│   │   │   ├── msietemp.nfn
│   │   │   ├── msietemp.nfs
│   │   │   ├── msietemp.nft
│   │   │   ├── msietemp.rc
│   │   │   ├── regkeys.h
│   │   │   ├── resdefs.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   └── dirs
│   ├── iexpress/
│   │   ├── advpack/
│   │   │   ├── advpack.c
│   │   │   ├── advpack.def
│   │   │   ├── advpack.h
│   │   │   ├── advpack.rc
│   │   │   ├── advpack.rcv
│   │   │   ├── advpacnt.def
│   │   │   ├── cab_dll.h
│   │   │   ├── cpldebug.h
│   │   │   ├── crc32.c
│   │   │   ├── crc32.h
│   │   │   ├── execcab.c
│   │   │   ├── extract.c
│   │   │   ├── globals.c
│   │   │   ├── globals.h
│   │   │   ├── makefile
│   │   │   ├── mep.tmp
│   │   │   ├── mrcicode.c
│   │   │   ├── mrcicode.h
│   │   │   ├── ntapi.c
│   │   │   ├── ntapi.h
│   │   │   ├── reginst.c
│   │   │   ├── regsvrst.c
│   │   │   ├── resource.h
│   │   │   ├── sfp.c
│   │   │   ├── sfp.h
│   │   │   ├── sources
│   │   │   ├── uninstal.c
│   │   │   ├── uninstal.h
│   │   │   └── w95pub32.h
│   │   ├── advpext/
│   │   │   ├── advpext.cpp
│   │   │   ├── advpext.def
│   │   │   ├── advpext.h
│   │   │   ├── advpext.rc
│   │   │   ├── advpext.rcv
│   │   │   ├── crc32.h
│   │   │   ├── crctable.c
│   │   │   ├── download.cpp
│   │   │   ├── download.h
│   │   │   ├── makefile
│   │   │   ├── patchapi.h
│   │   │   ├── patchdownload.cpp
│   │   │   ├── patchdownload.h
│   │   │   ├── redblack.c
│   │   │   ├── redblack.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── util.cpp
│   │   │   └── util.h
│   │   ├── cabpack/
│   │   │   ├── $window3.slk
│   │   │   ├── base.h
│   │   │   ├── basedll.h
│   │   │   ├── basemsg.h
│   │   │   ├── basertl.h
│   │   │   ├── basevdm.h
│   │   │   ├── cabpack.bmp
│   │   │   ├── cabpack.c
│   │   │   ├── cabpack.def
│   │   │   ├── cabpack.h
│   │   │   ├── cabpack.ico
│   │   │   ├── cabpack.rc
│   │   │   ├── cabpack.rcv
│   │   │   ├── cpldebug.h
│   │   │   ├── makefile
│   │   │   ├── pagefcns.c
│   │   │   ├── pagefcns.h
│   │   │   ├── pch.c
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── updres.c
│   │   │   ├── updres.h
│   │   │   └── version.c
│   │   ├── common/
│   │   │   ├── cpldebug.h
│   │   │   └── res.h
│   │   ├── doc/
│   │   │   ├── advinf.doc
│   │   │   └── iexpsed.doc
│   │   ├── exescan/
│   │   │   ├── chksect.c
│   │   │   ├── chksect.h
│   │   │   ├── crc32.c
│   │   │   ├── crc32.h
│   │   │   ├── exescan.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── tools/
│   │   │   ├── bin/
│   │   │   │   └── x86/
│   │   │   │       ├── autodoc.exe
│   │   │   │       ├── autodoc.fmt
│   │   │   │       ├── diantz.exe
│   │   │   │       ├── makecab.exe
│   │   │   │       ├── mapsym.exe
│   │   │   │       ├── move.exe
│   │   │   │       ├── newline.exe
│   │   │   │       ├── w95inf16.dll
│   │   │   │       ├── w95inf16.sym
│   │   │   │       ├── w95inf32.dll
│   │   │   │       └── w95inf32.sym
│   │   │   ├── lib/
│   │   │   │   └── i386/
│   │   │   │       └── fdi.lib
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── updfile/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── updfile.c
│   │   │   ├── updfile.def
│   │   │   ├── updfile.h
│   │   │   ├── updfile.rc
│   │   │   ├── updfile.rcv
│   │   │   ├── updres.c
│   │   │   └── updres.h
│   │   ├── w95inf16/
│   │   │   ├── depend.mk
│   │   │   ├── libinit.asm
│   │   │   ├── makefile
│   │   │   ├── w95inf16.1
│   │   │   ├── w95inf16.2
│   │   │   ├── w95inf16.3
│   │   │   ├── w95inf16.4
│   │   │   ├── w95inf16.c
│   │   │   ├── w95inf16.def
│   │   │   ├── w95inf16.h
│   │   │   ├── w95inf16.rc
│   │   │   ├── w95inf16.rcv
│   │   │   ├── w95thk.asm
│   │   │   ├── w95thk.thk
│   │   │   └── wexthk.inc
│   │   ├── w95inf32/
│   │   │   ├── depend.mk
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── w95inf32.c
│   │   │   ├── w95inf32.def
│   │   │   ├── w95inf32.h
│   │   │   ├── w95inf32.rc
│   │   │   ├── w95inf32.rcv
│   │   │   ├── w95pub32.h
│   │   │   ├── w95thk.asm
│   │   │   ├── w95thk.inc
│   │   │   └── w95thk.thk
│   │   ├── wextract/
│   │   │   ├── cpldebug.h
│   │   │   ├── filecopy.avi
│   │   │   ├── global.h
│   │   │   ├── makefile
│   │   │   ├── pch.c
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── utils.c
│   │   │   ├── wextract.c
│   │   │   ├── wextract.def
│   │   │   ├── wextract.h
│   │   │   ├── wextract.ico
│   │   │   ├── wextract.rc
│   │   │   └── wextract.rcv
│   │   ├── collect.bat
│   │   ├── dirs
│   │   ├── makefile
│   │   └── sbase.txt
│   ├── sdslib/
│   │   ├── addpath.c
│   │   ├── atol.c
│   │   ├── checks.c
│   │   ├── crypto.c
│   │   ├── fileexst.c
│   │   ├── grpconv.c
│   │   ├── ie4func.c
│   │   ├── lfnpath.c
│   │   ├── makefile
│   │   ├── nexttok.c
│   │   ├── proxy.c
│   │   ├── regdel.c
│   │   ├── sdsutils.h
│   │   ├── sources
│   │   ├── space.c
│   │   ├── strchr.c
│   │   ├── strrchr.c
│   │   ├── strstr.c
│   │   ├── strstri.c
│   │   ├── strtoul.c
│   │   ├── ultoa.c
│   │   └── version.c
│   ├── dirs
│   └── makefile.def
├── urlmon/
│   ├── agent/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── advisor.cxx
│   │   ├── agent.cxx
│   │   ├── agent.hxx
│   │   ├── dirs
│   │   ├── precomp1.inc
│   │   ├── stdafx.cxx
│   │   └── stdafx.h
│   ├── astg/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── astg.hxx
│   │   ├── astghead.cxx
│   │   ├── asyncapi.cxx
│   │   ├── asyncapi.hxx
│   │   ├── asyncerr.hxx
│   │   ├── asyncver.h
│   │   ├── dirs
│   │   ├── filelkb.cxx
│   │   ├── filelkb.hxx
│   │   ├── filllkb.cxx
│   │   ├── filllkb.hxx
│   │   ├── sinklist.hxx
│   │   ├── sources.inc
│   │   ├── stgconn.cxx
│   │   ├── stgwrap.cxx
│   │   └── stgwrap.hxx
│   ├── compress/
│   │   ├── gzip/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── sources.inc
│   │   │   ├── api.c
│   │   │   ├── api_int.h
│   │   │   ├── common.h
│   │   │   ├── comndata.h
│   │   │   ├── comninit.c
│   │   │   ├── crc32.h
│   │   │   ├── defctxt.h
│   │   │   ├── defdata.h
│   │   │   ├── defgzip.h
│   │   │   ├── definit.c
│   │   │   ├── deflate.c
│   │   │   ├── deflate.def
│   │   │   ├── deflate.h
│   │   │   ├── defmisc.c
│   │   │   ├── defproto.h
│   │   │   ├── deftree.c
│   │   │   ├── dirs
│   │   │   ├── fastenc.h
│   │   │   ├── fasttbl.h
│   │   │   ├── fstdebug.c
│   │   │   ├── fstenc.c
│   │   │   ├── gentable.c
│   │   │   ├── gzip.c
│   │   │   ├── gzip.def
│   │   │   ├── infdata.h
│   │   │   ├── infdyna.c
│   │   │   ├── infgzip.h
│   │   │   ├── infinit.c
│   │   │   ├── infinput.c
│   │   │   ├── inflate.c
│   │   │   ├── inflate.h
│   │   │   ├── infmacro.h
│   │   │   ├── infproto.h
│   │   │   ├── infstatic.c
│   │   │   ├── inftree.c
│   │   │   ├── infuncmp.c
│   │   │   ├── maketbl.c
│   │   │   ├── maketbl.h
│   │   │   ├── optblock.c
│   │   │   ├── optdebug.c
│   │   │   ├── optenc.c
│   │   │   ├── optenc.h
│   │   │   ├── optfmtch.c
│   │   │   ├── output.c
│   │   │   ├── precomp1.inc
│   │   │   ├── static.h
│   │   │   ├── stdblock.c
│   │   │   ├── stddebug.c
│   │   │   ├── stdenc.c
│   │   │   ├── stdenc.h
│   │   │   └── types.h
│   │   └── dirs
│   ├── dll/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── urlmon.prf
│   │   ├── unix/
│   │   │   └── urlerrmsg.mc
│   │   ├── dirs
│   │   ├── dummy.cxx
│   │   ├── selfreg.inx
│   │   ├── sources.inc
│   │   ├── urlerr.mc
│   │   ├── urlmon.def
│   │   ├── urlmon.fmap
│   │   ├── urlmon.manifest
│   │   ├── urlmon.rc
│   │   └── urlmon.umap
│   ├── download/
│   │   ├── cdllogvw/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cdlids.h
│   │   │   ├── cdllogvw.c
│   │   │   ├── cdllogvw.rc
│   │   │   └── dirs
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── advpkp.h
│   │   ├── cdl.cxx
│   │   ├── cdl.h
│   │   ├── cdlapi.cxx
│   │   ├── cdlpch.h
│   │   ├── cdlstr.rc
│   │   ├── client.cxx
│   │   ├── clist.cxx
│   │   ├── csetup.cxx
│   │   ├── dbglog.cxx
│   │   ├── debmacro.h
│   │   ├── dirs
│   │   ├── dl.cxx
│   │   ├── duman.cxx
│   │   ├── extract.c
│   │   ├── fdi.h
│   │   ├── fdidll.c
│   │   ├── getlpath.cxx
│   │   ├── helpers.cxx
│   │   ├── helpers.hxx
│   │   ├── hooks.cxx
│   │   ├── isctrl.cxx
│   │   ├── jit.cxx
│   │   ├── jsetup.cxx
│   │   ├── langcode.cxx
│   │   ├── langcode.h
│   │   ├── logo3bsc.cxx
│   │   ├── logo3bsc.hxx
│   │   ├── packet.cxx
│   │   ├── packet.hxx
│   │   ├── pefile.h
│   │   ├── peldr.cxx
│   │   ├── softdist.cxx
│   │   ├── softdist.hxx
│   │   ├── strids.h
│   │   ├── unixfile.cxx
│   │   ├── unixfile.h
│   │   ├── verp.h
│   │   ├── webjit.cpp
│   │   ├── webjit.h
│   │   ├── webjitres.h
│   │   ├── wvt.cxx
│   │   └── wvtp.h
│   ├── eapp/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ccodeft.cxx
│   │   ├── ccodeft.hxx
│   │   ├── cdlbsc.cxx
│   │   ├── cdlbsc.hxx
│   │   ├── cdlprot.cxx
│   │   ├── cdlprot.hxx
│   │   ├── clshndlr.cxx
│   │   ├── clshndlr.hxx
│   │   ├── cmimeft.cxx
│   │   ├── cmimeft.hxx
│   │   ├── comp.hxx
│   │   ├── dirs
│   │   ├── eapp.hxx
│   │   ├── guids.c
│   │   ├── knownhnd.cxx
│   │   ├── mimehndl.cxx
│   │   ├── mimehndl.hxx
│   │   ├── multicst.cxx
│   │   ├── multicst.hxx
│   │   ├── notfsink.cxx
│   │   ├── notfsink.hxx
│   │   ├── nspohsrv.cxx
│   │   ├── nspohsrv.hxx
│   │   ├── plugdll.cxx
│   │   ├── plugprot.def
│   │   ├── plugprot.rc
│   │   ├── precomp1.inc
│   │   ├── protbase.cxx
│   │   ├── protbase.hxx
│   │   ├── resprot.cxx
│   │   ├── resprot.hxx
│   │   ├── selfreg.cxx
│   │   ├── selfreg.hxx
│   │   ├── urlcf.cxx
│   │   └── urlcf.hxx
│   ├── iapp/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cnet.cxx
│   │   ├── cnet.hxx
│   │   ├── cnethttp.cxx
│   │   ├── cnetsimp.cxx
│   │   ├── cnetstrm.cxx
│   │   ├── curl.cxx
│   │   ├── curl.hxx
│   │   ├── dirs
│   │   ├── mft.hxx
│   │   └── precomp1.inc
│   ├── idl/
│   │   ├── actx.idl
│   │   ├── hlinkidl.idl
│   │   ├── ifill.idl
│   │   ├── intfy.idl
│   │   ├── makefil0
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── makeidl.inc
│   │   ├── notftn.idl
│   │   ├── packge.idl
│   │   ├── servprov.idl
│   │   ├── sources
│   │   ├── urlmon.reg
│   │   ├── webchk.idl
│   │   └── wreg.idl
│   ├── inc/
│   │   ├── agent.h
│   │   ├── base.txt
│   │   ├── clist.hxx
│   │   ├── compress.h
│   │   ├── cookie.hxx
│   │   ├── courier.h
│   │   ├── crtsubst.h
│   │   ├── debug.h
│   │   ├── delaydll.h
│   │   ├── eapp.h
│   │   ├── error.hxx
│   │   ├── iapp.h
│   │   ├── inetdbg.h
│   │   ├── map_kv.h
│   │   ├── mluisupp.h
│   │   ├── mon.h
│   │   ├── notiftn.h
│   │   ├── oautdll.hxx
│   │   ├── sem.hxx
│   │   ├── sem32.hxx
│   │   ├── tls.h
│   │   ├── trans.h
│   │   ├── urlb.h
│   │   ├── urlint.h
│   │   ├── urlmon.hxx
│   │   ├── valid.h
│   │   ├── verurlmk.h
│   │   ├── wcheckcb.h
│   │   └── wregint.h
│   ├── jit/
│   │   ├── iejit.htx
│   │   ├── jitalert.gif
│   │   ├── makefile
│   │   └── sources
│   ├── lib/
│   │   └── i386/
│   │       ├── fdi.lib
│   │       └── lzdhtml.lib
│   ├── mon/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── authent.cxx
│   │   ├── authent.hxx
│   │   ├── casyncmk.cxx
│   │   ├── casyncmk.hxx
│   │   ├── clsid.hxx
│   │   ├── dirs
│   │   ├── enumfetc.cxx
│   │   ├── guids.c
│   │   ├── httpcls.cxx
│   │   ├── httpcls.hxx
│   │   ├── httpneg.cxx
│   │   ├── httpneg.hxx
│   │   ├── media.cxx
│   │   ├── mpxbsc.cxx
│   │   ├── mpxbsc.hxx
│   │   ├── precomp1.inc
│   │   ├── selfreg.cxx
│   │   ├── selfreg.hxx
│   │   ├── tls.cxx
│   │   ├── urlapi.cxx
│   │   ├── urlapi.hxx
│   │   ├── urlcf.cxx
│   │   ├── urlcf.hxx
│   │   ├── urldll.cxx
│   │   └── urlguids.c
│   ├── perf/
│   │   ├── condown/
│   │   │   ├── condown.cpp
│   │   │   ├── condown.rc
│   │   │   ├── makefile
│   │   │   ├── nuke.bat
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   └── oinetperf/
│   │       ├── daytona/
│   │       │   ├── makefile
│   │       │   └── sources
│   │       ├── dirs
│   │       ├── oinet.cxx
│   │       └── precomp1.inc
│   ├── proxy/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── call_as.cxx
│   │   ├── dirs
│   │   ├── dlldatax.c
│   │   ├── stdrpc.hxx
│   │   ├── transmit.cxx
│   │   └── transmit.h
│   ├── search/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── b4hook.cxx
│   │   ├── b4hook.def
│   │   ├── b4hook.hxx
│   │   ├── b4hook.rc
│   │   ├── dirs
│   │   ├── plugdll.cxx
│   │   ├── protbase.cxx
│   │   ├── protbase.hxx
│   │   ├── resprot.cxx
│   │   ├── resprot.hxx
│   │   ├── selfreg.cxx
│   │   ├── selfreg.hxx
│   │   ├── urlcf.cxx
│   │   ├── urlcf.hxx
│   │   └── urlmon.hxx
│   ├── stg/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── casynclb.cxx
│   │   ├── casynclb.hxx
│   │   ├── clockbyt.cxx
│   │   ├── clockbyt.hxx
│   │   ├── cstorage.cxx
│   │   ├── cstorage.hxx
│   │   ├── cstream.cxx
│   │   ├── cstream.hxx
│   │   ├── dirs
│   │   ├── filelb.cxx
│   │   ├── filelb.hxx
│   │   ├── memlb.cxx
│   │   ├── memlb.hxx
│   │   ├── precomp1.inc
│   │   ├── rostmdir.cxx
│   │   ├── rostmdir.hxx
│   │   ├── rostmfil.cxx
│   │   ├── rostmfil.hxx
│   │   ├── stgapi.cxx
│   │   └── stgapi.hxx
│   ├── trans/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── bindctx.cxx
│   │   ├── bindctx.hxx
│   │   ├── callback.cxx
│   │   ├── callback.hxx
│   │   ├── cbinding.cxx
│   │   ├── cbinding.hxx
│   │   ├── cdldelg.cxx
│   │   ├── cdldelg.hxx
│   │   ├── cdlinfo.cxx
│   │   ├── cdlinfo.hxx
│   │   ├── cnetstrm.cxx
│   │   ├── datasnif.cxx
│   │   ├── datasnif.hxx
│   │   ├── dirs
│   │   ├── ibsc.cxx
│   │   ├── modallp.cxx
│   │   ├── oinet.cxx
│   │   ├── oinet.hxx
│   │   ├── precomp1.inc
│   │   ├── prothndl.cxx
│   │   ├── prothndl.hxx
│   │   ├── protmgr.cxx
│   │   ├── protocol.h
│   │   ├── transact.cxx
│   │   ├── transact.hxx
│   │   ├── transapi.cxx
│   │   ├── transdat.cxx
│   │   ├── transmgr.cxx
│   │   ├── urlmarsh.cxx
│   │   ├── urlmk.hxx
│   │   └── urlmon.cxx
│   ├── urlhlink/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── urlhlink.prf
│   │   ├── dirs
│   │   ├── hlinkez.cxx
│   │   ├── idispids.h
│   │   ├── memcmp.c
│   │   ├── memcpy.c
│   │   ├── sdll.hxx
│   │   ├── sources.inc
│   │   ├── urlhlink.def
│   │   ├── urlhlink.h
│   │   ├── urlhlink.rc
│   │   └── urlostrm.cxx
│   ├── urltrack/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── trkapia.cxx
│   │   ├── trkapiw.cxx
│   │   ├── urltrack.def
│   │   ├── urltrk.h
│   │   └── util.cxx
│   ├── utils/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── afxcoll.h
│   │   ├── afxplex_.h
│   │   ├── afxtempl.h
│   │   ├── assert.cxx
│   │   ├── assert2.cxx
│   │   ├── assert3.cxx
│   │   ├── bindutil.cxx
│   │   ├── ccompapi.cxx
│   │   ├── coletime.cxx
│   │   ├── coletime.hxx
│   │   ├── coll.cxx
│   │   ├── coll.hxx
│   │   ├── collinl.hxx
│   │   ├── ctime.hxx
│   │   ├── ctime.inl
│   │   ├── cvar.cxx
│   │   ├── cvar.hxx
│   │   ├── debug.h
│   │   ├── dirs
│   │   ├── dprintf.c
│   │   ├── dprintf.h
│   │   ├── eqguid.cxx
│   │   ├── inetdbg.cxx
│   │   ├── output.c
│   │   ├── printf.c
│   │   ├── printf.h
│   │   ├── proto.h
│   │   ├── registry.cxx
│   │   ├── registry.h
│   │   ├── rprintf.cxx
│   │   ├── rprintf.h
│   │   ├── sprintf.c
│   │   ├── stdafx.h
│   │   ├── strcore.cxx
│   │   ├── timecore.cxx
│   │   ├── transhlp.cxx
│   │   ├── valid.cxx
│   │   ├── valid.h
│   │   ├── w4io.h
│   │   ├── wreg.cxx
│   │   ├── wreg.hxx
│   │   └── wsprintf.c
│   ├── uuid/
│   │   ├── guids.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── wcheckcb/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── factory.cxx
│   │   ├── status.cxx
│   │   ├── status.h
│   │   └── wcheckcb.cxx
│   ├── zones/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── afxres.h
│   │   ├── dirs
│   │   ├── regzone.cxx
│   │   ├── regzone.h
│   │   ├── resource.h
│   │   ├── secmgr.cxx
│   │   ├── secmgr.h
│   │   ├── secure_!.ico
│   │   ├── secure_i.ico
│   │   ├── secure_q.ico
│   │   ├── urlenum.cxx
│   │   ├── urlenum.h
│   │   ├── zonemgr.cxx
│   │   ├── zonemgr.h
│   │   ├── zonepch.h
│   │   ├── zones.rc
│   │   ├── zoneutil.cxx
│   │   └── zoneutil.h
│   ├── daytona.inc
│   ├── dirs
│   └── nuke.bat
├── webcontrols/
│   └── src/
│       ├── debug/
│       │   ├── images/
│       │   │   ├── _collap.gif
│       │   │   ├── _empty.gif
│       │   │   ├── _expand.gif
│       │   │   └── _object.gif
│       │   ├── dombrwsr.htm
│       │   ├── readme.txt
│       │   ├── treeview.htc
│       │   └── wcdebug.js
│       ├── delta/
│       │   ├── delta.js
│       │   ├── deltaie5.js
│       │   └── grocertogoie5.aspx
│       ├── drt/
│       │   ├── samples/
│       │   │   ├── tbardynamic.htm
│       │   │   ├── tbarwidth.htm
│       │   │   └── template.htm
│       │   ├── drt.htm
│       │   ├── drt.xml
│       │   └── drtutil.js
│       ├── formatbar/
│       │   ├── form-bullist.gif
│       │   ├── form-copy.gif
│       │   ├── form-cut.gif
│       │   ├── form-deindent.gif
│       │   ├── form-fgcolor.gif
│       │   ├── form-inindent.gif
│       │   ├── form-justify_center.gif
│       │   ├── form-justify_left.gif
│       │   ├── form-justify_right.gif
│       │   ├── form-numlist.gif
│       │   ├── form-paste.gif
│       │   ├── formatbar.htc
│       │   ├── formatbar.rc
│       │   ├── hyperlink.gif
│       │   └── insertimg.gif
│       ├── netmethd/
│       │   └── webserv.htc
│       ├── tbar/
│       │   ├── images/
│       │   │   ├── tool-calendar.gif
│       │   │   ├── tool-dayview.gif
│       │   │   ├── tool-forward.gif
│       │   │   ├── tool-mail.gif
│       │   │   ├── tool-reply.gif
│       │   │   ├── tool-reply_all.gif
│       │   │   └── water.jpg
│       │   ├── client.htm
│       │   ├── readme.txt
│       │   ├── toolbar.cs
│       │   └── toolbar.htc
│       ├── toolbar/
│       │   ├── readme.txt
│       │   ├── tbbutton.htc
│       │   ├── tbmenu.htc
│       │   ├── tbselect.htc
│       │   ├── toolbar.css
│       │   ├── toolbar.htc
│       │   └── toolbar.rc
│       ├── treeview/
│       │   ├── make.bat
│       │   ├── treeview.aspx
│       │   ├── treeview.cs
│       │   ├── treeview.htc
│       │   └── treeview.htm
│       └── webedit/
│           ├── webedit.htc
│           └── webedit.rc
├── winhttp/
│   ├── proxycfg/
│   │   ├── makefile
│   │   ├── proxycfg.cxx
│   │   ├── proxycfg.rc
│   │   └── sources
│   ├── test/
│   │   ├── httpasync.cxx
│   │   ├── httpauth.cxx
│   │   ├── httpcert.cxx
│   │   ├── httprequest.cxx
│   │   ├── httpsimple.cxx
│   │   ├── makefile
│   │   └── sources
│   ├── tools/
│   │   ├── spork/
│   │   │   ├── exe/
│   │   │   │   ├── dbgout.ico
│   │   │   │   ├── debug.ico
│   │   │   │   ├── entry.cxx
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── profile.ico
│   │   │   │   ├── script.ico
│   │   │   │   ├── sources
│   │   │   │   ├── spork.ico
│   │   │   │   └── spork.rc
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── scrrun.idl
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── common.h
│   │   │   │   ├── dispids.h
│   │   │   │   ├── hashtable.h
│   │   │   │   ├── log.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.cxx
│   │   │   │   ├── resources.h
│   │   │   │   ├── scrobj.h
│   │   │   │   ├── sources
│   │   │   │   ├── spork.h
│   │   │   │   └── utils.h
│   │   │   ├── sporklets/
│   │   │   │   ├── testlog/
│   │   │   │   │   ├── dll/
│   │   │   │   │   │   ├── dllentry.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── selfreg.inf
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── testlog.def
│   │   │   │   │   │   └── testlog.rc
│   │   │   │   │   ├── idl/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── testlog.idl
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── common.h
│   │   │   │   │   │   ├── dispids.h
│   │   │   │   │   │   ├── istatus.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── pch.cxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── testlog.h
│   │   │   │   │   │   └── utils.h
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── classfactory.cxx
│   │   │   │   │   │   ├── itestlog.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── testlog.cxx
│   │   │   │   │   │   └── utils.cxx
│   │   │   │   │   ├── binplace.txt
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── testlog.inc
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── src/
│   │   │   │   ├── common/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── registry.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── utils.cxx
│   │   │   │   ├── log/
│   │   │   │   │   ├── log.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── scrobj/
│   │   │   │   │   ├── iactivescriptsite.cxx
│   │   │   │   │   ├── iactivescriptsitedebug.cxx
│   │   │   │   │   ├── iscriptruntime.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── scrobj.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── thread.cxx
│   │   │   │   ├── spobj/
│   │   │   │   │   ├── debugpage.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── multilistview.cxx
│   │   │   │   │   ├── profpage.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spork.cxx
│   │   │   │   │   └── ui.cxx
│   │   │   │   └── dirs
│   │   │   ├── binplace.txt
│   │   │   ├── dirs
│   │   │   ├── makefile
│   │   │   └── spork.inc
│   │   ├── stress/
│   │   │   ├── res/
│   │   │   │   ├── resource.aps
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── script1.aps
│   │   │   │   └── winhttptst.ico
│   │   │   ├── stressadmin/
│   │   │   │   ├── stressadmin.txt
│   │   │   │   ├── stressadmin.zip
│   │   │   │   └── stressadmindb.zip
│   │   │   ├── stressapps/
│   │   │   │   ├── asynchttppost-winhttpquerydataavailable/
│   │   │   │   │   ├── asynchttppost-winhttpquerydataavailable.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── asynchttpspost-basicserver_ntlmproxy_sc/
│   │   │   │   │   ├── asynchttpspost-basicserver_ntlmproxy_sc.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── asyncwebcrawler/
│   │   │   │   │   ├── crawler.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stresstesttemplate.cpp
│   │   │   │   │   └── utils.cpp
│   │   │   │   ├── core/
│   │   │   │   │   ├── stressmain.cpp
│   │   │   │   │   └── stressmain.h
│   │   │   │   ├── sync-http-get-random/
│   │   │   │   │   ├── obj/
│   │   │   │   │   │   └── _objects.mac
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stresstesttemplate.cpp
│   │   │   │   ├── template/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stresstesttemplate.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── makefile
│   │   │   │   └── stressapps.inc
│   │   │   ├── stressscheduler/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── dbghelp.h
│   │   │   │   │   └── debugger.h
│   │   │   │   ├── lib/
│   │   │   │   │   ├── dbghelp.lib
│   │   │   │   │   └── debugger.lib
│   │   │   │   ├── res/
│   │   │   │   │   ├── resource.aps
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── script1.aps
│   │   │   │   │   └── winhttptst.ico
│   │   │   │   └── src/
│   │   │   │       ├── memstats.cpp
│   │   │   │       ├── memstats.h
│   │   │   │       ├── networktools.cpp
│   │   │   │       ├── networktools.h
│   │   │   │       ├── servercommands.cpp
│   │   │   │       ├── servercommands.h
│   │   │   │       ├── stressinstance.cpp
│   │   │   │       ├── stressinstance.h
│   │   │   │       ├── winhttpstressscheduler.cpp
│   │   │   │       └── winhttpstressscheduler.h
│   │   │   ├── dirs
│   │   │   ├── makefile
│   │   │   ├── memstats.cpp
│   │   │   ├── memstats.h
│   │   │   ├── networktools.cpp
│   │   │   ├── networktools.h
│   │   │   ├── servercommands.cpp
│   │   │   ├── servercommands.h
│   │   │   ├── stressinstance.cpp
│   │   │   ├── stressinstance.h
│   │   │   ├── winhttpstressscheduler.cpp
│   │   │   └── winhttpstressscheduler.h
│   │   ├── stressexe/
│   │   │   ├── authsecureproxystress/
│   │   │   │   └── authsecureproxystress.cpp
│   │   │   └── stresstesttemplate/
│   │   │       └── stressmain.cpp
│   │   ├── w3spoof/
│   │   │   ├── common/
│   │   │   │   ├── debug.cxx
│   │   │   │   ├── int_guids.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mem.cxx
│   │   │   │   ├── registry.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── stores.cxx
│   │   │   │   └── utils.cxx
│   │   │   ├── exe/
│   │   │   │   ├── entry.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── w3spoof.idl
│   │   │   ├── inc/
│   │   │   │   ├── common.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── dispids.h
│   │   │   │   ├── hashtable.h
│   │   │   │   ├── int_ifaces.h
│   │   │   │   ├── linklist.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mem.h
│   │   │   │   ├── om.h
│   │   │   │   ├── pch.cxx
│   │   │   │   ├── registry.h
│   │   │   │   ├── resources.h
│   │   │   │   ├── sources
│   │   │   │   ├── stores.h
│   │   │   │   ├── utils.h
│   │   │   │   ├── w3sobj.h
│   │   │   │   └── w3srt.h
│   │   │   ├── om/
│   │   │   │   ├── entity/
│   │   │   │   │   ├── dispatch.cxx
│   │   │   │   │   ├── entity.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── methods.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── headers/
│   │   │   │   │   ├── dispatch.cxx
│   │   │   │   │   ├── headers.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── methods.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── request/
│   │   │   │   │   ├── dispatch.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── methods.cxx
│   │   │   │   │   ├── request.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── response/
│   │   │   │   │   ├── dispatch.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── methods.cxx
│   │   │   │   │   ├── response.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── session/
│   │   │   │   │   ├── dispatch.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── methods.cxx
│   │   │   │   │   ├── scriptsite.cxx
│   │   │   │   │   ├── session.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── socket/
│   │   │   │   │   ├── dispatch.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── methods.cxx
│   │   │   │   │   ├── socket.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── url/
│   │   │   │   │   ├── dispatch.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── methods.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── url.cxx
│   │   │   │   ├── w3srt/
│   │   │   │   │   ├── file.cxx
│   │   │   │   │   ├── guids.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── propertybag.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── w3srtobj.cxx
│   │   │   │   ├── dirs
│   │   │   │   └── om.inc
│   │   │   ├── res/
│   │   │   │   ├── makefile
│   │   │   │   ├── selfreg.inf
│   │   │   │   ├── sources
│   │   │   │   ├── w3spoof.ico
│   │   │   │   └── w3spoof.rc
│   │   │   ├── w3scon/
│   │   │   │   ├── proxy/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── w3sconprxy.def
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── w3scon.cxx
│   │   │   │   ├── w3scon.h
│   │   │   │   ├── w3scon.inc
│   │   │   │   ├── w3scon.rc
│   │   │   │   ├── w3sconidl.idl
│   │   │   │   ├── w3spoof.ico
│   │   │   │   └── wndproc.cxx
│   │   │   ├── w3sobj/
│   │   │   │   ├── dispatch.cxx
│   │   │   │   ├── factory.cxx
│   │   │   │   ├── ioctx.cxx
│   │   │   │   ├── ithreadpool.cxx
│   │   │   │   ├── iunknown.cxx
│   │   │   │   ├── iw3spoof.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── methods.cxx
│   │   │   │   ├── sources
│   │   │   │   └── w3sobj.cxx
│   │   │   ├── w3sproxy/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── w3sproxy.def
│   │   │   ├── binplace.txt
│   │   │   ├── dirs
│   │   │   ├── makefile
│   │   │   └── w3spoof.inc
│   │   └── whttptst/
│   │       ├── dll/
│   │       │   ├── dllentry.cxx
│   │       │   ├── makefile
│   │       │   ├── selfreg.inf
│   │       │   ├── sources
│   │       │   ├── whttptst.def
│   │       │   └── whttptst.rc
│   │       ├── idl/
│   │       │   ├── makefile
│   │       │   ├── sources
│   │       │   └── whttptst.idl
│   │       ├── inc/
│   │       │   ├── common.h
│   │       │   ├── debug.h
│   │       │   ├── dispids.h
│   │       │   ├── hashtable.h
│   │       │   ├── makefile
│   │       │   ├── mem.h
│   │       │   ├── pch.cxx
│   │       │   ├── registry.h
│   │       │   ├── resources.h
│   │       │   ├── sources
│   │       │   └── utils.h
│   │       ├── script/
│   │       │   ├── test.js
│   │       │   └── whttptst_include.h
│   │       ├── src/
│   │       │   ├── urlcmp/
│   │       │   │   ├── dispatch.cxx
│   │       │   │   ├── makefile
│   │       │   │   ├── methods.cxx
│   │       │   │   ├── sources
│   │       │   │   └── urlcmp.cxx
│   │       │   ├── utils/
│   │       │   │   ├── debug.cxx
│   │       │   │   ├── makefile
│   │       │   │   ├── mem.cxx
│   │       │   │   ├── registry.cxx
│   │       │   │   ├── sources
│   │       │   │   ├── type.cxx
│   │       │   │   └── utils.cxx
│   │       │   ├── whterror/
│   │       │   │   ├── dispatch.cxx
│   │       │   │   ├── makefile
│   │       │   │   ├── methods.cxx
│   │       │   │   ├── sources
│   │       │   │   └── whterror.cxx
│   │       │   ├── winhttptest/
│   │       │   │   ├── classfactory.cxx
│   │       │   │   ├── dispatch.cxx
│   │       │   │   ├── helpers.cxx
│   │       │   │   ├── makefile
│   │       │   │   ├── methods.cxx
│   │       │   │   ├── sources
│   │       │   │   └── winhttptest.cxx
│   │       │   └── dirs
│   │       ├── dirs
│   │       ├── makefile
│   │       └── whttptst.inc
│   ├── v5/
│   │   ├── api/
│   │   │   ├── certcach.cxx
│   │   │   ├── cliauth.cxx
│   │   │   ├── creds.cxx
│   │   │   ├── globals.cxx
│   │   │   ├── inetapia.cxx
│   │   │   ├── inetapiu.cxx
│   │   │   ├── inetapiw.cxx
│   │   │   ├── makefile
│   │   │   ├── options.cxx
│   │   │   ├── parseurl.cxx
│   │   │   ├── proxreg.cxx
│   │   │   ├── registry.cxx
│   │   │   ├── sendapi.cxx
│   │   │   ├── sources
│   │   │   └── thrdinfo.cxx
│   │   ├── auth/
│   │   │   ├── auth.h
│   │   │   ├── basic.cxx
│   │   │   ├── digest.cxx
│   │   │   ├── htuu.c
│   │   │   ├── htuu.h
│   │   │   ├── makefile
│   │   │   ├── passport.cxx
│   │   │   ├── plug.cxx
│   │   │   ├── sources
│   │   │   ├── splugin.cxx
│   │   │   ├── sspi.cxx
│   │   │   ├── sspspm.cxx
│   │   │   ├── sspspm.h
│   │   │   ├── uudec.c
│   │   │   └── winctxt.h
│   │   ├── common/
│   │   │   ├── buffer.cxx
│   │   │   ├── caddrlst.cxx
│   │   │   ├── fsm.cxx
│   │   │   ├── handle.cxx
│   │   │   ├── icasync.cxx
│   │   │   ├── icsocket.cxx
│   │   │   ├── icstring.cxx
│   │   │   ├── ierrui.hxx
│   │   │   ├── iwinsock.cxx
│   │   │   ├── makefile
│   │   │   ├── parsers.cxx
│   │   │   ├── priolist.cxx
│   │   │   ├── rescache.cxx
│   │   │   ├── reslock.cxx
│   │   │   ├── secinit.cxx
│   │   │   ├── serialst.cxx
│   │   │   ├── servinfo.cxx
│   │   │   ├── sources
│   │   │   ├── ssocket.cxx
│   │   │   └── util.cxx
│   │   ├── debug/
│   │   │   ├── dbghandle.cxx
│   │   │   ├── debugmem.cxx
│   │   │   ├── exceptn.cxx
│   │   │   ├── inetdbg.cxx
│   │   │   ├── makefile
│   │   │   ├── memalloc.cxx
│   │   │   ├── perfdiag.cxx
│   │   │   ├── rprintf.cxx
│   │   │   ├── rprintf.h
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── dllentry.cxx
│   │   │   ├── inetmsg.mc
│   │   │   ├── inetmsg.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── selfreg.inx
│   │   │   ├── sources
│   │   │   ├── winhttp.rc
│   │   │   └── winhttp5.def
│   │   ├── handles/
│   │   │   ├── autoprox.cxx
│   │   │   ├── connect.cxx
│   │   │   ├── hinet.cxx
│   │   │   ├── http.cxx
│   │   │   ├── hutil.cxx
│   │   │   ├── makefile
│   │   │   ├── proxysup.cxx
│   │   │   └── sources
│   │   ├── http/
│   │   │   ├── add.cxx
│   │   │   ├── chunkflt.cxx
│   │   │   ├── cookie.cxx
│   │   │   ├── cookiejar.h
│   │   │   ├── hdrbuf.cxx
│   │   │   ├── hdrparse.cxx
│   │   │   ├── headers.cxx
│   │   │   ├── headers.h
│   │   │   ├── hhead.cxx
│   │   │   ├── httpp.h
│   │   │   ├── httptime.cxx
│   │   │   ├── httptime.h
│   │   │   ├── makeconn.cxx
│   │   │   ├── makefile
│   │   │   ├── open.cxx
│   │   │   ├── proc.h
│   │   │   ├── query.cxx
│   │   │   ├── read.cxx
│   │   │   ├── redirect.cxx
│   │   │   ├── request.cxx
│   │   │   ├── response.cxx
│   │   │   ├── send.cxx
│   │   │   ├── sendreq.cxx
│   │   │   ├── socket.cxx
│   │   │   ├── sources
│   │   │   └── write.cxx
│   │   ├── httpcache/
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── testhttpcache.cxx
│   │   │   ├── cachehndl.cxx
│   │   │   ├── cachehndl.hxx
│   │   │   ├── cachelogic.cxx
│   │   │   ├── cachelogic.hxx
│   │   │   ├── cacheread.cxx
│   │   │   ├── cachewrite.cxx
│   │   │   ├── httpcache.cxx
│   │   │   ├── internalapi.cxx
│   │   │   ├── internalapi.hxx
│   │   │   ├── makefile
│   │   │   ├── partial.cxx
│   │   │   └── sources
│   │   ├── idl/
│   │   │   ├── httprequest.idl
│   │   │   ├── httprequestid.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ihttprequest/
│   │   │   ├── httprequest.cxx
│   │   │   ├── httprequest.hxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── ansi.h
│   │   │   ├── autoprox.hxx
│   │   │   ├── backup
│   │   │   ├── bgtask.hxx
│   │   │   ├── buffer.hxx
│   │   │   ├── caddrlst.hxx
│   │   │   ├── certcach.hxx
│   │   │   ├── chunkflt.hxx
│   │   │   ├── cliauth.hxx
│   │   │   ├── connect.hxx
│   │   │   ├── constant.h
│   │   │   ├── cookie.h
│   │   │   ├── crtsubst.h
│   │   │   ├── debugmem.h
│   │   │   ├── defaults.h
│   │   │   ├── dummy.cxx
│   │   │   ├── fsm.hxx
│   │   │   ├── globals.h
│   │   │   ├── handle.h
│   │   │   ├── hbase.hxx
│   │   │   ├── hdrbuf.hxx
│   │   │   ├── hdrparse.hxx
│   │   │   ├── hdrstr.hxx
│   │   │   ├── hinet.hxx
│   │   │   ├── hndlobj.hxx
│   │   │   ├── http.hxx
│   │   │   ├── icasync.hxx
│   │   │   ├── icsocket.hxx
│   │   │   ├── icstring.hxx
│   │   │   ├── inetchar.h
│   │   │   ├── inetdbg.h
│   │   │   ├── inethttp.h
│   │   │   ├── inetp.h
│   │   │   ├── inetsspi.h
│   │   │   ├── iwinsock.h
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mpacket.hxx
│   │   │   ├── msxmlmem.h
│   │   │   ├── parsers.h
│   │   │   ├── parseurl.h
│   │   │   ├── passport.h
│   │   │   ├── perfdiag.hxx
│   │   │   ├── priolist.hxx
│   │   │   ├── private.h
│   │   │   ├── proxreg.h
│   │   │   ├── proxysup.hxx
│   │   │   ├── registry.h
│   │   │   ├── rescache.h
│   │   │   ├── resinfo.h
│   │   │   ├── reslock.hxx
│   │   │   ├── secinit.h
│   │   │   ├── serialst.h
│   │   │   ├── servinfo.hxx
│   │   │   ├── sources
│   │   │   ├── splugin.hxx
│   │   │   ├── spluginx.hxx
│   │   │   ├── ssocket.hxx
│   │   │   ├── syncobj.hxx
│   │   │   ├── thrdinfo.h
│   │   │   ├── tstr.h
│   │   │   ├── util.h
│   │   │   ├── winhttp.w
│   │   │   ├── wininetd.h
│   │   │   ├── wininetp.h
│   │   │   └── xpltfrm.h
│   │   ├── lib/
│   │   │   ├── inetmsg.mc
│   │   │   ├── inetmsg.rc
│   │   │   ├── libentry.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── winhttp.rc
│   │   ├── passport/
│   │   │   ├── httpsess.cpp
│   │   │   ├── inetsess.cpp
│   │   │   ├── loadgif.cpp
│   │   │   ├── logon.cpp
│   │   │   ├── logon.h
│   │   │   ├── makefile
│   │   │   ├── passport.cpp
│   │   │   ├── ppdefs.h
│   │   │   ├── session.h
│   │   │   └── sources
│   │   ├── rockall/
│   │   │   ├── heap/
│   │   │   │   ├── bucket.cpp
│   │   │   │   ├── bucket.hpp
│   │   │   │   ├── bucketlist.hpp
│   │   │   │   ├── cache.cpp
│   │   │   │   ├── cache.hpp
│   │   │   │   ├── connections.cpp
│   │   │   │   ├── connections.hpp
│   │   │   │   ├── find.cpp
│   │   │   │   ├── find.hpp
│   │   │   │   ├── findlist.hpp
│   │   │   │   ├── heap.cpp
│   │   │   │   ├── heap.hpp
│   │   │   │   ├── heappch.cpp
│   │   │   │   ├── heappch.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── newpage.cpp
│   │   │   │   ├── newpage.hpp
│   │   │   │   ├── newpagelist.hpp
│   │   │   │   ├── page.cpp
│   │   │   │   ├── page.hpp
│   │   │   │   └── sources
│   │   │   ├── interface/
│   │   │   │   ├── blendedheap.cpp
│   │   │   │   ├── blendedheap.hpp
│   │   │   │   ├── debugheap.cpp
│   │   │   │   ├── debugheap.hpp
│   │   │   │   ├── defaultheap.cpp
│   │   │   │   ├── defaultheap.hpp
│   │   │   │   ├── fastheap.cpp
│   │   │   │   ├── fastheap.hpp
│   │   │   │   ├── interfacepch.cpp
│   │   │   │   ├── interfacepch.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── posixheap.hpp
│   │   │   │   ├── rockall.cpp
│   │   │   │   ├── rockall.hpp
│   │   │   │   ├── smallheap.cpp
│   │   │   │   ├── smallheap.hpp
│   │   │   │   ├── smpheap.cpp
│   │   │   │   ├── smpheap.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── windowsheap.cpp
│   │   │   │   ├── windowsheap.hpp
│   │   │   │   ├── zoneheap.cpp
│   │   │   │   └── zoneheap.hpp
│   │   │   ├── library/
│   │   │   │   ├── align.hpp
│   │   │   │   ├── assembly.hpp
│   │   │   │   ├── autolock.hpp
│   │   │   │   ├── barrier.cpp
│   │   │   │   ├── barrier.hpp
│   │   │   │   ├── common.cpp
│   │   │   │   ├── common.hpp
│   │   │   │   ├── delay.hpp
│   │   │   │   ├── environment.cpp
│   │   │   │   ├── environment.hpp
│   │   │   │   ├── features.hpp
│   │   │   │   ├── global.cpp
│   │   │   │   ├── global.hpp
│   │   │   │   ├── hash.hpp
│   │   │   │   ├── librarypch.cpp
│   │   │   │   ├── librarypch.hpp
│   │   │   │   ├── list.cpp
│   │   │   │   ├── list.hpp
│   │   │   │   ├── lock.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── map.hpp
│   │   │   │   ├── new.hpp
│   │   │   │   ├── pool.hpp
│   │   │   │   ├── prefetch.cpp
│   │   │   │   ├── prefetch.hpp
│   │   │   │   ├── queue.hpp
│   │   │   │   ├── sharelock.cpp
│   │   │   │   ├── sharelock.hpp
│   │   │   │   ├── slist.cpp
│   │   │   │   ├── slist.hpp
│   │   │   │   ├── smpool.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── spinlock.cpp
│   │   │   │   ├── spinlock.hpp
│   │   │   │   ├── stack.hpp
│   │   │   │   ├── standard.hpp
│   │   │   │   ├── string.cpp
│   │   │   │   ├── string.hpp
│   │   │   │   ├── system.hpp
│   │   │   │   ├── thread.cpp
│   │   │   │   ├── thread.hpp
│   │   │   │   ├── ticket.hpp
│   │   │   │   ├── tls.hpp
│   │   │   │   ├── unique.hpp
│   │   │   │   └── vector.hpp
│   │   │   └── dirs
│   │   ├── urlcache/
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── testurlcache.cxx
│   │   │   ├── cachapia.cxx
│   │   │   ├── cachapiw.cxx
│   │   │   ├── cache.hxx
│   │   │   ├── cacheapi.cxx
│   │   │   ├── cachecfg.cxx
│   │   │   ├── cachedef.h
│   │   │   ├── cachglob.cxx
│   │   │   ├── cachglob.h
│   │   │   ├── conlist.cxx
│   │   │   ├── conlist.hxx
│   │   │   ├── conmgr.cxx
│   │   │   ├── conmgr.hxx
│   │   │   ├── contain.cxx
│   │   │   ├── contain.hxx
│   │   │   ├── cookies.cxx
│   │   │   ├── cookies.hxx
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── downsize.cxx
│   │   │   ├── filemap.cxx
│   │   │   ├── filemap.hxx
│   │   │   ├── filemgr.cxx
│   │   │   ├── filemgr.hxx
│   │   │   ├── flock.cxx
│   │   │   ├── flock.hxx
│   │   │   ├── gnumakefile
│   │   │   ├── group.cxx
│   │   │   ├── group.hxx
│   │   │   ├── hashutil.cxx
│   │   │   ├── hashutil.hxx
│   │   │   ├── hndlmgr.cxx
│   │   │   ├── hndlmgr.hxx
│   │   │   ├── ids.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oldnames.h
│   │   │   ├── proto.h
│   │   │   ├── reg.cxx
│   │   │   ├── reg.hxx
│   │   │   ├── sources
│   │   │   ├── unxcache.cxx
│   │   │   ├── urlcache.cxx
│   │   │   ├── urlcache.h
│   │   │   ├── util.cxx
│   │   │   └── util.hxx
│   │   ├── dirs
│   │   ├── makefile
│   │   └── wininet.inc
│   ├── v5.1/
│   │   ├── api/
│   │   │   ├── autodial.cxx
│   │   │   ├── autoprox.cxx
│   │   │   ├── certcach.cxx
│   │   │   ├── cliauth.cxx
│   │   │   ├── creds.cxx
│   │   │   ├── globals.cxx
│   │   │   ├── inetapia.cxx
│   │   │   ├── inetapiu.cxx
│   │   │   ├── inetapiw.cxx
│   │   │   ├── makefile
│   │   │   ├── options.cxx
│   │   │   ├── parseurl.cxx
│   │   │   ├── proxreg.cxx
│   │   │   ├── rashelp.cxx
│   │   │   ├── registry.cxx
│   │   │   ├── sendapi.cxx
│   │   │   ├── sources
│   │   │   └── thrdinfo.cxx
│   │   ├── auth/
│   │   │   ├── auth.h
│   │   │   ├── basic.cxx
│   │   │   ├── digest.cxx
│   │   │   ├── htuu.c
│   │   │   ├── htuu.h
│   │   │   ├── makefile
│   │   │   ├── passport.cxx
│   │   │   ├── plug.cxx
│   │   │   ├── sources
│   │   │   ├── splugin.cxx
│   │   │   ├── sspi.cxx
│   │   │   ├── sspspm.cxx
│   │   │   ├── sspspm.h
│   │   │   ├── uudec.c
│   │   │   └── winctxt.h
│   │   ├── autoproxy/
│   │   │   ├── apdetect.cxx
│   │   │   ├── apiappl.h
│   │   │   ├── aproxp.h
│   │   │   ├── cscpsite.cpp
│   │   │   ├── debug.h
│   │   │   ├── dhcp.h
│   │   │   ├── dhcpcli.h
│   │   │   ├── dhcpdef.h
│   │   │   ├── dhcplib.h
│   │   │   ├── dhcploc.h
│   │   │   ├── dhcppro.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── gmacros.h
│   │   │   ├── ipconfig.cxx
│   │   │   ├── ipconfig.hxx
│   │   │   ├── ipinfo.h
│   │   │   ├── jsproxy.cpp
│   │   │   ├── jsproxy.h
│   │   │   ├── llinfo.h
│   │   │   ├── makefile
│   │   │   ├── nameser.h
│   │   │   ├── ntddtcp.h
│   │   │   ├── optchg.h
│   │   │   ├── options.h
│   │   │   ├── optreg.cxx
│   │   │   ├── optreg.h
│   │   │   ├── protocol.cxx
│   │   │   ├── regexp.cpp
│   │   │   ├── regexp.h
│   │   │   ├── sockreg.cxx
│   │   │   ├── sockreg.h
│   │   │   ├── sources
│   │   │   ├── stack.h
│   │   │   ├── tdiinfo.h
│   │   │   ├── tdistat.h
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── vdhcpapi.h
│   │   │   └── wscntl.h
│   │   ├── common/
│   │   │   ├── buffer.cxx
│   │   │   ├── caddrlst.cxx
│   │   │   ├── dlole.cxx
│   │   │   ├── fsm.cxx
│   │   │   ├── handle.cxx
│   │   │   ├── icasync.cxx
│   │   │   ├── icsocket.cxx
│   │   │   ├── icstring.cxx
│   │   │   ├── ierrui.hxx
│   │   │   ├── iwinsock.cxx
│   │   │   ├── makefile
│   │   │   ├── multilang.cxx
│   │   │   ├── parsers.cxx
│   │   │   ├── priolist.cxx
│   │   │   ├── rescache.cxx
│   │   │   ├── reslock.cxx
│   │   │   ├── secinit.cxx
│   │   │   ├── serialst.cxx
│   │   │   ├── servinfo.cxx
│   │   │   ├── sources
│   │   │   ├── ssocket.cxx
│   │   │   ├── tracer.cxx
│   │   │   └── util.cxx
│   │   ├── compdef/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── winhttp.htm
│   │   │   └── winhttp.sld
│   │   ├── debug/
│   │   │   ├── dbghandle.cxx
│   │   │   ├── debugmem.cxx
│   │   │   ├── inetdbg.cxx
│   │   │   ├── makefile
│   │   │   ├── memalloc.cxx
│   │   │   ├── perfdiag.cxx
│   │   │   ├── rprintf.cxx
│   │   │   ├── rprintf.h
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── dllentry.cxx
│   │   │   ├── inetmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── selfreg.inx
│   │   │   ├── sources
│   │   │   ├── winhttp.def
│   │   │   └── winhttp.rc
│   │   ├── handles/
│   │   │   ├── autoprox.cxx
│   │   │   ├── connect.cxx
│   │   │   ├── hinet.cxx
│   │   │   ├── http.cxx
│   │   │   ├── hutil.cxx
│   │   │   ├── makefile
│   │   │   ├── proxysup.cxx
│   │   │   └── sources
│   │   ├── http/
│   │   │   ├── add.cxx
│   │   │   ├── chunkflt.cxx
│   │   │   ├── cookie.cxx
│   │   │   ├── cookiejar.h
│   │   │   ├── hdrbuf.cxx
│   │   │   ├── hdrparse.cxx
│   │   │   ├── headers.cxx
│   │   │   ├── headers.h
│   │   │   ├── hhead.cxx
│   │   │   ├── httpp.h
│   │   │   ├── httptime.cxx
│   │   │   ├── httptime.h
│   │   │   ├── makeconn.cxx
│   │   │   ├── makefile
│   │   │   ├── open.cxx
│   │   │   ├── proc.h
│   │   │   ├── query.cxx
│   │   │   ├── read.cxx
│   │   │   ├── redirect.cxx
│   │   │   ├── request.cxx
│   │   │   ├── response.cxx
│   │   │   ├── send.cxx
│   │   │   ├── sendreq.cxx
│   │   │   ├── socket.cxx
│   │   │   ├── sources
│   │   │   └── write.cxx
│   │   ├── idl/
│   │   │   ├── httprequest.idl
│   │   │   ├── httprequestid.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ihttprequest/
│   │   │   ├── enumconns.cxx
│   │   │   ├── enumconns.hxx
│   │   │   ├── enumcp.cxx
│   │   │   ├── enumcp.hxx
│   │   │   ├── httprequest.cxx
│   │   │   ├── httprequest.hxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── ansi.h
│   │   │   ├── apdetect.h
│   │   │   ├── autodial.h
│   │   │   ├── autoprox.hxx
│   │   │   ├── bgtask.hxx
│   │   │   ├── buffer.hxx
│   │   │   ├── caddrlst.hxx
│   │   │   ├── certcach.hxx
│   │   │   ├── chunkflt.hxx
│   │   │   ├── cliauth.hxx
│   │   │   ├── connect.hxx
│   │   │   ├── constant.h
│   │   │   ├── cookie.h
│   │   │   ├── crtsubst.h
│   │   │   ├── cscpsite.h
│   │   │   ├── debugmem.h
│   │   │   ├── defaults.h
│   │   │   ├── dlole.h
│   │   │   ├── dummy.cxx
│   │   │   ├── fsm.hxx
│   │   │   ├── globals.h
│   │   │   ├── handle.h
│   │   │   ├── hbase.hxx
│   │   │   ├── hdrbuf.hxx
│   │   │   ├── hdrparse.hxx
│   │   │   ├── hdrstr.hxx
│   │   │   ├── hinet.hxx
│   │   │   ├── hndlobj.hxx
│   │   │   ├── http.hxx
│   │   │   ├── icasync.hxx
│   │   │   ├── icsocket.hxx
│   │   │   ├── icstring.hxx
│   │   │   ├── inetchar.h
│   │   │   ├── inetdbg.h
│   │   │   ├── inethttp.h
│   │   │   ├── inetp.h
│   │   │   ├── inetsspi.h
│   │   │   ├── iwinsock.h
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mpacket.hxx
│   │   │   ├── multilang.hxx
│   │   │   ├── parsers.h
│   │   │   ├── parseurl.h
│   │   │   ├── passport.h
│   │   │   ├── perfdiag.hxx
│   │   │   ├── priolist.hxx
│   │   │   ├── private.h
│   │   │   ├── proxreg.h
│   │   │   ├── proxysup.hxx
│   │   │   ├── rashelp.h
│   │   │   ├── registry.h
│   │   │   ├── rescache.h
│   │   │   ├── resinfo.h
│   │   │   ├── reslock.hxx
│   │   │   ├── secinit.h
│   │   │   ├── serialst.h
│   │   │   ├── servinfo.hxx
│   │   │   ├── sources
│   │   │   ├── splugin.hxx
│   │   │   ├── spluginx.hxx
│   │   │   ├── ssocket.hxx
│   │   │   ├── syncobj.hxx
│   │   │   ├── thrdinfo.h
│   │   │   ├── tracer.h
│   │   │   ├── tstr.h
│   │   │   ├── util.h
│   │   │   ├── winhttp.w
│   │   │   ├── wininetd.h
│   │   │   ├── wininetp.h
│   │   │   └── xpltfrm.h
│   │   ├── passport/
│   │   │   ├── httpsess.cpp
│   │   │   ├── inetsess.cpp
│   │   │   ├── loadgif.cpp
│   │   │   ├── logon.cpp
│   │   │   ├── logon.h
│   │   │   ├── makefile
│   │   │   ├── passport.cpp
│   │   │   ├── ppdefs.h
│   │   │   ├── session.h
│   │   │   └── sources
│   │   ├── rockall/
│   │   │   ├── heap/
│   │   │   │   ├── bucket.cpp
│   │   │   │   ├── bucket.hpp
│   │   │   │   ├── bucketlist.hpp
│   │   │   │   ├── cache.cpp
│   │   │   │   ├── cache.hpp
│   │   │   │   ├── connections.cpp
│   │   │   │   ├── connections.hpp
│   │   │   │   ├── find.cpp
│   │   │   │   ├── find.hpp
│   │   │   │   ├── findlist.hpp
│   │   │   │   ├── heap.cpp
│   │   │   │   ├── heap.hpp
│   │   │   │   ├── heappch.cpp
│   │   │   │   ├── heappch.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── newpage.cpp
│   │   │   │   ├── newpage.hpp
│   │   │   │   ├── newpagelist.hpp
│   │   │   │   ├── page.cpp
│   │   │   │   ├── page.hpp
│   │   │   │   ├── privatefindlist.hpp
│   │   │   │   ├── publicfindlist.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── threadsafe.cpp
│   │   │   │   └── threadsafe.hpp
│   │   │   ├── interface/
│   │   │   │   ├── blendedheap.cpp
│   │   │   │   ├── blendedheap.hpp
│   │   │   │   ├── debugheap.cpp
│   │   │   │   ├── debugheap.hpp
│   │   │   │   ├── defaultheap.cpp
│   │   │   │   ├── defaultheap.hpp
│   │   │   │   ├── dynamicdebugheap.cpp
│   │   │   │   ├── dynamicdebugheap.hpp
│   │   │   │   ├── fastheap.cpp
│   │   │   │   ├── fastheap.hpp
│   │   │   │   ├── interfacepch.cpp
│   │   │   │   ├── interfacepch.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pageheap.cpp
│   │   │   │   ├── pageheap.hpp
│   │   │   │   ├── posixheap.hpp
│   │   │   │   ├── rockallbackend.cpp
│   │   │   │   ├── rockallbackend.hpp
│   │   │   │   ├── rockalldebugbackend.cpp
│   │   │   │   ├── rockalldebugbackend.hpp
│   │   │   │   ├── rockalldebugfrontend.cpp
│   │   │   │   ├── rockalldebugfrontend.hpp
│   │   │   │   ├── rockallfrontend.cpp
│   │   │   │   ├── rockallfrontend.hpp
│   │   │   │   ├── singlesizeheap.hpp
│   │   │   │   ├── smallheap.cpp
│   │   │   │   ├── smallheap.hpp
│   │   │   │   ├── smpheap.cpp
│   │   │   │   ├── smpheap.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── windowsheap.cpp
│   │   │   │   ├── windowsheap.hpp
│   │   │   │   ├── zoneheap.cpp
│   │   │   │   └── zoneheap.hpp
│   │   │   ├── library/
│   │   │   │   ├── align.hpp
│   │   │   │   ├── assembly.hpp
│   │   │   │   ├── autolock.hpp
│   │   │   │   ├── barrier.cpp
│   │   │   │   ├── barrier.hpp
│   │   │   │   ├── callstack.cpp
│   │   │   │   ├── callstack.hpp
│   │   │   │   ├── common.cpp
│   │   │   │   ├── common.hpp
│   │   │   │   ├── delay.hpp
│   │   │   │   ├── dll.cpp
│   │   │   │   ├── dll.hpp
│   │   │   │   ├── environment.cpp
│   │   │   │   ├── environment.hpp
│   │   │   │   ├── features.hpp
│   │   │   │   ├── global.cpp
│   │   │   │   ├── global.hpp
│   │   │   │   ├── globallock.cpp
│   │   │   │   ├── globallock.hpp
│   │   │   │   ├── hash.hpp
│   │   │   │   ├── librarypch.cpp
│   │   │   │   ├── librarypch.hpp
│   │   │   │   ├── list.cpp
│   │   │   │   ├── list.hpp
│   │   │   │   ├── lock.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── map.hpp
│   │   │   │   ├── new.hpp
│   │   │   │   ├── pool.hpp
│   │   │   │   ├── prefetch.cpp
│   │   │   │   ├── prefetch.hpp
│   │   │   │   ├── queue.hpp
│   │   │   │   ├── sharelock.cpp
│   │   │   │   ├── sharelock.hpp
│   │   │   │   ├── slist.cpp
│   │   │   │   ├── slist.hpp
│   │   │   │   ├── smpool.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── spinlock.cpp
│   │   │   │   ├── spinlock.hpp
│   │   │   │   ├── stack.hpp
│   │   │   │   ├── standard.hpp
│   │   │   │   ├── string.cpp
│   │   │   │   ├── string.hpp
│   │   │   │   ├── system.hpp
│   │   │   │   ├── thread.cpp
│   │   │   │   ├── thread.hpp
│   │   │   │   ├── ticket.hpp
│   │   │   │   ├── tlc.hpp
│   │   │   │   ├── tls.hpp
│   │   │   │   ├── unique.hpp
│   │   │   │   └── vector.hpp
│   │   │   └── dirs
│   │   ├── dirs
│   │   ├── makefile
│   │   └── wininet.inc
│   └── dirs
├── wininet/
│   ├── apdetect/
│   │   ├── apdetect.cxx
│   │   ├── apiappl.h
│   │   ├── aproxp.h
│   │   ├── debug.h
│   │   ├── dhcp.h
│   │   ├── dhcpcli.h
│   │   ├── dhcpdef.h
│   │   ├── dhcplib.h
│   │   ├── dhcploc.h
│   │   ├── dhcppro.h
│   │   ├── gmacros.h
│   │   ├── ipconfig.cxx
│   │   ├── ipconfig.hxx
│   │   ├── ipinfo.h
│   │   ├── llinfo.h
│   │   ├── makefile
│   │   ├── nameser.h
│   │   ├── ntddtcp.h
│   │   ├── optchg.h
│   │   ├── options.h
│   │   ├── optreg.cxx
│   │   ├── optreg.h
│   │   ├── protocol.cxx
│   │   ├── sockreg.cxx
│   │   ├── sockreg.h
│   │   ├── sources
│   │   ├── stack.h
│   │   ├── tdiinfo.h
│   │   ├── tdistat.h
│   │   ├── vdhcpapi.h
│   │   └── wscntl.h
│   ├── auth/
│   │   ├── test/
│   │   │   ├── httpauth.cxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── auth.h
│   │   ├── basic.cxx
│   │   ├── digest.cxx
│   │   ├── httpfilt.cxx
│   │   ├── htuu.c
│   │   ├── htuu.h
│   │   ├── makefile
│   │   ├── md5c.c
│   │   ├── msnspmh.h
│   │   ├── msnssp.h
│   │   ├── passport.cxx
│   │   ├── plug.cxx
│   │   ├── sources
│   │   ├── splugin.cxx
│   │   ├── sspcalls.c
│   │   ├── sspi.c
│   │   ├── sspspm.c
│   │   ├── sspspm.h
│   │   ├── urlzone.cxx
│   │   ├── uudec.c
│   │   └── winctxt.h
│   ├── autoconf/
│   │   ├── autoprox.hxx
│   │   ├── crtfree.h
│   │   ├── cscpsite.cpp
│   │   ├── cscpsite.h
│   │   ├── dllmain.cpp
│   │   ├── dllmain.h
│   │   ├── jsproxy.cpp
│   │   ├── jsproxy.def
│   │   ├── jsproxy.fmap
│   │   ├── jsproxy.h
│   │   ├── jsproxy.rc
│   │   ├── jsproxy.umap
│   │   ├── makefile
│   │   ├── regexp.cpp
│   │   ├── regexp.h
│   │   ├── sources
│   │   ├── unxutil.cpp
│   │   ├── utils.cpp
│   │   └── utils.h
│   ├── ckcnv/
│   │   ├── ckcnv.cxx
│   │   ├── ckcnv.rc
│   │   ├── makefile
│   │   └── sources
│   ├── common/
│   │   ├── bgtask.cxx
│   │   ├── buffer.cxx
│   │   ├── caddrlst.cxx
│   │   ├── fsm.cxx
│   │   ├── handle.cxx
│   │   ├── icasync.cxx
│   │   ├── icsocket.cxx
│   │   ├── icstring.cxx
│   │   ├── iwinsock.cxx
│   │   ├── makefile
│   │   ├── parsers.cxx
│   │   ├── priolist.cxx
│   │   ├── rescache.cxx
│   │   ├── reslock.cxx
│   │   ├── secinit.cxx
│   │   ├── serialst.cxx
│   │   ├── servinfo.cxx
│   │   ├── sources
│   │   ├── ssocket.cxx
│   │   ├── util.cxx
│   │   └── vdhcpapi.h
│   ├── debug/
│   │   ├── convsym/
│   │   │   ├── convsym.cxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── debugmem.cxx
│   │   ├── handle.cxx
│   │   ├── inetdbg.cxx
│   │   ├── makefile
│   │   ├── memalloc.cxx
│   │   ├── perfdiag.cxx
│   │   ├── rprintf.cxx
│   │   ├── rprintf.h
│   │   └── sources
│   ├── dll/
│   │   ├── test/
│   │   │   ├── asyncdl/
│   │   │   │   ├── asyncdl.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cernprox/
│   │   │   │   ├── cernprox.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── contype/
│   │   │   │   ├── contype.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dbginfo/
│   │   │   │   ├── dbginfo.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── openurl/
│   │   │   │   ├── makefile
│   │   │   │   ├── openurl.c
│   │   │   │   └── sources
│   │   │   ├── ou/
│   │   │   │   ├── makefile
│   │   │   │   ├── ou.c
│   │   │   │   └── sources
│   │   │   ├── thh/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── thh.c
│   │   │   └── tproxy/
│   │   │       ├── makefile
│   │   │       ├── sources
│   │   │       └── tproxy.c
│   │   ├── autodial.cxx
│   │   ├── blocklst.cxx
│   │   ├── certcach.cxx
│   │   ├── cliauth.cxx
│   │   ├── connect.ico
│   │   ├── cookexp.cxx
│   │   ├── cookie_i.ico
│   │   ├── cookimp.cxx
│   │   ├── dial.bmp
│   │   ├── dial.ico
│   │   ├── dllentry.cxx
│   │   ├── event.cxx
│   │   ├── globals.cxx
│   │   ├── ico32546.ico
│   │   ├── iedial.cxx
│   │   ├── inetapia.cxx
│   │   ├── inetapiu.cxx
│   │   ├── inetapiu.h
│   │   ├── inetapiw.cxx
│   │   ├── inetmsg.mc
│   │   ├── key.ico
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── millenras.h
│   │   ├── offline.ico
│   │   ├── options.cxx
│   │   ├── parseurl.cxx
│   │   ├── privacy.ico
│   │   ├── privacyxp.ico
│   │   ├── proxreg.cxx
│   │   ├── rashelp.cxx
│   │   ├── readhtml.cxx
│   │   ├── registry.cxx
│   │   ├── secure_!.ico
│   │   ├── secure_i.ico
│   │   ├── secure_q.ico
│   │   ├── selfreg.inx
│   │   ├── sources
│   │   ├── strtodbl.c
│   │   ├── strtokex.c
│   │   ├── success.ico
│   │   ├── thrdinfo.cxx
│   │   ├── unixwrap.cxx
│   │   ├── warning.ico
│   │   ├── wininet.def
│   │   ├── wininet.fmap
│   │   ├── wininet.manifest
│   │   ├── wininet.rc
│   │   └── wininet.umap
│   ├── exts/
│   │   ├── local.hxx
│   │   ├── makefile
│   │   ├── process.pl
│   │   ├── sources
│   │   ├── winidbg.cxx
│   │   └── wininext.def
│   ├── ftp/
│   │   ├── test/
│   │   │   ├── ftpcat/
│   │   │   │   ├── cmds.c
│   │   │   │   ├── error.c
│   │   │   │   ├── ftpcat.c
│   │   │   │   ├── ftpcatp.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.chi
│   │   │   │   └── sources
│   │   │   ├── ftpclose/
│   │   │   │   ├── ftpclose.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ftpszcls/
│   │   │   │   ├── ftpszcls.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── multfind/
│   │   │       ├── makefile
│   │   │       ├── multfind.c
│   │   │       └── sources
│   │   ├── dirlist.cxx
│   │   ├── dirlist.h
│   │   ├── ftpapia.cxx
│   │   ├── ftpapih.h
│   │   ├── ftpapir.cxx
│   │   ├── ftpapir.h
│   │   ├── ftpapiu.cxx
│   │   ├── ftpapiu.h
│   │   ├── ftpapiw.cxx
│   │   ├── ftphelp.h
│   │   ├── ftpinit.cxx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── name.cxx
│   │   ├── name.h
│   │   ├── namep.cxx
│   │   ├── namep.h
│   │   ├── nvt.h
│   │   ├── protocol.cxx
│   │   ├── protocol.h
│   │   ├── session.cxx
│   │   ├── session.h
│   │   ├── sources
│   │   ├── tcputil.cxx
│   │   └── tcputil.h
│   ├── gopher/
│   │   ├── test/
│   │   │   └── gc/
│   │   │       ├── gc.c
│   │   │       ├── makefile
│   │   │       └── sources
│   │   ├── buffer.cxx
│   │   ├── buffer.h
│   │   ├── gfrapia.cxx
│   │   ├── gfrapih.h
│   │   ├── gfrapip.h
│   │   ├── gfrapir.cxx
│   │   ├── gfrapir.h
│   │   ├── gfrapiu.cxx
│   │   ├── gfrapiu.h
│   │   ├── gfrapiw.cxx
│   │   ├── gfrinit.cxx
│   │   ├── inet.h
│   │   ├── makefile
│   │   ├── parse.cxx
│   │   ├── parse.h
│   │   ├── session.cxx
│   │   ├── session.h
│   │   ├── sockets.cxx
│   │   ├── sockets.h
│   │   ├── sources
│   │   ├── view.cxx
│   │   └── view.h
│   ├── handles/
│   │   ├── autoprox.cxx
│   │   ├── connect.cxx
│   │   ├── ftp.cxx
│   │   ├── gopher.cxx
│   │   ├── hinet.cxx
│   │   ├── http.cxx
│   │   ├── hutil.cxx
│   │   ├── makefile
│   │   ├── proxysup.cxx
│   │   └── sources
│   ├── http/
│   │   ├── hashgen/
│   │   │   ├── hashgen.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── add.cxx
│   │   ├── cache.cxx
│   │   ├── chunk.cxx
│   │   ├── cookie.cxx
│   │   ├── cookiepolicy.cxx
│   │   ├── cookiepolicy.h
│   │   ├── cookieprompt.cxx
│   │   ├── cookieprompt.h
│   │   ├── cpevalrule.cxx
│   │   ├── cpevalrule.h
│   │   ├── dav.cxx
│   │   ├── headers.cxx
│   │   ├── headers.h
│   │   ├── hhead.cxx
│   │   ├── httpp.h
│   │   ├── httptime.cxx
│   │   ├── httptime.h
│   │   ├── makeconn.cxx
│   │   ├── makefile
│   │   ├── open.cxx
│   │   ├── prefetch.cxx
│   │   ├── proc.h
│   │   ├── query.cxx
│   │   ├── read.cxx
│   │   ├── redirect.cxx
│   │   ├── request.cxx
│   │   ├── response.cxx
│   │   ├── send.cxx
│   │   ├── sendapi.cxx
│   │   ├── sendreq.cxx
│   │   ├── socket.cxx
│   │   ├── sources
│   │   └── write.cxx
│   ├── inc/
│   │   ├── private/
│   │   │   ├── ipinfo.h
│   │   │   ├── llinfo.h
│   │   │   ├── nameser.h
│   │   │   ├── ntddtcp.h
│   │   │   ├── resolv.h
│   │   │   ├── tdiinfo.h
│   │   │   ├── tdistat.h
│   │   │   └── wscntl.h
│   │   ├── 401imprt.hxx
│   │   ├── afxres.h
│   │   ├── apdetect.h
│   │   ├── autodial.h
│   │   ├── autoprox.hxx
│   │   ├── bgtask.hxx
│   │   ├── blocklst.hxx
│   │   ├── buffer.hxx
│   │   ├── caddrlst.hxx
│   │   ├── certcach.hxx
│   │   ├── chunk.hxx
│   │   ├── cliauth.hxx
│   │   ├── connect.hxx
│   │   ├── constant.h
│   │   ├── cookexp.h
│   │   ├── cookie.h
│   │   ├── cookimp.h
│   │   ├── crtsubst.h
│   │   ├── debugmem.h
│   │   ├── defaults.h
│   │   ├── dummy.cxx
│   │   ├── dummy.rc
│   │   ├── fsm.hxx
│   │   ├── ftp.hxx
│   │   ├── ftpinit.h
│   │   ├── gfrinit.h
│   │   ├── globals.h
│   │   ├── gopher.hxx
│   │   ├── handle.h
│   │   ├── hinet.hxx
│   │   ├── http.hxx
│   │   ├── httpfilt.h
│   │   ├── httpfilt.hxx
│   │   ├── httpinit.h
│   │   ├── icasync.hxx
│   │   ├── icsocket.hxx
│   │   ├── icstring.hxx
│   │   ├── ierrui.hxx
│   │   ├── inc.rc
│   │   ├── inetchar.h
│   │   ├── inetdbg.h
│   │   ├── inetp.h
│   │   ├── inetsspi.h
│   │   ├── iwinsock.h
│   │   ├── macros.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mpacket.hxx
│   │   ├── oldnames.h
│   │   ├── parsers.h
│   │   ├── parseurl.h
│   │   ├── perfdiag.hxx
│   │   ├── persist.h
│   │   ├── priolist.hxx
│   │   ├── proxreg.h
│   │   ├── proxysup.hxx
│   │   ├── rashelp.h
│   │   ├── readhtml.h
│   │   ├── registry.h
│   │   ├── rescache.h
│   │   ├── resinfo.h
│   │   ├── reslock.hxx
│   │   ├── resolver.h
│   │   ├── secinit.h
│   │   ├── serialst.h
│   │   ├── servinfo.hxx
│   │   ├── sources
│   │   ├── splugin.hxx
│   │   ├── spluginx.hxx
│   │   ├── ssocket.hxx
│   │   ├── thrdinfo.h
│   │   ├── tstr.h
│   │   ├── unsup.w
│   │   ├── urlcache.h
│   │   ├── username.hxx
│   │   ├── util.h
│   │   ├── wininetd.h
│   │   ├── wininetp.h
│   │   └── xpltfrm.h
│   ├── inetui/
│   │   ├── dial.ico
│   │   ├── dialui.cxx
│   │   ├── ierrdlg.cxx
│   │   ├── ierrui.cxx
│   │   ├── inetui.aps
│   │   ├── inetui.rc
│   │   ├── makefile
│   │   ├── persist.cxx
│   │   ├── resource.h
│   │   ├── schnlui.cxx
│   │   ├── sources
│   │   ├── unixui.cxx
│   │   └── unixui.h
│   ├── lib/
│   │   ├── fiberlnk.lib
│   │   ├── makelib.bat
│   │   ├── vc40.pdb
│   │   ├── vxdcalls.def
│   │   ├── vxdcalls.lib
│   │   └── w95fbrst.lib
│   ├── p3p/
│   │   ├── download.cpp
│   │   ├── download.h
│   │   ├── hierarchy.h
│   │   ├── makefile
│   │   ├── map2policy.cpp
│   │   ├── map2policy.h
│   │   ├── p3pglobal.h
│   │   ├── p3pparser.cpp
│   │   ├── p3pparser.h
│   │   ├── p3ppolicy.cpp
│   │   ├── p3ppolicy.h
│   │   ├── policyref.cpp
│   │   ├── policyref.h
│   │   ├── request.cpp
│   │   ├── sources
│   │   ├── xmltree.cpp
│   │   ├── xmltree.h
│   │   ├── xmlwrapper.cpp
│   │   └── xmlwrapper.h
│   ├── perf/
│   │   └── inetdown/
│   │       ├── inetdown.c
│   │       ├── inetdown.h
│   │       ├── inetdown.rc
│   │       ├── makefile
│   │       ├── placefil.txt
│   │       └── sources
│   ├── socks/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── makefile.org
│   │   ├── readme
│   │   ├── res.bin
│   │   ├── socks.cnf
│   │   ├── sources
│   │   ├── wsock32.386
│   │   ├── wsock32.axp
│   │   ├── wsock32.c
│   │   ├── wsock32.rc
│   │   └── wsock32n.def
│   ├── urlcache/
│   │   ├── ckcnv/
│   │   │   ├── ckcnv.cxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── hist/
│   │   │   ├── generic.c
│   │   │   ├── generic.h
│   │   │   ├── histapi.c
│   │   │   ├── histapi.def
│   │   │   ├── histapi.h
│   │   │   ├── history.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── perf/
│   │   │   └── fndquota/
│   │   │       ├── fndquota.c
│   │   │       ├── fndquota.rc
│   │   │       ├── makefile
│   │   │       ├── placefil.txt
│   │   │       └── sources
│   │   ├── test/
│   │   │   ├── creatcon/
│   │   │   │   ├── creatcon.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cachetst.c
│   │   │   ├── intlgent.hxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── 401imprt.cxx
│   │   ├── 401inc.hxx
│   │   ├── cachapia.cxx
│   │   ├── cachapiw.cxx
│   │   ├── cache.hxx
│   │   ├── cacheapi.cxx
│   │   ├── cachecfg.cxx
│   │   ├── cachedef.h
│   │   ├── conlist.cxx
│   │   ├── conlist.hxx
│   │   ├── conmgr.cxx
│   │   ├── conmgr.hxx
│   │   ├── contain.cxx
│   │   ├── contain.hxx
│   │   ├── cookies.cxx
│   │   ├── cookies.hxx
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── downsize.cxx
│   │   ├── filemap.cxx
│   │   ├── filemap.hxx
│   │   ├── filemgr.cxx
│   │   ├── filemgr.hxx
│   │   ├── flock.cxx
│   │   ├── flock.hxx
│   │   ├── global.h
│   │   ├── group.cxx
│   │   ├── group.hxx
│   │   ├── hashutil.cxx
│   │   ├── hashutil.hxx
│   │   ├── hndlmgr.cxx
│   │   ├── hndlmgr.hxx
│   │   ├── ids.cxx
│   │   ├── initglob.cxx
│   │   ├── instcon.cxx
│   │   ├── instcon.hxx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── proto.h
│   │   ├── reg.cxx
│   │   ├── reg.hxx
│   │   ├── sources
│   │   ├── unxcache.cxx
│   │   ├── urlcache.cxx
│   │   ├── util.cxx
│   │   └── util.hxx
│   ├── utils/
│   │   ├── cdcache/
│   │   │   ├── autorun.ico
│   │   │   ├── cdcache.cpp
│   │   │   ├── cdcache.h
│   │   │   ├── cdcache.rc
│   │   │   ├── makefile
│   │   │   ├── small.ico
│   │   │   ├── sources
│   │   │   └── stdhdr.h
│   │   ├── refcount/
│   │   │   ├── makefile
│   │   │   ├── refcount.cxx
│   │   │   ├── refcount.h
│   │   │   └── sources
│   │   └── dirs
│   ├── dirs
│   ├── makefile
│   ├── place.inc
│   └── wininet.inc
├── dirs
├── dummy.txt
└── project.mk
```
