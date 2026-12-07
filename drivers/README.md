# drivers/

`drivers/` holds many hardware, class, filter and WDM components. Kernel driver infrastructure also lives in [`base/ntos/io`](../../base/ntos/io), installation in [`base/pnp`](../../base/pnp), and network protocol code in [`net/`](net.md). Follow [`drivers/dirs`](../../drivers/dirs) for build order/architecture qualifiers; see [every nested driver folder and target](../catalog/drivers.md).

For the detailed component guide, see [agents/components/drivers.md](../agents/components/drivers.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
drivers/
├── apm/
│   ├── apmbatt/
│   │   ├── i386/
│   │   │   ├── apmbatt.c
│   │   │   ├── apmbattp.h
│   │   │   └── apmbpnp.c
│   │   ├── apmbatt.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ntapm/
│   │   ├── i386/
│   │   │   ├── apm.c
│   │   │   ├── apmcrib.h
│   │   │   ├── apmp.h
│   │   │   ├── apmpnp.c
│   │   │   ├── ntapm.c
│   │   │   ├── ntapmdbg.h
│   │   │   ├── ntapmp.h
│   │   │   └── ntcrib.h
│   │   ├── makefile
│   │   ├── notes.txt
│   │   ├── ntapm.rc
│   │   ├── ntapmdmp.c
│   │   ├── ntapmlog.mc
│   │   └── sources
│   └── dirs
├── ddk/
│   ├── wdmaudio/
│   │   ├── ac97/
│   │   │   ├── cpl/
│   │   │   │   ├── ac97cpl.cpp
│   │   │   │   ├── ac97cpl.def
│   │   │   │   ├── ac97cpl.ico
│   │   │   │   ├── ac97cpl.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.htm
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── version.h
│   │   │   ├── driver/
│   │   │   │   ├── ac97reg.h
│   │   │   │   ├── ac97smpl.inf
│   │   │   │   ├── ac97smpl.rc
│   │   │   │   ├── adapter.cpp
│   │   │   │   ├── adapter.h
│   │   │   │   ├── common.cpp
│   │   │   │   ├── common.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── guids.h
│   │   │   │   ├── ichreg.h
│   │   │   │   ├── ichwave.cpp
│   │   │   │   ├── ichwave.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mintopo.cpp
│   │   │   │   ├── mintopo.h
│   │   │   │   ├── minwave.cpp
│   │   │   │   ├── minwave.h
│   │   │   │   ├── prophnd.cpp
│   │   │   │   ├── readme.htm
│   │   │   │   ├── shared.h
│   │   │   │   └── sources
│   │   │   ├── infviewer/
│   │   │   │   ├── html/
│   │   │   │   │   ├── ac97smpl.html
│   │   │   │   │   ├── rp_default_reg.html
│   │   │   │   │   ├── rp_infdef_ctrlflag.html
│   │   │   │   │   ├── rp_infdef_ddinstall.html
│   │   │   │   │   ├── rp_infdef_destdir.html
│   │   │   │   │   ├── rp_infdef_intrfcs.html
│   │   │   │   │   ├── rp_infdef_itop.html
│   │   │   │   │   ├── rp_infdef_itopreg.html
│   │   │   │   │   ├── rp_infdef_iwv.html
│   │   │   │   │   ├── rp_infdef_iwvreg.html
│   │   │   │   │   ├── rp_infdef_keywords.html
│   │   │   │   │   ├── rp_infdef_mftr.html
│   │   │   │   │   ├── rp_infdef_model.html
│   │   │   │   │   ├── rp_infdef_nmreg.html
│   │   │   │   │   ├── rp_infdef_oemreg.html
│   │   │   │   │   ├── rp_infdef_propreg.html
│   │   │   │   │   ├── rp_infdef_reg.html
│   │   │   │   │   ├── rp_infdef_srcdskfl.html
│   │   │   │   │   ├── rp_infdef_srcdsknm.html
│   │   │   │   │   ├── rp_infdef_strings.html
│   │   │   │   │   ├── rp_infdef_svcinst.html
│   │   │   │   │   ├── rp_infdef_svcs.html
│   │   │   │   │   ├── rp_infdef_upgrdreg.html
│   │   │   │   │   └── rp_infdef_verdef.html
│   │   │   │   ├── infviewer.html
│   │   │   │   └── readme.htm
│   │   │   ├── proppage/
│   │   │   │   ├── ac97prop.cpp
│   │   │   │   ├── ac97prop.def
│   │   │   │   ├── ac97prop.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.htm
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── version.h
│   │   │   ├── prvprop.h
│   │   │   └── readme.htm
│   │   ├── ddksynth/
│   │   │   ├── adapter.cpp
│   │   │   ├── clist.cpp
│   │   │   ├── clist.h
│   │   │   ├── common.h
│   │   │   ├── control.cpp
│   │   │   ├── csynth.cpp
│   │   │   ├── csynth.h
│   │   │   ├── ddksynth.htm
│   │   │   ├── ddksynth.inf
│   │   │   ├── ddksynth.rc
│   │   │   ├── instr.cpp
│   │   │   ├── kernhelp.cpp
│   │   │   ├── kernhelp.h
│   │   │   ├── makefile
│   │   │   ├── midi.cpp
│   │   │   ├── miniport.cpp
│   │   │   ├── mix.cpp
│   │   │   ├── mmx.cpp
│   │   │   ├── muldiv32.h
│   │   │   ├── plclock.cpp
│   │   │   ├── plclock.h
│   │   │   ├── private.h
│   │   │   ├── sources
│   │   │   ├── synth.h
│   │   │   ├── syslink.cpp
│   │   │   └── voice.cpp
│   │   ├── dmusuart/
│   │   │   ├── dmusuart.htm
│   │   │   ├── makefile
│   │   │   ├── miniport.cpp
│   │   │   ├── mpu.cpp
│   │   │   ├── private.h
│   │   │   └── sources
│   │   ├── fmsynth/
│   │   │   ├── fmsynth.htm
│   │   │   ├── makefile
│   │   │   ├── miniport.cpp
│   │   │   ├── miniport.h
│   │   │   ├── patch.h
│   │   │   ├── private.h
│   │   │   └── sources
│   │   ├── gfx/
│   │   │   └── gfxswap/
│   │   │       ├── driver/
│   │   │       │   ├── common.h
│   │   │       │   ├── debug.h
│   │   │       │   ├── device.cpp
│   │   │       │   ├── filter.cpp
│   │   │       │   ├── filter.h
│   │   │       │   ├── gfx.rc
│   │   │       │   ├── makefile
│   │   │       │   ├── pin.cpp
│   │   │       │   ├── pin.h
│   │   │       │   ├── readme.htm
│   │   │       │   └── sources
│   │   │       ├── gfxprop/
│   │   │       │   ├── gfxprop.cpp
│   │   │       │   ├── gfxprop.dsp
│   │   │       │   ├── gfxprop.dsw
│   │   │       │   ├── gfxprop.idl
│   │   │       │   ├── gfxprop.rc
│   │   │       │   ├── gfxproperty.cpp
│   │   │       │   ├── gfxproperty.h
│   │   │       │   ├── gfxproperty.rgs
│   │   │       │   ├── gfxproppages.cpp
│   │   │       │   ├── gfxproppages.h
│   │   │       │   ├── gfxproppages.rgs
│   │   │       │   ├── gfxswap.def
│   │   │       │   ├── makefile
│   │   │       │   ├── readme.htm
│   │   │       │   ├── resource.h
│   │   │       │   ├── sources
│   │   │       │   ├── stdafx.cpp
│   │   │       │   └── stdafx.h
│   │   │       ├── inc/
│   │   │       │   └── msgfx.h
│   │   │       ├── gfxswap.inf
│   │   │       └── readme.htm
│   │   ├── mpu401/
│   │   │   ├── adapter.cpp
│   │   │   ├── makefile
│   │   │   ├── mpu401.def
│   │   │   ├── mpu401.htm
│   │   │   ├── mpu401.rc
│   │   │   └── sources
│   │   ├── msvad/
│   │   │   ├── ac3/
│   │   │   │   ├── ac3.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mintopo.cpp
│   │   │   │   ├── mintopo.h
│   │   │   │   ├── minwave.cpp
│   │   │   │   ├── minwave.h
│   │   │   │   ├── readme.htm
│   │   │   │   ├── sources
│   │   │   │   ├── toptable.h
│   │   │   │   └── wavtable.h
│   │   │   ├── drmmult/
│   │   │   │   ├── drmmult.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mintopo.cpp
│   │   │   │   ├── mintopo.h
│   │   │   │   ├── minwave.cpp
│   │   │   │   ├── minwave.h
│   │   │   │   ├── readme.htm
│   │   │   │   ├── sources
│   │   │   │   ├── toptable.h
│   │   │   │   └── wavtable.h
│   │   │   ├── drmsimp/
│   │   │   │   ├── drmsimp.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mintopo.cpp
│   │   │   │   ├── mintopo.h
│   │   │   │   ├── minwave.cpp
│   │   │   │   ├── minwave.h
│   │   │   │   ├── readme.htm
│   │   │   │   ├── sources
│   │   │   │   ├── toptable.h
│   │   │   │   └── wavtable.h
│   │   │   ├── ds2dhw/
│   │   │   │   ├── ds2dhw.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mintopo.cpp
│   │   │   │   ├── mintopo.h
│   │   │   │   ├── minwave.cpp
│   │   │   │   ├── minwave.h
│   │   │   │   ├── readme.htm
│   │   │   │   ├── sources
│   │   │   │   ├── toptable.h
│   │   │   │   └── wavtable.h
│   │   │   ├── multstr/
│   │   │   │   ├── makefile
│   │   │   │   ├── mintopo.cpp
│   │   │   │   ├── mintopo.h
│   │   │   │   ├── minwave.cpp
│   │   │   │   ├── minwave.h
│   │   │   │   ├── multi.h
│   │   │   │   ├── readme.htm
│   │   │   │   ├── sources
│   │   │   │   ├── toptable.h
│   │   │   │   └── wavtable.h
│   │   │   ├── pcmex/
│   │   │   │   ├── makefile
│   │   │   │   ├── mintopo.cpp
│   │   │   │   ├── mintopo.h
│   │   │   │   ├── minwave.cpp
│   │   │   │   ├── minwave.h
│   │   │   │   ├── pcmex.h
│   │   │   │   ├── readme.htm
│   │   │   │   ├── sources
│   │   │   │   ├── toptable.h
│   │   │   │   └── wavtable.h
│   │   │   ├── simple/
│   │   │   │   ├── makefile
│   │   │   │   ├── mintopo.cpp
│   │   │   │   ├── mintopo.h
│   │   │   │   ├── minwave.cpp
│   │   │   │   ├── minwave.h
│   │   │   │   ├── readme.htm
│   │   │   │   ├── simple.h
│   │   │   │   ├── sources
│   │   │   │   ├── toptable.h
│   │   │   │   └── wavtable.h
│   │   │   ├── adapter.cpp
│   │   │   ├── basedma.cpp
│   │   │   ├── basetopo.cpp
│   │   │   ├── basetopo.h
│   │   │   ├── basewave.cpp
│   │   │   ├── basewave.h
│   │   │   ├── common.cpp
│   │   │   ├── common.h
│   │   │   ├── hw.cpp
│   │   │   ├── hw.h
│   │   │   ├── kshelper.cpp
│   │   │   ├── kshelper.h
│   │   │   ├── msvad.h
│   │   │   ├── msvad.inf
│   │   │   ├── msvad.rc
│   │   │   ├── readme.htm
│   │   │   ├── savedata.cpp
│   │   │   ├── savedata.h
│   │   │   └── sources.inc
│   │   ├── sb16/
│   │   │   ├── adapter.cpp
│   │   │   ├── common.cpp
│   │   │   ├── common.h
│   │   │   ├── makefile
│   │   │   ├── mintopo.cpp
│   │   │   ├── mintopo.h
│   │   │   ├── minwave.cpp
│   │   │   ├── minwave.h
│   │   │   ├── mssb16.inf
│   │   │   ├── readme.htm
│   │   │   ├── sb16.def
│   │   │   ├── sb16.rc
│   │   │   ├── sources
│   │   │   └── tables.h
│   │   └── stdunk/
│   │       ├── makefile
│   │       ├── sources
│   │       ├── stdunk.cpp
│   │       └── stdunk.htm
│   ├── ddk_drivers.ini
│   ├── ifs_drivers.ini
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── dot4/
│   ├── dot4usb/
│   │   ├── adddev.c
│   │   ├── d4ulog.mc
│   │   ├── debug.h
│   │   ├── dot4usb.h
│   │   ├── filter.rc
│   │   ├── funcdecl.h
│   │   ├── initunld.c
│   │   ├── ioctl.c
│   │   ├── makefile
│   │   ├── openclos.c
│   │   ├── pch.h
│   │   ├── pnp.c
│   │   ├── power.c
│   │   ├── readwrit.c
│   │   ├── registry.c
│   │   ├── sources
│   │   ├── test.c
│   │   ├── usb.c
│   │   └── util.c
│   └── dirs
├── drivers/
│   ├── ddk/
│   │   └── ddk_drivers.ini
│   └── wdm/
│       └── usb/
│           └── driver/
│               └── selsusp/
│                   ├── makefile
│                   ├── makefile.inc
│                   ├── selsusp.bmf
│                   ├── selsusp.c
│                   ├── selsusp.gif
│                   ├── selsusp.h
│                   ├── selsusp.htm
│                   ├── selsusp.inf
│                   ├── selsusp.mof
│                   ├── selsusp.rc
│                   ├── sources
│                   ├── ssdevctr.c
│                   ├── ssdevctr.h
│                   ├── sspnp.c
│                   ├── sspnp.h
│                   ├── sspwr.c
│                   ├── sspwr.h
│                   ├── ssusr.h
│                   ├── sswmi.c
│                   └── sswmi.h
├── filters/
│   ├── beep/
│   │   ├── beep.c
│   │   ├── beep.h
│   │   ├── beep.rc
│   │   ├── beep_{febd4fd9-ca3f-45a7-827d-ff2f6e6fc4a1}.sld
│   │   ├── dbg.c
│   │   ├── dbg.h
│   │   ├── makefile
│   │   ├── pnp.c
│   │   ├── power.c
│   │   ├── sources
│   │   └── testbeep.c
│   ├── dummyfdo/
│   │   ├── dummyfdo.c
│   │   ├── dummyfdo.rc
│   │   ├── makefile
│   │   └── sources
│   ├── mountmgr/
│   │   ├── kdmm/
│   │   │   ├── kdmm.c
│   │   │   ├── kdmm.def
│   │   │   ├── kdmm.rc
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── makefile
│   │   ├── mntmgr.h
│   │   ├── mountmgr.c
│   │   ├── mountmgr.rc
│   │   └── sources
│   ├── null/
│   │   ├── makefile
│   │   ├── nls.c
│   │   ├── null.rc
│   │   ├── null_device_driver_{7495e6c1-e658-4e3e-8e63-e39de8084155}.sld
│   │   └── sources
│   ├── sgdma/
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── dispatch.c
│   │   ├── hw.c
│   │   ├── hw.h
│   │   ├── init.c
│   │   ├── intrface.c
│   │   ├── makefile
│   │   ├── monet_cid.rom
│   │   ├── readme.txt
│   │   ├── sgdma.h
│   │   ├── sgdma.inf
│   │   ├── sgdma.rc
│   │   └── sources
│   └── dirs
├── ftapi/
│   ├── ftasr/
│   │   ├── ftasr.cpp
│   │   ├── ftasr.h
│   │   ├── ftasr.ico
│   │   ├── ftasr.rc
│   │   ├── ftasrdlg.cpp
│   │   ├── ftasrdlg.h
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sources
│   │   └── stdafx.h
│   ├── ftbreak/
│   │   ├── ftbreak.c
│   │   ├── ftbreak.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftextend/
│   │   ├── ftextend.c
│   │   ├── ftextend.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftinit/
│   │   ├── ftinit.c
│   │   ├── ftinit.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftlink/
│   │   ├── ftlink.c
│   │   ├── ftlink.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftman/
│   │   ├── res/
│   │   │   ├── bitmap1.bmp
│   │   │   ├── ftman.ico
│   │   │   ├── ftman.rc2
│   │   │   ├── ftmandoc.ico
│   │   │   ├── imglist.bmp
│   │   │   ├── imglistl.bmp
│   │   │   ├── imglists.bmp
│   │   │   └── toolbar.bmp
│   │   ├── actdlg.cpp
│   │   ├── actdlg.h
│   │   ├── actions.cpp
│   │   ├── actions.h
│   │   ├── diskmap.cpp
│   │   ├── diskmap.h
│   │   ├── frspace.cpp
│   │   ├── frspace.h
│   │   ├── ftdoc.cpp
│   │   ├── ftdoc.h
│   │   ├── ftlistvw.cpp
│   │   ├── ftlistvw.h
│   │   ├── ftman.cpp
│   │   ├── ftman.h
│   │   ├── ftman.rc
│   │   ├── ftmandef.h
│   │   ├── fttreevw.cpp
│   │   ├── fttreevw.h
│   │   ├── ftutil.cpp
│   │   ├── ftutil.h
│   │   ├── global.cpp
│   │   ├── global.h
│   │   ├── item.cpp
│   │   ├── item.h
│   │   ├── logvol.cpp
│   │   ├── logvol.h
│   │   ├── mainfrm.cpp
│   │   ├── mainfrm.h
│   │   ├── makefile
│   │   ├── phpart.cpp
│   │   ├── phpart.h
│   │   ├── resource.h
│   │   ├── rootfree.cpp
│   │   ├── rootfree.h
│   │   ├── rootvol.cpp
│   │   ├── rootvol.h
│   │   ├── set.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── ftmirror/
│   │   ├── ftmirror.c
│   │   ├── ftmirror.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftonline/
│   │   ├── ftonline.c
│   │   ├── ftonline.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftorphan/
│   │   ├── ftorphan.c
│   │   ├── ftorphan.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftpart/
│   │   ├── ftpart.c
│   │   ├── ftpart.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftredist/
│   │   ├── ftredist.c
│   │   ├── ftredist.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftregen/
│   │   ├── ftregen.c
│   │   ├── ftregen.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftstate/
│   │   ├── ftstate.c
│   │   ├── ftstate.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftstripe/
│   │   ├── ftstripe.c
│   │   ├── ftstripe.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftswp/
│   │   ├── ftswp.c
│   │   ├── ftswp.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ftvolset/
│   │   ├── ftvolset.c
│   │   ├── ftvolset.rc
│   │   ├── makefile
│   │   └── sources
│   ├── lib/
│   │   ├── ftapi.c
│   │   ├── ftapint.c
│   │   ├── makefile
│   │   ├── parttype.c
│   │   └── sources
│   └── dirs
├── inc/
│   ├── volmgr.h
│   └── volmgrx.h
├── input/
│   ├── busmouse/
│   │   ├── i386/
│   │   │   ├── buscfg.h
│   │   │   ├── busmcmn.c
│   │   │   ├── busmdep.c
│   │   │   ├── busmouse.h
│   │   │   ├── history.log
│   │   │   └── sources
│   │   ├── busmlog.mc
│   │   ├── busmouse.rc
│   │   ├── devdesc.c
│   │   ├── devdesc.h
│   │   ├── history.log
│   │   ├── makefile
│   │   └── sources
│   ├── devdesc/
│   │   ├── devdesc.c
│   │   └── devdesc.h
│   ├── hidport/
│   │   ├── kbdhid/
│   │   │   ├── creatcls.c
│   │   │   ├── kbdhid.c
│   │   │   ├── kbdhid.h
│   │   │   ├── kbdhid.ini
│   │   │   ├── kbdhid.rc
│   │   │   ├── kbdhidm.mc
│   │   │   ├── makefile
│   │   │   ├── mapusage.c
│   │   │   ├── pnp.c
│   │   │   ├── read.c
│   │   │   ├── sources
│   │   │   └── wmi.c
│   │   ├── mouhid/
│   │   │   ├── creatcls.c
│   │   │   ├── makefile
│   │   │   ├── mouhid.c
│   │   │   ├── mouhid.h
│   │   │   ├── mouhid.ini
│   │   │   ├── mouhid.rc
│   │   │   ├── mouhidm.mc
│   │   │   ├── pnp.c
│   │   │   ├── read.c
│   │   │   ├── sources
│   │   │   └── wmi.c
│   │   └── dirs
│   ├── inport/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── i386/
│   │   │   ├── history.log
│   │   │   ├── inpcfg.h
│   │   │   ├── inpcmn.c
│   │   │   ├── inpdep.c
│   │   │   ├── inport.h
│   │   │   ├── pnppower.c
│   │   │   ├── sources
│   │   │   └── wmi.c
│   │   ├── nec_98/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── history.log
│   │   ├── inplog.mc
│   │   ├── inport.rc
│   │   └── sources.inc
│   ├── joyport/
│   │   ├── history.log
│   │   ├── init.c
│   │   ├── joyport.rc
│   │   ├── makefile
│   │   └── sources
│   ├── joystick/
│   │   ├── joyread/
│   │   │   ├── history.log
│   │   │   ├── joyread.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── joystat/
│   │   │   ├── history.log
│   │   │   ├── joystat.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── anajoyst.c
│   │   ├── history.log
│   │   ├── joy.rc
│   │   ├── joylog.mc
│   │   ├── makefile
│   │   ├── sources
│   │   └── swndr3p.c
│   ├── kbdclass/
│   │   ├── history.log
│   │   ├── kbdclass.c
│   │   ├── kbdclass.h
│   │   ├── kbdclass.htm
│   │   ├── kbdclass.rc
│   │   ├── kbdlog.mc
│   │   ├── makefile
│   │   └── sources
│   ├── kbfiltr/
│   │   ├── kbfiltr.c
│   │   ├── kbfiltr.cat
│   │   ├── kbfiltr.h
│   │   ├── kbfiltr.htm
│   │   ├── kbfiltr.inf
│   │   ├── kbfiltr.rc
│   │   ├── makefile
│   │   └── sources
│   ├── mouclass/
│   │   ├── history.log
│   │   ├── makefile
│   │   ├── mouclass.c
│   │   ├── mouclass.h
│   │   ├── mouclass.htm
│   │   ├── mouclass.rc
│   │   ├── moulog.mc
│   │   └── sources
│   ├── moufiltr/
│   │   ├── makefile
│   │   ├── moufiltr.c
│   │   ├── moufiltr.cat
│   │   ├── moufiltr.h
│   │   ├── moufiltr.htm
│   │   ├── moufiltr.inf
│   │   ├── moufiltr.rc
│   │   └── sources
│   ├── mouser/
│   │   ├── cseries.c
│   │   ├── cseries.h
│   │   ├── debug.h
│   │   ├── detect.c
│   │   ├── io.c
│   │   ├── makefile
│   │   ├── mouser.h
│   │   ├── mouser.rc
│   │   ├── mseries.c
│   │   ├── mseries.h
│   │   ├── pnp.c
│   │   ├── readme.htm
│   │   ├── sermcmn.c
│   │   ├── sermdep.c
│   │   ├── sermlog.mc
│   │   ├── sources
│   │   ├── wmi.c
│   │   └── wrapper.c
│   ├── neckbadd/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── neckbadd.c
│   │   ├── neckbadd.h
│   │   ├── neckbadd.rc
│   │   └── sources.inc
│   ├── neckbrep/
│   │   ├── nec_98/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── neckbrep.c
│   │   ├── neckbrep.h
│   │   ├── neckbrep.rc
│   │   └── sources.inc
│   ├── pnpi8042/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── fe/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── nec_98/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── hook.c
│   │   ├── i8042cfg.h
│   │   ├── i8042cmn.c
│   │   ├── i8042dep.c
│   │   ├── i8042log.mc
│   │   ├── i8042prt.h
│   │   ├── i8042prt.rc
│   │   ├── i8042str.c
│   │   ├── i8042str.h
│   │   ├── kbdcmn.c
│   │   ├── kbddep.c
│   │   ├── kbdpnp.c
│   │   ├── moucmn.c
│   │   ├── moudep.c
│   │   ├── moupnp.c
│   │   ├── pnp.c
│   │   ├── readme.htm
│   │   ├── sources.inc
│   │   ├── sysbtn.c
│   │   └── wmi.c
│   ├── sermouse/
│   │   ├── i386/
│   │   │   ├── history.log
│   │   │   └── sermcfg.h
│   │   ├── ia64/
│   │   │   └── sermcfg.h
│   │   ├── cseries.c
│   │   ├── cseries.h
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── devdesc.c
│   │   ├── devdesc.h
│   │   ├── history.log
│   │   ├── makefile
│   │   ├── mseries.c
│   │   ├── mseries.h
│   │   ├── sermcmn.c
│   │   ├── sermdep.c
│   │   ├── sermlog.mc
│   │   ├── sermouse.h
│   │   ├── sermouse.rc
│   │   ├── sources
│   │   ├── uart.c
│   │   └── uart.h
│   ├── sidewndr/
│   │   ├── joylog.mc
│   │   ├── makefile
│   │   ├── sidewndr.rc
│   │   ├── sources
│   │   └── swndr3p.c
│   ├── upgrade/
│   │   ├── inpupgrd.src
│   │   ├── makefile
│   │   ├── sources
│   │   ├── upgrade.c
│   │   └── upgrade.rc
│   ├── winkey/
│   │   ├── exe/
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   └── winkeycmn.h
│   │   ├── sys/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── winkeyd.c
│   │   │   ├── winkeyd.h
│   │   │   ├── winkeyd.rc
│   │   │   └── wmi.c
│   │   └── dirs
│   └── dirs
├── kmpi/
│   └── readme.txt
├── ksfilter/
│   ├── inc/
│   │   ├── port/
│   │   │   ├── midi.h
│   │   │   ├── topology.h
│   │   │   └── waveisa.h
│   │   ├── audprop.h
│   │   ├── fakeks.h
│   │   ├── ksdsp.h
│   │   ├── portcls.h
│   │   ├── portclsp.h
│   │   ├── portstd.h
│   │   ├── unknown.h
│   │   ├── waveport.h
│   │   └── wdmriff.h
│   ├── inf/
│   │   ├── usa/
│   │   │   ├── freedom.txt
│   │   │   ├── ksfnspec.txt
│   │   │   ├── ksolay.txt
│   │   │   ├── swenum.txt
│   │   │   └── trimedia.txt
│   │   ├── freedom.inx
│   │   ├── ksfnspec.inx
│   │   ├── ksolay.inx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── sources
│   │   ├── swenum.inx
│   │   └── trimedia.inx
│   ├── ks/
│   │   ├── guids/
│   │   │   ├── ddk/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── sdk/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── ksguid.c
│   │   │   └── sources.inc
│   │   ├── kdexts/
│   │   │   ├── avsapi.cpp
│   │   │   ├── avsutil.h
│   │   │   ├── ks.def
│   │   │   ├── ksapi.c
│   │   │   ├── kskdx.c
│   │   │   ├── kskdx.h
│   │   │   ├── kskdx.rc
│   │   │   ├── logapi.cpp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── strlib.c
│   │   ├── memphis/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── millen/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── nt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── test/
│   │   │   ├── ksmemtst.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── memtest.c
│   │   │   └── sources
│   │   ├── win98se/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── alloc.c
│   │   ├── api.c
│   │   ├── automat.cpp
│   │   ├── busenum.c
│   │   ├── clock.c
│   │   ├── connect.c
│   │   ├── device.c
│   │   ├── dirs
│   │   ├── event.c
│   │   ├── image.c
│   │   ├── irp.c
│   │   ├── kcom.cpp
│   │   ├── ks.rc
│   │   ├── ks.src
│   │   ├── kslog.cpp
│   │   ├── ksp.h
│   │   ├── ksperflog.h
│   │   ├── ksshell.doc
│   │   ├── kswmi.h
│   │   ├── method.c
│   │   ├── property.c
│   │   ├── resource.c
│   │   ├── resource.h
│   │   ├── shdevice.cpp
│   │   ├── shffact.cpp
│   │   ├── shfilt.cpp
│   │   ├── shmisc.cpp
│   │   ├── shpin.cpp
│   │   ├── shpipe.cpp
│   │   ├── shqueue.cpp
│   │   ├── shreq.cpp
│   │   ├── shsplit.cpp
│   │   ├── sources.inc
│   │   ├── thread.c
│   │   └── topology.c
│   ├── ksdrmhlp/
│   │   ├── drmhelp.def
│   │   ├── ksdrmhlp.c
│   │   ├── makefile
│   │   └── sources
│   ├── ksdsp/
│   │   ├── doc/
│   │   │   └── ksdsp.doc
│   │   ├── epd/
│   │   │   ├── cancl.c
│   │   │   ├── epd.c
│   │   │   ├── epd.rc
│   │   │   ├── epdstr.c
│   │   │   ├── filehndl.c
│   │   │   ├── interface.c
│   │   │   ├── intrp.c
│   │   │   ├── ioctl.c
│   │   │   ├── loader.c
│   │   │   ├── makefile
│   │   │   ├── memtest.c
│   │   │   ├── message.c
│   │   │   ├── pool.c
│   │   │   ├── pool.h
│   │   │   ├── private.h
│   │   │   └── sources
│   │   ├── firmware/
│   │   │   ├── tm1/
│   │   │   │   ├── audiodrv/
│   │   │   │   │   ├── bin/
│   │   │   │   │   │   ├── audiodrv.cob
│   │   │   │   │   │   ├── audmixer.cob
│   │   │   │   │   │   ├── fd-audio.bin
│   │   │   │   │   │   └── ksaudio.cob
│   │   │   │   │   ├── audiodrv.def
│   │   │   │   │   ├── audiodrv.rc
│   │   │   │   │   ├── filtdesc.c
│   │   │   │   │   ├── genfd.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   └── resource.h
│   │   │   │   ├── kernel/
│   │   │   │   │   ├── bin/
│   │   │   │   │   │   ├── cmdline.cob
│   │   │   │   │   │   ├── hostdma.cob
│   │   │   │   │   │   ├── mmosa.exe
│   │   │   │   │   │   └── tmiic.cob
│   │   │   │   │   ├── kernel.def
│   │   │   │   │   ├── kernel.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── inc/
│   │   │   ├── tm/
│   │   │   │   └── mmio.h
│   │   │   ├── dspkinit.h
│   │   │   ├── epd.h
│   │   │   ├── irq.h
│   │   │   ├── ksdsp.h
│   │   │   ├── ksdspmsg.h
│   │   │   └── memtest.h
│   │   ├── tests/
│   │   │   ├── dspmon/
│   │   │   │   ├── dspmon.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── epdtest/
│   │   │   │   ├── cobtest.h
│   │   │   │   ├── epdtest.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   └── dirs
│   ├── matlab/
│   │   └── src/
│   │       ├── bitand.m
│   │       ├── bitor.m
│   │       ├── blsrc.m
│   │       ├── coeff.m
│   │       ├── common.m
│   │       ├── ftos.m
│   │       ├── ifilter.m
│   │       └── test.m
│   ├── midipass/
│   │   ├── common.h
│   │   ├── connect.c
│   │   ├── func.c
│   │   ├── guids.c
│   │   ├── guids.h
│   │   ├── makefile
│   │   ├── midipass.def
│   │   ├── private.h
│   │   └── sources
│   ├── miniport/
│   │   ├── freedom/
│   │   │   └── dsp/
│   │   │       ├── blsrc/
│   │   │       │   ├── src.c
│   │   │       │   ├── src.dsp
│   │   │       │   ├── srccoef.h
│   │   │       │   ├── test.c
│   │   │       │   ├── testdata.asc
│   │   │       │   └── testout.asc
│   │   │       ├── 2181_hdr.dsp
│   │   │       ├── ad1843.h
│   │   │       ├── codec.c
│   │   │       ├── debug.c
│   │   │       ├── freedom.c
│   │   │       ├── freedom.h
│   │   │       ├── freedom.sys
│   │   │       ├── init.dsp
│   │   │       ├── isr.dsp
│   │   │       ├── makefile
│   │   │       ├── message.c
│   │   │       ├── ntdefs.h
│   │   │       ├── portio.dsp
│   │   │       └── private.h
│   │   ├── msg711/
│   │   │   ├── makefile
│   │   │   ├── msg711.cpp
│   │   │   ├── msg711.def
│   │   │   ├── msg711.inf
│   │   │   ├── msg711.rc
│   │   │   └── sources
│   │   ├── soundprt/
│   │   │   ├── alpha500.reg
│   │   │   ├── common.h
│   │   │   ├── cs423x.reg
│   │   │   ├── device.c
│   │   │   ├── hardware.c
│   │   │   ├── makefile
│   │   │   ├── ppc.reg
│   │   │   ├── private.h
│   │   │   ├── soundprt.def
│   │   │   ├── soundprt.rc
│   │   │   ├── sources
│   │   │   ├── sp7auto.reg
│   │   │   └── sp9.reg
│   │   └── dirs
│   ├── msdalloc/
│   │   ├── device.c
│   │   ├── makefile
│   │   ├── msdalloc.c
│   │   ├── msdalloc.def
│   │   ├── msdalloc.h
│   │   ├── msdalloc.rc
│   │   └── sources
│   ├── msfsio/
│   │   ├── device.cpp
│   │   ├── filter.cpp
│   │   ├── makefile
│   │   ├── msfsio.h
│   │   ├── msfsio.rc
│   │   └── sources
│   ├── mskssrv/
│   │   ├── device.c
│   │   ├── makefile
│   │   ├── mskssrv.c
│   │   ├── mskssrv.def
│   │   ├── mskssrv.h
│   │   ├── mskssrv.rc
│   │   └── sources
│   ├── msmpu401/
│   │   ├── common.h
│   │   ├── device.c
│   │   ├── filter.c
│   │   ├── hardware.c
│   │   ├── makefile
│   │   ├── mpuirq5.reg
│   │   ├── mpuirq7.reg
│   │   ├── msmpu401.c
│   │   ├── msmpu401.def
│   │   ├── msmpu401.reg
│   │   ├── private.h
│   │   └── sources
│   ├── mspclock/
│   │   ├── memphis/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── nt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── device.c
│   │   ├── dirs
│   │   ├── mspclock.c
│   │   ├── mspclock.def
│   │   ├── mspclock.h
│   │   ├── mspclock.rc
│   │   └── sources.inc
│   ├── mspqm/
│   │   ├── memphis/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── nt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── device.c
│   │   ├── dirs
│   │   ├── mspqm.c
│   │   ├── mspqm.def
│   │   ├── mspqm.h
│   │   ├── mspqm.rc
│   │   └── sources.inc
│   ├── msriffwv/
│   │   ├── device.c
│   │   ├── filter.c
│   │   ├── makefile
│   │   ├── msriffwv.c
│   │   ├── msriffwv.def
│   │   ├── msriffwv.h
│   │   ├── msriffwv.rc
│   │   └── sources
│   ├── mstee/
│   │   ├── device.c
│   │   ├── filter.c
│   │   ├── makefile
│   │   ├── mstee.rc
│   │   ├── pins.c
│   │   ├── private.h
│   │   └── sources
│   ├── swenum/
│   │   ├── memphis/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── nt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── private.h
│   │   ├── sources.inc
│   │   ├── swenum.c
│   │   ├── swenum.def
│   │   ├── swenum.mk
│   │   └── swenum.rc
│   ├── tests/
│   │   ├── avshws/
│   │   │   ├── avshws.h
│   │   │   ├── avshws.htm
│   │   │   ├── avshws.inf
│   │   │   ├── avshws.rc
│   │   │   ├── capture.cpp
│   │   │   ├── capture.h
│   │   │   ├── device.cpp
│   │   │   ├── device.h
│   │   │   ├── filter.cpp
│   │   │   ├── filter.h
│   │   │   ├── hwsim.cpp
│   │   │   ├── hwsim.h
│   │   │   ├── image.cpp
│   │   │   ├── image.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── avstest/
│   │   │   ├── avssamp.h
│   │   │   ├── avssamp.htm
│   │   │   ├── avssamp.inf
│   │   │   ├── avssamp.rc
│   │   │   ├── device.cpp
│   │   │   ├── filter.cpp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── sources.ddk
│   │   ├── irpperf/
│   │   │   ├── exe/
│   │   │   │   ├── irpsend.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── sys/
│   │   │       ├── irp.c
│   │   │       ├── irp.def
│   │   │       ├── irp.h
│   │   │       ├── makefile
│   │   │       └── sources
│   │   ├── irqperf/
│   │   │   ├── exe/
│   │   │   │   ├── irqtest.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── sys/
│   │   │   │   ├── device.c
│   │   │   │   ├── makefile
│   │   │   │   ├── private.h
│   │   │   │   ├── sources
│   │   │   │   └── stat.h
│   │   │   └── dirs
│   │   ├── kcomtest/
│   │   │   ├── kcomtest.cpp
│   │   │   ├── kcomtest.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── p5perf/
│   │       ├── default.mk
│   │       ├── makefile
│   │       ├── p5cnt.c
│   │       ├── p5perf.asm
│   │       ├── p5perf.h
│   │       └── private.h
│   └── dirs
├── net/
│   ├── irda/
│   │   ├── irsir/
│   │   │   ├── daytona/
│   │   │   │   ├── brinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── chsinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── chtinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── csinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dainf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── elinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── esinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── fiinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── frinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── gerinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── huinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── itinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── jpninf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── necinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── nlinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── noinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── plinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── psuinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── ptinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── ruinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── svinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── trinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── tstinf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── usainf/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── usa/
│   │   │   │   └── netirsir.txt
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── netirsir.inx
│   │   │   └── sources.inc
│   │   ├── mknet/
│   │   │   ├── inf/
│   │   │   │   ├── usa/
│   │   │   │   │   └── irmk7w2k.txt
│   │   │   │   ├── irmk7w2k.inx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── sys/
│   │   │   │   ├── dbg.c
│   │   │   │   ├── dbg.h
│   │   │   │   ├── interrup.c
│   │   │   │   ├── irmk7.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── mk7.h
│   │   │   │   ├── mk7comm.c
│   │   │   │   ├── mk7comm.h
│   │   │   │   ├── mkinit.c
│   │   │   │   ├── mkmini.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── protot.h
│   │   │   │   ├── queue.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── send.c
│   │   │   │   ├── sir.c
│   │   │   │   ├── sources
│   │   │   │   ├── util.c
│   │   │   │   ├── wincomm.h
│   │   │   │   ├── winoids.c
│   │   │   │   ├── winpci.c
│   │   │   │   ├── winpci.h
│   │   │   │   └── winreg.c
│   │   │   └── dirs
│   │   ├── nscirda/
│   │   │   ├── usa/
│   │   │   │   └── irnsc.txt
│   │   │   ├── irnsc.inx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── sigmatel/
│   │   │   ├── inf/
│   │   │   │   ├── usa/
│   │   │   │   │   └── irstusb.txt
│   │   │   │   ├── irstusb.inx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── sys/
│   │   │   │   ├── convert.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── diags.c
│   │   │   │   ├── diags.h
│   │   │   │   ├── diagsioctl.h
│   │   │   │   ├── hwio.c
│   │   │   │   ├── ircommon.h
│   │   │   │   ├── irmisc.c
│   │   │   │   ├── irndis.h
│   │   │   │   ├── irusb.c
│   │   │   │   ├── irusb.h
│   │   │   │   ├── irusb.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── openclos.c
│   │   │   │   ├── receive.c
│   │   │   │   ├── request.c
│   │   │   │   ├── resource.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── rwir.c
│   │   │   │   ├── send.c
│   │   │   │   ├── settings.c
│   │   │   │   ├── sources
│   │   │   │   └── stir4200.h
│   │   │   └── dirs
│   │   ├── via/
│   │   │   ├── inf/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── viafir2k.inx
│   │   │   └── dirs
│   │   └── dirs
│   ├── ms/
│   │   ├── e100bex/
│   │   │   ├── 50/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── sources.ddk
│   │   │   ├── 51/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── sources.ddk
│   │   │   ├── kd/
│   │   │   │   ├── e100kd.c
│   │   │   │   ├── e100kd.def
│   │   │   │   ├── e100kd.h
│   │   │   │   ├── e100kd.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   ├── i386/
│   │   │   │   │   └── mp_pm.lib
│   │   │   │   └── ia64/
│   │   │   │       └── mp_pm.lib
│   │   │   ├── private/
│   │   │   │   ├── makefile
│   │   │   │   ├── mp_pm.c
│   │   │   │   ├── notes.txt
│   │   │   │   ├── relnote1.doc
│   │   │   │   └── sources
│   │   │   ├── testwmi/
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.htm
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── testwmi.cpp
│   │   │   │   ├── testwmi.h
│   │   │   │   ├── testwmi.rc
│   │   │   │   └── wmicode.cpp
│   │   │   ├── dirs
│   │   │   ├── e100.mof
│   │   │   ├── e100.rc
│   │   │   ├── e100_557.h
│   │   │   ├── e100_def.h
│   │   │   ├── e100_equ.h
│   │   │   ├── e100_sup.h
│   │   │   ├── e100bex.htm
│   │   │   ├── eeprom.c
│   │   │   ├── mp.h
│   │   │   ├── mp_cmn.h
│   │   │   ├── mp_dbg.c
│   │   │   ├── mp_dbg.h
│   │   │   ├── mp_def.h
│   │   │   ├── mp_init.c
│   │   │   ├── mp_main.c
│   │   │   ├── mp_nic.c
│   │   │   ├── mp_nic.h
│   │   │   ├── mp_req.c
│   │   │   ├── net557ex.inf
│   │   │   ├── offload.c
│   │   │   ├── offload.h
│   │   │   ├── physet.c
│   │   │   ├── precomp.h
│   │   │   └── routines.c
│   │   ├── ne2000/
│   │   │   ├── card.c
│   │   │   ├── interrup.c
│   │   │   ├── keywords.h
│   │   │   ├── makefile
│   │   │   ├── ne2000.c
│   │   │   ├── ne2000.htm
│   │   │   ├── ne2000.rc
│   │   │   ├── ne2000hw.h
│   │   │   ├── ne2000sw.h
│   │   │   ├── netnovel.inf
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── dirs
│   │   └── project.mk
│   ├── nec/
│   │   ├── detect/
│   │   │   ├── nia35det/
│   │   │   │   ├── nec_98/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── nia35det.c
│   │   │   │   ├── nia35det.def
│   │   │   │   ├── nia35det.rc
│   │   │   │   └── sources.inc
│   │   │   ├── nibcdet/
│   │   │   │   ├── nec_98/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── nibcdet.c
│   │   │   │   ├── nibcdet.def
│   │   │   │   ├── nibcdet.rc
│   │   │   │   └── sources.inc
│   │   │   ├── r81wdet/
│   │   │   │   ├── nec_98/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── r81wdet.c
│   │   │   │   ├── r81wdet.def
│   │   │   │   ├── r81wdet.rc
│   │   │   │   └── sources.inc
│   │   │   └── dirs
│   │   ├── drivers/
│   │   │   ├── debug/
│   │   │   │   ├── b80crdr.pdb
│   │   │   │   ├── b80crdr.sys
│   │   │   │   ├── b80nibc.pdb
│   │   │   │   ├── b80nibc.sys
│   │   │   │   ├── b80r81j.pdb
│   │   │   │   ├── b80r81j.sys
│   │   │   │   ├── b80r81w.pdb
│   │   │   │   ├── b80r81w.sys
│   │   │   │   ├── nia35.pdb
│   │   │   │   ├── nia35.sys
│   │   │   │   ├── r8100cfg.chm
│   │   │   │   ├── r8100cfg.cpl
│   │   │   │   └── r8100cfg.pdb
│   │   │   ├── jpn/
│   │   │   │   └── netnec98.txt
│   │   │   ├── nec_98/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── retail/
│   │   │   │   ├── b80crdr.pdb
│   │   │   │   ├── b80crdr.sys
│   │   │   │   ├── b80nibc.pdb
│   │   │   │   ├── b80nibc.sys
│   │   │   │   ├── b80r81j.pdb
│   │   │   │   ├── b80r81j.sys
│   │   │   │   ├── b80r81w.pdb
│   │   │   │   ├── b80r81w.sys
│   │   │   │   ├── nia35.pdb
│   │   │   │   ├── nia35.sys
│   │   │   │   ├── r8100cfg.chm
│   │   │   │   ├── r8100cfg.cpl
│   │   │   │   └── r8100cfg.pdb
│   │   │   ├── usa/
│   │   │   │   └── netnec98.txt
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── netnec98.inx
│   │   │   └── sources.inc
│   │   └── dirs
│   ├── sna/
│   │   ├── ibmmg/
│   │   │   ├── i386/
│   │   │   │   └── ibmsync.sys
│   │   │   ├── usa/
│   │   │   │   └── ibmsync.txt
│   │   │   ├── ibmsync.inx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── mgate/
│   │   │   ├── i386/
│   │   │   │   ├── mgsync5.sys
│   │   │   │   └── slpp.dll
│   │   │   ├── usa/
│   │   │   │   └── mgsync.txt
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mgsync.inx
│   │   │   └── sources
│   │   ├── netmap/
│   │   │   ├── makefile
│   │   │   ├── netmap.inf
│   │   │   ├── nmplcfil.txt
│   │   │   └── sources
│   │   ├── snaupgrd/
│   │   │   ├── i386/
│   │   │   │   ├── ibmmgug.dll
│   │   │   │   ├── ibmmgug.pdb
│   │   │   │   ├── ntsnaupg.dll
│   │   │   │   ├── ntsnaupg.pdb
│   │   │   │   ├── snadlcug.dll
│   │   │   │   └── snadlcug.pdb
│   │   │   ├── makefile
│   │   │   ├── snaupg30.ini
│   │   │   ├── snaupg40.ini
│   │   │   └── sources
│   │   └── dirs
│   └── dirs
├── nlsmsg/
│   ├── io_error_log_messages_{9ae54037-831f-4a3c-8749-041198322ee8}.sld
│   ├── ioerror.c
│   ├── iologmsg.rc
│   ├── makefile
│   ├── ntiologc.mc
│   └── sources
├── parallel/
│   ├── parclass/
│   │   ├── i386/
│   │   │   ├── parloopa.asm
│   │   │   └── sources
│   │   ├── becp.c
│   │   ├── byte.c
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── depend.mk
│   │   ├── devobj.c
│   │   ├── ecp.c
│   │   ├── ecp.h
│   │   ├── epp.c
│   │   ├── errlog.c
│   │   ├── exports.c
│   │   ├── funcdecl.h
│   │   ├── hwecp.c
│   │   ├── hwecp.h
│   │   ├── hwepp.c
│   │   ├── ieee1284.c
│   │   ├── initunld.c
│   │   ├── ioctl.c
│   │   ├── log.h
│   │   ├── makefile
│   │   ├── nibble.c
│   │   ├── openclos.c
│   │   ├── p12843dl.c
│   │   ├── par12843.c
│   │   ├── parclass.c
│   │   ├── parclass.h
│   │   ├── parclass.htm
│   │   ├── parclass.rc
│   │   ├── parharns.c
│   │   ├── parharns.h
│   │   ├── parlog.mc
│   │   ├── parloop.c
│   │   ├── parstl.c
│   │   ├── parstl.h
│   │   ├── pch.h
│   │   ├── pnp.c
│   │   ├── pnpfdo.c
│   │   ├── pnppdo.c
│   │   ├── port.c
│   │   ├── power.c
│   │   ├── ppa3x.c
│   │   ├── queue.c
│   │   ├── queue.h
│   │   ├── readwrit.c
│   │   ├── readwrit.h
│   │   ├── rescan.c
│   │   ├── sources
│   │   ├── spp.c
│   │   ├── sppieee.c
│   │   ├── swecp.c
│   │   ├── swepp.c
│   │   ├── test.c
│   │   ├── test.h
│   │   ├── thread.c
│   │   ├── util.c
│   │   ├── util.h
│   │   ├── wmipdo.c
│   │   └── wmipdo.h
│   ├── parport2/
│   │   ├── adddevice.c
│   │   ├── becp.c
│   │   ├── byte.c
│   │   ├── chipmode.c
│   │   ├── daisychain.c
│   │   ├── datalink.c
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── dispatchredirect.c
│   │   ├── driverentry.c
│   │   ├── ecp.c
│   │   ├── epp.c
│   │   ├── errlog.c
│   │   ├── fdocleanup.c
│   │   ├── fdoclose.c
│   │   ├── fdocreate.c
│   │   ├── fdoioctl.c
│   │   ├── fdopnp.c
│   │   ├── fdopower.c
│   │   ├── fdothread.c
│   │   ├── fdowmi.c
│   │   ├── funcdecl.h
│   │   ├── hwecp.c
│   │   ├── hwepp.c
│   │   ├── ieee1284.c
│   │   ├── irpqueue.c
│   │   ├── legacyzip.c
│   │   ├── makefile
│   │   ├── natsemichipset.c
│   │   ├── nibble.c
│   │   ├── parlog.mc
│   │   ├── parport.c
│   │   ├── parport.h
│   │   ├── parport.htm
│   │   ├── parport.rc
│   │   ├── pch.h
│   │   ├── pdocleanup.c
│   │   ├── pdoclose.c
│   │   ├── pdocreate.c
│   │   ├── pdoexports.c
│   │   ├── pdoioctl.c
│   │   ├── pdopnp.c
│   │   ├── pdopower.c
│   │   ├── pdoquerysetinfo.c
│   │   ├── pnputils.c
│   │   ├── queueclass.c
│   │   ├── queueclass.h
│   │   ├── readwrite.c
│   │   ├── registry.c
│   │   ├── shuttle.c
│   │   ├── shuttle.h
│   │   ├── sources
│   │   ├── spp.c
│   │   ├── sppieee.c
│   │   ├── swecp.c
│   │   ├── swepp.c
│   │   ├── test.c
│   │   ├── thread.c
│   │   ├── unload.c
│   │   ├── utils.c
│   │   └── utils.h
│   ├── parvdm/
│   │   ├── test/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── test.c
│   │   │   └── test.rc
│   │   ├── makefile
│   │   ├── parlog.mc
│   │   ├── parvdm.c
│   │   ├── parvdm.h
│   │   ├── parvdm.rc
│   │   ├── parvdm.sys_{b9d1756d-4d68-4f96-aedd-ba1a17a2b2cd}.sld
│   │   └── sources
│   └── dirs
├── published/
│   ├── ddk/
│   │   ├── inc/
│   │   │   ├── wdm/
│   │   │   │   ├── 1394.w
│   │   │   │   ├── 61883.w
│   │   │   │   ├── avc.w
│   │   │   │   ├── avcstrm.w
│   │   │   │   ├── bdasup.w
│   │   │   │   ├── hidport.w
│   │   │   │   ├── hubbusif.w
│   │   │   │   ├── usbbusif.w
│   │   │   │   ├── usbdlib.w
│   │   │   │   ├── usbdrivr.w
│   │   │   │   └── usbkern.w
│   │   │   ├── classpnp.w
│   │   │   ├── dmusicks.w
│   │   │   ├── dmusprop.w
│   │   │   ├── drmk.w
│   │   │   ├── fltsafe.w
│   │   │   ├── gameport.w
│   │   │   ├── hbaapi.mof
│   │   │   ├── ioaccess.w
│   │   │   ├── kbdmou.w
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mcd.w
│   │   │   ├── parallel.w
│   │   │   ├── portcls.w
│   │   │   ├── punknown.w
│   │   │   ├── scsi.w
│   │   │   ├── scsiwmi.w
│   │   │   ├── sources
│   │   │   ├── srb.w
│   │   │   ├── stdcall.w
│   │   │   ├── stdunk.w
│   │   │   ├── storport.w
│   │   │   ├── video.w
│   │   │   └── videoagp.w
│   │   └── dirs
│   ├── internal/
│   │   ├── inc/
│   │   │   ├── agp.w
│   │   │   ├── dx9xver.w
│   │   │   ├── efsstruc.w
│   │   │   ├── jetwriter.w
│   │   │   ├── ksdrmhlp.w
│   │   │   ├── ksmediap.w
│   │   │   ├── makefile
│   │   │   ├── ntddsnap.w
│   │   │   ├── oemtypes.w
│   │   │   ├── partmgrp.w
│   │   │   ├── rt.h
│   │   │   ├── sources
│   │   │   ├── volprop.w
│   │   │   └── watchdog.w
│   │   └── dirs
│   ├── sdk/
│   │   ├── inc/
│   │   │   ├── 1394wmi.mof
│   │   │   ├── d4drvif.w
│   │   │   ├── d4iface.w
│   │   │   ├── diskguid.w
│   │   │   ├── hidclass.w
│   │   │   ├── hidpddi.w
│   │   │   ├── hidpi.w
│   │   │   ├── hidsdi.w
│   │   │   ├── hidusage.w
│   │   │   ├── ioevent.w
│   │   │   ├── kcom.w
│   │   │   ├── ks.w
│   │   │   ├── ksdebug.w
│   │   │   ├── ksguid.w
│   │   │   ├── ksi.w
│   │   │   ├── ksmedia.w
│   │   │   ├── ksproxy.w
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── ntdd1394.w
│   │   │   ├── ntdd8042.w
│   │   │   ├── ntddaux.w
│   │   │   ├── ntddbeep.w
│   │   │   ├── ntddcdrm.w
│   │   │   ├── ntddcdvd.w
│   │   │   ├── ntddchgr.w
│   │   │   ├── ntdddisk.w
│   │   │   ├── ntddft.w
│   │   │   ├── ntddft2.w
│   │   │   ├── ntddjoy.w
│   │   │   ├── ntddkbd.w
│   │   │   ├── ntddmidi.w
│   │   │   ├── ntddmix.w
│   │   │   ├── ntddmmc.w
│   │   │   ├── ntddmodm.w
│   │   │   ├── ntddmou.w
│   │   │   ├── ntddpar.w
│   │   │   ├── ntddppdt.w
│   │   │   ├── ntddramd.w
│   │   │   ├── ntddredb.mof
│   │   │   ├── ntddsbp2.w
│   │   │   ├── ntddscsi.w
│   │   │   ├── ntddser.w
│   │   │   ├── ntddstor.w
│   │   │   ├── ntddtape.w
│   │   │   ├── ntddvdeo.w
│   │   │   ├── ntddvol.w
│   │   │   ├── ntddwave.w
│   │   │   ├── ntmsapi.w
│   │   │   ├── ntmsmli.w
│   │   │   ├── sources
│   │   │   ├── storprop.w
│   │   │   ├── usb.w
│   │   │   ├── usb100.w
│   │   │   ├── usb200.w
│   │   │   ├── usbdi.w
│   │   │   ├── usbioctl.w
│   │   │   ├── usbiodef.w
│   │   │   ├── usbuser.w
│   │   │   ├── vsbackup.w
│   │   │   ├── vswriter.w
│   │   │   └── xprtdefs.w
│   │   └── dirs
│   └── dirs
├── sac/
│   ├── driver/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cmd.c
│   │   ├── data.c
│   │   ├── dirs
│   │   ├── dispatch.c
│   │   ├── event.c
│   │   ├── init.c
│   │   ├── memory.c
│   │   ├── sac.h
│   │   ├── sacmsg.mc
│   │   ├── sources.inc
│   │   ├── util.c
│   │   └── version.rc
│   ├── uterm/
│   │   ├── common/
│   │   │   ├── inc/
│   │   │   │   ├── except.hxx
│   │   │   │   ├── lhc.h
│   │   │   │   ├── term.h
│   │   │   │   └── xwindows.hxx
│   │   │   ├── lhc/
│   │   │   │   ├── library.c
│   │   │   │   ├── library.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── std.h
│   │   │   │   ├── suite.c
│   │   │   │   └── suite.h
│   │   │   ├── serial/
│   │   │   │   ├── makefile
│   │   │   │   ├── serial.c
│   │   │   │   ├── serial.def
│   │   │   │   ├── serial.rc
│   │   │   │   ├── sources
│   │   │   │   └── std.h
│   │   │   ├── tcpip/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── std.h
│   │   │   │   ├── tcpip.c
│   │   │   │   ├── tcpip.def
│   │   │   │   └── tcpip.rc
│   │   │   ├── term/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── std.h
│   │   │   │   └── term.c
│   │   │   ├── win32/
│   │   │   │   ├── except.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── std.hxx
│   │   │   │   └── xwindows.cxx
│   │   │   ├── dirs
│   │   │   └── sources.inc
│   │   ├── uterm/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── std.hxx
│   │   │   ├── terminal.cxx
│   │   │   ├── terminal.hxx
│   │   │   ├── uterm.cxx
│   │   │   └── uterm.rc
│   │   └── dirs
│   └── dirs
├── serial/
│   ├── mps/
│   │   ├── comtrol/
│   │   │   ├── common/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── peer.exe
│   │   │   │   │   ├── peer.pdb
│   │   │   │   │   ├── portmon.exe
│   │   │   │   │   ├── portmon.pdb
│   │   │   │   │   └── wcom32.exe
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── rocket/
│   │   │   │   ├── driver/
│   │   │   │   │   ├── rk5/
│   │   │   │   │   │   ├── init.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mklog.bat
│   │   │   │   │   │   ├── msg00001.bin
│   │   │   │   │   │   ├── readme50.txt
│   │   │   │   │   │   ├── rocket.map
│   │   │   │   │   │   ├── rocket.pdb
│   │   │   │   │   │   ├── rocklog.h
│   │   │   │   │   │   ├── rocklog.mc
│   │   │   │   │   │   ├── rocklog.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── admin.c
│   │   │   │   │   ├── admin.h
│   │   │   │   │   ├── asic.h
│   │   │   │   │   ├── debuger.c
│   │   │   │   │   ├── debuger.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── hdlc.c
│   │   │   │   │   ├── hdlc.h
│   │   │   │   │   ├── init.c
│   │   │   │   │   ├── init.h
│   │   │   │   │   ├── initc.c
│   │   │   │   │   ├── initc.h
│   │   │   │   │   ├── initrk.c
│   │   │   │   │   ├── initrk.h
│   │   │   │   │   ├── initvs.c
│   │   │   │   │   ├── initvs.h
│   │   │   │   │   ├── ioctl.c
│   │   │   │   │   ├── ioctl.h
│   │   │   │   │   ├── isr.c
│   │   │   │   │   ├── isr.h
│   │   │   │   │   ├── nic.c
│   │   │   │   │   ├── nic.h
│   │   │   │   │   ├── openclos.c
│   │   │   │   │   ├── openclos.h
│   │   │   │   │   ├── opstr.c
│   │   │   │   │   ├── opstr.h
│   │   │   │   │   ├── options.c
│   │   │   │   │   ├── options.h
│   │   │   │   │   ├── pnp.c
│   │   │   │   │   ├── pnp.h
│   │   │   │   │   ├── pnpadd.c
│   │   │   │   │   ├── pnpadd.h
│   │   │   │   │   ├── pnprckt.c
│   │   │   │   │   ├── pnprckt.h
│   │   │   │   │   ├── port.c
│   │   │   │   │   ├── port.h
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── queue.c
│   │   │   │   │   ├── queue.h
│   │   │   │   │   ├── rcktioct.h
│   │   │   │   │   ├── read.c
│   │   │   │   │   ├── read.h
│   │   │   │   │   ├── rocklog.h
│   │   │   │   │   ├── ssci.c
│   │   │   │   │   ├── ssci.h
│   │   │   │   │   ├── utils.c
│   │   │   │   │   ├── utils.h
│   │   │   │   │   ├── waitmask.c
│   │   │   │   │   ├── waitmask.h
│   │   │   │   │   ├── wmi.c
│   │   │   │   │   ├── wmi.h
│   │   │   │   │   ├── write.c
│   │   │   │   │   └── write.h
│   │   │   │   ├── help/
│   │   │   │   │   └── ctmasetp.chm
│   │   │   │   ├── infs/
│   │   │   │   │   ├── usa/
│   │   │   │   │   │   ├── ctmaport.txt
│   │   │   │   │   │   ├── mdmctm1.txt
│   │   │   │   │   │   └── netctmrk.txt
│   │   │   │   │   ├── ctmaport.inx
│   │   │   │   │   ├── ctmrclas.dll
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mdmctm1.inx
│   │   │   │   │   ├── netctmrk.inx
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── setup/
│   │   │   │   │   ├── rk5/
│   │   │   │   │   │   ├── ctmasetp.def
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── addwiz.c
│   │   │   │   │   ├── addwiz.h
│   │   │   │   │   ├── boards.bmp
│   │   │   │   │   ├── comcolor.bmp
│   │   │   │   │   ├── commrkt.h
│   │   │   │   │   ├── comutils.h
│   │   │   │   │   ├── comutils.lib
│   │   │   │   │   ├── devprop.c
│   │   │   │   │   ├── devprop.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dripick.c
│   │   │   │   │   ├── dripick.h
│   │   │   │   │   ├── driprop.c
│   │   │   │   │   ├── driprop.h
│   │   │   │   │   ├── icvs16.bmp
│   │   │   │   │   ├── icvs16a.bmp
│   │   │   │   │   ├── icvs16b.bmp
│   │   │   │   │   ├── icvs16c.bmp
│   │   │   │   │   ├── icvs16d.bmp
│   │   │   │   │   ├── loadr.bat
│   │   │   │   │   ├── loadv.bat
│   │   │   │   │   ├── nt40.c
│   │   │   │   │   ├── nt40.h
│   │   │   │   │   ├── nt50.c
│   │   │   │   │   ├── nt50.h
│   │   │   │   │   ├── opstr.c
│   │   │   │   │   ├── opstr.h
│   │   │   │   │   ├── ourver.h
│   │   │   │   │   ├── portprop.c
│   │   │   │   │   ├── portprop.h
│   │   │   │   │   ├── portsm.bmp
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── rckt2.bmp
│   │   │   │   │   ├── rcktd.bmp
│   │   │   │   │   ├── rckte.bmp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rkthub.bmp
│   │   │   │   │   ├── rktmdmi.bmp
│   │   │   │   │   ├── rktmdmii.bmp
│   │   │   │   │   ├── rktmodem.bmp
│   │   │   │   │   ├── rktport.bmp
│   │   │   │   │   ├── rocku.c
│   │   │   │   │   ├── rocku.h
│   │   │   │   │   ├── setup.aps
│   │   │   │   │   ├── setup.c
│   │   │   │   │   ├── setup.def
│   │   │   │   │   ├── setup.h
│   │   │   │   │   ├── setup.ico
│   │   │   │   │   ├── setup.rc
│   │   │   │   │   ├── setup2.ico
│   │   │   │   │   ├── setupu.c
│   │   │   │   │   ├── setupu.h
│   │   │   │   │   ├── strings.c
│   │   │   │   │   ├── strings.h
│   │   │   │   │   └── vs1000s.bmp
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── cyclades/
│   │   │   ├── y/
│   │   │   │   ├── cyclom-y/
│   │   │   │   │   ├── cd1400.h
│   │   │   │   │   ├── cyclom-y.c
│   │   │   │   │   ├── cyclom-y.h
│   │   │   │   │   ├── cyclom-y.rc
│   │   │   │   │   ├── cyyguid.h
│   │   │   │   │   ├── cyyhw.h
│   │   │   │   │   ├── enum.c
│   │   │   │   │   ├── log.c
│   │   │   │   │   ├── log.h
│   │   │   │   │   ├── log.mc
│   │   │   │   │   ├── log.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msg00001.bin
│   │   │   │   │   ├── pch.h
│   │   │   │   │   ├── pnp.c
│   │   │   │   │   ├── power.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── string.c
│   │   │   │   ├── cyycoins/
│   │   │   │   │   ├── cshelp.txt
│   │   │   │   │   ├── cyfriend.c
│   │   │   │   │   ├── cyfriend.h
│   │   │   │   │   ├── cyycoins.aps
│   │   │   │   │   ├── cyycoins.c
│   │   │   │   │   ├── cyycoins.chm
│   │   │   │   │   ├── cyycoins.def
│   │   │   │   │   ├── cyycoins.hhp
│   │   │   │   │   ├── cyycoins.rc
│   │   │   │   │   ├── cyycoins.rc2
│   │   │   │   │   ├── cyydel.c
│   │   │   │   │   ├── cyydel.h
│   │   │   │   │   ├── cyyhelp.h
│   │   │   │   │   ├── cyyports.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ports.ico
│   │   │   │   │   ├── portstr.h
│   │   │   │   │   ├── pp.c
│   │   │   │   │   ├── pp.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── util.c
│   │   │   │   ├── cyyport/
│   │   │   │   │   ├── cd1400.h
│   │   │   │   │   ├── com3tst.c
│   │   │   │   │   ├── cyserial.h
│   │   │   │   │   ├── cyyflush.c
│   │   │   │   │   ├── cyyhw.h
│   │   │   │   │   ├── cyyimmed.c
│   │   │   │   │   ├── cyyinit.c
│   │   │   │   │   ├── cyyintr.c
│   │   │   │   │   ├── cyyioctl.c
│   │   │   │   │   ├── cyylog.h
│   │   │   │   │   ├── cyylog.mc
│   │   │   │   │   ├── cyylog.rc
│   │   │   │   │   ├── cyymask.c
│   │   │   │   │   ├── cyymodem.c
│   │   │   │   │   ├── cyyopcl.c
│   │   │   │   │   ├── cyypnp.c
│   │   │   │   │   ├── cyyport.h
│   │   │   │   │   ├── cyyport.rc
│   │   │   │   │   ├── cyyportp.h
│   │   │   │   │   ├── cyypower.c
│   │   │   │   │   ├── cyypurge.c
│   │   │   │   │   ├── cyyqset.c
│   │   │   │   │   ├── cyyread.c
│   │   │   │   │   ├── cyyreg.c
│   │   │   │   │   ├── cyyutils.c
│   │   │   │   │   ├── cyywmi.c
│   │   │   │   │   ├── cyywrite.c
│   │   │   │   │   ├── log.c
│   │   │   │   │   ├── log.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msg00001.bin
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   └── sources
│   │   │   │   ├── cyyports/
│   │   │   │   │   ├── advandlg.c
│   │   │   │   │   ├── advandlg.h
│   │   │   │   │   ├── cyfriend.c
│   │   │   │   │   ├── cyfriend.h
│   │   │   │   │   ├── cyyports.c
│   │   │   │   │   ├── cyyports.def
│   │   │   │   │   ├── cyyports.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ports.aps
│   │   │   │   │   ├── ports.ico
│   │   │   │   │   ├── ports.rc
│   │   │   │   │   ├── ports.rc2
│   │   │   │   │   ├── portstr.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── util.c
│   │   │   │   ├── inf/
│   │   │   │   │   ├── cyclom-y.inf
│   │   │   │   │   └── cyyport.inf
│   │   │   │   └── dirs
│   │   │   ├── z/
│   │   │   │   ├── cyclad-z/
│   │   │   │   │   ├── cyclad-z.c
│   │   │   │   │   ├── cyclad-z.h
│   │   │   │   │   ├── cyclad-z.rc
│   │   │   │   │   ├── cyclomz.h
│   │   │   │   │   ├── cyzguid.h
│   │   │   │   │   ├── cyzhw.h
│   │   │   │   │   ├── cyzload.c
│   │   │   │   │   ├── cyzload.h
│   │   │   │   │   ├── enum.c
│   │   │   │   │   ├── log.c
│   │   │   │   │   ├── log.h
│   │   │   │   │   ├── log.mc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msg00001.bin
│   │   │   │   │   ├── pch.h
│   │   │   │   │   ├── pnp.c
│   │   │   │   │   ├── power.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── string.c
│   │   │   │   │   └── zfwint.h
│   │   │   │   ├── cyzcoins/
│   │   │   │   │   ├── cshelp.txt
│   │   │   │   │   ├── cyfriend.c
│   │   │   │   │   ├── cyfriend.h
│   │   │   │   │   ├── cyzcoins.aps
│   │   │   │   │   ├── cyzcoins.c
│   │   │   │   │   ├── cyzcoins.chm
│   │   │   │   │   ├── cyzcoins.def
│   │   │   │   │   ├── cyzcoins.hhp
│   │   │   │   │   ├── cyzcoins.rc
│   │   │   │   │   ├── cyzcoins.rc2
│   │   │   │   │   ├── cyzdel.c
│   │   │   │   │   ├── cyzdel.h
│   │   │   │   │   ├── cyzhelp.h
│   │   │   │   │   ├── cyzports.h
│   │   │   │   │   ├── do.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ports.ico
│   │   │   │   │   ├── portstr.h
│   │   │   │   │   ├── pp.c
│   │   │   │   │   ├── pp.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── util.c
│   │   │   │   │   └── zlogic.cyz
│   │   │   │   ├── cyzport/
│   │   │   │   │   ├── cyclomz.h
│   │   │   │   │   ├── cyserial.h
│   │   │   │   │   ├── cyzflush.c
│   │   │   │   │   ├── cyzhw.h
│   │   │   │   │   ├── cyzimmed.c
│   │   │   │   │   ├── cyzinit.c
│   │   │   │   │   ├── cyzioctl.c
│   │   │   │   │   ├── cyzlog.h
│   │   │   │   │   ├── cyzlog.mc
│   │   │   │   │   ├── cyzlogc.c
│   │   │   │   │   ├── cyzmask.c
│   │   │   │   │   ├── cyzmodem.c
│   │   │   │   │   ├── cyzopcl.c
│   │   │   │   │   ├── cyzpnp.c
│   │   │   │   │   ├── cyzpoll.c
│   │   │   │   │   ├── cyzport.h
│   │   │   │   │   ├── cyzport.rc
│   │   │   │   │   ├── cyzportp.h
│   │   │   │   │   ├── cyzpower.c
│   │   │   │   │   ├── cyzpurge.c
│   │   │   │   │   ├── cyzqset.c
│   │   │   │   │   ├── cyzread.c
│   │   │   │   │   ├── cyzreg.c
│   │   │   │   │   ├── cyzutils.c
│   │   │   │   │   ├── cyzwmi.c
│   │   │   │   │   ├── cyzwrite.c
│   │   │   │   │   ├── log.c
│   │   │   │   │   ├── log.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── msg00001.bin
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── zfwint.h
│   │   │   │   ├── cyzports/
│   │   │   │   │   ├── advandlg.c
│   │   │   │   │   ├── advandlg.h
│   │   │   │   │   ├── cyfriend.c
│   │   │   │   │   ├── cyfriend.h
│   │   │   │   │   ├── cyzhelp.h
│   │   │   │   │   ├── cyzports.c
│   │   │   │   │   ├── cyzports.def
│   │   │   │   │   ├── cyzports.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ports.ico
│   │   │   │   │   ├── ports.rc
│   │   │   │   │   ├── ports.rc2
│   │   │   │   │   ├── portstr.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── util.c
│   │   │   │   ├── inf/
│   │   │   │   │   ├── cyclad-z.inf
│   │   │   │   │   ├── cyzport.inf
│   │   │   │   │   └── zlogic.cyz
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── digi/
│   │   │   ├── async/
│   │   │   │   ├── common/
│   │   │   │   │   ├── 422cxcon.bin
│   │   │   │   │   ├── cxcon.bin
│   │   │   │   │   ├── cxpbios.bin
│   │   │   │   │   ├── cxpfep.bin
│   │   │   │   │   ├── fxcon.bin
│   │   │   │   │   ├── ibmcxcon.bin
│   │   │   │   │   ├── ibmencon.bin
│   │   │   │   │   ├── icxpbios.bin
│   │   │   │   │   ├── icxpfep.bin
│   │   │   │   │   ├── pcibios.bin
│   │   │   │   │   ├── pcifep.bin
│   │   │   │   │   ├── sxbios.bin
│   │   │   │   │   ├── sxfep.bin
│   │   │   │   │   ├── xrbios.bin
│   │   │   │   │   └── xrfep.bin
│   │   │   │   ├── i386/
│   │   │   │   │   ├── dgapci.pdb
│   │   │   │   │   ├── dgapci.sys
│   │   │   │   │   ├── dgclass.dll
│   │   │   │   │   ├── dgconfig.dll
│   │   │   │   │   ├── dgconfig.hlp
│   │   │   │   │   ├── dgconfig.pdb
│   │   │   │   │   ├── dgprpage.dll
│   │   │   │   │   ├── dgsetup.dll
│   │   │   │   │   ├── dgsetup.pdb
│   │   │   │   │   ├── dgupgrd.dll
│   │   │   │   │   ├── dgupgrd.pdb
│   │   │   │   │   ├── digifep5.pdb
│   │   │   │   │   ├── digifep5.sys
│   │   │   │   │   └── ntcx.sys
│   │   │   │   ├── usa/
│   │   │   │   │   ├── dgaport.txt
│   │   │   │   │   ├── dgasync.txt
│   │   │   │   │   └── mdmdigi.txt
│   │   │   │   ├── dgaport.inx
│   │   │   │   ├── dgasync.inx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mdmdigi.inx
│   │   │   │   └── sources
│   │   │   ├── async-nm/
│   │   │   │   ├── makefile
│   │   │   │   ├── netmap.inf
│   │   │   │   ├── nmplcfil.txt
│   │   │   │   └── sources
│   │   │   ├── realport/
│   │   │   │   ├── amd64/
│   │   │   │   │   ├── digirlpt.chm
│   │   │   │   │   ├── digirlpt.cnt
│   │   │   │   │   ├── digirlpt.dll
│   │   │   │   │   ├── digirlpt.pdb
│   │   │   │   │   └── digirlpt.sys
│   │   │   │   ├── i386/
│   │   │   │   │   ├── dgrpsetu.dll
│   │   │   │   │   ├── dgrpsetu.pdb
│   │   │   │   │   ├── dgrpupg.dll
│   │   │   │   │   ├── dgrpupg.pdb
│   │   │   │   │   ├── digirlpt.chm
│   │   │   │   │   ├── digirlpt.cnt
│   │   │   │   │   ├── digirlpt.dll
│   │   │   │   │   ├── digirlpt.pdb
│   │   │   │   │   └── digirlpt.sys
│   │   │   │   ├── ia64/
│   │   │   │   │   ├── digirlpt.chm
│   │   │   │   │   ├── digirlpt.cnt
│   │   │   │   │   ├── digirlpt.dll
│   │   │   │   │   ├── digirlpt.pdb
│   │   │   │   │   └── digirlpt.sys
│   │   │   │   ├── usa/
│   │   │   │   │   ├── digirp.txt
│   │   │   │   │   ├── digirprt.txt
│   │   │   │   │   └── mdmdigi.txt
│   │   │   │   ├── digirp.inx
│   │   │   │   ├── digirprt.inx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mdmdigi.inx
│   │   │   │   └── sources
│   │   │   ├── realport-nm/
│   │   │   │   ├── makefile
│   │   │   │   ├── netmap.inf
│   │   │   │   ├── nmplcfil.txt
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── eqnupg/
│   │   │   ├── makefile
│   │   │   ├── netmap.inf
│   │   │   ├── nmplcfil.txt
│   │   │   └── sources
│   │   ├── equinox/
│   │   │   ├── dtc/
│   │   │   │   ├── asynceqn.inx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── ent/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── i386/
│   │   │   │   ├── eqn.pdb
│   │   │   │   ├── eqn.sys
│   │   │   │   ├── eqnclass.dll
│   │   │   │   ├── eqnclass.pdb
│   │   │   │   ├── eqndiag.exe
│   │   │   │   ├── eqndiag.pdb
│   │   │   │   ├── eqnlogr.exe
│   │   │   │   ├── eqnlogr.pdb
│   │   │   │   ├── eqnloop.exe
│   │   │   │   ├── eqnloop.pdb
│   │   │   │   ├── eqntrace.exe
│   │   │   │   ├── eqnupgrd.dll
│   │   │   │   ├── eqnupgrd.pdb
│   │   │   │   ├── equinox.txt
│   │   │   │   ├── evpnt50i.chm
│   │   │   │   └── evpnt50p.chm
│   │   │   ├── srv/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── wks/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── asynceqn.inx
│   │   │   ├── dirs
│   │   │   ├── eqnport.inx
│   │   │   └── makefile.inc
│   │   ├── moxa/
│   │   │   ├── intellio/
│   │   │   │   ├── admin/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── inte/
│   │   │   │   │   │   │   ├── intecfg.h
│   │   │   │   │   │   │   ├── intestr.h
│   │   │   │   │   │   │   └── intetype.h
│   │   │   │   │   │   ├── moxacfg.h
│   │   │   │   │   │   ├── mxdebug.h
│   │   │   │   │   │   ├── mxdef.h
│   │   │   │   │   │   ├── regcfg.h
│   │   │   │   │   │   ├── regtool.h
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   └── strdef.h
│   │   │   │   │   ├── intellio/
│   │   │   │   │   │   ├── mxicfg/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── mxicfg.cpp
│   │   │   │   │   │   │   ├── mxicfg.def
│   │   │   │   │   │   │   ├── mxicfg.rc
│   │   │   │   │   │   │   ├── mxlist.cpp
│   │   │   │   │   │   │   ├── mxlist.h
│   │   │   │   │   │   │   ├── oem.h
│   │   │   │   │   │   │   ├── oem1.cpp
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   │   ├── mxport/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── mxport.cpp
│   │   │   │   │   │   │   ├── mxport.def
│   │   │   │   │   │   │   ├── mxport.rc
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   │   └── dirs
│   │   │   │   │   ├── intereg/
│   │   │   │   │   │   ├── intecfg.cpp
│   │   │   │   │   │   ├── intestr.cpp
│   │   │   │   │   │   ├── intetype.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── registry/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── regcfg.cpp
│   │   │   │   │   │   ├── regtool.cpp
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   └── strdef.cpp
│   │   │   │   │   └── dirs
│   │   │   │   ├── common/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── c218tnt.cod
│   │   │   │   │   │   └── c320tnt.cod
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── driver/
│   │   │   │   │   ├── mxenum/
│   │   │   │   │   │   ├── enum.c
│   │   │   │   │   │   ├── fileio.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mxenum.c
│   │   │   │   │   │   ├── mxenum.h
│   │   │   │   │   │   ├── mxenum.rc
│   │   │   │   │   │   ├── mxload.c
│   │   │   │   │   │   ├── mxlog.h
│   │   │   │   │   │   ├── mxlog.mc
│   │   │   │   │   │   ├── mxlog.rc
│   │   │   │   │   │   ├── pnp.c
│   │   │   │   │   │   ├── power.c
│   │   │   │   │   │   ├── registry.c
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── string.c
│   │   │   │   │   ├── mxport/
│   │   │   │   │   │   ├── flush.c
│   │   │   │   │   │   ├── ioctl.c
│   │   │   │   │   │   ├── isr.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── modmflow.c
│   │   │   │   │   │   ├── moxa.bmf
│   │   │   │   │   │   ├── moxa.c
│   │   │   │   │   │   ├── moxa.h
│   │   │   │   │   │   ├── moxa.mof
│   │   │   │   │   │   ├── moxa.rc
│   │   │   │   │   │   ├── moxadf.h
│   │   │   │   │   │   ├── moxaext.h
│   │   │   │   │   │   ├── mxdebug.h
│   │   │   │   │   │   ├── mxlog.h
│   │   │   │   │   │   ├── mxlog.mc
│   │   │   │   │   │   ├── mxlog.rc
│   │   │   │   │   │   ├── openclos.c
│   │   │   │   │   │   ├── pnp.c
│   │   │   │   │   │   ├── power.c
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   ├── purge.c
│   │   │   │   │   │   ├── qsfile.c
│   │   │   │   │   │   ├── read.c
│   │   │   │   │   │   ├── registry.c
│   │   │   │   │   │   ├── serlog.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── utils.c
│   │   │   │   │   │   ├── waitmask.c
│   │   │   │   │   │   ├── wmi.c
│   │   │   │   │   │   └── write.c
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── spx/
│   │   │   ├── mps/
│   │   │   │   ├── bindrop/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── io8ports.dll
│   │   │   │   │   │   ├── io8ports.pdb
│   │   │   │   │   │   ├── spdports.dll
│   │   │   │   │   │   ├── spdports.pdb
│   │   │   │   │   │   ├── spxcoins.dll
│   │   │   │   │   │   ├── spxcoins.pdb
│   │   │   │   │   │   ├── spxports.dll
│   │   │   │   │   │   ├── spxports.pdb
│   │   │   │   │   │   ├── spxupchk.dll
│   │   │   │   │   │   ├── spxupchk.pdb
│   │   │   │   │   │   ├── spxupgrd.dll
│   │   │   │   │   │   ├── sxports.dll
│   │   │   │   │   │   └── sxports.pdb
│   │   │   │   │   ├── usa/
│   │   │   │   │   │   ├── spx.txt
│   │   │   │   │   │   └── spxports.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spx.inx
│   │   │   │   │   └── spxports.inx
│   │   │   │   ├── io8/
│   │   │   │   │   ├── incl/
│   │   │   │   │   │   ├── esils.h
│   │   │   │   │   │   ├── io8_card.h
│   │   │   │   │   │   ├── io8_defs.h
│   │   │   │   │   │   ├── io8_nt.h
│   │   │   │   │   │   ├── io8_proto.h
│   │   │   │   │   │   ├── io8_ver.h
│   │   │   │   │   │   ├── serialp.h
│   │   │   │   │   │   ├── spx.h
│   │   │   │   │   │   ├── spx_card.h
│   │   │   │   │   │   ├── spx_defs.h
│   │   │   │   │   │   └── spx_misc.h
│   │   │   │   │   ├── error.c
│   │   │   │   │   ├── flush.c
│   │   │   │   │   ├── immediat.c
│   │   │   │   │   ├── io8_iioc.c
│   │   │   │   │   ├── io8_isr.c
│   │   │   │   │   ├── io8_log.mc
│   │   │   │   │   ├── io8_nt.c
│   │   │   │   │   ├── io8_pnp.c
│   │   │   │   │   ├── io8_powr.c
│   │   │   │   │   ├── io8_ver.rc
│   │   │   │   │   ├── io8_w2k.c
│   │   │   │   │   ├── ioctl.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── modmflow.c
│   │   │   │   │   ├── openclos.c
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── purge.c
│   │   │   │   │   ├── qsfile.c
│   │   │   │   │   ├── read.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spx_disp.c
│   │   │   │   │   ├── spx_iioc.c
│   │   │   │   │   ├── spx_init.c
│   │   │   │   │   ├── spx_pnp.c
│   │   │   │   │   ├── spx_powr.c
│   │   │   │   │   ├── spx_wmi.c
│   │   │   │   │   ├── spxutils.c
│   │   │   │   │   ├── utils.c
│   │   │   │   │   ├── waitmask.c
│   │   │   │   │   └── write.c
│   │   │   │   ├── sx/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── serialp.h
│   │   │   │   │   │   ├── slxos_nt.h
│   │   │   │   │   │   ├── slxosexp.h
│   │   │   │   │   │   ├── sx_card.h
│   │   │   │   │   │   ├── sx_defs.h
│   │   │   │   │   │   ├── sx_ver.h
│   │   │   │   │   │   ├── sxboards.h
│   │   │   │   │   │   └── sxwindow.h
│   │   │   │   │   ├── incl/
│   │   │   │   │   │   ├── spx.h
│   │   │   │   │   │   ├── spx_card.h
│   │   │   │   │   │   ├── spx_defs.h
│   │   │   │   │   │   └── spx_misc.h
│   │   │   │   │   ├── download.c
│   │   │   │   │   ├── error.c
│   │   │   │   │   ├── flush.c
│   │   │   │   │   ├── immediat.c
│   │   │   │   │   ├── ioctl.c
│   │   │   │   │   ├── isr.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── modmflow.c
│   │   │   │   │   ├── openclos.c
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── purge.c
│   │   │   │   │   ├── qsfile.c
│   │   │   │   │   ├── read.c
│   │   │   │   │   ├── si2_z280.c
│   │   │   │   │   ├── si3_t225.c
│   │   │   │   │   ├── si4_cf.c
│   │   │   │   │   ├── slxos_nt.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spx_disp.c
│   │   │   │   │   ├── spx_iioc.c
│   │   │   │   │   ├── spx_init.c
│   │   │   │   │   ├── spx_pnp.c
│   │   │   │   │   ├── spx_powr.c
│   │   │   │   │   ├── spx_wmi.c
│   │   │   │   │   ├── spxutils.c
│   │   │   │   │   ├── sx_iioc.c
│   │   │   │   │   ├── sx_log.mc
│   │   │   │   │   ├── sx_log.rc
│   │   │   │   │   ├── sx_pnp.c
│   │   │   │   │   ├── sx_powr.c
│   │   │   │   │   ├── sx_ver.rc
│   │   │   │   │   ├── sx_w2k.c
│   │   │   │   │   ├── utils.c
│   │   │   │   │   ├── waitmask.c
│   │   │   │   │   └── write.c
│   │   │   │   └── dirs
│   │   │   ├── mps-upg/
│   │   │   │   ├── makefile
│   │   │   │   ├── netmap.inf
│   │   │   │   ├── nmplcfil.txt
│   │   │   │   └── sources
│   │   │   ├── speed/
│   │   │   │   ├── driver/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── esils.h
│   │   │   │   │   │   ├── serialp.h
│   │   │   │   │   │   ├── spd_card.h
│   │   │   │   │   │   ├── spd_defs.h
│   │   │   │   │   │   ├── spd_proto.h
│   │   │   │   │   │   ├── spd_ver.h
│   │   │   │   │   │   └── speedwmi.h
│   │   │   │   │   ├── incl/
│   │   │   │   │   │   ├── os.h
│   │   │   │   │   │   ├── spx.h
│   │   │   │   │   │   ├── spx_card.h
│   │   │   │   │   │   ├── spx_defs.h
│   │   │   │   │   │   └── spx_misc.h
│   │   │   │   │   ├── wmi/
│   │   │   │   │   │   ├── speedwmi.htm/
│   │   │   │   │   │   │   ├── fastcardprop.htm
│   │   │   │   │   │   │   ├── index.htm
│   │   │   │   │   │   │   └── speedportfifoprop.htm
│   │   │   │   │   │   ├── speedwmi.hex
│   │   │   │   │   │   └── speedwmi.vbs
│   │   │   │   │   ├── error.c
│   │   │   │   │   ├── flush.c
│   │   │   │   │   ├── immediat.c
│   │   │   │   │   ├── ioctl.c
│   │   │   │   │   ├── isr.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── modmflow.c
│   │   │   │   │   ├── openclos.c
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── purge.c
│   │   │   │   │   ├── qsfile.c
│   │   │   │   │   ├── read.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spd_cwmi.c
│   │   │   │   │   ├── spd_iioc.c
│   │   │   │   │   ├── spd_log.h
│   │   │   │   │   ├── spd_log.mc
│   │   │   │   │   ├── spd_log.rc
│   │   │   │   │   ├── spd_pnp.c
│   │   │   │   │   ├── spd_powr.c
│   │   │   │   │   ├── spd_ver.rc
│   │   │   │   │   ├── spd_w2k.c
│   │   │   │   │   ├── spd_wmi.c
│   │   │   │   │   ├── speedwmi.bmf
│   │   │   │   │   ├── speedwmi.mof
│   │   │   │   │   ├── spx_disp.c
│   │   │   │   │   ├── spx_iioc.c
│   │   │   │   │   ├── spx_init.c
│   │   │   │   │   ├── spx_pnp.c
│   │   │   │   │   ├── spx_powr.c
│   │   │   │   │   ├── spx_wmi.c
│   │   │   │   │   ├── spxutils.c
│   │   │   │   │   ├── utils.c
│   │   │   │   │   ├── waitmask.c
│   │   │   │   │   └── write.c
│   │   │   │   ├── uartlib/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── private/
│   │   │   │   │   │   │   ├── 16c65x.h
│   │   │   │   │   │   │   ├── 16c95x.h
│   │   │   │   │   │   │   ├── 16cx5x.h
│   │   │   │   │   │   │   ├── os.h
│   │   │   │   │   │   │   └── uartprvt.h
│   │   │   │   │   │   └── public/
│   │   │   │   │   │       ├── lib65x.h
│   │   │   │   │   │       ├── lib95x.h
│   │   │   │   │   │       └── uartlib.h
│   │   │   │   │   ├── 16c65x.c
│   │   │   │   │   ├── 16c95x.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── os.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── uartlib.c
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── stln/
│   │   │   └── dirs
│   │   └── dirs
│   ├── ser101/
│   │   ├── nec_98/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── error.c
│   │   ├── flush.c
│   │   ├── immediat.c
│   │   ├── initunlo.c
│   │   ├── ioctl.c
│   │   ├── isr.c
│   │   ├── legacy.c
│   │   ├── modmflow.c
│   │   ├── openclos.c
│   │   ├── pnp.c
│   │   ├── power.c
│   │   ├── precomp.h
│   │   ├── purge.c
│   │   ├── qsfile.c
│   │   ├── read.c
│   │   ├── registry.c
│   │   ├── serial.h
│   │   ├── serial.rc
│   │   ├── serialp.h
│   │   ├── serlog.mc
│   │   ├── sources.inc
│   │   ├── utils.c
│   │   ├── waitmask.c
│   │   ├── wmi.c
│   │   └── write.c
│   ├── ser71051/
│   │   ├── nec_98/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── comtst.c
│   │   ├── comtst2.c
│   │   ├── comtstd.c
│   │   ├── dirs
│   │   ├── error.c
│   │   ├── flush.c
│   │   ├── immediat.c
│   │   ├── initunlo.c
│   │   ├── ioctl.c
│   │   ├── isr.c
│   │   ├── legacy.c
│   │   ├── modmflow.c
│   │   ├── openclos.c
│   │   ├── pktxfer.c
│   │   ├── pnp.c
│   │   ├── power.c
│   │   ├── precomp.h
│   │   ├── purge.c
│   │   ├── qsfile.c
│   │   ├── read.c
│   │   ├── registry.c
│   │   ├── serial.h
│   │   ├── serial.rc
│   │   ├── serialp.h
│   │   ├── serlog.mc
│   │   ├── sources.inc
│   │   ├── tblddcb.c
│   │   ├── tcancel.c
│   │   ├── tcomconf.c
│   │   ├── tctshndw.c
│   │   ├── tdsrhndw.c
│   │   ├── tdtrhndr.c
│   │   ├── tescape.c
│   │   ├── tflush.c
│   │   ├── tgdtrrts.c
│   │   ├── tgetprop.c
│   │   ├── tgetset.c
│   │   ├── tgtfilty.c
│   │   ├── timeout.c
│   │   ├── tinsertr.c
│   │   ├── tinsertw.c
│   │   ├── tinterva.c
│   │   ├── tinttime.c
│   │   ├── tmask.c
│   │   ├── tmskstr.c
│   │   ├── tpurge.c
│   │   ├── tpurge2.c
│   │   ├── tpurge3.c
│   │   ├── tqictime.c
│   │   ├── tresize.c
│   │   ├── trtshndr.c
│   │   ├── tseria1r.c
│   │   ├── tseria1w.c
│   │   ├── tserialb.c
│   │   ├── tserialm.c
│   │   ├── tserialr.c
│   │   ├── tserialw.c
│   │   ├── tseriatr.c
│   │   ├── tseriatw.c
│   │   ├── tsetup.c
│   │   ├── tstbaud.c
│   │   ├── ttimeout.c
│   │   ├── tvdm.c
│   │   ├── twrcntl.c
│   │   ├── utils.c
│   │   ├── waitmask.c
│   │   ├── wmi.c
│   │   └── write.c
│   ├── serenum/
│   │   ├── enum.c
│   │   ├── log.c
│   │   ├── log.h
│   │   ├── makefile
│   │   ├── pch.h
│   │   ├── pnp.c
│   │   ├── power.c
│   │   ├── serenum.c
│   │   ├── serenum.h
│   │   ├── serenum.htm
│   │   ├── serenum.rc
│   │   ├── sources
│   │   └── string.c
│   ├── serial/
│   │   ├── test/
│   │   │   ├── tblddcb.c
│   │   │   ├── tcancel.c
│   │   │   ├── tcomconf.c
│   │   │   ├── tctshndw.c
│   │   │   ├── tdsrhndw.c
│   │   │   ├── tdtrhndr.c
│   │   │   ├── tescape.c
│   │   │   ├── tflush.c
│   │   │   ├── tgdtrrts.c
│   │   │   ├── tgetprop.c
│   │   │   ├── tgetset.c
│   │   │   ├── tgtfilty.c
│   │   │   ├── timeout.c
│   │   │   ├── tinsertr.c
│   │   │   ├── tinsertw.c
│   │   │   ├── tinterva.c
│   │   │   ├── tinttime.c
│   │   │   ├── tmask.c
│   │   │   ├── tmskstr.c
│   │   │   ├── tpurge.c
│   │   │   ├── tpurge2.c
│   │   │   ├── tpurge3.c
│   │   │   ├── tqictime.c
│   │   │   ├── tresize.c
│   │   │   ├── trtshndr.c
│   │   │   ├── tseria1r.c
│   │   │   ├── tseria1w.c
│   │   │   ├── tserialb.c
│   │   │   ├── tserialm.c
│   │   │   ├── tserialr.c
│   │   │   ├── tserialw.c
│   │   │   ├── tseriatr.c
│   │   │   ├── tseriatw.c
│   │   │   ├── tsetup.c
│   │   │   ├── tstbaud.c
│   │   │   ├── ttimeout.c
│   │   │   ├── tvdm.c
│   │   │   └── twrcntl.c
│   │   ├── comtst.c
│   │   ├── comtst2.c
│   │   ├── comtstd.c
│   │   ├── error.c
│   │   ├── flush.c
│   │   ├── immediat.c
│   │   ├── initunlo.c
│   │   ├── ioctl.c
│   │   ├── isr.c
│   │   ├── legacy.c
│   │   ├── log.c
│   │   ├── log.h
│   │   ├── makefile
│   │   ├── modmflow.c
│   │   ├── openclos.c
│   │   ├── pktxfer.c
│   │   ├── pnp.c
│   │   ├── power.c
│   │   ├── precomp.h
│   │   ├── purge.c
│   │   ├── qsfile.c
│   │   ├── read.c
│   │   ├── registry.c
│   │   ├── serial.h
│   │   ├── serial.htm
│   │   ├── serial.rc
│   │   ├── serialp.h
│   │   ├── serlog.mc
│   │   ├── sources
│   │   ├── utils.c
│   │   ├── waitmask.c
│   │   ├── wmi.c
│   │   └── write.c
│   └── dirs
├── smartcrd/
│   ├── bulltlp3/
│   │   ├── bulltlp3.h
│   │   ├── bulltlp3.htm
│   │   ├── bulltlp3.inf
│   │   ├── bulltlp3.rc
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tlp3cb.c
│   │   ├── tlp3log.mc
│   │   └── tlp3nt.c
│   ├── cmbp0/
│   │   ├── cmbp0.rc
│   │   ├── cmbp0log.mc
│   │   ├── cmbp0pnp.c
│   │   ├── cmbp0pnp.h
│   │   ├── cmbp0scr.c
│   │   ├── cmbp0scr.h
│   │   ├── cmbp0wdm.c
│   │   ├── cmbp0wdm.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── pcsc_cm.h
│   │   └── sources
│   ├── gcr410/
│   │   ├── gemcore.c
│   │   ├── gemcore.h
│   │   ├── gemlog.mc
│   │   ├── gioctl09.c
│   │   ├── gioctl09.h
│   │   ├── gntscr09.c
│   │   ├── gntscr09.h
│   │   ├── gntscr09.rc
│   │   ├── gntser.c
│   │   ├── gntser.h
│   │   ├── makefile
│   │   └── sources
│   ├── gcr410p/
│   │   ├── gemcore.c
│   │   ├── gemcore.h
│   │   ├── gemlog.mc
│   │   ├── gioctl0a.c
│   │   ├── gioctl0a.h
│   │   ├── gntscr.h
│   │   ├── gntscr0a.c
│   │   ├── gntscr0a.h
│   │   ├── gntscr0a.rc
│   │   ├── gntser.c
│   │   ├── gntser.h
│   │   ├── makefile
│   │   └── sources
│   ├── gempc430/
│   │   ├── debug.h
│   │   ├── device.h
│   │   ├── driver.cpp
│   │   ├── driver.h
│   │   ├── event.h
│   │   ├── gemcore.cpp
│   │   ├── gemcore.h
│   │   ├── gemlog.mc
│   │   ├── generic.h
│   │   ├── grclass.inf
│   │   ├── grclass.rc
│   │   ├── guid.h
│   │   ├── int.h
│   │   ├── interface.cpp
│   │   ├── interface.h
│   │   ├── iopack.cpp
│   │   ├── iopack.h
│   │   ├── irp.h
│   │   ├── kernel.cpp
│   │   ├── kernel.h
│   │   ├── lock.h
│   │   ├── logger.h
│   │   ├── logger.rc
│   │   ├── lvprot.cpp
│   │   ├── lvprot.h
│   │   ├── makefile
│   │   ├── memory.h
│   │   ├── message.h
│   │   ├── power.h
│   │   ├── protocol.cpp
│   │   ├── protocol.h
│   │   ├── rdrconfig.h
│   │   ├── reader.h
│   │   ├── resource.h
│   │   ├── semaphore.h
│   │   ├── smartcard.cpp
│   │   ├── smartcard.h
│   │   ├── sources
│   │   ├── system.h
│   │   ├── syswdm.h
│   │   ├── thread.cpp
│   │   ├── thread.h
│   │   ├── timer.h
│   │   ├── usbdev.cpp
│   │   ├── usbdev.h
│   │   ├── usbreader.cpp
│   │   ├── usbreader.h
│   │   ├── wdmdebug.cpp
│   │   ├── wdmdebug.h
│   │   ├── wdmdev.h
│   │   ├── wdmevent.cpp
│   │   ├── wdmevent.h
│   │   ├── wdmint.cpp
│   │   ├── wdmint.h
│   │   ├── wdmirp.cpp
│   │   ├── wdmirp.h
│   │   ├── wdmlock.cpp
│   │   ├── wdmlock.h
│   │   ├── wdmlog.cpp
│   │   ├── wdmlog.h
│   │   ├── wdmmem.cpp
│   │   ├── wdmmem.h
│   │   ├── wdmpower.cpp
│   │   ├── wdmpower.h
│   │   ├── wdmsem.cpp
│   │   ├── wdmsem.h
│   │   ├── wdmsys.cpp
│   │   ├── wdmsys.h
│   │   ├── wdmtimer.cpp
│   │   └── wdmtimer.h
│   ├── gpr400/
│   │   ├── gpr.rc
│   │   ├── gprcmd.c
│   │   ├── gprcmd.h
│   │   ├── gprelcmd.c
│   │   ├── gprelcmd.h
│   │   ├── gprnt.c
│   │   ├── gprnt.h
│   │   ├── logmsg.mc
│   │   ├── makefile
│   │   └── sources
│   ├── ifdtest/
│   │   ├── ammi.cpp
│   │   ├── bull.cpp
│   │   ├── errmap.c
│   │   ├── errmap.h
│   │   ├── giesecke.cpp
│   │   ├── ibm.cpp
│   │   ├── ifdmsg.cpp
│   │   ├── ifdrdr.cpp
│   │   ├── ifdscrpt.cpp
│   │   ├── ifdtest.cpp
│   │   ├── ifdtest.dat
│   │   ├── ifdtest.h
│   │   ├── ifdtest.rc
│   │   ├── makefile
│   │   ├── mondex.cpp
│   │   ├── readcard2.ico
│   │   ├── schlumbgr.cpp
│   │   ├── sni.cpp
│   │   └── sources
│   ├── inc/
│   │   ├── smcdbg.h
│   │   ├── smclib.h
│   │   └── smcnt.h
│   ├── lit220/
│   │   ├── l220fltr.c
│   │   ├── l220log.mc
│   │   ├── l220pnp.c
│   │   ├── l220powr.c
│   │   ├── l220scr.c
│   │   ├── l220scr.h
│   │   ├── l220scr.rc
│   │   ├── l220ser.c
│   │   ├── makefile
│   │   ├── resource.h
│   │   └── sources
│   ├── pscr/
│   │   ├── makefile
│   │   ├── pscr.htm
│   │   ├── pscr.inf
│   │   ├── pscr.rc
│   │   ├── pscrcb.c
│   │   ├── pscrcb.h
│   │   ├── pscrcmd.c
│   │   ├── pscrcmd.h
│   │   ├── pscrlog.mc
│   │   ├── pscrnt.c
│   │   ├── pscrnt.h
│   │   ├── pscrrdwr.c
│   │   ├── pscrrdwr.h
│   │   ├── pscrvers.h
│   │   └── sources
│   ├── rnb3531/
│   │   ├── ifddefs.h
│   │   ├── makefile
│   │   ├── rbsclog.mc
│   │   ├── readme.txt
│   │   ├── rnbo3531.c
│   │   ├── rnbo3531.h
│   │   ├── rnbo3531.rc
│   │   └── sources
│   ├── sccmn50m/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── pcsc_cm.h
│   │   ├── sccmcb.c
│   │   ├── sccmlog.mc
│   │   ├── sccmn50m.h
│   │   ├── sccmn50m.rc
│   │   ├── sccmnt5.c
│   │   └── sources
│   ├── sccmusbm/
│   │   ├── makefile
│   │   ├── pcsc_cm.h
│   │   ├── sccmusbm.h
│   │   ├── sccmusbm.rc
│   │   ├── scusbcb.c
│   │   ├── scusbsyn.c
│   │   ├── scusbwdm.c
│   │   └── sources
│   ├── scmstcs/
│   │   ├── cbhndlr.c
│   │   ├── cbhndlr.h
│   │   ├── drivernt.h
│   │   ├── drivernt.rc
│   │   ├── drvnt5.c
│   │   ├── drvnt5.h
│   │   ├── makefile
│   │   ├── serialif.h
│   │   ├── serialnt.c
│   │   ├── serialnt.h
│   │   ├── sources
│   │   ├── srvers.h
│   │   ├── stc.h
│   │   ├── stccmd.c
│   │   ├── stccmd.h
│   │   ├── stclog.mc
│   │   ├── t0hndlr.c
│   │   └── t0hndlr.h
│   ├── scrcp8t/
│   │   ├── cp8tlog.mc
│   │   ├── makefile
│   │   ├── scrcp8t.c
│   │   ├── scrcp8t.h
│   │   ├── scrcp8t.rc
│   │   └── sources
│   ├── smclib/
│   │   ├── vxd/
│   │   │   ├── errmap.h
│   │   │   ├── makefile
│   │   │   ├── smcvxd.c
│   │   │   └── smcvxd.h
│   │   ├── makefile
│   │   ├── smcioctl.c
│   │   ├── smclib.def
│   │   ├── smclib.rc
│   │   ├── smclib_{12360bea-238c-4600-89d0-e4e282e693d0}.sld
│   │   ├── smcnt.c
│   │   ├── smcprot.c
│   │   ├── smcutil.c
│   │   └── sources
│   ├── stcusb/
│   │   ├── common.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stccb.c
│   │   ├── stccb.h
│   │   ├── stccmd.c
│   │   ├── stccmd.h
│   │   ├── stcusb.rc
│   │   ├── stcusblg.mc
│   │   ├── stcusbnt.c
│   │   ├── stcusbnt.h
│   │   ├── usbcom.c
│   │   └── usbcom.h
│   └── dirs
├── sound/
│   └── dirs
├── storage/
│   ├── addfilter/
│   │   ├── addfilter.c
│   │   ├── addfilter.rc
│   │   ├── addfiltr.htm
│   │   ├── makefile
│   │   └── sources
│   ├── cdaudio/
│   │   ├── cdaudio.c
│   │   ├── cdaudio.h
│   │   ├── cdaudio.htm
│   │   ├── cdaudio.rc
│   │   ├── makefile
│   │   └── sources
│   ├── cdrom/
│   │   ├── cdrom.c
│   │   ├── cdrom.h
│   │   ├── cdrom.htm
│   │   ├── cdrom.inf
│   │   ├── data.c
│   │   ├── ioctl.c
│   │   ├── makefile
│   │   ├── mmc.c
│   │   ├── scsicdrm.rc
│   │   ├── sec.c
│   │   ├── sec.h
│   │   ├── sources
│   │   └── trace.h
│   ├── changer/
│   │   ├── cdchgr.c
│   │   ├── cdchgr.h
│   │   ├── cdchgr.rc
│   │   ├── ioctl.c
│   │   ├── makefile
│   │   └── sources
│   ├── class/
│   │   └── filters/
│   │       ├── simbad/
│   │       │   ├── makefile
│   │       │   ├── simbad.c
│   │       │   ├── simbad.h
│   │       │   ├── simbad.rc
│   │       │   └── sources
│   │       └── storagefilter/
│   │           ├── data.c
│   │           ├── filter.c
│   │           ├── filter.h
│   │           ├── filter.rc
│   │           ├── filter_trace.h
│   │           ├── makefile
│   │           ├── regini.ini
│   │           └── sources
│   ├── classpnp/
│   │   ├── autorun.c
│   │   ├── class.c
│   │   ├── class.rc
│   │   ├── class.src
│   │   ├── classp.h
│   │   ├── classpnp.htm
│   │   ├── classwmi.c
│   │   ├── clntirp.c
│   │   ├── create.c
│   │   ├── data.c
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── dictlib.c
│   │   ├── lock.c
│   │   ├── makefile
│   │   ├── obsolete.c
│   │   ├── power.c
│   │   ├── retry.c
│   │   ├── sources
│   │   ├── utils.c
│   │   └── xferpkt.c
│   ├── disk/
│   │   ├── data.c
│   │   ├── disk.c
│   │   ├── disk.h
│   │   ├── disk.htm
│   │   ├── disk.rc
│   │   ├── diskdev.inf
│   │   ├── diskwmi.c
│   │   ├── enum.c
│   │   ├── geometry.c
│   │   ├── makefile
│   │   ├── part.c
│   │   ├── pnp.c
│   │   └── sources
│   ├── diskperf/
│   │   ├── diskperf.c
│   │   ├── diskperf.htm
│   │   ├── diskperf.rc
│   │   ├── makefile
│   │   └── sources
│   ├── doc/
│   │   └── storage class architecture.doc
│   ├── drivearb/
│   │   ├── dll/
│   │   │   ├── arbiter.c
│   │   │   ├── drive.c
│   │   │   ├── drivearb.c
│   │   │   ├── drivearb.def
│   │   │   ├── drivearb.rc
│   │   │   ├── filemap.c
│   │   │   ├── internal.h
│   │   │   ├── makefile
│   │   │   ├── service.c
│   │   │   ├── session.c
│   │   │   ├── sources
│   │   │   └── util.c
│   │   ├── doc/
│   │   │   └── shared storage in blackcomb.doc
│   │   ├── inc/
│   │   │   ├── dlmhdr.h
│   │   │   └── drivearb.h
│   │   ├── lib/
│   │   │   ├── i386/
│   │   │   │   └── dlm.lib
│   │   │   └── ia64/
│   │   │       └── dlm.lib
│   │   ├── test/
│   │   │   ├── arbtest1/
│   │   │   │   ├── arbtest1.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── rsmtest/
│   │   │   │   ├── makefile
│   │   │   │   ├── rsmtest.c
│   │   │   │   └── sources
│   │   │   └── svctest/
│   │   │       ├── makefile
│   │   │       ├── sources
│   │   │       └── svctest.c
│   │   └── readme.txt
│   ├── fdc/
│   │   ├── fdc/
│   │   │   ├── acpi.c
│   │   │   ├── fdc.c
│   │   │   ├── fdc.htm
│   │   │   ├── fdc.inf
│   │   │   ├── fdc.rc
│   │   │   ├── fdc_data.h
│   │   │   ├── makefile
│   │   │   ├── q117_dat.h
│   │   │   ├── q117enum.c
│   │   │   └── sources
│   │   ├── flpydisk/
│   │   │   ├── flo_data.h
│   │   │   ├── floppy.c
│   │   │   ├── floppy.rc
│   │   │   ├── flpydisk.htm
│   │   │   ├── flpydisk.inf
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── flpyenbl.h
│   │   │   ├── ntddfdc.h
│   │   │   └── q117_dat.h
│   │   ├── mode3fdc/
│   │   │   ├── desk2fdc/
│   │   │   │   ├── obsolete/
│   │   │   │   │   └── readme.txt
│   │   │   │   ├── 3mode_fdc2.htm
│   │   │   │   ├── fdc.c
│   │   │   │   ├── fdc.rc
│   │   │   │   ├── fdc_data.h
│   │   │   │   ├── makefile
│   │   │   │   ├── q117_dat.h
│   │   │   │   ├── q117enum.c
│   │   │   │   ├── sources
│   │   │   │   └── tosfdc2.inf
│   │   │   └── dirs
│   │   └── dirs
│   ├── fpfilter/
│   │   ├── fpfilter.c
│   │   ├── fpfilter.cat
│   │   ├── fpfilter.htm
│   │   ├── fpfilter.inf
│   │   ├── fpfilter.rc
│   │   ├── makefile
│   │   └── sources
│   ├── ide/
│   │   ├── atapi/
│   │   │   ├── acpiutil.c
│   │   │   ├── acpiutil.h
│   │   │   ├── atapi.c
│   │   │   ├── atapi.h
│   │   │   ├── atapinit.c
│   │   │   ├── atapinit.h
│   │   │   ├── chanfdo.c
│   │   │   ├── chanfdo.h
│   │   │   ├── crashdmp.c
│   │   │   ├── crashdmp.h
│   │   │   ├── detect.c
│   │   │   ├── detect.h
│   │   │   ├── devpdo.c
│   │   │   ├── devpdo.h
│   │   │   ├── fdopower.c
│   │   │   ├── fdopower.h
│   │   │   ├── hack.c
│   │   │   ├── hack.h
│   │   │   ├── ide.c
│   │   │   ├── idedata.c
│   │   │   ├── idedata.h
│   │   │   ├── ideport.h
│   │   │   ├── ideport.rc
│   │   │   ├── init.c
│   │   │   ├── init.h
│   │   │   ├── internal.c
│   │   │   ├── luext.c
│   │   │   ├── luext.h
│   │   │   ├── makefile
│   │   │   ├── pdopower.c
│   │   │   ├── pdopower.h
│   │   │   ├── port.c
│   │   │   ├── port.h
│   │   │   ├── regutils.c
│   │   │   ├── regutils.h
│   │   │   ├── sources
│   │   │   ├── wmi.c
│   │   │   └── wmi.h
│   │   ├── inc/
│   │   │   ├── ide.h
│   │   │   ├── idep.h
│   │   │   ├── ideuser.h
│   │   │   ├── makefile
│   │   │   ├── msg.mc
│   │   │   └── sources
│   │   ├── miniport/
│   │   │   ├── intel/
│   │   │   │   ├── init.c
│   │   │   │   ├── intel.h
│   │   │   │   ├── intel.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── timing.c
│   │   │   │   └── timing.h
│   │   │   ├── pciide/
│   │   │   │   ├── init.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pciide.h
│   │   │   │   ├── pciide.htm
│   │   │   │   ├── pciide.rc
│   │   │   │   ├── pciidedev.inf
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── pciidex/
│   │   │   ├── bm.c
│   │   │   ├── bm.h
│   │   │   ├── chanpdo.c
│   │   │   ├── chanpdo.h
│   │   │   ├── ctlrfdo.c
│   │   │   ├── ctlrfdo.h
│   │   │   ├── makefile
│   │   │   ├── pciidex.c
│   │   │   ├── pciidex.h
│   │   │   ├── pciidex.rc
│   │   │   ├── pciidex.src
│   │   │   ├── power.c
│   │   │   ├── power.h
│   │   │   ├── sources
│   │   │   ├── sync.c
│   │   │   └── sync.h
│   │   ├── share/
│   │   │   └── util.c
│   │   └── dirs
│   ├── inc/
│   │   └── rbc.h
│   ├── iscsiprt/
│   │   ├── client/
│   │   │   ├── dispatch.c
│   │   │   ├── enum.c
│   │   │   ├── init.c
│   │   │   ├── internal.c
│   │   │   ├── iscsiprt.rc
│   │   │   ├── lock.c
│   │   │   ├── makefile
│   │   │   ├── network.c
│   │   │   ├── pdo.c
│   │   │   ├── pnp.c
│   │   │   ├── port.c
│   │   │   ├── port.h
│   │   │   ├── power.c
│   │   │   ├── prop.c
│   │   │   ├── protocol.c
│   │   │   ├── sources
│   │   │   ├── utils.c
│   │   │   └── wmi.c
│   │   ├── inc/
│   │   │   └── iscsi.h
│   │   ├── inf/
│   │   │   ├── iscsiprt.inf
│   │   │   └── iscsisrv.inf
│   │   ├── server/
│   │   │   ├── dispatch.c
│   │   │   ├── init.c
│   │   │   ├── internal.c
│   │   │   ├── iscsiprt.rc
│   │   │   ├── lock.c
│   │   │   ├── makefile
│   │   │   ├── network.c
│   │   │   ├── pnp.c
│   │   │   ├── port.c
│   │   │   ├── port.h
│   │   │   ├── power.c
│   │   │   ├── protocol.c
│   │   │   ├── sources
│   │   │   ├── sysutils.c
│   │   │   ├── utils.c
│   │   │   └── wmi.c
│   │   ├── serverapp/
│   │   │   ├── makefile
│   │   │   ├── serverapp.c
│   │   │   ├── serverapp.rc
│   │   │   └── sources
│   │   ├── utils/
│   │   │   ├── address.c
│   │   │   ├── address.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   ├── kdext/
│   │   ├── atapi/
│   │   │   ├── atapikd.c
│   │   │   ├── atapikd.rc
│   │   │   ├── atapikd.src
│   │   │   ├── help.c
│   │   │   ├── kdext.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── sources
│   │   │   └── util.c
│   │   ├── minipkd/
│   │   │   ├── help.c
│   │   │   ├── kdext.cpp
│   │   │   ├── makefile
│   │   │   ├── minipkd.c
│   │   │   ├── minipkd.def
│   │   │   ├── minipkd.h
│   │   │   ├── minipkd.rc
│   │   │   ├── pch.h
│   │   │   ├── sources
│   │   │   └── util.c
│   │   ├── redbook/
│   │   │   ├── help.c
│   │   │   ├── kdext.c
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── redbook.c
│   │   │   ├── redbook.rc
│   │   │   ├── redbook.src
│   │   │   └── sources
│   │   ├── sbp2kdx/
│   │   │   ├── makefile
│   │   │   ├── sbp2kdx.c
│   │   │   ├── sbp2kdx.def
│   │   │   ├── sbp2kdx.rc
│   │   │   └── sources
│   │   ├── scsikd/
│   │   │   ├── cdromkd.c
│   │   │   ├── classkd.c
│   │   │   ├── classkd.h
│   │   │   ├── diskkd.c
│   │   │   ├── help.c
│   │   │   ├── him_scb.c
│   │   │   ├── kdext.cpp
│   │   │   ├── makefile
│   │   │   ├── partition.c
│   │   │   ├── pch.h
│   │   │   ├── scsikd.c
│   │   │   ├── scsikd.def
│   │   │   ├── scsikd.h
│   │   │   ├── scsikd.rc
│   │   │   ├── scsikd.src
│   │   │   ├── sources
│   │   │   ├── string.c
│   │   │   ├── trace.c
│   │   │   └── util.c
│   │   ├── stor/
│   │   │   ├── kdext.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── sources
│   │   │   ├── stordbgext.c
│   │   │   ├── stordbgext.rc
│   │   │   └── storkd.src
│   │   └── dirs
│   ├── mcd/
│   │   ├── class/
│   │   │   ├── changers.htm
│   │   │   ├── makefile
│   │   │   ├── mcd.c
│   │   │   ├── mcd.def
│   │   │   ├── mcd.rc
│   │   │   ├── mcd.sld
│   │   │   ├── mcdw2k.c
│   │   │   ├── mcdw2k.h
│   │   │   ├── mcdwmi.c
│   │   │   ├── mchgr.h
│   │   │   ├── readme.txt
│   │   │   └── sources
│   │   ├── drivers/
│   │   │   ├── adicsc/
│   │   │   │   ├── adicsc.c
│   │   │   │   ├── adicsc.h
│   │   │   │   ├── adicsc.inf
│   │   │   │   ├── adicsc.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.htm
│   │   │   │   └── sources
│   │   │   ├── adicvls/
│   │   │   │   ├── adicvls.c
│   │   │   │   ├── adicvls.h
│   │   │   │   ├── adicvls.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── atl/
│   │   │   │   ├── atlmc.c
│   │   │   │   ├── atlmc.h
│   │   │   │   ├── atlmc.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── breece/
│   │   │   │   ├── breecemc.c
│   │   │   │   ├── breecemc.h
│   │   │   │   ├── breecemc.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ddsmc/
│   │   │   │   ├── ddsmc.c
│   │   │   │   ├── ddsmc.h
│   │   │   │   ├── ddsmc.inf
│   │   │   │   ├── ddsmc.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.htm
│   │   │   │   ├── sources
│   │   │   │   └── wmi.c
│   │   │   ├── discmc/
│   │   │   │   ├── discmc.c
│   │   │   │   ├── discmc.h
│   │   │   │   ├── discmc.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── elmsmc/
│   │   │   │   ├── elmsmc.c
│   │   │   │   ├── elmsmc.h
│   │   │   │   ├── elmsmc.inf
│   │   │   │   ├── elmsmc.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.htm
│   │   │   │   └── sources
│   │   │   ├── exabyte/
│   │   │   │   ├── exabyte.c
│   │   │   │   ├── exabyte.h
│   │   │   │   ├── exabyte.inf
│   │   │   │   ├── exabyte.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.htm
│   │   │   │   ├── sources
│   │   │   │   └── wmi.c
│   │   │   ├── hpmc/
│   │   │   │   ├── hpmc.c
│   │   │   │   ├── hpmc.h
│   │   │   │   ├── hpmc.inf
│   │   │   │   ├── hpmc.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.htm
│   │   │   │   └── sources
│   │   │   ├── jvcmc/
│   │   │   │   ├── jvcmc.c
│   │   │   │   ├── jvcmc.h
│   │   │   │   ├── jvcmc.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── libxprmc/
│   │   │   │   ├── libxprmc.c
│   │   │   │   ├── libxprmc.h
│   │   │   │   ├── libxprmc.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── nsmmc/
│   │   │   │   ├── makefile
│   │   │   │   ├── nsmmc.c
│   │   │   │   ├── nsmmc.h
│   │   │   │   ├── nsmmc.inf
│   │   │   │   ├── nsmmc.rc
│   │   │   │   ├── readme.htm
│   │   │   │   └── sources
│   │   │   ├── plasmc/
│   │   │   │   ├── makefile
│   │   │   │   ├── plasmc.c
│   │   │   │   ├── plasmc.h
│   │   │   │   ├── plasmc.rc
│   │   │   │   └── sources
│   │   │   ├── pnrmc/
│   │   │   │   ├── makefile
│   │   │   │   ├── pnrmc.c
│   │   │   │   ├── pnrmc.h
│   │   │   │   ├── pnrmc.rc
│   │   │   │   └── sources
│   │   │   ├── powerfil/
│   │   │   │   ├── makefile
│   │   │   │   ├── powerfil.c
│   │   │   │   ├── powerfil.h
│   │   │   │   ├── powerfil.rc
│   │   │   │   └── sources
│   │   │   ├── qualstar/
│   │   │   │   ├── makefile
│   │   │   │   ├── qlstrmc.c
│   │   │   │   ├── qlstrmc.h
│   │   │   │   ├── qlstrmc.rc
│   │   │   │   └── sources
│   │   │   ├── quantum/
│   │   │   │   ├── makefile
│   │   │   │   ├── qntmmc.c
│   │   │   │   ├── qntmmc.h
│   │   │   │   ├── qntmmc.rc
│   │   │   │   └── sources
│   │   │   ├── seagate/
│   │   │   │   ├── makefile
│   │   │   │   ├── seaddsmc.c
│   │   │   │   ├── seaddsmc.h
│   │   │   │   ├── seaddsmc.rc
│   │   │   │   ├── sources
│   │   │   │   └── wmi.c
│   │   │   ├── snyaitmc/
│   │   │   │   ├── makefile
│   │   │   │   ├── snyaitmc.c
│   │   │   │   ├── snyaitmc.h
│   │   │   │   ├── snyaitmc.rc
│   │   │   │   └── sources
│   │   │   ├── sonymc/
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.htm
│   │   │   │   ├── sonymc.c
│   │   │   │   ├── sonymc.h
│   │   │   │   ├── sonymc.inf
│   │   │   │   ├── sonymc.rc
│   │   │   │   └── sources
│   │   │   ├── spectra/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── spctramc.c
│   │   │   │   ├── spctramc.h
│   │   │   │   └── spctramc.rc
│   │   │   ├── starmatx/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── starmatx.c
│   │   │   │   ├── starmatx.h
│   │   │   │   └── starmatx.rc
│   │   │   ├── stkmc/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stkmc.c
│   │   │   │   ├── stkmc.h
│   │   │   │   └── stkmc.rc
│   │   │   └── dirs
│   │   └── dirs
│   ├── mpath/
│   │   ├── control/
│   │   │   ├── fdo.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mpio.c
│   │   │   ├── mpio.h
│   │   │   ├── mpio.mof
│   │   │   ├── mpio.rc
│   │   │   ├── mpio.src
│   │   │   ├── mpiowmi.c
│   │   │   ├── pdo.c
│   │   │   ├── pdo.mof
│   │   │   ├── pdowmi.h
│   │   │   ├── pdowmi.x
│   │   │   ├── pnp.c
│   │   │   ├── queue.c
│   │   │   ├── recover.c
│   │   │   ├── sources
│   │   │   ├── thread.c
│   │   │   ├── utils.c
│   │   │   ├── wmi.c
│   │   │   ├── wmi.h
│   │   │   └── wmi.x
│   │   ├── device/
│   │   │   ├── makefile
│   │   │   ├── mpdev.c
│   │   │   ├── mpdev.rc
│   │   │   └── sources
│   │   ├── dsm/
│   │   │   ├── dsm.x
│   │   │   ├── gendsm.c
│   │   │   ├── gendsm.h
│   │   │   ├── gendsm.rc
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── wmi.h
│   │   ├── hpdsm/
│   │   │   ├── hpdsm.c
│   │   │   ├── hpdsm.h
│   │   │   ├── hpdsm.inf
│   │   │   ├── hpdsm.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── include/
│   │   │   ├── dsm.h
│   │   │   ├── mpdevf.h
│   │   │   ├── mplib.h
│   │   │   └── mpspf.h
│   │   ├── inf/
│   │   │   ├── mpath.inf
│   │   │   └── mpdev.inf
│   │   ├── lib/
│   │   │   ├── makefile
│   │   │   ├── mplib.c
│   │   │   └── sources
│   │   ├── spfilter/
│   │   │   ├── makefile
│   │   │   ├── mpspfltr.c
│   │   │   ├── mpspfltr.h
│   │   │   ├── mpspfltr.rc
│   │   │   ├── pnp.c
│   │   │   └── sources
│   │   └── dirs
│   ├── newft/
│   │   ├── apispec.doc
│   │   ├── composit.cxx
│   │   ├── espprot.cxx
│   │   ├── ftdisk.cxx
│   │   ├── ftdisk.h
│   │   ├── ftdisk.rc
│   │   ├── ftlog.mc
│   │   ├── ftvol.cxx
│   │   ├── ftwmireg.cxx
│   │   ├── ftwmireg.h
│   │   ├── makefile
│   │   ├── mirror.cxx
│   │   ├── ondisk.cxx
│   │   ├── ondisk.h
│   │   ├── ondisk.hxx
│   │   ├── overlap.cxx
│   │   ├── packet.cxx
│   │   ├── parity.cxx
│   │   ├── partitio.cxx
│   │   ├── redist.cxx
│   │   ├── sources
│   │   ├── stripe.cxx
│   │   ├── stripewp.cxx
│   │   └── volset.cxx
│   ├── partmgr/
│   │   ├── makefile
│   │   ├── partmgr.c
│   │   ├── partmgr.h
│   │   ├── partmgr.rc
│   │   ├── pmwmicnt.c
│   │   ├── pmwmicnt.h
│   │   ├── pmwmireg.c
│   │   ├── pmwmireg.h
│   │   └── sources
│   ├── port/
│   │   ├── diskdump/
│   │   │   ├── diskdump.c
│   │   │   ├── diskdump.h
│   │   │   ├── diskdump.rc
│   │   │   ├── diskdump.src
│   │   │   ├── diskdump.sys_{504e35d7-0fd9-4cad-9ed3-e44212d5f41f}.sld
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── raid/
│   │   │   ├── ext/
│   │   │   │   ├── ext.c
│   │   │   │   ├── ext.rc
│   │   │   │   ├── kdext.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   ├── raidkd.src
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── sldebug.h
│   │   │   │   ├── sldefs.h
│   │   │   │   ├── sldict.h
│   │   │   │   ├── slgateway.h
│   │   │   │   └── storlib.h
│   │   │   ├── port/
│   │   │   │   ├── adapter.c
│   │   │   │   ├── adapter.h
│   │   │   │   ├── bus.c
│   │   │   │   ├── bus.h
│   │   │   │   ├── busenum.c
│   │   │   │   ├── busenum.h
│   │   │   │   ├── common.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── deferred.c
│   │   │   │   ├── deferred.h
│   │   │   │   ├── dma.c
│   │   │   │   ├── dma.h
│   │   │   │   ├── driver.c
│   │   │   │   ├── driver.h
│   │   │   │   ├── eventq.c
│   │   │   │   ├── eventq.h
│   │   │   │   ├── exqueue.c
│   │   │   │   ├── exqueue.h
│   │   │   │   ├── ext.h
│   │   │   │   ├── global.c
│   │   │   │   ├── global.h
│   │   │   │   ├── id.h
│   │   │   │   ├── inline.h
│   │   │   │   ├── ioqueue.c
│   │   │   │   ├── ioqueue.h
│   │   │   │   ├── makefile
│   │   │   │   ├── miniport.c
│   │   │   │   ├── miniport.h
│   │   │   │   ├── port.c
│   │   │   │   ├── portcfg.c
│   │   │   │   ├── portcfg.h
│   │   │   │   ├── power.c
│   │   │   │   ├── power.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── raid.mof
│   │   │   │   ├── raidport.rc
│   │   │   │   ├── raidport.src
│   │   │   │   ├── resource.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── srb.c
│   │   │   │   ├── srb.h
│   │   │   │   ├── unit.c
│   │   │   │   ├── unit.h
│   │   │   │   ├── util.c
│   │   │   │   ├── util.h
│   │   │   │   └── wmi.h
│   │   │   ├── storlib/
│   │   │   │   ├── debug.c
│   │   │   │   ├── dict.c
│   │   │   │   ├── gateway.c
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── sources
│   │   │   │   └── tdict.c
│   │   │   ├── test/
│   │   │   │   ├── exqueue.c
│   │   │   │   ├── makefile
│   │   │   │   ├── raidport.h
│   │   │   │   ├── sources
│   │   │   │   └── tq.c
│   │   │   └── dirs
│   │   ├── scsi/
│   │   │   ├── miniport/
│   │   │   │   ├── advansys/
│   │   │   │   │   ├── asc/
│   │   │   │   │   │   ├── a_cc.h
│   │   │   │   │   │   ├── a_ddinc.h
│   │   │   │   │   │   ├── a_ddlib.h
│   │   │   │   │   │   ├── a_eisa.c
│   │   │   │   │   │   ├── a_init1.c
│   │   │   │   │   │   ├── a_init2.c
│   │   │   │   │   │   ├── a_init3.c
│   │   │   │   │   │   ├── a_irq.h
│   │   │   │   │   │   ├── a_isr.c
│   │   │   │   │   │   ├── a_mcode3.c
│   │   │   │   │   │   ├── a_osdef.h
│   │   │   │   │   │   ├── a_osdep.h
│   │   │   │   │   │   ├── a_q.c
│   │   │   │   │   │   ├── a_qop.c
│   │   │   │   │   │   ├── a_scam.c
│   │   │   │   │   │   ├── a_scam.h
│   │   │   │   │   │   ├── a_scam2.c
│   │   │   │   │   │   ├── a_time.c
│   │   │   │   │   │   ├── a_uc.h
│   │   │   │   │   │   ├── a_ver.h
│   │   │   │   │   │   ├── a_winnt.h
│   │   │   │   │   │   ├── ae_init1.c
│   │   │   │   │   │   ├── asc.c
│   │   │   │   │   │   ├── asc.h
│   │   │   │   │   │   ├── asc.rc
│   │   │   │   │   │   ├── asc1000.h
│   │   │   │   │   │   ├── asc_chip.c
│   │   │   │   │   │   ├── asc_dvc.c
│   │   │   │   │   │   ├── asc_eep.c
│   │   │   │   │   │   ├── asc_inq.c
│   │   │   │   │   │   ├── asc_lram.c
│   │   │   │   │   │   ├── asc_mis.c
│   │   │   │   │   │   ├── asc_res.c
│   │   │   │   │   │   ├── asc_scsi.c
│   │   │   │   │   │   ├── ascbios.h
│   │   │   │   │   │   ├── ascdef.h
│   │   │   │   │   │   ├── ascdep.h
│   │   │   │   │   │   ├── ascinc.h
│   │   │   │   │   │   ├── asclib.h
│   │   │   │   │   │   ├── ascsidef.h
│   │   │   │   │   │   ├── aspiq.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── asc3550/
│   │   │   │   │   │   ├── a_advlib.c
│   │   │   │   │   │   ├── a_advlib.h
│   │   │   │   │   │   ├── a_condor.h
│   │   │   │   │   │   ├── a_init.c
│   │   │   │   │   │   ├── a_mcode.c
│   │   │   │   │   │   ├── a_qswap.h
│   │   │   │   │   │   ├── a_scsi.h
│   │   │   │   │   │   ├── a_ver.h
│   │   │   │   │   │   ├── asc3550.c
│   │   │   │   │   │   ├── asc3550.h
│   │   │   │   │   │   ├── asc3550.rc
│   │   │   │   │   │   ├── d_os_dep.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── agilent/
│   │   │   │   │   ├── afc/
│   │   │   │   │   │   ├── adapinit.c
│   │   │   │   │   │   ├── buildop.h
│   │   │   │   │   │   ├── cdbsetup.c
│   │   │   │   │   │   ├── cdbsetup.h
│   │   │   │   │   │   ├── cdbstate.c
│   │   │   │   │   │   ├── cdbstate.h
│   │   │   │   │   │   ├── cfimq.c
│   │   │   │   │   │   ├── cfinit.c
│   │   │   │   │   │   ├── cfunc.c
│   │   │   │   │   │   ├── cfunc.h
│   │   │   │   │   │   ├── cmntrans.c
│   │   │   │   │   │   ├── cmntrans.h
│   │   │   │   │   │   ├── control.c
│   │   │   │   │   │   ├── cstate.c
│   │   │   │   │   │   ├── cstate.h
│   │   │   │   │   │   ├── cstest.c
│   │   │   │   │   │   ├── cstring.c
│   │   │   │   │   │   ├── cstring.h
│   │   │   │   │   │   ├── dbgsport.c
│   │   │   │   │   │   ├── devstate.c
│   │   │   │   │   │   ├── devstate.h
│   │   │   │   │   │   ├── dvrentry.c
│   │   │   │   │   │   ├── err_code.h
│   │   │   │   │   │   ├── fcapi.h
│   │   │   │   │   │   ├── fcciimpl.h
│   │   │   │   │   │   ├── fcciioct.c
│   │   │   │   │   │   ├── fccint.h
│   │   │   │   │   │   ├── fcmain.c
│   │   │   │   │   │   ├── fcmain.h
│   │   │   │   │   │   ├── fcstruct.c
│   │   │   │   │   │   ├── fcstruct.h
│   │   │   │   │   │   ├── findadap.c
│   │   │   │   │   │   ├── flashsvc.c
│   │   │   │   │   │   ├── flashsvc.h
│   │   │   │   │   │   ├── fmtfill.c
│   │   │   │   │   │   ├── fmtfill.h
│   │   │   │   │   │   ├── fwspec.h
│   │   │   │   │   │   ├── fwstub.c
│   │   │   │   │   │   ├── fwstub.h
│   │   │   │   │   │   ├── globals.h
│   │   │   │   │   │   ├── hbaapi.h
│   │   │   │   │   │   ├── hhba5100.rc
│   │   │   │   │   │   ├── hhba5100.ver
│   │   │   │   │   │   ├── hotplug4.c
│   │   │   │   │   │   ├── hotplug4.h
│   │   │   │   │   │   ├── hpfcctl.h
│   │   │   │   │   │   ├── hppif3p.h
│   │   │   │   │   │   ├── hppifevt.h
│   │   │   │   │   │   ├── hppifio.h
│   │   │   │   │   │   ├── i21285.h
│   │   │   │   │   │   ├── i21554.h
│   │   │   │   │   │   ├── ioctl.c
│   │   │   │   │   │   ├── ip.c
│   │   │   │   │   │   ├── ip.h
│   │   │   │   │   │   ├── ipstate.c
│   │   │   │   │   │   ├── ipstate.h
│   │   │   │   │   │   ├── isr.c
│   │   │   │   │   │   ├── linksvc.c
│   │   │   │   │   │   ├── linksvc.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mapping.c
│   │   │   │   │   │   ├── mapping.h
│   │   │   │   │   │   ├── memmap.c
│   │   │   │   │   │   ├── memmap.h
│   │   │   │   │   │   ├── notes.txt
│   │   │   │   │   │   ├── ntdebug.c
│   │   │   │   │   │   ├── ntdebug.h
│   │   │   │   │   │   ├── ntioctl.h
│   │   │   │   │   │   ├── osapi.c
│   │   │   │   │   │   ├── osapi.h
│   │   │   │   │   │   ├── oscalls.c
│   │   │   │   │   │   ├── osflags.h
│   │   │   │   │   │   ├── osstruct.h
│   │   │   │   │   │   ├── ostypes.h
│   │   │   │   │   │   ├── pktstate.c
│   │   │   │   │   │   ├── pktstate.h
│   │   │   │   │   │   ├── protos.h
│   │   │   │   │   │   ├── queue.c
│   │   │   │   │   │   ├── queue.h
│   │   │   │   │   │   ├── readreg.h
│   │   │   │   │   │   ├── resetbus.c
│   │   │   │   │   │   ├── sa110.h
│   │   │   │   │   │   ├── sanapi.h
│   │   │   │   │   │   ├── sanioctl.c
│   │   │   │   │   │   ├── sanioctl.h
│   │   │   │   │   │   ├── sf_fcp.c
│   │   │   │   │   │   ├── sf_fcp.h
│   │   │   │   │   │   ├── sfstate.c
│   │   │   │   │   │   ├── sfstate.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sources~
│   │   │   │   │   │   ├── startio.c
│   │   │   │   │   │   ├── state.c
│   │   │   │   │   │   ├── state.h
│   │   │   │   │   │   ├── tgtstate.c
│   │   │   │   │   │   ├── tgtstate.h
│   │   │   │   │   │   ├── timersvc.c
│   │   │   │   │   │   ├── timersvc.h
│   │   │   │   │   │   ├── tlstruct.c
│   │   │   │   │   │   └── tlstruct.h
│   │   │   │   │   └── dirs
│   │   │   │   ├── aha154x/
│   │   │   │   │   ├── wmitest/
│   │   │   │   │   │   ├── aha154dc.c
│   │   │   │   │   │   ├── aha154dc.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── aha154x.c
│   │   │   │   │   ├── aha154x.h
│   │   │   │   │   ├── aha154x.htm
│   │   │   │   │   ├── aha154x.inf
│   │   │   │   │   ├── aha154x.mof
│   │   │   │   │   ├── aha154x.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── support.c
│   │   │   │   │   ├── support.h
│   │   │   │   │   ├── txtsetup.oem
│   │   │   │   │   └── wmi.c
│   │   │   │   ├── atapi/
│   │   │   │   │   ├── ataboot_{e2ec7520-2044-4519-a503-71fc9c01618a}.sld
│   │   │   │   │   ├── atapi.c
│   │   │   │   │   ├── atapi.h
│   │   │   │   │   ├── atapi.rc
│   │   │   │   │   ├── intel.c
│   │   │   │   │   ├── intel.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── hbaapi_sample/
│   │   │   │   │   ├── hbakit.zip
│   │   │   │   │   └── wmi.c
│   │   │   │   ├── hipoint/
│   │   │   │   │   ├── hpt3xx/
│   │   │   │   │   │   ├── inc/
│   │   │   │   │   │   │   ├── dam.h
│   │   │   │   │   │   │   ├── dam.hpp
│   │   │   │   │   │   │   ├── hpinfo.h
│   │   │   │   │   │   │   ├── hptenum.h
│   │   │   │   │   │   │   ├── hptioctl.h
│   │   │   │   │   │   │   ├── hptver.h
│   │   │   │   │   │   │   └── raidctl.h
│   │   │   │   │   │   ├── winnt/
│   │   │   │   │   │   │   ├── array.c
│   │   │   │   │   │   │   ├── array.h
│   │   │   │   │   │   │   ├── arraydat.h
│   │   │   │   │   │   │   ├── ata.c
│   │   │   │   │   │   │   ├── atapi.c
│   │   │   │   │   │   │   ├── atapi.h
│   │   │   │   │   │   │   ├── buffer.c
│   │   │   │   │   │   │   ├── device.c
│   │   │   │   │   │   │   ├── device.h
│   │   │   │   │   │   │   ├── devmgr.h
│   │   │   │   │   │   │   ├── devtree.c
│   │   │   │   │   │   │   ├── finddev.c
│   │   │   │   │   │   │   ├── forwin.h
│   │   │   │   │   │   │   ├── global.h
│   │   │   │   │   │   │   ├── hpt3xx.rc
│   │   │   │   │   │   │   ├── hptchip.c
│   │   │   │   │   │   │   ├── hptchip.h
│   │   │   │   │   │   │   ├── hsutil.c
│   │   │   │   │   │   │   ├── io.c
│   │   │   │   │   │   │   ├── ioctrl.c
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── span.c
│   │   │   │   │   │   │   ├── stripe.c
│   │   │   │   │   │   │   ├── stypes.h
│   │   │   │   │   │   │   ├── ver.h
│   │   │   │   │   │   │   ├── win.c
│   │   │   │   │   │   │   ├── win98.c
│   │   │   │   │   │   │   ├── winio.c
│   │   │   │   │   │   │   ├── winlog.c
│   │   │   │   │   │   │   ├── winnt2k.c
│   │   │   │   │   │   │   └── xpro.c
│   │   │   │   │   │   └── dirs
│   │   │   │   │   └── dirs
│   │   │   │   ├── hp/
│   │   │   │   │   └── fcmngr/
│   │   │   │   │       └── fcinc/
│   │   │   │   │           └── tach.h
│   │   │   │   ├── ibm/
│   │   │   │   │   ├── cbidf/
│   │   │   │   │   │   ├── atapi.c
│   │   │   │   │   │   ├── atapi.h
│   │   │   │   │   │   ├── atapi.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── cd20xrnt/
│   │   │   │   │   │   ├── atapicmd.c
│   │   │   │   │   │   ├── cd400rom.rc
│   │   │   │   │   │   ├── cd4xtype.h
│   │   │   │   │   │   ├── cdbatapi.h
│   │   │   │   │   │   ├── debug.h
│   │   │   │   │   │   ├── exec_io.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── proto.h
│   │   │   │   │   │   ├── protocol.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── megaide/
│   │   │   │   │   ├── hddefs.h
│   │   │   │   │   ├── hyperdisk.c
│   │   │   │   │   ├── hyperdisk.h
│   │   │   │   │   ├── hyperdisk.rc
│   │   │   │   │   ├── init.c
│   │   │   │   │   ├── ioctl.c
│   │   │   │   │   └── startio.c
│   │   │   │   ├── megaraid/
│   │   │   │   │   ├── adapter.h
│   │   │   │   │   ├── bios.h
│   │   │   │   │   ├── const.h
│   │   │   │   │   ├── extendedsgl.c
│   │   │   │   │   ├── extendedsgl.h
│   │   │   │   │   ├── fwdatastructure40.h
│   │   │   │   │   ├── fwdatastructure8.h
│   │   │   │   │   ├── includes.h
│   │   │   │   │   ├── initialize.c
│   │   │   │   │   ├── interrupt.c
│   │   │   │   │   ├── io.c
│   │   │   │   │   ├── ioctl.c
│   │   │   │   │   ├── logicaldrive.c
│   │   │   │   │   ├── mailbox.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── megaenquiry.c
│   │   │   │   │   ├── megaenquiry.h
│   │   │   │   │   ├── megaraid.c
│   │   │   │   │   ├── megaraid.h
│   │   │   │   │   ├── megaraid.rc
│   │   │   │   │   ├── megaraid6.c
│   │   │   │   │   ├── miscellaneous.c
│   │   │   │   │   ├── miscellaneous.h
│   │   │   │   │   ├── newconfiguration.c
│   │   │   │   │   ├── newconfiguration.h
│   │   │   │   │   ├── readconfiguration.c
│   │   │   │   │   ├── readconfiguration.h
│   │   │   │   │   ├── reset.c
│   │   │   │   │   └── sources
│   │   │   │   ├── mylex/
│   │   │   │   │   ├── dac2w2k/
│   │   │   │   │   │   ├── io/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── mdac_nt.asm
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── dac2w2k.def
│   │   │   │   │   │   │   ├── dac2w2k.rc
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── mdacdrv.c
│   │   │   │   │   │   │   ├── mdacdrv.pro
│   │   │   │   │   │   │   ├── mdacnt.c
│   │   │   │   │   │   │   ├── mlxprint.c
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   └── stubs.c
│   │   │   │   │   │   ├── sys/
│   │   │   │   │   │   │   ├── dac960if.h
│   │   │   │   │   │   │   ├── drlapi.h
│   │   │   │   │   │   │   ├── hppif3p.h
│   │   │   │   │   │   │   ├── hppifevt.h
│   │   │   │   │   │   │   ├── hppifio.h
│   │   │   │   │   │   │   ├── mbvdef.h
│   │   │   │   │   │   │   ├── mdacapi.h
│   │   │   │   │   │   │   ├── mdacdrv.h
│   │   │   │   │   │   │   ├── mdacntd.h
│   │   │   │   │   │   │   ├── mdacver.dat
│   │   │   │   │   │   │   ├── mdacver.h
│   │   │   │   │   │   │   ├── mdrvos.h
│   │   │   │   │   │   │   ├── mlxdisk.h
│   │   │   │   │   │   │   ├── mlxhw.h
│   │   │   │   │   │   │   ├── mlxparam.h
│   │   │   │   │   │   │   ├── mlxperf.h
│   │   │   │   │   │   │   ├── mlxscsi.h
│   │   │   │   │   │   │   ├── mlxtypes.h
│   │   │   │   │   │   │   └── mmstruct.h
│   │   │   │   │   │   └── dirs
│   │   │   │   │   ├── dac960/
│   │   │   │   │   │   ├── d960api.h
│   │   │   │   │   │   ├── dac960nt.c
│   │   │   │   │   │   ├── dac960nt.h
│   │   │   │   │   │   ├── dac960nt.rc
│   │   │   │   │   │   ├── dac960p.h
│   │   │   │   │   │   ├── dacioctl.c
│   │   │   │   │   │   ├── dmc960nt.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── raidapi.h
│   │   │   │   │   │   ├── raiddefs.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dce376/
│   │   │   │   │   │   ├── dce376nt.c
│   │   │   │   │   │   ├── dce376nt.h
│   │   │   │   │   │   ├── dce376nt.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dmc960/
│   │   │   │   │   │   ├── dac960nt.c
│   │   │   │   │   │   ├── dac960nt.h
│   │   │   │   │   │   ├── dac960nt.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── dirs
│   │   │   │   └── wmidebug.c
│   │   │   └── dirs
│   │   └── dirs
│   ├── proppage/
│   │   ├── diskprop.c
│   │   ├── diskprop.h
│   │   ├── dvdprop.c
│   │   ├── dvdprop.h
│   │   ├── godvd.c
│   │   ├── ideprop.c
│   │   ├── ideprop.h
│   │   ├── makefile
│   │   ├── prop.c
│   │   ├── propp.h
│   │   ├── proppage.rc
│   │   ├── propver.rc
│   │   ├── redbook.c
│   │   ├── resource.h
│   │   ├── scsiprop.c
│   │   ├── scsiprop.h
│   │   ├── sources
│   │   ├── storprop.def
│   │   ├── storprop.manifest
│   │   ├── volprop.c
│   │   └── warning.ico
│   ├── ramdisk/
│   │   ├── debug.h
│   │   ├── ioctl.c
│   │   ├── makefile
│   │   ├── pnp.c
│   │   ├── precomp.h
│   │   ├── ramdisk.c
│   │   ├── ramdisk.h
│   │   ├── ramdisk.rc
│   │   ├── ramdisk.sld
│   │   ├── readwrite.c
│   │   ├── scsi.c
│   │   ├── sources
│   │   └── utils.c
│   ├── rbclib/
│   │   ├── makefile
│   │   ├── rbc.c
│   │   └── sources
│   ├── redbook/
│   │   ├── errlog.c
│   │   ├── errlog.mc
│   │   ├── guids.c
│   │   ├── ioctl.c
│   │   ├── makefile
│   │   ├── pnp.c
│   │   ├── proto.h
│   │   ├── redbook.c
│   │   ├── redbook.h
│   │   ├── redbook.htm
│   │   ├── redbook.rc
│   │   ├── sources
│   │   ├── sysaudio.c
│   │   ├── thread.c
│   │   ├── trace.h
│   │   └── wmi.c
│   ├── rsm2/
│   │   └── service/
│   │       ├── dll/
│   │       │   ├── database.c
│   │       │   ├── debug.c
│   │       │   ├── debug.h
│   │       │   ├── drive.c
│   │       │   ├── globals.c
│   │       │   ├── guidhash.c
│   │       │   ├── internal.h
│   │       │   ├── libmgr.c
│   │       │   ├── library.c
│   │       │   ├── lock.c
│   │       │   ├── makefile
│   │       │   ├── media.c
│   │       │   ├── mediaprt.c
│   │       │   ├── mediatyp.c
│   │       │   ├── mountnot.ico
│   │       │   ├── ntmsapi.c
│   │       │   ├── ntmssvc.rc
│   │       │   ├── opreq.c
│   │       │   ├── opreqnot.ico
│   │       │   ├── pool.c
│   │       │   ├── resource.h
│   │       │   ├── rsmsvc.def
│   │       │   ├── service.c
│   │       │   ├── session.c
│   │       │   ├── sources
│   │       │   ├── svcapi.c
│   │       │   ├── util.c
│   │       │   ├── validate.c
│   │       │   ├── work.c
│   │       │   ├── workgrp.c
│   │       │   └── workitem.c
│   │       └── inc/
│   │           └── rsmsvc.h
│   ├── sbp2port/
│   │   ├── depend.mk
│   │   ├── makefile
│   │   ├── ntm_api.h
│   │   ├── prop.c
│   │   ├── sbp2.h
│   │   ├── sbp21394.c
│   │   ├── sbp2port.c
│   │   ├── sbp2port.h
│   │   ├── sbp2port.rc
│   │   ├── sbp2port.sys_{a2d0ea22-bb05-49f5-979b-4eb463659a46}.sld
│   │   ├── sbp2scsi.c
│   │   ├── sources
│   │   └── util.c
│   ├── scsiport/
│   │   ├── control.c
│   │   ├── dispatch.c
│   │   ├── enable.c
│   │   ├── enum.c
│   │   ├── init.c
│   │   ├── internal.c
│   │   ├── lock.c
│   │   ├── makefile
│   │   ├── map.c
│   │   ├── notes.txt
│   │   ├── pdo.c
│   │   ├── pnp.c
│   │   ├── pnpstop.c
│   │   ├── port.c
│   │   ├── port.h
│   │   ├── power.c
│   │   ├── prop.c
│   │   ├── remove.c
│   │   ├── scsiport.mof
│   │   ├── scsiport.rc
│   │   ├── scsiport.src
│   │   ├── scsiport_{27c88dd7-f6a7-4c40-8ca9-2a9547587c6a}.sld
│   │   ├── sources
│   │   ├── utils.c
│   │   ├── verify.c
│   │   └── wmi.c
│   ├── scsiprnt/
│   │   ├── makefile
│   │   ├── pnp.c
│   │   ├── print.c
│   │   ├── printpnp.h
│   │   ├── printpnp.rc
│   │   └── sources
│   ├── scsiwmi/
│   │   ├── makefile
│   │   ├── sources
│   │   └── wmilib.c
│   ├── sfloppy/
│   │   ├── floppy.c
│   │   ├── makefile
│   │   ├── sfloppy.rc
│   │   └── sources
│   ├── specifications/
│   │   └── nt51storage.rtf
│   ├── tape/
│   │   ├── class/
│   │   │   ├── makefile
│   │   │   ├── newtape.h
│   │   │   ├── physlogi.c
│   │   │   ├── sources
│   │   │   ├── tape.c
│   │   │   ├── tape.def
│   │   │   ├── tape.h
│   │   │   ├── tape.htm
│   │   │   ├── tape.rc
│   │   │   ├── tape.sld
│   │   │   └── tapewmi.c
│   │   ├── drivers/
│   │   │   ├── 4mmdat/
│   │   │   │   ├── 4mmdat.c
│   │   │   │   ├── 4mmdat.h
│   │   │   │   ├── 4mmdat.htm
│   │   │   │   ├── 4mmdat.inf
│   │   │   │   ├── 4mmdat.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── wmi.c
│   │   │   ├── 4mmsony/
│   │   │   │   ├── 4mmsony.c
│   │   │   │   ├── 4mmsony.h
│   │   │   │   ├── 4mmsony.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── 9track/
│   │   │   │   ├── 9track.c
│   │   │   │   ├── 9track.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── archqic/
│   │   │   │   ├── archqic.c
│   │   │   │   ├── archqic.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dlttape/
│   │   │   │   ├── dlttape.c
│   │   │   │   ├── dlttape.h
│   │   │   │   ├── dlttape.htm
│   │   │   │   ├── dlttape.inf
│   │   │   │   ├── dlttape.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── wmi.c
│   │   │   ├── exabyte1/
│   │   │   │   ├── exabyte1.c
│   │   │   │   ├── exabyte1.htm
│   │   │   │   ├── exabyte1.inf
│   │   │   │   ├── exabyte1.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── exabyte2/
│   │   │   │   ├── exabyte2.c
│   │   │   │   ├── exabyte2.h
│   │   │   │   ├── exabyte2.htm
│   │   │   │   ├── exabyte2.inf
│   │   │   │   ├── exabyte2.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── wmi.c
│   │   │   ├── hpt4qic/
│   │   │   │   ├── hpt4qic.c
│   │   │   │   ├── hpt4qic.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ltotape/
│   │   │   │   ├── ltotape.c
│   │   │   │   ├── ltotape.h
│   │   │   │   ├── ltotape.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── wmi.c
│   │   │   ├── mammoth/
│   │   │   │   ├── makefile
│   │   │   │   ├── mammoth.c
│   │   │   │   ├── mammoth.h
│   │   │   │   ├── mammoth.rc
│   │   │   │   ├── sources
│   │   │   │   └── wmi.c
│   │   │   ├── miniqic/
│   │   │   │   ├── makefile
│   │   │   │   ├── miniqic.c
│   │   │   │   ├── miniqic.htm
│   │   │   │   ├── miniqic.inf
│   │   │   │   ├── miniqic.rc
│   │   │   │   └── sources
│   │   │   ├── qic157/
│   │   │   │   ├── makefile
│   │   │   │   ├── qic157.c
│   │   │   │   ├── qic157.h
│   │   │   │   ├── qic157.htm
│   │   │   │   ├── qic157.inf
│   │   │   │   ├── qic157.rc
│   │   │   │   ├── sources
│   │   │   │   └── wmi.c
│   │   │   ├── sonyait/
│   │   │   │   ├── makefile
│   │   │   │   ├── sonyait.c
│   │   │   │   ├── sonyait.h
│   │   │   │   ├── sonyait.rc
│   │   │   │   ├── sources
│   │   │   │   └── wmi.c
│   │   │   ├── tandqic/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tandqic.c
│   │   │   │   └── tandqic.rc
│   │   │   ├── test/
│   │   │   │   ├── apitest.c
│   │   │   │   ├── creatape.c
│   │   │   │   ├── erastape.c
│   │   │   │   ├── getparms.c
│   │   │   │   ├── getpos.c
│   │   │   │   ├── getstats.c
│   │   │   │   ├── globals.h
│   │   │   │   ├── makefile
│   │   │   │   ├── preptape.c
│   │   │   │   ├── setparms.c
│   │   │   │   ├── setpos.c
│   │   │   │   ├── sources
│   │   │   │   ├── tapelib.c
│   │   │   │   ├── tapelib.h
│   │   │   │   ├── testlib.c
│   │   │   │   └── writemrk.c
│   │   │   ├── wangqic/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wangqic.c
│   │   │   │   └── wangqic.rc
│   │   │   ├── dirs
│   │   │   └── makefil0
│   │   ├── inc/
│   │   │   ├── physlogi.h
│   │   │   └── wmi.h
│   │   └── dirs
│   ├── tffsport/
│   │   ├── amdmtd.c
│   │   ├── bddefs.h
│   │   ├── blockdev.c
│   │   ├── blockdev.h
│   │   ├── cfiscs.c
│   │   ├── diskonc.c
│   │   ├── diskonc.h
│   │   ├── doc2exb.c
│   │   ├── doc2exb.h
│   │   ├── docbdk.c
│   │   ├── docbdk.h
│   │   ├── docsoc.c
│   │   ├── docsys.c
│   │   ├── docsys.h
│   │   ├── docsysp.c
│   │   ├── docsysp.h
│   │   ├── dosformt.c
│   │   ├── dosformt.h
│   │   ├── fatfilt.c
│   │   ├── fatfilt.h
│   │   ├── fatlite.c
│   │   ├── fatlite.h
│   │   ├── flbase.c
│   │   ├── flbase.h
│   │   ├── flbuffer.h
│   │   ├── flchkdef.h
│   │   ├── flcustom.c
│   │   ├── flcustom.h
│   │   ├── flflash.c
│   │   ├── flflash.h
│   │   ├── flformat.h
│   │   ├── flfuncno.h
│   │   ├── flioctl.c
│   │   ├── flioctl.h
│   │   ├── flmtl.c
│   │   ├── flparse.c
│   │   ├── flreq.h
│   │   ├── flsocket.c
│   │   ├── flsocket.h
│   │   ├── flstatus.h
│   │   ├── flsysfun.h
│   │   ├── flsystem.c
│   │   ├── flsystem.h
│   │   ├── fltl.c
│   │   ├── fltl.h
│   │   ├── fsapi.h
│   │   ├── ftllite.c
│   │   ├── i28f008.c
│   │   ├── i28f016.c
│   │   ├── inftl.c
│   │   ├── inftl.h
│   │   ├── inftldbg.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mdocplus.c
│   │   ├── mdocplus.h
│   │   ├── mtdsa.c
│   │   ├── mtdsa.h
│   │   ├── nanddefs.h
│   │   ├── nfdc2048.c
│   │   ├── nfdc2148.h
│   │   ├── nftllite.c
│   │   ├── nftllite.h
│   │   ├── ntioctl.h
│   │   ├── osak.h
│   │   ├── protectp.c
│   │   ├── protectp.h
│   │   ├── reedsol.c
│   │   ├── reedsol.h
│   │   ├── socketnt.c
│   │   ├── sources
│   │   ├── stdcomp.h
│   │   ├── tffsport.c
│   │   ├── tffsport.h
│   │   ├── tffsport.rc
│   │   └── trueffs.mof
│   ├── tools/
│   │   ├── scsi/
│   │   │   ├── inquire/
│   │   │   │   ├── inquire.c
│   │   │   │   ├── inquire.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── reserve/
│   │   │   │   ├── makefile
│   │   │   │   ├── reserve.c
│   │   │   │   ├── reserve.rc
│   │   │   │   └── sources
│   │   │   ├── sensecli/
│   │   │   │   ├── makefile
│   │   │   │   ├── sensecli.cxx
│   │   │   │   ├── sensecli.rc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── spti/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── spti.c
│   │   │   ├── spti.h
│   │   │   └── spti.htm
│   │   └── dirs
│   ├── volsnap/
│   │   ├── driver/
│   │   │   ├── makefile
│   │   │   ├── snaplog.mc
│   │   │   ├── sources
│   │   │   ├── volsnap.cxx
│   │   │   ├── volsnap.h
│   │   │   └── volsnap.rc
│   │   ├── scripts/
│   │   │   ├── install.cmd
│   │   │   ├── install_whistler.cmd
│   │   │   ├── readme.txt
│   │   │   ├── readme_whistler.txt
│   │   │   ├── scripts2.dsp
│   │   │   ├── sdkbuild.cmd
│   │   │   ├── sdkbuild_whistler.cmd
│   │   │   ├── uninst.cmd
│   │   │   ├── uninst_whistler.cmd
│   │   │   ├── volsnap.inf
│   │   │   ├── volsnap.pdb
│   │   │   ├── volsnap.sys
│   │   │   ├── vs_install.inf
│   │   │   ├── vs_prov.reg
│   │   │   ├── vs_tracing.reg
│   │   │   └── vssvc.inf
│   │   ├── sld/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── volume_shadow_copy_service_administrator_gui_{346656bb-775f-43b4-9343-cc52f6f56e9b}.sld
│   │   │   ├── volume_shadow_copy_service_administrator_{036122eb-8500-4bef-b7ad-74ffa3308904}.sld
│   │   │   └── volume_shadow_copy_service_{9183bcf5-ea51-4f91-b9a2-2d459eb00f10}.sld
│   │   ├── utils/
│   │   │   ├── vsclrda/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── vsclrda.c
│   │   │   │   └── vsclrda.rc
│   │   │   ├── vscreate/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── vscreate.c
│   │   │   │   └── vscreate.rc
│   │   │   ├── vsda/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── vsda.c
│   │   │   │   └── vsda.rc
│   │   │   ├── vsdelete/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── vsdelete.c
│   │   │   │   └── vsdelete.rc
│   │   │   ├── vsinfo/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── vsinfo.c
│   │   │   │   └── vsinfo.rc
│   │   │   └── dirs
│   │   ├── vss/
│   │   │   ├── bin/
│   │   │   │   └── i386/
│   │   │   │       ├── install_tmp.cmd
│   │   │   │       └── vssvc.inf
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── vdslun.idl
│   │   │   │   ├── vscoordint.idl
│   │   │   │   ├── vsevent.idl
│   │   │   │   ├── vsmgmt.idl
│   │   │   │   ├── vsprov.idl
│   │   │   │   ├── vss.idl
│   │   │   │   └── vsswprv.idl
│   │   │   ├── inc/
│   │   │   │   ├── bsconcur.hxx
│   │   │   │   ├── build.h
│   │   │   │   ├── comadmin.hxx
│   │   │   │   ├── copy.hxx
│   │   │   │   ├── enum.hxx
│   │   │   │   ├── ichannel.hxx
│   │   │   │   ├── ijetwriter.h
│   │   │   │   ├── pointer.hxx
│   │   │   │   ├── sqlsnap.h
│   │   │   │   ├── sqlwriter.h
│   │   │   │   ├── version.h
│   │   │   │   ├── version.rc2
│   │   │   │   ├── vs_assert.hxx
│   │   │   │   ├── vs_cmxml.hxx
│   │   │   │   ├── vs_debug.hxx
│   │   │   │   ├── vs_filter.hxx
│   │   │   │   ├── vs_hash.hxx
│   │   │   │   ├── vs_idl.hxx
│   │   │   │   ├── vs_inc.hxx
│   │   │   │   ├── vs_list.hxx
│   │   │   │   ├── vs_sec.hxx
│   │   │   │   ├── vs_seh.hxx
│   │   │   │   ├── vs_str.hxx
│   │   │   │   ├── vs_test.hxx
│   │   │   │   ├── vs_time.hxx
│   │   │   │   ├── vs_trace.hxx
│   │   │   │   ├── vs_types.hxx
│   │   │   │   ├── vs_vol.hxx
│   │   │   │   ├── vs_wmxml.hxx
│   │   │   │   ├── vs_xml.hxx
│   │   │   │   ├── vswrtimp.h
│   │   │   │   └── worker.hxx
│   │   │   ├── modules/
│   │   │   │   ├── backupext/
│   │   │   │   │   ├── mkschema/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   ├── vsxml/
│   │   │   │   │   │   ├── async.cxx
│   │   │   │   │   │   ├── async.hxx
│   │   │   │   │   │   ├── base64coder.cpp
│   │   │   │   │   │   ├── base64coder.h
│   │   │   │   │   │   ├── helper.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   │   ├── vs_cmxml.cxx
│   │   │   │   │   │   ├── vs_wmxml.cxx
│   │   │   │   │   │   └── vs_xml.cxx
│   │   │   │   │   ├── ad.xml
│   │   │   │   │   ├── cmxml.c
│   │   │   │   │   ├── comp.xml
│   │   │   │   │   ├── componentmetadata.xml
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── exchange.xml
│   │   │   │   │   ├── wmxml.c
│   │   │   │   │   └── writermetadata.xml
│   │   │   │   ├── comadmin/
│   │   │   │   │   ├── comadmin.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── coord/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── admin.hxx
│   │   │   │   │   │   ├── async.hxx
│   │   │   │   │   │   ├── async_shim.hxx
│   │   │   │   │   │   ├── coord.hxx
│   │   │   │   │   │   ├── lovelace.hxx
│   │   │   │   │   │   ├── provmgr.hxx
│   │   │   │   │   │   ├── reg_util.hxx
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── shim.hxx
│   │   │   │   │   │   ├── snap_set.hxx
│   │   │   │   │   │   ├── softwrp.hxx
│   │   │   │   │   │   └── svc.hxx
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── admin.cxx
│   │   │   │   │   │   ├── async.cxx
│   │   │   │   │   │   ├── async_shim.cxx
│   │   │   │   │   │   ├── coord.cxx
│   │   │   │   │   │   ├── coord.rgs
│   │   │   │   │   │   ├── delete.cxx
│   │   │   │   │   │   ├── globals.cpp
│   │   │   │   │   │   ├── lovelace.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── provmgr.cxx
│   │   │   │   │   │   ├── query.cxx
│   │   │   │   │   │   ├── reg_util.cxx
│   │   │   │   │   │   ├── setup.cxx
│   │   │   │   │   │   ├── shim.cxx
│   │   │   │   │   │   ├── snap_set.cxx
│   │   │   │   │   │   ├── softwrp.cxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   │   ├── svc.cxx
│   │   │   │   │   │   ├── svc.rc
│   │   │   │   │   │   ├── svc.rgs
│   │   │   │   │   │   ├── vssmsg.mc
│   │   │   │   │   │   └── vssqlwrt.cpp
│   │   │   │   │   └── dirs
│   │   │   │   ├── event/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── eventcls.cpp
│   │   │   │   │   │   ├── eventcls.def
│   │   │   │   │   │   ├── eventcls.rc
│   │   │   │   │   │   ├── impl.cpp
│   │   │   │   │   │   ├── impl.h
│   │   │   │   │   │   ├── impl.rgs
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   └── dirs
│   │   │   │   ├── filter/
│   │   │   │   │   ├── filter.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.hxx
│   │   │   │   ├── jetwriter/
│   │   │   │   │   ├── ijetwriter.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── prop/
│   │   │   │   │   ├── copy.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pointer.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   └── stdafx.hxx
│   │   │   │   ├── sec/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── security.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   └── stdafx.hxx
│   │   │   │   ├── softprv/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── alloc.cxx
│   │   │   │   │   │   ├── alloc.hxx
│   │   │   │   │   │   ├── delete.cxx
│   │   │   │   │   │   ├── diff.cxx
│   │   │   │   │   │   ├── diff.hxx
│   │   │   │   │   │   ├── find.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── persist.cxx
│   │   │   │   │   │   ├── provider.cxx
│   │   │   │   │   │   ├── provider.hxx
│   │   │   │   │   │   ├── qsnap.cxx
│   │   │   │   │   │   ├── qsnap.hxx
│   │   │   │   │   │   ├── qsnap.xls
│   │   │   │   │   │   ├── query.cxx
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   │   ├── swprv.cxx
│   │   │   │   │   │   ├── swprv.def
│   │   │   │   │   │   ├── swprv.hxx
│   │   │   │   │   │   ├── swprv.rc
│   │   │   │   │   │   └── swprv.rgs
│   │   │   │   │   └── dirs
│   │   │   │   ├── sqllib/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── odbcss.h
│   │   │   │   │   │   ├── vdi.h
│   │   │   │   │   │   ├── vdierror.h
│   │   │   │   │   │   └── vdiguid.h
│   │   │   │   │   ├── auto.h
│   │   │   │   │   ├── clogmsg.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── snapsql.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sqlconnect.cpp
│   │   │   │   │   ├── sqlenum.cpp
│   │   │   │   │   ├── sqlsnapi.h
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── vdifreeze.cpp
│   │   │   │   ├── sqlwriter/
│   │   │   │   │   ├── globals.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sqlwriter.cpp
│   │   │   │   │   └── stdafx.hxx
│   │   │   │   ├── tracing/
│   │   │   │   │   ├── assrt.cxx
│   │   │   │   │   ├── bsconcur.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── vs_seh.cxx
│   │   │   │   │   └── vs_trace.cxx
│   │   │   │   ├── vss_ps/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── vss_ps.def
│   │   │   │   │   └── vss_ps.rc
│   │   │   │   ├── vss_uuid/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── vssadmin/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── process.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── vssadmin.cpp
│   │   │   │   │   ├── vssadmin.h
│   │   │   │   │   └── vssadmin.rc
│   │   │   │   ├── vswriter/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   └── vswrtimp.cpp
│   │   │   │   ├── wrtrshim/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── common.cpp
│   │   │   │   │   │   ├── common.h
│   │   │   │   │   │   ├── delayloadhandler.cpp
│   │   │   │   │   │   ├── jetwriter.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   ├── vswriter.cpp
│   │   │   │   │   │   ├── wrtrci.cpp
│   │   │   │   │   │   ├── wrtrclus.cpp
│   │   │   │   │   │   ├── wrtrcomdb.cpp
│   │   │   │   │   │   ├── wrtrconfig.cpp
│   │   │   │   │   │   ├── wrtrdefs.h
│   │   │   │   │   │   ├── wrtreventlog.cpp
│   │   │   │   │   │   ├── wrtrmetabase.cpp
│   │   │   │   │   │   ├── wrtrregistry.cpp
│   │   │   │   │   │   ├── wrtrrsm.cpp
│   │   │   │   │   │   ├── wrtrshim.cpp
│   │   │   │   │   │   ├── wrtrshim.def
│   │   │   │   │   │   ├── wrtrshim.rc
│   │   │   │   │   │   ├── wrtrtls.cpp
│   │   │   │   │   │   └── wrtrwmi.cpp
│   │   │   │   │   └── dirs
│   │   │   │   ├── dirs
│   │   │   │   └── sdkdirs
│   │   │   ├── samples/
│   │   │   │   ├── requestor/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   ├── vsreq.cpp
│   │   │   │   │   └── vsreq.h
│   │   │   │   └── dirs
│   │   │   ├── server/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── bsconcur.hxx
│   │   │   │   │   ├── build.h
│   │   │   │   │   ├── comadmin.hxx
│   │   │   │   │   ├── copy.hxx
│   │   │   │   │   ├── enum.hxx
│   │   │   │   │   ├── ichannel.hxx
│   │   │   │   │   ├── ijetwriter.h
│   │   │   │   │   ├── pointer.hxx
│   │   │   │   │   ├── sqlsnap.h
│   │   │   │   │   ├── sqlwriter.h
│   │   │   │   │   ├── version.h
│   │   │   │   │   ├── vs_assert.hxx
│   │   │   │   │   ├── vs_cmxml.hxx
│   │   │   │   │   ├── vs_debug.hxx
│   │   │   │   │   ├── vs_filter.hxx
│   │   │   │   │   ├── vs_hash.hxx
│   │   │   │   │   ├── vs_idl.hxx
│   │   │   │   │   ├── vs_inc.hxx
│   │   │   │   │   ├── vs_list.hxx
│   │   │   │   │   ├── vs_reg.hxx
│   │   │   │   │   ├── vs_sec.hxx
│   │   │   │   │   ├── vs_seh.hxx
│   │   │   │   │   ├── vs_sku.hxx
│   │   │   │   │   ├── vs_str.hxx
│   │   │   │   │   ├── vs_test.hxx
│   │   │   │   │   ├── vs_time.hxx
│   │   │   │   │   ├── vs_trace.hxx
│   │   │   │   │   ├── vs_types.hxx
│   │   │   │   │   ├── vs_vol.hxx
│   │   │   │   │   ├── vs_wmxml.hxx
│   │   │   │   │   ├── vs_xml.hxx
│   │   │   │   │   ├── vswrtimp.h
│   │   │   │   │   └── worker.hxx
│   │   │   │   ├── modules/
│   │   │   │   │   ├── backupext/
│   │   │   │   │   │   ├── mkschema/
│   │   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   │   ├── vsxml/
│   │   │   │   │   │   │   ├── async.cxx
│   │   │   │   │   │   │   ├── async.hxx
│   │   │   │   │   │   │   ├── base64coder.cpp
│   │   │   │   │   │   │   ├── base64coder.h
│   │   │   │   │   │   │   ├── helper.cxx
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── snapshot.cxx
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   │   │   ├── vs_cmxml.cxx
│   │   │   │   │   │   │   ├── vs_wmxml.cxx
│   │   │   │   │   │   │   └── vs_xml.cxx
│   │   │   │   │   │   ├── cmxml.c
│   │   │   │   │   │   ├── componentmetadata.xml
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── wmxml.c
│   │   │   │   │   │   ├── writermetadata.xml
│   │   │   │   │   │   └── xmlint.exe
│   │   │   │   │   ├── comadmin/
│   │   │   │   │   │   ├── comadmin.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── coord/
│   │   │   │   │   │   ├── inc/
│   │   │   │   │   │   │   ├── admin.hxx
│   │   │   │   │   │   │   ├── async.hxx
│   │   │   │   │   │   │   ├── async_shim.hxx
│   │   │   │   │   │   │   ├── callback.hxx
│   │   │   │   │   │   │   ├── coord.hxx
│   │   │   │   │   │   │   ├── hardwrp.hxx
│   │   │   │   │   │   │   ├── lovelace.hxx
│   │   │   │   │   │   │   ├── mgmt.hxx
│   │   │   │   │   │   │   ├── provmgr.hxx
│   │   │   │   │   │   │   ├── reg_util.hxx
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── shim.hxx
│   │   │   │   │   │   │   ├── snap_set.hxx
│   │   │   │   │   │   │   ├── softwrp.hxx
│   │   │   │   │   │   │   ├── svc.hxx
│   │   │   │   │   │   │   └── writer.hxx
│   │   │   │   │   │   ├── src/
│   │   │   │   │   │   │   ├── admin.cxx
│   │   │   │   │   │   │   ├── async.cxx
│   │   │   │   │   │   │   ├── async_shim.cxx
│   │   │   │   │   │   │   ├── callback.cxx
│   │   │   │   │   │   │   ├── coord.cxx
│   │   │   │   │   │   │   ├── coord.rgs
│   │   │   │   │   │   │   ├── delete.cxx
│   │   │   │   │   │   │   ├── globals.cpp
│   │   │   │   │   │   │   ├── hardwrp.cxx
│   │   │   │   │   │   │   ├── lovelace.cxx
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── mgmt.cxx
│   │   │   │   │   │   │   ├── mgmt.rgs
│   │   │   │   │   │   │   ├── provmgr.cxx
│   │   │   │   │   │   │   ├── query.cxx
│   │   │   │   │   │   │   ├── reg_util.cxx
│   │   │   │   │   │   │   ├── setup.cxx
│   │   │   │   │   │   │   ├── shim.cxx
│   │   │   │   │   │   │   ├── snap_set.cxx
│   │   │   │   │   │   │   ├── softwrp.cxx
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   │   │   ├── svc.cxx
│   │   │   │   │   │   │   ├── svc.rc
│   │   │   │   │   │   │   ├── svc.rgs
│   │   │   │   │   │   │   ├── vssmsg.mc
│   │   │   │   │   │   │   └── vssqlwrt.cpp
│   │   │   │   │   │   └── dirs
│   │   │   │   │   ├── filter/
│   │   │   │   │   │   ├── filter.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   ├── jetwriter/
│   │   │   │   │   │   ├── ijetwriter.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── prop/
│   │   │   │   │   │   ├── copy.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── pointer.cxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   ├── registry/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── registry.cxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   ├── sec/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── security.cxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   ├── softprv/
│   │   │   │   │   │   ├── src/
│   │   │   │   │   │   │   ├── alloc.cxx
│   │   │   │   │   │   │   ├── alloc.hxx
│   │   │   │   │   │   │   ├── delete.cxx
│   │   │   │   │   │   │   ├── diff.cxx
│   │   │   │   │   │   │   ├── diff.hxx
│   │   │   │   │   │   │   ├── diffmgmt.cxx
│   │   │   │   │   │   │   ├── diffmgmt.hxx
│   │   │   │   │   │   │   ├── diffreg.cxx
│   │   │   │   │   │   │   ├── diffreg.hxx
│   │   │   │   │   │   │   ├── find.cxx
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── mgmt.cxx
│   │   │   │   │   │   │   ├── persist.cxx
│   │   │   │   │   │   │   ├── provider.cxx
│   │   │   │   │   │   │   ├── provider.hxx
│   │   │   │   │   │   │   ├── qsnap.cxx
│   │   │   │   │   │   │   ├── qsnap.hxx
│   │   │   │   │   │   │   ├── qsnap.xls
│   │   │   │   │   │   │   ├── query.cxx
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── snapshot.hxx
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   │   │   ├── swprv.cxx
│   │   │   │   │   │   │   ├── swprv.def
│   │   │   │   │   │   │   ├── swprv.hxx
│   │   │   │   │   │   │   ├── swprv.rc
│   │   │   │   │   │   │   └── swprv.rgs
│   │   │   │   │   │   └── dirs
│   │   │   │   │   ├── sqllib/
│   │   │   │   │   │   ├── inc/
│   │   │   │   │   │   │   ├── odbcss.h
│   │   │   │   │   │   │   ├── vdi.h
│   │   │   │   │   │   │   ├── vdierror.h
│   │   │   │   │   │   │   └── vdiguid.h
│   │   │   │   │   │   ├── auto.h
│   │   │   │   │   │   ├── clogmsg.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── snapsql.cpp
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sqlconnect.cpp
│   │   │   │   │   │   ├── sqlenum.cpp
│   │   │   │   │   │   ├── sqlsnapi.h
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   └── vdifreeze.cpp
│   │   │   │   │   ├── sqlwriter/
│   │   │   │   │   │   ├── globals.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sqlwriter.cpp
│   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   ├── tracing/
│   │   │   │   │   │   ├── assrt.cxx
│   │   │   │   │   │   ├── bsconcur.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── vs_seh.cxx
│   │   │   │   │   │   ├── vs_sku.cxx
│   │   │   │   │   │   └── vs_trace.cxx
│   │   │   │   │   ├── vssadmin/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── msg.mc
│   │   │   │   │   │   ├── process.cpp
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── utility.cpp
│   │   │   │   │   │   ├── vssadmin.cpp
│   │   │   │   │   │   ├── vssadmin.h
│   │   │   │   │   │   └── vssadmin.rc
│   │   │   │   │   ├── vswriter/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   │   └── vswrtimp.cpp
│   │   │   │   │   ├── wrtrshim/
│   │   │   │   │   │   ├── src/
│   │   │   │   │   │   │   ├── common.cpp
│   │   │   │   │   │   │   ├── common.h
│   │   │   │   │   │   │   ├── delayloadhandler.cpp
│   │   │   │   │   │   │   ├── jetwriter.cpp
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   │   ├── vswriter.cpp
│   │   │   │   │   │   │   ├── wrtrci.cpp
│   │   │   │   │   │   │   ├── wrtrclus.cpp
│   │   │   │   │   │   │   ├── wrtrcomdb.cpp
│   │   │   │   │   │   │   ├── wrtrconfig.cpp
│   │   │   │   │   │   │   ├── wrtrdefs.h
│   │   │   │   │   │   │   ├── wrtreventlog.cpp
│   │   │   │   │   │   │   ├── wrtrmetabase.cpp
│   │   │   │   │   │   │   ├── wrtrregistry.cpp
│   │   │   │   │   │   │   ├── wrtrrsm.cpp
│   │   │   │   │   │   │   ├── wrtrshim.cpp
│   │   │   │   │   │   │   ├── wrtrshim.def
│   │   │   │   │   │   │   ├── wrtrshim.rc
│   │   │   │   │   │   │   ├── wrtrtls.cpp
│   │   │   │   │   │   │   └── wrtrwmi.cpp
│   │   │   │   │   │   └── dirs
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── sdkdirs
│   │   │   │   ├── samples/
│   │   │   │   │   ├── requestor/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── util.cpp
│   │   │   │   │   │   ├── vsreq.cpp
│   │   │   │   │   │   └── vsreq.h
│   │   │   │   │   └── dirs
│   │   │   │   ├── tests/
│   │   │   │   │   ├── betest/
│   │   │   │   │   │   ├── compont.cpp
│   │   │   │   │   │   ├── compont.h
│   │   │   │   │   │   ├── cwriter.cpp
│   │   │   │   │   │   ├── cwriter.h
│   │   │   │   │   │   ├── debug.cpp
│   │   │   │   │   │   ├── debug.h
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── snapxml.cxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   │   └── voltest.cxx
│   │   │   │   │   ├── failsnap/
│   │   │   │   │   │   ├── failsnap.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── hwprv/
│   │   │   │   │   │   ├── idl/
│   │   │   │   │   │   │   ├── hwprv.idl
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── src/
│   │   │   │   │   │   │   ├── hwprv.cxx
│   │   │   │   │   │   │   ├── hwprv.def
│   │   │   │   │   │   │   ├── hwprv.hxx
│   │   │   │   │   │   │   ├── hwprv.rc
│   │   │   │   │   │   │   ├── hwprv.rgs
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── provider.cxx
│   │   │   │   │   │   │   ├── provider.hxx
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   │   ├── vsnap/
│   │   │   │   │   │   │   ├── debug.cpp
│   │   │   │   │   │   │   ├── debug.h
│   │   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   │   └── dirs
│   │   │   │   │   ├── jettest/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── metasnap/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── metasnap.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── multilayer/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── ml.cpp
│   │   │   │   │   │   ├── ml.h
│   │   │   │   │   │   ├── mldiff.cpp
│   │   │   │   │   │   ├── mlutil.cpp
│   │   │   │   │   │   ├── objects.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── shimtest/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── shimtest.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── simsnap/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── simsnap.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── sqltest/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── sdkdirs
│   │   │   │   ├── vssui/
│   │   │   │   │   ├── hosting.cpp
│   │   │   │   │   ├── hosting.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── remdlg.cpp
│   │   │   │   │   ├── remdlg.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── settings.cpp
│   │   │   │   │   ├── settings.h
│   │   │   │   │   ├── shlext.cpp
│   │   │   │   │   ├── shlext.h
│   │   │   │   │   ├── snapext.cpp
│   │   │   │   │   ├── snapext.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── uihelp.h
│   │   │   │   │   ├── utils.cpp
│   │   │   │   │   ├── utils.h
│   │   │   │   │   ├── vsspage.h
│   │   │   │   │   ├── vssprop.cpp
│   │   │   │   │   ├── vssprop.h
│   │   │   │   │   ├── vssshellext.rgs
│   │   │   │   │   ├── vssui.cpp
│   │   │   │   │   ├── vssui.def
│   │   │   │   │   ├── vssui.idl
│   │   │   │   │   ├── vssui.manifest
│   │   │   │   │   ├── vssui.rc
│   │   │   │   │   └── vssui.rgs
│   │   │   │   └── dirs
│   │   │   ├── tests/
│   │   │   │   ├── betest/
│   │   │   │   │   ├── cwriter.cpp
│   │   │   │   │   ├── cwriter.h
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.hxx
│   │   │   │   ├── dep_demo/
│   │   │   │   │   ├── dep_demo.cpp
│   │   │   │   │   ├── dep_demo.h
│   │   │   │   │   ├── dep_demo.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── failsnap/
│   │   │   │   │   ├── failsnap.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── harness/
│   │   │   │   │   ├── backup/
│   │   │   │   │   │   ├── backup.cpp
│   │   │   │   │   │   ├── backup.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── bin/
│   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   ├── ntlog.dll
│   │   │   │   │   │   │   └── ntlog.pdb
│   │   │   │   │   │   └── ia64/
│   │   │   │   │   │       ├── ntlog.dll
│   │   │   │   │   │       └── ntlog.pdb
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── test/
│   │   │   │   │   │   │   ├── commontest.cxx
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── assrt.cxx
│   │   │   │   │   │   ├── bsfixalloc.cxx
│   │   │   │   │   │   ├── bsstring.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   ├── tstiniconfig.cxx
│   │   │   │   │   │   ├── tstiniconfigpriv.hxx
│   │   │   │   │   │   ├── vststmsg.cxx
│   │   │   │   │   │   ├── vststmsgclient.cxx
│   │   │   │   │   │   ├── vststntlog.cxx
│   │   │   │   │   │   ├── vststparser.cxx
│   │   │   │   │   │   ├── vststprocess.cxx
│   │   │   │   │   │   ├── vststutil.cxx
│   │   │   │   │   │   └── vststvolinfo.cxx
│   │   │   │   │   ├── controller/
│   │   │   │   │   │   ├── controller.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── bsfixalloc.hxx
│   │   │   │   │   │   ├── bsstring.hxx
│   │   │   │   │   │   ├── ntlog.h
│   │   │   │   │   │   ├── tstiniconfig.hxx
│   │   │   │   │   │   ├── vs_hash.hxx
│   │   │   │   │   │   ├── vststmsg.hxx
│   │   │   │   │   │   ├── vststmsgclient.hxx
│   │   │   │   │   │   ├── vststmsghandler.hxx
│   │   │   │   │   │   ├── vststntlog.hxx
│   │   │   │   │   │   ├── vststparser.hxx
│   │   │   │   │   │   ├── vststprocess.hxx
│   │   │   │   │   │   ├── vststtools.hxx
│   │   │   │   │   │   ├── vststutil.hxx
│   │   │   │   │   │   └── vststvolinfo.hxx
│   │   │   │   │   ├── lib/
│   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   ├── ntlog.exp
│   │   │   │   │   │   │   └── ntlog.lib
│   │   │   │   │   │   └── ia64/
│   │   │   │   │   │       ├── ntlog.exp
│   │   │   │   │   │       └── ntlog.lib
│   │   │   │   │   ├── writer/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   ├── writer.cpp
│   │   │   │   │   │   └── writer.h
│   │   │   │   │   ├── copytote.cmd
│   │   │   │   │   └── dirs
│   │   │   │   ├── jettest/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── metasnap/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── metasnap.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── mptest/
│   │   │   │   │   ├── backup/
│   │   │   │   │   │   ├── debug.h
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   ├── writer/
│   │   │   │   │   │   ├── cwriter.cpp
│   │   │   │   │   │   ├── cwriter.h
│   │   │   │   │   │   ├── debug.h
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   └── dirs
│   │   │   │   ├── psub/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── psub.cpp
│   │   │   │   │   ├── psub.def
│   │   │   │   │   ├── psub.h
│   │   │   │   │   ├── psub.idl
│   │   │   │   │   ├── psub.rc
│   │   │   │   │   ├── psub.rgs
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── shimtest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── shimtest.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── simsnap/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── simsnap.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── snapcp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── snapcp.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── sqltest/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── testprv/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── delete.cxx
│   │   │   │   │   │   ├── diff.cxx
│   │   │   │   │   │   ├── diff.hxx
│   │   │   │   │   │   ├── enum.cxx
│   │   │   │   │   │   ├── find.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── persist.cxx
│   │   │   │   │   │   ├── provider.cxx
│   │   │   │   │   │   ├── provider.hxx
│   │   │   │   │   │   ├── qsnap.cxx
│   │   │   │   │   │   ├── qsnap.hxx
│   │   │   │   │   │   ├── query.cxx
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── snapshot.cxx
│   │   │   │   │   │   ├── snapshot.hxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   │   ├── swprv.cxx
│   │   │   │   │   │   ├── swprv.def
│   │   │   │   │   │   ├── swprv.hxx
│   │   │   │   │   │   ├── swprv.rc
│   │   │   │   │   │   └── swprv.rgs
│   │   │   │   │   └── dirs
│   │   │   │   ├── testxml/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.hxx
│   │   │   │   ├── tsub/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tsub.cpp
│   │   │   │   │   ├── tsub.h
│   │   │   │   │   └── tsub.rc
│   │   │   │   ├── vss_demo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── vss_demo.cpp
│   │   │   │   │   ├── vss_demo.h
│   │   │   │   │   └── vss_demo.rc
│   │   │   │   ├── vss_test/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── vsstest.ico
│   │   │   │   │   │   └── vsstest.rc2
│   │   │   │   │   ├── aboutdlg.cpp
│   │   │   │   │   ├── aboutdlg.h
│   │   │   │   │   ├── asyncdlg.cpp
│   │   │   │   │   ├── asyncdlg.h
│   │   │   │   │   ├── conndlg.cpp
│   │   │   │   │   ├── conndlg.h
│   │   │   │   │   ├── coorddlg.cpp
│   │   │   │   │   ├── coorddlg.h
│   │   │   │   │   ├── deldlg.cpp
│   │   │   │   │   ├── deldlg.h
│   │   │   │   │   ├── diffdlg.cpp
│   │   │   │   │   ├── diffdlg.h
│   │   │   │   │   ├── gendlg.cpp
│   │   │   │   │   ├── gendlg.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── querydlg.cpp
│   │   │   │   │   ├── querydlg.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── snapdlg.cpp
│   │   │   │   │   ├── snapdlg.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ssdlg.cpp
│   │   │   │   │   ├── ssdlg.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.hxx
│   │   │   │   │   ├── swtstdlg.cpp
│   │   │   │   │   ├── swtstdlg.h
│   │   │   │   │   ├── voldlg.cpp
│   │   │   │   │   ├── voldlg.h
│   │   │   │   │   ├── vsstest.cpp
│   │   │   │   │   ├── vsstest.h
│   │   │   │   │   ├── vsstest.rc
│   │   │   │   │   └── vsstest.rgs
│   │   │   │   ├── writer/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resolve.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   ├── writer.cpp
│   │   │   │   │   ├── writer.h
│   │   │   │   │   └── writer.rc
│   │   │   │   ├── xmlint/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── xmlint.cpp
│   │   │   │   │   └── xmlint.zip
│   │   │   │   ├── dirs
│   │   │   │   └── sdkdirs
│   │   │   └── dirs
│   │   ├── dirs
│   │   └── filealias.xls
│   └── dirs
├── tpg/
│   ├── hwx/
│   │   ├── avalanche/
│   │   │   ├── src/
│   │   │   │   ├── deu/
│   │   │   │   │   ├── avalanche.rc
│   │   │   │   │   ├── avalanche.rcv
│   │   │   │   │   ├── avaldeu.dsp
│   │   │   │   │   ├── avaldeu.vcproj
│   │   │   │   │   ├── avalnetcurs.bin
│   │   │   │   │   ├── avalnetprint.bin
│   │   │   │   │   ├── avalnn.c
│   │   │   │   │   ├── avalnnrun.c
│   │   │   │   │   ├── avalonechar.bin
│   │   │   │   │   ├── bearbi.c
│   │   │   │   │   ├── bearuni.c
│   │   │   │   │   ├── charnet0.bin
│   │   │   │   │   ├── charnet1.bin
│   │   │   │   │   ├── charnet2.bin
│   │   │   │   │   ├── charnet3.bin
│   │   │   │   │   ├── charnet4.bin
│   │   │   │   │   ├── charsupport.c
│   │   │   │   │   ├── geoheight.bin
│   │   │   │   │   ├── geomidpoint.bin
│   │   │   │   │   ├── geotabs.c
│   │   │   │   │   ├── geotabs1.c
│   │   │   │   │   ├── infbi.c
│   │   │   │   │   ├── infuni.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── msegnet_1_2.bin
│   │   │   │   │   ├── msegnet_1_2_2.bin
│   │   │   │   │   ├── msegnet_1_2_2_3.bin
│   │   │   │   │   ├── msegnet_1_2_3.bin
│   │   │   │   │   ├── msegnet_2_2.bin
│   │   │   │   │   ├── msegnet_2_2_3.bin
│   │   │   │   │   ├── msegnet_gen_2.bin
│   │   │   │   │   ├── msegnet_gen_3.bin
│   │   │   │   │   ├── msegnet_gen_4.bin
│   │   │   │   │   ├── msegnet_gen_5.bin
│   │   │   │   │   ├── reliable.h
│   │   │   │   │   ├── segconst.c
│   │   │   │   │   ├── segconst.h
│   │   │   │   │   ├── segnet_1_2.bin
│   │   │   │   │   ├── segnet_1_3.bin
│   │   │   │   │   ├── segnet_2_1.bin
│   │   │   │   │   ├── segnet_2_2.bin
│   │   │   │   │   ├── segnet_3_1.bin
│   │   │   │   │   ├── solefeed.c
│   │   │   │   │   ├── soleguidenet.bin
│   │   │   │   │   ├── solenoguidenet.bin
│   │   │   │   │   └── sources
│   │   │   │   ├── fra/
│   │   │   │   │   ├── avalanche.rc
│   │   │   │   │   ├── avalanche.rcv
│   │   │   │   │   ├── avalfra.dsp
│   │   │   │   │   ├── avalfra.vcproj
│   │   │   │   │   ├── avalnetcurs.bin
│   │   │   │   │   ├── avalnetprint.bin
│   │   │   │   │   ├── avalnetseg.bin
│   │   │   │   │   ├── avalnn.c
│   │   │   │   │   ├── avalnnrun.c
│   │   │   │   │   ├── avalonechar.bin
│   │   │   │   │   ├── avalscale.h
│   │   │   │   │   ├── bearbi.c
│   │   │   │   │   ├── bearuni.c
│   │   │   │   │   ├── charnet0.bin
│   │   │   │   │   ├── charnet1.bin
│   │   │   │   │   ├── charnet2.bin
│   │   │   │   │   ├── charnet3.bin
│   │   │   │   │   ├── charnet4.bin
│   │   │   │   │   ├── charsupport.c
│   │   │   │   │   ├── geoheight.bin
│   │   │   │   │   ├── geomidpoint.bin
│   │   │   │   │   ├── geotabs.c
│   │   │   │   │   ├── geotabs1.c
│   │   │   │   │   ├── infbi.c
│   │   │   │   │   ├── infuni.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── msegnet_1_2.bin
│   │   │   │   │   ├── msegnet_1_2_2.bin
│   │   │   │   │   ├── msegnet_1_2_2_3.bin
│   │   │   │   │   ├── msegnet_1_2_3.bin
│   │   │   │   │   ├── msegnet_2_2.bin
│   │   │   │   │   ├── msegnet_2_2_3.bin
│   │   │   │   │   ├── msegnet_gen_2.bin
│   │   │   │   │   ├── msegnet_gen_3.bin
│   │   │   │   │   ├── msegnet_gen_4.bin
│   │   │   │   │   ├── msegnet_gen_5.bin
│   │   │   │   │   ├── reliable.h
│   │   │   │   │   ├── segconst.c
│   │   │   │   │   ├── segconst.h
│   │   │   │   │   ├── segnet_1_2.bin
│   │   │   │   │   ├── segnet_1_3.bin
│   │   │   │   │   ├── segnet_2_1.bin
│   │   │   │   │   ├── segnet_2_2.bin
│   │   │   │   │   ├── segnet_3_1.bin
│   │   │   │   │   ├── solefeed.c
│   │   │   │   │   ├── soleguidenet.bin
│   │   │   │   │   ├── solenoguidenet.bin
│   │   │   │   │   └── sources
│   │   │   │   ├── uk/
│   │   │   │   │   ├── avalanche.rc
│   │   │   │   │   ├── avalanche.rcv
│   │   │   │   │   ├── avalnetcurs.bin
│   │   │   │   │   ├── avalnetprint.bin
│   │   │   │   │   ├── avalnn.c
│   │   │   │   │   ├── avalnnrun.c
│   │   │   │   │   ├── avalonechar.bin
│   │   │   │   │   ├── avalscale.h
│   │   │   │   │   ├── avaluk.dsp
│   │   │   │   │   ├── avaluk.vcproj
│   │   │   │   │   ├── bearbi.c
│   │   │   │   │   ├── bearuni.c
│   │   │   │   │   ├── charnet0.bin
│   │   │   │   │   ├── charnet1.bin
│   │   │   │   │   ├── charnet2.bin
│   │   │   │   │   ├── charnet3.bin
│   │   │   │   │   ├── charnet4.bin
│   │   │   │   │   ├── charsupport.c
│   │   │   │   │   ├── geoheight.bin
│   │   │   │   │   ├── geomidpoint.bin
│   │   │   │   │   ├── geotabs.c
│   │   │   │   │   ├── geotabs1.c
│   │   │   │   │   ├── hwxuk.dsp
│   │   │   │   │   ├── infbi.c
│   │   │   │   │   ├── infuni.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── msegnet_1_2.bin
│   │   │   │   │   ├── msegnet_1_2_2.bin
│   │   │   │   │   ├── msegnet_1_2_2_3.bin
│   │   │   │   │   ├── msegnet_1_2_3.bin
│   │   │   │   │   ├── msegnet_2_2.bin
│   │   │   │   │   ├── msegnet_2_2_3.bin
│   │   │   │   │   ├── msegnet_gen_2.bin
│   │   │   │   │   ├── msegnet_gen_3.bin
│   │   │   │   │   ├── msegnet_gen_4.bin
│   │   │   │   │   ├── msegnet_gen_5.bin
│   │   │   │   │   ├── onecharwts.ci
│   │   │   │   │   ├── reliable.h
│   │   │   │   │   ├── segconst.c
│   │   │   │   │   ├── segconst.h
│   │   │   │   │   ├── segmwts.ci
│   │   │   │   │   ├── segnet_1_2.bin
│   │   │   │   │   ├── segnet_1_3.bin
│   │   │   │   │   ├── segnet_2_1.bin
│   │   │   │   │   ├── segnet_2_2.bin
│   │   │   │   │   ├── segnet_3_1.bin
│   │   │   │   │   ├── solefeed.c
│   │   │   │   │   ├── soleguidenet.bin
│   │   │   │   │   ├── solenoguidenet.bin
│   │   │   │   │   └── sources
│   │   │   │   ├── usa/
│   │   │   │   │   ├── avalanche.rc
│   │   │   │   │   ├── avalanche.rcv
│   │   │   │   │   ├── avalnetcurs.bin
│   │   │   │   │   ├── avalnetprint.bin
│   │   │   │   │   ├── avalnn.c
│   │   │   │   │   ├── avalnnrun.c
│   │   │   │   │   ├── avalonechar.bin
│   │   │   │   │   ├── avalscale.h
│   │   │   │   │   ├── avalusa.dsp
│   │   │   │   │   ├── avalusa.vcproj
│   │   │   │   │   ├── bearbi.c
│   │   │   │   │   ├── bearuni.c
│   │   │   │   │   ├── calligrapher.voc
│   │   │   │   │   ├── charnet0.bin
│   │   │   │   │   ├── charnet1.bin
│   │   │   │   │   ├── charnet2.bin
│   │   │   │   │   ├── charnet3.bin
│   │   │   │   │   ├── charnet4.bin
│   │   │   │   │   ├── charsupport.c
│   │   │   │   │   ├── confidence.bin
│   │   │   │   │   ├── geoheight.bin
│   │   │   │   │   ├── geomidpoint.bin
│   │   │   │   │   ├── geotabs.c
│   │   │   │   │   ├── geotabs1.c
│   │   │   │   │   ├── infbi.c
│   │   │   │   │   ├── infuni.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── msegnet_1_2.bin
│   │   │   │   │   ├── msegnet_1_2_2.bin
│   │   │   │   │   ├── msegnet_1_2_2_3.bin
│   │   │   │   │   ├── msegnet_1_2_3.bin
│   │   │   │   │   ├── msegnet_2_2.bin
│   │   │   │   │   ├── msegnet_2_2_3.bin
│   │   │   │   │   ├── msegnet_gen_2.bin
│   │   │   │   │   ├── msegnet_gen_3.bin
│   │   │   │   │   ├── msegnet_gen_4.bin
│   │   │   │   │   ├── msegnet_gen_5.bin
│   │   │   │   │   ├── onecharwts.ci
│   │   │   │   │   ├── reliable.h
│   │   │   │   │   ├── segconst.c
│   │   │   │   │   ├── segconst.h
│   │   │   │   │   ├── segmwts.ci
│   │   │   │   │   ├── segnet_1_2.bin
│   │   │   │   │   ├── segnet_1_3.bin
│   │   │   │   │   ├── segnet_2_1.bin
│   │   │   │   │   ├── segnet_2_2.bin
│   │   │   │   │   ├── segnet_3_1.bin
│   │   │   │   │   ├── solefeed.c
│   │   │   │   │   ├── soleguidenet.bin
│   │   │   │   │   ├── solenoguidenet.bin
│   │   │   │   │   └── sources
│   │   │   │   ├── avalanche.c
│   │   │   │   ├── avalanche.h
│   │   │   │   ├── avalanchep.h
│   │   │   │   ├── avalapi.c
│   │   │   │   ├── confidence.c
│   │   │   │   ├── confidence.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── geofeats.c
│   │   │   │   ├── geofeats.h
│   │   │   │   ├── multsegm.c
│   │   │   │   ├── multsegm.h
│   │   │   │   ├── normal.c
│   │   │   │   ├── normal.h
│   │   │   │   ├── onecharnet.c
│   │   │   │   ├── onecharnet.h
│   │   │   │   ├── panel.c
│   │   │   │   ├── panel.h
│   │   │   │   ├── recoutil.c
│   │   │   │   ├── recoutil.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── singcharfeat.c
│   │   │   │   ├── singcharfeat.h
│   │   │   │   ├── sparsematrix.c
│   │   │   │   ├── sparsematrix.h
│   │   │   │   ├── strokemap.c
│   │   │   │   ├── strokemap.h
│   │   │   │   ├── wordbrk.c
│   │   │   │   └── wordbrk.h
│   │   │   └── dirs
│   │   ├── bear/
│   │   │   ├── inc/
│   │   │   │   ├── ams_mg.h
│   │   │   │   ├── arcs.h
│   │   │   │   ├── bastypes.h
│   │   │   │   ├── bit_mark.h
│   │   │   │   ├── bitmapco.h
│   │   │   │   ├── calcmacr.h
│   │   │   │   ├── cgr_ver.h
│   │   │   │   ├── const.h
│   │   │   │   ├── def.h
│   │   │   │   ├── div_let.h
│   │   │   │   ├── dscr.h
│   │   │   │   ├── dti.h
│   │   │   │   ├── elk.h
│   │   │   │   ├── floats.h
│   │   │   │   ├── glob.h
│   │   │   │   ├── hwr_file.h
│   │   │   │   ├── hwr_swap.h
│   │   │   │   ├── hwr_sys.h
│   │   │   │   ├── ldbtypes.h
│   │   │   │   ├── ldbutil.h
│   │   │   │   ├── ligstate.h
│   │   │   │   ├── lk_code.h
│   │   │   │   ├── low_dbg.h
│   │   │   │   ├── lowlevel.h
│   │   │   │   ├── mlp.h
│   │   │   │   ├── palk.h
│   │   │   │   ├── param.h
│   │   │   │   ├── peg_util.h
│   │   │   │   ├── pegrec.h
│   │   │   │   ├── pegrec_p.h
│   │   │   │   ├── polyco.h
│   │   │   │   ├── precutil.h
│   │   │   │   ├── pws.h
│   │   │   │   ├── sketch.h
│   │   │   │   ├── snn.h
│   │   │   │   ├── stroka1.h
│   │   │   │   ├── triads.h
│   │   │   │   ├── vocutilp.h
│   │   │   │   ├── ws.h
│   │   │   │   ├── ws_p.h
│   │   │   │   ├── xr_attr.h
│   │   │   │   ├── xr_names.h
│   │   │   │   ├── xrlv.h
│   │   │   │   ├── xrlv_p.h
│   │   │   │   ├── xrwdict.h
│   │   │   │   ├── xrword.h
│   │   │   │   ├── xrword_p.h
│   │   │   │   └── zctype.h
│   │   │   ├── src/
│   │   │   │   ├── data/
│   │   │   │   │   ├── deu/
│   │   │   │   │   │   ├── date.lex
│   │   │   │   │   │   ├── german.dtl
│   │   │   │   │   │   ├── german.dtn
│   │   │   │   │   │   ├── num.lex
│   │   │   │   │   │   ├── phone.lex
│   │   │   │   │   │   └── time.lex
│   │   │   │   │   ├── fra/
│   │   │   │   │   │   ├── date.lex
│   │   │   │   │   │   ├── french.dtl
│   │   │   │   │   │   ├── french.dtn
│   │   │   │   │   │   ├── num.lex
│   │   │   │   │   │   ├── phone.lex
│   │   │   │   │   │   └── time.lex
│   │   │   │   │   └── usa/
│   │   │   │   │       ├── date.lex
│   │   │   │   │       ├── eng01.dtl
│   │   │   │   │       ├── eng01.dtn
│   │   │   │   │       ├── num.lex
│   │   │   │   │       ├── phone.lex
│   │   │   │   │       └── time.lex
│   │   │   │   ├── deu/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── esp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── xrnet01.bin
│   │   │   │   │   ├── xrnet02.bin
│   │   │   │   │   ├── xrnet03.bin
│   │   │   │   │   ├── xrnet04.bin
│   │   │   │   │   ├── xrnet05.bin
│   │   │   │   │   ├── xrnet06.bin
│   │   │   │   │   ├── xrnet07.bin
│   │   │   │   │   ├── xrnet08.bin
│   │   │   │   │   ├── xrnet09.bin
│   │   │   │   │   ├── xrnet10.bin
│   │   │   │   │   ├── xrnet11.bin
│   │   │   │   │   ├── xrnet12.bin
│   │   │   │   │   ├── xrnet13.bin
│   │   │   │   │   └── xrnet14.bin
│   │   │   │   ├── fra/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── uk/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── usa/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── angle.cpp
│   │   │   │   ├── arcs.cpp
│   │   │   │   ├── bear.c
│   │   │   │   ├── bear.def
│   │   │   │   ├── bear.dsp
│   │   │   │   ├── bear.h
│   │   │   │   ├── bear.rc
│   │   │   │   ├── bear.vcproj
│   │   │   │   ├── bearapi.c
│   │   │   │   ├── bearp.c
│   │   │   │   ├── bearp.h
│   │   │   │   ├── beartrn.c
│   │   │   │   ├── bitmapco.cpp
│   │   │   │   ├── breaks.cpp
│   │   │   │   ├── calccell.cpp
│   │   │   │   ├── check.cpp
│   │   │   │   ├── circle.cpp
│   │   │   │   ├── commondict.c
│   │   │   │   ├── commondict.h
│   │   │   │   ├── convert.cpp
│   │   │   │   ├── countxr.cpp
│   │   │   │   ├── cross.cpp
│   │   │   │   ├── cross_g.cpp
│   │   │   │   ├── dct.cpp
│   │   │   │   ├── deuspcnet.bin
│   │   │   │   ├── deuxrnet01.bin
│   │   │   │   ├── deuxrnet02.bin
│   │   │   │   ├── deuxrnet03.bin
│   │   │   │   ├── deuxrnet04.bin
│   │   │   │   ├── deuxrnet05.bin
│   │   │   │   ├── deuxrnet06.bin
│   │   │   │   ├── deuxrnet07.bin
│   │   │   │   ├── deuxrnet08.bin
│   │   │   │   ├── deuxrnet09.bin
│   │   │   │   ├── deuxrnet10.bin
│   │   │   │   ├── deuxrnet11.bin
│   │   │   │   ├── deuxrnet12.bin
│   │   │   │   ├── deuxrnet13.bin
│   │   │   │   ├── deuxrnet14.bin
│   │   │   │   ├── dirs
│   │   │   │   ├── div_let.cpp
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── dscr.cpp
│   │   │   │   ├── dti_img.cpp
│   │   │   │   ├── dti_imgc.cpp
│   │   │   │   ├── dti_imgf.cpp
│   │   │   │   ├── dti_util.cpp
│   │   │   │   ├── dtiimgcf.cpp
│   │   │   │   ├── dtiimgcg.cpp
│   │   │   │   ├── dtiimgff.cpp
│   │   │   │   ├── dtiimgfg.cpp
│   │   │   │   ├── el_aps.cpp
│   │   │   │   ├── espspcnet.bin
│   │   │   │   ├── filter.cpp
│   │   │   │   ├── fraspcnet.bin
│   │   │   │   ├── fraxrchardet01.bin
│   │   │   │   ├── fraxrchardet02.bin
│   │   │   │   ├── fraxrchardet03.bin
│   │   │   │   ├── fraxrchardet04.bin
│   │   │   │   ├── fraxrchardet05.bin
│   │   │   │   ├── fraxrchardet06.bin
│   │   │   │   ├── fraxrchardet07.bin
│   │   │   │   ├── fraxrchardet08.bin
│   │   │   │   ├── fraxrchardet09.bin
│   │   │   │   ├── fraxrchardet10.bin
│   │   │   │   ├── fraxrnet01.bin
│   │   │   │   ├── fraxrnet02.bin
│   │   │   │   ├── fraxrnet03.bin
│   │   │   │   ├── fraxrnet04.bin
│   │   │   │   ├── fraxrnet05.bin
│   │   │   │   ├── fraxrnet06.bin
│   │   │   │   ├── fraxrnet07.bin
│   │   │   │   ├── fraxrnet08.bin
│   │   │   │   ├── fraxrnet09.bin
│   │   │   │   ├── fraxrnet10.bin
│   │   │   │   ├── fraxrnet11.bin
│   │   │   │   ├── fraxrnet12.bin
│   │   │   │   ├── fraxrnet13.bin
│   │   │   │   ├── fraxrnet14.bin
│   │   │   │   ├── frm_word.cpp
│   │   │   │   ├── get_bord.cpp
│   │   │   │   ├── hwr_math.cpp
│   │   │   │   ├── hwr_mem.cpp
│   │   │   │   ├── hwr_std.cpp
│   │   │   │   ├── hwr_str.cpp
│   │   │   │   ├── hwr_stri.cpp
│   │   │   │   ├── ldbutil.cpp
│   │   │   │   ├── ligstate.cpp
│   │   │   │   ├── links.cpp
│   │   │   │   ├── lk_begin.cpp
│   │   │   │   ├── lk_next.cpp
│   │   │   │   ├── low_3.cpp
│   │   │   │   ├── low_util.cpp
│   │   │   │   ├── lu_specl.cpp
│   │   │   │   ├── mlp.cpp
│   │   │   │   ├── nnet.cpp
│   │   │   │   ├── palk.cpp
│   │   │   │   ├── parakern.cpp
│   │   │   │   ├── paralibs.cpp
│   │   │   │   ├── param.cpp
│   │   │   │   ├── peg_util.cpp
│   │   │   │   ├── pegrec.cpp
│   │   │   │   ├── pict.cpp
│   │   │   │   ├── polyco.cpp
│   │   │   │   ├── precutil.cpp
│   │   │   │   ├── prep.cpp
│   │   │   │   ├── sketch.cpp
│   │   │   │   ├── snn_img.cpp
│   │   │   │   ├── snn_imge.cpp
│   │   │   │   ├── snn_imgf.cpp
│   │   │   │   ├── snn_imgg.cpp
│   │   │   │   ├── snnimgef.cpp
│   │   │   │   ├── sources.inc
│   │   │   │   ├── spcnet.c
│   │   │   │   ├── specwin.cpp
│   │   │   │   ├── stroka.cpp
│   │   │   │   ├── stroka1.cpp
│   │   │   │   ├── tr_util.cpp
│   │   │   │   ├── trd_img.cpp
│   │   │   │   ├── trd_imge.cpp
│   │   │   │   ├── trd_imgf.cpp
│   │   │   │   ├── trd_imgg.cpp
│   │   │   │   ├── ukspcnet.bin
│   │   │   │   ├── ukxrnet01.bin
│   │   │   │   ├── ukxrnet02.bin
│   │   │   │   ├── ukxrnet03.bin
│   │   │   │   ├── ukxrnet04.bin
│   │   │   │   ├── ukxrnet05.bin
│   │   │   │   ├── ukxrnet06.bin
│   │   │   │   ├── ukxrnet07.bin
│   │   │   │   ├── ukxrnet08.bin
│   │   │   │   ├── ukxrnet09.bin
│   │   │   │   ├── ukxrnet10.bin
│   │   │   │   ├── ukxrnet11.bin
│   │   │   │   ├── ukxrnet12.bin
│   │   │   │   ├── ukxrnet13.bin
│   │   │   │   ├── ukxrnet14.bin
│   │   │   │   ├── usaxrnet01.bin
│   │   │   │   ├── usaxrnet02.bin
│   │   │   │   ├── usaxrnet03.bin
│   │   │   │   ├── usaxrnet04.bin
│   │   │   │   ├── usaxrnet05.bin
│   │   │   │   ├── usaxrnet06.bin
│   │   │   │   ├── usaxrnet07.bin
│   │   │   │   ├── usaxrnet08.bin
│   │   │   │   ├── usaxrnet09.bin
│   │   │   │   ├── usaxrnet10.bin
│   │   │   │   ├── usaxrnet11.bin
│   │   │   │   ├── usaxrnet12.bin
│   │   │   │   ├── usaxrnet13.bin
│   │   │   │   ├── usaxrnet14.bin
│   │   │   │   ├── usspcnet.bin
│   │   │   │   ├── ws.cpp
│   │   │   │   ├── xr_attr.cpp
│   │   │   │   ├── xr_mc.cpp
│   │   │   │   ├── xr_rwg.cpp
│   │   │   │   ├── xrlv.cpp
│   │   │   │   ├── xrnet.c
│   │   │   │   ├── xrw_util.cpp
│   │   │   │   ├── xrwdictp.cpp
│   │   │   │   ├── zctabs.cpp
│   │   │   │   └── zctype.cpp
│   │   │   └── dirs
│   │   ├── centipede/
│   │   │   ├── inc/
│   │   │   │   ├── centipede.h
│   │   │   │   ├── centipedep.h
│   │   │   │   └── inkbox.h
│   │   │   ├── src/
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── centipede.c
│   │   │   │   ├── centipedefl.c
│   │   │   │   ├── centipeders.c
│   │   │   │   ├── dirs
│   │   │   │   └── sources.inc
│   │   │   └── dirs
│   │   ├── common/
│   │   │   ├── inc/
│   │   │   │   ├── apinames.h
│   │   │   │   ├── ceassert.h
│   │   │   │   ├── cestubs.h
│   │   │   │   ├── common.h
│   │   │   │   ├── cp1252.h
│   │   │   │   ├── errsys.h
│   │   │   │   ├── foldchar.h
│   │   │   │   ├── frame.h
│   │   │   │   ├── gesturep.h
│   │   │   │   ├── glyph.h
│   │   │   │   ├── inkio.h
│   │   │   │   ├── langtax.h
│   │   │   │   ├── madtime.h
│   │   │   │   ├── math16.h
│   │   │   │   ├── mathx.h
│   │   │   │   ├── memmgr.h
│   │   │   │   ├── penwin32.h
│   │   │   │   ├── quicktrie.h
│   │   │   │   ├── recogdll.h
│   │   │   │   ├── runnet.h
│   │   │   │   ├── toolmain.h
│   │   │   │   ├── trie.h
│   │   │   │   ├── udict.h
│   │   │   │   ├── udictp.h
│   │   │   │   ├── unicode.h
│   │   │   │   ├── unitools.h
│   │   │   │   ├── util.h
│   │   │   │   ├── xjis.h
│   │   │   │   └── xrcreslt.h
│   │   │   ├── src/
│   │   │   │   ├── api/
│   │   │   │   │   ├── win2kunicode/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── tpghandle.c
│   │   │   │   │   └── tpghandle.h
│   │   │   │   ├── nni/
│   │   │   │   │   ├── nniio.c
│   │   │   │   │   └── nniio.h
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── altlist.c
│   │   │   │   ├── cestubs.c
│   │   │   │   ├── chstax.ci
│   │   │   │   ├── chttax.ci
│   │   │   │   ├── common.dsp
│   │   │   │   ├── common.vcproj
│   │   │   │   ├── cp1252.c
│   │   │   │   ├── dirs
│   │   │   │   ├── english.c
│   │   │   │   ├── errsys.c
│   │   │   │   ├── foldchar.c
│   │   │   │   ├── frame.c
│   │   │   │   ├── gesturep.c
│   │   │   │   ├── glyph.c
│   │   │   │   ├── glyphtrn.c
│   │   │   │   ├── inkio.c
│   │   │   │   ├── jpntax.ci
│   │   │   │   ├── kortax.ci
│   │   │   │   ├── langtax.c
│   │   │   │   ├── math16.c
│   │   │   │   ├── mathx.c
│   │   │   │   ├── memmgr.c
│   │   │   │   ├── quicktrie.c
│   │   │   │   ├── recogdll.c
│   │   │   │   ├── runnet.c
│   │   │   │   ├── sjis.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── toolprs.c
│   │   │   │   ├── trie.c
│   │   │   │   ├── udict.c
│   │   │   │   ├── unicode.c
│   │   │   │   ├── usatax.ci
│   │   │   │   ├── util.c
│   │   │   │   ├── xjis.c
│   │   │   │   └── xrcreslt.c
│   │   │   └── dirs
│   │   ├── commonu/
│   │   │   ├── inc/
│   │   │   │   ├── bigram.h
│   │   │   │   ├── clbigram.h
│   │   │   │   ├── common.h
│   │   │   │   ├── confsetfl.h
│   │   │   │   ├── errsys.h
│   │   │   │   ├── filemgr.h
│   │   │   │   ├── frame.h
│   │   │   │   ├── glyph.h
│   │   │   │   ├── guide.h
│   │   │   │   ├── langtax.h
│   │   │   │   ├── locale.h
│   │   │   │   ├── math16.h
│   │   │   │   ├── mathx.h
│   │   │   │   ├── memmgr.h
│   │   │   │   ├── nnet.h
│   │   │   │   ├── quicktrie.h
│   │   │   │   ├── recog.h
│   │   │   │   ├── recogp.h
│   │   │   │   ├── results.h
│   │   │   │   ├── runnet.h
│   │   │   │   ├── score.h
│   │   │   │   ├── tabllocl.h
│   │   │   │   ├── toolmain.h
│   │   │   │   ├── unigram.h
│   │   │   │   ├── util.h
│   │   │   │   └── valid.h
│   │   │   ├── src/
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── altlist.c
│   │   │   │   ├── bigram.c
│   │   │   │   ├── charset.c
│   │   │   │   ├── clbigram.c
│   │   │   │   ├── common.dsp
│   │   │   │   ├── common.vcproj
│   │   │   │   ├── confsetfl.c
│   │   │   │   ├── dirs
│   │   │   │   ├── dnlblcnt.c
│   │   │   │   ├── errsys.c
│   │   │   │   ├── frame.c
│   │   │   │   ├── glyph.c
│   │   │   │   ├── glyphtrn.c
│   │   │   │   ├── guide.c
│   │   │   │   ├── header.c
│   │   │   │   ├── langtax.c
│   │   │   │   ├── loadfl.c
│   │   │   │   ├── loadrs.c
│   │   │   │   ├── localep.h
│   │   │   │   ├── locrun.c
│   │   │   │   ├── locrunfl.c
│   │   │   │   ├── locrungn.c
│   │   │   │   ├── locrunrs.c
│   │   │   │   ├── loctrn.c
│   │   │   │   ├── loctrnfl.c
│   │   │   │   ├── loctrngn.c
│   │   │   │   ├── loctrnrs.c
│   │   │   │   ├── logprob.c
│   │   │   │   ├── math16.c
│   │   │   │   ├── mathx.c
│   │   │   │   ├── memmgr.c
│   │   │   │   ├── natufreq.c
│   │   │   │   ├── results.c
│   │   │   │   ├── runnet.c
│   │   │   │   ├── score.c
│   │   │   │   ├── scoredata.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── toolprs.c
│   │   │   │   ├── unigram.c
│   │   │   │   ├── util.c
│   │   │   │   └── valid.c
│   │   │   └── dirs
│   │   ├── crane/
│   │   │   ├── inc/
│   │   │   │   └── crane.h
│   │   │   ├── src/
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── algo.h
│   │   │   │   ├── answer.c
│   │   │   │   ├── askall.c
│   │   │   │   ├── crane.c
│   │   │   │   ├── crane.dsp
│   │   │   │   ├── crane.vcproj
│   │   │   │   ├── cranefl.c
│   │   │   │   ├── cranep.h
│   │   │   │   ├── dirs
│   │   │   │   ├── features.c
│   │   │   │   ├── io.c
│   │   │   │   └── sources.inc
│   │   │   └── dirs
│   │   ├── factoid/
│   │   │   ├── inc/
│   │   │   │   ├── dfa.h
│   │   │   │   ├── factoid.h
│   │   │   │   ├── intset.h
│   │   │   │   ├── ptree.h
│   │   │   │   ├── re_api.h
│   │   │   │   ├── re_input.h
│   │   │   │   ├── regexp.h
│   │   │   │   └── strtable.h
│   │   │   ├── src/
│   │   │   │   ├── bdfa.c
│   │   │   │   ├── dfa.c
│   │   │   │   ├── factoid.c
│   │   │   │   ├── intset.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── ptree.c
│   │   │   │   ├── re_input.c
│   │   │   │   ├── regexp.c
│   │   │   │   ├── sources
│   │   │   │   └── strtable.c
│   │   │   └── dirs
│   │   ├── fugu/
│   │   │   ├── inc/
│   │   │   │   └── fugu.h
│   │   │   ├── src/
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── ftrain.c
│   │   │   │   ├── fugu.dsp
│   │   │   │   ├── fugu.vcproj
│   │   │   │   ├── minifugu.c
│   │   │   │   ├── minifugufl.c
│   │   │   │   ├── minifugurs.c
│   │   │   │   ├── sigmoid.h
│   │   │   │   └── sources.inc
│   │   │   └── dirs
│   │   ├── holycow/
│   │   │   ├── src/
│   │   │   │   ├── cheby.c
│   │   │   │   ├── cheby.h
│   │   │   │   ├── cowmath.c
│   │   │   │   ├── cowmath.h
│   │   │   │   ├── makefile
│   │   │   │   ├── nfeature.c
│   │   │   │   ├── nfeature.h
│   │   │   │   ├── panlfeat.c
│   │   │   │   ├── panlfeat.h
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── hound/
│   │   │   ├── inc/
│   │   │   │   └── hound.h
│   │   │   ├── src/
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── cacorder.c
│   │   │   │   ├── dirs
│   │   │   │   ├── hmatch.c
│   │   │   │   ├── hound.dsp
│   │   │   │   ├── hound.vcproj
│   │   │   │   ├── houndfl.c
│   │   │   │   ├── houndp.h
│   │   │   │   ├── houndtrain.c
│   │   │   │   └── sources.inc
│   │   │   └── dirs
│   │   ├── ifelang3/
│   │   │   ├── inc/
│   │   │   │   ├── fel3user.h
│   │   │   │   └── imlang.h
│   │   │   ├── os/
│   │   │   │   ├── chs/
│   │   │   │   │   ├── imchslm.dll
│   │   │   │   │   ├── imchslm.map
│   │   │   │   │   ├── imchslm.pdb
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── pintlgc.imd
│   │   │   │   │   ├── pintlgd.imd
│   │   │   │   │   ├── pintlgdx.imd
│   │   │   │   │   ├── pintlgr.imd
│   │   │   │   │   ├── pintlgs.imd
│   │   │   │   │   └── sources
│   │   │   │   ├── jpn/
│   │   │   │   │   ├── dicjp.bin
│   │   │   │   │   ├── dicjp.dll
│   │   │   │   │   ├── dicjp.pdb
│   │   │   │   │   ├── imjplm.dll
│   │   │   │   │   ├── imjplm.pdb
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── imlang.dll
│   │   │   │   ├── lm-disable.bat
│   │   │   │   ├── lm-enable.bat
│   │   │   │   ├── lm-install.bat
│   │   │   │   ├── lm-remove.bat
│   │   │   │   └── lm.sh
│   │   │   └── dirs
│   │   ├── inferno/
│   │   │   ├── inc/
│   │   │   │   ├── privapi.h
│   │   │   │   └── privdefs.h
│   │   │   ├── src/
│   │   │   │   ├── deu/
│   │   │   │   │   ├── lm/
│   │   │   │   │   │   ├── dayofweek
│   │   │   │   │   │   ├── gennum
│   │   │   │   │   │   ├── head
│   │   │   │   │   │   ├── month
│   │   │   │   │   │   ├── numbersav
│   │   │   │   │   │   └── tail
│   │   │   │   │   ├── train/
│   │   │   │   │   │   ├── all.sta
│   │   │   │   │   │   ├── log.log
│   │   │   │   │   │   ├── net-desc.txt
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── save.wgt
│   │   │   │   │   │   ├── save_19.wgt
│   │   │   │   │   │   └── stats.sta
│   │   │   │   │   ├── charcost.c
│   │   │   │   │   ├── charcost.h
│   │   │   │   │   ├── charmap.c
│   │   │   │   │   ├── charmap.h
│   │   │   │   │   ├── deu.lex
│   │   │   │   │   ├── deu.txt
│   │   │   │   │   ├── fforward.c
│   │   │   │   │   ├── fforward.h
│   │   │   │   │   ├── inferno.rc
│   │   │   │   │   ├── lookuptabledat.ci
│   │   │   │   │   ├── lpunc.c
│   │   │   │   │   ├── lpunc.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nnet.bin
│   │   │   │   │   ├── nnet.c
│   │   │   │   │   ├── nnet.ci
│   │   │   │   │   ├── nnet.h
│   │   │   │   │   ├── nnetprint.ci
│   │   │   │   │   ├── nnetprint.h
│   │   │   │   │   ├── number.c
│   │   │   │   │   ├── number.h
│   │   │   │   │   ├── outdict.dat
│   │   │   │   │   ├── postproc.ci
│   │   │   │   │   ├── prefix.c
│   │   │   │   │   ├── prefix.h
│   │   │   │   │   ├── printpostproc.ci
│   │   │   │   │   ├── punc.c
│   │   │   │   │   ├── punc.h
│   │   │   │   │   ├── shrtlist.c
│   │   │   │   │   ├── shrtlist.h
│   │   │   │   │   ├── singlech.c
│   │   │   │   │   ├── singlech.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── suffix.c
│   │   │   │   │   ├── suffix.h
│   │   │   │   │   ├── tpunc.c
│   │   │   │   │   ├── tpunc.h
│   │   │   │   │   └── viterbixlate.c
│   │   │   │   ├── fra/
│   │   │   │   │   ├── lm/
│   │   │   │   │   │   ├── dayofweek
│   │   │   │   │   │   ├── gender
│   │   │   │   │   │   ├── gennum
│   │   │   │   │   │   ├── head
│   │   │   │   │   │   ├── lpunc
│   │   │   │   │   │   ├── month
│   │   │   │   │   │   ├── numbersav
│   │   │   │   │   │   ├── punc
│   │   │   │   │   │   ├── tpunc
│   │   │   │   │   │   └── trail
│   │   │   │   │   ├── train/
│   │   │   │   │   │   ├── logcurs.log
│   │   │   │   │   │   ├── logprint.log
│   │   │   │   │   │   ├── logspace.log
│   │   │   │   │   │   ├── net-desc.txt
│   │   │   │   │   │   ├── netspace-desc.txt
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── savecurs.wgt
│   │   │   │   │   │   ├── saveprint.wgt
│   │   │   │   │   │   ├── savespace.wgt
│   │   │   │   │   │   ├── statcurs
│   │   │   │   │   │   ├── statprint
│   │   │   │   │   │   └── statspace
│   │   │   │   │   ├── charcost.c
│   │   │   │   │   ├── charcost.h
│   │   │   │   │   ├── charmap.c
│   │   │   │   │   ├── charmap.h
│   │   │   │   │   ├── dublinfradict.zip
│   │   │   │   │   ├── fforward.c
│   │   │   │   │   ├── fforward.h
│   │   │   │   │   ├── fra.lex
│   │   │   │   │   ├── fra.txt
│   │   │   │   │   ├── inferno.rc
│   │   │   │   │   ├── lookuptabledat.ci
│   │   │   │   │   ├── lpunc.c
│   │   │   │   │   ├── lpunc.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nnet.c
│   │   │   │   │   ├── nnet.ci
│   │   │   │   │   ├── nnet.h
│   │   │   │   │   ├── nnetcurs.bin
│   │   │   │   │   ├── nnetprint.bin
│   │   │   │   │   ├── nnetprint.ci
│   │   │   │   │   ├── nnetprint.h
│   │   │   │   │   ├── nnetspace.bin
│   │   │   │   │   ├── number.c
│   │   │   │   │   ├── number.h
│   │   │   │   │   ├── outdict.dat
│   │   │   │   │   ├── postproc.ci
│   │   │   │   │   ├── prefix.c
│   │   │   │   │   ├── prefix.h
│   │   │   │   │   ├── printpostproc.ci
│   │   │   │   │   ├── punc.c
│   │   │   │   │   ├── punc.h
│   │   │   │   │   ├── shrtlist.c
│   │   │   │   │   ├── shrtlist.h
│   │   │   │   │   ├── singlech.c
│   │   │   │   │   ├── singlech.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── suffix.c
│   │   │   │   │   ├── suffix.h
│   │   │   │   │   ├── tpunc.c
│   │   │   │   │   ├── tpunc.h
│   │   │   │   │   ├── viterbixlate.c
│   │   │   │   │   └── wordlexfra.txt
│   │   │   │   ├── uk/
│   │   │   │   │   ├── train/
│   │   │   │   │   │   ├── main.ist
│   │   │   │   │   │   ├── main.net
│   │   │   │   │   │   ├── main.txt
│   │   │   │   │   │   ├── mixed.ost
│   │   │   │   │   │   ├── space.ist
│   │   │   │   │   │   ├── space.net
│   │   │   │   │   │   └── space.txt
│   │   │   │   │   ├── charcost.c
│   │   │   │   │   ├── charcost.h
│   │   │   │   │   ├── charmap.c
│   │   │   │   │   ├── charmap.h
│   │   │   │   │   ├── fforward.c
│   │   │   │   │   ├── fforward.h
│   │   │   │   │   ├── inferno.aps
│   │   │   │   │   ├── inferno.rc
│   │   │   │   │   ├── lookuptabledat.ci
│   │   │   │   │   ├── lpunc.c
│   │   │   │   │   ├── lpunc.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nnet.c
│   │   │   │   │   ├── nnet.ci
│   │   │   │   │   ├── nnet.h
│   │   │   │   │   ├── number.c
│   │   │   │   │   ├── number.h
│   │   │   │   │   ├── outdict.dat
│   │   │   │   │   ├── postproc.cf
│   │   │   │   │   ├── postproc.ci
│   │   │   │   │   ├── prefix.c
│   │   │   │   │   ├── prefix.h
│   │   │   │   │   ├── printpostproc.cf
│   │   │   │   │   ├── printpostproc.ci
│   │   │   │   │   ├── punc.c
│   │   │   │   │   ├── punc.h
│   │   │   │   │   ├── shrtlist.c
│   │   │   │   │   ├── shrtlist.h
│   │   │   │   │   ├── singlech.c
│   │   │   │   │   ├── singlech.h
│   │   │   │   │   ├── snet.ci
│   │   │   │   │   ├── snet.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── suffix.c
│   │   │   │   │   ├── suffix.h
│   │   │   │   │   ├── tpunc.c
│   │   │   │   │   ├── tpunc.h
│   │   │   │   │   └── viterbixlate.c
│   │   │   │   ├── usa/
│   │   │   │   │   ├── calligrapher.voc
│   │   │   │   │   ├── charcost.c
│   │   │   │   │   ├── charcost.h
│   │   │   │   │   ├── charmap.c
│   │   │   │   │   ├── charmap.h
│   │   │   │   │   ├── fforward.c
│   │   │   │   │   ├── fforward.h
│   │   │   │   │   ├── inferno.rc
│   │   │   │   │   ├── langprob.c
│   │   │   │   │   ├── lookuptabledat.ci
│   │   │   │   │   ├── lpunc.c
│   │   │   │   │   ├── lpunc.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nnet.c
│   │   │   │   │   ├── nnet.ci
│   │   │   │   │   ├── nnet.h
│   │   │   │   │   ├── number.c
│   │   │   │   │   ├── number.h
│   │   │   │   │   ├── outdict.dat
│   │   │   │   │   ├── postproc.cf
│   │   │   │   │   ├── postproc.ci
│   │   │   │   │   ├── prefix.c
│   │   │   │   │   ├── prefix.h
│   │   │   │   │   ├── printpostproc.cf
│   │   │   │   │   ├── printpostproc.ci
│   │   │   │   │   ├── punc.c
│   │   │   │   │   ├── punc.h
│   │   │   │   │   ├── shrtlist.c
│   │   │   │   │   ├── shrtlist.h
│   │   │   │   │   ├── singlech.c
│   │   │   │   │   ├── singlech.h
│   │   │   │   │   ├── snet.ci
│   │   │   │   │   ├── snet.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── suffix.c
│   │   │   │   │   ├── suffix.h
│   │   │   │   │   ├── tpunc.c
│   │   │   │   │   ├── tpunc.h
│   │   │   │   │   ├── usa.lex
│   │   │   │   │   ├── usa.txt
│   │   │   │   │   ├── viterbixlate.c
│   │   │   │   │   └── wordlexusa.txt
│   │   │   │   ├── baseline.c
│   │   │   │   ├── baseline.h
│   │   │   │   ├── beam.c
│   │   │   │   ├── beam.h
│   │   │   │   ├── bullet.c
│   │   │   │   ├── bullet.h
│   │   │   │   ├── dict.c
│   │   │   │   ├── dict.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── email.c
│   │   │   │   ├── email.h
│   │   │   │   ├── engine.c
│   │   │   │   ├── engine.h
│   │   │   │   ├── export.txt
│   │   │   │   ├── filename.c
│   │   │   │   ├── filename.h
│   │   │   │   ├── fsa.c
│   │   │   │   ├── fsa.h
│   │   │   │   ├── hwxapi.c
│   │   │   │   ├── hwxapi.def
│   │   │   │   ├── hwxapip.c
│   │   │   │   ├── hyphen.c
│   │   │   │   ├── hyphen.h
│   │   │   │   ├── inferno.h
│   │   │   │   ├── infernop.h
│   │   │   │   ├── langmod.c
│   │   │   │   ├── langmod.dat
│   │   │   │   ├── langmod.h
│   │   │   │   ├── langmod.txt
│   │   │   │   ├── loadtdnnbin.c
│   │   │   │   ├── loadtdnnbin.h
│   │   │   │   ├── lookuptable.c
│   │   │   │   ├── lookuptable.h
│   │   │   │   ├── makewglex.sh
│   │   │   │   ├── neural.tbl
│   │   │   │   ├── outdict.c
│   │   │   │   ├── outdict.h
│   │   │   │   ├── penapi.def
│   │   │   │   ├── probcost.c
│   │   │   │   ├── probcost.h
│   │   │   │   ├── sysdict.c
│   │   │   │   ├── sysdict.h
│   │   │   │   ├── update.bat
│   │   │   │   ├── viterbi.c
│   │   │   │   ├── viterbi.h
│   │   │   │   ├── web.c
│   │   │   │   ├── web.h
│   │   │   │   ├── wispapis.c
│   │   │   │   ├── wl.c
│   │   │   │   └── wl.h
│   │   │   └── dirs
│   │   ├── madcow/
│   │   │   ├── src/
│   │   │   │   ├── deu/
│   │   │   │   │   ├── linesegnn.c
│   │   │   │   │   ├── maddeu.dsp
│   │   │   │   │   ├── maddeu.vcproj
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── esp/
│   │   │   │   │   ├── linesegnn.c
│   │   │   │   │   ├── madesp.dsp
│   │   │   │   │   ├── madesp.vcproj
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── fra/
│   │   │   │   │   ├── linesegnn.c
│   │   │   │   │   ├── madfra.dsp
│   │   │   │   │   ├── madfra.vcproj
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── uk/
│   │   │   │   │   ├── linesegnn.c
│   │   │   │   │   ├── maduk.dsp
│   │   │   │   │   ├── maduk.vcproj
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── usa/
│   │   │   │   │   ├── linesegnn.c
│   │   │   │   │   ├── madusa.dsp
│   │   │   │   │   ├── madusa.vcproj
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── combiner.c
│   │   │   │   ├── combiner.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── linebrk.c
│   │   │   │   ├── linebrk.h
│   │   │   │   ├── madapi.c
│   │   │   │   ├── madcow.dsw
│   │   │   │   ├── panel.c
│   │   │   │   ├── panel.h
│   │   │   │   ├── porkypost.c
│   │   │   │   ├── porkypost.h
│   │   │   │   ├── postproc.c
│   │   │   │   ├── postproc.h
│   │   │   │   ├── recoutil.c
│   │   │   │   ├── recoutil.h
│   │   │   │   ├── saveink.c
│   │   │   │   ├── stub.c
│   │   │   │   ├── unigram.c
│   │   │   │   └── update.bat
│   │   │   └── dirs
│   │   ├── otter/
│   │   │   ├── inc/
│   │   │   │   └── otter.h
│   │   │   ├── src/
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── arcparm.h
│   │   │   │   ├── arcs.c
│   │   │   │   ├── arcs.h
│   │   │   │   ├── database.c
│   │   │   │   ├── dirs
│   │   │   │   ├── io.c
│   │   │   │   ├── ofeature.c
│   │   │   │   ├── omatch.c
│   │   │   │   ├── omatch2.c
│   │   │   │   ├── otrain.c
│   │   │   │   ├── otter.c
│   │   │   │   ├── otter.dsp
│   │   │   │   ├── otter.vcproj
│   │   │   │   ├── otterfl.c
│   │   │   │   ├── otterp.h
│   │   │   │   ├── proto.h
│   │   │   │   └── sources.inc
│   │   │   └── dirs
│   │   ├── sole/
│   │   │   ├── inc/
│   │   │   │   ├── sole.h
│   │   │   │   ├── solefeat.h
│   │   │   │   └── solep.h
│   │   │   ├── src/
│   │   │   │   ├── charaltlist.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sole.def
│   │   │   │   ├── sole.dsp
│   │   │   │   ├── soleapi.c
│   │   │   │   ├── solefeat.c
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── tsunami/
│   │   │   ├── inc/
│   │   │   │   ├── global.h
│   │   │   │   ├── height.h
│   │   │   │   ├── map.h
│   │   │   │   ├── path.h
│   │   │   │   ├── prob.h
│   │   │   │   ├── recognizer.h
│   │   │   │   ├── reginfo.h
│   │   │   │   ├── testtune.h
│   │   │   │   ├── tsunami.h
│   │   │   │   └── ttune.h
│   │   │   ├── src/
│   │   │   │   ├── eng/
│   │   │   │   │   ├── glyphsym.c
│   │   │   │   │   ├── hwx.c
│   │   │   │   │   ├── hwxeng.def
│   │   │   │   │   ├── hwxeng.dsp
│   │   │   │   │   └── tsunamip.h
│   │   │   │   ├── hwxapi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── snot/
│   │   │   │   │   ├── bidata.c
│   │   │   │   │   ├── bigram.h
│   │   │   │   │   ├── dict.c
│   │   │   │   │   ├── dict.h
│   │   │   │   │   ├── engine.c
│   │   │   │   │   ├── engine.h
│   │   │   │   │   ├── global.c
│   │   │   │   │   ├── global.h
│   │   │   │   │   ├── glyphsym.c
│   │   │   │   │   ├── glyphsym.h
│   │   │   │   │   ├── height.c
│   │   │   │   │   ├── height.h
│   │   │   │   │   ├── hwx.c
│   │   │   │   │   ├── input.c
│   │   │   │   │   ├── input.h
│   │   │   │   │   ├── log.c
│   │   │   │   │   ├── log.h
│   │   │   │   │   ├── msapi.c
│   │   │   │   │   ├── nnet.c
│   │   │   │   │   ├── path.h
│   │   │   │   │   ├── pathsrch.c
│   │   │   │   │   ├── pathsrch.h
│   │   │   │   │   ├── res.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sinfo.c
│   │   │   │   │   ├── sinfo.h
│   │   │   │   │   ├── snot.def
│   │   │   │   │   ├── snot.dsp
│   │   │   │   │   ├── trie.c
│   │   │   │   │   ├── trie.h
│   │   │   │   │   ├── tsunamip.h
│   │   │   │   │   ├── tune.c
│   │   │   │   │   ├── unicode.c
│   │   │   │   │   ├── unidata.c
│   │   │   │   │   ├── xrc.c
│   │   │   │   │   ├── xrc.h
│   │   │   │   │   └── xrcparam.h
│   │   │   │   ├── usa/
│   │   │   │   │   ├── bidata.c
│   │   │   │   │   ├── bigram.h
│   │   │   │   │   ├── dict.c
│   │   │   │   │   ├── dict.dat
│   │   │   │   │   ├── dict.h
│   │   │   │   │   ├── engine.c
│   │   │   │   │   ├── engine.h
│   │   │   │   │   ├── global.c
│   │   │   │   │   ├── global.h
│   │   │   │   │   ├── glyphsym.c
│   │   │   │   │   ├── glyphsym.h
│   │   │   │   │   ├── height.c
│   │   │   │   │   ├── height.h
│   │   │   │   │   ├── hwx.c
│   │   │   │   │   ├── hwxusa.def
│   │   │   │   │   ├── hwxusa.dsp
│   │   │   │   │   ├── hwxusa.rc
│   │   │   │   │   ├── input.c
│   │   │   │   │   ├── input.h
│   │   │   │   │   ├── log.c
│   │   │   │   │   ├── log.h
│   │   │   │   │   ├── msapi.c
│   │   │   │   │   ├── path.h
│   │   │   │   │   ├── pathsrch.c
│   │   │   │   │   ├── pathsrch.h
│   │   │   │   │   ├── res.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sinfo.c
│   │   │   │   │   ├── sinfo.h
│   │   │   │   │   ├── tail.dat
│   │   │   │   │   ├── trie.c
│   │   │   │   │   ├── trie.h
│   │   │   │   │   ├── tsunamip.h
│   │   │   │   │   ├── tune.c
│   │   │   │   │   ├── unidata.c
│   │   │   │   │   ├── update.bat
│   │   │   │   │   ├── usa.lex
│   │   │   │   │   ├── xrc.c
│   │   │   │   │   ├── xrc.h
│   │   │   │   │   └── xrcparam.h
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── global.c
│   │   │   │   ├── height.c
│   │   │   │   ├── mkupdate.pl
│   │   │   │   ├── panel.cpp
│   │   │   │   ├── question.cpp
│   │   │   │   ├── recognizer.c
│   │   │   │   ├── reginfo.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── tsunami.dsp
│   │   │   │   ├── tsunami.vcproj
│   │   │   │   ├── ttune.c
│   │   │   │   ├── ttunefl.c
│   │   │   │   ├── ttunegn.c
│   │   │   │   ├── ttunep.h
│   │   │   │   └── update.bat
│   │   │   └── dirs
│   │   ├── twister/
│   │   │   ├── grouse/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── grouse.h
│   │   │   │   │   ├── grouse_net1.h
│   │   │   │   │   ├── grouse_net2.h
│   │   │   │   │   ├── grouse_table1.h
│   │   │   │   │   └── grouse_table2.h
│   │   │   │   ├── src/
│   │   │   │   │   ├── win2kunicode/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── grouse.c
│   │   │   │   │   ├── grouse.dsp
│   │   │   │   │   ├── grouse.vcproj
│   │   │   │   │   ├── grouse_db.c
│   │   │   │   │   ├── grouse_ftr.c
│   │   │   │   │   ├── grouse_match.c
│   │   │   │   │   ├── grouse_nn.c
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   └── validate.c
│   │   │   │   └── dirs
│   │   │   ├── inc/
│   │   │   │   ├── twister.h
│   │   │   │   └── twisterdefs.h
│   │   │   ├── moth/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── moth.h
│   │   │   │   │   └── mothp.h
│   │   │   │   ├── src/
│   │   │   │   │   ├── win2kunicode/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── caligest.c
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── moth.c
│   │   │   │   │   ├── moth.dsp
│   │   │   │   │   ├── moth.vcproj
│   │   │   │   │   ├── moth_db.c
│   │   │   │   │   ├── polygon.c
│   │   │   │   │   ├── regread.c
│   │   │   │   │   ├── scratchout.c
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   └── taps.c
│   │   │   │   └── dirs
│   │   │   ├── src/
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── mshwgst.def
│   │   │   │   ├── res.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── twister.c
│   │   │   │   ├── twister.dsp
│   │   │   │   ├── twister.rc
│   │   │   │   ├── twister.rcv
│   │   │   │   ├── twister.vcproj
│   │   │   │   └── wispapis.c
│   │   │   └── dirs
│   │   ├── volcano/
│   │   │   ├── dll/
│   │   │   │   ├── chs/
│   │   │   │   │   ├── dev_rare/
│   │   │   │   │   │   ├── bigram.bin
│   │   │   │   │   │   ├── cart.dat
│   │   │   │   │   │   ├── centipede.bin
│   │   │   │   │   │   ├── clbigram.bin
│   │   │   │   │   │   ├── costcalc.bin
│   │   │   │   │   │   ├── fib.dat
│   │   │   │   │   │   ├── free.dat
│   │   │   │   │   │   ├── geostats.bin
│   │   │   │   │   │   ├── locrun.bin
│   │   │   │   │   │   ├── loctrn.bin
│   │   │   │   │   │   ├── otter.dat
│   │   │   │   │   │   ├── prob.bin
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── ttune.bin
│   │   │   │   │   │   ├── unigram.bin
│   │   │   │   │   │   └── zilla.dat
│   │   │   │   │   ├── dev_wince/
│   │   │   │   │   │   ├── bigram.bin
│   │   │   │   │   │   ├── cart.dat
│   │   │   │   │   │   ├── centipede.bin
│   │   │   │   │   │   ├── clbigram.bin
│   │   │   │   │   │   ├── costcalc.bin
│   │   │   │   │   │   ├── fib.dat
│   │   │   │   │   │   ├── free.dat
│   │   │   │   │   │   ├── geostats.bin
│   │   │   │   │   │   ├── locrun.bin
│   │   │   │   │   │   ├── loctrn.bin
│   │   │   │   │   │   ├── otter.dat
│   │   │   │   │   │   ├── prob.bin
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── ttune.bin
│   │   │   │   │   │   ├── unigram.bin
│   │   │   │   │   │   └── zilla.dat
│   │   │   │   │   ├── label_gb1/
│   │   │   │   │   │   ├── bigram.bin
│   │   │   │   │   │   ├── cart.dat
│   │   │   │   │   │   ├── centipede.bin
│   │   │   │   │   │   ├── clbigram.bin
│   │   │   │   │   │   ├── costcalc.bin
│   │   │   │   │   │   ├── fib.dat
│   │   │   │   │   │   ├── free.dat
│   │   │   │   │   │   ├── geostats.bin
│   │   │   │   │   │   ├── locrun.bin
│   │   │   │   │   │   ├── loctrn.bin
│   │   │   │   │   │   ├── otter.dat
│   │   │   │   │   │   ├── prob.bin
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── ttune.bin
│   │   │   │   │   │   ├── unigram.bin
│   │   │   │   │   │   └── zilla.dat
│   │   │   │   │   ├── ship_desktop_i/
│   │   │   │   │   │   ├── bigram.bin
│   │   │   │   │   │   ├── cart.dat
│   │   │   │   │   │   ├── centipede.bin
│   │   │   │   │   │   ├── clbigram.bin
│   │   │   │   │   │   ├── costcalc.bin
│   │   │   │   │   │   ├── fib.dat
│   │   │   │   │   │   ├── free.dat
│   │   │   │   │   │   ├── geostats.bin
│   │   │   │   │   │   ├── locrun.bin
│   │   │   │   │   │   ├── loctrn.bin
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mshwchsr.rc
│   │   │   │   │   │   ├── mshwchsr.rcv
│   │   │   │   │   │   ├── otter.dat
│   │   │   │   │   │   ├── prob.bin
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── ttune.bin
│   │   │   │   │   │   ├── unigram.bin
│   │   │   │   │   │   ├── vtune.bin
│   │   │   │   │   │   └── zilla.dat
│   │   │   │   │   ├── win2kunicode/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dev_rare.cfg
│   │   │   │   │   ├── dev_rare.ini
│   │   │   │   │   ├── dev_wince.cfg
│   │   │   │   │   ├── dev_wince.ini
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── hwxchs.def
│   │   │   │   │   ├── hwxchsi.def
│   │   │   │   │   ├── hwxchsi.dsp
│   │   │   │   │   ├── hwxchsi.rc
│   │   │   │   │   ├── hwxchsi.rcv
│   │   │   │   │   ├── label_gb1.cfg
│   │   │   │   │   ├── label_gb1.ini
│   │   │   │   │   ├── mshwchs.rc
│   │   │   │   │   ├── mshwchs.rcv
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── cht/
│   │   │   │   │   ├── dev_cjk/
│   │   │   │   │   │   ├── bigram.bin
│   │   │   │   │   │   ├── cart.dat
│   │   │   │   │   │   ├── centipede.bin
│   │   │   │   │   │   ├── clbigram.bin
│   │   │   │   │   │   ├── costcalc.bin
│   │   │   │   │   │   ├── fib.dat
│   │   │   │   │   │   ├── free.dat
│   │   │   │   │   │   ├── geostats.bin
│   │   │   │   │   │   ├── locrun.bin
│   │   │   │   │   │   ├── loctrn.bin
│   │   │   │   │   │   ├── otter.dat
│   │   │   │   │   │   ├── prob.bin
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── ttune.bin
│   │   │   │   │   │   ├── unigram.bin
│   │   │   │   │   │   └── zilla.dat
│   │   │   │   │   ├── dev_wince/
│   │   │   │   │   │   ├── bigram.bin
│   │   │   │   │   │   ├── cart.dat
│   │   │   │   │   │   ├── centipede.bin
│   │   │   │   │   │   ├── clbigram.bin
│   │   │   │   │   │   ├── costcalc.bin
│   │   │   │   │   │   ├── fib.dat
│   │   │   │   │   │   ├── free.dat
│   │   │   │   │   │   ├── geostats.bin
│   │   │   │   │   │   ├── locrun.bin
│   │   │   │   │   │   ├── loctrn.bin
│   │   │   │   │   │   ├── otter.dat
│   │   │   │   │   │   ├── prob.bin
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── ttune.bin
│   │   │   │   │   │   ├── unigram.bin
│   │   │   │   │   │   └── zilla.dat
│   │   │   │   │   ├── ship_desktop_i/
│   │   │   │   │   │   ├── bigram.bin
│   │   │   │   │   │   ├── cart.dat
│   │   │   │   │   │   ├── centipede.bin
│   │   │   │   │   │   ├── clbigram.bin
│   │   │   │   │   │   ├── costcalc.bin
│   │   │   │   │   │   ├── fib.dat
│   │   │   │   │   │   ├── free.dat
│   │   │   │   │   │   ├── geostats.bin
│   │   │   │   │   │   ├── locrun.bin
│   │   │   │   │   │   ├── loctrn.bin
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mshwchtr.rc
│   │   │   │   │   │   ├── mshwchtr.rcv
│   │   │   │   │   │   ├── otter.dat
│   │   │   │   │   │   ├── prob.bin
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── ttune.bin
│   │   │   │   │   │   ├── unigram.bin
│   │   │   │   │   │   ├── vtune.bin
│   │   │   │   │   │   └── zilla.dat
│   │   │   │   │   ├── win2kunicode/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dev_cjk.cfg
│   │   │   │   │   ├── dev_cjk.ini
│   │   │   │   │   ├── dev_wince.cfg
│   │   │   │   │   ├── dev_wince.ini
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── hwxcht.def
│   │   │   │   │   ├── hwxchti.def
│   │   │   │   │   ├── hwxchti.dsp
│   │   │   │   │   ├── hwxchti.rc
│   │   │   │   │   ├── hwxchti.rcv
│   │   │   │   │   ├── mshwcht.rc
│   │   │   │   │   ├── mshwcht.rcv
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── jpn/
│   │   │   │   │   ├── ship_desktop/
│   │   │   │   │   │   ├── bigram.bin
│   │   │   │   │   │   ├── centipede.bin
│   │   │   │   │   │   ├── clbigram.bin
│   │   │   │   │   │   ├── costcalc.bin
│   │   │   │   │   │   ├── fib.dat
│   │   │   │   │   │   ├── free.dat
│   │   │   │   │   │   ├── geostats.bin
│   │   │   │   │   │   ├── hawk.dat
│   │   │   │   │   │   ├── locrun.bin
│   │   │   │   │   │   ├── loctrn.bin
│   │   │   │   │   │   ├── otter.dat
│   │   │   │   │   │   ├── prob.bin
│   │   │   │   │   │   ├── ttune.bin
│   │   │   │   │   │   ├── unigram.bin
│   │   │   │   │   │   └── zilla.dat
│   │   │   │   │   ├── ship_desktop_i/
│   │   │   │   │   │   ├── bigram.bin
│   │   │   │   │   │   ├── brknet.bin
│   │   │   │   │   │   ├── cart.dat
│   │   │   │   │   │   ├── centipede.bin
│   │   │   │   │   │   ├── chardet.bin
│   │   │   │   │   │   ├── clbigram.bin
│   │   │   │   │   │   ├── costcalc.bin
│   │   │   │   │   │   ├── fib.dat
│   │   │   │   │   │   ├── free.dat
│   │   │   │   │   │   ├── fugu.bin
│   │   │   │   │   │   ├── geostats.bin
│   │   │   │   │   │   ├── hound.dat
│   │   │   │   │   │   ├── jaws.bin
│   │   │   │   │   │   ├── locrun.bin
│   │   │   │   │   │   ├── loctrn.bin
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mshwjpnr.rc
│   │   │   │   │   │   ├── mshwjpnr.rcv
│   │   │   │   │   │   ├── otter.dat
│   │   │   │   │   │   ├── prob.bin
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── segmnet.bin
│   │   │   │   │   │   ├── sole.bin
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── ttune.bin
│   │   │   │   │   │   ├── unigram.bin
│   │   │   │   │   │   ├── vtune.bin
│   │   │   │   │   │   ├── zilla.dat
│   │   │   │   │   │   └── zillahound.bin
│   │   │   │   │   ├── win2kunicode/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dev_rare.cfg
│   │   │   │   │   ├── dev_rare.ini
│   │   │   │   │   ├── dev_wince.cfg
│   │   │   │   │   ├── dev_wince.ini
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── hwxjpn.def
│   │   │   │   │   ├── hwxjpn.dsp
│   │   │   │   │   ├── hwxjpn.rc
│   │   │   │   │   ├── hwxjpni.def
│   │   │   │   │   ├── hwxjpni.dsp
│   │   │   │   │   ├── hwxjpni.rc
│   │   │   │   │   ├── hwxjpni.rcv
│   │   │   │   │   ├── mshwjpn.rc
│   │   │   │   │   ├── mshwjpn.rcv
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── kor/
│   │   │   │   │   ├── ship_desktop_i/
│   │   │   │   │   │   ├── bigram.bin
│   │   │   │   │   │   ├── cart.dat
│   │   │   │   │   │   ├── centipede.bin
│   │   │   │   │   │   ├── clbigram.bin
│   │   │   │   │   │   ├── costcalc.bin
│   │   │   │   │   │   ├── fib.dat
│   │   │   │   │   │   ├── free.dat
│   │   │   │   │   │   ├── geostats.bin
│   │   │   │   │   │   ├── locrun.bin
│   │   │   │   │   │   ├── loctrn.bin
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mshwkorr.rc
│   │   │   │   │   │   ├── mshwkorr.rcv
│   │   │   │   │   │   ├── otter.dat
│   │   │   │   │   │   ├── prob.bin
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── ttune.bin
│   │   │   │   │   │   ├── unigram.bin
│   │   │   │   │   │   ├── vtune.bin
│   │   │   │   │   │   └── zilla.dat
│   │   │   │   │   ├── win2kunicode/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dev_rare.cfg
│   │   │   │   │   ├── dev_rare.ini
│   │   │   │   │   ├── dev_wince.cfg
│   │   │   │   │   ├── dev_wince.ini
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── hwxkor.def
│   │   │   │   │   ├── hwxkori.def
│   │   │   │   │   ├── hwxkori.dsp
│   │   │   │   │   ├── hwxkori.rc
│   │   │   │   │   ├── hwxkori.rcv
│   │   │   │   │   ├── mshwkor.rc
│   │   │   │   │   ├── mshwkor.rcv
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── bboxfeat.c
│   │   │   │   ├── boxapi.c
│   │   │   │   ├── brk.c
│   │   │   │   ├── brknet.c
│   │   │   │   ├── brknet.h
│   │   │   │   ├── charrec.c
│   │   │   │   ├── dirs
│   │   │   │   ├── eafactoid.c
│   │   │   │   ├── freeapi.c
│   │   │   │   ├── fuguseg.c
│   │   │   │   ├── hwxfe.def
│   │   │   │   ├── hwxfei.def
│   │   │   │   ├── jaws.c
│   │   │   │   ├── jaws.h
│   │   │   │   ├── lattice-lm.cpp
│   │   │   │   ├── lattice.c
│   │   │   │   ├── latticefl.c
│   │   │   │   ├── latticers.c
│   │   │   │   ├── res.h
│   │   │   │   ├── segm.c
│   │   │   │   ├── segm.h
│   │   │   │   ├── segmnet.c
│   │   │   │   ├── sole.c
│   │   │   │   ├── sole.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── strkutil.c
│   │   │   │   ├── volcano.dsp
│   │   │   │   ├── volcano.vcproj
│   │   │   │   ├── volcanoi.dsp
│   │   │   │   ├── volcanoi.vcproj
│   │   │   │   ├── volcanolib.dsp
│   │   │   │   ├── volcanolibi.dsp
│   │   │   │   ├── volcanop.h
│   │   │   │   ├── vtune.c
│   │   │   │   ├── vtunefl.c
│   │   │   │   └── wispapis.c
│   │   │   ├── inc/
│   │   │   │   ├── bboxfeat.h
│   │   │   │   ├── charrec.h
│   │   │   │   ├── lattice-bigram.h
│   │   │   │   ├── lattice.h
│   │   │   │   ├── probhack.h
│   │   │   │   └── vtune.h
│   │   │   └── dirs
│   │   ├── wisp/
│   │   │   └── inc/
│   │   │       ├── recapis.h
│   │   │       ├── recdefs.h
│   │   │       ├── rectypes.h
│   │   │       ├── tpcerror.h
│   │   │       └── tpcshrd.h
│   │   ├── zilla/
│   │   │   ├── inc/
│   │   │   │   ├── jumbotool.h
│   │   │   │   ├── zilla.h
│   │   │   │   └── zillatool.h
│   │   │   ├── src/
│   │   │   │   ├── win2kunicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── jfeature.c
│   │   │   │   ├── jumbo.c
│   │   │   │   ├── matchtrn.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── zfeature.c
│   │   │   │   ├── zilla.c
│   │   │   │   ├── zilla.dsp
│   │   │   │   ├── zilla.vcproj
│   │   │   │   ├── zillafl.c
│   │   │   │   ├── zillagn.c
│   │   │   │   ├── zillahound.c
│   │   │   │   ├── zillap.h
│   │   │   │   ├── zillars.c
│   │   │   │   ├── zmatch.c
│   │   │   │   ├── zmatch2.c
│   │   │   │   └── ztrain.c
│   │   │   └── dirs
│   │   └── dirs
│   └── wisp/
│       └── public/
│           └── sdk/
│               └── inc/
│                   ├── tpcver.cs
│                   ├── tpcver.h
│                   └── tpcver.ver
├── video/
│   ├── matrox/
│   │   ├── mga/
│   │   │   ├── disp/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── hw.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── str.asm
│   │   │   │   │   └── strucs.inc
│   │   │   │   ├── bitblt.c
│   │   │   │   ├── blt.c
│   │   │   │   ├── blt16.c
│   │   │   │   ├── blt24.c
│   │   │   │   ├── blt8.c
│   │   │   │   ├── bltmga.c
│   │   │   │   ├── bltmil.c
│   │   │   │   ├── bltmil24.c
│   │   │   │   ├── brush.c
│   │   │   │   ├── color.c
│   │   │   │   ├── ddraw.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── escape.c
│   │   │   │   ├── fastfill.c
│   │   │   │   ├── fillpath.c
│   │   │   │   ├── heap.c
│   │   │   │   ├── hw.h
│   │   │   │   ├── lines.c
│   │   │   │   ├── lines.h
│   │   │   │   ├── lineto.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mcd.c
│   │   │   │   ├── mcdclip.c
│   │   │   │   ├── mcdhw.h
│   │   │   │   ├── mcdline.c
│   │   │   │   ├── mcdmath.h
│   │   │   │   ├── mcdpoint.c
│   │   │   │   ├── mcdprim.c
│   │   │   │   ├── mcdrend.c
│   │   │   │   ├── mcdtri.c
│   │   │   │   ├── mcdutil.c
│   │   │   │   ├── mcdutil.h
│   │   │   │   ├── misc.c
│   │   │   │   ├── multi.c
│   │   │   │   ├── paint.c
│   │   │   │   ├── palette.c
│   │   │   │   ├── pointer.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stretch.c
│   │   │   │   ├── strips.c
│   │   │   │   ├── textout.c
│   │   │   │   └── thunk.c
│   │   │   ├── mini/
│   │   │   │   ├── i386/
│   │   │   │   │   └── sources
│   │   │   │   ├── bind.h
│   │   │   │   ├── caddi.h
│   │   │   │   ├── clock.c
│   │   │   │   ├── cnvinfo.c
│   │   │   │   ├── ddc.c
│   │   │   │   ├── def.h
│   │   │   │   ├── defbind.h
│   │   │   │   ├── defoldv.h
│   │   │   │   ├── edid.h
│   │   │   │   ├── enc_reg.h
│   │   │   │   ├── fixed.c
│   │   │   │   ├── g3dstd.h
│   │   │   │   ├── getcfg.c
│   │   │   │   ├── global.h
│   │   │   │   ├── lut.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mctlwtst.c
│   │   │   │   ├── mga.c
│   │   │   │   ├── mga.h
│   │   │   │   ├── mga.rc
│   │   │   │   ├── mga_nt.h
│   │   │   │   ├── mgai.h
│   │   │   │   ├── mgai_c.h
│   │   │   │   ├── mgainfo.c
│   │   │   │   ├── mtxcurs.c
│   │   │   │   ├── mtxfont.h
│   │   │   │   ├── mtxinit.c
│   │   │   │   ├── mtxpci.c
│   │   │   │   ├── mtxpci.h
│   │   │   │   ├── mtxvga.c
│   │   │   │   ├── mtxvga.h
│   │   │   │   ├── mtxvideo.c
│   │   │   │   ├── mtxvpro.c
│   │   │   │   ├── mtxvpro.h
│   │   │   │   ├── mvtovid.c
│   │   │   │   ├── proto.h
│   │   │   │   ├── sources
│   │   │   │   ├── switches.h
│   │   │   │   ├── sxci.h
│   │   │   │   ├── sxci_nt.c
│   │   │   │   ├── sys.c
│   │   │   │   ├── tables.c
│   │   │   │   ├── vgadac.c
│   │   │   │   ├── vid.c
│   │   │   │   ├── vidfile.c
│   │   │   │   └── vidfile.h
│   │   │   └── dirs
│   │   └── dirs
│   ├── monitors/
│   │   ├── samplinf/
│   │   │   └── monsamp.inf
│   │   ├── makefile
│   │   ├── monitor.inf
│   │   ├── monitor2.inf
│   │   ├── monitor3.inf
│   │   ├── monitor4.inf
│   │   ├── monitor5.inf
│   │   ├── monitor6.inf
│   │   ├── monitor7.inf
│   │   ├── monitor8.inf
│   │   └── sources
│   ├── ms/
│   │   ├── 3dlabs/
│   │   │   ├── perm2/
│   │   │   │   ├── disp/
│   │   │   │   │   ├── dbgext/
│   │   │   │   │   │   ├── dbgext.hxx
│   │   │   │   │   │   ├── drvext.cxx
│   │   │   │   │   │   ├── extparse.cxx
│   │   │   │   │   │   ├── extparse.h
│   │   │   │   │   │   ├── flags.cxx
│   │   │   │   │   │   ├── help.cxx
│   │   │   │   │   │   ├── kdexts.cxx
│   │   │   │   │   │   ├── kdexts.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── p2kdx.def
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── fasttext.asm
│   │   │   │   │   │   ├── hw.inc
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── strucs.inc
│   │   │   │   │   ├── 3dlabs.htm
│   │   │   │   │   ├── bitblt.c
│   │   │   │   │   ├── brush.c
│   │   │   │   │   ├── brush.h
│   │   │   │   │   ├── clip.c
│   │   │   │   │   ├── clip.h
│   │   │   │   │   ├── d3d.c
│   │   │   │   │   ├── d3dcntxt.h
│   │   │   │   │   ├── d3ddelta.h
│   │   │   │   │   ├── d3ddx6.c
│   │   │   │   │   ├── d3dhw.c
│   │   │   │   │   ├── d3dhw.h
│   │   │   │   │   ├── d3dline.c
│   │   │   │   │   ├── d3dpoint.c
│   │   │   │   │   ├── d3dsoft.h
│   │   │   │   │   ├── d3dstate.c
│   │   │   │   │   ├── d3dtext.h
│   │   │   │   │   ├── d3dtri.c
│   │   │   │   │   ├── d3dtxman.c
│   │   │   │   │   ├── d3dtxman.h
│   │   │   │   │   ├── dd.c
│   │   │   │   │   ├── dd.h
│   │   │   │   │   ├── ddblt.c
│   │   │   │   │   ├── ddcpyblt.c
│   │   │   │   │   ├── dddebug.c
│   │   │   │   │   ├── ddenable.c
│   │   │   │   │   ├── ddldblt.c
│   │   │   │   │   ├── ddstrblt.c
│   │   │   │   │   ├── ddsurf.c
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── directx.h
│   │   │   │   │   ├── download.c
│   │   │   │   │   ├── draw.c
│   │   │   │   │   ├── driver.h
│   │   │   │   │   ├── enable.c
│   │   │   │   │   ├── escape.c
│   │   │   │   │   ├── fastfill.c
│   │   │   │   │   ├── fillpath.c
│   │   │   │   │   ├── gdi.h
│   │   │   │   │   ├── heap.c
│   │   │   │   │   ├── heap.h
│   │   │   │   │   ├── hw.h
│   │   │   │   │   ├── hwinit.c
│   │   │   │   │   ├── hwmisc.c
│   │   │   │   │   ├── lines.c
│   │   │   │   │   ├── lines.h
│   │   │   │   │   ├── lineto.c
│   │   │   │   │   ├── log.c
│   │   │   │   │   ├── log.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── math64.h
│   │   │   │   │   ├── mini.c
│   │   │   │   │   ├── mini.h
│   │   │   │   │   ├── p2ctxt.c
│   │   │   │   │   ├── p2ctxt.h
│   │   │   │   │   ├── p2def.h
│   │   │   │   │   ├── p2rd.h
│   │   │   │   │   ├── p2regs.h
│   │   │   │   │   ├── palette.c
│   │   │   │   │   ├── patnfill.c
│   │   │   │   │   ├── permedia.c
│   │   │   │   │   ├── permedia.h
│   │   │   │   │   ├── pmdef.h
│   │   │   │   │   ├── pointer.c
│   │   │   │   │   ├── pointer.h
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── registry.c
│   │   │   │   │   ├── registry.h
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── rops.c
│   │   │   │   │   ├── rops.h
│   │   │   │   │   ├── solidfil.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stretch.c
│   │   │   │   │   ├── strips.c
│   │   │   │   │   ├── stroke.c
│   │   │   │   │   ├── sync.c
│   │   │   │   │   ├── text.c
│   │   │   │   │   ├── text.h
│   │   │   │   │   ├── textout.c
│   │   │   │   │   ├── thunks.c
│   │   │   │   │   └── tvp4020.h
│   │   │   │   ├── mini/
│   │   │   │   │   ├── 3d_mini.htm
│   │   │   │   │   ├── interupt.c
│   │   │   │   │   ├── interupt.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── p2rd.h
│   │   │   │   │   ├── pciprobe.c
│   │   │   │   │   ├── perm2.inf
│   │   │   │   │   ├── perm2tag.h
│   │   │   │   │   ├── perm2ver.h
│   │   │   │   │   ├── permdata.c
│   │   │   │   │   ├── permedia.c
│   │   │   │   │   ├── permedia.h
│   │   │   │   │   ├── permedia.rc
│   │   │   │   │   ├── permmem.c
│   │   │   │   │   ├── power.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tvp4020.h
│   │   │   │   │   └── video.c
│   │   │   │   └── dirs
│   │   │   ├── perm3/
│   │   │   │   ├── disp/
│   │   │   │   │   ├── dx/
│   │   │   │   │   │   ├── chroma.h
│   │   │   │   │   │   ├── d3d.c
│   │   │   │   │   │   ├── d3dbuff.c
│   │   │   │   │   │   ├── d3dcntxt.c
│   │   │   │   │   │   ├── d3ddp2op.c
│   │   │   │   │   │   ├── d3ddp2p3.c
│   │   │   │   │   │   ├── d3dprim.c
│   │   │   │   │   │   ├── d3dsset.c
│   │   │   │   │   │   ├── d3dsset.h
│   │   │   │   │   │   ├── d3dstate.c
│   │   │   │   │   │   ├── d3dstrct.c
│   │   │   │   │   │   ├── d3dstrct.h
│   │   │   │   │   │   ├── d3dsurf.c
│   │   │   │   │   │   ├── d3dsurf.h
│   │   │   │   │   │   ├── d3dtxman.c
│   │   │   │   │   │   ├── d3dtxman.h
│   │   │   │   │   │   ├── d3dtxt.c
│   │   │   │   │   │   ├── dcontext.h
│   │   │   │   │   │   ├── dd.c
│   │   │   │   │   │   ├── ddblt.c
│   │   │   │   │   │   ├── ddbltfx.c
│   │   │   │   │   │   ├── dddownld.c
│   │   │   │   │   │   ├── ddenable.c
│   │   │   │   │   │   ├── ddover.c
│   │   │   │   │   │   ├── ddover.h
│   │   │   │   │   │   ├── ddsurf.c
│   │   │   │   │   │   ├── ddvideo.c
│   │   │   │   │   │   ├── debug.c
│   │   │   │   │   │   ├── direct3d.h
│   │   │   │   │   │   ├── directx.h
│   │   │   │   │   │   ├── dltamacr.h
│   │   │   │   │   │   ├── dma.h
│   │   │   │   │   │   ├── glint.h
│   │   │   │   │   │   ├── linalloc.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stateset.c
│   │   │   │   │   ├── gdi/
│   │   │   │   │   │   ├── bitblt.c
│   │   │   │   │   │   ├── brush.c
│   │   │   │   │   │   ├── color.c
│   │   │   │   │   │   ├── dbgtags.c
│   │   │   │   │   │   ├── ddraw.c
│   │   │   │   │   │   ├── debug.c
│   │   │   │   │   │   ├── dma.c
│   │   │   │   │   │   ├── enable.c
│   │   │   │   │   │   ├── fillpath.c
│   │   │   │   │   │   ├── glint.h
│   │   │   │   │   │   ├── glntctxt.c
│   │   │   │   │   │   ├── glntctxt.h
│   │   │   │   │   │   ├── glntinit.c
│   │   │   │   │   │   ├── heap.c
│   │   │   │   │   │   ├── lines.c
│   │   │   │   │   │   ├── lines.h
│   │   │   │   │   │   ├── lineto.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── p3rd.h
│   │   │   │   │   │   ├── paint.c
│   │   │   │   │   │   ├── palette.c
│   │   │   │   │   │   ├── pointer.c
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   ├── pxrx.c
│   │   │   │   │   │   ├── pxrx.h
│   │   │   │   │   │   ├── pxrxpoly.c
│   │   │   │   │   │   ├── pxrxstrp.c
│   │   │   │   │   │   ├── pxrxxfer.c
│   │   │   │   │   │   ├── registry.c
│   │   │   │   │   │   ├── res.rc
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stroke.c
│   │   │   │   │   │   ├── sync.c
│   │   │   │   │   │   ├── textout.c
│   │   │   │   │   │   └── thunk.c
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── bitmac2.h
│   │   │   │   │   │   ├── debug.h
│   │   │   │   │   │   ├── driver.h
│   │   │   │   │   │   ├── ereg.h
│   │   │   │   │   │   ├── gigiregl.h
│   │   │   │   │   │   ├── glddtk.h
│   │   │   │   │   │   ├── glglobal.h
│   │   │   │   │   │   ├── glintdef.h
│   │   │   │   │   │   ├── glintfx.h
│   │   │   │   │   │   ├── glintreg.h
│   │   │   │   │   │   ├── gtag.h
│   │   │   │   │   │   ├── linalloc.h
│   │   │   │   │   │   ├── p2rd.h
│   │   │   │   │   │   ├── p3rd.h
│   │   │   │   │   │   ├── p3rxdef.h
│   │   │   │   │   │   ├── pmdef.h
│   │   │   │   │   │   ├── ramdac.h
│   │   │   │   │   │   ├── reg.h
│   │   │   │   │   │   ├── rgb525.h
│   │   │   │   │   │   ├── rgb526.h
│   │   │   │   │   │   ├── rgb528.h
│   │   │   │   │   │   ├── rgb640.h
│   │   │   │   │   │   ├── softcopy.h
│   │   │   │   │   │   ├── surf_fmt.h
│   │   │   │   │   │   ├── tag.h
│   │   │   │   │   │   ├── tvp3026.h
│   │   │   │   │   │   └── tvp4020.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── perm3.htm
│   │   │   │   │   └── readme.htm
│   │   │   │   ├── mini/
│   │   │   │   │   ├── i2c.c
│   │   │   │   │   ├── i2c.h
│   │   │   │   │   ├── interupt.c
│   │   │   │   │   ├── interupt.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── p3rd.h
│   │   │   │   │   ├── perm3.c
│   │   │   │   │   ├── perm3.h
│   │   │   │   │   ├── perm3.inf
│   │   │   │   │   ├── perm3.rc
│   │   │   │   │   ├── perm3dat.c
│   │   │   │   │   ├── perm3io.c
│   │   │   │   │   ├── power.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── video.c
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── 8514a/
│   │   │   ├── disp/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── fastfill.asm
│   │   │   │   │   ├── fastline.asm
│   │   │   │   │   ├── fasttext.asm
│   │   │   │   │   ├── hw.inc
│   │   │   │   │   ├── lines.asm
│   │   │   │   │   ├── lines.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── strucs.inc
│   │   │   │   ├── bitblt.c
│   │   │   │   ├── bltio.c
│   │   │   │   ├── brush.c
│   │   │   │   ├── color.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── fastfill.c
│   │   │   │   ├── fillpath.c
│   │   │   │   ├── heap.c
│   │   │   │   ├── hw.h
│   │   │   │   ├── intline.c
│   │   │   │   ├── lines.c
│   │   │   │   ├── lines.h
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── paint.c
│   │   │   │   ├── palette.c
│   │   │   │   ├── pointer.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stretch.c
│   │   │   │   ├── strips.c
│   │   │   │   ├── stroke.c
│   │   │   │   ├── textout.c
│   │   │   │   └── thunk.c
│   │   │   └── dirs
│   │   ├── ati/
│   │   │   ├── disp/
│   │   │   │   ├── i386/
│   │   │   │   │   └── sources
│   │   │   │   ├── atint.h
│   │   │   │   ├── bank.c
│   │   │   │   ├── bitblt.c
│   │   │   │   ├── blti32.c
│   │   │   │   ├── bltm32.c
│   │   │   │   ├── bltm64-2.c
│   │   │   │   ├── bltm64.c
│   │   │   │   ├── brush.c
│   │   │   │   ├── color.c
│   │   │   │   ├── dci.c
│   │   │   │   ├── dci.h
│   │   │   │   ├── ddraw.c
│   │   │   │   ├── ddraw32i.c
│   │   │   │   ├── ddraw32m.c
│   │   │   │   ├── ddraw64.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── escape.c
│   │   │   │   ├── fastfill.c
│   │   │   │   ├── fillpath.c
│   │   │   │   ├── heap.c
│   │   │   │   ├── hw.h
│   │   │   │   ├── lines.c
│   │   │   │   ├── lines.h
│   │   │   │   ├── lineto.c
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── multi.c
│   │   │   │   ├── overlay.c
│   │   │   │   ├── paint.c
│   │   │   │   ├── pal_supp.c
│   │   │   │   ├── pal_supp.h
│   │   │   │   ├── palette.c
│   │   │   │   ├── pointer.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── sources
│   │   │   │   ├── str.c
│   │   │   │   ├── stretch.c
│   │   │   │   ├── strips.c
│   │   │   │   ├── textout.c
│   │   │   │   └── thunk.c
│   │   │   ├── mini/
│   │   │   │   ├── i386/
│   │   │   │   │   └── sources
│   │   │   │   ├── amach.h
│   │   │   │   ├── amach1.h
│   │   │   │   ├── amachcx.h
│   │   │   │   ├── atimp.c
│   │   │   │   ├── atimp.h
│   │   │   │   ├── atimp.rc
│   │   │   │   ├── atint.h
│   │   │   │   ├── atioem.c
│   │   │   │   ├── atioem.h
│   │   │   │   ├── cvtddc.c
│   │   │   │   ├── cvtddc.h
│   │   │   │   ├── cvtvdif.c
│   │   │   │   ├── cvtvdif.h
│   │   │   │   ├── cvtvga.c
│   │   │   │   ├── cvtvga.h
│   │   │   │   ├── ddc50.c
│   │   │   │   ├── detect_m.c
│   │   │   │   ├── detect_m.h
│   │   │   │   ├── dpms.c
│   │   │   │   ├── dpms.h
│   │   │   │   ├── dynainit.h
│   │   │   │   ├── dynatime.h
│   │   │   │   ├── eeprom.c
│   │   │   │   ├── eeprom.h
│   │   │   │   ├── eevga.c
│   │   │   │   ├── init_cx.c
│   │   │   │   ├── init_cx.h
│   │   │   │   ├── init_m.c
│   │   │   │   ├── init_m.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── modes_m.c
│   │   │   │   ├── modes_m.h
│   │   │   │   ├── query_cx.c
│   │   │   │   ├── query_cx.h
│   │   │   │   ├── query_m.c
│   │   │   │   ├── query_m.h
│   │   │   │   ├── services.c
│   │   │   │   ├── services.h
│   │   │   │   ├── setup_cx.c
│   │   │   │   ├── setup_cx.h
│   │   │   │   ├── setup_m.c
│   │   │   │   ├── setup_m.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdtyp.h
│   │   │   │   ├── vdpdata.h
│   │   │   │   ├── vdptocrt.c
│   │   │   │   ├── vdptocrt.h
│   │   │   │   └── vidlog.mc
│   │   │   └── dirs
│   │   ├── cirrus/
│   │   │   ├── disp/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── hw.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── strucs.inc
│   │   │   │   │   └── strx86.asm
│   │   │   │   ├── 7555bw.h
│   │   │   │   ├── 7555over.c
│   │   │   │   ├── bank.c
│   │   │   │   ├── bitblt.c
│   │   │   │   ├── bltio.c
│   │   │   │   ├── bltmm.c
│   │   │   │   ├── brush.c
│   │   │   │   ├── clioctl.h
│   │   │   │   ├── color.c
│   │   │   │   ├── ddraw.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── dispint.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── escape.c
│   │   │   │   ├── fastfill.c
│   │   │   │   ├── fillpath.c
│   │   │   │   ├── gamma.c
│   │   │   │   ├── heap.c
│   │   │   │   ├── hw.h
│   │   │   │   ├── lines.c
│   │   │   │   ├── lines.h
│   │   │   │   ├── lineto.c
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── overlay.c
│   │   │   │   ├── overlay.h
│   │   │   │   ├── palette.c
│   │   │   │   ├── panflags.h
│   │   │   │   ├── pointer.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── sources
│   │   │   │   ├── str.c
│   │   │   │   ├── stretch.c
│   │   │   │   ├── stripio.c
│   │   │   │   ├── stripmm.c
│   │   │   │   ├── stroke.c
│   │   │   │   ├── textout.c
│   │   │   │   └── thunk.c
│   │   │   ├── mini/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── clcursor.asm
│   │   │   │   │   ├── clhard.asm
│   │   │   │   │   ├── clvga.inc
│   │   │   │   │   ├── egavga.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── panelutl/
│   │   │   │   │   ├── crt.exe
│   │   │   │   │   ├── lcd.exe
│   │   │   │   │   └── simul.exe
│   │   │   │   ├── callback.c
│   │   │   │   ├── cirrus.c
│   │   │   │   ├── cirrus.h
│   │   │   │   ├── cirrus.inf
│   │   │   │   ├── cirrus.rc
│   │   │   │   ├── cldata.c
│   │   │   │   ├── clddc2b.c
│   │   │   │   ├── clddk.h
│   │   │   │   ├── clgamma.c
│   │   │   │   ├── clioctl.h
│   │   │   │   ├── clmini.h
│   │   │   │   ├── clpanel.c
│   │   │   │   ├── cmdcnst.h
│   │   │   │   ├── ddc.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mode542x.h
│   │   │   │   ├── mode543x.h
│   │   │   │   ├── mode6410.h
│   │   │   │   ├── mode6420.h
│   │   │   │   ├── modeset.c
│   │   │   │   ├── sources
│   │   │   │   ├── sr754x.c
│   │   │   │   └── sr754x.h
│   │   │   └── dirs
│   │   ├── compaq.qv/
│   │   │   ├── disp/
│   │   │   │   ├── bank.c
│   │   │   │   ├── bitblt.c
│   │   │   │   ├── bltio.c
│   │   │   │   ├── bltmm.c
│   │   │   │   ├── brush.c
│   │   │   │   ├── color.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── fastfill.c
│   │   │   │   ├── fillpath.c
│   │   │   │   ├── heap.c
│   │   │   │   ├── hw.h
│   │   │   │   ├── lines.c
│   │   │   │   ├── lines.h
│   │   │   │   ├── makefile
│   │   │   │   ├── multi.c
│   │   │   │   ├── paint.c
│   │   │   │   ├── palette.c
│   │   │   │   ├── pointer.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── rxhw.c
│   │   │   │   ├── sources
│   │   │   │   ├── strips.c
│   │   │   │   ├── textout.c
│   │   │   │   └── thunk.c
│   │   │   ├── mini/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── qvhard.asm
│   │   │   │   │   └── sources
│   │   │   │   ├── cmdcnst.h
│   │   │   │   ├── ctlrasic.c
│   │   │   │   ├── ctlrtype.c
│   │   │   │   ├── dactype.c
│   │   │   │   ├── makefile
│   │   │   │   ├── modeqv.h
│   │   │   │   ├── modeset.c
│   │   │   │   ├── modeset.h
│   │   │   │   ├── qry_nt.h
│   │   │   │   ├── qv_data.h
│   │   │   │   ├── qvision.c
│   │   │   │   ├── qvision.h
│   │   │   │   ├── qvision.rc
│   │   │   │   ├── qvlog.mc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── framebuf/
│   │   │   ├── disp/
│   │   │   │   ├── color.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── framebuf.htm
│   │   │   │   ├── framebuf.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── palette.c
│   │   │   │   ├── pointer.c
│   │   │   │   ├── screen.c
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── fsvga/
│   │   │   ├── driver/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── fsconins/
│   │   │   │   ├── fsconins.cpp
│   │   │   │   ├── fsconins.def
│   │   │   │   ├── fsconins.h
│   │   │   │   ├── fsconins.rc
│   │   │   │   ├── fsconins.sld
│   │   │   │   ├── makefile
│   │   │   │   ├── oc.cpp
│   │   │   │   ├── oc.h
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── inf/
│   │   │   │   ├── chs/
│   │   │   │   │   └── fsvga.txt
│   │   │   │   ├── cht/
│   │   │   │   │   └── fsvga.txt
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── chsinf/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── chtinf/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── gerinf/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── jpninf/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── korinf/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── usainf/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── jpn/
│   │   │   │   │   └── fsvga.txt
│   │   │   │   ├── kor/
│   │   │   │   │   └── fsvga.txt
│   │   │   │   ├── usa/
│   │   │   │   │   └── fsvga.txt
│   │   │   │   ├── dirs
│   │   │   │   ├── fsvga.inx
│   │   │   │   ├── fsvgaadd.inf
│   │   │   │   ├── fsvgadel.inf
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources.inc
│   │   │   ├── dirs
│   │   │   ├── drawscrn.c
│   │   │   ├── foncache.c
│   │   │   ├── fsvga.c
│   │   │   ├── fsvga.h
│   │   │   ├── fsvga.rc
│   │   │   ├── fsvgalog.mc
│   │   │   ├── misc.c
│   │   │   ├── pnp.c
│   │   │   ├── port.c
│   │   │   ├── sources.inc
│   │   │   └── vga.h
│   │   ├── headless/
│   │   │   ├── disp/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   └── sources
│   │   │   ├── mini/
│   │   │   │   ├── headdata.c
│   │   │   │   ├── headless.c
│   │   │   │   ├── headless.h
│   │   │   │   ├── headless.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── modeset.c
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── laguna/
│   │   │   ├── disp/
│   │   │   │   ├── cl5465/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── font.inc
│   │   │   │   │   │   ├── i386brus.asm
│   │   │   │   │   │   ├── laguna.inc
│   │   │   │   │   │   ├── macros.inc
│   │   │   │   │   │   ├── patblt.asm
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── text.asm
│   │   │   │   │   │   └── winnt.inc
│   │   │   │   │   ├── 5465bw.c
│   │   │   │   │   ├── 5465over.c
│   │   │   │   │   ├── bitblt.c
│   │   │   │   │   ├── blt65.c
│   │   │   │   │   ├── blt_dir.c
│   │   │   │   │   ├── blt_dl.c
│   │   │   │   │   ├── bltmm.c
│   │   │   │   │   ├── brush.c
│   │   │   │   │   ├── cl5465.def
│   │   │   │   │   ├── color.c
│   │   │   │   │   ├── copybits.c
│   │   │   │   │   ├── ddblt.c
│   │   │   │   │   ├── ddflip.c
│   │   │   │   │   ├── ddraw.c
│   │   │   │   │   ├── ddsurf.c
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── dev2dev.c
│   │   │   │   │   ├── displist.c
│   │   │   │   │   ├── enable.c
│   │   │   │   │   ├── escape.c
│   │   │   │   │   ├── fastfill.c
│   │   │   │   │   ├── fillpath.c
│   │   │   │   │   ├── framebuf.rc
│   │   │   │   │   ├── hdtable.c
│   │   │   │   │   ├── host2scn.c
│   │   │   │   │   ├── init.c
│   │   │   │   │   ├── lines.c
│   │   │   │   │   ├── lineto.c
│   │   │   │   │   ├── logfile.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mcd.c
│   │   │   │   │   ├── mcdclip.c
│   │   │   │   │   ├── mcdhw.h
│   │   │   │   │   ├── mcdline.c
│   │   │   │   │   ├── mcdmath.h
│   │   │   │   │   ├── mcdnabl.c
│   │   │   │   │   ├── mcdpoint.c
│   │   │   │   │   ├── mcdprim.c
│   │   │   │   │   ├── mcdrend.c
│   │   │   │   │   ├── mcdrv.h
│   │   │   │   │   ├── mcdtri.c
│   │   │   │   │   ├── mcdutil.c
│   │   │   │   │   ├── mcdutil.h
│   │   │   │   │   ├── memmgr.c
│   │   │   │   │   ├── mmcore.c
│   │   │   │   │   ├── overlay.c
│   │   │   │   │   ├── paint.c
│   │   │   │   │   ├── palette.c
│   │   │   │   │   ├── path.c
│   │   │   │   │   ├── pattern.c
│   │   │   │   │   ├── pointer.c
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── pwrmgr.c
│   │   │   │   │   ├── screen.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ssbits.c
│   │   │   │   │   ├── stretch.c
│   │   │   │   │   ├── strips.c
│   │   │   │   │   ├── stroke.c
│   │   │   │   │   ├── sync.c
│   │   │   │   │   ├── texparm.c
│   │   │   │   │   ├── textout.c
│   │   │   │   │   └── xlate.c
│   │   │   │   ├── cl546x/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── font.inc
│   │   │   │   │   │   ├── i386brus.asm
│   │   │   │   │   │   ├── laguna.inc
│   │   │   │   │   │   ├── macros.inc
│   │   │   │   │   │   ├── patblt.asm
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── text.asm
│   │   │   │   │   │   └── winnt.inc
│   │   │   │   │   ├── 5465bw.c
│   │   │   │   │   ├── 5465over.c
│   │   │   │   │   ├── bitblt.c
│   │   │   │   │   ├── blt65.c
│   │   │   │   │   ├── blt_dir.c
│   │   │   │   │   ├── blt_dl.c
│   │   │   │   │   ├── bltmm.c
│   │   │   │   │   ├── brush.c
│   │   │   │   │   ├── cl546x.def
│   │   │   │   │   ├── color.c
│   │   │   │   │   ├── copybits.c
│   │   │   │   │   ├── ddblt.c
│   │   │   │   │   ├── ddflip.c
│   │   │   │   │   ├── ddraw.c
│   │   │   │   │   ├── ddsurf.c
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── dev2dev.c
│   │   │   │   │   ├── enable.c
│   │   │   │   │   ├── escape.c
│   │   │   │   │   ├── fastfill.c
│   │   │   │   │   ├── fillpath.c
│   │   │   │   │   ├── framebuf.rc
│   │   │   │   │   ├── hdtable.c
│   │   │   │   │   ├── host2scn.c
│   │   │   │   │   ├── lines.c
│   │   │   │   │   ├── lineto.c
│   │   │   │   │   ├── logfile.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── memmgr.c
│   │   │   │   │   ├── mmcore.c
│   │   │   │   │   ├── overlay.c
│   │   │   │   │   ├── paint.c
│   │   │   │   │   ├── palette.c
│   │   │   │   │   ├── path.c
│   │   │   │   │   ├── pattern.c
│   │   │   │   │   ├── pointer.c
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── pwrmgr.c
│   │   │   │   │   ├── screen.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ssbits.c
│   │   │   │   │   ├── stretch.c
│   │   │   │   │   ├── strips.c
│   │   │   │   │   ├── stroke.c
│   │   │   │   │   ├── sync.c
│   │   │   │   │   ├── textout.c
│   │   │   │   │   └── xlate.c
│   │   │   │   ├── include/
│   │   │   │   │   ├── 5465bw.h
│   │   │   │   │   ├── bltp.h
│   │   │   │   │   ├── brush.h
│   │   │   │   │   ├── bw.h
│   │   │   │   │   ├── clioctl.h
│   │   │   │   │   ├── config.h
│   │   │   │   │   ├── ddinline.h
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── driver.h
│   │   │   │   │   ├── font.h
│   │   │   │   │   ├── hdtable.h
│   │   │   │   │   ├── l2d.h
│   │   │   │   │   ├── l3d.h
│   │   │   │   │   ├── l3system.h
│   │   │   │   │   ├── laguna.h
│   │   │   │   │   ├── lgddmsg.h
│   │   │   │   │   ├── lgregs.h
│   │   │   │   │   ├── lgtypes.h
│   │   │   │   │   ├── lines.h
│   │   │   │   │   ├── memmgr.h
│   │   │   │   │   ├── mmcore.h
│   │   │   │   │   ├── optimize.h
│   │   │   │   │   ├── overlay.h
│   │   │   │   │   ├── pwrmgr.h
│   │   │   │   │   ├── roptab.h
│   │   │   │   │   ├── setmode.h
│   │   │   │   │   ├── swat.h
│   │   │   │   │   ├── type.h
│   │   │   │   │   ├── version.h
│   │   │   │   │   └── xlate.h
│   │   │   │   └── dirs
│   │   │   ├── mini/
│   │   │   │   ├── cl546x/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── cfglgmem.asm
│   │   │   │   │   │   ├── cfglgmem.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── cglmode.exe
│   │   │   │   │   ├── cirrus.c
│   │   │   │   │   ├── cirrus.rc
│   │   │   │   │   ├── clddc2b.c
│   │   │   │   │   ├── logfile.c
│   │   │   │   │   ├── logfile.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mode62.ini
│   │   │   │   │   ├── mode64.ini
│   │   │   │   │   ├── mode65.ini
│   │   │   │   │   ├── modemon.h
│   │   │   │   │   ├── modestr.c
│   │   │   │   │   ├── modestr.h
│   │   │   │   │   ├── mtbl.c
│   │   │   │   │   ├── setmode.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── structs.h
│   │   │   │   ├── include/
│   │   │   │   │   ├── 5465bw.h
│   │   │   │   │   ├── bltp.h
│   │   │   │   │   ├── brush.h
│   │   │   │   │   ├── bw.h
│   │   │   │   │   ├── cirrus.h
│   │   │   │   │   ├── clioctl.h
│   │   │   │   │   ├── config.h
│   │   │   │   │   ├── ddinline.h
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── driver.h
│   │   │   │   │   ├── font.h
│   │   │   │   │   ├── hdtable.h
│   │   │   │   │   ├── l2d.h
│   │   │   │   │   ├── l3d.h
│   │   │   │   │   ├── l3system.h
│   │   │   │   │   ├── laguna.h
│   │   │   │   │   ├── lgddmsg.h
│   │   │   │   │   ├── lgregs.h
│   │   │   │   │   ├── lgtypes.h
│   │   │   │   │   ├── lines.h
│   │   │   │   │   ├── memmgr.h
│   │   │   │   │   ├── mmcore.h
│   │   │   │   │   ├── optimize.h
│   │   │   │   │   ├── overlay.h
│   │   │   │   │   ├── pwrmgr.h
│   │   │   │   │   ├── roptab.h
│   │   │   │   │   ├── setmode.h
│   │   │   │   │   ├── swat.h
│   │   │   │   │   ├── type.h
│   │   │   │   │   ├── version.h
│   │   │   │   │   └── xlate.h
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── mirror/
│   │   │   ├── app/
│   │   │   │   ├── htm/
│   │   │   │   │   ├── mirror.htm
│   │   │   │   │   └── summary.htm
│   │   │   │   ├── ddmlapp.rc
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mirror.inf
│   │   │   │   ├── mirror.reg
│   │   │   │   ├── readme.htm
│   │   │   │   └── sources
│   │   │   ├── disp/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mirror.htm
│   │   │   │   ├── mirror.rc
│   │   │   │   ├── screen.c
│   │   │   │   └── sources
│   │   │   ├── mini/
│   │   │   │   ├── makefile
│   │   │   │   ├── mirror.c
│   │   │   │   ├── mirror.def
│   │   │   │   ├── mirror.h
│   │   │   │   ├── mirror.rc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── modex/
│   │   │   ├── disp/
│   │   │   │   ├── color.c
│   │   │   │   ├── ddraw.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── draw.c
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── hardware.c
│   │   │   │   ├── hw.h
│   │   │   │   ├── makefile
│   │   │   │   ├── palette.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── port/
│   │   │   ├── amd64/
│   │   │   │   ├── portamd64.c
│   │   │   │   └── sources
│   │   │   ├── i386/
│   │   │   │   ├── porti386.c
│   │   │   │   └── sources
│   │   │   ├── ia64/
│   │   │   │   ├── portia64.c
│   │   │   │   └── sources
│   │   │   ├── acpi.c
│   │   │   ├── agp.c
│   │   │   ├── ddc.c
│   │   │   ├── dma.c
│   │   │   ├── dma.txt
│   │   │   ├── dmapub.txt
│   │   │   ├── dump.c
│   │   │   ├── edid.c
│   │   │   ├── enum.c
│   │   │   ├── i2c.c
│   │   │   ├── i2c2.c
│   │   │   ├── makefile
│   │   │   ├── ops.c
│   │   │   ├── pedid.h
│   │   │   ├── pnp.c
│   │   │   ├── registry.c
│   │   │   ├── sources
│   │   │   ├── sync.c
│   │   │   ├── videoprt.c
│   │   │   ├── videoprt.h
│   │   │   ├── videoprt.rc
│   │   │   ├── videoprt.src
│   │   │   └── vpdata.c
│   │   ├── s3/
│   │   │   ├── disp/
│   │   │   │   ├── bank.c
│   │   │   │   ├── bitblt.c
│   │   │   │   ├── bltio.c
│   │   │   │   ├── bltmm.c
│   │   │   │   ├── brush.c
│   │   │   │   ├── ddraw.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── fastfill.c
│   │   │   │   ├── fillpath.c
│   │   │   │   ├── heap.c
│   │   │   │   ├── hw.h
│   │   │   │   ├── lines.c
│   │   │   │   ├── lines.h
│   │   │   │   ├── lineto.c
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── palette.c
│   │   │   │   ├── pointer.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── s3.htm
│   │   │   │   ├── sources
│   │   │   │   ├── str.c
│   │   │   │   ├── stretch.c
│   │   │   │   ├── strips.c
│   │   │   │   └── textout.c
│   │   │   ├── mini/
│   │   │   │   ├── i386/
│   │   │   │   │   └── sources
│   │   │   │   ├── cmdcnst.h
│   │   │   │   ├── ddc.c
│   │   │   │   ├── makefile
│   │   │   │   ├── nnclk.c
│   │   │   │   ├── s3.c
│   │   │   │   ├── s3.h
│   │   │   │   ├── s3.rc
│   │   │   │   ├── s3data.c
│   │   │   │   ├── s3ddc.c
│   │   │   │   ├── s3ddc.h
│   │   │   │   ├── sdac.c
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── test/
│   │   │   ├── moninf/
│   │   │   │   ├── res/
│   │   │   │   │   ├── moninf.ico
│   │   │   │   │   └── moninf.rc2
│   │   │   │   ├── comalias.cpp
│   │   │   │   ├── comsect.cpp
│   │   │   │   ├── dumpinf.cpp
│   │   │   │   ├── mon.h
│   │   │   │   ├── moninf.cpp
│   │   │   │   ├── moninf.dsp
│   │   │   │   ├── moninf.dsw
│   │   │   │   ├── moninf.h
│   │   │   │   ├── moninf.rc
│   │   │   │   ├── moninfdlg.cpp
│   │   │   │   ├── moninfdlg.h
│   │   │   │   ├── parseinf.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── suminf.cpp
│   │   │   └── vchk/
│   │   │       ├── allowed.cpp
│   │   │       ├── allowed.h
│   │   │       ├── ilimpchk.cpp
│   │   │       ├── ilimpchk.h
│   │   │       ├── makefile
│   │   │       ├── pefile.c
│   │   │       ├── pefile.h
│   │   │       ├── sources
│   │   │       ├── stdafx.h
│   │   │       ├── vchk.cpp
│   │   │       └── vchk.h
│   │   ├── tseng/
│   │   │   ├── mini/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── et4hard.asm
│   │   │   │   │   └── sources
│   │   │   │   ├── cmdcnst.h
│   │   │   │   ├── et4000.c
│   │   │   │   ├── et4000.h
│   │   │   │   ├── et400dat.c
│   │   │   │   ├── makefile
│   │   │   │   ├── modeset.c
│   │   │   │   ├── sources
│   │   │   │   └── tseng.rc
│   │   │   └── dirs
│   │   ├── vga/
│   │   │   ├── disp/
│   │   │   │   ├── 16bpp/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── driver.inc
│   │   │   │   │   │   ├── egavga.inc
│   │   │   │   │   │   ├── ropdefs.inc
│   │   │   │   │   │   ├── scroll.asm
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── strucs.inc
│   │   │   │   │   │   ├── unroll.inc
│   │   │   │   │   │   └── vgaregs.asm
│   │   │   │   │   ├── bank.c
│   │   │   │   │   ├── bankmgr.c
│   │   │   │   │   ├── bitblt.c
│   │   │   │   │   ├── color.c
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── driver.h
│   │   │   │   │   ├── enable.c
│   │   │   │   │   ├── lines.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── paint.c
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── screen.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── textout.c
│   │   │   │   ├── 4bpp/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── alignblt.asm
│   │   │   │   │   │   ├── bitblt.inc
│   │   │   │   │   │   ├── blt.asm
│   │   │   │   │   │   ├── brushes.asm
│   │   │   │   │   │   ├── cblt.asm
│   │   │   │   │   │   ├── cmacflat.inc
│   │   │   │   │   │   ├── colorpat.asm
│   │   │   │   │   │   ├── cpybits.asm
│   │   │   │   │   │   ├── devdata.inc
│   │   │   │   │   │   ├── dfb2dfb.asm
│   │   │   │   │   │   ├── dfb2dib.asm
│   │   │   │   │   │   ├── dfb2vga.asm
│   │   │   │   │   │   ├── dfbfill.asm
│   │   │   │   │   │   ├── dfbline.asm
│   │   │   │   │   │   ├── dfbpat.asm
│   │   │   │   │   │   ├── dib2vga.asm
│   │   │   │   │   │   ├── dibs.asm
│   │   │   │   │   │   ├── display.inc
│   │   │   │   │   │   ├── driver.inc
│   │   │   │   │   │   ├── egavga.inc
│   │   │   │   │   │   ├── fasttext.asm
│   │   │   │   │   │   ├── lines.inc
│   │   │   │   │   │   ├── nalgnblt.asm
│   │   │   │   │   │   ├── patblt.asm
│   │   │   │   │   │   ├── pointer.asm
│   │   │   │   │   │   ├── pointer.inc
│   │   │   │   │   │   ├── ppc.inc
│   │   │   │   │   │   ├── restscrn.asm
│   │   │   │   │   │   ├── rleblts.asm
│   │   │   │   │   │   ├── ropdefs.inc
│   │   │   │   │   │   ├── roptable.inc
│   │   │   │   │   │   ├── savescrn.asm
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── strucs.inc
│   │   │   │   │   │   ├── unroll.inc
│   │   │   │   │   │   ├── vgablts.asm
│   │   │   │   │   │   ├── vgalines.asm
│   │   │   │   │   │   ├── vgaregs.asm
│   │   │   │   │   │   └── vgastrps.asm
│   │   │   │   │   ├── bank.c
│   │   │   │   │   ├── bitblt.c
│   │   │   │   │   ├── bitblt.h
│   │   │   │   │   ├── bltcom.txt
│   │   │   │   │   ├── brush.c
│   │   │   │   │   ├── brush.h
│   │   │   │   │   ├── color.c
│   │   │   │   │   ├── copybits.c
│   │   │   │   │   ├── creatdfb.c
│   │   │   │   │   ├── cursor.c
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── driver.h
│   │   │   │   │   ├── enable.c
│   │   │   │   │   ├── fillpath.c
│   │   │   │   │   ├── gdiinfo.c
│   │   │   │   │   ├── hardware.c
│   │   │   │   │   ├── lines.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── paint.c
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── rleblt.c
│   │   │   │   │   ├── savescr.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stroke.c
│   │   │   │   │   ├── textout.c
│   │   │   │   │   └── textout.h
│   │   │   │   ├── 8bpp/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── colorpat.asm
│   │   │   │   │   │   ├── driver.inc
│   │   │   │   │   │   ├── egavga.inc
│   │   │   │   │   │   ├── fastline.asm
│   │   │   │   │   │   ├── fasttext.asm
│   │   │   │   │   │   ├── lines.asm
│   │   │   │   │   │   ├── lines.inc
│   │   │   │   │   │   ├── monopat.asm
│   │   │   │   │   │   ├── ropdefs.inc
│   │   │   │   │   │   ├── scroll.asm
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── srccopy.asm
│   │   │   │   │   │   ├── stretch8.asm
│   │   │   │   │   │   ├── strips.asm
│   │   │   │   │   │   ├── strucs.inc
│   │   │   │   │   │   ├── unroll.inc
│   │   │   │   │   │   ├── vgablts.asm
│   │   │   │   │   │   └── vgaregs.asm
│   │   │   │   │   ├── bank.c
│   │   │   │   │   ├── bankmgr.c
│   │   │   │   │   ├── bitblt.c
│   │   │   │   │   ├── brush.c
│   │   │   │   │   ├── color.c
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── driver.h
│   │   │   │   │   ├── enable.c
│   │   │   │   │   ├── fillpath.c
│   │   │   │   │   ├── lines.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── paint.c
│   │   │   │   │   ├── palette.c
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── savescr.c
│   │   │   │   │   ├── screen.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stretch.c
│   │   │   │   │   ├── stroke.c
│   │   │   │   │   ├── textout.c
│   │   │   │   │   └── vga64k256.sld
│   │   │   │   └── dirs
│   │   │   ├── mini/
│   │   │   │   ├── amd64/
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vgahard.c
│   │   │   │   ├── i386/
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vgahard.asm
│   │   │   │   ├── ia64/
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vgahard.c
│   │   │   │   ├── cmdcnst.h
│   │   │   │   ├── makefile
│   │   │   │   ├── modeset.c
│   │   │   │   ├── oldmodes.sav
│   │   │   │   ├── oldvga.c
│   │   │   │   ├── sources
│   │   │   │   ├── vesa.c
│   │   │   │   ├── vesa.h
│   │   │   │   ├── vga.c
│   │   │   │   ├── vga.h
│   │   │   │   ├── vga.rc
│   │   │   │   └── vgadata.c
│   │   │   └── dirs
│   │   ├── vgarisc/
│   │   │   ├── disp/
│   │   │   │   ├── color.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── draw.c
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── hardware.c
│   │   │   │   ├── hw.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── videosim/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── videodat.c
│   │   │   ├── videosim.c
│   │   │   ├── videosim.h
│   │   │   ├── videosim.inf
│   │   │   └── videosim.rc
│   │   ├── w32/
│   │   │   ├── disp/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── fasttext.asm
│   │   │   │   │   ├── hw.inc
│   │   │   │   │   ├── lines.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── str.asm
│   │   │   │   │   └── strucs.inc
│   │   │   │   ├── bank.c
│   │   │   │   ├── bitblt.c
│   │   │   │   ├── brush.c
│   │   │   │   ├── color.c
│   │   │   │   ├── ddraw.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── heap.c
│   │   │   │   ├── hw.h
│   │   │   │   ├── intline.c
│   │   │   │   ├── lines.c
│   │   │   │   ├── lines.h
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── paint.c
│   │   │   │   ├── palette.c
│   │   │   │   ├── pointer.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── sources
│   │   │   │   ├── str.c
│   │   │   │   ├── stretch.c
│   │   │   │   ├── strips_i.c
│   │   │   │   ├── strips_p.c
│   │   │   │   ├── stroke.c
│   │   │   │   ├── textout.c
│   │   │   │   └── w32blt.c
│   │   │   └── dirs
│   │   ├── wd/
│   │   │   ├── mini/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── lcd.asm
│   │   │   │   │   ├── sources
│   │   │   │   │   └── wdhard.asm
│   │   │   │   ├── cmdcnst.h
│   │   │   │   ├── makefile
│   │   │   │   ├── modeset.c
│   │   │   │   ├── pvgaequ.h
│   │   │   │   ├── sources
│   │   │   │   ├── wddata.c
│   │   │   │   ├── wdvga.c
│   │   │   │   ├── wdvga.h
│   │   │   │   └── wdvga.rc
│   │   │   └── dirs
│   │   ├── weitek/
│   │   │   ├── disp/
│   │   │   │   ├── bitblt.c
│   │   │   │   ├── blt.c
│   │   │   │   ├── brush.c
│   │   │   │   ├── color.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── enable.c
│   │   │   │   ├── fastfill.c
│   │   │   │   ├── fillpath.c
│   │   │   │   ├── heap.c
│   │   │   │   ├── hw.h
│   │   │   │   ├── lines.c
│   │   │   │   ├── lines.h
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── multi.c
│   │   │   │   ├── paint.c
│   │   │   │   ├── palette.c
│   │   │   │   ├── pointer.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── sources
│   │   │   │   ├── str.c
│   │   │   │   ├── stretch.c
│   │   │   │   ├── strips.c
│   │   │   │   ├── textout.c
│   │   │   │   └── thunk.c
│   │   │   ├── mini/
│   │   │   │   ├── bt485.c
│   │   │   │   ├── bt485.h
│   │   │   │   ├── clock.c
│   │   │   │   ├── clock.h
│   │   │   │   ├── dac.h
│   │   │   │   ├── ibm525.c
│   │   │   │   ├── ibm525.h
│   │   │   │   ├── makefile
│   │   │   │   ├── p9.c
│   │   │   │   ├── p9.h
│   │   │   │   ├── p9.rc
│   │   │   │   ├── p9000.c
│   │   │   │   ├── p9000.h
│   │   │   │   ├── p9100.c
│   │   │   │   ├── p9100.h
│   │   │   │   ├── p91bt485.c
│   │   │   │   ├── p91bt489.c
│   │   │   │   ├── p91clock.c
│   │   │   │   ├── p91dac.h
│   │   │   │   ├── p91regs.h
│   │   │   │   ├── p91supp.c
│   │   │   │   ├── p9errlog.mc
│   │   │   │   ├── p9gbl.c
│   │   │   │   ├── p9gbl.h
│   │   │   │   ├── pci.c
│   │   │   │   ├── pci.h
│   │   │   │   ├── sources
│   │   │   │   ├── vga.c
│   │   │   │   ├── vga.h
│   │   │   │   ├── viper.c
│   │   │   │   ├── viper.h
│   │   │   │   ├── weitek.inf
│   │   │   │   ├── wtkp90vl.c
│   │   │   │   ├── wtkp91vl.c
│   │   │   │   └── wtkp9xvl.h
│   │   │   └── dirs
│   │   └── dirs
│   └── dirs
├── watchdog/
│   ├── doc/
│   │   └── watchdog.doc
│   ├── dwd.c
│   ├── gdisup.c
│   ├── makefile
│   ├── object.c
│   ├── sources
│   ├── watchdog.c
│   ├── watchdog.rc
│   ├── watchdog.src
│   └── wd.h
├── wdm/
│   ├── audio/
│   │   ├── backpln/
│   │   │   ├── portcls/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── aligned.h
│   │   │   │   │   ├── kso.h
│   │   │   │   │   ├── ksshellp.h
│   │   │   │   │   ├── perf.h
│   │   │   │   │   └── portclsp.h
│   │   │   │   ├── main/
│   │   │   │   │   ├── callback.cpp
│   │   │   │   │   ├── dma.cpp
│   │   │   │   │   ├── event.cpp
│   │   │   │   │   ├── irpstrm.cpp
│   │   │   │   │   ├── kso.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── minihelp.cpp
│   │   │   │   │   ├── perf.cpp
│   │   │   │   │   ├── portcls.cpp
│   │   │   │   │   ├── portcls.def
│   │   │   │   │   ├── portcls.rc
│   │   │   │   │   ├── porthelp.cpp
│   │   │   │   │   ├── porttbl.cpp
│   │   │   │   │   ├── power.cpp
│   │   │   │   │   ├── private.h
│   │   │   │   │   ├── property.cpp
│   │   │   │   │   ├── registry.cpp
│   │   │   │   │   ├── resource.cpp
│   │   │   │   │   ├── service.cpp
│   │   │   │   │   ├── shmisc.cpp
│   │   │   │   │   ├── shreq.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spec.doc
│   │   │   │   │   ├── sync.cpp
│   │   │   │   │   └── waveclk.cpp
│   │   │   │   ├── miniport/
│   │   │   │   │   ├── dmusuart/
│   │   │   │   │   │   ├── dmusuart.htm
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.ddk
│   │   │   │   │   │   ├── miniport.cpp
│   │   │   │   │   │   ├── mpu.cpp
│   │   │   │   │   │   ├── private.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── sources.ddk
│   │   │   │   │   ├── fmsynth/
│   │   │   │   │   │   ├── fmsynth.htm
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.ddk
│   │   │   │   │   │   ├── miniport.cpp
│   │   │   │   │   │   ├── miniport.h
│   │   │   │   │   │   ├── patch.h
│   │   │   │   │   │   ├── private.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── sources.ddk
│   │   │   │   │   ├── uart/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.ddk
│   │   │   │   │   │   ├── miniport.cpp
│   │   │   │   │   │   ├── mpu.cpp
│   │   │   │   │   │   ├── private.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sources.ddk
│   │   │   │   │   │   └── uart.htm
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── makefile
│   │   │   │   ├── portclsd/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── portclsd.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── ports/
│   │   │   │   │   ├── audport/
│   │   │   │   │   │   ├── audport.cpp
│   │   │   │   │   │   ├── audport.def
│   │   │   │   │   │   ├── audport.inf
│   │   │   │   │   │   ├── audport.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dmus/
│   │   │   │   │   │   ├── allocatr.cpp
│   │   │   │   │   │   ├── allocatr.h
│   │   │   │   │   │   ├── basicmxf.cpp
│   │   │   │   │   │   ├── basicmxf.h
│   │   │   │   │   │   ├── captsink.cpp
│   │   │   │   │   │   ├── captsink.h
│   │   │   │   │   │   ├── feedin.cpp
│   │   │   │   │   │   ├── feedin.h
│   │   │   │   │   │   ├── feedout.cpp
│   │   │   │   │   │   ├── feedout.h
│   │   │   │   │   │   ├── filter.cpp
│   │   │   │   │   │   ├── issues.txt
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mxf.h
│   │   │   │   │   │   ├── packer.cpp
│   │   │   │   │   │   ├── packer.h
│   │   │   │   │   │   ├── parse.h
│   │   │   │   │   │   ├── pin.cpp
│   │   │   │   │   │   ├── port.cpp
│   │   │   │   │   │   ├── private.h
│   │   │   │   │   │   ├── sequencr.cpp
│   │   │   │   │   │   ├── sequencr.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── splitter.cpp
│   │   │   │   │   │   ├── splitter.h
│   │   │   │   │   │   ├── unpacker.cpp
│   │   │   │   │   │   └── unpacker.h
│   │   │   │   │   ├── midi/
│   │   │   │   │   │   ├── filter.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── pin.cpp
│   │   │   │   │   │   ├── port.cpp
│   │   │   │   │   │   ├── private.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── topology/
│   │   │   │   │   │   ├── filter.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── pin.cpp
│   │   │   │   │   │   ├── port.cpp
│   │   │   │   │   │   ├── private.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wavecyc/
│   │   │   │   │   │   ├── clock.cpp
│   │   │   │   │   │   ├── drmhelp.c
│   │   │   │   │   │   ├── filter.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── pin.cpp
│   │   │   │   │   │   ├── port.cpp
│   │   │   │   │   │   ├── private.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wavepci/
│   │   │   │   │   │   ├── clock.cpp
│   │   │   │   │   │   ├── drmhelp.c
│   │   │   │   │   │   ├── filter.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── pin.cpp
│   │   │   │   │   │   ├── port.cpp
│   │   │   │   │   │   ├── private.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── makefile
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── stdunk/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── sources.ddk
│   │   │   │   ├── stdunk.cpp
│   │   │   │   └── stdunk.htm
│   │   │   ├── dirs
│   │   │   ├── makefile
│   │   │   └── readme.txt
│   │   ├── drivers/
│   │   │   ├── avcaudio/
│   │   │   │   ├── 1394bus.c
│   │   │   │   ├── 61883.c
│   │   │   │   ├── 61883cmd.h
│   │   │   │   ├── am824.c
│   │   │   │   ├── audio.c
│   │   │   │   ├── audio.h
│   │   │   │   ├── avc.c
│   │   │   │   ├── avcaudid.h
│   │   │   │   ├── avcaudio.dsp
│   │   │   │   ├── avcaudio.rc
│   │   │   │   ├── avccmd.h
│   │   │   │   ├── busproto.h
│   │   │   │   ├── ccm.c
│   │   │   │   ├── ccm.h
│   │   │   │   ├── common.h
│   │   │   │   ├── dbglog.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── device.c
│   │   │   │   ├── device.h
│   │   │   │   ├── drivrent.c
│   │   │   │   ├── filter.c
│   │   │   │   ├── grouping.c
│   │   │   │   ├── hwevent.c
│   │   │   │   ├── hwevent.h
│   │   │   │   ├── intrsect.c
│   │   │   │   ├── makefile
│   │   │   │   ├── nameguid.h
│   │   │   │   ├── parsedsc.c
│   │   │   │   ├── pin.c
│   │   │   │   ├── property.c
│   │   │   │   ├── property.h
│   │   │   │   ├── registry.c
│   │   │   │   ├── sources
│   │   │   │   ├── timer.c
│   │   │   │   └── topology.c
│   │   │   ├── usbaudio.2/
│   │   │   │   ├── capture.c
│   │   │   │   ├── common.h
│   │   │   │   ├── dbglog.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── descript.c
│   │   │   │   ├── descript.h
│   │   │   │   ├── device.c
│   │   │   │   ├── filter.c
│   │   │   │   ├── hardware.c
│   │   │   │   ├── intrsect.c
│   │   │   │   ├── makefile
│   │   │   │   ├── midiin.c
│   │   │   │   ├── midiout.c
│   │   │   │   ├── nameguid.h
│   │   │   │   ├── parsedsc.c
│   │   │   │   ├── perf.c
│   │   │   │   ├── perf.h
│   │   │   │   ├── pin.c
│   │   │   │   ├── property.c
│   │   │   │   ├── property.h
│   │   │   │   ├── proto.h
│   │   │   │   ├── sources
│   │   │   │   ├── topology.c
│   │   │   │   ├── typei.c
│   │   │   │   ├── typeii.c
│   │   │   │   ├── usbaudio.c
│   │   │   │   ├── usbaudio.dsp
│   │   │   │   ├── usbaudio.h
│   │   │   │   ├── usbaudio.mk
│   │   │   │   └── usbaudio.rc
│   │   │   ├── dirs
│   │   │   ├── makefile
│   │   │   └── ntaudio.inf
│   │   ├── drm/
│   │   │   ├── drmlist/
│   │   │   │   ├── drmlist.txt
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── krm/
│   │   │   │   ├── cryptk/
│   │   │   │   │   ├── bv4.cpp
│   │   │   │   │   ├── cbc64ws4.cpp
│   │   │   │   │   ├── crptkpch.cpp
│   │   │   │   │   ├── crptkpch.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── drmk/
│   │   │   │   │   ├── audclass.cpp
│   │   │   │   │   ├── device.cpp
│   │   │   │   │   ├── drmfilter.cpp
│   │   │   │   │   ├── drmk.def
│   │   │   │   │   ├── drmk.rc
│   │   │   │   │   ├── initguid.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── private.h
│   │   │   │   │   └── sources
│   │   │   │   ├── drmkaud/
│   │   │   │   │   ├── device.cpp
│   │   │   │   │   ├── drmkaud.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── private.h
│   │   │   │   │   └── sources
│   │   │   │   ├── drmkmain/
│   │   │   │   │   ├── audiodescrambler.cpp
│   │   │   │   │   ├── audiodescrambler.h
│   │   │   │   │   ├── authstubs.cpp
│   │   │   │   │   ├── drmkpch.h
│   │   │   │   │   ├── encraption.h
│   │   │   │   │   ├── handlemgr.cpp
│   │   │   │   │   ├── handlemgr.h
│   │   │   │   │   ├── iohelp.c
│   │   │   │   │   ├── iohelp.h
│   │   │   │   │   ├── kglobs.cpp
│   │   │   │   │   ├── kglobs.h
│   │   │   │   │   ├── klist.cpp
│   │   │   │   │   ├── klist.h
│   │   │   │   │   ├── krmstubs.cpp
│   │   │   │   │   ├── krmstubs.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mynew.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── streammgr.cpp
│   │   │   │   │   ├── streammgr.h
│   │   │   │   │   ├── vroot.cpp
│   │   │   │   │   └── vroot.h
│   │   │   │   ├── inc/
│   │   │   │   │   ├── bv4.h
│   │   │   │   │   ├── cbckey.h
│   │   │   │   │   ├── cryptohelpers.h
│   │   │   │   │   ├── drmerrs.h
│   │   │   │   │   ├── krmcommstructs.h
│   │   │   │   │   ├── pkcrypto.h
│   │   │   │   │   ├── punknown.h
│   │   │   │   │   └── sbuffer.h
│   │   │   │   ├── lib/
│   │   │   │   │   ├── amd64/
│   │   │   │   │   │   └── pkcryptk.lib
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── pkcryptk.lib
│   │   │   │   │   └── ia64/
│   │   │   │   │       └── pkcryptk.lib
│   │   │   │   ├── ukshared/
│   │   │   │   │   ├── cryptohelpers.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sbuffer.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ukspch.cpp
│   │   │   │   │   └── ukspch.h
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── filters/
│   │   │   ├── gfx/
│   │   │   │   ├── common.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── device.cpp
│   │   │   │   ├── device.h
│   │   │   │   ├── filter.cpp
│   │   │   │   ├── filter.h
│   │   │   │   ├── gfx.rc
│   │   │   │   ├── intersec.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── msgfx.h
│   │   │   │   ├── msgfx.inf
│   │   │   │   ├── msgfxhw.inf
│   │   │   │   ├── process.cpp
│   │   │   │   └── sources
│   │   │   ├── kmixer/
│   │   │   │   ├── clock.c
│   │   │   │   ├── common.h
│   │   │   │   ├── cruntime.inc
│   │   │   │   ├── dbg.c
│   │   │   │   ├── depend.mk
│   │   │   │   ├── device.c
│   │   │   │   ├── dxcrt.c
│   │   │   │   ├── filt3d.c
│   │   │   │   ├── filter.c
│   │   │   │   ├── fir.h
│   │   │   │   ├── flocal.c
│   │   │   │   ├── flocal.h
│   │   │   │   ├── flocal.inl
│   │   │   │   ├── fpconv.c
│   │   │   │   ├── fpconv.h
│   │   │   │   ├── fyl2x.asm
│   │   │   │   ├── iir3d.c
│   │   │   │   ├── kmixer.def
│   │   │   │   ├── kmixer.inf
│   │   │   │   ├── kmixer.mk
│   │   │   │   ├── kmixer.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── mix.c
│   │   │   │   ├── mix.m4
│   │   │   │   ├── mixmacro.m4
│   │   │   │   ├── mmx.c
│   │   │   │   ├── modeflag.h
│   │   │   │   ├── modeflag.inc
│   │   │   │   ├── modeflag.m4
│   │   │   │   ├── perf.c
│   │   │   │   ├── perf.h
│   │   │   │   ├── pins.c
│   │   │   │   ├── pow2.asm
│   │   │   │   ├── private.h
│   │   │   │   ├── rfcvec.c
│   │   │   │   ├── rfcvec.h
│   │   │   │   ├── rfcvec.inl
│   │   │   │   ├── rfiir.c
│   │   │   │   ├── rfiir.h
│   │   │   │   ├── rfiir.inl
│   │   │   │   ├── rsiir.c
│   │   │   │   ├── rsiir.h
│   │   │   │   ├── rsiir.inl
│   │   │   │   ├── scenario.c
│   │   │   │   ├── slocal.c
│   │   │   │   ├── slocal.h
│   │   │   │   ├── slocal.inl
│   │   │   │   ├── sources
│   │   │   │   ├── src.c
│   │   │   │   ├── topology.c
│   │   │   │   ├── topology.h
│   │   │   │   └── vmaxhead.h
│   │   │   ├── sample/
│   │   │   │   ├── common.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── device.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pins.c
│   │   │   │   ├── private.h
│   │   │   │   ├── sample.c
│   │   │   │   ├── sample.def
│   │   │   │   ├── sample.mk
│   │   │   │   ├── sample.rc
│   │   │   │   └── sources
│   │   │   ├── samples/
│   │   │   │   └── gfxswap/
│   │   │   │       ├── driver/
│   │   │   │       │   ├── common.h
│   │   │   │       │   ├── debug.h
│   │   │   │       │   ├── device.cpp
│   │   │   │       │   ├── filter.cpp
│   │   │   │       │   ├── filter.h
│   │   │   │       │   ├── gfx.rc
│   │   │   │       │   ├── gfxswap.inf
│   │   │   │       │   ├── makefile
│   │   │   │       │   ├── process.cpp
│   │   │   │       │   └── sources
│   │   │   │       ├── gfxprop/
│   │   │   │       │   ├── gfxprop.cpp
│   │   │   │       │   ├── gfxprop.dsp
│   │   │   │       │   ├── gfxprop.dsw
│   │   │   │       │   ├── gfxprop.idl
│   │   │   │       │   ├── gfxprop.rc
│   │   │   │       │   ├── gfxproperty.cpp
│   │   │   │       │   ├── gfxproperty.h
│   │   │   │       │   ├── gfxproperty.rgs
│   │   │   │       │   ├── gfxproppages.cpp
│   │   │   │       │   ├── gfxproppages.h
│   │   │   │       │   ├── gfxproppages.rgs
│   │   │   │       │   ├── gfxswap.def
│   │   │   │       │   ├── makefile
│   │   │   │       │   ├── resource.h
│   │   │   │       │   ├── sources
│   │   │   │       │   ├── stdafx.cpp
│   │   │   │       │   └── stdafx.h
│   │   │   │       └── inc/
│   │   │   │           └── msgfx.h
│   │   │   ├── splitter/
│   │   │   │   ├── device.c
│   │   │   │   ├── filter.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pins.c
│   │   │   │   ├── private.h
│   │   │   │   ├── sources
│   │   │   │   └── splitter.rc
│   │   │   ├── swmidi/
│   │   │   │   ├── clist.cpp
│   │   │   │   ├── clist.h
│   │   │   │   ├── common.h
│   │   │   │   ├── control.cpp
│   │   │   │   ├── device.cpp
│   │   │   │   ├── dls.h
│   │   │   │   ├── filter.cpp
│   │   │   │   ├── gm.dls
│   │   │   │   ├── gm8.dls
│   │   │   │   ├── gmreadme.txt
│   │   │   │   ├── instr.cpp
│   │   │   │   ├── loadicol.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── maketab.cpp
│   │   │   │   ├── midi.cpp
│   │   │   │   ├── mix.cpp
│   │   │   │   ├── mmx.cpp
│   │   │   │   ├── muldiv32.h
│   │   │   │   ├── pch.c
│   │   │   │   ├── pins.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── swmidi.h
│   │   │   │   ├── swmidi.rc
│   │   │   │   ├── synth.h
│   │   │   │   ├── topology.cpp
│   │   │   │   └── voice.cpp
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── inc/
│   │   │   ├── audio.h
│   │   │   ├── devsym.h
│   │   │   ├── inc.mk
│   │   │   ├── makefile
│   │   │   ├── midi.h
│   │   │   ├── wdmaud.h
│   │   │   └── wdmvxd.h
│   │   ├── legacy/
│   │   │   ├── pcmvxd/
│   │   │   │   ├── depend.mk
│   │   │   │   ├── generic.asm
│   │   │   │   ├── makefile
│   │   │   │   ├── pcmvxd.c
│   │   │   │   └── pcmvxd.mk
│   │   │   ├── wdmaud.drv/
│   │   │   │   ├── auxd.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── drvproc.c
│   │   │   │   ├── makefile
│   │   │   │   ├── midiin.c
│   │   │   │   ├── midiout.c
│   │   │   │   ├── mixer.c
│   │   │   │   ├── mixer.h
│   │   │   │   ├── sources
│   │   │   │   ├── wavein.c
│   │   │   │   ├── waveout.c
│   │   │   │   ├── wdmaud.c
│   │   │   │   ├── wdmaud.mk
│   │   │   │   ├── wdmaud.rc
│   │   │   │   ├── wdmaud.rcv
│   │   │   │   ├── wdmaud32.c
│   │   │   │   ├── wdmaud32.def
│   │   │   │   └── wdmdrv.h
│   │   │   ├── wdmaud.sys/
│   │   │   │   ├── debug.c
│   │   │   │   ├── device.c
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── kmxltop.c
│   │   │   │   ├── kmxluser.c
│   │   │   │   ├── kmxluser.h
│   │   │   │   ├── kmxlutil.c
│   │   │   │   ├── makefile
│   │   │   │   ├── midi.c
│   │   │   │   ├── mixer.c
│   │   │   │   ├── mixer.h
│   │   │   │   ├── persist.c
│   │   │   │   ├── robust.c
│   │   │   │   ├── robust.h
│   │   │   │   ├── sources
│   │   │   │   ├── sysaudio.c
│   │   │   │   ├── wave.c
│   │   │   │   ├── wdmaud.def
│   │   │   │   ├── wdmaud.mk
│   │   │   │   ├── wdmaud.rc
│   │   │   │   └── wdmsys.h
│   │   │   ├── wvmapper/
│   │   │   │   ├── messages/
│   │   │   │   │   └── usa/
│   │   │   │   │       ├── wvmapper.rc
│   │   │   │   │       └── wvmapper.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── wvinit.asm
│   │   │   │   ├── wvmapper.c
│   │   │   │   ├── wvmapper.def
│   │   │   │   ├── wvmapper.h
│   │   │   │   └── wvmapper.inf
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── sysaudio/
│   │   │   ├── alloc.cpp
│   │   │   ├── alloc.h
│   │   │   ├── ci.cpp
│   │   │   ├── ci.h
│   │   │   ├── cinstanc.cpp
│   │   │   ├── cinstanc.h
│   │   │   ├── clist.cpp
│   │   │   ├── clist.h
│   │   │   ├── clock.cpp
│   │   │   ├── clock.h
│   │   │   ├── cn.cpp
│   │   │   ├── cn.h
│   │   │   ├── cni.cpp
│   │   │   ├── cni.h
│   │   │   ├── cobj.h
│   │   │   ├── common.h
│   │   │   ├── debug.h
│   │   │   ├── depend.mk
│   │   │   ├── device.cpp
│   │   │   ├── device.h
│   │   │   ├── dn.cpp
│   │   │   ├── dn.h
│   │   │   ├── filter.cpp
│   │   │   ├── filter.h
│   │   │   ├── fn.cpp
│   │   │   ├── fn.h
│   │   │   ├── fni.cpp
│   │   │   ├── fni.h
│   │   │   ├── gn.cpp
│   │   │   ├── gn.h
│   │   │   ├── gni.cpp
│   │   │   ├── gni.h
│   │   │   ├── gpi.cpp
│   │   │   ├── gpi.h
│   │   │   ├── lfn.cpp
│   │   │   ├── lfn.h
│   │   │   ├── makefile
│   │   │   ├── notes
│   │   │   ├── notify.cpp
│   │   │   ├── notify.h
│   │   │   ├── pch.c
│   │   │   ├── pi.cpp
│   │   │   ├── pi.h
│   │   │   ├── pins.cpp
│   │   │   ├── pins.h
│   │   │   ├── pn.cpp
│   │   │   ├── pn.h
│   │   │   ├── pni.cpp
│   │   │   ├── pni.h
│   │   │   ├── property.cpp
│   │   │   ├── property.h
│   │   │   ├── registry.cpp
│   │   │   ├── registry.h
│   │   │   ├── shi.cpp
│   │   │   ├── shi.h
│   │   │   ├── si.cpp
│   │   │   ├── si.h
│   │   │   ├── sn.cpp
│   │   │   ├── sn.h
│   │   │   ├── sni.cpp
│   │   │   ├── sni.h
│   │   │   ├── sources
│   │   │   ├── sysaudio.mk
│   │   │   ├── sysaudio.rc
│   │   │   ├── tc.cpp
│   │   │   ├── tc.h
│   │   │   ├── tn.cpp
│   │   │   ├── tn.h
│   │   │   ├── topology.cpp
│   │   │   ├── topology.h
│   │   │   ├── tp.cpp
│   │   │   ├── tp.h
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── virtual.cpp
│   │   │   ├── virtual.h
│   │   │   ├── vnd.cpp
│   │   │   ├── vnd.h
│   │   │   ├── vsd.cpp
│   │   │   ├── vsd.h
│   │   │   ├── vsl.cpp
│   │   │   └── vsl.h
│   │   ├── timebomb/
│   │   │   └── timebomb.c
│   │   ├── audio.mk
│   │   ├── dirs
│   │   ├── dirs.ddk
│   │   └── makefile
│   ├── bda/
│   │   ├── bdasup/
│   │   │   ├── bdasup.def
│   │   │   ├── bdasup.dsp
│   │   │   ├── bdasup.rc
│   │   │   ├── bdasupi.h
│   │   │   ├── bdatopgy.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── objdesc.cpp
│   │   │   └── sources
│   │   ├── ipsink/
│   │   │   ├── inc/
│   │   │   │   ├── forward.h
│   │   │   │   ├── ipsink.h
│   │   │   │   └── link.h
│   │   │   ├── ndis/
│   │   │   │   ├── adapter.c
│   │   │   │   ├── adapter.h
│   │   │   │   ├── device.c
│   │   │   │   ├── device.h
│   │   │   │   ├── frame.c
│   │   │   │   ├── frame.h
│   │   │   │   ├── main.c
│   │   │   │   ├── main.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mem.c
│   │   │   │   ├── mem.h
│   │   │   │   ├── ndisapi.c
│   │   │   │   ├── ndisapi.h
│   │   │   │   ├── ndisip.inf
│   │   │   │   ├── ndisip.rc
│   │   │   │   ├── ndisip2k.inf
│   │   │   │   └── sources
│   │   │   ├── stream/
│   │   │   │   ├── bdastream.h
│   │   │   │   ├── filter.c
│   │   │   │   ├── filter.h
│   │   │   │   ├── ipmedia.h
│   │   │   │   ├── link.c
│   │   │   │   ├── main.c
│   │   │   │   ├── main.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mymedia.h
│   │   │   │   ├── sources
│   │   │   │   ├── streamip.c
│   │   │   │   ├── streamip.h
│   │   │   │   ├── streamip.inf
│   │   │   │   └── streamip.rc
│   │   │   └── dirs
│   │   ├── mpe/
│   │   │   ├── filter.c
│   │   │   ├── filter.h
│   │   │   ├── main.c
│   │   │   ├── main.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mpe.c
│   │   │   ├── mpe.h
│   │   │   ├── mpe.inf
│   │   │   ├── mpe.rc
│   │   │   ├── mpemedia.h
│   │   │   ├── mpestream.h
│   │   │   ├── recv.c
│   │   │   ├── recv.h
│   │   │   └── sources
│   │   ├── samples/
│   │   │   ├── bdacapture/
│   │   │   │   └── readme.txt
│   │   │   ├── bdatuner/
│   │   │   │   └── readme.txt
│   │   │   ├── casamp/
│   │   │   │   ├── driver/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── bdadebug.h
│   │   │   │   │   │   ├── bdamedia.h
│   │   │   │   │   │   ├── bdatypes.h
│   │   │   │   │   │   └── wdmdebug.h
│   │   │   │   │   ├── bdaguid.c
│   │   │   │   │   ├── casamp.h
│   │   │   │   │   ├── casamp.rc
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── device.cpp
│   │   │   │   │   ├── filter.cpp
│   │   │   │   │   ├── inpin.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── objdesc.cpp
│   │   │   │   │   ├── outpin.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── plugin/
│   │   │   │   │   ├── caplugin.def
│   │   │   │   │   ├── caplugin.rc
│   │   │   │   │   ├── capolicy.cpp
│   │   │   │   │   ├── capolicy.h
│   │   │   │   │   ├── catoll.cpp
│   │   │   │   │   ├── catoll.h
│   │   │   │   │   ├── dllentryhack.cpp
│   │   │   │   │   ├── ecmmap.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mstvca.idl
│   │   │   │   │   ├── pch.h
│   │   │   │   │   ├── pod.idl
│   │   │   │   │   ├── podprotocol.cpp
│   │   │   │   │   ├── podprotocol.h
│   │   │   │   │   ├── podprotocol.rc
│   │   │   │   │   ├── podprotocol.rgs
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── casamp.inf
│   │   │   │   ├── dirs
│   │   │   │   ├── myca.doc
│   │   │   │   └── sources.inc
│   │   │   ├── mauitune/
│   │   │   │   ├── antenna.cpp
│   │   │   │   ├── ari.cpp
│   │   │   │   ├── bdadebug.h
│   │   │   │   ├── bdaguid.c
│   │   │   │   ├── bdatune.htm
│   │   │   │   ├── common.h
│   │   │   │   ├── devcaps.cpp
│   │   │   │   ├── device.cpp
│   │   │   │   ├── filter.cpp
│   │   │   │   ├── filtprop.cpp
│   │   │   │   ├── gpio.cpp
│   │   │   │   ├── gpio.h
│   │   │   │   ├── i2script.cpp
│   │   │   │   ├── i2script.h
│   │   │   │   ├── ksvsb.h
│   │   │   │   ├── makefile
│   │   │   │   ├── medguid.h
│   │   │   │   ├── mpoc.cpp
│   │   │   │   ├── mpoc.h
│   │   │   │   ├── objdesc.cpp
│   │   │   │   ├── philtune.h
│   │   │   │   ├── philtune.inf
│   │   │   │   ├── philtune.rc
│   │   │   │   ├── sources
│   │   │   │   ├── sources.ddk
│   │   │   │   ├── sources.wddk
│   │   │   │   ├── trnsport.cpp
│   │   │   │   ├── tuneprop.cpp
│   │   │   │   ├── tuner.cpp
│   │   │   │   ├── tuner.h
│   │   │   │   ├── tunerdef.h
│   │   │   │   ├── util.cpp
│   │   │   │   ├── util.h
│   │   │   │   ├── vsb.h
│   │   │   │   ├── vsb1.cpp
│   │   │   │   ├── vsb1.h
│   │   │   │   ├── vsb2.cpp
│   │   │   │   ├── vsb2.h
│   │   │   │   ├── vsbbase.cpp
│   │   │   │   ├── vsbbase.h
│   │   │   │   ├── vsbdef.h
│   │   │   │   ├── vsbprop.cpp
│   │   │   │   ├── wdmcommon.h
│   │   │   │   ├── wdmdebug.h
│   │   │   │   └── wdmdrv.h
│   │   │   └── dirs
│   │   ├── slip/
│   │   │   ├── filter.c
│   │   │   ├── filter.h
│   │   │   ├── main.c
│   │   │   ├── main.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mpegcrc.c
│   │   │   ├── mpegcrc.h
│   │   │   ├── recv.c
│   │   │   ├── recv.h
│   │   │   ├── slip.c
│   │   │   ├── slip.h
│   │   │   ├── slip.inf
│   │   │   ├── slip.rc
│   │   │   ├── slipmedia.h
│   │   │   ├── slipstream.h
│   │   │   └── sources
│   │   └── dirs
│   ├── capture/
│   │   ├── codec/
│   │   │   ├── msyuv/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── drvproc.c
│   │   │   │   ├── makefile
│   │   │   │   ├── msyuv.c
│   │   │   │   ├── msyuv.def
│   │   │   │   ├── msyuv.h
│   │   │   │   ├── msyuv.rc
│   │   │   │   ├── rgb8lut.h
│   │   │   │   ├── sources
│   │   │   │   ├── vcstruct.h
│   │   │   │   ├── vcuser.h
│   │   │   │   └── xlate.c
│   │   │   ├── tsbyuv/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── drvproc.c
│   │   │   │   ├── makefile
│   │   │   │   ├── msyuv.c
│   │   │   │   ├── msyuv.h
│   │   │   │   ├── sources
│   │   │   │   ├── tsbyuv.def
│   │   │   │   ├── tsbyuv.rc
│   │   │   │   ├── vcstruct.h
│   │   │   │   ├── vcuser.h
│   │   │   │   └── xlate.c
│   │   │   └── dirs
│   │   ├── inf/
│   │   │   ├── atitunep.inf
│   │   │   ├── atitvsnd.inf
│   │   │   ├── atixbar.inf
│   │   │   ├── bt829.inf
│   │   │   ├── bt848.inf
│   │   │   ├── dxati.inf
│   │   │   └── testcap.inf
│   │   ├── mini/
│   │   │   ├── 1394dcam/
│   │   │   │   ├── callback.c
│   │   │   │   ├── capprop.c
│   │   │   │   ├── capprop.h
│   │   │   │   ├── ctrlpkt.c
│   │   │   │   ├── datapkt.c
│   │   │   │   ├── dbg.c
│   │   │   │   ├── dbg.h
│   │   │   │   ├── dcamdef.h
│   │   │   │   ├── dcampkt.c
│   │   │   │   ├── dcampkt.h
│   │   │   │   ├── device.c
│   │   │   │   ├── makefile
│   │   │   │   ├── propdata.h
│   │   │   │   ├── sonydcam.c
│   │   │   │   ├── sonydcam.h
│   │   │   │   ├── sonydcam.htm
│   │   │   │   ├── sonydcam.inf
│   │   │   │   ├── sonydcam.rc
│   │   │   │   ├── sources
│   │   │   │   └── strmdata.h
│   │   │   ├── atiwdm/
│   │   │   │   ├── atishare/
│   │   │   │   │   ├── atibios.h
│   │   │   │   │   ├── aticonfg.cpp
│   │   │   │   │   ├── aticonfg.h
│   │   │   │   │   ├── atidigad.h
│   │   │   │   │   ├── atigpio.h
│   │   │   │   │   ├── atiguids.h
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── i2clog.cpp
│   │   │   │   │   ├── i2clog.h
│   │   │   │   │   ├── i2script.cpp
│   │   │   │   │   ├── i2script.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mmconfig.cpp
│   │   │   │   │   ├── mmconfig.h
│   │   │   │   │   ├── pinmedia.cpp
│   │   │   │   │   ├── pinmedia.h
│   │   │   │   │   ├── readme.htm
│   │   │   │   │   ├── register.h
│   │   │   │   │   ├── registry.cpp
│   │   │   │   │   ├── registry.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tda9850.h
│   │   │   │   │   ├── tda9851.h
│   │   │   │   │   ├── wdmdebug.h
│   │   │   │   │   └── wdmdrv.h
│   │   │   │   ├── bt-829/
│   │   │   │   │   ├── atibt/
│   │   │   │   │   │   ├── atibt.rc
│   │   │   │   │   │   ├── capmain.cpp
│   │   │   │   │   │   ├── capmain.h
│   │   │   │   │   │   ├── dcdrvals.h
│   │   │   │   │   │   ├── debugdef.h
│   │   │   │   │   │   ├── decoder.cpp
│   │   │   │   │   │   ├── decoder.h
│   │   │   │   │   │   ├── decprop.h
│   │   │   │   │   │   ├── defaults.h
│   │   │   │   │   │   ├── device.cpp
│   │   │   │   │   │   ├── device.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mytypes.h
│   │   │   │   │   │   ├── regbase.cpp
│   │   │   │   │   │   ├── regbase.h
│   │   │   │   │   │   ├── register.cpp
│   │   │   │   │   │   ├── register.h
│   │   │   │   │   │   ├── retcode.h
│   │   │   │   │   │   ├── scaler.cpp
│   │   │   │   │   │   ├── scaler.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── strminfo.cpp
│   │   │   │   │   │   ├── strminfo.h
│   │   │   │   │   │   ├── strmprop.h
│   │   │   │   │   │   ├── viddefs.h
│   │   │   │   │   │   ├── xbar.cpp
│   │   │   │   │   │   └── xbar.h
│   │   │   │   │   ├── capdebug.h
│   │   │   │   │   ├── capstrm.cpp
│   │   │   │   │   ├── capstrm.h
│   │   │   │   │   ├── capvbi.cpp
│   │   │   │   │   ├── capvbi.h
│   │   │   │   │   ├── capvideo.cpp
│   │   │   │   │   ├── capvideo.h
│   │   │   │   │   ├── decdev.cpp
│   │   │   │   │   ├── decdev.h
│   │   │   │   │   ├── decvport.cpp
│   │   │   │   │   ├── decvport.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── drventry.cpp
│   │   │   │   │   ├── drventry.h
│   │   │   │   │   ├── mediums.cpp
│   │   │   │   │   ├── mediums.h
│   │   │   │   │   ├── ourcrt.cpp
│   │   │   │   │   ├── vidstrm.cpp
│   │   │   │   │   ├── vidstrm.h
│   │   │   │   │   ├── vpstrm.cpp
│   │   │   │   │   ├── vpstrm.h
│   │   │   │   │   ├── wdmvdec.cpp
│   │   │   │   │   └── wdmvdec.h
│   │   │   │   ├── crossbar/
│   │   │   │   │   ├── atixbar/
│   │   │   │   │   │   ├── atixbar.cpp
│   │   │   │   │   │   ├── atixbar.h
│   │   │   │   │   │   ├── atixbar.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── wdmxbar.cpp
│   │   │   │   │   │   ├── wdmxbar.h
│   │   │   │   │   │   └── xbarprop.cpp
│   │   │   │   │   └── dirs
│   │   │   │   ├── inf/
│   │   │   │   │   └── atividin.inf
│   │   │   │   ├── tuners/
│   │   │   │   │   ├── 1236/
│   │   │   │   │   │   ├── atitunep.cpp
│   │   │   │   │   │   ├── atitunep.h
│   │   │   │   │   │   ├── atitunep.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── readme.htm
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── tuneprop.cpp
│   │   │   │   │   │   ├── tunerhdw.cpp
│   │   │   │   │   │   ├── tunerhdw.h
│   │   │   │   │   │   ├── wdmtuner.cpp
│   │   │   │   │   │   └── wdmtuner.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── readme.htm
│   │   │   │   ├── tvaudio/
│   │   │   │   │   ├── atitvsnd/
│   │   │   │   │   │   ├── atitvsnd.cpp
│   │   │   │   │   │   ├── atitvsnd.h
│   │   │   │   │   │   ├── atitvsnd.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── readme.htm
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── tsndhdw.cpp
│   │   │   │   │   │   ├── tsndprop.cpp
│   │   │   │   │   │   ├── wdmtvsnd.cpp
│   │   │   │   │   │   └── wdmtvsnd.h
│   │   │   │   │   └── dirs
│   │   │   │   ├── atiwdm.htm
│   │   │   │   └── dirs
│   │   │   ├── avcstrm/
│   │   │   │   ├── winme/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── winxp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── avcdefs.h
│   │   │   │   ├── avcutil.c
│   │   │   │   ├── dirs
│   │   │   │   ├── filter.c
│   │   │   │   ├── filter.h
│   │   │   │   ├── filter.rc
│   │   │   │   ├── pnp.c
│   │   │   │   ├── power.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── stream.c
│   │   │   │   └── util.c
│   │   │   ├── bt848/
│   │   │   │   ├── audio.h
│   │   │   │   ├── bt848.rc
│   │   │   │   ├── bt848api.cpp
│   │   │   │   ├── bt848api.h
│   │   │   │   ├── bti2c.h
│   │   │   │   ├── capdebug.h
│   │   │   │   ├── capmain.c
│   │   │   │   ├── capmain.h
│   │   │   │   ├── capprop.c
│   │   │   │   ├── capprop.h
│   │   │   │   ├── capstrm.h
│   │   │   │   ├── capvideo.c
│   │   │   │   ├── chanifac.h
│   │   │   │   ├── colfrmat.h
│   │   │   │   ├── colspace.cpp
│   │   │   │   ├── colspace.h
│   │   │   │   ├── command.cpp
│   │   │   │   ├── command.h
│   │   │   │   ├── compreg.cpp
│   │   │   │   ├── compreg.h
│   │   │   │   ├── constr.h
│   │   │   │   ├── dcdrvals.h
│   │   │   │   ├── declare.h
│   │   │   │   ├── decoder.cpp
│   │   │   │   ├── decoder.h
│   │   │   │   ├── defaults.h
│   │   │   │   ├── device.cpp
│   │   │   │   ├── device.h
│   │   │   │   ├── distr.cpp
│   │   │   │   ├── field.h
│   │   │   │   ├── fourcc.h
│   │   │   │   ├── gpio.cpp
│   │   │   │   ├── gpio.h
│   │   │   │   ├── gpiotype.h
│   │   │   │   ├── i2c.cpp
│   │   │   │   ├── i2cerr.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mediums.h
│   │   │   │   ├── mytypes.h
│   │   │   │   ├── ourcrt.cpp
│   │   │   │   ├── physaddr.h
│   │   │   │   ├── pisces.cpp
│   │   │   │   ├── pisces.h
│   │   │   │   ├── preg.h
│   │   │   │   ├── pscolspc.cpp
│   │   │   │   ├── pscolspc.h
│   │   │   │   ├── pspagebl.h
│   │   │   │   ├── queue.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── regbase.h
│   │   │   │   ├── regfield.cpp
│   │   │   │   ├── regfield.h
│   │   │   │   ├── register.cpp
│   │   │   │   ├── register.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── retcode.h
│   │   │   │   ├── rgb16fmt.h
│   │   │   │   ├── rgb24fmt.h
│   │   │   │   ├── risceng.cpp
│   │   │   │   ├── risceng.h
│   │   │   │   ├── riscmem.cpp
│   │   │   │   ├── riscprog.cpp
│   │   │   │   ├── riscprog.h
│   │   │   │   ├── s_constr.h
│   │   │   │   ├── s_declar.h
│   │   │   │   ├── scaler.cpp
│   │   │   │   ├── scaler.h
│   │   │   │   ├── sources
│   │   │   │   ├── tuner.cpp
│   │   │   │   ├── tuner.h
│   │   │   │   ├── vbifmt.h
│   │   │   │   ├── vidch.cpp
│   │   │   │   ├── vidch.h
│   │   │   │   ├── vidchifc.h
│   │   │   │   ├── viddefs.h
│   │   │   │   ├── xbar.h
│   │   │   │   └── yuvfmt.h
│   │   │   ├── inc/
│   │   │   │   ├── winme/
│   │   │   │   │   └── 61883.h
│   │   │   │   └── timebomb.c
│   │   │   ├── msdv/
│   │   │   │   ├── dbg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── msdv.rc
│   │   │   │   ├── msdvavc.c
│   │   │   │   ├── msdvavc.h
│   │   │   │   ├── msdvdef.h
│   │   │   │   ├── msdvfmt.h
│   │   │   │   ├── msdvguts.c
│   │   │   │   ├── msdvguts.h
│   │   │   │   ├── msdvlowr.c
│   │   │   │   ├── msdvuppr.c
│   │   │   │   ├── msdvutil.c
│   │   │   │   ├── msdvutil.h
│   │   │   │   ├── sources
│   │   │   │   └── strmdata.h
│   │   │   ├── mstape/
│   │   │   │   ├── winme/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── winxp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dbg.h
│   │   │   │   ├── dirs
│   │   │   │   ├── mstape.rc
│   │   │   │   ├── mstpavc.c
│   │   │   │   ├── mstpavc.h
│   │   │   │   ├── mstpdef.h
│   │   │   │   ├── mstpfmt.h
│   │   │   │   ├── mstpguts.c
│   │   │   │   ├── mstpguts.h
│   │   │   │   ├── mstpuppr.c
│   │   │   │   ├── mstputil.c
│   │   │   │   ├── mstputil.h
│   │   │   │   ├── sources.inc
│   │   │   │   └── strmdata.h
│   │   │   ├── tecra750/
│   │   │   │   ├── bert.c
│   │   │   │   ├── bert.h
│   │   │   │   ├── capdebug.h
│   │   │   │   ├── capirq.c
│   │   │   │   ├── capmain.c
│   │   │   │   ├── capmain.h
│   │   │   │   ├── capprop.c
│   │   │   │   ├── capprop.h
│   │   │   │   ├── capstrm.h
│   │   │   │   ├── capvideo.c
│   │   │   │   ├── image.c
│   │   │   │   ├── image.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mediums.h
│   │   │   │   ├── sources
│   │   │   │   └── tsbvcap.rc
│   │   │   ├── testcap/
│   │   │   │   ├── capdebug.h
│   │   │   │   ├── capirq.c
│   │   │   │   ├── capmain.c
│   │   │   │   ├── capmain.h
│   │   │   │   ├── capprop.c
│   │   │   │   ├── capprop.h
│   │   │   │   ├── capstrm.h
│   │   │   │   ├── capvbi.c
│   │   │   │   ├── capvideo.c
│   │   │   │   ├── capxfer.c
│   │   │   │   ├── capxfer.h
│   │   │   │   ├── ddraw.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mediums.h
│   │   │   │   ├── sources
│   │   │   │   ├── testcap.htm
│   │   │   │   ├── testcap.inf
│   │   │   │   ├── testcap.rc
│   │   │   │   ├── vbidata.c
│   │   │   │   ├── vbidata.h
│   │   │   │   ├── vbixfer.c
│   │   │   │   └── vbixfer.h
│   │   │   ├── usbcamd/
│   │   │   │   ├── philips/
│   │   │   │   │   ├── pca645vc/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mcamdrv.c
│   │   │   │   │   │   ├── mcamdrv.h
│   │   │   │   │   │   ├── mcodec.c
│   │   │   │   │   │   ├── mcodec.h
│   │   │   │   │   │   ├── mdecoder.c
│   │   │   │   │   │   ├── mdecoder.h
│   │   │   │   │   │   ├── mprpdef.c
│   │   │   │   │   │   ├── mprpdef.h
│   │   │   │   │   │   ├── mprpftn.h
│   │   │   │   │   │   ├── mprpobj.c
│   │   │   │   │   │   ├── mprpobj.h
│   │   │   │   │   │   ├── mprpobjx.h
│   │   │   │   │   │   ├── mssidef.h
│   │   │   │   │   │   ├── mstreams.h
│   │   │   │   │   │   ├── musbvcm.rc
│   │   │   │   │   │   ├── mwarn.h
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── vfwext/
│   │   │   │   │   │   ├── debug.h
│   │   │   │   │   │   ├── enre.cpp
│   │   │   │   │   │   ├── enre.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── philcam1.def
│   │   │   │   │   │   ├── phvcmext.cpp
│   │   │   │   │   │   ├── phvcmext.h
│   │   │   │   │   │   ├── phvcmext.rc
│   │   │   │   │   │   ├── prpcom.cpp
│   │   │   │   │   │   ├── prpcom.h
│   │   │   │   │   │   ├── prpctrl.cpp
│   │   │   │   │   │   ├── prpctrl.h
│   │   │   │   │   │   ├── prppage1.cpp
│   │   │   │   │   │   ├── prppage1.h
│   │   │   │   │   │   ├── prppage2.cpp
│   │   │   │   │   │   ├── prppage2.h
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── usbcamd/
│   │   │   │   │   ├── usbcamd1/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── usbcamd.def
│   │   │   │   │   │   └── usbcamd.rc
│   │   │   │   │   ├── usbcamd2/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── usbcamd2.def
│   │   │   │   │   │   └── usbcamd2.rc
│   │   │   │   │   ├── cppub.cmd
│   │   │   │   │   ├── cpsmoke.cmd
│   │   │   │   │   ├── dbglog.c
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── intbulk.c
│   │   │   │   │   ├── iso.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── reset.c
│   │   │   │   │   ├── stream.c
│   │   │   │   │   ├── usbcamd.c
│   │   │   │   │   ├── usbcamd.dsp
│   │   │   │   │   ├── usbcamd.h
│   │   │   │   │   ├── usbcamd.htm
│   │   │   │   │   └── warn.h
│   │   │   │   └── dirs
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── dirs
│   │   ├── makefile
│   │   └── readme.txt
│   ├── devbay/
│   │   ├── dbclass/
│   │   │   ├── 1394f.c
│   │   │   ├── dbclass.c
│   │   │   ├── dbclass.def
│   │   │   ├── dbclass.h
│   │   │   ├── dbclass.rc
│   │   │   ├── dbfilter.c
│   │   │   ├── dbg.c
│   │   │   ├── dbpower.c
│   │   │   ├── devicef.c
│   │   │   ├── makefile
│   │   │   ├── service.c
│   │   │   ├── sources
│   │   │   └── usbhubf.c
│   │   ├── dbfilter/
│   │   │   ├── dbf.h
│   │   │   ├── dbfilter.c
│   │   │   ├── dbfilter.rc
│   │   │   ├── dbg.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dbport/
│   │   │   ├── dbcacpi/
│   │   │   │   ├── acpi.c
│   │   │   │   ├── core.c
│   │   │   │   ├── dbcacpi.c
│   │   │   │   ├── dbcacpi.h
│   │   │   │   ├── dbcacpi.rc
│   │   │   │   ├── dbg.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dbcusb/
│   │   │   │   ├── core.c
│   │   │   │   ├── dbcusb.c
│   │   │   │   ├── dbcusb.h
│   │   │   │   ├── dbcusb.rc
│   │   │   │   ├── dbg.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── usb.c
│   │   │   └── dirs
│   │   ├── inc/
│   │   │   └── dbfilter.h
│   │   └── dirs
│   ├── dvd/
│   │   ├── class/
│   │   │   ├── millen/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── nt/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── codcls.def
│   │   │   ├── codcls.h
│   │   │   ├── codcls.mk
│   │   │   ├── codcls.rc
│   │   │   ├── codguts.c
│   │   │   ├── codinit.c
│   │   │   ├── depend.mk
│   │   │   ├── dirs
│   │   │   ├── lowerapi.c
│   │   │   ├── makefile.inc
│   │   │   ├── messages.h
│   │   │   ├── sources.inc
│   │   │   ├── stream2.doc
│   │   │   ├── todo.txt
│   │   │   └── upperapi.c
│   │   ├── dxapi/
│   │   │   ├── depend.mk
│   │   │   ├── dsdriver.inc
│   │   │   ├── dxapi.def
│   │   │   ├── dxapi.mk
│   │   │   ├── dxmapper.h
│   │   │   ├── makefile
│   │   │   ├── vxd.asm
│   │   │   └── wdm.c
│   │   ├── inc/
│   │   │   ├── ddvptype.h
│   │   │   ├── mpeg2ids.h
│   │   │   ├── mpeg2typ.h
│   │   │   ├── mpegguid.h
│   │   │   ├── mpegprop.h
│   │   │   ├── uuids.h
│   │   │   └── vptype.h
│   │   ├── inf/
│   │   │   └── decod.inf
│   │   ├── lib/
│   │   │   └── stream.lib
│   │   ├── mini/
│   │   │   ├── divicore/
│   │   │   │   └── dirs
│   │   │   ├── dvdts/
│   │   │   │   ├── bin/
│   │   │   │   │   ├── checked/
│   │   │   │   │   │   └── dvdtdcod.lib
│   │   │   │   │   └── free/
│   │   │   │   │       └── dvdtdcod.lib
│   │   │   │   ├── driver/
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── devque.c
│   │   │   │   │   ├── dvd.rc
│   │   │   │   │   ├── dvdcmd.c
│   │   │   │   │   ├── dvdcmd.h
│   │   │   │   │   ├── dvdinit.c
│   │   │   │   │   ├── dvdinit.h
│   │   │   │   │   ├── dvdirq.c
│   │   │   │   │   ├── dvdtdcod.h
│   │   │   │   │   ├── dvdts.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── que.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── strmid.h
│   │   │   │   ├── lib/
│   │   │   │   │   ├── cadec.c
│   │   │   │   │   ├── cadec.h
│   │   │   │   │   ├── ccap.c
│   │   │   │   │   ├── ccpgd.c
│   │   │   │   │   ├── ccpgd.h
│   │   │   │   │   ├── ccpp.c
│   │   │   │   │   ├── ccpp.h
│   │   │   │   │   ├── cdack.c
│   │   │   │   │   ├── cdack.h
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── cvdec.c
│   │   │   │   │   ├── cvdec.h
│   │   │   │   │   ├── cvpro.c
│   │   │   │   │   ├── cvpro.h
│   │   │   │   │   ├── decoder.c
│   │   │   │   │   ├── decoder.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.slm
│   │   │   │   │   ├── regs.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── zrnpch6.h
│   │   │   │   └── dirs
│   │   │   ├── dxr2/
│   │   │   │   ├── bindrop/
│   │   │   │   │   └── avshell.dll
│   │   │   │   ├── 52xhlp.cpp
│   │   │   │   ├── _getfile.bat
│   │   │   │   ├── adapter.c
│   │   │   │   ├── adapter.h
│   │   │   │   ├── anlgprop.c
│   │   │   │   ├── anlgstrm.c
│   │   │   │   ├── anlgstrm.h
│   │   │   │   ├── audiodac.h
│   │   │   │   ├── audstrm.c
│   │   │   │   ├── audstrm.h
│   │   │   │   ├── avint.h
│   │   │   │   ├── avksprop.h
│   │   │   │   ├── avport.h
│   │   │   │   ├── avwinwdm.h
│   │   │   │   ├── avwinwdm.lib
│   │   │   │   ├── bio_dram.h
│   │   │   │   ├── bmaster.h
│   │   │   │   ├── boardio.h
│   │   │   │   ├── ccaption.c
│   │   │   │   ├── ccaption.h
│   │   │   │   ├── cl6100.c
│   │   │   │   ├── cl6100.h
│   │   │   │   ├── comwdm.h
│   │   │   │   ├── copyprot.c
│   │   │   │   ├── copyprot.h
│   │   │   │   ├── drvreg.cpp
│   │   │   │   ├── drvreg.h
│   │   │   │   ├── dvd1_ux.h
│   │   │   │   ├── dvd_pa2_.h
│   │   │   │   ├── en_adac.c
│   │   │   │   ├── en_bio.c
│   │   │   │   ├── en_bma.c
│   │   │   │   ├── en_fpga.c
│   │   │   │   ├── en_hw.c
│   │   │   │   ├── en_hw.h
│   │   │   │   ├── encore.aps
│   │   │   │   ├── encore.bat
│   │   │   │   ├── encore.dsp
│   │   │   │   ├── encore.dsw
│   │   │   │   ├── encore.mak
│   │   │   │   ├── encore.ncb
│   │   │   │   ├── encore.opt
│   │   │   │   ├── encore.plg
│   │   │   │   ├── encore.rc
│   │   │   │   ├── fpga.h
│   │   │   │   ├── headers.h
│   │   │   │   ├── hli.c
│   │   │   │   ├── hli.h
│   │   │   │   ├── hwif.h
│   │   │   │   ├── makefile
│   │   │   │   ├── micgen.exe
│   │   │   │   ├── misc.h
│   │   │   │   ├── monovxd.c
│   │   │   │   ├── monovxd.h
│   │   │   │   ├── mpinit.c
│   │   │   │   ├── mssccprj.scc
│   │   │   │   ├── mvstub.h
│   │   │   │   ├── mvstub.obj
│   │   │   │   ├── registry.c
│   │   │   │   ├── registry.h
│   │   │   │   ├── release.doc
│   │   │   │   ├── sbpstrm.c
│   │   │   │   ├── sbpstrm.h
│   │   │   │   ├── services.h
│   │   │   │   ├── sources
│   │   │   │   ├── streamin.c
│   │   │   │   ├── streamin.h
│   │   │   │   ├── strminfo.h
│   │   │   │   ├── tc6807af.c
│   │   │   │   ├── tc6807af.h
│   │   │   │   ├── vidstrm.c
│   │   │   │   ├── vidstrm.h
│   │   │   │   ├── vpestrm.c
│   │   │   │   ├── vpestrm.h
│   │   │   │   ├── vtoolsc.h
│   │   │   │   ├── xtoa.c
│   │   │   │   ├── zivaguid.h
│   │   │   │   ├── zivawdm.c
│   │   │   │   └── zivawdm.h
│   │   │   ├── jbs/
│   │   │   │   ├── board.c
│   │   │   │   ├── board.h
│   │   │   │   ├── bt856.c
│   │   │   │   ├── bt856.h
│   │   │   │   ├── bt866.c
│   │   │   │   ├── codedma.c
│   │   │   │   ├── codedma.h
│   │   │   │   ├── common.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── dmpeg.c
│   │   │   │   ├── dmpeg.h
│   │   │   │   ├── error.c
│   │   │   │   ├── error.h
│   │   │   │   ├── i20reg.h
│   │   │   │   ├── i2c.c
│   │   │   │   ├── i2c.h
│   │   │   │   ├── irq.c
│   │   │   │   ├── irq.h
│   │   │   │   ├── makefile
│   │   │   │   ├── memio.c
│   │   │   │   ├── memio.h
│   │   │   │   ├── mpaudio.c
│   │   │   │   ├── mpaudio.h
│   │   │   │   ├── mpinit.c
│   │   │   │   ├── mpinit.h
│   │   │   │   ├── mpovrlay.c
│   │   │   │   ├── mpovrlay.h
│   │   │   │   ├── mpst.h
│   │   │   │   ├── mpvideo.c
│   │   │   │   ├── mpvideo.h
│   │   │   │   ├── pnp.c
│   │   │   │   ├── pnp.h
│   │   │   │   ├── sgs.mk
│   │   │   │   ├── staudio.c
│   │   │   │   ├── staudio.h
│   │   │   │   ├── stdefs.h
│   │   │   │   ├── sti3520a.c
│   │   │   │   ├── sti3520a.h
│   │   │   │   ├── zac3.c
│   │   │   │   └── zac3.h
│   │   │   ├── sgs/
│   │   │   │   ├── cpq3520a/
│   │   │   │   │   ├── retail/
│   │   │   │   │   │   └── makefile
│   │   │   │   │   ├── board.c
│   │   │   │   │   ├── board.h
│   │   │   │   │   ├── bt856.h
│   │   │   │   │   ├── bt866.c
│   │   │   │   │   ├── codcls.rc
│   │   │   │   │   ├── codedma.c
│   │   │   │   │   ├── codedma.h
│   │   │   │   │   ├── copyprot.c
│   │   │   │   │   ├── copyprot.h
│   │   │   │   │   ├── cpq.inf
│   │   │   │   │   ├── ddvptype.h
│   │   │   │   │   ├── depend.mk
│   │   │   │   │   ├── hwcodec.c
│   │   │   │   │   ├── hwcodec.h
│   │   │   │   │   ├── i20reg.h
│   │   │   │   │   ├── i2c.c
│   │   │   │   │   ├── i2c.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── memio.c
│   │   │   │   │   ├── memio.h
│   │   │   │   │   ├── mpaudio.c
│   │   │   │   │   ├── mpaudio.h
│   │   │   │   │   ├── mpinit.c
│   │   │   │   │   ├── mpinit.h
│   │   │   │   │   ├── mpst.h
│   │   │   │   │   ├── mpvideo.c
│   │   │   │   │   ├── mpvideo.h
│   │   │   │   │   ├── ptsfifo.c
│   │   │   │   │   ├── ptsfifo.h
│   │   │   │   │   ├── readme.cpq
│   │   │   │   │   ├── sgs.mk
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdefs.h
│   │   │   │   │   ├── sti3520a.c
│   │   │   │   │   ├── sti3520a.h
│   │   │   │   │   ├── subpic.c
│   │   │   │   │   ├── subpic.h
│   │   │   │   │   ├── subpic2.h
│   │   │   │   │   ├── trace.c
│   │   │   │   │   ├── trace.h
│   │   │   │   │   ├── zac3.c
│   │   │   │   │   └── zac3.h
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── sgsorig/
│   │   │   │   ├── aal.c
│   │   │   │   ├── aal.h
│   │   │   │   ├── board.c
│   │   │   │   ├── board.h
│   │   │   │   ├── common.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── demux.h
│   │   │   │   ├── display.h
│   │   │   │   ├── eeprom.c
│   │   │   │   ├── eeprom.h
│   │   │   │   ├── error.h
│   │   │   │   ├── filestr.h
│   │   │   │   ├── fntypes.h
│   │   │   │   ├── i2c.c
│   │   │   │   ├── i2c.h
│   │   │   │   ├── icd2051.c
│   │   │   │   ├── icd2051.h
│   │   │   │   ├── mpaudio.c
│   │   │   │   ├── mpaudio.h
│   │   │   │   ├── mpinit.c
│   │   │   │   ├── mpinit.h
│   │   │   │   ├── mpovrlay.h
│   │   │   │   ├── mpst.c
│   │   │   │   ├── mpst.h
│   │   │   │   ├── mpvideo.c
│   │   │   │   ├── mpvideo.h
│   │   │   │   ├── pci9060.c
│   │   │   │   ├── pci9060.h
│   │   │   │   ├── staudio.c
│   │   │   │   ├── staudio.h
│   │   │   │   ├── stctrl.c
│   │   │   │   ├── stctrl.h
│   │   │   │   ├── stdefs.h
│   │   │   │   ├── stdisp.c
│   │   │   │   ├── stfifo.c
│   │   │   │   ├── stfifo.h
│   │   │   │   ├── sthead.c
│   │   │   │   ├── sti3520.h
│   │   │   │   ├── sti3520a.h
│   │   │   │   ├── stinit.c
│   │   │   │   ├── stisr.c
│   │   │   │   ├── stllapi.h
│   │   │   │   ├── stmisc.c
│   │   │   │   ├── stpipe.c
│   │   │   │   ├── stv0116.c
│   │   │   │   ├── stv0116.h
│   │   │   │   ├── stvideo.c
│   │   │   │   └── stvideo.h
│   │   │   ├── tecra/
│   │   │   │   ├── adv.cpp
│   │   │   │   ├── adv.h
│   │   │   │   ├── brdprop.cpp
│   │   │   │   ├── cclasslb.cpp
│   │   │   │   ├── ccque.cpp
│   │   │   │   ├── ccque.h
│   │   │   │   ├── classlib.h
│   │   │   │   ├── classlibif.h
│   │   │   │   ├── clibbuff.cpp
│   │   │   │   ├── clibif.h
│   │   │   │   ├── cmboard.cpp
│   │   │   │   ├── cstate.cpp
│   │   │   │   ├── cstream.cpp
│   │   │   │   ├── ctime.cpp
│   │   │   │   ├── ctime.h
│   │   │   │   ├── ctransfer.cpp
│   │   │   │   ├── ctvctrl.cpp
│   │   │   │   ├── ctvctrl.h
│   │   │   │   ├── cxfer.cpp
│   │   │   │   ├── depend.inc
│   │   │   │   ├── dramcfg.h
│   │   │   │   ├── dvd.rc
│   │   │   │   ├── dvd1cmd.h
│   │   │   │   ├── dvdinit.cpp
│   │   │   │   ├── dvdinit.h
│   │   │   │   ├── dvdwdm.cpp
│   │   │   │   ├── dvdwdm.h
│   │   │   │   ├── erase.h
│   │   │   │   ├── hal.h
│   │   │   │   ├── halif.h
│   │   │   │   ├── hlight.cpp
│   │   │   │   ├── hlight.h
│   │   │   │   ├── hwdevex.h
│   │   │   │   ├── includes.h
│   │   │   │   ├── ioif.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mcode.cpp
│   │   │   │   ├── mem.cpp
│   │   │   │   ├── mem.h
│   │   │   │   ├── mixhal.cpp
│   │   │   │   ├── mixhal.h
│   │   │   │   ├── mpevent.cpp
│   │   │   │   ├── mpevent.h
│   │   │   │   ├── schdat.cpp
│   │   │   │   ├── schdat.h
│   │   │   │   ├── sources
│   │   │   │   ├── ssif.h
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── strmid.h
│   │   │   │   ├── timeout.h
│   │   │   │   ├── toollib.h
│   │   │   │   ├── tosdvd.inf
│   │   │   │   ├── userdata.cpp
│   │   │   │   ├── userdata.h
│   │   │   │   ├── wdmbuff.cpp
│   │   │   │   ├── wdmbuff.h
│   │   │   │   ├── wdmkserv.cpp
│   │   │   │   ├── wdmkserv.h
│   │   │   │   ├── wrapdef.h
│   │   │   │   ├── zivabrd.cpp
│   │   │   │   ├── zivabrd.h
│   │   │   │   ├── zivachip.cpp
│   │   │   │   └── zivachip.h
│   │   │   ├── toshiba/
│   │   │   │   ├── cadec.cpp
│   │   │   │   ├── cadec.h
│   │   │   │   ├── ccap.cpp
│   │   │   │   ├── ccpgd.cpp
│   │   │   │   ├── ccpgd.h
│   │   │   │   ├── ccpp.cpp
│   │   │   │   ├── ccpp.h
│   │   │   │   ├── cdack.cpp
│   │   │   │   ├── cdack.h
│   │   │   │   ├── common.h
│   │   │   │   ├── cvdec.cpp
│   │   │   │   ├── cvdec.h
│   │   │   │   ├── cvpro.cpp
│   │   │   │   ├── cvpro.h
│   │   │   │   ├── dack.cpp
│   │   │   │   ├── dack.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── decoder.cpp
│   │   │   │   ├── decoder.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── devque.cpp
│   │   │   │   ├── dvd.rc
│   │   │   │   ├── dvdado.cpp
│   │   │   │   ├── dvdado.h
│   │   │   │   ├── dvdcmd.cpp
│   │   │   │   ├── dvdcmd.h
│   │   │   │   ├── dvdcpgd.cpp
│   │   │   │   ├── dvdcpgd.h
│   │   │   │   ├── dvdcpp.cpp
│   │   │   │   ├── dvdcpp.h
│   │   │   │   ├── dvdinit.cpp
│   │   │   │   ├── dvdinit.h
│   │   │   │   ├── dvdirq.cpp
│   │   │   │   ├── dvdvpro.cpp
│   │   │   │   ├── dvdvpro.h
│   │   │   │   ├── makefile
│   │   │   │   ├── proto.h
│   │   │   │   ├── que.h
│   │   │   │   ├── regs.h
│   │   │   │   ├── sources
│   │   │   │   ├── strmid.h
│   │   │   │   ├── tosdvd.mk
│   │   │   │   ├── vdec.cpp
│   │   │   │   ├── vdec.h
│   │   │   │   └── zrnpch6.h
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── dirs
│   │   └── makefile
│   ├── input/
│   │   ├── client/
│   │   │   ├── hclient/
│   │   │   │   ├── ddksrc/
│   │   │   │   │   ├── buffers.c
│   │   │   │   │   ├── buffers.h
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── ecdisp.c
│   │   │   │   │   ├── ecdisp.h
│   │   │   │   │   ├── extcalls.c
│   │   │   │   │   ├── extcalls.h
│   │   │   │   │   ├── hclient.c
│   │   │   │   │   ├── hclient.h
│   │   │   │   │   ├── hclient.htm
│   │   │   │   │   ├── hclient.mk
│   │   │   │   │   ├── hclient.rc
│   │   │   │   │   ├── hid.h
│   │   │   │   │   ├── list.h
│   │   │   │   │   ├── logpnp.c
│   │   │   │   │   ├── logpnp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pnp.c
│   │   │   │   │   ├── report.c
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── strings.c
│   │   │   │   │   └── strings.h
│   │   │   │   ├── buffers.c
│   │   │   │   ├── buffers.h
│   │   │   │   ├── ecdisp.c
│   │   │   │   ├── ecdisp.h
│   │   │   │   ├── hclient.c
│   │   │   │   ├── hclient.h
│   │   │   │   ├── hclient.htm
│   │   │   │   ├── hclient.mk
│   │   │   │   ├── hclient.rc
│   │   │   │   ├── hid.h
│   │   │   │   ├── hidtest.h
│   │   │   │   ├── list.h
│   │   │   │   ├── logpnp.c
│   │   │   │   ├── logpnp.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pnp.c
│   │   │   │   ├── report.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── strings.c
│   │   │   │   └── strings.h
│   │   │   ├── hidserv/
│   │   │   │   ├── appcmd.c
│   │   │   │   ├── dbg.h
│   │   │   │   ├── hid.h
│   │   │   │   ├── hidserv.c
│   │   │   │   ├── hidserv.def
│   │   │   │   ├── hidserv.h
│   │   │   │   ├── hidserv.rc
│   │   │   │   ├── list.c
│   │   │   │   ├── list.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pnp.c
│   │   │   │   ├── report.c
│   │   │   │   └── sources
│   │   │   ├── hidtest/
│   │   │   │   ├── inc/
│   │   │   │   │   └── hidtest.h
│   │   │   │   ├── lib/
│   │   │   │   │   └── i386/
│   │   │   │   │       ├── ntlog.dll
│   │   │   │   │       └── ntlog.lib
│   │   │   │   ├── buffer.c
│   │   │   │   ├── buffer.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── handle.c
│   │   │   │   ├── handle.h
│   │   │   │   ├── hidtest.c
│   │   │   │   ├── hidtest.def
│   │   │   │   ├── hidtest.mk
│   │   │   │   ├── hidtest.rc
│   │   │   │   ├── list.h
│   │   │   │   ├── log.c
│   │   │   │   ├── log.h
│   │   │   │   ├── makefile
│   │   │   │   ├── ntlog.h
│   │   │   │   └── sources
│   │   │   ├── readhid/
│   │   │   │   ├── hid.h
│   │   │   │   ├── makefile
│   │   │   │   ├── readhid.c
│   │   │   │   ├── readhid.rc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── ddkhack/
│   │   │   ├── hclient.exe
│   │   │   └── setupapi.lib
│   │   ├── filter/
│   │   │   └── hidvalid/
│   │   │       ├── makefile
│   │   │       ├── pnp.c
│   │   │       ├── read.c
│   │   │       ├── sources
│   │   │       ├── validate.c
│   │   │       ├── validate.h
│   │   │       ├── validate.rc
│   │   │       └── write.c
│   │   ├── hid1394/
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── depend.mk
│   │   │   ├── hid.c
│   │   │   ├── hid1394.c
│   │   │   ├── hid1394.h
│   │   │   ├── hid1394.mk
│   │   │   ├── hid1394.rc
│   │   │   ├── i1394.c
│   │   │   ├── ioctl.c
│   │   │   ├── makefile
│   │   │   ├── pnp.c
│   │   │   ├── readme.txt
│   │   │   ├── sources
│   │   │   └── sysctrl.c
│   │   ├── hidclass/
│   │   │   ├── complete.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── depend.mk
│   │   │   ├── device.c
│   │   │   ├── dispatch.c
│   │   │   ├── driverex.c
│   │   │   ├── fdoext.c
│   │   │   ├── feature.c
│   │   │   ├── hid.ico
│   │   │   ├── hidclass.def
│   │   │   ├── hidclass.doc
│   │   │   ├── hidclass.mk
│   │   │   ├── hidclass.rc
│   │   │   ├── idle.c
│   │   │   ├── local.h
│   │   │   ├── makefile
│   │   │   ├── name.c
│   │   │   ├── pch.h
│   │   │   ├── physdesc.c
│   │   │   ├── pingpong.c
│   │   │   ├── polled.c
│   │   │   ├── power.c
│   │   │   ├── read.c
│   │   │   ├── remotewake.c
│   │   │   ├── schema.txt
│   │   │   ├── security.c
│   │   │   ├── services.c
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   └── write.c
│   │   ├── hiddll/
│   │   │   ├── depend.mk
│   │   │   ├── hid.def
│   │   │   ├── hid.rc
│   │   │   ├── hiddll.c
│   │   │   ├── hiddll.h
│   │   │   ├── hiddll.mk
│   │   │   ├── hidserv.c
│   │   │   ├── makefile
│   │   │   ├── nthid.rc
│   │   │   ├── query.c
│   │   │   ├── sources
│   │   │   └── trnslate.c
│   │   ├── hidir/
│   │   │   ├── dbg.c
│   │   │   ├── dbg.h
│   │   │   ├── hid.c
│   │   │   ├── hidir.c
│   │   │   ├── hidir.h
│   │   │   ├── hidir.rc
│   │   │   ├── ioctl.c
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── pnp.c
│   │   │   ├── power.c
│   │   │   ├── sources
│   │   │   └── sysctrl.c
│   │   ├── hidparse/
│   │   │   ├── test/
│   │   │   │   ├── descript.c
│   │   │   │   ├── hidparse.c
│   │   │   │   ├── hidparse.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── query.c
│   │   │   │   └── sources
│   │   │   ├── depend.mk
│   │   │   ├── descript.c
│   │   │   ├── hidparse.c
│   │   │   ├── hidparse.def
│   │   │   ├── hidparse.h
│   │   │   ├── hidparse.mk
│   │   │   ├── hidparse.rc
│   │   │   ├── makefile
│   │   │   ├── query.c
│   │   │   ├── sources
│   │   │   └── trnslate.c
│   │   ├── hidusb/
│   │   │   ├── depend.mk
│   │   │   ├── hid.c
│   │   │   ├── hidusb.c
│   │   │   ├── hidusb.h
│   │   │   ├── hidusb.ini
│   │   │   ├── hidusb.mk
│   │   │   ├── hidusb.rc
│   │   │   ├── ioctl.c
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── pnp.c
│   │   │   ├── sources
│   │   │   ├── sysctrl.c
│   │   │   └── usb.c
│   │   ├── inc/
│   │   │   ├── bluescrn.h
│   │   │   └── hidtoken.h
│   │   ├── legacy/
│   │   │   ├── gameenum/
│   │   │   │   ├── exe/
│   │   │   │   │   ├── game.h
│   │   │   │   │   ├── gameenum.rc
│   │   │   │   │   ├── gameexe.htm
│   │   │   │   │   ├── locate.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── select.c
│   │   │   │   │   └── sources
│   │   │   │   ├── sys/
│   │   │   │   │   ├── gameenum.c
│   │   │   │   │   ├── gameenum.h
│   │   │   │   │   ├── gameenum.rc
│   │   │   │   │   ├── gamesys.htm
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pnp.c
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── gameenum.htm
│   │   │   ├── hidgame/
│   │   │   │   ├── i386/
│   │   │   │   │   └── timing.c
│   │   │   │   ├── analog.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── hidgame.c
│   │   │   │   ├── hidgame.h
│   │   │   │   ├── hidgame.htm
│   │   │   │   ├── hidgame.rc
│   │   │   │   ├── hidgame.rtf
│   │   │   │   ├── hidjoy.c
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── makefile
│   │   │   │   ├── oemsetup.inf
│   │   │   │   ├── pnp.c
│   │   │   │   ├── poll.c
│   │   │   │   └── sources
│   │   │   ├── mshgame/
│   │   │   │   ├── controlitemcollection/
│   │   │   │   │   ├── actions.cpp
│   │   │   │   │   ├── actions.h
│   │   │   │   │   ├── controlitemcollection.cpp
│   │   │   │   │   ├── controlitemcollection.h
│   │   │   │   │   ├── controlitemcollection.mak
│   │   │   │   │   ├── controlitems.cpp
│   │   │   │   │   ├── controlitems.h
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── devicedescriptions.cpp
│   │   │   │   │   ├── dualmode.cpp
│   │   │   │   │   ├── dualmode.h
│   │   │   │   │   ├── dumpcommandblock.cpp
│   │   │   │   │   ├── dumpcommandblock.h
│   │   │   │   │   ├── joyinfoexcollection.cpp
│   │   │   │   │   ├── joyinfoexcollection.h
│   │   │   │   │   ├── keyboardxfer.cpp
│   │   │   │   │   ├── listasarray.cpp
│   │   │   │   │   ├── listasarray.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── scancodedefines.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdhdrs.h
│   │   │   │   ├── gckernel.sys/
│   │   │   │   │   ├── ctrl.c
│   │   │   │   │   ├── ctrl_ioctl.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── filter.cpp
│   │   │   │   │   ├── filter.h
│   │   │   │   │   ├── filterhooks.cpp
│   │   │   │   │   ├── filterhooks.h
│   │   │   │   │   ├── fltr.c
│   │   │   │   │   ├── fltr_pnp.cpp
│   │   │   │   │   ├── gckcritsec.h
│   │   │   │   │   ├── gckernel.aps
│   │   │   │   │   ├── gckernel.rc
│   │   │   │   │   ├── gckextrn.h
│   │   │   │   │   ├── gckshell.c
│   │   │   │   │   ├── gckshell.h
│   │   │   │   │   ├── internalpoll.c
│   │   │   │   │   ├── internalpoll.h
│   │   │   │   │   ├── irpqueue.cpp
│   │   │   │   │   ├── irpqueue.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── purecall.c
│   │   │   │   │   ├── remlock.c
│   │   │   │   │   ├── remlock.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── setdebuglevel.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── swvb_pnp.cpp
│   │   │   │   │   ├── swvbenum.cpp
│   │   │   │   │   ├── swvbenum.h
│   │   │   │   │   ├── swvkbd.cpp
│   │   │   │   │   ├── swvkbd.h
│   │   │   │   │   ├── swvmouse.cpp
│   │   │   │   │   ├── swvmouse.h
│   │   │   │   │   └── vmmid.h
│   │   │   │   ├── hidswvd.sys/
│   │   │   │   │   ├── hidswvd.c
│   │   │   │   │   ├── hidswvd.h
│   │   │   │   │   ├── hidswvd.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   ├── gckernel.h
│   │   │   │   │   ├── gckernel.inc
│   │   │   │   │   ├── ieevents.h
│   │   │   │   │   ├── msgamio.h
│   │   │   │   │   ├── profile.h
│   │   │   │   │   └── swforce.h
│   │   │   │   ├── msgame/
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── device.c
│   │   │   │   │   ├── device.h
│   │   │   │   │   ├── hotplug.c
│   │   │   │   │   ├── ioctl.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── msgame.c
│   │   │   │   │   ├── msgame.h
│   │   │   │   │   ├── msgame.rc
│   │   │   │   │   ├── pnp.c
│   │   │   │   │   ├── portio.c
│   │   │   │   │   ├── portio.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sw3dff.c
│   │   │   │   │   ├── sw3dpro.c
│   │   │   │   │   ├── sw3dpro2.c
│   │   │   │   │   ├── sw3dtilt.c
│   │   │   │   │   ├── swgampad.c
│   │   │   │   │   ├── swledzep.c
│   │   │   │   │   ├── timer.c
│   │   │   │   │   └── timer.h
│   │   │   │   ├── sw_effct/
│   │   │   │   │   ├── critsec.h
│   │   │   │   │   ├── dtrans.cpp
│   │   │   │   │   ├── dtrans.h
│   │   │   │   │   ├── dx_map.hpp
│   │   │   │   │   ├── ffd_swff.cpp
│   │   │   │   │   ├── ffd_swff.hpp
│   │   │   │   │   ├── ffdevice.cpp
│   │   │   │   │   ├── ffdevice.h
│   │   │   │   │   ├── ffeature.cpp
│   │   │   │   │   ├── ffeature.h
│   │   │   │   │   ├── hau_midi.cpp
│   │   │   │   │   ├── hau_midi.hpp
│   │   │   │   │   ├── joyregst.cpp
│   │   │   │   │   ├── joyregst.hpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── midi.hpp
│   │   │   │   │   ├── midi_obj.cpp
│   │   │   │   │   ├── midi_obj.hpp
│   │   │   │   │   ├── midi_out.cpp
│   │   │   │   │   ├── registry.cpp
│   │   │   │   │   ├── registry.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sw_cfact.cpp
│   │   │   │   │   ├── sw_cfact.hpp
│   │   │   │   │   ├── sw_cimpi.cpp
│   │   │   │   │   ├── sw_effct.def
│   │   │   │   │   ├── sw_error.hpp
│   │   │   │   │   ├── sw_globs.cpp
│   │   │   │   │   ├── sw_objec.cpp
│   │   │   │   │   ├── sw_objec.hpp
│   │   │   │   │   ├── swd_guid.cpp
│   │   │   │   │   ├── swd_guid.hpp
│   │   │   │   │   ├── swff_pro.rc
│   │   │   │   │   ├── swff_pro.rc2
│   │   │   │   │   ├── version.h
│   │   │   │   │   ├── vxdioctl.cpp
│   │   │   │   │   └── vxdioctl.hpp
│   │   │   │   ├── sw_wheel/
│   │   │   │   │   ├── critsec.h
│   │   │   │   │   ├── dpack.cpp
│   │   │   │   │   ├── dpack.h
│   │   │   │   │   ├── dtrans.cpp
│   │   │   │   │   ├── dtrans.h
│   │   │   │   │   ├── dx_map.hpp
│   │   │   │   │   ├── effect.cpp
│   │   │   │   │   ├── effect.h
│   │   │   │   │   ├── ffd_swff.cpp
│   │   │   │   │   ├── ffd_swff.hpp
│   │   │   │   │   ├── ffdevice.cpp
│   │   │   │   │   ├── ffdevice.h
│   │   │   │   │   ├── ffdevice.obj
│   │   │   │   │   ├── ffeature.cpp
│   │   │   │   │   ├── ffeature.h
│   │   │   │   │   ├── hau_midi.cpp
│   │   │   │   │   ├── hau_midi.hpp
│   │   │   │   │   ├── joyregst.cpp
│   │   │   │   │   ├── joyregst.hpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── midi.hpp
│   │   │   │   │   ├── midi_obj.cpp
│   │   │   │   │   ├── midi_obj.hpp
│   │   │   │   │   ├── midi_out.cpp
│   │   │   │   │   ├── registry.cpp
│   │   │   │   │   ├── registry.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sw_cfact.cpp
│   │   │   │   │   ├── sw_cfact.hpp
│   │   │   │   │   ├── sw_cimpi.cpp
│   │   │   │   │   ├── sw_error.hpp
│   │   │   │   │   ├── sw_globs.cpp
│   │   │   │   │   ├── sw_objec.cpp
│   │   │   │   │   ├── sw_objec.hpp
│   │   │   │   │   ├── sw_wheel.def
│   │   │   │   │   ├── swd_guid.cpp
│   │   │   │   │   ├── swd_guid.hpp
│   │   │   │   │   ├── sweffct2.def
│   │   │   │   │   ├── sweffct2.mak
│   │   │   │   │   ├── sweffct2.plg
│   │   │   │   │   ├── swff_dx.reg
│   │   │   │   │   ├── swff_pro.rc
│   │   │   │   │   ├── swff_pro.rc2
│   │   │   │   │   ├── version.h
│   │   │   │   │   ├── vxdioctl.cpp
│   │   │   │   │   └── vxdioctl.hpp
│   │   │   │   ├── swpdflt2.dll/
│   │   │   │   │   ├── idirectinputeffectdriver.cpp
│   │   │   │   │   ├── idirectinputeffectdriver.h
│   │   │   │   │   ├── idirectinputeffectdriverclassfactory.cpp
│   │   │   │   │   ├── idirectinputeffectdriverclassfactory.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── registry.cpp
│   │   │   │   │   ├── registry.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── swpdflt2.def
│   │   │   │   │   ├── swpdflt2.rc
│   │   │   │   │   └── usbwheeleffectdriverentrypoints.cpp
│   │   │   │   ├── swpidflt.dll/
│   │   │   │   │   ├── idirectinputeffectdriver.cpp
│   │   │   │   │   ├── idirectinputeffectdriver.h
│   │   │   │   │   ├── idirectinputeffectdriverclassfactory.cpp
│   │   │   │   │   ├── idirectinputeffectdriverclassfactory.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── registry.cpp
│   │   │   │   │   ├── registry.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── swpidflt.def
│   │   │   │   │   ├── swpidflt.rc
│   │   │   │   │   └── usbwheeleffectdriverentrypoints.cpp
│   │   │   │   ├── swusbflt.sys/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── swusbflt.rc
│   │   │   │   │   ├── swusbfltshell.c
│   │   │   │   │   └── swusbfltshell.h
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── opos/
│   │   │   ├── cpl/
│   │   │   │   ├── res/
│   │   │   │   │   ├── pos.cnt
│   │   │   │   │   ├── pos.hpj
│   │   │   │   │   ├── pos.ico
│   │   │   │   │   └── poshlp.rtf
│   │   │   │   ├── devices.c
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pos.c
│   │   │   │   ├── pos.def
│   │   │   │   ├── pos.h
│   │   │   │   ├── pos.rc
│   │   │   │   ├── poshlp.c
│   │   │   │   ├── poshlp.h
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── docs/
│   │   │   │   └── posusb.doc
│   │   │   ├── inc/
│   │   │   │   ├── opos.h
│   │   │   │   └── opos_hid.h
│   │   │   ├── oposctrl/
│   │   │   │   ├── bumpbar.cpp
│   │   │   │   ├── cashchgr.cpp
│   │   │   │   ├── cashdrwr.cpp
│   │   │   │   ├── coindisp.cpp
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── depend.mk
│   │   │   │   ├── depend.txt
│   │   │   │   ├── fiscprnt.cpp
│   │   │   │   ├── hardtotl.cpp
│   │   │   │   ├── iclsfact.cpp
│   │   │   │   ├── iunknown.cpp
│   │   │   │   ├── keybrd.cpp
│   │   │   │   ├── keylock.cpp
│   │   │   │   ├── linedisp.cpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── micr.cpp
│   │   │   │   ├── msr.cpp
│   │   │   │   ├── oposctrl.cpp
│   │   │   │   ├── oposctrl.def
│   │   │   │   ├── oposctrl.h
│   │   │   │   ├── oposctrl.mk
│   │   │   │   ├── oposctrl.rc
│   │   │   │   ├── pinpad.cpp
│   │   │   │   ├── printer.cpp
│   │   │   │   ├── remote.cpp
│   │   │   │   ├── scale.cpp
│   │   │   │   ├── scanner.cpp
│   │   │   │   ├── sigcap.cpp
│   │   │   │   ├── sources
│   │   │   │   └── tone.cpp
│   │   │   ├── oposserv/
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── depend.mk
│   │   │   │   ├── depend.txt
│   │   │   │   ├── iclsfact.cpp
│   │   │   │   ├── iunknown.cpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── oposserv.cpp
│   │   │   │   ├── oposserv.def
│   │   │   │   ├── oposserv.h
│   │   │   │   ├── oposserv.mk
│   │   │   │   ├── oposserv.rc
│   │   │   │   └── sources
│   │   │   ├── posusb/
│   │   │   │   ├── comport.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── dispatch.c
│   │   │   │   ├── emulser.c
│   │   │   │   ├── escpos.c
│   │   │   │   ├── escpos.h
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pnp.c
│   │   │   │   ├── posusb.def
│   │   │   │   ├── posusb.mk
│   │   │   │   ├── posusb.rc
│   │   │   │   ├── power.c
│   │   │   │   ├── ptofsale.inf
│   │   │   │   ├── read.c
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── usb.c
│   │   │   │   ├── util.c
│   │   │   │   └── write.c
│   │   │   ├── test/
│   │   │   │   ├── cutpaper/
│   │   │   │   │   ├── cutpaper.c
│   │   │   │   │   └── makefile
│   │   │   │   ├── hicomprn/
│   │   │   │   │   ├── hicomprn.c
│   │   │   │   │   └── makefile
│   │   │   │   ├── ioctl/
│   │   │   │   │   ├── testcomm/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── testcomm.c
│   │   │   │   │   ├── testioctl/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── testioctl.c
│   │   │   │   │   ├── testmask/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── testmask.c
│   │   │   │   │   ├── testmodem/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── testmodem.c
│   │   │   │   │   └── testprop/
│   │   │   │   │       ├── makefile
│   │   │   │   │       └── testprop.c
│   │   │   │   ├── testcshdrw/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── testcshdrw.c
│   │   │   │   ├── testmicr/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── testmicr.c
│   │   │   │   └── winprn1/
│   │   │   │       ├── makefile
│   │   │   │       └── winprn1.c
│   │   │   └── readme.txt
│   │   ├── samples/
│   │   │   ├── hidmini/
│   │   │   │   ├── depend.mk
│   │   │   │   ├── hid.c
│   │   │   │   ├── hidmini.c
│   │   │   │   ├── hidmini.doc
│   │   │   │   ├── hidmini.h
│   │   │   │   ├── hidmini.ini
│   │   │   │   ├── hidmini.mk
│   │   │   │   ├── hidmini.rc
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── makefile
│   │   │   │   └── pnp.c
│   │   │   ├── monitor/
│   │   │   │   ├── assert.c
│   │   │   │   ├── common.c
│   │   │   │   ├── hid.h
│   │   │   │   ├── makefile
│   │   │   │   ├── map.c
│   │   │   │   ├── map.h
│   │   │   │   ├── mapcf.c
│   │   │   │   ├── mappsx.c
│   │   │   │   ├── mem.c
│   │   │   │   ├── monitor.c
│   │   │   │   ├── monitor.h
│   │   │   │   ├── monitor.htm
│   │   │   │   ├── monitor.ico
│   │   │   │   ├── monitor.inf
│   │   │   │   ├── monitor.rc
│   │   │   │   ├── monsamp.def
│   │   │   │   ├── pnp.c
│   │   │   │   ├── readme.htm
│   │   │   │   └── sources
│   │   │   ├── vxdclnt/
│   │   │   │   ├── makefile
│   │   │   │   ├── read.c
│   │   │   │   ├── vxd.asm
│   │   │   │   ├── vxdclnt.c
│   │   │   │   ├── vxdclnt.doc
│   │   │   │   ├── vxdclnt.h
│   │   │   │   ├── vxdclnt.mk
│   │   │   │   └── write.c
│   │   │   └── makefile
│   │   ├── tabletpc/
│   │   │   ├── buttons/
│   │   │   │   ├── buttons.c
│   │   │   │   ├── buttons.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── oembutton.c
│   │   │   │   ├── oembutton.h
│   │   │   │   ├── oembutton.rc
│   │   │   │   ├── pch.h
│   │   │   │   ├── pnp.c
│   │   │   │   ├── sources
│   │   │   │   ├── trace.c
│   │   │   │   └── trace.h
│   │   │   ├── cpl/
│   │   │   │   ├── battinfo.c
│   │   │   │   ├── battinfo.h
│   │   │   │   ├── buttons.c
│   │   │   │   ├── buttons.h
│   │   │   │   ├── chgrinfo.c
│   │   │   │   ├── chgrinfo.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── display.c
│   │   │   │   ├── gesture.c
│   │   │   │   ├── lincal.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mutohpen.c
│   │   │   │   ├── mutohpen.h
│   │   │   │   ├── pch.h
│   │   │   │   ├── resid.h
│   │   │   │   ├── smbdev.c
│   │   │   │   ├── smbdev.h
│   │   │   │   ├── sources
│   │   │   │   ├── tabletpc.c
│   │   │   │   ├── tabletpc.def
│   │   │   │   ├── tabletpc.h
│   │   │   │   ├── tabletpc.ico
│   │   │   │   ├── tabletpc.rc
│   │   │   │   ├── tiltcal.c
│   │   │   │   ├── tmpinfo.c
│   │   │   │   ├── tmpinfo.h
│   │   │   │   └── tuning.c
│   │   │   ├── dt/
│   │   │   │   ├── andisp.upg
│   │   │   │   ├── andisply.hid
│   │   │   │   ├── batsys.upg
│   │   │   │   ├── button.upg
│   │   │   │   ├── buttons.h
│   │   │   │   ├── buttons.hid
│   │   │   │   ├── consume.upg
│   │   │   │   ├── delimit.hid
│   │   │   │   ├── desktop.upg
│   │   │   │   ├── digit.hid
│   │   │   │   ├── digit.upg
│   │   │   │   ├── display.hid
│   │   │   │   ├── dt.exe
│   │   │   │   ├── dt.ini
│   │   │   │   ├── gaming.upg
│   │   │   │   ├── joystk.hid
│   │   │   │   ├── kbd.upg
│   │   │   │   ├── keybrd.hid
│   │   │   │   ├── leds.upg
│   │   │   │   ├── mon_enum.upg
│   │   │   │   ├── monitor.hid
│   │   │   │   ├── monitor.upg
│   │   │   │   ├── mouse.hid
│   │   │   │   ├── mutoh.h
│   │   │   │   ├── mutoh.hid
│   │   │   │   ├── ordinal.upg
│   │   │   │   ├── pwr.hid
│   │   │   │   ├── pwrdev.upg
│   │   │   │   ├── readme.txt
│   │   │   │   ├── remote.hid
│   │   │   │   ├── sim.upg
│   │   │   │   ├── sports.upg
│   │   │   │   ├── tele.hid
│   │   │   │   ├── tele.upg
│   │   │   │   ├── tparse.dll
│   │   │   │   ├── tparse.lib
│   │   │   │   ├── unicode.upg
│   │   │   │   ├── vendor1.upg
│   │   │   │   ├── vesacmnd.upg
│   │   │   │   ├── vesavc.upg
│   │   │   │   └── vr.upg
│   │   │   ├── inc/
│   │   │   │   ├── smapi.h
│   │   │   │   ├── smblite.h
│   │   │   │   └── wintrace.h
│   │   │   ├── inf/
│   │   │   │   ├── pencal.reg
│   │   │   │   ├── smbali.inf
│   │   │   │   ├── smblite.inf
│   │   │   │   └── tabletpc.inf
│   │   │   ├── lib/
│   │   │   │   ├── i386/
│   │   │   │   │   ├── smhook.dll
│   │   │   │   │   ├── smhook.lib
│   │   │   │   │   └── wintrace.lib
│   │   │   │   └── ia64/
│   │   │   │       └── wintrace.lib
│   │   │   ├── mutohpen/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── hidpen.c
│   │   │   │   ├── hidpen.h
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── makefile
│   │   │   │   ├── oempen.c
│   │   │   │   ├── oempen.h
│   │   │   │   ├── oempen.rc
│   │   │   │   ├── pch.h
│   │   │   │   ├── pnp.c
│   │   │   │   ├── serial.c
│   │   │   │   ├── sources
│   │   │   │   ├── trace.c
│   │   │   │   └── trace.h
│   │   │   ├── smblite/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   ├── pnp.c
│   │   │   │   ├── smblite.c
│   │   │   │   ├── smblite.rc
│   │   │   │   ├── smblitep.h
│   │   │   │   ├── sources
│   │   │   │   ├── trace.c
│   │   │   │   └── trace.h
│   │   │   ├── tabsrv/
│   │   │   │   ├── buttons.cpp
│   │   │   │   ├── digidev.cpp
│   │   │   │   ├── gesture.cpp
│   │   │   │   ├── itellme.h
│   │   │   │   ├── makefil0
│   │   │   │   ├── makefile
│   │   │   │   ├── mouse.cpp
│   │   │   │   ├── normal.cur
│   │   │   │   ├── pch.h
│   │   │   │   ├── preshold.cur
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── supertip.cpp
│   │   │   │   ├── supertip.ico
│   │   │   │   ├── supertip_i.c
│   │   │   │   ├── supertip_obj.h
│   │   │   │   ├── tabdev.cpp
│   │   │   │   ├── tabsrv.cpp
│   │   │   │   ├── tabsrv.h
│   │   │   │   ├── tabsrv.rc
│   │   │   │   ├── tray.cpp
│   │   │   │   ├── tsrpc.cpp
│   │   │   │   └── tsrpc.idl
│   │   │   ├── tracer/
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   ├── resid.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── server.c
│   │   │   │   ├── sources
│   │   │   │   ├── tracer.c
│   │   │   │   ├── tracer.h
│   │   │   │   ├── tracer.ico
│   │   │   │   ├── tracer.rc
│   │   │   │   ├── trdebug.c
│   │   │   │   ├── trdebug.h
│   │   │   │   ├── trtrace.c
│   │   │   │   └── trtrace.h
│   │   │   ├── wintrace/
│   │   │   │   ├── client.c
│   │   │   │   ├── makefil0
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   ├── sources
│   │   │   │   ├── wintrace.c
│   │   │   │   ├── wtdebug.c
│   │   │   │   ├── wtdebug.h
│   │   │   │   ├── wtrace.idl
│   │   │   │   ├── wtracep.h
│   │   │   │   ├── wttrace.c
│   │   │   │   └── wttrace.h
│   │   │   └── dirs
│   │   ├── tools/
│   │   │   ├── bingen/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── binfile.c
│   │   │   │   │   ├── binfile.h
│   │   │   │   │   ├── bingen.c
│   │   │   │   │   ├── bingen.def
│   │   │   │   │   ├── bingen.mk
│   │   │   │   │   ├── bingen.rc
│   │   │   │   │   ├── datatbl.c
│   │   │   │   │   ├── datatbl.h
│   │   │   │   │   ├── item.h
│   │   │   │   │   ├── local.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── settings.c
│   │   │   │   │   ├── settings.h
│   │   │   │   │   └── sources
│   │   │   │   ├── exe/
│   │   │   │   │   ├── makebins.c
│   │   │   │   │   ├── makebins.h
│   │   │   │   │   ├── makebins.mk
│   │   │   │   │   ├── makebins.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   └── bingen.h
│   │   │   │   └── makefile
│   │   │   ├── dt/
│   │   │   │   ├── dt.c
│   │   │   │   ├── dt.exe
│   │   │   │   ├── dt.h
│   │   │   │   ├── dt.rc
│   │   │   │   ├── dt.txt
│   │   │   │   ├── dtrc.h
│   │   │   │   ├── ftoc.hid
│   │   │   │   ├── hid.l
│   │   │   │   ├── hid.y
│   │   │   │   ├── joystick.hid
│   │   │   │   ├── keyboard.hid
│   │   │   │   ├── mouse.hid
│   │   │   │   ├── parser.mak
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── temp.hid
│   │   │   │   ├── test.hid
│   │   │   │   ├── test1.hid
│   │   │   │   ├── usb.ico
│   │   │   │   └── user.c
│   │   │   └── hidmon/
│   │   │       ├── driver/
│   │   │       │   ├── depend.mk
│   │   │       │   ├── hidmon.c
│   │   │       │   ├── hidmon.h
│   │   │       │   ├── hidmon.mk
│   │   │       │   ├── hidmon.reg
│   │   │       │   └── makefile
│   │   │       ├── class.h
│   │   │       ├── hidini.c
│   │   │       ├── hidmon.c
│   │   │       ├── hidmon.rc
│   │   │       ├── ioctl.c
│   │   │       ├── ioctl.h
│   │   │       ├── makefile
│   │   │       ├── mdichild.ico
│   │   │       ├── mdiframe.ico
│   │   │       ├── public.h
│   │   │       └── resource.h
│   │   ├── dirs
│   │   └── makefile
│   ├── ir/
│   │   └── dirs
│   ├── rt/
│   │   ├── clients/
│   │   │   ├── glitch/
│   │   │   │   ├── common.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── device.c
│   │   │   │   ├── dma.h
│   │   │   │   ├── generic.asm
│   │   │   │   ├── glitch.c
│   │   │   │   ├── glitch.h
│   │   │   │   ├── glitch.mk
│   │   │   │   ├── glitch.rc
│   │   │   │   ├── glitch.reg
│   │   │   │   ├── ixisa.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mapview.c
│   │   │   │   ├── mapview.h
│   │   │   │   └── sources
│   │   │   ├── monitor/
│   │   │   │   ├── makefile
│   │   │   │   ├── monitor.rc
│   │   │   │   ├── realtime.c
│   │   │   │   └── sources
│   │   │   ├── rtmidi/
│   │   │   │   ├── common.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── device.c
│   │   │   │   ├── makefile
│   │   │   │   ├── rtmidi.mk
│   │   │   │   ├── rtmidi.rc
│   │   │   │   ├── rtmidi.reg
│   │   │   │   ├── sequence.c
│   │   │   │   ├── sequence.h
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── exec/
│   │   │   ├── apic.c
│   │   │   ├── apic.h
│   │   │   ├── common.h
│   │   │   ├── cpu.h
│   │   │   ├── depend.mk
│   │   │   ├── device.c
│   │   │   ├── irq.h
│   │   │   ├── log.h
│   │   │   ├── makefile
│   │   │   ├── msr.c
│   │   │   ├── msr.h
│   │   │   ├── rt.c
│   │   │   ├── rt.def
│   │   │   ├── rt.mk
│   │   │   ├── rt.rc
│   │   │   ├── rt.reg
│   │   │   ├── rtexcept.c
│   │   │   ├── rtexcept.h
│   │   │   ├── rtinfo.h
│   │   │   ├── rtp.h
│   │   │   ├── sources
│   │   │   ├── spinlock.c
│   │   │   └── x86.h
│   │   ├── spec/
│   │   │   └── rtapi.doc
│   │   ├── dirs
│   │   └── makefile
│   ├── usb/
│   │   ├── driver/
│   │   │   ├── bulkusb/
│   │   │   │   ├── exe/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rwbulk.c
│   │   │   │   │   ├── rwbulk.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── sys/
│   │   │   │   │   ├── bulkdev.c
│   │   │   │   │   ├── bulkdev.h
│   │   │   │   │   ├── bulkpnp.c
│   │   │   │   │   ├── bulkpnp.h
│   │   │   │   │   ├── bulkpwr.c
│   │   │   │   │   ├── bulkpwr.h
│   │   │   │   │   ├── bulkrwr.c
│   │   │   │   │   ├── bulkrwr.h
│   │   │   │   │   ├── bulkusb.c
│   │   │   │   │   ├── bulkusb.h
│   │   │   │   │   ├── bulkusb.inf
│   │   │   │   │   ├── bulkusb.mof
│   │   │   │   │   ├── bulkusb.rc
│   │   │   │   │   ├── bulkusr.h
│   │   │   │   │   ├── bulkwmi.c
│   │   │   │   │   ├── bulkwmi.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── bulkusb.htm
│   │   │   │   ├── dirs
│   │   │   │   └── readme.htm
│   │   │   ├── filter/
│   │   │   │   ├── depend.mk
│   │   │   │   ├── filter.c
│   │   │   │   ├── filter.h
│   │   │   │   ├── filter.htm
│   │   │   │   ├── filter.mk
│   │   │   │   ├── filter.rc
│   │   │   │   ├── inf.htm
│   │   │   │   ├── makefile
│   │   │   │   ├── pnp.c
│   │   │   │   ├── power.c
│   │   │   │   ├── sources
│   │   │   │   └── util.c
│   │   │   ├── hub.pnp/
│   │   │   │   ├── hub/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── usbhub.rc
│   │   │   │   ├── hub.20/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── usbhub20.rc
│   │   │   │   ├── busif.c
│   │   │   │   ├── dbg.c
│   │   │   │   ├── depend.mk
│   │   │   │   ├── dirs
│   │   │   │   ├── globals.c
│   │   │   │   ├── hubpwr.c
│   │   │   │   ├── ioctli.c
│   │   │   │   ├── parent.c
│   │   │   │   ├── pnppower.c
│   │   │   │   ├── sync.c
│   │   │   │   ├── usbhub.c
│   │   │   │   ├── usbhub.h
│   │   │   │   ├── usbhub.ini
│   │   │   │   └── usbhub.mk
│   │   │   ├── i82930/
│   │   │   │   ├── exe/
│   │   │   │   │   ├── config/
│   │   │   │   │   │   ├── config.c
│   │   │   │   │   │   ├── config.rc
│   │   │   │   │   │   ├── depend.mk
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.mk
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── info/
│   │   │   │   │   │   ├── depend.mk
│   │   │   │   │   │   ├── info.c
│   │   │   │   │   │   ├── info.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.mk
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── reconfig/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── reconfig.c
│   │   │   │   │   │   ├── reconfig.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── rw/
│   │   │   │   │   │   ├── depend.mk
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.mk
│   │   │   │   │   │   ├── rw.c
│   │   │   │   │   │   ├── rw.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── makefile
│   │   │   │   ├── sys/
│   │   │   │   │   ├── dbg.c
│   │   │   │   │   ├── dbg.h
│   │   │   │   │   ├── depend.mk
│   │   │   │   │   ├── i82930.c
│   │   │   │   │   ├── i82930.h
│   │   │   │   │   ├── i82930.mk
│   │   │   │   │   ├── i82930.rc
│   │   │   │   │   ├── ioctl.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ocrw.c
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── i82930.inf
│   │   │   │   ├── i82930.reg
│   │   │   │   ├── ioctl.h
│   │   │   │   └── makefile
│   │   │   ├── isoperf/
│   │   │   │   ├── app/
│   │   │   │   │   ├── apple.ico
│   │   │   │   │   ├── isopapp.rc
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── main.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── resource.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── ioctl.h
│   │   │   │   ├── iso.c
│   │   │   │   ├── iso.h
│   │   │   │   ├── isoperf.c
│   │   │   │   ├── isoperf.h
│   │   │   │   ├── isoperf.inf
│   │   │   │   ├── isoperf.mk
│   │   │   │   ├── isoperf.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── isousb/
│   │   │   │   ├── exe/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rwiso.c
│   │   │   │   │   ├── rwiso.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── sys/
│   │   │   │   │   ├── isodev.c
│   │   │   │   │   ├── isodev.h
│   │   │   │   │   ├── isopnp.c
│   │   │   │   │   ├── isopnp.h
│   │   │   │   │   ├── isopwr.c
│   │   │   │   │   ├── isopwr.h
│   │   │   │   │   ├── isorwr.c
│   │   │   │   │   ├── isorwr.h
│   │   │   │   │   ├── isostrm.c
│   │   │   │   │   ├── isostrm.h
│   │   │   │   │   ├── isousb.c
│   │   │   │   │   ├── isousb.h
│   │   │   │   │   ├── isousb.inf
│   │   │   │   │   ├── isousb.mof
│   │   │   │   │   ├── isousb.rc
│   │   │   │   │   ├── isousr.h
│   │   │   │   │   ├── isowmi.c
│   │   │   │   │   ├── isowmi.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── isousb.htm
│   │   │   │   └── readme.htm
│   │   │   ├── sample/
│   │   │   │   ├── app/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── main.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sampapp.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── depend.mk
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sample.c
│   │   │   │   ├── sample.h
│   │   │   │   ├── sample.inf
│   │   │   │   ├── sample.mk
│   │   │   │   └── sources
│   │   │   ├── selsusp/
│   │   │   │   ├── sys/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── selsusp.c
│   │   │   │   │   ├── selsusp.h
│   │   │   │   │   ├── selsusp.inf
│   │   │   │   │   ├── selsusp.mof
│   │   │   │   │   ├── selsusp.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ssdevctr.c
│   │   │   │   │   ├── ssdevctr.h
│   │   │   │   │   ├── sspnp.c
│   │   │   │   │   ├── sspnp.h
│   │   │   │   │   ├── sspwr.c
│   │   │   │   │   ├── sspwr.h
│   │   │   │   │   ├── ssusr.h
│   │   │   │   │   ├── sswmi.c
│   │   │   │   │   └── sswmi.h
│   │   │   │   ├── dirs
│   │   │   │   └── selsusp.htm
│   │   │   ├── usbdiag/
│   │   │   │   ├── exe/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── tst.c
│   │   │   │   │   └── tst.rc
│   │   │   │   ├── _m_usb.h
│   │   │   │   ├── chap11.h
│   │   │   │   ├── chap9drv.c
│   │   │   │   ├── chap9drv.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── ioctl.h
│   │   │   │   ├── iso.h
│   │   │   │   ├── makefile
│   │   │   │   ├── opaque.h
│   │   │   │   ├── sources
│   │   │   │   ├── typedefs.h
│   │   │   │   ├── usb_dfw.h
│   │   │   │   ├── usbdiag.c
│   │   │   │   ├── usbdiag.h
│   │   │   │   ├── usbdiag.mk
│   │   │   │   ├── usbdiag.rc
│   │   │   │   └── usbloop.h
│   │   │   ├── usbmass/
│   │   │   │   ├── dbg.c
│   │   │   │   ├── dbg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── ocrw.c
│   │   │   │   ├── scsi.c
│   │   │   │   ├── sources
│   │   │   │   ├── usbmass.c
│   │   │   │   ├── usbmass.h
│   │   │   │   └── usbmass.rc
│   │   │   ├── usbser/
│   │   │   │   ├── debugwdm.c
│   │   │   │   ├── debugwdm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── read.c
│   │   │   │   ├── serioctl.c
│   │   │   │   ├── serioctl.h
│   │   │   │   ├── sources
│   │   │   │   ├── usbcomm.h
│   │   │   │   ├── usbser.c
│   │   │   │   ├── usbser.h
│   │   │   │   ├── usbser.mk
│   │   │   │   ├── usbser.rc
│   │   │   │   ├── usbserpw.c
│   │   │   │   ├── usbserpw.h
│   │   │   │   ├── utils.c
│   │   │   │   ├── utils.h
│   │   │   │   └── write.c
│   │   │   ├── usbtest/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── depend.mk
│   │   │   │   │   ├── devnode.c
│   │   │   │   │   ├── local.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── service.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── usbtest.c
│   │   │   │   │   ├── usbtest.def
│   │   │   │   │   ├── usbtest.mk
│   │   │   │   │   └── usbtest.rc
│   │   │   │   ├── exe/
│   │   │   │   │   ├── cycler/
│   │   │   │   │   │   ├── cycler.c
│   │   │   │   │   │   ├── cycler.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── pstress/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── pstress.c
│   │   │   │   │   │   ├── pstress.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── treelog/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── treelog.c
│   │   │   │   │   │   └── treelog.rc
│   │   │   │   │   ├── viewer/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── viewer.c
│   │   │   │   │   │   └── viewer.rc
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── makefile
│   │   │   │   ├── inc/
│   │   │   │   │   ├── usbtest.h
│   │   │   │   │   └── usbtsys.h
│   │   │   │   ├── lib/
│   │   │   │   │   └── i386/
│   │   │   │   │       ├── usbtest.exp
│   │   │   │   │       └── usbtest.lib
│   │   │   │   ├── sys/
│   │   │   │   │   └── usbtest/
│   │   │   │   │       ├── ioctl.c
│   │   │   │   │       ├── local.h
│   │   │   │   │       ├── makefile
│   │   │   │   │       ├── sources
│   │   │   │   │       ├── usbtest.c
│   │   │   │   │       └── usbtest.mk
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── usbverfy/
│   │   │   │   └── sys/
│   │   │   │       ├── win2k/
│   │   │   │       │   ├── makefile
│   │   │   │       │   └── sources
│   │   │   │       ├── win9x/
│   │   │   │       │   ├── makefile
│   │   │   │       │   └── sources
│   │   │   │       ├── dirs
│   │   │   │       ├── intrface.c
│   │   │   │       ├── ioctl.c
│   │   │   │       ├── ioctli.c
│   │   │   │       ├── log.c
│   │   │   │       ├── makefile
│   │   │   │       ├── pnp.c
│   │   │   │       ├── power.c
│   │   │   │       ├── sources.inc
│   │   │   │       ├── str.h
│   │   │   │       ├── urb.c
│   │   │   │       ├── usbverfy.c
│   │   │   │       ├── usbverfy.h
│   │   │   │       ├── usbverfy.rc
│   │   │   │       └── usbvguid.h
│   │   │   ├── valueadd/
│   │   │   │   ├── depend.mk
│   │   │   │   ├── local.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pnp.c
│   │   │   │   ├── sources
│   │   │   │   ├── usb.c
│   │   │   │   ├── valueadd.c
│   │   │   │   ├── valueadd.h
│   │   │   │   ├── valueadd.htm
│   │   │   │   ├── valueadd.inf
│   │   │   │   ├── valueadd.ini
│   │   │   │   ├── valueadd.mk
│   │   │   │   └── valueadd.rc
│   │   │   ├── wceusbsh/
│   │   │   │   ├── common.c
│   │   │   │   ├── comport.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── errlog.mc
│   │   │   │   ├── int.c
│   │   │   │   ├── makefile
│   │   │   │   ├── perf.c
│   │   │   │   ├── perf.h
│   │   │   │   ├── pnp.c
│   │   │   │   ├── read.c
│   │   │   │   ├── remlock.c
│   │   │   │   ├── remlock.h
│   │   │   │   ├── serioctl.c
│   │   │   │   ├── sources
│   │   │   │   ├── usbio.c
│   │   │   │   ├── usbutils.c
│   │   │   │   ├── utils.c
│   │   │   │   ├── wceusbsh.c
│   │   │   │   ├── wceusbsh.doc
│   │   │   │   ├── wceusbsh.h
│   │   │   │   ├── wceusbsh.rc
│   │   │   │   ├── wceusbsh_{e7697852-c35b-4921-806a-cc92d5e24a94}.sld
│   │   │   │   └── write.c
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── hcd/
│   │   │   ├── bakport/
│   │   │   │   ├── usbhub.inf
│   │   │   │   └── usbport.inf
│   │   │   ├── hccoin/
│   │   │   │   ├── hccoin.c
│   │   │   │   ├── hccoin.def
│   │   │   │   ├── hccoin.h
│   │   │   │   ├── hccoin.mk
│   │   │   │   ├── hccoin.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── hackflag.h
│   │   │   │   ├── usbhcdi.h
│   │   │   │   └── usbpriv.h
│   │   │   ├── kdexts/
│   │   │   │   ├── ext.c
│   │   │   │   ├── extflags.h
│   │   │   │   ├── kdext.c
│   │   │   │   ├── list.c
│   │   │   │   ├── log.c
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── sources
│   │   │   │   ├── struc.c
│   │   │   │   ├── urb.c
│   │   │   │   ├── usbehci.c
│   │   │   │   ├── usbhcdkd.cpp
│   │   │   │   ├── usbhcdkd.def
│   │   │   │   ├── usbhcdkd.h
│   │   │   │   ├── usbhcdkd.rc
│   │   │   │   ├── usbohci.c
│   │   │   │   ├── usbuhci.c
│   │   │   │   └── util.c
│   │   │   ├── miniport/
│   │   │   │   ├── usbehci/
│   │   │   │   │   ├── async.c
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── dbg.c
│   │   │   │   │   ├── dbg.h
│   │   │   │   │   ├── ehci.h
│   │   │   │   │   ├── int.c
│   │   │   │   │   ├── iso.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mpinit.c
│   │   │   │   │   ├── periodic.c
│   │   │   │   │   ├── roothub.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sstool.c
│   │   │   │   │   ├── usb2.inf
│   │   │   │   │   ├── usb20.sld
│   │   │   │   │   ├── usb2rn.doc
│   │   │   │   │   ├── usbehci.c
│   │   │   │   │   ├── usbehci.h
│   │   │   │   │   └── usbehci.rc
│   │   │   │   ├── usbohci/
│   │   │   │   │   ├── async.c
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── dbg.c
│   │   │   │   │   ├── dbg.h
│   │   │   │   │   ├── errata.c
│   │   │   │   │   ├── errata.h
│   │   │   │   │   ├── int.c
│   │   │   │   │   ├── iso.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mpinit.c
│   │   │   │   │   ├── openhci.h
│   │   │   │   │   ├── roothub.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── usbohci.c
│   │   │   │   │   ├── usbohci.h
│   │   │   │   │   └── usbohci.rc
│   │   │   │   ├── usbuhci/
│   │   │   │   │   ├── async.c
│   │   │   │   │   ├── bios.c
│   │   │   │   │   ├── dbg.c
│   │   │   │   │   ├── dbg.h
│   │   │   │   │   ├── int.c
│   │   │   │   │   ├── isoch.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mpinit.c
│   │   │   │   │   ├── pch.h
│   │   │   │   │   ├── roothub.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── uhci.h
│   │   │   │   │   ├── usbuhci.c
│   │   │   │   │   ├── usbuhci.h
│   │   │   │   │   └── usbuhci.rc
│   │   │   │   └── dirs
│   │   │   ├── openhci/
│   │   │   │   ├── async.c
│   │   │   │   ├── dbg.c
│   │   │   │   ├── dbg.h
│   │   │   │   ├── depend.mk
│   │   │   │   ├── makefile
│   │   │   │   ├── ohciroot.c
│   │   │   │   ├── ohciurb.c
│   │   │   │   ├── ohcixfer.c
│   │   │   │   ├── openhci.c
│   │   │   │   ├── openhci.h
│   │   │   │   ├── openhci.ini
│   │   │   │   ├── openhci.mk
│   │   │   │   ├── openhci.rc
│   │   │   │   └── sources
│   │   │   ├── uhcd/
│   │   │   │   ├── async.c
│   │   │   │   ├── bandwdth.c
│   │   │   │   ├── control.c
│   │   │   │   ├── dbg.c
│   │   │   │   ├── dbg.h
│   │   │   │   ├── dblbuff.c
│   │   │   │   ├── depend.mk
│   │   │   │   ├── dscrptor.c
│   │   │   │   ├── fastiso.c
│   │   │   │   ├── hub.c
│   │   │   │   ├── int.c
│   │   │   │   ├── isoch.c
│   │   │   │   ├── makefile
│   │   │   │   ├── roothub.c
│   │   │   │   ├── roothub.h
│   │   │   │   ├── sources
│   │   │   │   ├── transfer.c
│   │   │   │   ├── uhcd.c
│   │   │   │   ├── uhcd.h
│   │   │   │   ├── uhcd.mk
│   │   │   │   ├── uhcd.rc
│   │   │   │   └── urb.c
│   │   │   ├── usb2lib/
│   │   │   │   ├── common.h
│   │   │   │   ├── dbg.c
│   │   │   │   ├── dbg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sched.c
│   │   │   │   ├── sched.h
│   │   │   │   ├── sources
│   │   │   │   ├── usb2lib.c
│   │   │   │   ├── usb2lib.def
│   │   │   │   ├── usb2lib.h
│   │   │   │   └── usb2lib.rc
│   │   │   ├── usbport/
│   │   │   │   ├── busif.c
│   │   │   │   ├── cancel.c
│   │   │   │   ├── cmnbuf.c
│   │   │   │   ├── common.h
│   │   │   │   ├── config.c
│   │   │   │   ├── core.c
│   │   │   │   ├── dbg.c
│   │   │   │   ├── dbg.h
│   │   │   │   ├── device.c
│   │   │   │   ├── dma.c
│   │   │   │   ├── dmtimer.c
│   │   │   │   ├── int.c
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── iso.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pnp.c
│   │   │   │   ├── power.c
│   │   │   │   ├── prototyp.h
│   │   │   │   ├── roothub.c
│   │   │   │   ├── service.c
│   │   │   │   ├── sources
│   │   │   │   ├── status.c
│   │   │   │   ├── thread.c
│   │   │   │   ├── urb.c
│   │   │   │   ├── usb2.c
│   │   │   │   ├── usbport.c
│   │   │   │   ├── usbport.def
│   │   │   │   ├── usbport.h
│   │   │   │   ├── usbport.rc
│   │   │   │   └── xsplit.c
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── inc/
│   │   │   ├── enumlog.h
│   │   │   ├── hcdi.h
│   │   │   ├── msosdesc.h
│   │   │   └── usbdlibi.h
│   │   ├── specs/
│   │   │   ├── old/
│   │   │   │   └── usbdi00.doc
│   │   │   ├── hcdi.doc
│   │   │   ├── hubapi.doc
│   │   │   ├── i82930.doc
│   │   │   ├── usb10doc.zip
│   │   │   └── usbdi.doc
│   │   ├── usbccgp/
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dispatch.c
│   │   │   ├── function.c
│   │   │   ├── makefile
│   │   │   ├── parent.c
│   │   │   ├── pnp.c
│   │   │   ├── security.c
│   │   │   ├── security.h
│   │   │   ├── sources
│   │   │   ├── urbfunc.c
│   │   │   ├── usbccgp.c
│   │   │   ├── usbccgp.h
│   │   │   ├── usbccgp.rc
│   │   │   └── util.c
│   │   ├── usbd/
│   │   │   ├── busif.c
│   │   │   ├── config.c
│   │   │   ├── dbg.h
│   │   │   ├── dbgsrvic.c
│   │   │   ├── depend.mk
│   │   │   ├── device.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── service.c
│   │   │   ├── sources
│   │   │   ├── urb.c
│   │   │   ├── usbd.c
│   │   │   ├── usbd.h
│   │   │   ├── usbd.ini
│   │   │   ├── usbd.mk
│   │   │   ├── usbd.rc
│   │   │   └── usbd.src
│   │   ├── dirs
│   │   └── makefile
│   ├── vbi/
│   │   ├── cc/
│   │   │   ├── ccdecode.c
│   │   │   ├── ccdecode.dsp
│   │   │   ├── ccdecode.h
│   │   │   ├── ccfiltering.doc
│   │   │   ├── ccformatcodes.h
│   │   │   ├── coddebug.c
│   │   │   ├── coddebug.h
│   │   │   ├── codec.rc
│   │   │   ├── codmain.c
│   │   │   ├── codmain.h
│   │   │   ├── codprop.c
│   │   │   ├── codprop.h
│   │   │   ├── codstrm.h
│   │   │   ├── codvideo.c
│   │   │   ├── defaults.h
│   │   │   ├── depend.mk
│   │   │   ├── guidkludge.h
│   │   │   ├── host.h
│   │   │   ├── kskludge.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── icodec/
│   │   │   ├── ccdecode.cpp
│   │   │   ├── icodec.cpp
│   │   │   ├── icodec.dsp
│   │   │   ├── igemstar.cpp
│   │   │   ├── iks.cpp
│   │   │   ├── makefile
│   │   │   ├── nabts.cpp
│   │   │   ├── nabtsfec.cpp
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── ccdecode.h
│   │   │   ├── gemstar.h
│   │   │   ├── icodec.h
│   │   │   ├── igemstar.h
│   │   │   ├── iks.h
│   │   │   ├── nabts.h
│   │   │   └── nabtsfec.h
│   │   ├── nabtsfec/
│   │   │   ├── dsp/
│   │   │   │   ├── coeffs.c
│   │   │   │   ├── gentabs.c
│   │   │   │   ├── gentabs.mk
│   │   │   │   ├── host.h
│   │   │   │   ├── hvchecks.c
│   │   │   │   ├── makefile
│   │   │   │   ├── nabtsapi.h
│   │   │   │   ├── nabtsdsp.c
│   │   │   │   ├── nabtsdsp.dsp
│   │   │   │   ├── nabtsdsp.h
│   │   │   │   ├── nabtslib.c
│   │   │   │   ├── nabtslib.h
│   │   │   │   ├── nabtsprv.h
│   │   │   │   ├── r0float.c
│   │   │   │   ├── readme
│   │   │   │   ├── sources
│   │   │   │   ├── tabdecls.h
│   │   │   │   ├── tables.c
│   │   │   │   └── tables.h
│   │   │   ├── testing/
│   │   │   │   └── nabtsdump/
│   │   │   │       ├── makefile
│   │   │   │       ├── nabtsdump.c
│   │   │   │       └── sources
│   │   │   ├── wdm/
│   │   │   │   ├── bpc_vbi.c
│   │   │   │   ├── bpc_vbi.h
│   │   │   │   ├── bpcdebug.h
│   │   │   │   ├── bpcstore.h
│   │   │   │   ├── bt829.h
│   │   │   │   ├── coddebug.c
│   │   │   │   ├── coddebug.h
│   │   │   │   ├── codec.rc
│   │   │   │   ├── codmain.c
│   │   │   │   ├── codmain.h
│   │   │   │   ├── codprop.c
│   │   │   │   ├── codprop.h
│   │   │   │   ├── codstrm.h
│   │   │   │   ├── codvideo.c
│   │   │   │   ├── guidkludge.h
│   │   │   │   ├── kskludge.h
│   │   │   │   ├── makefile
│   │   │   │   ├── nabtsfec.dsp
│   │   │   │   ├── sources
│   │   │   │   └── wdmioctl.h
│   │   │   └── dirs
│   │   ├── tests/
│   │   │   ├── testcc/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── testcc.cpp
│   │   │   │   └── testcc.dsp
│   │   │   ├── testfec/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── testfec.cpp
│   │   │   │   └── testfec.dsp
│   │   │   ├── testnab/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── testnab.cpp
│   │   │   │   └── testnab.dsp
│   │   │   └── dirs
│   │   └── dirs
│   ├── wrap/
│   │   └── readme.txt
│   └── dirs
├── wmilib/
│   ├── makefile
│   ├── sources
│   ├── wmilib.c
│   ├── wmilib.rc
│   └── wmilib.src
├── dirs
└── project.mk
```
