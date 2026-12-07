# com/

`com/` supplies RPC transport/stubs, COM/OLE runtime and related libraries/interfaces used across projects. [`com/dirs`](../../com/dirs) calls out ordering constraints (IDL before consumers, storage before proxy code); consult [every nested COM directory](../catalog/com.md). COM-based application code in other top-level trees is not all contained here.

For the detailed component guide, see [agents/components/com.md](../agents/components/com.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
com/
├── componentdef/
│   ├── makefile
│   ├── rpcss_{e7886c09-69c9-4576-a4f0-83d0ed079731}.sld
│   └── sources
├── inc/
│   └── ndrshared/
│       ├── ndrmisc.h
│       ├── ndrtoken.h
│       └── ndrtypegen.h
├── mobile/
│   ├── sens/
│   │   ├── conn/
│   │   │   ├── common/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── nt4/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── common.cxx
│   │   │   │   ├── common.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── maperror.hxx
│   │   │   │   ├── memfunc.hxx
│   │   │   │   ├── sens_{8a5ffe4a-eed0-411d-b916-803e6ea01282}.sld
│   │   │   │   ├── sysinc.h
│   │   │   │   └── useprint.hxx
│   │   │   ├── idl/
│   │   │   │   ├── api.acf
│   │   │   │   ├── api.idl
│   │   │   │   ├── irnotify.acf
│   │   │   │   ├── irnotify.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── notify.acf
│   │   │   │   ├── notify.idl
│   │   │   │   ├── sources
│   │   │   │   ├── usertok.acf
│   │   │   │   └── usertok.idl
│   │   │   ├── notify/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stub_irnotify_s.c
│   │   │   │   ├── stub_usertok_c.c
│   │   │   │   └── token.cxx
│   │   │   ├── sensapi/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sensapi.def
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sensapi.def
│   │   │   │   │   └── sources
│   │   │   │   ├── nt4/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sensapi.def
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── sensapi.cxx
│   │   │   │   ├── sensapi.hxx
│   │   │   │   ├── sensapi.rc
│   │   │   │   ├── sensutil.cxx
│   │   │   │   └── stub_api_c.c
│   │   │   ├── sensapip/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sensapip.def
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sensapip.def
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── sensapip.cxx
│   │   │   │   ├── sensapip.rc
│   │   │   │   └── stub_notify_c.c
│   │   │   ├── senscfg/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── senscfg.def
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── senscfg.def
│   │   │   │   │   └── sources
│   │   │   │   ├── nt4/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── senscfg.def
│   │   │   │   │   └── sources
│   │   │   │   ├── senscfgt/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── nt4/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── senscfgt.cxx
│   │   │   │   │   └── senscfgt.rc
│   │   │   │   ├── dirs
│   │   │   │   ├── guids.c
│   │   │   │   ├── senscfg.cxx
│   │   │   │   ├── senscfg.hxx
│   │   │   │   ├── senscfg.rc
│   │   │   │   └── sensinfo.hxx
│   │   │   ├── senslogn/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── senslogn.def
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── senslogn.def
│   │   │   │   │   └── sources
│   │   │   │   ├── logoncli/
│   │   │   │   │   ├── logoncli.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── mutex.hxx
│   │   │   │   ├── ntfysens.cxx
│   │   │   │   ├── onestop.cxx
│   │   │   │   ├── onestop.hxx
│   │   │   │   ├── senslogn.cxx
│   │   │   │   ├── senslogn.hxx
│   │   │   │   ├── senslogn.rc
│   │   │   │   ├── stub_irnotify_c.c
│   │   │   │   ├── stub_notify_c.c
│   │   │   │   └── stub_usertok_s.c
│   │   │   ├── senssink/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── nt4/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── subcli/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── subcli.cxx
│   │   │   │   ├── cfaclogn.cxx
│   │   │   │   ├── cfaclogn.hxx
│   │   │   │   ├── cfacnet.cxx
│   │   │   │   ├── cfacnet.hxx
│   │   │   │   ├── cfacpwr.cxx
│   │   │   │   ├── cfacpwr.hxx
│   │   │   │   ├── cimplogn.cxx
│   │   │   │   ├── cimplogn.hxx
│   │   │   │   ├── cimpnet.cxx
│   │   │   │   ├── cimpnet.hxx
│   │   │   │   ├── cimppwr.cxx
│   │   │   │   ├── cimppwr.hxx
│   │   │   │   ├── cimpsens.cxx
│   │   │   │   ├── cimpsens.hxx
│   │   │   │   ├── classfac.cxx
│   │   │   │   ├── classfac.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── senssink.cxx
│   │   │   │   ├── senssink.hxx
│   │   │   │   ├── senssink.rc
│   │   │   │   ├── sinkcomn.hxx
│   │   │   │   └── sinkguid.hxx
│   │   │   ├── senssvc/
│   │   │   │   ├── sensload/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── nt4/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── sensload.cxx
│   │   │   │   │   └── sensload.rc
│   │   │   │   ├── apiproc.cxx
│   │   │   │   ├── apiproc.hxx
│   │   │   │   ├── cache.cxx
│   │   │   │   ├── cache.hxx
│   │   │   │   ├── cenumsub.cxx
│   │   │   │   ├── cenumsub.hxx
│   │   │   │   ├── cfacchng.cxx
│   │   │   │   ├── cfacchng.hxx
│   │   │   │   ├── cfaccmd.cxx
│   │   │   │   ├── cfaccmd.hxx
│   │   │   │   ├── ciolecmd.cxx
│   │   │   │   ├── ciolecmd.hxx
│   │   │   │   ├── cpubfilt.cxx
│   │   │   │   ├── cpubfilt.hxx
│   │   │   │   ├── csubchng.cxx
│   │   │   │   ├── csubchng.hxx
│   │   │   │   ├── dest.cxx
│   │   │   │   ├── dest.hxx
│   │   │   │   ├── event.cxx
│   │   │   │   ├── event.hxx
│   │   │   │   ├── guids.c
│   │   │   │   ├── ipname.cxx
│   │   │   │   ├── ipname.hxx
│   │   │   │   ├── lan.cxx
│   │   │   │   ├── lan.hxx
│   │   │   │   ├── linklist.cxx
│   │   │   │   ├── linklist.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── memory.cxx
│   │   │   │   ├── msgloop.cxx
│   │   │   │   ├── msgloop.hxx
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── sens.def
│   │   │   │   ├── senssvc.cxx
│   │   │   │   ├── senssvc.hxx
│   │   │   │   ├── senssvc.rc
│   │   │   │   ├── sensutil.cxx
│   │   │   │   ├── sensutil.hxx
│   │   │   │   ├── service.cxx
│   │   │   │   ├── service.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── stub_api_s.c
│   │   │   │   ├── stub_notify_s.c
│   │   │   │   ├── syncmgr.cxx
│   │   │   │   ├── wan.cxx
│   │   │   │   └── wan.hxx
│   │   │   ├── senstest/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── nt4/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── senstest.cxx
│   │   │   │   └── senstest.rc
│   │   │   ├── chicago.inc
│   │   │   ├── daytona.inc
│   │   │   ├── dirs
│   │   │   ├── nt4.inc
│   │   │   └── sens.inc
│   │   └── dirs
│   ├── syncmgr/
│   │   ├── dll/
│   │   │   ├── res/
│   │   │   │   ├── job.ico
│   │   │   │   ├── lanncon.ico
│   │   │   │   ├── mobreg.inf
│   │   │   │   ├── phone.ico
│   │   │   │   ├── rascon.ico
│   │   │   │   ├── setting.ico
│   │   │   │   ├── splash.bmp
│   │   │   │   └── syncmgr.ico
│   │   │   ├── autosync.cpp
│   │   │   ├── cfact.cpp
│   │   │   ├── clsobj.cpp
│   │   │   ├── cnetapi.cpp
│   │   │   ├── cnetapi.h
│   │   │   ├── color256.cpp
│   │   │   ├── color256.h
│   │   │   ├── confres.cpp
│   │   │   ├── confres.h
│   │   │   ├── cred.cxx
│   │   │   ├── cred.hxx
│   │   │   ├── daily.cxx
│   │   │   ├── daily.hxx
│   │   │   ├── dll.h
│   │   │   ├── dllreg.h
│   │   │   ├── dllsz.c
│   │   │   ├── dllsz.h
│   │   │   ├── editschd.cxx
│   │   │   ├── editschd.hxx
│   │   │   ├── errdlg.cxx
│   │   │   ├── errdlg.hxx
│   │   │   ├── finish.cxx
│   │   │   ├── finish.hxx
│   │   │   ├── guid.c
│   │   │   ├── hndlrq.cpp
│   │   │   ├── hndlrq.h
│   │   │   ├── invoke.cpp
│   │   │   ├── invoke.h
│   │   │   ├── keepboth.ico
│   │   │   ├── keepnetw.ico
│   │   │   ├── kplocal.ico
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mobsync.def
│   │   │   ├── mobsyncp.def
│   │   │   ├── nameit.cxx
│   │   │   ├── nameit.hxx
│   │   │   ├── onestop.dsp
│   │   │   ├── onestop.dsw
│   │   │   ├── onestop.ncb
│   │   │   ├── onestop.plg
│   │   │   ├── precomp.h
│   │   │   ├── rasproc.cpp
│   │   │   ├── rasproc.h
│   │   │   ├── rasui.cpp
│   │   │   ├── rasui.h
│   │   │   ├── reg.cpp
│   │   │   ├── resource.h
│   │   │   ├── resource.hm
│   │   │   ├── schdsrvc.cxx
│   │   │   ├── schdsync.cpp
│   │   │   ├── schedif.cpp
│   │   │   ├── schedif.h
│   │   │   ├── settings.cpp
│   │   │   ├── settings.h
│   │   │   ├── settings.rc
│   │   │   ├── sources
│   │   │   ├── splash.bmp
│   │   │   ├── syncmgr.rc
│   │   │   ├── syncmgrr.h
│   │   │   ├── welcome.cxx
│   │   │   ├── welcome.hxx
│   │   │   ├── wizpage.cxx
│   │   │   ├── wizpage.hxx
│   │   │   ├── wizsel.cxx
│   │   │   └── wizsel.hxx
│   │   ├── exe/
│   │   │   ├── res/
│   │   │   │   ├── filecopy.avi
│   │   │   │   ├── foldopen.ico
│   │   │   │   ├── harrow.cur
│   │   │   │   ├── pushpin.bmp
│   │   │   │   ├── setting.ico
│   │   │   │   ├── syncmgr.ico
│   │   │   │   ├── tray1.ico
│   │   │   │   ├── tray2.ico
│   │   │   │   ├── tray3.ico
│   │   │   │   ├── tray4.ico
│   │   │   │   ├── tray5.ico
│   │   │   │   ├── tray6.ico
│   │   │   │   ├── trayerr.ico
│   │   │   │   ├── trayinfo.ico
│   │   │   │   └── traywarn.ico
│   │   │   ├── callback.cpp
│   │   │   ├── callback.h
│   │   │   ├── choice.cpp
│   │   │   ├── clsfact.cpp
│   │   │   ├── clsfact.h
│   │   │   ├── cmdline.cpp
│   │   │   ├── cmdline.h
│   │   │   ├── connobj.cpp
│   │   │   ├── connobj.h
│   │   │   ├── dlg.cpp
│   │   │   ├── dlg.h
│   │   │   ├── guid.c
│   │   │   ├── hndlrmsg.cpp
│   │   │   ├── hndlrmsg.h
│   │   │   ├── hndlrq.cpp
│   │   │   ├── hndlrq.h
│   │   │   ├── idle.cpp
│   │   │   ├── idle.h
│   │   │   ├── invoke.cpp
│   │   │   ├── invoke.h
│   │   │   ├── makefile
│   │   │   ├── mobsync.manifest
│   │   │   ├── msg.cpp
│   │   │   ├── msg.h
│   │   │   ├── objmgr.cpp
│   │   │   ├── objmgr.h
│   │   │   ├── onestop.dsp
│   │   │   ├── onestop.dsw
│   │   │   ├── precomp.h
│   │   │   ├── progress.cpp
│   │   │   ├── progtab.cpp
│   │   │   ├── reg.cpp
│   │   │   ├── reg.h
│   │   │   ├── resource.h
│   │   │   ├── resource.hm
│   │   │   ├── sources
│   │   │   ├── syncmgr.rc
│   │   │   └── winmain.cpp
│   │   ├── h/
│   │   │   ├── alloc.h
│   │   │   ├── clsobj.h
│   │   │   ├── critsect.h
│   │   │   ├── debug.h
│   │   │   ├── listview.h
│   │   │   ├── netapi.h
│   │   │   ├── osdefine.h
│   │   │   ├── smartptr.hxx
│   │   │   ├── stringc.h
│   │   │   ├── util.hxx
│   │   │   ├── validate.h
│   │   │   ├── widewrap.h
│   │   │   └── xarray.hxx
│   │   ├── lib/
│   │   │   ├── alloc.cpp
│   │   │   ├── critsect.cpp
│   │   │   ├── debug.cpp
│   │   │   ├── lib.dsp
│   │   │   ├── lib.dsw
│   │   │   ├── lib.h
│   │   │   ├── listview.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── netapi.cpp
│   │   │   ├── sources
│   │   │   ├── stringc.c
│   │   │   ├── util.cxx
│   │   │   ├── validate.cpp
│   │   │   └── widewrap.cpp
│   │   ├── sample/
│   │   │   ├── alloc.cpp
│   │   │   ├── alloc.h
│   │   │   ├── cfact.cpp
│   │   │   ├── cfact.h
│   │   │   ├── critsect.cpp
│   │   │   ├── critsect.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── dllmain.h
│   │   │   ├── enum.cpp
│   │   │   ├── enum.h
│   │   │   ├── guid.c
│   │   │   ├── guid.h
│   │   │   ├── handler.cpp
│   │   │   ├── handler.h
│   │   │   ├── handler.rc
│   │   │   ├── helper.cpp
│   │   │   ├── helper.h
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── readme.txt
│   │   │   ├── reg.cpp
│   │   │   ├── reg.h
│   │   │   ├── resource.h
│   │   │   ├── settings.cpp
│   │   │   ├── settings.h
│   │   │   ├── small.ico
│   │   │   ├── syncdir.def
│   │   │   ├── syncdir.dsp
│   │   │   └── syncdir.dsw
│   │   ├── test/
│   │   │   ├── brfhndlr/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── synchndl.def
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── synchndl.def
│   │   │   │   ├── rover/
│   │   │   │   │   ├── filesync/
│   │   │   │   │   │   ├── core/
│   │   │   │   │   │   │   ├── brfcase.c
│   │   │   │   │   │   │   ├── brfcase.h
│   │   │   │   │   │   │   ├── clsiface.c
│   │   │   │   │   │   │   ├── clsiface.h
│   │   │   │   │   │   │   ├── comc.c
│   │   │   │   │   │   │   ├── comc.h
│   │   │   │   │   │   │   ├── copy.c
│   │   │   │   │   │   │   ├── copy.h
│   │   │   │   │   │   │   ├── cstring.h
│   │   │   │   │   │   │   ├── db.c
│   │   │   │   │   │   │   ├── db.h
│   │   │   │   │   │   │   ├── debug.c
│   │   │   │   │   │   │   ├── debug.h
│   │   │   │   │   │   │   ├── dllinit.c
│   │   │   │   │   │   │   ├── expandft.c
│   │   │   │   │   │   │   ├── expandft.h
│   │   │   │   │   │   │   ├── fcache.c
│   │   │   │   │   │   │   ├── fcache.h
│   │   │   │   │   │   │   ├── file.c
│   │   │   │   │   │   │   ├── file.h
│   │   │   │   │   │   │   ├── findbc.c
│   │   │   │   │   │   │   ├── findbc.h
│   │   │   │   │   │   │   ├── foldtwin.c
│   │   │   │   │   │   │   ├── foldtwin.h
│   │   │   │   │   │   │   ├── guids.c
│   │   │   │   │   │   │   ├── hndtrans.c
│   │   │   │   │   │   │   ├── hndtrans.h
│   │   │   │   │   │   │   ├── inifile.c
│   │   │   │   │   │   │   ├── inifile.h
│   │   │   │   │   │   │   ├── init.c
│   │   │   │   │   │   │   ├── init.h
│   │   │   │   │   │   │   ├── irecinit.c
│   │   │   │   │   │   │   ├── irecinit.h
│   │   │   │   │   │   │   ├── list.c
│   │   │   │   │   │   │   ├── list.h
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── memmgr.c
│   │   │   │   │   │   │   ├── memmgr.h
│   │   │   │   │   │   │   ├── merge.c
│   │   │   │   │   │   │   ├── merge.h
│   │   │   │   │   │   │   ├── olepig.c
│   │   │   │   │   │   │   ├── olepig.h
│   │   │   │   │   │   │   ├── olestock.h
│   │   │   │   │   │   │   ├── oleutil.c
│   │   │   │   │   │   │   ├── oleutil.h
│   │   │   │   │   │   │   ├── olevalid.c
│   │   │   │   │   │   │   ├── olevalid.h
│   │   │   │   │   │   │   ├── path.c
│   │   │   │   │   │   │   ├── path.h
│   │   │   │   │   │   │   ├── pch.c
│   │   │   │   │   │   │   ├── project.h
│   │   │   │   │   │   │   ├── ptrarray.c
│   │   │   │   │   │   │   ├── ptrarray.h
│   │   │   │   │   │   │   ├── reclist.c
│   │   │   │   │   │   │   ├── reclist.h
│   │   │   │   │   │   │   ├── recon.c
│   │   │   │   │   │   │   ├── recon.h
│   │   │   │   │   │   │   ├── resstr.c
│   │   │   │   │   │   │   ├── resstr.h
│   │   │   │   │   │   │   ├── serial.c
│   │   │   │   │   │   │   ├── serial.h
│   │   │   │   │   │   │   ├── sortsrch.c
│   │   │   │   │   │   │   ├── sortsrch.h
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stock.h
│   │   │   │   │   │   │   ├── storage.c
│   │   │   │   │   │   │   ├── storage.h
│   │   │   │   │   │   │   ├── string.c
│   │   │   │   │   │   │   ├── string2.h
│   │   │   │   │   │   │   ├── stub.c
│   │   │   │   │   │   │   ├── stub.h
│   │   │   │   │   │   │   ├── subcycle.c
│   │   │   │   │   │   │   ├── subcycle.h
│   │   │   │   │   │   │   ├── synceng.def
│   │   │   │   │   │   │   ├── synceng.dsp
│   │   │   │   │   │   │   ├── synceng.dsw
│   │   │   │   │   │   │   ├── synceng.hpj
│   │   │   │   │   │   │   ├── synceng.ncb
│   │   │   │   │   │   │   ├── synceng.plg
│   │   │   │   │   │   │   ├── synceng.rc
│   │   │   │   │   │   │   ├── synceng.rcv
│   │   │   │   │   │   │   ├── twin.c
│   │   │   │   │   │   │   ├── twin.h
│   │   │   │   │   │   │   ├── twinlist.c
│   │   │   │   │   │   │   ├── twinlist.h
│   │   │   │   │   │   │   ├── util.c
│   │   │   │   │   │   │   ├── util.h
│   │   │   │   │   │   │   ├── valid.c
│   │   │   │   │   │   │   ├── valid.h
│   │   │   │   │   │   │   ├── volume.c
│   │   │   │   │   │   │   └── volume.h
│   │   │   │   │   │   ├── linkinfo/
│   │   │   │   │   │   │   ├── canon.c
│   │   │   │   │   │   │   ├── canon.h
│   │   │   │   │   │   │   ├── cnrlink.c
│   │   │   │   │   │   │   ├── cnrlink.h
│   │   │   │   │   │   │   ├── dllinit.c
│   │   │   │   │   │   │   ├── init.c
│   │   │   │   │   │   │   ├── linkinfo.c
│   │   │   │   │   │   │   ├── linkinfo.def
│   │   │   │   │   │   │   ├── linkinfo.hpj
│   │   │   │   │   │   │   ├── linkinfo.rc
│   │   │   │   │   │   │   ├── linkinfo.rcv
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── nothunk.c
│   │   │   │   │   │   │   ├── project.h
│   │   │   │   │   │   │   ├── serial.c
│   │   │   │   │   │   │   ├── server.c
│   │   │   │   │   │   │   ├── server.h
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── util.c
│   │   │   │   │   │   │   ├── util.h
│   │   │   │   │   │   │   ├── volumeid.c
│   │   │   │   │   │   │   └── volumeid.h
│   │   │   │   │   │   ├── syncapp/
│   │   │   │   │   │   │   ├── leather.ico
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── syncapp.c
│   │   │   │   │   │   │   ├── syncapp.def
│   │   │   │   │   │   │   ├── syncapp.h
│   │   │   │   │   │   │   ├── syncapp.rc
│   │   │   │   │   │   │   └── syncapp.rcv
│   │   │   │   │   │   ├── syncui/
│   │   │   │   │   │   │   ├── inc/
│   │   │   │   │   │   │   │   ├── apperr.h
│   │   │   │   │   │   │   │   ├── apwizhlp.h
│   │   │   │   │   │   │   │   ├── brfcasep.h
│   │   │   │   │   │   │   │   ├── brfguidp.h
│   │   │   │   │   │   │   │   ├── coguid.h
│   │   │   │   │   │   │   │   ├── comctrlp.h
│   │   │   │   │   │   │   │   ├── configmg.h
│   │   │   │   │   │   │   │   ├── deballoc.c
│   │   │   │   │   │   │   │   ├── deballoc.h
│   │   │   │   │   │   │   │   ├── debug.h
│   │   │   │   │   │   │   │   ├── debugstr.h
│   │   │   │   │   │   │   │   ├── fsmenu.h
│   │   │   │   │   │   │   │   ├── heapaloc.h
│   │   │   │   │   │   │   │   ├── help.h
│   │   │   │   │   │   │   │   ├── indirect.h
│   │   │   │   │   │   │   │   ├── linkinfo.h
│   │   │   │   │   │   │   │   ├── o2base.hxx
│   │   │   │   │   │   │   │   ├── oledbshl.h
│   │   │   │   │   │   │   │   ├── oleguid.h
│   │   │   │   │   │   │   │   ├── port32.h
│   │   │   │   │   │   │   │   ├── prshtp.h
│   │   │   │   │   │   │   │   ├── recguids.h
│   │   │   │   │   │   │   │   ├── reconcil.h
│   │   │   │   │   │   │   │   ├── shcompui.h
│   │   │   │   │   │   │   │   ├── shellp.h
│   │   │   │   │   │   │   │   ├── shguidp.h
│   │   │   │   │   │   │   │   ├── shlapip.h
│   │   │   │   │   │   │   │   ├── shlguidp.h
│   │   │   │   │   │   │   │   ├── shlobj.h
│   │   │   │   │   │   │   │   ├── shlwapi.h
│   │   │   │   │   │   │   │   ├── shlwapip.h
│   │   │   │   │   │   │   │   ├── shsemip.h
│   │   │   │   │   │   │   │   ├── synceng.h
│   │   │   │   │   │   │   │   ├── trayp.h
│   │   │   │   │   │   │   │   ├── uastrfnc.h
│   │   │   │   │   │   │   │   ├── vdate.h
│   │   │   │   │   │   │   │   ├── vmm.h
│   │   │   │   │   │   │   │   ├── vmmreg.h
│   │   │   │   │   │   │   │   ├── winuserp.h
│   │   │   │   │   │   │   │   ├── wshioctl.h
│   │   │   │   │   │   │   │   └── wutilsp.h
│   │   │   │   │   │   │   ├── lib/
│   │   │   │   │   │   │   │   ├── comctlp.lib
│   │   │   │   │   │   │   │   ├── shell32p.lib
│   │   │   │   │   │   │   │   └── shlwapi.lib
│   │   │   │   │   │   │   ├── libnt/
│   │   │   │   │   │   │   │   ├── shell232.def
│   │   │   │   │   │   │   │   ├── shell232.exp
│   │   │   │   │   │   │   │   ├── shell232.lib
│   │   │   │   │   │   │   │   ├── shell32.lib
│   │   │   │   │   │   │   │   ├── shell32p.lib
│   │   │   │   │   │   │   │   ├── shlwapi.lib
│   │   │   │   │   │   │   │   └── user32p.lib
│   │   │   │   │   │   │   ├── actions.bmp
│   │   │   │   │   │   │   ├── actions2.bmp
│   │   │   │   │   │   │   ├── addfoldr.ico
│   │   │   │   │   │   │   ├── atoms.c
│   │   │   │   │   │   │   ├── atoms.h
│   │   │   │   │   │   │   ├── brfcase.ico
│   │   │   │   │   │   │   ├── brfprv.h
│   │   │   │   │   │   │   ├── cache.c
│   │   │   │   │   │   │   ├── cache.h
│   │   │   │   │   │   │   ├── cbs.c
│   │   │   │   │   │   │   ├── check.avi
│   │   │   │   │   │   │   ├── chkindll.bat
│   │   │   │   │   │   │   ├── comm.c
│   │   │   │   │   │   │   ├── comm.h
│   │   │   │   │   │   │   ├── contain.bmp
│   │   │   │   │   │   │   ├── cpath.c
│   │   │   │   │   │   │   ├── crl.c
│   │   │   │   │   │   │   ├── cstrings.c
│   │   │   │   │   │   │   ├── cstrings.h
│   │   │   │   │   │   │   ├── cursor1.cur
│   │   │   │   │   │   │   ├── cvol.c
│   │   │   │   │   │   │   ├── da.c
│   │   │   │   │   │   │   ├── da.h
│   │   │   │   │   │   │   ├── dlgids.h
│   │   │   │   │   │   │   ├── dobj.c
│   │   │   │   │   │   │   ├── dobj.h
│   │   │   │   │   │   │   ├── err.c
│   │   │   │   │   │   │   ├── err.h
│   │   │   │   │   │   │   ├── folderop.ico
│   │   │   │   │   │   │   ├── ibrfext.c
│   │   │   │   │   │   │   ├── ibrfstg.c
│   │   │   │   │   │   │   ├── info.c
│   │   │   │   │   │   │   ├── info.h
│   │   │   │   │   │   │   ├── init.c
│   │   │   │   │   │   │   ├── init.h
│   │   │   │   │   │   │   ├── leather.ico
│   │   │   │   │   │   │   ├── mactions.bmp
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── mcontain.bmp
│   │   │   │   │   │   │   ├── mem.c
│   │   │   │   │   │   │   ├── mem.h
│   │   │   │   │   │   │   ├── menu.bmp
│   │   │   │   │   │   │   ├── misc.c
│   │   │   │   │   │   │   ├── obrief.ico
│   │   │   │   │   │   │   ├── oledup.c
│   │   │   │   │   │   │   ├── path.c
│   │   │   │   │   │   │   ├── port32.h
│   │   │   │   │   │   │   ├── recact.c
│   │   │   │   │   │   │   ├── recact.h
│   │   │   │   │   │   │   ├── repfile.ico
│   │   │   │   │   │   │   ├── repfoldr.ico
│   │   │   │   │   │   │   ├── res.h
│   │   │   │   │   │   │   ├── resids.h
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── splall.ico
│   │   │   │   │   │   │   ├── splfile.ico
│   │   │   │   │   │   │   ├── splfoldr.ico
│   │   │   │   │   │   │   ├── state.c
│   │   │   │   │   │   │   ├── state.h
│   │   │   │   │   │   │   ├── status.c
│   │   │   │   │   │   │   ├── status.h
│   │   │   │   │   │   │   ├── strings.c
│   │   │   │   │   │   │   ├── strings.h
│   │   │   │   │   │   │   ├── syncui.aps
│   │   │   │   │   │   │   ├── syncui.def
│   │   │   │   │   │   │   ├── syncui.dlg
│   │   │   │   │   │   │   ├── syncui.dsp
│   │   │   │   │   │   │   ├── syncui.dsw
│   │   │   │   │   │   │   ├── syncui.mak
│   │   │   │   │   │   │   ├── syncui.ncb
│   │   │   │   │   │   │   ├── syncui.plg
│   │   │   │   │   │   │   ├── syncui.rc
│   │   │   │   │   │   │   ├── syncui.rcv
│   │   │   │   │   │   │   ├── syncui32.def
│   │   │   │   │   │   │   ├── thread.c
│   │   │   │   │   │   │   ├── twin.c
│   │   │   │   │   │   │   ├── twin.h
│   │   │   │   │   │   │   ├── updall.ico
│   │   │   │   │   │   │   ├── update.avi
│   │   │   │   │   │   │   ├── update.c
│   │   │   │   │   │   │   ├── update.h
│   │   │   │   │   │   │   ├── update.ico
│   │   │   │   │   │   │   ├── update2.avi
│   │   │   │   │   │   │   ├── upddock.ico
│   │   │   │   │   │   │   ├── updfile.ico
│   │   │   │   │   │   │   ├── updfoldr.ico
│   │   │   │   │   │   │   └── welcome.bmp
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   └── syncui~1
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── debugstr.h
│   │   │   │   │   │   ├── indirect.h
│   │   │   │   │   │   ├── recguids.h
│   │   │   │   │   │   └── reconcil.h
│   │   │   │   │   └── dirs
│   │   │   │   ├── base.h
│   │   │   │   ├── brfhndlr.dsp
│   │   │   │   ├── brfhndlr.dsw
│   │   │   │   ├── brfhndlr.ncb
│   │   │   │   ├── brfhndlr.plg
│   │   │   │   ├── dirs
│   │   │   │   ├── handler.aps
│   │   │   │   ├── handler.cpp
│   │   │   │   ├── handler.h
│   │   │   │   ├── handler.rc
│   │   │   │   ├── handler.reg
│   │   │   │   ├── leather.ico
│   │   │   │   ├── priv.h
│   │   │   │   └── resource.h
│   │   │   ├── handler/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── enum.cpp
│   │   │   │   ├── handler.dsp
│   │   │   │   ├── handler.dsw
│   │   │   │   ├── handler.ncb
│   │   │   │   ├── handler.plg
│   │   │   │   ├── offsync.cpp
│   │   │   │   ├── reg.cpp
│   │   │   │   ├── reg.h
│   │   │   │   ├── synchndl.cpp
│   │   │   │   └── synchndl.h
│   │   │   ├── install/
│   │   │   │   ├── win9x/
│   │   │   │   │   └── syncmgr.inf
│   │   │   │   └── winnt/
│   │   │   │       └── i386/
│   │   │   │           └── syncmgr.inf
│   │   │   ├── outhndlr/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── synchndl.def
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── synchndl.def
│   │   │   │   ├── base.h
│   │   │   │   ├── dirs
│   │   │   │   ├── edkmdb.h
│   │   │   │   ├── handler.aps
│   │   │   │   ├── handler.cpp
│   │   │   │   ├── handler.h
│   │   │   │   ├── handler.rc
│   │   │   │   ├── handler.reg
│   │   │   │   ├── mapidoc.h
│   │   │   │   ├── mapiform.h
│   │   │   │   ├── mapih~1.old
│   │   │   │   ├── mapiview.h
│   │   │   │   ├── mdbuix.h
│   │   │   │   ├── outhndlr.dsp
│   │   │   │   ├── outhndlr.dsw
│   │   │   │   ├── outhndlr.ncb
│   │   │   │   ├── outhndlr.plg
│   │   │   │   ├── priv.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── small.ico
│   │   │   │   └── wmsuix.h
│   │   │   └── dirs
│   │   ├── types/
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── proxy/
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── makefile
│   │   │   │   ├── prxstub.c
│   │   │   │   ├── sources
│   │   │   │   ├── stub_mobsync_p.c
│   │   │   │   └── stub_mobsyncp_p.c
│   │   │   ├── uuid/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   └── dirs
│   └── dirs
├── mts/
│   └── dirs
├── netfxoc/
│   └── dirs
├── ole2ui32/
│   ├── chicago/
│   │   ├── makefile
│   │   ├── oledlg.def
│   │   └── sources
│   ├── componentdef/
│   │   ├── makefile
│   │   ├── oledlg_{7391f776-21c0-4d41-ade4-973919ba3ba5}.sld
│   │   └── sources
│   ├── daytona/
│   │   ├── makefile
│   │   └── sources
│   ├── mfcui/
│   │   ├── mfcuia32/
│   │   │   ├── makefile
│   │   │   ├── mfcans32.lib
│   │   │   ├── mfcui.rc
│   │   │   ├── mfcuia32.def
│   │   │   └── sources
│   │   ├── mfcuiw32/
│   │   │   ├── makefile
│   │   │   ├── mfcui.rc
│   │   │   ├── mfcuiw32.def
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── mfcui.cpp
│   │   └── resource.h
│   ├── res/
│   │   ├── egares.bmp
│   │   ├── hivgares.bmp
│   │   ├── ole2ui.rc2
│   │   └── vgares.bmp
│   ├── test/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── about.cxx
│   │   ├── about.h
│   │   ├── cdialog.cxx
│   │   ├── cdialog.h
│   │   ├── cwindow.cxx
│   │   ├── cwindow.h
│   │   ├── dirs
│   │   ├── linkcntr.cxx
│   │   ├── linkcntr.h
│   │   ├── message.cxx
│   │   ├── message.h
│   │   ├── mwclass.cxx
│   │   ├── mwclass.h
│   │   ├── test.h
│   │   ├── tole2ui.dlg
│   │   ├── tole2ui.ico
│   │   ├── tole2ui.rc
│   │   └── winmain.cxx
│   ├── win32s/
│   │   ├── makefile
│   │   ├── oledlg.def
│   │   └── sources
│   ├── busy.cpp
│   ├── chngsrc.cpp
│   ├── common.cpp
│   ├── common.h
│   ├── convert.cpp
│   ├── dbgutil.cpp
│   ├── dirs
│   ├── dllfuncs.cpp
│   ├── drawicon.cpp
│   ├── geticon.cpp
│   ├── icon.cpp
│   ├── iconbox.cpp
│   ├── iconbox.h
│   ├── insobj.cpp
│   ├── links.cpp
│   ├── objprop.cpp
│   ├── ole2ui.cpp
│   ├── ole2ui.rc
│   ├── oledlg.def
│   ├── oledlgs.h
│   ├── olestd.cpp
│   ├── olestd.h
│   ├── oleutl.cpp
│   ├── pastespl.cpp
│   ├── precomp.h
│   ├── resimage.cpp
│   ├── resimage.h
│   ├── resource.h
│   ├── strcache.cpp
│   ├── strcache.h
│   ├── targtdev.cpp
│   ├── template.cpp
│   ├── template.h
│   ├── uiclass.h
│   ├── utility.cpp
│   ├── utility.h
│   ├── winres.h
│   └── wrapstub.cpp
├── ole32/
│   ├── actprops/
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── actprops.cxx
│   │   ├── actprops.hxx
│   │   ├── actstrm.cxx
│   │   ├── actstrm.hxx
│   │   ├── dirs
│   │   ├── propifs.cxx
│   │   ├── propifs.hxx
│   │   ├── serial.cxx
│   │   ├── serial.hxx
│   │   └── sources.inc
│   ├── catalog/
│   │   ├── classic/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── tester/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── tester.cpp
│   │   │   ├── cat_dll.cpp
│   │   │   ├── catalog.def
│   │   │   ├── catalog.rc
│   │   │   └── dirs
│   │   └── dirs
│   ├── com/
│   │   ├── accctrl/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── acext.h
│   │   │   ├── acpickl.acf
│   │   │   ├── acpickl.idl
│   │   │   ├── acsrv.cxx
│   │   │   ├── caccctrl.cxx
│   │   │   ├── caccctrl.h
│   │   │   ├── cache.cxx
│   │   │   ├── cache.h
│   │   │   ├── dirs
│   │   │   ├── makeidl.inc
│   │   │   └── sources.inc
│   │   ├── apcompat/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── apcompat.cxx
│   │   │   ├── dirs
│   │   │   └── sources.inc
│   │   ├── catalog/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cache.cxx
│   │   │   ├── cache.hxx
│   │   │   ├── catalog.cxx
│   │   │   ├── catalog.hxx
│   │   │   ├── catdbg.hxx
│   │   │   ├── class.cxx
│   │   │   ├── class.hxx
│   │   │   ├── dirs
│   │   │   ├── globals.hxx
│   │   │   ├── noclass.cxx
│   │   │   ├── noclass.hxx
│   │   │   ├── noenum.cxx
│   │   │   ├── noenum.hxx
│   │   │   ├── notify.cxx
│   │   │   ├── notify.hxx
│   │   │   ├── process.cxx
│   │   │   ├── process.hxx
│   │   │   ├── regcat.cxx
│   │   │   ├── regcat.hxx
│   │   │   ├── regmisc.c
│   │   │   ├── services.cxx
│   │   │   ├── services.hxx
│   │   │   ├── sources.inc
│   │   │   ├── sxscat.cxx
│   │   │   ├── sxscat.hxx
│   │   │   ├── sxsclass.cxx
│   │   │   └── sxsclass.hxx
│   │   ├── class/
│   │   │   ├── cairo/
│   │   │   │   ├── compob32.src
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── longname.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── alocdbg.cxx
│   │   │   ├── bestfit.hxx
│   │   │   ├── cerror.cxx
│   │   │   ├── classmap.hxx
│   │   │   ├── cocrguid.cxx
│   │   │   ├── compapi.cxx
│   │   │   ├── compobj.cxx
│   │   │   ├── cspytbl.cxx
│   │   │   ├── cspytbl.hxx
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── fixheap.hxx
│   │   │   ├── hkole32.cxx
│   │   │   ├── longpath.cxx
│   │   │   ├── makefile
│   │   │   ├── memapi.cxx
│   │   │   ├── ole1guid.cxx
│   │   │   ├── ole1guid.h
│   │   │   ├── perfmnce.cxx
│   │   │   ├── pexttbl.cxx
│   │   │   ├── pexttbl.hxx
│   │   │   ├── privoa.cxx
│   │   │   ├── sources.inc
│   │   │   ├── tls.cxx
│   │   │   └── tracelog.cxx
│   │   ├── coll/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── array_fv.ctt
│   │   │   ├── array_fv.cxx
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── makefile
│   │   │   ├── map_fkv.ctt
│   │   │   ├── map_kv.cxx
│   │   │   ├── map_skv.ctt
│   │   │   ├── plex.cxx
│   │   │   └── sources.inc
│   │   ├── dcomrem/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── aggid.cxx
│   │   │   ├── aggid.hxx
│   │   │   ├── aprtmnt.cxx
│   │   │   ├── aprtmnt.hxx
│   │   │   ├── call.cxx
│   │   │   ├── call.hxx
│   │   │   ├── callctrl.cxx
│   │   │   ├── callctrl.hxx
│   │   │   ├── callmgr.cxx
│   │   │   ├── callmgr.hxx
│   │   │   ├── chancont.cxx
│   │   │   ├── chancont.hxx
│   │   │   ├── channelb.cxx
│   │   │   ├── channelb.hxx
│   │   │   ├── chock.cxx
│   │   │   ├── chock.hxx
│   │   │   ├── coapi.cxx
│   │   │   ├── context.cxx
│   │   │   ├── context.hxx
│   │   │   ├── crossctx.cxx
│   │   │   ├── crossctx.hxx
│   │   │   ├── ctxchnl.cxx
│   │   │   ├── ctxchnl.hxx
│   │   │   ├── destobj.cxx
│   │   │   ├── destobj.hxx
│   │   │   ├── dirs
│   │   │   ├── events.cxx
│   │   │   ├── events.hxx
│   │   │   ├── excepn.cxx
│   │   │   ├── excepn.hxx
│   │   │   ├── filelist.mk
│   │   │   ├── giptbl.cxx
│   │   │   ├── giptbl.hxx
│   │   │   ├── hash.cxx
│   │   │   ├── hash.hxx
│   │   │   ├── idobj.cxx
│   │   │   ├── idobj.hxx
│   │   │   ├── ipaddr.cxx
│   │   │   ├── ipaddr.hxx
│   │   │   ├── ipidtbl.cxx
│   │   │   ├── ipidtbl.hxx
│   │   │   ├── ipmrshl.cxx
│   │   │   ├── locks.cxx
│   │   │   ├── locks.hxx
│   │   │   ├── marshal.cxx
│   │   │   ├── marshal.hxx
│   │   │   ├── notify.cxx
│   │   │   ├── orpc_dbg.c
│   │   │   ├── orpc_dbg.h
│   │   │   ├── pgalloc.cxx
│   │   │   ├── pgalloc.hxx
│   │   │   ├── pstable.cxx
│   │   │   ├── pstable.hxx
│   │   │   ├── refcache.cxx
│   │   │   ├── refcache.hxx
│   │   │   ├── remoteu.cxx
│   │   │   ├── remoteu.hxx
│   │   │   ├── resolver.cxx
│   │   │   ├── resolver.hxx
│   │   │   ├── riftbl.cxx
│   │   │   ├── riftbl.hxx
│   │   │   ├── rpchelp.cxx
│   │   │   ├── rpcopt.cxx
│   │   │   ├── rpcopt.hxx
│   │   │   ├── security.cxx
│   │   │   ├── security.hxx
│   │   │   ├── service.cxx
│   │   │   ├── service.hxx
│   │   │   ├── smemscm.hxx
│   │   │   ├── sources.inc
│   │   │   ├── stdid.cxx
│   │   │   ├── stdid.hxx
│   │   │   ├── stream.cxx
│   │   │   ├── stream.hxx
│   │   │   ├── stub_rawprivact_c.c
│   │   │   ├── surract.cxx
│   │   │   ├── surract.hxx
│   │   │   ├── svcdomain.cxx
│   │   │   ├── sync.cxx
│   │   │   ├── sync.hxx
│   │   │   ├── threads.cxx
│   │   │   ├── threads.hxx
│   │   │   └── vsevfire.h
│   │   ├── dde/
│   │   │   ├── client/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cnct_tbl.cxx
│   │   │   │   ├── cnct_tbl.h
│   │   │   │   ├── ddechc.cxx
│   │   │   │   ├── ddechc.hxx
│   │   │   │   ├── ddecnvrt.cxx
│   │   │   │   ├── ddedo.cxx
│   │   │   │   ├── ddeioc.cxx
│   │   │   │   ├── ddemnker.cxx
│   │   │   │   ├── ddeoo.cxx
│   │   │   │   ├── ddeproxy.cxx
│   │   │   │   ├── ddeproxy.h
│   │   │   │   ├── ddestg.cxx
│   │   │   │   ├── ddewnd.cxx
│   │   │   │   ├── ddeworkr.cxx
│   │   │   │   ├── dirs
│   │   │   │   ├── modallp.cxx
│   │   │   │   ├── packmnkr.cxx
│   │   │   │   ├── packmnkr.h
│   │   │   │   ├── sources.inc
│   │   │   │   └── trgt_dev.h
│   │   │   ├── server/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── ddeadv.cxx
│   │   │   │   ├── ddeatoms.h
│   │   │   │   ├── ddedebug.h
│   │   │   │   ├── ddeerr.h
│   │   │   │   ├── ddeint.h
│   │   │   │   ├── ddepack.h
│   │   │   │   ├── ddesink.cxx
│   │   │   │   ├── ddesite.cxx
│   │   │   │   ├── ddesrvr.cxx
│   │   │   │   ├── ddesrvr.h
│   │   │   │   ├── ddeutils.cxx
│   │   │   │   ├── dirs
│   │   │   │   ├── doc.cxx
│   │   │   │   ├── item.cxx
│   │   │   │   ├── item2.cxx
│   │   │   │   ├── itemutil.cxx
│   │   │   │   ├── itemutil.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── srvr.cxx
│   │   │   │   ├── srvr.h
│   │   │   │   └── srvrmain.cxx
│   │   │   └── dirs
│   │   ├── debug/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── assert.cxx
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── makefile
│   │   │   ├── sources.inc
│   │   │   └── valid.cxx
│   │   ├── exts/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dcomact.cxx
│   │   │   ├── dcomapt.cxx
│   │   │   ├── dcomctx.cxx
│   │   │   ├── dcomctx.hxx
│   │   │   ├── dcomdbg.cxx
│   │   │   ├── dcomdbg.def
│   │   │   ├── dcomdbg.hxx
│   │   │   ├── dcomdbg.rc
│   │   │   ├── dcomlog.cxx
│   │   │   ├── dcomrem.cxx
│   │   │   ├── dcomtls.cxx
│   │   │   ├── dcomutil.cxx
│   │   │   ├── dirs
│   │   │   └── sources.inc
│   │   ├── inc/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── allguid.cxx
│   │   │   ├── array_fv.h
│   │   │   ├── array_id.h
│   │   │   ├── assrtdlg.h
│   │   │   ├── callinfo.h
│   │   │   ├── ccapi.hxx
│   │   │   ├── cevent.cxx
│   │   │   ├── cevent.hxx
│   │   │   ├── clskey.cxx
│   │   │   ├── clskey.hxx
│   │   │   ├── comsrgt.hxx
│   │   │   ├── dbgpopup.cxx
│   │   │   ├── dbgpopup.hxx
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── longname.h
│   │   │   ├── makefile
│   │   │   ├── malloc.hxx
│   │   │   ├── map_dwp.h
│   │   │   ├── map_gp.h
│   │   │   ├── map_sp.h
│   │   │   ├── memdebug.hxx
│   │   │   ├── ole2int.h
│   │   │   ├── olecom.h
│   │   │   ├── olereg.h
│   │   │   ├── olespy.hxx
│   │   │   ├── pathkey.cxx
│   │   │   ├── pathkey.hxx
│   │   │   ├── pattbl.cxx
│   │   │   ├── pattbl.hxx
│   │   │   ├── psctbl2.cxx
│   │   │   ├── psctbl2.hxx
│   │   │   ├── refcnt.cxx
│   │   │   ├── rotdata.cxx
│   │   │   ├── rotdata.hxx
│   │   │   ├── rothelp.cxx
│   │   │   ├── rothelp.hxx
│   │   │   ├── rpcbind.hxx
│   │   │   ├── secdes.hxx
│   │   │   ├── skiplist.cxx
│   │   │   ├── skiplist.hxx
│   │   │   ├── sklist.cxx
│   │   │   ├── sklist.hxx
│   │   │   ├── smbasep.hxx
│   │   │   ├── smblock.cxx
│   │   │   ├── smblock.hxx
│   │   │   ├── smcreate.cxx
│   │   │   ├── smcreate.hxx
│   │   │   ├── smmutex.cxx
│   │   │   ├── smmutex.hxx
│   │   │   ├── smstack.cxx
│   │   │   ├── smstack.hxx
│   │   │   ├── sources.inc
│   │   │   ├── tracelog.hxx
│   │   │   ├── wip.hxx
│   │   │   ├── xmit.cxx
│   │   │   ├── xmit.hxx
│   │   │   └── xstring.cxx
│   │   ├── moniker/
│   │   │   ├── cmonimp.h
│   │   │   ├── dfspath.hxx
│   │   │   └── filemon.hxx
│   │   ├── moniker2/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cantimon.cxx
│   │   │   ├── cantimon.hxx
│   │   │   ├── cbasemon.cxx
│   │   │   ├── cbasemon.hxx
│   │   │   ├── cbindctx.cxx
│   │   │   ├── cbindctx.hxx
│   │   │   ├── ccompmon.cxx
│   │   │   ├── ccompmon.hxx
│   │   │   ├── cdialog.cxx
│   │   │   ├── cdialog.h
│   │   │   ├── cfactory.cxx
│   │   │   ├── cfactory.hxx
│   │   │   ├── cfilemon.cxx
│   │   │   ├── cfilemon.hxx
│   │   │   ├── citemmon.cxx
│   │   │   ├── citemmon.hxx
│   │   │   ├── classmon.cxx
│   │   │   ├── classmon.hxx
│   │   │   ├── cmarshal.cxx
│   │   │   ├── cmarshal.hxx
│   │   │   ├── cmonimp.cxx
│   │   │   ├── cobjrmon.cxx
│   │   │   ├── cobjrmon.hxx
│   │   │   ├── cptrmon.cxx
│   │   │   ├── cptrmon.hxx
│   │   │   ├── csessmon.cxx
│   │   │   ├── csessmon.hxx
│   │   │   ├── dirs
│   │   │   ├── extents.cxx
│   │   │   ├── extents.hxx
│   │   │   ├── filelist.mk
│   │   │   ├── makefile
│   │   │   ├── mkparse.cxx
│   │   │   ├── mnk.h
│   │   │   ├── progress.cxx
│   │   │   ├── shellink.hxx
│   │   │   └── sources.inc
│   │   ├── objact/
│   │   │   ├── cairo/
│   │   │   │   ├── cgpiex.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── actapi.cxx
│   │   │   ├── actvator.cxx
│   │   │   ├── actvator.hxx
│   │   │   ├── asyncact.hxx
│   │   │   ├── defcxact.cxx
│   │   │   ├── defcxact.hxx
│   │   │   ├── dirs
│   │   │   ├── dllapi.cxx
│   │   │   ├── dllcache.cxx
│   │   │   ├── dllcache.hxx
│   │   │   ├── dllhost.cxx
│   │   │   ├── dllhost.hxx
│   │   │   ├── dsapi.cxx
│   │   │   ├── filelist.mk
│   │   │   ├── immact.cxx
│   │   │   ├── immact.hxx
│   │   │   ├── mainthrd.cxx
│   │   │   ├── makefile
│   │   │   ├── objact.cxx
│   │   │   ├── objact.hxx
│   │   │   ├── remapi.cxx
│   │   │   ├── sandbox.cxx
│   │   │   ├── smstg.cxx
│   │   │   ├── smstg.hxx
│   │   │   ├── sobjact.cxx
│   │   │   ├── sobjact.hxx
│   │   │   ├── sources.inc
│   │   │   └── svrholdr.cxx
│   │   ├── rot/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── hydra/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── access.cxx
│   │   │   ├── access.hxx
│   │   │   ├── caller.cxx
│   │   │   ├── caller.hxx
│   │   │   ├── crot.cxx
│   │   │   ├── crot.hxx
│   │   │   ├── crothint.cxx
│   │   │   ├── crothint.hxx
│   │   │   ├── dbag.hxx
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── getif.cxx
│   │   │   ├── makefile
│   │   │   ├── mshif.hxx
│   │   │   ├── safeif.hxx
│   │   │   ├── scmrotif.hxx
│   │   │   └── sources.inc
│   │   ├── txf/
│   │   │   ├── callframe/
│   │   │   │   ├── amd64/
│   │   │   │   │   ├── forwardamd64.asm
│   │   │   │   │   └── stubless.asm
│   │   │   │   ├── ia64/
│   │   │   │   │   ├── extract.s
│   │   │   │   │   └── forwarderia64.s
│   │   │   │   ├── idl/
│   │   │   │   │   ├── callframeimpl.idl
│   │   │   │   │   ├── callframeinternal.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   └── ndrclassic.h
│   │   │   │   ├── static/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── usermode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cache.h
│   │   │   │   ├── callframe.cpp
│   │   │   │   ├── callframe.h
│   │   │   │   ├── callframe.src
│   │   │   │   ├── callframeimpl.idl
│   │   │   │   ├── callframeinline.h
│   │   │   │   ├── callframeinternal.c
│   │   │   │   ├── callframeinternal.idl
│   │   │   │   ├── callframeworker.cpp
│   │   │   │   ├── cleginterface.cpp
│   │   │   │   ├── cleginterface.h
│   │   │   │   ├── cltcall.cpp
│   │   │   │   ├── common.h
│   │   │   │   ├── comps.cpp
│   │   │   │   ├── compsregistration.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── dispatchframe.h
│   │   │   │   ├── format.h
│   │   │   │   ├── forwarder.cpp
│   │   │   │   ├── forwarder.h
│   │   │   │   ├── getsp.cpp
│   │   │   │   ├── interceptor.cpp
│   │   │   │   ├── interceptor.h
│   │   │   │   ├── interfaceproxy.cpp
│   │   │   │   ├── interfaceproxy.h
│   │   │   │   ├── interfacestub.cpp
│   │   │   │   ├── interfacestub.h
│   │   │   │   ├── invoke.h
│   │   │   │   ├── metadata.h
│   │   │   │   ├── midlver.h
│   │   │   │   ├── misc.h
│   │   │   │   ├── oandr.idl
│   │   │   │   ├── oautil.cpp
│   │   │   │   ├── oleautglue.h
│   │   │   │   ├── rpcallas.cpp
│   │   │   │   ├── sources.inc
│   │   │   │   ├── srvcall.cpp
│   │   │   │   ├── stdpch.cpp
│   │   │   │   ├── stdpch.h
│   │   │   │   ├── stublessclient.cpp
│   │   │   │   ├── stublessclient.h
│   │   │   │   ├── tiutil.h
│   │   │   │   ├── typeinfo.cpp
│   │   │   │   └── typeinfo.h
│   │   │   ├── comps/
│   │   │   │   ├── amd64/
│   │   │   │   │   └── impthnk.asm
│   │   │   │   ├── i386/
│   │   │   │   │   └── impthnk.asm
│   │   │   │   ├── ia64/
│   │   │   │   │   └── impthnk.s
│   │   │   │   ├── static/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── usermode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── common.h
│   │   │   │   ├── compsdriverentry.cpp
│   │   │   │   ├── compsinit.cpp
│   │   │   │   ├── compsthunk.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── iidndrmarshal.cpp
│   │   │   │   ├── iidnomarshal.cpp
│   │   │   │   ├── sources.inc
│   │   │   │   ├── stdpch.cpp
│   │   │   │   └── stdpch.h
│   │   │   ├── doc/
│   │   │   │   └── callobjects.idl.doc
│   │   │   ├── inc/
│   │   │   │   ├── idl/
│   │   │   │   │   ├── kom.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── idllocal/
│   │   │   │   │   ├── kominternal.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── jtl/
│   │   │   │   │   ├── txfarray.h
│   │   │   │   │   ├── txfiset.h
│   │   │   │   │   ├── txfmap.h
│   │   │   │   │   └── txftwo.h
│   │   │   │   ├── txfaux/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── txfaux.idl
│   │   │   │   ├── clinkable.h
│   │   │   │   ├── comps.h
│   │   │   │   ├── comregistration.h
│   │   │   │   ├── concurrent.h
│   │   │   │   ├── dirs
│   │   │   │   ├── enum_t.h
│   │   │   │   ├── fixedpoint.h
│   │   │   │   ├── genericclassfactory.h
│   │   │   │   ├── idispatchinfo.h
│   │   │   │   ├── imalloc.h
│   │   │   │   ├── interlockedqueue.h
│   │   │   │   ├── interlockedstack.h
│   │   │   │   ├── itypeinfostackhelper.h
│   │   │   │   ├── iunkinner.h
│   │   │   │   ├── kompobj.h
│   │   │   │   ├── linkable.h
│   │   │   │   ├── lookaside.h
│   │   │   │   ├── map_t.h
│   │   │   │   ├── md5.h
│   │   │   │   ├── nonpaged.h
│   │   │   │   ├── oainternalrep.h
│   │   │   │   ├── paged.h
│   │   │   │   ├── probability.h
│   │   │   │   ├── probe.h
│   │   │   │   ├── registry.h
│   │   │   │   ├── svcmsg.h
│   │   │   │   ├── threadpool.h
│   │   │   │   ├── txfcommon.h
│   │   │   │   ├── txfdebug.h
│   │   │   │   ├── txfmalloc.h
│   │   │   │   ├── txfrpcproxy.h
│   │   │   │   ├── txfutil.h
│   │   │   │   ├── unicode.h
│   │   │   │   ├── vtable.h
│   │   │   │   ├── vtableimpl.h
│   │   │   │   └── workerqueue.h
│   │   │   ├── shared/
│   │   │   │   ├── chkstk/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── chkstk.asm
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── comregistration/
│   │   │   │   │   ├── comregistration.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdpch.h
│   │   │   │   └── dirs
│   │   │   ├── txfaux/
│   │   │   │   ├── compsusermode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── txfdll.cpp
│   │   │   │   ├── dllwf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── txfdll.cpp
│   │   │   │   ├── static/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── usermode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── common.h
│   │   │   │   ├── compsdummy.cpp
│   │   │   │   ├── compsmakefileinc.inc
│   │   │   │   ├── compssources.inc
│   │   │   │   ├── compstxfaux.src
│   │   │   │   ├── concurrent.cpp
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── fixedpoint.cpp
│   │   │   │   ├── flushbuffers.cpp
│   │   │   │   ├── iid.c
│   │   │   │   ├── init.cpp
│   │   │   │   ├── loader.cpp
│   │   │   │   ├── lookaside.cpp
│   │   │   │   ├── malloc.cpp
│   │   │   │   ├── md5.cpp
│   │   │   │   ├── memorystream.cpp
│   │   │   │   ├── memorystream.h
│   │   │   │   ├── probability.cpp
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── rtl.cpp
│   │   │   │   ├── sources.inc
│   │   │   │   ├── stdpch.cpp
│   │   │   │   ├── stdpch.h
│   │   │   │   ├── txfutil.cpp
│   │   │   │   ├── userkernel.src
│   │   │   │   ├── userkernelwf.src
│   │   │   │   ├── ver.rc
│   │   │   │   └── workerqueue.cpp
│   │   │   ├── dirs
│   │   │   └── sources.txf
│   │   ├── util/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stkclip.cxx
│   │   │   │   ├── stkswtch.cxx
│   │   │   │   └── widewrap.cxx
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── exports.cxx
│   │   │   ├── filelist.mk
│   │   │   ├── ifnames.cxx
│   │   │   ├── info.cxx
│   │   │   ├── makefile
│   │   │   ├── olespy.cxx
│   │   │   ├── sources.inc
│   │   │   ├── spyclnt.cxx
│   │   │   ├── spyclnt.hxx
│   │   │   ├── task.cxx
│   │   │   ├── time.cxx
│   │   │   ├── utexcept.cxx
│   │   │   ├── utils.cxx
│   │   │   ├── utstream.cxx
│   │   │   └── w32new.cxx
│   │   ├── wx86grpa/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── makefile
│   │   │   └── wx86grpa.cxx
│   │   ├── dirs
│   │   └── precomp2.inc
│   ├── comcat/
│   │   ├── fwd/
│   │   │   ├── catfact.cpp
│   │   │   ├── comcat.def
│   │   │   ├── comcat.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── src/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── catenum.cpp
│   │   │   ├── catenum.h
│   │   │   ├── catfact.cpp
│   │   │   ├── catobj.h
│   │   │   ├── comcat.cpp
│   │   │   ├── comcat.def
│   │   │   ├── comcat.rc
│   │   │   ├── cscatinf.cpp
│   │   │   ├── cscatinf.h
│   │   │   ├── dirs
│   │   │   ├── guids.cpp
│   │   │   └── resource.h
│   │   ├── dirs
│   │   └── guids.txt
│   ├── common/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── i386/
│   │   │   │   └── rpccall.asm
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cruntime/
│   │   │   ├── chicago/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── cmacros.mas
│   │   │   │   │   ├── exsup.asm
│   │   │   │   │   ├── exsup.inc
│   │   │   │   │   ├── exsup3.asm
│   │   │   │   │   ├── memcmp.asm
│   │   │   │   │   ├── memcpy.asm
│   │   │   │   │   ├── memmove.asm
│   │   │   │   │   ├── memset.asm
│   │   │   │   │   ├── pversion.inc
│   │   │   │   │   ├── strcat.asm
│   │   │   │   │   ├── strchr.asm
│   │   │   │   │   ├── strcmp.asm
│   │   │   │   │   ├── strcspn.asm
│   │   │   │   │   ├── stricmp.asm
│   │   │   │   │   ├── strlen.asm
│   │   │   │   │   ├── strncpy.asm
│   │   │   │   │   ├── strnicmp.asm
│   │   │   │   │   ├── strrchr.asm
│   │   │   │   │   ├── strspn.asm
│   │   │   │   │   ├── strstr.asm
│   │   │   │   │   └── strupr.asm
│   │   │   │   ├── _ctype.c
│   │   │   │   ├── atox.c
│   │   │   │   ├── ctime.h
│   │   │   │   ├── days.c
│   │   │   │   ├── dtoxtime.c
│   │   │   │   ├── iswctype.c
│   │   │   │   ├── labs.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── time.c
│   │   │   │   ├── toupper.c
│   │   │   │   ├── towlower.c
│   │   │   │   ├── towupper.c
│   │   │   │   ├── wcscat.c
│   │   │   │   ├── wcschr.c
│   │   │   │   ├── wcscmp.c
│   │   │   │   ├── wcsicmp.c
│   │   │   │   ├── wcslen.c
│   │   │   │   ├── wcslwr.c
│   │   │   │   ├── wcsncmp.c
│   │   │   │   ├── wcsncpy.c
│   │   │   │   ├── wcsnicmp.c
│   │   │   │   ├── wcstok.cxx
│   │   │   │   ├── wcstol.c
│   │   │   │   ├── wcsupr.c
│   │   │   │   ├── wtox.c
│   │   │   │   └── xtoa.c
│   │   │   ├── daytona/
│   │   │   │   ├── i386/
│   │   │   │   │   └── atlssup.asm
│   │   │   │   ├── dummy.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── tlssup.c
│   │   │   ├── i386/
│   │   │   │   ├── chkstk.asm
│   │   │   │   └── llshr.asm
│   │   │   ├── crt0dat.c
│   │   │   ├── crt0init.c
│   │   │   ├── crt32.def
│   │   │   ├── cruntime.h
│   │   │   ├── cruntime.inc
│   │   │   ├── ctype.c
│   │   │   ├── dirs
│   │   │   ├── dllcrt0.c
│   │   │   ├── internal.h
│   │   │   ├── isctype.c
│   │   │   ├── mlock.c
│   │   │   ├── mm.inc
│   │   │   ├── nlsdata1.c
│   │   │   ├── nlsdata2.c
│   │   │   ├── onexit.c
│   │   │   ├── os2dll.h
│   │   │   ├── process.h
│   │   │   ├── purevirt.c
│   │   │   ├── qsort.c
│   │   │   ├── setlocal.h
│   │   │   ├── strtol.c
│   │   │   ├── tidtable.c
│   │   │   └── xtow.c
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── assert.cxx
│   │   ├── buffer.cxx
│   │   ├── buffer.hxx
│   │   ├── catinit.cxx
│   │   ├── ccompapi.cxx
│   │   ├── comsrgt.cxx
│   │   ├── dirs
│   │   ├── dprintf.c
│   │   ├── dprintf.h
│   │   ├── dynload.cxx
│   │   ├── eqguid.cxx
│   │   ├── lockperf.cxx
│   │   ├── makefile.inc
│   │   ├── oleprint.cxx
│   │   ├── oleprint.hxx
│   │   ├── olescm.cxx
│   │   ├── olesem.cxx
│   │   ├── oletype.cxx
│   │   ├── outfuncs.c
│   │   ├── outfuncs.h
│   │   ├── output.c
│   │   ├── printf.c
│   │   ├── printf.h
│   │   ├── proto.h
│   │   ├── rwlock.cxx
│   │   ├── sources.inc
│   │   ├── sprintf.c
│   │   ├── stackwlk.cxx
│   │   ├── stdcf.cxx
│   │   ├── stdidx.cxx
│   │   ├── sym.hxx
│   │   ├── trace.cxx
│   │   ├── w4io.h
│   │   └── wsprintf.c
│   ├── componentdef/
│   │   ├── _component_object_model_component_description.htm
│   │   ├── com_base_{2b68f0cc-8957-43d2-b866-baa54bf749c3}.sld
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── cs/
│   │   ├── admin/
│   │   │   ├── ui/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── appmgr.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── addupgrd.cpp
│   │   │   │   ├── addupgrd.h
│   │   │   │   ├── appdeped.rc
│   │   │   │   ├── appmgr.h
│   │   │   │   ├── appmgr.ini
│   │   │   │   ├── appmgr.reg
│   │   │   │   ├── category.cpp
│   │   │   │   ├── category.h
│   │   │   │   ├── catlist.cpp
│   │   │   │   ├── catlist.h
│   │   │   │   ├── csnapin.cpp
│   │   │   │   ├── csnapin.h
│   │   │   │   ├── data.cpp
│   │   │   │   ├── data.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── deploy.cpp
│   │   │   │   ├── deploy.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── dmppkg.cxx
│   │   │   │   ├── dmppkg.h
│   │   │   │   ├── dplapp.cpp
│   │   │   │   ├── dplapp.h
│   │   │   │   ├── events.cpp
│   │   │   │   ├── fileext.cpp
│   │   │   │   ├── fileext.h
│   │   │   │   ├── folder.ico
│   │   │   │   ├── genpage.cpp
│   │   │   │   ├── genpage.h
│   │   │   │   ├── initdlg.cpp
│   │   │   │   ├── initdlg.h
│   │   │   │   ├── lcidpick.cpp
│   │   │   │   ├── lcidpick.h
│   │   │   │   ├── locpkg.cpp
│   │   │   │   ├── locpkg.h
│   │   │   │   ├── nodes16.bmp
│   │   │   │   ├── nodes32.bmp
│   │   │   │   ├── packages.cpp
│   │   │   │   ├── packages.h
│   │   │   │   ├── pkgdtl.cpp
│   │   │   │   ├── pkgdtl.h
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── product.cpp
│   │   │   │   ├── product.h
│   │   │   │   ├── remove.cpp
│   │   │   │   ├── remove.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── safereg.cxx
│   │   │   │   ├── safereg.hxx
│   │   │   │   ├── script.cpp
│   │   │   │   ├── script.h
│   │   │   │   ├── snapin.cpp
│   │   │   │   ├── snapin.h
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── toolbar1.bmp
│   │   │   │   ├── toolbar2.bmp
│   │   │   │   ├── tooldefs.cpp
│   │   │   │   ├── tooldefs.h
│   │   │   │   ├── upgrades.cpp
│   │   │   │   ├── upgrades.h
│   │   │   │   ├── xforms.cpp
│   │   │   │   └── xforms.h
│   │   │   └── dirs
│   │   ├── backend/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── catinfo.cxx
│   │   │   ├── catreg.cxx
│   │   │   ├── cclsacc.cxx
│   │   │   ├── cclsacc.hxx
│   │   │   ├── cclsto.cxx
│   │   │   ├── cclsto.hxx
│   │   │   ├── cclstor.cxx
│   │   │   ├── cclstor.hxx
│   │   │   ├── csacc.cxx
│   │   │   ├── cscaten.cxx
│   │   │   ├── cscaten.hxx
│   │   │   ├── csds.cxx
│   │   │   ├── csdsadm.cxx
│   │   │   ├── csenum.cxx
│   │   │   ├── csenum.hxx
│   │   │   ├── csevent.reg
│   │   │   ├── csevents.mc
│   │   │   ├── csinst.cxx
│   │   │   ├── cslang.cxx
│   │   │   ├── cslang.hxx
│   │   │   ├── csmain.cxx
│   │   │   ├── csnew.reg
│   │   │   ├── cspath.cxx
│   │   │   ├── cspath.hxx
│   │   │   ├── cstore.def
│   │   │   ├── cstore.hxx
│   │   │   ├── cstore.rc
│   │   │   ├── csuser.cxx
│   │   │   ├── dirs
│   │   │   ├── dsbase.hxx
│   │   │   ├── dscon.cxx
│   │   │   ├── dsiface.cxx
│   │   │   ├── dsprop.cxx
│   │   │   ├── dsprop.hxx
│   │   │   ├── qry.cxx
│   │   │   └── qry.hxx
│   │   ├── common/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── csenum.cxx
│   │   │   ├── csenum.hxx
│   │   │   ├── dirs
│   │   │   ├── dsbase.hxx
│   │   │   ├── dscon.cxx
│   │   │   ├── dsiface.cxx
│   │   │   ├── dsprop.cxx
│   │   │   ├── dsprop.hxx
│   │   │   ├── qry.cxx
│   │   │   └── qry.hxx
│   │   ├── csadm/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── catinfo.cxx
│   │   │   ├── catreg.cxx
│   │   │   ├── cclstor.cxx
│   │   │   ├── cclstor.hxx
│   │   │   ├── csadm.def
│   │   │   ├── csadm.hxx
│   │   │   ├── csadm.rc
│   │   │   ├── cscaten.cxx
│   │   │   ├── cscaten.hxx
│   │   │   ├── csdsadm.cxx
│   │   │   ├── dirs
│   │   │   └── libmain.cxx
│   │   ├── csadmin/
│   │   │   ├── appmgr/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── appmgr.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── types/
│   │   │   │   │   ├── idl/
│   │   │   │   │   │   ├── amsp.idl
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── proxy/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── uuid/
│   │   │   │   │   │   ├── gptuuid.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── appmgr.h
│   │   │   │   ├── appmgr.ini
│   │   │   │   ├── appmgr.reg
│   │   │   │   ├── cshelp.cpp
│   │   │   │   ├── cshelp.h
│   │   │   │   ├── csnapin.cpp
│   │   │   │   ├── csnapin.h
│   │   │   │   ├── data.cpp
│   │   │   │   ├── data.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── dmppkg.cxx
│   │   │   │   ├── dmppkg.h
│   │   │   │   ├── events.cpp
│   │   │   │   ├── folder.ico
│   │   │   │   ├── genpage.cpp
│   │   │   │   ├── genpage.h
│   │   │   │   ├── initdlg.cpp
│   │   │   │   ├── initdlg.h
│   │   │   │   ├── nodes16.bmp
│   │   │   │   ├── nodes32.bmp
│   │   │   │   ├── pkgdtl.cpp
│   │   │   │   ├── pkgdtl.h
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── resource.h
│   │   │   │   ├── safereg.cxx
│   │   │   │   ├── safereg.hxx
│   │   │   │   ├── snapin.cpp
│   │   │   │   ├── snapin.h
│   │   │   │   ├── snapin.rc
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── toolbar1.bmp
│   │   │   │   └── toolbar2.bmp
│   │   │   ├── cabinst/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cabinst.cxx
│   │   │   │   ├── cabinst.rc
│   │   │   │   └── dirs
│   │   │   ├── detect/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── basep.cxx
│   │   │   │   ├── cabfile.cxx
│   │   │   │   ├── darwin.cxx
│   │   │   │   ├── dirs
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── ptypes.cxx
│   │   │   │   ├── ptypes.hxx
│   │   │   │   ├── srdll.cxx
│   │   │   │   └── typelib.cxx
│   │   │   ├── detest/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── detest.rc
│   │   │   │   ├── main.cxx
│   │   │   │   └── precomp.hxx
│   │   │   ├── inc/
│   │   │   │   ├── appdict.hxx
│   │   │   │   ├── clsdict.hxx
│   │   │   │   ├── common.h
│   │   │   │   ├── dict.hxx
│   │   │   │   ├── iidict.hxx
│   │   │   │   ├── list.hxx
│   │   │   │   ├── message.hxx
│   │   │   │   ├── ndict.hxx
│   │   │   │   ├── pdict.hxx
│   │   │   │   ├── protos.h
│   │   │   │   └── regutil.hxx
│   │   │   ├── pcs/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── appdict.cxx
│   │   │   │   ├── classid.cxx
│   │   │   │   ├── clsdict.cxx
│   │   │   │   ├── dict.cxx
│   │   │   │   ├── dirs
│   │   │   │   ├── fileext.cxx
│   │   │   │   ├── iid.cxx
│   │   │   │   ├── iidict.cxx
│   │   │   │   ├── list.cxx
│   │   │   │   ├── message.cxx
│   │   │   │   ├── ndict.cxx
│   │   │   │   ├── pcs.cxx
│   │   │   │   ├── pdict.cxx
│   │   │   │   ├── pentry.cxx
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── progid.cxx
│   │   │   │   ├── regutil.cxx
│   │   │   │   ├── typelib.cxx
│   │   │   │   ├── updcs.cxx
│   │   │   │   └── util.cxx
│   │   │   ├── pcstest/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── main.cxx
│   │   │   │   ├── pcs.rc
│   │   │   │   └── precomp.hxx
│   │   │   ├── dirs
│   │   │   └── prochdr
│   │   ├── csdrt/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── csdrt.cxx
│   │   │   ├── csdrt.hxx
│   │   │   ├── csdrtad.cxx
│   │   │   ├── csdrtcat.cxx
│   │   │   ├── csdrtcmp.cxx
│   │   │   ├── csdrtgc.cxx
│   │   │   ├── csdrtprf.cxx
│   │   │   ├── csdrtprf.hxx
│   │   │   ├── dirs
│   │   │   └── readme.txt
│   │   ├── csinst/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── csinst.cxx
│   │   │   ├── csinst.rc
│   │   │   └── dirs
│   │   ├── cstore/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── catinfo.cxx
│   │   │   ├── catreg.cxx
│   │   │   ├── cclsacc.cxx
│   │   │   ├── cclsacc.hxx
│   │   │   ├── cclsto.cxx
│   │   │   ├── cclsto.hxx
│   │   │   ├── cclstor.cxx
│   │   │   ├── cclstor.hxx
│   │   │   ├── csacc.cxx
│   │   │   ├── csadm.def
│   │   │   ├── cscaten.cxx
│   │   │   ├── cscaten.hxx
│   │   │   ├── csds.cxx
│   │   │   ├── csdsadm.cxx
│   │   │   ├── csmain.cxx
│   │   │   ├── cstore.hxx
│   │   │   ├── cstore.rc
│   │   │   ├── csuser.cxx
│   │   │   ├── dirs
│   │   │   ├── install.cxx
│   │   │   └── libmain.cxx
│   │   ├── inc/
│   │   │   ├── cscommon.h
│   │   │   ├── cscons.h
│   │   │   └── csguid.h
│   │   ├── csdef.reg
│   │   ├── csschf.txt
│   │   └── dirs
│   ├── dbgexts/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dchannel.cxx
│   │   ├── dchannel.h
│   │   ├── dclscach.cxx
│   │   ├── dclscach.h
│   │   ├── dclsinfo.cxx
│   │   ├── ddllcach.cxx
│   │   ├── ddllcach.h
│   │   ├── derror.cxx
│   │   ├── dfileext.cxx
│   │   ├── dfilepat.cxx
│   │   ├── dinfolvl.cxx
│   │   ├── dinfolvl.h
│   │   ├── dipid.cxx
│   │   ├── dipid.h
│   │   ├── dirs
│   │   ├── dmoniker.cxx
│   │   ├── dmoniker.h
│   │   ├── doxid.cxx
│   │   ├── dpsclsid.cxx
│   │   ├── drot.cxx
│   │   ├── drot.h
│   │   ├── dshrdmem.h
│   │   ├── dstdid.cxx
│   │   ├── dstdid.h
│   │   ├── dtreatas.cxx
│   │   ├── dtreatas.h
│   │   ├── dvtbl.cxx
│   │   ├── ole.def
│   │   ├── ole.h
│   │   ├── ole.rc
│   │   ├── oleexts.cxx
│   │   └── util.cxx
│   ├── dcomss/
│   │   ├── actdbg/
│   │   │   ├── actdbg.hxx
│   │   │   ├── commands.cxx
│   │   │   ├── dump.cxx
│   │   │   ├── dump.hxx
│   │   │   ├── epts.c
│   │   │   ├── makefile
│   │   │   ├── memory.cxx
│   │   │   ├── memory.hxx
│   │   │   ├── miscdbg.cxx
│   │   │   ├── miscdbg.hxx
│   │   │   ├── rpcssext.def
│   │   │   ├── rpcssext.rc
│   │   │   └── sources
│   │   ├── dcomtest/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── ortest.c
│   │   │   ├── sources
│   │   │   ├── umisc.cxx
│   │   │   ├── umisc.h
│   │   │   ├── uor.acf
│   │   │   ├── uor.idl
│   │   │   └── uor.rc
│   │   ├── lib/
│   │   │   └── daytona/
│   │   │       └── sd-placeholder
│   │   ├── objex/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── hydra/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── shrmem/
│   │   │   │   ├── dcom95/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── base.hxx
│   │   │   │   │   ├── callid.cxx
│   │   │   │   │   ├── callid.hxx
│   │   │   │   │   ├── detach.hxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dsa.cxx
│   │   │   │   │   ├── dsa.hxx
│   │   │   │   │   ├── epts.c
│   │   │   │   │   ├── gentable.cxx
│   │   │   │   │   ├── gentable.hxx
│   │   │   │   │   ├── globals.cxx
│   │   │   │   │   ├── globals.hxx
│   │   │   │   │   ├── iface.cxx
│   │   │   │   │   ├── linklist.cxx
│   │   │   │   │   ├── linklist.hxx
│   │   │   │   │   ├── manager.cxx
│   │   │   │   │   ├── mid.cxx
│   │   │   │   │   ├── mid.hxx
│   │   │   │   │   ├── misc.cxx
│   │   │   │   │   ├── misc.hxx
│   │   │   │   │   ├── mutex.cxx
│   │   │   │   │   ├── mutex.hxx
│   │   │   │   │   ├── objex.cxx
│   │   │   │   │   ├── oxid.cxx
│   │   │   │   │   ├── oxid.hxx
│   │   │   │   │   ├── process.cxx
│   │   │   │   │   ├── process.hxx
│   │   │   │   │   ├── refobj.hxx
│   │   │   │   │   ├── scmfuns.cxx
│   │   │   │   │   ├── scmfuns.hxx
│   │   │   │   │   ├── set.cxx
│   │   │   │   │   ├── set.hxx
│   │   │   │   │   ├── string.cxx
│   │   │   │   │   ├── string.hxx
│   │   │   │   │   └── time.hxx
│   │   │   │   ├── remote/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── bridge.cxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── remote.cxx
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── chicago.inc
│   │   │   │   ├── daytona.inc
│   │   │   │   ├── dcomss.h
│   │   │   │   ├── dirs
│   │   │   │   ├── intor.hxx
│   │   │   │   ├── or.h
│   │   │   │   ├── or.hxx
│   │   │   │   └── smemor.hxx
│   │   │   ├── blist.cxx
│   │   │   ├── blist.hxx
│   │   │   ├── callid.cxx
│   │   │   ├── callid.hxx
│   │   │   ├── coid.hxx
│   │   │   ├── coxid.hxx
│   │   │   ├── cset.hxx
│   │   │   ├── dirs
│   │   │   ├── gentable.cxx
│   │   │   ├── gentable.hxx
│   │   │   ├── idtable.hxx
│   │   │   ├── inc.hxx
│   │   │   ├── list.hxx
│   │   │   ├── locks.cxx
│   │   │   ├── locks.hxx
│   │   │   ├── manager.cxx
│   │   │   ├── mid.cxx
│   │   │   ├── mid.hxx
│   │   │   ├── misc.cxx
│   │   │   ├── misc.hxx
│   │   │   ├── objex.cxx
│   │   │   ├── or.h
│   │   │   ├── or.hxx
│   │   │   ├── orclnt.cxx
│   │   │   ├── orsvr.cxx
│   │   │   ├── plist.cxx
│   │   │   ├── plist.hxx
│   │   │   ├── process.cxx
│   │   │   ├── process.hxx
│   │   │   ├── refobj.hxx
│   │   │   ├── soid.hxx
│   │   │   ├── sources.inc
│   │   │   ├── soxid.hxx
│   │   │   ├── sset.hxx
│   │   │   ├── string.cxx
│   │   │   ├── string.hxx
│   │   │   ├── time.hxx
│   │   │   ├── token.cxx
│   │   │   ├── token.hxx
│   │   │   └── worker.cxx
│   │   ├── olescm/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── guidtbl.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── w95.cxx
│   │   │   │   ├── wclass.cxx
│   │   │   │   ├── wlaunch.cxx
│   │   │   │   └── wlock.hxx
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── hydra/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── act.hxx
│   │   │   ├── activate.cxx
│   │   │   ├── activate.hxx
│   │   │   ├── actmisc.cxx
│   │   │   ├── actmisc.hxx
│   │   │   ├── addrrefresh.cxx
│   │   │   ├── addrrefresh.hxx
│   │   │   ├── class.cxx
│   │   │   ├── class.hxx
│   │   │   ├── clsid.cxx
│   │   │   ├── clsid.hxx
│   │   │   ├── dbgprt.cxx
│   │   │   ├── dbgprt.hxx
│   │   │   ├── dfsext.cxx
│   │   │   ├── dirs
│   │   │   ├── dscmif.cxx
│   │   │   ├── dscmif.hxx
│   │   │   ├── events.cxx
│   │   │   ├── events.hxx
│   │   │   ├── excladdr.cxx
│   │   │   ├── excladdr.hxx
│   │   │   ├── execclt.cxx
│   │   │   ├── execclt.hxx
│   │   │   ├── guidtbl.cxx
│   │   │   ├── guidtbl.hxx
│   │   │   ├── install.cxx
│   │   │   ├── launch.cxx
│   │   │   ├── mach.cxx
│   │   │   ├── mach.hxx
│   │   │   ├── macif.cxx
│   │   │   ├── net.cxx
│   │   │   ├── net.hxx
│   │   │   ├── registry.cxx
│   │   │   ├── registry.hxx
│   │   │   ├── remact.cxx
│   │   │   ├── remact.hxx
│   │   │   ├── remactif.cxx
│   │   │   ├── remactif.hxx
│   │   │   ├── remactpx.cxx
│   │   │   ├── remsysif.cxx
│   │   │   ├── rotif.cxx
│   │   │   ├── rotif.hxx
│   │   │   ├── rpcalloc.cxx
│   │   │   ├── scmhash.cxx
│   │   │   ├── scmhash.hxx
│   │   │   ├── scmif.cxx
│   │   │   ├── scminfo.cxx
│   │   │   ├── scminfo.hxx
│   │   │   ├── scmrot.cxx
│   │   │   ├── scmrot.hxx
│   │   │   ├── scmstage.cxx
│   │   │   ├── scmstage.hxx
│   │   │   ├── scmsvc.cxx
│   │   │   ├── secdesc.cxx
│   │   │   ├── secdesc.hxx
│   │   │   ├── security.cxx
│   │   │   ├── security.hxx
│   │   │   ├── servers.cxx
│   │   │   ├── servers.hxx
│   │   │   ├── sources.inc
│   │   │   ├── srothint.cxx
│   │   │   ├── srothint.hxx
│   │   │   ├── stub_irot_s.c
│   │   │   ├── stub_objsrv_c.c
│   │   │   ├── stub_privact_s.c
│   │   │   ├── stub_scm_s.c
│   │   │   ├── stub_scm_z.c
│   │   │   ├── stub_srgtprot_s.c
│   │   │   ├── surrogat.cxx
│   │   │   ├── surrogat.hxx
│   │   │   ├── winsta.cxx
│   │   │   └── winsta.hxx
│   │   ├── wrapper/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── rpcss.cxx
│   │   │   │   ├── rpcss.prf
│   │   │   │   ├── rtl.c
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── rpcss.prf
│   │   │   │   └── sources
│   │   │   ├── hydra/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dcomss.def
│   │   │   ├── dcomss.rc
│   │   │   ├── dirs
│   │   │   ├── epts.c
│   │   │   ├── sap.h
│   │   │   ├── sources.inc
│   │   │   └── start.cxx
│   │   ├── dcomss.h
│   │   └── dirs
│   ├── dll/
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── ole32.pds
│   │   │   ├── ole32.prf
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── ole32.prf
│   │   │   └── sources
│   │   ├── hydra/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dcopy_c.cur
│   │   ├── default.ico
│   │   ├── dirs
│   │   ├── dlink_c.cur
│   │   ├── dmove_c.cur
│   │   ├── dnone_c.cur
│   │   ├── ole.ico
│   │   ├── ole2w32.rc
│   │   ├── ole32.def
│   │   ├── progress.dlg
│   │   ├── scopy_c.cur
│   │   ├── slink_c.cur
│   │   ├── smove_c.cur
│   │   └── sources.inc
│   ├── dllhost/
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dllhst3g/
│   │   │   ├── assert.c
│   │   │   ├── dllhost.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── csrgt.cxx
│   │   ├── csrgt.hxx
│   │   ├── debug.cxx
│   │   ├── debug.hxx
│   │   ├── dirs
│   │   ├── dllhost.rc
│   │   ├── srgtdeb.hxx
│   │   ├── surrogat.cxx
│   │   └── surrogat.hxx
│   ├── idl/
│   │   ├── internal/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── hydra/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── apart.idl
│   │   │   ├── buffer.idl
│   │   │   ├── comhndl.h
│   │   │   ├── custmact.acf
│   │   │   ├── custmact.idl
│   │   │   ├── custmact_c_wrap.c
│   │   │   ├── dirs
│   │   │   ├── dscm.idl
│   │   │   ├── forward.acf
│   │   │   ├── forward.idl
│   │   │   ├── getif.idl
│   │   │   ├── host.idl
│   │   │   ├── irot.acf
│   │   │   ├── irot.idl
│   │   │   ├── lclor.acf
│   │   │   ├── lclor.idl
│   │   │   ├── makefile.inc
│   │   │   ├── multqi.idl
│   │   │   ├── objsrv.acf
│   │   │   ├── objsrv.idl
│   │   │   ├── odeth.acf
│   │   │   ├── odeth.idl
│   │   │   ├── oleprv.h
│   │   │   ├── oleprv.idl
│   │   │   ├── orcb.acf
│   │   │   ├── orcb.idl
│   │   │   ├── resolve.acf
│   │   │   ├── resolve.idl
│   │   │   ├── scm.acf
│   │   │   ├── scm.idl
│   │   │   ├── serializ.idl
│   │   │   ├── sources.inc
│   │   │   ├── srgtprot.acf
│   │   │   ├── srgtprot.idl
│   │   │   └── srvhdl.idl
│   │   ├── private/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── hydra/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── activate.idl
│   │   │   ├── asrtcfg.idl
│   │   │   ├── callobj.full.idl
│   │   │   ├── catalog.idl
│   │   │   ├── contxt.idl
│   │   │   ├── dirs
│   │   │   ├── iface.idl
│   │   │   ├── makefile.inc
│   │   │   ├── partitions.idl
│   │   │   ├── privact.idl
│   │   │   ├── privguid.c
│   │   │   ├── sources.inc
│   │   │   └── unisrgt.idl
│   │   ├── public/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── objex.acf
│   │   │   ├── objex.idl
│   │   │   ├── remact.acf
│   │   │   ├── remact.idl
│   │   │   ├── remunk.idl
│   │   │   └── sources.inc
│   │   └── dirs
│   ├── ih/
│   │   ├── chicago/
│   │   │   └── verolerc.h
│   │   ├── alocdbg.h
│   │   ├── apcompat.hxx
│   │   ├── chicole.reg
│   │   ├── clsctx.hxx
│   │   ├── debug.h
│   │   ├── dragopt.h
│   │   ├── exports.hxx
│   │   ├── getif.hxx
│   │   ├── hkldinp.h
│   │   ├── hklogevt.h
│   │   ├── hkole32.h
│   │   ├── hkole32x.h
│   │   ├── hkoleobj.h
│   │   ├── hkregkey.h
│   │   ├── hkunkex.h
│   │   ├── ictsguid.h
│   │   ├── itrkmnk.hxx
│   │   ├── lockperf.hxx
│   │   ├── log.hxx
│   │   ├── map_kv.h
│   │   ├── map_up.h
│   │   ├── memapi.hxx
│   │   ├── nt1ole.reg
│   │   ├── nt2ole.reg
│   │   ├── ole1cls.h
│   │   ├── ole2com.h
│   │   ├── ole2sp.h
│   │   ├── ole2ver.h
│   │   ├── olecoll.h
│   │   ├── olepfn.hxx
│   │   ├── olerem.h
│   │   ├── olesem.hxx
│   │   ├── oletemp.h
│   │   ├── osift.hxx
│   │   ├── perfmnce.hxx
│   │   ├── plex.h
│   │   ├── privguid.h
│   │   ├── privoa.h
│   │   ├── resource.h
│   │   ├── rothint.hxx
│   │   ├── rwlock.hxx
│   │   ├── stackwlk.hxx
│   │   ├── stdcf.hxx
│   │   ├── stdidx.h
│   │   ├── stkswtch.h
│   │   ├── thkreg.h
│   │   ├── thunkapi.hxx
│   │   ├── tls.h
│   │   ├── trace.hxx
│   │   ├── userapis.h
│   │   ├── utils.h
│   │   ├── utstream.h
│   │   ├── valid.h
│   │   ├── verole.h
│   │   ├── widewrap.h
│   │   └── wx86grpa.hxx
│   ├── ilib/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── compob32.def
│   │   ├── depend.mk
│   │   ├── dirs
│   │   ├── filelist.mk
│   │   ├── makefile
│   │   ├── ole232xx.def
│   │   ├── ole2pr32.def
│   │   ├── pass0.mk
│   │   ├── readme.txt
│   │   ├── sources.inc
│   │   ├── storag32.def
│   │   └── uuidole.cxx
│   ├── iprop/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── iprop.def
│   │   └── iprop.rc
│   ├── log/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── log.cxx
│   │   └── sources.inc
│   ├── ole232/
│   │   ├── advise/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daholder.cpp
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── makefile
│   │   │   ├── oaholder.cpp
│   │   │   └── sources.inc
│   │   ├── base/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── api.cpp
│   │   │   ├── create.cpp
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── lockbyte.cpp
│   │   │   ├── makefile
│   │   │   ├── memstm.cpp
│   │   │   ├── ole2.cpp
│   │   │   ├── privstm.cpp
│   │   │   └── sources.inc
│   │   ├── cache/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cachenod.cpp
│   │   │   ├── dacache.cpp
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── enumtors.cpp
│   │   │   ├── enumtors.h
│   │   │   ├── filelist.mk
│   │   │   ├── makefile
│   │   │   ├── olecache.cpp
│   │   │   └── sources.inc
│   │   ├── clipbrd/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── clipapi.cpp
│   │   │   ├── clipbrd.cpp
│   │   │   ├── clipdata.cpp
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── makefile
│   │   │   └── sources.inc
│   │   ├── debug/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cdebug.cpp
│   │   │   ├── dbgdump.cpp
│   │   │   ├── debapi.cxx
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── dstream.cpp
│   │   │   ├── filelist.mk
│   │   │   ├── makefile
│   │   │   └── sources.inc
│   │   ├── doc/
│   │   │   ├── autolink.txt
│   │   │   ├── olesize.txt
│   │   │   ├── preraid.txt
│   │   │   └── tracegrm.txt
│   │   ├── drag/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── dmsgfltr.h
│   │   │   ├── drag.cpp
│   │   │   ├── filelist.mk
│   │   │   ├── ido.cpp
│   │   │   ├── makefile
│   │   │   └── sources.inc
│   │   ├── inc/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── array.hxx
│   │   │   ├── cachenod.h
│   │   │   ├── clipbrd.h
│   │   │   ├── clipdata.h
│   │   │   ├── create.h
│   │   │   ├── dacache.h
│   │   │   ├── daholder.h
│   │   │   ├── dbgdump.h
│   │   │   ├── dbgexts.h
│   │   │   ├── dirs
│   │   │   ├── drag.h
│   │   │   ├── dstream.h
│   │   │   ├── emf.h
│   │   │   ├── empty.cxx
│   │   │   ├── enumgen.h
│   │   │   ├── fetcenum.h
│   │   │   ├── gen.h
│   │   │   ├── le2int.h
│   │   │   ├── map_dwdw.h
│   │   │   ├── map_lp.h
│   │   │   ├── map_uhw.h
│   │   │   ├── memstm.h
│   │   │   ├── mf.h
│   │   │   ├── oaholder.h
│   │   │   ├── olecache.h
│   │   │   ├── olepres.h
│   │   │   ├── ostm2stg.h
│   │   │   ├── qd2gdi.h
│   │   │   ├── reterr.h
│   │   │   └── sources.inc
│   │   ├── inplace/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── inplace.cpp
│   │   │   ├── inplace.h
│   │   │   ├── makefile
│   │   │   └── sources.inc
│   │   ├── ole1/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ddecnvrt.cpp
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── makefile
│   │   │   ├── ostm2stg.cpp
│   │   │   └── sources.inc
│   │   ├── stdimpl/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── clthndlr.cpp
│   │   │   ├── clthndlr.h
│   │   │   ├── defcf.cpp
│   │   │   ├── defcf.h
│   │   │   ├── defhndlr.cpp
│   │   │   ├── defhndlr.h
│   │   │   ├── deflink.cpp
│   │   │   ├── deflink.h
│   │   │   ├── defsrv.cpp
│   │   │   ├── defutil.cpp
│   │   │   ├── defutil.h
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── emf.cpp
│   │   │   ├── filelist.mk
│   │   │   ├── gen.cpp
│   │   │   ├── icon.cpp
│   │   │   ├── icon.h
│   │   │   ├── makefile
│   │   │   ├── mf.cpp
│   │   │   ├── olereg.cpp
│   │   │   ├── oleregpv.h
│   │   │   ├── oregfmt.cpp
│   │   │   ├── oregverb.cpp
│   │   │   ├── sources.inc
│   │   │   ├── srvhndlr.cpp
│   │   │   └── srvhndlr.h
│   │   ├── util/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── convert.cpp
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   ├── global.cpp
│   │   │   ├── makefile
│   │   │   ├── map_kv.cpp
│   │   │   ├── ole2util.cpp
│   │   │   ├── plex.cpp
│   │   │   ├── sources.inc
│   │   │   ├── utils.cpp
│   │   │   └── utstream.cpp
│   │   ├── dirs
│   │   ├── filelist.mk
│   │   ├── makefile
│   │   ├── ole.mk
│   │   └── precomp2.inc
│   ├── olecnfg/
│   │   ├── clshive.c
│   │   ├── main.c
│   │   ├── makefile
│   │   ├── olecnfg.c
│   │   ├── olecnfg.h
│   │   ├── olecnfg.rc
│   │   ├── sid.c
│   │   ├── sources
│   │   ├── treemgmt.c
│   │   └── uenv.h
│   ├── olecnv32/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   ├── olecnv32.src
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── olecnv32.src
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── olecnv32.src
│   │   │   └── sources
│   │   ├── api.c
│   │   ├── api.h
│   │   ├── bufio.c
│   │   ├── bufio.h
│   │   ├── cache.c
│   │   ├── cache.h
│   │   ├── dirs
│   │   ├── error.c
│   │   ├── error.h
│   │   ├── filesys.h
│   │   ├── gdiprim.c
│   │   ├── gdiprim.h
│   │   ├── getdata.c
│   │   ├── getdata.h
│   │   ├── headers.c
│   │   ├── olecnv32.rc
│   │   ├── qd2gdi.h
│   │   ├── qdcoment.i
│   │   ├── qdopcode.i
│   │   ├── quickdrw.c
│   │   ├── quickdrw.h
│   │   ├── readme.txt
│   │   └── toolbox.h
│   ├── oledbg/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   ├── oledbg.def
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   ├── oledbg.def
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── oledbg.def
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── oledbg.cxx
│   │   ├── oledbg.h
│   │   └── sources.inc
│   ├── oleprx32/
│   │   ├── idl/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mega.idl
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mega.idl
│   │   │   │   ├── prop.idl
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mega.idl
│   │   │   │   ├── prop.idl
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── proxy/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── prop_x.c
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── prop_x.c
│   │   │   │   └── sources
│   │   │   ├── bitmap.cxx
│   │   │   ├── bstr.cxx
│   │   │   ├── call_as.c
│   │   │   ├── carefulreader.hxx
│   │   │   ├── clipformat.cxx
│   │   │   ├── dirs
│   │   │   ├── hglobal.cxx
│   │   │   ├── hpalette.cxx
│   │   │   ├── mega.h
│   │   │   ├── metafile.cxx
│   │   │   ├── oleprx32.def
│   │   │   ├── pipes.cxx
│   │   │   ├── pipes.hxx
│   │   │   ├── prop.h
│   │   │   ├── remunkps.cxx
│   │   │   ├── remunkps.hxx
│   │   │   ├── snb.cxx
│   │   │   ├── sources.inc
│   │   │   ├── stdrpc.hxx
│   │   │   ├── stgmedium.cxx
│   │   │   ├── transmit.cxx
│   │   │   ├── transmit.h
│   │   │   └── transmit.hxx
│   │   ├── dirs
│   │   └── makefil0
│   ├── olethunk/
│   │   ├── bin16/
│   │   │   ├── makefile
│   │   │   ├── ole2disp.dll
│   │   │   ├── ole2disp.map
│   │   │   ├── ole2disp.sym
│   │   │   ├── ole2disp.txt
│   │   │   ├── ole2nls.dll
│   │   │   ├── ole2nls.map
│   │   │   ├── ole2nls.sym
│   │   │   ├── ole2prox.dll
│   │   │   ├── sources
│   │   │   ├── stdole.tlb
│   │   │   ├── typelib.dll
│   │   │   ├── typelib.map
│   │   │   └── typelib.sym
│   │   ├── bin16.cht/
│   │   │   ├── makefile
│   │   │   ├── ole2disp.dll
│   │   │   ├── ole2disp.map
│   │   │   ├── ole2disp.sym
│   │   │   ├── ole2nls.dll
│   │   │   ├── ole2nls.map
│   │   │   ├── ole2nls.sym
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── debnot/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win32/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── assert.cxx
│   │   │   ├── dirs
│   │   │   ├── dprintf.c
│   │   │   ├── dprintf.h
│   │   │   ├── output.c
│   │   │   ├── printf.h
│   │   │   ├── sprintf.c
│   │   │   ├── w4io.h
│   │   │   └── win16.mk
│   │   ├── h/
│   │   │   ├── apilist.hxx
│   │   │   ├── call32.hxx
│   │   │   ├── interop.hxx
│   │   │   ├── io16.h
│   │   │   ├── obj16.hxx
│   │   │   ├── stksw.hxx
│   │   │   ├── wow16fn.h
│   │   │   └── wow32fn.h
│   │   ├── ole16/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── coll/
│   │   │   │   ├── array_fv.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── map_kv.cxx
│   │   │   │   └── plex.cxx
│   │   │   ├── compobj/
│   │   │   │   ├── assrtdlg.h
│   │   │   │   ├── call32.cxx
│   │   │   │   ├── clstub16.cxx
│   │   │   │   ├── comdthk.c
│   │   │   │   ├── comguid.cxx
│   │   │   │   ├── comlocal.cxx
│   │   │   │   ├── comlocal.hxx
│   │   │   │   ├── compobj.cxx
│   │   │   │   ├── compobj.def
│   │   │   │   ├── compobj.rc
│   │   │   │   ├── cpkt.cxx
│   │   │   │   ├── dlltable.cxx
│   │   │   │   ├── dlltable.h
│   │   │   │   ├── etask.cxx
│   │   │   │   ├── go1632pr.cxx
│   │   │   │   ├── go1632pr.hxx
│   │   │   │   ├── headers.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── memctx.cxx
│   │   │   │   ├── rpc16.cxx
│   │   │   │   ├── rpc16.hxx
│   │   │   │   ├── stdalloc.cxx
│   │   │   │   └── valid.cxx
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── chicago/
│   │   │   │   │   └── verinfo.h
│   │   │   │   ├── array_fv.h
│   │   │   │   ├── assert.h
│   │   │   │   ├── cmacros.inc
│   │   │   │   ├── cmacs.h
│   │   │   │   ├── cobjps.h
│   │   │   │   ├── coguid.h
│   │   │   │   ├── commdlg.h
│   │   │   │   ├── compobj.h
│   │   │   │   ├── cosegs.h
│   │   │   │   ├── ctype.h
│   │   │   │   ├── ddesegs.h
│   │   │   │   ├── debnot.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── dlgs.h
│   │   │   │   ├── dos.h
│   │   │   │   ├── dvobj.h
│   │   │   │   ├── enumfetc.h
│   │   │   │   ├── etask.hxx
│   │   │   │   ├── initguid.h
│   │   │   │   ├── limits.h
│   │   │   │   ├── lrpcmon.h
│   │   │   │   ├── malloc.h
│   │   │   │   ├── map_htsk.h
│   │   │   │   ├── map_kv.h
│   │   │   │   ├── math.h
│   │   │   │   ├── memctx.hxx
│   │   │   │   ├── memory.h
│   │   │   │   ├── moniker.h
│   │   │   │   ├── monsegs.h
│   │   │   │   ├── ole1cls.h
│   │   │   │   ├── ole2.h
│   │   │   │   ├── ole2anac.h
│   │   │   │   ├── ole2dbg.h
│   │   │   │   ├── ole2int.h
│   │   │   │   ├── ole2segs.h
│   │   │   │   ├── ole2sp.h
│   │   │   │   ├── ole2ui.h
│   │   │   │   ├── ole2ver.h
│   │   │   │   ├── olecoll.h
│   │   │   │   ├── oleguid.h
│   │   │   │   ├── olemem.h
│   │   │   │   ├── olerem.h
│   │   │   │   ├── olestd.h
│   │   │   │   ├── plex.h
│   │   │   │   ├── privguid.h
│   │   │   │   ├── prxsegs.h
│   │   │   │   ├── reterr.h
│   │   │   │   ├── scode.h
│   │   │   │   ├── shellapi.h
│   │   │   │   ├── stdarg.h
│   │   │   │   ├── stdio.h
│   │   │   │   ├── stdlib.h
│   │   │   │   ├── storage.h
│   │   │   │   ├── string.h
│   │   │   │   ├── taskmap.h
│   │   │   │   ├── tchar.h
│   │   │   │   ├── testmess.h
│   │   │   │   ├── toolhelp.h
│   │   │   │   ├── utils.h
│   │   │   │   ├── utstream.h
│   │   │   │   ├── valid.h
│   │   │   │   ├── ver.h
│   │   │   │   ├── verinfo.h
│   │   │   │   └── windows.h
│   │   │   ├── lib/
│   │   │   │   ├── ldllcew.lib
│   │   │   │   ├── libw.lib
│   │   │   │   ├── llibcdll.lib
│   │   │   │   ├── llibcew.lib
│   │   │   │   ├── llibcewq.lib
│   │   │   │   ├── loleuic.lib
│   │   │   │   ├── loleuicd.lib
│   │   │   │   ├── makefile
│   │   │   │   ├── sdllcew.lib
│   │   │   │   ├── shell.lib
│   │   │   │   ├── slibcew.lib
│   │   │   │   └── slibcewq.lib
│   │   │   ├── ole2/
│   │   │   │   ├── cdebug.cxx
│   │   │   │   ├── default.ico
│   │   │   │   ├── dragcopy.cur
│   │   │   │   ├── draglink.cur
│   │   │   │   ├── dragmove.cur
│   │   │   │   ├── dragnone.cur
│   │   │   │   ├── headers.cxx
│   │   │   │   ├── icon.cxx
│   │   │   │   ├── icon.h
│   │   │   │   ├── inplace.cxx
│   │   │   │   ├── inplace.h
│   │   │   │   ├── lockbyte.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── memstm.cxx
│   │   │   │   ├── memstm.h
│   │   │   │   ├── mondthk.c
│   │   │   │   ├── ole2.cxx
│   │   │   │   ├── ole2.def
│   │   │   │   ├── ole2.rc
│   │   │   │   ├── ole2dthk.c
│   │   │   │   ├── ole2guid.cxx
│   │   │   │   ├── ole2lcl.cxx
│   │   │   │   ├── ole2splt.cxx
│   │   │   │   ├── scrlcopy.cur
│   │   │   │   ├── scrllink.cur
│   │   │   │   └── scrlmove.cur
│   │   │   ├── storage/
│   │   │   │   ├── headers.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── stgdthk.c
│   │   │   │   ├── storage.c
│   │   │   │   ├── storage.def
│   │   │   │   └── storage.rc
│   │   │   ├── tools/
│   │   │   │   ├── c1.err
│   │   │   │   ├── c13216.exe
│   │   │   │   ├── c1xx3216.exe
│   │   │   │   ├── c23.err
│   │   │   │   ├── c23216.exe
│   │   │   │   ├── c23pcd.exe
│   │   │   │   ├── c33216.exe
│   │   │   │   ├── cl.def
│   │   │   │   ├── cl.err
│   │   │   │   ├── cl.msg
│   │   │   │   ├── cl16.exe
│   │   │   │   ├── cvpack.exe
│   │   │   │   ├── exehdr.exe
│   │   │   │   ├── h2inc.exe
│   │   │   │   ├── hdr.exe
│   │   │   │   ├── implib.exe
│   │   │   │   ├── interop.reg
│   │   │   │   ├── lib16.exe
│   │   │   │   ├── link16.exe
│   │   │   │   ├── mapsym.exe
│   │   │   │   ├── mapsym32.exe
│   │   │   │   ├── masm.exe
│   │   │   │   ├── ms32em87.dll
│   │   │   │   ├── ms32krnl.dll
│   │   │   │   ├── mspdb41.dll
│   │   │   │   ├── ole1632.bat
│   │   │   │   ├── rc16.exe
│   │   │   │   ├── rc_chic.exe
│   │   │   │   ├── rcqq.err
│   │   │   │   ├── rcqq.exe
│   │   │   │   ├── vclink.exe
│   │   │   │   ├── vcpack.exe
│   │   │   │   └── winstub.exe
│   │   │   ├── utest/
│   │   │   │   ├── basic/
│   │   │   │   │   ├── base16.cxx
│   │   │   │   │   ├── base16.def
│   │   │   │   │   └── makefile
│   │   │   │   └── triv/
│   │   │   │       ├── makefile
│   │   │   │       ├── triv.cxx
│   │   │   │       └── triv.def
│   │   │   ├── dirs
│   │   │   ├── makefil0
│   │   │   └── makefile.inc
│   │   ├── olethk32/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   ├── olethk32.def
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── olethk32.def
│   │   │   │   └── sources.chi
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── olethk32.def
│   │   │   │   └── sources
│   │   │   ├── alias.cxx
│   │   │   ├── alias.hxx
│   │   │   ├── apinot.cxx
│   │   │   ├── apinot.hxx
│   │   │   ├── cthkmgr.cxx
│   │   │   ├── cthkmgr.hxx
│   │   │   ├── dbgapi.cxx
│   │   │   ├── dbgint.cxx
│   │   │   ├── dbginv.hxx
│   │   │   ├── dbgitbl.cxx
│   │   │   ├── dirs
│   │   │   ├── dllentry.cxx
│   │   │   ├── fntomthd.cxx
│   │   │   ├── freelist.cxx
│   │   │   ├── freelist.hxx
│   │   │   ├── headers.cxx
│   │   │   ├── heap.cxx
│   │   │   ├── ichannel.cxx
│   │   │   ├── iidtothi.cxx
│   │   │   ├── inv16.cxx
│   │   │   ├── inv16.hxx
│   │   │   ├── inv32.cxx
│   │   │   ├── map_dwp.h
│   │   │   ├── map_kv.cxx
│   │   │   ├── map_kv.h
│   │   │   ├── map_kv.hxx
│   │   │   ├── mmodel.cxx
│   │   │   ├── mmodel.hxx
│   │   │   ├── nest.hxx
│   │   │   ├── olethk32.cxx
│   │   │   ├── olethk32.hxx
│   │   │   ├── olethk32.rc
│   │   │   ├── plex.cxx
│   │   │   ├── plex.h
│   │   │   ├── stalloc.cxx
│   │   │   ├── stalloc.hxx
│   │   │   ├── struct16.hxx
│   │   │   ├── tc1632.cxx
│   │   │   ├── the.hxx
│   │   │   ├── thi.hxx
│   │   │   ├── thkmgr.cxx
│   │   │   ├── thkmgr.hxx
│   │   │   ├── thop.hxx
│   │   │   ├── thop16.cxx
│   │   │   ├── thop32.cxx
│   │   │   ├── thopapi.hxx
│   │   │   ├── thopiint.cxx
│   │   │   ├── thopint.hxx
│   │   │   ├── thopsapi.cxx
│   │   │   ├── thopsint.cxx
│   │   │   ├── thoputil.cxx
│   │   │   ├── thoputil.hxx
│   │   │   ├── thtblapi.cxx
│   │   │   ├── thtblint.cxx
│   │   │   ├── tlsthk.cxx
│   │   │   ├── tlsthk.hxx
│   │   │   ├── vtblapi.cxx
│   │   │   ├── vtblifn.cxx
│   │   │   └── vtblint.cxx
│   │   ├── thc/
│   │   │   ├── thc/
│   │   │   │   ├── depend.mk
│   │   │   │   ├── filelist.mk
│   │   │   │   ├── flex.exe
│   │   │   │   ├── gen.c
│   │   │   │   ├── gen.h
│   │   │   │   ├── grammar.y
│   │   │   │   ├── lexer.l
│   │   │   │   ├── main.c
│   │   │   │   ├── main.h
│   │   │   │   ├── makefil0
│   │   │   │   ├── makefile
│   │   │   │   ├── myypars.c
│   │   │   │   ├── op.c
│   │   │   │   ├── op.h
│   │   │   │   ├── skeleton.flx
│   │   │   │   ├── sources
│   │   │   │   ├── special.c
│   │   │   │   ├── special.h
│   │   │   │   ├── split.cmd
│   │   │   │   ├── type.c
│   │   │   │   ├── type.h
│   │   │   │   └── yacc.exe
│   │   │   ├── thpp/
│   │   │   │   ├── cobjps.h
│   │   │   │   ├── coguid.h
│   │   │   │   ├── compobj.h
│   │   │   │   ├── config.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── dvobj.h
│   │   │   │   ├── extens.h
│   │   │   │   ├── filelist.mk
│   │   │   │   ├── initguid.h
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── moniker.h
│   │   │   │   ├── ole1cls.h
│   │   │   │   ├── ole2.h
│   │   │   │   ├── ole2dbg.h
│   │   │   │   ├── ole2ver.h
│   │   │   │   ├── oleguid.h
│   │   │   │   ├── scode.h
│   │   │   │   ├── storage.h
│   │   │   │   └── valid.h
│   │   │   ├── thsplit/
│   │   │   │   ├── depend.mk
│   │   │   │   ├── filelist.mk
│   │   │   │   ├── makefile
│   │   │   │   └── thsplit.c
│   │   │   └── readme.txt
│   │   ├── tools/
│   │   │   ├── clschk/
│   │   │   │   ├── classchk.cxx
│   │   │   │   ├── classchk.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── infolvl/
│   │   │   │   ├── infolvl.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── rotdump/
│   │   │   │   ├── makefile
│   │   │   │   ├── rotdump.cxx
│   │   │   │   └── sources
│   │   │   ├── upknown/
│   │   │   │   ├── makefile
│   │   │   │   ├── olethunk.bat
│   │   │   │   ├── sources
│   │   │   │   └── upknown.c
│   │   │   └── zapknown/
│   │   │       ├── makefile
│   │   │       ├── sources
│   │   │       └── zapknown.c
│   │   ├── utest/
│   │   │   └── simple/
│   │   │       ├── makefile
│   │   │       ├── simple.c
│   │   │       ├── simple.def
│   │   │       ├── simple.h
│   │   │       └── simple.rc
│   │   ├── dirs
│   │   └── makefil0
│   ├── oleui/
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   ├── sources.chi
│   │   │   ├── util.cpp
│   │   │   └── virtreg.cpp
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── res/
│   │   │   ├── olecnfg.ico
│   │   │   └── olecnfg.rc2
│   │   ├── bitmap1.bmp
│   │   ├── bitmap2.bmp
│   │   ├── clspsht.cpp
│   │   ├── clspsht.h
│   │   ├── cnfgdlg.h
│   │   ├── cnfgpsht.cpp
│   │   ├── cnfgpsht.h
│   │   ├── creg.cpp
│   │   ├── creg.h
│   │   ├── cstrings.cpp
│   │   ├── cstrings.h
│   │   ├── datapkt.cpp
│   │   ├── datapkt.h
│   │   ├── dcomcnfg.cpp
│   │   ├── dcomcnfg.rc
│   │   ├── defprot.cpp
│   │   ├── defprot.h
│   │   ├── dirs
│   │   ├── epoptppg.cpp
│   │   ├── epoptppg.h
│   │   ├── epprops.cpp
│   │   ├── epprops.h
│   │   ├── inetppg.cpp
│   │   ├── inetppg.h
│   │   ├── locppg.cpp
│   │   ├── locppg.h
│   │   ├── network16.ico
│   │   ├── netwrk16.ico
│   │   ├── newsrvr.cpp
│   │   ├── newsrvr.h
│   │   ├── olecnfg.cpp
│   │   ├── olecnfg.h
│   │   ├── olecnfg.hlp
│   │   ├── olecnfg.hpj
│   │   ├── olecnfg.ico
│   │   ├── olecnfg.mak
│   │   ├── olecnfg.rc
│   │   ├── olecnfg.rtf
│   │   ├── oleui.cpp
│   │   ├── oleui.rc
│   │   ├── resource.h
│   │   ├── srvppg.cpp
│   │   ├── srvppg.h
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── types.h
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── version.txt
│   │   ├── virtreg.cpp
│   │   └── virtreg.h
│   ├── stdclass/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   └── stdclass.cxx
│   ├── stg/
│   │   ├── async/
│   │   │   ├── debug/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources.chi
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── assert.cxx
│   │   │   │   ├── dirs
│   │   │   │   ├── dprintf.c
│   │   │   │   ├── dprintf.h
│   │   │   │   ├── eqguid.cxx
│   │   │   │   ├── output.c
│   │   │   │   ├── printf.c
│   │   │   │   ├── printf.h
│   │   │   │   ├── sprintf.c
│   │   │   │   ├── w4io.h
│   │   │   │   └── wsprintf.c
│   │   │   ├── dfsetup/
│   │   │   │   ├── dfsetup.cxx
│   │   │   │   ├── dfsetup.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── sources.inc
│   │   │   ├── dftool/
│   │   │   │   ├── dftool.cxx
│   │   │   │   ├── dftool.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── sources.inc
│   │   │   ├── docfile/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources.chi
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── astg.hxx
│   │   │   │   ├── astghead.cxx
│   │   │   │   ├── asyncapi.cxx
│   │   │   │   ├── asyncapi.hxx
│   │   │   │   ├── asyncerr.hxx
│   │   │   │   ├── asyncstg.def
│   │   │   │   ├── asyncver.h
│   │   │   │   ├── dirs
│   │   │   │   ├── filllkb.cxx
│   │   │   │   ├── filllkb.hxx
│   │   │   │   ├── iconn.idl
│   │   │   │   ├── sources.inc
│   │   │   │   └── stgconn.cxx
│   │   │   ├── h/
│   │   │   │   ├── error.hxx
│   │   │   │   └── valid.h
│   │   │   ├── idl/
│   │   │   │   ├── dirs
│   │   │   │   ├── ifill.idl
│   │   │   │   ├── ilay.idl
│   │   │   │   ├── intfy.idl
│   │   │   │   └── sources.inc
│   │   │   ├── layout/
│   │   │   │   ├── test/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── laytest.cxx
│   │   │   │   │   ├── pch.cxx
│   │   │   │   │   ├── scripts.hxx
│   │   │   │   │   ├── test.doc
│   │   │   │   │   ├── tutils.cxx
│   │   │   │   │   └── tutils.hxx
│   │   │   │   ├── layapi.cxx
│   │   │   │   ├── laylkb.cxx
│   │   │   │   ├── laylkb.hxx
│   │   │   │   ├── layout.cxx
│   │   │   │   ├── layout.def
│   │   │   │   ├── layout.hxx
│   │   │   │   ├── layout.rc
│   │   │   │   ├── layouter.cxx
│   │   │   │   ├── layouter.hxx
│   │   │   │   ├── layouthd.cxx
│   │   │   │   ├── layouthd.hxx
│   │   │   │   ├── layscrpt.cxx
│   │   │   │   ├── laywrap.cxx
│   │   │   │   ├── laywrap.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mapfile.cxx
│   │   │   │   ├── mapfile.hxx
│   │   │   │   ├── sources
│   │   │   │   └── sources.inc
│   │   │   ├── layoutui/
│   │   │   │   ├── cklayout.cxx
│   │   │   │   ├── laymain.cxx
│   │   │   │   ├── layouthd.hxx
│   │   │   │   ├── layoutui.cxx
│   │   │   │   ├── layoutui.hxx
│   │   │   │   ├── layoutui.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── olesite.cxx
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── sources.inc
│   │   │   ├── chicago.inc
│   │   │   ├── cruntime.cxx
│   │   │   ├── daytona.inc
│   │   │   └── dirs
│   │   ├── common/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources.chi
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── assert.cxx
│   │   │   ├── dirs
│   │   │   ├── dprintf.c
│   │   │   ├── dprintf.h
│   │   │   ├── output.c
│   │   │   ├── printf.h
│   │   │   ├── sprintf.c
│   │   │   └── w4io.h
│   │   ├── dll/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── storag32.src
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources.chi
│   │   │   │   └── storag32.src
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── storag32.src
│   │   │   ├── dirs
│   │   │   └── dummy.c
│   │   ├── docfile/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources.chi
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cdocfile.cxx
│   │   │   ├── chinst.cxx
│   │   │   ├── debug.cxx
│   │   │   ├── dfbasis.cxx
│   │   │   ├── dffuncs.cxx
│   │   │   ├── dfhead.cxx
│   │   │   ├── dfiter.cxx
│   │   │   ├── dfname.cxx
│   │   │   ├── dfstream.cxx
│   │   │   ├── dfxact.cxx
│   │   │   ├── dirs
│   │   │   ├── entry.cxx
│   │   │   ├── fastlock.cxx
│   │   │   ├── freelist.cxx
│   │   │   ├── funcs.cxx
│   │   │   ├── mem.cxx
│   │   │   ├── pdffuncs.cxx
│   │   │   ├── publicdf.cxx
│   │   │   ├── rpubdf.cxx
│   │   │   ├── smalloc.cxx
│   │   │   ├── tlsets.cxx
│   │   │   ├── tset.cxx
│   │   │   ├── ulist.cxx
│   │   │   ├── wdffuncs.cxx
│   │   │   ├── wdfiter.cxx
│   │   │   ├── wdfstrm.cxx
│   │   │   ├── wdfxact.cxx
│   │   │   └── wdocfile.cxx
│   │   ├── drt/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources.chi
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── depend.mk1
│   │   │   ├── depend.mk3
│   │   │   ├── depend.mk9
│   │   │   ├── dirs
│   │   │   ├── drt.cxx
│   │   │   ├── drt.def
│   │   │   ├── drt.hxx
│   │   │   ├── drtguid.cxx
│   │   │   ├── filelist.mk
│   │   │   ├── headers.cxx
│   │   │   ├── ilb.cxx
│   │   │   ├── ilb.hxx
│   │   │   ├── illeg.cxx
│   │   │   ├── illeg.hxx
│   │   │   ├── makefile
│   │   │   ├── strlist.cxx
│   │   │   ├── strlist.hxx
│   │   │   ├── tests.cxx
│   │   │   ├── tests.hxx
│   │   │   ├── util.cxx
│   │   │   ├── util.hxx
│   │   │   ├── wrap.cxx
│   │   │   └── wrap.hxx
│   │   ├── exp/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources.chi
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── api.cxx
│   │   │   ├── astgconn.cxx
│   │   │   ├── astgconn.hxx
│   │   │   ├── cntxlist.cxx
│   │   │   ├── context.cxx
│   │   │   ├── dfguid.cxx
│   │   │   ├── dfunmfct.cxx
│   │   │   ├── dfunmfct.hxx
│   │   │   ├── dirs
│   │   │   ├── dllentry.c
│   │   │   ├── docfile.cxx
│   │   │   ├── expdf.cxx
│   │   │   ├── expdf.hxx
│   │   │   ├── exphead.cxx
│   │   │   ├── expiter.cxx
│   │   │   ├── expiter.hxx
│   │   │   ├── expst.cxx
│   │   │   ├── expst.hxx
│   │   │   ├── filest.cxx
│   │   │   ├── filest32.cxx
│   │   │   ├── lock.cxx
│   │   │   ├── marshl.cxx
│   │   │   ├── marshl.hxx
│   │   │   ├── mrshlist.cxx
│   │   │   ├── mrshlist.hxx
│   │   │   ├── peiter.cxx
│   │   │   ├── peiter.hxx
│   │   │   ├── ptrcache.cxx
│   │   │   ├── seekptr.cxx
│   │   │   ├── seekptr.hxx
│   │   │   ├── sources.inc
│   │   │   ├── storage.cxx
│   │   │   └── time32.cxx
│   │   ├── h/
│   │   │   ├── async.hxx
│   │   │   ├── cache.hxx
│   │   │   ├── cdocfile.hxx
│   │   │   ├── chinst.hxx
│   │   │   ├── cntxlist.hxx
│   │   │   ├── cntxtid.hxx
│   │   │   ├── context.hxx
│   │   │   ├── dblink.hxx
│   │   │   ├── debug.hxx
│   │   │   ├── df32.hxx
│   │   │   ├── dfbasis.hxx
│   │   │   ├── dfdeb.hxx
│   │   │   ├── dfentry.hxx
│   │   │   ├── dfexcept.hxx
│   │   │   ├── dffuncs.hxx
│   │   │   ├── dfmem.hxx
│   │   │   ├── dfmsp.hxx
│   │   │   ├── dfname.hxx
│   │   │   ├── dfrlist.hxx
│   │   │   ├── dfver.h
│   │   │   ├── difat.hxx
│   │   │   ├── dir.hxx
│   │   │   ├── dirfunc.hxx
│   │   │   ├── dl.hxx
│   │   │   ├── docfilep.hxx
│   │   │   ├── entry.hxx
│   │   │   ├── error.hxx
│   │   │   ├── expparam.hxx
│   │   │   ├── fat.hxx
│   │   │   ├── filelkb.hxx
│   │   │   ├── filest.hxx
│   │   │   ├── filstm.hxx
│   │   │   ├── freelist.hxx
│   │   │   ├── funcs.hxx
│   │   │   ├── handle.hxx
│   │   │   ├── header.hxx
│   │   │   ├── infs.hxx
│   │   │   ├── lock.hxx
│   │   │   ├── logfile.hxx
│   │   │   ├── msf.hxx
│   │   │   ├── msffunc.hxx
│   │   │   ├── ole.hxx
│   │   │   ├── overlap.hxx
│   │   │   ├── page.hxx
│   │   │   ├── pbstream.hxx
│   │   │   ├── pdocfile.hxx
│   │   │   ├── props.hxx
│   │   │   ├── psstream.hxx
│   │   │   ├── ptrcache.hxx
│   │   │   ├── publicdf.hxx
│   │   │   ├── revert.hxx
│   │   │   ├── rpubdf.hxx
│   │   │   ├── safedecl.hxx
│   │   │   ├── sinklist.hxx
│   │   │   ├── smalloc.hxx
│   │   │   ├── sstream.hxx
│   │   │   ├── stgprops.hxx
│   │   │   ├── storagep.h
│   │   │   ├── tlsets.hxx
│   │   │   ├── tset.hxx
│   │   │   ├── tstream.hxx
│   │   │   ├── ulist.hxx
│   │   │   ├── vect.hxx
│   │   │   ├── vectfunc.hxx
│   │   │   ├── w4wchar.h
│   │   │   └── wdocfile.hxx
│   │   ├── msf/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources.chi
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cache.cxx
│   │   │   ├── difat.cxx
│   │   │   ├── dir.cxx
│   │   │   ├── dirp.cxx
│   │   │   ├── dirs
│   │   │   ├── dl.cxx
│   │   │   ├── fat.cxx
│   │   │   ├── header.cxx
│   │   │   ├── mread.hxx
│   │   │   ├── msf.cxx
│   │   │   ├── msfhead.cxx
│   │   │   ├── mstream.cxx
│   │   │   ├── page.cxx
│   │   │   ├── pbstream.cxx
│   │   │   ├── sstream.cxx
│   │   │   ├── tstream.cxx
│   │   │   └── vect.cxx
│   │   ├── ole2flat/
│   │   │   ├── allguid.obj
│   │   │   ├── coguid.h
│   │   │   ├── compobj.h
│   │   │   ├── compobj.lib
│   │   │   ├── dvobj.h
│   │   │   ├── initguid.h
│   │   │   ├── moniker.h
│   │   │   ├── ole2.h
│   │   │   ├── oleguid.h
│   │   │   ├── scode.h
│   │   │   ├── storage.h
│   │   │   ├── valid.h
│   │   │   └── verinfo.h
│   │   ├── ole2h/
│   │   │   ├── coguid.h
│   │   │   ├── compobj.h
│   │   │   ├── compobj.lib
│   │   │   ├── initguid.h
│   │   │   ├── scode.h
│   │   │   ├── storage.h
│   │   │   ├── valid.h
│   │   │   └── verinfo.h
│   │   ├── props/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources.chi
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── iprop/
│   │   │   │   ├── assert.cxx
│   │   │   │   ├── dllmain.cxx
│   │   │   │   ├── iprop.def
│   │   │   │   ├── iprop.r
│   │   │   │   ├── iprop.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── nt5props.def
│   │   │   │   ├── nt5props.h
│   │   │   │   ├── privoa.cxx
│   │   │   │   ├── sources
│   │   │   │   └── stubapi.cxx
│   │   │   ├── nffdrt/
│   │   │   │   ├── args.cxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.hxx
│   │   │   │   ├── sources
│   │   │   │   └── tbtest.hxx
│   │   │   ├── prpsetup/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── prpsetup.cxx
│   │   │   │   ├── prpsetup.rc
│   │   │   │   └── sources
│   │   │   ├── utest/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources.chi
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pstgserv/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources.chi
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── proxstub/
│   │   │   │   │   │   ├── chicago/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources.chi
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   │   ├── proxstub.rc
│   │   │   │   │   │   ├── pstgserv.def
│   │   │   │   │   │   └── pstgserv.idl
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── pch.cxx
│   │   │   │   │   ├── pssclass.cxx
│   │   │   │   │   ├── pssclass.hxx
│   │   │   │   │   ├── pstgserv.cxx
│   │   │   │   │   ├── pstgserv.hxx
│   │   │   │   │   ├── pstgserv.ico
│   │   │   │   │   ├── pstgserv.rc
│   │   │   │   │   ├── pstgserv.rc2
│   │   │   │   │   ├── pstgserv.reg
│   │   │   │   │   └── resource.h
│   │   │   │   ├── chresult.hxx
│   │   │   │   ├── cpropvar.cxx
│   │   │   │   ├── cpropvar.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── global.hxx
│   │   │   │   ├── instant.hxx
│   │   │   │   ├── open.cxx
│   │   │   │   ├── pch.cxx
│   │   │   │   ├── propdump.cxx
│   │   │   │   ├── propmshl.cxx
│   │   │   │   ├── propmshl.hxx
│   │   │   │   ├── proptest.cxx
│   │   │   │   ├── proptest.hxx
│   │   │   │   ├── proptest.rc
│   │   │   │   ├── prstgsrv.hxx
│   │   │   │   ├── rtlstub.cxx
│   │   │   │   ├── testcase.cxx
│   │   │   │   ├── testdoc.cxx
│   │   │   │   └── testdoc.doc
│   │   │   ├── bag.cxx
│   │   │   ├── bag.hxx
│   │   │   ├── chgtype.cxx
│   │   │   ├── chgtype.hxx
│   │   │   ├── cli.hxx
│   │   │   ├── debtrace.hxx
│   │   │   ├── dirs
│   │   │   ├── hforpset.cxx
│   │   │   ├── hforpstg.hxx
│   │   │   ├── hntfsstg.cxx
│   │   │   ├── hntfsstg.hxx
│   │   │   ├── hntfsstm.cxx
│   │   │   ├── hntfsstm.hxx
│   │   │   ├── issues.txt
│   │   │   ├── names.cxx
│   │   │   ├── names.hxx
│   │   │   ├── nffmstm.cxx
│   │   │   ├── nffmstm.hxx
│   │   │   ├── ntdllmac.hxx
│   │   │   ├── ntprop.cxx
│   │   │   ├── ntpropb.cxx
│   │   │   ├── pch.cxx
│   │   │   ├── propapi.cxx
│   │   │   ├── propdbg.hxx
│   │   │   ├── prophdr.hxx
│   │   │   ├── propstg.cxx
│   │   │   ├── propstg.hxx
│   │   │   ├── propstm.cxx
│   │   │   ├── propvar.cxx
│   │   │   ├── psetstg.cxx
│   │   │   ├── psetstg.hxx
│   │   │   ├── reserved.cxx
│   │   │   ├── reserved.hxx
│   │   │   ├── ssmapstm.cxx
│   │   │   ├── ssmapstm.hxx
│   │   │   ├── stgvarb.cxx
│   │   │   ├── tnupdr.cxx
│   │   │   ├── tnupdr.hxx
│   │   │   ├── utils.cxx
│   │   │   └── utils.hxx
│   │   ├── ref/
│   │   │   ├── h/
│   │   │   │   ├── cdocfile.hxx
│   │   │   │   ├── chinst.hxx
│   │   │   │   ├── dbg.hxx
│   │   │   │   ├── dfexcept.hxx
│   │   │   │   ├── dffuncs.hxx
│   │   │   │   ├── dfmsp.hxx
│   │   │   │   ├── dfver.h
│   │   │   │   ├── difat.hxx
│   │   │   │   ├── dir.hxx
│   │   │   │   ├── dirfunc.hxx
│   │   │   │   ├── docfile.hxx
│   │   │   │   ├── docfilep.hxx
│   │   │   │   ├── entry.hxx
│   │   │   │   ├── error.hxx
│   │   │   │   ├── fat.hxx
│   │   │   │   ├── funcs.hxx
│   │   │   │   ├── handle.hxx
│   │   │   │   ├── header.hxx
│   │   │   │   ├── mem.hxx
│   │   │   │   ├── msf.hxx
│   │   │   │   ├── msffunc.hxx
│   │   │   │   ├── msfiter.hxx
│   │   │   │   ├── ole.hxx
│   │   │   │   ├── page.hxx
│   │   │   │   ├── piter.hxx
│   │   │   │   ├── props.h
│   │   │   │   ├── propstm.hxx
│   │   │   │   ├── ref.hxx
│   │   │   │   ├── refilb.hxx
│   │   │   │   ├── revert.hxx
│   │   │   │   ├── rexpdf.hxx
│   │   │   │   ├── sstream.hxx
│   │   │   │   ├── storage.h
│   │   │   │   ├── storagep.h
│   │   │   │   ├── tchar.h
│   │   │   │   ├── vect.hxx
│   │   │   │   ├── vectfunc.hxx
│   │   │   │   └── wchar.h
│   │   │   ├── props/
│   │   │   │   ├── h/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ntstatus.h
│   │   │   │   │   ├── propapi.h
│   │   │   │   │   ├── propmac.hxx
│   │   │   │   │   ├── propset.hxx
│   │   │   │   │   ├── propvar.hxx
│   │   │   │   │   ├── stgprops.hxx
│   │   │   │   │   └── windef.h
│   │   │   │   ├── chresult.hxx
│   │   │   │   ├── debtrace.hxx
│   │   │   │   ├── depend.gcc
│   │   │   │   ├── depend.msc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.gcc
│   │   │   │   ├── makefile.msc
│   │   │   │   ├── ntprop.cxx
│   │   │   │   ├── ntpropb.cxx
│   │   │   │   ├── olechar.h
│   │   │   │   ├── pch.cxx
│   │   │   │   ├── propdbg.hxx
│   │   │   │   ├── prophdr.hxx
│   │   │   │   ├── propstg.cxx
│   │   │   │   ├── propstg.hxx
│   │   │   │   ├── propstm.cxx
│   │   │   │   ├── propvar.cxx
│   │   │   │   ├── psetstg.cxx
│   │   │   │   ├── psetstg.hxx
│   │   │   │   ├── qsort.c
│   │   │   │   ├── qsort.h
│   │   │   │   ├── stgvarb.cxx
│   │   │   │   ├── utils.cxx
│   │   │   │   └── utils.hxx
│   │   │   ├── test/
│   │   │   │   ├── proptest/
│   │   │   │   │   ├── chresult.hxx
│   │   │   │   │   ├── cpropvar.cxx
│   │   │   │   │   ├── cpropvar.hxx
│   │   │   │   │   ├── depend.gcc
│   │   │   │   │   ├── depend.msc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.gcc
│   │   │   │   │   ├── makefile.msc
│   │   │   │   │   ├── proptest.cxx
│   │   │   │   │   ├── proptest.hxx
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── testdoc.cxx
│   │   │   │   ├── reftest/
│   │   │   │   │   ├── depend.gcc
│   │   │   │   │   ├── depend.msc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.gcc
│   │   │   │   │   ├── makefile.msc
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── refilb.cxx
│   │   │   │   │   ├── refilb.hxx
│   │   │   │   │   ├── reftest.cxx
│   │   │   │   │   ├── reftest.lnk
│   │   │   │   │   ├── time.cxx
│   │   │   │   │   └── time.hxx
│   │   │   │   └── stgdrt/
│   │   │   │       ├── depend.gcc
│   │   │   │       ├── depend.msc
│   │   │   │       ├── drt.cxx
│   │   │   │       ├── drt.hxx
│   │   │   │       ├── headers.cxx
│   │   │   │       ├── ilb.cxx
│   │   │   │       ├── ilb.hxx
│   │   │   │       ├── illeg.cxx
│   │   │   │       ├── illeg.hxx
│   │   │   │       ├── makefile
│   │   │   │       ├── makefile.gcc
│   │   │   │       ├── makefile.msc
│   │   │   │       ├── readme.txt
│   │   │   │       ├── strlist.cxx
│   │   │   │       ├── strlist.hxx
│   │   │   │       ├── tests.cxx
│   │   │   │       ├── tests.hxx
│   │   │   │       ├── util.cxx
│   │   │   │       ├── util.hxx
│   │   │   │       ├── wchar.c
│   │   │   │       ├── winio.hxx
│   │   │   │       ├── wintype.hxx
│   │   │   │       ├── wrap.cxx
│   │   │   │       └── wrap.hxx
│   │   │   ├── ascii.cxx
│   │   │   ├── ascii.hxx
│   │   │   ├── byteordr.hxx
│   │   │   ├── cdocfile.cxx
│   │   │   ├── chinst.cxx
│   │   │   ├── commk.gcc
│   │   │   ├── commk.msc
│   │   │   ├── dbg.hxx
│   │   │   ├── depend.gcc
│   │   │   ├── depend.msc
│   │   │   ├── dfbasis.hxx
│   │   │   ├── dffuncs.cxx
│   │   │   ├── dfhead.cxx
│   │   │   ├── dfiter.cxx
│   │   │   ├── dfstream.cxx
│   │   │   ├── difat.cxx
│   │   │   ├── dir.cxx
│   │   │   ├── dirp.cxx
│   │   │   ├── docfile.cxx
│   │   │   ├── entry.cxx
│   │   │   ├── expdf.cxx
│   │   │   ├── expdf.hxx
│   │   │   ├── exphead.cxx
│   │   │   ├── expiter.cxx
│   │   │   ├── expiter.hxx
│   │   │   ├── expst.cxx
│   │   │   ├── expst.hxx
│   │   │   ├── fat.cxx
│   │   │   ├── funcs.cxx
│   │   │   ├── header.cxx
│   │   │   ├── iter.cxx
│   │   │   ├── iter.hxx
│   │   │   ├── logfile.hxx
│   │   │   ├── makefile
│   │   │   ├── makefile.gcc
│   │   │   ├── makefile.msc
│   │   │   ├── mem.cxx
│   │   │   ├── mread.hxx
│   │   │   ├── msf.cxx
│   │   │   ├── msfhead.cxx
│   │   │   ├── msfiter.cxx
│   │   │   ├── mstream.cxx
│   │   │   ├── page.cxx
│   │   │   ├── readme.txt
│   │   │   ├── refilb.cxx
│   │   │   ├── refprop.def
│   │   │   ├── refstg.def
│   │   │   ├── rexpdf.cxx
│   │   │   ├── setpath.bat
│   │   │   ├── sstream.cxx
│   │   │   ├── storage.cxx
│   │   │   ├── time.cxx
│   │   │   ├── time.hxx
│   │   │   ├── vect.cxx
│   │   │   └── wchar.c
│   │   ├── simp/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources.chi
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dfnlist.hxx
│   │   │   ├── dirs
│   │   │   ├── makefile
│   │   │   ├── simpdf.cxx
│   │   │   ├── simpdf.hxx
│   │   │   ├── simpenm.cxx
│   │   │   ├── simphead.cxx
│   │   │   ├── simpstg.cxx
│   │   │   ├── simpstg2.cxx
│   │   │   ├── simpstm.cxx
│   │   │   └── simpstm.hxx
│   │   ├── stgdbg/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── stgdbg.def
│   │   │   ├── bighdr.h
│   │   │   ├── dirs
│   │   │   ├── makefile
│   │   │   ├── sources.inc
│   │   │   ├── stgdbg.cxx
│   │   │   └── stgdbg.h
│   │   ├── utils/
│   │   │   ├── chkdsk/
│   │   │   │   ├── chkdsk.cxx
│   │   │   │   ├── chkdsk.def
│   │   │   │   ├── chkdsk.hxx
│   │   │   │   ├── depend.mk9
│   │   │   │   └── makefile
│   │   │   ├── compob32/
│   │   │   │   ├── compob32.cxx
│   │   │   │   ├── compob32.def
│   │   │   │   ├── depend.mk3
│   │   │   │   ├── dllentry.c
│   │   │   │   ├── makefile
│   │   │   │   └── pch.cxx
│   │   │   ├── df2t/
│   │   │   │   ├── depend.mk1
│   │   │   │   ├── depend.mk9
│   │   │   │   ├── df2t.cxx
│   │   │   │   ├── df2t.def
│   │   │   │   ├── makefile
│   │   │   │   ├── read.me
│   │   │   │   ├── w4ctsupp.cxx
│   │   │   │   └── w4ctsupp.hxx
│   │   │   ├── fail/
│   │   │   │   ├── depend.mk9
│   │   │   │   ├── fail.cxx
│   │   │   │   ├── headers.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── sift.cxx
│   │   │   │   ├── sift.def
│   │   │   │   ├── sift.hxx
│   │   │   │   └── supp.cxx
│   │   │   ├── stgview/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources.chi
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── depend.mk1
│   │   │   │   ├── depend.mk9
│   │   │   │   ├── dirs
│   │   │   │   ├── makefile
│   │   │   │   ├── stgview.cxx
│   │   │   │   └── stgview.def
│   │   │   ├── makefile
│   │   │   └── util.mk
│   │   ├── wclib/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources.chi
│   │   │   ├── dirs
│   │   │   ├── wcschr.c
│   │   │   ├── wcscmp.c
│   │   │   ├── wcscpy.c
│   │   │   ├── wcsicmp.c
│   │   │   ├── wcslen.c
│   │   │   ├── wcsncmp.c
│   │   │   ├── wcsnicmp.c
│   │   │   ├── wcsrchr.c
│   │   │   └── wcstr.h
│   │   ├── dirs
│   │   ├── storage.def
│   │   ├── unref.awk
│   │   └── unref.cmd
│   ├── cairobld.mk
│   ├── chicago.inc
│   ├── chicago0.inc
│   ├── daytona.inc
│   ├── dirs
│   ├── filelist.mk
│   ├── makefile
│   └── ole.inc
├── oleutest/
│   ├── accctrl/
│   │   ├── client/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── oactestc.cxx
│   │   ├── idl/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oactest.idl
│   │   │   ├── oactest.src
│   │   │   └── sources
│   │   ├── server/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── oactestp.cxx
│   │   │   └── oactests.cxx
│   │   ├── tstsuite/
│   │   │   ├── test1.in
│   │   │   ├── test10.in
│   │   │   ├── test11.in
│   │   │   ├── test2.in
│   │   │   ├── test3.in
│   │   │   ├── test4.in
│   │   │   ├── test5.in
│   │   │   ├── test6.in
│   │   │   ├── test7.in
│   │   │   ├── test8.in
│   │   │   └── test9.in
│   │   └── dirs
│   ├── act/
│   │   ├── client/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── client.cxx
│   │   │   ├── client.hxx
│   │   │   ├── dirs
│   │   │   ├── pswrd.cxx
│   │   │   └── reg.cxx
│   │   ├── common/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── clsid.c
│   │   │   ├── dirs
│   │   │   └── reg.c
│   │   ├── dll/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── goober.def
│   │   ├── dllsrv/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── actsrvd.def
│   │   │   ├── dirs
│   │   │   ├── dllgco.cxx
│   │   │   └── goober.def
│   │   ├── server/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── pswrd.cxx
│   │   │   ├── server.cxx
│   │   │   └── server.hxx
│   │   ├── srvcore/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── classes.cxx
│   │   │   ├── classes.hxx
│   │   │   ├── dirs
│   │   │   ├── factory.cxx
│   │   │   └── factory.hxx
│   │   ├── tstsvc/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── client.cxx
│   │   │   ├── client.hxx
│   │   │   ├── dirs
│   │   │   ├── pswrd.cxx
│   │   │   ├── reg.cxx
│   │   │   └── service.cxx
│   │   ├── acttest.h
│   │   ├── dirs
│   │   ├── goober.idl
│   │   └── makefil0
│   ├── assert/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── assert.cxx
│   │   ├── dirs
│   │   ├── dprintf.c
│   │   ├── dprintf.h
│   │   ├── filelist.mk
│   │   ├── makefile
│   │   ├── output.c
│   │   ├── printf.c
│   │   ├── printf.h
│   │   ├── sprintf.c
│   │   ├── w4io.h
│   │   └── wsprintf.c
│   ├── balls/
│   │   ├── client/
│   │   │   ├── cfrace/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cfrace.cxx
│   │   │   │   ├── cfrace.h
│   │   │   │   ├── dirs
│   │   │   │   └── main.cxx
│   │   │   ├── dllhost/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── main.cxx
│   │   │   │   ├── tdllhost.cxx
│   │   │   │   └── tdllhost.h
│   │   │   ├── prxytest/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── prxytest.cxx
│   │   │   ├── smarshal/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── smarshal.cxx
│   │   │   │   ├── smarshal.hxx
│   │   │   │   ├── stream.cxx
│   │   │   │   ├── stream.hxx
│   │   │   │   ├── testvars.cxx
│   │   │   │   ├── tunk.cxx
│   │   │   │   └── tunk.h
│   │   │   ├── tmarshal/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── main.cxx
│   │   │   │   ├── objref.cxx
│   │   │   │   ├── stream.cxx
│   │   │   │   ├── stream.hxx
│   │   │   │   ├── tmarshal.cxx
│   │   │   │   ├── tmarshal.h
│   │   │   │   ├── tmarshal.ini
│   │   │   │   ├── tunk.cxx
│   │   │   │   └── tunk.h
│   │   │   ├── daytona.inc
│   │   │   └── dirs
│   │   ├── common/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── actcf.cxx
│   │   │   ├── actcf.hxx
│   │   │   ├── advbnd.cxx
│   │   │   ├── advbnd.hxx
│   │   │   ├── ballscf.cxx
│   │   │   ├── ballscf.hxx
│   │   │   ├── bscbnd.cxx
│   │   │   ├── bscbnd.hxx
│   │   │   ├── cact.cxx
│   │   │   ├── cact.hxx
│   │   │   ├── cballs.cxx
│   │   │   ├── cballs.hxx
│   │   │   ├── ccubes.cxx
│   │   │   ├── ccubes.hxx
│   │   │   ├── cfballs.cxx
│   │   │   ├── cfballs.hxx
│   │   │   ├── cloop.cxx
│   │   │   ├── cloop.hxx
│   │   │   ├── common.h
│   │   │   ├── cqi.hxx
│   │   │   ├── cqisrv.cxx
│   │   │   ├── crpc.cxx
│   │   │   ├── crpc.hxx
│   │   │   ├── crpctyp.cxx
│   │   │   ├── crpctyp.hxx
│   │   │   ├── csrvapp.hxx
│   │   │   ├── ctballs.cxx
│   │   │   ├── ctballs.hxx
│   │   │   ├── ctext.cxx
│   │   │   ├── ctext.hxx
│   │   │   ├── cubescf.cxx
│   │   │   ├── cubescf.hxx
│   │   │   ├── dataobj.cxx
│   │   │   ├── dataobj.hxx
│   │   │   ├── dirs
│   │   │   ├── embed.cxx
│   │   │   ├── embed.hxx
│   │   │   ├── loopscf.cxx
│   │   │   ├── loopscf.hxx
│   │   │   ├── memstm.cxx
│   │   │   ├── memstm.h
│   │   │   ├── mixedcf.cxx
│   │   │   ├── mixedcf.hxx
│   │   │   ├── oleinit.hxx
│   │   │   ├── oleobj.cxx
│   │   │   ├── oleobj.hxx
│   │   │   ├── otrack.hxx
│   │   │   ├── pch.cxx
│   │   │   ├── persist.cxx
│   │   │   ├── persist.hxx
│   │   │   ├── qicf.cxx
│   │   │   ├── qicf.hxx
│   │   │   ├── regmain.cxx
│   │   │   ├── regmain.hxx
│   │   │   ├── rpccf.cxx
│   │   │   ├── rpccf.hxx
│   │   │   ├── rpctcf.cxx
│   │   │   ├── rpctcf.hxx
│   │   │   ├── smartp.hxx
│   │   │   ├── srvmain.cxx
│   │   │   ├── srvmain.hxx
│   │   │   ├── stream.cxx
│   │   │   ├── stream.hxx
│   │   │   ├── tstmain.cxx
│   │   │   ├── tstmain.hxx
│   │   │   ├── win4p.hxx
│   │   │   ├── wterm.c
│   │   │   ├── wterm.h
│   │   │   └── wterm2.cxx
│   │   ├── dll/
│   │   │   ├── dlltest/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── dlltest.src
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── dlltest.src
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── dlltest.src
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── dlltest.cxx
│   │   │   │   └── dlltest.def
│   │   │   ├── oleimpl/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── oleimpl.src
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── oleimpl.src
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── oleimpl.src
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── oleimpl.cxx
│   │   │   │   └── oleimpl.def
│   │   │   ├── qi/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── qisrv.src
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── qisrv.src
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── qisrv.src
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── qisrv.cxx
│   │   │   │   └── qisrv.def
│   │   │   ├── rpctst/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── rpcsrv.src
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── rpcsrv.src
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── rpcsrv.src
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── rpcsrv.cxx
│   │   │   │   └── rpcsrv.def
│   │   │   ├── cairo.inc
│   │   │   ├── chicago.inc
│   │   │   ├── daytona.inc
│   │   │   └── dirs
│   │   ├── idl/
│   │   │   ├── iballs.idl
│   │   │   ├── ibtest.idl
│   │   │   ├── icube.idl
│   │   │   ├── iloop.idl
│   │   │   ├── makefile
│   │   │   ├── pch.cxx
│   │   │   ├── prxydll.def
│   │   │   ├── rawrpc.idl
│   │   │   ├── rpctst.idl
│   │   │   ├── rpctyp.idl
│   │   │   ├── sources
│   │   │   ├── stdrpc.hxx
│   │   │   ├── unknwn.idl
│   │   │   └── wtypes.idl
│   │   ├── myproxy/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── myproxy.src
│   │   │   │   └── sources
│   │   │   ├── daytona.inc
│   │   │   ├── dirs
│   │   │   ├── myproxy.cxx
│   │   │   └── myproxy.def
│   │   ├── oleprx32/
│   │   │   ├── proxy/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── iballs.def
│   │   │   │   ├── stdrpc.hxx
│   │   │   │   ├── transmit.cxx
│   │   │   │   └── transmit.h
│   │   │   ├── uuid/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── srv/
│   │   │   ├── balls/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── ballsrv.cxx
│   │   │   │   └── dirs
│   │   │   ├── cubes/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cubesrv.cxx
│   │   │   │   └── dirs
│   │   │   ├── distbind/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── db.cxx
│   │   │   │   └── dirs
│   │   │   ├── loops/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── loopsrv.cxx
│   │   │   ├── mdi/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── mdi.cxx
│   │   │   ├── mixed/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── mixedsrv.cxx
│   │   │   ├── olesrv/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── olesrv.cxx
│   │   │   ├── qi/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── qisrv.cxx
│   │   │   ├── rpctst/
│   │   │   │   ├── cairo/
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── rpcsrv.cxx
│   │   │   ├── sdi/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── sdi.cxx
│   │   │   ├── testsrv/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── csrvapp.cxx
│   │   │   │   ├── dirs
│   │   │   │   ├── testsrv.cxx
│   │   │   │   ├── testsrv.ico
│   │   │   │   └── testsrv.rc
│   │   │   ├── cairo.inc
│   │   │   ├── chicago.inc
│   │   │   ├── daytona.inc
│   │   │   └── dirs
│   │   ├── cairo.inc
│   │   ├── cballs.reg
│   │   ├── chicago.inc
│   │   ├── coffbase.txt
│   │   ├── copyall.bat
│   │   ├── daytona.inc
│   │   ├── dirs
│   │   ├── licfiles.sed
│   │   ├── makefil0
│   │   ├── makefile.inc
│   │   ├── public.sed
│   │   ├── rcfiles.sed
│   │   ├── stripspc.sed
│   │   ├── tmarshal.ini
│   │   ├── types.inc
│   │   └── win.ini
│   ├── cachetst/
│   │   ├── daytona/
│   │   │   └── sources
│   │   ├── bmpfile.cxx
│   │   ├── bmpfile.hxx
│   │   ├── ctest.hxx
│   │   ├── ctestapp.hxx
│   │   ├── davedbg.cpp
│   │   ├── davedbg.h
│   │   ├── dirs
│   │   ├── enum.cpp
│   │   ├── genenum.cpp
│   │   ├── genenum.h
│   │   ├── genforc.cpp
│   │   ├── genforc.hxx
│   │   ├── headers.hxx
│   │   ├── main.cpp
│   │   ├── multi.cpp
│   │   └── utils.cpp
│   ├── cfmex/
│   │   ├── cdir.cxx
│   │   ├── cdir.hxx
│   │   ├── cfmex.cxx
│   │   ├── cfmex.hxx
│   │   ├── cmoniker.cxx
│   │   ├── cmoniker.hxx
│   │   ├── ctest.cxx
│   │   ├── ctest.hxx
│   │   ├── makefile
│   │   └── sources
│   ├── channel/
│   │   ├── app/
│   │   │   ├── app.cxx
│   │   │   ├── app_i.c
│   │   │   ├── makefile
│   │   │   ├── prxydll.def
│   │   │   └── sources
│   │   ├── async/
│   │   │   ├── async.cxx
│   │   │   ├── async.h
│   │   │   ├── makefile
│   │   │   ├── prxydll.def
│   │   │   └── sources
│   │   ├── hook/
│   │   │   ├── hook.cxx
│   │   │   ├── hook.h
│   │   │   ├── makefile
│   │   │   ├── prxydll.def
│   │   │   └── sources
│   │   ├── idl/
│   │   │   ├── async.idl
│   │   │   ├── dog.acf
│   │   │   ├── dog.idl
│   │   │   ├── itest.acf
│   │   │   ├── itest.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── pch.cxx
│   │   │   ├── prxydll.def
│   │   │   ├── sources
│   │   │   ├── test.reg
│   │   │   └── test2.reg
│   │   ├── dirs
│   │   └── rel.cmd
│   ├── cmarshal/
│   │   ├── app/
│   │   │   ├── app.cxx
│   │   │   ├── app.hxx
│   │   │   ├── app_i.c
│   │   │   ├── cmarshal.cxx
│   │   │   ├── cmarshal.hxx
│   │   │   ├── filelist.mk
│   │   │   └── makefile
│   │   ├── cmarshal/
│   │   │   ├── cmarshal.def
│   │   │   ├── filelist.mk
│   │   │   ├── inproc.cxx
│   │   │   └── makefile
│   │   └── idl/
│   │       ├── filelist.mk
│   │       ├── itest.idl
│   │       ├── makefile
│   │       ├── pch.cxx
│   │       ├── prxydll.def
│   │       └── test.reg
│   ├── common/
│   │   ├── com.hxx
│   │   └── oleport.h
│   ├── dll/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oleimpl.src
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oleimpl.src
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oleimpl.src
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── iclisite.cxx
│   │   ├── oleimpl.cxx
│   │   └── oleimpl.hxx
│   ├── inc/
│   │   ├── testmess.h
│   │   └── tstclsid.h
│   ├── letest/
│   │   ├── bttncur/
│   │   │   ├── chicago/
│   │   │   │   ├── bttncur.src
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── bttncur.src
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── res/
│   │   │   │   ├── harrows.cur
│   │   │   │   ├── help.cur
│   │   │   │   ├── larrows.cur
│   │   │   │   ├── magnify.cur
│   │   │   │   ├── neswarrs.cur
│   │   │   │   ├── nodrop.cur
│   │   │   │   ├── nwsearrs.cur
│   │   │   │   ├── rarrow.cur
│   │   │   │   ├── sarrows.cur
│   │   │   │   ├── sizebarh.cur
│   │   │   │   ├── sizebarv.cur
│   │   │   │   ├── splith.cur
│   │   │   │   ├── splitv.cur
│   │   │   │   ├── stdim120.bmp
│   │   │   │   ├── stdim72.bmp
│   │   │   │   ├── stdim96.bmp
│   │   │   │   ├── tabletop.cur
│   │   │   │   └── varrows.cur
│   │   │   ├── bttncur.c
│   │   │   ├── bttncur.h
│   │   │   ├── bttncur.rc
│   │   │   ├── bttncur.rcv
│   │   │   ├── bttncuri.h
│   │   │   ├── changes.txt
│   │   │   ├── cursors.c
│   │   │   ├── dirs
│   │   │   ├── dllentry.c
│   │   │   ├── makefile
│   │   │   └── msvc.pdb
│   │   ├── data/
│   │   │   ├── letest12.olc
│   │   │   ├── tiger.bmp
│   │   │   └── tigernph.wmf
│   │   ├── gizmobar/
│   │   │   ├── chicago/
│   │   │   │   ├── gizmobar.src
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── gizmobar.src
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── api.c
│   │   │   ├── book1632.h
│   │   │   ├── dirs
│   │   │   ├── dllentry.c
│   │   │   ├── gizmo.c
│   │   │   ├── gizmo.h
│   │   │   ├── gizmobar.c
│   │   │   ├── gizmobar.h
│   │   │   ├── gizmobar.rc
│   │   │   ├── gizmobar.rcv
│   │   │   ├── gizmoint.h
│   │   │   ├── init.c
│   │   │   └── paint.c
│   │   ├── ole2ui/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── ole2u32a.src
│   │   │   │   ├── ole2ui.src
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── ole2u32a.src
│   │   │   │   ├── ole2ui.src
│   │   │   │   └── sources
│   │   │   ├── bang.ico
│   │   │   ├── busy.c
│   │   │   ├── busy.dlg
│   │   │   ├── busy.h
│   │   │   ├── common.c
│   │   │   ├── common.h
│   │   │   ├── convert.c
│   │   │   ├── convert.dlg
│   │   │   ├── convert.h
│   │   │   ├── dballoc.cpp
│   │   │   ├── dballoc.h
│   │   │   ├── dbgutil.c
│   │   │   ├── debug.h
│   │   │   ├── default.ico
│   │   │   ├── defuimak.ini
│   │   │   ├── depend
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── dllentry.c
│   │   │   ├── dllfuncs.c
│   │   │   ├── drawicon.c
│   │   │   ├── edlinks.h
│   │   │   ├── egares.bmp
│   │   │   ├── enumfetc.c
│   │   │   ├── enumfetc.h
│   │   │   ├── enumstat.c
│   │   │   ├── filelist.mk
│   │   │   ├── fileopen.dlg
│   │   │   ├── geticon.c
│   │   │   ├── geticon.h
│   │   │   ├── hatch.c
│   │   │   ├── hivgares.bmp
│   │   │   ├── icon.c
│   │   │   ├── icon.dlg
│   │   │   ├── icon.h
│   │   │   ├── iconbox.c
│   │   │   ├── iconbox.h
│   │   │   ├── insobj.c
│   │   │   ├── insobj.dlg
│   │   │   ├── insobj.h
│   │   │   ├── links.c
│   │   │   ├── links.dlg
│   │   │   ├── makefile
│   │   │   ├── makefile.32
│   │   │   ├── makefile.old
│   │   │   ├── makelib
│   │   │   ├── msgfiltr.c
│   │   │   ├── msgfiltr.h
│   │   │   ├── objfdbk.c
│   │   │   ├── ole2ui.c
│   │   │   ├── ole2ui.h
│   │   │   ├── ole2ui.mak
│   │   │   ├── ole2ui.rc
│   │   │   ├── olestd.c
│   │   │   ├── olestd.h
│   │   │   ├── olestr.c
│   │   │   ├── olestr.h
│   │   │   ├── olethunk.c
│   │   │   ├── olethunk.h
│   │   │   ├── oleutl.c
│   │   │   ├── outlui.d32
│   │   │   ├── pastespl.c
│   │   │   ├── pastespl.dlg
│   │   │   ├── pastespl.h
│   │   │   ├── precomp.c
│   │   │   ├── prompt.dlg
│   │   │   ├── regdb.c
│   │   │   ├── regdb.h
│   │   │   ├── resimage.c
│   │   │   ├── resimage.h
│   │   │   ├── stdpal.c
│   │   │   ├── stdpal.h
│   │   │   ├── strings.rc
│   │   │   ├── suminfo.cpp
│   │   │   ├── suminfo.h
│   │   │   ├── targtdev.c
│   │   │   ├── template.c
│   │   │   ├── template.h
│   │   │   ├── uiclass.h
│   │   │   ├── uimake.cmd
│   │   │   ├── uimake.ini
│   │   │   ├── utility.c
│   │   │   ├── utility.h
│   │   │   ├── verlocal.h
│   │   │   ├── vgares.bmp
│   │   │   └── wn_dos.h
│   │   ├── outline/
│   │   │   ├── cntroutl/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── cntroutl.rc
│   │   │   │   └── dirs
│   │   │   ├── icntrotl/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── icntrotl.rc
│   │   │   ├── isvrotl/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── isvrotl.rc
│   │   │   ├── svroutl/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── svroutl.rc
│   │   │   ├── classfac.c
│   │   │   ├── classfac.h
│   │   │   ├── clipbrd.c
│   │   │   ├── cntrbase.c
│   │   │   ├── cntrinpl.c
│   │   │   ├── cntrline.c
│   │   │   ├── cntrline.h
│   │   │   ├── cntroutl.h
│   │   │   ├── cntroutl.ico
│   │   │   ├── cntrrc.h
│   │   │   ├── debug.c
│   │   │   ├── debug.rc
│   │   │   ├── debug2.c
│   │   │   ├── defguid.h
│   │   │   ├── dialogs.c
│   │   │   ├── dialogs.dlg
│   │   │   ├── dirs
│   │   │   ├── dragcopy.cur
│   │   │   ├── dragdrop.c
│   │   │   ├── draglink.cur
│   │   │   ├── dragmove.cur
│   │   │   ├── dragnone.cur
│   │   │   ├── frametls.c
│   │   │   ├── frametls.h
│   │   │   ├── heading.c
│   │   │   ├── heading.h
│   │   │   ├── icntrotl.ico
│   │   │   ├── image120.bmp
│   │   │   ├── image72.bmp
│   │   │   ├── image96.bmp
│   │   │   ├── install.bat
│   │   │   ├── isvrotl.ico
│   │   │   ├── linking.c
│   │   │   ├── main.c
│   │   │   ├── memmgr.c
│   │   │   ├── message.h
│   │   │   ├── ole2.bmp
│   │   │   ├── oleapp.c
│   │   │   ├── oledoc.c
│   │   │   ├── oleoutl.h
│   │   │   ├── outlapp.c
│   │   │   ├── outldoc.c
│   │   │   ├── outline.h
│   │   │   ├── outline.ico
│   │   │   ├── outline.mst
│   │   │   ├── outline.rc
│   │   │   ├── outlline.c
│   │   │   ├── outllist.c
│   │   │   ├── outlname.c
│   │   │   ├── outlntbl.c
│   │   │   ├── outlrc.h
│   │   │   ├── outltxtl.c
│   │   │   ├── precomp.c
│   │   │   ├── selcross.cur
│   │   │   ├── state.rst
│   │   │   ├── status.c
│   │   │   ├── status.h
│   │   │   ├── svrbase.c
│   │   │   ├── svrinpl.c
│   │   │   ├── svroutl.h
│   │   │   ├── svroutl.ico
│   │   │   ├── svrpsobj.c
│   │   │   └── tests.c
│   │   ├── dirs
│   │   └── readme.txt
│   ├── memalloc/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── headers.cxx
│   │   ├── makefile
│   │   ├── memory.cxx
│   │   ├── memtask.cxx
│   │   ├── memtest.cxx
│   │   ├── memtest.hxx
│   │   ├── midl.cxx
│   │   ├── preinit.cxx
│   │   ├── signal.cxx
│   │   ├── signal.hxx
│   │   ├── test.acf
│   │   └── test.idl
│   ├── ole1/
│   │   ├── clidemo/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── clidemo
│   │   │   ├── clidemo.c
│   │   │   ├── clidemo.def
│   │   │   ├── clidemo.h
│   │   │   ├── clidemo.ico
│   │   │   ├── clidemo.rc
│   │   │   ├── clidemo.rcv
│   │   │   ├── cliver.h
│   │   │   ├── demorc.h
│   │   │   ├── dialog.c
│   │   │   ├── dialog.h
│   │   │   ├── dirs
│   │   │   ├── global.h
│   │   │   ├── object.c
│   │   │   ├── object.h
│   │   │   ├── register.c
│   │   │   ├── register.h
│   │   │   ├── stream.c
│   │   │   ├── stream.h
│   │   │   ├── utility.c
│   │   │   └── utility.h
│   │   ├── srvrdemo/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── doc.c
│   │   │   ├── file.c
│   │   │   ├── obj.c
│   │   │   ├── server.c
│   │   │   ├── srvrdemo
│   │   │   ├── srvrdemo.c
│   │   │   ├── srvrdemo.def
│   │   │   ├── srvrdemo.h
│   │   │   ├── srvrdemo.ico
│   │   │   └── srvrdemo.rc
│   │   └── dirs
│   ├── olebind/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── olebind.cxx
│   │   ├── olebind.hxx
│   │   ├── rot.cxx
│   │   ├── tmalloc.cxx
│   │   ├── tmoniker.cxx
│   │   ├── tmoniker.h
│   │   ├── widewrap.cxx
│   │   └── widewrap.h
│   ├── oledll2/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   ├── oledll2.src
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oledll2.src
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── oledll2.src
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── oledll2.c
│   │   ├── oledll2.h
│   │   └── readme
│   ├── oleexts/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oledbg.src
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── oleexts.cpp
│   │   └── oleexts.h
│   ├── oletest/
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── app.cpp
│   │   ├── app.h
│   │   ├── appwin.h
│   │   ├── assert.cpp
│   │   ├── assert.h
│   │   ├── attest.cpp
│   │   ├── attest.h
│   │   ├── cliptest.cpp
│   │   ├── cotest.h
│   │   ├── dataadv.cpp
│   │   ├── dirs
│   │   ├── gendata.cpp
│   │   ├── gendata.h
│   │   ├── genenum.cpp
│   │   ├── genenum.h
│   │   ├── letest.h
│   │   ├── letests.cpp
│   │   ├── oleadv.cpp
│   │   ├── oletest.cpp
│   │   ├── oletest.h
│   │   ├── oletest.rc
│   │   ├── oletst16.def
│   │   ├── oletst16.mak
│   │   ├── output.cpp
│   │   ├── output.h
│   │   ├── stack.cpp
│   │   ├── stack.h
│   │   ├── task.cpp
│   │   ├── task.h
│   │   ├── uthread.cpp
│   │   ├── utils.cpp
│   │   └── utils.h
│   ├── perf/
│   │   ├── idl/
│   │   │   ├── iperf.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── perf.reg
│   │   │   └── sources
│   │   ├── perfcli/
│   │   │   ├── makefile
│   │   │   ├── perfcli.cxx
│   │   │   └── sources
│   │   ├── perfsrv/
│   │   │   ├── makefile
│   │   │   ├── perfsrv.cxx
│   │   │   ├── perfsrv.hxx
│   │   │   ├── sources
│   │   │   ├── wterm.c
│   │   │   └── wterm.h
│   │   ├── perfuuid/
│   │   │   ├── makefile
│   │   │   ├── perfsrvi.c
│   │   │   └── sources
│   │   ├── proxy/
│   │   │   ├── dllentry.c
│   │   │   ├── makefile
│   │   │   ├── prxydll.def
│   │   │   └── sources
│   │   ├── dirs
│   │   └── rel.cmd
│   ├── perf16/
│   │   └── idata/
│   │       ├── client/
│   │       │   ├── datausr.cpp
│   │       │   ├── datausr.h
│   │       │   ├── datausr.ico
│   │       │   ├── idatausr.def
│   │       │   ├── idatausr.rc
│   │       │   ├── make16.inc
│   │       │   ├── make16.mak
│   │       │   ├── makefile
│   │       │   ├── perror.cpp
│   │       │   ├── perror.h
│   │       │   ├── sources
│   │       │   ├── stgmedif.cpp
│   │       │   ├── stpwatch.cpp
│   │       │   └── stpwatch.h
│   │       ├── server/
│   │       │   ├── dataobj.cpp
│   │       │   ├── dataobj.h
│   │       │   ├── edataobj.cpp
│   │       │   ├── edataobj.def
│   │       │   ├── edataobj.h
│   │       │   ├── idataobj.cpp
│   │       │   ├── ienumfe.cpp
│   │       │   ├── make16.inc
│   │       │   ├── make16.mak
│   │       │   ├── makefile
│   │       │   ├── render.cpp
│   │       │   ├── sources
│   │       │   └── stgmedif.cpp
│   │       ├── bookpart.h
│   │       ├── classids.reg
│   │       ├── dirs
│   │       ├── makefil0
│   │       ├── my3216.h
│   │       ├── readme
│   │       └── syshead.h
│   ├── perform/
│   │   ├── cairole/
│   │   │   ├── dll/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── oletest.src
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── oletest.src
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── oletest.src
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── makefile
│   │   │   │   ├── oletest.cxx
│   │   │   │   ├── oletest.def
│   │   │   │   └── testdllx.cxx
│   │   │   ├── svr/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── bmtstsvr.cxx
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── tests/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── bm_activ.cxx
│   │   │   │   ├── bm_activ.hxx
│   │   │   │   ├── bm_alloc.cxx
│   │   │   │   ├── bm_alloc.hxx
│   │   │   │   ├── bm_api.cxx
│   │   │   │   ├── bm_api.hxx
│   │   │   │   ├── bm_cgps.cxx
│   │   │   │   ├── bm_cgps.hxx
│   │   │   │   ├── bm_filio.cxx
│   │   │   │   ├── bm_filio.hxx
│   │   │   │   ├── bm_iid.cxx
│   │   │   │   ├── bm_iid.hxx
│   │   │   │   ├── bm_init.cxx
│   │   │   │   ├── bm_init.hxx
│   │   │   │   ├── bm_marsh.cxx
│   │   │   │   ├── bm_marsh.hxx
│   │   │   │   ├── bm_mrsh2.cxx
│   │   │   │   ├── bm_mrsh2.hxx
│   │   │   │   ├── bm_nest.cxx
│   │   │   │   ├── bm_nest.hxx
│   │   │   │   ├── bm_noise.cxx
│   │   │   │   ├── bm_noise.hxx
│   │   │   │   ├── bm_nstg.cxx
│   │   │   │   ├── bm_nstg.hxx
│   │   │   │   ├── bm_obind.cxx
│   │   │   │   ├── bm_obind.hxx
│   │   │   │   ├── bm_piact.cxx
│   │   │   │   ├── bm_piact.hxx
│   │   │   │   ├── bm_props.cxx
│   │   │   │   ├── bm_props.hxx
│   │   │   │   ├── bm_qi.cxx
│   │   │   │   ├── bm_qi.hxx
│   │   │   │   ├── bm_regis.cxx
│   │   │   │   ├── bm_regis.hxx
│   │   │   │   ├── bm_rot.cxx
│   │   │   │   ├── bm_rot.hxx
│   │   │   │   ├── bm_rpc.cxx
│   │   │   │   ├── bm_rpc.hxx
│   │   │   │   ├── bm_rpc2.cxx
│   │   │   │   ├── bm_rpc2.hxx
│   │   │   │   ├── bm_rrpc.cxx
│   │   │   │   ├── bm_rrpc.hxx
│   │   │   │   ├── bm_sbind.cxx
│   │   │   │   ├── bm_sbind.hxx
│   │   │   │   ├── bm_stg.cxx
│   │   │   │   ├── bm_stg.hxx
│   │   │   │   ├── bmguid.cxx
│   │   │   │   ├── bmp_stg.cxx
│   │   │   │   ├── bmp_stg.hxx
│   │   │   │   ├── bmp_stg2.cxx
│   │   │   │   ├── bmp_test.cxx
│   │   │   │   ├── bmp_test.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── headers.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── oletest.hxx
│   │   │   │   ├── rawrpc_c.c
│   │   │   │   └── rawrpc_x.c
│   │   │   ├── ui/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── bm_cache.cxx
│   │   │   │   ├── bm_cache.hxx
│   │   │   │   ├── bm_clip.cxx
│   │   │   │   ├── bm_clip.hxx
│   │   │   │   ├── bm_crt.cxx
│   │   │   │   ├── bm_crt.hxx
│   │   │   │   ├── bm_crtl.cxx
│   │   │   │   ├── bm_crtl.hxx
│   │   │   │   ├── bm_link.cxx
│   │   │   │   ├── bm_link.hxx
│   │   │   │   ├── bm_load.cxx
│   │   │   │   ├── bm_load.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── headers.cxx
│   │   │   │   ├── hlp_app.cxx
│   │   │   │   ├── hlp_app.hxx
│   │   │   │   ├── hlp_doc.cxx
│   │   │   │   ├── hlp_doc.hxx
│   │   │   │   ├── hlp_ias.cxx
│   │   │   │   ├── hlp_ias.hxx
│   │   │   │   ├── hlp_iocs.cxx
│   │   │   │   ├── hlp_iocs.hxx
│   │   │   │   ├── hlp_iopf.cxx
│   │   │   │   ├── hlp_iopf.hxx
│   │   │   │   ├── hlp_iops.cxx
│   │   │   │   ├── hlp_iops.hxx
│   │   │   │   ├── hlp_site.cxx
│   │   │   │   ├── hlp_site.hxx
│   │   │   │   ├── hlp_util.hxx
│   │   │   │   ├── makefile
│   │   │   │   └── readme
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── common/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── benchmrk.hxx
│   │   │   ├── bm_base.cxx
│   │   │   ├── bm_base.hxx
│   │   │   ├── bm_parse.cxx
│   │   │   ├── bm_parse.hxx
│   │   │   ├── bmcomm.cxx
│   │   │   ├── bmcomm.hxx
│   │   │   ├── bmconfig.cxx
│   │   │   ├── bmdriver.hxx
│   │   │   ├── bminput.cxx
│   │   │   ├── bminput.hxx
│   │   │   ├── bmlog.cxx
│   │   │   ├── bmlog.hxx
│   │   │   ├── bmoutput.cxx
│   │   │   ├── bmoutput.hxx
│   │   │   ├── bmrpc.cxx
│   │   │   ├── cqisrv.cxx
│   │   │   ├── cqisrv.hxx
│   │   │   ├── dirs
│   │   │   ├── rawrpc.h
│   │   │   ├── stopwtch.cxx
│   │   │   ├── stopwtch.hxx
│   │   │   ├── stream.cxx
│   │   │   └── stream.hxx
│   │   ├── driver/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── bm.ini
│   │   │   ├── bm.reg
│   │   │   ├── bmdriver.cxx
│   │   │   ├── bmguid.cxx
│   │   │   ├── dirs
│   │   │   ├── makefil0
│   │   │   └── makefile
│   │   ├── le/
│   │   │   └── create/
│   │   │       ├── makefile
│   │   │       ├── ocperf.cpp
│   │   │       ├── ocperf.reg
│   │   │       └── sources
│   │   ├── procswap/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── procswap.cxx
│   │   ├── rawrpc/
│   │   │   ├── cairo/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── rawrpc.cxx
│   │   │   ├── rawrpc_s.c
│   │   │   └── rawrpc_y.c
│   │   ├── bmcopy.bat
│   │   ├── cairo.inc
│   │   ├── daytona.inc
│   │   ├── dirs
│   │   └── makefile
│   ├── rot/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   └── rotut.cxx
│   ├── server1/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── csrvapp.cxx
│   │   ├── ctestcf.cxx
│   │   ├── ctestemb.cxx
│   │   ├── dirs
│   │   ├── idataobj.cxx
│   │   ├── ioleobj.cxx
│   │   ├── ipersist.cxx
│   │   ├── testsrv.cxx
│   │   ├── testsrv.hxx
│   │   ├── testsrv.ico
│   │   └── testsrv.rc
│   ├── server2/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── headers.cxx
│   │   ├── headers.hxx
│   │   ├── olesrv.cxx
│   │   ├── olesrv.hxx
│   │   ├── smartp.hxx
│   │   ├── wterm.c
│   │   └── wterm.h
│   ├── server3/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   └── fail.cxx
│   ├── simpcntr/
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── app.cpp
│   │   ├── app.h
│   │   ├── dirs
│   │   ├── doc.cpp
│   │   ├── doc.h
│   │   ├── ias.cpp
│   │   ├── ias.h
│   │   ├── iocs.cpp
│   │   ├── iocs.h
│   │   ├── ioipf.cpp
│   │   ├── ioipf.h
│   │   ├── ioips.cpp
│   │   ├── ioips.h
│   │   ├── pre.cpp
│   │   ├── pre.h
│   │   ├── readme.txt
│   │   ├── resource.h
│   │   ├── simpcntr.cpp
│   │   ├── simpcntr.def
│   │   ├── simpcntr.h
│   │   ├── simpcntr.ico
│   │   ├── simpcntr.rc
│   │   ├── site.cpp
│   │   ├── site.h
│   │   ├── tests.cpp
│   │   ├── tests.h
│   │   └── utaccel.h
│   ├── simpdnd/
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── app.cpp
│   │   ├── app.h
│   │   ├── bang.ico
│   │   ├── default.ico
│   │   ├── depend.mk
│   │   ├── dirs
│   │   ├── doc.cpp
│   │   ├── doc.h
│   │   ├── dxferobj.cpp
│   │   ├── dxferobj.h
│   │   ├── enumfetc.h
│   │   ├── filelist.mk
│   │   ├── ias.cpp
│   │   ├── ias.h
│   │   ├── ids.cpp
│   │   ├── ids.h
│   │   ├── idt.cpp
│   │   ├── idt.h
│   │   ├── iocs.cpp
│   │   ├── iocs.h
│   │   ├── pre.cpp
│   │   ├── pre.h
│   │   ├── readme.txt
│   │   ├── resource.h
│   │   ├── simpdnd.cpp
│   │   ├── simpdnd.h
│   │   ├── simpdnd.ico
│   │   ├── simpdnd.rc
│   │   ├── site.cpp
│   │   ├── site.h
│   │   ├── strings.rc
│   │   ├── tests.cpp
│   │   └── tests.h
│   ├── simpsvr/
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── app.cpp
│   │   ├── app.h
│   │   ├── bang.ico
│   │   ├── debug.log
│   │   ├── default.ico
│   │   ├── depend.mk
│   │   ├── dirs
│   │   ├── doc.cpp
│   │   ├── doc.h
│   │   ├── filelist.mk
│   │   ├── icf.cpp
│   │   ├── icf.h
│   │   ├── ido.cpp
│   │   ├── ido.h
│   │   ├── iec.cpp
│   │   ├── iec.h
│   │   ├── ioipao.cpp
│   │   ├── ioipao.h
│   │   ├── ioipo.cpp
│   │   ├── ioipo.h
│   │   ├── ioo.cpp
│   │   ├── ioo.h
│   │   ├── ips.cpp
│   │   ├── ips.h
│   │   ├── makefile
│   │   ├── makefile.new
│   │   ├── obj.cpp
│   │   ├── obj.h
│   │   ├── pre.cpp
│   │   ├── pre.h
│   │   ├── readme.txt
│   │   ├── resource.h
│   │   ├── simpsvr.cpp
│   │   ├── simpsvr.def
│   │   ├── simpsvr.h
│   │   ├── simpsvr.ico
│   │   ├── simpsvr.mak
│   │   ├── simpsvr.prj
│   │   ├── simpsvr.rc
│   │   └── strings.rc
│   ├── stgbvt/
│   │   ├── comtools/
│   │   │   ├── cmdlinew/
│   │   │   │   ├── ascii/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── mac/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── _clw.hxx
│   │   │   │   ├── cbaseall.cxx
│   │   │   │   ├── cbasecmd.cxx
│   │   │   │   ├── cboolcmd.cxx
│   │   │   │   ├── cintcmd.cxx
│   │   │   │   ├── cmdarg.cxx
│   │   │   │   ├── cmdline.cxx
│   │   │   │   ├── cstrlen.cxx
│   │   │   │   ├── cstrlist.cxx
│   │   │   │   ├── culong.cxx
│   │   │   │   ├── depend.mk
│   │   │   │   ├── depend.mk1
│   │   │   │   ├── depend.mk3
│   │   │   │   ├── depend.mk5
│   │   │   │   ├── depend.mk9
│   │   │   │   ├── dirs
│   │   │   │   ├── filelist.mk
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.cxx
│   │   │   │   ├── pch.hxx
│   │   │   │   └── wstrlist.cxx
│   │   │   ├── datagen/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── mac/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── depend.mk
│   │   │   │   ├── depend.mk1
│   │   │   │   ├── depend.mk3
│   │   │   │   ├── depend.mk5
│   │   │   │   ├── depend.mk9
│   │   │   │   ├── dg_ascii.cxx
│   │   │   │   ├── dg_base.cxx
│   │   │   │   ├── dg_bstr.cxx
│   │   │   │   ├── dg_int.cxx
│   │   │   │   ├── dg_real.cxx
│   │   │   │   ├── dg_uni.cxx
│   │   │   │   ├── dirs
│   │   │   │   ├── filelist.mk
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.cxx
│   │   │   │   └── pch.hxx
│   │   │   ├── h/
│   │   │   │   ├── ascii/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── mac/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cmdlinew.hxx
│   │   │   │   ├── comtpch.cxx
│   │   │   │   ├── comtpch.hxx
│   │   │   │   ├── ctmem.hxx
│   │   │   │   ├── depend.mk9
│   │   │   │   ├── dg.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── diswarn.h
│   │   │   │   ├── dummy.cxx
│   │   │   │   ├── filelist.mk
│   │   │   │   ├── log.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── nchar.h
│   │   │   │   ├── pathgen.hxx
│   │   │   │   ├── sift.hxx
│   │   │   │   ├── syncwrap.hxx
│   │   │   │   ├── testsift.hxx
│   │   │   │   ├── uisift.h
│   │   │   │   └── wstrlist.hxx
│   │   │   ├── log/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── mac/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── common.cxx
│   │   │   │   ├── depend.mk
│   │   │   │   ├── depend.mk1
│   │   │   │   ├── depend.mk3
│   │   │   │   ├── depend.mk5
│   │   │   │   ├── depend.mk9
│   │   │   │   ├── dirs
│   │   │   │   ├── filelist.mk
│   │   │   │   ├── log.cxx
│   │   │   │   ├── log.h
│   │   │   │   ├── makefile
│   │   │   │   ├── newlog.cxx
│   │   │   │   ├── pch.cxx
│   │   │   │   └── pch.hxx
│   │   │   ├── memory/
│   │   │   │   ├── cairo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── mac/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── ctmem.cxx
│   │   │   │   ├── depend.mk
│   │   │   │   ├── depend.mk1
│   │   │   │   ├── depend.mk3
│   │   │   │   ├── depend.mk5
│   │   │   │   ├── depend.mk9
│   │   │   │   ├── dirs
│   │   │   │   ├── filelist.mk
│   │   │   │   └── makefile
│   │   │   ├── comasci.mk
│   │   │   ├── comday.mk
│   │   │   ├── comtools.mk
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   └── makefile
│   │   ├── ctolerpc/
│   │   │   ├── include/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── comcfrg.r
│   │   │   │   ├── ctolerpc.cxx
│   │   │   │   ├── ctolerpc.h
│   │   │   │   ├── depend.mk9
│   │   │   │   ├── dummy.cxx
│   │   │   │   ├── filelist.mk
│   │   │   │   ├── killwarn.h
│   │   │   │   ├── macport.h
│   │   │   │   ├── makefile
│   │   │   │   ├── olestr.h
│   │   │   │   └── oletypes.h
│   │   │   ├── olestr/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── mac/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── convert.cxx
│   │   │   │   ├── ctprintf.cxx
│   │   │   │   ├── depend.mk9
│   │   │   │   ├── dirs
│   │   │   │   ├── filelist.mk
│   │   │   │   └── makefile
│   │   │   ├── oletypes/
│   │   │   │   ├── mac/
│   │   │   │   │   ├── mac/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── oletypes.cxx
│   │   │   │   ├── windows/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── oletypes.cxx
│   │   │   │   └── dirs
│   │   │   ├── daytona.mk
│   │   │   ├── dirs
│   │   │   ├── filelist.mk
│   │   │   └── makefile
│   │   ├── ctolestg/
│   │   │   ├── batch/
│   │   │   │   ├── basetsts.bat
│   │   │   │   ├── bvtstg.bat
│   │   │   │   └── bvttsts.bat
│   │   │   ├── common/
│   │   │   │   ├── dbcs/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── mac/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── nin/
│   │   │   │   │   │   ├── comchs.nin
│   │   │   │   │   │   ├── comcht.nin
│   │   │   │   │   │   ├── comjpn.nin
│   │   │   │   │   │   ├── comkor.nin
│   │   │   │   │   │   └── common.nin
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── chicago/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   └── main.cxx
│   │   │   │   │   ├── dbcs.cxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── namelist.chs
│   │   │   │   │   ├── namelist.cht
│   │   │   │   │   ├── namelist.jpn
│   │   │   │   │   └── namelist.kor
│   │   │   │   ├── dfhelp/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── mac/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   └── utest.cxx
│   │   │   │   │   ├── chancedf.cxx
│   │   │   │   │   ├── chancend.cxx
│   │   │   │   │   ├── createdf.cxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── stgwrap.cxx
│   │   │   │   │   ├── util.cxx
│   │   │   │   │   ├── vcnode.cxx
│   │   │   │   │   ├── virtdf.cxx
│   │   │   │   │   └── vsnode.cxx
│   │   │   │   ├── filebyts/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── mac/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── ilkbdf.cxx
│   │   │   │   │   └── ilkbytes.cxx
│   │   │   │   ├── inc/
│   │   │   │   │   ├── automate.hxx
│   │   │   │   │   ├── autoreg.hxx
│   │   │   │   │   ├── cdbghelp.hxx
│   │   │   │   │   ├── chancedf.hxx
│   │   │   │   │   ├── convert.hxx
│   │   │   │   │   ├── copydata.hxx
│   │   │   │   │   ├── creghelp.hxx
│   │   │   │   │   ├── cthread.hxx
│   │   │   │   │   ├── dbcs.hxx
│   │   │   │   │   ├── dbgexts.hxx
│   │   │   │   │   ├── debdlg.dlg
│   │   │   │   │   ├── debdlg.h
│   │   │   │   │   ├── dfheader.hxx
│   │   │   │   │   ├── dfhelp.hxx
│   │   │   │   │   ├── dfworld.hxx
│   │   │   │   │   ├── getcli.h
│   │   │   │   │   ├── getmach.hxx
│   │   │   │   │   ├── ilkbhdr.hxx
│   │   │   │   │   ├── killwarn.h
│   │   │   │   │   ├── listenum.hxx
│   │   │   │   │   ├── priprof.hxx
│   │   │   │   │   ├── semshare.hxx
│   │   │   │   │   ├── stgutil.hxx
│   │   │   │   │   ├── stgwrap.hxx
│   │   │   │   │   ├── tdinc.hxx
│   │   │   │   │   ├── tdlist.hxx
│   │   │   │   │   ├── tdmacros.hxx
│   │   │   │   │   ├── testglob.hxx
│   │   │   │   │   ├── testhelp.hxx
│   │   │   │   │   ├── tstclass.hxx
│   │   │   │   │   ├── usradmn.hxx
│   │   │   │   │   ├── util.hxx
│   │   │   │   │   ├── verapp.rcv
│   │   │   │   │   ├── verdll.rcv
│   │   │   │   │   ├── verify.hxx
│   │   │   │   │   └── virtdf.hxx
│   │   │   │   ├── stgutil/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── mac/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── convert.cxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dumpcmd.cxx
│   │   │   │   │   ├── miscutil.cxx
│   │   │   │   │   └── ntutil.cxx
│   │   │   │   ├── testhelp/
│   │   │   │   │   ├── cairo/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── mac/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── cmdutest/
│   │   │   │   │   │   │   ├── cmdutest.cxx
│   │   │   │   │   │   │   └── dirs
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   └── go.bat
│   │   │   │   │   ├── arghelp.cxx
│   │   │   │   │   ├── cdbgdlg.cxx
│   │   │   │   │   ├── cdbghelp.cxx
│   │   │   │   │   ├── creghelp.cxx
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   ├── tests/
│   │   │   │   ├── stgbase/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stgbase.def
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stgbase.def
│   │   │   │   │   ├── dll/
│   │   │   │   │   │   ├── dllinit.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── res.rc
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stgbase.def
│   │   │   │   │   ├── mac/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── apitests.cxx
│   │   │   │   │   ├── cfrg2048.r
│   │   │   │   │   ├── comtests.cxx
│   │   │   │   │   ├── createdf.cxx
│   │   │   │   │   ├── dftests.cxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── enumtsts.cxx
│   │   │   │   │   ├── flattsts.cxx
│   │   │   │   │   ├── hglbtst.cxx
│   │   │   │   │   ├── ilkbtsts.cxx
│   │   │   │   │   ├── init.cxx
│   │   │   │   │   ├── init.hxx
│   │   │   │   │   ├── irootstg.cxx
│   │   │   │   │   ├── ivcptsts.cxx
│   │   │   │   │   ├── mactests.bat
│   │   │   │   │   ├── misctsts.cxx
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── roottsts.cxx
│   │   │   │   │   ├── runtests.bat
│   │   │   │   │   ├── snbtests.cxx
│   │   │   │   │   ├── stgbase.r
│   │   │   │   │   ├── stgflat.bat
│   │   │   │   │   ├── stgtests.cxx
│   │   │   │   │   ├── stmtests.cxx
│   │   │   │   │   ├── util.cxx
│   │   │   │   │   └── vcpytsts.cxx
│   │   │   │   └── dirs
│   │   │   ├── tools/
│   │   │   │   └── i386/
│   │   │   │       └── fsname.exe
│   │   │   ├── daytona.mk
│   │   │   └── dirs
│   │   ├── bldbvt.bat
│   │   └── readme.txt
│   ├── stgdrt/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── drt.cxx
│   │   ├── drt.hxx
│   │   ├── drtguid.cxx
│   │   ├── headers.cxx
│   │   ├── ilb.cxx
│   │   ├── ilb.hxx
│   │   ├── illeg.cxx
│   │   ├── illeg.hxx
│   │   ├── strlist.cxx
│   │   ├── strlist.hxx
│   │   ├── tests.cxx
│   │   ├── tests.hxx
│   │   ├── util.cxx
│   │   ├── util.hxx
│   │   ├── wrap.cxx
│   │   └── wrap.hxx
│   ├── trktest/
│   │   ├── cairo/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chicago/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── bill.sr2
│   │   ├── dirs
│   │   ├── trk1.bat
│   │   └── trktest.cxx
│   ├── utests16/
│   │   ├── ole2ui/
│   │   │   ├── res/
│   │   │   │   ├── usa/
│   │   │   │   │   ├── bang.ico
│   │   │   │   │   ├── busy.dlg
│   │   │   │   │   ├── convert.dlg
│   │   │   │   │   ├── default.ico
│   │   │   │   │   ├── egares.bmp
│   │   │   │   │   ├── fileopen.dlg
│   │   │   │   │   ├── hivgares.bmp
│   │   │   │   │   ├── icon.dlg
│   │   │   │   │   ├── insobj.dlg
│   │   │   │   │   ├── links.dlg
│   │   │   │   │   ├── pastespl.dlg
│   │   │   │   │   ├── prompt.dlg
│   │   │   │   │   ├── strings.rc
│   │   │   │   │   ├── verlocal.h
│   │   │   │   │   └── vgares.bmp
│   │   │   │   ├── localole.h
│   │   │   │   └── ole2ui.rcv
│   │   │   ├── ole2ui.h
│   │   │   ├── ole2ui.rc
│   │   │   └── strings.rc
│   │   ├── simpdnd/
│   │   │   ├── app.cpp
│   │   │   ├── app.h
│   │   │   ├── doc.cpp
│   │   │   ├── doc.h
│   │   │   ├── dxferobj.cpp
│   │   │   ├── dxferobj.h
│   │   │   ├── ias.cpp
│   │   │   ├── ias.h
│   │   │   ├── ids.cpp
│   │   │   ├── ids.h
│   │   │   ├── idt.cpp
│   │   │   ├── idt.h
│   │   │   ├── iocs.cpp
│   │   │   ├── iocs.h
│   │   │   ├── makefile
│   │   │   ├── pre.cpp
│   │   │   ├── pre.h
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── simpdnd.cpp
│   │   │   ├── simpdnd.h
│   │   │   ├── simpdnd.ico
│   │   │   ├── site.cpp
│   │   │   ├── site.h
│   │   │   ├── spdnd16.def
│   │   │   ├── spdnd16.rc
│   │   │   ├── tests.cpp
│   │   │   └── tests.h
│   │   ├── simpsvr/
│   │   │   ├── app.cpp
│   │   │   ├── app.h
│   │   │   ├── doc.cpp
│   │   │   ├── doc.h
│   │   │   ├── icf.cpp
│   │   │   ├── icf.h
│   │   │   ├── ido.cpp
│   │   │   ├── ido.h
│   │   │   ├── iec.cpp
│   │   │   ├── iec.h
│   │   │   ├── ioipao.cpp
│   │   │   ├── ioipao.h
│   │   │   ├── ioipo.cpp
│   │   │   ├── ioipo.h
│   │   │   ├── ioo.cpp
│   │   │   ├── ioo.h
│   │   │   ├── ips.cpp
│   │   │   ├── ips.h
│   │   │   ├── makefile
│   │   │   ├── obj.cpp
│   │   │   ├── obj.h
│   │   │   ├── pre.cpp
│   │   │   ├── pre.h
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── simpsvr.cpp
│   │   │   ├── simpsvr.h
│   │   │   ├── simpsvr.ico
│   │   │   ├── simpsvr.reg
│   │   │   ├── spsvr16.def
│   │   │   └── spsvr16.rc
│   │   └── makefile.inc
│   ├── uthread/
│   │   ├── at/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oleat.cpp
│   │   │   ├── oleat.src
│   │   │   └── sources
│   │   ├── bt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── olebt.cpp
│   │   │   ├── olebt.src
│   │   │   └── sources
│   │   ├── common/
│   │   │   ├── classdef.cpp
│   │   │   ├── comclass.cpp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── sources.inc
│   │   ├── st/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── olest.cpp
│   │   │   ├── olest.src
│   │   │   └── sources
│   │   ├── comclass.h
│   │   ├── dirs
│   │   └── uthread.h
│   ├── cairo.inc
│   ├── chicago.inc
│   ├── daytona.inc
│   ├── dirs
│   ├── makefil0
│   ├── olebvt.bat
│   ├── oleutest.bat
│   └── oleutest.reg
├── published/
│   ├── dload/
│   │   ├── compch.h
│   │   ├── makefile
│   │   ├── mobsync.c
│   │   ├── ole32.c
│   │   ├── oleaut32.c
│   │   ├── rpcrt4.c
│   │   └── sources
│   ├── idlole/
│   │   ├── comcat/
│   │   │   ├── comcat.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── complus/
│   │   │   ├── comadmin.idl
│   │   │   ├── eventsys.idl
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── transact.idl
│   │   ├── genxie/
│   │   │   ├── comcat.c
│   │   │   ├── makefile
│   │   │   ├── mobsync.idl
│   │   │   ├── mobsyncp.idl
│   │   │   ├── sensevts.idl
│   │   │   ├── sources
│   │   │   └── syncmgr.idl
│   │   ├── h/
│   │   │   └── idlmulti.h
│   │   ├── idl/
│   │   │   ├── callobj.idl
│   │   │   ├── ctxtcall.idl
│   │   │   ├── iaccess.idl
│   │   │   ├── immact.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oaidl.idl
│   │   │   ├── obase.idl
│   │   │   ├── objidl.idl
│   │   │   ├── ocidl.idl
│   │   │   ├── oleidl.idl
│   │   │   ├── pbagex.idl
│   │   │   ├── propidl.idl
│   │   │   ├── sources
│   │   │   ├── storext.idl
│   │   │   ├── unknwn.idl
│   │   │   └── wtypes.idl
│   │   ├── oleext/
│   │   │   ├── idiff.idl
│   │   │   ├── idir.idl
│   │   │   ├── makefile
│   │   │   ├── multpr.idl
│   │   │   ├── oleext.idl
│   │   │   ├── propctr.idl
│   │   │   ├── recinit.idl
│   │   │   ├── recnotfy.idl
│   │   │   ├── recobj.idl
│   │   │   ├── sources
│   │   │   └── version.idl
│   │   ├── public/
│   │   │   ├── callobj.idl
│   │   │   ├── ctxtcall.idl
│   │   │   ├── iaccess.acf
│   │   │   ├── iaccess.idl
│   │   │   ├── immact.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oaidl.acf
│   │   │   ├── oaidl.idl
│   │   │   ├── obase.idl
│   │   │   ├── objidl.idl
│   │   │   ├── ocidl.acf
│   │   │   ├── ocidl.idl
│   │   │   ├── oleidl.idl
│   │   │   ├── pbagex.idl
│   │   │   ├── propidl.idl
│   │   │   ├── sources
│   │   │   ├── storext.idl
│   │   │   ├── unknwn.idl
│   │   │   └── wtypes.idl
│   │   ├── sysmgmt/
│   │   │   ├── aldefs.idl
│   │   │   ├── alrep.idl
│   │   │   ├── altrgt.idl
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── sysmgmt.idl
│   │   ├── tracking/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── trk.idl
│   │   │   ├── trksvr.acf
│   │   │   ├── trksvr.idl
│   │   │   ├── trkwks.acf
│   │   │   └── trkwks.idl
│   │   └── dirs
│   ├── idlrpc/
│   │   └── sd-placeholder
│   ├── inc/
│   │   ├── basetyps.w
│   │   ├── byteordr.wxx
│   │   ├── cfiletim.wxx
│   │   ├── cguid.w
│   │   ├── cobjps.w
│   │   ├── coguid.w
│   │   ├── comsvcs.w
│   │   ├── cor.w
│   │   ├── corhdr.w
│   │   ├── crmcompensator.w
│   │   ├── crmformat.w
│   │   ├── crmlogcontrol.w
│   │   ├── crmmonitor.w
│   │   ├── dtccrm.w
│   │   ├── dtchelp.w
│   │   ├── initguid.w
│   │   ├── isltrack.w
│   │   ├── linkdata.wxx
│   │   ├── makefile
│   │   ├── midles.w
│   │   ├── mtsadmin.w
│   │   ├── mtsadmin_i.c
│   │   ├── mtsevents.w
│   │   ├── mtsgrp.w
│   │   ├── mtx.w
│   │   ├── mtxadmin.w
│   │   ├── mtxadmin_i.c
│   │   ├── mtxattr.w
│   │   ├── mtxdm.w
│   │   ├── ndr64types.w
│   │   ├── ntrpcp.w
│   │   ├── objbase.w
│   │   ├── objerror.w
│   │   ├── ole.w
│   │   ├── ole2.w
│   │   ├── ole2anac.w
│   │   ├── ole2dbg.w
│   │   ├── ole2ver.w
│   │   ├── oleauto.w
│   │   ├── olechar.w
│   │   ├── olectl.w
│   │   ├── oledlg.w
│   │   ├── oledlg.wlg
│   │   ├── oleguid.w
│   │   ├── oletx2xa.w
│   │   ├── otrack.wxx
│   │   ├── propmac.wxx
│   │   ├── propset.w
│   │   ├── propstm.wxx
│   │   ├── propvar.w
│   │   ├── rpc.w
│   │   ├── rpcasync.w
│   │   ├── rpcdce.w
│   │   ├── rpcdcep.w
│   │   ├── rpcndr.w
│   │   ├── rpcnsi.w
│   │   ├── rpcnsip.w
│   │   ├── rpcnterr.w
│   │   ├── rpcproxy.w
│   │   ├── rpcssl.w
│   │   ├── rpcwdt.w
│   │   ├── sens.h
│   │   ├── sensapi.h
│   │   ├── sensapip.h
│   │   ├── sources
│   │   ├── stdclass.wxx
│   │   ├── stdobj.wxx
│   │   ├── svcguid.w
│   │   ├── syncrasp.w
│   │   ├── trkstub.w
│   │   ├── txcoord.w
│   │   ├── txctx.w
│   │   ├── txdtc.w
│   │   ├── xa.w
│   │   └── xolehlp.w
│   ├── lib/
│   │   └── sd-placeholder
│   ├── mc/
│   │   ├── a_first.x
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── oledberr.mc
│   │   ├── readme.txt
│   │   ├── reconcil.mc
│   │   ├── smctlerr.mc
│   │   ├── smgmterr.mc
│   │   ├── sources
│   │   └── z_last.x
│   ├── uuid/
│   │   ├── cguid_i.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── qosguid.c
│   │   ├── sifmt_i.c
│   │   ├── sources
│   │   ├── trkadm_i.c
│   │   ├── trkcom_i.c
│   │   ├── vcguids.c
│   │   ├── wdmguids.c
│   │   └── xenroll_i.c
│   └── dirs
├── rpc/
│   ├── locator/
│   │   ├── client/
│   │   │   ├── autohand.cxx
│   │   │   ├── cbind.cxx
│   │   │   ├── makefile
│   │   │   ├── mem.c
│   │   │   ├── nsi.h
│   │   │   ├── nsiclnt.cxx
│   │   │   ├── nsimgmt.cxx
│   │   │   ├── nsisvr.cxx
│   │   │   ├── nsiutil.hxx
│   │   │   ├── ntutil.cxx
│   │   │   ├── rpcns4.def
│   │   │   ├── rpcns4.rc
│   │   │   ├── sbind.cxx
│   │   │   ├── sources
│   │   │   ├── startsvc.c
│   │   │   ├── startsvc.h
│   │   │   └── util.cxx
│   │   ├── drt/
│   │   │   ├── c/
│   │   │   │   ├── drtc.cxx
│   │   │   │   ├── drtc.orig.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── clean/
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── testclean.cpp
│   │   │   ├── dynamic/
│   │   │   │   ├── exp.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── export/
│   │   │   │   ├── exp.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── drt.idl
│   │   │   │   ├── makefil0
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── drt.hxx
│   │   │   │   ├── drtcom.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── lookup/
│   │   │   │   ├── lkp.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── s/
│   │   │   │   ├── drtp.cxx
│   │   │   │   ├── drts.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── unexport/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── unexp.cxx
│   │   │   └── dirs
│   │   ├── idl/
│   │   │   ├── dirs
│   │   │   ├── loctoloc.acf
│   │   │   ├── loctoloc.idl
│   │   │   ├── makefil0
│   │   │   ├── nsiclt.acf
│   │   │   ├── nsiclt.idl
│   │   │   ├── nsicom.acf
│   │   │   ├── nsicom.idl
│   │   │   ├── nsimgm.acf
│   │   │   ├── nsimgm.idl
│   │   │   ├── nsisvr.acf
│   │   │   └── nsisvr.idl
│   │   ├── nsserver/
│   │   │   ├── inc/
│   │   │   │   ├── abstract.hxx
│   │   │   │   ├── api.hxx
│   │   │   │   ├── brodcast.hxx
│   │   │   │   ├── debug.hxx
│   │   │   │   ├── dsgbl.hxx
│   │   │   │   ├── globals.hxx
│   │   │   │   ├── linklist.hxx
│   │   │   │   ├── locator.hxx
│   │   │   │   ├── locquery.hxx
│   │   │   │   ├── mailslot.hxx
│   │   │   │   ├── master.hxx
│   │   │   │   ├── mutex.hxx
│   │   │   │   ├── objects.hxx
│   │   │   │   ├── readme.txt
│   │   │   │   ├── simplell.hxx
│   │   │   │   ├── skiplist.hxx
│   │   │   │   ├── switch.hxx
│   │   │   │   ├── util.hxx
│   │   │   │   └── var.hxx
│   │   │   ├── src/
│   │   │   │   ├── api.cxx
│   │   │   │   ├── brodcast.cxx
│   │   │   │   ├── debug.cxx
│   │   │   │   ├── dsedit.cxx
│   │   │   │   ├── dsqry.cxx
│   │   │   │   ├── linklist.cxx
│   │   │   │   ├── locator.cxx
│   │   │   │   ├── locator.rc
│   │   │   │   ├── mailslot.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── master.cxx
│   │   │   │   ├── mutex.cxx
│   │   │   │   ├── nt4confg.cxx
│   │   │   │   ├── objects.cxx
│   │   │   │   ├── readme.txt
│   │   │   │   ├── respond.cxx
│   │   │   │   ├── service.cxx
│   │   │   │   ├── simplell.cxx
│   │   │   │   ├── skiplist.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── switch.cxx
│   │   │   │   └── utils.cxx
│   │   │   └── dirs
│   │   └── dirs
│   ├── midl/
│   │   ├── analysis/
│   │   │   ├── allana.hxx
│   │   │   ├── analysis.cxx
│   │   │   ├── analysis.hxx
│   │   │   ├── arrayana.cxx
│   │   │   ├── btana.cxx
│   │   │   ├── makefile
│   │   │   ├── opinfo.cxx
│   │   │   ├── opinfo.hxx
│   │   │   ├── optprop.hxx
│   │   │   ├── procana.cxx
│   │   │   ├── ptrana.cxx
│   │   │   ├── sources
│   │   │   ├── stana.cxx
│   │   │   └── typeana.cxx
│   │   ├── codegen/
│   │   │   ├── allcls.hxx
│   │   │   ├── arraycls.hxx
│   │   │   ├── arraygen.cxx
│   │   │   ├── arrayndr.cxx
│   │   │   ├── auxcls.hxx
│   │   │   ├── becls.hxx
│   │   │   ├── bindcls.cxx
│   │   │   ├── bindcls.hxx
│   │   │   ├── bindndr.cxx
│   │   │   ├── btcls.hxx
│   │   │   ├── btgen.cxx
│   │   │   ├── btndr.cxx
│   │   │   ├── ccb.cxx
│   │   │   ├── ccb.hxx
│   │   │   ├── cgcls.cxx
│   │   │   ├── cgcls.hxx
│   │   │   ├── cgcommon.hxx
│   │   │   ├── cgdump.cxx
│   │   │   ├── cgmain.cxx
│   │   │   ├── cgobject.cxx
│   │   │   ├── cgvisitor.hxx
│   │   │   ├── dtable.cxx
│   │   │   ├── dtable.hxx
│   │   │   ├── filecls.cxx
│   │   │   ├── filecls.hxx
│   │   │   ├── fldcls.hxx
│   │   │   ├── frmtreg.cxx
│   │   │   ├── frmtreg.hxx
│   │   │   ├── frmtstr.cxx
│   │   │   ├── frmtstr.hxx
│   │   │   ├── header.cxx
│   │   │   ├── iid.cxx
│   │   │   ├── ilanaly.cxx
│   │   │   ├── ilanaly.hxx
│   │   │   ├── ilbase.cxx
│   │   │   ├── ilcore.cxx
│   │   │   ├── ilctxt.cxx
│   │   │   ├── ilreg.cxx
│   │   │   ├── ilreg.hxx
│   │   │   ├── ilxlat.cxx
│   │   │   ├── ilxlat.hxx
│   │   │   ├── makefile
│   │   │   ├── misccls.cxx
│   │   │   ├── misccls.hxx
│   │   │   ├── ndr64.cxx
│   │   │   ├── ndrcls.cxx
│   │   │   ├── ndrcls.hxx
│   │   │   ├── netmon.cxx
│   │   │   ├── output.cxx
│   │   │   ├── output.hxx
│   │   │   ├── output1.cxx
│   │   │   ├── paddict.cxx
│   │   │   ├── paddict.hxx
│   │   │   ├── pickle.cxx
│   │   │   ├── pickle.hxx
│   │   │   ├── pipendr.cxx
│   │   │   ├── proccls.cxx
│   │   │   ├── proccls.hxx
│   │   │   ├── procgen.cxx
│   │   │   ├── procndr.cxx
│   │   │   ├── ptrcls.hxx
│   │   │   ├── ptrgen.cxx
│   │   │   ├── ptrndr.cxx
│   │   │   ├── pungent.cxx
│   │   │   ├── resdef.hxx
│   │   │   ├── resdict.cxx
│   │   │   ├── resdict.hxx
│   │   │   ├── resmgr.cxx
│   │   │   ├── resmgr.hxx
│   │   │   ├── sdesc.cxx
│   │   │   ├── sdesc.hxx
│   │   │   ├── sources
│   │   │   ├── stcls.cxx
│   │   │   ├── stcls.hxx
│   │   │   ├── stgen.cxx
│   │   │   ├── stndr.cxx
│   │   │   ├── szbuffer.cxx
│   │   │   ├── treg.cxx
│   │   │   ├── treg.hxx
│   │   │   ├── typecls.hxx
│   │   │   ├── typegen.cxx
│   │   │   ├── typendr.cxx
│   │   │   ├── uact.hxx
│   │   │   ├── unioncls.hxx
│   │   │   ├── uniongen.cxx
│   │   │   └── unionndr.cxx
│   │   ├── common/
│   │   │   ├── cmdana.hxx
│   │   │   ├── cmdutil.cxx
│   │   │   ├── common.hxx
│   │   │   ├── debug.cxx
│   │   │   ├── errdb.h
│   │   │   ├── errhndl.cxx
│   │   │   ├── errors.hxx
│   │   │   ├── idict.cxx
│   │   │   ├── idict.hxx
│   │   │   ├── makefile
│   │   │   ├── mem.cxx
│   │   │   ├── midldebug.h
│   │   │   ├── midlvers.h
│   │   │   ├── nulldefs.h
│   │   │   ├── pragma.cxx
│   │   │   ├── sources
│   │   │   ├── stream.cxx
│   │   │   └── stream.hxx
│   │   ├── driver/
│   │   │   ├── cmdana.cxx
│   │   │   ├── cmdline.h
│   │   │   ├── exec.cxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── midl.rc
│   │   │   ├── ppcmd.cxx
│   │   │   └── sources
│   │   ├── expr/
│   │   │   ├── expr.cxx
│   │   │   ├── expr.hxx
│   │   │   ├── exprpr.cxx
│   │   │   ├── makefile
│   │   │   ├── makexpr.cxx
│   │   │   ├── makexpr.hxx
│   │   │   └── sources
│   │   ├── front/
│   │   │   ├── acfattr.cxx
│   │   │   ├── acfgram.y
│   │   │   ├── attrnode.cxx
│   │   │   ├── clean_y.awk
│   │   │   ├── copyto.cxx
│   │   │   ├── data.cxx
│   │   │   ├── dict.cxx
│   │   │   ├── erep.cxx
│   │   │   ├── filehndl.cxx
│   │   │   ├── fldattr.cxx
│   │   │   ├── grammar.y
│   │   │   ├── gramutil.cxx
│   │   │   ├── gramutil.hxx
│   │   │   ├── lex.cxx
│   │   │   ├── lex.h
│   │   │   ├── lextable.cxx
│   │   │   ├── lextable.hxx
│   │   │   ├── lexutils.cxx
│   │   │   ├── lexutils.hxx
│   │   │   ├── linenum.cxx
│   │   │   ├── listhndl.cxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mbcs.cxx
│   │   │   ├── mbcs.hxx
│   │   │   ├── midl.rc
│   │   │   ├── misc.cxx
│   │   │   ├── miscnode.cxx
│   │   │   ├── nkeyw.c
│   │   │   ├── nodeskl.cxx
│   │   │   ├── pass1.cxx
│   │   │   ├── pass2.cxx
│   │   │   ├── pass3.cxx
│   │   │   ├── pragma.hxx
│   │   │   ├── procnode.cxx
│   │   │   ├── prttype.cxx
│   │   │   ├── semantic.cxx
│   │   │   ├── semutil.cxx
│   │   │   ├── sources
│   │   │   ├── symtable.cxx
│   │   │   ├── walkctxt.cxx
│   │   │   ├── xlatacf.dat
│   │   │   ├── xlatidl.dat
│   │   │   └── yypars.c
│   │   ├── inc/
│   │   │   ├── acfattr.hxx
│   │   │   ├── acferr.hxx
│   │   │   ├── allnodes.hxx
│   │   │   ├── attrlist.hxx
│   │   │   ├── attrnode.hxx
│   │   │   ├── baduse.hxx
│   │   │   ├── buffer.hxx
│   │   │   ├── control.hxx
│   │   │   ├── dict.hxx
│   │   │   ├── ebase.h
│   │   │   ├── filehndl.hxx
│   │   │   ├── fldattr.hxx
│   │   │   ├── idlerr.hxx
│   │   │   ├── linenum.hxx
│   │   │   ├── listhndl.hxx
│   │   │   ├── mapset.hxx
│   │   │   ├── midl64types.h
│   │   │   ├── midlnode.hxx
│   │   │   ├── ndr64tkn.h
│   │   │   ├── ndrtypes.h
│   │   │   ├── nodeskl.hxx
│   │   │   ├── nulldefs.h
│   │   │   ├── operator.hxx
│   │   │   ├── prttype.hxx
│   │   │   ├── semantic.hxx
│   │   │   ├── stubgen.hxx
│   │   │   ├── symtable.hxx
│   │   │   ├── szbuffer.h
│   │   │   ├── textsub.hxx
│   │   │   ├── tlgen.hxx
│   │   │   ├── tokntbl.h
│   │   │   └── walkctxt.hxx
│   │   ├── statistics/
│   │   │   ├── formatsize.out
│   │   │   ├── formatsize.sum
│   │   │   ├── ndralloca.xls
│   │   │   ├── stringinfo.pl
│   │   │   ├── unioninfo.log
│   │   │   ├── unioninfo.pl
│   │   │   ├── unioninfo.sum
│   │   │   └── unioninfo.sum2
│   │   ├── support/
│   │   │   ├── buffer.cxx
│   │   │   ├── freelist.cxx
│   │   │   ├── freelist.hxx
│   │   │   ├── makefile
│   │   │   ├── memory.cxx
│   │   │   └── sources
│   │   ├── typelib/
│   │   │   ├── implib.cxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tlcommon.hxx
│   │   │   ├── tlgen.cxx
│   │   │   ├── tllist.cxx
│   │   │   ├── tllist.hxx
│   │   │   ├── typelib.cxx
│   │   │   └── typelib.hxx
│   │   ├── dirs
│   │   └── sources.inc
│   ├── ndr20/
│   │   ├── amd64/
│   │   │   ├── forward.asm
│   │   │   ├── sources
│   │   │   ├── stblsclt.cxx
│   │   │   └── stubless.asm
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── i386/
│   │   │   ├── forward.c
│   │   │   ├── sources
│   │   │   ├── stblsclt.cxx
│   │   │   └── stubless.asm
│   │   ├── ia64/
│   │   │   ├── forward.s
│   │   │   ├── sources
│   │   │   ├── stblsclt.cxx
│   │   │   └── stubless.s
│   │   ├── async.cxx
│   │   ├── asyncndr.h
│   │   ├── asyncu.cxx
│   │   ├── asyncu.h
│   │   ├── attack.cxx
│   │   ├── attack.h
│   │   ├── auxilary.cxx
│   │   ├── auxilary.h
│   │   ├── bufsize.cxx
│   │   ├── bufsizep.h
│   │   ├── cltcall.cxx
│   │   ├── cssup.cxx
│   │   ├── cssup.h
│   │   ├── cvt.h
│   │   ├── cvtf.cxx
│   │   ├── cvtg.cxx
│   │   ├── cvtglo.cxx
│   │   ├── cvtibm.cxx
│   │   ├── cvtpvt.h
│   │   ├── descrip.h
│   │   ├── dirs
│   │   ├── endian.cxx
│   │   ├── endianp.h
│   │   ├── factory.cxx
│   │   ├── fmtstr.h
│   │   ├── free.cxx
│   │   ├── freep.h
│   │   ├── fullptr.cxx
│   │   ├── fullptr.h
│   │   ├── global.cxx
│   │   ├── hndl.cxx
│   │   ├── hndl.h
│   │   ├── iid.cxx
│   │   ├── interp.h
│   │   ├── interp2.h
│   │   ├── memsize.cxx
│   │   ├── memsizep.h
│   │   ├── misc.cxx
│   │   ├── mrshl.cxx
│   │   ├── mrshlp.cxx
│   │   ├── mrshlp.h
│   │   ├── mulsyntx.cxx
│   │   ├── mulsyntx.h
│   │   ├── ndrole.h
│   │   ├── ndrp.h
│   │   ├── ndrpall.h
│   │   ├── oandr.idl
│   │   ├── pickle.cxx
│   │   ├── picklep.hxx
│   │   ├── pipendr.h
│   │   ├── pipes.cxx
│   │   ├── pointerq.cxx
│   │   ├── pointerq.h
│   │   ├── proxy.cxx
│   │   ├── registry.cxx
│   │   ├── relmrl.cxx
│   │   ├── round.cxx
│   │   ├── rpcssm.cxx
│   │   ├── rpcssm.hxx
│   │   ├── sh.cxx
│   │   ├── sources.inc
│   │   ├── srvcall.cxx
│   │   ├── srvout.cxx
│   │   ├── stream.cxx
│   │   ├── stub.cxx
│   │   ├── testc.c
│   │   ├── tiutil.cxx
│   │   ├── tiutil.h
│   │   ├── typegen.h
│   │   ├── typeinfo.cxx
│   │   ├── typeinfo.h
│   │   ├── udt.cxx
│   │   ├── unmrshl.cxx
│   │   ├── unmrshlp.cxx
│   │   └── unmrshlp.h
│   ├── ndr64/
│   │   ├── ndr64/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── async.cxx
│   │   ├── asyncu.cxx
│   │   ├── asyncu64.h
│   │   ├── asyndr64.h
│   │   ├── auxilary.cxx
│   │   ├── bufsize.cxx
│   │   ├── cltcall.cxx
│   │   ├── dirs
│   │   ├── expr.cxx
│   │   ├── expr.h
│   │   ├── free.cxx
│   │   ├── global.cxx
│   │   ├── hndl.cxx
│   │   ├── hndl.h
│   │   ├── makefile.inc
│   │   ├── memsize.cxx
│   │   ├── misc.cxx
│   │   ├── mrshl.cxx
│   │   ├── mulsyntx.cxx
│   │   ├── ndrp.h
│   │   ├── pickle64.cxx
│   │   ├── pipes.cxx
│   │   ├── pointer.cxx
│   │   ├── pointer.h
│   │   ├── precomp.hxx
│   │   ├── proxy.cxx
│   │   ├── relmrl.cxx
│   │   ├── sources.inc
│   │   ├── srvcall.cxx
│   │   ├── srvout.cxx
│   │   ├── srvwrap.cxx
│   │   └── unmrshl.cxx
│   ├── ndrexts/
│   │   ├── inc/
│   │   │   └── ndrexts.hxx
│   │   ├── jitdump/
│   │   │   ├── jitdump.cxx
│   │   │   ├── jitdump.h
│   │   │   ├── jitdump.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ndrexts/
│   │   │   ├── basicinf.cxx
│   │   │   ├── basicinf.hxx
│   │   │   ├── bufout.cxx
│   │   │   ├── bufout.hxx
│   │   │   ├── format.cxx
│   │   │   ├── format.hxx
│   │   │   ├── globals.cxx
│   │   │   ├── makefile
│   │   │   ├── ndrexts.cxx
│   │   │   ├── ndrexts.rc
│   │   │   ├── ndrexts.src
│   │   │   ├── ndrextsp.hxx
│   │   │   ├── ndrextsv.h
│   │   │   ├── orpcexts.cxx
│   │   │   ├── orpcexts.h
│   │   │   ├── orpcprt.cxx
│   │   │   ├── orpcprt.h
│   │   │   ├── print.cxx
│   │   │   ├── print.hxx
│   │   │   └── sources
│   │   ├── dirs
│   │   └── placefil.txt
│   ├── ndrlib/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ccontext.cxx
│   │   ├── charconv.cxx
│   │   ├── context.hxx
│   │   ├── ctxcoll.cxx
│   │   ├── ctxcoll.hxx
│   │   ├── dataconv.cxx
│   │   ├── dirs
│   │   ├── floatc.cxx
│   │   ├── help.c
│   │   ├── intconv.cxx
│   │   ├── ndrlibp.h
│   │   ├── scontext.cxx
│   │   ├── scontext.hxx
│   │   └── sources.inc
│   ├── ndrmem/
│   │   ├── linklist.cxx
│   │   ├── linklist.hxx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── makeomf.cmd
│   │   ├── ndrmem.cxx
│   │   ├── rpcproxy.c
│   │   └── sources
│   ├── perf/
│   │   ├── common/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── async.c
│   │   │   ├── command.c
│   │   │   ├── dirs
│   │   │   ├── io.c
│   │   │   ├── sources.inc
│   │   │   └── system.c
│   │   ├── context/
│   │   │   ├── context.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── datatran/
│   │   │   ├── client/
│   │   │   │   ├── client.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   └── i386/
│   │   │   │       └── wininet.lib
│   │   │   ├── server/
│   │   │   │   ├── makefile
│   │   │   │   ├── server.c
│   │   │   │   └── sources
│   │   │   ├── datatran.acf
│   │   │   ├── datatran.idl
│   │   │   ├── dirs
│   │   │   ├── dtcommon.c
│   │   │   ├── dtcommon.h
│   │   │   ├── makefil0
│   │   │   ├── makefile
│   │   │   └── readme.txt
│   │   ├── inc/
│   │   │   └── rpcperf.h
│   │   ├── local/
│   │   │   ├── local.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── lpc/
│   │   │   ├── client/
│   │   │   │   ├── client.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── makefile
│   │   │   │   ├── server.c
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── lpctest.h
│   │   ├── postmsg/
│   │   │   ├── client/
│   │   │   │   ├── client.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── makefile
│   │   │   │   ├── server.c
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── pmsgtest.h
│   │   ├── raw/
│   │   │   ├── client/
│   │   │   │   ├── client.c
│   │   │   │   ├── client.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── common/
│   │   │   │   ├── dgnb.c
│   │   │   │   ├── dgsccomn.c
│   │   │   │   ├── makefile
│   │   │   │   ├── nb.c
│   │   │   │   ├── np.c
│   │   │   │   ├── sccomn.c
│   │   │   │   ├── scipx.c
│   │   │   │   ├── sct.c
│   │   │   │   ├── scudp.c
│   │   │   │   ├── scx.c
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── dgnb.h
│   │   │   │   ├── dgsccomn.h
│   │   │   │   ├── msipx.h
│   │   │   │   ├── nb.h
│   │   │   │   ├── np.h
│   │   │   │   ├── rawcom.h
│   │   │   │   ├── sccomn.h
│   │   │   │   ├── scipx.h
│   │   │   │   ├── sct.h
│   │   │   │   ├── scudp.h
│   │   │   │   └── scx.h
│   │   │   ├── server/
│   │   │   │   ├── makefile
│   │   │   │   ├── server.c
│   │   │   │   ├── server.h
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── rawio/
│   │   │   ├── ioclnt.c
│   │   │   ├── ioclnt.h
│   │   │   ├── ioperf.h
│   │   │   ├── iosvr.c
│   │   │   ├── iosvr.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── rpcrt/
│   │   │   ├── client/
│   │   │   │   ├── chicago/
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── client.c
│   │   │   │   ├── dirs
│   │   │   │   └── sources.inc
│   │   │   ├── server/
│   │   │   │   ├── chicago/
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── server.c
│   │   │   │   └── sources.inc
│   │   │   ├── dirs
│   │   │   ├── makefil0
│   │   │   ├── rpcrt.acf
│   │   │   └── rpcrt.idl
│   │   ├── scale/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── rpcrt.acf
│   │   │   ├── rpcrt.idl
│   │   │   ├── rtclnt.c
│   │   │   ├── rtsvr.c
│   │   │   └── sources
│   │   ├── splay/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── splaytre.hxx
│   │   │   ├── splaytre.inl
│   │   │   ├── string.cxx
│   │   │   ├── string.hxx
│   │   │   └── tstsplay.cxx
│   │   ├── syncmgr/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── smgr.acf
│   │   │   ├── smgr.idl
│   │   │   ├── sources
│   │   │   ├── syncclnt.cpp
│   │   │   └── syncman.cpp
│   │   ├── workset/
│   │   │   ├── client/
│   │   │   │   ├── client.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── makefile
│   │   │   │   ├── server.c
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── makefil0
│   │   │   └── rpcws.idl
│   │   ├── dirs
│   │   ├── makefile
│   │   └── readme.txt
│   ├── rpccfg/
│   │   ├── makefile
│   │   ├── rpccfg.cxx
│   │   └── sources
│   ├── runtime/
│   │   ├── charconv/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── charconv.cxx
│   │   │   ├── charconv.hxx
│   │   │   ├── convbvt.cxx
│   │   │   ├── dirs
│   │   │   ├── precomp.hxx
│   │   │   └── sources.inc
│   │   ├── dbgcmd/
│   │   │   ├── dbgrpc.cxx
│   │   │   ├── dbgrpc.rc
│   │   │   ├── makefile
│   │   │   ├── rules.mk
│   │   │   └── sources
│   │   ├── dbglib/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cellutil.cxx
│   │   │   ├── dbginit.cxx
│   │   │   ├── dbglib.hxx
│   │   │   ├── dbgprint.cxx
│   │   │   ├── dirs
│   │   │   ├── precomp.hxx
│   │   │   ├── secname.cxx
│   │   │   ├── secutil.cxx
│   │   │   ├── sources.inc
│   │   │   └── svrutil.cxx
│   │   ├── dll/
│   │   │   ├── chicago/
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── hydra/
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── wx86ndr/
│   │   │   │   └── sources
│   │   │   ├── wx86rt/
│   │   │   │   └── chicago/
│   │   │   │       └── sources
│   │   │   ├── dirs
│   │   │   ├── rpc_authz_support_{0b05a58a-1061-45b9-87bb-fa2b6e0f52ef}.sld
│   │   │   ├── rpc_http_cis_server_{c41d3850-a197-4786-a2a8-b5f8d6dc6432}.sld
│   │   │   ├── rpc_local_{34820203-9a1b-428a-85fd-23c575fc0ea4}.sld
│   │   │   ├── rpc_named_service_{0db47eef-6418-4597-814d-c54866472868}.sld
│   │   │   ├── rpc_remote_over_appletalk_{544a0aa1-ab65-4172-9aa1-359fdecbb005}.sld
│   │   │   ├── rpc_remote_over_named_pipes_{db5d73af-e346-4a5d-a6c7-70ce84d62a4e}.sld
│   │   │   ├── rpc_remote_over_spx_{43ff1e13-be5d-4431-b03f-7f8b6faf805f}.sld
│   │   │   ├── rpc_remote_{aa48c6de-984f-43a2-bff8-ba9c42ca9162}.sld
│   │   │   ├── rpcrt4.rc
│   │   │   ├── rpcrt4.src
│   │   │   ├── secure_rpc_over_kerberos_{f40b7e2f-ed42-47ca-a618-876733ee8cb4}.sld
│   │   │   ├── secure_rpc_over_negotiate_{d7c3803d-3c36-4a12-b84e-66b6714c3187}.sld
│   │   │   ├── secure_rpc_over_ntlm_{050ed2d3-2191-445f-800b-539696bbe1bd}.sld
│   │   │   ├── secure_rpc_over_ssl_{1b50141b-0d7a-4a7c-a0c6-08f7b07604cc}.sld
│   │   │   └── sources.inc
│   │   ├── epmap/
│   │   │   ├── dbgsvr.cxx
│   │   │   ├── dbgsvr.hxx
│   │   │   ├── epmap.c
│   │   │   ├── eptypes.h
│   │   │   ├── local.h
│   │   │   ├── makefile
│   │   │   ├── mqcommon.h
│   │   │   ├── mqmgr.cxx
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   └── worker.c
│   │   ├── exts/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── memory.hxx
│   │   │   ├── nttrans.cxx
│   │   │   ├── rpcdbg.cxx
│   │   │   ├── rpcdbg.def
│   │   │   ├── rpcdbg.doc
│   │   │   ├── rpcdbg.rc
│   │   │   ├── rpcexts.hxx
│   │   │   └── sources.inc
│   │   ├── mtrt/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── align.h
│   │   │   ├── astub.h
│   │   │   ├── async.cxx
│   │   │   ├── bcache.cxx
│   │   │   ├── bcache.hxx
│   │   │   ├── binding.cxx
│   │   │   ├── binding.hxx
│   │   │   ├── bitset.cxx
│   │   │   ├── bitset.hxx
│   │   │   ├── bufapi.cxx
│   │   │   ├── celldef.hxx
│   │   │   ├── cellheap.cxx
│   │   │   ├── cellheap.hxx
│   │   │   ├── clntapip.cxx
│   │   │   ├── compflag.hxx
│   │   │   ├── cryptimp.hxx
│   │   │   ├── dbgcomn.h
│   │   │   ├── dcebind.cxx
│   │   │   ├── dcecclnt.cxx
│   │   │   ├── dcecmisc.cxx
│   │   │   ├── dcecmmn.cxx
│   │   │   ├── dcestrng.cxx
│   │   │   ├── dcesvr.cxx
│   │   │   ├── dcethunk.cxx
│   │   │   ├── dceuuid.cxx
│   │   │   ├── delaytab.cxx
│   │   │   ├── delaytab.hxx
│   │   │   ├── dgclnt.cxx
│   │   │   ├── dgclnt.hxx
│   │   │   ├── dgpkt.cxx
│   │   │   ├── dgpkt.hxx
│   │   │   ├── dgsvr.cxx
│   │   │   ├── dgsvr.hxx
│   │   │   ├── dirs
│   │   │   ├── dispatch.c
│   │   │   ├── dispatch.h
│   │   │   ├── dumpcert.cxx
│   │   │   ├── eeinfo.cxx
│   │   │   ├── eeinfo.hxx
│   │   │   ├── epclnt.cxx
│   │   │   ├── epmap.h
│   │   │   ├── epmapper.cxx
│   │   │   ├── epmgmt.cxx
│   │   │   ├── eventwrp.cxx
│   │   │   ├── gc.cxx
│   │   │   ├── gc.hxx
│   │   │   ├── handle.cxx
│   │   │   ├── handle.hxx
│   │   │   ├── hashtabl.cxx
│   │   │   ├── hashtabl.hxx
│   │   │   ├── hndlsvr.cxx
│   │   │   ├── hndlsvr.hxx
│   │   │   ├── init.cxx
│   │   │   ├── interlck.hxx
│   │   │   ├── linklist.cxx
│   │   │   ├── locks.cxx
│   │   │   ├── locks.hxx
│   │   │   ├── lpcclnt.cxx
│   │   │   ├── lpcclnt.hxx
│   │   │   ├── lpcpack.hxx
│   │   │   ├── lpcsvr.cxx
│   │   │   ├── lpcsvr.hxx
│   │   │   ├── memory.cxx
│   │   │   ├── miscnt.cxx
│   │   │   ├── msgapi.cxx
│   │   │   ├── mutex.cxx
│   │   │   ├── mutex.hxx
│   │   │   ├── mutexwrp.hxx
│   │   │   ├── osfclnt.cxx
│   │   │   ├── osfclnt.hxx
│   │   │   ├── osfpcket.cxx
│   │   │   ├── osfpcket.hxx
│   │   │   ├── osfsvr.cxx
│   │   │   ├── osfsvr.hxx
│   │   │   ├── pipe.cxx
│   │   │   ├── pipe.h
│   │   │   ├── precomp.hxx
│   │   │   ├── principal.cxx
│   │   │   ├── protbind.cxx
│   │   │   ├── protbind.hxx
│   │   │   ├── queue.cxx
│   │   │   ├── queue.hxx
│   │   │   ├── rpccfg.h
│   │   │   ├── rpcerr.h
│   │   │   ├── rpcerrp.h
│   │   │   ├── rpcobj.cxx
│   │   │   ├── rpcobj.hxx
│   │   │   ├── rpcqos.h
│   │   │   ├── rpcssp.h
│   │   │   ├── rpctrans.hxx
│   │   │   ├── rpcuuid.cxx
│   │   │   ├── rpcuuid.hxx
│   │   │   ├── rpcx86.h
│   │   │   ├── sdict.cxx
│   │   │   ├── sdict.hxx
│   │   │   ├── sdict2.cxx
│   │   │   ├── sdict2.hxx
│   │   │   ├── secclnt.cxx
│   │   │   ├── secclnt.hxx
│   │   │   ├── secsvr.hxx
│   │   │   ├── sinfoapi.cxx
│   │   │   ├── sources.inc
│   │   │   ├── sset.cxx
│   │   │   ├── sset.hxx
│   │   │   ├── startsvc.c
│   │   │   ├── startsvc.h
│   │   │   ├── svrapip.cxx
│   │   │   ├── svrbind.cxx
│   │   │   ├── svrbind.hxx
│   │   │   ├── svrmgmt.c
│   │   │   ├── swmr.cxx
│   │   │   ├── swmr.hxx
│   │   │   ├── sysinc.h
│   │   │   ├── testhlp.cxx
│   │   │   ├── testhlp.hxx
│   │   │   ├── thrdctx.hxx
│   │   │   ├── threads.cxx
│   │   │   ├── threads.hxx
│   │   │   ├── time.hxx
│   │   │   ├── tower.cxx
│   │   │   ├── twrproto.h
│   │   │   ├── twrtypes.h
│   │   │   ├── uclnt.cxx
│   │   │   ├── usvr.cxx
│   │   │   ├── util.cxx
│   │   │   ├── util.hxx
│   │   │   ├── uuidsup.cxx
│   │   │   ├── uuidsup.hxx
│   │   │   └── wmlum.h
│   │   ├── rtifs/
│   │   │   ├── conv.acf
│   │   │   ├── conv.idl
│   │   │   ├── convc.acf
│   │   │   ├── convc.idl
│   │   │   ├── dbgidl.acf
│   │   │   ├── dbgidl.idl
│   │   │   ├── eeinfo.acf
│   │   │   ├── eeinfo.idl
│   │   │   ├── epmp.acf
│   │   │   ├── epmp.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mgmt.acf
│   │   │   ├── mgmt.idl
│   │   │   ├── mqmgr.acf
│   │   │   ├── mqmgr.idl
│   │   │   ├── msconv.acf
│   │   │   ├── msconv.idl
│   │   │   ├── nbase.idl
│   │   │   └── sources
│   │   ├── security/
│   │   │   ├── datagram/
│   │   │   │   └── sources
│   │   │   └── sources
│   │   ├── trans/
│   │   │   ├── common/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── wow6432/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── afd.cxx
│   │   │   │   ├── cmap.cxx
│   │   │   │   ├── complete.cxx
│   │   │   │   ├── cookie.cxx
│   │   │   │   ├── cookie.hxx
│   │   │   │   ├── cotrans.cxx
│   │   │   │   ├── cotrans.hxx
│   │   │   │   ├── dbg.hxx
│   │   │   │   ├── dgtrans.cxx
│   │   │   │   ├── dgtrans.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── hndlcach.cxx
│   │   │   │   ├── hndlcach.hxx
│   │   │   │   ├── http2.cxx
│   │   │   │   ├── http2.hxx
│   │   │   │   ├── http2log.hxx
│   │   │   │   ├── httpreg.cxx
│   │   │   │   ├── httprts.cxx
│   │   │   │   ├── httprts.hxx
│   │   │   │   ├── httptran.cxx
│   │   │   │   ├── httptran.hxx
│   │   │   │   ├── ipxname.cxx
│   │   │   │   ├── ipxname.hxx
│   │   │   │   ├── loader.cxx
│   │   │   │   ├── loader.hxx
│   │   │   │   ├── mq.cxx
│   │   │   │   ├── mqtrans.cxx
│   │   │   │   ├── mqtrans.hxx
│   │   │   │   ├── muteximp.cxx
│   │   │   │   ├── nbtrans.cxx
│   │   │   │   ├── nptrans.cxx
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── protocol.cxx
│   │   │   │   ├── protocol.hxx
│   │   │   │   ├── regexp.cxx
│   │   │   │   ├── regexp.hxx
│   │   │   │   ├── rpclt1.def
│   │   │   │   ├── rpclt1.rc
│   │   │   │   ├── sources.inc
│   │   │   │   ├── tower.cxx
│   │   │   │   ├── tower.hxx
│   │   │   │   ├── trans.hxx
│   │   │   │   ├── util.cxx
│   │   │   │   ├── util.hxx
│   │   │   │   ├── whttpimp.cxx
│   │   │   │   ├── whttpimp.hxx
│   │   │   │   ├── wsload.cxx
│   │   │   │   ├── wstrans.cxx
│   │   │   │   ├── wstrans.hxx
│   │   │   │   └── wswrap.hxx
│   │   │   ├── rpcproxy/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rpcproxy.def
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── ecblist.c
│   │   │   │   ├── ecblist.h
│   │   │   │   ├── filter.c
│   │   │   │   ├── filter.h
│   │   │   │   ├── httpreg.c
│   │   │   │   ├── httpreg.h
│   │   │   │   ├── memory.c
│   │   │   │   ├── olist.c
│   │   │   │   ├── olist.h
│   │   │   │   ├── regexp.c
│   │   │   │   ├── regexp.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── registry.h
│   │   │   │   ├── rpcisapi.c
│   │   │   │   ├── rpcproxy.def
│   │   │   │   ├── rpcproxy.rc
│   │   │   │   ├── server.c
│   │   │   │   ├── server.h
│   │   │   │   └── sources.inc
│   │   │   └── dirs
│   │   └── dirs
│   ├── tools/
│   │   ├── erec/
│   │   │   ├── ebase.c
│   │   │   ├── ebase.h
│   │   │   ├── makefile
│   │   │   ├── midleb.rc
│   │   │   └── sources
│   │   ├── pg/
│   │   │   ├── flexcom.h
│   │   │   ├── flexskel.h
│   │   │   ├── gram.c
│   │   │   ├── gram.h
│   │   │   ├── gram.y
│   │   │   ├── lex.h
│   │   │   ├── lex.l
│   │   │   ├── lexyy.c
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── midlpg.rc
│   │   │   ├── read.me
│   │   │   └── sources
│   │   ├── yacc/
│   │   │   ├── template/
│   │   │   │   ├── yypars.bak
│   │   │   │   ├── yypars.c
│   │   │   │   ├── yypars.v1
│   │   │   │   └── yypars.v2
│   │   │   ├── dtxtrn.h
│   │   │   ├── fprot.h
│   │   │   ├── makefile
│   │   │   ├── midlyacc.rc
│   │   │   ├── sources
│   │   │   ├── system.h
│   │   │   ├── util.c
│   │   │   ├── y1.h
│   │   │   ├── y1imp.c
│   │   │   ├── y2.h
│   │   │   ├── y2imp.c
│   │   │   ├── y3.h
│   │   │   ├── y3imp.c
│   │   │   ├── y4.h
│   │   │   ├── y4imp.c
│   │   │   ├── yacc.c
│   │   │   ├── yaccp.exe
│   │   │   ├── yaoput.c
│   │   │   ├── yapack.c
│   │   │   ├── yarout.c
│   │   │   ├── yaryfl.c
│   │   │   ├── ycemty.c
│   │   │   ├── ychcpy.c
│   │   │   ├── ychfnd.c
│   │   │   ├── yclopt.c
│   │   │   ├── yclsur.c
│   │   │   ├── ycpact.c
│   │   │   ├── ycpfir.c
│   │   │   ├── ycpres.c
│   │   │   ├── ycpuni.c
│   │   │   ├── ycpycd.c
│   │   │   ├── ycstsh.c
│   │   │   ├── ydefin.c
│   │   │   ├── ydfout.c
│   │   │   ├── yerror.c
│   │   │   ├── yfdtyp.c
│   │   │   ├── yflset.c
│   │   │   ├── yfnact.c
│   │   │   ├── yg2gen.c
│   │   │   ├── yg2out.c
│   │   │   ├── ygin.c
│   │   │   ├── ygtnm.c
│   │   │   ├── ygttok.c
│   │   │   ├── yhdprd.c
│   │   │   ├── ynxti.c
│   │   │   ├── yosmry.c
│   │   │   ├── yothrs.c
│   │   │   ├── youtpt.c
│   │   │   ├── yprcft.c
│   │   │   ├── yprlok.c
│   │   │   ├── yptitm.c
│   │   │   ├── ysetup.c
│   │   │   ├── yskpcm.c
│   │   │   ├── ysmnam.c
│   │   │   ├── ystagn.c
│   │   │   ├── ystate.c
│   │   │   ├── ystin.c
│   │   │   ├── ystuni.c
│   │   │   ├── ysumry.c
│   │   │   ├── ywarry.c
│   │   │   ├── ywract.c
│   │   │   ├── ywritm.c
│   │   │   ├── ywstat.c
│   │   │   ├── yyless.c
│   │   │   ├── yypars.bak
│   │   │   ├── yypars.c
│   │   │   ├── yypars.v1
│   │   │   └── yywrap.c
│   │   └── dirs
│   ├── uuidgen/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── uuidfmt.c
│   │   ├── uuidfmt.h
│   │   ├── uuidgen.c
│   │   └── uuidgen.rc
│   ├── dirs
│   └── project.mk
├── rpcutil/
│   ├── client.c
│   ├── makefile
│   ├── midluser.c
│   ├── server.c
│   └── sources
├── svcdlls/
│   ├── trksvcs/
│   │   ├── common/
│   │   │   ├── common.cxx
│   │   │   ├── config.cxx
│   │   │   ├── config.hxx
│   │   │   ├── debug.cxx
│   │   │   ├── debug.hxx
│   │   │   ├── eventlog.cxx
│   │   │   ├── fileno.hxx
│   │   │   ├── fileops.cxx
│   │   │   ├── fileops.hxx
│   │   │   ├── makefile
│   │   │   ├── midlallc.c
│   │   │   ├── objidenm.cxx
│   │   │   ├── oplog.cxx
│   │   │   ├── rpccbind.cxx
│   │   │   ├── rpccfg.cxx
│   │   │   ├── rpcsvr.cxx
│   │   │   ├── secure.cxx
│   │   │   ├── sharenum.cxx
│   │   │   ├── sources
│   │   │   ├── svcctrl.cxx
│   │   │   ├── timer.cxx
│   │   │   └── trklib.hxx
│   │   ├── dltadmin/
│   │   │   ├── backup.cxx
│   │   │   ├── cleanvol.cxx
│   │   │   ├── config.cxx
│   │   │   ├── dltadmin.cxx
│   │   │   ├── dltadmin.hxx
│   │   │   ├── dltadmin.rc
│   │   │   ├── enumoid.cxx
│   │   │   ├── link.cxx
│   │   │   ├── makefile
│   │   │   ├── oidsnap.cxx
│   │   │   ├── procact.cxx
│   │   │   ├── refresh.cxx
│   │   │   ├── sources
│   │   │   ├── stubs.cxx
│   │   │   └── svrstat.cxx
│   │   ├── itrkadmn/
│   │   │   ├── frcown.cpp
│   │   │   ├── frcown.h
│   │   │   ├── frcown.rgs
│   │   │   ├── frcown1.bin
│   │   │   ├── itrkadmn.cpp
│   │   │   ├── itrkadmn.def
│   │   │   ├── itrkadmn.hxx
│   │   │   ├── itrkadmn.idl
│   │   │   ├── itrkadmn.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── restore.cpp
│   │   │   ├── restore.h
│   │   │   ├── restore.rgs
│   │   │   ├── restpars.cxx
│   │   │   ├── restpars.hxx
│   │   │   ├── restpars.rgs
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── pch/
│   │   │   ├── dummy.cxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── trkcom/
│   │   │   ├── cfactory.cxx
│   │   │   ├── dlldata.c
│   │   │   ├── filelink.cxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── trkcom.def
│   │   │   ├── trkcom.hxx
│   │   │   └── trkcom.rc
│   │   ├── trkstub/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── stub_trkwks_c.c
│   │   │   ├── stub_trkwks_s.c
│   │   │   └── trkstub.cxx
│   │   ├── trksvr/
│   │   │   ├── crossdom.cxx
│   │   │   ├── dbconn.cxx
│   │   │   ├── denial.cxx
│   │   │   ├── idt_ldap.cxx
│   │   │   ├── intradom.cxx
│   │   │   ├── linkui.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── quota.cxx
│   │   │   ├── res.h
│   │   │   ├── resource.h
│   │   │   ├── schema.ini
│   │   │   ├── seqstg.cxx
│   │   │   ├── sources
│   │   │   ├── svrmain.cxx
│   │   │   ├── svrsvc.cxx
│   │   │   ├── trksvr.def
│   │   │   ├── trksvr.hxx
│   │   │   ├── trksvr.rc
│   │   │   ├── trksvr_sp.c
│   │   │   └── voltab.cxx
│   │   ├── trkwks/
│   │   │   ├── delmgr.cxx
│   │   │   ├── disttrk.hxx
│   │   │   ├── entropy.cxx
│   │   │   ├── log.cxx
│   │   │   ├── logfile.cxx
│   │   │   ├── loghead.cxx
│   │   │   ├── logsect.cxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── munglog.cxx
│   │   │   ├── munglog.hxx
│   │   │   ├── oidindex.cxx
│   │   │   ├── port.cxx
│   │   │   ├── sid.cxx
│   │   │   ├── sources
│   │   │   ├── stub_trksvr_c.c
│   │   │   ├── stub_trkwks_c.c
│   │   │   ├── stubs.cxx
│   │   │   ├── tlog.cxx
│   │   │   ├── trkwks.def
│   │   │   ├── trkwks.hxx
│   │   │   ├── trkwks.rc
│   │   │   ├── trkwks_sp.c
│   │   │   ├── vol.cxx
│   │   │   ├── volcache.cxx
│   │   │   ├── volmap.cxx
│   │   │   ├── volmgr.cxx
│   │   │   ├── wksconfig.cxx
│   │   │   ├── wksconfig.hxx
│   │   │   └── wkssvc.cxx
│   │   ├── utest/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tbackup.cxx
│   │   │   ├── teststub.cxx
│   │   │   ├── tfileoid.rc
│   │   │   ├── tforceown.cxx
│   │   │   ├── tldap.cxx
│   │   │   ├── tlink.cxx
│   │   │   ├── tlink.rc
│   │   │   ├── tmend.rc
│   │   │   ├── toidsnap.cxx
│   │   │   ├── trestore.cxx
│   │   │   ├── tshlink.cxx
│   │   │   ├── ttimer.cxx
│   │   │   ├── ttimer.hxx
│   │   │   ├── ttrkcom.cxx
│   │   │   └── ttunnel.cxx
│   │   ├── dirs
│   │   ├── dumpreg.cmd
│   │   ├── makereg.cmd
│   │   ├── pch.cxx
│   │   ├── regdebug.ini
│   │   ├── regdef.ini
│   │   ├── sources.inc
│   │   ├── trkhost.cmd
│   │   └── update.bat
│   └── dirs
├── winole/
│   ├── client/
│   │   ├── bm.c
│   │   ├── checkptr.c
│   │   ├── cmacs.h
│   │   ├── dde.c
│   │   ├── defcreat.c
│   │   ├── dib.c
│   │   ├── dll.h
│   │   ├── doc.c
│   │   ├── draw.c
│   │   ├── emf.c
│   │   ├── error.c
│   │   ├── generic.c
│   │   ├── le.c
│   │   ├── ledde.c
│   │   ├── main.c
│   │   ├── makefile
│   │   ├── mf.c
│   │   ├── net.c
│   │   ├── ole.c
│   │   ├── ole.rc
│   │   ├── olecli.rcv
│   │   ├── olecli32.def
│   │   ├── pbhandlr.c
│   │   ├── pict.h
│   │   ├── sources
│   │   └── utils.c
│   ├── samples/
│   │   ├── clidemo/
│   │   │   ├── clidemo
│   │   │   ├── clidemo.c
│   │   │   ├── clidemo.def
│   │   │   ├── clidemo.h
│   │   │   ├── clidemo.ico
│   │   │   ├── clidemo.rc
│   │   │   ├── clidemo.rcv
│   │   │   ├── cliver.h
│   │   │   ├── demorc.h
│   │   │   ├── dialog.c
│   │   │   ├── dialog.h
│   │   │   ├── global.h
│   │   │   ├── makefile
│   │   │   ├── object.c
│   │   │   ├── object.h
│   │   │   ├── register.c
│   │   │   ├── register.h
│   │   │   ├── sources
│   │   │   ├── stream.c
│   │   │   ├── stream.h
│   │   │   ├── utility.c
│   │   │   └── utility.h
│   │   ├── srvrdemo/
│   │   │   ├── doc.c
│   │   │   ├── file.c
│   │   │   ├── makefile
│   │   │   ├── obj.c
│   │   │   ├── server.c
│   │   │   ├── sources
│   │   │   ├── srvrdemo
│   │   │   ├── srvrdemo.c
│   │   │   ├── srvrdemo.def
│   │   │   ├── srvrdemo.h
│   │   │   ├── srvrdemo.ico
│   │   │   └── srvrdemo.rc
│   │   └── makefile.sdk
│   ├── server/
│   │   ├── block.c
│   │   ├── checkptr.c
│   │   ├── cmacs.h
│   │   ├── doc.c
│   │   ├── item.c
│   │   ├── makefile
│   │   ├── olesvr.rcv
│   │   ├── olesvr32.def
│   │   ├── sources
│   │   ├── srvr.c
│   │   ├── srvr.h
│   │   ├── srvr.rc
│   │   ├── srvrmain.c
│   │   └── utils.c
│   └── dirs
├── dirs
├── makefil0
└── project.mk
```
