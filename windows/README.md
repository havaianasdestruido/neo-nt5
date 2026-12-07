# windows/

This project contains Win32 client/kernel GUI plumbing, GDI/USER, console support, text/input and application compatibility. It is **not** a synonym for the entire OS; native executive code is in [`base/ntos`](../../base/ntos) and desktop applications in [`shell/`](shell.md). [`windows/dirs`](../../windows/dirs) gives its build traversal; the [catalog](../catalog/windows.md) covers all nested folders.

For the detailed component guide, see [agents/components/windows.md](../agents/components/windows.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
windows/
├── advcore/
│   ├── ctf/
│   │   ├── aimm1.2/
│   │   │   ├── aimmwrap/
│   │   │   │   ├── api.cpp
│   │   │   │   ├── atom.cpp
│   │   │   │   ├── atom.h
│   │   │   │   ├── crtfree.cpp
│   │   │   │   ├── debug.c
│   │   │   │   ├── delay.cpp
│   │   │   │   ├── delay.h
│   │   │   │   ├── dimmex.cpp
│   │   │   │   ├── dimmex.h
│   │   │   │   ├── dimmwrp.cpp
│   │   │   │   ├── dimmwrp.h
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── immif.def
│   │   │   │   ├── imtf.rc
│   │   │   │   ├── list.cpp
│   │   │   │   ├── list.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── oldaimm.cpp
│   │   │   │   ├── oldaimm.h
│   │   │   │   ├── private.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── sources
│   │   │   │   └── tls.h
│   │   │   ├── dimm/
│   │   │   │   ├── aime.cpp
│   │   │   │   ├── aime_hook.cpp
│   │   │   │   ├── aime_kl.cpp
│   │   │   │   ├── aime_wnd.cpp
│   │   │   │   ├── cdimm.h
│   │   │   │   ├── cimm32.cpp
│   │   │   │   ├── cimm32.h
│   │   │   │   ├── context.cpp
│   │   │   │   ├── context.h
│   │   │   │   ├── crtfree.cpp
│   │   │   │   ├── crtfree.h
│   │   │   │   ├── ctxtlist.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── defs.h
│   │   │   │   ├── delay.h
│   │   │   │   ├── dimm.cpp
│   │   │   │   ├── dimm.rcv
│   │   │   │   ├── enum.cpp
│   │   │   │   ├── enum.h
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── guidmap.cpp
│   │   │   │   ├── imccomp.h
│   │   │   │   ├── imclock2.cpp
│   │   │   │   ├── imclock2.h
│   │   │   │   ├── imewnd.cpp
│   │   │   │   ├── imewnd.h
│   │   │   │   ├── imewndhd.cpp
│   │   │   │   ├── imewndhd.h
│   │   │   │   ├── immapp.cpp
│   │   │   │   ├── immcom.cpp
│   │   │   │   ├── immdevaw.h
│   │   │   │   ├── immime.cpp
│   │   │   │   ├── list.cpp
│   │   │   │   ├── list.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pimm.cpp
│   │   │   │   ├── pimm.h
│   │   │   │   ├── private.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── registry.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── uiwnd.cpp
│   │   │   │   ├── uiwnd.h
│   │   │   │   └── util.h
│   │   │   ├── inc/
│   │   │   │   ├── actdict.h
│   │   │   │   ├── ctxtcomp.h
│   │   │   │   ├── imclock.h
│   │   │   │   ├── imeapp.h
│   │   │   │   ├── imeutil.h
│   │   │   │   ├── imtls.h
│   │   │   │   ├── outpos.h
│   │   │   │   └── resource.h
│   │   │   ├── lib/
│   │   │   │   ├── imeutil.c
│   │   │   │   ├── makefile
│   │   │   │   ├── private.h
│   │   │   │   └── sources
│   │   │   ├── uuid/
│   │   │   │   ├── aimm.idl
│   │   │   │   ├── aimm12.idl
│   │   │   │   ├── aimm_g.c
│   │   │   │   ├── aimmex.idl
│   │   │   │   ├── aimmp.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── msuimw32.idl
│   │   │   │   └── sources
│   │   │   ├── win32/
│   │   │   │   ├── a_cime.cpp
│   │   │   │   ├── a_comp.cpp
│   │   │   │   ├── a_context.cpp
│   │   │   │   ├── a_context.h
│   │   │   │   ├── a_server.cpp
│   │   │   │   ├── a_wrappers.cpp
│   │   │   │   ├── a_wrappers.h
│   │   │   │   ├── caime.cpp
│   │   │   │   ├── caime.h
│   │   │   │   ├── candpos.cpp
│   │   │   │   ├── candpos.h
│   │   │   │   ├── cic.cpp
│   │   │   │   ├── cime.cpp
│   │   │   │   ├── cime.h
│   │   │   │   ├── cmpevcb.cpp
│   │   │   │   ├── cmpevcb.h
│   │   │   │   ├── compstr.cpp
│   │   │   │   ├── compstr.h
│   │   │   │   ├── crtfree.cpp
│   │   │   │   ├── debug.c
│   │   │   │   ├── editcomp.cpp
│   │   │   │   ├── editcomp.h
│   │   │   │   ├── editses.cpp
│   │   │   │   ├── editses.h
│   │   │   │   ├── funcprv.cpp
│   │   │   │   ├── funcprv.h
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── icocb.cpp
│   │   │   │   ├── icocb.h
│   │   │   │   ├── idebug.cpp
│   │   │   │   ├── idebug.h
│   │   │   │   ├── imedefs.h
│   │   │   │   ├── immif.h
│   │   │   │   ├── init.cpp
│   │   │   │   ├── korimx.h
│   │   │   │   ├── langchx.h
│   │   │   │   ├── langct.cpp
│   │   │   │   ├── langct.h
│   │   │   │   ├── langjpn.h
│   │   │   │   ├── langkor.cpp
│   │   │   │   ├── langkor.h
│   │   │   │   ├── language.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── misc.cpp
│   │   │   │   ├── mouse.cpp
│   │   │   │   ├── mouse.h
│   │   │   │   ├── private.h
│   │   │   │   ├── profile.cpp
│   │   │   │   ├── profile.h
│   │   │   │   ├── reconvcb.cpp
│   │   │   │   ├── reconvcb.h
│   │   │   │   ├── sources
│   │   │   │   ├── tmgrevcb.cpp
│   │   │   │   ├── tmgrevcb.h
│   │   │   │   ├── txtevcb.cpp
│   │   │   │   ├── txtevcb.h
│   │   │   │   ├── ui.cpp
│   │   │   │   ├── uiwndhd.cpp
│   │   │   │   └── uiwndhd.h
│   │   │   ├── common.inc
│   │   │   └── dirs
│   │   ├── cicload/
│   │   │   ├── cicload.cpp
│   │   │   ├── cicload.h
│   │   │   ├── cicload.rc
│   │   │   ├── cicload.rcv
│   │   │   ├── crtfree.cpp
│   │   │   ├── ctfmon.manifest
│   │   │   ├── debug.c
│   │   │   ├── indic.ico
│   │   │   ├── loader.cpp
│   │   │   ├── loader.h
│   │   │   ├── makefile
│   │   │   ├── private.h
│   │   │   ├── regwatch.cpp
│   │   │   ├── regwatch.h
│   │   │   └── sources
│   │   ├── cicmem/
│   │   │   ├── makefile
│   │   │   ├── mem.cpp
│   │   │   ├── private.h
│   │   │   └── sources
│   │   ├── cicsthkl/
│   │   │   ├── inc/
│   │   │   │   ├── cicsthkl.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   ├── makefile
│   │   │   │   ├── private.h
│   │   │   │   ├── sources
│   │   │   │   └── substhkl.cpp
│   │   │   └── dirs
│   │   ├── ctf.64/
│   │   │   ├── sptip/
│   │   │   │   ├── makefile
│   │   │   │   ├── sapilayr.def
│   │   │   │   ├── server.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── sptip.chm
│   │   │   │   ├── sptip.rc
│   │   │   │   └── sptip.rcv
│   │   │   └── dirs
│   │   ├── cuilib/
│   │   │   ├── cuiarray.cpp
│   │   │   ├── cuiarray.h
│   │   │   ├── cuibln.cpp
│   │   │   ├── cuibln.h
│   │   │   ├── cuidebug.cpp
│   │   │   ├── cuidebug.h
│   │   │   ├── cuiicon.h
│   │   │   ├── cuilib.cpp
│   │   │   ├── cuilib.h
│   │   │   ├── cuimem.h
│   │   │   ├── cuimenu.cpp
│   │   │   ├── cuimenu.h
│   │   │   ├── cuiobj.cpp
│   │   │   ├── cuiobj.h
│   │   │   ├── cuires.h
│   │   │   ├── cuires.rc
│   │   │   ├── cuischem.cpp
│   │   │   ├── cuischem.h
│   │   │   ├── cuishadw.cpp
│   │   │   ├── cuishadw.h
│   │   │   ├── cuistr.cpp
│   │   │   ├── cuistr.h
│   │   │   ├── cuisys.cpp
│   │   │   ├── cuisys.h
│   │   │   ├── cuitb.cpp
│   │   │   ├── cuitb.h
│   │   │   ├── cuitheme.h
│   │   │   ├── cuitip.cpp
│   │   │   ├── cuitip.h
│   │   │   ├── cuiutil.cpp
│   │   │   ├── cuiutil.h
│   │   │   ├── cuiwnd.cpp
│   │   │   ├── cuiwnd.h
│   │   │   ├── delay.cpp
│   │   │   ├── delay.h
│   │   │   ├── makefile
│   │   │   ├── private.h
│   │   │   └── sources
│   │   ├── dummyhkl/
│   │   │   ├── 404/
│   │   │   │   ├── dummyhkl.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── 411/
│   │   │   │   ├── dummyhkl.def
│   │   │   │   ├── hkl0411.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── 412/
│   │   │   │   ├── dummyhkl.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── 804/
│   │   │   │   ├── dummyhkl.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── dummyhkl.cpp
│   │   │   ├── dummyhkl.h
│   │   │   ├── dummyhkl.rc
│   │   │   ├── hkl0404.rcv
│   │   │   ├── hkl0411.rcv
│   │   │   ├── hkl0412.rcv
│   │   │   ├── hkl0804.rcv
│   │   │   ├── imm.cpp
│   │   │   ├── private.h
│   │   │   └── ui.cpp
│   │   ├── embedded/
│   │   │   ├── _aimm1_2_component_description.htm
│   │   │   ├── _ms_candidate_ui_component_description.htm
│   │   │   ├── _soft_keyboard_component_description.htm
│   │   │   ├── _speech_tip_component_description.htm
│   │   │   ├── _text_services_framework_component_description.htm
│   │   │   ├── aimm1.2_layer_{8a47b240-8347-446e-b15e-fc1cc3bdc954}.sld
│   │   │   ├── cuas.sld
│   │   │   ├── makefile
│   │   │   ├── mscandui_{8e9588c4-3229-4d29-9889-37f4abcebe5a}.sld
│   │   │   ├── msctf_{5955786d-a175-416b-bf31-87cff923613b}.sld
│   │   │   ├── softkbd_{ecb9f222-bef7-475d-8861-286426f07b3e}.sld
│   │   │   ├── sources
│   │   │   ├── sptip_{c93cce72-4cd8-4647-a64c-1ef5fe2cb7c1}.sld
│   │   │   └── text_services_framework_{b032e532-e68e-4c4b-93ec-3beddf8e904d}.sld
│   │   ├── inc/
│   │   │   ├── aimmver.h
│   │   │   ├── ats.h
│   │   │   ├── catutil.h
│   │   │   ├── ccstock.h
│   │   │   ├── chkobj.h
│   │   │   ├── ciccs.h
│   │   │   ├── cicmutex.h
│   │   │   ├── cicspres.h
│   │   │   ├── cicutil.h
│   │   │   ├── cleanup.h
│   │   │   ├── cmydc.h
│   │   │   ├── combase.h
│   │   │   ├── computil.h
│   │   │   ├── cregkey.h
│   │   │   ├── cresstr.h
│   │   │   ├── cstring.h
│   │   │   ├── ctffunc.idl
│   │   │   ├── ctflbui.idl
│   │   │   ├── ctfspui.idl
│   │   │   ├── ctfutb.idl
│   │   │   ├── dap.h
│   │   │   ├── dbgid.h
│   │   │   ├── debug.h
│   │   │   ├── dispattr.h
│   │   │   ├── editcb.h
│   │   │   ├── fnprbase.h
│   │   │   ├── fontlink.h
│   │   │   ├── helpers.h
│   │   │   ├── ico.h
│   │   │   ├── iconlib.h
│   │   │   ├── icrtfree.h
│   │   │   ├── immlist.h
│   │   │   ├── immxutil.h
│   │   │   ├── inatlib.h
│   │   │   ├── increase.pl
│   │   │   ├── kes.h
│   │   │   ├── lbmenu.h
│   │   │   ├── lpns.h
│   │   │   ├── makefile
│   │   │   ├── mem.h
│   │   │   ├── mes.h
│   │   │   ├── msctf.idl
│   │   │   ├── msime.h
│   │   │   ├── msutbapi.h
│   │   │   ├── mui.h
│   │   │   ├── nuibase.h
│   │   │   ├── osver.h
│   │   │   ├── pkes.h
│   │   │   ├── proputil.h
│   │   │   ├── ptrary.h
│   │   │   ├── ptrmap.h
│   │   │   ├── regimx.h
│   │   │   ├── regsvr.h
│   │   │   ├── sapi.h
│   │   │   ├── sdo.h
│   │   │   ├── sink.h
│   │   │   ├── slbarid.h
│   │   │   ├── softkbd.idl
│   │   │   ├── sources
│   │   │   ├── spgrmr.h
│   │   │   ├── strary.h
│   │   │   ├── syslbar.h
│   │   │   ├── template.h
│   │   │   ├── tes.h
│   │   │   ├── textstor.idl
│   │   │   ├── tfpriv.h
│   │   │   ├── timsink.h
│   │   │   ├── tlapi.h
│   │   │   ├── tsattrs.h
│   │   │   ├── validate.h
│   │   │   ├── varcomp.h
│   │   │   ├── varstor.h
│   │   │   ├── varutil.h
│   │   │   ├── verdate.pl
│   │   │   └── xstring.h
│   │   ├── inc_priv/
│   │   │   ├── cicmsaa.idl
│   │   │   ├── docwrap.idl
│   │   │   ├── makefile
│   │   │   ├── msaadptr.idl
│   │   │   ├── msctfp.idl
│   │   │   └── sources
│   │   ├── inputdll/
│   │   │   ├── advanced.c
│   │   │   ├── cicutil.c
│   │   │   ├── external.c
│   │   │   ├── external.h
│   │   │   ├── input.c
│   │   │   ├── input.def
│   │   │   ├── input.h
│   │   │   ├── input.ico
│   │   │   ├── input.manifest
│   │   │   ├── input.rc
│   │   │   ├── inputdlg.c
│   │   │   ├── inputdlg.h
│   │   │   ├── inputhlp.h
│   │   │   ├── kbd.ico
│   │   │   ├── makefile
│   │   │   ├── mic.ico
│   │   │   ├── pen.ico
│   │   │   ├── regdlg.c
│   │   │   ├── resource.h
│   │   │   ├── smart.ico
│   │   │   ├── sources
│   │   │   ├── tipitem.ico
│   │   │   ├── util.c
│   │   │   └── util.h
│   │   ├── lib/
│   │   │   ├── ats.cpp
│   │   │   ├── catutil.cpp
│   │   │   ├── cicutil.cpp
│   │   │   ├── cleanup.cpp
│   │   │   ├── combase.cpp
│   │   │   ├── computil.cpp
│   │   │   ├── cstring.cpp
│   │   │   ├── dap.cpp
│   │   │   ├── dispattr.cpp
│   │   │   ├── editcb.cpp
│   │   │   ├── flshare.h
│   │   │   ├── fnprbase.cpp
│   │   │   ├── fontlink.cpp
│   │   │   ├── fontlnkv.cpp
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── ico.cpp
│   │   │   ├── iconlib.cpp
│   │   │   ├── immlist.cpp
│   │   │   ├── immxutil.cpp
│   │   │   ├── init.cpp
│   │   │   ├── kes.cpp
│   │   │   ├── lbmenu.cpp
│   │   │   ├── lpns.cpp
│   │   │   ├── makefile
│   │   │   ├── mes.cpp
│   │   │   ├── nuibase.cpp
│   │   │   ├── pkes.cpp
│   │   │   ├── plex.cpp
│   │   │   ├── private.h
│   │   │   ├── proputil.cpp
│   │   │   ├── ptrary.cpp
│   │   │   ├── regimx.cpp
│   │   │   ├── regsvr.cpp
│   │   │   ├── sdo.cpp
│   │   │   ├── sink.cpp
│   │   │   ├── sources
│   │   │   ├── strary.cpp
│   │   │   ├── syslbar.cpp
│   │   │   ├── tes.cpp
│   │   │   ├── timsink.cpp
│   │   │   └── xstring.cpp
│   │   ├── mscandui/
│   │   │   ├── candacc.cpp
│   │   │   ├── candacc.h
│   │   │   ├── candcomp.cpp
│   │   │   ├── candcomp.h
│   │   │   ├── candext.cpp
│   │   │   ├── candext.h
│   │   │   ├── candfunc.cpp
│   │   │   ├── candfunc.h
│   │   │   ├── candkey.cpp
│   │   │   ├── candkey.h
│   │   │   ├── candmenu.cpp
│   │   │   ├── candmenu.h
│   │   │   ├── candmgr.cpp
│   │   │   ├── candmgr.h
│   │   │   ├── candobj.cpp
│   │   │   ├── candobj.h
│   │   │   ├── candprop.cpp
│   │   │   ├── candprop.h
│   │   │   ├── candui.cpp
│   │   │   ├── candui.h
│   │   │   ├── candutil.cpp
│   │   │   ├── candutil.h
│   │   │   ├── crtfree.cpp
│   │   │   ├── cuicand.cpp
│   │   │   ├── cuicand.h
│   │   │   ├── cuicand2.cpp
│   │   │   ├── cuicand2.h
│   │   │   ├── debug.c
│   │   │   ├── dllmain.cpp
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── iconclos.ico
│   │   │   ├── iconmenu.ico
│   │   │   ├── iconpcof.ico
│   │   │   ├── iconpcon.ico
│   │   │   ├── icontip1.ico
│   │   │   ├── icontip2.ico
│   │   │   ├── ids.h
│   │   │   ├── init.cpp
│   │   │   ├── makefile
│   │   │   ├── mscandui.cfg
│   │   │   ├── mscandui.def
│   │   │   ├── mscandui.idl
│   │   │   ├── mscandui.rc
│   │   │   ├── mscandui.rcv
│   │   │   ├── mscandui.xml
│   │   │   ├── mscanduichs.cfg
│   │   │   ├── mscanduichs.xml
│   │   │   ├── mscanduijp.cfg
│   │   │   ├── mscanduijp.xml
│   │   │   ├── private.h
│   │   │   ├── propdata.cpp
│   │   │   ├── propdata.h
│   │   │   ├── res.h
│   │   │   ├── server.cpp
│   │   │   ├── sharemem.cpp
│   │   │   ├── sharemem.h
│   │   │   ├── sources
│   │   │   ├── sptask.cpp
│   │   │   ├── sptask.h
│   │   │   ├── wcand.cpp
│   │   │   ├── wcand.h
│   │   │   ├── wpopup.cpp
│   │   │   └── wpopup.h
│   │   ├── msctfime/
│   │   │   ├── boolean.h
│   │   │   ├── candpos.cpp
│   │   │   ├── candpos.h
│   │   │   ├── caret.cpp
│   │   │   ├── caret.h
│   │   │   ├── cic.cpp
│   │   │   ├── cic.h
│   │   │   ├── cmpevcb.cpp
│   │   │   ├── cmpevcb.h
│   │   │   ├── compstr.cpp
│   │   │   ├── compstr.h
│   │   │   ├── context.cpp
│   │   │   ├── context.h
│   │   │   ├── crtfree.cpp
│   │   │   ├── ctxtcomp.h
│   │   │   ├── debug.c
│   │   │   ├── defimehd.cpp
│   │   │   ├── delay.cpp
│   │   │   ├── delay.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── editcomp.cpp
│   │   │   ├── editcomp.h
│   │   │   ├── editses.cpp
│   │   │   ├── editses.h
│   │   │   ├── enter.ico
│   │   │   ├── funcprv.cpp
│   │   │   ├── funcprv.h
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── icocb.cpp
│   │   │   ├── icocb.h
│   │   │   ├── imc.cpp
│   │   │   ├── imc.h
│   │   │   ├── init.cpp
│   │   │   ├── korimx.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── misc.cpp
│   │   │   ├── modebias.cpp
│   │   │   ├── modebias.h
│   │   │   ├── mouse.cpp
│   │   │   ├── mouse.h
│   │   │   ├── msctfime.def
│   │   │   ├── msctfime.ico
│   │   │   ├── msctfime.rc
│   │   │   ├── msctfime.rcv
│   │   │   ├── polytext.cpp
│   │   │   ├── polytext.h
│   │   │   ├── private.h
│   │   │   ├── profile.cpp
│   │   │   ├── profile.h
│   │   │   ├── reconv.cpp
│   │   │   ├── reconvcb.cpp
│   │   │   ├── reconvcb.h
│   │   │   ├── reconvps.cpp
│   │   │   ├── reconvps.h
│   │   │   ├── resource.h
│   │   │   ├── setmode.h
│   │   │   ├── sources
│   │   │   ├── tls.cpp
│   │   │   ├── tls.h
│   │   │   ├── tmgrevcb.cpp
│   │   │   ├── tmgrevcb.h
│   │   │   ├── toggle.h
│   │   │   ├── txtevcb.cpp
│   │   │   ├── txtevcb.h
│   │   │   ├── ui.cpp
│   │   │   ├── ui.h
│   │   │   ├── uicomp.cpp
│   │   │   ├── uicomp.h
│   │   │   ├── uiwndhd.cpp
│   │   │   ├── uiwndhd.h
│   │   │   ├── windowsshell.manifest
│   │   │   └── wrapper.cpp
│   │   ├── mslbui/
│   │   │   ├── case.h
│   │   │   ├── cfgmenu.ico
│   │   │   ├── cicpad.ico
│   │   │   ├── crtfree.cpp
│   │   │   ├── cutil.cpp
│   │   │   ├── cutil.h
│   │   │   ├── debug.c
│   │   │   ├── dllmain.cpp
│   │   │   ├── gcomp.cpp
│   │   │   ├── gcomp.h
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── ids.h
│   │   │   ├── makefile
│   │   │   ├── mic.ico
│   │   │   ├── mslbui.cpp
│   │   │   ├── mslbui.def
│   │   │   ├── mslbui.h
│   │   │   ├── mslbui.rc
│   │   │   ├── mslbui.rcv
│   │   │   ├── nui.cpp
│   │   │   ├── nui.h
│   │   │   ├── private.h
│   │   │   ├── sources
│   │   │   └── test.ico
│   │   ├── msuimp/
│   │   │   ├── dllload.cpp
│   │   │   ├── makefile
│   │   │   ├── msctfp.def
│   │   │   ├── msctfp.rc
│   │   │   ├── msctfp.rcv
│   │   │   ├── prxstub.c
│   │   │   └── sources
│   │   ├── msutb/
│   │   │   ├── asynccal.cpp
│   │   │   ├── asynccal.h
│   │   │   ├── balloon.cpp
│   │   │   ├── balloon.h
│   │   │   ├── bandobjs.cpp
│   │   │   ├── caps.bmp
│   │   │   ├── capsv.bmp
│   │   │   ├── catenum.cpp
│   │   │   ├── catenum.h
│   │   │   ├── clsfact.cpp
│   │   │   ├── clsfact.h
│   │   │   ├── crtfree.cpp
│   │   │   ├── ctlbtn.ico
│   │   │   ├── debug.c
│   │   │   ├── delay.cpp
│   │   │   ├── delay.h
│   │   │   ├── deskband.bmp
│   │   │   ├── deskband.cpp
│   │   │   ├── deskband.h
│   │   │   ├── globals.h
│   │   │   ├── guid.h
│   │   │   ├── info.ico
│   │   │   ├── intlmenu.cpp
│   │   │   ├── intlmenu.h
│   │   │   ├── itemlist.cpp
│   │   │   ├── itemlist.h
│   │   │   ├── kana.bmp
│   │   │   ├── kanav.bmp
│   │   │   ├── makefile
│   │   │   ├── maskbmp.cpp
│   │   │   ├── maskbmp.h
│   │   │   ├── msutb.def
│   │   │   ├── msutb.rc
│   │   │   ├── msutb.rcv
│   │   │   ├── nuiinat.cpp
│   │   │   ├── nuiinat.h
│   │   │   ├── private.h
│   │   │   ├── rca63521
│   │   │   ├── resource.h
│   │   │   ├── shellwnd.h
│   │   │   ├── sources
│   │   │   ├── tipbar.cpp
│   │   │   ├── tipbar.h
│   │   │   ├── trayicon.bmp
│   │   │   ├── utbacc.cpp
│   │   │   ├── utbacc.h
│   │   │   ├── utbdlgs.cpp
│   │   │   ├── utbdlgs.h
│   │   │   ├── utbmenu.cpp
│   │   │   ├── utbmenu.h
│   │   │   ├── utbtray.cpp
│   │   │   ├── utbtray.h
│   │   │   └── windowsshell.manifest
│   │   ├── muilib/
│   │   │   ├── makefile
│   │   │   ├── mui.cpp
│   │   │   ├── private.h
│   │   │   └── sources
│   │   ├── prvlib/
│   │   │   ├── debug.c
│   │   │   ├── dllload.cpp
│   │   │   ├── isos.cpp
│   │   │   ├── makefile
│   │   │   ├── msctfp_g.c
│   │   │   ├── private.h
│   │   │   ├── proj.h
│   │   │   ├── sources
│   │   │   ├── thdutil.cpp
│   │   │   ├── thdutil.h
│   │   │   ├── varcomp.cpp
│   │   │   └── varutil.cpp
│   │   ├── sapilayr/
│   │   │   ├── lib/
│   │   │   │   └── i386/
│   │   │   │       └── sapi.lib
│   │   │   ├── adddelete.cpp
│   │   │   ├── adddelete.h
│   │   │   ├── audiooff.ico
│   │   │   ├── audioon.ico
│   │   │   ├── candlist.cpp
│   │   │   ├── candlist.h
│   │   │   ├── capital.cpp
│   │   │   ├── capital.h
│   │   │   ├── cfgmenu.ico
│   │   │   ├── citn.cpp
│   │   │   ├── citn.h
│   │   │   ├── cmd.ico
│   │   │   ├── command.cpp
│   │   │   ├── correct.cpp
│   │   │   ├── correct.h
│   │   │   ├── correctionimx.cpp
│   │   │   ├── correctionimx.h
│   │   │   ├── crtfree.cpp
│   │   │   ├── cutil.cpp
│   │   │   ├── cutil.h
│   │   │   ├── debug.c
│   │   │   ├── delete.ico
│   │   │   ├── dict.ico
│   │   │   ├── dictation.cpp
│   │   │   ├── dictcmd.cfg
│   │   │   ├── dictcmd.xml
│   │   │   ├── dictcmdchs.cfg
│   │   │   ├── dictcmdchs.xml
│   │   │   ├── dictcmdjp.cfg
│   │   │   ├── dictcmdjp.xml
│   │   │   ├── dictctxt.cpp
│   │   │   ├── dictctxt.h
│   │   │   ├── dictoff.ico
│   │   │   ├── dicton.ico
│   │   │   ├── editsess.cpp
│   │   │   ├── editsess.h
│   │   │   ├── fnrecon.cpp
│   │   │   ├── fnrecon.h
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── help.ico
│   │   │   ├── hwxink.h
│   │   │   ├── icpriv.h
│   │   │   ├── ids.h
│   │   │   ├── init.cpp
│   │   │   ├── invoke.ico
│   │   │   ├── invokelarge.ico
│   │   │   ├── keyevent.cpp
│   │   │   ├── keyevent.h
│   │   │   ├── lbarsink.cpp
│   │   │   ├── lbarsink.h
│   │   │   ├── learndoc.cpp
│   │   │   ├── learndoc.h
│   │   │   ├── lmlattic.cpp
│   │   │   ├── lmlattic.h
│   │   │   ├── lmobj.cpp
│   │   │   ├── lmobj.h
│   │   │   ├── makefile
│   │   │   ├── mic.ico
│   │   │   ├── miscfunc.cpp
│   │   │   ├── miscfunc.h
│   │   │   ├── next.ico
│   │   │   ├── nui.cpp
│   │   │   ├── nui.h
│   │   │   ├── num_en.cfg
│   │   │   ├── num_en.xml
│   │   │   ├── playback.cpp
│   │   │   ├── playback.h
│   │   │   ├── previous.ico
│   │   │   ├── private.h
│   │   │   ├── propitem.cpp
│   │   │   ├── propitem.h
│   │   │   ├── proppage.cpp
│   │   │   ├── proppage.h
│   │   │   ├── propstor.cpp
│   │   │   ├── propstor.h
│   │   │   ├── recosleep.cpp
│   │   │   ├── recosleep.h
│   │   │   ├── sapilayr.cpp
│   │   │   ├── sapilayr.def
│   │   │   ├── sapilayr.h
│   │   │   ├── sapilayr.rc
│   │   │   ├── sapilayr.rcv
│   │   │   ├── sapilayr.rgs
│   │   │   ├── selword.cpp
│   │   │   ├── selword.h
│   │   │   ├── server.cpp
│   │   │   ├── shrdcmd.cfg
│   │   │   ├── shrdcmd.xml
│   │   │   ├── shrdcmdchs.cfg
│   │   │   ├── shrdcmdchs.xml
│   │   │   ├── shrdcmdjp.cfg
│   │   │   ├── shrdcmdjp.xml
│   │   │   ├── smplnum.cfg
│   │   │   ├── smplnum.xml
│   │   │   ├── smplnumchs.cfg
│   │   │   ├── smplnumchs.xml
│   │   │   ├── smplnumjp.cfg
│   │   │   ├── smplnumjp.xml
│   │   │   ├── sources
│   │   │   ├── spbtnctrl.cpp
│   │   │   ├── spbtnctrl.h
│   │   │   ├── spell.cfg
│   │   │   ├── spell.xml
│   │   │   ├── spelljp.cfg
│   │   │   ├── spelljp.xml
│   │   │   ├── sptask.cpp
│   │   │   ├── sptip.chm
│   │   │   ├── sptip.manifest
│   │   │   ├── sptiphlp.h
│   │   │   ├── spui.rgs
│   │   │   ├── sysbtn.cpp
│   │   │   ├── sysbtn.h
│   │   │   ├── tablettip.idl
│   │   │   ├── tts.cpp
│   │   │   ├── tts.h
│   │   │   ├── ttspause.ico
│   │   │   ├── ttsplay.ico
│   │   │   └── ttsstop.ico
│   │   ├── sdk/
│   │   │   ├── case/
│   │   │   │   ├── case.cpp
│   │   │   │   ├── case.def
│   │   │   │   ├── case.dsp
│   │   │   │   ├── case.h
│   │   │   │   ├── case.ico
│   │   │   │   ├── case.rc
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── editsess.h
│   │   │   │   ├── editsink.cpp
│   │   │   │   ├── flipdoc.cpp
│   │   │   │   ├── flipsel.cpp
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── hello.cpp
│   │   │   │   ├── keys.cpp
│   │   │   │   ├── langbar.cpp
│   │   │   │   ├── precomp.cpp
│   │   │   │   ├── register.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── snoop.cpp
│   │   │   │   ├── snoop.h
│   │   │   │   └── tmgrsink.cpp
│   │   │   └── mark/
│   │   │       ├── cleanup.cpp
│   │   │       ├── compart.cpp
│   │   │       ├── compose.cpp
│   │   │       ├── dap.cpp
│   │   │       ├── dllmain.cpp
│   │   │       ├── editsess.h
│   │   │       ├── editsink.cpp
│   │   │       ├── globals.cpp
│   │   │       ├── globals.h
│   │   │       ├── keys.cpp
│   │   │       ├── langbar.cpp
│   │   │       ├── mark.cpp
│   │   │       ├── mark.def
│   │   │       ├── mark.dsp
│   │   │       ├── mark.h
│   │   │       ├── mark.ico
│   │   │       ├── mark.rc
│   │   │       ├── precomp.cpp
│   │   │       ├── property.cpp
│   │   │       ├── pstore.cpp
│   │   │       ├── pstore.h
│   │   │       ├── register.cpp
│   │   │       ├── resource.h
│   │   │       ├── server.cpp
│   │   │       └── tmgrsink.cpp
│   │   ├── setup/
│   │   │   ├── cicdrop/
│   │   │   │   ├── bbtpre.inf
│   │   │   │   ├── cicero.inf
│   │   │   │   ├── cicerod.inf
│   │   │   │   ├── indicdll.dll
│   │   │   │   ├── internat.exe
│   │   │   │   ├── msuim.inf
│   │   │   │   └── msuimd.inf
│   │   │   ├── iexpress/
│   │   │   │   ├── bbtpre.sed
│   │   │   │   ├── cicdrop.sed
│   │   │   │   ├── cicdropd.sed
│   │   │   │   ├── kortip.sed
│   │   │   │   ├── uimsamp.sed
│   │   │   │   └── uimsampd.sed
│   │   │   ├── installshield/
│   │   │   │   ├── debug/
│   │   │   │   │   ├── insptipd.ism
│   │   │   │   │   ├── intlctf.msm
│   │   │   │   │   ├── intlctfd.ism
│   │   │   │   │   ├── intsptip.msm
│   │   │   │   │   ├── msctf.msm
│   │   │   │   │   ├── msctfd.ism
│   │   │   │   │   ├── mssptip.msm
│   │   │   │   │   └── mssptipd.ism
│   │   │   │   ├── exports/
│   │   │   │   │   ├── msctf/
│   │   │   │   │   │   ├── _validat.idt
│   │   │   │   │   │   ├── boottime.idt
│   │   │   │   │   │   ├── conv.sed
│   │   │   │   │   │   ├── conv1.sed
│   │   │   │   │   │   ├── convreg.sed
│   │   │   │   │   │   ├── dimm12.idt
│   │   │   │   │   │   ├── dimmwrp.idt
│   │   │   │   │   │   ├── director.idt
│   │   │   │   │   │   ├── mscandui.idt
│   │   │   │   │   │   ├── msuim.idt
│   │   │   │   │   │   ├── msuimp.idt
│   │   │   │   │   │   ├── msuimui.idt
│   │   │   │   │   │   ├── msuimw32.idt
│   │   │   │   │   │   ├── msutb.idt
│   │   │   │   │   │   ├── registry.idt
│   │   │   │   │   │   └── softkbd.idt
│   │   │   │   │   ├── msctfd/
│   │   │   │   │   │   ├── _validat.idt
│   │   │   │   │   │   ├── boottime.idt
│   │   │   │   │   │   ├── conv.sed
│   │   │   │   │   │   ├── conv1.sed
│   │   │   │   │   │   ├── convreg.sed
│   │   │   │   │   │   ├── dimm12.idt
│   │   │   │   │   │   ├── dimmwrp.idt
│   │   │   │   │   │   ├── director.idt
│   │   │   │   │   │   ├── mscandui.idt
│   │   │   │   │   │   ├── msuim.idt
│   │   │   │   │   │   ├── msuimp.idt
│   │   │   │   │   │   ├── msuimui.idt
│   │   │   │   │   │   ├── msuimw32.idt
│   │   │   │   │   │   ├── msutb.idt
│   │   │   │   │   │   ├── registry.idt
│   │   │   │   │   │   └── softkbd.idt
│   │   │   │   │   ├── mssptip/
│   │   │   │   │   │   ├── _validat.idt
│   │   │   │   │   │   ├── conv.sed
│   │   │   │   │   │   ├── convreg.sed
│   │   │   │   │   │   ├── director.idt
│   │   │   │   │   │   ├── registry.idt
│   │   │   │   │   │   └── sapilayr.idt
│   │   │   │   │   ├── mssptipd/
│   │   │   │   │   │   ├── _validat.idt
│   │   │   │   │   │   ├── conv.sed
│   │   │   │   │   │   ├── convreg.sed
│   │   │   │   │   │   ├── director.idt
│   │   │   │   │   │   ├── registry.idt
│   │   │   │   │   │   └── sapilayr.idt
│   │   │   │   │   ├── change.pl
│   │   │   │   │   ├── clean.pl
│   │   │   │   │   ├── comp.sed
│   │   │   │   │   ├── create.bat
│   │   │   │   │   ├── create1.bat
│   │   │   │   │   └── registry.pl
│   │   │   │   ├── locmsi/
│   │   │   │   │   ├── ara/
│   │   │   │   │   │   ├── msi/
│   │   │   │   │   │   │   └── msi/
│   │   │   │   │   │   │       └── msi/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── aractf.msi
│   │   │   │   │   │   └── msi.ism
│   │   │   │   │   ├── chs/
│   │   │   │   │   │   └── msi.ism
│   │   │   │   │   ├── cht/
│   │   │   │   │   │   └── msi.ism
│   │   │   │   │   ├── ger/
│   │   │   │   │   │   └── msi.ism
│   │   │   │   │   ├── heb/
│   │   │   │   │   │   ├── msi/
│   │   │   │   │   │   │   └── msi/
│   │   │   │   │   │   │       └── msi/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── hebctf.msi
│   │   │   │   │   │   └── msi.ism
│   │   │   │   │   ├── jpn/
│   │   │   │   │   │   └── msi.ism
│   │   │   │   │   └── kor/
│   │   │   │   │       └── msi.ism
│   │   │   │   ├── locmsm/
│   │   │   │   │   ├── ara/
│   │   │   │   │   │   ├── intlctf/
│   │   │   │   │   │   │   └── intlctf/
│   │   │   │   │   │   │       └── intlctf/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intlctf.msm
│   │   │   │   │   │   ├── intsptip/
│   │   │   │   │   │   │   └── intsptip/
│   │   │   │   │   │   │       └── intsptip/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intsptip.msm
│   │   │   │   │   │   ├── intlctf.ism
│   │   │   │   │   │   └── intsptip.ism
│   │   │   │   │   ├── chs/
│   │   │   │   │   │   ├── intlctf/
│   │   │   │   │   │   │   └── intlctf/
│   │   │   │   │   │   │       └── intlctf/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intlctf.msm
│   │   │   │   │   │   ├── intsptip/
│   │   │   │   │   │   │   └── intsptip/
│   │   │   │   │   │   │       └── intsptip/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intsptip.msm
│   │   │   │   │   │   ├── intlctf.ism
│   │   │   │   │   │   └── intsptip.ism
│   │   │   │   │   ├── cht/
│   │   │   │   │   │   ├── intlctf/
│   │   │   │   │   │   │   └── intlctf/
│   │   │   │   │   │   │       └── intlctf/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intlctf.msm
│   │   │   │   │   │   ├── intsptip/
│   │   │   │   │   │   │   └── intsptip/
│   │   │   │   │   │   │       └── intsptip/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intsptip.msm
│   │   │   │   │   │   ├── intlctf.ism
│   │   │   │   │   │   └── intsptip.ism
│   │   │   │   │   ├── exports/
│   │   │   │   │   │   ├── _validat.idt
│   │   │   │   │   │   ├── _validat1.idt
│   │   │   │   │   │   ├── depctf.idt
│   │   │   │   │   │   ├── director.idt
│   │   │   │   │   │   ├── director.pl
│   │   │   │   │   │   ├── moddectf.pl
│   │   │   │   │   │   ├── modulede.pl
│   │   │   │   │   │   ├── newdep.idt
│   │   │   │   │   │   ├── newdir.idt
│   │   │   │   │   │   ├── newreg.idt
│   │   │   │   │   │   ├── regctf.idt
│   │   │   │   │   │   ├── regctf.pl
│   │   │   │   │   │   └── registry.pl
│   │   │   │   │   ├── ger/
│   │   │   │   │   │   ├── intlctf/
│   │   │   │   │   │   │   └── intlctf/
│   │   │   │   │   │   │       └── intlctf/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intlctf.msm
│   │   │   │   │   │   ├── intsptip/
│   │   │   │   │   │   │   └── intsptip/
│   │   │   │   │   │   │       └── intsptip/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intsptip.msm
│   │   │   │   │   │   ├── intlctf.ism
│   │   │   │   │   │   └── intsptip.ism
│   │   │   │   │   ├── heb/
│   │   │   │   │   │   ├── intlctf/
│   │   │   │   │   │   │   └── intlctf/
│   │   │   │   │   │   │       └── intlctf/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intlctf.msm
│   │   │   │   │   │   ├── intsptip/
│   │   │   │   │   │   │   └── intsptip/
│   │   │   │   │   │   │       └── intsptip/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intsptip.msm
│   │   │   │   │   │   ├── intlctf.ism
│   │   │   │   │   │   └── intsptip.ism
│   │   │   │   │   ├── jpn/
│   │   │   │   │   │   ├── intlctf/
│   │   │   │   │   │   │   └── intlctf/
│   │   │   │   │   │   │       └── intlctf/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intlctf.msm
│   │   │   │   │   │   ├── intsptip/
│   │   │   │   │   │   │   └── intsptip/
│   │   │   │   │   │   │       └── intsptip/
│   │   │   │   │   │   │           └── diskimages/
│   │   │   │   │   │   │               └── disk1/
│   │   │   │   │   │   │                   └── intsptip.msm
│   │   │   │   │   │   ├── intlctf.ism
│   │   │   │   │   │   └── intsptip.ism
│   │   │   │   │   └── kor/
│   │   │   │   │       ├── intlctf/
│   │   │   │   │       │   └── intlctf/
│   │   │   │   │       │       └── intlctf/
│   │   │   │   │       │           └── diskimages/
│   │   │   │   │       │               └── disk1/
│   │   │   │   │       │                   └── intlctf.msm
│   │   │   │   │       ├── intsptip/
│   │   │   │   │       │   └── intsptip/
│   │   │   │   │       │       └── intsptip/
│   │   │   │   │       │           └── diskimages/
│   │   │   │   │       │               └── disk1/
│   │   │   │   │       │                   └── intsptip.msm
│   │   │   │   │       ├── intlctf.ism
│   │   │   │   │       └── intsptip.ism
│   │   │   │   ├── release/
│   │   │   │   │   ├── intlctf.ism
│   │   │   │   │   ├── intlctf.msm
│   │   │   │   │   ├── intsptip.ism
│   │   │   │   │   ├── intsptip.msm
│   │   │   │   │   ├── msctf.ism
│   │   │   │   │   ├── msctf.msm
│   │   │   │   │   ├── mssptip.ism
│   │   │   │   │   └── mssptip.msm
│   │   │   │   ├── buildallloc.bat
│   │   │   │   ├── buildloc.bat
│   │   │   │   ├── buildmsi.bat
│   │   │   │   ├── cicero.ism
│   │   │   │   ├── copyfiles.bat
│   │   │   │   ├── copymodules.bat
│   │   │   │   ├── copymsi.bat
│   │   │   │   ├── enghelp.bat
│   │   │   │   ├── msi.ism
│   │   │   │   ├── msid.ism
│   │   │   │   ├── msidebug.ism
│   │   │   │   └── msm.doc
│   │   │   ├── kortip/
│   │   │   │   ├── ie_ko.exe
│   │   │   │   ├── korimx.dic
│   │   │   │   ├── korimx.dll
│   │   │   │   └── kortip.inf
│   │   │   ├── mui/
│   │   │   │   ├── ara/
│   │   │   │   │   ├── input.cpl.mui
│   │   │   │   │   ├── input.hlp
│   │   │   │   │   ├── input98.cpl.mui
│   │   │   │   │   ├── langbar.chm
│   │   │   │   │   ├── msctf.dll.mui
│   │   │   │   │   ├── msutb.dll.mui
│   │   │   │   │   ├── softkbd.dll.mui
│   │   │   │   │   └── sptip.dll.mui
│   │   │   │   ├── chs/
│   │   │   │   │   ├── input.cpl.mui
│   │   │   │   │   ├── input.hlp
│   │   │   │   │   ├── input98.cpl.mui
│   │   │   │   │   ├── langbar.chm
│   │   │   │   │   ├── msctf.dll.mui
│   │   │   │   │   ├── msutb.dll.mui
│   │   │   │   │   ├── softkbd.dll.mui
│   │   │   │   │   └── sptip.dll.mui
│   │   │   │   ├── cht/
│   │   │   │   │   ├── input.cpl.mui
│   │   │   │   │   ├── input.hlp
│   │   │   │   │   ├── input98.cpl.mui
│   │   │   │   │   ├── langbar.chm
│   │   │   │   │   ├── msctf.dll.mui
│   │   │   │   │   ├── msutb.dll.mui
│   │   │   │   │   ├── softkbd.dll.mui
│   │   │   │   │   └── sptip.dll.mui
│   │   │   │   ├── eng/
│   │   │   │   │   ├── input.hlp
│   │   │   │   │   └── langbar.chm
│   │   │   │   ├── ger/
│   │   │   │   │   ├── input.cpl.mui
│   │   │   │   │   ├── input.hlp
│   │   │   │   │   ├── input98.cpl.mui
│   │   │   │   │   ├── langbar.chm
│   │   │   │   │   ├── msctf.dll.mui
│   │   │   │   │   ├── msutb.dll.mui
│   │   │   │   │   ├── softkbd.dll.mui
│   │   │   │   │   └── sptip.dll.mui
│   │   │   │   ├── heb/
│   │   │   │   │   ├── input.cpl.mui
│   │   │   │   │   ├── input.hlp
│   │   │   │   │   ├── input98.cpl.mui
│   │   │   │   │   ├── langbar.chm
│   │   │   │   │   ├── msctf.dll.mui
│   │   │   │   │   ├── msutb.dll.mui
│   │   │   │   │   ├── softkbd.dll.mui
│   │   │   │   │   └── sptip.dll.mui
│   │   │   │   ├── jpn/
│   │   │   │   │   ├── input.cpl.mui
│   │   │   │   │   ├── input.hlp
│   │   │   │   │   ├── input98.cpl.mui
│   │   │   │   │   ├── langbar.chm
│   │   │   │   │   ├── msctf.dll.mui
│   │   │   │   │   ├── msutb.dll.mui
│   │   │   │   │   ├── softkbd.dll.mui
│   │   │   │   │   └── sptip.dll.mui
│   │   │   │   ├── kor/
│   │   │   │   │   ├── input.cpl.mui
│   │   │   │   │   ├── input.hlp
│   │   │   │   │   ├── input98.cpl.mui
│   │   │   │   │   ├── langbar.chm
│   │   │   │   │   ├── msctf.dll.mui
│   │   │   │   │   ├── msutb.dll.mui
│   │   │   │   │   ├── softkbd.dll.mui
│   │   │   │   │   └── sptip.dll.mui
│   │   │   │   └── getmui.bat
│   │   │   ├── samples/
│   │   │   │   ├── jpndict.inf
│   │   │   │   ├── jpntoen.inf
│   │   │   │   ├── mlang.dll
│   │   │   │   ├── moreinfo.txt
│   │   │   │   ├── pen.inf
│   │   │   │   ├── readme.exe
│   │   │   │   ├── uimsamp.inf
│   │   │   │   └── uimsampd.inf
│   │   │   ├── src/
│   │   │   │   ├── advpack.dll
│   │   │   │   ├── cicerod.inf
│   │   │   │   ├── moreinfo.txt
│   │   │   │   ├── netdict.sym
│   │   │   │   ├── netdictv.exe
│   │   │   │   ├── w95inf16.dll
│   │   │   │   └── w95inf32.dll
│   │   │   ├── srcd/
│   │   │   │   ├── advpack.dll
│   │   │   │   ├── cicerod.inf
│   │   │   │   ├── moreinfo.txt
│   │   │   │   ├── w95inf16.dll
│   │   │   │   └── w95inf32.dll
│   │   │   ├── build.bat
│   │   │   ├── cdrop.bat
│   │   │   ├── cdropd.bat
│   │   │   ├── cicero.inf
│   │   │   ├── cicero.txt
│   │   │   ├── copyexe.bat
│   │   │   ├── moreinfo.txt
│   │   │   ├── resetpdb.bat
│   │   │   └── resetpdbd.bat
│   │   ├── softkbd/
│   │   │   ├── data/
│   │   │   │   ├── kbdschema.xml
│   │   │   │   ├── stdeuro102.skd
│   │   │   │   ├── stdeuro102.xml
│   │   │   │   ├── stdjpn106.skd
│   │   │   │   ├── stdjpn106.xml
│   │   │   │   ├── stdus101.skd
│   │   │   │   ├── stdus101.xml
│   │   │   │   ├── symlayout.skd
│   │   │   │   └── symlayout.xml
│   │   │   ├── res/
│   │   │   │   ├── alt.bmp
│   │   │   │   ├── altgr.bmp
│   │   │   │   ├── apps.bmp
│   │   │   │   ├── back.bmp
│   │   │   │   ├── capital.bmp
│   │   │   │   ├── close.bmp
│   │   │   │   ├── control.bmp
│   │   │   │   ├── convert.bmp
│   │   │   │   ├── delete.bmp
│   │   │   │   ├── down.bmp
│   │   │   │   ├── esc.bmp
│   │   │   │   ├── fullhalf.bmp
│   │   │   │   ├── jpnback.bmp
│   │   │   │   ├── jpncap.bmp
│   │   │   │   ├── jpnreturn.bmp
│   │   │   │   ├── kana.bmp
│   │   │   │   ├── left.bmp
│   │   │   │   ├── nonconvert.bmp
│   │   │   │   ├── return.bmp
│   │   │   │   ├── right.bmp
│   │   │   │   ├── shift.bmp
│   │   │   │   ├── skbdclose.ico
│   │   │   │   ├── skbdopen.ico
│   │   │   │   ├── skbdstd.ico
│   │   │   │   ├── skbdsym.ico
│   │   │   │   ├── softkbd.bmp
│   │   │   │   ├── softkbdc.rgs
│   │   │   │   ├── softkbdimx.rgs
│   │   │   │   ├── softkbdreg.rgs
│   │   │   │   ├── tab.bmp
│   │   │   │   ├── up.bmp
│   │   │   │   └── winlogo.bmp
│   │   │   ├── debug.c
│   │   │   ├── fnsoftkbd.cpp
│   │   │   ├── fnsoftkbd.h
│   │   │   ├── funcprv.cpp
│   │   │   ├── funcprv.h
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── icrtfree.h
│   │   │   ├── init.cpp
│   │   │   ├── makefile
│   │   │   ├── maskbmp.h
│   │   │   ├── nui.cpp
│   │   │   ├── nui.h
│   │   │   ├── private.h
│   │   │   ├── resource.h
│   │   │   ├── softkbd.cpp
│   │   │   ├── softkbd.def
│   │   │   ├── softkbd.rc
│   │   │   ├── softkbd.rcv
│   │   │   ├── softkbdc.cpp
│   │   │   ├── softkbdc.h
│   │   │   ├── softkbdes.cpp
│   │   │   ├── softkbdes.h
│   │   │   ├── softkbdimx.cpp
│   │   │   ├── softkbdimx.h
│   │   │   ├── softkbdui.cpp
│   │   │   ├── softkbdui.h
│   │   │   └── sources
│   │   ├── spgrmr/
│   │   │   ├── delete.ico
│   │   │   ├── dictcmd.cfg
│   │   │   ├── dictcmdchs.cfg
│   │   │   ├── dictcmdjp.cfg
│   │   │   ├── makefile
│   │   │   ├── shrdcmd.cfg
│   │   │   ├── shrdcmdchs.cfg
│   │   │   ├── shrdcmdjp.cfg
│   │   │   ├── smplnum.cfg
│   │   │   ├── smplnumchs.cfg
│   │   │   ├── smplnumjp.cfg
│   │   │   ├── sources
│   │   │   ├── spell.cfg
│   │   │   ├── spelljp.cfg
│   │   │   ├── spgrmr.def
│   │   │   ├── spgrmr.rc
│   │   │   └── spgrmr.rcv
│   │   ├── tipupd/
│   │   │   ├── makefile
│   │   │   ├── private.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── tipdlg.cpp
│   │   │   ├── tipdlg.h
│   │   │   ├── tipupd.cpp
│   │   │   ├── tipupd.h
│   │   │   ├── tipupd.rc
│   │   │   └── tipupd.rcv
│   │   ├── uim/
│   │   │   ├── acp2anch.cpp
│   │   │   ├── acp2anch.h
│   │   │   ├── anchor.cpp
│   │   │   ├── anchor.h
│   │   │   ├── anchoref.cpp
│   │   │   ├── anchoref.h
│   │   │   ├── api.cpp
│   │   │   ├── assembly.cpp
│   │   │   ├── assembly.h
│   │   │   ├── attr.cpp
│   │   │   ├── attr.h
│   │   │   ├── catmgr.cpp
│   │   │   ├── catmgr.h
│   │   │   ├── catmgr.rgs
│   │   │   ├── compart.cpp
│   │   │   ├── compart.h
│   │   │   ├── compose.cpp
│   │   │   ├── compose.h
│   │   │   ├── crtfree.cpp
│   │   │   ├── ctlbtn.ico
│   │   │   ├── dam.cpp
│   │   │   ├── dam.h
│   │   │   ├── dam.rgs
│   │   │   ├── debug.c
│   │   │   ├── default.cpp
│   │   │   ├── delay.cpp
│   │   │   ├── delay.h
│   │   │   ├── dictoff.ico
│   │   │   ├── dicton.ico
│   │   │   ├── dim.cpp
│   │   │   ├── dim.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── editrec.cpp
│   │   │   ├── editrec.h
│   │   │   ├── emptyic.cpp
│   │   │   ├── emptyic.h
│   │   │   ├── enumdim.h
│   │   │   ├── enumfnpr.cpp
│   │   │   ├── enumfnpr.h
│   │   │   ├── enumguid.cpp
│   │   │   ├── enumguid.h
│   │   │   ├── enumic.cpp
│   │   │   ├── enumic.h
│   │   │   ├── enumprop.cpp
│   │   │   ├── enumprop.h
│   │   │   ├── enumss.cpp
│   │   │   ├── enumss.h
│   │   │   ├── epval.cpp
│   │   │   ├── epval.h
│   │   │   ├── erfa.cpp
│   │   │   ├── erfa.h
│   │   │   ├── fnrecon.cpp
│   │   │   ├── fnrecon.h
│   │   │   ├── focusnfy.cpp
│   │   │   ├── funcprv.cpp
│   │   │   ├── funcprv.h
│   │   │   ├── gcompart.cpp
│   │   │   ├── gcompart.h
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── help.ico
│   │   │   ├── hotkey.cpp
│   │   │   ├── hotkey.h
│   │   │   ├── ic.cpp
│   │   │   ├── ic.h
│   │   │   ├── icclean.cpp
│   │   │   ├── ics.cpp
│   │   │   ├── imeclose.ico
│   │   │   ├── imecls.cpp
│   │   │   ├── imecls.h
│   │   │   ├── imedisab.ico
│   │   │   ├── imee_f.ico
│   │   │   ├── imee_h.ico
│   │   │   ├── imeh_f.ico
│   │   │   ├── imeh_h.ico
│   │   │   ├── imelist.cpp
│   │   │   ├── imelist.h
│   │   │   ├── imemenu.cpp
│   │   │   ├── imemenu.h
│   │   │   ├── imeopen.ico
│   │   │   ├── immx.def
│   │   │   ├── immx.rc
│   │   │   ├── immx.rcv
│   │   │   ├── init.cpp
│   │   │   ├── input.ico
│   │   │   ├── internat.cpp
│   │   │   ├── internat.h
│   │   │   ├── ithdmshl.cpp
│   │   │   ├── ithdmshl.h
│   │   │   ├── kanacaps.bmp
│   │   │   ├── kbd.ico
│   │   │   ├── ksmgr.cpp
│   │   │   ├── langbar.chm
│   │   │   ├── lbaddin.cpp
│   │   │   ├── lbaddin.h
│   │   │   ├── lqueue.cpp
│   │   │   ├── makefile
│   │   │   ├── marshal.cpp
│   │   │   ├── marshal.h
│   │   │   ├── memcache.cpp
│   │   │   ├── memcache.h
│   │   │   ├── mic.ico
│   │   │   ├── mproxy.cpp
│   │   │   ├── mproxy.h
│   │   │   ├── msaa.cpp
│   │   │   ├── msaa.h
│   │   │   ├── msaactl.rgs
│   │   │   ├── msctf.chm
│   │   │   ├── msgpump.cpp
│   │   │   ├── mstub.cpp
│   │   │   ├── mstub.h
│   │   │   ├── normal.cpp
│   │   │   ├── normal.h
│   │   │   ├── nuictrl.cpp
│   │   │   ├── nuictrl.h
│   │   │   ├── nuihkl.cpp
│   │   │   ├── nuihkl.h
│   │   │   ├── nuimgr.cpp
│   │   │   ├── nuimgr.h
│   │   │   ├── nuimgr.rgs
│   │   │   ├── pen.ico
│   │   │   ├── perfct.cpp
│   │   │   ├── perfct.h
│   │   │   ├── private.h
│   │   │   ├── profiles.cpp
│   │   │   ├── profiles.h
│   │   │   ├── profiles.rgs
│   │   │   ├── prop.cpp
│   │   │   ├── prop.h
│   │   │   ├── propstru.h
│   │   │   ├── ptrack.cpp
│   │   │   ├── range.cpp
│   │   │   ├── range.h
│   │   │   ├── rangebk.cpp
│   │   │   ├── rangebk.h
│   │   │   ├── reconv.ico
│   │   │   ├── resource.h
│   │   │   ├── rmcoll.cpp
│   │   │   ├── rngsink.cpp
│   │   │   ├── rngsink.h
│   │   │   ├── rprange.cpp
│   │   │   ├── rprop.cpp
│   │   │   ├── rprop.h
│   │   │   ├── saa.cpp
│   │   │   ├── saa.h
│   │   │   ├── server.cpp
│   │   │   ├── smblock.cpp
│   │   │   ├── smblock.h
│   │   │   ├── sources
│   │   │   ├── spans.cpp
│   │   │   ├── spans.h
│   │   │   ├── sunka.cpp
│   │   │   ├── sunka.h
│   │   │   ├── systhrd.h
│   │   │   ├── tfprop.h
│   │   │   ├── tim.cpp
│   │   │   ├── tim.h
│   │   │   ├── tim.rgs
│   │   │   ├── timlist.cpp
│   │   │   ├── timlist.h
│   │   │   ├── tom.cpp
│   │   │   ├── transmit.cpp
│   │   │   ├── transmit.h
│   │   │   ├── tsdo.cpp
│   │   │   ├── tsdo.h
│   │   │   ├── tsi.cpp
│   │   │   ├── tsi.h
│   │   │   ├── txtcache.cpp
│   │   │   ├── txtcache.h
│   │   │   ├── utb.cpp
│   │   │   ├── utb.h
│   │   │   ├── utb.rgs
│   │   │   ├── view.cpp
│   │   │   └── view.h
│   │   ├── uuid/
│   │   │   ├── cicclsid.c
│   │   │   ├── ctffunc_g.c
│   │   │   ├── ctfspui_g.c
│   │   │   ├── makefile
│   │   │   ├── msctf_g.c
│   │   │   └── sources
│   │   ├── base.txt
│   │   ├── common.inc
│   │   ├── delall.bat
│   │   ├── dirs
│   │   ├── dobbt.bat
│   │   ├── dobld.bat
│   │   ├── dobuild.bat
│   │   ├── dobuild2.bat
│   │   ├── dobuildc.bat
│   │   ├── dodailybuild.pl
│   │   ├── doia64build.bat
│   │   ├── dosync.bat
│   │   ├── dumpall.bat
│   │   ├── killctfmon.reg
│   │   ├── killfile.txt
│   │   ├── laststep.bat
│   │   ├── nonbbtcp.bat
│   │   ├── postbbt.bat
│   │   ├── projsched.xls
│   │   ├── qdump.bat
│   │   ├── qdumpbbt.bat
│   │   ├── snapit.bat
│   │   └── uninstall.cmd
│   ├── directui/
│   │   ├── new/
│   │   │   ├── dll/
│   │   │   │   ├── directui.cpp
│   │   │   │   ├── directui.def
│   │   │   │   ├── directui.rc
│   │   │   │   ├── directui.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   ├── properties/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── value.cpp
│   │   │   │   └── value.h
│   │   │   ├── test/
│   │   │   │   ├── testvalues/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── testvalues.cpp
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── old/
│   │   │   ├── engine/
│   │   │   │   ├── base/
│   │   │   │   │   ├── alloc.cpp
│   │   │   │   │   ├── alloc.h
│   │   │   │   │   ├── base.h
│   │   │   │   │   ├── btreelookup.h
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── dynamicarray.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── sballoc.cpp
│   │   │   │   │   ├── sballoc.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── valuemap.h
│   │   │   │   ├── core/
│   │   │   │   │   ├── core.h
│   │   │   │   │   ├── element.cpp
│   │   │   │   │   ├── element.h
│   │   │   │   │   ├── element.inl
│   │   │   │   │   ├── hierarchy.cpp
│   │   │   │   │   ├── layout.cpp
│   │   │   │   │   ├── layout.h
│   │   │   │   │   ├── layout.inl
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── process.cpp
│   │   │   │   │   ├── process.h
│   │   │   │   │   ├── property.cpp
│   │   │   │   │   ├── property.h
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── register.cpp
│   │   │   │   │   ├── register.h
│   │   │   │   │   ├── register.inl
│   │   │   │   │   ├── render.cpp
│   │   │   │   │   ├── root.cpp
│   │   │   │   │   ├── root.h
│   │   │   │   │   ├── root.inl
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── thread.cpp
│   │   │   │   │   ├── thread.h
│   │   │   │   │   ├── thread.inl
│   │   │   │   │   ├── value.cpp
│   │   │   │   │   ├── value.h
│   │   │   │   │   └── value.inl
│   │   │   │   ├── dll/
│   │   │   │   │   ├── directui.cpp
│   │   │   │   │   ├── directui.def
│   │   │   │   │   ├── directui.rc
│   │   │   │   │   ├── directui.rcv
│   │   │   │   │   ├── dll.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── test.cpp
│   │   │   │   ├── inc/
│   │   │   │   │   ├── commonstdafx.h
│   │   │   │   │   ├── duibasep.h
│   │   │   │   │   ├── duicorep.h
│   │   │   │   │   ├── duilayoutp.h
│   │   │   │   │   ├── duiobjectapip.h
│   │   │   │   │   └── duiwinapip.h
│   │   │   │   ├── layout/
│   │   │   │   │   ├── borderlayout.cpp
│   │   │   │   │   ├── borderlayout.h
│   │   │   │   │   ├── gridlayout.cpp
│   │   │   │   │   ├── gridlayout.h
│   │   │   │   │   ├── layout.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── objectapi/
│   │   │   │   │   ├── directui.gh
│   │   │   │   │   ├── directui.gidl
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── objectapi.h
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── winapi/
│   │   │   │   │   ├── apistubs.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── winapi.h
│   │   │   │   ├── dirs
│   │   │   │   └── sources.inc
│   │   │   ├── inc/
│   │   │   │   ├── directui.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── suite/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── suite.cpp
│   │   │   │   │   └── suite.h
│   │   │   │   ├── dirs
│   │   │   │   └── sources.inc
│   │   │   ├── dirs
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   └── dirs
│   ├── duser/
│   │   ├── all/
│   │   │   └── all.dsp
│   │   ├── bridgecp/
│   │   │   ├── api.gml
│   │   │   ├── bridgecp.cpp
│   │   │   ├── bridgecp.h
│   │   │   ├── factory.cpp
│   │   │   ├── factory.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── directui/
│   │   │   ├── docs/
│   │   │   │   └── readme.txt
│   │   │   ├── engine/
│   │   │   │   ├── base/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gdi/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── alloc.cpp
│   │   │   │   │   ├── alloc.w
│   │   │   │   │   ├── base.dsp
│   │   │   │   │   ├── base.h
│   │   │   │   │   ├── btreelookup.w
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dynamicarray.w
│   │   │   │   │   ├── error.cpp
│   │   │   │   │   ├── error.w
│   │   │   │   │   ├── fontcache.cpp
│   │   │   │   │   ├── fontcache.w
│   │   │   │   │   ├── linkedlist.cpp
│   │   │   │   │   ├── linkedlist.h
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── sballoc.cpp
│   │   │   │   │   ├── sballoc.w
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── stdafxbase.cpp
│   │   │   │   │   ├── surface.w
│   │   │   │   │   ├── uidgen.w
│   │   │   │   │   └── valuemap.w
│   │   │   │   ├── control/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gdi/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── behavior.cpp
│   │   │   │   │   ├── behavior.h
│   │   │   │   │   ├── button.cpp
│   │   │   │   │   ├── button.w
│   │   │   │   │   ├── combobox.cpp
│   │   │   │   │   ├── combobox.w
│   │   │   │   │   ├── control.dsp
│   │   │   │   │   ├── control.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── edit.cpp
│   │   │   │   │   ├── edit.w
│   │   │   │   │   ├── hwndhost.cpp
│   │   │   │   │   ├── hwndhost.w
│   │   │   │   │   ├── native.cpp
│   │   │   │   │   ├── native.w
│   │   │   │   │   ├── progress.cpp
│   │   │   │   │   ├── progress.w
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── refpointelement.cpp
│   │   │   │   │   ├── refpointelement.w
│   │   │   │   │   ├── repeatbutton.cpp
│   │   │   │   │   ├── repeatbutton.w
│   │   │   │   │   ├── scrollbar.cpp
│   │   │   │   │   ├── scrollbar.w
│   │   │   │   │   ├── scrollviewer.cpp
│   │   │   │   │   ├── scrollviewer.w
│   │   │   │   │   ├── selector.cpp
│   │   │   │   │   ├── selector.w
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── stdafxcontrol.cpp
│   │   │   │   │   ├── thumb.cpp
│   │   │   │   │   ├── thumb.w
│   │   │   │   │   ├── viewer.cpp
│   │   │   │   │   └── viewer.w
│   │   │   │   ├── core/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gdi/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── accessibility.cpp
│   │   │   │   │   ├── accessibility.w
│   │   │   │   │   ├── core.dsp
│   │   │   │   │   ├── core.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── element.cpp
│   │   │   │   │   ├── element.w
│   │   │   │   │   ├── event.w
│   │   │   │   │   ├── expression.cpp
│   │   │   │   │   ├── expression.w
│   │   │   │   │   ├── host.cpp
│   │   │   │   │   ├── host.w
│   │   │   │   │   ├── layout.cpp
│   │   │   │   │   ├── layout.w
│   │   │   │   │   ├── navigation.cpp
│   │   │   │   │   ├── navigation.w
│   │   │   │   │   ├── property.cpp
│   │   │   │   │   ├── proxy.cpp
│   │   │   │   │   ├── proxy.w
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── render.cpp
│   │   │   │   │   ├── sheet.cpp
│   │   │   │   │   ├── sheet.w
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── stdafxcore.cpp
│   │   │   │   │   ├── thread.cpp
│   │   │   │   │   ├── thread.w
│   │   │   │   │   ├── value.cpp
│   │   │   │   │   └── value.w
│   │   │   │   ├── directuilib/
│   │   │   │   │   ├── gdi/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── directuilib.dsp
│   │   │   │   │   └── dirs
│   │   │   │   ├── layout/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gdi/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── borderlayout.cpp
│   │   │   │   │   ├── borderlayout.w
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── filllayout.cpp
│   │   │   │   │   ├── filllayout.w
│   │   │   │   │   ├── flowlayout.cpp
│   │   │   │   │   ├── flowlayout.w
│   │   │   │   │   ├── gridlayout.cpp
│   │   │   │   │   ├── gridlayout.w
│   │   │   │   │   ├── layout.dsp
│   │   │   │   │   ├── layout.h
│   │   │   │   │   ├── ninegridlayout.cpp
│   │   │   │   │   ├── ninegridlayout.w
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── rowlayout.cpp
│   │   │   │   │   ├── rowlayout.w
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── stdafxlayout.cpp
│   │   │   │   │   ├── verticalflowlayout.cpp
│   │   │   │   │   └── verticalflowlayout.w
│   │   │   │   ├── parser/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── parse.cpp.h
│   │   │   │   │   ├── parse.y
│   │   │   │   │   ├── parser.cpp
│   │   │   │   │   ├── parser.dsp
│   │   │   │   │   ├── parser.h
│   │   │   │   │   ├── parserobj.w
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── query.cpp
│   │   │   │   │   ├── scan.cpp
│   │   │   │   │   ├── scan.l
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── stdafxparser.cpp
│   │   │   │   ├── util/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gdi/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── convert.cpp
│   │   │   │   │   ├── convert.w
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── emfload.cpp
│   │   │   │   │   ├── emfload.w
│   │   │   │   │   ├── gadget.cpp
│   │   │   │   │   ├── gadget.w
│   │   │   │   │   ├── ninegrid.cpp
│   │   │   │   │   ├── ninegrid.w
│   │   │   │   │   ├── published.h
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── stdafxutil.cpp
│   │   │   │   │   ├── util.dsp
│   │   │   │   │   └── util.h
│   │   │   │   ├── dirs
│   │   │   │   └── sources.inc
│   │   │   ├── inc/
│   │   │   │   ├── public/
│   │   │   │   │   ├── directui.h
│   │   │   │   │   ├── directuipp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── commonstdafx.h
│   │   │   │   ├── directuip.h
│   │   │   │   ├── dirs
│   │   │   │   ├── duibasep.h
│   │   │   │   ├── duicontrolp.h
│   │   │   │   ├── duicorep.h
│   │   │   │   ├── duilayoutp.h
│   │   │   │   ├── duiparserp.h
│   │   │   │   └── duiutilp.h
│   │   │   ├── test/
│   │   │   │   ├── app/
│   │   │   │   │   ├── arp/
│   │   │   │   │   │   ├── res/
│   │   │   │   │   │   │   ├── addressbackground.bmp
│   │   │   │   │   │   │   ├── arp.ico
│   │   │   │   │   │   │   ├── arp0.bmp
│   │   │   │   │   │   │   ├── arp1.bmp
│   │   │   │   │   │   │   ├── arp2.bmp
│   │   │   │   │   │   │   ├── arp3.bmp
│   │   │   │   │   │   │   ├── arp4.bmp
│   │   │   │   │   │   │   ├── arpx.bmp
│   │   │   │   │   │   │   └── progress.bmp
│   │   │   │   │   │   ├── arp.cpp
│   │   │   │   │   │   ├── arp.h
│   │   │   │   │   │   ├── arp.rc
│   │   │   │   │   │   ├── arp.rcv
│   │   │   │   │   │   ├── arp.ui
│   │   │   │   │   │   ├── arpstylestd.ui
│   │   │   │   │   │   ├── arpstyletheme.ui
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── shappmgrp.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── duipad/
│   │   │   │   │   │   ├── samples/
│   │   │   │   │   │   │   ├── focusablecontainer.ui
│   │   │   │   │   │   │   ├── layouts.ui
│   │   │   │   │   │   │   └── rtl.ui
│   │   │   │   │   │   ├── duipad.cpp
│   │   │   │   │   │   ├── duipad.rc
│   │   │   │   │   │   ├── duipad.ui
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sample.ui
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── hello/
│   │   │   │   │   │   ├── hello.cpp
│   │   │   │   │   │   ├── hello.rc
│   │   │   │   │   │   ├── hello.ui
│   │   │   │   │   │   ├── hwndcontainer.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── logonui/
│   │   │   │   │   │   ├── chess.bmp
│   │   │   │   │   │   ├── clouds.bmp
│   │   │   │   │   │   ├── duck.bmp
│   │   │   │   │   │   ├── editframe.bmp
│   │   │   │   │   │   ├── flag.bmp
│   │   │   │   │   │   ├── flower.bmp
│   │   │   │   │   │   ├── go.bmp
│   │   │   │   │   │   ├── gokf.bmp
│   │   │   │   │   │   ├── horses.bmp
│   │   │   │   │   │   ├── info.bmp
│   │   │   │   │   │   ├── infokf.bmp
│   │   │   │   │   │   ├── logon.cpp
│   │   │   │   │   │   ├── logon.h
│   │   │   │   │   │   ├── logon.rc
│   │   │   │   │   │   ├── logon.rcv
│   │   │   │   │   │   ├── logon.ui
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── power.bmp
│   │   │   │   │   │   ├── priv.h
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sblinedownv.bmp
│   │   │   │   │   │   ├── sblineupv.bmp
│   │   │   │   │   │   ├── sbthumbv.bmp
│   │   │   │   │   │   ├── selection.bmp
│   │   │   │   │   │   ├── shuttle.bmp
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── undock.bmp
│   │   │   │   │   │   └── userframe.bmp
│   │   │   │   │   ├── start/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── spapp0.ico
│   │   │   │   │   │   ├── spapp1.ico
│   │   │   │   │   │   ├── spapp2.ico
│   │   │   │   │   │   ├── spapp3.ico
│   │   │   │   │   │   ├── spbrand.ico
│   │   │   │   │   │   ├── spdesktopfiles.ico
│   │   │   │   │   │   ├── spemail.ico
│   │   │   │   │   │   ├── spinternet.ico
│   │   │   │   │   │   ├── splogo.ico
│   │   │   │   │   │   ├── spmycomputer.ico
│   │   │   │   │   │   ├── spmydocuments.ico
│   │   │   │   │   │   ├── spmymusic.ico
│   │   │   │   │   │   ├── spmypictures.ico
│   │   │   │   │   │   ├── sppicture.bmp
│   │   │   │   │   │   ├── spportrait.bmp
│   │   │   │   │   │   ├── sprecycle.ico
│   │   │   │   │   │   ├── spsearch.ico
│   │   │   │   │   │   ├── start.cpp
│   │   │   │   │   │   ├── start.h
│   │   │   │   │   │   ├── start.ppt
│   │   │   │   │   │   ├── start.rc
│   │   │   │   │   │   ├── start.rcv
│   │   │   │   │   │   ├── start.ui
│   │   │   │   │   │   ├── start.wmf
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── webvw/
│   │   │   │   │   │   ├── computer.ico
│   │   │   │   │   │   ├── copy.ico
│   │   │   │   │   │   ├── delete.ico
│   │   │   │   │   │   ├── desktop.ico
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── downhot.bmp
│   │   │   │   │   │   ├── downhotmain.bmp
│   │   │   │   │   │   ├── downmain.bmp
│   │   │   │   │   │   ├── folder.ico
│   │   │   │   │   │   ├── headermain.bmp
│   │   │   │   │   │   ├── headersection.bmp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── move.ico
│   │   │   │   │   │   ├── music.bmp
│   │   │   │   │   │   ├── musicwm.bmp
│   │   │   │   │   │   ├── network.ico
│   │   │   │   │   │   ├── play.ico
│   │   │   │   │   │   ├── preview.bmp
│   │   │   │   │   │   ├── priv.h
│   │   │   │   │   │   ├── publish.ico
│   │   │   │   │   │   ├── rename.ico
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sbgripper.bmp
│   │   │   │   │   │   ├── sblinedownv.bmp
│   │   │   │   │   │   ├── sblineupv.bmp
│   │   │   │   │   │   ├── sbthumbv.bmp
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── up.bmp
│   │   │   │   │   │   ├── uphot.bmp
│   │   │   │   │   │   ├── uphotmain.bmp
│   │   │   │   │   │   ├── upmain.bmp
│   │   │   │   │   │   ├── webvw.cpp
│   │   │   │   │   │   ├── webvw.h
│   │   │   │   │   │   ├── webvw.rc
│   │   │   │   │   │   ├── webvw.rcv
│   │   │   │   │   │   ├── webvw.ui
│   │   │   │   │   │   └── world.ico
│   │   │   │   │   └── dirs
│   │   │   │   ├── suite/
│   │   │   │   │   ├── ui/
│   │   │   │   │   │   ├── activitycenter.ui
│   │   │   │   │   │   ├── border.ui
│   │   │   │   │   │   ├── bugbench.bmp
│   │   │   │   │   │   ├── buttons.ui
│   │   │   │   │   │   ├── circles.bmp
│   │   │   │   │   │   ├── flow.ui
│   │   │   │   │   │   ├── nestedgrid.ui
│   │   │   │   │   │   ├── scrollbars.ui
│   │   │   │   │   │   ├── simple.ui
│   │   │   │   │   │   └── vflow.ui
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── suite.cpp
│   │   │   │   │   └── suite.dsp
│   │   │   │   ├── dirs
│   │   │   │   └── sources.inc
│   │   │   ├── directui.dsw
│   │   │   ├── dirs
│   │   │   └── placefil.txt
│   │   ├── docs/
│   │   │   └── api/
│   │   │       ├── addgadgetmessagehandler.htm
│   │   │       ├── api.css
│   │   │       ├── core.htm
│   │   │       ├── creategadget.htm
│   │   │       ├── deletehandle.htm
│   │   │       ├── findgadgetfrompoint.htm
│   │   │       ├── getgadget.htm
│   │   │       ├── getgadgetfocus.htm
│   │   │       ├── getgadgetrect.htm
│   │   │       ├── getgadgetrotation.htm
│   │   │       ├── getgadgetscale.htm
│   │   │       ├── getgadgetsize.htm
│   │   │       ├── getgadgetstyle.htm
│   │   │       ├── gm_changestate.htm
│   │   │       ├── initgadgetcomponent.htm
│   │   │       ├── invalidategadget.htm
│   │   │       ├── motion.htm
│   │   │       ├── registergadgetmessage.htm
│   │   │       ├── registergadgetmessagestring.htm
│   │   │       ├── removegadgetmessagehandler.htm
│   │   │       ├── sendgadgetmessage.htm
│   │   │       ├── service.htm
│   │   │       ├── setgadgetfill.htm
│   │   │       ├── setgadgetfocus.htm
│   │   │       ├── setgadgetorder.htm
│   │   │       ├── setgadgetparent.htm
│   │   │       ├── setgadgetrect.htm
│   │   │       ├── setgadgetrotation.htm
│   │   │       ├── setgadgetscale.htm
│   │   │       ├── setgadgetstyle.htm
│   │   │       ├── uninitgadgetcomponent.htm
│   │   │       ├── unregistergadgetmessage.htm
│   │   │       ├── unregistergadgetmessagestring.htm
│   │   │       └── util.htm
│   │   ├── duexts/
│   │   │   ├── duexts.cpp
│   │   │   ├── duexts.dsp
│   │   │   ├── duexts.h
│   │   │   ├── duexts.rc
│   │   │   ├── exts.h
│   │   │   ├── genuedef.c
│   │   │   ├── kdexts.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── stdext64.cpp
│   │   │   └── stdext64.h
│   │   ├── engine/
│   │   │   ├── autoutil/
│   │   │   │   ├── assertdlg.cpp
│   │   │   │   ├── assertdlg.h
│   │   │   │   ├── autoutil.cpp
│   │   │   │   ├── autoutil.dsp
│   │   │   │   ├── autoutil.h
│   │   │   │   ├── autoutil.rc
│   │   │   │   ├── debugcore.cpp
│   │   │   │   ├── debugcore.h
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── base/
│   │   │   │   ├── allocpool.cpp
│   │   │   │   ├── allocpool.h
│   │   │   │   ├── allocpool.inl
│   │   │   │   ├── array.cpp
│   │   │   │   ├── array.h
│   │   │   │   ├── array.inl
│   │   │   │   ├── base.dsp
│   │   │   │   ├── base.h
│   │   │   │   ├── baseobject.cpp
│   │   │   │   ├── baseobject.h
│   │   │   │   ├── baseobject.inl
│   │   │   │   ├── bithelp.h
│   │   │   │   ├── gfxhelp.cpp
│   │   │   │   ├── gfxhelp.h
│   │   │   │   ├── list.cpp
│   │   │   │   ├── list.h
│   │   │   │   ├── list.inl
│   │   │   │   ├── locks.cpp
│   │   │   │   ├── locks.h
│   │   │   │   ├── locks.inl
│   │   │   │   ├── makefile
│   │   │   │   ├── matrix.cpp
│   │   │   │   ├── matrix.h
│   │   │   │   ├── matrix.inl
│   │   │   │   ├── public.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── rect.h
│   │   │   │   ├── rect.inl
│   │   │   │   ├── simpleheap.cpp
│   │   │   │   ├── simpleheap.h
│   │   │   │   ├── simpleheap.inl
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── stringhelp.cpp
│   │   │   │   ├── stringhelp.h
│   │   │   │   ├── stringhelp.inl
│   │   │   │   ├── tempheap.cpp
│   │   │   │   ├── tempheap.h
│   │   │   │   ├── tempheap.inl
│   │   │   │   ├── treenode.cpp
│   │   │   │   ├── treenode.h
│   │   │   │   └── treenode.inl
│   │   │   ├── core/
│   │   │   │   ├── basegadget.cpp
│   │   │   │   ├── basegadget.h
│   │   │   │   ├── basegadget.inl
│   │   │   │   ├── callback.cpp
│   │   │   │   ├── callback.h
│   │   │   │   ├── callback.inl
│   │   │   │   ├── container.cpp
│   │   │   │   ├── container.h
│   │   │   │   ├── context.cpp
│   │   │   │   ├── context.h
│   │   │   │   ├── context.inl
│   │   │   │   ├── core.dsp
│   │   │   │   ├── core.h
│   │   │   │   ├── dynaset.cpp
│   │   │   │   ├── dynaset.h
│   │   │   │   ├── dynaset.inl
│   │   │   │   ├── eventpool.cpp
│   │   │   │   ├── eventpool.h
│   │   │   │   ├── eventpool.inl
│   │   │   │   ├── gkeyboard.cpp
│   │   │   │   ├── gmouse.cpp
│   │   │   │   ├── gpaint.cpp
│   │   │   │   ├── grect.cpp
│   │   │   │   ├── gstate.cpp
│   │   │   │   ├── gxform.cpp
│   │   │   │   ├── init.cpp
│   │   │   │   ├── init.h
│   │   │   │   ├── makefile
│   │   │   │   ├── messagegadget.cpp
│   │   │   │   ├── messagegadget.h
│   │   │   │   ├── messagegadget.inl
│   │   │   │   ├── msgq.cpp
│   │   │   │   ├── msgq.h
│   │   │   │   ├── msgq.inl
│   │   │   │   ├── parkcontainer.cpp
│   │   │   │   ├── parkcontainer.h
│   │   │   │   ├── proplist.cpp
│   │   │   │   ├── proplist.h
│   │   │   │   ├── proplist.inl
│   │   │   │   ├── public.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── rootgadget.cpp
│   │   │   │   ├── rootgadget.h
│   │   │   │   ├── rootgadget.inl
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── thread.cpp
│   │   │   │   ├── thread.h
│   │   │   │   ├── thread.inl
│   │   │   │   ├── treegadget.cpp
│   │   │   │   ├── treegadget.h
│   │   │   │   ├── treegadget.inl
│   │   │   │   └── treegadgetp.h
│   │   │   ├── ctrl/
│   │   │   │   ├── animation.cpp
│   │   │   │   ├── animation.h
│   │   │   │   ├── animation.inl
│   │   │   │   ├── ctrl.dsp
│   │   │   │   ├── ctrl.h
│   │   │   │   ├── ctrlstubs.cpp
│   │   │   │   ├── dragdrop.cpp
│   │   │   │   ├── dragdrop.h
│   │   │   │   ├── dragdrop.inl
│   │   │   │   ├── extension.cpp
│   │   │   │   ├── extension.h
│   │   │   │   ├── extension.inl
│   │   │   │   ├── flow.cpp
│   │   │   │   ├── flow.h
│   │   │   │   ├── flow.inl
│   │   │   │   ├── gdihelp.cpp
│   │   │   │   ├── gdihelp.h
│   │   │   │   ├── init.cpp
│   │   │   │   ├── init.h
│   │   │   │   ├── interpolation.cpp
│   │   │   │   ├── interpolation.h
│   │   │   │   ├── makefile
│   │   │   │   ├── oldanimation.cpp
│   │   │   │   ├── oldanimation.h
│   │   │   │   ├── oldanimation.inl
│   │   │   │   ├── olddragdrop.cpp
│   │   │   │   ├── olddragdrop.h
│   │   │   │   ├── olddragdrop.inl
│   │   │   │   ├── oldextension.cpp
│   │   │   │   ├── oldextension.h
│   │   │   │   ├── oldextension.inl
│   │   │   │   ├── oldinterpolation.cpp
│   │   │   │   ├── oldinterpolation.h
│   │   │   │   ├── public.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sequence.cpp
│   │   │   │   ├── sequence.h
│   │   │   │   ├── sequence.inl
│   │   │   │   ├── smbutton.cpp
│   │   │   │   ├── smbutton.h
│   │   │   │   ├── smbutton.inl
│   │   │   │   ├── smcheckbox.cpp
│   │   │   │   ├── smcheckbox.h
│   │   │   │   ├── smcheckbox.inl
│   │   │   │   ├── smeditline.cpp
│   │   │   │   ├── smeditline.h
│   │   │   │   ├── smhyperlink.cpp
│   │   │   │   ├── smhyperlink.h
│   │   │   │   ├── smhyperlink.inl
│   │   │   │   ├── smimage.cpp
│   │   │   │   ├── smimage.h
│   │   │   │   ├── smimage.inl
│   │   │   │   ├── smtext.cpp
│   │   │   │   ├── smtext.h
│   │   │   │   ├── smtext.inl
│   │   │   │   ├── smvector.cpp
│   │   │   │   ├── smvector.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── duser/
│   │   │   │   ├── _duser.h
│   │   │   │   ├── duser.cpp
│   │   │   │   ├── duser.def
│   │   │   │   ├── duser.dsp
│   │   │   │   ├── duser.rc
│   │   │   │   ├── duser.rcv
│   │   │   │   ├── guids.c
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── spyicon.bmp
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── lava/
│   │   │   │   ├── dxcontainer.cpp
│   │   │   │   ├── dxcontainer.h
│   │   │   │   ├── hwndcontainer.cpp
│   │   │   │   ├── hwndcontainer.h
│   │   │   │   ├── hwndhelp.cpp
│   │   │   │   ├── hwndhelp.h
│   │   │   │   ├── lava.dsp
│   │   │   │   ├── lava.h
│   │   │   │   ├── makefile
│   │   │   │   ├── msghelp.cpp
│   │   │   │   ├── msghelp.h
│   │   │   │   ├── nccontainer.cpp
│   │   │   │   ├── nccontainer.h
│   │   │   │   ├── public.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── spy.cpp
│   │   │   │   ├── spy.h
│   │   │   │   ├── spy.inl
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── motion/
│   │   │   │   ├── action.cpp
│   │   │   │   ├── action.h
│   │   │   │   ├── action.inl
│   │   │   │   ├── colors.cpp
│   │   │   │   ├── colors.h
│   │   │   │   ├── colors.inl
│   │   │   │   ├── context.cpp
│   │   │   │   ├── context.h
│   │   │   │   ├── context.inl
│   │   │   │   ├── dxform3drmtrx.cpp
│   │   │   │   ├── dxform3drmtrx.h
│   │   │   │   ├── dxformtrx.cpp
│   │   │   │   ├── dxformtrx.h
│   │   │   │   ├── makefile
│   │   │   │   ├── motion.dsp
│   │   │   │   ├── motion.h
│   │   │   │   ├── public.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── scheduler.cpp
│   │   │   │   ├── scheduler.h
│   │   │   │   ├── scheduler.inl
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── transitions.cpp
│   │   │   │   ├── transitions.h
│   │   │   │   └── transitions.inl
│   │   │   ├── msg/
│   │   │   │   ├── classlibrary.cpp
│   │   │   │   ├── classlibrary.h
│   │   │   │   ├── classlibrary.inl
│   │   │   │   ├── makefile
│   │   │   │   ├── msg.dsp
│   │   │   │   ├── msg.h
│   │   │   │   ├── msg.plg
│   │   │   │   ├── msgclass.cpp
│   │   │   │   ├── msgclass.h
│   │   │   │   ├── msgclass.inl
│   │   │   │   ├── msgobject.cpp
│   │   │   │   ├── msgobject.h
│   │   │   │   ├── msgobject.inl
│   │   │   │   ├── msgtable.cpp
│   │   │   │   ├── msgtable.h
│   │   │   │   ├── msgtable.inl
│   │   │   │   ├── public.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── objectapi/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── objectapi.dsp
│   │   │   │   ├── objectapi.h
│   │   │   │   ├── public.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── validate.h
│   │   │   ├── rockall/
│   │   │   │   ├── heap/
│   │   │   │   │   ├── bucket.cpp
│   │   │   │   │   ├── bucket.hpp
│   │   │   │   │   ├── bucketlist.hpp
│   │   │   │   │   ├── cache.cpp
│   │   │   │   │   ├── cache.hpp
│   │   │   │   │   ├── connections.cpp
│   │   │   │   │   ├── connections.hpp
│   │   │   │   │   ├── find.cpp
│   │   │   │   │   ├── find.hpp
│   │   │   │   │   ├── findlist.hpp
│   │   │   │   │   ├── heap.cpp
│   │   │   │   │   ├── heap.hpp
│   │   │   │   │   ├── heappch.cpp
│   │   │   │   │   ├── heappch.hpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── newpage.cpp
│   │   │   │   │   ├── newpage.hpp
│   │   │   │   │   ├── newpagelist.hpp
│   │   │   │   │   ├── page.cpp
│   │   │   │   │   ├── page.hpp
│   │   │   │   │   └── sources
│   │   │   │   ├── interface/
│   │   │   │   │   ├── debugheap.cpp
│   │   │   │   │   ├── debugheap.hpp
│   │   │   │   │   ├── interfacepch.cpp
│   │   │   │   │   ├── interfacepch.hpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rockall.cpp
│   │   │   │   │   ├── rockall.hpp
│   │   │   │   │   └── sources
│   │   │   │   ├── library/
│   │   │   │   │   ├── align.hpp
│   │   │   │   │   ├── assembly.hpp
│   │   │   │   │   ├── common.cpp
│   │   │   │   │   ├── common.hpp
│   │   │   │   │   ├── environment.cpp
│   │   │   │   │   ├── environment.hpp
│   │   │   │   │   ├── features.hpp
│   │   │   │   │   ├── global.cpp
│   │   │   │   │   ├── global.hpp
│   │   │   │   │   ├── librarypch.cpp
│   │   │   │   │   ├── librarypch.hpp
│   │   │   │   │   ├── list.cpp
│   │   │   │   │   ├── list.hpp
│   │   │   │   │   ├── lock.hpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── new.hpp
│   │   │   │   │   ├── prefetch.cpp
│   │   │   │   │   ├── prefetch.hpp
│   │   │   │   │   ├── sharelock.cpp
│   │   │   │   │   ├── sharelock.hpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spinlock.cpp
│   │   │   │   │   ├── spinlock.hpp
│   │   │   │   │   ├── stack.hpp
│   │   │   │   │   ├── standard.hpp
│   │   │   │   │   ├── system.hpp
│   │   │   │   │   └── tls.hpp
│   │   │   │   ├── dirs
│   │   │   │   └── sources.inc
│   │   │   ├── services/
│   │   │   │   ├── buffer.cpp
│   │   │   │   ├── buffer.h
│   │   │   │   ├── buffer.inl
│   │   │   │   ├── commanager.cpp
│   │   │   │   ├── commanager.h
│   │   │   │   ├── commanager.inl
│   │   │   │   ├── context.cpp
│   │   │   │   ├── context.h
│   │   │   │   ├── context.inl
│   │   │   │   ├── dxmanager.cpp
│   │   │   │   ├── dxmanager.h
│   │   │   │   ├── dxmanager.inl
│   │   │   │   ├── fastdib.cpp
│   │   │   │   ├── fastdib.h
│   │   │   │   ├── gdicache.cpp
│   │   │   │   ├── gdicache.h
│   │   │   │   ├── gdicache.inl
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── globals.inl
│   │   │   │   ├── hook.cpp
│   │   │   │   ├── hook.h
│   │   │   │   ├── makefile
│   │   │   │   ├── osal.cpp
│   │   │   │   ├── osal.h
│   │   │   │   ├── osal.inl
│   │   │   │   ├── public.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resourcemanager.cpp
│   │   │   │   ├── resourcemanager.h
│   │   │   │   ├── resourcemanager.inl
│   │   │   │   ├── services.dsp
│   │   │   │   ├── services.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── surface.cpp
│   │   │   │   ├── surface.h
│   │   │   │   ├── surface.inl
│   │   │   │   ├── thread.cpp
│   │   │   │   ├── thread.h
│   │   │   │   ├── thread.inl
│   │   │   │   ├── ticketmanager.cpp
│   │   │   │   ├── ticketmanager.h
│   │   │   │   └── ticketmanager.inl
│   │   │   ├── winapi/
│   │   │   │   ├── apistubs.cpp
│   │   │   │   ├── dwpex.cpp
│   │   │   │   ├── dwpex.h
│   │   │   │   ├── makefile
│   │   │   │   ├── public.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── winapi.dsp
│   │   │   │   └── winapi.h
│   │   │   ├── dirs
│   │   │   └── sources.inc
│   │   ├── inc/
│   │   │   ├── public/
│   │   │   │   ├── duser.gh.w
│   │   │   │   ├── duser.gidl.w
│   │   │   │   ├── duser.w
│   │   │   │   ├── dusercore.w
│   │   │   │   ├── dusercp.gh
│   │   │   │   ├── duserctrl.gh
│   │   │   │   ├── duserctrl.gidl
│   │   │   │   ├── duserctrl.w
│   │   │   │   ├── dusererror.w
│   │   │   │   ├── dusermotion.w
│   │   │   │   ├── duserservices.w
│   │   │   │   ├── duserutil.w
│   │   │   │   ├── gadget.w
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── autoutil.h
│   │   │   ├── commonstdafx.h
│   │   │   ├── dirs
│   │   │   ├── duser.cs
│   │   │   ├── duserbasep.h
│   │   │   ├── dusercorep.h
│   │   │   ├── duserctrlp.h
│   │   │   ├── dusergadget.cs
│   │   │   ├── duserlavap.h
│   │   │   ├── dusermotionp.h
│   │   │   ├── dusermsgp.h
│   │   │   ├── duserobjectapip.h
│   │   │   ├── duserservicesp.h
│   │   │   ├── duserwinapip.h
│   │   │   ├── duserx.h
│   │   │   ├── dxtransguid.h
│   │   │   ├── icecap.h
│   │   │   ├── renderutil.h
│   │   │   ├── rockall.hpp
│   │   │   ├── slist.h
│   │   │   ├── smgadget.h
│   │   │   ├── smgadget.inl
│   │   │   └── smobject.h
│   │   ├── lib/
│   │   │   └── i386/
│   │   │       ├── debug/
│   │   │       │   └── rockall.dll
│   │   │       ├── d3dx.lib
│   │   │       ├── d3dxd.lib
│   │   │       ├── d3dxof.lib
│   │   │       ├── icapstub.lib
│   │   │       └── icecap.lib
│   │   ├── profile/
│   │   │   └── icecap.ini
│   │   ├── resources/
│   │   │   ├── addressbackground.bmp
│   │   │   ├── addressbackgroundlight.bmp
│   │   │   ├── bluefolder.bmp
│   │   │   ├── dailyview.bmp
│   │   │   ├── desktop.bmp
│   │   │   ├── excel.ico
│   │   │   ├── folder.bmp
│   │   │   ├── folder2.bmp
│   │   │   ├── gadgetlogo3.emf
│   │   │   ├── granitebackground.bmp
│   │   │   ├── marblebackground.bmp
│   │   │   ├── menuback.bmp
│   │   │   ├── monthlyview.bmp
│   │   │   ├── powerpoint.ico
│   │   │   ├── redcursor.cur
│   │   │   ├── shelltoolbar.bmp
│   │   │   ├── simplebackground.bmp
│   │   │   ├── text.bmp
│   │   │   ├── text.ico
│   │   │   ├── text2.bmp
│   │   │   ├── whirlpool.bmp
│   │   │   ├── word.ico
│   │   │   └── wordtoolbar.bmp
│   │   ├── util/
│   │   │   ├── renderutil/
│   │   │   │   ├── makefile
│   │   │   │   ├── public.h
│   │   │   │   ├── roundrect.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   └── dirs
│   │   ├── bldenv.cmd
│   │   ├── dirs
│   │   ├── gadgets.dsw
│   │   ├── makedrop.cmd
│   │   ├── makeice.cmd
│   │   ├── placefil.txt
│   │   └── setup.cmd
│   ├── gdiplus/
│   │   ├── archive/
│   │   │   └── widen/
│   │   │       ├── ddiplus.hpp
│   │   │       ├── dppath.cpp
│   │   │       ├── dppath.hpp
│   │   │       ├── driverprint.cpp
│   │   │       ├── dynarray.hpp
│   │   │       ├── dynarrayimpl.cpp
│   │   │       ├── dynarrayimpl.hpp
│   │   │       ├── endcap.cpp
│   │   │       ├── flatddi.cpp
│   │   │       ├── geometry.hpp
│   │   │       ├── path.cpp
│   │   │       ├── path.hpp
│   │   │       ├── pathwidener.cpp
│   │   │       ├── pathwidener.hpp
│   │   │       ├── pen.cpp
│   │   │       └── solidfill.cpp
│   │   ├── ddkinc/
│   │   │   ├── ddiplus.hpp
│   │   │   ├── dpbitmap.hpp
│   │   │   ├── dpbrush.hpp
│   │   │   ├── dpcachedbitmap.hpp
│   │   │   ├── dpcontext.hpp
│   │   │   ├── dpcustomlinecap.hpp
│   │   │   ├── dpdriver.hpp
│   │   │   ├── dpimageattributes.hpp
│   │   │   ├── dppath.hpp
│   │   │   ├── dppathiterator.hpp
│   │   │   ├── dppen.hpp
│   │   │   ├── dpregion.hpp
│   │   │   └── dpscan.hpp
│   │   ├── demos/
│   │   │   ├── life/
│   │   │   │   ├── life.cpp
│   │   │   │   ├── life.hpp
│   │   │   │   ├── life.ico
│   │   │   │   ├── life.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── sdk/
│   │   │   │   ├── gpinit.cpp
│   │   │   │   ├── gpinit.h
│   │   │   │   ├── gpinit.inc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sdktest.cpp
│   │   │   │   ├── sdktest.h
│   │   │   │   ├── sdktest.ico
│   │   │   │   ├── sdktest.rc
│   │   │   │   └── small.ico
│   │   │   ├── sidewalk/
│   │   │   │   ├── app.ico
│   │   │   │   ├── barefoot.tga
│   │   │   │   ├── boot.tga
│   │   │   │   ├── boot2.tga
│   │   │   │   ├── broomoff.tga
│   │   │   │   ├── broomofflarge.tga
│   │   │   │   ├── broomon.tga
│   │   │   │   ├── broomonlarge.tga
│   │   │   │   ├── cobject.cpp
│   │   │   │   ├── cobject.h
│   │   │   │   ├── cperson.cpp
│   │   │   │   ├── cperson.h
│   │   │   │   ├── csqueegee.cpp
│   │   │   │   ├── csqueegee.h
│   │   │   │   ├── csweeper.cpp
│   │   │   │   ├── csweeper.h
│   │   │   │   ├── dog.tga
│   │   │   │   ├── gdiplogo.bmp
│   │   │   │   ├── loadtga.cpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sidewalk.dsp
│   │   │   │   ├── sidewalk.rc
│   │   │   │   ├── sources
│   │   │   │   ├── squeegee.tga
│   │   │   │   ├── vmath.cpp
│   │   │   │   └── vmath.h
│   │   │   ├── trialpha/
│   │   │   │   ├── blank.cur
│   │   │   │   ├── gpinit.cpp
│   │   │   │   ├── gpinit.h
│   │   │   │   ├── gpinit.inc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── small.ico
│   │   │   │   ├── sources
│   │   │   │   ├── trialpha.cpp
│   │   │   │   ├── trialpha.h
│   │   │   │   ├── trialpha.ico
│   │   │   │   └── trialpha.rc
│   │   │   ├── dirs
│   │   │   └── readme.txt
│   │   ├── engine/
│   │   │   ├── common/
│   │   │   │   ├── common.hpp
│   │   │   │   ├── dynarray.hpp
│   │   │   │   ├── dynarrayimpl.cpp
│   │   │   │   ├── dynarrayimpl.hpp
│   │   │   │   ├── engine.cpp
│   │   │   │   ├── engine.hpp
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.hpp
│   │   │   │   ├── guid.c
│   │   │   │   ├── makefile
│   │   │   │   ├── matrix.cpp
│   │   │   │   ├── matrix.hpp
│   │   │   │   ├── monitors.cpp
│   │   │   │   ├── monitors.hpp
│   │   │   │   ├── monitors.inc
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── rasterizer.cpp
│   │   │   │   ├── rasterizer.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── stackbuffer.hpp
│   │   │   │   ├── testcontrol.cpp
│   │   │   │   └── testcontrol.hpp
│   │   │   ├── ddi/
│   │   │   │   ├── context.cpp
│   │   │   │   ├── dpdriver.cpp
│   │   │   │   ├── dpdriverdata.cpp
│   │   │   │   ├── dpdriverdata.hpp
│   │   │   │   ├── dpdriverinternal.hpp
│   │   │   │   ├── dppath.cpp
│   │   │   │   ├── dpregion.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pathiterator.cpp
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── sources
│   │   │   │   └── transform.cpp
│   │   │   ├── entry/
│   │   │   │   ├── aatext.cpp
│   │   │   │   ├── aatext.hpp
│   │   │   │   ├── brush.cpp
│   │   │   │   ├── brush.hpp
│   │   │   │   ├── cachedbitmap.cpp
│   │   │   │   ├── cachedbitmap.hpp
│   │   │   │   ├── compatibledib.cpp
│   │   │   │   ├── compatibledib.hpp
│   │   │   │   ├── copyonwritebitmap.hpp
│   │   │   │   ├── create.cpp
│   │   │   │   ├── customlinecap.cpp
│   │   │   │   ├── customlinecap.hpp
│   │   │   │   ├── device.cpp
│   │   │   │   ├── device.hpp
│   │   │   │   ├── dispnotify.cpp
│   │   │   │   ├── dpbitmap.cpp
│   │   │   │   ├── drawglyphdata.hpp
│   │   │   │   ├── drvtextout.cpp
│   │   │   │   ├── endcap.cpp
│   │   │   │   ├── endcap.hpp
│   │   │   │   ├── facerealization.cpp
│   │   │   │   ├── facerealization.hpp
│   │   │   │   ├── family.cpp
│   │   │   │   ├── family.hpp
│   │   │   │   ├── fasttext.hpp
│   │   │   │   ├── filetime.hpp
│   │   │   │   ├── font.cpp
│   │   │   │   ├── font.hpp
│   │   │   │   ├── fontable.cpp
│   │   │   │   ├── fontable.hpp
│   │   │   │   ├── fontcollection.cpp
│   │   │   │   ├── fontcollection.hpp
│   │   │   │   ├── fontface.hpp
│   │   │   │   ├── fontfile.hpp
│   │   │   │   ├── fontfilecache.cpp
│   │   │   │   ├── fontfilecache.hpp
│   │   │   │   ├── fontfileplus.cpp
│   │   │   │   ├── fontlinking.cpp
│   │   │   │   ├── fontlinking.hpp
│   │   │   │   ├── gdipfontstubs.cpp
│   │   │   │   ├── geometry.cpp
│   │   │   │   ├── geometry.hpp
│   │   │   │   ├── gpbitmap.cpp
│   │   │   │   ├── gpbitmap.hpp
│   │   │   │   ├── graphics.cpp
│   │   │   │   ├── graphics.hpp
│   │   │   │   ├── graphicsclip.cpp
│   │   │   │   ├── graphicsfill.cpp
│   │   │   │   ├── graphicsimage.cpp
│   │   │   │   ├── graphicsstroke.cpp
│   │   │   │   ├── graphicstext.cpp
│   │   │   │   ├── imageattr.cpp
│   │   │   │   ├── imageattr.hpp
│   │   │   │   ├── initialize.cpp
│   │   │   │   ├── initialize.hpp
│   │   │   │   ├── intmap.hpp
│   │   │   │   ├── iterator.hpp
│   │   │   │   ├── largeint.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── metaemf.cpp
│   │   │   │   ├── metafile.hpp
│   │   │   │   ├── metaplay.cpp
│   │   │   │   ├── metarecord.cpp
│   │   │   │   ├── metawmf.cpp
│   │   │   │   ├── metawmf.hpp
│   │   │   │   ├── ntfsstream.cpp
│   │   │   │   ├── ntfsstream.hpp
│   │   │   │   ├── object.cpp
│   │   │   │   ├── object.hpp
│   │   │   │   ├── path.cpp
│   │   │   │   ├── path.hpp
│   │   │   │   ├── pathselfintersectremover.cpp
│   │   │   │   ├── pathselfintersectremover.hpp
│   │   │   │   ├── pathwidener.cpp
│   │   │   │   ├── pathwidener.hpp
│   │   │   │   ├── pen.cpp
│   │   │   │   ├── pen.hpp
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── printer.hpp
│   │   │   │   ├── quadtransforms.cpp
│   │   │   │   ├── quadtransforms.hpp
│   │   │   │   ├── region.cpp
│   │   │   │   ├── region.hpp
│   │   │   │   ├── regiontopath.cpp
│   │   │   │   ├── regiontopath.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── stringformat.cpp
│   │   │   │   ├── stringformat.hpp
│   │   │   │   ├── textimager.hpp
│   │   │   │   ├── vectormath.hpp
│   │   │   │   ├── xbezier.cpp
│   │   │   │   ├── xbezier.hpp
│   │   │   │   ├── xpath.cpp
│   │   │   │   └── xpath.hpp
│   │   │   ├── flat/
│   │   │   │   ├── crtcheck/
│   │   │   │   │   ├── crtcheck.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dll/
│   │   │   │   │   ├── dllentry.cpp
│   │   │   │   │   ├── gdiplus.def
│   │   │   │   │   ├── gdiplus.manifest
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── workaround.bat
│   │   │   │   ├── officehack/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── officehack.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── sld/
│   │   │   │   │   ├── gdiplus.sld
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── flatapi.cpp
│   │   │   │   ├── flatapi.inc
│   │   │   │   ├── flatddi.cpp
│   │   │   │   ├── gdiplus.rc
│   │   │   │   ├── gpverp.h
│   │   │   │   ├── precomp.hpp
│   │   │   │   └── sources.inc
│   │   │   ├── fondrv/
│   │   │   │   ├── tt/
│   │   │   │   │   ├── scaler/
│   │   │   │   │   │   ├── clientif.doc
│   │   │   │   │   │   ├── fnt.h
│   │   │   │   │   │   ├── fnterr.c
│   │   │   │   │   │   ├── fnterr.h
│   │   │   │   │   │   ├── fontmath.c
│   │   │   │   │   │   ├── fontmath.h
│   │   │   │   │   │   ├── fscaler.c
│   │   │   │   │   │   ├── fscaler.h
│   │   │   │   │   │   ├── fscdefs.h
│   │   │   │   │   │   ├── fsconfig.h
│   │   │   │   │   │   ├── fserror.h
│   │   │   │   │   │   ├── fsglue.c
│   │   │   │   │   │   ├── fsglue.h
│   │   │   │   │   │   ├── fshelper.h
│   │   │   │   │   │   ├── interp.c
│   │   │   │   │   │   ├── interp.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sbit.c
│   │   │   │   │   │   ├── sbit.h
│   │   │   │   │   │   ├── scale.c
│   │   │   │   │   │   ├── scale.h
│   │   │   │   │   │   ├── scanlist.c
│   │   │   │   │   │   ├── scanlist.h
│   │   │   │   │   │   ├── scbitmap.c
│   │   │   │   │   │   ├── scbitmap.h
│   │   │   │   │   │   ├── scendpt.c
│   │   │   │   │   │   ├── scendpt.h
│   │   │   │   │   │   ├── scentry.c
│   │   │   │   │   │   ├── scentry.h
│   │   │   │   │   │   ├── scglobal.h
│   │   │   │   │   │   ├── scgray.h
│   │   │   │   │   │   ├── scline.c
│   │   │   │   │   │   ├── scline.h
│   │   │   │   │   │   ├── scmemory.c
│   │   │   │   │   │   ├── scmemory.h
│   │   │   │   │   │   ├── scspline.c
│   │   │   │   │   │   ├── scspline.h
│   │   │   │   │   │   ├── sfnt.h
│   │   │   │   │   │   ├── sfnt_en.h
│   │   │   │   │   │   ├── sfntaccs.c
│   │   │   │   │   │   ├── sfntaccs.h
│   │   │   │   │   │   ├── sfntoff.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stat.h
│   │   │   │   │   │   └── subpixel.c
│   │   │   │   │   ├── ttfd/
│   │   │   │   │   │   ├── crthack.h
│   │   │   │   │   │   ├── cvt.h
│   │   │   │   │   │   ├── dbg.c
│   │   │   │   │   │   ├── dbg.h
│   │   │   │   │   │   ├── fd.h
│   │   │   │   │   │   ├── fd_poly.c
│   │   │   │   │   │   ├── fd_query.c
│   │   │   │   │   │   ├── fdfc.c
│   │   │   │   │   │   ├── fdfon.c
│   │   │   │   │   │   ├── fdsem.h
│   │   │   │   │   │   ├── fontddi.h
│   │   │   │   │   │   ├── fontfile.c
│   │   │   │   │   │   ├── fontfile.h
│   │   │   │   │   │   ├── gdistubs.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mapfile.h
│   │   │   │   │   │   ├── service.c
│   │   │   │   │   │   ├── service.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── tt.h
│   │   │   │   │   │   ├── vdmx.c
│   │   │   │   │   │   └── xform.h
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   ├── gdiplusguids/
│   │   │   │   ├── imagingguds.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── gpmf3216/
│   │   │   │   ├── apientry.c
│   │   │   │   ├── beziers.c
│   │   │   │   ├── bitmaps.c
│   │   │   │   ├── colors.c
│   │   │   │   ├── conics.c
│   │   │   │   ├── emit.c
│   │   │   │   ├── entry.h
│   │   │   │   ├── fonts.c
│   │   │   │   ├── gdippathflatten.cpp
│   │   │   │   ├── gpmf3216.def
│   │   │   │   ├── handlers.c
│   │   │   │   ├── handlers.h
│   │   │   │   ├── lines.c
│   │   │   │   ├── makefile
│   │   │   │   ├── metafile.cpp
│   │   │   │   ├── metafile.hpp
│   │   │   │   ├── mf3216.h
│   │   │   │   ├── mf3216.rc
│   │   │   │   ├── mf3216debug.h
│   │   │   │   ├── mftypes.hpp
│   │   │   │   ├── misc.c
│   │   │   │   ├── objects.c
│   │   │   │   ├── parser.c
│   │   │   │   ├── paths.c
│   │   │   │   ├── polygons.c
│   │   │   │   ├── preamble.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rects.c
│   │   │   │   ├── regions.c
│   │   │   │   ├── sources
│   │   │   │   ├── text.c
│   │   │   │   ├── win16api.c
│   │   │   │   ├── win16api.h
│   │   │   │   └── xforms.c
│   │   │   ├── imaging/
│   │   │   │   ├── api/
│   │   │   │   │   ├── basicops.cpp
│   │   │   │   │   ├── bitmap.cpp
│   │   │   │   │   ├── bitmap.hpp
│   │   │   │   │   ├── codecmgr.cpp
│   │   │   │   │   ├── codecmgr.hpp
│   │   │   │   │   ├── colorpal.cpp
│   │   │   │   │   ├── colorpal.hpp
│   │   │   │   │   ├── comutils.hpp
│   │   │   │   │   ├── convertfmt.cpp
│   │   │   │   │   ├── decodedimg.cpp
│   │   │   │   │   ├── decodedimg.hpp
│   │   │   │   │   ├── filestream.cpp
│   │   │   │   │   ├── filestream.hpp
│   │   │   │   │   ├── icmdll.cpp
│   │   │   │   │   ├── icmdll.hpp
│   │   │   │   │   ├── imgfactory.cpp
│   │   │   │   │   ├── imgfactory.hpp
│   │   │   │   │   ├── imgguids.cpp
│   │   │   │   │   ├── imginit.cpp
│   │   │   │   │   ├── imgrsrc.h
│   │   │   │   │   ├── imgrsrc.rc
│   │   │   │   │   ├── imgutils.cpp
│   │   │   │   │   ├── imgutils.hpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── memstream.cpp
│   │   │   │   │   ├── memstream.hpp
│   │   │   │   │   ├── mmx.cpp
│   │   │   │   │   ├── mmx.hpp
│   │   │   │   │   ├── pointops.cpp
│   │   │   │   │   ├── propertyutil.cpp
│   │   │   │   │   ├── propertyutil.hpp
│   │   │   │   │   ├── recolor.cpp
│   │   │   │   │   ├── recolor.hpp
│   │   │   │   │   ├── resample.cpp
│   │   │   │   │   ├── resample.hpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── srgb2cmyk.h
│   │   │   │   ├── bmp/
│   │   │   │   │   ├── bmpcodec.cpp
│   │   │   │   │   ├── bmpcodec.hpp
│   │   │   │   │   ├── bmpdecoder.cpp
│   │   │   │   │   ├── bmpdecoder.hpp
│   │   │   │   │   ├── bmpencoder.cpp
│   │   │   │   │   ├── bmpencoder.hpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dll/
│   │   │   │   │   ├── dllentry.cpp
│   │   │   │   │   ├── imaging.def
│   │   │   │   │   ├── imaging.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── emf/
│   │   │   │   │   ├── emfcodec.cpp
│   │   │   │   │   ├── emfcodec.hpp
│   │   │   │   │   ├── emfdecoder.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── gif/
│   │   │   │   │   ├── dll/
│   │   │   │   │   │   ├── dllentry.cpp
│   │   │   │   │   │   ├── gifcodec.def
│   │   │   │   │   │   ├── gifcodec.rc
│   │   │   │   │   │   ├── gifguids.cpp
│   │   │   │   │   │   ├── gifutils.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── docs/
│   │   │   │   │   │   ├── gif89a.doc
│   │   │   │   │   │   ├── gifextensions.txt
│   │   │   │   │   │   ├── howtogif.doc
│   │   │   │   │   │   └── todo.txt
│   │   │   │   │   ├── lib/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── liblzw/
│   │   │   │   │   │   ├── lzw.h
│   │   │   │   │   │   ├── lzwimage.cpp
│   │   │   │   │   │   ├── lzwimage.h
│   │   │   │   │   │   ├── lzwread.cpp
│   │   │   │   │   │   ├── lzwread.h
│   │   │   │   │   │   ├── lzwutil.h
│   │   │   │   │   │   ├── lzwwrite.cpp
│   │   │   │   │   │   ├── lzwwrite.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── testimages/
│   │   │   │   │   │   ├── ani_big.gif
│   │   │   │   │   │   ├── anispark.gif
│   │   │   │   │   │   ├── backoffice.gif
│   │   │   │   │   │   ├── bangcomp.gif
│   │   │   │   │   │   ├── car.gif
│   │   │   │   │   │   ├── doomguy.gif
│   │   │   │   │   │   ├── earthani.gif
│   │   │   │   │   │   ├── hk.gif
│   │   │   │   │   │   ├── ieanimat.gif
│   │   │   │   │   │   ├── menumsft.gif
│   │   │   │   │   │   ├── picnicmtn.jpg
│   │   │   │   │   │   ├── saucer1a.gif
│   │   │   │   │   │   ├── vertline.gif
│   │   │   │   │   │   ├── where_an.gif
│   │   │   │   │   │   └── xb-70.gif
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── gifbuffer.cpp
│   │   │   │   │   ├── gifbuffer.hpp
│   │   │   │   │   ├── gifcodec.cpp
│   │   │   │   │   ├── gifcodec.hpp
│   │   │   │   │   ├── gifconst.cpp
│   │   │   │   │   ├── gifdecoder.cpp
│   │   │   │   │   ├── gifencoder.cpp
│   │   │   │   │   ├── giffile.h
│   │   │   │   │   ├── gifframecache.cpp
│   │   │   │   │   ├── gifframecache.hpp
│   │   │   │   │   ├── gifoverflow.hpp
│   │   │   │   │   └── gifproc.cpp
│   │   │   │   ├── ico/
│   │   │   │   │   ├── icocodec.cpp
│   │   │   │   │   ├── icocodec.hpp
│   │   │   │   │   ├── icodecoder.cpp
│   │   │   │   │   ├── icofile.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── jpeg/
│   │   │   │   │   ├── lib/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── libjpeg/
│   │   │   │   │   │   ├── cjpeg/
│   │   │   │   │   │   │   ├── jmemmgr.c
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── djpeg/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── lib/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── cderror.h
│   │   │   │   │   │   ├── cdjpeg.c
│   │   │   │   │   │   ├── cdjpeg.h
│   │   │   │   │   │   ├── change.log
│   │   │   │   │   │   ├── cjpeg.1
│   │   │   │   │   │   ├── cjpeg.c
│   │   │   │   │   │   ├── ckconfig.c
│   │   │   │   │   │   ├── coderule.doc
│   │   │   │   │   │   ├── configur
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── djpeg.1
│   │   │   │   │   │   ├── djpeg.c
│   │   │   │   │   │   ├── example.c
│   │   │   │   │   │   ├── filelist.doc
│   │   │   │   │   │   ├── install.doc
│   │   │   │   │   │   ├── jcapimin.c
│   │   │   │   │   │   ├── jcapistd.c
│   │   │   │   │   │   ├── jccoefct.c
│   │   │   │   │   │   ├── jccolor.c
│   │   │   │   │   │   ├── jcdctmgr.c
│   │   │   │   │   │   ├── jchuff.c
│   │   │   │   │   │   ├── jchuff.h
│   │   │   │   │   │   ├── jcinit.c
│   │   │   │   │   │   ├── jcmainct.c
│   │   │   │   │   │   ├── jcmarker.c
│   │   │   │   │   │   ├── jcmaster.c
│   │   │   │   │   │   ├── jcomapi.c
│   │   │   │   │   │   ├── jconfig.bcc
│   │   │   │   │   │   ├── jconfig.cfg
│   │   │   │   │   │   ├── jconfig.dj
│   │   │   │   │   │   ├── jconfig.doc
│   │   │   │   │   │   ├── jconfig.h
│   │   │   │   │   │   ├── jconfig.mc6
│   │   │   │   │   │   ├── jconfig.mnx
│   │   │   │   │   │   ├── jconfig.sas
│   │   │   │   │   │   ├── jconfig.st
│   │   │   │   │   │   ├── jconfig.vms
│   │   │   │   │   │   ├── jconfig.wat
│   │   │   │   │   │   ├── jcparam.c
│   │   │   │   │   │   ├── jcphuff.c
│   │   │   │   │   │   ├── jcprepct.c
│   │   │   │   │   │   ├── jcsample.c
│   │   │   │   │   │   ├── jctrans.c
│   │   │   │   │   │   ├── jdapimin.c
│   │   │   │   │   │   ├── jdapistd.c
│   │   │   │   │   │   ├── jdatadst.c
│   │   │   │   │   │   ├── jdatasrc.c
│   │   │   │   │   │   ├── jdcoefct.c
│   │   │   │   │   │   ├── jdcolor.c
│   │   │   │   │   │   ├── jdct.h
│   │   │   │   │   │   ├── jddctmgr.c
│   │   │   │   │   │   ├── jdhuff.c
│   │   │   │   │   │   ├── jdhuff.h
│   │   │   │   │   │   ├── jdinput.c
│   │   │   │   │   │   ├── jdmainct.c
│   │   │   │   │   │   ├── jdmarker.c
│   │   │   │   │   │   ├── jdmaster.c
│   │   │   │   │   │   ├── jdmerge.c
│   │   │   │   │   │   ├── jdphuff.c
│   │   │   │   │   │   ├── jdpostct.c
│   │   │   │   │   │   ├── jdsample.c
│   │   │   │   │   │   ├── jdtrans.c
│   │   │   │   │   │   ├── jerror.c
│   │   │   │   │   │   ├── jerror.h
│   │   │   │   │   │   ├── jfdctflt.c
│   │   │   │   │   │   ├── jfdctfst.c
│   │   │   │   │   │   ├── jfdctint.c
│   │   │   │   │   │   ├── jidctflt.c
│   │   │   │   │   │   ├── jidctfst.c
│   │   │   │   │   │   ├── jidctint.c
│   │   │   │   │   │   ├── jidctred.c
│   │   │   │   │   │   ├── jinclude.h
│   │   │   │   │   │   ├── jmemansi.c
│   │   │   │   │   │   ├── jmemdos.c
│   │   │   │   │   │   ├── jmemdosa.asm
│   │   │   │   │   │   ├── jmemmac.c
│   │   │   │   │   │   ├── jmemmgr.c
│   │   │   │   │   │   ├── jmemname.c
│   │   │   │   │   │   ├── jmemnobs.c
│   │   │   │   │   │   ├── jmemsys.h
│   │   │   │   │   │   ├── jmorecfg.h
│   │   │   │   │   │   ├── jpegint.h
│   │   │   │   │   │   ├── jpeglib.h
│   │   │   │   │   │   ├── jpegtran.1
│   │   │   │   │   │   ├── jpegtran.c
│   │   │   │   │   │   ├── jquant1.c
│   │   │   │   │   │   ├── jquant2.c
│   │   │   │   │   │   ├── jutils.c
│   │   │   │   │   │   ├── jversion.h
│   │   │   │   │   │   ├── libjpeg.doc
│   │   │   │   │   │   ├── makcjpeg.st
│   │   │   │   │   │   ├── makdjpeg.st
│   │   │   │   │   │   ├── makefile.ans
│   │   │   │   │   │   ├── makefile.bcc
│   │   │   │   │   │   ├── makefile.cfg
│   │   │   │   │   │   ├── makefile.dj
│   │   │   │   │   │   ├── makefile.mc6
│   │   │   │   │   │   ├── makefile.mms
│   │   │   │   │   │   ├── makefile.mnx
│   │   │   │   │   │   ├── makefile.off
│   │   │   │   │   │   ├── makefile.sas
│   │   │   │   │   │   ├── makefile.unx
│   │   │   │   │   │   ├── makefile.vms
│   │   │   │   │   │   ├── makefile.wat
│   │   │   │   │   │   ├── makljpeg.st
│   │   │   │   │   │   ├── maktjpeg.st
│   │   │   │   │   │   ├── makvms.opt
│   │   │   │   │   │   ├── mcbcr.c
│   │   │   │   │   │   ├── mcbcr.h
│   │   │   │   │   │   ├── mfint.c
│   │   │   │   │   │   ├── miint.c
│   │   │   │   │   │   ├── pfint.c
│   │   │   │   │   │   ├── piint.c
│   │   │   │   │   │   ├── r8-3.bat
│   │   │   │   │   │   ├── rdbmp.c
│   │   │   │   │   │   ├── rdcolmap.c
│   │   │   │   │   │   ├── rdgif.c
│   │   │   │   │   │   ├── rdjpgcom.1
│   │   │   │   │   │   ├── rdjpgcom.c
│   │   │   │   │   │   ├── rdppm.c
│   │   │   │   │   │   ├── rdrle.c
│   │   │   │   │   │   ├── rdswitch.c
│   │   │   │   │   │   ├── rdtarga.c
│   │   │   │   │   │   ├── readme
│   │   │   │   │   │   ├── structur.doc
│   │   │   │   │   │   ├── testimg.gif
│   │   │   │   │   │   ├── testimg.jpg
│   │   │   │   │   │   ├── testimg.ppm
│   │   │   │   │   │   ├── testimgp.jpg
│   │   │   │   │   │   ├── testorig.jpg
│   │   │   │   │   │   ├── testprog.jpg
│   │   │   │   │   │   ├── transupp.c
│   │   │   │   │   │   ├── transupp.h
│   │   │   │   │   │   ├── usage.doc
│   │   │   │   │   │   ├── wizard.doc
│   │   │   │   │   │   ├── wrbmp.c
│   │   │   │   │   │   ├── wrgif.c
│   │   │   │   │   │   ├── wrjpgcom.1
│   │   │   │   │   │   ├── wrjpgcom.c
│   │   │   │   │   │   ├── wrppm.c
│   │   │   │   │   │   ├── wrrle.c
│   │   │   │   │   │   └── wrtarga.c
│   │   │   │   │   ├── libjpegmem/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── adobethum.cpp
│   │   │   │   │   ├── appproc.cpp
│   │   │   │   │   ├── appproc.hpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── exif.cpp
│   │   │   │   │   ├── exif21.pdf
│   │   │   │   │   ├── jerror.c
│   │   │   │   │   ├── jpgcodec.cpp
│   │   │   │   │   ├── jpgcodec.hpp
│   │   │   │   │   ├── jpgdecoder.cpp
│   │   │   │   │   ├── jpgencoder.cpp
│   │   │   │   │   └── jpgmemmgr.cpp
│   │   │   │   ├── lib/
│   │   │   │   │   ├── imagelib.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── off_tiff/
│   │   │   │   │   ├── lib/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── cmyk2rgb.cpp
│   │   │   │   │   ├── cmyk2rgb.hpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── tiffcodec.cpp
│   │   │   │   │   ├── tiffcodec.hpp
│   │   │   │   │   ├── tiffdecoder.cpp
│   │   │   │   │   └── tiffencoder.cpp
│   │   │   │   ├── png/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   └── msowarn.h
│   │   │   │   │   ├── lib/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── libpng/
│   │   │   │   │   │   ├── avgmmxdefilter.cpp
│   │   │   │   │   │   ├── icc34.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── paethmmxdefilter.cpp
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── spngclib.cpp
│   │   │   │   │   │   ├── spngclib.h
│   │   │   │   │   │   ├── spngcolorimetry.cpp
│   │   │   │   │   │   ├── spngcolorimetry.h
│   │   │   │   │   │   ├── spngconf.h
│   │   │   │   │   │   ├── spngdefilter.cpp
│   │   │   │   │   │   ├── spngdeinterlace.cpp
│   │   │   │   │   │   ├── spngicc.cpp
│   │   │   │   │   │   ├── spngicc.h
│   │   │   │   │   │   ├── spnginterlace.cpp
│   │   │   │   │   │   ├── spnginternal.cpp
│   │   │   │   │   │   ├── spnginternal.h
│   │   │   │   │   │   ├── spngread.cpp
│   │   │   │   │   │   ├── spngread.h
│   │   │   │   │   │   ├── spngreadrow.cpp
│   │   │   │   │   │   ├── spngreadzlib.cpp
│   │   │   │   │   │   ├── spngsite.cpp
│   │   │   │   │   │   ├── spngsite.h
│   │   │   │   │   │   ├── spngthousands.cpp
│   │   │   │   │   │   ├── spngutf8.cpp
│   │   │   │   │   │   ├── spngwrite.cpp
│   │   │   │   │   │   ├── spngwrite.h
│   │   │   │   │   │   ├── spngwritebkgd.cpp
│   │   │   │   │   │   ├── spngwritechrm.cpp
│   │   │   │   │   │   ├── spngwritechunk.cpp
│   │   │   │   │   │   ├── spngwritefilter.cpp
│   │   │   │   │   │   ├── spngwritegama.cpp
│   │   │   │   │   │   ├── spngwritegifx.cpp
│   │   │   │   │   │   ├── spngwriteicc.cpp
│   │   │   │   │   │   ├── spngwriteimage.cpp
│   │   │   │   │   │   ├── spngwriteinternal.h
│   │   │   │   │   │   ├── spngwritemso.cpp
│   │   │   │   │   │   ├── spngwritephys.cpp
│   │   │   │   │   │   ├── spngwriteplte.cpp
│   │   │   │   │   │   ├── spngwritesbit.cpp
│   │   │   │   │   │   ├── spngwritesrgb.cpp
│   │   │   │   │   │   ├── spngwritetext.cpp
│   │   │   │   │   │   ├── spngwritetime.cpp
│   │   │   │   │   │   ├── spngwritetrns.cpp
│   │   │   │   │   │   ├── spngwritezlib.cpp
│   │   │   │   │   │   ├── submmxdefilter.cpp
│   │   │   │   │   │   └── upmmxdefilter.cpp
│   │   │   │   │   ├── zlib/
│   │   │   │   │   │   ├── adler32.c
│   │   │   │   │   │   ├── compress.c
│   │   │   │   │   │   ├── crc32.c
│   │   │   │   │   │   ├── deflate.c
│   │   │   │   │   │   ├── deflate.h
│   │   │   │   │   │   ├── gzio.c
│   │   │   │   │   │   ├── infblock.c
│   │   │   │   │   │   ├── infblock.h
│   │   │   │   │   │   ├── infcodes.c
│   │   │   │   │   │   ├── infcodes.h
│   │   │   │   │   │   ├── inffast.c
│   │   │   │   │   │   ├── inffast.h
│   │   │   │   │   │   ├── inffixed.h
│   │   │   │   │   │   ├── inflate.c
│   │   │   │   │   │   ├── inftrees.c
│   │   │   │   │   │   ├── inftrees.h
│   │   │   │   │   │   ├── infutil.c
│   │   │   │   │   │   ├── infutil.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── office.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── trees.c
│   │   │   │   │   │   ├── trees.h
│   │   │   │   │   │   ├── uncompr.c
│   │   │   │   │   │   ├── zconf.h
│   │   │   │   │   │   ├── zlib.h
│   │   │   │   │   │   ├── zutil.c
│   │   │   │   │   │   └── zutil.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── pngcodec.cpp
│   │   │   │   │   ├── pngcodec.hpp
│   │   │   │   │   ├── pngdecoder.cpp
│   │   │   │   │   ├── pngencoder.cpp
│   │   │   │   │   ├── pngnoncrit.cpp
│   │   │   │   │   └── pngnoncrit.hpp
│   │   │   │   ├── wmf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── wmfcodec.cpp
│   │   │   │   │   ├── wmfcodec.hpp
│   │   │   │   │   └── wmfdecoder.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── gdipimg.doc
│   │   │   │   ├── imaging.doc
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── sources.inc
│   │   │   │   └── testing.txt
│   │   │   ├── render/
│   │   │   │   ├── aaline.cpp
│   │   │   │   ├── aarasterizer.cpp
│   │   │   │   ├── aarasterizer.hpp
│   │   │   │   ├── alphablender.cpp
│   │   │   │   ├── alphablender.hpp
│   │   │   │   ├── bicubic.cpp
│   │   │   │   ├── bicubic.hpp
│   │   │   │   ├── cpuspecificops.cpp
│   │   │   │   ├── cpuspecificops.hpp
│   │   │   │   ├── drawcachedbitmap.cpp
│   │   │   │   ├── drawimage.cpp
│   │   │   │   ├── formatconverter.cpp
│   │   │   │   ├── formatconverter.hpp
│   │   │   │   ├── gradientfill.cpp
│   │   │   │   ├── halftone.cpp
│   │   │   │   ├── httables.cpp
│   │   │   │   ├── httables.hpp
│   │   │   │   ├── line.cpp
│   │   │   │   ├── line.hpp
│   │   │   │   ├── lut_vgahash.bat
│   │   │   │   ├── makefile
│   │   │   │   ├── nearestneighbor.cpp
│   │   │   │   ├── nearestneighbor.hpp
│   │   │   │   ├── output.hpp
│   │   │   │   ├── palettemap.cpp
│   │   │   │   ├── palettemap.hpp
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── scan.cpp
│   │   │   │   ├── scan.hpp
│   │   │   │   ├── scandci.cpp
│   │   │   │   ├── scandib.cpp
│   │   │   │   ├── scandib.hpp
│   │   │   │   ├── scanoperation.cpp
│   │   │   │   ├── scanoperation.hpp
│   │   │   │   ├── scanoperationinternal.hpp
│   │   │   │   ├── soalphamultiply.cpp
│   │   │   │   ├── soblend.cpp
│   │   │   │   ├── soconvert.cpp
│   │   │   │   ├── socopy.cpp
│   │   │   │   ├── soctblend.cpp
│   │   │   │   ├── sodither.cpp
│   │   │   │   ├── sodither.inc
│   │   │   │   ├── sogammaconvert.cpp
│   │   │   │   ├── sohalftone.cpp
│   │   │   │   ├── solidfill.cpp
│   │   │   │   ├── soquantize.cpp
│   │   │   │   ├── soreadrmw.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── sowritermw.cpp
│   │   │   │   ├── srgb.cpp
│   │   │   │   ├── srgb.hpp
│   │   │   │   ├── stretch.cpp
│   │   │   │   ├── stretch.hpp
│   │   │   │   ├── stretch.inc
│   │   │   │   ├── texturefill.cpp
│   │   │   │   ├── vgahash.cpp
│   │   │   │   └── vgahash.hpp
│   │   │   ├── runtime/
│   │   │   │   ├── office/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── standalone/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── autopointers.hpp
│   │   │   │   ├── basetypes.hpp
│   │   │   │   ├── critsec.cpp
│   │   │   │   ├── critsec.hpp
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── enums.hpp
│   │   │   │   ├── fix.hpp
│   │   │   │   ├── lockable.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mem.cpp
│   │   │   │   ├── mem.h
│   │   │   │   ├── osinfo.cpp
│   │   │   │   ├── osinfo.hpp
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── real.cpp
│   │   │   │   ├── real.hpp
│   │   │   │   ├── runtime.cpp
│   │   │   │   ├── runtime.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── tags.h
│   │   │   │   ├── unicode.cpp
│   │   │   │   └── unicode.hpp
│   │   │   ├── sp1_policy_1.0/
│   │   │   │   ├── gdiplus.manifest
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── staticlib/
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── staticflat.h
│   │   │   │   └── staticflatapi.cpp
│   │   │   ├── text/
│   │   │   │   ├── imager/
│   │   │   │   │   ├── bidianalysis.cpp
│   │   │   │   │   ├── bidianalysis.hpp
│   │   │   │   │   ├── break.hpp
│   │   │   │   │   ├── builtline.cpp
│   │   │   │   │   ├── builtline.hpp
│   │   │   │   │   ├── cmap.cpp
│   │   │   │   │   ├── digitsubstitution.cpp
│   │   │   │   │   ├── digitsubstitution.hpp
│   │   │   │   │   ├── driverstringimager.cpp
│   │   │   │   │   ├── fasttext.cpp
│   │   │   │   │   ├── flip.hpp
│   │   │   │   │   ├── fulltextimager.cpp
│   │   │   │   │   ├── glyphplacement.cpp
│   │   │   │   │   ├── glyphplacement.hpp
│   │   │   │   │   ├── hmtx.cpp
│   │   │   │   │   ├── imager.cpp
│   │   │   │   │   ├── imager.hpp
│   │   │   │   │   ├── item.hpp
│   │   │   │   │   ├── itemizer.cpp
│   │   │   │   │   ├── lineservicescallbacks.cpp
│   │   │   │   │   ├── lineservicesowner.cpp
│   │   │   │   │   ├── lineservicesowner.hpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── paragraph.hpp
│   │   │   │   │   ├── precomp.hpp
│   │   │   │   │   ├── run.hpp
│   │   │   │   │   ├── simpletextimager.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── span.cpp
│   │   │   │   │   ├── span.hpp
│   │   │   │   │   └── splittransform.cpp
│   │   │   │   ├── inc/
│   │   │   │   │   ├── brkclass.hxx
│   │   │   │   │   ├── dwchar.hxx
│   │   │   │   │   ├── otlcbdef.h
│   │   │   │   │   ├── otllib.h
│   │   │   │   │   ├── otltypes.h
│   │   │   │   │   ├── otltypes.inl
│   │   │   │   │   ├── secondaryclassification.hpp
│   │   │   │   │   ├── text_rt.h
│   │   │   │   │   ├── unidir.hxx
│   │   │   │   │   ├── unipart.hxx
│   │   │   │   │   └── usp_dbg.hxx
│   │   │   │   ├── otls/
│   │   │   │   │   ├── gpotls/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── pch.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── otls/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── pch.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── altersub.cpp
│   │   │   │   │   ├── altersub.h
│   │   │   │   │   ├── apply.cpp
│   │   │   │   │   ├── apply.h
│   │   │   │   │   ├── base.cpp
│   │   │   │   │   ├── base.h
│   │   │   │   │   ├── chaining.cpp
│   │   │   │   │   ├── chaining.h
│   │   │   │   │   ├── classdef.cpp
│   │   │   │   │   ├── classdef.h
│   │   │   │   │   ├── common.cpp
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── common.inl
│   │   │   │   │   ├── context.cpp
│   │   │   │   │   ├── context.h
│   │   │   │   │   ├── coverage.cpp
│   │   │   │   │   ├── coverage.h
│   │   │   │   │   ├── cursipos.cpp
│   │   │   │   │   ├── cursipos.h
│   │   │   │   │   ├── device.cpp
│   │   │   │   │   ├── device.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── extension.h
│   │   │   │   │   ├── features.cpp
│   │   │   │   │   ├── features.h
│   │   │   │   │   ├── gdef.cpp
│   │   │   │   │   ├── gdef.h
│   │   │   │   │   ├── gpos.cpp
│   │   │   │   │   ├── gpos.h
│   │   │   │   │   ├── gsub.cpp
│   │   │   │   │   ├── gsub.h
│   │   │   │   │   ├── ligasub.cpp
│   │   │   │   │   ├── ligasub.h
│   │   │   │   │   ├── lookups.h
│   │   │   │   │   ├── measure.cpp
│   │   │   │   │   ├── measure.h
│   │   │   │   │   ├── mkbaspos.cpp
│   │   │   │   │   ├── mkbaspos.h
│   │   │   │   │   ├── mkligpos.cpp
│   │   │   │   │   ├── mkligpos.h
│   │   │   │   │   ├── mkmkpos.cpp
│   │   │   │   │   ├── mkmkpos.h
│   │   │   │   │   ├── multisub.cpp
│   │   │   │   │   ├── multisub.h
│   │   │   │   │   ├── otllib.cpp
│   │   │   │   │   ├── otls.def
│   │   │   │   │   ├── pairpos.cpp
│   │   │   │   │   ├── pairpos.h
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── resource.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── scrilang.cpp
│   │   │   │   │   ├── scrilang.h
│   │   │   │   │   ├── singlpos.cpp
│   │   │   │   │   ├── singlpos.h
│   │   │   │   │   ├── singlsub.cpp
│   │   │   │   │   ├── singlsub.h
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── unilib/
│   │   │   │   │   ├── tools/
│   │   │   │   │   │   ├── breakclass_extract.pl
│   │   │   │   │   │   ├── dispatch.bat
│   │   │   │   │   │   ├── genall.bat
│   │   │   │   │   │   ├── linebreak.htm
│   │   │   │   │   │   ├── map.xls
│   │   │   │   │   │   ├── partsrc.htm
│   │   │   │   │   │   ├── unicodedata-latest.txt
│   │   │   │   │   │   ├── unicodedirection_extract.pl
│   │   │   │   │   │   ├── unicodedirection_maketable.pl
│   │   │   │   │   │   ├── unicodepartition_analyze.pl
│   │   │   │   │   │   ├── unicodepartition_extract.pl
│   │   │   │   │   │   ├── unicodepartition_makeheader.pl
│   │   │   │   │   │   ├── unicodepartition_maketables.pl
│   │   │   │   │   │   └── upright.pl
│   │   │   │   │   ├── classify.cxx
│   │   │   │   │   ├── linebreakclass.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mirror.cxx
│   │   │   │   │   ├── secondaryclassification.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── unidir.cxx
│   │   │   │   │   └── unipart.cxx
│   │   │   │   ├── dirs
│   │   │   │   └── sources.inc
│   │   │   ├── checkcrt.bat
│   │   │   ├── crtsearch.bat
│   │   │   └── dirs
│   │   ├── gpexts/
│   │   │   ├── extparse.cxx
│   │   │   ├── extparse.hxx
│   │   │   ├── gpexts.cxx
│   │   │   ├── gpexts.def
│   │   │   ├── gpexts.rc
│   │   │   ├── makefile
│   │   │   ├── precomp.hxx
│   │   │   └── sources
│   │   ├── privinc/
│   │   │   ├── imaging.h
│   │   │   ├── imgguids.h
│   │   │   └── pixelformats.h
│   │   ├── sdkinc/
│   │   │   ├── gdiplus.h
│   │   │   ├── gdiplusbase.h
│   │   │   ├── gdiplusbitmap.h
│   │   │   ├── gdiplusbrush.h
│   │   │   ├── gdipluscachedbitmap.h
│   │   │   ├── gdipluscolor.h
│   │   │   ├── gdipluscolormatrix.h
│   │   │   ├── gdiplusenums.h
│   │   │   ├── gdiplusflat.h
│   │   │   ├── gdiplusfont.h
│   │   │   ├── gdiplusfontcollection.h
│   │   │   ├── gdiplusfontfamily.h
│   │   │   ├── gdiplusgpstubs.h
│   │   │   ├── gdiplusgraphics.h
│   │   │   ├── gdiplusheaders.h
│   │   │   ├── gdiplusimageattributes.h
│   │   │   ├── gdiplusimagecodec.h
│   │   │   ├── gdiplusimaging.h
│   │   │   ├── gdiplusinit.h
│   │   │   ├── gdipluslinecaps.h
│   │   │   ├── gdiplusmatrix.h
│   │   │   ├── gdiplusmem.h
│   │   │   ├── gdiplusmetafile.h
│   │   │   ├── gdiplusmetaheader.h
│   │   │   ├── gdipluspath.h
│   │   │   ├── gdipluspen.h
│   │   │   ├── gdipluspixelformats.h
│   │   │   ├── gdiplusregion.h
│   │   │   ├── gdiplusstringformat.h
│   │   │   ├── gdiplustypes.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── test/
│   │   │   ├── 16bpp/
│   │   │   │   ├── 16bpp.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── wndstuff.cpp
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── anitest/
│   │   │   │   ├── anitest.cpp
│   │   │   │   ├── anitest.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── autotext/
│   │   │   │   ├── afxres.h
│   │   │   │   ├── autotext.cpp
│   │   │   │   ├── autotext.rc
│   │   │   │   ├── brush.cpp
│   │   │   │   ├── family.cpp
│   │   │   │   ├── format.cpp
│   │   │   │   ├── global.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── window.cpp
│   │   │   ├── comtest/
│   │   │   │   ├── combase.cpp
│   │   │   │   ├── combase.hpp
│   │   │   │   ├── comtest.cpp
│   │   │   │   ├── comtest.def
│   │   │   │   ├── comtest.h
│   │   │   │   ├── comtest.idl
│   │   │   │   ├── comtest_i.c
│   │   │   │   ├── helloworld.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── readme.txt
│   │   │   │   └── sources
│   │   │   ├── cortest/
│   │   │   │   ├── cortest.java
│   │   │   │   ├── makefile
│   │   │   │   ├── msg.java
│   │   │   │   ├── readme.txt
│   │   │   │   ├── win32.java
│   │   │   │   ├── wndclass.java
│   │   │   │   └── wndproc.java
│   │   │   ├── crop/
│   │   │   │   ├── crop.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cycloid/
│   │   │   │   ├── cycloid.cpp
│   │   │   │   ├── cycloid.hpp
│   │   │   │   ├── drawcycloid.cpp
│   │   │   │   ├── drawcycloid.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── manipulator.hpp
│   │   │   │   ├── message.hpp
│   │   │   │   ├── object.hpp
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── prime.cpp
│   │   │   │   ├── prime.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── wndstuff.cpp
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── dciperf/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── kni.asm
│   │   │   │   │   └── sources
│   │   │   │   ├── dciperf.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wndstuff.c
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── dlltest/
│   │   │   │   ├── andrew.bmp
│   │   │   │   ├── colors.bmp
│   │   │   │   ├── debug.h
│   │   │   │   ├── dlltest.cpp
│   │   │   │   ├── gio.jpg
│   │   │   │   ├── globe.wmf
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── winnt256.bmp
│   │   │   │   ├── wndstuff.cpp
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── drawimage/
│   │   │   │   ├── drawimage.cpp
│   │   │   │   ├── drawimage.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── winnt256.bmp
│   │   │   │   ├── wndstuff.cpp
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── driverhack/
│   │   │   │   ├── afxres.h
│   │   │   │   ├── cbanding.cpp
│   │   │   │   ├── cbanding.h
│   │   │   │   ├── cextra.cpp
│   │   │   │   ├── cextra.h
│   │   │   │   ├── cfunctest.cpp
│   │   │   │   ├── cfunctest.h
│   │   │   │   ├── chdc.cpp
│   │   │   │   ├── chdc.h
│   │   │   │   ├── chwnd.cpp
│   │   │   │   ├── chwnd.h
│   │   │   │   ├── coutput.cpp
│   │   │   │   ├── coutput.h
│   │   │   │   ├── cpaths.cpp
│   │   │   │   ├── cpaths.h
│   │   │   │   ├── cprimitive.cpp
│   │   │   │   ├── cprimitive.h
│   │   │   │   ├── cprinter.cpp
│   │   │   │   ├── cprinter.h
│   │   │   │   ├── cprinting.cpp
│   │   │   │   ├── cprinting.h
│   │   │   │   ├── csetting.cpp
│   │   │   │   ├── csetting.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── functest.rc
│   │   │   │   ├── global.h
│   │   │   │   ├── guid.c
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── marble3.bmp
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── emfdcode/
│   │   │   │   ├── emffiles/
│   │   │   │   │   ├── nt4/
│   │   │   │   │   │   ├── l_image001.emf
│   │   │   │   │   │   ├── l_image002.emf
│   │   │   │   │   │   ├── l_image003.emf
│   │   │   │   │   │   ├── l_image004.emf
│   │   │   │   │   │   ├── l_image005.emf
│   │   │   │   │   │   ├── l_image006.emf
│   │   │   │   │   │   ├── l_image007.emf
│   │   │   │   │   │   ├── l_image008.emf
│   │   │   │   │   │   ├── l_image009.emf
│   │   │   │   │   │   ├── l_image010.emf
│   │   │   │   │   │   ├── l_image011.emf
│   │   │   │   │   │   ├── l_image012.emf
│   │   │   │   │   │   ├── l_image013.emf
│   │   │   │   │   │   ├── l_image014.emf
│   │   │   │   │   │   ├── l_image015.emf
│   │   │   │   │   │   ├── l_image016.emf
│   │   │   │   │   │   ├── l_image017.emf
│   │   │   │   │   │   ├── p_image001.emf
│   │   │   │   │   │   ├── p_image002.emf
│   │   │   │   │   │   ├── p_image003.emf
│   │   │   │   │   │   ├── p_image004.emf
│   │   │   │   │   │   ├── p_image005.emf
│   │   │   │   │   │   ├── p_image006.emf
│   │   │   │   │   │   ├── p_image007.emf
│   │   │   │   │   │   ├── p_image008.emf
│   │   │   │   │   │   ├── p_image009.emf
│   │   │   │   │   │   └── p_image010.emf
│   │   │   │   │   ├── win95/
│   │   │   │   │   │   ├── l_image001.emf
│   │   │   │   │   │   ├── l_image002.emf
│   │   │   │   │   │   ├── l_image003.emf
│   │   │   │   │   │   ├── l_image004.emf
│   │   │   │   │   │   ├── l_image005.emf
│   │   │   │   │   │   ├── l_image006.emf
│   │   │   │   │   │   ├── l_image007.emf
│   │   │   │   │   │   ├── l_image008.emf
│   │   │   │   │   │   ├── l_image009.emf
│   │   │   │   │   │   ├── l_image010.emf
│   │   │   │   │   │   ├── l_image011.emf
│   │   │   │   │   │   ├── l_image012.emf
│   │   │   │   │   │   ├── l_image013.emf
│   │   │   │   │   │   ├── l_image014.emf
│   │   │   │   │   │   ├── l_image015.emf
│   │   │   │   │   │   ├── l_image016.emf
│   │   │   │   │   │   ├── l_image017.emf
│   │   │   │   │   │   ├── p_image001.emf
│   │   │   │   │   │   ├── p_image002.emf
│   │   │   │   │   │   ├── p_image003.emf
│   │   │   │   │   │   ├── p_image004.emf
│   │   │   │   │   │   ├── p_image005.emf
│   │   │   │   │   │   ├── p_image006.emf
│   │   │   │   │   │   ├── p_image007.emf
│   │   │   │   │   │   ├── p_image008.emf
│   │   │   │   │   │   ├── p_image009.emf
│   │   │   │   │   │   └── p_image010.emf
│   │   │   │   │   ├── agree.emf
│   │   │   │   │   ├── balloon.emf
│   │   │   │   │   ├── bandaid.emf
│   │   │   │   │   ├── bird32.emf
│   │   │   │   │   ├── building.emf
│   │   │   │   │   ├── car.emf
│   │   │   │   │   ├── champgne.emf
│   │   │   │   │   ├── flower.emf
│   │   │   │   │   ├── hatecomp.emf
│   │   │   │   │   ├── sailboat.emf
│   │   │   │   │   ├── tennis.emf
│   │   │   │   │   └── triumph.emf
│   │   │   │   ├── cmndlg.c
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── dibstream.hpp
│   │   │   │   ├── dlgproc.c
│   │   │   │   ├── global.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mfdcod32.c
│   │   │   │   ├── mfdcod32.h
│   │   │   │   ├── mfdcod32.rc
│   │   │   │   ├── mydata.hpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── wmf.ico
│   │   │   │   ├── wmfmeta.cpp
│   │   │   │   ├── wmfprint.c
│   │   │   │   └── wmfprint.cpp
│   │   │   ├── fonttest/
│   │   │   │   ├── fonttest.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── paper-4.bmp
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── winnt256.bmp
│   │   │   │   ├── wndstuff.cpp
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── fractal/
│   │   │   │   ├── afxres.h
│   │   │   │   ├── app.ico
│   │   │   │   ├── gdipscsave.cpp
│   │   │   │   ├── gdipscsave.def
│   │   │   │   ├── gdipscsave.h
│   │   │   │   ├── gdipscsv.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── frametest/
│   │   │   │   ├── frametest.cpp
│   │   │   │   ├── frametest.h
│   │   │   │   ├── frametest.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── winutil.cpp
│   │   │   ├── functest/
│   │   │   │   ├── printtest/
│   │   │   │   │   ├── cbackprinting.cpp
│   │   │   │   │   ├── cbackprinting.h
│   │   │   │   │   ├── cextra.cpp
│   │   │   │   │   ├── cprintbitmap.cpp
│   │   │   │   │   ├── cprintbitmap.h
│   │   │   │   │   ├── cprinting.cpp
│   │   │   │   │   ├── cprinting.h
│   │   │   │   │   ├── cprinttext.cpp
│   │   │   │   │   ├── cprinttext.h
│   │   │   │   │   ├── cprivateprinting.cpp
│   │   │   │   │   ├── cprivateprinting.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── marble1.jpg
│   │   │   │   │   ├── marble2.jpg
│   │   │   │   │   ├── marble3.bmp
│   │   │   │   │   └── sources
│   │   │   │   ├── afxres.h
│   │   │   │   ├── app.ico
│   │   │   │   ├── cantialias.cpp
│   │   │   │   ├── cantialias.h
│   │   │   │   ├── cbitmap.cpp
│   │   │   │   ├── cbitmap.h
│   │   │   │   ├── cbitmaps.cpp
│   │   │   │   ├── cbitmaps.h
│   │   │   │   ├── cbkgradient.cpp
│   │   │   │   ├── cbkgradient.h
│   │   │   │   ├── ccachedbitmap.cpp
│   │   │   │   ├── ccachedbitmap.h
│   │   │   │   ├── cchecker.cpp
│   │   │   │   ├── cchecker.h
│   │   │   │   ├── ccompoundlines.cpp
│   │   │   │   ├── ccompoundlines.h
│   │   │   │   ├── ccontainer.cpp
│   │   │   │   ├── ccontainer.h
│   │   │   │   ├── ccontainerclip.cpp
│   │   │   │   ├── ccontainerclip.h
│   │   │   │   ├── cdash.cpp
│   │   │   │   ├── cdash.hpp
│   │   │   │   ├── cdashes.cpp
│   │   │   │   ├── cdashes.h
│   │   │   │   ├── cdib.cpp
│   │   │   │   ├── cdib.h
│   │   │   │   ├── cdirect3d.cpp
│   │   │   │   ├── cdirect3d.h
│   │   │   │   ├── cextra.cpp
│   │   │   │   ├── cextra.h
│   │   │   │   ├── cfile.cpp
│   │   │   │   ├── cfile.h
│   │   │   │   ├── cfillmode.cpp
│   │   │   │   ├── cfillmode.h
│   │   │   │   ├── cfunctest.cpp
│   │   │   │   ├── cfunctest.h
│   │   │   │   ├── cgradients.cpp
│   │   │   │   ├── cgradients.h
│   │   │   │   ├── chalfpixel.cpp
│   │   │   │   ├── chalfpixel.h
│   │   │   │   ├── chalftone.cpp
│   │   │   │   ├── chalftone.h
│   │   │   │   ├── chatch.cpp
│   │   │   │   ├── chatch.h
│   │   │   │   ├── chdc.cpp
│   │   │   │   ├── chdc.h
│   │   │   │   ├── chwnd.cpp
│   │   │   │   ├── chwnd.h
│   │   │   │   ├── cimaging.cpp
│   │   │   │   ├── cimaging.h
│   │   │   │   ├── cinsetlines.cpp
│   │   │   │   ├── cinsetlines.h
│   │   │   │   ├── clines.cpp
│   │   │   │   ├── clines.hpp
│   │   │   │   ├── cmetafile.cpp
│   │   │   │   ├── cmetafile.h
│   │   │   │   ├── cmixedobjects.cpp
│   │   │   │   ├── cmixedobjects.h
│   │   │   │   ├── coutput.cpp
│   │   │   │   ├── coutput.h
│   │   │   │   ├── cpathgradient.cpp
│   │   │   │   ├── cpathgradient.hpp
│   │   │   │   ├── cpaths.cpp
│   │   │   │   ├── cpaths.h
│   │   │   │   ├── cpolygons.cpp
│   │   │   │   ├── cpolygons.h
│   │   │   │   ├── cprimitive.cpp
│   │   │   │   ├── cprimitive.h
│   │   │   │   ├── cprimitives.cpp
│   │   │   │   ├── cprimitives.h
│   │   │   │   ├── cprinter.cpp
│   │   │   │   ├── cprinter.h
│   │   │   │   ├── cprinting.cpp
│   │   │   │   ├── cprinting.h
│   │   │   │   ├── cquality.cpp
│   │   │   │   ├── cquality.h
│   │   │   │   ├── creadwrite.cpp
│   │   │   │   ├── creadwrite.h
│   │   │   │   ├── crecolor.cpp
│   │   │   │   ├── crecolor.h
│   │   │   │   ├── cregions.cpp
│   │   │   │   ├── cregions.h
│   │   │   │   ├── cregression.cpp
│   │   │   │   ├── cregression.h
│   │   │   │   ├── crotate.cpp
│   │   │   │   ├── crotate.h
│   │   │   │   ├── csetting.cpp
│   │   │   │   ├── csetting.h
│   │   │   │   ├── csourcecopy.cpp
│   │   │   │   ├── csourcecopy.h
│   │   │   │   ├── csystemcolor.cpp
│   │   │   │   ├── csystemcolor.h
│   │   │   │   ├── ctext.cpp
│   │   │   │   ├── ctext.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── functest.dsp
│   │   │   │   ├── functest.rc
│   │   │   │   ├── global.h
│   │   │   │   ├── guid.c
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── gdiptest/
│   │   │   │   ├── harness/
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── debug.h
│   │   │   │   ├── dynarray.hpp
│   │   │   │   ├── dynarrayimpl.cpp
│   │   │   │   ├── dynarrayimpl.hpp
│   │   │   │   ├── gdipbrush.cpp
│   │   │   │   ├── gdipbrush.hpp
│   │   │   │   ├── gdipclip.cpp
│   │   │   │   ├── gdipclip.h
│   │   │   │   ├── gdipdraw.cpp
│   │   │   │   ├── gdipdraw.h
│   │   │   │   ├── gdipoutput.cpp
│   │   │   │   ├── gdipoutput.hpp
│   │   │   │   ├── gdippen.cpp
│   │   │   │   ├── gdippen.hpp
│   │   │   │   ├── gdipshape.cpp
│   │   │   │   ├── gdipshape.hpp
│   │   │   │   ├── gdiptest.cpp
│   │   │   │   ├── gdiptest.dsp
│   │   │   │   ├── gdiptest.exe
│   │   │   │   ├── gdiptest.h
│   │   │   │   ├── gdiptest.ico
│   │   │   │   ├── gdiptest.rc
│   │   │   │   ├── gdiputils.cpp
│   │   │   │   ├── gdiputils.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── small.ico
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── test.cpp
│   │   │   ├── gpbvt/
│   │   │   │   ├── gpbvt.cmd
│   │   │   │   ├── gpdev.scr
│   │   │   │   ├── ntlog.dll
│   │   │   │   ├── testrunner.cmd
│   │   │   │   └── tests.ini
│   │   │   ├── gpcfm/
│   │   │   │   ├── conform/
│   │   │   │   │   ├── brushtst.cxx
│   │   │   │   │   ├── brushtst.hxx
│   │   │   │   │   ├── gradienttst.cxx
│   │   │   │   │   ├── gradienttst.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pentst.cxx
│   │   │   │   │   ├── pentst.hxx
│   │   │   │   │   ├── regiontst.cxx
│   │   │   │   │   ├── regiontst.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── test.cxx
│   │   │   │   │   ├── test.hxx
│   │   │   │   │   ├── tsterror.hxx
│   │   │   │   │   ├── xformtst.cxx
│   │   │   │   │   └── xformtst.hxx
│   │   │   │   ├── engine/
│   │   │   │   │   ├── debug.cxx
│   │   │   │   │   ├── driver.cxx
│   │   │   │   │   ├── driver.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── report.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   ├── common.hxx
│   │   │   │   │   ├── debug.hxx
│   │   │   │   │   ├── environ.hxx
│   │   │   │   │   ├── epsilon.hxx
│   │   │   │   │   ├── report.hxx
│   │   │   │   │   ├── test.hxx
│   │   │   │   │   └── tsterror.hxx
│   │   │   │   ├── scr/
│   │   │   │   │   └── gpcfm.scr
│   │   │   │   ├── dirs
│   │   │   │   └── readme.txt
│   │   │   ├── gradient/
│   │   │   │   ├── debug.h
│   │   │   │   ├── gradient.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wndstuff.cpp
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── imgdiff/
│   │   │   │   ├── imgdiff.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── imgtest/
│   │   │   │   ├── imgtest.cpp
│   │   │   │   ├── imgtest.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── rsrc.h
│   │   │   │   └── sources
│   │   │   ├── libtest/
│   │   │   │   ├── debug.h
│   │   │   │   ├── libtest.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── winnt256.bmp
│   │   │   │   ├── wndstuff.cpp
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── moo/
│   │   │   │   ├── makefile
│   │   │   │   ├── moo.cxx
│   │   │   │   └── sources
│   │   │   ├── multithread/
│   │   │   │   ├── makefile
│   │   │   │   ├── multithread.cpp
│   │   │   │   ├── precomp.hpp
│   │   │   │   └── sources
│   │   │   ├── pathtest/
│   │   │   │   ├── makefile
│   │   │   │   ├── mycomputer.jpg
│   │   │   │   ├── pathtest.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── wndstuff.cpp
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── perftest/
│   │   │   │   ├── afxres.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── icecap.ini
│   │   │   │   ├── makefile
│   │   │   │   ├── perfdraw.cpp
│   │   │   │   ├── perffill.cpp
│   │   │   │   ├── perfimage.cpp
│   │   │   │   ├── perfother.cpp
│   │   │   │   ├── perfreport.cpp
│   │   │   │   ├── perfsuite.cpp
│   │   │   │   ├── perftest.cpp
│   │   │   │   ├── perftest.h
│   │   │   │   ├── perftest.rc
│   │   │   │   ├── perftext.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── winnt256.bmp
│   │   │   ├── polytest/
│   │   │   │   ├── debug.h
│   │   │   │   ├── makefile
│   │   │   │   ├── polytest.ico
│   │   │   │   ├── sources
│   │   │   │   ├── winnt256.bmp
│   │   │   │   ├── wndstuff.cpp
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── pseudotest/
│   │   │   │   ├── afxres.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pseudotest.rc
│   │   │   │   ├── sources
│   │   │   │   └── test.cpp
│   │   │   ├── quadtest/
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hpp
│   │   │   │   ├── quadtest.cpp
│   │   │   │   ├── quadtest.rc
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── reversi/
│   │   │   │   ├── blank.cur
│   │   │   │   ├── makefile
│   │   │   │   ├── res.rc
│   │   │   │   ├── rev.cpp
│   │   │   │   ├── reversi.cpp
│   │   │   │   ├── reversi.def
│   │   │   │   ├── reversi.dlg
│   │   │   │   ├── reversi.h
│   │   │   │   ├── reversi.ico
│   │   │   │   ├── reversi_gdi.exe
│   │   │   │   └── sources
│   │   │   ├── samples/
│   │   │   │   ├── shapes/
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── shapes.cpp
│   │   │   │   │   ├── shapes.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── test.cpp
│   │   │   │   │   ├── texture.bmp
│   │   │   │   │   ├── wndstuff.cpp
│   │   │   │   │   ├── wndstuff.h
│   │   │   │   │   └── wndstuff.rc
│   │   │   │   └── dirs
│   │   │   ├── simpletest/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── test.cpp
│   │   │   ├── simpsons/
│   │   │   │   ├── i386/
│   │   │   │   │   └── simpref.exe
│   │   │   │   ├── res/
│   │   │   │   │   ├── simpdoc.ico
│   │   │   │   │   ├── simpsons.ico
│   │   │   │   │   └── simpsons.rc2
│   │   │   │   ├── blt.cpp
│   │   │   │   ├── blt.h
│   │   │   │   ├── ddhelper.cpp
│   │   │   │   ├── ddhelper.h
│   │   │   │   ├── dxtpriv.h
│   │   │   │   ├── dxtransp.h
│   │   │   │   ├── dxtranspguid.h
│   │   │   │   ├── guids.c
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── master.mak
│   │   │   │   ├── mdmutils.cpp
│   │   │   │   ├── mdmutils.h
│   │   │   │   ├── palmap.cpp
│   │   │   │   ├── palmap.h
│   │   │   │   ├── parse.cpp
│   │   │   │   ├── parse.h
│   │   │   │   ├── pixinfo.cpp
│   │   │   │   ├── pixinfo.h
│   │   │   │   ├── point.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── simpdoc.cpp
│   │   │   │   ├── simpdoc.h
│   │   │   │   ├── simpsons.ai
│   │   │   │   ├── simpsons.cpp
│   │   │   │   ├── simpsons.dsp
│   │   │   │   ├── simpsons.h
│   │   │   │   ├── simpsons.rc
│   │   │   │   ├── simpview.cpp
│   │   │   │   ├── simpview.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── test3.ai
│   │   │   │   ├── test4.ai
│   │   │   │   ├── typetest.ai
│   │   │   │   ├── vecmath.cpp
│   │   │   │   └── vecmath.h
│   │   │   ├── texttest/
│   │   │   │   ├── afxres.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── dspdraws.cpp
│   │   │   │   ├── dspdriver.cpp
│   │   │   │   ├── dspfamly.cpp
│   │   │   │   ├── dspgdi.cpp
│   │   │   │   ├── dspglyph.cpp
│   │   │   │   ├── dsplogcl.cpp
│   │   │   │   ├── dspmetric.cpp
│   │   │   │   ├── dsppath.cpp
│   │   │   │   ├── dspperf.cpp
│   │   │   │   ├── dspscaling.cpp
│   │   │   │   ├── edit.cpp
│   │   │   │   ├── global.h
│   │   │   │   ├── initial.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── metrics.txt
│   │   │   │   ├── multilingual.txt
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── readprofile.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── settings.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── style.cpp
│   │   │   │   ├── text.cpp
│   │   │   │   ├── texttest.cpp
│   │   │   │   ├── texttest.ini
│   │   │   │   ├── texttest.rc
│   │   │   │   └── textwnd.cpp
│   │   │   ├── thumbtst/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── thumbtst.cpp
│   │   │   │   └── thumbtst.rc
│   │   │   ├── warpdemo/
│   │   │   │   ├── makefile
│   │   │   │   ├── mesh.cxx
│   │   │   │   ├── mesh.hxx
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resample.cxx
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── warpdemo.cxx
│   │   │   │   ├── warpdemo.hxx
│   │   │   │   └── warpdemo.rc
│   │   │   ├── dirs
│   │   │   ├── gpinit.cpp
│   │   │   ├── gpinit.h
│   │   │   └── gpinit.inc
│   │   ├── tools/
│   │   │   ├── memcounter/
│   │   │   │   ├── icecap.ini
│   │   │   │   ├── makefile
│   │   │   │   ├── memcounter.cpp
│   │   │   │   ├── memcounter.def
│   │   │   │   ├── memcounter.h
│   │   │   │   └── sources
│   │   │   ├── newcomer/
│   │   │   │   ├── corenv.cmd
│   │   │   │   └── readme.doc
│   │   │   ├── office/
│   │   │   │   ├── excellite.bat
│   │   │   │   ├── lrepro.bat
│   │   │   │   ├── msolink.bat
│   │   │   │   ├── officelite.bat
│   │   │   │   ├── pptlite.bat
│   │   │   │   └── wordlite.bat
│   │   │   ├── stylechecker/
│   │   │   │   ├── parens.pl
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sortdic.bat
│   │   │   │   ├── spelling.pl
│   │   │   │   ├── style.bat
│   │   │   │   └── style.dic
│   │   │   ├── aliases.pri
│   │   │   ├── copybuild.bat
│   │   │   ├── copycl.bat
│   │   │   ├── createcr.bat
│   │   │   ├── diffmonitors.bat
│   │   │   ├── dobuild.bat
│   │   │   ├── finda.bat
│   │   │   ├── gppick.bat
│   │   │   ├── gppickmem.bat
│   │   │   ├── gpunpick.bat
│   │   │   ├── magnify.exe
│   │   │   ├── newfile.bat
│   │   │   └── pr.exe
│   │   ├── dirs
│   │   ├── killfile.txt
│   │   └── sources.inc
│   ├── rcml/
│   │   ├── rcharness/
│   │   │   ├── rcharness.dsw
│   │   │   ├── rcharness.ncb
│   │   │   └── rcharness.opt
│   │   ├── rcml/
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dialogrenderer.cpp
│   │   │   ├── dialogrenderer.h
│   │   │   ├── dlg.cpp
│   │   │   ├── dlg.h
│   │   │   ├── dlldata.c
│   │   │   ├── edge.cpp
│   │   │   ├── edge.h
│   │   │   ├── enumcontrols.cpp
│   │   │   ├── enumcontrols.h
│   │   │   ├── eventlog.cpp
│   │   │   ├── eventlog.h
│   │   │   ├── filestream.h
│   │   │   ├── fonts.cpp
│   │   │   ├── fonts.h
│   │   │   ├── image.cpp
│   │   │   ├── image.h
│   │   │   ├── list.cpp
│   │   │   ├── list.h
│   │   │   ├── parentinfo.cpp
│   │   │   ├── parentinfo.h
│   │   │   ├── persctl.cpp
│   │   │   ├── persctl.h
│   │   │   ├── quickref.h
│   │   │   ├── quickref.inl
│   │   │   ├── rcml.cpp
│   │   │   ├── rcml.dsp
│   │   │   ├── rcml.dsw
│   │   │   ├── rcml.h
│   │   │   ├── rcml.idl
│   │   │   ├── rcml.ncb
│   │   │   ├── rcml.opt
│   │   │   ├── rcml.plg
│   │   │   ├── rcml_i.c
│   │   │   ├── rcml_p.c
│   │   │   ├── rcmlloader.cpp
│   │   │   ├── rcmlloader.h
│   │   │   ├── rcmlpub.h
│   │   │   ├── rcmlxml.ico
│   │   │   ├── renderdlg.cpp
│   │   │   ├── renderdlg.h
│   │   │   ├── resizedlg.cpp
│   │   │   ├── resizedlg.h
│   │   │   ├── resource.h
│   │   │   ├── resources.rc
│   │   │   ├── shlwapi.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── stringproperty.cpp
│   │   │   ├── stringproperty.h
│   │   │   ├── strings.cpp
│   │   │   ├── uiparser.cpp
│   │   │   ├── uiparser.h
│   │   │   ├── unknown.h
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── uuid.lib
│   │   │   ├── win32dlg.cpp
│   │   │   ├── win32dlg.h
│   │   │   ├── win32sheet.cpp
│   │   │   ├── win32sheet.h
│   │   │   ├── xmlbutton.cpp
│   │   │   ├── xmlbutton.h
│   │   │   ├── xmlcaption.cpp
│   │   │   ├── xmlcaption.h
│   │   │   ├── xmlcombo.cpp
│   │   │   ├── xmlcombo.h
│   │   │   ├── xmlcontrol.cpp
│   │   │   ├── xmlcontrol.h
│   │   │   ├── xmldlg.cpp
│   │   │   ├── xmldlg.h
│   │   │   ├── xmledit.cpp
│   │   │   ├── xmledit.h
│   │   │   ├── xmlformoptions.cpp
│   │   │   ├── xmlformoptions.h
│   │   │   ├── xmlforms.cpp
│   │   │   ├── xmlforms.h
│   │   │   ├── xmlhelp.cpp
│   │   │   ├── xmlhelp.h
│   │   │   ├── xmlimage.cpp
│   │   │   ├── xmlimage.h
│   │   │   ├── xmlitem.cpp
│   │   │   ├── xmlitem.h
│   │   │   ├── xmllabel.cpp
│   │   │   ├── xmllabel.h
│   │   │   ├── xmllayout.cpp
│   │   │   ├── xmllayout.h
│   │   │   ├── xmllistbox.cpp
│   │   │   ├── xmllistbox.h
│   │   │   ├── xmllistview.cpp
│   │   │   ├── xmllistview.h
│   │   │   ├── xmllocation.cpp
│   │   │   ├── xmllocation.h
│   │   │   ├── xmllog.cpp
│   │   │   ├── xmllog.h
│   │   │   ├── xmlnode.cpp
│   │   │   ├── xmlnode.h
│   │   │   ├── xmlnodefactory.cpp
│   │   │   ├── xmlnodefactory.h
│   │   │   ├── xmlnodefactory.inl
│   │   │   ├── xmlpager.cpp
│   │   │   ├── xmlpager.h
│   │   │   ├── xmlparser.h
│   │   │   ├── xmlprogress.cpp
│   │   │   ├── xmlprogress.h
│   │   │   ├── xmlrcml.cpp
│   │   │   ├── xmlrcml.h
│   │   │   ├── xmlrect.cpp
│   │   │   ├── xmlrect.h
│   │   │   ├── xmlscrollbar.cpp
│   │   │   ├── xmlscrollbar.h
│   │   │   ├── xmlslider.cpp
│   │   │   ├── xmlslider.h
│   │   │   ├── xmlspinner.cpp
│   │   │   ├── xmlspinner.h
│   │   │   ├── xmlstringtable.cpp
│   │   │   ├── xmlstringtable.h
│   │   │   ├── xmlstyle.cpp
│   │   │   ├── xmlstyle.h
│   │   │   ├── xmltreeview.cpp
│   │   │   ├── xmltreeview.h
│   │   │   ├── xmlwin32.cpp
│   │   │   └── xmlwin32.h
│   │   ├── rcmlex/
│   │   │   ├── appsvcs/
│   │   │   │   ├── appservices.cpp
│   │   │   │   ├── appservices.h
│   │   │   │   ├── appsvcs.dsp
│   │   │   │   ├── appsvcs.dsw
│   │   │   │   ├── appsvcs.ncb
│   │   │   │   ├── appsvcs.opt
│   │   │   │   ├── appsvcs.plg
│   │   │   │   ├── dwin32.reg
│   │   │   │   ├── rcmlpersist.cpp
│   │   │   │   ├── rcmlpersist.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── stringproperty.cpp
│   │   │   │   ├── stringproperty.h
│   │   │   │   ├── unknown.h
│   │   │   │   ├── utils.cpp
│   │   │   │   ├── utils.h
│   │   │   │   ├── wbemcli.h
│   │   │   │   ├── wbemcli.idl
│   │   │   │   ├── wbemuuid.lib
│   │   │   │   ├── wmi.cpp
│   │   │   │   └── wmi.h
│   │   │   ├── cicero/
│   │   │   │   ├── applaunch/
│   │   │   │   │   ├── applaunch.cpp
│   │   │   │   │   ├── applaunch.dsp
│   │   │   │   │   ├── applaunch.dsw
│   │   │   │   │   ├── applaunch.ncb
│   │   │   │   │   ├── applaunch.opt
│   │   │   │   │   ├── applaunch.plg
│   │   │   │   │   ├── applauncher.xml
│   │   │   │   │   ├── appservices.h
│   │   │   │   │   ├── basesapi.cpp
│   │   │   │   │   ├── basesapi.h
│   │   │   │   │   ├── basetsd.h
│   │   │   │   │   ├── cmdline.h
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── dumptocfg.cpp
│   │   │   │   │   ├── dumptocfg.h
│   │   │   │   │   ├── literaltest.xml
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sample.xml
│   │   │   │   │   ├── sapilaunch.cpp
│   │   │   │   │   ├── sapilaunch.h
│   │   │   │   │   ├── simpleloader.cpp
│   │   │   │   │   ├── simpleloader.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── uuid.lib
│   │   │   │   ├── customxml/
│   │   │   │   │   ├── font (431x319).rcml
│   │   │   │   │   ├── ieframe.rcml
│   │   │   │   │   ├── numbers.xml
│   │   │   │   │   └── wordpadclass.rcml
│   │   │   │   ├── sapixml/
│   │   │   │   │   ├── buttons.xml
│   │   │   │   │   ├── buttsyn.xml
│   │   │   │   │   └── price.xml
│   │   │   │   ├── about.xml
│   │   │   │   ├── appservices.cpp
│   │   │   │   ├── appservices.h
│   │   │   │   ├── basesapi.cpp
│   │   │   │   ├── basesapi.h
│   │   │   │   ├── buttons.xml
│   │   │   │   ├── buttsyn.xml
│   │   │   │   ├── buysell.xml
│   │   │   │   ├── cfg_resources.aps
│   │   │   │   ├── cfg_resources.rc
│   │   │   │   ├── cicero.dsp
│   │   │   │   ├── cicero.dsw
│   │   │   │   ├── cicero.ncb
│   │   │   │   ├── cicero.opt
│   │   │   │   ├── cicero.plg
│   │   │   │   ├── cicerodemo.reg
│   │   │   │   ├── ciceroex.reg
│   │   │   │   ├── coffee.xml
│   │   │   │   ├── commission.xml
│   │   │   │   ├── date.cpp
│   │   │   │   ├── date.h
│   │   │   │   ├── date.xml
│   │   │   │   ├── effects.rcml
│   │   │   │   ├── elements.h
│   │   │   │   ├── externalcfg.cpp
│   │   │   │   ├── externalcfg.h
│   │   │   │   ├── filestream.h
│   │   │   │   ├── fontname.xml
│   │   │   │   ├── fontname.xml2
│   │   │   │   ├── fontpicker.rcml
│   │   │   │   ├── fontstyle.xml
│   │   │   │   ├── investor.rcml
│   │   │   │   ├── list.cpp
│   │   │   │   ├── list.h
│   │   │   │   ├── localdrop.cmd
│   │   │   │   ├── namespaces.rcml
│   │   │   │   ├── old-price.xml
│   │   │   │   ├── pointsize.xml
│   │   │   │   ├── price.xml
│   │   │   │   ├── quantity-.xml
│   │   │   │   ├── quantity.xml
│   │   │   │   ├── resource.h
│   │   │   │   ├── run.rcml
│   │   │   │   ├── simple.xml
│   │   │   │   ├── sol.xml
│   │   │   │   ├── spdebug.new
│   │   │   │   ├── sphelper.h
│   │   │   │   ├── sphelper.new
│   │   │   │   ├── ssaver.rcml
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── stringproperty.cpp
│   │   │   │   ├── stringproperty.h
│   │   │   │   ├── transactions.rcml
│   │   │   │   ├── unknown.h
│   │   │   │   ├── utils.cpp
│   │   │   │   ├── utils.h
│   │   │   │   ├── value.cpp
│   │   │   │   ├── value.h
│   │   │   │   ├── xmlcommand.cpp
│   │   │   │   ├── xmlcommand.h
│   │   │   │   ├── xmlfailure.cpp
│   │   │   │   ├── xmlfailure.h
│   │   │   │   ├── xmlsynonym.cpp
│   │   │   │   ├── xmlsynonym.h
│   │   │   │   ├── xmlvoicecmd.cpp
│   │   │   │   └── xmlvoicecmd.h
│   │   │   └── speechhook/
│   │   │       ├── spchhk/
│   │   │       │   ├── debug.cpp
│   │   │       │   ├── debug.h
│   │   │       │   ├── rcmllistens.cpp
│   │   │       │   ├── rcmllistens.h
│   │   │       │   ├── readme.txt
│   │   │       │   ├── spchhk.cpp
│   │   │       │   ├── spchhk.dsp
│   │   │       │   ├── spchhk.plg
│   │   │       │   ├── stdafx.cpp
│   │   │       │   ├── stdafx.h
│   │   │       │   ├── thread.cpp
│   │   │       │   └── thread.h
│   │   │       ├── readme.txt
│   │   │       ├── spchhk.reg
│   │   │       ├── speechhook.cpp
│   │   │       ├── speechhook.dsp
│   │   │       ├── speechhook.dsw
│   │   │       ├── speechhook.ncb
│   │   │       ├── speechhook.opt
│   │   │       ├── speechhook.plg
│   │   │       ├── stdafx.cpp
│   │   │       └── stdafx.h
│   │   ├── rcmlgen/
│   │   │   ├── bitmap1.bmp
│   │   │   ├── chair.jpg
│   │   │   ├── cmdline.h
│   │   │   ├── controldumpers.cpp
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── download.avi
│   │   │   ├── dumpcache.cpp
│   │   │   ├── dumpcache.h
│   │   │   ├── fileencoder.cpp
│   │   │   ├── fileencoder.h
│   │   │   ├── filepicker.rcml
│   │   │   ├── filepicker.utf8
│   │   │   ├── filepicker_server.rcml
│   │   │   ├── fonts.cpp
│   │   │   ├── fonts.h
│   │   │   ├── help.rcml
│   │   │   ├── icon1.ico
│   │   │   ├── makefile
│   │   │   ├── msxml.exe
│   │   │   ├── namespaces.rcml
│   │   │   ├── rcml1.bin
│   │   │   ├── rcmlgen.cpp
│   │   │   ├── rcmlgen.dsp
│   │   │   ├── rcmlgen.dsw
│   │   │   ├── rcmlgen.h
│   │   │   ├── rcmlgen.ico
│   │   │   ├── rcmlgen.ncb
│   │   │   ├── rcmlgen.opt
│   │   │   ├── rcmlgen.plg
│   │   │   ├── rescontrol.cpp
│   │   │   ├── rescontrol.h
│   │   │   ├── resfile.cpp
│   │   │   ├── resfile.h
│   │   │   ├── resource.h
│   │   │   ├── resources.aps
│   │   │   ├── resources.clw
│   │   │   ├── resources.rc
│   │   │   ├── sources
│   │   │   ├── spy.cur
│   │   │   ├── spy.ico
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── update.bat
│   │   │   └── wmi.rcml
│   │   ├── rcmlsetup/
│   │   │   └── ieframe.rcml
│   │   ├── rcmlweb/
│   │   │   ├── cicero.htm
│   │   │   ├── ciceroinstall.htm
│   │   │   ├── controlcfg.htm
│   │   │   ├── customers.htm
│   │   │   ├── default.htm
│   │   │   ├── developers.htm
│   │   │   ├── drops.htm
│   │   │   ├── examples.htm
│   │   │   ├── localizers.htm
│   │   │   ├── m0drop.htm
│   │   │   ├── meetings.htm
│   │   │   ├── msaa.htm
│   │   │   ├── mspaint.htm
│   │   │   ├── mspainthelp.htm
│   │   │   ├── prelimcontrolchanges.doc
│   │   │   ├── product.htm
│   │   │   ├── rcml 1.ppt
│   │   │   ├── rcml.css
│   │   │   ├── rcml_copy(1).css
│   │   │   ├── rcmlspec.htm
│   │   │   ├── rudeqa.htm
│   │   │   ├── scheduleupdate.htm
│   │   │   ├── schema.htm
│   │   │   ├── status.htm
│   │   │   ├── template.htm
│   │   │   ├── testapps.htm
│   │   │   ├── testschedule.doc
│   │   │   ├── tutorial.htm
│   │   │   ├── usered.htm
│   │   │   └── what_is_rcml.htm
│   │   ├── schema/
│   │   │   ├── drop.cmd
│   │   │   ├── newschema.xsl
│   │   │   ├── rcmlschema.xml
│   │   │   ├── schema.css
│   │   │   ├── schema.dsp
│   │   │   ├── schema.dsw
│   │   │   ├── schema.opt
│   │   │   ├── schema.plg
│   │   │   ├── schema.xsl
│   │   │   ├── win32rcml.xml
│   │   │   └── xdr-schema.xsl
│   │   ├── xmllib/
│   │   │   ├── core/
│   │   │   │   ├── base/
│   │   │   │   │   ├── _reference.cxx
│   │   │   │   │   └── _reference.hxx
│   │   │   │   └── util/
│   │   │   │       ├── _rawstack.cxx
│   │   │   │       ├── _rawstack.hxx
│   │   │   │       ├── chartype.cxx
│   │   │   │       └── chartype.hxx
│   │   │   ├── xml/
│   │   │   │   ├── tokenizer/
│   │   │   │   │   ├── encoder/
│   │   │   │   │   │   ├── charencoder.cxx
│   │   │   │   │   │   ├── charencoder.hxx
│   │   │   │   │   │   ├── codepage.h
│   │   │   │   │   │   ├── encodingstream.cxx
│   │   │   │   │   │   └── encodingstream.hxx
│   │   │   │   │   ├── parser/
│   │   │   │   │   │   ├── unknown.hxx
│   │   │   │   │   │   ├── xmlparser.cxx
│   │   │   │   │   │   ├── xmlparser.h
│   │   │   │   │   │   └── xmlparser.hxx
│   │   │   │   │   └── xmlparser.h
│   │   │   │   └── xmlstream/
│   │   │   │       ├── bufferedstream.cxx
│   │   │   │       ├── bufferedstream.hxx
│   │   │   │       ├── htmlent.cxx
│   │   │   │       ├── htmlent.hxx
│   │   │   │       ├── xmlstream.cxx
│   │   │   │       └── xmlstream.hxx
│   │   │   ├── rcml.bce
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── xmllib.dsp
│   │   │   ├── xmllib.dsw
│   │   │   ├── xmllib.opt
│   │   │   └── xmllib.plg
│   │   ├── csetup.cmd
│   │   ├── drop.cmd
│   │   ├── getgdip.cmd
│   │   ├── localdrop.cmd
│   │   ├── rcmlsdksetup.cache
│   │   ├── rcmlsdksetup.sln
│   │   ├── rcmlsdksetup.suo
│   │   ├── rcmlsdksetup.wip
│   │   └── webdrop.cmd
│   └── dirs
├── appcompat/
│   ├── ahui/
│   │   ├── ahui.cpp
│   │   ├── ahui.ico
│   │   ├── ahui.manifest
│   │   ├── ahui.rc
│   │   ├── ids.h
│   │   ├── makefile
│   │   └── sources
│   ├── apphelp/
│   │   ├── apphelp.def
│   │   ├── apphelp.h
│   │   ├── apphelp.rc
│   │   ├── check.c
│   │   ├── debug.c
│   │   ├── makefile
│   │   ├── match.c
│   │   ├── path.c
│   │   ├── persistlayers.c
│   │   └── sources
│   ├── appverifier/
│   │   ├── appverifier.cpp
│   │   ├── appverifier.ico
│   │   ├── appverifier.manifest
│   │   ├── appverifier.rc
│   │   ├── avutil.cpp
│   │   ├── avutil.h
│   │   ├── crash.h
│   │   ├── dbsupport.cpp
│   │   ├── dbsupport.h
│   │   ├── debugger.cpp
│   │   ├── debugger.h
│   │   ├── ids.h
│   │   ├── log.cpp
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── userdump.cpp
│   │   ├── userdump.h
│   │   ├── userdumpp.h
│   │   ├── viewlog.cpp
│   │   └── viewlog.h
│   ├── buildtools/
│   │   ├── x86/
│   │   │   ├── hha.dll
│   │   │   ├── hhc.exe
│   │   │   ├── itcc.dll
│   │   │   ├── makefile
│   │   │   ├── regsvr32.exe
│   │   │   └── sources
│   │   └── dirs
│   ├── checkacversion/
│   │   ├── acversion.rc
│   │   ├── buildno.h
│   │   ├── checkacversion.def
│   │   ├── main.cpp
│   │   ├── makefile
│   │   ├── readme.rtf
│   │   ├── resource.h
│   │   └── sources
│   ├── compatui/
│   │   ├── test/
│   │   │   └── compatmode.htm
│   │   ├── accelcontainer.cpp
│   │   ├── accelcontainer.h
│   │   ├── compatui.cpp
│   │   ├── compatui.def
│   │   ├── compatui.dsp
│   │   ├── compatui.dsw
│   │   ├── compatui.idl
│   │   ├── compatui.manifest
│   │   ├── compatui.rc
│   │   ├── compatuicp.h
│   │   ├── compatuips.def
│   │   ├── csthelp.ico
│   │   ├── dw.avi
│   │   ├── find.avi
│   │   ├── makefile
│   │   ├── ntutil.c
│   │   ├── proglist.cpp
│   │   ├── progview.bmp
│   │   ├── progview.cpp
│   │   ├── progview.h
│   │   ├── progview.rgs
│   │   ├── resource.h
│   │   ├── selectfi.bmp
│   │   ├── selectfile.cpp
│   │   ├── selectfile.h
│   │   ├── selectfile.rgs
│   │   ├── sortdn.bmp
│   │   ├── sortup.bmp
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── tempfileslist.htm
│   │   ├── upload.cpp
│   │   ├── upload.h
│   │   ├── upload.rgs
│   │   ├── uploadfiles.cpp
│   │   ├── uploadfiles.h
│   │   ├── util.cpp
│   │   ├── util.h
│   │   └── util.rgs
│   ├── db/
│   │   ├── db/
│   │   │   ├── makefile
│   │   │   ├── makefile.xml
│   │   │   └── sources
│   │   ├── helpfile/
│   │   │   ├── ara/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── br/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── chs/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── cht/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── cs/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── da/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── el/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── es/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── fi/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── fr/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── ger/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── heb/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── hu/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── it/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── jpn/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── kor/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── nl/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── no/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── pl/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── pt/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── ru/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── sv/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── tr/
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── usa/
│   │   │   │   ├── apphelp_print.gif
│   │   │   │   ├── apphelp_stop.gif
│   │   │   │   ├── apphelp_warn.gif
│   │   │   │   ├── apphelpu.xml
│   │   │   │   ├── coua.css
│   │   │   │   ├── db_details.xml
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── msi_transforms/
│   │   │   ├── adobelivemotion.mst
│   │   │   ├── coreljpn.mst
│   │   │   ├── deucommerceserver2000.mst
│   │   │   ├── fracommerceserver2000.mst
│   │   │   ├── ie5.mst
│   │   │   ├── iphotocomp.mst
│   │   │   ├── pi2001trans.mst
│   │   │   ├── pictureit2000.mst
│   │   │   ├── realizevoice.mst
│   │   │   ├── turbocadprov7.mst
│   │   │   ├── winway.mst
│   │   │   ├── wordperfect2002.mst
│   │   │   └── works6.mst
│   │   ├── appmig.inx
│   │   ├── appverifier.xml
│   │   ├── buildsdb.cmd
│   │   ├── copyreqfiles.cmd
│   │   ├── dbu.xml
│   │   ├── dirs
│   │   ├── driver.xml
│   │   ├── driver_schema.xml
│   │   ├── makefile.xml
│   │   ├── makerep.exe
│   │   ├── redir_import_template.txt
│   │   ├── schema.xml
│   │   └── verifypb.cmd
│   ├── doc/
│   │   ├── msvcsampleshim/
│   │   │   ├── inc/
│   │   │   │   ├── shimah.h
│   │   │   │   ├── shimdebug.h
│   │   │   │   ├── shimhapi.h
│   │   │   │   ├── shimhook.h
│   │   │   │   ├── shimhookmacro.h
│   │   │   │   ├── shimlib.h
│   │   │   │   └── shimproto.h
│   │   │   ├── lib/
│   │   │   │   ├── appcompat.dsp
│   │   │   │   ├── common.cpp
│   │   │   │   ├── dxguid.lib
│   │   │   │   └── shimhook.cpp
│   │   │   ├── sampleshim/
│   │   │   │   ├── sampleshim.cpp
│   │   │   │   ├── sampleshim.def
│   │   │   │   └── sampleshim.dsp
│   │   │   ├── hooksample.dsw
│   │   │   └── sample.xml
│   │   ├── binary format.txt
│   │   ├── correctfilepaths.doc
│   │   ├── debugtricks.doc
│   │   ├── ignoreexception.doc
│   │   ├── lua.doc
│   │   ├── stackswap.doc
│   │   └── xml format.txt
│   ├── package/
│   │   ├── bin/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── drv/
│   │   │   ├── apcompat.inx
│   │   │   ├── appfix.sed
│   │   │   ├── build.bat
│   │   │   └── postcopy.cmd
│   │   ├── win2k/
│   │   │   ├── apcompat.inx
│   │   │   ├── appfix.sed
│   │   │   ├── build.bat
│   │   │   ├── makefile.xml
│   │   │   └── postcopy.cmd
│   │   ├── apcompat.inx
│   │   ├── appfix.sed
│   │   ├── build.bat
│   │   └── postcopy.cmd
│   ├── sdbapi/
│   │   ├── doc/
│   │   │   ├── testkmode.c
│   │   │   ├── testkmode.xml
│   │   │   └── testmsi.c
│   │   ├── kmode/
│   │   │   ├── makefile
│   │   │   ├── ntkmode.c
│   │   │   ├── sdbapint.def
│   │   │   ├── sdbapint.rc
│   │   │   └── sources
│   │   ├── lib/
│   │   │   ├── apphelp.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── write.c
│   │   ├── win32a/
│   │   │   ├── makefile
│   │   │   ├── sdbapi.def
│   │   │   ├── sdbapi.rc
│   │   │   └── sources
│   │   ├── win32al/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── win32u/
│   │   │   ├── makefile
│   │   │   ├── sdbapiu.def
│   │   │   ├── sdbapiu.rc
│   │   │   └── sources
│   │   ├── attributes.c
│   │   ├── dbaccess.c
│   │   ├── dbaccessplus.c
│   │   ├── dirs
│   │   ├── dllmain.c
│   │   ├── findtag.c
│   │   ├── grabmiapi.c
│   │   ├── guid.c
│   │   ├── hash.c
│   │   ├── index.c
│   │   ├── msitransform.c
│   │   ├── ntbase.c
│   │   ├── ntbaseplus.c
│   │   ├── ntver.c
│   │   ├── read.c
│   │   ├── sdbapi.c
│   │   ├── sdbapiplus.c
│   │   ├── sdbp.h
│   │   ├── sources.inc
│   │   └── win32base.c
│   ├── shimdbc/
│   │   ├── exe/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── lib/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chm.cpp
│   │   ├── chm.h
│   │   ├── dirs
│   │   ├── fileio.cpp
│   │   ├── fileio.h
│   │   ├── globals.cpp
│   │   ├── globals.h
│   │   ├── make.cpp
│   │   ├── make.h
│   │   ├── mig.cpp
│   │   ├── mig.h
│   │   ├── ntcompat.cpp
│   │   ├── ntcompat.h
│   │   ├── obj.cpp
│   │   ├── obj.h
│   │   ├── read.cpp
│   │   ├── registry.cpp
│   │   ├── registry.h
│   │   ├── resource.h
│   │   ├── shimdbc.cpp
│   │   ├── shimdbc.rc
│   │   ├── sources.inc
│   │   ├── stats.cpp
│   │   ├── stats.h
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── utils.c
│   │   ├── utils.h
│   │   ├── write.cpp
│   │   ├── xml.cpp
│   │   └── xml.h
│   ├── shimengines/
│   │   ├── engiat/
│   │   │   ├── whistler/
│   │   │   │   ├── makefile
│   │   │   │   ├── shimeng.def
│   │   │   │   └── sources
│   │   │   ├── win2k/
│   │   │   │   ├── makefile
│   │   │   │   ├── shim.def
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── notifycallback.c
│   │   │   ├── notifycallback.h
│   │   │   ├── shimeng.c
│   │   │   ├── shimeng.h
│   │   │   └── shimeng.rc
│   │   ├── shimengv/
│   │   │   ├── 86dis.c
│   │   │   ├── 86dis.h
│   │   │   ├── makefile
│   │   │   ├── shimengv.c
│   │   │   ├── shimengv.def
│   │   │   ├── shimengv.h
│   │   │   ├── shimengv.rc
│   │   │   └── sources
│   │   └── dirs
│   ├── shims/
│   │   ├── avrflib/
│   │   │   ├── avrfutil.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── external/
│   │   │   ├── whistler/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win2k/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── emulateopengl.cpp
│   │   │   ├── emulateopengl.def
│   │   │   ├── emulateopengl_glstubs.cpp
│   │   │   ├── emulateopengl_llist.hpp
│   │   │   ├── emulateopengl_opengl32.cpp
│   │   │   ├── emulateopengl_opengl32.hpp
│   │   │   ├── main.cpp
│   │   │   ├── precomp.h
│   │   │   ├── printergetprtl2.cpp
│   │   │   ├── printerjtdevmode.cpp
│   │   │   ├── sources.inc
│   │   │   ├── termservlayer.cpp
│   │   │   ├── tsperuserfiles.cpp
│   │   │   ├── tsperuserfiles_utils.cpp
│   │   │   ├── tsperuserfiles_utils.h
│   │   │   └── ver.rc
│   │   ├── general/
│   │   │   ├── hkcuregfiles/
│   │   │   │   ├── asymetrixweb3d20.reg
│   │   │   │   ├── borlanddelphi5.reg
│   │   │   │   ├── cosmiamazingcalendarmaker.reg
│   │   │   │   ├── getright.reg
│   │   │   │   ├── interleafjamba.reg
│   │   │   │   ├── lotus123_9.5.reg
│   │   │   │   ├── lotus123_98_chs.reg
│   │   │   │   ├── lotus123_98_jpn.reg
│   │   │   │   ├── lotusapproach9.5.reg
│   │   │   │   ├── lotusapproach97.reg
│   │   │   │   ├── lotusapproach97_chs.reg
│   │   │   │   ├── lotusapproach97_cht.reg
│   │   │   │   ├── lotusapproach97_jpn.reg
│   │   │   │   ├── lotusapproach97_kor.reg
│   │   │   │   ├── lotusapproach98_chs.reg
│   │   │   │   ├── lotusapproach98_jpn.reg
│   │   │   │   ├── lotusfastsite9.5.reg
│   │   │   │   ├── lotusfastsite98_chs.reg
│   │   │   │   ├── lotusfastsite98_jpn.reg
│   │   │   │   ├── lotusfreelancegraphics9.5.reg
│   │   │   │   ├── lotusfreelancegraphics97.reg
│   │   │   │   ├── lotusfreelancegraphics97_chs.reg
│   │   │   │   ├── lotusfreelancegraphics97_cht.reg
│   │   │   │   ├── lotusfreelancegraphics97_jpn.reg
│   │   │   │   ├── lotusfreelancegraphics97_kor.reg
│   │   │   │   ├── lotusfreelancegraphics98_chs.reg
│   │   │   │   ├── lotusfreelancegraphics98_jpn.reg
│   │   │   │   ├── lotusorganizer9.5.reg
│   │   │   │   ├── lotusorganizer98_chs.reg
│   │   │   │   ├── lotusorganizer98_jpn.reg
│   │   │   │   ├── lotussmartcenter9.5.reg
│   │   │   │   ├── lotussmartcenter97.reg
│   │   │   │   ├── lotussmartcenter97_chs.reg
│   │   │   │   ├── lotussmartcenter97_cht.reg
│   │   │   │   ├── lotussmartcenter97_jpn.reg
│   │   │   │   ├── lotussmartcenter98_chs.reg
│   │   │   │   ├── lotussmartcenter98_jpn.reg
│   │   │   │   ├── lotuswordpro9.5.reg
│   │   │   │   ├── lotuswordpro97.reg
│   │   │   │   ├── lotuswordpro97_chs.reg
│   │   │   │   ├── lotuswordpro97_cht.reg
│   │   │   │   ├── lotuswordpro97_jpn.reg
│   │   │   │   ├── lotuswordpro98_chs.reg
│   │   │   │   ├── lotuswordpro98_jpn.reg
│   │   │   │   ├── mirabilisicq2000b.reg
│   │   │   │   ├── palmdesktop4.reg
│   │   │   │   ├── quickenfamilylawyer2001.reg
│   │   │   │   ├── sierravisualhome.reg
│   │   │   │   ├── sierrawebstudio20.reg
│   │   │   │   └── visionlabfaxlink16a.reg
│   │   │   ├── whistler/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win2k/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── aliasdxdc.cpp
│   │   │   ├── correctacmargs.cpp
│   │   │   ├── correctacmstreamopen.cpp
│   │   │   ├── correctactivemoviepath.cpp
│   │   │   ├── correctcreateicon.cpp
│   │   │   ├── correctcreatesurface.cpp
│   │   │   ├── correctfareastfont.cpp
│   │   │   ├── correctfilepathinsetdlgitemtext.cpp
│   │   │   ├── correctfilepathsuninstall.cpp
│   │   │   ├── correctfilepathsuninstall_test.txt
│   │   │   ├── correctopenfileexclusive.cpp
│   │   │   ├── correctverinstallfile.cpp
│   │   │   ├── cuasappfix.cpp
│   │   │   ├── cuasdisablecicero.cpp
│   │   │   ├── delaydllinit.cpp
│   │   │   ├── delayshowgroup.cpp
│   │   │   ├── delaywin95versionlie.cpp
│   │   │   ├── delaywinmmcallback.cpp
│   │   │   ├── deletespecifiedfiles.cpp
│   │   │   ├── derandomizeexename.cpp
│   │   │   ├── dirs
│   │   │   ├── disableboostthread.cpp
│   │   │   ├── disablefilterkeys.cpp
│   │   │   ├── disablescreensaver.cpp
│   │   │   ├── disablestickykeys.cpp
│   │   │   ├── disablethemes.cpp
│   │   │   ├── disablew2kownerdrawbuttonstates.cpp
│   │   │   ├── emptyclipboardtoset.cpp
│   │   │   ├── emulategetstdhandle.cpp
│   │   │   ├── emulategetstringtype.cpp
│   │   │   ├── emulatelzhandles.cpp
│   │   │   ├── enlargegetobject.cpp
│   │   │   ├── extractassociatedicon.cpp
│   │   │   ├── failcloseprofileusermapping.cpp
│   │   │   ├── failgetstdhandle.cpp
│   │   │   ├── failobsoleteshellapis.cpp
│   │   │   ├── failopenfile.cpp
│   │   │   ├── fakethememetrics.cpp
│   │   │   ├── filternetworkresources.cpp
│   │   │   ├── fixservicestartupcirculardependency.cpp
│   │   │   ├── force640x480x16.cpp
│   │   │   ├── force640x480x8.cpp
│   │   │   ├── forceadminaccess.cpp
│   │   │   ├── forceansiwindowproc.cpp
│   │   │   ├── forceappendmenusuccess.cpp
│   │   │   ├── forceapplicationfocus.cpp
│   │   │   ├── forceaviwindow.cpp
│   │   │   ├── forcedefaultsystempaletteentries.cpp
│   │   │   ├── forcedirectdrawemulation.cpp
│   │   │   ├── forcedirectdrawwait.cpp
│   │   │   ├── forcedisplaymode.cpp
│   │   │   ├── forceseparatevdm.cpp
│   │   │   ├── forcesimplewindow.cpp
│   │   │   ├── forcetemporarymodechange.cpp
│   │   │   ├── forceworkingdirectorytoexepath.cpp
│   │   │   ├── fusapi.cpp
│   │   │   ├── fusapi.h
│   │   │   ├── fusbadapplicationtype1.cpp
│   │   │   ├── fusbadapplicationtype2.cpp
│   │   │   ├── fusbadapplicationtype3.cpp
│   │   │   ├── fusbadapplicationtype4.cpp
│   │   │   ├── general.rc
│   │   │   ├── globalmemorystatuslie.cpp
│   │   │   ├── grabmatchinginformation.cpp
│   │   │   ├── handledbcsusername.cpp
│   │   │   ├── handledbcsusername2.cpp
│   │   │   ├── heapclearallocation.cpp
│   │   │   ├── heapdelaylocalfree.cpp
│   │   │   ├── heapforcegrowable.cpp
│   │   │   ├── heapignoremoveable.cpp
│   │   │   ├── heaplookasidefree.cpp
│   │   │   ├── heappadallocation.cpp
│   │   │   ├── heapvalidatefrees.cpp
│   │   │   ├── hidecursor.cpp
│   │   │   ├── hidetaskbar.cpp
│   │   │   ├── ignorealttab.cpp
│   │   │   ├── ignorecocreateinstance.cpp
│   │   │   ├── ignorecrtexit.cpp
│   │   │   ├── ignoredebugoutput.cpp
│   │   │   ├── ignorefreelibrary.cpp
│   │   │   ├── ignorehungapppaint.cpp
│   │   │   ├── ignoremcistop.cpp
│   │   │   ├── ignoremessagebox.cpp
│   │   │   ├── ignorenomodechange.cpp
│   │   │   ├── ignoreoemtochar.cpp
│   │   │   ├── ignoresyscolchanges.cpp
│   │   │   ├── ignoretapidisconnect.cpp
│   │   │   ├── ignorevboverflow.cpp
│   │   │   ├── ignorezeromovewindow.cpp
│   │   │   ├── injectdll.cpp
│   │   │   ├── keepwindowonmonitor.cpp
│   │   │   ├── lazyreleasedc.cpp
│   │   │   ├── limitfindfile.cpp
│   │   │   ├── loadcomctl32version5.cpp
│   │   │   ├── loadlibrarycwd.cpp
│   │   │   ├── lowerthreadpriority.cpp
│   │   │   ├── main.cpp
│   │   │   ├── moveinitoregistry.cpp
│   │   │   ├── movewininitrenametoreg.cpp
│   │   │   ├── nullhwndinmessagebox.cpp
│   │   │   ├── paletterestore.cpp
│   │   │   ├── populatedefaulthkcusettings.cpp
│   │   │   ├── precomp.h
│   │   │   ├── propagateprocesshistory.cpp
│   │   │   ├── recopyexefromcd.cpp
│   │   │   ├── redirectdbcstemppath.cpp
│   │   │   ├── redirectexe.cpp
│   │   │   ├── redirectwindowsdirtosystem32.cpp
│   │   │   ├── removebroadcastpostmessage.cpp
│   │   │   ├── removeddeflagfromshellexecuteex.cpp
│   │   │   ├── removeinvalidw2kwindowstyles.cpp
│   │   │   ├── removeipfrommsinfocommandline.cpp
│   │   │   ├── removenobufferingflagfromcreatefile.cpp
│   │   │   ├── removeoverlappedflagfromcreatefile.cpp
│   │   │   ├── removereadonlyattribute.cpp
│   │   │   ├── removespacesafterslashfromfilenames.cpp
│   │   │   ├── restoresystemcursors.cpp
│   │   │   ├── searchpathinapppaths.cpp
│   │   │   ├── setenvironmentvariable.cpp
│   │   │   ├── sources.inc
│   │   │   ├── stackswap.cpp
│   │   │   ├── stackswap_excludes.h
│   │   │   ├── stackswap_exports.cpp
│   │   │   ├── stackswap_exports.h
│   │   │   ├── terminateexe.cpp
│   │   │   ├── trimversioninfo.cpp
│   │   │   ├── unmirrorimagelist.cpp
│   │   │   ├── waveoutusepreferreddevice.cpp
│   │   │   └── wing32systosys32.cpp
│   │   ├── inc/
│   │   │   ├── charvector.h
│   │   │   ├── classcfp.h
│   │   │   ├── heap.h
│   │   │   ├── illegalstr.h
│   │   │   ├── legalstr.h
│   │   │   ├── makeillegalstr.h
│   │   │   ├── parsedde.h
│   │   │   ├── rtlutils.h
│   │   │   ├── secutils.h
│   │   │   ├── shimstack.h
│   │   │   └── tcs.h
│   │   ├── layer/
│   │   │   ├── fileversioninfoliercs/
│   │   │   │   ├── crpe32.bin
│   │   │   │   ├── d3dhalf_dll.bin
│   │   │   │   ├── d3dim700_dll.bin
│   │   │   │   ├── d3dim_dll.bin
│   │   │   │   ├── d3dpmesh_dll.bin
│   │   │   │   ├── d3dramp_dll.bin
│   │   │   │   ├── d3drampf_dll.bin
│   │   │   │   ├── d3dref_dll.bin
│   │   │   │   ├── d3drg16f_dll.bin
│   │   │   │   ├── d3drg24f_dll.bin
│   │   │   │   ├── d3drg24x_dll.bin
│   │   │   │   ├── d3drg32f_dll.bin
│   │   │   │   ├── d3drg32x_dll.bin
│   │   │   │   ├── d3drg55x_dll.bin
│   │   │   │   ├── d3drg56x_dll.bin
│   │   │   │   ├── d3drg8f_dll.bin
│   │   │   │   ├── d3drg8x_dll.bin
│   │   │   │   ├── d3drgbf_dll.bin
│   │   │   │   ├── d3drgbxf_dll.bin
│   │   │   │   ├── d3drm16f_dll.bin
│   │   │   │   ├── d3drm24f_dll.bin
│   │   │   │   ├── d3drm32f_dll.bin
│   │   │   │   ├── d3drm8f_dll.bin
│   │   │   │   ├── d3drm_dll.bin
│   │   │   │   ├── d3dxof_dll.bin
│   │   │   │   ├── ddhelp_exe.bin
│   │   │   │   ├── ddraw16_dll.bin
│   │   │   │   ├── ddraw6_dll.bin
│   │   │   │   ├── ddraw_dll.bin
│   │   │   │   ├── ddraw_vxd.bin
│   │   │   │   ├── ddrawex_dll.bin
│   │   │   │   ├── ddrawhelp6_exe.bin
│   │   │   │   ├── devnode1_dll.bin
│   │   │   │   ├── devnode2_dll.bin
│   │   │   │   ├── dinput_dll.bin
│   │   │   │   ├── dinput_vxd.bin
│   │   │   │   ├── dmband_dll.bin
│   │   │   │   ├── dmcompos_dll.bin
│   │   │   │   ├── dmime_dll.bin
│   │   │   │   ├── dmloader_dll.bin
│   │   │   │   ├── dmstyle_dll.bin
│   │   │   │   ├── dmsynth_dll.bin
│   │   │   │   ├── dmusic16_dll.bin
│   │   │   │   ├── dmusic32_dll.bin
│   │   │   │   ├── dmusic_dll.bin
│   │   │   │   ├── dplay_dll.bin
│   │   │   │   ├── dplayx_dll.bin
│   │   │   │   ├── dpmodemx_dll.bin
│   │   │   │   ├── dpserial_dll.bin
│   │   │   │   ├── dpwsock_dll.bin
│   │   │   │   ├── dpwsockx_dll.bin
│   │   │   │   ├── dsetup16_dll.bin
│   │   │   │   ├── dsetup32_dll.bin
│   │   │   │   ├── dsetup6e_dll.bin
│   │   │   │   ├── dsetup6j_dll.bin
│   │   │   │   ├── dsetup_dll.bin
│   │   │   │   ├── dsetupe_dll.bin
│   │   │   │   ├── dsetupj_dll.bin
│   │   │   │   ├── dsound3d_dll.bin
│   │   │   │   ├── dsound_dll.bin
│   │   │   │   ├── dsound_vxd.bin
│   │   │   │   ├── dx7vb_dll.bin
│   │   │   │   ├── dxmigr_dll.bin
│   │   │   │   ├── gcdef_dll.bin
│   │   │   │   ├── gchand_dll.bin
│   │   │   │   ├── joyhid_vxd.bin
│   │   │   │   ├── msvcrt_dll.bin
│   │   │   │   ├── mtrr_vxd.bin
│   │   │   │   ├── pid_dll.bin
│   │   │   │   ├── shdocvw.bin
│   │   │   │   └── vjoyd_vxd.bin
│   │   │   ├── whistler/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win2k/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── addwritepermissionstodevicefiles.cpp
│   │   │   ├── changeauthenticationlevel.cpp
│   │   │   ├── correctbitmapheader.cpp
│   │   │   ├── correctcreateeventname.cpp
│   │   │   ├── correctfilepaths.cpp
│   │   │   ├── correctsounddeviceid.cpp
│   │   │   ├── directplayenumorder.cpp
│   │   │   ├── dirs
│   │   │   ├── duplicatehandlefix.cpp
│   │   │   ├── emulatebitmapstride.cpp
│   │   │   ├── emulatecdfs.cpp
│   │   │   ├── emulateclipboarddibformat.cpp
│   │   │   ├── emulatecreatefilemapping.cpp
│   │   │   ├── emulatecreateprocess.cpp
│   │   │   ├── emulatedeleteobject.cpp
│   │   │   ├── emulatedirectdrawsync.cpp
│   │   │   ├── emulatedrawtext.cpp
│   │   │   ├── emulateenvironmentblock.cpp
│   │   │   ├── emulatefindhandles.cpp
│   │   │   ├── emulategetcommandline.cpp
│   │   │   ├── emulategetdevicecaps.cpp
│   │   │   ├── emulategetdiskfreespace.cpp
│   │   │   ├── emulategetprofilestring.cpp
│   │   │   ├── emulateheap.cpp
│   │   │   ├── emulateheap_heap.c
│   │   │   ├── emulateheap_heap.h
│   │   │   ├── emulateheap_kernel32.h
│   │   │   ├── emulateheap_lmem.c
│   │   │   ├── emulateheap_support.c
│   │   │   ├── emulatejoystick.cpp
│   │   │   ├── emulatemissingexe.cpp
│   │   │   ├── emulateplaysound.cpp
│   │   │   ├── emulateprinter.cpp
│   │   │   ├── emulateslowcpu.cpp
│   │   │   ├── emulatetextcolor.cpp
│   │   │   ├── emulatetoolhelp32.cpp
│   │   │   ├── emulateuser.cpp
│   │   │   ├── emulateverqueryvalue.cpp
│   │   │   ├── emulatewritefile.cpp
│   │   │   ├── enablerestarts.cpp
│   │   │   ├── feedbackreport.cpp
│   │   │   ├── fileverinfo.rc
│   │   │   ├── fileversioninfolie.cpp
│   │   │   ├── force640x480.cpp
│   │   │   ├── force8bitcolor.cpp
│   │   │   ├── forceansigetdisplaynameof.cpp
│   │   │   ├── forcecdstop.cpp
│   │   │   ├── forcecoinitialize.cpp
│   │   │   ├── forcedxsetupsuccess.cpp
│   │   │   ├── forcekeepfocus.cpp
│   │   │   ├── forcemessageboxfocus.cpp
│   │   │   ├── forceshelllinkresolvenoui.cpp
│   │   │   ├── handleapiexceptions.cpp
│   │   │   ├── handleregexpandszregistrykeys.cpp
│   │   │   ├── handlewvsprintfexceptions.cpp
│   │   │   ├── hidedisplaymodes.cpp
│   │   │   ├── ignoreexception.cpp
│   │   │   ├── ignoreexception_86dis.cpp
│   │   │   ├── ignoreloadlibrary.cpp
│   │   │   ├── ignoreoleuninitialize.cpp
│   │   │   ├── ignorescheduler.cpp
│   │   │   ├── layer.rc
│   │   │   ├── main.cpp
│   │   │   ├── mapmemoryb0000.cpp
│   │   │   ├── precomp.h
│   │   │   ├── profilesenvstrings.cpp
│   │   │   ├── profilesgetfolderpath.cpp
│   │   │   ├── profilesregqueryvalueex.cpp
│   │   │   ├── shrinker.cpp
│   │   │   ├── singleprocaffinity.cpp
│   │   │   ├── sources.inc
│   │   │   ├── syncsystemandsystem32.cpp
│   │   │   ├── vregistry.cpp
│   │   │   ├── vregistry.h
│   │   │   ├── vregistry_custom.cpp
│   │   │   ├── vregistry_dsound.cpp
│   │   │   ├── vregistry_dsound.h
│   │   │   ├── vregistry_worker.cpp
│   │   │   ├── vregistry_worker.h
│   │   │   ├── win2000sp1versionlie.cpp
│   │   │   ├── win2000versionlie.cpp
│   │   │   ├── win2kpropagatelayer.cpp
│   │   │   ├── win2kpropagatelayer.h
│   │   │   ├── win2kpropagatelayer_cleanup.cpp
│   │   │   ├── win2kpropagatelayer_environment.cpp
│   │   │   ├── win2kpropagatelayer_wowtask.cpp
│   │   │   ├── win95versionlie.cpp
│   │   │   ├── win98versionlie.cpp
│   │   │   ├── winexecraceconditionfix.cpp
│   │   │   ├── winnt4sp5versionlie.cpp
│   │   │   └── wowuserp2k.h
│   │   ├── lib/
│   │   │   ├── appandcommandline.cpp
│   │   │   ├── argva.cpp
│   │   │   ├── argvw.cpp
│   │   │   ├── classcfp.cpp
│   │   │   ├── common.cpp
│   │   │   ├── cstring.cpp
│   │   │   ├── cstringapi.cpp
│   │   │   ├── dxguid.lib
│   │   │   ├── hookcallback.cpp
│   │   │   ├── internal.cpp
│   │   │   ├── makefile
│   │   │   ├── parsedde.cpp
│   │   │   ├── rtlutils.cpp
│   │   │   ├── secutils.cpp
│   │   │   ├── shimhook.cpp
│   │   │   ├── sources
│   │   │   ├── utils.cpp
│   │   │   ├── veriflog.cpp
│   │   │   ├── win9xpath.cpp
│   │   │   └── win9xpath.h
│   │   ├── lua/
│   │   │   ├── whistler/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win2k/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── lua.def
│   │   │   ├── lua.h
│   │   │   ├── lua_redirectfs.cpp
│   │   │   ├── lua_redirectfs_cleanup.cpp
│   │   │   ├── lua_redirectreg.cpp
│   │   │   ├── lua_redirectreg_cleanup.cpp
│   │   │   ├── lua_trackfs.cpp
│   │   │   ├── main.cpp
│   │   │   ├── precomp.h
│   │   │   ├── redirectfs.cpp
│   │   │   ├── redirectfs.h
│   │   │   ├── redirectfs_cleanup.cpp
│   │   │   ├── redirectreg.cpp
│   │   │   ├── redirectreg.h
│   │   │   ├── redirectreg_cleanup.cpp
│   │   │   ├── sources.inc
│   │   │   ├── trackfs.cpp
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── utils.inl
│   │   │   └── ver.rc
│   │   ├── sample/
│   │   │   ├── makefile
│   │   │   ├── sampleshim.cpp
│   │   │   ├── sampleshim_old.cpp
│   │   │   └── sources
│   │   ├── specific/
│   │   │   ├── whistler/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win2k/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── 3dfrogfrenzy.cpp
│   │   │   ├── acrobat5.cpp
│   │   │   ├── adobelivemotion.cpp
│   │   │   ├── afterdark.cpp
│   │   │   ├── aliensvspredator.cpp
│   │   │   ├── aolfindbundledinstaller_aolcode.cpp
│   │   │   ├── aolfindbundledinstaller_aolcode.h
│   │   │   ├── aolfindbundledinstaller_shim.cpp
│   │   │   ├── aolrassetentryproperties.cpp
│   │   │   ├── aolsysteminfo.cpp
│   │   │   ├── attune.cpp
│   │   │   ├── autocad.cpp
│   │   │   ├── autodeskworld2.cpp
│   │   │   ├── baanerp5.cpp
│   │   │   ├── baanerp5c.cpp
│   │   │   ├── baaniv.cpp
│   │   │   ├── backoffice45suite.cpp
│   │   │   ├── baseball2000.cpp
│   │   │   ├── battleship.cpp
│   │   │   ├── battlezone.cpp
│   │   │   ├── beyondatlantis.cpp
│   │   │   ├── bigactionconstruction.cpp
│   │   │   ├── biggamehunter3.cpp
│   │   │   ├── bizplanbuilder.cpp
│   │   │   ├── boeingfix.cpp
│   │   │   ├── britannica2001.cpp
│   │   │   ├── canvas6.cpp
│   │   │   ├── canvascheckedbuttons.cpp
│   │   │   ├── casper.cpp
│   │   │   ├── chemoffice.cpp
│   │   │   ├── chollian2000.cpp
│   │   │   ├── chollian2000plus.cpp
│   │   │   ├── cluefinders3rdgrade.cpp
│   │   │   ├── coffeecuphtmleditor.cpp
│   │   │   ├── commandos.cpp
│   │   │   ├── comptonsbible.cpp
│   │   │   ├── corelappsregistration.cpp
│   │   │   ├── coreldraw9jpn.cpp
│   │   │   ├── corelsitebuilder.cpp
│   │   │   ├── cossacks.cpp
│   │   │   ├── createresumesquickandeasy.cpp
│   │   │   ├── creativeonscreendisplay.cpp
│   │   │   ├── crystalwebpageserver.cpp
│   │   │   ├── cuseeme4.cpp
│   │   │   ├── descent2.cpp
│   │   │   ├── dinosauractivitycenter.cpp
│   │   │   ├── dirs
│   │   │   ├── dirttrackracing.cpp
│   │   │   ├── dominantspecies.cpp
│   │   │   ├── dongfangkuaiche3000setup.cpp
│   │   │   ├── dongfangyingdu.cpp
│   │   │   ├── dreye.cpp
│   │   │   ├── ea3dsetup.cpp
│   │   │   ├── easycdcreator4.cpp
│   │   │   ├── easycdcreator5.cpp
│   │   │   ├── encartaencyclopediadeluxe2k.cpp
│   │   │   ├── encompassmonitor.cpp
│   │   │   ├── europeanairwar.cpp
│   │   │   ├── exchangeserversetup.cpp
│   │   │   ├── f18carrier.cpp
│   │   │   ├── firefighters.cpp
│   │   │   ├── force21.cpp
│   │   │   ├── gangsters.cpp
│   │   │   ├── gizmos.cpp
│   │   │   ├── herosdvd.cpp
│   │   │   ├── hotfaxmessagecenter4.cpp
│   │   │   ├── hoylegames.cpp
│   │   │   ├── hptourguide.cpp
│   │   │   ├── htmleditor8587.cpp
│   │   │   ├── iconfig.cpp
│   │   │   ├── ie5domsetup.cpp
│   │   │   ├── installshield6.cpp
│   │   │   ├── intelvideophone.cpp
│   │   │   ├── isa.cpp
│   │   │   ├── ispeed.cpp
│   │   │   ├── javavm.cpp
│   │   │   ├── javavm2.cpp
│   │   │   ├── jetfighter4.cpp
│   │   │   ├── keisoku7.cpp
│   │   │   ├── khunmin2album.cpp
│   │   │   ├── kingsquestmask.cpp
│   │   │   ├── koeisecuritycheck.cpp
│   │   │   ├── lhvoicexpressplus.cpp
│   │   │   ├── linksextreme.cpp
│   │   │   ├── lotusorganizer5.cpp
│   │   │   ├── mahjonggmadness.cpp
│   │   │   ├── main.cpp
│   │   │   ├── mastersoforion2.cpp
│   │   │   ├── mathblaster9_12.cpp
│   │   │   ├── maxpayne.cpp
│   │   │   ├── meccommander.cpp
│   │   │   ├── mechwarrior2.cpp
│   │   │   ├── midtownmadness2.cpp
│   │   │   ├── millionaire.cpp
│   │   │   ├── mindspring4.cpp
│   │   │   ├── modemwizard.cpp
│   │   │   ├── money2001.cpp
│   │   │   ├── money2002.cpp
│   │   │   ├── msaccess2000ime.cpp
│   │   │   ├── msdevdisabledbuttons.cpp
│   │   │   ├── msworks6.cpp
│   │   │   ├── myphotocenter2.cpp
│   │   │   ├── nbalive.cpp
│   │   │   ├── netmanageviewnow.cpp
│   │   │   ├── netobjectsfusion5.cpp
│   │   │   ├── netzip.cpp
│   │   │   ├── newshendiaoxialv.cpp
│   │   │   ├── nflblitz.cpp
│   │   │   ├── nflfever2000.cpp
│   │   │   ├── nhl2001.cpp
│   │   │   ├── nikonview.cpp
│   │   │   ├── omikron.cpp
│   │   │   ├── omnipagepro.cpp
│   │   │   ├── omnipagepro11uninstall.cpp
│   │   │   ├── operationsmanager.cpp
│   │   │   ├── outlook2000.cpp
│   │   │   ├── outlook97.cpp
│   │   │   ├── outlook98wizard.cpp
│   │   │   ├── overlaypro.cpp
│   │   │   ├── panzercommander.cpp
│   │   │   ├── petz.cpp
│   │   │   ├── pickyeater.cpp
│   │   │   ├── pirch98.cpp
│   │   │   ├── planecrazy.cpp
│   │   │   ├── postit2.cpp
│   │   │   ├── powerbuilder.cpp
│   │   │   ├── ppo3svrscr.cpp
│   │   │   ├── precomp.h
│   │   │   ├── printmaster4.cpp
│   │   │   ├── proatlas2000.cpp
│   │   │   ├── quicken2000.cpp
│   │   │   ├── quicken2001.cpp
│   │   │   ├── quicktime5.cpp
│   │   │   ├── rcenter.cpp
│   │   │   ├── resumewriter3.cpp
│   │   │   ├── returntokrondor.cpp
│   │   │   ├── riskii.cpp
│   │   │   ├── riven.cpp
│   │   │   ├── rumbaoffice.cpp
│   │   │   ├── safedisc.cpp
│   │   │   ├── schoolhouserockmath.cpp
│   │   │   ├── settlers3.cpp
│   │   │   ├── sevenkingdoms.cpp
│   │   │   ├── shockwavelocation.cpp
│   │   │   ├── sierracartracing.cpp
│   │   │   ├── simply3d.cpp
│   │   │   ├── sirenjukebox2.cpp
│   │   │   ├── solidworks99plus.cpp
│   │   │   ├── sources.inc
│   │   │   ├── specops2.cpp
│   │   │   ├── speechviewer3.cpp
│   │   │   ├── stoneage.cpp
│   │   │   ├── suda2000.cpp
│   │   │   ├── summoner.cpp
│   │   │   ├── superbike.cpp
│   │   │   ├── superchix76.cpp
│   │   │   ├── sysadmiral.cpp
│   │   │   ├── taskbarandstartmenuproperty.cpp
│   │   │   ├── threedjungletrain.cpp
│   │   │   ├── timeslips.cpp
│   │   │   ├── tonkaconstruction.cpp
│   │   │   ├── treasurecove.cpp
│   │   │   ├── turkeyhunter.cpp
│   │   │   ├── twinssensodyssey.cpp
│   │   │   ├── ultima9.cpp
│   │   │   ├── ultimatesoccermanager.cpp
│   │   │   ├── ultrawincleaner2002.cpp
│   │   │   ├── uninstallshield.cpp
│   │   │   ├── urbanchaos.cpp
│   │   │   ├── usnf97.cpp
│   │   │   ├── ver.rc
│   │   │   ├── viavoice8j.cpp
│   │   │   ├── viperracing.cpp
│   │   │   ├── vjedelta.cpp
│   │   │   ├── vjedeltasetup.cpp
│   │   │   ├── vsanalyzerserversetup.cpp
│   │   │   ├── webpage6.cpp
│   │   │   ├── winfaxpro9.cpp
│   │   │   ├── winstone99.cpp
│   │   │   ├── wordperfect8.cpp
│   │   │   ├── wordperfect9_1.cpp
│   │   │   ├── wordperfect9_2.cpp
│   │   │   ├── wordperfect9_3.cpp
│   │   │   ├── works99.cpp
│   │   │   ├── workssuite2001.cpp
│   │   │   ├── worms2.cpp
│   │   │   ├── wps2000.cpp
│   │   │   └── zenworks.cpp
│   │   ├── verifier/
│   │   │   ├── whistler/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win2k/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── dxfileversioninfo.cpp
│   │   │   ├── filepaths.cpp
│   │   │   ├── highversionlie.cpp
│   │   │   ├── ids.h
│   │   │   ├── kernelmodedriverinstall.cpp
│   │   │   ├── logfilechanges.cpp
│   │   │   ├── logfilechanges.h
│   │   │   ├── logregistrychanges.cpp
│   │   │   ├── logregistrychanges.h
│   │   │   ├── logstartandstop.cpp
│   │   │   ├── main.cpp
│   │   │   ├── obsoleteapicalls.cpp
│   │   │   ├── precomp.h
│   │   │   ├── registrychecks.cpp
│   │   │   ├── registrychecks.h
│   │   │   ├── securitychecks.cpp
│   │   │   ├── sources.inc
│   │   │   ├── verifier.def
│   │   │   ├── verifier.rc
│   │   │   └── windowsfileprotection.cpp
│   │   ├── dirs
│   │   ├── placefil.txt
│   │   ├── shimhook.def
│   │   ├── shimhook.mak
│   │   └── ver.rc
│   ├── slayerui/
│   │   ├── whistler/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── shellextensions.cpp
│   │   │   ├── shellextensions.h
│   │   │   ├── slayerxp.cpp
│   │   │   ├── slayerxp.def
│   │   │   ├── slayerxp.idl
│   │   │   ├── slayerxp.manifest
│   │   │   ├── slayerxp.rc
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── win2k/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── shellextensions.cpp
│   │   │   ├── shellextensions.h
│   │   │   ├── slayerui.cpp
│   │   │   ├── slayerui.def
│   │   │   ├── slayerui.idl
│   │   │   ├── slayerui.rc
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   └── dirs
│   ├── sld/
│   │   ├── application_compatibility_apphelp_services_{eb702272-de05-4ade-bf0d-ec189c90ea69}.sld
│   │   ├── application_compatibility_core_{6859b8af-6eb4-4594-ada1-3c76854d61e7}.sld
│   │   ├── application_compatibility_support_tools_{fe1b4ab5-96cb-4488-8719-fef001f1ae7f}.sld
│   │   ├── application_compatibility_user_interface_services_{f9e661ac-f465-40cd-bc18-309bad13ef49}.sld
│   │   ├── makefile
│   │   └── sources
│   ├── tools/
│   │   ├── acbrowser/
│   │   │   ├── acbrowser.c
│   │   │   ├── acbrowser.h
│   │   │   ├── acbrowser.manifest
│   │   │   ├── acbrowser.rc
│   │   │   ├── appicon.ico
│   │   │   ├── dbsupport.c
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── acbrowserwin2k/
│   │   │   ├── acbrowser.c
│   │   │   ├── acbrowser.h
│   │   │   ├── acbrowser.rc
│   │   │   ├── acbwin2000.c
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── acfileattr/
│   │   │   ├── acfileattr.c
│   │   │   ├── acfileattr.def
│   │   │   ├── acfileattr.h
│   │   │   ├── attr.c
│   │   │   ├── attr.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── version.c
│   │   │   └── version.h
│   │   ├── appsearch/
│   │   │   ├── afxres.h
│   │   │   ├── appsearch.cpp
│   │   │   ├── appsearch.doc
│   │   │   ├── appsearch.rc
│   │   │   ├── browsedlg.cpp
│   │   │   ├── filebrowser.h
│   │   │   ├── findcomp.avi
│   │   │   ├── icon1.ico
│   │   │   ├── main.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── searchdb.cpp
│   │   │   ├── searchdb.h
│   │   │   ├── shiminfo.cpp
│   │   │   └── sources
│   │   ├── compatadmin/
│   │   │   ├── afxres.h
│   │   │   ├── assert.cpp
│   │   │   ├── bitmap1.bmp
│   │   │   ├── capphelpwizard.cpp
│   │   │   ├── capphelpwizard.h
│   │   │   ├── capplication.cpp
│   │   │   ├── cdatabase.cpp
│   │   │   ├── cdatabase.h
│   │   │   ├── cdatabaseglobal.h
│   │   │   ├── cdatabaselocal.h
│   │   │   ├── clistview.cpp
│   │   │   ├── compa_admin.ico
│   │   │   ├── compa_fixes.ico
│   │   │   ├── compa_help.ico
│   │   │   ├── compa_mode.ico
│   │   │   ├── compa_verifier.ico
│   │   │   ├── compatadmin.cpp
│   │   │   ├── compatadmin.h
│   │   │   ├── compatadmin.manifest
│   │   │   ├── compatadmin.rc
│   │   │   ├── controls.cpp
│   │   │   ├── controls.h
│   │   │   ├── customlayer.cpp
│   │   │   ├── customlayer.h
│   │   │   ├── cview.cpp
│   │   │   ├── cwindow.cpp
│   │   │   ├── dbdatastructures.h
│   │   │   ├── dbsearch.cpp
│   │   │   ├── dbsearch.h
│   │   │   ├── dbviewer.cpp
│   │   │   ├── dbviewer.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── toolbar1.bmp
│   │   │   ├── utils.h
│   │   │   ├── wizard.cpp
│   │   │   ├── wizard.h
│   │   │   ├── xmldialog.cpp
│   │   │   └── xmldialog.h
│   │   ├── dumpsdb/
│   │   │   ├── dumpsdb.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── fcopy/
│   │   │   ├── fcopy.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── fileversioninfo/
│   │   │   ├── fileversioninfo.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── grabmi/
│   │   │   ├── grabmi.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── infstrip/
│   │   │   ├── infstrip.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── qfixapp/
│   │   │   ├── check.bmp
│   │   │   ├── dbsupport.cpp
│   │   │   ├── dbsupport.h
│   │   │   ├── exclaim.ico
│   │   │   ├── makefile
│   │   │   ├── qfixapp.cpp
│   │   │   ├── qfixapp.h
│   │   │   ├── qfixapp.manifest
│   │   │   ├── qfixapp.rc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── theicon.ico
│   │   ├── runcompat/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── runcompat.cpp
│   │   │   ├── runcompat.manifest
│   │   │   ├── runcompat.rc
│   │   │   └── sources
│   │   ├── sdbinst/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sdbinst.cpp
│   │   │   ├── sdbinst.rc
│   │   │   ├── sources
│   │   │   └── ver.rc
│   │   ├── shimviewer/
│   │   │   ├── appicon.ico
│   │   │   ├── listview.cpp
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── misc.cpp
│   │   │   ├── pipe.cpp
│   │   │   ├── precomp.h
│   │   │   ├── resource.h
│   │   │   ├── shimview.rc
│   │   │   ├── sources
│   │   │   └── tray.cpp
│   │   ├── smvtest/
│   │   │   ├── common/
│   │   │   │   ├── afxres.h
│   │   │   │   └── common.h
│   │   │   ├── excluded/
│   │   │   │   ├── excluded.aps
│   │   │   │   ├── excluded.cpp
│   │   │   │   ├── excluded.dsp
│   │   │   │   ├── excluded.h
│   │   │   │   ├── excluded.plg
│   │   │   │   ├── excluded.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── log/
│   │   │   │   ├── log.aps
│   │   │   │   ├── log.cpp
│   │   │   │   ├── log.dsp
│   │   │   │   ├── log.dsw
│   │   │   │   ├── log.h
│   │   │   │   ├── log.ncb
│   │   │   │   ├── log.opt
│   │   │   │   ├── log.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── shims/
│   │   │   │   ├── shimmechanismverificationtest1/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── shimmechanismverificationtest1.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── shimmechanismverificationtest13/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── shimmechanismverificationtest1.cpp
│   │   │   │   │   ├── shimmechanismverificationtest3.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── ver.rc
│   │   │   │   ├── shimmechanismverificationtest2/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── shimmechanismverificationtest2.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── ver.rc
│   │   │   │   ├── shimmechanismverificationtest3/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── shimmechanismverificationtest3.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── placefil.txt
│   │   │   │   ├── shimhook.def
│   │   │   │   ├── shimhook.mak
│   │   │   │   └── ver.rc
│   │   │   ├── smvddll/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── smvddll.aps
│   │   │   │   ├── smvddll.cpp
│   │   │   │   ├── smvddll.def
│   │   │   │   ├── smvddll.dsp
│   │   │   │   ├── smvddll.h
│   │   │   │   ├── smvddll.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── smvdrv/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── smvdrv.aps
│   │   │   │   ├── smvdrv.cpp
│   │   │   │   ├── smvdrv.dsp
│   │   │   │   ├── smvdrv.dsw
│   │   │   │   ├── smvdrv.h
│   │   │   │   ├── smvdrv.ncb
│   │   │   │   ├── smvdrv.opt
│   │   │   │   ├── smvdrv.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── smvsdll/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── smvsdll.aps
│   │   │   │   ├── smvsdll.cpp
│   │   │   │   ├── smvsdll.dsp
│   │   │   │   ├── smvsdll.h
│   │   │   │   ├── smvsdll.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── smvtest/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── smvtest.aps
│   │   │   │   ├── smvtest.cpp
│   │   │   │   ├── smvtest.dsp
│   │   │   │   ├── smvtest.h
│   │   │   │   ├── smvtest.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── dirs
│   │   │   ├── placefil.txt
│   │   │   ├── shimtest.dsw
│   │   │   ├── shimtest.ncb
│   │   │   ├── shimtest.opt
│   │   │   └── sources
│   │   ├── toolkit/
│   │   │   ├── act20.exe
│   │   │   ├── apcompat.chm
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   └── sources
│   │   ├── xmlwiz/
│   │   │   ├── makefile
│   │   │   ├── small.ico
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── verread.cpp
│   │   │   ├── verread.h
│   │   │   ├── xmlwiz.cpp
│   │   │   ├── xmlwiz.h
│   │   │   ├── xmlwiz.ico
│   │   │   ├── xmlwiz.rc
│   │   │   └── xmlwizres.h
│   │   └── dirs
│   ├── windowsupdate/
│   │   ├── installer/
│   │   │   ├── cqueue.cpp
│   │   │   ├── cqueue.h
│   │   │   ├── enumdir.cpp
│   │   │   ├── enumdir.h
│   │   │   ├── enumfn.cpp
│   │   │   ├── eventlog.cpp
│   │   │   ├── eventlog.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── precomp.h
│   │   │   ├── registry.cpp
│   │   │   ├── registry.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── systemrestore.cpp
│   │   │   ├── systemrestore.h
│   │   │   ├── wufns.cpp
│   │   │   ├── wuinst.cpp
│   │   │   ├── wuinst.rc
│   │   │   ├── wulog.cpp
│   │   │   ├── wumain.cpp
│   │   │   ├── wumsg.mc
│   │   │   └── wuuninst.cpp
│   │   └── package/
│   │       ├── _buildpkg.cmd
│   │       ├── buildall.cmd
│   │       ├── buildpkg.cmd
│   │       ├── wuinst.inf
│   │       └── wuuninst.inf
│   ├── dirs
│   └── placefil.txt
├── core/
│   ├── cslpk/
│   │   ├── cstest/
│   │   │   ├── ind_keyb.cxx
│   │   │   ├── ind_keyb.hxx
│   │   │   ├── makefile
│   │   │   ├── precomp.hxx
│   │   │   ├── resource.hxx
│   │   │   ├── sources
│   │   │   ├── textdisp.cxx
│   │   │   ├── textedit.cxx
│   │   │   ├── textrep.cxx
│   │   │   ├── uspglob.hxx
│   │   │   ├── usptest.cxx
│   │   │   ├── usptest.hxx
│   │   │   ├── usptest.ico
│   │   │   ├── usptest.rc
│   │   │   └── usptest.txt
│   │   ├── inc/
│   │   │   ├── afxres.h
│   │   │   ├── otlcbdef.h
│   │   │   ├── otllib.h
│   │   │   ├── otltypes.h
│   │   │   ├── otltypes.inl
│   │   │   └── usp_dbg.hxx
│   │   ├── lpk/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── lpk.def
│   │   │   ├── lpk.h
│   │   │   ├── lpk.rc
│   │   │   ├── lpk_edit.c
│   │   │   ├── lpk_gdi.cxx
│   │   │   ├── lpk_glob.c
│   │   │   ├── lpk_glob.h
│   │   │   ├── lpk_init.cxx
│   │   │   ├── lpk_nls.cxx
│   │   │   ├── lpk_priv.hxx
│   │   │   ├── lpk_user.cxx
│   │   │   ├── lpk_usp.cxx
│   │   │   ├── lpk_usrc.c
│   │   │   ├── makefile.dev
│   │   │   ├── makefile.inc
│   │   │   ├── precomp.hxx
│   │   │   ├── sources.dev
│   │   │   └── sources.inc
│   │   └── dirs
│   ├── dxkernel/
│   │   ├── dxapi/
│   │   │   ├── dxapi.cxx
│   │   │   ├── dxapi.rc
│   │   │   ├── dxapi.src
│   │   │   ├── makefile
│   │   │   ├── precomp.hxx
│   │   │   └── sources
│   │   ├── dxg/
│   │   │   ├── d3d.cxx
│   │   │   ├── d3d.hxx
│   │   │   ├── ddagp.cxx
│   │   │   ├── ddagp.h
│   │   │   ├── ddagpnt.cxx
│   │   │   ├── ddguids.c
│   │   │   ├── ddheap.cxx
│   │   │   ├── ddheap.h
│   │   │   ├── ddheapl.cxx
│   │   │   ├── ddheapr.cxx
│   │   │   ├── ddhmgr.cxx
│   │   │   ├── ddhmgr.hxx
│   │   │   ├── ddkcomp.h
│   │   │   ├── ddpdev.hxx
│   │   │   ├── ddraw.cxx
│   │   │   ├── ddvpe.cxx
│   │   │   ├── debugko.cxx
│   │   │   ├── devlock.hxx
│   │   │   ├── dxg.cxx
│   │   │   ├── dxg.def
│   │   │   ├── dxg.rc
│   │   │   ├── exclude.hxx
│   │   │   ├── makefile
│   │   │   ├── precomp.hxx
│   │   │   └── sources
│   │   ├── dxgthk/
│   │   │   ├── dxgthk.c
│   │   │   ├── dxgthk.def
│   │   │   ├── dxgthk.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── embedded/
│   │   │   ├── makefile
│   │   │   ├── primitive_dxg.sys.sld
│   │   │   ├── primitive_dxgthk.sys.sld
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── ddobj.hxx
│   │   │   ├── ddraw.hxx
│   │   │   └── dxg.h
│   │   └── dirs
│   ├── kmode/
│   │   ├── amd64/
│   │   │   ├── services.stb
│   │   │   ├── sources
│   │   │   └── table.stb
│   │   ├── daytona/
│   │   │   ├── amd64/
│   │   │   │   └── sd-placeholder
│   │   │   ├── ia64/
│   │   │   │   └── sd-placeholder
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── w32rc.rc
│   │   ├── i386/
│   │   │   ├── services.stb
│   │   │   ├── sources
│   │   │   └── table.stb
│   │   ├── ia64/
│   │   │   ├── services.stb
│   │   │   ├── sources
│   │   │   └── table.stb
│   │   ├── keizon/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── w32rc.rc
│   │   ├── wow6432/
│   │   │   ├── amd64/
│   │   │   │   ├── services.stb
│   │   │   │   └── table.stb
│   │   │   ├── i386/
│   │   │   │   ├── services.stb
│   │   │   │   ├── sources
│   │   │   │   └── table.stb
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── w32rc.rc
│   │   ├── dirs
│   │   ├── guids.c
│   │   ├── makefile.inc
│   │   ├── mkit.cmd
│   │   ├── services.tab
│   │   ├── sources.inc
│   │   ├── w32init.c
│   │   ├── w32rc.rc
│   │   ├── win32k.prf
│   │   └── win32k.src
│   ├── ntcon/
│   │   ├── client/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── wow64/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cmdline.c
│   │   │   ├── condll.h
│   │   │   ├── convdm.c
│   │   │   ├── ctrlc.c
│   │   │   ├── dbcs.c
│   │   │   ├── dirs
│   │   │   ├── dllinit.c
│   │   │   ├── getset.c
│   │   │   ├── iostubs.c
│   │   │   ├── ntwow64c.h
│   │   │   ├── precomp.h
│   │   │   ├── private.c
│   │   │   ├── sources.inc
│   │   │   └── stream.c
│   │   ├── conime/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── fe/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── conime.c
│   │   │   ├── conime.def
│   │   │   ├── conime.ico
│   │   │   ├── conime.rc
│   │   │   ├── conimep.h
│   │   │   ├── consubs.c
│   │   │   ├── country.c
│   │   │   ├── country2.c
│   │   │   ├── country3.c
│   │   │   ├── dirs
│   │   │   ├── globals.h
│   │   │   ├── imefull.c
│   │   │   ├── precomp.h
│   │   │   └── sources.inc
│   │   ├── embedded/
│   │   │   ├── console.sld
│   │   │   ├── console_ime_{57ab8da1-6e55-40df-89bb-7c5639e20113}.sld
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── exts/
│   │   │   ├── conexts.c
│   │   │   ├── conexts.rc
│   │   │   ├── exts.h
│   │   │   ├── genuedef.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── stdext64.c
│   │   │   └── stdext64.h
│   │   ├── inc/
│   │   │   ├── conime.h
│   │   │   ├── conmsg.h
│   │   │   ├── convarea.h
│   │   │   ├── eudc.h
│   │   │   ├── foncache.h
│   │   │   ├── font.h
│   │   │   ├── input.h
│   │   │   ├── machine.h
│   │   │   ├── output.h
│   │   │   └── server.h
│   │   ├── server/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── _output.h
│   │   │   ├── _priv.h
│   │   │   ├── _stream.h
│   │   │   ├── bitmap.c
│   │   │   ├── clipbrd.c
│   │   │   ├── cmdline.c
│   │   │   ├── cmdline.h
│   │   │   ├── conexts.def
│   │   │   ├── consrv.def
│   │   │   ├── consrv.h
│   │   │   ├── constubs.c
│   │   │   ├── conv.h
│   │   │   ├── convarea.c
│   │   │   ├── cursor.c
│   │   │   ├── dbcs.c
│   │   │   ├── dbcs.h
│   │   │   ├── directio.c
│   │   │   ├── directio.h
│   │   │   ├── dirs
│   │   │   ├── dispatch.c
│   │   │   ├── dispatch.h
│   │   │   ├── eudc.c
│   │   │   ├── find.c
│   │   │   ├── foncache.c
│   │   │   ├── getset.c
│   │   │   ├── globals.h
│   │   │   ├── handle.c
│   │   │   ├── hard.c
│   │   │   ├── input.c
│   │   │   ├── link.c
│   │   │   ├── makefile.inc
│   │   │   ├── menu.c
│   │   │   ├── menu.h
│   │   │   ├── misc.c
│   │   │   ├── output.c
│   │   │   ├── precomp.h
│   │   │   ├── private.c
│   │   │   ├── res.rc
│   │   │   ├── resize.c
│   │   │   ├── share.c
│   │   │   ├── sources.inc
│   │   │   ├── srvinit.c
│   │   │   ├── srvvdm.c
│   │   │   ├── stream.c
│   │   │   └── stream.h
│   │   ├── test/
│   │   │   ├── alloc/
│   │   │   │   ├── alloc.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── attach/
│   │   │   │   ├── attach.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── detach/
│   │   │   │   ├── detach.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── graph/
│   │   │   │   ├── graph.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── merge/
│   │   │   │   ├── makefile
│   │   │   │   ├── merge.c
│   │   │   │   └── sources
│   │   │   ├── mode/
│   │   │   │   ├── makefile
│   │   │   │   ├── mode.c
│   │   │   │   └── sources
│   │   │   ├── palette/
│   │   │   │   ├── makefile
│   │   │   │   ├── palette.c
│   │   │   │   └── sources
│   │   │   ├── proc_out/
│   │   │   │   ├── makefile
│   │   │   │   ├── proc_out.c
│   │   │   │   └── sources
│   │   │   ├── scroll/
│   │   │   │   ├── makefile
│   │   │   │   ├── scroll.c
│   │   │   │   └── sources
│   │   │   ├── tdisp/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── tdisp.c
│   │   │   ├── wait/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── wait.c
│   │   │   ├── writescy/
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   └── writescy.c
│   │   │   ├── dirs
│   │   │   └── readme.txt
│   │   └── dirs
│   ├── ntgdi/
│   │   ├── apps/
│   │   │   ├── gdistats/
│   │   │   │   ├── gdistats.c
│   │   │   │   ├── gdistats.h
│   │   │   │   ├── gdistats.rc
│   │   │   │   ├── gs.ico
│   │   │   │   ├── gs_dlg.h
│   │   │   │   ├── gsysqry.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── newdisp/
│   │   │   │   ├── makefile
│   │   │   │   ├── newdisp.c
│   │   │   │   ├── newdisp.htm
│   │   │   │   ├── newdisp.rc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── client/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── gdiplus/
│   │   │   │   ├── gdiplus.def
│   │   │   │   ├── gpprefix.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── usermode.c
│   │   │   │   └── usermode.h
│   │   │   ├── keizon/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── cmpexch.asm
│   │   │   │   │   └── sources
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── bitmap.c
│   │   │   ├── cfont.c
│   │   │   ├── cliumpd.h
│   │   │   ├── csxobj.cxx
│   │   │   ├── csxobj.hxx
│   │   │   ├── d3d.c
│   │   │   ├── d3dstub.h
│   │   │   ├── dcmod.c
│   │   │   ├── dcquery.c
│   │   │   ├── ddraw.c
│   │   │   ├── ddstub.h
│   │   │   ├── dirs
│   │   │   ├── dllinit.c
│   │   │   ├── drawstream.c
│   │   │   ├── dvpe.c
│   │   │   ├── emfspool.cxx
│   │   │   ├── emfspool.hxx
│   │   │   ├── fareast.c
│   │   │   ├── firewall.h
│   │   │   ├── font.c
│   │   │   ├── font.h
│   │   │   ├── gdi.rc
│   │   │   ├── gdi32.def
│   │   │   ├── gdi32.prf
│   │   │   ├── gdiicm.h
│   │   │   ├── glsup.c
│   │   │   ├── glsup.h
│   │   │   ├── icm.c
│   │   │   ├── image.c
│   │   │   ├── ldc.c
│   │   │   ├── linedda.c
│   │   │   ├── local.c
│   │   │   ├── local.h
│   │   │   ├── makefile.inc
│   │   │   ├── mem.c
│   │   │   ├── metadef.h
│   │   │   ├── metafile.cxx
│   │   │   ├── metarec.cxx
│   │   │   ├── metarec.h
│   │   │   ├── metasup.cxx
│   │   │   ├── mf16.h
│   │   │   ├── mfdc.cxx
│   │   │   ├── mfdc.hxx
│   │   │   ├── mfplay16.c
│   │   │   ├── mfrec.cxx
│   │   │   ├── mfrec.hxx
│   │   │   ├── mfrec16.c
│   │   │   ├── mfrec16.h
│   │   │   ├── nlsconv.c
│   │   │   ├── nlsconv.h
│   │   │   ├── object.c
│   │   │   ├── output.c
│   │   │   ├── pal.c
│   │   │   ├── path.c
│   │   │   ├── pixelfmt.c
│   │   │   ├── poly.c
│   │   │   ├── precomp.h
│   │   │   ├── print.c
│   │   │   ├── proxyport.h
│   │   │   ├── rectl.hxx
│   │   │   ├── region.c
│   │   │   ├── script.c
│   │   │   ├── sources.inc
│   │   │   ├── ufi.c
│   │   │   ├── umpd.cxx
│   │   │   ├── umpd.hxx
│   │   │   ├── umpdddi.def
│   │   │   ├── umpddrv.c
│   │   │   ├── umpdeng.c
│   │   │   ├── winppi.def
│   │   │   └── xform.c
│   │   ├── dciman/
│   │   │   ├── dciman.c
│   │   │   ├── dciman.rc
│   │   │   ├── dciman32.def
│   │   │   ├── dllinit.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── debug/
│   │   │   └── gdiview/
│   │   │       ├── debug.cpp
│   │   │       ├── debug.h
│   │   │       ├── gdiview.cpp
│   │   │       ├── makefile
│   │   │       ├── output.cpp
│   │   │       ├── output.h
│   │   │       └── sources
│   │   ├── doc/
│   │   │   ├── gdidebug.doc
│   │   │   ├── sync.doc
│   │   │   └── syncchng.doc
│   │   ├── embedded/
│   │   │   ├── gdi.sld
│   │   │   ├── makefile
│   │   │   ├── mf3216.sld
│   │   │   ├── primitive_gdi32.dll.sld
│   │   │   ├── sources
│   │   │   └── t2embed.sld
│   │   ├── fondrv/
│   │   │   ├── bmfd/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── convert.asm
│   │   │   │   │   └── sources
│   │   │   │   ├── bmfd.rc
│   │   │   │   ├── cvt.h
│   │   │   │   ├── fd.h
│   │   │   │   ├── fdcvt.c
│   │   │   │   ├── fdfc.c
│   │   │   │   ├── fdquery.c
│   │   │   │   ├── fon16.c
│   │   │   │   ├── fon32.c
│   │   │   │   ├── fon32.h
│   │   │   │   ├── fontfile.c
│   │   │   │   ├── fontfile.h
│   │   │   │   ├── makefile
│   │   │   │   ├── simulate.c
│   │   │   │   ├── simulate.h
│   │   │   │   ├── sources
│   │   │   │   └── stretch.c
│   │   │   ├── tt/
│   │   │   │   ├── kdexts/
│   │   │   │   │   ├── kdexts.cxx
│   │   │   │   │   ├── kdexts.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ttexts.cxx
│   │   │   │   │   └── ttkdx.def
│   │   │   │   ├── mssipotf/
│   │   │   │   │   ├── fs/
│   │   │   │   │   │   ├── fnt.h
│   │   │   │   │   │   ├── fnterr.c
│   │   │   │   │   │   ├── fnterr.h
│   │   │   │   │   │   ├── fontmath.c
│   │   │   │   │   │   ├── fontmath.h
│   │   │   │   │   │   ├── fscaler.c
│   │   │   │   │   │   ├── fscaler.h
│   │   │   │   │   │   ├── fscdefs.h
│   │   │   │   │   │   ├── fsconfig.h
│   │   │   │   │   │   ├── fserror.h
│   │   │   │   │   │   ├── fsglue.c
│   │   │   │   │   │   ├── fsglue.h
│   │   │   │   │   │   ├── fshelper.h
│   │   │   │   │   │   ├── interp.c
│   │   │   │   │   │   ├── interp.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sbit.c
│   │   │   │   │   │   ├── sbit.h
│   │   │   │   │   │   ├── scale.c
│   │   │   │   │   │   ├── scale.h
│   │   │   │   │   │   ├── scanlist.c
│   │   │   │   │   │   ├── scanlist.h
│   │   │   │   │   │   ├── scbitmap.c
│   │   │   │   │   │   ├── scbitmap.h
│   │   │   │   │   │   ├── scendpt.c
│   │   │   │   │   │   ├── scendpt.h
│   │   │   │   │   │   ├── scentry.c
│   │   │   │   │   │   ├── scentry.h
│   │   │   │   │   │   ├── scglobal.h
│   │   │   │   │   │   ├── scgray.h
│   │   │   │   │   │   ├── scline.c
│   │   │   │   │   │   ├── scline.h
│   │   │   │   │   │   ├── scmemory.c
│   │   │   │   │   │   ├── scmemory.h
│   │   │   │   │   │   ├── scspline.c
│   │   │   │   │   │   ├── scspline.h
│   │   │   │   │   │   ├── sfnt.h
│   │   │   │   │   │   ├── sfnt_en.h
│   │   │   │   │   │   ├── sfntaccs.c
│   │   │   │   │   │   ├── sfntaccs.h
│   │   │   │   │   │   ├── sfntoff.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stat.h
│   │   │   │   │   │   └── subpixel.c
│   │   │   │   │   ├── fsverify/
│   │   │   │   │   │   ├── fstrace.c
│   │   │   │   │   │   ├── fstrace.h
│   │   │   │   │   │   ├── fsvconfg.h
│   │   │   │   │   │   ├── fsverify.c
│   │   │   │   │   │   ├── fsverify.h
│   │   │   │   │   │   ├── fsvtst.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── sign/
│   │   │   │   │   │   ├── cryptutil.cpp
│   │   │   │   │   │   ├── cryptutil.h
│   │   │   │   │   │   ├── dsigtable.cpp
│   │   │   │   │   │   ├── dsigtable.h
│   │   │   │   │   │   ├── fileobj.cpp
│   │   │   │   │   │   ├── fileobj.h
│   │   │   │   │   │   ├── glyphexist.cpp
│   │   │   │   │   │   ├── glyphexist.h
│   │   │   │   │   │   ├── hashglyph.cpp
│   │   │   │   │   │   ├── hashglyph.h
│   │   │   │   │   │   ├── htblconst.cpp
│   │   │   │   │   │   ├── htblconst.h
│   │   │   │   │   │   ├── htblglyf.cpp
│   │   │   │   │   │   ├── htblglyf.h
│   │   │   │   │   │   ├── htblpconst.cpp
│   │   │   │   │   │   ├── htblpconst.h
│   │   │   │   │   │   ├── httcfile.cpp
│   │   │   │   │   │   ├── httcfile.h
│   │   │   │   │   │   ├── httffile.cpp
│   │   │   │   │   │   ├── httffile.h
│   │   │   │   │   │   ├── isfont.cpp
│   │   │   │   │   │   ├── isfont.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sign.cpp
│   │   │   │   │   │   ├── sign.h
│   │   │   │   │   │   ├── signature.cpp
│   │   │   │   │   │   ├── signature.h
│   │   │   │   │   │   ├── signerr.cpp
│   │   │   │   │   │   ├── signerr.h
│   │   │   │   │   │   ├── signglobal.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── subset.h
│   │   │   │   │   │   ├── subsetcmap.h
│   │   │   │   │   │   ├── ttcinfo.cpp
│   │   │   │   │   │   ├── ttcinfo.h
│   │   │   │   │   │   ├── ttfinfo.cpp
│   │   │   │   │   │   ├── ttfinfo.h
│   │   │   │   │   │   ├── utilsign.cpp
│   │   │   │   │   │   └── utilsign.h
│   │   │   │   │   ├── sip/
│   │   │   │   │   │   ├── authattr.cpp
│   │   │   │   │   │   ├── authattr.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mssipotf.cpp
│   │   │   │   │   │   ├── mssipotf.def
│   │   │   │   │   │   ├── mssipotf.h
│   │   │   │   │   │   ├── mssipotx.h
│   │   │   │   │   │   ├── sipob.cpp
│   │   │   │   │   │   ├── sipob.h
│   │   │   │   │   │   ├── sipobotf.cpp
│   │   │   │   │   │   ├── sipobotf.h
│   │   │   │   │   │   ├── sipobttc.cpp
│   │   │   │   │   │   ├── sipobttc.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── version.rc
│   │   │   │   │   ├── subset/
│   │   │   │   │   │   ├── ttfacc1/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── ttfacc.c
│   │   │   │   │   │   │   ├── ttfacc.h
│   │   │   │   │   │   │   ├── ttfcntrl.c
│   │   │   │   │   │   │   ├── ttfcntrl.h
│   │   │   │   │   │   │   ├── ttfdcnfg.h
│   │   │   │   │   │   │   ├── ttff.h
│   │   │   │   │   │   │   ├── ttftabl1.c
│   │   │   │   │   │   │   ├── ttftabl1.h
│   │   │   │   │   │   │   └── typedefs.h
│   │   │   │   │   │   ├── ttfdelta/
│   │   │   │   │   │   │   ├── automap.c
│   │   │   │   │   │   │   ├── automap.h
│   │   │   │   │   │   │   ├── basefmt.c
│   │   │   │   │   │   │   ├── gdeffmt.c
│   │   │   │   │   │   │   ├── gposfmt.c
│   │   │   │   │   │   │   ├── gsubfmt.c
│   │   │   │   │   │   │   ├── jstffmt.c
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makeglst.c
│   │   │   │   │   │   │   ├── makeglst.h
│   │   │   │   │   │   │   ├── mergsbit.c
│   │   │   │   │   │   │   ├── mergsbit.h
│   │   │   │   │   │   │   ├── modcmap.c
│   │   │   │   │   │   │   ├── modcmap.h
│   │   │   │   │   │   │   ├── modglyf.c
│   │   │   │   │   │   │   ├── modglyf.h
│   │   │   │   │   │   │   ├── modsbit.c
│   │   │   │   │   │   │   ├── modsbit.h
│   │   │   │   │   │   │   ├── modtable.c
│   │   │   │   │   │   │   ├── modtable.h
│   │   │   │   │   │   │   ├── modtto.c
│   │   │   │   │   │   │   ├── modtto.h
│   │   │   │   │   │   │   ├── mtxcalc.c
│   │   │   │   │   │   │   ├── mtxcalc.h
│   │   │   │   │   │   │   ├── readff.c
│   │   │   │   │   │   │   ├── readff.h
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── symbol.c
│   │   │   │   │   │   │   ├── symbol.h
│   │   │   │   │   │   │   ├── ttfdelta.c
│   │   │   │   │   │   │   ├── ttfdelta.h
│   │   │   │   │   │   │   ├── ttferror.h
│   │   │   │   │   │   │   ├── ttfmerge.c
│   │   │   │   │   │   │   ├── ttfmerge.h
│   │   │   │   │   │   │   ├── ttftable.c
│   │   │   │   │   │   │   ├── ttftable.h
│   │   │   │   │   │   │   ├── ttmem.c
│   │   │   │   │   │   │   ├── ttmem.h
│   │   │   │   │   │   │   ├── ttodepen.c
│   │   │   │   │   │   │   ├── ttodepen.h
│   │   │   │   │   │   │   ├── ttoerror.c
│   │   │   │   │   │   │   ├── ttoerror.h
│   │   │   │   │   │   │   ├── ttofile.c
│   │   │   │   │   │   │   ├── ttofile.h
│   │   │   │   │   │   │   ├── ttofmt.h
│   │   │   │   │   │   │   ├── ttostruc.h
│   │   │   │   │   │   │   ├── ttoutil.c
│   │   │   │   │   │   │   ├── ttoutil.h
│   │   │   │   │   │   │   ├── util.c
│   │   │   │   │   │   │   └── util.h
│   │   │   │   │   │   └── dirs
│   │   │   │   │   └── dirs
│   │   │   │   ├── sbit/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── addtable.exe
│   │   │   │   │   ├── b5.bdf
│   │   │   │   │   ├── b6.bdf
│   │   │   │   │   ├── b7.bdf
│   │   │   │   │   ├── b8.bdf
│   │   │   │   │   ├── lucon.ttf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makesbit.bat
│   │   │   │   │   ├── sbit.cxx
│   │   │   │   │   ├── sbit.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── table.h
│   │   │   │   │   ├── tt.cxx
│   │   │   │   │   ├── ttfdump.exe
│   │   │   │   │   └── util.cxx
│   │   │   │   ├── scaler/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── math386.asm
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── clientif.doc
│   │   │   │   │   ├── fnt.h
│   │   │   │   │   ├── fnterr.c
│   │   │   │   │   ├── fnterr.h
│   │   │   │   │   ├── fontmath.c
│   │   │   │   │   ├── fontmath.h
│   │   │   │   │   ├── fscaler.c
│   │   │   │   │   ├── fscaler.h
│   │   │   │   │   ├── fscdefs.h
│   │   │   │   │   ├── fsconfig.h
│   │   │   │   │   ├── fserror.h
│   │   │   │   │   ├── fsglue.c
│   │   │   │   │   ├── fsglue.h
│   │   │   │   │   ├── fshelper.h
│   │   │   │   │   ├── interp.c
│   │   │   │   │   ├── interp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sbit.c
│   │   │   │   │   ├── sbit.h
│   │   │   │   │   ├── scale.c
│   │   │   │   │   ├── scale.h
│   │   │   │   │   ├── scanlist.c
│   │   │   │   │   ├── scanlist.h
│   │   │   │   │   ├── scbitmap.c
│   │   │   │   │   ├── scbitmap.h
│   │   │   │   │   ├── scendpt.c
│   │   │   │   │   ├── scendpt.h
│   │   │   │   │   ├── scentry.c
│   │   │   │   │   ├── scentry.h
│   │   │   │   │   ├── scglobal.h
│   │   │   │   │   ├── scgray.h
│   │   │   │   │   ├── scline.c
│   │   │   │   │   ├── scline.h
│   │   │   │   │   ├── scmemory.c
│   │   │   │   │   ├── scmemory.h
│   │   │   │   │   ├── scspline.c
│   │   │   │   │   ├── scspline.h
│   │   │   │   │   ├── sfnt.h
│   │   │   │   │   ├── sfnt_en.h
│   │   │   │   │   ├── sfntaccs.c
│   │   │   │   │   ├── sfntaccs.h
│   │   │   │   │   ├── sfntoff.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stat.h
│   │   │   │   │   └── subpixel.c
│   │   │   │   ├── ttfd/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gdiplus/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── cvt.h
│   │   │   │   │   ├── dbg.c
│   │   │   │   │   ├── dbg.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── fd.h
│   │   │   │   │   ├── fd_poly.c
│   │   │   │   │   ├── fd_query.c
│   │   │   │   │   ├── fdfc.c
│   │   │   │   │   ├── fdfon.c
│   │   │   │   │   ├── fdsem.h
│   │   │   │   │   ├── fontfile.c
│   │   │   │   │   ├── fontfile.h
│   │   │   │   │   ├── fot16.c
│   │   │   │   │   ├── service.c
│   │   │   │   │   ├── service.h
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── tt.h
│   │   │   │   │   ├── ttfd.rc
│   │   │   │   │   ├── vdmx.c
│   │   │   │   │   ├── vertical.c
│   │   │   │   │   └── xform.h
│   │   │   │   └── dirs
│   │   │   ├── vtfd/
│   │   │   │   ├── fd.h
│   │   │   │   ├── fdcvt.c
│   │   │   │   ├── fdfc.c
│   │   │   │   ├── fdquery.c
│   │   │   │   ├── fontfile.c
│   │   │   │   ├── fontfile.h
│   │   │   │   ├── makefile
│   │   │   │   ├── service.h
│   │   │   │   ├── sources
│   │   │   │   └── vtfd.rc
│   │   │   └── dirs
│   │   ├── fonts/
│   │   │   ├── 120dpi/
│   │   │   │   ├── bang.ico
│   │   │   │   ├── combo.bmp
│   │   │   │   ├── cross.cur
│   │   │   │   ├── dmnodrop.cur
│   │   │   │   ├── down.bmp
│   │   │   │   ├── downd.bmp
│   │   │   │   ├── downi.bmp
│   │   │   │   ├── hand.ico
│   │   │   │   ├── ibeam.cur
│   │   │   │   ├── icon.cur
│   │   │   │   ├── left.bmp
│   │   │   │   ├── leftd.bmp
│   │   │   │   ├── lefti.bmp
│   │   │   │   ├── max.bmp
│   │   │   │   ├── maxd.bmp
│   │   │   │   ├── min.bmp
│   │   │   │   ├── mind.bmp
│   │   │   │   ├── mnarrow.bmp
│   │   │   │   ├── normal.cur
│   │   │   │   ├── note.ico
│   │   │   │   ├── obtncorn.bmp
│   │   │   │   ├── obtsize.bmp
│   │   │   │   ├── obutton.bmp
│   │   │   │   ├── ocheck.bmp
│   │   │   │   ├── oclose.bmp
│   │   │   │   ├── odown.bmp
│   │   │   │   ├── oleft.bmp
│   │   │   │   ├── ored.bmp
│   │   │   │   ├── orest.bmp
│   │   │   │   ├── oright.bmp
│   │   │   │   ├── osize.bmp
│   │   │   │   ├── oup.bmp
│   │   │   │   ├── ozoom.bmp
│   │   │   │   ├── ques.ico
│   │   │   │   ├── restore.bmp
│   │   │   │   ├── restored.bmp
│   │   │   │   ├── right.bmp
│   │   │   │   ├── rightd.bmp
│   │   │   │   ├── righti.bmp
│   │   │   │   ├── sample.ico
│   │   │   │   ├── size.cur
│   │   │   │   ├── sizeall.cur
│   │   │   │   ├── sizenesw.cur
│   │   │   │   ├── sizens.cur
│   │   │   │   ├── sizenwse.cur
│   │   │   │   ├── sizewe.cur
│   │   │   │   ├── sysmenu.bmp
│   │   │   │   ├── up.bmp
│   │   │   │   ├── up.cur
│   │   │   │   ├── upd.bmp
│   │   │   │   ├── upi.bmp
│   │   │   │   ├── wait.cur
│   │   │   │   └── window.ico
│   │   │   ├── binplace/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cht/
│   │   │   │   ├── app950.fon
│   │   │   │   ├── bootfont.950
│   │   │   │   ├── c8514fix.fon
│   │   │   │   ├── c8514oem.fon
│   │   │   │   ├── c8514sys.fon
│   │   │   │   ├── cvgafix.fon
│   │   │   │   ├── cvgasys.fon
│   │   │   │   ├── kaiu.ttf
│   │   │   │   ├── makefile
│   │   │   │   ├── mingliu.ttc
│   │   │   │   ├── sources
│   │   │   │   └── vga950.fon
│   │   │   ├── embedded/
│   │   │   │   ├── fonts_8514fix_fon_{e62898e2-d0f9-459e-b392-724f78208a0a}.sld
│   │   │   │   ├── fonts_8514fixg_fon_{d8157a30-fff0-4690-b698-5c07a22adaf2}.sld
│   │   │   │   ├── fonts_8514fixr_fon_{168e4e6b-6787-4c1e-bf90-d6d61c8cace9}.sld
│   │   │   │   ├── fonts_8514oem_fon_{fafbabf8-5e71-40c5-ad65-99b661b1fb87}.sld
│   │   │   │   ├── fonts__courer_{74f6733a-0e4b-4b04-8626-ab6bc7e26a27}.sld
│   │   │   │   ├── fonts__cp437-120_{96fb53d7-7832-4ee0-80ff-07b0d10a9b50}.sld
│   │   │   │   ├── fonts__cp437-96_{8876c2ae-2310-4674-93cf-eff90b31c98f}.sld
│   │   │   │   ├── fonts__cp720-120_{11095128-9549-4b67-a7cc-c4b61e9f3819}.sld
│   │   │   │   ├── fonts__cp720-96_{f0ce08b7-71e6-4ef3-a20f-7546e33dd271}.sld
│   │   │   │   ├── fonts__cp737-120_{69082d3f-5778-4762-af47-cbf64f4f0e06}.sld
│   │   │   │   ├── fonts__cp737-96_{e222bd40-538c-462f-ae1b-2f874b05cf10}.sld
│   │   │   │   ├── fonts__cp775-120_{2e110190-347a-49e5-9c95-b774da6b74ae}.sld
│   │   │   │   ├── fonts__cp775-96_{9636121b-a4c1-41d9-a080-9d2beaa9f4c4}.sld
│   │   │   │   ├── fonts__cp850-120_{b3917841-5a7d-4d99-8253-2e4007da0dc4}.sld
│   │   │   │   ├── fonts__cp850-96_{a61b03a4-7090-46b0-aeb5-c923b1400d80}.sld
│   │   │   │   ├── fonts__cp852-120_{188d016f-1acc-4f48-b37d-1f8ab0b2fed3}.sld
│   │   │   │   ├── fonts__cp852-96_{a61b03a4-7090-46b0-aeb5-c923b1400d80}.sld
│   │   │   │   ├── fonts__cp855-120_{75c1b4bf-b44b-4111-b63c-b0667ec05123}.sld
│   │   │   │   ├── fonts__cp855-96_{f323e924-ae04-4113-9f7c-396c2182c2ae}.sld
│   │   │   │   ├── fonts__cp857-120_{2151f652-b5d5-4746-b54e-cfa854975dd9}.sld
│   │   │   │   ├── fonts__cp857-96_{d22d48a1-3cd8-4980-9c29-f81e3c3b4cbd}.sld
│   │   │   │   ├── fonts__cp860-120_{a58a370d-b5b6-4fb1-929c-c505da4b3cf7}.sld
│   │   │   │   ├── fonts__cp860-96_{4a72f2f3-fee6-4b43-b670-7fa1c24d8e54}.sld
│   │   │   │   ├── fonts__cp861-120_{a70ee8dc-28b1-4ade-8655-1b5c21659519}.sld
│   │   │   │   ├── fonts__cp861-96_{5ec911b5-61f1-4b69-95e1-d20f7372cfed}.sld
│   │   │   │   ├── fonts__cp862-120_{e8f87b34-57e7-4b89-a3d9-ba470180e390}.sld
│   │   │   │   ├── fonts__cp862-96_{23387d94-9b2e-4a01-ad84-188c9e0dd293}.sld
│   │   │   │   ├── fonts__cp863-120_{cead4058-6715-42cf-8176-41574fce6c89}.sld
│   │   │   │   ├── fonts__cp863-96_{19ae058a-38fc-4100-94c5-1e45a8b70329}.sld
│   │   │   │   ├── fonts__cp865-120_{018cd13d-6cbc-4112-871a-a27ed03415e1}.sld
│   │   │   │   ├── fonts__cp865-96_{05b1ce62-dd21-476b-affd-9479d8a71882}.sld
│   │   │   │   ├── fonts__cp866-120_{fbec5d67-47a0-4c26-9e23-63714a540317}.sld
│   │   │   │   ├── fonts__cp866-96_{7afd7f3f-3b93-4746-a992-2eb860a6bfb1}.sld
│   │   │   │   ├── fonts__cp869-120_{1f830773-d7d5-4caa-9d66-3bc9106eda7f}.sld
│   │   │   │   ├── fonts__cp869-96_{a3d2ff98-9af6-43f3-aab5-3d9670d9976f}.sld
│   │   │   │   ├── fonts__dos869_{61fe23e0-3613-465e-b9aa-277b19b5dca9}.sld
│   │   │   │   ├── fonts__ega_{18dc84b9-b136-4a54-a59a-ed2d8ce06008}.sld
│   │   │   │   ├── fonts__font_directory_setup_{4b9e38fa-6be2-47f0-983f-8fd7a093d4c1}.sld
│   │   │   │   ├── fonts__font_mapper_{e45e3276-d85a-4866-b367-3c7303cb1c69}.sld
│   │   │   │   ├── fonts__indic_languages_fonts_{e7facc6c-c50a-4215-8bfb-6a3c375952d4}.sld
│   │   │   │   ├── fonts__ms_dialog_light_8_120.sld
│   │   │   │   ├── fonts__ms_dialog_light_8_{105fa9e6-d1ad-4a67-922c-bfe74f7fdddc}.sld
│   │   │   │   ├── fonts__msdlg874_fon.sld
│   │   │   │   ├── fonts__script_bitmap_font_{d4b364e4-ff45-48dd-a61f-b5d534174a62}.sld
│   │   │   │   ├── fonts__small_fonts_8514a_res_{f3153ae0-9580-4c55-90cc-5759db57cebb}.sld
│   │   │   │   ├── fonts__small_fonts_vga_res_{c36fc17b-44f1-4cd3-a686-5e91b45939a7}.sld
│   │   │   │   ├── fonts__svgasys_{e310ca3c-9d8e-4f92-801f-c37c4d18019d}.sld
│   │   │   │   ├── fonts__symbolf_{d4fb4475-c0e1-4e7e-bc82-8da1bd9bcd56}.sld
│   │   │   │   ├── fonts__upcebi.ttf_{aedc73a3-26a5-4390-a498-100636c54f54}.sld
│   │   │   │   ├── fonts__vga737_{837639e0-d277-4669-a73f-0724631c8c06}.sld
│   │   │   │   ├── fonts__vgaf874_{cacc617d-e5b6-4ca1-8eed-3afb49dec98d}.sld
│   │   │   │   ├── fonts__western_europe_font_substitute_{0adc05b7-401a-4ad9-b5c6-8a447b71181c}.sld
│   │   │   │   ├── fonts_app850_fon_{32ad1ee4-25bd-4c3e-9714-a4a534ab5de0}.sld
│   │   │   │   ├── fonts_arabic_bitmap___truetype_fonts_{12bc4358-9b4d-4f91-a05f-954c97493b4d}.sld
│   │   │   │   ├── fonts_arabic_font_subsititute_fonts_{287fd1aa-095a-42bd-b9b7-ee3180ba6c37}.sld
│   │   │   │   ├── fonts_arial_bold_italic_{0182c300-874d-4829-9b36-e75c65cd0310}.sld
│   │   │   │   ├── fonts_arial_bold_{efb65056-ff6a-4e19-b307-e18dbded145c}.sld
│   │   │   │   ├── fonts_arial_italic_{1b220dfa-8983-4155-b3ca-32b927a4b64d}.sld
│   │   │   │   ├── fonts_arial_{6f08b1ba-c1a1-4666-8bf6-682203f332bc}.sld
│   │   │   │   ├── fonts_ariel_black_{4babcc3f-afc9-48ab-b571-c50f08764d93}.sld
│   │   │   │   ├── fonts_baltic_bitmap_fonts_{28da1958-4b64-48b4-9607-260e8fb587c8}.sld
│   │   │   │   ├── fonts_baltic_font_substitute_{07e7653c-7fdc-4eac-9b3d-443bbfc31bb4}.sld
│   │   │   │   ├── fonts_central_europe_bitmap_fonts_{7ab93581-fbdf-45ce-a271-0e03d7f6f894}.sld
│   │   │   │   ├── fonts_central_europe_font_substitute_{813383a2-c703-4725-8606-97008a73b5bc}.sld
│   │   │   │   ├── fonts_cga40850_fon_{6b631eed-73f3-45d5-8f2c-37302f7d77f0}.sld
│   │   │   │   ├── fonts_cga40woa_fon_{e6dd3b20-e1d9-4b7c-ab6c-407cf6cec00c}.sld
│   │   │   │   ├── fonts_cga80850_fon_{cc82459e-efd1-4657-9df5-2ae2c1b96d1b}.sld
│   │   │   │   ├── fonts_cga80woa_fon_{91d9aa5c-65f0-491d-bce0-049bf98435e3}.sld
│   │   │   │   ├── fonts_chinese_(simplified)_bitmap___truetype_fonts_{6fa9729d-4c87-42b8-9eab-a1528f527de0}.sld
│   │   │   │   ├── fonts_chinese_(simplified)_font_substitutes_{d4c667e3-6fa7-4c62-880f-d6c0d7fbb90d}.sld
│   │   │   │   ├── fonts_chinese_(traditional)_bitmap___truetype_fonts_{4bc48025-9c3f-4572-80ff-3d13da5907fd}.sld
│   │   │   │   ├── fonts_chinese_(traditional)_font_substitutes_{a4efeb94-d5cc-4de1-b238-d1e9e6077a13}.sld
│   │   │   │   ├── fonts_comic_sans_bold_{4db2c0dc-081a-4fe1-aa3f-986d59082fe0}.sld
│   │   │   │   ├── fonts_comic_sans_{8e5d631d-3752-40ed-94df-545a898a5459}.sld
│   │   │   │   ├── fonts_coure_fon_{f0c8fafa-3d68-43c8-a01e-c6d547b5821a}.sld
│   │   │   │   ├── fonts_courf_fon_{e82c5448-844a-42ea-90a8-ecbc7acca9d1}.sld
│   │   │   │   ├── fonts_courier_bold_italic_{e0b158b5-f620-4eb0-a593-96bf1177f574}.sld
│   │   │   │   ├── fonts_courier_bold_{757018e2-26c1-4204-bcd7-5ec641fc8b24}.sld
│   │   │   │   ├── fonts_courier_italic_{b84a986a-308e-4e16-af1f-8d3abccba60a}.sld
│   │   │   │   ├── fonts_courier_{ca64b406-0b4c-4709-9b06-74d8dd3510d3}.sld
│   │   │   │   ├── fonts_cyrillic_bitmap_fonts_{80758ead-3b0a-444c-b5a7-2a082343015f}.sld
│   │   │   │   ├── fonts_cyrillic_font_substitute_{6b8648ee-a467-41f4-a0fb-1a8814d4b9fa}.sld
│   │   │   │   ├── fonts_dosapp_fon_{d1a8c08d-7ef9-4f55-aa63-1ed370499708}.sld
│   │   │   │   ├── fonts_dpi-120_{74e832ee-116a-48c3-a07f-403e0f5d58c2}.sld
│   │   │   │   ├── fonts_dpi-96_{9125630e-d948-4710-98e2-dff6fb6f98bc}.sld
│   │   │   │   ├── fonts_ega40850_fon_{07aa9e73-46a6-447d-8c4c-5e016aab2e2a}.sld
│   │   │   │   ├── fonts_ega40woa_fon_{39764f19-9afc-4b32-896f-9f0dba720183}.sld
│   │   │   │   ├── fonts_ega80850_fon_{a710557d-3e5f-457b-b61e-00321c5b98e4}.sld
│   │   │   │   ├── fonts_ega80woa_fon_{ca3f0f18-cabf-44be-802f-0509bff29a41}.sld
│   │   │   │   ├── fonts_franklin_gothic_medium_italic_{21c3d53e-4309-4e42-ba5f-265af551e780}.sld
│   │   │   │   ├── fonts_franklin_gothic_medium_{0ba90009-141c-4477-9616-b51a0e00de24}.sld
│   │   │   │   ├── fonts_georgia_bold_italic_{c40904af-c3fe-42d1-a2ff-bd2ea4c661fe}.sld
│   │   │   │   ├── fonts_georgia_bold_{d053afb1-4046-423e-bdfd-a394341eb06c}.sld
│   │   │   │   ├── fonts_georgia_italic_{77868641-ab96-4df8-8fc3-fca7a6255048}.sld
│   │   │   │   ├── fonts_georgia_{6ebbb6b6-bd41-4f0f-b7a5-d546110331f2}.sld
│   │   │   │   ├── fonts_georgian_fonts_{e7af2280-fe66-432d-8294-5a86cb235d07}.sld
│   │   │   │   ├── fonts_greek_bitmap_fonts_{f632d80a-7ebe-4fe7-aad0-834a71017978}.sld
│   │   │   │   ├── fonts_greek_font_substitute_{cfecd91d-7412-43f8-a5f4-06290f7371ad}.sld
│   │   │   │   ├── fonts_hebrew_bitmap___truetype_fonts_{01539432-aba3-43ca-a5e2-6ad90ae066e2}.sld
│   │   │   │   ├── fonts_hebrew_font_substitute_{7ff7818f-6f92-4258-b51f-d42f11c19998}.sld
│   │   │   │   ├── fonts_impact_{0e623331-6551-4024-89e1-dc8903f8f98d}.sld
│   │   │   │   ├── fonts_japanese_bitmap___truetype_fonts_{90968bdf-9d7b-4a21-858e-2b5274fc68c9}.sld
│   │   │   │   ├── fonts_japanese_font_substitutes_{7f575b75-fa5b-4533-a37b-2ae45e8bc8ed}.sld
│   │   │   │   ├── fonts_korean_bitmap___truetype_fonts_{2d164775-5471-4190-be4d-9c6c2abf5778}.sld
│   │   │   │   ├── fonts_korean_font_substitutes_{d2cce5c5-ef90-4f39-ab02-ae085ddc0a39}.sld
│   │   │   │   ├── fonts_lucida_console_{408a9e01-4ed4-4f9f-9934-54879505c4f9}.sld
│   │   │   │   ├── fonts_lucida_sans_unicode_{a4e5654a-6eae-4651-9680-4e2aa7f98581}.sld
│   │   │   │   ├── fonts_marlett.sld
│   │   │   │   ├── fonts_microsoft_san_serif_{fcaa6b4c-3b6b-439c-9264-4989bbd6be5e}.sld
│   │   │   │   ├── fonts_modern_{cb8f5e33-cc1e-4f74-8d4d-d42bd89aca98}.sld
│   │   │   │   ├── fonts_noncp1252_font_substitute_{7ec148cc-b247-4a2a-8f82-568f5ce722ea}.sld
│   │   │   │   ├── fonts_pala_bold_italic_{f8dd1068-2da1-4645-801c-502ff5242256}.sld
│   │   │   │   ├── fonts_pala_bold_{c967deab-d1e2-426d-89b9-cd267223ce16}.sld
│   │   │   │   ├── fonts_pala_italic_{bc9d4a4b-8186-42d6-9460-ca4ba826fdc5}.sld
│   │   │   │   ├── fonts_pala_{7d63eb1b-8228-4a9b-bb44-31a509d30704}.sld
│   │   │   │   ├── fonts_roman_bitmap_font_{289b0e07-17f9-44d4-a655-9317f0bd89d4}.sld
│   │   │   │   ├── fonts_serife_fon_{85db4580-d04c-4ec6-b0ee-628afe32069e}.sld
│   │   │   │   ├── fonts_seriff_fon_{2122f4f3-3c7d-4207-b845-37ea765ccb14}.sld
│   │   │   │   ├── fonts_sserife_fon_{1df1d925-d6a9-483d-a3e3-cc7976545d78}.sld
│   │   │   │   ├── fonts_sseriff_fon_{0d8ad96d-f786-468d-920a-695db97382ed}.sld
│   │   │   │   ├── fonts_symbol_vga_res_{2fd05888-639e-4e1e-83cd-6a3763df34ab}.sld
│   │   │   │   ├── fonts_symbol_{90286f0d-b97c-4ef4-826a-f4ff4be04f08}.sld
│   │   │   │   ├── fonts_tahoma_bold_{10265f9e-adec-4aff-8cb4-3e43fce09ee2}.sld
│   │   │   │   ├── fonts_tahoma_{74cfa9b6-30aa-4332-a86c-b2ce38c7d825}.sld
│   │   │   │   ├── fonts_thai_bitmap___truetype_fonts_{5b576fdb-d541-4c12-955b-23f997f78c78}.sld
│   │   │   │   ├── fonts_thai_font_substitute_{91c51277-fe4e-49d9-a4ea-e312aeac0ac9}.sld
│   │   │   │   ├── fonts_times_new_roman_bold_italic_{d9453cbe-07f3-4ff7-ae92-e65bfe06de85}.sld
│   │   │   │   ├── fonts_times_new_roman_bold_{281b97ad-c61a-4dde-9218-1fb08b9a35ef}.sld
│   │   │   │   ├── fonts_times_new_roman_italic_{a779d6bd-7718-4de9-9de5-738339cc0065}.sld
│   │   │   │   ├── fonts_times_new_roman_{48afcd92-3f7c-4717-8ba8-ce2ea72feac5}.sld
│   │   │   │   ├── fonts_trebuc_bold_italic_{ebe2cb10-51c3-4628-b3df-b968ab48caa1}.sld
│   │   │   │   ├── fonts_trebuc_bold_{93db6e7c-f195-4898-aaf3-52fd06defc72}.sld
│   │   │   │   ├── fonts_trebuc_italic_{5b8ee344-2b78-48ed-9a9e-760b2a3c4db5}.sld
│   │   │   │   ├── fonts_trebuc_{f2826b32-4c1f-416f-bdd9-a9a1ac2b35c0}.sld
│   │   │   │   ├── fonts_turkish_bitmap_fonts_{3ff07360-967c-4e46-8da2-670cc51eb102}.sld
│   │   │   │   ├── fonts_turkish_font_substitute_{e52f7013-c851-462b-ad9f-d2a6c2322bea}.sld
│   │   │   │   ├── fonts_verdana_bold_italic_{e8bc9b3b-8de6-4d3e-8bff-c5fccec9b3d5}.sld
│   │   │   │   ├── fonts_verdana_bold_{d79b59a4-78ec-42d7-bb7a-0182f6b7ea31}.sld
│   │   │   │   ├── fonts_verdana_italic_{b5f25ee8-d24f-4c8f-b670-7296d84d6aa8}.sld
│   │   │   │   ├── fonts_verdana_{0b348de7-14f8-4e8c-974e-27aaf6f93f87}.sld
│   │   │   │   ├── fonts_vga850_fon_{37f74f06-0907-49f8-b2bf-74a1b14add4d}.sld
│   │   │   │   ├── fonts_vga852_fon.sld
│   │   │   │   ├── fonts_vgafix_fon_{a1e80c5f-31ce-42d2-9f17-51ad857e67d7}.sld
│   │   │   │   ├── fonts_vgafixe_fon.sld
│   │   │   │   ├── fonts_vgafixg_fon_{5cd44bc0-0149-42c5-a2d8-bec2b5cbc3b5}.sld
│   │   │   │   ├── fonts_vgafixr_fon_{cacb00d2-b64b-467e-b4ec-f878e841a362}.sld
│   │   │   │   ├── fonts_vgaoem_fon_{7020c2f8-6508-45bb-a4b7-54dadc8cdb9c}.sld
│   │   │   │   ├── fonts_vgasyse_fon.sld
│   │   │   │   ├── fonts_vietnamese_bitmap_fonts_{6530a179-0aec-474b-88d0-60276b496426}.sld
│   │   │   │   ├── fonts_webdings_{ae6c6419-8a07-415c-a50e-a8b936377c15}.sld
│   │   │   │   ├── fonts_western_europe_bitmap_fonts_{9096a2d6-9950-4893-97a7-e965c0baf1f9}.sld
│   │   │   │   ├── fonts_wingdings_{daca8099-f803-4af8-a440-461b47c5b72b}.sld
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── extra/
│   │   │   │   ├── coure08.fnt
│   │   │   │   ├── coure10.fnt
│   │   │   │   ├── coure12.fnt
│   │   │   │   ├── fences.ttf
│   │   │   │   ├── gw10x12.fnt
│   │   │   │   ├── helve10.fnt
│   │   │   │   ├── helve12.fnt
│   │   │   │   ├── helve14.fnt
│   │   │   │   ├── helve18.fnt
│   │   │   │   ├── helve24.fnt
│   │   │   │   ├── lblack.ttf
│   │   │   │   ├── lbrite.ttf
│   │   │   │   ├── lbrited.ttf
│   │   │   │   ├── lbritedi.ttf
│   │   │   │   ├── lbritei.ttf
│   │   │   │   ├── lcallig.ttf
│   │   │   │   ├── lfax.ttf
│   │   │   │   ├── lfaxd.ttf
│   │   │   │   ├── lfaxdi.ttf
│   │   │   │   ├── lfaxi.ttf
│   │   │   │   ├── lhandw.ttf
│   │   │   │   ├── licons.ttf
│   │   │   │   ├── lmath1.ttf
│   │   │   │   ├── lmath2.ttf
│   │   │   │   ├── lmath3.ttf
│   │   │   │   ├── lsans.ttf
│   │   │   │   ├── lsansd.ttf
│   │   │   │   ├── lsansdi.ttf
│   │   │   │   ├── lsansi.ttf
│   │   │   │   ├── lstars.ttf
│   │   │   │   ├── ltypeb.ttf
│   │   │   │   ├── ltypebo.ttf
│   │   │   │   ├── ltypeo.ttf
│   │   │   │   ├── mon08c85.fnt
│   │   │   │   ├── mtextra.ttf
│   │   │   │   ├── sj13sys.fnt
│   │   │   │   ├── sj18sys.fnt
│   │   │   │   ├── sj27sys.fnt
│   │   │   │   ├── sys05x12.fnt
│   │   │   │   ├── sys05x16.fnt
│   │   │   │   ├── sys06x10.fnt
│   │   │   │   ├── sys06x14.fnt
│   │   │   │   ├── sys07x12.fnt
│   │   │   │   ├── sys07x15.fnt
│   │   │   │   ├── sys07x25.fnt
│   │   │   │   ├── sys08cga.fnt
│   │   │   │   ├── sys08x08.fnt
│   │   │   │   ├── sys08x10.fnt
│   │   │   │   ├── sys08x12.fnt
│   │   │   │   ├── sys08x14.fnt
│   │   │   │   ├── sys08x16.fnt
│   │   │   │   ├── sys08x18.fnt
│   │   │   │   ├── sys10ega.fnt
│   │   │   │   ├── sys10x12.fnt
│   │   │   │   ├── sys10x18.fnt
│   │   │   │   ├── sys12x16.fnt
│   │   │   │   ├── sys12x20.fnt
│   │   │   │   ├── sys12x22.fnt
│   │   │   │   ├── tmsre.fon
│   │   │   │   ├── tmsre08.fnt
│   │   │   │   ├── tmsre10.fnt
│   │   │   │   ├── tmsre12.fnt
│   │   │   │   ├── tmsre14.fnt
│   │   │   │   ├── tmsre18.fnt
│   │   │   │   ├── tmsre24.fnt
│   │   │   │   ├── vgaoem.fnt
│   │   │   │   └── vgasys.fnt
│   │   │   ├── meti/
│   │   │   │   ├── ara/
│   │   │   │   │   ├── 85f1256.fon
│   │   │   │   │   ├── 85s1256.fon
│   │   │   │   │   ├── andlso.ttf
│   │   │   │   │   ├── artrbdo.ttf
│   │   │   │   │   ├── artro.ttf
│   │   │   │   │   ├── coue1256.fon
│   │   │   │   │   ├── couf1256.fon
│   │   │   │   │   ├── estre.ttf
│   │   │   │   │   ├── mvboli.ttf
│   │   │   │   │   ├── sere1256.fon
│   │   │   │   │   ├── serf1256.fon
│   │   │   │   │   ├── simpbdo.ttf
│   │   │   │   │   ├── simpfxo.ttf
│   │   │   │   │   ├── simpo.ttf
│   │   │   │   │   ├── smae1256.fon
│   │   │   │   │   ├── smaf1256.fon
│   │   │   │   │   ├── ssee1256.fon
│   │   │   │   │   ├── ssef1256.fon
│   │   │   │   │   ├── tradbdo.ttf
│   │   │   │   │   ├── trado.ttf
│   │   │   │   │   ├── vgaf1256.fon
│   │   │   │   │   └── vgas1256.fon
│   │   │   │   ├── heb/
│   │   │   │   │   ├── 85f1255.fon
│   │   │   │   │   ├── 85s1255.fon
│   │   │   │   │   ├── ahronbd.ttf
│   │   │   │   │   ├── coue1255.fon
│   │   │   │   │   ├── couf1255.fon
│   │   │   │   │   ├── david.ttf
│   │   │   │   │   ├── davidbd.ttf
│   │   │   │   │   ├── davidtr.ttf
│   │   │   │   │   ├── frank.ttf
│   │   │   │   │   ├── lvnm.ttf
│   │   │   │   │   ├── lvnmbd.ttf
│   │   │   │   │   ├── mriam.ttf
│   │   │   │   │   ├── mriamc.ttf
│   │   │   │   │   ├── mriamfx.ttf
│   │   │   │   │   ├── mriamtr.ttf
│   │   │   │   │   ├── nrkis.ttf
│   │   │   │   │   ├── rod.ttf
│   │   │   │   │   ├── rodtr.ttf
│   │   │   │   │   ├── sere1255.fon
│   │   │   │   │   ├── serf1255.fon
│   │   │   │   │   ├── smae1255.fon
│   │   │   │   │   ├── smaf1255.fon
│   │   │   │   │   ├── ssee1255.fon
│   │   │   │   │   ├── ssef1255.fon
│   │   │   │   │   ├── vgaf1255.fon
│   │   │   │   │   └── vgas1255.fon
│   │   │   │   ├── ind/
│   │   │   │   │   ├── gautami.ttf
│   │   │   │   │   ├── latha.ttf
│   │   │   │   │   ├── mangal.ttf
│   │   │   │   │   ├── raavi.ttf
│   │   │   │   │   ├── shruti.ttf
│   │   │   │   │   └── tunga.ttf
│   │   │   │   ├── other/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── sylfaen.ttf
│   │   │   │   ├── tha/
│   │   │   │   │   ├── 85f874.fon
│   │   │   │   │   ├── 85s874.fon
│   │   │   │   │   ├── angsa.ttf
│   │   │   │   │   ├── angsab.ttf
│   │   │   │   │   ├── angsai.ttf
│   │   │   │   │   ├── angsau.ttf
│   │   │   │   │   ├── angsaub.ttf
│   │   │   │   │   ├── angsaui.ttf
│   │   │   │   │   ├── angsauz.ttf
│   │   │   │   │   ├── angsaz.ttf
│   │   │   │   │   ├── browa.ttf
│   │   │   │   │   ├── browab.ttf
│   │   │   │   │   ├── browai.ttf
│   │   │   │   │   ├── browau.ttf
│   │   │   │   │   ├── browaub.ttf
│   │   │   │   │   ├── browaui.ttf
│   │   │   │   │   ├── browauz.ttf
│   │   │   │   │   ├── browaz.ttf
│   │   │   │   │   ├── cordia.ttf
│   │   │   │   │   ├── cordiab.ttf
│   │   │   │   │   ├── cordiai.ttf
│   │   │   │   │   ├── cordiau.ttf
│   │   │   │   │   ├── cordiaub.ttf
│   │   │   │   │   ├── cordiaui.ttf
│   │   │   │   │   ├── cordiauz.ttf
│   │   │   │   │   ├── cordiaz.ttf
│   │   │   │   │   ├── msdlg874.fon
│   │   │   │   │   ├── msdlg874.ttf
│   │   │   │   │   ├── ssee874.fon
│   │   │   │   │   ├── ssef874.fon
│   │   │   │   │   ├── upcdb.ttf
│   │   │   │   │   ├── upcdbi.ttf
│   │   │   │   │   ├── upcdi.ttf
│   │   │   │   │   ├── upcdl.ttf
│   │   │   │   │   ├── upceb.ttf
│   │   │   │   │   ├── upcebi.ttf
│   │   │   │   │   ├── upcei.ttf
│   │   │   │   │   ├── upcel.ttf
│   │   │   │   │   ├── upcfb.ttf
│   │   │   │   │   ├── upcfbi.ttf
│   │   │   │   │   ├── upcfi.ttf
│   │   │   │   │   ├── upcfl.ttf
│   │   │   │   │   ├── upcib.ttf
│   │   │   │   │   ├── upcibi.ttf
│   │   │   │   │   ├── upcii.ttf
│   │   │   │   │   ├── upcil.ttf
│   │   │   │   │   ├── upcjb.ttf
│   │   │   │   │   ├── upcjbi.ttf
│   │   │   │   │   ├── upcji.ttf
│   │   │   │   │   ├── upcjl.ttf
│   │   │   │   │   ├── upckb.ttf
│   │   │   │   │   ├── upckbi.ttf
│   │   │   │   │   ├── upcki.ttf
│   │   │   │   │   ├── upckl.ttf
│   │   │   │   │   ├── upclb.ttf
│   │   │   │   │   ├── upclbi.ttf
│   │   │   │   │   ├── upcli.ttf
│   │   │   │   │   ├── upcll.ttf
│   │   │   │   │   ├── vgaf874.fon
│   │   │   │   │   └── vgas874.fon
│   │   │   │   └── dirs
│   │   │   ├── 8514fix.fon
│   │   │   ├── 8514fixe.fon
│   │   │   ├── 8514fixg.fon
│   │   │   ├── 8514fixr.fon
│   │   │   ├── 8514fixt.fon
│   │   │   ├── 8514oem.fon
│   │   │   ├── 8514oeme.fon
│   │   │   ├── 8514oemg.fon
│   │   │   ├── 8514oemr.fon
│   │   │   ├── 8514oemt.fon
│   │   │   ├── 8514sys.fon
│   │   │   ├── 8514syse.fon
│   │   │   ├── 8514sysg.fon
│   │   │   ├── 8514sysr.fon
│   │   │   ├── 8514syst.fon
│   │   │   ├── 85775.fon
│   │   │   ├── 85855.fon
│   │   │   ├── 85f1257.fon
│   │   │   ├── 85s1257.fon
│   │   │   ├── app775.fon
│   │   │   ├── app850.fon
│   │   │   ├── app852.fon
│   │   │   ├── app855.fon
│   │   │   ├── app857.fon
│   │   │   ├── app866.fon
│   │   │   ├── arial.ttf
│   │   │   ├── arialbd.ttf
│   │   │   ├── arialbi.ttf
│   │   │   ├── ariali.ttf
│   │   │   ├── ariblk.ttf
│   │   │   ├── cga40737.fon
│   │   │   ├── cga40850.fon
│   │   │   ├── cga40852.fon
│   │   │   ├── cga40857.fon
│   │   │   ├── cga40866.fon
│   │   │   ├── cga40869.fon
│   │   │   ├── cga40woa.fon
│   │   │   ├── cga80737.fon
│   │   │   ├── cga80850.fon
│   │   │   ├── cga80852.fon
│   │   │   ├── cga80857.fon
│   │   │   ├── cga80866.fon
│   │   │   ├── cga80869.fon
│   │   │   ├── cga80woa.fon
│   │   │   ├── comic.ttf
│   │   │   ├── comicbd.ttf
│   │   │   ├── coue1257.fon
│   │   │   ├── couf1257.fon
│   │   │   ├── cour.ttf
│   │   │   ├── courbd.ttf
│   │   │   ├── courbi.ttf
│   │   │   ├── coure.fon
│   │   │   ├── couree.fon
│   │   │   ├── coureg.fon
│   │   │   ├── courer.fon
│   │   │   ├── couret.fon
│   │   │   ├── courf.fon
│   │   │   ├── courfe.fon
│   │   │   ├── courfg.fon
│   │   │   ├── courfr.fon
│   │   │   ├── courft.fon
│   │   │   ├── couri.ttf
│   │   │   ├── dirs
│   │   │   ├── dos737.fon
│   │   │   ├── dos869.fon
│   │   │   ├── dosapp.fon
│   │   │   ├── ega.cpi
│   │   │   ├── ega40737.fon
│   │   │   ├── ega40850.fon
│   │   │   ├── ega40852.fon
│   │   │   ├── ega40857.fon
│   │   │   ├── ega40866.fon
│   │   │   ├── ega40869.fon
│   │   │   ├── ega40woa.fon
│   │   │   ├── ega80737.fon
│   │   │   ├── ega80850.fon
│   │   │   ├── ega80852.fon
│   │   │   ├── ega80857.fon
│   │   │   ├── ega80866.fon
│   │   │   ├── ega80869.fon
│   │   │   ├── ega80woa.fon
│   │   │   ├── framd.ttf
│   │   │   ├── framdit.ttf
│   │   │   ├── georgia.ttf
│   │   │   ├── georgiab.ttf
│   │   │   ├── georgiai.ttf
│   │   │   ├── georgiaz.ttf
│   │   │   ├── impact.ttf
│   │   │   ├── jazzfix.fon
│   │   │   ├── jazzsys.fon
│   │   │   ├── l_10646.ttf
│   │   │   ├── ltype.ttf
│   │   │   ├── lucon.ttf
│   │   │   ├── marlett.ttf
│   │   │   ├── micross.ttf
│   │   │   ├── modern.fon
│   │   │   ├── msdialog.ttf
│   │   │   ├── pala.ttf
│   │   │   ├── palab.ttf
│   │   │   ├── palabi.ttf
│   │   │   ├── palai.ttf
│   │   │   ├── roman.fon
│   │   │   ├── script.fon
│   │   │   ├── sere1257.fon
│   │   │   ├── serf1257.fon
│   │   │   ├── serife.fon
│   │   │   ├── serifee.fon
│   │   │   ├── serifeg.fon
│   │   │   ├── serifer.fon
│   │   │   ├── serifet.fon
│   │   │   ├── seriff.fon
│   │   │   ├── seriffe.fon
│   │   │   ├── seriffg.fon
│   │   │   ├── seriffr.fon
│   │   │   ├── serifft.fon
│   │   │   ├── smae1257.fon
│   │   │   ├── smaf1257.fon
│   │   │   ├── smalle.fon
│   │   │   ├── smallee.fon
│   │   │   ├── smalleg.fon
│   │   │   ├── smaller.fon
│   │   │   ├── smallet.fon
│   │   │   ├── smallf.fon
│   │   │   ├── smallfe.fon
│   │   │   ├── smallfg.fon
│   │   │   ├── smallfr.fon
│   │   │   ├── smallft.fon
│   │   │   ├── ssee1257.fon
│   │   │   ├── ssef1257.fon
│   │   │   ├── sserife.fon
│   │   │   ├── sserifee.fon
│   │   │   ├── sserifeg.fon
│   │   │   ├── sserifer.fon
│   │   │   ├── sserifet.fon
│   │   │   ├── sseriff.fon
│   │   │   ├── sseriffe.fon
│   │   │   ├── sseriffg.fon
│   │   │   ├── sseriffr.fon
│   │   │   ├── sserifft.fon
│   │   │   ├── symbol.ttf
│   │   │   ├── symbole.fon
│   │   │   ├── symbolf.fon
│   │   │   ├── tahoma.ttf
│   │   │   ├── tahomabd.ttf
│   │   │   ├── times.ttf
│   │   │   ├── timesbd.ttf
│   │   │   ├── timesbi.ttf
│   │   │   ├── timesi.ttf
│   │   │   ├── trebuc.ttf
│   │   │   ├── trebucbd.ttf
│   │   │   ├── trebucbi.ttf
│   │   │   ├── trebucit.ttf
│   │   │   ├── verdana.ttf
│   │   │   ├── verdanab.ttf
│   │   │   ├── verdanai.ttf
│   │   │   ├── verdanaz.ttf
│   │   │   ├── vga737.fon
│   │   │   ├── vga775.fon
│   │   │   ├── vga850.fon
│   │   │   ├── vga852.fon
│   │   │   ├── vga855.fon
│   │   │   ├── vga857.fon
│   │   │   ├── vga860.fon
│   │   │   ├── vga861.fon
│   │   │   ├── vga863.fon
│   │   │   ├── vga865.fon
│   │   │   ├── vga866.fon
│   │   │   ├── vga869.fon
│   │   │   ├── vgaf1257.fon
│   │   │   ├── vgafix.fon
│   │   │   ├── vgafixe.fon
│   │   │   ├── vgafixg.fon
│   │   │   ├── vgafixr.fon
│   │   │   ├── vgafixt.fon
│   │   │   ├── vgaoem.fon
│   │   │   ├── vgas1257.fon
│   │   │   ├── vgasys.fon
│   │   │   ├── vgasyse.fon
│   │   │   ├── vgasysg.fon
│   │   │   ├── vgasysr.fon
│   │   │   ├── vgasyst.fon
│   │   │   ├── webdings.ttf
│   │   │   ├── wingding.ttf
│   │   │   ├── wst_czec.fon
│   │   │   ├── wst_engl.fon
│   │   │   ├── wst_fren.fon
│   │   │   ├── wst_germ.fon
│   │   │   ├── wst_ital.fon
│   │   │   ├── wst_span.fon
│   │   │   └── wst_swed.fon
│   │   ├── gdiext/
│   │   │   ├── alpha.cxx
│   │   │   ├── dllinit.cxx
│   │   │   ├── gdiext.def
│   │   │   ├── gdiext.h
│   │   │   ├── gdiext.prf
│   │   │   ├── gdiext.rc
│   │   │   ├── gdxlocal.h
│   │   │   ├── makefile
│   │   │   ├── precomp.hxx
│   │   │   ├── sources
│   │   │   ├── tran.cxx
│   │   │   └── trimesh.cxx
│   │   ├── gre/
│   │   │   ├── amd64/
│   │   │   │   ├── geninc.m4
│   │   │   │   ├── sources
│   │   │   │   └── tiler.cxx
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── gdiplus/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── screen.c
│   │   │   │   ├── sources
│   │   │   │   ├── usermode.cxx
│   │   │   │   └── usermode.h
│   │   │   ├── i386/
│   │   │   │   ├── cachea.asm
│   │   │   │   ├── fasttext.asm
│   │   │   │   ├── geninc.m4
│   │   │   │   ├── glyphout.asm
│   │   │   │   ├── line.asm
│   │   │   │   ├── line.inc
│   │   │   │   ├── locka.asm
│   │   │   │   ├── overblend.asm
│   │   │   │   ├── sources
│   │   │   │   ├── str.asm
│   │   │   │   ├── tiler.asm
│   │   │   │   └── xline.asm
│   │   │   ├── ia64/
│   │   │   │   ├── geninc.m4
│   │   │   │   ├── sources
│   │   │   │   └── tiler.cxx
│   │   │   ├── keizon/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── aatext.cxx
│   │   │   ├── alphablt.cxx
│   │   │   ├── alphablt.hxx
│   │   │   ├── alphaimg.cxx
│   │   │   ├── alphatran.cxx
│   │   │   ├── atmstub.c
│   │   │   ├── atmstub.h
│   │   │   ├── bbddi.cxx
│   │   │   ├── bltlnk.cxx
│   │   │   ├── bltlnk.hxx
│   │   │   ├── bltlnkfn.cxx
│   │   │   ├── bltrec.hxx
│   │   │   ├── brush.hxx
│   │   │   ├── brushapi.cxx
│   │   │   ├── brushddi.cxx
│   │   │   ├── brushobj.cxx
│   │   │   ├── brushobj.hxx
│   │   │   ├── cache.cxx
│   │   │   ├── cleanup.cxx
│   │   │   ├── clipline.cxx
│   │   │   ├── clipobj.cxx
│   │   │   ├── clipobj.hxx
│   │   │   ├── cliserv.h
│   │   │   ├── cpanel.cxx
│   │   │   ├── curseng.cxx
│   │   │   ├── dbrshobj.hxx
│   │   │   ├── dcgdi.cxx
│   │   │   ├── dcobj.cxx
│   │   │   ├── dcobj.hxx
│   │   │   ├── dcrgn.cxx
│   │   │   ├── dda.cxx
│   │   │   ├── dda.hxx
│   │   │   ├── ddsup.cxx
│   │   │   ├── debug.h
│   │   │   ├── debugko.cxx
│   │   │   ├── devlock.hxx
│   │   │   ├── dibapi.cxx
│   │   │   ├── dirs
│   │   │   ├── dither.cxx
│   │   │   ├── drawattr.cxx
│   │   │   ├── draweng.cxx
│   │   │   ├── draweng.hxx
│   │   │   ├── drawgdi.cxx
│   │   │   ├── drawstream.cxx
│   │   │   ├── drvobj.cxx
│   │   │   ├── drvobj.hxx
│   │   │   ├── drvsup.cxx
│   │   │   ├── drvsup.hxx
│   │   │   ├── engbrush.cxx
│   │   │   ├── engine.h
│   │   │   ├── engine.hxx
│   │   │   ├── engline.cxx
│   │   │   ├── engline.hxx
│   │   │   ├── engstrok.cxx
│   │   │   ├── engstrps.cxx
│   │   │   ├── enumgdi.cxx
│   │   │   ├── epointfl.hxx
│   │   │   ├── equad.hxx
│   │   │   ├── exclude.hxx
│   │   │   ├── fastfill.cxx
│   │   │   ├── fill.hxx
│   │   │   ├── fillddi.cxx
│   │   │   ├── flhack.hxx
│   │   │   ├── flinkgdi.cxx
│   │   │   ├── floodgdi.cxx
│   │   │   ├── fntassoc.cxx
│   │   │   ├── fntcache.cxx
│   │   │   ├── fntcache.hxx
│   │   │   ├── fntxform.cxx
│   │   │   ├── fontddi.cxx
│   │   │   ├── fontgdi.cxx
│   │   │   ├── fontgdip.cxx
│   │   │   ├── fontinc.hxx
│   │   │   ├── fontlink.hxx
│   │   │   ├── fontmap.cxx
│   │   │   ├── fontmap.hxx
│   │   │   ├── fontsub.cxx
│   │   │   ├── fontsub.hxx
│   │   │   ├── fontsup.cxx
│   │   │   ├── globals.c
│   │   │   ├── gradfill.cxx
│   │   │   ├── greold.h
│   │   │   ├── grerc.h
│   │   │   ├── grerc.rc
│   │   │   ├── guids.c
│   │   │   ├── helpers.cxx
│   │   │   ├── hmgr.h
│   │   │   ├── hmgr.hxx
│   │   │   ├── hmgrapi.cxx
│   │   │   ├── hmgrp.hxx
│   │   │   ├── htblt.cxx
│   │   │   ├── icmapi.cxx
│   │   │   ├── icmobj.cxx
│   │   │   ├── icmobj.hxx
│   │   │   ├── ifiobj.hxx
│   │   │   ├── ifiobjr.hxx
│   │   │   ├── init.cxx
│   │   │   ├── invcmap.cxx
│   │   │   ├── lfntobj.cxx
│   │   │   ├── lfntobj.hxx
│   │   │   ├── makefile.inc
│   │   │   ├── mapfile.c
│   │   │   ├── mapfile2.cxx
│   │   │   ├── maskblt.cxx
│   │   │   ├── meta.cxx
│   │   │   ├── misc.cxx
│   │   │   ├── misceudc.cxx
│   │   │   ├── miscgdi.cxx
│   │   │   ├── muclean.cxx
│   │   │   ├── muclean.hxx
│   │   │   ├── muio.c
│   │   │   ├── multi.cxx
│   │   │   ├── multi.hxx
│   │   │   ├── mutex.hxx
│   │   │   ├── ntgdi.c
│   │   │   ├── opendc.cxx
│   │   │   ├── os.cxx
│   │   │   ├── paintddi.cxx
│   │   │   ├── palddi.cxx
│   │   │   ├── paleng.cxx
│   │   │   ├── palgdi.cxx
│   │   │   ├── palobj.cxx
│   │   │   ├── panning.cxx
│   │   │   ├── patblt.cxx
│   │   │   ├── patblt.hxx
│   │   │   ├── pathclip.cxx
│   │   │   ├── pathflat.cxx
│   │   │   ├── pathflat.hxx
│   │   │   ├── pathgdi.cxx
│   │   │   ├── pathobj.cxx
│   │   │   ├── pathobj.hxx
│   │   │   ├── pathwide.cxx
│   │   │   ├── pathwide.hxx
│   │   │   ├── pattern.cxx
│   │   │   ├── pdevobj.cxx
│   │   │   ├── pdevobj.hxx
│   │   │   ├── pfeobj.cxx
│   │   │   ├── pfeobj.hxx
│   │   │   ├── pffobj.cxx
│   │   │   ├── pffobj.hxx
│   │   │   ├── pftobj.cxx
│   │   │   ├── pftobj.hxx
│   │   │   ├── pixelapi.cxx
│   │   │   ├── pixelfmt.cxx
│   │   │   ├── plgblt.cxx
│   │   │   ├── pooltrk.cxx
│   │   │   ├── pooltrk.hxx
│   │   │   ├── precomp.hxx
│   │   │   ├── print.cxx
│   │   │   ├── pw32kevt.h
│   │   │   ├── region.hxx
│   │   │   ├── rfntobj.cxx
│   │   │   ├── rfntobj.hxx
│   │   │   ├── rfntxlat.cxx
│   │   │   ├── rgn2path.cxx
│   │   │   ├── rgn2path.hxx
│   │   │   ├── rgngdi.cxx
│   │   │   ├── rgnobj.cxx
│   │   │   ├── rgnobj.hxx
│   │   │   ├── rle4blt.cxx
│   │   │   ├── rle8blt.cxx
│   │   │   ├── rleblt.h
│   │   │   ├── rotate.cxx
│   │   │   ├── rotate.hxx
│   │   │   ├── safefont.txt
│   │   │   ├── server.h
│   │   │   ├── solid.cxx
│   │   │   ├── solline.cxx
│   │   │   ├── solline.hxx
│   │   │   ├── sort.cxx
│   │   │   ├── sources.inc
│   │   │   ├── spool.cxx
│   │   │   ├── sprite.cxx
│   │   │   ├── sprite.hxx
│   │   │   ├── srcalign.cxx
│   │   │   ├── srcalign.hxx
│   │   │   ├── srcblt1.cxx
│   │   │   ├── srcblt16.cxx
│   │   │   ├── srcblt24.cxx
│   │   │   ├── srcblt32.cxx
│   │   │   ├── srcblt4.cxx
│   │   │   ├── srcblt8.cxx
│   │   │   ├── stockfnt.cxx
│   │   │   ├── strchblt.cxx
│   │   │   ├── strdir.cxx
│   │   │   ├── stretch.cxx
│   │   │   ├── stretch.hxx
│   │   │   ├── surfddi.cxx
│   │   │   ├── surfeng.cxx
│   │   │   ├── surfgdi.cxx
│   │   │   ├── surfobj.cxx
│   │   │   ├── surfobj.hxx
│   │   │   ├── textddi.cxx
│   │   │   ├── textgdi.cxx
│   │   │   ├── textobj.cxx
│   │   │   ├── textobj.hxx
│   │   │   ├── textxl.c
│   │   │   ├── textxlg.c
│   │   │   ├── timer.cxx
│   │   │   ├── timer.hxx
│   │   │   ├── tranblt.cxx
│   │   │   ├── trap.txt
│   │   │   ├── trig.cxx
│   │   │   ├── trig.hxx
│   │   │   ├── trimesh.cxx
│   │   │   ├── trivblt.cxx
│   │   │   ├── trivblt.hxx
│   │   │   ├── ttgdi.cxx
│   │   │   ├── ugdiport.h
│   │   │   ├── umfd.doc
│   │   │   ├── umpd.cxx
│   │   │   ├── umpd.hxx
│   │   │   ├── umpddrv.cxx
│   │   │   ├── umpdeng.cxx
│   │   │   ├── umpdnote.txt
│   │   │   ├── umpdobj.cxx
│   │   │   ├── usersrv.cxx
│   │   │   ├── verifier.cxx
│   │   │   ├── verifier.hxx
│   │   │   ├── w32kevnt.c
│   │   │   ├── w32kevnt.h
│   │   │   ├── watchdog.cxx
│   │   │   ├── wndobj.cxx
│   │   │   ├── wndobj.hxx
│   │   │   ├── xformddi.cxx
│   │   │   ├── xformgdi.cxx
│   │   │   ├── xformobj.cxx
│   │   │   ├── xformobj.hxx
│   │   │   ├── xlateobj.hxx
│   │   │   ├── ylateddi.cxx
│   │   │   └── ylateobj.cxx
│   │   ├── halftone/
│   │   │   ├── ht/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── htp.inc
│   │   │   │   │   ├── htrbmp.asm
│   │   │   │   │   ├── htstub.asm
│   │   │   │   │   ├── htutils.asm
│   │   │   │   │   ├── htwbmp.asm
│   │   │   │   │   ├── i80x86.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── halftone.def
│   │   │   │   ├── ht.rc
│   │   │   │   ├── htalias.c
│   │   │   │   ├── htalias.h
│   │   │   │   ├── htapi.c
│   │   │   │   ├── htapi.h
│   │   │   │   ├── htdebug.c
│   │   │   │   ├── htdebug.h
│   │   │   │   ├── htgetbmp.c
│   │   │   │   ├── htgetbmp.h
│   │   │   │   ├── htmapclr.c
│   │   │   │   ├── htmapclr.h
│   │   │   │   ├── htmath.c
│   │   │   │   ├── htmath.h
│   │   │   │   ├── htmemory.c
│   │   │   │   ├── htmemory.h
│   │   │   │   ├── htp.h
│   │   │   │   ├── htpat.c
│   │   │   │   ├── htpat.h
│   │   │   │   ├── htrender.c
│   │   │   │   ├── htrender.h
│   │   │   │   ├── htsetbmp.c
│   │   │   │   ├── htsetbmp.h
│   │   │   │   ├── htsort.c
│   │   │   │   ├── htstret.c
│   │   │   │   ├── htstret.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── htui/
│   │   │   │   ├── htui.def
│   │   │   │   ├── htui.ico
│   │   │   │   ├── htuiapi.c
│   │   │   │   ├── htuidlg.dlg
│   │   │   │   ├── htuidlg.h
│   │   │   │   ├── htuidlg.rc
│   │   │   │   ├── htuidlg.res
│   │   │   │   ├── htuigif.c
│   │   │   │   ├── htuigif.h
│   │   │   │   ├── htuimain.c
│   │   │   │   ├── htuimain.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── sample/
│   │   │   │   └── hp970c/
│   │   │   │       ├── install/
│   │   │   │       │   ├── i386/
│   │   │   │       │   │   └── pcl5eres.dll
│   │   │   │       │   ├── hpdj970cxi.gpd
│   │   │   │       │   ├── multicolor.inf
│   │   │   │       │   ├── multicolor.ini
│   │   │   │       │   ├── stdnames.gpd
│   │   │   │       │   └── ttfsub.gpd
│   │   │   │       ├── multicolor/
│   │   │   │       │   ├── kmode/
│   │   │   │       │   │   ├── kmulticolor.def
│   │   │   │       │   │   ├── makefile
│   │   │   │       │   │   └── sources
│   │   │   │       │   ├── umode/
│   │   │   │       │   │   ├── makefile
│   │   │   │       │   │   ├── multicolor.def
│   │   │   │       │   │   └── sources
│   │   │   │       │   ├── compress.cpp
│   │   │   │       │   ├── debug.cpp
│   │   │   │       │   ├── debug.h
│   │   │   │       │   ├── devmode.cpp
│   │   │   │       │   ├── devmode.h
│   │   │   │       │   ├── dirs
│   │   │   │       │   ├── dllentry.cpp
│   │   │   │       │   ├── enable.cpp
│   │   │   │       │   ├── intrface.cpp
│   │   │   │       │   ├── intrface.h
│   │   │   │       │   ├── kmode.h
│   │   │   │       │   ├── multicoloruni.h
│   │   │   │       │   ├── multicoloruni.rc
│   │   │   │       │   ├── name.h
│   │   │   │       │   ├── precomp.h
│   │   │   │       │   ├── resource.h
│   │   │   │       │   ├── sources.inc
│   │   │   │       │   └── writedib.cpp
│   │   │   │       ├── design_document.doc
│   │   │   │       ├── design_document.htm
│   │   │   │       └── dirs
│   │   │   ├── buildhtdib.cmd
│   │   │   └── dirs
│   │   ├── icm/
│   │   │   ├── adobe/
│   │   │   │   ├── aug98/
│   │   │   │   │   ├── dll32/
│   │   │   │   │   │   ├── csprof.c
│   │   │   │   │   │   ├── csprof.h
│   │   │   │   │   │   ├── dllmain.c
│   │   │   │   │   │   ├── generic.h
│   │   │   │   │   │   ├── getcrd.c
│   │   │   │   │   │   ├── getcrd.h
│   │   │   │   │   │   ├── getcsa.c
│   │   │   │   │   │   ├── getcsa.h
│   │   │   │   │   │   ├── icc.h
│   │   │   │   │   │   ├── icc_i386.h
│   │   │   │   │   │   ├── icm.h
│   │   │   │   │   │   ├── icmdll.def
│   │   │   │   │   │   ├── icmdll.dsp
│   │   │   │   │   │   ├── icmdll.dsw
│   │   │   │   │   │   ├── icmdll.h
│   │   │   │   │   │   ├── icmdll.mak
│   │   │   │   │   │   ├── icmdll.ncb
│   │   │   │   │   │   ├── icmdll.opt
│   │   │   │   │   │   ├── icmdll.plg
│   │   │   │   │   │   ├── icmdll.vcp
│   │   │   │   │   │   ├── icmstr.h
│   │   │   │   │   │   ├── profcrd.c
│   │   │   │   │   │   ├── profcrd.h
│   │   │   │   │   │   ├── ps2color.h
│   │   │   │   │   │   └── rgb.ico
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── control.c
│   │   │   │   │   │   ├── csprof.h
│   │   │   │   │   │   ├── csprof.obj
│   │   │   │   │   │   ├── generic.h
│   │   │   │   │   │   ├── getcrd.h
│   │   │   │   │   │   ├── getcsa.h
│   │   │   │   │   │   ├── icc.h
│   │   │   │   │   │   ├── icc_i386.h
│   │   │   │   │   │   ├── icm.h
│   │   │   │   │   │   ├── icmdll.h
│   │   │   │   │   │   ├── icmdll.lib
│   │   │   │   │   │   ├── icmstr.h
│   │   │   │   │   │   ├── main.aps
│   │   │   │   │   │   ├── main.c
│   │   │   │   │   │   ├── main.h
│   │   │   │   │   │   ├── main.rc
│   │   │   │   │   │   ├── newdll.bat
│   │   │   │   │   │   ├── profcrd.h
│   │   │   │   │   │   ├── ps2color.h
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── rgb.ico
│   │   │   │   │   │   ├── test.bak
│   │   │   │   │   │   ├── test.dsp
│   │   │   │   │   │   ├── test.dsw
│   │   │   │   │   │   ├── test.mak
│   │   │   │   │   │   ├── test.ncb
│   │   │   │   │   │   ├── test.opt
│   │   │   │   │   │   ├── test.plg
│   │   │   │   │   │   └── test.vcp
│   │   │   │   │   ├── dll32.zip
│   │   │   │   │   └── test.zip
│   │   │   │   ├── dec97/
│   │   │   │   │   ├── dll32/
│   │   │   │   │   │   ├── comp43.bat
│   │   │   │   │   │   ├── csprof.c
│   │   │   │   │   │   ├── csprof.h
│   │   │   │   │   │   ├── dllmain.c
│   │   │   │   │   │   ├── from43.bat
│   │   │   │   │   │   ├── generic.h
│   │   │   │   │   │   ├── getcrd.c
│   │   │   │   │   │   ├── getcrd.h
│   │   │   │   │   │   ├── getcsa.c
│   │   │   │   │   │   ├── getcsa.h
│   │   │   │   │   │   ├── icc.h
│   │   │   │   │   │   ├── icc_i386.h
│   │   │   │   │   │   ├── icm.h
│   │   │   │   │   │   ├── icmdll.def
│   │   │   │   │   │   ├── icmdll.dsp
│   │   │   │   │   │   ├── icmdll.dsw
│   │   │   │   │   │   ├── icmdll.h
│   │   │   │   │   │   ├── icmdll.mak
│   │   │   │   │   │   ├── icmdll.ncb
│   │   │   │   │   │   ├── icmdll.opt
│   │   │   │   │   │   ├── icmdll.plg
│   │   │   │   │   │   ├── icmdll.vcp
│   │   │   │   │   │   ├── icmstr.h
│   │   │   │   │   │   ├── profcrd.c
│   │   │   │   │   │   ├── profcrd.h
│   │   │   │   │   │   ├── ps2color.h
│   │   │   │   │   │   ├── rgb.ico
│   │   │   │   │   │   └── to43.bat
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── control.c
│   │   │   │   │   │   ├── csprof.h
│   │   │   │   │   │   ├── csprof.obj
│   │   │   │   │   │   ├── generic.h
│   │   │   │   │   │   ├── getcrd.h
│   │   │   │   │   │   ├── getcsa.h
│   │   │   │   │   │   ├── icc.h
│   │   │   │   │   │   ├── icc_i386.h
│   │   │   │   │   │   ├── icm.h
│   │   │   │   │   │   ├── icmdll.h
│   │   │   │   │   │   ├── icmdll.lib
│   │   │   │   │   │   ├── icmstr.h
│   │   │   │   │   │   ├── main.aps
│   │   │   │   │   │   ├── main.c
│   │   │   │   │   │   ├── main.h
│   │   │   │   │   │   ├── main.rc
│   │   │   │   │   │   ├── newdll.bat
│   │   │   │   │   │   ├── profcrd.h
│   │   │   │   │   │   ├── ps2color.h
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── rgb.ico
│   │   │   │   │   │   ├── test.bak
│   │   │   │   │   │   ├── test.dsp
│   │   │   │   │   │   ├── test.dsw
│   │   │   │   │   │   ├── test.mak
│   │   │   │   │   │   ├── test.ncb
│   │   │   │   │   │   ├── test.opt
│   │   │   │   │   │   ├── test.plg
│   │   │   │   │   │   └── test.vcp
│   │   │   │   │   ├── icmdll.zip
│   │   │   │   │   └── test.zip
│   │   │   │   ├── jan99/
│   │   │   │   │   ├── dll32/
│   │   │   │   │   │   ├── csprof.c
│   │   │   │   │   │   ├── csprof.h
│   │   │   │   │   │   ├── dllmain.c
│   │   │   │   │   │   ├── generic.h
│   │   │   │   │   │   ├── getcrd.c
│   │   │   │   │   │   ├── getcrd.h
│   │   │   │   │   │   ├── getcsa.c
│   │   │   │   │   │   ├── getcsa.h
│   │   │   │   │   │   ├── icc.h
│   │   │   │   │   │   ├── icc_i386.h
│   │   │   │   │   │   ├── icm.h
│   │   │   │   │   │   ├── icmdll.def
│   │   │   │   │   │   ├── icmdll.dsp
│   │   │   │   │   │   ├── icmdll.dsw
│   │   │   │   │   │   ├── icmdll.h
│   │   │   │   │   │   ├── icmdll.mak
│   │   │   │   │   │   ├── icmdll.ncb
│   │   │   │   │   │   ├── icmdll.opt
│   │   │   │   │   │   ├── icmdll.plg
│   │   │   │   │   │   ├── icmdll.vcp
│   │   │   │   │   │   ├── icmstr.h
│   │   │   │   │   │   ├── profcrd.c
│   │   │   │   │   │   ├── profcrd.h
│   │   │   │   │   │   ├── ps2color.h
│   │   │   │   │   │   └── rgb.ico
│   │   │   │   │   └── 101999.zip
│   │   │   │   └── jul98/
│   │   │   │       ├── dll32/
│   │   │   │       │   ├── csprof.c
│   │   │   │       │   ├── csprof.h
│   │   │   │       │   ├── dllmain.c
│   │   │   │       │   ├── generic.h
│   │   │   │       │   ├── getcrd.c
│   │   │   │       │   ├── getcrd.h
│   │   │   │       │   ├── getcsa.c
│   │   │   │       │   ├── getcsa.h
│   │   │   │       │   ├── icc.h
│   │   │   │       │   ├── icc_i386.h
│   │   │   │       │   ├── icm.h
│   │   │   │       │   ├── icmdll.def
│   │   │   │       │   ├── icmdll.dsp
│   │   │   │       │   ├── icmdll.dsw
│   │   │   │       │   ├── icmdll.h
│   │   │   │       │   ├── icmdll.mak
│   │   │   │       │   ├── icmdll.ncb
│   │   │   │       │   ├── icmdll.opt
│   │   │   │       │   ├── icmdll.plg
│   │   │   │       │   ├── icmdll.vcp
│   │   │   │       │   ├── icmstr.h
│   │   │   │       │   ├── profcrd.c
│   │   │   │       │   ├── profcrd.h
│   │   │   │       │   ├── ps2color.h
│   │   │   │       │   └── rgb.ico
│   │   │   │       ├── test/
│   │   │   │       │   ├── control.c
│   │   │   │       │   ├── csprof.h
│   │   │   │       │   ├── csprof.obj
│   │   │   │       │   ├── generic.h
│   │   │   │       │   ├── getcrd.h
│   │   │   │       │   ├── getcsa.h
│   │   │   │       │   ├── icc.h
│   │   │   │       │   ├── icc_i386.h
│   │   │   │       │   ├── icm.h
│   │   │   │       │   ├── icmdll.h
│   │   │   │       │   ├── icmdll.lib
│   │   │   │       │   ├── icmstr.h
│   │   │   │       │   ├── main.aps
│   │   │   │       │   ├── main.c
│   │   │   │       │   ├── main.h
│   │   │   │       │   ├── main.rc
│   │   │   │       │   ├── newdll.bat
│   │   │   │       │   ├── profcrd.h
│   │   │   │       │   ├── ps2color.h
│   │   │   │       │   ├── resource.h
│   │   │   │       │   ├── rgb.ico
│   │   │   │       │   ├── test.bak
│   │   │   │       │   ├── test.dsp
│   │   │   │       │   ├── test.dsw
│   │   │   │       │   ├── test.mak
│   │   │   │       │   ├── test.ncb
│   │   │   │       │   ├── test.opt
│   │   │   │       │   ├── test.plg
│   │   │   │       │   └── test.vcp
│   │   │   │       ├── dll32.zip
│   │   │   │       └── test.zip
│   │   │   ├── embedded/
│   │   │   │   ├── icm.sld
│   │   │   │   ├── icm_profiles.sld
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── icmui/
│   │   │   │   ├── win95/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── winnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── appui.cpp
│   │   │   │   ├── devprop.cpp
│   │   │   │   ├── devprop.h
│   │   │   │   ├── dialog.cpp
│   │   │   │   ├── dialog.h
│   │   │   │   ├── dirs
│   │   │   │   ├── icmdefau.ico
│   │   │   │   ├── icmui.def
│   │   │   │   ├── icmui.h
│   │   │   │   ├── icmui.manifest
│   │   │   │   ├── icmui.rc
│   │   │   │   ├── icmuihlp.h
│   │   │   │   ├── profassoc.cpp
│   │   │   │   ├── profassoc.h
│   │   │   │   ├── profile.cpp
│   │   │   │   ├── profile.h
│   │   │   │   ├── profinfo.cpp
│   │   │   │   ├── profinfo.h
│   │   │   │   ├── profprop.cpp
│   │   │   │   ├── profprop.h
│   │   │   │   ├── propdlg.cpp
│   │   │   │   ├── propdlg.h
│   │   │   │   ├── proppage.cpp
│   │   │   │   ├── proppage.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── shellext.cpp
│   │   │   │   ├── shellext.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── stringar.cpp
│   │   │   │   ├── stringar.h
│   │   │   │   └── uninstal.ico
│   │   │   ├── icmupg/
│   │   │   │   ├── icmupg.c
│   │   │   │   ├── icmupg.def
│   │   │   │   ├── icmupg.h
│   │   │   │   ├── icmupg.rc
│   │   │   │   ├── icmupg.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── migrate.def
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   └── debug.h
│   │   │   ├── lino/
│   │   │   │   ├── mslino49.zip
│   │   │   │   └── mslino50.zip
│   │   │   ├── mscmm/
│   │   │   │   ├── lh_core/
│   │   │   │   │   ├── win95/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── winnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── app.h
│   │   │   │   │   ├── calcenf.h
│   │   │   │   │   ├── calceng.h
│   │   │   │   │   ├── calceng1.h
│   │   │   │   │   ├── calcnd3.c
│   │   │   │   │   ├── calcndim.c
│   │   │   │   │   ├── calcndim.h
│   │   │   │   │   ├── defines.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dondim.c
│   │   │   │   │   ├── dondim.h
│   │   │   │   │   ├── engine.c
│   │   │   │   │   ├── engine1d.c
│   │   │   │   │   ├── enginef.c
│   │   │   │   │   ├── engineol.c
│   │   │   │   │   ├── enginesm.c
│   │   │   │   │   ├── engineup.c
│   │   │   │   │   ├── fragment.c
│   │   │   │   │   ├── fragment.h
│   │   │   │   │   ├── frgmnt16.c
│   │   │   │   │   ├── gen.c
│   │   │   │   │   ├── gen1dim.c
│   │   │   │   │   ├── genfast.c
│   │   │   │   │   ├── genluts.c
│   │   │   │   │   ├── genluts.h
│   │   │   │   │   ├── genup.c
│   │   │   │   │   ├── memlink.c
│   │   │   │   │   ├── memlink.h
│   │   │   │   │   ├── profile.h
│   │   │   │   │   ├── routines.c
│   │   │   │   │   ├── routines.h
│   │   │   │   │   ├── runtime.c
│   │   │   │   │   ├── runtime.h
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── stdconv.c
│   │   │   │   │   ├── stdconv.h
│   │   │   │   │   └── typedefs.h
│   │   │   │   ├── lh_open/
│   │   │   │   │   ├── win95/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── winnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── general.h
│   │   │   │   │   ├── pi_app.h
│   │   │   │   │   ├── pi_basic.h
│   │   │   │   │   ├── pi_cmm.c
│   │   │   │   │   ├── pi_cmm.h
│   │   │   │   │   ├── pi_color.c
│   │   │   │   │   ├── pi_color.h
│   │   │   │   │   ├── pi_mach.h
│   │   │   │   │   ├── pi_mem.c
│   │   │   │   │   ├── pi_mem.h
│   │   │   │   │   ├── pi_priv.h
│   │   │   │   │   ├── pi_run.c
│   │   │   │   │   ├── pi_swap.h
│   │   │   │   │   ├── pi_tick.c
│   │   │   │   │   ├── pi_valid.c
│   │   │   │   │   ├── pi_valid.h
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── mscmm/
│   │   │   │   │   ├── win95/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── winnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── access.c
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── icm32.c
│   │   │   │   │   ├── icm32.def
│   │   │   │   │   ├── icm32.ico
│   │   │   │   │   ├── icm32.prf
│   │   │   │   │   ├── icm32.rc
│   │   │   │   │   ├── membaspr.c
│   │   │   │   │   ├── memprof.c
│   │   │   │   │   ├── memprof.h
│   │   │   │   │   ├── res.h
│   │   │   │   │   └── sources.inc
│   │   │   │   └── dirs
│   │   │   ├── mscmm.w98/
│   │   │   │   ├── lh_core/
│   │   │   │   │   ├── win95/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── app.h
│   │   │   │   │   ├── calcenf.h
│   │   │   │   │   ├── calceng.h
│   │   │   │   │   ├── calceng1.h
│   │   │   │   │   ├── calcnd3.c
│   │   │   │   │   ├── calcndim.c
│   │   │   │   │   ├── calcndim.h
│   │   │   │   │   ├── defines.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dondim.c
│   │   │   │   │   ├── dondim.h
│   │   │   │   │   ├── engine.c
│   │   │   │   │   ├── engine1d.c
│   │   │   │   │   ├── enginef.c
│   │   │   │   │   ├── engineol.c
│   │   │   │   │   ├── enginesm.c
│   │   │   │   │   ├── engineup.c
│   │   │   │   │   ├── fragment.c
│   │   │   │   │   ├── fragment.h
│   │   │   │   │   ├── frgmnt16.c
│   │   │   │   │   ├── gen.c
│   │   │   │   │   ├── gen1dim.c
│   │   │   │   │   ├── genfast.c
│   │   │   │   │   ├── genluts.c
│   │   │   │   │   ├── genluts.h
│   │   │   │   │   ├── genup.c
│   │   │   │   │   ├── memlink.c
│   │   │   │   │   ├── memlink.h
│   │   │   │   │   ├── profile.h
│   │   │   │   │   ├── routines.c
│   │   │   │   │   ├── routines.h
│   │   │   │   │   ├── runtime.c
│   │   │   │   │   ├── runtime.h
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── stdconv.c
│   │   │   │   │   ├── stdconv.h
│   │   │   │   │   └── typedefs.h
│   │   │   │   ├── lh_open/
│   │   │   │   │   ├── win95/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── general.h
│   │   │   │   │   ├── pi_app.h
│   │   │   │   │   ├── pi_basic.h
│   │   │   │   │   ├── pi_cmm.c
│   │   │   │   │   ├── pi_cmm.h
│   │   │   │   │   ├── pi_color.c
│   │   │   │   │   ├── pi_color.h
│   │   │   │   │   ├── pi_mach.h
│   │   │   │   │   ├── pi_mem.c
│   │   │   │   │   ├── pi_mem.h
│   │   │   │   │   ├── pi_priv.h
│   │   │   │   │   ├── pi_run.c
│   │   │   │   │   ├── pi_swap.h
│   │   │   │   │   ├── pi_tick.c
│   │   │   │   │   ├── pi_valid.c
│   │   │   │   │   ├── pi_valid.h
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── mscmm/
│   │   │   │   │   ├── win95/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── access.c
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── icm32.c
│   │   │   │   │   ├── icm32.def
│   │   │   │   │   ├── icm32.ico
│   │   │   │   │   ├── icm32.prf
│   │   │   │   │   ├── icm32.rc
│   │   │   │   │   ├── membaspr.c
│   │   │   │   │   ├── memprof.c
│   │   │   │   │   ├── memprof.h
│   │   │   │   │   ├── res.h
│   │   │   │   │   └── sources.inc
│   │   │   │   └── dirs
│   │   │   ├── mscms/
│   │   │   │   ├── win95/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── winnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── color.c
│   │   │   │   ├── dirs
│   │   │   │   ├── dllentry.c
│   │   │   │   ├── globals.c
│   │   │   │   ├── globals.h
│   │   │   │   ├── mscms.def
│   │   │   │   ├── mscms.h
│   │   │   │   ├── mscms.rc
│   │   │   │   ├── object.c
│   │   │   │   ├── profile.c
│   │   │   │   ├── profman.c
│   │   │   │   ├── ps2.c
│   │   │   │   ├── ps2wrap.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── sti.h
│   │   │   │   ├── stierr.h
│   │   │   │   └── stireg.h
│   │   │   ├── profiles/
│   │   │   │   ├── apl12600.icm
│   │   │   │   ├── can4200n.icm
│   │   │   │   ├── epssproh.icm
│   │   │   │   ├── epsspron.icm
│   │   │   │   ├── gdg10w50.icm
│   │   │   │   ├── gdg10w65.icm
│   │   │   │   ├── gdg10w93.icm
│   │   │   │   ├── gdg14w50.icm
│   │   │   │   ├── gdg14w65.icm
│   │   │   │   ├── gdg14w93.icm
│   │   │   │   ├── gdg18w50.icm
│   │   │   │   ├── gdg18w65.icm
│   │   │   │   ├── gdg18w93.icm
│   │   │   │   ├── gdg22w50.icm
│   │   │   │   ├── gdg22w65.icm
│   │   │   │   ├── gdg22w93.icm
│   │   │   │   ├── gend9318.icm
│   │   │   │   ├── gend9322.icm
│   │   │   │   ├── hp1200bd.icm
│   │   │   │   ├── hp1200bp.icm
│   │   │   │   ├── hp1200d.icm
│   │   │   │   ├── hp1200nd.icm
│   │   │   │   ├── hp1200np.icm
│   │   │   │   ├── hp1200p.icm
│   │   │   │   ├── hp1600bd.icm
│   │   │   │   ├── hp1600bg.icm
│   │   │   │   ├── hp1600bp.icm
│   │   │   │   ├── hp1600cn.icm
│   │   │   │   ├── hp1600cp.icm
│   │   │   │   ├── hp1600d.icm
│   │   │   │   ├── hp1600g.icm
│   │   │   │   ├── hp1600mn.icm
│   │   │   │   ├── hp1600mp.icm
│   │   │   │   ├── hp1600nd.icm
│   │   │   │   ├── hp1600ng.icm
│   │   │   │   ├── hp1600np.icm
│   │   │   │   ├── hp1600p.icm
│   │   │   │   ├── hp310nd.icm
│   │   │   │   ├── hp310ng.icm
│   │   │   │   ├── hp320nd.icm
│   │   │   │   ├── hp320ng.icm
│   │   │   │   ├── hp500nd.icm
│   │   │   │   ├── hp500ng.icm
│   │   │   │   ├── hp540nd.icm
│   │   │   │   ├── hp540ng.icm
│   │   │   │   ├── hp540np.icm
│   │   │   │   ├── hp550nd.icm
│   │   │   │   ├── hp550ng.icm
│   │   │   │   ├── hp560nd.icm
│   │   │   │   ├── hp560ng.icm
│   │   │   │   ├── hp850cn.icm
│   │   │   │   ├── hp850cp.icm
│   │   │   │   ├── hp870cxn.icm
│   │   │   │   ├── hp870cxp.icm
│   │   │   │   ├── hpcl5mbp.icm
│   │   │   │   ├── hpcl5mnd.icm
│   │   │   │   ├── hpclj.icm
│   │   │   │   ├── hpclj5.icm
│   │   │   │   ├── hpclj5mn.icm
│   │   │   │   ├── hpcljbd.icm
│   │   │   │   ├── hpcljnd.icm
│   │   │   │   ├── icminst.inf
│   │   │   │   ├── lx1275d.icm
│   │   │   │   ├── mnebug15.icm
│   │   │   │   ├── mnebug18.icm
│   │   │   │   ├── mnebug21.icm
│   │   │   │   ├── mnp22g15.icm
│   │   │   │   ├── mnp22g18.icm
│   │   │   │   ├── mnp22g21.icm
│   │   │   │   ├── ntscic22.icm
│   │   │   │   ├── radd5018.icm
│   │   │   │   ├── srgb.icm
│   │   │   │   ├── tek3pxi.icm
│   │   │   │   ├── tekph560.icm
│   │   │   │   ├── tekph600.icm
│   │   │   │   ├── tkph340d.icm
│   │   │   │   ├── tkph340h.icm
│   │   │   │   ├── tkph350d.icm
│   │   │   │   ├── tkph550d.icm
│   │   │   │   ├── xrx4915d.icm
│   │   │   │   ├── xrx4915h.icm
│   │   │   │   └── xrxdpc55.icm
│   │   │   ├── dirs
│   │   │   └── icmsrc.inc
│   │   ├── image/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── i386/
│   │   │   │   ├── overblend.asm
│   │   │   │   └── sources
│   │   │   ├── memphis/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── tmp/
│   │   │   │   ├── alpha.cxx
│   │   │   │   ├── alphaimg.cxx
│   │   │   │   ├── alphatran.cxx
│   │   │   │   ├── dib.cxx
│   │   │   │   ├── dllinit.cxx
│   │   │   │   ├── gradrect.cxx
│   │   │   │   ├── image.hxx
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── tran.cxx
│   │   │   │   ├── tricalc.cxx
│   │   │   │   └── trimesh.cxx
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── alpha.cxx
│   │   │   ├── alphaimg.cxx
│   │   │   ├── alphatran.cxx
│   │   │   ├── dib.cxx
│   │   │   ├── dirs
│   │   │   ├── dllinit.cxx
│   │   │   ├── fix.h
│   │   │   ├── gdiext.h
│   │   │   ├── gdiext.rc
│   │   │   ├── gradrect.cxx
│   │   │   ├── image.hxx
│   │   │   ├── local.h
│   │   │   ├── msimg32.def
│   │   │   ├── msimg32.prf
│   │   │   ├── precomp.hxx
│   │   │   ├── sources.inc
│   │   │   ├── tran.cxx
│   │   │   ├── tricalc.cxx
│   │   │   └── trimesh.cxx
│   │   ├── inc/
│   │   │   ├── dbgext.h
│   │   │   ├── exehdr.h
│   │   │   ├── fontcs.h
│   │   │   ├── fot16.h
│   │   │   ├── gdisplp.h
│   │   │   ├── hmgshare.h
│   │   │   ├── ht.h
│   │   │   ├── kdftdbg.h
│   │   │   ├── mapfile.h
│   │   │   ├── ntgdi.h
│   │   │   ├── stdcall.inc
│   │   │   ├── umpd.h
│   │   │   ├── winres.h
│   │   │   └── xfflags.h
│   │   ├── kdexts2/
│   │   │   ├── array.cxx
│   │   │   ├── array.hxx
│   │   │   ├── basictypes.cxx
│   │   │   ├── basictypes.hxx
│   │   │   ├── callback.cxx
│   │   │   ├── callback.hxx
│   │   │   ├── dbgkdext.h
│   │   │   ├── dcexts.cxx
│   │   │   ├── ddexts.cxx
│   │   │   ├── ddiexts.cxx
│   │   │   ├── debug.cxx
│   │   │   ├── debug.hxx
│   │   │   ├── dumpers.cxx
│   │   │   ├── dumpers.hxx
│   │   │   ├── event.cxx
│   │   │   ├── event.hxx
│   │   │   ├── extapi.cxx
│   │   │   ├── extapi.hxx
│   │   │   ├── extparse.cxx
│   │   │   ├── extparse.hxx
│   │   │   ├── flags.cxx
│   │   │   ├── flags.hxx
│   │   │   ├── fontexts.cxx
│   │   │   ├── fontexts.hxx
│   │   │   ├── gdiexts.cxx
│   │   │   ├── gdikdx.def
│   │   │   ├── help.cxx
│   │   │   ├── hmgr.cxx
│   │   │   ├── hmgr.hxx
│   │   │   ├── input.cxx
│   │   │   ├── input.hxx
│   │   │   ├── kdexts.cxx
│   │   │   ├── kdexts.rc
│   │   │   ├── makefile
│   │   │   ├── math.cxx
│   │   │   ├── math.hxx
│   │   │   ├── objects.cxx
│   │   │   ├── objects.hxx
│   │   │   ├── output.cxx
│   │   │   ├── output.hxx
│   │   │   ├── path.cxx
│   │   │   ├── precomp.hxx
│   │   │   ├── process.cxx
│   │   │   ├── process.hxx
│   │   │   ├── region.cxx
│   │   │   ├── remote.cxx
│   │   │   ├── session.cxx
│   │   │   ├── session.hxx
│   │   │   ├── sources
│   │   │   ├── surface.cxx
│   │   │   ├── trace.cxx
│   │   │   ├── typeout.cxx
│   │   │   ├── typeout.hxx
│   │   │   ├── verifier.cxx
│   │   │   ├── viewer.cxx
│   │   │   └── viewer.hxx
│   │   ├── math/
│   │   │   ├── daytona/
│   │   │   │   ├── amd64/
│   │   │   │   │   ├── efloat.hxx
│   │   │   │   │   ├── math.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── xformer.cxx
│   │   │   │   ├── i386/
│   │   │   │   │   ├── efloat.hxx
│   │   │   │   │   ├── math.asm
│   │   │   │   │   ├── sources
│   │   │   │   │   └── xform.asm
│   │   │   │   ├── ia64/
│   │   │   │   │   ├── efloat.hxx
│   │   │   │   │   ├── math.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── xformer.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── efloat.hxx
│   │   │   │   │   ├── geninc.cxx
│   │   │   │   │   ├── math.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── xformer.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── fontmath.cxx
│   │   │   ├── makefile.inc
│   │   │   └── sources.inc
│   │   ├── mf3216/
│   │   │   ├── apientry.c
│   │   │   ├── beziers.c
│   │   │   ├── bitmaps.c
│   │   │   ├── colors.c
│   │   │   ├── conics.c
│   │   │   ├── debug.h
│   │   │   ├── emit.c
│   │   │   ├── entry.h
│   │   │   ├── fonts.c
│   │   │   ├── handlers.c
│   │   │   ├── handlers.h
│   │   │   ├── lines.c
│   │   │   ├── makefile
│   │   │   ├── mf3216.def
│   │   │   ├── mf3216.h
│   │   │   ├── mf3216.rc
│   │   │   ├── misc.c
│   │   │   ├── objects.c
│   │   │   ├── parser.c
│   │   │   ├── paths.c
│   │   │   ├── polygons.c
│   │   │   ├── preamble.c
│   │   │   ├── precomp.h
│   │   │   ├── rects.c
│   │   │   ├── regions.c
│   │   │   ├── sources
│   │   │   ├── text.c
│   │   │   ├── win16api.c
│   │   │   ├── win16api.h
│   │   │   └── xforms.c
│   │   ├── mstypeo/
│   │   │   └── dirs
│   │   ├── test/
│   │   │   ├── automation/
│   │   │   │   └── typo/
│   │   │   │       ├── denum.pl
│   │   │   │       ├── diffshow.pl
│   │   │   │       ├── options.sc
│   │   │   │       ├── output.bat
│   │   │   │       ├── tdiff.bat
│   │   │   │       ├── typo.bat
│   │   │   │       ├── typo.pl
│   │   │   │       └── verified.d
│   │   │   ├── fareast/
│   │   │   │   └── kiwi/
│   │   │   │       ├── kiwi.mak
│   │   │   │       ├── kiwi.mdp
│   │   │   │       └── main.cxx
│   │   │   ├── fontcmp/
│   │   │   │   ├── fonts/
│   │   │   │   │   ├── ssee1255.fon
│   │   │   │   │   ├── ssee1256.fon
│   │   │   │   │   ├── ssee1257.fon
│   │   │   │   │   ├── ssee163.fon
│   │   │   │   │   ├── ssee874.fon
│   │   │   │   │   ├── ssef1255.fon
│   │   │   │   │   ├── ssef1256.fon
│   │   │   │   │   ├── ssef1257.fon
│   │   │   │   │   ├── ssef163.fon
│   │   │   │   │   ├── ssef874.fon
│   │   │   │   │   ├── sserife.fon
│   │   │   │   │   ├── sserifee.fon
│   │   │   │   │   ├── sserifeg.fon
│   │   │   │   │   ├── sserifer.fon
│   │   │   │   │   ├── sserifet.fon
│   │   │   │   │   ├── sseriff.fon
│   │   │   │   │   ├── sseriffe.fon
│   │   │   │   │   ├── sseriffg.fon
│   │   │   │   │   ├── sseriffr.fon
│   │   │   │   │   └── sserifft.fon
│   │   │   │   ├── fontcmp.c
│   │   │   │   ├── fontcmp.h
│   │   │   │   ├── fontsl.ini
│   │   │   │   ├── fontss.ini
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── fonttest.nt/
│   │   │   │   ├── comdlg32mm/
│   │   │   │   │   ├── ntcpp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── winnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── cdids.h
│   │   │   │   │   ├── collate.ico
│   │   │   │   │   ├── color.c
│   │   │   │   │   ├── color.h
│   │   │   │   │   ├── color2.c
│   │   │   │   │   ├── comdlg32.def
│   │   │   │   │   ├── comdlg32.h
│   │   │   │   │   ├── comdlg32.inc
│   │   │   │   │   ├── comdlg32.ord
│   │   │   │   │   ├── comdlg32.rc
│   │   │   │   │   ├── data.c
│   │   │   │   │   ├── desktop.bmp
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dlgs.c
│   │   │   │   │   ├── dllload.c
│   │   │   │   │   ├── filebmps.bmp
│   │   │   │   │   ├── filemru.cpp
│   │   │   │   │   ├── filemru.h
│   │   │   │   │   ├── filenew.cpp
│   │   │   │   │   ├── filenew.h
│   │   │   │   │   ├── fileopen.c
│   │   │   │   │   ├── fileopen.h
│   │   │   │   │   ├── find.c
│   │   │   │   │   ├── find.h
│   │   │   │   │   ├── font.bmp
│   │   │   │   │   ├── font.c
│   │   │   │   │   ├── font.dlg
│   │   │   │   │   ├── font.h
│   │   │   │   │   ├── init.c
│   │   │   │   │   ├── isz.h
│   │   │   │   │   ├── l_horz.ico
│   │   │   │   │   ├── l_none.ico
│   │   │   │   │   ├── l_vert.ico
│   │   │   │   │   ├── landscap.ico
│   │   │   │   │   ├── nocoll8.ico
│   │   │   │   │   ├── p_horz.ico
│   │   │   │   │   ├── p_none.ico
│   │   │   │   │   ├── p_vert.ico
│   │   │   │   │   ├── parse.c
│   │   │   │   │   ├── portrait.ico
│   │   │   │   │   ├── printer.ico
│   │   │   │   │   ├── printnew.cpp
│   │   │   │   │   ├── printnew.dlg
│   │   │   │   │   ├── printnew.h
│   │   │   │   │   ├── prnsetup.c
│   │   │   │   │   ├── prnsetup.h
│   │   │   │   │   ├── psstampl.ico
│   │   │   │   │   ├── psstampp.ico
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── srccpp.inc
│   │   │   │   │   ├── tlog.cpp
│   │   │   │   │   ├── tlog.h
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   └── util.h
│   │   │   │   ├── ansiset.c
│   │   │   │   ├── ansiset.h
│   │   │   │   ├── dialogs.dlg
│   │   │   │   ├── dialogs.h
│   │   │   │   ├── enum.c
│   │   │   │   ├── enum.h
│   │   │   │   ├── eudc.c
│   │   │   │   ├── eudc.h
│   │   │   │   ├── fonttest.c
│   │   │   │   ├── fonttest.h
│   │   │   │   ├── fonttest.ico
│   │   │   │   ├── fonttest.ini
│   │   │   │   ├── fonttest.rc
│   │   │   │   ├── gcp.c
│   │   │   │   ├── gcp.h
│   │   │   │   ├── glyph.bmp
│   │   │   │   ├── glyph.c
│   │   │   │   ├── glyph.h
│   │   │   │   ├── glyphset.c
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── rings.c
│   │   │   │   ├── rings.h
│   │   │   │   ├── sources
│   │   │   │   ├── stringw.c
│   │   │   │   ├── stringw.h
│   │   │   │   ├── waterfal.c
│   │   │   │   ├── waterfal.h
│   │   │   │   ├── whirl.c
│   │   │   │   ├── whirl.h
│   │   │   │   ├── widths.c
│   │   │   │   └── widths.h
│   │   │   ├── ft/
│   │   │   │   ├── cars.bmp
│   │   │   │   ├── ft.c
│   │   │   │   ├── ft.h
│   │   │   │   ├── ft.ico
│   │   │   │   ├── ft.rc
│   │   │   │   ├── ft_tt.c
│   │   │   │   ├── ft_ttout.c
│   │   │   │   ├── ftalpha.c
│   │   │   │   ├── ftblt.c
│   │   │   │   ├── ftbm.c
│   │   │   │   ├── ftbm4.c
│   │   │   │   ├── ftbmtext.c
│   │   │   │   ├── ftbrush.c
│   │   │   │   ├── ftchar.c
│   │   │   │   ├── ftcolor.c
│   │   │   │   ├── ftcsr.c
│   │   │   │   ├── ftdib.c
│   │   │   │   ├── ftesc.c
│   │   │   │   ├── ftfill.c
│   │   │   │   ├── ftflag.c
│   │   │   │   ├── ftfntspd.c
│   │   │   │   ├── ftfonts.c
│   │   │   │   ├── ftgentxt.c
│   │   │   │   ├── ftjnl.c
│   │   │   │   ├── ftkern.c
│   │   │   │   ├── ftlfont.c
│   │   │   │   ├── ftlines.c
│   │   │   │   ├── ftmap.c
│   │   │   │   ├── ftmaze.c
│   │   │   │   ├── ftodd.c
│   │   │   │   ├── ftpal.c
│   │   │   │   ├── ftplg.c
│   │   │   │   ├── ftprint.c
│   │   │   │   ├── ftptext.c
│   │   │   │   ├── ftqtest.c
│   │   │   │   ├── ftreg.c
│   │   │   │   ├── ftreset.c
│   │   │   │   ├── ftsect.c
│   │   │   │   ├── ftstr.c
│   │   │   │   ├── fttest.c
│   │   │   │   ├── ftuni.c
│   │   │   │   ├── ftwin95.c
│   │   │   │   ├── ftxftxt.cxx
│   │   │   │   ├── gilmanw.fnt
│   │   │   │   ├── makefile
│   │   │   │   ├── mapevent.c
│   │   │   │   ├── patrickh.fnt
│   │   │   │   ├── patrickh.fon
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── gdibench/
│   │   │   │   ├── attr.c
│   │   │   │   ├── cpudump.c
│   │   │   │   ├── cpudump.h
│   │   │   │   ├── cycle.h
│   │   │   │   ├── gdibench.c
│   │   │   │   ├── gdibench.h
│   │   │   │   ├── gdibench.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stats.c
│   │   │   │   └── stats.h
│   │   │   ├── gdiplus/
│   │   │   │   ├── inc/
│   │   │   │   │   └── gdiplus.h
│   │   │   │   ├── prntest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── prntest.c
│   │   │   │   │   └── sources
│   │   │   │   └── test/
│   │   │   │       ├── makefile
│   │   │   │       ├── sources
│   │   │   │       ├── test.c
│   │   │   │       ├── wndstuff.c
│   │   │   │       ├── wndstuff.h
│   │   │   │       └── wndstuff.rc
│   │   │   ├── icmview/
│   │   │   │   ├── appinit.c
│   │   │   │   ├── appinit.h
│   │   │   │   ├── child.c
│   │   │   │   ├── child.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── dialogs.c
│   │   │   │   ├── dialogs.h
│   │   │   │   ├── dibinfo.c
│   │   │   │   ├── dibinfo.h
│   │   │   │   ├── dibs.c
│   │   │   │   ├── dibs.h
│   │   │   │   ├── icmview.c
│   │   │   │   ├── icmview.def
│   │   │   │   ├── icmview.h
│   │   │   │   ├── icmview.ico
│   │   │   │   ├── icmview.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── print.c
│   │   │   │   ├── print.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── regutil.c
│   │   │   │   ├── regutil.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── small.ico
│   │   │   │   └── sources
│   │   │   ├── imgtest/
│   │   │   │   ├── alpha.cxx
│   │   │   │   ├── bitmap.cxx
│   │   │   │   ├── cars.bmp
│   │   │   │   ├── chart.bmp
│   │   │   │   ├── disp.cxx
│   │   │   │   ├── disp.h
│   │   │   │   ├── disp.rc
│   │   │   │   ├── dispguid.h
│   │   │   │   ├── makefile
│   │   │   │   ├── monitor.bmp
│   │   │   │   ├── popup.bmp
│   │   │   │   ├── precomp.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── tessel.cxx
│   │   │   │   ├── test.cxx
│   │   │   │   ├── timer.cxx
│   │   │   │   ├── tranblt.cxx
│   │   │   │   └── util.cxx
│   │   │   ├── lpk/
│   │   │   │   ├── lpk.c
│   │   │   │   ├── lpk.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── testlpk.def
│   │   │   ├── mrmath/
│   │   │   │   ├── makefile
│   │   │   │   ├── mrmath.c
│   │   │   │   └── sources
│   │   │   ├── sprite/
│   │   │   │   ├── app.bmp
│   │   │   │   ├── makefile
│   │   │   │   ├── perpixel.cxx
│   │   │   │   ├── persp.c
│   │   │   │   ├── popup.big
│   │   │   │   ├── popup.bmp
│   │   │   │   ├── small.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── test.c
│   │   │   │   ├── wndstuff.c
│   │   │   │   ├── wndstuff.h
│   │   │   │   └── wndstuff.rc
│   │   │   ├── teff/
│   │   │   │   ├── hlp/
│   │   │   │   │   ├── afxcore.rtf
│   │   │   │   │   ├── afxprint.rtf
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
│   │   │   │   │   ├── recfirst.bmp
│   │   │   │   │   ├── reclast.bmp
│   │   │   │   │   ├── recnext.bmp
│   │   │   │   │   ├── recprev.bmp
│   │   │   │   │   ├── scmax.bmp
│   │   │   │   │   ├── scmenu.bmp
│   │   │   │   │   ├── scmin.bmp
│   │   │   │   │   ├── te.cnt
│   │   │   │   │   ├── te.hlp
│   │   │   │   │   ├── te.hm
│   │   │   │   │   ├── te.hpj
│   │   │   │   │   ├── te.log
│   │   │   │   │   └── te.ph
│   │   │   │   ├── res/
│   │   │   │   │   ├── te.ico
│   │   │   │   │   ├── te.rc2
│   │   │   │   │   ├── tedoc.ico
│   │   │   │   │   └── toolbar.bmp
│   │   │   │   ├── add-effect.txt
│   │   │   │   ├── box.h
│   │   │   │   ├── gen-oper.cpp
│   │   │   │   ├── gen-oper.h
│   │   │   │   ├── gen-shap.cpp
│   │   │   │   ├── gen-shap.h
│   │   │   │   ├── gen-text.cpp
│   │   │   │   ├── gen-text.h
│   │   │   │   ├── gen.bat
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── makehelp.bat
│   │   │   │   ├── poo.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── sed.exe
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── te-branch.cpp
│   │   │   │   ├── te-branch.h
│   │   │   │   ├── te-effect.cpp
│   │   │   │   ├── te-effect.h
│   │   │   │   ├── te-fill.cpp
│   │   │   │   ├── te-fill.h
│   │   │   │   ├── te-globals.h
│   │   │   │   ├── te-image.cpp
│   │   │   │   ├── te-image.h
│   │   │   │   ├── te-library.cpp
│   │   │   │   ├── te-library.h
│   │   │   │   ├── te-operator.h
│   │   │   │   ├── te-outline.cpp
│   │   │   │   ├── te-outline.h
│   │   │   │   ├── te-param.cpp
│   │   │   │   ├── te-param.h
│   │   │   │   ├── te-placement.h
│   │   │   │   ├── te-primitive.h
│   │   │   │   ├── te-shape.cpp
│   │   │   │   ├── te-shape.h
│   │   │   │   ├── te-textout.cpp
│   │   │   │   ├── te-textout.h
│   │   │   │   ├── te-texture.cpp
│   │   │   │   ├── te-texture.h
│   │   │   │   ├── te-tree.cpp
│   │   │   │   ├── te-tree.h
│   │   │   │   ├── te.aps
│   │   │   │   ├── te.clw
│   │   │   │   ├── te.cpp
│   │   │   │   ├── te.dsp
│   │   │   │   ├── te.dsw
│   │   │   │   ├── te.h
│   │   │   │   ├── te.ncb
│   │   │   │   ├── te.opt
│   │   │   │   ├── te.plg
│   │   │   │   ├── te.rc
│   │   │   │   ├── tedoc.cpp
│   │   │   │   ├── tedoc.h
│   │   │   │   ├── teview.cpp
│   │   │   │   ├── teview.h
│   │   │   │   ├── to-lower.bas
│   │   │   │   ├── to-lower.bat
│   │   │   │   ├── to-lower.txt
│   │   │   │   ├── to-upper.bas
│   │   │   │   ├── to-upper.bat
│   │   │   │   ├── upper1.txt
│   │   │   │   ├── upper2.txt
│   │   │   │   └── veclib.h
│   │   │   └── wvttest/
│   │   │       ├── makefile
│   │   │       ├── sources
│   │   │       ├── wvttest.c
│   │   │       └── wvttest.h
│   │   ├── uexts/
│   │   │   ├── debug.c
│   │   │   ├── gdiexts.def
│   │   │   ├── gdiexts.prf
│   │   │   ├── gdiexts.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── umpdproxy/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── umpdproxy.c
│   │   └── dirs
│   ├── ntuser/
│   │   ├── client/
│   │   │   ├── cursicon/
│   │   │   │   ├── app.ico
│   │   │   │   ├── appstart.cur
│   │   │   │   ├── arrow.cur
│   │   │   │   ├── autorun.cur
│   │   │   │   ├── autorun2.cur
│   │   │   │   ├── cross.cur
│   │   │   │   ├── error.ico
│   │   │   │   ├── hand.cur
│   │   │   │   ├── help.bmp
│   │   │   │   ├── help.cur
│   │   │   │   ├── ibeam.cur
│   │   │   │   ├── icon.cur
│   │   │   │   ├── info.ico
│   │   │   │   ├── nodrop.cur
│   │   │   │   ├── nwpen.cur
│   │   │   │   ├── question.ico
│   │   │   │   ├── rdr2dim.bmp
│   │   │   │   ├── rdr2dim.cur
│   │   │   │   ├── rdreast.cur
│   │   │   │   ├── rdrhorz.bmp
│   │   │   │   ├── rdrhorz.cur
│   │   │   │   ├── rdrne.cur
│   │   │   │   ├── rdrnorth.cur
│   │   │   │   ├── rdrnw.cur
│   │   │   │   ├── rdrse.cur
│   │   │   │   ├── rdrsouth.cur
│   │   │   │   ├── rdrsw.cur
│   │   │   │   ├── rdrvert.bmp
│   │   │   │   ├── rdrvert.cur
│   │   │   │   ├── rdrwest.cur
│   │   │   │   ├── sizeall.cur
│   │   │   │   ├── sizenesw.cur
│   │   │   │   ├── sizens.cur
│   │   │   │   ├── sizenwse.cur
│   │   │   │   ├── sizewe.cur
│   │   │   │   ├── uparrow.cur
│   │   │   │   ├── wait.cur
│   │   │   │   ├── warning.ico
│   │   │   │   └── windows.ico
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── i386/
│   │   │   │   ├── callproc.asm
│   │   │   │   ├── callret.asm
│   │   │   │   └── sources
│   │   │   ├── keizon/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── rc120dpi/
│   │   │   │   └── truetype.bmp
│   │   │   ├── rc96dpi/
│   │   │   │   └── truetype.bmp
│   │   │   ├── rcscale/
│   │   │   │   └── truetype.bmp
│   │   │   ├── wow64/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── acons.c
│   │   │   ├── btnctl.c
│   │   │   ├── callback.c
│   │   │   ├── callproc.h
│   │   │   ├── classc.c
│   │   │   ├── cldib.c
│   │   │   ├── clenum.c
│   │   │   ├── clglobal.c
│   │   │   ├── clhook.c
│   │   │   ├── client.c
│   │   │   ├── clienta.c
│   │   │   ├── clientw.c
│   │   │   ├── clinit.c
│   │   │   ├── clmenu.c
│   │   │   ├── clmsg.c
│   │   │   ├── clrect.c
│   │   │   ├── clres.c
│   │   │   ├── cltxt.h
│   │   │   ├── combo.c
│   │   │   ├── combodir.c
│   │   │   ├── comboini.c
│   │   │   ├── connect.c
│   │   │   ├── crecv.c
│   │   │   ├── csenda.c
│   │   │   ├── csendw.c
│   │   │   ├── csrstubs.c
│   │   │   ├── ctxapi.c
│   │   │   ├── ddemlcli.c
│   │   │   ├── ddemlcli.h
│   │   │   ├── ddemlwp.c
│   │   │   ├── ddetrack.c
│   │   │   ├── dirs
│   │   │   ├── dispcb.tpl
│   │   │   ├── dlgbegin.c
│   │   │   ├── dlgend.c
│   │   │   ├── dlgmgr.c
│   │   │   ├── dlgmgr2.c
│   │   │   ├── dlgmgrc.c
│   │   │   ├── dmmnem.c
│   │   │   ├── draw.c
│   │   │   ├── drawtext.c
│   │   │   ├── eckanji.c
│   │   │   ├── edecrare.c
│   │   │   ├── editec.c
│   │   │   ├── editml.c
│   │   │   ├── editsl.c
│   │   │   ├── edmlonce.c
│   │   │   ├── edmlrare.c
│   │   │   ├── edslrare.c
│   │   │   ├── extract.c
│   │   │   ├── fareast.c
│   │   │   ├── fntsweep.c
│   │   │   ├── getsetc.c
│   │   │   ├── globals.h
│   │   │   ├── handles.c
│   │   │   ├── hdata.c
│   │   │   ├── help.c
│   │   │   ├── hsz.c
│   │   │   ├── imectl.c
│   │   │   ├── immhotky.c
│   │   │   ├── instance.c
│   │   │   ├── keybrdc.c
│   │   │   ├── lb1.c
│   │   │   ├── lboxctl1.c
│   │   │   ├── lboxctl2.c
│   │   │   ├── lboxctl3.c
│   │   │   ├── lboxmult.c
│   │   │   ├── lboxrare.c
│   │   │   ├── lboxvar.c
│   │   │   ├── makefile.inc
│   │   │   ├── mdimenu.c
│   │   │   ├── mdiwin.c
│   │   │   ├── menuc.c
│   │   │   ├── menuddc.c
│   │   │   ├── mmcl.c
│   │   │   ├── mngrayc.c
│   │   │   ├── monitor.c
│   │   │   ├── msgbox.c
│   │   │   ├── ntcftxt.h
│   │   │   ├── ntstubs.c
│   │   │   ├── oemxlate.c
│   │   │   ├── perf.c
│   │   │   ├── precomp.h
│   │   │   ├── queuec.c
│   │   │   ├── random.c
│   │   │   ├── reader.c
│   │   │   ├── reason.c
│   │   │   ├── register.c
│   │   │   ├── res.rc
│   │   │   ├── rtlinit.c
│   │   │   ├── rtlres.c
│   │   │   ├── sbapi.c
│   │   │   ├── sources.inc
│   │   │   ├── statctl.c
│   │   │   ├── stdptcl.c
│   │   │   ├── strid.mc
│   │   │   ├── strings.c
│   │   │   ├── user32.def
│   │   │   ├── user32.hst
│   │   │   ├── user32.prf
│   │   │   ├── usercli.h
│   │   │   ├── util.c
│   │   │   ├── winable.c
│   │   │   ├── winmgrc.c
│   │   │   ├── wow.c
│   │   │   ├── wsprintf.c
│   │   │   ├── wstrings.c
│   │   │   └── xact.c
│   │   ├── embedded/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── user.sld
│   │   ├── imm/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── keizon/
│   │   │   │   └── makefile
│   │   │   ├── wow6432/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── alt_t1.bmp
│   │   │   ├── back_c1.bmp
│   │   │   ├── back_t1.bmp
│   │   │   ├── caps_c1.bmp
│   │   │   ├── caps_t1.bmp
│   │   │   ├── clwinnls.c
│   │   │   ├── com.c
│   │   │   ├── conime.c
│   │   │   ├── context.c
│   │   │   ├── ctrl_t1.bmp
│   │   │   ├── ctxtinfo.c
│   │   │   ├── del_c1.bmp
│   │   │   ├── dirs
│   │   │   ├── enter_c1.bmp
│   │   │   ├── enter_t1.bmp
│   │   │   ├── esc_c1.bmp
│   │   │   ├── esc_t1.bmp
│   │   │   ├── globals.c
│   │   │   ├── hotkey.c
│   │   │   ├── imemenu.c
│   │   │   ├── imm32.def
│   │   │   ├── imm32.prf
│   │   │   ├── immcli.h
│   │   │   ├── immime.c
│   │   │   ├── imminit.c
│   │   │   ├── input.c
│   │   │   ├── ins_c1.bmp
│   │   │   ├── jtranmsg.c
│   │   │   ├── kcodecnv.c
│   │   │   ├── ktranmsg.c
│   │   │   ├── label_c1.bmp
│   │   │   ├── label_t1.bmp
│   │   │   ├── layime.c
│   │   │   ├── layout.c
│   │   │   ├── makefile.inc
│   │   │   ├── misc.c
│   │   │   ├── precomp.h
│   │   │   ├── regword.c
│   │   │   ├── res.rc
│   │   │   ├── sftkbdc1.c
│   │   │   ├── sftkbdt1.c
│   │   │   ├── shift_c1.bmp
│   │   │   ├── shift_t1.bmp
│   │   │   ├── softkbd.c
│   │   │   ├── softkbd.h
│   │   │   ├── sources.inc
│   │   │   ├── tab_c1.bmp
│   │   │   ├── tab_t1.bmp
│   │   │   └── transsub.c
│   │   ├── inc/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── keizon/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── wow6432/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── callback.tpl
│   │   │   ├── cb.lst
│   │   │   ├── cscall.tpl
│   │   │   ├── csrhlpr.h
│   │   │   ├── csrmsg.h
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── messages.h
│   │   │   ├── msgdef.lst
│   │   │   ├── msgdef.tpl
│   │   │   ├── ntcb.h
│   │   │   ├── ntsend.h
│   │   │   ├── ntuser.h
│   │   │   ├── scf.lst
│   │   │   ├── sources.inc
│   │   │   ├── user.h
│   │   │   ├── usercall.h
│   │   │   └── wow.h
│   │   ├── kbd/
│   │   │   ├── all_kbds/
│   │   │   │   ├── kbda1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbda2/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbda3/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdal/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdarme/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdarmw/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdaze/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdazel/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdbe/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdbene/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdblr/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdbr/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdbu/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdca/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdcan/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdcr/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdcz/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdcz1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdcz2/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdda/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbddiv1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbddiv2/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbddv/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdes/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdest/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdfa/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdfc/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdfi/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdfo/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdfr/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdgae/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdgeo/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdgkl/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdgr/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdgr1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdhe/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdhe220/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdhe319/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdheb/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdhebx/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdhela2/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdhela3/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdhept/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdhu/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdhu1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdic/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdinasa/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdinben/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdindev/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdinguj/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdinhin/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdinkan/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdinmal/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdinmar/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdinori/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdinpun/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdintam/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdintel/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdir/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdit/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdit142/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdkaz/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdkyr/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdla/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdlt/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdlt1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdlv/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdlv1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdmac/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdmon/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdne/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdno/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdpl/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdpl1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdpo/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdro/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdru/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdru1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdsf/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdsg/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdsl/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdsl1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdsp/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdsw/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdsyr1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdsyr2/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdtat/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdth0/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdth1/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdth2/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdth3/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdtuf/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdtuq/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbduk/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdur/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdurdu/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdurs/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdusa/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdusl/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdusr/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdusx/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbduzb/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdvntc/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdycc/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── kbdycl/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── dirs
│   │   │   │   └── makefile.inc
│   │   │   ├── embedded/
│   │   │   │   ├── keyboard_albanian_{19e7cc44-dfb1-431c-bc17-dc5c8179f552}.sld
│   │   │   │   ├── keyboard_arabic_101_{142b7b18-bc79-4014-bac0-90bc985c29bb}.sld
│   │   │   │   ├── keyboard_arabic_102_azerty_{93c8c2f6-19a6-44e4-ab60-ffabf5ca78a2}.sld
│   │   │   │   ├── keyboard_arabic_102_{3853a690-04cd-425d-82c6-083b43e6fdad}.sld
│   │   │   │   ├── keyboard_armenian_eastern_{1475176d-46e6-4fda-9fc9-0e6086faf478}.sld
│   │   │   │   ├── keyboard_armenian_western_{62acc673-2d9e-4861-8b70-e9bef52afe9e}.sld
│   │   │   │   ├── keyboard_azeri_cyrillic_{2425769d-5660-45dd-aa01-095080bda63a}.sld
│   │   │   │   ├── keyboard_azeri_latin_{5c2feea1-95be-44e6-91a2-2a78422866de}.sld
│   │   │   │   ├── keyboard_belarusian_{99c7a889-efec-4e5b-aad7-3950d249027d}.sld
│   │   │   │   ├── keyboard_belgian_comma_{3a95941f-b50b-4a90-a203-fda4c7e228a6}.sld
│   │   │   │   ├── keyboard_belgian_french_{0c68fbcb-5469-4171-9198-953f4316c340}.sld
│   │   │   │   ├── keyboard_belgian_period_{ee6d61af-bb21-4a73-8dd3-b07289063acc}.sld
│   │   │   │   ├── keyboard_bulgarian_latin_{9d5405ed-8f40-4ea5-a4b1-b1c285c51889}.sld
│   │   │   │   ├── keyboard_bulgarian_{b3aeb493-066b-43a0-8c08-0aa3cadb1ad1}.sld
│   │   │   │   ├── keyboard_canadian_french_legacy_{117c4caf-6b1b-4a7e-a983-e91be8db7673}.sld
│   │   │   │   ├── keyboard_canadian_french_{2ce77b0c-9f79-4387-aff9-c706824b7572}.sld
│   │   │   │   ├── keyboard_canadian_multilingual_standard_{7c244e67-875a-4220-8d13-29f876c81305}.sld
│   │   │   │   ├── keyboard_chinese_simplified_us_keyboard_{04d47e59-0b0c-4c62-abd2-f1050bbabe09}.sld
│   │   │   │   ├── keyboard_chinese_traditional_us_keyboard_{24e13e8b-0e55-4c04-a538-4471fc1a093d}.sld
│   │   │   │   ├── keyboard_croatian_{8946f0c9-b175-4285-8e4c-1cb1824bfa23}.sld
│   │   │   │   ├── keyboard_czech_programmers_{6b9eccca-4f78-4a62-84e2-001c6a823a15}.sld
│   │   │   │   ├── keyboard_czech_qwerty_{5e4150f1-2d94-4102-a30e-67d6ae555b15}.sld
│   │   │   │   ├── keyboard_czech_{ca036a01-ac63-4dee-87cb-deabac733a53}.sld
│   │   │   │   ├── keyboard_danish_{41122009-06f0-4fc6-a668-7e39ff0a10c4}.sld
│   │   │   │   ├── keyboard_devanagari_inscript_{d6f10c84-568f-4247-ad3e-9658a6d05796}.sld
│   │   │   │   ├── keyboard_divehi_phonetic_{57afba16-d2fb-46f6-9ff8-703453b8704b}.sld
│   │   │   │   ├── keyboard_divehi_typewriter_{348bac45-a1d0-4175-b4a6-0e87132e309e}.sld
│   │   │   │   ├── keyboard_dutch_{115fdf54-1dd2-4421-a0cf-45a8f302285a}.sld
│   │   │   │   ├── keyboard_estonian_{99160b24-d95b-44b0-867f-54209f9a5911}.sld
│   │   │   │   ├── keyboard_faeroese_{de93b88b-5333-4527-b955-8b58fd5f21ef}.sld
│   │   │   │   ├── keyboard_farsi_{748eaa3c-2fd2-46d7-88a8-029eaf4fb09e}.sld
│   │   │   │   ├── keyboard_finnish_{46968fc5-e806-41ec-add0-f480ea3241ab}.sld
│   │   │   │   ├── keyboard_french_{8d17c5c6-12b8-431b-89dc-ccd644b92cb2}.sld
│   │   │   │   ├── keyboard_fyro_macedonian_{1d885855-03af-440c-b12d-3c8e47020c60}.sld
│   │   │   │   ├── keyboard_gaelic_{40586883-a79a-47eb-bb38-866ac9186b92}.sld
│   │   │   │   ├── keyboard_georgian_{19a3992a-a791-4745-b124-a6db8873a622}.sld
│   │   │   │   ├── keyboard_german_ibm_{f32e59d1-540a-4244-b809-113bdb491a4e}.sld
│   │   │   │   ├── keyboard_german_{b8c9a1c5-197a-4945-8d10-a54fcca9bb82}.sld
│   │   │   │   ├── keyboard_greek_220_latin_{62f8c1fe-14b9-41a5-a6e8-43ce59885d1c}.sld
│   │   │   │   ├── keyboard_greek_220_{b9e9e861-dbc9-4d9b-8db9-3a52dd123f57}.sld
│   │   │   │   ├── keyboard_greek_319_latin_{e029367b-ac36-4386-bed1-7f6b860660a7}.sld
│   │   │   │   ├── keyboard_greek_319_{187ce077-5c10-4b57-b784-72474b658404}.sld
│   │   │   │   ├── keyboard_greek_latin_{4c8eb21d-27da-4379-a5f6-70ad76039da3}.sld
│   │   │   │   ├── keyboard_greek_polytonic_{b431c08a-d833-4351-ab71-d473d6844754}.sld
│   │   │   │   ├── keyboard_greek_{b32d5deb-25f5-4e88-b373-ece671ad0d4b}.sld
│   │   │   │   ├── keyboard_gujarati_{ca10e6bc-1c80-4ae3-baaa-c48272a54cef}.sld
│   │   │   │   ├── keyboard_hebrew_{9410d023-a698-42d2-9063-fdfba1cb938c}.sld
│   │   │   │   ├── keyboard_hindi_traditional_{35578ab5-6a62-4b97-aae6-a748356b2b0e}.sld
│   │   │   │   ├── keyboard_hungarian_101key_{2b85d659-11cf-456b-b256-1b9dbc33e2d6}.sld
│   │   │   │   ├── keyboard_hungarian_{cbbba5c1-b0e9-4510-a59e-fafc999167f6}.sld
│   │   │   │   ├── keyboard_icelandic_{66bed58d-4393-4cd5-a660-78ec8b9619f7}.sld
│   │   │   │   ├── keyboard_irish_{e5f2715d-5efd-466e-ba52-c841851212af}.sld
│   │   │   │   ├── keyboard_italian_142_{08722c22-a6c3-414e-902d-81f157c3e890}.sld
│   │   │   │   ├── keyboard_italian_{9a8cfece-9ac9-4c33-8f55-410c33e4f80e}.sld
│   │   │   │   ├── keyboard_japanese_{46ea9067-6115-4814-9e5e-8b285c148c35}.sld
│   │   │   │   ├── keyboard_kannada_{473507db-e177-448e-ac9f-bfc3c732ede4}.sld
│   │   │   │   ├── keyboard_kazakh_{beae49e4-f7ab-452d-9c22-09f039d6d5a6}.sld
│   │   │   │   ├── keyboard_korean_{d109f076-ae26-40a3-9b48-9753bc026c30}.sld
│   │   │   │   ├── keyboard_kyrgyz_cyrillic_{e024ed84-7c8e-4d8c-8c73-3b57194e2757}.sld
│   │   │   │   ├── keyboard_latin_american_{098ebdc6-f494-4c6b-9c55-da8b228cfbf8}.sld
│   │   │   │   ├── keyboard_latvian_qwerty_{cc8bf25d-bc75-421c-a8f5-a2aebf59e47a}.sld
│   │   │   │   ├── keyboard_latvian_{86095f57-93ed-4261-beda-da7b6234ce30}.sld
│   │   │   │   ├── keyboard_lithuanian_ibm_{7d36eb5e-ffe1-402c-8b8e-56284617f8ba}.sld
│   │   │   │   ├── keyboard_lithuanian_{5c4fda70-b518-417f-8666-416dc6e7ac71}.sld
│   │   │   │   ├── keyboard_marathi_{4ed5f38c-de3b-4289-b416-9cd308717a2e}.sld
│   │   │   │   ├── keyboard_mongolian_cyrillic_{ccd60c66-2bb9-4203-9507-7c739b5b24b9}.sld
│   │   │   │   ├── keyboard_norwegian_{10abd63f-0dac-4583-9766-1e41d406f07f}.sld
│   │   │   │   ├── keyboard_polish_214_{1bea0bca-a48e-49a1-a801-c39609c39c51}.sld
│   │   │   │   ├── keyboard_polish_{e0c2416f-6f60-4c5d-ac81-da2e1e2f1e36}.sld
│   │   │   │   ├── keyboard_portuguese_brazilian_abnt2_{3c0c0e00-5718-44d5-b127-a9868908fb51}.sld
│   │   │   │   ├── keyboard_portuguese_brazilian_abnt_{87273aa0-9827-4a87-a7cd-92bd7d03c04a}.sld
│   │   │   │   ├── keyboard_portuguese_{104e06ce-eed2-4f7a-9de9-412f101ac3bc}.sld
│   │   │   │   ├── keyboard_punjabi_{33d15852-ddcc-485e-a369-458dac2885ac}.sld
│   │   │   │   ├── keyboard_romanian_{21125551-51f9-4da6-a328-4af385cce8dd}.sld
│   │   │   │   ├── keyboard_russian_typewriter_{415f54b0-a95b-4b43-92cf-f64054293a27}.sld
│   │   │   │   ├── keyboard_russian_{aa2402ac-b37c-4f4d-900e-d9d182f1ca88}.sld
│   │   │   │   ├── keyboard_serbian_cyrillic_{abe356a8-4fa5-47f3-834f-ec17010f6895}.sld
│   │   │   │   ├── keyboard_serbian_latin_{debc288b-0010-403a-95da-cb6077288188}.sld
│   │   │   │   ├── keyboard_slovak_qwerty_{e8ff1ca6-f286-4384-b4d0-62aa7df2c960}.sld
│   │   │   │   ├── keyboard_slovak_{86b86ad8-d7a6-4338-aaf5-c6602e375599}.sld
│   │   │   │   ├── keyboard_slovenian_{683c33dd-bc98-4837-8c07-013d62d94ea2}.sld
│   │   │   │   ├── keyboard_spanish_variation_{2e930ac1-8ff5-4bfa-adbf-ecb12d4a8652}.sld
│   │   │   │   ├── keyboard_spanish_{8dd3bcc0-6350-4abf-9402-b703e30d19d7}.sld
│   │   │   │   ├── keyboard_swedish_{74f5f0d0-6341-4823-9936-168d1e81b104}.sld
│   │   │   │   ├── keyboard_swiss_french_{3946ac26-f589-4a1f-b347-e15eb9c2281d}.sld
│   │   │   │   ├── keyboard_swiss_german_{bff2c958-dda5-45e2-81d3-91cafe47d37e}.sld
│   │   │   │   ├── keyboard_syriac_phonetic_{bbc41ce7-7dfc-498f-8baf-da172a63ff31}.sld
│   │   │   │   ├── keyboard_syriac_{c4da1cce-5f70-4aca-9761-5b4ca1f34c9a}.sld
│   │   │   │   ├── keyboard_tamil_{b1742eae-ecd9-49ea-b5c5-46b5b8f37a7a}.sld
│   │   │   │   ├── keyboard_tatar_{6b5a1a43-0539-43ef-9059-c20c38c4c561}.sld
│   │   │   │   ├── keyboard_telugu_{104b3e81-a616-4dd6-9b7e-ce6cb8728782}.sld
│   │   │   │   ├── keyboard_thai_kedmanee_non-shiftlock_{d5e7e9fb-c8be-4d8d-9bf4-3533eb874d54}.sld
│   │   │   │   ├── keyboard_thai_kedmanee_{24d5ab9b-933a-4bff-9f5b-84b68296fff0}.sld
│   │   │   │   ├── keyboard_thai_pattachote_non-shiftlock_{d637bdf9-abd6-4179-9061-8531865994a4}.sld
│   │   │   │   ├── keyboard_thai_pattachote_{c382f305-aea3-42db-bc82-a8e1c8e83e35}.sld
│   │   │   │   ├── keyboard_turkish_f_{398e0598-3044-4c49-9466-b956579eb77d}.sld
│   │   │   │   ├── keyboard_turkish_q_{b4b975e2-c3bb-4e81-86ba-8a31c20d205b}.sld
│   │   │   │   ├── keyboard_ukrainian_{3b743fc8-8c25-47fb-9b2d-226980b38749}.sld
│   │   │   │   ├── keyboard_united_kingdom_{cdd9283d-78e7-471a-9d14-946b714e4f7d}.sld
│   │   │   │   ├── keyboard_urdu_{dad7e5eb-b98f-428a-8bd5-180d4c3127c0}.sld
│   │   │   │   ├── keyboard_us_dvorak_left_hand_{b9759785-9374-4f79-a9e7-a6ef3828e571}.sld
│   │   │   │   ├── keyboard_us_dvorak_right_hand_{c948e9b1-83ef-4785-85d6-c5ad840fbb38}.sld
│   │   │   │   ├── keyboard_us_dvorak_{4e19445d-c462-4d94-9194-b69b3f1a049f}.sld
│   │   │   │   ├── keyboard_us_english_table_for_ibm_arabic_238_l_{ba56d53a-a497-4965-b871-837e9364d5fb}.sld
│   │   │   │   ├── keyboard_us_english_{ec12657c-cbce-42c4-af68-812ead5c2dc1}.sld
│   │   │   │   ├── keyboard_us_international_{694d666f-94bb-4723-bcfe-3fc7f884c134}.sld
│   │   │   │   ├── keyboard_uzbek_cyrillic_{c184d85e-7988-473f-89ec-cce23a5b3e3b}.sld
│   │   │   │   ├── keyboard_vietnamese_{6fe4da70-c7b9-467e-acfb-4c83beaca103}.sld
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── fe_kbds/
│   │   │   │   ├── common/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── fekbdcom.c
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── jpn/
│   │   │   │   │   ├── 101/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbd101.c
│   │   │   │   │   │   ├── kbd101.def
│   │   │   │   │   │   ├── kbd101.h
│   │   │   │   │   │   ├── kbd101.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── 106/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbd106.c
│   │   │   │   │   │   ├── kbd106.def
│   │   │   │   │   │   ├── kbd106.h
│   │   │   │   │   │   ├── kbd106.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── 106n/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbd106n.c
│   │   │   │   │   │   ├── kbd106n.def
│   │   │   │   │   │   ├── kbd106n.h
│   │   │   │   │   │   ├── kbd106n.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── ax2/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbdax2.c
│   │   │   │   │   │   ├── kbdax2.def
│   │   │   │   │   │   ├── kbdax2.h
│   │   │   │   │   │   ├── kbdax2.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── f3ahvoas/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── f3ahvoas.c
│   │   │   │   │   │   ├── f3ahvoas.def
│   │   │   │   │   │   ├── f3ahvoas.h
│   │   │   │   │   │   ├── f3ahvoas.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── ibm02/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbdibm02.c
│   │   │   │   │   │   ├── kbdibm02.def
│   │   │   │   │   │   ├── kbdibm02.h
│   │   │   │   │   │   ├── kbdibm02.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   └── kbdjpn.h
│   │   │   │   │   ├── jpn/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbdjpn.c
│   │   │   │   │   │   ├── kbdjpn.def
│   │   │   │   │   │   ├── kbdjpn.rc
│   │   │   │   │   │   ├── multi.c
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── kbdnec/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbdnec.c
│   │   │   │   │   │   ├── kbdnec.def
│   │   │   │   │   │   ├── kbdnec.h
│   │   │   │   │   │   ├── kbdnec.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── kbdnec95/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbdnec95.c
│   │   │   │   │   │   ├── kbdnec95.def
│   │   │   │   │   │   ├── kbdnec95.h
│   │   │   │   │   │   ├── kbdnec95.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── kbdnecat/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbdnecat.c
│   │   │   │   │   │   ├── kbdnecat.def
│   │   │   │   │   │   ├── kbdnecat.h
│   │   │   │   │   │   ├── kbdnecat.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── kbdnecnt/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbdnecnt.c
│   │   │   │   │   │   ├── kbdnecnt.def
│   │   │   │   │   │   ├── kbdnecnt.h
│   │   │   │   │   │   ├── kbdnecnt.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── lk411a/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbdlk41a.c
│   │   │   │   │   │   ├── kbdlk41a.def
│   │   │   │   │   │   ├── kbdlk41a.h
│   │   │   │   │   │   ├── kbdlk41a.rc
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── lk411j/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbdlk41j.c
│   │   │   │   │   │   ├── kbdlk41j.def
│   │   │   │   │   │   ├── kbdlk41j.h
│   │   │   │   │   │   ├── kbdlk41j.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── japan.inc
│   │   │   │   ├── kor/
│   │   │   │   │   ├── 101a/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbd101a.c
│   │   │   │   │   │   ├── kbd101a.def
│   │   │   │   │   │   ├── kbd101a.h
│   │   │   │   │   │   ├── kbd101a.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── 101b/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbd101b.c
│   │   │   │   │   │   ├── kbd101b.def
│   │   │   │   │   │   ├── kbd101b.h
│   │   │   │   │   │   ├── kbd101b.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── 101c/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbd101c.c
│   │   │   │   │   │   ├── kbd101c.def
│   │   │   │   │   │   ├── kbd101c.h
│   │   │   │   │   │   ├── kbd101c.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── 103/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbd103.c
│   │   │   │   │   │   ├── kbd103.def
│   │   │   │   │   │   ├── kbd103.h
│   │   │   │   │   │   ├── kbd103.rc
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── kor/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── wow6432/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── kbdkor.c
│   │   │   │   │   │   ├── kbdkor.def
│   │   │   │   │   │   ├── kbdkor.rc
│   │   │   │   │   │   ├── multi.c
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── korea.inc
│   │   │   │   ├── dirs
│   │   │   │   └── fekbds.inc
│   │   │   ├── kbdus/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── wow6432/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── txt/
│   │   │   │   ├── archive/
│   │   │   │   │   └── kbdttous.txt
│   │   │   │   ├── kbda1.txt
│   │   │   │   ├── kbda2.txt
│   │   │   │   ├── kbda3.txt
│   │   │   │   ├── kbdal.txt
│   │   │   │   ├── kbdarme.txt
│   │   │   │   ├── kbdarmw.txt
│   │   │   │   ├── kbdaze.txt
│   │   │   │   ├── kbdazel.txt
│   │   │   │   ├── kbdbe.txt
│   │   │   │   ├── kbdbene.txt
│   │   │   │   ├── kbdblr.txt
│   │   │   │   ├── kbdbr.txt
│   │   │   │   ├── kbdbu.txt
│   │   │   │   ├── kbdca.txt
│   │   │   │   ├── kbdcan.txt
│   │   │   │   ├── kbdcr.txt
│   │   │   │   ├── kbdcz.txt
│   │   │   │   ├── kbdcz1.txt
│   │   │   │   ├── kbdcz2.txt
│   │   │   │   ├── kbdda.txt
│   │   │   │   ├── kbddiv1.txt
│   │   │   │   ├── kbddiv2.txt
│   │   │   │   ├── kbddv.txt
│   │   │   │   ├── kbdes.txt
│   │   │   │   ├── kbdest.txt
│   │   │   │   ├── kbdfa.txt
│   │   │   │   ├── kbdfc.txt
│   │   │   │   ├── kbdfi.txt
│   │   │   │   ├── kbdfo.txt
│   │   │   │   ├── kbdfr.txt
│   │   │   │   ├── kbdgae.txt
│   │   │   │   ├── kbdgeo.txt
│   │   │   │   ├── kbdgkl.txt
│   │   │   │   ├── kbdgr.txt
│   │   │   │   ├── kbdgr1.txt
│   │   │   │   ├── kbdhe.txt
│   │   │   │   ├── kbdhe220.txt
│   │   │   │   ├── kbdhe319.txt
│   │   │   │   ├── kbdheb.txt
│   │   │   │   ├── kbdhebx.txt
│   │   │   │   ├── kbdhela2.txt
│   │   │   │   ├── kbdhela3.txt
│   │   │   │   ├── kbdhept.txt
│   │   │   │   ├── kbdhu.txt
│   │   │   │   ├── kbdhu1.txt
│   │   │   │   ├── kbdic.txt
│   │   │   │   ├── kbdinasa.txt
│   │   │   │   ├── kbdinben.txt
│   │   │   │   ├── kbdindev.txt
│   │   │   │   ├── kbdinguj.txt
│   │   │   │   ├── kbdinhin.txt
│   │   │   │   ├── kbdinkan.txt
│   │   │   │   ├── kbdinmal.txt
│   │   │   │   ├── kbdinmar.txt
│   │   │   │   ├── kbdinori.txt
│   │   │   │   ├── kbdinpun.txt
│   │   │   │   ├── kbdintam.txt
│   │   │   │   ├── kbdintel.txt
│   │   │   │   ├── kbdir.txt
│   │   │   │   ├── kbdit.txt
│   │   │   │   ├── kbdit142.txt
│   │   │   │   ├── kbdkaz.txt
│   │   │   │   ├── kbdkyr.txt
│   │   │   │   ├── kbdla.txt
│   │   │   │   ├── kbdlt.txt
│   │   │   │   ├── kbdlt1.txt
│   │   │   │   ├── kbdlv.txt
│   │   │   │   ├── kbdlv1.txt
│   │   │   │   ├── kbdmac.txt
│   │   │   │   ├── kbdmon.txt
│   │   │   │   ├── kbdne.txt
│   │   │   │   ├── kbdno.txt
│   │   │   │   ├── kbdpl.txt
│   │   │   │   ├── kbdpl1.txt
│   │   │   │   ├── kbdpo.txt
│   │   │   │   ├── kbdro.txt
│   │   │   │   ├── kbdru.txt
│   │   │   │   ├── kbdru1.txt
│   │   │   │   ├── kbdsf.txt
│   │   │   │   ├── kbdsg.txt
│   │   │   │   ├── kbdsl.txt
│   │   │   │   ├── kbdsl1.txt
│   │   │   │   ├── kbdsp.txt
│   │   │   │   ├── kbdsw.txt
│   │   │   │   ├── kbdsyr1.txt
│   │   │   │   ├── kbdsyr2.txt
│   │   │   │   ├── kbdtat.txt
│   │   │   │   ├── kbdth0.txt
│   │   │   │   ├── kbdth1.txt
│   │   │   │   ├── kbdth2.txt
│   │   │   │   ├── kbdth3.txt
│   │   │   │   ├── kbdtuf.txt
│   │   │   │   ├── kbdtuq.txt
│   │   │   │   ├── kbduk.txt
│   │   │   │   ├── kbdur.txt
│   │   │   │   ├── kbdurdu.txt
│   │   │   │   ├── kbdurs.txt
│   │   │   │   ├── kbdus.txt
│   │   │   │   ├── kbdusa.txt
│   │   │   │   ├── kbdusl.txt
│   │   │   │   ├── kbdusr.txt
│   │   │   │   ├── kbdusx.txt
│   │   │   │   ├── kbduzb.txt
│   │   │   │   ├── kbdvntc.txt
│   │   │   │   ├── kbdycc.txt
│   │   │   │   └── kbdycl.txt
│   │   │   ├── diffit.cmd
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── readme.txt
│   │   │   └── sources.inc
│   │   ├── kdexts/
│   │   │   ├── kd/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── kdexts.c
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources.inc
│   │   │   │   ├── userexts.c
│   │   │   │   └── userexts.rc
│   │   │   ├── ntsd/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── kdexts.c
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources.inc
│   │   │   │   ├── userexts.c
│   │   │   │   └── userexts.rc
│   │   │   ├── dirs
│   │   │   ├── exts.h
│   │   │   ├── genuedef.c
│   │   │   ├── kdexts.c
│   │   │   ├── precomp.h
│   │   │   ├── process.h
│   │   │   ├── ptagdbg.bat
│   │   │   ├── stdext64.c
│   │   │   ├── stdext64.h
│   │   │   ├── userexts.c
│   │   │   ├── userexts.rc
│   │   │   ├── userkdx.h
│   │   │   ├── vkeytbl.pl
│   │   │   └── wm.pl
│   │   ├── kernel/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── keizon/
│   │   │   │   ├── makefil0
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── access.c
│   │   │   ├── access.h
│   │   │   ├── acons.c
│   │   │   ├── atom.c
│   │   │   ├── base.c
│   │   │   ├── calcclrc.c
│   │   │   ├── callcf.tpl
│   │   │   ├── caption.c
│   │   │   ├── capture.c
│   │   │   ├── caret.c
│   │   │   ├── class.c
│   │   │   ├── classchg.c
│   │   │   ├── cleanup.c
│   │   │   ├── clipbrd.c
│   │   │   ├── createw.c
│   │   │   ├── cursor.c
│   │   │   ├── dc.c
│   │   │   ├── ddemlsvr.c
│   │   │   ├── ddemlsvr.h
│   │   │   ├── ddetrack.c
│   │   │   ├── debug.c
│   │   │   ├── desktop.c
│   │   │   ├── dirs
│   │   │   ├── dragdrop.c
│   │   │   ├── drawfrm.c
│   │   │   ├── dtbitmap.c
│   │   │   ├── dwp.c
│   │   │   ├── enumwin.c
│   │   │   ├── event.c
│   │   │   ├── ex.c
│   │   │   ├── exitwin.c
│   │   │   ├── fekbd.c
│   │   │   ├── focusact.c
│   │   │   ├── fullscr.c
│   │   │   ├── getset.c
│   │   │   ├── ghost.c
│   │   │   ├── globals.c
│   │   │   ├── globals.h
│   │   │   ├── handtabl.c
│   │   │   ├── heap.c
│   │   │   ├── help.c
│   │   │   ├── hidevice.c
│   │   │   ├── hooks.c
│   │   │   ├── hotkeys.c
│   │   │   ├── hungapp.c
│   │   │   ├── icons.c
│   │   │   ├── imehotky.c
│   │   │   ├── inctlpan.c
│   │   │   ├── init.c
│   │   │   ├── input.c
│   │   │   ├── job.c
│   │   │   ├── kbd.c
│   │   │   ├── kbdlyout.c
│   │   │   ├── keyboard.c
│   │   │   ├── keyconv.c
│   │   │   ├── libmgmt.c
│   │   │   ├── loadbits.c
│   │   │   ├── logon.c
│   │   │   ├── makefile.inc
│   │   │   ├── menu.c
│   │   │   ├── menudd.c
│   │   │   ├── metrics.c
│   │   │   ├── minmax.c
│   │   │   ├── misc.c
│   │   │   ├── miscutil.c
│   │   │   ├── mnaccel.c
│   │   │   ├── mnapi.c
│   │   │   ├── mnchange.c
│   │   │   ├── mncomput.c
│   │   │   ├── mncreate.c
│   │   │   ├── mndraw.c
│   │   │   ├── mndstry.c
│   │   │   ├── mngray.c
│   │   │   ├── mnkey.c
│   │   │   ├── mnloop.c
│   │   │   ├── mnpopup.c
│   │   │   ├── mnsel.c
│   │   │   ├── mnstate.c
│   │   │   ├── mnsys.c
│   │   │   ├── movesize.c
│   │   │   ├── msgbeep.c
│   │   │   ├── multimon.c
│   │   │   ├── newmouse.c
│   │   │   ├── ntimm.c
│   │   │   ├── ntinput.c
│   │   │   ├── ntstubs.c
│   │   │   ├── paint.c
│   │   │   ├── palette.c
│   │   │   ├── pnp.c
│   │   │   ├── pool.c
│   │   │   ├── power.c
│   │   │   ├── precomp.h
│   │   │   ├── profile.c
│   │   │   ├── ptag.bat
│   │   │   ├── ptag.lst
│   │   │   ├── ptag.tpl
│   │   │   ├── queue.c
│   │   │   ├── random.c
│   │   │   ├── rare.c
│   │   │   ├── sbapi.c
│   │   │   ├── sbctl.c
│   │   │   ├── scrollw.c
│   │   │   ├── security.c
│   │   │   ├── sendmsg.c
│   │   │   ├── server.c
│   │   │   ├── service.c
│   │   │   ├── shadow.c
│   │   │   ├── showwin.c
│   │   │   ├── sirens.c
│   │   │   ├── snapshot.c
│   │   │   ├── sources.inc
│   │   │   ├── spb.c
│   │   │   ├── sprite.c
│   │   │   ├── srvhook.c
│   │   │   ├── srvmsg.c
│   │   │   ├── ssend.c
│   │   │   ├── strid.mc
│   │   │   ├── swp.c
│   │   │   ├── syscmd.c
│   │   │   ├── sysmet.c
│   │   │   ├── taskman.c
│   │   │   ├── text.c
│   │   │   ├── timers.c
│   │   │   ├── tmswitch.c
│   │   │   ├── tooltips.c
│   │   │   ├── tounicod.c
│   │   │   ├── update.c
│   │   │   ├── usergdi.c
│   │   │   ├── userk.h
│   │   │   ├── validate.c
│   │   │   ├── visrgn.c
│   │   │   ├── winable.c
│   │   │   ├── winable2.c
│   │   │   ├── winhtky.c
│   │   │   ├── winloop2.c
│   │   │   ├── winmgr.c
│   │   │   ├── winprop.c
│   │   │   ├── winsta.c
│   │   │   ├── winwhere.c
│   │   │   ├── wmicon.c
│   │   │   └── xlate.c
│   │   ├── rtl/
│   │   │   ├── client/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── keizon/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── wow6432/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── alignrec.c
│   │   │   │   ├── chartran.c
│   │   │   │   ├── dirs
│   │   │   │   ├── draw.c
│   │   │   │   ├── drawtext.c
│   │   │   │   ├── getset.c
│   │   │   │   ├── help.c
│   │   │   │   ├── input.c
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── menu.c
│   │   │   │   ├── mmrtl.c
│   │   │   │   ├── random.c
│   │   │   │   ├── rect.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── text.c
│   │   │   │   ├── winevent.c
│   │   │   │   ├── winmgr.c
│   │   │   │   ├── winprop.c
│   │   │   │   └── wow.c
│   │   │   ├── kernel/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── keizon/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── alignrec.c
│   │   │   │   ├── chartran.c
│   │   │   │   ├── dirs
│   │   │   │   ├── draw.c
│   │   │   │   ├── drawtext.c
│   │   │   │   ├── getset.c
│   │   │   │   ├── help.c
│   │   │   │   ├── input.c
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── menu.c
│   │   │   │   ├── mmrtl.c
│   │   │   │   ├── random.c
│   │   │   │   ├── rect.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── text.c
│   │   │   │   ├── winevent.c
│   │   │   │   ├── winmgr.c
│   │   │   │   ├── winprop.c
│   │   │   │   └── wow.c
│   │   │   ├── alignrec.c
│   │   │   ├── chartran.c
│   │   │   ├── dirs
│   │   │   ├── draw.c
│   │   │   ├── drawtext.c
│   │   │   ├── getset.c
│   │   │   ├── help.c
│   │   │   ├── input.c
│   │   │   ├── menu.c
│   │   │   ├── mmrtl.c
│   │   │   ├── precomp.h
│   │   │   ├── random.c
│   │   │   ├── rect.c
│   │   │   ├── sources.inc
│   │   │   ├── text.c
│   │   │   ├── userrtl.h
│   │   │   ├── winevent.c
│   │   │   ├── winmgr.c
│   │   │   ├── winprop.c
│   │   │   └── wow.c
│   │   ├── server/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── api.c
│   │   │   ├── command.c
│   │   │   ├── console.ico
│   │   │   ├── debug.c
│   │   │   ├── dirs
│   │   │   ├── exitwin.c
│   │   │   ├── exports.c
│   │   │   ├── globals.c
│   │   │   ├── globals.h
│   │   │   ├── harderr.c
│   │   │   ├── icadis.c
│   │   │   ├── icamsg.c
│   │   │   ├── instdev.c
│   │   │   ├── makefile.inc
│   │   │   ├── msgbeep.c
│   │   │   ├── precomp.h
│   │   │   ├── reclient.c
│   │   │   ├── res.rc
│   │   │   ├── sendmsg.c
│   │   │   ├── server.c
│   │   │   ├── sources.inc
│   │   │   ├── strid.mc
│   │   │   ├── usersrv.h
│   │   │   └── warning.bmp
│   │   ├── tools/
│   │   │   ├── perf/
│   │   │   │   ├── install.bat
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── perfmsg.h
│   │   │   │   ├── perfuser.c
│   │   │   │   ├── perfuser.def
│   │   │   │   ├── perfuser.reg
│   │   │   │   ├── perfutil.c
│   │   │   │   ├── perfutil.h
│   │   │   │   ├── sources
│   │   │   │   ├── userctrnm.h
│   │   │   │   ├── userctrs.mc
│   │   │   │   ├── userctrsmc.rc
│   │   │   │   ├── userdata.c
│   │   │   │   └── userdata.h
│   │   │   ├── showicon/
│   │   │   │   ├── makefile
│   │   │   │   ├── mycomp.ico
│   │   │   │   ├── resource.h
│   │   │   │   ├── sample16.ico
│   │   │   │   ├── sample32.ico
│   │   │   │   ├── sample64.ico
│   │   │   │   ├── showicon.cpp
│   │   │   │   ├── showicon.h
│   │   │   │   ├── showicon.ico
│   │   │   │   ├── showicon.rc
│   │   │   │   └── sources
│   │   │   ├── usrbench/
│   │   │   │   ├── ab.h
│   │   │   │   ├── abtest.inc
│   │   │   │   ├── aw.h
│   │   │   │   ├── awtest.inc
│   │   │   │   ├── bench.c
│   │   │   │   ├── bench.h
│   │   │   │   ├── cycle.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mp300.ico
│   │   │   │   ├── note300.ico
│   │   │   │   ├── precomp.h
│   │   │   │   ├── readme
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stats.c
│   │   │   │   ├── stats.h
│   │   │   │   ├── usrbench.c
│   │   │   │   ├── usrbench.h
│   │   │   │   └── usrbench.rc
│   │   │   └── dirs
│   │   └── dirs
│   ├── rtl/
│   │   ├── client/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── kernel/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── heap.c
│   │   ├── precomp.h
│   │   ├── sources.inc
│   │   └── tag.c
│   ├── syminfo/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── sources
│   │   └── syminfo.cpp
│   ├── termspl/
│   │   ├── kmsplapi.h
│   │   ├── kmspool.c
│   │   ├── makefile
│   │   ├── musspl.c
│   │   ├── musspl.h
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── splkernl.c
│   │   ├── umpdhook.c
│   │   ├── yspool.c
│   │   └── yspool.h
│   ├── umode/
│   │   ├── amd64/
│   │   │   └── sources
│   │   ├── daytona/
│   │   │   ├── amd64/
│   │   │   │   └── sd-placeholder
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── i386/
│   │   │   └── sources
│   │   ├── ia64/
│   │   │   └── sources
│   │   ├── keizon/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── wow6432/
│   │   │   ├── amd64/
│   │   │   │   └── sd-placeholder
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── makefile.inc
│   │   └── sources.inc
│   ├── w32inc/
│   │   ├── asdf.h
│   │   ├── dbgtag.bat
│   │   ├── dbgtag.lst
│   │   ├── dbgtag.tpl
│   │   ├── gre.h
│   │   ├── heap.h
│   │   ├── immstruc.h
│   │   ├── immuser.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── newres.h
│   │   ├── sources
│   │   ├── usergdi.h
│   │   ├── w32err.h
│   │   ├── w32gdip.h
│   │   ├── w32p.h
│   │   ├── w32w64a.h
│   │   ├── w32wow64.h
│   │   └── winuserk.h
│   ├── winsrv/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── makefile.inc
│   │   ├── sources.inc
│   │   ├── vgaoem.fnt
│   │   ├── vgasys.fnt
│   │   ├── winsrv.prf
│   │   ├── winsrv.rc
│   │   └── winsrv.src
│   ├── wow6432/
│   │   ├── daytona/
│   │   │   ├── amd64/
│   │   │   │   ├── services.stb
│   │   │   │   └── table.stb
│   │   │   ├── i386/
│   │   │   │   ├── services.stb
│   │   │   │   └── table.stb
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── i386/
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── makefile.inc
│   │   ├── services.tab
│   │   └── sources.inc
│   ├── wow64win/
│   │   ├── cgen/
│   │   │   ├── cgenhdr.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── winbld.c
│   │   │   └── winincs.cpp
│   │   ├── vermsg/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── vermsg.c
│   │   │   └── vermsg.rc
│   │   ├── whcon/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── whcon.tpl
│   │   │   └── whconerr.tpl
│   │   ├── whwin32/
│   │   │   ├── callcf.tpl
│   │   │   ├── cbtypes.tpl
│   │   │   ├── cscall.tpl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── messages.h
│   │   │   ├── msgpro.h
│   │   │   ├── msgthnk.tpl
│   │   │   ├── msgxpt.h
│   │   │   ├── ntcbc.tpl
│   │   │   ├── sources
│   │   │   ├── whwin32.tpl
│   │   │   ├── whwin32er.tpl
│   │   │   ├── whwin32p.h
│   │   │   └── wow64dx.c
│   │   ├── wow64lg2/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── wow64lg2.def
│   │   │   └── wow64lg2.rc
│   │   ├── wow64win/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── wow64win.rc
│   │   │   └── wow64win.src
│   │   ├── dirs
│   │   └── sources.inc
│   ├── core.inc
│   └── dirs
├── ddk/
│   ├── src/
│   │   └── input/
│   │       └── layout/
│   │           ├── all_kbds/
│   │           │   ├── kbdfr/
│   │           │   │   ├── kbdfr.c
│   │           │   │   ├── kbdfr.def
│   │           │   │   ├── kbdfr.h
│   │           │   │   ├── kbdfr.rc
│   │           │   │   ├── makefile
│   │           │   │   ├── makefile.inc
│   │           │   │   └── sources
│   │           │   ├── kbdgr/
│   │           │   │   ├── kbdgr.c
│   │           │   │   ├── kbdgr.def
│   │           │   │   ├── kbdgr.h
│   │           │   │   ├── kbdgr.rc
│   │           │   │   ├── makefile
│   │           │   │   ├── makefile.inc
│   │           │   │   └── sources
│   │           │   └── dirs
│   │           ├── fe_kbds/
│   │           │   ├── jpn/
│   │           │   │   ├── 101/
│   │           │   │   │   ├── kbd101.c
│   │           │   │   │   ├── kbd101.def
│   │           │   │   │   ├── kbd101.h
│   │           │   │   │   ├── kbd101.rc
│   │           │   │   │   ├── makefile
│   │           │   │   │   └── sources
│   │           │   │   ├── 106/
│   │           │   │   │   ├── kbd106.c
│   │           │   │   │   ├── kbd106.def
│   │           │   │   │   ├── kbd106.h
│   │           │   │   │   ├── kbd106.rc
│   │           │   │   │   ├── makefile
│   │           │   │   │   └── sources
│   │           │   │   ├── inc/
│   │           │   │   │   └── kbdjpn.h
│   │           │   │   ├── dirs
│   │           │   │   └── japan.inc
│   │           │   ├── dirs
│   │           │   └── fekbds.inc
│   │           ├── kbdus/
│   │           │   ├── kbdus.c
│   │           │   ├── kbdus.def
│   │           │   ├── kbdus.h
│   │           │   ├── kbdus.rc
│   │           │   ├── makefile
│   │           │   ├── makefile.inc
│   │           │   └── sources
│   │           ├── dirs
│   │           ├── makefile.inc
│   │           └── sources.inc
│   ├── ddk_windows.ini
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── dload/
│   ├── apphelp.c
│   ├── duser.cpp
│   ├── gdi32.c
│   ├── gdiplus.cpp
│   ├── imm32.c
│   ├── makefile
│   ├── msimg32.c
│   ├── oleacc.c
│   ├── sources
│   ├── user32.c
│   └── windowspch.h
├── feime/
│   ├── chnuconv/
│   │   ├── chs/
│   │   │   ├── chnuconv.chm
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cht/
│   │   │   ├── chnuconv.chm
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chtlang/
│   │   │   ├── chnuconv.chm
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chnuconv.c
│   │   ├── chnuconv.h
│   │   ├── chnuconv.ico
│   │   ├── chnuconv.rc
│   │   ├── dirs
│   │   ├── resource.h
│   │   ├── sources.inc
│   │   ├── srcproc.c
│   │   └── tgtproc.c
│   ├── chs/
│   │   ├── embedded/
│   │   │   ├── makefile
│   │   │   ├── microsoft_simplified_chinese_legacy_imes_{d310ea57-b3ff-423b-8fe8-49527f21e020}.sld
│   │   │   └── sources
│   │   ├── help/
│   │   │   ├── imegen.chm
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── winabc.cnt
│   │   │   ├── winabc.hlp
│   │   │   ├── winbx.chm
│   │   │   ├── winbx.cnt
│   │   │   ├── winbx.hlp
│   │   │   ├── wingb.chm
│   │   │   ├── wingb.cnt
│   │   │   ├── wingb.hlp
│   │   │   ├── winhk.cnt
│   │   │   ├── winhk.hlp
│   │   │   ├── winime.chm
│   │   │   ├── winime.cnt
│   │   │   ├── winime.hlp
│   │   │   ├── winpy.chm
│   │   │   ├── winpy.cnt
│   │   │   ├── winpy.hlp
│   │   │   ├── winsp.chm
│   │   │   ├── winsp.cnt
│   │   │   ├── winsp.hlp
│   │   │   ├── winzm.chm
│   │   │   ├── winzm.cnt
│   │   │   └── winzm.hlp
│   │   ├── mbsrc/
│   │   │   ├── chinese.bmp
│   │   │   ├── fchar.txt
│   │   │   ├── hkcha.txt
│   │   │   ├── hkzm.txt
│   │   │   ├── winbx.bmp
│   │   │   ├── winbx.ico
│   │   │   ├── winbx.txt
│   │   │   ├── wincha.txt
│   │   │   ├── winhk.txt
│   │   │   ├── winpho.txt
│   │   │   ├── winpy.ico
│   │   │   ├── winpy.txt
│   │   │   ├── winsp.ico
│   │   │   ├── winsp.txt
│   │   │   ├── winxbx.txt
│   │   │   ├── winxpy.txt
│   │   │   ├── winxsp.txt
│   │   │   ├── winxzm.txt
│   │   │   ├── winzm.bmp
│   │   │   ├── winzm.ico
│   │   │   └── winzm.txt
│   │   ├── ntabc/
│   │   │   ├── winabc/
│   │   │   │   ├── abc95def.h
│   │   │   │   ├── abc95ui.c
│   │   │   │   ├── abc95wp.c
│   │   │   │   ├── abcbx.h
│   │   │   │   ├── abcdsp.h
│   │   │   │   ├── abcsda.bmp
│   │   │   │   ├── abcsda.c
│   │   │   │   ├── abcsda.h
│   │   │   │   ├── abcsdan.bmp
│   │   │   │   ├── abcstd.bmp
│   │   │   │   ├── abcstdn.bmp
│   │   │   │   ├── abcw2.h
│   │   │   │   ├── addword.c
│   │   │   │   ├── biao1.bmp
│   │   │   │   ├── biao2.bmp
│   │   │   │   ├── chinese.bmp
│   │   │   │   ├── cur.bmp
│   │   │   │   ├── data.h
│   │   │   │   ├── dialogs.dlg
│   │   │   │   ├── end.bmp
│   │   │   │   ├── end2.bmp
│   │   │   │   ├── english.bmp
│   │   │   │   ├── fullshp.bmp
│   │   │   │   ├── halfshp.bmp
│   │   │   │   ├── hand.cur
│   │   │   │   ├── home.bmp
│   │   │   │   ├── home2.bmp
│   │   │   │   ├── ime.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── new.h
│   │   │   │   ├── none.bmp
│   │   │   │   ├── nsoftkbd.bmp
│   │   │   │   ├── numb.bmp
│   │   │   │   ├── pagedown.bmp
│   │   │   │   ├── pageup.bmp
│   │   │   │   ├── pageup2.bmp
│   │   │   │   ├── pgdown2.bmp
│   │   │   │   ├── resource.h
│   │   │   │   ├── resrc1.h
│   │   │   │   ├── snumb.bmp
│   │   │   │   ├── softkbd.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── updown.bmp
│   │   │   │   ├── winabc.cwd
│   │   │   │   ├── winabc.def
│   │   │   │   ├── winabc.ovl
│   │   │   │   ├── winabc.rc
│   │   │   │   └── winabc.rcv
│   │   │   └── dirs
│   │   ├── ntgb/
│   │   │   ├── wingb/
│   │   │   │   ├── dbgx86.bat
│   │   │   │   ├── hand.cur
│   │   │   │   ├── ime.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── wingb.def
│   │   │   │   └── wingb.rc
│   │   │   ├── winnm/
│   │   │   │   ├── ime.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── winnm.def
│   │   │   │   ├── winnm.mak
│   │   │   │   └── winnm.rc
│   │   │   ├── c.bmp
│   │   │   ├── candd.bmp
│   │   │   ├── canddp.bmp
│   │   │   ├── cande.bmp
│   │   │   ├── candep.bmp
│   │   │   ├── candh.bmp
│   │   │   ├── candhp.bmp
│   │   │   ├── candinf1.bmp
│   │   │   ├── candinf2.bmp
│   │   │   ├── candlx.bmp
│   │   │   ├── candmult.bmp
│   │   │   ├── candprmp.bmp
│   │   │   ├── candsel.bmp
│   │   │   ├── candu.bmp
│   │   │   ├── candui.c
│   │   │   ├── candup.bmp
│   │   │   ├── chcand.c
│   │   │   ├── chinese.bmp
│   │   │   ├── code.bmp
│   │   │   ├── compose.c
│   │   │   ├── compui.c
│   │   │   ├── cz.bmp
│   │   │   ├── data.c
│   │   │   ├── ddis.c
│   │   │   ├── dirs
│   │   │   ├── english.bmp
│   │   │   ├── eudc.bmp
│   │   │   ├── fullshp.bmp
│   │   │   ├── gb.bmp
│   │   │   ├── halfshp.bmp
│   │   │   ├── hand.cur
│   │   │   ├── imedefs.h
│   │   │   ├── imename.bmp
│   │   │   ├── imexgbna.bmp
│   │   │   ├── init.c
│   │   │   ├── leftnone.bmp
│   │   │   ├── midnone.bmp
│   │   │   ├── mmonitor.c
│   │   │   ├── none.bmp
│   │   │   ├── nosymbol.bmp
│   │   │   ├── notify.c
│   │   │   ├── nsoftkbd.bmp
│   │   │   ├── regword.c
│   │   │   ├── resource.h
│   │   │   ├── rghtnone.bmp
│   │   │   ├── softkbd.bmp
│   │   │   ├── statusui.c
│   │   │   ├── symbol.bmp
│   │   │   ├── toascii.c
│   │   │   ├── ui.c
│   │   │   └── uisubs.c
│   │   ├── ntgen/
│   │   │   ├── upimeres/
│   │   │   │   ├── imegen.bmp
│   │   │   │   ├── imegen.ico
│   │   │   │   ├── new.rc
│   │   │   │   ├── resrc1.h
│   │   │   │   ├── updr16.c
│   │   │   │   ├── upimeres.c
│   │   │   │   ├── upimeres.h
│   │   │   │   └── useres.c
│   │   │   ├── basefunc.c
│   │   │   ├── bitmap1.bmp
│   │   │   ├── bitmap2.bmp
│   │   │   ├── conv.c
│   │   │   ├── conv.h
│   │   │   ├── convcomm.c
│   │   │   ├── convdlg.c
│   │   │   ├── dcondlg.ccc
│   │   │   ├── dconvdlg.c
│   │   │   ├── imegen.c
│   │   │   ├── imegen.ico
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── prop.c
│   │   │   ├── prop.h
│   │   │   ├── propshet.aps
│   │   │   ├── propshet.h
│   │   │   ├── propshet.rc
│   │   │   ├── recnvdlg.c
│   │   │   ├── sortdlg.c
│   │   │   ├── sources
│   │   │   ├── upimeres.c
│   │   │   ├── upimeres.h
│   │   │   └── userdic.c
│   │   ├── ntime/
│   │   │   ├── imegen/
│   │   │   │   ├── ime.ico
│   │   │   │   ├── imegen.def
│   │   │   │   ├── imegen.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winbx/
│   │   │   │   ├── chinese.bmp
│   │   │   │   ├── ime.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── winbx.def
│   │   │   │   ├── winbx.mb
│   │   │   │   └── winbx.rc
│   │   │   ├── wincha/
│   │   │   │   ├── hkcha.mb
│   │   │   │   ├── ime.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── wincha.def
│   │   │   │   ├── wincha.mb
│   │   │   │   └── wincha.rc
│   │   │   ├── winhk/
│   │   │   │   ├── ime.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── winhk.def
│   │   │   │   ├── winhk.emb
│   │   │   │   ├── winhk.mb
│   │   │   │   └── winhk.rc
│   │   │   ├── winpho/
│   │   │   │   ├── ime.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── winpho.def
│   │   │   │   ├── winpho.mb
│   │   │   │   └── winpho.rc
│   │   │   ├── winpy/
│   │   │   │   ├── ime.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── winpy.def
│   │   │   │   ├── winpy.mb
│   │   │   │   └── winpy.rc
│   │   │   ├── winsp/
│   │   │   │   ├── ime.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── winsp.def
│   │   │   │   ├── winsp.mb
│   │   │   │   └── winsp.rc
│   │   │   ├── winzm/
│   │   │   │   ├── chinese.bmp
│   │   │   │   ├── hkzm.mb
│   │   │   │   ├── ime.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── winzm.def
│   │   │   │   ├── winzm.mb
│   │   │   │   └── winzm.rc
│   │   │   ├── candd.bmp
│   │   │   ├── canddp.bmp
│   │   │   ├── cande.bmp
│   │   │   ├── candep.bmp
│   │   │   ├── candh.bmp
│   │   │   ├── candhp.bmp
│   │   │   ├── candinf1.bmp
│   │   │   ├── candinf2.bmp
│   │   │   ├── candlx.bmp
│   │   │   ├── candmult.bmp
│   │   │   ├── candprmp.bmp
│   │   │   ├── candsel.bmp
│   │   │   ├── candu.bmp
│   │   │   ├── candui.c
│   │   │   ├── candup.bmp
│   │   │   ├── chcand.c
│   │   │   ├── chinese.bmp
│   │   │   ├── compose.c
│   │   │   ├── compui.c
│   │   │   ├── crtword.c
│   │   │   ├── cz.bmp
│   │   │   ├── data.c
│   │   │   ├── ddis.c
│   │   │   ├── dirs
│   │   │   ├── eng.c
│   │   │   ├── eng.h
│   │   │   ├── english.bmp
│   │   │   ├── eudc.bmp
│   │   │   ├── fullshp.bmp
│   │   │   ├── getdes.c
│   │   │   ├── halfshp.bmp
│   │   │   ├── hand.cur
│   │   │   ├── imedefs.h
│   │   │   ├── immsec.c
│   │   │   ├── immsec.h
│   │   │   ├── init.c
│   │   │   ├── none.bmp
│   │   │   ├── nosymbol.bmp
│   │   │   ├── notify.c
│   │   │   ├── nsoftkbd.bmp
│   │   │   ├── privcon.h
│   │   │   ├── regword.c
│   │   │   ├── resource.h
│   │   │   ├── softkbd.bmp
│   │   │   ├── statusui.c
│   │   │   ├── symbol.bmp
│   │   │   ├── toascii.c
│   │   │   ├── ui.c
│   │   │   └── uisubs.c
│   │   └── dirs
│   ├── cht/
│   │   ├── cblocks/
│   │   │   ├── res/
│   │   │   │   ├── 100kil~1.bmp
│   │   │   │   ├── 10kilo~1.bmp
│   │   │   │   ├── 1kilog~1.bmp
│   │   │   │   ├── arrow.bmp
│   │   │   │   ├── bit1.bmp
│   │   │   │   ├── bit2.bmp
│   │   │   │   ├── bit3.bmp
│   │   │   │   ├── block.bmp
│   │   │   │   ├── cblocks.ic2
│   │   │   │   ├── cblocks.ico
│   │   │   │   ├── cblocks.rc2
│   │   │   │   ├── cursor1.cur
│   │   │   │   ├── fire.wav
│   │   │   │   ├── ground.wav
│   │   │   │   ├── hit.wav
│   │   │   │   └── toolbar.bmp
│   │   │   ├── about.cpp
│   │   │   ├── about.h
│   │   │   ├── blockdoc.cpp
│   │   │   ├── blockdoc.h
│   │   │   ├── blockvw.cpp
│   │   │   ├── blockvw.h
│   │   │   ├── cblocks.cpp
│   │   │   ├── cblocks.h
│   │   │   ├── cblocks.rc
│   │   │   ├── dib.cpp
│   │   │   ├── dib.h
│   │   │   ├── dibpal.cpp
│   │   │   ├── dibpal.h
│   │   │   ├── mainfrm.cpp
│   │   │   ├── mainfrm.h
│   │   │   ├── makefile
│   │   │   ├── mem.h
│   │   │   ├── mybar.cpp
│   │   │   ├── mybar.h
│   │   │   ├── myblock.cpp
│   │   │   ├── myblock.h
│   │   │   ├── mysprite.cpp
│   │   │   ├── mysprite.h
│   │   │   ├── mystatus.cpp
│   │   │   ├── mystatus.h
│   │   │   ├── osbview.cpp
│   │   │   ├── osbview.h
│   │   │   ├── phsprite.cpp
│   │   │   ├── phsprite.h
│   │   │   ├── queue.cpp
│   │   │   ├── queue.h
│   │   │   ├── resource.h
│   │   │   ├── slot.cpp
│   │   │   ├── slot.h
│   │   │   ├── sources
│   │   │   ├── splstno.cpp
│   │   │   ├── splstno.h
│   │   │   ├── sprite.cpp
│   │   │   ├── sprite.h
│   │   │   ├── spriteno.h
│   │   │   ├── spritlst.cpp
│   │   │   ├── spritlst.h
│   │   │   ├── statis.cpp
│   │   │   ├── statis.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── tip.cpp
│   │   │   ├── tip.h
│   │   │   ├── wave.cpp
│   │   │   ├── wave.h
│   │   │   ├── waveodev.cpp
│   │   │   └── waveodev.h
│   │   ├── chajei/
│   │   │   ├── chajei.def
│   │   │   ├── chajei.rc
│   │   │   ├── chajei.rcv
│   │   │   ├── chajei.tok
│   │   │   ├── chinese.bmp
│   │   │   ├── ime.ico
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── data/
│   │   │   ├── a15.org
│   │   │   ├── a15.tbl
│   │   │   ├── a234.org
│   │   │   ├── a234.tbl
│   │   │   ├── acode.org
│   │   │   ├── acode.tbl
│   │   │   ├── arphr.tbl
│   │   │   ├── arptr.tbl
│   │   │   ├── array30.tab
│   │   │   ├── arrayhw.tab
│   │   │   ├── chajei.big5
│   │   │   ├── chajei.gb
│   │   │   ├── chajei.uni
│   │   │   ├── chajeigb.txt
│   │   │   ├── dayi.big5
│   │   │   ├── dayi.gb
│   │   │   ├── dayi.uni
│   │   │   ├── dayigb.txt
│   │   │   ├── dayiphr.tbl
│   │   │   ├── dayiptr.tbl
│   │   │   ├── lcphrase.tbl
│   │   │   ├── lcphrase.txt
│   │   │   ├── lcptr.tbl
│   │   │   ├── lcword.uni
│   │   │   ├── makefile
│   │   │   ├── msdayi.org
│   │   │   ├── msdayi.tbl
│   │   │   ├── phon.big5
│   │   │   ├── phon.gb
│   │   │   ├── phon.org
│   │   │   ├── phon.tbl
│   │   │   ├── phon.txt
│   │   │   ├── phon.uni
│   │   │   ├── phoncode.org
│   │   │   ├── phoncode.tbl
│   │   │   ├── phongb.txt
│   │   │   ├── phonptr.org
│   │   │   ├── phonptr.tbl
│   │   │   └── sources
│   │   ├── data2/
│   │   │   ├── lcphrase.tbl
│   │   │   ├── lcphrase.txt
│   │   │   ├── lcptr.tbl
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dayi/
│   │   │   ├── chinese.bmp
│   │   │   ├── dayi.def
│   │   │   ├── dayi.rc
│   │   │   ├── dayi.rcv
│   │   │   ├── dayi.tok
│   │   │   ├── ime.ico
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── embedded/
│   │   │   ├── imeprototype.sld
│   │   │   ├── makefile
│   │   │   ├── microsoft_traditional_chinese_legacy_imes_{206d2244-70f9-49a5-8d8f-0f1d81684233}.sld
│   │   │   └── sources
│   │   ├── ime96a/
│   │   │   ├── i386/
│   │   │   │   ├── tintlgnt.ime
│   │   │   │   └── tintlphr.exe
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tintlgb.imd
│   │   │   ├── tintlgd.imd
│   │   │   ├── tintlgl.imd
│   │   │   ├── tintlgnt.cnt
│   │   │   ├── tintlgnt.hlp
│   │   │   ├── tintlgs.imd
│   │   │   └── tintlgu.imd
│   │   ├── lctool/
│   │   │   ├── arrow.ico
│   │   │   ├── commver.rcv
│   │   │   ├── drag.cur
│   │   │   ├── lcfile.c
│   │   │   ├── lcfunc.c
│   │   │   ├── lcprint.c
│   │   │   ├── lctool.c
│   │   │   ├── lctool.def
│   │   │   ├── lctool.h
│   │   │   ├── lctool.ico
│   │   │   ├── lctool.mak
│   │   │   ├── lctool.rc
│   │   │   ├── lctool.rcv
│   │   │   ├── lctool.tok
│   │   │   ├── makefile
│   │   │   ├── movelst.c
│   │   │   ├── movelst.h
│   │   │   ├── rc.h
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── miniime/
│   │   │   ├── chinese.bmp
│   │   │   ├── ime.ico
│   │   │   ├── makefile
│   │   │   ├── miniime.c
│   │   │   ├── miniime.def
│   │   │   ├── miniime.rc
│   │   │   ├── miniime.rc1
│   │   │   ├── miniime.rcv
│   │   │   ├── miniime.tok
│   │   │   └── sources
│   │   ├── phon/
│   │   │   ├── chinese.bmp
│   │   │   ├── ime.ico
│   │   │   ├── makefile
│   │   │   ├── phon.def
│   │   │   ├── phon.rc
│   │   │   ├── phon.rcv
│   │   │   ├── phon.tok
│   │   │   └── sources
│   │   ├── quick/
│   │   │   ├── chinese.bmp
│   │   │   ├── ime.ico
│   │   │   ├── makefile
│   │   │   ├── quick.def
│   │   │   ├── quick.rc
│   │   │   ├── quick.rcv
│   │   │   ├── quick.tok
│   │   │   └── sources
│   │   ├── romanime/
│   │   │   ├── chinese.bmp
│   │   │   ├── ime.ico
│   │   │   ├── makefile
│   │   │   ├── romanime.def
│   │   │   ├── romanime.rc
│   │   │   ├── romanime.rcv
│   │   │   ├── romanime.tok
│   │   │   └── sources
│   │   ├── uimetool/
│   │   │   ├── chinese.bmp
│   │   │   ├── commver.rcv
│   │   │   ├── genchtlc.cmd
│   │   │   ├── ime.ico
│   │   │   ├── imeattr.h
│   │   │   ├── imerc.h
│   │   │   ├── makefile
│   │   │   ├── rc.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── uimetool.c
│   │   │   ├── uimetool.def
│   │   │   ├── uimetool.h
│   │   │   ├── uimetool.ico
│   │   │   ├── uimetool.rc
│   │   │   ├── uimetool.rcv
│   │   │   ├── uimetool.tok
│   │   │   ├── winmain.c
│   │   │   ├── wizard.h
│   │   │   ├── wizard1.bmp
│   │   │   ├── wizard2.bmp
│   │   │   └── wizard3.bmp
│   │   ├── unicdime/
│   │   │   ├── chinese.bmp
│   │   │   ├── ime.ico
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── unicdime.def
│   │   │   ├── unicdime.rc
│   │   │   ├── unicdime.rcv
│   │   │   └── unicdime.tok
│   │   ├── uniime/
│   │   │   ├── chinese.bmp
│   │   │   ├── ime.ico
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── uniime.def
│   │   │   ├── uniime.rc
│   │   │   ├── uniime.rcv
│   │   │   ├── uniime.tok
│   │   │   └── uniphrs.c
│   │   ├── winar30/
│   │   │   ├── chinese.bmp
│   │   │   ├── genchtlc.cmd
│   │   │   ├── ime.ico
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── winar30.def
│   │   │   ├── winar30.rc
│   │   │   ├── winar30.rcv
│   │   │   └── winar30.tok
│   │   ├── winime/
│   │   │   ├── chinese.bmp
│   │   │   ├── ime.ico
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── winime.def
│   │   │   ├── winime.rc
│   │   │   ├── winime.rcv
│   │   │   └── winime.tok
│   │   ├── candui.c
│   │   ├── chcand.c
│   │   ├── chinese.bmp
│   │   ├── chnormal.bmp
│   │   ├── chphrase.bmp
│   │   ├── chquick.bmp
│   │   ├── code.bmp
│   │   ├── commver.rcv
│   │   ├── compose.c
│   │   ├── compui.c
│   │   ├── config.c
│   │   ├── convlist.c
│   │   ├── data.c
│   │   ├── ddis.c
│   │   ├── dic.c
│   │   ├── dirs
│   │   ├── english.bmp
│   │   ├── eudc.bmp
│   │   ├── fullshp.bmp
│   │   ├── genchtlc.cmd
│   │   ├── halfshp.bmp
│   │   ├── hand.cur
│   │   ├── homeh.bmp
│   │   ├── ime.rc
│   │   ├── imeattr.h
│   │   ├── imedefs.h
│   │   ├── imerc.h
│   │   ├── immsec.c
│   │   ├── immsec.h
│   │   ├── init.c
│   │   ├── nhomeh.bmp
│   │   ├── none.bmp
│   │   ├── nosymbol.bmp
│   │   ├── notify.c
│   │   ├── npagednh.bmp
│   │   ├── npagednv.bmp
│   │   ├── npageuph.bmp
│   │   ├── npageupv.bmp
│   │   ├── nsoftkbd.bmp
│   │   ├── offcaret.c
│   │   ├── pagednh.bmp
│   │   ├── pagednv.bmp
│   │   ├── pageuph.bmp
│   │   ├── pageupv.bmp
│   │   ├── readme.txt
│   │   ├── regword.c
│   │   ├── search.c
│   │   ├── softkbd.bmp
│   │   ├── statusui.c
│   │   ├── symbol.bmp
│   │   ├── toascii.c
│   │   ├── ui.c
│   │   ├── uisubs.c
│   │   └── uniime.h
│   ├── ddk/
│   │   ├── chs/
│   │   │   ├── chsime.htm
│   │   │   └── sources
│   │   ├── cht/
│   │   │   ├── chajei/
│   │   │   │   └── sources
│   │   │   ├── eudc/
│   │   │   │   ├── imeeudc.c
│   │   │   │   ├── imeeudc.def
│   │   │   │   ├── imeeudc.h
│   │   │   │   ├── imeeudc.rc
│   │   │   │   ├── imeeudc.rcv
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── phon/
│   │   │   │   └── sources
│   │   │   ├── quick/
│   │   │   │   └── sources
│   │   │   ├── chtime.htm
│   │   │   ├── dirs
│   │   │   └── readme.txt
│   │   ├── docs/
│   │   │   ├── imeimes.doc
│   │   │   ├── imeimes2.doc
│   │   │   └── readme.txt
│   │   ├── inc/
│   │   │   └── indicml.h
│   │   ├── jpn/
│   │   │   ├── a/
│   │   │   │   ├── fakeime.def
│   │   │   │   ├── fakeime.dic
│   │   │   │   ├── fakeime.inf
│   │   │   │   ├── fakeime.rc
│   │   │   │   ├── fakeime.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── m/
│   │   │   │   ├── fakeimem.def
│   │   │   │   ├── fakeimem.dic
│   │   │   │   ├── fakeimem.inf
│   │   │   │   ├── fakeimem.rc
│   │   │   │   ├── fakeimem.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── u/
│   │   │   │   ├── fakeimeu.def
│   │   │   │   ├── fakeimeu.dic
│   │   │   │   ├── fakeimeu.inf
│   │   │   │   ├── fakeimeu.rc
│   │   │   │   ├── fakeimeu.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── check.bmp
│   │   │   ├── close.bmp
│   │   │   ├── cmncopy.inc
│   │   │   ├── cmnsrc.inc
│   │   │   ├── config.c
│   │   │   ├── data.c
│   │   │   ├── dic.c
│   │   │   ├── dic2.c
│   │   │   ├── dirs
│   │   │   ├── face.bmp
│   │   │   ├── fakeime.c
│   │   │   ├── fakeime.dlg
│   │   │   ├── fakeime.h
│   │   │   ├── fakeime.htm
│   │   │   ├── fakeime.ico
│   │   │   ├── fakeimem.ico
│   │   │   ├── fakeimeu.ico
│   │   │   ├── fdebug.c
│   │   │   ├── imm.c
│   │   │   ├── immsec.c
│   │   │   ├── immsec.h
│   │   │   ├── input.c
│   │   │   ├── penindic.ico
│   │   │   ├── process.c
│   │   │   ├── readme.txt
│   │   │   ├── regword.c
│   │   │   ├── resource.h
│   │   │   ├── status.bmp
│   │   │   ├── subs.c
│   │   │   ├── toascii.c
│   │   │   ├── ui.c
│   │   │   ├── uicand.c
│   │   │   ├── uicomp.c
│   │   │   ├── uiguide.c
│   │   │   ├── uistate.c
│   │   │   ├── uncheck.bmp
│   │   │   └── vksub.h
│   │   └── imesrc.htm
│   ├── fe/
│   │   ├── chimemig/
│   │   │   ├── i386/
│   │   │   │   └── sources
│   │   │   ├── chs.c
│   │   │   ├── chs.h
│   │   │   ├── cht.c
│   │   │   ├── cht.h
│   │   │   ├── common.c
│   │   │   ├── common.h
│   │   │   ├── imemig.c
│   │   │   ├── imemig.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── miginf.c
│   │   │   ├── miginf.h
│   │   │   ├── migrate.def
│   │   │   ├── pch.h
│   │   │   ├── poolmem.c
│   │   │   ├── poolmem.h
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── femgrate/
│   │   │   ├── chs/
│   │   │   │   ├── femgrate.inf
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cht/
│   │   │   │   ├── femgrate.inf
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── fe/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── jpn/
│   │   │   │   ├── femgrate.inf
│   │   │   │   ├── makefile
│   │   │   │   ├── mscreate.dir
│   │   │   │   └── sources
│   │   │   ├── kor/
│   │   │   │   ├── femgrate.inf
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── misc/
│   │   │   │   ├── makefile
│   │   │   │   ├── mscreate.dir
│   │   │   │   └── sources
│   │   │   ├── chs.c
│   │   │   ├── cht.c
│   │   │   ├── dirs
│   │   │   ├── femgrate.c
│   │   │   ├── femgrate.h
│   │   │   ├── jpn.c
│   │   │   ├── kor.c
│   │   │   ├── mscreate.dir
│   │   │   ├── placefil.txt
│   │   │   ├── res.rc
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   ├── utils.c
│   │   │   └── utils2.cpp
│   │   ├── infcat/
│   │   │   ├── cmd.cpp
│   │   │   ├── cmd.h
│   │   │   ├── filemap.cpp
│   │   │   ├── filemap.h
│   │   │   ├── infcat.cpp
│   │   │   ├── infcat.h
│   │   │   ├── infcat.rc
│   │   │   ├── makefile
│   │   │   ├── mycmd.cpp
│   │   │   ├── mycmd.h
│   │   │   ├── myinf.cpp
│   │   │   ├── myinf.h
│   │   │   ├── mymfile.cpp
│   │   │   ├── mymfile.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   └── dirs
│   ├── jpn/
│   │   ├── migrate/
│   │   │   ├── femgrate.c
│   │   │   ├── femgrate.inf
│   │   │   ├── makefile
│   │   │   ├── mscreate.dir
│   │   │   ├── placefil.txt
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   └── dirs
│   ├── kor/
│   │   ├── ime2k/
│   │   │   ├── cicerolib/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── catutil.h
│   │   │   │   │   ├── ccstock.h
│   │   │   │   │   ├── cleanup.h
│   │   │   │   │   ├── cmydc.h
│   │   │   │   │   ├── computil.h
│   │   │   │   │   ├── cuilib.h
│   │   │   │   │   ├── dap.h
│   │   │   │   │   ├── dbgid.h
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── dispattr.h
│   │   │   │   │   ├── editcb.h
│   │   │   │   │   ├── fnprbase.h
│   │   │   │   │   ├── globals.h
│   │   │   │   │   ├── helpers.h
│   │   │   │   │   ├── iconlib.h
│   │   │   │   │   ├── icrtfree.h
│   │   │   │   │   ├── immxutil.h
│   │   │   │   │   ├── insert.h
│   │   │   │   │   ├── kes.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.h
│   │   │   │   │   ├── mes.h
│   │   │   │   │   ├── mscandui.idl
│   │   │   │   │   ├── msctfp.idl
│   │   │   │   │   ├── nuibase.h
│   │   │   │   │   ├── osver.h
│   │   │   │   │   ├── proj.h
│   │   │   │   │   ├── proputil.h
│   │   │   │   │   ├── ptrary.h
│   │   │   │   │   ├── regimx.h
│   │   │   │   │   ├── regsvr.h
│   │   │   │   │   ├── sdo.h
│   │   │   │   │   ├── slbarid.h
│   │   │   │   │   ├── softkbd.h
│   │   │   │   │   ├── softkbd.idl
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── statsink.h
│   │   │   │   │   ├── strary.h
│   │   │   │   │   ├── tes.h
│   │   │   │   │   ├── timsink.h
│   │   │   │   │   ├── validate.h
│   │   │   │   │   └── xstring.h
│   │   │   │   ├── src/
│   │   │   │   │   ├── catutil.cpp
│   │   │   │   │   ├── cleanup.cpp
│   │   │   │   │   ├── computil.cpp
│   │   │   │   │   ├── dap.cpp
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── dispattr.cpp
│   │   │   │   │   ├── dllload.cpp
│   │   │   │   │   ├── fnprbase.cpp
│   │   │   │   │   ├── globals.cpp
│   │   │   │   │   ├── iconlib.cpp
│   │   │   │   │   ├── immxutil.cpp
│   │   │   │   │   ├── init.cpp
│   │   │   │   │   ├── insert.cpp
│   │   │   │   │   ├── isos.cpp
│   │   │   │   │   ├── kes.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   ├── mes.cpp
│   │   │   │   │   ├── private.h
│   │   │   │   │   ├── proputil.cpp
│   │   │   │   │   ├── ptrary.cpp
│   │   │   │   │   ├── regimx.cpp
│   │   │   │   │   ├── regsvr.cpp
│   │   │   │   │   ├── sdo.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── strary.cpp
│   │   │   │   │   └── timsink.cpp
│   │   │   │   └── dirs
│   │   │   ├── dicts/
│   │   │   │   ├── imelex/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── imelex.ico
│   │   │   │   │   │   ├── imelex.rc2
│   │   │   │   │   │   ├── imelexdoc.ico
│   │   │   │   │   │   └── toolbar.bmp
│   │   │   │   │   ├── hanja.txt
│   │   │   │   │   ├── hanjacount.txt
│   │   │   │   │   ├── hanjalex.cpp
│   │   │   │   │   ├── hanjalex.h
│   │   │   │   │   ├── ime export.xls
│   │   │   │   │   ├── ime_lex.xls
│   │   │   │   │   ├── imekr.lex
│   │   │   │   │   ├── imelex.aps
│   │   │   │   │   ├── imelex.cpp
│   │   │   │   │   ├── imelex.dsp
│   │   │   │   │   ├── imelex.h
│   │   │   │   │   ├── imelex.rc
│   │   │   │   │   ├── imelexdoc.cpp
│   │   │   │   │   ├── imelexdoc.h
│   │   │   │   │   ├── imelexview.cpp
│   │   │   │   │   ├── imelexview.h
│   │   │   │   │   ├── lexheader.h
│   │   │   │   │   ├── mainfrm.cpp
│   │   │   │   │   ├── mainfrm.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── symbol.txt
│   │   │   │   ├── hanja.lex
│   │   │   │   ├── imekr.lex
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── doc/
│   │   │   │   └── setup.doc
│   │   │   ├── embedded/
│   │   │   │   ├── _korean_handwriting_recognizer_component_description.htm
│   │   │   │   ├── _microsoft_korean_hanja_dictionary_component_description.htm
│   │   │   │   ├── _microsoft_korean_ime_core_component_description.htm
│   │   │   │   ├── _microsoft_korean_ime_handwriting_applet_component_description.htm
│   │   │   │   ├── handwriting_recognizer_(korean)_{04244317-d8c5-4a6c-97a6-c7ca06f889b1}.sld
│   │   │   │   ├── makefile
│   │   │   │   ├── microsoft_ime_core_(korean)_{8c712818-a842-4791-8737-c80addcb4adf}.sld
│   │   │   │   ├── microsoft_ime_handwriting_applet_(korean)_{de9ce1a9-6ede-47aa-a862-2d02f89c3d89}.sld
│   │   │   │   ├── microsoft_ime_hanja_dictionary_(korean)_{e1f91837-da56-4523-b072-32574ffbfd8b}.sld
│   │   │   │   └── sources
│   │   │   ├── fecommon/
│   │   │   │   ├── common/
│   │   │   │   │   ├── cfont.cpp
│   │   │   │   │   ├── cfont.h
│   │   │   │   │   ├── cutil.cpp
│   │   │   │   │   ├── cutil.h
│   │   │   │   │   ├── exgdiw.cpp
│   │   │   │   │   ├── exgdiw.h
│   │   │   │   │   ├── exres.cpp
│   │   │   │   │   ├── exres.h
│   │   │   │   │   ├── winapi.cpp
│   │   │   │   │   └── winapi.h
│   │   │   │   ├── imembx/
│   │   │   │   │   ├── api.cpp
│   │   │   │   │   ├── api.h
│   │   │   │   │   ├── applet.rc
│   │   │   │   │   ├── bkchar.bmp
│   │   │   │   │   ├── ccom.cpp
│   │   │   │   │   ├── ccom.h
│   │   │   │   │   ├── ce_cfont.cpp
│   │   │   │   │   ├── ce_cutil.cpp
│   │   │   │   │   ├── ce_exgdiw.cpp
│   │   │   │   │   ├── cexres.cpp
│   │   │   │   │   ├── cexres.h
│   │   │   │   │   ├── cfactory.cpp
│   │   │   │   │   ├── cfactory.h
│   │   │   │   │   ├── cfont.cpp
│   │   │   │   │   ├── cmnhdr.h
│   │   │   │   │   ├── const.h
│   │   │   │   │   ├── cutil.cpp
│   │   │   │   │   ├── dbg.cpp
│   │   │   │   │   ├── dbg.h
│   │   │   │   │   ├── dbgmgr.h
│   │   │   │   │   ├── ddbtn.ico
│   │   │   │   │   ├── exgdiw.cpp
│   │   │   │   │   ├── guids.h
│   │   │   │   │   ├── hanja.cpp
│   │   │   │   │   ├── hanja.h
│   │   │   │   │   ├── helpid.h
│   │   │   │   │   ├── hlpideng.h
│   │   │   │   │   ├── hlpideng.tbl
│   │   │   │   │   ├── hlpidjpn.h
│   │   │   │   │   ├── hlpidjpn.tbl
│   │   │   │   │   ├── hlpidkor.h
│   │   │   │   │   ├── hlpidkor.tbl
│   │   │   │   │   ├── hlpidsc.h
│   │   │   │   │   ├── hlpidsc.tbl
│   │   │   │   │   ├── hwxapp.cpp
│   │   │   │   │   ├── hwxapp.h
│   │   │   │   │   ├── hwxcac.cpp
│   │   │   │   │   ├── hwxfe.cpp
│   │   │   │   │   ├── hwxfe.h
│   │   │   │   │   ├── hwxink.cpp
│   │   │   │   │   ├── hwxmb.cpp
│   │   │   │   │   ├── hwxobj.cpp
│   │   │   │   │   ├── hwxobj.h
│   │   │   │   │   ├── hwxpad.ico
│   │   │   │   │   ├── hwxpadko.ico
│   │   │   │   │   ├── hwxpadsc.ico
│   │   │   │   │   ├── hwxstr.cpp
│   │   │   │   │   ├── hwxthd.cpp
│   │   │   │   │   ├── immsec.cpp
│   │   │   │   │   ├── immsec.h
│   │   │   │   │   ├── instr.h
│   │   │   │   │   ├── lexheader.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── main.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── memmgr.h
│   │   │   │   │   ├── multibox.def
│   │   │   │   │   ├── multibox.dsp
│   │   │   │   │   ├── multibox.mak
│   │   │   │   │   ├── recog.h
│   │   │   │   │   ├── registry.cpp
│   │   │   │   │   ├── registry.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── wndproc.cpp
│   │   │   │   ├── imeskdic/
│   │   │   │   │   └── imeskdic.h
│   │   │   │   ├── include/
│   │   │   │   │   ├── cpadsvrc.cpp
│   │   │   │   │   ├── cpadsvrc.h
│   │   │   │   │   ├── iimecb.h
│   │   │   │   │   ├── imeconpt.h
│   │   │   │   │   ├── imepad.h
│   │   │   │   │   ├── imepad_.h
│   │   │   │   │   ├── imepadsv.dsp
│   │   │   │   │   ├── imepadsv.idl
│   │   │   │   │   ├── imepadsv.mak
│   │   │   │   │   ├── ipoint1.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── lib/
│   │   │   │   │   ├── ddbtn/
│   │   │   │   │   │   ├── ccom.h
│   │   │   │   │   │   ├── cddbitem.cpp
│   │   │   │   │   │   ├── cddbitem.h
│   │   │   │   │   │   ├── cddbtn.cpp
│   │   │   │   │   │   ├── cddbtn.h
│   │   │   │   │   │   ├── cddbtnp.cpp
│   │   │   │   │   │   ├── dbg.cpp
│   │   │   │   │   │   ├── dbg.h
│   │   │   │   │   │   ├── ddbtn.cpp
│   │   │   │   │   │   ├── ddbtn.dsp
│   │   │   │   │   │   ├── ddbtn.h
│   │   │   │   │   │   ├── ddbtn.mak
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.ce
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sources.ce
│   │   │   │   │   │   ├── test1.ico
│   │   │   │   │   │   ├── test2.ico
│   │   │   │   │   │   ├── testmain.cpp
│   │   │   │   │   │   ├── testmain.dsp
│   │   │   │   │   │   ├── testmain.mak
│   │   │   │   │   │   └── testmain.rc
│   │   │   │   │   ├── exbtn/
│   │   │   │   │   │   ├── ccom.h
│   │   │   │   │   │   ├── cexbtn.cpp
│   │   │   │   │   │   ├── cexbtn.h
│   │   │   │   │   │   ├── dbg.cpp
│   │   │   │   │   │   ├── dbg.h
│   │   │   │   │   │   ├── exbtn.cpp
│   │   │   │   │   │   ├── exbtn.dsp
│   │   │   │   │   │   ├── exbtn.h
│   │   │   │   │   │   ├── exbtn.mak
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.ce
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sources.ce
│   │   │   │   │   │   ├── test0.ico
│   │   │   │   │   │   ├── test1.ico
│   │   │   │   │   │   ├── testmain.cpp
│   │   │   │   │   │   ├── testmain.dsp
│   │   │   │   │   │   ├── testmain.mak
│   │   │   │   │   │   └── testmain.rc
│   │   │   │   │   ├── plv/
│   │   │   │   │   │   ├── plvtest/
│   │   │   │   │   │   │   ├── bitmap1.bmp
│   │   │   │   │   │   │   ├── dispatch.cpp
│   │   │   │   │   │   │   ├── dispatch.h
│   │   │   │   │   │   │   ├── plvtest.dsp
│   │   │   │   │   │   │   ├── plvtest.mak
│   │   │   │   │   │   │   ├── plvtest.rc
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── testlist.cpp
│   │   │   │   │   │   │   ├── testlist.h
│   │   │   │   │   │   │   └── testmain.cpp
│   │   │   │   │   │   ├── accplv.cpp
│   │   │   │   │   │   ├── accplv.h
│   │   │   │   │   │   ├── dbg.cpp
│   │   │   │   │   │   ├── dbg.h
│   │   │   │   │   │   ├── dispatch.cpp
│   │   │   │   │   │   ├── dispatch.h
│   │   │   │   │   │   ├── iconview.cpp
│   │   │   │   │   │   ├── iconview.h
│   │   │   │   │   │   ├── ivmisc.cpp
│   │   │   │   │   │   ├── ivmisc.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.ce
│   │   │   │   │   │   ├── plv.cpp
│   │   │   │   │   │   ├── plv.dsp
│   │   │   │   │   │   ├── plv.h
│   │   │   │   │   │   ├── plv.mak
│   │   │   │   │   │   ├── plv_.h
│   │   │   │   │   │   ├── plvproc.cpp
│   │   │   │   │   │   ├── plvproc.h
│   │   │   │   │   │   ├── plvproc_.h
│   │   │   │   │   │   ├── repview.cpp
│   │   │   │   │   │   ├── repview.h
│   │   │   │   │   │   ├── rvmisc.cpp
│   │   │   │   │   │   ├── rvmisc.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sources.ce
│   │   │   │   │   │   ├── strutil.cpp
│   │   │   │   │   │   └── strutil.h
│   │   │   │   │   ├── ptt/
│   │   │   │   │   │   ├── cdwtt.cpp
│   │   │   │   │   │   ├── cdwtt.h
│   │   │   │   │   │   ├── dbg.cpp
│   │   │   │   │   │   ├── dbg.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.ce
│   │   │   │   │   │   ├── ptt.cpp
│   │   │   │   │   │   ├── ptt.dsp
│   │   │   │   │   │   ├── ptt.h
│   │   │   │   │   │   ├── ptt.mak
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── padrs/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── appkey.ico
│   │   │   │   │   │   ├── imepad.ico
│   │   │   │   │   │   ├── install.ico
│   │   │   │   │   │   └── window.ico
│   │   │   │   │   ├── cmddef.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── padhelp.h
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── resmain.cpp
│   │   │   │   │   ├── resmain.def
│   │   │   │   │   ├── resmain.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── srcimm/
│   │   │   │   │   ├── cpadcb.cpp
│   │   │   │   │   ├── cpadcb.h
│   │   │   │   │   ├── cpaddbg.cpp
│   │   │   │   │   ├── cpaddbg.h
│   │   │   │   │   ├── cpadsvr.cpp
│   │   │   │   │   ├── cpadsvr.h
│   │   │   │   │   ├── cpadsvrs.cpp
│   │   │   │   │   ├── cpadsvrs.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── srcuim/
│   │   │   │   │   ├── cpadcbu.cpp
│   │   │   │   │   ├── cpadcbu.h
│   │   │   │   │   ├── cpaddbg.cpp
│   │   │   │   │   ├── cpaddbg.h
│   │   │   │   │   ├── cpadsvu.cpp
│   │   │   │   │   ├── cpadsvu.h
│   │   │   │   │   ├── cpadsvus.cpp
│   │   │   │   │   ├── cpadsvus.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── hanjadic/
│   │   │   │   ├── busuinfo.rgs
│   │   │   │   ├── dlldata.c
│   │   │   │   ├── enum.cpp
│   │   │   │   ├── enum.h
│   │   │   │   ├── hanja.h
│   │   │   │   ├── hanjainfo.rgs
│   │   │   │   ├── hjdict.cpp
│   │   │   │   ├── hjdict.def
│   │   │   │   ├── hjdict.dsp
│   │   │   │   ├── hjdict.dsw
│   │   │   │   ├── hjdict.idl
│   │   │   │   ├── hjdict.rc
│   │   │   │   ├── hjdict.rgs
│   │   │   │   ├── hjdictps.def
│   │   │   │   ├── ibusuinfo.cpp
│   │   │   │   ├── ibusuinfo.h
│   │   │   │   ├── ihanjainfo.cpp
│   │   │   │   ├── ihanjainfo.h
│   │   │   │   ├── ihjdict.cpp
│   │   │   │   ├── ihjdict.h
│   │   │   │   ├── lex.cpp
│   │   │   │   ├── lex.h
│   │   │   │   ├── lookup.cpp
│   │   │   │   ├── lookup.h
│   │   │   │   ├── makefile
│   │   │   │   ├── memmgr.cpp
│   │   │   │   ├── memmgr.h
│   │   │   │   ├── private.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── trie.cpp
│   │   │   │   └── trie.h
│   │   │   ├── help/
│   │   │   │   ├── imkr61.chm
│   │   │   │   ├── imkr61.hlp
│   │   │   │   ├── imkren61.chm
│   │   │   │   ├── imkren61.hlp
│   │   │   │   ├── impdko61.chm
│   │   │   │   ├── korpaden.chm
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── hwx/
│   │   │   │   ├── i386/
│   │   │   │   │   └── hwxkor.dll
│   │   │   │   ├── ia64/
│   │   │   │   │   └── hwxkor.dll
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── imkrinst/
│   │   │   │   ├── debug.c
│   │   │   │   ├── imkrinst.cpp
│   │   │   │   ├── imkrinst.h
│   │   │   │   ├── imkrinst.ini
│   │   │   │   ├── imkrinst.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── private.h
│   │   │   │   ├── regtip.cpp
│   │   │   │   ├── regtip.h
│   │   │   │   └── sources
│   │   │   ├── imm32/
│   │   │   │   ├── res/
│   │   │   │   │   ├── candarr1.bmp
│   │   │   │   │   ├── candarr2.bmp
│   │   │   │   │   ├── candnum.bmp
│   │   │   │   │   ├── candwin.bmp
│   │   │   │   │   ├── cmode_al.ico
│   │   │   │   │   ├── cmode_alw.ico
│   │   │   │   │   ├── cmode_ba.ico
│   │   │   │   │   ├── cmode_baw.ico
│   │   │   │   │   ├── cmode_ha.ico
│   │   │   │   │   ├── cmode_haw.ico
│   │   │   │   │   ├── cmode_hj.ico
│   │   │   │   │   ├── cmode_hjw.ico
│   │   │   │   │   ├── cmode_ju.ico
│   │   │   │   │   ├── cmode_juw.ico
│   │   │   │   │   ├── compwin.bmp
│   │   │   │   │   ├── hand.cur
│   │   │   │   │   ├── imedisab.ico
│   │   │   │   │   ├── imee_f.ico
│   │   │   │   │   ├── imee_h.ico
│   │   │   │   │   ├── imeh_f.ico
│   │   │   │   │   ├── imeh_h.ico
│   │   │   │   │   ├── imepad.ico
│   │   │   │   │   ├── korbay.ico
│   │   │   │   │   ├── stat_ban.bmp
│   │   │   │   │   ├── stat_han.bmp
│   │   │   │   │   ├── stat_jun.bmp
│   │   │   │   │   ├── statban.bmp
│   │   │   │   │   ├── statchioff.bmp
│   │   │   │   │   ├── statchion.bmp
│   │   │   │   │   ├── stateng.bmp
│   │   │   │   │   ├── statengon.bmp
│   │   │   │   │   ├── statengondown.bmp
│   │   │   │   │   ├── stathan.bmp
│   │   │   │   │   ├── stathwxondown.bmp
│   │   │   │   │   ├── stathwxpad.bmp
│   │   │   │   │   └── statjun.bmp
│   │   │   │   ├── apientry.cpp
│   │   │   │   ├── apientry.h
│   │   │   │   ├── candui.cpp
│   │   │   │   ├── cicbtn.cpp
│   │   │   │   ├── cicbtn.h
│   │   │   │   ├── cicero.cpp
│   │   │   │   ├── cicero.h
│   │   │   │   ├── cimecb.cpp
│   │   │   │   ├── cimecb.h
│   │   │   │   ├── cmode.cpp
│   │   │   │   ├── cmode.h
│   │   │   │   ├── compui.cpp
│   │   │   │   ├── config.cpp
│   │   │   │   ├── config.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── dllmain.h
│   │   │   │   ├── escape.cpp
│   │   │   │   ├── escape.h
│   │   │   │   ├── fmode.cpp
│   │   │   │   ├── fmode.h
│   │   │   │   ├── gdata.cpp
│   │   │   │   ├── gdata.h
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── hanja.cpp
│   │   │   │   ├── hanja.h
│   │   │   │   ├── hauto.cpp
│   │   │   │   ├── hauto.h
│   │   │   │   ├── hjmode.cpp
│   │   │   │   ├── hjmode.h
│   │   │   │   ├── imc.cpp
│   │   │   │   ├── imc.h
│   │   │   │   ├── imcsub.cpp
│   │   │   │   ├── imcsub.h
│   │   │   │   ├── imedefs.h
│   │   │   │   ├── imekor.def
│   │   │   │   ├── imekor.dsp
│   │   │   │   ├── imekor.mak
│   │   │   │   ├── imekor.rc
│   │   │   │   ├── imemisc.cpp
│   │   │   │   ├── imemisc.h
│   │   │   │   ├── immsec.cpp
│   │   │   │   ├── immsec.h
│   │   │   │   ├── immsys.cpp
│   │   │   │   ├── immsys.h
│   │   │   │   ├── indicml.h
│   │   │   │   ├── inlines.h
│   │   │   │   ├── ipoint.cpp
│   │   │   │   ├── ipoint.h
│   │   │   │   ├── lexheader.h
│   │   │   │   ├── make.bat
│   │   │   │   ├── makefile
│   │   │   │   ├── names.h
│   │   │   │   ├── pad.cpp
│   │   │   │   ├── pad.h
│   │   │   │   ├── pmode.cpp
│   │   │   │   ├── pmode.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── propmode.cpp
│   │   │   │   ├── propmode.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── statusui.cpp
│   │   │   │   ├── syshelp.cpp
│   │   │   │   ├── syshelp.h
│   │   │   │   ├── toolbar.cpp
│   │   │   │   ├── toolbar.h
│   │   │   │   ├── ui.cpp
│   │   │   │   ├── ui.h
│   │   │   │   ├── uisubs.cpp
│   │   │   │   ├── winex.cpp
│   │   │   │   └── winex.h
│   │   │   ├── inc/
│   │   │   │   └── common.h
│   │   │   ├── ntmigexe/
│   │   │   │   ├── hklhelp.cpp
│   │   │   │   ├── hklhelp.h
│   │   │   │   ├── imkrmig.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── private.h
│   │   │   │   ├── sources
│   │   │   │   └── winmain.cpp
│   │   │   ├── setup/
│   │   │   │   ├── custdllm/
│   │   │   │   │   ├── custdll.def
│   │   │   │   │   ├── dllmain.cpp
│   │   │   │   │   ├── hklhelp.cpp
│   │   │   │   │   ├── hklhelp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── private.h
│   │   │   │   │   └── sources
│   │   │   │   ├── frametbl/
│   │   │   │   │   ├── binary/
│   │   │   │   │   │   ├── blackbar.ibd
│   │   │   │   │   │   ├── corner.ibd
│   │   │   │   │   │   ├── cornergraphic.ibd
│   │   │   │   │   │   ├── greybar.ibd
│   │   │   │   │   │   ├── new.ibd
│   │   │   │   │   │   ├── up.ibd
│   │   │   │   │   │   └── whitebar.ibd
│   │   │   │   │   ├── _sinfo.tpl
│   │   │   │   │   ├── _validat.idt
│   │   │   │   │   ├── acttext.idt
│   │   │   │   │   ├── admexsq.idt
│   │   │   │   │   ├── admuisq.idt
│   │   │   │   │   ├── advexsq.idt
│   │   │   │   │   ├── advuisq.idt
│   │   │   │   │   ├── appsrch.idt
│   │   │   │   │   ├── billbd.idt
│   │   │   │   │   ├── binary.idt
│   │   │   │   │   ├── componen.idt
│   │   │   │   │   ├── control.idt
│   │   │   │   │   ├── crefold.idt
│   │   │   │   │   ├── cstmact.idt
│   │   │   │   │   ├── ctrlcond.idt
│   │   │   │   │   ├── ctrlevnt.idt
│   │   │   │   │   ├── dialog.idt
│   │   │   │   │   ├── dir.idt
│   │   │   │   │   ├── drlocate.idt
│   │   │   │   │   ├── error.idt
│   │   │   │   │   ├── eventmap.idt
│   │   │   │   │   ├── extensio.idt
│   │   │   │   │   ├── featcomp.idt
│   │   │   │   │   ├── feature.idt
│   │   │   │   │   ├── file.idt
│   │   │   │   │   ├── icon.idt
│   │   │   │   │   ├── inifile.idt
│   │   │   │   │   ├── instexsq.idt
│   │   │   │   │   ├── instuisq.idt
│   │   │   │   │   ├── listbox.idt
│   │   │   │   │   ├── lnchcond.idt
│   │   │   │   │   ├── lockperm.idt
│   │   │   │   │   ├── media.idt
│   │   │   │   │   ├── modcomp.idt
│   │   │   │   │   ├── moddep.idt
│   │   │   │   │   ├── modsig.idt
│   │   │   │   │   ├── movefile.idt
│   │   │   │   │   ├── property.tpl
│   │   │   │   │   ├── pubcompo.idt
│   │   │   │   │   ├── radiobtn.idt
│   │   │   │   │   ├── registry.idt
│   │   │   │   │   ├── removere.idt
│   │   │   │   │   ├── remvfile.idt
│   │   │   │   │   ├── selfreg.idt
│   │   │   │   │   ├── shortcut.idt
│   │   │   │   │   ├── signatur.idt
│   │   │   │   │   ├── textstyl.idt
│   │   │   │   │   ├── typelib.idt
│   │   │   │   │   └── uitext.idt
│   │   │   │   ├── migexe/
│   │   │   │   │   ├── hklhelp.cpp
│   │   │   │   │   ├── hklhelp.h
│   │   │   │   │   ├── imkrmig.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── private.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── winmain.cpp
│   │   │   │   ├── mmodtbl/
│   │   │   │   │   ├── _sinfo.idt
│   │   │   │   │   ├── _validat.idt
│   │   │   │   │   ├── advtexec.idt
│   │   │   │   │   ├── binary.idt
│   │   │   │   │   ├── class.tpl
│   │   │   │   │   ├── componen.idt
│   │   │   │   │   ├── custact.idt
│   │   │   │   │   ├── directory.idt
│   │   │   │   │   ├── featcomp.idt
│   │   │   │   │   ├── file.tpl
│   │   │   │   │   ├── imekor.ddf
│   │   │   │   │   ├── imekord.ddf
│   │   │   │   │   ├── instexsq.idt
│   │   │   │   │   ├── lockperm.idt
│   │   │   │   │   ├── mdadvex.idt
│   │   │   │   │   ├── mdinstex.idt
│   │   │   │   │   ├── mkclstbl.pl
│   │   │   │   │   ├── mkfltbl.pl
│   │   │   │   │   ├── mkmodsig.pl
│   │   │   │   │   ├── mkpidtbl.pl
│   │   │   │   │   ├── mkregtbl.pl
│   │   │   │   │   ├── modcomp.idt
│   │   │   │   │   ├── modsig.tpl
│   │   │   │   │   ├── modulede.idt
│   │   │   │   │   ├── progid.tpl
│   │   │   │   │   ├── property.idt
│   │   │   │   │   ├── registry.tpl
│   │   │   │   │   └── removefi.idt
│   │   │   │   ├── redist/
│   │   │   │   │   ├── hpgrecin.msm
│   │   │   │   │   ├── imcommon.msm
│   │   │   │   │   ├── instmsia.exe
│   │   │   │   │   └── instmsiw.exe
│   │   │   │   ├── clean.bat
│   │   │   │   ├── clsid.h
│   │   │   │   ├── copysetup.cmd
│   │   │   │   ├── dirs
│   │   │   │   ├── fullbuild.bat
│   │   │   │   ├── incbuild.bat
│   │   │   │   ├── merge.bat
│   │   │   │   ├── mkfiltbl.bat
│   │   │   │   ├── mkprptb2.pl
│   │   │   │   ├── mkprptbl.pl
│   │   │   │   ├── mkregtbl.pl
│   │   │   │   ├── mksinfo.pl
│   │   │   │   ├── mksinfo2.pl
│   │   │   │   ├── orca.exe
│   │   │   │   ├── readme.txt
│   │   │   │   └── setup.mak
│   │   │   ├── tip/
│   │   │   │   ├── res/
│   │   │   │   │   ├── cmode_al.ico
│   │   │   │   │   ├── cmode_alw.ico
│   │   │   │   │   ├── cmode_ba.ico
│   │   │   │   │   ├── cmode_baw.ico
│   │   │   │   │   ├── cmode_ha.ico
│   │   │   │   │   ├── cmode_haw.ico
│   │   │   │   │   ├── cmode_hj.ico
│   │   │   │   │   ├── cmode_hjw.ico
│   │   │   │   │   ├── cmode_ju.ico
│   │   │   │   │   ├── cmode_juw.ico
│   │   │   │   │   ├── icon_pad.ico
│   │   │   │   │   ├── imeclose.ico
│   │   │   │   │   ├── imeopen.ico
│   │   │   │   │   ├── korbay.ico
│   │   │   │   │   └── skbdstd.ico
│   │   │   │   ├── skbddata/
│   │   │   │   │   ├── kor2beol.skd
│   │   │   │   │   ├── kor2beol.xml
│   │   │   │   │   ├── kor3beol390.skd
│   │   │   │   │   ├── kor3beol390.xml
│   │   │   │   │   ├── kor3beolfinal.skd
│   │   │   │   │   ├── kor3beolfinal.xml
│   │   │   │   │   └── xml2skd.exe
│   │   │   │   ├── activate.cpp
│   │   │   │   ├── callbacks.cpp
│   │   │   │   ├── candkey.cpp
│   │   │   │   ├── candkey.h
│   │   │   │   ├── candlstx.cpp
│   │   │   │   ├── candlstx.h
│   │   │   │   ├── canduies.cpp
│   │   │   │   ├── canduies.h
│   │   │   │   ├── cicbtn.cpp
│   │   │   │   ├── cicbtn.h
│   │   │   │   ├── cmode.cpp
│   │   │   │   ├── cmode.h
│   │   │   │   ├── config.cpp
│   │   │   │   ├── config.h
│   │   │   │   ├── crtfree.cpp
│   │   │   │   ├── crtfree.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── editssn.cpp
│   │   │   │   ├── editssn.h
│   │   │   │   ├── fmode.cpp
│   │   │   │   ├── fmode.h
│   │   │   │   ├── fnconfig.cpp
│   │   │   │   ├── fnconfig.h
│   │   │   │   ├── fnrecon.cpp
│   │   │   │   ├── fnrecon.h
│   │   │   │   ├── focus.cpp
│   │   │   │   ├── funcprv.cpp
│   │   │   │   ├── funcprv.h
│   │   │   │   ├── gdata.cpp
│   │   │   │   ├── gdata.h
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── hanja.cpp
│   │   │   │   ├── hanja.h
│   │   │   │   ├── hauto.cpp
│   │   │   │   ├── hauto.h
│   │   │   │   ├── hjmode.cpp
│   │   │   │   ├── hjmode.h
│   │   │   │   ├── ic.cpp
│   │   │   │   ├── icpriv.cpp
│   │   │   │   ├── icpriv.h
│   │   │   │   ├── immsec.cpp
│   │   │   │   ├── immsec.h
│   │   │   │   ├── init.cpp
│   │   │   │   ├── init.h
│   │   │   │   ├── ipointcic.cpp
│   │   │   │   ├── ipointcic.h
│   │   │   │   ├── kimxatl.h
│   │   │   │   ├── korimx.cpp
│   │   │   │   ├── korimx.def
│   │   │   │   ├── korimx.h
│   │   │   │   ├── korimx.rc
│   │   │   │   ├── korimx.rcv
│   │   │   │   ├── lexheader.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── modebias.cpp
│   │   │   │   ├── mouse.cpp
│   │   │   │   ├── pad.cpp
│   │   │   │   ├── pad.h
│   │   │   │   ├── padcb.cpp
│   │   │   │   ├── padcb.h
│   │   │   │   ├── private.h
│   │   │   │   ├── range.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── skbdkor.cpp
│   │   │   │   ├── skbdkor.h
│   │   │   │   ├── skbdmode.cpp
│   │   │   │   ├── skbdmode.h
│   │   │   │   ├── softkbdes.cpp
│   │   │   │   ├── softkbdes.h
│   │   │   │   ├── sources
│   │   │   │   ├── textsink.cpp
│   │   │   │   ├── textsink.h
│   │   │   │   ├── tipcand.cpp
│   │   │   │   ├── toolbar.cpp
│   │   │   │   ├── toolbar.h
│   │   │   │   ├── ucutil.cpp
│   │   │   │   ├── ucutil.h
│   │   │   │   ├── userex.cpp
│   │   │   │   └── userex.h
│   │   │   ├── version/
│   │   │   │   ├── verres.h
│   │   │   │   └── verres.rc
│   │   │   ├── common.inc
│   │   │   └── dirs
│   │   ├── johab/
│   │   │   ├── depend.mk
│   │   │   ├── johab.def
│   │   │   ├── johab.ico
│   │   │   ├── johab.mk
│   │   │   ├── johab.rc
│   │   │   ├── johab.rcv
│   │   │   └── makefile
│   │   ├── res/
│   │   │   ├── ban1.bmp
│   │   │   ├── ban2.bmp
│   │   │   ├── cand.bmp
│   │   │   ├── candarr1.bmp
│   │   │   ├── candarr2.bmp
│   │   │   ├── candnum.bmp
│   │   │   ├── chi1.bmp
│   │   │   ├── chi2.bmp
│   │   │   ├── client.bmp
│   │   │   ├── comp.bmp
│   │   │   ├── eng1.bmp
│   │   │   ├── eng2.bmp
│   │   │   ├── han1.bmp
│   │   │   ├── han2.bmp
│   │   │   ├── hand.cur
│   │   │   ├── jun1.bmp
│   │   │   └── jun2.bmp
│   │   ├── uhc/
│   │   │   ├── makefile
│   │   │   ├── msime95k.def
│   │   │   ├── msime95k.ico
│   │   │   ├── msime95k.rc
│   │   │   ├── msime95k.rcv
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── uniime/
│   │   │   ├── i386/
│   │   │   │   └── msuni95k.ime
│   │   │   ├── x86/
│   │   │   │   ├── msuni95k.ime
│   │   │   │   └── msuni95k.inf
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── wansung/
│   │   │   ├── depend.mk
│   │   │   ├── makefile
│   │   │   ├── wansung.def
│   │   │   ├── wansung.ico
│   │   │   ├── wansung.mk
│   │   │   ├── wansung.rc
│   │   │   └── wansung.rcv
│   │   ├── dirs
│   │   ├── escape.c
│   │   ├── hangeul.h
│   │   ├── hatmt.c
│   │   ├── hatmt.h
│   │   ├── hkeytbl.c
│   │   ├── imeui.c
│   │   └── main.c
│   ├── tools/
│   │   ├── array/
│   │   │   ├── convert/
│   │   │   │   ├── arcvt.c
│   │   │   │   ├── arcvt.def
│   │   │   │   ├── arcvt.dsp
│   │   │   │   ├── arcvt.dsw
│   │   │   │   ├── arcvt.exe
│   │   │   │   ├── arcvt.mak
│   │   │   │   ├── arcvt.ncb
│   │   │   │   ├── arcvt.opt
│   │   │   │   ├── arcvt.plg
│   │   │   │   ├── arcvt.rc
│   │   │   │   ├── arcvt.txt
│   │   │   │   ├── cvthigh.c
│   │   │   │   ├── cvtphr.c
│   │   │   │   ├── cvtword.c
│   │   │   │   ├── function.c
│   │   │   │   ├── function.h
│   │   │   │   └── resource.h
│   │   │   └── tbl/
│   │   │       ├── ar25000.nt
│   │   │       ├── arhw-nt.nt
│   │   │       ├── arntall.nt
│   │   │       ├── arphr.tbl
│   │   │       ├── arptr.tbl
│   │   │       ├── array30.tab
│   │   │       ├── arrayhw.tab
│   │   │       ├── check.txt
│   │   │       └── cvtform.txt
│   │   ├── chajei/
│   │   │   ├── chajeisrc/
│   │   │   │   ├── chajeisrc.c
│   │   │   │   ├── chajeisrc.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── convert/
│   │   │   │   ├── convert.c
│   │   │   │   ├── convert.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── genctbl/
│   │   │   │   ├── genctbl.c
│   │   │   │   ├── genctbl.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── genncsrc/
│   │   │   │   ├── genncsrc.c
│   │   │   │   ├── genncsrc.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── sortctbl/
│   │   │   │   ├── makefile
│   │   │   │   ├── sorttbl.c
│   │   │   │   ├── sorttbl.org
│   │   │   │   ├── sorttbl.rc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── genchaje.cmd
│   │   ├── data/
│   │   │   ├── chajei/
│   │   │   │   ├── a15.org
│   │   │   │   ├── a15.tbl
│   │   │   │   ├── a234.org
│   │   │   │   ├── a234.tbl
│   │   │   │   ├── acode.org
│   │   │   │   ├── acode.tbl
│   │   │   │   ├── chajei.big5
│   │   │   │   ├── chajei.gb
│   │   │   │   ├── chajei.uni
│   │   │   │   └── chajeigb.txt
│   │   │   ├── dayi/
│   │   │   │   ├── dayi.big5
│   │   │   │   ├── dayi.gb
│   │   │   │   ├── dayi.uni
│   │   │   │   ├── dayibig5.uni
│   │   │   │   ├── dayigb.txt
│   │   │   │   ├── dayigb.uni
│   │   │   │   ├── dayiphr.tbl
│   │   │   │   ├── dayiptr.tbl
│   │   │   │   ├── msdayi.org
│   │   │   │   └── msdayi.tbl
│   │   │   └── phon/
│   │   │       ├── phon.big5
│   │   │       ├── phon.gb
│   │   │       ├── phon.org
│   │   │       ├── phon.tbl
│   │   │       ├── phon.uni
│   │   │       ├── phoncode.org
│   │   │       ├── phoncode.tbl
│   │   │       ├── phongb.txt
│   │   │       ├── phonptr.org
│   │   │       └── phonptr.tbl
│   │   ├── dayi/
│   │   │   ├── convdayi/
│   │   │   │   ├── convdayi.c
│   │   │   │   ├── convdayi.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dayisrc/
│   │   │   │   ├── convdayi.c
│   │   │   │   ├── convdayi.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── gendtbl/
│   │   │   │   ├── gendtbl.c
│   │   │   │   ├── gendtbl.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── genndsrc/
│   │   │   │   ├── genndsrc.c
│   │   │   │   ├── genndsrc.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── sortdtbl/
│   │   │   │   ├── makefile
│   │   │   │   ├── sortdtbl.c
│   │   │   │   ├── sortdtbl.rc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── gendayi.cmd
│   │   ├── phon/
│   │   │   ├── convold/
│   │   │   │   ├── convold.c
│   │   │   │   ├── convold.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── convphon/
│   │   │   │   ├── convphon.c
│   │   │   │   ├── convphon.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── gennpsrc/
│   │   │   │   ├── gennpsrc.c
│   │   │   │   ├── gennpsrc.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── genptbl/
│   │   │   │   ├── genptbl.c
│   │   │   │   ├── genptbl.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── phonsrc/
│   │   │   │   ├── makefile
│   │   │   │   ├── phonsrc.c
│   │   │   │   ├── phonsrc.rc
│   │   │   │   └── sources
│   │   │   ├── sortptbl/
│   │   │   │   ├── makefile
│   │   │   │   ├── sortptbl.c
│   │   │   │   ├── sortptbl.rc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── genphon.cmd
│   │   ├── winhk/
│   │   │   ├── convhk.c
│   │   │   ├── convhk.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   ├── usa/
│   │   ├── commver.rcv
│   │   ├── compose.c
│   │   ├── compui.c
│   │   ├── config.c
│   │   ├── convlist.c
│   │   ├── data.c
│   │   ├── ddis.c
│   │   ├── dic.c
│   │   ├── ime.ico
│   │   ├── ime.rc
│   │   ├── imeattr.h
│   │   ├── imedefs.h
│   │   ├── imerc.h
│   │   ├── init.c
│   │   ├── makefile
│   │   ├── notify.c
│   │   ├── regword.c
│   │   ├── sources
│   │   ├── toascii.c
│   │   ├── ui.c
│   │   ├── uisubs.c
│   │   ├── unicdime.rc
│   │   ├── unicdime.rcv
│   │   └── unicode.def
│   └── dirs
├── netdde/
│   ├── embedded/
│   │   ├── makefile
│   │   ├── netdde.sld
│   │   └── sources
│   ├── incs/
│   │   ├── api1632.h
│   │   ├── cks32.h
│   │   ├── cmdlnpth.h
│   │   ├── crc.h
│   │   ├── critsec.h
│   │   ├── csv.h
│   │   ├── dbgdde.h
│   │   ├── ddeapi.h
│   │   ├── ddecall.h
│   │   ├── ddepkt.h
│   │   ├── ddepkts.h
│   │   ├── dder.h
│   │   ├── debug.h
│   │   ├── fixfont.h
│   │   ├── getglobl.h
│   │   ├── getintg.h
│   │   ├── getradio.h
│   │   ├── hardware.h
│   │   ├── hexdump.h
│   │   ├── hmemcpy.h
│   │   ├── host.h
│   │   ├── internal.h
│   │   ├── ipc.h
│   │   ├── lmem.h
│   │   ├── lmemclr.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── nddeapip.h
│   │   ├── nddeapis.h
│   │   ├── nddelog.h
│   │   ├── nddemsg.c
│   │   ├── nddemsg.mc
│   │   ├── nddesec.h
│   │   ├── netbasic.h
│   │   ├── netddesh.h
│   │   ├── netintf.h
│   │   ├── netpkt.h
│   │   ├── nscommn.h
│   │   ├── pktz.h
│   │   ├── proflspt.h
│   │   ├── rerr.h
│   │   ├── router.h
│   │   ├── scrnupdt.h
│   │   ├── secdlg.h
│   │   ├── secinfo.h
│   │   ├── seckey.h
│   │   ├── sectype.h
│   │   ├── security.h
│   │   ├── shrtrust.h
│   │   ├── sources
│   │   ├── srvrhelp.h
│   │   ├── timer.h
│   │   ├── tmpbuf.h
│   │   ├── tmpbufc.h
│   │   ├── tools.h
│   │   ├── udselbox.h
│   │   ├── unddesi.h
│   │   ├── userdde.h
│   │   ├── verify.h
│   │   ├── windeflt.h
│   │   ├── winmsg.h
│   │   ├── wwassert.h
│   │   ├── wwdde.h
│   │   └── wwheap.h
│   ├── src/
│   │   ├── ddeshare/
│   │   │   ├── ddeshare.c
│   │   │   ├── ddeshare.def
│   │   │   ├── ddeshare.h
│   │   │   ├── ddeshare.ic1
│   │   │   ├── ddeshare.ic2
│   │   │   ├── ddeshare.ic3
│   │   │   ├── ddeshare.ico
│   │   │   ├── ddeshare.rc
│   │   │   ├── dialogs.c
│   │   │   ├── dialogs.h
│   │   │   ├── makefile
│   │   │   ├── rc.h
│   │   │   └── sources
│   │   ├── nddeagnt/
│   │   │   ├── makefile
│   │   │   ├── nddeagnp.h
│   │   │   ├── nddeagnt.c
│   │   │   ├── nddeagnt.dlg
│   │   │   ├── nddeagnt.rc
│   │   │   └── sources
│   │   ├── nddeexts/
│   │   │   ├── exts.h
│   │   │   ├── gendef.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nddeexts.c
│   │   │   ├── nddeexts.rc
│   │   │   └── sources
│   │   ├── nddenb32/
│   │   │   ├── config.h
│   │   │   ├── dlc.h
│   │   │   ├── dllmain.c
│   │   │   ├── makefile
│   │   │   ├── ncb.h
│   │   │   ├── nddenb32.def
│   │   │   ├── netbios.c
│   │   │   ├── netbios.rc
│   │   │   └── sources
│   │   ├── ndeapi/
│   │   │   ├── client/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── nddeapi.def
│   │   │   │   ├── nddeapi.rc
│   │   │   │   ├── nddeapic.c
│   │   │   │   ├── oldstub.c
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── nddeapip.c
│   │   │   │   ├── nddeapir.c
│   │   │   │   ├── nddeapir.rc
│   │   │   │   ├── nddeapis.c
│   │   │   │   ├── nddeapiu.c
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── ndeapi.acf
│   │   │   └── ndeapi.idl
│   │   ├── netdde/
│   │   │   ├── save/
│   │   │   │   └── netdde.rc
│   │   │   ├── cfconvrt.c
│   │   │   ├── dde1.h
│   │   │   ├── ddeintf.c
│   │   │   ├── ddeintf.h
│   │   │   ├── ddeq.c
│   │   │   ├── ddeq.h
│   │   │   ├── encrypt.c
│   │   │   ├── enkrypt.c
│   │   │   ├── hndltokn.c
│   │   │   ├── hndltokn.h
│   │   │   ├── makefile
│   │   │   ├── nddegui.c
│   │   │   ├── nddeserv.c
│   │   │   ├── netcons.h
│   │   │   ├── netdde.c
│   │   │   ├── netdde.def
│   │   │   ├── netdde.h
│   │   │   ├── netdde.ico
│   │   │   ├── netdde.rc
│   │   │   ├── password.c
│   │   │   ├── password.dlg
│   │   │   ├── password.h
│   │   │   ├── shareif.c
│   │   │   ├── sources
│   │   │   ├── spt.h
│   │   │   ├── uservald.c
│   │   │   ├── uservald.h
│   │   │   └── wininfo.h
│   │   ├── ninstall/
│   │   │   ├── makefile
│   │   │   ├── ninstall.c
│   │   │   ├── ninstall.def
│   │   │   ├── ninstall.ico
│   │   │   ├── ninstall.rc
│   │   │   └── sources
│   │   ├── nsetup/
│   │   │   ├── makefile
│   │   │   ├── nsetup.c
│   │   │   ├── nsetup.def
│   │   │   └── sources
│   │   ├── ntddecmn/
│   │   │   ├── chksum32.c
│   │   │   ├── connects.c
│   │   │   ├── crc_16.c
│   │   │   ├── csv.c
│   │   │   ├── dder.c
│   │   │   ├── getroute.c
│   │   │   ├── lsaval.c
│   │   │   ├── makefile
│   │   │   ├── ntddecmn.c
│   │   │   ├── pktz.c
│   │   │   ├── router.c
│   │   │   ├── sources
│   │   │   ├── timer.c
│   │   │   ├── userdde.c
│   │   │   └── verify.c
│   │   ├── toolkit/
│   │   │   ├── dbgdde.c
│   │   │   ├── dump.c
│   │   │   ├── hexdump.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nddelog.c
│   │   │   ├── nscommn.c
│   │   │   ├── ntdebug.c
│   │   │   ├── proflspt.c
│   │   │   ├── sources
│   │   │   ├── toolkit.c
│   │   │   └── udspt.c
│   │   ├── trustshr/
│   │   │   ├── dialogs.c
│   │   │   ├── dialogs.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── trustshr.c
│   │   │   ├── trustshr.def
│   │   │   ├── trustshr.dlg
│   │   │   ├── trustshr.h
│   │   │   ├── trustshr.ico
│   │   │   └── trustshr.rc
│   │   ├── bldndde.cmd
│   │   └── dirs
│   └── dirs
├── oleacc/
│   ├── common/
│   │   └── debug.cpp
│   ├── embedded/
│   │   ├── makefile
│   │   ├── msaa_{38abf105-28c0-478d-9c5b-d04ca25b6dd8}.sld
│   │   └── sources
│   ├── inc/
│   │   ├── debug.h
│   │   ├── fwd_macros.h
│   │   ├── list_dl.h
│   │   ├── msctfx.h
│   │   └── tstr.h
│   ├── msaatext/
│   │   ├── com_external.idl
│   │   ├── common_src.cpp
│   │   ├── dict.cpp
│   │   ├── dict.h
│   │   ├── dict.rgs
│   │   ├── dlldatax.c
│   │   ├── dlldatax.h
│   │   ├── docwrap.cpp
│   │   ├── docwrap.h
│   │   ├── docwrap.rgs
│   │   ├── docwrapexcept.h
│   │   ├── makefile
│   │   ├── msaaadapter.cpp
│   │   ├── msaaadapter.h
│   │   ├── msaaadapter.rgs
│   │   ├── msaaclientadapter.cpp
│   │   ├── msaaclientadapter.h
│   │   ├── msaaclientadapter.rgs
│   │   ├── msaastore.cpp
│   │   ├── msaastore.h
│   │   ├── msaastore.rgs
│   │   ├── msaatext.cpp
│   │   ├── msaatext.def
│   │   ├── msaatext.rc
│   │   ├── msaatextps.def
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── tsattrs.h
│   │   └── versioninfo.h
│   ├── oleacc/
│   │   ├── accutil.cpp
│   │   ├── accutil.h
│   │   ├── alttab.cpp
│   │   ├── alttab.h
│   │   ├── animated.cpp
│   │   ├── animated.h
│   │   ├── api.cpp
│   │   ├── button.cpp
│   │   ├── button.h
│   │   ├── calendar.cpp
│   │   ├── calendar.h
│   │   ├── caret.cpp
│   │   ├── caret.h
│   │   ├── classinfo.cpp
│   │   ├── classinfo.h
│   │   ├── classmap.cpp
│   │   ├── classmap.h
│   │   ├── client.cpp
│   │   ├── client.h
│   │   ├── com_atlmain.cpp
│   │   ├── com_external.idl
│   │   ├── combo.cpp
│   │   ├── combo.h
│   │   ├── ctors.h
│   │   ├── cursor.cpp
│   │   ├── cursor.h
│   │   ├── datepicker.cpp
│   │   ├── datepicker.h
│   │   ├── debug.cpp
│   │   ├── debug.h
│   │   ├── default.cpp
│   │   ├── default.h
│   │   ├── desktop.cpp
│   │   ├── desktop.h
│   │   ├── dialog.cpp
│   │   ├── dialog.h
│   │   ├── edit.cpp
│   │   ├── edit.h
│   │   ├── fwd_macros.h
│   │   ├── guids.c
│   │   ├── header.cpp
│   │   ├── header.h
│   │   ├── history.txt
│   │   ├── hotkey.cpp
│   │   ├── hotkey.h
│   │   ├── imports.cpp
│   │   ├── imports.h
│   │   ├── ipaddress.cpp
│   │   ├── ipaddress.h
│   │   ├── listbox.cpp
│   │   ├── listbox.h
│   │   ├── listview.cpp
│   │   ├── listview.h
│   │   ├── lresobj.cpp
│   │   ├── makefile
│   │   ├── mdicli.cpp
│   │   ├── mdicli.h
│   │   ├── memchk.cpp
│   │   ├── memchk.h
│   │   ├── menu.cpp
│   │   ├── menu.h
│   │   ├── oleacc.cpp
│   │   ├── oleacc.def
│   │   ├── oleacc.rc
│   │   ├── oleacc_p.h
│   │   ├── oleaccnt.dsp
│   │   ├── oleaccnt.dsw
│   │   ├── outline.cpp
│   │   ├── outline.h
│   │   ├── progress.cpp
│   │   ├── progress.h
│   │   ├── propmgr.rgs
│   │   ├── propmgr_client.cpp
│   │   ├── propmgr_client.h
│   │   ├── propmgr_impl.cpp
│   │   ├── propmgr_impl.h
│   │   ├── propmgr_mem.h
│   │   ├── propmgr_util.cpp
│   │   ├── propmgr_util.h
│   │   ├── remoteproxy6432.idl
│   │   ├── remoteproxyfactory.h
│   │   ├── remoteproxyfactory32.rgs
│   │   ├── remoteproxyfactory64.rgs
│   │   ├── resource.h
│   │   ├── scroll.cpp
│   │   ├── scroll.h
│   │   ├── sdm95.h
│   │   ├── slider.cpp
│   │   ├── slider.h
│   │   ├── sources
│   │   ├── statbar.cpp
│   │   ├── statbar.h
│   │   ├── static.cpp
│   │   ├── static.h
│   │   ├── strtable.h
│   │   ├── tabctrl.cpp
│   │   ├── tabctrl.h
│   │   ├── titlebar.cpp
│   │   ├── titlebar.h
│   │   ├── toolbar.cpp
│   │   ├── toolbar.h
│   │   ├── tooltips.cpp
│   │   ├── tooltips.h
│   │   ├── types6432.h
│   │   ├── updown.cpp
│   │   ├── updown.h
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── verdefs.h
│   │   ├── version.h
│   │   ├── w95trace.cpp
│   │   ├── w95trace.h
│   │   ├── win64helper.cpp
│   │   ├── win64helper.h
│   │   ├── window.cpp
│   │   ├── window.h
│   │   ├── wrap_annotation.cpp
│   │   ├── wrap_base.cpp
│   │   └── wrap_base.h
│   ├── oleaccrc/
│   │   ├── makefile
│   │   ├── oleaccrc.aps
│   │   ├── oleaccrc.cpp
│   │   ├── oleaccrc.def
│   │   ├── oleaccrc.dsp
│   │   ├── oleaccrc.rc
│   │   ├── oleaccrcnt.dsp
│   │   ├── resource.h
│   │   ├── sources
│   │   └── version.h
│   └── dirs
├── published/
│   ├── avrfutil.w
│   ├── conapi.w
│   ├── ddeml.w
│   ├── ddetrack.w
│   ├── ddrawgdi.w
│   ├── icm.w
│   ├── icmpriv.w
│   ├── icmui.dlg
│   ├── ime.w
│   ├── imm.w
│   ├── intlshar.w
│   ├── kbd.w
│   ├── makefile
│   ├── makefile.inc
│   ├── mcdesc.w
│   ├── msaatext.idl
│   ├── nddeagnt.w
│   ├── ntgdispl.w
│   ├── ntgdistr.w
│   ├── oleacc.idl
│   ├── reason.w
│   ├── richedit.w
│   ├── shimcstring.w
│   ├── shimdb.w
│   ├── shimhook.w
│   ├── shimhookmacro.w
│   ├── shimlib.w
│   ├── shimproto.w
│   ├── sources
│   ├── stdexts.cw
│   ├── stdexts.w
│   ├── textserv.w
│   ├── tom.w
│   ├── usp10.h
│   ├── usp10p.h
│   ├── veriflog.w
│   ├── w32w64.w
│   ├── winable.w
│   ├── wincon.w
│   ├── winddi.w
│   ├── windef.w
│   ├── windows.w
│   ├── winfont.w
│   ├── wingdi.w
│   ├── winuser.w
│   ├── wowgdip.w
│   └── wowuserp.w
├── richedit/
│   ├── inc30/
│   │   ├── actdict.h
│   │   ├── dbug32.h
│   │   ├── imeapp.h
│   │   ├── imeshare.h
│   │   ├── imm.h
│   │   ├── ourtypes.h
│   │   ├── outpos.h
│   │   ├── richole.h
│   │   ├── win2mac.h
│   │   └── zmouse.h
│   ├── inc41/
│   │   ├── actdict.h
│   │   ├── ct_ras_win.h
│   │   ├── gdiplus.h
│   │   ├── gdiplusbase.h
│   │   ├── gdiplusbitmap.h
│   │   ├── gdiplusbrush.h
│   │   ├── gdipluscachedbitmap.h
│   │   ├── gdipluscolor.h
│   │   ├── gdipluscolormatrix.h
│   │   ├── gdiplusenums.h
│   │   ├── gdiplusflat.h
│   │   ├── gdiplusfont.h
│   │   ├── gdiplusfontcollection.h
│   │   ├── gdiplusfontfamily.h
│   │   ├── gdiplusgpstubs.h
│   │   ├── gdiplusgraphics.h
│   │   ├── gdiplusheaders.h
│   │   ├── gdiplusimageattributes.h
│   │   ├── gdiplusimagecodec.h
│   │   ├── gdiplusimaging.h
│   │   ├── gdipluslinecaps.h
│   │   ├── gdiplusmatrix.h
│   │   ├── gdiplusmem.h
│   │   ├── gdiplusmetafile.h
│   │   ├── gdiplusmetaheader.h
│   │   ├── gdipluspath.h
│   │   ├── gdipluspen.h
│   │   ├── gdipluspixelformats.h
│   │   ├── gdiplusregion.h
│   │   ├── gdiplusstringformat.h
│   │   ├── gdiplustypes.h
│   │   ├── icecap.h
│   │   ├── imaging.h
│   │   ├── imeapp.h
│   │   ├── imeshare.h
│   │   ├── imgguids.h
│   │   ├── imm.h
│   │   ├── ourtypes.h
│   │   ├── outpos.h
│   │   ├── richole.h
│   │   ├── warning.h
│   │   └── zmouse.h
│   ├── inci/
│   │   ├── autonum.h
│   │   ├── break.h
│   │   ├── chnutils.h
│   │   ├── dispmain.h
│   │   ├── dispmisc.h
│   │   ├── disptext.h
│   │   ├── dispul.h
│   │   ├── dninfo.h
│   │   ├── dnutils.h
│   │   ├── enumcore.h
│   │   ├── getfmtst.h
│   │   ├── iobj.h
│   │   ├── iobjln.h
│   │   ├── limqmem.h
│   │   ├── lsc.h
│   │   ├── lscaltbd.h
│   │   ├── lscfmtfl.h
│   │   ├── lschcon.h
│   │   ├── lsdnfinp.h
│   │   ├── lsdnode.h
│   │   ├── lsdntext.h
│   │   ├── lsfetch.h
│   │   ├── lsgrchnk.h
│   │   ├── lsidefs.h
│   │   ├── lsiocon.h
│   │   ├── lsline.h
│   │   ├── lsmem.h
│   │   ├── lsqcore.h
│   │   ├── lsqrycon.h
│   │   ├── lsstring.h
│   │   ├── lssubl.h
│   │   ├── lstbcon.h
│   │   ├── lstext.h
│   │   ├── lstxtbr1.h
│   │   ├── lstxtbrk.h
│   │   ├── lstxtbrs.h
│   │   ├── lstxtcmp.h
│   │   ├── lstxtffi.h
│   │   ├── lstxtfmt.h
│   │   ├── lstxtglf.h
│   │   ├── lstxtini.h
│   │   ├── lstxtjst.h
│   │   ├── lstxtmap.h
│   │   ├── lstxtmod.h
│   │   ├── lstxtnti.h
│   │   ├── lstxtqry.h
│   │   ├── lstxtscl.h
│   │   ├── lstxttab.h
│   │   ├── lstxtwrd.h
│   │   ├── ntiman.h
│   │   ├── objhelp.h
│   │   ├── plschcon.h
│   │   ├── plsiocon.h
│   │   ├── plstbcon.h
│   │   ├── port.h
│   │   ├── posinln.h
│   │   ├── pqheap.h
│   │   ├── prepdisp.h
│   │   ├── qheap.h
│   │   ├── setfmtst.h
│   │   ├── sobjhelp.h
│   │   ├── stopres.h
│   │   ├── sublutil.h
│   │   ├── tabutils.h
│   │   ├── textenum.h
│   │   ├── tlpr.h
│   │   ├── tnti.h
│   │   ├── txtconst.h
│   │   ├── txtginf.h
│   │   ├── txtils.h
│   │   ├── txtinf.h
│   │   ├── txtln.h
│   │   └── txtobj.h
│   ├── lang/
│   │   └── usa/
│   │       ├── richedit.rc
│   │       └── richedit.rcv
│   ├── lsinc/
│   │   ├── breakrec.h
│   │   ├── brkcls.h
│   │   ├── brkcond.h
│   │   ├── brkkind.h
│   │   ├── brko.h
│   │   ├── brkpos.h
│   │   ├── dispi.h
│   │   ├── endres.h
│   │   ├── exptype.h
│   │   ├── fmti.h
│   │   ├── fmtres.h
│   │   ├── gmap.h
│   │   ├── gprop.h
│   │   ├── heights.h
│   │   ├── hih.h
│   │   ├── kamount.h
│   │   ├── locchnk.h
│   │   ├── lsact.h
│   │   ├── lsbrjust.h
│   │   ├── lsbrk.h
│   │   ├── lscbk.h
│   │   ├── lscell.h
│   │   ├── lschnke.h
│   │   ├── lschp.h
│   │   ├── lscontxt.h
│   │   ├── lscrline.h
│   │   ├── lscrsubl.h
│   │   ├── lsdefs.h
│   │   ├── lsdevice.h
│   │   ├── lsdevres.h
│   │   ├── lsdnfin.h
│   │   ├── lsdnset.h
│   │   ├── lsdocinf.h
│   │   ├── lsdsply.h
│   │   ├── lsdssubl.h
│   │   ├── lsems.h
│   │   ├── lsensubl.h
│   │   ├── lsenum.h
│   │   ├── lsesc.h
│   │   ├── lsexpan.h
│   │   ├── lsexpinf.h
│   │   ├── lsffi.h
│   │   ├── lsfgi.h
│   │   ├── lsfrun.h
│   │   ├── lshyph.h
│   │   ├── lsimeth.h
│   │   ├── lskalign.h
│   │   ├── lskeop.h
│   │   ├── lskjust.h
│   │   ├── lsksplat.h
│   │   ├── lsktab.h
│   │   ├── lskysr.h
│   │   ├── lslinfo.h
│   │   ├── lspairac.h
│   │   ├── lspap.h
│   │   ├── lspract.h
│   │   ├── lsqin.h
│   │   ├── lsqline.h
│   │   ├── lsqout.h
│   │   ├── lsqsinfo.h
│   │   ├── lsqsubl.h
│   │   ├── lssetdoc.h
│   │   ├── lsstinfo.h
│   │   ├── lssubset.h
│   │   ├── lstabs.h
│   │   ├── lstflow.h
│   │   ├── lstfset.h
│   │   ├── lstxm.h
│   │   ├── lstxtcfg.h
│   │   ├── lsulinfo.h
│   │   ├── mwcls.h
│   │   ├── objdim.h
│   │   ├── pbrko.h
│   │   ├── pcelldet.h
│   │   ├── pdispi.h
│   │   ├── pdobj.h
│   │   ├── pfmti.h
│   │   ├── pheights.h
│   │   ├── pilsobj.h
│   │   ├── plnobj.h
│   │   ├── plocchnk.h
│   │   ├── plscbk.h
│   │   ├── plscell.h
│   │   ├── plschp.h
│   │   ├── plsdnode.h
│   │   ├── plsdocin.h
│   │   ├── plsems.h
│   │   ├── plsfgi.h
│   │   ├── plsfrun.h
│   │   ├── plshyph.h
│   │   ├── plsline.h
│   │   ├── plspap.h
│   │   ├── plsqin.h
│   │   ├── plsqout.h
│   │   ├── plsqsinf.h
│   │   ├── plsrun.h
│   │   ├── plsstinf.h
│   │   ├── plssubl.h
│   │   ├── plstabs.h
│   │   ├── plstxm.h
│   │   ├── plstxtcf.h
│   │   ├── plsulinf.h
│   │   ├── pobjdim.h
│   │   ├── posichnk.h
│   │   ├── pposichn.h
│   │   ├── robj.h
│   │   ├── ruby.h
│   │   ├── tatenak.h
│   │   ├── vruby.h
│   │   ├── warichu.h
│   │   └── zqfromza.h
│   ├── lssrc/
│   │   ├── autonum.c
│   │   ├── break.c
│   │   ├── chnutils.c
│   │   ├── dispmain.c
│   │   ├── dispmisc.c
│   │   ├── disptext.c
│   │   ├── dispul.c
│   │   ├── dnutils.c
│   │   ├── enumcore.c
│   │   ├── gnumakefile
│   │   ├── hih.c
│   │   ├── line_services_component_description.htm
│   │   ├── lnutils.c
│   │   ├── lscontxt.c
│   │   ├── lscrline.c
│   │   ├── lscrsubl.c
│   │   ├── lsdnfin.c
│   │   ├── lsdnset.c
│   │   ├── lsdntext.c
│   │   ├── lsdsply.c
│   │   ├── lsdssubl.c
│   │   ├── lsensubl.c
│   │   ├── lsenum.c
│   │   ├── lsfetch.c
│   │   ├── lsqcore.c
│   │   ├── lsqline.c
│   │   ├── lsqsubl.c
│   │   ├── lssetdoc.c
│   │   ├── lsstring.c
│   │   ├── lssubset.c
│   │   ├── lstfset.c
│   │   ├── lstxtbr1.c
│   │   ├── lstxtbrk.c
│   │   ├── lstxtbrs.c
│   │   ├── lstxtcmp.c
│   │   ├── lstxtfmt.c
│   │   ├── lstxtglf.c
│   │   ├── lstxtini.c
│   │   ├── lstxtjst.c
│   │   ├── lstxtmap.c
│   │   ├── lstxtmod.c
│   │   ├── lstxtnti.c
│   │   ├── lstxtqry.c
│   │   ├── lstxtscl.c
│   │   ├── lstxttab.c
│   │   ├── lstxtwrd.c
│   │   ├── makefile
│   │   ├── msls.rc
│   │   ├── msls3.def
│   │   ├── msls3.dsp
│   │   ├── msls3.dsw
│   │   ├── msls3.fmap
│   │   ├── msls3.mak
│   │   ├── msls31.def
│   │   ├── msls31.dll_{7b2cc69a-d9ed-4e57-a09d-927f540182b2}.sld
│   │   ├── ntiman.c
│   │   ├── objhelp.c
│   │   ├── prepdisp.c
│   │   ├── qheap.c
│   │   ├── robj.c
│   │   ├── ruby.c
│   │   ├── sobjhelp.c
│   │   ├── sources
│   │   ├── sublutil.c
│   │   ├── tabutils.c
│   │   ├── tatenak.c
│   │   ├── textenum.c
│   │   ├── unixfunctions.c
│   │   ├── vruby.c
│   │   ├── warichu.c
│   │   └── zqfromza.c
│   ├── re30/
│   │   ├── 1dhscrol.bmp
│   │   ├── 1dvscrol.bmp
│   │   ├── 2dscrol.bmp
│   │   ├── _antievt.h
│   │   ├── _array.h
│   │   ├── _callmgr.h
│   │   ├── _cbhost.h
│   │   ├── _cfpf.h
│   │   ├── _clasfyc.h
│   │   ├── _cmsgflt.h
│   │   ├── _coleobj.h
│   │   ├── _common.h
│   │   ├── _debug.h
│   │   ├── _devdsc.h
│   │   ├── _devstk.h
│   │   ├── _devstki.h
│   │   ├── _dfreeze.h
│   │   ├── _disp.h
│   │   ├── _dispml.h
│   │   ├── _dispprt.h
│   │   ├── _dispsl.h
│   │   ├── _doc.h
│   │   ├── _dragdrp.h
│   │   ├── _drwinfo.h
│   │   ├── _dte.h
│   │   ├── _dxfrobj.h
│   │   ├── _edit.h
│   │   ├── _font.h
│   │   ├── _format.h
│   │   ├── _frunptr.h
│   │   ├── _host.h
│   │   ├── _ime.h
│   │   ├── _invar.h
│   │   ├── _ldte.h
│   │   ├── _line.h
│   │   ├── _ls.h
│   │   ├── _m_undo.h
│   │   ├── _magelln.h
│   │   ├── _measure.h
│   │   ├── _notmgr.h
│   │   ├── _objmgr.h
│   │   ├── _ols.h
│   │   ├── _osdc.h
│   │   ├── _range.h
│   │   ├── _render.h
│   │   ├── _rtext.h
│   │   ├── _rtfconv.h
│   │   ├── _rtflog.h
│   │   ├── _rtfread.h
│   │   ├── _rtfwrit.h
│   │   ├── _runptr.h
│   │   ├── _select.h
│   │   ├── _text.h
│   │   ├── _tomdoc.h
│   │   ├── _tomfmt.h
│   │   ├── _txtbrk.h
│   │   ├── _undoid.h
│   │   ├── _urlsup.h
│   │   ├── _uspi.h
│   │   ├── _util.h
│   │   ├── _w32sys.h
│   │   ├── afxres.h
│   │   ├── aimm.h
│   │   ├── aimm_i.c
│   │   ├── antievt.cpp
│   │   ├── array.cpp
│   │   ├── bidifsm.htm
│   │   ├── bitrun.htm
│   │   ├── bugs.xls
│   │   ├── callmgr.cpp
│   │   ├── cbhost.cpp
│   │   ├── cfpf.cpp
│   │   ├── clasifyc.cpp
│   │   ├── cmsgflt.cpp
│   │   ├── coleobj.cpp
│   │   ├── cross.cur
│   │   ├── debug.cpp
│   │   ├── devdsc.cpp
│   │   ├── dfreeze.cpp
│   │   ├── disp.cpp
│   │   ├── dispml.cpp
│   │   ├── dispprt.cpp
│   │   ├── dispsl.cpp
│   │   ├── doc.cpp
│   │   ├── domap.cmd
│   │   ├── dragcopy.cur
│   │   ├── dragdrp.cpp
│   │   ├── dragmove.cur
│   │   ├── dragnone.cur
│   │   ├── drawdata.h
│   │   ├── dxfrobj.cpp
│   │   ├── dynarray.hxx
│   │   ├── east.cur
│   │   ├── edit.cpp
│   │   ├── empty.2bp
│   │   ├── empty.bmp
│   │   ├── font.cpp
│   │   ├── format.cpp
│   │   ├── frunptr.cpp
│   │   ├── hand.cur
│   │   ├── hash.cpp
│   │   ├── hash.h
│   │   ├── host.cpp
│   │   ├── iaccess.cpp
│   │   ├── icap.pl
│   │   ├── ime.cpp
│   │   ├── italicst.cur
│   │   ├── lbhost.cpp
│   │   ├── ldte.cpp
│   │   ├── line.cpp
│   │   ├── m_undo.cpp
│   │   ├── magellan.cpp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── makemake.pl
│   │   ├── map.awk
│   │   ├── mapsize.awk
│   │   ├── measure.cpp
│   │   ├── minus.2bp
│   │   ├── minus.bmp
│   │   ├── mkdep.exe
│   │   ├── mssccprj.scc
│   │   ├── ne.cur
│   │   ├── nomove2d.cur
│   │   ├── nomoveh.cur
│   │   ├── nomovev.cur
│   │   ├── north.cur
│   │   ├── notmgr.cpp
│   │   ├── nw.cur
│   │   ├── object.cpp
│   │   ├── objmgr.cpp
│   │   ├── ols.cpp
│   │   ├── olsole.cpp
│   │   ├── osdc.cpp
│   │   ├── plus.2bp
│   │   ├── plus.bmp
│   │   ├── propchg.cpp
│   │   ├── range.cpp
│   │   ├── re.mak
│   │   ├── reinit.cpp
│   │   ├── render.cpp
│   │   ├── resource.h
│   │   ├── rich_edit_3_0_component_description.htm
│   │   ├── riched20.def
│   │   ├── riched20.dll_{9e51d814-4bef-453c-b346-d227c67dfa23}.sld
│   │   ├── richedit.rc
│   │   ├── richedit.rc2
│   │   ├── rtext.cpp
│   │   ├── rtflex.cpp
│   │   ├── rtflog.cpp
│   │   ├── rtfread.cpp
│   │   ├── rtfread2.cpp
│   │   ├── rtfwrit.cpp
│   │   ├── rtfwrit2.cpp
│   │   ├── runptr.cpp
│   │   ├── se.cur
│   │   ├── selbar.cur
│   │   ├── selbarm.cur
│   │   ├── select.cpp
│   │   ├── sources
│   │   ├── sources.ce
│   │   ├── south.cur
│   │   ├── square.2bp
│   │   ├── square.bmp
│   │   ├── sw.cur
│   │   ├── text.cpp
│   │   ├── textserv.cpp
│   │   ├── textsrv2.h
│   │   ├── tokens.cpp
│   │   ├── tokens.h
│   │   ├── tom.tlb
│   │   ├── tomdoc.cpp
│   │   ├── tomfmt.cpp
│   │   ├── tomrange.cpp
│   │   ├── tomsel.cpp
│   │   ├── txtbrk.cpp
│   │   ├── urlsup.cpp
│   │   ├── uspi.cpp
│   │   ├── util.cpp
│   │   ├── uuid.cpp
│   │   ├── w32sys.cpp
│   │   ├── w32win32.cpp
│   │   ├── w32wince.cpp
│   │   ├── west.cur
│   │   ├── win2mac.cpp
│   │   ├── winresrc.h
│   │   ├── x.awk
│   │   ├── y.awk
│   │   ├── y.dat
│   │   └── z.awk
│   ├── re32wrap/
│   │   ├── _rich_edit_1_0_component_description.htm
│   │   ├── makefile
│   │   ├── riched32.def
│   │   ├── richedit32.dll_{24f1063e-bcd3-4715-bdbc-51d5ab747b34}.sld
│   │   ├── sources
│   │   ├── wrapinit.cpp
│   │   ├── wrapper.h
│   │   └── wrapper.rc
│   ├── re41/
│   │   ├── 1dhscrol.bmp
│   │   ├── 1dvscrol.bmp
│   │   ├── 2dscrol.bmp
│   │   ├── _antievt.h
│   │   ├── _array.h
│   │   ├── _callmgr.h
│   │   ├── _cbhost.h
│   │   ├── _cfpf.h
│   │   ├── _clasfyc.h
│   │   ├── _cmsgflt.h
│   │   ├── _coleobj.h
│   │   ├── _common.h
│   │   ├── _cuim.h
│   │   ├── _debug.h
│   │   ├── _devdsc.h
│   │   ├── _devstk.h
│   │   ├── _devstki.h
│   │   ├── _dfreeze.h
│   │   ├── _disp.h
│   │   ├── _dispml.h
│   │   ├── _dispprt.h
│   │   ├── _dispsl.h
│   │   ├── _doc.h
│   │   ├── _dragdrp.h
│   │   ├── _drwinfo.h
│   │   ├── _dte.h
│   │   ├── _dxfrobj.h
│   │   ├── _edit.h
│   │   ├── _font.h
│   │   ├── _format.h
│   │   ├── _frunptr.h
│   │   ├── _host.h
│   │   ├── _hyph.h
│   │   ├── _ime.h
│   │   ├── _invar.h
│   │   ├── _kern.h
│   │   ├── _layout.h
│   │   ├── _ldte.h
│   │   ├── _line.h
│   │   ├── _ls.h
│   │   ├── _m_undo.h
│   │   ├── _magelln.h
│   │   ├── _measure.h
│   │   ├── _msremsg.h
│   │   ├── _notmgr.h
│   │   ├── _objmgr.h
│   │   ├── _ols.h
│   │   ├── _osdc.h
│   │   ├── _range.h
│   │   ├── _render.h
│   │   ├── _rtext.h
│   │   ├── _rtfconv.h
│   │   ├── _rtflog.h
│   │   ├── _rtfread.h
│   │   ├── _rtfwrit.h
│   │   ├── _runptr.h
│   │   ├── _select.h
│   │   ├── _text.h
│   │   ├── _textnot.h
│   │   ├── _tomdoc.h
│   │   ├── _tomfmt.h
│   │   ├── _txtbrk.h
│   │   ├── _undoid.h
│   │   ├── _urlsup.h
│   │   ├── _uspi.h
│   │   ├── _util.h
│   │   ├── _version.h
│   │   ├── _w32sys.h
│   │   ├── afxres.h
│   │   ├── aimm.h
│   │   ├── aimm_i.c
│   │   ├── aimmex.h
│   │   ├── antievt.cpp
│   │   ├── array.cpp
│   │   ├── bidifsm.htm
│   │   ├── bitrun.htm
│   │   ├── bugs.xls
│   │   ├── callmgr.cpp
│   │   ├── cbhost.cpp
│   │   ├── cfpf.cpp
│   │   ├── cicclsid.c
│   │   ├── clasifyc.cpp
│   │   ├── cmsgflt.cpp
│   │   ├── coleobj.cpp
│   │   ├── cross.cur
│   │   ├── ctffunc.h
│   │   ├── ctffunc_i.c
│   │   ├── ctfutb.h
│   │   ├── cuim.cpp
│   │   ├── dcattrs.h
│   │   ├── debug.cpp
│   │   ├── devdsc.cpp
│   │   ├── dfreeze.cpp
│   │   ├── disp.cpp
│   │   ├── dispml.cpp
│   │   ├── dispprt.cpp
│   │   ├── dispsl.cpp
│   │   ├── doc.cpp
│   │   ├── domap.cmd
│   │   ├── dragcopy.cur
│   │   ├── dragdrp.cpp
│   │   ├── dragmove.cur
│   │   ├── dragnone.cur
│   │   ├── dxfrobj.cpp
│   │   ├── dynarray.h
│   │   ├── east.cur
│   │   ├── ebriched.def
│   │   ├── edit.cpp
│   │   ├── empty.2bp
│   │   ├── empty.bmp
│   │   ├── font.cpp
│   │   ├── format.cpp
│   │   ├── frunptr.cpp
│   │   ├── hand.cur
│   │   ├── hash.cpp
│   │   ├── hash.h
│   │   ├── host.cpp
│   │   ├── hwxink.h
│   │   ├── hyph.cpp
│   │   ├── iaccess.cpp
│   │   ├── icap.pl
│   │   ├── ime.cpp
│   │   ├── italicst.cur
│   │   ├── kern.cpp
│   │   ├── layout.cpp
│   │   ├── lbhost.cpp
│   │   ├── ldte.cpp
│   │   ├── line.cpp
│   │   ├── m_undo.cpp
│   │   ├── magellan.cpp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── map.awk
│   │   ├── mapsize.awk
│   │   ├── marble.bmp
│   │   ├── measure.cpp
│   │   ├── minus.2bp
│   │   ├── minus.bmp
│   │   ├── mkdep.exe
│   │   ├── msctf.h
│   │   ├── msctf_g.c
│   │   ├── msctf_i.c
│   │   ├── msctfp.h
│   │   ├── msctfp_g.c
│   │   ├── msftedit.def
│   │   ├── msftedit.rc
│   │   ├── msftedit.rc2
│   │   ├── msfteditd.def
│   │   ├── ne.cur
│   │   ├── nomove2d.cur
│   │   ├── nomoveh.cur
│   │   ├── nomovev.cur
│   │   ├── north.cur
│   │   ├── notmgr.cpp
│   │   ├── nw.cur
│   │   ├── object.cpp
│   │   ├── objmgr.cpp
│   │   ├── ols.cpp
│   │   ├── olsole.cpp
│   │   ├── osdc.cpp
│   │   ├── plus.2bp
│   │   ├── plus.bmp
│   │   ├── propchg.cpp
│   │   ├── range.cpp
│   │   ├── re.dsp
│   │   ├── re.dsw
│   │   ├── re.mak
│   │   ├── reinit.cpp
│   │   ├── render.cpp
│   │   ├── resource.h
│   │   ├── richedit.manifest
│   │   ├── rtext.cpp
│   │   ├── rtflex.cpp
│   │   ├── rtflog.cpp
│   │   ├── rtfread.cpp
│   │   ├── rtfread2.cpp
│   │   ├── rtfwrit.cpp
│   │   ├── rtfwrit2.cpp
│   │   ├── runptr.cpp
│   │   ├── se.cur
│   │   ├── selbar.cur
│   │   ├── selbarm.cur
│   │   ├── select.cpp
│   │   ├── sources
│   │   ├── sources.ce
│   │   ├── south.cur
│   │   ├── square.2bp
│   │   ├── square.bmp
│   │   ├── sw.cur
│   │   ├── text.cpp
│   │   ├── textnot.cpp
│   │   ├── textserv.cpp
│   │   ├── textserv.h
│   │   ├── textsrv2.h
│   │   ├── textstor.h
│   │   ├── textstor_i.c
│   │   ├── tokens.cpp
│   │   ├── tokens.h
│   │   ├── tom.tlb
│   │   ├── tom64.tlb
│   │   ├── tomdoc.cpp
│   │   ├── tomfmt.cpp
│   │   ├── tomrange.cpp
│   │   ├── tomsel.cpp
│   │   ├── txtbrk.cpp
│   │   ├── urlsup.cpp
│   │   ├── usp10.h
│   │   ├── uspi.cpp
│   │   ├── util.cpp
│   │   ├── utilmem.cpp
│   │   ├── uuid.cpp
│   │   ├── version.pl
│   │   ├── vibeam.cur
│   │   ├── vitalic.cur
│   │   ├── w32sys.cpp
│   │   ├── w32win32.cpp
│   │   ├── w32wince.cpp
│   │   ├── west.cur
│   │   ├── winresrc.h
│   │   ├── x.awk
│   │   ├── y.awk
│   │   ├── y.dat
│   │   └── z.awk
│   ├── tom/
│   │   ├── getset.pl
│   │   ├── mssccprj.scc
│   │   ├── tom.dsp
│   │   ├── tom.dsw
│   │   ├── tom.idl
│   │   ├── tom.mak
│   │   ├── tom.odh
│   │   └── tom.odl
│   ├── tom41/
│   │   ├── getset.pl
│   │   ├── tom.dsp
│   │   ├── tom.dsw
│   │   ├── tom.h
│   │   ├── tom.idl
│   │   ├── tom.mak
│   │   ├── tom.odh
│   │   └── tom.odl
│   ├── dirs
│   └── update.txt
├── winstate/
│   ├── cobra/
│   │   ├── app/
│   │   │   ├── common/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── common.c
│   │   │   │   ├── dirs
│   │   │   │   ├── pch.h
│   │   │   │   └── sources.inc
│   │   │   ├── iconlib/
│   │   │   │   ├── iconlib.def
│   │   │   │   ├── iconlib.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   └── common.h
│   │   │   ├── loader/
│   │   │   │   ├── cab.c
│   │   │   │   ├── cab.h
│   │   │   │   ├── dialog.c
│   │   │   │   ├── dialog.h
│   │   │   │   ├── filecopy.avi
│   │   │   │   ├── lang.c
│   │   │   │   ├── loader.h
│   │   │   │   ├── loader.ico
│   │   │   │   ├── loader.mk
│   │   │   │   ├── loader.rc
│   │   │   │   ├── loaderluna.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resrc1.h
│   │   │   │   ├── sources
│   │   │   │   ├── startup.avi
│   │   │   │   ├── unpack.c
│   │   │   │   ├── unpack.h
│   │   │   │   ├── utils.c
│   │   │   │   ├── utils.h
│   │   │   │   ├── visualc.rc
│   │   │   │   └── winmain.c
│   │   │   ├── loadstate/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── loadstate.c
│   │   │   │   ├── loadstate.rc
│   │   │   │   ├── logmsg.mc
│   │   │   │   ├── pch.h
│   │   │   │   └── sources.inc
│   │   │   ├── migwiz/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── oobe/
│   │   │   │   │   ├── migwiz.htm
│   │   │   │   │   ├── migwiz.js
│   │   │   │   │   ├── migwiz_2.htm
│   │   │   │   │   ├── migwiz_3.htm
│   │   │   │   │   ├── migwiz_3a.htm
│   │   │   │   │   ├── migwiz_3f.htm
│   │   │   │   │   ├── migwiz_4.htm
│   │   │   │   │   ├── migwiz_5.htm
│   │   │   │   │   ├── migwiz_5a.htm
│   │   │   │   │   ├── migwiz_5f.htm
│   │   │   │   │   ├── migwiz_6.htm
│   │   │   │   │   └── migwiz_7.htm
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── migcab.sed
│   │   │   │   │   ├── migwiz.man
│   │   │   │   │   ├── migwiz.sed
│   │   │   │   │   └── sources
│   │   │   │   ├── container.cpp
│   │   │   │   ├── container.h
│   │   │   │   ├── cowsite.cpp
│   │   │   │   ├── cowsite.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dll.cpp
│   │   │   │   ├── exclamation.ico
│   │   │   │   ├── filecopy.avi
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── header.bmp
│   │   │   │   ├── iface.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── migeng.cpp
│   │   │   │   ├── migeng.h
│   │   │   │   ├── migfact.cpp
│   │   │   │   ├── miginf.cpp
│   │   │   │   ├── miginf.h
│   │   │   │   ├── migoobe.cpp
│   │   │   │   ├── migoobe.def
│   │   │   │   ├── migoobe.h
│   │   │   │   ├── migtask.cpp
│   │   │   │   ├── migtask.h
│   │   │   │   ├── migutil.cpp
│   │   │   │   ├── migutil.h
│   │   │   │   ├── migwiz.cpp
│   │   │   │   ├── migwiz.h
│   │   │   │   ├── migwiz.ico
│   │   │   │   ├── migwiz.rc
│   │   │   │   ├── migwizluna.ico
│   │   │   │   ├── migwnprc.cpp
│   │   │   │   ├── migwnprc.h
│   │   │   │   ├── no.ico
│   │   │   │   ├── pch.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── registry.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── smexclamation.bmp
│   │   │   │   ├── sources.inc
│   │   │   │   ├── startup.avi
│   │   │   │   ├── visualc.rc
│   │   │   │   ├── watermrk.bmp
│   │   │   │   └── yes.ico
│   │   │   ├── scanstate/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── logmsg.mc
│   │   │   │   ├── pch.h
│   │   │   │   ├── scanstate.c
│   │   │   │   ├── scanstate.rc
│   │   │   │   └── sources.inc
│   │   │   ├── app.mk
│   │   │   └── dirs
│   │   ├── engine/
│   │   │   ├── ism/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── attrib.c
│   │   │   │   ├── components.c
│   │   │   │   ├── datatype.c
│   │   │   │   ├── dirs
│   │   │   │   ├── env.c
│   │   │   │   ├── filetype.c
│   │   │   │   ├── flowctrl.c
│   │   │   │   ├── ism.c
│   │   │   │   ├── ism.def
│   │   │   │   ├── ism.rc
│   │   │   │   ├── ismp.h
│   │   │   │   ├── logmsg.mc
│   │   │   │   ├── modules.c
│   │   │   │   ├── ops.c
│   │   │   │   ├── pch.h
│   │   │   │   ├── property.c
│   │   │   │   ├── regtype.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── typemgr.c
│   │   │   │   ├── users.c
│   │   │   │   └── visualc.rc
│   │   │   ├── dirs
│   │   │   └── engine.mk
│   │   ├── inc/
│   │   │   ├── allutils.h
│   │   │   ├── baseinc.h
│   │   │   ├── basetypes.h
│   │   │   ├── ism.h
│   │   │   ├── ismproc.h
│   │   │   ├── modules.h
│   │   │   ├── trans.h
│   │   │   └── v2app.h
│   │   ├── modules/
│   │   │   ├── guitrans/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   ├── direct.c
│   │   │   │   ├── dirs
│   │   │   │   ├── entry.c
│   │   │   │   ├── guitrans.def
│   │   │   │   ├── guitrans.h
│   │   │   │   ├── guitrans.rc
│   │   │   │   ├── homenetp.h
│   │   │   │   ├── logmsg.mc
│   │   │   │   ├── netcommon.c
│   │   │   │   ├── netdest.c
│   │   │   │   ├── netsource.c
│   │   │   │   ├── opaque.c
│   │   │   │   ├── removemed.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sockets.c
│   │   │   │   ├── sources.inc
│   │   │   │   └── visualc.rc
│   │   │   ├── script/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   ├── app.c
│   │   │   │   ├── attrib.c
│   │   │   │   ├── csm.c
│   │   │   │   ├── dgm.c
│   │   │   │   ├── dirs
│   │   │   │   ├── entry.c
│   │   │   │   ├── etm.c
│   │   │   │   ├── logmsg.mc
│   │   │   │   ├── oeutils.c
│   │   │   │   ├── opm.c
│   │   │   │   ├── parse.c
│   │   │   │   ├── regconv.c
│   │   │   │   ├── renregfn.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── restore.c
│   │   │   │   ├── rules.c
│   │   │   │   ├── script.def
│   │   │   │   ├── script.rc
│   │   │   │   ├── sgmcallback.c
│   │   │   │   ├── sgminit.c
│   │   │   │   ├── sgmqueue.c
│   │   │   │   ├── sgmutil.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── v1.c
│   │   │   │   ├── v1p.h
│   │   │   │   └── vcm.c
│   │   │   ├── sysmod/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   ├── access.c
│   │   │   │   ├── cookies.c
│   │   │   │   ├── dbaction.c
│   │   │   │   ├── dbattrib.c
│   │   │   │   ├── dirs
│   │   │   │   ├── entry.c
│   │   │   │   ├── lnkmig.c
│   │   │   │   ├── lnkmig.h
│   │   │   │   ├── logmsg.mc
│   │   │   │   ├── migdb.c
│   │   │   │   ├── netdrives.c
│   │   │   │   ├── netshares.c
│   │   │   │   ├── osfiles.c
│   │   │   │   ├── osfiles.h
│   │   │   │   ├── printers.c
│   │   │   │   ├── rasmig.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── sysmod.def
│   │   │   │   ├── sysmod.h
│   │   │   │   ├── sysmod.rc
│   │   │   │   └── visualc.rc
│   │   │   ├── unctrans/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── entry.c
│   │   │   │   ├── inftrans.c
│   │   │   │   ├── logmsg.mc
│   │   │   │   ├── opaque.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── unctrans.def
│   │   │   │   ├── unctrans.h
│   │   │   │   ├── unctrans.rc
│   │   │   │   └── visualc.rc
│   │   │   ├── dirs
│   │   │   └── modules.mk
│   │   ├── placed/
│   │   │   ├── console/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── gui/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── usa/
│   │   │   │   ├── mgwzcopy.txt
│   │   │   │   ├── migapp.txt
│   │   │   │   ├── migism.txt
│   │   │   │   ├── migsys.txt
│   │   │   │   ├── miguser.txt
│   │   │   │   ├── migwiz.txt
│   │   │   │   ├── sysfiles.txt
│   │   │   │   └── usmtdef.txt
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── migapp.inx
│   │   │   ├── migism.inx
│   │   │   ├── migsys.inx
│   │   │   ├── miguser.inx
│   │   │   ├── migwiz.htm
│   │   │   ├── migwiz.inx
│   │   │   ├── migwiz2.htm
│   │   │   ├── sources.inc
│   │   │   ├── sysfiles.inx
│   │   │   └── usmtdef.inx
│   │   ├── reqdlls/
│   │   │   ├── ia64/
│   │   │   │   ├── loadras.dll
│   │   │   │   └── loadras.pdb
│   │   │   ├── x86/
│   │   │   │   ├── loadras.dll
│   │   │   │   └── loadras.pdb
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── sld/
│   │   │   ├── makefile
│   │   │   ├── settings_transfer_wizard.sld
│   │   │   └── sources
│   │   ├── tools/
│   │   │   ├── dev/
│   │   │   │   ├── dev.mk
│   │   │   │   └── dirs
│   │   │   └── utiltool/
│   │   │       ├── changes/
│   │   │       │   ├── main.c
│   │   │       │   ├── makefile
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.rc
│   │   │       │   └── sources
│   │   │       ├── dbedit/
│   │   │       │   ├── app.ico
│   │   │       │   ├── datalist.c
│   │   │       │   ├── dbedit.c
│   │   │       │   ├── dbedit.rc
│   │   │       │   ├── dbeditp.h
│   │   │       │   ├── dialogs.c
│   │   │       │   ├── dialogs.h
│   │   │       │   ├── key.bmp
│   │   │       │   ├── keyadd.c
│   │   │       │   ├── keysel.bmp
│   │   │       │   ├── keytree.c
│   │   │       │   ├── makefile
│   │   │       │   ├── memdbint.c
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.h
│   │   │       │   └── sources
│   │   │       ├── fileenum/
│   │   │       │   ├── main.c
│   │   │       │   ├── makefile
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.rc
│   │   │       │   └── sources
│   │   │       ├── filler/
│   │   │       │   ├── main.c
│   │   │       │   ├── makefile
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.rc
│   │   │       │   └── sources
│   │   │       ├── homenet/
│   │   │       │   ├── main.c
│   │   │       │   ├── makefile
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.rc
│   │   │       │   └── sources
│   │   │       ├── icontool/
│   │   │       │   ├── icontool.c
│   │   │       │   ├── makefile
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.rc
│   │   │       │   └── sources
│   │   │       ├── lsstub/
│   │   │       │   ├── main.c
│   │   │       │   ├── makefile
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.rc
│   │   │       │   └── sources
│   │   │       ├── osver/
│   │   │       │   ├── main.c
│   │   │       │   ├── makefile
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.rc
│   │   │       │   └── sources
│   │   │       ├── regenum/
│   │   │       │   ├── main.c
│   │   │       │   ├── makefile
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.rc
│   │   │       │   └── sources
│   │   │       ├── ssstub/
│   │   │       │   ├── main.c
│   │   │       │   ├── makefile
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.rc
│   │   │       │   └── sources
│   │   │       ├── template/
│   │   │       │   ├── main.c
│   │   │       │   ├── makefile
│   │   │       │   ├── pch.h
│   │   │       │   ├── resource.rc
│   │   │       │   └── sources
│   │   │       ├── dirs
│   │   │       └── utiltool.mk
│   │   ├── utils/
│   │   │   ├── cablib/
│   │   │   │   ├── cablib.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── compress/
│   │   │   │   ├── compress.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mrcicode.c
│   │   │   │   ├── mrcicode.h
│   │   │   │   └── sources
│   │   │   ├── file/
│   │   │   │   ├── fileenum.c
│   │   │   │   ├── fileutil.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── tree.c
│   │   │   ├── icons/
│   │   │   │   ├── icons.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── basefile.h
│   │   │   │   ├── basemem.h
│   │   │   │   ├── blobs.h
│   │   │   │   ├── cablib.h
│   │   │   │   ├── compress.h
│   │   │   │   ├── dbgtrack.h
│   │   │   │   ├── exclist.h
│   │   │   │   ├── fileenum.h
│   │   │   │   ├── growbuf.h
│   │   │   │   ├── growlist.h
│   │   │   │   ├── hash.h
│   │   │   │   ├── icons.h
│   │   │   │   ├── inf.h
│   │   │   │   ├── ini.h
│   │   │   │   ├── linkpif.h
│   │   │   │   ├── log.h
│   │   │   │   ├── main.h
│   │   │   │   ├── memdb.h
│   │   │   │   ├── modimage.h
│   │   │   │   ├── objstr.h
│   │   │   │   ├── poolmem.h
│   │   │   │   ├── progbar.h
│   │   │   │   ├── reg.h
│   │   │   │   ├── regenum.h
│   │   │   │   ├── sandbox.h
│   │   │   │   ├── strings.h
│   │   │   │   ├── strmap.h
│   │   │   │   ├── unicode.h
│   │   │   │   ├── utiltypes.h
│   │   │   │   ├── version.h
│   │   │   │   └── wnd.h
│   │   │   ├── inf/
│   │   │   │   ├── inf.c
│   │   │   │   ├── infparse.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ini/
│   │   │   │   ├── ini.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── linkpif/
│   │   │   │   ├── linkpif.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── log/
│   │   │   │   ├── log.c
│   │   │   │   ├── log.def
│   │   │   │   ├── log.rc
│   │   │   │   ├── logdbg.def
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── main/
│   │   │   │   ├── basefile.c
│   │   │   │   ├── basemem.c
│   │   │   │   ├── basereg.c
│   │   │   │   ├── blobs.c
│   │   │   │   ├── dbgtrack.c
│   │   │   │   ├── exclist.c
│   │   │   │   ├── growbuf.c
│   │   │   │   ├── growlist.c
│   │   │   │   ├── hash.c
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── objstr.c
│   │   │   │   ├── poolmem.c
│   │   │   │   ├── sources
│   │   │   │   ├── strings.c
│   │   │   │   ├── strmap.c
│   │   │   │   ├── unicode.c
│   │   │   │   ├── utilsp.h
│   │   │   │   └── wnd.c
│   │   │   ├── memdb/
│   │   │   │   ├── bintree.c
│   │   │   │   ├── bintree.h
│   │   │   │   ├── database.c
│   │   │   │   ├── hash.c
│   │   │   │   ├── keydata.c
│   │   │   │   ├── keyfind.c
│   │   │   │   ├── keystruct.c
│   │   │   │   ├── makefile
│   │   │   │   ├── memdb.c
│   │   │   │   ├── memdbex.c
│   │   │   │   ├── memdbfile.c
│   │   │   │   ├── memdbp.h
│   │   │   │   ├── memdbutil.c
│   │   │   │   ├── offsetbuf.c
│   │   │   │   ├── pastring.c
│   │   │   │   ├── pch.h
│   │   │   │   └── sources
│   │   │   ├── modimage/
│   │   │   │   ├── makefile
│   │   │   │   ├── modimage.c
│   │   │   │   └── sources
│   │   │   ├── pch/
│   │   │   │   ├── empty.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   └── sources
│   │   │   ├── progbar/
│   │   │   │   ├── makefile
│   │   │   │   ├── progbar.c
│   │   │   │   └── sources
│   │   │   ├── reg/
│   │   │   │   ├── cache.c
│   │   │   │   ├── makefile
│   │   │   │   ├── reg.c
│   │   │   │   ├── regenum.c
│   │   │   │   ├── regp.h
│   │   │   │   ├── regtrack.c
│   │   │   │   ├── sources
│   │   │   │   └── tree.c
│   │   │   ├── sandbox/
│   │   │   │   ├── makefile
│   │   │   │   ├── sandbox.c
│   │   │   │   └── sources
│   │   │   ├── version/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── version.c
│   │   │   ├── dirs
│   │   │   └── utils.mk
│   │   ├── dirs
│   │   └── placefil.txt
│   ├── doc/
│   │   ├── email/
│   │   │   ├── alpha plan open issue.rtf
│   │   │   ├── belated minutes from 12-2 manifest mtg.rtf
│   │   │   ├── building our code.rtf
│   │   │   ├── demo preparation.rtf
│   │   │   ├── docfile bug triage.doc
│   │   │   ├── documents.rtf
│   │   │   ├── dsm architecture meeting minutes.rtf
│   │   │   ├── meeting note for 152000.rtf
│   │   │   ├── meeting notes for 12221999.rtf
│   │   │   ├── notes from project manifest.rtf
│   │   │   ├── odyssey dsm next steps mtg mins..rtf
│   │   │   ├── odysseydsm scenarios mtg wbshah.rtf
│   │   │   ├── office usage of efs.rtf
│   │   │   ├── registry leak.htm
│   │   │   ├── replacefile bugs.rtf
│   │   │   ├── rup bug triage.xls
│   │   │   ├── state management planning.rtf
│   │   │   ├── steps to create a settings manifest.htm
│   │   │   ├── test schedule.rtf
│   │   │   ├── testing priorities.htm
│   │   │   ├── user state migration tool closing on the ship date - meeting minutes.rtf
│   │   │   └── win9x upgrade versus scanstate.rtf
│   │   ├── dsm work.doc
│   │   ├── filespec.doc
│   │   ├── preliminary developement schedule.rtf
│   │   ├── special cases.txt
│   │   ├── state technologies.doc
│   │   └── user state design.doc
│   ├── v1/
│   │   ├── common/
│   │   │   ├── bothchar.cxx
│   │   │   ├── bothchar.hxx
│   │   │   ├── common.cxx
│   │   │   ├── common.hxx
│   │   │   ├── filelist.hxx
│   │   │   ├── fileutil.cxx
│   │   │   ├── fileutil.hxx
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── section.hxx
│   │   │   ├── sources
│   │   │   ├── special.hxx
│   │   │   └── stringt.rc
│   │   ├── imported/
│   │   │   ├── lib/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── debug.lib
│   │   │   │   │   ├── nouiutil.lib
│   │   │   │   │   ├── pbk.lib
│   │   │   │   │   └── rasman.lib
│   │   │   │   └── ia64/
│   │   │   │       ├── debug.lib
│   │   │   │       ├── nouiutil.lib
│   │   │   │       ├── pbk.lib
│   │   │   │       └── rasman.lib
│   │   │   ├── net/
│   │   │   │   ├── inc/
│   │   │   │   │   └── rasapip.h
│   │   │   │   └── rras/
│   │   │   │       ├── inc/
│   │   │   │       │   └── rasppp.h
│   │   │   │       └── ras/
│   │   │   │           ├── inc/
│   │   │   │           │   ├── isdn.h
│   │   │   │           │   ├── rasfile.h
│   │   │   │           │   ├── rasman.h
│   │   │   │           │   ├── rasmxs.h
│   │   │   │           │   └── serial.h
│   │   │   │           └── ui/
│   │   │   │               └── inc/
│   │   │   │                   ├── dtl.h
│   │   │   │                   ├── eapcfg.h
│   │   │   │                   ├── intl.h
│   │   │   │                   ├── list.h
│   │   │   │                   ├── loaddlls.h
│   │   │   │                   ├── nouiutil.h
│   │   │   │                   ├── pbk.h
│   │   │   │                   ├── pbuser.h
│   │   │   │                   ├── rautil.h
│   │   │   │                   ├── rmutil.h
│   │   │   │                   └── x25.h
│   │   │   └── readme.txt
│   │   ├── loadras/
│   │   │   ├── loadhead.cxx
│   │   │   ├── loadras.cxx
│   │   │   ├── loadras.def
│   │   │   ├── loadras.hxx
│   │   │   ├── loadras.rc
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tstr.c
│   │   │   └── tstr.h
│   │   ├── loadstate/
│   │   │   ├── loadfiles.cxx
│   │   │   ├── loadhead.cxx
│   │   │   ├── loadstate.cxx
│   │   │   ├── loadstate.hxx
│   │   │   ├── loadstate.rc
│   │   │   ├── loadsys.cxx
│   │   │   ├── loaduser.cxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── usermig.inf
│   │   ├── scanstate/
│   │   │   ├── applet.inf
│   │   │   ├── files.inf
│   │   │   ├── makefile
│   │   │   ├── office.inf
│   │   │   ├── scanfiles.cxx
│   │   │   ├── scanhead.cxx
│   │   │   ├── scanstate.cxx
│   │   │   ├── scanstate.hxx
│   │   │   ├── scanstate.rc
│   │   │   ├── scansys.cxx
│   │   │   ├── scansys.hxx
│   │   │   ├── scanuser.cxx
│   │   │   ├── sources
│   │   │   └── sysfiles.inf
│   │   ├── dirs
│   │   └── shfolder.dll
│   └── dirs
├── dirs
└── project.mk
```
