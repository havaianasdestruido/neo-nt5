# shell/

The interactive shell spans Explorer, common controls/dialogs, shell APIs, browser integration, accessibility/applets, themes and policy. It depends on [`base/win32`](../../base/win32), [`windows/core`](../../windows/core) and COM; browser engine/client networking live in [`inetcore/`](inetcore.md). [`shell/dirs`](../../shell/dirs) specifies build order; see [the complete shell catalog](../catalog/shell.md).

For the detailed component guide, see [agents/components/shell.md](../agents/components/shell.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
shell/
├── applets/
│   ├── autorun/
│   │   ├── bla/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dtc/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ent/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── per/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── pro/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── res/
│   │   │   ├── arrow_left_yellow_dis.bmp
│   │   │   ├── arrow_left_yellow_dis_256.bmp
│   │   │   ├── arrow_left_yellow_hover.bmp
│   │   │   ├── arrow_left_yellow_hover_256.bmp
│   │   │   ├── arrow_left_yellow_rest.bmp
│   │   │   ├── arrow_left_yellow_rest_256.bmp
│   │   │   ├── arrow_right_blue_dis.bmp
│   │   │   ├── arrow_right_blue_dis_256.bmp
│   │   │   ├── arrow_right_blue_hover.bmp
│   │   │   ├── arrow_right_blue_hover_256.bmp
│   │   │   ├── arrow_right_blue_rest.bmp
│   │   │   ├── arrow_right_blue_rest_256.bmp
│   │   │   ├── arrow_right_green_dis.bmp
│   │   │   ├── arrow_right_green_dis_256.bmp
│   │   │   ├── arrow_right_green_hover.bmp
│   │   │   ├── arrow_right_green_hover_256.bmp
│   │   │   ├── arrow_right_green_rest.bmp
│   │   │   ├── arrow_right_green_rest_256.bmp
│   │   │   ├── autorun.ico
│   │   │   ├── botband.bmp
│   │   │   ├── botband_256.bmp
│   │   │   ├── bottomfill.bmp
│   │   │   ├── brhand.cur
│   │   │   ├── centerfill.bmp
│   │   │   ├── close_dis.bmp
│   │   │   ├── close_dis_256.bmp
│   │   │   ├── close_hover.bmp
│   │   │   ├── close_hover_256.bmp
│   │   │   ├── close_rest.bmp
│   │   │   ├── close_rest_256.bmp
│   │   │   ├── cloudsflag.bmp
│   │   │   ├── cloudsflag_256.bmp
│   │   │   ├── cloudsflag_rtl.bmp
│   │   │   ├── cloudsflag_rtl_256.bmp
│   │   │   ├── flag.bmp
│   │   │   ├── flag_256.bmp
│   │   │   ├── header.bmp
│   │   │   ├── header_256.bmp
│   │   │   ├── headersub.bmp
│   │   │   ├── headersub_256.bmp
│   │   │   ├── topband.bmp
│   │   │   ├── topband_256.bmp
│   │   │   └── topfill.bmp
│   │   ├── sbs/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── srv/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── autorun.cpp
│   │   ├── autorun.dsw
│   │   ├── autorun.h
│   │   ├── dataitem.cpp
│   │   ├── dataitem.h
│   │   ├── datasrc.cpp
│   │   ├── datasrc.h
│   │   ├── dirs
│   │   ├── dlgapp.cpp
│   │   ├── dlgapp.h
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── resource.rcv
│   │   ├── sources.inc
│   │   ├── util.cpp
│   │   └── util.h
│   ├── cleanup/
│   │   ├── cleanmgr/
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── callback.cpp
│   │   │   ├── callback.h
│   │   │   ├── cleanmgr.cpp
│   │   │   ├── cleanmgr.ico
│   │   │   ├── cleanmgr.manifest
│   │   │   ├── cleanmgr.rc
│   │   │   ├── cleanmgr.rcv
│   │   │   ├── cmstrings.mc
│   │   │   ├── common.h
│   │   │   ├── dirs
│   │   │   ├── diskguid.h
│   │   │   ├── diskutil.cpp
│   │   │   ├── diskutil.h
│   │   │   ├── dmgrdlg.cpp
│   │   │   ├── dmgrdlg.h
│   │   │   ├── dmgrinfo.cpp
│   │   │   ├── dmgrinfo.h
│   │   │   ├── drivlist.cpp
│   │   │   ├── drivlist.h
│   │   │   ├── generic.ico
│   │   │   ├── ids.h
│   │   │   ├── midebug.cpp
│   │   │   ├── msprintf.cpp
│   │   │   ├── msprintf.h
│   │   │   ├── resource.h
│   │   │   ├── seldrive.cpp
│   │   │   ├── seldrive.h
│   │   │   ├── setup.ico
│   │   │   ├── sources.inc
│   │   │   ├── textout.cpp
│   │   │   └── textout.h
│   │   ├── dataclen/
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── chkdsk.ico
│   │   │   ├── ci.ico
│   │   │   ├── common.h
│   │   │   ├── compclen.cpp
│   │   │   ├── compclen.h
│   │   │   ├── compguid.h
│   │   │   ├── compress.ico
│   │   │   ├── dataclen.cpp
│   │   │   ├── dataclen.def
│   │   │   ├── dataclen.h
│   │   │   ├── dataclen.ico
│   │   │   ├── dataclen.rc
│   │   │   ├── dataclen.rcv
│   │   │   ├── dataguid.h
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── midebug.cpp
│   │   │   ├── resource.h
│   │   │   ├── selfreg.inx
│   │   │   └── sources.inc
│   │   ├── fldrclnr/
│   │   │   ├── cleanupwiz.cpp
│   │   │   ├── cleanupwiz.h
│   │   │   ├── dblnul.cpp
│   │   │   ├── dblnul.h
│   │   │   ├── desktop_cleanup.bmp
│   │   │   ├── desktop_cleanup_hd.bmp
│   │   │   ├── dll.cpp
│   │   │   ├── fldrclnr.def
│   │   │   ├── fldrclnr.ico
│   │   │   ├── fldrclnr.rc
│   │   │   ├── fldrclnr.rcv
│   │   │   ├── makefile
│   │   │   ├── priv.h
│   │   │   ├── readme.rtf
│   │   │   ├── resource.h
│   │   │   ├── silent.cpp
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   └── dirs
│   ├── control/
│   │   ├── control.c
│   │   ├── control.def
│   │   ├── control.h
│   │   ├── control.ico
│   │   ├── control.rc
│   │   ├── control.rcv
│   │   ├── init.c
│   │   ├── makefile
│   │   ├── rcids.h
│   │   └── sources
│   ├── grpconv/
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── gcinst.c
│   │   ├── gcinst.h
│   │   ├── group.c
│   │   ├── group.h
│   │   ├── grpconv.def
│   │   ├── grpconv.h
│   │   ├── grpconv.ico
│   │   ├── grpconv.rc
│   │   ├── grpconv.rcv
│   │   ├── init.c
│   │   ├── progman.ico
│   │   ├── rcids.h
│   │   ├── sources.inc
│   │   ├── util.c
│   │   ├── util.h
│   │   └── welcome.bmp
│   ├── taskmgr/
│   │   ├── bitmap1.bmp
│   │   ├── bitmap2.bmp
│   │   ├── bmp00001.bmp
│   │   ├── curruser.ico
│   │   ├── deadcode.cpp
│   │   ├── debug.cpp
│   │   ├── default.ico
│   │   ├── grayuser.ico
│   │   ├── ledlit.bmp
│   │   ├── ledunlit.bmp
│   │   ├── main.cpp
│   │   ├── main.ico
│   │   ├── makefile
│   │   ├── netpage.cpp
│   │   ├── pages.h
│   │   ├── perfpage.cpp
│   │   ├── precomp.h
│   │   ├── procpage.cpp
│   │   ├── ptrarray.cpp
│   │   ├── ptrarray.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── taskmgr.h
│   │   ├── taskmgr.rc
│   │   ├── taskpage.cpp
│   │   ├── tray0.ico
│   │   ├── tray1.ico
│   │   ├── tray10.ico
│   │   ├── tray11.ico
│   │   ├── tray2.ico
│   │   ├── tray3.ico
│   │   ├── tray4.ico
│   │   ├── tray5.ico
│   │   ├── tray6.ico
│   │   ├── tray7.ico
│   │   ├── tray8.ico
│   │   ├── tray9.ico
│   │   ├── trayicon.cpp
│   │   ├── user.ico
│   │   ├── userdlgs.cpp
│   │   ├── userdlgs.h
│   │   ├── userpage.cpp
│   │   └── windowsshell.manifest
│   ├── tourstart/
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── tourstart.cpp
│   │   ├── tourstart.ico
│   │   ├── tourstart.manifest
│   │   ├── tourstart.rc
│   │   ├── tourstart.rcv
│   │   └── watermrk.bmp
│   ├── upgrade/
│   │   ├── res/
│   │   │   ├── back.bmp
│   │   │   ├── back_256.bmp
│   │   │   ├── back_hover.bmp
│   │   │   ├── back_hover_256.bmp
│   │   │   ├── botband.bmp
│   │   │   ├── botband_256.bmp
│   │   │   ├── brhand.cur
│   │   │   ├── cancel.bmp
│   │   │   ├── cancel_256.bmp
│   │   │   ├── cancel_hover.bmp
│   │   │   ├── cancel_hover_256.bmp
│   │   │   ├── centerfill.bmp
│   │   │   ├── close.bmp
│   │   │   ├── close_256.bmp
│   │   │   ├── close_hover.bmp
│   │   │   ├── close_hover_256.bmp
│   │   │   ├── flag.bmp
│   │   │   ├── flag_256.bmp
│   │   │   ├── flag_rtl.bmp
│   │   │   ├── flag_rtl_256.bmp
│   │   │   ├── next.bmp
│   │   │   ├── next_256.bmp
│   │   │   ├── next_hover.bmp
│   │   │   ├── next_hover_256.bmp
│   │   │   ├── panelfill.bmp
│   │   │   ├── radio_off.bmp
│   │   │   ├── radio_off_256.bmp
│   │   │   ├── radio_off_hover.bmp
│   │   │   ├── radio_off_hover_256.bmp
│   │   │   ├── radio_on.bmp
│   │   │   ├── radio_on_256.bmp
│   │   │   ├── radio_on_hover.bmp
│   │   │   ├── radio_on_hover_256.bmp
│   │   │   ├── topband.bmp
│   │   │   ├── topband_256.bmp
│   │   │   └── upgrade.ico
│   │   ├── dlgapp.cpp
│   │   ├── dlgapp.h
│   │   ├── exe.cpp
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── resource.rcv
│   │   ├── sources
│   │   ├── upgauto.inf
│   │   ├── util.cpp
│   │   └── util.h
│   └── dirs
├── browseinfo/
│   ├── tools/
│   │   └── x86/
│   │       └── bscmake.exe
│   ├── gensbrlists.pl
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── browseui/
│   ├── dll/
│   │   ├── browseui.fmap
│   │   ├── browseui.map
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── rc.sed
│   │   └── sources
│   ├── emclient/
│   │   ├── gnumakefile
│   │   ├── ierules.rul
│   │   ├── libem.c
│   │   ├── libem.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── readme.txt
│   │   ├── regdb.cpp
│   │   ├── regdb.h
│   │   ├── sources
│   │   ├── uacount.cpp
│   │   ├── uacount.h
│   │   ├── uareg.h
│   │   └── uemapp.cpp
│   ├── legacy/
│   │   ├── augisf.cpp
│   │   ├── augisf.h
│   │   ├── augm.cpp
│   │   ├── augmisf.h
│   │   ├── channel.cpp
│   │   ├── channel.h
│   │   ├── dpastuff.cpp
│   │   ├── fadetsk.cpp
│   │   ├── fadetsk.h
│   │   ├── htmlbm.cpp
│   │   ├── iaccess.cpp
│   │   ├── iaccess.h
│   │   ├── icotask.cpp
│   │   ├── icotask.h
│   │   ├── isfband.cpp
│   │   ├── isfband.h
│   │   ├── isfmenu.cpp
│   │   ├── isfmenu.h
│   │   ├── makefile
│   │   ├── menuband.cpp
│   │   ├── menuband.h
│   │   ├── menubar.cpp
│   │   ├── menubar.h
│   │   ├── menuisf.cpp
│   │   ├── menuisf.h
│   │   ├── menusite.cpp
│   │   ├── menusite.h
│   │   ├── mnbandid.h
│   │   ├── mnbandlc.rc
│   │   ├── mnbase.cpp
│   │   ├── mnbase.h
│   │   ├── mnfolder.cpp
│   │   ├── mnfolder.h
│   │   ├── mnstatic.cpp
│   │   ├── mnstatic.h
│   │   ├── qlink.cpp
│   │   ├── qlink.h
│   │   ├── sftbar.cpp
│   │   ├── sftbar.h
│   │   ├── sources
│   │   ├── tbmenu.cpp
│   │   ├── tbmenu.h
│   │   └── track.cpp
│   ├── mediabar/
│   │   ├── background.bmp
│   │   ├── corner_top_left.gif
│   │   ├── corner_top_right.gif
│   │   ├── infopage.gif
│   │   ├── loadgraphic.gif
│   │   ├── localtext.js
│   │   ├── mb404.htm
│   │   ├── mb_back.bmp
│   │   ├── mb_back16.bmp
│   │   ├── mb_mute.bmp
│   │   ├── mb_mute16.bmp
│   │   ├── mb_next.bmp
│   │   ├── mb_next16.bmp
│   │   ├── mb_pause.bmp
│   │   ├── mb_pause16.bmp
│   │   ├── mb_play.bmp
│   │   ├── mb_play16.bmp
│   │   ├── mb_popin.bmp
│   │   ├── mb_popin16.bmp
│   │   ├── mb_popout.bmp
│   │   ├── mb_popout16.bmp
│   │   ├── mb_stop.bmp
│   │   ├── mb_stop16.bmp
│   │   ├── mb_volfill.bmp
│   │   ├── mbcommon.js
│   │   ├── mbloading.htm
│   │   ├── mboffline.htm
│   │   ├── mbseekbkgnd.bmp
│   │   ├── mbseekbkgnd16.bmp
│   │   ├── mbseektab.bmp
│   │   ├── mbseektab16.bmp
│   │   ├── mbseekunit.bmp
│   │   ├── mbseekunit16.bmp
│   │   ├── mbstatdef.bmp
│   │   ├── mbvolbkgnd.bmp
│   │   ├── mbvolbkgnd16.bmp
│   │   ├── mbvolfill16.bmp
│   │   ├── mbvolminus.bmp
│   │   ├── mbvolplus.bmp
│   │   ├── mbvoltab.bmp
│   │   ├── mbvoltab16.bmp
│   │   ├── mediabar.css
│   │   ├── mediabar.png
│   │   ├── mediabar256.css
│   │   ├── mediabtn.ico
│   │   ├── mediahot.ico
│   │   ├── mymusic.gif
│   │   ├── myradio.gif
│   │   ├── myvideo.gif
│   │   ├── mywebmusic.gif
│   │   └── note_watermark.gif
│   ├── nt5api/
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   └── sources
│   ├── resdll/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── srcc/
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   └── sources
│   ├── srccpp/
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   └── sources
│   ├── tools/
│   │   ├── makefile
│   │   ├── rot13.cpp
│   │   ├── sources
│   │   └── uadump.cpp
│   ├── accdel.cpp
│   ├── accdel.h
│   ├── aclhist.cpp
│   ├── aclhist.h
│   ├── aclisf.cpp
│   ├── aclisf.h
│   ├── aclmru.cpp
│   ├── aclmulti.cpp
│   ├── aclmulti.h
│   ├── acthread.cpp
│   ├── address.cpp
│   ├── address.h
│   ├── addrlist.cpp
│   ├── addrlist.h
│   ├── admovr2.h
│   ├── aeditbox.cpp
│   ├── apithk.c
│   ├── apithk.h
│   ├── apithk.inc
│   ├── atl.cpp
│   ├── atl.h
│   ├── autocomp.cpp
│   ├── autocomp.h
│   ├── bandobj.cpp
│   ├── bandobj.h
│   ├── bandprxy.cpp
│   ├── bandprxy.h
│   ├── bands.cpp
│   ├── bandsite.cpp
│   ├── bandsite.h
│   ├── basebar.cpp
│   ├── basebar.h
│   ├── bindcb.h
│   ├── brand.bmp
│   ├── brand.cpp
│   ├── brand.h
│   ├── browband.cpp
│   ├── browband.h
│   ├── browbar.cpp
│   ├── browbar.h
│   ├── browbs.cpp
│   ├── browbs.h
│   ├── browmenu.cpp
│   ├── browmenu.h
│   ├── browselc.def
│   ├── browselc.rc
│   ├── browseui.dsp
│   ├── browseui.inc
│   ├── browseui.rc
│   ├── browseui.rcv
│   ├── browseui.src
│   ├── browtb.bmp
│   ├── bsmenu.cpp
│   ├── bsmenu.h
│   ├── button.cpp
│   ├── buttons.bmp
│   ├── buttonsm.bmp
│   ├── chanapp.ico
│   ├── chanbar.cpp
│   ├── chanbar.h
│   ├── channels.ico
│   ├── close.bmp
│   ├── comcatex.cpp
│   ├── comcatex.h
│   ├── commonsb.cpp
│   ├── commonsb.h
│   ├── connect.htm
│   ├── cwndproc.cpp
│   ├── cwndproc.h
│   ├── dbapp.cpp
│   ├── dbapp.h
│   ├── debdump.cpp
│   ├── debug.c
│   ├── deskbar.cpp
│   ├── deskbar.h
│   ├── desktop.h
│   ├── dhuihand.cpp
│   ├── dhuihand.h
│   ├── dirs
│   ├── dllreg.cpp
│   ├── dockbar.cpp
│   ├── dockbar.h
│   ├── droptgt.cpp
│   ├── enumband.cpp
│   ├── enumband.h
│   ├── explore2.cpp
│   ├── explore2.h
│   ├── favorite.ico
│   ├── gfldset.cpp
│   ├── globals.h
│   ├── gnumakefile
│   ├── godef.bmp
│   ├── gohot.bmp
│   ├── group.bmp
│   ├── hnfblock.h
│   ├── iaccess.cpp
│   ├── iaccess.h
│   ├── identity.cpp
│   ├── iedde.h
│   ├── iethread.cpp
│   ├── iface.h
│   ├── imgcache.cpp
│   ├── imgctx.cpp
│   ├── itbar.cpp
│   ├── itbar.h
│   ├── itbdrop.cpp
│   ├── itbdrop.h
│   ├── legacy.h
│   ├── libx.cpp
│   ├── logo.h
│   ├── makefile
│   ├── makefile.inc
│   ├── mbbehave.cpp
│   ├── mbbehave.h
│   ├── mbdrop.cpp
│   ├── mbdrop.h
│   ├── mbutil.cpp
│   ├── mbutil.h
│   ├── mediaband.cpp
│   ├── mediaband.h
│   ├── menubar.cpp
│   ├── menubar.h
│   ├── menuisf.cpp
│   ├── micbrand.bmp
│   ├── mrulist.cpp
│   ├── multimon.cpp
│   ├── newfld.ico
│   ├── nt5.cpp
│   ├── onetree.h
│   ├── player.cpp
│   ├── player.h
│   ├── player.htm
│   ├── priv.h
│   ├── progress.cpp
│   ├── proxy.cpp
│   ├── regkeys.h
│   ├── resource.h
│   ├── rgtreeop.cpp
│   ├── runonnt.c
│   ├── runonnt.h
│   ├── sccls.cpp
│   ├── sccls.h
│   ├── schedule.cpp
│   ├── schedule.h
│   ├── searchext.cpp
│   ├── selfreg.inx
│   ├── shbrows2.cpp
│   ├── shbrows2.h
│   ├── shbrowse.h
│   ├── shdef.bmp
│   ├── shdef16.bmp
│   ├── shdef16h.bmp
│   ├── shdefhi.bmp
│   ├── shellurl.cpp
│   ├── shellurl.h
│   ├── shellurl.tst
│   ├── shhot.bmp
│   ├── shhot16.bmp
│   ├── shhot16h.bmp
│   ├── shhothi.bmp
│   ├── smbrand.bmp
│   ├── snslist.cpp
│   ├── sources.inc
│   ├── srchdef.bmp
│   ├── srchhot.bmp
│   ├── stdafx.cpp
│   ├── stdafx.h
│   ├── tbdef.bmp
│   ├── tbdef16.bmp
│   ├── tbdef16h.bmp
│   ├── tbdefhi.bmp
│   ├── tbhot.bmp
│   ├── tbhot16.bmp
│   ├── tbhot16h.bmp
│   ├── tbhothi.bmp
│   ├── theater.cpp
│   ├── theater.h
│   ├── trsite.h
│   ├── unixstuff.cpp
│   ├── unixstuff.h
│   ├── util.cpp
│   ├── util.h
│   ├── uxbrand.bmp
│   ├── uxmicbrand.bmp
│   ├── uxsmbrand.bmp
│   ├── windowsshell.manifest
│   ├── xbarglyph.cpp
│   └── xbarglyph.h
├── comctl32/
│   ├── policy_6.0/
│   │   ├── xpsp1/
│   │   │   ├── regular/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── comctl.manifest
│   │   │   ├── dirs
│   │   │   └── sources.inc
│   │   └── dirs
│   ├── v5/
│   │   ├── loc/
│   │   │   ├── i386/
│   │   │   │   └── rmerge.exe
│   │   │   ├── ar.rc
│   │   │   ├── ar_nt.rc
│   │   │   ├── br.rc
│   │   │   ├── ca.rc
│   │   │   ├── cn.rc
│   │   │   ├── cs.rc
│   │   │   ├── da.rc
│   │   │   ├── de.rc
│   │   │   ├── el.rc
│   │   │   ├── es.rc
│   │   │   ├── esm.rc
│   │   │   ├── eu.rc
│   │   │   ├── fi.rc
│   │   │   ├── fr.rc
│   │   │   ├── hu.rc
│   │   │   ├── it.rc
│   │   │   ├── iw.rc
│   │   │   ├── ja.rc
│   │   │   ├── ja2.rc
│   │   │   ├── ko.rc
│   │   │   ├── neutral.rc
│   │   │   ├── nl.rc
│   │   │   ├── no.rc
│   │   │   ├── pl.rc
│   │   │   ├── pt.rc
│   │   │   ├── ru.rc
│   │   │   ├── sk.rc
│   │   │   ├── sl.rc
│   │   │   ├── sv.rc
│   │   │   ├── tr.rc
│   │   │   ├── tw.rc
│   │   │   └── vi.rc
│   │   ├── multilingual/
│   │   │   ├── comctl32.fmap
│   │   │   ├── comctl32.prf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── nt5api/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ntc/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ntcpp/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── redist/
│   │   │   ├── ar/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── br/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── ca/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── cn/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── cs/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── da/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── de/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── el/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── en/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── es/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── eu/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── fi/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── fr/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── he/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── hu/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── it/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── ja/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── ko/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── nl/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── no/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── pl/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── pt/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── ru/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── sk/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── sl/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── sv/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── tr/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── tw/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── vi/
│   │   │   │   ├── license.txt
│   │   │   │   └── strings.txt
│   │   │   ├── mkredist.bat
│   │   │   ├── pack.bat
│   │   │   ├── prebind.exe
│   │   │   ├── readme.txt
│   │   │   ├── template.inf
│   │   │   ├── template.sed
│   │   │   └── varreplace.pl
│   │   ├── usonly/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── animate.c
│   │   ├── apithk.c
│   │   ├── apithk.h
│   │   ├── brhand.cur
│   │   ├── ccontrol.h
│   │   ├── ccver.h
│   │   ├── ccverp.h
│   │   ├── comboex.c
│   │   ├── comctl32.inc
│   │   ├── comctl32.map
│   │   ├── comctl32.sld
│   │   ├── comctl32.src
│   │   ├── commctrl.c
│   │   ├── commctrl.rc
│   │   ├── commctrl.rcv
│   │   ├── commctrl.x
│   │   ├── copy.cur
│   │   ├── cstrings.c
│   │   ├── cstrings.h
│   │   ├── ctlspriv.h
│   │   ├── cutils.c
│   │   ├── da.c
│   │   ├── ddproxy.cpp
│   │   ├── dirs
│   │   ├── divider.cur
│   │   ├── divopen.cur
│   │   ├── divopenv.cur
│   │   ├── dlgcset.cpp
│   │   ├── dlgcvt.cpp
│   │   ├── dlgcvt.h
│   │   ├── draglist.c
│   │   ├── east.cur
│   │   ├── en.rc
│   │   ├── error.ico
│   │   ├── features.txt
│   │   ├── filter.bmp
│   │   ├── flat_sb.c
│   │   ├── flat_sb.h
│   │   ├── fontlink.cpp
│   │   ├── fontlink.h
│   │   ├── fwd.c
│   │   ├── gnumakefile
│   │   ├── header.c
│   │   ├── histlg.bmp
│   │   ├── histsm.bmp
│   │   ├── hotkey.c
│   │   ├── hpux.map
│   │   ├── hscroll.bmp
│   │   ├── image.cpp
│   │   ├── image.h
│   │   ├── info.ico
│   │   ├── insert.ico
│   │   ├── ipaddr.c
│   │   ├── listview.c
│   │   ├── listview.h
│   │   ├── lvfile.c
│   │   ├── lvicon.c
│   │   ├── lvlist.c
│   │   ├── lvrept.c
│   │   ├── lvsmall.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mem.c
│   │   ├── mem.h
│   │   ├── menuhelp.c
│   │   ├── mirror.c
│   │   ├── monthcal.c
│   │   ├── monthcal.h
│   │   ├── move.cur
│   │   ├── mru.c
│   │   ├── mvbtn.cur
│   │   ├── ne.cur
│   │   ├── nomove2d.cur
│   │   ├── nomoveh.cur
│   │   ├── nomovev.cur
│   │   ├── north.cur
│   │   ├── notify.c
│   │   ├── nw.cur
│   │   ├── olestuff.cpp
│   │   ├── olestuff.h
│   │   ├── os.c
│   │   ├── pager.cpp
│   │   ├── pager.h
│   │   ├── progress.c
│   │   ├── prpage.c
│   │   ├── prsht.c
│   │   ├── prshti.h
│   │   ├── rcids.h
│   │   ├── reader.c
│   │   ├── rebar.c
│   │   ├── rebar.h
│   │   ├── rlefile.cpp
│   │   ├── rlefile.h
│   │   ├── scdttime.c
│   │   ├── scdttime.h
│   │   ├── scroll2d.bmp
│   │   ├── se.cur
│   │   ├── selfreg.inx
│   │   ├── selrange.cpp
│   │   ├── selrange.h
│   │   ├── sources.inc
│   │   ├── south.cur
│   │   ├── split.cur
│   │   ├── status.c
│   │   ├── stdlg.bmp
│   │   ├── stdsm.bmp
│   │   ├── stop.cur
│   │   ├── strings.c
│   │   ├── subclass.c
│   │   ├── sw.cur
│   │   ├── tab.c
│   │   ├── tab.h
│   │   ├── tbcust.c
│   │   ├── thunk.c
│   │   ├── thunk.h
│   │   ├── toolbar.c
│   │   ├── toolbar.h
│   │   ├── tooltips.c
│   │   ├── trackbar.c
│   │   ├── trackme.c
│   │   ├── treeview.c
│   │   ├── treeview.h
│   │   ├── tvmem.c
│   │   ├── tvpaint.c
│   │   ├── tvscroll.c
│   │   ├── unicwrap.cpp
│   │   ├── unicwrap.h
│   │   ├── unixstuff.cpp
│   │   ├── unixstuff.h
│   │   ├── updown.c
│   │   ├── viewlg.bmp
│   │   ├── viewsm.bmp
│   │   ├── vscroll.bmp
│   │   ├── warning.ico
│   │   ├── west.cur
│   │   └── wrapfns.h
│   ├── v6/
│   │   ├── loc/
│   │   │   ├── i386/
│   │   │   │   └── rmerge.exe
│   │   │   ├── ar.rc
│   │   │   ├── br.rc
│   │   │   ├── ca.rc
│   │   │   ├── cn.rc
│   │   │   ├── cs.rc
│   │   │   ├── da.rc
│   │   │   ├── de.rc
│   │   │   ├── el.rc
│   │   │   ├── es.rc
│   │   │   ├── esm.rc
│   │   │   ├── eu.rc
│   │   │   ├── fi.rc
│   │   │   ├── fr.rc
│   │   │   ├── hu.rc
│   │   │   ├── it.rc
│   │   │   ├── iw.rc
│   │   │   ├── ja.rc
│   │   │   ├── ja2.rc
│   │   │   ├── ko.rc
│   │   │   ├── neutral.rc
│   │   │   ├── nl.rc
│   │   │   ├── no.rc
│   │   │   ├── pl.rc
│   │   │   ├── pt.rc
│   │   │   ├── ru.rc
│   │   │   ├── sk.rc
│   │   │   ├── sl.rc
│   │   │   ├── sv.rc
│   │   │   ├── tr.rc
│   │   │   ├── tw.rc
│   │   │   └── vi.rc
│   │   ├── multilingual/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ntc/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ntc6432/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ntcpp/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── usonly/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── wow6432/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── animate.c
│   │   ├── blur.cpp
│   │   ├── bmimgctx.cpp
│   │   ├── brhand.cur
│   │   ├── button.c
│   │   ├── button.h
│   │   ├── ccontrol.h
│   │   ├── ccver.h
│   │   ├── ccverp.h
│   │   ├── combo.c
│   │   ├── combo.h
│   │   ├── combodir.c
│   │   ├── comboex.c
│   │   ├── comboini.c
│   │   ├── comctl32.dsp
│   │   ├── comctl32.inc
│   │   ├── comctl32.map
│   │   ├── comctl32.src
│   │   ├── commctrl.c
│   │   ├── commctrl.rc
│   │   ├── commctrl.rcv
│   │   ├── controls.manifest
│   │   ├── copy.cur
│   │   ├── crtfree.cpp
│   │   ├── cstrings.c
│   │   ├── cstrings.h
│   │   ├── ctlspriv.h
│   │   ├── cutils.c
│   │   ├── da.c
│   │   ├── ddproxy.cpp
│   │   ├── dirs
│   │   ├── divider.cur
│   │   ├── divopen.cur
│   │   ├── divopenv.cur
│   │   ├── dlgcset.cpp
│   │   ├── dlgcvt.cpp
│   │   ├── dlgcvt.h
│   │   ├── draglist.c
│   │   ├── east.cur
│   │   ├── edit.c
│   │   ├── edit.h
│   │   ├── editml.c
│   │   ├── editrare.c
│   │   ├── editsl.c
│   │   ├── en.rc
│   │   ├── error.ico
│   │   ├── filter.bmp
│   │   ├── flat_sb.c
│   │   ├── flat_sb.h
│   │   ├── fontlink.cpp
│   │   ├── fontlink.h
│   │   ├── fwd.c
│   │   ├── gnumakefile
│   │   ├── header.c
│   │   ├── histlg.bmp
│   │   ├── histsm.bmp
│   │   ├── hotkey.c
│   │   ├── hpux.map
│   │   ├── hscroll.bmp
│   │   ├── image.cpp
│   │   ├── image.h
│   │   ├── imagestream.cpp
│   │   ├── info.ico
│   │   ├── insert.ico
│   │   ├── ipaddr.c
│   │   ├── link.cpp
│   │   ├── listbox.c
│   │   ├── listbox.h
│   │   ├── listbox_ctl1.c
│   │   ├── listbox_ctl2.c
│   │   ├── listbox_ctl3.c
│   │   ├── listview.c
│   │   ├── listview.h
│   │   ├── lvicon.c
│   │   ├── lvlist.c
│   │   ├── lvrept.c
│   │   ├── lvsmall.c
│   │   ├── lvtile.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── markup.cpp
│   │   ├── markup.h
│   │   ├── mem.c
│   │   ├── mem.h
│   │   ├── menuhelp.c
│   │   ├── mirror.c
│   │   ├── monthcal.c
│   │   ├── monthcal.h
│   │   ├── move.cur
│   │   ├── mru.c
│   │   ├── mvbtn.cur
│   │   ├── ne.cur
│   │   ├── nomove2d.cur
│   │   ├── nomoveh.cur
│   │   ├── nomovev.cur
│   │   ├── north.cur
│   │   ├── notify.c
│   │   ├── nw.cur
│   │   ├── os.c
│   │   ├── pager.cpp
│   │   ├── pager.h
│   │   ├── progress.c
│   │   ├── prpage.c
│   │   ├── prsht.c
│   │   ├── prshti.h
│   │   ├── rcids.h
│   │   ├── reader.c
│   │   ├── readermode.c
│   │   ├── rebar.cpp
│   │   ├── rlefile.cpp
│   │   ├── rlefile.h
│   │   ├── scdttime.c
│   │   ├── scdttime.h
│   │   ├── scroll.cpp
│   │   ├── scroll.h
│   │   ├── scroll2d.bmp
│   │   ├── se.cur
│   │   ├── selfreg.inx
│   │   ├── selrange.cpp
│   │   ├── selrange.h
│   │   ├── sources.inc
│   │   ├── south.cur
│   │   ├── split.cur
│   │   ├── srcc.inc
│   │   ├── static.c
│   │   ├── static.h
│   │   ├── status.c
│   │   ├── stdlg.bmp
│   │   ├── stdsm.bmp
│   │   ├── stop.cur
│   │   ├── strings.c
│   │   ├── subclass.c
│   │   ├── sw.cur
│   │   ├── tab.c
│   │   ├── tab.h
│   │   ├── tbcust.c
│   │   ├── thunk.c
│   │   ├── thunk.h
│   │   ├── toolbar.cpp
│   │   ├── toolbar.h
│   │   ├── tooltips.cpp
│   │   ├── trackbar.c
│   │   ├── treeview.c
│   │   ├── treeview.h
│   │   ├── tvmem.c
│   │   ├── tvpaint.c
│   │   ├── tvscroll.c
│   │   ├── unicwrap.h
│   │   ├── unixstuff.cpp
│   │   ├── unixstuff.h
│   │   ├── updown.c
│   │   ├── usrctl32.c
│   │   ├── usrctl32.h
│   │   ├── viewlg.bmp
│   │   ├── viewsm.bmp
│   │   ├── vscroll.bmp
│   │   ├── warning.ico
│   │   └── west.cur
│   ├── win95/
│   │   └── i386/
│   │       ├── cctl1632.asm
│   │       └── readme.txt
│   ├── commonimagelist.h
│   └── dirs
├── comdlg32/
│   ├── ntcpp/
│   │   ├── makefile
│   │   └── sources
│   ├── w95cpp/
│   │   ├── makefile
│   │   └── sources
│   ├── win95/
│   │   ├── i386/
│   │   │   ├── dlgthk.asm
│   │   │   └── readme.txt
│   │   ├── makefile
│   │   └── sources
│   ├── winnt/
│   │   ├── makefile
│   │   └── sources
│   ├── cdids.h
│   ├── collate.ico
│   ├── color.c
│   ├── color.h
│   ├── color2.c
│   ├── comdlg32.def
│   ├── comdlg32.h
│   ├── comdlg32.ord
│   ├── comdlg32.rc
│   ├── d32tlog.cpp
│   ├── d32tlog.h
│   ├── data.c
│   ├── debug.c
│   ├── desktop.bmp
│   ├── dirs
│   ├── dlgs.c
│   ├── filebmps.bmp
│   ├── filemru.cpp
│   ├── filemru.h
│   ├── filenew.cpp
│   ├── filenew.h
│   ├── fileopen.c
│   ├── fileopen.h
│   ├── find.c
│   ├── find.h
│   ├── font.bmp
│   ├── font.c
│   ├── font.h
│   ├── init.c
│   ├── isz.h
│   ├── l_horz.ico
│   ├── l_none.ico
│   ├── l_vert.ico
│   ├── landscap.ico
│   ├── nocoll8.ico
│   ├── p_horz.ico
│   ├── p_none.ico
│   ├── p_vert.ico
│   ├── parse.c
│   ├── portrait.ico
│   ├── precomp.h
│   ├── printer.ico
│   ├── printnew.cpp
│   ├── printnew.dlg
│   ├── printnew.h
│   ├── prnsetup.c
│   ├── prnsetup.h
│   ├── psstampl.ico
│   ├── psstampp.ico
│   ├── sources.inc
│   ├── srccpp.inc
│   ├── util.cpp
│   └── util.h
├── cpls/
│   ├── appwzdui/
│   │   ├── html/
│   │   │   ├── accel.htc
│   │   │   ├── add.gif
│   │   │   ├── add.js
│   │   │   ├── add_lg.gif
│   │   │   ├── arp.css
│   │   │   ├── bplate.js
│   │   │   ├── branding.gif
│   │   │   ├── config.js
│   │   │   ├── config_lg.gif
│   │   │   ├── def_freq.htm
│   │   │   ├── def_size.htm
│   │   │   ├── default.hta
│   │   │   ├── dlg.js
│   │   │   ├── install_lg.gif
│   │   │   ├── listbox.htc
│   │   │   ├── places.htc
│   │   │   ├── preload.js
│   │   │   ├── remove.gif
│   │   │   ├── remove.js
│   │   │   ├── support.htm
│   │   │   ├── title_icon.gif
│   │   │   ├── util.js
│   │   │   ├── winupd.gif
│   │   │   └── winupd_lg.gif
│   │   ├── nt4c/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── nt5api/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ntc/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── srcc/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── w5api/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── w95c/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── winnt4/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── wnt4/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── adcctl.cpp
│   │   ├── adcctl.h
│   │   ├── adcctl.rgs
│   │   ├── apithk.c
│   │   ├── apithk.h
│   │   ├── apithk.inc
│   │   ├── applist.c
│   │   ├── appmgr.cpp
│   │   ├── appmgr.h
│   │   ├── appmgr.inc
│   │   ├── appsize.cpp
│   │   ├── appsize.h
│   │   ├── appwiz.c
│   │   ├── appwiz.h
│   │   ├── appwiz.ico
│   │   ├── appwiz.inc
│   │   ├── appwiz.ini
│   │   ├── appwiz.rc
│   │   ├── appwiz.rcv
│   │   ├── appwiz.src
│   │   ├── appwizid.h
│   │   ├── arp.cpp
│   │   ├── arp.h
│   │   ├── arp.ui
│   │   ├── arp0.bmp
│   │   ├── arp1.bmp
│   │   ├── arp2.bmp
│   │   ├── arp3.bmp
│   │   ├── arp4.bmp
│   │   ├── arpctl.idl
│   │   ├── arpstylestd.ui
│   │   ├── arpstyletheme.ui
│   │   ├── arpx.bmp
│   │   ├── arpx1.bmp
│   │   ├── awthunk.c
│   │   ├── awthunk.h
│   │   ├── browse.c
│   │   ├── carpctl.rgs
│   │   ├── cctl.cpp
│   │   ├── cctl.h
│   │   ├── chgusr.c
│   │   ├── chkboxs.bmp
│   │   ├── confopt.c
│   │   ├── confwiz.bmp
│   │   ├── darapp.cpp
│   │   ├── darapp.h
│   │   ├── darenum.cpp
│   │   ├── darenum.h
│   │   ├── darpub.cpp
│   │   ├── darpub.h
│   │   ├── datasrc.cpp
│   │   ├── datasrc.h
│   │   ├── debug.cpp
│   │   ├── dirs
│   │   ├── dlinst.cpp
│   │   ├── dlinst.h
│   │   ├── dll.cpp
│   │   ├── dlldatax.c
│   │   ├── dlldatax.h
│   │   ├── dump.c
│   │   ├── dump.h
│   │   ├── event.cpp
│   │   ├── event.h
│   │   ├── events.h
│   │   ├── findapp.cpp
│   │   ├── findapp.h
│   │   ├── flopinst.ico
│   │   ├── folder.c
│   │   ├── gettitle.c
│   │   ├── iface.h
│   │   ├── install.bmp
│   │   ├── instapp.cpp
│   │   ├── instapp.h
│   │   ├── instenum.cpp
│   │   ├── instenum.h
│   │   ├── instshld.ico
│   │   ├── legacy.bmp
│   │   ├── link.c
│   │   ├── listinst.ico
│   │   ├── makefile.inc
│   │   ├── msdos.c
│   │   ├── mtxarray.cpp
│   │   ├── mtxarray.h
│   │   ├── ocsetup.reg
│   │   ├── pickicon.c
│   │   ├── priv.h
│   │   ├── progress.bmp
│   │   ├── pubenum.cpp
│   │   ├── pubenum.h
│   │   ├── resource.h
│   │   ├── sccls.c
│   │   ├── sccls.h
│   │   ├── scripts.cpp
│   │   ├── scripts.h
│   │   ├── selfreg.inx
│   │   ├── setup.c
│   │   ├── setupenum.cpp
│   │   ├── setupenum.h
│   │   ├── shappmgrp.idl
│   │   ├── shlwapi.c
│   │   ├── shortcut.bmp
│   │   ├── slowfind.cpp
│   │   ├── slowfind.h
│   │   ├── sources.inc
│   │   ├── srcc.inc
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── tasks.cpp
│   │   ├── tasks.h
│   │   ├── todo
│   │   ├── uninstal.c
│   │   ├── uninstal.ico
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── windowsshell.manifest
│   │   ├── worker.cpp
│   │   ├── worker.h
│   │   └── wshioctl.h
│   ├── common/
│   │   ├── deskcmmn.cpp
│   │   ├── deskcmmn.h
│   │   ├── deskcplext.h
│   │   ├── propsext.cpp
│   │   └── propsext.h
│   ├── deskadp/
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── adapter.ico
│   │   ├── deskadp.cpp
│   │   ├── deskadp.h
│   │   ├── deskadp.rc
│   │   ├── deskadp.src
│   │   ├── dirs
│   │   ├── propsext.cpp
│   │   ├── resource.h
│   │   ├── setdrw.cpp
│   │   ├── sources.inc
│   │   └── windowsshell.manifest
│   ├── deskmon/
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── deskcmmn.cpp
│   │   ├── deskmon.cpp
│   │   ├── deskmon.h
│   │   ├── deskmon.rc
│   │   ├── deskmon.src
│   │   ├── dirs
│   │   ├── monitor.ico
│   │   ├── propsext.cpp
│   │   ├── resource.h
│   │   ├── sources.inc
│   │   └── windowsshell.manifest
│   ├── desknt5/
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── backdlg.cpp
│   │   ├── debug.cpp
│   │   ├── desk.cpp
│   │   ├── desk.h
│   │   ├── desk.ico
│   │   ├── desk.rc
│   │   ├── desk.src
│   │   ├── deskcmmn.cpp
│   │   ├── deskdbg.h
│   │   ├── deskid.h
│   │   ├── dirs
│   │   ├── energyst.bmp
│   │   ├── init.cpp
│   │   ├── install2.cpp
│   │   ├── look.h
│   │   ├── ntreg.cpp
│   │   ├── ntreg.hxx
│   │   ├── ocpage.cpp
│   │   ├── precomp.h
│   │   ├── sources.inc
│   │   ├── util.cpp
│   │   ├── util.h
│   │   └── windowsshell.manifest
│   ├── deskpan/
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── deskpan.cpp
│   │   ├── deskpan.h
│   │   ├── deskpan.rc
│   │   ├── deskpan.src
│   │   ├── dirs
│   │   ├── propsext.cpp
│   │   ├── resource.h
│   │   └── sources.inc
│   ├── deskperf/
│   │   ├── regini/
│   │   │   └── deskperf.ini
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── deskcmmn.cpp
│   │   ├── deskperf.cpp
│   │   ├── deskperf.h
│   │   ├── deskperf.rc
│   │   ├── deskperf.src
│   │   ├── dirs
│   │   ├── monitor.ico
│   │   ├── propsext.cpp
│   │   ├── resource.h
│   │   ├── sources.inc
│   │   └── windowsshell.manifest
│   ├── inetcpl/
│   │   ├── dll/
│   │   │   ├── gnumakefile
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── ntapi/
│   │   │   ├── gnumakefile
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── resdll/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── access.ico
│   │   ├── activex.ico
│   │   ├── advanced.cpp
│   │   ├── aliases.cpp
│   │   ├── apithk.c
│   │   ├── apithk.h
│   │   ├── apithk.inc
│   │   ├── appear.ico
│   │   ├── autocfg.ico
│   │   ├── blank.htm
│   │   ├── browse.ico
│   │   ├── buttons.bmp
│   │   ├── cache.ico
│   │   ├── cachecpl.cpp
│   │   ├── cachecpl.h
│   │   ├── call.ico
│   │   ├── certific.ico
│   │   ├── clsutil.cpp
│   │   ├── clsutil.h
│   │   ├── congen.ico
│   │   ├── connectn.cpp
│   │   ├── content.cpp
│   │   ├── crypto.ico
│   │   ├── debug.cpp
│   │   ├── dirs
│   │   ├── dlylddll.cpp
│   │   ├── dlylddll.h
│   │   ├── download.ico
│   │   ├── exclam.ico
│   │   ├── foldsep.ico
│   │   ├── fonts.cpp
│   │   ├── fonts.ico
│   │   ├── general.cpp
│   │   ├── gnumakefile
│   │   ├── history.ico
│   │   ├── home.ico
│   │   ├── htmldoc.ico
│   │   ├── image.ico
│   │   ├── inetcpl.def
│   │   ├── inetcpl.fmap
│   │   ├── inetcpl.ico
│   │   ├── inetcpl.inc
│   │   ├── inetcpl.map
│   │   ├── inetcpl.rc
│   │   ├── inetcpl.rcv
│   │   ├── inetcplc.rc
│   │   ├── inetcpld.rc
│   │   ├── inetcplp.h
│   │   ├── inetcver.h
│   │   ├── inethelp.cpp
│   │   ├── init.cpp
│   │   ├── java.ico
│   │   ├── jitalert.bmp
│   │   ├── lang.cpp
│   │   ├── lanncon.ico
│   │   ├── links.ico
│   │   ├── mailnews.ico
│   │   ├── mainwnd.cpp
│   │   ├── message.ico
│   │   ├── misc.ico
│   │   ├── multimed.ico
│   │   ├── nottrust.ico
│   │   ├── oe.ico
│   │   ├── other.ico
│   │   ├── pch.cpp
│   │   ├── phone.ico
│   │   ├── printer.ico
│   │   ├── priv.ico
│   │   ├── privacy.cpp
│   │   ├── privacy.ico
│   │   ├── privacyxp.ico
│   │   ├── privimp.ico
│   │   ├── process.cpp
│   │   ├── process.h
│   │   ├── programs.cpp
│   │   ├── proxy.ico
│   │   ├── proxysup.cpp
│   │   ├── prs_info.ico
│   │   ├── rascon.ico
│   │   ├── ratings.ico
│   │   ├── regutil.cpp
│   │   ├── resource.h
│   │   ├── safecont.ico
│   │   ├── script.ico
│   │   ├── search.ico
│   │   ├── security.cpp
│   │   ├── security.ico
│   │   ├── selfreg.inx
│   │   ├── shalias.cpp
│   │   ├── shassoc.cpp
│   │   ├── toolbar.ico
│   │   ├── trusted.ico
│   │   ├── unixstuff.cpp
│   │   ├── unixstuff.h
│   │   ├── user.ico
│   │   ├── util.cpp
│   │   ├── viewers.ico
│   │   ├── wallet.ico
│   │   ├── webjit.rc
│   │   ├── webjitres.h
│   │   ├── xfont.ico
│   │   ├── yellow.ico
│   │   ├── zone.ico
│   │   └── zone_int.ico
│   ├── main/
│   │   ├── admfldsh.ico
│   │   ├── applet.h
│   │   ├── clklock.ico
│   │   ├── dblclk.ico
│   │   ├── delay.ico
│   │   ├── drvaplet.c
│   │   ├── drvaplet.h
│   │   ├── fake.c
│   │   ├── fldr_clo.ico
│   │   ├── fldr_opn.ico
│   │   ├── fntfldsh.ico
│   │   ├── jacknbox.avi
│   │   ├── keybd.c
│   │   ├── keybd.ico
│   │   ├── keybdspd.c
│   │   ├── main.c
│   │   ├── main.def
│   │   ├── main.h
│   │   ├── main.rc
│   │   ├── makefile
│   │   ├── mouse.bmp
│   │   ├── mouse.c
│   │   ├── mouse.ico
│   │   ├── mousebut.c
│   │   ├── mousectl.c
│   │   ├── mousectl.h
│   │   ├── mousehlp.h
│   │   ├── mousemov.c
│   │   ├── mouseptr.c
│   │   ├── mousewhl.c
│   │   ├── prtfldsh.ico
│   │   ├── pspeed.ico
│   │   ├── pt02.ico
│   │   ├── pt03.ico
│   │   ├── pt04.ico
│   │   ├── rc.h
│   │   ├── repeat.ico
│   │   ├── sglclk.ico
│   │   ├── snapto.ico
│   │   ├── sonar.ico
│   │   ├── sources
│   │   ├── util.c
│   │   ├── util.h
│   │   ├── vanish.ico
│   │   ├── wheel.ico
│   │   └── windowsshell.manifest
│   ├── nusrmgr/
│   │   ├── html/
│   │   │   ├── accountpage.htm
│   │   │   ├── accountpage.js
│   │   │   ├── acct_common.js
│   │   │   ├── advpage.htm
│   │   │   ├── advpage.js
│   │   │   ├── blue.css
│   │   │   ├── body.htc
│   │   │   ├── changepage.htm
│   │   │   ├── chg_common.js
│   │   │   ├── classic.css
│   │   │   ├── createpage.htm
│   │   │   ├── createpage.js
│   │   │   ├── createpage2.htm
│   │   │   ├── createpage2.js
│   │   │   ├── deletepage.htm
│   │   │   ├── deletepage.js
│   │   │   ├── deletepage2.htm
│   │   │   ├── deletepage2.js
│   │   │   ├── enableguest.htm
│   │   │   ├── helptest.hta
│   │   │   ├── homestead.css
│   │   │   ├── localtext.js
│   │   │   ├── mainpage.htm
│   │   │   ├── mainpage.js
│   │   │   ├── mainpage2.htm
│   │   │   ├── metallic.css
│   │   │   ├── name_common.js
│   │   │   ├── namepage.htm
│   │   │   ├── namepage.js
│   │   │   ├── nusrmgr.css
│   │   │   ├── nusrmgr.hta
│   │   │   ├── nusrmgr.js
│   │   │   ├── passport.htm
│   │   │   ├── passport.js
│   │   │   ├── passwordpage.htm
│   │   │   ├── passwordpage2.htm
│   │   │   ├── picturepage.htm
│   │   │   ├── picturepage.js
│   │   │   ├── popup.htc
│   │   │   ├── popup.js
│   │   │   ├── pw_common.js
│   │   │   ├── pwchange_o.htm
│   │   │   ├── pwcreate.htm
│   │   │   ├── pwcreate_o.htm
│   │   │   ├── removepassword.htm
│   │   │   ├── removepassword.js
│   │   │   └── selectable.htc
│   │   ├── res/
│   │   │   ├── camera.ico
│   │   │   ├── guest_disabled.bmp
│   │   │   ├── helpdoc.ico
│   │   │   ├── stfind_3.ico
│   │   │   ├── tbdef.bmp
│   │   │   ├── tbdefhi.bmp
│   │   │   ├── tbhot.bmp
│   │   │   ├── tbhothi.bmp
│   │   │   ├── uapic.ico
│   │   │   ├── users.ico
│   │   │   ├── users32.gif
│   │   │   └── users32.ico
│   │   ├── commondialog.cpp
│   │   ├── commondialog.h
│   │   ├── cpl.cpp
│   │   ├── debug.cpp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── nusrmgr.cpp
│   │   ├── nusrmgr.idl
│   │   ├── nusrmgr.manifest
│   │   ├── nusrmgr.rc
│   │   ├── nusrmgr.rcv
│   │   ├── nusrmgr.src
│   │   ├── passportmanager.cpp
│   │   ├── passportmanager.h
│   │   ├── resource.h
│   │   ├── selfreg.inx
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── toolbar.cpp
│   │   └── toolbar.h
│   ├── plus/
│   │   ├── old_src/
│   │   │   ├── addon.h
│   │   │   ├── clssfact.cpp
│   │   │   ├── clssfact.h
│   │   │   ├── makefile
│   │   │   ├── pickicon.cpp
│   │   │   ├── pickicon.h
│   │   │   ├── plustab.cpp
│   │   │   ├── plustab.def
│   │   │   ├── plustab.h
│   │   │   ├── plustab.mak
│   │   │   ├── plustab.rc
│   │   │   ├── plustab.rcv
│   │   │   ├── plustab.reg
│   │   │   ├── precomp.hxx
│   │   │   ├── propsext.cpp
│   │   │   ├── propsext.h
│   │   │   ├── rc.h
│   │   │   ├── regutils.cpp
│   │   │   ├── regutils.h
│   │   │   └── sources
│   │   ├── addon.h
│   │   ├── debug.cpp
│   │   ├── effectsadvpg.cpp
│   │   ├── effectsadvpg.h
│   │   ├── effectsbasepg.cpp
│   │   ├── effectsbasepg.h
│   │   ├── makefile
│   │   ├── plustab.def
│   │   ├── plustab.rc
│   │   ├── plustab.reg
│   │   ├── precomp.hxx
│   │   ├── propsext.cpp
│   │   ├── rc.h
│   │   ├── regutils.cpp
│   │   ├── regutils.h
│   │   ├── sources
│   │   ├── store.cpp
│   │   └── store.h
│   ├── poscpl/
│   │   ├── cashdrwr.c
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── devices.c
│   │   ├── internal.h
│   │   ├── makefile
│   │   ├── msr.c
│   │   ├── pos.ico
│   │   ├── poscpl.c
│   │   ├── poscpl.def
│   │   ├── poscpl.rc
│   │   ├── res.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── tmp.rc
│   │   └── util.c
│   ├── system/
│   │   ├── ia64/
│   │   │   └── sources
│   │   ├── advanced.c
│   │   ├── advanced.h
│   │   ├── computer.ico
│   │   ├── crashdmp.c
│   │   ├── crashdmp.ico
│   │   ├── debug.c
│   │   ├── dock.ico
│   │   ├── down.ico
│   │   ├── edtenvar.c
│   │   ├── edtenvar.h
│   │   ├── envvar.c
│   │   ├── envvar.h
│   │   ├── envvar.ico
│   │   ├── general.cpp
│   │   ├── general.h
│   │   ├── hardware.c
│   │   ├── hardware.h
│   │   ├── helpid.h
│   │   ├── hwprof.c
│   │   ├── hwprof.h
│   │   ├── makefile
│   │   ├── netid.cpp
│   │   ├── netid.h
│   │   ├── perf.c
│   │   ├── perf.h
│   │   ├── perf.ico
│   │   ├── pfrscpl.cpp
│   │   ├── pfrscpl.h
│   │   ├── profile.cpp
│   │   ├── profile.h
│   │   ├── profile.ico
│   │   ├── resource.h
│   │   ├── sid.c
│   │   ├── sid.h
│   │   ├── sources
│   │   ├── srcfg.cpp
│   │   ├── srcfg.h
│   │   ├── startup.c
│   │   ├── startup.h
│   │   ├── strtlst.c
│   │   ├── sysdm.c
│   │   ├── sysdm.def
│   │   ├── sysdm.h
│   │   ├── sysdm.ico
│   │   ├── sysdm.rc
│   │   ├── syspart.c
│   │   ├── syspart.h
│   │   ├── up.ico
│   │   ├── util.c
│   │   ├── util.h
│   │   ├── virtual.c
│   │   ├── virtual.h
│   │   ├── visualfx.cpp
│   │   ├── visualfx.h
│   │   ├── windows.bmp
│   │   ├── windows256.bmp
│   │   └── windowsshell.manifest
│   ├── utc/
│   │   ├── calendar.c
│   │   ├── clock.c
│   │   ├── clock.h
│   │   ├── date.c
│   │   ├── date.ico
│   │   ├── inettime.cpp
│   │   ├── inettime.h
│   │   ├── main.c
│   │   ├── makefile
│   │   ├── mapctl.c
│   │   ├── mapctl.h
│   │   ├── notes.txt
│   │   ├── rc.h
│   │   ├── smalwrld.bmp
│   │   ├── sources
│   │   ├── timedate.def
│   │   ├── timedate.h
│   │   ├── timedate.rc
│   │   ├── timezone.doc
│   │   ├── timezone.ini
│   │   ├── windowsshell.manifest
│   │   ├── worldmap.c
│   │   └── worldmap.h
│   ├── vidupgrd/
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── deskcmmn.cpp
│   │   ├── dirs
│   │   ├── migrate.cpp
│   │   ├── migrate.h
│   │   ├── sources.inc
│   │   └── vidupgrd.src
│   ├── dirs
│   └── gnumakefile
├── ddk/
│   ├── ddk_shell.ini
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── docs/
│   ├── instid.txt
│   ├── other.htm
│   ├── scnotify.doc
│   ├── shelldev.doc
│   ├── style.htm
│   └── uassist.txt
├── drts/
│   ├── shdrt-sfstr/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── td_main.cpp
│   │   ├── td_sfstr.cpp
│   │   ├── td_sfstr.def
│   │   └── td_shdrt.cpp
│   └── shdrt-shortcuts/
│       ├── makefile
│       ├── shdrt-shortcuts.cpp
│       ├── shdrt-shortcuts.def
│       ├── sources
│       ├── stdafx.cpp
│       └── stdafx.h
├── evtmon/
│   └── inc/
│       ├── emact.h
│       ├── emdyn.c
│       ├── emkwd.h
│       ├── emoci.h
│       ├── emocii.h
│       ├── emrule.h
│       ├── emrulini.h
│       ├── emruloci.h
│       ├── emrultk.h
│       ├── emutil.h
│       ├── genem.c
│       ├── mso.h
│       ├── msodbglg.h
│       ├── msoem.h
│       ├── msoemtyp.h
│       └── msolex.h
├── explorer/
│   ├── desktop2/
│   │   ├── atldisp.h
│   │   ├── background1.bmp
│   │   ├── background2.bmp
│   │   ├── background3.bmp
│   │   ├── bottomcurve.bmp
│   │   ├── bottomsidecurve.bmp
│   │   ├── deskhost.cpp
│   │   ├── deskhost.h
│   │   ├── e-mail.bmp
│   │   ├── hostutil.cpp
│   │   ├── hostutil.h
│   │   ├── internet.bmp
│   │   ├── logoff.bmp
│   │   ├── logoff.cpp
│   │   ├── logoffbuttons.bmp
│   │   ├── logoffbuttonshot.bmp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── moreprog.cpp
│   │   ├── moreprog.h
│   │   ├── pidlbutton.cpp
│   │   ├── pidlbutton.h
│   │   ├── proglist.cpp
│   │   ├── proglist.h
│   │   ├── resource.h
│   │   ├── resource.rcv
│   │   ├── search.bmp
│   │   ├── sfthost.cpp
│   │   ├── sfthost.h
│   │   ├── sidecurve.bmp
│   │   ├── sources
│   │   ├── specfldr.cpp
│   │   ├── specfldr.h
│   │   ├── startpage.cpp
│   │   ├── startpage.rc
│   │   ├── startpage.ui
│   │   ├── startpane.rc
│   │   ├── stdafx.h
│   │   ├── topcurve.bmp
│   │   ├── turnoff.bmp
│   │   ├── userpane.cpp
│   │   ├── userpane.h
│   │   ├── usertileback.bmp
│   │   ├── usertileleft.bmp
│   │   ├── usertileright.bmp
│   │   └── wrapctl.cpp
│   ├── tools/
│   │   ├── makefile
│   │   ├── sources
│   │   └── uadump.cpp
│   ├── win95/
│   │   ├── makefile
│   │   └── sources
│   ├── winnt/
│   │   ├── makefile
│   │   └── sources
│   ├── atlstuff.h
│   ├── bandsite.cpp
│   ├── bandsite.h
│   ├── cabinet.def
│   ├── cabinet.h
│   ├── clasicsm.ico
│   ├── classfac.cpp
│   ├── classicsm.bmp
│   ├── debug.cpp
│   ├── desktop.ico
│   ├── dirs
│   ├── dlg.h
│   ├── dlg.rc
│   ├── dlgprocs.h
│   ├── dllload.c
│   ├── docs.ico
│   ├── explorer.dsp
│   ├── explorer.dsw
│   ├── explorer.inc
│   ├── explorer.rc
│   ├── explorer.rcv
│   ├── folderop.ico
│   ├── inetmail.ico
│   ├── inetweb.ico
│   ├── initcab.cpp
│   ├── libx.cpp
│   ├── makefile
│   ├── mixer.cpp
│   ├── mixer.h
│   ├── muext.c
│   ├── mycomold.ico
│   ├── mycomp.ico
│   ├── mycomp.org
│   ├── naclockclean.bmp
│   ├── naclocknoclean.bmp
│   ├── nanoclockclean.bmp
│   ├── nanoclocknoclean.bmp
│   ├── newsm.bmp
│   ├── old_error.ico
│   ├── old_info.ico
│   ├── old_printer.ico
│   ├── old_printerr.ico
│   ├── old_warning.ico
│   ├── overflow.ico
│   ├── priv.h
│   ├── rcids.h
│   ├── smwmail.ico
│   ├── srcc.inc
│   ├── srvadv2.bmp
│   ├── srvbkg.bmp
│   ├── srvdc2.bmp
│   ├── ssomgr.cpp
│   ├── ssomgr.h
│   ├── start.bmp
│   ├── start.ico
│   ├── start16.bmp
│   ├── start16mask.bmp
│   ├── startclassic.bmp
│   ├── startem.bmp
│   ├── startmnu.cpp
│   ├── startmnu.h
│   ├── stmu64as.bmp
│   ├── stmu64pr.bmp
│   ├── stmuper.bmp
│   ├── stmupro.bmp
│   ├── taautohide.bmp
│   ├── talockgroup.bmp
│   ├── talocknogroup.bmp
│   ├── tanolockgroup.bmp
│   ├── tanolocknogroup.bmp
│   ├── taqllockgroup.bmp
│   ├── taqllocknogroup.bmp
│   ├── taqlnolockgroup.bmp
│   ├── taqlnolocknogroup.bmp
│   ├── taskband.cpp
│   ├── taskband.h
│   ├── taskbar.cpp
│   ├── taskbar.h
│   ├── tray.cpp
│   ├── tray.h
│   ├── traych.bmp
│   ├── traycho.bmp
│   ├── trayclok.cpp
│   ├── trayclok.h
│   ├── traycmn.cpp
│   ├── traycmn.h
│   ├── traycv.bmp
│   ├── traycvo.bmp
│   ├── trayitem.cpp
│   ├── trayitem.h
│   ├── traynot.cpp
│   ├── traynot.h
│   ├── trayprop.cpp
│   ├── trayreg.cpp
│   ├── trayreg.h
│   ├── treeup.ico
│   ├── tsbanner.bmp
│   ├── underflow.ico
│   ├── util.cpp
│   ├── util.h
│   └── windowsshell.manifest
├── ext/
│   ├── audiodevice/
│   │   ├── audiodevices.def
│   │   ├── audiodevices.rc
│   │   ├── audiodevices.rcv
│   │   ├── bnpk_shell.lib
│   │   ├── ids.h
│   │   ├── makefile
│   │   ├── menu.cpp
│   │   ├── mssachlp_shell.lib
│   │   ├── organize music menu.reg
│   │   ├── pch.h
│   │   ├── selfreg.inf
│   │   ├── shdup.cpp
│   │   ├── shdup.h
│   │   ├── sources
│   │   ├── thisdll.cpp
│   │   ├── thisdll.h
│   │   ├── wmfldr.cpp
│   │   ├── wmstubdrm_11461.lib
│   │   └── wmwrap.h
│   ├── autoimage/
│   │   └── autoplayext.zip
│   ├── biologon/
│   │   ├── biologon.cpp
│   │   ├── biologon.def
│   │   ├── biologon.rc
│   │   ├── biologon.rcv
│   │   ├── makefile
│   │   └── sources
│   ├── brfcase/
│   │   ├── filesync/
│   │   │   ├── core/
│   │   │   │   ├── brfcase.c
│   │   │   │   ├── brfcase.h
│   │   │   │   ├── clsiface.c
│   │   │   │   ├── clsiface.h
│   │   │   │   ├── comc.c
│   │   │   │   ├── comc.h
│   │   │   │   ├── copy.c
│   │   │   │   ├── copy.h
│   │   │   │   ├── cstring.h
│   │   │   │   ├── db.c
│   │   │   │   ├── db.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── dllinit.c
│   │   │   │   ├── expandft.c
│   │   │   │   ├── expandft.h
│   │   │   │   ├── fcache.c
│   │   │   │   ├── fcache.h
│   │   │   │   ├── file.c
│   │   │   │   ├── file.h
│   │   │   │   ├── findbc.c
│   │   │   │   ├── findbc.h
│   │   │   │   ├── foldtwin.c
│   │   │   │   ├── foldtwin.h
│   │   │   │   ├── guids.c
│   │   │   │   ├── hndtrans.c
│   │   │   │   ├── hndtrans.h
│   │   │   │   ├── inifile.c
│   │   │   │   ├── inifile.h
│   │   │   │   ├── init.c
│   │   │   │   ├── init.h
│   │   │   │   ├── irecinit.c
│   │   │   │   ├── irecinit.h
│   │   │   │   ├── list.c
│   │   │   │   ├── list.h
│   │   │   │   ├── makefile
│   │   │   │   ├── memmgr.c
│   │   │   │   ├── memmgr.h
│   │   │   │   ├── merge.c
│   │   │   │   ├── merge.h
│   │   │   │   ├── olepig.c
│   │   │   │   ├── olepig.h
│   │   │   │   ├── olestock.h
│   │   │   │   ├── oleutil.c
│   │   │   │   ├── oleutil.h
│   │   │   │   ├── olevalid.c
│   │   │   │   ├── olevalid.h
│   │   │   │   ├── path.c
│   │   │   │   ├── path.h
│   │   │   │   ├── pch.c
│   │   │   │   ├── project.h
│   │   │   │   ├── ptrarray.c
│   │   │   │   ├── ptrarray.h
│   │   │   │   ├── reclist.c
│   │   │   │   ├── reclist.h
│   │   │   │   ├── recon.c
│   │   │   │   ├── recon.h
│   │   │   │   ├── resstr.c
│   │   │   │   ├── resstr.h
│   │   │   │   ├── serial.c
│   │   │   │   ├── serial.h
│   │   │   │   ├── sortsrch.c
│   │   │   │   ├── sortsrch.h
│   │   │   │   ├── sources
│   │   │   │   ├── stock.h
│   │   │   │   ├── storage.c
│   │   │   │   ├── storage.h
│   │   │   │   ├── string.c
│   │   │   │   ├── string2.h
│   │   │   │   ├── stub.c
│   │   │   │   ├── stub.h
│   │   │   │   ├── subcycle.c
│   │   │   │   ├── subcycle.h
│   │   │   │   ├── synceng.def
│   │   │   │   ├── synceng.hpj
│   │   │   │   ├── synceng.rc
│   │   │   │   ├── synceng.rcv
│   │   │   │   ├── twin.c
│   │   │   │   ├── twin.h
│   │   │   │   ├── twinlist.c
│   │   │   │   ├── twinlist.h
│   │   │   │   ├── util.c
│   │   │   │   ├── util.h
│   │   │   │   ├── valid.c
│   │   │   │   ├── valid.h
│   │   │   │   ├── volume.c
│   │   │   │   └── volume.h
│   │   │   ├── linkinfo/
│   │   │   │   ├── canon.c
│   │   │   │   ├── canon.h
│   │   │   │   ├── cnrlink.c
│   │   │   │   ├── cnrlink.h
│   │   │   │   ├── dllinit.c
│   │   │   │   ├── linkinfo.c
│   │   │   │   ├── linkinfo.def
│   │   │   │   ├── linkinfo.hpj
│   │   │   │   ├── linkinfo.rc
│   │   │   │   ├── linkinfo.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── nothunk.c
│   │   │   │   ├── project.h
│   │   │   │   ├── server.c
│   │   │   │   ├── server.h
│   │   │   │   ├── sources
│   │   │   │   ├── util.c
│   │   │   │   ├── util.h
│   │   │   │   ├── volumeid.c
│   │   │   │   └── volumeid.h
│   │   │   ├── syncapp/
│   │   │   │   ├── leather.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── syncapp.c
│   │   │   │   ├── syncapp.def
│   │   │   │   ├── syncapp.h
│   │   │   │   ├── syncapp.rc
│   │   │   │   └── syncapp.rcv
│   │   │   ├── syncui/
│   │   │   │   ├── actions2.bmp
│   │   │   │   ├── addfoldr.ico
│   │   │   │   ├── atoms.c
│   │   │   │   ├── atoms.h
│   │   │   │   ├── brfcase.ico
│   │   │   │   ├── brfguidp.h
│   │   │   │   ├── brfprv.h
│   │   │   │   ├── cache.c
│   │   │   │   ├── cache.h
│   │   │   │   ├── cbs.c
│   │   │   │   ├── check.avi
│   │   │   │   ├── chkindll.bat
│   │   │   │   ├── comm.c
│   │   │   │   ├── comm.h
│   │   │   │   ├── cpath.c
│   │   │   │   ├── crl.c
│   │   │   │   ├── cstrings.c
│   │   │   │   ├── cstrings.h
│   │   │   │   ├── cvol.c
│   │   │   │   ├── da.c
│   │   │   │   ├── da.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── dlgids.h
│   │   │   │   ├── dobj.c
│   │   │   │   ├── dobj.h
│   │   │   │   ├── err.c
│   │   │   │   ├── err.h
│   │   │   │   ├── folderop.ico
│   │   │   │   ├── ibrfext.c
│   │   │   │   ├── ibrfstg.c
│   │   │   │   ├── info.c
│   │   │   │   ├── info.h
│   │   │   │   ├── init.c
│   │   │   │   ├── init.h
│   │   │   │   ├── leather.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── mem.c
│   │   │   │   ├── mem.h
│   │   │   │   ├── misc.c
│   │   │   │   ├── obrief.ico
│   │   │   │   ├── oledup.c
│   │   │   │   ├── path.c
│   │   │   │   ├── port32.h
│   │   │   │   ├── recact.c
│   │   │   │   ├── recact.h
│   │   │   │   ├── repfile.ico
│   │   │   │   ├── repfoldr.ico
│   │   │   │   ├── res.h
│   │   │   │   ├── resids.h
│   │   │   │   ├── sources
│   │   │   │   ├── splall.ico
│   │   │   │   ├── splfile.ico
│   │   │   │   ├── splfoldr.ico
│   │   │   │   ├── state.c
│   │   │   │   ├── state.h
│   │   │   │   ├── status.c
│   │   │   │   ├── status.h
│   │   │   │   ├── strings.c
│   │   │   │   ├── strings.h
│   │   │   │   ├── syncui.def
│   │   │   │   ├── syncui.dlg
│   │   │   │   ├── syncui.rc
│   │   │   │   ├── syncui.rcv
│   │   │   │   ├── syncui32.def
│   │   │   │   ├── twin.c
│   │   │   │   ├── twin.h
│   │   │   │   ├── updall.ico
│   │   │   │   ├── update.avi
│   │   │   │   ├── update.c
│   │   │   │   ├── update.h
│   │   │   │   ├── update.ico
│   │   │   │   ├── update2.avi
│   │   │   │   ├── upddock.ico
│   │   │   │   ├── updfile.ico
│   │   │   │   ├── updfoldr.ico
│   │   │   │   ├── welcome.bmp
│   │   │   │   └── windowsshell.manifest
│   │   │   └── dirs
│   │   ├── inc/
│   │   │   ├── debugstr.h
│   │   │   ├── indirect.h
│   │   │   ├── recguids.h
│   │   │   └── reconcil.h
│   │   └── dirs
│   ├── cabview/
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cabitms.cpp
│   │   ├── cabitms.h
│   │   ├── cabobj.h
│   │   ├── cabp.h
│   │   ├── cabview.def
│   │   ├── cabview.ico
│   │   ├── cabview.rc
│   │   ├── cabvw2.h
│   │   ├── cvdebug.h
│   │   ├── da.c
│   │   ├── dataobj.cpp
│   │   ├── dataobj.h
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── dlg.cpp
│   │   ├── dlg.h
│   │   ├── document.ico
│   │   ├── dpda.h
│   │   ├── enum.cpp
│   │   ├── enum.h
│   │   ├── fdidll.c
│   │   ├── folder.cpp
│   │   ├── folder.h
│   │   ├── logger.c
│   │   ├── logger.h
│   │   ├── makefile.32
│   │   ├── menu.cpp
│   │   ├── menu.h
│   │   ├── pch.h
│   │   ├── resource.h
│   │   ├── selfreg.inf
│   │   ├── sfview.cpp
│   │   ├── sfvmenu.cpp
│   │   ├── sfvwnd.cpp
│   │   ├── sfvwnd.h
│   │   ├── sources.inc
│   │   ├── strings.c
│   │   ├── strings.h
│   │   ├── thisdll.cpp
│   │   ├── thisdll.h
│   │   ├── thisguid.h
│   │   ├── unknown.cpp
│   │   ├── unknown.h
│   │   ├── version.h
│   │   ├── windowsshell.manifest
│   │   ├── xicon.cpp
│   │   └── xicon.h
│   ├── cdfview/
│   │   ├── dll/
│   │   │   ├── gnumakefile
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── res/
│   │   │   ├── cacheerr.htm
│   │   │   ├── ccbiz.gif
│   │   │   ├── ccbiz.htm
│   │   │   ├── cccustom.gif
│   │   │   ├── cccustom.htm
│   │   │   ├── ccent.gif
│   │   │   ├── ccent.htm
│   │   │   ├── cclife.gif
│   │   │   ├── cclife.htm
│   │   │   ├── ccnews.gif
│   │   │   ├── ccnews.htm
│   │   │   ├── ccsports.gif
│   │   │   ├── ccsports.htm
│   │   │   ├── cdfview.dlg
│   │   │   ├── chanfldr.ico
│   │   │   ├── channel.ico
│   │   │   ├── close.ico
│   │   │   ├── desktop.ico
│   │   │   ├── download.avi
│   │   │   ├── gleam.ico
│   │   │   ├── hrerror.htm
│   │   │   ├── igleam.ico
│   │   │   ├── menus.rcm
│   │   │   ├── open.ico
│   │   │   ├── page.ico
│   │   │   ├── strings.rcs
│   │   │   ├── version.rcv
│   │   │   ├── webdoc.ico
│   │   │   └── xmlerror.htm
│   │   ├── resdll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── test/
│   │   │   ├── chandir/
│   │   │   │   ├── chandir.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chanmgr/
│   │   │   │   ├── chanmgr.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── channel1.cdf
│   │   │   ├── channel2.cdf
│   │   │   └── desktop.ini
│   │   ├── bindstcb.cpp
│   │   ├── bindstcb.h
│   │   ├── cache.cpp
│   │   ├── cache.h
│   │   ├── cdfidl.cpp
│   │   ├── cdfidl.h
│   │   ├── cdfview.cpp
│   │   ├── cdfview.def
│   │   ├── cdfview.h
│   │   ├── cdfview.rc
│   │   ├── cdfvwlc.rc
│   │   ├── chanapi.cpp
│   │   ├── chanapi.h
│   │   ├── chanenum.cpp
│   │   ├── chanenum.h
│   │   ├── chanmenu.cpp
│   │   ├── chanmenu.h
│   │   ├── chanmgri.h
│   │   ├── clsfact.cpp
│   │   ├── clsfact.h
│   │   ├── crt.cpp
│   │   ├── debug.cpp
│   │   ├── dirs
│   │   ├── dll.cpp
│   │   ├── dll.h
│   │   ├── dllload.cpp
│   │   ├── enum.cpp
│   │   ├── enum.h
│   │   ├── exticon.cpp
│   │   ├── exticon.h
│   │   ├── folder.cpp
│   │   ├── globals.cpp
│   │   ├── globals.h
│   │   ├── gnumakefile
│   │   ├── iconhand.cpp
│   │   ├── iconhand.h
│   │   ├── itemmenu.cpp
│   │   ├── itemmenu.h
│   │   ├── oleobj.cpp
│   │   ├── persist.cpp
│   │   ├── persist.h
│   │   ├── proppgs.cpp
│   │   ├── proppgs.h
│   │   ├── resource.h
│   │   ├── runonnt.cpp
│   │   ├── runonnt.h
│   │   ├── selfreg.inx
│   │   ├── stdinc.h
│   │   ├── strutil.cpp
│   │   ├── strutil.h
│   │   ├── tooltip.cpp
│   │   ├── tooltip.h
│   │   ├── utils.cpp
│   │   ├── utils.h
│   │   ├── view.cpp
│   │   ├── view.h
│   │   ├── xmlutil.cpp
│   │   └── xmlutil.h
│   ├── cscui/
│   │   ├── dll/
│   │   │   ├── cscui.manifest
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── lib/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── pin/
│   │   │   ├── console.cpp
│   │   │   ├── console.h
│   │   │   ├── cscpin.cpp
│   │   │   ├── cscpin.h
│   │   │   ├── error.cpp
│   │   │   ├── error.h
│   │   │   ├── exitcode.cpp
│   │   │   ├── exitcode.h
│   │   │   ├── listfile.cpp
│   │   │   ├── listfile.h
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── print.cpp
│   │   │   ├── print.h
│   │   │   ├── readme.txt
│   │   │   └── sources
│   │   ├── sniff/
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── admin.cpp
│   │   ├── atlcvt.cpp
│   │   ├── bitmap1.bmp
│   │   ├── bitmap2.bmp
│   │   ├── ccinline.h
│   │   ├── common.inc
│   │   ├── config.cpp
│   │   ├── config.h
│   │   ├── csc.ico
│   │   ├── cscentry.cpp
│   │   ├── cscentry.h
│   │   ├── cscst.cpp
│   │   ├── cscst.h
│   │   ├── cscui.bmp
│   │   ├── cscui.ico
│   │   ├── cscui.inf
│   │   ├── cscui.rc
│   │   ├── cscui.src
│   │   ├── cscuiext.h
│   │   ├── cscutils.h
│   │   ├── cscwiz1.bmp
│   │   ├── cvtbar.bmp
│   │   ├── debug.cpp
│   │   ├── debug.h
│   │   ├── dirs
│   │   ├── dll.cpp
│   │   ├── document.ico
│   │   ├── enum.cpp
│   │   ├── eventlog.cpp
│   │   ├── eventlog.h
│   │   ├── filedecr.avi
│   │   ├── filedel.avi
│   │   ├── fileencr.avi
│   │   ├── filelist.cpp
│   │   ├── filelist.h
│   │   ├── fileopen.ico
│   │   ├── filesize.cpp
│   │   ├── filesize.h
│   │   ├── firstpin.cpp
│   │   ├── firstpin.h
│   │   ├── fmtetc.cpp
│   │   ├── fmtetc.h
│   │   ├── folder.cpp
│   │   ├── folder.h
│   │   ├── folderop.ico
│   │   ├── fopendlg.cpp
│   │   ├── fopendlg.h
│   │   ├── fpcover.bmp
│   │   ├── fpovlay.bmp
│   │   ├── fptray.bmp
│   │   ├── idldata.cpp
│   │   ├── idldata.h
│   │   ├── idlhelp.cpp
│   │   ├── idlhelp.h
│   │   ├── items.cpp
│   │   ├── items.h
│   │   ├── keepboth.bmp
│   │   ├── keeplcl.bmp
│   │   ├── keepnet.bmp
│   │   ├── msg.mc
│   │   ├── msgbox.cpp
│   │   ├── msgbox.h
│   │   ├── netback.ico
│   │   ├── nopin.cpp
│   │   ├── nopin.h
│   │   ├── nuke.ico
│   │   ├── offline.ico
│   │   ├── openfile.cpp
│   │   ├── openfile.h
│   │   ├── options.cpp
│   │   ├── options.h
│   │   ├── osver.cpp
│   │   ├── osver.h
│   │   ├── pch.h
│   │   ├── purge.cpp
│   │   ├── purge.h
│   │   ├── registry.cpp
│   │   ├── registry.h
│   │   ├── resource.h
│   │   ├── security.cpp
│   │   ├── security.h
│   │   ├── server.ico
│   │   ├── share.ico
│   │   ├── sharecnx.cpp
│   │   ├── sharecnx.h
│   │   ├── sharencx.ico
│   │   ├── shareoff.ico
│   │   ├── shellex.cpp
│   │   ├── shellex.h
│   │   ├── statdlg.cpp
│   │   ├── statdlg.h
│   │   ├── strings.cpp
│   │   ├── strings.h
│   │   ├── svroff.ico
│   │   ├── syncmgr.cpp
│   │   ├── syncmgr.h
│   │   ├── termserv.cpp
│   │   ├── termserv.h
│   │   ├── uihelp.h
│   │   ├── uihooks.cpp
│   │   ├── uihooks.h
│   │   ├── update.cpp
│   │   ├── update.h
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── uuid.c
│   │   ├── uuid.h
│   │   ├── version.h
│   │   ├── volclean.cpp
│   │   └── volclean.h
│   ├── diskcopy/
│   │   ├── srcfiles/
│   │   │   ├── command.com
│   │   │   ├── display.sys
│   │   │   ├── ega.cpi
│   │   │   ├── ega2.cpi
│   │   │   ├── ega3.cpi
│   │   │   ├── imgtool.exe
│   │   │   ├── io.sys
│   │   │   ├── keyb.com
│   │   │   ├── keyboard.sys
│   │   │   ├── keybrd2.sys
│   │   │   ├── keybrd3.sys
│   │   │   ├── keybrd4.sys
│   │   │   ├── mode.com
│   │   │   ├── msdos.sys
│   │   │   └── readme.txt
│   │   ├── diskcopy.cpp
│   │   ├── diskcopy.def
│   │   ├── diskcopy.h
│   │   ├── diskcopy.ico
│   │   ├── diskcopy.prf
│   │   ├── diskcopy.rc
│   │   ├── diskcopy.rcv
│   │   ├── dll.cpp
│   │   ├── dosboot.bin
│   │   ├── ids.h
│   │   ├── makeboot.cpp
│   │   ├── makeboot.h
│   │   ├── makefile
│   │   ├── shellext.cpp
│   │   ├── sources
│   │   └── windowsshell.manifest
│   ├── docprop/
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── blank.ico
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── dirs
│   │   ├── docprop.c
│   │   ├── docprop.def
│   │   ├── docprop.rc
│   │   ├── docprop.rcv
│   │   ├── docsum.c
│   │   ├── extdef.h
│   │   ├── internal.h
│   │   ├── invlink.ico
│   │   ├── link.ico
│   │   ├── msohelp.h
│   │   ├── nocrt.h
│   │   ├── offcapi.h
│   │   ├── offglue.c
│   │   ├── offglue.h
│   │   ├── plex.c
│   │   ├── plex.h
│   │   ├── priv.h
│   │   ├── propdlg.c
│   │   ├── propdlg.h
│   │   ├── propdlg.rc
│   │   ├── propio.c
│   │   ├── propmisc.c
│   │   ├── propmisc.h
│   │   ├── proptype.h
│   │   ├── propvar.c
│   │   ├── propvar.h
│   │   ├── reg.h
│   │   ├── resource.h
│   │   ├── sinfo.c
│   │   ├── sources.inc
│   │   ├── stmio.h
│   │   ├── strings.h
│   │   ├── strings.rc
│   │   ├── userdef.c
│   │   └── windowsshell.manifest
│   ├── docpropv3/
│   │   ├── advanceddlg.cpp
│   │   ├── advanceddlg.h
│   │   ├── calendartypeitem.cpp
│   │   ├── calendartypeitem.h
│   │   ├── cfactory.cpp
│   │   ├── cfactory.h
│   │   ├── citracker.cpp
│   │   ├── citracker.h
│   │   ├── debug.cpp
│   │   ├── debug.h
│   │   ├── defprop.cpp
│   │   ├── defprop.h
│   │   ├── dll.cpp
│   │   ├── dll.h
│   │   ├── docprop.cpp
│   │   ├── docprop.h
│   │   ├── docprop.rc
│   │   ├── docprop2.def
│   │   ├── doctypes.cpp
│   │   ├── doctypes.h
│   │   ├── droplisttypeitem.cpp
│   │   ├── droplisttypeitem.h
│   │   ├── edittypeitem.cpp
│   │   ├── edittypeitem.h
│   │   ├── errordlgs.cpp
│   │   ├── errordlgs.h
│   │   ├── guids.h
│   │   ├── ieditvariantsinplace.h
│   │   ├── interfacetable.cpp
│   │   ├── licensepage.cpp
│   │   ├── licensepage.h
│   │   ├── makefile
│   │   ├── mledittypeitem.cpp
│   │   ├── mledittypeitem.h
│   │   ├── pch.h
│   │   ├── propertycache.cpp
│   │   ├── propertycache.h
│   │   ├── propertycacheitem.cpp
│   │   ├── propertycacheitem.h
│   │   ├── propvar.cpp
│   │   ├── propvar.h
│   │   ├── register.cpp
│   │   ├── register.h
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── shutils.cpp
│   │   ├── shutils.h
│   │   ├── simpledlg.cpp
│   │   ├── simpledlg.h
│   │   ├── sources
│   │   ├── summarypage.cpp
│   │   ├── summarypage.h
│   │   ├── tiff.h
│   │   ├── tilsmall.bmp
│   │   ├── version.rc
│   │   ├── windowsshell.manifest
│   │   └── wmuser.h
│   ├── dsui/
│   │   ├── common/
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── atlconv.cpp
│   │   │   ├── debug.cpp
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── misc.cpp
│   │   │   ├── pch.h
│   │   │   └── sources.inc
│   │   ├── dsquery/
│   │   │   ├── res/
│   │   │   │   ├── directory.ico
│   │   │   │   ├── find.avi
│   │   │   │   ├── find.ico
│   │   │   │   ├── findds.avi
│   │   │   │   ├── findds.ico
│   │   │   │   └── print.ico
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cstrings.cpp
│   │   │   ├── cstrings.h
│   │   │   ├── dataobj.cpp
│   │   │   ├── dialogs.h
│   │   │   ├── dialogs.rc
│   │   │   ├── dirs
│   │   │   ├── dll.cpp
│   │   │   ├── dsquery.manifest
│   │   │   ├── dsquery.rc
│   │   │   ├── dsquery.src
│   │   │   ├── find.cpp
│   │   │   ├── forms.h
│   │   │   ├── frame.cpp
│   │   │   ├── iids.h
│   │   │   ├── params.cpp
│   │   │   ├── pch.h
│   │   │   ├── qf_comp.cpp
│   │   │   ├── qf_dmctl.cpp
│   │   │   ├── qf_frsmb.cpp
│   │   │   ├── qf_ldap.cpp
│   │   │   ├── qf_ou.cpp
│   │   │   ├── qf_print.cpp
│   │   │   ├── qf_pwell.cpp
│   │   │   ├── qf_share.cpp
│   │   │   ├── qf_user.cpp
│   │   │   ├── query.cpp
│   │   │   ├── query.h
│   │   │   ├── queryhlp.cpp
│   │   │   ├── resource.h
│   │   │   ├── resource.rc
│   │   │   ├── scopes.cpp
│   │   │   ├── selfreg.inf
│   │   │   ├── sources.inc
│   │   │   ├── thread.cpp
│   │   │   ├── ui.cpp
│   │   │   └── version.h
│   │   ├── dsuiext/
│   │   │   ├── res/
│   │   │   │   ├── computer.ico
│   │   │   │   ├── config.ico
│   │   │   │   ├── contact.ico
│   │   │   │   ├── container.ico
│   │   │   │   ├── contopen.ico
│   │   │   │   ├── discomp.ico
│   │   │   │   ├── domain.ico
│   │   │   │   ├── domaindns.ico
│   │   │   │   ├── domainpol.ico
│   │   │   │   ├── fpo.ico
│   │   │   │   ├── frrepset.ico
│   │   │   │   ├── group.ico
│   │   │   │   ├── licensing.ico
│   │   │   │   ├── localpol.ico
│   │   │   │   ├── msftdsa.ico
│   │   │   │   ├── ntdscon.ico
│   │   │   │   ├── ntdsset.ico
│   │   │   │   ├── orgperson.ico
│   │   │   │   ├── orgunit.ico
│   │   │   │   ├── person.ico
│   │   │   │   ├── printqueue.ico
│   │   │   │   ├── remotemail.ico
│   │   │   │   ├── server.ico
│   │   │   │   ├── servercon.ico
│   │   │   │   ├── site.ico
│   │   │   │   ├── sites.ico
│   │   │   │   ├── slink.ico
│   │   │   │   ├── ssettngs.ico
│   │   │   │   ├── storage.ico
│   │   │   │   ├── subnet.ico
│   │   │   │   ├── subnets.ico
│   │   │   │   ├── user.ico
│   │   │   │   ├── usrdsbl.ico
│   │   │   │   ├── volume.ico
│   │   │   │   └── wksacct.ico
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── browse.cpp
│   │   │   ├── cache.cpp
│   │   │   ├── cache.h
│   │   │   ├── cacheapi.cpp
│   │   │   ├── core.cpp
│   │   │   ├── dirs
│   │   │   ├── dispspec.cpp
│   │   │   ├── dll.cpp
│   │   │   ├── domain.cpp
│   │   │   ├── ds.cpp
│   │   │   ├── dsuiext.def
│   │   │   ├── icon.cpp
│   │   │   ├── iids.h
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── resource.rc
│   │   │   ├── selfreg.inf
│   │   │   ├── sources.inc
│   │   │   ├── strings.cpp
│   │   │   ├── strings.h
│   │   │   ├── tab.cpp
│   │   │   ├── verbs.cpp
│   │   │   └── version.h
│   │   ├── inc/
│   │   │   ├── common.h
│   │   │   └── helpids.h
│   │   ├── dirs
│   │   └── dsui.inc
│   ├── ftp/
│   │   ├── about.htm
│   │   ├── account.cpp
│   │   ├── account.h
│   │   ├── closed.bmp
│   │   ├── cobjsafe.cpp
│   │   ├── cobjsafe.h
│   │   ├── codepage.h
│   │   ├── cookie.cpp
│   │   ├── cookie.h
│   │   ├── cowsite.cpp
│   │   ├── cowsite.h
│   │   ├── debug.cpp
│   │   ├── delfile.ico
│   │   ├── delfld.ico
│   │   ├── delmul.ico
│   │   ├── desktop.ini
│   │   ├── dialogs.cpp
│   │   ├── dialogs.h
│   │   ├── dirnoxst.htm
│   │   ├── dllload.cpp
│   │   ├── dllload.h
│   │   ├── dllreg.cpp
│   │   ├── download.avi
│   │   ├── dspsprt.cpp
│   │   ├── dspsprt.h
│   │   ├── encoding.cpp
│   │   ├── encoding.h
│   │   ├── folder.ico
│   │   ├── ftp.cpp
│   │   ├── ftp.htt
│   │   ├── ftpapi.cpp
│   │   ├── ftpapi.h
│   │   ├── ftpcf.cpp
│   │   ├── ftpcm.cpp
│   │   ├── ftpcm.h
│   │   ├── ftpdel.avi
│   │   ├── ftpdhlp.cpp
│   │   ├── ftpdhlp.h
│   │   ├── ftpdir.cpp
│   │   ├── ftpdir.h
│   │   ├── ftpdlg.cpp
│   │   ├── ftpdrop.cpp
│   │   ├── ftpdrop.h
│   │   ├── ftpefe.cpp
│   │   ├── ftpefe.h
│   │   ├── ftpeidl.cpp
│   │   ├── ftpeidl.h
│   │   ├── ftpfld.def
│   │   ├── ftpfoldr.cpp
│   │   ├── ftpfoldr.h
│   │   ├── ftpglob.cpp
│   │   ├── ftpglob.h
│   │   ├── ftpgto.cpp
│   │   ├── ftpicon.cpp
│   │   ├── ftpicon.h
│   │   ├── ftpinet.cpp
│   │   ├── ftpinet.h
│   │   ├── ftplist.cpp
│   │   ├── ftplist.h
│   │   ├── ftpmi.cpp
│   │   ├── ftpmi.h
│   │   ├── ftpobj.cpp
│   │   ├── ftpobj.h
│   │   ├── ftppf.cpp
│   │   ├── ftppidl.cpp
│   │   ├── ftppidl.h
│   │   ├── ftppl.cpp
│   │   ├── ftppl.h
│   │   ├── ftpprop.cpp
│   │   ├── ftpprop.h
│   │   ├── ftpresp.cpp
│   │   ├── ftpsite.cpp
│   │   ├── ftpsite.h
│   │   ├── ftpstm.cpp
│   │   ├── ftpstm.h
│   │   ├── ftpurl.cpp
│   │   ├── ftpurl.h
│   │   ├── ftpwebvw.cpp
│   │   ├── ftpwebvw.h
│   │   ├── ftpwith.cpp
│   │   ├── ie.gif
│   │   ├── ie256.gif
│   │   ├── ietext.bmp
│   │   ├── ietxt256.bmp
│   │   ├── isf.cpp
│   │   ├── isf.h
│   │   ├── isfvcb.cpp
│   │   ├── isfvcb.h
│   │   ├── key.ico
│   │   ├── lines.bmp
│   │   ├── lines256.bmp
│   │   ├── loginfal.htm
│   │   ├── makecab.sed
│   │   ├── makeexe.sed
│   │   ├── makefile
│   │   ├── makesetp.bat
│   │   ├── msieftp.inf
│   │   ├── multidoc.ico
│   │   ├── netfoldr.ico
│   │   ├── newmenu.cpp
│   │   ├── newmenu.h
│   │   ├── noread.ico
│   │   ├── notes.txt
│   │   ├── nowrite.ico
│   │   ├── nuke.ico
│   │   ├── offline.cpp
│   │   ├── offline.h
│   │   ├── ofolder.ico
│   │   ├── open.bmp
│   │   ├── passwordapi.cpp
│   │   ├── passwordapi.h
│   │   ├── priv.h
│   │   ├── proxycache.cpp
│   │   ├── proxycache.h
│   │   ├── read.ico
│   │   ├── readme.txt
│   │   ├── replace.ico
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── resource.rcv
│   │   ├── security.cpp
│   │   ├── security.h
│   │   ├── selfreg_msieftp.inf
│   │   ├── server.ico
│   │   ├── sources
│   │   ├── statusbr.cpp
│   │   ├── statusbr.h
│   │   ├── testarea.txt
│   │   ├── todo.txt
│   │   ├── unithunk.h
│   │   ├── upload.avi
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── view.cpp
│   │   ├── view.h
│   │   ├── warning.ico
│   │   ├── windowsshell.manifest
│   │   ├── world.bmp
│   │   ├── world256.gif
│   │   └── write.ico
│   ├── gina/
│   │   ├── compatibility.cpp
│   │   ├── compatibility.h
│   │   ├── credentialtransfer.cpp
│   │   ├── credentialtransfer.h
│   │   ├── dimmedwindow.cpp
│   │   ├── dimmedwindow.h
│   │   ├── exports.cpp
│   │   ├── externalprocess.cpp
│   │   ├── externalprocess.h
│   │   ├── init.cpp
│   │   ├── logondialog.cpp
│   │   ├── logonmutex.cpp
│   │   ├── logonmutex.h
│   │   ├── logonstatus.cpp
│   │   ├── logonwait.cpp
│   │   ├── logonwait.h
│   │   ├── makefile
│   │   ├── powerbutton.cpp
│   │   ├── powerbutton.h
│   │   ├── privilegeenable.cpp
│   │   ├── privilegeenable.h
│   │   ├── returntowelcome.cpp
│   │   ├── returntowelcome.h
│   │   ├── sources
│   │   ├── specialaccounts.cpp
│   │   ├── specialaccounts.h
│   │   ├── systemsettings.cpp
│   │   ├── systemsettings.h
│   │   ├── tokengroups.cpp
│   │   ├── tokengroups.h
│   │   ├── tooltip.cpp
│   │   ├── tooltip.h
│   │   ├── turnoffdialog.cpp
│   │   ├── turnoffdialog.h
│   │   ├── uihost.cpp
│   │   ├── uihost.h
│   │   ├── userlist.cpp
│   │   ├── userlist.h
│   │   ├── usersettings.cpp
│   │   ├── usersettings.h
│   │   ├── waitinteractiveready.cpp
│   │   └── waitinteractiveready.h
│   ├── hmmapi/
│   │   ├── inc/
│   │   │   └── bmapi.h
│   │   ├── hmmapi.cpp
│   │   ├── hmmapi.def
│   │   ├── hmmapi.rc
│   │   ├── hmmapi.rcv
│   │   ├── hotmail.inc
│   │   ├── mail.ico
│   │   ├── makefile
│   │   ├── pch.hxx
│   │   ├── resource.h
│   │   └── sources
│   ├── hnw/
│   │   ├── nconn16/
│   │   │   ├── i386/
│   │   │   │   └── thunk.asm
│   │   │   ├── lib/
│   │   │   │   └── ldllcew.lib
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── makefile.sub
│   │   │   ├── nconn16.def
│   │   │   ├── nconn16.h
│   │   │   ├── nconn16.rcv
│   │   │   ├── ncxp16.rc
│   │   │   ├── sources
│   │   │   ├── stdafx.h
│   │   │   └── theapp.cpp
│   │   ├── nconn32/
│   │   │   ├── i386/
│   │   │   │   └── thunk.asm
│   │   │   ├── binding.cpp
│   │   │   ├── broadbnd.cpp
│   │   │   ├── debug.cpp
│   │   │   ├── defconn.cpp
│   │   │   ├── dhcp.cpp
│   │   │   ├── fauxmfc.cpp
│   │   │   ├── hookui.cpp
│   │   │   ├── hookui.h
│   │   │   ├── makefile
│   │   │   ├── mycfgmgr.cpp
│   │   │   ├── nconn32.rcv
│   │   │   ├── nconnwrap.cpp
│   │   │   ├── nconnwrap.h
│   │   │   ├── ncxp32.def
│   │   │   ├── ncxp32.rc
│   │   │   ├── netcli.cpp
│   │   │   ├── netcli.h
│   │   │   ├── netip.cpp
│   │   │   ├── netmisc.cpp
│   │   │   ├── nicenum.cpp
│   │   │   ├── parseinf.cpp
│   │   │   ├── protocol.cpp
│   │   │   ├── registry.cpp
│   │   │   ├── resource.h
│   │   │   ├── sharing.cpp
│   │   │   ├── sortstr.cpp
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── theapp.cpp
│   │   │   ├── theapp.h
│   │   │   ├── util.cpp
│   │   │   ├── vxd32.cpp
│   │   │   ├── vxd32.h
│   │   │   └── w9xdhcp.h
│   │   ├── nconnnt/
│   │   │   ├── debug.c
│   │   │   ├── dllmain.cpp
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── makefile
│   │   │   ├── nconnnt.cpp
│   │   │   ├── nconnnt.rcv
│   │   │   ├── ncxpnt.rc
│   │   │   ├── ncxpnt.src
│   │   │   ├── netip.cpp
│   │   │   ├── netutil.cpp
│   │   │   └── sources
│   │   ├── setup/
│   │   │   ├── makefile
│   │   │   ├── network setup wizard down-level setup component description.htm
│   │   │   ├── network_setup_wizard_down_level_setup_{52ffe463-7742-4242-9463-2ccc2501558a}.sld
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── version.h
│   │   │   ├── winxpchk.cpp
│   │   │   └── winxpchk.rc
│   │   ├── shared/
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── defconn.h
│   │   │   ├── fauxmfc.cpp
│   │   │   ├── fauxmfc.h
│   │   │   ├── localstr.h
│   │   │   ├── ncxp.thk
│   │   │   ├── netconn.h
│   │   │   ├── netip.h
│   │   │   ├── netutil.cpp
│   │   │   ├── parseinf.cpp
│   │   │   ├── parseinf.h
│   │   │   ├── rasapi.millen.txt
│   │   │   ├── rasapi.w2k.txt
│   │   │   ├── readme.txt
│   │   │   ├── registry.cpp
│   │   │   ├── registry.h
│   │   │   ├── sortstr.cpp
│   │   │   ├── sortstr.h
│   │   │   ├── strarray.cpp
│   │   │   ├── strarray.h
│   │   │   ├── strstri.cpp
│   │   │   ├── strstri.h
│   │   │   ├── util.cpp
│   │   │   └── util.h
│   │   ├── win95/
│   │   │   ├── netdi.h
│   │   │   ├── netdi1.h
│   │   │   ├── ras1.h
│   │   │   ├── readme.txt
│   │   │   ├── setupx.h
│   │   │   ├── setupx1.h
│   │   │   ├── setupx2.h
│   │   │   ├── setupx3.h
│   │   │   ├── setupx4.h
│   │   │   ├── svrapi.h
│   │   │   ├── svrapi1.h
│   │   │   ├── svrapi2.h
│   │   │   └── svrapi3.h
│   │   ├── wizard/
│   │   │   ├── dll/
│   │   │   │   ├── hasupnp.inf
│   │   │   │   ├── hnw.sed
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── noupnp.inf
│   │   │   │   ├── sources
│   │   │   │   └── windowsshell.manifest
│   │   │   ├── res/
│   │   │   │   ├── 95check.bmp
│   │   │   │   ├── config.avi
│   │   │   │   ├── header.bmp
│   │   │   │   ├── hnw.ico
│   │   │   │   ├── lowcolor.avi
│   │   │   │   ├── old_warning.ico
│   │   │   │   ├── sthelp.ico
│   │   │   │   ├── stinfo.ico
│   │   │   │   ├── watermark.bmp
│   │   │   │   └── wizard.ico
│   │   │   ├── srcc/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── comctlwrap.cpp
│   │   │   ├── comctlwrap.h
│   │   │   ├── config.cpp
│   │   │   ├── config.h
│   │   │   ├── crawler.cpp
│   │   │   ├── crawler.h
│   │   │   ├── cwnd.cpp
│   │   │   ├── cwnd.h
│   │   │   ├── debug.c
│   │   │   ├── dirs
│   │   │   ├── dll.cpp
│   │   │   ├── dllload.c
│   │   │   ├── hnetwiz.rc
│   │   │   ├── hnetwiz.rcv
│   │   │   ├── hnetwiz.src
│   │   │   ├── icsapi.h
│   │   │   ├── icsinst.cpp
│   │   │   ├── icsinst.h
│   │   │   ├── install.cpp
│   │   │   ├── install.h
│   │   │   ├── msprintx.h
│   │   │   ├── mydocs.cpp
│   │   │   ├── mydocs.h
│   │   │   ├── myprsht.cpp
│   │   │   ├── myprsht.h
│   │   │   ├── mysvrapi.cpp
│   │   │   ├── mysvrapi.h
│   │   │   ├── netapi.cpp
│   │   │   ├── netapi.h
│   │   │   ├── netenum.cpp
│   │   │   ├── netenum.h
│   │   │   ├── netinet.cpp
│   │   │   ├── netinet.h
│   │   │   ├── netip.cpp
│   │   │   ├── netip.h
│   │   │   ├── netras.cpp
│   │   │   ├── netras.h
│   │   │   ├── netutil.cpp
│   │   │   ├── netutil.h
│   │   │   ├── newapi.h
│   │   │   ├── nla.cpp
│   │   │   ├── nla.h
│   │   │   ├── ntwiz.cpp
│   │   │   ├── prnutil.cpp
│   │   │   ├── prnutil.h
│   │   │   ├── registry.cpp
│   │   │   ├── resource.h
│   │   │   ├── selfreg.inx
│   │   │   ├── sharing.cpp
│   │   │   ├── sharing.h
│   │   │   ├── shell.cpp
│   │   │   ├── shlwapiunwrap.h
│   │   │   ├── shlwapiwrap.cpp
│   │   │   ├── shlwapiwrap.h
│   │   │   ├── stdafx.h
│   │   │   ├── stdafx2.cpp
│   │   │   ├── strarray.cpp
│   │   │   ├── theapp.cpp
│   │   │   ├── theapp.h
│   │   │   ├── unicwrap.cpp
│   │   │   ├── unicwrap.h
│   │   │   └── util.cpp
│   │   ├── dirs
│   │   └── hnw.inc
│   ├── inetfind/
│   │   ├── assert.c
│   │   ├── common.c
│   │   ├── fnd.c
│   │   ├── fnd.h
│   │   ├── fndcf.c
│   │   ├── fndcm.c
│   │   ├── inetfind.def
│   │   ├── inetfind.ico
│   │   ├── inetfind.inf
│   │   ├── inetfind.rc
│   │   ├── inetfind.rcv
│   │   ├── makefile
│   │   ├── mem.c
│   │   └── sources
│   ├── keyremap/
│   │   ├── assert.c
│   │   ├── common.c
│   │   ├── keyremap.def
│   │   ├── keyremap.inf
│   │   ├── keyremap.rc
│   │   ├── makefile
│   │   ├── map.c
│   │   ├── map.h
│   │   ├── mapcf.c
│   │   ├── mapps.c
│   │   ├── mappsx.c
│   │   ├── mem.c
│   │   └── sources
│   ├── loadwc/
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── resdll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── loadwc.cpp
│   │   ├── loadwc.inc
│   │   ├── loadwc.rc
│   │   ├── loadwc.rcv
│   │   ├── loadwclc.rc
│   │   ├── makefile
│   │   └── resource.h
│   ├── logondui/
│   │   ├── gpres/
│   │   │   ├── go.bmp
│   │   │   ├── gokf.bmp
│   │   │   ├── info.bmp
│   │   │   ├── infokf.bmp
│   │   │   ├── logon.ui
│   │   │   ├── power.bmp
│   │   │   ├── sblinedownv.bmp
│   │   │   ├── sblineupv.bmp
│   │   │   ├── sbthumbv.bmp
│   │   │   ├── selection.bmp
│   │   │   └── spotlight.bmp
│   │   ├── backend.cpp
│   │   ├── backend.h
│   │   ├── chess.bmp
│   │   ├── clouds.bmp
│   │   ├── debug.cpp
│   │   ├── eballoon.cpp
│   │   ├── eballoon.h
│   │   ├── editframe.bmp
│   │   ├── flagstrip.bmp
│   │   ├── fx.cpp
│   │   ├── fx.h
│   │   ├── go.bmp
│   │   ├── gokf.bmp
│   │   ├── hgradientbottom.bmp
│   │   ├── hgradienttop.bmp
│   │   ├── info.bmp
│   │   ├── infokf.bmp
│   │   ├── langicon.cpp
│   │   ├── langicon.h
│   │   ├── logon.cpp
│   │   ├── logon.gh
│   │   ├── logon.gidl
│   │   ├── logon.h
│   │   ├── logon.rc
│   │   ├── logon.rcv
│   │   ├── logon.ui
│   │   ├── logonui.manifest
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── power.bmp
│   │   ├── powerkf.bmp
│   │   ├── priv.h
│   │   ├── productname.bmp
│   │   ├── resource.h
│   │   ├── sblinedownv.bmp
│   │   ├── sblineupv.bmp
│   │   ├── sbthumbv.bmp
│   │   ├── selection.bmp
│   │   ├── sources
│   │   ├── undock.bmp
│   │   ├── undockkf.bmp
│   │   ├── userframe.bmp
│   │   ├── userframesel.bmp
│   │   └── vdivider.bmp
│   ├── media/
│   │   ├── lib/
│   │   │   └── wmstubdrm_11461.lib
│   │   ├── test/
│   │   │   ├── makefile
│   │   │   ├── proptest.cpp
│   │   │   └── sources
│   │   ├── basemediaps.cpp
│   │   ├── basemediapss.cpp
│   │   ├── convert.cpp
│   │   ├── ids.h
│   │   ├── makefile
│   │   ├── mediaprop.h
│   │   ├── otherpss.cpp
│   │   ├── pch.h
│   │   ├── readme.txt
│   │   ├── selfreg.inf
│   │   ├── shmedia.def
│   │   ├── shmedia.rc
│   │   ├── shmedia.rcv
│   │   ├── sources
│   │   ├── thisdll.cpp
│   │   ├── thisdll.h
│   │   ├── thumbnail.cpp
│   │   ├── wmpss.cpp
│   │   ├── wmwrap.cpp
│   │   └── wmwrap.h
│   ├── mlang/
│   │   ├── dll/
│   │   │   ├── ieplace.txt
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── loc/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── res/
│   │   │   ├── ar.rc
│   │   │   ├── br.rc
│   │   │   ├── ca.rc
│   │   │   ├── cn.rc
│   │   │   ├── cs.rc
│   │   │   ├── da.rc
│   │   │   ├── de.rc
│   │   │   ├── el.rc
│   │   │   ├── es.rc
│   │   │   ├── eu.rc
│   │   │   ├── fi.rc
│   │   │   ├── fr.rc
│   │   │   ├── hu.rc
│   │   │   ├── it.rc
│   │   │   ├── iw.rc
│   │   │   ├── ja.rc
│   │   │   ├── ko.rc
│   │   │   ├── nl.rc
│   │   │   ├── no.rc
│   │   │   ├── pl.rc
│   │   │   ├── pt.rc
│   │   │   ├── ru.rc
│   │   │   ├── sk.rc
│   │   │   ├── sl.rc
│   │   │   ├── sv.rc
│   │   │   ├── tr.rc
│   │   │   └── tw.rc
│   │   ├── attrloc.cpp
│   │   ├── attrloc.h
│   │   ├── attrstr.cpp
│   │   ├── attrstr.h
│   │   ├── attrstra.cpp
│   │   ├── attrstra.h
│   │   ├── attrstrw.cpp
│   │   ├── attrstrw.h
│   │   ├── codepage.bin
│   │   ├── codepage.h
│   │   ├── convbase.cpp
│   │   ├── convbase.h
│   │   ├── convinet.cpp
│   │   ├── convobj.cpp
│   │   ├── convobj.h
│   │   ├── cpdetect.cpp
│   │   ├── cpdetect.h
│   │   ├── cpext.bin
│   │   ├── debug.c
│   │   ├── detcbase.cpp
│   │   ├── detcbase.h
│   │   ├── detcjpn.cpp
│   │   ├── detcjpn.h
│   │   ├── detckrn.cpp
│   │   ├── detckrn.h
│   │   ├── detect.h
│   │   ├── dirs
│   │   ├── dllload.cpp
│   │   ├── enumcp.cpp
│   │   ├── enumcp.h
│   │   ├── eucjobj.cpp
│   │   ├── eucjobj.h
│   │   ├── fechauto.cpp
│   │   ├── fechmap.cpp
│   │   ├── fechmap_.h
│   │   ├── fechrcnv.h
│   │   ├── font.h
│   │   ├── gnumakefile
│   │   ├── hzgbobj.cpp
│   │   ├── hzgbobj.h
│   │   ├── ichrcnv.cpp
│   │   ├── ichrcnv.h
│   │   ├── init.cpp
│   │   ├── jislex.cpp
│   │   ├── jisobj.cpp
│   │   ├── jisobj.h
│   │   ├── kscobj.cpp
│   │   ├── kscobj.h
│   │   ├── lccommon.h
│   │   ├── lcdetect.cpp
│   │   ├── lcdetect.h
│   │   ├── lcinit.cpp
│   │   ├── lexint_.h
│   │   ├── mimedb.cpp
│   │   ├── mimedb.h
│   │   ├── mimereg.cpp
│   │   ├── mlang.cpp
│   │   ├── mlang.dat
│   │   ├── mlang.def
│   │   ├── mlang.doc
│   │   ├── mlang.dsp
│   │   ├── mlang.fmap
│   │   ├── mlang.map
│   │   ├── mlang.rc
│   │   ├── mlang.rcv
│   │   ├── mlatl.h
│   │   ├── mlflink.cpp
│   │   ├── mlflink.h
│   │   ├── mllbcons.cpp
│   │   ├── mllbcons.h
│   │   ├── mlmain.h
│   │   ├── mlsbwalk.h
│   │   ├── mlstr.cpp
│   │   ├── mlstr.h
│   │   ├── mlstra.cpp
│   │   ├── mlstra.h
│   │   ├── mlstrbuf.h
│   │   ├── mlstrw.cpp
│   │   ├── mlstrw.h
│   │   ├── mlswalk.cpp
│   │   ├── mlswalk.h
│   │   ├── msencode.h
│   │   ├── private.h
│   │   ├── reg.cpp
│   │   ├── resource.h
│   │   ├── rfc1766.cpp
│   │   ├── selfreg.inx
│   │   ├── sources.inc
│   │   ├── utf7obj.cpp
│   │   ├── utf7obj.h
│   │   ├── utf8obj.cpp
│   │   ├── utf8obj.h
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── validate.cpp
│   │   ├── vcbuild.bat
│   │   └── windowsshell.manifest
│   ├── msident/
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── resdll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── dllload.cpp
│   │   ├── factory.cpp
│   │   ├── factory.h
│   │   ├── ident.cpp
│   │   ├── ident.hlp
│   │   ├── identmgr.cpp
│   │   ├── idenum.cpp
│   │   ├── keys.ico
│   │   ├── login.ico
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mluisup.h
│   │   ├── msident.chm
│   │   ├── msident.cnt
│   │   ├── msident.cpp
│   │   ├── msident.def
│   │   ├── msident.hlp
│   │   ├── msident.rc
│   │   ├── msident.rcv
│   │   ├── msidstub.rc
│   │   ├── multiui.cpp
│   │   ├── multiui.h
│   │   ├── multiusr.cpp
│   │   ├── multiusr.h
│   │   ├── multiutl.cpp
│   │   ├── multiutl.h
│   │   ├── private.h
│   │   ├── resource.h
│   │   ├── selfreg.inf
│   │   ├── strconst.h
│   │   ├── user.ico
│   │   └── yellow.ico
│   ├── msidle/
│   │   ├── sage/
│   │   │   ├── makefile
│   │   │   ├── sage.asm
│   │   │   └── sage.inc
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── msidle.cpp
│   │   ├── msidle.def
│   │   ├── msidle.h
│   │   ├── msidle.rc
│   │   ├── msidle.rcv
│   │   ├── resource.h
│   │   └── sources
│   ├── msnspa/
│   │   ├── makefile
│   │   ├── msnspa.c
│   │   ├── msnspa.h
│   │   ├── msnspa.ico
│   │   ├── msnspa.rc
│   │   ├── nntp.c
│   │   ├── pop3.c
│   │   ├── proxy.c
│   │   ├── sources
│   │   └── ui.c
│   ├── mydocs2/
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── copyhook.cpp
│   │   ├── debug.cpp
│   │   ├── dirs
│   │   ├── dll.cpp
│   │   ├── dll.h
│   │   ├── dllload.cpp
│   │   ├── dllload.h
│   │   ├── makefile.inc
│   │   ├── mydocs.def
│   │   ├── mydocsexts.cpp
│   │   ├── precomp.hxx
│   │   ├── prop.cpp
│   │   ├── prop.h
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── selfreg.inx
│   │   ├── sources.inc
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── version.h
│   │   └── windowsshell.manifest
│   ├── neptune/
│   │   ├── aidanl/
│   │   │   └── davtrans/
│   │   │       ├── asyncwnt/
│   │   │       │   ├── clsidslib/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── dll/
│   │   │       │   │   ├── makefile
│   │   │       │   │   └── sources
│   │   │       │   ├── idl/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── asyncwnt.cpp
│   │   │       │   ├── asyncwnt.def
│   │   │       │   ├── asyncwnt.h
│   │   │       │   ├── asyncwnt.rc
│   │   │       │   ├── asyncwntu.cpp
│   │   │       │   ├── clsids.cpp
│   │   │       │   ├── dirs
│   │   │       │   ├── factdata.cpp
│   │   │       │   └── iasyncwnt.idl
│   │   │       ├── clsids/
│   │   │       │   └── inc/
│   │   │       │       ├── asyncwnt.clsid.h
│   │   │       │       ├── davbagmn.clsid.h
│   │   │       │       ├── davinet.clsid.h
│   │   │       │       ├── davstore.clsid.h
│   │   │       │       ├── ftpstore.clsid.h
│   │   │       │       ├── ftpstrm.clsid.h
│   │   │       │       ├── httpstor.clsid.h
│   │   │       │       ├── httpstrm.clsid.h
│   │   │       │       └── shellstg.clsid.h
│   │   │       ├── common/
│   │   │       │   ├── comlnm/
│   │   │       │   │   ├── lib/
│   │   │       │   │   │   ├── makefile
│   │   │       │   │   │   ├── makefile.inc
│   │   │       │   │   │   └── sources
│   │   │       │   │   ├── dirs
│   │   │       │   │   ├── fact.cpp
│   │   │       │   │   ├── fact.h
│   │   │       │   │   ├── factdata.h
│   │   │       │   │   ├── reg.cpp
│   │   │       │   │   ├── reg.h
│   │   │       │   │   └── unk.h
│   │   │       │   ├── genxml/
│   │   │       │   │   ├── lib/
│   │   │       │   │   │   ├── makefile
│   │   │       │   │   │   ├── makefile.inc
│   │   │       │   │   │   └── sources
│   │   │       │   │   ├── tstdrv/
│   │   │       │   │   │   ├── dirs
│   │   │       │   │   │   └── td_genxml.cpp
│   │   │       │   │   ├── dirs
│   │   │       │   │   ├── qxml.cpp
│   │   │       │   │   ├── qxml.h
│   │   │       │   │   ├── qxmlenum.cpp
│   │   │       │   │   ├── qxmlhlpr.cpp
│   │   │       │   │   └── qxmli.cpp
│   │   │       │   ├── inc/
│   │   │       │   │   ├── dbgassrt.h
│   │   │       │   │   ├── generlst.h
│   │   │       │   │   ├── growvm.h
│   │   │       │   │   ├── httperr.h
│   │   │       │   │   ├── intfcach.h
│   │   │       │   │   ├── llbase.h
│   │   │       │   │   ├── mischlpr.h
│   │   │       │   │   ├── refcnt.h
│   │   │       │   │   ├── regexp.h
│   │   │       │   │   ├── regsuprt.h
│   │   │       │   │   ├── strconv.h
│   │   │       │   │   ├── strutil.h
│   │   │       │   │   ├── sxwdb.h
│   │   │       │   │   ├── timeconv.h
│   │   │       │   │   └── xmlhlpr.h
│   │   │       │   ├── src/
│   │   │       │   │   ├── dll/
│   │   │       │   │   │   ├── makefile
│   │   │       │   │   │   ├── makefile.inc
│   │   │       │   │   │   └── sources
│   │   │       │   │   ├── dirs
│   │   │       │   │   ├── generlst.cpp
│   │   │       │   │   ├── growvm.cpp
│   │   │       │   │   ├── intfcach.cpp
│   │   │       │   │   ├── regexp.cpp
│   │   │       │   │   ├── regsuprt.cpp
│   │   │       │   │   ├── rsenum.cpp
│   │   │       │   │   ├── rsimpl.cpp
│   │   │       │   │   ├── rsvalenum.cpp
│   │   │       │   │   ├── strconv.cpp
│   │   │       │   │   ├── strutil.cpp
│   │   │       │   │   └── timeconv.cpp
│   │   │       │   └── dirs
│   │   │       ├── davinet/
│   │   │       │   ├── clsidslib/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── dll/
│   │   │       │   │   ├── makefile
│   │   │       │   │   └── sources
│   │   │       │   ├── idl/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── tstdrv/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── sources
│   │   │       │   │   ├── tstdrv.cpp
│   │   │       │   │   └── tstdrv.rc
│   │   │       │   ├── xmltest/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── sources
│   │   │       │   │   ├── xmltest.cpp
│   │   │       │   │   ├── xmltest.rc
│   │   │       │   │   └── xmltest.txt
│   │   │       │   ├── acallfnd.cpp
│   │   │       │   ├── acallsmp.cpp
│   │   │       │   ├── asynccall.cpp
│   │   │       │   ├── asynccall.h
│   │   │       │   ├── clsids.cpp
│   │   │       │   ├── davinet.cpp
│   │   │       │   ├── davinet.def
│   │   │       │   ├── davinet.h
│   │   │       │   ├── davinet.rc
│   │   │       │   ├── davinetu.cpp
│   │   │       │   ├── dirs
│   │   │       │   ├── factdata.cpp
│   │   │       │   ├── idavinet.idl
│   │   │       │   ├── propfreq.cpp
│   │   │       │   ├── proppreq.cpp
│   │   │       │   └── propreqs.h
│   │   │       ├── davstore/
│   │   │       │   ├── clsidslib/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── dll/
│   │   │       │   │   ├── makefile
│   │   │       │   │   └── sources
│   │   │       │   ├── idl/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── tstdrv/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── sources
│   │   │       │   │   └── tstdrv.cpp
│   │   │       │   ├── clsids.cpp
│   │   │       │   ├── davstore.cpp
│   │   │       │   ├── davstore.def
│   │   │       │   ├── davstore.h
│   │   │       │   ├── davstoreu.cpp
│   │   │       │   ├── davstorn.cpp
│   │   │       │   ├── davstorn.h
│   │   │       │   ├── dirs
│   │   │       │   ├── factdata.cpp
│   │   │       │   ├── idavstore.idl
│   │   │       │   └── version.rc
│   │   │       ├── ftpstore/
│   │   │       │   ├── clsidslib/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── dll/
│   │   │       │   │   ├── makefile
│   │   │       │   │   └── sources
│   │   │       │   ├── tstdrv/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── sources
│   │   │       │   │   └── tstdrv.cpp
│   │   │       │   ├── clsids.cpp
│   │   │       │   ├── dirs
│   │   │       │   ├── factdata.cpp
│   │   │       │   ├── ftpstore.cpp
│   │   │       │   ├── ftpstore.def
│   │   │       │   ├── ftpstore.h
│   │   │       │   ├── ftpstoreu.cpp
│   │   │       │   ├── ftpstorn.cpp
│   │   │       │   ├── ftpstorn.h
│   │   │       │   └── version.rc
│   │   │       ├── ftpstrm/
│   │   │       │   ├── clsidslib/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── dll/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── tstdrv/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── sources
│   │   │       │   │   └── tstdrv.cpp
│   │   │       │   ├── clsids.cpp
│   │   │       │   ├── dirs
│   │   │       │   ├── factdata.cpp
│   │   │       │   ├── ftpstrm.cpp
│   │   │       │   ├── ftpstrm.def
│   │   │       │   ├── ftpstrm.h
│   │   │       │   ├── ftpstrm.rc
│   │   │       │   ├── ftpstrmu.cpp
│   │   │       │   ├── iftpstrm.idl
│   │   │       │   └── useful.h
│   │   │       ├── httpstrm/
│   │   │       │   ├── clsidslib/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── dll/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── idl/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── tstdrv/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── sources
│   │   │       │   │   ├── tstdrv.cpp
│   │   │       │   │   └── tstdrv.rc
│   │   │       │   ├── clsids.cpp
│   │   │       │   ├── dirs
│   │   │       │   ├── factdata.cpp
│   │   │       │   ├── httpstrm.cpp
│   │   │       │   ├── httpstrm.def
│   │   │       │   ├── httpstrm.h
│   │   │       │   ├── httpstrm.rc
│   │   │       │   ├── httpstrmu.cpp
│   │   │       │   ├── ihttpstrm.idl
│   │   │       │   └── useful.h
│   │   │       ├── ifaces/
│   │   │       │   ├── iasyncwnt.h
│   │   │       │   ├── idavbagmn.h
│   │   │       │   ├── idavinet.h
│   │   │       │   ├── idavstore.h
│   │   │       │   ├── ihttpprop.h
│   │   │       │   ├── ihttpstrm.h
│   │   │       │   └── ishellstg.h
│   │   │       ├── shellstg/
│   │   │       │   ├── clsidslib/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── dll/
│   │   │       │   │   ├── makefile
│   │   │       │   │   └── sources
│   │   │       │   ├── idl/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── makefile.inc
│   │   │       │   │   └── sources
│   │   │       │   ├── tstdrv/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── sources
│   │   │       │   │   └── tstdrv.cpp
│   │   │       │   ├── clsids.cpp
│   │   │       │   ├── dirs
│   │   │       │   ├── factdata.cpp
│   │   │       │   ├── ishellstg.idl
│   │   │       │   ├── regdll.cmd
│   │   │       │   ├── resource.h
│   │   │       │   ├── resource.rc
│   │   │       │   ├── shellstg.cpp
│   │   │       │   ├── shellstg.def
│   │   │       │   ├── shellstg.h
│   │   │       │   ├── shellstg.rc
│   │   │       │   ├── shellstgu.cpp
│   │   │       │   └── upload.avi
│   │   │       ├── common.inc
│   │   │       ├── olddirs
│   │   │       └── regdll.cmd
│   │   └── neptune.txt
│   ├── netplwiz/
│   │   ├── res/
│   │   │   ├── add_net_place.bmp
│   │   │   ├── add_net_place_hd.bmp
│   │   │   ├── addnp.ico
│   │   │   ├── banner.bmp
│   │   │   ├── cert.ico
│   │   │   ├── domuser.ico
│   │   │   ├── folder.ico
│   │   │   ├── grpuser.ico
│   │   │   ├── internet_photo_prt.bmp
│   │   │   ├── internet_photo_prt_hd.bmp
│   │   │   ├── lcluser.ico
│   │   │   ├── lusrmgr.msc
│   │   │   ├── mapnet.bmp
│   │   │   ├── mynet.ico
│   │   │   ├── needcad.ico
│   │   │   ├── noproviders.ico
│   │   │   ├── ppbanner.bmp
│   │   │   ├── ppdotnet.bmp
│   │   │   ├── ppwatermrk.bmp
│   │   │   ├── providers.xml
│   │   │   ├── resourcemap.xml
│   │   │   ├── seccheck.ico
│   │   │   ├── userbanner.bmp
│   │   │   ├── users.ico
│   │   │   ├── watermrk.bmp
│   │   │   ├── web_pub.bmp
│   │   │   └── web_pub_hd.bmp
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── anp.cpp
│   │   ├── data.cpp
│   │   ├── data.h
│   │   ├── dialog.cpp
│   │   ├── dialog.h
│   │   ├── dirs
│   │   ├── disconndlg.cpp
│   │   ├── dll.cpp
│   │   ├── getpp.cpp
│   │   ├── grpinfo.cpp
│   │   ├── grpinfo.h
│   │   ├── helpids.h
│   │   ├── join.cpp
│   │   ├── makefile.inc
│   │   ├── misc.cpp
│   │   ├── misc.h
│   │   ├── mnddlg.cpp
│   │   ├── netpage.cpp
│   │   ├── netpage.h
│   │   ├── netplace.cpp
│   │   ├── netplace.h
│   │   ├── netplwiz.src
│   │   ├── netwiz.cpp
│   │   ├── passportmisc.cpp
│   │   ├── password.cpp
│   │   ├── password.h
│   │   ├── placeswizard.manifest
│   │   ├── pubcopy.cpp
│   │   ├── pubdrop.cpp
│   │   ├── pubhelp.cpp
│   │   ├── publishing.rc
│   │   ├── pubpost.cpp
│   │   ├── pubwiz.cpp
│   │   ├── pubwiz.h
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── resourcemap.cpp
│   │   ├── selfreg.inx
│   │   ├── sources.inc
│   │   ├── stdafx.h
│   │   ├── unpage.cpp
│   │   ├── unpage.h
│   │   ├── usercpl.cpp
│   │   ├── userinfo.cpp
│   │   ├── userinfo.h
│   │   └── version.h
│   ├── nsc/
│   │   ├── autoscrl.c
│   │   ├── autoscrl.h
│   │   ├── browse.c
│   │   ├── common.h
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── dropsrc.c
│   │   ├── dropsrc.h
│   │   ├── idlist.c
│   │   ├── idlist.h
│   │   ├── main.c
│   │   ├── nsc.c
│   │   ├── nsc.def
│   │   ├── nsc.h
│   │   ├── nsc.mak
│   │   ├── nsc.mdp
│   │   ├── nsc.rc
│   │   ├── nsc.rcv
│   │   ├── nscdrop.c
│   │   └── resource.h
│   ├── occache/
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── res/
│   │   │   ├── download.avi
│   │   │   └── ocupdate.dlg
│   │   ├── resdll/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── activex.ico
│   │   ├── cdlbsc.cpp
│   │   ├── cdlbsc.hpp
│   │   ├── cleanoc.cpp
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── dlg.cpp
│   │   ├── dlg.h
│   │   ├── emptyvol.cpp
│   │   ├── emptyvol.h
│   │   ├── enum.cpp
│   │   ├── enum.h
│   │   ├── filenode.cpp
│   │   ├── filenode.h
│   │   ├── folder.cpp
│   │   ├── folder.h
│   │   ├── folder.ico
│   │   ├── general.cpp
│   │   ├── general.h
│   │   ├── global.h
│   │   ├── init.c
│   │   ├── init.h
│   │   ├── item.cpp
│   │   ├── item.h
│   │   ├── java_doc.ico
│   │   ├── java_x.ico
│   │   ├── makefile
│   │   ├── menu.cpp
│   │   ├── occache.def
│   │   ├── occache.inc
│   │   ├── occache.mak
│   │   ├── occache.rc
│   │   ├── occache.rcv
│   │   ├── occachlc.rc
│   │   ├── parseinf.cpp
│   │   ├── parseinf.h
│   │   ├── persist.cpp
│   │   ├── property.cpp
│   │   ├── resource.h
│   │   ├── selfreg.inx
│   │   ├── utils.cpp
│   │   ├── utils.h
│   │   └── view.cpp
│   ├── pack/
│   │   ├── packexe/
│   │   │   ├── base/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── ids.h
│   │   │   ├── pack2.ico
│   │   │   ├── packager.c
│   │   │   ├── packager.rc
│   │   │   ├── packager.rcv
│   │   │   └── priv.h
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── iadvsink.cpp
│   │   ├── idataobj.cpp
│   │   ├── ids.h
│   │   ├── ioleobj.cpp
│   │   ├── iperfile.cpp
│   │   ├── iperstor.cpp
│   │   ├── irunobj.cpp
│   │   ├── iviewobj.cpp
│   │   ├── makefile
│   │   ├── pack2.cpp
│   │   ├── pack2.def
│   │   ├── pack2.ico
│   │   ├── pack2.rc
│   │   ├── pack2.rcv
│   │   ├── pack2.reg
│   │   ├── pack2.src
│   │   ├── pack2cls.cpp
│   │   ├── packager.cpp
│   │   ├── packager.rgs
│   │   ├── packguid.h
│   │   ├── packutil.cpp
│   │   ├── packutil.h
│   │   ├── packwiz.bmp
│   │   ├── packwiz.cpp
│   │   ├── priv.h
│   │   ├── privcpp.h
│   │   ├── selfreg.inf
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── powertoy/
│   │   ├── res/
│   │   │   └── sshow.exe
│   │   ├── dll.cpp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── powertoy.def
│   │   ├── precomp.h
│   │   ├── resize.cpp
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── resource.rcv
│   │   ├── selfreg.inx
│   │   ├── slideshow.cpp
│   │   ├── sources
│   │   └── windowsshell.manifest
│   ├── pstore/
│   │   ├── inc/
│   │   │   ├── pstore.h
│   │   │   └── unicode.h
│   │   ├── lib/
│   │   │   └── i386/
│   │   │       ├── crtem.lib
│   │   │       ├── pstorec.lib
│   │   │       └── unicode.lib
│   │   ├── classfac.cpp
│   │   ├── classfac.h
│   │   ├── enumid.cpp
│   │   ├── enumid.h
│   │   ├── folder.ico
│   │   ├── folderop.ico
│   │   ├── global.ico
│   │   ├── guid.h
│   │   ├── icon.cpp
│   │   ├── icon.h
│   │   ├── item.ico
│   │   ├── listansi.cpp
│   │   ├── listu.h
│   │   ├── listunic.cpp
│   │   ├── main.cpp
│   │   ├── makefile
│   │   ├── provider.ico
│   │   ├── psexsup.cpp
│   │   ├── psexsup.h
│   │   ├── pstoreex.def
│   │   ├── pstoreex.ico
│   │   ├── pstoreex.rc
│   │   ├── resource.h
│   │   ├── shfolder.cpp
│   │   ├── shfolder.h
│   │   ├── shview.cpp
│   │   ├── shview.h
│   │   ├── sources
│   │   ├── tools.h
│   │   ├── utility.cpp
│   │   └── utility.h
│   ├── qlaunch/
│   │   ├── channels.scf
│   │   ├── desktop.scf
│   │   ├── explorer.scf
│   │   ├── makefile
│   │   └── sources
│   ├── qvhack/
│   │   ├── main.cpp
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── sources
│   │   └── version.h
│   ├── ratings/
│   │   ├── common/
│   │   │   ├── debug32/
│   │   │   │   └── depend32.mk
│   │   │   ├── retail32/
│   │   │   │   └── depend32.mk
│   │   │   ├── alloc.cpp
│   │   │   ├── bufbase.cpp
│   │   │   ├── buffer.cpp
│   │   │   ├── bufglob.cpp
│   │   │   ├── bufloc.cpp
│   │   │   ├── chr.cpp
│   │   │   ├── cmp.cpp
│   │   │   ├── convtime.cpp
│   │   │   ├── cpycat.cpp
│   │   │   ├── depend32.mk
│   │   │   ├── dostime.cpp
│   │   │   ├── iconlbox.cpp
│   │   │   ├── initstr.cpp
│   │   │   ├── istr.cpp
│   │   │   ├── istraux.cpp
│   │   │   ├── makefile
│   │   │   ├── npassert.cpp
│   │   │   ├── npcommon.h
│   │   │   ├── npcrit.cpp
│   │   │   ├── npgenerr.cpp
│   │   │   ├── npmsg.cpp
│   │   │   ├── purecall.cpp
│   │   │   ├── regentry.cpp
│   │   │   ├── sched.cpp
│   │   │   ├── sources
│   │   │   ├── spn.cpp
│   │   │   ├── str.cpp
│   │   │   ├── strassgn.cpp
│   │   │   ├── stratoi.cpp
│   │   │   ├── stratol.cpp
│   │   │   ├── strcat.cpp
│   │   │   ├── strchr.cpp
│   │   │   ├── strcmp.cpp
│   │   │   ├── strcspn.cpp
│   │   │   ├── strdss.cpp
│   │   │   ├── stricmp.cpp
│   │   │   ├── string.cpp
│   │   │   ├── strinsrt.cpp
│   │   │   ├── stris.cpp
│   │   │   ├── stristr.cpp
│   │   │   ├── strload.cpp
│   │   │   ├── strmisc.cpp
│   │   │   ├── strnchar.cpp
│   │   │   ├── strncmp.cpp
│   │   │   ├── strncpy.cpp
│   │   │   ├── strnicmp.cpp
│   │   │   ├── strparty.cpp
│   │   │   ├── strprof.cpp
│   │   │   ├── strqss.cpp
│   │   │   ├── strrchr.cpp
│   │   │   ├── strrss.cpp
│   │   │   ├── strspn.cpp
│   │   │   ├── strstr.cpp
│   │   │   ├── strtok.cpp
│   │   │   ├── strupr.cpp
│   │   │   ├── timedata.cpp
│   │   │   └── upr.cpp
│   │   ├── inc/
│   │   │   ├── base.h
│   │   │   ├── buffer.h
│   │   │   ├── contxids.h
│   │   │   ├── convtime.h
│   │   │   ├── iconlbox.h
│   │   │   ├── netlib.h
│   │   │   ├── netmpr.h
│   │   │   ├── netspi.h
│   │   │   ├── nowindep.h
│   │   │   ├── npalloc.h
│   │   │   ├── npassert.h
│   │   │   ├── npcrit.h
│   │   │   ├── npdefs.h
│   │   │   ├── npmsg.h
│   │   │   ├── npstring.h
│   │   │   ├── npstubx.h
│   │   │   ├── regentry.h
│   │   │   └── sched.h
│   │   ├── mslocusr/
│   │   │   ├── debug32/
│   │   │   │   └── depend32.mk
│   │   │   ├── retail32/
│   │   │   │   └── depend32.mk
│   │   │   ├── 101.bmp
│   │   │   ├── 103.ico
│   │   │   ├── 104.ico
│   │   │   ├── 106.bmp
│   │   │   ├── 106win98.bmp
│   │   │   ├── 107.bmp
│   │   │   ├── 107win98.bmp
│   │   │   ├── bitmap1.bmp
│   │   │   ├── depend32.mk
│   │   │   ├── dllload.c
│   │   │   ├── logonui.rc
│   │   │   ├── makefile
│   │   │   ├── mslocusr.cpp
│   │   │   ├── mslocusr.def
│   │   │   ├── mslocusr.h
│   │   │   ├── mslocusr.rc
│   │   │   ├── mslocusr.rcv
│   │   │   ├── mslocusr.reg
│   │   │   ├── mslucpl.cpp
│   │   │   ├── msludb.cpp
│   │   │   ├── msluenum.cpp
│   │   │   ├── msluglob.h
│   │   │   ├── msluinst.cpp
│   │   │   ├── mslunp.cpp
│   │   │   ├── msluobj.cpp
│   │   │   ├── msluuser.cpp
│   │   │   ├── msluwiz.cpp
│   │   │   ├── netmpr.h
│   │   │   ├── netspi.h
│   │   │   ├── pcerr.h
│   │   │   ├── pch.cpp
│   │   │   ├── profiles.cpp
│   │   │   ├── profiles.h
│   │   │   ├── pwlapi.h
│   │   │   ├── resource.h
│   │   │   ├── settings.cpp
│   │   │   ├── sources
│   │   │   ├── superpw.cpp
│   │   │   └── winnetwk.h
│   │   ├── msrating/
│   │   │   ├── debug32/
│   │   │   │   └── depend32.mk
│   │   │   ├── dll/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── windowsshell.manifest
│   │   │   ├── ntapi/
│   │   │   │   ├── gnumakefile
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── resdll/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── retail32/
│   │   │   │   └── depend32.mk
│   │   │   ├── advdlg.cpp
│   │   │   ├── advdlg.h
│   │   │   ├── apithk.c
│   │   │   ├── apithk.h
│   │   │   ├── apithk.inc
│   │   │   ├── apprdlg.cpp
│   │   │   ├── apprdlg.h
│   │   │   ├── array.h
│   │   │   ├── basedlg.h
│   │   │   ├── category.bmp
│   │   │   ├── chngdlg.h
│   │   │   ├── comobj.cpp
│   │   │   ├── custfile.cpp
│   │   │   ├── custfile.h
│   │   │   ├── debug.cpp
│   │   │   ├── depend32.mk
│   │   │   ├── dirs
│   │   │   ├── down.ico
│   │   │   ├── filedlg.cpp
│   │   │   ├── filedlg.h
│   │   │   ├── gendlg.cpp
│   │   │   ├── gendlg.h
│   │   │   ├── hint.cpp
│   │   │   ├── hint.h
│   │   │   ├── introdlg.cpp
│   │   │   ├── introdlg.h
│   │   │   ├── irating.bmp
│   │   │   ├── keys.bmp
│   │   │   ├── keys.ico
│   │   │   ├── locks.bmp
│   │   │   ├── masterky.ico
│   │   │   ├── mslubase.cpp
│   │   │   ├── mslubase.h
│   │   │   ├── msludlg.cpp
│   │   │   ├── msluglob.h
│   │   │   ├── msluprop.cpp
│   │   │   ├── msluprop.h
│   │   │   ├── msratelc.def
│   │   │   ├── msratelc.rc
│   │   │   ├── msrating.cpp
│   │   │   ├── msrating.def
│   │   │   ├── msrating.h
│   │   │   ├── msrating.rc
│   │   │   ├── msrating.rcv
│   │   │   ├── msrating.reg
│   │   │   ├── nottrust.ico
│   │   │   ├── parselbl.cpp
│   │   │   ├── parselbl.h
│   │   │   ├── parserat.cpp
│   │   │   ├── passdlg.cpp
│   │   │   ├── passdlg.h
│   │   │   ├── pch.cpp
│   │   │   ├── picsdlg.cpp
│   │   │   ├── picsdlg.h
│   │   │   ├── picsrule.cpp
│   │   │   ├── picsrule.h
│   │   │   ├── picsuser.cpp
│   │   │   ├── pleasdlg.cpp
│   │   │   ├── pleasdlg.h
│   │   │   ├── rapprov.ico
│   │   │   ├── ratcats.bmp
│   │   │   ├── ratguid.cpp
│   │   │   ├── ratguid.h
│   │   │   ├── ratings.bat
│   │   │   ├── ratings.cpp
│   │   │   ├── ratings.ico
│   │   │   ├── ratsites.bmp
│   │   │   ├── ratsys.bmp
│   │   │   ├── rbureau.ico
│   │   │   ├── rcateg.ico
│   │   │   ├── rdenied.ico
│   │   │   ├── reghive.cpp
│   │   │   ├── reghive.h
│   │   │   ├── resource.h
│   │   │   ├── retail.inf
│   │   │   ├── rocycle.cpp
│   │   │   ├── roll.cpp
│   │   │   ├── roll.h
│   │   │   ├── rors.cpp
│   │   │   ├── rors.h
│   │   │   ├── rpasswrd.ico
│   │   │   ├── rsac.ico
│   │   │   ├── rsites.ico
│   │   │   ├── security.ico
│   │   │   ├── selfreg_ratings.inf
│   │   │   ├── superpw.cpp
│   │   │   ├── systems.bmp
│   │   │   ├── toffdlg.cpp
│   │   │   ├── toffdlg.h
│   │   │   ├── trusted.ico
│   │   │   ├── unrated.bmp
│   │   │   └── up.ico
│   │   ├── npstub/
│   │   │   ├── win95/
│   │   │   │   ├── ienpstub.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── mpr.lib
│   │   │   ├── netfam.inf
│   │   │   ├── nphook.h
│   │   │   ├── npord.h
│   │   │   ├── npstub.cpp
│   │   │   ├── npstub.h
│   │   │   ├── npstub.rc
│   │   │   └── npstub.rcv
│   │   ├── sample/
│   │   │   ├── classes.h
│   │   │   ├── comobj.cpp
│   │   │   ├── defguid.cpp
│   │   │   ├── defguid.h
│   │   │   ├── getlabel.cpp
│   │   │   ├── project.h
│   │   │   ├── ratings.h
│   │   │   ├── readme.txt
│   │   │   ├── sample.def
│   │   │   ├── sample.mak
│   │   │   ├── sample.mdp
│   │   │   ├── sample.ncb
│   │   │   └── sample.rc
│   │   ├── common32.mk
│   │   ├── dirs
│   │   ├── makefile
│   │   ├── ratings.inc
│   │   └── ratings.mk
│   ├── sendmail/
│   │   ├── comdll.cpp
│   │   ├── debug.cpp
│   │   ├── desklink.cpp
│   │   ├── mail.cpp
│   │   ├── mail.ico
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── resource.h
│   │   ├── sendmail.def
│   │   ├── sendmail.mdp
│   │   ├── sendmail.rc
│   │   ├── sendmail.rcv
│   │   ├── sendto.cpp
│   │   ├── sendto.h
│   │   ├── sources
│   │   ├── util.cpp
│   │   └── windowsshell.manifest
│   ├── shfolder/
│   │   ├── app/
│   │   │   ├── app.cpp
│   │   │   ├── app.dsp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── loc/
│   │   │   ├── br.rc
│   │   │   ├── ca.rc
│   │   │   ├── cn.rc
│   │   │   ├── cs.rc
│   │   │   ├── da.rc
│   │   │   ├── de.rc
│   │   │   ├── el.rc
│   │   │   ├── es.rc
│   │   │   ├── eu.rc
│   │   │   ├── fi.rc
│   │   │   ├── fr.rc
│   │   │   ├── hu.rc
│   │   │   ├── is.rc
│   │   │   ├── it.rc
│   │   │   ├── ja.rc
│   │   │   ├── ko.rc
│   │   │   ├── nl.rc
│   │   │   ├── no.rc
│   │   │   ├── pl.rc
│   │   │   ├── pt.rc
│   │   │   ├── ru.rc
│   │   │   ├── sk.rc
│   │   │   ├── sl.rc
│   │   │   ├── sv.rc
│   │   │   ├── tr.rc
│   │   │   └── tw.rc
│   │   ├── folder.c
│   │   ├── folder.def
│   │   ├── folder.fmap
│   │   ├── folder.rc
│   │   ├── folder.rcv
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── shfldcab.sed
│   │   ├── shfldexe.sed
│   │   ├── shfolder.inf
│   │   └── sources
│   ├── shgina/
│   │   ├── res/
│   │   │   ├── airplane.bmp
│   │   │   ├── astro.bmp
│   │   │   ├── beach.bmp
│   │   │   ├── butterfl.bmp
│   │   │   ├── car.bmp
│   │   │   ├── cat.bmp
│   │   │   ├── chess.bmp
│   │   │   ├── dirtbike.bmp
│   │   │   ├── dog.bmp
│   │   │   ├── drip.bmp
│   │   │   ├── duck.bmp
│   │   │   ├── fish.bmp
│   │   │   ├── frog.bmp
│   │   │   ├── guest.bmp
│   │   │   ├── guitar.bmp
│   │   │   ├── horses.bmp
│   │   │   ├── kick.bmp
│   │   │   ├── liftoff.bmp
│   │   │   ├── palmtree.bmp
│   │   │   ├── pnkflowr.bmp
│   │   │   ├── redflowr.bmp
│   │   │   ├── skater.bmp
│   │   │   ├── snwflake.bmp
│   │   │   └── soccer.bmp
│   │   ├── cenumusernotify.cpp
│   │   ├── cenumusers.cpp
│   │   ├── cidispatchhelper.cpp
│   │   ├── cidispatchhelper.h
│   │   ├── cinteractivelogon.cpp
│   │   ├── cinteractivelogon.h
│   │   ├── classfactory.cpp
│   │   ├── clocalmachine.cpp
│   │   ├── clogonstatushost.cpp
│   │   ├── cuser.cpp
│   │   ├── debug.cpp
│   │   ├── dllmain.cpp
│   │   ├── dllreg.cpp
│   │   ├── logonipc.cpp
│   │   ├── logonipc.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── priv.h
│   │   ├── resource.h
│   │   ├── selfreg.inx
│   │   ├── shgina.def
│   │   ├── shgina.rc
│   │   ├── shgina.rcv
│   │   ├── sources
│   │   └── userom.h
│   ├── shimgvw/
│   │   ├── res/
│   │   │   ├── filecopy.avi
│   │   │   ├── fullscn.ico
│   │   │   ├── harrow.cur
│   │   │   ├── hmove.cur
│   │   │   ├── mail.ico
│   │   │   ├── preview.rgs
│   │   │   ├── printer.ico
│   │   │   ├── printman.ico
│   │   │   ├── rc_bitmap.ico
│   │   │   ├── rc_gif.ico
│   │   │   ├── rc_jpeg.ico
│   │   │   ├── rc_tif.ico
│   │   │   ├── rotate.avi
│   │   │   ├── sstbar.bmp
│   │   │   ├── sstbar8.bmp
│   │   │   ├── sstbar8h.bmp
│   │   │   ├── sstbarh.bmp
│   │   │   ├── toolbar.bmp
│   │   │   ├── toolbarh.bmp
│   │   │   ├── toolbr8.bmp
│   │   │   ├── toolbr8h.bmp
│   │   │   ├── viewer.htm
│   │   │   ├── viewern.htm
│   │   │   ├── zoomin.cur
│   │   │   └── zoomout.cur
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── atl.cpp
│   │   ├── autoplay.cpp
│   │   ├── dirs
│   │   ├── docfile.cpp
│   │   ├── docfile.h
│   │   ├── events.cpp
│   │   ├── events.h
│   │   ├── extmsg.mc
│   │   ├── gdithumb.cpp
│   │   ├── gdithumb.h
│   │   ├── guids.h
│   │   ├── html.cpp
│   │   ├── html.h
│   │   ├── htmlgen.cpp
│   │   ├── imagprop.h
│   │   ├── imgdata.cpp
│   │   ├── imgprop.cpp
│   │   ├── makefile.inc
│   │   ├── photoverb.cpp
│   │   ├── precomp.h
│   │   ├── prevctrl.cpp
│   │   ├── prevctrl.h
│   │   ├── prevwnd.cpp
│   │   ├── prevwnd.h
│   │   ├── recompress.cpp
│   │   ├── resource.h
│   │   ├── resource.rcv
│   │   ├── selfreg.inx
│   │   ├── seltrack.cpp
│   │   ├── seltrack.h
│   │   ├── shimgvw.cpp
│   │   ├── shimgvw.def
│   │   ├── shimgvw.dsp
│   │   ├── shimgvw.dsw
│   │   ├── shimgvw.rc
│   │   ├── shutil.cpp
│   │   ├── shutil.h
│   │   ├── sources.inc
│   │   ├── tasks.cpp
│   │   ├── tasks.h
│   │   ├── thumbutil.cpp
│   │   ├── thumbutil.h
│   │   ├── zoomwnd.cpp
│   │   └── zoomwnd.h
│   ├── shscrap/
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── bookmk.ico
│   │   ├── cache.reg
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── fldtemp.ico
│   │   ├── ids.h
│   │   ├── matrix.txt
│   │   ├── mspaint.reg
│   │   ├── sccls.cpp
│   │   ├── sccreate.cpp
│   │   ├── scdata.cpp
│   │   ├── scext.cpp
│   │   ├── scguid.h
│   │   ├── scrap.ico
│   │   ├── shole.cpp
│   │   ├── shole.def
│   │   ├── shole.h
│   │   ├── shole.rc
│   │   ├── shole.rcv
│   │   ├── shole.reg
│   │   ├── sources.inc
│   │   ├── template.cpp
│   │   ├── wishlist.txt
│   │   ├── word7.reg
│   │   └── wordpad.reg
│   ├── shtl/
│   │   ├── autoptr.cpp
│   │   ├── autoptr.h
│   │   ├── cidl.cpp
│   │   ├── cidl.h
│   │   ├── cshalloc.cpp
│   │   ├── cshalloc.h
│   │   ├── dexception.h
│   │   ├── dvariant.h
│   │   ├── invsemaphore.h
│   │   ├── misc.h
│   │   ├── shtl.cpp
│   │   ├── shtl.h
│   │   ├── simreg.cpp
│   │   ├── simreg.h
│   │   ├── sources
│   │   ├── tpath.cpp
│   │   ├── tpath.h
│   │   ├── tstring.cpp
│   │   ├── tstring.h
│   │   └── warnings.h
│   ├── srchasst/
│   │   ├── logos/
│   │   │   ├── aol.gif
│   │   │   ├── av.gif
│   │   │   ├── bf.gif
│   │   │   ├── dn.gif
│   │   │   ├── en.gif
│   │   │   ├── es.gif
│   │   │   ├── eu.gif
│   │   │   ├── ex.gif
│   │   │   ├── hb.gif
│   │   │   ├── if.gif
│   │   │   ├── is.gif
│   │   │   ├── ls.gif
│   │   │   ├── ly.gif
│   │   │   ├── ng.gif
│   │   │   ├── sb.gif
│   │   │   ├── ya.gif
│   │   │   └── yk.gif
│   │   ├── downcolr.gif
│   │   ├── downgry.gif
│   │   ├── hdrback.bmp
│   │   ├── icon.gif
│   │   ├── makefile
│   │   ├── picker.gif
│   │   ├── picksrch.htm
│   │   ├── provider.js
│   │   ├── provider.mdb
│   │   ├── sources
│   │   ├── srchasst.htm
│   │   ├── srchcust.hta
│   │   ├── srchcust.htm
│   │   ├── upcolr.gif
│   │   └── upgry.gif
│   ├── sshow/
│   │   ├── res/
│   │   │   ├── 1.bmp
│   │   │   ├── sstbar.bmp
│   │   │   └── sstbarh.bmp
│   │   ├── autorun.inf
│   │   ├── extimer.cpp
│   │   ├── extimer.h
│   │   ├── findfile.cpp
│   │   ├── findfile.h
│   │   ├── findimgs.cpp
│   │   ├── findimgs.h
│   │   ├── findinstance.h
│   │   ├── findthrd.h
│   │   ├── gphelper.cpp
│   │   ├── gphelper.h
│   │   ├── imagescr.cpp
│   │   ├── imagescr.h
│   │   ├── imgs.cpp
│   │   ├── imgs.h
│   │   ├── makefile
│   │   ├── painters.cpp
│   │   ├── painters.h
│   │   ├── precomp.h
│   │   ├── psutil.h
│   │   ├── simarray.h
│   │   ├── simdc.h
│   │   ├── simlist.h
│   │   ├── simstr.h
│   │   ├── simtok.h
│   │   ├── sources
│   │   ├── sshndler.cpp
│   │   ├── sshndler.h
│   │   ├── sshow.cpp
│   │   ├── sshow.rcv
│   │   ├── ssmprsrc.h
│   │   ├── ssmprsrc.rc
│   │   ├── ssutil.cpp
│   │   ├── ssutil.h
│   │   └── waitcurs.h
│   ├── systray/
│   │   ├── dll/
│   │   │   ├── access.c
│   │   │   ├── battplug.ico
│   │   │   ├── cfact.cpp
│   │   │   ├── cfact.h
│   │   │   ├── csc.c
│   │   │   ├── csc.ico
│   │   │   ├── csc1.ico
│   │   │   ├── csc2.ico
│   │   │   ├── csc3.ico
│   │   │   ├── csc4.ico
│   │   │   ├── dll.cpp
│   │   │   ├── faxing.ico
│   │   │   ├── faxnew.ico
│   │   │   ├── fk.ico
│   │   │   ├── hotplug.ico
│   │   │   ├── hplug.c
│   │   │   ├── idle_blk.avi
│   │   │   ├── makefile
│   │   │   ├── mk_bb.ico
│   │   │   ├── mk_bg.ico
│   │   │   ├── mk_bt.ico
│   │   │   ├── mk_gb.ico
│   │   │   ├── mk_gg.ico
│   │   │   ├── mk_gt.ico
│   │   │   ├── mk_pass.ico
│   │   │   ├── mk_tb.ico
│   │   │   ├── mk_tg.ico
│   │   │   ├── mk_tt.ico
│   │   │   ├── mute.ico
│   │   │   ├── pccard.c
│   │   │   ├── pccrdapi.h
│   │   │   ├── pcmcia.ico
│   │   │   ├── power.c
│   │   │   ├── print.cpp
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stclsid.h
│   │   │   ├── stdafx.h
│   │   │   ├── stk0000.ico
│   │   │   ├── stk0001.ico
│   │   │   ├── stk0010.ico
│   │   │   ├── stk0011.ico
│   │   │   ├── stk0100.ico
│   │   │   ├── stk0101.ico
│   │   │   ├── stk0110.ico
│   │   │   ├── stk0111.ico
│   │   │   ├── stk1000.ico
│   │   │   ├── stk1001.ico
│   │   │   ├── stk1010.ico
│   │   │   ├── stk1011.ico
│   │   │   ├── stk1100.ico
│   │   │   ├── stk1101.ico
│   │   │   ├── stk1110.ico
│   │   │   ├── stk1111.ico
│   │   │   ├── stobject.cpp
│   │   │   ├── stobject.def
│   │   │   ├── stobject.h
│   │   │   ├── stresid.h
│   │   │   ├── systray.c
│   │   │   ├── systray.h
│   │   │   ├── systray.rc
│   │   │   ├── to_comp.avi
│   │   │   ├── to_fax.avi
│   │   │   ├── usbui.c
│   │   │   ├── version.h
│   │   │   ├── volume.c
│   │   │   ├── volume.ico
│   │   │   ├── vpowerd.h
│   │   │   └── windowsshell.manifest
│   │   ├── exestub/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── systray.c
│   │   │   ├── systray.def
│   │   │   ├── systray.rc
│   │   │   └── version.h
│   │   ├── test/
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   ├── taskui/
│   │   ├── nusrmgr/
│   │   │   ├── html/
│   │   │   │   ├── accountgrey.bmp
│   │   │   │   ├── body.htc
│   │   │   │   ├── inputfield.htc
│   │   │   │   ├── learn.gif
│   │   │   │   ├── logonpage.htm
│   │   │   │   ├── logonpage.js
│   │   │   │   ├── logonpage_sec.htm
│   │   │   │   ├── mainpage.htm
│   │   │   │   ├── mainpage_sec.htm
│   │   │   │   ├── nusrmgr.css
│   │   │   │   ├── popup.htc
│   │   │   │   ├── selectable.htc
│   │   │   │   ├── userpage.htm
│   │   │   │   ├── userpage.js
│   │   │   │   └── userpage_sec.htm
│   │   │   ├── backgnd.bmp
│   │   │   ├── htmlimpl.h
│   │   │   ├── logonpage.cpp
│   │   │   ├── logonpage.h
│   │   │   ├── mainpage.cpp
│   │   │   ├── mainpage.h
│   │   │   ├── makefile
│   │   │   ├── nusrmgr.cpp
│   │   │   ├── nusrmgr.idl
│   │   │   ├── nusrmgr.rc
│   │   │   ├── nusrmgr.rcv
│   │   │   ├── pagefact.cpp
│   │   │   ├── pagefact.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── userpage.cpp
│   │   │   └── userpage.h
│   │   ├── test/
│   │   │   ├── backgnd.bmp
│   │   │   ├── litecont.bmp
│   │   │   ├── litecontrol.cpp
│   │   │   ├── litecontrol.h
│   │   │   ├── mainwnd.cpp
│   │   │   ├── mainwnd.h
│   │   │   ├── makefile
│   │   │   ├── page1.cpp
│   │   │   ├── page1.h
│   │   │   ├── page2.cpp
│   │   │   ├── page2.h
│   │   │   ├── pagefact.cpp
│   │   │   ├── pagefact.h
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── taskapp.cpp
│   │   │   ├── taskapp.idl
│   │   │   ├── taskapp.rc
│   │   │   └── taskapp.rcv
│   │   ├── backgnd.bmp
│   │   ├── cbsc.h
│   │   ├── cdpa.h
│   │   ├── debug.cpp
│   │   ├── dlldatax.c
│   │   ├── dlldatax.h
│   │   ├── htmlcontrol.cpp
│   │   ├── htmlcontrol.h
│   │   ├── htmlcontrol.rgs
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── nbdef.bmp
│   │   ├── nbdefhi.bmp
│   │   ├── nbhot.bmp
│   │   ├── nbhothi.bmp
│   │   ├── page.cpp
│   │   ├── page.h
│   │   ├── propbag.cpp
│   │   ├── propbag.h
│   │   ├── resource.h
│   │   ├── selfreg.inx
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── taskframe.cpp
│   │   ├── taskframe.h
│   │   ├── tasksheet.cpp
│   │   ├── tasksheet.h
│   │   ├── tasksheet.rgs
│   │   ├── taskui.cpp
│   │   ├── taskui.idl
│   │   ├── taskui.rc
│   │   ├── taskui.rcv
│   │   ├── taskui.src
│   │   ├── taskui.ui
│   │   ├── taskui_right.ui
│   │   ├── topleftcorner.bmp
│   │   └── toprightcorner.bmp
│   ├── url/
│   │   ├── dll/
│   │   │   ├── gnumakefile
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── resdll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── srcc/
│   │   │   ├── gnumakefile
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── addon.h
│   │   ├── assoc.c
│   │   ├── assoc.h
│   │   ├── autodial.cpp
│   │   ├── autodial.hpp
│   │   ├── cfmacros.h
│   │   ├── chkinall.bat
│   │   ├── chkinlib.bat
│   │   ├── clsfact.cpp
│   │   ├── clsfact.h
│   │   ├── comc.c
│   │   ├── comc.h
│   │   ├── comcpp.cpp
│   │   ├── comcpp.hpp
│   │   ├── connapi.h
│   │   ├── contmenu.cpp
│   │   ├── contxids.h
│   │   ├── dataobj.cpp
│   │   ├── dataobj.hpp
│   │   ├── debbase.h
│   │   ├── debspew.c
│   │   ├── debspew.h
│   │   ├── dialmsg.h
│   │   ├── dirs
│   │   ├── dllinit.cpp
│   │   ├── enumfmte.cpp
│   │   ├── enumfmte.hpp
│   │   ├── extricon.cpp
│   │   ├── extricon.h
│   │   ├── filetype.c
│   │   ├── filetype.h
│   │   ├── fsassoc.c
│   │   ├── ftps.cpp
│   │   ├── ftps.hpp
│   │   ├── gnumakefile
│   │   ├── guids.cpp
│   │   ├── hash.c
│   │   ├── inetcpl.c
│   │   ├── inetcpl.h
│   │   ├── inetps.cpp
│   │   ├── inetps.hpp
│   │   ├── inifile.c
│   │   ├── inifile.h
│   │   ├── init.cpp
│   │   ├── init.h
│   │   ├── inline.hpp
│   │   ├── intshcut.cpp
│   │   ├── intshcut.hpp
│   │   ├── intshcut.txt
│   │   ├── isguids.c
│   │   ├── ispriv.h
│   │   ├── mailto.ico
│   │   ├── makefile
│   │   ├── mapi.h
│   │   ├── news.ico
│   │   ├── newshk.cpp
│   │   ├── nt.reg
│   │   ├── oharestr.h
│   │   ├── olestock.h
│   │   ├── olevalid.c
│   │   ├── olevalid.h
│   │   ├── openas.h
│   │   ├── pch.c
│   │   ├── pchcpp.cpp
│   │   ├── persist.cpp
│   │   ├── persist.hpp
│   │   ├── project.h
│   │   ├── project.hpp
│   │   ├── propsht.cpp
│   │   ├── propsht.hpp
│   │   ├── protocol.reg
│   │   ├── refcount.cpp
│   │   ├── refcount.hpp
│   │   ├── reg.bat
│   │   ├── resource.h
│   │   ├── resstr.c
│   │   ├── resstr.h
│   │   ├── serial.c
│   │   ├── serial.h
│   │   ├── shlexhk.cpp
│   │   ├── shlink.cpp
│   │   ├── shlstock.h
│   │   ├── shlvalid.c
│   │   ├── shlvalid.h
│   │   ├── splat.ico
│   │   ├── stock.h
│   │   ├── unixstuff.cpp
│   │   ├── url.bat
│   │   ├── url.cpp
│   │   ├── url.def
│   │   ├── url.inc
│   │   ├── url.rc
│   │   ├── url.rcv
│   │   ├── url.reg
│   │   ├── urlexec.cpp
│   │   ├── urllc.rc
│   │   ├── urlshell.h
│   │   ├── util.c
│   │   ├── util.h
│   │   ├── valid.c
│   │   ├── valid.h
│   │   ├── vrml.ico
│   │   └── webdoc.ico
│   ├── userstub/
│   │   ├── debug.c
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── userstub.cpp
│   │   ├── userstub.rc
│   │   └── userstub.rcv
│   ├── webcheck/
│   │   ├── dialtest/
│   │   │   ├── dialtest.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── ntapi/
│   │   │   ├── gnumakefile
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── perf/
│   │   │   ├── webckdn/
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   ├── sources
│   │   │   │   ├── webck17.bat
│   │   │   │   ├── webck17.per
│   │   │   │   ├── webck17ch.per
│   │   │   │   ├── webckdn.cpp
│   │   │   │   └── webckdn.rc
│   │   │   └── dirs
│   │   ├── res/
│   │   │   ├── brfsm.bmp
│   │   │   ├── channel.ico
│   │   │   ├── desktop.ico
│   │   │   ├── dialmon.ico
│   │   │   ├── download.avi
│   │   │   ├── download.ico
│   │   │   ├── failed.ico
│   │   │   ├── gleamed.ico
│   │   │   ├── idle.bmp
│   │   │   ├── notif.ico
│   │   │   ├── off_del.ico
│   │   │   ├── pending.ico
│   │   │   ├── schedule.ico
│   │   │   ├── site.ico
│   │   │   ├── skipped.ico
│   │   │   ├── ssaver.ico
│   │   │   ├── succeed.ico
│   │   │   ├── sumchan.bmp
│   │   │   ├── trayicon.ico
│   │   │   ├── updating.ico
│   │   │   ├── webcast.bmp
│   │   │   ├── webcheck.ico
│   │   │   └── wizard.bmp
│   │   ├── resdll/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── test/
│   │   │   ├── autosub/
│   │   │   │   ├── autosub.cpp
│   │   │   │   ├── autosub.doc
│   │   │   │   ├── autosub.ini
│   │   │   │   ├── autosub.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dhcmpmrg/
│   │   │   │   ├── dhcmpmrg.cpp
│   │   │   │   ├── dhcmpmrg.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── notfcvt/
│   │   │   │   ├── makefile
│   │   │   │   ├── notfcvt.cpp
│   │   │   │   ├── notfcvt.rc
│   │   │   │   └── sources
│   │   │   ├── ripsubs/
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── ripsubs.cpp
│   │   │   │   ├── ripsubs.dsp
│   │   │   │   ├── ripsubs.dsw
│   │   │   │   ├── ripsubs.mak
│   │   │   │   ├── ripsubs.ncb
│   │   │   │   ├── ripsubs.opt
│   │   │   │   ├── ripsubs.plg
│   │   │   │   ├── ripsubs.rc
│   │   │   │   └── sources
│   │   │   ├── schedcdf/
│   │   │   │   ├── makefile
│   │   │   │   ├── schedcdf.cpp
│   │   │   │   ├── schedcdf.h
│   │   │   │   ├── schedcdf.rc
│   │   │   │   └── sources
│   │   │   ├── trackvw/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── trackvw.cpp
│   │   │   │   ├── trackvw.h
│   │   │   │   └── trackvw.rc
│   │   │   ├── upnow/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── upnow.cpp
│   │   │   │   └── upnow.rc
│   │   │   ├── debug.c
│   │   │   ├── sources
│   │   │   └── testapp.cpp
│   │   ├── admin.cpp
│   │   ├── apithk.c
│   │   ├── apithk.h
│   │   ├── apithk.inc
│   │   ├── cdfagent.cpp
│   │   ├── cdfagent.h
│   │   ├── cdlabsc.cpp
│   │   ├── cdlabsc.h
│   │   ├── cdlagent.cpp
│   │   ├── cdlagent.h
│   │   ├── debug.c
│   │   ├── delagent.cpp
│   │   ├── delagent.h
│   │   ├── dialer.cpp
│   │   ├── dialer.h
│   │   ├── dialmon.cpp
│   │   ├── dialmon.h
│   │   ├── dirs
│   │   ├── dllload.cpp
│   │   ├── downld.cpp
│   │   ├── downld.h
│   │   ├── droptrgt.cpp
│   │   ├── encodeqp.cpp
│   │   ├── factory.cpp
│   │   ├── factory.h
│   │   ├── filetime.h
│   │   ├── folder.cpp
│   │   ├── helper.cpp
│   │   ├── helper.h
│   │   ├── idle.cpp
│   │   ├── imnact.h
│   │   ├── item.cpp
│   │   ├── iwebck.cpp
│   │   ├── mailagnt.cpp
│   │   ├── notfcvt.cpp
│   │   ├── notfcvt.h
│   │   ├── offl_cpp.h
│   │   ├── offline.cpp
│   │   ├── offline.h
│   │   ├── offsync.cpp
│   │   ├── offsync.h
│   │   ├── postagnt.cpp
│   │   ├── postagnt.h
│   │   ├── private.h
│   │   ├── propshts.cpp
│   │   ├── propshts.h
│   │   ├── regstm.cpp
│   │   ├── resource.h
│   │   ├── rsrchdr.h
│   │   ├── schedui.cpp
│   │   ├── schedui.h
│   │   ├── selfreg.inx
│   │   ├── smtp.cpp
│   │   ├── smtp.h
│   │   ├── strlist.cpp
│   │   ├── strlist.h
│   │   ├── subitem.cpp
│   │   ├── subitem.h
│   │   ├── subsmgr.cpp
│   │   ├── subsmgr2.cpp
│   │   ├── subsmgrp.h
│   │   ├── throttle.cpp
│   │   ├── throttle.h
│   │   ├── trayagnt.cpp
│   │   ├── trayagnt.h
│   │   ├── trkcache.cpp
│   │   ├── trkcache.h
│   │   ├── update.cpp
│   │   ├── updateui.cpp
│   │   ├── updateui.h
│   │   ├── utils.cpp
│   │   ├── utils.h
│   │   ├── webcheck.cpp
│   │   ├── webcheck.def
│   │   ├── webcheck.rc
│   │   ├── webcheck.rcv
│   │   ├── webchklc.rc
│   │   ├── webcrawl.cpp
│   │   ├── webcrawl.h
│   │   ├── wizards.cpp
│   │   └── wizards.h
│   ├── webfldrs/
│   │   ├── ara/
│   │   │   ├── i386/
│   │   │   │   └── webfldrs.msi
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── binaries/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chs/
│   │   │   ├── i386/
│   │   │   │   └── webfldrs.msi
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cht/
│   │   │   ├── i386/
│   │   │   │   └── webfldrs.msi
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ger/
│   │   │   ├── i386/
│   │   │   │   └── webfldrs.msi
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── heb/
│   │   │   ├── i386/
│   │   │   │   └── webfldrs.msi
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── jpn/
│   │   │   ├── i386/
│   │   │   │   └── webfldrs.msi
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── kor/
│   │   │   ├── i386/
│   │   │   │   └── webfldrs.msi
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── usa/
│   │   │   ├── i386/
│   │   │   │   ├── msdaipp.sld
│   │   │   │   ├── web_folders_{5b4f8595-3310-4936-a8f1-a7a6aeec2cfe}.sld
│   │   │   │   └── webfldrs.msi
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── doit.cmd
│   │   └── sources.inc
│   ├── webvw/
│   │   ├── activedesktop/
│   │   │   ├── bullet.gif
│   │   │   ├── deskmovr.htt
│   │   │   ├── exclam.gif
│   │   │   ├── makefile
│   │   │   ├── safemode.htt
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── rc/
│   │   │   ├── folder.gif
│   │   │   └── locked.gif
│   │   ├── atlwraps.h
│   │   ├── ciadv.msc
│   │   ├── color.cpp
│   │   ├── color.h
│   │   ├── control_panel_readme.rtf
│   │   ├── debug.cpp
│   │   ├── dirs
│   │   ├── dllload.cpp
│   │   ├── dllreg.cpp
│   │   ├── dxmplay.h
│   │   ├── evtsink.cpp
│   │   ├── evtsink.h
│   │   ├── filewrap.cpp
│   │   ├── fldricon.cpp
│   │   ├── fldricon.h
│   │   ├── install.cpp
│   │   ├── priv.h
│   │   ├── resource.h
│   │   ├── selfreg.inx
│   │   ├── softbar.ini
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── thumbctl.cpp
│   │   ├── thumbctl.h
│   │   ├── thumbctl.rgs
│   │   ├── thumbwrap.cpp
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── webvw.aps
│   │   ├── webvw.cpp
│   │   ├── webvw.inc
│   │   ├── webvw.rc
│   │   ├── webvw.rcv
│   │   ├── webvw.src
│   │   ├── winres.h
│   │   ├── wvcoord.cpp
│   │   ├── wvcoord.h
│   │   ├── wvcoord.rgs
│   │   ├── wvfolder.rgs
│   │   ├── wvguids.cpp
│   │   ├── wvguids.h
│   │   └── wvmacros.h
│   ├── wizhost/
│   │   ├── banner.bmp
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── sources
│   │   ├── wizhost.cpp
│   │   └── wizhost.htm
│   ├── zaxxon/
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── bands.cpp
│   │   ├── bands.h
│   │   ├── cowsite.cpp
│   │   ├── cowsite.h
│   │   ├── debug.cpp
│   │   ├── def.bmp
│   │   ├── deskbands.h
│   │   ├── dirs
│   │   ├── dllreg.cpp
│   │   ├── guids.h
│   │   ├── hot.bmp
│   │   ├── megaman.cpp
│   │   ├── power.idl
│   │   ├── powertoy.cpp
│   │   ├── powertoy.def
│   │   ├── powertoy.inf
│   │   ├── powertoycf.cpp
│   │   ├── priv.h
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── resource.rcv
│   │   ├── sccls.h
│   │   ├── selfreg.inx
│   │   ├── sources.inc
│   │   ├── windowsshell.manifest
│   │   ├── zaxxon.cpp
│   │   ├── zaxxon.h
│   │   ├── zaxxoneditor.cpp
│   │   └── zaxxonpl.cpp
│   ├── dirs
│   ├── gnumakefile
│   ├── makefile
│   └── shellext.ini
├── iecontrols/
│   ├── framewrk/
│   │   ├── autoobj.cpp
│   │   ├── classf.cpp
│   │   ├── classf.h
│   │   ├── ctlembed.cpp
│   │   ├── ctlhelp.cpp
│   │   ├── ctlhelp.h
│   │   ├── ctlmisc.cpp
│   │   ├── ctlocx96.cpp
│   │   ├── ctlpsst.cpp
│   │   ├── ctlview.cpp
│   │   ├── ctlwrap.cpp
│   │   ├── debug.cpp
│   │   ├── dwinvers.h
│   │   ├── extobj.cpp
│   │   ├── globals.cpp
│   │   ├── internet.cpp
│   │   ├── ipserver.cpp
│   │   ├── makefile
│   │   ├── makefile.sdk
│   │   ├── proppage.cpp
│   │   ├── readme.txt
│   │   ├── sources
│   │   ├── stdenum.cpp
│   │   ├── strcoll.cpp
│   │   ├── unknown.cpp
│   │   └── util.cpp
│   ├── inc/
│   │   ├── autoobj.h
│   │   ├── base.txt
│   │   ├── ctrlobj.h
│   │   ├── datapath.h
│   │   ├── debug.h
│   │   ├── extobj.h
│   │   ├── globals.h
│   │   ├── internet.h
│   │   ├── ipserver.h
│   │   ├── localsrv.h
│   │   ├── proppage.h
│   │   ├── prsht.h
│   │   ├── stdenum.h
│   │   ├── strcoll.h
│   │   ├── tools.inc
│   │   ├── unknown.h
│   │   ├── urlhlink.h
│   │   ├── util.h
│   │   └── vc41warn.h
│   ├── licmgr/
│   │   ├── core/
│   │   │   ├── include/
│   │   │   │   ├── basecom.hxx
│   │   │   │   ├── core.hxx
│   │   │   │   ├── debug.hxx
│   │   │   │   ├── dll.hxx
│   │   │   │   ├── dllreg.hxx
│   │   │   │   ├── mime64.hxx
│   │   │   │   ├── smart.hxx
│   │   │   │   └── util.hxx
│   │   │   ├── basecom.cxx
│   │   │   ├── corepch.cxx
│   │   │   ├── dll.cxx
│   │   │   ├── dllreg.cxx
│   │   │   ├── makefile
│   │   │   ├── mime64.cxx
│   │   │   ├── sources
│   │   │   └── util.cxx
│   │   ├── mgr/
│   │   │   ├── include/
│   │   │   │   ├── factory.hxx
│   │   │   │   ├── licmgrid.hxx
│   │   │   │   ├── mgr.hxx
│   │   │   │   ├── resource.hxx
│   │   │   │   ├── version.rc
│   │   │   │   └── versstr.hxx
│   │   │   ├── array.cxx
│   │   │   ├── guids.cxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── mgr.rc
│   │   │   ├── mgrpch.cxx
│   │   │   ├── persist.cxx
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── dirs
│   │   └── licmgr.def
│   ├── daytona.inc
│   └── dirs
├── iexplore/
│   ├── vbtest/
│   │   ├── browsctl.frm
│   │   ├── browsctl.frx
│   │   ├── form1.frm
│   │   ├── form1.frx
│   │   ├── module1.bas
│   │   └── project1.vbp
│   ├── vbviewer/
│   │   ├── browsctl.frm
│   │   ├── browsctl.frx
│   │   ├── module1.bas
│   │   └── vbviewer.vbp
│   ├── access.ico
│   ├── connto.ico
│   ├── debug.c
│   ├── finding.ico
│   ├── folder_c.ico
│   ├── folder_o.ico
│   ├── gnumakefile
│   ├── iedisp.odl
│   ├── iedisp.reg
│   ├── iexplore.def
│   ├── iexplore.fmap
│   ├── iexplore.h
│   ├── iexplore.map
│   ├── iexplore.rc
│   ├── iexplore.rcv
│   ├── internet.ico
│   ├── mainloop.cpp
│   ├── makefile
│   ├── mhtml.ico
│   ├── msodw.h
│   ├── news.ico
│   ├── noicon.ico
│   ├── rc_find.ico
│   ├── rc_frame.org
│   ├── rc_gif.ico
│   ├── rc_goto.ico
│   ├── rc_html.ico
│   ├── rc_jpeg.ico
│   ├── rc_o_adv.ico
│   ├── rc_o_app.ico
│   ├── rc_u_ft.ico
│   ├── rcids.h
│   ├── receive.ico
│   ├── sources
│   ├── unixstuff.cpp
│   ├── unixstuff.h
│   ├── urlfile.ico
│   ├── vrml.ico
│   └── xmas.ico
├── inc/
│   ├── evtmon/
│   │   ├── emact.h
│   │   ├── emdyn.c
│   │   ├── emkwd.h
│   │   ├── emoci.h
│   │   ├── emocii.h
│   │   ├── emrule.h
│   │   ├── emrulini.h
│   │   ├── emruloci.h
│   │   ├── emrultk.h
│   │   ├── emutil.h
│   │   ├── genem.c
│   │   ├── mso.h
│   │   ├── msodbglg.h
│   │   ├── msoem.h
│   │   ├── msoemtyp.h
│   │   └── msolex.h
│   ├── stubs/
│   │   ├── commctrl.h
│   │   ├── commdlg.h
│   │   ├── prsht.h
│   │   ├── shellapi.h
│   │   ├── shlguid.h
│   │   ├── shlobj.h
│   │   ├── shlwapi.h
│   │   ├── winbase.h
│   │   ├── wingdi.h
│   │   ├── winspool.h
│   │   └── winuser.h
│   ├── win95/
│   │   ├── bios.h
│   │   ├── configmg.h
│   │   ├── frosting.h
│   │   ├── pbt.h
│   │   ├── pwrioctl.h
│   │   ├── vmm.h
│   │   ├── vmmreg.h
│   │   ├── vpowerd.h
│   │   ├── vwin32.h
│   │   └── wshioctl.h
│   ├── apwizhlp.h
│   ├── autosecurity.h
│   ├── backtrace.h
│   ├── bands.cpp
│   ├── bands.h
│   ├── batmeter.h
│   ├── brfcasep.h
│   ├── browseui.h
│   ├── brutil.cpp
│   ├── brutil.h
│   ├── caggunk.h
│   ├── ccstock.h
│   ├── ccstock2.h
│   ├── cfdefs.h
│   ├── chanmgrp.h
│   ├── cnctnpt.h
│   ├── cobjsafe.h
│   ├── cowsite.h
│   ├── crtfree.h
│   ├── cstrinout.h
│   ├── cwndproc.cpp
│   ├── cwndproc.h
│   ├── dbgmem.cpp
│   ├── dbgmem.h
│   ├── dbutil.cpp
│   ├── dbutil.h
│   ├── deballoc.c
│   ├── deballoc.h
│   ├── debug.h
│   ├── desktop2.h
│   ├── desktopp.h
│   ├── desktray.h
│   ├── dldecl.h
│   ├── dllload.c
│   ├── dllreghelper.h
│   ├── dobjutil.h
│   ├── doshelp.h
│   ├── dpa.h
│   ├── dpastuff.cpp
│   ├── dpastuff.h
│   ├── droptgt.cpp
│   ├── droptgt.h
│   ├── dspsprt.h
│   ├── dump.c
│   ├── dvocx.h
│   ├── enumt.h
│   ├── err.h
│   ├── expdsprt.h
│   ├── filelist.h
│   ├── filetype.h
│   ├── findhlp.h
│   ├── fldset.h
│   ├── fsmenu.cpp
│   ├── handoffl.cur
│   ├── heapaloc.h
│   ├── hwtab.h
│   ├── idhidden.h
│   ├── iethread.h
│   ├── imgprop.h
│   ├── inetsmgr.h
│   ├── inetutil.h
│   ├── inststub.h
│   ├── inststub.rc
│   ├── intlid.h
│   ├── isos.c
│   ├── krnlcmn.h
│   ├── linklistt.h
│   ├── locbstr.h
│   ├── maguids.h
│   ├── mediahlpr.h
│   ├── mediautil.h
│   ├── memt.h
│   ├── menucp.cur
│   ├── menumv.cur
│   ├── menuno.cur
│   ├── mindex.h
│   ├── mirstyls.h
│   ├── mluisupp.h
│   ├── objclsid.h
│   ├── objwindow.h
│   ├── port32.h
│   ├── powercfp.h
│   ├── profileutil.h
│   ├── profsvc.h
│   ├── propset.h
│   ├── qistub.cpp
│   ├── qistub.h
│   ├── qsort.h
│   ├── regitemp.h
│   ├── rpctimeout.h
│   ├── runonce.c
│   ├── runonce.h
│   ├── runtask.h
│   ├── sfstorage.cpp
│   ├── sfstorage.h
│   ├── sfview.h
│   ├── shalias.h
│   ├── shconv.h
│   ├── shdguid.h
│   ├── shdload.h
│   ├── shdocvw.h
│   ├── shellp.h
│   ├── sherror.h
│   ├── shguidp.h
│   ├── shmenu.cpp
│   ├── shsemip.h
│   ├── shstr.h
│   ├── shstyle.h
│   ├── shui.h
│   ├── startids.h
│   ├── stdenum.h
│   ├── stubres.h
│   ├── tb_ids.h
│   ├── tokenutil.h
│   ├── trayp.h
│   ├── uassist.cpp
│   ├── uemapp.h
│   ├── uemcdat.h
│   ├── uemedat.h
│   ├── uemevt.h
│   ├── uihostipc.h
│   ├── unimp.h
│   ├── uxthemeserver.h
│   ├── validate.h
│   ├── varutil.h
│   ├── vdate.h
│   ├── w4warn.h
│   ├── windisk.h
│   ├── wutilsp.h
│   └── xml.h
├── lcinf/
│   ├── appwiz.cpl.lc
│   ├── browselc.dll.lc
│   ├── browseui.dll.lc
│   ├── cabview.dll.lc
│   ├── cdfview.dll.lc
│   ├── comdlg32.dll.lc
│   ├── cscui.dll.lc
│   ├── dataclen.dll.lc
│   ├── desk.cpl.lc
│   ├── docprop.dll.lc
│   ├── docprop2.dll.lc
│   ├── inetcpl.cpl.lc
│   ├── inetcplc.dll.lc
│   ├── licmgr10.dll.lc
│   ├── loadwc.exe.lc
│   ├── msidntld.dll.lc
│   ├── msieftp.dll.lc
│   ├── msrating.dll.lc
│   ├── mydocs.dll.lc
│   ├── netplwiz.dll.lc
│   ├── occache.dll.lc
│   ├── plustab.dll.lc
│   ├── shdoclc.dll.lc
│   ├── shdocvw.dll.lc
│   ├── shimgvw.dll.lc
│   ├── shlwapi.dll.lc
│   ├── shscrap.dll.lc
│   ├── stobject.dll.lc
│   ├── sysdm.cpl.lc
│   ├── taskmgr.exe.lc
│   ├── timedate.cpl.lc
│   ├── url.dll.lc
│   ├── webcheck.dll.lc
│   ├── webvw.dll.lc
│   └── welcome.exe.lc
├── lib/
│   ├── badapps/
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── badapps.c
│   │   ├── dirs
│   │   ├── modules.c
│   │   ├── modules.h
│   │   ├── srcc.inc
│   │   ├── utils.c
│   │   ├── utils.h
│   │   ├── version.c
│   │   └── version.h
│   ├── generic/
│   │   ├── access.cpp
│   │   ├── access.h
│   │   ├── countedobject.cpp
│   │   ├── countedobject.h
│   │   ├── dynamicarray.cpp
│   │   ├── dynamicarray.h
│   │   ├── dynamicobject.cpp
│   │   ├── dynamicobject.h
│   │   ├── impersonation.cpp
│   │   ├── impersonation.h
│   │   ├── kernelresources.cpp
│   │   ├── kernelresources.h
│   │   ├── makefile
│   │   ├── registryresources.cpp
│   │   ├── registryresources.h
│   │   ├── singlethreadedexecution.cpp
│   │   ├── singlethreadedexecution.h
│   │   ├── sources
│   │   ├── standarddebug.cpp
│   │   ├── standarddebug.h
│   │   ├── standardheader.h
│   │   ├── statuscode.cpp
│   │   ├── statuscode.h
│   │   ├── stringconvert.cpp
│   │   ├── stringconvert.h
│   │   ├── thread.cpp
│   │   ├── thread.h
│   │   ├── tokeninformation.cpp
│   │   └── tokeninformation.h
│   ├── i386/
│   │   ├── readme.txt
│   │   ├── shell32.nt4
│   │   ├── shell32.w95
│   │   ├── shelldef.nt
│   │   ├── shelldef.w95
│   │   ├── shlwapip.ie4
│   │   └── user32p.nt4
│   ├── ieguid/
│   │   ├── ieguidp.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── inetutil/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── secutil/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── profileutil.cpp
│   │   ├── sources
│   │   └── tokenutil.cpp
│   ├── shfusion/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── cc/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── downlevel/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── native/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── delaycc.c
│   │   ├── delaycc.h
│   │   ├── dirs
│   │   └── shfusion.c
│   ├── shguid/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── shguid.c
│   │   ├── shguidp.c
│   │   └── sources
│   ├── stock/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── stock4/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── stock4sxs/
│   │   └── makefile
│   ├── stocksxs/
│   │   └── makefile
│   ├── stockthk/
│   │   ├── makefile
│   │   ├── rtlmir.cpp
│   │   └── sources
│   ├── xml/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── autosecurity.cpp
│   ├── bindctx.cpp
│   ├── caggunk.cpp
│   ├── cnctnpt.cpp
│   ├── cobjsafe.cpp
│   ├── cowsite.cpp
│   ├── crst.cpp
│   ├── cstrinout.cpp
│   ├── debug.c
│   ├── dirs
│   ├── dka.cpp
│   ├── dllreghelper.cpp
│   ├── dllver.cpp
│   ├── dobjutil.cpp
│   ├── dspsprt.cpp
│   ├── expdsprt.cpp
│   ├── gnumakefile
│   ├── htmlcln.pl
│   ├── idhidden.cpp
│   ├── ieutil.cpp
│   ├── inetutil.cpp
│   ├── infotip.cpp
│   ├── isos.cpp
│   ├── makefile.inc
│   ├── mediautil.cpp
│   ├── native.cpp
│   ├── profsvc.cpp
│   ├── propertybag.cpp
│   ├── rpctimeout.cpp
│   ├── runtask.cpp
│   ├── security.cpp
│   ├── setmodebias.cpp
│   ├── shclient.cpp
│   ├── shco.c
│   ├── shellacl.c
│   ├── shstr.cpp
│   ├── stdenum.cpp
│   ├── stock.h
│   ├── stock.inc
│   ├── typelist.cpp
│   ├── util.cpp
│   ├── valid.c
│   ├── varutil.cpp
│   ├── wnetutil.cpp
│   └── xml.cpp
├── osshell/
│   ├── accesory/
│   │   ├── access/
│   │   │   ├── access/
│   │   │   │   ├── access.c
│   │   │   │   ├── access.dlg
│   │   │   │   ├── access.h
│   │   │   │   ├── access.ico
│   │   │   │   ├── access.rc
│   │   │   │   ├── access.wri
│   │   │   │   ├── access35.hlp
│   │   │   │   ├── access35.hpj
│   │   │   │   ├── access35.rtf
│   │   │   │   ├── accessid.h
│   │   │   │   ├── dialogs.c
│   │   │   │   ├── dialogs.h
│   │   │   │   ├── init.c
│   │   │   │   ├── install.cmd
│   │   │   │   ├── install.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── menu.h
│   │   │   │   ├── reg.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── skeys.h
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── w95trace.c
│   │   │   │   └── w95trace.h
│   │   │   ├── skdll/
│   │   │   │   ├── makefile
│   │   │   │   ├── skdll.c
│   │   │   │   ├── skdll.def
│   │   │   │   ├── skdll.rc
│   │   │   │   └── sources
│   │   │   ├── skeys/
│   │   │   │   ├── dialogs.h
│   │   │   │   ├── drivers.h
│   │   │   │   ├── gide.c
│   │   │   │   ├── gide.h
│   │   │   │   ├── gidei.h
│   │   │   │   ├── initgide.c
│   │   │   │   ├── initgide.h
│   │   │   │   ├── kbd.c
│   │   │   │   ├── kbd.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mou.c
│   │   │   │   ├── mou.h
│   │   │   │   ├── sk_comm.c
│   │   │   │   ├── sk_comm.h
│   │   │   │   ├── sk_defs.h
│   │   │   │   ├── sk_dll.c
│   │   │   │   ├── sk_dll.h
│   │   │   │   ├── sk_dllif.h
│   │   │   │   ├── sk_ex.c
│   │   │   │   ├── sk_ex.h
│   │   │   │   ├── sk_login.c
│   │   │   │   ├── sk_login.h
│   │   │   │   ├── sk_reg.c
│   │   │   │   ├── sk_reg.h
│   │   │   │   ├── skeys.c
│   │   │   │   ├── skeys.rc
│   │   │   │   ├── sources
│   │   │   │   ├── tables.c
│   │   │   │   ├── tables.h
│   │   │   │   ├── vars.c
│   │   │   │   ├── vars.h
│   │   │   │   └── vars1.h
│   │   │   └── dirs
│   │   ├── calc/
│   │   │   ├── nt/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── windowsshell.manifest
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── calc.c
│   │   │   ├── calc.ico
│   │   │   ├── calc.rc
│   │   │   ├── calc.rcv
│   │   │   ├── calchelp.h
│   │   │   ├── dirs
│   │   │   ├── input.c
│   │   │   ├── input.h
│   │   │   ├── resource.h
│   │   │   ├── resrc1.h
│   │   │   ├── scicalc.h
│   │   │   ├── scicomm.c
│   │   │   ├── scidisp.c
│   │   │   ├── scidisp.h
│   │   │   ├── scifunc.c
│   │   │   ├── scikeys.c
│   │   │   ├── scimath.c
│   │   │   ├── scimath.h
│   │   │   ├── scimenu.c
│   │   │   ├── scioper.c
│   │   │   ├── sciproc.c
│   │   │   ├── sciset.c
│   │   │   ├── scistat.c
│   │   │   ├── unifunc.c
│   │   │   ├── unifunc.h
│   │   │   ├── wassert.c
│   │   │   └── wassert.h
│   │   ├── calendar/
│   │   │   ├── alarmbel.bmp
│   │   │   ├── cal.c
│   │   │   ├── cal.h
│   │   │   ├── cal.ico
│   │   │   ├── cal2.c
│   │   │   ├── calalarm.c
│   │   │   ├── calcmd.c
│   │   │   ├── calcmd2.c
│   │   │   ├── calcolor.c
│   │   │   ├── caldata.c
│   │   │   ├── caldata2.c
│   │   │   ├── calday.c
│   │   │   ├── calday2.c
│   │   │   ├── caldos.c
│   │   │   ├── calendar.c
│   │   │   ├── calendar.dlg
│   │   │   ├── calendar.hlp
│   │   │   ├── calfile.c
│   │   │   ├── calfile2.c
│   │   │   ├── calinit.c
│   │   │   ├── calmark.c
│   │   │   ├── calmon2.c
│   │   │   ├── calmonth.c
│   │   │   ├── calprint.c
│   │   │   ├── calrc.rc
│   │   │   ├── calrem.c
│   │   │   ├── calspecl.c
│   │   │   ├── caltdd.c
│   │   │   ├── caltqr.c
│   │   │   ├── cdlgopen.c
│   │   │   ├── declare.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── clipbook/
│   │   │   ├── clipview/
│   │   │   │   ├── messages/
│   │   │   │   │   └── usa/
│   │   │   │   │       ├── clipbook.rc
│   │   │   │   │       └── dialogs.dlg
│   │   │   │   ├── $errors.tmp
│   │   │   │   ├── arrdn.bmp
│   │   │   │   ├── arrdnd.bmp
│   │   │   │   ├── arrup.bmp
│   │   │   │   ├── arrupd.bmp
│   │   │   │   ├── auditchk.c
│   │   │   │   ├── auditchk.h
│   │   │   │   ├── buttons.bmp
│   │   │   │   ├── callback.c
│   │   │   │   ├── callback.h
│   │   │   │   ├── clipbk.ico
│   │   │   │   ├── clipbook.cur
│   │   │   │   ├── clipbook.def
│   │   │   │   ├── clipbook.dlg
│   │   │   │   ├── clipbook.h
│   │   │   │   ├── clipbook.rc
│   │   │   │   ├── clipbook.rcv
│   │   │   │   ├── clipbook.res
│   │   │   │   ├── clipbrd.c
│   │   │   │   ├── clipbrd.cur
│   │   │   │   ├── clipbrd.h
│   │   │   │   ├── clipbrd.ico
│   │   │   │   ├── clipdsp.c
│   │   │   │   ├── clipdsp.h
│   │   │   │   ├── clpbkdlg.h
│   │   │   │   ├── clpbkrc.h
│   │   │   │   ├── cvcomman.c
│   │   │   │   ├── cvcomman.h
│   │   │   │   ├── cvinit.c
│   │   │   │   ├── cvinit.h
│   │   │   │   ├── cvutil.c
│   │   │   │   ├── cvutil.h
│   │   │   │   ├── dde.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── demo.txt
│   │   │   │   ├── design.txt
│   │   │   │   ├── dialogs.c
│   │   │   │   ├── dialogs.dlg
│   │   │   │   ├── dialogs.h
│   │   │   │   ├── dumpsd.c
│   │   │   │   ├── helpids.h
│   │   │   │   ├── initmenu.c
│   │   │   │   ├── initmenu.h
│   │   │   │   ├── ismember.c
│   │   │   │   ├── ismember.h
│   │   │   │   ├── lock.bmp
│   │   │   │   ├── locked.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── ndde.c
│   │   │   │   ├── scrpbk.ico
│   │   │   │   ├── scrpbk2.cur
│   │   │   │   ├── scrpbk2.ico
│   │   │   │   ├── shared.ico
│   │   │   │   ├── shares.c
│   │   │   │   ├── shares.h
│   │   │   │   ├── sources
│   │   │   │   ├── status.bmp
│   │   │   │   ├── strtok.c
│   │   │   │   ├── strtok.h
│   │   │   │   ├── vclpbrd.c
│   │   │   │   └── vclpbrd.h
│   │   │   ├── common/
│   │   │   │   ├── clipfile.c
│   │   │   │   ├── clipfile.h
│   │   │   │   ├── common.h
│   │   │   │   ├── debugout.c
│   │   │   │   ├── debugout.h
│   │   │   │   ├── dib.c
│   │   │   │   ├── dib.h
│   │   │   │   ├── makefile
│   │   │   │   ├── render.c
│   │   │   │   ├── render.h
│   │   │   │   ├── security.c
│   │   │   │   ├── security.h
│   │   │   │   ├── sources
│   │   │   │   └── version.h
│   │   │   ├── datasrv/
│   │   │   │   ├── callback.c
│   │   │   │   ├── callback.h
│   │   │   │   ├── clipfile.c
│   │   │   │   ├── clipshr.h
│   │   │   │   ├── clipsrv.c
│   │   │   │   ├── clipsrv.def
│   │   │   │   ├── clipsrv.h
│   │   │   │   ├── clipsrv.ico
│   │   │   │   ├── clipsrv.rc
│   │   │   │   ├── clipsrv.rcv
│   │   │   │   ├── ddeutil.c
│   │   │   │   ├── ddeutil.h
│   │   │   │   ├── dib.c
│   │   │   │   ├── dib.h
│   │   │   │   ├── islocal.c
│   │   │   │   ├── islocal.h
│   │   │   │   ├── makefile
│   │   │   │   ├── shares.c
│   │   │   │   ├── sources
│   │   │   │   └── wnet.c
│   │   │   └── dirs
│   │   ├── clipbrd/
│   │   │   ├── clipbrd.c
│   │   │   ├── clipbrd.def
│   │   │   ├── clipbrd.h
│   │   │   ├── clipbrd.hlp
│   │   │   ├── clipbrd.ico
│   │   │   ├── clipbrd.rc
│   │   │   ├── clipfile.c
│   │   │   ├── clipinit.c
│   │   │   ├── dib.c
│   │   │   ├── dib.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── wndproc.c
│   │   ├── clock/
│   │   │   ├── clock.c
│   │   │   ├── clock.dlg
│   │   │   ├── clock.h
│   │   │   ├── clock.ico
│   │   │   ├── clockres.rc
│   │   │   ├── font.dlg
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── common/
│   │   │   ├── common.h
│   │   │   ├── date.h
│   │   │   ├── datein.c
│   │   │   ├── dateinit.c
│   │   │   ├── datelini.c
│   │   │   ├── dateout.c
│   │   │   ├── dateoutl.c
│   │   │   ├── ll.c
│   │   │   ├── ll.h
│   │   │   ├── makefile
│   │   │   ├── message.c
│   │   │   └── sources
│   │   ├── eudcedit/
│   │   │   ├── res/
│   │   │   │   ├── bitmap1.bmp
│   │   │   │   ├── bitmap2.bmp
│   │   │   │   ├── bitmap3.bmp
│   │   │   │   ├── bmp00001.bmp
│   │   │   │   ├── brush.cur
│   │   │   │   ├── closebmp.bmp
│   │   │   │   ├── compus.cur
│   │   │   │   ├── cross.cur
│   │   │   │   ├── cursor1.cur
│   │   │   │   ├── cursor2.cur
│   │   │   │   ├── eudc.ico
│   │   │   │   ├── eudc.rc2
│   │   │   │   ├── eudcdoc.ico
│   │   │   │   ├── fliphor.ico
│   │   │   │   ├── flipver.ico
│   │   │   │   ├── gaijiedt.ico
│   │   │   │   ├── ico00001.ico
│   │   │   │   ├── icon1.ico
│   │   │   │   ├── icon2.bmp
│   │   │   │   ├── icon2.ico
│   │   │   │   ├── pencil.cur
│   │   │   │   ├── rotate18.ico
│   │   │   │   ├── rotate27.ico
│   │   │   │   ├── rotate90.ico
│   │   │   │   ├── tdpencil.bmp
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── toolbar1.bmp
│   │   │   │   └── wifefont.bmp
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── assocdlg.cpp
│   │   │   ├── assocdlg.h
│   │   │   ├── blinkdlg.cpp
│   │   │   ├── blinkdlg.h
│   │   │   ├── bmpope.cpp
│   │   │   ├── code.cpp
│   │   │   ├── common.h
│   │   │   ├── create.cpp
│   │   │   ├── dataif.cpp
│   │   │   ├── dirs
│   │   │   ├── editwnd.cpp
│   │   │   ├── editwnd.h
│   │   │   ├── eten.cpp
│   │   │   ├── eten.h
│   │   │   ├── eudcdlg.cpp
│   │   │   ├── eudcdlg.h
│   │   │   ├── eudcedit.cpp
│   │   │   ├── eudcedit.h
│   │   │   ├── eudcedit.manifest
│   │   │   ├── eudcedit.rc
│   │   │   ├── eudcid.h
│   │   │   ├── eudclist.cpp
│   │   │   ├── eudclist.h
│   │   │   ├── eudcrang.cpp
│   │   │   ├── extfunc.h
│   │   │   ├── fitconic.cpp
│   │   │   ├── gagedlg.cpp
│   │   │   ├── gagedlg.h
│   │   │   ├── guidebar.cpp
│   │   │   ├── guidebar.h
│   │   │   ├── imeblink.c
│   │   │   ├── imeblink.h
│   │   │   ├── imelist.c
│   │   │   ├── imelist.h
│   │   │   ├── import.cpp
│   │   │   ├── imprtdlg.cpp
│   │   │   ├── imprtdlg.h
│   │   │   ├── mainfrm.cpp
│   │   │   ├── mainfrm.h
│   │   │   ├── makepoly.cpp
│   │   │   ├── memop.h
│   │   │   ├── refrdlg.cpp
│   │   │   ├── refrdlg.h
│   │   │   ├── refrlist.cpp
│   │   │   ├── refrlist.h
│   │   │   ├── refrwnd.cpp
│   │   │   ├── refrwnd.h
│   │   │   ├── registry.cpp
│   │   │   ├── registry.h
│   │   │   ├── resource.h
│   │   │   ├── rotatdlg.cpp
│   │   │   ├── rotatdlg.h
│   │   │   ├── smooth.cpp
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── ttffile.cpp
│   │   │   ├── ttfstruc.h
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── vdata.cpp
│   │   │   ├── vdata.h
│   │   │   ├── w31jbmp.cpp
│   │   │   ├── w31jeudc.cpp
│   │   │   └── w31jeudc.h
│   │   ├── hypertrm/
│   │   │   ├── bin/
│   │   │   │   ├── hilgbbs.ht
│   │   │   │   └── msbbs.ht
│   │   │   ├── cnctstd/
│   │   │   │   ├── cnctdrv.hh
│   │   │   │   ├── cnctdrvs.c
│   │   │   │   ├── cncts.c
│   │   │   │   ├── cnctstd.def
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.t
│   │   │   │   └── sources
│   │   │   ├── cncttapi/
│   │   │   │   ├── cnctdrv.hh
│   │   │   │   ├── cncttapi.c
│   │   │   │   ├── cncttapi.def
│   │   │   │   ├── cncttapi.h
│   │   │   │   ├── cncttapi.hh
│   │   │   │   ├── cncttapi.rc
│   │   │   │   ├── cnfrmdlg.c
│   │   │   │   ├── dialdlg.c
│   │   │   │   ├── enum.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.t
│   │   │   │   ├── pcmcia.c
│   │   │   │   ├── phonedlg.c
│   │   │   │   ├── sources
│   │   │   │   └── tapidlgs.c
│   │   │   ├── comstd/
│   │   │   │   ├── comstd.c
│   │   │   │   ├── comstd.def
│   │   │   │   ├── comstd.hh
│   │   │   │   ├── comstd.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.t
│   │   │   │   ├── rc_id.h
│   │   │   │   └── sources
│   │   │   ├── comwsock/
│   │   │   │   ├── comnvt.c
│   │   │   │   ├── comwsock.c
│   │   │   │   ├── comwsock.hh
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── emu/
│   │   │   │   ├── ansi.c
│   │   │   │   ├── ansi.hh
│   │   │   │   ├── ansiinit.c
│   │   │   │   ├── autoinit.c
│   │   │   │   ├── csb.h
│   │   │   │   ├── emu.c
│   │   │   │   ├── emu.h
│   │   │   │   ├── emu.hh
│   │   │   │   ├── emu_ansi.c
│   │   │   │   ├── emu_load.c
│   │   │   │   ├── emu_scr.c
│   │   │   │   ├── emu_std.c
│   │   │   │   ├── emudec.hh
│   │   │   │   ├── emudisp.c
│   │   │   │   ├── emudlgs.c
│   │   │   │   ├── emudlgs.h
│   │   │   │   ├── emudlgs.rc
│   │   │   │   ├── emudll.c
│   │   │   │   ├── emudll.def
│   │   │   │   ├── emuhdl.c
│   │   │   │   ├── emuid.h
│   │   │   │   ├── emustate.c
│   │   │   │   ├── keydef.h
│   │   │   │   ├── keytbls.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.t
│   │   │   │   ├── minitel.c
│   │   │   │   ├── minitel.hh
│   │   │   │   ├── minitelf.c
│   │   │   │   ├── sources
│   │   │   │   ├── trm.c
│   │   │   │   ├── vid.h
│   │   │   │   ├── vid.hh
│   │   │   │   ├── vid2.c
│   │   │   │   ├── vidstate.c
│   │   │   │   ├── viewdata.c
│   │   │   │   ├── viewdata.hh
│   │   │   │   ├── viewdini.c
│   │   │   │   ├── vt100.c
│   │   │   │   ├── vt100.hh
│   │   │   │   ├── vt100ini.c
│   │   │   │   ├── vt220.c
│   │   │   │   ├── vt220ini.c
│   │   │   │   ├── vt52.c
│   │   │   │   ├── vt52.hh
│   │   │   │   ├── vt52init.c
│   │   │   │   ├── vt_chars.c
│   │   │   │   ├── vt_print.c
│   │   │   │   ├── vt_xtra.c
│   │   │   │   └── vtemu.hh
│   │   │   ├── ext/
│   │   │   │   ├── defclsf.c
│   │   │   │   ├── fspage.c
│   │   │   │   ├── hticons.def
│   │   │   │   ├── hticons.rc
│   │   │   │   ├── iconext.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.t
│   │   │   │   ├── pageext.c
│   │   │   │   ├── pageext.hh
│   │   │   │   └── sources
│   │   │   ├── ext2/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── help/
│   │   │   │   ├── cshelp.bmp
│   │   │   │   ├── hyper_pr.rtf
│   │   │   │   ├── hypertrm.cnt
│   │   │   │   ├── hypertrm.fts
│   │   │   │   ├── hypertrm.gid
│   │   │   │   ├── hypertrm.hlp
│   │   │   │   ├── hypertrm.hpj
│   │   │   │   └── hypertrm.rtf
│   │   │   ├── htrn_jis/
│   │   │   │   ├── htrn_jis.c
│   │   │   │   ├── htrn_jis.def
│   │   │   │   ├── htrn_jis.h
│   │   │   │   ├── htrn_jis.hh
│   │   │   │   ├── htrn_jis.manifest
│   │   │   │   ├── htrn_jis.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── makefile.t
│   │   │   │   └── sources
│   │   │   ├── tdll/
│   │   │   │   ├── aboutdlg.c
│   │   │   │   ├── asciidlg.c
│   │   │   │   ├── assert.c
│   │   │   │   ├── assert.h
│   │   │   │   ├── autosave.c
│   │   │   │   ├── backscrl.c
│   │   │   │   ├── backscrl.h
│   │   │   │   ├── backscrl.hh
│   │   │   │   ├── banner.c
│   │   │   │   ├── banner.h
│   │   │   │   ├── bv_text.c
│   │   │   │   ├── bv_text.h
│   │   │   │   ├── bv_text.hh
│   │   │   │   ├── capture.c
│   │   │   │   ├── capture.h
│   │   │   │   ├── capture.hh
│   │   │   │   ├── chars.h
│   │   │   │   ├── clipbrd.c
│   │   │   │   ├── cloop.c
│   │   │   │   ├── cloop.h
│   │   │   │   ├── cloop.hh
│   │   │   │   ├── cloopctl.c
│   │   │   │   ├── cloopout.c
│   │   │   │   ├── cloopset.c
│   │   │   │   ├── cnct.h
│   │   │   │   ├── cnct.hh
│   │   │   │   ├── cncthdl.c
│   │   │   │   ├── cnctstub.c
│   │   │   │   ├── com.c
│   │   │   │   ├── com.h
│   │   │   │   ├── com.hh
│   │   │   │   ├── comdef.c
│   │   │   │   ├── comdev.c
│   │   │   │   ├── comdev.h
│   │   │   │   ├── comsend.c
│   │   │   │   ├── cpf_dlg.c
│   │   │   │   ├── dodialog.c
│   │   │   │   ├── engnthrd.c
│   │   │   │   ├── errorbox.c
│   │   │   │   ├── errorbox.h
│   │   │   │   ├── features.h
│   │   │   │   ├── file_io.c
│   │   │   │   ├── file_io.h
│   │   │   │   ├── file_msc.c
│   │   │   │   ├── file_msc.h
│   │   │   │   ├── file_msc.hh
│   │   │   │   ├── fontdlg.c
│   │   │   │   ├── frameprc.c
│   │   │   │   ├── fusionsources.inc
│   │   │   │   ├── genrcdlg.c
│   │   │   │   ├── getchar.c
│   │   │   │   ├── globals.c
│   │   │   │   ├── globals.h
│   │   │   │   ├── hlptable.c
│   │   │   │   ├── hlptable.h
│   │   │   │   ├── htchar.h
│   │   │   │   ├── hypertrm.def
│   │   │   │   ├── hypertrm.manifest
│   │   │   │   ├── key_dlg.c
│   │   │   │   ├── key_sdlg.c
│   │   │   │   ├── keyedit.c
│   │   │   │   ├── keyextrn.cpp
│   │   │   │   ├── keymacro.cpp
│   │   │   │   ├── keymacro.h
│   │   │   │   ├── keymlist.cpp
│   │   │   │   ├── keymlist.h
│   │   │   │   ├── keyutil.c
│   │   │   │   ├── keyutil.h
│   │   │   │   ├── load_res.c
│   │   │   │   ├── load_res.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── makefile.t
│   │   │   │   ├── mc.c
│   │   │   │   ├── mc.h
│   │   │   │   ├── misc.c
│   │   │   │   ├── misc.h
│   │   │   │   ├── nagdlg.c
│   │   │   │   ├── nagdlg.h
│   │   │   │   ├── new_cnct.c
│   │   │   │   ├── open_msc.c
│   │   │   │   ├── open_msc.h
│   │   │   │   ├── pre_dlg.c
│   │   │   │   ├── print.c
│   │   │   │   ├── print.h
│   │   │   │   ├── print.hh
│   │   │   │   ├── printdc.c
│   │   │   │   ├── printhdl.c
│   │   │   │   ├── printset.c
│   │   │   │   ├── printset.h
│   │   │   │   ├── printset.hh
│   │   │   │   ├── prnecho.c
│   │   │   │   ├── property.c
│   │   │   │   ├── property.h
│   │   │   │   ├── property.hh
│   │   │   │   ├── propgnrl.c
│   │   │   │   ├── propterm.c
│   │   │   │   ├── recv_dlg.c
│   │   │   │   ├── registry.c
│   │   │   │   ├── registry.h
│   │   │   │   ├── send_dlg.c
│   │   │   │   ├── serialno.c
│   │   │   │   ├── serialno.h
│   │   │   │   ├── sess_ids.h
│   │   │   │   ├── sessfile.c
│   │   │   │   ├── sesshdl.c
│   │   │   │   ├── session.h
│   │   │   │   ├── session.hh
│   │   │   │   ├── sessmenu.c
│   │   │   │   ├── sessproc.c
│   │   │   │   ├── sessutil.c
│   │   │   │   ├── sf.c
│   │   │   │   ├── sf.h
│   │   │   │   ├── sf_data.c
│   │   │   │   ├── sf_data.h
│   │   │   │   ├── sidebar.c
│   │   │   │   ├── sources
│   │   │   │   ├── statusbr.c
│   │   │   │   ├── statusbr.h
│   │   │   │   ├── stdtyp.h
│   │   │   │   ├── tchar.c
│   │   │   │   ├── tdll.c
│   │   │   │   ├── tdll.def
│   │   │   │   ├── tdll.h
│   │   │   │   ├── telnetck.c
│   │   │   │   ├── telnetck.h
│   │   │   │   ├── term.h
│   │   │   │   ├── term.hh
│   │   │   │   ├── term.rc
│   │   │   │   ├── termcpy.c
│   │   │   │   ├── termcur.c
│   │   │   │   ├── termhdl.c
│   │   │   │   ├── termmos.c
│   │   │   │   ├── termpnt.c
│   │   │   │   ├── termproc.c
│   │   │   │   ├── termupd.c
│   │   │   │   ├── termutil.c
│   │   │   │   ├── timers.c
│   │   │   │   ├── timers.h
│   │   │   │   ├── toolbar.c
│   │   │   │   ├── translat.c
│   │   │   │   ├── translat.h
│   │   │   │   ├── translat.hh
│   │   │   │   ├── update.c
│   │   │   │   ├── update.h
│   │   │   │   ├── update.hh
│   │   │   │   ├── upgrddlg.c
│   │   │   │   ├── upgrddlg.h
│   │   │   │   ├── vu_meter.c
│   │   │   │   ├── vu_meter.h
│   │   │   │   ├── vu_meter.hh
│   │   │   │   ├── xfdspdlg.c
│   │   │   │   ├── xfdspdlg.h
│   │   │   │   ├── xfdspdlg.hh
│   │   │   │   ├── xfer_msc.c
│   │   │   │   ├── xfer_msc.h
│   │   │   │   └── xfer_msc.hh
│   │   │   ├── term/
│   │   │   │   ├── act_dial.bmp
│   │   │   │   ├── act_hup.bmp
│   │   │   │   ├── act_recv.bmp
│   │   │   │   ├── act_send.bmp
│   │   │   │   ├── att.ico
│   │   │   │   ├── banner.bmp
│   │   │   │   ├── banner1.bmp
│   │   │   │   ├── bix.ico
│   │   │   │   ├── buttons.bmp
│   │   │   │   ├── circle.bmp
│   │   │   │   ├── cis.ico
│   │   │   │   ├── compuser.ico
│   │   │   │   ├── delphi.ico
│   │   │   │   ├── dialogs.rc
│   │   │   │   ├── dowjones.ico
│   │   │   │   ├── file_new.bmp
│   │   │   │   ├── fileopen.bmp
│   │   │   │   ├── gen01.ico
│   │   │   │   ├── gen02.ico
│   │   │   │   ├── gen03.ico
│   │   │   │   ├── gen04.ico
│   │   │   │   ├── gen05.ico
│   │   │   │   ├── gen06.ico
│   │   │   │   ├── gen07.ico
│   │   │   │   ├── gen08.ico
│   │   │   │   ├── gen09.ico
│   │   │   │   ├── gen10.ico
│   │   │   │   ├── genie.ico
│   │   │   │   ├── genie6.ico
│   │   │   │   ├── globe.avi
│   │   │   │   ├── help.bmp
│   │   │   │   ├── htntupgd.rtf
│   │   │   │   ├── htpe3bnr.bmp
│   │   │   │   ├── htpebnr.bmp
│   │   │   │   ├── htperead.doc
│   │   │   │   ├── htperead.htm
│   │   │   │   ├── htperead.txt
│   │   │   │   ├── htpeupgd.rtf
│   │   │   │   ├── hyperterminal.ico
│   │   │   │   ├── hypertrm.c
│   │   │   │   ├── image1.gif
│   │   │   │   ├── intel.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── makefile.t
│   │   │   │   ├── mci.ico
│   │   │   │   ├── minus.bmp
│   │   │   │   ├── modem2.ico
│   │   │   │   ├── newcon.ico
│   │   │   │   ├── news.ico
│   │   │   │   ├── online.rc
│   │   │   │   ├── orderfrm.doc
│   │   │   │   ├── orderfrm.htm
│   │   │   │   ├── orderfrm.txt
│   │   │   │   ├── plus.bmp
│   │   │   │   ├── res.h
│   │   │   │   ├── s_att.ico
│   │   │   │   ├── s_compu.ico
│   │   │   │   ├── s_delphi.ico
│   │   │   │   ├── s_dowj.ico
│   │   │   │   ├── s_gen01.ico
│   │   │   │   ├── s_gen02.ico
│   │   │   │   ├── s_gen03.ico
│   │   │   │   ├── s_gen04.ico
│   │   │   │   ├── s_gen05.ico
│   │   │   │   ├── s_gen06.ico
│   │   │   │   ├── s_gen07.ico
│   │   │   │   ├── s_gen08.ico
│   │   │   │   ├── s_gen09.ico
│   │   │   │   ├── s_gen10.ico
│   │   │   │   ├── s_genie.ico
│   │   │   │   ├── s_mci.ico
│   │   │   │   ├── s_newcon.ico
│   │   │   │   ├── sbuttons.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── star.bmp
│   │   │   │   ├── tables.rc
│   │   │   │   ├── term.c
│   │   │   │   ├── term.ico
│   │   │   │   ├── term.rc
│   │   │   │   ├── test.rc
│   │   │   │   ├── ver_dll.rc
│   │   │   │   ├── ver_exe.rc
│   │   │   │   ├── ver_ico.rc
│   │   │   │   ├── ver_jis.rc
│   │   │   │   ├── verdll.rc
│   │   │   │   ├── verexe.rc
│   │   │   │   ├── verico.rc
│   │   │   │   ├── verjis.rc
│   │   │   │   ├── version.h
│   │   │   │   └── xfer_dlg.h
│   │   │   ├── xfer/
│   │   │   │   ├── cmprs.h
│   │   │   │   ├── cmprs.hh
│   │   │   │   ├── cmprs0.c
│   │   │   │   ├── cmprs1.c
│   │   │   │   ├── cmprs2.c
│   │   │   │   ├── foo.c
│   │   │   │   ├── foo.h
│   │   │   │   ├── hpr.c
│   │   │   │   ├── hpr.h
│   │   │   │   ├── hpr.hh
│   │   │   │   ├── hpr_rcv0.c
│   │   │   │   ├── hpr_rcv1.c
│   │   │   │   ├── hpr_res.c
│   │   │   │   ├── hpr_sd.c
│   │   │   │   ├── hpr_sd.hh
│   │   │   │   ├── hpr_snd0.c
│   │   │   │   ├── hpr_snd1.c
│   │   │   │   ├── itime.c
│   │   │   │   ├── itime.h
│   │   │   │   ├── krm.c
│   │   │   │   ├── krm.h
│   │   │   │   ├── krm.hh
│   │   │   │   ├── krm_rcv.c
│   │   │   │   ├── krm_res.c
│   │   │   │   ├── krm_snd.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.t
│   │   │   │   ├── mdmx.c
│   │   │   │   ├── mdmx.h
│   │   │   │   ├── mdmx.hh
│   │   │   │   ├── mdmx_crc.c
│   │   │   │   ├── mdmx_rcv.c
│   │   │   │   ├── mdmx_res.c
│   │   │   │   ├── mdmx_sd.c
│   │   │   │   ├── mdmx_snd.c
│   │   │   │   ├── sources
│   │   │   │   ├── x_entry.c
│   │   │   │   ├── x_hp_dlg.c
│   │   │   │   ├── x_kr_dlg.c
│   │   │   │   ├── x_params.c
│   │   │   │   ├── x_xy_dlg.c
│   │   │   │   ├── x_zm_dlg.c
│   │   │   │   ├── xfer.h
│   │   │   │   ├── xfer.hh
│   │   │   │   ├── xfer_tsc.h
│   │   │   │   ├── xferdll.c
│   │   │   │   ├── xferdll.def
│   │   │   │   ├── xfr_dsp.c
│   │   │   │   ├── xfr_dsp.h
│   │   │   │   ├── xfr_srvc.c
│   │   │   │   ├── xfr_srvc.h
│   │   │   │   ├── xfr_todo.c
│   │   │   │   ├── xfr_todo.h
│   │   │   │   ├── zmdm.c
│   │   │   │   ├── zmdm_rcv.c
│   │   │   │   ├── zmdm_snd.c
│   │   │   │   ├── zmodem.h
│   │   │   │   └── zmodem.hh
│   │   │   ├── common.mak
│   │   │   ├── common.mki
│   │   │   ├── dirs
│   │   │   ├── htnotes.txt
│   │   │   ├── makefile.hil
│   │   │   ├── options.lnt
│   │   │   └── term.reg
│   │   ├── mspaint/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── hlp/
│   │   │   │   ├── afxcore.rtf
│   │   │   │   ├── afxprint.rtf
│   │   │   │   ├── appexit.bmp
│   │   │   │   ├── bullet.bmp
│   │   │   │   ├── curarw2.bmp
│   │   │   │   ├── curarw4.bmp
│   │   │   │   ├── curhelp.bmp
│   │   │   │   ├── editcopy.bmp
│   │   │   │   ├── editcut.bmp
│   │   │   │   ├── editpast.bmp
│   │   │   │   ├── editundo.bmp
│   │   │   │   ├── filenew.bmp
│   │   │   │   ├── fileopen.bmp
│   │   │   │   ├── fileprnt.bmp
│   │   │   │   ├── filesave.bmp
│   │   │   │   ├── hlpsbar.bmp
│   │   │   │   ├── hlptbar.bmp
│   │   │   │   ├── scmax.bmp
│   │   │   │   ├── scmenu.bmp
│   │   │   │   └── scmin.bmp
│   │   │   ├── ofn/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ofn_ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── res/
│   │   │   │   ├── bitmaps/
│   │   │   │   │   ├── additemd.bmp
│   │   │   │   │   ├── additemu.bmp
│   │   │   │   │   ├── additemx.bmp
│   │   │   │   │   ├── airopt.bmp
│   │   │   │   │   ├── bitmap1.bmp
│   │   │   │   │   ├── compwell.bmp
│   │   │   │   │   ├── ellipse1.bmp
│   │   │   │   │   ├── ellipse2.bmp
│   │   │   │   │   ├── ellipse3.bmp
│   │   │   │   │   ├── ellipse4.bmp
│   │   │   │   │   ├── ellipse5.bmp
│   │   │   │   │   ├── ellipse6.bmp
│   │   │   │   │   ├── ellipse7.bmp
│   │   │   │   │   ├── ellipse8.bmp
│   │   │   │   │   ├── font_prn.bmp
│   │   │   │   │   ├── font_psotf.bmp
│   │   │   │   │   ├── font_tt.bmp
│   │   │   │   │   ├── font_ttotf.bmp
│   │   │   │   │   ├── font_type1.bmp
│   │   │   │   │   ├── handle.bmp
│   │   │   │   │   ├── handle2.bmp
│   │   │   │   │   ├── hotspotd.bmp
│   │   │   │   │   ├── hotspotu.bmp
│   │   │   │   │   ├── hotspotx.bmp
│   │   │   │   │   ├── imgtools.bmp
│   │   │   │   │   ├── maintool.bmp
│   │   │   │   │   ├── minifwnd.bmp
│   │   │   │   │   ├── sborigin.bmp
│   │   │   │   │   ├── sbsize.bmp
│   │   │   │   │   ├── selopt.bmp
│   │   │   │   │   ├── text_tba.bmp
│   │   │   │   │   ├── text_tbv.bmp
│   │   │   │   │   └── zoomopt.bmp
│   │   │   │   ├── cursors/
│   │   │   │   │   ├── air.cur
│   │   │   │   │   ├── brush.cur
│   │   │   │   │   ├── bullseye.cur
│   │   │   │   │   ├── cross.cur
│   │   │   │   │   ├── dragtool.cur
│   │   │   │   │   ├── fill.cur
│   │   │   │   │   ├── help.cur
│   │   │   │   │   ├── hibeam.cur
│   │   │   │   │   ├── hsplit.cur
│   │   │   │   │   ├── move.cur
│   │   │   │   │   ├── pencil.cur
│   │   │   │   │   ├── pickup.cur
│   │   │   │   │   ├── sizenesw.cur
│   │   │   │   │   ├── sizens.cur
│   │   │   │   │   ├── sizenwse.cur
│   │   │   │   │   ├── sizewe.cur
│   │   │   │   │   └── zoom.cur
│   │   │   │   ├── icons/
│   │   │   │   │   ├── apaint.ico
│   │   │   │   │   ├── bitimage.ico
│   │   │   │   │   ├── dpaint.ico
│   │   │   │   │   ├── newpaint.ico
│   │   │   │   │   ├── skewhorz.ico
│   │   │   │   │   ├── skewvert.ico
│   │   │   │   │   ├── stchhorz.ico
│   │   │   │   │   └── stchvert.ico
│   │   │   │   └── pbrush.rc2
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── bar.cpp
│   │   │   ├── bar.h
│   │   │   ├── bmobject.cpp
│   │   │   ├── bmobject.h
│   │   │   ├── bmpstrm.cpp
│   │   │   ├── bmpstrm.h
│   │   │   ├── cmpmsg.cpp
│   │   │   ├── cmpmsg.h
│   │   │   ├── colorsrc.cpp
│   │   │   ├── colorsrc.h
│   │   │   ├── debugres.h
│   │   │   ├── dirs
│   │   │   ├── docking.cpp
│   │   │   ├── docking.h
│   │   │   ├── ferr.h
│   │   │   ├── filtapi.h
│   │   │   ├── fixhelp.cpp
│   │   │   ├── fixhelp.h
│   │   │   ├── global.cpp
│   │   │   ├── global.h
│   │   │   ├── hlpcntxt.h
│   │   │   ├── image.h
│   │   │   ├── image.lib
│   │   │   ├── imageatt.cpp
│   │   │   ├── imageatt.h
│   │   │   ├── imaging.cpp
│   │   │   ├── imaging.h
│   │   │   ├── imgbrush.cpp
│   │   │   ├── imgbrush.h
│   │   │   ├── imgcolor.cpp
│   │   │   ├── imgcolor.h
│   │   │   ├── imgcpyps.cpp
│   │   │   ├── imgdlgs.cpp
│   │   │   ├── imgdlgs.h
│   │   │   ├── imgfile.cpp
│   │   │   ├── imgfile.h
│   │   │   ├── imgsuprt.cpp
│   │   │   ├── imgsuprt.h
│   │   │   ├── imgtools.cpp
│   │   │   ├── imgtools.h
│   │   │   ├── imgwell.cpp
│   │   │   ├── imgwell.h
│   │   │   ├── imgwnd.cpp
│   │   │   ├── imgwnd.h
│   │   │   ├── interlac.cpp
│   │   │   ├── interlac.h
│   │   │   ├── ipframe.cpp
│   │   │   ├── ipframe.h
│   │   │   ├── loadimag.cpp
│   │   │   ├── loadimag.h
│   │   │   ├── mapi.h
│   │   │   ├── memtrace.h
│   │   │   ├── minifwnd.cpp
│   │   │   ├── minifwnd.h
│   │   │   ├── msffdefs.h
│   │   │   ├── mspaint.dsp
│   │   │   ├── mspaint.dsw
│   │   │   ├── mspaint.rc
│   │   │   ├── ofn.cpp
│   │   │   ├── ofn.h
│   │   │   ├── pbrusdoc.cpp
│   │   │   ├── pbrusdoc.h
│   │   │   ├── pbrusfrm.cpp
│   │   │   ├── pbrusfrm.h
│   │   │   ├── pbrush.cpp
│   │   │   ├── pbrush.h
│   │   │   ├── pbrusvw.cpp
│   │   │   ├── pbrusvw.h
│   │   │   ├── pcximage.cpp
│   │   │   ├── pgsetup.cpp
│   │   │   ├── pgsetup.h
│   │   │   ├── pictures.cpp
│   │   │   ├── pictures.h
│   │   │   ├── printres.cpp
│   │   │   ├── printres.h
│   │   │   ├── props.h
│   │   │   ├── resource.h
│   │   │   ├── rotate.cpp
│   │   │   ├── saveimag.cpp
│   │   │   ├── saveimag.h
│   │   │   ├── settings.cpp
│   │   │   ├── settings.h
│   │   │   ├── skew.cpp
│   │   │   ├── sources.inc
│   │   │   ├── sprite.cpp
│   │   │   ├── sprite.h
│   │   │   ├── srvritem.cpp
│   │   │   ├── srvritem.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── t_curve.cpp
│   │   │   ├── t_curve.h
│   │   │   ├── t_fhsel.cpp
│   │   │   ├── t_fhsel.h
│   │   │   ├── t_poly.cpp
│   │   │   ├── t_poly.h
│   │   │   ├── t_text.cpp
│   │   │   ├── t_text.h
│   │   │   ├── tedit.cpp
│   │   │   ├── tedit.h
│   │   │   ├── tfont.cpp
│   │   │   ├── tfont.h
│   │   │   ├── thumnail.cpp
│   │   │   ├── thumnail.h
│   │   │   ├── toolbox.cpp
│   │   │   ├── toolbox.h
│   │   │   ├── tracker.cpp
│   │   │   ├── tracker.h
│   │   │   ├── undo.cpp
│   │   │   ├── undo.h
│   │   │   └── windowsshell.manifest
│   │   ├── netclip/
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── netclip.idl
│   │   │   │   └── sources
│   │   │   ├── netclip/
│   │   │   │   ├── bitmap1.bmp
│   │   │   │   ├── cntritem.cpp
│   │   │   │   ├── cntritem.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── doc.cpp
│   │   │   │   ├── doc.h
│   │   │   │   ├── doc.ico
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── guids.h
│   │   │   │   ├── idr_main.ico
│   │   │   │   ├── mainfram.bmp
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── netclip.cpp
│   │   │   │   ├── netclip.ico
│   │   │   │   ├── netclip.mak
│   │   │   │   ├── netclip.mdp
│   │   │   │   ├── netclip.rc
│   │   │   │   ├── netclip.rc2
│   │   │   │   ├── netclipapp.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── server.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── svrdlg.cpp
│   │   │   │   ├── svrdlg.h
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── util.cpp
│   │   │   │   ├── util.h
│   │   │   │   ├── view.cpp
│   │   │   │   └── view.h
│   │   │   ├── proxy/
│   │   │   │   ├── classfac.cpp
│   │   │   │   ├── classfac.h
│   │   │   │   ├── clipbrd.ico
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── makefile
│   │   │   │   ├── nclipps.def
│   │   │   │   ├── nclipps.rc
│   │   │   │   ├── netclip.ico
│   │   │   │   ├── shellex.cpp
│   │   │   │   ├── shellex.h
│   │   │   │   └── sources
│   │   │   ├── setup/
│   │   │   │   ├── makefile
│   │   │   │   ├── ncaxp.cdf
│   │   │   │   ├── nci386.cdf
│   │   │   │   ├── ncmips.cdf
│   │   │   │   ├── ncppc.cdf
│   │   │   │   └── netclip.inf
│   │   │   ├── dirs
│   │   │   ├── makefil0
│   │   │   └── netclip.htm
│   │   ├── newpad/
│   │   │   ├── makefile
│   │   │   ├── notepad.c
│   │   │   ├── notepad.def
│   │   │   ├── notepad.dlg
│   │   │   ├── notepad.h
│   │   │   ├── notepad.ico
│   │   │   ├── notepad.rc
│   │   │   ├── notepad.rcv
│   │   │   ├── npapp.ico
│   │   │   ├── npcss.c
│   │   │   ├── npdate.c
│   │   │   ├── npfile.c
│   │   │   ├── nphtml.c
│   │   │   ├── npinit.c
│   │   │   ├── npmisc.c
│   │   │   ├── npmlang.c
│   │   │   ├── npprint.c
│   │   │   ├── nputf.c
│   │   │   ├── npxml.c
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── notepad/
│   │   │   ├── mkuni/
│   │   │   │   ├── makefile
│   │   │   │   ├── mkuni.c
│   │   │   │   ├── mkuni.h
│   │   │   │   ├── mkuni.rc
│   │   │   │   ├── names2.txt
│   │   │   │   └── sources
│   │   │   ├── testtext/
│   │   │   │   └── utf-8.txt
│   │   │   ├── makefile
│   │   │   ├── notepad.c
│   │   │   ├── notepad.def
│   │   │   ├── notepad.dlg
│   │   │   ├── notepad.h
│   │   │   ├── notepad.ico
│   │   │   ├── notepad.rc
│   │   │   ├── notepad.rcv
│   │   │   ├── npapp.ico
│   │   │   ├── npdate.c
│   │   │   ├── npfile.c
│   │   │   ├── npinit.c
│   │   │   ├── npmisc.c
│   │   │   ├── npprint.c
│   │   │   ├── nputf.c
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── packager/
│   │   │   ├── cmdlink.c
│   │   │   ├── dialogs.dlg
│   │   │   ├── dialogs.h
│   │   │   ├── dlgprocs.c
│   │   │   ├── embed.c
│   │   │   ├── filedlgs.c
│   │   │   ├── function.h
│   │   │   ├── globals.c
│   │   │   ├── globals.h
│   │   │   ├── icon.c
│   │   │   ├── ids.h
│   │   │   ├── makefile
│   │   │   ├── packager.c
│   │   │   ├── packager.def
│   │   │   ├── packager.h
│   │   │   ├── packager.ico
│   │   │   ├── packager.rc
│   │   │   ├── packager.rcv
│   │   │   ├── packgr32.c
│   │   │   ├── pane.c
│   │   │   ├── picture.c
│   │   │   ├── register.c
│   │   │   ├── server.c
│   │   │   ├── sources
│   │   │   ├── split.cur
│   │   │   ├── stream.c
│   │   │   └── virtable.c
│   │   ├── pbrush/
│   │   │   ├── makefile
│   │   │   ├── makefile.w95
│   │   │   ├── pbrush.c
│   │   │   ├── pbrush.def
│   │   │   ├── pbrush.h
│   │   │   ├── pbrush.ico
│   │   │   ├── pbrush.rc
│   │   │   ├── pbrush.rcv
│   │   │   └── sources
│   │   ├── quickres/
│   │   │   ├── makefile
│   │   │   ├── quickres.c
│   │   │   ├── quickres.def
│   │   │   ├── quickres.h
│   │   │   ├── quickres.ico
│   │   │   ├── quickres.rc
│   │   │   ├── quickres.rcv
│   │   │   ├── registry.c
│   │   │   └── sources
│   │   ├── ratpak/
│   │   │   ├── nt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── basex.c
│   │   │   ├── calcerr.h
│   │   │   ├── conv.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── exp.c
│   │   │   ├── fact.c
│   │   │   ├── itrans.c
│   │   │   ├── itransh.c
│   │   │   ├── logic.c
│   │   │   ├── num.c
│   │   │   ├── rat.c
│   │   │   ├── ratconst.h
│   │   │   ├── ratpak.h
│   │   │   ├── support.c
│   │   │   ├── trans.c
│   │   │   └── transh.c
│   │   ├── spechars/
│   │   │   ├── charmap.c
│   │   │   ├── charmap.def
│   │   │   ├── charmap.dlg
│   │   │   ├── charmap.h
│   │   │   ├── charmap.hlp
│   │   │   ├── charmap.ico
│   │   │   ├── charmap.rc
│   │   │   ├── cmdlg.h
│   │   │   ├── font.bmp
│   │   │   └── sources
│   │   ├── sublocal/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── sublocal.c
│   │   │   └── sublocal.rc
│   │   ├── terminal/
│   │   │   ├── addprot.h
│   │   │   ├── asm2c_32.c
│   │   │   ├── asm2c_32.h
│   │   │   ├── chrpaint.c
│   │   │   ├── connect.c
│   │   │   ├── connect.h
│   │   │   ├── datestuf.c
│   │   │   ├── dcdata.h
│   │   │   ├── dcrc.h
│   │   │   ├── dcutil0.c
│   │   │   ├── dcutil1.c
│   │   │   ├── dcutil2.c
│   │   │   ├── dcutil3.c
│   │   │   ├── dlgs.h
│   │   │   ├── dofile.c
│   │   │   ├── dynacomm.def
│   │   │   ├── dynacomm.h
│   │   │   ├── dynacomm.rc
│   │   │   ├── fileopen.c
│   │   │   ├── fileopen.h
│   │   │   ├── fileopen.rc
│   │   │   ├── fsemacro.h
│   │   │   ├── hand.cur
│   │   │   ├── icon.c
│   │   │   ├── initcode.c
│   │   │   ├── kermit.c
│   │   │   ├── kermit.h
│   │   │   ├── keyboard.c
│   │   │   ├── makefile
│   │   │   ├── mdmutil.c
│   │   │   ├── menus.c
│   │   │   ├── messages.c
│   │   │   ├── modeminp.c
│   │   │   ├── netubci.h
│   │   │   ├── network.h
│   │   │   ├── phone.c
│   │   │   ├── printfil.c
│   │   │   ├── printfil.h
│   │   │   ├── prtsetup.c
│   │   │   ├── pwin32.c
│   │   │   ├── rcvbfile.c
│   │   │   ├── rdmodem.c
│   │   │   ├── scroll.c
│   │   │   ├── serial.c
│   │   │   ├── settings.c
│   │   │   ├── showstat.c
│   │   │   ├── sndbfile.c
│   │   │   ├── sources
│   │   │   ├── task.h
│   │   │   ├── term.c
│   │   │   ├── termfile.c
│   │   │   ├── terminal.c
│   │   │   ├── terminal.hlp
│   │   │   ├── terminal.ico
│   │   │   ├── textxfer.c
│   │   │   ├── trmspcl.c
│   │   │   ├── trmtty.bin
│   │   │   ├── trmvt100.bin
│   │   │   ├── trmvt52.bin
│   │   │   ├── tskctrl.c
│   │   │   ├── video.h
│   │   │   ├── winmain.c
│   │   │   ├── winrev.h
│   │   │   ├── wndproc.c
│   │   │   ├── xferutil.c
│   │   │   └── xmodem.c
│   │   ├── uce/
│   │   │   ├── getuname/
│   │   │   │   ├── getuname.c
│   │   │   │   ├── getuname.def
│   │   │   │   ├── getuname.h
│   │   │   │   ├── getuname.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── unames.str
│   │   │   │   └── write_unames.pl
│   │   │   ├── inc/
│   │   │   │   └── uceshare.h
│   │   │   ├── uce/
│   │   │   │   ├── data/
│   │   │   │   │   ├── bopomofo.uce
│   │   │   │   │   ├── gb2312.uce
│   │   │   │   │   ├── ideograf.uce
│   │   │   │   │   ├── kanji_1.uce
│   │   │   │   │   ├── kanji_2.uce
│   │   │   │   │   ├── korean.uce
│   │   │   │   │   ├── shiftjis.uce
│   │   │   │   │   └── subrange.uce
│   │   │   │   ├── cdataobj.cxx
│   │   │   │   ├── cdataobj.h
│   │   │   │   ├── cdropsrc.cxx
│   │   │   │   ├── cdropsrc.h
│   │   │   │   ├── cmdlg.h
│   │   │   │   ├── codepage.cxx
│   │   │   │   ├── display.cxx
│   │   │   │   ├── enumfetc.c
│   │   │   │   ├── enumfetc.h
│   │   │   │   ├── font.bmp
│   │   │   │   ├── font.cxx
│   │   │   │   ├── gridlist.cxx
│   │   │   │   ├── helpids.h
│   │   │   │   ├── htmlhelp.h
│   │   │   │   ├── kd.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── olecomon.h
│   │   │   │   ├── oleedit.cxx
│   │   │   │   ├── oleedit.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── subset.cxx
│   │   │   │   ├── uce.cxx
│   │   │   │   ├── uce.def
│   │   │   │   ├── uce.h
│   │   │   │   ├── uce.ico
│   │   │   │   ├── uce.manifest
│   │   │   │   ├── uce.rc
│   │   │   │   ├── uce.rcv
│   │   │   │   ├── ucefile.cxx
│   │   │   │   ├── ucefile.h
│   │   │   │   └── utils.cxx
│   │   │   └── dirs
│   │   ├── ucharma2/
│   │   │   ├── dummy.c
│   │   │   └── sources
│   │   ├── ucharmap/
│   │   │   ├── charmap.c
│   │   │   ├── charmap.def
│   │   │   ├── charmap.dlg
│   │   │   ├── charmap.h
│   │   │   ├── charmap.hlp
│   │   │   ├── charmap.ico
│   │   │   ├── charmap.rc
│   │   │   ├── cmdlg.h
│   │   │   ├── font.bmp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── winchat/
│   │   │   ├── buttons.bmp
│   │   │   ├── dde.c
│   │   │   ├── dialogs.c
│   │   │   ├── dialogs.dlg
│   │   │   ├── dialogs.h
│   │   │   ├── doswin.def
│   │   │   ├── globals.c
│   │   │   ├── globals.h
│   │   │   ├── makefile
│   │   │   ├── phone1.ico
│   │   │   ├── phone2.ico
│   │   │   ├── phone3.ico
│   │   │   ├── ringin.wav
│   │   │   ├── ringout.wav
│   │   │   ├── sources
│   │   │   ├── wcinit.c
│   │   │   ├── winchat.c
│   │   │   ├── winchat.def
│   │   │   ├── winchat.h
│   │   │   ├── winchat.hlp
│   │   │   ├── winchat.lnk
│   │   │   ├── winchat.rc
│   │   │   └── winchat.rcv
│   │   ├── wordpad/
│   │   │   ├── conv/
│   │   │   │   └── building.doc
│   │   │   ├── core/
│   │   │   │   ├── com_defs.mak
│   │   │   │   ├── convtype.h
│   │   │   │   └── ntloio.c
│   │   │   ├── memphis/
│   │   │   │   ├── afxcmn2.h
│   │   │   │   ├── afxcmn2.inl
│   │   │   │   ├── afxdlgs2.h
│   │   │   │   ├── afxdlgs2.inl
│   │   │   │   ├── afximpl2.h
│   │   │   │   ├── afxrich2.h
│   │   │   │   ├── afxrich2.inl
│   │   │   │   ├── buttondi.cpp
│   │   │   │   ├── buttondi.h
│   │   │   │   ├── chicdial.cpp
│   │   │   │   ├── chicdial.h
│   │   │   │   ├── cntritem.cpp
│   │   │   │   ├── cntritem.h
│   │   │   │   ├── colorlis.cpp
│   │   │   │   ├── colorlis.h
│   │   │   │   ├── datedial.cpp
│   │   │   │   ├── datedial.h
│   │   │   │   ├── ddxm.cpp
│   │   │   │   ├── ddxm.h
│   │   │   │   ├── dlgcomm.cpp
│   │   │   │   ├── dlgfnt.cpp
│   │   │   │   ├── docopt.cpp
│   │   │   │   ├── docopt.h
│   │   │   │   ├── doctype.cpp
│   │   │   │   ├── doctype.h
│   │   │   │   ├── filenewd.cpp
│   │   │   │   ├── filenewd.h
│   │   │   │   ├── fixhelp.cpp
│   │   │   │   ├── fixhelp.h
│   │   │   │   ├── formatba.cpp
│   │   │   │   ├── formatba.h
│   │   │   │   ├── formatpa.cpp
│   │   │   │   ├── formatpa.h
│   │   │   │   ├── formatta.cpp
│   │   │   │   ├── formatta.h
│   │   │   │   ├── helpids.h
│   │   │   │   ├── ipframe.cpp
│   │   │   │   ├── ipframe.h
│   │   │   │   ├── key.cpp
│   │   │   │   ├── key.h
│   │   │   │   ├── listdlg.cpp
│   │   │   │   ├── listdlg.h
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mswd6_32.h
│   │   │   │   ├── multconv.cpp
│   │   │   │   ├── multconv.h
│   │   │   │   ├── oleimpl3.h
│   │   │   │   ├── oleinit.cpp
│   │   │   │   ├── options.cpp
│   │   │   │   ├── options.h
│   │   │   │   ├── optionsh.cpp
│   │   │   │   ├── optionsh.h
│   │   │   │   ├── pageset.cpp
│   │   │   │   ├── pageset.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── richedit.txt
│   │   │   │   ├── ruler.cpp
│   │   │   │   ├── ruler.h
│   │   │   │   ├── sources
│   │   │   │   ├── srvritem.cpp
│   │   │   │   ├── srvritem.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── stdafx2.h
│   │   │   │   ├── strings.cpp
│   │   │   │   ├── strings.h
│   │   │   │   ├── unitspag.cpp
│   │   │   │   ├── unitspag.h
│   │   │   │   ├── viewrich.cpp
│   │   │   │   ├── winctrl2.cpp
│   │   │   │   ├── winctrl4.cpp
│   │   │   │   ├── wordpad.cpp
│   │   │   │   ├── wordpad.h
│   │   │   │   ├── wordpad.rc
│   │   │   │   ├── wordpdoc.cpp
│   │   │   │   ├── wordpdoc.h
│   │   │   │   ├── wordpvw.cpp
│   │   │   │   └── wordpvw.h
│   │   │   ├── res/
│   │   │   │   ├── font.bmp
│   │   │   │   ├── formatba.bmp
│   │   │   │   ├── formatbg.bmp
│   │   │   │   ├── main1.bmp
│   │   │   │   ├── main1b.bmp
│   │   │   │   ├── mainfrm.bmp
│   │   │   │   ├── mainfrmb.bmp
│   │   │   │   ├── rtfdoc.ico
│   │   │   │   ├── rulerbl.bmp
│   │   │   │   ├── rulerblm.bmp
│   │   │   │   ├── rulerdo.bmp
│   │   │   │   ├── rulerdom.bmp
│   │   │   │   ├── rulerta.bmp
│   │   │   │   ├── rulertam.bmp
│   │   │   │   ├── rulerup.bmp
│   │   │   │   ├── rulerupm.bmp
│   │   │   │   ├── srvr.bmp
│   │   │   │   ├── srvrbig.bmp
│   │   │   │   ├── textdoc.ico
│   │   │   │   ├── wordpad.ico
│   │   │   │   ├── wordpad.rc2
│   │   │   │   └── write.ico
│   │   │   ├── afxcmn2.h
│   │   │   ├── afxcmn2.inl
│   │   │   ├── afxdlgs2.h
│   │   │   ├── afxdlgs2.inl
│   │   │   ├── afximpl2.h
│   │   │   ├── afxrich2.h
│   │   │   ├── afxrich2.inl
│   │   │   ├── buttondi.cpp
│   │   │   ├── buttondi.h
│   │   │   ├── chicdial.cpp
│   │   │   ├── chicdial.h
│   │   │   ├── cntritem.cpp
│   │   │   ├── cntritem.h
│   │   │   ├── colorlis.cpp
│   │   │   ├── colorlis.h
│   │   │   ├── datedial.cpp
│   │   │   ├── datedial.h
│   │   │   ├── ddxm.cpp
│   │   │   ├── ddxm.h
│   │   │   ├── dlgcomm.cpp
│   │   │   ├── dlgfnt.cpp
│   │   │   ├── dlgprnt2.cpp
│   │   │   ├── docopt.cpp
│   │   │   ├── docopt.h
│   │   │   ├── doctype.cpp
│   │   │   ├── doctype.h
│   │   │   ├── filedlg.cpp
│   │   │   ├── filedlg.h
│   │   │   ├── filenewd.cpp
│   │   │   ├── filenewd.h
│   │   │   ├── fixhelp.cpp
│   │   │   ├── fixhelp.h
│   │   │   ├── formatba.cpp
│   │   │   ├── formatba.h
│   │   │   ├── formatpa.cpp
│   │   │   ├── formatpa.h
│   │   │   ├── formatta.cpp
│   │   │   ├── formatta.h
│   │   │   ├── helpids.h
│   │   │   ├── ipframe.cpp
│   │   │   ├── ipframe.h
│   │   │   ├── key.cpp
│   │   │   ├── key.h
│   │   │   ├── listdlg.cpp
│   │   │   ├── listdlg.h
│   │   │   ├── mainfrm.cpp
│   │   │   ├── mainfrm.h
│   │   │   ├── makefile
│   │   │   ├── mswd6_32.h
│   │   │   ├── multconv.cpp
│   │   │   ├── multconv.h
│   │   │   ├── oleimpl3.h
│   │   │   ├── oleinit.cpp
│   │   │   ├── options.cpp
│   │   │   ├── options.h
│   │   │   ├── optionsh.cpp
│   │   │   ├── optionsh.h
│   │   │   ├── pageset.cpp
│   │   │   ├── pageset.h
│   │   │   ├── resource.h
│   │   │   ├── richedit.txt
│   │   │   ├── ruler.cpp
│   │   │   ├── ruler.h
│   │   │   ├── sources
│   │   │   ├── srvritem.cpp
│   │   │   ├── srvritem.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── stdafx2.h
│   │   │   ├── strings.cpp
│   │   │   ├── strings.h
│   │   │   ├── unitspag.cpp
│   │   │   ├── unitspag.h
│   │   │   ├── viewrich.cpp
│   │   │   ├── winctrl2.cpp
│   │   │   ├── winctrl4.cpp
│   │   │   ├── windowsshell.manifest
│   │   │   ├── wordpad.cpp
│   │   │   ├── wordpad.h
│   │   │   ├── wordpad.manifest
│   │   │   ├── wordpad.rc
│   │   │   ├── wordpdoc.cpp
│   │   │   ├── wordpdoc.h
│   │   │   ├── wordpvw.cpp
│   │   │   └── wordpvw.h
│   │   ├── write/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── write.c
│   │   │   ├── write.ico
│   │   │   └── write.rc
│   │   └── dirs
│   ├── accessib/
│   │   ├── accwiz/
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── access.ico
│   │   │   ├── accmark.bmp
│   │   │   ├── accwiz.bmp
│   │   │   ├── accwiz.cpp
│   │   │   ├── accwiz.dsp
│   │   │   ├── accwiz.dsw
│   │   │   ├── accwiz.exe.manifest
│   │   │   ├── accwiz.h
│   │   │   ├── accwiz.rc
│   │   │   ├── cleanacc.bat
│   │   │   ├── curschme.cpp
│   │   │   ├── curschme.h
│   │   │   ├── cursor1.cur
│   │   │   ├── cursorlb.ico
│   │   │   ├── cursorli.ico
│   │   │   ├── cursorlw.ico
│   │   │   ├── cursormb.ico
│   │   │   ├── cursormi.ico
│   │   │   ├── cursormw.ico
│   │   │   ├── cursorsb.ico
│   │   │   ├── cursorsi.ico
│   │   │   ├── cursorsw.ico
│   │   │   ├── desk.h
│   │   │   ├── deskid.h
│   │   │   ├── dirs
│   │   │   ├── dlgfonts.cpp
│   │   │   ├── dlgfonts.h
│   │   │   ├── look.h
│   │   │   ├── lookdlg.cpp
│   │   │   ├── lookprev.cpp
│   │   │   ├── lookprev.h
│   │   │   ├── mouse.bmp
│   │   │   ├── mouse2.bmp
│   │   │   ├── pch.hxx
│   │   │   ├── pgbase.cpp
│   │   │   ├── pgbase.h
│   │   │   ├── pgcaret.cpp
│   │   │   ├── pgcaret.h
│   │   │   ├── pgextras.h
│   │   │   ├── pgfinish.cpp
│   │   │   ├── pgfinish.h
│   │   │   ├── pggenric.cpp
│   │   │   ├── pggenric.h
│   │   │   ├── pglokprv.cpp
│   │   │   ├── pglokprv.h
│   │   │   ├── pgmsebut.cpp
│   │   │   ├── pgmsebut.h
│   │   │   ├── pgmsecur.cpp
│   │   │   ├── pgmsecur.h
│   │   │   ├── pgnwelcome.cpp
│   │   │   ├── pgnwelcome.h
│   │   │   ├── pgsvedef.cpp
│   │   │   ├── pgsvedef.h
│   │   │   ├── pgsvefil.cpp
│   │   │   ├── pgsvefil.h
│   │   │   ├── pgtmeout.cpp
│   │   │   ├── pgtmeout.h
│   │   │   ├── pgwelco2.cpp
│   │   │   ├── pgwelco2.h
│   │   │   ├── pgwelcom.cpp
│   │   │   ├── pgwelcom.h
│   │   │   ├── pgwizopt.cpp
│   │   │   ├── pgwizopt.h
│   │   │   ├── precomp.cpp
│   │   │   ├── resource.h
│   │   │   ├── samplel.bmp
│   │   │   ├── samplen.bmp
│   │   │   ├── samplexl.bmp
│   │   │   ├── schemes.cpp
│   │   │   ├── schemes.h
│   │   │   ├── select.cpp
│   │   │   ├── select.h
│   │   │   ├── sources.inc
│   │   │   ├── todo.txt
│   │   │   └── version.h
│   │   ├── cursors/
│   │   │   ├── arrow_i.cur
│   │   │   ├── arrow_il.cur
│   │   │   ├── arrow_im.cur
│   │   │   ├── arrow_l.cur
│   │   │   ├── arrow_m.cur
│   │   │   ├── arrow_r.cur
│   │   │   ├── arrow_rl.cur
│   │   │   ├── arrow_rm.cur
│   │   │   ├── beam_i.cur
│   │   │   ├── beam_il.cur
│   │   │   ├── beam_im.cur
│   │   │   ├── beam_l.cur
│   │   │   ├── beam_m.cur
│   │   │   ├── beam_r.cur
│   │   │   ├── beam_rl.cur
│   │   │   ├── beam_rm.cur
│   │   │   ├── busy_i.cur
│   │   │   ├── busy_il.cur
│   │   │   ├── busy_im.cur
│   │   │   ├── busy_l.cur
│   │   │   ├── busy_m.cur
│   │   │   ├── busy_r.cur
│   │   │   ├── busy_rl.cur
│   │   │   ├── busy_rm.cur
│   │   │   ├── cross_i.cur
│   │   │   ├── cross_il.cur
│   │   │   ├── cross_im.cur
│   │   │   ├── cross_l.cur
│   │   │   ├── cross_m.cur
│   │   │   ├── cross_r.cur
│   │   │   ├── cross_rl.cur
│   │   │   ├── cross_rm.cur
│   │   │   ├── help_i.cur
│   │   │   ├── help_il.cur
│   │   │   ├── help_im.cur
│   │   │   ├── help_l.cur
│   │   │   ├── help_m.cur
│   │   │   ├── help_r.cur
│   │   │   ├── help_rl.cur
│   │   │   ├── help_rm.cur
│   │   │   ├── makefile
│   │   │   ├── move_i.cur
│   │   │   ├── move_il.cur
│   │   │   ├── move_im.cur
│   │   │   ├── move_l.cur
│   │   │   ├── move_m.cur
│   │   │   ├── move_r.cur
│   │   │   ├── move_rl.cur
│   │   │   ├── move_rm.cur
│   │   │   ├── no_i.cur
│   │   │   ├── no_il.cur
│   │   │   ├── no_im.cur
│   │   │   ├── no_l.cur
│   │   │   ├── no_m.cur
│   │   │   ├── no_r.cur
│   │   │   ├── no_rl.cur
│   │   │   ├── no_rm.cur
│   │   │   ├── pen_i.cur
│   │   │   ├── pen_il.cur
│   │   │   ├── pen_im.cur
│   │   │   ├── pen_l.cur
│   │   │   ├── pen_m.cur
│   │   │   ├── pen_r.cur
│   │   │   ├── pen_rl.cur
│   │   │   ├── pen_rm.cur
│   │   │   ├── size1_i.cur
│   │   │   ├── size1_il.cur
│   │   │   ├── size1_im.cur
│   │   │   ├── size1_l.cur
│   │   │   ├── size1_m.cur
│   │   │   ├── size1_r.cur
│   │   │   ├── size1_rl.cur
│   │   │   ├── size1_rm.cur
│   │   │   ├── size2_i.cur
│   │   │   ├── size2_il.cur
│   │   │   ├── size2_im.cur
│   │   │   ├── size2_l.cur
│   │   │   ├── size2_m.cur
│   │   │   ├── size2_r.cur
│   │   │   ├── size2_rl.cur
│   │   │   ├── size2_rm.cur
│   │   │   ├── size3_i.cur
│   │   │   ├── size3_il.cur
│   │   │   ├── size3_im.cur
│   │   │   ├── size3_l.cur
│   │   │   ├── size3_m.cur
│   │   │   ├── size3_r.cur
│   │   │   ├── size3_rl.cur
│   │   │   ├── size3_rm.cur
│   │   │   ├── size4_i.cur
│   │   │   ├── size4_il.cur
│   │   │   ├── size4_im.cur
│   │   │   ├── size4_l.cur
│   │   │   ├── size4_m.cur
│   │   │   ├── size4_r.cur
│   │   │   ├── size4_rl.cur
│   │   │   ├── size4_rm.cur
│   │   │   ├── sources
│   │   │   ├── up_i.cur
│   │   │   ├── up_il.cur
│   │   │   ├── up_im.cur
│   │   │   ├── up_l.cur
│   │   │   ├── up_m.cur
│   │   │   ├── up_r.cur
│   │   │   ├── up_rl.cur
│   │   │   ├── up_rm.cur
│   │   │   ├── wait_i.cur
│   │   │   ├── wait_il.cur
│   │   │   ├── wait_im.cur
│   │   │   ├── wait_l.cur
│   │   │   ├── wait_m.cur
│   │   │   ├── wait_r.cur
│   │   │   ├── wait_rl.cur
│   │   │   └── wait_rm.cur
│   │   ├── embedded/
│   │   │   ├── accessibility_control_panel_{5fa3ddff-e84f-4d8d-a4bd-65ad80f51672}.sld
│   │   │   ├── accessibility_wizard_{f4422650-d26a-4827-8c2b-8f9b12a97f03}.sld
│   │   │   ├── magnifier_{1ab44342-26e4-40ca-92a4-92a24236e5c3}.sld
│   │   │   ├── makefile
│   │   │   ├── narrator_{9450b63d-cfe2-432f-9fd1-18b24954c78e}.sld
│   │   │   ├── on-screen_keyboard_{be42b701-d7bb-4ef0-ae9c-c97fffca179f}.sld
│   │   │   ├── serialkeys_{81bcf4cd-0205-44ce-95d4-4ccacdb2e5c8}.sld
│   │   │   ├── sources
│   │   │   └── utility_manager_{0e167660-0883-480b-9190-3115f6b1d5df}.sld
│   │   ├── inc/
│   │   │   ├── deskswitch.c
│   │   │   ├── mappedfile.cpp
│   │   │   ├── mappedfile.h
│   │   │   ├── tssessionnotify.c
│   │   │   ├── w95trace.c
│   │   │   ├── w95trace.h
│   │   │   └── wineventrefilter.h
│   │   ├── magnify/
│   │   │   ├── mag_hook/
│   │   │   │   ├── winnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── mag_hook.cpp
│   │   │   │   ├── mag_hook.def
│   │   │   │   ├── mag_hook.dsp
│   │   │   │   ├── mag_hook.h
│   │   │   │   ├── mag_hook.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── version.h
│   │   │   │   └── wineventrefilter.cpp
│   │   │   ├── magnify/
│   │   │   │   ├── res/
│   │   │   │   │   ├── arrow.cur
│   │   │   │   │   ├── bitmap1.bmp
│   │   │   │   │   ├── cursor1.cur
│   │   │   │   │   ├── hand.cur
│   │   │   │   │   ├── magnify.ico
│   │   │   │   │   └── magnify.rc2
│   │   │   │   ├── winnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── appbar.cpp
│   │   │   │   ├── appbar.h
│   │   │   │   ├── desktop.cpp
│   │   │   │   ├── desktop.h
│   │   │   │   ├── dirs
│   │   │   │   ├── fastdib.cpp
│   │   │   │   ├── fastdib.h
│   │   │   │   ├── magbar.cpp
│   │   │   │   ├── magbar.h
│   │   │   │   ├── magdlg.cpp
│   │   │   │   ├── magdlg.h
│   │   │   │   ├── magnify.cpp
│   │   │   │   ├── magnify.dsp
│   │   │   │   ├── magnify.exe.manifest
│   │   │   │   ├── magnify.h
│   │   │   │   ├── magnify.rc
│   │   │   │   ├── numedit.cpp
│   │   │   │   ├── numedit.h
│   │   │   │   ├── registry.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── version.h
│   │   │   │   ├── zoomrect.cpp
│   │   │   │   └── zoomrect.h
│   │   │   ├── cleanmag.bat
│   │   │   ├── copyi386.bat
│   │   │   ├── dirs
│   │   │   └── magnify.dsw
│   │   ├── narrator/
│   │   │   ├── narrator/
│   │   │   │   ├── winnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── narrator.cpp
│   │   │   │   ├── narrator.dsp
│   │   │   │   ├── narrator.exe.manifest
│   │   │   │   ├── narrator.h
│   │   │   │   ├── narrator.ico
│   │   │   │   ├── narrator.rc
│   │   │   │   ├── reader.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.hm
│   │   │   │   ├── sources.inc
│   │   │   │   ├── speech.h
│   │   │   │   └── version.h
│   │   │   ├── narrhook/
│   │   │   │   ├── winnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── getprop.cpp
│   │   │   │   ├── getprop.h
│   │   │   │   ├── helpthd.cpp
│   │   │   │   ├── helpthd.h
│   │   │   │   ├── keys.cpp
│   │   │   │   ├── keys.h
│   │   │   │   ├── list.cpp
│   │   │   │   ├── list.h
│   │   │   │   ├── narrhook.def
│   │   │   │   ├── narrhook.rc
│   │   │   │   ├── other.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources.inc
│   │   │   │   └── version.h
│   │   │   ├── dirs
│   │   │   └── narrator.dsw
│   │   ├── osk/
│   │   │   ├── inc/
│   │   │   │   ├── about.h
│   │   │   │   ├── credits.h
│   │   │   │   ├── dgadvsca.h
│   │   │   │   ├── dgsett.h
│   │   │   │   ├── door.h
│   │   │   │   ├── fileutil.h
│   │   │   │   ├── init_end.h
│   │   │   │   ├── kbfunc.h
│   │   │   │   ├── kbkeydef.h
│   │   │   │   ├── kbmain.h
│   │   │   │   ├── kbus.h
│   │   │   │   ├── keyrc.h
│   │   │   │   ├── ms32dll.h
│   │   │   │   ├── msswch.h
│   │   │   │   ├── osk.h
│   │   │   │   ├── osksetti.h
│   │   │   │   ├── pd32002.h
│   │   │   │   ├── scan.h
│   │   │   │   ├── sdgutil.h
│   │   │   │   ├── sendkeys.h
│   │   │   │   └── tpoption.h
│   │   │   ├── msswch/
│   │   │   │   ├── msswch/
│   │   │   │   │   ├── kbdhook.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mappedfile.c
│   │   │   │   │   ├── mappedfile.h
│   │   │   │   │   ├── msswch.c
│   │   │   │   │   ├── msswch.def
│   │   │   │   │   ├── msswch.rc
│   │   │   │   │   ├── msswcher.h
│   │   │   │   │   ├── msswchh.h
│   │   │   │   │   ├── ntddpar.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── swchcom.c
│   │   │   │   │   ├── swchjoy.c
│   │   │   │   │   ├── swchkey.c
│   │   │   │   │   ├── swchlist.c
│   │   │   │   │   ├── swchlpt.c
│   │   │   │   │   └── version.h
│   │   │   │   ├── msswchx/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msswchx.c
│   │   │   │   │   ├── msswchx.def
│   │   │   │   │   ├── msswchx.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.h
│   │   │   │   ├── msswchy/
│   │   │   │   │   ├── msswchy.c
│   │   │   │   │   ├── msswchy.def
│   │   │   │   │   └── msswchy.exe
│   │   │   │   └── dirs
│   │   │   ├── res/
│   │   │   │   ├── about.bmp
│   │   │   │   ├── app_osk.ico
│   │   │   │   ├── bitmap7.bmp
│   │   │   │   ├── bitmap9.bmp
│   │   │   │   ├── clickdwn.wav
│   │   │   │   ├── clickup.wav
│   │   │   │   ├── dndnarw.bmp
│   │   │   │   ├── dnuparw.bmp
│   │   │   │   ├── down.bmp
│   │   │   │   ├── dwnar.bmp
│   │   │   │   ├── ent_dn.ico
│   │   │   │   ├── ent_up.ico
│   │   │   │   ├── glove.cur
│   │   │   │   ├── h_point.cur
│   │   │   │   ├── henkan.bmp
│   │   │   │   ├── henkenb.bmp
│   │   │   │   ├── i_ent_up.ico
│   │   │   │   ├── i_enter.ico
│   │   │   │   ├── i_menu.ico
│   │   │   │   ├── i_no_con.ico
│   │   │   │   ├── i_upp.ico
│   │   │   │   ├── i_winlogo.ico
│   │   │   │   ├── ico00006.ico
│   │   │   │   ├── ico00011.ico
│   │   │   │   ├── icon1.ico
│   │   │   │   ├── kana.bmp
│   │   │   │   ├── kanab.bmp
│   │   │   │   ├── kanji.bmp
│   │   │   │   ├── kanjib.bmp
│   │   │   │   ├── kb.bmp
│   │   │   │   ├── led_light.ico
│   │   │   │   ├── left.bmp
│   │   │   │   ├── lfdnarw.bmp
│   │   │   │   ├── lfdnarw1.bmp
│   │   │   │   ├── lftnarw.bmp
│   │   │   │   ├── lfuparw.bmp
│   │   │   │   ├── lfupnarw.bmp
│   │   │   │   ├── lock.bmp
│   │   │   │   ├── madlogo.bmp
│   │   │   │   ├── menukeydn.ico
│   │   │   │   ├── menukeyup.ico
│   │   │   │   ├── mhenkan.bmp
│   │   │   │   ├── mhenkanb.bmp
│   │   │   │   ├── osk.ico
│   │   │   │   ├── rhdnarw.bmp
│   │   │   │   ├── rhuparw.bmp
│   │   │   │   ├── rhupnarw.bmp
│   │   │   │   ├── right.bmp
│   │   │   │   ├── splash.bmp
│   │   │   │   ├── up.bmp
│   │   │   │   ├── updnarw.bmp
│   │   │   │   ├── upuparw.bmp
│   │   │   │   ├── utopiaex.wav
│   │   │   │   ├── winlogodn.ico
│   │   │   │   └── winlogoup.ico
│   │   │   ├── src/
│   │   │   │   ├── winnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── about.c
│   │   │   │   ├── credits.c
│   │   │   │   ├── dgadvsca.c
│   │   │   │   ├── dgsett.c
│   │   │   │   ├── dirs
│   │   │   │   ├── fileutil.c
│   │   │   │   ├── init_end.c
│   │   │   │   ├── kbfunc.c
│   │   │   │   ├── kbmain.c
│   │   │   │   ├── ms32dll.c
│   │   │   │   ├── osk.exe.manifest
│   │   │   │   ├── osk.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.hm
│   │   │   │   ├── scan.c
│   │   │   │   ├── sdgutil.c
│   │   │   │   └── version.h
│   │   │   ├── dirs
│   │   │   ├── osksetti.reg
│   │   │   └── regtoh.pl
│   │   ├── utilman/
│   │   │   ├── umandlg/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.hm
│   │   │   │   ├── sources
│   │   │   │   ├── um.ico
│   │   │   │   ├── umabout.cpp
│   │   │   │   ├── umabout.h
│   │   │   │   ├── umandlg.cpp
│   │   │   │   ├── umandlg.def
│   │   │   │   ├── umandlg.h
│   │   │   │   ├── umandlg.rc
│   │   │   │   ├── umdialog.cpp
│   │   │   │   ├── umdialog.h
│   │   │   │   └── version.h
│   │   │   ├── utilman/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── um.ico
│   │   │   │   ├── umanrun.c
│   │   │   │   ├── utilman.c
│   │   │   │   ├── utilman.exe.manifest
│   │   │   │   ├── utilman.rc
│   │   │   │   └── version.h
│   │   │   ├── _umclnt.h
│   │   │   ├── _umdlg.h
│   │   │   ├── _umrun.h
│   │   │   ├── _umtool.h
│   │   │   ├── desktop.c
│   │   │   ├── dirs
│   │   │   ├── event.c
│   │   │   ├── manageshelllinks.cpp
│   │   │   ├── manageshelllinks.h
│   │   │   ├── memfile.c
│   │   │   ├── secdescr.c
│   │   │   ├── umanclnt.c
│   │   │   ├── ums_ctrl.h
│   │   │   └── utilman.h
│   │   └── dirs
│   ├── control/
│   │   ├── bitmaps/
│   │   │   ├── blueday.bmp
│   │   │   ├── blulac16.bmp
│   │   │   ├── boxes.bmp
│   │   │   ├── bubbles.bmp
│   │   │   ├── chess.bmp
│   │   │   ├── coffee16.bmp
│   │   │   ├── coffeebn.bmp
│   │   │   ├── enterp.bmp
│   │   │   ├── feather.bmp
│   │   │   ├── fidlhead.bmp
│   │   │   ├── furry16.bmp
│   │   │   ├── furrydog.bmp
│   │   │   ├── geometrx.bmp
│   │   │   ├── gonefish.bmp
│   │   │   ├── grnstone.bmp
│   │   │   ├── hazy16.bmp
│   │   │   ├── hikingbt.bmp
│   │   │   ├── leaves16.bmp
│   │   │   ├── lether16.bmp
│   │   │   ├── makefile
│   │   │   ├── mpltrail.bmp
│   │   │   ├── nt.bmp
│   │   │   ├── paper.bmp
│   │   │   ├── party.bmp
│   │   │   ├── pglyph16.bmp
│   │   │   ├── pool.bmp
│   │   │   ├── prairie.bmp
│   │   │   ├── prelim.bmp
│   │   │   ├── pyramid.bmp
│   │   │   ├── rhody.bmp
│   │   │   ├── ribbons.bmp
│   │   │   ├── rvrsumid.bmp
│   │   │   ├── santafe.bmp
│   │   │   ├── seaside.bmp
│   │   │   ├── seside16.bmp
│   │   │   ├── slash.bmp
│   │   │   ├── snakeskn.bmp
│   │   │   ├── solstice.bmp
│   │   │   ├── sources
│   │   │   ├── spots.bmp
│   │   │   ├── std.bmp
│   │   │   ├── steel.bmp
│   │   │   ├── upstrm16.bmp
│   │   │   ├── weave.bmp
│   │   │   ├── zapotec.bmp
│   │   │   └── zaptec16.bmp
│   │   ├── console/
│   │   │   ├── console.c
│   │   │   ├── console.def
│   │   │   ├── console.h
│   │   │   ├── console.rc
│   │   │   ├── dbcs.c
│   │   │   ├── dialogs.h
│   │   │   ├── font.h
│   │   │   ├── fontdlg.c
│   │   │   ├── fontdlg.h
│   │   │   ├── init.c
│   │   │   ├── link.c
│   │   │   ├── makefile
│   │   │   ├── menu.h
│   │   │   ├── misc.c
│   │   │   ├── precomp.h
│   │   │   ├── preview.c
│   │   │   ├── registry.c
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── cursors/
│   │   │   └── anis/
│   │   │       ├── appstart/
│   │   │       │   ├── as01.cur
│   │   │       │   ├── as02.cur
│   │   │       │   ├── as03.cur
│   │   │       │   ├── as04.cur
│   │   │       │   ├── as05.cur
│   │   │       │   ├── as06.cur
│   │   │       │   ├── as07.cur
│   │   │       │   ├── as08.cur
│   │   │       │   ├── as09.cur
│   │   │       │   ├── as10.cur
│   │   │       │   └── buildcur.cmd
│   │   │       ├── banana/
│   │   │       │   ├── banana1.cur
│   │   │       │   ├── banana10.cur
│   │   │       │   ├── banana11.cur
│   │   │       │   ├── banana12.cur
│   │   │       │   ├── banana13.cur
│   │   │       │   ├── banana14.cur
│   │   │       │   ├── banana15.cur
│   │   │       │   ├── banana2.cur
│   │   │       │   ├── banana3.cur
│   │   │       │   ├── banana4.cur
│   │   │       │   ├── banana5.cur
│   │   │       │   ├── banana6.cur
│   │   │       │   ├── banana7.cur
│   │   │       │   ├── banana8.cur
│   │   │       │   ├── banana9.cur
│   │   │       │   └── buildcur.cmd
│   │   │       ├── barber/
│   │   │       │   ├── barber1.cur
│   │   │       │   ├── barber10.cur
│   │   │       │   ├── barber11.cur
│   │   │       │   ├── barber2.cur
│   │   │       │   ├── barber3.cur
│   │   │       │   ├── barber4.cur
│   │   │       │   ├── barber5.cur
│   │   │       │   ├── barber6.cur
│   │   │       │   ├── barber7.cur
│   │   │       │   ├── barber8.cur
│   │   │       │   ├── barber9.cur
│   │   │       │   └── buildcur.cmd
│   │   │       ├── coin/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── coin1.cur
│   │   │       │   ├── coin2.cur
│   │   │       │   ├── coin3.cur
│   │   │       │   ├── coin4.cur
│   │   │       │   ├── coin5.cur
│   │   │       │   ├── coin6.cur
│   │   │       │   ├── coin7.cur
│   │   │       │   ├── coin8.cur
│   │   │       │   └── coin9.cur
│   │   │       ├── counter/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── count1.cur
│   │   │       │   ├── count10.cur
│   │   │       │   ├── count11.cur
│   │   │       │   ├── count12.cur
│   │   │       │   ├── count13.cur
│   │   │       │   ├── count14.cur
│   │   │       │   ├── count15.cur
│   │   │       │   ├── count16.cur
│   │   │       │   ├── count17.cur
│   │   │       │   ├── count18.cur
│   │   │       │   ├── count19.cur
│   │   │       │   ├── count2.cur
│   │   │       │   ├── count20.cur
│   │   │       │   ├── count3.cur
│   │   │       │   ├── count4.cur
│   │   │       │   ├── count5.cur
│   │   │       │   ├── count6.cur
│   │   │       │   ├── count7.cur
│   │   │       │   ├── count8.cur
│   │   │       │   └── count9.cur
│   │   │       ├── drum/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── drum1.cur
│   │   │       │   ├── drum2.cur
│   │   │       │   ├── drum3.cur
│   │   │       │   └── drum4.cur
│   │   │       ├── fillitup/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── fill01.cur
│   │   │       │   ├── fill02.cur
│   │   │       │   ├── fill03.cur
│   │   │       │   ├── fill04.cur
│   │   │       │   ├── fill05.cur
│   │   │       │   ├── fill06.cur
│   │   │       │   ├── fill07.cur
│   │   │       │   ├── fill08.cur
│   │   │       │   ├── fill09.cur
│   │   │       │   ├── fill10.cur
│   │   │       │   ├── fill11.cur
│   │   │       │   ├── fill12.cur
│   │   │       │   ├── fill13.cur
│   │   │       │   ├── fill14.cur
│   │   │       │   ├── fill15.cur
│   │   │       │   ├── fill16.cur
│   │   │       │   ├── fill17.cur
│   │   │       │   ├── fill18.cur
│   │   │       │   └── fill19.cur
│   │   │       ├── hand/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── hand1.cur
│   │   │       │   ├── hand2.cur
│   │   │       │   ├── hand3.cur
│   │   │       │   └── hand4.cur
│   │   │       ├── horse/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── h01.cur
│   │   │       │   ├── h02.cur
│   │   │       │   ├── h03.cur
│   │   │       │   ├── h04.cur
│   │   │       │   ├── h05.cur
│   │   │       │   ├── h06.cur
│   │   │       │   ├── h07.cur
│   │   │       │   ├── h08.cur
│   │   │       │   ├── h09.cur
│   │   │       │   ├── h10.cur
│   │   │       │   ├── h11.cur
│   │   │       │   ├── h12.cur
│   │   │       │   ├── h13.cur
│   │   │       │   ├── h14.cur
│   │   │       │   ├── h15.cur
│   │   │       │   ├── h16.cur
│   │   │       │   ├── h17.cur
│   │   │       │   ├── h18.cur
│   │   │       │   ├── h19.cur
│   │   │       │   ├── h20.cur
│   │   │       │   ├── h21.cur
│   │   │       │   ├── h22.cur
│   │   │       │   ├── h23.cur
│   │   │       │   └── h24.cur
│   │   │       ├── hourglas/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── hrglss1.cur
│   │   │       │   ├── hrglss10.cur
│   │   │       │   ├── hrglss11.cur
│   │   │       │   ├── hrglss12.cur
│   │   │       │   ├── hrglss13.cur
│   │   │       │   ├── hrglss14.cur
│   │   │       │   ├── hrglss15.cur
│   │   │       │   ├── hrglss2.cur
│   │   │       │   ├── hrglss3.cur
│   │   │       │   ├── hrglss4.cur
│   │   │       │   ├── hrglss5.cur
│   │   │       │   ├── hrglss6.cur
│   │   │       │   ├── hrglss7.cur
│   │   │       │   ├── hrglss8.cur
│   │   │       │   └── hrglss9.cur
│   │   │       ├── metronom/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── metro01.cur
│   │   │       │   ├── metro02.cur
│   │   │       │   ├── metro03.cur
│   │   │       │   ├── metro04.cur
│   │   │       │   ├── metro05.cur
│   │   │       │   ├── metro06.cur
│   │   │       │   ├── metro07.cur
│   │   │       │   ├── metro08.cur
│   │   │       │   ├── metro09.cur
│   │   │       │   ├── metro10.cur
│   │   │       │   ├── metro11.cur
│   │   │       │   └── metro12.cur
│   │   │       ├── piano/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── piano1.cur
│   │   │       │   ├── piano2.cur
│   │   │       │   ├── piano3.cur
│   │   │       │   ├── piano4.cur
│   │   │       │   ├── piano5.cur
│   │   │       │   └── piano6.cur
│   │   │       ├── rainbow/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── normal.cur
│   │   │       │   ├── rainbo10.cur
│   │   │       │   ├── rainbo11.cur
│   │   │       │   ├── rainbo12.cur
│   │   │       │   ├── rainbow1.cur
│   │   │       │   ├── rainbow2.cur
│   │   │       │   ├── rainbow3.cur
│   │   │       │   ├── rainbow4.cur
│   │   │       │   ├── rainbow5.cur
│   │   │       │   ├── rainbow6.cur
│   │   │       │   ├── rainbow7.cur
│   │   │       │   ├── rainbow8.cur
│   │   │       │   └── rainbow9.cur
│   │   │       ├── raindrop/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── raindrp1.cur
│   │   │       │   ├── raindrp2.cur
│   │   │       │   ├── raindrp3.cur
│   │   │       │   ├── raindrp4.cur
│   │   │       │   ├── raindrp5.cur
│   │   │       │   └── raindrp6.cur
│   │   │       ├── sizenesw/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── siznesw1.cur
│   │   │       │   └── siznesw2.cur
│   │   │       ├── sizens/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── sizens1.cur
│   │   │       │   └── sizens2.cur
│   │   │       ├── sizenwse/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── siznwse1.cur
│   │   │       │   └── siznwse2.cur
│   │   │       ├── sizewe/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── sizewe1.cur
│   │   │       │   └── sizewe2.cur
│   │   │       ├── stopwtch/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── stopw1.cur
│   │   │       │   ├── stopw2.cur
│   │   │       │   ├── stopw3.cur
│   │   │       │   ├── stopw4.cur
│   │   │       │   ├── stopw5.cur
│   │   │       │   ├── stopw6.cur
│   │   │       │   ├── stopw7.cur
│   │   │       │   ├── stopw8.cur
│   │   │       │   └── stopw9.cur
│   │   │       ├── vanisher/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── vanish1.cur
│   │   │       │   ├── vanish2.cur
│   │   │       │   ├── vanish3.cur
│   │   │       │   ├── vanish4.cur
│   │   │       │   └── vanish5.cur
│   │   │       ├── wagtail/
│   │   │       │   ├── buildcur.cmd
│   │   │       │   ├── wagtail1.cur
│   │   │       │   ├── wagtail2.cur
│   │   │       │   ├── wagtail3.cur
│   │   │       │   ├── wagtail4.cur
│   │   │       │   ├── wagtail5.cur
│   │   │       │   ├── wagtail6.cur
│   │   │       │   └── wagtail7.cur
│   │   │       ├── 3dgarro.cur
│   │   │       ├── 3dgmove.cur
│   │   │       ├── 3dgnesw.cur
│   │   │       ├── 3dgno.cur
│   │   │       ├── 3dgns.cur
│   │   │       ├── 3dgnwse.cur
│   │   │       ├── 3dgwe.cur
│   │   │       ├── 3dsmove.cur
│   │   │       ├── 3dsns.cur
│   │   │       ├── 3dsnwse.cur
│   │   │       ├── 3dwarro.cur
│   │   │       ├── 3dwmove.cur
│   │   │       ├── 3dwnesw.cur
│   │   │       ├── 3dwno.cur
│   │   │       ├── 3dwns.cur
│   │   │       ├── 3dwnwse.cur
│   │   │       ├── 3dwwe.cur
│   │   │       ├── anicur.doc
│   │   │       ├── appstar2.ani
│   │   │       ├── appstar3.ani
│   │   │       ├── appstart.ani
│   │   │       ├── appstart.cur
│   │   │       ├── banana.ani
│   │   │       ├── barber.ani
│   │   │       ├── buildall.cmd
│   │   │       ├── coin.ani
│   │   │       ├── counter.ani
│   │   │       ├── cross.cur
│   │   │       ├── dinosau2.ani
│   │   │       ├── dinosaur.ani
│   │   │       ├── drum.ani
│   │   │       ├── fillitup.ani
│   │   │       ├── hand.ani
│   │   │       ├── handapst.ani
│   │   │       ├── handnesw.ani
│   │   │       ├── handno.ani
│   │   │       ├── handns.ani
│   │   │       ├── handnwse.ani
│   │   │       ├── handwait.ani
│   │   │       ├── handwe.ani
│   │   │       ├── harrow.cur
│   │   │       ├── hcross.cur
│   │   │       ├── hibeam.cur
│   │   │       ├── hmove.cur
│   │   │       ├── hnesw.cur
│   │   │       ├── hnodrop.cur
│   │   │       ├── hns.cur
│   │   │       ├── hnwse.cur
│   │   │       ├── horse.ani
│   │   │       ├── hourgla2.ani
│   │   │       ├── hourgla3.ani
│   │   │       ├── hourglas.ani
│   │   │       ├── hourglas.cur
│   │   │       ├── hwe.cur
│   │   │       ├── lappstrt.cur
│   │   │       ├── larrow.cur
│   │   │       ├── lcross.cur
│   │   │       ├── libeam.cur
│   │   │       ├── lmove.cur
│   │   │       ├── lnesw.cur
│   │   │       ├── lnodrop.cur
│   │   │       ├── lns.cur
│   │   │       ├── lnwse.cur
│   │   │       ├── lwait.cur
│   │   │       ├── lwe.cur
│   │   │       ├── metronom.ani
│   │   │       ├── piano.ani
│   │   │       ├── rainbow.ani
│   │   │       ├── raindrop.ani
│   │   │       ├── sizenesw.ani
│   │   │       ├── sizens.ani
│   │   │       ├── sizenwse.ani
│   │   │       ├── sizewe.ani
│   │   │       ├── stopwtch.ani
│   │   │       ├── vanisher.ani
│   │   │       └── wagtail.ani
│   │   ├── drivers/
│   │   │   ├── add.c
│   │   │   ├── copy.c
│   │   │   ├── drivers.c
│   │   │   ├── drivers.def
│   │   │   ├── drivers.h
│   │   │   ├── drivers.ico
│   │   │   ├── drivers.rc
│   │   │   ├── drivers.rcv
│   │   │   ├── filecopy.c
│   │   │   ├── infparse.c
│   │   │   ├── install.c
│   │   │   ├── makefile
│   │   │   ├── mmdriver.c
│   │   │   ├── remove.c
│   │   │   ├── sources
│   │   │   ├── sulib.h
│   │   │   └── windowsshell.manifest
│   │   ├── h/
│   │   │   ├── cphelp.h
│   │   │   └── cplib.h
│   │   ├── joy/
│   │   │   ├── joy.def
│   │   │   ├── joy.ico
│   │   │   ├── joy.rc
│   │   │   ├── joy.rcv
│   │   │   ├── joybtn.ico
│   │   │   ├── joycal.c
│   │   │   ├── joycpl.c
│   │   │   ├── joycpl.h
│   │   │   ├── joyhelp.h
│   │   │   ├── joymisc.c
│   │   │   ├── joypov_d.ico
│   │   │   ├── joypov_g.ico
│   │   │   ├── joypov_l.ico
│   │   │   ├── joypov_n.ico
│   │   │   ├── joypov_r.ico
│   │   │   ├── joypov_u.ico
│   │   │   ├── joystick.ico
│   │   │   ├── joytest.c
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── rcids.h
│   │   │   └── sources
│   │   ├── midi/
│   │   │   ├── cparrow.c
│   │   │   ├── cparrow.h
│   │   │   ├── extern.h
│   │   │   ├── hack.h
│   │   │   ├── key.c
│   │   │   ├── lengths.c
│   │   │   ├── makefile
│   │   │   ├── map.c
│   │   │   ├── mapcopy.c
│   │   │   ├── midi.c
│   │   │   ├── midi.def
│   │   │   ├── midi.h
│   │   │   ├── midi.ico
│   │   │   ├── midi.rc
│   │   │   ├── midi.rcv
│   │   │   ├── midimap.c
│   │   │   ├── midimap.cfg
│   │   │   ├── midimap.h
│   │   │   ├── patch.c
│   │   │   ├── preclude.h
│   │   │   ├── propbox.c
│   │   │   ├── readme.1st
│   │   │   ├── readme.txt
│   │   │   ├── setup.c
│   │   │   └── sources
│   │   ├── mmsys/
│   │   │   ├── add.c
│   │   │   ├── advaudio.cpp
│   │   │   ├── advaudio.h
│   │   │   ├── advmmfld.ico
│   │   │   ├── amp.ico
│   │   │   ├── app.ico
│   │   │   ├── appsnds.ico
│   │   │   ├── asound.ico
│   │   │   ├── audiocom.ico
│   │   │   ├── avideo.ico
│   │   │   ├── blank.ico
│   │   │   ├── calib01.ico
│   │   │   ├── calib02.ico
│   │   │   ├── calib03.ico
│   │   │   ├── calib04.ico
│   │   │   ├── cdaudio.c
│   │   │   ├── cdaudio.ico
│   │   │   ├── class.c
│   │   │   ├── copy.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── defbrand.bmp
│   │   │   ├── desktop.inx
│   │   │   ├── dib.c
│   │   │   ├── dispfram.c
│   │   │   ├── dmidi.ico
│   │   │   ├── dmproppg.c
│   │   │   ├── draw.h
│   │   │   ├── drivecd.ico
│   │   │   ├── drivers.c
│   │   │   ├── drivers.h
│   │   │   ├── dslevel.cpp
│   │   │   ├── dslevel.h
│   │   │   ├── dsound.ico
│   │   │   ├── dvideo.ico
│   │   │   ├── effects.cpp
│   │   │   ├── filecopy.c
│   │   │   ├── filecopy.h
│   │   │   ├── gfxui.cpp
│   │   │   ├── gfxui.h
│   │   │   ├── gs.ico
│   │   │   ├── headphon.bmp
│   │   │   ├── helpid.h
│   │   │   ├── idf.h
│   │   │   ├── idf.ico
│   │   │   ├── idfnsel.ico
│   │   │   ├── idfsel.ico
│   │   │   ├── infparse.c
│   │   │   ├── install.c
│   │   │   ├── install.h
│   │   │   ├── joy.ico
│   │   │   ├── joybtn.ico
│   │   │   ├── joypov_d.ico
│   │   │   ├── joypov_g.ico
│   │   │   ├── joypov_l.ico
│   │   │   ├── joypov_n.ico
│   │   │   ├── joypov_r.ico
│   │   │   ├── joypov_u.ico
│   │   │   ├── joystick.ico
│   │   │   ├── keys.ico
│   │   │   ├── keystero.bmp
│   │   │   ├── lapmono.bmp
│   │   │   ├── lapstero.bmp
│   │   │   ├── legcyinf.c
│   │   │   ├── makefile
│   │   │   ├── medctrls.ico
│   │   │   ├── medhelp.h
│   │   │   ├── microp.ico
│   │   │   ├── micspk.ico
│   │   │   ├── midi.c
│   │   │   ├── midi.h
│   │   │   ├── midi.ico
│   │   │   ├── midichan.ico
│   │   │   ├── mididrvr.ico
│   │   │   ├── midiinst.ico
│   │   │   ├── midiwiz.bmp
│   │   │   ├── mixctrls.ico
│   │   │   ├── mixdrvr.ico
│   │   │   ├── mm.ico
│   │   │   ├── mmcpl.c
│   │   │   ├── mmcpl.h
│   │   │   ├── mmdebug.h
│   │   │   ├── mmdevldr.h
│   │   │   ├── mmdriver.c
│   │   │   ├── mmfold.ico
│   │   │   ├── mmse.c
│   │   │   ├── mmse.rc
│   │   │   ├── mmse.rcv
│   │   │   ├── mmse.reg
│   │   │   ├── mmsys.def
│   │   │   ├── mntrmnt.bmp
│   │   │   ├── mntrstnd.bmp
│   │   │   ├── mntrstro.bmp
│   │   │   ├── monitor.bmp
│   │   │   ├── msacm.ico
│   │   │   ├── msacmcpl.c
│   │   │   ├── multchan.c
│   │   │   ├── multchan.h
│   │   │   ├── mute.ico
│   │   │   ├── mutedown.ico
│   │   │   ├── mutespkr.ico
│   │   │   ├── muteup.ico
│   │   │   ├── mwiz.bmp
│   │   │   ├── newexe.h
│   │   │   ├── nospeak.bmp
│   │   │   ├── perfpage.cpp
│   │   │   ├── perfpage.h
│   │   │   ├── play.bmp
│   │   │   ├── playback.ico
│   │   │   ├── prog.ico
│   │   │   ├── psh.reg
│   │   │   ├── quadphon.bmp
│   │   │   ├── rcids.h
│   │   │   ├── record.ico
│   │   │   ├── remove.c
│   │   │   ├── roland.bmp
│   │   │   ├── roland.cpp
│   │   │   ├── roland.h
│   │   │   ├── scheme.c
│   │   │   ├── sndfile.c
│   │   │   ├── sndsel.c
│   │   │   ├── sound.bmp
│   │   │   ├── sound.c
│   │   │   ├── sound.h
│   │   │   ├── sources
│   │   │   ├── speaker.ico
│   │   │   ├── speakers.cpp
│   │   │   ├── speakers.h
│   │   │   ├── sterodsk.bmp
│   │   │   ├── stop.bmp
│   │   │   ├── subobj.h
│   │   │   ├── sulib.h
│   │   │   ├── surr51.bmp
│   │   │   ├── surr71.bmp
│   │   │   ├── surround.bmp
│   │   │   ├── syssound.ico
│   │   │   ├── systrayp.h
│   │   │   ├── trayvol.c
│   │   │   ├── trayvol.h
│   │   │   ├── utils.c
│   │   │   ├── utils.h
│   │   │   ├── video.c
│   │   │   ├── video.ico
│   │   │   ├── videocom.ico
│   │   │   ├── voicecpl.c
│   │   │   ├── vol.ico
│   │   │   ├── vol2.ico
│   │   │   ├── voldown.ico
│   │   │   ├── volspkr.bmp
│   │   │   ├── volume.c
│   │   │   ├── volume.h
│   │   │   ├── volume.ico
│   │   │   ├── volume2.ico
│   │   │   ├── volup.ico
│   │   │   ├── wavedrvr.ico
│   │   │   └── windowsshell.manifest
│   │   ├── mmsys_5.1/
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mmsys.idl
│   │   │   │   └── sources
│   │   │   ├── src/
│   │   │   │   ├── res/
│   │   │   │   │   ├── app.js
│   │   │   │   │   ├── error.htm
│   │   │   │   │   ├── hardwaretasks.htm
│   │   │   │   │   ├── headphon.bmp
│   │   │   │   │   ├── help.htm
│   │   │   │   │   ├── home.htm
│   │   │   │   │   ├── keystero.bmp
│   │   │   │   │   ├── lapmono.bmp
│   │   │   │   │   ├── lapstero.bmp
│   │   │   │   │   ├── main.htm
│   │   │   │   │   ├── main.js
│   │   │   │   │   ├── mainframe.htm
│   │   │   │   │   ├── mmsys.bmp
│   │   │   │   │   ├── mmsys.css
│   │   │   │   │   ├── mmsys.hta
│   │   │   │   │   ├── mntrmnt.bmp
│   │   │   │   │   ├── mntrstnd.bmp
│   │   │   │   │   ├── mntrstro.bmp
│   │   │   │   │   ├── pageback.bmp
│   │   │   │   │   ├── quadphon.bmp
│   │   │   │   │   ├── scheme.htm
│   │   │   │   │   ├── schemetasks.htm
│   │   │   │   │   ├── sound.ico
│   │   │   │   │   ├── speakers.htm
│   │   │   │   │   ├── status.htm
│   │   │   │   │   ├── sterodsk.bmp
│   │   │   │   │   ├── strings.xml
│   │   │   │   │   ├── surr51.bmp
│   │   │   │   │   ├── surround.bmp
│   │   │   │   │   ├── toolbar.htm
│   │   │   │   │   └── volume.htm
│   │   │   │   ├── barf.h
│   │   │   │   ├── directsound.cpp
│   │   │   │   ├── directsound.h
│   │   │   │   ├── hardware.cpp
│   │   │   │   ├── hardware.h
│   │   │   │   ├── hardware.rgs
│   │   │   │   ├── makefile
│   │   │   │   ├── mixers.cpp
│   │   │   │   ├── mixers.h
│   │   │   │   ├── mixers.rgs
│   │   │   │   ├── mmdebug.h
│   │   │   │   ├── mmsys.cpp
│   │   │   │   ├── mmsys.def
│   │   │   │   ├── mmsys.rc
│   │   │   │   ├── mmsysps.def
│   │   │   │   ├── mmsysps.mk
│   │   │   │   ├── mmutil.cpp
│   │   │   │   ├── mmutil.h
│   │   │   │   ├── preferreddevices.cpp
│   │   │   │   ├── preferreddevices.h
│   │   │   │   ├── preferreddevices.rgs
│   │   │   │   ├── resource.h
│   │   │   │   ├── schemes.cpp
│   │   │   │   ├── schemes.h
│   │   │   │   ├── schemes.rgs
│   │   │   │   ├── sharedconst.h
│   │   │   │   ├── sources
│   │   │   │   ├── speakertype.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── vc/
│   │   │   │   ├── mmsys.dsp
│   │   │   │   └── readme.txt
│   │   │   └── dirs
│   │   ├── multimed/
│   │   │   ├── makefile
│   │   │   ├── multimed.c
│   │   │   ├── multimed.def
│   │   │   ├── multimed.h
│   │   │   ├── multimed.rc
│   │   │   ├── multimed.rcv
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── profile/
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── names.c
│   │   │   ├── profile.c
│   │   │   ├── profile.def
│   │   │   ├── profile.h
│   │   │   ├── profile.ico
│   │   │   ├── profile.rc
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── schemes/
│   │   │   ├── cursors.c
│   │   │   ├── cursors.def
│   │   │   ├── cursors.h
│   │   │   ├── cursors.ico
│   │   │   ├── cursors.rc
│   │   │   ├── cursors.res
│   │   │   ├── dialogs.dlg
│   │   │   ├── dialogs.h
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── scrnsave/
│   │   │   ├── bezier/
│   │   │   │   ├── bezdlg.dlg
│   │   │   │   ├── bezdlg.h
│   │   │   │   ├── bezier.def
│   │   │   │   ├── bezier.ico
│   │   │   │   ├── bezier.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── ssbezier.c
│   │   │   │   ├── strings.h
│   │   │   │   ├── winbez.pts
│   │   │   │   └── windowsshell.manifest
│   │   │   ├── common/
│   │   │   │   ├── scrnsave/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── scrnsavw/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── comstrin.h
│   │   │   │   ├── dirs
│   │   │   │   ├── scrnsave.c
│   │   │   │   ├── scrnsave.def
│   │   │   │   ├── scrnsave.manifest
│   │   │   │   ├── scrnsave.rc
│   │   │   │   ├── scrnsave.rcv
│   │   │   │   └── strings.rc
│   │   │   ├── d3dsaver/
│   │   │   │   ├── d3dsaver.cpp
│   │   │   │   ├── d3dsaver.doc
│   │   │   │   ├── d3dsaver.h
│   │   │   │   ├── dxutil.cpp
│   │   │   │   ├── dxutil.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── default/
│   │   │   │   ├── idlewild.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── scrnsave.c
│   │   │   │   ├── scrnsave.def
│   │   │   │   ├── scrnsave.rc
│   │   │   │   ├── sources
│   │   │   │   └── strings.h
│   │   │   ├── dolphin/
│   │   │   │   ├── cursor1.cur
│   │   │   │   ├── d3dapp.cpp
│   │   │   │   ├── d3dapp.h
│   │   │   │   ├── d3denum.cpp
│   │   │   │   ├── d3denum.h
│   │   │   │   ├── d3dfile.cpp
│   │   │   │   ├── d3dfile.h
│   │   │   │   ├── d3dframe.cpp
│   │   │   │   ├── d3dframe.h
│   │   │   │   ├── d3dframe.mak
│   │   │   │   ├── d3dframe.mdp
│   │   │   │   ├── d3dmath.cpp
│   │   │   │   ├── d3dmath.h
│   │   │   │   ├── d3dres.h
│   │   │   │   ├── d3dtextr.cpp
│   │   │   │   ├── d3dtextr.h
│   │   │   │   ├── d3dutil.cpp
│   │   │   │   ├── d3dutil.h
│   │   │   │   ├── directx.ico
│   │   │   │   ├── dolphin.bmp
│   │   │   │   ├── dolphin.cpp
│   │   │   │   ├── dolphin.x
│   │   │   │   ├── dolphin_group.x
│   │   │   │   ├── dolphmain.cpp
│   │   │   │   ├── dxinit.cpp
│   │   │   │   ├── dxsvr.h
│   │   │   │   ├── fish.cpp
│   │   │   │   ├── fish.h
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── guids.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── regist.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── seafloor.bmp
│   │   │   │   ├── seafloor.x
│   │   │   │   ├── sealife.h
│   │   │   │   ├── sources
│   │   │   │   ├── ssdolphins.def
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── texture.cpp
│   │   │   │   ├── trace.cpp
│   │   │   │   └── winmain.rc
│   │   │   ├── flowerbox/
│   │   │   │   ├── app.ico
│   │   │   │   ├── flowerbox.cpp
│   │   │   │   ├── flowerbox.dsp
│   │   │   │   ├── flowerbox.dsw
│   │   │   │   ├── flowerbox.h
│   │   │   │   ├── flowerbox.manifest
│   │   │   │   ├── flowerbox.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── flyingobjects/
│   │   │   │   ├── app.ico
│   │   │   │   ├── default.jpg
│   │   │   │   ├── flatflag.dds
│   │   │   │   ├── flyingobjects.cpp
│   │   │   │   ├── flyingobjects.dsp
│   │   │   │   ├── flyingobjects.dsw
│   │   │   │   ├── flyingobjects.h
│   │   │   │   ├── flyingobjects.manifest
│   │   │   │   ├── flyingobjects.rc
│   │   │   │   ├── gendrop.cpp
│   │   │   │   ├── genexpld.cpp
│   │   │   │   ├── genlem.cpp
│   │   │   │   ├── genstrip.cpp
│   │   │   │   ├── gentex.cpp
│   │   │   │   ├── genwin.cpp
│   │   │   │   ├── genwin2.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── math.cpp
│   │   │   │   ├── mesh.cpp
│   │   │   │   ├── mesh.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── texture.cpp
│   │   │   │   ├── texture.h
│   │   │   │   ├── winlogo.bmp
│   │   │   │   └── winlogo.png
│   │   │   ├── logon/
│   │   │   │   ├── embedded.bmp
│   │   │   │   ├── generic.def
│   │   │   │   ├── generic.rc
│   │   │   │   ├── logon.c
│   │   │   │   ├── logon.h
│   │   │   │   ├── logon.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── sas.bmp
│   │   │   │   ├── scrnsave.manifest
│   │   │   │   ├── sources
│   │   │   │   ├── welcome.ico
│   │   │   │   ├── win32ads.bmp
│   │   │   │   ├── win32dtc.bmp
│   │   │   │   ├── win32per.bmp
│   │   │   │   ├── win32pro.bmp
│   │   │   │   ├── win32srv.bmp
│   │   │   │   ├── win64ads.bmp
│   │   │   │   ├── win64dtc.bmp
│   │   │   │   ├── win64pro.bmp
│   │   │   │   └── win64srv.bmp
│   │   │   ├── marquee/
│   │   │   │   ├── makefile
│   │   │   │   ├── marquee.def
│   │   │   │   ├── marquee.dlg
│   │   │   │   ├── marquee.h
│   │   │   │   ├── marquee.ico
│   │   │   │   ├── marquee.rc
│   │   │   │   ├── scrnsave.manifest
│   │   │   │   ├── sources
│   │   │   │   ├── ssmarque.c
│   │   │   │   └── strings.h
│   │   │   ├── museum/
│   │   │   │   ├── res/
│   │   │   │   │   ├── ceiling.bmp
│   │   │   │   │   ├── floor.bmp
│   │   │   │   │   ├── frame.bmp
│   │   │   │   │   ├── powersocket.bmp
│   │   │   │   │   ├── rug.bmp
│   │   │   │   │   ├── toeguard.bmp
│   │   │   │   │   └── walls.bmp
│   │   │   │   ├── cameramove.cpp
│   │   │   │   ├── cameramove.h
│   │   │   │   ├── config.cpp
│   │   │   │   ├── config.h
│   │   │   │   ├── cursor1.cur
│   │   │   │   ├── d3dfont.cpp
│   │   │   │   ├── d3dfont.h
│   │   │   │   ├── directx.ico
│   │   │   │   ├── main.cpp
│   │   │   │   ├── main.h
│   │   │   │   ├── makefile
│   │   │   │   ├── museum.dsp
│   │   │   │   ├── museum.manifest
│   │   │   │   ├── notes.txt
│   │   │   │   ├── object.cpp
│   │   │   │   ├── object.h
│   │   │   │   ├── painting.cpp
│   │   │   │   ├── painting.h
│   │   │   │   ├── pictures.cpp
│   │   │   │   ├── pictures.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── room.cpp
│   │   │   │   ├── room.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── texture.cpp
│   │   │   │   ├── texture.h
│   │   │   │   ├── util.cpp
│   │   │   │   └── util.h
│   │   │   ├── mystify/
│   │   │   │   ├── makefile
│   │   │   │   ├── mystify.def
│   │   │   │   ├── mystify.dlg
│   │   │   │   ├── mystify.ico
│   │   │   │   ├── mystify.rc
│   │   │   │   ├── scrnsave.manifest
│   │   │   │   ├── sources
│   │   │   │   ├── ssmyst.c
│   │   │   │   └── strings.h
│   │   │   ├── pipes/
│   │   │   │   ├── app.ico
│   │   │   │   ├── eval.cpp
│   │   │   │   ├── eval.h
│   │   │   │   ├── fpipe.cpp
│   │   │   │   ├── fpipe.h
│   │   │   │   ├── fstate.cpp
│   │   │   │   ├── fstate.h
│   │   │   │   ├── makefile
│   │   │   │   ├── material.cpp
│   │   │   │   ├── node.cpp
│   │   │   │   ├── node.h
│   │   │   │   ├── npipe.cpp
│   │   │   │   ├── npipe.h
│   │   │   │   ├── nstate.cpp
│   │   │   │   ├── nstate.h
│   │   │   │   ├── objects.cpp
│   │   │   │   ├── objects.h
│   │   │   │   ├── pipe.cpp
│   │   │   │   ├── pipe.h
│   │   │   │   ├── pipes.cpp
│   │   │   │   ├── pipes.dsp
│   │   │   │   ├── pipes.dsw
│   │   │   │   ├── pipes.h
│   │   │   │   ├── pipes.manifest
│   │   │   │   ├── pipes.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── state.cpp
│   │   │   │   ├── state.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── stripe.bmp
│   │   │   │   ├── view.cpp
│   │   │   │   ├── view.h
│   │   │   │   ├── xc.cpp
│   │   │   │   └── xc.h
│   │   │   ├── stars/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── ssstars.c
│   │   │   │   ├── stars.def
│   │   │   │   ├── stars.dlg
│   │   │   │   ├── stars.ico
│   │   │   │   ├── stars.rc
│   │   │   │   ├── strings.h
│   │   │   │   └── windowsshell.manifest
│   │   │   ├── swoosh/
│   │   │   │   ├── app.ico
│   │   │   │   ├── blob.bmp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── swoosh.cpp
│   │   │   │   ├── swoosh.dsp
│   │   │   │   ├── swoosh.dsw
│   │   │   │   ├── swoosh.h
│   │   │   │   ├── swoosh.manifest
│   │   │   │   └── swoosh.rc
│   │   │   ├── swrast/
│   │   │   │   └── obj/
│   │   │   │       └── amd64/
│   │   │   │           ├── d3d8rgb.lib
│   │   │   │           └── d3d8rgbd.lib
│   │   │   ├── text3d/
│   │   │   │   ├── app.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── spheremap.bmp
│   │   │   │   ├── spheremap.jpg
│   │   │   │   ├── text3d.cpp
│   │   │   │   ├── text3d.dsp
│   │   │   │   ├── text3d.dsw
│   │   │   │   ├── text3d.h
│   │   │   │   ├── text3d.manifest
│   │   │   │   ├── text3d.rc
│   │   │   │   ├── texture.bmp
│   │   │   │   └── texture.jpg
│   │   │   ├── black16.scr
│   │   │   ├── dirs
│   │   │   └── scrnsave.scr
│   │   ├── sound/
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── snd.c
│   │   │   ├── snd.def
│   │   │   ├── snd.h
│   │   │   ├── snd.ico
│   │   │   ├── snd.rc
│   │   │   ├── snd.rcv
│   │   │   ├── sound.def
│   │   │   ├── sound.ico
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── t1instal/
│   │   │   ├── atmpfm.c
│   │   │   ├── builder.c
│   │   │   ├── builder.h
│   │   │   ├── charstr.c
│   │   │   ├── charstr.h
│   │   │   ├── encoding.c
│   │   │   ├── encoding.h
│   │   │   ├── errors.c
│   │   │   ├── fileio.h
│   │   │   ├── freader.c
│   │   │   ├── freader.h
│   │   │   ├── fvscodes.h
│   │   │   ├── fwriter.c
│   │   │   ├── fwriter.h
│   │   │   ├── hints.c
│   │   │   ├── hints.h
│   │   │   ├── makefil0
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── makepfm.c
│   │   │   ├── makepfm.h
│   │   │   ├── metrics.h
│   │   │   ├── mreader.c
│   │   │   ├── mreader.h
│   │   │   ├── pfb.c
│   │   │   ├── pfb.h
│   │   │   ├── pfm.c
│   │   │   ├── pfm.h
│   │   │   ├── safemem.h
│   │   │   ├── sources
│   │   │   ├── t1instal.c
│   │   │   ├── t1instal.def
│   │   │   ├── t1instal.doc
│   │   │   ├── t1instal.h
│   │   │   ├── t1instal.ini
│   │   │   ├── t1instal.rc
│   │   │   ├── t1local.h
│   │   │   ├── t1msg.mc
│   │   │   ├── t1parser.c
│   │   │   ├── t1parser.h
│   │   │   ├── testt1.c
│   │   │   ├── titott.c
│   │   │   ├── titott.h
│   │   │   ├── trans.c
│   │   │   ├── trans.h
│   │   │   ├── trig.c
│   │   │   ├── trig.h
│   │   │   ├── ttprog.c
│   │   │   ├── ttprog.h
│   │   │   ├── types.h
│   │   │   ├── version.h
│   │   │   ├── version.rc
│   │   │   └── winio.c
│   │   ├── ups/
│   │   │   ├── arrow.c
│   │   │   ├── cphelp.h
│   │   │   ├── cpl.c
│   │   │   ├── makefile
│   │   │   ├── memutil.c
│   │   │   ├── sources
│   │   │   ├── ups.c
│   │   │   ├── ups.def
│   │   │   ├── ups.dlg
│   │   │   ├── ups.h
│   │   │   ├── ups.ico
│   │   │   ├── upsres.rc
│   │   │   └── windowsshell.manifest
│   │   ├── control.hlp
│   │   ├── ctlini.txt
│   │   └── dirs
│   ├── convgrp/
│   │   ├── convgrp.c
│   │   ├── convgrp.h
│   │   ├── convgrp.rc
│   │   ├── makefile
│   │   └── sources
│   ├── cpls/
│   │   ├── access/
│   │   │   ├── res/
│   │   │   │   ├── access.ico
│   │   │   │   └── access.rcv
│   │   │   ├── access.c
│   │   │   ├── access.def
│   │   │   ├── access.h
│   │   │   ├── access.rc
│   │   │   ├── access.rcv
│   │   │   ├── acchelp.h
│   │   │   ├── accrare.c
│   │   │   ├── display.c
│   │   │   ├── fltrkeys.c
│   │   │   ├── general.c
│   │   │   ├── keybd.c
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── mouse.c
│   │   │   ├── notes.txt
│   │   │   ├── reg.c
│   │   │   ├── resource.h
│   │   │   ├── serlkey.c
│   │   │   ├── sound.c
│   │   │   ├── sources
│   │   │   ├── stkykey.c
│   │   │   ├── tgglkeys.c
│   │   │   └── windowsshell.manifest
│   │   ├── alertpg/
│   │   │   ├── alertpg.c
│   │   │   ├── alertpg.def
│   │   │   ├── alertpg.h
│   │   │   ├── alertpg.ico
│   │   │   ├── alertpg.rc
│   │   │   ├── id.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── windowsshell.manifest
│   │   ├── batmeter/
│   │   │   ├── test/
│   │   │   │   ├── bmtest.aps
│   │   │   │   ├── bmtest.c
│   │   │   │   ├── bmtest.def
│   │   │   │   ├── bmtest.ico
│   │   │   │   ├── bmtest.ini
│   │   │   │   ├── bmtest.rc
│   │   │   │   ├── bmtresid.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── batico16.bmp
│   │   │   ├── batmeter.c
│   │   │   ├── batmeter.inc
│   │   │   ├── batmeter.rc
│   │   │   ├── batmeter.rcv
│   │   │   ├── batmeter.src
│   │   │   ├── batstate.c
│   │   │   ├── batticos.bmp
│   │   │   ├── bmresid.h
│   │   │   ├── details.c
│   │   │   ├── dirs
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   └── windowsshell.manifest
│   │   ├── batt/
│   │   │   ├── batt.def
│   │   │   ├── batt.rc
│   │   │   ├── battery.ico
│   │   │   ├── ci.c
│   │   │   ├── makefile
│   │   │   ├── proj.h
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   └── windowsshell.manifest
│   │   ├── intl/
│   │   │   ├── advdlg.c
│   │   │   ├── curdlg.c
│   │   │   ├── datedlg.c
│   │   │   ├── intl.c
│   │   │   ├── intl.def
│   │   │   ├── intl.h
│   │   │   ├── intl.ico
│   │   │   ├── intl.manifest
│   │   │   ├── intl.rc
│   │   │   ├── intlhlp.h
│   │   │   ├── langdlg.c
│   │   │   ├── makefile
│   │   │   ├── maxvals.h
│   │   │   ├── numdlg.c
│   │   │   ├── regdlg.c
│   │   │   ├── sortdlg.c
│   │   │   ├── sources
│   │   │   ├── timedlg.c
│   │   │   ├── util.c
│   │   │   └── util.h
│   │   ├── main/
│   │   │   ├── admfldsh.ico
│   │   │   ├── applet.h
│   │   │   ├── cplext.h
│   │   │   ├── dblclk.ico
│   │   │   ├── delay.ico
│   │   │   ├── drvaplet.c
│   │   │   ├── drvaplet.h
│   │   │   ├── fake.c
│   │   │   ├── fntfldsh.ico
│   │   │   ├── jacknbox.avi
│   │   │   ├── keybd.c
│   │   │   ├── keybd.ico
│   │   │   ├── keybdspd.c
│   │   │   ├── main.c
│   │   │   ├── main.def
│   │   │   ├── main.h
│   │   │   ├── main.rc
│   │   │   ├── makefile
│   │   │   ├── mouse.bmp
│   │   │   ├── mouse.c
│   │   │   ├── mouse.ico
│   │   │   ├── mousebut.c
│   │   │   ├── mousectl.c
│   │   │   ├── mousectl.h
│   │   │   ├── mousehlp.h
│   │   │   ├── mousemov.c
│   │   │   ├── mouseptr.c
│   │   │   ├── prtfldsh.ico
│   │   │   ├── pt02.ico
│   │   │   ├── pt03.ico
│   │   │   ├── pt04.ico
│   │   │   ├── rc.h
│   │   │   ├── repeat.ico
│   │   │   ├── sglclk.ico
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   ├── util.h
│   │   │   └── windowsshell.manifest
│   │   ├── ports/
│   │   │   ├── advandlg.c
│   │   │   ├── comdb.c
│   │   │   ├── makefile
│   │   │   ├── msports.def
│   │   │   ├── pnpports.def
│   │   │   ├── pnpports.htm
│   │   │   ├── ports.c
│   │   │   ├── ports.h
│   │   │   ├── ports.ico
│   │   │   ├── ports.rc
│   │   │   ├── ports.rc2
│   │   │   ├── portstr.h
│   │   │   ├── pp.c
│   │   │   ├── pp.h
│   │   │   ├── pp_lpt.c
│   │   │   ├── pp_lpt.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── sources.ddk
│   │   │   ├── util.c
│   │   │   └── windowsshell.manifest
│   │   ├── powercfg/
│   │   │   ├── ups/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── apcabout.c
│   │   │   │   ├── apcabout.h
│   │   │   │   ├── dirs
│   │   │   │   ├── regdefs.h
│   │   │   │   ├── shellext.reg
│   │   │   │   ├── sources.inc
│   │   │   │   ├── ups.ico
│   │   │   │   ├── upsapplet.cpp
│   │   │   │   ├── upsapplet.def
│   │   │   │   ├── upsapplet.h
│   │   │   │   ├── upscommon.c
│   │   │   │   ├── upscommon.h
│   │   │   │   ├── upsconfig.c
│   │   │   │   ├── upsconfig.h
│   │   │   │   ├── upscustom.c
│   │   │   │   ├── upscustom.h
│   │   │   │   ├── upsinfo.c
│   │   │   │   ├── upsinfo.h
│   │   │   │   ├── upsreg.c
│   │   │   │   ├── upsreg.h
│   │   │   │   ├── upsselect.c
│   │   │   │   ├── upsselect.h
│   │   │   │   ├── upstab.c
│   │   │   │   └── upstab.h
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── alarm.c
│   │   │   ├── batmtrcf.c
│   │   │   ├── batt.ico
│   │   │   ├── dirs
│   │   │   ├── getset.c
│   │   │   ├── hibernat.c
│   │   │   ├── hibernate.ico
│   │   │   ├── makefile
│   │   │   ├── ntapm.c
│   │   │   ├── ntapm.h
│   │   │   ├── plug.ico
│   │   │   ├── powercfg.c
│   │   │   ├── powercfg.h
│   │   │   ├── powercfg.inc
│   │   │   ├── powercfg.rc
│   │   │   ├── powercfg.rcv
│   │   │   ├── powercfg.src
│   │   │   ├── prshthlp.c
│   │   │   ├── pwrmn_cs.h
│   │   │   ├── pwrmng.ico
│   │   │   ├── pwrresid.h
│   │   │   ├── pwrschem.c
│   │   │   ├── pwrswtch.c
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   └── windowsshell.manifest
│   │   ├── powrprof/
│   │   │   ├── inf/
│   │   │   │   ├── makefile
│   │   │   │   ├── makeinf.c
│   │   │   │   ├── makeinf.rc
│   │   │   │   ├── readme.txt
│   │   │   │   └── sources
│   │   │   ├── ini/
│   │   │   │   ├── del.ini
│   │   │   │   ├── makefile
│   │   │   │   ├── makeini.c
│   │   │   │   ├── makeini.rc
│   │   │   │   ├── readme.txt
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   ├── powersft.inf
│   │   │   │   ├── powersys.inf
│   │   │   │   └── sources
│   │   │   ├── abandonpolicy.cmd
│   │   │   ├── ads.csv
│   │   │   ├── debug.c
│   │   │   ├── defaults.csv
│   │   │   ├── dirs
│   │   │   ├── dtc.csv
│   │   │   ├── generatepolicy.cmd
│   │   │   ├── makefile
│   │   │   ├── merge.c
│   │   │   ├── modifypolicy.cmd
│   │   │   ├── parse.c
│   │   │   ├── parse.h
│   │   │   ├── per.csv
│   │   │   ├── policy.xls
│   │   │   ├── powrprof.c
│   │   │   ├── powrprof.def
│   │   │   ├── powrprof.rc
│   │   │   ├── powrprof.rcv
│   │   │   ├── pro.csv
│   │   │   ├── reghelp.c
│   │   │   ├── reghelp.h
│   │   │   ├── sources.inc
│   │   │   └── srv.csv
│   │   ├── usb/
│   │   │   ├── bandpage.cpp
│   │   │   ├── bandpage.h
│   │   │   ├── bndwidth.cpp
│   │   │   ├── cpl.cpp
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── entry.cpp
│   │   │   ├── enumfail.cpp
│   │   │   ├── fuelbar.cpp
│   │   │   ├── fuelbar.h
│   │   │   ├── genpage.cpp
│   │   │   ├── itemenum.cpp
│   │   │   ├── itemfind.cpp
│   │   │   ├── itemfind.h
│   │   │   ├── legacy.cpp
│   │   │   ├── makefile
│   │   │   ├── nested.cpp
│   │   │   ├── ovrcurnt.cpp
│   │   │   ├── power.cpp
│   │   │   ├── powrpage.cpp
│   │   │   ├── powrpage.h
│   │   │   ├── proppage.cpp
│   │   │   ├── proppage.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── split.cur
│   │   │   ├── str.h
│   │   │   ├── usb.ico
│   │   │   ├── usbapp.h
│   │   │   ├── usbinfo.cpp
│   │   │   ├── usbitem.cpp
│   │   │   ├── usbitem.h
│   │   │   ├── usbpopup.cpp
│   │   │   ├── usbpopup.h
│   │   │   ├── usbui.def
│   │   │   ├── usbui.rc
│   │   │   ├── usbuidll.rcv
│   │   │   ├── usbutil.cpp
│   │   │   ├── usbutil.h
│   │   │   ├── vec.h
│   │   │   └── windowsshell.manifest
│   │   └── dirs
│   ├── dskquota/
│   │   ├── common/
│   │   │   ├── alloc.cpp
│   │   │   ├── alloc.h
│   │   │   ├── autoptr.h
│   │   │   ├── bitset.cpp
│   │   │   ├── bitset.h
│   │   │   ├── carray.h
│   │   │   ├── common.rc
│   │   │   ├── dblnul.cpp
│   │   │   ├── dblnul.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── debugp.h
│   │   │   ├── eventlog.cpp
│   │   │   ├── eventlog.h
│   │   │   ├── except.cpp
│   │   │   ├── except.h
│   │   │   ├── guidsp.h
│   │   │   ├── makefile
│   │   │   ├── mapfile.cpp
│   │   │   ├── mapfile.h
│   │   │   ├── msg.mc
│   │   │   ├── ntds.cpp
│   │   │   ├── ntds.h
│   │   │   ├── pathstr.cpp
│   │   │   ├── pathstr.h
│   │   │   ├── pch.h
│   │   │   ├── policy.cpp
│   │   │   ├── policy.h
│   │   │   ├── private.h
│   │   │   ├── registry.cpp
│   │   │   ├── registry.h
│   │   │   ├── regstr.h
│   │   │   ├── resource.h
│   │   │   ├── shellinc.h
│   │   │   ├── sources
│   │   │   ├── strclass.cpp
│   │   │   ├── strclass.h
│   │   │   ├── thdsync.cpp
│   │   │   ├── thdsync.h
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── xbytes.cpp
│   │   │   └── xbytes.h
│   │   ├── control/
│   │   │   ├── alloc.cpp
│   │   │   ├── connect.cpp
│   │   │   ├── connect.h
│   │   │   ├── control.cpp
│   │   │   ├── control.h
│   │   │   ├── dispatch.idl
│   │   │   ├── dskquota.cpp
│   │   │   ├── dskquota.def
│   │   │   ├── dskquota.rc
│   │   │   ├── dskquota.rcv
│   │   │   ├── factory.cpp
│   │   │   ├── factory.h
│   │   │   ├── fsobject.cpp
│   │   │   ├── fsobject.h
│   │   │   ├── makefile
│   │   │   ├── oadisp.cpp
│   │   │   ├── oadisp.h
│   │   │   ├── pch.h
│   │   │   ├── selfreg.inf
│   │   │   ├── sidcache.cpp
│   │   │   ├── sidcache.h
│   │   │   ├── sidname.cpp
│   │   │   ├── sidname.h
│   │   │   ├── sources
│   │   │   ├── user.cpp
│   │   │   ├── user.h
│   │   │   ├── userbat.cpp
│   │   │   ├── userbat.h
│   │   │   ├── userenum.cpp
│   │   │   └── userenum.h
│   │   ├── doc/
│   │   │   └── control.txt
│   │   ├── scripting/
│   │   │   └── dskquota.vbs
│   │   ├── ui/
│   │   │   ├── adusrdlg.cpp
│   │   │   ├── adusrdlg.h
│   │   │   ├── alloc.cpp
│   │   │   ├── details.cpp
│   │   │   ├── details.h
│   │   │   ├── dskquoui.cpp
│   │   │   ├── dskquoui.def
│   │   │   ├── dskquoui.manifest
│   │   │   ├── dskquoui.rc
│   │   │   ├── dskquoui.rcv
│   │   │   ├── dynarray.cpp
│   │   │   ├── dynarray.h
│   │   │   ├── extinit.cpp
│   │   │   ├── extinit.h
│   │   │   ├── factory.cpp
│   │   │   ├── factory.h
│   │   │   ├── format.cpp
│   │   │   ├── format.h
│   │   │   ├── makefile
│   │   │   ├── muser.ico
│   │   │   ├── okbubble.ico
│   │   │   ├── ownerdlg.cpp
│   │   │   ├── ownerdlg.h
│   │   │   ├── ownerlst.cpp
│   │   │   ├── ownerlst.h
│   │   │   ├── pch.h
│   │   │   ├── progress.cpp
│   │   │   ├── progress.h
│   │   │   ├── prshtext.cpp
│   │   │   ├── prshtext.h
│   │   │   ├── quota.ico
│   │   │   ├── quota_op.ico
│   │   │   ├── resource.h
│   │   │   ├── selfreg.inf
│   │   │   ├── snapin.cpp
│   │   │   ├── snapin.h
│   │   │   ├── sources
│   │   │   ├── traffic.avi
│   │   │   ├── traffic.bmp
│   │   │   ├── trafficg.bmp
│   │   │   ├── trafficr.bmp
│   │   │   ├── trafficy.bmp
│   │   │   ├── uihelp.h
│   │   │   ├── uiutils.cpp
│   │   │   ├── uiutils.h
│   │   │   ├── undo.cpp
│   │   │   ├── undo.h
│   │   │   ├── user.ico
│   │   │   ├── userprop.cpp
│   │   │   ├── userprop.h
│   │   │   ├── volprop.cpp
│   │   │   ├── volprop.h
│   │   │   ├── warnerr.ico
│   │   │   ├── yntoall.cpp
│   │   │   └── yntoall.h
│   │   ├── watchdog/
│   │   │   ├── action.cpp
│   │   │   ├── action.h
│   │   │   ├── dskquowd.cpp
│   │   │   ├── dskquowd.def
│   │   │   ├── dskquowd.rc
│   │   │   ├── dskquowd.rcv
│   │   │   ├── history.cpp
│   │   │   ├── history.h
│   │   │   ├── makefile
│   │   │   ├── mapisend.cpp
│   │   │   ├── mapisend.h
│   │   │   ├── policy.cpp
│   │   │   ├── policy.h
│   │   │   ├── precomp.hxx
│   │   │   ├── profile.cpp
│   │   │   ├── profile.h
│   │   │   ├── quota.ico
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stats.cpp
│   │   │   ├── stats.h
│   │   │   ├── volume.cpp
│   │   │   ├── volume.h
│   │   │   ├── voluser.cpp
│   │   │   ├── voluser.h
│   │   │   ├── watchdog.cpp
│   │   │   └── watchdog.h
│   │   ├── dirs
│   │   └── files.txt
│   ├── encrypt/
│   │   ├── res/
│   │   │   └── efsadu.rc2
│   │   ├── efsadu.cpp
│   │   ├── efsadu.def
│   │   ├── efsadu.h
│   │   ├── efsadu.rc
│   │   ├── efsui.h
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── userlist.cpp
│   │   ├── userlist.h
│   │   ├── users.cpp
│   │   └── users.h
│   ├── ep/
│   │   ├── aboutwep/
│   │   │   ├── about.c
│   │   │   ├── about.def
│   │   │   ├── aboutbaw.bmp
│   │   │   ├── aboutclr.bmp
│   │   │   ├── aboutclr.rle
│   │   │   ├── aboutwep
│   │   │   ├── aboutwep.def
│   │   │   ├── makefile
│   │   │   ├── notes.txt
│   │   │   ├── res.h
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── carddll/
│   │   │   ├── dibs/
│   │   │   │   ├── 286386a.dib
│   │   │   │   ├── 286386b.dib
│   │   │   │   ├── abrobot1.dib
│   │   │   │   ├── abrobot2.dib
│   │   │   │   ├── aflipe1.dib
│   │   │   │   ├── aflipe2.dib
│   │   │   │   ├── akstl1.dib
│   │   │   │   ├── aslime1.dib
│   │   │   │   ├── aslime2.dib
│   │   │   │   ├── back.dib
│   │   │   │   ├── bbear.dib
│   │   │   │   ├── bcard.dib
│   │   │   │   ├── bfish.dib
│   │   │   │   ├── bghatch.dib
│   │   │   │   ├── bkvine.dib
│   │   │   │   ├── blvine.dib
│   │   │   │   ├── brobot.dib
│   │   │   │   ├── car.dib
│   │   │   │   ├── cfish.dib
│   │   │   │   ├── cl10.dib
│   │   │   │   ├── cl2.dib
│   │   │   │   ├── cl3.dib
│   │   │   │   ├── cl4.dib
│   │   │   │   ├── cl5.dib
│   │   │   │   ├── cl6.dib
│   │   │   │   ├── cl7.dib
│   │   │   │   ├── cl8.dib
│   │   │   │   ├── cl9.dib
│   │   │   │   ├── cla.dib
│   │   │   │   ├── clj.dib
│   │   │   │   ├── clk.dib
│   │   │   │   ├── clouds.dib
│   │   │   │   ├── clq.dib
│   │   │   │   ├── crystal.dib
│   │   │   │   ├── dij.dib
│   │   │   │   ├── diq.dib
│   │   │   │   ├── dm10.dib
│   │   │   │   ├── dm2.dib
│   │   │   │   ├── dm3.dib
│   │   │   │   ├── dm4.dib
│   │   │   │   ├── dm5.dib
│   │   │   │   ├── dm6.dib
│   │   │   │   ├── dm7.dib
│   │   │   │   ├── dm8.dib
│   │   │   │   ├── dm9.dib
│   │   │   │   ├── dma.dib
│   │   │   │   ├── dmj.dib
│   │   │   │   ├── dmk.dib
│   │   │   │   ├── dmq.dib
│   │   │   │   ├── fish.dib
│   │   │   │   ├── foo.dib
│   │   │   │   ├── frog.dib
│   │   │   │   ├── ghost.dib
│   │   │   │   ├── ht10.dib
│   │   │   │   ├── ht2.dib
│   │   │   │   ├── ht3.dib
│   │   │   │   ├── ht4.dib
│   │   │   │   ├── ht5.dib
│   │   │   │   ├── ht6.dib
│   │   │   │   ├── ht7.dib
│   │   │   │   ├── ht8.dib
│   │   │   │   ├── ht9.dib
│   │   │   │   ├── hta.dib
│   │   │   │   ├── htj.dib
│   │   │   │   ├── htk.dib
│   │   │   │   ├── htq.dib
│   │   │   │   ├── krazkstl.dib
│   │   │   │   ├── moon.dib
│   │   │   │   ├── o.dib
│   │   │   │   ├── paradise.dib
│   │   │   │   ├── plaid.dib
│   │   │   │   ├── purple.dib
│   │   │   │   ├── rbear.dib
│   │   │   │   ├── rbhatch.dib
│   │   │   │   ├── reddesertmoon.dib
│   │   │   │   ├── rose.dib
│   │   │   │   ├── sanflipe.dib
│   │   │   │   ├── shell.dib
│   │   │   │   ├── slime.dib
│   │   │   │   ├── slimeup.dib
│   │   │   │   ├── sp10.dib
│   │   │   │   ├── sp2.dib
│   │   │   │   ├── sp3.dib
│   │   │   │   ├── sp4.dib
│   │   │   │   ├── sp5.dib
│   │   │   │   ├── sp6.dib
│   │   │   │   ├── sp7.dib
│   │   │   │   ├── sp8.dib
│   │   │   │   ├── sp9.dib
│   │   │   │   ├── spa.dib
│   │   │   │   ├── space.dib
│   │   │   │   ├── spj.dib
│   │   │   │   ├── spk.dib
│   │   │   │   ├── spq.dib
│   │   │   │   ├── stripes.dib
│   │   │   │   ├── wbear.dib
│   │   │   │   ├── wrobot.dib
│   │   │   │   ├── x.dib
│   │   │   │   └── yfish.dib
│   │   │   ├── back.h
│   │   │   ├── cards.c
│   │   │   ├── cards.def
│   │   │   ├── cards.h
│   │   │   ├── cards.rch
│   │   │   ├── cdt.h
│   │   │   ├── crd.h
│   │   │   ├── debug.h
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   └── std.h
│   │   ├── cruel/
│   │   │   ├── help/
│   │   │   │   ├── blkarow.bmp
│   │   │   │   ├── blkdiam.bmp
│   │   │   │   ├── bull.bmp
│   │   │   │   ├── cruel.hpj
│   │   │   │   ├── cruel.rtf
│   │   │   │   └── smbull.bmp
│   │   │   ├── cruel
│   │   │   ├── cruel.c
│   │   │   ├── cruel.dlg
│   │   │   ├── cruel.h
│   │   │   ├── cruel.hlp
│   │   │   ├── cruel.ico
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── freecell/
│   │   │   ├── dialog.c
│   │   │   ├── display.c
│   │   │   ├── down.cur
│   │   │   ├── freecell.c
│   │   │   ├── freecell.def
│   │   │   ├── freecell.h
│   │   │   ├── freecell.hlp
│   │   │   ├── freecell.ico
│   │   │   ├── freecell.manifest
│   │   │   ├── freecell.rc
│   │   │   ├── freecons.h
│   │   │   ├── game.c
│   │   │   ├── game2.c
│   │   │   ├── glide.c
│   │   │   ├── king.bmp
│   │   │   ├── kingl.bmp
│   │   │   ├── kings.bmp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── transfer.c
│   │   ├── golf/
│   │   │   ├── help/
│   │   │   │   ├── blkarow.bmp
│   │   │   │   ├── blkdiam.bmp
│   │   │   │   ├── bull.bmp
│   │   │   │   ├── golf.hpj
│   │   │   │   ├── golf.rtf
│   │   │   │   └── smbull.bmp
│   │   │   ├── golf
│   │   │   ├── golf.c
│   │   │   ├── golf.dlg
│   │   │   ├── golf.h
│   │   │   ├── golf.hlp
│   │   │   ├── golf.ico
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── idlewild/
│   │   │   ├── dropout/
│   │   │   │   ├── dropout.c
│   │   │   │   ├── dropout.def
│   │   │   │   ├── makefile
│   │   │   │   ├── nulwep.c
│   │   │   │   └── sources
│   │   │   ├── firework/
│   │   │   │   ├── firework.c
│   │   │   │   ├── firework.def
│   │   │   │   ├── makefile
│   │   │   │   ├── nulwep.c
│   │   │   │   └── sources
│   │   │   ├── help/
│   │   │   │   ├── blkarow.bmp
│   │   │   │   ├── blkdiam.bmp
│   │   │   │   ├── idlewild.hpj
│   │   │   │   └── idlewild.rtf
│   │   │   ├── idlewild/
│   │   │   │   ├── delay.dlg
│   │   │   │   ├── idlewild.c
│   │   │   │   ├── makefile
│   │   │   │   ├── res.rc
│   │   │   │   ├── sos.ico
│   │   │   │   └── sources
│   │   │   ├── library/
│   │   │   │   ├── iwlib.def
│   │   │   │   ├── library.c
│   │   │   │   ├── makefile
│   │   │   │   ├── rnd.c
│   │   │   │   └── sources
│   │   │   ├── life/
│   │   │   │   ├── life.c
│   │   │   │   ├── life.def
│   │   │   │   ├── makefile
│   │   │   │   ├── nulwep.c
│   │   │   │   └── sources
│   │   │   ├── lines/
│   │   │   │   ├── lines.c
│   │   │   │   ├── lines.def
│   │   │   │   ├── makefile
│   │   │   │   ├── nulwep.c
│   │   │   │   └── sources
│   │   │   ├── shuffle/
│   │   │   │   ├── makefile
│   │   │   │   ├── nulwep.c
│   │   │   │   ├── shuffle.c
│   │   │   │   ├── shuffle.def
│   │   │   │   └── sources
│   │   │   ├── stars/
│   │   │   │   ├── makefile
│   │   │   │   ├── nulwep.c
│   │   │   │   ├── res.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stars.c
│   │   │   │   └── stars.def
│   │   │   ├── wipe/
│   │   │   │   ├── makefile
│   │   │   │   ├── nulwep.c
│   │   │   │   ├── sources
│   │   │   │   ├── wipe.c
│   │   │   │   └── wipe.def
│   │   │   ├── dirs
│   │   │   ├── scrapp.h
│   │   │   ├── scrsave.h
│   │   │   └── std.h
│   │   ├── oldtp/
│   │   │   ├── autumn.bmp
│   │   │   ├── autumnbw.bmp
│   │   │   ├── bam1.bmp
│   │   │   ├── bam1bw.bmp
│   │   │   ├── bam2.bmp
│   │   │   ├── bam2bw.bmp
│   │   │   ├── bam3.bmp
│   │   │   ├── bam3bw.bmp
│   │   │   ├── bam4.bmp
│   │   │   ├── bam4bw.bmp
│   │   │   ├── bam5.bmp
│   │   │   ├── bam5bw.bmp
│   │   │   ├── bam6.bmp
│   │   │   ├── bam6bw.bmp
│   │   │   ├── bam7.bmp
│   │   │   ├── bam7bw.bmp
│   │   │   ├── bam8.bmp
│   │   │   ├── bam8bw.bmp
│   │   │   ├── bam9.bmp
│   │   │   ├── bam9bw.bmp
│   │   │   ├── bamboo.bmp
│   │   │   ├── bamboobw.bmp
│   │   │   ├── blibbet.bmp
│   │   │   ├── blibbetb.bmp
│   │   │   ├── chung.bmp
│   │   │   ├── chungbw.bmp
│   │   │   ├── crak1.bmp
│   │   │   ├── crak1bw.bmp
│   │   │   ├── crak2.bmp
│   │   │   ├── crak2bw.bmp
│   │   │   ├── crak3.bmp
│   │   │   ├── crak3bw.bmp
│   │   │   ├── crak4.bmp
│   │   │   ├── crak4bw.bmp
│   │   │   ├── crak5.bmp
│   │   │   ├── crak5bw.bmp
│   │   │   ├── crak6.bmp
│   │   │   ├── crak6bw.bmp
│   │   │   ├── crak7.bmp
│   │   │   ├── crak7bw.bmp
│   │   │   ├── crak8.bmp
│   │   │   ├── crak8bw.bmp
│   │   │   ├── crak9.bmp
│   │   │   ├── crak9bw.bmp
│   │   │   ├── dot1.bmp
│   │   │   ├── dot1bw.bmp
│   │   │   ├── dot2.bmp
│   │   │   ├── dot2bw.bmp
│   │   │   ├── dot3.bmp
│   │   │   ├── dot3bw.bmp
│   │   │   ├── dot4.bmp
│   │   │   ├── dot4bw.bmp
│   │   │   ├── dot5.bmp
│   │   │   ├── dot5bw.bmp
│   │   │   ├── dot6.bmp
│   │   │   ├── dot6bw.bmp
│   │   │   ├── dot7.bmp
│   │   │   ├── dot7bw.bmp
│   │   │   ├── dot8.bmp
│   │   │   ├── dot8bw.bmp
│   │   │   ├── dot9.bmp
│   │   │   ├── dot9bw.bmp
│   │   │   ├── east.bmp
│   │   │   ├── fat.bmp
│   │   │   ├── fatbw.bmp
│   │   │   ├── makefile
│   │   │   ├── mum.bmp
│   │   │   ├── mumbw.bmp
│   │   │   ├── north.bmp
│   │   │   ├── orchid.bmp
│   │   │   ├── orchidbw.bmp
│   │   │   ├── plum.bmp
│   │   │   ├── plumbw.bmp
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   ├── south.bmp
│   │   │   ├── spring.bmp
│   │   │   ├── springbw.bmp
│   │   │   ├── summer.bmp
│   │   │   ├── summerbw.bmp
│   │   │   ├── taipei.c
│   │   │   ├── tp.bmp
│   │   │   ├── tp.h
│   │   │   ├── tp.ico
│   │   │   ├── tp.txt
│   │   │   ├── west.bmp
│   │   │   ├── white.bmp
│   │   │   ├── winter.bmp
│   │   │   └── winterbw.bmp
│   │   ├── pegged/
│   │   │   ├── help/
│   │   │   │   ├── blkarow.bmp
│   │   │   │   ├── blkdiam.bmp
│   │   │   │   ├── bull.bmp
│   │   │   │   ├── hole.bmp
│   │   │   │   ├── peg.bmp
│   │   │   │   ├── pegged.hpj
│   │   │   │   ├── pegged.rtf
│   │   │   │   ├── pinwheel.bmp
│   │   │   │   ├── square.bmp
│   │   │   │   └── wall.bmp
│   │   │   ├── makefile
│   │   │   ├── pegged
│   │   │   ├── pegged.c
│   │   │   ├── pegged.h
│   │   │   ├── pegged.hlp
│   │   │   ├── pegged.ico
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── snake/
│   │   │   ├── bmp/
│   │   │   │   ├── apple.bmp
│   │   │   │   ├── applebw.bmp
│   │   │   │   ├── ball.bmp
│   │   │   │   ├── ballbw.bmp
│   │   │   │   ├── blks.bmp
│   │   │   │   ├── blksbw.bmp
│   │   │   │   ├── levels.bmp
│   │   │   │   ├── num.bmp
│   │   │   │   ├── snake.bmp
│   │   │   │   ├── snake.ico
│   │   │   │   ├── snakebw.bmp
│   │   │   │   ├── wall.bmp
│   │   │   │   └── wallbw.bmp
│   │   │   ├── blk.c
│   │   │   ├── blk.h
│   │   │   ├── context.h
│   │   │   ├── grafix.c
│   │   │   ├── grafix.h
│   │   │   ├── level.dlg
│   │   │   ├── makefile
│   │   │   ├── menu.inc
│   │   │   ├── pref.c
│   │   │   ├── pref.h
│   │   │   ├── res.h
│   │   │   ├── res.rc
│   │   │   ├── rtns.c
│   │   │   ├── rtns.h
│   │   │   ├── snake
│   │   │   ├── snake.c
│   │   │   ├── snake.def
│   │   │   ├── snake.h
│   │   │   ├── snake.hpj
│   │   │   ├── sound.c
│   │   │   ├── sound.h
│   │   │   ├── sources
│   │   │   ├── strings.inc
│   │   │   ├── util.c
│   │   │   └── util.h
│   │   ├── taipei/
│   │   │   └── makefile
│   │   ├── tetris/
│   │   │   └── makefile
│   │   ├── tictac/
│   │   │   ├── bmp/
│   │   │   │   ├── balls.bmp
│   │   │   │   ├── ballsbw.bmp
│   │   │   │   ├── dunce.ico
│   │   │   │   ├── genius.ico
│   │   │   │   ├── tic2.ico
│   │   │   │   ├── tic3.ico
│   │   │   │   └── tic4.ico
│   │   │   ├── help/
│   │   │   │   ├── blkarow.bmp
│   │   │   │   ├── blkdiam.bmp
│   │   │   │   ├── bull.bmp
│   │   │   │   ├── tic.hpj
│   │   │   │   └── tic.rtf
│   │   │   ├── context.h
│   │   │   ├── grafix.c
│   │   │   ├── grafix.h
│   │   │   ├── main.h
│   │   │   ├── makefile
│   │   │   ├── menu.inc
│   │   │   ├── pref.c
│   │   │   ├── pref.dlg
│   │   │   ├── pref.h
│   │   │   ├── res.h
│   │   │   ├── res.rc
│   │   │   ├── rtns.c
│   │   │   ├── rtns.h
│   │   │   ├── sound.c
│   │   │   ├── sound.h
│   │   │   ├── sources
│   │   │   ├── strings.inc
│   │   │   ├── tbls.inc
│   │   │   ├── tic.hpj
│   │   │   ├── tictac.c
│   │   │   ├── util.c
│   │   │   └── util.h
│   │   ├── winmine/
│   │   │   ├── bmp/
│   │   │   │   ├── blocks.bmp
│   │   │   │   ├── blocksbw.bmp
│   │   │   │   ├── button.bmp
│   │   │   │   ├── buttonbw.bmp
│   │   │   │   ├── explode.wav
│   │   │   │   ├── led.bmp
│   │   │   │   ├── ledbw.bmp
│   │   │   │   ├── tick.wav
│   │   │   │   ├── win.wav
│   │   │   │   └── winmine.ico
│   │   │   ├── help/
│   │   │   │   ├── aftbs.bmp
│   │   │   │   ├── aftbsm.bmp
│   │   │   │   ├── befbs.bmp
│   │   │   │   ├── befbsm.bmp
│   │   │   │   ├── blank.bmp
│   │   │   │   ├── blkarow.bmp
│   │   │   │   ├── blkdiam.bmp
│   │   │   │   ├── bull.bmp
│   │   │   │   ├── covered.bmp
│   │   │   │   ├── knowmine.bmp
│   │   │   │   ├── marked.bmp
│   │   │   │   ├── mine.bmp
│   │   │   │   ├── num.bmp
│   │   │   │   ├── number.bmp
│   │   │   │   ├── smbull.bmp
│   │   │   │   ├── winmine.hlp
│   │   │   │   ├── winmine.hpj
│   │   │   │   └── winmine.rtf
│   │   │   ├── context.h
│   │   │   ├── grafix.c
│   │   │   ├── grafix.h
│   │   │   ├── main.h
│   │   │   ├── makefile
│   │   │   ├── makefile.dos
│   │   │   ├── menu.inc
│   │   │   ├── mine.def
│   │   │   ├── pref.c
│   │   │   ├── pref.dlg
│   │   │   ├── pref.h
│   │   │   ├── res.h
│   │   │   ├── res.rc
│   │   │   ├── rtns.c
│   │   │   ├── rtns.h
│   │   │   ├── sound.c
│   │   │   ├── sound.h
│   │   │   ├── sources
│   │   │   ├── strings.inc
│   │   │   ├── util.c
│   │   │   ├── util.h
│   │   │   ├── winmine.c
│   │   │   ├── winmine.hpj
│   │   │   └── winmine.manifest
│   │   └── dirs
│   ├── fontfldr/
│   │   ├── fontext/
│   │   │   ├── bld/
│   │   │   │   ├── desktop.inx
│   │   │   │   ├── fontext.def
│   │   │   │   └── fontext.reg
│   │   │   ├── inc/
│   │   │   │   ├── cpanel.h
│   │   │   │   ├── dbutl.h
│   │   │   │   ├── extinit.h
│   │   │   │   ├── extricon.h
│   │   │   │   ├── farray.ctt
│   │   │   │   ├── fdir.h
│   │   │   │   ├── fontcl.h
│   │   │   │   ├── fontdir.h
│   │   │   │   ├── fontext.h
│   │   │   │   ├── fontfile.h
│   │   │   │   ├── fontfldr.h
│   │   │   │   ├── fonthelp.h
│   │   │   │   ├── fontinfo.h
│   │   │   │   ├── fontlist.h
│   │   │   │   ├── fontman.h
│   │   │   │   ├── fontvect.h
│   │   │   │   ├── fontview.h
│   │   │   │   ├── fsnotify.h
│   │   │   │   ├── globals.h
│   │   │   │   ├── lstrfns.h
│   │   │   │   ├── mapsort.h
│   │   │   │   ├── oeminf.h
│   │   │   │   ├── panmap.h
│   │   │   │   ├── pnewexe.h
│   │   │   │   ├── priv.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── strtab.h
│   │   │   │   ├── t1.h
│   │   │   │   ├── ui.h
│   │   │   │   ├── vecttmpl.h
│   │   │   │   └── viewvect.h
│   │   │   ├── src/
│   │   │   │   ├── aodldgfb
│   │   │   │   ├── append.cpp
│   │   │   │   ├── cpsetup.cpp
│   │   │   │   ├── desktop.ini
│   │   │   │   ├── extinit.cpp
│   │   │   │   ├── extricon.cpp
│   │   │   │   ├── fdir.cpp
│   │   │   │   ├── fntflder.ico
│   │   │   │   ├── fonfont.ico
│   │   │   │   ├── fontcl.cpp
│   │   │   │   ├── fontext.cpp
│   │   │   │   ├── fontext.def
│   │   │   │   ├── fontext.manifest
│   │   │   │   ├── fontext.rc
│   │   │   │   ├── fontext.rcv
│   │   │   │   ├── fontfile.cpp
│   │   │   │   ├── fontlist.cpp
│   │   │   │   ├── fontman.cpp
│   │   │   │   ├── fontview.cpp
│   │   │   │   ├── fsnotify.cpp
│   │   │   │   ├── icon.ico
│   │   │   │   ├── il_large.bmp
│   │   │   │   ├── il_small.bmp
│   │   │   │   ├── instfls.cpp
│   │   │   │   ├── lstrfns.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── oeminf.cpp
│   │   │   │   ├── otfpfile.ico
│   │   │   │   ├── otftfile.ico
│   │   │   │   ├── pfiles.cpp
│   │   │   │   ├── pfont.cpp
│   │   │   │   ├── pinstall.cpp
│   │   │   │   ├── putil.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── strtab.cpp
│   │   │   │   ├── t1.cpp
│   │   │   │   ├── toolicon.bmp
│   │   │   │   ├── ttcfont.ico
│   │   │   │   ├── ttfont.ico
│   │   │   │   ├── type1.ico
│   │   │   │   └── uimsg.cpp
│   │   │   ├── t1instal/
│   │   │   │   ├── atmpfm.c
│   │   │   │   ├── builder.c
│   │   │   │   ├── builder.h
│   │   │   │   ├── charstr.c
│   │   │   │   ├── charstr.h
│   │   │   │   ├── encoding.c
│   │   │   │   ├── encoding.h
│   │   │   │   ├── errors.c
│   │   │   │   ├── fileio.h
│   │   │   │   ├── freader.c
│   │   │   │   ├── freader.h
│   │   │   │   ├── fvscodes.h
│   │   │   │   ├── fwriter.c
│   │   │   │   ├── fwriter.h
│   │   │   │   ├── hints.c
│   │   │   │   ├── hints.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makepfm.c
│   │   │   │   ├── makepfm.h
│   │   │   │   ├── metrics.h
│   │   │   │   ├── mreader.c
│   │   │   │   ├── mreader.h
│   │   │   │   ├── pfb.c
│   │   │   │   ├── pfb.h
│   │   │   │   ├── pfm.c
│   │   │   │   ├── pfm.h
│   │   │   │   ├── safemem.h
│   │   │   │   ├── sources
│   │   │   │   ├── t1instal.c
│   │   │   │   ├── t1instal.def
│   │   │   │   ├── t1instal.doc
│   │   │   │   ├── t1instal.h
│   │   │   │   ├── t1instal.ini
│   │   │   │   ├── t1instal.rc
│   │   │   │   ├── t1local.h
│   │   │   │   ├── t1msg.mc
│   │   │   │   ├── t1parser.c
│   │   │   │   ├── t1parser.h
│   │   │   │   ├── testt1.c
│   │   │   │   ├── titott.c
│   │   │   │   ├── titott.h
│   │   │   │   ├── trans.c
│   │   │   │   ├── trans.h
│   │   │   │   ├── trig.c
│   │   │   │   ├── trig.h
│   │   │   │   ├── ttprog.c
│   │   │   │   ├── ttprog.h
│   │   │   │   ├── types.h
│   │   │   │   ├── version.h
│   │   │   │   ├── version.rc
│   │   │   │   └── winio.c
│   │   │   ├── desktop.ini
│   │   │   ├── dirs
│   │   │   └── fonts.ini
│   │   ├── fontreg/
│   │   │   ├── fontreg.c
│   │   │   ├── fontreg.mk
│   │   │   ├── fontreg.rc
│   │   │   ├── makefile
│   │   │   └── ttf.h
│   │   ├── fontview/
│   │   │   ├── fmttools.c
│   │   │   ├── fontdefs.h
│   │   │   ├── fontview
│   │   │   ├── fontview.c
│   │   │   ├── fontview.def
│   │   │   ├── fontview.manifest
│   │   │   ├── fontview.rcv
│   │   │   ├── fvmsg.mc
│   │   │   ├── fvrc.h
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   └── ttdefs.h
│   │   ├── ole2map/
│   │   │   ├── elsepan.c
│   │   │   ├── elsepan.h
│   │   │   ├── elsetype.h
│   │   │   ├── elseuser.h
│   │   │   ├── makefile
│   │   │   ├── pan1ptbl.c
│   │   │   ├── pan1ptbl.h
│   │   │   ├── pan1ptbl.txt
│   │   │   ├── panmap.cpp
│   │   │   ├── panmap.def
│   │   │   ├── panmap.h
│   │   │   ├── panmap.mak
│   │   │   ├── panmap.rc
│   │   │   ├── panmap.reg
│   │   │   ├── panmap.rex
│   │   │   ├── sources
│   │   │   └── ver.rc
│   │   ├── desktop.ini
│   │   ├── dirs
│   │   ├── fonts.ini
│   │   └── fonts.inx
│   ├── games/
│   │   ├── mshearts/
│   │   │   ├── card.cpp
│   │   │   ├── card.h
│   │   │   ├── comp2.cpp
│   │   │   ├── computer.cpp
│   │   │   ├── computer.h
│   │   │   ├── dde.cpp
│   │   │   ├── dde.h
│   │   │   ├── ddecb.cpp
│   │   │   ├── debug.h
│   │   │   ├── dlg.cpp
│   │   │   ├── dlg.h
│   │   │   ├── glass.wav
│   │   │   ├── hearts.cpp
│   │   │   ├── hearts.dlg
│   │   │   ├── hearts.h
│   │   │   ├── hearts.ico
│   │   │   ├── hearts.manifest
│   │   │   ├── hearts.rc
│   │   │   ├── hearts.rcv
│   │   │   ├── hearts.src
│   │   │   ├── helpnum.h
│   │   │   ├── human.cpp
│   │   │   ├── lead.cpp
│   │   │   ├── main.cpp
│   │   │   ├── main.h
│   │   │   ├── main2.cpp
│   │   │   ├── makefile
│   │   │   ├── mshearts.dsp
│   │   │   ├── mshearts.dsw
│   │   │   ├── player.cpp
│   │   │   ├── player.h
│   │   │   ├── quote2.wav
│   │   │   ├── regentry.h
│   │   │   ├── resource.h
│   │   │   ├── sound.cpp
│   │   │   ├── sources
│   │   │   ├── timpani.wav
│   │   │   └── welcome.cpp
│   │   ├── reversi/
│   │   │   ├── blank.cur
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── rev.c
│   │   │   ├── reversi
│   │   │   ├── reversi.c
│   │   │   ├── reversi.def
│   │   │   ├── reversi.dlg
│   │   │   ├── reversi.h
│   │   │   ├── reversi.ico
│   │   │   └── sources
│   │   ├── sol/
│   │   │   ├── bmp/
│   │   │   │   ├── 286386a.dib
│   │   │   │   ├── 286386b.dib
│   │   │   │   ├── abrobot1.dib
│   │   │   │   ├── abrobot2.dib
│   │   │   │   ├── aflipe1.dib
│   │   │   │   ├── aflipe2.dib
│   │   │   │   ├── akstl1.dib
│   │   │   │   ├── aslime1.dib
│   │   │   │   ├── aslime2.dib
│   │   │   │   ├── back.dib
│   │   │   │   ├── bbear.dib
│   │   │   │   ├── bcard.dib
│   │   │   │   ├── bfish.dib
│   │   │   │   ├── bghatch.dib
│   │   │   │   ├── bkvine.dib
│   │   │   │   ├── blvine.dib
│   │   │   │   ├── brobot.dib
│   │   │   │   ├── cfish.dib
│   │   │   │   ├── cl10.dib
│   │   │   │   ├── cl2.dib
│   │   │   │   ├── cl3.dib
│   │   │   │   ├── cl4.dib
│   │   │   │   ├── cl5.dib
│   │   │   │   ├── cl6.dib
│   │   │   │   ├── cl7.dib
│   │   │   │   ├── cl8.dib
│   │   │   │   ├── cl9.dib
│   │   │   │   ├── cla.dib
│   │   │   │   ├── clj.dib
│   │   │   │   ├── clk.dib
│   │   │   │   ├── clq.dib
│   │   │   │   ├── dij.dib
│   │   │   │   ├── diq.dib
│   │   │   │   ├── dm10.dib
│   │   │   │   ├── dm2.dib
│   │   │   │   ├── dm3.dib
│   │   │   │   ├── dm4.dib
│   │   │   │   ├── dm5.dib
│   │   │   │   ├── dm6.dib
│   │   │   │   ├── dm7.dib
│   │   │   │   ├── dm8.dib
│   │   │   │   ├── dm9.dib
│   │   │   │   ├── dma.dib
│   │   │   │   ├── dmj.dib
│   │   │   │   ├── dmk.dib
│   │   │   │   ├── dmq.dib
│   │   │   │   ├── foo.dib
│   │   │   │   ├── ghost.dib
│   │   │   │   ├── ht10.dib
│   │   │   │   ├── ht2.dib
│   │   │   │   ├── ht3.dib
│   │   │   │   ├── ht4.dib
│   │   │   │   ├── ht5.dib
│   │   │   │   ├── ht6.dib
│   │   │   │   ├── ht7.dib
│   │   │   │   ├── ht8.dib
│   │   │   │   ├── ht9.dib
│   │   │   │   ├── hta.dib
│   │   │   │   ├── htj.dib
│   │   │   │   ├── htk.dib
│   │   │   │   ├── htq.dib
│   │   │   │   ├── krazkstl.dib
│   │   │   │   ├── o.dib
│   │   │   │   ├── rbear.dib
│   │   │   │   ├── rbhatch.dib
│   │   │   │   ├── rose.dib
│   │   │   │   ├── sanflipe.dib
│   │   │   │   ├── shell.dib
│   │   │   │   ├── slime.dib
│   │   │   │   ├── slimeup.dib
│   │   │   │   ├── sp10.dib
│   │   │   │   ├── sp2.dib
│   │   │   │   ├── sp3.dib
│   │   │   │   ├── sp4.dib
│   │   │   │   ├── sp5.dib
│   │   │   │   ├── sp6.dib
│   │   │   │   ├── sp7.dib
│   │   │   │   ├── sp8.dib
│   │   │   │   ├── sp9.dib
│   │   │   │   ├── spa.dib
│   │   │   │   ├── spj.dib
│   │   │   │   ├── spk.dib
│   │   │   │   ├── spq.dib
│   │   │   │   ├── wbear.dib
│   │   │   │   ├── wrobot.dib
│   │   │   │   ├── x.dib
│   │   │   │   └── yfish.dib
│   │   │   ├── assert.dlg
│   │   │   ├── assert.h
│   │   │   ├── back.c
│   │   │   ├── back.h
│   │   │   ├── cards.c
│   │   │   ├── cards.rc
│   │   │   ├── cards.rch
│   │   │   ├── cdt.h
│   │   │   ├── col.c
│   │   │   ├── col.h
│   │   │   ├── crd.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── game.c
│   │   │   ├── game.h
│   │   │   ├── gameno.dlg
│   │   │   ├── klond.c
│   │   │   ├── klond.h
│   │   │   ├── makefile
│   │   │   ├── makefile.dos
│   │   │   ├── marq.c
│   │   │   ├── sol.c
│   │   │   ├── sol.def
│   │   │   ├── sol.dlg
│   │   │   ├── sol.h
│   │   │   ├── sol.hlp
│   │   │   ├── sol.ic3
│   │   │   ├── sol.manifest
│   │   │   ├── sol_new.rc
│   │   │   ├── soldbg.def
│   │   │   ├── soldraw.h
│   │   │   ├── solid.h
│   │   │   ├── sources
│   │   │   ├── stat.c
│   │   │   ├── stat.h
│   │   │   ├── std.h
│   │   │   ├── undo.c
│   │   │   ├── undo.h
│   │   │   ├── util.c
│   │   │   └── winapp.txt
│   │   └── dirs
│   ├── grptoreg/
│   │   ├── grptoreg.c
│   │   ├── grptoreg.h
│   │   ├── grptoreg.rc
│   │   ├── makefile
│   │   ├── sec.h
│   │   ├── secdesc.c
│   │   ├── secdesc.h
│   │   ├── security.c
│   │   ├── security.h
│   │   ├── sources
│   │   ├── util.c
│   │   └── util.h
│   ├── inc/
│   │   ├── apperr.h
│   │   ├── apwizhlp.h
│   │   ├── o2base.hxx
│   │   ├── oledbshl.h
│   │   ├── uconvert.h
│   │   └── uniconv.h
│   ├── lmui/
│   │   ├── debug/
│   │   │   ├── assert.cxx
│   │   │   ├── debug.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── netobjs/
│   │   │   ├── fixes/
│   │   │   │   ├── ext.cxx
│   │   │   │   ├── ext.hxx
│   │   │   │   ├── pages.cxx
│   │   │   │   └── pages.hxx
│   │   │   ├── app.def
│   │   │   ├── app.rc
│   │   │   ├── app.rc2
│   │   │   ├── dllmain.cxx
│   │   │   ├── ext.cxx
│   │   │   ├── ext.hxx
│   │   │   ├── group.ico
│   │   │   ├── guids.h
│   │   │   ├── headers.hxx
│   │   │   ├── helpids.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── messages.mc
│   │   │   ├── network.ico
│   │   │   ├── ntlanui2.reg
│   │   │   ├── ole.cxx
│   │   │   ├── ole.hxx
│   │   │   ├── pages.cxx
│   │   │   ├── pages.hxx
│   │   │   ├── resource.h
│   │   │   ├── server.ico
│   │   │   ├── share.ico
│   │   │   ├── sources
│   │   │   ├── util.cxx
│   │   │   └── util.hxx
│   │   ├── ntshrui/
│   │   │   ├── acl.hxx
│   │   │   ├── api.cxx
│   │   │   ├── app.def
│   │   │   ├── app.rc
│   │   │   ├── app.rc2
│   │   │   ├── cache.cxx
│   │   │   ├── cache.hxx
│   │   │   ├── computer.ico
│   │   │   ├── copyhook.cxx
│   │   │   ├── copyhook.hxx
│   │   │   ├── critsec.hxx
│   │   │   ├── dlgbase.cxx
│   │   │   ├── dlgbase.hxx
│   │   │   ├── dlgnew.cxx
│   │   │   ├── dlgnew.hxx
│   │   │   ├── dlink.hxx
│   │   │   ├── dllmain.cxx
│   │   │   ├── dllmain.hxx
│   │   │   ├── filesvc.ico
│   │   │   ├── group.ico
│   │   │   ├── headers.hxx
│   │   │   ├── helpids.h
│   │   │   ├── info16.ico
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── messages.mc
│   │   │   ├── ntshrui.doc
│   │   │   ├── ntshrui.reg
│   │   │   ├── ole.cxx
│   │   │   ├── ole.hxx
│   │   │   ├── permpage.cxx
│   │   │   ├── permpage.h
│   │   │   ├── resource.h
│   │   │   ├── share.cxx
│   │   │   ├── share.hxx
│   │   │   ├── shell_ntshrui.manifest
│   │   │   ├── shrinfo.cxx
│   │   │   ├── shrinfo.hxx
│   │   │   ├── shrpage.cxx
│   │   │   ├── shrpage.hxx
│   │   │   ├── shrpage2.cxx
│   │   │   ├── shrpage2.hxx
│   │   │   ├── sources
│   │   │   ├── strhash.cxx
│   │   │   ├── strhash.hxx
│   │   │   ├── util.cxx
│   │   │   └── util.hxx
│   │   ├── shareui/
│   │   │   ├── acl.hxx
│   │   │   ├── allshare.ico
│   │   │   ├── app.def
│   │   │   ├── app.rc
│   │   │   ├── app.rc2
│   │   │   ├── dlgbase.cxx
│   │   │   ├── dlgbase.hxx
│   │   │   ├── dlgnew.cxx
│   │   │   ├── dlgnew.hxx
│   │   │   ├── dllmain.cxx
│   │   │   ├── dllmain.hxx
│   │   │   ├── dutil.cxx
│   │   │   ├── dutil.hxx
│   │   │   ├── enum.cxx
│   │   │   ├── enum.hxx
│   │   │   ├── guids.h
│   │   │   ├── headers.hxx
│   │   │   ├── helpids.h
│   │   │   ├── ipc.ico
│   │   │   ├── macshare.ico
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── menu.cxx
│   │   │   ├── menu.hxx
│   │   │   ├── menubg.cxx
│   │   │   ├── menubg.hxx
│   │   │   ├── menusp.cxx
│   │   │   ├── menusp.hxx
│   │   │   ├── menuutil.cxx
│   │   │   ├── menuutil.hxx
│   │   │   ├── messages.mc
│   │   │   ├── newshr.ico
│   │   │   ├── notes.txt
│   │   │   ├── nwshare.ico
│   │   │   ├── ole.cxx
│   │   │   ├── ole.hxx
│   │   │   ├── permpage.cxx
│   │   │   ├── pfolder.cxx
│   │   │   ├── pfolder.hxx
│   │   │   ├── rcomp.cxx
│   │   │   ├── rcomp.hxx
│   │   │   ├── resource.h
│   │   │   ├── sdetails.cxx
│   │   │   ├── sdetails.hxx
│   │   │   ├── sfolder.cxx
│   │   │   ├── sfolder.hxx
│   │   │   ├── share.ico
│   │   │   ├── shares.h
│   │   │   ├── shares.hxx
│   │   │   ├── shareui.inf
│   │   │   ├── shareui.reg
│   │   │   ├── shitemid.h
│   │   │   ├── shrfld.ico
│   │   │   ├── shrinfo.cxx
│   │   │   ├── shrinfo.hxx
│   │   │   ├── shrpage.cxx
│   │   │   ├── shrpage.hxx
│   │   │   ├── sources
│   │   │   ├── spec.txt
│   │   │   ├── util.cxx
│   │   │   ├── util.hxx
│   │   │   ├── xicon.cxx
│   │   │   └── xicon.hxx
│   │   ├── dirs
│   │   ├── readme.txt
│   │   └── shrspec.txt
│   ├── migrate/
│   │   ├── gradient.c
│   │   ├── makefile
│   │   ├── ocinst.cpp
│   │   ├── profile.c
│   │   ├── res.rc
│   │   ├── schemnt5.c
│   │   ├── shell.cpp
│   │   ├── shmcvt1.c
│   │   ├── shmgdefs.h
│   │   ├── shmgrate.c
│   │   └── sources
│   ├── pifmgr/
│   │   ├── dos01.ico
│   │   ├── dos02.ico
│   │   ├── dos03.ico
│   │   ├── dos04.ico
│   │   ├── dos05.ico
│   │   ├── dos06.ico
│   │   ├── dos07.ico
│   │   ├── dos08.ico
│   │   ├── dos09.ico
│   │   ├── dos10.ico
│   │   ├── dos11.ico
│   │   ├── dos12.ico
│   │   ├── dos13.ico
│   │   ├── dos14.ico
│   │   ├── dos15.ico
│   │   ├── dos16.ico
│   │   ├── dos17.ico
│   │   ├── dos18.ico
│   │   ├── dos19.ico
│   │   ├── dos20.ico
│   │   ├── dos21.ico
│   │   ├── dos22.ico
│   │   ├── dos23.ico
│   │   ├── dos24.ico
│   │   ├── dos25.ico
│   │   ├── dos26.ico
│   │   ├── dos27.ico
│   │   ├── dos28.ico
│   │   ├── dos29.ico
│   │   ├── dos30.ico
│   │   ├── dos31.ico
│   │   ├── dos32.ico
│   │   ├── dos33.ico
│   │   ├── dos34.ico
│   │   ├── dos35.ico
│   │   ├── dos36.ico
│   │   ├── dos37.ico
│   │   ├── makefile
│   │   ├── msdos.ico
│   │   ├── pifmgr.def
│   │   ├── pifmgr.rc
│   │   └── sources
│   ├── progman/
│   │   ├── icons/
│   │   │   ├── contain/
│   │   │   │   ├── brfcase.ico
│   │   │   │   ├── chest.ico
│   │   │   │   ├── door.ico
│   │   │   │   ├── exit.ico
│   │   │   │   ├── handbag.ico
│   │   │   │   ├── lenvel.ico
│   │   │   │   ├── mailbox.ico
│   │   │   │   ├── paperbag.ico
│   │   │   │   ├── safe.ico
│   │   │   │   ├── senvel.ico
│   │   │   │   └── tacklbox.ico
│   │   │   ├── hyper/
│   │   │   │   ├── alert.ico
│   │   │   │   ├── back.ico
│   │   │   │   ├── begin.ico
│   │   │   │   ├── car.ico
│   │   │   │   ├── darrow.ico
│   │   │   │   ├── end.ico
│   │   │   │   ├── exit.ico
│   │   │   │   ├── fastfwrd.ico
│   │   │   │   ├── forward.ico
│   │   │   │   ├── handl.ico
│   │   │   │   ├── handr.ico
│   │   │   │   ├── handstop.ico
│   │   │   │   ├── help.ico
│   │   │   │   ├── larrow.ico
│   │   │   │   ├── rarrow.ico
│   │   │   │   ├── record.ico
│   │   │   │   ├── rewinde.ico
│   │   │   │   ├── stop1.ico
│   │   │   │   ├── stop2.ico
│   │   │   │   └── uarrow.ico
│   │   │   └── objects/
│   │   │       ├── arttools.ico
│   │   │       ├── barchart.ico
│   │   │       ├── bunny.ico
│   │   │       ├── camera.ico
│   │   │       ├── cd.ico
│   │   │       ├── charts.ico
│   │   │       ├── clapbrd.ico
│   │   │       ├── draft.ico
│   │   │       ├── fancydoc.ico
│   │   │       ├── filmstrp.ico
│   │   │       ├── graph.ico
│   │   │       ├── hndshake.ico
│   │   │       ├── knife.ico
│   │   │       ├── letters.ico
│   │   │       ├── mona.ico
│   │   │       ├── monitor.ico
│   │   │       ├── music.ico
│   │   │       ├── news.ico
│   │   │       ├── phonbook.ico
│   │   │       ├── phone.ico
│   │   │       ├── plaindoc.ico
│   │   │       ├── remote.ico
│   │   │       ├── spredsht.ico
│   │   │       ├── sticky.ico
│   │   │       ├── tape.ico
│   │   │       └── typewrit.ico
│   │   ├── accesori.grp
│   │   ├── admin.grp
│   │   ├── bld.cmd
│   │   ├── common.ico
│   │   ├── convgrp.c
│   │   ├── convgrp.h
│   │   ├── games.grp
│   │   ├── hotkey.c
│   │   ├── main.grp
│   │   ├── makefile
│   │   ├── msdos.ico
│   │   ├── notify.c
│   │   ├── notify.h
│   │   ├── personal.ico
│   │   ├── pmcomm.ico
│   │   ├── pmcomman.c
│   │   ├── pmdata.ico
│   │   ├── pmdde.c
│   │   ├── pmdlg.h
│   │   ├── pmdlgs.c
│   │   ├── pmdos.c
│   │   ├── pmgroup.c
│   │   ├── pmgroup.ico
│   │   ├── pmgseg.c
│   │   ├── pmhelp.h
│   │   ├── pminit.c
│   │   ├── pmitem.ico
│   │   ├── pmreg.h
│   │   ├── pmsheet.ico
│   │   ├── pmword.ico
│   │   ├── pmwprocs.c
│   │   ├── progman.c
│   │   ├── progman.cnf
│   │   ├── progman.def
│   │   ├── progman.dlg
│   │   ├── progman.h
│   │   ├── progman.hlp
│   │   ├── progman.ico
│   │   ├── progman.prf
│   │   ├── progmn.rc
│   │   ├── sec.h
│   │   ├── secdesc.c
│   │   ├── secdesc.h
│   │   ├── security.c
│   │   ├── security.h
│   │   ├── shutdown.c
│   │   ├── shutdown.dlg
│   │   ├── shutdown.h
│   │   ├── sources
│   │   ├── startup.grp
│   │   ├── taskman.c
│   │   ├── taskman.h
│   │   ├── tools.grp
│   │   ├── towindow.cmd
│   │   ├── unicrt.c
│   │   ├── util.c
│   │   ├── util.h
│   │   ├── winapps.grp
│   │   ├── windows.ico
│   │   ├── winoldap.ico
│   │   ├── wow.grp
│   │   └── wow16.grp
│   ├── regedit.nt4/
│   │   ├── i386/
│   │   │   └── regedit.exe
│   │   ├── makefile
│   │   └── sources
│   ├── regwiz/
│   │   ├── include/
│   │   │   ├── atk_inet.h
│   │   │   ├── atk_ras.h
│   │   │   ├── atkinternet.h
│   │   │   ├── cbitmap.h
│   │   │   ├── cntryinf.h
│   │   │   ├── credits.h
│   │   │   ├── cregwiz.h
│   │   │   ├── cstattxt.h
│   │   │   ├── devcfg.h
│   │   │   ├── dialogs.h
│   │   │   ├── fe_util.h
│   │   │   ├── mcm.h
│   │   │   ├── mcx.h
│   │   │   ├── regpage.h
│   │   │   ├── regutil.h
│   │   │   ├── regwizmain.h
│   │   │   ├── rw_common.h
│   │   │   ├── rwpost.h
│   │   │   ├── rwwin95.h
│   │   │   ├── sudefs.h
│   │   │   ├── sysinv.h
│   │   │   └── version.h
│   │   ├── phbooklib/
│   │   │   ├── ccsv.cpp
│   │   │   ├── ccsv.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── misc.cpp
│   │   │   ├── misc.h
│   │   │   ├── pch.h
│   │   │   ├── pch.hpp
│   │   │   ├── ph.mak
│   │   │   ├── phbk.cpp
│   │   │   ├── phbk.h
│   │   │   ├── phbkex.h
│   │   │   ├── phbkrc.h
│   │   │   ├── rnaapi.cpp
│   │   │   ├── rnaapi.h
│   │   │   ├── sources
│   │   │   ├── sources_ud
│   │   │   ├── suapi.cpp
│   │   │   └── suapi.h
│   │   ├── regwiz/
│   │   │   ├── addr_fe.cpp
│   │   │   ├── addrdlg.cpp
│   │   │   ├── business.cpp
│   │   │   ├── cbitmap.cpp
│   │   │   ├── cntryinf.cpp
│   │   │   ├── cregwiz.cpp
│   │   │   ├── cstattxt.cpp
│   │   │   ├── dialscr.cpp
│   │   │   ├── exitdlg.cpp
│   │   │   ├── failscr.cpp
│   │   │   ├── fe_util.cpp
│   │   │   ├── finalscr.cpp
│   │   │   ├── home.cpp
│   │   │   ├── inetdlg.cpp
│   │   │   ├── informdlg.cpp
│   │   │   ├── invdlg.cpp
│   │   │   ├── makefile
│   │   │   ├── modem.cpp
│   │   │   ├── msgdlg.cpp
│   │   │   ├── name_fe.cpp
│   │   │   ├── namedlg.cpp
│   │   │   ├── pinvdlg.cpp
│   │   │   ├── pr_psswd.cpp
│   │   │   ├── regdlg.cpp
│   │   │   ├── regpage.cpp
│   │   │   ├── regutil.cpp
│   │   │   ├── regwizmain.cpp
│   │   │   ├── reseldlg.cpp
│   │   │   ├── rw_common.cpp
│   │   │   ├── sources
│   │   │   ├── sysinv.cpp
│   │   │   └── welcdlg.cpp
│   │   ├── regwizctrl/
│   │   │   ├── cathelp.cpp
│   │   │   ├── crwctrl.cpp
│   │   │   ├── crwctrl.h
│   │   │   ├── dlldatax.h
│   │   │   ├── makefile
│   │   │   ├── regwizctrl.cpp
│   │   │   ├── regwizctrl.def
│   │   │   ├── regwizctrl.idl
│   │   │   ├── regwizctrl.rc
│   │   │   ├── sources
│   │   │   ├── sources_dbg
│   │   │   ├── sources_ud
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── regwizexe/
│   │   │   ├── makefile
│   │   │   ├── regwizc_i.c
│   │   │   ├── res.h
│   │   │   ├── resource.h
│   │   │   ├── rwexe.rc
│   │   │   ├── rwexe_m.cpp
│   │   │   ├── rwexe_m.h
│   │   │   ├── rwexemain.cpp
│   │   │   ├── rwexemain.h
│   │   │   ├── rwinter.h
│   │   │   ├── rwinterface.h
│   │   │   └── sources
│   │   ├── regwizpost/
│   │   │   ├── atk_inet.cpp
│   │   │   ├── atk_ras.cpp
│   │   │   ├── atkinter.cpp
│   │   │   ├── connect.cpp
│   │   │   ├── dconv.cpp
│   │   │   ├── dconv.h
│   │   │   ├── icw.h
│   │   │   ├── ithread.cpp
│   │   │   ├── ithread.h
│   │   │   ├── makefile
│   │   │   ├── phone.cpp
│   │   │   ├── phonebk.h
│   │   │   ├── rwpost.cpp
│   │   │   ├── sources
│   │   │   ├── tcp.cpp
│   │   │   ├── tcp.h
│   │   │   ├── util.cpp
│   │   │   └── util.h
│   │   ├── res/
│   │   │   ├── banner.bmp
│   │   │   ├── bitmap1.bmp
│   │   │   ├── bitmap2.bmp
│   │   │   ├── bitmap3.bmp
│   │   │   ├── bitmap4.bmp
│   │   │   ├── cddrive.ico
│   │   │   ├── cpu.ico
│   │   │   ├── dialup.ico
│   │   │   ├── display.ico
│   │   │   ├── envelope.ico
│   │   │   ├── harddisk.ico
│   │   │   ├── icon1.ico
│   │   │   ├── icon2.ico
│   │   │   ├── modem.ico
│   │   │   ├── network.ico
│   │   │   ├── opsystem.ico
│   │   │   ├── pointdev.ico
│   │   │   ├── processr.ico
│   │   │   ├── ram.ico
│   │   │   ├── regwizctrl.rgs
│   │   │   ├── remmedia.ico
│   │   │   ├── resource.h
│   │   │   ├── scsi.ico
│   │   │   ├── soundcrd.ico
│   │   │   ├── ttl_hdsp.ico
│   │   │   ├── water.bmp
│   │   │   ├── world.bmp
│   │   │   └── world.ico
│   │   ├── sysinv/
│   │   │   ├── makefile
│   │   │   ├── mssccprj.scc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── sysinv.c
│   │   │   ├── sysinv.def
│   │   │   ├── sysinv.h
│   │   │   └── sysinv.rc
│   │   └── dirs
│   ├── rundll32/
│   │   ├── makefile
│   │   ├── port32.h
│   │   ├── precomp.h
│   │   ├── rundll.c
│   │   ├── rundll.h
│   │   ├── rundll.ico
│   │   ├── rundll.rc
│   │   ├── rundll.rcv
│   │   └── sources
│   ├── runonce/
│   │   ├── debug.c
│   │   ├── init.c
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── resource.h
│   │   ├── rodlg.c
│   │   ├── romain.c
│   │   ├── runonce.def
│   │   ├── runonce.ico
│   │   ├── runonce.rc
│   │   ├── runonce.rcv
│   │   ├── setup.ico
│   │   └── sources
│   ├── security/
│   │   ├── aclui/
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ace.cpp
│   │   │   ├── ace.h
│   │   │   ├── aceedit.cpp
│   │   │   ├── acelist.cpp
│   │   │   ├── aclbloat.cpp
│   │   │   ├── aclbloat.h
│   │   │   ├── aclpriv.h
│   │   │   ├── aclui.rc
│   │   │   ├── aclui.src
│   │   │   ├── checkbox.bmp
│   │   │   ├── chklist.cpp
│   │   │   ├── chklist.h
│   │   │   ├── cstrings.cpp
│   │   │   ├── cstrings.h
│   │   │   ├── dirs
│   │   │   ├── dll.cpp
│   │   │   ├── effperm.cpp
│   │   │   ├── icons.bmp
│   │   │   ├── idh.h
│   │   │   ├── locks.bmp
│   │   │   ├── misc.cpp
│   │   │   ├── misc.h
│   │   │   ├── owner.cpp
│   │   │   ├── pagebase.cpp
│   │   │   ├── pagebase.h
│   │   │   ├── perm.cpp
│   │   │   ├── perm.h
│   │   │   ├── permset.cpp
│   │   │   ├── permset.h
│   │   │   ├── resource.h
│   │   │   ├── sec.manifest
│   │   │   ├── sidcache.cpp
│   │   │   ├── sidcache.h
│   │   │   ├── sources.inc
│   │   │   ├── uuid.c
│   │   │   └── version.h
│   │   ├── common/
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── debug.cpp
│   │   │   ├── dirs
│   │   │   ├── misc.cpp
│   │   │   ├── msgpopup.cpp
│   │   │   ├── pch.h
│   │   │   ├── priv.cpp
│   │   │   ├── sources.inc
│   │   │   ├── strings.cpp
│   │   │   └── unknown.cpp
│   │   ├── dssec/
│   │   │   ├── filter/
│   │   │   │   ├── filter.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── strip0.bat
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cstrings.cpp
│   │   │   ├── cstrings.h
│   │   │   ├── dirs
│   │   │   ├── dll.cpp
│   │   │   ├── dll.h
│   │   │   ├── dssec.dat
│   │   │   ├── dssec.inf
│   │   │   ├── dssec.src
│   │   │   ├── dssi.cpp
│   │   │   ├── dssi.h
│   │   │   ├── exnc.cpp
│   │   │   ├── exnc.h
│   │   │   ├── extrts.mc
│   │   │   ├── iids.h
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── resource.rc
│   │   │   ├── schema.cpp
│   │   │   ├── schema.h
│   │   │   ├── schemap.h
│   │   │   ├── security.cpp
│   │   │   ├── security.h
│   │   │   ├── sources.inc
│   │   │   └── version.h
│   │   ├── inc/
│   │   │   ├── common.h
│   │   │   ├── debug.h
│   │   │   ├── msgpopup.h
│   │   │   ├── priv.h
│   │   │   ├── strings.h
│   │   │   ├── unknown.h
│   │   │   └── unknown.inc
│   │   ├── rshx32/
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cstrings.cpp
│   │   │   ├── cstrings.h
│   │   │   ├── dirs
│   │   │   ├── menu.reg
│   │   │   ├── ntfssi.cpp
│   │   │   ├── ntfssi.h
│   │   │   ├── printsi.cpp
│   │   │   ├── printsi.h
│   │   │   ├── resource.h
│   │   │   ├── rshx32.cpp
│   │   │   ├── rshx32.h
│   │   │   ├── rshx32.inf
│   │   │   ├── rshx32.rc
│   │   │   ├── rshx32.reg
│   │   │   ├── rshx32.src
│   │   │   ├── rshx32_5.inf
│   │   │   ├── rshx32{377911d2-245e-4c93-82f4-7b023ec6bcc4}.sld
│   │   │   ├── si.cpp
│   │   │   ├── si.h
│   │   │   ├── sources.inc
│   │   │   ├── util.cpp
│   │   │   └── util.h
│   │   ├── common.inc
│   │   └── dirs
│   ├── shcompui/
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── makefile
│   │   ├── resids.h
│   │   ├── shcompui.c
│   │   ├── shcompui.def
│   │   ├── shcompui.h
│   │   ├── shcompui.rc
│   │   ├── shcompui.rcv
│   │   └── sources
│   ├── shole/
│   │   ├── bookmk.ico
│   │   ├── cache.reg
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── ids.h
│   │   ├── makefile
│   │   ├── matrix.txt
│   │   ├── mspaint.reg
│   │   ├── sccls.c
│   │   ├── sccreate.c
│   │   ├── scdata.c
│   │   ├── scguid.h
│   │   ├── shole.c
│   │   ├── shole.def
│   │   ├── shole.h
│   │   ├── shole.rc
│   │   ├── shole.rcv
│   │   ├── shole.reg
│   │   ├── sources
│   │   ├── template.c
│   │   ├── wishlist.txt
│   │   ├── word7.reg
│   │   └── wordpad.reg
│   ├── snapins/
│   │   ├── devmgr/
│   │   │   ├── inc/
│   │   │   │   └── tvintf.h
│   │   │   ├── listdev/
│   │   │   │   ├── res/
│   │   │   │   │   ├── listdev.ico
│   │   │   │   │   └── listdev.rc2
│   │   │   │   ├── computer.cpp
│   │   │   │   ├── computer.h
│   │   │   │   ├── devtree.cpp
│   │   │   │   ├── devtree.h
│   │   │   │   ├── listdev.cpp
│   │   │   │   ├── listdev.h
│   │   │   │   ├── listdev.rc
│   │   │   │   ├── listdevdlg.cpp
│   │   │   │   ├── listdevdlg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── ocx/
│   │   │   │   ├── ctv.cpp
│   │   │   │   ├── ctv.h
│   │   │   │   ├── ctv.ico
│   │   │   │   ├── ctv.rc
│   │   │   │   ├── ctv.rcv
│   │   │   │   ├── ctvctl.bmp
│   │   │   │   ├── ctvctl.cpp
│   │   │   │   ├── ctvctl.h
│   │   │   │   ├── dmocx.def
│   │   │   │   ├── dmocx.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── snapin/
│   │   │   │   ├── about.cpp
│   │   │   │   ├── about.h
│   │   │   │   ├── api.cpp
│   │   │   │   ├── api.h
│   │   │   │   ├── banner.bmp
│   │   │   │   ├── blank.ico
│   │   │   │   ├── ccookie.h
│   │   │   │   ├── cdriver.cpp
│   │   │   │   ├── cdriver.h
│   │   │   │   ├── cfolder.cpp
│   │   │   │   ├── cfolder.h
│   │   │   │   ├── clsgenpg.cpp
│   │   │   │   ├── clsgenpg.h
│   │   │   │   ├── cnode.cpp
│   │   │   │   ├── cnode.h
│   │   │   │   ├── compdata.cpp
│   │   │   │   ├── compdata.h
│   │   │   │   ├── componet.cpp
│   │   │   │   ├── componet.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── dblock.ico
│   │   │   │   ├── devdetpg.cpp
│   │   │   │   ├── devdetpg.h
│   │   │   │   ├── devdrvpg.cpp
│   │   │   │   ├── devdrvpg.h
│   │   │   │   ├── devgenpg.cpp
│   │   │   │   ├── devgenpg.h
│   │   │   │   ├── devmgr.cpp
│   │   │   │   ├── devmgr.def
│   │   │   │   ├── devmgr.h
│   │   │   │   ├── devmgr.idl
│   │   │   │   ├── devmgr.manifest
│   │   │   │   ├── devmgr.rc
│   │   │   │   ├── devmgr.rcv
│   │   │   │   ├── devpopg.cpp
│   │   │   │   ├── devpopg.h
│   │   │   │   ├── devrmdlg.cpp
│   │   │   │   ├── devrmdlg.h
│   │   │   │   ├── events.cpp
│   │   │   │   ├── factory.cpp
│   │   │   │   ├── factory.h
│   │   │   │   ├── genpage.cpp
│   │   │   │   ├── genpage.h
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── hwprof.cpp
│   │   │   │   ├── hwprof.h
│   │   │   │   ├── hwtab.cpp
│   │   │   │   ├── machine.cpp
│   │   │   │   ├── machine.h
│   │   │   │   ├── makefile
│   │   │   │   ├── printer.cpp
│   │   │   │   ├── printer.h
│   │   │   │   ├── prndlg.cpp
│   │   │   │   ├── prndlg.h
│   │   │   │   ├── proppage.cpp
│   │   │   │   ├── proppage.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.ico
│   │   │   │   ├── signed.ico
│   │   │   │   ├── sources
│   │   │   │   ├── sysdm.ico
│   │   │   │   ├── sysdm16.bmp
│   │   │   │   ├── sysdm32.bmp
│   │   │   │   ├── sysinfo.cpp
│   │   │   │   ├── sysinfo.h
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── tsmain.cpp
│   │   │   │   ├── tsmain.h
│   │   │   │   ├── tsmisc.cpp
│   │   │   │   ├── tsmisc.h
│   │   │   │   ├── tswizard.cpp
│   │   │   │   ├── tswizard.h
│   │   │   │   ├── utils.cpp
│   │   │   │   ├── utils.h
│   │   │   │   └── watermrk.bmp
│   │   │   └── dirs
│   │   └── dirs
│   ├── taskman/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── taskman.c
│   │   ├── taskman.def
│   │   ├── taskman.h
│   │   ├── taskman.prf
│   │   └── taskmn.rc
│   ├── themes/
│   │   ├── cpl/
│   │   │   ├── win98/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── sources.inc
│   │   │   ├── themes.ico
│   │   │   ├── thm_cpl.c
│   │   │   ├── thm_cpl.def
│   │   │   ├── thm_cpl.h
│   │   │   ├── thm_cpl.rc
│   │   │   └── thm_cpl.rcv
│   │   ├── inc/
│   │   │   ├── addon.h
│   │   │   ├── frosting.h
│   │   │   ├── mstask.h
│   │   │   ├── msterr.h
│   │   │   ├── rpc.h
│   │   │   ├── rpcasync.h
│   │   │   ├── rpcndr.h
│   │   │   ├── shlguid.h
│   │   │   ├── shlobj.h
│   │   │   ├── thmbguid.h
│   │   │   ├── thmbobj.h
│   │   │   └── wininet.h
│   │   ├── themesw/
│   │   │   ├── win98/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── adutil.cpp
│   │   │   ├── adutil.h
│   │   │   ├── bkgd.c
│   │   │   ├── bkgd.h
│   │   │   ├── bkgdutil.c
│   │   │   ├── cb.c
│   │   │   ├── dirs
│   │   │   ├── dither.c
│   │   │   ├── dither.h
│   │   │   ├── etcdlg.c
│   │   │   ├── fakewin.c
│   │   │   ├── fakewin.h
│   │   │   ├── frost.c
│   │   │   ├── frost.def
│   │   │   ├── frost.h
│   │   │   ├── frost.rc
│   │   │   ├── global.h
│   │   │   ├── halftone.c
│   │   │   ├── halftone.h
│   │   │   ├── htmlprev.cpp
│   │   │   ├── htmlprev.h
│   │   │   ├── icons.c
│   │   │   ├── init.c
│   │   │   ├── keys.h
│   │   │   ├── loadimag.c
│   │   │   ├── loadimag.h
│   │   │   ├── nc.c
│   │   │   ├── nc.h
│   │   │   ├── play.bmp
│   │   │   ├── question.bmp
│   │   │   ├── regutils.c
│   │   │   ├── savedlg.c
│   │   │   ├── schedule.cpp
│   │   │   ├── schedule.h
│   │   │   ├── sound.ico
│   │   │   ├── sources.inc
│   │   │   ├── themes.ico
│   │   │   ├── themes.rcv
│   │   │   └── utils.c
│   │   └── dirs
│   ├── tools/
│   │   ├── clipdump/
│   │   │   ├── clipdump.c
│   │   │   ├── clipdump.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── fixlinks/
│   │   │   ├── fixlinks.c
│   │   │   ├── fixlinks.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── lnkdump/
│   │   │   ├── lnkdump.c
│   │   │   ├── lnkdump.h
│   │   │   ├── lnkdump.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── pifdump/
│   │   │   ├── makefile
│   │   │   ├── pifdump.c
│   │   │   ├── pifdump.h
│   │   │   ├── pifdump.rc
│   │   │   └── sources
│   │   └── dirs
│   ├── version/
│   │   ├── test/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── test.c
│   │   │   ├── test.dlg
│   │   │   ├── test.h
│   │   │   └── test.rc
│   │   ├── ansi.c
│   │   ├── diamond.c
│   │   ├── filever.c
│   │   ├── ifhelp.c
│   │   ├── instfile.c
│   │   ├── makefile
│   │   ├── mydiam.h
│   │   ├── sources
│   │   ├── verpriv.h
│   │   ├── version.c
│   │   ├── version.def
│   │   └── version.rc
│   ├── winver/
│   │   ├── makefile
│   │   ├── res.rc
│   │   ├── sources
│   │   ├── windows.ico
│   │   ├── windowsshell.manifest
│   │   ├── winlogo2.bmp
│   │   ├── winver
│   │   ├── winver.c
│   │   ├── winver.ico
│   │   ├── winver31.exe
│   │   └── winverp.h
│   └── dirs
├── policies/
│   ├── inetres.adm
│   ├── makefile
│   ├── shell.adm
│   ├── sources
│   └── ui.adm
├── published/
│   ├── dload/
│   │   ├── browseui.c
│   │   ├── cabinet.c
│   │   ├── cdfview.c
│   │   ├── comctl32.c
│   │   ├── comdlg32.c
│   │   ├── devmgr.c
│   │   ├── efsadu.c
│   │   ├── linkinfo.c
│   │   ├── lz32.c
│   │   ├── makefile
│   │   ├── mlang.c
│   │   ├── msrating.c
│   │   ├── netplwiz.c
│   │   ├── powrprof.c
│   │   ├── shdocvw.c
│   │   ├── shell32.c
│   │   ├── shellpch.h
│   │   ├── shlwapi.c
│   │   ├── shsvcs.c
│   │   ├── sources
│   │   ├── uxtheme.c
│   │   └── version.c
│   ├── inc/
│   │   ├── imapi/
│   │   │   ├── burnsys.w
│   │   │   ├── burnv.w
│   │   │   ├── imagefile.w
│   │   │   ├── imapierror.w
│   │   │   ├── imapipub.w
│   │   │   ├── imapiregistry.w
│   │   │   ├── mmcthings.w
│   │   │   └── scsithings.w
│   │   ├── accore.idl
│   │   ├── accoreid.h
│   │   ├── aclui.h
│   │   ├── badapps.h
│   │   ├── brdispid.h
│   │   ├── brdispp.idl
│   │   ├── chanmgr.idl
│   │   ├── cleanoc.h
│   │   ├── cmnquery.w
│   │   ├── color.dlg
│   │   ├── commctrl.w
│   │   ├── commdlg.w
│   │   ├── commoncontrols.idl
│   │   ├── cpl.w
│   │   ├── cplext.h
│   │   ├── dlgs.h
│   │   ├── dsclient.w
│   │   ├── dsquery.w
│   │   ├── dssec.w
│   │   ├── emptyvc.idl
│   │   ├── fileopen.dlg
│   │   ├── findtext.dlg
│   │   ├── font.dlg
│   │   ├── ginabmps.rc
│   │   ├── ginadlgs.rc
│   │   ├── ginarcid.h
│   │   ├── ginastrs.rc
│   │   ├── help.h
│   │   ├── hliface.idl
│   │   ├── hwevhndlr.idl
│   │   ├── ieguidp.h
│   │   ├── iepriv.idl
│   │   ├── imapi.idl
│   │   ├── inetcpl.h
│   │   ├── intshcut.w
│   │   ├── isguids.h
│   │   ├── lpcfus.h
│   │   ├── lpcgeneric.h
│   │   ├── lpcthemes.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mlang.idl
│   │   ├── msident.idl
│   │   ├── msieftp.idl
│   │   ├── msluapi.h
│   │   ├── msluguid.h
│   │   ├── msprintx.h
│   │   ├── msshrui.h
│   │   ├── multimon.w
│   │   ├── opsprof.idl
│   │   ├── pif.h
│   │   ├── powrprof.w
│   │   ├── prnsetup.dlg
│   │   ├── prsht.w
│   │   ├── ratings.h
│   │   ├── schemadef.h
│   │   ├── shappmgr.idl
│   │   ├── shdispid.h
│   │   ├── shellapi.w
│   │   ├── shellids.h
│   │   ├── shfolder.h
│   │   ├── shfusion.h
│   │   ├── shgina.idl
│   │   ├── shhelper.idl
│   │   ├── shimgdata.idl
│   │   ├── shimgvw.idl
│   │   ├── shldisp.idl
│   │   ├── shlguid.w
│   │   ├── shlobj.w
│   │   ├── shlwapi.w
│   │   ├── shobjidl.idl
│   │   ├── shpriv.idl
│   │   ├── shtypes.idl
│   │   ├── sources
│   │   ├── systrayp.h
│   │   ├── theme.idl
│   │   ├── themeid.h
│   │   ├── tlog.idl
│   │   ├── tlogstg.idl
│   │   ├── tmschema.h
│   │   ├── uastrfnc.h
│   │   ├── uxtheme.h
│   │   ├── uxthemep.h
│   │   ├── vrsscan.idl
│   │   ├── w95wraps.h
│   │   ├── webvw.idl
│   │   ├── webvwid.h
│   │   ├── winfoldr.w
│   │   ├── winver.w
│   │   └── wire_mar.c
│   ├── uuid/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── shguids.c
│   │   └── sources
│   ├── dirs
│   └── makefil0
├── samplemusic/
│   ├── beethov9.wma
│   ├── makefile
│   ├── newstrys.wma
│   └── sources
├── samplemypicts/
│   ├── bluehill.jpg
│   ├── makefile
│   ├── sources
│   ├── sunset.jpg
│   ├── waterlil.jpg
│   └── winter.jpg
├── services/
│   ├── bamsrv/
│   │   ├── badapplication.cpp
│   │   ├── badapplication.h
│   │   ├── badapplicationapirequest.cpp
│   │   ├── badapplicationapirequest.h
│   │   ├── badapplicationapiserver.cpp
│   │   ├── badapplicationapiserver.h
│   │   ├── badapplicationdispatcher.cpp
│   │   ├── badapplicationdispatcher.h
│   │   ├── badapplicationexports.cpp
│   │   ├── badapplicationmanager.cpp
│   │   ├── badapplicationmanager.h
│   │   ├── badapplicationservice.cpp
│   │   ├── badapplicationservice.h
│   │   ├── bamservice.cpp
│   │   ├── bamservice.h
│   │   ├── contextactivation.cpp
│   │   ├── contextactivation.h
│   │   ├── dialogs.rc
│   │   ├── gracefulterminateapplication.cpp
│   │   ├── gracefulterminateapplication.h
│   │   ├── makefile
│   │   ├── restoreapplication.cpp
│   │   ├── restoreapplication.h
│   │   ├── sources
│   │   ├── strings.rc
│   │   ├── warningdialog.cpp
│   │   └── warningdialog.h
│   ├── dll/
│   │   ├── makefile
│   │   ├── resource.rc
│   │   ├── resource.rcv
│   │   ├── shellservicesexports.cpp
│   │   ├── shsvcs.def
│   │   └── sources
│   ├── hdsrv/
│   │   ├── apdiag/
│   │   │   ├── cmmn.h
│   │   │   ├── ids.h
│   │   │   ├── main.cpp
│   │   │   ├── main.ico
│   │   │   ├── main.rc
│   │   │   ├── makefile
│   │   │   ├── piping.cpp
│   │   │   └── sources
│   │   ├── apsample/
│   │   │   ├── apsample.inf
│   │   │   ├── main.cpp
│   │   │   ├── main.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── idl/
│   │   │   ├── makefile
│   │   │   ├── service.idl
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── dbg.h
│   │   │   ├── fact.h
│   │   │   ├── factdata.h
│   │   │   ├── hdservice.h
│   │   │   ├── mischlpr.h
│   │   │   ├── namellst.h
│   │   │   ├── rbdebug.h
│   │   │   ├── reg.h
│   │   │   ├── sfstr.h
│   │   │   ├── str.h
│   │   │   ├── tfids.h
│   │   │   ├── unk.h
│   │   │   └── users.h
│   │   ├── lib/
│   │   │   ├── dbg.cpp
│   │   │   ├── dll.cpp
│   │   │   ├── fact.cpp
│   │   │   ├── guids.cpp
│   │   │   ├── makefile
│   │   │   ├── mischlpr.cpp
│   │   │   ├── namellst.cpp
│   │   │   ├── rbdebug.cpp
│   │   │   ├── reg.cpp
│   │   │   ├── regsvr.cpp
│   │   │   ├── regsvr.h
│   │   │   ├── sfstr.cpp
│   │   │   ├── sources
│   │   │   ├── str.cpp
│   │   │   └── users.cpp
│   │   ├── pipeclnt/
│   │   │   └── main.cpp
│   │   ├── shhwdtct/
│   │   │   ├── dll/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── tstdrv/
│   │   │   │   └── td_envlctnt/
│   │   │   │       ├── main.cpp
│   │   │   │       ├── makefile
│   │   │   │       └── sources
│   │   │   ├── cmmn.cpp
│   │   │   ├── cmmn.h
│   │   │   ├── cstmprop.cpp
│   │   │   ├── cstmprop.h
│   │   │   ├── cstmpropu.cpp
│   │   │   ├── devinfo.cpp
│   │   │   ├── devinfo.h
│   │   │   ├── devinfou.cpp
│   │   │   ├── dirs
│   │   │   ├── dispatch.cpp
│   │   │   ├── drvbase.cpp
│   │   │   ├── drvbase.h
│   │   │   ├── dtct.cpp
│   │   │   ├── dtct.h
│   │   │   ├── dtctimp.cpp
│   │   │   ├── dtctreg.cpp
│   │   │   ├── dtctreg.h
│   │   │   ├── dtctu.cpp
│   │   │   ├── factdata.cpp
│   │   │   ├── gdtinfo.cpp
│   │   │   ├── hnotif.cpp
│   │   │   ├── hnotif.h
│   │   │   ├── hwdev.cpp
│   │   │   ├── hwdev.h
│   │   │   ├── logging.cpp
│   │   │   ├── logging.h
│   │   │   ├── misc.h
│   │   │   ├── miscdev.cpp
│   │   │   ├── miscdev.h
│   │   │   ├── mtpts.cpp
│   │   │   ├── mtpts.h
│   │   │   ├── pnp.cpp
│   │   │   ├── pnp.h
│   │   │   ├── regnotif.cpp
│   │   │   ├── regnotif.h
│   │   │   ├── regnotifu.cpp
│   │   │   ├── setenum.cpp
│   │   │   ├── setenum.h
│   │   │   ├── setenumu.cpp
│   │   │   ├── settings.cpp
│   │   │   ├── settings.h
│   │   │   ├── settingsu.cpp
│   │   │   ├── shhwdtct.def
│   │   │   ├── sources.inc
│   │   │   ├── special.cpp
│   │   │   ├── svcsync.cpp
│   │   │   ├── svcsync.h
│   │   │   ├── vol.cpp
│   │   │   └── vol.h
│   │   ├── shsrvice/
│   │   │   ├── exe/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── svc/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── trig/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── main.cpp
│   │   │   ├── process.cpp
│   │   │   ├── service.cpp
│   │   │   ├── shsrvice.cpp
│   │   │   ├── shsrvice.h
│   │   │   ├── shtrig.cpp
│   │   │   └── svchost.cpp
│   │   ├── shsvc/
│   │   │   ├── makefile
│   │   │   ├── resource.rcv
│   │   │   ├── shsvc.def
│   │   │   ├── shsvc.rc
│   │   │   ├── sources
│   │   │   └── strings.rc
│   │   ├── tstdrv/
│   │   │   ├── cddiag/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── td_apsettings/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── td_devenum/
│   │   │   │   ├── factdata.cpp
│   │   │   │   ├── hwdevcb.cpp
│   │   │   │   ├── hwdevcb.h
│   │   │   │   ├── hwdevcbu.cpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── td_devxprop/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── td_heh/
│   │   │   │   ├── cprt.cpp
│   │   │   │   ├── cprt.h
│   │   │   │   ├── cprtu.cpp
│   │   │   │   ├── factdata.cpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── td_sfstr/
│   │   │   │   ├── exe/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── shdrt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── shdrt.cpp
│   │   │   │   ├── td_main.cpp
│   │   │   │   ├── td_sfstr.cpp
│   │   │   │   └── td_sfstr.def
│   │   │   └── td_sniff/
│   │   │       ├── main.cpp
│   │   │       ├── makefile
│   │   │       └── sources
│   │   ├── dirs
│   │   └── shsrvice.inc
│   ├── lpc/
│   │   ├── apiconnection.cpp
│   │   ├── apiconnection.h
│   │   ├── apidispatcher.cpp
│   │   ├── apidispatcher.h
│   │   ├── apirequest.cpp
│   │   ├── apirequest.h
│   │   ├── makefile
│   │   ├── portmessage.cpp
│   │   ├── portmessage.h
│   │   ├── queue.cpp
│   │   ├── queue.h
│   │   ├── serverapi.cpp
│   │   ├── serverapi.h
│   │   ├── service.cpp
│   │   ├── service.h
│   │   ├── sources
│   │   ├── workitem.cpp
│   │   └── workitem.h
│   ├── themesrv/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── strings.rc
│   │   ├── thememanagerapirequest.cpp
│   │   ├── thememanagerapirequest.h
│   │   ├── thememanagerapiserver.cpp
│   │   ├── thememanagerapiserver.h
│   │   ├── thememanagerdispatcher.cpp
│   │   ├── thememanagerdispatcher.h
│   │   ├── thememanagerservice.cpp
│   │   ├── thememanagerservice.h
│   │   ├── thememanagersessiondata.cpp
│   │   ├── thememanagersessiondata.h
│   │   ├── themeserverclient.cpp
│   │   ├── themeserverclient.h
│   │   ├── themeserverexports.cpp
│   │   ├── themeservice.cpp
│   │   └── themeservice.h
│   ├── dirs
│   └── resource.h
├── shdocvw/
│   ├── cdfview/
│   │   ├── copyhook.cpp
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   ├── readme.txt
│   │   └── sources
│   ├── dll/
│   │   ├── findinc.sed
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── rc.sed
│   │   ├── shdocvw.bmap
│   │   ├── shdocvw.fmap
│   │   ├── sources
│   │   ├── unixap.sed
│   │   ├── unixpp.sed
│   │   └── windowsshell.manifest
│   ├── hist/
│   │   ├── cachesrch.cpp
│   │   ├── cachesrch.h
│   │   ├── cafitem.cpp
│   │   ├── cafolder.cpp
│   │   ├── cafolder.h
│   │   ├── chcommon.cpp
│   │   ├── chcommon.h
│   │   ├── gnumakefile
│   │   ├── hsfitem.cpp
│   │   ├── hsfolder.cpp
│   │   ├── hsfolder.h
│   │   ├── hsfutils.c
│   │   ├── hsfutils.h
│   │   ├── local.h
│   │   ├── makefile
│   │   └── sources
│   ├── nt5api/
│   │   ├── makefile
│   │   └── sources
│   ├── resdll/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── srcc/
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   └── sources
│   ├── util/
│   │   ├── gnumakefile
│   │   ├── local.h
│   │   ├── makefile
│   │   ├── menu.cpp
│   │   └── sources
│   ├── about.cpp
│   ├── about.dlg
│   ├── admovr2.h
│   ├── advanced.h
│   ├── air_expand1.bmp
│   ├── air_shrink1.bmp
│   ├── airesize.cpp
│   ├── airesize.h
│   ├── alert.gif
│   ├── analyze.dlg
│   ├── anchbrws.ppg
│   ├── apithk.c
│   ├── apithk.h
│   ├── assocurl.h
│   ├── asyncrat.h
│   ├── atl.cpp
│   ├── atl.h
│   ├── autoscrl.h
│   ├── back.bmp
│   ├── back.gif
│   ├── bands.cpp
│   ├── basesb.cpp
│   ├── basesb.h
│   ├── bcw.cpp
│   ├── bcw.h
│   ├── bcwx.cpp
│   ├── begin.gif
│   ├── begin_hilite.gif
│   ├── begin_inactive.gif
│   ├── bidifind.dlg
│   ├── bindcb.cpp
│   ├── bindcb.h
│   ├── browsext.cpp
│   ├── browsext.h
│   ├── cabsh.h
│   ├── cachecln.cpp
│   ├── cacheoff.cpp
│   ├── cachewrn.htm
│   ├── chanapp.ico
│   ├── chanbar.h
│   ├── channel.h
│   ├── chanoc.cpp
│   ├── clslock.cpp
│   ├── common.h
│   ├── convert.h
│   ├── cwndproc.cpp
│   ├── debdump.cpp
│   ├── debug.c
│   ├── desktop.scf
│   ├── dhuihand.cpp
│   ├── dhuihand.h
│   ├── dialogs.dh
│   ├── dirs
│   ├── dlg.pl
│   ├── dllreg.cpp
│   ├── dmovenxt.bmp
│   ├── dmovepre.bmp
│   ├── dmtodo.txt
│   ├── dnserror.htm
│   ├── docbrows.ppg
│   ├── dochost.cpp
│   ├── dochost.h
│   ├── dochostbsc.cpp
│   ├── download.avi
│   ├── download.bmp
│   ├── download.cpp
│   ├── download.ico
│   ├── dpastuff.cpp
│   ├── droptgt.cpp
│   ├── efolder.ico
│   ├── end.gif
│   ├── end_hilite.gif
│   ├── end_inactive.gif
│   ├── error.dlg
│   ├── explband.cpp
│   ├── favband.cpp
│   ├── favorite.cpp
│   ├── favorite.h
│   ├── fileopen.ico
│   ├── find.dlg
│   ├── findinc.dlg
│   ├── flag.bmp
│   ├── flag.gif
│   ├── fldset.cpp
│   ├── fldview.bmp
│   ├── folder.bmp
│   ├── fortezza.ico
│   ├── genpage.dlg
│   ├── gleam.ico
│   ├── hcview.ico
│   ├── header.bmp
│   ├── histband.cpp
│   ├── histdel.ico
│   ├── histfold.ico
│   ├── histopen.ico
│   ├── history.cpp
│   ├── history.ico
│   ├── histurl.ico
│   ├── histweek.ico
│   ├── hlframe.cpp
│   ├── hlframe.h
│   ├── hlink.cpp
│   ├── hlinkp.h
│   ├── hlsrc.cpp
│   ├── hnfblock.h
│   ├── htmlstr.h
│   ├── htregmng.cpp
│   ├── htregmng.h
│   ├── http_400.htm
│   ├── http_403.htm
│   ├── http_404.htm
│   ├── http_406.htm
│   ├── http_410.htm
│   ├── http_500.htm
│   ├── http_501.htm
│   ├── http_gen.htm
│   ├── ibapp.cpp
│   ├── ie.bmp
│   ├── ie.gif
│   ├── ie256.gif
│   ├── ie5.gif
│   ├── iedde.cpp
│   ├── iedde.h
│   ├── iedisp.cpp
│   ├── ieerror.dlg
│   ├── ielogo.bmp
│   ├── ietext.bmp
│   ├── ietxt256.bmp
│   ├── iface.h
│   ├── iforms.avi
│   ├── iforms.cpp
│   ├── iforms.h
│   ├── iformsp.h
│   ├── image.gif
│   ├── imgbrows.ppg
│   ├── impexp.cpp
│   ├── impexp.h
│   ├── impexpwz.cpp
│   ├── impexpwz.h
│   ├── inetnot.cpp
│   ├── inetnot.h
│   ├── infotip.cpp
│   ├── infotip.h
│   ├── inst.cpp
│   ├── ipstg.cpp
│   ├── ipstg.h
│   ├── isbase.cpp
│   ├── iscmdt.cpp
│   ├── isdtobj.cpp
│   ├── isexicon.cpp
│   ├── ishcut.h
│   ├── isnewshk.cpp
│   ├── ispersis.cpp
│   ├── isprsht.cpp
│   ├── isshlink.cpp
│   ├── isurl.cpp
│   ├── junk.ico
│   ├── libx.cpp
│   ├── lines.bmp
│   ├── lines256.bmp
│   ├── link.gif
│   ├── lock.ico
│   ├── mainloop.cpp
│   ├── makefile
│   ├── mediaimg.bmp
│   ├── memleak.txt
│   ├── mime64.cpp
│   ├── mime64.h
│   ├── mime64.txt
│   ├── monitor.bmp
│   ├── monofrm.ico
│   ├── movenext.bmp
│   ├── moveprev.bmp
│   ├── mruex.cpp
│   ├── msie.gif
│   ├── msstkppg.h
│   ├── multimon.cpp
│   ├── multinfo.h
│   ├── multwin.ico
│   ├── mypics.bmp
│   ├── mypics.cpp
│   ├── mypics.h
│   ├── mypicsbw.bmp
│   ├── mypicsbww.bmp
│   ├── mypicsw.bmp
│   ├── navcancl.htm
│   ├── newfld.bmp
│   ├── newfld.ico
│   ├── next.gif
│   ├── next_hilite.gif
│   ├── next_inactive.gif
│   ├── none.ico
│   ├── nsc.cpp
│   ├── nsc.h
│   ├── nscband.cpp
│   ├── nscband.h
│   ├── nsctask.cpp
│   ├── nsctask.h
│   ├── occtrl.cpp
│   ├── ofbugs.txt
│   ├── offcancl.htm
│   ├── onewin.bmp
│   ├── opsprof.cpp
│   ├── orgfav.dlg
│   ├── packager.cpp
│   ├── packager.h
│   ├── page.gif
│   ├── pagerror.gif
│   ├── pinned.ico
│   ├── policyerror.htm
│   ├── policylooking.htm
│   ├── policynone.htm
│   ├── policysyntaxerror.htm
│   ├── prev.gif
│   ├── prev_hilite.gif
│   ├── prev_inactive.gif
│   ├── preview.dlg
│   ├── preview.h
│   ├── print.dlg
│   ├── printctl.gif
│   ├── printctl_hilite.gif
│   ├── priv.h
│   ├── privacy.ico
│   ├── privacyimport.cpp
│   ├── privacyimport.hpp
│   ├── privacypolicy.dlg
│   ├── privacypolicytransform.xsl
│   ├── privacyui.cpp
│   ├── privacyui.hpp
│   ├── privacyxp.ico
│   ├── privbad.ico
│   ├── privbad2.ico
│   ├── privblank.ico
│   ├── privgood.ico
│   ├── privimpact.bmp
│   ├── privques.ico
│   ├── privwarn.ico
│   ├── prnsetup.dlg
│   ├── prntnfnd.htm
│   ├── prntnofr.htm
│   ├── prntnopv.htm
│   ├── prntserv.htm
│   ├── prntunkn.htm
│   ├── propstg.c
│   ├── propstg.h
│   ├── prt_all.bmp
│   ├── prt_as.bmp
│   ├── prt_gray.bmp
│   ├── prt_sel.bmp
│   ├── pstemplate.dlg
│   ├── ratings.cpp
│   ├── rc_frame.ico
│   ├── rc_home.ico
│   ├── rc_sec.ico
│   ├── refresh.gif
│   ├── reload.cpp
│   ├── reload.h
│   ├── resource.h
│   ├── runonnt.c
│   ├── runonnt.h
│   ├── sccls.cpp
│   ├── sccls.h
│   ├── search.gif
│   ├── search.ico
│   ├── security.h
│   ├── selfreg.inx
│   ├── servbusy.htm
│   ├── sftupmb.cpp
│   ├── shdocfl.cpp
│   ├── shdocfl.h
│   ├── shdoclc.rc
│   ├── shdocvw.cpp
│   ├── shdocvw.inc
│   ├── shdocvw.rc
│   ├── shdocvw.rcv
│   ├── shdocvw.src
│   ├── shdocvw_.dsp
│   ├── shdocvw_.dsw
│   ├── shdocvw_.ncb
│   ├── shdocvwn.bat
│   ├── shell32.cpp
│   ├── shembed.cpp
│   ├── shembed.h
│   ├── shocx.cpp
│   ├── shocx.h
│   ├── shuioc.cpp
│   ├── shvocx.cpp
│   ├── shvocx.h
│   ├── smallutil.cpp
│   ├── smallutil.hpp
│   ├── splash.bmp
│   ├── splash.cpp
│   ├── splash16.bmp
│   ├── srchasst.cpp
│   ├── srchasst.h
│   ├── st_find.ico
│   ├── st_norm.ico
│   ├── st_recv.ico
│   ├── st_scer.ico
│   ├── st_sreq.ico
│   ├── stdafx.cpp
│   ├── stdafx.h
│   ├── strmwrap.cpp
│   ├── swindows.cpp
│   ├── syntax.htm
│   ├── taborder.dlg
│   ├── tasklist.cpp
│   ├── tbbandsdef.bmp
│   ├── tbbandshot.bmp
│   ├── tbdef.bmp
│   ├── tbdef16.bmp
│   ├── tbdefhi.bmp
│   ├── tbext.cpp
│   ├── tbext.h
│   ├── tbhot.bmp
│   ├── tbhot16.bmp
│   ├── tbhothi.bmp
│   ├── tframe.cpp
│   ├── thicket.cpp
│   ├── thicket.h
│   ├── tlog.cpp
│   ├── todo.txt
│   ├── track.h
│   ├── treeup.ico
│   ├── trsite.cpp
│   ├── trsite.h
│   ├── unimpl.htm
│   ├── unlock.ico
│   ├── update.ico
│   ├── url.cpp
│   ├── urlassoc.cpp
│   ├── urlhist.cpp
│   ├── urlhook.cpp
│   ├── urlprop.cpp
│   ├── urlprop.h
│   ├── urlprop2.cpp
│   ├── urltrack.cpp
│   ├── usage_ic.ico
│   ├── util.cpp
│   ├── util.h
│   ├── utilmenu.h
│   ├── warn.ico
│   ├── warning.gif
│   ├── watermark.bmp
│   ├── winlist.cpp
│   ├── winlist.h
│   ├── wizard.bmp
│   ├── world.bmp
│   ├── world256.gif
│   ├── wvt.cpp
│   ├── wvtp.h
│   ├── zoom_inactive.gif
│   ├── zoomin.gif
│   ├── zoomin_hilite.gif
│   ├── zoomout.gif
│   └── zoomout_hilite.gif
├── shell32/
│   ├── downlevel/
│   │   ├── dl_thunks.c
│   │   ├── dl_thunks.lst
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mkalias.cmd
│   │   └── sources
│   ├── menuband/
│   │   ├── bands.cpp
│   │   ├── bands.h
│   │   ├── basebar.cpp
│   │   ├── basebar.h
│   │   ├── common.h
│   │   ├── cwndproc.cpp
│   │   ├── cwndproc.h
│   │   ├── dpastuff.cpp
│   │   ├── droptgt.cpp
│   │   ├── droptgt.h
│   │   ├── fadetsk.cpp
│   │   ├── fadetsk.h
│   │   ├── iaccess.cpp
│   │   ├── iaccess.h
│   │   ├── icotask.cpp
│   │   ├── icotask.h
│   │   ├── isfband.cpp
│   │   ├── isfband.h
│   │   ├── isfmenu.cpp
│   │   ├── isfmenu.h
│   │   ├── legacy.h
│   │   ├── logo.h
│   │   ├── makefile
│   │   ├── menuband.cpp
│   │   ├── menuband.h
│   │   ├── menubar.cpp
│   │   ├── menubar.h
│   │   ├── menuisf.cpp
│   │   ├── menuisf.h
│   │   ├── menusite.cpp
│   │   ├── menusite.h
│   │   ├── mnbandid.h
│   │   ├── mnbandlc.rc
│   │   ├── mnbase.cpp
│   │   ├── mnbase.h
│   │   ├── mnfolder.cpp
│   │   ├── mnfolder.h
│   │   ├── mnstatic.cpp
│   │   ├── mnstatic.h
│   │   ├── qlink.cpp
│   │   ├── sftbar.cpp
│   │   ├── sftbar.h
│   │   ├── sources
│   │   ├── tbmenu.cpp
│   │   ├── tbmenu.h
│   │   ├── track.cpp
│   │   ├── util.cpp
│   │   └── util.h
│   ├── ntcpp/
│   │   ├── makefile
│   │   └── sources
│   ├── sdspatch/
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── resource.h
│   │   ├── sddebug.cpp
│   │   ├── sdflditm.cpp
│   │   ├── sdfldits.cpp
│   │   ├── sdfolder.cpp
│   │   ├── sdlink.cpp
│   │   ├── sdmain.cpp
│   │   ├── sdspatch.h
│   │   ├── sdutil.cpp
│   │   ├── sdutil.h
│   │   ├── sdwindow.cpp
│   │   └── sources
│   ├── tngen/
│   │   ├── include/
│   │   │   ├── dlldata.c
│   │   │   ├── jchuff.h
│   │   │   ├── jconfig.h
│   │   │   ├── jdct.h
│   │   │   ├── jdhuff.h
│   │   │   ├── jerror.h
│   │   │   ├── jinclude.h
│   │   │   ├── jmemsys.h
│   │   │   ├── jmorecfg.h
│   │   │   ├── jpegapi.h
│   │   │   ├── jpegint.h
│   │   │   ├── jpeglib.h
│   │   │   └── jversion.h
│   │   ├── ctngen.h
│   │   ├── iammx.inc
│   │   ├── idctaan.asm
│   │   ├── jcapi.cpp
│   │   ├── jccoefct.cpp
│   │   ├── jccolor.cpp
│   │   ├── jcdctmgr.cpp
│   │   ├── jchuff.cpp
│   │   ├── jchuffvr.h
│   │   ├── jcinit.cpp
│   │   ├── jcmainct.cpp
│   │   ├── jcmarker.cpp
│   │   ├── jcmaster.cpp
│   │   ├── jcomapi.cpp
│   │   ├── jcparam.cpp
│   │   ├── jcphuff.cpp
│   │   ├── jcprepct.cpp
│   │   ├── jcsample.cpp
│   │   ├── jdapimin.cpp
│   │   ├── jdapistd.cpp
│   │   ├── jdatadst.cpp
│   │   ├── jdatasrc.cpp
│   │   ├── jdcoefct.cpp
│   │   ├── jdcolor.cpp
│   │   ├── jddctmgr.cpp
│   │   ├── jdhuff.cpp
│   │   ├── jdinput.cpp
│   │   ├── jdmainct.cpp
│   │   ├── jdmarker.cpp
│   │   ├── jdmaster.cpp
│   │   ├── jdmerge.cpp
│   │   ├── jdphuff.cpp
│   │   ├── jdpostct.cpp
│   │   ├── jdsample.cpp
│   │   ├── jerror.cpp
│   │   ├── jfdctflt.cpp
│   │   ├── jfdctfst.cpp
│   │   ├── jfdctint.cpp
│   │   ├── jidctflt.cpp
│   │   ├── jidctfst.cpp
│   │   ├── jidctint.cpp
│   │   ├── jidctred.cpp
│   │   ├── jmemmgr.cpp
│   │   ├── jmemnobs.cpp
│   │   ├── jpegapi.cpp
│   │   ├── jquant1.cpp
│   │   ├── jquant2.cpp
│   │   ├── jutils.cpp
│   │   ├── makefile
│   │   ├── memcmp.c
│   │   ├── memcpy.c
│   │   ├── memset.c
│   │   ├── mffst.cpp
│   │   ├── mfint.cpp
│   │   ├── mifst.cpp
│   │   ├── miint.cpp
│   │   ├── pffst.cpp
│   │   ├── pfint.cpp
│   │   ├── pifst.cpp
│   │   ├── piint.cpp
│   │   ├── sources
│   │   ├── srccpp.inc
│   │   ├── stdafx.h
│   │   └── tnapi.cpp
│   ├── tools/
│   │   ├── makefile
│   │   ├── sources
│   │   └── uadump.cpp
│   ├── unicpp/
│   │   ├── ntcpp/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── w95cpp/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── adjust.cpp
│   │   ├── admoveri.cpp
│   │   ├── admovr2.h
│   │   ├── advanced.cpp
│   │   ├── advanced.h
│   │   ├── colorctrl.cpp
│   │   ├── colorctrl.h
│   │   ├── cpymovto.cpp
│   │   ├── dback.cpp
│   │   ├── dback.h
│   │   ├── dbackp.cpp
│   │   ├── dbackp.h
│   │   ├── dcomp.cpp
│   │   ├── dcomp.h
│   │   ├── dcompp.cpp
│   │   ├── dcompp.h
│   │   ├── dde.cpp
│   │   ├── deskcls.cpp
│   │   ├── deskcls.h
│   │   ├── deskhtm.h
│   │   ├── deskhtml.cpp
│   │   ├── deskhtml.h
│   │   ├── deskmovr.cpp
│   │   ├── deskmovr.h
│   │   ├── deskstat.cpp
│   │   ├── deskstat.h
│   │   ├── desktop.cpp
│   │   ├── dirs
│   │   ├── dsubscri.cpp
│   │   ├── dsubscri.h
│   │   ├── dutil.cpp
│   │   ├── dutil.h
│   │   ├── dvoc.cpp
│   │   ├── dvutil.cpp
│   │   ├── fldoppsx.cpp
│   │   ├── hnfblock.h
│   │   ├── libx.cpp
│   │   ├── local.h
│   │   ├── mimeflt.cpp
│   │   ├── msstkppg.h
│   │   ├── options.cpp
│   │   ├── options.h
│   │   ├── propbag.cpp
│   │   ├── resource.h
│   │   ├── schedule.h
│   │   ├── sdmigwiz.cpp
│   │   ├── sendto.cpp
│   │   ├── shell32.rc
│   │   ├── shellprv.h
│   │   ├── shfvocx.cpp
│   │   ├── srccpp.inc
│   │   ├── startmnu.cpp
│   │   ├── stdafx.h
│   │   ├── utils.cpp
│   │   └── utils.h
│   ├── winnt/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── _security.h
│   ├── ab16a64.bmp
│   ├── ab256a64.bmp
│   ├── about.c
│   ├── about16.bmp
│   ├── about256.bmp
│   ├── aboutembedded16.bmp
│   ├── aboutembedded256.bmp
│   ├── abouthome16.bmp
│   ├── abouthome256.bmp
│   ├── actdesk.h
│   ├── addnp.ico
│   ├── adeskoff.ico
│   ├── adeskon.ico
│   ├── apdlg.cpp
│   ├── apdlg.h
│   ├── apdlglog.cpp
│   ├── apdlglog.h
│   ├── apithk.c
│   ├── apithk.h
│   ├── app.ico
│   ├── app_osk.ico
│   ├── apprmdlg.cpp
│   ├── apprmdlg.h
│   ├── argvw.c
│   ├── ascstr.h
│   ├── assocarray.cpp
│   ├── atldisp.h
│   ├── attribs.avi
│   ├── attribs.ico
│   ├── audioplayer.ico
│   ├── autocm.cpp
│   ├── backup.ico
│   ├── balmsg.cpp
│   ├── balmsg.h
│   ├── band16.bmp
│   ├── band256.bmp
│   ├── basedlg.cpp
│   ├── basedlg.h
│   ├── basefvcb.h
│   ├── batfile.ico
│   ├── bbckfldr.cpp
│   ├── bitbuck.c
│   ├── bitbuck.h
│   ├── blankcd.ico
│   ├── bldtrack.h
│   ├── bookmk.c
│   ├── bookmk.h
│   ├── brand256_big.bmp
│   ├── brand256_med.bmp
│   ├── brand256_sml.bmp
│   ├── brand_big.bmp
│   ├── brand_med.bmp
│   ├── brand_sml.bmp
│   ├── brfcase.h
│   ├── brffldr.cpp
│   ├── brflg.bmp
│   ├── brfsm.bmp
│   ├── browse.cpp
│   ├── burncd.ico
│   ├── burneras.avi
│   ├── burnstag.avi
│   ├── burntocd.avi
│   ├── buytasks.h
│   ├── cabstate.c
│   ├── camera.ico
│   ├── category.cpp
│   ├── category.h
│   ├── cdaudio.ico
│   ├── cdaudioap.ico
│   ├── cdaudioplus.ico
│   ├── cdburn.cpp
│   ├── cdburn.h
│   ├── cdburnfldr.cpp
│   ├── cdburnheader.bmp
│   ├── cdburnwiz.bmp
│   ├── cdempty.ico
│   ├── cdmedia.h
│   ├── cdovrwrt.ico
│   ├── cdr.ico
│   ├── cdrom.ico
│   ├── cdrw.ico
│   ├── cdstaged.ico
│   ├── cellphone.ico
│   ├── check.ico
│   ├── checkdlg.ico
│   ├── chkdsk.ico
│   ├── chkload.bat
│   ├── clientxi.cpp
│   ├── clnburn.ico
│   ├── clsobj.c
│   ├── clsobj.h
│   ├── colhndlr.cpp
│   ├── combview.cpp
│   ├── compfind.ico
│   ├── compflsh.ico
│   ├── confirmationui.cpp
│   ├── confirmationui.h
│   ├── contextmenu.cpp
│   ├── contextmenu.h
│   ├── control.h
│   ├── control.ico
│   ├── control1.c
│   ├── copy.c
│   ├── copy.h
│   ├── copy.ico
│   ├── copyfgd.cpp
│   ├── copyhook.c
│   ├── cpaccess.ico
│   ├── cpaction.cpp
│   ├── cpaction.h
│   ├── cpappearance.ico
│   ├── cparp.ico
│   ├── cpassist.ico
│   ├── cpduihlp.cpp
│   ├── cpduihlp.h
│   ├── cpguids.cpp
│   ├── cpguids.h
│   ├── cphardware.ico
│   ├── cplfld.ico
│   ├── cplfld32.ico
│   ├── cplnkele.cpp
│   ├── cplnkele.h
│   ├── cplobj.c
│   ├── cpnamespc.cpp
│   ├── cpnamespc.h
│   ├── cpnetwork.ico
│   ├── cpother.ico
│   ├── cpperf.ico
│   ├── cpregional.ico
│   ├── cpsounds.ico
│   ├── cptaskarrow.ico
│   ├── cpuiele.cpp
│   ├── cpuiele.h
│   ├── cpusers.ico
│   ├── cputil.cpp
│   ├── cputil.h
│   ├── cpview.cpp
│   ├── cpview.h
│   ├── cpview.uix
│   ├── cpviewp.h
│   ├── csc.ico
│   ├── csearch.avi
│   ├── cstfave.ico
│   ├── cstfind.ico
│   ├── csthelp.ico
│   ├── cstlgoff.ico
│   ├── cstprogs.ico
│   ├── cstrdocs.ico
│   ├── cstrings.c
│   ├── cstrings.h
│   ├── cstrun.ico
│   ├── cstshutd.ico
│   ├── cststngs.ico
│   ├── cstundck.ico
│   ├── ctllogic.cpp
│   ├── ctllogic.h
│   ├── ctrlfldr.cpp
│   ├── ctrlxicon.cpp
│   ├── dataprv.cpp
│   ├── dataprv.h
│   ├── datautil.cpp
│   ├── datautil.h
│   ├── dbcs.c
│   ├── dblclick.ico
│   ├── debug.c
│   ├── defclsf.c
│   ├── defcm.cpp
│   ├── defcm.h
│   ├── defpfile.ico
│   ├── defprint.ico
│   ├── defprnet.ico
│   ├── defrag.ico
│   ├── defview.cpp
│   ├── defview.h
│   ├── defviewcoldlg.cpp
│   ├── defviewlegacy.cpp
│   ├── defviewlegacy.h
│   ├── defviewp.h
│   ├── defvphst.cpp
│   ├── defvphst.h
│   ├── defxicon.cpp
│   ├── delete.ico
│   ├── delfile.ico
│   ├── delfld.ico
│   ├── delmul.ico
│   ├── deskfldr.cpp
│   ├── deskfldr.h
│   ├── desktop.ico
│   ├── dirs
│   ├── disconn.ico
│   ├── dlglogic.cpp
│   ├── dlglogic.h
│   ├── dll.cpp
│   ├── dllfile.ico
│   ├── dmidi.ico
│   ├── docassoc.ico
│   ├── docfind.ico
│   ├── document.ico
│   ├── dos01.ico
│   ├── dos02.ico
│   ├── dos03.ico
│   ├── dos04.ico
│   ├── dos05.ico
│   ├── dos06.ico
│   ├── dos07.ico
│   ├── dos08.ico
│   ├── dos09.ico
│   ├── dos10.ico
│   ├── dos11.ico
│   ├── dos12.ico
│   ├── dos13.ico
│   ├── dos14.ico
│   ├── dos15.ico
│   ├── dos16.ico
│   ├── dos17.ico
│   ├── dos18.ico
│   ├── dos19.ico
│   ├── dos20.ico
│   ├── dos21.ico
│   ├── download.avi
│   ├── dragdrop.cpp
│   ├── drawpie.c
│   ├── drawpie.h
│   ├── drive35.ico
│   ├── drive525.ico
│   ├── drivecd.ico
│   ├── drivedsc.ico
│   ├── drivehar.ico
│   ├── drivenet.ico
│   ├── driveram.ico
│   ├── driverem.ico
│   ├── drives.h
│   ├── drivfldr.cpp
│   ├── drivxicon.cpp
│   ├── drvunk.ico
│   ├── drvx.cpp
│   ├── duidrag.cpp
│   ├── duidrag.h
│   ├── duihost.cpp
│   ├── duihost.h
│   ├── duiinfo.cpp
│   ├── duiinfo.h
│   ├── duilist.cpp
│   ├── duilist.h
│   ├── duisec.cpp
│   ├── duisec.h
│   ├── duitask.cpp
│   ├── duitask.h
│   ├── duiview.cpp
│   ├── duiview.h
│   ├── dvdap.ico
│   ├── dvddrive.ico
│   ├── dvdr.ico
│   ├── dvdram.ico
│   ├── dvdrom.ico
│   ├── dvdrw.ico
│   ├── dvmenu.cpp
│   ├── dvtasks.cpp
│   ├── dvtasks.h
│   ├── dvthumbnail.cpp
│   ├── dynastg.cpp
│   ├── eballoon.cpp
│   ├── eballoon.h
│   ├── empty.ico
│   ├── encrypt.exe
│   ├── endcut.mid
│   ├── enumidlist.cpp
│   ├── enumidlist.h
│   ├── enumuicommand.cpp
│   ├── enumuicommand.h
│   ├── erascd.ico
│   ├── exec.c
│   ├── exec2nt.c
│   ├── execute.cpp
│   ├── executil.cpp
│   ├── exedrop.cpp
│   ├── exit.ico
│   ├── expenv.c
│   ├── extract.c
│   ├── fassoc.cpp
│   ├── fassoc.h
│   ├── fave.ico
│   ├── faxdef.ico
│   ├── faxing.ico
│   ├── faxmon.ico
│   ├── faxndef.ico
│   ├── faxnet.ico
│   ├── filecopy.avi
│   ├── filedel.avi
│   ├── filedelr.avi
│   ├── fileenum.cpp
│   ├── filefldr.cpp
│   ├── filefldr.h
│   ├── fileicon.cpp
│   ├── filemove.avi
│   ├── filenuke.avi
│   ├── fileop.h
│   ├── filetbl.cpp
│   ├── filetbl.h
│   ├── filetype.cpp
│   ├── filmstrp.ico
│   ├── filtgrep.cpp
│   ├── filtgrep.h
│   ├── findband.cpp
│   ├── findband.h
│   ├── findcmd.cpp
│   ├── findcomp.avi
│   ├── finddlg.cpp
│   ├── finddlg.h
│   ├── findds.ico
│   ├── findfile.avi
│   ├── findfilter.cpp
│   ├── findfilter.h
│   ├── findfldr.cpp
│   ├── fldrcust.cpp
│   ├── fldrscut.cpp
│   ├── fldsets.c
│   ├── folder.cpp
│   ├── folder.h
│   ├── folder.ico
│   ├── folder.uix
│   ├── folder48.bmp
│   ├── folder80.bmp
│   ├── folderop.ico
│   ├── folderthumb.cpp
│   ├── foldertip.cpp
│   ├── foldertypes.h
│   ├── folderviewhost.cpp
│   ├── foldopt.ico
│   ├── foldview.ico
│   ├── fonfile.ico
│   ├── format.cpp
│   ├── fsassoc.cpp
│   ├── fsdata.cpp
│   ├── fsdata.h
│   ├── fsdrptgt.cpp
│   ├── fsearch.avi
│   ├── fsmenu.cpp
│   ├── fsmenu.h
│   ├── fsrchdef.bmp
│   ├── fsrchhot.bmp
│   ├── fstree.cpp
│   ├── fstreex.h
│   ├── ftaction.cpp
│   ├── ftaction.h
│   ├── ftadv.cpp
│   ├── ftadv.h
│   ├── ftascstr.cpp
│   ├── ftascstr.h
│   ├── ftassoc.cpp
│   ├── ftassoc.h
│   ├── ftcmmn.h
│   ├── ftdlg.cpp
│   ├── ftdlg.h
│   ├── ftedit.cpp
│   ├── ftedit.h
│   ├── ftenum.cpp
│   ├── ftenum.h
│   ├── ftprop.cpp
│   ├── ftprop.h
│   ├── futil.c
│   ├── genapps.ico
│   ├── genericmusicdoc.ico
│   ├── genmixedmediadoc.ico
│   ├── genvideodoc.ico
│   ├── group.ico
│   ├── guids.h
│   ├── hash.c
│   ├── help.c
│   ├── helpcold.cur
│   ├── helpdoc.ico
│   ├── helphot.cur
│   ├── highcontrast.ico
│   ├── htt.ico
│   ├── httpprn.ico
│   ├── httpprnt.ico
│   ├── hwcmmn.cpp
│   ├── hwcmmn.h
│   ├── hwctprmp.h
│   ├── hwprompt.h
│   ├── hwshlexc.cpp
│   ├── idlcomm.h
│   ├── idldata.cpp
│   ├── idldata.h
│   ├── idldrop.cpp
│   ├── idldrop.h
│   ├── idlist.cpp
│   ├── idltree.cpp
│   ├── idltree.h
│   ├── ids.h
│   ├── inffile.ico
│   ├── info.ico
│   ├── infotip.cpp
│   ├── infotip.h
│   ├── inifile.ico
│   ├── inistg.cpp
│   ├── init.c
│   ├── isearch.avi
│   ├── isproc.cpp
│   ├── isproc.h
│   ├── item.cpp
│   ├── item.ico
│   ├── itemhelp.cpp
│   ├── jazdrive.ico
│   ├── limitinput.cpp
│   ├── link.ico
│   ├── linkmrge.bmp
│   ├── linkprop.cpp
│   ├── linkwnd.cpp
│   ├── lnkcon.c
│   ├── lnkcon.h
│   ├── lnkfnt.c
│   ├── lnkmisc.c
│   ├── lnkprev.c
│   ├── logoff.ico
│   ├── lowdisk.cpp
│   ├── lstrfns.c
│   ├── lstrfns.h
│   ├── lvutil.c
│   ├── lvutil.h
│   ├── magnify.ico
│   ├── mailfl.ico
│   ├── mainver.mid
│   ├── makefile.inc
│   ├── malloc.c
│   ├── mcopy.cur
│   ├── mergfldr.cpp
│   ├── mergfldr.h
│   ├── mixctnt.cpp
│   ├── mixctnt.h
│   ├── mkhelp.cpp
│   ├── monitor.bmp
│   ├── mountvol.cpp
│   ├── mov.ico
│   ├── move.ico
│   ├── msdos.ico
│   ├── msgbox.c
│   ├── msn.ico
│   ├── mstick.ico
│   ├── mstickw.ico
│   ├── mtpt.h
│   ├── mtpt2.cpp
│   ├── mtptarun2.cpp
│   ├── mtptevnt.cpp
│   ├── mtptis2.cpp
│   ├── mtptl.h
│   ├── mtptl2.cpp
│   ├── mtptlis.cpp
│   ├── mtptmgmt2.cpp
│   ├── mtptr.h
│   ├── mtptr2.cpp
│   ├── mtptris.cpp
│   ├── muldoc.ico
│   ├── mulprsht.cpp
│   ├── multi.ico
│   ├── mxctdlg.h
│   ├── mydocs.ico
│   ├── mydocsfldr.cpp
│   ├── mymusic.ico
│   ├── mynet.ico
│   ├── mynetold.ico
│   ├── mypics.ico
│   ├── myvideos.ico
│   ├── nametrans.cpp
│   ├── narrator.ico
│   ├── ndscont.ico
│   ├── netapi.cpp
│   ├── netcrawl.cpp
│   ├── netfind.cpp
│   ├── netfldr.cpp
│   ├── netfol1.ico
│   ├── netview.h
│   ├── network.ico
│   ├── newfldr.ico
│   ├── newnetpl.ico
│   ├── newprn.ico
│   ├── newres.h
│   ├── nofx.mid
│   ├── none.ico
│   ├── noopenlist.inf
│   ├── nothunk.c
│   ├── nswalk.cpp
│   ├── nuke.ico
│   ├── null.cur
│   ├── obex.h
│   ├── obexerr.h
│   ├── ole2def.c
│   ├── ole2dup.c
│   ├── ole2dup.h
│   ├── ole2dup2.c
│   ├── opcfldr.ico
│   ├── openwith.cpp
│   ├── openwith.h
│   ├── opticaldrive.ico
│   ├── os.c
│   ├── os.h
│   ├── ovrlayid.h
│   ├── ovrlaymn.cpp
│   ├── ovrlaymn.h
│   ├── passwd.ico
│   ├── path.c
│   ├── pchcpp.cpp
│   ├── pchcpp.h
│   ├── pcmcia.ico
│   ├── pfmfile.ico
│   ├── pickicon.c
│   ├── pics.ico
│   ├── pidl.h
│   ├── pifdat.c
│   ├── piffnt.c
│   ├── piffntp.h
│   ├── pifhot.c
│   ├── pifhotp.h
│   ├── pifinf.c
│   ├── pifinfp.h
│   ├── piflib.c
│   ├── pifmem.c
│   ├── pifmgr.c
│   ├── pifmgrp.h
│   ├── pifmsc.c
│   ├── pifprg.c
│   ├── pifsub.c
│   ├── pifvid.c
│   ├── play.ico
│   ├── plusmrge.bmp
│   ├── pocketpc.ico
│   ├── precomp.h
│   ├── prefs.ico
│   ├── printer.h
│   ├── printer.ico
│   ├── printer1.c
│   ├── printof.ico
│   ├── privshl.h
│   ├── prndrop.cpp
│   ├── prnfld.ico
│   ├── prnfldr.cpp
│   ├── prnfldr.h
│   ├── prnnet.ico
│   ├── prnpause.ico
│   ├── prnprefs.ico
│   ├── prnprops.ico
│   ├── prnqueue.ico
│   ├── prnrsume.ico
│   ├── prnshare.ico
│   ├── prntpics.ico
│   ├── prop.cpp
│   ├── prop.h
│   ├── propsht.h
│   ├── proxynt.c
│   ├── prshtcpp.cpp
│   ├── prshtcpp.h
│   ├── prtprop.c
│   ├── psdocurd.c
│   ├── psxa.c
│   ├── publish.ico
│   ├── rdrag.c
│   ├── recclean.cpp
│   ├── recclean.h
│   ├── recdocs.cpp
│   ├── recdocs.h
│   ├── recy2old.ico
│   ├── recycle2.ico
│   ├── recycler.ico
│   ├── recycold.ico
│   ├── regenv.c
│   ├── regfldr.cpp
│   ├── reglist.c
│   ├── reglist.h
│   ├── regsprtb.cpp
│   ├── regsprtb.h
│   ├── regsuprt.cpp
│   ├── regsuprt.h
│   ├── regtreeitems.cpp
│   ├── reminder.cpp
│   ├── ren.ico
│   ├── rename.ico
│   ├── repfld.ico
│   ├── replace.ico
│   ├── resitems.ico
│   ├── resource.h
│   ├── restart.c
│   ├── rgsprtc.cpp
│   ├── rgsprtc.h
│   ├── rna.ico
│   ├── rscchvr.cpp
│   ├── rscchvr.h
│   ├── rssubdat.cpp
│   ├── rssubdat.h
│   ├── rundlg.cpp
│   ├── rundlg.ico
│   ├── rundll32.c
│   ├── sandisk.ico
│   ├── scanner.ico
│   ├── scffile.cpp
│   ├── scnotify.cpp
│   ├── scnotifyp.h
│   ├── scopy.cur
│   ├── search.avi
│   ├── secdigmem.ico
│   ├── securent.cpp
│   ├── securent.h
│   ├── security.cpp
│   ├── security.ico
│   ├── selfreg.inx
│   ├── sencrypt.cpp
│   ├── sencrypt.h
│   ├── sendfax.ico
│   ├── server.ico
│   ├── setdskbg.ico
│   ├── sfstorage.cpp
│   ├── sfstorage.h
│   ├── sfvcmpt.cpp
│   ├── sfvext.cpp
│   ├── shapi.cpp
│   ├── share.ico
│   ├── shared.c
│   ├── sharedfldr.cpp
│   ├── sharefldr.ico
│   ├── sharetask.ico
│   ├── shcombox.cpp
│   ├── shcombox.h
│   ├── shell.h
│   ├── shell32.inc
│   ├── shell32.rc
│   ├── shell32.rcv
│   ├── shell32.src
│   ├── shell32p.h
│   ├── shelldlg.h
│   ├── shelllnk.cpp
│   ├── shelllnk.h
│   ├── shellprv.h
│   ├── shellvm.h
│   ├── shitemid.h
│   ├── shl1632.thk
│   ├── shlexec.h
│   ├── shlexec2.c
│   ├── shlnot.cpp
│   ├── shlobjs.cpp
│   ├── shlunimp.c
│   ├── shpif.cpp
│   ├── shprsht.c
│   ├── shtdndlg.c
│   ├── singlclk.ico
│   ├── slowfile.ico
│   ├── smartmed.ico
│   ├── sndaudcd.ico
│   ├── sortdn.bmp
│   ├── sortup.bmp
│   ├── srcc.inc
│   ├── srccpp.inc
│   ├── srvprop.ico
│   ├── startpin.cpp
│   ├── stcpanel.ico
│   ├── stcprogs.ico
│   ├── stdocs.ico
│   ├── steject.ico
│   ├── stfav.ico
│   ├── stfind.ico
│   ├── stflogof.ico
│   ├── stfonts.ico
│   ├── stfpwrof.ico
│   ├── stg2stgx.cpp
│   ├── stgenum.cpp
│   ├── stgenum.h
│   ├── stgfldr.cpp
│   ├── stgutil.cpp
│   ├── stgutil.h
│   ├── sthelp.ico
│   ├── sti.ico
│   ├── storage.cpp
│   ├── stprntrs.ico
│   ├── stprogs.ico
│   ├── stream.c
│   ├── strun.ico
│   ├── stsetngs.ico
│   ├── stshutd.ico
│   ├── stsprogs.ico
│   ├── stsuspd.ico
│   ├── sttaskbr.ico
│   ├── su_background_24.bmp
│   ├── su_background_8.bmp
│   ├── su_buttons.bmp
│   ├── su_flag_24.bmp
│   ├── su_flag_8.bmp
│   ├── subdata.cpp
│   ├── subdata.h
│   ├── switchuserdialog.cpp
│   ├── switchuserdialog.h
│   ├── syreclen.cpp
│   ├── sysfile.ico
│   ├── tapedrive.ico
│   ├── tb_ext_def_16.bmp
│   ├── tb_ext_def_24.bmp
│   ├── tb_ext_hot_16.bmp
│   ├── tb_ext_hot_24.bmp
│   ├── tb_go_def_20.bmp
│   ├── tb_go_hot_20.bmp
│   ├── tb_ie_def_16.bmp
│   ├── tb_ie_def_24.bmp
│   ├── tb_ie_hot_16.bmp
│   ├── tb_ie_hot_24.bmp
│   ├── tb_sh_def_16.bmp
│   ├── tb_sh_def_24.bmp
│   ├── tb_sh_hot_16.bmp
│   ├── tb_sh_hot_24.bmp
│   ├── thumbnailgen.cpp
│   ├── thumbutil.cpp
│   ├── thumbutil.h
│   ├── thunktxt.c
│   ├── tlist.h
│   ├── tooltip.cpp
│   ├── tooltip.h
│   ├── tracker.cpp
│   ├── tree.ico
│   ├── treewalk.cpp
│   ├── treewalk.h
│   ├── treewkcb.cpp
│   ├── treewkcb.h
│   ├── truetype.bmp
│   ├── ttffile.ico
│   ├── txtfile.ico
│   ├── uevttmr.cpp
│   ├── uevttmr.h
│   ├── undo.c
│   ├── undo.h
│   ├── userpict.cpp
│   ├── util.cpp
│   ├── util.h
│   ├── utilmgr.ico
│   ├── utilnt.c
│   ├── version.c
│   ├── video.ico
│   ├── videocam.ico
│   ├── viewcomm.c
│   ├── views.h
│   ├── viewstate.cpp
│   ├── viewstate.h
│   ├── vwsldshw.ico
│   ├── w32utils.h
│   ├── webmusic.ico
│   ├── webprn.ico
│   ├── webserviceerror.htm
│   ├── websvc.cpp
│   ├── webvwoff.ico
│   ├── webvwon.ico
│   ├── winapps.ico
│   ├── windowsshell.manifest
│   ├── wirelessfldr.cpp
│   ├── wirelessfolder.reg
│   ├── wizard.bmp
│   ├── wizard.ico
│   ├── world.ico
│   ├── wupdate.ico
│   ├── xiconwrap.cpp
│   ├── xiconwrap.h
│   ├── ynlist.c
│   ├── ynlist.h
│   ├── zipdrive.ico
│   └── zipnomedia.ico
├── shelldrt/
│   ├── makefile
│   ├── readme.txt
│   ├── resource.h
│   ├── shelldrt.cpp
│   ├── shelldrt.h
│   ├── shelldrt.rc
│   ├── sources
│   ├── stdafx.cpp
│   └── stdafx.h
├── shlwapi/
│   ├── dll/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── shlwapi.bmap
│   │   ├── shlwapi.fmap
│   │   └── sources
│   ├── nt5api/
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   └── sources
│   ├── resdll/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── srca/
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── srccpp/
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── srcw/
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── aboutinf.cpp
│   ├── apithk.c
│   ├── apithk.h
│   ├── apithk.inc
│   ├── assoc.h
│   ├── assocapi.cpp
│   ├── assocelem.cpp
│   ├── assocw2k.cpp
│   ├── color.c
│   ├── connect.cpp
│   ├── datablok.cpp
│   ├── debug.c
│   ├── dirs
│   ├── dll.c
│   ├── fda.c
│   ├── fstream.cpp
│   ├── gcount.cpp
│   ├── gnumakefile
│   ├── helpmb.cpp
│   ├── httpfnc.cpp
│   ├── ids.h
│   ├── inistr.cpp
│   ├── itfwrap.cpp
│   ├── machinfo.cpp
│   ├── menu.c
│   ├── mime.cpp
│   ├── mirror.c
│   ├── mlui.cpp
│   ├── mlui.h
│   ├── native.cpp
│   ├── nullstm.cpp
│   ├── nullstm.h
│   ├── ole2dup.c
│   ├── palette.c
│   ├── palette.h
│   ├── path.c
│   ├── priv.h
│   ├── privpath.h
│   ├── propbag.cpp
│   ├── qistub.cpp
│   ├── readme.txt
│   ├── reg.c
│   ├── regsrc.cpp
│   ├── regw.cpp
│   ├── security.cpp
│   ├── security.ico
│   ├── shared.c
│   ├── shellacl.c
│   ├── shlwapi.inc
│   ├── shlwapi.manifest
│   ├── shlwapi.rc
│   ├── shlwapi.rcv
│   ├── shlwapi.src
│   ├── shlwaplc.rc
│   ├── shperf.c
│   ├── stream.cpp
│   ├── stream.h
│   ├── strings.c
│   ├── strings.h
│   ├── strmwrap.cpp
│   ├── strtype.c
│   ├── threads.h
│   ├── thunk.h
│   ├── time.cpp
│   ├── tpsclass.h
│   ├── tpstimer.cpp
│   ├── tpstimer.h
│   ├── tpsutil.cpp
│   ├── tpswait.cpp
│   ├── tpswait.h
│   ├── tpswork.cpp
│   ├── tpswork.h
│   ├── uastrfnc.c
│   ├── uniansi.c
│   ├── unicwrap.cpp
│   ├── unicwrap.h
│   ├── unixstuff.c
│   ├── unixstuff.h
│   ├── urlpars.cpp
│   ├── util.cpp
│   └── wsprintf.c
├── sld/
│   ├── build/
│   │   ├── makefile
│   │   ├── readme.txt
│   │   ├── shellappsupport_generated_regsettings.inf
│   │   ├── shellcontentcursors_generated_regsettings.inf
│   │   ├── shellcontentscreensavers_generated_regsettings.inf
│   │   ├── shellcontrolpanelitems_generated_regsettings.inf
│   │   ├── shellcontrolpanelitems_generated_regsettings_pro.inf
│   │   ├── shellcore_generated_regsettings.inf
│   │   ├── shelldeadregkeys_generated_regsettings.inf
│   │   ├── shellexplorer_generated_regsettings.inf
│   │   ├── shellexplorer_generated_regsettings_ads.inf
│   │   ├── shellexplorer_generated_regsettings_pro.inf
│   │   ├── shellgrpconv_generated_regsettings.inf
│   │   ├── shellhyperterminal_generated_regsettings.inf
│   │   ├── shellmspaint_generated_regsettings.inf
│   │   ├── shellnamespaces_generated_regsettings.inf
│   │   ├── shellnotepad_generated_regsettings.inf
│   │   ├── shellutilities_generated_regsettings.inf
│   │   ├── shelluxtheme_generated_regsettings.inf
│   │   ├── shellwordpad_generated_regsettings.inf
│   │   └── sources
│   ├── _wordpad_text_converters_component_description.htm
│   ├── makefile
│   ├── shell__accessories_applets_{c8406c39-61c8-46d0-9825-2f6ba32e3a85}.sld
│   ├── shell__accessories_communications_applets_{f382319f-c264-49fd-a4d9-e179230f81f0}.sld
│   ├── shell__accessories_games_applets_{6dc5a2d8-9e46-4de7-aecc-a1a80c892975}.sld
│   ├── shell__accessories_system_tools_applets_{766b6c05-ed35-491e-a7d9-5ad920f015dc}.sld
│   ├── shell__application_support.sld
│   ├── shell__base_support_binares_{e2ed6c8f-06f3-408f-9b81-4207ead8e693}.sld
│   ├── shell__comctl32_v5_{7ba73e5f-8bf6-470f-b812-7cd6f9e01af4}.sld
│   ├── shell__comctl32_v6_{ff452049-335a-4f07-a4c6-2252f65df938}.sld
│   ├── shell__common_file_dialogs_{484a1eb5-e7f0-454e-8afd-ea11be58c73b}.sld
│   ├── shell__content_-_cursors_{c2184e92-f38b-4737-8ca3-406e36f82e6f}.sld
│   ├── shell__content_-_desktop_wallpaper_{8ac27be7-598e-4482-8c63-b5be10de1975}.sld
│   ├── shell__content_-_screen_savers_{7b577517-bd7d-4653-b134-bacf68cd79b6}.sld
│   ├── shell__control_panel_items_{60f8affd-a118-4f1b-a1e6-87e039e11cad}.sld
│   ├── shell__core_{513395a0-9c0a-4791-b846-c67941f84e3f}.sld
│   ├── shell__down-level_shell_compat_{0fd12d52-d58e-4f50-b47c-f4f5db0b581a}.sld
│   ├── shell__explorer_application_{df92b309-9012-4ee1-ace9-652cf13e5f6a}.sld
│   ├── shell__images_and_media_ads.sld
│   ├── shell__images_and_media_{cd5719db-8754-4c50-9028-e6409f719cc4}.sld
│   ├── shell__legacy_registration_wizard_{dcdfb5fe-4d63-4365-b68b-b4b2d7b2ef06}.sld
│   ├── shell__legacy_support_{94030b91-7afd-4404-afda-917114961058}.sld
│   ├── shell__luna_visual_style_{2c75973e-872a-473e-acda-a23ff08b724b}.sld
│   ├── shell__namespaces_{7115cecd-e88c-43a6-b686-26a4750a95d8}.sld
│   ├── shell__utility_applets_{7b5024f1-40a2-4c03-a9f3-9f05f918f3f2}.sld
│   ├── shell__wordpad_text_converters.sld
│   ├── shell_base__console_app_properties_dialog_{e4b56f3f-4225-42a4-88a3-3bdb564d114c}.sld
│   ├── shell_ie__shared_binaries_{dec24d4f-210d-4899-93a2-f76eadd1bebd}.sld
│   ├── shell_networking__network_setup_wizard.sld
│   ├── shellappsupport_generated_regsettings.inf.sld
│   ├── shellcontentcursors_generated_regsettings.inf.sld
│   ├── shellcontentscreensavers_generated_regsettings.inf.sld
│   ├── shellcontrolpanelitems_generated_regsettings.inf.sld
│   ├── shellcontrolpanelitems_generated_regsettings_pro.inf.sld
│   ├── shellcore_generated_regsettings.inf.sld
│   ├── shelldeadregkeys_generated_regsettings.inf.sld
│   ├── shellexplorer_generated_regsettings.inf.sld
│   ├── shellexplorer_generated_regsettings_ads.inf.sld
│   ├── shellexplorer_generated_regsettings_pro.inf.sld
│   ├── shellgrpconv_generated_regsettings.inf.sld
│   ├── shellhyperterminal_generated_regsettings.inf.sld
│   ├── shellmspaint_generated_regsettings.inf.sld
│   ├── shellnamespaces_generated_regsettings.inf.sld
│   ├── shellnotepad_generated_regsettings.inf.sld
│   ├── shellutilities_generated_regsettings.inf.sld
│   ├── shelluxtheme_generated_regsettings.inf.sld
│   ├── shellwordpad_generated_regsettings.inf.sld
│   ├── sources
│   └── whatwebuild.txt
├── themes/
│   ├── clipper/
│   │   ├── bordertest.bmp
│   │   ├── button.bmp
│   │   ├── button_trans.bmp
│   │   ├── buttonblue.bmp
│   │   ├── buttonblue_trans.bmp
│   │   ├── checkbox.bmp
│   │   ├── checkbox13.bmp
│   │   ├── checkbox16.bmp
│   │   ├── checkbox25.bmp
│   │   ├── chevron.bmp
│   │   ├── chevronblue.bmp
│   │   ├── chevtrans.bmp
│   │   ├── clean.bat
│   │   ├── clipper.cpp
│   │   ├── clipper.dsp
│   │   ├── clipper.dsw
│   │   ├── clipper.h
│   │   ├── clipper.ico
│   │   ├── clipper.ncb
│   │   ├── clipper.opt
│   │   ├── clipper.rc
│   │   ├── glyph.bmp
│   │   ├── glyph_trans.bmp
│   │   ├── glyphbg.bmp
│   │   ├── lunapushbutton.bmp
│   │   ├── makefile
│   │   ├── progresschunk.bmp
│   │   ├── progresstrack.bmp
│   │   ├── radio.bmp
│   │   ├── radio13.bmp
│   │   ├── radio16.bmp
│   │   ├── radio25.bmp
│   │   ├── radio_alpha.bmp
│   │   ├── radio_trans.bmp
│   │   ├── radiobutton16.bmp
│   │   ├── radiobutton24.bmp
│   │   ├── radiobutton32.bmp
│   │   ├── resource.h
│   │   ├── scrollarrowglyphs.bmp
│   │   ├── scrollarrowglyphssmall.bmp
│   │   ├── scrollarrows.bmp
│   │   ├── small.ico
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── imagecon/
│   │   ├── imagecon.cpp
│   │   ├── imagecon.dsp
│   │   ├── imagecon.rc
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sample.png
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── inc/
│   │   ├── autos.h
│   │   ├── cfile.h
│   │   ├── errors.h
│   │   ├── loader.h
│   │   ├── log.h
│   │   ├── logopts.h
│   │   ├── ntl.h
│   │   ├── ntleng.h
│   │   ├── ntlparse.h
│   │   ├── parser.h
│   │   ├── scanner.h
│   │   ├── signing.h
│   │   ├── simpstr.h
│   │   ├── stringtable.h
│   │   ├── stringtable.rc
│   │   ├── syscolors.h
│   │   ├── sysmetrics.h
│   │   ├── themefile.h
│   │   ├── themeldr.h
│   │   ├── tmreg.h
│   │   ├── tmutils.h
│   │   └── utils.h
│   ├── packthem/
│   │   ├── localsign.cpp
│   │   ├── localsign.h
│   │   ├── makefile
│   │   ├── packthem.cpp
│   │   ├── packthem.dsp
│   │   ├── packthem.rc
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── preview/
│   │   ├── bird.bmp
│   │   ├── bluegray.bmp
│   │   ├── gray.bmp
│   │   ├── makefile
│   │   ├── pinkgray.bmp
│   │   ├── preview.cpp
│   │   ├── preview.dsp
│   │   ├── preview.ico
│   │   ├── preview.rc
│   │   ├── radiobuttons.png
│   │   ├── resource.h
│   │   ├── sample.png
│   │   ├── small.ico
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   └── white.bmp
│   ├── test/
│   │   ├── apicompare/
│   │   │   ├── apicompare.cpp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── ctlperf/
│   │   │   ├── res/
│   │   │   │   └── ctlperf.ico
│   │   │   ├── aboutdlg.h
│   │   │   ├── ctlperf.cpp
│   │   │   ├── ctlperf.dsp
│   │   │   ├── ctlperf.dsw
│   │   │   ├── ctlperf.exe.manifest
│   │   │   ├── ctlperf.ini
│   │   │   ├── ctlperf.rc
│   │   │   ├── ctlperfmk.dsp
│   │   │   ├── ctlperfview.cpp
│   │   │   ├── ctlperfview.h
│   │   │   ├── mainfrm.h
│   │   │   ├── makefile
│   │   │   ├── perflog.cpp
│   │   │   ├── perflog.h
│   │   │   ├── resource.h
│   │   │   ├── samples.cpp
│   │   │   ├── samples.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── drawedge/
│   │   │   ├── drawedge.c
│   │   │   ├── drawedge.dsp
│   │   │   ├── drawedge.ico
│   │   │   ├── drawedge.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── framemetrics/
│   │   │   ├── framemetrics.cpp
│   │   │   ├── framemetrics.h
│   │   │   ├── framemetrics.ico
│   │   │   ├── framemetrics.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── small.ico
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── mditest/
│   │   │   ├── res/
│   │   │   │   ├── alticon.ico
│   │   │   │   ├── mditest.ico
│   │   │   │   ├── mditest.rc2
│   │   │   │   └── toolbar.bmp
│   │   │   ├── childfrm.cpp
│   │   │   ├── childfrm.h
│   │   │   ├── childview.cpp
│   │   │   ├── childview.h
│   │   │   ├── mainfrm.cpp
│   │   │   ├── mainfrm.h
│   │   │   ├── makefile
│   │   │   ├── mditest.cpp
│   │   │   ├── mditest.dsp
│   │   │   ├── mditest.dsw
│   │   │   ├── mditest.h
│   │   │   ├── mditest.rc
│   │   │   ├── ncmetricsdlg.cpp
│   │   │   ├── ncmetricsdlg.h
│   │   │   ├── resource.h
│   │   │   ├── rgn.cpp
│   │   │   ├── rgn.h
│   │   │   ├── rgndatatest.bmp
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── ncperf/
│   │   │   ├── makefile
│   │   │   ├── ncperf.cpp
│   │   │   ├── ncperf.dsp
│   │   │   ├── ncperf.dsw
│   │   │   ├── ncperf.h
│   │   │   ├── ncperf.ico
│   │   │   ├── ncperf.rc
│   │   │   ├── resource.h
│   │   │   ├── small.ico
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── ninegrid/
│   │   │   ├── buttonblue.bmp
│   │   │   ├── clean.bat
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── ninegrid.dsp
│   │   │   ├── ninegrid.ico
│   │   │   ├── ninegrid.rc
│   │   │   ├── resource.h
│   │   │   ├── small.ico
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── tmutils.cpp
│   │   │   └── tmutils.h
│   │   ├── spywindows/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── spywindows.cpp
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   └── threadctlperf/
│   │       ├── res/
│   │       │   ├── threadctlperf.ico
│   │       │   └── toolbar.bmp
│   │       ├── aboutdlg.h
│   │       ├── mainfrm.h
│   │       ├── makefile
│   │       ├── resource.h
│   │       ├── samples.cpp
│   │       ├── sources
│   │       ├── stdafx.cpp
│   │       ├── stdafx.h
│   │       ├── threadctlperf.cpp
│   │       ├── threadctlperf.dsp
│   │       ├── threadctlperf.exe.manifest
│   │       ├── threadctlperf.h
│   │       ├── threadctlperf.rc
│   │       └── threadctlperfview.h
│   ├── themedir/
│   │   ├── candy/
│   │   │   ├── button.bmp
│   │   │   ├── captionbg.bmp
│   │   │   ├── checkbox.bmp
│   │   │   ├── close.bmp
│   │   │   ├── default.ini
│   │   │   ├── frame2.bmp
│   │   │   ├── framemax.bmp
│   │   │   ├── help.bmp
│   │   │   ├── hscroll.bmp
│   │   │   ├── hscrollarrows.bmp
│   │   │   ├── hscrolllower.bmp
│   │   │   ├── hscrollthumb.bmp
│   │   │   ├── hscrollupper.bmp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── maxcapn.bmp
│   │   │   ├── maximize.bmp
│   │   │   ├── mincapn.bmp
│   │   │   ├── minimize.bmp
│   │   │   ├── radio.bmp
│   │   │   ├── resizegrip.bmp
│   │   │   ├── restore.bmp
│   │   │   ├── scrollbararrows.bmp
│   │   │   ├── smclose.bmp
│   │   │   ├── smmaximize.bmp
│   │   │   ├── smminimize.bmp
│   │   │   ├── sources
│   │   │   ├── startbutton.bmp
│   │   │   ├── themes.ini
│   │   │   ├── toolframe.bmp
│   │   │   ├── tooltip.bmp
│   │   │   ├── tooltip.png
│   │   │   ├── vscroll.bmp
│   │   │   ├── vscrollarrows.bmp
│   │   │   ├── vscrolllower.bmp
│   │   │   ├── vscrollthumb.bmp
│   │   │   └── vscrollupper.bmp
│   │   ├── docs/
│   │   │   ├── reference.zip
│   │   │   └── themes.htm
│   │   ├── empty/
│   │   │   ├── clean.bat
│   │   │   ├── default.ini
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── themes.ini
│   │   ├── luna/
│   │   │   ├── blue/
│   │   │   │   ├── balloonclose.bmp
│   │   │   │   ├── blue.ini
│   │   │   │   ├── button.bmp
│   │   │   │   ├── captionbutton.bmp
│   │   │   │   ├── checkbox.bmp
│   │   │   │   ├── checkbox13.bmp
│   │   │   │   ├── checkbox16.bmp
│   │   │   │   ├── checkbox25.bmp
│   │   │   │   ├── chevron.bmp
│   │   │   │   ├── chevronblue.bmp
│   │   │   │   ├── chevronvert.bmp
│   │   │   │   ├── closebutton.bmp
│   │   │   │   ├── closeglyph.bmp
│   │   │   │   ├── closeglyph17.bmp
│   │   │   │   ├── closeglyph19.bmp
│   │   │   │   ├── closeglyph23.bmp
│   │   │   │   ├── closeglyph6.bmp
│   │   │   │   ├── closeglyph9.bmp
│   │   │   │   ├── closemdi.bmp
│   │   │   │   ├── closewindowbutton.bmp
│   │   │   │   ├── combobutton.bmp
│   │   │   │   ├── combobuttonglyph.bmp
│   │   │   │   ├── dialogbackground.bmp
│   │   │   │   ├── explorerbarheaderbackground.bmp
│   │   │   │   ├── explorerbarheaderclose.bmp
│   │   │   │   ├── explorerbarheaderpin.bmp
│   │   │   │   ├── explorerbartoolbarbackground.bmp
│   │   │   │   ├── explorerbartoolbarbuttons.bmp
│   │   │   │   ├── explorerbartoolbarbuttonssplit.bmp
│   │   │   │   ├── explorerbartoolbarbuttonssplitdropdown.bmp
│   │   │   │   ├── fieldoutlineblue.bmp
│   │   │   │   ├── framebottom.bmp
│   │   │   │   ├── framecaption.bmp
│   │   │   │   ├── framecaptionmin.bmp
│   │   │   │   ├── framecaptionsizing.bmp
│   │   │   │   ├── frameleft.bmp
│   │   │   │   ├── framemaximized.bmp
│   │   │   │   ├── frameright.bmp
│   │   │   │   ├── gripper.bmp
│   │   │   │   ├── grippervert.bmp
│   │   │   │   ├── groupbox.bmp
│   │   │   │   ├── helpglyph.bmp
│   │   │   │   ├── helpglyph17.bmp
│   │   │   │   ├── helpglyph19.bmp
│   │   │   │   ├── helpglyph23.bmp
│   │   │   │   ├── helpglyph6.bmp
│   │   │   │   ├── helpglyph9.bmp
│   │   │   │   ├── helpwindowbutton.bmp
│   │   │   │   ├── hscrollarrowsblue.bmp
│   │   │   │   ├── hscrollthumbblue.bmp
│   │   │   │   ├── hthumbgripper.bmp
│   │   │   │   ├── ie_personalbarmenu.bmp
│   │   │   │   ├── listviewheader.bmp
│   │   │   │   ├── listviewheaderbackground.bmp
│   │   │   │   ├── maximizeglyph.bmp
│   │   │   │   ├── maximizeglyph17.bmp
│   │   │   │   ├── maximizeglyph19.bmp
│   │   │   │   ├── maximizeglyph23.bmp
│   │   │   │   ├── maximizeglyph6.bmp
│   │   │   │   ├── maximizeglyph9.bmp
│   │   │   │   ├── maximizewindowbutton.bmp
│   │   │   │   ├── mdicaptionbutton.bmp
│   │   │   │   ├── mdiglyphclose.bmp
│   │   │   │   ├── mdiglyphmaximize.bmp
│   │   │   │   ├── mdiglyphminimize.bmp
│   │   │   │   ├── mdiglyphrestore.bmp
│   │   │   │   ├── mincapnblue.bmp
│   │   │   │   ├── minimizeglyph.bmp
│   │   │   │   ├── minimizeglyph17.bmp
│   │   │   │   ├── minimizeglyph19.bmp
│   │   │   │   ├── minimizeglyph23.bmp
│   │   │   │   ├── minimizeglyph6.bmp
│   │   │   │   ├── minimizeglyph9.bmp
│   │   │   │   ├── minimizemdi.bmp
│   │   │   │   ├── minimizewindowbutton.bmp
│   │   │   │   ├── normalgroupbackground.bmp
│   │   │   │   ├── normalgroupcollapse.bmp
│   │   │   │   ├── normalgroupexpand.bmp
│   │   │   │   ├── normalgrouphead.bmp
│   │   │   │   ├── placebarbackground.bmp
│   │   │   │   ├── placebarbuttons.bmp
│   │   │   │   ├── placesbarbuttonblue.bmp
│   │   │   │   ├── progresschunk.bmp
│   │   │   │   ├── progresschunkvert.bmp
│   │   │   │   ├── progresstrack.bmp
│   │   │   │   ├── progresstrackvert.bmp
│   │   │   │   ├── radiobutton13.bmp
│   │   │   │   ├── radiobutton16.bmp
│   │   │   │   ├── radiobutton24.bmp
│   │   │   │   ├── radiobutton25.bmp
│   │   │   │   ├── radiobutton32.bmp
│   │   │   │   ├── resizegrip2.bmp
│   │   │   │   ├── restoreglyph.bmp
│   │   │   │   ├── restoreglyph17.bmp
│   │   │   │   ├── restoreglyph19.bmp
│   │   │   │   ├── restoreglyph23.bmp
│   │   │   │   ├── restoreglyph6.bmp
│   │   │   │   ├── restoreglyph9.bmp
│   │   │   │   ├── restoremdi.bmp
│   │   │   │   ├── restorewindowbutton.bmp
│   │   │   │   ├── scrollarrowglyphs.bmp
│   │   │   │   ├── scrollarrowglyphssmall.bmp
│   │   │   │   ├── scrollarrows.bmp
│   │   │   │   ├── scrollshafthorizontal.bmp
│   │   │   │   ├── scrollshaftvertical.bmp
│   │   │   │   ├── scrollthumbgripperhorizontal.bmp
│   │   │   │   ├── scrollthumbgrippervertical.bmp
│   │   │   │   ├── scrollthumbhorizontal.bmp
│   │   │   │   ├── scrollthumbvertical.bmp
│   │   │   │   ├── separator.bmp
│   │   │   │   ├── separatorvert.bmp
│   │   │   │   ├── sliderthumb.bmp
│   │   │   │   ├── sliderthumbbottom.bmp
│   │   │   │   ├── sliderthumbleft.bmp
│   │   │   │   ├── sliderthumbright.bmp
│   │   │   │   ├── sliderthumbtop.bmp
│   │   │   │   ├── sliderthumbvert.bmp
│   │   │   │   ├── slidertrack.bmp
│   │   │   │   ├── smallcaptionbutton.bmp
│   │   │   │   ├── smallclosebutton.bmp
│   │   │   │   ├── smallcloseglyph.bmp
│   │   │   │   ├── smallframecaption.bmp
│   │   │   │   ├── smallframecaptionsizing.bmp
│   │   │   │   ├── smallmaximizeglyph.bmp
│   │   │   │   ├── smallminimizeglyph.bmp
│   │   │   │   ├── smframebottom.bmp
│   │   │   │   ├── smframeleft.bmp
│   │   │   │   ├── smframeright.bmp
│   │   │   │   ├── specialgroupbackground.bmp
│   │   │   │   ├── specialgroupcollapse.bmp
│   │   │   │   ├── specialgroupexpand.bmp
│   │   │   │   ├── specialgrouphead.bmp
│   │   │   │   ├── spinbuttonbackground.bmp
│   │   │   │   ├── spinbuttonbackgrounddown.bmp
│   │   │   │   ├── spinbuttonbackgroundleft.bmp
│   │   │   │   ├── spinbuttonbackgroundright.bmp
│   │   │   │   ├── spinbuttonbackgroundup.bmp
│   │   │   │   ├── spindownblue.bmp
│   │   │   │   ├── spindownglyph.bmp
│   │   │   │   ├── spinleftblue.bmp
│   │   │   │   ├── spinleftglyph.bmp
│   │   │   │   ├── spinrightblue.bmp
│   │   │   │   ├── spinrightglyph.bmp
│   │   │   │   ├── spinupblue.bmp
│   │   │   │   ├── spinupglyph.bmp
│   │   │   │   ├── startbutton.bmp
│   │   │   │   ├── startbuttonflag.bmp
│   │   │   │   ├── startgroupbackground.bmp
│   │   │   │   ├── startgroupnewappbutton.bmp
│   │   │   │   ├── startgroupseperator.bmp
│   │   │   │   ├── startgrouptoolbarbutton.bmp
│   │   │   │   ├── startpanellogoffbackground.bmp
│   │   │   │   ├── startpanellogoffbuttons.bmp
│   │   │   │   ├── startpanellogoffbuttonshot.bmp
│   │   │   │   ├── startpanelmfubackground.bmp
│   │   │   │   ├── startpanelmoreprogarrow.bmp
│   │   │   │   ├── startpanelmoreprogarrowhot.bmp
│   │   │   │   ├── startpanelmoreprogbackground.bmp
│   │   │   │   ├── startpanelplacesbackground.bmp
│   │   │   │   ├── startpanelusertileoutline.bmp
│   │   │   │   ├── startplacesseparator.bmp
│   │   │   │   ├── startprogramsseparator.bmp
│   │   │   │   ├── startuserpanel.bmp
│   │   │   │   ├── statusbackground.bmp
│   │   │   │   ├── statuspane.bmp
│   │   │   │   ├── tabbackground.bmp
│   │   │   │   ├── tabbackground133.bmp
│   │   │   │   ├── tabitem.bmp
│   │   │   │   ├── tabitemboth.bmp
│   │   │   │   ├── tabitemleft.bmp
│   │   │   │   ├── tabitemright.bmp
│   │   │   │   ├── tabitemtop.bmp
│   │   │   │   ├── tabitemtopboth.bmp
│   │   │   │   ├── tabitemtopleft.bmp
│   │   │   │   ├── tabitemtopright.bmp
│   │   │   │   ├── tabpaneblue.bmp
│   │   │   │   ├── tabpaneedge.bmp
│   │   │   │   ├── taskbandbackground.bmp
│   │   │   │   ├── taskbandbutton.bmp
│   │   │   │   ├── taskbandbuttonnoedge.bmp
│   │   │   │   ├── taskbandbuttonnoedgevertical.bmp
│   │   │   │   ├── taskbandbuttonvertical.bmp
│   │   │   │   ├── taskbandflashbutton.bmp
│   │   │   │   ├── taskbandflashbuttongroupmenu.bmp
│   │   │   │   ├── taskbandhover.bmp
│   │   │   │   ├── taskbandscrollarrowglyphs.bmp
│   │   │   │   ├── taskbandscrollarrows.bmp
│   │   │   │   ├── taskbandscrollshafthorizontal.bmp
│   │   │   │   ├── taskbandscrollshaftvertical.bmp
│   │   │   │   ├── taskbandscrollthumbgripperhorizontal.bmp
│   │   │   │   ├── taskbandscrollthumbgrippervertical.bmp
│   │   │   │   ├── taskbandscrollthumbhorizontal.bmp
│   │   │   │   ├── taskbandscrollthumbvertical.bmp
│   │   │   │   ├── taskbarbackground.bmp
│   │   │   │   ├── taskbarbackgroundvertical.bmp
│   │   │   │   ├── taskbarchevron.bmp
│   │   │   │   ├── taskbarchevronvert.bmp
│   │   │   │   ├── taskbargripper.bmp
│   │   │   │   ├── taskbargrippervertical.bmp
│   │   │   │   ├── taskbarsizingbarbottom.bmp
│   │   │   │   ├── taskbarsizingbarleft.bmp
│   │   │   │   ├── taskbarsizingbarright.bmp
│   │   │   │   ├── taskbarsizingbartop.bmp
│   │   │   │   ├── taskbartoolbarbutton.bmp
│   │   │   │   ├── taskbartray.bmp
│   │   │   │   ├── taskbartrayvertical.bmp
│   │   │   │   ├── toolbarbackground.bmp
│   │   │   │   ├── toolbarbackgroundtest.bmp
│   │   │   │   ├── toolbarbuttons.bmp
│   │   │   │   ├── toolbarbuttonssplit.bmp
│   │   │   │   ├── toolbarbuttonssplitdropdown.bmp
│   │   │   │   ├── toolbarbuttonssplitdropdownglyph.bmp
│   │   │   │   ├── toolbargripper.bmp
│   │   │   │   ├── toolbargrippervert.bmp
│   │   │   │   ├── toolframeclose.bmp
│   │   │   │   ├── trackbardown13.bmp
│   │   │   │   ├── trackbardown16.bmp
│   │   │   │   ├── trackbardown25.bmp
│   │   │   │   ├── trackbarhorizontal.bmp
│   │   │   │   ├── trackbarleft13.bmp
│   │   │   │   ├── trackbarleft16.bmp
│   │   │   │   ├── trackbarleft25.bmp
│   │   │   │   ├── trackbarright13.bmp
│   │   │   │   ├── trackbarright16.bmp
│   │   │   │   ├── trackbarright25.bmp
│   │   │   │   ├── trackbarup13.bmp
│   │   │   │   ├── trackbarup16.bmp
│   │   │   │   ├── trackbarup25.bmp
│   │   │   │   ├── trackbarvertical.bmp
│   │   │   │   ├── traychevronhorizontal.bmp
│   │   │   │   ├── traychevronhorizontalopen.bmp
│   │   │   │   ├── traychevronvertical.bmp
│   │   │   │   ├── traychevronverticalopen.bmp
│   │   │   │   ├── treeexpandcollapse.bmp
│   │   │   │   ├── usertilebackground.bmp
│   │   │   │   ├── vscrollarrowsblue.bmp
│   │   │   │   ├── vscrollthumbblue.bmp
│   │   │   │   └── vthumbgripper.bmp
│   │   │   ├── homestead/
│   │   │   │   ├── balloonclose.bmp
│   │   │   │   ├── button.bmp
│   │   │   │   ├── captionbutton.bmp
│   │   │   │   ├── checkbox.bmp
│   │   │   │   ├── checkbox13.bmp
│   │   │   │   ├── checkbox16.bmp
│   │   │   │   ├── checkbox25.bmp
│   │   │   │   ├── chevron.bmp
│   │   │   │   ├── chevronblue.bmp
│   │   │   │   ├── chevronvert.bmp
│   │   │   │   ├── closebutton.bmp
│   │   │   │   ├── closeglyph.bmp
│   │   │   │   ├── closeglyph17.bmp
│   │   │   │   ├── closeglyph19.bmp
│   │   │   │   ├── closeglyph23.bmp
│   │   │   │   ├── closeglyph6.bmp
│   │   │   │   ├── closeglyph9.bmp
│   │   │   │   ├── closemdi.bmp
│   │   │   │   ├── closewindowbutton.bmp
│   │   │   │   ├── combobutton.bmp
│   │   │   │   ├── combobuttonglyph.bmp
│   │   │   │   ├── dialogbackground.bmp
│   │   │   │   ├── explorerbarheaderbackground.bmp
│   │   │   │   ├── explorerbarheaderclose.bmp
│   │   │   │   ├── explorerbarheaderpin.bmp
│   │   │   │   ├── explorerbartoolbarbackground.bmp
│   │   │   │   ├── explorerbartoolbarbuttons.bmp
│   │   │   │   ├── explorerbartoolbarbuttonssplit.bmp
│   │   │   │   ├── explorerbartoolbarbuttonssplitdropdown.bmp
│   │   │   │   ├── fieldoutlineblue.bmp
│   │   │   │   ├── framebottom.bmp
│   │   │   │   ├── framecaption.bmp
│   │   │   │   ├── framecaptionmin.bmp
│   │   │   │   ├── framecaptionsizing.bmp
│   │   │   │   ├── frameleft.bmp
│   │   │   │   ├── framemaximized.bmp
│   │   │   │   ├── frameright.bmp
│   │   │   │   ├── gripper.bmp
│   │   │   │   ├── grippervert.bmp
│   │   │   │   ├── groupbox.bmp
│   │   │   │   ├── helpglyph.bmp
│   │   │   │   ├── helpglyph17.bmp
│   │   │   │   ├── helpglyph19.bmp
│   │   │   │   ├── helpglyph23.bmp
│   │   │   │   ├── helpglyph6.bmp
│   │   │   │   ├── helpglyph9.bmp
│   │   │   │   ├── helpwindowbutton.bmp
│   │   │   │   ├── homestead.ini
│   │   │   │   ├── hscrollarrowsblue.bmp
│   │   │   │   ├── hscrollthumbblue.bmp
│   │   │   │   ├── hthumbgripper.bmp
│   │   │   │   ├── ie_personalbarmenu.bmp
│   │   │   │   ├── listviewheader.bmp
│   │   │   │   ├── listviewheaderbackground.bmp
│   │   │   │   ├── maximizeglyph.bmp
│   │   │   │   ├── maximizeglyph17.bmp
│   │   │   │   ├── maximizeglyph19.bmp
│   │   │   │   ├── maximizeglyph23.bmp
│   │   │   │   ├── maximizeglyph6.bmp
│   │   │   │   ├── maximizeglyph9.bmp
│   │   │   │   ├── maximizewindowbutton.bmp
│   │   │   │   ├── mdicaptionbutton.bmp
│   │   │   │   ├── mdiglyphclose.bmp
│   │   │   │   ├── mdiglyphmaximize.bmp
│   │   │   │   ├── mdiglyphminimize.bmp
│   │   │   │   ├── mdiglyphrestore.bmp
│   │   │   │   ├── mincapnblue.bmp
│   │   │   │   ├── minimizeglyph.bmp
│   │   │   │   ├── minimizeglyph17.bmp
│   │   │   │   ├── minimizeglyph19.bmp
│   │   │   │   ├── minimizeglyph23.bmp
│   │   │   │   ├── minimizeglyph6.bmp
│   │   │   │   ├── minimizeglyph9.bmp
│   │   │   │   ├── minimizemdi.bmp
│   │   │   │   ├── minimizewindowbutton.bmp
│   │   │   │   ├── normalgroupbackground.bmp
│   │   │   │   ├── normalgroupcollapse.bmp
│   │   │   │   ├── normalgroupexpand.bmp
│   │   │   │   ├── normalgrouphead.bmp
│   │   │   │   ├── placebarbackground.bmp
│   │   │   │   ├── placebarbuttons.bmp
│   │   │   │   ├── placesbarbuttonblue.bmp
│   │   │   │   ├── progresschunk.bmp
│   │   │   │   ├── progresschunkvert.bmp
│   │   │   │   ├── progresstrack.bmp
│   │   │   │   ├── progresstrackvert.bmp
│   │   │   │   ├── radiobutton13.bmp
│   │   │   │   ├── radiobutton16.bmp
│   │   │   │   ├── radiobutton24.bmp
│   │   │   │   ├── radiobutton25.bmp
│   │   │   │   ├── radiobutton32.bmp
│   │   │   │   ├── resizegrip2.bmp
│   │   │   │   ├── restoreglyph.bmp
│   │   │   │   ├── restoreglyph17.bmp
│   │   │   │   ├── restoreglyph19.bmp
│   │   │   │   ├── restoreglyph23.bmp
│   │   │   │   ├── restoreglyph6.bmp
│   │   │   │   ├── restoreglyph9.bmp
│   │   │   │   ├── restoremdi.bmp
│   │   │   │   ├── restorewindowbutton.bmp
│   │   │   │   ├── scrollarrowglyphs.bmp
│   │   │   │   ├── scrollarrowglyphssmall.bmp
│   │   │   │   ├── scrollarrows.bmp
│   │   │   │   ├── scrollshafthorizontal.bmp
│   │   │   │   ├── scrollshaftvertical.bmp
│   │   │   │   ├── scrollthumbgripperhorizontal.bmp
│   │   │   │   ├── scrollthumbgrippervertical.bmp
│   │   │   │   ├── scrollthumbhorizontal.bmp
│   │   │   │   ├── scrollthumbvertical.bmp
│   │   │   │   ├── separator.bmp
│   │   │   │   ├── separatorvert.bmp
│   │   │   │   ├── sliderthumb.bmp
│   │   │   │   ├── sliderthumbbottom.bmp
│   │   │   │   ├── sliderthumbleft.bmp
│   │   │   │   ├── sliderthumbright.bmp
│   │   │   │   ├── sliderthumbtop.bmp
│   │   │   │   ├── sliderthumbvert.bmp
│   │   │   │   ├── slidertrack.bmp
│   │   │   │   ├── smallcaptionbutton.bmp
│   │   │   │   ├── smallclosebutton.bmp
│   │   │   │   ├── smallcloseglyph.bmp
│   │   │   │   ├── smallframecaption.bmp
│   │   │   │   ├── smallframecaptionsizing.bmp
│   │   │   │   ├── smallmaximizeglyph.bmp
│   │   │   │   ├── smallminimizeglyph.bmp
│   │   │   │   ├── smframebottom.bmp
│   │   │   │   ├── smframeleft.bmp
│   │   │   │   ├── smframeright.bmp
│   │   │   │   ├── specialgroupbackground.bmp
│   │   │   │   ├── specialgroupcollapse.bmp
│   │   │   │   ├── specialgroupexpand.bmp
│   │   │   │   ├── specialgrouphead.bmp
│   │   │   │   ├── spinbuttonbackground.bmp
│   │   │   │   ├── spinbuttonbackgrounddown.bmp
│   │   │   │   ├── spinbuttonbackgroundleft.bmp
│   │   │   │   ├── spinbuttonbackgroundright.bmp
│   │   │   │   ├── spinbuttonbackgroundup.bmp
│   │   │   │   ├── spindownblue.bmp
│   │   │   │   ├── spindownglyph.bmp
│   │   │   │   ├── spinleftblue.bmp
│   │   │   │   ├── spinleftglyph.bmp
│   │   │   │   ├── spinrightblue.bmp
│   │   │   │   ├── spinrightglyph.bmp
│   │   │   │   ├── spinupblue.bmp
│   │   │   │   ├── spinupglyph.bmp
│   │   │   │   ├── startbutton.bmp
│   │   │   │   ├── startbuttonflag.bmp
│   │   │   │   ├── startgroupbackground.bmp
│   │   │   │   ├── startgroupnewappbutton.bmp
│   │   │   │   ├── startgroupseperator.bmp
│   │   │   │   ├── startgrouptoolbarbutton.bmp
│   │   │   │   ├── startpanellogoffbackground.bmp
│   │   │   │   ├── startpanellogoffbuttons.bmp
│   │   │   │   ├── startpanellogoffbuttonshot.bmp
│   │   │   │   ├── startpanelmfubackground.bmp
│   │   │   │   ├── startpanelmoreprogarrow.bmp
│   │   │   │   ├── startpanelmoreprogarrowhot.bmp
│   │   │   │   ├── startpanelmoreprogbackground.bmp
│   │   │   │   ├── startpanelplacesbackground.bmp
│   │   │   │   ├── startpanelusertileoutline.bmp
│   │   │   │   ├── startplacesseparator.bmp
│   │   │   │   ├── startprogramsseparator.bmp
│   │   │   │   ├── startuserpanel.bmp
│   │   │   │   ├── statusbackground.bmp
│   │   │   │   ├── statuspane.bmp
│   │   │   │   ├── tabbackground.bmp
│   │   │   │   ├── tabbackground133.bmp
│   │   │   │   ├── tabitem.bmp
│   │   │   │   ├── tabitemboth.bmp
│   │   │   │   ├── tabitemleft.bmp
│   │   │   │   ├── tabitemright.bmp
│   │   │   │   ├── tabitemtop.bmp
│   │   │   │   ├── tabitemtopboth.bmp
│   │   │   │   ├── tabitemtopleft.bmp
│   │   │   │   ├── tabitemtopright.bmp
│   │   │   │   ├── tabpaneblue.bmp
│   │   │   │   ├── tabpaneedge.bmp
│   │   │   │   ├── taskbandbackground.bmp
│   │   │   │   ├── taskbandbutton.bmp
│   │   │   │   ├── taskbandbuttonnoedge.bmp
│   │   │   │   ├── taskbandbuttonnoedgevertical.bmp
│   │   │   │   ├── taskbandbuttonvertical.bmp
│   │   │   │   ├── taskbandflashbutton.bmp
│   │   │   │   ├── taskbandflashbuttongroupmenu.bmp
│   │   │   │   ├── taskbandhover.bmp
│   │   │   │   ├── taskbandscrollarrowglyphs.bmp
│   │   │   │   ├── taskbandscrollarrows.bmp
│   │   │   │   ├── taskbandscrollshafthorizontal.bmp
│   │   │   │   ├── taskbandscrollshaftvertical.bmp
│   │   │   │   ├── taskbandscrollthumbgripperhorizontal.bmp
│   │   │   │   ├── taskbandscrollthumbgrippervertical.bmp
│   │   │   │   ├── taskbandscrollthumbhorizontal.bmp
│   │   │   │   ├── taskbandscrollthumbvertical.bmp
│   │   │   │   ├── taskbarbackground.bmp
│   │   │   │   ├── taskbarbackgroundvertical.bmp
│   │   │   │   ├── taskbarchevron.bmp
│   │   │   │   ├── taskbarchevronvert.bmp
│   │   │   │   ├── taskbargripper.bmp
│   │   │   │   ├── taskbargrippervertical.bmp
│   │   │   │   ├── taskbarsizingbarbottom.bmp
│   │   │   │   ├── taskbarsizingbarleft.bmp
│   │   │   │   ├── taskbarsizingbarright.bmp
│   │   │   │   ├── taskbarsizingbartop.bmp
│   │   │   │   ├── taskbartoolbarbutton.bmp
│   │   │   │   ├── taskbartray.bmp
│   │   │   │   ├── taskbartrayvertical.bmp
│   │   │   │   ├── toolbarbackground.bmp
│   │   │   │   ├── toolbarbackgroundtest.bmp
│   │   │   │   ├── toolbarbuttons.bmp
│   │   │   │   ├── toolbarbuttonssplit.bmp
│   │   │   │   ├── toolbarbuttonssplitdropdown.bmp
│   │   │   │   ├── toolbarbuttonssplitdropdownglyph.bmp
│   │   │   │   ├── toolbargripper.bmp
│   │   │   │   ├── toolbargrippervert.bmp
│   │   │   │   ├── toolframeclose.bmp
│   │   │   │   ├── trackbardown13.bmp
│   │   │   │   ├── trackbardown16.bmp
│   │   │   │   ├── trackbardown25.bmp
│   │   │   │   ├── trackbarhorizontal.bmp
│   │   │   │   ├── trackbarleft13.bmp
│   │   │   │   ├── trackbarleft16.bmp
│   │   │   │   ├── trackbarleft25.bmp
│   │   │   │   ├── trackbarright13.bmp
│   │   │   │   ├── trackbarright16.bmp
│   │   │   │   ├── trackbarright25.bmp
│   │   │   │   ├── trackbarup13.bmp
│   │   │   │   ├── trackbarup16.bmp
│   │   │   │   ├── trackbarup25.bmp
│   │   │   │   ├── trackbarvertical.bmp
│   │   │   │   ├── traychevronhorizontal.bmp
│   │   │   │   ├── traychevronhorizontalopen.bmp
│   │   │   │   ├── traychevronvertical.bmp
│   │   │   │   ├── traychevronverticalopen.bmp
│   │   │   │   ├── treeexpandcollapse.bmp
│   │   │   │   ├── usertilebackground.bmp
│   │   │   │   ├── vscrollarrowsblue.bmp
│   │   │   │   ├── vscrollthumbblue.bmp
│   │   │   │   └── vthumbgripper.bmp
│   │   │   ├── metallic/
│   │   │   │   ├── balloonclose.bmp
│   │   │   │   ├── button.bmp
│   │   │   │   ├── buttonold.bmp
│   │   │   │   ├── captionbutton.bmp
│   │   │   │   ├── checkbox.bmp
│   │   │   │   ├── checkbox13.bmp
│   │   │   │   ├── checkbox16.bmp
│   │   │   │   ├── checkbox25.bmp
│   │   │   │   ├── chevron.bmp
│   │   │   │   ├── chevronblue.bmp
│   │   │   │   ├── chevronvert.bmp
│   │   │   │   ├── closebutton.bmp
│   │   │   │   ├── closeglyph.bmp
│   │   │   │   ├── closeglyph19.bmp
│   │   │   │   ├── closeglyph23.bmp
│   │   │   │   ├── closeglyph6.bmp
│   │   │   │   ├── closeglyph9.bmp
│   │   │   │   ├── closemdi.bmp
│   │   │   │   ├── combobutton.bmp
│   │   │   │   ├── combobuttonglyph.bmp
│   │   │   │   ├── dialogbackground.bmp
│   │   │   │   ├── explorerbarheaderbackground.bmp
│   │   │   │   ├── explorerbarheaderclose.bmp
│   │   │   │   ├── explorerbarheaderpin.bmp
│   │   │   │   ├── explorerbartoolbarbackground.bmp
│   │   │   │   ├── explorerbartoolbarbuttons.bmp
│   │   │   │   ├── explorerbartoolbarbuttonssplit.bmp
│   │   │   │   ├── explorerbartoolbarbuttonssplitdropdown.bmp
│   │   │   │   ├── fieldoutlineblue.bmp
│   │   │   │   ├── frame.bmp
│   │   │   │   ├── framebottom.bmp
│   │   │   │   ├── framecaption.bmp
│   │   │   │   ├── framecaption2.bmp
│   │   │   │   ├── framecaption3.bmp
│   │   │   │   ├── framecaptionmin.bmp
│   │   │   │   ├── framecaptionold.bmp
│   │   │   │   ├── framecaptionsizing.bmp
│   │   │   │   ├── framecaptionsizingold.bmp
│   │   │   │   ├── frameleft.bmp
│   │   │   │   ├── framemaximized.bmp
│   │   │   │   ├── frameright.bmp
│   │   │   │   ├── gripper.bmp
│   │   │   │   ├── grippervert.bmp
│   │   │   │   ├── groupbox.bmp
│   │   │   │   ├── helpglyph.bmp
│   │   │   │   ├── helpglyph19.bmp
│   │   │   │   ├── helpglyph23.bmp
│   │   │   │   ├── helpglyph6.bmp
│   │   │   │   ├── helpglyph9.bmp
│   │   │   │   ├── hthumbgripper.bmp
│   │   │   │   ├── ie_personalbarmenu.bmp
│   │   │   │   ├── listviewheader.bmp
│   │   │   │   ├── listviewheaderbackground.bmp
│   │   │   │   ├── maximizeglyph.bmp
│   │   │   │   ├── maximizeglyph19.bmp
│   │   │   │   ├── maximizeglyph23.bmp
│   │   │   │   ├── maximizeglyph6.bmp
│   │   │   │   ├── maximizeglyph9.bmp
│   │   │   │   ├── mdicaptionbutton.bmp
│   │   │   │   ├── mdiglyphclose.bmp
│   │   │   │   ├── mdiglyphmaximize.bmp
│   │   │   │   ├── mdiglyphminimize.bmp
│   │   │   │   ├── mdiglyphrestore.bmp
│   │   │   │   ├── metallic.ini
│   │   │   │   ├── mincapnblue.bmp
│   │   │   │   ├── minimizeglyph.bmp
│   │   │   │   ├── minimizeglyph19.bmp
│   │   │   │   ├── minimizeglyph23.bmp
│   │   │   │   ├── minimizeglyph6.bmp
│   │   │   │   ├── minimizeglyph9.bmp
│   │   │   │   ├── minimizemdi.bmp
│   │   │   │   ├── minimizewindowbutton.bmp
│   │   │   │   ├── normalgroupbackground.bmp
│   │   │   │   ├── normalgroupcollapse.bmp
│   │   │   │   ├── normalgroupexpand.bmp
│   │   │   │   ├── normalgrouphead.bmp
│   │   │   │   ├── placebarbackground.bmp
│   │   │   │   ├── placebarbuttons.bmp
│   │   │   │   ├── placesbarbuttonblue.bmp
│   │   │   │   ├── progresschunk.bmp
│   │   │   │   ├── progresschunkvert.bmp
│   │   │   │   ├── progresstrack.bmp
│   │   │   │   ├── progresstrackvert.bmp
│   │   │   │   ├── radiobutton13.bmp
│   │   │   │   ├── radiobutton16.bmp
│   │   │   │   ├── radiobutton24.bmp
│   │   │   │   ├── radiobutton25.bmp
│   │   │   │   ├── radiobutton32.bmp
│   │   │   │   ├── resizegrip2.bmp
│   │   │   │   ├── restoreglyph.bmp
│   │   │   │   ├── restoreglyph19.bmp
│   │   │   │   ├── restoreglyph23.bmp
│   │   │   │   ├── restoreglyph6.bmp
│   │   │   │   ├── restoreglyph9.bmp
│   │   │   │   ├── restoremdi.bmp
│   │   │   │   ├── restorewindowbutton.bmp
│   │   │   │   ├── scrollarrowglyphs.bmp
│   │   │   │   ├── scrollarrowglyphssmall.bmp
│   │   │   │   ├── scrollarrows.bmp
│   │   │   │   ├── scrollshafthorizontal.bmp
│   │   │   │   ├── scrollshaftvertical.bmp
│   │   │   │   ├── scrollthumbgripperhorizontal.bmp
│   │   │   │   ├── scrollthumbgrippervertical.bmp
│   │   │   │   ├── scrollthumbhorizontal.bmp
│   │   │   │   ├── scrollthumbvertical.bmp
│   │   │   │   ├── separator.bmp
│   │   │   │   ├── separatorvert.bmp
│   │   │   │   ├── sliderthumb.bmp
│   │   │   │   ├── sliderthumbbottom.bmp
│   │   │   │   ├── sliderthumbleft.bmp
│   │   │   │   ├── sliderthumbright.bmp
│   │   │   │   ├── sliderthumbtop.bmp
│   │   │   │   ├── sliderthumbvert.bmp
│   │   │   │   ├── slidertrack.bmp
│   │   │   │   ├── smallcaptionbutton.bmp
│   │   │   │   ├── smallclosebutton.bmp
│   │   │   │   ├── smallcloseglyph.bmp
│   │   │   │   ├── smallframecaption.bmp
│   │   │   │   ├── smallframecaptionsizing.bmp
│   │   │   │   ├── smallmaximizeglyph.bmp
│   │   │   │   ├── smallminimizeglyph.bmp
│   │   │   │   ├── smframebottom.bmp
│   │   │   │   ├── smframeleft.bmp
│   │   │   │   ├── smframeright.bmp
│   │   │   │   ├── specialgroupbackground.bmp
│   │   │   │   ├── specialgroupcollapse.bmp
│   │   │   │   ├── specialgroupexpand.bmp
│   │   │   │   ├── specialgrouphead.bmp
│   │   │   │   ├── spinbuttonbackground.bmp
│   │   │   │   ├── spinbuttonbackgrounddown.bmp
│   │   │   │   ├── spinbuttonbackgroundleft.bmp
│   │   │   │   ├── spinbuttonbackgroundright.bmp
│   │   │   │   ├── spinbuttonbackgroundup.bmp
│   │   │   │   ├── spindownblue.bmp
│   │   │   │   ├── spindownglyph.bmp
│   │   │   │   ├── spindownglyphold.bmp
│   │   │   │   ├── spinleftblue.bmp
│   │   │   │   ├── spinleftglyph.bmp
│   │   │   │   ├── spinrightblue.bmp
│   │   │   │   ├── spinrightglyph.bmp
│   │   │   │   ├── spinupblue.bmp
│   │   │   │   ├── spinupglyph.bmp
│   │   │   │   ├── spinupglyphold.bmp
│   │   │   │   ├── startbutton.bmp
│   │   │   │   ├── startbuttonflag.bmp
│   │   │   │   ├── startgroupbackground.bmp
│   │   │   │   ├── startgroupnewappbutton.bmp
│   │   │   │   ├── startgroupseperator.bmp
│   │   │   │   ├── startgrouptoolbarbutton.bmp
│   │   │   │   ├── startpanellogoffbackground.bmp
│   │   │   │   ├── startpanellogoffbuttons.bmp
│   │   │   │   ├── startpanellogoffbuttonshot.bmp
│   │   │   │   ├── startpanelmfubackground.bmp
│   │   │   │   ├── startpanelmoreprogarrow.bmp
│   │   │   │   ├── startpanelmoreprogarrowhot.bmp
│   │   │   │   ├── startpanelmoreprogbackground.bmp
│   │   │   │   ├── startpanelplacesbackground.bmp
│   │   │   │   ├── startpanelusertileoutline.bmp
│   │   │   │   ├── startplacesseparator.bmp
│   │   │   │   ├── startprogramsseparator.bmp
│   │   │   │   ├── startuserpanel.bmp
│   │   │   │   ├── startuserpanellogoffbackground.bmp
│   │   │   │   ├── statusbackground.bmp
│   │   │   │   ├── statuspane.bmp
│   │   │   │   ├── tabbackground.bmp
│   │   │   │   ├── tabbackground133.bmp
│   │   │   │   ├── tabitem.bmp
│   │   │   │   ├── tabitemboth.bmp
│   │   │   │   ├── tabitemleft.bmp
│   │   │   │   ├── tabitemright.bmp
│   │   │   │   ├── tabitemtop.bmp
│   │   │   │   ├── tabitemtopboth.bmp
│   │   │   │   ├── tabitemtopleft.bmp
│   │   │   │   ├── tabitemtopright.bmp
│   │   │   │   ├── tabpaneblue.bmp
│   │   │   │   ├── tabpaneedge.bmp
│   │   │   │   ├── taskbandbackground.bmp
│   │   │   │   ├── taskbandbutton.bmp
│   │   │   │   ├── taskbandbuttonnoedge.bmp
│   │   │   │   ├── taskbandbuttonnoedgevertical.bmp
│   │   │   │   ├── taskbandbuttonvertical.bmp
│   │   │   │   ├── taskbandflashbutton.bmp
│   │   │   │   ├── taskbandflashbuttongroupmenu.bmp
│   │   │   │   ├── taskbandhover.bmp
│   │   │   │   ├── taskbandscrollarrowglyphs.bmp
│   │   │   │   ├── taskbandscrollarrows.bmp
│   │   │   │   ├── taskbandscrollshafthorizontal.bmp
│   │   │   │   ├── taskbandscrollshaftvertical.bmp
│   │   │   │   ├── taskbandscrollthumbgripperhorizontal.bmp
│   │   │   │   ├── taskbandscrollthumbgrippervertical.bmp
│   │   │   │   ├── taskbandscrollthumbhorizontal.bmp
│   │   │   │   ├── taskbandscrollthumbvertical.bmp
│   │   │   │   ├── taskbarbackground.bmp
│   │   │   │   ├── taskbarbackgroundvertical.bmp
│   │   │   │   ├── taskbarcheveron.bmp
│   │   │   │   ├── taskbarchevron.bmp
│   │   │   │   ├── taskbarchevronvert.bmp
│   │   │   │   ├── taskbargripper.bmp
│   │   │   │   ├── taskbargrippervertical.bmp
│   │   │   │   ├── taskbarsizingbarbottom.bmp
│   │   │   │   ├── taskbarsizingbarleft.bmp
│   │   │   │   ├── taskbarsizingbarright.bmp
│   │   │   │   ├── taskbarsizingbartop.bmp
│   │   │   │   ├── taskbartoolbarbutton.bmp
│   │   │   │   ├── taskbartray.bmp
│   │   │   │   ├── taskbartrayvertical.bmp
│   │   │   │   ├── toolbarbackground.bmp
│   │   │   │   ├── toolbarbackgroundtest.bmp
│   │   │   │   ├── toolbarbuttons.bmp
│   │   │   │   ├── toolbarbuttonssplit.bmp
│   │   │   │   ├── toolbarbuttonssplitdropdown.bmp
│   │   │   │   ├── toolbarbuttonssplitdropdownglyph.bmp
│   │   │   │   ├── toolbargripper.bmp
│   │   │   │   ├── toolbargrippervert.bmp
│   │   │   │   ├── toolbarresizegripper.bmp
│   │   │   │   ├── toolframe.bmp
│   │   │   │   ├── toolframeclose.bmp
│   │   │   │   ├── toolframemaximize.bmp
│   │   │   │   ├── toolframeminimize.bmp
│   │   │   │   ├── trackbardown13.bmp
│   │   │   │   ├── trackbardown16.bmp
│   │   │   │   ├── trackbardown25.bmp
│   │   │   │   ├── trackbarhorizontal.bmp
│   │   │   │   ├── trackbarleft13.bmp
│   │   │   │   ├── trackbarleft16.bmp
│   │   │   │   ├── trackbarleft25.bmp
│   │   │   │   ├── trackbarright13.bmp
│   │   │   │   ├── trackbarright16.bmp
│   │   │   │   ├── trackbarright25.bmp
│   │   │   │   ├── trackbarup13.bmp
│   │   │   │   ├── trackbarup16.bmp
│   │   │   │   ├── trackbarup25.bmp
│   │   │   │   ├── trackbarvertical.bmp
│   │   │   │   ├── traychevronhorizontal.bmp
│   │   │   │   ├── traychevronhorizontalold.bmp
│   │   │   │   ├── traychevronhorizontalopen.bmp
│   │   │   │   ├── traychevronhorizontalopenold.bmp
│   │   │   │   ├── traychevronvertical.bmp
│   │   │   │   ├── traychevronverticalold.bmp
│   │   │   │   ├── traychevronverticalopen.bmp
│   │   │   │   ├── traychevronverticalopenold.bmp
│   │   │   │   ├── treeexpandcollapse.bmp
│   │   │   │   ├── usertilebackground.bmp
│   │   │   │   └── vthumbgripper.bmp
│   │   │   ├── clean.bat
│   │   │   ├── luna.dsp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── themes.ini
│   │   ├── mallard/
│   │   │   ├── button.png
│   │   │   ├── buttonalphapaler.bmp
│   │   │   ├── buttonalphaverde.bmp
│   │   │   ├── buttonblue.bmp
│   │   │   ├── buttonpaler.bmp
│   │   │   ├── buttonverde.bmp
│   │   │   ├── captionbgpaler.bmp
│   │   │   ├── captionbgverde.bmp
│   │   │   ├── captionsmpaler.bmp
│   │   │   ├── captionsmverde.bmp
│   │   │   ├── checkboxalphapaler.bmp
│   │   │   ├── checkboxalphaverde.bmp
│   │   │   ├── checkboxblue.bmp
│   │   │   ├── checkboxpaler.bmp
│   │   │   ├── checkboxverde.bmp
│   │   │   ├── chevpalerbg.bmp
│   │   │   ├── chevronblue.bmp
│   │   │   ├── chevronpaler.bmp
│   │   │   ├── chevronverde.bmp
│   │   │   ├── chevtrans.bmp
│   │   │   ├── chevverdebg.bmp
│   │   │   ├── clean.bat
│   │   │   ├── closeblue.bmp
│   │   │   ├── closepaler.bmp
│   │   │   ├── closeverde.bmp
│   │   │   ├── combobuttonblue.bmp
│   │   │   ├── combobuttonpaler.bmp
│   │   │   ├── combobuttonverde.bmp
│   │   │   ├── default.ini
│   │   │   ├── dialogbk.bmp
│   │   │   ├── fieldoutlineblue.bmp
│   │   │   ├── fieldoutlinepaler.bmp
│   │   │   ├── fieldoutlineverde.bmp
│   │   │   ├── framealphapaler.bmp
│   │   │   ├── framealphaverde.bmp
│   │   │   ├── framebottompaler.bmp
│   │   │   ├── framebottomverde.bmp
│   │   │   ├── frameleftpaler.bmp
│   │   │   ├── frameleftverde.bmp
│   │   │   ├── framerightpaler.bmp
│   │   │   ├── framerightverde.bmp
│   │   │   ├── framezpaler.bmp
│   │   │   ├── framezverde.bmp
│   │   │   ├── gripperblue.bmp
│   │   │   ├── gripperpaler.bmp
│   │   │   ├── gripperverde.bmp
│   │   │   ├── grippervertblue.bmp
│   │   │   ├── grippervertpaler.bmp
│   │   │   ├── grippervertverde.bmp
│   │   │   ├── groupboxblue.bmp
│   │   │   ├── groupboxbluecurved.bmp
│   │   │   ├── groupboxcurvedpaler.bmp
│   │   │   ├── groupboxcurvedverde.bmp
│   │   │   ├── groupboxpaler.bmp
│   │   │   ├── groupboxverde.bmp
│   │   │   ├── helpblue.bmp
│   │   │   ├── helppaler.bmp
│   │   │   ├── helpverde.bmp
│   │   │   ├── hscrollarrowsblue.bmp
│   │   │   ├── hscrollarrowspaler.bmp
│   │   │   ├── hscrollarrowsverde.bmp
│   │   │   ├── hscrollshaftblue.bmp
│   │   │   ├── hscrollshaftpaler.bmp
│   │   │   ├── hscrollshaftverde.bmp
│   │   │   ├── hscrollthumbblue.bmp
│   │   │   ├── hscrollthumbpaler.bmp
│   │   │   ├── hscrollthumbverde.bmp
│   │   │   ├── hthumbgripper.bmp
│   │   │   ├── hthumbgripperpaler.bmp
│   │   │   ├── hthumbgripperverde.bmp
│   │   │   ├── listviewheaderblue.bmp
│   │   │   ├── listviewheaderpaler.bmp
│   │   │   ├── listviewheaderverde.bmp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mallard.dsp
│   │   │   ├── maxcapnblue.bmp
│   │   │   ├── maxcapnpaler.bmp
│   │   │   ├── maxcapnverde.bmp
│   │   │   ├── maximizeblue.bmp
│   │   │   ├── maximizepaler.bmp
│   │   │   ├── maximizeverde.bmp
│   │   │   ├── mdiclosepaler.bmp
│   │   │   ├── mdicloseverde.bmp
│   │   │   ├── mdiminimizepaler.bmp
│   │   │   ├── mdiminimizeverde.bmp
│   │   │   ├── mdirestorepaler.bmp
│   │   │   ├── mdirestoreverde.bmp
│   │   │   ├── mincapnblue.bmp
│   │   │   ├── mincapnpaler.bmp
│   │   │   ├── mincapnverde.bmp
│   │   │   ├── minimizeblue.bmp
│   │   │   ├── minimizepaler.bmp
│   │   │   ├── minimizeverde.bmp
│   │   │   ├── paler.ini
│   │   │   ├── progresschunkblue.bmp
│   │   │   ├── progresschunkpaler.bmp
│   │   │   ├── progresschunkverde.bmp
│   │   │   ├── progresstrackblue.bmp
│   │   │   ├── progresstrackpaler.bmp
│   │   │   ├── progresstrackverde.bmp
│   │   │   ├── radioalphapaler.bmp
│   │   │   ├── radioalphaverde.bmp
│   │   │   ├── radioblue.bmp
│   │   │   ├── radiopaler.bmp
│   │   │   ├── radioverde.bmp
│   │   │   ├── rebarbandpaler.bmp
│   │   │   ├── rebarbandverde.bmp
│   │   │   ├── resizegripblue.bmp
│   │   │   ├── resizegrippaler.bmp
│   │   │   ├── resizegripverde.bmp
│   │   │   ├── restoreblue.bmp
│   │   │   ├── restorepaler.bmp
│   │   │   ├── restoreverde.bmp
│   │   │   ├── scrollbararrowsblue.bmp
│   │   │   ├── scrollbararrowspaler.bmp
│   │   │   ├── scrollbararrowsverde.bmp
│   │   │   ├── separator.bmp
│   │   │   ├── separatorvert.bmp
│   │   │   ├── sliderthumbblue.bmp
│   │   │   ├── sliderthumbbottomblue.bmp
│   │   │   ├── sliderthumbbottompaler.bmp
│   │   │   ├── sliderthumbbottomverde.bmp
│   │   │   ├── sliderthumbleftblue.bmp
│   │   │   ├── sliderthumbleftpaler.bmp
│   │   │   ├── sliderthumbleftverde.bmp
│   │   │   ├── sliderthumbpaler.bmp
│   │   │   ├── sliderthumbrightblue.bmp
│   │   │   ├── sliderthumbrightpaler.bmp
│   │   │   ├── sliderthumbrightverde.bmp
│   │   │   ├── sliderthumbtopblue.bmp
│   │   │   ├── sliderthumbtoppaler.bmp
│   │   │   ├── sliderthumbtopverde.bmp
│   │   │   ├── sliderthumbverde.bmp
│   │   │   ├── sliderthumbvertblue.bmp
│   │   │   ├── sliderthumbvertpaler.bmp
│   │   │   ├── sliderthumbvertverde.bmp
│   │   │   ├── slidertrackblue.bmp
│   │   │   ├── slidertrackpaler.bmp
│   │   │   ├── slidertrackverde.bmp
│   │   │   ├── smcloseblue.bmp
│   │   │   ├── smclosepaler.bmp
│   │   │   ├── smcloseverde.bmp
│   │   │   ├── smmaximizeblue.bmp
│   │   │   ├── smmaximizepaler.bmp
│   │   │   ├── smmaximizeverde.bmp
│   │   │   ├── smminimizeblue.bmp
│   │   │   ├── smminimizepaler.bmp
│   │   │   ├── smminimizeverde.bmp
│   │   │   ├── sources
│   │   │   ├── spindownblue.bmp
│   │   │   ├── spindownpaler.bmp
│   │   │   ├── spindownverde.bmp
│   │   │   ├── spinleftblue.bmp
│   │   │   ├── spinleftpaler.bmp
│   │   │   ├── spinleftverde.bmp
│   │   │   ├── spinrightblue.bmp
│   │   │   ├── spinrightpaler.bmp
│   │   │   ├── spinrightverde.bmp
│   │   │   ├── spinupblue.bmp
│   │   │   ├── spinuppaler.bmp
│   │   │   ├── spinupverde.bmp
│   │   │   ├── startbuttonblue.bmp
│   │   │   ├── startbuttonpaler.bmp
│   │   │   ├── startbuttonverde.bmp
│   │   │   ├── statuspane4.bmp
│   │   │   ├── statuspane4paler.bmp
│   │   │   ├── statuspane4verde.bmp
│   │   │   ├── tabbackground.bmp
│   │   │   ├── tabbackgroundblue.bmp
│   │   │   ├── tabbackgroundpaler.bmp
│   │   │   ├── tabbackgroundverde.bmp
│   │   │   ├── tabitemblue.bmp
│   │   │   ├── tabitemleftblue.bmp
│   │   │   ├── tabitemleftpaler.bmp
│   │   │   ├── tabitemleftverde.bmp
│   │   │   ├── tabitempaler.bmp
│   │   │   ├── tabitemrightblue.bmp
│   │   │   ├── tabitemrightpaler.bmp
│   │   │   ├── tabitemrightverde.bmp
│   │   │   ├── tabitemtopblue.bmp
│   │   │   ├── tabitemtopblue.psd
│   │   │   ├── tabitemtopleftblue.bmp
│   │   │   ├── tabitemtopleftpaler.bmp
│   │   │   ├── tabitemtopleftverde.bmp
│   │   │   ├── tabitemtoppaler.bmp
│   │   │   ├── tabitemtoprightblue.bmp
│   │   │   ├── tabitemtoprightpaler.bmp
│   │   │   ├── tabitemtoprightverde.bmp
│   │   │   ├── tabitemtopverde.bmp
│   │   │   ├── tabitemverde.bmp
│   │   │   ├── tabpaneblue.bmp
│   │   │   ├── tabpanepaler.bmp
│   │   │   ├── tabpaneverde.bmp
│   │   │   ├── taskbandbuttonblue.bmp
│   │   │   ├── taskbandbuttonverde.bmp
│   │   │   ├── taskbarbackground.bmp
│   │   │   ├── taskbarbackgroundblue.bmp
│   │   │   ├── taskbarsizingbarbottom.bmp
│   │   │   ├── taskbarsizingbarleft.bmp
│   │   │   ├── taskbarsizingbarright.bmp
│   │   │   ├── taskbarsizingbartop.bmp
│   │   │   ├── taskbartoolbarverde.bmp
│   │   │   ├── themes.ini
│   │   │   ├── toolbar2blue.bmp
│   │   │   ├── toolbar2paler.bmp
│   │   │   ├── toolbar2verde.bmp
│   │   │   ├── toolbarbuttonblue.bmp
│   │   │   ├── toolbarbuttonpaler.bmp
│   │   │   ├── toolbarbuttonverde.bmp
│   │   │   ├── toolbarsplitbuttondropdownblue.bmp
│   │   │   ├── toolbarsplitbuttondropdownpaler.bmp
│   │   │   ├── toolbarsplitbuttondropdownverde.bmp
│   │   │   ├── toolframebottompaler.bmp
│   │   │   ├── toolframebottomverde.bmp
│   │   │   ├── toolframeleftpaler.bmp
│   │   │   ├── toolframeleftverde.bmp
│   │   │   ├── toolframepaler.bmp
│   │   │   ├── toolframerightpaler.bmp
│   │   │   ├── toolframerightverde.bmp
│   │   │   ├── traychevronhoriz.bmp
│   │   │   ├── traychevronhorizopen.bmp
│   │   │   ├── traychevronvert.bmp
│   │   │   ├── traychevronvertopen.bmp
│   │   │   ├── traynotifybutton.bmp
│   │   │   ├── traynotifyhorizbackground.bmp
│   │   │   ├── traynotifyvertbackground.bmp
│   │   │   ├── vscrollarrowsblue.bmp
│   │   │   ├── vscrollarrowspaler.bmp
│   │   │   ├── vscrollarrowsverde.bmp
│   │   │   ├── vscrollshaftblue.bmp
│   │   │   ├── vscrollshaftpaler.bmp
│   │   │   ├── vscrollshaftverde.bmp
│   │   │   ├── vscrollthumbblue.bmp
│   │   │   ├── vscrollthumbpaler.bmp
│   │   │   ├── vscrollthumbverde.bmp
│   │   │   ├── vthumbgripper.bmp
│   │   │   ├── vthumbgripperpaler.bmp
│   │   │   └── vthumbgripperverde.bmp
│   │   ├── native/
│   │   │   ├── clean.bat
│   │   │   ├── default.ini
│   │   │   ├── groupbox.ntl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── native.dsp
│   │   │   ├── pushbutton.ntl
│   │   │   ├── sources
│   │   │   └── themes.ini
│   │   ├── professional/
│   │   │   ├── buttonblue.bmp
│   │   │   ├── captionbg.bmp
│   │   │   ├── captionsm.bmp
│   │   │   ├── checkboxblue.bmp
│   │   │   ├── chevbluebg.bmp
│   │   │   ├── chevron.bmp
│   │   │   ├── chevronblue.bmp
│   │   │   ├── chevtrans.bmp
│   │   │   ├── clean.bat
│   │   │   ├── closeblue.bmp
│   │   │   ├── closemdi.bmp
│   │   │   ├── combobuttonblue.bmp
│   │   │   ├── default.ini
│   │   │   ├── fieldoutlineblue.bmp
│   │   │   ├── framebottom.bmp
│   │   │   ├── frameleft.bmp
│   │   │   ├── frameright.bmp
│   │   │   ├── gripperblue.bmp
│   │   │   ├── grippervertblue.bmp
│   │   │   ├── groupboxblue.bmp
│   │   │   ├── groupboxbluecurved.bmp
│   │   │   ├── headersortarrow.bmp
│   │   │   ├── helpblue.bmp
│   │   │   ├── hscrollarrowsblue.bmp
│   │   │   ├── hscrollshaftblue.bmp
│   │   │   ├── hscrollthumbblue.bmp
│   │   │   ├── hthumbgripper.bmp
│   │   │   ├── listviewheaderblue.bmp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── maxcapnblue.bmp
│   │   │   ├── maximizeblue.bmp
│   │   │   ├── mincapnblue.bmp
│   │   │   ├── minimizeblue.bmp
│   │   │   ├── minimizemdi.bmp
│   │   │   ├── none.bmp
│   │   │   ├── placesbarbuttonblue.bmp
│   │   │   ├── professional.dsp
│   │   │   ├── progresschunkblue.bmp
│   │   │   ├── progresstrackblue.bmp
│   │   │   ├── radioblue.bmp
│   │   │   ├── radiobutton16.bmp
│   │   │   ├── radiobutton18.bmp
│   │   │   ├── radiobutton20.bmp
│   │   │   ├── radiobutton24.bmp
│   │   │   ├── radiobuttons.bmp
│   │   │   ├── radiobuttons.png
│   │   │   ├── rebarband.bmp
│   │   │   ├── resizegripblue.bmp
│   │   │   ├── restoreblue.bmp
│   │   │   ├── restoremdi.bmp
│   │   │   ├── scrollbararrowsblue.bmp
│   │   │   ├── separator.bmp
│   │   │   ├── separatorvert.bmp
│   │   │   ├── sliderthumbblue.bmp
│   │   │   ├── sliderthumbbottomblue.bmp
│   │   │   ├── sliderthumbleftblue.bmp
│   │   │   ├── sliderthumbrightblue.bmp
│   │   │   ├── sliderthumbtopblue.bmp
│   │   │   ├── sliderthumbvertblue.bmp
│   │   │   ├── slidertrackblue.bmp
│   │   │   ├── smcloseblue.bmp
│   │   │   ├── smmaximizeblue.bmp
│   │   │   ├── smminimizeblue.bmp
│   │   │   ├── sources
│   │   │   ├── spindownblue.bmp
│   │   │   ├── spinleftblue.bmp
│   │   │   ├── spinrightblue.bmp
│   │   │   ├── spinupblue.bmp
│   │   │   ├── startbuttonblue.bmp
│   │   │   ├── startpanellogoffbuttons.bmp
│   │   │   ├── startpanellogoffbuttonshot.bmp
│   │   │   ├── startpanelmfubackground.bmp
│   │   │   ├── startpanelmoreprogarrow.bmp
│   │   │   ├── startpanelmoreprogarrowhot.bmp
│   │   │   ├── startpanelmoreprogbackground.bmp
│   │   │   ├── startpaneluserbackground.bmp
│   │   │   ├── statuspane4.bmp
│   │   │   ├── tabbackgroundblue.bmp
│   │   │   ├── tabitemblue.bmp
│   │   │   ├── tabitemleftblue.bmp
│   │   │   ├── tabitemrightblue.bmp
│   │   │   ├── tabitemtopblue.bmp
│   │   │   ├── tabitemtopleftblue.bmp
│   │   │   ├── tabitemtoprightblue.bmp
│   │   │   ├── tabpaneblue.bmp
│   │   │   ├── taskbandbuttonblue.bmp
│   │   │   ├── taskbarsizingbarbottom.bmp
│   │   │   ├── taskbarsizingbarleft.bmp
│   │   │   ├── taskbarsizingbarright.bmp
│   │   │   ├── taskbarsizingbartop.bmp
│   │   │   ├── themes.ini
│   │   │   ├── tntoolbarbuttonblue.bmp
│   │   │   ├── toolbar2blue.bmp
│   │   │   ├── toolbarbuttonblue.bmp
│   │   │   ├── toolbarsplitbuttonblue.bmp
│   │   │   ├── toolbarsplitbuttondropdownblue.bmp
│   │   │   ├── toolframeblue.bmp
│   │   │   ├── toolframebottom.bmp
│   │   │   ├── toolframeleft.bmp
│   │   │   ├── toolframeright.bmp
│   │   │   ├── traychevronhoriz.bmp
│   │   │   ├── traychevronhorizopen.bmp
│   │   │   ├── traychevronvert.bmp
│   │   │   ├── traychevronvertopen.bmp
│   │   │   ├── traynotifyhorizbackground.bmp
│   │   │   ├── traynotifyvertbackground.bmp
│   │   │   ├── vscrollarrowsblue.bmp
│   │   │   ├── vscrollshaftblue.bmp
│   │   │   ├── vscrollthumbblue.bmp
│   │   │   └── vthumbgripper.bmp
│   │   ├── shellstyle/
│   │   │   ├── blue/
│   │   │   │   ├── blockwm.bmp
│   │   │   │   ├── blue_ss.h
│   │   │   │   ├── blue_ss.rc
│   │   │   │   ├── cpanel_icon.bmp
│   │   │   │   ├── cpstyle.uix
│   │   │   │   ├── cpwatermark.bmp
│   │   │   │   ├── cpwebvw.css
│   │   │   │   ├── down.bmp
│   │   │   │   ├── downhot.bmp
│   │   │   │   ├── downhotmain.bmp
│   │   │   │   ├── downmain.bmp
│   │   │   │   ├── headermain.bmp
│   │   │   │   ├── headersection.bmp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── music_icon.bmp
│   │   │   │   ├── music_listview.bmp
│   │   │   │   ├── music_tasks.bmp
│   │   │   │   ├── pictures_icon.bmp
│   │   │   │   ├── pictures_listview.bmp
│   │   │   │   ├── pictures_tasks.bmp
│   │   │   │   ├── search_icon.bmp
│   │   │   │   ├── search_listview.bmp
│   │   │   │   ├── search_tasks.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── style.uix
│   │   │   │   ├── taskbullet.gif
│   │   │   │   ├── uahelp.css
│   │   │   │   ├── up.bmp
│   │   │   │   ├── uphot.bmp
│   │   │   │   ├── uphotmain.bmp
│   │   │   │   ├── upmain.bmp
│   │   │   │   ├── video_icon.bmp
│   │   │   │   ├── video_listview.bmp
│   │   │   │   └── video_tasks.bmp
│   │   │   ├── classic/
│   │   │   │   ├── blockwm.bmp
│   │   │   │   ├── class_ss.h
│   │   │   │   ├── class_ss.rc
│   │   │   │   ├── cpanel_icon.bmp
│   │   │   │   ├── cpstyle.uix
│   │   │   │   ├── down.bmp
│   │   │   │   ├── downhot.bmp
│   │   │   │   ├── downhotmain.bmp
│   │   │   │   ├── downmain.bmp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── music_icon.bmp
│   │   │   │   ├── pictures_icon.bmp
│   │   │   │   ├── search_icon.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── style.uix
│   │   │   │   ├── up.bmp
│   │   │   │   ├── uphot.bmp
│   │   │   │   ├── uphotmain.bmp
│   │   │   │   ├── upmain.bmp
│   │   │   │   └── video_icon.bmp
│   │   │   ├── homestead/
│   │   │   │   ├── blockwm.bmp
│   │   │   │   ├── cpanel_icon.bmp
│   │   │   │   ├── cpstyle.uix
│   │   │   │   ├── cpwatermark.bmp
│   │   │   │   ├── cpwebvw.css
│   │   │   │   ├── down.bmp
│   │   │   │   ├── downhot.bmp
│   │   │   │   ├── downhotmain.bmp
│   │   │   │   ├── downmain.bmp
│   │   │   │   ├── headermain.bmp
│   │   │   │   ├── headersection.bmp
│   │   │   │   ├── home_ss.h
│   │   │   │   ├── home_ss.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── music_icon.bmp
│   │   │   │   ├── music_listview.bmp
│   │   │   │   ├── music_tasks.bmp
│   │   │   │   ├── pictures_icon.bmp
│   │   │   │   ├── pictures_listview.bmp
│   │   │   │   ├── pictures_tasks.bmp
│   │   │   │   ├── search_icon.bmp
│   │   │   │   ├── search_listview.bmp
│   │   │   │   ├── search_tasks.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── style.uix
│   │   │   │   ├── taskbullet.gif
│   │   │   │   ├── uahelp.css
│   │   │   │   ├── up.bmp
│   │   │   │   ├── uphot.bmp
│   │   │   │   ├── uphotmain.bmp
│   │   │   │   ├── upmain.bmp
│   │   │   │   ├── video_icon.bmp
│   │   │   │   ├── video_listview.bmp
│   │   │   │   └── video_tasks.bmp
│   │   │   ├── metallic/
│   │   │   │   ├── blockwm.bmp
│   │   │   │   ├── cpanel_icon.bmp
│   │   │   │   ├── cpstyle.uix
│   │   │   │   ├── cpwatermark.bmp
│   │   │   │   ├── cpwebvw.css
│   │   │   │   ├── down.bmp
│   │   │   │   ├── downhot.bmp
│   │   │   │   ├── downhotmain.bmp
│   │   │   │   ├── downmain.bmp
│   │   │   │   ├── headermain.bmp
│   │   │   │   ├── headersection.bmp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── metal_ss.h
│   │   │   │   ├── metal_ss.rc
│   │   │   │   ├── music_icon.bmp
│   │   │   │   ├── music_listview.bmp
│   │   │   │   ├── music_tasks.bmp
│   │   │   │   ├── pictures_icon.bmp
│   │   │   │   ├── pictures_listview.bmp
│   │   │   │   ├── pictures_tasks.bmp
│   │   │   │   ├── search_icon.bmp
│   │   │   │   ├── search_listview.bmp
│   │   │   │   ├── search_tasks.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── style.uix
│   │   │   │   ├── taskbullet.gif
│   │   │   │   ├── uahelp.css
│   │   │   │   ├── up.bmp
│   │   │   │   ├── uphot.bmp
│   │   │   │   ├── uphotmain.bmp
│   │   │   │   ├── upmain.bmp
│   │   │   │   ├── video_icon.bmp
│   │   │   │   ├── video_listview.bmp
│   │   │   │   └── video_tasks.bmp
│   │   │   ├── common.h
│   │   │   ├── common.rc
│   │   │   ├── cpstyle_common.uix
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── scrollbar_themed.uix
│   │   │   ├── scrollbar_win32.uix
│   │   │   ├── shellstyle.def
│   │   │   ├── shellstyle.rcv
│   │   │   └── style_common.uix
│   │   ├── controls.txt
│   │   ├── datastructs.ppt
│   │   ├── dirs
│   │   ├── ntl.txt
│   │   ├── packthem.ppt
│   │   ├── schema.ppt
│   │   ├── schema.txt
│   │   ├── tak.txt
│   │   ├── thememgr.ppt
│   │   └── themes.txt
│   ├── themefiles/
│   │   ├── bla/
│   │   │   ├── luna.theme
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── common/
│   │   │   ├── classic.theme
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dtc/
│   │   │   ├── luna.theme
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ent/
│   │   │   ├── luna.theme
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── per/
│   │   │   ├── luna.theme
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── pro/
│   │   │   ├── luna.theme
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── srv/
│   │   │   ├── luna.theme
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dirs
│   │   └── makefile.inc
│   ├── themeldr/
│   │   ├── errors.cpp
│   │   ├── log.cpp
│   │   ├── makefile
│   │   ├── ntlparse.cpp
│   │   ├── parser.cpp
│   │   ├── scanner.cpp
│   │   ├── signing.cpp
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── themeldr.dsp
│   │   ├── tmreg.cpp
│   │   ├── tmutils.cpp
│   │   └── utils.cpp
│   ├── themesel/
│   │   ├── genlpage.cpp
│   │   ├── main.cpp
│   │   ├── main.h
│   │   ├── makefile
│   │   ├── pageinfo.cpp
│   │   ├── pageinfo.h
│   │   ├── pch.cpp
│   │   ├── pch.h
│   │   ├── resource.h
│   │   ├── resource.hm
│   │   ├── sample.cpp
│   │   ├── sample.h
│   │   ├── samples.cpp
│   │   ├── sbpage.cpp
│   │   ├── small.ico
│   │   ├── sources
│   │   ├── stylespage.cpp
│   │   ├── themesel.dsp
│   │   ├── themesel.exe.manifest
│   │   ├── themesel.ico
│   │   ├── themesel.manifest
│   │   └── themesel.rc
│   ├── themeui/
│   │   ├── advappearpg.cpp
│   │   ├── advappearpg.h
│   │   ├── advdlg.cpp
│   │   ├── advdlg.h
│   │   ├── appscheme.cpp
│   │   ├── appscheme.h
│   │   ├── appsize.cpp
│   │   ├── appsize.h
│   │   ├── appstyle.cpp
│   │   ├── appstyle.h
│   │   ├── baseappearpg.cpp
│   │   ├── baseappearpg.h
│   │   ├── classfactory.cpp
│   │   ├── classfactory.h
│   │   ├── color16.bmp
│   │   ├── color2.cpp
│   │   ├── color24.bmp
│   │   ├── color4.bmp
│   │   ├── color4d.bmp
│   │   ├── color8.bmp
│   │   ├── colorpic.cpp
│   │   ├── coverwnd.cpp
│   │   ├── coverwnd.h
│   │   ├── custfont.cpp
│   │   ├── debug.cpp
│   │   ├── deskcmmn.cpp
│   │   ├── deskcmmn.h
│   │   ├── deskcplext.h
│   │   ├── displaysettings.cpp
│   │   ├── displaysettings.h
│   │   ├── dllmain.cpp
│   │   ├── dllreg.cpp
│   │   ├── dragsize.cpp
│   │   ├── dragsize.h
│   │   ├── effectsadvpg.cpp
│   │   ├── effectsadvpg.h
│   │   ├── effectsbasepg.cpp
│   │   ├── effectsbasepg.h
│   │   ├── energyst.bmp
│   │   ├── enumunknown.cpp
│   │   ├── enumunknown.h
│   │   ├── exe.cpp
│   │   ├── exe.h
│   │   ├── fake.cpp
│   │   ├── fontfix.cpp
│   │   ├── fontfix.h
│   │   ├── general.cpp
│   │   ├── guids.cpp
│   │   ├── guids.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── monitor.bmp
│   │   ├── notes.txt
│   │   ├── ntreg.cpp
│   │   ├── ntreg.hxx
│   │   ├── previewsm.cpp
│   │   ├── previewsm.h
│   │   ├── previewth.cpp
│   │   ├── previewth.h
│   │   ├── priv.h
│   │   ├── regutil.cpp
│   │   ├── regutil.h
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── resource.rcv
│   │   ├── screenresfixer.cpp
│   │   ├── screenresfixer.h
│   │   ├── screensaverpg.cpp
│   │   ├── screensaverpg.h
│   │   ├── selfreg.inx
│   │   ├── settings.cpp
│   │   ├── settings.h
│   │   ├── settingspg.cpp
│   │   ├── settingspg.h
│   │   ├── sources
│   │   ├── stgtheme.cpp
│   │   ├── stgtheme.h
│   │   ├── store.cpp
│   │   ├── store.h
│   │   ├── theme.ico
│   │   ├── themefile.cpp
│   │   ├── themefile.h
│   │   ├── themepg.cpp
│   │   ├── themepg.h
│   │   ├── themeui.def
│   │   ├── themeutils.cpp
│   │   ├── themeutils.h
│   │   ├── thscheme.cpp
│   │   ├── thscheme.h
│   │   ├── thsettingspg.cpp
│   │   ├── thsettingspg.h
│   │   ├── thsize.cpp
│   │   ├── thsize.h
│   │   ├── thstyle.cpp
│   │   ├── thstyle.h
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── windowsshell.manifest
│   │   └── wmpapitemp.h
│   ├── uxbud/
│   │   ├── bitmaps.exe
│   │   ├── clean.bat
│   │   ├── image.png
│   │   ├── makefile
│   │   ├── makezip.bat
│   │   ├── objdump.ok
│   │   ├── propdump.ok
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── tests.cpp
│   │   ├── tests.h
│   │   ├── testtheme.ini
│   │   ├── uxbud.cpp
│   │   ├── uxbud.dsp
│   │   ├── uxbud.dsw
│   │   ├── uxbud.h
│   │   └── uxbud.ok
│   ├── uxtheme/
│   │   ├── appinfo.cpp
│   │   ├── appinfo.h
│   │   ├── blackrect.cpp
│   │   ├── bmpcache.cpp
│   │   ├── bmpcache.h
│   │   ├── borderfill.cpp
│   │   ├── borderfill.h
│   │   ├── cache.cpp
│   │   ├── cache.h
│   │   ├── cachelist.cpp
│   │   ├── cachelist.h
│   │   ├── dllmain.cpp
│   │   ├── drawbase.cpp
│   │   ├── drawbase.h
│   │   ├── drawhelp.cpp
│   │   ├── drawhelp.h
│   │   ├── filedump.cpp
│   │   ├── filedump.h
│   │   ├── gdisemu.cpp
│   │   ├── gdisemu.h
│   │   ├── globals.cpp
│   │   ├── globals.h
│   │   ├── gradient.cpp
│   │   ├── gradient.h
│   │   ├── handlers.cpp
│   │   ├── handlers.h
│   │   ├── imagefile.cpp
│   │   ├── imagefile.h
│   │   ├── info.cpp
│   │   ├── info.h
│   │   ├── loader.cpp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── messagebroadcast.cpp
│   │   ├── messagebroadcast.h
│   │   ├── nctheme.cpp
│   │   ├── nctheme.h
│   │   ├── ninegrid2.cpp
│   │   ├── ninegrid2.h
│   │   ├── ntleng.cpp
│   │   ├── paramchecks.h
│   │   ├── render.cpp
│   │   ├── render.h
│   │   ├── renderlist.cpp
│   │   ├── renderlist.h
│   │   ├── resource.h
│   │   ├── rgn.cpp
│   │   ├── rgn.h
│   │   ├── sample.bmp
│   │   ├── scroll.cpp
│   │   ├── scroll.h
│   │   ├── scrollp.cpp
│   │   ├── scrollp.h
│   │   ├── services.cpp
│   │   ├── services.h
│   │   ├── sethook.cpp
│   │   ├── sethook.h
│   │   ├── small.ico
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── textdraw.cpp
│   │   ├── textdraw.h
│   │   ├── textfade.cpp
│   │   ├── themefile.cpp
│   │   ├── themeldr.cpp
│   │   ├── themesection.cpp
│   │   ├── themesection.h
│   │   ├── themeserver.cpp
│   │   ├── themeserver.h
│   │   ├── uxtheme.dsp
│   │   ├── uxtheme.ico
│   │   ├── uxtheme.rc
│   │   ├── uxtheme.rcv
│   │   ├── uxtheme.src
│   │   ├── windowsshell.manifest
│   │   ├── wrapper.cpp
│   │   └── wrapper.h
│   ├── buildall.bat
│   ├── clean.bat
│   ├── dirs
│   ├── getuxbud.bat
│   ├── install.txt
│   ├── newapi.bat
│   ├── newpack.bat
│   ├── pack32.bat
│   ├── pack64.bat
│   ├── release.bat
│   ├── remote.dsp
│   ├── testfiles.inf
│   ├── themebld.inc
│   ├── themeoff.reg
│   ├── themeon.reg
│   ├── themes.dsp
│   ├── themes.dsw
│   ├── themes.opt
│   ├── todo.doc
│   └── zapobj.bat
├── thunk/
│   ├── cctl1632.inc
│   ├── cctl1632.thk
│   ├── dlgcbid.inc
│   ├── dlgthk.inc
│   ├── dlgthk.thk
│   ├── dlgtypes.thk
│   ├── flatdocs.txt
│   ├── fltthk.inc
│   ├── makefile
│   ├── shl1632.inc
│   ├── shl1632.thk
│   ├── shl1632d.sed
│   ├── shl3216.inc
│   ├── shl3216.thk
│   ├── shlthk.sed
│   ├── thk.inc
│   ├── types.thk
│   ├── win31err.inc
│   └── winerror.inc
├── tools/
│   ├── balloon/
│   │   ├── balloon.cpp
│   │   ├── balloon.dsp
│   │   ├── balloon.dsw
│   │   ├── balloon.opt
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── blesslnk/
│   │   ├── app.ico
│   │   ├── blesslnk.cpp
│   │   ├── blesslnk.rc
│   │   ├── cdfsubs.cpp
│   │   ├── cdfsubs.hpp
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── resrc1.h
│   │   ├── sources
│   │   └── subs.cpp
│   ├── chinproc/
│   │   ├── app.cpp
│   │   ├── app.ico
│   │   ├── app.rc
│   │   ├── app.rcv
│   │   ├── debug.c
│   │   ├── makefile
│   │   ├── priv.h
│   │   ├── resource.h
│   │   └── sources
│   ├── cleaninf/
│   │   ├── app.cpp
│   │   ├── app.ico
│   │   ├── app.rc
│   │   ├── app.rcv
│   │   ├── cleaninf.rc
│   │   ├── debug.c
│   │   ├── gnumakefile
│   │   ├── makefile
│   │   ├── parse.cpp
│   │   ├── parse.h
│   │   ├── priv.h
│   │   ├── resource.h
│   │   └── sources
│   ├── clip/
│   │   ├── clip.cpp
│   │   ├── clip.dsp
│   │   ├── clip.dsw
│   │   ├── clip.plg
│   │   ├── idlist.cpp
│   │   ├── idlist.h
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── ddespy/
│   │   ├── ddespy.c
│   │   ├── ddespy.def
│   │   ├── ddespy.dlg
│   │   ├── ddespy.h
│   │   ├── ddespy.ico
│   │   ├── ddespy.rc
│   │   ├── dialog.h
│   │   ├── globals.h
│   │   ├── lists.c
│   │   ├── lists.h
│   │   ├── makefile
│   │   ├── sources
│   │   └── testsubs.c
│   ├── drv/
│   │   ├── drv.cpp
│   │   ├── makefile
│   │   └── sources
│   ├── drvfull/
│   │   ├── dfcm.cpp
│   │   ├── dfcm.h
│   │   ├── dfcm2.cpp
│   │   ├── dfeject.cpp
│   │   ├── dfeject.h
│   │   ├── dferr.h
│   │   ├── dfhlprs.cpp
│   │   ├── dfhlprs.h
│   │   ├── dfioctl.cpp
│   │   ├── dfioctl.h
│   │   ├── dfpnp.cpp
│   │   ├── dfpnp.h
│   │   ├── dfstpdi.cpp
│   │   ├── dfstpdi.h
│   │   ├── dfuser.cpp
│   │   ├── dfuser.h
│   │   ├── dfwnet.cpp
│   │   ├── drvfull.cpp
│   │   ├── drvfull.h
│   │   ├── makefile
│   │   └── sources
│   ├── extwiz/
│   │   ├── res/
│   │   │   └── ext.ico
│   │   ├── template/
│   │   │   ├── cm.cpp
│   │   │   ├── cm.h
│   │   │   ├── confirm.inf
│   │   │   ├── dlldata.c
│   │   │   ├── ei.cpp
│   │   │   ├── ei.h
│   │   │   ├── icon1.ico
│   │   │   ├── it.cpp
│   │   │   ├── it.h
│   │   │   ├── newproj.inf
│   │   │   ├── ps.cpp
│   │   │   ├── ps.h
│   │   │   ├── resource.h
│   │   │   ├── root.clw
│   │   │   ├── root.cpp
│   │   │   ├── root.def
│   │   │   ├── root.h
│   │   │   ├── root.rc
│   │   │   ├── root.rgs
│   │   │   ├── root.tlb
│   │   │   ├── shellext.idl
│   │   │   ├── shellps.def
│   │   │   ├── shellps.mk
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── chooser.cpp
│   │   ├── chooser.h
│   │   ├── debug.cpp
│   │   ├── debug.h
│   │   ├── ext.aps
│   │   ├── ext.clw
│   │   ├── ext.cpp
│   │   ├── ext.dsp
│   │   ├── ext.dsw
│   │   ├── ext.h
│   │   ├── ext.ncb
│   │   ├── ext.opt
│   │   ├── ext.plg
│   │   ├── ext.rc
│   │   ├── extaw.cpp
│   │   ├── extaw.h
│   │   ├── extdlg.cpp
│   │   ├── extdlg.h
│   │   ├── readme.txt
│   │   ├── resource.h
│   │   ├── shextdlg.cpp
│   │   ├── shextdlg.h
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── fileassoc/
│   │   ├── stats/
│   │   │   ├── stats.hta
│   │   │   ├── stats.htm
│   │   │   ├── stats.ico
│   │   │   └── stats.js
│   │   ├── wwwroot/
│   │   │   ├── fileassoc/
│   │   │   │   ├── 0409/
│   │   │   │   │   ├── xml/
│   │   │   │   │   │   ├── acad.xml
│   │   │   │   │   │   ├── asp.xml
│   │   │   │   │   │   ├── asx.xml
│   │   │   │   │   │   ├── au.xml
│   │   │   │   │   │   ├── bmp.xml
│   │   │   │   │   │   ├── cdr.xml
│   │   │   │   │   │   ├── cpp.xml
│   │   │   │   │   │   ├── doc.xml
│   │   │   │   │   │   ├── dxf.xml
│   │   │   │   │   │   ├── fpx.xml
│   │   │   │   │   │   ├── gif.xml
│   │   │   │   │   │   ├── h.xml
│   │   │   │   │   │   ├── hwp.xml
│   │   │   │   │   │   ├── ics.xml
│   │   │   │   │   │   ├── jpg.xml
│   │   │   │   │   │   ├── list.asp
│   │   │   │   │   │   ├── lit.xml
│   │   │   │   │   │   ├── m3u.xml
│   │   │   │   │   │   ├── mdb.xml
│   │   │   │   │   │   ├── mic.xml
│   │   │   │   │   │   ├── mix.xml
│   │   │   │   │   │   ├── mny.xml
│   │   │   │   │   │   ├── mov.xml
│   │   │   │   │   │   ├── mp3.xml
│   │   │   │   │   │   ├── pdb.xml
│   │   │   │   │   │   ├── pdf.xml
│   │   │   │   │   │   ├── pls.xml
│   │   │   │   │   │   ├── ppt.xml
│   │   │   │   │   │   ├── psd.xml
│   │   │   │   │   │   ├── pst.xml
│   │   │   │   │   │   ├── qt.xml
│   │   │   │   │   │   ├── ra.xml
│   │   │   │   │   │   ├── ram.xml
│   │   │   │   │   │   ├── redir.asp
│   │   │   │   │   │   ├── rm.xml
│   │   │   │   │   │   ├── searche.xml
│   │   │   │   │   │   ├── smi.xml
│   │   │   │   │   │   ├── smil.xml
│   │   │   │   │   │   ├── unknown.xml
│   │   │   │   │   │   ├── vcf.xml
│   │   │   │   │   │   ├── vcs.xml
│   │   │   │   │   │   ├── vsd.xml
│   │   │   │   │   │   ├── vss.xml
│   │   │   │   │   │   ├── wma.xml
│   │   │   │   │   │   ├── xls.xml
│   │   │   │   │   │   ├── xm.xml
│   │   │   │   │   │   └── zip.xml
│   │   │   │   │   ├── enfallback.asp
│   │   │   │   │   ├── faq.asp
│   │   │   │   │   ├── fileassoc.css
│   │   │   │   │   ├── pagetemplate.xsl
│   │   │   │   │   └── searchengine.xsl
│   │   │   │   └── fileassoc.asp
│   │   │   ├── publishwizard/
│   │   │   │   ├── fuji.ico
│   │   │   │   ├── kodak.ico
│   │   │   │   ├── ofoto.ico
│   │   │   │   ├── usa.xml
│   │   │   │   └── xdrive.ico
│   │   │   └── setup/
│   │   │       └── token.xml
│   │   └── notes.txt
│   ├── hdrver/
│   │   ├── ie10.c
│   │   ├── ie30.c
│   │   ├── ie40.c
│   │   ├── ie50.c
│   │   ├── ie51.c
│   │   ├── ie55.c
│   │   ├── ie60.c
│   │   ├── makefile
│   │   └── sources
│   ├── netplwiz/
│   │   ├── makefile
│   │   ├── netplwizexe.c
│   │   └── sources
│   ├── packchk/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mkinc.pl
│   │   ├── packchk.cpp
│   │   ├── readme.txt
│   │   ├── results.csv
│   │   └── sources
│   ├── regdate/
│   │   ├── main.cpp
│   │   ├── makefile
│   │   └── sources
│   ├── reginst/
│   │   ├── app.cpp
│   │   ├── app.ico
│   │   ├── app.rc
│   │   ├── app.rcv
│   │   ├── debug.c
│   │   ├── makefile
│   │   ├── priv.h
│   │   ├── resource.h
│   │   └── sources
│   ├── shlexts/
│   │   ├── cpp/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ntsd/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── drawicon.cpp
│   │   ├── exts.h
│   │   ├── genuedef.c
│   │   ├── makefile.inc
│   │   ├── msgs.cpp
│   │   ├── msgs.h
│   │   ├── ntsd.txt
│   │   ├── pidlcmds.cpp
│   │   ├── precomp.h
│   │   ├── readme.txt
│   │   ├── shlexts.c
│   │   ├── shlexts.rc
│   │   ├── shlkdx.h
│   │   ├── sources.inc
│   │   ├── stackwlk.cpp
│   │   └── usercmds.cpp
│   ├── starbuck/
│   │   ├── classfactory.cpp
│   │   ├── classfactory.h
│   │   ├── debug.cpp
│   │   ├── dllload.cpp
│   │   ├── dllload.h
│   │   ├── dllmain.cpp
│   │   ├── dllreg.cpp
│   │   ├── guids.cpp
│   │   ├── guids.h
│   │   ├── imagemenu.cpp
│   │   ├── imagemenu.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── priv.h
│   │   ├── resource.h
│   │   ├── resource.rc
│   │   ├── resource.rcv
│   │   ├── selfreg.inx
│   │   ├── sources
│   │   ├── starbuck.def
│   │   ├── util.cpp
│   │   └── util.h
│   ├── stubgen/
│   │   ├── makefile
│   │   ├── sources
│   │   └── stubgen.c
│   ├── test/
│   │   ├── makefile
│   │   ├── sources
│   │   └── test.cpp
│   └── dirs
├── typebin/
│   └── i386/
│       ├── ascparse.exe
│       ├── nfparse.exe
│       ├── pdlparse.exe
│       ├── tldiff.exe
│       └── tlviewer.exe
├── types/
│   ├── makefile
│   ├── makefile.inc
│   ├── shdocvw.ref
│   ├── shell32.ref
│   ├── sources
│   └── tldiff.ini
├── wallpaper/
│   ├── bla/
│   │   ├── makefile
│   │   └── sources
│   ├── common/
│   │   ├── ascent.jpg
│   │   ├── autumn.jpg
│   │   ├── azul.jpg
│   │   ├── bliss.jpg
│   │   ├── crystal.jpg
│   │   ├── follow.jpg
│   │   ├── friend.jpg
│   │   ├── home.jpg
│   │   ├── makefile
│   │   ├── moon.jpg
│   │   ├── peace.jpg
│   │   ├── power.jpg
│   │   ├── purplef.jpg
│   │   ├── radiance.jpg
│   │   ├── redmoon.jpg
│   │   ├── ripple.jpg
│   │   ├── sources
│   │   ├── stoneh.jpg
│   │   ├── tulips.jpg
│   │   ├── vortec.jpg
│   │   └── wind.jpg
│   ├── dtc/
│   │   ├── makefile
│   │   └── sources
│   ├── ent/
│   │   ├── makefile
│   │   └── sources
│   ├── per/
│   │   ├── makefile
│   │   ├── sources
│   │   └── winxp.jpg
│   ├── pro/
│   │   ├── makefile
│   │   ├── sources
│   │   └── winxp.jpg
│   ├── srv/
│   │   ├── makefile
│   │   └── sources
│   ├── dirs
│   └── winxp.jpg
├── ccshell.ini
├── common.inc
├── common.mk
├── dirs
├── dummy.txt
├── gnumakefile
├── makefile.inc
└── project.mk
```
