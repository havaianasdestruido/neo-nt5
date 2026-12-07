# public/

`public/` is a checked-in interface/artifact tree, **not** a root `dirs` project in this checkout. Consumers use its SDK/DDK/private headers and architecture-specific libraries; the owning source may be elsewhere or not present. Do not patch an artifact here and assume the producer will retain that edit. [Every nested public directory](../catalog/public.md) is indexed.

For the detailed component guide, see [agents/components/public.md](../agents/components/public.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
public/
├── ddk/
│   ├── inc/
│   │   ├── legacy/
│   │   │   ├── csq.h
│   │   │   ├── kbdmou.h
│   │   │   ├── ntstrsafe.h
│   │   │   └── wdmsec.h
│   │   ├── wdm/
│   │   │   ├── 1394.h
│   │   │   ├── 61883.h
│   │   │   ├── acpiioct.h
│   │   │   ├── avc.h
│   │   │   ├── avcstrm.h
│   │   │   ├── bdasup.h
│   │   │   ├── dbc100.h
│   │   │   ├── dbci.h
│   │   │   ├── dbclib.h
│   │   │   ├── hidclass.h
│   │   │   ├── hidpddi.h
│   │   │   ├── hidpi.h
│   │   │   ├── hidport.h
│   │   │   ├── hidsdi.h
│   │   │   ├── hidusage.h
│   │   │   ├── hubbusif.h
│   │   │   ├── mce.h
│   │   │   ├── oprghdlr.h
│   │   │   ├── strmini.h
│   │   │   ├── usb.h
│   │   │   ├── usb100.h
│   │   │   ├── usb200.h
│   │   │   ├── usbbusif.h
│   │   │   ├── usbcamdi.h
│   │   │   ├── usbdi.h
│   │   │   ├── usbdlib.h
│   │   │   ├── usbdrivr.h
│   │   │   ├── usbioctl.h
│   │   │   ├── usbiodef.h
│   │   │   ├── usbkern.h
│   │   │   ├── usbprint.h
│   │   │   ├── usbuser.h
│   │   │   ├── wdm.h
│   │   │   ├── wdmguid.h
│   │   │   ├── wdmwarn4.h
│   │   │   ├── wmidata.h
│   │   │   ├── wmiguid.h
│   │   │   └── wmilib.h
│   │   ├── afilter.h
│   │   ├── amtvuids.h
│   │   ├── atm.h
│   │   ├── cfg.h
│   │   ├── cfgmgr32.h
│   │   ├── classpnp.h
│   │   ├── csq.h
│   │   ├── d3dhal.h
│   │   ├── d3dhalex.h
│   │   ├── d4drvif.h
│   │   ├── d4iface.h
│   │   ├── dciddi.h
│   │   ├── dciman.h
│   │   ├── dderror.h
│   │   ├── devioctl.h
│   │   ├── diskguid.h
│   │   ├── dmusicks.h
│   │   ├── dmusics.h
│   │   ├── dmusprop.h
│   │   ├── drivinit.h
│   │   ├── drmk.h
│   │   ├── dxapi.h
│   │   ├── fltsafe.h
│   │   ├── gameport.h
│   │   ├── hbaapi.mof
│   │   ├── hbapiwmi.h
│   │   ├── i2cgpio.h
│   │   ├── ia64reg.h
│   │   ├── ioaccess.h
│   │   ├── ioevent.h
│   │   ├── ipfirewall.h
│   │   ├── isvbop.h
│   │   ├── isvbop.inc
│   │   ├── kbdmou.h
│   │   ├── kcom.h
│   │   ├── ksdebug.h
│   │   ├── ksi.h
│   │   ├── mcd.h
│   │   ├── mce.h
│   │   ├── mf.h
│   │   ├── miniport.h
│   │   ├── minitape.h
│   │   ├── mmddk.h
│   │   ├── mountdev.h
│   │   ├── mountmgr.h
│   │   ├── msacmdrv.h
│   │   ├── msports.h
│   │   ├── msviddrv.h
│   │   ├── ndis.h
│   │   ├── ndisguid.h
│   │   ├── ndistapi.h
│   │   ├── ndiswan.h
│   │   ├── netcfgn.h
│   │   ├── netcfgn.idl
│   │   ├── netcfgx.h
│   │   ├── netcfgx.idl
│   │   ├── netpnp.h
│   │   ├── nettypes.h
│   │   ├── newdev.h
│   │   ├── nspapip.h
│   │   ├── nt_vdd.h
│   │   ├── ntagp.h
│   │   ├── ntdd1394.h
│   │   ├── ntdd8042.h
│   │   ├── ntddbeep.h
│   │   ├── ntddcdrm.h
│   │   ├── ntddcdvd.h
│   │   ├── ntddchgr.h
│   │   ├── ntdddisk.h
│   │   ├── ntddft.h
│   │   ├── ntddft2.h
│   │   ├── ntddk.h
│   │   ├── ntddkbd.h
│   │   ├── ntddmmc.h
│   │   ├── ntddmou.h
│   │   ├── ntddpcm.h
│   │   ├── ntddscsi.h
│   │   ├── ntddser.h
│   │   ├── ntddstor.h
│   │   ├── ntddtape.h
│   │   ├── ntddtdi.h
│   │   ├── ntddvdeo.h
│   │   ├── ntddvol.h
│   │   ├── ntdef.h
│   │   ├── ntdskreg.h
│   │   ├── ntia64.h
│   │   ├── ntimage.h
│   │   ├── ntnls.h
│   │   ├── ntpoapi.h
│   │   ├── ntstatus.h
│   │   ├── ntstrsafe.h
│   │   ├── oemupgex.h
│   │   ├── oprghdlr.h
│   │   ├── packoff.h
│   │   ├── packon.h
│   │   ├── parallel.h
│   │   ├── pfhook.h
│   │   ├── poclass.h
│   │   ├── portcls.h
│   │   ├── prsht.idl
│   │   ├── pshpck16.h
│   │   ├── ptpusd.h
│   │   ├── punknown.h
│   │   ├── scsi.h
│   │   ├── scsiscan.h
│   │   ├── scsiwmi.h
│   │   ├── smbus.h
│   │   ├── srb.h
│   │   ├── stdcall.inc
│   │   ├── stdunk.h
│   │   ├── sti.h
│   │   ├── stierr.h
│   │   ├── stireg.h
│   │   ├── stiusd.h
│   │   ├── storport.h
│   │   ├── swenum.h
│   │   ├── tdi.h
│   │   ├── tdiinfo.h
│   │   ├── tdikrnl.h
│   │   ├── tdistat.h
│   │   ├── upssvc.h
│   │   ├── usbscan.h
│   │   ├── vddsvc.h
│   │   ├── vfwext.h
│   │   ├── video.h
│   │   ├── videoagp.h
│   │   ├── warning.h
│   │   ├── wdmsec.h
│   │   ├── wia.h
│   │   ├── wiacammc.h
│   │   ├── wiadef.h
│   │   ├── wiadevd.h
│   │   ├── wiaintfc.h
│   │   ├── wiamdef.h
│   │   ├── wiamicro.h
│   │   ├── wiamindr.h
│   │   ├── wiatwcmp.h
│   │   ├── wiautil.h
│   │   ├── wmicore.mof
│   │   ├── ws2san.h
│   │   └── xfilter.h
│   └── lib/
│       ├── amd64/
│       │   ├── legacy/
│       │   │   └── csq.lib
│       │   ├── 1394bus.lib
│       │   ├── arbiter.lib
│       │   ├── batmeter.lib
│       │   ├── battc.lib
│       │   ├── bdasup.lib
│       │   ├── classpnp.lib
│       │   ├── compstui.lib
│       │   ├── drmk.lib
│       │   ├── dxapi.lib
│       │   ├── hal.lib
│       │   ├── hcaport.lib
│       │   ├── hidclass.lib
│       │   ├── hidparse.lib
│       │   ├── ks.lib
│       │   ├── ksecdd.lib
│       │   ├── ksguid.lib
│       │   ├── mcd.lib
│       │   ├── ndis.lib
│       │   ├── newdev.lib
│       │   ├── ntoskrnl.lib
│       │   ├── oprghdlr.lib
│       │   ├── pciidex.lib
│       │   ├── portcls.lib
│       │   ├── ptilink.lib
│       │   ├── raidport.lib
│       │   ├── scanapi.lib
│       │   ├── scsiport.lib
│       │   ├── scsiwmi.lib
│       │   ├── smclib.lib
│       │   ├── stdunk.lib
│       │   ├── storport.lib
│       │   ├── stream.lib
│       │   ├── tape.lib
│       │   ├── tcpip.lib
│       │   ├── tdi.lib
│       │   ├── umpdddi.lib
│       │   ├── usbcamd.lib
│       │   ├── usbcamd2.lib
│       │   ├── usbd.lib
│       │   ├── videoprt.lib
│       │   ├── wdm.lib
│       │   ├── wiaguid.lib
│       │   ├── wiaservc.lib
│       │   ├── wiautil.lib
│       │   ├── win32k.lib
│       │   ├── winppi.lib
│       │   └── wmilib.lib
│       ├── i386/
│       │   ├── legacy/
│       │   │   ├── csq.lib
│       │   │   ├── ntstrsafe.lib
│       │   │   ├── sehupd.lib
│       │   │   └── wdmsec.lib
│       │   ├── 1394bus.lib
│       │   ├── arbiter.lib
│       │   ├── batmeter.lib
│       │   ├── battc.lib
│       │   ├── bdasup.lib
│       │   ├── classpnp.lib
│       │   ├── compstui.lib
│       │   ├── csq.lib
│       │   ├── drmk.lib
│       │   ├── dxapi.lib
│       │   ├── hal.lib
│       │   ├── hcaport.lib
│       │   ├── hidclass.lib
│       │   ├── hidparse.lib
│       │   ├── ks.lib
│       │   ├── ksecdd.lib
│       │   ├── ksguid.lib
│       │   ├── mcd.lib
│       │   ├── ndis.lib
│       │   ├── newdev.lib
│       │   ├── ntoskrnl.lib
│       │   ├── ntstrsafe.lib
│       │   ├── oprghdlr.lib
│       │   ├── pciidex.lib
│       │   ├── portcls.lib
│       │   ├── ptilink.lib
│       │   ├── rtm.lib
│       │   ├── scsiport.lib
│       │   ├── scsiwmi.lib
│       │   ├── smclib.lib
│       │   ├── stdunk.lib
│       │   ├── storport.lib
│       │   ├── stream.lib
│       │   ├── tape.lib
│       │   ├── tcpip.lib
│       │   ├── tcpip6.lib
│       │   ├── tdi.lib
│       │   ├── umpdddi.lib
│       │   ├── usbcamd.lib
│       │   ├── usbcamd2.lib
│       │   ├── usbd.lib
│       │   ├── videoprt.lib
│       │   ├── wdm.lib
│       │   ├── wdmsec.lib
│       │   ├── wiaguid.lib
│       │   ├── wiaservc.lib
│       │   ├── wiautil.lib
│       │   ├── win32k.lib
│       │   ├── winppi.lib
│       │   └── wmilib.lib
│       ├── ia64/
│       │   ├── legacy/
│       │   │   ├── csq.lib
│       │   │   ├── ntstrsafe.lib
│       │   │   └── wdmsec.lib
│       │   ├── 1394bus.lib
│       │   ├── arbiter.lib
│       │   ├── batmeter.lib
│       │   ├── battc.lib
│       │   ├── bdasup.lib
│       │   ├── classpnp.lib
│       │   ├── compstui.lib
│       │   ├── csq.lib
│       │   ├── drmk.lib
│       │   ├── dxapi.lib
│       │   ├── hal.lib
│       │   ├── hcaport.lib
│       │   ├── hidclass.lib
│       │   ├── hidparse.lib
│       │   ├── ks.lib
│       │   ├── ksecdd.lib
│       │   ├── ksguid.lib
│       │   ├── mcd.lib
│       │   ├── ndis.lib
│       │   ├── newdev.lib
│       │   ├── ntoskrnl.lib
│       │   ├── ntstrsafe.lib
│       │   ├── oprghdlr.lib
│       │   ├── pciidex.lib
│       │   ├── portcls.lib
│       │   ├── ptilink.lib
│       │   ├── rtm.lib
│       │   ├── scsiport.lib
│       │   ├── scsiwmi.lib
│       │   ├── smclib.lib
│       │   ├── stdunk.lib
│       │   ├── storport.lib
│       │   ├── stream.lib
│       │   ├── tape.lib
│       │   ├── tcpip.lib
│       │   ├── tcpip6.lib
│       │   ├── tdi.lib
│       │   ├── umpdddi.lib
│       │   ├── usbcamd.lib
│       │   ├── usbcamd2.lib
│       │   ├── usbd.lib
│       │   ├── videoprt.lib
│       │   ├── wdm.lib
│       │   ├── wdmsec.lib
│       │   ├── wiaguid.lib
│       │   ├── wiaservc.lib
│       │   ├── wiautil.lib
│       │   ├── win32k.lib
│       │   ├── winppi.lib
│       │   └── wmilib.lib
│       └── wow6432/
│           └── i386/
│               ├── umpdddi.lib
│               └── winppi.lib
├── halkit/
│   ├── inc/
│   │   ├── acpitabl.h
│   │   ├── apic.inc
│   │   ├── apm.h
│   │   ├── arc.h
│   │   ├── arccodes.h
│   │   ├── hal386.inc
│   │   ├── halamd64.inc
│   │   ├── halia64.h
│   │   ├── inbv.h
│   │   ├── kdbg1394.h
│   │   ├── mce.h
│   │   ├── ntacpi.h
│   │   ├── ntapm.h
│   │   ├── ntdbg.h
│   │   ├── nthal.h
│   │   └── profiles.h
│   └── lib/
│       ├── amd64/
│       │   ├── halarbiter.lib
│       │   ├── kdcom.lib
│       │   └── x86new.lib
│       ├── i386/
│       │   ├── halarbiter.lib
│       │   ├── kdcom.lib
│       │   ├── pciirqmp.lib
│       │   └── x86new.lib
│       └── ia64/
│           ├── halarbiter.lib
│           ├── kdcom.lib
│           └── x86new.lib
├── ifskit/
│   └── inc/
│       └── ntifs.h
├── internal/
│   ├── admin/
│   │   ├── inc/
│   │   │   ├── bitstest.h
│   │   │   ├── bitstest.idl
│   │   │   ├── cathelp.h
│   │   │   ├── certmgrd.h
│   │   │   ├── cmdline.h
│   │   │   ├── cmdline.rc
│   │   │   ├── cmdlineres.h
│   │   │   ├── compuuid.h
│   │   │   ├── drizcompat.h
│   │   │   ├── filemgmt.h
│   │   │   ├── filemgmt.idl
│   │   │   ├── idletask.h
│   │   │   ├── localsec.h
│   │   │   ├── msip.h
│   │   │   ├── msodw.h
│   │   │   ├── mstask.idl
│   │   │   ├── ncobjapi.h
│   │   │   ├── objselp.h
│   │   │   ├── pfrcfg.h
│   │   │   ├── qmgr.h
│   │   │   ├── qmgr.idl
│   │   │   ├── safsessionresolver.h
│   │   │   ├── safsessionresolver.idl
│   │   │   ├── safsessionresolver_i.c
│   │   │   ├── schemamanager.h
│   │   │   ├── schemamanager.idl
│   │   │   ├── umi.h
│   │   │   └── umi.idl
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── adminsnapinuuid.lib
│   │       │   ├── cmdline.lib
│   │       │   ├── dloadadmin.lib
│   │       │   ├── idletskc.lib
│   │       │   ├── mprui.lib
│   │       │   ├── ncobjapi.lib
│   │       │   ├── pfrcfg.lib
│   │       │   ├── qmgr.tlb
│   │       │   └── umiuuid.lib
│   │       ├── i386/
│   │       │   ├── adminsnapinuuid.lib
│   │       │   ├── bits.tlb
│   │       │   ├── cmdline.lib
│   │       │   ├── dloadadmin.lib
│   │       │   ├── idletskc.lib
│   │       │   ├── mprui.lib
│   │       │   ├── ncobjapi.lib
│   │       │   ├── pfrcfg.lib
│   │       │   ├── qmgr.tlb
│   │       │   ├── safsessionresolver.tlb
│   │       │   ├── umiuuid.lib
│   │       │   └── wmiclnt.lib
│   │       └── ia64/
│   │           ├── adminsnapinuuid.lib
│   │           ├── bits.tlb
│   │           ├── cmdline.lib
│   │           ├── dloadadmin.lib
│   │           ├── idletskc.lib
│   │           ├── mprui.lib
│   │           ├── ncobjapi.lib
│   │           ├── pfrcfg.lib
│   │           ├── qmgr.tlb
│   │           ├── safsessionresolver.tlb
│   │           ├── umiuuid.lib
│   │           └── wmiclnt.lib
│   ├── base/
│   │   ├── inc/
│   │   │   ├── _qsort.h
│   │   │   ├── acpitabl.h
│   │   │   ├── alertmsg.h
│   │   │   ├── apcompat.h
│   │   │   ├── apithunk.tpl
│   │   │   ├── arc.h
│   │   │   ├── arccodes.h
│   │   │   ├── atom.h
│   │   │   ├── bootstatus.h
│   │   │   ├── bootvid.h
│   │   │   ├── bowdbg.h
│   │   │   ├── bugcodes.txt
│   │   │   ├── class.h
│   │   │   ├── cluscfgclient.h
│   │   │   ├── cluscfgclient.idl
│   │   │   ├── clusdisk.h
│   │   │   ├── clussprt.h
│   │   │   ├── clusstor.h
│   │   │   ├── clustdi.h
│   │   │   ├── cmapi.rc
│   │   │   ├── comp.h
│   │   │   ├── cscapi.h
│   │   │   ├── csr.h
│   │   │   ├── dfsfsctl.h
│   │   │   ├── dfspriv.h
│   │   │   ├── dloaddef.h
│   │   │   ├── dloadexcept.h
│   │   │   ├── elfkrnl.h
│   │   │   ├── emulate.h
│   │   │   ├── encrypt.h
│   │   │   ├── faultrep.h
│   │   │   ├── fmifs.h
│   │   │   ├── genmacro.tpl
│   │   │   ├── gentypes.tpl
│   │   │   ├── genxx.h
│   │   │   ├── hal386.inc
│   │   │   ├── halamd64.inc
│   │   │   ├── halia64.h
│   │   │   ├── halpalpha.h
│   │   │   ├── halpaxp64.h
│   │   │   ├── hdlsblk.h
│   │   │   ├── hdlsterm.h
│   │   │   ├── inbv.h
│   │   │   ├── kdextsfn.h
│   │   │   ├── machinep.h
│   │   │   ├── mcaia64.mof
│   │   │   ├── mce.h
│   │   │   ├── miglib.h
│   │   │   ├── ndisbase.w
│   │   │   ├── nesy.h
│   │   │   ├── nesyu.h
│   │   │   ├── newexe.h
│   │   │   ├── ntacpi.h
│   │   │   ├── ntddvdm.h
│   │   │   ├── ntfsexp.h
│   │   │   ├── ntosp.h
│   │   │   ├── ntperf.h
│   │   │   ├── ntsetup.h
│   │   │   ├── ntslist.h
│   │   │   ├── ntstatus.dbg
│   │   │   ├── ntwmi.h
│   │   │   ├── ocmgrlib.h
│   │   │   ├── oscpkt.h
│   │   │   ├── pchrexec.h
│   │   │   ├── pciintrf.h
│   │   │   ├── pencrypt.h
│   │   │   ├── plugin.h
│   │   │   ├── pmvdm.h
│   │   │   ├── pnpmgr.h
│   │   │   ├── pnpsetup.h
│   │   │   ├── pooltag.txt
│   │   │   ├── prefetch.h
│   │   │   ├── profiles.h
│   │   │   ├── protocol.h
│   │   │   ├── remboot.h
│   │   │   ├── riname.c
│   │   │   ├── riname.h
│   │   │   ├── sdistructs.h
│   │   │   ├── seopaque.h
│   │   │   ├── seposix.h
│   │   │   ├── sertlp.h
│   │   │   ├── services.tab
│   │   │   ├── setupblk.h
│   │   │   ├── setupdd.h
│   │   │   ├── setuplog.h
│   │   │   ├── sfcapip.h
│   │   │   ├── sfcfiles.h
│   │   │   ├── shdcom.h
│   │   │   ├── smb.h
│   │   │   ├── smbgtpt.h
│   │   │   ├── smbipx.h
│   │   │   ├── smbmacro.h
│   │   │   ├── smbtrace.h
│   │   │   ├── smbtrans.h
│   │   │   ├── smbtrsup.h
│   │   │   ├── smbtypes.h
│   │   │   ├── spapip.h
│   │   │   ├── spsyslib.h
│   │   │   ├── sputils.h
│   │   │   ├── srvann.h
│   │   │   ├── srvfsctl.h
│   │   │   ├── status.h
│   │   │   ├── svcs.h
│   │   │   ├── sxsapi.h
│   │   │   ├── sxsapi_guids.h
│   │   │   ├── sysprep_.c
│   │   │   ├── sysprep_.h
│   │   │   ├── tape.h
│   │   │   ├── thunklog.tpl
│   │   │   ├── undo.h
│   │   │   ├── validc.h
│   │   │   ├── vdm.h
│   │   │   ├── vdmapi.h
│   │   │   ├── vdmtib.inc
│   │   │   ├── vendinfo.mc
│   │   │   ├── wbasek.h
│   │   │   ├── winbasep.h
│   │   │   ├── winbrand.h
│   │   │   ├── winerror.dbg
│   │   │   ├── winnlsp.h
│   │   │   ├── winnt32p.h
│   │   │   ├── winperfp.h
│   │   │   ├── winsvcp.h
│   │   │   ├── wmicore.bmf
│   │   │   ├── wmikm.h
│   │   │   ├── wmitrace.h
│   │   │   ├── wmiumkm.h
│   │   │   ├── wow64reg.h
│   │   │   ├── wow64t.h
│   │   │   ├── wow64thk.h
│   │   │   ├── wowcmndg.h
│   │   │   ├── wowshlp.h
│   │   │   ├── wsclus.h
│   │   │   ├── wx86pri.h
│   │   │   ├── x86mboot.h
│   │   │   ├── x86new.h
│   │   │   ├── xactsrv.h
│   │   │   ├── xactsrv2.h
│   │   │   ├── xm86.h
│   │   │   ├── xsum.amd64
│   │   │   ├── xsum.axp
│   │   │   ├── xsum.ia64
│   │   │   ├── xsum.x86
│   │   │   ├── zconf.h
│   │   │   ├── zlib.h
│   │   │   └── zwapi.h
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── bootvid.lib
│   │       │   ├── cladmwiz.lib
│   │       │   ├── cluadmex.lib
│   │       │   ├── cluscfguuid.lib
│   │       │   ├── csrsrv.lib
│   │       │   ├── dload.lib
│   │       │   ├── dloadbase.lib
│   │       │   ├── encrypt.lib
│   │       │   ├── kernel32dloadhandler.lib
│   │       │   ├── localreg.lib
│   │       │   ├── ntslist.lib
│   │       │   ├── patchbc.lib
│   │       │   ├── perflib.lib
│   │       │   ├── pnpsif.lib
│   │       │   ├── regconn.lib
│   │       │   ├── sclib.lib
│   │       │   ├── setuplga.lib
│   │       │   ├── setuplgu.lib
│   │       │   ├── smdll.lib
│   │       │   ├── spapip.lib
│   │       │   ├── spsyslib.lib
│   │       │   ├── sputilsa.lib
│   │       │   ├── sputilsu.lib
│   │       │   ├── sputilsw.lib
│   │       │   ├── svcctrl.lib
│   │       │   ├── sxs.lib
│   │       │   ├── undo.lib
│   │       │   ├── winreg.lib
│   │       │   ├── wmiclnt.lib
│   │       │   ├── wmitrace.lib
│   │       │   ├── wow64.lib
│   │       │   ├── wow64reg.lib
│   │       │   └── wrlib.lib
│   │       ├── i386/
│   │       │   ├── battc.lib
│   │       │   ├── bootvid.lib
│   │       │   ├── cladmwiz.lib
│   │       │   ├── cluadmex.lib
│   │       │   ├── cluscfguuid.lib
│   │       │   ├── csrsrv.lib
│   │       │   ├── dload.lib
│   │       │   ├── dloadbase.lib
│   │       │   ├── encrypt.lib
│   │       │   ├── kernel32dloadhandler.lib
│   │       │   ├── localreg.lib
│   │       │   ├── ntslist.lib
│   │       │   ├── osuninst.lib
│   │       │   ├── patchbc.lib
│   │       │   ├── pencrypt.lib
│   │       │   ├── perflib.lib
│   │       │   ├── pnpsif.lib
│   │       │   ├── regconn.lib
│   │       │   ├── sclib.lib
│   │       │   ├── sehprolg.obj
│   │       │   ├── setuplga.lib
│   │       │   ├── setuplgu.lib
│   │       │   ├── sfc_os.lib
│   │       │   ├── smdll.lib
│   │       │   ├── spapip.lib
│   │       │   ├── spsyslib.lib
│   │       │   ├── sputilsa.lib
│   │       │   ├── sputilsu.lib
│   │       │   ├── sputilsw.lib
│   │       │   ├── svcctrl.lib
│   │       │   ├── sxs.lib
│   │       │   ├── sxs2000.lib
│   │       │   ├── winreg.lib
│   │       │   ├── wmiclnt.lib
│   │       │   ├── wmitrace.lib
│   │       │   ├── wow64reg.lib
│   │       │   ├── wrlib.lib
│   │       │   └── zlib.lib
│   │       └── ia64/
│   │           ├── battc.lib
│   │           ├── bootvid.lib
│   │           ├── cladmwiz.lib
│   │           ├── cluadmex.lib
│   │           ├── cluscfguuid.lib
│   │           ├── csrsrv.lib
│   │           ├── dload.lib
│   │           ├── dloadbase.lib
│   │           ├── encrypt.lib
│   │           ├── kernel32dloadhandler.lib
│   │           ├── localreg.lib
│   │           ├── ntslist.lib
│   │           ├── osuninst.lib
│   │           ├── patchbc.lib
│   │           ├── pencrypt.lib
│   │           ├── perflib.lib
│   │           ├── pnpsif.lib
│   │           ├── regconn.lib
│   │           ├── sclib.lib
│   │           ├── setuplga.lib
│   │           ├── setuplgu.lib
│   │           ├── sfc_os.lib
│   │           ├── smdll.lib
│   │           ├── spapip.lib
│   │           ├── spsyslib.lib
│   │           ├── sputilsa.lib
│   │           ├── sputilsu.lib
│   │           ├── sputilsw.lib
│   │           ├── svcctrl.lib
│   │           ├── sxs.lib
│   │           ├── winreg.lib
│   │           ├── wmiclnt.lib
│   │           ├── wmitrace.lib
│   │           ├── wow64.lib
│   │           ├── wow64reg.lib
│   │           ├── wrlib.lib
│   │           └── zlib.lib
│   ├── com/
│   │   ├── inc/
│   │   │   ├── activate.h
│   │   │   ├── activate.idl
│   │   │   ├── catalog.h
│   │   │   ├── catalog.idl
│   │   │   ├── cfiletim.hxx
│   │   │   ├── contxt.h
│   │   │   ├── contxt.idl
│   │   │   ├── cor.h
│   │   │   ├── corhdr.h
│   │   │   ├── iface.h
│   │   │   ├── iface.idl
│   │   │   ├── isltrack.h
│   │   │   ├── ntrpcp.h
│   │   │   ├── olechar.h
│   │   │   ├── partitions.h
│   │   │   ├── partitions.idl
│   │   │   ├── privact.h
│   │   │   ├── privact.idl
│   │   │   ├── propmac.hxx
│   │   │   ├── sensapip.h
│   │   │   ├── syncrasp.h
│   │   │   ├── trkstub.h
│   │   │   ├── trksvr_c.c
│   │   │   ├── trksvr_s.c
│   │   │   ├── trkwks_c.c
│   │   │   ├── trkwks_s.c
│   │   │   ├── unisrgt.h
│   │   │   └── unisrgt.idl
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── comcatprxy.obj
│   │       │   ├── comps.lib
│   │       │   ├── dloadcom.lib
│   │       │   ├── msdtclog.lib
│   │       │   ├── msdtcprx.lib
│   │       │   ├── mtxclu.lib
│   │       │   ├── mtxdm.lib
│   │       │   ├── mtxidl.lib
│   │       │   ├── prvidl.lib
│   │       │   ├── senslogn.lib
│   │       │   ├── svcutil.lib
│   │       │   ├── trkstub.lib
│   │       │   ├── util.lib
│   │       │   ├── uuidcom.lib
│   │       │   └── uuidcom2.lib
│   │       ├── i386/
│   │       │   ├── comcatprxy.obj
│   │       │   ├── comps.lib
│   │       │   ├── dloadcom.lib
│   │       │   ├── msdtclog.lib
│   │       │   ├── msdtcprx.lib
│   │       │   ├── mtxclu.lib
│   │       │   ├── mtxdm.lib
│   │       │   ├── mtxidl.lib
│   │       │   ├── prvidl.lib
│   │       │   ├── senslogn.lib
│   │       │   ├── svcutil.lib
│   │       │   ├── trkstub.lib
│   │       │   ├── util.lib
│   │       │   ├── uuidcom.lib
│   │       │   └── uuidcom2.lib
│   │       └── ia64/
│   │           ├── comcatprxy.obj
│   │           ├── comps.lib
│   │           ├── dloadcom.lib
│   │           ├── msdtclog.lib
│   │           ├── msdtcprx.lib
│   │           ├── mtxclu.lib
│   │           ├── mtxdm.lib
│   │           ├── mtxidl.lib
│   │           ├── prvidl.lib
│   │           ├── senslogn.lib
│   │           ├── svcutil.lib
│   │           ├── trkstub.lib
│   │           ├── util.lib
│   │           ├── uuidcom.lib
│   │           └── uuidcom2.lib
│   ├── drivers/
│   │   ├── inc/
│   │   │   ├── agp.h
│   │   │   ├── dx9xver.h
│   │   │   ├── efsstruc.h
│   │   │   ├── jetwriter.h
│   │   │   ├── ksdrmhlp.h
│   │   │   ├── ksguid.c
│   │   │   ├── ksmediap.h
│   │   │   ├── ntddsnap.h
│   │   │   ├── oemtypes.h
│   │   │   ├── partmgrp.h
│   │   │   ├── rt.h
│   │   │   ├── volprop.h
│   │   │   ├── vscoordint.h
│   │   │   ├── vscoordint.idl
│   │   │   └── watchdog.h
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── ksdrmhlp.lib
│   │       │   └── watchdog.lib
│   │       ├── i386/
│   │       │   ├── ksdrmhlp.lib
│   │       │   ├── rt.lib
│   │       │   └── watchdog.lib
│   │       └── ia64/
│   │           ├── ksdrmhlp.lib
│   │           └── watchdog.lib
│   ├── ds/
│   │   ├── inc/
│   │   │   ├── crypto/
│   │   │   │   ├── aes.h
│   │   │   │   ├── benaloh.h
│   │   │   │   ├── bignum.h
│   │   │   │   ├── dblint.h
│   │   │   │   ├── des.h
│   │   │   │   ├── des3.h
│   │   │   │   ├── descrypt.h
│   │   │   │   ├── engine.h
│   │   │   │   ├── hmac.h
│   │   │   │   ├── md2.h
│   │   │   │   ├── md4.h
│   │   │   │   ├── md5.h
│   │   │   │   ├── modes.h
│   │   │   │   ├── randlib.h
│   │   │   │   ├── rc2.h
│   │   │   │   ├── rc4.h
│   │   │   │   ├── rsa.h
│   │   │   │   ├── rsa_fast.h
│   │   │   │   ├── rsa_math.h
│   │   │   │   ├── rsa_sys.h
│   │   │   │   ├── sha.h
│   │   │   │   ├── shacomm.h
│   │   │   │   ├── swincryp.h
│   │   │   │   ├── tripldes.h
│   │   │   │   ├── uint4.h
│   │   │   │   └── wintrustp.h
│   │   │   ├── dfs/
│   │   │   │   ├── import.h
│   │   │   │   ├── netdfs.h
│   │   │   │   └── netdfs_s.c
│   │   │   ├── adsi.h
│   │   │   ├── alloca.h
│   │   │   ├── apperr.h
│   │   │   ├── apperr2.h
│   │   │   ├── authzi.h
│   │   │   ├── brcommon.h
│   │   │   ├── confname.h
│   │   │   ├── credp.h
│   │   │   ├── crypstub.h
│   │   │   ├── crypt.h
│   │   │   ├── cryptui.h
│   │   │   ├── cs.h
│   │   │   ├── dirsync.h
│   │   │   ├── dns.h
│   │   │   ├── dnsapi.h
│   │   │   ├── dnslib.h
│   │   │   ├── dnsrpc.h
│   │   │   ├── dosprint.h
│   │   │   ├── dsgetdcp.h
│   │   │   ├── dsmnname.h
│   │   │   ├── dspropp.h
│   │   │   ├── dsrolep.h
│   │   │   ├── fipsapi.h
│   │   │   ├── fpnwapi.h
│   │   │   ├── fpnwcomm.h
│   │   │   ├── fpnwname.h
│   │   │   ├── ftnfoctx.h
│   │   │   ├── ginaipc.h
│   │   │   ├── iadsp.h
│   │   │   ├── jet.h
│   │   │   ├── jet500.h
│   │   │   ├── keylimit.h
│   │   │   ├── keymgr.h
│   │   │   ├── llsapi.h
│   │   │   ├── loghours.h
│   │   │   ├── logonmsv.h
│   │   │   ├── lsaicli.h
│   │   │   ├── lsaimp.h
│   │   │   ├── lsaisrv.h
│   │   │   ├── lsarpc.h
│   │   │   ├── lsass.h
│   │   │   ├── marta.h
│   │   │   ├── martaexp.h
│   │   │   ├── msginaexports.h
│   │   │   ├── netdebug.h
│   │   │   ├── netlib.h
│   │   │   ├── netlibnt.h
│   │   │   ├── netlogon.h
│   │   │   ├── nlmon.h
│   │   │   ├── notifyev.h
│   │   │   ├── ntdsadef.h
│   │   │   ├── ntdsapip.h
│   │   │   ├── ntfrsipi.h
│   │   │   ├── ntrmlsa.h
│   │   │   ├── ntsamp.h
│   │   │   ├── nwapi.h
│   │   │   ├── nwapi32.h
│   │   │   ├── nwcons.h
│   │   │   ├── nwevent.h
│   │   │   ├── nwrnames.h
│   │   │   ├── nwsap.h
│   │   │   ├── nwsnames.h
│   │   │   ├── passport.h
│   │   │   ├── passrec.h
│   │   │   ├── permit.h
│   │   │   ├── recovery.h
│   │   │   ├── rnraddrs.h
│   │   │   ├── rxprint.h
│   │   │   ├── rxserver.h
│   │   │   ├── samimp.h
│   │   │   ├── samisrv.h
│   │   │   ├── samrpc.h
│   │   │   ├── samsrv.h
│   │   │   ├── scesetup.h
│   │   │   ├── scesrv.h
│   │   │   ├── scioctl.h
│   │   │   ├── sclogon.h
│   │   │   ├── scredir.idl
│   │   │   ├── sddlp.h
│   │   │   ├── secedit.h
│   │   │   ├── secint.h
│   │   │   ├── seclogon.h
│   │   │   ├── secobj.h
│   │   │   ├── setup_browser.c
│   │   │   ├── shutimp.h
│   │   │   ├── shutinit.h
│   │   │   ├── shutinit_c.c
│   │   │   ├── ssi.h
│   │   │   ├── tstring.h
│   │   │   ├── uascache.h
│   │   │   ├── userenvp.h
│   │   │   ├── usrprop.h
│   │   │   ├── w32timep.h
│   │   │   ├── winsafer.rc
│   │   │   ├── winsafer.rh
│   │   │   ├── winsaferp.h
│   │   │   ├── wlballoon.rc
│   │   │   ├── wlballoon.rh
│   │   │   ├── wlnotify.h
│   │   │   ├── xom.h
│   │   │   └── xomi.h
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── accsrc.lib
│   │       │   ├── appmgmt.lib
│   │       │   ├── bignum.lib
│   │       │   ├── certprop.lib
│   │       │   ├── crypstub.lib
│   │       │   ├── crypt32p.lib
│   │       │   ├── dloadds.lib
│   │       │   ├── dpapi.lib
│   │       │   ├── keymgr.lib
│   │       │   ├── locdiag.lib
│   │       │   ├── lsacomm.lib
│   │       │   ├── lsakrnlp.lib
│   │       │   ├── lsaudll.lib
│   │       │   ├── msgina.lib
│   │       │   ├── netapi32p.lib
│   │       │   ├── nocairo.lib
│   │       │   ├── noole.lib
│   │       │   ├── noutils.lib
│   │       │   ├── nw4crypt.lib
│   │       │   ├── pautoenr.lib
│   │       │   ├── pstorec.lib
│   │       │   ├── randlib.lib
│   │       │   ├── randlibn.lib
│   │       │   ├── recovery.lib
│   │       │   ├── rsa32.lib
│   │       │   ├── rsa32k.lib
│   │       │   ├── samrestore.lib
│   │       │   ├── seclogon_c.lib
│   │       │   ├── secur32p.lib
│   │       │   ├── sys003.lib
│   │       │   ├── sys003k.lib
│   │       │   ├── w32timep.lib
│   │       │   └── winsafer.lib
│   │       ├── i386/
│   │       │   ├── accsrc.lib
│   │       │   ├── alloca.lib
│   │       │   ├── appmgmt.lib
│   │       │   ├── bignum.lib
│   │       │   ├── certclip.lib
│   │       │   ├── certprop.lib
│   │       │   ├── creduip.lib
│   │       │   ├── crypstub.lib
│   │       │   ├── crypt32p.lib
│   │       │   ├── dloadds.lib
│   │       │   ├── dpapi.lib
│   │       │   ├── keymgr.lib
│   │       │   ├── locdiag.lib
│   │       │   ├── lsacomm.lib
│   │       │   ├── lsakrnlp.lib
│   │       │   ├── lsaudll.lib
│   │       │   ├── mscat32.lib
│   │       │   ├── msgina.lib
│   │       │   ├── msppmgr.lib
│   │       │   ├── netapi32p.lib
│   │       │   ├── nocairo.lib
│   │       │   ├── noole.lib
│   │       │   ├── noutils.lib
│   │       │   ├── nwapi32.lib
│   │       │   ├── nwprovau.lib
│   │       │   ├── pautoenr.lib
│   │       │   ├── pstorec.lib
│   │       │   ├── randlib.lib
│   │       │   ├── randlibn.lib
│   │       │   ├── recovery.lib
│   │       │   ├── rsa32.lib
│   │       │   ├── rsa32k.lib
│   │       │   ├── samrestore.lib
│   │       │   ├── seclogon_c.lib
│   │       │   ├── secur32p.lib
│   │       │   ├── sys003.lib
│   │       │   ├── sys003k.lib
│   │       │   ├── w32time.lib
│   │       │   ├── w32timep.lib
│   │       │   ├── winsafer.lib
│   │       │   └── wlballoon.lib
│   │       └── ia64/
│   │           ├── accsrc.lib
│   │           ├── alloca.lib
│   │           ├── appmgmt.lib
│   │           ├── bignum.lib
│   │           ├── certclip.lib
│   │           ├── certprop.lib
│   │           ├── creduip.lib
│   │           ├── crypstub.lib
│   │           ├── crypt32p.lib
│   │           ├── dloadds.lib
│   │           ├── dpapi.lib
│   │           ├── keymgr.lib
│   │           ├── locdiag.lib
│   │           ├── lsacomm.lib
│   │           ├── lsakrnlp.lib
│   │           ├── lsaudll.lib
│   │           ├── mscat32.lib
│   │           ├── msgina.lib
│   │           ├── msppmgr.lib
│   │           ├── netapi32p.lib
│   │           ├── nocairo.lib
│   │           ├── noole.lib
│   │           ├── noutils.lib
│   │           ├── pautoenr.lib
│   │           ├── pstorec.lib
│   │           ├── randlib.lib
│   │           ├── randlibn.lib
│   │           ├── recovery.lib
│   │           ├── rsa32.lib
│   │           ├── rsa32k.lib
│   │           ├── samrestore.lib
│   │           ├── seclogon_c.lib
│   │           ├── secur32p.lib
│   │           ├── sys003.lib
│   │           ├── sys003k.lib
│   │           ├── w32time.lib
│   │           ├── w32timep.lib
│   │           ├── winsafer.lib
│   │           └── wlballoon.lib
│   ├── enduser/
│   │   ├── inc/
│   │   │   ├── cdm.h
│   │   │   ├── msasn1.h
│   │   │   ├── msber.h
│   │   │   └── msper.h
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── dloadenduser.lib
│   │       │   ├── hlinkprxy.obj
│   │       │   ├── hlinkuuid.obj
│   │       │   └── mdacuuid.lib
│   │       ├── i386/
│   │       │   ├── dloadenduser.lib
│   │       │   ├── hlinkprxy.obj
│   │       │   ├── hlinkuuid.obj
│   │       │   └── mdacuuid.lib
│   │       └── ia64/
│   │           ├── dloadenduser.lib
│   │           ├── hlinkprxy.obj
│   │           ├── hlinkuuid.obj
│   │           └── mdacuuid.lib
│   ├── inetcore/
│   │   ├── inc/
│   │   │   ├── dxtpriv.h
│   │   │   ├── dxtransp.h
│   │   │   ├── dxtranspguid.h
│   │   │   ├── httprequest.h
│   │   │   ├── httprequest_i.c
│   │   │   ├── interned.h
│   │   │   ├── interned.idl
│   │   │   ├── mshtmdbg.h
│   │   │   ├── mshtmlrc.h
│   │   │   ├── msoeimp.h
│   │   │   ├── ratingsp.h
│   │   │   └── winhttpi.h
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── dloadinetcore.lib
│   │       │   ├── dxtransp.tlb
│   │       │   ├── httprequest.tlb
│   │       │   ├── ieproxy.lib
│   │       │   ├── ieuuid.lib
│   │       │   ├── inetcomm.lib
│   │       │   ├── mshtmlp.lib
│   │       │   └── urlmonp.lib
│   │       ├── i386/
│   │       │   ├── dloadinetcore.lib
│   │       │   ├── dxtransp.tlb
│   │       │   ├── httprequest.tlb
│   │       │   ├── ieproxy.lib
│   │       │   ├── ieuuid.lib
│   │       │   ├── inetcomm.lib
│   │       │   ├── mshtmlp.lib
│   │       │   └── urlmonp.lib
│   │       └── ia64/
│   │           ├── dloadinetcore.lib
│   │           ├── dxtransp.tlb
│   │           ├── httprequest.tlb
│   │           ├── ieproxy.lib
│   │           ├── ieuuid.lib
│   │           ├── inetcomm.lib
│   │           ├── mshtmlp.lib
│   │           └── urlmonp.lib
│   ├── inetsrv/
│   │   ├── inc/
│   │   │   ├── cierror.h
│   │   │   ├── ciodmguid.h
│   │   │   ├── seo.idl
│   │   │   └── seoexports.h
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── ciodm.tlb
│   │       │   ├── ciuuid.lib
│   │       │   └── dloadinetsrv.lib
│   │       ├── i386/
│   │       │   ├── ciodm.tlb
│   │       │   ├── ciuuid.lib
│   │       │   └── dloadinetsrv.lib
│   │       └── ia64/
│   │           ├── ciodm.tlb
│   │           ├── ciuuid.lib
│   │           └── dloadinetsrv.lib
│   ├── multimedia/
│   │   ├── inc/
│   │   │   ├── ehui/
│   │   │   │   ├── duser.gh
│   │   │   │   ├── duser.gidl
│   │   │   │   ├── duser.h
│   │   │   │   ├── dusercolor.h
│   │   │   │   ├── dusercore.h
│   │   │   │   ├── dusererror.h
│   │   │   │   ├── dusergeom2d.h
│   │   │   │   ├── duserhandletable.h
│   │   │   │   ├── dusermotion.h
│   │   │   │   └── gadget.h
│   │   │   ├── d3d8rgbrast.h
│   │   │   ├── d3d8sddi.h
│   │   │   ├── d3ddm.hpp
│   │   │   ├── d3prm.h
│   │   │   ├── d3prmdef.h
│   │   │   ├── d3prmobj.h
│   │   │   ├── d3prmvis.h
│   │   │   ├── d3prmwin.h
│   │   │   ├── ddmc.h
│   │   │   ├── ddmcp.h
│   │   │   ├── ddrawp.h
│   │   │   ├── ddrawpr.h
│   │   │   ├── dinputdp.h
│   │   │   ├── dinputp.h
│   │   │   ├── disysdef.h
│   │   │   ├── dpnathlp.h
│   │   │   ├── dsdmo.h
│   │   │   ├── dsextend.cpp
│   │   │   ├── dsoundp.h
│   │   │   ├── dsprv.h
│   │   │   ├── dvpp.h
│   │   │   ├── edevctrl.h
│   │   │   ├── genre.ini
│   │   │   ├── mmcommon.h
│   │   │   ├── mmddkp.h
│   │   │   ├── mmdet.h
│   │   │   ├── mmsysp.h
│   │   │   ├── msvidctl.tlb
│   │   │   ├── profile.key
│   │   │   ├── propertyhelp.h
│   │   │   ├── segment.cpp
│   │   │   ├── sndblst.h
│   │   │   ├── soundcfg.h
│   │   │   ├── synth.h
│   │   │   ├── trace.cpp
│   │   │   ├── tuner.tlb
│   │   │   ├── vfwmsgs.mc
│   │   │   ├── vjoyd.h
│   │   │   ├── vjoyd.inc
│   │   │   ├── vjoydapi.h
│   │   │   └── vjoydapi.inc
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── d3drm.lib
│   │       │   ├── ddrawp.lib
│   │       │   ├── dloadmultimedia.lib
│   │       │   └── mcicda.lib
│   │       ├── i386/
│   │       │   ├── d3d8rgb.lib
│   │       │   ├── d3drm.lib
│   │       │   ├── dalibc.lib
│   │       │   ├── ddrawp.lib
│   │       │   ├── dloadmultimedia.lib
│   │       │   ├── dxcrt.lib
│   │       │   ├── dxtrans.lib
│   │       │   ├── ehdebug.lib
│   │       │   ├── ehmatrix.lib
│   │       │   ├── ehui.lib
│   │       │   ├── mcicda.lib
│   │       │   └── simplerawinput.lib
│   │       └── ia64/
│   │           ├── d3d8rgb.lib
│   │           ├── d3drm.lib
│   │           ├── dalibc.lib
│   │           ├── ddrawp.lib
│   │           ├── dloadmultimedia.lib
│   │           ├── dxtrans.lib
│   │           └── mcicda.lib
│   ├── net/
│   │   ├── inc/
│   │   │   ├── acd.h
│   │   │   ├── acdapi.h
│   │   │   ├── afd.h
│   │   │   ├── apinums.h
│   │   │   ├── apiparam.h
│   │   │   ├── apiworke.h
│   │   │   ├── dhcpapi.h
│   │   │   ├── dhcpcapi.h
│   │   │   ├── dhcpds.h
│   │   │   ├── dlcio.h
│   │   │   ├── ftpd.h
│   │   │   ├── gpcifc.h
│   │   │   ├── gpcstruc.h
│   │   │   ├── hnetbcon.h
│   │   │   ├── hnetbcon.idl
│   │   │   ├── hnetcfg.h
│   │   │   ├── hnetcfg.idl
│   │   │   ├── hostannc.h
│   │   │   ├── icanon.h
│   │   │   ├── ipfltdrv.h
│   │   │   ├── ipfltinf.h
│   │   │   ├── iphlpstk.h
│   │   │   ├── ipinfo.h
│   │   │   ├── isnkrnl.h
│   │   │   ├── llinfo.h
│   │   │   ├── logonp.h
│   │   │   ├── mdhcsapi.h
│   │   │   ├── mpr.h
│   │   │   ├── msgrutil.h
│   │   │   ├── msgtext.h
│   │   │   ├── nameser.h
│   │   │   ├── nb30p.h
│   │   │   ├── nbtioctl.h
│   │   │   ├── ndispnp.h
│   │   │   ├── netbios.h
│   │   │   ├── netcan.h
│   │   │   ├── netcfgp.h
│   │   │   ├── netcfgp.idl
│   │   │   ├── netconp.h
│   │   │   ├── netconp.idl
│   │   │   ├── netlib.h
│   │   │   ├── netlibnt.h
│   │   │   ├── netlogon.h
│   │   │   ├── netshp.h
│   │   │   ├── ntddip.h
│   │   │   ├── ntddip6.h
│   │   │   ├── ntddtc.h
│   │   │   ├── ntddtcp.h
│   │   │   ├── rap.h
│   │   │   ├── rasuip.h
│   │   │   ├── remdef.h
│   │   │   ├── remtypes.h
│   │   │   ├── rmcommon.h
│   │   │   ├── rpcutil.h
│   │   │   ├── rxp.h
│   │   │   ├── rxuser.h
│   │   │   ├── sock_err.h
│   │   │   ├── sockreg.h
│   │   │   ├── tcpinfo.h
│   │   │   ├── tstring.h
│   │   │   ├── uiexport.h
│   │   │   ├── uio.h
│   │   │   ├── winnetp.h
│   │   │   ├── winsintf.h
│   │   │   ├── wlrsop.h
│   │   │   ├── wsahelp.h
│   │   │   ├── wsasetup.h
│   │   │   ├── wzcdlg.h
│   │   │   ├── wzcsvc.h
│   │   │   ├── xsprocs.h
│   │   │   └── xstypes.h
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── dhcpsapi.lib
│   │       │   ├── dloadnet.lib
│   │       │   ├── dsauth.lib
│   │       │   ├── hnetcfg.lib
│   │       │   ├── icmp.lib
│   │       │   ├── mprp.lib
│   │       │   ├── ndispnp.lib
│   │       │   ├── netbios.lib
│   │       │   ├── netshell.lib
│   │       │   ├── sfmapi.lib
│   │       │   ├── sockreg.lib
│   │       │   └── uuidnet.lib
│   │       ├── i386/
│   │       │   ├── dhcpsapi.lib
│   │       │   ├── dloadnet.lib
│   │       │   ├── dsauth.lib
│   │       │   ├── eapol.lib
│   │       │   ├── hnetcfg.lib
│   │       │   ├── hnetsvc.lib
│   │       │   ├── icmp.lib
│   │       │   ├── mprp.lib
│   │       │   ├── ndispnp.lib
│   │       │   ├── netbios.lib
│   │       │   ├── netshell.lib
│   │       │   ├── sfmapi.lib
│   │       │   ├── sockreg.lib
│   │       │   ├── uuidnet.lib
│   │       │   ├── wastore.lib
│   │       │   ├── wlstore.lib
│   │       │   ├── wzcdlg.lib
│   │       │   └── wzcsvc.lib
│   │       └── ia64/
│   │           ├── dhcpsapi.lib
│   │           ├── dloadnet.lib
│   │           ├── dsauth.lib
│   │           ├── eapol.lib
│   │           ├── hnetcfg.lib
│   │           ├── hnetsvc.lib
│   │           ├── icmp.lib
│   │           ├── mprp.lib
│   │           ├── ndispnp.lib
│   │           ├── netbios.lib
│   │           ├── netshell.lib
│   │           ├── sfmapi.lib
│   │           ├── sockreg.lib
│   │           ├── uuidnet.lib
│   │           ├── wastore.lib
│   │           ├── wlstore.lib
│   │           ├── wzcdlg.lib
│   │           └── wzcsvc.lib
│   ├── printscan/
│   │   ├── inc/
│   │   │   ├── winsrv/
│   │   │   │   ├── client.h
│   │   │   │   ├── data.h
│   │   │   │   ├── import.h
│   │   │   │   ├── kmspool.h
│   │   │   │   ├── mtype.h
│   │   │   │   ├── offsets.h
│   │   │   │   └── winspl.h
│   │   │   ├── annotlib.h
│   │   │   ├── faxreg.h
│   │   │   ├── fxsapip.h
│   │   │   ├── lmon.h
│   │   │   ├── printui.h
│   │   │   ├── prwiziid.h
│   │   │   ├── splapip.h
│   │   │   ├── splsetup.h
│   │   │   ├── wiadevdp.h
│   │   │   ├── wiaview.h
│   │   │   └── winprtp.h
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── annotlib.lib
│   │       │   ├── dloadprintscan.lib
│   │       │   ├── printui.lib
│   │       │   └── spluuid.lib
│   │       ├── i386/
│   │       │   ├── annotlib.lib
│   │       │   ├── compstui.lib
│   │       │   ├── dloadprintscan.lib
│   │       │   ├── printui.lib
│   │       │   └── spluuid.lib
│   │       └── ia64/
│   │           ├── annotlib.lib
│   │           ├── compstui.lib
│   │           ├── dloadprintscan.lib
│   │           ├── printui.lib
│   │           └── spluuid.lib
│   ├── qfe/
│   │   └── inc/
│   │       └── xpsp1res.h
│   ├── sdktools/
│   │   ├── inc/
│   │   │   ├── cmdhelp.h
│   │   │   ├── ehdata.h
│   │   │   ├── kdbg1394.h
│   │   │   ├── ntdbg.h
│   │   │   ├── ntiodump.h
│   │   │   ├── pdhicalc.h
│   │   │   ├── pdhp.h
│   │   │   ├── sptlib.h
│   │   │   └── traceprt.h
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── cmdhelp.lib
│   │       │   ├── dloadsdktools.lib
│   │       │   ├── pdhcalc.lib
│   │       │   ├── pdhp.lib
│   │       │   ├── sptlib.lib
│   │       │   ├── tlist.lib
│   │       │   └── traceprt.lib
│   │       ├── i386/
│   │       │   ├── cmdhelp.lib
│   │       │   ├── dloadsdktools.lib
│   │       │   ├── pdhcalc.lib
│   │       │   ├── pdhp.lib
│   │       │   ├── sptlib.lib
│   │       │   └── traceprt.lib
│   │       └── ia64/
│   │           ├── cmdhelp.lib
│   │           ├── dloadsdktools.lib
│   │           ├── pdhcalc.lib
│   │           ├── pdhp.lib
│   │           ├── sptlib.lib
│   │           └── traceprt.lib
│   ├── shell/
│   │   ├── inc/
│   │   │   ├── imapi/
│   │   │   │   ├── burnsys.h
│   │   │   │   ├── burnv.h
│   │   │   │   ├── imagefile.h
│   │   │   │   ├── imapipub.h
│   │   │   │   ├── imapiregistry.h
│   │   │   │   ├── mmcthings.h
│   │   │   │   └── scsithings.h
│   │   │   ├── badapps.h
│   │   │   ├── cleanoc.h
│   │   │   ├── cmnquryp.h
│   │   │   ├── comctrlp.h
│   │   │   ├── commdlgp.h
│   │   │   ├── cplp.h
│   │   │   ├── cscuiext.h
│   │   │   ├── dsclintp.h
│   │   │   ├── dsqueryp.h
│   │   │   ├── dssec.h
│   │   │   ├── efsui.h
│   │   │   ├── ginabmps.rc
│   │   │   ├── ginadlgs.rc
│   │   │   ├── ginarcid.h
│   │   │   ├── ginastrs.rc
│   │   │   ├── help.h
│   │   │   ├── ieguidp.h
│   │   │   ├── iepriv.h
│   │   │   ├── iepriv.idl
│   │   │   ├── inetcpl.h
│   │   │   ├── lpcfus.h
│   │   │   ├── lpcgeneric.h
│   │   │   ├── lpcthemes.h
│   │   │   ├── mci.h
│   │   │   ├── mdi.h
│   │   │   ├── msident.h
│   │   │   ├── msluapi.h
│   │   │   ├── msluguid.h
│   │   │   ├── msprintx.h
│   │   │   ├── msshrui.h
│   │   │   ├── multimop.h
│   │   │   ├── pif.h
│   │   │   ├── powrprofp.h
│   │   │   ├── prshtp.h
│   │   │   ├── shappmgrp.h
│   │   │   ├── shappmgrp.idl
│   │   │   ├── shellids.h
│   │   │   ├── shfusion.h
│   │   │   ├── shgina.h
│   │   │   ├── shimgdata.h
│   │   │   ├── shimgdata.idl
│   │   │   ├── shlapip.h
│   │   │   ├── shlguidp.h
│   │   │   ├── shlobjp.h
│   │   │   ├── shlwapip.h
│   │   │   ├── shpriv.h
│   │   │   ├── shpriv.idl
│   │   │   ├── synceng.h
│   │   │   ├── systrayp.h
│   │   │   ├── tlog.h
│   │   │   ├── tlog.idl
│   │   │   ├── tlogstg.h
│   │   │   ├── tlogstg.idl
│   │   │   ├── uastrfnc.h
│   │   │   ├── uxthemep.h
│   │   │   ├── vrsscan.h
│   │   │   ├── w95wraps.h
│   │   │   └── winfoldr.h
│   │   ├── inf/
│   │   │   ├── powersft.inf
│   │   │   └── powersys.inf
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── badappsu.lib
│   │       │   ├── comctlp.lib
│   │       │   ├── comctlpv6.lib
│   │       │   ├── dloadshell.lib
│   │       │   ├── efsadu.lib
│   │       │   ├── gina.lib
│   │       │   ├── linkinfo.lib
│   │       │   ├── netplwiz.lib
│   │       │   ├── shdocvw.lib
│   │       │   ├── shell32p.lib
│   │       │   ├── shfusion.lib
│   │       │   ├── shfusion4.lib
│   │       │   ├── shguidp.lib
│   │       │   ├── shlproxy.lib
│   │       │   ├── shlwapip.lib
│   │       │   ├── shsvcs.lib
│   │       │   ├── shuuid.lib
│   │       │   └── uxthemep.lib
│   │       ├── i386/
│   │       │   ├── badappsa.lib
│   │       │   ├── badappsu.lib
│   │       │   ├── comctlp.lib
│   │       │   ├── comctlpv6.lib
│   │       │   ├── dloadshell.lib
│   │       │   ├── efsadu.lib
│   │       │   ├── gina.lib
│   │       │   ├── ieguidp.lib
│   │       │   ├── linkinfo.lib
│   │       │   ├── netplwiz.lib
│   │       │   ├── shdocvw.lib
│   │       │   ├── shell32p.lib
│   │       │   ├── shfusion.lib
│   │       │   ├── shfusion4.lib
│   │       │   ├── shfusiona.lib
│   │       │   ├── shguidp.lib
│   │       │   ├── shlproxy.lib
│   │       │   ├── shlwapip.lib
│   │       │   ├── shsvcs.lib
│   │       │   ├── shuuid.lib
│   │       │   └── uxthemep.lib
│   │       └── ia64/
│   │           ├── badappsu.lib
│   │           ├── comctlp.lib
│   │           ├── comctlpv6.lib
│   │           ├── dloadshell.lib
│   │           ├── efsadu.lib
│   │           ├── gina.lib
│   │           ├── ieguidp.lib
│   │           ├── linkinfo.lib
│   │           ├── netplwiz.lib
│   │           ├── shdocvw.lib
│   │           ├── shell32p.lib
│   │           ├── shfusion.lib
│   │           ├── shfusion4.lib
│   │           ├── shfusiona.lib
│   │           ├── shguidp.lib
│   │           ├── shlproxy.lib
│   │           ├── shlwapip.lib
│   │           ├── shsvcs.lib
│   │           ├── shuuid.lib
│   │           └── uxthemep.lib
│   ├── termsrv/
│   │   ├── inc/
│   │   │   ├── allproc.h
│   │   │   ├── cchannel.h
│   │   │   ├── cdtapi.h
│   │   │   ├── ctxdd.h
│   │   │   ├── ctxdef.h
│   │   │   ├── ctxver.h
│   │   │   ├── cxmsgsvc.h
│   │   │   ├── execsrv.h
│   │   │   ├── hydrix.h
│   │   │   ├── icaapi.h
│   │   │   ├── icadd.h
│   │   │   ├── icaipx.h
│   │   │   ├── oemtdapi.h
│   │   │   ├── pchannel.h
│   │   │   ├── rassistance.h
│   │   │   ├── rassistance.idl
│   │   │   ├── rassistance_i.c
│   │   │   ├── rdchost.h
│   │   │   ├── rdchost.idl
│   │   │   ├── rdchost_i.c
│   │   │   ├── rderror.h
│   │   │   ├── rderror.idl
│   │   │   ├── rdfilter.h
│   │   │   ├── rdpdr.h
│   │   │   ├── rdschan.h
│   │   │   ├── rdschan.idl
│   │   │   ├── rdschan_i.c
│   │   │   ├── rdshost.h
│   │   │   ├── rdshost.idl
│   │   │   ├── rdshost_i.c
│   │   │   ├── regapi.h
│   │   │   ├── regsam.h
│   │   │   ├── sessmgr.h
│   │   │   ├── sessmgr.idl
│   │   │   ├── sessmgr_i.c
│   │   │   ├── syslib.h
│   │   │   ├── tsappcmp.h
│   │   │   ├── tscfgex.h
│   │   │   ├── tschannl.h
│   │   │   ├── tserrs.h
│   │   │   ├── tsperf.h
│   │   │   ├── utildll.h
│   │   │   ├── verall.h
│   │   │   ├── versome.h
│   │   │   ├── wfregupg.h
│   │   │   ├── winddits.h
│   │   │   ├── winsta.h
│   │   │   ├── winstaw.h
│   │   │   └── wstmsg.h
│   │   └── lib/
│   │       ├── amd64/
│   │       │   ├── dloadtermsrv.lib
│   │       │   ├── rassistance.tlb
│   │       │   ├── rdchost.tlb
│   │       │   ├── rdshost.tlb
│   │       │   ├── regapi.lib
│   │       │   ├── syslib.lib
│   │       │   ├── tsnotify.lib
│   │       │   └── utildll.lib
│   │       ├── i386/
│   │       │   ├── dloadtermsrv.lib
│   │       │   ├── rassistance.tlb
│   │       │   ├── rdchost.tlb
│   │       │   ├── rdfilter.lib
│   │       │   ├── rdshost.tlb
│   │       │   ├── regapi.lib
│   │       │   ├── sessmgr.tlb
│   │       │   ├── syslib.lib
│   │       │   ├── tsnotify.lib
│   │       │   └── utildll.lib
│   │       └── ia64/
│   │           ├── dloadtermsrv.lib
│   │           ├── rassistance.tlb
│   │           ├── rdchost.tlb
│   │           ├── rdfilter.lib
│   │           ├── rdshost.tlb
│   │           ├── regapi.lib
│   │           ├── sessmgr.tlb
│   │           ├── syslib.lib
│   │           ├── tsnotify.lib
│   │           └── utildll.lib
│   └── windows/
│       ├── inc/
│       │   ├── duser/
│       │   │   ├── directui.h
│       │   │   ├── directuipp.h
│       │   │   ├── duiaccessibility.h
│       │   │   ├── duialloc.h
│       │   │   ├── duiborderlayout.h
│       │   │   ├── duibtreelookup.h
│       │   │   ├── duibutton.h
│       │   │   ├── duicombobox.h
│       │   │   ├── duiconvert.h
│       │   │   ├── duidynamicarray.h
│       │   │   ├── duiedit.h
│       │   │   ├── duielement.h
│       │   │   ├── duiemfload.h
│       │   │   ├── duierror.h
│       │   │   ├── duievent.h
│       │   │   ├── duiexpression.h
│       │   │   ├── duifilllayout.h
│       │   │   ├── duiflowlayout.h
│       │   │   ├── duifontcache.h
│       │   │   ├── duigadget.h
│       │   │   ├── duigridlayout.h
│       │   │   ├── duihost.h
│       │   │   ├── duihwndhost.h
│       │   │   ├── duilayout.h
│       │   │   ├── duinative.h
│       │   │   ├── duinavigation.h
│       │   │   ├── duininegrid.h
│       │   │   ├── duininegridlayout.h
│       │   │   ├── duiparserobj.h
│       │   │   ├── duiprogress.h
│       │   │   ├── duiproxy.h
│       │   │   ├── duirefpointelement.h
│       │   │   ├── duirepeatbutton.h
│       │   │   ├── duirowlayout.h
│       │   │   ├── duisballoc.h
│       │   │   ├── duiscrollbar.h
│       │   │   ├── duiscrollviewer.h
│       │   │   ├── duiselector.h
│       │   │   ├── duisheet.h
│       │   │   ├── duisurface.h
│       │   │   ├── duithread.h
│       │   │   ├── duithumb.h
│       │   │   ├── duiuidgen.h
│       │   │   ├── duivalue.h
│       │   │   ├── duivaluemap.h
│       │   │   ├── duiverticalflowlayout.h
│       │   │   ├── duiviewer.h
│       │   │   ├── duser.gh
│       │   │   ├── duser.gidl
│       │   │   ├── duser.h
│       │   │   ├── dusercore.h
│       │   │   ├── duserctrl.h
│       │   │   ├── dusererror.h
│       │   │   ├── dusermotion.h
│       │   │   ├── duserservices.h
│       │   │   ├── duserutil.h
│       │   │   └── gadget.h
│       │   ├── aclapip.h
│       │   ├── aimm12.h
│       │   ├── aimmex.h
│       │   ├── avrfutil.h
│       │   ├── cicsthkl.h
│       │   ├── conapi.h
│       │   ├── conroute.h
│       │   ├── console.ico
│       │   ├── ddemlp.h
│       │   ├── ddetrack.h
│       │   ├── ddmc.h
│       │   ├── ddrawgdi.h
│       │   ├── gdispool.h
│       │   ├── icmpriv.h
│       │   ├── imep.h
│       │   ├── immp.h
│       │   ├── indicmlp.h
│       │   ├── intlshar.h
│       │   ├── mcdesc.h
│       │   ├── msctfp.h
│       │   ├── nddeagnt.h
│       │   ├── ntgdi.h
│       │   ├── ntgdispl.h
│       │   ├── ntgdistr.h
│       │   ├── pbt.h
│       │   ├── profmapp.h
│       │   ├── services.tab
│       │   ├── setup_netdde.c
│       │   ├── shimcstring.h
│       │   ├── shimdb.h
│       │   ├── shimhapi.h
│       │   ├── shimhook.h
│       │   ├── shimhookmacro.h
│       │   ├── shimlib.h
│       │   ├── shimpatch.h
│       │   ├── shimproto.h
│       │   ├── shimtags.h
│       │   ├── stdexts.c
│       │   ├── stdexts.h
│       │   ├── usp10p.h
│       │   ├── veriflog.h
│       │   ├── vkoem.h
│       │   ├── w32w64.h
│       │   ├── winconp.h
│       │   ├── windowsp.h
│       │   ├── winfaxp.h
│       │   ├── winfont.h
│       │   ├── wingdip.h
│       │   ├── winsprlp.h
│       │   ├── winuserp.h
│       │   ├── wowgdip.h
│       │   └── wowuserp.h
│       └── lib/
│           ├── amd64/
│           │   ├── obj/
│           │   │   ├── directui.lib
│           │   │   ├── directuigp.lib
│           │   │   └── duser.lib
│           │   ├── conlibk.lib
│           │   ├── dciman32.lib
│           │   ├── directui.lib
│           │   ├── directuid.lib
│           │   ├── directuigp.lib
│           │   ├── directuigpd.lib
│           │   ├── dloadwindows.lib
│           │   ├── gdi32p.lib
│           │   ├── htui.lib
│           │   ├── imm32p.lib
│           │   ├── msls31.lib
│           │   ├── prvlib.lib
│           │   ├── sdbapil.lib
│           │   ├── sdbapint.lib
│           │   ├── uimuuid.lib
│           │   ├── umpdddi.lib
│           │   ├── user32p.lib
│           │   ├── usp10p.lib
│           │   ├── uuidwin.lib
│           │   ├── w32umode.lib
│           │   ├── winppi.lib
│           │   └── wow64win.lib
│           ├── i386/
│           │   ├── obj/
│           │   │   └── duser.lib
│           │   ├── aimm12.lib
│           │   ├── apphelp.lib
│           │   ├── avrflib.lib
│           │   ├── cicsthkl.lib
│           │   ├── conlibk.lib
│           │   ├── dciman32.lib
│           │   ├── directui.lib
│           │   ├── directuid.lib
│           │   ├── directuigp.lib
│           │   ├── directuigpd.lib
│           │   ├── dloadwindows.lib
│           │   ├── gdi32p.lib
│           │   ├── htui.lib
│           │   ├── imm32p.lib
│           │   ├── msls31.lib
│           │   ├── prvlib.lib
│           │   ├── sdbapil.lib
│           │   ├── sdbapint.lib
│           │   ├── shimdb.lib
│           │   ├── shimdbp.lib
│           │   ├── shimlib.lib
│           │   ├── uimuuid.lib
│           │   ├── umpdddi.lib
│           │   ├── user32p.lib
│           │   ├── usp10p.lib
│           │   ├── uuidwin.lib
│           │   ├── w32umode.lib
│           │   ├── w32wow.lib
│           │   └── winppi.lib
│           ├── ia64/
│           │   ├── obj/
│           │   │   └── duser.lib
│           │   ├── aimm12.lib
│           │   ├── apphelp.lib
│           │   ├── avrflib.lib
│           │   ├── cicsthkl.lib
│           │   ├── conlibk.lib
│           │   ├── dciman32.lib
│           │   ├── directui.lib
│           │   ├── directuid.lib
│           │   ├── directuigp.lib
│           │   ├── directuigpd.lib
│           │   ├── dloadwindows.lib
│           │   ├── gdi32p.lib
│           │   ├── htui.lib
│           │   ├── imm32p.lib
│           │   ├── msls31.lib
│           │   ├── prvlib.lib
│           │   ├── sdbapil.lib
│           │   ├── sdbapint.lib
│           │   ├── shimdb.lib
│           │   ├── shimdbp.lib
│           │   ├── shimlib.lib
│           │   ├── uimuuid.lib
│           │   ├── umpdddi.lib
│           │   ├── user32p.lib
│           │   ├── usp10p.lib
│           │   ├── uuidwin.lib
│           │   ├── w32umode.lib
│           │   ├── winppi.lib
│           │   └── wow64win.lib
│           ├── wow64/
│           │   ├── amd64/
│           │   │   └── conlibk.lib
│           │   └── ia64/
│           │       └── conlibk.lib
│           └── wow6432/
│               ├── i386/
│               │   ├── conlibk.lib
│               │   ├── gdi32p.lib
│               │   ├── imm32p.lib
│               │   ├── umpdddi.lib
│               │   ├── user32p.lib
│               │   ├── w32umode.lib
│               │   └── winppi.lib
│               └── sd-placeholder
├── oak/
│   └── inc/
│       ├── compstui.h
│       ├── d3dnthal.h
│       ├── ddkmapi.h
│       ├── ddrawi.h
│       ├── ddrawint.h
│       ├── dmemmgr.h
│       ├── dx95type.h
│       ├── dxmini.h
│       ├── gldrv.h
│       ├── immdev.h
│       ├── kbd.h
│       ├── lmon.h
│       ├── mcdrv.h
│       ├── minidrv.h
│       ├── pdrvver.h
│       ├── prcomoem.h
│       ├── printoem.h
│       ├── prntfont.h
│       ├── tcpxcv.h
│       ├── winddi.h
│       ├── winddiui.h
│       ├── winppi.h
│       └── winsplp.h
├── processorkit/
│   └── inc/
│       ├── acpitabl.h
│       ├── apic.inc
│       ├── hal386.inc
│       ├── halamd64.inc
│       ├── halia64.h
│       └── ntacpi.h
├── sdk/
│   ├── amovie/
│   │   └── inc/
│   │       ├── activecf.h
│   │       ├── activex.rcv
│   │       ├── activex.ver
│   │       ├── amaudio.h
│   │       ├── amextra.h
│   │       ├── amfilter.h
│   │       ├── amparse.h
│   │       ├── amva.h
│   │       ├── amvideo.h
│   │       ├── atsmedia.h
│   │       ├── audevcod.h
│   │       ├── aviriff.h
│   │       ├── bdamedia.h
│   │       ├── bdatypes.h
│   │       ├── cache.h
│   │       ├── combase.h
│   │       ├── comlite.h
│   │       ├── cprop.h
│   │       ├── ctlutil.h
│   │       ├── cutlist.h
│   │       ├── ddmm.h
│   │       ├── dllsetup.h
│   │       ├── dv.h
│   │       ├── dvdevcod.h
│   │       ├── dvdmedia.h
│   │       ├── dxmperf.h
│   │       ├── dxva.h
│   │       ├── edevdefs.h
│   │       ├── errors.h
│   │       ├── evcode.h
│   │       ├── fourcc.h
│   │       ├── il21dec.h
│   │       ├── iwstdec.h
│   │       ├── measure.h
│   │       ├── mpconfig.h
│   │       ├── mpegtype.h
│   │       ├── msgthrd.h
│   │       ├── mtype.h
│   │       ├── outputq.h
│   │       ├── perflog.h
│   │       ├── perfstruct.h
│   │       ├── playlist.h
│   │       ├── pstream.h
│   │       ├── pullpin.h
│   │       ├── qnetwork.h
│   │       ├── refclock.h
│   │       ├── reftime.h
│   │       ├── renbase.h
│   │       ├── schedule.h
│   │       ├── seekpt.h
│   │       ├── source.h
│   │       ├── streams.h
│   │       ├── strmctl.h
│   │       ├── sysclock.h
│   │       ├── transfrm.h
│   │       ├── transip.h
│   │       ├── tune.h
│   │       ├── videoctl.h
│   │       ├── vpconfig.h
│   │       ├── vpnotify.h
│   │       ├── vptype.h
│   │       ├── vtrans.h
│   │       ├── winctrl.h
│   │       ├── winutil.h
│   │       ├── wxdebug.h
│   │       ├── wxlist.h
│   │       └── wxutil.h
│   ├── classes/
│   │   ├── afc.zip
│   │   ├── classes.zip
│   │   ├── jadsi.zip
│   │   └── jadsview.zip
│   ├── inc/
│   │   ├── atl21/
│   │   │   ├── atlapp.h
│   │   │   ├── atlbase.h
│   │   │   ├── atlcom.h
│   │   │   ├── atlconv.cpp
│   │   │   ├── atlconv.h
│   │   │   ├── atlctl.cpp
│   │   │   ├── atlctl.h
│   │   │   ├── atlctrls.h
│   │   │   ├── atldlgs.h
│   │   │   ├── atlframe.h
│   │   │   ├── atlgdi.h
│   │   │   ├── atliface.h
│   │   │   ├── atliface.idl
│   │   │   ├── atlimpl.cpp
│   │   │   ├── atlres.h
│   │   │   ├── atltmp.h
│   │   │   ├── atlwin.cpp
│   │   │   ├── atlwin.h
│   │   │   ├── atlwin21.cpp
│   │   │   ├── atlwin21.h
│   │   │   ├── build_.h
│   │   │   ├── statreg.cpp
│   │   │   └── statreg.h
│   │   ├── atl30/
│   │   │   ├── atlbase.h
│   │   │   ├── atlcom.h
│   │   │   ├── atlconv.cpp
│   │   │   ├── atlconv.h
│   │   │   ├── atlctl.cpp
│   │   │   ├── atlctl.h
│   │   │   ├── atldb.h
│   │   │   ├── atldbcli.h
│   │   │   ├── atldbsch.h
│   │   │   ├── atldef.h
│   │   │   ├── atlhost.h
│   │   │   ├── atliface.h
│   │   │   ├── atliface.idl
│   │   │   ├── atlimpl.cpp
│   │   │   ├── atlsnap.h
│   │   │   ├── atlwin.cpp
│   │   │   ├── atlwin.h
│   │   │   ├── license.txt
│   │   │   ├── statreg.cpp
│   │   │   └── statreg.h
│   │   ├── crt/
│   │   │   ├── sys/
│   │   │   │   ├── locking.h
│   │   │   │   ├── stat.h
│   │   │   │   ├── timeb.h
│   │   │   │   ├── types.h
│   │   │   │   └── utime.h
│   │   │   ├── algorithm
│   │   │   ├── assert.h
│   │   │   ├── bitset
│   │   │   ├── cassert
│   │   │   ├── cctype
│   │   │   ├── cerrno
│   │   │   ├── cfloat
│   │   │   ├── ciso646
│   │   │   ├── climits
│   │   │   ├── clocale
│   │   │   ├── cmath
│   │   │   ├── complex
│   │   │   ├── conio.h
│   │   │   ├── crtdbg.h
│   │   │   ├── csetjmp
│   │   │   ├── csignal
│   │   │   ├── cstdarg
│   │   │   ├── cstddef
│   │   │   ├── cstdio
│   │   │   ├── cstdlib
│   │   │   ├── cstring
│   │   │   ├── ctime
│   │   │   ├── ctype.h
│   │   │   ├── cwchar
│   │   │   ├── cwctype
│   │   │   ├── deque
│   │   │   ├── direct.h
│   │   │   ├── dos.h
│   │   │   ├── eh.h
│   │   │   ├── errno.h
│   │   │   ├── exception
│   │   │   ├── excpt.h
│   │   │   ├── fcntl.h
│   │   │   ├── float.h
│   │   │   ├── fpieee.h
│   │   │   ├── fstream
│   │   │   ├── fstream.h
│   │   │   ├── functional
│   │   │   ├── io.h
│   │   │   ├── iomanip
│   │   │   ├── iomanip.h
│   │   │   ├── ios
│   │   │   ├── ios.h
│   │   │   ├── iosfwd
│   │   │   ├── iostream
│   │   │   ├── iostream.h
│   │   │   ├── iso646.h
│   │   │   ├── istream
│   │   │   ├── istream.h
│   │   │   ├── iterator
│   │   │   ├── limits
│   │   │   ├── limits.h
│   │   │   ├── list
│   │   │   ├── locale
│   │   │   ├── locale.h
│   │   │   ├── malloc.h
│   │   │   ├── map
│   │   │   ├── math.h
│   │   │   ├── mbctype.h
│   │   │   ├── mbstring.h
│   │   │   ├── memory
│   │   │   ├── memory.h
│   │   │   ├── minmax.h
│   │   │   ├── new
│   │   │   ├── new.h
│   │   │   ├── numeric
│   │   │   ├── ostream
│   │   │   ├── ostream.h
│   │   │   ├── process.h
│   │   │   ├── queue
│   │   │   ├── rtcapi.h
│   │   │   ├── search.h
│   │   │   ├── set
│   │   │   ├── setjmp.h
│   │   │   ├── setjmpex.h
│   │   │   ├── share.h
│   │   │   ├── signal.h
│   │   │   ├── sstream
│   │   │   ├── stack
│   │   │   ├── stdarg.h
│   │   │   ├── stddef.h
│   │   │   ├── stdexcept
│   │   │   ├── stdexcpt.h
│   │   │   ├── stdio.h
│   │   │   ├── stdiostr.h
│   │   │   ├── stdlib.h
│   │   │   ├── stl.h
│   │   │   ├── streamb.h
│   │   │   ├── streambuf
│   │   │   ├── string
│   │   │   ├── string.h
│   │   │   ├── strstrea.h
│   │   │   ├── strstream
│   │   │   ├── tchar.h
│   │   │   ├── time.h
│   │   │   ├── typeinfo
│   │   │   ├── typeinfo.h
│   │   │   ├── use_ansi.h
│   │   │   ├── useoldio.h
│   │   │   ├── utility
│   │   │   ├── valarray
│   │   │   ├── varargs.h
│   │   │   ├── vector
│   │   │   ├── wchar.h
│   │   │   ├── wcstr.h
│   │   │   ├── wctype.h
│   │   │   ├── xcomplex
│   │   │   ├── xiosbase
│   │   │   ├── xlocale
│   │   │   ├── xlocinfo
│   │   │   ├── xlocinfo.h
│   │   │   ├── xlocmon
│   │   │   ├── xlocnum
│   │   │   ├── xloctime
│   │   │   ├── xmath.h
│   │   │   ├── xmemory
│   │   │   ├── xstddef
│   │   │   ├── xstring
│   │   │   ├── xtree
│   │   │   ├── xutility
│   │   │   ├── ymath.h
│   │   │   └── yvals.h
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
│   │   ├── gdiplus/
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
│   │   │   └── readme.txt
│   │   ├── gl/
│   │   │   ├── gl.h
│   │   │   ├── glaux.h
│   │   │   └── glu.h
│   │   ├── mfc42/
│   │   │   ├── l.chs/
│   │   │   │   ├── afxctl.rc
│   │   │   │   ├── afxdb.rc
│   │   │   │   ├── afxolecl.rc
│   │   │   │   ├── afxolesv.rc
│   │   │   │   ├── afxprint.rc
│   │   │   │   └── afxres.rc
│   │   │   ├── l.cht/
│   │   │   │   ├── afxctl.rc
│   │   │   │   ├── afxdb.rc
│   │   │   │   ├── afxolecl.rc
│   │   │   │   ├── afxolesv.rc
│   │   │   │   ├── afxprint.rc
│   │   │   │   └── afxres.rc
│   │   │   ├── l.deu/
│   │   │   │   ├── afxctl.rc
│   │   │   │   ├── afxdb.rc
│   │   │   │   ├── afxolecl.rc
│   │   │   │   ├── afxolesv.rc
│   │   │   │   ├── afxprint.rc
│   │   │   │   └── afxres.rc
│   │   │   ├── l.esp/
│   │   │   │   ├── afxctl.rc
│   │   │   │   ├── afxdb.rc
│   │   │   │   ├── afxolecl.rc
│   │   │   │   ├── afxolesv.rc
│   │   │   │   ├── afxprint.rc
│   │   │   │   └── afxres.rc
│   │   │   ├── l.fra/
│   │   │   │   ├── afxctl.rc
│   │   │   │   ├── afxdb.rc
│   │   │   │   ├── afxolecl.rc
│   │   │   │   ├── afxolesv.rc
│   │   │   │   ├── afxprint.rc
│   │   │   │   └── afxres.rc
│   │   │   ├── l.ita/
│   │   │   │   ├── afxctl.rc
│   │   │   │   ├── afxdb.rc
│   │   │   │   ├── afxolecl.rc
│   │   │   │   ├── afxolesv.rc
│   │   │   │   ├── afxprint.rc
│   │   │   │   └── afxres.rc
│   │   │   ├── l.jpn/
│   │   │   │   ├── afxctl.rc
│   │   │   │   ├── afxdb.rc
│   │   │   │   ├── afxolecl.rc
│   │   │   │   ├── afxolesv.rc
│   │   │   │   ├── afxprint.rc
│   │   │   │   └── afxres.rc
│   │   │   ├── l.kor/
│   │   │   │   ├── afxctl.rc
│   │   │   │   ├── afxdb.rc
│   │   │   │   ├── afxolecl.rc
│   │   │   │   ├── afxolesv.rc
│   │   │   │   ├── afxprint.rc
│   │   │   │   └── afxres.rc
│   │   │   ├── res/
│   │   │   │   ├── 3dcheck.bmp
│   │   │   │   ├── 95check.bmp
│   │   │   │   ├── copy4way.cur
│   │   │   │   ├── help.cur
│   │   │   │   ├── help.rsc
│   │   │   │   ├── magnify.cur
│   │   │   │   ├── magnify.rsc
│   │   │   │   ├── minifwnd.bmp
│   │   │   │   ├── move4way.cur
│   │   │   │   ├── nodrop.cur
│   │   │   │   ├── ntcheck.bmp
│   │   │   │   ├── sarrows.cur
│   │   │   │   ├── split.rsc
│   │   │   │   ├── splith.cur
│   │   │   │   ├── splitv.cur
│   │   │   │   ├── trck4way.cur
│   │   │   │   ├── trcknesw.cur
│   │   │   │   ├── trckns.cur
│   │   │   │   ├── trcknwse.cur
│   │   │   │   ├── trckwe.cur
│   │   │   │   └── truetype.bmp
│   │   │   ├── afx.h
│   │   │   ├── afx.inl
│   │   │   ├── afxadv.h
│   │   │   ├── afxaete.r
│   │   │   ├── afxbld_.h
│   │   │   ├── afxcmn.h
│   │   │   ├── afxcmn.inl
│   │   │   ├── afxcmn2.inl
│   │   │   ├── afxcoll.h
│   │   │   ├── afxcoll.inl
│   │   │   ├── afxcom_.h
│   │   │   ├── afxconv.h
│   │   │   ├── afxctl.h
│   │   │   ├── afxctl.inl
│   │   │   ├── afxctl.rc
│   │   │   ├── afxcview.h
│   │   │   ├── afxcview.inl
│   │   │   ├── afxdao.h
│   │   │   ├── afxdao.inl
│   │   │   ├── afxdb.h
│   │   │   ├── afxdb.inl
│   │   │   ├── afxdb.rc
│   │   │   ├── afxdb_.h
│   │   │   ├── afxdd_.h
│   │   │   ├── afxdisp.h
│   │   │   ├── afxdlgs.h
│   │   │   ├── afxdlgs.inl
│   │   │   ├── afxdll_.h
│   │   │   ├── afxdllx.h
│   │   │   ├── afxdocob.h
│   │   │   ├── afxdtctl.h
│   │   │   ├── afxdtctl.inl
│   │   │   ├── afxext.h
│   │   │   ├── afxext.inl
│   │   │   ├── afxhelp.hm
│   │   │   ├── afxhtml.h
│   │   │   ├── afxhtml.inl
│   │   │   ├── afxinet.h
│   │   │   ├── afxinet.inl
│   │   │   ├── afxisapi.h
│   │   │   ├── afxisapi.inl
│   │   │   ├── afxisapi.rc
│   │   │   ├── afxmsg_.h
│   │   │   ├── afxmt.h
│   │   │   ├── afxmt.inl
│   │   │   ├── afxodlgs.h
│   │   │   ├── afxole.h
│   │   │   ├── afxole.inl
│   │   │   ├── afxolecl.rc
│   │   │   ├── afxoledb.h
│   │   │   ├── afxolesv.rc
│   │   │   ├── afxplex_.h
│   │   │   ├── afxprint.rc
│   │   │   ├── afxpriv.h
│   │   │   ├── afxpriv2.h
│   │   │   ├── afxprntx.h
│   │   │   ├── afxres.h
│   │   │   ├── afxres.rc
│   │   │   ├── afxrich.h
│   │   │   ├── afxrich.inl
│   │   │   ├── afxsock.h
│   │   │   ├── afxsock.inl
│   │   │   ├── afxstat_.h
│   │   │   ├── afxtempl.h
│   │   │   ├── afxtls_.h
│   │   │   ├── afxv_cfg.h
│   │   │   ├── afxv_cpu.h
│   │   │   ├── afxv_dll.h
│   │   │   ├── afxv_mac.h
│   │   │   ├── afxv_w32.h
│   │   │   ├── afxver_.h
│   │   │   ├── afxwin.h
│   │   │   ├── afxwin1.inl
│   │   │   ├── afxwin2.inl
│   │   │   ├── atlconv.h
│   │   │   ├── atldef.h
│   │   │   ├── datapath.h
│   │   │   ├── dlgprnt2.cpp
│   │   │   ├── idispids.h
│   │   │   ├── mfcsamps.mak
│   │   │   ├── mssccprj.scc
│   │   │   └── winres.h
│   │   ├── posix/
│   │   │   ├── sys/
│   │   │   │   ├── errno.h
│   │   │   │   ├── stat.h
│   │   │   │   ├── times.h
│   │   │   │   ├── types.h
│   │   │   │   ├── utsname.h
│   │   │   │   └── wait.h
│   │   │   ├── dirent.h
│   │   │   ├── errno.h
│   │   │   ├── fcntl.h
│   │   │   ├── grp.h
│   │   │   ├── pwd.h
│   │   │   ├── setjmp.h
│   │   │   ├── signal.h
│   │   │   ├── tar.h
│   │   │   ├── termios.h
│   │   │   ├── types.h
│   │   │   ├── unistd.h
│   │   │   └── utime.h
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
│   │   ├── wtl10/
│   │   │   ├── atlapp.h
│   │   │   ├── atlcrack.h
│   │   │   ├── atlctrls.h
│   │   │   ├── atlctrlw.h
│   │   │   ├── atlctrlx.h
│   │   │   ├── atlddx.h
│   │   │   ├── atldlgs.h
│   │   │   ├── atlframe.h
│   │   │   ├── atlgdi.h
│   │   │   ├── atlmisc.h
│   │   │   ├── atlprint.h
│   │   │   ├── atlres.h
│   │   │   ├── atlscrl.h
│   │   │   ├── atlsplit.h
│   │   │   └── atluser.h
│   │   ├── 1394wmi.h
│   │   ├── 386align.tab
│   │   ├── accctrl.h
│   │   ├── accprov.h
│   │   ├── aclapi.h
│   │   ├── aclui.h
│   │   ├── actiondef.h
│   │   ├── activaut.h
│   │   ├── activaut.idl
│   │   ├── activdbg.h
│   │   ├── activdbg.idl
│   │   ├── activeds.h
│   │   ├── activscp.h
│   │   ├── activscp.idl
│   │   ├── adc.h
│   │   ├── admex.h
│   │   ├── adoctint.h
│   │   ├── adodef.h
│   │   ├── adogpool.h
│   │   ├── adoguidpool.h
│   │   ├── adoguids.h
│   │   ├── adoid.h
│   │   ├── adoint.h
│   │   ├── adojet.h
│   │   ├── adojet.idl
│   │   ├── adomd.h
│   │   ├── adomd.idl
│   │   ├── adptif.h
│   │   ├── adsdb.h
│   │   ├── adserr.h
│   │   ├── adshlp.h
│   │   ├── adsiid.h
│   │   ├── adsnms.h
│   │   ├── adsprop.h
│   │   ├── adssts.h
│   │   ├── adtgen.h
│   │   ├── advpub.h
│   │   ├── af_irda.h
│   │   ├── alertapi.h
│   │   ├── alg.h
│   │   ├── alg.idl
│   │   ├── align.h
│   │   ├── align.hxx
│   │   ├── allerror.h
│   │   ├── alphalgn.tab
│   │   ├── alphaops.h
│   │   ├── alpharef.h
│   │   ├── alphxcpt.tab
│   │   ├── amrtpdmx.h
│   │   ├── amstream.h
│   │   ├── amstream.idl
│   │   ├── amtvuids.h
│   │   ├── appman.h
│   │   ├── appmgmt.h
│   │   ├── appregdef.h
│   │   ├── asferr.h
│   │   ├── asn1code.h
│   │   ├── asn1hdr.h
│   │   ├── asn1util.h
│   │   ├── assert.hxx
│   │   ├── atacct.h
│   │   ├── atalkwsh.h
│   │   ├── atsvc.h
│   │   ├── atsvcinc.h
│   │   ├── austream.h
│   │   ├── austream.idl
│   │   ├── authif.h
│   │   ├── authz.h
│   │   ├── autodiscovery.h
│   │   ├── autodiscovery.idl
│   │   ├── autoenr.h
│   │   ├── avifmt.h
│   │   ├── axcore.idl
│   │   ├── axextend.idl
│   │   ├── basetsd.h
│   │   ├── basetsd.idl
│   │   ├── basetyps.h
│   │   ├── batclass.h
│   │   ├── bdaiface.h
│   │   ├── bdaiface.idl
│   │   ├── bdatif.h
│   │   ├── bdatif.idl
│   │   ├── bh.h
│   │   ├── bidispl.h
│   │   ├── bits.h
│   │   ├── bits.idl
│   │   ├── bits1_5.h
│   │   ├── bits1_5.idl
│   │   ├── bitsmsg.h
│   │   ├── blberr.h
│   │   ├── boot98f.h
│   │   ├── boot98f2.h
│   │   ├── boot98n.h
│   │   ├── bootefs.h
│   │   ├── bootetfs.h
│   │   ├── bootf32.h
│   │   ├── bootfat.h
│   │   ├── bootmbr.h
│   │   ├── bootntfs.h
│   │   ├── bugcodes.dbg
│   │   ├── bugcodes.h
│   │   ├── byteordr.hxx
│   │   ├── caiseapi.h
│   │   ├── callback.h
│   │   ├── callconv.inc
│   │   ├── callobj.h
│   │   ├── callobj.idl
│   │   ├── capi.h
│   │   ├── capicom.h
│   │   ├── cderr.h
│   │   ├── cdlink.hxx
│   │   ├── cdosys.h
│   │   ├── cdosys_i.c
│   │   ├── cdosyserr.h
│   │   ├── cdosysstr.h
│   │   ├── certadm.h
│   │   ├── certbase.h
│   │   ├── certbcli.h
│   │   ├── certca.h
│   │   ├── certcli.h
│   │   ├── certdb.h
│   │   ├── certenc.h
│   │   ├── certexit.h
│   │   ├── certexit.idl
│   │   ├── certif.h
│   │   ├── certmap.h
│   │   ├── certmod.h
│   │   ├── certmod.idl
│   │   ├── certpol.h
│   │   ├── certpol.idl
│   │   ├── certrpc.h
│   │   ├── certsrv.h
│   │   ├── certsrvd.h
│   │   ├── certview.h
│   │   ├── cfg.h
│   │   ├── cfgmgr32.h
│   │   ├── cguid.h
│   │   ├── chanmgr.h
│   │   ├── chanmgr.idl
│   │   ├── chptrarr.h
│   │   ├── chstrarr.h
│   │   ├── chstring.h
│   │   ├── cierror.h
│   │   ├── ciintf.h
│   │   ├── ciodm.h
│   │   ├── ciscan.h
│   │   ├── cisvc.hxx
│   │   ├── cladmwiz.h
│   │   ├── cladmwiz.idl
│   │   ├── cleandrm.h
│   │   ├── cluadmex.h
│   │   ├── cluadmex.idl
│   │   ├── clusapi.h
│   │   ├── cluscfgguids.h
│   │   ├── cluscfgserver.h
│   │   ├── cluscfgserver.idl
│   │   ├── cluscfgwizard.h
│   │   ├── cluscfgwizard.idl
│   │   ├── cluster.h
│   │   ├── cmdtree.h
│   │   ├── cmnquery.h
│   │   ├── cobjps.h
│   │   ├── coguid.h
│   │   ├── collect.h
│   │   ├── color.dlg
│   │   ├── colordlg.h
│   │   ├── comadmin.h
│   │   ├── comadmin.idl
│   │   ├── comcat.h
│   │   ├── comcat.idl
│   │   ├── comdef.h
│   │   ├── comip.h
│   │   ├── commctrl.h
│   │   ├── commctrl.rh
│   │   ├── commdlg.h
│   │   ├── common.ver
│   │   ├── commoncontrols.h
│   │   ├── commoncontrols.idl
│   │   ├── comsvcs.h
│   │   ├── comutil.h
│   │   ├── confpriv.h
│   │   ├── confpriv.idl
│   │   ├── control.h
│   │   ├── control.odl
│   │   ├── correg.h
│   │   ├── cpl.h
│   │   ├── cplext.h
│   │   ├── crmcompensator.h
│   │   ├── crmformat.h
│   │   ├── crmlogcontrol.h
│   │   ├── crmmonitor.h
│   │   ├── cryptdlg.h
│   │   ├── cryptuiapi.h
│   │   ├── cspdk.h
│   │   ├── ctffunc.h
│   │   ├── ctffunc.idl
│   │   ├── ctfspui.h
│   │   ├── ctfspui.idl
│   │   ├── ctfutb.h
│   │   ├── ctfutb.idl
│   │   ├── ctl3d.h
│   │   ├── ctxtcall.h
│   │   ├── ctxtcall.idl
│   │   ├── custcntl.h
│   │   ├── customaw.h
│   │   ├── d3d.h
│   │   ├── d3d8.h
│   │   ├── d3d8caps.h
│   │   ├── d3d8types.h
│   │   ├── d3dcaps.h
│   │   ├── d3drm.h
│   │   ├── d3drmdef.h
│   │   ├── d3drmobj.h
│   │   ├── d3drmvis.h
│   │   ├── d3drmwin.h
│   │   ├── d3dtypes.h
│   │   ├── d3dvec.inl
│   │   ├── d3dx.h
│   │   ├── d3dx8.h
│   │   ├── d3dx8core.h
│   │   ├── d3dx8effect.h
│   │   ├── d3dx8math.h
│   │   ├── d3dx8math.inl
│   │   ├── d3dx8mesh.h
│   │   ├── d3dx8shape.h
│   │   ├── d3dx8tex.h
│   │   ├── d3dxcore.h
│   │   ├── d3dxerr.h
│   │   ├── d3dxmath.h
│   │   ├── d3dxmath.inl
│   │   ├── d3dxshapes.h
│   │   ├── d3dxsprite.h
│   │   ├── d4drvif.h
│   │   ├── d4iface.h
│   │   ├── daerror.h
│   │   ├── danim.h
│   │   ├── danim.idl
│   │   ├── danimid.h
│   │   ├── datime.h
│   │   ├── datime.idl
│   │   ├── datimeid.h
│   │   ├── dbcmdtre.hxx
│   │   ├── dbgeng.h
│   │   ├── dbghelp.h
│   │   ├── dbgprop.h
│   │   ├── dbt.h
│   │   ├── dciddi.h
│   │   ├── dciman.h
│   │   ├── dde.h
│   │   ├── dde.rh
│   │   ├── ddeml.h
│   │   ├── ddkernel.h
│   │   ├── ddraw.h
│   │   ├── ddrawex.h
│   │   ├── ddstream.h
│   │   ├── ddstream.idl
│   │   ├── debnot.h
│   │   ├── debugfmt.h
│   │   ├── delayimp.h
│   │   ├── des.h
│   │   ├── devenum.idl
│   │   ├── devguid.h
│   │   ├── devioctl.h
│   │   ├── dhcpcext.h
│   │   ├── dhcpcsdk.h
│   │   ├── dhcpssdk.h
│   │   ├── diamondc.h
│   │   ├── diamondd.h
│   │   ├── digitalv.h
│   │   ├── dimm.h
│   │   ├── dimm.idl
│   │   ├── dinput.h
│   │   ├── dinputd.h
│   │   ├── disasm.h
│   │   ├── diskguid.h
│   │   ├── dispex.h
│   │   ├── dispex.idl
│   │   ├── dlcapi.h
│   │   ├── dlgs.h
│   │   ├── dlink.hxx
│   │   ├── dllsem.hxx
│   │   ├── dlmgridl.h
│   │   ├── dls1.h
│   │   ├── dls2.h
│   │   ├── dmdls.h
│   │   ├── dmerror.h
│   │   ├── dmksctrl.h
│   │   ├── dmo.h
│   │   ├── dmobase.h
│   │   ├── dmodshow.h
│   │   ├── dmodshow.idl
│   │   ├── dmoreg.h
│   │   ├── dmort.h
│   │   ├── dmplugin.h
│   │   ├── dmrecovr.h
│   │   ├── dmusbuff.h
│   │   ├── dmusicc.h
│   │   ├── dmusicf.h
│   │   ├── dmusici.h
│   │   ├── dmusics.h
│   │   ├── dmusprop.h
│   │   ├── docobj.h
│   │   ├── docobj.idl
│   │   ├── domdid.h
│   │   ├── downloadmgr.h
│   │   ├── downloadmgr.idl
│   │   ├── dpaddr.h
│   │   ├── dplay.h
│   │   ├── dplay8.h
│   │   ├── dplobby.h
│   │   ├── dplobby8.h
│   │   ├── drmexternals.h
│   │   ├── dsadmin.h
│   │   ├── dsclient.h
│   │   ├── dsdmobse.h
│   │   ├── dsetup.h
│   │   ├── dsgetdc.h
│   │   ├── dskquota.h
│   │   ├── dslisten.h
│   │   ├── dslisten.idl
│   │   ├── dsound.h
│   │   ├── dsquery.h
│   │   ├── dsrole.h
│   │   ├── dtbase.cpp
│   │   ├── dtbase.h
│   │   ├── dtccrm.h
│   │   ├── dtchelp.h
│   │   ├── dvdif.idl
│   │   ├── dvoice.h
│   │   ├── dvp.h
│   │   ├── dwnnot.h
│   │   ├── dwnnot.idl
│   │   ├── dx7todx8.h
│   │   ├── dxapi.h
│   │   ├── dxatlpb.h
│   │   ├── dxbounds.h
│   │   ├── dxclrhlp.h
│   │   ├── dxerr8.h
│   │   ├── dxfile.h
│   │   ├── dxhelp3.cpp
│   │   ├── dxhelp3.h
│   │   ├── dxhelper.h
│   │   ├── dxsurfb.cpp
│   │   ├── dxsurfb.h
│   │   ├── dxtdbg.h
│   │   ├── dxterror.h
│   │   ├── dxtguid.c
│   │   ├── dxtmpl.h
│   │   ├── dxtmsft.h
│   │   ├── dxtmsft.idl
│   │   ├── dxtmsft3.h
│   │   ├── dxtmsft3.idl
│   │   ├── dxtmsft3guid.h
│   │   ├── dxtrans.h
│   │   ├── dxtrans.idl
│   │   ├── dxtransp.idl
│   │   ├── dxvector.h
│   │   ├── dyngraph.idl
│   │   ├── elfmsg.h
│   │   ├── emptyvc.h
│   │   ├── emptyvc.idl
│   │   ├── encdec.h
│   │   ├── encdec.idl
│   │   ├── errorrep.h
│   │   ├── ese.h
│   │   ├── esebcli2.h
│   │   ├── esebkmsg.h
│   │   ├── esent.h
│   │   ├── esent97.h
│   │   ├── esent98.h
│   │   ├── etype.h
│   │   ├── eventsys.h
│   │   ├── eventsys.idl
│   │   ├── evntrace.h
│   │   ├── except.hxx
│   │   ├── exchext.h
│   │   ├── exchextx.h
│   │   ├── excppkg.h
│   │   ├── exdisp.h
│   │   ├── exdispid.h
│   │   ├── extsfns.h
│   │   ├── fasttest.inc
│   │   ├── faxcom.h
│   │   ├── faxcom_i.c
│   │   ├── faxcomex.h
│   │   ├── faxcomex_i.c
│   │   ├── faxdev.h
│   │   ├── faxext.h
│   │   ├── faxmmc.h
│   │   ├── faxroute.h
│   │   ├── fci.h
│   │   ├── fdi.h
│   │   ├── feclient.h
│   │   ├── fileopen.dlg
│   │   ├── filter.h
│   │   ├── filterr.h
│   │   ├── filtntfy.h
│   │   ├── findtext.dlg
│   │   ├── fltdefs.h
│   │   ├── font.dlg
│   │   ├── frquery.h
│   │   ├── frsapip.h
│   │   ├── fsciclnt.h
│   │   ├── fsciexps.hxx
│   │   ├── fstream.hxx
│   │   ├── ftapi.h
│   │   ├── ftestkey.mst
│   │   ├── ftestlog.mst
│   │   ├── ftestutl.mst
│   │   ├── ftsiface.h
│   │   ├── fttypes.h
│   │   ├── fwcommon.h
│   │   ├── g711uids.h
│   │   ├── gameport.h
│   │   ├── genlex.h
│   │   ├── getuser.h
│   │   ├── gluon.h
│   │   ├── gpedit.h
│   │   ├── guiddef.h
│   │   ├── h323priv.h
│   │   ├── h323priv.idl
│   │   ├── h323tsp.h
│   │   ├── helpcenterinterfaces.h
│   │   ├── helpserviceinterfaces.h
│   │   ├── hidclass.h
│   │   ├── hidpddi.h
│   │   ├── hidpi.h
│   │   ├── hidsdi.h
│   │   ├── hidusage.h
│   │   ├── hlguids.h
│   │   ├── hliface.h
│   │   ├── hliface.idl
│   │   ├── hlink.h
│   │   ├── hlink.idl
│   │   ├── hlinkez.h
│   │   ├── htiface.h
│   │   ├── htiface.idl
│   │   ├── htiframe.h
│   │   ├── htiframe.idl
│   │   ├── htmlfilter.h
│   │   ├── htmlfilter.idl
│   │   ├── htmlguid.h
│   │   ├── htmlhelp.h
│   │   ├── httpext.h
│   │   ├── httpfilt.h
│   │   ├── httprequest.idl
│   │   ├── httprequestid.h
│   │   ├── hwevhndlr.h
│   │   ├── i2cgpio.h
│   │   ├── i2osmi.h
│   │   ├── ia64inst.h
│   │   ├── ia64reg.h
│   │   ├── iaapi.h
│   │   ├── iaccess.acf
│   │   ├── iaccess.h
│   │   ├── iaccess.idl
│   │   ├── iadmext.h
│   │   ├── iadmw.h
│   │   ├── iads.h
│   │   ├── icm.h
│   │   ├── icmpapi.h
│   │   ├── icmui.dlg
│   │   ├── icomponentauthenticate.idl
│   │   ├── icrsint.h
│   │   ├── icwcfg.h
│   │   ├── idispids.h
│   │   ├── iedial.h
│   │   ├── iedial.idl
│   │   ├── iehelpid.h
│   │   ├── iert.h
│   │   ├── ieverp.h
│   │   ├── iextag.h
│   │   ├── iextag.idl
│   │   ├── ifguid.h
│   │   ├── ih26xcd.h
│   │   ├── ih26xcd.idl
│   │   ├── iimgctx.h
│   │   ├── iiscnfg.h
│   │   ├── ilogobj.hxx
│   │   ├── imagehlp.h
│   │   ├── imapi.h
│   │   ├── imapierror.h
│   │   ├── ime.h
│   │   ├── imessage.h
│   │   ├── imgutil.h
│   │   ├── imgutil.idl
│   │   ├── imm.h
│   │   ├── immact.h
│   │   ├── immact.idl
│   │   ├── imnact.h
│   │   ├── imnact.idl
│   │   ├── imnxport.h
│   │   ├── imnxport.idl
│   │   ├── indicml.h
│   │   ├── inethelp.h
│   │   ├── inetmsg.h
│   │   ├── inetreg.h
│   │   ├── inetsdk.h
│   │   ├── inetsdk.idl
│   │   ├── infstr.h
│   │   ├── initguid.h
│   │   ├── inseng.h
│   │   ├── instance.h
│   │   ├── intshcut.h
│   │   ├── ioevent.h
│   │   ├── ipexport.h
│   │   ├── iphlpapi.h
│   │   ├── ipifcons.h
│   │   ├── ipinfoid.h
│   │   ├── ipmontr.h
│   │   ├── ipmsp.h
│   │   ├── ipmsp.idl
│   │   ├── ipnatapi.h
│   │   ├── iprtrmib.h
│   │   ├── iptypes.h
│   │   ├── ipxconst.h
│   │   ├── ipxmontr.h
│   │   ├── ipxrip.h
│   │   ├── ipxrtdef.h
│   │   ├── ipxsap.h
│   │   ├── ipxtfflt.h
│   │   ├── irtprph.h
│   │   ├── irtpsph.h
│   │   ├── irtranp.h
│   │   ├── isguids.h
│   │   ├── ismapi.h
│   │   ├── issper16.h
│   │   ├── issperr.h
│   │   ├── isvbop.h
│   │   ├── isvbop.inc
│   │   ├── isysmon.h
│   │   ├── iwamreg.h
│   │   ├── jetoledb.h
│   │   ├── jetoledb.idl
│   │   ├── jobexec.h
│   │   ├── kcom.h
│   │   ├── kerbcon.h
│   │   ├── kerberos.h
│   │   ├── key.c
│   │   ├── key.h
│   │   ├── ks.h
│   │   ├── ks386.inc
│   │   ├── ksalpha.h
│   │   ├── ksamd64.inc
│   │   ├── ksdebug.h
│   │   ├── ksguid.h
│   │   ├── ksi.h
│   │   ├── ksia64.h
│   │   ├── ksmedia.h
│   │   ├── kspalpha.h
│   │   ├── kspaxp64.h
│   │   ├── ksproxy.h
│   │   ├── ksuuids.h
│   │   ├── kxalpha.h
│   │   ├── kxamd64.inc
│   │   ├── kxia64.h
│   │   ├── lendian.hpp
│   │   ├── linkdata.hxx
│   │   ├── linkinfo.h
│   │   ├── lm.h
│   │   ├── lmaccess.h
│   │   ├── lmalert.h
│   │   ├── lmapibuf.h
│   │   ├── lmat.h
│   │   ├── lmaudit.h
│   │   ├── lmbrowsr.h
│   │   ├── lmchdev.h
│   │   ├── lmconfig.h
│   │   ├── lmcons.h
│   │   ├── lmdfs.h
│   │   ├── lmerr.h
│   │   ├── lmerrlog.h
│   │   ├── lmjoin.h
│   │   ├── lmmsg.h
│   │   ├── lmremutl.h
│   │   ├── lmrepl.h
│   │   ├── lmrpl.h
│   │   ├── lmserver.h
│   │   ├── lmshare.h
│   │   ├── lmsname.h
│   │   ├── lmstats.h
│   │   ├── lmsvc.h
│   │   ├── lmuse.h
│   │   ├── lmuseflg.h
│   │   ├── lmwksta.h
│   │   ├── loadperf.h
│   │   ├── lpmapi.h
│   │   ├── lrpcmon.h
│   │   ├── lzexpand.h
│   │   ├── macfile.h
│   │   ├── macwin32.h
│   │   ├── madcapcl.h
│   │   ├── mapi.h
│   │   ├── mapicode.h
│   │   ├── mapidbg.h
│   │   ├── mapidefs.h
│   │   ├── mapiform.h
│   │   ├── mapiguid.h
│   │   ├── mapinls.h
│   │   ├── mapispi.h
│   │   ├── mapitags.h
│   │   ├── mapiutil.h
│   │   ├── mapival.h
│   │   ├── mapiwin.h
│   │   ├── mapiwz.h
│   │   ├── mapix.h
│   │   ├── marqinfo.h
│   │   ├── mce.h
│   │   ├── mciavi.h
│   │   ├── mcx.h
│   │   ├── mdcommsg.h
│   │   ├── mddefw.h
│   │   ├── mdhcp.h
│   │   ├── mdmsg.h
│   │   ├── mediabuf.h
│   │   ├── mediaerr.h
│   │   ├── mediaobj.h
│   │   ├── mediaobj.idl
│   │   ├── medparam.h
│   │   ├── medparam.idl
│   │   ├── memdeser.hxx
│   │   ├── memser.hxx
│   │   ├── methodco.h
│   │   ├── mgm.h
│   │   ├── mgmtapi.h
│   │   ├── midles.h
│   │   ├── mimedisp.h
│   │   ├── mimeedit.h
│   │   ├── mimeedit.idl
│   │   ├── mimeinfo.h
│   │   ├── mimeinfo.idl
│   │   ├── mimeole.h
│   │   ├── mimeole.idl
│   │   ├── mipsalgn.tab
│   │   ├── mipsinst.h
│   │   ├── mipsxcpt.tab
│   │   ├── mixflter.h
│   │   ├── mlang.h
│   │   ├── mlang.idl
│   │   ├── mmc.h
│   │   ├── mmc.idl
│   │   ├── mmcobj.h
│   │   ├── mmcobj.idl
│   │   ├── mmddk.h
│   │   ├── mmreg.h
│   │   ├── mmstream.h
│   │   ├── mmstream.idl
│   │   ├── mmsystem.h
│   │   ├── mobsync.h
│   │   ├── mobsync.idl
│   │   ├── mobsyncp.h
│   │   ├── mobsyncp.idl
│   │   ├── mountmgr.h
│   │   ├── mparser.h
│   │   ├── mprapi.h
│   │   ├── mprerror.h
│   │   ├── mq.h
│   │   ├── mqmail.h
│   │   ├── mqoai.h
│   │   ├── msaa.h
│   │   ├── msaatext.h
│   │   ├── msaatext.idl
│   │   ├── msacm.h
│   │   ├── msacmdlg.dlg
│   │   ├── msacmdlg.h
│   │   ├── msacmdrv.h
│   │   ├── msado15.h
│   │   ├── msado15.idl
│   │   ├── msaudite.h
│   │   ├── mscat.h
│   │   ├── mschapp.h
│   │   ├── msclus.h
│   │   ├── msclus.idl
│   │   ├── mscoree.h
│   │   ├── msctf.h
│   │   ├── msctf.idl
│   │   ├── msdadc.h
│   │   ├── msdaguid.h
│   │   ├── msdaora.h
│   │   ├── msdaosp.h
│   │   ├── msdasc.h
│   │   ├── msdasql.h
│   │   ├── msdatsrc.h
│   │   ├── msdatt.h
│   │   ├── msdshape.h
│   │   ├── mshtmcid.h
│   │   ├── mshtmdid.h
│   │   ├── mshtmhst.h
│   │   ├── mshtmhst.idl
│   │   ├── mshtml.h
│   │   ├── mshtml.idl
│   │   ├── mshtmlc.h
│   │   ├── msi.h
│   │   ├── msidefs.h
│   │   ├── msiehost.h
│   │   ├── msimdb.h
│   │   ├── msiquery.h
│   │   ├── msjetoledb.h
│   │   ├── msluguid.h
│   │   ├── msnotify.h
│   │   ├── msnotify.idl
│   │   ├── msoav.h
│   │   ├── msobjs.h
│   │   ├── msoeapi.h
│   │   ├── msoeapi.idl
│   │   ├── msp.h
│   │   ├── msp.idl
│   │   ├── mspab.h
│   │   ├── mspaddr.h
│   │   ├── mspbase.h
│   │   ├── mspcall.h
│   │   ├── mspcoll.h
│   │   ├── mspenum.h
│   │   ├── msplog.h
│   │   ├── msports.h
│   │   ├── mspst.h
│   │   ├── mspstrm.h
│   │   ├── mspterm.h
│   │   ├── mspthrd.h
│   │   ├── msptrmac.h
│   │   ├── msptrmar.h
│   │   ├── msptrmvc.h
│   │   ├── msputils.h
│   │   ├── msremote.h
│   │   ├── mssign32.h
│   │   ├── mssip.h
│   │   ├── msstkppg.h
│   │   ├── mstask.h
│   │   ├── mstcpip.h
│   │   ├── msterr.h
│   │   ├── mstest.inc
│   │   ├── mstime.h
│   │   ├── mstime.idl
│   │   ├── mstimeid.h
│   │   ├── mstvca.h
│   │   ├── mstvca.idl
│   │   ├── mstve.h
│   │   ├── mstve.idl
│   │   ├── mstvgs.idl
│   │   ├── msvidctl.h
│   │   ├── msvidctl.idl
│   │   ├── msviddrv.h
│   │   ├── mswmdm.h
│   │   ├── mswmdm_i.c
│   │   ├── mswsock.h
│   │   ├── msxml.h
│   │   ├── msxml.idl
│   │   ├── msxml2.h
│   │   ├── msxml2did.h
│   │   ├── msxmldid.h
│   │   ├── mtsadmin.h
│   │   ├── mtsadmin_i.c
│   │   ├── mtsevents.h
│   │   ├── mtsgrp.h
│   │   ├── mtx.h
│   │   ├── mtxadmin.h
│   │   ├── mtxadmin_i.c
│   │   ├── mtxattr.h
│   │   ├── mtxdm.h
│   │   ├── multimon.h
│   │   ├── napmmc.h
│   │   ├── napmmc_i.c
│   │   ├── nativcom.h
│   │   ├── native.h
│   │   ├── natupnp.h
│   │   ├── natupnp.idl
│   │   ├── nb30.h
│   │   ├── nddeapi.h
│   │   ├── nddesec.h
│   │   ├── ndisguid.h
│   │   ├── ndr64types.h
│   │   ├── negossp.h
│   │   ├── netcfgn.h
│   │   ├── netcfgn.idl
│   │   ├── netcfgx.h
│   │   ├── netcfgx.idl
│   │   ├── netcon.h
│   │   ├── netcon.idl
│   │   ├── netevent.dbg
│   │   ├── netevent.h
│   │   ├── netmon.h
│   │   ├── netsh.h
│   │   ├── nettypes.h
│   │   ├── newat.h
│   │   ├── newdev.h
│   │   ├── nhapi.h
│   │   ├── nminsert.h
│   │   ├── nmsupp.h
│   │   ├── notftn.h
│   │   ├── notftn.idl
│   │   ├── npapi.h
│   │   ├── nserror.h
│   │   ├── nspapi.h
│   │   ├── nspapip.h
│   │   ├── nt.h
│   │   ├── nt_vdd.h
│   │   ├── ntagp.h
│   │   ├── ntalpha.h
│   │   ├── ntamd64.h
│   │   ├── ntapmsdk.h
│   │   ├── ntconfig.h
│   │   ├── ntcsrdll.h
│   │   ├── ntcsrmsg.h
│   │   ├── ntcsrsrv.h
│   │   ├── ntdd1394.h
│   │   ├── ntdd8042.h
│   │   ├── ntddapmt.h
│   │   ├── ntddaux.h
│   │   ├── ntddbeep.h
│   │   ├── ntddbrow.h
│   │   ├── ntddcdrm.h
│   │   ├── ntddcdvd.h
│   │   ├── ntddchgr.h
│   │   ├── ntdddisk.h
│   │   ├── ntdddlc.h
│   │   ├── ntddfs.h
│   │   ├── ntddft.h
│   │   ├── ntddft2.h
│   │   ├── ntddjoy.h
│   │   ├── ntddkbd.h
│   │   ├── ntddksec.h
│   │   ├── ntddmidi.h
│   │   ├── ntddmix.h
│   │   ├── ntddmmc.h
│   │   ├── ntddmodm.h
│   │   ├── ntddmou.h
│   │   ├── ntddmup.h
│   │   ├── ntddndis.h
│   │   ├── ntddnfs.h
│   │   ├── ntddnpfs.h
│   │   ├── ntddnull.h
│   │   ├── ntddpar.h
│   │   ├── ntddpcm.h
│   │   ├── ntddppdt.h
│   │   ├── ntddpsch.h
│   │   ├── ntddramd.h
│   │   ├── ntddrdr.h
│   │   ├── ntddredb.h
│   │   ├── ntddsbp2.h
│   │   ├── ntddscsi.h
│   │   ├── ntddser.h
│   │   ├── ntddsjoy.h
│   │   ├── ntddsnd.h
│   │   ├── ntddstor.h
│   │   ├── ntddstrm.h
│   │   ├── ntddtape.h
│   │   ├── ntddtdi.h
│   │   ├── ntddtime.h
│   │   ├── ntddtx.h
│   │   ├── ntddvdeo.h
│   │   ├── ntddvdsk.h
│   │   ├── ntddvol.h
│   │   ├── ntddwave.h
│   │   ├── ntdef.h
│   │   ├── ntdsapi.h
│   │   ├── ntdsbcli.h
│   │   ├── ntdsbmsg.h
│   │   ├── ntdskreg.h
│   │   ├── ntelfapi.h
│   │   ├── ntexapi.dbg
│   │   ├── ntexapi.h
│   │   ├── ntfsprop.h
│   │   ├── nti386.h
│   │   ├── ntia64.h
│   │   ├── ntimage.h
│   │   ├── ntioapi.h
│   │   ├── ntiolog.h
│   │   ├── ntiologc.h
│   │   ├── ntkeapi.h
│   │   ├── ntldap.h
│   │   ├── ntldr.h
│   │   ├── ntlmsp.h
│   │   ├── ntlpcapi.h
│   │   ├── ntlsa.h
│   │   ├── ntlsapi.h
│   │   ├── ntmips.h
│   │   ├── ntmmapi.h
│   │   ├── ntmppc.h
│   │   ├── ntmsapi.h
│   │   ├── ntmsmli.h
│   │   ├── ntmsv1_0.h
│   │   ├── ntnls.h
│   │   ├── ntobapi.h
│   │   ├── ntpnpapi.h
│   │   ├── ntpoapi.h
│   │   ├── ntppc.h
│   │   ├── ntprfctr.h
│   │   ├── ntpsapi.h
│   │   ├── ntquery.h
│   │   ├── ntregapi.h
│   │   ├── ntrtl.h
│   │   ├── ntrtlpath.h
│   │   ├── ntrtlstringandbuffer.h
│   │   ├── ntsam.h
│   │   ├── ntsdexts.h
│   │   ├── ntseapi.h
│   │   ├── ntsecapi.h
│   │   ├── ntsecpkg.h
│   │   ├── ntsm.h
│   │   ├── ntstatus.h
│   │   ├── nturtl.h
│   │   ├── ntverp.h
│   │   ├── ntxcapi.h
│   │   ├── nxalpha.h
│   │   ├── nxamd64.h
│   │   ├── nxi386.h
│   │   ├── nxia64.h
│   │   ├── oaidl.acf
│   │   ├── oaidl.h
│   │   ├── oaidl.idl
│   │   ├── obase.h
│   │   ├── obase.idl
│   │   ├── objbase.h
│   │   ├── objerror.h
│   │   ├── objidl.h
│   │   ├── objidl.idl
│   │   ├── objpath.h
│   │   ├── objsafe.h
│   │   ├── objsafe.idl
│   │   ├── objsel.h
│   │   ├── ocidl.acf
│   │   ├── ocidl.h
│   │   ├── ocidl.idl
│   │   ├── ocmanage.h
│   │   ├── ocmm.h
│   │   ├── ocmm.idl
│   │   ├── odbcinst.h
│   │   ├── odbcss.h
│   │   ├── oemupgex.h
│   │   ├── ole.h
│   │   ├── ole2.h
│   │   ├── ole2anac.h
│   │   ├── ole2dbg.h
│   │   ├── ole2ver.h
│   │   ├── oleacc.h
│   │   ├── oleacc.idl
│   │   ├── oleauto.h
│   │   ├── olectl.h
│   │   ├── oledb.h
│   │   ├── oledbdep.h
│   │   ├── oledberr.h
│   │   ├── oledbguid.h
│   │   ├── oledbjvs.inc
│   │   ├── oledbtyp.h
│   │   ├── oledbvbs.inc
│   │   ├── oledlg.dlg
│   │   ├── oledlg.h
│   │   ├── oleext.h
│   │   ├── oleguid.h
│   │   ├── oleidl.h
│   │   ├── oleidl.idl
│   │   ├── oletx2xa.h
│   │   ├── omscript.h
│   │   ├── omscript.idl
│   │   ├── opathlex.h
│   │   ├── optary.h
│   │   ├── optary.idl
│   │   ├── ossber.h
│   │   ├── ossdll.h
│   │   ├── ossglobl.h
│   │   ├── ossmmgmt.h
│   │   ├── ossper.h
│   │   ├── osstrace.h
│   │   ├── otrack.hxx
│   │   ├── packoff.h
│   │   ├── packon.h
│   │   ├── parser.h
│   │   ├── parttype.h
│   │   ├── patchapi.h
│   │   ├── patchbc.h
│   │   ├── pbagex.h
│   │   ├── pbagex.idl
│   │   ├── pcrt32.h
│   │   ├── pdh.h
│   │   ├── pdhmsg.h
│   │   ├── pdlgguid.h
│   │   ├── pebteb.h
│   │   ├── penwin.h
│   │   ├── perfsnap.hxx
│   │   ├── perftags.h
│   │   ├── perhist.h
│   │   ├── perhist.idl
│   │   ├── permdlg.h
│   │   ├── permdlg.idl
│   │   ├── persist.h
│   │   ├── pkgguid.h
│   │   ├── pkgmgr.h
│   │   ├── plan16.h
│   │   ├── plan32.h
│   │   ├── platform.h
│   │   ├── playlist.h
│   │   ├── pngfilt.h
│   │   ├── poclass.h
│   │   ├── polarity.h
│   │   ├── poppack.h
│   │   ├── port1632.h
│   │   ├── powrprof.h
│   │   ├── ppcalign.tab
│   │   ├── ppcinst.h
│   │   ├── ppcxcpt.tab
│   │   ├── prgsnk.h
│   │   ├── prgsnk.idl
│   │   ├── prnsetup.dlg
│   │   ├── profinfo.h
│   │   ├── propapi.h
│   │   ├── propidl.h
│   │   ├── propidl.idl
│   │   ├── propset.h
│   │   ├── propstm.hxx
│   │   ├── propvar.h
│   │   ├── provexce.h
│   │   ├── provider.h
│   │   ├── prsht.h
│   │   ├── prsht.idl
│   │   ├── psapi.h
│   │   ├── pshpack1.h
│   │   ├── pshpack2.h
│   │   ├── pshpack4.h
│   │   ├── pshpack8.h
│   │   ├── pshpck16.h
│   │   ├── pstore.h
│   │   ├── ptypes16.h
│   │   ├── ptypes32.h
│   │   ├── pwin16.h
│   │   ├── pwin32.h
│   │   ├── qedit.h
│   │   ├── qedit.idl
│   │   ├── qedit_i.c
│   │   ├── qos.h
│   │   ├── qosname.h
│   │   ├── qospol.h
│   │   ├── qossp.h
│   │   ├── query.h
│   │   ├── ras.h
│   │   ├── rasdlg.h
│   │   ├── raseapif.h
│   │   ├── raserror.h
│   │   ├── rassapi.h
│   │   ├── rasshost.h
│   │   ├── ratings.h
│   │   ├── ratingsp.idl
│   │   ├── reason.h
│   │   ├── recalc.h
│   │   ├── recalc.idl
│   │   ├── recguids.h
│   │   ├── reconcil.h
│   │   ├── refptrco.h
│   │   ├── regapix.h
│   │   ├── regbag.h
│   │   ├── regbag.idl
│   │   ├── regia64.h
│   │   ├── regstr.h
│   │   ├── rend.h
│   │   ├── rend.idl
│   │   ├── replapi.h
│   │   ├── resapi.h
│   │   ├── resource.hxx
│   │   ├── restrict.hxx
│   │   ├── richedit.h
│   │   ├── richole.h
│   │   ├── rkeysvcc.h
│   │   ├── rmxfguid.h
│   │   ├── rmxftmpl.h
│   │   ├── rnderr.h
│   │   ├── routprot.h
│   │   ├── rowpos.h
│   │   ├── rpc.h
│   │   ├── rpcasync.h
│   │   ├── rpcdce.h
│   │   ├── rpcdcep.h
│   │   ├── rpcndr.h
│   │   ├── rpcnsi.h
│   │   ├── rpcnsip.h
│   │   ├── rpcnterr.h
│   │   ├── rpcproxy.h
│   │   ├── rpcssl.h
│   │   ├── rpcwdt.h
│   │   ├── rrascfg.h
│   │   ├── rrascfg.idl
│   │   ├── rrasui.h
│   │   ├── rtccore.h
│   │   ├── rtccore.idl
│   │   ├── rtcerr.h
│   │   ├── rtinfo.h
│   │   ├── rtm.h
│   │   ├── rtmv2.h
│   │   ├── rtutils.h
│   │   ├── sac.h
│   │   ├── safeboot.h
│   │   ├── safeocx.h
│   │   ├── safeocx.idl
│   │   ├── safepnt.hxx
│   │   ├── sapi.h
│   │   ├── sapi.idl
│   │   ├── sapiaut.idl
│   │   ├── sapiddk.h
│   │   ├── sapiddk.idl
│   │   ├── sasecrpc.h
│   │   ├── sbe.h
│   │   ├── sbe.idl
│   │   ├── scarderr.h
│   │   ├── scclient.h
│   │   ├── sceattch.h
│   │   ├── scesvc.h
│   │   ├── schannel.h
│   │   ├── schedule.h
│   │   ├── schemadef.h
│   │   ├── schnlsp.h
│   │   ├── scode.h
│   │   ├── scrnsave.h
│   │   ├── scrptids.h
│   │   ├── scserver.h
│   │   ├── sddl.h
│   │   ├── sdoias.h
│   │   ├── sdoias.idl
│   │   ├── sdpblb.h
│   │   ├── sdperr.h
│   │   ├── secdes.hxx
│   │   ├── secext.h
│   │   ├── secobjs.h
│   │   ├── secpkg.h
│   │   ├── secpri.h
│   │   ├── security.h
│   │   ├── sedapi.h
│   │   ├── segment.h
│   │   ├── segment.idl
│   │   ├── sem.hxx
│   │   ├── sem32.hxx
│   │   ├── sens.h
│   │   ├── sensapi.h
│   │   ├── sensevts.h
│   │   ├── sensevts.idl
│   │   ├── servprov.h
│   │   ├── servprov.idl
│   │   ├── setupapi.h
│   │   ├── setupbat.h
│   │   ├── setupxrc.h
│   │   ├── sfc.h
│   │   ├── sha.h
│   │   ├── shappmgr.h
│   │   ├── shappmgr.idl
│   │   ├── shdispid.h
│   │   ├── shellapi.h
│   │   ├── shfolder.h
│   │   ├── shhelper.h
│   │   ├── shhelper.idl
│   │   ├── shldisp.h
│   │   ├── shldisp.idl
│   │   ├── shlguid.h
│   │   ├── shlobj.h
│   │   ├── shlwapi.h
│   │   ├── shobjidl.h
│   │   ├── shobjidl.idl
│   │   ├── shtypes.h
│   │   ├── shtypes.idl
│   │   ├── sifmt.h
│   │   ├── sift.hxx
│   │   ├── simpdata.h
│   │   ├── sipbase.h
│   │   ├── sisbkup.h
│   │   ├── snmp.h
│   │   ├── softpub.h
│   │   ├── spcollec.h
│   │   ├── spddkhlp.h
│   │   ├── spdebug.h
│   │   ├── sperror.h
│   │   ├── speventq.h
│   │   ├── sphelper.h
│   │   ├── sporder.h
│   │   ├── spseal.h
│   │   ├── spuihelp.h
│   │   ├── sql.h
│   │   ├── sql_1.h
│   │   ├── sqlext.h
│   │   ├── sqloledb.h
│   │   ├── sqltypes.h
│   │   ├── sqlucode.h
│   │   ├── srrestoreptapi.h
│   │   ├── srrpcapi.h
│   │   ├── ssc.h
│   │   ├── sslsp.h
│   │   ├── sspi.h
│   │   ├── sstream.hxx
│   │   ├── stdclass.hxx
│   │   ├── stdobj.hxx
│   │   ├── stgint.h
│   │   ├── stgprop.h
│   │   ├── stgvar.hxx
│   │   ├── stgvara.hxx
│   │   ├── stgvarb.hxx
│   │   ├── sti.h
│   │   ├── stierr.h
│   │   ├── stireg.h
│   │   ├── stllock.h
│   │   ├── stm.h
│   │   ├── storext.h
│   │   ├── storext.idl
│   │   ├── storprop.h
│   │   ├── stralign.h
│   │   ├── strmif.h
│   │   ├── strmif.idl
│   │   ├── strsafe.h
│   │   ├── subauth.h
│   │   ├── subsmgr.h
│   │   ├── subsmgr.idl
│   │   ├── svcguid.h
│   │   ├── swenum.h
│   │   ├── sxs.h
│   │   ├── sxstypes.h
│   │   ├── syncmgr.h
│   │   ├── syncmgr.idl
│   │   ├── sysmgmt.h
│   │   ├── syssetup.h
│   │   ├── tapi.h
│   │   ├── tapi3.h
│   │   ├── tapi3cc.h
│   │   ├── tapi3cc.idl
│   │   ├── tapi3ds.h
│   │   ├── tapi3ds.idl
│   │   ├── tapi3err.h
│   │   ├── tapi3if.h
│   │   ├── tapi3if.idl
│   │   ├── tapiclnt.h
│   │   ├── tcerror.h
│   │   ├── tcguid.h
│   │   ├── tdi.h
│   │   ├── tdiinfo.h
│   │   ├── tdistat.h
│   │   ├── termmgr.h
│   │   ├── termmgr.idl
│   │   ├── textserv.h
│   │   ├── textstor.h
│   │   ├── textstor.idl
│   │   ├── thrdbase.h
│   │   ├── timeprov.h
│   │   ├── tlhelp32.h
│   │   ├── tmschema.h
│   │   ├── tnef.h
│   │   ├── tom.h
│   │   ├── traffic.h
│   │   ├── transact.h
│   │   ├── triage.h
│   │   ├── trk.h
│   │   ├── trksvr.h
│   │   ├── trkwks.h
│   │   ├── tsattrs.h
│   │   ├── tspi.h
│   │   ├── tstr.h
│   │   ├── tuneprefix.h
│   │   ├── tuner.h
│   │   ├── tuner.idl
│   │   ├── tuple.h
│   │   ├── tvout.h
│   │   ├── tvratings.h
│   │   ├── tvratings.idl
│   │   ├── twain.h
│   │   ├── txcoord.h
│   │   ├── txctx.h
│   │   ├── txdtc.h
│   │   ├── unaligned.hpp
│   │   ├── unimodem.h
│   │   ├── unknown.h
│   │   ├── unknwn.h
│   │   ├── unknwn.idl
│   │   ├── upnp.h
│   │   ├── upnp.idl
│   │   ├── upnphost.h
│   │   ├── upnphost.idl
│   │   ├── urlhist.h
│   │   ├── urlhist.idl
│   │   ├── urlmki.h
│   │   ├── urlmon.h
│   │   ├── urlmon.idl
│   │   ├── urltrack.h
│   │   ├── urltrack.idl
│   │   ├── usb.h
│   │   ├── usb100.h
│   │   ├── usb200.h
│   │   ├── usbcamdi.h
│   │   ├── usbdi.h
│   │   ├── usbioctl.h
│   │   ├── usbiodef.h
│   │   ├── usbuser.h
│   │   ├── userenv.h
│   │   ├── usp10.h
│   │   ├── utillib.h
│   │   ├── uuids.h
│   │   ├── uxtheme.h
│   │   ├── vddsvc.h
│   │   ├── vdmdbg.h
│   │   ├── verinfo.h
│   │   ├── vervec.h
│   │   ├── vervec.idl
│   │   ├── vfw.h
│   │   ├── vfwext.h
│   │   ├── vfwmsgs.h
│   │   ├── videoacc.h
│   │   ├── videoacc.idl
│   │   ├── viduids.h
│   │   ├── vmrender.idl
│   │   ├── vquery.hxx
│   │   ├── vrsscan.idl
│   │   ├── vsbackup.h
│   │   ├── vss.h
│   │   ├── vss.idl
│   │   ├── vswriter.h
│   │   ├── wab.h
│   │   ├── wabapi.h
│   │   ├── wabcode.h
│   │   ├── wabdefs.h
│   │   ├── wabiab.h
│   │   ├── wabmem.h
│   │   ├── wabnot.h
│   │   ├── wabtags.h
│   │   ├── wabutil.h
│   │   ├── warning.h
│   │   ├── wbemads.h
│   │   ├── wbemads.idl
│   │   ├── wbemcli.h
│   │   ├── wbemcli.idl
│   │   ├── wbemdcpl.h
│   │   ├── wbemdcpl.idl
│   │   ├── wbemdisp.h
│   │   ├── wbemdisp.idl
│   │   ├── wbemglue.h
│   │   ├── wbemidl.h
│   │   ├── wbemint.h
│   │   ├── wbemint.idl
│   │   ├── wbemprov.h
│   │   ├── wbemprov.idl
│   │   ├── wbemtime.h
│   │   ├── wbemtran.h
│   │   ├── wbemtran.idl
│   │   ├── wdbgexts.h
│   │   ├── wdigest.h
│   │   ├── wdm.h
│   │   ├── wdm.nt
│   │   ├── wdm.ref
│   │   ├── wdmguid.h
│   │   ├── wdmwarn4.h
│   │   ├── webcheck.h
│   │   ├── webcheck.idl
│   │   ├── webvwid.h
│   │   ├── wfext.h
│   │   ├── wia.h
│   │   ├── wiadef.h
│   │   ├── wiadevd.h
│   │   ├── wiaintfc.h
│   │   ├── wiavideo.h
│   │   ├── winable.h
│   │   ├── winasr.h
│   │   ├── winbase.h
│   │   ├── winbase.inl
│   │   ├── winber.h
│   │   ├── wincon.h
│   │   ├── wincred.h
│   │   ├── wincrui.h
│   │   ├── wincrypt.h
│   │   ├── windef.h
│   │   ├── windns.h
│   │   ├── windows.h
│   │   ├── windowsx.h
│   │   ├── windowsx.h16
│   │   ├── winefs.h
│   │   ├── winerror.h
│   │   ├── winfax.h
│   │   ├── wingdi.h
│   │   ├── winhttp.h
│   │   ├── wininet.h
│   │   ├── winineti.h
│   │   ├── winioctl.h
│   │   ├── winldap.h
│   │   ├── winmm.h
│   │   ├── winnetwk.h
│   │   ├── winnls.h
│   │   ├── winnls32.h
│   │   ├── winnt.h
│   │   ├── winnt.rh
│   │   ├── winperf.h
│   │   ├── winreg.h
│   │   ├── winres.h
│   │   ├── winresrc.h
│   │   ├── winsafer.h
│   │   ├── winscard.h
│   │   ├── winsmcrd.h
│   │   ├── winsnmp.h
│   │   ├── winsock.h
│   │   ├── winsock2.h
│   │   ├── winspool.h
│   │   ├── winsvc.h
│   │   ├── winternl.h
│   │   ├── wintrust.h
│   │   ├── winuser.h
│   │   ├── winuser.inl
│   │   ├── winuser.rh
│   │   ├── winver.h
│   │   ├── winwlx.h
│   │   ├── wmdm.c
│   │   ├── wmdm.h
│   │   ├── wmdm.idl
│   │   ├── wmdmlog.h
│   │   ├── wmdmlog_i.c
│   │   ├── wmidata.h
│   │   ├── wmiguid.h
│   │   ├── wmioledb.h
│   │   ├── wmistr.h
│   │   ├── wmium.h
│   │   ├── wmiutils.h
│   │   ├── wmiutils.idl
│   │   ├── wmsbuffer.h
│   │   ├── wmsbuffer.idl
│   │   ├── wmscp.idl
│   │   ├── wmsdk.h
│   │   ├── wmsdkidl.h
│   │   ├── wmsdkidl.idl
│   │   ├── wmsp.idl
│   │   ├── wmsysprf.h
│   │   ├── wnapidec.inc
│   │   ├── wownt16.h
│   │   ├── wownt32.h
│   │   ├── ws2atm.h
│   │   ├── ws2spi.h
│   │   ├── ws2tcpip.h
│   │   ├── wshisotp.h
│   │   ├── wsipv6ok.h
│   │   ├── wsipx.h
│   │   ├── wsnetbs.h
│   │   ├── wsnwlink.h
│   │   ├── wspgm.h
│   │   ├── wspiapi.h
│   │   ├── wsrm.h
│   │   ├── wsvns.h
│   │   ├── wtsapi32.h
│   │   ├── wtypes.h
│   │   ├── wtypes.idl
│   │   ├── wx86dll.h
│   │   ├── wx86ofl.h
│   │   ├── xa.h
│   │   ├── xaddroot.h
│   │   ├── xenroll.h
│   │   ├── xmldom.idl
│   │   ├── xmldomdid.h
│   │   ├── xmldso.idl
│   │   ├── xmldsodid.h
│   │   ├── xmlparser.h
│   │   ├── xmlparser.idl
│   │   ├── xmltrnsf.h
│   │   ├── xmltrnsf.idl
│   │   ├── xolehlp.h
│   │   ├── xprtdefs.h
│   │   └── zmouse.h
│   ├── inc16/
│   │   ├── buffer.inc
│   │   ├── cmacros.inc
│   │   ├── dbcs.sw
│   │   ├── dirent.inc
│   │   ├── dosmac.inc
│   │   ├── dossym.inc
│   │   ├── error.inc
│   │   ├── mult.inc
│   │   ├── pdb.inc
│   │   ├── sf.inc
│   │   ├── stdlib.h
│   │   ├── string.h
│   │   ├── syscall.inc
│   │   ├── ver.h
│   │   ├── version.h
│   │   ├── version.inc
│   │   ├── versiona.inc
│   │   ├── windows.h
│   │   └── windowsx.h
│   ├── lib/
│   │   ├── amd64/
│   │   │   ├── acledit.lib
│   │   │   ├── aclui.lib
│   │   │   ├── activeds.lib
│   │   │   ├── adptif.lib
│   │   │   ├── adsiid.lib
│   │   │   ├── adsldpc.lib
│   │   │   ├── advapi32.lib
│   │   │   ├── advapip.lib
│   │   │   ├── advpack.lib
│   │   │   ├── amstream.tlb
│   │   │   ├── amstrmid.lib
│   │   │   ├── appmgmts.lib
│   │   │   ├── appmgr.lib
│   │   │   ├── atl.lib
│   │   │   ├── atlamd64.lib
│   │   │   ├── authz.lib
│   │   │   ├── autodiscovery.tlb
│   │   │   ├── basesrv.lib
│   │   │   ├── bhsupp.lib
│   │   │   ├── binmode.obj
│   │   │   ├── bits.lib
│   │   │   ├── cabinet.lib
│   │   │   ├── ccfapi32.lib
│   │   │   ├── certadm.lib
│   │   │   ├── certcli.lib
│   │   │   ├── certidl.lib
│   │   │   ├── cfgmgr.lib
│   │   │   ├── cfgmgr32.lib
│   │   │   ├── chkstk.obj
│   │   │   ├── clusapi.lib
│   │   │   ├── coffbase.txt
│   │   │   ├── comctl32.lib
│   │   │   ├── comdlg32.lib
│   │   │   ├── commode.obj
│   │   │   ├── comsvcs.lib
│   │   │   ├── credui.lib
│   │   │   ├── crypt32.lib
│   │   │   ├── cryptdll.lib
│   │   │   ├── cryptnet.lib
│   │   │   ├── cryptui.lib
│   │   │   ├── cscdll.lib
│   │   │   ├── d3d8.lib
│   │   │   ├── d3d8rgb.lib
│   │   │   ├── d3d8rgbd.lib
│   │   │   ├── d3dpmesh.lib
│   │   │   ├── d3dx.lib
│   │   │   ├── d3dx8.lib
│   │   │   ├── d3dx8d.lib
│   │   │   ├── d3dx8dt.lib
│   │   │   ├── d3dxd.lib
│   │   │   ├── d3dxof.lib
│   │   │   ├── danim.tlb
│   │   │   ├── datime.tlb
│   │   │   ├── dbgeng.lib
│   │   │   ├── dbghelp.lib
│   │   │   ├── ddraw.lib
│   │   │   ├── delayload.lib
│   │   │   ├── devenum.lib
│   │   │   ├── devmgr.lib
│   │   │   ├── dflayout.lib
│   │   │   ├── dhcpcsvc.lib
│   │   │   ├── dinput.lib
│   │   │   ├── dinput8.lib
│   │   │   ├── dlcapi.lib
│   │   │   ├── dmoguids.lib
│   │   │   ├── dnsapi.lib
│   │   │   ├── dnscrcli.lib
│   │   │   ├── dnslib.lib
│   │   │   ├── dnsperf.lib
│   │   │   ├── dnsrpc.lib
│   │   │   ├── dnsrslvr.lib
│   │   │   ├── dplayx.lib
│   │   │   ├── dpmodemx.lib
│   │   │   ├── dpnaddr.lib
│   │   │   ├── dpnet.lib
│   │   │   ├── dpnlobby.lib
│   │   │   ├── dpvoice.lib
│   │   │   ├── dpwsockx.lib
│   │   │   ├── dsound.lib
│   │   │   ├── dsound3d.lib
│   │   │   ├── dsprop.lib
│   │   │   ├── dssec.lib
│   │   │   ├── dststlog.lib
│   │   │   ├── dsuiext.lib
│   │   │   ├── dtchelp.lib
│   │   │   ├── dxmuuid.lib
│   │   │   ├── dxtmsft.lib
│   │   │   ├── dxtmsft.tlb
│   │   │   ├── dxtmsft3.tlb
│   │   │   ├── dxtrans.lib
│   │   │   ├── dxtrans.tlb
│   │   │   ├── elfapi.lib
│   │   │   ├── els.lib
│   │   │   ├── esent.lib
│   │   │   ├── excppkg.lib
│   │   │   ├── exdisp.tlb
│   │   │   ├── faultrep.lib
│   │   │   ├── fci.lib
│   │   │   ├── fdi.lib
│   │   │   ├── feclient.lib
│   │   │   ├── fp10.obj
│   │   │   ├── framedyd.lib
│   │   │   ├── framedyn.lib
│   │   │   ├── gdi32.lib
│   │   │   ├── gdiplus.lib
│   │   │   ├── glaux.lib
│   │   │   ├── glmf32.lib
│   │   │   ├── glu32.lib
│   │   │   ├── gpedit.lib
│   │   │   ├── helpcenterinterfaces.lib
│   │   │   ├── helpcenterinterfaces.tlb
│   │   │   ├── helpserviceinterfaces.lib
│   │   │   ├── helpserviceinterfaces.tlb
│   │   │   ├── hhsetup.lib
│   │   │   ├── hid.lib
│   │   │   ├── hlink.lib
│   │   │   ├── htmlhelp.lib
│   │   │   ├── iashlpr.lib
│   │   │   ├── icm32.lib
│   │   │   ├── icmui.lib
│   │   │   ├── iesetup.lib
│   │   │   ├── iextag.tlb
│   │   │   ├── imagehlp.lib
│   │   │   ├── imgutil.lib
│   │   │   ├── imm32.lib
│   │   │   ├── inseng.lib
│   │   │   ├── iphlpapi.lib
│   │   │   ├── iprop.lib
│   │   │   ├── irnotif.lib
│   │   │   ├── kerbcli.lib
│   │   │   ├── kernel32.lib
│   │   │   ├── kernl32p.lib
│   │   │   ├── ksproxy.lib
│   │   │   ├── ksuser.lib
│   │   │   ├── libc.lib
│   │   │   ├── libc.pdb
│   │   │   ├── libcd.lib
│   │   │   ├── libcd.pdb
│   │   │   ├── libci.lib
│   │   │   ├── libci.pdb
│   │   │   ├── libcid.lib
│   │   │   ├── libcid.pdb
│   │   │   ├── libcimt.lib
│   │   │   ├── libcimt.pdb
│   │   │   ├── libcimtd.lib
│   │   │   ├── libcimtd.pdb
│   │   │   ├── libcmt.lib
│   │   │   ├── libcmt.pdb
│   │   │   ├── libcmtd.lib
│   │   │   ├── libcmtd.pdb
│   │   │   ├── libcntpr.lib
│   │   │   ├── libcp.lib
│   │   │   ├── libcp.pdb
│   │   │   ├── libcpd.lib
│   │   │   ├── libcpd.pdb
│   │   │   ├── libcpmt.lib
│   │   │   ├── libcpmt.pdb
│   │   │   ├── libcpmtd.lib
│   │   │   ├── libcpmtd.pdb
│   │   │   ├── libcpsx.lib
│   │   │   ├── llsrpc.lib
│   │   │   ├── loadperf.lib
│   │   │   ├── lsadll.lib
│   │   │   ├── lsasrv.lib
│   │   │   ├── lsasrvd.lib
│   │   │   ├── lz32.lib
│   │   │   ├── mapi32.lib
│   │   │   ├── mcd32.lib
│   │   │   ├── mcdsrv32.lib
│   │   │   ├── mciole32.lib
│   │   │   ├── mfc42.lib
│   │   │   ├── mfc42d.lib
│   │   │   ├── mfc42u.lib
│   │   │   ├── mfc42ud.lib
│   │   │   ├── mfcd42d.lib
│   │   │   ├── mfcd42ud.lib
│   │   │   ├── mfcn42d.lib
│   │   │   ├── mfcn42ud.lib
│   │   │   ├── mfco42d.lib
│   │   │   ├── mfco42ud.lib
│   │   │   ├── mfcs42.lib
│   │   │   ├── mfcs42.pdb
│   │   │   ├── mfcs42d.lib
│   │   │   ├── mfcs42d.pdb
│   │   │   ├── mfcs42u.lib
│   │   │   ├── mfcs42u.pdb
│   │   │   ├── mfcs42ud.lib
│   │   │   ├── mfcs42ud.pdb
│   │   │   ├── mgmtapi.lib
│   │   │   ├── mmc.lib
│   │   │   ├── mobsync.lib
│   │   │   ├── mobsyncp.lib
│   │   │   ├── mpr.lib
│   │   │   ├── mprapi.lib
│   │   │   ├── mprsnap.lib
│   │   │   ├── mprui.lib
│   │   │   ├── mqoa.lib
│   │   │   ├── mqrt.lib
│   │   │   ├── msaatext.lib
│   │   │   ├── msacm32.lib
│   │   │   ├── msasn1.lib
│   │   │   ├── msclus.tlb
│   │   │   ├── mscms.lib
│   │   │   ├── msdasc.lib
│   │   │   ├── msdatsrc.tlb
│   │   │   ├── msdmo.lib
│   │   │   ├── mshtml.tlb
│   │   │   ├── msi.lib
│   │   │   ├── msimg32.lib
│   │   │   ├── mspbase.lib
│   │   │   ├── msports.lib
│   │   │   ├── msrating.lib
│   │   │   ├── mstask.lib
│   │   │   ├── mstime.tlb
│   │   │   ├── msv1_0.lib
│   │   │   ├── msvcirt.lib
│   │   │   ├── msvcirtd.lib
│   │   │   ├── msvcprt.lib
│   │   │   ├── msvcprtd.lib
│   │   │   ├── msvcrt.lib
│   │   │   ├── msvcrtd.lib
│   │   │   ├── mswsock.lib
│   │   │   ├── msxml.tlb
│   │   │   ├── msxml2.lib
│   │   │   ├── mtx.lib
│   │   │   ├── nddeapi.lib
│   │   │   ├── netapi32.lib
│   │   │   ├── netlib.lib
│   │   │   ├── netrap.lib
│   │   │   ├── netsh.lib
│   │   │   ├── netui2.lib
│   │   │   ├── newmode.obj
│   │   │   ├── nlmonlib.lib
│   │   │   ├── nmapi.lib
│   │   │   ├── nmsupp.lib
│   │   │   ├── noarg.obj
│   │   │   ├── noenv.obj
│   │   │   ├── npptools.lib
│   │   │   ├── nt.lib
│   │   │   ├── ntdll.lib
│   │   │   ├── ntdsa.lib
│   │   │   ├── ntdsapi.lib
│   │   │   ├── ntdsatq.lib
│   │   │   ├── ntdsbcli.lib
│   │   │   ├── ntdsetup.lib
│   │   │   ├── ntfrsapi.lib
│   │   │   ├── ntlanman.lib
│   │   │   ├── ntlanui.lib
│   │   │   ├── ntlsapi.lib
│   │   │   ├── ntmarta.lib
│   │   │   ├── ntmsapi.lib
│   │   │   ├── ntquery.lib
│   │   │   ├── nwsaplib.lib
│   │   │   ├── objsel.lib
│   │   │   ├── odbc32.lib
│   │   │   ├── odbccp32.lib
│   │   │   ├── oldnames.lib
│   │   │   ├── ole32.lib
│   │   │   ├── oleacc.lib
│   │   │   ├── oleaut32.lib
│   │   │   ├── olecli32.lib
│   │   │   ├── oledb.lib
│   │   │   ├── oledbd.lib
│   │   │   ├── oledlg.lib
│   │   │   ├── olepro32.lib
│   │   │   ├── olesvr32.lib
│   │   │   ├── omscript.tlb
│   │   │   ├── opengl32.lib
│   │   │   ├── osptk.lib
│   │   │   ├── parser.lib
│   │   │   ├── pdh.lib
│   │   │   ├── permdlg.lib
│   │   │   ├── powrprof.lib
│   │   │   ├── psapi.lib
│   │   │   ├── qosname.lib
│   │   │   ├── quartz.lib
│   │   │   ├── quartz.tlb
│   │   │   ├── query.lib
│   │   │   ├── randlibk.lib
│   │   │   ├── rasapi32.lib
│   │   │   ├── rasdlg.lib
│   │   │   ├── rassapi.lib
│   │   │   ├── rasuser.lib
│   │   │   ├── resutils.lib
│   │   │   ├── rpcexts.lib
│   │   │   ├── rpcndr.lib
│   │   │   ├── rpcns4.lib
│   │   │   ├── rpcproxy.lib
│   │   │   ├── rpcrt4.lib
│   │   │   ├── rpcssext.lib
│   │   │   ├── rpcutil.lib
│   │   │   ├── rtm.lib
│   │   │   ├── rtutils.lib
│   │   │   ├── rxapi.lib
│   │   │   ├── rxcommon.lib
│   │   │   ├── samlib.lib
│   │   │   ├── samsrv.lib
│   │   │   ├── sapi.lib
│   │   │   ├── scarddlg.lib
│   │   │   ├── scecli.lib
│   │   │   ├── scesrv.lib
│   │   │   ├── schannel.lib
│   │   │   ├── sclogon.lib
│   │   │   ├── scrnsave.lib
│   │   │   ├── scrnsavw.lib
│   │   │   ├── secur32.lib
│   │   │   ├── security.lib
│   │   │   ├── sens.lib
│   │   │   ├── sensapi.lib
│   │   │   ├── sensevts.tlb
│   │   │   ├── setargv.obj
│   │   │   ├── setupapi.lib
│   │   │   ├── setupexts.lib
│   │   │   ├── sfc.lib
│   │   │   ├── sfcfiles.lib
│   │   │   ├── shell32.lib
│   │   │   ├── shfolder.lib
│   │   │   ├── shlwapi.lib
│   │   │   ├── simpdata.tlb
│   │   │   ├── sisbkup.lib
│   │   │   ├── smalheap.obj
│   │   │   ├── smalld.lib
│   │   │   ├── smbtrsup.lib
│   │   │   ├── snmpapi.lib
│   │   │   ├── spoolss.lib
│   │   │   ├── sporder.lib
│   │   │   ├── ssdpapi.lib
│   │   │   ├── stdole2.tlb
│   │   │   ├── stdole32.tlb
│   │   │   ├── sti.lib
│   │   │   ├── strmbasd.lib
│   │   │   ├── strmbase.lib
│   │   │   ├── strmiids.lib
│   │   │   ├── subsmgr.tlb
│   │   │   ├── svcguid.lib
│   │   │   ├── syssetup.lib
│   │   │   ├── tapi32.lib
│   │   │   ├── tapi32l.lib
│   │   │   ├── traffic.lib
│   │   │   ├── tsec.lib
│   │   │   ├── twain_32.lib
│   │   │   ├── umpnplib.lib
│   │   │   ├── uniime.lib
│   │   │   ├── urlmon.lib
│   │   │   ├── user32.lib
│   │   │   ├── userenv.lib
│   │   │   ├── usp10.lib
│   │   │   ├── uuid.lib
│   │   │   ├── uxtheme.lib
│   │   │   ├── vccomsup.lib
│   │   │   ├── version.lib
│   │   │   ├── vfw32.lib
│   │   │   ├── vss_uuid.lib
│   │   │   ├── vssapi.lib
│   │   │   ├── wbemuuid.lib
│   │   │   ├── wdmguid.lib
│   │   │   ├── webcheck.tlb
│   │   │   ├── wiaguid.lib
│   │   │   ├── wiascr.tlb
│   │   │   ├── winfax.lib
│   │   │   ├── wininet.lib
│   │   │   ├── winmm.lib
│   │   │   ├── winscard.lib
│   │   │   ├── winspool.lib
│   │   │   ├── winsta.lib
│   │   │   ├── winstrm.lib
│   │   │   ├── wintrust.lib
│   │   │   ├── wldap32.lib
│   │   │   ├── wmip.lib
│   │   │   ├── ws2_32.lib
│   │   │   ├── wsetargv.obj
│   │   │   ├── wsnmp32.lib
│   │   │   ├── wsock32.lib
│   │   │   ├── wtsapi32.lib
│   │   │   ├── xactsrv.lib
│   │   │   ├── xaswitch.lib
│   │   │   └── xolehlp.lib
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
│   │   │   ├── acledit.lib
│   │   │   ├── aclui.lib
│   │   │   ├── activeds.lib
│   │   │   ├── adprop.lib
│   │   │   ├── adptif.lib
│   │   │   ├── adsiid.lib
│   │   │   ├── adsldpc.lib
│   │   │   ├── advapi32.lib
│   │   │   ├── advapip.lib
│   │   │   ├── advpack.lib
│   │   │   ├── amstream.tlb
│   │   │   ├── amstrmid.lib
│   │   │   ├── apidll.lib
│   │   │   ├── appmgmts.lib
│   │   │   ├── appmgr.lib
│   │   │   ├── asycfilt.lib
│   │   │   ├── atishare.lib
│   │   │   ├── atl.lib
│   │   │   ├── authz.lib
│   │   │   ├── authzi.lib
│   │   │   ├── autocorr.lib
│   │   │   ├── autodiscovery.tlb
│   │   │   ├── basesrv.lib
│   │   │   ├── bhsupp.lib
│   │   │   ├── bignumsdk.lib
│   │   │   ├── binmode.obj
│   │   │   ├── bits.lib
│   │   │   ├── bufferoverflow.lib
│   │   │   ├── cabinet.lib
│   │   │   ├── ccfapi32.lib
│   │   │   ├── certadm.lib
│   │   │   ├── certcli.lib
│   │   │   ├── certidl.lib
│   │   │   ├── cfgmgr.lib
│   │   │   ├── cfgmgr32.lib
│   │   │   ├── chkstk.obj
│   │   │   ├── cleandrm.lib
│   │   │   ├── clusapi.lib
│   │   │   ├── comctl32.lib
│   │   │   ├── comdlg32.lib
│   │   │   ├── commode.obj
│   │   │   ├── comsvcs.lib
│   │   │   ├── credui.lib
│   │   │   ├── crypt32.lib
│   │   │   ├── cryptdll.lib
│   │   │   ├── cryptnet.lib
│   │   │   ├── cryptui.lib
│   │   │   ├── cscdll.lib
│   │   │   ├── d3d8.lib
│   │   │   ├── d3dpmesh.lib
│   │   │   ├── d3dx.lib
│   │   │   ├── d3dx8.lib
│   │   │   ├── d3dx8d.lib
│   │   │   ├── d3dx8dt.lib
│   │   │   ├── d3dxd.lib
│   │   │   ├── d3dxof.lib
│   │   │   ├── danim.tlb
│   │   │   ├── datime.tlb
│   │   │   ├── dbgeng.lib
│   │   │   ├── dbghelp.lib
│   │   │   ├── ddraw.lib
│   │   │   ├── decoder.lib
│   │   │   ├── delayload.lib
│   │   │   ├── devenum.lib
│   │   │   ├── devmgr.lib
│   │   │   ├── dflayout.lib
│   │   │   ├── dhcpcsvc.lib
│   │   │   ├── dinput.lib
│   │   │   ├── dinput8.lib
│   │   │   ├── dlcapi.lib
│   │   │   ├── dmoguids.lib
│   │   │   ├── dnsapi.lib
│   │   │   ├── dnscrcli.lib
│   │   │   ├── dnslib.lib
│   │   │   ├── dnsperf.lib
│   │   │   ├── dnsrpc.lib
│   │   │   ├── dnsrslvr.lib
│   │   │   ├── dpcm.lib
│   │   │   ├── dplay.lib
│   │   │   ├── dplayx.lib
│   │   │   ├── dpmodemx.lib
│   │   │   ├── dpnaddr.lib
│   │   │   ├── dpnet.lib
│   │   │   ├── dpnlobby.lib
│   │   │   ├── dpserial.lib
│   │   │   ├── dpvoice.lib
│   │   │   ├── dpwsock.lib
│   │   │   ├── dpwsockx.lib
│   │   │   ├── dsetup.lib
│   │   │   ├── dsound.lib
│   │   │   ├── dsound3d.lib
│   │   │   ├── dsprop.lib
│   │   │   ├── dssec.lib
│   │   │   ├── dststlog.lib
│   │   │   ├── dsuiext.lib
│   │   │   ├── dtchelp.lib
│   │   │   ├── dxmuuid.lib
│   │   │   ├── dxtmsft.lib
│   │   │   ├── dxtmsft.tlb
│   │   │   ├── dxtmsft3.tlb
│   │   │   ├── dxtrans.lib
│   │   │   ├── dxtrans.tlb
│   │   │   ├── eeprom.lib
│   │   │   ├── elfapi.lib
│   │   │   ├── els.lib
│   │   │   ├── esent.lib
│   │   │   ├── excppkg.lib
│   │   │   ├── exdisp.tlb
│   │   │   ├── exsup.lib
│   │   │   ├── faultrep.lib
│   │   │   ├── fci.lib
│   │   │   ├── fdi.lib
│   │   │   ├── feclient.lib
│   │   │   ├── fp10.obj
│   │   │   ├── framedyd.lib
│   │   │   ├── framedyn.lib
│   │   │   ├── ftsrch.lib
│   │   │   ├── gapi32.lib
│   │   │   ├── gdi32.lib
│   │   │   ├── gdiplus.lib
│   │   │   ├── glaux.lib
│   │   │   ├── glmf32.lib
│   │   │   ├── glu32.lib
│   │   │   ├── gpedit.lib
│   │   │   ├── helpcenterinterfaces.lib
│   │   │   ├── helpcenterinterfaces.tlb
│   │   │   ├── helpserviceinterfaces.lib
│   │   │   ├── helpserviceinterfaces.tlb
│   │   │   ├── hhsetup.lib
│   │   │   ├── hid.lib
│   │   │   ├── hlink.lib
│   │   │   ├── hpmon.lib
│   │   │   ├── htmlhelp.lib
│   │   │   ├── iashlpr.lib
│   │   │   ├── icm32.lib
│   │   │   ├── icmui.lib
│   │   │   ├── iesetup.lib
│   │   │   ├── iextag.tlb
│   │   │   ├── imagehlp.lib
│   │   │   ├── imgutil.lib
│   │   │   ├── imm32.lib
│   │   │   ├── inseng.lib
│   │   │   ├── int64.lib
│   │   │   ├── iphlpapi.lib
│   │   │   ├── iprop.lib
│   │   │   ├── irnotif.lib
│   │   │   ├── jetoledb.lib
│   │   │   ├── kerbcli.lib
│   │   │   ├── kernel32.lib
│   │   │   ├── kernl32p.lib
│   │   │   ├── keysvc.lib
│   │   │   ├── ksproxy.lib
│   │   │   ├── ksuser.lib
│   │   │   ├── libc.lib
│   │   │   ├── libc.pdb
│   │   │   ├── libcd.lib
│   │   │   ├── libcd.pdb
│   │   │   ├── libci.lib
│   │   │   ├── libci.pdb
│   │   │   ├── libcid.lib
│   │   │   ├── libcid.pdb
│   │   │   ├── libcimt.lib
│   │   │   ├── libcimt.pdb
│   │   │   ├── libcimtd.lib
│   │   │   ├── libcimtd.pdb
│   │   │   ├── libcmt.lib
│   │   │   ├── libcmt.pdb
│   │   │   ├── libcmtd.lib
│   │   │   ├── libcmtd.pdb
│   │   │   ├── libcntpr.lib
│   │   │   ├── libcp.lib
│   │   │   ├── libcp.pdb
│   │   │   ├── libcpd.lib
│   │   │   ├── libcpd.pdb
│   │   │   ├── libcpmt.lib
│   │   │   ├── libcpmt.pdb
│   │   │   ├── libcpmtd.lib
│   │   │   ├── libcpmtd.pdb
│   │   │   ├── libcpsx.lib
│   │   │   ├── llsrpc.lib
│   │   │   ├── loadperf.lib
│   │   │   ├── logonsrv.lib
│   │   │   ├── lsadll.lib
│   │   │   ├── lsasrv.lib
│   │   │   ├── lsasrvd.lib
│   │   │   ├── lutmatsc.lib
│   │   │   ├── lvcod32.lib
│   │   │   ├── lvcodek.lib
│   │   │   ├── lz32.lib
│   │   │   ├── mapi32.lib
│   │   │   ├── mcd32.lib
│   │   │   ├── mcdsrv32.lib
│   │   │   ├── mciole32.lib
│   │   │   ├── mfc42.lib
│   │   │   ├── mfc42d.lib
│   │   │   ├── mfc42u.lib
│   │   │   ├── mfc42ud.lib
│   │   │   ├── mfcapwz.lib
│   │   │   ├── mfcd42d.lib
│   │   │   ├── mfcd42ud.lib
│   │   │   ├── mfcn42d.lib
│   │   │   ├── mfcn42ud.lib
│   │   │   ├── mfco42d.lib
│   │   │   ├── mfco42ud.lib
│   │   │   ├── mfcs42.lib
│   │   │   ├── mfcs42.pdb
│   │   │   ├── mfcs42d.lib
│   │   │   ├── mfcs42d.pdb
│   │   │   ├── mfcs42u.lib
│   │   │   ├── mfcs42u.pdb
│   │   │   ├── mfcs42ud.lib
│   │   │   ├── mfcs42ud.pdb
│   │   │   ├── mgmtapi.lib
│   │   │   ├── miglib.lib
│   │   │   ├── mmc.lib
│   │   │   ├── mobsync.lib
│   │   │   ├── mobsyncp.lib
│   │   │   ├── mossapi.lib
│   │   │   ├── mossapit.lib
│   │   │   ├── mpg2splt.lib
│   │   │   ├── mpr.lib
│   │   │   ├── mprapi.lib
│   │   │   ├── mprsnap.lib
│   │   │   ├── mqmail.lib
│   │   │   ├── mqoa.lib
│   │   │   ├── mqoa.tlb
│   │   │   ├── mqoa10.tlb
│   │   │   ├── mqoa20.tlb
│   │   │   ├── mqomail.lib
│   │   │   ├── mqrt.lib
│   │   │   ├── msaatext.lib
│   │   │   ├── msacm32.lib
│   │   │   ├── msasn1.lib
│   │   │   ├── msclus.tlb
│   │   │   ├── mscms.lib
│   │   │   ├── mscoree.lib
│   │   │   ├── msdasc.lib
│   │   │   ├── msdatsrc.tlb
│   │   │   ├── msdbi.lib
│   │   │   ├── msdmo.lib
│   │   │   ├── mshtml.tlb
│   │   │   ├── msi.lib
│   │   │   ├── msimg32.lib
│   │   │   ├── msjava.lib
│   │   │   ├── mspatcha.lib
│   │   │   ├── mspatchc.lib
│   │   │   ├── mspbase.lib
│   │   │   ├── mspdb.lib
│   │   │   ├── msports.lib
│   │   │   ├── msrating.lib
│   │   │   ├── mssachlp.lib
│   │   │   ├── mstask.lib
│   │   │   ├── mstime.tlb
│   │   │   ├── msv1_0.lib
│   │   │   ├── msvcirt.lib
│   │   │   ├── msvcirt.pdb
│   │   │   ├── msvcirtd.lib
│   │   │   ├── msvcirtd.pdb
│   │   │   ├── msvcprt.lib
│   │   │   ├── msvcprt.pdb
│   │   │   ├── msvcprtd.lib
│   │   │   ├── msvcprtd.pdb
│   │   │   ├── msvcr40d.lib
│   │   │   ├── msvcrt.lib
│   │   │   ├── msvcrt.pdb
│   │   │   ├── msvcrt4.lib
│   │   │   ├── msvcrt4.pdb
│   │   │   ├── msvcrt4d.lib
│   │   │   ├── msvcrt4d.pdb
│   │   │   ├── msvcrtd.lib
│   │   │   ├── msvcrtd.pdb
│   │   │   ├── mswsock.lib
│   │   │   ├── msxml.tlb
│   │   │   ├── msxml2.lib
│   │   │   ├── mtx.lib
│   │   │   ├── nal.lib
│   │   │   ├── nddeapi.lib
│   │   │   ├── ndrd.lib
│   │   │   ├── netapi32.lib
│   │   │   ├── netlib.lib
│   │   │   ├── netrap.lib
│   │   │   ├── netsh.lib
│   │   │   ├── netui2.lib
│   │   │   ├── newmode.obj
│   │   │   ├── nia35det.lib
│   │   │   ├── nibcdet.lib
│   │   │   ├── nlmonlib.lib
│   │   │   ├── nmapi.lib
│   │   │   ├── nmsupp.lib
│   │   │   ├── noarg.obj
│   │   │   ├── noenv.obj
│   │   │   ├── npptools.lib
│   │   │   ├── nt.lib
│   │   │   ├── ntdll.lib
│   │   │   ├── ntdsa.lib
│   │   │   ├── ntdsapi.lib
│   │   │   ├── ntdsatq.lib
│   │   │   ├── ntdsbcli.lib
│   │   │   ├── ntdsetup.lib
│   │   │   ├── ntfrsapi.lib
│   │   │   ├── ntlanman.lib
│   │   │   ├── ntlanui.lib
│   │   │   ├── ntlsapi.lib
│   │   │   ├── ntmarta.lib
│   │   │   ├── ntmsapi.lib
│   │   │   ├── ntquery.lib
│   │   │   ├── ntvdm.lib
│   │   │   ├── nwmon.lib
│   │   │   ├── nwprint.lib
│   │   │   ├── nwsaplib.lib
│   │   │   ├── nwsevent.lib
│   │   │   ├── nwslib.lib
│   │   │   ├── objsel.lib
│   │   │   ├── odbc32.lib
│   │   │   ├── odbcbcp.lib
│   │   │   ├── odbccp32.lib
│   │   │   ├── oldnames.lib
│   │   │   ├── ole32.lib
│   │   │   ├── oleacc.lib
│   │   │   ├── oleaut32.lib
│   │   │   ├── olecli32.lib
│   │   │   ├── oledb.lib
│   │   │   ├── oledbd.lib
│   │   │   ├── oledlg.lib
│   │   │   ├── olepro32.lib
│   │   │   ├── olesvr32.lib
│   │   │   ├── omscript.tlb
│   │   │   ├── opengl32.lib
│   │   │   ├── osptk.lib
│   │   │   ├── ossmems.lib
│   │   │   ├── parser.lib
│   │   │   ├── pdh.lib
│   │   │   ├── permdlg.lib
│   │   │   ├── powrprof.lib
│   │   │   ├── proctexe.lib
│   │   │   ├── psapi.lib
│   │   │   ├── psxdll.lib
│   │   │   ├── psxrtl.lib
│   │   │   ├── qcap.lib
│   │   │   ├── qcut.lib
│   │   │   ├── qdv.lib
│   │   │   ├── qdvd.lib
│   │   │   ├── qnetwork.tlb
│   │   │   ├── qosname.lib
│   │   │   ├── quartz.lib
│   │   │   ├── quartz.tlb
│   │   │   ├── query.lib
│   │   │   ├── r81wdet.lib
│   │   │   ├── randlib.lib
│   │   │   ├── randlibk.lib
│   │   │   ├── rasapi32.lib
│   │   │   ├── rasdlg.lib
│   │   │   ├── rassapi.lib
│   │   │   ├── rasuser.lib
│   │   │   ├── resutils.lib
│   │   │   ├── rpcdce4.lib
│   │   │   ├── rpcexts.lib
│   │   │   ├── rpcndr.lib
│   │   │   ├── rpcns4.lib
│   │   │   ├── rpcproxy.lib
│   │   │   ├── rpcrt4.lib
│   │   │   ├── rpcssext.lib
│   │   │   ├── rpcutil.lib
│   │   │   ├── rsa32sdk2.lib
│   │   │   ├── rtm.lib
│   │   │   ├── rtutils.lib
│   │   │   ├── rxapi.lib
│   │   │   ├── rxcommon.lib
│   │   │   ├── samlib.lib
│   │   │   ├── samsrv.lib
│   │   │   ├── sapi.lib
│   │   │   ├── scarddlg.lib
│   │   │   ├── scecli.lib
│   │   │   ├── scesrv.lib
│   │   │   ├── schannel.lib
│   │   │   ├── sclogon.lib
│   │   │   ├── scrnsave.lib
│   │   │   ├── scrnsavw.lib
│   │   │   ├── secur32.lib
│   │   │   ├── security.lib
│   │   │   ├── sens.lib
│   │   │   ├── sensapi.lib
│   │   │   ├── sensevts.tlb
│   │   │   ├── setargv.obj
│   │   │   ├── setupapi.lib
│   │   │   ├── setupapi_chicago.lib
│   │   │   ├── setupexts.lib
│   │   │   ├── sfc.lib
│   │   │   ├── sfcfiles.lib
│   │   │   ├── shell32.lib
│   │   │   ├── shfolder.lib
│   │   │   ├── shlwapi.lib
│   │   │   ├── simpdata.tlb
│   │   │   ├── sisbkup.lib
│   │   │   ├── smalheap.obj
│   │   │   ├── smbtrsup.lib
│   │   │   ├── snmpapi.lib
│   │   │   ├── soedhspa.lib
│   │   │   ├── spoolss.lib
│   │   │   ├── sporder.lib
│   │   │   ├── srclient.lib
│   │   │   ├── ssdpapi.lib
│   │   │   ├── stdole2.tlb
│   │   │   ├── stdole32.tlb
│   │   │   ├── sti.lib
│   │   │   ├── streams.lib
│   │   │   ├── strmbasd.lib
│   │   │   ├── strmbase.lib
│   │   │   ├── strmiids.lib
│   │   │   ├── strsafe.lib
│   │   │   ├── subsmgr.tlb
│   │   │   ├── svcguid.lib
│   │   │   ├── syssetup.lib
│   │   │   ├── tapi32.lib
│   │   │   ├── tapi32l.lib
│   │   │   ├── thunk32.lib
│   │   │   ├── toedcode.lib
│   │   │   ├── traffic.lib
│   │   │   ├── tsec.lib
│   │   │   ├── twain_32.lib
│   │   │   ├── umpnplib.lib
│   │   │   ├── unicows.lib
│   │   │   ├── uniime.lib
│   │   │   ├── urlmon.lib
│   │   │   ├── user32.lib
│   │   │   ├── userenv.lib
│   │   │   ├── usp10.lib
│   │   │   ├── uuid.lib
│   │   │   ├── uxtheme.lib
│   │   │   ├── vccomsup.lib
│   │   │   ├── vdmdbg.lib
│   │   │   ├── version.lib
│   │   │   ├── vfw32.lib
│   │   │   ├── videfcor.lib
│   │   │   ├── vss_uuid.lib
│   │   │   ├── vssapi.lib
│   │   │   ├── vxdwraps.clb
│   │   │   ├── wbemuuid.lib
│   │   │   ├── wdmguid.lib
│   │   │   ├── webcheck.tlb
│   │   │   ├── wiaguid.lib
│   │   │   ├── wiascr.tlb
│   │   │   ├── winfax.lib
│   │   │   ├── winhttp.lib
│   │   │   ├── wininet.lib
│   │   │   ├── winmm.lib
│   │   │   ├── winscard.lib
│   │   │   ├── winspool.lib
│   │   │   ├── winsta.lib
│   │   │   ├── winstrm.lib
│   │   │   ├── wintrust.lib
│   │   │   ├── wldap32.lib
│   │   │   ├── wmip.lib
│   │   │   ├── wmiutils.lib
│   │   │   ├── wmvcore.lib
│   │   │   ├── wow32.lib
│   │   │   ├── ws2_32.lib
│   │   │   ├── wsetargv.obj
│   │   │   ├── wshisotp.lib
│   │   │   ├── wsnmp32.lib
│   │   │   ├── wsock32.lib
│   │   │   ├── wtsapi32.lib
│   │   │   ├── xactsrv.lib
│   │   │   ├── xaswitch.lib
│   │   │   └── xolehlp.lib
│   │   ├── ia64/
│   │   │   ├── acledit.lib
│   │   │   ├── aclui.lib
│   │   │   ├── activeds.lib
│   │   │   ├── adprop.lib
│   │   │   ├── adptif.lib
│   │   │   ├── adsiid.lib
│   │   │   ├── adsldpc.lib
│   │   │   ├── advapi32.lib
│   │   │   ├── advapip.lib
│   │   │   ├── advpack.lib
│   │   │   ├── amstream.tlb
│   │   │   ├── amstrmid.lib
│   │   │   ├── appmgmts.lib
│   │   │   ├── appmgr.lib
│   │   │   ├── atl.lib
│   │   │   ├── atl21asm.lib
│   │   │   ├── authz.lib
│   │   │   ├── authzi.lib
│   │   │   ├── autodiscovery.tlb
│   │   │   ├── basesrv.lib
│   │   │   ├── bhsupp.lib
│   │   │   ├── binmode.obj
│   │   │   ├── bits.lib
│   │   │   ├── cabinet.lib
│   │   │   ├── ccfapi32.lib
│   │   │   ├── certadm.lib
│   │   │   ├── certcli.lib
│   │   │   ├── certidl.lib
│   │   │   ├── cfgmgr.lib
│   │   │   ├── cfgmgr32.lib
│   │   │   ├── chkstk.obj
│   │   │   ├── clusapi.lib
│   │   │   ├── comctl32.lib
│   │   │   ├── comdlg32.lib
│   │   │   ├── commode.obj
│   │   │   ├── comsvcs.lib
│   │   │   ├── confid.lib
│   │   │   ├── credui.lib
│   │   │   ├── crypt32.lib
│   │   │   ├── cryptdll.lib
│   │   │   ├── cryptnet.lib
│   │   │   ├── cryptui.lib
│   │   │   ├── cscdll.lib
│   │   │   ├── d3d8.lib
│   │   │   ├── d3dpmesh.lib
│   │   │   ├── d3dx.lib
│   │   │   ├── d3dx8.lib
│   │   │   ├── d3dx8d.lib
│   │   │   ├── d3dx8dt.lib
│   │   │   ├── d3dxd.lib
│   │   │   ├── d3dxof.lib
│   │   │   ├── danim.tlb
│   │   │   ├── datime.tlb
│   │   │   ├── dbgeng.lib
│   │   │   ├── dbghelp.lib
│   │   │   ├── ddraw.lib
│   │   │   ├── delayload.lib
│   │   │   ├── devenum.lib
│   │   │   ├── devmgr.lib
│   │   │   ├── dflayout.lib
│   │   │   ├── dhcpcsvc.lib
│   │   │   ├── dinput.lib
│   │   │   ├── dinput8.lib
│   │   │   ├── dlcapi.lib
│   │   │   ├── dmoguids.lib
│   │   │   ├── dnsapi.lib
│   │   │   ├── dnscrcli.lib
│   │   │   ├── dnslib.lib
│   │   │   ├── dnsperf.lib
│   │   │   ├── dnsrpc.lib
│   │   │   ├── dnsrslvr.lib
│   │   │   ├── dplayx.lib
│   │   │   ├── dpmodemx.lib
│   │   │   ├── dpnaddr.lib
│   │   │   ├── dpnet.lib
│   │   │   ├── dpnlobby.lib
│   │   │   ├── dpvoice.lib
│   │   │   ├── dpwsockx.lib
│   │   │   ├── dsound.lib
│   │   │   ├── dsound3d.lib
│   │   │   ├── dsprop.lib
│   │   │   ├── dssec.lib
│   │   │   ├── dststlog.lib
│   │   │   ├── dsuiext.lib
│   │   │   ├── dtchelp.lib
│   │   │   ├── dtchelp.pdb
│   │   │   ├── dxmrtpid.lib
│   │   │   ├── dxmuuid.lib
│   │   │   ├── dxtmsft.lib
│   │   │   ├── dxtmsft.tlb
│   │   │   ├── dxtmsft3.tlb
│   │   │   ├── dxtrans.lib
│   │   │   ├── dxtrans.tlb
│   │   │   ├── elfapi.lib
│   │   │   ├── els.lib
│   │   │   ├── esent.lib
│   │   │   ├── excppkg.lib
│   │   │   ├── exdisp.tlb
│   │   │   ├── faultrep.lib
│   │   │   ├── fci.lib
│   │   │   ├── fdi.lib
│   │   │   ├── feclient.lib
│   │   │   ├── fp10.obj
│   │   │   ├── framedyd.lib
│   │   │   ├── framedyn.lib
│   │   │   ├── gdi32.lib
│   │   │   ├── gdiplus.lib
│   │   │   ├── glaux.lib
│   │   │   ├── glmf32.lib
│   │   │   ├── glu32.lib
│   │   │   ├── gpedit.lib
│   │   │   ├── helpcenterinterfaces.lib
│   │   │   ├── helpcenterinterfaces.tlb
│   │   │   ├── helpserviceinterfaces.lib
│   │   │   ├── helpserviceinterfaces.tlb
│   │   │   ├── hhsetup.lib
│   │   │   ├── hid.lib
│   │   │   ├── hlink.lib
│   │   │   ├── htmlhelp.lib
│   │   │   ├── iashlpr.lib
│   │   │   ├── icm32.lib
│   │   │   ├── icmui.lib
│   │   │   ├── iesetup.lib
│   │   │   ├── iextag.tlb
│   │   │   ├── imagehlp.lib
│   │   │   ├── imgutil.lib
│   │   │   ├── imm32.lib
│   │   │   ├── inseng.lib
│   │   │   ├── iphlpapi.lib
│   │   │   ├── iprop.lib
│   │   │   ├── irnotif.lib
│   │   │   ├── kerbcli.lib
│   │   │   ├── kernel32.lib
│   │   │   ├── kernl32p.lib
│   │   │   ├── keysvc.lib
│   │   │   ├── ksproxy.lib
│   │   │   ├── ksuser.lib
│   │   │   ├── libc.lib
│   │   │   ├── libc.pdb
│   │   │   ├── libcd.lib
│   │   │   ├── libcd.pdb
│   │   │   ├── libci.lib
│   │   │   ├── libci.pdb
│   │   │   ├── libcid.lib
│   │   │   ├── libcid.pdb
│   │   │   ├── libcimt.lib
│   │   │   ├── libcimt.pdb
│   │   │   ├── libcimtd.lib
│   │   │   ├── libcimtd.pdb
│   │   │   ├── libcmt.lib
│   │   │   ├── libcmt.pdb
│   │   │   ├── libcmtd.lib
│   │   │   ├── libcmtd.pdb
│   │   │   ├── libcntpr.lib
│   │   │   ├── libcp.lib
│   │   │   ├── libcp.pdb
│   │   │   ├── libcpd.lib
│   │   │   ├── libcpd.pdb
│   │   │   ├── libcpmt.lib
│   │   │   ├── libcpmt.pdb
│   │   │   ├── libcpmtd.lib
│   │   │   ├── libcpmtd.pdb
│   │   │   ├── libcpsx.lib
│   │   │   ├── libssc.lib
│   │   │   ├── llsrpc.lib
│   │   │   ├── loadperf.lib
│   │   │   ├── lsadll.lib
│   │   │   ├── lsasrv.lib
│   │   │   ├── lsasrvd.lib
│   │   │   ├── lz32.lib
│   │   │   ├── mapi32.lib
│   │   │   ├── mcd32.lib
│   │   │   ├── mcdsrv32.lib
│   │   │   ├── mciole32.lib
│   │   │   ├── mdhcpid.lib
│   │   │   ├── mfc42.lib
│   │   │   ├── mfc42d.lib
│   │   │   ├── mfc42u.lib
│   │   │   ├── mfc42ud.lib
│   │   │   ├── mfcd42d.lib
│   │   │   ├── mfcd42ud.lib
│   │   │   ├── mfcn42d.lib
│   │   │   ├── mfcn42ud.lib
│   │   │   ├── mfco42d.lib
│   │   │   ├── mfco42ud.lib
│   │   │   ├── mfcs42.lib
│   │   │   ├── mfcs42.pdb
│   │   │   ├── mfcs42d.lib
│   │   │   ├── mfcs42d.pdb
│   │   │   ├── mfcs42u.lib
│   │   │   ├── mfcs42u.pdb
│   │   │   ├── mfcs42ud.lib
│   │   │   ├── mfcs42ud.pdb
│   │   │   ├── mgmtapi.lib
│   │   │   ├── mmc.lib
│   │   │   ├── mobsync.lib
│   │   │   ├── mobsyncp.lib
│   │   │   ├── mpg2splt.lib
│   │   │   ├── mpr.lib
│   │   │   ├── mprapi.lib
│   │   │   ├── mprsnap.lib
│   │   │   ├── mqoa.lib
│   │   │   ├── mqoa.tlb
│   │   │   ├── mqoa10.tlb
│   │   │   ├── mqoa20.tlb
│   │   │   ├── mqrt.lib
│   │   │   ├── msaatext.lib
│   │   │   ├── msacm32.lib
│   │   │   ├── msasn1.lib
│   │   │   ├── msclus.tlb
│   │   │   ├── mscms.lib
│   │   │   ├── msdasc.lib
│   │   │   ├── msdatsrc.tlb
│   │   │   ├── msdbi.lib
│   │   │   ├── msdmo.lib
│   │   │   ├── mshtml.tlb
│   │   │   ├── msi.lib
│   │   │   ├── msimg32.lib
│   │   │   ├── mspatcha.lib
│   │   │   ├── mspatchc.lib
│   │   │   ├── mspbase.lib
│   │   │   ├── mspid.lib
│   │   │   ├── msports.lib
│   │   │   ├── msrating.lib
│   │   │   ├── mstask.lib
│   │   │   ├── mstime.tlb
│   │   │   ├── msv1_0.lib
│   │   │   ├── msvcirt.lib
│   │   │   ├── msvcirtd.lib
│   │   │   ├── msvcprt.lib
│   │   │   ├── msvcprtd.lib
│   │   │   ├── msvcrt.lib
│   │   │   ├── msvcrtd.lib
│   │   │   ├── mswsock.lib
│   │   │   ├── msxml.tlb
│   │   │   ├── msxml2.lib
│   │   │   ├── mtx.lib
│   │   │   ├── nddeapi.lib
│   │   │   ├── netapi32.lib
│   │   │   ├── netlib.lib
│   │   │   ├── netrap.lib
│   │   │   ├── netsh.lib
│   │   │   ├── netui2.lib
│   │   │   ├── newmode.obj
│   │   │   ├── nlmonlib.lib
│   │   │   ├── nmapi.lib
│   │   │   ├── nmsupp.lib
│   │   │   ├── noarg.obj
│   │   │   ├── noenv.obj
│   │   │   ├── npptools.lib
│   │   │   ├── nt.lib
│   │   │   ├── ntdll.lib
│   │   │   ├── ntdsa.lib
│   │   │   ├── ntdsapi.lib
│   │   │   ├── ntdsatq.lib
│   │   │   ├── ntdsbcli.lib
│   │   │   ├── ntdsetup.lib
│   │   │   ├── ntfrsapi.lib
│   │   │   ├── ntlanman.lib
│   │   │   ├── ntlanui.lib
│   │   │   ├── ntlsapi.lib
│   │   │   ├── ntmarta.lib
│   │   │   ├── ntmsapi.lib
│   │   │   ├── ntquery.lib
│   │   │   ├── nwsaplib.lib
│   │   │   ├── objsel.lib
│   │   │   ├── odbc32.lib
│   │   │   ├── odbcbcp.lib
│   │   │   ├── odbccp32.lib
│   │   │   ├── oldnames.lib
│   │   │   ├── ole32.lib
│   │   │   ├── oleacc.lib
│   │   │   ├── oleaut32.lib
│   │   │   ├── olecli32.lib
│   │   │   ├── oledb.lib
│   │   │   ├── oledbd.lib
│   │   │   ├── oledlg.lib
│   │   │   ├── olepro32.lib
│   │   │   ├── olesvr32.lib
│   │   │   ├── omscript.tlb
│   │   │   ├── opengl32.lib
│   │   │   ├── osptk.lib
│   │   │   ├── parser.lib
│   │   │   ├── pdh.lib
│   │   │   ├── permdlg.lib
│   │   │   ├── powrprof.lib
│   │   │   ├── psapi.lib
│   │   │   ├── qcap.lib
│   │   │   ├── qcut.lib
│   │   │   ├── qdv.lib
│   │   │   ├── qdvd.lib
│   │   │   ├── qnetwork.tlb
│   │   │   ├── qosname.lib
│   │   │   ├── quartz.lib
│   │   │   ├── quartz.tlb
│   │   │   ├── query.lib
│   │   │   ├── randlibk.lib
│   │   │   ├── rasapi32.lib
│   │   │   ├── rasdlg.lib
│   │   │   ├── rassapi.lib
│   │   │   ├── rasuser.lib
│   │   │   ├── rendid.lib
│   │   │   ├── resutils.lib
│   │   │   ├── rpcdce4.lib
│   │   │   ├── rpcexts.lib
│   │   │   ├── rpcndr.lib
│   │   │   ├── rpcns4.lib
│   │   │   ├── rpcproxy.lib
│   │   │   ├── rpcrt4.lib
│   │   │   ├── rpcssext.lib
│   │   │   ├── rpcutil.lib
│   │   │   ├── rtm.lib
│   │   │   ├── rtutils.lib
│   │   │   ├── rxapi.lib
│   │   │   ├── rxcommon.lib
│   │   │   ├── samlib.lib
│   │   │   ├── samsrv.lib
│   │   │   ├── sapi.lib
│   │   │   ├── scarddlg.lib
│   │   │   ├── scecli.lib
│   │   │   ├── scesrv.lib
│   │   │   ├── schannel.lib
│   │   │   ├── sclogon.lib
│   │   │   ├── scrnsave.lib
│   │   │   ├── scrnsavw.lib
│   │   │   ├── sdpblbid.lib
│   │   │   ├── secur32.lib
│   │   │   ├── security.lib
│   │   │   ├── sens.lib
│   │   │   ├── sensapi.lib
│   │   │   ├── sensevts.tlb
│   │   │   ├── setargv.obj
│   │   │   ├── setupapi.lib
│   │   │   ├── setupexts.lib
│   │   │   ├── sfc.lib
│   │   │   ├── sfcfiles.lib
│   │   │   ├── shell32.lib
│   │   │   ├── shfolder.lib
│   │   │   ├── shlwapi.lib
│   │   │   ├── simpdata.tlb
│   │   │   ├── sisbkup.lib
│   │   │   ├── smalheap.obj
│   │   │   ├── smalld.lib
│   │   │   ├── smbtrsup.lib
│   │   │   ├── snmpapi.lib
│   │   │   ├── spoolss.lib
│   │   │   ├── sporder.lib
│   │   │   ├── ssdpapi.lib
│   │   │   ├── stdole2.tlb
│   │   │   ├── stdole32.tlb
│   │   │   ├── sti.lib
│   │   │   ├── strmbasd.lib
│   │   │   ├── strmbase.lib
│   │   │   ├── strmiids.lib
│   │   │   ├── strsafe.lib
│   │   │   ├── subsmgr.tlb
│   │   │   ├── svcguid.lib
│   │   │   ├── svcguid.pdb
│   │   │   ├── syssetup.lib
│   │   │   ├── t3iid.lib
│   │   │   ├── tapi32.lib
│   │   │   ├── tapi32l.lib
│   │   │   ├── tmuid.lib
│   │   │   ├── traffic.lib
│   │   │   ├── tsec.lib
│   │   │   ├── twain_32.lib
│   │   │   ├── umpnplib.lib
│   │   │   ├── uniime.lib
│   │   │   ├── urlmon.lib
│   │   │   ├── user32.lib
│   │   │   ├── userenv.lib
│   │   │   ├── usp10.lib
│   │   │   ├── uuid.lib
│   │   │   ├── uxtheme.lib
│   │   │   ├── vccomsup.lib
│   │   │   ├── version.lib
│   │   │   ├── vfw32.lib
│   │   │   ├── vss_uuid.lib
│   │   │   ├── vssapi.lib
│   │   │   ├── wbemuuid.lib
│   │   │   ├── wdmguid.lib
│   │   │   ├── webcheck.tlb
│   │   │   ├── wiaguid.lib
│   │   │   ├── wiascr.tlb
│   │   │   ├── winfax.lib
│   │   │   ├── winhttp.lib
│   │   │   ├── wininet.lib
│   │   │   ├── winmm.lib
│   │   │   ├── winscard.lib
│   │   │   ├── winspool.lib
│   │   │   ├── winsta.lib
│   │   │   ├── winstrm.lib
│   │   │   ├── wintrust.lib
│   │   │   ├── wldap32.lib
│   │   │   ├── wmip.lib
│   │   │   ├── wmiutils.lib
│   │   │   ├── ws2_32.lib
│   │   │   ├── wsetargv.obj
│   │   │   ├── wsnmp32.lib
│   │   │   ├── wsock32.lib
│   │   │   ├── wtsapi32.lib
│   │   │   ├── xactsrv.lib
│   │   │   ├── xaswitch.lib
│   │   │   ├── xaswitch.pdb
│   │   │   └── xolehlp.lib
│   │   ├── wow6432/
│   │   │   └── i386/
│   │   │       ├── gdi32.lib
│   │   │       ├── imm32.lib
│   │   │       ├── kernel32.lib
│   │   │       ├── kernl32p.lib
│   │   │       ├── ntdll.lib
│   │   │       └── user32.lib
│   │   ├── ossinfo
│   │   ├── placefil.txt
│   │   └── system.mdb
│   └── lib16/
│       ├── ldllcew.lib
│       ├── libentry.obj
│       ├── libw.lib
│       └── sdllcew.lib
└── tst/
    └── common/
        └── inc/
            └── exclntmr.h
```
