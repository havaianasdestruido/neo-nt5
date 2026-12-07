# published/

Root [`dirs`](../../dirs) visits `Published` early. [`published/dirs`](../../published/dirs) lists shared publication areas; many engineering projects also have their own `*/published` or `*/publish` trees. This tree helps expose SDK/DDK/OAK interfaces, rather than implementing the entire OS. [All nested published paths](../catalog/published.md) are indexed.

For the detailed component guide, see [agents/components/published.md](../agents/components/published.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
published/
├── ddk/
│   ├── inc/
│   │   ├── wdm/
│   │   │   ├── acpiioct.h
│   │   │   ├── dbc100.h
│   │   │   ├── dbci.h
│   │   │   ├── dbclib.h
│   │   │   ├── strmini.h
│   │   │   └── wmilib.h
│   │   ├── makefile
│   │   ├── mf.h
│   │   ├── mountdev.h
│   │   ├── pfhook.h
│   │   └── sources
│   └── dirs
├── genxddk/
│   ├── amtvuids.h
│   ├── dmusbuff.h
│   ├── dxapi.h
│   ├── i2cgpio.h
│   ├── makefile
│   ├── scsiscan.h
│   ├── sources
│   ├── sti.h
│   ├── stierr.h
│   ├── stireg.h
│   ├── stiusd.h
│   ├── swenum.h
│   ├── unknown.h
│   ├── usbcamdi.h
│   ├── usbscan.h
│   ├── vfwext.h
│   ├── wdm.h
│   ├── wdm.ref
│   ├── wdmguid.h
│   └── wdmwarn4.h
├── genxwin/
│   ├── accctrl.w
│   ├── digitalv.x
│   ├── indicml.w
│   ├── makefile
│   ├── makefile.inc
│   ├── nspapi.x
│   ├── profmap.w
│   ├── sources
│   ├── winfax.w
│   ├── winnls32.w
│   ├── winreg.w
│   └── winsvc.x
├── oak/
│   ├── inc/
│   │   ├── ddkmapi.h
│   │   ├── dxmini.h
│   │   ├── gldrv.h
│   │   ├── makefile
│   │   ├── mcdrv.h
│   │   ├── sources
│   │   └── winppi.h
│   └── dirs
├── sdk/
│   ├── inc/
│   │   ├── dao350/
│   │   │   ├── daogetrw.h
│   │   │   ├── dbdaoerr.h
│   │   │   ├── dbdaoid.h
│   │   │   └── dbdaoint.h
│   │   ├── dao360/
│   │   │   ├── _dbdao.h
│   │   │   ├── daogetrw.h
│   │   │   ├── dbdao.h
│   │   │   ├── dbdaoerr.h
│   │   │   ├── dbdaoid.h
│   │   │   └── dbdaoint.h
│   │   ├── gl/
│   │   │   ├── gl.h
│   │   │   ├── glaux.h
│   │   │   └── glu.h
│   │   ├── vc5/
│   │   │   ├── objmodel/
│   │   │   │   ├── addauto.h
│   │   │   │   ├── addguid.h
│   │   │   │   ├── appauto.h
│   │   │   │   ├── appdefs.h
│   │   │   │   ├── appguid.h
│   │   │   │   ├── bldauto.h
│   │   │   │   ├── blddefs.h
│   │   │   │   ├── bldguid.h
│   │   │   │   ├── dbgauto.h
│   │   │   │   ├── dbgdefs.h
│   │   │   │   ├── dbgguid.h
│   │   │   │   ├── textauto.h
│   │   │   │   ├── textdefs.h
│   │   │   │   └── textguid.h
│   │   │   └── customaw.h
│   │   ├── 386align.tab
│   │   ├── accprov.h
│   │   ├── adptif.h
│   │   ├── af_irda.h
│   │   ├── alertapi.h
│   │   ├── align.h
│   │   ├── align.hxx
│   │   ├── alphalgn.tab
│   │   ├── alphaops.h
│   │   ├── alpharef.h
│   │   ├── alphxcpt.tab
│   │   ├── asn1code.h
│   │   ├── asn1hdr.h
│   │   ├── asn1util.h
│   │   ├── assert.hxx
│   │   ├── atalkwsh.h
│   │   ├── bh.h
│   │   ├── caiseapi.h
│   │   ├── callconv.inc
│   │   ├── cderr.h
│   │   ├── cdlink.hxx
│   │   ├── ciscan.h
│   │   ├── cisvc.hxx
│   │   ├── cluster.h
│   │   ├── colordlg.h
│   │   ├── correg.h
│   │   ├── ctl3d.h
│   │   ├── custcntl.h
│   │   ├── customaw.h
│   │   ├── dbcmdtre.hxx
│   │   ├── dciddi.h
│   │   ├── dciman.h
│   │   ├── dde.h
│   │   ├── debnot.h
│   │   ├── devioctl.h
│   │   ├── dhcpcext.h
│   │   ├── dhcpcsdk.h
│   │   ├── dhcpssdk.h
│   │   ├── diamondc.h
│   │   ├── diamondd.h
│   │   ├── disasm.h
│   │   ├── dlcapi.h
│   │   ├── dlink.hxx
│   │   ├── dllsem.hxx
│   │   ├── dmrecovr.h
│   │   ├── dskquota.h
│   │   ├── efsputil.h
│   │   ├── ese.h
│   │   ├── etype.h
│   │   ├── evntrace.h
│   │   ├── except.hxx
│   │   ├── exchext.h
│   │   ├── exchextx.h
│   │   ├── excppkg.h
│   │   ├── fasttest.inc
│   │   ├── feclient.h
│   │   ├── fltdefs.h
│   │   ├── frsapip.h
│   │   ├── fsciexps.hxx
│   │   ├── fstream.hxx
│   │   ├── ftapi.h
│   │   ├── ftestkey.mst
│   │   ├── ftestlog.mst
│   │   ├── ftestutl.mst
│   │   ├── ftsiface.h
│   │   ├── fttypes.h
│   │   ├── getuser.h
│   │   ├── gluon.h
│   │   ├── gpedit.h
│   │   ├── h323tsp.h
│   │   ├── i2osmi.h
│   │   ├── ia64inst.h
│   │   ├── iaapi.h
│   │   ├── ifguid.h
│   │   ├── imessage.h
│   │   ├── ipxconst.h
│   │   ├── ipxrip.h
│   │   ├── ipxrtdef.h
│   │   ├── ipxsap.h
│   │   ├── ipxtfflt.h
│   │   ├── irtranp.h
│   │   ├── issper16.h
│   │   ├── issperr.h
│   │   ├── isvbop.h
│   │   ├── isvbop.inc
│   │   ├── linkinfo.h
│   │   ├── loadperf.h
│   │   ├── lrpcmon.h
│   │   ├── macwin32.h
│   │   ├── madcapcl.h
│   │   ├── makefile
│   │   ├── mapi.h
│   │   ├── mapicode.h
│   │   ├── mapidbg.h
│   │   ├── mapiform.h
│   │   ├── mapiguid.h
│   │   ├── mapispi.h
│   │   ├── mapitags.h
│   │   ├── mapiutil.h
│   │   ├── mapival.h
│   │   ├── mapiwin.h
│   │   ├── mapiwz.h
│   │   ├── mapix.h
│   │   ├── mciavi.h
│   │   ├── mcx.h
│   │   ├── memdeser.hxx
│   │   ├── memser.hxx
│   │   ├── mgmtapi.h
│   │   ├── mipsalgn.tab
│   │   ├── mipsinst.h
│   │   ├── mipsxcpt.tab
│   │   ├── mmreg.h
│   │   ├── mountmgr.h
│   │   ├── msacmdlg.dlg
│   │   ├── msacmdlg.h
│   │   ├── msacmdrv.h
│   │   ├── msdatt.h
│   │   ├── msimdb.h
│   │   ├── mspab.h
│   │   ├── msports.h
│   │   ├── mspst.h
│   │   ├── msstkppg.h
│   │   ├── mstest.inc
│   │   ├── msviddrv.h
│   │   ├── napmmc.h
│   │   ├── napmmc_i.c
│   │   ├── nb30.h
│   │   ├── nddeapi.h
│   │   ├── nddesec.h
│   │   ├── negossp.h
│   │   ├── newat.h
│   │   ├── newdev.h
│   │   ├── nminsert.h
│   │   ├── nmsupp.h
│   │   ├── nspapip.h
│   │   ├── nt_vdd.h
│   │   ├── ntagp.h
│   │   ├── ntapmsdk.h
│   │   ├── ntconfig.h
│   │   ├── ntddapmt.h
│   │   ├── ntdddlc.h
│   │   ├── ntddfs.h
│   │   ├── ntddmup.h
│   │   ├── ntddnpfs.h
│   │   ├── ntddnull.h
│   │   ├── ntddpcm.h
│   │   ├── ntddpsch.h
│   │   ├── ntddrdr.h
│   │   ├── ntddsjoy.h
│   │   ├── ntddsnd.h
│   │   ├── ntddstrm.h
│   │   ├── ntddtdi.h
│   │   ├── ntddtime.h
│   │   ├── ntddtx.h
│   │   ├── ntddvdsk.h
│   │   ├── ntdskreg.h
│   │   ├── ntfsprop.h
│   │   ├── ntlpcapi.h
│   │   ├── ntlsapi.h
│   │   ├── ntprfctr.h
│   │   ├── ntquery.h
│   │   ├── ntverp.h
│   │   ├── objsel.h
│   │   ├── oemupgex.h
│   │   ├── oledbtyp.h
│   │   ├── ossber.h
│   │   ├── ossdll.h
│   │   ├── ossglobl.h
│   │   ├── ossmmgmt.h
│   │   ├── ossper.h
│   │   ├── osstrace.h
│   │   ├── packoff.h
│   │   ├── packon.h
│   │   ├── parttype.h
│   │   ├── patchbc.h
│   │   ├── pcrt32.h
│   │   ├── pdh.h
│   │   ├── penwin.h
│   │   ├── perfsnap.hxx
│   │   ├── plan16.h
│   │   ├── plan32.h
│   │   ├── port1632.h
│   │   ├── ppcalign.tab
│   │   ├── ppcinst.h
│   │   ├── ppcxcpt.tab
│   │   ├── propapi.h
│   │   ├── propset.h
│   │   ├── pstore.h
│   │   ├── ptypes16.h
│   │   ├── ptypes32.h
│   │   ├── pwin16.h
│   │   ├── pwin32.h
│   │   ├── recguids.h
│   │   ├── reconcil.h
│   │   ├── regapix.h
│   │   ├── regia64.h
│   │   ├── replapi.h
│   │   ├── resource.hxx
│   │   ├── restrict.hxx
│   │   ├── richole.h
│   │   ├── rrascfg.h
│   │   ├── rrascfg.idl
│   │   ├── safeboot.h
│   │   ├── safepnt.hxx
│   │   ├── sceattch.h
│   │   ├── schedule.h
│   │   ├── scode.h
│   │   ├── scrnsave.h
│   │   ├── secdes.hxx
│   │   ├── secobjs.h
│   │   ├── sedapi.h
│   │   ├── sem.hxx
│   │   ├── sem32.hxx
│   │   ├── setupxrc.h
│   │   ├── sifmt.h
│   │   ├── sift.hxx
│   │   ├── sisbkup.h
│   │   ├── snmp.h
│   │   ├── sources
│   │   ├── spseal.h
│   │   ├── ssc.h
│   │   ├── sslsp.h
│   │   ├── sstream.hxx
│   │   ├── stgint.h
│   │   ├── stgprop.h
│   │   ├── stgvar.hxx
│   │   ├── stgvara.hxx
│   │   ├── stgvarb.hxx
│   │   ├── stm.h
│   │   ├── stralign.h
│   │   ├── tcerror.h
│   │   ├── tnef.h
│   │   ├── triage.h
│   │   ├── tuneprefix.h
│   │   ├── tuple.h
│   │   ├── tvout.h
│   │   ├── twain.h
│   │   ├── txcoord.h
│   │   ├── unimodem.h
│   │   ├── vddsvc.h
│   │   ├── vdmdbg.h
│   │   ├── verinfo.h
│   │   ├── vfw.h
│   │   ├── vquery.hxx
│   │   ├── wfext.h
│   │   ├── winber.h
│   │   ├── windowsx.h
│   │   ├── windowsx.h16
│   │   ├── winefs.h
│   │   ├── winfax.h
│   │   ├── winmm.h
│   │   ├── winperf.h
│   │   ├── winres.h
│   │   ├── winresrc.h
│   │   ├── winsnmp.h
│   │   ├── wmiguid.h
│   │   ├── wmistr.h
│   │   ├── wmium.h
│   │   ├── wnapidec.inc
│   │   ├── wownt16.h
│   │   ├── wownt32.h
│   │   ├── ws2atm.h
│   │   ├── wshisotp.h
│   │   ├── wsipx.h
│   │   ├── wsnetbs.h
│   │   ├── wsnwlink.h
│   │   ├── wsvns.h
│   │   ├── wx86dll.h
│   │   ├── wx86ofl.h
│   │   └── zmouse.h
│   ├── lib/
│   │   ├── chicago/
│   │   │   └── i386/
│   │   │       ├── advapi32.lib
│   │   │       ├── gdi32.lib
│   │   │       ├── imm32.lib
│   │   │       ├── kernel32.lib
│   │   │       ├── mpr.lib
│   │   │       ├── msacm32.lib
│   │   │       ├── spoolss.lib
│   │   │       ├── user32.lib
│   │   │       ├── winnls32.lib
│   │   │       └── winspool.lib
│   │   ├── i386/
│   │   │   ├── gapi32.lib
│   │   │   ├── mossapi.lib
│   │   │   ├── mossapit.lib
│   │   │   ├── nal.lib
│   │   │   ├── ossmems.lib
│   │   │   ├── soedhspa.lib
│   │   │   ├── toedcode.lib
│   │   │   └── vxdwraps.clb
│   │   ├── makefile
│   │   ├── ossinfo
│   │   ├── placefil.txt
│   │   └── sources
│   └── dirs
└── dirs
```
