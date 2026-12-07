# enduser/

`enduser/` collects application-facing components, speech, legacy clients, help/content and compatibility redistributables. It is not the desktop shell (`shell/`) or the browser engine (`inetcore/`). [`enduser/dirs`](../../enduser/dirs) contains many historical entries absent from this checkout; the [catalog](../catalog/enduser.md) distinguishes checked-in paths from build references.

For the detailed component guide, see [agents/components/enduser.md](../agents/components/enduser.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
enduser/
├── downlevelclients/
│   ├── lanman/
│   │   └── disks/
│   │       ├── disk1/
│   │       │   ├── basic/
│   │       │   │   ├── chknet.ex$
│   │       │   │   ├── comndis.com
│   │       │   │   ├── conti.hl$
│   │       │   │   ├── lanman.in$
│   │       │   │   ├── load.co$
│   │       │   │   ├── minses.ex$
│   │       │   │   ├── name.hl$
│   │       │   │   ├── net.ex$
│   │       │   │   ├── net.hl$
│   │       │   │   ├── net.pi$
│   │       │   │   ├── netbind.co$
│   │       │   │   ├── netware.hl$
│   │       │   │   ├── pause.hl$
│   │       │   │   ├── print.hl$
│   │       │   │   ├── printq.ex$
│   │       │   │   ├── prtsc.ex$
│   │       │   │   ├── readpro.ex$
│   │       │   │   ├── setname.ex$
│   │       │   │   ├── start.hl$
│   │       │   │   ├── unload.co$
│   │       │   │   ├── use.ex$
│   │       │   │   └── use.hl$
│   │       │   ├── drivers/
│   │       │   │   ├── dosutils/
│   │       │   │   │   ├── emm386.ex$
│   │       │   │   │   ├── himem.sy$
│   │       │   │   │   └── optimize.exc
│   │       │   │   └── protman/
│   │       │   │       ├── pro.ms$
│   │       │   │       ├── proh.ms$
│   │       │   │       ├── protchk.ex$
│   │       │   │       ├── protman.do$
│   │       │   │       └── protman.ex$
│   │       │   ├── netprog/
│   │       │   │   ├── lanman21.dr$
│   │       │   │   ├── netapi.dl$
│   │       │   │   ├── netcopy.ex$
│   │       │   │   ├── netuser.ex$
│   │       │   │   ├── oso001.ms$
│   │       │   │   └── pmspl.dl$
│   │       │   ├── redir/
│   │       │   │   ├── redir.33$
│   │       │   │   ├── redir.40$
│   │       │   │   └── redir.50$
│   │       │   ├── services/
│   │       │   │   ├── minipop.ex$
│   │       │   │   └── msrv.ex$
│   │       │   ├── lanman.ini
│   │       │   ├── lmsetup.exe
│   │       │   ├── readme.txt
│   │       │   ├── setup.exe
│   │       │   ├── setup.inf
│   │       │   ├── setup.msg
│   │       │   └── tcputils.ini
│   │       ├── disk2/
│   │       │   ├── basic/
│   │       │   │   ├── msd.ex$
│   │       │   │   └── msd.ini
│   │       │   ├── drivers/
│   │       │   │   ├── baseband/
│   │       │   │   │   ├── ibmnet/
│   │       │   │   │   │   ├── ibmnet.do$
│   │       │   │   │   │   └── protocol.ini
│   │       │   │   │   └── ibmneta/
│   │       │   │   │       ├── ibmneta.do$
│   │       │   │   │       └── protocol.ini
│   │       │   │   ├── ethernet/
│   │       │   │   │   ├── elnk/
│   │       │   │   │   │   ├── elnk.do$
│   │       │   │   │   │   └── protocol.ini
│   │       │   │   │   ├── elnkii/
│   │       │   │   │   │   ├── elnkii.do$
│   │       │   │   │   │   └── protocol.ini
│   │       │   │   │   └── elnkmc/
│   │       │   │   │       ├── elnkmc.do$
│   │       │   │   │       └── protocol.ini
│   │       │   │   ├── nif/
│   │       │   │   │   ├── am2100.nif
│   │       │   │   │   ├── cpqtok.nif
│   │       │   │   │   ├── depca.nif
│   │       │   │   │   ├── e20.nif
│   │       │   │   │   ├── e21.nif
│   │       │   │   │   ├── e30.nif
│   │       │   │   │   ├── e31.nif
│   │       │   │   │   ├── ed586.nif
│   │       │   │   │   ├── elnk.nif
│   │       │   │   │   ├── elnk16.nif
│   │       │   │   │   ├── elnkii.nif
│   │       │   │   │   ├── elnkmc.nif
│   │       │   │   │   ├── elnkpl.nif
│   │       │   │   │   ├── enet.nif
│   │       │   │   │   ├── es3210.nif
│   │       │   │   │   ├── ethiie.nif
│   │       │   │   │   ├── exp16.nif
│   │       │   │   │   ├── exp32.nif
│   │       │   │   │   ├── hplan.nif
│   │       │   │   │   ├── hplanb.nif
│   │       │   │   │   ├── hplane.nif
│   │       │   │   │   ├── hplanp.nif
│   │       │   │   │   ├── ibmbase.nif
│   │       │   │   │   ├── ibmbasea.nif
│   │       │   │   │   ├── ibmnet.nif
│   │       │   │   │   ├── ibmneta.nif
│   │       │   │   │   ├── ibmtok.nif
│   │       │   │   │   ├── inteltok.nif
│   │       │   │   │   ├── irmatr.nif
│   │       │   │   │   ├── macevx.nif
│   │       │   │   │   ├── madge.nif
│   │       │   │   │   ├── mlm.nif
│   │       │   │   │   ├── msarc.nif
│   │       │   │   │   ├── ncc16.nif
│   │       │   │   │   ├── ncrtrn.nif
│   │       │   │   │   ├── ndis139.nif
│   │       │   │   │   ├── ne1000.nif
│   │       │   │   │   ├── ne2000.nif
│   │       │   │   │   ├── ne3200.nif
│   │       │   │   │   ├── ni5210.nif
│   │       │   │   │   ├── ni6510.nif
│   │       │   │   │   ├── ni9210.nif
│   │       │   │   │   ├── np_at.nif
│   │       │   │   │   ├── nsc2000.nif
│   │       │   │   │   ├── nseisa.nif
│   │       │   │   │   ├── olitok.nif
│   │       │   │   │   ├── p1990.nif
│   │       │   │   │   ├── pcndis.nif
│   │       │   │   │   ├── pdiarc.nif
│   │       │   │   │   ├── pdieth.nif
│   │       │   │   │   ├── pdiwav.nif
│   │       │   │   │   ├── pro4.nif
│   │       │   │   │   ├── pro4at.nif
│   │       │   │   │   ├── rce_16.nif
│   │       │   │   │   ├── rce_8.nif
│   │       │   │   │   ├── rmateth.nif
│   │       │   │   │   ├── rmmceth.nif
│   │       │   │   │   ├── rtr16lm.nif
│   │       │   │   │   ├── smc3016.nif
│   │       │   │   │   ├── smc_arc.nif
│   │       │   │   │   ├── smceth.nif
│   │       │   │   │   ├── spider.nif
│   │       │   │   │   ├── t20.nif
│   │       │   │   │   ├── t30.nif
│   │       │   │   │   ├── tccarc.nif
│   │       │   │   │   ├── tcctok.nif
│   │       │   │   │   ├── tlnk.nif
│   │       │   │   │   ├── tndis.nif
│   │       │   │   │   ├── tokwd.nif
│   │       │   │   │   ├── tsbether.nif
│   │       │   │   │   ├── ubneipc.nif
│   │       │   │   │   ├── ubneips.nif
│   │       │   │   │   ├── ubneitp.nif
│   │       │   │   │   └── wavelan.nif
│   │       │   │   ├── protocol/
│   │       │   │   │   ├── msdlc/
│   │       │   │   │   │   ├── autoexec.s1
│   │       │   │   │   │   ├── autoexec.s2
│   │       │   │   │   │   ├── autoexec.s3
│   │       │   │   │   │   ├── config.s1
│   │       │   │   │   │   ├── config.s2
│   │       │   │   │   │   ├── config.s3
│   │       │   │   │   │   ├── msdlc.ex$
│   │       │   │   │   │   ├── protocol.ini
│   │       │   │   │   │   ├── protocol.s1
│   │       │   │   │   │   ├── protocol.s2
│   │       │   │   │   │   ├── protocol.s3
│   │       │   │   │   │   └── readme.txt
│   │       │   │   │   └── tcpip/
│   │       │   │   │       └── tcpip.xif
│   │       │   │   └── xif/
│   │       │   │       ├── msdlc.xif
│   │       │   │       └── netbeui.xif
│   │       │   ├── netprog/
│   │       │   │   ├── appstart.ex$
│   │       │   │   ├── lm22_w30.hl$
│   │       │   │   ├── lm22_w31.hl$
│   │       │   │   ├── lmscript.ex$
│   │       │   │   ├── lmscript.pif
│   │       │   │   ├── net.ex$
│   │       │   │   ├── net.hl$
│   │       │   │   ├── net.ms$
│   │       │   │   ├── neth.ms$
│   │       │   │   ├── netmove.ex$
│   │       │   │   ├── netrun.ex$
│   │       │   │   ├── nifu.hl$
│   │       │   │   ├── printsta.ex$
│   │       │   │   ├── winpopup.ex$
│   │       │   │   └── winpopup.hl$
│   │       │   ├── netwksta/
│   │       │   │   ├── netwksta.33$
│   │       │   │   ├── netwksta.40$
│   │       │   │   └── netwksta.50$
│   │       │   └── services/
│   │       │       ├── encrypt.ex$
│   │       │       └── netpopup.ex$
│   │       ├── disk3/
│   │       │   └── drivers/
│   │       │       ├── arcnet/
│   │       │       │   ├── msarc/
│   │       │       │   │   ├── msarc.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── smcarc/
│   │       │       │   │   ├── protocol.ini
│   │       │       │   │   └── smc_arc.do$
│   │       │       │   └── tccarc/
│   │       │       │       ├── protocol.ini
│   │       │       │       └── tccarc.do$
│   │       │       ├── baseband/
│   │       │       │   ├── ibmnet/
│   │       │       │   │   ├── ibmnet.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   └── ibmneta/
│   │       │       │       ├── ibmneta.do$
│   │       │       │       └── protocol.ini
│   │       │       ├── ethernet/
│   │       │       │   ├── am2100/
│   │       │       │   │   ├── am2100.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── cabltron/
│   │       │       │   │   ├── e20/
│   │       │       │   │   │   ├── e20ndis.do$
│   │       │       │   │   │   └── protocol.ini
│   │       │       │   │   ├── e21/
│   │       │       │   │   │   ├── e21ndis.do$
│   │       │       │   │   │   └── protocol.ini
│   │       │       │   │   ├── e30/
│   │       │       │   │   │   ├── e30ndis.do$
│   │       │       │   │   │   └── protocol.ini
│   │       │       │   │   └── e31/
│   │       │       │   │       ├── e31ndis.do$
│   │       │       │   │       └── protocol.ini
│   │       │       │   ├── depca/
│   │       │       │   │   ├── depca.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── dowty/
│   │       │       │   │   ├── pcndis.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── ed586/
│   │       │       │   │   ├── ed586.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── elnk16/
│   │       │       │   │   ├── elnk16.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── elnkpl/
│   │       │       │   │   ├── elnkpl.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── enet/
│   │       │       │   │   ├── enet.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── es3210/
│   │       │       │   │   ├── es3210.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── ethiie/
│   │       │       │   │   ├── ethiie.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── exp16/
│   │       │       │   │   ├── exp16.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── hplan/
│   │       │       │   │   ├── hplan.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── hplanb/
│   │       │       │   │   ├── hplanb.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── hplane/
│   │       │       │   │   ├── hplane.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── hplanp/
│   │       │       │   │   ├── hplanp.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── macevx/
│   │       │       │   │   ├── macevx.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── mlm/
│   │       │       │   │   ├── i82593.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── ne1000/
│   │       │       │   │   ├── ne1000.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── ne2000/
│   │       │       │   │   ├── ne2000.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── ne3200/
│   │       │       │   │   ├── ne3200.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── ni5210/
│   │       │       │   │   ├── ni5210.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── ni6510/
│   │       │       │   │   ├── ni6510.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── ni9210/
│   │       │       │   │   ├── ni9210.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── puredata/
│   │       │       │   │   ├── pdieth.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── rce/
│   │       │       │   │   ├── rce_16/
│   │       │       │   │   │   └── protocol.ini
│   │       │       │   │   ├── rce_8/
│   │       │       │   │   │   └── protocol.ini
│   │       │       │   │   └── rce.do$
│   │       │       │   ├── rmlnk/
│   │       │       │   │   ├── protocol.ini
│   │       │       │   │   ├── rmateth.do$
│   │       │       │   │   └── rmmceth.do$
│   │       │       │   ├── smc3016/
│   │       │       │   │   ├── protocol.ini
│   │       │       │   │   └── smc3016.do$
│   │       │       │   ├── smceth/
│   │       │       │   │   ├── protocol.ini
│   │       │       │   │   └── smcmac.do$
│   │       │       │   ├── sonic/
│   │       │       │   │   ├── nseisa.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── spider/
│   │       │       │   │   ├── protocol.ini
│   │       │       │   │   └── spider.do$
│   │       │       │   ├── tndis/
│   │       │       │   │   ├── protocol.ini
│   │       │       │   │   └── tndis.do$
│   │       │       │   ├── tsbether/
│   │       │       │   │   ├── protocol.ini
│   │       │       │   │   └── tsbether.do$
│   │       │       │   ├── tulip/
│   │       │       │   │   ├── ncc16.do$
│   │       │       │   │   └── protocol.ini
│   │       │       │   ├── ubnei/
│   │       │       │   │   ├── pc/
│   │       │       │   │   │   └── protocol.ini
│   │       │       │   │   ├── ps/
│   │       │       │   │   │   └── protocol.ini
│   │       │       │   │   ├── tp/
│   │       │       │   │   │   └── protocol.ini
│   │       │       │   │   └── ubnei.do$
│   │       │       │   └── wavelan/
│   │       │       │       ├── ncr.do$
│   │       │       │       └── protocol.ini
│   │       │       ├── fddi/
│   │       │       │   └── npi/
│   │       │       │       ├── at/
│   │       │       │       │   ├── at_lm.do$
│   │       │       │       │   └── protocol.ini
│   │       │       │       └── eisa/
│   │       │       │           ├── eisa_lm.do$
│   │       │       │           └── protocol.ini
│   │       │       ├── protocol/
│   │       │       │   ├── netbeui/
│   │       │       │   │   ├── netbeui.ex$
│   │       │       │   │   └── protocol.ini
│   │       │       │   └── tcpip/
│   │       │       │       ├── addname.ex$
│   │       │       │       ├── dnr.exe
│   │       │       │       ├── emsbfr.ex$
│   │       │       │       ├── hosts
│   │       │       │       ├── ipconfig.ex$
│   │       │       │       ├── lmhosts
│   │       │       │       ├── nemm.do$
│   │       │       │       ├── networks
│   │       │       │       ├── nmtsr.ex$
│   │       │       │       ├── ping.ex$
│   │       │       │       ├── protocol
│   │       │       │       ├── protocol.ini
│   │       │       │       ├── rpc16c3.dll
│   │       │       │       ├── services
│   │       │       │       ├── sockets.ex$
│   │       │       │       ├── tcpdrv.86$
│   │       │       │       ├── tcpdrv.do$
│   │       │       │       ├── tcptsr.86$
│   │       │       │       ├── tcptsr.ex$
│   │       │       │       ├── tinyrfc.ex$
│   │       │       │       ├── umb.co$
│   │       │       │       ├── unload.ex$
│   │       │       │       ├── vbapi.386
│   │       │       │       ├── vsockets.386
│   │       │       │       ├── win_sock.dl$
│   │       │       │       ├── winsock.dll
│   │       │       │       ├── wsahdapp.exe
│   │       │       │       └── wsockets.dl$
│   │       │       └── tokenrng/
│   │       │           ├── cabltron/
│   │       │           │   ├── t20/
│   │       │           │   │   ├── protocol.ini
│   │       │           │   │   └── t20ndis.do$
│   │       │           │   └── t30/
│   │       │           │       ├── protocol.ini
│   │       │           │       └── t30ndis.do$
│   │       │           ├── cpqtok/
│   │       │           │   ├── cpqtok.do$
│   │       │           │   └── protocol.ini
│   │       │           ├── ibmtok/
│   │       │           │   ├── ibmtok.do$
│   │       │           │   └── protocol.ini
│   │       │           ├── inteltok/
│   │       │           │   ├── olitok.do$
│   │       │           │   └── protocol.ini
│   │       │           ├── irmatrac/
│   │       │           │   ├── irmatr.do$
│   │       │           │   └── protocol.ini
│   │       │           ├── madge/
│   │       │           │   ├── protocol.ini
│   │       │           │   └── smartnd.do$
│   │       │           ├── ncrtrn/
│   │       │           │   ├── ncrtrn.do$
│   │       │           │   └── protocol.ini
│   │       │           ├── ndis139/
│   │       │           │   ├── ndis139.do$
│   │       │           │   ├── prorapm.dw$
│   │       │           │   └── protocol.ini
│   │       │           ├── olitok/
│   │       │           │   ├── olitok.do$
│   │       │           │   └── protocol.ini
│   │       │           ├── pro4/
│   │       │           │   ├── pro4.do$
│   │       │           │   └── protocol.ini
│   │       │           ├── pro4at/
│   │       │           │   ├── pro4at.do$
│   │       │           │   └── protocol.ini
│   │       │           ├── rtr16lm/
│   │       │           │   ├── protocol.ini
│   │       │           │   └── rtr16lm.do$
│   │       │           ├── tcctok/
│   │       │           │   ├── protocol.ini
│   │       │           │   └── tcctok.do$
│   │       │           ├── tlnk/
│   │       │           │   ├── protocol.ini
│   │       │           │   └── tlnk.do$
│   │       │           └── tokwd/
│   │       │               ├── protocol.ini
│   │       │               └── tokwd.do$
│   │       └── disk4/
│   │           ├── nw/
│   │           │   ├── dosver.ex$
│   │           │   ├── fixpath.ex$
│   │           │   ├── ipx.xif
│   │           │   ├── ipxmark.ex$
│   │           │   ├── ipxndis.do$
│   │           │   ├── ipxrel.ex$
│   │           │   ├── nwload.bat
│   │           │   ├── nwndis.lnk
│   │           │   ├── nwndis.obj
│   │           │   ├── nwunload.bat
│   │           │   └── protocol.ini
│   │           ├── connect.dat
│   │           ├── dualnet.drv
│   │           ├── nwsetup.exe
│   │           ├── nwsetup.inf
│   │           ├── nwsetup.ini
│   │           ├── nwsetup.msg
│   │           ├── readme.nw
│   │           ├── vdualnet.386
│   │           └── vlanman.386
│   ├── lanman.os2/
│   │   └── disks/
│   │       ├── disk1/
│   │       │   ├── netlib/
│   │       │   │   ├── netapi.dl$
│   │       │   │   ├── netoem.dl$
│   │       │   │   └── netspool.dl$
│   │       │   ├── netprog/
│   │       │   │   ├── backacc.ex$
│   │       │   │   ├── chkstor.ex$
│   │       │   │   ├── decomp.exe
│   │       │   │   ├── net.ex$
│   │       │   │   ├── net.hl$
│   │       │   │   ├── net.ms$
│   │       │   │   └── neth.ms$
│   │       │   ├── 20clean.cmd
│   │       │   ├── readme.txt
│   │       │   ├── setup.exe
│   │       │   ├── setup.inf
│   │       │   ├── setup.msg
│   │       │   ├── upgrade.inf
│   │       │   └── wksta.in$
│   │       ├── disk2/
│   │       │   ├── netlib/
│   │       │   │   ├── acsnetb.dl$
│   │       │   │   └── mshelp.dl$
│   │       │   ├── netprog/
│   │       │   │   ├── at.ex$
│   │       │   │   ├── errpopup.ex$
│   │       │   │   ├── netadmin.ex$
│   │       │   │   ├── netbios.os$
│   │       │   │   ├── netmove.ex$
│   │       │   │   ├── netrun.ex$
│   │       │   │   ├── netuser.ex$
│   │       │   │   ├── netwksta.sy$
│   │       │   │   └── rdrhelp.sy$
│   │       │   ├── services/
│   │       │   │   ├── msrv.ex$
│   │       │   │   ├── msrvinit.ex$
│   │       │   │   ├── netpopup.ex$
│   │       │   │   ├── runslave.ex$
│   │       │   │   ├── wksta.ex$
│   │       │   │   └── wkstahlp.ex$
│   │       │   └── wksta20/
│   │       │       ├── netvdd.sy$
│   │       │       ├── netwksta.sy$
│   │       │       └── rdrhelp.sy$
│   │       ├── disk3/
│   │       │   ├── drivers/
│   │       │   │   ├── ethernet/
│   │       │   │   │   ├── ne1000/
│   │       │   │   │   │   ├── ne1000.os$
│   │       │   │   │   │   ├── protocol.ini
│   │       │   │   │   │   └── readme.tx$
│   │       │   │   │   ├── ne2000/
│   │       │   │   │   │   ├── ne2000.os$
│   │       │   │   │   │   ├── protocol.ini
│   │       │   │   │   │   └── readme.tx$
│   │       │   │   │   └── ne3200/
│   │       │   │   │       ├── ne3200.os$
│   │       │   │   │       ├── protocol.ini
│   │       │   │   │       └── readme.tx$
│   │       │   │   ├── nif/
│   │       │   │   │   ├── am2100.nif
│   │       │   │   │   ├── cpqtok.nif
│   │       │   │   │   ├── depca.nif
│   │       │   │   │   ├── e20.nif
│   │       │   │   │   ├── e21.nif
│   │       │   │   │   ├── e30.nif
│   │       │   │   │   ├── e31.nif
│   │       │   │   │   ├── ed586.nif
│   │       │   │   │   ├── elnk.nif
│   │       │   │   │   ├── elnk16.nif
│   │       │   │   │   ├── elnkii.nif
│   │       │   │   │   ├── elnkmc.nif
│   │       │   │   │   ├── elnkpl.nif
│   │       │   │   │   ├── enet.nif
│   │       │   │   │   ├── es3210.nif
│   │       │   │   │   ├── ethiie.nif
│   │       │   │   │   ├── ethne.nif
│   │       │   │   │   ├── exp16.nif
│   │       │   │   │   ├── exp32.nif
│   │       │   │   │   ├── hplan.nif
│   │       │   │   │   ├── hplanb.nif
│   │       │   │   │   ├── hplane.nif
│   │       │   │   │   ├── hplanp.nif
│   │       │   │   │   ├── ibmbase.nif
│   │       │   │   │   ├── ibmbasea.nif
│   │       │   │   │   ├── ibmnet.nif
│   │       │   │   │   ├── ibmneta.nif
│   │       │   │   │   ├── ibmtok.nif
│   │       │   │   │   ├── inteltok.nif
│   │       │   │   │   ├── loopback.nif
│   │       │   │   │   ├── macevx.nif
│   │       │   │   │   ├── madge.nif
│   │       │   │   │   ├── mlm.nif
│   │       │   │   │   ├── msarc.nif
│   │       │   │   │   ├── ncc16.nif
│   │       │   │   │   ├── ncrtrn.nif
│   │       │   │   │   ├── ndis139.nif
│   │       │   │   │   ├── ne1000.nif
│   │       │   │   │   ├── ne2000.nif
│   │       │   │   │   ├── ne3200.nif
│   │       │   │   │   ├── ni5210.nif
│   │       │   │   │   ├── ni6510.nif
│   │       │   │   │   ├── ni9210.nif
│   │       │   │   │   ├── np_at.nif
│   │       │   │   │   ├── np_eisa.nif
│   │       │   │   │   ├── nsc2000.nif
│   │       │   │   │   ├── nseisa.nif
│   │       │   │   │   ├── olitok.nif
│   │       │   │   │   ├── p1990.nif
│   │       │   │   │   ├── pc04.nif
│   │       │   │   │   ├── pdiarc.nif
│   │       │   │   │   ├── pdieth.nif
│   │       │   │   │   ├── pdiwav.nif
│   │       │   │   │   ├── pro4.nif
│   │       │   │   │   ├── rce_16.nif
│   │       │   │   │   ├── rce_8.nif
│   │       │   │   │   ├── readme.tx$
│   │       │   │   │   ├── rmateth.nif
│   │       │   │   │   ├── rmmceth.nif
│   │       │   │   │   ├── rtr16lm.nif
│   │       │   │   │   ├── smc3016.nif
│   │       │   │   │   ├── smc_arc.nif
│   │       │   │   │   ├── smceth.nif
│   │       │   │   │   ├── spider.nif
│   │       │   │   │   ├── t20.nif
│   │       │   │   │   ├── t30.nif
│   │       │   │   │   ├── tccarc.nif
│   │       │   │   │   ├── tcctok.nif
│   │       │   │   │   ├── tlnk.nif
│   │       │   │   │   ├── tndis.nif
│   │       │   │   │   ├── tokwd.nif
│   │       │   │   │   ├── tsbether.nif
│   │       │   │   │   ├── ubneipc.nif
│   │       │   │   │   ├── ubneips.nif
│   │       │   │   │   ├── ubneitp.nif
│   │       │   │   │   └── wavelan.nif
│   │       │   │   ├── protman/
│   │       │   │   │   ├── pro.ms$
│   │       │   │   │   ├── proh.ms$
│   │       │   │   │   ├── protchk.ex$
│   │       │   │   │   ├── protman.os$
│   │       │   │   │   └── protocol.ini
│   │       │   │   ├── protocol/
│   │       │   │   │   ├── loopback/
│   │       │   │   │   │   └── loopdrv.os$
│   │       │   │   │   ├── netbeui/
│   │       │   │   │   │   ├── netbeui.os$
│   │       │   │   │   │   └── protocol.ini
│   │       │   │   │   └── tcpip/
│   │       │   │   │       └── tcpip.xif
│   │       │   │   └── xif/
│   │       │   │       ├── netbeui.xif
│   │       │   │       └── readme.tx$
│   │       │   ├── netlib/
│   │       │   │   ├── aclapi.dl$
│   │       │   │   └── mailslot.dl$
│   │       │   ├── netprog/
│   │       │   │   ├── backacc.ex$
│   │       │   │   ├── disk02.sy$
│   │       │   │   ├── netcopy.ex$
│   │       │   │   ├── nifa.hl$
│   │       │   │   ├── nifc.hl$
│   │       │   │   ├── nifu.hl$
│   │       │   │   ├── orestacc.ex$
│   │       │   │   ├── portacc.ex$
│   │       │   │   └── restacc.ex$
│   │       │   └── local.ex$
│   │       └── disk4/
│   │           └── drivers/
│   │               ├── arcnet/
│   │               │   ├── msarc/
│   │               │   │   ├── msarc.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── smcarc/
│   │               │   │   ├── protocol.ini
│   │               │   │   └── smc_arc.os$
│   │               │   └── tccarc/
│   │               │       ├── protocol.ini
│   │               │       └── tccarc.os$
│   │               ├── baseband/
│   │               │   ├── ibmnet/
│   │               │   │   ├── ibmnet.os$
│   │               │   │   ├── protocol.ini
│   │               │   │   └── readme.tx$
│   │               │   └── ibmneta/
│   │               │       ├── ibmneta.os$
│   │               │       ├── protocol.ini
│   │               │       └── readme.tx$
│   │               ├── ethernet/
│   │               │   ├── am2100/
│   │               │   │   ├── am2100.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── cabltron/
│   │               │   │   ├── e20/
│   │               │   │   │   ├── e20ndis.os$
│   │               │   │   │   └── protocol.ini
│   │               │   │   ├── e21/
│   │               │   │   │   ├── e21ndis.os$
│   │               │   │   │   └── protocol.ini
│   │               │   │   ├── e30/
│   │               │   │   │   ├── e30ndis.os$
│   │               │   │   │   └── protocol.ini
│   │               │   │   └── e31/
│   │               │   │       ├── e31ndis.os$
│   │               │   │       └── protocol.ini
│   │               │   ├── depca/
│   │               │   │   ├── depca.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── dowty/
│   │               │   │   ├── pc04.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── ed586/
│   │               │   │   ├── ed586.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── elnk/
│   │               │   │   ├── elnk.os$
│   │               │   │   ├── protocol.ini
│   │               │   │   └── readme.tx$
│   │               │   ├── elnk16/
│   │               │   │   ├── elnk16.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── elnkii/
│   │               │   │   ├── elnkii.os$
│   │               │   │   ├── protocol.ini
│   │               │   │   └── readme.tx$
│   │               │   ├── elnkmc/
│   │               │   │   ├── elnkmc.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── elnkpl/
│   │               │   │   ├── elnkpl.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── enet/
│   │               │   │   ├── enet.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── es3210/
│   │               │   │   ├── es3210.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── ethiie/
│   │               │   │   ├── ethiie.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── ethne/
│   │               │   │   ├── ethne.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── exp16/
│   │               │   │   ├── exp16.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── hplan/
│   │               │   │   ├── hplan.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── hplanb/
│   │               │   │   ├── hplanb.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── hplane/
│   │               │   │   ├── hplane.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── hplanp/
│   │               │   │   ├── hplanp.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── macevx/
│   │               │   │   ├── macevx.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── mlm/
│   │               │   │   ├── i82593.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── ne2000/
│   │               │   │   ├── ne2000.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── ne3200/
│   │               │   │   └── protocol.ini
│   │               │   ├── ni5210/
│   │               │   │   ├── ni5210.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── ni6510/
│   │               │   │   ├── ni6510.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── ni9210/
│   │               │   │   ├── ni9210.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── puredata/
│   │               │   │   ├── pdieth.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── rce/
│   │               │   │   ├── rce_16/
│   │               │   │   │   └── protocol.ini
│   │               │   │   ├── rce_8/
│   │               │   │   │   └── protocol.ini
│   │               │   │   └── rce.os$
│   │               │   ├── rmlnk/
│   │               │   │   ├── protocol.ini
│   │               │   │   ├── rmateth.os$
│   │               │   │   └── rmmceth.os$
│   │               │   ├── smc3016/
│   │               │   │   ├── protocol.ini
│   │               │   │   └── smc3016.os$
│   │               │   ├── smceth/
│   │               │   │   ├── protocol.ini
│   │               │   │   └── smcmac.os$
│   │               │   ├── sonic/
│   │               │   │   ├── nseisa.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── spider/
│   │               │   │   ├── protocol.ini
│   │               │   │   └── spider.os$
│   │               │   ├── tndis/
│   │               │   │   ├── protocol.ini
│   │               │   │   └── tndis.os$
│   │               │   ├── tsbether/
│   │               │   │   ├── protocol.ini
│   │               │   │   └── tsbether.os$
│   │               │   ├── tulip/
│   │               │   │   ├── ncc16.os$
│   │               │   │   └── protocol.ini
│   │               │   ├── ubnei/
│   │               │   │   ├── pc/
│   │               │   │   │   └── protocol.ini
│   │               │   │   ├── ps/
│   │               │   │   │   └── protocol.ini
│   │               │   │   ├── tp/
│   │               │   │   │   └── protocol.ini
│   │               │   │   └── ubnei.os$
│   │               │   └── wavelan/
│   │               │       ├── ncr.os$
│   │               │       └── protocol.ini
│   │               ├── fddi/
│   │               │   └── npi/
│   │               │       ├── at/
│   │               │       │   ├── at_lm.os$
│   │               │       │   └── protocol.ini
│   │               │       └── eisa/
│   │               │           ├── eisa_lm.os$
│   │               │           └── protocol.ini
│   │               ├── protocol/
│   │               │   └── tcpip/
│   │               │       ├── addname.ex$
│   │               │       ├── hosts
│   │               │       ├── lmhosts
│   │               │       ├── nbdrv.os$
│   │               │       ├── networks
│   │               │       ├── nmapi.dl$
│   │               │       ├── nmdrv.os$
│   │               │       ├── ping.ex$
│   │               │       ├── protocol
│   │               │       ├── protocol.ini
│   │               │       ├── prxnbdrv.os$
│   │               │       ├── services
│   │               │       ├── sockdrv.os$
│   │               │       ├── startnb.ex$
│   │               │       ├── starttcp.ex$
│   │               │       ├── tcpdrv.os$
│   │               │       └── tcputils.ini
│   │               └── tokenrng/
│   │                   ├── cabltron/
│   │                   │   ├── t20/
│   │                   │   │   ├── protocol.ini
│   │                   │   │   └── t20ndis.os$
│   │                   │   └── t30/
│   │                   │       ├── protocol.ini
│   │                   │       └── t30ndis.os$
│   │                   ├── cpqtok/
│   │                   │   ├── cpqtok.os$
│   │                   │   ├── protocol.ini
│   │                   │   └── readme.tx$
│   │                   ├── ibmtok/
│   │                   │   ├── ibmtok.os$
│   │                   │   ├── protocol.ini
│   │                   │   └── readme.tx$
│   │                   ├── inteltok/
│   │                   │   ├── olitok.os$
│   │                   │   └── protocol.ini
│   │                   ├── irmatrac/
│   │                   │   ├── irmatr.os$
│   │                   │   └── protocol.ini
│   │                   ├── madge/
│   │                   │   ├── protocol.ini
│   │                   │   └── smartnd.os$
│   │                   ├── ncrtrn/
│   │                   │   ├── ncrtrn.os$
│   │                   │   ├── protocol.ini
│   │                   │   └── readme.tx$
│   │                   ├── ndis139/
│   │                   │   ├── ndis139.os$
│   │                   │   ├── prorapm.dw$
│   │                   │   └── protocol.ini
│   │                   ├── olitok/
│   │                   │   ├── olitok.os$
│   │                   │   └── protocol.ini
│   │                   ├── pro4/
│   │                   │   ├── pro4.os$
│   │                   │   └── protocol.ini
│   │                   ├── rtr16lm/
│   │                   │   ├── protocol.ini
│   │                   │   └── rtr16lm.os$
│   │                   ├── tcctok/
│   │                   │   ├── protocol.ini
│   │                   │   └── tcctok.os$
│   │                   ├── tlnk/
│   │                   │   ├── protocol.ini
│   │                   │   ├── readme.tx$
│   │                   │   └── tlnk.os$
│   │                   └── tokwd/
│   │                       ├── protocol.ini
│   │                       ├── readme.tx$
│   │                       └── tokwd.os$
│   ├── msclient/
│   │   ├── disks/
│   │   │   ├── disk1/
│   │   │   │   ├── am2100.do_
│   │   │   │   ├── comdev.in_
│   │   │   │   ├── depca.do_
│   │   │   │   ├── e20nd.do_
│   │   │   │   ├── e21nd.do_
│   │   │   │   ├── elnk.do_
│   │   │   │   ├── elnk16.do_
│   │   │   │   ├── elnk3.do_
│   │   │   │   ├── elnkii.do_
│   │   │   │   ├── elnkmc.do_
│   │   │   │   ├── elnkpl.do_
│   │   │   │   ├── exp16.do_
│   │   │   │   ├── expand.exe
│   │   │   │   ├── i82593.do_
│   │   │   │   ├── ibmtok.do_
│   │   │   │   ├── ifshlp.sy_
│   │   │   │   ├── lm21drv.up_
│   │   │   │   ├── msdlc.ex_
│   │   │   │   ├── ndis39xr.do_
│   │   │   │   ├── ndishlp.sy_
│   │   │   │   ├── ne1000.do_
│   │   │   │   ├── ne2000.do_
│   │   │   │   ├── net.ex_
│   │   │   │   ├── net.ms_
│   │   │   │   ├── netbind.com
│   │   │   │   ├── neth.ms_
│   │   │   │   ├── ni6510.do_
│   │   │   │   ├── nwlink.exe
│   │   │   │   ├── oemdlc.inf
│   │   │   │   ├── oemodi.in_
│   │   │   │   ├── oemras.in_
│   │   │   │   ├── oemtcpip.inf
│   │   │   │   ├── olitok.do_
│   │   │   │   ├── pe2ndis.do_
│   │   │   │   ├── pendis.do_
│   │   │   │   ├── pro4.do_
│   │   │   │   ├── prorapm.dw_
│   │   │   │   ├── protman.do_
│   │   │   │   ├── protman.ex_
│   │   │   │   ├── rascopy.ba_
│   │   │   │   ├── readme.txt
│   │   │   │   ├── setup.exe
│   │   │   │   ├── smc_arc.do_
│   │   │   │   ├── smcmac.do_
│   │   │   │   ├── strn.do_
│   │   │   │   ├── tlnk.do_
│   │   │   │   ├── wcnet.inf
│   │   │   │   ├── wcsetup.inf
│   │   │   │   ├── wcsys.ini
│   │   │   │   └── workgrp.sy_
│   │   │   └── disk2/
│   │   │       ├── addname.ex_
│   │   │       ├── dnr.ex_
│   │   │       ├── emsbfr.ex_
│   │   │       ├── hosts
│   │   │       ├── ipconfig.ex_
│   │   │       ├── lmhosts
│   │   │       ├── nemm.do_
│   │   │       ├── netbind.com
│   │   │       ├── networks
│   │   │       ├── nmtsr.ex_
│   │   │       ├── ping.ex_
│   │   │       ├── protocol
│   │   │       ├── services
│   │   │       ├── sockets.ex_
│   │   │       ├── tcpdrv.do_
│   │   │       ├── tcptsr.ex_
│   │   │       ├── tcputils.ini
│   │   │       ├── tinyrfc.ex_
│   │   │       ├── umb.co_
│   │   │       ├── vbapi.386
│   │   │       ├── vsockets.386
│   │   │       ├── win_sock.dl_
│   │   │       ├── winsock.dl_
│   │   │       ├── wsahdapp.ex_
│   │   │       └── wsockets.dl_
│   │   └── netsetup/
│   │       ├── addname.exe
│   │       ├── am2100.dos
│   │       ├── chklist.ms
│   │       ├── comdev.inf
│   │       ├── depca.dos
│   │       ├── dnr.exe
│   │       ├── e20nd.dos
│   │       ├── e21nd.dos
│   │       ├── elnk.dos
│   │       ├── elnk16.dos
│   │       ├── elnk3.dos
│   │       ├── elnkii.dos
│   │       ├── elnkmc.dos
│   │       ├── elnkpl.dos
│   │       ├── emm386.exe
│   │       ├── emsbfr.exe
│   │       ├── exp16.dos
│   │       ├── expand.exe
│   │       ├── himem.sys
│   │       ├── hosts
│   │       ├── i82593.dos
│   │       ├── ibmtok.dos
│   │       ├── ifshlp.sys
│   │       ├── ipconfig.exe
│   │       ├── lm21drv.upd
│   │       ├── lmhosts
│   │       ├── msdlc.exe
│   │       ├── ndis39xr.dos
│   │       ├── ndishlp.sys
│   │       ├── ne1000.dos
│   │       ├── ne2000.dos
│   │       ├── nemm.dos
│   │       ├── net.exe
│   │       ├── net.msg
│   │       ├── netbind.com
│   │       ├── neth.msg
│   │       ├── networks
│   │       ├── ni6510.dos
│   │       ├── nmtsr.exe
│   │       ├── nwlink.exe
│   │       ├── oemdlc.inf
│   │       ├── oemodi.inf
│   │       ├── oemras.inf
│   │       ├── oemtcpip.inf
│   │       ├── olitok.dos
│   │       ├── pe2ndis.dos
│   │       ├── pendis.dos
│   │       ├── ping.exe
│   │       ├── pro4.dos
│   │       ├── prorapm.dwn
│   │       ├── protman.dos
│   │       ├── protman.exe
│   │       ├── protocol
│   │       ├── rascopy.bat
│   │       ├── readme.txt
│   │       ├── services
│   │       ├── setup.exe
│   │       ├── setup.inf
│   │       ├── shares.pwl
│   │       ├── smc_arc.dos
│   │       ├── smcmac.dos
│   │       ├── sockets.exe
│   │       ├── strn.dos
│   │       ├── tcpdrv.86e
│   │       ├── tcpdrv.dos
│   │       ├── tcptsr.86e
│   │       ├── tcptsr.exe
│   │       ├── tcputils.ini
│   │       ├── tinyrfc.exe
│   │       ├── tlnk.dos
│   │       ├── umb.com
│   │       ├── vbapi.386
│   │       ├── vsockets.386
│   │       ├── wcnet.inf
│   │       ├── wcsetup.inf
│   │       ├── wcsys.inf
│   │       ├── wcsys.ini
│   │       ├── wfwsys.cfg
│   │       ├── win_sock.dll
│   │       ├── winsock.dll
│   │       ├── workgrp.sys
│   │       ├── wsahdapp.exe
│   │       └── wsockets.dll
│   ├── ras/
│   │   ├── disks/
│   │   │   └── disk1/
│   │   │       ├── dos/
│   │   │       │   ├── drivers/
│   │   │       │   │   ├── async/
│   │   │       │   │   │   ├── asymac.do$
│   │   │       │   │   │   └── protocol.ini
│   │   │       │   │   ├── nif/
│   │   │       │   │   │   └── asy.nif
│   │   │       │   │   ├── protocol/
│   │   │       │   │   │   └── asybeui/
│   │   │       │   │   │       ├── asybeui.ex$
│   │   │       │   │   │       └── protocol.ini
│   │   │       │   │   └── xif/
│   │   │       │   │       └── asybeui.xif
│   │   │       │   └── netprog/
│   │   │       │       ├── protman.do$
│   │   │       │       ├── protman.ex$
│   │   │       │       ├── rasdial.ex$
│   │   │       │       ├── rashelp.ex$
│   │   │       │       ├── rasload.bat
│   │   │       │       ├── rasphone.ex$
│   │   │       │       ├── rasphone.hl$
│   │   │       │       ├── rasphone.ico
│   │   │       │       ├── vcommiod.ex$
│   │   │       │       ├── wantsr.ex$
│   │   │       │       └── wfwrasld.bat
│   │   │       ├── addicons.ex$
│   │   │       ├── addicons.ini
│   │   │       ├── connect.dat
│   │   │       ├── decomp.ex$
│   │   │       ├── lmrsetup.exe
│   │   │       ├── mcomp.inf
│   │   │       ├── modems.inf
│   │   │       ├── oemras.inf
│   │   │       ├── pad.inf
│   │   │       ├── rasconf.hl$
│   │   │       ├── rasdial.ms$
│   │   │       ├── rashelp.ms$
│   │   │       ├── rasphone.ms$
│   │   │       ├── setup.exe
│   │   │       ├── setup.inf
│   │   │       ├── setup.msg
│   │   │       ├── user_ref.txt
│   │   │       └── wfwsetup.exe
│   │   └── netsetup/
│   │       ├── dos/
│   │       │   ├── drivers/
│   │       │   │   ├── async/
│   │       │   │   │   ├── asymac.dos
│   │       │   │   │   └── protocol.ini
│   │       │   │   ├── nif/
│   │       │   │   │   └── asy.nif
│   │       │   │   ├── protocol/
│   │       │   │   │   └── asybeui/
│   │       │   │   │       ├── asybeui.exe
│   │       │   │   │       └── protocol.ini
│   │       │   │   └── xif/
│   │       │   │       └── asybeui.xif
│   │       │   └── netprog/
│   │       │       ├── protman.dos
│   │       │       ├── protman.exe
│   │       │       ├── rasdial.exe
│   │       │       ├── rashelp.exe
│   │       │       ├── rasload.bat
│   │       │       ├── rasphone.exe
│   │       │       ├── rasphone.hlp
│   │       │       ├── rasphone.ico
│   │       │       ├── vcommiod.exe
│   │       │       ├── wantsr.exe
│   │       │       └── wfwrasld.bat
│   │       ├── addicons.exe
│   │       ├── addicons.ini
│   │       ├── connect.dat
│   │       ├── decomp.exe
│   │       ├── lmrsetup.exe
│   │       ├── mcomp.inf
│   │       ├── modems.inf
│   │       ├── oemras.inf
│   │       ├── pad.inf
│   │       ├── rasdial.msg
│   │       ├── rashelp.msg
│   │       ├── rasphone.msg
│   │       ├── setup.exe
│   │       ├── setup.inf
│   │       ├── setup.msg
│   │       ├── user_ref.txt
│   │       └── wfwsetup.exe
│   ├── srvtools/
│   │   └── win95/
│   │       ├── acledit.dll
│   │       ├── acledt32.cnt
│   │       ├── acledt32.hlp
│   │       ├── eventvwr.cnt
│   │       ├── eventvwr.exe
│   │       ├── eventvwr.hlp
│   │       ├── fpnw.cnt
│   │       ├── fpnw.hlp
│   │       ├── fpnwclnt.dll
│   │       ├── fpnwmgr.cpl
│   │       ├── netmsg.dll
│   │       ├── netui0.dll
│   │       ├── netui1.dll
│   │       ├── netui2.dll
│   │       ├── ntlanui.dll
│   │       ├── prtman.cnt
│   │       ├── prtman.hlp
│   │       ├── prtq32.dll
│   │       ├── radmin32.dll
│   │       ├── readme.txt
│   │       ├── rlocal32.dll
│   │       ├── rshx32.dll
│   │       ├── srvmgr.cnt
│   │       ├── srvmgr.exe
│   │       ├── srvmgr.hlp
│   │       ├── srvtools.cnt
│   │       ├── srvtools.hlp
│   │       ├── srvtools.inf
│   │       ├── usrmgr.cnt
│   │       ├── usrmgr.exe
│   │       └── usrmgr.hlp
│   ├── support/
│   │   └── readme.txt
│   ├── tcp32wfw/
│   │   ├── disks/
│   │   │   └── disk1/
│   │   │       ├── arp.exe
│   │   │       ├── ftp.exe
│   │   │       ├── hosts.sam
│   │   │       ├── ipconfig.exe
│   │   │       ├── license.txt
│   │   │       ├── lmhosts.sam
│   │   │       ├── mstcp32.def
│   │   │       ├── mtcpip32.hlp
│   │   │       ├── nbtstat.exe
│   │   │       ├── netstat.exe
│   │   │       ├── networks
│   │   │       ├── oemsetup.inf
│   │   │       ├── ping.exe
│   │   │       ├── protocol
│   │   │       ├── readme.txt
│   │   │       ├── route.exe
│   │   │       ├── services
│   │   │       ├── tcp32ui.dll
│   │   │       ├── telnet.exe
│   │   │       ├── telnet.hlp
│   │   │       ├── tracert.exe
│   │   │       ├── vdhcp.386
│   │   │       ├── vip.386
│   │   │       ├── vnbt.386
│   │   │       ├── vtcp.386
│   │   │       ├── vtdi.386
│   │   │       ├── vudp.386
│   │   │       ├── winsock.dll
│   │   │       ├── wsasrv.exe
│   │   │       ├── wsock.386
│   │   │       └── wstcp.386
│   │   └── netsetup/
│   │       ├── arp.exe
│   │       ├── ftp.exe
│   │       ├── hosts.sam
│   │       ├── ipconfig.exe
│   │       ├── license.txt
│   │       ├── lmhosts.sam
│   │       ├── mstcp32.def
│   │       ├── mtcpip32.hlp
│   │       ├── nbtstat.exe
│   │       ├── netstat.exe
│   │       ├── networks
│   │       ├── oemsetup.inf
│   │       ├── ping.exe
│   │       ├── protocol
│   │       ├── readme.txt
│   │       ├── route.exe
│   │       ├── services
│   │       ├── tcp32ui.dll
│   │       ├── telnet.exe
│   │       ├── telnet.hlp
│   │       ├── tracert.exe
│   │       ├── vdhcp.386
│   │       ├── vip.386
│   │       ├── vnbt.386
│   │       ├── vtcp.386
│   │       ├── vtdi.386
│   │       ├── vudp.386
│   │       ├── winsock.dll
│   │       ├── wsasrv.exe
│   │       ├── wsock.386
│   │       └── wstcp.386
│   ├── update.wfw/
│   │   ├── ndis.386
│   │   ├── net.exe
│   │   ├── net.msg
│   │   ├── netapi.dll
│   │   ├── nwnblink.386
│   │   ├── vdhcp.386
│   │   ├── vnbt.386
│   │   ├── vnetsup.386
│   │   ├── vredir.386
│   │   └── vserver.386
│   ├── win95/
│   │   └── netsetup/
│   │       ├── deltemp.com
│   │       ├── dossetup.bin
│   │       ├── extract.exe
│   │       ├── mini.cab
│   │       ├── precopy1.cab
│   │       ├── precopy2.cab
│   │       ├── readme.txt
│   │       ├── save32.com
│   │       ├── scandisk.exe
│   │       ├── scandisk.pif
│   │       ├── scanprog.exe
│   │       ├── setup.exe
│   │       ├── setup.txt
│   │       ├── smartdrv.exe
│   │       ├── suhelper.bin
│   │       ├── wb16off.exe
│   │       ├── win95_02.cab
│   │       ├── win95_03.cab
│   │       ├── win95_04.cab
│   │       ├── win95_05.cab
│   │       ├── win95_06.cab
│   │       ├── win95_07.cab
│   │       ├── win95_08.cab
│   │       ├── win95_09.cab
│   │       ├── win95_10.cab
│   │       ├── win95_11.cab
│   │       ├── win95_12.cab
│   │       ├── win95_13.cab
│   │       ├── win95_14.cab
│   │       ├── win95_15.cab
│   │       ├── win95_16.cab
│   │       ├── win95_17.cab
│   │       ├── winsetup.bin
│   │       └── xmsmmgr.exe
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── mapistub/
│   ├── fixmapi/
│   │   ├── fixmapi.c
│   │   ├── fixmapi.rc
│   │   ├── makefile
│   │   └── sources
│   ├── mapistub/
│   │   ├── chs/
│   │   │   ├── frmtbar.bmp
│   │   │   ├── mapi.dlg
│   │   │   └── smnote.dlg
│   │   ├── cht/
│   │   │   ├── frmtbar.bmp
│   │   │   ├── mapi.dlg
│   │   │   └── smnote.dlg
│   │   ├── frn/
│   │   │   ├── frmtbar.bmp
│   │   │   ├── mapi.dlg
│   │   │   └── smnote.dlg
│   │   ├── ger/
│   │   │   ├── frmtbar.bmp
│   │   │   ├── mapi.dlg
│   │   │   └── smnote.dlg
│   │   ├── jpn/
│   │   │   ├── frmtbar.bmp
│   │   │   ├── mapi.dlg
│   │   │   └── smnote.dlg
│   │   ├── kor/
│   │   │   ├── frmtbar.bmp
│   │   │   ├── mapi.dlg
│   │   │   └── smnote.dlg
│   │   ├── usa/
│   │   │   ├── frmtbar.bmp
│   │   │   ├── mapi.dlg
│   │   │   └── smnote.dlg
│   │   ├── _glheap.h
│   │   ├── _mapiexp.h
│   │   ├── _mapiu.h
│   │   ├── _smerror.h
│   │   ├── _spooler.h
│   │   ├── _vbmapi.h
│   │   ├── client.h
│   │   ├── graphic.bmp
│   │   ├── makefile
│   │   ├── mapi.src
│   │   ├── mapi32.cpp
│   │   ├── mapidefs.h
│   │   ├── mapinls.h
│   │   ├── mapiperf.h
│   │   ├── mapistub.rc
│   │   ├── mapistub.rcv
│   │   ├── mapix.rc
│   │   ├── mapixrc.h
│   │   ├── msmail.ico
│   │   ├── msvalidp.h
│   │   ├── nonerror.rc
│   │   ├── profspi.h
│   │   ├── send.ico
│   │   ├── senddn.bmp
│   │   ├── sendup.bmp
│   │   ├── setup.ini
│   │   ├── smabout.bmp
│   │   ├── sources
│   │   ├── structs.h
│   │   ├── tnefatt.ico
│   │   ├── unkobj.h
│   │   └── xcmc.h
│   └── dirs
├── miscdocuments/
│   ├── common/
│   │   ├── docs/
│   │   │   ├── amipro.sam
│   │   │   ├── att.ht
│   │   │   ├── cis.ht
│   │   │   ├── eula.txt
│   │   │   ├── excel.xls
│   │   │   ├── excel4.xls
│   │   │   ├── hilgbbs.ht
│   │   │   ├── lotus.wk4
│   │   │   ├── mci.ht
│   │   │   ├── msbbs.ht
│   │   │   ├── oemeula.txt
│   │   │   ├── powerpnt.ppt
│   │   │   ├── presenta.shw
│   │   │   ├── quattro.wb2
│   │   │   ├── rsaci.rat
│   │   │   ├── setupacc.txt
│   │   │   ├── sysdiff.inf
│   │   │   ├── unattend.txt
│   │   │   ├── winword.doc
│   │   │   ├── winword2.doc
│   │   │   ├── wordpfct.wpd
│   │   │   └── wordpfct.wpg
│   │   ├── makefile
│   │   └── sources
│   ├── eulas/
│   │   ├── dtconly/
│   │   │   ├── export/
│   │   │   │   ├── eula.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── oemeula.txt
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── entonly/
│   │   │   ├── export/
│   │   │   │   ├── eula.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── oemeula.txt
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── srvonly/
│   │   │   ├── export/
│   │   │   │   ├── eula.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── oemeula.txt
│   │   │   │   └── sources
│   │   │   ├── noexport/
│   │   │   │   ├── eula.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── oemeula.txt
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── xpsp1/
│   │   │   ├── export/
│   │   │   │   ├── common/
│   │   │   │   │   ├── hompro_std.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── standalone/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── upd_std.txt
│   │   │   │   └── dirs
│   │   │   ├── dirs
│   │   │   └── placefil.txt
│   │   └── dirs
│   └── dirs
├── msasn1/
│   ├── berdecod.c
│   ├── berencod.c
│   ├── bit.c
│   ├── char.c
│   ├── cintern.c
│   ├── cintern.h
│   ├── compare.c
│   ├── ident.c
│   ├── intx.c
│   ├── libasn1.h
│   ├── makefile
│   ├── ms_core.c
│   ├── ms_per.c
│   ├── ms_ut.c
│   ├── ms_ut.h
│   ├── ms_utf8.c
│   ├── msasn1.def
│   ├── msasn1.rc
│   ├── nm_ber.c
│   ├── perdecod.c
│   ├── perencod.c
│   ├── perfn.c
│   ├── precomp.h
│   ├── sources
│   └── types.c
├── netmeeting/
│   ├── as/
│   │   ├── as16/
│   │   │   ├── as16.h
│   │   │   ├── asthkls.asm
│   │   │   ├── ba.c
│   │   │   ├── cm.c
│   │   │   ├── com.c
│   │   │   ├── globals.c
│   │   │   ├── globals.h
│   │   │   ├── het.c
│   │   │   ├── im.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nmaswin.def
│   │   │   ├── nmaswin.rc
│   │   │   ├── oa.c
│   │   │   ├── oe.c
│   │   │   ├── osi.c
│   │   │   ├── sbc.c
│   │   │   ├── shm.c
│   │   │   ├── sources
│   │   │   ├── ssi.c
│   │   │   ├── trc.c
│   │   │   ├── ut.asm
│   │   │   └── winddi.h
│   │   ├── cpi32/
│   │   │   ├── res/
│   │   │   │   ├── back.ico
│   │   │   │   ├── desktop.ico
│   │   │   │   ├── obscure.bmp
│   │   │   │   ├── whatch32.bmp
│   │   │   │   └── wshareap.ico
│   │   │   ├── al.cpp
│   │   │   ├── asmaster.cpp
│   │   │   ├── awc.cpp
│   │   │   ├── ba.cpp
│   │   │   ├── bcd.cpp
│   │   │   ├── ch.cpp
│   │   │   ├── cm.cpp
│   │   │   ├── cmg.cpp
│   │   │   ├── control.cpp
│   │   │   ├── cpc.cpp
│   │   │   ├── cpi32dll.cpp
│   │   │   ├── dcs.cpp
│   │   │   ├── fh.cpp
│   │   │   ├── gdc.cpp
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── host.cpp
│   │   │   ├── im.cpp
│   │   │   ├── makefile
│   │   │   ├── mgc.cpp
│   │   │   ├── nmas.def
│   │   │   ├── nmas.rc
│   │   │   ├── oa.cpp
│   │   │   ├── od.cpp
│   │   │   ├── od2.cpp
│   │   │   ├── oe.cpp
│   │   │   ├── oe2.cpp
│   │   │   ├── om.cpp
│   │   │   ├── pm.cpp
│   │   │   ├── precomp.h
│   │   │   ├── rbc.cpp
│   │   │   ├── s20.cpp
│   │   │   ├── sbc.cpp
│   │   │   ├── sc.cpp
│   │   │   ├── sch.cpp
│   │   │   ├── sdg.cpp
│   │   │   ├── sdp.cpp
│   │   │   ├── shm.cpp
│   │   │   ├── sources
│   │   │   ├── ssi.cpp
│   │   │   ├── swl.cpp
│   │   │   ├── up.cpp
│   │   │   ├── usr.cpp
│   │   │   ├── ut.cpp
│   │   │   ├── view.cpp
│   │   │   └── wb.cpp
│   │   ├── cpi32.95/
│   │   │   ├── i386/
│   │   │   │   └── asthkls.asm
│   │   │   ├── cpi32dll.cpp
│   │   │   ├── global95.cpp
│   │   │   ├── global95.h
│   │   │   ├── im.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nmas.rc
│   │   │   ├── osi.cpp
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── cpi32.nt/
│   │   │   ├── cpi32dll.cpp
│   │   │   ├── globalnt.cpp
│   │   │   ├── globalnt.h
│   │   │   ├── im.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nmas.rc
│   │   │   ├── osi.cpp
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── dd/
│   │   │   ├── ba.c
│   │   │   ├── cm.c
│   │   │   ├── com.c
│   │   │   ├── disp.def
│   │   │   ├── disp.rc
│   │   │   ├── globals.c
│   │   │   ├── globals.h
│   │   │   ├── het.c
│   │   │   ├── makefile
│   │   │   ├── oa.c
│   │   │   ├── oe.c
│   │   │   ├── osi.c
│   │   │   ├── precomp.h
│   │   │   ├── sbc.c
│   │   │   ├── shm.c
│   │   │   ├── sources
│   │   │   ├── ssi.c
│   │   │   └── trc.c
│   │   ├── h/
│   │   │   ├── acpi.h
│   │   │   ├── al.h
│   │   │   ├── as.h
│   │   │   ├── asmaster.h
│   │   │   ├── ast120.h
│   │   │   ├── awc.h
│   │   │   ├── ba.h
│   │   │   ├── bcd.h
│   │   │   ├── bmc.h
│   │   │   ├── ch.h
│   │   │   ├── cm.h
│   │   │   ├── control.h
│   │   │   ├── datainit.h
│   │   │   ├── dbgzones.h
│   │   │   ├── dcg.h
│   │   │   ├── dcs.h
│   │   │   ├── drvdbg.h
│   │   │   ├── fh.h
│   │   │   ├── gdc.h
│   │   │   ├── host.h
│   │   │   ├── im.h
│   │   │   ├── ndcgver.h
│   │   │   ├── oa.h
│   │   │   ├── od.h
│   │   │   ├── oe.h
│   │   │   ├── oe2.h
│   │   │   ├── om.h
│   │   │   ├── osi.h
│   │   │   ├── pm.h
│   │   │   ├── rbc.h
│   │   │   ├── resource.h
│   │   │   ├── s20.h
│   │   │   ├── sbc.h
│   │   │   ├── sc.h
│   │   │   ├── sch.h
│   │   │   ├── shm.h
│   │   │   ├── ssi.h
│   │   │   ├── swl.h
│   │   │   ├── t_share.h
│   │   │   ├── usr.h
│   │   │   ├── ut.h
│   │   │   ├── view.h
│   │   │   └── wb.hpp
│   │   ├── hook/
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── het.cpp
│   │   │   ├── hook.def
│   │   │   ├── hook.rc
│   │   │   ├── im.cpp
│   │   │   ├── makefile
│   │   │   ├── osi.cpp
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── thk/
│   │   │   ├── asthk.h
│   │   │   ├── asthkls.inc
│   │   │   ├── asthkls.thk
│   │   │   ├── aswin.typ
│   │   │   └── fltthk.inc
│   │   ├── ascom.inc
│   │   ├── common.inc
│   │   └── dirs
│   ├── av/
│   │   ├── callcont/
│   │   │   ├── api.h
│   │   │   ├── api_debu.c
│   │   │   ├── api_debu.x
│   │   │   ├── api_dwn.c
│   │   │   ├── api_up.c
│   │   │   ├── api_util.c
│   │   │   ├── api_util.x
│   │   │   ├── api_vers.h
│   │   │   ├── av_asn1.h
│   │   │   ├── callcon2.c
│   │   │   ├── callcont.c
│   │   │   ├── callcont.def
│   │   │   ├── callcont.h
│   │   │   ├── callman.c
│   │   │   ├── callman.h
│   │   │   ├── callman2.h
│   │   │   ├── ccerror.h
│   │   │   ├── cclock.h
│   │   │   ├── ccmain.h
│   │   │   ├── ccutils.c
│   │   │   ├── ccutils.h
│   │   │   ├── chanman.c
│   │   │   ├── chanman.h
│   │   │   ├── coder.cpp
│   │   │   ├── coder.hpp
│   │   │   ├── common.x
│   │   │   ├── confman.c
│   │   │   ├── confman.h
│   │   │   ├── cpls.h
│   │   │   ├── dcall.cpp
│   │   │   ├── dcall.h
│   │   │   ├── debug.cpp
│   │   │   ├── dgkiexp.h
│   │   │   ├── dgkiext.h
│   │   │   ├── dgkilit.h
│   │   │   ├── dgkiprot.h
│   │   │   ├── discover.cpp
│   │   │   ├── dspider.h
│   │   │   ├── fsm.c
│   │   │   ├── fsmapi.c
│   │   │   ├── fsmexpor.h
│   │   │   ├── fsminit.c
│   │   │   ├── gatekpr.cpp
│   │   │   ├── gatekpr.h
│   │   │   ├── geth225.cmd
│   │   │   ├── geth245.cmd
│   │   │   ├── gk_asn1.h
│   │   │   ├── gkerror.h
│   │   │   ├── gki.cpp
│   │   │   ├── gkiadm.cpp
│   │   │   ├── gkibw.cpp
│   │   │   ├── gkicom.h
│   │   │   ├── gkideng.cpp
│   │   │   ├── gkierror.h
│   │   │   ├── gkiexp.h
│   │   │   ├── gkiloc.cpp
│   │   │   ├── gkiman.c
│   │   │   ├── gkiman.h
│   │   │   ├── gkireg.cpp
│   │   │   ├── gkiunreg.cpp
│   │   │   ├── gkreg.cpp
│   │   │   ├── gkreg.h
│   │   │   ├── gksocket.cpp
│   │   │   ├── gksocket.h
│   │   │   ├── h225asn.c
│   │   │   ├── h225asn.h
│   │   │   ├── h225asnv2.asn
│   │   │   ├── h235v1.asn
│   │   │   ├── h245.asn
│   │   │   ├── h245_sr.c
│   │   │   ├── h245api.h
│   │   │   ├── h245asn.c
│   │   │   ├── h245asn.h
│   │   │   ├── h245asn1.h
│   │   │   ├── h245asnv3.h
│   │   │   ├── h245com.h
│   │   │   ├── h245deb.c
│   │   │   ├── h245deb.x
│   │   │   ├── h245fsm.h
│   │   │   ├── h245init.c
│   │   │   ├── h245init.x
│   │   │   ├── h245main.c
│   │   │   ├── h245man.c
│   │   │   ├── h245man.h
│   │   │   ├── h245pdu.c
│   │   │   ├── h245plog.h
│   │   │   ├── h245recv.c
│   │   │   ├── h245send.c
│   │   │   ├── h245sys.c
│   │   │   ├── h245sys.x
│   │   │   ├── h245ws.cpp
│   │   │   ├── h245ws.h
│   │   │   ├── h245wsrx.cpp
│   │   │   ├── h245wstx.cpp
│   │   │   ├── hangman.c
│   │   │   ├── hangman.h
│   │   │   ├── hcall.cpp
│   │   │   ├── hcall.h
│   │   │   ├── hlisten.c
│   │   │   ├── hlisten.h
│   │   │   ├── hwsdebug.c
│   │   │   ├── interop.cpp
│   │   │   ├── interop.h
│   │   │   ├── linkapi.h
│   │   │   ├── listman.c
│   │   │   ├── listman.h
│   │   │   ├── makefile
│   │   │   ├── mlse.c
│   │   │   ├── mlse.h
│   │   │   ├── mrse.c
│   │   │   ├── mrse.h
│   │   │   ├── mstrslv.c
│   │   │   ├── mstrslv.h
│   │   │   ├── muxentry.c
│   │   │   ├── muxentry.h
│   │   │   ├── openb.c
│   │   │   ├── openb.h
│   │   │   ├── openu.c
│   │   │   ├── openu.h
│   │   │   ├── pdu.c
│   │   │   ├── pdu.x
│   │   │   ├── pduparse.c
│   │   │   ├── port32.h
│   │   │   ├── postrecv.cpp
│   │   │   ├── precomp.h
│   │   │   ├── protocol.h
│   │   │   ├── q931.c
│   │   │   ├── q931.h
│   │   │   ├── q931asn1.h
│   │   │   ├── q931man.c
│   │   │   ├── q931man.h
│   │   │   ├── q931pdu.c
│   │   │   ├── q931pdu.h
│   │   │   ├── q931plog.h
│   │   │   ├── queue.c
│   │   │   ├── queue.h
│   │   │   ├── rasplog.h
│   │   │   ├── retry.cpp
│   │   │   ├── rmese.c
│   │   │   ├── rmese.h
│   │   │   ├── rqstcls.c
│   │   │   ├── rqstcls.h
│   │   │   ├── rtdse.c
│   │   │   ├── rtdse.h
│   │   │   ├── sendrcv.x
│   │   │   ├── sources
│   │   │   ├── sr_api.h
│   │   │   ├── termcap.c
│   │   │   ├── termcap.h
│   │   │   ├── tstable.h
│   │   │   ├── userman.c
│   │   │   ├── userman.h
│   │   │   ├── utils.c
│   │   │   ├── utils.h
│   │   │   └── ver.rc
│   │   ├── codecs/
│   │   │   ├── dec/
│   │   │   │   ├── dech261/
│   │   │   │   │   ├── ac3.h
│   │   │   │   │   ├── audio.c
│   │   │   │   │   ├── avi.h
│   │   │   │   │   ├── buffer.c
│   │   │   │   │   ├── cdd6.c
│   │   │   │   │   ├── cdenc.c
│   │   │   │   │   ├── compress.c
│   │   │   │   │   ├── dech261.def
│   │   │   │   │   ├── dech26x.h
│   │   │   │   │   ├── decomp.c
│   │   │   │   │   ├── delta.cmd
│   │   │   │   │   ├── delta.txt
│   │   │   │   │   ├── dispatch.c
│   │   │   │   │   ├── h261.h
│   │   │   │   │   ├── h263.h
│   │   │   │   │   ├── h26x.c
│   │   │   │   │   ├── h26x.rc
│   │   │   │   │   ├── h26x_int.h
│   │   │   │   │   ├── huffman.c
│   │   │   │   │   ├── idct.c
│   │   │   │   │   ├── idct_scl.c
│   │   │   │   │   ├── init.c
│   │   │   │   │   ├── jpeg.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mapping.txt
│   │   │   │   │   ├── marker.c
│   │   │   │   │   ├── me2.c
│   │   │   │   │   ├── mpeg.h
│   │   │   │   │   ├── param.c
│   │   │   │   │   ├── proto.h
│   │   │   │   │   ├── render.c
│   │   │   │   │   ├── sa.h
│   │   │   │   │   ├── sa_api.c
│   │   │   │   │   ├── sa_intrn.h
│   │   │   │   │   ├── sa_proto.h
│   │   │   │   │   ├── sc.h
│   │   │   │   │   ├── sc_buf.c
│   │   │   │   │   ├── sc_conv.c
│   │   │   │   │   ├── sc_conv.h
│   │   │   │   │   ├── sc_dct.c
│   │   │   │   │   ├── sc_err.c
│   │   │   │   │   ├── sc_err.h
│   │   │   │   │   ├── sc_file.c
│   │   │   │   │   ├── sc_mem.c
│   │   │   │   │   ├── scon.h
│   │   │   │   │   ├── scon_api.c
│   │   │   │   │   ├── scon_int.h
│   │   │   │   │   ├── scon_vid.c
│   │   │   │   │   ├── slib.h
│   │   │   │   │   ├── slib_api.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sources.lfn
│   │   │   │   │   ├── sv.h
│   │   │   │   │   ├── sv_api.c
│   │   │   │   │   ├── sv_h261.h
│   │   │   │   │   ├── sv_intrn.h
│   │   │   │   │   ├── sv_proto.h
│   │   │   │   │   ├── video.c
│   │   │   │   │   └── yuv2rgb.c
│   │   │   │   ├── dech263/
│   │   │   │   │   ├── ac3.h
│   │   │   │   │   ├── audio.c
│   │   │   │   │   ├── avi.h
│   │   │   │   │   ├── buffer.c
│   │   │   │   │   ├── common.c
│   │   │   │   │   ├── dct.c
│   │   │   │   │   ├── dech263.def
│   │   │   │   │   ├── dech26x.h
│   │   │   │   │   ├── decode.c
│   │   │   │   │   ├── delta.cmd
│   │   │   │   │   ├── delta.txt
│   │   │   │   │   ├── dispatch.c
│   │   │   │   │   ├── edge.c
│   │   │   │   │   ├── encode.c
│   │   │   │   │   ├── getblk.c
│   │   │   │   │   ├── gethdr.c
│   │   │   │   │   ├── getpic.c
│   │   │   │   │   ├── getvlc.c
│   │   │   │   │   ├── h261.h
│   │   │   │   │   ├── h263.h
│   │   │   │   │   ├── h26x.c
│   │   │   │   │   ├── h26x.rc
│   │   │   │   │   ├── h26x_int.h
│   │   │   │   │   ├── idct.c
│   │   │   │   │   ├── idct_scl.c
│   │   │   │   │   ├── jpeg.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mapping.txt
│   │   │   │   │   ├── me1.c
│   │   │   │   │   ├── me2.c
│   │   │   │   │   ├── me3.c
│   │   │   │   │   ├── me4.c
│   │   │   │   │   ├── morph.c
│   │   │   │   │   ├── motion.c
│   │   │   │   │   ├── mpeg.h
│   │   │   │   │   ├── mres.c
│   │   │   │   │   ├── param.c
│   │   │   │   │   ├── perr.h
│   │   │   │   │   ├── pred.c
│   │   │   │   │   ├── proto.h
│   │   │   │   │   ├── putbits.c
│   │   │   │   │   ├── quant.c
│   │   │   │   │   ├── ratectrl.c
│   │   │   │   │   ├── recon.c
│   │   │   │   │   ├── render.c
│   │   │   │   │   ├── sa.h
│   │   │   │   │   ├── sa_api.c
│   │   │   │   │   ├── sa_intrn.h
│   │   │   │   │   ├── sa_proto.h
│   │   │   │   │   ├── sac.c
│   │   │   │   │   ├── sc.h
│   │   │   │   │   ├── sc_buf.c
│   │   │   │   │   ├── sc_conv.c
│   │   │   │   │   ├── sc_conv.h
│   │   │   │   │   ├── sc_dct.c
│   │   │   │   │   ├── sc_err.c
│   │   │   │   │   ├── sc_err.h
│   │   │   │   │   ├── sc_file.c
│   │   │   │   │   ├── sc_mem.c
│   │   │   │   │   ├── scon.h
│   │   │   │   │   ├── scon_api.c
│   │   │   │   │   ├── scon_int.h
│   │   │   │   │   ├── scon_vid.c
│   │   │   │   │   ├── slib.h
│   │   │   │   │   ├── slib_api.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sources.lfn
│   │   │   │   │   ├── sv.h
│   │   │   │   │   ├── sv_api.c
│   │   │   │   │   ├── sv_h263.h
│   │   │   │   │   ├── sv_intrn.h
│   │   │   │   │   ├── sv_proto.h
│   │   │   │   │   ├── video.c
│   │   │   │   │   └── yuv2rgb.c
│   │   │   │   └── dirs
│   │   │   ├── intel/
│   │   │   │   ├── g723/
│   │   │   │   │   ├── 11to8.c
│   │   │   │   │   ├── 8to11.c
│   │   │   │   │   ├── cb53.c
│   │   │   │   │   ├── cb53mmx.c
│   │   │   │   │   ├── cb63.c
│   │   │   │   │   ├── changes.txt
│   │   │   │   │   ├── coder.c
│   │   │   │   │   ├── coder.h
│   │   │   │   │   ├── cst_lbc.h
│   │   │   │   │   ├── ctiming.h
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── decod.c
│   │   │   │   │   ├── decod.h
│   │   │   │   │   ├── exc_lbc.c
│   │   │   │   │   ├── exc_lbc.h
│   │   │   │   │   ├── g723.c
│   │   │   │   │   ├── g723.def
│   │   │   │   │   ├── g723.h
│   │   │   │   │   ├── g723.rc
│   │   │   │   │   ├── isrg.h
│   │   │   │   │   ├── lpc.c
│   │   │   │   │   ├── lpc.h
│   │   │   │   │   ├── lsp.c
│   │   │   │   │   ├── lsp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mmxutil.c
│   │   │   │   │   ├── mmxutil.h
│   │   │   │   │   ├── opt.h
│   │   │   │   │   ├── sdstruct.h
│   │   │   │   │   ├── sdstuff.c
│   │   │   │   │   ├── sdstuff.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tab_lbc.c
│   │   │   │   │   ├── tab_lbc.h
│   │   │   │   │   ├── tabl_ns.c
│   │   │   │   │   ├── tabl_ns.h
│   │   │   │   │   ├── timer.h
│   │   │   │   │   ├── typedef.h
│   │   │   │   │   ├── util_lbc.c
│   │   │   │   │   ├── util_lbc.h
│   │   │   │   │   ├── verinfo.h
│   │   │   │   │   └── verinfo.ver
│   │   │   │   ├── h261/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── adjpels.asm
│   │   │   │   │   │   ├── ccinst.inc
│   │   │   │   │   │   ├── cx1209.asm
│   │   │   │   │   │   ├── cx512161.asm
│   │   │   │   │   │   ├── cx512162.asm
│   │   │   │   │   │   ├── cx512241.asm
│   │   │   │   │   │   ├── cx512242.asm
│   │   │   │   │   │   ├── cx512321.asm
│   │   │   │   │   │   ├── cx512322.asm
│   │   │   │   │   │   ├── cx51281.asm
│   │   │   │   │   │   ├── cx51282.asm
│   │   │   │   │   │   ├── cx5128a1.asm
│   │   │   │   │   │   ├── cx5128a2.asm
│   │   │   │   │   │   ├── cx512y2.asm
│   │   │   │   │   │   ├── cx512yuv.asm
│   │   │   │   │   │   ├── d1slf.asm
│   │   │   │   │   │   ├── decconst.inc
│   │   │   │   │   │   ├── dx5frmcp.asm
│   │   │   │   │   │   ├── e15uvslf.asm
│   │   │   │   │   │   ├── e15vlc.asm
│   │   │   │   │   │   ├── e3dctc.inc
│   │   │   │   │   │   ├── e3inst.inc
│   │   │   │   │   │   ├── e3mbad.inc
│   │   │   │   │   │   ├── ex5fdct.asm
│   │   │   │   │   │   ├── ex5me.asm
│   │   │   │   │   │   ├── ex5qrle.asm
│   │   │   │   │   │   ├── locals.inc
│   │   │   │   │   │   ├── memmodel.inc
│   │   │   │   │   │   └── yuv12enc.asm
│   │   │   │   │   ├── c1q_32.def
│   │   │   │   │   ├── c1rtp.cpp
│   │   │   │   │   ├── c1rtp.h
│   │   │   │   │   ├── ccodecid.h
│   │   │   │   │   ├── ccustmsg.h
│   │   │   │   │   ├── cdialogs.cpp
│   │   │   │   │   ├── cdialogs.h
│   │   │   │   │   ├── cdrvbase.cpp
│   │   │   │   │   ├── cdrvcom.h
│   │   │   │   │   ├── cdrvdefs.h
│   │   │   │   │   ├── cdrvproc.cpp
│   │   │   │   │   ├── cldebug.cpp
│   │   │   │   │   ├── cldebug.h
│   │   │   │   │   ├── cproto.h
│   │   │   │   │   ├── cq_h26x.rc
│   │   │   │   │   ├── cresourc.h
│   │   │   │   │   ├── ctypedef.h
│   │   │   │   │   ├── cversion.h
│   │   │   │   │   ├── d1addsp.cpp
│   │   │   │   │   ├── d1bef.cpp
│   │   │   │   │   ├── d1blkadd.cpp
│   │   │   │   │   ├── d1blkcpy.cpp
│   │   │   │   │   ├── d1bvriq.cpp
│   │   │   │   │   ├── d1color.cpp
│   │   │   │   │   ├── d1coltbl.cpp
│   │   │   │   │   ├── d1coltbl.h
│   │   │   │   │   ├── d1const.h
│   │   │   │   │   ├── d1cpysp.cpp
│   │   │   │   │   ├── d1dec.cpp
│   │   │   │   │   ├── d1dec.h
│   │   │   │   │   ├── d1fm.h
│   │   │   │   │   ├── d1gob.cpp
│   │   │   │   │   ├── d1gob.h
│   │   │   │   │   ├── d1idct.cpp
│   │   │   │   │   ├── d1idctab.cpp
│   │   │   │   │   ├── d1mblk.cpp
│   │   │   │   │   ├── d1mblk.h
│   │   │   │   │   ├── d1picchk.cpp
│   │   │   │   │   ├── d1pict.cpp
│   │   │   │   │   ├── d1pict.h
│   │   │   │   │   ├── d1rtp.cpp
│   │   │   │   │   ├── d1rtp.h
│   │   │   │   │   ├── d1tables.cpp
│   │   │   │   │   ├── d1tables.h
│   │   │   │   │   ├── d3bvriq.h
│   │   │   │   │   ├── d3idct.h
│   │   │   │   │   ├── dxbase.cpp
│   │   │   │   │   ├── dxcolori.h
│   │   │   │   │   ├── dxctrls.cpp
│   │   │   │   │   ├── dxgetbit.cpp
│   │   │   │   │   ├── dxgetbit.h
│   │   │   │   │   ├── dxpal.cpp
│   │   │   │   │   ├── e1enc.cpp
│   │   │   │   │   ├── e1enc.h
│   │   │   │   │   ├── e1mbenc.cpp
│   │   │   │   │   ├── e1rtp.cpp
│   │   │   │   │   ├── e1rtp.h
│   │   │   │   │   ├── e1stat.cpp
│   │   │   │   │   ├── e1stat.h
│   │   │   │   │   ├── e1vlc.h
│   │   │   │   │   ├── exbase.cpp
│   │   │   │   │   ├── exbitsio.cpp
│   │   │   │   │   ├── exbrc.cpp
│   │   │   │   │   ├── exbrc.h
│   │   │   │   │   ├── excolcnv.cpp
│   │   │   │   │   ├── exutil.cpp
│   │   │   │   │   ├── exutil.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   └── sources
│   │   │   │   ├── h263/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── adjpels.asm
│   │   │   │   │   │   ├── ccinst.inc
│   │   │   │   │   │   ├── clocals.inc
│   │   │   │   │   │   ├── cmemmod.inc
│   │   │   │   │   │   ├── cx1209.asm
│   │   │   │   │   │   ├── cx512161.asm
│   │   │   │   │   │   ├── cx512162.asm
│   │   │   │   │   │   ├── cx512241.asm
│   │   │   │   │   │   ├── cx512242.asm
│   │   │   │   │   │   ├── cx51224z.asm
│   │   │   │   │   │   ├── cx512321.asm
│   │   │   │   │   │   ├── cx512322.asm
│   │   │   │   │   │   ├── cx51281.asm
│   │   │   │   │   │   ├── cx51282.asm
│   │   │   │   │   │   ├── cx5128a1.asm
│   │   │   │   │   │   ├── cx5128a2.asm
│   │   │   │   │   │   ├── cx512y2.asm
│   │   │   │   │   │   ├── cx512yuv.asm
│   │   │   │   │   │   ├── cxm12161.asm
│   │   │   │   │   │   ├── cxm12162.asm
│   │   │   │   │   │   ├── cxm12241.asm
│   │   │   │   │   │   ├── cxm12242.asm
│   │   │   │   │   │   ├── cxm12321.asm
│   │   │   │   │   │   ├── cxm12322.asm
│   │   │   │   │   │   ├── cxm1281.asm
│   │   │   │   │   │   ├── cxm1282.asm
│   │   │   │   │   │   ├── cxm12y2.asm
│   │   │   │   │   │   ├── d35bimot.asm
│   │   │   │   │   │   ├── d35obmc.asm
│   │   │   │   │   │   ├── d35xpand.asm
│   │   │   │   │   │   ├── d3madvpr.asm
│   │   │   │   │   │   ├── d3mbimot.asm
│   │   │   │   │   │   ├── d3mbkadd.asm
│   │   │   │   │   │   ├── d3mbvriq.asm
│   │   │   │   │   │   ├── d3mmc.asm
│   │   │   │   │   │   ├── decconst.inc
│   │   │   │   │   │   ├── dx5aspec.asm
│   │   │   │   │   │   ├── dx5cnvy.asm
│   │   │   │   │   │   ├── dx5frmcp.asm
│   │   │   │   │   │   ├── dxmidct.asm
│   │   │   │   │   │   ├── e35bme.asm
│   │   │   │   │   │   ├── e35vlc.asm
│   │   │   │   │   │   ├── e3dctc.inc
│   │   │   │   │   │   ├── e3inst.inc
│   │   │   │   │   │   ├── e3mbad.inc
│   │   │   │   │   │   ├── e3mbme.asm
│   │   │   │   │   │   ├── e3msig.asm
│   │   │   │   │   │   ├── ex5fdct.asm
│   │   │   │   │   │   ├── ex5me.asm
│   │   │   │   │   │   ├── ex5qrle.asm
│   │   │   │   │   │   ├── exedtq.inc
│   │   │   │   │   │   ├── exmfdct.asm
│   │   │   │   │   │   ├── exmme.asm
│   │   │   │   │   │   ├── exmqrle.asm
│   │   │   │   │   │   ├── iammx.inc
│   │   │   │   │   │   ├── locals.inc
│   │   │   │   │   │   ├── memmodel.inc
│   │   │   │   │   │   └── yuv12enc.asm
│   │   │   │   │   ├── c3_32.def
│   │   │   │   │   ├── c3rtp.cpp
│   │   │   │   │   ├── c3rtp.h
│   │   │   │   │   ├── c_h26x.rc
│   │   │   │   │   ├── ccodecid.h
│   │   │   │   │   ├── ccpuvsn.cpp
│   │   │   │   │   ├── ccpuvsn.h
│   │   │   │   │   ├── ccustmsg.h
│   │   │   │   │   ├── cdialogs.cpp
│   │   │   │   │   ├── cdialogs.h
│   │   │   │   │   ├── cdrvbase.cpp
│   │   │   │   │   ├── cdrvcom.h
│   │   │   │   │   ├── cdrvdefs.h
│   │   │   │   │   ├── cdrvproc.cpp
│   │   │   │   │   ├── cldebug.cpp
│   │   │   │   │   ├── cldebug.h
│   │   │   │   │   ├── counters.cpp
│   │   │   │   │   ├── counters.h
│   │   │   │   │   ├── cproto.h
│   │   │   │   │   ├── cresourc.h
│   │   │   │   │   ├── ctiming.h
│   │   │   │   │   ├── ctypedef.h
│   │   │   │   │   ├── cversion.h
│   │   │   │   │   ├── d3bef.cpp
│   │   │   │   │   ├── d3bvriq.cpp
│   │   │   │   │   ├── d3bvriq.h
│   │   │   │   │   ├── d3color.cpp
│   │   │   │   │   ├── d3coltbl.cpp
│   │   │   │   │   ├── d3coltbl.h
│   │   │   │   │   ├── d3const.h
│   │   │   │   │   ├── d3dec.cpp
│   │   │   │   │   ├── d3dec.h
│   │   │   │   │   ├── d3gob.cpp
│   │   │   │   │   ├── d3gob.h
│   │   │   │   │   ├── d3halfmc.cpp
│   │   │   │   │   ├── d3halfmc.h
│   │   │   │   │   ├── d3idct.cpp
│   │   │   │   │   ├── d3idct.h
│   │   │   │   │   ├── d3mblk.cpp
│   │   │   │   │   ├── d3mblk.h
│   │   │   │   │   ├── d3mvdec.cpp
│   │   │   │   │   ├── d3mvdec.h
│   │   │   │   │   ├── d3pict.cpp
│   │   │   │   │   ├── d3pict.h
│   │   │   │   │   ├── d3rtp.cpp
│   │   │   │   │   ├── d3rtp.h
│   │   │   │   │   ├── d3tables.cpp
│   │   │   │   │   ├── d3tables.h
│   │   │   │   │   ├── dxap.cpp
│   │   │   │   │   ├── dxap.h
│   │   │   │   │   ├── dxbase.cpp
│   │   │   │   │   ├── dxblkadd.cpp
│   │   │   │   │   ├── dxblkcpy.cpp
│   │   │   │   │   ├── dxcolori.h
│   │   │   │   │   ├── dxctrls.cpp
│   │   │   │   │   ├── dxfm.h
│   │   │   │   │   ├── dxgetbit.cpp
│   │   │   │   │   ├── dxgetbit.h
│   │   │   │   │   ├── dxidctab.cpp
│   │   │   │   │   ├── dxpal.cpp
│   │   │   │   │   ├── e3enc.cpp
│   │   │   │   │   ├── e3enc.h
│   │   │   │   │   ├── e3mbenc.cpp
│   │   │   │   │   ├── e3pcolor.cpp
│   │   │   │   │   ├── e3pcolor.h
│   │   │   │   │   ├── e3rgb16.cpp
│   │   │   │   │   ├── e3rgb24.cpp
│   │   │   │   │   ├── e3rgb32.cpp
│   │   │   │   │   ├── e3rgb4.cpp
│   │   │   │   │   ├── e3rgb8.cpp
│   │   │   │   │   ├── e3rtp.cpp
│   │   │   │   │   ├── e3rtp.h
│   │   │   │   │   ├── e3stat.cpp
│   │   │   │   │   ├── e3stat.h
│   │   │   │   │   ├── e3vlc.h
│   │   │   │   │   ├── e3ycrcb.cpp
│   │   │   │   │   ├── exbase.cpp
│   │   │   │   │   ├── exbitsio.cpp
│   │   │   │   │   ├── exbrc.cpp
│   │   │   │   │   ├── exbrc.h
│   │   │   │   │   ├── excolcnv.cpp
│   │   │   │   │   ├── flipuyvy.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── memmon.cpp
│   │   │   │   │   ├── memmon.h
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── lh/
│   │   │   │   ├── bib_32.c
│   │   │   │   ├── bib_32.h
│   │   │   │   ├── data.c
│   │   │   │   ├── data.h
│   │   │   │   ├── decoder.c
│   │   │   │   ├── encoder.c
│   │   │   │   ├── fv_h8.h
│   │   │   │   ├── fv_m8.h
│   │   │   │   ├── fv_x8.h
│   │   │   │   ├── getsize.c
│   │   │   │   ├── init.c
│   │   │   │   ├── lhacm.c
│   │   │   │   ├── lhacm.def
│   │   │   │   ├── lhacm.h
│   │   │   │   ├── lhacm.mak
│   │   │   │   ├── lhacm.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── variable.h
│   │   │   │   └── verinfo.h
│   │   │   └── dirs
│   │   ├── dcap/
│   │   │   ├── 16/
│   │   │   │   ├── dcap16.c
│   │   │   │   ├── dcap16.def
│   │   │   │   ├── dcap16.rc
│   │   │   │   ├── dcasm.asm
│   │   │   │   ├── dcthk.asm
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── 32/
│   │   │   │   ├── dcap32.cpp
│   │   │   │   ├── dcap32.def
│   │   │   │   ├── dcap32.rc
│   │   │   │   ├── dcap32.rcv
│   │   │   │   ├── dcthk.asm
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── precomp.h
│   │   │   │   ├── sources
│   │   │   │   ├── wdmcap.cpp
│   │   │   │   ├── wdmdialg.cpp
│   │   │   │   ├── wdmdrivr.cpp
│   │   │   │   ├── wdmpin.cpp
│   │   │   │   └── wdmstrmr.cpp
│   │   │   ├── 32nt/
│   │   │   │   ├── dcap32.cpp
│   │   │   │   ├── dcap32.def
│   │   │   │   ├── dcap32.rc
│   │   │   │   ├── dcap32.rcv
│   │   │   │   ├── dcapnt.cpp
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── sources
│   │   │   │   ├── wdmcap.cpp
│   │   │   │   ├── wdmdialg.cpp
│   │   │   │   ├── wdmdrivr.cpp
│   │   │   │   ├── wdmpin.cpp
│   │   │   │   └── wdmstrmr.cpp
│   │   │   ├── inc/
│   │   │   │   ├── 1632com.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── idcap.h
│   │   │   │   ├── msviddrv.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── types.def
│   │   │   │   ├── wdmcap.h
│   │   │   │   ├── wdmdialg.h
│   │   │   │   ├── wdmdrivr.h
│   │   │   │   ├── wdmpin.h
│   │   │   │   └── wdmstrmr.h
│   │   │   ├── thunks/
│   │   │   │   └── dcthk.thk
│   │   │   ├── vxd/
│   │   │   │   ├── dcapvxd.asm
│   │   │   │   ├── dcapvxd.def
│   │   │   │   ├── dcapvxd.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── filter/
│   │   │   └── inc/
│   │   │       ├── effect.h
│   │   │       ├── ibitmap.h
│   │   │       └── ifilter.h
│   │   ├── h/
│   │   │   ├── dibstrms.idl
│   │   │   ├── irtp.idl
│   │   │   ├── makefile
│   │   │   ├── mchan.idl
│   │   │   ├── sources
│   │   │   ├── strmbld.idl
│   │   │   ├── videocap.idl
│   │   │   └── wavstrm.idl
│   │   ├── h323/
│   │   │   ├── balance.cpp
│   │   │   ├── capif.h
│   │   │   ├── capsctl.cpp
│   │   │   ├── cmember.h
│   │   │   ├── commchan.h
│   │   │   ├── connobj.cpp
│   │   │   ├── connobj.h
│   │   │   ├── ctrlh323.cpp
│   │   │   ├── ctrlh323.h
│   │   │   ├── debug.h
│   │   │   ├── guids.c
│   │   │   ├── h323cc.cpp
│   │   │   ├── h323cc.def
│   │   │   ├── h323cc.h
│   │   │   ├── h323cc.rc
│   │   │   ├── icomchan.cpp
│   │   │   ├── iconnect.cpp
│   │   │   ├── ictlchan.h
│   │   │   ├── intelcc.h
│   │   │   ├── intif.h
│   │   │   ├── makefile
│   │   │   ├── plog.cpp
│   │   │   ├── plog.h
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── t120chan.cpp
│   │   │   └── t120chan.h
│   │   ├── intelcc/
│   │   │   ├── include/
│   │   │   │   ├── av_asn1.h
│   │   │   │   ├── callcont.h
│   │   │   │   ├── ccerror.h
│   │   │   │   ├── cclock.h
│   │   │   │   ├── coder.hpp
│   │   │   │   ├── cpls.h
│   │   │   │   ├── gk_asn1.h
│   │   │   │   ├── gkerror.h
│   │   │   │   ├── gkicom.h
│   │   │   │   ├── gkierror.h
│   │   │   │   ├── gkiexp.h
│   │   │   │   ├── gkpdu.h
│   │   │   │   ├── h245api.h
│   │   │   │   ├── h245asn.h
│   │   │   │   ├── h245asn1.h
│   │   │   │   ├── incommon.h
│   │   │   │   ├── interop.h
│   │   │   │   ├── linkapi.h
│   │   │   │   ├── port32.h
│   │   │   │   ├── q931.h
│   │   │   │   ├── q931pdu.h
│   │   │   │   ├── rasplog.h
│   │   │   │   └── tstable.h
│   │   │   ├── interop/
│   │   │   │   ├── interop.cpp
│   │   │   │   ├── interop.def
│   │   │   │   ├── interop.h
│   │   │   │   ├── interop.mak
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── isrdbg32/
│   │   │   │   ├── isrdbg32.c
│   │   │   │   ├── isrdbg32.def
│   │   │   │   ├── isrdbg32.h
│   │   │   │   ├── isrdbg32.mak
│   │   │   │   ├── isrdbg32.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── ver.rc
│   │   │   └── dirs
│   │   ├── nac/
│   │   │   ├── acmcaps.cpp
│   │   │   ├── acmcaps.h
│   │   │   ├── acmfilter.cpp
│   │   │   ├── acmfilter.h
│   │   │   ├── agc.cpp
│   │   │   ├── agc.h
│   │   │   ├── audiofile.cpp
│   │   │   ├── audpackt.cpp
│   │   │   ├── audpackt.h
│   │   │   ├── autodoc.mak
│   │   │   ├── bufpool.cpp
│   │   │   ├── bufpool.h
│   │   │   ├── clsfact.cpp
│   │   │   ├── com.h
│   │   │   ├── counters.cpp
│   │   │   ├── counters.h
│   │   │   ├── datapump.cpp
│   │   │   ├── datapump.h
│   │   │   ├── depends.mak
│   │   │   ├── devaudq.cpp
│   │   │   ├── devaudq.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── dscstream.cpp
│   │   │   ├── dscstream.h
│   │   │   ├── dscthread.cpp
│   │   │   ├── dsstream.cpp
│   │   │   ├── dsstream.h
│   │   │   ├── dtmf.cpp
│   │   │   ├── dtmf.h
│   │   │   ├── h323caps.cpp
│   │   │   ├── iacapapi.cpp
│   │   │   ├── imp.h
│   │   │   ├── inscodec.cpp
│   │   │   ├── inscodec.h
│   │   │   ├── intif.h
│   │   │   ├── ivcapapi.cpp
│   │   │   ├── log.cpp
│   │   │   ├── makefile
│   │   │   ├── mediapkt.cpp
│   │   │   ├── mediapkt.h
│   │   │   ├── medictrl.cpp
│   │   │   ├── medictrl.h
│   │   │   ├── medistrm.cpp
│   │   │   ├── medistrm.h
│   │   │   ├── medvctrl.cpp
│   │   │   ├── medvctrl.h
│   │   │   ├── mixer.cpp
│   │   │   ├── mixer.h
│   │   │   ├── msh26x.h
│   │   │   ├── msiacaps.cpp
│   │   │   ├── msivcaps.cpp
│   │   │   ├── nac.def
│   │   │   ├── nac.h
│   │   │   ├── nac.rc
│   │   │   ├── nacguids.c
│   │   │   ├── naclist.cpp
│   │   │   ├── naclist.h
│   │   │   ├── packetsender.cpp
│   │   │   ├── packetsender.h
│   │   │   ├── plog.cpp
│   │   │   ├── plog.h
│   │   │   ├── precomp.h
│   │   │   ├── recvaudio.cpp
│   │   │   ├── rtp.h
│   │   │   ├── rvstream.cpp
│   │   │   ├── rvstream.h
│   │   │   ├── rxstream.cpp
│   │   │   ├── rxstream.h
│   │   │   ├── sendaudio.cpp
│   │   │   ├── sources
│   │   │   ├── threadevent.cpp
│   │   │   ├── threadevent.h
│   │   │   ├── threads.cpp
│   │   │   ├── threadsv.cpp
│   │   │   ├── txstream.cpp
│   │   │   ├── txstream.h
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── vcmcaps.cpp
│   │   │   ├── vcmcaps.h
│   │   │   ├── vcmfilter.cpp
│   │   │   ├── vcmfilter.h
│   │   │   ├── vcmstrm.cpp
│   │   │   ├── vidpackt.cpp
│   │   │   ├── vidpackt.h
│   │   │   ├── vidstrm.cpp
│   │   │   ├── vidutils.cpp
│   │   │   └── vidutils.h
│   │   ├── nmcap/
│   │   │   ├── capture.cpp
│   │   │   ├── capture.h
│   │   │   ├── filters.cpp
│   │   │   ├── filters.h
│   │   │   ├── frameop.cpp
│   │   │   ├── frameop.h
│   │   │   ├── ividpool.h
│   │   │   ├── makefile
│   │   │   ├── mydebug.h
│   │   │   ├── sources
│   │   │   ├── vidpool.cpp
│   │   │   └── vidpool.h
│   │   ├── qos/
│   │   │   ├── debug.cpp
│   │   │   ├── guids.cpp
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── props.cpp
│   │   │   ├── qos.cpp
│   │   │   ├── qos.def
│   │   │   ├── qos.rc
│   │   │   ├── qos.reg
│   │   │   ├── qosint.h
│   │   │   ├── qosmain.cpp
│   │   │   ├── sources
│   │   │   └── thread.cpp
│   │   ├── rrcm/
│   │   │   ├── md5/
│   │   │   │   ├── global.h
│   │   │   │   ├── makefile
│   │   │   │   ├── md5.h
│   │   │   │   ├── md5c.c
│   │   │   │   ├── md5c_opt.c
│   │   │   │   ├── mddriver.c
│   │   │   │   ├── rfc1321.txt
│   │   │   │   └── sources
│   │   │   ├── rrcminc/
│   │   │   │   ├── interop.h
│   │   │   │   ├── isdmapi.h
│   │   │   │   ├── isdmapi2.h
│   │   │   │   ├── isrg.h
│   │   │   │   ├── rrcm.h
│   │   │   │   ├── rrcmdata.h
│   │   │   │   ├── rrcmprot.h
│   │   │   │   ├── rtp.h
│   │   │   │   └── rtpplog.h
│   │   │   ├── rtcp/
│   │   │   │   ├── makefile
│   │   │   │   ├── rrcmqueu.cpp
│   │   │   │   ├── rtcpinit.cpp
│   │   │   │   ├── rtcpmem.cpp
│   │   │   │   ├── rtcprecv.cpp
│   │   │   │   ├── rtcprept.cpp
│   │   │   │   ├── rtcpsend.cpp
│   │   │   │   ├── rtcpsess.cpp
│   │   │   │   ├── rtcpssrc.cpp
│   │   │   │   ├── rtcpthrd.cpp
│   │   │   │   ├── rtcptime.cpp
│   │   │   │   └── sources
│   │   │   ├── rtp/
│   │   │   │   ├── makefile
│   │   │   │   ├── msver.rc
│   │   │   │   ├── queue.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rrcmcrt.cpp
│   │   │   │   ├── rrcmmain.cpp
│   │   │   │   ├── rtp.rgs
│   │   │   │   ├── rtp_hash.cpp
│   │   │   │   ├── rtp_stat.cpp
│   │   │   │   ├── rtpinit.cpp
│   │   │   │   ├── rtpio.cpp
│   │   │   │   ├── rtpmisc.cpp
│   │   │   │   ├── rtprecv.cpp
│   │   │   │   ├── rtpsend.cpp
│   │   │   │   ├── rtpsess.cpp
│   │   │   │   ├── rtpsess.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── thread.cpp
│   │   │   │   ├── thread.h
│   │   │   │   ├── ver.aps
│   │   │   │   ├── ver.rc
│   │   │   │   └── ws2emul.cpp
│   │   │   ├── dirs
│   │   │   └── rrcm.def
│   │   └── dirs
│   ├── core/
│   │   ├── audio.cpp
│   │   ├── audio.h
│   │   ├── avdefs.h
│   │   ├── clclsfct.cpp
│   │   ├── clclsfct.h
│   │   ├── clrefcnt.cpp
│   │   ├── cncodes.h
│   │   ├── confqos.cpp
│   │   ├── confqos.h
│   │   ├── connpnts.cpp
│   │   ├── connpnts.h
│   │   ├── cuserdta.cpp
│   │   ├── cuserdta.hpp
│   │   ├── debug.cpp
│   │   ├── debug.h
│   │   ├── global.h
│   │   ├── h323.cpp
│   │   ├── h323.h
│   │   ├── icall.cpp
│   │   ├── icall.h
│   │   ├── icall_in.cpp
│   │   ├── icall_in.h
│   │   ├── icawrap.cpp
│   │   ├── icawrap.h
│   │   ├── ichannel.cpp
│   │   ├── ichannel.h
│   │   ├── ichnlaud.cpp
│   │   ├── ichnlaud.h
│   │   ├── ichnldat.cpp
│   │   ├── ichnldat.h
│   │   ├── ichnlvid.cpp
│   │   ├── ichnlvid.h
│   │   ├── iconf.cpp
│   │   ├── iconf.h
│   │   ├── imanager.cpp
│   │   ├── imanager.h
│   │   ├── imember.cpp
│   │   ├── imember.h
│   │   ├── imsconf3.idl
│   │   ├── isysinfo.cpp
│   │   ├── isysinfo.h
│   │   ├── makefile
│   │   ├── medialst.cpp
│   │   ├── medialst.h
│   │   ├── nmcom.def
│   │   ├── nmcom.rc
│   │   ├── nmdll.cpp
│   │   ├── nmenum.h
│   │   ├── pfnt120.cpp
│   │   ├── pfnt120.h
│   │   ├── precomp.h
│   │   ├── refcount.cpp
│   │   ├── refcount.h
│   │   ├── resource.h
│   │   ├── rostinfo.cpp
│   │   ├── sdkinternal.idl
│   │   ├── setupdd.cpp
│   │   ├── sources
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── video.cpp
│   │   └── video.h
│   ├── dev/
│   │   ├── common.inc
│   │   └── warning.h
│   ├── evtmsg/
│   │   ├── main.rc
│   │   ├── makefile
│   │   ├── makefile.myinc
│   │   ├── nmevtmsg.def
│   │   ├── nmevtmsg.mc
│   │   └── sources
│   ├── extern/
│   │   ├── i386/
│   │   │   ├── debug/
│   │   │   │   ├── callcont.dll
│   │   │   │   ├── cpls.dll
│   │   │   │   ├── cpls.ini
│   │   │   │   ├── h245.dll
│   │   │   │   ├── h245log.dll
│   │   │   │   ├── h245ws.dll
│   │   │   │   ├── ica.exe
│   │   │   │   ├── isrdbg32.dll
│   │   │   │   ├── msvcr40d.dll
│   │   │   │   ├── msvcrtd.dll
│   │   │   │   ├── ossapi.dll
│   │   │   │   ├── ossmem.dll
│   │   │   │   ├── plogview.exe
│   │   │   │   ├── q931log.dll
│   │   │   │   └── soedper.dll
│   │   │   ├── retail/
│   │   │   │   ├── callcont.dll
│   │   │   │   ├── h245.dll
│   │   │   │   ├── h245ws.dll
│   │   │   │   ├── ica.exe
│   │   │   │   ├── msvcrt.dll
│   │   │   │   ├── ossapi.dll
│   │   │   │   ├── ossmem.dll
│   │   │   │   └── soedper.dll
│   │   │   ├── comctl32.dll
│   │   │   ├── comctl32.nt
│   │   │   ├── ctl3dv2.dll
│   │   │   ├── isdm2.dll
│   │   │   ├── isrdbg32.dll
│   │   │   ├── mfc40.dll
│   │   │   ├── mfco40d.dll
│   │   │   ├── mnmdd.sys
│   │   │   ├── mossapi.dll
│   │   │   ├── mossdmem.dll
│   │   │   ├── msber.dll
│   │   │   ├── msg711.acm
│   │   │   ├── msper.dll
│   │   │   ├── mssapi.dll
│   │   │   ├── mstrain.dll
│   │   │   ├── msvcp50.dll
│   │   │   ├── msvcr40d.dll
│   │   │   ├── msvcrt.dll
│   │   │   ├── msvcrt40.dll
│   │   │   ├── mustrain.dll
│   │   │   ├── updfile.exe
│   │   │   ├── wldap32.dbg
│   │   │   └── wldap32.dll
│   │   ├── indpndnt/
│   │   │   ├── blip.wav
│   │   │   ├── conf.chm
│   │   │   ├── conf.cnt
│   │   │   ├── conf.hlp
│   │   │   ├── mnmdd.inf
│   │   │   ├── msica.cnt
│   │   │   ├── msica.hlp
│   │   │   ├── nmchat.chm
│   │   │   ├── nmwhiteb.chm
│   │   │   ├── ringin.wav
│   │   │   ├── testsnd.wav
│   │   │   └── type.wav
│   │   ├── makefile
│   │   └── sources
│   ├── h/
│   │   ├── t120/
│   │   │   ├── databeam.h
│   │   │   ├── gcc.h
│   │   │   ├── iappldr.h
│   │   │   ├── igccapp.h
│   │   │   ├── imcsapp.h
│   │   │   ├── it120app.h
│   │   │   ├── it120nc.h
│   │   │   ├── it120xprt.h
│   │   │   ├── mcatmcs.h
│   │   │   ├── mcspdu.h
│   │   │   ├── t120.h
│   │   │   └── t120type.h
│   │   ├── apierror.h
│   │   ├── appavcap.h
│   │   ├── auformats.h
│   │   ├── avcommon.h
│   │   ├── avutil.h
│   │   ├── bestintf.h
│   │   ├── bstring.h
│   │   ├── capflags.h
│   │   ├── clink.h
│   │   ├── clinkid.h
│   │   ├── cnotifid.h
│   │   ├── cnotify.h
│   │   ├── cnotify.hpp
│   │   ├── codecs.h
│   │   ├── coffbase.txt
│   │   ├── common.h
│   │   ├── compddk.h
│   │   ├── confcli.h
│   │   ├── confdbg.h
│   │   ├── confdir.h
│   │   ├── confevt.h
│   │   ├── confguid.h
│   │   ├── confreg.h
│   │   ├── confwiz.h
│   │   ├── cpappletnotify.h
│   │   ├── cpnmctl1.h
│   │   ├── cstring.hpp
│   │   ├── custring.h
│   │   ├── datguids.h
│   │   ├── dcap.h
│   │   ├── debspew.h
│   │   ├── dllutil.h
│   │   ├── endsesn.h
│   │   ├── evtlog.h
│   │   ├── fnobjs.h
│   │   ├── fsmenu.h
│   │   ├── gencontainers.h
│   │   ├── gencontrols.h
│   │   ├── genwindow.h
│   │   ├── help_ids.h
│   │   ├── html.h
│   │   ├── iacapapi.h
│   │   ├── iapplet.idl
│   │   ├── ias.h
│   │   ├── icaapi.h
│   │   ├── icbcore.idl
│   │   ├── icomchan.h
│   │   ├── iconnect.h
│   │   ├── icounter.h
│   │   ├── ih323cc.h
│   │   ├── ils.idl
│   │   ├── ilsguid.h
│   │   ├── imbft.h
│   │   ├── imsconf2.idl
│   │   ├── imsconf3.idl
│   │   ├── imstream.h
│   │   ├── incommon.h
│   │   ├── indeopal.h
│   │   ├── inifile.h
│   │   ├── inodecnt.h
│   │   ├── intlutil.h
│   │   ├── iplgxprt.idl
│   │   ├── iprop.h
│   │   ├── iras.h
│   │   ├── isdmapi.h
│   │   ├── isdmapi2.h
│   │   ├── isrg.h
│   │   ├── ividrdr.h
│   │   ├── lst.h
│   │   ├── mediacap.h
│   │   ├── memtrack.h
│   │   ├── mlzdbg.h
│   │   ├── mperror.h
│   │   ├── mscnfapi.h
│   │   ├── mslablti.idl
│   │   ├── mtgset.h
│   │   ├── nacguids.h
│   │   ├── nameres.h
│   │   ├── nameserv.h
│   │   ├── netmeeting.idl
│   │   ├── netmeetingcp.h
│   │   ├── nmapplet.idl
│   │   ├── nmappletdispid.h
│   │   ├── nmappletimpl.h
│   │   ├── nmapptyp.h
│   │   ├── nmasn1.h
│   │   ├── nmctl1dispid.h
│   │   ├── nmdispid.h
│   │   ├── nmdsprv.h
│   │   ├── nmevtmsg.h
│   │   ├── nmhelp.h
│   │   ├── nmmkcert.h
│   │   ├── nmoffice.idl
│   │   ├── nmqos.h
│   │   ├── nmremote.h
│   │   ├── nmstat.h
│   │   ├── nmstd.h
│   │   ├── nmutil.h
│   │   ├── oblist.h
│   │   ├── olestock.h
│   │   ├── olevalid.h
│   │   ├── oprahcom.h
│   │   ├── os2.h
│   │   ├── ping.h
│   │   ├── pmwinp.h
│   │   ├── refcount.hpp
│   │   ├── referenc.h
│   │   ├── regentry.h
│   │   ├── resstr.h
│   │   ├── rostinfo.h
│   │   ├── rrcm_dll.h
│   │   ├── sdkinternal.idl
│   │   ├── security.h
│   │   ├── sehcall.h
│   │   ├── shell2.h
│   │   ├── shellp.h
│   │   ├── shguidp.h
│   │   ├── shlobjp.h
│   │   ├── shlstock.h
│   │   ├── standrd.h
│   │   ├── stock.h
│   │   ├── strutil.h
│   │   ├── temp.h
│   │   ├── tsecctrl.h
│   │   ├── ullaunch.h
│   │   ├── ulsreg.h
│   │   ├── ulstags.h
│   │   ├── utf8str.h
│   │   ├── valid.h
│   │   ├── vcmstrm.h
│   │   ├── version.h
│   │   ├── version.rc
│   │   ├── vidinout.h
│   │   └── wbguid.h
│   ├── nmmkcert/
│   │   ├── global.h
│   │   ├── makefile
│   │   ├── nmmkcert.cpp
│   │   ├── nmmkcert.def
│   │   ├── nmmkcert.rc
│   │   ├── nmpvkhlp.h
│   │   ├── pvkutil.cpp
│   │   ├── resource.h
│   │   ├── root.cer
│   │   ├── root.h
│   │   ├── root.pvk
│   │   ├── rootasn.h
│   │   └── sources
│   ├── nmrk/
│   │   ├── res/
│   │   │   ├── logo.bmp
│   │   │   └── nmrk.ico
│   │   ├── confirm.cpp
│   │   ├── confirm.h
│   │   ├── controlid.h
│   │   ├── dslist.cpp
│   │   ├── dslist.h
│   │   ├── dspropwnd2.cpp
│   │   ├── dspropwnd2.h
│   │   ├── editserver.cpp
│   │   ├── editserver.h
│   │   ├── filepane.cpp
│   │   ├── filepane.h
│   │   ├── fileparm.cpp
│   │   ├── fileparm.h
│   │   ├── finishdg.cpp
│   │   ├── finishdg.h
│   │   ├── global.cpp
│   │   ├── global.h
│   │   ├── makefile
│   │   ├── nmak.cpp
│   │   ├── nmakreg.h
│   │   ├── nmakwiz.cpp
│   │   ├── nmakwiz.h
│   │   ├── nmrk.rc
│   │   ├── poldata.cpp
│   │   ├── poldata.h
│   │   ├── precomp.h
│   │   ├── proppg.cpp
│   │   ├── proppg.h
│   │   ├── propwnd2.cpp
│   │   ├── propwnd2.h
│   │   ├── pshthdr.cpp
│   │   ├── pshthdr.h
│   │   ├── readme.txt
│   │   ├── resource.h
│   │   ├── setinsht.cpp
│   │   ├── setinsht.h
│   │   ├── setsht.cpp
│   │   ├── setsht.h
│   │   ├── sources
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── welcmsht.cpp
│   │   ├── welcmsht.h
│   │   ├── wndprocs.cpp
│   │   └── wndprocs.h
│   ├── nmutil/
│   │   ├── i386/
│   │   │   ├── procid.asm
│   │   │   └── seh.c
│   │   ├── nmutila/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── uls2.idl
│   │   ├── nmutilw/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── uls2.idl
│   │   ├── bestintf.cpp
│   │   ├── borderwindow.cpp
│   │   ├── bstring.cpp
│   │   ├── button.cpp
│   │   ├── centwnd.cpp
│   │   ├── combobox.cpp
│   │   ├── cstring.cpp
│   │   ├── custring.cpp
│   │   ├── dbg.cpp
│   │   ├── debspew.cpp
│   │   ├── dirs
│   │   ├── dllutil.cpp
│   │   ├── edittext.cpp
│   │   ├── evtlog.cpp
│   │   ├── genwindow.cpp
│   │   ├── hash.cpp
│   │   ├── hextostr.cpp
│   │   ├── intlutil.cpp
│   │   ├── memory.cpp
│   │   ├── mlzdbg.cpp
│   │   ├── nmdsprv.cpp
│   │   ├── nmhelp.cpp
│   │   ├── oblist.cpp
│   │   ├── olevalid.c
│   │   ├── oprahcom.cpp
│   │   ├── ping.cpp
│   │   ├── precomp.h
│   │   ├── procutil.cpp
│   │   ├── purecall.cpp
│   │   ├── referenc.cpp
│   │   ├── regentry.cpp
│   │   ├── resstr.cpp
│   │   ├── sources.inc
│   │   ├── strtohex.cpp
│   │   ├── strutil.cpp
│   │   ├── toolbar.cpp
│   │   ├── utf8str.cpp
│   │   └── valid.cpp
│   ├── setup/
│   │   ├── adm/
│   │   │   ├── conf.adm
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inf/
│   │   │   ├── br/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── cn/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── cs/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── da/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── de/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── el/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── en/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── es/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── fi/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── fr/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── hu/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── it/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── ja/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── ko/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── nl/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── no/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── pl/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── pt/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── ru/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── sk/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── sl/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── sv/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── tr/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── tw/
│   │   │   │   ├── makefile
│   │   │   │   ├── msnetmtg.inx
│   │   │   │   ├── nmrk.inx
│   │   │   │   └── sources
│   │   │   ├── common.inx
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── nmrk_common.inx
│   │   │   └── sources.inc
│   │   ├── misc/
│   │   │   ├── conf.adm
│   │   │   ├── license.txt
│   │   │   ├── makefile
│   │   │   ├── netmeet.htm
│   │   │   ├── netmeet.txt
│   │   │   ├── sources
│   │   │   └── support.txt
│   │   ├── nmmigrat/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nmmigrat.c
│   │   │   ├── nmmigrat.def
│   │   │   ├── nmmigrat.h
│   │   │   ├── nmmigrat.rc
│   │   │   ├── setupx.h
│   │   │   └── sources
│   │   ├── pgmgrp/
│   │   │   ├── makefile
│   │   │   ├── pgmgrp.cpp
│   │   │   ├── pgmgrp.rc
│   │   │   ├── pgmgrp.rcv
│   │   │   ├── precomp.h
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── _netmeeting_component_description.htm
│   │   ├── dirs
│   │   └── netmeeting_{1342fd74-43df-4bdf-b272-fc6a0b0f9347}.sld
│   ├── srvc/
│   │   ├── res/
│   │   │   └── mnmsrvc.ico
│   │   ├── cconf.cpp
│   │   ├── cconf.h
│   │   ├── clutil.cpp
│   │   ├── clutil.h
│   │   ├── dbg.cpp
│   │   ├── imsconf3.idl
│   │   ├── makefile
│   │   ├── mnmsrvc.rc
│   │   ├── nmmgr.cpp
│   │   ├── nmmgr.h
│   │   ├── precomp.h
│   │   ├── rdscred.cpp
│   │   ├── resource.h
│   │   ├── sdkinternal.idl
│   │   ├── service.cpp
│   │   ├── sources
│   │   ├── srvccall.cpp
│   │   ├── srvccall.h
│   │   ├── srvcutil.cpp
│   │   ├── srvcutil.h
│   │   ├── taskbar.cpp
│   │   └── taskbar.h
│   ├── t120/
│   │   ├── common/
│   │   │   ├── appcap.cpp
│   │   │   ├── appenrol.cpp
│   │   │   ├── capid.cpp
│   │   │   ├── cntlist.cpp
│   │   │   ├── hash.cpp
│   │   │   ├── iapplet.idl
│   │   │   ├── makefile
│   │   │   ├── memory.cpp
│   │   │   ├── ms_util.cpp
│   │   │   ├── objkey.cpp
│   │   │   ├── precomp.h
│   │   │   ├── regkey.cpp
│   │   │   ├── sesskey.cpp
│   │   │   ├── sources
│   │   │   └── t120dbg.cpp
│   │   ├── h/
│   │   │   ├── alarm.h
│   │   │   ├── appcap.h
│   │   │   ├── appenrol.h
│   │   │   ├── appldr.h
│   │   │   ├── appsap.h
│   │   │   ├── arost.h
│   │   │   ├── arostmgr.h
│   │   │   ├── arostmsg.h
│   │   │   ├── attmnt.h
│   │   │   ├── capid.h
│   │   │   ├── channel.h
│   │   │   ├── clists.h
│   │   │   ├── cmdtar.h
│   │   │   ├── cnpcoder.h
│   │   │   ├── cntlist.h
│   │   │   ├── conf.h
│   │   │   ├── conflist.h
│   │   │   ├── connect.h
│   │   │   ├── control.h
│   │   │   ├── crc.h
│   │   │   ├── crost.h
│   │   │   ├── crostmgr.h
│   │   │   ├── crostmsg.h
│   │   │   ├── csap.h
│   │   │   ├── datapkt.h
│   │   │   ├── domain.h
│   │   │   ├── fclasses.h
│   │   │   ├── framer.h
│   │   │   ├── fsdiag.h
│   │   │   ├── gccpdu.h
│   │   │   ├── gcontrol.h
│   │   │   ├── hash.h
│   │   │   ├── imst123.h
│   │   │   ├── invoklst.h
│   │   │   ├── lportmsg.h
│   │   │   ├── mcattprt.h
│   │   │   ├── mcsdllif.h
│   │   │   ├── mcsuser.h
│   │   │   ├── memmgr.h
│   │   │   ├── memory.h
│   │   │   ├── mpdutype.h
│   │   │   ├── mportmsg.h
│   │   │   ├── ms_util.h
│   │   │   ├── ncmcs.h
│   │   │   ├── netaddr.h
│   │   │   ├── objkey.h
│   │   │   ├── ogcccode.h
│   │   │   ├── omcscode.h
│   │   │   ├── packet.h
│   │   │   ├── password.h
│   │   │   ├── pdutypes.h
│   │   │   ├── pktcoder.h
│   │   │   ├── privchnl.h
│   │   │   ├── privlist.h
│   │   │   ├── randchnl.h
│   │   │   ├── random.h
│   │   │   ├── registry.h
│   │   │   ├── regitem.h
│   │   │   ├── regkey.h
│   │   │   ├── sap.h
│   │   │   ├── sesskey.h
│   │   │   ├── signatr.h
│   │   │   ├── socket.h
│   │   │   ├── spacket.h
│   │   │   ├── t120qos.h
│   │   │   ├── token.h
│   │   │   ├── tprtsec.h
│   │   │   ├── tptif.h
│   │   │   ├── translat.h
│   │   │   ├── user.h
│   │   │   ├── userchnl.h
│   │   │   └── userdata.h
│   │   ├── mst120/
│   │   │   ├── alarm.cpp
│   │   │   ├── appldr.cpp
│   │   │   ├── appsap.cpp
│   │   │   ├── arost.cpp
│   │   │   ├── arostmgr.cpp
│   │   │   ├── arostmsg.cpp
│   │   │   ├── channel.cpp
│   │   │   ├── cnpcoder.cpp
│   │   │   ├── cnppdu.asn
│   │   │   ├── cnppdu.c
│   │   │   ├── cnppdu.h
│   │   │   ├── conf.cpp
│   │   │   ├── conf2.cpp
│   │   │   ├── conflist.cpp
│   │   │   ├── connect.cpp
│   │   │   ├── control.cpp
│   │   │   ├── crost.cpp
│   │   │   ├── crostmgr.cpp
│   │   │   ├── crostmsg.cpp
│   │   │   ├── csap.cpp
│   │   │   ├── cuserdta.cpp
│   │   │   ├── cuserdta.hpp
│   │   │   ├── datapkt.cpp
│   │   │   ├── domain.cpp
│   │   │   ├── ernccm.cpp
│   │   │   ├── ernccm.hpp
│   │   │   ├── erncconf.cpp
│   │   │   ├── erncconf.hpp
│   │   │   ├── ernccons.h
│   │   │   ├── erncgccc.cpp
│   │   │   ├── erncglbl.cpp
│   │   │   ├── erncpc.hpp
│   │   │   ├── erncpcm.hpp
│   │   │   ├── ernctrc.h
│   │   │   ├── erncvrsn.cpp
│   │   │   ├── erncvrsn.hpp
│   │   │   ├── events.cpp
│   │   │   ├── events.hpp
│   │   │   ├── gcclog.cpp
│   │   │   ├── gcclog.h
│   │   │   ├── gccpdu.asn
│   │   │   ├── gccpdu.c
│   │   │   ├── gcontrol.cpp
│   │   │   ├── getcnp.cmd
│   │   │   ├── getgcc.cmd
│   │   │   ├── getmcs.cmd
│   │   │   ├── iapplet.idl
│   │   │   ├── invoklst.cpp
│   │   │   ├── iplgxprt.idl
│   │   │   ├── makefile
│   │   │   ├── mcsber.c
│   │   │   ├── mcsdllif.cpp
│   │   │   ├── mcslog.cpp
│   │   │   ├── mcslog.h
│   │   │   ├── mcspdu.asn
│   │   │   ├── mcspdu.c
│   │   │   ├── mcsuser.cpp
│   │   │   ├── memmgr.cpp
│   │   │   ├── mst120.def
│   │   │   ├── mst120.rc
│   │   │   ├── nccglbl.hpp
│   │   │   ├── netaddr.cpp
│   │   │   ├── ogcccode.cpp
│   │   │   ├── omcscode.cpp
│   │   │   ├── packet.cpp
│   │   │   ├── password.cpp
│   │   │   ├── pktcoder.cpp
│   │   │   ├── plgxprt.cpp
│   │   │   ├── plgxprt.h
│   │   │   ├── precomp.h
│   │   │   ├── privchnl.cpp
│   │   │   ├── privlist.cpp
│   │   │   ├── randchnl.cpp
│   │   │   ├── registry.cpp
│   │   │   ├── regitem.cpp
│   │   │   ├── sap.cpp
│   │   │   ├── socket.cpp
│   │   │   ├── sources
│   │   │   ├── spacket.cpp
│   │   │   ├── t120app.cpp
│   │   │   ├── t120app.h
│   │   │   ├── t120qos.cpp
│   │   │   ├── token.cpp
│   │   │   ├── tprtctrl.cpp
│   │   │   ├── tprtctrl.h
│   │   │   ├── tprtntfy.h
│   │   │   ├── tprtsec.cpp
│   │   │   ├── tptif.cpp
│   │   │   ├── translat.cpp
│   │   │   ├── user.cpp
│   │   │   ├── userchnl.cpp
│   │   │   └── userdata.cpp
│   │   ├── mst123/
│   │   │   ├── comport.cpp
│   │   │   ├── comport.h
│   │   │   ├── crc.cpp
│   │   │   ├── framer.h
│   │   │   ├── fsdiag2.h
│   │   │   ├── hash2.cpp
│   │   │   ├── hash2.h
│   │   │   ├── makefile
│   │   │   ├── memmgr2.cpp
│   │   │   ├── memmgr2.h
│   │   │   ├── memory2.cpp
│   │   │   ├── memory2.h
│   │   │   ├── mplex.cpp
│   │   │   ├── mplex.h
│   │   │   ├── mst123.def
│   │   │   ├── mst123.rc
│   │   │   ├── object2.h
│   │   │   ├── precomp.h
│   │   │   ├── protocol.h
│   │   │   ├── pstnfram.cpp
│   │   │   ├── pstnfram.h
│   │   │   ├── q922.cpp
│   │   │   ├── q922.h
│   │   │   ├── scf.cpp
│   │   │   ├── scf.h
│   │   │   ├── scfcall.cpp
│   │   │   ├── scfcall.h
│   │   │   ├── setpstn.cmd
│   │   │   ├── slist2.cpp
│   │   │   ├── slist2.h
│   │   │   ├── sources
│   │   │   ├── t123.cpp
│   │   │   ├── t123.h
│   │   │   ├── timer.cpp
│   │   │   ├── timer.h
│   │   │   ├── tmemory.cpp
│   │   │   ├── tmemory2.h
│   │   │   ├── tprtcore.cpp
│   │   │   ├── tprtcore.h
│   │   │   ├── tprtintf.cpp
│   │   │   ├── tprtintf.h
│   │   │   ├── x224.cpp
│   │   │   └── x224.h
│   │   ├── dirs
│   │   └── mkcommon.def
│   ├── ui/
│   │   ├── cb32stub/
│   │   │   ├── cb32stub.cpp
│   │   │   ├── imsconf3.idl
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sdkinternal.idl
│   │   │   └── sources
│   │   ├── conf/
│   │   │   ├── adlkup.cpp
│   │   │   ├── adlkup.h
│   │   │   ├── appcollection.cpp
│   │   │   ├── appcollection.h
│   │   │   ├── asui.cpp
│   │   │   ├── atlexemodule.cpp
│   │   │   ├── atlexemodule.h
│   │   │   ├── audiocpl.cpp
│   │   │   ├── audioctl.cpp
│   │   │   ├── audioctl.h
│   │   │   ├── audiolvl.cpp
│   │   │   ├── audiolvl.h
│   │   │   ├── audiowiz.h
│   │   │   ├── autoconf.cpp
│   │   │   ├── autoconf.h
│   │   │   ├── avdefs.h
│   │   │   ├── calib.cpp
│   │   │   ├── call.cpp
│   │   │   ├── call.h
│   │   │   ├── callingbar.cpp
│   │   │   ├── callingbar.h
│   │   │   ├── calllog.cpp
│   │   │   ├── calllog.h
│   │   │   ├── callto.cpp
│   │   │   ├── callto.h
│   │   │   ├── calltocontext.cpp
│   │   │   ├── calltocontext.h
│   │   │   ├── calltodisambiguator.cpp
│   │   │   ├── calltodisambiguator.h
│   │   │   ├── calltonm.cpp
│   │   │   ├── calltonm.h
│   │   │   ├── calltoresolver.cpp
│   │   │   ├── calltoresolver.h
│   │   │   ├── calv.cpp
│   │   │   ├── calv.h
│   │   │   ├── certui.cpp
│   │   │   ├── certui.h
│   │   │   ├── chcondlg.cpp
│   │   │   ├── chcondlg.h
│   │   │   ├── cmd.cpp
│   │   │   ├── cmd.h
│   │   │   ├── cmdtb.h
│   │   │   ├── conf.cpp
│   │   │   ├── conf.exe.manifest
│   │   │   ├── conf.h
│   │   │   ├── conf.rc
│   │   │   ├── confapi.cpp
│   │   │   ├── confapi.h
│   │   │   ├── confatltrace.h
│   │   │   ├── confcpl.h
│   │   │   ├── confman.cpp
│   │   │   ├── confman.h
│   │   │   ├── confmsgfilter.h
│   │   │   ├── confndui.cpp
│   │   │   ├── confnmsysinfonotify.cpp
│   │   │   ├── confnmsysinfonotify.h
│   │   │   ├── confpolicies.h
│   │   │   ├── confroom.cpp
│   │   │   ├── confroom.h
│   │   │   ├── confroom.rc2
│   │   │   ├── confutil.cpp
│   │   │   ├── confutil.h
│   │   │   ├── confver.h
│   │   │   ├── confwnd.cpp
│   │   │   ├── confwnd.h
│   │   │   ├── cplmain.cpp
│   │   │   ├── cplmsg.h
│   │   │   ├── cr.h
│   │   │   ├── cryptdlg.h
│   │   │   ├── csetting.h
│   │   │   ├── dbgfiles.h
│   │   │   ├── dbgmenu.cpp
│   │   │   ├── dbgmenu.h
│   │   │   ├── dirutil.cpp
│   │   │   ├── dirutil.h
│   │   │   ├── dlgacd.cpp
│   │   │   ├── dlgacd.h
│   │   │   ├── dlgauth.cpp
│   │   │   ├── dlgauth.h
│   │   │   ├── dlgcall.cpp
│   │   │   ├── dlgcall.h
│   │   │   ├── dlgcall2.cpp
│   │   │   ├── dlgcall2.h
│   │   │   ├── dlghost.cpp
│   │   │   ├── dlghost.h
│   │   │   ├── dshowdlg.cpp
│   │   │   ├── dshowdlg.h
│   │   │   ├── dstest.cpp
│   │   │   ├── dstest.h
│   │   │   ├── enumvar.cpp
│   │   │   ├── enumvar.h
│   │   │   ├── exdisp.idl
│   │   │   ├── floatbar.cpp
│   │   │   ├── floatbar.h
│   │   │   ├── friends.h
│   │   │   ├── fthook.cpp
│   │   │   ├── fthook.h
│   │   │   ├── gal.cpp
│   │   │   ├── gal.h
│   │   │   ├── gencpl.cpp
│   │   │   ├── getip.cpp
│   │   │   ├── getip.h
│   │   │   ├── global.h
│   │   │   ├── history.cpp
│   │   │   ├── history.h
│   │   │   ├── iapplet.idl
│   │   │   ├── imsconf2.idl
│   │   │   ├── imsconf3.idl
│   │   │   ├── iplgxprt.idl
│   │   │   ├── ldap.cpp
│   │   │   ├── ldap.h
│   │   │   ├── mail.cpp
│   │   │   ├── mail.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mapiinit.cpp
│   │   │   ├── mapiinit.h
│   │   │   ├── mapimyinfo.cpp
│   │   │   ├── mapimyinfo.h
│   │   │   ├── membercollection.cpp
│   │   │   ├── membercollection.h
│   │   │   ├── memmove.cpp
│   │   │   ├── menuutil.cpp
│   │   │   ├── menuutil.h
│   │   │   ├── mixer.cpp
│   │   │   ├── mixer.h
│   │   │   ├── mrulist.cpp
│   │   │   ├── mrulist.h
│   │   │   ├── mrulist2.cpp
│   │   │   ├── mrulist2.h
│   │   │   ├── mslablti.idl
│   │   │   ├── multistatetoolbar.cpp
│   │   │   ├── multistatetoolbar.h
│   │   │   ├── netmeeting.idl
│   │   │   ├── netmeeting.rgs
│   │   │   ├── nmapp.cpp
│   │   │   ├── nmapp.h
│   │   │   ├── nmapp.rgs
│   │   │   ├── nmapplet.rgs
│   │   │   ├── nmcall.cpp
│   │   │   ├── nmcall.h
│   │   │   ├── nmchannel.h
│   │   │   ├── nmchannelappshare.cpp
│   │   │   ├── nmchannelappshare.h
│   │   │   ├── nmchannelaudio.cpp
│   │   │   ├── nmchannelaudio.h
│   │   │   ├── nmchanneldata.cpp
│   │   │   ├── nmchanneldata.h
│   │   │   ├── nmchannelft.cpp
│   │   │   ├── nmchannelft.h
│   │   │   ├── nmchannelvideo.cpp
│   │   │   ├── nmchannelvideo.h
│   │   │   ├── nmconference.cpp
│   │   │   ├── nmconference.h
│   │   │   ├── nmenum.h
│   │   │   ├── nmft.cpp
│   │   │   ├── nmft.h
│   │   │   ├── nmldap.cpp
│   │   │   ├── nmldap.h
│   │   │   ├── nmmanager.cpp
│   │   │   ├── nmmanager.h
│   │   │   ├── nmmanager.rgs
│   │   │   ├── nmmember.cpp
│   │   │   ├── nmmember.h
│   │   │   ├── nmres.h
│   │   │   ├── nmsharableapp.cpp
│   │   │   ├── nmsharableapp.h
│   │   │   ├── nr_ip.h
│   │   │   ├── nr_uls.h
│   │   │   ├── particip.cpp
│   │   │   ├── particip.h
│   │   │   ├── passdlg.cpp
│   │   │   ├── passdlg.h
│   │   │   ├── pfndrawd.cpp
│   │   │   ├── pfndrawd.h
│   │   │   ├── pfnsetupapi.cpp
│   │   │   ├── pfnsetupapi.h
│   │   │   ├── pfnver.cpp
│   │   │   ├── pfnver.h
│   │   │   ├── pfnwininet.cpp
│   │   │   ├── pfnwininet.h
│   │   │   ├── pfnwldap.cpp
│   │   │   ├── pfnwldap.h
│   │   │   ├── popupmsg.cpp
│   │   │   ├── popupmsg.h
│   │   │   ├── precomp.cpp
│   │   │   ├── precomp.h
│   │   │   ├── progressbar.cpp
│   │   │   ├── progressbar.h
│   │   │   ├── rdswiz.cpp
│   │   │   ├── redial.cpp
│   │   │   ├── refcount.cpp
│   │   │   ├── refcount.h
│   │   │   ├── resource.h
│   │   │   ├── resource.hm
│   │   │   ├── richaddr.h
│   │   │   ├── roomlist.cpp
│   │   │   ├── roomlist.h
│   │   │   ├── rostinfo.cpp
│   │   │   ├── rtoolbar.cpp
│   │   │   ├── rtoolbar.h
│   │   │   ├── sdialdlg.cpp
│   │   │   ├── sdialdlg.h
│   │   │   ├── sdkinternal.idl
│   │   │   ├── sdkwindow.cpp
│   │   │   ├── sdkwindow.h
│   │   │   ├── seccpl.cpp
│   │   │   ├── setupdd.cpp
│   │   │   ├── setupdd.h
│   │   │   ├── sources
│   │   │   ├── speedial.cpp
│   │   │   ├── speedial.h
│   │   │   ├── splash.cpp
│   │   │   ├── splash.h
│   │   │   ├── statbar.cpp
│   │   │   ├── statbar.h
│   │   │   ├── stiderc.cpp
│   │   │   ├── strings.cpp
│   │   │   ├── strings.h
│   │   │   ├── syspol.cpp
│   │   │   ├── syspol.h
│   │   │   ├── t120app.cpp
│   │   │   ├── t120app.h
│   │   │   ├── t120xprt.cpp
│   │   │   ├── taskbar.cpp
│   │   │   ├── taskbar.h
│   │   │   ├── topwindow.cpp
│   │   │   ├── topwindow.h
│   │   │   ├── trackbar.h
│   │   │   ├── ulscpl.cpp
│   │   │   ├── ulswizrd.h
│   │   │   ├── upropdlg.cpp
│   │   │   ├── upropdlg.h
│   │   │   ├── videocpl.cpp
│   │   │   ├── videowindow.cpp
│   │   │   ├── videowindow.h
│   │   │   ├── videowindow.rgs
│   │   │   ├── vidview.cpp
│   │   │   ├── vidview.h
│   │   │   ├── vidwiz.cpp
│   │   │   ├── vidwiz.h
│   │   │   ├── wab.cpp
│   │   │   ├── wab.h
│   │   │   ├── wabme.cpp
│   │   │   ├── wabme.h
│   │   │   ├── wabutil.cpp
│   │   │   ├── wabutil.h
│   │   │   ├── wavedev.cpp
│   │   │   ├── wavedev.h
│   │   │   ├── waveio.cpp
│   │   │   ├── waveio.h
│   │   │   └── wizard.cpp
│   │   ├── confmrsl/
│   │   │   ├── confmrsl.def
│   │   │   ├── confmrsl.rc
│   │   │   ├── iapplet.idl
│   │   │   ├── imsconf3.idl
│   │   │   ├── iplgxprt.idl
│   │   │   ├── makefile
│   │   │   ├── ps.cpp
│   │   │   ├── sdkinternal.idl
│   │   │   └── sources
│   │   ├── msconf/
│   │   │   ├── clclsfct.cpp
│   │   │   ├── clclsfct.h
│   │   │   ├── clcnflnk.cpp
│   │   │   ├── clcnflnk.hpp
│   │   │   ├── cldataob.cpp
│   │   │   ├── clenumft.cpp
│   │   │   ├── clenumft.hpp
│   │   │   ├── clpersis.cpp
│   │   │   ├── clpersis.hpp
│   │   │   ├── clprpsht.cpp
│   │   │   ├── clrefcnt.cpp
│   │   │   ├── clrefcnt.hpp
│   │   │   ├── dlginfo.cpp
│   │   │   ├── dlginfo.h
│   │   │   ├── imsconf3.idl
│   │   │   ├── launstub.cpp
│   │   │   ├── launstub.h
│   │   │   ├── makefile
│   │   │   ├── marshalableti.cpp
│   │   │   ├── marshalableti.h
│   │   │   ├── marshalableti.rgs
│   │   │   ├── mrulist2.cpp
│   │   │   ├── mrulist2.h
│   │   │   ├── msconf.def
│   │   │   ├── mslablti.idl
│   │   │   ├── netmeeting.idl
│   │   │   ├── nmapp.h
│   │   │   ├── nmapp.rgs
│   │   │   ├── nmmanager.rgs
│   │   │   ├── nmsysinfo.cpp
│   │   │   ├── nmsysinfo.h
│   │   │   ├── nmsysinfo.rgs
│   │   │   ├── precomp.cpp
│   │   │   ├── precomp.h
│   │   │   ├── resource.h
│   │   │   ├── sdkinternal.idl
│   │   │   ├── si.aps
│   │   │   ├── si.rc
│   │   │   ├── si.rcv
│   │   │   ├── sidebug.cpp
│   │   │   ├── siglobal.h
│   │   │   ├── siload.cpp
│   │   │   ├── simain.cpp
│   │   │   ├── sources
│   │   │   ├── ulp.h
│   │   │   ├── ulsapi.h
│   │   │   ├── ulserror.h
│   │   │   └── watcher.cpp
│   │   ├── msconfft/
│   │   │   ├── res/
│   │   │   │   ├── add.bmp
│   │   │   │   ├── filetransfer.ico
│   │   │   │   ├── folder.bmp
│   │   │   │   ├── ftapp.ico
│   │   │   │   ├── remove.bmp
│   │   │   │   ├── send.bmp
│   │   │   │   └── stop.bmp
│   │   │   ├── applet.cpp
│   │   │   ├── applet.hpp
│   │   │   ├── asn1hdr.h
│   │   │   ├── cntlist.cpp
│   │   │   ├── cntlist.h
│   │   │   ├── combotb.cpp
│   │   │   ├── combotb.h
│   │   │   ├── fileio.cpp
│   │   │   ├── fileio.hpp
│   │   │   ├── ftdebug.cpp
│   │   │   ├── ftldr.cpp
│   │   │   ├── ftldr.h
│   │   │   ├── ftres.h
│   │   │   ├── ftui.cpp
│   │   │   ├── ftui.h
│   │   │   ├── imsconf3.idl
│   │   │   ├── localver.h
│   │   │   ├── makefile
│   │   │   ├── mbft.cpp
│   │   │   ├── mbft.hpp
│   │   │   ├── mbftapi.cpp
│   │   │   ├── mbftapi.hpp
│   │   │   ├── mbftdbg.h
│   │   │   ├── mbftpch.h
│   │   │   ├── mbftper.h
│   │   │   ├── mbftrecv.cpp
│   │   │   ├── mbftrecv.hpp
│   │   │   ├── mbftsend.cpp
│   │   │   ├── mbftsend.hpp
│   │   │   ├── messages.cpp
│   │   │   ├── messages.hpp
│   │   │   ├── ms_util.cpp
│   │   │   ├── ms_util.h
│   │   │   ├── nmft.def
│   │   │   ├── nmft.rc
│   │   │   ├── nullmdm.cpp
│   │   │   ├── nullmdm.h
│   │   │   ├── osshelp.cpp
│   │   │   ├── osshelp.hpp
│   │   │   ├── plugable.cpp
│   │   │   ├── plugable.h
│   │   │   ├── resource.h
│   │   │   ├── sdkinternal.idl
│   │   │   ├── sources
│   │   │   └── t127pdus.h
│   │   ├── msconfwb/
│   │   │   ├── res/
│   │   │   │   ├── areasel.cur
│   │   │   │   ├── delete.cur
│   │   │   │   ├── draw.cur
│   │   │   │   ├── droppg.cur
│   │   │   │   ├── firstp.bmp
│   │   │   │   ├── hilite.cur
│   │   │   │   ├── lastp.bmp
│   │   │   │   ├── lock.cur
│   │   │   │   ├── markarea.cur
│   │   │   │   ├── newp.bmp
│   │   │   │   ├── newtools.bmp
│   │   │   │   ├── nextp.bmp
│   │   │   │   ├── prevp.bmp
│   │   │   │   ├── rpand.bmp
│   │   │   │   ├── rpxor.bmp
│   │   │   │   ├── text.cur
│   │   │   │   ├── tools.bmp
│   │   │   │   ├── wb.avi
│   │   │   │   ├── wbapp.ico
│   │   │   │   └── winsel.cur
│   │   │   ├── agrp.cpp
│   │   │   ├── agrp.hpp
│   │   │   ├── ccl32.cpp
│   │   │   ├── ccl32.hpp
│   │   │   ├── cgrp.cpp
│   │   │   ├── cgrp.hpp
│   │   │   ├── clpbd.cpp
│   │   │   ├── draw.cpp
│   │   │   ├── draw.hpp
│   │   │   ├── globals.h
│   │   │   ├── grobj.cpp
│   │   │   ├── grobj.hpp
│   │   │   ├── grptr.cpp
│   │   │   ├── grptr.hpp
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── msconfwb.rc
│   │   │   ├── mwnd.cpp
│   │   │   ├── mwnd.hpp
│   │   │   ├── nmoldwb.def
│   │   │   ├── page.cpp
│   │   │   ├── page.hpp
│   │   │   ├── precomp.h
│   │   │   ├── psdlg.cpp
│   │   │   ├── psdlg.hpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── tool.cpp
│   │   │   ├── tool.hpp
│   │   │   ├── twnd.cpp
│   │   │   ├── twnd.hpp
│   │   │   ├── txted.cpp
│   │   │   ├── txted.hpp
│   │   │   ├── user.cpp
│   │   │   ├── user.hpp
│   │   │   ├── wboblist.cpp
│   │   │   ├── wboblist.hpp
│   │   │   ├── wgrp.cpp
│   │   │   └── wgrp.hpp
│   │   ├── nmctl1/
│   │   │   ├── chatldr.cpp
│   │   │   ├── chatldr.h
│   │   │   ├── comboboxex.cpp
│   │   │   ├── comboboxex.h
│   │   │   ├── compwnd.h
│   │   │   ├── compwnd.rgs
│   │   │   ├── contain.cpp
│   │   │   ├── contain.h
│   │   │   ├── containercontrol.h
│   │   │   ├── containercontrol.rgs
│   │   │   ├── cpappletnotify.h
│   │   │   ├── cpcompwndevent.h
│   │   │   ├── cpnmagendaitemnotify.h
│   │   │   ├── iconindices.h
│   │   │   ├── imsconf2.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── marshalableti.h
│   │   │   ├── marshalableti.rgs
│   │   │   ├── message.cpp
│   │   │   ├── message.h
│   │   │   ├── ms_util.cpp
│   │   │   ├── ms_util.h
│   │   │   ├── nmagendaitemproppage.cpp
│   │   │   ├── nmagendaitemproppage.h
│   │   │   ├── nmapp.rgs
│   │   │   ├── nmchat.def
│   │   │   ├── nmchatctl.cpp
│   │   │   ├── nmchatctl.h
│   │   │   ├── nmchatctl.rgs
│   │   │   ├── nmctl1.cpp
│   │   │   ├── nmctl1.h
│   │   │   ├── nmctl1.rc
│   │   │   ├── nmctldbg.cpp
│   │   │   ├── nmctldbg.h
│   │   │   ├── nmmanager.rgs
│   │   │   ├── nmsysinfo.h
│   │   │   ├── nmsysinfo.rgs
│   │   │   ├── precomp.h
│   │   │   ├── res.rc
│   │   │   ├── resource.h
│   │   │   ├── smicons.bmp
│   │   │   ├── sources
│   │   │   ├── splitbar2.cpp
│   │   │   └── splitbar2.h
│   │   ├── res/
│   │   │   ├── acceptng.ico
│   │   │   ├── aud_1.ico
│   │   │   ├── aud_2.ico
│   │   │   ├── audio.bmp
│   │   │   ├── audiocom.ico
│   │   │   ├── blip.wav
│   │   │   ├── bllvback.bmp
│   │   │   ├── budyimgs.bmp
│   │   │   ├── call.avi
│   │   │   ├── call.bmp
│   │   │   ├── call_dn.bmp
│   │   │   ├── call_up.bmp
│   │   │   ├── calling.ico
│   │   │   ├── callopt.ico
│   │   │   ├── cert.ico
│   │   │   ├── chat.bmp
│   │   │   ├── chat.ico
│   │   │   ├── checkoff.ico
│   │   │   ├── checkon.ico
│   │   │   ├── compwndtoolbar.bmp
│   │   │   ├── confroom.bmp
│   │   │   ├── confroom.ico
│   │   │   ├── credentials.bmp
│   │   │   ├── delete.ico
│   │   │   ├── dial.bmp
│   │   │   ├── dial0.bmp
│   │   │   ├── dial1.bmp
│   │   │   ├── dial2.bmp
│   │   │   ├── dial3.bmp
│   │   │   ├── dial4.bmp
│   │   │   ├── dial5.bmp
│   │   │   ├── dial6.bmp
│   │   │   ├── dial7.bmp
│   │   │   ├── dial8.bmp
│   │   │   ├── dial9.bmp
│   │   │   ├── dialmru.bmp
│   │   │   ├── dialpound.bmp
│   │   │   ├── dialstar.bmp
│   │   │   ├── dir_1.ico
│   │   │   ├── directory.bmp
│   │   │   ├── directory.ico
│   │   │   ├── direntry.ico
│   │   │   ├── dirtb.bmp
│   │   │   ├── dirtbhot.bmp
│   │   │   ├── do_not.ico
│   │   │   ├── draghand.cur
│   │   │   ├── dshrtcut.ico
│   │   │   ├── errsign.ico
│   │   │   ├── file_transfer.bmp
│   │   │   ├── filecopy.avi
│   │   │   ├── filedone.avi
│   │   │   ├── finding.ico
│   │   │   ├── fri_1.ico
│   │   │   ├── fri_2.ico
│   │   │   ├── gen_1.ico
│   │   │   ├── gen_2.ico
│   │   │   ├── gen_3.ico
│   │   │   ├── grspeaker.ico
│   │   │   ├── hand.cur
│   │   │   ├── hangup.bmp
│   │   │   ├── help.ico
│   │   │   ├── hostmeet.ico
│   │   │   ├── in_ctrl.ico
│   │   │   ├── inaudcal.ico
│   │   │   ├── inauddcl.ico
│   │   │   ├── incall.ico
│   │   │   ├── incoming.bmp
│   │   │   ├── ins_aud.bmp
│   │   │   ├── ins_nm.bmp
│   │   │   ├── intital.ico
│   │   │   ├── introwiz.bmp
│   │   │   ├── large.ico
│   │   │   ├── lgagatb.bmp
│   │   │   ├── lgagatbd.bmp
│   │   │   ├── lgagatbh.bmp
│   │   │   ├── lgagtb.bmp
│   │   │   ├── lgagtbd.bmp
│   │   │   ├── lgagtbh.bmp
│   │   │   ├── lgchatb.bmp
│   │   │   ├── lgchatbd.bmp
│   │   │   ├── lgchatbh.bmp
│   │   │   ├── lgchtb.bmp
│   │   │   ├── lgchtbd.bmp
│   │   │   ├── lgchtbh.bmp
│   │   │   ├── logon.ico
│   │   │   ├── medium.ico
│   │   │   ├── mic.bmp
│   │   │   ├── micerror.ico
│   │   │   ├── micfone.ico
│   │   │   ├── mphone.ico
│   │   │   ├── mute.ico
│   │   │   ├── my_1.ico
│   │   │   ├── navbar.bmp
│   │   │   ├── navbar8.bmp
│   │   │   ├── net.ico
│   │   │   ├── netgray.ico
│   │   │   ├── newhtmlwindow.ico
│   │   │   ├── nmbrand.bmp
│   │   │   ├── nmbrandi.bmp
│   │   │   ├── nmtb.bmp
│   │   │   ├── nmtb0.bmp
│   │   │   ├── nmtb8.bmp
│   │   │   ├── nmtbback.bmp
│   │   │   ├── nmtbhot.bmp
│   │   │   ├── nmtbhot8.bmp
│   │   │   ├── noaudio.ico
│   │   │   ├── not_shar.ico
│   │   │   ├── not_uls.ico
│   │   │   ├── notincal.ico
│   │   │   ├── novideo.ico
│   │   │   ├── obscure.bmp
│   │   │   ├── phone.ico
│   │   │   ├── phone2.ico
│   │   │   ├── pip.bmp
│   │   │   ├── playpause.bmp
│   │   │   ├── popupbar.bmp
│   │   │   ├── progressinner.bmp
│   │   │   ├── progressouter.bmp
│   │   │   ├── ratings.ico
│   │   │   ├── recvfile.ico
│   │   │   ├── refresh.ico
│   │   │   ├── ringin.wav
│   │   │   ├── rmlvback.bmp
│   │   │   ├── rocker_mic.bmp
│   │   │   ├── rocker_speaker.bmp
│   │   │   ├── seccall.ico
│   │   │   ├── security.ico
│   │   │   ├── sendbtn.ico
│   │   │   ├── sendchat.bmp
│   │   │   ├── sendfile.ico
│   │   │   ├── share.bmp
│   │   │   ├── showav.bmp
│   │   │   ├── signal.ico
│   │   │   ├── single.ico
│   │   │   ├── smagendaicons.bmp
│   │   │   ├── small.ico
│   │   │   ├── smicons.bmp
│   │   │   ├── smworld.ico
│   │   │   ├── solid.bmp
│   │   │   ├── speaker.bmp
│   │   │   ├── speaker.ico
│   │   │   ├── spkerror.ico
│   │   │   ├── splash.bmp
│   │   │   ├── splash8.bmp
│   │   │   ├── splash8d.bmp
│   │   │   ├── splashxp.bmp
│   │   │   ├── splith.cur
│   │   │   ├── splitv.cur
│   │   │   ├── stdtb.bmp
│   │   │   ├── stdtbdis.bmp
│   │   │   ├── stdtbhot.bmp
│   │   │   ├── stiderc.dat
│   │   │   ├── stng_up.ico
│   │   │   ├── sunkentoolbar.bmp
│   │   │   ├── suspend.ico
│   │   │   ├── tbar_hot.bmp
│   │   │   ├── telephon.ico
│   │   │   ├── vid_1.ico
│   │   │   ├── vid_3.ico
│   │   │   ├── vid_4.ico
│   │   │   ├── vid_5.ico
│   │   │   ├── vidctrl.bmp
│   │   │   ├── videoin.ico
│   │   │   ├── videoout.ico
│   │   │   ├── vidlogo.bmp
│   │   │   ├── vidlogo_small.bmp
│   │   │   ├── vidlogo_smallxp.bmp
│   │   │   ├── vidlogoxp.bmp
│   │   │   ├── vidwiz.bmp
│   │   │   ├── waiting.ico
│   │   │   ├── watching.ico
│   │   │   ├── wbtb.bmp
│   │   │   ├── wbtbdis.bmp
│   │   │   ├── wbtbhot.bmp
│   │   │   ├── webview.ico
│   │   │   ├── whiteboard.bmp
│   │   │   ├── wizaud.bmp
│   │   │   ├── wizbmp.bmp
│   │   │   ├── wiznm.bmp
│   │   │   ├── work_aln.ico
│   │   │   ├── wrap.ico
│   │   │   └── wrap_new.ico
│   │   ├── wb/
│   │   │   ├── res/
│   │   │   │   ├── areasel.cur
│   │   │   │   ├── delete.cur
│   │   │   │   ├── draw.cur
│   │   │   │   ├── droppg.cur
│   │   │   │   ├── firstp.bmp
│   │   │   │   ├── hilite.cur
│   │   │   │   ├── lastp.bmp
│   │   │   │   ├── lock.cur
│   │   │   │   ├── markarea.cur
│   │   │   │   ├── newp.bmp
│   │   │   │   ├── newtools.bmp
│   │   │   │   ├── nextp.bmp
│   │   │   │   ├── prevp.bmp
│   │   │   │   ├── rpand.bmp
│   │   │   │   ├── rpxor.bmp
│   │   │   │   ├── text.cur
│   │   │   │   ├── tools.bmp
│   │   │   │   ├── wb.avi
│   │   │   │   ├── wbapp.ico
│   │   │   │   └── winsel.cur
│   │   │   ├── agrp.cpp
│   │   │   ├── agrp.hpp
│   │   │   ├── bmpobj.cpp
│   │   │   ├── bmpobj.hpp
│   │   │   ├── ccl32.cpp
│   │   │   ├── ccl32.hpp
│   │   │   ├── cgrp.cpp
│   │   │   ├── cgrp.hpp
│   │   │   ├── clpbd.cpp
│   │   │   ├── coder.cpp
│   │   │   ├── coder.hpp
│   │   │   ├── draw.cpp
│   │   │   ├── draw.hpp
│   │   │   ├── drawobj.cpp
│   │   │   ├── drawobj.hpp
│   │   │   ├── gcchelp.cpp
│   │   │   ├── gcchelp.h
│   │   │   ├── gccmsg.h
│   │   │   ├── getwb.cmd
│   │   │   ├── globals.h
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── mcshelp.cpp
│   │   │   ├── mcshelp.h
│   │   │   ├── ms_util.cpp
│   │   │   ├── ms_util.h
│   │   │   ├── mwnd.cpp
│   │   │   ├── mwnd.hpp
│   │   │   ├── nmwb.def
│   │   │   ├── nmwb.rc
│   │   │   ├── nmwbobj.cpp
│   │   │   ├── nmwbobj.h
│   │   │   ├── page.cpp
│   │   │   ├── page.hpp
│   │   │   ├── precomp.h
│   │   │   ├── psdlg.hpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── t126.asn
│   │   │   ├── t126.c
│   │   │   ├── t126.h
│   │   │   ├── t126obj.cpp
│   │   │   ├── t126obj.hpp
│   │   │   ├── textobj.cpp
│   │   │   ├── textobj.hpp
│   │   │   ├── tool.cpp
│   │   │   ├── tool.hpp
│   │   │   ├── twnd.cpp
│   │   │   ├── twnd.hpp
│   │   │   ├── txted.cpp
│   │   │   ├── txted.hpp
│   │   │   ├── user.hpp
│   │   │   ├── wbcaps.h
│   │   │   ├── wbloader.cpp
│   │   │   ├── wbloader.h
│   │   │   ├── wboblist.cpp
│   │   │   ├── wboblist.hpp
│   │   │   ├── wgrp.cpp
│   │   │   ├── wgrp.hpp
│   │   │   ├── wrkspobj.cpp
│   │   │   └── wrkspobj.hpp
│   │   ├── wb32stub/
│   │   │   ├── imsconf3.idl
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sdkinternal.idl
│   │   │   ├── sources
│   │   │   └── wb32stub.cpp
│   │   └── dirs
│   ├── ulsldap/
│   │   ├── attribs.cpp
│   │   ├── attribs.h
│   │   ├── callback.cpp
│   │   ├── callback.h
│   │   ├── classfac.cpp
│   │   ├── classfac.h
│   │   ├── connpt.cpp
│   │   ├── connpt.h
│   │   ├── cserver.cpp
│   │   ├── cserver.h
│   │   ├── culs.cpp
│   │   ├── culs.h
│   │   ├── debug.cpp
│   │   ├── debug.h
│   │   ├── filter.cpp
│   │   ├── filter.h
│   │   ├── init.cpp
│   │   ├── ldapsp.cpp
│   │   ├── ldapstub.cpp
│   │   ├── localapp.cpp
│   │   ├── localapp.h
│   │   ├── localprt.cpp
│   │   ├── localprt.h
│   │   ├── localusr.cpp
│   │   ├── localusr.h
│   │   ├── localver.h
│   │   ├── makefile
│   │   ├── regunreg.cpp
│   │   ├── regunreg.h
│   │   ├── request.cpp
│   │   ├── request.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── spanyatt.cpp
│   │   ├── spanyatt.h
│   │   ├── spclient.cpp
│   │   ├── spclient.h
│   │   ├── spconn.cpp
│   │   ├── spconn.h
│   │   ├── spfilter.cpp
│   │   ├── spils.cpp
│   │   ├── spinc.h
│   │   ├── splapp.cpp
│   │   ├── splapp.h
│   │   ├── splmtg.cpp
│   │   ├── splmtg.h
│   │   ├── splprot.cpp
│   │   ├── splprot.h
│   │   ├── spluser.cpp
│   │   ├── spluser.h
│   │   ├── spnotify.cpp
│   │   ├── sppqueue.cpp
│   │   ├── sppqueue.h
│   │   ├── spserver.cpp
│   │   ├── spserver.h
│   │   ├── spstdatt.cpp
│   │   ├── spstdatt.h
│   │   ├── sputils.cpp
│   │   ├── sputils.h
│   │   ├── uls.def
│   │   ├── uls.idl
│   │   ├── uls.rc
│   │   ├── ulsapp.cpp
│   │   ├── ulsapp.h
│   │   ├── ulsldap.h
│   │   ├── ulsmeet.cpp
│   │   ├── ulsmeet.h
│   │   ├── ulsp.h
│   │   ├── ulsprot.cpp
│   │   ├── ulsprot.h
│   │   ├── ulsuser.cpp
│   │   ├── ulsuser.h
│   │   ├── utils.cpp
│   │   └── utils.h
│   └── dirs
├── published/
│   ├── dload/
│   │   ├── enduserpch.h
│   │   ├── makefile
│   │   ├── odbc32.c
│   │   └── sources
│   ├── inc/
│   │   ├── cdm.w
│   │   ├── makefile
│   │   ├── msasn1.w
│   │   ├── msber.w
│   │   ├── msper.w
│   │   └── sources
│   └── dirs
├── speech/
│   ├── build/
│   │   ├── automatebuild/
│   │   │   ├── automatebuild.dsp
│   │   │   ├── automatebuild.dsw
│   │   │   ├── automatebuild.ncb
│   │   │   ├── automatebuild.opt
│   │   │   ├── build.cpp
│   │   │   └── builda.cpp
│   │   ├── digsign/
│   │   │   ├── alpha/
│   │   │   │   ├── cert2spc.exe
│   │   │   │   ├── codesign.exe
│   │   │   │   ├── makecert.exe
│   │   │   │   └── signcode.exe
│   │   │   ├── cert2spc.exe
│   │   │   ├── makecert.exe
│   │   │   └── signcode.exe
│   │   ├── guidsep/
│   │   │   ├── guidsep.cpp
│   │   │   ├── guidsep.dsp
│   │   │   ├── precomp.c
│   │   │   └── precomp.h
│   │   ├── webupdate/
│   │   │   ├── webupdate.cpp
│   │   │   ├── webupdate.dsp
│   │   │   └── webupdatea.cpp
│   │   ├── x86env/
│   │   │   ├── x86env.cpp
│   │   │   └── x86env.dsp
│   │   ├── _validation.idt
│   │   ├── alphaenv.exe
│   │   ├── automatealphabuild.exe
│   │   ├── automatebuild.exe
│   │   ├── buildlex.cmd
│   │   ├── cabs.ini
│   │   ├── common.ver
│   │   ├── guidfiles.txt
│   │   ├── lexicons.inf
│   │   ├── lexicons.sed
│   │   ├── makeguidlib.exe
│   │   ├── makeguidlibalpha.exe
│   │   ├── makeguidlibmips.exe
│   │   ├── makeguidlibsh3.exe
│   │   ├── mscsr4.inf
│   │   ├── mscsr4d.sed
│   │   ├── mscsr4r.sed
│   │   ├── mscsr5.inf
│   │   ├── mscsr5d.sed
│   │   ├── mscsr5q.inf
│   │   ├── mscsr5r.sed
│   │   ├── mscsr5rq.sed
│   │   ├── msmlog.txt
│   │   ├── sapi5_d.sed
│   │   ├── sapi5_da.sed
│   │   ├── sapi5_r.sed
│   │   ├── sapi5_ra.sed
│   │   ├── sapi5a.sed
│   │   ├── sapi5all.inf
│   │   ├── sapi5all_d.sed
│   │   ├── sapi5all_r.sed
│   │   ├── sapi5all_rq.sed
│   │   ├── sapi5alq.inf
│   │   ├── sapi5rt.inf
│   │   ├── sapi5rt.sed
│   │   ├── sapi5sdk.inf
│   │   ├── sapi5sdk_d.sed
│   │   ├── sapi5sdk_da.sed
│   │   ├── sapi5sdk_r.sed
│   │   ├── sapi5sdk_ra.sed
│   │   ├── sapi5sym.inf
│   │   ├── srd1033.inf
│   │   ├── srd1033.sed
│   │   ├── srd1041.inf
│   │   ├── srd1041.sed
│   │   ├── srd2052.inf
│   │   ├── srd2052.sed
│   │   ├── srex.txt
│   │   ├── validate.bat
│   │   ├── verhead.h
│   │   ├── vertail.h
│   │   ├── voices.inf
│   │   ├── voices.sed
│   │   ├── webupdatealpha.exe
│   │   └── x86env.exe
│   ├── builder/
│   │   ├── loctool/
│   │   │   ├── _makereg.bat
│   │   │   ├── _test.bat
│   │   │   ├── _update.bat
│   │   │   ├── bindump.dll
│   │   │   ├── custbin.dll
│   │   │   ├── setupenu.bat
│   │   │   ├── win32cst.dll
│   │   │   └── win32wav.dll
│   │   ├── buildall.asp
│   │   ├── buildall.cmd
│   │   ├── builds.asp
│   │   ├── cleanmsm.cmd
│   │   ├── docopy.vbs
│   │   ├── filecopy.dat
│   │   ├── getblderrs.vbs
│   │   ├── makebldnum.sapi5.01.vbs
│   │   ├── makebldnum.sapi5.10.vbs
│   │   ├── makebldnum.sapi6.00.vbs
│   │   ├── makebldnum.vbs
│   │   ├── makemsi.cmd
│   │   ├── makemsm.cmd
│   │   ├── nt_build.cmd
│   │   ├── parselogs.vbs
│   │   ├── remakesetup.cmd
│   │   ├── srd1033.inf
│   │   ├── srd1033.sed
│   │   ├── srd1041.inf
│   │   ├── srd1041.sed
│   │   ├── srd2052.inf
│   │   ├── srd2052.sed
│   │   ├── ttscopyall.cmd
│   │   └── ttssetup.cmd
│   ├── ce/
│   │   ├── bin/
│   │   │   ├── makereg.bat
│   │   │   └── makereg.pl
│   │   ├── mmio/
│   │   │   ├── debug.c
│   │   │   ├── makefile
│   │   │   ├── mmio.c
│   │   │   ├── mmio.dsp
│   │   │   ├── mmio.h
│   │   │   ├── mmioi.h
│   │   │   ├── mmioriff.c
│   │   │   ├── sources
│   │   │   └── winmmi.h
│   │   ├── pb/
│   │   │   ├── oem5/
│   │   │   │   ├── apcmax.bat
│   │   │   │   └── cesysgen.bat
│   │   │   ├── oem6/
│   │   │   │   ├── apcmax.bat
│   │   │   │   └── cesysgen.bat
│   │   │   └── apcmax.cec
│   │   ├── public/
│   │   │   ├── cesysgen/
│   │   │   │   └── sources.gen
│   │   │   ├── oak/
│   │   │   │   ├── files/
│   │   │   │   │   ├── lexicon.sh
│   │   │   │   │   ├── mary.sh
│   │   │   │   │   ├── mary_ce.reg
│   │   │   │   │   ├── sapi.bib
│   │   │   │   │   ├── sapisvr.bib
│   │   │   │   │   ├── spcommon.bib
│   │   │   │   │   ├── sptts
│   │   │   │   │   ├── spttseng.bib
│   │   │   │   │   ├── sreng.bib
│   │   │   │   │   ├── testsapi
│   │   │   │   │   ├── testtts
│   │   │   │   │   ├── ttseng.bib
│   │   │   │   │   └── voiceconv.reg
│   │   │   │   └── misc/
│   │   │   │       ├── sapi5ce.cec
│   │   │   │       ├── sapi_rel.bat
│   │   │   │       ├── spttseng_rel.bat
│   │   │   │       ├── sreng_rel.bat
│   │   │   │       └── ttseng_rel.bat
│   │   │   ├── sdk/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── basetsd_ce.h
│   │   │   │   │   ├── common.ver
│   │   │   │   │   ├── crtdbg.h
│   │   │   │   │   ├── currver.inc
│   │   │   │   │   ├── mmio.h
│   │   │   │   │   ├── new
│   │   │   │   │   ├── new.h
│   │   │   │   │   ├── unknwn.h
│   │   │   │   │   ├── wincestub.h
│   │   │   │   │   └── wtypes.idl
│   │   │   │   ├── lib/
│   │   │   │   │   └── nt/
│   │   │   │   │       └── sapi.lib
│   │   │   │   └── samples/
│   │   │   │       └── cpp/
│   │   │   │           ├── basictts/
│   │   │   │           │   ├── basictts.cpp
│   │   │   │           │   ├── basictts.dsp
│   │   │   │           │   └── intro.wav
│   │   │   │           ├── engines/
│   │   │   │           │   └── tts/
│   │   │   │           │       ├── mkcevoice/
│   │   │   │           │       │   ├── as.wav
│   │   │   │           │       │   ├── blah.wav
│   │   │   │           │       │   ├── computer_s.wav
│   │   │   │           │       │   ├── default.wav
│   │   │   │           │       │   ├── enter.wav
│   │   │   │           │       │   ├── have.wav
│   │   │   │           │       │   ├── here.wav
│   │   │   │           │       │   ├── mkcevoice.cpp
│   │   │   │           │       │   ├── mkcevoice.dsp
│   │   │   │           │       │   ├── sample.wav
│   │   │   │           │       │   ├── samplevoice.vce
│   │   │   │           │       │   ├── selected.wav
│   │   │   │           │       │   ├── speak.wav
│   │   │   │           │       │   ├── spoken.wav
│   │   │   │           │       │   ├── stdafx.cpp
│   │   │   │           │       │   ├── stdafx.h
│   │   │   │           │       │   ├── text.wav
│   │   │   │           │       │   ├── the.wav
│   │   │   │           │       │   ├── to.wav
│   │   │   │           │       │   ├── tts.wav
│   │   │   │           │       │   ├── ttseng.h
│   │   │   │           │       │   ├── ttseng_i.c
│   │   │   │           │       │   ├── type.wav
│   │   │   │           │       │   ├── voice.wav
│   │   │   │           │       │   ├── wish.wav
│   │   │   │           │       │   ├── wordlist.txt
│   │   │   │           │       │   └── you.wav
│   │   │   │           │       └── regcevoice/
│   │   │   │           │           ├── regcevoice.cpp
│   │   │   │           │           ├── regcevoice.dsp
│   │   │   │           │           ├── stdafx.cpp
│   │   │   │           │           └── stdafx.h
│   │   │   │           ├── speak/
│   │   │   │           │   ├── speak.cpp
│   │   │   │           │   ├── speak.dsp
│   │   │   │           │   └── stdafx.h
│   │   │   │           └── talkback/
│   │   │   │               ├── talkback.cpp
│   │   │   │               ├── talkback.dsp
│   │   │   │               ├── talkback.ico
│   │   │   │               ├── talkback.rc
│   │   │   │               └── version.rc2
│   │   │   ├── readme.txt
│   │   │   ├── sapi5rel.bat
│   │   │   ├── slm.ini
│   │   │   ├── sources.cmn
│   │   │   ├── update_aak_oem5.bat
│   │   │   └── update_aak_oem6.bat
│   │   ├── regdata/
│   │   │   ├── data.reg
│   │   │   ├── makefile
│   │   │   ├── regdata.cpp
│   │   │   └── sources
│   │   ├── regvoices/
│   │   │   ├── makefile
│   │   │   ├── regvoices.cpp
│   │   │   ├── sources
│   │   │   ├── voices.reg
│   │   │   └── voices_new.reg
│   │   ├── rundll32/
│   │   │   ├── makefile
│   │   │   ├── rundll32.cpp
│   │   │   ├── rundll32.dsp
│   │   │   └── sources
│   │   ├── rundlltest/
│   │   │   ├── makefile
│   │   │   ├── rundll.cpp
│   │   │   └── sources
│   │   ├── samples/
│   │   │   ├── cpp/
│   │   │   │   ├── basictts/
│   │   │   │   │   ├── basictts.cpp
│   │   │   │   │   ├── intro.wav
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── engines/
│   │   │   │   │   ├── tts/
│   │   │   │   │   │   ├── mkcevoice/
│   │   │   │   │   │   │   ├── as.wav
│   │   │   │   │   │   │   ├── blah.wav
│   │   │   │   │   │   │   ├── computer_s.wav
│   │   │   │   │   │   │   ├── default.wav
│   │   │   │   │   │   │   ├── enter.wav
│   │   │   │   │   │   │   ├── have.wav
│   │   │   │   │   │   │   ├── here.wav
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── mkcevoice.cpp
│   │   │   │   │   │   │   ├── mkcevoice.dsp
│   │   │   │   │   │   │   ├── sample.wav
│   │   │   │   │   │   │   ├── samplevoice.vce
│   │   │   │   │   │   │   ├── selected.wav
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── speak.wav
│   │   │   │   │   │   │   ├── spoken.wav
│   │   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   │   ├── text.wav
│   │   │   │   │   │   │   ├── the.wav
│   │   │   │   │   │   │   ├── to.wav
│   │   │   │   │   │   │   ├── tts.wav
│   │   │   │   │   │   │   ├── type.wav
│   │   │   │   │   │   │   ├── voice.wav
│   │   │   │   │   │   │   ├── wish.wav
│   │   │   │   │   │   │   ├── wordlist.txt
│   │   │   │   │   │   │   └── you.wav
│   │   │   │   │   │   ├── regcevoice/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── regcevoice.asp
│   │   │   │   │   │   │   ├── regcevoice.cpp
│   │   │   │   │   │   │   ├── regcevoice.dsp
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   │   └── voicesample.reg
│   │   │   │   │   │   └── dirs
│   │   │   │   │   └── dirs
│   │   │   │   ├── speak/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── speak.cpp
│   │   │   │   │   └── speak.dsp
│   │   │   │   ├── talkback/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── talkback.cpp
│   │   │   │   │   └── talkback.dsp
│   │   │   │   ├── tb/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── simple.cfg
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── talkback.rc
│   │   │   │   │   └── tb.def
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── setup/
│   │   │   ├── currver.inc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── wce_all/
│   │   │   ├── wce_all.dsw
│   │   │   ├── wce_all.ncb
│   │   │   └── wce_all.opt
│   │   ├── wce_sapiguid/
│   │   │   ├── makefile
│   │   │   ├── sapiguid.c
│   │   │   ├── sources
│   │   │   ├── wce_sapiguid.dsp
│   │   │   └── wce_sapiguid.dsw
│   │   ├── wcelib/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── wcelib.cpp
│   │   │   ├── wcelib.dsp
│   │   │   ├── wcelib.dsw
│   │   │   ├── wcelib.h
│   │   │   └── wcelib_i.c
│   │   └── dirs
│   ├── common/
│   │   ├── bin/
│   │   │   ├── lexedit/
│   │   │   │   ├── lexdata/
│   │   │   │   │   └── lex.txt
│   │   │   │   ├── dlgmain.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── icon1.ico
│   │   │   │   ├── idd_main.rc
│   │   │   │   ├── lexedit_1.cpp
│   │   │   │   ├── lexedit_1.dsp
│   │   │   │   ├── lexedit_1.h
│   │   │   │   ├── lexedit_1.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── resetusr/
│   │   │   │   ├── resetusr.cpp
│   │   │   │   ├── resetusr.dsp
│   │   │   │   ├── resetusr.h
│   │   │   │   ├── resetusr.ico
│   │   │   │   ├── resetusr.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── source/
│   │   │   │   └── gdiff/
│   │   │   │       ├── cdlg.c
│   │   │   │       ├── cdlg.h
│   │   │   │       ├── dlg.c
│   │   │   │       ├── dlg.h
│   │   │   │       ├── gdiff.c
│   │   │   │       ├── gdiff.dsp
│   │   │   │       ├── gdiff.ico
│   │   │   │       ├── gdiff.rc
│   │   │   │       ├── gdiff.txt
│   │   │   │       ├── hash.c
│   │   │   │       ├── id.h
│   │   │   │       ├── inifile.c
│   │   │   │       ├── inifile.h
│   │   │   │       ├── junk.c
│   │   │   │       ├── junk.h
│   │   │   │       ├── load.c
│   │   │   │       ├── load.h
│   │   │   │       ├── mem.c
│   │   │   │       ├── mem.h
│   │   │   │       ├── print.h
│   │   │   │       ├── prtdoc.c
│   │   │   │       ├── prtdoc.h
│   │   │   │       ├── r.h
│   │   │   │       ├── rerror.c
│   │   │   │       ├── rerror.h
│   │   │   │       ├── rr.h
│   │   │   │       ├── rscanf.c
│   │   │   │       ├── rscanf.h
│   │   │   │       ├── size.c
│   │   │   │       └── size.h
│   │   │   ├── spuser/
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── spuser.cpp
│   │   │   │   ├── spuser.dsp
│   │   │   │   ├── spuser.h
│   │   │   │   ├── spuser.ico
│   │   │   │   ├── spuser.rc
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── templates/
│   │   │   │   ├── class.h
│   │   │   │   ├── function.cpp
│   │   │   │   ├── template.cpp
│   │   │   │   └── template.h
│   │   │   ├── build_all.cmd
│   │   │   ├── ccd.ini
│   │   │   ├── ccd20.zip
│   │   │   ├── compress.exe
│   │   │   ├── cue.spg
│   │   │   ├── depends.exe
│   │   │   ├── edit.js
│   │   │   ├── gd.bat
│   │   │   ├── gdiff.exe
│   │   │   ├── gdiff16.exe
│   │   │   ├── gutils.dll
│   │   │   ├── iitmagic.bat
│   │   │   ├── pickit.cmd
│   │   │   ├── rawinfo.exe
│   │   │   ├── rawread.exe
│   │   │   ├── rawwrite.exe
│   │   │   ├── sbuild.cmd
│   │   │   ├── sbuildall.cmd
│   │   │   ├── sdv.exe
│   │   │   ├── sed.exe
│   │   │   ├── shist.exe
│   │   │   ├── shist.ini
│   │   │   ├── slmcat.doc
│   │   │   ├── slmcat.exe
│   │   │   ├── sndmail.dll
│   │   │   ├── sndmail.exe
│   │   │   ├── sort.exe
│   │   │   ├── spggetroot.cmd
│   │   │   ├── spgrazzle.cmd
│   │   │   ├── srvmgr.exe
│   │   │   ├── tr.exe
│   │   │   ├── where.exe
│   │   │   ├── win32gnu.dll
│   │   │   ├── windiff.exe
│   │   │   ├── windiff.hlp
│   │   │   └── zcat.exe
│   │   ├── include/
│   │   │   ├── assertwithstack.cpp
│   │   │   ├── assertwithstack.h
│   │   │   ├── commonlx.h
│   │   │   ├── sapiarray.h
│   │   │   ├── sapisvrver.h
│   │   │   ├── sapiver.h
│   │   │   ├── spautocritseclock.h
│   │   │   ├── spautoobjectlock.h
│   │   │   ├── sphash.h
│   │   │   ├── spsapiserverhelper.inl
│   │   │   ├── spsatellite.h
│   │   │   ├── sptrycritsec.h
│   │   │   ├── spunicode.h
│   │   │   ├── streamhlp.h
│   │   │   └── stringblob.h
│   │   ├── spcommon/
│   │   │   ├── ltscart.cpp
│   │   │   ├── ltscart.h
│   │   │   ├── ltslx.cpp
│   │   │   ├── ltslx.h
│   │   │   ├── ltslx.rgs
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── spcommon.cpp
│   │   │   ├── spcommon.def
│   │   │   ├── spcommon.idl
│   │   │   ├── spcommon.rc
│   │   │   ├── spcommonver.h
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── common.inc
│   │   └── dirs
│   ├── datacollection/
│   │   ├── corpora templates/
│   │   │   └── corpora license final template.doc
│   │   ├── japanese/
│   │   │   └── acoustic_data.xls
│   │   ├── datainventory.xls
│   │   ├── how_to_order_corpora.doc
│   │   ├── noise immunity discussion.doc
│   │   ├── speaker adaptation data collection.doc
│   │   └── speech recognition data req spec.doc
│   ├── docs/
│   │   ├── release/
│   │   │   ├── chs_control_panel/
│   │   │   │   ├── sapicpl.hlp
│   │   │   │   └── speech.chm
│   │   │   ├── jpn_control_panel/
│   │   │   │   ├── sapicpl.hlp
│   │   │   │   └── speech.chm
│   │   │   ├── cd-contents.doc
│   │   │   ├── license.chm
│   │   │   ├── license.rtf
│   │   │   ├── makefile
│   │   │   ├── readme.htm
│   │   │   ├── redistrib.chm
│   │   │   ├── sapi.chm
│   │   │   ├── sapicpl.hlp
│   │   │   ├── sources
│   │   │   └── speech.chm
│   │   └── dirs
│   ├── external/
│   │   ├── include/
│   │   │   ├── tapi3.h
│   │   │   ├── tapi3err.h
│   │   │   └── tapi3if.h
│   │   └── lib/
│   │       └── i386/
│   │           ├── icap.lib
│   │           └── t3iid.lib
│   ├── lib/
│   │   └── perl/
│   │       ├── auto/
│   │       │   ├── dynaloader/
│   │       │   │   ├── autosplit.ix
│   │       │   │   ├── dl_expandspec.al
│   │       │   │   ├── dl_find_symbol_anywhere.al
│   │       │   │   └── dl_findfile.al
│   │       │   ├── io/
│   │       │   │   ├── io.bs
│   │       │   │   ├── io.exp
│   │       │   │   └── io.lib
│   │       │   ├── win32/
│   │       │   │   ├── changenotify/
│   │       │   │   │   ├── changenotify.bs
│   │       │   │   │   ├── changenotify.exp
│   │       │   │   │   └── changenotify.lib
│   │       │   │   ├── clipboard/
│   │       │   │   │   ├── clipboard.bs
│   │       │   │   │   ├── clipboard.exp
│   │       │   │   │   └── clipboard.lib
│   │       │   │   ├── console/
│   │       │   │   │   ├── console.bs
│   │       │   │   │   ├── console.exp
│   │       │   │   │   └── console.lib
│   │       │   │   ├── event/
│   │       │   │   │   ├── event.bs
│   │       │   │   │   ├── event.exp
│   │       │   │   │   └── event.lib
│   │       │   │   ├── eventlog/
│   │       │   │   │   ├── eventlog.bs
│   │       │   │   │   ├── eventlog.exp
│   │       │   │   │   └── eventlog.lib
│   │       │   │   ├── file/
│   │       │   │   │   ├── file.bs
│   │       │   │   │   ├── file.exp
│   │       │   │   │   └── file.lib
│   │       │   │   ├── filesecurity/
│   │       │   │   │   ├── filesecurity.bs
│   │       │   │   │   ├── filesecurity.exp
│   │       │   │   │   └── filesecurity.lib
│   │       │   │   ├── gui/
│   │       │   │   │   ├── gui.exp
│   │       │   │   │   ├── gui.lib
│   │       │   │   │   ├── gui.rc
│   │       │   │   │   └── gui.res
│   │       │   │   ├── internet/
│   │       │   │   │   ├── internet.bs
│   │       │   │   │   ├── internet.exp
│   │       │   │   │   └── internet.lib
│   │       │   │   ├── ipc/
│   │       │   │   │   ├── ipc.bs
│   │       │   │   │   ├── ipc.exp
│   │       │   │   │   └── ipc.lib
│   │       │   │   ├── mutex/
│   │       │   │   │   ├── mutex.bs
│   │       │   │   │   ├── mutex.exp
│   │       │   │   │   └── mutex.lib
│   │       │   │   ├── netadmin/
│   │       │   │   │   ├── netadmin.bs
│   │       │   │   │   ├── netadmin.exp
│   │       │   │   │   └── netadmin.lib
│   │       │   │   ├── netresource/
│   │       │   │   │   ├── autosplit.ix
│   │       │   │   │   ├── netresource.bs
│   │       │   │   │   ├── netresource.exp
│   │       │   │   │   └── netresource.lib
│   │       │   │   ├── odbc/
│   │       │   │   │   ├── odbc.bs
│   │       │   │   │   ├── odbc.exp
│   │       │   │   │   └── odbc.lib
│   │       │   │   ├── ole/
│   │       │   │   │   ├── ole.bs
│   │       │   │   │   ├── ole.exp
│   │       │   │   │   └── ole.lib
│   │       │   │   ├── perflib/
│   │       │   │   │   ├── autosplit.ix
│   │       │   │   │   ├── perflib.bs
│   │       │   │   │   ├── perflib.exp
│   │       │   │   │   └── perflib.lib
│   │       │   │   ├── pipe/
│   │       │   │   │   ├── pipe.bs
│   │       │   │   │   ├── pipe.exp
│   │       │   │   │   └── pipe.lib
│   │       │   │   ├── process/
│   │       │   │   │   ├── process.bs
│   │       │   │   │   ├── process.exp
│   │       │   │   │   └── process.lib
│   │       │   │   ├── registry/
│   │       │   │   │   ├── registry.bs
│   │       │   │   │   ├── registry.exp
│   │       │   │   │   └── registry.lib
│   │       │   │   ├── resource/
│   │       │   │   │   ├── autosplit.ix
│   │       │   │   │   ├── resource.bs
│   │       │   │   │   ├── resource.exp
│   │       │   │   │   └── resource.lib
│   │       │   │   ├── semaphore/
│   │       │   │   │   ├── semaphore.bs
│   │       │   │   │   ├── semaphore.exp
│   │       │   │   │   └── semaphore.lib
│   │       │   │   ├── service/
│   │       │   │   │   ├── service.bs
│   │       │   │   │   ├── service.exp
│   │       │   │   │   └── service.lib
│   │       │   │   ├── shortcut/
│   │       │   │   │   ├── shortcut.bs
│   │       │   │   │   ├── shortcut.exp
│   │       │   │   │   └── shortcut.lib
│   │       │   │   ├── sound/
│   │       │   │   │   ├── sound.bs
│   │       │   │   │   ├── sound.exp
│   │       │   │   │   └── sound.lib
│   │       │   │   ├── winerror/
│   │       │   │   │   ├── winerror.bs
│   │       │   │   │   ├── winerror.exp
│   │       │   │   │   └── winerror.lib
│   │       │   │   ├── win32.bs
│   │       │   │   ├── win32.exp
│   │       │   │   └── win32.lib
│   │       │   └── win32api/
│   │       │       ├── net/
│   │       │       │   ├── net.bs
│   │       │       │   ├── net.exp
│   │       │       │   └── net.lib
│   │       │       └── registry/
│   │       │           ├── registry.bs
│   │       │           ├── registry.exp
│   │       │           └── registry.lib
│   │       ├── file/
│   │       │   ├── spec/
│   │       │   │   ├── mac.pm
│   │       │   │   ├── os2.pm
│   │       │   │   ├── unix.pm
│   │       │   │   ├── vms.pm
│   │       │   │   └── win32.pm
│   │       │   ├── basename.pm
│   │       │   ├── checktree.pm
│   │       │   ├── compare.pm
│   │       │   ├── copy.pm
│   │       │   ├── dosglob.pm
│   │       │   ├── find.pm
│   │       │   ├── path.pm
│   │       │   ├── spec.pm
│   │       │   └── stat.pm
│   │       ├── iit/
│   │       │   ├── build.pm
│   │       │   ├── buildcomponent.pm
│   │       │   ├── buildcomponentvc.pm
│   │       │   ├── bvt.pm
│   │       │   ├── env.pm
│   │       │   ├── file.pm
│   │       │   ├── guiwrap.pm
│   │       │   ├── printl.pm
│   │       │   ├── sendhtmlmail.pm
│   │       │   ├── ssrepl.pm
│   │       │   └── util.pm
│   │       ├── io/
│   │       │   ├── file.pm
│   │       │   ├── handle.pm
│   │       │   ├── pipe.pm
│   │       │   ├── seekable.pm
│   │       │   ├── select.pm
│   │       │   └── socket.pm
│   │       ├── spg/
│   │       │   ├── build.pm
│   │       │   ├── buildall.pm
│   │       │   ├── buildcabs.pm
│   │       │   ├── buildmsi.pm
│   │       │   ├── bvt.pm
│   │       │   ├── bvtfiles.pm
│   │       │   ├── env.pm
│   │       │   ├── runbvt.pm
│   │       │   └── sapilib.pm
│   │       ├── time/
│   │       │   ├── gmtime.pm
│   │       │   ├── local.pm
│   │       │   ├── localtime.pm
│   │       │   └── tm.pm
│   │       ├── win32/
│   │       │   ├── gui/
│   │       │   │   ├── bitmapinline.pm
│   │       │   │   ├── cardlayout.pm
│   │       │   │   ├── gridlayout.pm
│   │       │   │   └── mygridlayout.pm
│   │       │   ├── ole/
│   │       │   │   ├── const.pm
│   │       │   │   ├── enum.pm
│   │       │   │   ├── lite.pm
│   │       │   │   ├── nls.pm
│   │       │   │   └── variant.pm
│   │       │   ├── changenotify.pm
│   │       │   ├── client.pl
│   │       │   ├── clipboard.pm
│   │       │   ├── console.pm
│   │       │   ├── event.pm
│   │       │   ├── eventlog.pm
│   │       │   ├── file.pm
│   │       │   ├── filesecurity.pm
│   │       │   ├── freestanding.pm
│   │       │   ├── freestanding_builder.pm
│   │       │   ├── gui.pm
│   │       │   ├── internet.pm
│   │       │   ├── ipc.pm
│   │       │   ├── mutex.pm
│   │       │   ├── netadmin.pm
│   │       │   ├── netresource.pm
│   │       │   ├── odbc.pm
│   │       │   ├── ole.pm
│   │       │   ├── perflib.pm
│   │       │   ├── pipe.pm
│   │       │   ├── process.pm
│   │       │   ├── registry.pm
│   │       │   ├── resource.pm
│   │       │   ├── semaphore.pm
│   │       │   ├── server.pl
│   │       │   ├── service.pm
│   │       │   ├── shortcut.pm
│   │       │   ├── sound.pm
│   │       │   ├── test-async.pl
│   │       │   ├── test.pl
│   │       │   ├── tieregistry.pm
│   │       │   └── winerror.pm
│   │       ├── win32api/
│   │       │   ├── net.pm
│   │       │   └── registry.pm
│   │       ├── autoloader.pm
│   │       ├── carp.pm
│   │       ├── config.pm
│   │       ├── constant.pm
│   │       ├── cwd.pm
│   │       ├── diagnostics.pm
│   │       ├── dirhandle.pm
│   │       ├── dynaloader.pm
│   │       ├── english.pm
│   │       ├── env.pm
│   │       ├── exporter.pm
│   │       ├── filehandle.pm
│   │       ├── integer.pm
│   │       ├── io.pm
│   │       ├── ole.pm
│   │       ├── re.pm
│   │       ├── selectsaver.pm
│   │       ├── selfloader.pm
│   │       ├── shell.pm
│   │       ├── strict.pm
│   │       ├── subs.pm
│   │       ├── symbol.pm
│   │       ├── universal.pm
│   │       └── vars.pm
│   ├── patch/
│   │   ├── include/
│   │   │   ├── atlbase.h
│   │   │   ├── comcat.h
│   │   │   ├── crtdbg.h
│   │   │   ├── process.h
│   │   │   ├── search.h
│   │   │   ├── servprov.h
│   │   │   └── winver.h
│   │   ├── msm/
│   │   │   └── atl.msm
│   │   └── test.reg
│   ├── sapi/
│   │   ├── cpl/
│   │   │   ├── audiodlg.cpp
│   │   │   ├── audiodlg.h
│   │   │   ├── checkmark.bmp
│   │   │   ├── cpanelwce.dsp
│   │   │   ├── cpanelwce.rc
│   │   │   ├── engine.bmp
│   │   │   ├── helpresource.h
│   │   │   ├── icon1.ico
│   │   │   ├── input.bmp
│   │   │   ├── lang.bmp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── output.bmp
│   │   │   ├── ownerdrawui.inl
│   │   │   ├── picture.cpp
│   │   │   ├── picture.h
│   │   │   ├── progressbar.cpp
│   │   │   ├── progressbar.h
│   │   │   ├── resource.h
│   │   │   ├── sapi.cpl.manifest
│   │   │   ├── sapicpl.ico
│   │   │   ├── scdrespl.ico
│   │   │   ├── silence.cpp
│   │   │   ├── silence.h
│   │   │   ├── sources
│   │   │   ├── speech.aps
│   │   │   ├── speechcpl.cpp
│   │   │   ├── speechcpl.def
│   │   │   ├── speechcpl.dsp
│   │   │   ├── speechcpl.ico
│   │   │   ├── speechcpl.rc
│   │   │   ├── speechcpl_enu.rc
│   │   │   ├── srdlg.cpp
│   │   │   ├── srdlg.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── stuff.h
│   │   │   ├── tom.h
│   │   │   ├── tom_i.c
│   │   │   ├── ttsdlg.cpp
│   │   │   ├── ttsdlg.h
│   │   │   ├── ttsmode.bmp
│   │   │   ├── ttsprop.bmp
│   │   │   └── volume01.ico
│   │   ├── cplui/
│   │   │   ├── 1041/
│   │   │   │   └── spcplui.edb
│   │   │   ├── 2052/
│   │   │   │   └── spcplui.edb
│   │   │   ├── local.mak
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── spcplui.def
│   │   │   └── spcplui.rc
│   │   ├── include/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sapi.idl
│   │   │   ├── sapiaut.idl
│   │   │   ├── sapiddk.idl
│   │   │   ├── sources
│   │   │   ├── spcollec.h
│   │   │   ├── spddkhlp.h
│   │   │   ├── spdebug.h
│   │   │   ├── sperror.h
│   │   │   ├── speventq.h
│   │   │   ├── sphelper.h
│   │   │   ├── spuihelp.h
│   │   │   └── wincestub.h
│   │   ├── lang/
│   │   │   ├── itn/
│   │   │   │   ├── chs/
│   │   │   │   │   ├── itngram_chs.cpp
│   │   │   │   │   ├── itngram_chs.def
│   │   │   │   │   ├── itngram_chs.dsp
│   │   │   │   │   ├── itngram_chs.idl
│   │   │   │   │   ├── itngram_chs.rc
│   │   │   │   │   ├── itngramver.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── test_chs.xml
│   │   │   │   │   ├── testitn_chs.cpp
│   │   │   │   │   ├── testitn_chs.h
│   │   │   │   │   ├── testitn_chs.rgs
│   │   │   │   │   └── verconv.pl
│   │   │   │   ├── eng/
│   │   │   │   │   ├── itngram.cpp
│   │   │   │   │   ├── itngram.def
│   │   │   │   │   ├── itngram.dsp
│   │   │   │   │   ├── itngram.idl
│   │   │   │   │   ├── itngram.rc
│   │   │   │   │   ├── itngram_eng.dsp
│   │   │   │   │   ├── itngramver.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── test.xml
│   │   │   │   │   ├── testitn.cpp
│   │   │   │   │   ├── testitn.h
│   │   │   │   │   └── testitn.rgs
│   │   │   │   ├── jpn/
│   │   │   │   │   ├── itngram_j.cpp
│   │   │   │   │   ├── itngram_j.def
│   │   │   │   │   ├── itngram_j.dsp
│   │   │   │   │   ├── itngram_j.idl
│   │   │   │   │   ├── itngram_j.rc
│   │   │   │   │   ├── itngramver.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── test_j.xml
│   │   │   │   │   ├── testitn_j.cpp
│   │   │   │   │   ├── testitn_j.h
│   │   │   │   │   ├── testitn_j.rgs
│   │   │   │   │   └── verconv.pl
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── lib/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sapilib.c
│   │   │   └── sources
│   │   ├── sapi/
│   │   │   ├── a_audio.cpp
│   │   │   ├── a_audio.h
│   │   │   ├── a_audioformat.rgs
│   │   │   ├── a_customstream.cpp
│   │   │   ├── a_customstream.h
│   │   │   ├── a_customstream.rgs
│   │   │   ├── a_enums.cpp
│   │   │   ├── a_enums.h
│   │   │   ├── a_filestream.cpp
│   │   │   ├── a_filestream.h
│   │   │   ├── a_filestream.rgs
│   │   │   ├── a_helpers.cpp
│   │   │   ├── a_helpers.h
│   │   │   ├── a_lexicon.cpp
│   │   │   ├── a_lexicon.h
│   │   │   ├── a_memorystream.cpp
│   │   │   ├── a_memorystream.h
│   │   │   ├── a_memorystream.rgs
│   │   │   ├── a_phbuilder.cpp
│   │   │   ├── a_phbuilder.h
│   │   │   ├── a_phbuilder.rgs
│   │   │   ├── a_reco.cpp
│   │   │   ├── a_reco.h
│   │   │   ├── a_recocp.h
│   │   │   ├── a_recoei.cpp
│   │   │   ├── a_recoei.h
│   │   │   ├── a_regdatakey.cpp
│   │   │   ├── a_resmgr.cpp
│   │   │   ├── a_spresult.cpp
│   │   │   ├── a_srgrammar.cpp
│   │   │   ├── a_srgrammar.h
│   │   │   ├── a_stream.cpp
│   │   │   ├── a_token.cpp
│   │   │   ├── a_txtsel.cpp
│   │   │   ├── a_txtsel.h
│   │   │   ├── a_txtsel.rgs
│   │   │   ├── a_voice.bmp
│   │   │   ├── a_voice.cpp
│   │   │   ├── a_voice.h
│   │   │   ├── a_voicecp.h
│   │   │   ├── a_voiceei.cpp
│   │   │   ├── a_voiceei.h
│   │   │   ├── a_waveformatex.rgs
│   │   │   ├── all.dsp
│   │   │   ├── all_core.dsp
│   │   │   ├── audiobufferqueue.h
│   │   │   ├── audiobufferqueue.inl
│   │   │   ├── audioenum.rgs
│   │   │   ├── audioin.rgs
│   │   │   ├── audioout.rgs
│   │   │   ├── audioui.cpp
│   │   │   ├── audioui.h
│   │   │   ├── audioui.rgs
│   │   │   ├── backend.cpp
│   │   │   ├── backend.h
│   │   │   ├── backend.rgs
│   │   │   ├── baseaudio.h
│   │   │   ├── baseaudio.inl
│   │   │   ├── baseaudiobuffer.cpp
│   │   │   ├── baseaudiobuffer.h
│   │   │   ├── cfgengine.cpp
│   │   │   ├── cfgengine.h
│   │   │   ├── cfgengine.rgs
│   │   │   ├── cfggrammar.cpp
│   │   │   ├── cfggrammar.h
│   │   │   ├── compressedlexicon.rgs
│   │   │   ├── dict.cpp
│   │   │   ├── dict.h
│   │   │   ├── dsaudiobuffer.cpp
│   │   │   ├── dsaudiobuffer.h
│   │   │   ├── dsaudiodevice.cpp
│   │   │   ├── dsaudiodevice.h
│   │   │   ├── dsaudioenum.cpp
│   │   │   ├── dsaudioenum.h
│   │   │   ├── dsaudioenum.rgs
│   │   │   ├── dsaudioin.cpp
│   │   │   ├── dsaudioin.h
│   │   │   ├── dsaudioin.rgs
│   │   │   ├── dsaudioout.cpp
│   │   │   ├── dsaudioout.h
│   │   │   ├── dsaudioout.rgs
│   │   │   ├── fmtconv.cpp
│   │   │   ├── fmtconv.h
│   │   │   ├── fmtconv.rgs
│   │   │   ├── frontaux.h
│   │   │   ├── frontend.cpp
│   │   │   ├── frontend.h
│   │   │   ├── frontend.inl
│   │   │   ├── frontend.rgs
│   │   │   ├── handletable.h
│   │   │   ├── huffd.cpp
│   │   │   ├── huffd.h
│   │   │   ├── iprecoctxt.rgs
│   │   │   ├── itnprocessor.cpp
│   │   │   ├── itnprocessor.h
│   │   │   ├── itnprocessor.rgs
│   │   │   ├── lexicon.cpp
│   │   │   ├── lexicon.h
│   │   │   ├── lexicon.rgs
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mmaudiobuffer.cpp
│   │   │   ├── mmaudiobuffer.h
│   │   │   ├── mmaudiodevice.cpp
│   │   │   ├── mmaudiodevice.h
│   │   │   ├── mmaudioenum.cpp
│   │   │   ├── mmaudioenum.h
│   │   │   ├── mmaudioin.cpp
│   │   │   ├── mmaudioin.h
│   │   │   ├── mmaudioout.cpp
│   │   │   ├── mmaudioout.h
│   │   │   ├── mmaudioutils.h
│   │   │   ├── mmmixerline.cpp
│   │   │   ├── mmmixerline.h
│   │   │   ├── nullconv.cpp
│   │   │   ├── nullconv.h
│   │   │   ├── nullconv.rgs
│   │   │   ├── objecttoken.cpp
│   │   │   ├── objecttoken.h
│   │   │   ├── objecttoken.rgs
│   │   │   ├── objecttokenattribparser.cpp
│   │   │   ├── objecttokenattribparser.h
│   │   │   ├── objecttokencategory.cpp
│   │   │   ├── objecttokencategory.h
│   │   │   ├── objecttokencategory.rgs
│   │   │   ├── objecttokenenumbuilder.cpp
│   │   │   ├── objecttokenenumbuilder.h
│   │   │   ├── objecttokenenumbuilder.rgs
│   │   │   ├── phoneconv.cpp
│   │   │   ├── phoneconv.h
│   │   │   ├── phoneconv.rgs
│   │   │   ├── phonemap.bin
│   │   │   ├── queuenode.h
│   │   │   ├── recoctxt.cpp
│   │   │   ├── recoctxt.h
│   │   │   ├── recoctxt.rgs
│   │   │   ├── recognizer.cpp
│   │   │   ├── recognizer.h
│   │   │   ├── recognizer.rgs
│   │   │   ├── recplayaudio.cpp
│   │   │   ├── recplayaudio.h
│   │   │   ├── recplayaudio.rgs
│   │   │   ├── regdatakey.cpp
│   │   │   ├── regdatakey.h
│   │   │   ├── regdatakey.rgs
│   │   │   ├── reghelpers.h
│   │   │   ├── resource.h
│   │   │   ├── resultheader.h
│   │   │   ├── rwlock.cpp
│   │   │   ├── rwlock.h
│   │   │   ├── sapi.cpp
│   │   │   ├── sapi.def
│   │   │   ├── sapi.dsp
│   │   │   ├── sapi.rc
│   │   │   ├── sapia.dsp
│   │   │   ├── sapiint.idl
│   │   │   ├── sapilib.c
│   │   │   ├── sapilib.dsp
│   │   │   ├── sapips.def
│   │   │   ├── sapips.mk
│   │   │   ├── sapiwce.dsp
│   │   │   ├── sources
│   │   │   ├── spatl.h
│   │   │   ├── spautoevent.h
│   │   │   ├── spautohandle.h
│   │   │   ├── spautomutex.h
│   │   │   ├── spcommunicator.cpp
│   │   │   ├── spcommunicator.h
│   │   │   ├── spcommunicator.rgs
│   │   │   ├── spcontainednotify.h
│   │   │   ├── spguid.c
│   │   │   ├── spinthlp.h
│   │   │   ├── spmagicmutex.h
│   │   │   ├── spnotify.cpp
│   │   │   ├── spnotify.h
│   │   │   ├── spnotify.rgs
│   │   │   ├── spobjectref.h
│   │   │   ├── spphrase.cpp
│   │   │   ├── spphrase.h
│   │   │   ├── spphrase.rgs
│   │   │   ├── spphrasealt.cpp
│   │   │   ├── spphrasealt.h
│   │   │   ├── spresmgr.cpp
│   │   │   ├── spresmgr.h
│   │   │   ├── spresmgr.rgs
│   │   │   ├── spresult.cpp
│   │   │   ├── spresult.h
│   │   │   ├── spsapiserver.cpp
│   │   │   ├── spsapiserver.h
│   │   │   ├── spsapiserver.rgs
│   │   │   ├── spsemaphore.h
│   │   │   ├── spserverpr.cpp
│   │   │   ├── spserverpr.h
│   │   │   ├── spvoice.cpp
│   │   │   ├── spvoice.h
│   │   │   ├── spvoice.rgs
│   │   │   ├── spvoicexml.h
│   │   │   ├── sraudio.cpp
│   │   │   ├── sraudio.h
│   │   │   ├── srevent.cpp
│   │   │   ├── srevent.h
│   │   │   ├── srgrammar.cpp
│   │   │   ├── srgrammar.h
│   │   │   ├── srproxies.h
│   │   │   ├── srrecoinst.cpp
│   │   │   ├── srrecoinst.h
│   │   │   ├── srrecoinst.rgs
│   │   │   ├── srrecoinstctxt.cpp
│   │   │   ├── srrecoinstctxt.h
│   │   │   ├── srrecoinstgrammar.cpp
│   │   │   ├── srrecoinstgrammar.h
│   │   │   ├── srrecomaster.cpp
│   │   │   ├── srrecomaster.h
│   │   │   ├── srrecomaster.rgs
│   │   │   ├── srtask.cpp
│   │   │   ├── srtask.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── stringhlp.h
│   │   │   ├── taskmgr.cpp
│   │   │   ├── taskmgr.h
│   │   │   ├── taskmgr.rgs
│   │   │   ├── uncompressedlexicon.rgs
│   │   │   ├── vendorlx.cpp
│   │   │   ├── vendorlx.h
│   │   │   ├── wavstream.cpp
│   │   │   ├── wavstream.h
│   │   │   ├── wavstream.rgs
│   │   │   ├── wceiids.c
│   │   │   ├── xmlparse.cpp
│   │   │   └── xmlparser.h
│   │   ├── sapisvr/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── sapisvr.cpp
│   │   │   ├── sapisvr.dsp
│   │   │   ├── sapisvr.rc
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── tools/
│   │   │   ├── bin/
│   │   │   │   ├── gc.exe
│   │   │   │   ├── msvcrtd.dll
│   │   │   │   └── regdata.exe
│   │   │   ├── cfgdump/
│   │   │   │   ├── cfgdump.cpp
│   │   │   │   ├── cfgdump.dsp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── gc/
│   │   │   │   ├── gc.cpp
│   │   │   │   ├── gc.dsp
│   │   │   │   ├── gc.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── version.rc2
│   │   │   ├── gramcomp/
│   │   │   │   ├── comp.cpp
│   │   │   │   ├── comp.h
│   │   │   │   ├── gramcomp.cpp
│   │   │   │   ├── gramcomp.dsp
│   │   │   │   ├── gramcomp.ico
│   │   │   │   ├── gramcomp.rc
│   │   │   │   ├── gramcomp_ntbuild.dsp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── resource.h
│   │   │   │   ├── small.ico
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── tom_i.c
│   │   │   └── dirs
│   │   └── dirs
│   ├── setup/
│   │   ├── installer/
│   │   │   ├── ca_srdata/
│   │   │   │   ├── ca_srdata.cpp
│   │   │   │   ├── ca_srdata.def
│   │   │   │   ├── ca_srdata.dsp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── debug/
│   │   │   │   ├── 1033/
│   │   │   │   │   ├── sp5/
│   │   │   │   │   │   ├── sp5.ini
│   │   │   │   │   │   ├── sp5.ism
│   │   │   │   │   │   ├── sp5.sln
│   │   │   │   │   │   └── sp5.wip
│   │   │   │   │   ├── sp5ccint/
│   │   │   │   │   │   ├── sp5ccint.ini
│   │   │   │   │   │   └── sp5ccint.ism
│   │   │   │   │   ├── sp5dcint/
│   │   │   │   │   │   ├── sp5dcint.ini
│   │   │   │   │   │   └── sp5dcint.ism
│   │   │   │   │   ├── sp5intl/
│   │   │   │   │   │   ├── sp5intl.ini
│   │   │   │   │   │   ├── sp5intl.ism
│   │   │   │   │   │   ├── sp5intl.sln
│   │   │   │   │   │   └── sp5intl.wip
│   │   │   │   │   ├── sp5itn/
│   │   │   │   │   │   ├── sp5itn.ini
│   │   │   │   │   │   ├── sp5itn.ism
│   │   │   │   │   │   ├── sp5itn.sln
│   │   │   │   │   │   └── sp5itn.wip
│   │   │   │   │   ├── sp5sr/
│   │   │   │   │   │   ├── sp5sr.ini
│   │   │   │   │   │   ├── sp5sr.ism
│   │   │   │   │   │   ├── sp5sr.sln
│   │   │   │   │   │   └── sp5sr.wip
│   │   │   │   │   ├── sp5ttint/
│   │   │   │   │   │   ├── sp5ttint.ini
│   │   │   │   │   │   ├── sp5ttint.ism
│   │   │   │   │   │   ├── sp5ttint.sln
│   │   │   │   │   │   └── sp5ttint.wip
│   │   │   │   │   ├── sp5ttintxp/
│   │   │   │   │   │   ├── sp5ttintxp.ini
│   │   │   │   │   │   └── sp5ttintxp.ism
│   │   │   │   │   └── spcommon/
│   │   │   │   │       ├── spcommon.ini
│   │   │   │   │       └── spcommon.ism
│   │   │   │   ├── 1041/
│   │   │   │   │   ├── sp5ccint/
│   │   │   │   │   │   ├── sp5ccint.ini
│   │   │   │   │   │   └── sp5ccint.ism
│   │   │   │   │   ├── sp5dcint/
│   │   │   │   │   │   ├── sp5dcint.ini
│   │   │   │   │   │   └── sp5dcint.ism
│   │   │   │   │   ├── sp5intl/
│   │   │   │   │   │   ├── sp5intl.ini
│   │   │   │   │   │   ├── sp5intl.ism
│   │   │   │   │   │   ├── sp5intl.sln
│   │   │   │   │   │   └── sp5intl.wip
│   │   │   │   │   └── sp5itn/
│   │   │   │   │       ├── sp5itn.ini
│   │   │   │   │       ├── sp5itn.ism
│   │   │   │   │       ├── sp5itn.sln
│   │   │   │   │       └── sp5itn.wip
│   │   │   │   ├── 2052/
│   │   │   │   │   ├── sp5ccint/
│   │   │   │   │   │   ├── sp5ccint.ini
│   │   │   │   │   │   └── sp5ccint.ism
│   │   │   │   │   ├── sp5dcint/
│   │   │   │   │   │   ├── sp5dcint.ini
│   │   │   │   │   │   └── sp5dcint.ism
│   │   │   │   │   ├── sp5intl/
│   │   │   │   │   │   ├── sp5intl.ini
│   │   │   │   │   │   └── sp5intl.ism
│   │   │   │   │   ├── sp5itn/
│   │   │   │   │   │   ├── sp5itn.ini
│   │   │   │   │   │   └── sp5itn.ism
│   │   │   │   │   └── sp5ttint/
│   │   │   │   │       ├── debug/
│   │   │   │   │       │   └── spttschs.dll
│   │   │   │   │       ├── sp5ttint.ini
│   │   │   │   │       └── sp5ttint.ism
│   │   │   │   ├── sdk/
│   │   │   │   │   ├── dos.ico
│   │   │   │   │   ├── sp5sdk.ini
│   │   │   │   │   ├── sp5sdk.ism
│   │   │   │   │   ├── sp5sdk.sln
│   │   │   │   │   └── sp5sdk.wip
│   │   │   │   ├── buildmsis.bat
│   │   │   │   ├── buildmsms.bat
│   │   │   │   └── readme.txt
│   │   │   ├── lh/
│   │   │   │   ├── 1033/
│   │   │   │   │   ├── lhttint.msm
│   │   │   │   │   ├── relenunote.rtf
│   │   │   │   │   └── tts3000sapi5drop47.doc
│   │   │   │   ├── 1041/
│   │   │   │   │   ├── lhttint.msm
│   │   │   │   │   ├── reljpjnote.rtf
│   │   │   │   │   └── tts3000sapi5drop47.doc
│   │   │   │   └── shared/
│   │   │   │       └── lhtts3000shared.msm
│   │   │   ├── regcpl/
│   │   │   │   ├── makefile
│   │   │   │   ├── regcpl.cpp
│   │   │   │   ├── regcpl.dsp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── release/
│   │   │   │   ├── 1033/
│   │   │   │   │   ├── sp5/
│   │   │   │   │   │   ├── sp5.ini
│   │   │   │   │   │   ├── sp5.ism
│   │   │   │   │   │   ├── sp5.sln
│   │   │   │   │   │   └── sp5.wip
│   │   │   │   │   ├── sp5ccint/
│   │   │   │   │   │   ├── sp5ccint.ini
│   │   │   │   │   │   ├── sp5ccint.ism
│   │   │   │   │   │   ├── sp5ccint.sln
│   │   │   │   │   │   └── sp5ccint.wip
│   │   │   │   │   ├── sp5dcint/
│   │   │   │   │   │   ├── sp5dcint.ini
│   │   │   │   │   │   ├── sp5dcint.ism
│   │   │   │   │   │   ├── sp5dcint.sln
│   │   │   │   │   │   └── sp5dcint.wip
│   │   │   │   │   ├── sp5intl/
│   │   │   │   │   │   ├── sp5intl.ini
│   │   │   │   │   │   ├── sp5intl.ism
│   │   │   │   │   │   ├── sp5intl.sln
│   │   │   │   │   │   └── sp5intl.wip
│   │   │   │   │   ├── sp5itn/
│   │   │   │   │   │   ├── sp5itn.ini
│   │   │   │   │   │   ├── sp5itn.ism
│   │   │   │   │   │   ├── sp5itn.sln
│   │   │   │   │   │   └── sp5itn.wip
│   │   │   │   │   ├── sp5sr/
│   │   │   │   │   │   ├── sp5sr.ini
│   │   │   │   │   │   ├── sp5sr.ism
│   │   │   │   │   │   ├── sp5sr.sln
│   │   │   │   │   │   └── sp5sr.wip
│   │   │   │   │   ├── sp5ttint/
│   │   │   │   │   │   ├── sp5ttint.ini
│   │   │   │   │   │   ├── sp5ttint.ism
│   │   │   │   │   │   ├── sp5ttint.sln
│   │   │   │   │   │   └── sp5ttint.wip
│   │   │   │   │   ├── sp5ttintxp/
│   │   │   │   │   │   ├── sp5ttintxp.ini
│   │   │   │   │   │   └── sp5ttintxp.ism
│   │   │   │   │   └── spcommon/
│   │   │   │   │       ├── spcommon.ini
│   │   │   │   │       └── spcommon.ism
│   │   │   │   ├── 1041/
│   │   │   │   │   ├── sp5ccint/
│   │   │   │   │   │   ├── sp5ccint.ini
│   │   │   │   │   │   ├── sp5ccint.ism
│   │   │   │   │   │   ├── sp5ccint.sln
│   │   │   │   │   │   └── sp5ccint.wip
│   │   │   │   │   ├── sp5dcint/
│   │   │   │   │   │   ├── sp5dcint.ini
│   │   │   │   │   │   ├── sp5dcint.ism
│   │   │   │   │   │   ├── sp5dcint.sln
│   │   │   │   │   │   └── sp5dcint.wip
│   │   │   │   │   ├── sp5intl/
│   │   │   │   │   │   ├── sp5intl.ini
│   │   │   │   │   │   ├── sp5intl.ism
│   │   │   │   │   │   ├── sp5intl.sln
│   │   │   │   │   │   └── sp5intl.wip
│   │   │   │   │   └── sp5itn/
│   │   │   │   │       ├── sp5itn.ini
│   │   │   │   │       ├── sp5itn.ism
│   │   │   │   │       ├── sp5itn.sln
│   │   │   │   │       └── sp5itn.wip
│   │   │   │   ├── 2052/
│   │   │   │   │   ├── sp5ccint/
│   │   │   │   │   │   ├── sp5ccint.ini
│   │   │   │   │   │   ├── sp5ccint.ism
│   │   │   │   │   │   ├── sp5ccint.sln
│   │   │   │   │   │   └── sp5ccint.wip
│   │   │   │   │   ├── sp5dcint/
│   │   │   │   │   │   ├── sp5dcint.ini
│   │   │   │   │   │   ├── sp5dcint.ism
│   │   │   │   │   │   ├── sp5dcint.sln
│   │   │   │   │   │   └── sp5dcint.wip
│   │   │   │   │   ├── sp5intl/
│   │   │   │   │   │   ├── sp5intl.ini
│   │   │   │   │   │   └── sp5intl.ism
│   │   │   │   │   ├── sp5itn/
│   │   │   │   │   │   ├── sp5itn.ini
│   │   │   │   │   │   └── sp5itn.ism
│   │   │   │   │   └── sp5ttint/
│   │   │   │   │       ├── release/
│   │   │   │   │       │   └── spttschs.dll
│   │   │   │   │       ├── sp5ttint.ini
│   │   │   │   │       └── sp5ttint.ism
│   │   │   │   ├── moresetups/
│   │   │   │   │   └── dict/
│   │   │   │   │       └── 1041/
│   │   │   │   │           └── dict_j.ism
│   │   │   │   ├── sdk/
│   │   │   │   │   ├── dos.ico
│   │   │   │   │   ├── sp5sdk.ini
│   │   │   │   │   ├── sp5sdk.ism
│   │   │   │   │   ├── sp5sdk.sln
│   │   │   │   │   └── sp5sdk.wip
│   │   │   │   ├── buildmsis.bat
│   │   │   │   ├── buildmsms.bat
│   │   │   │   └── readme.txt
│   │   │   ├── dirs
│   │   │   └── isfileloc.txt
│   │   └── dirs
│   ├── setup_embedded/
│   │   ├── _microsoft_text_to_speech_engine_component_description.htm
│   │   ├── _microsoft_text_to_speech_voice_component_description.htm
│   │   ├── _sapi_common_component_description.htm
│   │   ├── _sapi_core_component_description.htm
│   │   ├── _speech_properties_control_panel_component_description.htm
│   │   ├── common.inf
│   │   ├── core.inf
│   │   ├── cpl.inf
│   │   ├── makefile
│   │   ├── sapicommon_{885b061f-0659-479c-9b58-10bc9c04945d}.sld
│   │   ├── sapicore_{b44a59dd-a497-4547-adb2-c0d3a8a9af90}.sld
│   │   ├── sapicpl_{fa87f020-28cf-4463-8460-36fb64a7fb2d}.sld
│   │   ├── sapitts_{ff13770d-ab10-4e17-bfb2-eb68847e3896}.sld
│   │   ├── sapivoicesam_{ea3688bf-f02b-4004-8d2f-a697214c62f5}.sld
│   │   ├── sources
│   │   ├── tts.inf
│   │   └── voice.inf
│   ├── setup_whistler/
│   │   ├── comdata.inf
│   │   ├── expand.awk
│   │   ├── initreg.bat
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── makemanifest.awk
│   │   ├── makemanifest.bat
│   │   ├── makereg.bat
│   │   ├── reg.awk
│   │   ├── reginf.sed
│   │   ├── sapi.manifest
│   │   ├── sapi50-51inxdiff.txt
│   │   ├── sapi50-51regdiff.txt
│   │   ├── sapi50regdiff.txt
│   │   ├── sapicom.inf
│   │   ├── sapireg.orig.txt
│   │   ├── sources
│   │   ├── sr1033.inf
│   │   ├── sr1041.inf
│   │   ├── sr2052.inf
│   │   ├── srplacefil.txt
│   │   ├── testreg.bat
│   │   └── windows.sed
│   ├── spcrt/
│   │   ├── a_env.obj
│   │   ├── a_map.obj
│   │   ├── a_str.obj
│   │   ├── chkesp.obj
│   │   ├── chkstk.obj
│   │   ├── crt.cpp
│   │   ├── crt.h
│   │   ├── crt0dat.obj
│   │   ├── crt0init.obj
│   │   ├── crt0msg.obj
│   │   ├── crtmbox.obj
│   │   ├── dllcrt0.obj
│   │   ├── exsup.obj
│   │   ├── exsup3.obj
│   │   ├── ftol.obj
│   │   ├── heapinit.obj
│   │   ├── ioinit.obj
│   │   ├── mbctype.obj
│   │   ├── memcmp.obj
│   │   ├── memcpy.obj
│   │   ├── memmove.obj
│   │   ├── memset.obj
│   │   ├── mlock.obj
│   │   ├── nlsdata2.obj
│   │   ├── sbheap.obj
│   │   ├── spcrt.dsp
│   │   ├── stdargv.obj
│   │   ├── stdenvp.obj
│   │   ├── tidtable.obj
│   │   ├── ullshr.obj
│   │   └── winxfltr.obj
│   ├── src/
│   │   ├── docs/
│   │   │   └── sharedreco.vsd
│   │   ├── lexicon/
│   │   │   ├── data/
│   │   │   │   ├── 1041sapimap.h
│   │   │   │   ├── 2052sapimap.h
│   │   │   │   ├── exptolex.pl
│   │   │   │   ├── llts1041.lxa
│   │   │   │   ├── lsr1033.lxa
│   │   │   │   ├── lsr1033.txt
│   │   │   │   ├── lsr1041.lxa
│   │   │   │   ├── lsr1041.txt
│   │   │   │   ├── lsr2052.lxa
│   │   │   │   ├── lsr2052.txt
│   │   │   │   ├── lts1033.map
│   │   │   │   ├── ltts1033.lxa
│   │   │   │   ├── ltts1033.txt
│   │   │   │   ├── map1033.txt
│   │   │   │   ├── ms1033ltsmap.h
│   │   │   │   ├── ms1033srmap.h
│   │   │   │   ├── ms1033srvendormap.h
│   │   │   │   ├── ms1033ttsmap.h
│   │   │   │   ├── mscsr.lts
│   │   │   │   ├── mscsr_jpn.lts
│   │   │   │   ├── mscsr_jpn.q
│   │   │   │   ├── n1033tts.lxa
│   │   │   │   ├── new51.lts
│   │   │   │   ├── r1033sr.lxa
│   │   │   │   ├── r1033tts.lxa
│   │   │   │   ├── r2052sr.lxa
│   │   │   │   ├── sr1033.map
│   │   │   │   └── tts1033.map
│   │   │   ├── lexapi/
│   │   │   │   ├── bldbackup.cpp
│   │   │   │   ├── cdict.cpp
│   │   │   │   ├── cdict.h
│   │   │   │   ├── cf.cpp
│   │   │   │   ├── cf.h
│   │   │   │   ├── clexicon.h
│   │   │   │   ├── clookup.cpp
│   │   │   │   ├── clts.cpp
│   │   │   │   ├── crwlock.cpp
│   │   │   │   ├── crwlock.h
│   │   │   │   ├── guids.h
│   │   │   │   ├── guidseg.cpp
│   │   │   │   ├── huffc.cpp
│   │   │   │   ├── huffc.h
│   │   │   │   ├── huffd.cpp
│   │   │   │   ├── huffd.h
│   │   │   │   ├── lexapi.def
│   │   │   │   ├── lexapi.dsp
│   │   │   │   ├── lexapi.dsw
│   │   │   │   ├── lexapi.h
│   │   │   │   ├── lexapi.idl
│   │   │   │   ├── lexapi.reg
│   │   │   │   ├── lexapi_i.c
│   │   │   │   ├── lexhdr.h
│   │   │   │   ├── lexicon.cpp
│   │   │   │   ├── ltscart.cpp
│   │   │   │   ├── ltscart.h
│   │   │   │   ├── managers.cpp
│   │   │   │   ├── managers.h
│   │   │   │   ├── msgenlex.h
│   │   │   │   ├── precompiled.cpp
│   │   │   │   ├── precompiled.h
│   │   │   │   ├── util.cpp
│   │   │   │   └── util.h
│   │   │   ├── test/
│   │   │   │   └── apitest/
│   │   │   │       └── main.cpp
│   │   │   └── tools/
│   │   │       ├── bldlts/
│   │   │       │   ├── bldlts.dsp
│   │   │       │   ├── bldlts.dsw
│   │   │       │   ├── bldlts.ncb
│   │   │       │   ├── bldlts.opt
│   │   │       │   ├── main.cpp
│   │   │       │   └── makefile
│   │   │       ├── bldltsrules/
│   │   │       │   ├── bldlts.bat
│   │   │       │   ├── cart.bat
│   │   │       │   ├── cartone.bat
│   │   │       │   ├── comp.bat
│   │   │       │   ├── complts.log
│   │   │       │   ├── letter.q
│   │   │       │   ├── letter.sym
│   │   │       │   ├── ltsbuild.bat
│   │   │       │   ├── mscsr.lts
│   │   │       │   ├── phone.q
│   │   │       │   ├── phone.sym
│   │   │       │   ├── test.bat
│   │   │       │   ├── train.smp
│   │   │       │   ├── trntest.dic
│   │   │       │   ├── trntest.log
│   │   │       │   ├── trntest.out
│   │   │       │   ├── trntest.wrd
│   │   │       │   └── unstress.rul
│   │   │       ├── bldvendor/
│   │   │       │   ├── bldvendor.cpp
│   │   │       │   ├── bldvendor.dsp
│   │   │       │   ├── bldvendor.dsw
│   │   │       │   ├── bldvendor.ncb
│   │   │       │   ├── bldvendor.opt
│   │   │       │   ├── huffc.cpp
│   │   │       │   ├── huffc.h
│   │   │       │   ├── lexguids.cpp
│   │   │       │   ├── lexguids.h
│   │   │       │   ├── makefile
│   │   │       │   └── sources
│   │   │       ├── isweeknd/
│   │   │       │   ├── isweeknd.cpp
│   │   │       │   ├── isweeknd.dsp
│   │   │       │   ├── isweeknd.dsw
│   │   │       │   ├── isweeknd.ncb
│   │   │       │   ├── isweeknd.opt
│   │   │       │   ├── makefile
│   │   │       │   └── mssccprj.scc
│   │   │       └── regdata/
│   │   │           ├── makefile
│   │   │           ├── regdata.cpp
│   │   │           ├── regdata.dsp
│   │   │           └── sources
│   │   ├── srsvr/
│   │   │   ├── resource.h
│   │   │   ├── spipcmgr.cpp
│   │   │   ├── spipcmgr.h
│   │   │   ├── spserver.cpp
│   │   │   ├── spserver.h
│   │   │   ├── spserver.rgs
│   │   │   ├── spsvr.cpp
│   │   │   ├── spsvr.dsp
│   │   │   ├── spsvr.idl
│   │   │   ├── spsvr.rc
│   │   │   ├── spsvr.rgs
│   │   │   ├── srsvr.h
│   │   │   ├── srsvrwce.dsp
│   │   │   ├── srtask.cpp
│   │   │   ├── srtask.h
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   └── tts/
│   │       ├── common/
│   │       │   ├── fmtconvert/
│   │       │   │   └── fmtconvert.dsp
│   │       │   ├── getopt/
│   │       │   │   └── getopt.dsp
│   │       │   ├── sigproc/
│   │       │   │   └── sigproc.dsp
│   │       │   └── vapiio/
│   │       │       └── vapiio.dsp
│   │       ├── msprompteng/
│   │       │   ├── msprompteng.dsp
│   │       │   ├── mspromptengps.def
│   │       │   ├── msscpctl.h
│   │       │   ├── prompts_main.vdb
│   │       │   └── rules.js
│   │       ├── msttsdrv/
│   │       │   ├── tools/
│   │       │   │   └── ttsdbginfo.dsp
│   │       │   ├── voices/
│   │       │   │   └── regvoices/
│   │       │   │       └── regvoices.dsp
│   │       │   ├── spttseng.dsp
│   │       │   └── spttswce.dsp
│   │       ├── regprompt/
│   │       │   └── regprompt.dsp
│   │       ├── tools/
│   │       │   └── usearch/
│   │       │       └── usearch.dsp
│   │       └── truetalk/
│   │           ├── backend/
│   │           │   └── backend.dsp
│   │           ├── regvoices/
│   │           │   └── regvoices.dsp
│   │           ├── sptruetalk/
│   │           │   └── sptruetalk.dsp
│   │           ├── all.dsp
│   │           ├── mksetup.bat
│   │           ├── spg-ta-tts.ism
│   │           └── truetalk.dsw
│   ├── tools/
│   │   ├── lexedit/
│   │   │   ├── lexdata/
│   │   │   │   └── lex.txt
│   │   │   ├── dlgmain.cpp
│   │   │   ├── globals.h
│   │   │   ├── icon1.ico
│   │   │   ├── idd_main.rc
│   │   │   ├── lexedit_1.cpp
│   │   │   ├── lexedit_1.dsp
│   │   │   ├── lexedit_1.h
│   │   │   ├── lexedit_1.rc
│   │   │   ├── resource.h
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── resetusr/
│   │   │   ├── resetusr.cpp
│   │   │   ├── resetusr.dsp
│   │   │   ├── resetusr.h
│   │   │   ├── resetusr.ico
│   │   │   ├── resetusr.rc
│   │   │   ├── resource.h
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── spuser/
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── spuser.cpp
│   │   │   ├── spuser.dsp
│   │   │   ├── spuser.h
│   │   │   ├── spuser.ico
│   │   │   ├── spuser.rc
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── templates/
│   │   │   ├── class.h
│   │   │   ├── function.cpp
│   │   │   ├── template.cpp
│   │   │   └── template.h
│   │   └── msiquery.exe
│   ├── tts/
│   │   ├── build/
│   │   │   ├── data/
│   │   │   │   ├── promptvoice.ini
│   │   │   │   ├── promptvoice.ism
│   │   │   │   ├── truetalk diane.ini
│   │   │   │   ├── truetalk diane.ism
│   │   │   │   ├── truetalk mary.ini
│   │   │   │   ├── truetalk mary.ism
│   │   │   │   ├── truetalk simon.ini
│   │   │   │   └── truetalk simon.ism
│   │   │   ├── debug/
│   │   │   │   ├── basic truetalk.ini
│   │   │   │   ├── basic truetalk.ism
│   │   │   │   ├── msentropic.ini
│   │   │   │   ├── msentropic.ism
│   │   │   │   ├── prompt core.ini
│   │   │   │   ├── prompt core.ism
│   │   │   │   ├── prompteng.ism
│   │   │   │   └── ttsall.ism
│   │   │   └── release/
│   │   │       ├── basic truetalk.ini
│   │   │       ├── basic truetalk.ism
│   │   │       ├── msentropic.ini
│   │   │       ├── msentropic.ism
│   │   │       ├── prompt core.ini
│   │   │       ├── prompt core.ism
│   │   │       ├── prompteng.ism
│   │   │       └── ttsall.ism
│   │   ├── common/
│   │   │   ├── fmtconvert/
│   │   │   │   ├── fmtconvert.cpp
│   │   │   │   ├── fmtconvert.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── getopt/
│   │   │   │   ├── getopt.cpp
│   │   │   │   ├── getopt.dsp
│   │   │   │   ├── getopt.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── localttsenginesite/
│   │   │   │   ├── localttsenginesite.cpp
│   │   │   │   ├── localttsenginesite.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── sigproc/
│   │   │   │   ├── bispectrum.cpp
│   │   │   │   ├── lpc.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── nid.cpp
│   │   │   │   ├── resample.cpp
│   │   │   │   ├── sigproc.cpp
│   │   │   │   ├── sigproc.dsp
│   │   │   │   ├── sigproc.h
│   │   │   │   ├── sigprocint.h
│   │   │   │   ├── sources
│   │   │   │   └── window.cpp
│   │   │   ├── tsm/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tsm.cpp
│   │   │   │   └── tsm.h
│   │   │   ├── vapiio/
│   │   │   │   ├── alaw_ulaw.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── vapiio.cpp
│   │   │   │   ├── vapiio.dsp
│   │   │   │   ├── vapiio.h
│   │   │   │   └── vapiioint.h
│   │   │   ├── commonall.dsp
│   │   │   └── dirs
│   │   ├── ms_entropic/
│   │   │   ├── perf/
│   │   │   │   ├── sources
│   │   │   │   ├── ttsperf.cpp
│   │   │   │   ├── ttsperf.h
│   │   │   │   ├── ttsperf.ini
│   │   │   │   └── ttsperf.reg
│   │   │   ├── regvoices/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── regvoices.cpp
│   │   │   │   └── sources
│   │   │   ├── alloops.cpp
│   │   │   ├── alloops.h
│   │   │   ├── alphanorm.cpp
│   │   │   ├── data.bak
│   │   │   ├── data.cpp
│   │   │   ├── datenorm.cpp
│   │   │   ├── disambig.cpp
│   │   │   ├── dlldata.c
│   │   │   ├── duration.cpp
│   │   │   ├── feedchain.h
│   │   │   ├── frontend.cpp
│   │   │   ├── frontend.h
│   │   │   ├── mainnorm.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── miscdata.bak
│   │   │   ├── miscdata.cpp
│   │   │   ├── miscnorm.cpp
│   │   │   ├── morph.cpp
│   │   │   ├── morph.h
│   │   │   ├── ms_entropic.dsp
│   │   │   ├── ms_entropic.dsw
│   │   │   ├── ms_entropicengine.cpp
│   │   │   ├── ms_entropicengine.def
│   │   │   ├── ms_entropicengine.idl
│   │   │   ├── ms_entropicengine.rc
│   │   │   ├── normdata.cpp
│   │   │   ├── normdata.h
│   │   │   ├── numnorm.cpp
│   │   │   ├── perfmon.cpp
│   │   │   ├── perfmon.h
│   │   │   ├── pitchprosody.cpp
│   │   │   ├── resource.h
│   │   │   ├── sentitemmemory.h
│   │   │   ├── sources
│   │   │   ├── spttsengdebug.h
│   │   │   ├── spttsengui.cpp
│   │   │   ├── spttsengui.h
│   │   │   ├── spttsengui.rgs
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── stdsentenum.cpp
│   │   │   ├── stdsentenum.h
│   │   │   ├── syllabletagger.cpp
│   │   │   ├── timenorm.cpp
│   │   │   ├── ttsengine.cpp
│   │   │   ├── ttsengine.h
│   │   │   ├── ttsengine.rgs
│   │   │   ├── ttspropertiesdialog.cpp
│   │   │   ├── ttspropertiesdialog.h
│   │   │   ├── vdataobj.rgs
│   │   │   ├── voicedataobj.cpp
│   │   │   └── voicedataobj.h
│   │   ├── msttsdrv/
│   │   │   ├── engine/
│   │   │   │   ├── alloops.cpp
│   │   │   │   ├── alloops.h
│   │   │   │   ├── alphanorm.cpp
│   │   │   │   ├── backend.cpp
│   │   │   │   ├── backend.h
│   │   │   │   ├── data.bak
│   │   │   │   ├── data.cpp
│   │   │   │   ├── datenorm.cpp
│   │   │   │   ├── disambig.cpp
│   │   │   │   ├── duration.cpp
│   │   │   │   ├── feedchain.h
│   │   │   │   ├── frontend.cpp
│   │   │   │   ├── frontend.h
│   │   │   │   ├── mainnorm.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── miscdata.bak
│   │   │   │   ├── miscdata.cpp
│   │   │   │   ├── miscnorm.cpp
│   │   │   │   ├── morph.cpp
│   │   │   │   ├── morph.h
│   │   │   │   ├── normdata.cpp
│   │   │   │   ├── normdata.h
│   │   │   │   ├── numnorm.cpp
│   │   │   │   ├── pitchprosody.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── reverbfx.cpp
│   │   │   │   ├── reverbfx.h
│   │   │   │   ├── sentitemmemory.h
│   │   │   │   ├── sources
│   │   │   │   ├── spttseng.cpp
│   │   │   │   ├── spttseng.def
│   │   │   │   ├── spttseng.dsp
│   │   │   │   ├── spttseng.idl
│   │   │   │   ├── spttseng.rc
│   │   │   │   ├── spttsengdebug.h
│   │   │   │   ├── spttswce.dsp
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── stdsentenum.cpp
│   │   │   │   ├── stdsentenum.h
│   │   │   │   ├── syllabletagger.cpp
│   │   │   │   ├── timenorm.cpp
│   │   │   │   ├── tts engine.dsp
│   │   │   │   ├── ttsengine.cpp
│   │   │   │   ├── ttsengine.h
│   │   │   │   ├── ttsengine.rgs
│   │   │   │   ├── vdataobj.rgs
│   │   │   │   ├── voicedataobj.cpp
│   │   │   │   └── voicedataobj.h
│   │   │   ├── lexicon/
│   │   │   │   ├── ltts1033.lxa
│   │   │   │   ├── makefile
│   │   │   │   ├── r1033tts.lxa
│   │   │   │   └── sources
│   │   │   ├── regvoices/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── regvoices.cpp
│   │   │   │   ├── regvoices.dsp
│   │   │   │   └── sources
│   │   │   ├── testcases/
│   │   │   │   └── date1.txt
│   │   │   ├── tools/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── ttsdbginfo.cpp
│   │   │   │   └── ttsdbginfo.dsp
│   │   │   ├── voices/
│   │   │   │   ├── makefile
│   │   │   │   ├── mary.sdf
│   │   │   │   ├── mary.spd
│   │   │   │   ├── mike.sdf
│   │   │   │   ├── mike.spd
│   │   │   │   ├── sam.sdf
│   │   │   │   ├── sam.spd
│   │   │   │   ├── sources
│   │   │   │   ├── voices.exe
│   │   │   │   └── voices.reg
│   │   │   ├── dirs
│   │   │   └── ttsall.dsp
│   │   ├── prompts/
│   │   │   ├── engine/
│   │   │   │   ├── common.h
│   │   │   │   ├── dbquery.cpp
│   │   │   │   ├── dbquery.h
│   │   │   │   ├── hash.cpp
│   │   │   │   ├── hash.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── msprompteng.cpp
│   │   │   │   ├── msprompteng.def
│   │   │   │   ├── msprompteng.idl
│   │   │   │   ├── msprompteng.rc
│   │   │   │   ├── msscpctl.h
│   │   │   │   ├── peerr.h
│   │   │   │   ├── phonecontext.cpp
│   │   │   │   ├── phonecontext.h
│   │   │   │   ├── prompt engine.dsp
│   │   │   │   ├── promptdb.cpp
│   │   │   │   ├── promptdb.h
│   │   │   │   ├── promptdb.rgs
│   │   │   │   ├── prompteng.cpp
│   │   │   │   ├── prompteng.h
│   │   │   │   ├── prompteng.rgs
│   │   │   │   ├── promptentry.cpp
│   │   │   │   ├── promptentry.h
│   │   │   │   ├── query.cpp
│   │   │   │   ├── query.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── textrules.cpp
│   │   │   │   ├── textrules.h
│   │   │   │   ├── xmltag.cpp
│   │   │   │   └── xmltag.h
│   │   │   ├── regprompts/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── regprompts.cpp
│   │   │   │   ├── regprompts.dsp
│   │   │   │   └── sources
│   │   │   ├── voices/
│   │   │   │   └── sw/
│   │   │   │       ├── pcm8k/
│   │   │   │       │   ├── 2_dig_num_1.wav
│   │   │   │       │   ├── 2_dig_num_10.wav
│   │   │   │       │   ├── 2_dig_num_100.wav
│   │   │   │       │   ├── 2_dig_num_101.wav
│   │   │   │       │   ├── 2_dig_num_11.wav
│   │   │   │       │   ├── 2_dig_num_12.wav
│   │   │   │       │   ├── 2_dig_num_13.wav
│   │   │   │       │   ├── 2_dig_num_14.wav
│   │   │   │       │   ├── 2_dig_num_15.wav
│   │   │   │       │   ├── 2_dig_num_16.wav
│   │   │   │       │   ├── 2_dig_num_17.wav
│   │   │   │       │   ├── 2_dig_num_18.wav
│   │   │   │       │   ├── 2_dig_num_19.wav
│   │   │   │       │   ├── 2_dig_num_2.wav
│   │   │   │       │   ├── 2_dig_num_20.wav
│   │   │   │       │   ├── 2_dig_num_21.wav
│   │   │   │       │   ├── 2_dig_num_22.wav
│   │   │   │       │   ├── 2_dig_num_23.wav
│   │   │   │       │   ├── 2_dig_num_24.wav
│   │   │   │       │   ├── 2_dig_num_25.wav
│   │   │   │       │   ├── 2_dig_num_26.wav
│   │   │   │       │   ├── 2_dig_num_27.wav
│   │   │   │       │   ├── 2_dig_num_28.wav
│   │   │   │       │   ├── 2_dig_num_29.wav
│   │   │   │       │   ├── 2_dig_num_3.wav
│   │   │   │       │   ├── 2_dig_num_30.wav
│   │   │   │       │   ├── 2_dig_num_31.wav
│   │   │   │       │   ├── 2_dig_num_32.wav
│   │   │   │       │   ├── 2_dig_num_33.wav
│   │   │   │       │   ├── 2_dig_num_34.wav
│   │   │   │       │   ├── 2_dig_num_35.wav
│   │   │   │       │   ├── 2_dig_num_36.wav
│   │   │   │       │   ├── 2_dig_num_37.wav
│   │   │   │       │   ├── 2_dig_num_38.wav
│   │   │   │       │   ├── 2_dig_num_39.wav
│   │   │   │       │   ├── 2_dig_num_4.wav
│   │   │   │       │   ├── 2_dig_num_40.wav
│   │   │   │       │   ├── 2_dig_num_41.wav
│   │   │   │       │   ├── 2_dig_num_42.wav
│   │   │   │       │   ├── 2_dig_num_43.wav
│   │   │   │       │   ├── 2_dig_num_44.wav
│   │   │   │       │   ├── 2_dig_num_45.wav
│   │   │   │       │   ├── 2_dig_num_46.wav
│   │   │   │       │   ├── 2_dig_num_47.wav
│   │   │   │       │   ├── 2_dig_num_48.wav
│   │   │   │       │   ├── 2_dig_num_49.wav
│   │   │   │       │   ├── 2_dig_num_5.wav
│   │   │   │       │   ├── 2_dig_num_50.wav
│   │   │   │       │   ├── 2_dig_num_51.wav
│   │   │   │       │   ├── 2_dig_num_52.wav
│   │   │   │       │   ├── 2_dig_num_53.wav
│   │   │   │       │   ├── 2_dig_num_54.wav
│   │   │   │       │   ├── 2_dig_num_55.wav
│   │   │   │       │   ├── 2_dig_num_56.wav
│   │   │   │       │   ├── 2_dig_num_57.wav
│   │   │   │       │   ├── 2_dig_num_58.wav
│   │   │   │       │   ├── 2_dig_num_59.wav
│   │   │   │       │   ├── 2_dig_num_6.wav
│   │   │   │       │   ├── 2_dig_num_60.wav
│   │   │   │       │   ├── 2_dig_num_61.wav
│   │   │   │       │   ├── 2_dig_num_62.wav
│   │   │   │       │   ├── 2_dig_num_63.wav
│   │   │   │       │   ├── 2_dig_num_64.wav
│   │   │   │       │   ├── 2_dig_num_65.wav
│   │   │   │       │   ├── 2_dig_num_66.wav
│   │   │   │       │   ├── 2_dig_num_67.wav
│   │   │   │       │   ├── 2_dig_num_68.wav
│   │   │   │       │   ├── 2_dig_num_69.wav
│   │   │   │       │   ├── 2_dig_num_7.wav
│   │   │   │       │   ├── 2_dig_num_70.wav
│   │   │   │       │   ├── 2_dig_num_71.wav
│   │   │   │       │   ├── 2_dig_num_72.wav
│   │   │   │       │   ├── 2_dig_num_73.wav
│   │   │   │       │   ├── 2_dig_num_74.wav
│   │   │   │       │   ├── 2_dig_num_75.wav
│   │   │   │       │   ├── 2_dig_num_76.wav
│   │   │   │       │   ├── 2_dig_num_77.wav
│   │   │   │       │   ├── 2_dig_num_78.wav
│   │   │   │       │   ├── 2_dig_num_79.wav
│   │   │   │       │   ├── 2_dig_num_8.wav
│   │   │   │       │   ├── 2_dig_num_80.wav
│   │   │   │       │   ├── 2_dig_num_81.wav
│   │   │   │       │   ├── 2_dig_num_82.wav
│   │   │   │       │   ├── 2_dig_num_83.wav
│   │   │   │       │   ├── 2_dig_num_84.wav
│   │   │   │       │   ├── 2_dig_num_85.wav
│   │   │   │       │   ├── 2_dig_num_86.wav
│   │   │   │       │   ├── 2_dig_num_87.wav
│   │   │   │       │   ├── 2_dig_num_88.wav
│   │   │   │       │   ├── 2_dig_num_89.wav
│   │   │   │       │   ├── 2_dig_num_9.wav
│   │   │   │       │   ├── 2_dig_num_90.wav
│   │   │   │       │   ├── 2_dig_num_91.wav
│   │   │   │       │   ├── 2_dig_num_92.wav
│   │   │   │       │   ├── 2_dig_num_93.wav
│   │   │   │       │   ├── 2_dig_num_94.wav
│   │   │   │       │   ├── 2_dig_num_95.wav
│   │   │   │       │   ├── 2_dig_num_96.wav
│   │   │   │       │   ├── 2_dig_num_97.wav
│   │   │   │       │   ├── 2_dig_num_98.wav
│   │   │   │       │   ├── 2_dig_num_99.wav
│   │   │   │       │   ├── add_on_1.wav
│   │   │   │       │   ├── add_on_12.wav
│   │   │   │       │   ├── date_1.wav
│   │   │   │       │   ├── date_10.wav
│   │   │   │       │   ├── date_11.wav
│   │   │   │       │   ├── date_12.wav
│   │   │   │       │   ├── date_13.wav
│   │   │   │       │   ├── date_14.wav
│   │   │   │       │   ├── date_15.wav
│   │   │   │       │   ├── date_17.wav
│   │   │   │       │   ├── date_18.wav
│   │   │   │       │   ├── date_19.wav
│   │   │   │       │   ├── date_2.wav
│   │   │   │       │   ├── date_20.wav
│   │   │   │       │   ├── date_21.wav
│   │   │   │       │   ├── date_22.wav
│   │   │   │       │   ├── date_23.wav
│   │   │   │       │   ├── date_24.wav
│   │   │   │       │   ├── date_25.wav
│   │   │   │       │   ├── date_26.wav
│   │   │   │       │   ├── date_27.wav
│   │   │   │       │   ├── date_28.wav
│   │   │   │       │   ├── date_3.wav
│   │   │   │       │   ├── date_30.wav
│   │   │   │       │   ├── date_31.wav
│   │   │   │       │   ├── date_32.wav
│   │   │   │       │   ├── date_33.wav
│   │   │   │       │   ├── date_34.wav
│   │   │   │       │   ├── date_35.wav
│   │   │   │       │   ├── date_36.wav
│   │   │   │       │   ├── date_37.wav
│   │   │   │       │   ├── date_38.wav
│   │   │   │       │   ├── date_39.wav
│   │   │   │       │   ├── date_4.wav
│   │   │   │       │   ├── date_40.wav
│   │   │   │       │   ├── date_41.wav
│   │   │   │       │   ├── date_42.wav
│   │   │   │       │   ├── date_43.wav
│   │   │   │       │   ├── date_44.wav
│   │   │   │       │   ├── date_45.wav
│   │   │   │       │   ├── date_46.wav
│   │   │   │       │   ├── date_47.wav
│   │   │   │       │   ├── date_48.wav
│   │   │   │       │   ├── date_49.wav
│   │   │   │       │   ├── date_5.wav
│   │   │   │       │   ├── date_50.wav
│   │   │   │       │   ├── date_51.wav
│   │   │   │       │   ├── date_52.wav
│   │   │   │       │   ├── date_53.wav
│   │   │   │       │   ├── date_54.wav
│   │   │   │       │   ├── date_55.wav
│   │   │   │       │   ├── date_56.wav
│   │   │   │       │   ├── date_57.wav
│   │   │   │       │   ├── date_58.wav
│   │   │   │       │   ├── date_59.wav
│   │   │   │       │   ├── date_6.wav
│   │   │   │       │   ├── date_60.wav
│   │   │   │       │   ├── date_7.wav
│   │   │   │       │   ├── date_9.wav
│   │   │   │       │   ├── fraction_1.wav
│   │   │   │       │   ├── fraction_10.wav
│   │   │   │       │   ├── fraction_11.wav
│   │   │   │       │   ├── fraction_12.wav
│   │   │   │       │   ├── fraction_13.wav
│   │   │   │       │   ├── fraction_14.wav
│   │   │   │       │   ├── fraction_15.wav
│   │   │   │       │   ├── fraction_16.wav
│   │   │   │       │   ├── fraction_17.wav
│   │   │   │       │   ├── fraction_18.wav
│   │   │   │       │   ├── fraction_19.wav
│   │   │   │       │   ├── fraction_2.wav
│   │   │   │       │   ├── fraction_20.wav
│   │   │   │       │   ├── fraction_21.wav
│   │   │   │       │   ├── fraction_22.wav
│   │   │   │       │   ├── fraction_23.wav
│   │   │   │       │   ├── fraction_24.wav
│   │   │   │       │   ├── fraction_25.wav
│   │   │   │       │   ├── fraction_26.wav
│   │   │   │       │   ├── fraction_27.wav
│   │   │   │       │   ├── fraction_28.wav
│   │   │   │       │   ├── fraction_29.wav
│   │   │   │       │   ├── fraction_3.wav
│   │   │   │       │   ├── fraction_30.wav
│   │   │   │       │   ├── fraction_31.wav
│   │   │   │       │   ├── fraction_32.wav
│   │   │   │       │   ├── fraction_33.wav
│   │   │   │       │   ├── fraction_34.wav
│   │   │   │       │   ├── fraction_35.wav
│   │   │   │       │   ├── fraction_36.wav
│   │   │   │       │   ├── fraction_37.wav
│   │   │   │       │   ├── fraction_38.wav
│   │   │   │       │   ├── fraction_39.wav
│   │   │   │       │   ├── fraction_4.wav
│   │   │   │       │   ├── fraction_40.wav
│   │   │   │       │   ├── fraction_41.wav
│   │   │   │       │   ├── fraction_42.wav
│   │   │   │       │   ├── fraction_43.wav
│   │   │   │       │   ├── fraction_44.wav
│   │   │   │       │   ├── fraction_45.wav
│   │   │   │       │   ├── fraction_46.wav
│   │   │   │       │   ├── fraction_47.wav
│   │   │   │       │   ├── fraction_5.wav
│   │   │   │       │   ├── fraction_6.wav
│   │   │   │       │   ├── fraction_7.wav
│   │   │   │       │   ├── fraction_8.wav
│   │   │   │       │   ├── fraction_9.wav
│   │   │   │       │   ├── john.wav
│   │   │   │       │   ├── mytwo.wav
│   │   │   │       │   ├── number_1.wav
│   │   │   │       │   ├── number_10.wav
│   │   │   │       │   ├── number_100.wav
│   │   │   │       │   ├── number_101.wav
│   │   │   │       │   ├── number_102.wav
│   │   │   │       │   ├── number_103.wav
│   │   │   │       │   ├── number_104.wav
│   │   │   │       │   ├── number_105.wav
│   │   │   │       │   ├── number_106.wav
│   │   │   │       │   ├── number_107.wav
│   │   │   │       │   ├── number_108.wav
│   │   │   │       │   ├── number_109.wav
│   │   │   │       │   ├── number_11.wav
│   │   │   │       │   ├── number_110.wav
│   │   │   │       │   ├── number_111.wav
│   │   │   │       │   ├── number_112.wav
│   │   │   │       │   ├── number_113.wav
│   │   │   │       │   ├── number_114.wav
│   │   │   │       │   ├── number_115.wav
│   │   │   │       │   ├── number_116.wav
│   │   │   │       │   ├── number_117.wav
│   │   │   │       │   ├── number_118.wav
│   │   │   │       │   ├── number_119.wav
│   │   │   │       │   ├── number_12.wav
│   │   │   │       │   ├── number_120.wav
│   │   │   │       │   ├── number_121.wav
│   │   │   │       │   ├── number_122.wav
│   │   │   │       │   ├── number_123.wav
│   │   │   │       │   ├── number_124.wav
│   │   │   │       │   ├── number_125.wav
│   │   │   │       │   ├── number_126.wav
│   │   │   │       │   ├── number_127.wav
│   │   │   │       │   ├── number_128.wav
│   │   │   │       │   ├── number_129.wav
│   │   │   │       │   ├── number_13.wav
│   │   │   │       │   ├── number_130.wav
│   │   │   │       │   ├── number_131.wav
│   │   │   │       │   ├── number_132.wav
│   │   │   │       │   ├── number_133.wav
│   │   │   │       │   ├── number_134.wav
│   │   │   │       │   ├── number_135.wav
│   │   │   │       │   ├── number_136.wav
│   │   │   │       │   ├── number_137.wav
│   │   │   │       │   ├── number_138.wav
│   │   │   │       │   ├── number_139.wav
│   │   │   │       │   ├── number_14.wav
│   │   │   │       │   ├── number_140.wav
│   │   │   │       │   ├── number_141.wav
│   │   │   │       │   ├── number_142.wav
│   │   │   │       │   ├── number_143.wav
│   │   │   │       │   ├── number_144.wav
│   │   │   │       │   ├── number_145.wav
│   │   │   │       │   ├── number_146.wav
│   │   │   │       │   ├── number_147.wav
│   │   │   │       │   ├── number_148.wav
│   │   │   │       │   ├── number_15.wav
│   │   │   │       │   ├── number_16.wav
│   │   │   │       │   ├── number_17.wav
│   │   │   │       │   ├── number_19.wav
│   │   │   │       │   ├── number_20.wav
│   │   │   │       │   ├── number_21.wav
│   │   │   │       │   ├── number_22.wav
│   │   │   │       │   ├── number_23.wav
│   │   │   │       │   ├── number_24.wav
│   │   │   │       │   ├── number_25.wav
│   │   │   │       │   ├── number_26.wav
│   │   │   │       │   ├── number_27.wav
│   │   │   │       │   ├── number_28.wav
│   │   │   │       │   ├── number_29.wav
│   │   │   │       │   ├── number_3.wav
│   │   │   │       │   ├── number_30.wav
│   │   │   │       │   ├── number_31.wav
│   │   │   │       │   ├── number_32.wav
│   │   │   │       │   ├── number_33.wav
│   │   │   │       │   ├── number_34.wav
│   │   │   │       │   ├── number_35.wav
│   │   │   │       │   ├── number_36.wav
│   │   │   │       │   ├── number_37.wav
│   │   │   │       │   ├── number_38.wav
│   │   │   │       │   ├── number_39.wav
│   │   │   │       │   ├── number_4.wav
│   │   │   │       │   ├── number_40.wav
│   │   │   │       │   ├── number_41.wav
│   │   │   │       │   ├── number_42.wav
│   │   │   │       │   ├── number_43.wav
│   │   │   │       │   ├── number_44.wav
│   │   │   │       │   ├── number_45.wav
│   │   │   │       │   ├── number_46.wav
│   │   │   │       │   ├── number_47.wav
│   │   │   │       │   ├── number_48.wav
│   │   │   │       │   ├── number_49.wav
│   │   │   │       │   ├── number_5.wav
│   │   │   │       │   ├── number_50.wav
│   │   │   │       │   ├── number_51.wav
│   │   │   │       │   ├── number_52.wav
│   │   │   │       │   ├── number_53.wav
│   │   │   │       │   ├── number_54.wav
│   │   │   │       │   ├── number_55.wav
│   │   │   │       │   ├── number_56.wav
│   │   │   │       │   ├── number_57.wav
│   │   │   │       │   ├── number_58.wav
│   │   │   │       │   ├── number_59.wav
│   │   │   │       │   ├── number_6.wav
│   │   │   │       │   ├── number_60.wav
│   │   │   │       │   ├── number_61.wav
│   │   │   │       │   ├── number_62.wav
│   │   │   │       │   ├── number_63.wav
│   │   │   │       │   ├── number_64.wav
│   │   │   │       │   ├── number_65.wav
│   │   │   │       │   ├── number_66.wav
│   │   │   │       │   ├── number_67.wav
│   │   │   │       │   ├── number_68.wav
│   │   │   │       │   ├── number_69.wav
│   │   │   │       │   ├── number_7.wav
│   │   │   │       │   ├── number_70.wav
│   │   │   │       │   ├── number_71.wav
│   │   │   │       │   ├── number_72.wav
│   │   │   │       │   ├── number_73.wav
│   │   │   │       │   ├── number_74.wav
│   │   │   │       │   ├── number_75.wav
│   │   │   │       │   ├── number_76.wav
│   │   │   │       │   ├── number_77.wav
│   │   │   │       │   ├── number_78.wav
│   │   │   │       │   ├── number_79.wav
│   │   │   │       │   ├── number_8.wav
│   │   │   │       │   ├── number_80.wav
│   │   │   │       │   ├── number_81.wav
│   │   │   │       │   ├── number_82.wav
│   │   │   │       │   ├── number_83.wav
│   │   │   │       │   ├── number_84.wav
│   │   │   │       │   ├── number_85.wav
│   │   │   │       │   ├── number_86.wav
│   │   │   │       │   ├── number_87.wav
│   │   │   │       │   ├── number_88.wav
│   │   │   │       │   ├── number_89.wav
│   │   │   │       │   ├── number_9.wav
│   │   │   │       │   ├── number_90.wav
│   │   │   │       │   ├── number_91.wav
│   │   │   │       │   ├── number_92.wav
│   │   │   │       │   ├── number_93.wav
│   │   │   │       │   ├── number_94.wav
│   │   │   │       │   ├── number_95.wav
│   │   │   │       │   ├── number_96.wav
│   │   │   │       │   ├── number_97.wav
│   │   │   │       │   ├── number_98.wav
│   │   │   │       │   ├── number_99.wav
│   │   │   │       │   ├── number_context_1.wav
│   │   │   │       │   ├── number_context_10.wav
│   │   │   │       │   ├── number_context_11.wav
│   │   │   │       │   ├── number_context_12.wav
│   │   │   │       │   ├── number_context_13.wav
│   │   │   │       │   ├── number_context_14.wav
│   │   │   │       │   ├── number_context_15.wav
│   │   │   │       │   ├── number_context_16.wav
│   │   │   │       │   ├── number_context_17.wav
│   │   │   │       │   ├── number_context_18.wav
│   │   │   │       │   ├── number_context_19.wav
│   │   │   │       │   ├── number_context_2.wav
│   │   │   │       │   ├── number_context_20.wav
│   │   │   │       │   ├── number_context_22.wav
│   │   │   │       │   ├── number_context_23.wav
│   │   │   │       │   ├── number_context_24.wav
│   │   │   │       │   ├── number_context_25.wav
│   │   │   │       │   ├── number_context_27.wav
│   │   │   │       │   ├── number_context_28.wav
│   │   │   │       │   ├── number_context_29.wav
│   │   │   │       │   ├── number_context_3.wav
│   │   │   │       │   ├── number_context_30.wav
│   │   │   │       │   ├── number_context_32.wav
│   │   │   │       │   ├── number_context_33.wav
│   │   │   │       │   ├── number_context_35.wav
│   │   │   │       │   ├── number_context_4.wav
│   │   │   │       │   ├── number_context_5.wav
│   │   │   │       │   ├── number_context_6.wav
│   │   │   │       │   ├── number_context_7.wav
│   │   │   │       │   ├── number_context_8.wav
│   │   │   │       │   ├── number_context_9.wav
│   │   │   │       │   ├── number_new_120.wav
│   │   │   │       │   ├── number_new_121.wav
│   │   │   │       │   ├── number_new_122.wav
│   │   │   │       │   ├── number_new_123.wav
│   │   │   │       │   ├── number_new_124.wav
│   │   │   │       │   ├── number_new_125.wav
│   │   │   │       │   ├── number_new_126.wav
│   │   │   │       │   ├── number_new_127.wav
│   │   │   │       │   ├── number_new_128.wav
│   │   │   │       │   ├── number_new_129.wav
│   │   │   │       │   ├── number_new_130.wav
│   │   │   │       │   ├── number_new_131.wav
│   │   │   │       │   ├── number_new_132.wav
│   │   │   │       │   ├── number_new_133.wav
│   │   │   │       │   ├── number_new_134.wav
│   │   │   │       │   ├── number_new_135.wav
│   │   │   │       │   ├── number_new_136.wav
│   │   │   │       │   ├── number_new_137.wav
│   │   │   │       │   ├── number_new_138.wav
│   │   │   │       │   ├── number_new_139.wav
│   │   │   │       │   ├── number_new_140.wav
│   │   │   │       │   ├── number_new_141.wav
│   │   │   │       │   ├── number_new_142.wav
│   │   │   │       │   ├── number_new_143.wav
│   │   │   │       │   ├── number_new_144.wav
│   │   │   │       │   ├── number_new_145.wav
│   │   │   │       │   ├── number_new_146.wav
│   │   │   │       │   ├── number_new_147.wav
│   │   │   │       │   ├── number_new_148.wav
│   │   │   │       │   ├── paul.wav
│   │   │   │       │   ├── pwpcarrier_1.wav
│   │   │   │       │   ├── pwpcarrier_10.wav
│   │   │   │       │   ├── pwpcarrier_11.wav
│   │   │   │       │   ├── pwpcarrier_12.wav
│   │   │   │       │   ├── pwpcarrier_13.wav
│   │   │   │       │   ├── pwpcarrier_14.wav
│   │   │   │       │   ├── pwpcarrier_15.wav
│   │   │   │       │   ├── pwpcarrier_16.wav
│   │   │   │       │   ├── pwpcarrier_17.wav
│   │   │   │       │   ├── pwpcarrier_18.wav
│   │   │   │       │   ├── pwpcarrier_19.wav
│   │   │   │       │   ├── pwpcarrier_2.wav
│   │   │   │       │   ├── pwpcarrier_20.wav
│   │   │   │       │   ├── pwpcarrier_21.wav
│   │   │   │       │   ├── pwpcarrier_21new.wav
│   │   │   │       │   ├── pwpcarrier_22.wav
│   │   │   │       │   ├── pwpcarrier_22new.wav
│   │   │   │       │   ├── pwpcarrier_23.wav
│   │   │   │       │   ├── pwpcarrier_24.wav
│   │   │   │       │   ├── pwpcarrier_25.wav
│   │   │   │       │   ├── pwpcarrier_26.wav
│   │   │   │       │   ├── pwpcarrier_27.wav
│   │   │   │       │   ├── pwpcarrier_28.wav
│   │   │   │       │   ├── pwpcarrier_29.wav
│   │   │   │       │   ├── pwpcarrier_3.wav
│   │   │   │       │   ├── pwpcarrier_30.wav
│   │   │   │       │   ├── pwpcarrier_31.wav
│   │   │   │       │   ├── pwpcarrier_32.wav
│   │   │   │       │   ├── pwpcarrier_4.wav
│   │   │   │       │   ├── pwpcarrier_5.wav
│   │   │   │       │   ├── pwpcarrier_6.wav
│   │   │   │       │   ├── pwpcarrier_7.wav
│   │   │   │       │   ├── pwpcarrier_8.wav
│   │   │   │       │   ├── pwpcarrier_9.wav
│   │   │   │       │   ├── silence.wav
│   │   │   │       │   ├── stock_1.wav
│   │   │   │       │   ├── stock_10.wav
│   │   │   │       │   ├── stock_11.wav
│   │   │   │       │   ├── stock_12.wav
│   │   │   │       │   ├── stock_13.wav
│   │   │   │       │   ├── stock_14.wav
│   │   │   │       │   ├── stock_15.wav
│   │   │   │       │   ├── stock_16.wav
│   │   │   │       │   ├── stock_18.wav
│   │   │   │       │   ├── stock_19.wav
│   │   │   │       │   ├── stock_2.wav
│   │   │   │       │   ├── stock_20.wav
│   │   │   │       │   ├── stock_21.wav
│   │   │   │       │   ├── stock_22.wav
│   │   │   │       │   ├── stock_23.wav
│   │   │   │       │   ├── stock_24.wav
│   │   │   │       │   ├── stock_26.wav
│   │   │   │       │   ├── stock_27.wav
│   │   │   │       │   ├── stock_28.wav
│   │   │   │       │   ├── stock_29.wav
│   │   │   │       │   ├── stock_2old.wav
│   │   │   │       │   ├── stock_3.wav
│   │   │   │       │   ├── stock_30.wav
│   │   │   │       │   ├── stock_31.wav
│   │   │   │       │   ├── stock_32.wav
│   │   │   │       │   ├── stock_33.wav
│   │   │   │       │   ├── stock_34.wav
│   │   │   │       │   ├── stock_35.wav
│   │   │   │       │   ├── stock_36.wav
│   │   │   │       │   ├── stock_37.wav
│   │   │   │       │   ├── stock_38.wav
│   │   │   │       │   ├── stock_4.wav
│   │   │   │       │   ├── stock_5.wav
│   │   │   │       │   ├── stock_6.wav
│   │   │   │       │   ├── stock_7.wav
│   │   │   │       │   ├── stock_8.wav
│   │   │   │       │   ├── stock_9.wav
│   │   │   │       │   ├── time_10.wav
│   │   │   │       │   ├── time_11.wav
│   │   │   │       │   ├── time_12.wav
│   │   │   │       │   ├── time_13.wav
│   │   │   │       │   ├── time_15.wav
│   │   │   │       │   ├── time_16.wav
│   │   │   │       │   ├── time_17.wav
│   │   │   │       │   ├── time_18.wav
│   │   │   │       │   ├── time_19.wav
│   │   │   │       │   ├── time_20.wav
│   │   │   │       │   ├── time_21.wav
│   │   │   │       │   ├── time_22.wav
│   │   │   │       │   ├── time_23.wav
│   │   │   │       │   ├── time_3.wav
│   │   │   │       │   ├── time_4.wav
│   │   │   │       │   ├── time_5.wav
│   │   │   │       │   ├── time_6.wav
│   │   │   │       │   ├── time_7.wav
│   │   │   │       │   ├── time_8.wav
│   │   │   │       │   ├── time_9.wav
│   │   │   │       │   ├── weather_1.wav
│   │   │   │       │   ├── weather_10.wav
│   │   │   │       │   ├── weather_11.wav
│   │   │   │       │   ├── weather_12.wav
│   │   │   │       │   ├── weather_13.wav
│   │   │   │       │   ├── weather_14.wav
│   │   │   │       │   ├── weather_15.wav
│   │   │   │       │   ├── weather_16.wav
│   │   │   │       │   ├── weather_18.wav
│   │   │   │       │   ├── weather_19.wav
│   │   │   │       │   ├── weather_2.wav
│   │   │   │       │   ├── weather_20.wav
│   │   │   │       │   ├── weather_21.wav
│   │   │   │       │   ├── weather_22.wav
│   │   │   │       │   ├── weather_23.wav
│   │   │   │       │   ├── weather_24.wav
│   │   │   │       │   ├── weather_25.wav
│   │   │   │       │   ├── weather_26.wav
│   │   │   │       │   ├── weather_27.wav
│   │   │   │       │   ├── weather_28.wav
│   │   │   │       │   ├── weather_29.wav
│   │   │   │       │   ├── weather_3.wav
│   │   │   │       │   ├── weather_31.wav
│   │   │   │       │   ├── weather_32.wav
│   │   │   │       │   ├── weather_33.wav
│   │   │   │       │   ├── weather_34.wav
│   │   │   │       │   ├── weather_36.wav
│   │   │   │       │   ├── weather_37.wav
│   │   │   │       │   ├── weather_38.wav
│   │   │   │       │   ├── weather_39.wav
│   │   │   │       │   ├── weather_4.wav
│   │   │   │       │   ├── weather_40.wav
│   │   │   │       │   ├── weather_41.wav
│   │   │   │       │   ├── weather_42.wav
│   │   │   │       │   ├── weather_43.wav
│   │   │   │       │   ├── weather_44.wav
│   │   │   │       │   ├── weather_45.wav
│   │   │   │       │   ├── weather_46.wav
│   │   │   │       │   ├── weather_47.wav
│   │   │   │       │   ├── weather_48.wav
│   │   │   │       │   ├── weather_49.wav
│   │   │   │       │   ├── weather_5.wav
│   │   │   │       │   ├── weather_50.wav
│   │   │   │       │   ├── weather_51.wav
│   │   │   │       │   ├── weather_52.wav
│   │   │   │       │   ├── weather_53.wav
│   │   │   │       │   ├── weather_54.wav
│   │   │   │       │   ├── weather_55.wav
│   │   │   │       │   ├── weather_56.wav
│   │   │   │       │   ├── weather_57.wav
│   │   │   │       │   ├── weather_58.wav
│   │   │   │       │   ├── weather_59.wav
│   │   │   │       │   ├── weather_6.wav
│   │   │   │       │   ├── weather_60.wav
│   │   │   │       │   ├── weather_61.wav
│   │   │   │       │   ├── weather_62.wav
│   │   │   │       │   ├── weather_63.wav
│   │   │   │       │   ├── weather_64.wav
│   │   │   │       │   ├── weather_65.wav
│   │   │   │       │   ├── weather_66.wav
│   │   │   │       │   ├── weather_67.wav
│   │   │   │       │   ├── weather_68.wav
│   │   │   │       │   ├── weather_69.wav
│   │   │   │       │   ├── weather_7.wav
│   │   │   │       │   ├── weather_70.wav
│   │   │   │       │   ├── weather_71.wav
│   │   │   │       │   ├── weather_72.wav
│   │   │   │       │   ├── weather_73.wav
│   │   │   │       │   ├── weather_74.wav
│   │   │   │       │   ├── weather_75.wav
│   │   │   │       │   ├── weather_76.wav
│   │   │   │       │   ├── weather_77.wav
│   │   │   │       │   ├── weather_78.wav
│   │   │   │       │   ├── weather_79.wav
│   │   │   │       │   ├── weather_8.wav
│   │   │   │       │   ├── weather_80.wav
│   │   │   │       │   ├── weather_81.wav
│   │   │   │       │   ├── weather_82.wav
│   │   │   │       │   ├── weather_83.wav
│   │   │   │       │   ├── weather_84.wav
│   │   │   │       │   ├── weather_85.wav
│   │   │   │       │   ├── weather_86.wav
│   │   │   │       │   ├── weather_87.wav
│   │   │   │       │   ├── weather_88.wav
│   │   │   │       │   ├── weather_89.wav
│   │   │   │       │   ├── weather_9.wav
│   │   │   │       │   ├── weather_90.wav
│   │   │   │       │   ├── weather_91.wav
│   │   │   │       │   ├── weather_92.wav
│   │   │   │       │   ├── weather_93.wav
│   │   │   │       │   ├── weather_94.wav
│   │   │   │       │   └── weather_95.wav
│   │   │   │       ├── english.cnt
│   │   │   │       ├── mssarah.reg
│   │   │   │       ├── paco123.wav
│   │   │   │       ├── phonecontexttest.vdb
│   │   │   │       ├── prompts_main.vdb
│   │   │   │       ├── prompts_test.vdb
│   │   │   │       └── rules.js
│   │   │   ├── dirs
│   │   │   └── promptsall.dsp
│   │   ├── tools/
│   │   │   ├── dbconvert/
│   │   │   │   ├── dbconvert.cpp
│   │   │   │   ├── dbconvert.dsp
│   │   │   │   ├── dbconvert.dsw
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── filedist/
│   │   │   │   ├── filedist.dsp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── viterbi.cpp
│   │   │   │   └── viterbi.h
│   │   │   ├── tsm/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── tsmain.cpp
│   │   │   └── usearch/
│   │   │       ├── usearch.cpp
│   │   │       └── usearch.dsp
│   │   ├── truetalk/
│   │   │   ├── backend/
│   │   │   │   ├── backend.cpp
│   │   │   │   ├── backend.dsp
│   │   │   │   ├── backend.h
│   │   │   │   ├── backendint.h
│   │   │   │   ├── beversion.cpp
│   │   │   │   ├── beversion.h
│   │   │   │   ├── clusters.cpp
│   │   │   │   ├── clusters.h
│   │   │   │   ├── ftol.h
│   │   │   │   ├── list.h
│   │   │   │   ├── makefile
│   │   │   │   ├── slm.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── speakerdata.cpp
│   │   │   │   ├── speakerdata.h
│   │   │   │   ├── synthunit.cpp
│   │   │   │   ├── synthunit.h
│   │   │   │   ├── tips.cpp
│   │   │   │   ├── tips.h
│   │   │   │   ├── trees.cpp
│   │   │   │   ├── trees.h
│   │   │   │   ├── unitsearch.cpp
│   │   │   │   ├── unitsearch.h
│   │   │   │   ├── vqtable.cpp
│   │   │   │   └── vqtable.h
│   │   │   ├── frontend/
│   │   │   │   ├── obj/
│   │   │   │   │   └── i386/
│   │   │   │   │       └── frontend.lib
│   │   │   │   ├── objd/
│   │   │   │   │   └── i386/
│   │   │   │   │       └── frontend.lib
│   │   │   │   └── frontend.h
│   │   │   ├── regvoices/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── regvoices.cpp
│   │   │   │   ├── regvoices.dsp
│   │   │   │   └── sources
│   │   │   ├── sptruetalk/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── queue.cpp
│   │   │   │   ├── queue.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── sptruetalk.cpp
│   │   │   │   ├── sptruetalk.def
│   │   │   │   ├── sptruetalk.dsp
│   │   │   │   ├── sptruetalk.h
│   │   │   │   ├── sptruetalk.rc
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── truetalk.cpp
│   │   │   │   ├── truetalk.h
│   │   │   │   └── truetalk.rgs
│   │   │   ├── voices/
│   │   │   │   ├── diane/
│   │   │   │   │   ├── dk8k150.sfont
│   │   │   │   │   └── dk8kmin.sfont
│   │   │   │   ├── dict/
│   │   │   │   │   ├── cache
│   │   │   │   │   ├── comngram
│   │   │   │   │   ├── dict_ci
│   │   │   │   │   ├── dict_ci.rym
│   │   │   │   │   ├── dict_ci.tab
│   │   │   │   │   ├── disamb.com
│   │   │   │   │   ├── disamb.unc
│   │   │   │   │   ├── endings
│   │   │   │   │   ├── ftspec.b
│   │   │   │   │   ├── raterule
│   │   │   │   │   └── speak.m
│   │   │   │   ├── mary/
│   │   │   │   │   ├── ml8k150.sfont
│   │   │   │   │   ├── ml8k150_msen.sfont
│   │   │   │   │   ├── ml8kmin.sfont
│   │   │   │   │   └── mlminset_msen.sfont
│   │   │   │   └── simon/
│   │   │   │       ├── sa8k150.sfont
│   │   │   │       └── sa8kmin.sfont
│   │   │   ├── dirs
│   │   │   ├── truetalk files.dsp
│   │   │   └── truetalk.dsw
│   │   ├── buildall.dsp
│   │   ├── buildall.dsw
│   │   └── dirs
│   ├── workspaces/
│   │   ├── build.ini
│   │   ├── cmu_lmtools.dsw
│   │   ├── everything.dsw
│   │   ├── sdksamples.dsw
│   │   ├── sr.dsw
│   │   └── tts.dsw
│   ├── all.dsp
│   ├── dirs
│   ├── everything.dsw
│   └── setvars.bat
├── stuff/
│   ├── asycfilt/
│   │   ├── asycfilt.c
│   │   ├── asycfilt.def
│   │   ├── makefile
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── atl30/
│   │   ├── atl.cpp
│   │   ├── atl.def
│   │   ├── atl.idl
│   │   ├── atl.rc
│   │   ├── atl.rc2
│   │   ├── atliface.h
│   │   ├── makefile
│   │   ├── regobj.cpp
│   │   ├── regobj.h
│   │   ├── regobj.rgs
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── atlamd64/
│   │   ├── amd64/
│   │   │   ├── atlamd64.asm
│   │   │   └── sources
│   │   ├── makefile
│   │   └── sources
│   ├── binaries/
│   │   ├── i386/
│   │   │   ├── bootfix.bin
│   │   │   ├── etfsboot.com
│   │   │   ├── hdlscom1.com
│   │   │   ├── hdlscom1.n12
│   │   │   ├── hdlscom2.com
│   │   │   ├── hdlscom2.n12
│   │   │   ├── hdlstst1.n12
│   │   │   ├── hdlstst2.n12
│   │   │   ├── ntdetect.com
│   │   │   ├── ntldr
│   │   │   ├── ntldr_dbg
│   │   │   ├── oschoice.exe
│   │   │   ├── osloader.exe
│   │   │   ├── osloader.pdb
│   │   │   ├── osloader_dbg.exe
│   │   │   ├── setupldr.bin
│   │   │   ├── setupldr.exe
│   │   │   ├── setupldr.pdb
│   │   │   ├── setupldr_dbg.bin
│   │   │   ├── setupldr_dbg.exe
│   │   │   ├── setupldr_dbg.pdb
│   │   │   ├── startrom.com
│   │   │   └── startrom.n12
│   │   ├── copybin.cmd
│   │   ├── makefile
│   │   └── sources
│   ├── cdonts/
│   │   ├── cdonts.c
│   │   ├── cdonts.def
│   │   ├── makefile
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── cdosys/
│   │   ├── cdosys.c
│   │   ├── cdosys.def
│   │   ├── makefile
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── corpol/
│   │   ├── corpol.c
│   │   ├── corpol.def
│   │   ├── makefile
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── delayimp/
│   │   ├── delayimp.c
│   │   ├── makefile
│   │   └── sources
│   ├── dskimage/
│   │   ├── dskimage.c
│   │   ├── identify.h
│   │   ├── makefile
│   │   └── sources
│   ├── expsrv/
│   │   ├── expsrv.c
│   │   ├── expsrv.def
│   │   ├── makefile
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── hh/
│   │   ├── funcs.h
│   │   ├── header.h
│   │   ├── hh.ico
│   │   ├── hh.rc
│   │   ├── hh.rcv
│   │   ├── init.c
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── strtable.h
│   │   ├── strtable.rc2
│   │   └── verdef.h
│   ├── hhctrl/
│   │   ├── hhctrl/
│   │   │   ├── hhctrl.def
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── hhctrlui/
│   │   │   ├── hhctrl.def
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── about.bmp
│   │   ├── aboutbox.cpp
│   │   ├── adsearch.cpp
│   │   ├── adsearch.h
│   │   ├── animate.cpp
│   │   ├── animate.h
│   │   ├── atlimpl.cpp
│   │   ├── atlinc.h
│   │   ├── autocont.cpp
│   │   ├── autocont.h
│   │   ├── autoobj.cpp
│   │   ├── autoobj.h
│   │   ├── bookmark.cpp
│   │   ├── bookmark.h
│   │   ├── books.bmp
│   │   ├── brhand.cur
│   │   ├── cathelp.cpp
│   │   ├── cathelp.h
│   │   ├── cctlww.cpp
│   │   ├── cctlww.h
│   │   ├── cdefinss.cpp
│   │   ├── cdefinss.h
│   │   ├── cdlg.cpp
│   │   ├── cdlg.h
│   │   ├── cdrom.ico
│   │   ├── check.bmp
│   │   ├── chistory.cpp
│   │   ├── chistory.h
│   │   ├── cindex.h
│   │   ├── cinfotyp.cpp
│   │   ├── cinfotyp.h
│   │   ├── cinput.cpp
│   │   ├── cinput.h
│   │   ├── classf.cpp
│   │   ├── classf.h
│   │   ├── clistbox.h
│   │   ├── cnotes.cpp
│   │   ├── cnotes.h
│   │   ├── cntimage.bmp
│   │   ├── collapse.cur
│   │   ├── collect.cpp
│   │   ├── collect.h
│   │   ├── comcat.h
│   │   ├── common.ver
│   │   ├── contain.cpp
│   │   ├── contain.h
│   │   ├── contents.cpp
│   │   ├── cpaldc.cpp
│   │   ├── cpaldc.h
│   │   ├── cprint.cpp
│   │   ├── cprint.h
│   │   ├── cprop.cpp
│   │   ├── cprop.h
│   │   ├── cstr.cpp
│   │   ├── cstr.h
│   │   ├── cstream.cpp
│   │   ├── cstream.h
│   │   ├── csubset.cpp
│   │   ├── csubset.h
│   │   ├── ctable.cpp
│   │   ├── ctable.h
│   │   ├── ctlembed.cpp
│   │   ├── ctlhelp.cpp
│   │   ├── ctlhelp.h
│   │   ├── ctlmisc.cpp
│   │   ├── ctlocx96.cpp
│   │   ├── ctlpsst.cpp
│   │   ├── ctlview.cpp
│   │   ├── ctlwrap.cpp
│   │   ├── ctoc.h
│   │   ├── ctrlobj.h
│   │   ├── cursor1.cur
│   │   ├── custmtab.cpp
│   │   ├── custmtab.h
│   │   ├── darwin.cpp
│   │   ├── debug.cpp
│   │   ├── debug.h
│   │   ├── dibcls.cpp
│   │   ├── dibcls.h
│   │   ├── dirs
│   │   ├── disk350.ico
│   │   ├── disk525.ico
│   │   ├── disktree.bmp
│   │   ├── dispids.h
│   │   ├── drive.ico
│   │   ├── dsktrem2.bmp
│   │   ├── dwinvers.h
│   │   ├── floppy.ico
│   │   ├── fm.cpp
│   │   ├── fs.cpp
│   │   ├── fs.h
│   │   ├── fsclient.cpp
│   │   ├── fsclient.h
│   │   ├── fts.cpp
│   │   ├── fts.h
│   │   ├── ftsnames.cpp
│   │   ├── funcs.h
│   │   ├── genit.cpp
│   │   ├── gif.cpp
│   │   ├── gif.h
│   │   ├── global.cpp
│   │   ├── guids.h
│   │   ├── guids.txt
│   │   ├── gwintype.cpp
│   │   ├── gwintype.h
│   │   ├── header.h
│   │   ├── hh.cpp
│   │   ├── hha.cpp
│   │   ├── hha_strtable.h
│   │   ├── hhamsgs.h
│   │   ├── hhatable.h
│   │   ├── hhctrl.bmp
│   │   ├── hhctrl.cpp
│   │   ├── hhctrl.cxx
│   │   ├── hhctrl.h
│   │   ├── hhctrl.htm
│   │   ├── hhctrl.ico
│   │   ├── hhctrl.rc
│   │   ├── hhctrl.rcv
│   │   ├── hhctrlex.h
│   │   ├── hherror.h
│   │   ├── hhfind.idl
│   │   ├── hhfinder.cpp
│   │   ├── hhfinder.h
│   │   ├── hhifc.idl
│   │   ├── hhpriv.h
│   │   ├── hhrisc.def
│   │   ├── hhshell.cpp
│   │   ├── hhshell.h
│   │   ├── hhsort.idl
│   │   ├── hhsyssrt.cpp
│   │   ├── hhsyssrt.h
│   │   ├── hhtypes.h
│   │   ├── highlite.cpp
│   │   ├── highlite.h
│   │   ├── htmlhelp.cpp
│   │   ├── htmlhelp.h
│   │   ├── htmlhelp.ico
│   │   ├── htmlhelp_.h
│   │   ├── htmlhelpid_.c
│   │   ├── htmlpriv.h
│   │   ├── idispids.h
│   │   ├── imgbidi.bmp
│   │   ├── index.bmp
│   │   ├── index.cpp
│   │   ├── index.h
│   │   ├── infowiz.bmp
│   │   ├── infowiz.cpp
│   │   ├── infowiz.h
│   │   ├── init.cpp
│   │   ├── initguid.c
│   │   ├── internet.cpp
│   │   ├── internet.h
│   │   ├── ipserver.cpp
│   │   ├── ipserver.h
│   │   ├── itcat.h
│   │   ├── itcc.h
│   │   ├── itdb.h
│   │   ├── iterror.h
│   │   ├── itgroup.h
│   │   ├── itpropl.h
│   │   ├── itquery.h
│   │   ├── itrs.h
│   │   ├── itsort.h
│   │   ├── itsortid.h
│   │   ├── itssini.cpp
│   │   ├── itssini.h
│   │   ├── itstem.h
│   │   ├── itwbrk.h
│   │   ├── itwbrkid.h
│   │   ├── itww.h
│   │   ├── julian.h
│   │   ├── language.cpp
│   │   ├── language.h
│   │   ├── lasterr.cpp
│   │   ├── lasterr.h
│   │   ├── lcmem.cpp
│   │   ├── lcmem.h
│   │   ├── listview.cpp
│   │   ├── listview.h
│   │   ├── localobj.h
│   │   ├── localsrv.h
│   │   ├── lockout.cpp
│   │   ├── lockout.h
│   │   ├── module.cpp
│   │   ├── module.h
│   │   ├── mshtmhst.h
│   │   ├── msitstg.h
│   │   ├── multimon.h
│   │   ├── mvopsys.h
│   │   ├── navpane.cpp
│   │   ├── navpane.h
│   │   ├── navui.h
│   │   ├── netdrive.ico
│   │   ├── objcnt.h
│   │   ├── objext.h
│   │   ├── onclick.cpp
│   │   ├── onclick.h
│   │   ├── parser.cpp
│   │   ├── parser.h
│   │   ├── parserhh.cpp
│   │   ├── parserhh.h
│   │   ├── pens.bmp
│   │   ├── popup.cpp
│   │   ├── popup.h
│   │   ├── print.cpp
│   │   ├── progress.h
│   │   ├── proppage.h
│   │   ├── prthook.h
│   │   ├── rescache.cpp
│   │   ├── rescache.h
│   │   ├── resource.h
│   │   ├── resource.hm
│   │   ├── sampinit.h
│   │   ├── sample.cpp
│   │   ├── sample.h
│   │   ├── search.cpp
│   │   ├── search.h
│   │   ├── secwin.cpp
│   │   ├── secwin.h
│   │   ├── shared.h
│   │   ├── shareres.h
│   │   ├── shareres.rc
│   │   ├── shortcut.bmp
│   │   ├── sitechar.cpp
│   │   ├── sitemap.cpp
│   │   ├── sitemap.h
│   │   ├── sizebar.cpp
│   │   ├── sizebar.h
│   │   ├── splash.cpp
│   │   ├── sslist.bmp
│   │   ├── state.cpp
│   │   ├── state.h
│   │   ├── stdafx.cpp
│   │   ├── stdenum.cpp
│   │   ├── stdenum.h
│   │   ├── strcoll.h
│   │   ├── strtable.cxx
│   │   ├── strtable.h
│   │   ├── strtable.rc2
│   │   ├── subfile.cpp
│   │   ├── subfile.h
│   │   ├── subset.cpp
│   │   ├── subset.h
│   │   ├── sysnames.cpp
│   │   ├── sysnames.h
│   │   ├── system.cpp
│   │   ├── system.h
│   │   ├── tabctrl.cpp
│   │   ├── tabctrl.h
│   │   ├── thread.cpp
│   │   ├── toc.cpp
│   │   ├── toc.h
│   │   ├── toolb16.bmp
│   │   ├── toolb16g.bmp
│   │   ├── topics.cpp
│   │   ├── topics.h
│   │   ├── unicode.cpp
│   │   ├── unicode.h
│   │   ├── uninotes.txt
│   │   ├── unknown.cpp
│   │   ├── unknown.h
│   │   ├── userwait.cpp
│   │   ├── userwait.h
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── vc41warn.h
│   │   ├── verdef.h
│   │   ├── vlist.cpp
│   │   ├── vlist.h
│   │   ├── web.cpp
│   │   ├── web.h
│   │   ├── window.cpp
│   │   ├── wmp.h
│   │   ├── wndproc.cpp
│   │   ├── wwheel.cpp
│   │   └── wwheel.h
│   ├── hhdump/
│   │   ├── info.h
│   │   ├── initguid.cpp
│   │   ├── itcat.h
│   │   ├── itcc.h
│   │   ├── itdb.h
│   │   ├── iterror.h
│   │   ├── itgroup.h
│   │   ├── itpropl.h
│   │   ├── itquery.h
│   │   ├── itrs.h
│   │   ├── itsort.h
│   │   ├── itsortid.h
│   │   ├── itstem.h
│   │   ├── itwbrk.h
│   │   ├── itwbrkid.h
│   │   ├── itww.h
│   │   ├── msitstg.h
│   │   ├── util.cpp
│   │   └── util.h
│   ├── hhsetup/
│   │   ├── atlinc.h
│   │   ├── bumprcv.bat
│   │   ├── collect.cpp
│   │   ├── collect.h
│   │   ├── cstr.h
│   │   ├── ctable.h
│   │   ├── fs.cpp
│   │   ├── fs.h
│   │   ├── funcs.h
│   │   ├── gwintype.h
│   │   ├── header.h
│   │   ├── hhctrlex.h
│   │   ├── hhpriv.h
│   │   ├── hhsetup.cpp
│   │   ├── hhsetup.def
│   │   ├── hhsetup.dsp
│   │   ├── hhsetup.rc
│   │   ├── hhsetup.rcv
│   │   ├── info.h
│   │   ├── initguid.cpp
│   │   ├── ipserver.h
│   │   ├── itcat.h
│   │   ├── itcc.h
│   │   ├── itdb.h
│   │   ├── iterror.h
│   │   ├── itgroup.h
│   │   ├── itpropl.h
│   │   ├── itquery.h
│   │   ├── itrs.h
│   │   ├── itsort.h
│   │   ├── itsortid.h
│   │   ├── itstem.h
│   │   ├── itwbrk.h
│   │   ├── itwbrkid.h
│   │   ├── itww.h
│   │   ├── language.h
│   │   ├── lcmem.h
│   │   ├── makefile
│   │   ├── module.h
│   │   ├── msitstg.h
│   │   ├── objcnt.h
│   │   ├── parser.cpp
│   │   ├── parser.h
│   │   ├── resource.h
│   │   ├── shared.h
│   │   ├── sources
│   │   ├── unicode.h
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── verdef.h
│   │   └── wmp.h
│   ├── hlink/
│   │   ├── hlink.c
│   │   ├── hlink.def
│   │   ├── makefile
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── htmlhelp/
│   │   ├── init.cpp
│   │   ├── makefile
│   │   └── sources
│   ├── itircl/
│   │   ├── common/
│   │   │   ├── btree/
│   │   │   │   ├── btdelete.c
│   │   │   │   ├── btfill.c
│   │   │   │   ├── btinsert.c
│   │   │   │   ├── btkey.cpp
│   │   │   │   ├── btktcmap.c
│   │   │   │   ├── btktext.cpp
│   │   │   │   ├── btktlong.c
│   │   │   │   ├── btktsz.c
│   │   │   │   ├── btktszi.c
│   │   │   │   ├── btktszis.c
│   │   │   │   ├── btktvsti.c
│   │   │   │   ├── btlookup.c
│   │   │   │   ├── btmaprd.c
│   │   │   │   ├── btmapwr.c
│   │   │   │   ├── btree.cpp
│   │   │   │   ├── globdata.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── filesys/
│   │   │   │   ├── filesys.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── subfile.c
│   │   │   │   └── vfile.c
│   │   │   ├── util/
│   │   │   │   ├── bfnew.c
│   │   │   │   ├── blockmgr.c
│   │   │   │   ├── dynarray.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── chartab.c
│   │   │   ├── dirs
│   │   │   ├── fid.c
│   │   │   ├── fileoff.c
│   │   │   ├── fm.c
│   │   │   ├── freelist.c
│   │   │   ├── ftsdata.c
│   │   │   ├── iofts.c
│   │   │   ├── iofts.h
│   │   │   ├── itdfguid.h
│   │   │   ├── iterr.c
│   │   │   ├── itutils.cpp
│   │   │   ├── str.c
│   │   │   └── wrapstor.cpp
│   │   ├── fts/
│   │   │   ├── breakers/
│   │   │   │   ├── breaker.c
│   │   │   │   ├── breaker.def
│   │   │   │   ├── breaker.rc
│   │   │   │   ├── convert.c
│   │   │   │   ├── engstem.cpp
│   │   │   │   ├── engstem.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stdbrkr.cpp
│   │   │   │   └── stdbrkr.h
│   │   │   ├── common/
│   │   │   │   ├── common.h
│   │   │   │   ├── ftsmain.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── search/
│   │   │   │   ├── collect3.c
│   │   │   │   ├── combine.c
│   │   │   │   ├── delete.c
│   │   │   │   ├── encode.c
│   │   │   │   ├── filesort.c
│   │   │   │   ├── ftcommon.c
│   │   │   │   ├── ftsearch.c
│   │   │   │   ├── hitlist.c
│   │   │   │   ├── httpsrch.h
│   │   │   │   ├── icatalog.c
│   │   │   │   ├── index.h
│   │   │   │   ├── index3.c
│   │   │   │   ├── makefile
│   │   │   │   ├── optable.c
│   │   │   │   ├── parser.c
│   │   │   │   ├── permind2.c
│   │   │   │   ├── qtlist.c
│   │   │   │   ├── qtparse.c
│   │   │   │   ├── scatalog.c
│   │   │   │   ├── search.h
│   │   │   │   ├── similar.c
│   │   │   │   ├── sort.c
│   │   │   │   ├── sources
│   │   │   │   ├── stem.c
│   │   │   │   ├── stopwd.c
│   │   │   │   ├── update.c
│   │   │   │   └── util.c
│   │   │   └── dirs
│   │   ├── groups/
│   │   │   ├── groupcom.c
│   │   │   ├── groupimp.cpp
│   │   │   ├── groupimp.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── _mvutil.h
│   │   │   ├── address.h
│   │   │   ├── assertf.h
│   │   │   ├── atlinc.h
│   │   │   ├── bfnew.h
│   │   │   ├── ccfiles.h
│   │   │   ├── dynarray.h
│   │   │   ├── fileoff.h
│   │   │   ├── font.h
│   │   │   ├── freelist.h
│   │   │   ├── groups.h
│   │   │   ├── hash.h
│   │   │   ├── imvfs.h
│   │   │   ├── itcat.h
│   │   │   ├── itcc.h
│   │   │   ├── itdb.h
│   │   │   ├── iterror.h
│   │   │   ├── itgroup.h
│   │   │   ├── itpropl.h
│   │   │   ├── itquery.h
│   │   │   ├── itrs.h
│   │   │   ├── itsort.h
│   │   │   ├── itsortid.h
│   │   │   ├── itstem.h
│   │   │   ├── itverinfo.h
│   │   │   ├── itverinfo.rc
│   │   │   ├── itwbrk.h
│   │   │   ├── itwbrkid.h
│   │   │   ├── itww.h
│   │   │   ├── maps.h
│   │   │   ├── mem.h
│   │   │   ├── misc.h
│   │   │   ├── msitstg.h
│   │   │   ├── mvdbcs.h
│   │   │   ├── mverror.h
│   │   │   ├── mvopsys.h
│   │   │   ├── mvsearch.h
│   │   │   ├── objects.h
│   │   │   ├── orkin.h
│   │   │   ├── verinfo.h
│   │   │   ├── verinfo.rc
│   │   │   ├── verstamp.h
│   │   │   ├── warning.h
│   │   │   ├── wrapstor.h
│   │   │   ├── wwheel.h
│   │   │   └── zeck.h
│   │   ├── orkin/
│   │   │   ├── assert.c
│   │   │   ├── bugout.c
│   │   │   ├── critsec.h
│   │   │   ├── makefile
│   │   │   ├── memallo.cpp
│   │   │   ├── orkin.def
│   │   │   └── sources
│   │   ├── property/
│   │   │   ├── makefile
│   │   │   ├── plist.cpp
│   │   │   ├── plist.h
│   │   │   ├── prop.cpp
│   │   │   ├── prop.h
│   │   │   ├── rsimp.cpp
│   │   │   ├── rsimp.h
│   │   │   └── sources
│   │   ├── query/
│   │   │   ├── idxobr.cpp
│   │   │   ├── idxobr.h
│   │   │   ├── indeximp.cpp
│   │   │   ├── indeximp.h
│   │   │   ├── makefile
│   │   │   ├── queryimp.cpp
│   │   │   ├── queryimp.h
│   │   │   └── sources
│   │   ├── svmgr/
│   │   │   ├── cmdint/
│   │   │   │   ├── cierr.rc
│   │   │   │   ├── cierror.h
│   │   │   │   ├── cimain.cpp
│   │   │   │   ├── cistream.cpp
│   │   │   │   ├── cistream.h
│   │   │   │   ├── ciutil.cpp
│   │   │   │   ├── ciutil.h
│   │   │   │   ├── cmdint.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ftbuild/
│   │   │   │   ├── ftumain.cpp
│   │   │   │   ├── ftumain.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── gpbuild/
│   │   │   │   ├── gpumain.cpp
│   │   │   │   ├── gpumain.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wfumain.cpp
│   │   │   │   └── wfumain.h
│   │   │   ├── dirs
│   │   │   ├── itcc.def
│   │   │   ├── itcc.rc
│   │   │   ├── itccmain.cpp
│   │   │   ├── itccprel.cpp
│   │   │   ├── iterr.h
│   │   │   ├── itsvmgr.h
│   │   │   ├── svdoc.cpp
│   │   │   ├── svdoc.h
│   │   │   ├── svmgr.cpp
│   │   │   ├── svutil.cpp
│   │   │   ├── svutil.h
│   │   │   ├── svwrdsnk.cpp
│   │   │   └── svwrdsnk.h
│   │   ├── wrdwheel/
│   │   │   ├── local/
│   │   │   │   ├── atllocal.cpp
│   │   │   │   ├── catalog.cpp
│   │   │   │   ├── catalog.h
│   │   │   │   ├── dbimp.cpp
│   │   │   │   ├── dbimp.h
│   │   │   │   ├── itlocal.cpp
│   │   │   │   ├── itlocal.def
│   │   │   │   ├── itlocal.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── objmngr.cpp
│   │   │   │   ├── objmngr.h
│   │   │   │   ├── sources
│   │   │   │   ├── syssrt.cpp
│   │   │   │   ├── syssrt.h
│   │   │   │   ├── wwimp.cpp
│   │   │   │   └── wwimp.h
│   │   │   ├── wwbuild/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wwumain.cpp
│   │   │   │   ├── wwumain.h
│   │   │   │   ├── wwupdate.cpp
│   │   │   │   └── wwuperst.cpp
│   │   │   ├── dirs
│   │   │   └── wwheel.cpp
│   │   ├── dirs
│   │   └── it4uuids.txt
│   ├── itss/
│   │   ├── lzx/
│   │   │   ├── common/
│   │   │   │   ├── compdefs.h
│   │   │   │   └── typedefs.h
│   │   │   ├── decoder/
│   │   │   │   ├── d16align.c
│   │   │   │   ├── d16out.c
│   │   │   │   ├── d16uncmp.c
│   │   │   │   ├── d16verb.c
│   │   │   │   ├── decalign.c
│   │   │   │   ├── decapi.c
│   │   │   │   ├── decapi.h
│   │   │   │   ├── decblk.c
│   │   │   │   ├── decdefs.h
│   │   │   │   ├── decin.c
│   │   │   │   ├── decinit.c
│   │   │   │   ├── decmacro.h
│   │   │   │   ├── decoder.h
│   │   │   │   ├── decout.c
│   │   │   │   ├── decproto.h
│   │   │   │   ├── dectree.c
│   │   │   │   ├── decuncmp.c
│   │   │   │   ├── decvars.h
│   │   │   │   ├── decverb.c
│   │   │   │   ├── decxlat.c
│   │   │   │   ├── dv.asm
│   │   │   │   ├── inst.exe
│   │   │   │   ├── ldi.c
│   │   │   │   ├── ldi.h
│   │   │   │   ├── maketbl.c
│   │   │   │   ├── offsets.c
│   │   │   │   ├── ring16.c
│   │   │   │   ├── ring16.h
│   │   │   │   ├── tableasm.asm
│   │   │   │   └── xlatasm.asm
│   │   │   └── encoder/
│   │   │       ├── blkinit.c
│   │   │       ├── block.c
│   │   │       ├── bsearch.c
│   │   │       ├── encapi.c
│   │   │       ├── encapi.h
│   │   │       ├── encdata.c
│   │   │       ├── encdefs.h
│   │   │       ├── encmacro.h
│   │   │       ├── encoder.h
│   │   │       ├── encproto.h
│   │   │       ├── encstats.c
│   │   │       ├── enctree.c
│   │   │       ├── encvars.h
│   │   │       ├── init.c
│   │   │       ├── io.c
│   │   │       ├── lci.c
│   │   │       ├── lci.h
│   │   │       ├── offsets.c
│   │   │       ├── optenc.c
│   │   │       ├── search.asm
│   │   │       └── tree.c
│   │   ├── assert.cpp
│   │   ├── assert.h
│   │   ├── bscb.cpp
│   │   ├── bscb.h
│   │   ├── buffer.cpp
│   │   ├── buffer.h
│   │   ├── casemap.cpp
│   │   ├── casemap.h
│   │   ├── casetab.h
│   │   ├── comdll.cpp
│   │   ├── comdll.h
│   │   ├── crtfns.cpp
│   │   ├── crtfns.h
│   │   ├── enum.cpp
│   │   ├── enum.h
│   │   ├── factory.cpp
│   │   ├── factory.h
│   │   ├── freelist.cpp
│   │   ├── freelist.h
│   │   ├── fsort.cpp
│   │   ├── fsort.h
│   │   ├── fsstg.cpp
│   │   ├── fsstg.h
│   │   ├── guid.cpp
│   │   ├── guid.h
│   │   ├── icap.ini
│   │   ├── ie4int.h
│   │   ├── ieverp.h
│   │   ├── ieverp.old
│   │   ├── itifaces.h
│   │   ├── itparse.cpp
│   │   ├── itparse.h
│   │   ├── its.ico
│   │   ├── itsfs.cpp
│   │   ├── itsfs.h
│   │   ├── itss.rc
│   │   ├── itunk.cpp
│   │   ├── itunk.h
│   │   ├── jdate.exe
│   │   ├── lci.h
│   │   ├── ldi.h
│   │   ├── lockbyte.cpp
│   │   ├── lockbyte.h
│   │   ├── lzx1.c
│   │   ├── lzx10.c
│   │   ├── lzx11.c
│   │   ├── lzx12.c
│   │   ├── lzx13.c
│   │   ├── lzx14.c
│   │   ├── lzx15.c
│   │   ├── lzx16.c
│   │   ├── lzx17.c
│   │   ├── lzx18.c
│   │   ├── lzx19.c
│   │   ├── lzx2.c
│   │   ├── lzx20.c
│   │   ├── lzx21.c
│   │   ├── lzx22.c
│   │   ├── lzx23.c
│   │   ├── lzx24.c
│   │   ├── lzx3.c
│   │   ├── lzx4.c
│   │   ├── lzx5.c
│   │   ├── lzx6.c
│   │   ├── lzx7.c
│   │   ├── lzx8.c
│   │   ├── lzx9.c
│   │   ├── makefile
│   │   ├── memalloc.cpp
│   │   ├── memalloc.h
│   │   ├── moniker.cpp
│   │   ├── moniker.h
│   │   ├── msitstg.h
│   │   ├── nilxform.cpp
│   │   ├── nilxform.h
│   │   ├── num64.h
│   │   ├── pathmgr.cpp
│   │   ├── pathmgr.h
│   │   ├── protocol.cpp
│   │   ├── protocol.h
│   │   ├── resource.h
│   │   ├── rmassert.h
│   │   ├── rollver3.exe
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── storage.cpp
│   │   ├── storage.def
│   │   ├── storage.h
│   │   ├── stream.cpp
│   │   ├── stream.h
│   │   ├── sync.h
│   │   ├── teststg.cpp
│   │   ├── txdata.cpp
│   │   ├── txdata.h
│   │   ├── txfac.cpp
│   │   ├── txfac.h
│   │   ├── txinst.cpp
│   │   ├── txinst.h
│   │   ├── types.h
│   │   ├── urlmki.h
│   │   ├── utf8.cpp
│   │   ├── utf8.h
│   │   ├── ver.h
│   │   ├── verinfo.h
│   │   ├── verinfo.rc
│   │   ├── version.rc
│   │   ├── warehse.cpp
│   │   ├── warehse.h
│   │   ├── xfrmserv.cpp
│   │   └── xfrmserv.h
│   ├── mqlogmgr/
│   │   ├── makefile
│   │   ├── mqlogmgr.cpp
│   │   ├── mqlogmgr.def
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── msdasc/
│   │   ├── dlldata.c
│   │   ├── makefile
│   │   ├── msdasc.h
│   │   ├── msdasc.idl
│   │   ├── msdasc_i.c
│   │   ├── msdasc_p.c
│   │   └── sources
│   ├── msdbi60l/
│   │   ├── makefile
│   │   ├── msdbi60l.c
│   │   ├── msdbi60l.def
│   │   └── sources
│   ├── msxml2/
│   │   ├── domdocument_i.c
│   │   ├── makefile
│   │   ├── msxml2.idl
│   │   ├── msxml2_i.c
│   │   ├── msxml2did.h
│   │   ├── sources
│   │   ├── xmldocnf.idl
│   │   ├── xmldocnf_i.c
│   │   ├── xmlparser.idl
│   │   └── xmlparser_i.c
│   ├── msxs64/
│   │   ├── makefile
│   │   ├── msxs64.c
│   │   ├── msxs64.def
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── nntpsnap/
│   │   ├── makefile
│   │   ├── nntpsnap.c
│   │   ├── nntpsnap.def
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── odbc32/
│   │   ├── makefile
│   │   ├── odbc32.cpp
│   │   ├── odbc32.def
│   │   ├── sources
│   │   ├── sql.cpp
│   │   └── sqlext.cpp
│   ├── odbcbcp/
│   │   ├── makefile
│   │   ├── odbcbcp.c
│   │   ├── odbcbcp.def
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── odbccp32/
│   │   ├── makefile
│   │   ├── odbccp32.cpp
│   │   └── sources
│   ├── odbccp32_cpl/
│   │   ├── makefile
│   │   ├── odbccp32.c
│   │   ├── odbccp32.def
│   │   └── sources
│   ├── oleaut32/
│   │   ├── makefile
│   │   ├── oleaut32.c
│   │   ├── oleaut32.def
│   │   ├── olestub.cpp
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── oledb/
│   │   ├── chk/
│   │   │   ├── cmdtree_i.c
│   │   │   ├── cmdtree_p.c
│   │   │   ├── cmdtreeiid.c
│   │   │   ├── dlldata.c
│   │   │   ├── makefile
│   │   │   ├── oledb_i.c
│   │   │   ├── oledb_p.c
│   │   │   ├── oledbdep_i.c
│   │   │   ├── oledbdep_p.c
│   │   │   ├── oledbdepiid.c
│   │   │   ├── oledbiid.c
│   │   │   ├── oledbnew_i.c
│   │   │   ├── oledbnew_p.c
│   │   │   ├── oledbnewiid.c
│   │   │   ├── sources
│   │   │   ├── transact_i.c
│   │   │   └── transact_p.c
│   │   └── fre/
│   │       ├── cmdtree_i.c
│   │       ├── cmdtree_p.c
│   │       ├── cmdtreeiid.c
│   │       ├── dlldata.c
│   │       ├── makefile
│   │       ├── oledb_i.c
│   │       ├── oledb_p.c
│   │       ├── oledbdep_i.c
│   │       ├── oledbdep_p.c
│   │       ├── oledbdepiid.c
│   │       ├── oledbiid.c
│   │       ├── oledbnew_i.c
│   │       ├── oledbnew_p.c
│   │       ├── oledbnewiid.c
│   │       ├── sources
│   │       ├── transact_i.c
│   │       └── transact_p.c
│   ├── oledbdll/
│   │   ├── makefile
│   │   ├── oledb.def
│   │   ├── rsrc.rc
│   │   └── sources
│   ├── olepro32/
│   │   ├── makefile
│   │   ├── olepro32.c
│   │   ├── olepro32.def
│   │   ├── olepro32.rc
│   │   └── sources
│   ├── osptk/
│   │   ├── makefile
│   │   ├── msdaosp_i.c
│   │   ├── msdatsrc_i.c
│   │   ├── simpdata_i.c
│   │   └── sources
│   ├── scripto/
│   │   ├── makefile
│   │   ├── rsrc.rc
│   │   ├── scripto.c
│   │   ├── scripto.def
│   │   └── sources
│   ├── smtpsnap/
│   │   ├── makefile
│   │   ├── rsrc.rc
│   │   ├── smtpsnap.c
│   │   ├── smtpsnap.def
│   │   └── sources
│   ├── svcguid/
│   │   ├── byot_i.c
│   │   ├── casperpriv_i.c
│   │   ├── comadmin_i.c
│   │   ├── comsvcs_i.c
│   │   ├── comsvcsevents_i.c
│   │   ├── comvbdbg_i.c
│   │   ├── enteract_i.c
│   │   ├── eventcpts_i.c
│   │   ├── eventsys2_i.c
│   │   ├── eventsys_i.c
│   │   ├── iid.c
│   │   ├── makefile
│   │   ├── mtsevents_i.c
│   │   ├── mtxas_i.c
│   │   ├── qcprivat_i.c
│   │   ├── qcpublic_i.c
│   │   ├── secctx_i.c
│   │   ├── sources
│   │   ├── svcevents_i.c
│   │   ├── svcintfs_i.c
│   │   ├── t.lst
│   │   ├── trust_i.c
│   │   ├── txctx_i.c
│   │   ├── volpmidl_i.c
│   │   └── vsevfire_i.c
│   ├── vbajet32/
│   │   ├── makefile
│   │   ├── rsrc.rc
│   │   ├── sources
│   │   ├── vbajet32.c
│   │   └── vbajet32.def
│   └── dirs
├── testlockout/
│   └── foo
├── troubleshoot/
│   ├── bn/
│   │   ├── bnts/
│   │   │   ├── bnstr.cpp
│   │   │   ├── bnstr.h
│   │   │   ├── bnts.cpp
│   │   │   ├── bnts.dsp
│   │   │   ├── bnts.dsw
│   │   │   ├── bnts.h
│   │   │   ├── bnts.rc
│   │   │   ├── bntsalpha.dsp
│   │   │   ├── bntsalpha.dsw
│   │   │   ├── bntsdata.cpp
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── algos.h
│   │   ├── basics.h
│   │   ├── bn.dsp
│   │   ├── bn.dsw
│   │   ├── bn.mak
│   │   ├── bnalpha.dsp
│   │   ├── bnalpha.dsw
│   │   ├── bndist.cpp
│   │   ├── bndist.h
│   │   ├── bndist.new.cpp
│   │   ├── bnparse.cpp
│   │   ├── bnparse.h
│   │   ├── bnreg.cpp
│   │   ├── bnreg.h
│   │   ├── bntest.cpp
│   │   ├── cliqset.h
│   │   ├── clique.cpp
│   │   ├── clique.h
│   │   ├── cliqwork.cpp
│   │   ├── cliqwork.h
│   │   ├── dirs
│   │   ├── domain.cpp
│   │   ├── domain.h
│   │   ├── dyncast.h
│   │   ├── enumstd.h
│   │   ├── errordef.h
│   │   ├── expand.cpp
│   │   ├── expand.h
│   │   ├── gelem.h
│   │   ├── gelmwalk.h
│   │   ├── glnk.h
│   │   ├── glnkenum.h
│   │   ├── gmexcept.h
│   │   ├── gmobj.h
│   │   ├── gmprop.h
│   │   ├── gndleak.cpp
│   │   ├── gnodembn.cpp
│   │   ├── gnodera.cxx
│   │   ├── gnodera.hxx
│   │   ├── infer.h
│   │   ├── leakchk.h
│   │   ├── marginals.cpp
│   │   ├── marginals.h
│   │   ├── margiter.cpp
│   │   ├── margiter.h
│   │   ├── mbnet.cpp
│   │   ├── mbnetdsc.cpp
│   │   ├── mbnflags.h
│   │   ├── mbnmod.cpp
│   │   ├── mddist.cpp
│   │   ├── mddist.h
│   │   ├── mdvect.h
│   │   ├── model.cpp
│   │   ├── model.h
│   │   ├── mscver.h
│   │   ├── ntree.cpp
│   │   ├── ntree.h
│   │   ├── nyi.cpp
│   │   ├── parmio.cpp
│   │   ├── parmio.h
│   │   ├── parmiox.h
│   │   ├── parser.cpp
│   │   ├── parser.h
│   │   ├── parser.i
│   │   ├── parser.y
│   │   ├── parsfile.cpp
│   │   ├── parsfile.h
│   │   ├── portationnotes.txt
│   │   ├── propmbn.cpp
│   │   ├── quiktest.bat
│   │   ├── recomend.cpp
│   │   ├── recomend.h
│   │   ├── refcnt.h
│   │   ├── regkey.cpp
│   │   ├── regkey.h
│   │   ├── sr.pl
│   │   ├── stlstream.h
│   │   ├── symt.cpp
│   │   ├── symt.h
│   │   ├── symtmbn.h
│   │   ├── testinfo.cpp
│   │   ├── testinfo.h
│   │   ├── utility.cpp
│   │   ├── utility.h
│   │   ├── vrmatrx.cpp
│   │   ├── vrmatrx.h
│   │   ├── zstr.cpp
│   │   ├── zstr.h
│   │   ├── zstrt.cpp
│   │   └── zstrt.h
│   ├── control/
│   │   ├── apgts.h
│   │   ├── apgtscac.cpp
│   │   ├── apgtscfg.cpp
│   │   ├── apgtscls.h
│   │   ├── apgtscmd.h
│   │   ├── apgtsctx.cpp
│   │   ├── apgtsdtg.cpp
│   │   ├── apgtsevt.h
│   │   ├── apgtsfst.cpp
│   │   ├── apgtsfst.h
│   │   ├── apgtshdt.cpp
│   │   ├── apgtshtx.cpp
│   │   ├── apgtshtx.h
│   │   ├── apgtsinf.cpp
│   │   ├── apgtsinf.h
│   │   ├── apgtsqry.cpp
│   │   ├── backupinfo.cpp
│   │   ├── backupinfo.h
│   │   ├── basicexception.cpp
│   │   ├── basicexception.h
│   │   ├── bnts.h
│   │   ├── cabuncompress.cpp
│   │   ├── cabuncompress.h
│   │   ├── cachegen.cpp
│   │   ├── cachegen.h
│   │   ├── cathelp.cpp
│   │   ├── chmread.cpp
│   │   ├── chmread.h
│   │   ├── crc.cpp
│   │   ├── crc.h
│   │   ├── crccompute.cpp
│   │   ├── dnldlist.cpp
│   │   ├── dnldlist.h
│   │   ├── download.cpp
│   │   ├── download.h
│   │   ├── enumstd.h
│   │   ├── errorenums.h
│   │   ├── fdi.h
│   │   ├── fs.cpp
│   │   ├── fs.h
│   │   ├── functions.h
│   │   ├── genexception.h
│   │   ├── httpqueryexception.h
│   │   ├── makefile
│   │   ├── msitstg.h
│   │   ├── ocxglobals.cpp
│   │   ├── ocxglobals.h
│   │   ├── resource.h
│   │   ├── rsstack.h
│   │   ├── sniff.cpp
│   │   ├── sniff.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── tshoot.cpp
│   │   ├── tshoot.def
│   │   ├── tshoot.dsp
│   │   ├── tshoot.h
│   │   ├── tshoot.ico
│   │   ├── tshoot.odl
│   │   ├── tshoot.rc
│   │   ├── tshootctl.bmp
│   │   ├── tshootctl.cpp
│   │   ├── tshootctl.h
│   │   ├── tshootppg.cpp
│   │   └── tshootppg.h
│   ├── launcher/
│   │   ├── client/
│   │   │   ├── launchers.cpp
│   │   │   ├── launchers.h
│   │   │   ├── makefile
│   │   │   ├── properties.cpp
│   │   │   ├── properties.h
│   │   │   ├── resource.h
│   │   │   ├── shortlist.cpp
│   │   │   ├── shortlist.h
│   │   │   ├── sources
│   │   │   ├── status.rc
│   │   │   ├── tslauncher.cpp
│   │   │   ├── tslauncher.def
│   │   │   ├── tslauncher.rcv
│   │   │   ├── tslerror.h
│   │   │   ├── tsmfc.cpp
│   │   │   └── tsmfc.h
│   │   ├── inc/
│   │   │   └── tslauncher.h
│   │   ├── server/
│   │   │   ├── comglobals.cpp
│   │   │   ├── comglobals.h
│   │   │   ├── launch.cpp
│   │   │   ├── launch.h
│   │   │   ├── launchserv.cpp
│   │   │   ├── launchserv.idl
│   │   │   ├── launchserv.rc
│   │   │   ├── launchserv.rcv
│   │   │   ├── launchserv.rgs
│   │   │   ├── launchts.cpp
│   │   │   ├── launchts.h
│   │   │   ├── launchts.rgs
│   │   │   ├── makefile
│   │   │   ├── registry.h
│   │   │   ├── resource.h
│   │   │   ├── rsstack.h
│   │   │   ├── sources
│   │   │   ├── stateinfo.cpp
│   │   │   ├── stateinfo.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── tshootatl.cpp
│   │   │   ├── tshootatl.h
│   │   │   ├── tshootatl.rgs
│   │   │   ├── tslerror.h
│   │   │   ├── tsmap.h
│   │   │   ├── tsmapabstract.cpp
│   │   │   ├── tsmapabstract.h
│   │   │   ├── tsmapclient.cpp
│   │   │   └── tsmapclient.h
│   │   └── dirs
│   ├── msinfo/
│   │   ├── snapin/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── stubexe/
│   │   │   ├── infostub.rc
│   │   │   ├── infostub.rc2
│   │   │   ├── makefile
│   │   │   ├── msinfo32_i.c
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stubexe.cpp
│   │   │   ├── stubexe.h
│   │   │   └── stubexe.ico
│   │   ├── stubmsd/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stubmsd.cpp
│   │   │   ├── stubmsd.h
│   │   │   ├── stubmsd.rc
│   │   │   └── stubmsd.rc2
│   │   ├── about.cpp
│   │   ├── about.h
│   │   ├── appicon.ico
│   │   ├── back.bmp
│   │   ├── button.bmp
│   │   ├── cabfunc.c
│   │   ├── category.cpp
│   │   ├── chooser.cpp
│   │   ├── chooser.h
│   │   ├── chooserd.h
│   │   ├── choosert.h
│   │   ├── compdata.cpp
│   │   ├── compdata.h
│   │   ├── consts.h
│   │   ├── dataobj.cpp
│   │   ├── dataobj.h
│   │   ├── datasrc.cpp
│   │   ├── datasrc.h
│   │   ├── default.nfn
│   │   ├── default.nfs
│   │   ├── default.nft
│   │   ├── default.rc
│   │   ├── dialogs.cpp
│   │   ├── dialogs.h
│   │   ├── dirs
│   │   ├── dispatch.cpp
│   │   ├── dispatch.h
│   │   ├── domanage.cpp
│   │   ├── doresult.cpp
│   │   ├── doscope.cpp
│   │   ├── fileio.cpp
│   │   ├── fileio.h
│   │   ├── folder.ico
│   │   ├── gather.cpp
│   │   ├── gather.h
│   │   ├── gathint.h
│   │   ├── gathsrc.cpp
│   │   ├── icon16.bmp
│   │   ├── icon32.bmp
│   │   ├── intcat.cpp
│   │   ├── large.bmp
│   │   ├── lviewcat.cpp
│   │   ├── msicab.cpp
│   │   ├── msicab.h
│   │   ├── msinfo.cpp
│   │   ├── msinfo.def
│   │   ├── msinfo.idl
│   │   ├── msinfo.rc
│   │   ├── msinfo.rc2
│   │   ├── msinfo32.doc
│   │   ├── msinfo32.msc
│   │   ├── msishell.ico
│   │   ├── ndmgr_i.c
│   │   ├── nodes16.bmp
│   │   ├── nodes32.bmp
│   │   ├── ntauto.bmp
│   │   ├── ntbanner.gif
│   │   ├── print.cpp
│   │   ├── print.h
│   │   ├── provider.cpp
│   │   ├── refresh.cpp
│   │   ├── resource.h
│   │   ├── resrc1.h
│   │   ├── resrtmpl.cpp
│   │   ├── revents.cpp
│   │   ├── scopemap.cpp
│   │   ├── scopemap.h
│   │   ├── smallbmp.bmp
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── strlist.h
│   │   ├── sysinfo.cpp
│   │   ├── sysinfo.h
│   │   ├── taskpad.cpp
│   │   ├── taskpad.h
│   │   ├── thread.cpp
│   │   ├── thread.h
│   │   ├── tmplfile.cpp
│   │   ├── toolbar3.bmp
│   │   ├── toolset.cpp
│   │   ├── toolset.h
│   │   ├── uni2utf.c
│   │   ├── uni2utf.h
│   │   ├── v410file.cpp
│   │   ├── v500file.cpp
│   │   ├── viewobj.h
│   │   ├── wbemcli.h
│   │   ├── wbemsvc.h
│   │   └── wbemsvc_i.c
│   ├── other/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tsctl.htm
│   │   └── tshoot.css
│   ├── setupfiles/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tshoot.cab
│   │   ├── tshoot.inf
│   │   ├── tshootas.cab
│   │   ├── tshootas.inf
│   │   ├── tshootsv.cab
│   │   └── tshootsv.inf
│   ├── sniffpol/
│   │   ├── dlldatax.c
│   │   ├── dlldatax.h
│   │   ├── makefile
│   │   ├── ppserver.cpp
│   │   ├── ppserver.def
│   │   ├── ppserver.dsp
│   │   ├── ppserver.idl
│   │   ├── ppserver.rc
│   │   ├── ppserverclass.cpp
│   │   ├── ppserverclass.h
│   │   ├── ppserverclass.rgs
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── sstub/
│   │   ├── dlldatax.c
│   │   ├── dlldatax.h
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sniffstub.cpp
│   │   ├── sniffstub.h
│   │   ├── sniffstub.rgs
│   │   ├── sources
│   │   ├── sstub.cpp
│   │   ├── sstub.def
│   │   ├── sstub.dsp
│   │   ├── sstub.idl
│   │   ├── sstub.rc
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── suptools/
│   │   └── dirs
│   ├── tshoot/
│   │   ├── apgts.h
│   │   ├── apgtsassert.h
│   │   ├── apgtsbesread.cpp
│   │   ├── apgtsbesread.h
│   │   ├── apgtscac.cpp
│   │   ├── apgtscac.h
│   │   ├── apgtscfg.cpp
│   │   ├── apgtscfg.h
│   │   ├── apgtscls.h
│   │   ├── apgtscounters.cpp
│   │   ├── apgtscounters.h
│   │   ├── apgtsctx.cpp
│   │   ├── apgtsecb.cpp
│   │   ├── apgtsecb.h
│   │   ├── apgtsevt.mc
│   │   ├── apgtshtiread.cpp
│   │   ├── apgtshtiread.h
│   │   ├── apgtshtiscan.cpp
│   │   ├── apgtshtiscan.h
│   │   ├── apgtsinf.cpp
│   │   ├── apgtsinf.h
│   │   ├── apgtslog.cpp
│   │   ├── apgtslog.h
│   │   ├── apgtslstread.cpp
│   │   ├── apgtslstread.h
│   │   ├── apgtsmfc.cpp
│   │   ├── apgtsmfc.h
│   │   ├── apgtspl.cpp
│   │   ├── apgtspl.h
│   │   ├── apgtsqry.cpp
│   │   ├── apgtsregconnect.h
│   │   ├── apgtsstr.cpp
│   │   ├── apgtsstr.h
│   │   ├── apgtstscread.cpp
│   │   ├── apgtstscread.h
│   │   ├── apiwraps.cpp
│   │   ├── apiwraps.h
│   │   ├── baseexception.cpp
│   │   ├── baseexception.h
│   │   ├── bn.cpp
│   │   ├── bn.h
│   │   ├── bnts.h
│   │   ├── charconv.cpp
│   │   ├── charconv.h
│   │   ├── chmfilereader.cpp
│   │   ├── chmfilereader.h
│   │   ├── commonregconnect.cpp
│   │   ├── commonregconnect.h
│   │   ├── counter.cpp
│   │   ├── counter.h
│   │   ├── countermgr.cpp
│   │   ├── countermgr.h
│   │   ├── cptshoot.h
│   │   ├── cstd.h
│   │   ├── debug.h
│   │   ├── dirmonitor.cpp
│   │   ├── dirmonitor.h
│   │   ├── dscread.cpp
│   │   ├── dscread.h
│   │   ├── enumstd.h
│   │   ├── error.dat
│   │   ├── event.cpp
│   │   ├── event.h
│   │   ├── filechange.cpp
│   │   ├── filechange.h
│   │   ├── fileread.cpp
│   │   ├── fileread.h
│   │   ├── filetracker.cpp
│   │   ├── filetracker.h
│   │   ├── find
│   │   ├── fs.cpp
│   │   ├── fs.h
│   │   ├── functions.h
│   │   ├── htmlfrag.cpp
│   │   ├── htmlfrag.h
│   │   ├── htmlfraglocal.cpp
│   │   ├── htmlfraglocal.h
│   │   ├── iniread.cpp
│   │   ├── iniread.h
│   │   ├── launchserv.h
│   │   ├── launchserv_i.c
│   │   ├── localdirmonitor.cpp
│   │   ├── localdirmonitor.h
│   │   ├── localecb.cpp
│   │   ├── localecb.h
│   │   ├── locallstreader.cpp
│   │   ├── locallstreader.h
│   │   ├── localregconnect.cpp
│   │   ├── logstring.cpp
│   │   ├── logstring.h
│   │   ├── makefile
│   │   ├── maxbuf.h
│   │   ├── msitstg.h
│   │   ├── mssccprj.scc
│   │   ├── mutexowner.cpp
│   │   ├── mutexowner.h
│   │   ├── nodestate.cpp
│   │   ├── nodestate.h
│   │   ├── pointer.h
│   │   ├── propnames.h
│   │   ├── readme.txt
│   │   ├── recentuse.cpp
│   │   ├── recentuse.h
│   │   ├── registrymonitor.cpp
│   │   ├── registrymonitor.h
│   │   ├── registrypasswords.cpp
│   │   ├── registrypasswords.h
│   │   ├── regutil.cpp
│   │   ├── regutil.h
│   │   ├── regweventviewer.cpp
│   │   ├── regweventviewer.h
│   │   ├── renderconnector.h
│   │   ├── resource.h
│   │   ├── safetime.cpp
│   │   ├── safetime.h
│   │   ├── sniff.cpp
│   │   ├── sniff.h
│   │   ├── sniffconnector.h
│   │   ├── sniffcontroller.h
│   │   ├── sniffcontrollerlocal.cpp
│   │   ├── sniffcontrollerlocal.h
│   │   ├── snifflocal.cpp
│   │   ├── snifflocal.h
│   │   ├── sources
│   │   ├── stateless.cpp
│   │   ├── stateless.h
│   │   ├── statuspages.cpp
│   │   ├── stdafx
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── sync.cpp
│   │   ├── sync.h
│   │   ├── templateread.cpp
│   │   ├── templateread.h
│   │   ├── threadpool.cpp
│   │   ├── threadpool.h
│   │   ├── topic.cpp
│   │   ├── topic.h
│   │   ├── topicshop.cpp
│   │   ├── topicshop.h
│   │   ├── troubleshooter_{5c96eeeb-043c-4b1f-a160-94acbf6b37d7}.sld
│   │   ├── tshoot.cpp
│   │   ├── tshoot.def
│   │   ├── tshoot.dsp
│   │   ├── tshoot.idl
│   │   ├── tshoot.rc
│   │   ├── tshootct.bmp
│   │   ├── tshootctrl.cpp
│   │   ├── tshootctrl.h
│   │   ├── tshootctrl.rgs
│   │   ├── tsnamevaluemgr.cpp
│   │   ├── tsnamevaluemgr.h
│   │   ├── variantbuilder.cpp
│   │   ├── variantbuilder.h
│   │   ├── versioninfo.cpp
│   │   └── versioninfo.h
│   └── dirs
├── vc_asms/
│   ├── vcrtl6/
│   │   ├── i386/
│   │   │   ├── atl.dll
│   │   │   ├── mfc42.dll
│   │   │   ├── mfc42u.dll
│   │   │   ├── msvcirt.dll
│   │   │   ├── msvcp60.dll
│   │   │   └── msvcp60.dll.8972
│   │   ├── makefile
│   │   ├── readme.txt
│   │   ├── sources
│   │   └── vcrtl.manifest
│   ├── vcrtl6int/
│   │   ├── genintlasms.cmd
│   │   ├── makefile
│   │   ├── sources
│   │   └── vcrtl.intl.manifest
│   ├── vcrtl6mui/
│   │   ├── genmuiasms.cmd
│   │   ├── makefile
│   │   ├── sources
│   │   └── vcrtl.mui.manifest
│   └── dirs
├── vccomsupport/
│   ├── comdef.h
│   ├── comip.h
│   ├── comraise.cpp
│   ├── comsupp.cpp
│   ├── comutil.cpp
│   ├── comutil.h
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── windows.com/
│   ├── cdm/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ansitest/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── unicodetest/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cdm.cpp
│   │   ├── cdm.def
│   │   ├── cdm.rc
│   │   ├── dirs
│   │   ├── sources.inc
│   │   └── version.rc
│   ├── inc/
│   │   ├── acpitabl.h
│   │   ├── asptlb.h
│   │   ├── diamond.h
│   │   ├── dllite.h
│   │   ├── download.h
│   │   ├── fileutil.h
│   │   ├── freelog.h
│   │   ├── install.h
│   │   ├── iu.h
│   │   ├── iucommon.h
│   │   ├── iuprogress.h
│   │   ├── loadengine.h
│   │   ├── logging.h
│   │   ├── memutil.h
│   │   ├── mistsafe.h
│   │   ├── osdet.h
│   │   ├── redirectutil.h
│   │   ├── regutil.h
│   │   ├── safefile.h
│   │   ├── safefunc.h
│   │   ├── safereg.h
│   │   ├── schemakeys.h
│   │   ├── schemamisc.h
│   │   ├── smbios.h
│   │   ├── stringutil.h
│   │   ├── timeutil.h
│   │   ├── trust.h
│   │   ├── urlagent.h
│   │   ├── urllogging.h
│   │   ├── waitutil.h
│   │   ├── wubios.h
│   │   ├── wuiutest.h
│   │   ├── wusafefn.h
│   │   ├── wutestkeys.h
│   │   └── wuverp.h
│   ├── iuctl/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ansitest/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── unicodetest/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── detection.cpp
│   │   ├── detection.h
│   │   ├── detection.rgs
│   │   ├── dirs
│   │   ├── evtmsgwnd.cpp
│   │   ├── evtmsgwnd.h
│   │   ├── iuctl.cpp
│   │   ├── iuctl.def
│   │   ├── iuctl.idl
│   │   ├── iuctl.rc
│   │   ├── iuctlcp.h
│   │   ├── iudl.cpp
│   │   ├── iudl.h
│   │   ├── loadengine.cpp
│   │   ├── progresslistener.cpp
│   │   ├── progresslistener.h
│   │   ├── progresslistener.rgs
│   │   ├── resource.h
│   │   ├── selfupd.cpp
│   │   ├── selfupd.h
│   │   ├── sources.inc
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── update.cpp
│   │   ├── update.h
│   │   ├── update.rgs
│   │   ├── update2.rgs
│   │   ├── updatecompletelistener.cpp
│   │   ├── updatecompletelistener.h
│   │   ├── updatecompletelistener.rgs
│   │   └── version.rc
│   ├── iuengine/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ansitest/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── unicodetest/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── wubios/
│   │   │   ├── bin/
│   │   │   │   ├── h2inc.exe
│   │   │   │   ├── includes.exe
│   │   │   │   ├── sed.exe
│   │   │   │   └── wubios.vxd
│   │   │   ├── inc/
│   │   │   │   ├── basedef.h
│   │   │   │   ├── configmg.h
│   │   │   │   ├── poppack.h
│   │   │   │   ├── pshpack1.h
│   │   │   │   ├── vmm.h
│   │   │   │   ├── vmm.inc
│   │   │   │   ├── vmmreg.h
│   │   │   │   ├── vwin32.h
│   │   │   │   └── vxdwraps.h
│   │   │   ├── lib/
│   │   │   │   └── vxdwraps.clb
│   │   │   ├── acpi.c
│   │   │   ├── control.c
│   │   │   ├── debug.c
│   │   │   ├── main.asm
│   │   │   ├── makefile
│   │   │   ├── smbios.c
│   │   │   ├── wubios.mk
│   │   │   └── wubiosp.h
│   │   ├── browse.cpp
│   │   ├── browse.h
│   │   ├── cdmi.cpp
│   │   ├── cdmp.cpp
│   │   ├── cdmp.h
│   │   ├── delexdl.cpp
│   │   ├── detect.cpp
│   │   ├── dirs
│   │   ├── download.cpp
│   │   ├── engmain.cpp
│   │   ├── expression.cpp
│   │   ├── expression.h
│   │   ├── history.cpp
│   │   ├── history.h
│   │   ├── install.cpp
│   │   ├── iuengine.cpp
│   │   ├── iuengine.def
│   │   ├── iuengine.h
│   │   ├── iuengine.rc
│   │   ├── iuident.txt
│   │   ├── iuxml.cpp
│   │   ├── iuxml.h
│   │   ├── manifest.cpp
│   │   ├── setopsts.cpp
│   │   ├── sources.inc
│   │   ├── sysspec.cpp
│   │   ├── v3applog.cpp
│   │   ├── v3applog.h
│   │   └── version.rc
│   ├── lib/
│   │   ├── detect/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ansitest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicodetest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── findoem.cpp
│   │   │   ├── osdet.cpp
│   │   │   ├── osdetutl.cpp
│   │   │   └── sources.inc
│   │   ├── download/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ansitest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicodetest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── dlcache.cpp
│   │   │   ├── dlcache.h
│   │   │   ├── dlhttp.cpp
│   │   │   ├── dlutil.cpp
│   │   │   ├── dlutil.h
│   │   │   ├── download.cpp
│   │   │   └── sources.inc
│   │   ├── install/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ansitest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicodetest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── drvinst.cpp
│   │   │   ├── install.cpp
│   │   │   └── sources.inc
│   │   ├── logging/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ansitest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicodetest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── freelog.cpp
│   │   │   ├── iulogger.cpp
│   │   │   └── sources.inc
│   │   ├── schemamisc/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── schemakeys.cpp
│   │   │   ├── schemamisc.cpp
│   │   │   └── sources.inc
│   │   ├── testkeys/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── sources.inc
│   │   │   └── wutestkeys.cpp
│   │   ├── trust/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ansitest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── testtrust/
│   │   │   │   ├── testtrust.cpp
│   │   │   │   ├── testtrust.dsp
│   │   │   │   └── testtrust.dsw
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicodetest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.h
│   │   │   ├── trust.cpp
│   │   │   └── trustpriv.h
│   │   ├── urlagent/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── sources.inc
│   │   │   └── urlagent.cpp
│   │   ├── urllogging/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── placefia.txt
│   │   │   │   ├── placefiw.txt
│   │   │   │   ├── sources.inc
│   │   │   │   ├── testisconnected.cpp
│   │   │   │   ├── testisconnected.rc
│   │   │   │   ├── version.rc
│   │   │   │   └── wu.ico
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── internet.cpp
│   │   │   ├── sources.inc
│   │   │   └── urllogging.cpp
│   │   ├── util/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ansitest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicodetest/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── bincompatible.cpp
│   │   │   ├── dirs
│   │   │   ├── ensureacls.cpp
│   │   │   ├── fileutil.cpp
│   │   │   ├── memutil.cpp
│   │   │   ├── redirectutil.cpp
│   │   │   ├── regutil.cpp
│   │   │   ├── sources.inc
│   │   │   ├── stringutil.cpp
│   │   │   ├── timeutil.cpp
│   │   │   └── waitutil.cpp
│   │   ├── wusafefn/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── safecs.cpp
│   │   │   ├── safefile.cpp
│   │   │   ├── safelib.cpp
│   │   │   ├── safepath.cpp
│   │   │   ├── safereg.cpp
│   │   │   ├── sources.inc
│   │   │   └── stdafx.h
│   │   └── dirs
│   ├── sld/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── windows_update_autoupdate_{456ff73f-245f-4564-baf5-177a8516f6cf}.sld
│   │   ├── windows_update_base_{6e338bcd-3057-46c0-80ad-0dfbe8ae40b9}.sld
│   │   ├── windows_update_cdm_{4c918561-aed2-4918-8124-f61da17a131a}.sld
│   │   └── windows_update_shortcut_{b8753f12-a54d-4c9f-b739-e6891932f933}.sld
│   ├── winupd/
│   │   ├── include/
│   │   │   └── sysinfo.h
│   │   ├── lib/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── sysinfo.cpp
│   │   ├── wupdinfo/
│   │   │   ├── cathelp.cpp
│   │   │   ├── cathelpp.h
│   │   │   ├── cruntime.cpp
│   │   │   ├── cruntime.h
│   │   │   ├── cwupd.cpp
│   │   │   ├── cwupd.h
│   │   │   ├── cwupdinfo.rgs
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── version.rc
│   │   │   ├── wupdinfo.clw
│   │   │   ├── wupdinfo.cpp
│   │   │   ├── wupdinfo.def
│   │   │   ├── wupdinfo.dsp
│   │   │   ├── wupdinfo.dsw
│   │   │   ├── wupdinfo.idl
│   │   │   ├── wupdinfo.rc
│   │   │   ├── wupdinfops.def
│   │   │   └── wupdinfops.mk
│   │   ├── wupdmgr/
│   │   │   ├── infostub.rc
│   │   │   ├── infostub.rc2
│   │   │   ├── makefile
│   │   │   ├── msg.mc
│   │   │   ├── res.rc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stubexe.h
│   │   │   ├── version.rc
│   │   │   ├── wu.ico
│   │   │   └── wupdmgr.cpp
│   │   └── dirs
│   ├── wuau/
│   │   ├── inc/
│   │   │   ├── aubasecatalog.h
│   │   │   ├── aucatitem.h
│   │   │   ├── aucompat.h
│   │   │   ├── aucomres.h
│   │   │   ├── audirectory.h
│   │   │   ├── aumsgs.h
│   │   │   ├── auregkeys.h
│   │   │   ├── ausvc.h
│   │   │   ├── auwait.h
│   │   │   ├── link.h
│   │   │   └── wuaustate.h
│   │   ├── wuauclt/
│   │   │   ├── resources/
│   │   │   │   ├── asterisk.ico
│   │   │   │   ├── aurtfwrapper.htm
│   │   │   │   ├── check.bmp
│   │   │   │   ├── clear.bmp
│   │   │   │   ├── grayout.bmp
│   │   │   │   ├── handcurs.cur
│   │   │   │   ├── headeric.bmp
│   │   │   │   ├── sidebar.bmp
│   │   │   │   ├── wu.ico
│   │   │   │   └── wuau.ico
│   │   │   ├── aucltcatalog.cpp
│   │   │   ├── aucltcatalog.h
│   │   │   ├── auinternals.cpp
│   │   │   ├── auinternals.h
│   │   │   ├── cltdebug.cpp
│   │   │   ├── cltdebug.h
│   │   │   ├── contents.rc
│   │   │   ├── customlb.cpp
│   │   │   ├── customlb.h
│   │   │   ├── customlbacc.cpp
│   │   │   ├── customlbacc.h
│   │   │   ├── dialogs.cpp
│   │   │   ├── installcallback.cpp
│   │   │   ├── log
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── promptuserdlg.cpp
│   │   │   ├── promptuserdlg.h
│   │   │   ├── reminder.cpp
│   │   │   ├── resource.h
│   │   │   ├── settingsdlg.cpp
│   │   │   ├── sources
│   │   │   ├── trayicon.cpp
│   │   │   ├── version.rc
│   │   │   ├── wrkthread.cpp
│   │   │   ├── wrkthread.h
│   │   │   ├── wuauclt.cpp
│   │   │   ├── wuauclt.h
│   │   │   ├── wuauclt.manifest
│   │   │   └── wuauclt.rc
│   │   ├── wuaueng/
│   │   │   ├── aucatalog.cpp
│   │   │   ├── aucatalog.h
│   │   │   ├── aucpl.cpp
│   │   │   ├── aucpl.h
│   │   │   ├── audownload.cpp
│   │   │   ├── audownload.h
│   │   │   ├── aueventlog.cpp
│   │   │   ├── aueventlog.h
│   │   │   ├── aueventmsgs.mc
│   │   │   ├── ausens.cpp
│   │   │   ├── ausens.h
│   │   │   ├── auservinternals.cpp
│   │   │   ├── auservinternals.h
│   │   │   ├── ausessions.cpp
│   │   │   ├── ausessions.h
│   │   │   ├── auxml.cpp
│   │   │   ├── auxml.h
│   │   │   ├── caustate.cpp
│   │   │   ├── caustate.h
│   │   │   ├── cauwait.h
│   │   │   ├── makefile
│   │   │   ├── muiutil.cpp
│   │   │   ├── muiutil.h
│   │   │   ├── pch.h
│   │   │   ├── prsheet.cpp
│   │   │   ├── prsheet.h
│   │   │   ├── register.cpp
│   │   │   ├── resource.h
│   │   │   ├── selfreg.inf
│   │   │   ├── selfupdate.cpp
│   │   │   ├── service.cpp
│   │   │   ├── service.h
│   │   │   ├── sources
│   │   │   ├── statusping.cpp
│   │   │   ├── tscompat.cpp
│   │   │   ├── tscompat.h
│   │   │   ├── updates.cpp
│   │   │   ├── updates.h
│   │   │   ├── version.rc
│   │   │   ├── wu.ico
│   │   │   ├── wuau.adm
│   │   │   ├── wuaueng.cpp
│   │   │   ├── wuaueng.def
│   │   │   ├── wuaueng.h
│   │   │   ├── wuaueng.manifest
│   │   │   ├── wuaueng.rc
│   │   │   ├── wuauengi.idl
│   │   │   └── wuauhelp.chm
│   │   ├── wuaulib/
│   │   │   ├── aubasecatalog.cpp
│   │   │   ├── aucompat.cpp
│   │   │   ├── audirectory.cpp
│   │   │   ├── auwait.cpp
│   │   │   ├── cfreg.cpp
│   │   │   ├── criticalfixreg.h
│   │   │   ├── debug.cpp
│   │   │   ├── helpers.cpp
│   │   │   ├── itemlist.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── platform.cpp
│   │   │   ├── sources
│   │   │   ├── wuaulib.h
│   │   │   └── xmllog.cpp
│   │   ├── wuauserv/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── version.rc
│   │   │   ├── wuauserv.cpp
│   │   │   └── wuauserv.def
│   │   └── dirs
│   ├── wuv3/
│   │   ├── cdm/
│   │   │   ├── cdmau/
│   │   │   │   ├── cdmau.cpp
│   │   │   │   ├── cdmau.dsp
│   │   │   │   ├── go.bat
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── live/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── testcdm/
│   │   │   │   ├── go.bat
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── testcdm.cpp
│   │   │   ├── cdm.cpp
│   │   │   ├── cdm.def
│   │   │   ├── cdm.rc
│   │   │   ├── cdmp.cpp
│   │   │   ├── cdmp.h
│   │   │   ├── dirs
│   │   │   ├── sources.inc
│   │   │   └── version.rc
│   │   ├── cdminc/
│   │   │   ├── ar.h
│   │   │   ├── bucket.h
│   │   │   ├── cdm.h
│   │   │   ├── diamond.h
│   │   │   ├── download.h
│   │   │   ├── drvinfo.h
│   │   │   ├── filecrc.h
│   │   │   ├── findoem.h
│   │   │   ├── log.h
│   │   │   ├── newtrust.h
│   │   │   ├── osdet.h
│   │   │   ├── try_catch.h
│   │   │   ├── wustl.h
│   │   │   └── wuv3cdm.h
│   │   ├── cdmlib/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── bucket.cpp
│   │   │   ├── calccrc.cpp
│   │   │   ├── cdmlibp.h
│   │   │   ├── diamond.cpp
│   │   │   ├── dirs
│   │   │   ├── download.cpp
│   │   │   ├── drvinfo.cpp
│   │   │   ├── findoem.cpp
│   │   │   ├── log.cpp
│   │   │   ├── newtrust.cpp
│   │   │   ├── sources.inc
│   │   │   └── usecrc.cpp
│   │   ├── inc/
│   │   │   ├── applog.h
│   │   │   ├── autoupd.h
│   │   │   ├── bstr.h
│   │   │   ├── cbitmask.h
│   │   │   ├── ccatalog.h
│   │   │   ├── ccdm.h
│   │   │   ├── cstate.h
│   │   │   ├── cwudload.h
│   │   │   ├── debug.h
│   │   │   ├── locstr.h
│   │   │   ├── selection.h
│   │   │   ├── servpaus.h
│   │   │   ├── speed.h
│   │   │   ├── v3stdlib.h
│   │   │   ├── varray.h
│   │   │   ├── wuerror.h
│   │   │   ├── wuv3.h
│   │   │   ├── wuv3ctl.h
│   │   │   └── wuv3sys.h
│   │   ├── osdet/
│   │   │   ├── live/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── osdet.cpp
│   │   │   ├── osdet.def
│   │   │   ├── osdet.rc
│   │   │   ├── sources.inc
│   │   │   └── version.rc
│   │   ├── wsdu/
│   │   │   ├── wsdu/
│   │   │   │   ├── dynamic.h
│   │   │   │   ├── fdi.cpp
│   │   │   │   ├── log.cpp
│   │   │   │   ├── log.h
│   │   │   │   ├── makefile
│   │   │   │   ├── placefil.txt
│   │   │   │   ├── sources
│   │   │   │   ├── version.rc
│   │   │   │   ├── wsdu.cpp
│   │   │   │   ├── wsdu.def
│   │   │   │   ├── wsdu.h
│   │   │   │   └── wsdu.rc
│   │   │   ├── wsdueng/
│   │   │   │   ├── download.cpp
│   │   │   │   ├── dudriver.cpp
│   │   │   │   ├── dudriver.h
│   │   │   │   ├── dynamic.h
│   │   │   │   ├── fdi.cpp
│   │   │   │   ├── log.cpp
│   │   │   │   ├── log.h
│   │   │   │   ├── makefile
│   │   │   │   ├── multiszarray.cpp
│   │   │   │   ├── multiszarray.h
│   │   │   │   ├── placefil.txt
│   │   │   │   ├── sources
│   │   │   │   ├── v3server.cpp
│   │   │   │   ├── v3server.h
│   │   │   │   ├── version.rc
│   │   │   │   ├── wsdueng.cpp
│   │   │   │   ├── wsdueng.def
│   │   │   │   ├── wsdueng.h
│   │   │   │   └── wsdueng.rc
│   │   │   └── dirs
│   │   ├── wudetect/
│   │   │   ├── 40bitsecurity.cpp
│   │   │   ├── atol.cpp
│   │   │   ├── detdlls.h
│   │   │   ├── detection.cpp
│   │   │   ├── detection.h
│   │   │   ├── expression.cpp
│   │   │   ├── expression.h
│   │   │   ├── filever.cpp
│   │   │   ├── makefile
│   │   │   ├── regkeybinary.cpp
│   │   │   ├── regkeyexists.cpp
│   │   │   ├── regkeysubstr.cpp
│   │   │   ├── regkeyversion.cpp
│   │   │   ├── sources
│   │   │   ├── utils2.cpp
│   │   │   ├── utils2.h
│   │   │   ├── version.rc
│   │   │   ├── wudetect.cpp
│   │   │   ├── wudetect.def
│   │   │   └── wudetect.h
│   │   ├── wuv3/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── applog.cpp
│   │   │   ├── cbitmask.cpp
│   │   │   ├── ccatalog.cpp
│   │   │   ├── cstate.cpp
│   │   │   ├── cwudload.cpp
│   │   │   ├── debug.cpp
│   │   │   ├── dirs
│   │   │   ├── locstr.cpp
│   │   │   ├── selection.cpp
│   │   │   ├── sources.inc
│   │   │   ├── speed.cpp
│   │   │   ├── string.cpp
│   │   │   ├── util.cpp
│   │   │   ├── version.cpp
│   │   │   ├── wufix.cpp
│   │   │   └── wuvar.cpp
│   │   ├── wuv3is/
│   │   │   ├── live/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── testctl/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── testctl.cpp
│   │   │   ├── autoupd.cpp
│   │   │   ├── callback.cpp
│   │   │   ├── callback.h
│   │   │   ├── ccdm.cpp
│   │   │   ├── ctltest.htm
│   │   │   ├── cv3.cpp
│   │   │   ├── cv3.h
│   │   │   ├── cv3.rgs
│   │   │   ├── detect.cpp
│   │   │   ├── detect.h
│   │   │   ├── dirs
│   │   │   ├── filecopy.avi
│   │   │   ├── history.cpp
│   │   │   ├── history.h
│   │   │   ├── insengdet.txt
│   │   │   ├── install.cpp
│   │   │   ├── install.h
│   │   │   ├── printers.cpp
│   │   │   ├── printers.h
│   │   │   ├── progress.cpp
│   │   │   ├── progress.h
│   │   │   ├── resource.h
│   │   │   ├── safearr.cpp
│   │   │   ├── safearr.h
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── template.cpp
│   │   │   ├── template.h
│   │   │   ├── version.rc
│   │   │   ├── winres.h
│   │   │   ├── wuv3is.cpp
│   │   │   ├── wuv3is.def
│   │   │   ├── wuv3is.idl
│   │   │   ├── wuv3is.rc
│   │   │   └── wuv3isps.def
│   │   ├── dirs
│   │   └── wuppt.inc
│   ├── dirs
│   ├── myproject.mk
│   ├── project.mk
│   └── wu.inc
├── zone_internetgames/
│   ├── binaries/
│   │   ├── i386/
│   │   │   ├── bckg.chm
│   │   │   ├── bckg.dll
│   │   │   ├── bckg.pdb
│   │   │   ├── bckgres.dll
│   │   │   ├── bckgres.pdb
│   │   │   ├── bckgzm.exe
│   │   │   ├── bckgzm.pdb
│   │   │   ├── chkr.chm
│   │   │   ├── chkr.dll
│   │   │   ├── chkr.pdb
│   │   │   ├── chkrres.dll
│   │   │   ├── chkrres.pdb
│   │   │   ├── chkrzm.exe
│   │   │   ├── chkrzm.pdb
│   │   │   ├── cmnclim.dll
│   │   │   ├── cmnclim.pdb
│   │   │   ├── cmnresm.dll
│   │   │   ├── cmnresm.pdb
│   │   │   ├── hrtz.chm
│   │   │   ├── hrtz.dll
│   │   │   ├── hrtz.pdb
│   │   │   ├── hrtzres.dll
│   │   │   ├── hrtzres.pdb
│   │   │   ├── hrtzzm.exe
│   │   │   ├── hrtzzm.pdb
│   │   │   ├── igames.inf
│   │   │   ├── internet_backgammon_{30062ed5-54ff-438c-bce4-5f95dc11637a}.sld
│   │   │   ├── internet_checkers_{a540635d-1e98-4be9-9a4f-b3b94d89e29f}.sld
│   │   │   ├── internet_games_core_{0d747448-b656-4277-8a75-6e971d018b77}.sld
│   │   │   ├── internet_hearts_{6188ce1f-1ae6-4dbd-8a22-d787cc33b165}.sld
│   │   │   ├── internet_reversi_{d5722e14-7257-46ba-95fb-8672ca6eba94}.sld
│   │   │   ├── internet_spades_{a6d245bc-52ce-4f35-bd01-90cf255e5ebc}.sld
│   │   │   ├── rvse.chm
│   │   │   ├── rvse.dll
│   │   │   ├── rvse.pdb
│   │   │   ├── rvseres.dll
│   │   │   ├── rvseres.pdb
│   │   │   ├── rvsezm.exe
│   │   │   ├── rvsezm.pdb
│   │   │   ├── shvl.chm
│   │   │   ├── shvl.dll
│   │   │   ├── shvl.pdb
│   │   │   ├── shvlres.dll
│   │   │   ├── shvlres.pdb
│   │   │   ├── shvlzm.exe
│   │   │   ├── shvlzm.pdb
│   │   │   ├── uniansi.dll
│   │   │   ├── uniansi.pdb
│   │   │   ├── zclientm.exe
│   │   │   ├── zclientm.pdb
│   │   │   ├── zcorem.dll
│   │   │   ├── zcorem.pdb
│   │   │   ├── zeeverm.dll
│   │   │   ├── zeeverm.pdb
│   │   │   ├── znetm.dll
│   │   │   ├── znetm.pdb
│   │   │   ├── zoneclim.dll
│   │   │   ├── zoneclim.pdb
│   │   │   ├── zonelibm.dll
│   │   │   ├── zonelibm.pdb
│   │   │   ├── zoneoc.dll
│   │   │   └── zoneoc.pdb
│   │   ├── makefile
│   │   └── sources
│   └── dirs
├── dirs
└── project.mk
```
