# net/

`net/` spans packet/driver-facing layers, transports, client APIs, setup, management and network services. NIC drivers also live in [`drivers/net`](../../drivers/net), SMB redirector/server in [`base/fs`](../../base/fs), and applications in `inetsrv/`/`inetcore/`. The build order is in [`net/dirs`](../../net/dirs); [all nested folders](../catalog/net.md) are cataloged.

For the detailed component guide, see [agents/components/net.md](../agents/components/net.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
net/
├── 1394/
│   ├── arp/
│   │   ├── kdext/
│   │   │   ├── a13kd.def
│   │   │   ├── c.h
│   │   │   ├── common.h
│   │   │   ├── dbgarp.c
│   │   │   ├── dbgrm.c
│   │   │   ├── dbgrm.h
│   │   │   ├── dummy.c
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── myrm.c
│   │   │   ├── parse.c
│   │   │   ├── parse.h
│   │   │   ├── rmtest.h
│   │   │   ├── sources
│   │   │   ├── t.c
│   │   │   ├── util.c
│   │   │   └── util.h
│   │   ├── sys/
│   │   │   ├── nt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── arp.c
│   │   │   ├── arp1394.rc
│   │   │   ├── buf.c
│   │   │   ├── ccdefs.h
│   │   │   ├── cfg.c
│   │   │   ├── co.c
│   │   │   ├── dbg.c
│   │   │   ├── dbg.h
│   │   │   ├── dirs
│   │   │   ├── eth.c
│   │   │   ├── fake.c
│   │   │   ├── fake.h
│   │   │   ├── ioctl.c
│   │   │   ├── ip.c
│   │   │   ├── mcap.c
│   │   │   ├── md5.c
│   │   │   ├── n13cfg.c
│   │   │   ├── nd.c
│   │   │   ├── notes.txt
│   │   │   ├── nt.c
│   │   │   ├── pkt.c
│   │   │   ├── precomp.h
│   │   │   ├── priv.h
│   │   │   ├── rm.c
│   │   │   ├── rm.h
│   │   │   ├── todo.txt
│   │   │   ├── util.c
│   │   │   └── wmi.c
│   │   └── dirs
│   ├── componentdef/
│   │   ├── ip1394_component_description.htm
│   │   ├── ip1394_{b04fd384-3c4b-433b-bfc3-ffac277f7962}.sld
│   │   ├── ip1394inf.sld
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── enum/
│   │   ├── sys/
│   │   │   ├── enum1394.c
│   │   │   ├── enum1394.h
│   │   │   ├── enum1394.inf
│   │   │   ├── enum1394.rc
│   │   │   ├── enum1394.src
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   ├── inc/
│   │   ├── a13ioctl.h
│   │   ├── ndis1394.h
│   │   ├── nicarp.h
│   │   └── rfc2734.h
│   ├── inf/
│   │   ├── enum1394.inx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── net1394.inx
│   │   └── sources
│   ├── nic/
│   │   ├── sys/
│   │   │   ├── bcm.c
│   │   │   ├── bcm.h
│   │   │   ├── ccdefs.h
│   │   │   ├── channel.c
│   │   │   ├── cm.c
│   │   │   ├── cm.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── driver.c
│   │   │   ├── globals.c
│   │   │   ├── irp.c
│   │   │   ├── irp.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── md5.c
│   │   │   ├── md5.h
│   │   │   ├── mp.c
│   │   │   ├── mp.h
│   │   │   ├── net1394.inf
│   │   │   ├── nic1394w.inf
│   │   │   ├── nicwmi.h
│   │   │   ├── nicwmi.mof
│   │   │   ├── notes.txt
│   │   │   ├── nt.c
│   │   │   ├── pktlog.c
│   │   │   ├── pktlog.h
│   │   │   ├── precomp.h
│   │   │   ├── priv.h
│   │   │   ├── receive.c
│   │   │   ├── receive.h
│   │   │   ├── send.c
│   │   │   ├── send.h
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   └── version.rc
│   │   └── dirs
│   ├── tools/
│   │   ├── ipfwadm/
│   │   │   ├── cmd.c
│   │   │   ├── common.h
│   │   │   ├── doifw.cmd
│   │   │   ├── ini.c
│   │   │   ├── ipfwadm.c
│   │   │   ├── ipfwadm.ini
│   │   │   ├── ipfwadm.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   └── dirs
├── atm/
│   ├── arp/
│   │   ├── atmarp/
│   │   │   ├── aac.c
│   │   │   ├── aas.c
│   │   │   ├── atmarp.c
│   │   │   ├── atmarp.rc
│   │   │   ├── atmmsg.mc
│   │   │   ├── common.h
│   │   │   ├── externs.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── utils.c
│   │   ├── atmarpc/
│   │   │   ├── aaqos.h
│   │   │   ├── aawmi.h
│   │   │   ├── adapter.c
│   │   │   ├── arpcfg.c
│   │   │   ├── arpif.c
│   │   │   ├── arppkt.c
│   │   │   ├── arppkt.h
│   │   │   ├── arpproc.c
│   │   │   ├── arpwmi.c
│   │   │   ├── atmarp.h
│   │   │   ├── atmarp.rc
│   │   │   ├── callmgr.c
│   │   │   ├── cmddk.h
│   │   │   ├── cubdd.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── externs.h
│   │   │   ├── init.c
│   │   │   ├── ioctl.c
│   │   │   ├── ioctl.h
│   │   │   ├── ipmcast.c
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── marspkt.c
│   │   │   ├── marspkt.h
│   │   │   ├── notes.txt
│   │   │   ├── ntentry.c
│   │   │   ├── ntuser.doc
│   │   │   ├── oemsetup.inf
│   │   │   ├── precomp.h
│   │   │   ├── qos.c
│   │   │   ├── sources
│   │   │   ├── space.c
│   │   │   ├── system.h
│   │   │   ├── timeouts.c
│   │   │   └── utils.c
│   │   ├── atmarps/
│   │   │   ├── arp.h
│   │   │   ├── arps.c
│   │   │   ├── arps.rc
│   │   │   ├── data.c
│   │   │   ├── data.h
│   │   │   ├── debug.h
│   │   │   ├── file.h
│   │   │   ├── intf.h
│   │   │   ├── ioctl.c
│   │   │   ├── ioctl.h
│   │   │   ├── makefile
│   │   │   ├── mars.c
│   │   │   ├── mars.h
│   │   │   ├── ndis.c
│   │   │   ├── notes.txt
│   │   │   ├── oemsetup.inf
│   │   │   ├── precomp.h
│   │   │   ├── protos.h
│   │   │   ├── registry.c
│   │   │   ├── sources
│   │   │   ├── timer.c
│   │   │   ├── timer.h
│   │   │   └── util.c
│   │   ├── kdext/
│   │   │   ├── aac.c
│   │   │   ├── aackd.def
│   │   │   ├── atmarpkd.def
│   │   │   ├── common.h
│   │   │   ├── dummy.c
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── ndis.c
│   │   │   ├── notes.txt
│   │   │   ├── parse.c
│   │   │   ├── parse.h
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   └── util.h
│   │   └── dirs
│   ├── componentdef/
│   │   ├── atm_component_description.htm
│   │   ├── atm_{431b17ce-9c70-4f75-83ae-f1a50aafd403}.sld
│   │   ├── atmarps_srv.sld
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── epvc/
│   │   ├── inf/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── netepvcm.inx
│   │   │   ├── netepvcp.inx
│   │   │   ├── netepvcp_inf_{4ec8905e-9006-4bdd-9b44-90da4a13a297}.sld
│   │   │   └── sources
│   │   ├── notify/
│   │   │   ├── atmpvcno.def
│   │   │   ├── dlldata.c
│   │   │   ├── dllmain.cpp
│   │   │   ├── implinc.cpp
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── mystring.cpp
│   │   │   ├── mystring.h
│   │   │   ├── pch.h
│   │   │   ├── proto.h
│   │   │   ├── reg.cpp
│   │   │   ├── resource.h
│   │   │   ├── sfilter.cpp
│   │   │   ├── sfilter.h
│   │   │   ├── sfilter.rc
│   │   │   ├── sfilter.rgs
│   │   │   ├── sfiltern.idl
│   │   │   ├── sources
│   │   │   ├── str.h
│   │   │   └── typedefs.h
│   │   ├── sys/
│   │   │   ├── atmepvc.rc
│   │   │   ├── ccdefs.h
│   │   │   ├── client.c
│   │   │   ├── client.h
│   │   │   ├── debug.h
│   │   │   ├── driver.c
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── miniport.c
│   │   │   ├── miniport.h
│   │   │   ├── notes.txt
│   │   │   ├── precomp.h
│   │   │   ├── priv.h
│   │   │   ├── protocol.c
│   │   │   ├── protocol.h
│   │   │   ├── rm.c
│   │   │   ├── rm.h
│   │   │   ├── rmdbg.h
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   ├── util.h
│   │   │   ├── wrapper.c
│   │   │   └── wrapper.h
│   │   └── dirs
│   ├── inc/
│   │   ├── atm40.h
│   │   ├── rwanuser.h
│   │   └── ws2atmsp.h
│   ├── lane/
│   │   ├── exe/
│   │   │   ├── atmlane.c
│   │   │   ├── atmlane.rc
│   │   │   ├── atmmsg.mc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── kdext/
│   │   │   ├── kdlane.c
│   │   │   ├── kdlane.def
│   │   │   ├── kdlane.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── sys/
│   │   │   ├── adapter.c
│   │   │   ├── atmlane.h
│   │   │   ├── atmlane.rc
│   │   │   ├── callmgr.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── elanpkt.c
│   │   │   ├── elanproc.c
│   │   │   ├── event.h
│   │   │   ├── externs.h
│   │   │   ├── ioctl.c
│   │   │   ├── irpstrng.h
│   │   │   ├── lane10.h
│   │   │   ├── lecs.cfg
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── miniport.c
│   │   │   ├── ntentry.c
│   │   │   ├── oidstrng.h
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── space.c
│   │   │   ├── tracelog.c
│   │   │   ├── tracelog.h
│   │   │   └── utils.c
│   │   └── dirs
│   ├── rawwan/
│   │   ├── sys/
│   │   │   ├── addr.c
│   │   │   ├── config.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── externs.h
│   │   │   ├── info.c
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── mediasp.c
│   │   │   ├── ndisbind.c
│   │   │   ├── ndisconn.c
│   │   │   ├── ntentry.c
│   │   │   ├── precomp.h
│   │   │   ├── rawwan.rc
│   │   │   ├── receive.c
│   │   │   ├── rwandata.h
│   │   │   ├── rwannt.h
│   │   │   ├── rwanpub.h
│   │   │   ├── send.c
│   │   │   ├── sources
│   │   │   ├── space.c
│   │   │   ├── system.h
│   │   │   ├── tdiconn.c
│   │   │   ├── utils.c
│   │   │   └── vc.c
│   │   ├── tdi/
│   │   │   ├── atmsp.c
│   │   │   ├── atmsp.h
│   │   │   ├── externs.h
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── rwanatm.h
│   │   │   └── sources
│   │   └── dirs
│   ├── samples/
│   │   └── atmsmpl/
│   │       ├── app/
│   │       │   ├── atmsmapp.c
│   │       │   ├── atmsmapp.h
│   │       │   ├── atmsmapp.rc
│   │       │   ├── makefile
│   │       │   ├── sources
│   │       │   ├── utils.c
│   │       │   └── utils.h
│   │       ├── driver/
│   │       │   ├── adapter.c
│   │       │   ├── atmsmdbg.c
│   │       │   ├── atmsmdbg.h
│   │       │   ├── atmsmdrv.c
│   │       │   ├── atmsmdrv.h
│   │       │   ├── atmsmdrv.rc
│   │       │   ├── callmgr.c
│   │       │   ├── globals.c
│   │       │   ├── ioctl.c
│   │       │   ├── makefile
│   │       │   ├── misc.c
│   │       │   ├── netatmsm.inf
│   │       │   ├── precomp.h
│   │       │   ├── proto.h
│   │       │   ├── request.c
│   │       │   ├── sendrecv.c
│   │       │   └── sources
│   │       ├── inc/
│   │       │   └── atmsample.h
│   │       ├── atmsmple.htm
│   │       └── dirs
│   ├── winsock/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wshatm.c
│   │   ├── wshatm.def
│   │   └── wshatm.rc
│   └── dirs
├── config/
│   ├── common/
│   │   ├── ncbase/
│   │   │   ├── afilestr.cpp
│   │   │   ├── makefile
│   │   │   ├── naming.cpp
│   │   │   ├── ncatlps.cpp
│   │   │   ├── ncatlui.cpp
│   │   │   ├── ncbase.cpp
│   │   │   ├── nccfgmgr.cpp
│   │   │   ├── ncinf.cpp
│   │   │   ├── ncipaddr.cpp
│   │   │   ├── ncmem.cpp
│   │   │   ├── ncmisc.cpp
│   │   │   ├── ncmsz.cpp
│   │   │   ├── ncperms.cpp
│   │   │   ├── ncreg.cpp
│   │   │   ├── ncreg2.cpp
│   │   │   ├── ncregq.cpp
│   │   │   ├── ncsetup.cpp
│   │   │   ├── ncshell.cpp
│   │   │   ├── ncstring.cpp
│   │   │   ├── ncstrs.cpp
│   │   │   ├── ncsvc.cpp
│   │   │   ├── ncui.cpp
│   │   │   ├── ncutil.cpp
│   │   │   ├── pch.h
│   │   │   ├── pidlutil.cpp
│   │   │   ├── regkyexp.cpp
│   │   │   ├── regkysec.cpp
│   │   │   ├── sources
│   │   │   └── trnrgsec.cpp
│   │   ├── ncdebug/
│   │   │   ├── unit/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── benchmrk.cpp
│   │   │   ├── dbgflags.cpp
│   │   │   ├── diagcmn.cpp
│   │   │   ├── diagctx.cpp
│   │   │   ├── makefile
│   │   │   ├── ncdebug.cpp
│   │   │   ├── pch.h
│   │   │   ├── sources
│   │   │   ├── trace.cpp
│   │   │   └── tracetag.cpp
│   │   ├── nclan/
│   │   │   ├── lancmn.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   └── sources
│   │   ├── ncnetcfg/
│   │   │   ├── kkcwinf.cpp
│   │   │   ├── kkenet.cpp
│   │   │   ├── kkreg.cpp
│   │   │   ├── kkstl.cpp
│   │   │   ├── kkutils.cpp
│   │   │   ├── makefile
│   │   │   ├── ncnetcfg.cpp
│   │   │   ├── ncnetcfg2.cpp
│   │   │   ├── ncpnp.cpp
│   │   │   ├── netinfid.cpp
│   │   │   ├── notifval.cpp
│   │   │   ├── pch.h
│   │   │   └── sources
│   │   ├── ncnetcon/
│   │   │   ├── makefile
│   │   │   ├── ncconv.cpp
│   │   │   ├── ncconv.h
│   │   │   ├── ncnetcon.cpp
│   │   │   ├── pch.h
│   │   │   └── sources
│   │   ├── ncoc/
│   │   │   ├── makefile
│   │   │   ├── ncoc.cpp
│   │   │   ├── ncsnmp.cpp
│   │   │   ├── ncsnmp.h
│   │   │   ├── pch.h
│   │   │   └── sources
│   │   ├── ncras/
│   │   │   ├── makefile
│   │   │   ├── ncras.cpp
│   │   │   ├── pch.h
│   │   │   └── sources
│   │   ├── nctraceui/
│   │   │   ├── checks.bmp
│   │   │   ├── flagspage.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── tagspage.cpp
│   │   │   ├── traceui.cpp
│   │   │   ├── traceui.h
│   │   │   └── traceui.rc
│   │   └── dirs
│   ├── dbgext/
│   │   ├── exts.cpp
│   │   ├── makefile
│   │   ├── ncext.c
│   │   ├── ncext.def
│   │   ├── ncext.h
│   │   ├── ncext.rc
│   │   ├── pch.h
│   │   ├── readme.txt
│   │   └── sources
│   ├── embedded/
│   │   ├── ics_discover_and_control_client_{88b6f68e-311a-48a5-b9f6-da50d14145ae}.sld
│   │   ├── internet connection sharing discovery and control component description.htm
│   │   ├── netcfg_{3b679106-fb02-453d-9b29-91393a3ca6a1}.sld
│   │   ├── netconfig.htm
│   │   └── netshell_{84ada114-0053-4e83-8a1b-ae126f127b4b}.sld
│   ├── idl/
│   │   └── commctrl.idl
│   ├── inc/
│   │   ├── afilestr.h
│   │   ├── benchmrk.h
│   │   ├── dbgflags.h
│   │   ├── diag.h
│   │   ├── diagctx.h
│   │   ├── gpbase.h
│   │   ├── ipaddr.ico
│   │   ├── ipafval.h
│   │   ├── kkcwinf.h
│   │   ├── kkenet.h
│   │   ├── kklog.h
│   │   ├── kkreg.h
│   │   ├── kkstl.h
│   │   ├── kkutils.h
│   │   ├── lancmn.h
│   │   ├── nameres.h
│   │   ├── naming.h
│   │   ├── naming.rc
│   │   ├── ncatl.h
│   │   ├── ncatlps.h
│   │   ├── ncatlui.h
│   │   ├── ncbase.h
│   │   ├── nccfgmgr.h
│   │   ├── nccom.h
│   │   ├── ncdebug.h
│   │   ├── ncdefine.h
│   │   ├── nceh.h
│   │   ├── ncerror.h
│   │   ├── ncexcept.h
│   │   ├── ncinf.h
│   │   ├── ncipaddr.h
│   │   ├── ncmem.h
│   │   ├── ncmisc.h
│   │   ├── ncmsz.h
│   │   ├── ncnbios.h
│   │   ├── ncnetcfg.h
│   │   ├── ncnetcon.h
│   │   ├── ncoc.h
│   │   ├── ncperms.h
│   │   ├── ncpnp.h
│   │   ├── ncras.h
│   │   ├── ncreg.h
│   │   ├── ncsetup.h
│   │   ├── ncshell.h
│   │   ├── ncstl.h
│   │   ├── ncstlstr.h
│   │   ├── ncstring.h
│   │   ├── ncsvc.h
│   │   ├── nctraceui.h
│   │   ├── ncui.h
│   │   ├── ncutil.h
│   │   ├── ncvalid.h
│   │   ├── netcfg.ini
│   │   ├── netsetup.h
│   │   ├── notifval.h
│   │   ├── nsexports.h
│   │   ├── pch.h
│   │   ├── pidlutil.h
│   │   ├── regkyexp.h
│   │   ├── regkysec.h
│   │   ├── stlalgor.h
│   │   ├── stldeque.h
│   │   ├── stlexcep.h
│   │   ├── stlfunc.h
│   │   ├── stliter.h
│   │   ├── stllist.h
│   │   ├── stlmap.h
│   │   ├── stlmem.h
│   │   ├── stlnew.h
│   │   ├── stlqueue.h
│   │   ├── stlset.h
│   │   ├── stlutil.h
│   │   ├── stlvec.h
│   │   ├── stlxmem.h
│   │   ├── stlxstdd.h
│   │   ├── stlxtree.h
│   │   ├── stlxutil.h
│   │   ├── trace.h
│   │   ├── tracetag.h
│   │   ├── trnrgsec.h
│   │   └── wizentry.h
│   ├── netcfg/
│   │   ├── alanecfg/
│   │   │   ├── alanecfg.rc
│   │   │   ├── alanehlp.h
│   │   │   ├── alaneobj.cpp
│   │   │   ├── alaneobj.h
│   │   │   ├── alaneobj.rgs
│   │   │   ├── alanepsh.cpp
│   │   │   ├── alanepsh.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── atlkcfg/
│   │   │   ├── atlkcfg.rc
│   │   │   ├── atlkdlg.cpp
│   │   │   ├── atlkhlp.h
│   │   │   ├── atlkobj.cpp
│   │   │   ├── atlkobj.h
│   │   │   ├── atlkobj.rgs
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── atmcfg/
│   │   │   ├── advdlg.cpp
│   │   │   ├── arpsdlg.cpp
│   │   │   ├── arpsdlg.h
│   │   │   ├── arpsfunc.cpp
│   │   │   ├── arpsobj.cpp
│   │   │   ├── arpsobj.h
│   │   │   ├── arpsobj.rgs
│   │   │   ├── atmcfg.rc
│   │   │   ├── atmhelp.h
│   │   │   ├── atmutil.cpp
│   │   │   ├── atmutil.h
│   │   │   ├── aunidlg.cpp
│   │   │   ├── aunidlg.h
│   │   │   ├── aunifunc.cpp
│   │   │   ├── auniobj.cpp
│   │   │   ├── auniobj.h
│   │   │   ├── auniobj.rgs
│   │   │   ├── makefile
│   │   │   ├── pvcdata.cpp
│   │   │   ├── pvcdata.h
│   │   │   ├── pvcdlg.cpp
│   │   │   ├── qosdlg.cpp
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── brdgcfg/
│   │   │   ├── brdgobj.cpp
│   │   │   ├── brdgobj.h
│   │   │   ├── brdgobj.rgs
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── dhcpscfg/
│   │   │   ├── dhcpscfg.rc
│   │   │   ├── dhcpsdef.h
│   │   │   ├── dhcpsobj.cpp
│   │   │   ├── dhcpsobj.h
│   │   │   ├── dhcpsobj.rgs
│   │   │   ├── infnotes.txt
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── dllmain.cpp
│   │   │   ├── exports.cpp
│   │   │   ├── implinc.cpp
│   │   │   ├── irdaclass.ico
│   │   │   ├── makefile
│   │   │   ├── netcfgx.def
│   │   │   ├── netcfgx.rc
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── engine/
│   │   │   ├── adapter.cpp
│   │   │   ├── adapter.h
│   │   │   ├── bindings.cpp
│   │   │   ├── bindings.h
│   │   │   ├── classinst.cpp
│   │   │   ├── classinst.h
│   │   │   ├── comp.cpp
│   │   │   ├── comp.h
│   │   │   ├── compdefs.h
│   │   │   ├── complist.cpp
│   │   │   ├── complist.h
│   │   │   ├── comprefs.cpp
│   │   │   ├── comprefs.h
│   │   │   ├── diag.cpp
│   │   │   ├── dihook.cpp
│   │   │   ├── dihook.h
│   │   │   ├── ecomp.cpp
│   │   │   ├── ecomp.h
│   │   │   ├── file.cpp
│   │   │   ├── file.h
│   │   │   ├── filtdev.cpp
│   │   │   ├── filtdev.h
│   │   │   ├── filtdevs.cpp
│   │   │   ├── filtdevs.h
│   │   │   ├── friendly.cpp
│   │   │   ├── guisetup.cpp
│   │   │   ├── guisetup.h
│   │   │   ├── iatl.h
│   │   │   ├── ibind.cpp
│   │   │   ├── ibind.h
│   │   │   ├── iclass.cpp
│   │   │   ├── iclass.h
│   │   │   ├── icomp.cpp
│   │   │   ├── icomp.h
│   │   │   ├── ienum.cpp
│   │   │   ├── ienum.h
│   │   │   ├── inetcfg.cpp
│   │   │   ├── inetcfg.h
│   │   │   ├── install.cpp
│   │   │   ├── install.h
│   │   │   ├── isdnhook.h
│   │   │   ├── lanamap.cpp
│   │   │   ├── lanamap.h
│   │   │   ├── lockdown.cpp
│   │   │   ├── lockdown.h
│   │   │   ├── makefile
│   │   │   ├── modify.cpp
│   │   │   ├── ncprsht.cpp
│   │   │   ├── ncprsht.h
│   │   │   ├── ncwins.cpp
│   │   │   ├── ncwins.h
│   │   │   ├── netcfg.cpp
│   │   │   ├── netcfg.h
│   │   │   ├── netcfg.rgs
│   │   │   ├── notify.cpp
│   │   │   ├── notify.h
│   │   │   ├── obotoken.cpp
│   │   │   ├── obotoken.h
│   │   │   ├── pch.h
│   │   │   ├── persist.cpp
│   │   │   ├── persist.h
│   │   │   ├── pnpbind.cpp
│   │   │   ├── pnpbind.h
│   │   │   ├── provider.cpp
│   │   │   ├── provider.h
│   │   │   ├── pszarray.cpp
│   │   │   ├── pszarray.h
│   │   │   ├── regbind.cpp
│   │   │   ├── remove.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stable.cpp
│   │   │   ├── stable.h
│   │   │   ├── upgrade.cpp
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── wrlock.cpp
│   │   │   ├── wrlock.h
│   │   │   ├── wscfg.cpp
│   │   │   └── wscfg.h
│   │   ├── inc/
│   │   │   ├── atmcommon.h
│   │   │   ├── ipctrl.h
│   │   │   ├── ncres.h
│   │   │   ├── ncxbase.h
│   │   │   ├── ncxclsid.h
│   │   │   ├── netcomm.h
│   │   │   ├── netpages.h
│   │   │   ├── pch.h
│   │   │   └── rasexp.h
│   │   ├── inf/
│   │   │   ├── ent/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── per/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── sld/
│   │   │   │   ├── netaarps_inf_{cb31957e-4e73-48f8-ab4f-89f96b49af84}.sld
│   │   │   │   ├── netauni_inf_{b1783b9d-dfdb-4657-b8eb-696291c737f3}.sld
│   │   │   │   ├── netdhcpr_inf_{752bc0f8-4224-4fb4-a370-1c4f3cc058cc}.sld
│   │   │   │   ├── netdhcps_inf_{e239a24b-73d1-45b7-803d-7c2f18fa2068}.sld
│   │   │   │   ├── netgpc_inf_{fff2e30a-4713-4e38-98f5-60ebe5fa2249}.sld
│   │   │   │   ├── netirda_inf_{498b83c9-939e-4e91-8cbf-da82e84be6d8}.sld
│   │   │   │   ├── netlanep_inf_{e8e396ed-acf9-4fa7-8455-bf711d9d6ad0}.sld
│   │   │   │   ├── netmscli_inf_{afd02f3b-f8da-4421-b5a4-f7cd888cf5aa}.sld
│   │   │   │   ├── netnb_inf_{cdf9ce98-ae64-4325-92bf-6fbc06d5bc0b}.sld
│   │   │   │   ├── netnbf_inf_{e47a0feb-90e5-44f4-a855-b4741e792a07}.sld
│   │   │   │   ├── netnwcli_inf_{384c9bf8-40c0-4edf-93e1-cedf8cd0169b}.sld
│   │   │   │   ├── netpschd_inf_{91e2599f-6daf-480e-bb61-bc1d26f10a4d}.sld
│   │   │   │   ├── netrasa_inf_{bef9d3fc-7f1f-49fe-88dc-0105bb0b9948}.sld
│   │   │   │   ├── netrass_inf_{6b1c5cef-cf09-4221-b8eb-ed83ae1e9ee2}.sld
│   │   │   │   ├── netrast_inf_{bf4a3961-fd05-48b4-9012-5edd0c1d859a}.sld
│   │   │   │   ├── netrsvp_inf_{d5290fd7-378b-4db7-bd1a-29235d79e45e}.sld
│   │   │   │   ├── netrwan_inf_{2b9af37d-4bd8-4928-8d30-48bfdc8660ad}.sld
│   │   │   │   ├── netsap_inf_{21d0d674-bc8a-4f3d-9baa-7635f4a1adcc}.sld
│   │   │   │   ├── netserv_inf_{b30e1eb8-af04-4d13-9660-8927cdeb0745}.sld
│   │   │   │   ├── netsfn_inf_{91f11a43-5259-458e-844a-e18a647ead7f}.sld
│   │   │   │   ├── nettcpip_inf_{14d83bff-5169-423a-a9d3-ff8ba8a4469e}.sld
│   │   │   │   ├── netwlbs_inf_{e96e3d6f-83d7-4104-8db3-35dc9fc97f47}.sld
│   │   │   │   ├── netwlbsm_inf_{42a62121-e51b-4863-8e66-ab3358b6389e}.sld
│   │   │   │   ├── netwlnk_inf_{bf7df840-4fe8-4568-a659-988eb56f0458}.sld
│   │   │   │   ├── netwzc_inf_{59705601-27fa-47cf-b713-d26b829389c4}.sld
│   │   │   │   └── sld.inc
│   │   │   ├── srv/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── usa/
│   │   │   │   ├── netaarps.txt
│   │   │   │   ├── netacs.txt
│   │   │   │   ├── netatlk.txt
│   │   │   │   ├── netauni.txt
│   │   │   │   ├── netcis.txt
│   │   │   │   ├── netcm.txt
│   │   │   │   ├── netdhcpr.txt
│   │   │   │   ├── netdhcps.txt
│   │   │   │   ├── netdhoc.txt
│   │   │   │   ├── netdlc.txt
│   │   │   │   ├── netdns.txt
│   │   │   │   ├── netgpc.txt
│   │   │   │   ├── netias.txt
│   │   │   │   ├── netiprip.txt
│   │   │   │   ├── netirda.txt
│   │   │   │   ├── netlanem.txt
│   │   │   │   ├── netlanep.txt
│   │   │   │   ├── netlpd.txt
│   │   │   │   ├── netmacpr.txt
│   │   │   │   ├── netmacsv.txt
│   │   │   │   ├── netmscli.txt
│   │   │   │   ├── netnb.txt
│   │   │   │   ├── netnbf.txt
│   │   │   │   ├── netnwcli.txt
│   │   │   │   ├── netnwlnk.txt
│   │   │   │   ├── netoc.txt
│   │   │   │   ├── netpsa.txt
│   │   │   │   ├── netpschd.txt
│   │   │   │   ├── netrasa.txt
│   │   │   │   ├── netrass.txt
│   │   │   │   ├── netrast.txt
│   │   │   │   ├── netrsvp.txt
│   │   │   │   ├── netrwan.txt
│   │   │   │   ├── netsap.txt
│   │   │   │   ├── netserv.txt
│   │   │   │   ├── netsfn.txt
│   │   │   │   ├── netsfnt.txt
│   │   │   │   ├── netsnmp.txt
│   │   │   │   ├── nettcpip.txt
│   │   │   │   ├── nettp4.txt
│   │   │   │   ├── nettpcu.txt
│   │   │   │   ├── nettpsmp.txt
│   │   │   │   ├── netupg.txt
│   │   │   │   ├── netupgrd.txt
│   │   │   │   ├── netupnp.txt
│   │   │   │   ├── netupnph.txt
│   │   │   │   ├── netwins.txt
│   │   │   │   ├── netwlbs.txt
│   │   │   │   ├── netwlbsm.txt
│   │   │   │   ├── netwzc.txt
│   │   │   │   └── syssetup.txt
│   │   │   ├── wks/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── netaarps.inx
│   │   │   ├── netacs.inx
│   │   │   ├── netatlk.inx
│   │   │   ├── netauni.inx
│   │   │   ├── netcis.inx
│   │   │   ├── netcma.inx
│   │   │   ├── netcmx.inx
│   │   │   ├── netdhcpr.inx
│   │   │   ├── netdhcps.inx
│   │   │   ├── netdhoc.inx
│   │   │   ├── netdlc.inx
│   │   │   ├── netdns.inx
│   │   │   ├── netgpc.inx
│   │   │   ├── netias.inx
│   │   │   ├── netiprip.inx
│   │   │   ├── netirda.inx
│   │   │   ├── netlanem.inx
│   │   │   ├── netlanep.inx
│   │   │   ├── netlpd.inx
│   │   │   ├── netmacpr.inx
│   │   │   ├── netmacsv.inx
│   │   │   ├── netmscli.inx
│   │   │   ├── netnb.inx
│   │   │   ├── netnbf.inx
│   │   │   ├── netnwcli.inx
│   │   │   ├── netnwlnk.inx
│   │   │   ├── netoc.inx
│   │   │   ├── netpsa.inx
│   │   │   ├── netpschd.inx
│   │   │   ├── netrasa.inx
│   │   │   ├── netrass.inx
│   │   │   ├── netrast.inx
│   │   │   ├── netrsvp.inx
│   │   │   ├── netrwan.inx
│   │   │   ├── netsap.inx
│   │   │   ├── netserv.inx
│   │   │   ├── netsfn.inx
│   │   │   ├── netsfnt.inx
│   │   │   ├── netsnmp.inx
│   │   │   ├── nettcpip.inx
│   │   │   ├── nettp4.inx
│   │   │   ├── nettpcu.inx
│   │   │   ├── nettpsmp.inx
│   │   │   ├── netupg.inx
│   │   │   ├── netupnp.inx
│   │   │   ├── netupnph.inx
│   │   │   ├── netwins.inx
│   │   │   ├── netwlbs.inx
│   │   │   ├── netwlbsm.inx
│   │   │   ├── netwzc.inx
│   │   │   └── sources.inc
│   │   ├── isdncfg/
│   │   │   ├── isdncfg.h
│   │   │   ├── isdncfg.rc
│   │   │   ├── isdnhook.cpp
│   │   │   ├── isdnpage.cpp
│   │   │   ├── isdnpage.h
│   │   │   ├── isdnreg.cpp
│   │   │   ├── isdnshts.cpp
│   │   │   ├── isdnshts.h
│   │   │   ├── isdnwiz.cpp
│   │   │   ├── isdnwiz.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── msclicfg/
│   │   │   ├── browsdlg.cpp
│   │   │   ├── makefile
│   │   │   ├── makeidl.cmd
│   │   │   ├── mscapply.cpp
│   │   │   ├── msclicfg.rc
│   │   │   ├── msclidlg.cpp
│   │   │   ├── msclidlg.h
│   │   │   ├── msclihlp.h
│   │   │   ├── mscliobj.cpp
│   │   │   ├── mscliobj.h
│   │   │   ├── mscliobj.rgs
│   │   │   ├── resource.h
│   │   │   ├── rpcdlg.cpp
│   │   │   └── sources
│   │   ├── nbfcfg/
│   │   │   ├── makefile
│   │   │   ├── nbfobj.cpp
│   │   │   ├── nbfobj.h
│   │   │   ├── nbfobj.rgs
│   │   │   ├── netnbf.rc
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── netcomm/
│   │   │   ├── advanced.cpp
│   │   │   ├── advanced.h
│   │   │   ├── advpage.cpp
│   │   │   ├── advpage.h
│   │   │   ├── advstrs.cpp
│   │   │   ├── advstrs.h
│   │   │   ├── global.h
│   │   │   ├── hwres.cpp
│   │   │   ├── hwres.h
│   │   │   ├── listbox.h
│   │   │   ├── makefile
│   │   │   ├── netcomm.rc
│   │   │   ├── netobj.cpp
│   │   │   ├── pagehelp.h
│   │   │   ├── param.cpp
│   │   │   ├── param.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── value.cpp
│   │   │   └── value.h
│   │   ├── nwclicfg/
│   │   │   ├── infnotes.txt
│   │   │   ├── makefile
│   │   │   ├── nwclicfg.rc
│   │   │   ├── nwclidef.h
│   │   │   ├── nwcliinf.cpp
│   │   │   ├── nwcliobj.cpp
│   │   │   ├── nwcliobj.h
│   │   │   ├── nwcliobj.rgs
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── nwlnkcfg/
│   │   │   ├── makefile
│   │   │   ├── nwlnkcfg.rc
│   │   │   ├── nwlnkdlg.cpp
│   │   │   ├── nwlnkhlp.h
│   │   │   ├── nwlnkipx.cpp
│   │   │   ├── nwlnkipx.h
│   │   │   ├── nwlnkipx.rgs
│   │   │   ├── nwlnknb.cpp
│   │   │   ├── nwlnknb.h
│   │   │   ├── nwlnknb.rgs
│   │   │   ├── nwlnkutl.cpp
│   │   │   ├── nwlnkutl.h
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── rascfg/
│   │   │   ├── bindcfg.cpp
│   │   │   ├── binding.txt
│   │   │   ├── bindobj.cpp
│   │   │   ├── bindobj.h
│   │   │   ├── l2tp.cpp
│   │   │   ├── l2tp.rgs
│   │   │   ├── makefile
│   │   │   ├── modemdi.cpp
│   │   │   ├── modemdi.h
│   │   │   ├── ncutil.cpp
│   │   │   ├── ncutil.h
│   │   │   ├── ndiswan.cpp
│   │   │   ├── ndiswan.h
│   │   │   ├── ndiswan.rgs
│   │   │   ├── pppoe.cpp
│   │   │   ├── pppoe.rgs
│   │   │   ├── pptp.cpp
│   │   │   ├── pptp.rgs
│   │   │   ├── rasaf.cpp
│   │   │   ├── rasaf.h
│   │   │   ├── rascli.cpp
│   │   │   ├── rascli.rgs
│   │   │   ├── rasdata.cpp
│   │   │   ├── rasdata.h
│   │   │   ├── rasobj.h
│   │   │   ├── rasrtr.rgs
│   │   │   ├── rassrv.cpp
│   │   │   ├── rassrv.rgs
│   │   │   ├── resource.h
│   │   │   ├── router.cpp
│   │   │   ├── router.h
│   │   │   ├── sources
│   │   │   ├── steelhead.cpp
│   │   │   └── steelhead.rgs
│   │   ├── sapcfg/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sapcfg.rc
│   │   │   ├── sapobj.cpp
│   │   │   ├── sapobj.h
│   │   │   ├── sapobj.rgs
│   │   │   └── sources
│   │   ├── sfncfg/
│   │   │   ├── implinc.cpp
│   │   │   ├── infnotes.txt
│   │   │   ├── makefile
│   │   │   ├── ncpcfg.h
│   │   │   ├── resource.h
│   │   │   ├── sfncfg.cpp
│   │   │   ├── sfncfg.def
│   │   │   ├── sfncfg.dlg
│   │   │   ├── sfncfg.rc
│   │   │   ├── sfncfgx.def
│   │   │   ├── sfndef.h
│   │   │   ├── sfninf.cpp
│   │   │   ├── sfnobj.cpp
│   │   │   ├── sfnobj.h
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── srvrcfg/
│   │   │   ├── confgdlg.cpp
│   │   │   ├── makefile
│   │   │   ├── makeidl.cmd
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── srvrcfg.rc
│   │   │   ├── srvrdlg.cpp
│   │   │   ├── srvrdlg.h
│   │   │   ├── srvrhlp.h
│   │   │   ├── srvrobj.cpp
│   │   │   ├── srvrobj.h
│   │   │   └── srvrobj.rgs
│   │   ├── tcpipcfg/
│   │   │   ├── dlgaddr.cpp
│   │   │   ├── dlgaddr.h
│   │   │   ├── dlgaddrm.cpp
│   │   │   ├── dlgaddrm.h
│   │   │   ├── dlgatm.cpp
│   │   │   ├── dlgatm.h
│   │   │   ├── dlgbkup.cpp
│   │   │   ├── dlgbkup.h
│   │   │   ├── dlgdns.cpp
│   │   │   ├── dlgdns.h
│   │   │   ├── dlgfilt.cpp
│   │   │   ├── dlgipsec.cpp
│   │   │   ├── dlgopt.cpp
│   │   │   ├── dlgopt.h
│   │   │   ├── dlgras.cpp
│   │   │   ├── dlgras.h
│   │   │   ├── dlgwins.cpp
│   │   │   ├── dlgwins.h
│   │   │   ├── ipctrl.cpp
│   │   │   ├── ipsysprp.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── tcpaf.cpp
│   │   │   ├── tcpconst.h
│   │   │   ├── tcpdhcp.cpp
│   │   │   ├── tcperror.cpp
│   │   │   ├── tcperror.h
│   │   │   ├── tcpfunc.cpp
│   │   │   ├── tcphelp.h
│   │   │   ├── tcpip.cpp
│   │   │   ├── tcpip.h
│   │   │   ├── tcpip.rc
│   │   │   ├── tcpipobj.cpp
│   │   │   ├── tcpipobj.h
│   │   │   ├── tcpipobj.rgs
│   │   │   ├── tcpmacro.h
│   │   │   ├── tcprsvp.cpp
│   │   │   ├── tcprsvp.h
│   │   │   ├── tcputil.cpp
│   │   │   └── tcputil.h
│   │   ├── wlbscfg/
│   │   │   ├── clusterdlg.cpp
│   │   │   ├── clusterdlg.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── help.h
│   │   │   ├── host.cpp
│   │   │   ├── host.h
│   │   │   ├── license.c
│   │   │   ├── license.h
│   │   │   ├── log_msgs.mc
│   │   │   ├── makefile
│   │   │   ├── netcfgcluster.h
│   │   │   ├── netcfgconfig.cpp
│   │   │   ├── ports.cpp
│   │   │   ├── ports.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── tracelog.cpp
│   │   │   ├── tracelog.h
│   │   │   ├── tracewpp.ini
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── wlbs.cpp
│   │   │   ├── wlbs.def
│   │   │   ├── wlbs.h
│   │   │   ├── wlbs.rc
│   │   │   ├── wlbs.rgs
│   │   │   └── wlbscfg.h
│   │   └── dirs
│   ├── netman/
│   │   ├── conman/
│   │   │   ├── cmsabcon.cpp
│   │   │   ├── cmsabcon.h
│   │   │   ├── cmsaclbk.cpp
│   │   │   ├── cmsaclbk.h
│   │   │   ├── cmutil.cpp
│   │   │   ├── conman.cpp
│   │   │   ├── conman.h
│   │   │   ├── conman.rgs
│   │   │   ├── conman2.cpp
│   │   │   ├── conman2.h
│   │   │   ├── conman2.rgs
│   │   │   ├── conmani.cpp
│   │   │   ├── conmani.h
│   │   │   ├── conmani.rgs
│   │   │   ├── conmanl.cpp
│   │   │   ├── conmanl.h
│   │   │   ├── conmanl.rgs
│   │   │   ├── conmansa.cpp
│   │   │   ├── conmansa.h
│   │   │   ├── conmansa.rgs
│   │   │   ├── conmanw.cpp
│   │   │   ├── conmanw.h
│   │   │   ├── conmanw.rgs
│   │   │   ├── deadcode1.cpp
│   │   │   ├── deadcode2.cpp
│   │   │   ├── enum.cpp
│   │   │   ├── enum.h
│   │   │   ├── enum.rgs
│   │   │   ├── enumi.cpp
│   │   │   ├── enumi.h
│   │   │   ├── enumi.rgs
│   │   │   ├── enuml.cpp
│   │   │   ├── enuml.h
│   │   │   ├── enuml.rgs
│   │   │   ├── enumsa.cpp
│   │   │   ├── enumsa.h
│   │   │   ├── enumsa.rgs
│   │   │   ├── enumw.cpp
│   │   │   ├── enumw.h
│   │   │   ├── enumw.rgs
│   │   │   ├── event.cpp
│   │   │   ├── eventq.cpp
│   │   │   ├── gpnla.cpp
│   │   │   ├── makefile
│   │   │   ├── netgpnla.rgs
│   │   │   ├── nmdiagp.cpp
│   │   │   ├── nmhnet.cpp
│   │   │   ├── nmhnet.rgs
│   │   │   ├── nmpolicy.cpp
│   │   │   └── sources
│   │   ├── conobs/
│   │   │   ├── cobase.cpp
│   │   │   ├── dialup.cpp
│   │   │   ├── dialup.rgs
│   │   │   ├── inbound.cpp
│   │   │   ├── inbound.rgs
│   │   │   ├── lan.cpp
│   │   │   ├── lan.rgs
│   │   │   ├── makefile
│   │   │   ├── rasconob.cpp
│   │   │   ├── saconob.cpp
│   │   │   ├── saconob.rgs
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── dialer.bmp
│   │   │   ├── dllmain.cpp
│   │   │   ├── implinc.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── netman.def
│   │   │   ├── netman.rc
│   │   │   ├── netman.rgs
│   │   │   ├── nminit.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── svcmain.cpp
│   │   │   ├── version.h
│   │   │   ├── wsdpsvc.cpp
│   │   │   └── wsdpsvc.h
│   │   ├── eapol/
│   │   │   ├── inf/
│   │   │   │   ├── eapol.inx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── parser/
│   │   │   │   ├── eapol.c
│   │   │   │   ├── eapol.h
│   │   │   │   ├── eapol.rc
│   │   │   │   ├── eapolint.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── nmeapol.def
│   │   │   │   └── sources
│   │   │   ├── service/
│   │   │   │   ├── eapol.h
│   │   │   │   ├── eapolutil.c
│   │   │   │   ├── eapolutil.h
│   │   │   │   ├── eldefs.h
│   │   │   │   ├── eldeviceio.c
│   │   │   │   ├── eldeviceio.h
│   │   │   │   ├── eleap.c
│   │   │   │   ├── eleap.h
│   │   │   │   ├── elglobals.h
│   │   │   │   ├── ellogon.c
│   │   │   │   ├── elport.c
│   │   │   │   ├── elport.h
│   │   │   │   ├── elprotocol.c
│   │   │   │   ├── elprotocol.h
│   │   │   │   ├── elsync.c
│   │   │   │   ├── elsync.h
│   │   │   │   ├── eluser.c
│   │   │   │   ├── eluser.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── pcheapol.h
│   │   │   │   ├── sources
│   │   │   │   ├── sources.library
│   │   │   │   ├── sources.program
│   │   │   │   └── svcmain.c
│   │   │   └── dirs
│   │   ├── inc/
│   │   │   ├── cmevent.h
│   │   │   ├── cmutil.h
│   │   │   ├── cobase.h
│   │   │   ├── dialup.h
│   │   │   ├── eapolfunc.h
│   │   │   ├── eventq.h
│   │   │   ├── gpnla.h
│   │   │   ├── inbound.h
│   │   │   ├── lan.h
│   │   │   ├── ncqueue.h
│   │   │   ├── nmbase.h
│   │   │   ├── nmclsid.h
│   │   │   ├── nmhnet.h
│   │   │   ├── nminit.h
│   │   │   ├── nmpolicy.h
│   │   │   ├── nmres.h
│   │   │   ├── pch.h
│   │   │   ├── rasconob.h
│   │   │   └── saconob.h
│   │   ├── ncqueue/
│   │   │   ├── makefile
│   │   │   ├── ncqueue.cpp
│   │   │   ├── ncqueue.rgs
│   │   │   └── sources
│   │   ├── test/
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tnetman.rc
│   │   │   └── version.h
│   │   └── dirs
│   ├── netoc/
│   │   ├── cmak.ico
│   │   ├── dllmain.cpp
│   │   ├── implinc.cpp
│   │   ├── makefile
│   │   ├── ncacs.cpp
│   │   ├── ncacs.h
│   │   ├── ncbeac.cpp
│   │   ├── ncbeac.h
│   │   ├── nccm.cpp
│   │   ├── nccm.h
│   │   ├── nccmak.cpp
│   │   ├── nccpa.cpp
│   │   ├── nccps.cpp
│   │   ├── ncdhcps.cpp
│   │   ├── ncdhcps.h
│   │   ├── ncias.cpp
│   │   ├── ncias.h
│   │   ├── ncsfm.cpp
│   │   ├── ncsfm.h
│   │   ├── netoc.cpp
│   │   ├── netoc.def
│   │   ├── netoc.h
│   │   ├── netoc.rc
│   │   ├── netocp.h
│   │   ├── netocx.cpp
│   │   ├── netocx.h
│   │   ├── pba4.ico
│   │   ├── pch.h
│   │   ├── resource.h
│   │   ├── sfmsec.cpp
│   │   ├── sfmsec.h
│   │   ├── snmpocx.cpp
│   │   ├── snmpocx.h
│   │   ├── sources
│   │   ├── svcstart.cpp
│   │   ├── svcstart.h
│   │   └── version.h
│   ├── samples/
│   │   ├── answerfiles/
│   │   │   ├── baseaf.txt
│   │   │   ├── csnw.txt
│   │   │   ├── minaf.txt
│   │   │   ├── snmpaf.txt
│   │   │   └── tcpip.txt
│   │   ├── bindview/
│   │   │   ├── binding.cpp
│   │   │   ├── bindview.cpp
│   │   │   ├── bindview.h
│   │   │   ├── bindview.htm
│   │   │   ├── bindview.ico
│   │   │   ├── bindview.rc
│   │   │   ├── component.cpp
│   │   │   ├── makefile
│   │   │   ├── netcfgapi.cpp
│   │   │   ├── netcfgapi.h
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── filter/
│   │   │   ├── dllmain.cpp
│   │   │   ├── implinc.cpp
│   │   │   ├── makefile
│   │   │   ├── notifyob.htm
│   │   │   ├── passthri.idl
│   │   │   ├── passthrn.idl
│   │   │   ├── passthru.cpp
│   │   │   ├── passthru.def
│   │   │   ├── passthru.h
│   │   │   ├── passthru.rc
│   │   │   ├── passthru.rgs
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── setupdi.cpp
│   │   │   └── sources
│   │   ├── muxim/
│   │   │   ├── adapter.cpp
│   │   │   ├── adapter.h
│   │   │   ├── common.cpp
│   │   │   ├── common.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── implinc.cpp
│   │   │   ├── list.h
│   │   │   ├── makefile
│   │   │   ├── mux.def
│   │   │   ├── notify.cpp
│   │   │   ├── notify.h
│   │   │   ├── notify.htm
│   │   │   ├── notify.rc
│   │   │   ├── notify.rgs
│   │   │   ├── notifyn.idl
│   │   │   ├── public.h
│   │   │   ├── resource.h
│   │   │   ├── setupdi.cpp
│   │   │   ├── sources
│   │   │   ├── virtual.cpp
│   │   │   └── virtual.h
│   │   ├── netcfg/
│   │   │   ├── idls.idl
│   │   │   ├── implinc.cpp
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── netcfg.htm
│   │   │   ├── pch.h
│   │   │   ├── snetcfg.cpp
│   │   │   ├── snetcfg.h
│   │   │   ├── snetcfg.rc
│   │   │   └── sources
│   │   ├── oemupg/
│   │   │   ├── makefile
│   │   │   ├── netmap.inf
│   │   │   ├── oemupg.cpp
│   │   │   ├── oemupg.def
│   │   │   ├── oemupg.rc
│   │   │   ├── oemupgex.htm
│   │   │   ├── pch.h
│   │   │   └── sources
│   │   └── dirs
│   ├── shell/
│   │   ├── advcfg/
│   │   │   ├── acbind.cpp
│   │   │   ├── acbind.h
│   │   │   ├── achelp.h
│   │   │   ├── aclist.cpp
│   │   │   ├── acsheet.cpp
│   │   │   ├── acsheet.h
│   │   │   ├── actree.cpp
│   │   │   ├── advcfg.rc
│   │   │   ├── makefile
│   │   │   ├── order.cpp
│   │   │   ├── order.h
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── commconn/
│   │   │   ├── commconn.cpp
│   │   │   ├── commconn.h
│   │   │   ├── commconn.rc
│   │   │   ├── commconn.rgs
│   │   │   ├── commconp.cpp
│   │   │   ├── commconp.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── openfold.cpp
│   │   │   ├── sources
│   │   │   └── windutil.cpp
│   │   ├── cpl/
│   │   │   ├── cpl.cpp
│   │   │   ├── cplres.h
│   │   │   ├── makefile
│   │   │   ├── ncpa.def
│   │   │   ├── ncpa.rc
│   │   │   ├── openfold.cpp
│   │   │   ├── openfold.h
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── dll/
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── icons.cmd
│   │   │   ├── implinc.cpp
│   │   │   ├── makefile
│   │   │   ├── netshell.def
│   │   │   ├── netshell.manifest
│   │   │   ├── netshell.rc
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── dun/
│   │   │   ├── dunimport.cpp
│   │   │   ├── dunimport.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── folder/
│   │   │   ├── ac_ctrayui.cpp
│   │   │   ├── ac_ctrayui.h
│   │   │   ├── ac_sink.cpp
│   │   │   ├── ac_sink.h
│   │   │   ├── cfpidl.cpp
│   │   │   ├── cfpidl_templates.cpp
│   │   │   ├── cfutils.cpp
│   │   │   ├── cfutils.h
│   │   │   ├── cmdtable.cpp
│   │   │   ├── cmdtable.h
│   │   │   ├── confold.cpp
│   │   │   ├── confold.h
│   │   │   ├── confold.htt
│   │   │   ├── confold.rc
│   │   │   ├── confold.rgs
│   │   │   ├── confoldcm.rgs
│   │   │   ├── confolde.rgs
│   │   │   ├── confoldei.rgs
│   │   │   ├── confoldqi.rgs
│   │   │   ├── connlist.cpp
│   │   │   ├── connlist.h
│   │   │   ├── conprops.cpp
│   │   │   ├── contray.h
│   │   │   ├── contray.rc
│   │   │   ├── contray.rgs
│   │   │   ├── contrays.cpp
│   │   │   ├── ctrayui.cpp
│   │   │   ├── ctrayui.h
│   │   │   ├── design.doc
│   │   │   ├── disconnect.cpp
│   │   │   ├── disconnect.h
│   │   │   ├── droptarget.cpp
│   │   │   ├── droptarget.h
│   │   │   ├── foldglob.cpp
│   │   │   ├── foldglob.h
│   │   │   ├── foldreg.cpp
│   │   │   ├── foldres.h
│   │   │   ├── icomtarg.cpp
│   │   │   ├── icomtargf.cpp
│   │   │   ├── iconhandler.cpp
│   │   │   ├── iconhandler.h
│   │   │   ├── icontextm.cpp
│   │   │   ├── ienumidl.cpp
│   │   │   ├── iextract.cpp
│   │   │   ├── iolewind.cpp
│   │   │   ├── ipersist.cpp
│   │   │   ├── ipersistf.cpp
│   │   │   ├── ipersistf2.cpp
│   │   │   ├── iqinfo.cpp
│   │   │   ├── ishellei.cpp
│   │   │   ├── ishellf.cpp
│   │   │   ├── ishellf2.cpp
│   │   │   ├── ishellv.cpp
│   │   │   ├── legacymenus.cpp
│   │   │   ├── legacymenus.h
│   │   │   ├── loadicon.h
│   │   │   ├── makefile
│   │   │   ├── notify.cpp
│   │   │   ├── notify.h
│   │   │   ├── oncommand.cpp
│   │   │   ├── oncommand.h
│   │   │   ├── oncommand_dbg.cpp
│   │   │   ├── oncommand_dbg.h
│   │   │   ├── pidlutil.cpp
│   │   │   ├── shortcut.cpp
│   │   │   ├── shutil.cpp
│   │   │   ├── shutil.h
│   │   │   ├── sources
│   │   │   ├── traymsgs.h
│   │   │   ├── trayres.h
│   │   │   ├── trytofix.cpp
│   │   │   ├── webview.cpp
│   │   │   └── webview.h
│   │   ├── ico/
│   │   │   ├── confolder/
│   │   │   │   ├── alloff.ico
│   │   │   │   ├── dialupdiscon.ico
│   │   │   │   ├── dialupfirewl.ico
│   │   │   │   ├── dialupfirewldis.ico
│   │   │   │   ├── disconnect.ico
│   │   │   │   ├── dun.ico
│   │   │   │   ├── foldwiz.ico
│   │   │   │   ├── ics_client.ico
│   │   │   │   ├── ics_host.ico
│   │   │   │   ├── lan.ico
│   │   │   │   ├── lan_disabled.ico
│   │   │   │   ├── lan_disconnect.ico
│   │   │   │   ├── lanconnectquestion.ico
│   │   │   │   ├── leftoff.ico
│   │   │   │   ├── lefton.ico
│   │   │   │   ├── litup.ico
│   │   │   │   ├── mynet.ico
│   │   │   │   ├── netbridg.ico
│   │   │   │   ├── netbridgdis.ico
│   │   │   │   ├── p3oecon.ico
│   │   │   │   ├── p3oecondis.ico
│   │   │   │   ├── p3oecondiscon.ico
│   │   │   │   ├── question.ico
│   │   │   │   ├── secure_right.ico
│   │   │   │   ├── vpn.ico
│   │   │   │   ├── vpn_disabled.ico
│   │   │   │   ├── vpnfirewl.ico
│   │   │   │   ├── vpnfirewldis.ico
│   │   │   │   └── x.ico
│   │   │   ├── mediatypes/
│   │   │   │   ├── clouds.ico
│   │   │   │   ├── connectionmanager.ico
│   │   │   │   ├── globe.ico
│   │   │   │   ├── parallel.ico
│   │   │   │   ├── phonemodem.ico
│   │   │   │   ├── pipes.ico
│   │   │   │   └── wireless.ico
│   │   │   ├── overlays/
│   │   │   │   ├── alloff.ico
│   │   │   │   ├── check.ico
│   │   │   │   ├── firewall.ico
│   │   │   │   ├── incoming.ico
│   │   │   │   ├── leftoff.ico
│   │   │   │   ├── lefton.ico
│   │   │   │   ├── litup.ico
│   │   │   │   ├── question.ico
│   │   │   │   ├── share.ico
│   │   │   │   └── x.ico
│   │   │   ├── statmon/
│   │   │   │   ├── 1.ico
│   │   │   │   ├── 2.ico
│   │   │   │   ├── 3.ico
│   │   │   │   ├── 4.ico
│   │   │   │   ├── 5.ico
│   │   │   │   ├── internet.ico
│   │   │   │   ├── mycomputer.ico
│   │   │   │   └── zero.ico
│   │   │   ├── tray/
│   │   │   │   ├── blank.ico
│   │   │   │   ├── disconnect.ico
│   │   │   │   ├── plugged.ico
│   │   │   │   ├── recv.ico
│   │   │   │   ├── xmit.ico
│   │   │   │   └── xmitrecv.ico
│   │   │   ├── connect.ico
│   │   │   ├── copy.ico
│   │   │   ├── cpperf.ico
│   │   │   ├── cptaskarrow.ico
│   │   │   ├── delete.ico
│   │   │   ├── delete2.ico
│   │   │   ├── disable.ico
│   │   │   ├── disconnect.ico
│   │   │   ├── down.ico
│   │   │   ├── enable.ico
│   │   │   ├── info.ico
│   │   │   ├── netsetupwiz.ico
│   │   │   ├── prefs.ico
│   │   │   ├── properties.ico
│   │   │   ├── ren.ico
│   │   │   ├── repair.ico
│   │   │   └── up.ico
│   │   ├── icons/
│   │   │   ├── 1aa16x16_16.ico
│   │   │   ├── 1aa32x32_16.ico
│   │   │   ├── 1ab16x16_16.ico
│   │   │   ├── 1ab32x32_16.ico
│   │   │   ├── 1ba16x16_16.ico
│   │   │   ├── 1ba32x32_16.ico
│   │   │   ├── 1bb16x16_16.ico
│   │   │   ├── 1bb32x32_16.ico
│   │   │   ├── 1bd32x32_16.ico
│   │   │   ├── 1be32x32_16.ico
│   │   │   ├── 1fd32x32_16.ico
│   │   │   ├── 1fe32x32_16.ico
│   │   │   ├── 1gg32x32_16.ico
│   │   │   ├── 1tt32x32_16.ico
│   │   │   ├── c16x16_16.ico
│   │   │   ├── ci32x32_16.ico
│   │   │   ├── cm16x16_16.ico
│   │   │   ├── cm32x32_16.ico
│   │   │   ├── co32x32_16.ico
│   │   │   ├── d16x16_16.ico
│   │   │   ├── defchk16.ico
│   │   │   ├── defchk32.ico
│   │   │   ├── di32x32_16.ico
│   │   │   ├── do32x32_16.ico
│   │   │   ├── l16x16_16.ico
│   │   │   ├── lb_m_m_16.ico
│   │   │   ├── lo32x32_16.ico
│   │   │   ├── p16x16_16.ico
│   │   │   ├── pi32x32_16.ico
│   │   │   ├── po32x32_16.ico
│   │   │   ├── sa32x32_16.ico
│   │   │   ├── si16x16_16.ico
│   │   │   ├── si32x32_16.ico
│   │   │   ├── x16x16_16.ico
│   │   │   └── xo32x32_16.ico
│   │   ├── idl/
│   │   │   ├── makefile
│   │   │   ├── netshell.idl
│   │   │   ├── shlobj.idl
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── advcfg.h
│   │   │   ├── cfpidl.h
│   │   │   ├── connutil.h
│   │   │   ├── conprops.h
│   │   │   ├── dialupui.h
│   │   │   ├── directui.h
│   │   │   ├── foldinc.h
│   │   │   ├── inbui.h
│   │   │   ├── intnetui.h
│   │   │   ├── nsbase.h
│   │   │   ├── nsclsid.h
│   │   │   ├── nsres.h
│   │   │   ├── openfold.h
│   │   │   ├── pch.h
│   │   │   ├── pppoeui.h
│   │   │   ├── rasui.h
│   │   │   ├── repair.h
│   │   │   ├── shortcut.h
│   │   │   ├── smcent.h
│   │   │   ├── smutil.h
│   │   │   ├── vpnui.h
│   │   │   └── windutil.h
│   │   ├── lanui/
│   │   │   ├── advpage.cpp
│   │   │   ├── advpage.h
│   │   │   ├── chklist.cpp
│   │   │   ├── chklist.h
│   │   │   ├── conutil.rgs
│   │   │   ├── devdatatip.cpp
│   │   │   ├── devdatatip.h
│   │   │   ├── eapolpage.cpp
│   │   │   ├── eapolpage.h
│   │   │   ├── eapolui.cpp
│   │   │   ├── eapolui.h
│   │   │   ├── lanhelp.h
│   │   │   ├── lanui.cpp
│   │   │   ├── lanui.h
│   │   │   ├── lanui.rc
│   │   │   ├── lanui.rgs
│   │   │   ├── lanuiobj.cpp
│   │   │   ├── lanuiobj.h
│   │   │   ├── lanwiz.cpp
│   │   │   ├── lanwiz.h
│   │   │   ├── lanwizfn.cpp
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── saui.cpp
│   │   │   ├── saui.h
│   │   │   ├── saui.rgs
│   │   │   ├── sauiobj.cpp
│   │   │   ├── sauiobj.h
│   │   │   ├── sources
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── wzcpage.cpp
│   │   │   ├── wzcpage.h
│   │   │   ├── wzcprops.cpp
│   │   │   ├── wzcprops.h
│   │   │   ├── wzcui.cpp
│   │   │   └── wzcui.h
│   │   ├── netsetup/
│   │   │   ├── afileint.cpp
│   │   │   ├── afileint.h
│   │   │   ├── afilexp.cpp
│   │   │   ├── afilexp.h
│   │   │   ├── compid.cpp
│   │   │   ├── compid.h
│   │   │   ├── edc.cpp
│   │   │   ├── edc.h
│   │   │   ├── errorlog.cpp
│   │   │   ├── errorlog.h
│   │   │   ├── hnethlp.cpp
│   │   │   ├── icsupgrd.cpp
│   │   │   ├── icsupgrd.h
│   │   │   ├── makefile
│   │   │   ├── ncfgval.h
│   │   │   ├── ncident.cpp
│   │   │   ├── ncident.h
│   │   │   ├── ncsysprp.cpp
│   │   │   ├── ncsysprp.h
│   │   │   ├── netoemdh.cpp
│   │   │   ├── netoemdh.h
│   │   │   ├── netsetup.cpp
│   │   │   ├── netsetup.rc
│   │   │   ├── nslog.cpp
│   │   │   ├── nslog.h
│   │   │   ├── nuoemupg.cpp
│   │   │   ├── oemupgrd.cpp
│   │   │   ├── oemupgrd.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── upgrade.cpp
│   │   │   ├── upgrade.h
│   │   │   ├── version.h
│   │   │   ├── wadvanced.cpp
│   │   │   ├── wconnect.cpp
│   │   │   ├── wexit.cpp
│   │   │   ├── wfinish.cpp
│   │   │   ├── wgenericpage.cpp
│   │   │   ├── wgenericpage.h
│   │   │   ├── wguard.cpp
│   │   │   ├── winstall.cpp
│   │   │   ├── winstall.h
│   │   │   ├── winternet.cpp
│   │   │   ├── wisp.cpp
│   │   │   ├── wizard.cpp
│   │   │   ├── wizard.h
│   │   │   ├── wjoin.cpp
│   │   │   ├── wmain.cpp
│   │   │   ├── wmainint.cpp
│   │   │   ├── wmi.cpp
│   │   │   ├── wmode.cpp
│   │   │   ├── wnetdev.cpp
│   │   │   ├── wsetup.cpp
│   │   │   └── wupgrade.cpp
│   │   ├── res/
│   │   │   ├── br_c_m_16.ico
│   │   │   ├── br_c_m_16_chk.ico
│   │   │   ├── br_d_m_16.ico
│   │   │   ├── br_d_m_16_chk.ico
│   │   │   ├── br_g_s_16.ico
│   │   │   ├── br_g_s_16_chk.ico
│   │   │   ├── br_h_m_16.ico
│   │   │   ├── br_h_m_16_chk.ico
│   │   │   ├── br_n_m_16.ico
│   │   │   ├── br_r_m_16.ico
│   │   │   ├── br_t_m_16.ico
│   │   │   ├── checks.bmp
│   │   │   ├── cm_c_m_16.ico
│   │   │   ├── cm_c_m_16_chk.ico
│   │   │   ├── cm_d_m_16.ico
│   │   │   ├── cm_d_m_16_chk.ico
│   │   │   ├── cm_g_m_16.ico
│   │   │   ├── cm_g_s_16.ico
│   │   │   ├── cm_g_s_16_chk.ico
│   │   │   ├── cm_h_m_16.ico
│   │   │   ├── cm_h_m_16_chk.ico
│   │   │   ├── cm_n_m_16.ico
│   │   │   ├── cm_r_m_16.ico
│   │   │   ├── cm_t_m_16.ico
│   │   │   ├── db_g_s_16.ico
│   │   │   ├── db_g_s_16_chk.ico
│   │   │   ├── di_c_m_16.ico
│   │   │   ├── di_n_m_16.ico
│   │   │   ├── di_r_m_16.ico
│   │   │   ├── di_t_m_16.ico
│   │   │   ├── do_c_m_16.ico
│   │   │   ├── do_c_m_16_chk.ico
│   │   │   ├── do_d_m_16.ico
│   │   │   ├── do_d_m_16_chk.ico
│   │   │   ├── do_g_m_16.ico
│   │   │   ├── do_h_m_16.ico
│   │   │   ├── do_h_m_16_chk.ico
│   │   │   ├── do_n_m_16.ico
│   │   │   ├── do_r_m_16.ico
│   │   │   ├── do_t_m_16.ico
│   │   │   ├── foldtb.bmp
│   │   │   ├── foldwiz.ico
│   │   │   ├── foldwiz_m_16.ico
│   │   │   ├── gb_c_s_16.ico
│   │   │   ├── gb_n_s_16.ico
│   │   │   ├── gb_r_s_16.ico
│   │   │   ├── gb_t_s_16.ico
│   │   │   ├── icshost.ico
│   │   │   ├── images.bmp
│   │   │   ├── lb_bc_m_16.ico
│   │   │   ├── lb_bd_m_16.ico
│   │   │   ├── lb_c_m_16.ico
│   │   │   ├── lb_d_m_16.ico
│   │   │   ├── lb_fc_m_16.ico
│   │   │   ├── lb_fd_m_16.ico
│   │   │   ├── lb_g_m_16.ico
│   │   │   ├── lb_g_s_16.ico
│   │   │   ├── lb_h_m_16.ico
│   │   │   ├── lb_m_m_16.ico
│   │   │   ├── lb_n_m_16.ico
│   │   │   ├── lb_r_m_16.ico
│   │   │   ├── lb_t_m_16.ico
│   │   │   ├── lmds_s_16.ico
│   │   │   ├── nb_c_m_16.ico
│   │   │   ├── nb_d_m_16.ico
│   │   │   ├── netfol.ico
│   │   │   ├── pb_g_s_16.ico
│   │   │   ├── pb_g_s_16_chk.ico
│   │   │   ├── personalfirewall.ico
│   │   │   ├── pi_c_m_16.ico
│   │   │   ├── pi_n_m_16.ico
│   │   │   ├── pi_r_m_16.ico
│   │   │   ├── pi_t_m_16.ico
│   │   │   ├── po_c_m_16.ico
│   │   │   ├── po_c_m_16_chk.ico
│   │   │   ├── po_d_m_16.ico
│   │   │   ├── po_d_m_16_chk.ico
│   │   │   ├── po_fc_m_16.ico
│   │   │   ├── po_fc_m_16_chk.ico
│   │   │   ├── po_fd_m_16.ico
│   │   │   ├── po_fd_m_16_chk.ico
│   │   │   ├── po_g_m_16.ico
│   │   │   ├── po_h_m_16.ico
│   │   │   ├── po_h_m_16_chk.ico
│   │   │   ├── po_n_m_16.ico
│   │   │   ├── po_r_m_16.ico
│   │   │   ├── po_t_m_16.ico
│   │   │   ├── rnk_m_16.ico
│   │   │   ├── searchin.avi
│   │   │   ├── si_m_16.ico
│   │   │   ├── si_s_16.ico
│   │   │   ├── sl_c_m_16.ico
│   │   │   ├── sl_d_m_16.ico
│   │   │   ├── sr_c_m_16.ico
│   │   │   ├── sr_d_m_16.ico
│   │   │   ├── tb_g_s_16.ico
│   │   │   ├── tb_g_s_16_chk.ico
│   │   │   ├── ti_c_m_16.ico
│   │   │   ├── ti_n_m_16.ico
│   │   │   ├── ti_r_m_16.ico
│   │   │   ├── ti_t_m_16.ico
│   │   │   ├── to_c_m_16.ico
│   │   │   ├── to_c_m_16_chk.ico
│   │   │   ├── to_d_m_16.ico
│   │   │   ├── to_d_m_16_chk.ico
│   │   │   ├── to_fc_m_16.ico
│   │   │   ├── to_fc_m_16_chk.ico
│   │   │   ├── to_fd_m_16.ico
│   │   │   ├── to_fd_m_16_chk.ico
│   │   │   ├── to_g_m_16.ico
│   │   │   ├── to_h_m_16.ico
│   │   │   ├── to_h_m_16_chk.ico
│   │   │   ├── to_n_m_16.ico
│   │   │   ├── to_r_m_16.ico
│   │   │   ├── to_t_m_16.ico
│   │   │   ├── win98_link.ico
│   │   │   ├── wiz256.bmp
│   │   │   ├── wizhdr.bmp
│   │   │   ├── wizintro.bmp
│   │   │   ├── wzcui.bmp
│   │   │   ├── xb_g_s_16.ico
│   │   │   └── xb_g_s_16_chk.ico
│   │   ├── statmon/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sipcfg.cpp
│   │   │   ├── smcent.cpp
│   │   │   ├── smeng.cpp
│   │   │   ├── smeng.h
│   │   │   ├── smgenpsp.cpp
│   │   │   ├── smhelp.h
│   │   │   ├── sminc.h
│   │   │   ├── smlan.cpp
│   │   │   ├── smpsh.h
│   │   │   ├── smras.cpp
│   │   │   ├── smraspsp.cpp
│   │   │   ├── smsa.cpp
│   │   │   ├── smtlpsp.cpp
│   │   │   ├── smutil.cpp
│   │   │   ├── sources
│   │   │   └── statmon.rc
│   │   ├── wanui/
│   │   │   ├── dialupui.cpp
│   │   │   ├── dialupui.rgs
│   │   │   ├── directui.cpp
│   │   │   ├── directui.rgs
│   │   │   ├── inbui.cpp
│   │   │   ├── inbui.rgs
│   │   │   ├── intnetui.cpp
│   │   │   ├── intnetui.rgs
│   │   │   ├── makefile
│   │   │   ├── pppoeui.cpp
│   │   │   ├── pppoeui.rgs
│   │   │   ├── rasui.cpp
│   │   │   ├── sources
│   │   │   ├── vpnui.cpp
│   │   │   └── vpnui.rgs
│   │   └── dirs
│   ├── tools/
│   │   ├── chkaf/
│   │   │   └── chkaf.pl
│   │   ├── dllquery/
│   │   │   ├── dllquery.cpp
│   │   │   ├── dllquery.rc
│   │   │   ├── makefile
│   │   │   ├── mod.cpp
│   │   │   ├── mod.h
│   │   │   ├── modlist.cpp
│   │   │   ├── modlist.h
│   │   │   ├── modset.cpp
│   │   │   ├── modset.h
│   │   │   ├── modtree.cpp
│   │   │   ├── modtree.h
│   │   │   ├── pch.h
│   │   │   ├── peimage.cpp
│   │   │   ├── peimage.h
│   │   │   ├── persist.cpp
│   │   │   ├── persist.h
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── enumdevs/
│   │   │   ├── enumdevs.c
│   │   │   ├── enumdevs.rc
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── icomerge/
│   │   │   ├── icomerge.cpp
│   │   │   ├── icomerge.h
│   │   │   ├── icomerge.rc
│   │   │   ├── implinc.cpp
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── lanacfg/
│   │   │   ├── lanacfg.cpp
│   │   │   ├── lanacfg.rc
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── ncbrowse/
│   │   │   ├── res/
│   │   │   │   ├── ico00001.ico
│   │   │   │   ├── ico00002.ico
│   │   │   │   ├── ico00003.ico
│   │   │   │   ├── ico00004.ico
│   │   │   │   ├── ico00005.ico
│   │   │   │   ├── ico00006.ico
│   │   │   │   ├── ico00007.ico
│   │   │   │   ├── icon1.ico
│   │   │   │   ├── icon2.ico
│   │   │   │   ├── icon3.ico
│   │   │   │   ├── ncbrowse.ico
│   │   │   │   ├── ncbrowse.rc2
│   │   │   │   ├── ncbrowsedoc.ico
│   │   │   │   └── toolbar.bmp
│   │   │   ├── childfrm.cpp
│   │   │   ├── childfrm.h
│   │   │   ├── leftview.cpp
│   │   │   ├── leftview.h
│   │   │   ├── mainfrm.cpp
│   │   │   ├── mainfrm.h
│   │   │   ├── makefile
│   │   │   ├── ncbrowse.cpp
│   │   │   ├── ncbrowse.h
│   │   │   ├── ncbrowse.rc
│   │   │   ├── ncbrowse.reg
│   │   │   ├── ncbrowsedoc.cpp
│   │   │   ├── ncbrowsedoc.h
│   │   │   ├── ncbrowseview.cpp
│   │   │   ├── ncbrowseview.h
│   │   │   ├── nceditview.cpp
│   │   │   ├── nceditview.h
│   │   │   ├── ncspewfile.cpp
│   │   │   ├── ncspewfile.h
│   │   │   ├── regexpr.cpp
│   │   │   ├── regexpr.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── splitterview.cpp
│   │   │   ├── splitterview.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── syntax.cpp
│   │   │   └── syntax.h
│   │   ├── ncdiag/
│   │   │   ├── makefile
│   │   │   ├── ncdiag.cpp
│   │   │   ├── ncdiag.rc
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── netafx/
│   │   │   ├── getopt.cpp
│   │   │   ├── getopt.h
│   │   │   ├── implinc.cpp
│   │   │   ├── makefile
│   │   │   ├── netafx.cpp
│   │   │   ├── netafx.rc
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── netwiz/
│   │   │   └── netwiz.pl
│   │   ├── rasbindc/
│   │   │   ├── makefile
│   │   │   ├── rasbindc.c
│   │   │   ├── rasbindc.rc
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── svchostc/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── svchostc.c
│   │   │   ├── svchostc.rc
│   │   │   └── version.h
│   │   ├── winipcfg/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── winipcfg.cpp
│   │   │   └── winipcfg.rc
│   │   └── dirs
│   ├── upgrade/
│   │   ├── digiupg/
│   │   │   ├── digiupg.def
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── upgrade.c
│   │   │   ├── upgrade.h
│   │   │   ├── upgrade.rc
│   │   │   ├── upgtest.c
│   │   │   └── upgtest.rc
│   │   ├── modemshr/
│   │   │   ├── dll/
│   │   │   │   ├── makefile
│   │   │   │   ├── mdmshrup.c
│   │   │   │   ├── mdmshrup.def
│   │   │   │   ├── mdmshrup.rc
│   │   │   │   ├── netmshr.inf
│   │   │   │   ├── netsrdr.inf
│   │   │   │   └── sources
│   │   │   ├── netmap/
│   │   │   │   ├── makefile
│   │   │   │   ├── netmap.inf
│   │   │   │   ├── nmplcfil.txt
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── netupgrd/
│   │   │   ├── conflict.cpp
│   │   │   ├── conflict.h
│   │   │   ├── infmap.cpp
│   │   │   ├── infmap.h
│   │   │   ├── makefile
│   │   │   ├── netreg.cpp
│   │   │   ├── netreg.h
│   │   │   ├── netupgrd.cpp
│   │   │   ├── netupgrd.def
│   │   │   ├── netupgrd.h
│   │   │   ├── netupgrd.rc
│   │   │   ├── nucompat.cpp
│   │   │   ├── nustrs.cpp
│   │   │   ├── nustrs.h
│   │   │   ├── nuutils.cpp
│   │   │   ├── nuutils.h
│   │   │   ├── oemnuex.cpp
│   │   │   ├── oemupg.cpp
│   │   │   ├── oemupg.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── sync.cmd
│   │   │   ├── unsupmsg.doc
│   │   │   ├── unsupmsg.htm
│   │   │   ├── unsupmsg.txt
│   │   │   ├── version.h
│   │   │   └── wconflct.h
│   │   ├── nunt4dll/
│   │   │   ├── alpha/
│   │   │   │   ├── cfgmgr32.dll
│   │   │   │   └── setupapi.dll
│   │   │   ├── i386/
│   │   │   │   ├── cfgmgr32.dll
│   │   │   │   └── setupapi.dll
│   │   │   ├── makefile
│   │   │   ├── nuplcfil.txt
│   │   │   └── sources
│   │   └── dirs
│   ├── dirs
│   ├── makefile.inc
│   └── ri.cnt
├── ddk/
│   ├── ddk_net.ini
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── dhcp/
│   ├── client/
│   │   ├── dhcp/
│   │   │   ├── apiargs.c
│   │   │   ├── apiimpl.c
│   │   │   ├── apistub.c
│   │   │   ├── autonet.c
│   │   │   ├── dhcpinit.c
│   │   │   ├── dhcpmsg.c
│   │   │   ├── dyndns.c
│   │   │   ├── makefile
│   │   │   ├── mediasns.c
│   │   │   ├── optchg.c
│   │   │   ├── options.c
│   │   │   ├── optreg.c
│   │   │   ├── precomp.h
│   │   │   ├── protocol.c
│   │   │   ├── sources
│   │   │   └── stack.c
│   │   ├── inc/
│   │   │   ├── apiappl.h
│   │   │   ├── apiargs.h
│   │   │   ├── apiimpl.h
│   │   │   ├── apistub.h
│   │   │   ├── debug.h
│   │   │   ├── dhcpcli.h
│   │   │   ├── dhcpdef.h
│   │   │   ├── dhcpglobal.h
│   │   │   ├── macro.h
│   │   │   ├── mdhcpcli.h
│   │   │   ├── optchg.h
│   │   │   ├── options.h
│   │   │   ├── optreg.h
│   │   │   ├── proto.h
│   │   │   ├── stack.h
│   │   │   ├── vxddebug.h
│   │   │   ├── vxdmsg.h
│   │   │   ├── vxdmsg.inc
│   │   │   └── vxdprocs.h
│   │   ├── nt/
│   │   │   ├── apiappl.c
│   │   │   ├── apinmp.c
│   │   │   ├── change.c
│   │   │   ├── dhcp.c
│   │   │   ├── dhcp.rc
│   │   │   ├── dhcpc.c
│   │   │   ├── dhcpc.rc
│   │   │   ├── dhcpcli.c
│   │   │   ├── dhcpcli.rc
│   │   │   ├── dhcpcsvc.def
│   │   │   ├── dhcploc.h
│   │   │   ├── dhcpmsg.mc
│   │   │   ├── dhcppro.h
│   │   │   ├── dhcpreg.c
│   │   │   ├── dumpdhcp.c
│   │   │   ├── dumpdhcp.rc
│   │   │   ├── ioctl.c
│   │   │   ├── leaseapi.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mdhccapi.c
│   │   │   ├── mdhcpcli.c
│   │   │   ├── mdhcptst.c
│   │   │   ├── mdhcptst.rc
│   │   │   ├── nlanotif.c
│   │   │   ├── nlanotif.h
│   │   │   ├── optapi.c
│   │   │   ├── optapi.rc
│   │   │   ├── precomp.h
│   │   │   ├── rastest.c
│   │   │   ├── rastest.rc
│   │   │   ├── sources
│   │   │   ├── tdhcpcapi.c
│   │   │   ├── tdhcpcapi.rc
│   │   │   └── util.c
│   │   ├── rogue/
│   │   │   ├── dhcploc.c
│   │   │   ├── dhcploc.rc
│   │   │   ├── dhcploc.txt
│   │   │   ├── locmsg.mc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dhcp_client_{c4f799d8-e6f6-45ca-914f-4f6616cde211}.sld
│   │   └── dirs
│   ├── dhcpmib/
│   │   ├── dhcpmib.c
│   │   ├── dhcpmib.def
│   │   ├── dhcpmib.h
│   │   ├── dhcpmib.rc
│   │   ├── dhcpmibm.c
│   │   ├── dhcptst.c
│   │   ├── dhcptst.rc
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── dhcpprov/
│   │   ├── dll/
│   │   │   ├── anetlea.cpp
│   │   │   ├── anetres.cpp
│   │   │   ├── anetrng.cpp
│   │   │   ├── ascoscal.cpp
│   │   │   ├── dhcpprov.def
│   │   │   ├── dhcpprov.rc
│   │   │   ├── lsfn.cpp
│   │   │   ├── lsscal.cpp
│   │   │   ├── maindll.cpp
│   │   │   ├── makefile
│   │   │   ├── props.cpp
│   │   │   ├── resfn.cpp
│   │   │   ├── resscal.cpp
│   │   │   ├── rngfn.cpp
│   │   │   ├── rngscal.cpp
│   │   │   ├── snetfn.cpp
│   │   │   ├── snetscal.cpp
│   │   │   ├── sources
│   │   │   ├── srvfn.cpp
│   │   │   ├── srvscal.cpp
│   │   │   ├── sscofn.cpp
│   │   │   ├── sscoscal.cpp
│   │   │   └── stdafx.h
│   │   ├── inc/
│   │   │   ├── anetlea.h
│   │   │   ├── anetres.h
│   │   │   ├── anetrng.h
│   │   │   ├── ascoscal.h
│   │   │   ├── lsfn.h
│   │   │   ├── lsscal.h
│   │   │   ├── props.h
│   │   │   ├── resfn.h
│   │   │   ├── resscal.h
│   │   │   ├── rngfn.h
│   │   │   ├── rngscal.h
│   │   │   ├── snetfn.h
│   │   │   ├── snetscal.h
│   │   │   ├── srvfn.h
│   │   │   ├── srvscal.h
│   │   │   ├── sscofn.h
│   │   │   └── sscoscal.h
│   │   ├── mof/
│   │   │   ├── dhcpprov.mof
│   │   │   └── dhcpschema.mof
│   │   ├── scripts/
│   │   │   └── vbscript/
│   │   │       └── subnet.vbs
│   │   └── dirs
│   ├── inc/
│   │   ├── dhcp.h
│   │   ├── dhcpbinl.h
│   │   ├── dhcpexim.h
│   │   ├── dhcplib.h
│   │   ├── dhcprog.h
│   │   ├── gmacros.h
│   │   └── heapx.h
│   ├── lib/
│   │   ├── convert.c
│   │   ├── dhcp.c
│   │   ├── dhcpcom.c
│   │   ├── dhcpdump.c
│   │   ├── dhcpl.h
│   │   ├── makefile
│   │   ├── network.c
│   │   └── sources
│   ├── netsh/
│   │   ├── common/
│   │   │   ├── common.c
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── dhcp/
│   │   │   ├── dhcphandle.c
│   │   │   ├── dhcpmon.c
│   │   │   ├── dhcpmon.def
│   │   │   ├── dhcpmon.rc
│   │   │   ├── dhcpmon{e2496ca2-ba17-4635-ab6b-d12ba7042466}.sld
│   │   │   ├── dump.c
│   │   │   ├── makefile
│   │   │   ├── mscopehndl.c
│   │   │   ├── mscopemon.c
│   │   │   ├── netsh_dhcp_component_description.htm
│   │   │   ├── netsh_dhcp_pro{f3e6b79f-2e7c-49ed-9e92-24c16d340685}.sld
│   │   │   ├── precomp.h
│   │   │   ├── scopehndl.c
│   │   │   ├── scopemon.c
│   │   │   ├── sources
│   │   │   ├── srvrhndl.c
│   │   │   ├── srvrmon.c
│   │   │   └── strdefs.h
│   │   ├── inc/
│   │   │   ├── common.h
│   │   │   ├── dhcpdefs.h
│   │   │   ├── dhcphandle.h
│   │   │   ├── dhcpmgr.h
│   │   │   ├── dhcpmon.h
│   │   │   ├── mscopehndl.h
│   │   │   ├── mscopemon.h
│   │   │   ├── scopehndl.h
│   │   │   ├── scopemon.h
│   │   │   ├── srvrhndl.h
│   │   │   └── srvrmon.h
│   │   └── dirs
│   ├── server/
│   │   ├── binl/
│   │   │   ├── binl.h
│   │   │   ├── binl.rc
│   │   │   ├── binldef.h
│   │   │   ├── binlmsg.mc
│   │   │   ├── binlsvc.def
│   │   │   ├── binlt.c
│   │   │   ├── binltest.c
│   │   │   ├── cache.c
│   │   │   ├── client.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── ds.c
│   │   │   ├── global.h
│   │   │   ├── infdir.c
│   │   │   ├── infutil.c
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── menu.c
│   │   │   ├── message.c
│   │   │   ├── netinf.c
│   │   │   ├── netinf.h
│   │   │   ├── netinfp.h
│   │   │   ├── network.c
│   │   │   ├── osc.c
│   │   │   ├── osc.h
│   │   │   ├── proto.h
│   │   │   ├── rogue.c
│   │   │   ├── sources
│   │   │   └── utils.c
│   │   ├── client/
│   │   │   ├── dhcp2_cli.acf
│   │   │   ├── dhcp2_cli.idl
│   │   │   ├── dhcp_cli.acf
│   │   │   ├── dhcp_cli.idl
│   │   │   ├── dhcp_clt.c
│   │   │   ├── dhcpcli.h
│   │   │   ├── dhcpcmd.c
│   │   │   ├── dhcpcmd.rc
│   │   │   ├── dhcpcmd.txt
│   │   │   ├── dhcpsapi.def
│   │   │   ├── dhcpsapi.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── opttest.c
│   │   │   ├── opttest.rc
│   │   │   ├── rpcbind.c
│   │   │   ├── rpcstub.c
│   │   │   ├── sources
│   │   │   └── testapis.c
│   │   ├── dhcpds/
│   │   │   ├── test/
│   │   │   │   ├── addsrvr.tst
│   │   │   │   ├── adsitst.c
│   │   │   │   ├── createopt.tst
│   │   │   │   ├── engine.c
│   │   │   │   ├── listsrvr.tst
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── sources.adsitst
│   │   │   │   └── start.tst
│   │   │   ├── b.bat
│   │   │   ├── ddsdmp.c
│   │   │   ├── delete.c
│   │   │   ├── delete.h
│   │   │   ├── dhcpbas.c
│   │   │   ├── dhcpbas.h
│   │   │   ├── dhcpds.def
│   │   │   ├── dhcpread.c
│   │   │   ├── dhcpread.h
│   │   │   ├── dsauth.c
│   │   │   ├── dsauth.def
│   │   │   ├── dsauth.rc
│   │   │   ├── dsdmp.c
│   │   │   ├── exports.gawk
│   │   │   ├── hdrmacro.h
│   │   │   ├── header.mk
│   │   │   ├── makefile
│   │   │   ├── rpcapi1.c
│   │   │   ├── rpcapi1.h
│   │   │   ├── rpcapi2.c
│   │   │   ├── rpcapi2.h
│   │   │   ├── rpcstubs.c
│   │   │   ├── rpcstubs.h
│   │   │   ├── sources
│   │   │   ├── st_srvr.h
│   │   │   ├── sterr.c
│   │   │   ├── sterr.h
│   │   │   ├── store.c
│   │   │   ├── store.h
│   │   │   ├── tdhcpds.c
│   │   │   ├── tdhcpds2.c
│   │   │   ├── tdhcpread.c
│   │   │   ├── tdsopen.c
│   │   │   ├── tvalidate.c
│   │   │   ├── upndown.c
│   │   │   ├── upndown.h
│   │   │   ├── validate.c
│   │   │   └── validate.h
│   │   ├── dhcpexim/
│   │   │   ├── res/
│   │   │   │   ├── dhcpexim.ico
│   │   │   │   └── dhcpexim.rc2
│   │   │   ├── dhcpexim.aps
│   │   │   ├── dhcpexim.clw
│   │   │   ├── dhcpexim.dep
│   │   │   ├── dhcpexim.dsp
│   │   │   ├── dhcpexim.dsw
│   │   │   ├── dhcpexim.mak
│   │   │   ├── dhcpexim.ncb
│   │   │   ├── dhcpexim.opt
│   │   │   ├── dhcpexim.plg
│   │   │   ├── dhcpexim.rc
│   │   │   ├── dhcpeximdlg.cpp
│   │   │   ├── dhcpeximdlg.h
│   │   │   ├── dhcpeximlistdlg.cpp
│   │   │   ├── dhcpeximlistdlg.h
│   │   │   ├── dhcpeximx.cpp
│   │   │   ├── dhcpeximx.h
│   │   │   ├── makefile
│   │   │   ├── newrc.rc
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── exim/
│   │   │   ├── convert.c
│   │   │   ├── dbfile.c
│   │   │   ├── iterate.c
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── merge.c
│   │   │   ├── mmfile.c
│   │   │   ├── precomp.h
│   │   │   ├── readdb.c
│   │   │   ├── readreg.c
│   │   │   ├── select.c
│   │   │   ├── sources
│   │   │   ├── test.c
│   │   │   ├── writedb.c
│   │   │   └── writereg.c
│   │   ├── idl/
│   │   │   ├── dhcp.idl
│   │   │   ├── dhcp2.idl
│   │   │   ├── imports.h
│   │   │   └── imports.idl
│   │   ├── mm/
│   │   │   ├── address.c
│   │   │   ├── address.h
│   │   │   ├── array.c
│   │   │   ├── array.h
│   │   │   ├── b.bat
│   │   │   ├── bc.cmd
│   │   │   ├── bitmask.c
│   │   │   ├── bitmask.h
│   │   │   ├── classdefl.c
│   │   │   ├── classdefl.h
│   │   │   ├── exports.gawk
│   │   │   ├── header.mk
│   │   │   ├── makefile
│   │   │   ├── memfree.c
│   │   │   ├── memfree.h
│   │   │   ├── mm.h
│   │   │   ├── mmdump.c
│   │   │   ├── mmdump.h
│   │   │   ├── mminit.c
│   │   │   ├── mminit.h
│   │   │   ├── mmtypes.h
│   │   │   ├── oclassdl.c
│   │   │   ├── oclassdl.h
│   │   │   ├── opt.c
│   │   │   ├── opt.h
│   │   │   ├── optclass.c
│   │   │   ├── optclass.h
│   │   │   ├── optdefl.c
│   │   │   ├── optdefl.h
│   │   │   ├── optl.c
│   │   │   ├── optl.h
│   │   │   ├── range.c
│   │   │   ├── range.h
│   │   │   ├── reserve.c
│   │   │   ├── reserve.h
│   │   │   ├── server.c
│   │   │   ├── server.h
│   │   │   ├── server2.c
│   │   │   ├── server2.h
│   │   │   ├── sources
│   │   │   ├── sscope.c
│   │   │   ├── sscope.h
│   │   │   ├── structure.txt
│   │   │   ├── subnet.c
│   │   │   ├── subnet.h
│   │   │   ├── subnet2.c
│   │   │   ├── subnet2.h
│   │   │   ├── tbitex.c
│   │   │   ├── tbitmask.c
│   │   │   └── types.gawk
│   │   ├── mmreg/
│   │   │   ├── b.bat
│   │   │   ├── bc.cmd
│   │   │   ├── exports.gawk
│   │   │   ├── header.mk
│   │   │   ├── makefile
│   │   │   ├── mmregpch.h
│   │   │   ├── regds.c
│   │   │   ├── regds.h
│   │   │   ├── regflush.c
│   │   │   ├── regread.c
│   │   │   ├── regread.h
│   │   │   ├── regsave.c
│   │   │   ├── regsave.h
│   │   │   ├── regutil.c
│   │   │   ├── regutil.h
│   │   │   ├── sources
│   │   │   └── test.c
│   │   ├── msgs/
│   │   │   ├── dhcpmsg.mc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── server/
│   │   │   ├── auditlog/
│   │   │   │   ├── dhcpslog.def
│   │   │   │   ├── dhcpslog.rc
│   │   │   │   ├── log.c
│   │   │   │   ├── log.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── stubs.c
│   │   │   ├── access.c
│   │   │   ├── auditlog.c
│   │   │   ├── binl.c
│   │   │   ├── bootphlp.c
│   │   │   ├── callout.c
│   │   │   ├── callout.h
│   │   │   ├── cltapi.c
│   │   │   ├── convguid.c
│   │   │   ├── convguid.h
│   │   │   ├── database.c
│   │   │   ├── dbconfig.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dhcp2_srv.acf
│   │   │   ├── dhcp2_srv.idl
│   │   │   ├── dhcp_srv.acf
│   │   │   ├── dhcp_srv.c
│   │   │   ├── dhcp_srv.idl
│   │   │   ├── dhcpacc.h
│   │   │   ├── dhcpdef.h
│   │   │   ├── dhcpinst.c
│   │   │   ├── dhcppch.h
│   │   │   ├── dhcpreg.c
│   │   │   ├── dhcpreg.h
│   │   │   ├── dhcprpc.c
│   │   │   ├── dhcprpc2.c
│   │   │   ├── dhcpsrv.h
│   │   │   ├── dhcpsrv.rc
│   │   │   ├── dhcpssvc.def
│   │   │   ├── dhcptest.c
│   │   │   ├── dhcptest.rc
│   │   │   ├── dnsdb.c
│   │   │   ├── dsreg.c
│   │   │   ├── dsreg.h
│   │   │   ├── endpoint.c
│   │   │   ├── endpoint.h
│   │   │   ├── global.h
│   │   │   ├── iptbl.c
│   │   │   ├── iptbl.h
│   │   │   ├── lock.c
│   │   │   ├── lock.h
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mdhcpdb.c
│   │   │   ├── mdhcpdb.h
│   │   │   ├── mdhcpmsc.c
│   │   │   ├── mdhcppro.h
│   │   │   ├── mdhcpsrv.c
│   │   │   ├── mdhcpsrv.h
│   │   │   ├── mdhcsapi.c
│   │   │   ├── mib.c
│   │   │   ├── mmapi.c
│   │   │   ├── mmapi.h
│   │   │   ├── network.c
│   │   │   ├── oldstub.c
│   │   │   ├── oldstub.h
│   │   │   ├── pendingc.c
│   │   │   ├── pendingc.h
│   │   │   ├── perf.c
│   │   │   ├── ping.c
│   │   │   ├── ping.h
│   │   │   ├── proto.h
│   │   │   ├── rogue.c
│   │   │   ├── roguet.c
│   │   │   ├── roguet.rc
│   │   │   ├── rpcapi.h
│   │   │   ├── rpcapi1.c
│   │   │   ├── rpcapi2.c
│   │   │   ├── rpcapi3.c
│   │   │   ├── scan.c
│   │   │   ├── scavengr.c
│   │   │   ├── secretk.c
│   │   │   ├── servtest.c
│   │   │   ├── sources
│   │   │   ├── stoc.c
│   │   │   ├── subntapi.c
│   │   │   ├── thread.c
│   │   │   ├── thread.h
│   │   │   └── util.c
│   │   ├── upgrade/
│   │   │   ├── db.c
│   │   │   ├── dhcpupg.def
│   │   │   ├── dhcpupgrc.rc
│   │   │   ├── makefile
│   │   │   ├── msgs.mc
│   │   │   ├── postupg.c
│   │   │   ├── sources
│   │   │   ├── upg.c
│   │   │   └── upgrade.h
│   │   ├── dhcp_server_component_description.htm
│   │   ├── dhcp_server_component_{dfacb6d4-9bee-409a-ad30-0720fb9dd2fa}.sld
│   │   └── dirs
│   └── dirs
├── diagnostics/
│   ├── netdiag/
│   │   ├── autonet.c
│   │   ├── bindings.c
│   │   ├── bindings.h
│   │   ├── bowser.c
│   │   ├── bowser.h
│   │   ├── brnames.h
│   │   ├── browser1.c
│   │   ├── dclist.c
│   │   ├── dcutil.c
│   │   ├── dcutil.h
│   │   ├── defgw.c
│   │   ├── dhcptest.h
│   │   ├── dnscmn.c
│   │   ├── dnscmn.h
│   │   ├── dnstest.c
│   │   ├── domutil.c
│   │   ├── domutil.h
│   │   ├── dsgetdc.c
│   │   ├── format.c
│   │   ├── format.h
│   │   ├── global.c
│   │   ├── global.h
│   │   ├── ipcfg.c
│   │   ├── ipcfg.h
│   │   ├── ipcfgmsg.h
│   │   ├── ipcfgtest.h
│   │   ├── iploopbk.c
│   │   ├── ipsec.c
│   │   ├── ipxtest.c
│   │   ├── ipxtest.h
│   │   ├── kerberos.c
│   │   ├── ldaptest.c
│   │   ├── machine.c
│   │   ├── machine.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── member.c
│   │   ├── modemtst.c
│   │   ├── nbtnm.c
│   │   ├── nbtutil.c
│   │   ├── nbtutil.h
│   │   ├── nbtxport.c
│   │   ├── ndcommon.h
│   │   ├── ndisquer.c
│   │   ├── ndstruct.h
│   │   ├── ndutils.c
│   │   ├── netcard.h
│   │   ├── netdiag.h
│   │   ├── netdiag.rc
│   │   ├── netstat.c
│   │   ├── nettest.c
│   │   ├── nettst.h
│   │   ├── nstest.h
│   │   ├── nwtest.c
│   │   ├── nwtest.h
│   │   ├── params.h
│   │   ├── precomp.h
│   │   ├── regutil.c
│   │   ├── regutil.h
│   │   ├── resource.h
│   │   ├── results.c
│   │   ├── results.h
│   │   ├── route.c
│   │   ├── sample.c
│   │   ├── snmputil.c
│   │   ├── snmputil.h
│   │   ├── sources
│   │   ├── strings.c
│   │   ├── strings.h
│   │   ├── tfschar.c
│   │   ├── tfschar.h
│   │   ├── trust.c
│   │   ├── wantest.c
│   │   ├── winsock.c
│   │   ├── winstest.c
│   │   ├── xportst.c
│   │   └── xportst.h
│   ├── netwatch/
│   │   ├── adapter.h
│   │   ├── dsubmit.cpp
│   │   ├── dsubmit.h
│   │   ├── main.cpp
│   │   ├── main.h
│   │   ├── makefile
│   │   ├── msg.cpp
│   │   ├── netwatch.cpp
│   │   ├── netwatch.dsp
│   │   ├── netwatch.dsw
│   │   ├── netwatch.h
│   │   ├── netwatch.rc
│   │   ├── pch.cpp
│   │   ├── pch.h
│   │   ├── resource.h
│   │   ├── shelltray.cpp
│   │   ├── shelltray.h
│   │   ├── sources
│   │   ├── tray.ico
│   │   ├── update.cpp
│   │   ├── update.h
│   │   └── version.h
│   ├── wmi/
│   │   ├── dglogs/
│   │   │   ├── dglogs.cpp
│   │   │   ├── dglogs.def
│   │   │   ├── dglogscom.cpp
│   │   │   ├── dglogscom.h
│   │   │   ├── dglogscom.rgs
│   │   │   ├── dglogscp.h
│   │   │   ├── dglogsnetsh.cpp
│   │   │   ├── dglogsnetsh.h
│   │   │   ├── dglogsps.def
│   │   │   ├── diagnostics.cpp
│   │   │   ├── diagnostics.h
│   │   │   ├── makefile
│   │   │   ├── network.cpp
│   │   │   ├── network.h
│   │   │   ├── oe.cpp
│   │   │   ├── oe.h
│   │   │   ├── ping.cpp
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── wmigateway.cpp
│   │   │   └── wmigateway.h
│   │   ├── dgnet/
│   │   │   ├── alloc.h
│   │   │   ├── async.hh
│   │   │   ├── autoall.h
│   │   │   ├── command.h
│   │   │   ├── connect.cpp
│   │   │   ├── connect.h
│   │   │   ├── dgnet.cpp
│   │   │   ├── dgnet.def
│   │   │   ├── dgnet.h
│   │   │   ├── dgnet.mof
│   │   │   ├── dgnet.rgs
│   │   │   ├── diag.h
│   │   │   ├── gotnet.cpp
│   │   │   ├── gotnet.h
│   │   │   ├── host.h
│   │   │   ├── makefile
│   │   │   ├── oe.cpp
│   │   │   ├── oe.h
│   │   │   ├── output.cpp
│   │   │   ├── output.h
│   │   │   ├── ping.cpp
│   │   │   ├── ping.h
│   │   │   ├── proxy.cpp
│   │   │   ├── proxy.h
│   │   │   ├── queue.h
│   │   │   ├── sources
│   │   │   ├── stdpch.cpp
│   │   │   ├── stdpch.h
│   │   │   ├── tstring.h
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── wire.h
│   │   │   ├── worker.cpp
│   │   │   └── worker.h
│   │   ├── dll/
│   │   │   ├── dglogs.cpp
│   │   │   ├── dglogs.rc
│   │   │   ├── dgnet.def
│   │   │   ├── dgnet.rc
│   │   │   ├── dgnet_network_diagnostics.htm
│   │   │   ├── dgnet_network_diagnostics_{a132a2f7-18bf-4e28-adc5-9ebc0c6e72d1}.sld
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── idl/
│   │   │   ├── dglogs.idl
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── dglogsres.h
│   │   │   └── dgnetres.h
│   │   └── dirs
│   ├── dirs
│   └── ri.cnt
├── dlc/
│   ├── api/
│   │   ├── acslan.c
│   │   ├── calltree.txt
│   │   ├── dlcapi.def
│   │   ├── dlcapi.rc
│   │   ├── dlcdebug.c
│   │   ├── dlcdebug.h
│   │   ├── dlcdll.h
│   │   ├── makefile
│   │   └── sources
│   ├── driver/
│   │   ├── ia64/
│   │   │   └── sources
│   │   ├── calltree.txt
│   │   ├── dbgmsg.h
│   │   ├── dlc.h
│   │   ├── dlc.rc
│   │   ├── dlcbuf.c
│   │   ├── dlccncl.c
│   │   ├── dlcdebug.h
│   │   ├── dlcdef.h
│   │   ├── dlcdrvr.c
│   │   ├── dlcext.h
│   │   ├── dlcindc.c
│   │   ├── dlcinfo.c
│   │   ├── dlcopen.c
│   │   ├── dlcpnp.doc
│   │   ├── dlcque.c
│   │   ├── dlcrcv.c
│   │   ├── dlcreg.c
│   │   ├── dlcreg.h
│   │   ├── dlcreq.c
│   │   ├── dlctimr.c
│   │   ├── dlctyp.h
│   │   ├── dlcxmit.c
│   │   ├── llc.h
│   │   ├── llcaddr.c
│   │   ├── llcapi.h
│   │   ├── llcdef.h
│   │   ├── llcext.h
│   │   ├── llcinfo.c
│   │   ├── llclib.c
│   │   ├── llclink.c
│   │   ├── llcmac.h
│   │   ├── llcmain.c
│   │   ├── llcmem.c
│   │   ├── llcmem.h
│   │   ├── llcndis.c
│   │   ├── llcobj.c
│   │   ├── llcrcv.c
│   │   ├── llcsend.c
│   │   ├── llcsm.c
│   │   ├── llcsm.fsm
│   │   ├── llcsmsb.c
│   │   ├── llctimr.c
│   │   ├── llctrace.c
│   │   ├── llctyp.h
│   │   ├── makefile
│   │   ├── refcnt.c
│   │   ├── refcnt.h
│   │   └── sources
│   └── dirs
├── homenet/
│   ├── alg/
│   │   ├── alg_ftp/
│   │   │   ├── alg_ftp.cpp
│   │   │   ├── alg_ftp.def
│   │   │   ├── alg_ftp.dsp
│   │   │   ├── alg_ftp.rc
│   │   │   ├── buffer.cpp
│   │   │   ├── buffer.h
│   │   │   ├── ftpcontrol.cpp
│   │   │   ├── ftpcontrol.h
│   │   │   ├── list.cpp
│   │   │   ├── list.h
│   │   │   ├── makefile
│   │   │   ├── myadapternotify.h
│   │   │   ├── myalg.cpp
│   │   │   ├── myalg.h
│   │   │   ├── precomp.h
│   │   │   ├── regevent.cpp
│   │   │   ├── regevent.h
│   │   │   ├── resource.h
│   │   │   ├── socket.cpp
│   │   │   ├── socket.h
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── alg_icq/
│   │   │   ├── alg_icq.cpp
│   │   │   ├── alg_icq.def
│   │   │   ├── alg_icq.rc
│   │   │   ├── buffer.cpp
│   │   │   ├── buffer.h
│   │   │   ├── bufferc.h
│   │   │   ├── compref.h
│   │   │   ├── dispatcher.cpp
│   │   │   ├── dispatcher.h
│   │   │   ├── icqcl.cpp
│   │   │   ├── icqcl.h
│   │   │   ├── icqconn.cpp
│   │   │   ├── icqdbg.cpp
│   │   │   ├── icqdbg.h
│   │   │   ├── icqio.cpp
│   │   │   ├── icqio.h
│   │   │   ├── icqmsg.cpp
│   │   │   ├── icqprx.cpp
│   │   │   ├── icqprx.h
│   │   │   ├── list.h
│   │   │   ├── listc.cpp
│   │   │   ├── listc.h
│   │   │   ├── makefile
│   │   │   ├── myadapternotify.cpp
│   │   │   ├── myadapternotify.h
│   │   │   ├── myalg.cpp
│   │   │   ├── myalg.h
│   │   │   ├── myalg.rgs
│   │   │   ├── nathlpp.h
│   │   │   ├── resource.h
│   │   │   ├── socket.cpp
│   │   │   ├── socket.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── sync.cpp
│   │   │   ├── sync.h
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   └── version.h
│   │   ├── alg_test/
│   │   │   ├── alg_test.cpp
│   │   │   ├── alg_test.def
│   │   │   ├── alg_test.dsp
│   │   │   ├── alg_test.rc
│   │   │   ├── makefile
│   │   │   ├── myadapternotify.cpp
│   │   │   ├── myadapternotify.h
│   │   │   ├── myalg.cpp
│   │   │   ├── myalg.h
│   │   │   ├── precomp.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── exe/
│   │   │   ├── adapterinfo.cpp
│   │   │   ├── adapterinfo.h
│   │   │   ├── adapterinfo.rgs
│   │   │   ├── alg.cpp
│   │   │   ├── alg.dsp
│   │   │   ├── alg.rc
│   │   │   ├── alg.rgs
│   │   │   ├── algcontroller.cpp
│   │   │   ├── algcontroller.h
│   │   │   ├── algcontroller.rgs
│   │   │   ├── algmodule.cpp
│   │   │   ├── algmodule.h
│   │   │   ├── applicationgatewayservices.cpp
│   │   │   ├── applicationgatewayservices.h
│   │   │   ├── applicationgatewayservices.rgs
│   │   │   ├── collectionadapternotifysinks.cpp
│   │   │   ├── collectionadapternotifysinks.h
│   │   │   ├── collectionadapters.cpp
│   │   │   ├── collectionadapters.h
│   │   │   ├── collectionalgmodules.cpp
│   │   │   ├── collectionalgmodules.h
│   │   │   ├── collectionchannels.cpp
│   │   │   ├── collectionchannels.h
│   │   │   ├── collectionredirects.cpp
│   │   │   ├── collectionredirects.h
│   │   │   ├── datachannel.cpp
│   │   │   ├── datachannel.h
│   │   │   ├── datachannel.rgs
│   │   │   ├── enumadapterinfo.cpp
│   │   │   ├── enumadapterinfo.h
│   │   │   ├── makefile
│   │   │   ├── pendingproxyconnection.cpp
│   │   │   ├── pendingproxyconnection.h
│   │   │   ├── pendingproxyconnection.rgs
│   │   │   ├── persistentdatachannel.cpp
│   │   │   ├── persistentdatachannel.h
│   │   │   ├── persistentdatachannel.rgs
│   │   │   ├── precomp.h
│   │   │   ├── primarycontrolchannel.cpp
│   │   │   ├── primarycontrolchannel.h
│   │   │   ├── primarycontrolchannel.rgs
│   │   │   ├── resource.h
│   │   │   ├── scopecriticalsection.h
│   │   │   ├── secondarycontrolchannel.cpp
│   │   │   ├── secondarycontrolchannel.h
│   │   │   ├── secondarycontrolchannel.rgs
│   │   │   ├── sources
│   │   │   ├── u.cmd
│   │   │   └── version.h
│   │   ├── idl_private/
│   │   │   ├── alg_private.idl
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── idl_public/
│   │   │   ├── alg_public.idl
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   └── mytrace.h
│   │   ├── algsuite.dsw
│   │   ├── dirs
│   │   ├── dobuildfromvc.cmd
│   │   ├── installalg.reg
│   │   └── u.cmd
│   ├── beacon/
│   │   ├── client/
│   │   │   ├── beacon.cpp
│   │   │   ├── beacon.h
│   │   │   ├── client.cpp
│   │   │   ├── client.h
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── gateway.ico
│   │   │   ├── icsdclt.def
│   │   │   ├── icsdclt.idl
│   │   │   ├── icsdclt.rc
│   │   │   ├── internet.ico
│   │   │   ├── internetgatewayfinder.cpp
│   │   │   ├── internetgatewayfinder.h
│   │   │   ├── lan.ico
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── mycomputer.ico
│   │   │   ├── properties.cpp
│   │   │   ├── properties.h
│   │   │   ├── propertiesicon.ico
│   │   │   ├── resource.h
│   │   │   ├── saprop.cpp
│   │   │   ├── sources
│   │   │   ├── status.cpp
│   │   │   ├── status.h
│   │   │   ├── stdafx.h
│   │   │   ├── trayicon.cpp
│   │   │   ├── trayicon.h
│   │   │   ├── trayicon.ico
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   └── version.h
│   │   ├── idl/
│   │   │   ├── beaconrc.h
│   │   │   ├── cmnicfg.xml
│   │   │   ├── dprtmap.xml
│   │   │   ├── internet connection sharing discovery and control server component description.htm
│   │   │   ├── internet_connection_sharing_discovery_and_control_server_{2eb982ef-039f-498e-ba28-09918f4fe937}.sld
│   │   │   ├── internetgatewaydevice.idl
│   │   │   ├── internetgatewaydevicelan.xml
│   │   │   ├── internetgatewaydeviceras.xml
│   │   │   ├── ipcfg.xml
│   │   │   ├── makefile
│   │   │   ├── natinfo.xml
│   │   │   ├── osinfo.xml
│   │   │   ├── potscfg.xml
│   │   │   ├── pppcfg.xml
│   │   │   ├── sources
│   │   │   └── sprtmap.xml
│   │   ├── server/
│   │   │   ├── api.cpp
│   │   │   ├── api.h
│   │   │   ├── beaconbase.h
│   │   │   ├── cinternetgatewaydevice.cpp
│   │   │   ├── cinternetgatewaydevice.h
│   │   │   ├── cnatdynamicportmappingservice.cpp
│   │   │   ├── cnatdynamicportmappingservice.h
│   │   │   ├── cnatinfoservice.cpp
│   │   │   ├── cnatinfoservice.h
│   │   │   ├── cnatstaticportmappingservice.cpp
│   │   │   ├── cnatstaticportmappingservice.h
│   │   │   ├── cosinfoservice.cpp
│   │   │   ├── cosinfoservice.h
│   │   │   ├── cwancommoninterfaceconfigservice.cpp
│   │   │   ├── cwancommoninterfaceconfigservice.h
│   │   │   ├── cwanconnectionbase.cpp
│   │   │   ├── cwanconnectionbase.h
│   │   │   ├── cwanipconnectionservice.cpp
│   │   │   ├── cwanipconnectionservice.h
│   │   │   ├── cwanpotslinkconfigservice.cpp
│   │   │   ├── cwanpotslinkconfigservice.h
│   │   │   ├── cwanpppconnectionservice.cpp
│   │   │   ├── cwanpppconnectionservice.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dispimpl2.h
│   │   │   ├── internetgatewaydevice.rc
│   │   │   ├── internetgatewaydevice.rgs
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── statisticsproviders.cpp
│   │   │   ├── statisticsproviders.h
│   │   │   ├── util.cpp
│   │   │   └── util.h
│   │   └── dirs
│   ├── bridge/
│   │   ├── exe/
│   │   │   ├── bridge.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   └── bioctl.h
│   │   ├── inf/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── netbrdgm.inx
│   │   │   ├── netbrdgs.inx
│   │   │   └── sources
│   │   ├── sld/
│   │   │   ├── _local_network_bridge_component_description.htm
│   │   │   ├── local_network_bridge_{75c27a8a-1774-493f-9c40-b66365504b79}.sld
│   │   │   ├── netbrdgs_inf_{43f6a837-e55b-4179-bfc7-d0112e5ed29f}.sld
│   │   │   └── netbrdgs_inf_{fd53222d-5e37-4d7c-9246-f78ecbc2832c}.sld
│   │   ├── sys/
│   │   │   ├── brdgbuf.c
│   │   │   ├── brdgbuf.h
│   │   │   ├── brdgcach.h
│   │   │   ├── brdgcomp.c
│   │   │   ├── brdgcomp.h
│   │   │   ├── brdgctl.c
│   │   │   ├── brdgctl.h
│   │   │   ├── brdgdbg.h
│   │   │   ├── brdgfwd.c
│   │   │   ├── brdgfwd.h
│   │   │   ├── brdggpo.c
│   │   │   ├── brdggpo.h
│   │   │   ├── brdghash.c
│   │   │   ├── brdghash.h
│   │   │   ├── brdgmini.c
│   │   │   ├── brdgmini.h
│   │   │   ├── brdgpkt.h
│   │   │   ├── brdgprot.c
│   │   │   ├── brdgprot.h
│   │   │   ├── brdgslist.h
│   │   │   ├── brdgsta.c
│   │   │   ├── brdgsta.h
│   │   │   ├── brdgstad.h
│   │   │   ├── brdgtbl.c
│   │   │   ├── brdgtbl.h
│   │   │   ├── brdgtdi.c
│   │   │   ├── brdgtdi.h
│   │   │   ├── brdgtimr.h
│   │   │   ├── brdgwref.c
│   │   │   ├── brdgwref.h
│   │   │   ├── bridge.c
│   │   │   ├── bridge.h
│   │   │   ├── bridge.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   ├── config/
│   │   ├── cfgmgr/
│   │   │   ├── hnappprt.cpp
│   │   │   ├── hnbrgcon.cpp
│   │   │   ├── hnbridge.cpp
│   │   │   ├── hncfgmgr.cpp
│   │   │   ├── hnetconn.cpp
│   │   │   ├── hnfwconn.cpp
│   │   │   ├── hnicsprv.cpp
│   │   │   ├── hnicspub.cpp
│   │   │   ├── hnprtbnd.cpp
│   │   │   ├── hnprtmap.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── algplugin_add.vbs
│   │   │   ├── algplugin_remove.vbs
│   │   │   ├── algsetup.cpp
│   │   │   ├── algsetup.h
│   │   │   ├── check.ico
│   │   │   ├── connection_icf_ics.ico
│   │   │   ├── discheck.ico
│   │   │   ├── disunchk.ico
│   │   │   ├── dlldata.c
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── do_g_m_16.ico
│   │   │   ├── fwpages.cpp
│   │   │   ├── fwpages.h
│   │   │   ├── hnapi.cpp
│   │   │   ├── hnapien.cpp
│   │   │   ├── hnapimgr.cpp
│   │   │   ├── hnapiprp.cpp
│   │   │   ├── hncapi.cpp
│   │   │   ├── hncstrs.cpp
│   │   │   ├── hncutil.cpp
│   │   │   ├── hnetcfg.def
│   │   │   ├── hnetcfg.dll.manifest
│   │   │   ├── hnetcfg.rc
│   │   │   ├── hnetcfg.rgs
│   │   │   ├── hnetcfg2.rc
│   │   │   ├── hnshare.rgs
│   │   │   ├── implinc.cpp
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── personalfirewall.ico
│   │   │   ├── po_g_m_16.ico
│   │   │   ├── resourc2.h
│   │   │   ├── resource.h
│   │   │   ├── sadlg.cpp
│   │   │   ├── saui.cpp
│   │   │   ├── sautil.cpp
│   │   │   ├── sautil.h
│   │   │   ├── sources
│   │   │   ├── to_g_m_16.ico
│   │   │   ├── uncheck.ico
│   │   │   ├── upnpnat.rgs
│   │   │   └── version.h
│   │   ├── idl/
│   │   │   ├── hnprivate.idl
│   │   │   ├── makefile
│   │   │   ├── sauclsid.c
│   │   │   ├── saupdate.idl
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── dportmap.h
│   │   │   ├── dprtmapc.h
│   │   │   ├── hnapi.h
│   │   │   ├── hnappprt.h
│   │   │   ├── hnbrgcon.h
│   │   │   ├── hnbridge.h
│   │   │   ├── hncaenum.h
│   │   │   ├── hncatl.h
│   │   │   ├── hncbase.h
│   │   │   ├── hncdbg.h
│   │   │   ├── hncenum.h
│   │   │   ├── hncfgmgr.h
│   │   │   ├── hncres.h
│   │   │   ├── hncstrs.h
│   │   │   ├── hncutil.h
│   │   │   ├── hnetconn.h
│   │   │   ├── hnfwconn.h
│   │   │   ├── hnicsprv.h
│   │   │   ├── hnicspub.h
│   │   │   ├── hnprtbnd.h
│   │   │   ├── hnprtmap.h
│   │   │   ├── natem.h
│   │   │   ├── natutils.h
│   │   │   ├── sportmap.h
│   │   │   ├── sprtmapc.h
│   │   │   └── upnpnat.h
│   │   ├── mof/
│   │   │   ├── hnetcfg.mof
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── natupnp/
│   │   │   ├── dportmap.cpp
│   │   │   ├── dprtmapc.cpp
│   │   │   ├── igfclsid.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── natem.cpp
│   │   │   ├── natupnpp.idl
│   │   │   ├── natutils.cpp
│   │   │   ├── sources
│   │   │   ├── sportmap.cpp
│   │   │   ├── sprtmapc.cpp
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   └── upnpnat.cpp
│   │   ├── sld/
│   │   │   ├── internet connection sharing component description.htm
│   │   │   └── internet_connection_sharing_and_firewall_{76b2ca05-074a-4f93-9978-e9a5284240bf}.sld
│   │   ├── dirs
│   │   └── makefile.inc
│   ├── fwlogger/
│   │   ├── fwlogger.cpp
│   │   ├── makefile
│   │   ├── precomp.h
│   │   └── sources
│   ├── netsh/
│   │   ├── _hnetmon_component_description.htm
│   │   ├── bridge.cpp
│   │   ├── bridge.h
│   │   ├── hnetmon.cpp
│   │   ├── hnetmon.def
│   │   ├── hnetmon.h
│   │   ├── hnetmon.rc
│   │   ├── hnetmon_{31ed57dc-a70b-4111-8cc5-6582aa3c852f}.sld
│   │   ├── hnmbase.h
│   │   ├── hnmstring.h
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── strdefs.h
│   │   ├── utils.cpp
│   │   └── utils.h
│   └── dirs
├── ias/
│   ├── iasjet/
│   │   ├── dll/
│   │   │   ├── iasdb.cpp
│   │   │   ├── iasjet.cpp
│   │   │   ├── iasjet.def
│   │   │   ├── iasjet.rc
│   │   │   ├── iasjet.rgs
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── dnary/
│   │   │   ├── attrdnary.cpp
│   │   │   ├── attrdnary.h
│   │   │   ├── enumerators.cpp
│   │   │   ├── enumerators.h
│   │   │   ├── makefile
│   │   │   ├── simtable.cpp
│   │   │   ├── simtable.h
│   │   │   └── sources
│   │   ├── dstore/
│   │   │   ├── bind.cpp
│   │   │   ├── bind.h
│   │   │   ├── cmdbase.cpp
│   │   │   ├── cmdbase.h
│   │   │   ├── dsenum.cpp
│   │   │   ├── dsenum.h
│   │   │   ├── dsobject.cpp
│   │   │   ├── dsobject.h
│   │   │   ├── dsproperty.cpp
│   │   │   ├── dsproperty.h
│   │   │   ├── dstorex.h
│   │   │   ├── localtxn.h
│   │   │   ├── makefile
│   │   │   ├── objcmd.h
│   │   │   ├── oledbstore.cpp
│   │   │   ├── oledbstore.h
│   │   │   ├── propbag.cpp
│   │   │   ├── propbag.h
│   │   │   ├── propcmd.cpp
│   │   │   ├── propcmd.h
│   │   │   ├── rowset.cpp
│   │   │   ├── rowset.h
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── iasdb.h
│   │   │   └── setup.h
│   │   ├── netsh/
│   │   │   ├── makefile
│   │   │   ├── netshhelper.cpp
│   │   │   ├── netshhelper.h
│   │   │   └── sources
│   │   ├── setup/
│   │   │   ├── dbhelper/
│   │   │   │   ├── attributes.h
│   │   │   │   ├── basecommand.h
│   │   │   │   ├── basetable.h
│   │   │   │   ├── clients.h
│   │   │   │   ├── defaultprovider.h
│   │   │   │   ├── objects.h
│   │   │   │   ├── profileattributelist.h
│   │   │   │   ├── profiles.h
│   │   │   │   ├── properties.h
│   │   │   │   ├── providers.h
│   │   │   │   ├── radiusattributes.h
│   │   │   │   ├── radiusattributevalues.h
│   │   │   │   ├── realms.h
│   │   │   │   ├── remoteradiusservers.h
│   │   │   │   ├── serviceconfiguration.h
│   │   │   │   └── version.h
│   │   │   ├── attributes.cpp
│   │   │   ├── defaultprovider.cpp
│   │   │   ├── doupgrade.cpp
│   │   │   ├── doupgrade.h
│   │   │   ├── globaldata.cpp
│   │   │   ├── globaldata.h
│   │   │   ├── globaltransaction.cpp
│   │   │   ├── globaltransaction.h
│   │   │   ├── makefile
│   │   │   ├── migratecontent.cpp
│   │   │   ├── migratecontent.h
│   │   │   ├── migratemdb.cpp
│   │   │   ├── migratemdb.h
│   │   │   ├── migrateregistry.cpp
│   │   │   ├── migrateregistry.h
│   │   │   ├── objects.cpp
│   │   │   ├── objectscommand.cpp
│   │   │   ├── policy.cpp
│   │   │   ├── policy.h
│   │   │   ├── profileattributelist.cpp
│   │   │   ├── properties.cpp
│   │   │   ├── providers.cpp
│   │   │   ├── proxyservergroupcollection.cpp
│   │   │   ├── proxyservergroupcollection.h
│   │   │   ├── proxyserverhelper.cpp
│   │   │   ├── proxyserverhelper.h
│   │   │   ├── proxyserversgrouphelper.cpp
│   │   │   ├── proxyserversgrouphelper.h
│   │   │   ├── radiusattributes.cpp
│   │   │   ├── radiusattributevalues.cpp
│   │   │   ├── realms.cpp
│   │   │   ├── serviceconfiguration.cpp
│   │   │   ├── setup.cpp
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── updatemschap.cpp
│   │   │   ├── updatemschap.h
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   └── version.cpp
│   │   └── dirs
│   ├── idl/
│   │   ├── datastore2.idl
│   │   ├── iasads.idl
│   │   ├── iascomp.idl
│   │   ├── iashlpr.idl
│   │   ├── iasmmc.idl
│   │   ├── iaspipe.idl
│   │   ├── iasradius.idl
│   │   ├── iastlb.idl
│   │   ├── makefile
│   │   ├── nap.idl
│   │   ├── napmmc.idl
│   │   ├── regexp.idl
│   │   ├── sdoiaspriv.idl
│   │   └── sources
│   ├── inc/
│   │   ├── dbgtrace.h
│   │   ├── ias.h
│   │   ├── iasapi.h
│   │   ├── iasapix.h
│   │   ├── iasattr.h
│   │   ├── iascompool.h
│   │   ├── iasdebug.h
│   │   ├── iasdefs.h
│   │   ├── iasexceptns.h
│   │   ├── iasinfo.h
│   │   ├── iasplcy.h
│   │   ├── iaspragma.h
│   │   ├── iastrace.h
│   │   ├── iastransport.h
│   │   ├── iasuuid.h
│   │   ├── newop.cpp
│   │   └── vendors.h
│   ├── misc/
│   │   ├── ara/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── br/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── chs/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── cht/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── cs/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── da/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── el/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── en/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── es/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── fi/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── fr/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ger/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── heb/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── hu/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── it/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── jpn/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── kor/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── nl/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── no/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── pl/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── psu/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── pt/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ru/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── sld/
│   │   │   ├── ias_netshell_component_description.htm
│   │   │   ├── ias_netshell{baa4cc2d-0e00-4cb4-b145-7db9e19aa303}.sld
│   │   │   ├── ias_radius_common{51191a26-105f-4fce-b1bc-09bfb3122914}.sld
│   │   │   ├── ias_radius_component_description.htm
│   │   │   ├── ias_radius_server_ui_component_description.htm
│   │   │   ├── ias_radius_server_ui{c129e43a-0dab-45b8-b345-40c821b6a4b8}.sld
│   │   │   ├── ias_radius_server{e60d1c7f-192b-4f02-b4bc-1a1fb4e119ef}.sld
│   │   │   ├── ias_rap_mmc_component_description.htm
│   │   │   ├── ias_rap_mmc{4115506a-d2d5-4022-b723-c0cb4bff93a0}.sld
│   │   │   ├── ias_sdo_component_description.htm
│   │   │   ├── ias_sdo_{5424c0b7-3ca3-494c-bd55-2a7f454a6d87}.sld
│   │   │   ├── ias_snmp_perfmon_component_description.htm
│   │   │   ├── ias_snmp_perfmon{8260fa2c-9631-40f4-bea7-27b12707fbe0}.sld
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── sv/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── tr/
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── usa/
│   │   │   ├── dnarydump.inf
│   │   │   ├── iasdump.inf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── accserv.mib
│   │   ├── authserv.mib
│   │   ├── dirs
│   │   ├── ias.msc
│   │   ├── iasmmc.chm
│   │   ├── iasmmc.hlp
│   │   ├── iasnt4.cat
│   │   ├── makefile.inc
│   │   ├── napmmc.hlp
│   │   ├── sources.inc
│   │   ├── templdnary.mdb
│   │   └── templias.mdb
│   ├── mmc/
│   │   ├── atl25/
│   │   │   └── atlsnap.h
│   │   ├── common/
│   │   │   ├── changenotification.h
│   │   │   ├── cnctdlg.cpp
│   │   │   ├── cnctdlg.h
│   │   │   ├── common.rc
│   │   │   ├── commres.h
│   │   │   ├── cutandpastedataobject.h
│   │   │   ├── dialog.h
│   │   │   ├── dialogwithworkerthread.h
│   │   │   ├── dlgcshlp.cpp
│   │   │   ├── dlgcshlp.h
│   │   │   ├── enumformatetc.cpp
│   │   │   ├── enumformatetc.h
│   │   │   ├── enumtask.h
│   │   │   ├── hlptable.h
│   │   │   ├── mmcutility.cpp
│   │   │   ├── mmcutility.h
│   │   │   ├── nodewithresultchildrenlist.cpp
│   │   │   ├── nodewithresultchildrenlist.h
│   │   │   ├── nodewithscopechildrenlist.cpp
│   │   │   ├── nodewithscopechildrenlist.h
│   │   │   ├── propertypage.h
│   │   │   ├── sdohelperfuncs.cpp
│   │   │   ├── sdohelperfuncs.h
│   │   │   ├── smdebug.h
│   │   │   ├── snapinnode.cpp
│   │   │   └── snapinnode.h
│   │   ├── ias/
│   │   │   ├── about.cpp
│   │   │   ├── about.h
│   │   │   ├── addclientdialog.cpp
│   │   │   ├── addclientdialog.h
│   │   │   ├── addclientwizardpage1.cpp
│   │   │   ├── addclientwizardpage1.h
│   │   │   ├── addclientwizardpage2.cpp
│   │   │   ├── addclientwizardpage2.h
│   │   │   ├── clientnode.cpp
│   │   │   ├── clientnode.h
│   │   │   ├── clientpage1.cpp
│   │   │   ├── clientpage1.h
│   │   │   ├── clientsnode.cpp
│   │   │   ├── clientsnode.h
│   │   │   ├── component.cpp
│   │   │   ├── component.h
│   │   │   ├── componentdata.cpp
│   │   │   ├── componentdata.h
│   │   │   ├── connectiontoserver.cpp
│   │   │   ├── connectiontoserver.h
│   │   │   ├── connecttoserverwizardpage1.cpp
│   │   │   ├── connecttoserverwizardpage1.h
│   │   │   ├── globals.h
│   │   │   ├── helpconstants.h
│   │   │   ├── iashlp.cpp
│   │   │   ├── iashlp.h
│   │   │   ├── iasmgmt.sld
│   │   │   ├── iasmmc.aps
│   │   │   ├── iasmmc.chm
│   │   │   ├── iasmmc.clw
│   │   │   ├── iasmmc.def
│   │   │   ├── iasmmc.dsp
│   │   │   ├── iasmmc.dsw
│   │   │   ├── iasmmc.hlp
│   │   │   ├── iasmmc.ncb
│   │   │   ├── iasmmc.opt
│   │   │   ├── iasmmc.plg
│   │   │   ├── iasmmc.rc
│   │   │   ├── iasmmc.rtf
│   │   │   ├── iasmmcdll.cpp
│   │   │   ├── iasmmcps.def
│   │   │   ├── iasmmcps.mk
│   │   │   ├── iassnapin.rgs
│   │   │   ├── iassnapinimage.ico
│   │   │   ├── iastaskpadbanner.gif
│   │   │   ├── makefile
│   │   │   ├── mmc1.msc
│   │   │   ├── nodeclient.ico
│   │   │   ├── nodeloggingmethod.ico
│   │   │   ├── nodetypeguids.cpp
│   │   │   ├── precompiled.cpp
│   │   │   ├── precompiled.h
│   │   │   ├── propsheetprofile.ico
│   │   │   ├── realmdialog.cpp
│   │   │   ├── realmdialog.h
│   │   │   ├── resolvednsname.cpp
│   │   │   ├── resolvednsname.h
│   │   │   ├── resource.h
│   │   │   ├── scopenodes16.bmp
│   │   │   ├── scopenodes32.bmp
│   │   │   ├── serverenumtask.cpp
│   │   │   ├── serverenumtask.h
│   │   │   ├── servernode.cpp
│   │   │   ├── servernode.h
│   │   │   ├── serverpage1.cpp
│   │   │   ├── serverpage1.h
│   │   │   ├── serverpage2.cpp
│   │   │   ├── serverpage2.h
│   │   │   ├── serverpage3.cpp
│   │   │   ├── serverpage3.h
│   │   │   ├── serverstatus.cpp
│   │   │   ├── serverstatus.h
│   │   │   ├── sources
│   │   │   ├── staticfolder16.bmp
│   │   │   ├── staticfolder32.bmp
│   │   │   ├── staticfolderopen16.bmp
│   │   │   ├── taskclient.bmp
│   │   │   ├── taskclient.gif
│   │   │   ├── taskclientdone.bmp
│   │   │   ├── taskclientdone.gif
│   │   │   ├── taskclientmouseover.bmp
│   │   │   ├── taskclientmouseover.gif
│   │   │   ├── tasklogging.bmp
│   │   │   ├── tasklogging.gif
│   │   │   ├── taskloggingdone.bmp
│   │   │   ├── taskloggingmouseover.bmp
│   │   │   ├── taskloggingmouseover.gif
│   │   │   ├── tasksetupdsacl.bmp
│   │   │   ├── tasksetupdsacl.gif
│   │   │   ├── tasksetupdsaclmouseover.bmp
│   │   │   ├── tasksetupdsaclmouseover.gif
│   │   │   ├── taskstart.bmp
│   │   │   ├── taskstart.gif
│   │   │   ├── taskstartdone.bmp
│   │   │   ├── taskstartdone.gif
│   │   │   ├── taskstartdonemouseover.bmp
│   │   │   ├── taskstartdonemouseover.gif
│   │   │   ├── taskstartmouseover.bmp
│   │   │   ├── taskstartmouseover.gif
│   │   │   ├── toolbarclient1.bmp
│   │   │   ├── toolbarclient2.bmp
│   │   │   ├── toolbarclients.bmp
│   │   │   ├── toolbarloggingmethods.bmp
│   │   │   ├── toolbarmachine.bmp
│   │   │   ├── vendors.cpp
│   │   │   ├── vendors.h
│   │   │   └── wait.bmp
│   │   ├── iasnt4/
│   │   │   ├── iasnt4.exe
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   ├── readme.htm
│   │   │   └── sources
│   │   ├── nap/
│   │   │   ├── about.cpp
│   │   │   ├── about.h
│   │   │   ├── component.cpp
│   │   │   ├── component.h
│   │   │   ├── componentdata.cpp
│   │   │   ├── componentdata.h
│   │   │   ├── condition.cpp
│   │   │   ├── condition.h
│   │   │   ├── condlist.cpp
│   │   │   ├── condlist.h
│   │   │   ├── connectiontoserver.cpp
│   │   │   ├── connectiontoserver.h
│   │   │   ├── eaphlp.cpp
│   │   │   ├── eaphlp.h
│   │   │   ├── enumcondedit.cpp
│   │   │   ├── enumcondedit.h
│   │   │   ├── enumcondition.cpp
│   │   │   ├── enumcondition.h
│   │   │   ├── globals.h
│   │   │   ├── helpconstants.h
│   │   │   ├── iasattributeeditor.cpp
│   │   │   ├── iasattributeeditor.h
│   │   │   ├── iasattributeinfo.cpp
│   │   │   ├── iasattributeinfo.h
│   │   │   ├── iasattrlist.cpp
│   │   │   ├── iasattrlist.h
│   │   │   ├── iasbaseattributeinfo.cpp
│   │   │   ├── iasbaseattributeinfo.h
│   │   │   ├── iasbooleanattributeeditor.cpp
│   │   │   ├── iasbooleanattributeeditor.h
│   │   │   ├── iasbooleaneditorpage.cpp
│   │   │   ├── iasbooleaneditorpage.h
│   │   │   ├── iasenumerableattributeeditor.cpp
│   │   │   ├── iasenumerableattributeeditor.h
│   │   │   ├── iasenumerableattributeinfo.cpp
│   │   │   ├── iasenumerableattributeinfo.h
│   │   │   ├── iasenumerableeditorpage.cpp
│   │   │   ├── iasenumerableeditorpage.h
│   │   │   ├── iashelper.cpp
│   │   │   ├── iashelper.h
│   │   │   ├── iasipattributeeditor.cpp
│   │   │   ├── iasipattributeeditor.h
│   │   │   ├── iasipeditorpage.cpp
│   │   │   ├── iasipeditorpage.h
│   │   │   ├── iasmultivaluedattributeeditor.cpp
│   │   │   ├── iasmultivaluedattributeeditor.h
│   │   │   ├── iasmultivaluededitorpage.cpp
│   │   │   ├── iasmultivaluededitorpage.h
│   │   │   ├── iasstringattributeeditor.cpp
│   │   │   ├── iasstringattributeeditor.h
│   │   │   ├── iasstringeditorpage.cpp
│   │   │   ├── iasstringeditorpage.h
│   │   │   ├── iasvendorspecificattributeeditor.cpp
│   │   │   ├── iasvendorspecificattributeeditor.h
│   │   │   ├── iasvendorspecificeditorpage.cpp
│   │   │   ├── iasvendorspecificeditorpage.h
│   │   │   ├── localfileloggingnode.cpp
│   │   │   ├── localfileloggingnode.h
│   │   │   ├── localfileloggingpage1.cpp
│   │   │   ├── localfileloggingpage1.h
│   │   │   ├── localfileloggingpage2.cpp
│   │   │   ├── localfileloggingpage2.h
│   │   │   ├── locwarndlg.cpp
│   │   │   ├── locwarndlg.h
│   │   │   ├── logabout.cpp
│   │   │   ├── logabout.h
│   │   │   ├── logcomp.cpp
│   │   │   ├── logcomp.h
│   │   │   ├── logcompd.cpp
│   │   │   ├── logcompd.h
│   │   │   ├── loggingmethodsnode.cpp
│   │   │   ├── loggingmethodsnode.h
│   │   │   ├── logmacnd.cpp
│   │   │   ├── logmacnd.h
│   │   │   ├── machineenumtask.cpp
│   │   │   ├── machineenumtask.h
│   │   │   ├── machinenode.cpp
│   │   │   ├── machinenode.h
│   │   │   ├── makefile
│   │   │   ├── matchcondedit.cpp
│   │   │   ├── matchcondedit.h
│   │   │   ├── matchcondition.cpp
│   │   │   ├── matchcondition.h
│   │   │   ├── meritnode.h
│   │   │   ├── mmc1.msc
│   │   │   ├── naphlp.cpp
│   │   │   ├── naphlp.h
│   │   │   ├── napmmc.aps
│   │   │   ├── napmmc.chm
│   │   │   ├── napmmc.def
│   │   │   ├── napmmc.hlp
│   │   │   ├── napmmc.rc
│   │   │   ├── napmmc.rtf
│   │   │   ├── napmmcdll.cpp
│   │   │   ├── napmmcps.def
│   │   │   ├── napmmcps.mk
│   │   │   ├── napsnapin.rgs
│   │   │   ├── napsnapinimage.ico
│   │   │   ├── naputil.cpp
│   │   │   ├── naputil.h
│   │   │   ├── napwarning.ico
│   │   │   ├── newnapmmc.aps
│   │   │   ├── nodeloggingmethod.ico
│   │   │   ├── nodepolicy.ico
│   │   │   ├── nodetypeguids.cpp
│   │   │   ├── nodetypeguids.h
│   │   │   ├── ntauto.bmp
│   │   │   ├── ntbanner.gif
│   │   │   ├── ntgcond.cpp
│   │   │   ├── ntgcond.h
│   │   │   ├── ntgroups.cpp
│   │   │   ├── ntgroups.h
│   │   │   ├── ownthreaddialog.h
│   │   │   ├── policiesnode.cpp
│   │   │   ├── policiesnode.h
│   │   │   ├── policiespage1.cpp
│   │   │   ├── policiespage1.h
│   │   │   ├── policiespage2.cpp
│   │   │   ├── policiespage2.h
│   │   │   ├── policylocdlg.cpp
│   │   │   ├── policylocdlg.h
│   │   │   ├── policynode.cpp
│   │   │   ├── policynode.h
│   │   │   ├── policypage1.cpp
│   │   │   ├── policypage1.h
│   │   │   ├── precompiled.cpp
│   │   │   ├── precompiled.h
│   │   │   ├── propsheetprofile.ico
│   │   │   ├── rapwiz.cpp
│   │   │   ├── rapwiz.h
│   │   │   ├── rapwz_allow.cpp
│   │   │   ├── rapwz_allow.h
│   │   │   ├── rapwz_cond.cpp
│   │   │   ├── rapwz_cond.h
│   │   │   ├── rapwz_name.cpp
│   │   │   ├── rapwz_name.h
│   │   │   ├── rapwz_profile.cpp
│   │   │   ├── rapwz_profile.h
│   │   │   ├── rasprof.h
│   │   │   ├── resource.h
│   │   │   ├── resource.hm
│   │   │   ├── rtradvise.cpp
│   │   │   ├── rtradvise.h
│   │   │   ├── safearray.h
│   │   │   ├── scopenodes16.bmp
│   │   │   ├── scopenodes32.bmp
│   │   │   ├── selcondattr.cpp
│   │   │   ├── selcondattr.h
│   │   │   ├── sources
│   │   │   ├── taskdefinenap.bmp
│   │   │   ├── taskdefinenap.gif
│   │   │   ├── taskdefinenapdone.bmp
│   │   │   ├── taskdefinenapmouseover.gif
│   │   │   ├── textmap.cpp
│   │   │   ├── textmap.h
│   │   │   ├── textsid.cpp
│   │   │   ├── textsid.h
│   │   │   ├── timeofday.cpp
│   │   │   ├── timeofday.h
│   │   │   ├── todcondition.cpp
│   │   │   ├── todcondition.h
│   │   │   ├── toolbar1.bmp
│   │   │   ├── toolbarloggingmethods.bmp
│   │   │   ├── toolbarmachine.bmp
│   │   │   ├── toolbarpolicies.bmp
│   │   │   ├── tregkey.cpp
│   │   │   ├── tregkey.h
│   │   │   ├── vendors.cpp
│   │   │   ├── vendors.h
│   │   │   ├── wzbanner.bmp
│   │   │   └── wzwater.bmp
│   │   ├── proxy/
│   │   │   ├── connection_req_policy_banner.bmp
│   │   │   ├── connection_req_policy_water.bmp
│   │   │   ├── grouppage.cpp
│   │   │   ├── grouppage.h
│   │   │   ├── groupwiz.cpp
│   │   │   ├── groupwiz.h
│   │   │   ├── makefile
│   │   │   ├── objvec.h
│   │   │   ├── policypage.cpp
│   │   │   ├── policypage.h
│   │   │   ├── policywiz.cpp
│   │   │   ├── policywiz.h
│   │   │   ├── profileprop.cpp
│   │   │   ├── profileprop.h
│   │   │   ├── proxy.rc
│   │   │   ├── proxy.rgs
│   │   │   ├── proxyext.cpp
│   │   │   ├── proxyext.h
│   │   │   ├── proxyicon16.bmp
│   │   │   ├── proxyicon32.bmp
│   │   │   ├── proxynode.cpp
│   │   │   ├── proxynode.h
│   │   │   ├── proxypch.h
│   │   │   ├── proxypolicies.cpp
│   │   │   ├── proxypolicies.h
│   │   │   ├── proxyres.h
│   │   │   ├── remote_radius_srvr_banner.bmp
│   │   │   ├── remote_radius_srvr_water.bmp
│   │   │   ├── resolver.cpp
│   │   │   ├── resolver.h
│   │   │   ├── sdonode.cpp
│   │   │   ├── sdonode.h
│   │   │   ├── sdowrap.cpp
│   │   │   ├── sdowrap.h
│   │   │   ├── servergroups.cpp
│   │   │   ├── servergroups.h
│   │   │   ├── serverprop.cpp
│   │   │   ├── serverprop.h
│   │   │   ├── snapwork.cpp
│   │   │   ├── snapwork.h
│   │   │   ├── sort.bmp
│   │   │   └── sources
│   │   └── dirs
│   ├── policy/
│   │   ├── dll_bld/
│   │   │   ├── filter.cpp
│   │   │   ├── filter.h
│   │   │   ├── iasattr.cpp
│   │   │   ├── iaspolcy.cpp
│   │   │   ├── iaspolcy.def
│   │   │   ├── iaspolcy.rc
│   │   │   ├── iaspolcy.rgs
│   │   │   ├── makefile
│   │   │   ├── pipeline.cpp
│   │   │   ├── pipeline.h
│   │   │   ├── polcypch.h
│   │   │   ├── request.cpp
│   │   │   ├── request.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stage.cpp
│   │   │   └── stage.h
│   │   ├── inc/
│   │   │   ├── attribute.h
│   │   │   ├── policydbg.h
│   │   │   ├── request.h
│   │   │   └── resource.h
│   │   ├── src/
│   │   │   ├── attribute.cpp
│   │   │   ├── makefile
│   │   │   ├── objs
│   │   │   ├── request.cpp
│   │   │   └── sources
│   │   └── dirs
│   ├── protocol/
│   │   ├── proxy/
│   │   │   ├── attrdnry.cpp
│   │   │   ├── attrdnry.h
│   │   │   ├── attridx.cpp
│   │   │   ├── attridx.h
│   │   │   ├── counters.cpp
│   │   │   ├── counters.h
│   │   │   ├── dsobj.cpp
│   │   │   ├── dsobj.h
│   │   │   ├── iascache.cpp
│   │   │   ├── iascache.h
│   │   │   ├── iasobj.h
│   │   │   ├── iaswin32.h
│   │   │   ├── makefile
│   │   │   ├── proxy.cpp
│   │   │   ├── proxy.h
│   │   │   ├── proxypch.h
│   │   │   ├── radpack.cpp
│   │   │   ├── radpack.h
│   │   │   ├── radproxy.cpp
│   │   │   ├── radproxy.h
│   │   │   ├── radproxyp.cpp
│   │   │   ├── radproxyp.h
│   │   │   ├── radshare.h
│   │   │   ├── rwlock.cpp
│   │   │   ├── sources
│   │   │   ├── timerq.cpp
│   │   │   ├── timerq.h
│   │   │   ├── translate.cpp
│   │   │   ├── translate.h
│   │   │   ├── udpsock.cpp
│   │   │   └── udpsock.h
│   │   ├── radius/
│   │   │   ├── client.cpp
│   │   │   ├── client.h
│   │   │   ├── clients.cpp
│   │   │   ├── clients.h
│   │   │   ├── clientstrie.cpp
│   │   │   ├── clientstrie.h
│   │   │   ├── controller.cpp
│   │   │   ├── controller.h
│   │   │   ├── dbgtrace.h
│   │   │   ├── dictionary.cpp
│   │   │   ├── dictionary.h
│   │   │   ├── hash.cpp
│   │   │   ├── hash.h
│   │   │   ├── hashhmac.cpp
│   │   │   ├── hashhmac.h
│   │   │   ├── hashmd5.cpp
│   │   │   ├── hashmd5.h
│   │   │   ├── iasradius.cpp
│   │   │   ├── iasradius.def
│   │   │   ├── iasradius.rc
│   │   │   ├── iasradius.rgs
│   │   │   ├── logresult.cpp
│   │   │   ├── logresult.h
│   │   │   ├── makefile
│   │   │   ├── packetio.cpp
│   │   │   ├── packetio.h
│   │   │   ├── packetradius.cpp
│   │   │   ├── packetradius.h
│   │   │   ├── packetreceiver.cpp
│   │   │   ├── packetreceiver.h
│   │   │   ├── packetsender.cpp
│   │   │   ├── packetsender.h
│   │   │   ├── portparser.h
│   │   │   ├── ports.cpp
│   │   │   ├── ports.h
│   │   │   ├── portscoll.cpp
│   │   │   ├── portscoll.h
│   │   │   ├── preprocessor.cpp
│   │   │   ├── preprocessor.h
│   │   │   ├── prevalidator.cpp
│   │   │   ├── prevalidator.h
│   │   │   ├── procaccess.cpp
│   │   │   ├── procaccess.h
│   │   │   ├── procacct.cpp
│   │   │   ├── procacct.h
│   │   │   ├── processor.cpp
│   │   │   ├── processor.h
│   │   │   ├── procresponse.cpp
│   │   │   ├── procresponse.h
│   │   │   ├── proxyinfo.cpp
│   │   │   ├── proxyinfo.h
│   │   │   ├── proxystate.cpp
│   │   │   ├── proxystate.h
│   │   │   ├── radcommon.cpp
│   │   │   ├── radcommon.h
│   │   │   ├── radpkt.h
│   │   │   ├── radutil.cpp
│   │   │   ├── radutil.h
│   │   │   ├── recvfrompipe.cpp
│   │   │   ├── recvfrompipe.h
│   │   │   ├── reportevent.cpp
│   │   │   ├── reportevent.h
│   │   │   ├── resource.h
│   │   │   ├── rwlock.h
│   │   │   ├── sendtopipe.cpp
│   │   │   ├── sendtopipe.h
│   │   │   ├── sockevt.cpp
│   │   │   ├── sockevt.h
│   │   │   ├── sources
│   │   │   ├── tunnelpassword.cpp
│   │   │   ├── tunnelpassword.h
│   │   │   ├── valaccess.cpp
│   │   │   ├── valaccess.h
│   │   │   ├── valacct.cpp
│   │   │   ├── valacct.h
│   │   │   ├── valattrib.cpp
│   │   │   ├── valattrib.h
│   │   │   ├── validator.cpp
│   │   │   ├── validator.h
│   │   │   ├── valproxy.cpp
│   │   │   ├── valproxy.h
│   │   │   ├── vsadnary.cpp
│   │   │   ├── vsadnary.h
│   │   │   ├── vsafilter.cpp
│   │   │   ├── vsafilter.h
│   │   │   ├── vsasink.cpp
│   │   │   └── vsasink.h
│   │   └── dirs
│   ├── providers/
│   │   ├── accounting/
│   │   │   ├── account.cpp
│   │   │   ├── account.h
│   │   │   ├── classattr.cpp
│   │   │   ├── classattr.h
│   │   │   ├── formbuf.cpp
│   │   │   ├── formbuf.h
│   │   │   ├── iasacct.cpp
│   │   │   ├── iasacct.def
│   │   │   ├── iasacct.rc
│   │   │   ├── logfile.cpp
│   │   │   ├── logfile.h
│   │   │   ├── logschema.cpp
│   │   │   ├── logschema.h
│   │   │   ├── makefile
│   │   │   ├── outbuf.cpp
│   │   │   ├── outbuf.h
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── nap/
│   │   │   ├── cond/
│   │   │   │   ├── condition.cpp
│   │   │   │   ├── condition.h
│   │   │   │   ├── makefile
│   │   │   │   ├── match.cpp
│   │   │   │   ├── match.h
│   │   │   │   ├── ntgroups.cpp
│   │   │   │   ├── ntgroups.h
│   │   │   │   ├── sources
│   │   │   │   ├── textmap.cpp
│   │   │   │   ├── textmap.h
│   │   │   │   ├── textsid.cpp
│   │   │   │   ├── textsid.h
│   │   │   │   ├── timeofday.cpp
│   │   │   │   └── timeofday.h
│   │   │   ├── dll/
│   │   │   │   ├── action.cpp
│   │   │   │   ├── action.h
│   │   │   │   ├── enforcer.cpp
│   │   │   │   ├── enforcer.h
│   │   │   │   ├── iasnap.cpp
│   │   │   │   ├── iasnap.def
│   │   │   │   ├── iasnap.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── policylist.cpp
│   │   │   │   ├── policylist.h
│   │   │   │   ├── realm.cpp
│   │   │   │   ├── realm.h
│   │   │   │   ├── sortedsdocollection.cpp
│   │   │   │   ├── sortedsdocollection.h
│   │   │   │   ├── sources
│   │   │   │   ├── userr.cpp
│   │   │   │   └── userr.h
│   │   │   ├── flex/
│   │   │   │   ├── exprbuilder.h
│   │   │   │   ├── factory.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── xprparse.cpp
│   │   │   ├── inc/
│   │   │   │   ├── factory.h
│   │   │   │   └── xprparse.h
│   │   │   ├── regex/
│   │   │   │   ├── fa.cxx
│   │   │   │   ├── fa.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── state.cxx
│   │   │   │   ├── state.hxx
│   │   │   │   ├── stateset.cxx
│   │   │   │   ├── stateset.hxx
│   │   │   │   ├── xlatchar.cxx
│   │   │   │   ├── xlatchar.hxx
│   │   │   │   ├── xlatstat.cxx
│   │   │   │   └── xlatstat.hxx
│   │   │   ├── tree/
│   │   │   │   ├── buildtree.cpp
│   │   │   │   ├── buildtree.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── tokens.h
│   │   │   └── dirs
│   │   ├── ntuser/
│   │   │   ├── auth/
│   │   │   │   ├── acctinfo.cpp
│   │   │   │   ├── acctinfo.h
│   │   │   │   ├── authbase.cpp
│   │   │   │   ├── authbase.h
│   │   │   │   ├── blob.cpp
│   │   │   │   ├── blob.h
│   │   │   │   ├── changepwd.cpp
│   │   │   │   ├── changepwd.h
│   │   │   │   ├── lockkey.cpp
│   │   │   │   ├── lockkey.h
│   │   │   │   ├── lockout.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mschaperror.cpp
│   │   │   │   ├── mschaperror.h
│   │   │   │   ├── ntsamauth.cpp
│   │   │   │   ├── ntsamauth.h
│   │   │   │   ├── ntsamuser.cpp
│   │   │   │   ├── ntsamuser.h
│   │   │   │   └── sources
│   │   │   ├── basecamp/
│   │   │   │   ├── basecamp.cpp
│   │   │   │   ├── basecamp.h
│   │   │   │   ├── extension.cpp
│   │   │   │   ├── extension.h
│   │   │   │   ├── hosts.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dll/
│   │   │   │   ├── iassam.cpp
│   │   │   │   ├── iassam.def
│   │   │   │   ├── iassam.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── samutil.cpp
│   │   │   │   └── sources
│   │   │   ├── eap/
│   │   │   │   ├── eap.cpp
│   │   │   │   ├── eap.h
│   │   │   │   ├── eapdnary.cpp
│   │   │   │   ├── eapdnary.h
│   │   │   │   ├── eapfsm.cpp
│   │   │   │   ├── eapfsm.h
│   │   │   │   ├── eapsession.cpp
│   │   │   │   ├── eapsession.h
│   │   │   │   ├── eapsessiontable.cpp
│   │   │   │   ├── eapsessiontable.h
│   │   │   │   ├── eapstate.cpp
│   │   │   │   ├── eapstate.h
│   │   │   │   ├── eaptype.cpp
│   │   │   │   ├── eaptype.h
│   │   │   │   ├── eaptypes.cpp
│   │   │   │   ├── eaptypes.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── iaslsa.h
│   │   │   │   ├── iasntds.h
│   │   │   │   ├── iasparms.h
│   │   │   │   ├── lockout.h
│   │   │   │   └── samutil.h
│   │   │   ├── ldap/
│   │   │   │   ├── iasntds.cpp
│   │   │   │   ├── ldapcache.cpp
│   │   │   │   ├── ldapcache.h
│   │   │   │   ├── ldapcxn.cpp
│   │   │   │   ├── ldapcxn.h
│   │   │   │   ├── ldapsrv.cpp
│   │   │   │   ├── ldapsrv.h
│   │   │   │   ├── makefile
│   │   │   │   ├── ntcache.cpp
│   │   │   │   ├── ntcache.h
│   │   │   │   ├── ntdomain.cpp
│   │   │   │   ├── ntdomain.h
│   │   │   │   ├── pollseg.cpp
│   │   │   │   ├── pollseg.h
│   │   │   │   └── sources
│   │   │   ├── lsa/
│   │   │   │   ├── dyninfo.c
│   │   │   │   ├── dyninfo.h
│   │   │   │   ├── ezlogon.c
│   │   │   │   ├── ezlogon.h
│   │   │   │   ├── ezsam.c
│   │   │   │   ├── ezsam.h
│   │   │   │   ├── iaslsa.c
│   │   │   │   ├── iasparms.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── statinfo.c
│   │   │   │   └── statinfo.h
│   │   │   ├── names/
│   │   │   │   ├── cracker.cpp
│   │   │   │   ├── cracker.h
│   │   │   │   ├── makefile
│   │   │   │   ├── ntsamnames.cpp
│   │   │   │   ├── ntsamnames.h
│   │   │   │   └── sources
│   │   │   ├── peruser/
│   │   │   │   ├── ldapdnary.cpp
│   │   │   │   ├── ldapdnary.h
│   │   │   │   ├── makefile
│   │   │   │   ├── netuser.cpp
│   │   │   │   ├── netuser.h
│   │   │   │   ├── ntdsuser.cpp
│   │   │   │   ├── ntdsuser.h
│   │   │   │   ├── ntsamperuser.cpp
│   │   │   │   ├── ntsamperuser.h
│   │   │   │   ├── rasuser.cpp
│   │   │   │   ├── rasuser.h
│   │   │   │   ├── sources
│   │   │   │   ├── userschema.cpp
│   │   │   │   └── userschema.h
│   │   │   └── dirs
│   │   └── dirs
│   ├── rasserver/
│   │   ├── crascom.cpp
│   │   ├── crascom.h
│   │   ├── iashlpr.def
│   │   ├── iashlpr.rc
│   │   ├── iashlpr.rgs
│   │   ├── makefile
│   │   ├── rascominclude.h
│   │   ├── rascommain.cpp
│   │   ├── rascompch.cpp
│   │   ├── resource.h
│   │   └── sources
│   ├── sdo/
│   │   ├── datastore2/
│   │   │   ├── adsi/
│   │   │   │   ├── adsstore.cpp
│   │   │   │   ├── adsstore.h
│   │   │   │   ├── dsenum.cpp
│   │   │   │   ├── dsenum.h
│   │   │   │   ├── dsobject.cpp
│   │   │   │   ├── dsobject.h
│   │   │   │   ├── iasads.cpp
│   │   │   │   ├── iasads.def
│   │   │   │   ├── iasads.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── downlevel.h
│   │   │   │   ├── dsproperty.h
│   │   │   │   ├── dstorex.h
│   │   │   │   └── resource.h
│   │   │   ├── net/
│   │   │   │   ├── downlevel.cpp
│   │   │   │   ├── iasnet.cpp
│   │   │   │   ├── iasnet.def
│   │   │   │   ├── iasnet.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── netroot.cpp
│   │   │   │   ├── netroot.h
│   │   │   │   ├── netserver.cpp
│   │   │   │   ├── netserver.h
│   │   │   │   ├── netstore.cpp
│   │   │   │   ├── netstore.h
│   │   │   │   ├── netuser.cpp
│   │   │   │   ├── netuser.h
│   │   │   │   ├── netutil.h
│   │   │   │   ├── rasuser.cpp
│   │   │   │   ├── rasuser.h
│   │   │   │   └── sources
│   │   │   ├── oledb/
│   │   │   │   ├── bind.cpp
│   │   │   │   ├── bind.h
│   │   │   │   ├── blank.mdb
│   │   │   │   ├── cmdbase.cpp
│   │   │   │   ├── cmdbase.h
│   │   │   │   ├── dsenum.cpp
│   │   │   │   ├── dsenum.h
│   │   │   │   ├── dsobject.cpp
│   │   │   │   ├── dsobject.h
│   │   │   │   ├── hexbstr.cpp
│   │   │   │   ├── hexbstr.h
│   │   │   │   ├── iasoledb.cpp
│   │   │   │   ├── iasoledb.def
│   │   │   │   ├── iasoledb.idl
│   │   │   │   ├── iasoledb.rc
│   │   │   │   ├── localtxn.h
│   │   │   │   ├── makefile
│   │   │   │   ├── objcmd.h
│   │   │   │   ├── oledbstore.cpp
│   │   │   │   ├── oledbstore.h
│   │   │   │   ├── propbag.cpp
│   │   │   │   ├── propbag.h
│   │   │   │   ├── propcmd.cpp
│   │   │   │   ├── propcmd.h
│   │   │   │   ├── rowset.cpp
│   │   │   │   ├── rowset.h
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── sdoias/
│   │   │   ├── attrdef.cpp
│   │   │   ├── attrdef.h
│   │   │   ├── convertvsa.cpp
│   │   │   ├── dsconnection.cpp
│   │   │   ├── dsconnection.h
│   │   │   ├── dspath.h
│   │   │   ├── iassdo.def
│   │   │   ├── infohelper.cpp
│   │   │   ├── infohelper.h
│   │   │   ├── makefile
│   │   │   ├── regkeys.h
│   │   │   ├── resource.h
│   │   │   ├── sdo.cpp
│   │   │   ├── sdo.h
│   │   │   ├── sdoattribute.cpp
│   │   │   ├── sdoattribute.h
│   │   │   ├── sdobasedefs.h
│   │   │   ├── sdoclient.cpp
│   │   │   ├── sdoclient.h
│   │   │   ├── sdocollection.cpp
│   │   │   ├── sdocollection.h
│   │   │   ├── sdocomponent.cpp
│   │   │   ├── sdocomponent.h
│   │   │   ├── sdocomponentfactory.cpp
│   │   │   ├── sdocomponentfactory.h
│   │   │   ├── sdocomponentmgr.cpp
│   │   │   ├── sdocomponentmgr.h
│   │   │   ├── sdocondition.cpp
│   │   │   ├── sdocondition.h
│   │   │   ├── sdocoremgr.cpp
│   │   │   ├── sdocoremgr.h
│   │   │   ├── sdodictionary.cpp
│   │   │   ├── sdodictionary.h
│   │   │   ├── sdofactory.cpp
│   │   │   ├── sdofactory.h
│   │   │   ├── sdohelperfuncs.cpp
│   │   │   ├── sdohelperfuncs.h
│   │   │   ├── sdoias.cpp
│   │   │   ├── sdoias.rc
│   │   │   ├── sdomachine.cpp
│   │   │   ├── sdomachine.h
│   │   │   ├── sdomachine.rgs
│   │   │   ├── sdopipemgr.cpp
│   │   │   ├── sdopipemgr.h
│   │   │   ├── sdopolicy.cpp
│   │   │   ├── sdopolicy.h
│   │   │   ├── sdoprofile.cpp
│   │   │   ├── sdoprofile.h
│   │   │   ├── sdoproperty.cpp
│   │   │   ├── sdoproperty.h
│   │   │   ├── sdoschema.cpp
│   │   │   ├── sdoschema.h
│   │   │   ├── sdoservergroup.cpp
│   │   │   ├── sdoservergroup.h
│   │   │   ├── sdoserverinfo.cpp
│   │   │   ├── sdoserverinfo.h
│   │   │   ├── sdoservice.cpp
│   │   │   ├── sdoservice.h
│   │   │   ├── sdoservice.rgs
│   │   │   ├── sdoserviceias.cpp
│   │   │   ├── sdoserviceias.h
│   │   │   ├── sdouser.cpp
│   │   │   ├── sdouser.h
│   │   │   ├── sdovendor.h
│   │   │   ├── sources
│   │   │   ├── statreg.cpp
│   │   │   ├── statreg.h
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   └── dirs
│   ├── services/
│   │   ├── auditor/
│   │   │   ├── auditchannel.cpp
│   │   │   ├── auditchannel.h
│   │   │   ├── auditor.cpp
│   │   │   ├── auditor.h
│   │   │   ├── countermap.h
│   │   │   ├── infobase.cpp
│   │   │   ├── infobase.h
│   │   │   ├── infoshare.cpp
│   │   │   ├── infoshare.h
│   │   │   ├── makefile
│   │   │   ├── nteventlog.cpp
│   │   │   ├── nteventlog.h
│   │   │   ├── objs
│   │   │   └── sources
│   │   ├── dictionary/
│   │   │   ├── datasource.cpp
│   │   │   ├── datasource.h
│   │   │   ├── dictionary.cpp
│   │   │   ├── dictionary.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dll_bld/
│   │   │   ├── iasapi.cpp
│   │   │   ├── iascom.rgs
│   │   │   ├── iascore.cpp
│   │   │   ├── iascore.def
│   │   │   ├── iascore.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── attrcvt.h
│   │   │   ├── autohdl.h
│   │   │   ├── bitvec.h
│   │   │   ├── explicitlink.h
│   │   │   ├── guard.h
│   │   │   ├── hashmap.h
│   │   │   ├── hashtbl.h
│   │   │   ├── iascore.h
│   │   │   ├── iastl.h
│   │   │   ├── iastlutl.h
│   │   │   ├── iasutf8.h
│   │   │   ├── iasutil.h
│   │   │   ├── mempool.h
│   │   │   ├── nocopy.h
│   │   │   ├── parser.h
│   │   │   ├── perimeter.h
│   │   │   ├── portparser.h
│   │   │   ├── propset.h
│   │   │   ├── regex.h
│   │   │   ├── resource.h
│   │   │   └── varvec.h
│   │   ├── msgtbl/
│   │   │   ├── iasevent.mc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── thrdpool/
│   │   │   ├── dispatcher.cpp
│   │   │   ├── dispatcher.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── timer.h
│   │   ├── util/
│   │   │   ├── attrcvt.cpp
│   │   │   ├── iastl.cpp
│   │   │   ├── iastlimp.cpp
│   │   │   ├── iastrace.c
│   │   │   ├── iasutf8.c
│   │   │   ├── iasutil.cpp
│   │   │   ├── inet.c
│   │   │   ├── inet_addra.c
│   │   │   ├── inet_addrw.c
│   │   │   ├── makefile
│   │   │   ├── perimeter.cpp
│   │   │   ├── portparser.cpp
│   │   │   ├── regex.cpp
│   │   │   ├── sources
│   │   │   └── tracex.cpp
│   │   └── dirs
│   ├── system/
│   │   ├── ias/
│   │   │   ├── ias.cpp
│   │   │   ├── ias.def
│   │   │   ├── ias.rc
│   │   │   ├── iascontrol.cpp
│   │   │   ├── iascontrol.h
│   │   │   ├── iasdirectory.cpp
│   │   │   ├── iasdirectory.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── perfmon/
│   │   │   ├── acctmib.cpp
│   │   │   ├── acctmib.h
│   │   │   ├── authmib.cpp
│   │   │   ├── authmib.h
│   │   │   ├── iasperf.cpp
│   │   │   ├── iasperf.def
│   │   │   ├── iasperf.h
│   │   │   ├── iasperf.ini
│   │   │   ├── iasperf.rc
│   │   │   ├── iassnmp.cpp
│   │   │   ├── makefile
│   │   │   ├── perflib.cpp
│   │   │   ├── perflib.h
│   │   │   ├── resource.h
│   │   │   ├── schema.cpp
│   │   │   ├── snmpoid.cpp
│   │   │   ├── snmpoid.h
│   │   │   ├── snmputil.cpp
│   │   │   ├── snmputil.h
│   │   │   ├── sources
│   │   │   ├── stats.cpp
│   │   │   └── stats.h
│   │   └── dirs
│   ├── uuid/
│   │   ├── iasuuid.cpp
│   │   ├── makefile
│   │   └── sources
│   ├── dirs
│   └── sources.inc
├── inc/
│   ├── arapio.h
│   ├── arpinfo.h
│   ├── atmarpif.h
│   ├── beacon.h
│   ├── cmdefs.h
│   ├── cpolstor.h
│   ├── cxport.h
│   ├── ddipmcst.h
│   ├── ddwanarp.h
│   ├── dhcpupg.h
│   ├── dialinusr.h
│   ├── dsacsuse.h
│   ├── iasext.h
│   ├── icmp.h
│   ├── icmp6.h
│   ├── icmpif.h
│   ├── intrface.h
│   ├── ip.h
│   ├── ipcmp.h
│   ├── ipfilter.h
│   ├── iphlpint.h
│   ├── iphlpstk.h
│   ├── ipnat.h
│   ├── iprtinfo.h
│   ├── ipsec.h
│   ├── ipsecshr.h
│   ├── ipxfltdf.h
│   ├── ipxfwd.h
│   ├── ipxfwtbl.h
│   ├── isnipx.h
│   ├── laneinfo.h
│   ├── llip6if.h
│   ├── llipif.h
│   ├── mprapip.h
│   ├── nbfconst.h
│   ├── nbfhdrs.h
│   ├── ndisprv.h
│   ├── ndpif.h
│   ├── netwarn.h
│   ├── nic1394.h
│   ├── nlasvc.h
│   ├── nls.h
│   ├── ntstapi.h
│   ├── nuiouser.h
│   ├── oakdefs.h
│   ├── pnpuverp.h
│   ├── polguids.h
│   ├── poll.h
│   ├── pxdebug.h
│   ├── pxuser.h
│   ├── rasapip.h
│   ├── rasfmsub.h
│   ├── snmpexts.h
│   ├── snmputil.h
│   ├── stropts.h
│   ├── tcpsvcs.h
│   ├── tunuser.h
│   ├── unimdmp.h
│   ├── unixapis.h
│   ├── unixapis.mc
│   ├── winipsec.h
│   ├── winscnst.h
│   ├── wlbsconfig.h
│   ├── wlbsctrl.h
│   ├── wlbsparm.h
│   ├── wscntl.h
│   ├── wzcmon.h
│   └── wzcsapi.h
├── ipsec/
│   ├── componentdef/
│   │   ├── ipsec_services_{37b46ce9-fe38-48af-8918-bbd7891c7d56}.htm
│   │   ├── ipsec_services_{37b46ce9-fe38-48af-8918-bbd7891c7d56}.sld
│   │   ├── ipsec_tools_and_ui_{43af13fb-3cff-412d-b24e-c586d37dbb77}.sld
│   │   ├── makefile
│   │   ├── primitive___secur32.dll_{eec2cd2c-f47e-4811-9772-fafad7213953}.sld
│   │   └── sources
│   ├── inc/
│   │   ├── oakdll.h
│   │   ├── policycf.h
│   │   ├── polstore2.h
│   │   └── polstructs.h
│   ├── ipseccmd/
│   │   ├── externs.h
│   │   ├── globals.cpp
│   │   ├── guidgen.cpp
│   │   ├── ipseccmd.cpp
│   │   ├── ipseccmd.h
│   │   ├── ipseccmd.rc
│   │   ├── makefile
│   │   ├── overview.txt
│   │   ├── pol2stor.cpp
│   │   ├── pol2stor.h
│   │   ├── print.cpp
│   │   ├── print.h
│   │   ├── query.cpp
│   │   ├── query.h
│   │   ├── readme.doc
│   │   ├── readme.txt
│   │   ├── sources
│   │   ├── spdutil.cpp
│   │   ├── t2pmsgs.mc
│   │   ├── tests.bat
│   │   ├── text2pol.cpp
│   │   ├── text2pol.h
│   │   ├── text2spd.cpp
│   │   ├── usage.txt
│   │   ├── usepa.cpp
│   │   └── usepa.h
│   ├── ipsecshr/
│   │   ├── ikeutils.c
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── template.c
│   │   └── utils.c
│   ├── pastore/
│   │   ├── dsstore.c
│   │   ├── dsstore.h
│   │   ├── freeobj.c
│   │   ├── ldaputil.c
│   │   ├── ldaputil.h
│   │   ├── makefile
│   │   ├── memory.c
│   │   ├── memory.h
│   │   ├── persist.c
│   │   ├── persist.h
│   │   ├── precomp.h
│   │   ├── procrule.c
│   │   ├── procrule.h
│   │   ├── regstore.c
│   │   ├── regstore.h
│   │   ├── sources
│   │   ├── structs.h
│   │   ├── utils.c
│   │   └── utils.h
│   ├── polstore/
│   │   ├── api.c
│   │   ├── connui.c
│   │   ├── connui.h
│   │   ├── dllsvr.c
│   │   ├── dllsvr.h
│   │   ├── export.c
│   │   ├── export.h
│   │   ├── filters-d.c
│   │   ├── filters-d.h
│   │   ├── filters-f.c
│   │   ├── filters-f.h
│   │   ├── filters-r.c
│   │   ├── filters-r.h
│   │   ├── import.c
│   │   ├── import.h
│   │   ├── init.c
│   │   ├── isakmp-d.c
│   │   ├── isakmp-d.h
│   │   ├── isakmp-f.c
│   │   ├── isakmp-f.h
│   │   ├── isakmp-r.c
│   │   ├── isakmp-r.h
│   │   ├── ldaputils.c
│   │   ├── makefile
│   │   ├── memory.c
│   │   ├── negpols-d.c
│   │   ├── negpols-d.h
│   │   ├── negpols-f.c
│   │   ├── negpols-f.h
│   │   ├── negpols-r.c
│   │   ├── negpols-r.h
│   │   ├── policy-d.c
│   │   ├── policy-d.h
│   │   ├── policy-f.c
│   │   ├── policy-f.h
│   │   ├── policy-r.c
│   │   ├── policy-r.h
│   │   ├── polstmsg.mc
│   │   ├── polstore.def
│   │   ├── polstore.rc
│   │   ├── precomp.h
│   │   ├── refer-d.c
│   │   ├── refer-d.h
│   │   ├── refer-r.c
│   │   ├── refer-r.h
│   │   ├── reginit.c
│   │   ├── reginit.h
│   │   ├── restore-r.c
│   │   ├── restore-r.h
│   │   ├── rules-d.c
│   │   ├── rules-d.h
│   │   ├── rules-f.c
│   │   ├── rules-f.h
│   │   ├── rules-r.c
│   │   ├── rules-r.h
│   │   ├── sources
│   │   ├── update-d.c
│   │   ├── update-d.h
│   │   ├── update-r.c
│   │   ├── update-r.h
│   │   ├── validate.c
│   │   └── validate.h
│   ├── spd/
│   │   ├── client/
│   │   │   ├── bind.c
│   │   │   ├── client.c
│   │   │   ├── client.h
│   │   │   ├── externs.h
│   │   │   ├── globals.c
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── midluser.c
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── spd_c_stub.c
│   │   │   ├── utils.c
│   │   │   ├── utils.h
│   │   │   ├── winipsec.c
│   │   │   ├── winipsec.def
│   │   │   └── winipsec.rc
│   │   ├── idl/
│   │   │   ├── import.h
│   │   │   ├── import.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── spd.idl
│   │   │   ├── spdcli.acf
│   │   │   └── spdsrv.acf
│   │   ├── server/
│   │   │   ├── address.c
│   │   │   ├── address.h
│   │   │   ├── audit.c
│   │   │   ├── audit.h
│   │   │   ├── driver.c
│   │   │   ├── driver.h
│   │   │   ├── externs.h
│   │   │   ├── globals.c
│   │   │   ├── ikerpc.c
│   │   │   ├── init.c
│   │   │   ├── init.h
│   │   │   ├── interface.c
│   │   │   ├── interface.h
│   │   │   ├── iphlpwrp.c
│   │   │   ├── iphlpwrp.h
│   │   │   ├── ipsecspd.c
│   │   │   ├── ipsecspd.def
│   │   │   ├── ipsecspd.h
│   │   │   ├── ipsecspd.rc
│   │   │   ├── loopmgr.c
│   │   │   ├── loopmgr.h
│   │   │   ├── makefile
│   │   │   ├── memory.c
│   │   │   ├── memory.h
│   │   │   ├── midluser.c
│   │   │   ├── mm-policy.c
│   │   │   ├── mm-policy.h
│   │   │   ├── mma-load.c
│   │   │   ├── mma-load.h
│   │   │   ├── mma-pers.c
│   │   │   ├── mma-pers.h
│   │   │   ├── mmauth.c
│   │   │   ├── mmauth.h
│   │   │   ├── mmf-load.c
│   │   │   ├── mmf-load.h
│   │   │   ├── mmf-pers.c
│   │   │   ├── mmf-pers.h
│   │   │   ├── mmfilter.c
│   │   │   ├── mmfilter.h
│   │   │   ├── mmp-load.c
│   │   │   ├── mmp-load.h
│   │   │   ├── mmp-pers.c
│   │   │   ├── mmp-pers.h
│   │   │   ├── mmspecific.c
│   │   │   ├── mmspecific.h
│   │   │   ├── pamm-fil.c
│   │   │   ├── pamm-fil.h
│   │   │   ├── pamm-pol.c
│   │   │   ├── pamm-pol.h
│   │   │   ├── pammauth.c
│   │   │   ├── pammauth.h
│   │   │   ├── paqm-pol.c
│   │   │   ├── paqm-pol.h
│   │   │   ├── pastore.c
│   │   │   ├── pastore.h
│   │   │   ├── patn-fil.c
│   │   │   ├── patn-fil.h
│   │   │   ├── patx-fil.c
│   │   │   ├── patx-fil.h
│   │   │   ├── paupdate.c
│   │   │   ├── paupdate.h
│   │   │   ├── port.c
│   │   │   ├── port.h
│   │   │   ├── precomp.h
│   │   │   ├── protocol.c
│   │   │   ├── protocol.h
│   │   │   ├── qm-policy.c
│   │   │   ├── qm-policy.h
│   │   │   ├── qmp-load.c
│   │   │   ├── qmp-load.h
│   │   │   ├── qmp-pers.c
│   │   │   ├── qmp-pers.h
│   │   │   ├── rpcserv.c
│   │   │   ├── rpcserv.h
│   │   │   ├── security.c
│   │   │   ├── security.h
│   │   │   ├── sources
│   │   │   ├── spd_s_stub.c
│   │   │   ├── spdaudit.mc
│   │   │   ├── spdrpc.c
│   │   │   ├── structs.h
│   │   │   ├── tnf-load.c
│   │   │   ├── tnf-load.h
│   │   │   ├── tnf-pers.c
│   │   │   ├── tnf-pers.h
│   │   │   ├── tnfilter.c
│   │   │   ├── tnfilter.h
│   │   │   ├── tnspecific.c
│   │   │   ├── tnspecific.h
│   │   │   ├── txf-load.c
│   │   │   ├── txf-load.h
│   │   │   ├── txf-pers.c
│   │   │   ├── txf-pers.h
│   │   │   ├── txfilter.c
│   │   │   ├── txfilter.h
│   │   │   ├── txspecific.c
│   │   │   ├── txspecific.h
│   │   │   ├── utils.c
│   │   │   └── utils.h
│   │   └── dirs
│   └── dirs
├── irda/
│   ├── comm/
│   │   ├── inc/
│   │   │   ├── buffer.h
│   │   │   ├── ircomm.h
│   │   │   ├── ircommdbg.h
│   │   │   ├── ircommtdi.h
│   │   │   ├── irdatdi.h
│   │   │   ├── irenum.h
│   │   │   ├── link.h
│   │   │   └── vuart.h
│   │   ├── inf/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mdmirmdm.inx
│   │   │   └── sources
│   │   ├── ircomm/
│   │   │   ├── initunlo.c
│   │   │   ├── internal.h
│   │   │   ├── ioctl.c
│   │   │   ├── ircomm.inf
│   │   │   ├── ircomm.rc
│   │   │   ├── makefile
│   │   │   ├── mask.c
│   │   │   ├── mdmirmdm.inf
│   │   │   ├── openclos.c
│   │   │   ├── pnp.c
│   │   │   ├── queue.c
│   │   │   ├── queue.h
│   │   │   ├── read.c
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   └── write.c
│   │   ├── irenum/
│   │   │   ├── enum.c
│   │   │   ├── initunlo.c
│   │   │   ├── internal.h
│   │   │   ├── irenum.rc
│   │   │   ├── makefile
│   │   │   ├── netirenu.inf
│   │   │   ├── pdo.c
│   │   │   ├── pnp.c
│   │   │   ├── sources
│   │   │   └── util.c
│   │   ├── link/
│   │   │   ├── internal.h
│   │   │   ├── link.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── util/
│   │   │   ├── buffer.c
│   │   │   ├── debug.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── tdiutil.c
│   │   ├── vuart/
│   │   │   ├── control.c
│   │   │   ├── internal.h
│   │   │   ├── makefile
│   │   │   ├── send.c
│   │   │   ├── sources
│   │   │   └── tdi.c
│   │   └── dirs
│   ├── dbgcon/
│   │   ├── dbgcon.c
│   │   ├── makefile
│   │   └── sources
│   ├── eventlog/
│   │   ├── eventlog.cpp
│   │   ├── eventlog.h1
│   │   ├── eventlog.mc
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── hint/
│   │   ├── irda.cpp
│   │   ├── makefile
│   │   ├── sources
│   │   └── stdafx.h
│   ├── idl/
│   │   ├── irrecv.acf
│   │   ├── irrecv.idl
│   │   ├── irsend.acf
│   │   ├── irsend.idl
│   │   ├── irtypes.idl
│   │   ├── makefile
│   │   ├── notify.acf
│   │   ├── notify.idl
│   │   └── sources
│   ├── inc/
│   │   ├── dbgmsg.h
│   │   ├── decdirda.h
│   │   ├── devlist.h
│   │   ├── irda.h
│   │   ├── irdatdi.h
│   │   ├── irerr.h
│   │   ├── irioctl.h
│   │   ├── irlap.h
│   │   ├── irlaplog.h
│   │   ├── irlmp.h
│   │   ├── irmem.h
│   │   ├── irmon.h
│   │   ├── irtdicl.h
│   │   ├── refcnt.h
│   │   └── ssdp.h
│   ├── irclass/
│   │   ├── irclass.c
│   │   ├── irclass.def
│   │   ├── irclass.h
│   │   ├── irclass.htm
│   │   ├── irclass.rc
│   │   ├── irexe.ico
│   │   ├── irsample.inf
│   │   ├── makefile
│   │   ├── resource.h
│   │   └── sources
│   ├── irenum/
│   │   ├── enum.c
│   │   └── sources
│   ├── irftp/
│   │   ├── res/
│   │   │   ├── irftp.ico
│   │   │   ├── irftp.rc2
│   │   │   ├── irlogo.bmp
│   │   │   └── transfer.avi
│   │   ├── commandline.cpp
│   │   ├── commandline.h
│   │   ├── controller.cpp
│   │   ├── controller.h
│   │   ├── devicelist.cpp
│   │   ├── devicelist.h
│   │   ├── errorcodes.h
│   │   ├── global.h
│   │   ├── helparr.h
│   │   ├── irftp.cpp
│   │   ├── irftp.h
│   │   ├── irftp.manifest
│   │   ├── irftp.rc
│   │   ├── irftp.rcv
│   │   ├── irftpdlg.cpp
│   │   ├── irftpdlg.h
│   │   ├── irrecvprogress.cpp
│   │   ├── irrecvprogress.h
│   │   ├── makefile
│   │   ├── multdevices.cpp
│   │   ├── multdevices.h
│   │   ├── precomp.hxx
│   │   ├── recvconf.cpp
│   │   ├── recvconf.h
│   │   ├── resource.h
│   │   ├── rpcheaders.h
│   │   ├── sendprogress.cpp
│   │   ├── sendprogress.h
│   │   ├── sources
│   │   ├── stdafx.h
│   │   ├── utils.cpp
│   │   └── utils.h
│   ├── irlap/
│   │   ├── irlap.c
│   │   ├── irlapio.c
│   │   ├── irlapio.h
│   │   ├── irlaplog.c
│   │   ├── irlapp.h
│   │   ├── irndis.c
│   │   ├── makefile
│   │   └── sources
│   ├── irlmp/
│   │   ├── irlmp.c
│   │   ├── irlmpp.h
│   │   ├── makefile
│   │   └── sources
│   ├── irmon/
│   │   ├── conn1.ico
│   │   ├── conn2.ico
│   │   ├── conn3.ico
│   │   ├── conn4.ico
│   │   ├── inrange.ico
│   │   ├── internal.h
│   │   ├── intr.ico
│   │   ├── ip.ico
│   │   ├── ir_begin.wav
│   │   ├── ir_end.wav
│   │   ├── ir_inter.wav
│   │   ├── irdisc.c
│   │   ├── irdisc.h
│   │   ├── irmon.c
│   │   ├── irmon.def
│   │   ├── irmon.rc
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── resrc1.h
│   │   ├── sound.c
│   │   └── sources
│   ├── irprops/
│   │   ├── res/
│   │   │   ├── ir.ico
│   │   │   └── irprops.rc2
│   │   ├── bth.def
│   │   ├── controls.h
│   │   ├── debug.cpp
│   │   ├── debug.h
│   │   ├── dialog.cpp
│   │   ├── dialog.h
│   │   ├── filetransferpage.cpp
│   │   ├── filetransferpage.h
│   │   ├── hardwarepage.cpp
│   │   ├── hardwarepage.h
│   │   ├── helparr.h
│   │   ├── imagetransferpage.cpp
│   │   ├── imagetransferpage.h
│   │   ├── irprops.cpp
│   │   ├── irprops.def
│   │   ├── irprops.h
│   │   ├── irprops.rc
│   │   ├── irprops.rcv
│   │   ├── irpropsheet.cpp
│   │   ├── irpropsheet.h
│   │   ├── makefile
│   │   ├── precomp.hxx
│   │   ├── propertypage.cpp
│   │   ├── propertypage.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stdafx.h
│   │   └── windowsshell.manifest
│   ├── irsir/
│   │   ├── actisys.c
│   │   ├── actisys.h
│   │   ├── comm.c
│   │   ├── convert.c
│   │   ├── crystal.c
│   │   ├── crystal.h
│   │   ├── debug.h
│   │   ├── dongle.h
│   │   ├── esi.c
│   │   ├── esi.h
│   │   ├── externs.h
│   │   ├── fcs.c
│   │   ├── girbil.c
│   │   ├── girbil.h
│   │   ├── ioctl.c
│   │   ├── ioctl.h
│   │   ├── irsir.c
│   │   ├── irsir.h
│   │   ├── irsir.rc
│   │   ├── makefile
│   │   ├── openclos.c
│   │   ├── parallax.c
│   │   ├── parallax.h
│   │   ├── queue.c
│   │   ├── queue.h
│   │   ├── receive.c
│   │   ├── request.c
│   │   ├── resource.c
│   │   ├── send.c
│   │   ├── settings.c
│   │   ├── settings.h
│   │   ├── sources
│   │   ├── tekram.c
│   │   ├── tekram.h
│   │   ├── temic.c
│   │   └── temic.h
│   ├── irtdicl/
│   │   ├── irtdicl.c
│   │   ├── irtdiclp.h
│   │   ├── makefile
│   │   ├── misc.c
│   │   └── sources
│   ├── irtranp/
│   │   ├── bftp.cpp
│   │   ├── bftp.h
│   │   ├── byteswap.cpp
│   │   ├── complete.cpp
│   │   ├── conn.cpp
│   │   ├── conn.h
│   │   ├── io.cpp
│   │   ├── io.h
│   │   ├── iostatus.cpp
│   │   ├── irtranp.cpp
│   │   ├── irtranp.def
│   │   ├── irtranp.rc
│   │   ├── makefile
│   │   ├── memory.cpp
│   │   ├── precomp.h
│   │   ├── scep.cpp
│   │   ├── scep.h
│   │   └── sources
│   ├── irutil/
│   │   ├── dbgmsg.c
│   │   ├── decdirda.c
│   │   ├── irevent.c
│   │   ├── irtimer.c
│   │   ├── makefile
│   │   ├── refcnt.c
│   │   └── sources
│   ├── irxfer/
│   │   ├── adhoc.cpp
│   │   ├── desktop.ico
│   │   ├── dynamlnk.cpp
│   │   ├── dynamlnk.h
│   │   ├── irxfer.aps
│   │   ├── irxfer.cxx
│   │   ├── irxfer.def
│   │   ├── irxfer.ico
│   │   ├── irxfer.inf
│   │   ├── irxfer.rc
│   │   ├── iso8601.c
│   │   ├── iso8601.h
│   │   ├── laptop.ico
│   │   ├── log.cxx
│   │   ├── log.h
│   │   ├── makefile
│   │   ├── mutex.hxx
│   │   ├── obex.cxx
│   │   ├── precomp.h
│   │   ├── questions.txt
│   │   ├── resource.h
│   │   ├── sock.cxx
│   │   ├── sources
│   │   ├── ssdp.cpp
│   │   ├── store.cxx
│   │   ├── store.h
│   │   ├── util.cxx
│   │   ├── util.h
│   │   ├── xfer.cxx
│   │   ├── xfer.h
│   │   ├── xferlist.cpp
│   │   └── xferlist.h
│   ├── kdext/
│   │   ├── irdakdx.c
│   │   ├── irdakdx.def
│   │   ├── irdakdx.rc
│   │   ├── makefile
│   │   └── sources
│   ├── rasirda/
│   │   ├── callmgr.c
│   │   ├── makefile
│   │   ├── rasirda.c
│   │   ├── rasirdap.h
│   │   ├── sources
│   │   └── version.rc
│   ├── samples/
│   │   ├── blaster/
│   │   │   ├── blaster.c
│   │   │   ├── blaster.htm
│   │   │   ├── blaster.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── resrc1.h
│   │   │   └── sources
│   │   ├── nscirda/
│   │   │   ├── comm.c
│   │   │   ├── comm.h
│   │   │   ├── convert.c
│   │   │   ├── defs.h
│   │   │   ├── dma.h
│   │   │   ├── dmautil.c
│   │   │   ├── dmautil.h
│   │   │   ├── dongle.c
│   │   │   ├── dongle.h
│   │   │   ├── externs.h
│   │   │   ├── fcs.c
│   │   │   ├── firrecv1.gif
│   │   │   ├── firrecv2.gif
│   │   │   ├── init.c
│   │   │   ├── irql.c
│   │   │   ├── makefile
│   │   │   ├── newdong.h
│   │   │   ├── nsc.c
│   │   │   ├── nsc.h
│   │   │   ├── nscdemo.h
│   │   │   ├── nscfir.c
│   │   │   ├── nscirda.htm
│   │   │   ├── nscirda.inf
│   │   │   ├── nscirda.rc
│   │   │   ├── nsctypes.h
│   │   │   ├── readme.uir
│   │   │   ├── request.c
│   │   │   ├── resource.c
│   │   │   ├── resource.h
│   │   │   ├── settings.c
│   │   │   ├── settings.h
│   │   │   ├── sources
│   │   │   ├── sync.c
│   │   │   └── sync.h
│   │   └── dirs
│   ├── sys/
│   │   ├── _irda_component_description.htm
│   │   ├── infrared_support_{31c503f8-5c79-406e-b515-f47b41b2137d}.sld
│   │   ├── irda.c
│   │   ├── irda.rc
│   │   ├── irdap.h
│   │   ├── makefile
│   │   └── sources
│   ├── winsock/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wshirda.c
│   │   ├── wshirda.def
│   │   └── wshirda.rc
│   └── dirs
├── jet500/
│   ├── inc/
│   │   ├── jet.h
│   │   └── jet500.h
│   ├── jet/
│   │   ├── dae/
│   │   │   ├── inc/
│   │   │   │   ├── b71iseng.h
│   │   │   │   ├── bm.h
│   │   │   │   ├── daeconst.h
│   │   │   │   ├── daedebug.h
│   │   │   │   ├── daedef.h
│   │   │   │   ├── dbapi.h
│   │   │   │   ├── dirapi.h
│   │   │   │   ├── fcb.h
│   │   │   │   ├── fdb.h
│   │   │   │   ├── fileapi.h
│   │   │   │   ├── fileint.h
│   │   │   │   ├── fmp.h
│   │   │   │   ├── fucb.h
│   │   │   │   ├── idb.h
│   │   │   │   ├── info.h
│   │   │   │   ├── log.h
│   │   │   │   ├── logapi.h
│   │   │   │   ├── logver.h
│   │   │   │   ├── node.h
│   │   │   │   ├── nver.h
│   │   │   │   ├── os.h
│   │   │   │   ├── page.h
│   │   │   │   ├── pib.h
│   │   │   │   ├── recapi.h
│   │   │   │   ├── recint.h
│   │   │   │   ├── scb.h
│   │   │   │   ├── sortapi.h
│   │   │   │   ├── spaceapi.h
│   │   │   │   ├── spaceint.h
│   │   │   │   ├── spinlock.h
│   │   │   │   ├── ssib.h
│   │   │   │   ├── stapi.h
│   │   │   │   ├── stats.h
│   │   │   │   ├── stint.h
│   │   │   │   ├── sys.h
│   │   │   │   ├── sysqry.c
│   │   │   │   ├── systab.h
│   │   │   │   └── util.h
│   │   │   ├── src/
│   │   │   │   ├── bm.c
│   │   │   │   ├── bt.c
│   │   │   │   ├── btsplit.c
│   │   │   │   ├── buf.c
│   │   │   │   ├── daeutil.c
│   │   │   │   ├── dbapi.c
│   │   │   │   ├── dir.c
│   │   │   │   ├── fcb.c
│   │   │   │   ├── fcreate.c
│   │   │   │   ├── fdelete.c
│   │   │   │   ├── fileopen.c
│   │   │   │   ├── flddef.c
│   │   │   │   ├── flddnorm.c
│   │   │   │   ├── fldext.c
│   │   │   │   ├── fldmod.c
│   │   │   │   ├── fldnorm.c
│   │   │   │   ├── frename.c
│   │   │   │   ├── fucb.c
│   │   │   │   ├── gmem.c
│   │   │   │   ├── info.c
│   │   │   │   ├── io.c
│   │   │   │   ├── log.c
│   │   │   │   ├── logapi.c
│   │   │   │   ├── logutil.c
│   │   │   │   ├── lv.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mcm.c
│   │   │   │   ├── node.c
│   │   │   │   ├── page.c
│   │   │   │   ├── pib.c
│   │   │   │   ├── recdel.c
│   │   │   │   ├── recget.c
│   │   │   │   ├── recmisc.c
│   │   │   │   ├── recupd.c
│   │   │   │   ├── redo.c
│   │   │   │   ├── redut.c
│   │   │   │   ├── sort.c
│   │   │   │   ├── sortapi.c
│   │   │   │   ├── sources
│   │   │   │   ├── space.c
│   │   │   │   ├── stats.c
│   │   │   │   ├── sysdb.c
│   │   │   │   ├── sysinit.c
│   │   │   │   ├── systab.c
│   │   │   │   ├── sysw32.c
│   │   │   │   ├── tm.c
│   │   │   │   ├── ttapi.c
│   │   │   │   └── ver.c
│   │   │   └── dirs
│   │   ├── jet/
│   │   │   ├── compact/
│   │   │   │   ├── comp.c
│   │   │   │   ├── comp.h
│   │   │   │   ├── comp.rc
│   │   │   │   ├── jetpack.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── msgs.mc
│   │   │   │   ├── sources
│   │   │   │   └── test.h
│   │   │   ├── inc/
│   │   │   │   ├── _jet.h
│   │   │   │   ├── _jetstr.h
│   │   │   │   ├── _vdbmgr.h
│   │   │   │   ├── _vtmgr.h
│   │   │   │   ├── config.h
│   │   │   │   ├── config.rel
│   │   │   │   ├── dbgcpl.h
│   │   │   │   ├── disp.h
│   │   │   │   ├── err.h
│   │   │   │   ├── exports.txt
│   │   │   │   ├── gendef.awk
│   │   │   │   ├── isamapi.h
│   │   │   │   ├── isammgr.h
│   │   │   │   ├── jet.def
│   │   │   │   ├── jetdef.awk
│   │   │   │   ├── jetdef.h
│   │   │   │   ├── jetord.h
│   │   │   │   ├── sesmgr.h
│   │   │   │   ├── std.h
│   │   │   │   ├── taskmgr.h
│   │   │   │   ├── valtag.h
│   │   │   │   ├── vdbapi.h
│   │   │   │   ├── vdbmgr.h
│   │   │   │   ├── version.h
│   │   │   │   ├── verstamp.h
│   │   │   │   ├── vtapi.h
│   │   │   │   └── vtmgr.h
│   │   │   ├── src/
│   │   │   │   ├── apicore.c
│   │   │   │   ├── apidebug.c
│   │   │   │   ├── apirare.c
│   │   │   │   ├── compact.c
│   │   │   │   ├── dbgcpl.dlg
│   │   │   │   ├── initterm.c
│   │   │   │   ├── isammgr.c
│   │   │   │   ├── jet.def
│   │   │   │   ├── jet.rc
│   │   │   │   ├── jetstr.c
│   │   │   │   ├── jstub.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sesmgr.c
│   │   │   │   ├── sources
│   │   │   │   ├── sysdb.c
│   │   │   │   ├── sysdb.rc
│   │   │   │   ├── util.c
│   │   │   │   ├── utilw32.c
│   │   │   │   ├── vdbdispc.c
│   │   │   │   ├── vdbmgr.c
│   │   │   │   ├── vtdispc.c
│   │   │   │   └── vtmgr.c
│   │   │   └── dirs
│   │   ├── cpsrc.cmd
│   │   └── dirs
│   ├── jetconv/
│   │   ├── convert.c
│   │   ├── defs.h
│   │   ├── jetconv.rc
│   │   ├── locmsg.mc
│   │   ├── main.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── sources
│   │   └── util.c
│   ├── xjet/
│   │   ├── inc/
│   │   │   ├── _edbutil.h
│   │   │   ├── _jet.h
│   │   │   ├── _jetstr.h
│   │   │   ├── _vtmgr.h
│   │   │   ├── b71iseng.h
│   │   │   ├── bm.h
│   │   │   ├── cat.h
│   │   │   ├── config.h
│   │   │   ├── daeconst.h
│   │   │   ├── daedebug.h
│   │   │   ├── daedef.h
│   │   │   ├── daestd.h
│   │   │   ├── dbapi.h
│   │   │   ├── dbcc.h
│   │   │   ├── dirapi.h
│   │   │   ├── disp.h
│   │   │   ├── exports.txt
│   │   │   ├── fcb.h
│   │   │   ├── fdb.h
│   │   │   ├── fileapi.h
│   │   │   ├── fileint.h
│   │   │   ├── fmp.h
│   │   │   ├── fucb.h
│   │   │   ├── gendef.awk
│   │   │   ├── gendefma.awk
│   │   │   ├── idb.h
│   │   │   ├── info.h
│   │   │   ├── isam.h
│   │   │   ├── isamapi.h
│   │   │   ├── jetdef.awk
│   │   │   ├── jetdef.h
│   │   │   ├── jetord.h
│   │   │   ├── log.h
│   │   │   ├── logapi.h
│   │   │   ├── node.h
│   │   │   ├── nver.h
│   │   │   ├── page.h
│   │   │   ├── perfdata.h
│   │   │   ├── perfutil.h
│   │   │   ├── pib.h
│   │   │   ├── recapi.h
│   │   │   ├── recint.h
│   │   │   ├── regenv.h
│   │   │   ├── scb.h
│   │   │   ├── sortapi.h
│   │   │   ├── spaceapi.h
│   │   │   ├── spaceint.h
│   │   │   ├── ssib.h
│   │   │   ├── stapi.h
│   │   │   ├── stats.h
│   │   │   ├── std.h
│   │   │   ├── taskmgr.h
│   │   │   ├── util.h
│   │   │   ├── utilw32.h
│   │   │   ├── valtag.h
│   │   │   ├── version.h
│   │   │   ├── verstamp.h
│   │   │   ├── vtapi.h
│   │   │   └── vtmgr.h
│   │   ├── src/
│   │   │   ├── convert/
│   │   │   │   ├── conv200.c
│   │   │   │   ├── conv200.h
│   │   │   │   ├── conv200.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── jet500/
│   │   │   │   ├── jet500.def
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── lang/
│   │   │   │   └── usa/
│   │   │   │       └── jetmsg.mc
│   │   │   ├── msg1/
│   │   │   │   ├── convmsg.def
│   │   │   │   ├── convmsg.mc
│   │   │   │   ├── makefile
│   │   │   │   ├── msg1.rc
│   │   │   │   └── sources
│   │   │   ├── _cat.c
│   │   │   ├── apicore.c
│   │   │   ├── apirare.c
│   │   │   ├── bf.c
│   │   │   ├── bm.c
│   │   │   ├── bt.c
│   │   │   ├── btsplit.c
│   │   │   ├── cat.c
│   │   │   ├── comp.c
│   │   │   ├── daestd.c
│   │   │   ├── db.c
│   │   │   ├── dbutil.c
│   │   │   ├── dir.c
│   │   │   ├── dirs
│   │   │   ├── dump.c
│   │   │   ├── edbperf.h
│   │   │   ├── edbutil.c
│   │   │   ├── fcb.c
│   │   │   ├── fcreate.c
│   │   │   ├── fileopen.c
│   │   │   ├── fldext.c
│   │   │   ├── fldmod.c
│   │   │   ├── fldnorm.c
│   │   │   ├── fucb.c
│   │   │   ├── gmem.c
│   │   │   ├── info.c
│   │   │   ├── initterm.c
│   │   │   ├── io.c
│   │   │   ├── jet.rc
│   │   │   ├── jet500.def
│   │   │   ├── jetmsg.c
│   │   │   ├── jetperf.c
│   │   │   ├── jetstr.c
│   │   │   ├── jstub.c
│   │   │   ├── log.c
│   │   │   ├── logapi.c
│   │   │   ├── logdiff.c
│   │   │   ├── loggen.c
│   │   │   ├── logutil.c
│   │   │   ├── lv.c
│   │   │   ├── mem.c
│   │   │   ├── node.c
│   │   │   ├── page.c
│   │   │   ├── perfdata.c
│   │   │   ├── perfdata.txt
│   │   │   ├── perfdisp.c
│   │   │   ├── perfutil.c
│   │   │   ├── pib.c
│   │   │   ├── rec.c
│   │   │   ├── recupd.c
│   │   │   ├── redo.c
│   │   │   ├── redut.c
│   │   │   ├── regenv.c
│   │   │   ├── sort.c
│   │   │   ├── sortapi.c
│   │   │   ├── space.c
│   │   │   ├── stats.c
│   │   │   ├── std.c
│   │   │   ├── sysinit.c
│   │   │   ├── tm.c
│   │   │   ├── tmplteng.c
│   │   │   ├── util.c
│   │   │   ├── utilw32.c
│   │   │   ├── ver.c
│   │   │   ├── vtdispc.c
│   │   │   └── vtmgr.c
│   │   └── dirs
│   └── dirs
├── layer2svc/
│   ├── componentdef/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wzc_component_description.htm
│   │   └── wzc_{51a59ec3-b592-4050-9dc4-45f66f0c0f53}.sld
│   ├── crypt/
│   │   ├── src/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── spbasei.h
│   │   │   ├── tls1key.c
│   │   │   ├── tls1key.h
│   │   │   └── wzccrypt.c
│   │   └── dirs
│   ├── dialog/
│   │   ├── res/
│   │   │   └── wzcui.bmp
│   │   ├── dialer.bmp
│   │   ├── eapolcfg.cpp
│   │   ├── eapolcfg.h
│   │   ├── eldefs.h
│   │   ├── eluidlg.h
│   │   ├── eluidlg.rc
│   │   ├── eluiuser.c
│   │   ├── eluiuser.h
│   │   ├── elutil.c
│   │   ├── elutil.h
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── quickcfg.cpp
│   │   ├── quickcfg.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── wzcatl.h
│   │   ├── wzccore.cpp
│   │   ├── wzccore.h
│   │   ├── wzcdata.cpp
│   │   ├── wzcdata.h
│   │   ├── wzcdlg.cpp
│   │   ├── wzcdlg.def
│   │   ├── wzcdlg.manifest
│   │   ├── wzcdlg.rc
│   │   ├── wzchelp.cpp
│   │   └── wzchelp.h
│   ├── eapol/
│   │   ├── inf/
│   │   │   ├── eapol.inx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── parser/
│   │   │   ├── eapol.c
│   │   │   ├── eapol.h
│   │   │   ├── eapol.rc
│   │   │   ├── eapolint.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nmeapol.def
│   │   │   └── sources
│   │   ├── service/
│   │   │   ├── dialer.bmp
│   │   │   ├── eapol.h
│   │   │   ├── eapoldlgrc.h
│   │   │   ├── eapolutil.c
│   │   │   ├── eapolutil.h
│   │   │   ├── eldefs.h
│   │   │   ├── eldeviceio.c
│   │   │   ├── eldeviceio.h
│   │   │   ├── eldialog.c
│   │   │   ├── eldialog.h
│   │   │   ├── eleap.c
│   │   │   ├── eleap.h
│   │   │   ├── elglobals.h
│   │   │   ├── elip6.c
│   │   │   ├── elip6.h
│   │   │   ├── elkey.c
│   │   │   ├── elkey.h
│   │   │   ├── ellogon.c
│   │   │   ├── elnotify.cpp
│   │   │   ├── elnotify.h
│   │   │   ├── eloptimize.c
│   │   │   ├── eloptimize.h
│   │   │   ├── elpolicy.c
│   │   │   ├── elpolicy.h
│   │   │   ├── elport.c
│   │   │   ├── elport.h
│   │   │   ├── elprotocol.c
│   │   │   ├── elprotocol.h
│   │   │   ├── elrpc.c
│   │   │   ├── elsync.c
│   │   │   ├── elsync.h
│   │   │   ├── eltrace.c
│   │   │   ├── eltrace.h
│   │   │   ├── eluser.c
│   │   │   ├── eluser.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── pcheapol.h
│   │   │   ├── sources
│   │   │   ├── sources.library
│   │   │   ├── sources.program
│   │   │   └── svcmain.c
│   │   └── dirs
│   ├── inc/
│   │   ├── eapolext.h
│   │   ├── intfhdl.h
│   │   ├── notify.h
│   │   ├── policycf.h
│   │   ├── wifipol.h
│   │   ├── wldefs.h
│   │   ├── wlstore2.h
│   │   ├── wlstructs.h
│   │   └── wzccrypt.h
│   ├── monitor/
│   │   ├── database/
│   │   │   ├── database.c
│   │   │   ├── externs.h
│   │   │   ├── globals.c
│   │   │   ├── makefile
│   │   │   ├── mrswlock.c
│   │   │   ├── mrswlock.h
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   └── wzclog.c
│   │   ├── inc/
│   │   │   └── database.h
│   │   └── dirs
│   ├── wastore/
│   │   ├── dsstore.c
│   │   ├── dsstore.h
│   │   ├── freeobj.c
│   │   ├── ldaputil.c
│   │   ├── ldaputil.h
│   │   ├── makefile
│   │   ├── memory.c
│   │   ├── memory.h
│   │   ├── persist-w.c
│   │   ├── persist-w.h
│   │   ├── persist.c
│   │   ├── persist.h
│   │   ├── precomp.h
│   │   ├── procrule.c
│   │   ├── procrule.h
│   │   ├── regstore.c
│   │   ├── regstore.h
│   │   ├── sources
│   │   ├── structs.h
│   │   ├── utils.c
│   │   ├── utils.h
│   │   ├── wmistore.c
│   │   └── wmistore.h
│   ├── wlpolicy/
│   │   ├── eapolpol.c
│   │   ├── eapolpol.h
│   │   ├── externs.h
│   │   ├── globals.c
│   │   ├── init.c
│   │   ├── init.h
│   │   ├── loopmgr.c
│   │   ├── loopmgr.h
│   │   ├── main.c
│   │   ├── makefile
│   │   ├── memory.c
│   │   ├── memory.h
│   │   ├── pastore.c
│   │   ├── pastore.h
│   │   ├── policyinput.c
│   │   ├── policyinput.h
│   │   ├── precomp.h
│   │   ├── security.c
│   │   ├── security.h
│   │   ├── sources
│   │   ├── structs.h
│   │   ├── tracing.c
│   │   ├── tracing.h
│   │   ├── utils.c
│   │   ├── utils.h
│   │   ├── wifiext.h
│   │   ├── wirelessspd.c
│   │   └── wirelessspd.h
│   ├── wlsnp/
│   │   ├── bmp/
│   │   │   ├── bfltr.bmp
│   │   │   ├── bitmap1.bmp
│   │   │   ├── bmp32x33.bmp
│   │   │   ├── bneg.bmp
│   │   │   ├── bpolicy.bmp
│   │   │   ├── brule.bmp
│   │   │   ├── checks.bmp
│   │   │   ├── nodes16.bmp
│   │   │   ├── nodes32.bmp
│   │   │   ├── pstype.bmp
│   │   │   ├── radios.bmp
│   │   │   ├── sample.bmp
│   │   │   ├── tb_ipscp.bmp
│   │   │   ├── tb_scpol.bmp
│   │   │   ├── wfltr.bmp
│   │   │   ├── wneg.bmp
│   │   │   ├── wpolicy.bmp
│   │   │   └── wrule.bmp
│   │   ├── ico/
│   │   │   ├── appicon.ico
│   │   │   ├── filter.ico
│   │   │   ├── folder.ico
│   │   │   ├── ico00001.ico
│   │   │   ├── ico00002.ico
│   │   │   ├── icon1.ico
│   │   │   ├── icon10.ico
│   │   │   ├── icon3.ico
│   │   │   ├── icon4.ico
│   │   │   ├── icon5.ico
│   │   │   ├── icon6.ico
│   │   │   ├── icon7.ico
│   │   │   ├── icon8.ico
│   │   │   ├── icon9.ico
│   │   │   ├── litup.ico
│   │   │   ├── negpol.ico
│   │   │   ├── warning.ico
│   │   │   ├── wire.ico
│   │   │   └── wireless.ico
│   │   ├── about.cpp
│   │   ├── about.h
│   │   ├── ccomp.cpp
│   │   ├── ccomp.h
│   │   ├── ccompdta.cpp
│   │   ├── ccompdta.h
│   │   ├── chap.cpp
│   │   ├── chap.h
│   │   ├── dataobj.cpp
│   │   ├── dataobj.h
│   │   ├── genpage.cpp
│   │   ├── genpage.h
│   │   ├── helparr.h
│   │   ├── helpids.h
│   │   ├── ipsutil.h
│   │   ├── makefile
│   │   ├── mngrfldr.cpp
│   │   ├── mngrfldr.h
│   │   ├── new.cpp
│   │   ├── new.h
│   │   ├── nfaa.cpp
│   │   ├── nfaa.h
│   │   ├── nfabpage.cpp
│   │   ├── nfabpage.h
│   │   ├── peap.cpp
│   │   ├── peap.h
│   │   ├── resource.h
│   │   ├── snapdata.idl
│   │   ├── snapin.cpp
│   │   ├── snapin.h
│   │   ├── snapin.rc
│   │   ├── snpdata.h
│   │   ├── snpobj.cpp
│   │   ├── snpobj.h
│   │   ├── snppage.cpp
│   │   ├── snppage.h
│   │   ├── snputils.cpp
│   │   ├── snputils.h
│   │   ├── snpver.rc
│   │   ├── sources
│   │   ├── spolitem.cpp
│   │   ├── spolitem.h
│   │   ├── sprpage.cpp
│   │   ├── sprpage.h
│   │   ├── ssidpage.cpp
│   │   ├── ssidpage.h
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── tls.cpp
│   │   ├── tls.h
│   │   ├── warndlg.cpp
│   │   ├── warndlg.h
│   │   ├── wiz97pg.cpp
│   │   ├── wiz97pg.h
│   │   ├── wiz97pol.cpp
│   │   ├── wiz97pol.h
│   │   ├── wiz97run.cpp
│   │   ├── wiz97run.h
│   │   ├── wlsnp.def
│   │   └── wlsnp.manifest
│   ├── wlstore/
│   │   ├── api.c
│   │   ├── connui.c
│   │   ├── connui.h
│   │   ├── dllsvr.c
│   │   ├── dllsvr.h
│   │   ├── init.c
│   │   ├── ldaputils.c
│   │   ├── ldaputils.h
│   │   ├── makefile
│   │   ├── memory.c
│   │   ├── policy-d.c
│   │   ├── policy-d.h
│   │   ├── policy-r.c
│   │   ├── policy-r.h
│   │   ├── policy-w.c
│   │   ├── policy-w.h
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── validate.c
│   │   ├── validate.h
│   │   ├── wlstmsg.mc
│   │   ├── wlstore.def
│   │   └── wlstore.rc
│   ├── zeroconf/
│   │   ├── client/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── midluser.c
│   │   │   ├── precomp.h
│   │   │   ├── rpcbind.c
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   ├── util.h
│   │   │   ├── wzcdbapi.c
│   │   │   ├── wzcsapi.c
│   │   │   ├── wzcsapi.def
│   │   │   └── wzcsapi.rc
│   │   ├── cmdtool/
│   │   │   ├── cmde.c
│   │   │   ├── cmde.h
│   │   │   ├── cmdq.c
│   │   │   ├── cmdq.h
│   │   │   ├── cmdr.c
│   │   │   ├── cmdr.h
│   │   │   ├── cmds.c
│   │   │   ├── cmds.h
│   │   │   ├── errctrl.c
│   │   │   ├── errctrl.h
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── wzctool.c
│   │   │   ├── wzctool.rc
│   │   │   ├── wzcutil.c
│   │   │   └── wzcutil.h
│   │   ├── idl/
│   │   │   ├── import.h
│   │   │   ├── import.idl
│   │   │   ├── wzc.idl
│   │   │   ├── wzccli.acf
│   │   │   └── wzcsrv.acf
│   │   ├── server/
│   │   │   ├── resources/
│   │   │   │   ├── dialer.bmp
│   │   │   │   ├── eapoldlg.h
│   │   │   │   ├── eapoldlg.rc
│   │   │   │   └── eapollog.h
│   │   │   ├── deviceio.c
│   │   │   ├── deviceio.h
│   │   │   ├── dialog.c
│   │   │   ├── dialog.h
│   │   │   ├── hash.c
│   │   │   ├── hash.h
│   │   │   ├── intfhdl.c
│   │   │   ├── intflist.c
│   │   │   ├── intflist.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── precomp.h
│   │   │   ├── rpcsrv.c
│   │   │   ├── rpcsrv.h
│   │   │   ├── sources
│   │   │   ├── state.c
│   │   │   ├── state.h
│   │   │   ├── storage.c
│   │   │   ├── storage.h
│   │   │   ├── tracing.c
│   │   │   ├── tracing.h
│   │   │   ├── utils.c
│   │   │   ├── utils.h
│   │   │   ├── wzcsvc.c
│   │   │   ├── wzcsvc.def
│   │   │   ├── wzcsvc.h
│   │   │   └── wzcsvc.rc
│   │   ├── service/
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── wzeroconf.c
│   │   │   ├── wzeroconf.h
│   │   │   └── wzeroconf.rc
│   │   └── dirs
│   └── dirs
├── lib/
│   └── sd-placeholder
├── mcast/
│   ├── pgm/
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── wshrm.c
│   │   │   ├── wshrm.def
│   │   │   └── wshrm.rc
│   │   ├── inc/
│   │   │   ├── drvprocs.h
│   │   │   ├── macroes.h
│   │   │   └── types.h
│   │   ├── sys/
│   │   │   ├── amd64/
│   │   │   │   └── xsum.asm
│   │   │   ├── i386/
│   │   │   │   └── xsum.asm
│   │   │   ├── ia64/
│   │   │   │   └── xsum.s
│   │   │   ├── _pragmatic_general_multicast_component_description.htm
│   │   │   ├── address.c
│   │   │   ├── connect.c
│   │   │   ├── driver.c
│   │   │   ├── fileio.c
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── pgm_{6298a701-1499-4a91-b505-32a467408118}.sld
│   │   │   ├── pnp.c
│   │   │   ├── precomp.h
│   │   │   ├── query.c
│   │   │   ├── receive.c
│   │   │   ├── rmcast.rc
│   │   │   ├── send.c
│   │   │   ├── sources
│   │   │   ├── tdi.c
│   │   │   └── utils.c
│   │   ├── test/
│   │   │   ├── makefile
│   │   │   ├── rmtest.c
│   │   │   └── sources
│   │   └── dirs
│   └── dirs
├── mmc/
│   ├── acssnap/
│   │   ├── res/
│   │   │   ├── acssnap.ico
│   │   │   ├── largeacs.bmp
│   │   │   ├── nodes16.bmp
│   │   │   ├── nodes32.bmp
│   │   │   ├── smallacs.bmp
│   │   │   ├── smallacso.bmp
│   │   │   ├── tool.bmp
│   │   │   └── toolroll.bmp
│   │   ├── acs.cpp
│   │   ├── acs.h
│   │   ├── acs_cn.h
│   │   ├── acsadmin.cpp
│   │   ├── acsadmin.idl
│   │   ├── acsadmin.rc
│   │   ├── acscomp.cpp
│   │   ├── acscomp.h
│   │   ├── acsdata.cpp
│   │   ├── acsdata.h
│   │   ├── acshand.cpp
│   │   ├── acshand.h
│   │   ├── acsmgmt.sld
│   │   ├── acssnap.cpp
│   │   ├── acssnap.def
│   │   ├── acssnap.h
│   │   ├── acssnap.rgs
│   │   ├── acssnapa.cpp
│   │   ├── acssnapa.h
│   │   ├── acssnapa.rgs
│   │   ├── acssnape.cpp
│   │   ├── acssnape.h
│   │   ├── acssnape.rgs
│   │   ├── acsuser.cpp
│   │   ├── acsuser.h
│   │   ├── acsuser.rgs
│   │   ├── gtusrdlg.h
│   │   ├── guids.cpp
│   │   ├── helparr.h
│   │   ├── helper.cpp
│   │   ├── helper.h
│   │   ├── hlptable.cpp
│   │   ├── hlptable.h
│   │   ├── makefile
│   │   ├── newprof.cpp
│   │   ├── newprof.h
│   │   ├── newsub.cpp
│   │   ├── newsub.h
│   │   ├── pggen.cpp
│   │   ├── pggen.h
│   │   ├── pglimit.cpp
│   │   ├── pglimit.h
│   │   ├── pglog.cpp
│   │   ├── pglog.h
│   │   ├── pgpolicy.cpp
│   │   ├── pgpolicy.h
│   │   ├── pgsbm.cpp
│   │   ├── pgsbm.h
│   │   ├── pgsrvs.cpp
│   │   ├── pgsrvs.h
│   │   ├── resource.h
│   │   ├── resource.hm
│   │   ├── sources
│   │   ├── stdafx.h
│   │   ├── traffic.cpp
│   │   └── traffic.h
│   ├── common/
│   │   ├── res/
│   │   │   ├── check.ico
│   │   │   └── uncheck.ico
│   │   ├── about.cpp
│   │   ├── about.h
│   │   ├── basehand.cpp
│   │   ├── basehand.h
│   │   ├── busydlg.cpp
│   │   ├── busydlg.h
│   │   ├── ccdata.cpp
│   │   ├── ccdata.h
│   │   ├── cmptrmgr.cpp
│   │   ├── cmptrmgr.h
│   │   ├── coldlg.cpp
│   │   ├── coldlg.h
│   │   ├── column.cpp
│   │   ├── column.h
│   │   ├── commhelp.cpp
│   │   ├── common.hm
│   │   ├── common.rc
│   │   ├── commres.h
│   │   ├── compinfo.cpp
│   │   ├── compinfo.h
│   │   ├── ctrlgrp.cpp
│   │   ├── ctrlgrp.h
│   │   ├── dataobj.cpp
│   │   ├── dataobj.h
│   │   ├── dialog.cpp
│   │   ├── dialog.h
│   │   ├── dynext.cpp
│   │   ├── dynext.h
│   │   ├── guid.c
│   │   ├── handlers.cpp
│   │   ├── handlers.h
│   │   ├── intlnum.cpp
│   │   ├── intlnum.h
│   │   ├── intltime.cpp
│   │   ├── intltime.h
│   │   ├── ipaddr.hpp
│   │   ├── ipaddres.cpp
│   │   ├── ipaddres.h
│   │   ├── ipadrcls.cpp
│   │   ├── listctrl.cpp
│   │   ├── listctrl.h
│   │   ├── makefile
│   │   ├── modeless.cpp
│   │   ├── modeless.h
│   │   ├── ncglobal.h
│   │   ├── objpick.cpp
│   │   ├── objpick.h
│   │   ├── objplus.cpp
│   │   ├── objplus.h
│   │   ├── proppage.cpp
│   │   ├── proppage.h
│   │   ├── queryobj.cpp
│   │   ├── queryobj.h
│   │   ├── resource.h
│   │   ├── snapbase.h
│   │   ├── snaputil.cpp
│   │   ├── snaputil.h
│   │   ├── sources
│   │   ├── statsdlg.cpp
│   │   ├── statsdlg.h
│   │   ├── stdafx.h
│   │   ├── task.cpp
│   │   ├── task.h
│   │   ├── timeofday.cpp
│   │   ├── timeofday.h
│   │   ├── xstream.cpp
│   │   └── xstream.h
│   ├── dhcp/
│   │   ├── res/
│   │   │   ├── actlea01.ico
│   │   │   ├── actlea02.ico
│   │   │   ├── actlea03.ico
│   │   │   ├── actlea04.ico
│   │   │   ├── actlea05.ico
│   │   │   ├── actlea06.ico
│   │   │   ├── actlea07.ico
│   │   │   ├── actlea08.ico
│   │   │   ├── actlea09.ico
│   │   │   ├── addrpl01.ico
│   │   │   ├── addrpl02.ico
│   │   │   ├── addrpl03.ico
│   │   │   ├── addrpl04.ico
│   │   │   ├── addrpl05.ico
│   │   │   ├── addrpl06.ico
│   │   │   ├── addrpl07.ico
│   │   │   ├── addrpl08.ico
│   │   │   ├── addrpl09.ico
│   │   │   ├── allrng01.ico
│   │   │   ├── bootp01.ico
│   │   │   ├── bootp02.ico
│   │   │   ├── bootp03.ico
│   │   │   ├── bootp04.ico
│   │   │   ├── bootp05.ico
│   │   │   ├── bootp06.ico
│   │   │   ├── bootp07.ico
│   │   │   ├── chkbox.bmp
│   │   │   ├── client01.ico
│   │   │   ├── client02.ico
│   │   │   ├── client03.ico
│   │   │   ├── client04.ico
│   │   │   ├── cliopt01.ico
│   │   │   ├── cliopt02.ico
│   │   │   ├── cliopt03.ico
│   │   │   ├── cliopt04.ico
│   │   │   ├── cliopt05.ico
│   │   │   ├── cliopt06.ico
│   │   │   ├── cliopt07.ico
│   │   │   ├── cliopt08.ico
│   │   │   ├── cliopt09.ico
│   │   │   ├── dhcp.ico
│   │   │   ├── dhcp.rc2
│   │   │   ├── down.bmp
│   │   │   ├── downdis.bmp
│   │   │   ├── downfoc.bmp
│   │   │   ├── downinv.bmp
│   │   │   ├── excrng01.ico
│   │   │   ├── folder01.ico
│   │   │   ├── folder02.ico
│   │   │   ├── nodes16.bmp
│   │   │   ├── nodes32.bmp
│   │   │   ├── ntbanner.gif
│   │   │   ├── rescli01.ico
│   │   │   ├── rescli02.ico
│   │   │   ├── rescli03.ico
│   │   │   ├── reserv01.ico
│   │   │   ├── reserv02.ico
│   │   │   ├── reserv03.ico
│   │   │   ├── reserv04.ico
│   │   │   ├── reserv05.ico
│   │   │   ├── reserv06.ico
│   │   │   ├── root_lar.bmp
│   │   │   ├── root_sma.bmp
│   │   │   ├── scpbanr.bmp
│   │   │   ├── scpopt01.ico
│   │   │   ├── scpopt02.ico
│   │   │   ├── scpopt03.ico
│   │   │   ├── scpopt04.ico
│   │   │   ├── scpopt05.ico
│   │   │   ├── scpopt06.ico
│   │   │   ├── scpopt07.ico
│   │   │   ├── scpopt08.ico
│   │   │   ├── scpopt09.ico
│   │   │   ├── scpwater.bmp
│   │   │   ├── search.avi
│   │   │   ├── server01.ico
│   │   │   ├── server02.ico
│   │   │   ├── server03.ico
│   │   │   ├── server04.ico
│   │   │   ├── server05.ico
│   │   │   ├── server06.ico
│   │   │   ├── server07.ico
│   │   │   ├── server08.ico
│   │   │   ├── server09.ico
│   │   │   ├── srvbanr.bmp
│   │   │   ├── srvopt01.ico
│   │   │   ├── srvopt02.ico
│   │   │   ├── srvopt03.ico
│   │   │   ├── srvopt04.ico
│   │   │   ├── srvopt05.ico
│   │   │   ├── srvopt06.ico
│   │   │   ├── srvopt07.ico
│   │   │   ├── srvopt08.ico
│   │   │   ├── srvopt09.ico
│   │   │   ├── srvr.bmp
│   │   │   ├── srvrroll.bmp
│   │   │   ├── srvwater.bmp
│   │   │   ├── supscp01.ico
│   │   │   ├── supscp02.ico
│   │   │   ├── supscp03.ico
│   │   │   ├── supscp04.ico
│   │   │   ├── supscp05.ico
│   │   │   ├── supscp06.ico
│   │   │   ├── supscp07.ico
│   │   │   ├── supscp08.ico
│   │   │   ├── supscp09.ico
│   │   │   ├── supscp10.ico
│   │   │   ├── supscp11.ico
│   │   │   ├── supscp12.ico
│   │   │   ├── supscp13.ico
│   │   │   ├── supscp14.ico
│   │   │   ├── tool.bmp
│   │   │   ├── toolbar.bmp
│   │   │   ├── toolroll.bmp
│   │   │   ├── up.bmp
│   │   │   ├── updis.bmp
│   │   │   ├── upfoc.bmp
│   │   │   ├── upinv.bmp
│   │   │   ├── wlcm.bmp
│   │   │   └── wlcmroll.bmp
│   │   ├── addbootp.cpp
│   │   ├── addbootp.h
│   │   ├── addexcl.cpp
│   │   ├── addexcl.h
│   │   ├── addres.cpp
│   │   ├── addres.h
│   │   ├── addserv.cpp
│   │   ├── addserv.h
│   │   ├── addtoss.cpp
│   │   ├── addtoss.h
│   │   ├── bootppp.cpp
│   │   ├── bootppp.h
│   │   ├── classed.c
│   │   ├── classed.h
│   │   ├── classes.cpp
│   │   ├── classes.h
│   │   ├── classmod.cpp
│   │   ├── classmod.h
│   │   ├── cred.cpp
│   │   ├── cred.h
│   │   ├── croot.cpp
│   │   ├── croot.h
│   │   ├── dhcp_server_tools_component_description.htm
│   │   ├── dhcp_server_tools_{1377c0a4-7dc6-4e24-944a-3eb7153eed27}.sld
│   │   ├── dhcpcomp.cpp
│   │   ├── dhcpcomp.h
│   │   ├── dhcphand.cpp
│   │   ├── dhcphand.h
│   │   ├── dhcpopt.csv
│   │   ├── dhcpopt.mc
│   │   ├── dhcpopt.xls
│   │   ├── dhcpsnap.cpp
│   │   ├── dhcpsnap.def
│   │   ├── dhcpsnap.h
│   │   ├── dhcpsnap.rc
│   │   ├── dlgbined.cpp
│   │   ├── dlgbined.h
│   │   ├── dlgdefop.cpp
│   │   ├── dlgdefop.h
│   │   ├── dlgdval.cpp
│   │   ├── dlgdval.h
│   │   ├── dlgiparr.cpp
│   │   ├── dlgiparr.h
│   │   ├── dlgrecon.cpp
│   │   ├── dlgrecon.h
│   │   ├── dnsprop.cpp
│   │   ├── dnsprop.h
│   │   ├── dohm.cmd
│   │   ├── general.cpp
│   │   ├── general.h
│   │   ├── guids.cpp
│   │   ├── helparr.h
│   │   ├── listview.cpp
│   │   ├── listview.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── miscres.h
│   │   ├── mscope.cpp
│   │   ├── mscope.h
│   │   ├── mscopepp.cpp
│   │   ├── mscopepp.h
│   │   ├── mscopwiz.cpp
│   │   ├── mscopwiz.h
│   │   ├── mscpstat.cpp
│   │   ├── mscpstat.h
│   │   ├── nodes.cpp
│   │   ├── nodes.h
│   │   ├── optcfg.cpp
│   │   ├── optcfg.h
│   │   ├── options.h
│   │   ├── rclntpp.cpp
│   │   ├── rclntpp.h
│   │   ├── resource.h
│   │   ├── scope.cpp
│   │   ├── scope.h
│   │   ├── scopepp.cpp
│   │   ├── scopepp.h
│   │   ├── scopewiz.cpp
│   │   ├── scopewiz.h
│   │   ├── scopstat.cpp
│   │   ├── scopstat.h
│   │   ├── servbind.cpp
│   │   ├── servbind.h
│   │   ├── servbrow.cpp
│   │   ├── servbrow.h
│   │   ├── server.cpp
│   │   ├── server.h
│   │   ├── servpp.cpp
│   │   ├── servpp.h
│   │   ├── servstat.cpp
│   │   ├── servstat.h
│   │   ├── sources
│   │   ├── sscoppp.cpp
│   │   ├── sscoppp.h
│   │   ├── sscopwiz.cpp
│   │   ├── sscopwiz.h
│   │   ├── sscpstat.cpp
│   │   ├── sscpstat.h
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── utils.cpp
│   │   ├── utils.h
│   │   ├── wsockmsg.h
│   │   └── wsockmsg.rc
│   ├── dialinusr/
│   │   ├── res/
│   │   │   ├── logmoon.ico
│   │   │   ├── logsun.ico
│   │   │   └── tryras.ico
│   │   ├── dialin.cpp
│   │   ├── dialin.h
│   │   ├── dlgdial.cpp
│   │   ├── dlgdial.h
│   │   ├── dlgfilt.cpp
│   │   ├── dlgfilt.h
│   │   ├── dlgiasadd.cpp
│   │   ├── dlgiasadd.h
│   │   ├── dlgprof.cpp
│   │   ├── dlgprof.h
│   │   ├── dlgroute.cpp
│   │   ├── dlgroute.h
│   │   ├── helper.cpp
│   │   ├── helper.h
│   │   ├── hlptable.cpp
│   │   ├── hlptable.h
│   │   ├── iashelper.cpp
│   │   ├── iashelper.h
│   │   ├── iasprofa.cpp
│   │   ├── iasprofa.h
│   │   ├── icon1.ico
│   │   ├── listctrl.h
│   │   ├── makefile
│   │   ├── pgauthen.cpp
│   │   ├── pgauthen.h
│   │   ├── pgauthen2k.cpp
│   │   ├── pgauthen2k.h
│   │   ├── pgconst.cpp
│   │   ├── pgconst.h
│   │   ├── pgencryp.cpp
│   │   ├── pgencryp.h
│   │   ├── pgiasadv.cpp
│   │   ├── pgiasadv.h
│   │   ├── pgmulnk.cpp
│   │   ├── pgmulnk.h
│   │   ├── pgnetwk.cpp
│   │   ├── pgnetwk.h
│   │   ├── pgtunnel.cpp
│   │   ├── pgtunnel.h
│   │   ├── profsht.cpp
│   │   ├── profsht.h
│   │   ├── rasdial.cpp
│   │   ├── rasdial.h
│   │   ├── rasprof.cpp
│   │   ├── rasprof.h
│   │   ├── rasuser.cpp
│   │   ├── rasuser.def
│   │   ├── rasuser.idl
│   │   ├── rasuser.rc
│   │   ├── rasuser.rgs
│   │   ├── resource.h
│   │   ├── sdowrap.cpp
│   │   ├── sdowrap.h
│   │   ├── sharesdo.cpp
│   │   ├── sharesdo.h
│   │   ├── sources
│   │   ├── stdafx.h
│   │   ├── vendors.cpp
│   │   └── vendors.h
│   ├── idl/
│   │   ├── cfgobj.h
│   │   ├── makefile
│   │   ├── mprsnap.idl
│   │   ├── router.idl
│   │   ├── rrascfg.idl
│   │   ├── sources
│   │   └── wins.idl
│   ├── ipsecmon/
│   │   ├── res/
│   │   │   ├── client01.ico
│   │   │   ├── filter.ico
│   │   │   ├── folder01.ico
│   │   │   ├── folder02.ico
│   │   │   ├── ipsecmon.ico
│   │   │   ├── ntbanner.gif
│   │   │   ├── policy.ico
│   │   │   ├── root_lar.bmp
│   │   │   ├── root_sma.bmp
│   │   │   ├── server01.ico
│   │   │   ├── server02.ico
│   │   │   ├── server03.ico
│   │   │   ├── server04.ico
│   │   │   ├── srvr.bmp
│   │   │   ├── srvrroll.bmp
│   │   │   ├── tool.bmp
│   │   │   ├── toolroll.bmp
│   │   │   ├── wlcm.bmp
│   │   │   └── wlcmroll.bmp
│   │   ├── addserv.cpp
│   │   ├── addserv.h
│   │   ├── dlgaddm.cpp
│   │   ├── dlgaddm.h
│   │   ├── fltrnode.cpp
│   │   ├── fltrnode.h
│   │   ├── fltrpp.cpp
│   │   ├── fltrpp.h
│   │   ├── gtusrdlg.h
│   │   ├── guids.cpp
│   │   ├── harray.cpp
│   │   ├── harray.h
│   │   ├── ipctrl.cpp
│   │   ├── ipctrl.h
│   │   ├── ipsmcomp.cpp
│   │   ├── ipsmcomp.h
│   │   ├── ipsmhand.cpp
│   │   ├── ipsmhand.h
│   │   ├── ipsmhelp.h
│   │   ├── ipsmsnap.cpp
│   │   ├── ipsmsnap.def
│   │   ├── ipsmsnap.h
│   │   ├── ipsmsnap.rc
│   │   ├── makefile
│   │   ├── mdlsdlg.cpp
│   │   ├── mdlsdlg.h
│   │   ├── mmauthpp.cpp
│   │   ├── mmauthpp.h
│   │   ├── mmfltr.cpp
│   │   ├── mmfltr.h
│   │   ├── mmfltrpp.cpp
│   │   ├── mmfltrpp.h
│   │   ├── mmpol.cpp
│   │   ├── mmpol.h
│   │   ├── mmpolpp.cpp
│   │   ├── mmpolpp.h
│   │   ├── mmsa.cpp
│   │   ├── mmsa.h
│   │   ├── mmsapp.cpp
│   │   ├── mmsapp.h
│   │   ├── mmspfltr.cpp
│   │   ├── mmspfltr.h
│   │   ├── modenode.cpp
│   │   ├── modenode.h
│   │   ├── qmpol.cpp
│   │   ├── qmpol.h
│   │   ├── qmpolpp.cpp
│   │   ├── qmpolpp.h
│   │   ├── qmsa.cpp
│   │   ├── qmsa.h
│   │   ├── qmsapp.cpp
│   │   ├── qmsapp.h
│   │   ├── resource.h
│   │   ├── root.cpp
│   │   ├── root.h
│   │   ├── server.cpp
│   │   ├── server.h
│   │   ├── servpp.cpp
│   │   ├── servpp.h
│   │   ├── sfltnode.cpp
│   │   ├── sfltnode.h
│   │   ├── sources
│   │   ├── spddb.cpp
│   │   ├── spddb.h
│   │   ├── spdutil.cpp
│   │   ├── spdutil.h
│   │   ├── srchfltr.cpp
│   │   ├── srchfltr.h
│   │   ├── srchmflt.cpp
│   │   ├── srchmflt.h
│   │   ├── stats.cpp
│   │   ├── stats.h
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── ipxsnap/
│   │   ├── res/
│   │   │   ├── check.ico
│   │   │   ├── nodes16.bmp
│   │   │   ├── nodes32.bmp
│   │   │   ├── protocol.ico
│   │   │   ├── sample.ico
│   │   │   └── uncheck.ico
│   │   ├── globals.cpp
│   │   ├── globals.h
│   │   ├── images.h
│   │   ├── ipxadmin.cpp
│   │   ├── ipxadmin.h
│   │   ├── ipxcomp.cpp
│   │   ├── ipxcomp.h
│   │   ├── ipxconn.cpp
│   │   ├── ipxconn.h
│   │   ├── ipxface.cpp
│   │   ├── ipxface.h
│   │   ├── ipxguid.c
│   │   ├── ipxguid.h
│   │   ├── ipxhelp.cpp
│   │   ├── ipxroot.cpp
│   │   ├── ipxroot.h
│   │   ├── ipxsnap.cpp
│   │   ├── ipxsnap.def
│   │   ├── ipxsnap.hm
│   │   ├── ipxsnap.rc
│   │   ├── ipxstaticnbname.cpp
│   │   ├── ipxstaticnbname.h
│   │   ├── ipxstaticroute.cpp
│   │   ├── ipxstaticroute.h
│   │   ├── ipxstaticsvc.cpp
│   │   ├── ipxstaticsvc.h
│   │   ├── ipxstats.cpp
│   │   ├── ipxstats.h
│   │   ├── ipxstrm.cpp
│   │   ├── ipxstrm.h
│   │   ├── ipxutil.cpp
│   │   ├── ipxutil.h
│   │   ├── makefile
│   │   ├── nbprop.cpp
│   │   ├── nbprop.h
│   │   ├── nbview.cpp
│   │   ├── nbview.h
│   │   ├── resource.h
│   │   ├── ripcomp.cpp
│   │   ├── ripcomp.h
│   │   ├── ripprop.cpp
│   │   ├── ripprop.h
│   │   ├── riproot.cpp
│   │   ├── riproot.h
│   │   ├── ripstats.cpp
│   │   ├── ripstats.h
│   │   ├── ripstrm.cpp
│   │   ├── ripstrm.h
│   │   ├── ripview.cpp
│   │   ├── ripview.h
│   │   ├── root.cpp
│   │   ├── root.h
│   │   ├── rtfltdlg.cpp
│   │   ├── rtfltdlg.h
│   │   ├── sapcomp.cpp
│   │   ├── sapcomp.h
│   │   ├── sapprop.cpp
│   │   ├── sapprop.h
│   │   ├── saproot.cpp
│   │   ├── saproot.h
│   │   ├── sapstats.cpp
│   │   ├── sapstats.h
│   │   ├── sapstrm.cpp
│   │   ├── sapstrm.h
│   │   ├── sapview.cpp
│   │   ├── sapview.h
│   │   ├── snview.cpp
│   │   ├── snview.h
│   │   ├── sources
│   │   ├── srview.cpp
│   │   ├── srview.h
│   │   ├── ssview.cpp
│   │   ├── ssview.h
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── strings.cpp
│   │   ├── strings.h
│   │   ├── summary.cpp
│   │   ├── summary.h
│   │   ├── sumprop.cpp
│   │   ├── sumprop.h
│   │   ├── svfltdlg.cpp
│   │   └── svfltdlg.h
│   ├── mprinc/
│   │   ├── filter.h
│   │   ├── info.h
│   │   ├── infobase.h
│   │   ├── mprfltr.h
│   │   ├── reg.h
│   │   ├── rtrguid.h
│   │   ├── rtrlist.h
│   │   └── rtrutil.h
│   ├── mprsnap/
│   │   ├── res/
│   │   │   ├── check.ico
│   │   │   ├── configure.htm
│   │   │   ├── critical.ico
│   │   │   ├── domain01.ico
│   │   │   ├── folder01.ico
│   │   │   ├── folder02.ico
│   │   │   ├── infos.ico
│   │   │   ├── net01.ico
│   │   │   ├── net02.ico
│   │   │   ├── net03.ico
│   │   │   ├── ntbanner.gif
│   │   │   ├── protocol.ico
│   │   │   ├── root_lar.bmp
│   │   │   ├── root_sma.bmp
│   │   │   ├── sample.ico
│   │   │   ├── server01.ico
│   │   │   ├── server02.ico
│   │   │   ├── server03.ico
│   │   │   ├── server04.ico
│   │   │   ├── server05.ico
│   │   │   ├── server06.ico
│   │   │   ├── server2.ico
│   │   │   ├── server3.ico
│   │   │   ├── srvr.bmp
│   │   │   ├── srvrroll.bmp
│   │   │   ├── tool.bmp
│   │   │   ├── toolroll.bmp
│   │   │   ├── uncheck.ico
│   │   │   ├── warning.ico
│   │   │   ├── warns.ico
│   │   │   ├── welcome.htm
│   │   │   ├── wlcm.bmp
│   │   │   ├── wlcmroll.bmp
│   │   │   ├── wzbanner.bmp
│   │   │   └── wzwater.bmp
│   │   ├── addrpool.cpp
│   │   ├── addrpool.h
│   │   ├── aggwrap.cpp
│   │   ├── atlimpl.cpp
│   │   ├── atlkcomp.cpp
│   │   ├── atlkcomp.h
│   │   ├── atlkenv.cpp
│   │   ├── atlkenv.h
│   │   ├── atlkprop.cpp
│   │   ├── atlkprop.h
│   │   ├── atlkroot.cpp
│   │   ├── atlkroot.h
│   │   ├── atlkstat.cpp
│   │   ├── atlkstat.h
│   │   ├── atlkstrm.cpp
│   │   ├── atlkstrm.h
│   │   ├── atlkview.cpp
│   │   ├── atlkview.h
│   │   ├── cnctdlg.cpp
│   │   ├── cnctdlg.h
│   │   ├── cncting.cpp
│   │   ├── cncting.h
│   │   ├── conndlg.cpp
│   │   ├── conndlg.h
│   │   ├── cservice.cpp
│   │   ├── cservice.h
│   │   ├── dialin.cpp
│   │   ├── dialin.h
│   │   ├── dlgadv.cpp
│   │   ├── dlgadv.h
│   │   ├── dlggen.cpp
│   │   ├── dlggen.h
│   │   ├── dmvcomp.cpp
│   │   ├── dmvcomp.h
│   │   ├── dmvroot.cpp
│   │   ├── dmvroot.h
│   │   ├── dmvstrm.cpp
│   │   ├── dmvstrm.h
│   │   ├── dvsview.cpp
│   │   ├── dvsview.h
│   │   ├── enum.cpp
│   │   ├── globals.cpp
│   │   ├── globals.h
│   │   ├── helper.cpp
│   │   ├── helper.h
│   │   ├── iface.cpp
│   │   ├── iface.h
│   │   ├── ifadmin.cpp
│   │   ├── ifadmin.h
│   │   ├── images.h
│   │   ├── info.cpp
│   │   ├── infobase.cpp
│   │   ├── infoi.h
│   │   ├── infopriv.cpp
│   │   ├── infopriv.h
│   │   ├── isbound.cpp
│   │   ├── machine.cpp
│   │   ├── machine.h
│   │   ├── makefile
│   │   ├── mprsnap.def
│   │   ├── msgdlg.cpp
│   │   ├── msgdlg.h
│   │   ├── mstatus.cpp
│   │   ├── mstatus.h
│   │   ├── ndisutil.cpp
│   │   ├── ndisutil.h
│   │   ├── portdlg.cpp
│   │   ├── portdlg.h
│   │   ├── ports.cpp
│   │   ├── ports.h
│   │   ├── qryfrm.cpp
│   │   ├── qryfrm.h
│   │   ├── radbal.cpp
│   │   ├── radbal.h
│   │   ├── radcfg.cpp
│   │   ├── radcfg.h
│   │   ├── raputil.cpp
│   │   ├── raputil.h
│   │   ├── refrate.cpp
│   │   ├── refrate.h
│   │   ├── refresh.cpp
│   │   ├── refresh.h
│   │   ├── reg.cpp
│   │   ├── resource.h
│   │   ├── root.cpp
│   │   ├── root.h
│   │   ├── rrasmgmt.sld
│   │   ├── rrasmgmt_ipx.sld
│   │   ├── rrasqry.cpp
│   │   ├── rrasqry.h
│   │   ├── rraswiz.cpp
│   │   ├── rraswiz.h
│   │   ├── rraswiz.rc
│   │   ├── rtrcfg.cpp
│   │   ├── rtrcfg.h
│   │   ├── rtrdata.cpp
│   │   ├── rtrdata.h
│   │   ├── rtrguid.c
│   │   ├── rtrhelp.cpp
│   │   ├── rtrsnap.cpp
│   │   ├── rtrsnap.hm
│   │   ├── rtrsnap.rc
│   │   ├── rtrstrm.cpp
│   │   ├── rtrstrm.h
│   │   ├── rtrutil.cpp
│   │   ├── rtrutilp.h
│   │   ├── rtrwiz.cpp
│   │   ├── rtrwiz.h
│   │   ├── selfreg.inf
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── strings.cpp
│   │   └── strings.h
│   ├── pubidls/
│   │   ├── makefile
│   │   ├── rrasui.idl
│   │   └── sources
│   ├── remrras/
│   │   ├── idl/
│   │   │   ├── makefile
│   │   │   ├── remras.idl
│   │   │   └── sources
│   │   ├── inc/
│   │   │   └── rrasutil.h
│   │   ├── prxydll/
│   │   │   ├── dlldata_stub.c
│   │   │   ├── makefile
│   │   │   ├── remcfg.rgs
│   │   │   ├── remras.rc
│   │   │   ├── remras_p_stub.c
│   │   │   ├── remrras.rgs
│   │   │   ├── resource.h
│   │   │   ├── rrasprxy.cpp
│   │   │   ├── rrasprxy.def
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── rrasuid/
│   │   │   ├── makefile
│   │   │   ├── remras_i_stub.c
│   │   │   └── sources
│   │   ├── server/
│   │   │   ├── bindobj.cpp
│   │   │   ├── bindobj.h
│   │   │   ├── makefile
│   │   │   ├── nccom.h
│   │   │   ├── ncnetcfg.cpp
│   │   │   ├── ncnetcfg.h
│   │   │   ├── ncutil.cpp
│   │   │   ├── ncutil.h
│   │   │   ├── ndisutil.cpp
│   │   │   ├── ndisutil.h
│   │   │   ├── netinfid.cpp
│   │   │   ├── remcfg.cpp
│   │   │   ├── remcfg.h
│   │   │   ├── remcfg.rgs
│   │   │   ├── remrras.cpp
│   │   │   ├── remrras.rc
│   │   │   ├── remrras.rgs
│   │   │   ├── remrrasps.def
│   │   │   ├── resource.h
│   │   │   ├── rtrstr.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── update.cpp
│   │   │   ├── update.h
│   │   │   └── ustringp.h
│   │   └── dirs
│   ├── rtrfiltr/
│   │   ├── res/
│   │   │   └── rtrfiltr.rc2
│   │   ├── datafmt.cpp
│   │   ├── datafmt.h
│   │   ├── fltrhelp.cpp
│   │   ├── ipadd.cpp
│   │   ├── ipadd.h
│   │   ├── ipcfg.cpp
│   │   ├── ipfltr.cpp
│   │   ├── ipfltr.h
│   │   ├── ipxadd.cpp
│   │   ├── ipxadd.h
│   │   ├── ipxcfg.cpp
│   │   ├── ipxfltr.cpp
│   │   ├── ipxfltr.h
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── rtradmin.hm
│   │   ├── rtrfiltr.cpp
│   │   ├── rtrfiltr.def
│   │   ├── rtrfiltr.h
│   │   ├── rtrfiltr.hm
│   │   ├── rtrfiltr.rc
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── rtrlib/
│   │   ├── res/
│   │   │   ├── images.bmp
│   │   │   ├── net02.ico
│   │   │   ├── net03.ico
│   │   │   └── protocol.ico
│   │   ├── add.cpp
│   │   ├── add.h
│   │   ├── basecon.cpp
│   │   ├── basecon.h
│   │   ├── basertr.cpp
│   │   ├── basertr.h
│   │   ├── dumbprop.cpp
│   │   ├── dumbprop.h
│   │   ├── format.cpp
│   │   ├── format.h
│   │   ├── ipctrl.cpp
│   │   ├── ipctrl.h
│   │   ├── lsa.c
│   │   ├── lsa.h
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── rtrcomn.cpp
│   │   ├── rtrcomn.h
│   │   ├── rtrerr.cpp
│   │   ├── rtrerr.h
│   │   ├── rtrlib.h
│   │   ├── rtrlib.rc
│   │   ├── rtrres.h
│   │   ├── rtrsheet.cpp
│   │   ├── rtrsheet.h
│   │   ├── rtrstr.cpp
│   │   ├── rtrstr.h
│   │   ├── rtrui.cpp
│   │   ├── rtrui.h
│   │   ├── sheet.cpp
│   │   ├── sheet.h
│   │   ├── sources
│   │   ├── stdafx.h
│   │   ├── strmap.cpp
│   │   ├── strmap.h
│   │   ├── ustringp.cpp
│   │   └── ustringp.h
│   ├── snmp/
│   │   ├── res/
│   │   │   ├── nodes16.bmp
│   │   │   └── nodes32.bmp
│   │   ├── handler.cpp
│   │   ├── handler.h
│   │   ├── helparr.h
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── resource.hm
│   │   ├── snmp_cn.h
│   │   ├── snmpclst.cpp
│   │   ├── snmpclst.h
│   │   ├── snmpcomp.cpp
│   │   ├── snmpcomp.h
│   │   ├── snmppp.cpp
│   │   ├── snmppp.h
│   │   ├── snmpsnap.aps
│   │   ├── snmpsnap.clw
│   │   ├── snmpsnap.cpp
│   │   ├── snmpsnap.def
│   │   ├── snmpsnap.dsp
│   │   ├── snmpsnap.h
│   │   ├── snmpsnap.rc
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   └── stub_extract_string.cpp
│   ├── tapi/
│   │   ├── res/
│   │   │   ├── client01.ico
│   │   │   ├── folder01.ico
│   │   │   ├── folder02.ico
│   │   │   ├── nodes16.bmp
│   │   │   ├── nodes32.bmp
│   │   │   ├── ntbanner.gif
│   │   │   ├── root_lar.bmp
│   │   │   ├── root_sma.bmp
│   │   │   ├── server01.ico
│   │   │   ├── server02.ico
│   │   │   ├── server03.ico
│   │   │   ├── server04.ico
│   │   │   ├── srvr.bmp
│   │   │   ├── srvrroll.bmp
│   │   │   ├── tapi.ico
│   │   │   ├── telephon.ico
│   │   │   ├── tool.bmp
│   │   │   ├── toolroll.bmp
│   │   │   ├── wlcm.bmp
│   │   │   └── wlcmroll.bmp
│   │   ├── dlgaddm.cpp
│   │   ├── dlgaddm.h
│   │   ├── dohm.cmd
│   │   ├── drivers.cpp
│   │   ├── drivers.h
│   │   ├── dynamlnk.cpp
│   │   ├── dynamlnk.h
│   │   ├── edituser.cpp
│   │   ├── edituser.h
│   │   ├── gtusrdlg.h
│   │   ├── guids.cpp
│   │   ├── harray.cpp
│   │   ├── harray.h
│   │   ├── lsastuff.cpp
│   │   ├── makefile
│   │   ├── nodes.cpp
│   │   ├── nodes.h
│   │   ├── provider.cpp
│   │   ├── provider.h
│   │   ├── resource.h
│   │   ├── root.cpp
│   │   ├── root.h
│   │   ├── server.cpp
│   │   ├── server.h
│   │   ├── servpp.cpp
│   │   ├── servpp.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── tapicomp.cpp
│   │   ├── tapicomp.h
│   │   ├── tapidb.cpp
│   │   ├── tapidb.h
│   │   ├── tapihand.cpp
│   │   ├── tapihand.h
│   │   ├── tapihelp.h
│   │   ├── tapisnap.cpp
│   │   ├── tapisnap.def
│   │   ├── tapisnap.h
│   │   └── tapisnap.rc
│   ├── tfscore/
│   │   ├── res/
│   │   │   ├── prog00.ico
│   │   │   ├── prog01.ico
│   │   │   ├── prog02.ico
│   │   │   ├── prog03.ico
│   │   │   ├── prog04.ico
│   │   │   ├── prog05.ico
│   │   │   ├── prog06.ico
│   │   │   ├── prog07.ico
│   │   │   ├── prog08.ico
│   │   │   ├── prog09.ico
│   │   │   ├── prog10.ico
│   │   │   └── prog11.ico
│   │   ├── alloc.cpp
│   │   ├── alloc.h
│   │   ├── cluster.cpp
│   │   ├── cluster.h
│   │   ├── compdata.cpp
│   │   ├── compdata.h
│   │   ├── compont.cpp
│   │   ├── compont.h
│   │   ├── dbgutil.cpp
│   │   ├── dbgutil.h
│   │   ├── dynamlnk.cpp
│   │   ├── dynamlnk.h
│   │   ├── errutil.cpp
│   │   ├── errutil.h
│   │   ├── extract.cpp
│   │   ├── extract.h
│   │   ├── ipadd.h
│   │   ├── ipaddr.cpp
│   │   ├── ipaddr.h
│   │   ├── main.cpp
│   │   ├── makefile
│   │   ├── oleint.h
│   │   ├── register.cpp
│   │   ├── register.h
│   │   ├── resource.h
│   │   ├── service.cpp
│   │   ├── service.h
│   │   ├── sources
│   │   ├── std.h
│   │   ├── stdafx.h
│   │   ├── svcctrl.cpp
│   │   ├── svcctrl.h
│   │   ├── tfschar.cpp
│   │   ├── tfschar.h
│   │   ├── tfscore.def
│   │   ├── tfscore.h
│   │   ├── tfscore.rc
│   │   ├── tfsguid.c
│   │   ├── tfsguid.h
│   │   ├── tfsint.h
│   │   ├── tfsnode.cpp
│   │   ├── tfsnode.h
│   │   ├── tfsres.h
│   │   ├── tregkey.cpp
│   │   ├── tregkey.h
│   │   ├── util.cpp
│   │   └── util.h
│   ├── wins/
│   │   ├── res/
│   │   │   ├── actreg01.ico
│   │   │   ├── actreg02.ico
│   │   │   ├── actreg03.ico
│   │   │   ├── actreg04.ico
│   │   │   ├── chkbox.bmp
│   │   │   ├── client01.ico
│   │   │   ├── client02.ico
│   │   │   ├── dhcp.rc2
│   │   │   ├── down.bmp
│   │   │   ├── downdis.bmp
│   │   │   ├── downfoc.bmp
│   │   │   ├── downinv.bmp
│   │   │   ├── icon1.ico
│   │   │   ├── icon19.ico
│   │   │   ├── icon20.ico
│   │   │   ├── nodes16.bmp
│   │   │   ├── nodes32.bmp
│   │   │   ├── ntbanner.gif
│   │   │   ├── partnr01.ico
│   │   │   ├── replic01.ico
│   │   │   ├── replic02.ico
│   │   │   ├── replic03.ico
│   │   │   ├── replic04.ico
│   │   │   ├── replic05.ico
│   │   │   ├── replic06.ico
│   │   │   ├── root_lar.bmp
│   │   │   ├── root_sma.bmp
│   │   │   ├── search.avi
│   │   │   ├── server01.ico
│   │   │   ├── server02.ico
│   │   │   ├── server03.ico
│   │   │   ├── server04.ico
│   │   │   ├── server05.ico
│   │   │   ├── srvr.bmp
│   │   │   ├── srvrroll.bmp
│   │   │   ├── tool.bmp
│   │   │   ├── toolbar1.bmp
│   │   │   ├── toolbar2.bmp
│   │   │   ├── toolroll.bmp
│   │   │   ├── up.bmp
│   │   │   ├── updis.bmp
│   │   │   ├── upfoc.bmp
│   │   │   ├── upinv.bmp
│   │   │   ├── wins.ico
│   │   │   ├── wlcm.bmp
│   │   │   └── wlcmroll.bmp
│   │   ├── actreg.cpp
│   │   ├── actreg.h
│   │   ├── chkrgdlg.cpp
│   │   ├── chkrgdlg.h
│   │   ├── common.h
│   │   ├── config.cpp
│   │   ├── config.h
│   │   ├── cprogdlg.cpp
│   │   ├── cprogdlg.h
│   │   ├── delowner.cpp
│   │   ├── delowner.h
│   │   ├── delrcdlg.cpp
│   │   ├── delrcdlg.h
│   │   ├── dhcp.h
│   │   ├── dynrecpp.cpp
│   │   ├── dynrecpp.h
│   │   ├── fndrcdlg.cpp
│   │   ├── fndrcdlg.h
│   │   ├── getipadd.cpp
│   │   ├── getipadd.h
│   │   ├── getnetbi.cpp
│   │   ├── getnetbi.h
│   │   ├── guid.cpp
│   │   ├── harray.cpp
│   │   ├── harray.h
│   │   ├── helparr.h
│   │   ├── ipadddlg.cpp
│   │   ├── ipadddlg.h
│   │   ├── ipaddres.h
│   │   ├── ipctrl.cpp
│   │   ├── ipctrl.h
│   │   ├── ipnamepr.cpp
│   │   ├── ipnamepr.h
│   │   ├── listview.cpp
│   │   ├── listview.h
│   │   ├── loadrecs.cpp
│   │   ├── loadrecs.h
│   │   ├── makefile
│   │   ├── memmngr.cpp
│   │   ├── memmngr.h
│   │   ├── multip.cpp
│   │   ├── multip.h
│   │   ├── nodes.cpp
│   │   ├── nodes.h
│   │   ├── pushtrig.cpp
│   │   ├── pushtrig.h
│   │   ├── repnodpp.cpp
│   │   ├── repnodpp.h
│   │   ├── reppart.cpp
│   │   ├── reppart.h
│   │   ├── repprtpp.cpp
│   │   ├── repprtpp.h
│   │   ├── resource.h
│   │   ├── root.cpp
│   │   ├── root.h
│   │   ├── server.cpp
│   │   ├── server.h
│   │   ├── snappp.cpp
│   │   ├── snappp.h
│   │   ├── sources
│   │   ├── srvlatpp.cpp
│   │   ├── srvlatpp.h
│   │   ├── statmap.cpp
│   │   ├── statmap.h
│   │   ├── statmapp.cpp
│   │   ├── statmapp.h
│   │   ├── statndpp.cpp
│   │   ├── statndpp.h
│   │   ├── statnode.cpp
│   │   ├── statnode.h
│   │   ├── status.cpp
│   │   ├── status.h
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── svrstats.cpp
│   │   ├── svrstats.h
│   │   ├── verify.c
│   │   ├── verify.h
│   │   ├── vrfysrv.cpp
│   │   ├── vrfysrv.h
│   │   ├── winscomp.cpp
│   │   ├── winscomp.h
│   │   ├── winsdb.cpp
│   │   ├── winsdb.h
│   │   ├── winshand.cpp
│   │   ├── winshand.h
│   │   ├── winsmon.h
│   │   ├── winssnap.cpp
│   │   ├── winssnap.def
│   │   ├── winssnap.h
│   │   ├── winssnap.rc
│   │   ├── winssup.cpp
│   │   └── winssup.h
│   └── dirs
├── ndis/
│   ├── lib/
│   │   ├── makefile
│   │   ├── ndisapi.c
│   │   ├── nthlpr.c
│   │   └── sources
│   ├── loopback/
│   │   ├── debug.h
│   │   ├── lbmini.c
│   │   ├── lbmini.h
│   │   ├── loop.rc
│   │   ├── makefile
│   │   ├── precomp.h
│   │   └── sources
│   ├── pnptst/
│   │   ├── makefile
│   │   ├── netpnp.c
│   │   ├── netpnp.rc
│   │   ├── sources
│   │   └── winstuff.c
│   ├── samples/
│   │   ├── coisdn/
│   │   │   ├── adapter.c
│   │   │   ├── adapter.h
│   │   │   ├── bchannel.c
│   │   │   ├── bchannel.h
│   │   │   ├── callmgr.c
│   │   │   ├── callmgr.h
│   │   │   ├── card.c
│   │   │   ├── card.h
│   │   │   ├── coisdn.htm
│   │   │   ├── coisdn.inf
│   │   │   ├── coisdn.rc
│   │   │   ├── dchannel.c
│   │   │   ├── dchannel.h
│   │   │   ├── interupt.c
│   │   │   ├── keywords.h
│   │   │   ├── makefile
│   │   │   ├── miniport.c
│   │   │   ├── miniport.h
│   │   │   ├── port.c
│   │   │   ├── port.h
│   │   │   ├── receive.c
│   │   │   ├── request.c
│   │   │   ├── sources
│   │   │   ├── tpidebug.c
│   │   │   ├── tpidebug.h
│   │   │   ├── tpimem.c
│   │   │   ├── tpimem.h
│   │   │   ├── tpiparam.c
│   │   │   ├── tpiparam.h
│   │   │   ├── transmit.c
│   │   │   ├── vlang.h
│   │   │   ├── vprodnum.h
│   │   │   ├── vproduct.h
│   │   │   ├── vproduct.rc
│   │   │   ├── vtarget.h
│   │   │   ├── vtarget.rc
│   │   │   ├── vtargnum.h
│   │   │   └── vvendor.h
│   │   ├── im/
│   │   │   ├── memphis/
│   │   │   │   ├── passtm.inf
│   │   │   │   └── passtp.inf
│   │   │   ├── makefile
│   │   │   ├── miniport.c
│   │   │   ├── netsf.inf
│   │   │   ├── netsf_m.inf
│   │   │   ├── passthru.c
│   │   │   ├── passthru.h
│   │   │   ├── passthru.htm
│   │   │   ├── passthru.rc
│   │   │   ├── precomp.h
│   │   │   ├── protocol.c
│   │   │   └── sources
│   │   ├── isdnwan/
│   │   │   ├── adapter.c
│   │   │   ├── adapter.h
│   │   │   ├── bchannel.c
│   │   │   ├── bchannel.h
│   │   │   ├── card.c
│   │   │   ├── card.h
│   │   │   ├── dchannel.c
│   │   │   ├── dchannel.h
│   │   │   ├── interupt.c
│   │   │   ├── isdnwan.htm
│   │   │   ├── isdnwan.inf
│   │   │   ├── isdnwan.rc
│   │   │   ├── keywords.h
│   │   │   ├── link.c
│   │   │   ├── link.h
│   │   │   ├── makefile
│   │   │   ├── miniport.c
│   │   │   ├── miniport.h
│   │   │   ├── port.c
│   │   │   ├── port.h
│   │   │   ├── receive.c
│   │   │   ├── request.c
│   │   │   ├── sources
│   │   │   ├── tpidebug.c
│   │   │   ├── tpidebug.h
│   │   │   ├── tpimem.c
│   │   │   ├── tpimem.h
│   │   │   ├── tpiparam.c
│   │   │   ├── tpiparam.h
│   │   │   ├── transmit.c
│   │   │   ├── tspi.c
│   │   │   ├── tspi.h
│   │   │   ├── tspiaddr.c
│   │   │   ├── tspicall.c
│   │   │   ├── tspidev.c
│   │   │   ├── tspiline.c
│   │   │   ├── vlang.h
│   │   │   ├── vprodnum.h
│   │   │   ├── vproduct.h
│   │   │   ├── vproduct.rc
│   │   │   ├── vtarget.h
│   │   │   ├── vtarget.rc
│   │   │   ├── vtargnum.h
│   │   │   └── vvendor.h
│   │   ├── muxim/
│   │   │   ├── makefile
│   │   │   ├── miniport.c
│   │   │   ├── mux.c
│   │   │   ├── mux.h
│   │   │   ├── mux.htm
│   │   │   ├── mux.rc
│   │   │   ├── mux_mp.inf
│   │   │   ├── muxp.inf
│   │   │   ├── precomp.h
│   │   │   ├── protocol.c
│   │   │   ├── public.h
│   │   │   └── sources
│   │   └── dirs
│   ├── sys/
│   │   ├── mp/
│   │   │   ├── makefile
│   │   │   ├── ndis.htm
│   │   │   ├── ndis.prf
│   │   │   ├── ndis_{25204615-a977-4d0b-8956-df1504e82c21}.sld
│   │   │   └── sources
│   │   ├── ndiskd/
│   │   │   ├── makefile
│   │   │   ├── ndiskd.c
│   │   │   ├── ndiskd.def
│   │   │   ├── ndiskd.h
│   │   │   ├── ndiskd.rc
│   │   │   └── sources
│   │   ├── ndissym/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── ndissym.c
│   │   │   └── sources
│   │   ├── afilter.c
│   │   ├── bus.c
│   │   ├── cdata.c
│   │   ├── common.c
│   │   ├── config.c
│   │   ├── configm.c
│   │   ├── cprotos.h
│   │   ├── data.c
│   │   ├── data.h
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── dma.c
│   │   ├── efilter.c
│   │   ├── ffilter.c
│   │   ├── filter.h
│   │   ├── fsbpool.c
│   │   ├── fsbpool.h
│   │   ├── init.c
│   │   ├── initpnp.c
│   │   ├── mac.c
│   │   ├── macros.h
│   │   ├── mini.h
│   │   ├── minint.c
│   │   ├── miniport.c
│   │   ├── minisub.c
│   │   ├── ndis.c
│   │   ├── ndis.mof
│   │   ├── ndis.rc
│   │   ├── ndis.src
│   │   ├── ndis_co.c
│   │   ├── ndis_co.h
│   │   ├── ndisdbg.h
│   │   ├── ndisnt.h
│   │   ├── ndispnp.c
│   │   ├── ndispwr.c
│   │   ├── ndissd.c
│   │   ├── ndistags.h
│   │   ├── ndiswmi.c
│   │   ├── nfilter.c
│   │   ├── nfilter.h
│   │   ├── pragma.h
│   │   ├── precomp.h
│   │   ├── protocol.c
│   │   ├── protos.h
│   │   ├── requestm.c
│   │   ├── requestm.h
│   │   ├── sendm.c
│   │   ├── sendm.h
│   │   ├── tfilter.c
│   │   ├── timer.c
│   │   ├── timerm.c
│   │   ├── verify.c
│   │   └── wrapper.h
│   ├── tunmp/
│   │   ├── sys/
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── globals.c
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── nettun.inf
│   │   │   ├── precomp.h
│   │   │   ├── recv.c
│   │   │   ├── request.c
│   │   │   ├── send.c
│   │   │   ├── sources
│   │   │   ├── tunf.c
│   │   │   ├── tunmp.c
│   │   │   ├── tunmp.h
│   │   │   ├── tunmp.rc
│   │   │   └── tunmp.sld
│   │   ├── test/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── tuntest.c
│   │   └── dirs
│   ├── uio/
│   │   ├── inf/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── ndisuio.inx
│   │   │   ├── ndisuio_inf_{33d3defd-aa59-46fd-9f3e-176d6a578e09}.sld
│   │   │   └── sources
│   │   ├── sys/
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── ndisbind.c
│   │   │   ├── ndisuio.h
│   │   │   ├── ndisuio.rc
│   │   │   ├── ndisuio.sld
│   │   │   ├── ntdisp.c
│   │   │   ├── precomp.h
│   │   │   ├── recv.c
│   │   │   ├── send.c
│   │   │   └── sources
│   │   ├── test/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── uiotest.c
│   │   ├── dirs
│   │   └── uiosample.htm
│   └── dirs
├── netbeui/
│   ├── kdext/
│   │   ├── adfext.c
│   │   ├── adfext.h
│   │   ├── adrext.c
│   │   ├── adrext.h
│   │   ├── conext.c
│   │   ├── conext.h
│   │   ├── cteext.c
│   │   ├── cteext.h
│   │   ├── devext.c
│   │   ├── devext.h
│   │   ├── device.c
│   │   ├── hdrext.c
│   │   ├── hdrext.h
│   │   ├── lnkext.c
│   │   ├── lnkext.h
│   │   ├── makefile
│   │   ├── nbfcom.c
│   │   ├── nbfcom.h
│   │   ├── nbfext.c
│   │   ├── nbfext.def
│   │   ├── nbfext.h
│   │   ├── nbfext.rc
│   │   ├── pktext.c
│   │   ├── pktext.h
│   │   ├── precomp.h
│   │   ├── reqext.c
│   │   ├── reqext.h
│   │   ├── sources
│   │   ├── traverse.c
│   │   └── traverse.h
│   ├── sys/
│   │   ├── action.c
│   │   ├── address.c
│   │   ├── autodial.c
│   │   ├── connect.c
│   │   ├── connobj.c
│   │   ├── devctx.c
│   │   ├── dlc.c
│   │   ├── event.c
│   │   ├── framecon.c
│   │   ├── framesnd.c
│   │   ├── iframes.c
│   │   ├── info.c
│   │   ├── link.c
│   │   ├── linktree.c
│   │   ├── makefile
│   │   ├── nbf.h
│   │   ├── nbf.rc
│   │   ├── nbfcnfg.c
│   │   ├── nbfcnfg.h
│   │   ├── nbfdebug.c
│   │   ├── nbfdrvr.c
│   │   ├── nbflog.c
│   │   ├── nbfmac.c
│   │   ├── nbfmac.h
│   │   ├── nbfndis.c
│   │   ├── nbfpnp.c
│   │   ├── nbfprocs.h
│   │   ├── nbftypes.h
│   │   ├── netbeui.txt
│   │   ├── packet.c
│   │   ├── precomp.h
│   │   ├── rcv.c
│   │   ├── rcveng.c
│   │   ├── request.c
│   │   ├── send.c
│   │   ├── sendeng.c
│   │   ├── sources
│   │   ├── spnlckdb.c
│   │   ├── testnbf.c
│   │   ├── testtdi.c
│   │   ├── timer.c
│   │   └── uframes.c
│   └── dirs
├── netbios/
│   ├── componentdef/
│   │   ├── _netbios_component_description.htm
│   │   ├── makefile
│   │   ├── netbios.doc
│   │   ├── netbios.sld
│   │   └── sources
│   ├── lib/
│   │   ├── debug.c
│   │   ├── makefile
│   │   ├── netb.h
│   │   ├── netbios.c
│   │   ├── netbios.rc
│   │   ├── sources
│   │   ├── tnetbios.c
│   │   ├── tnetbl.c
│   │   └── tnetcall.c
│   ├── sys/
│   │   ├── address.c
│   │   ├── connect.c
│   │   ├── debug.c
│   │   ├── devobj.c
│   │   ├── error.c
│   │   ├── file.c
│   │   ├── makefile
│   │   ├── nb.c
│   │   ├── nb.h
│   │   ├── nb32.c
│   │   ├── nbconst.h
│   │   ├── nbdebug.h
│   │   ├── nbprocs.h
│   │   ├── nbtypes.h
│   │   ├── netbios.rc
│   │   ├── receive.c
│   │   ├── registry.c
│   │   ├── send.c
│   │   ├── sources
│   │   └── timer.c
│   ├── winsock/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wshnetbs.c
│   │   ├── wshnetbs.def
│   │   ├── wshnetbs.rc
│   │   └── wshnetbs.reg
│   └── dirs
├── netbt/
│   ├── inc/
│   │   ├── ctemacro.h
│   │   ├── debug.h
│   │   ├── hosts.h
│   │   ├── nbtinfo.h
│   │   ├── nbtnt.h
│   │   ├── nbtprocs.h
│   │   ├── ntprocs.h
│   │   ├── oscfgnbt.h
│   │   ├── timer.h
│   │   ├── types.h
│   │   ├── vxddebug.h
│   │   └── vxdprocs.h
│   ├── kdext/
│   │   ├── kdextlib.c
│   │   ├── kdextlib.h
│   │   ├── makefile
│   │   ├── netbtkd.c
│   │   ├── netbtkd.def
│   │   ├── netbtkd.rc
│   │   └── sources
│   ├── lmhosts/
│   │   ├── lmhsvc.c
│   │   ├── lmhsvc.def
│   │   ├── lmhsvc.rc
│   │   ├── makefile
│   │   └── sources
│   ├── nbtstat/
│   │   ├── localmsg.mc
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── nbtinfo.rc
│   │   ├── nbtstat.c
│   │   ├── nbtstat.h
│   │   ├── sources
│   │   ├── vxdonly.h
│   │   └── vxdtxt.h
│   ├── sys/
│   │   ├── nt/
│   │   │   ├── _netbios_over_tcp!ip_component_description.htm
│   │   │   ├── autodial.c
│   │   │   ├── ctestuff.c
│   │   │   ├── driver.c
│   │   │   ├── fileio.c
│   │   │   ├── makefile
│   │   │   ├── nbttrace.ini
│   │   │   ├── netbios_over_tcpip_{ac01b881-afa3-4a24-8690-42c45dbd9255}.sld
│   │   │   ├── netbt.prf
│   │   │   ├── netbt.rc
│   │   │   ├── ntisol.c
│   │   │   ├── ntpnp.c
│   │   │   ├── ntutil.c
│   │   │   ├── precomp.h
│   │   │   ├── primitive__nbstat.exe_{040ad55c-eee6-45d7-a45c-b8a450bc1715}.sld
│   │   │   ├── registry.c
│   │   │   ├── sources
│   │   │   ├── tdiaddr.c
│   │   │   ├── tdicnct.c
│   │   │   ├── tdihndlr.c
│   │   │   ├── tdiout.c
│   │   │   └── winsif.c
│   │   ├── dirs
│   │   ├── hashtbl.c
│   │   ├── hndlrs.c
│   │   ├── inbound.c
│   │   ├── init.c
│   │   ├── name.c
│   │   ├── namesrv.c
│   │   ├── nbtutils.c
│   │   ├── parse.c
│   │   ├── proxy.c
│   │   ├── timer.c
│   │   └── udpsend.c
│   └── dirs
├── netevent/
│   ├── event.rc
│   ├── makefile
│   ├── netevent.def
│   ├── netevent.mc
│   └── sources
├── nwlink/
│   ├── flt/
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── driver.c
│   │   ├── filter.c
│   │   ├── filter.h
│   │   ├── fwdbind.c
│   │   ├── fwdbind.h
│   │   ├── makefile
│   │   ├── nwlnkflt.rc
│   │   ├── precomp.h
│   │   └── sources
│   ├── fwd/
│   │   ├── ddreqs.c
│   │   ├── ddreqs.h
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── driver.c
│   │   ├── driver.h
│   │   ├── filterif.c
│   │   ├── filterif.h
│   │   ├── fwddefs.h
│   │   ├── ipxbind.c
│   │   ├── ipxbind.h
│   │   ├── lineind.c
│   │   ├── lineind.h
│   │   ├── makefile
│   │   ├── netbios.c
│   │   ├── netbios.h
│   │   ├── nwlnkfwd.rc
│   │   ├── packets.c
│   │   ├── packets.h
│   │   ├── precomp.h
│   │   ├── rcvind.c
│   │   ├── rcvind.h
│   │   ├── registry.c
│   │   ├── registry.h
│   │   ├── rwlock.h
│   │   ├── send.c
│   │   ├── send.h
│   │   ├── sources
│   │   └── tables.c
│   ├── inc/
│   │   ├── bind.h
│   │   ├── ioctls.h
│   │   ├── ipxfltif.h
│   │   ├── isn.h
│   │   └── isnnb.h
│   ├── ipx/
│   │   ├── _ipx__spx__and_nb_protocols_component_description.htm
│   │   ├── action.c
│   │   ├── adapter.c
│   │   ├── address.c
│   │   ├── config.c
│   │   ├── config.h
│   │   ├── device.c
│   │   ├── driver.c
│   │   ├── event.c
│   │   ├── ind.c
│   │   ├── internal.c
│   │   ├── ipxpnp.h
│   │   ├── ipxprocs.h
│   │   ├── ipxspxnb.doc
│   │   ├── ipxspxnb_{a9170fd8-fbc1-4216-b4f2-ee7d9fdbf925}.sld
│   │   ├── ipxtypes.h
│   │   ├── loopback.c
│   │   ├── mac.c
│   │   ├── mac.h
│   │   ├── makefile
│   │   ├── ndis.c
│   │   ├── nwlnkipx.prf
│   │   ├── nwlnkipx.rc
│   │   ├── packet.c
│   │   ├── precomp.h
│   │   ├── query.c
│   │   ├── receive.c
│   │   ├── reconfig.h
│   │   ├── rip.c
│   │   ├── rt.c
│   │   ├── send.c
│   │   └── sources
│   ├── ipxroute/
│   │   ├── driver.h
│   │   ├── ipxroute.c
│   │   ├── ipxroute.rc
│   │   ├── ipxrtmsg.mc
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── sources
│   │   └── utils.h
│   ├── kdext/
│   │   ├── cteext.c
│   │   ├── cteext.h
│   │   ├── ipxext.c
│   │   ├── ipxext.h
│   │   ├── isnext.c
│   │   ├── isnext.def
│   │   ├── isnext.h
│   │   ├── isnext.rc
│   │   ├── makefile
│   │   ├── nbext.c
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── spxext.c
│   │   ├── spxext.h
│   │   ├── traverse.c
│   │   └── traverse.h
│   ├── nb/
│   │   ├── action.c
│   │   ├── address.c
│   │   ├── autodial.c
│   │   ├── bind.c
│   │   ├── cache.c
│   │   ├── config.c
│   │   ├── config.h
│   │   ├── connect.c
│   │   ├── datagram.c
│   │   ├── device.c
│   │   ├── driver.c
│   │   ├── event.c
│   │   ├── frame.c
│   │   ├── makefile
│   │   ├── nbiprocs.h
│   │   ├── nbitypes.h
│   │   ├── nwlnknb.ini
│   │   ├── nwlnknb.rc
│   │   ├── packet.c
│   │   ├── precomp.h
│   │   ├── query.c
│   │   ├── receive.c
│   │   ├── send.c
│   │   ├── session.c
│   │   ├── sources
│   │   └── timer.c
│   ├── spx/
│   │   ├── fwddecls.h
│   │   ├── globals.c
│   │   ├── globals.h
│   │   ├── isnspx.h
│   │   ├── makefile
│   │   ├── nwlnkspx.rc
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── spxaddr.c
│   │   ├── spxaddr.h
│   │   ├── spxbind.c
│   │   ├── spxbind.h
│   │   ├── spxconn.c
│   │   ├── spxconn.h
│   │   ├── spxcpkt.c
│   │   ├── spxcutil.c
│   │   ├── spxdev.c
│   │   ├── spxdev.h
│   │   ├── spxdrvr.c
│   │   ├── spxerror.c
│   │   ├── spxerror.h
│   │   ├── spxmem.c
│   │   ├── spxmem.h
│   │   ├── spxntdef.h
│   │   ├── spxpkt.c
│   │   ├── spxpkt.h
│   │   ├── spxquery.c
│   │   ├── spxquery.h
│   │   ├── spxrecv.c
│   │   ├── spxrecv.h
│   │   ├── spxreg.c
│   │   ├── spxreg.h
│   │   ├── spxsend.c
│   │   ├── spxsend.h
│   │   ├── spxtimer.c
│   │   ├── spxtimer.h
│   │   ├── spxutils.c
│   │   └── spxutils.h
│   ├── winsock/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wshelper.c
│   │   ├── wshisn.c
│   │   ├── wshisn.def
│   │   ├── wshisn.rc
│   │   └── wshutil.c
│   └── dirs
├── published/
│   ├── idlole/
│   │   ├── alg.idl
│   │   ├── confpriv.idl
│   │   ├── cxq_cust.idl
│   │   ├── h323priv.idl
│   │   ├── hnetbcon.idl
│   │   ├── hnetcfg.idl
│   │   ├── iaspolcy.idl
│   │   ├── icbtimer.idl
│   │   ├── ih26xcd.idl
│   │   ├── ipmsp.idl
│   │   ├── ippmcb.idl
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mdhcp.idl
│   │   ├── msp.idl
│   │   ├── natupnp.idl
│   │   ├── netcfgn.idl
│   │   ├── netcfgp.idl
│   │   ├── netcfgx.idl
│   │   ├── netcon.idl
│   │   ├── netconp.idl
│   │   ├── netmon.idl
│   │   ├── prsht.idl
│   │   ├── rend.idl
│   │   ├── rtccore.idl
│   │   ├── sdoias.idl
│   │   ├── sdpblb.idl
│   │   ├── sources
│   │   ├── tapi3.idl
│   │   ├── tapi3cc.idl
│   │   ├── tapi3ds.idl
│   │   ├── tapi3if.idl
│   │   ├── termmgr.idl
│   │   ├── upnp.idl
│   │   ├── upnphost.idl
│   │   └── upnpp.idl
│   ├── idlrpc/
│   │   ├── makefile
│   │   └── sources
│   ├── inc/
│   │   ├── acd.w
│   │   ├── acdapi.w
│   │   ├── afd.w
│   │   ├── afilter.w
│   │   ├── atm.w
│   │   ├── authif.w
│   │   ├── blberr.w
│   │   ├── dhcpapi.w
│   │   ├── dhcpcapi.w
│   │   ├── dhcpds.w
│   │   ├── g711uids.w
│   │   ├── gpcifc.w
│   │   ├── gpcstruc.w
│   │   ├── hostannc.w
│   │   ├── icmpapi.w
│   │   ├── ipexport.w
│   │   ├── ipfirewall.w
│   │   ├── ipfltdrv.w
│   │   ├── ipfltinf.w
│   │   ├── iphlpapi.w
│   │   ├── iphlpstk.w
│   │   ├── ipifcons.w
│   │   ├── ipinfo.w
│   │   ├── ipinfoid.w
│   │   ├── ipnatapi.w
│   │   ├── iprtrmib.w
│   │   ├── iptypes.w
│   │   ├── isnkrnl.w
│   │   ├── llinfo.w
│   │   ├── macfile.w
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mdhcsapi.w
│   │   ├── mgm.w
│   │   ├── mixflter.w
│   │   ├── mpr.w
│   │   ├── mprapi.w
│   │   ├── mprerror.w
│   │   ├── mspaddr.w
│   │   ├── mspbase.w
│   │   ├── mspcall.w
│   │   ├── mspcoll.w
│   │   ├── mspenum.w
│   │   ├── msplog.w
│   │   ├── mspstrm.w
│   │   ├── mspterm.w
│   │   ├── mspthrd.w
│   │   ├── msptrmac.w
│   │   ├── msptrmar.w
│   │   ├── msptrmvc.w
│   │   ├── msputils.w
│   │   ├── mstcpip.w
│   │   ├── mswsock.w
│   │   ├── nameser.w
│   │   ├── nb30p.w
│   │   ├── nbtioctl.w
│   │   ├── ndisco.w
│   │   ├── ndisguid.w
│   │   ├── ndismac.w
│   │   ├── ndismain.w
│   │   ├── ndismini.w
│   │   ├── ndispnp.w
│   │   ├── ndisprot.w
│   │   ├── ndistapi.w
│   │   ├── ndiswan.w
│   │   ├── netbios.w
│   │   ├── netpnp.w
│   │   ├── netsh.w
│   │   ├── netshp.w
│   │   ├── nettypes.w
│   │   ├── nhapi.w
│   │   ├── npapi.w
│   │   ├── ntddip.w
│   │   ├── ntddip6.w
│   │   ├── ntddndis.w
│   │   ├── ntddtc.w
│   │   ├── ntddtcp.w
│   │   ├── qos.w
│   │   ├── qosname.w
│   │   ├── qospol.w
│   │   ├── qossp.w
│   │   ├── ras.w
│   │   ├── rasdlg.w
│   │   ├── raseapif.w
│   │   ├── raserror.w
│   │   ├── rassapi.w
│   │   ├── rasshost.w
│   │   ├── rasuip.w
│   │   ├── remdef.w
│   │   ├── rmcommon.w
│   │   ├── rnderr.w
│   │   ├── routprot.w
│   │   ├── rpcutil.w
│   │   ├── rtcerr.mc
│   │   ├── rtinfo.w
│   │   ├── rtm.w
│   │   ├── rtmv2.w
│   │   ├── rtutils.w
│   │   ├── rxp.w
│   │   ├── sdperr.w
│   │   ├── sock_err.w
│   │   ├── sockreg.w
│   │   ├── sources
│   │   ├── sporder.w
│   │   ├── tapi.x
│   │   ├── tapi3err.mc
│   │   ├── tapiclnt.x
│   │   ├── tcguid.w
│   │   ├── tcpinfo.w
│   │   ├── tdi.w
│   │   ├── tdiinfo.w
│   │   ├── tdikrnl.w
│   │   ├── tdistat.w
│   │   ├── traffic.w
│   │   ├── tspi.x
│   │   ├── uio.w
│   │   ├── viduids.w
│   │   ├── winnet.w
│   │   ├── winsintf.w
│   │   ├── winsock.w
│   │   ├── winsock2.w
│   │   ├── wlrsop.w
│   │   ├── ws2san.w
│   │   ├── ws2spi.w
│   │   ├── ws2tcpip.w
│   │   ├── wsahelp.w
│   │   ├── wsipv6ok.w
│   │   ├── wspiapi.w
│   │   ├── wsrm.w
│   │   ├── wzcdlg.w
│   │   ├── wzcsvc.w
│   │   └── xfilter.w
│   ├── lib/
│   │   ├── dload/
│   │   │   ├── dhcpcsvc.c
│   │   │   ├── iphlpapi.c
│   │   │   ├── makefile
│   │   │   ├── mpr.c
│   │   │   ├── mprapi.c
│   │   │   ├── mswsock.c
│   │   │   ├── netcfgx.c
│   │   │   ├── netpch.h
│   │   │   ├── netshell.c
│   │   │   ├── rasapi32.c
│   │   │   ├── rasdlg.c
│   │   │   ├── rasman.c
│   │   │   ├── rtutils.c
│   │   │   ├── sources
│   │   │   ├── ws2_32.c
│   │   │   ├── wzcdlg.c
│   │   │   └── wzcsapi.c
│   │   ├── nls/
│   │   │   ├── makefile
│   │   │   ├── nls.c
│   │   │   └── sources
│   │   ├── unixapis/
│   │   │   ├── getlogin.c
│   │   │   ├── getopt.c
│   │   │   ├── getpass.c
│   │   │   ├── getuname.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dirs
│   │   └── readme.txt
│   ├── uuid/
│   │   ├── hnclsid.c
│   │   ├── makefile
│   │   ├── ncclsid.c
│   │   ├── ndisguid.c
│   │   ├── sources
│   │   └── tapi3iid.c
│   └── dirs
├── qos/
│   ├── inc/
│   │   ├── ntddgpc.h
│   │   └── pktsched.h
│   ├── pclass/
│   │   ├── gpc/
│   │   │   ├── _generic_packet_classifier_component_description.htm
│   │   │   ├── generic_packet_classifier_{7f82b125-0c47-4608-80bf-ed2568eaa55a}.sld
│   │   │   ├── gpc.rc
│   │   │   ├── gpcdb.c
│   │   │   ├── gpcdbg.c
│   │   │   ├── gpcdbg.h
│   │   │   ├── gpcdef.h
│   │   │   ├── gpchlp.c
│   │   │   ├── gpcmain.c
│   │   │   ├── gpcmap.c
│   │   │   ├── gpcmap.h
│   │   │   ├── gpcpre.h
│   │   │   ├── handfact.c
│   │   │   ├── handfact.h
│   │   │   ├── ioctl.c
│   │   │   ├── makefile
│   │   │   ├── msgpc.def
│   │   │   ├── pathash.c
│   │   │   ├── pathash.h
│   │   │   ├── refcnt.c
│   │   │   ├── refcnt.h
│   │   │   ├── rhizome.c
│   │   │   ├── rhizome.h
│   │   │   └── sources
│   │   ├── kdext/
│   │   │   ├── dso.txt
│   │   │   ├── dsocode.c
│   │   │   ├── kdgpc.c
│   │   │   ├── kdgpc.def
│   │   │   ├── kdgpc.rc
│   │   │   ├── logger.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── precomp.h
│   │   │   ├── readme.txt
│   │   │   └── sources
│   │   ├── proxy/
│   │   │   ├── gpcprx.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   ├── psched/
│   │   ├── kdext/
│   │   │   ├── dso.txt
│   │   │   ├── dsocode.c
│   │   │   ├── kdps.c
│   │   │   ├── kdps.def
│   │   │   ├── kdps.rc
│   │   │   ├── kdutil.c
│   │   │   ├── kdutil.h
│   │   │   ├── logger.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── precomp.h
│   │   │   ├── sched.h
│   │   │   └── sources
│   │   ├── netshell/
│   │   │   └── diffserv/
│   │   │       ├── qos-netsh/
│   │   │       │   ├── 1.cmd
│   │   │       │   ├── common.c
│   │   │       │   ├── ippromon.rc
│   │   │       │   ├── precomp.h
│   │   │       │   ├── prstring.h
│   │   │       │   ├── qos.c
│   │   │       │   ├── qoscfg.c
│   │   │       │   ├── qosopt.c
│   │   │       │   ├── qosp.h
│   │   │       │   ├── sdchanges.txt
│   │   │       │   ├── sources
│   │   │       │   └── strdefs.h
│   │   │       ├── qos-protocol/
│   │   │       │   ├── 1.cmd
│   │   │       │   ├── makefile
│   │   │       │   ├── makefile.inc
│   │   │       │   ├── pchqosm.h
│   │   │       │   ├── qos.reg
│   │   │       │   ├── qosmapi.c
│   │   │       │   ├── qosmdbg.h
│   │   │       │   ├── qosmdsrv.c
│   │   │       │   ├── qosmgr.def
│   │   │       │   ├── qosmgr.rc
│   │   │       │   ├── qosminfo.c
│   │   │       │   ├── qosmlog.h
│   │   │       │   ├── qosmmain.c
│   │   │       │   ├── qosmmain.h
│   │   │       │   ├── qosmmsg.h
│   │   │       │   ├── qosmmsg.mc
│   │   │       │   ├── qosmmsg.rc
│   │   │       │   ├── qosmtest.cxx
│   │   │       │   ├── qosmtest.h
│   │   │       │   ├── readme.txt
│   │   │       │   ├── sources
│   │   │       │   ├── sync.c
│   │   │       │   └── sync.h
│   │   │       ├── ipqosrm.h
│   │   │       ├── qosdiff.reg
│   │   │       ├── readme
│   │   │       └── routprot.w
│   │   ├── pschdprf/
│   │   │   ├── install.cmd
│   │   │   ├── makefile
│   │   │   ├── perfutil.c
│   │   │   ├── perfutil.h
│   │   │   ├── pschdcnt.h
│   │   │   ├── pschddat.c
│   │   │   ├── pschdprf.c
│   │   │   ├── pschdprf.def
│   │   │   ├── pschdprf.h
│   │   │   ├── pschdprf.ini
│   │   │   ├── pschdprf.rc
│   │   │   ├── pschdprf.reg
│   │   │   └── sources
│   │   ├── pslog/
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── pslog.rc
│   │   │   ├── sources
│   │   │   └── tbc.vbs
│   │   ├── sys/
│   │   │   ├── mp/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── adapter.c
│   │   │   ├── adapter.h
│   │   │   ├── clstate.c
│   │   │   ├── clstate.h
│   │   │   ├── cmvc.c
│   │   │   ├── cmvc.h
│   │   │   ├── config.c
│   │   │   ├── config.h
│   │   │   ├── conformr.c
│   │   │   ├── conformr.h
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── drrseq.c
│   │   │   ├── drrseq.h
│   │   │   ├── globals.c
│   │   │   ├── globals.h
│   │   │   ├── gpccm.c
│   │   │   ├── gpchndlr.c
│   │   │   ├── gpchndlr.h
│   │   │   ├── main.c
│   │   │   ├── main.h
│   │   │   ├── mpvc.c
│   │   │   ├── mpvc.h
│   │   │   ├── ndisreq.c
│   │   │   ├── ndisreq.h
│   │   │   ├── osdep.h
│   │   │   ├── psched.def
│   │   │   ├── psched.h
│   │   │   ├── psched.mof
│   │   │   ├── psched.rc
│   │   │   ├── psstub.c
│   │   │   ├── psstub.h
│   │   │   ├── pstub.c
│   │   │   ├── pstub.h
│   │   │   ├── qos_traffic_control.htm
│   │   │   ├── qos_traffic_control_{dd1f420a-1f75-4e78-8a3f-7cbf16489606}.sld
│   │   │   ├── recv.c
│   │   │   ├── recv.h
│   │   │   ├── refcnt.c
│   │   │   ├── refcnt.h
│   │   │   ├── schedt.c
│   │   │   ├── schedt.h
│   │   │   ├── send.c
│   │   │   ├── send.h
│   │   │   ├── sources.nt
│   │   │   ├── stats.c
│   │   │   ├── stats.h
│   │   │   ├── status.c
│   │   │   ├── status.h
│   │   │   ├── timestmp.c
│   │   │   ├── timestmp.h
│   │   │   ├── wansup.c
│   │   │   ├── wansup.h
│   │   │   ├── wmi.c
│   │   │   └── wmi.h
│   │   ├── zaw/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── zaw.c
│   │   └── dirs
│   ├── tc/
│   │   ├── dll/
│   │   │   ├── api.c
│   │   │   ├── apiutil.c
│   │   │   ├── callback.c
│   │   │   ├── dbgmem.c
│   │   │   ├── dbgmem.h
│   │   │   ├── handfact.c
│   │   │   ├── handfact.h
│   │   │   ├── handles.c
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── oscode.c
│   │   │   ├── oscode.h
│   │   │   ├── precomp.h
│   │   │   ├── refcnt.c
│   │   │   ├── refcnt.h
│   │   │   ├── sources
│   │   │   ├── t1.c
│   │   │   ├── tc.rc
│   │   │   ├── tcfwd.h
│   │   │   ├── tcglob.c
│   │   │   ├── tckrnl.c
│   │   │   ├── tcmacro.h
│   │   │   ├── tcnotify.c
│   │   │   ├── tctypes.h
│   │   │   ├── tcutils.c
│   │   │   ├── tcwmi.c
│   │   │   └── traffic.def
│   │   └── dirs
│   ├── tools/
│   │   ├── qtcp/
│   │   │   ├── ioctl.h
│   │   │   ├── makefile
│   │   │   ├── qtc.doc
│   │   │   ├── qtcp.c
│   │   │   ├── qtcp.rc
│   │   │   ├── qtcpmacros.xls
│   │   │   └── sources
│   │   ├── timestmp/
│   │   │   ├── ioctl.c
│   │   │   ├── ioctl.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── timestmp.c
│   │   │   ├── timestmp.doc
│   │   │   ├── timestmp.h
│   │   │   └── timestmp.rc
│   │   ├── tsinstl/
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── tsinstl.rc
│   │   └── dirs
│   └── dirs
├── rndis/
│   ├── inc/
│   │   ├── rndis.h
│   │   ├── rndisapi.h
│   │   └── rndisioc.h
│   ├── inf/
│   │   ├── usa/
│   │   │   └── usb8023.txt
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── remote_ndis_component_description.htm
│   │   ├── rndis_{c2a64042-8947-41c4-baf7-96749e2748b2}.sld
│   │   ├── sources
│   │   └── usb8023.inx
│   ├── inftemplate/
│   │   ├── rndis_inf_readme.htm
│   │   └── rndis_template.inf
│   ├── rndismp/
│   │   ├── sys/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── rndismp.def
│   │   │   └── sources
│   │   ├── win2k/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── rndismp.def
│   │   │   └── sources
│   │   ├── win9x/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── rndismp.def
│   │   │   └── sources
│   │   ├── comini.c
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── init.c
│   │   ├── precomp.h
│   │   ├── queue.h
│   │   ├── receive.c
│   │   ├── request.c
│   │   ├── rndismp.c
│   │   ├── rndismp.h
│   │   ├── rndismp.mof
│   │   ├── rndismp.rc
│   │   ├── send.c
│   │   ├── util.c
│   │   └── wdmutil.c
│   ├── usb8023/
│   │   ├── sys/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── win9x/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── adapter.c
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── debugn.c
│   │   ├── dirs
│   │   ├── packet.c
│   │   ├── recovery.c
│   │   ├── rndis.c
│   │   ├── rndissim.c
│   │   ├── usb.c
│   │   ├── usb8023.c
│   │   ├── usb8023.h
│   │   ├── usb8023.inf
│   │   ├── usb8023.rc
│   │   └── util.c
│   ├── dirs
│   └── readme.txt
├── rras/
│   ├── cm/
│   │   ├── ccfg9x/
│   │   │   ├── i386/
│   │   │   │   └── wizthk.asm
│   │   │   ├── callout.cpp
│   │   │   ├── cfgapi.cpp
│   │   │   ├── cfgdll.cpp
│   │   │   ├── cfgdll.dlg
│   │   │   ├── cfgdll.rc
│   │   │   ├── cfgdll.rcv
│   │   │   ├── cfgtcp.cpp
│   │   │   ├── clsutil.cpp
│   │   │   ├── clsutil.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── fltthk.inc
│   │   │   ├── global.h
│   │   │   ├── ids.h
│   │   │   ├── inet32.def
│   │   │   ├── makefile
│   │   │   ├── pch.c
│   │   │   ├── pch.hpp
│   │   │   ├── sources
│   │   │   ├── strings.cpp
│   │   │   ├── strings.h
│   │   │   ├── tcpcmn.h
│   │   │   ├── types.thk
│   │   │   ├── util.cpp
│   │   │   ├── wizthk.inc
│   │   │   ├── wizthk.thk
│   │   │   └── world.ico
│   │   ├── ccfgnt/
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── icfg32.cpp
│   │   │   ├── icfg32.def
│   │   │   ├── icfgnt.def
│   │   │   ├── icfgnt4.cpp
│   │   │   ├── icfgnt5.cpp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tapi.cpp
│   │   │   └── version.rc
│   │   ├── cmcfg/
│   │   │   ├── cmcfg.cpp
│   │   │   ├── cmcfg.def
│   │   │   ├── cmcfg.h
│   │   │   ├── cmcfg.rc
│   │   │   ├── cmcfg32.src
│   │   │   ├── cmcfgex.cpp
│   │   │   ├── cmmaster.h
│   │   │   ├── cmstpex.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── cmcontbl/
│   │   │   ├── contable.cpp
│   │   │   ├── makefile
│   │   │   ├── options.lnt
│   │   │   ├── setacl.cpp
│   │   │   └── sources
│   │   ├── cmdebug/
│   │   │   ├── cmdebug.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cmdial/
│   │   │   ├── help/
│   │   │   │   ├── cmctx32.rtf
│   │   │   │   ├── cmmgr32.h
│   │   │   │   ├── cmmgr32.hlp
│   │   │   │   ├── cmmgr32.hpj
│   │   │   │   ├── cmtrb32.rtf
│   │   │   │   └── readme32.txt
│   │   │   ├── _connection_manager_component_description.htm
│   │   │   ├── actlist.cpp
│   │   │   ├── actlist.h
│   │   │   ├── ary.cxx
│   │   │   ├── ary.hxx
│   │   │   ├── cm.ico
│   │   │   ├── cm_misc.h
│   │   │   ├── cmdial32.src
│   │   │   ├── cmfmtstr.h
│   │   │   ├── cmfmtstr.rc
│   │   │   ├── cmmaster.h
│   │   │   ├── compchck.cpp
│   │   │   ├── compchck.h
│   │   │   ├── connect.cpp
│   │   │   ├── connection_manager_{5580c15c-5c24-4550-b304-583728673509}.sld
│   │   │   ├── connstat.cpp
│   │   │   ├── connstat.h
│   │   │   ├── ctr.cpp
│   │   │   ├── ctr.h
│   │   │   ├── dial_str.h
│   │   │   ├── dialogs.cpp
│   │   │   ├── dialogs.h
│   │   │   ├── disconn.cpp
│   │   │   ├── himetric.cpp
│   │   │   ├── icm.bmp
│   │   │   ├── icm.h
│   │   │   ├── icm.rc
│   │   │   ├── icmdlg.rc
│   │   │   ├── image.cpp
│   │   │   ├── init.cpp
│   │   │   ├── lanawait.cpp
│   │   │   ├── lanawait.h
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── modaldlgclass.cpp
│   │   │   ├── mutexclass.cpp
│   │   │   ├── ntlsa.cpp
│   │   │   ├── pb.cpp
│   │   │   ├── pbmap.cpp
│   │   │   ├── phone.bmp
│   │   │   ├── pwfuncs.cpp
│   │   │   ├── ras.cpp
│   │   │   ├── refs.cpp
│   │   │   ├── resource.h
│   │   │   ├── rnawnd.cpp
│   │   │   ├── sources
│   │   │   ├── state.h
│   │   │   ├── tapi.cpp
│   │   │   ├── tooltip.cpp
│   │   │   ├── tooltip.h
│   │   │   ├── userinfo.cpp
│   │   │   ├── util.cpp
│   │   │   └── wsock.cpp
│   │   ├── cmdl/
│   │   │   ├── cmdl.h
│   │   │   ├── cmfdi.cpp
│   │   │   ├── cmfdi.h
│   │   │   ├── cmmaster.h
│   │   │   ├── icm_down.rc
│   │   │   ├── iconndwn.ico
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── mutexclass.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   └── vpndownload.cpp
│   │   ├── cmmgr/
│   │   │   ├── cmfmtstr.h
│   │   │   ├── cmfmtstr.rc
│   │   │   ├── cmmaster.h
│   │   │   ├── cmmgr.cpp
│   │   │   ├── icm.h
│   │   │   ├── icm.rc
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── util.cpp
│   │   ├── cmmon/
│   │   │   ├── abstract.doc
│   │   │   ├── arrayptr.cpp
│   │   │   ├── arrayptr.h
│   │   │   ├── cm_misc.h
│   │   │   ├── cmmaster.h
│   │   │   ├── cmmon.dsp
│   │   │   ├── cmmon.rc
│   │   │   ├── connection.cpp
│   │   │   ├── connection.h
│   │   │   ├── connstat.cpp
│   │   │   ├── connstat.h
│   │   │   ├── idlestat.cpp
│   │   │   ├── idlestat.h
│   │   │   ├── makefile
│   │   │   ├── modaldlgclass.cpp
│   │   │   ├── monitor.cpp
│   │   │   ├── monitor.h
│   │   │   ├── options.lnt
│   │   │   ├── pwfuncs.cpp
│   │   │   ├── rasapidll.h
│   │   │   ├── reconnectdlg.cpp
│   │   │   ├── reconnectdlg.h
│   │   │   ├── resource.h
│   │   │   ├── rnawnd.cpp
│   │   │   ├── smplring.h
│   │   │   ├── sources
│   │   │   ├── statusdlg.cpp
│   │   │   ├── statusdlg.h
│   │   │   ├── trayicon.cpp
│   │   │   ├── trayicon.h
│   │   │   ├── utility.cpp
│   │   │   └── watchprocess.h
│   │   ├── cmpbk/
│   │   │   ├── bsearch.cpp
│   │   │   ├── ccsv.cpp
│   │   │   ├── ccsv.h
│   │   │   ├── cm_misc.cpp
│   │   │   ├── cm_misc.h
│   │   │   ├── cm_phbk.cpp
│   │   │   ├── cmmaster.h
│   │   │   ├── cmpbk32.def
│   │   │   ├── icmphbk.rc
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── misc.cpp
│   │   │   ├── misc.h
│   │   │   ├── pch.hpp
│   │   │   ├── phbk.cpp
│   │   │   ├── phbk.h
│   │   │   ├── phbk.rcv
│   │   │   ├── qsort.cpp
│   │   │   └── sources
│   │   ├── cmsecure/
│   │   │   ├── win32/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cmsecure.cpp
│   │   │   ├── cryptfnc.cpp
│   │   │   ├── cryptfnc.h
│   │   │   ├── dirs
│   │   │   └── uufuncs.cpp
│   │   ├── cmsetup/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cfilename.cpp
│   │   │   ├── cmakver.cpp
│   │   │   ├── cmplat.cpp
│   │   │   ├── cmver.cpp
│   │   │   ├── createld.cpp
│   │   │   ├── cversion.cpp
│   │   │   ├── dirs
│   │   │   ├── extractcm.cpp
│   │   │   ├── fileexists.cpp
│   │   │   ├── launchinf.cpp
│   │   │   ├── nativecm.cpp
│   │   │   ├── processcmdln.cpp
│   │   │   ├── regutil.cpp
│   │   │   └── setupmem.cpp
│   │   ├── cmstp/
│   │   │   ├── cmmaster.h
│   │   │   ├── cmstp.cpp
│   │   │   ├── cmstp.rc
│   │   │   ├── common.cpp
│   │   │   ├── common.h
│   │   │   ├── install.cpp
│   │   │   ├── installerfuncs.h
│   │   │   ├── loadconnfolder.cpp
│   │   │   ├── loadconnfolder.h
│   │   │   ├── makefile
│   │   │   ├── migrate.cpp
│   │   │   ├── mutexclass.cpp
│   │   │   ├── options.lnt
│   │   │   ├── remcmstp.inf
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── uninstall.cpp
│   │   │   └── uninstallcm.cpp
│   │   ├── cmutil/
│   │   │   ├── atol.cpp
│   │   │   ├── cinia.cpp
│   │   │   ├── ciniw.cpp
│   │   │   ├── cmlog.cpp
│   │   │   ├── cmlog.rc
│   │   │   ├── cmlogstr.h
│   │   │   ├── cmlogutil.cpp
│   │   │   ├── cmlogutil.h
│   │   │   ├── cmmaster.h
│   │   │   ├── cmutil.rc
│   │   │   ├── cmutil.src
│   │   │   ├── font.cpp
│   │   │   ├── image.cpp
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mem.cpp
│   │   │   ├── misc.cpp
│   │   │   ├── sources
│   │   │   └── strings.cpp
│   │   ├── cnetcfg/
│   │   │   ├── callout.cpp
│   │   │   ├── clsutil.cpp
│   │   │   ├── clsutil.h
│   │   │   ├── cnetcfg.def
│   │   │   ├── cnetrisc.def
│   │   │   ├── export.cpp
│   │   │   ├── icfgcall.cpp
│   │   │   ├── icfgcall.h
│   │   │   ├── ids.h
│   │   │   ├── makefile
│   │   │   ├── rnacall.cpp
│   │   │   ├── rnacall.h
│   │   │   ├── sources
│   │   │   ├── util.cpp
│   │   │   ├── wizard.dlg
│   │   │   ├── wizard.h
│   │   │   ├── wizard.rc
│   │   │   ├── wizard.rcv
│   │   │   └── wizdll.cpp
│   │   ├── common/
│   │   │   ├── inc/
│   │   │   │   ├── allcmdir.h
│   │   │   │   ├── bmpimage.h
│   │   │   │   ├── cfgapi.h
│   │   │   │   ├── cfilename.h
│   │   │   │   ├── cini.h
│   │   │   │   ├── cm_def.h
│   │   │   │   ├── cm_phbk.h
│   │   │   │   ├── cmakver.h
│   │   │   │   ├── cmdebug.h
│   │   │   │   ├── cmdial.h
│   │   │   │   ├── cmglobal.h
│   │   │   │   ├── cmlog.h
│   │   │   │   ├── cmplat.h
│   │   │   │   ├── cmprdver.h
│   │   │   │   ├── cmras.h
│   │   │   │   ├── cmsecure.h
│   │   │   │   ├── cmsetup.h
│   │   │   │   ├── cmstpex.h
│   │   │   │   ├── cmtiming.h
│   │   │   │   ├── cmutil.h
│   │   │   │   ├── cmutoa.h
│   │   │   │   ├── cmuufns.h
│   │   │   │   ├── cmver.h
│   │   │   │   ├── conact.h
│   │   │   │   ├── contable.h
│   │   │   │   ├── cversion.h
│   │   │   │   ├── dynamiclib.h
│   │   │   │   ├── gppswithalloc.h
│   │   │   │   ├── icwprdver.h
│   │   │   │   ├── inetcfg.h
│   │   │   │   ├── linkdll.h
│   │   │   │   ├── modaldlg.h
│   │   │   │   ├── modelessdlg.h
│   │   │   │   ├── mutex.h
│   │   │   │   ├── oharestr.h
│   │   │   │   ├── processcmdln.h
│   │   │   │   ├── pwutil.h
│   │   │   │   ├── ras2.h
│   │   │   │   ├── raslink.h
│   │   │   │   ├── setacl.h
│   │   │   │   ├── setupmem.h
│   │   │   │   ├── shelldll.h
│   │   │   │   ├── struct.h
│   │   │   │   ├── tapi.h
│   │   │   │   ├── uapi.h
│   │   │   │   ├── userinfo.h
│   │   │   │   ├── wizdebug.h
│   │   │   │   └── wizglob.h
│   │   │   ├── rc/
│   │   │   │   └── allcmdir.rc
│   │   │   ├── source/
│   │   │   │   ├── allcmdir.cpp
│   │   │   │   ├── bmpimage.cpp
│   │   │   │   ├── cmexitwin.cpp
│   │   │   │   ├── dumpsecinfo.cpp
│   │   │   │   ├── getmodulever.cpp
│   │   │   │   ├── getpbk.cpp
│   │   │   │   ├── gppswithalloc.cpp
│   │   │   │   ├── hasfileaccess.cpp
│   │   │   │   ├── linkdll.cpp
│   │   │   │   ├── modaldlg.cpp
│   │   │   │   ├── modelessdlg.cpp
│   │   │   │   ├── mutex.cpp
│   │   │   │   ├── needsmig.cpp
│   │   │   │   ├── parseca.cpp
│   │   │   │   ├── pwutil.cpp
│   │   │   │   ├── raslink.cpp
│   │   │   │   └── shelldll.cpp
│   │   │   └── strings/
│   │   │       ├── base_str.h
│   │   │       ├── cmakreg.h
│   │   │       ├── conact_str.h
│   │   │       ├── dl_str.h
│   │   │       ├── dun_str.h
│   │   │       ├── inf_str.h
│   │   │       ├── log_str.h
│   │   │       ├── mgr_str.h
│   │   │       ├── mon_str.h
│   │   │       ├── pbk_str.h
│   │   │       ├── perf_str.h
│   │   │       ├── profile_str.h
│   │   │       ├── pwd_str.h
│   │   │       ├── ras_str.h
│   │   │       ├── reg_str.h
│   │   │       ├── stp_str.h
│   │   │       ├── tunl_str.h
│   │   │       ├── uninstcm_str.h
│   │   │       ├── userinfo_str.h
│   │   │       └── ver_str.h
│   │   ├── customactions/
│   │   │   ├── cmproxy/
│   │   │   │   ├── cmproxy.cpp
│   │   │   │   ├── cmproxy.def
│   │   │   │   ├── cmproxy.rc
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   ├── sources
│   │   │   │   └── util.cpp
│   │   │   ├── cmroute/
│   │   │   │   ├── cmroute.cpp
│   │   │   │   ├── cmroute.def
│   │   │   │   ├── cmroute.rc
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   └── sources
│   │   │   ├── cmsample/
│   │   │   │   ├── testfiles/
│   │   │   │   │   ├── proxy.txt
│   │   │   │   │   └── tunneladdress.txt
│   │   │   │   ├── cmsample.cpp
│   │   │   │   ├── cmsample.def
│   │   │   │   ├── cmsample.rc
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── util.cpp
│   │   │   └── dirs
│   │   ├── migrate/
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── migrate.def
│   │   │   ├── migrate.h
│   │   │   ├── migrate.rc
│   │   │   ├── placefil.txt
│   │   │   ├── pwfuncs.cpp
│   │   │   └── sources
│   │   ├── profwiz/
│   │   │   ├── docs/
│   │   │   │   ├── cmak_ops.chm
│   │   │   │   ├── cmakeula.txt
│   │   │   │   └── cmakread.htm
│   │   │   ├── setup/
│   │   │   │   ├── cmbins.sed
│   │   │   │   ├── cmexcept.inf
│   │   │   │   ├── instcm.inf
│   │   │   │   ├── template.inf
│   │   │   │   ├── template.pmc
│   │   │   │   ├── template.sed
│   │   │   │   └── template.smc
│   │   │   ├── support/
│   │   │   │   ├── alpha/
│   │   │   │   │   ├── oleaut32.old
│   │   │   │   │   ├── urlmon.old
│   │   │   │   │   └── wininet.old
│   │   │   │   └── x86/
│   │   │   │       ├── advapi32.old
│   │   │   │       ├── ccfg95.dll
│   │   │   │       ├── cnet16.dll
│   │   │   │       ├── comctl32.old
│   │   │   │       ├── msdun12.exe
│   │   │   │       ├── oleaut32.old
│   │   │   │       ├── rnaph.dll
│   │   │   │       ├── urlmon.old
│   │   │   │       ├── wininet.old
│   │   │   │       └── wintrust.old
│   │   │   ├── cmak.ico
│   │   │   ├── cmakui.h
│   │   │   ├── cmmaster.h
│   │   │   ├── critical.ico
│   │   │   ├── customaction.cpp
│   │   │   ├── customaction.h
│   │   │   ├── dnarr.ico
│   │   │   ├── image.cpp
│   │   │   ├── listview.cpp
│   │   │   ├── listview.h
│   │   │   ├── makefile
│   │   │   ├── netsettings.cpp
│   │   │   ├── netsettings.h
│   │   │   ├── options.lnt
│   │   │   ├── profwiz.cpp
│   │   │   ├── profwiz.h
│   │   │   ├── profwiz.mdp
│   │   │   ├── profwiz.rc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── uparr.ico
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   ├── warning.ico
│   │   │   ├── wiz_str.h
│   │   │   ├── wizhdr.bmp
│   │   │   └── wizintro.bmp
│   │   ├── uapi/
│   │   │   ├── cmutoa/
│   │   │   │   ├── cmutoa.cpp
│   │   │   │   ├── cmutoa.def
│   │   │   │   ├── cmutoa.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── uapiinit/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── uapiinit.cpp
│   │   │   ├── 00howto.txt
│   │   │   └── dirs
│   │   ├── dirs
│   │   └── sources.inc
│   ├── common/
│   │   ├── mprcommn/
│   │   │   ├── creds.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── thunk.c
│   │   ├── rtutils/
│   │   │   ├── api.c
│   │   │   ├── api_w.c
│   │   │   ├── assert.c
│   │   │   ├── client.c
│   │   │   ├── client_w.c
│   │   │   ├── config.c
│   │   │   ├── config_w.c
│   │   │   ├── event.c
│   │   │   ├── event_w.c
│   │   │   ├── ibase.c
│   │   │   ├── log.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mm.c
│   │   │   ├── mm.h
│   │   │   ├── rtutils.def
│   │   │   ├── rtutils.rc
│   │   │   ├── server.c
│   │   │   ├── setup.c
│   │   │   ├── sources
│   │   │   ├── trace.h
│   │   │   ├── unicode.h
│   │   │   ├── worker.c
│   │   │   ├── workerinc.h
│   │   │   ├── wt.c
│   │   │   ├── wt.h
│   │   │   ├── wtapi.c
│   │   │   ├── wtproto.h
│   │   │   └── wttrace.h
│   │   └── dirs
│   ├── cps/
│   │   ├── hhwrap/
│   │   │   ├── hhwrap.c
│   │   │   ├── hhwrap.def
│   │   │   ├── hhwrap.h
│   │   │   ├── hhwrap.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   └── cpsprdver.h
│   │   ├── pba/
│   │   │   ├── buildit/
│   │   │   │   ├── sources0/
│   │   │   │   │   ├── comctl32.ocx
│   │   │   │   │   ├── comdlg32.ocx
│   │   │   │   │   ├── cps_ops.chm
│   │   │   │   │   ├── msinet.ocx
│   │   │   │   │   ├── pbadmin.hlp
│   │   │   │   │   ├── pbserver.mdb
│   │   │   │   │   └── tabctl32.ocx
│   │   │   │   ├── sources1/
│   │   │   │   │   ├── base.ddf
│   │   │   │   │   ├── country.txt
│   │   │   │   │   ├── dta.bat
│   │   │   │   │   ├── dta.ddf
│   │   │   │   │   ├── empty_pb.mdb
│   │   │   │   │   ├── full.bat
│   │   │   │   │   ├── full.ddf
│   │   │   │   │   ├── hhwrap.dll
│   │   │   │   │   ├── pbadmin.exe
│   │   │   │   │   ├── pbasetup.exe
│   │   │   │   │   └── pbasetup.inf
│   │   │   │   ├── buildit.bat
│   │   │   │   ├── makefile
│   │   │   │   ├── pbainst.sed
│   │   │   │   ├── placefil.txt
│   │   │   │   └── sources
│   │   │   ├── source/
│   │   │   │   ├── about.frm
│   │   │   │   ├── about.frx
│   │   │   │   ├── book01a.ico
│   │   │   │   ├── book01b.ico
│   │   │   │   ├── cab.frm
│   │   │   │   ├── cab.frx
│   │   │   │   ├── compass.pbr
│   │   │   │   ├── continen.pbr
│   │   │   │   ├── copypb.frm
│   │   │   │   ├── copypb.frx
│   │   │   │   ├── crypto.bas
│   │   │   │   ├── delta.frm
│   │   │   │   ├── delta.frx
│   │   │   │   ├── diantz.exe
│   │   │   │   ├── empty.pbr
│   │   │   │   ├── empty_pb.mdb
│   │   │   │   ├── getdir.frm
│   │   │   │   ├── getdir.frx
│   │   │   │   ├── global.bas
│   │   │   │   ├── loadreg.frm
│   │   │   │   ├── loadreg.frx
│   │   │   │   ├── main.frm
│   │   │   │   ├── main.frx
│   │   │   │   ├── newpb.frm
│   │   │   │   ├── newpb.frx
│   │   │   │   ├── newver.frm
│   │   │   │   ├── newver.frx
│   │   │   │   ├── pba4.ico
│   │   │   │   ├── pba_res.rc
│   │   │   │   ├── pbadmin.ini
│   │   │   │   ├── pbadmin.res
│   │   │   │   ├── pbadmin.vbp
│   │   │   │   ├── pbadmin.vbw
│   │   │   │   ├── pbserver.mdb
│   │   │   │   ├── popins.frm
│   │   │   │   ├── popins.frx
│   │   │   │   ├── popupd.frm
│   │   │   │   ├── popupd.frx
│   │   │   │   ├── print.frm
│   │   │   │   ├── print.frx
│   │   │   │   ├── resource.h
│   │   │   │   ├── triangle.bmp
│   │   │   │   ├── usstates.pbr
│   │   │   │   └── wait.bas
│   │   │   ├── 00readme.txt
│   │   │   ├── dirs
│   │   │   └── readme.htm
│   │   ├── pbserver/
│   │   │   ├── _connection_point_services_component_description.htm
│   │   │   ├── common.h
│   │   │   ├── connection_point_services_{cacd69f0-a1df-4b14-8f9a-7602d475c292}.sld
│   │   │   ├── makefile
│   │   │   ├── ntevents.cpp
│   │   │   ├── ntevents.h
│   │   │   ├── pbserver.cpp
│   │   │   ├── pbserver.def
│   │   │   ├── pbserver.h
│   │   │   ├── pbserver.rc
│   │   │   ├── readme_debugging.txt
│   │   │   ├── setacl.cpp
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   └── util.h
│   │   ├── pbsmon/
│   │   │   ├── cpsmon.cpp
│   │   │   ├── cpsmon.def
│   │   │   ├── cpsmon.h
│   │   │   ├── cpsmon.rc
│   │   │   ├── cpssym.h
│   │   │   ├── cpssym.ini
│   │   │   ├── loaddata.h
│   │   │   ├── makefile
│   │   │   ├── perfutil.cpp
│   │   │   └── sources
│   │   ├── pbsvrmsg/
│   │   │   ├── makefile
│   │   │   ├── pbmsg2.rc
│   │   │   ├── pbsvrmsg.mc
│   │   │   └── sources
│   │   ├── dirs
│   │   └── sources.inc
│   ├── dim/
│   │   ├── admindll/
│   │   │   ├── adsi.cpp
│   │   │   ├── apistub.c
│   │   │   ├── compress.c
│   │   │   ├── compress.h
│   │   │   ├── dsrights.c
│   │   │   ├── dsrights.h
│   │   │   ├── enumlan.c
│   │   │   ├── enumlan.h
│   │   │   ├── guidmap.c
│   │   │   ├── guidmap.h
│   │   │   ├── hashtab.c
│   │   │   ├── hashtab.h
│   │   │   ├── infoapi.c
│   │   │   ├── libmain.c
│   │   │   ├── makefile
│   │   │   ├── mprapi.def
│   │   │   ├── mprapi.rc
│   │   │   ├── ports.c
│   │   │   ├── rpcbind.c
│   │   │   ├── rpcutil.c
│   │   │   ├── rtcfg.c
│   │   │   ├── sdolib.c
│   │   │   ├── sdolib.h
│   │   │   ├── sdowrap.cpp
│   │   │   ├── sdowrap.h
│   │   │   ├── setup.c
│   │   │   ├── sources
│   │   │   ├── userapi.c
│   │   │   └── usrparms.c
│   │   ├── idl/
│   │   │   ├── dimsvc.acf
│   │   │   ├── dimsvc.idl
│   │   │   ├── import.h
│   │   │   ├── import.idl
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── server/
│   │   │   ├── ddmapi.c
│   │   │   ├── dim.rc
│   │   │   ├── dimsvcp.h
│   │   │   ├── ifapi.c
│   │   │   ├── ifobject.c
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── mibapi.c
│   │   │   ├── mprdim.def
│   │   │   ├── registry.c
│   │   │   ├── routerif.c
│   │   │   ├── rpbk.c
│   │   │   ├── rpbk.h
│   │   │   ├── rpc.c
│   │   │   ├── rtridobj.c
│   │   │   ├── security.c
│   │   │   ├── sources
│   │   │   └── util.c
│   │   └── dirs
│   ├── inc/
│   │   ├── asyncpub.h
│   │   ├── bpool.c
│   │   ├── bpool.h
│   │   ├── debug.c
│   │   ├── dim.h
│   │   ├── dimif.h
│   │   ├── filter.h
│   │   ├── igmprm.h
│   │   ├── ipbootp.h
│   │   ├── ipnathlp.h
│   │   ├── ipriprm.h
│   │   ├── iprtprio.h
│   │   ├── iputils.h
│   │   ├── ipxrterr.h
│   │   ├── ipxrtprt.h
│   │   ├── mprlog.h
│   │   ├── msdprm.h
│   │   ├── ospf_cfg.h
│   │   ├── ppool.c
│   │   ├── ppool.h
│   │   ├── priopriv.h
│   │   ├── rasman.h
│   │   ├── rasppp.h
│   │   ├── rmmgm.h
│   │   ├── rmrtm.h
│   │   ├── routing.ver
│   │   ├── rtcfg.h
│   │   ├── rtmcnfg.h
│   │   ├── rtmmgmt.h
│   │   ├── sainfo.h
│   │   ├── usrparms.h
│   │   ├── vrrprm.h
│   │   ├── wanpub.h
│   │   └── worker.h
│   ├── ip/
│   │   ├── bootp/
│   │   │   ├── api.c
│   │   │   ├── api.h
│   │   │   ├── arp.cxx
│   │   │   ├── defs.h
│   │   │   ├── ipbootp.def
│   │   │   ├── ipbootp.rc
│   │   │   ├── log.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── pchbootp.h
│   │   │   ├── queue.c
│   │   │   ├── queue.h
│   │   │   ├── sources
│   │   │   ├── sync.c
│   │   │   ├── sync.h
│   │   │   ├── table.c
│   │   │   ├── table.h
│   │   │   ├── work.c
│   │   │   └── work.h
│   │   ├── btpagnt/
│   │   │   ├── btpagnt.def
│   │   │   ├── btpagnt.rc
│   │   │   ├── defs.h
│   │   │   ├── load.c
│   │   │   ├── makefile
│   │   │   ├── mibentry.c
│   │   │   ├── mibentry.h
│   │   │   ├── mibfuncs.c
│   │   │   ├── mibfuncs.h
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── dvmrp/
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── defines.h
│   │   │   ├── dvmrp.def
│   │   │   ├── dvmrp.h
│   │   │   ├── dvmrp.rc
│   │   │   ├── dvmrpmsg.h
│   │   │   ├── dvmrpmsg.mc
│   │   │   ├── dvmrptimer.c
│   │   │   ├── if.c
│   │   │   ├── if.h
│   │   │   ├── if1.c
│   │   │   ├── if1.h
│   │   │   ├── log.h
│   │   │   ├── main.c
│   │   │   ├── main.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mib.c
│   │   │   ├── mib.h
│   │   │   ├── packet.c
│   │   │   ├── packet.h
│   │   │   ├── pchdvmrp.h
│   │   │   ├── peer.c
│   │   │   ├── peer.h
│   │   │   ├── rca01484
│   │   │   ├── sources
│   │   │   ├── sync.c
│   │   │   ├── sync.h
│   │   │   ├── trace.h
│   │   │   ├── work.c
│   │   │   └── work.h
│   │   ├── fltrdrvr/
│   │   │   ├── kdext/
│   │   │   │   ├── ipfext.c
│   │   │   │   ├── ipfext.def
│   │   │   │   ├── ipfext.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── mp/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── perf/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cache.h
│   │   │   ├── defs.h
│   │   │   ├── dirs
│   │   │   ├── driver.c
│   │   │   ├── filter.h
│   │   │   ├── filtest.c
│   │   │   ├── filtest.rc
│   │   │   ├── foo.c
│   │   │   ├── globals.h
│   │   │   ├── ioctl.c
│   │   │   ├── ipfltdrv.rc
│   │   │   ├── logger.c
│   │   │   ├── logger.h
│   │   │   ├── match.c
│   │   │   ├── proto.h
│   │   │   └── sources.inc
│   │   ├── igmp/
│   │   │   ├── api.c
│   │   │   ├── api.h
│   │   │   ├── global.h
│   │   │   ├── if.c
│   │   │   ├── if.h
│   │   │   ├── igmp.rc
│   │   │   ├── igmptimer.c
│   │   │   ├── igmptimer.h
│   │   │   ├── igmptrace.h
│   │   │   ├── igmpv2.def
│   │   │   ├── log.h
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mgmigmp.c
│   │   │   ├── mgmigmp.h
│   │   │   ├── mib.c
│   │   │   ├── mib.h
│   │   │   ├── packet.c
│   │   │   ├── packet.h
│   │   │   ├── pchigmp.h
│   │   │   ├── readme
│   │   │   ├── sources
│   │   │   ├── sync.c
│   │   │   ├── sync.h
│   │   │   ├── table.c
│   │   │   ├── table.h
│   │   │   ├── table2.c
│   │   │   ├── table2.h
│   │   │   ├── work.c
│   │   │   ├── work.h
│   │   │   ├── work1.c
│   │   │   └── work1.h
│   │   ├── igmpagnt/
│   │   │   ├── defs.h
│   │   │   ├── dllinit.c
│   │   │   ├── igmpagnt.def
│   │   │   ├── igmpagnt.rc
│   │   │   ├── makefile
│   │   │   ├── mibentry.c
│   │   │   ├── mibentry.h
│   │   │   ├── mibfuncs.c
│   │   │   ├── mibfuncs.h
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── inc/
│   │   │   └── ddipinip.h
│   │   ├── ipinip/
│   │   │   ├── adapter.c
│   │   │   ├── adapter.h
│   │   │   ├── bpdummy.c
│   │   │   ├── dbgdummy.c
│   │   │   ├── debug.h
│   │   │   ├── driver.c
│   │   │   ├── driver.h
│   │   │   ├── globals.h
│   │   │   ├── icmpfn.c
│   │   │   ├── icmpfn.h
│   │   │   ├── inc.h
│   │   │   ├── ioctl.c
│   │   │   ├── ioctl.h
│   │   │   ├── ipinip.h
│   │   │   ├── ipinip.ini
│   │   │   ├── ipinip.rc
│   │   │   ├── makefile
│   │   │   ├── ppool.c
│   │   │   ├── ppool.h
│   │   │   ├── rcv.c
│   │   │   ├── rwlock.h
│   │   │   ├── send.c
│   │   │   ├── send.h
│   │   │   ├── sources
│   │   │   ├── tdix.c
│   │   │   └── tdix.h
│   │   ├── mcastmib/
│   │   │   ├── defs.h
│   │   │   ├── load.c
│   │   │   ├── makefile
│   │   │   ├── mcastmib.def
│   │   │   ├── mcastmib.rc
│   │   │   ├── mibentry.c
│   │   │   ├── mibentry.h
│   │   │   ├── mibfuncs.c
│   │   │   ├── mibfuncs.h
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── nat/
│   │   │   ├── direct/
│   │   │   │   ├── direct.c
│   │   │   │   ├── ipnatdir.ini
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── kdext/
│   │   │   │   ├── makefile
│   │   │   │   ├── natext.c
│   │   │   │   ├── natext.def
│   │   │   │   ├── natext.rc
│   │   │   │   └── sources
│   │   │   ├── cache.h
│   │   │   ├── compref.h
│   │   │   ├── debug.h
│   │   │   ├── director.c
│   │   │   ├── director.h
│   │   │   ├── dispatch.c
│   │   │   ├── dispatch.h
│   │   │   ├── edithlp.h
│   │   │   ├── editor.c
│   │   │   ├── editor.h
│   │   │   ├── entry.c
│   │   │   ├── entry.h
│   │   │   ├── icmp.c
│   │   │   ├── icmp.h
│   │   │   ├── if.c
│   │   │   ├── if.h
│   │   │   ├── ipnat.ini
│   │   │   ├── ipnat.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mapping.c
│   │   │   ├── mapping.h
│   │   │   ├── natc.cpp
│   │   │   ├── natc.rc
│   │   │   ├── natschma.mof
│   │   │   ├── natwmi.c
│   │   │   ├── natwmi.h
│   │   │   ├── nbt.c
│   │   │   ├── nbt.h
│   │   │   ├── notify.c
│   │   │   ├── notify.h
│   │   │   ├── pool.c
│   │   │   ├── pool.h
│   │   │   ├── pptp.c
│   │   │   ├── pptp.h
│   │   │   ├── precomp.h
│   │   │   ├── prot.h
│   │   │   ├── raw.c
│   │   │   ├── raw.h
│   │   │   ├── redirect.c
│   │   │   ├── redirect.h
│   │   │   ├── resource.h
│   │   │   ├── rhizome.c
│   │   │   ├── rhizome.h
│   │   │   ├── sort.c
│   │   │   ├── sort.h
│   │   │   ├── sources
│   │   │   ├── ticket.c
│   │   │   ├── ticket.h
│   │   │   ├── timer.c
│   │   │   ├── timer.h
│   │   │   ├── xlate.c
│   │   │   └── xlate.h
│   │   ├── nath323/
│   │   │   ├── ber.h
│   │   │   ├── berdump.c
│   │   │   ├── cblist.cpp
│   │   │   ├── cblist.h
│   │   │   ├── cbridge.cpp
│   │   │   ├── cbridge.h
│   │   │   ├── crv.cpp
│   │   │   ├── crv.h
│   │   │   ├── dstq931.cpp
│   │   │   ├── dynarray.h
│   │   │   ├── emaccept.cpp
│   │   │   ├── emio.cpp
│   │   │   ├── emrecv.cpp
│   │   │   ├── emsend.cpp
│   │   │   ├── gkwsock.cpp
│   │   │   ├── gkwsock.h
│   │   │   ├── h225.asn
│   │   │   ├── h225pp.c
│   │   │   ├── h225pp.h
│   │   │   ├── h235.asn
│   │   │   ├── h245.asn
│   │   │   ├── h245info.cpp
│   │   │   ├── h245info.h
│   │   │   ├── h245pp.c
│   │   │   ├── h245pp.h
│   │   │   ├── h323asn1.cpp
│   │   │   ├── h323asn1.h
│   │   │   ├── h323ics.dsp
│   │   │   ├── h323ics.dsw
│   │   │   ├── h323ics.h
│   │   │   ├── h323icsp.h
│   │   │   ├── intfc.cpp
│   │   │   ├── intfc.h
│   │   │   ├── iocompl.h
│   │   │   ├── ldap.asn
│   │   │   ├── ldap.c
│   │   │   ├── ldap.h
│   │   │   ├── ldappx.cpp
│   │   │   ├── ldappx.h
│   │   │   ├── logchan.cpp
│   │   │   ├── logchan.h
│   │   │   ├── main.cpp
│   │   │   ├── main.h
│   │   │   ├── makefile
│   │   │   ├── mkldap.cmd
│   │   │   ├── ovioctx.h
│   │   │   ├── portmgmt.cpp
│   │   │   ├── portmgmt.h
│   │   │   ├── q931defs.h
│   │   │   ├── q931info.h
│   │   │   ├── q931io.cpp
│   │   │   ├── q931io.h
│   │   │   ├── q931msg.cpp
│   │   │   ├── q931msg.h
│   │   │   ├── rebuild.cmd
│   │   │   ├── rebuild.mak
│   │   │   ├── rtplc.cpp
│   │   │   ├── sockinfo.cpp
│   │   │   ├── sockinfo.h
│   │   │   ├── sources
│   │   │   ├── srcq931.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── t120lc.cpp
│   │   │   ├── timer.cpp
│   │   │   ├── timer.h
│   │   │   ├── timerval.h
│   │   │   ├── util.cpp
│   │   │   ├── util.h
│   │   │   └── version.rc
│   │   ├── nathlp/
│   │   │   ├── alg/
│   │   │   │   ├── algconn.cpp
│   │   │   │   ├── algconn.h
│   │   │   │   ├── algif.cpp
│   │   │   │   ├── algif.h
│   │   │   │   ├── algio.cpp
│   │   │   │   ├── algio.h
│   │   │   │   ├── alglog.h
│   │   │   │   ├── algmsg.cpp
│   │   │   │   ├── algmsg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── natprivateapi_imp.cpp
│   │   │   │   ├── natprivateapi_imp.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rmalg.cpp
│   │   │   │   ├── rmalg.dsp
│   │   │   │   ├── sources
│   │   │   │   └── u.cmd
│   │   │   ├── dhcp/
│   │   │   │   ├── dhcpauto.cpp
│   │   │   │   ├── dhcpauto.h
│   │   │   │   ├── dhcpif.cpp
│   │   │   │   ├── dhcpif.h
│   │   │   │   ├── dhcpio.cpp
│   │   │   │   ├── dhcpio.h
│   │   │   │   ├── dhcplog.h
│   │   │   │   ├── dhcpmsg.cpp
│   │   │   │   ├── dhcpmsg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rmdhcp.cpp
│   │   │   │   └── sources
│   │   │   ├── dll/
│   │   │   │   ├── buffer.cpp
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── internet protocol network address translator component description.htm
│   │   │   │   ├── ip_nat_{251e42dd-acc9-4ed3-a6ea-a1214b238540}.sld
│   │   │   │   ├── ipnathlp.def
│   │   │   │   ├── ipnathlp.ini
│   │   │   │   ├── ipnathlp.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── nathlp.idl
│   │   │   │   ├── precomp.h
│   │   │   │   ├── range.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── rmapi.cpp
│   │   │   │   ├── socket.cpp
│   │   │   │   ├── sources
│   │   │   │   └── timer.cpp
│   │   │   ├── dns/
│   │   │   │   ├── dnsfile.cpp
│   │   │   │   ├── dnsfile.h
│   │   │   │   ├── dnsif.cpp
│   │   │   │   ├── dnsif.h
│   │   │   │   ├── dnsio.cpp
│   │   │   │   ├── dnsio.h
│   │   │   │   ├── dnslog.h
│   │   │   │   ├── dnslookup.cpp
│   │   │   │   ├── dnslookup.h
│   │   │   │   ├── dnsmsg.cpp
│   │   │   │   ├── dnsmsg.h
│   │   │   │   ├── dnsquery.cpp
│   │   │   │   ├── dnsquery.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rmdns.cpp
│   │   │   │   └── sources
│   │   │   ├── ftp/
│   │   │   │   ├── ftpconn.cpp
│   │   │   │   ├── ftpconn.h
│   │   │   │   ├── ftpif.cpp
│   │   │   │   ├── ftpif.h
│   │   │   │   ├── ftpio.cpp
│   │   │   │   ├── ftpio.h
│   │   │   │   ├── ftplog.h
│   │   │   │   ├── ftpmsg.cpp
│   │   │   │   ├── ftpmsg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rmftp.cpp
│   │   │   │   └── sources
│   │   │   ├── h323/
│   │   │   │   ├── h323if.cpp
│   │   │   │   ├── h323if.h
│   │   │   │   ├── h323log.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rmh323.cpp
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── udpbcast.idl
│   │   │   ├── inc/
│   │   │   │   ├── buffer.h
│   │   │   │   ├── compref.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── natapip.h
│   │   │   │   ├── natconn.h
│   │   │   │   ├── nathlpp.h
│   │   │   │   ├── natio.h
│   │   │   │   ├── natlog.h
│   │   │   │   ├── pastlog.h
│   │   │   │   ├── range.h
│   │   │   │   ├── rmalg.h
│   │   │   │   ├── rmapi.h
│   │   │   │   ├── rmdhcp.h
│   │   │   │   ├── rmdns.h
│   │   │   │   ├── rmftp.h
│   │   │   │   ├── rmh323.h
│   │   │   │   ├── rmnat.h
│   │   │   │   ├── socket.h
│   │   │   │   └── timer.h
│   │   │   ├── natapi/
│   │   │   │   ├── makefile
│   │   │   │   ├── natapi.c
│   │   │   │   ├── portapi.c
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── natsvc/
│   │   │   │   ├── csaupdate.cpp
│   │   │   │   ├── csaupdate.h
│   │   │   │   ├── cudpbcast.cpp
│   │   │   │   ├── cudpbcast.h
│   │   │   │   ├── fwlogger.cpp
│   │   │   │   ├── fwlogger.h
│   │   │   │   ├── makefile
│   │   │   │   ├── natarp.cpp
│   │   │   │   ├── natarp.h
│   │   │   │   ├── natconn.cpp
│   │   │   │   ├── natio.cpp
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rmnat.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── svcmain.cpp
│   │   │   │   └── svcmain.h
│   │   │   ├── test/
│   │   │   │   └── nhtest.cpp
│   │   │   └── dirs
│   │   ├── priority/
│   │   │   ├── iprtprio.def
│   │   │   ├── iprtprio.rc
│   │   │   ├── makefile
│   │   │   ├── priority.c
│   │   │   ├── priority.h
│   │   │   └── sources
│   │   ├── rip/
│   │   │   ├── api.c
│   │   │   ├── api.h
│   │   │   ├── defs.h
│   │   │   ├── iprip.h
│   │   │   ├── iprip2.def
│   │   │   ├── log.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── pchrip.h
│   │   │   ├── queue.c
│   │   │   ├── queue.h
│   │   │   ├── rip.rc
│   │   │   ├── riptest.cxx
│   │   │   ├── riptest.h
│   │   │   ├── riptest.rc
│   │   │   ├── route.h
│   │   │   ├── sources
│   │   │   ├── sync.c
│   │   │   ├── sync.h
│   │   │   ├── table.c
│   │   │   ├── table.h
│   │   │   ├── todo.txt
│   │   │   ├── work.c
│   │   │   └── work.h
│   │   ├── ripagnt/
│   │   │   ├── defs.h
│   │   │   ├── load.c
│   │   │   ├── makefile
│   │   │   ├── mibentry.c
│   │   │   ├── mibentry.h
│   │   │   ├── mibfuncs.c
│   │   │   ├── mibfuncs.h
│   │   │   ├── precomp.h
│   │   │   ├── ripagnt.def
│   │   │   ├── ripagnt.rc
│   │   │   └── sources
│   │   ├── rtrmgr/
│   │   │   ├── access.c
│   │   │   ├── access.h
│   │   │   ├── allinc.h
│   │   │   ├── asyncwrk.c
│   │   │   ├── asyncwrk.h
│   │   │   ├── cache.c
│   │   │   ├── close.c
│   │   │   ├── compare.c
│   │   │   ├── defs.h
│   │   │   ├── demand.c
│   │   │   ├── demand.h
│   │   │   ├── disctest.c
│   │   │   ├── disctest.rc
│   │   │   ├── exdeclar.h
│   │   │   ├── filter.c
│   │   │   ├── filter.h
│   │   │   ├── globals.h
│   │   │   ├── if.c
│   │   │   ├── if.h
│   │   │   ├── info.c
│   │   │   ├── info.h
│   │   │   ├── init.c
│   │   │   ├── ipipcfg.c
│   │   │   ├── ipipcfg.h
│   │   │   ├── iprtrmgr.c
│   │   │   ├── iprtrmgr.def
│   │   │   ├── iprtrmgr.h
│   │   │   ├── iprtrmgr.rc
│   │   │   ├── load.c
│   │   │   ├── locate.c
│   │   │   ├── locate.h
│   │   │   ├── logtrdef.h
│   │   │   ├── makefile
│   │   │   ├── map.c
│   │   │   ├── map.h
│   │   │   ├── mbound.c
│   │   │   ├── mbound.h
│   │   │   ├── mcastif.c
│   │   │   ├── mcastif.h
│   │   │   ├── mcmisc.c
│   │   │   ├── mcmisc.h
│   │   │   ├── mhrtbt.c
│   │   │   ├── mhrtbt.h
│   │   │   ├── nat.c
│   │   │   ├── nat.h
│   │   │   ├── proto.h
│   │   │   ├── protodll.c
│   │   │   ├── route.c
│   │   │   ├── route.h
│   │   │   ├── routing.htm
│   │   │   ├── routing_{68208b17-7e36-4c67-a2af-95524a351b7f}.sld
│   │   │   ├── routingcommon.htm
│   │   │   ├── routingcommon_{4048e101-5e6e-4756-a1c0-d839a7e2ba19}.sld
│   │   │   ├── rtmif.c
│   │   │   ├── rtmops.c
│   │   │   ├── rtrdisc.c
│   │   │   ├── rtrdisc.h
│   │   │   ├── sources
│   │   │   ├── stack.c
│   │   │   └── worker.c
│   │   ├── sample/
│   │   │   ├── configentry.c
│   │   │   ├── configentry.h
│   │   │   ├── configmgr.c
│   │   │   ├── configmgr.h
│   │   │   ├── defs.h
│   │   │   ├── hashtable.c
│   │   │   ├── hashtable.h
│   │   │   ├── ipsample.c
│   │   │   ├── ipsample.def
│   │   │   ├── ipsample.h
│   │   │   ├── ipsample.log
│   │   │   ├── ipsample.rc
│   │   │   ├── ipsample.reg
│   │   │   ├── ipsamplemsg.mc
│   │   │   ├── ipsamplerm.h
│   │   │   ├── list.h
│   │   │   ├── log.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── makefile.sdk
│   │   │   ├── mibmgr.c
│   │   │   ├── mibmgr.h
│   │   │   ├── networkentry.c
│   │   │   ├── networkentry.h
│   │   │   ├── networkmgr.c
│   │   │   ├── networkmgr.h
│   │   │   ├── packet.c
│   │   │   ├── packet.h
│   │   │   ├── pchsample.h
│   │   │   ├── readme.txt
│   │   │   ├── rmapi.c
│   │   │   ├── rmapi.h
│   │   │   ├── rtmapi.c
│   │   │   ├── rtmapi.h
│   │   │   ├── sampletest.cxx
│   │   │   ├── sampletest.h
│   │   │   ├── sampletest.rc
│   │   │   ├── socket.c
│   │   │   ├── socket.h
│   │   │   ├── sources
│   │   │   ├── sync.c
│   │   │   ├── sync.h
│   │   │   ├── test.c
│   │   │   ├── utils.c
│   │   │   └── utils.h
│   │   ├── utility/
│   │   │   ├── ipkern/
│   │   │   │   ├── addr.c
│   │   │   │   ├── addr.h
│   │   │   │   ├── arp.c
│   │   │   │   ├── arp.h
│   │   │   │   ├── if.c
│   │   │   │   ├── if.h
│   │   │   │   ├── inc.h
│   │   │   │   ├── ipkern.c
│   │   │   │   ├── ipkern.h
│   │   │   │   ├── ipkern.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── route.c
│   │   │   │   ├── route.h
│   │   │   │   ├── sources
│   │   │   │   └── strdefs.h
│   │   │   └── dirs
│   │   ├── wanarp2/
│   │   │   ├── kdext/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wrp.c
│   │   │   │   ├── wrp.def
│   │   │   │   └── wrp.rc
│   │   │   ├── adapter.c
│   │   │   ├── adapter.h
│   │   │   ├── bpdummy.c
│   │   │   ├── conn.c
│   │   │   ├── conn.h
│   │   │   ├── dbgdummy.c
│   │   │   ├── debug.h
│   │   │   ├── driver.c
│   │   │   ├── driver.h
│   │   │   ├── globals.h
│   │   │   ├── guid.c
│   │   │   ├── guid.h
│   │   │   ├── inc.h
│   │   │   ├── info.c
│   │   │   ├── info.h
│   │   │   ├── ioctl.c
│   │   │   ├── ioctl.h
│   │   │   ├── makefile
│   │   │   ├── rcv.c
│   │   │   ├── rcv.h
│   │   │   ├── ref.h
│   │   │   ├── rwlock.h
│   │   │   ├── send.c
│   │   │   ├── send.h
│   │   │   ├── sources
│   │   │   ├── wanarp.h
│   │   │   └── wanarp.rc
│   │   └── dirs
│   ├── ipx/
│   │   ├── adptif/
│   │   │   ├── adptif.c
│   │   │   ├── adptif.def
│   │   │   ├── adptif.mak
│   │   │   ├── adptif.rc
│   │   │   ├── dialog.dlg
│   │   │   ├── dialog.h
│   │   │   ├── ico10.ico
│   │   │   ├── ico11.ico
│   │   │   ├── icons.h
│   │   │   ├── icons.rc
│   │   │   ├── ipxdefs.h
│   │   │   ├── ipxfwd.c
│   │   │   ├── ipxtest.c
│   │   │   ├── ipxtest.rc
│   │   │   ├── ipxtest2.c
│   │   │   ├── makefile
│   │   │   ├── nictable.c
│   │   │   ├── nictable.h
│   │   │   ├── pingsvc.c
│   │   │   ├── pingsvc.h
│   │   │   ├── pnp.c
│   │   │   ├── pnp.h
│   │   │   ├── sources
│   │   │   └── watcher.c
│   │   ├── autonet/
│   │   │   ├── autonet.c
│   │   │   ├── makefile
│   │   │   ├── netnum.cpp
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── adapter.h
│   │   │   ├── fwif.h
│   │   │   ├── ipxanet.h
│   │   │   ├── ipxcpif.h
│   │   │   ├── ipxif.h
│   │   │   └── utils.h
│   │   ├── ipxwan/
│   │   │   ├── adptmgr.c
│   │   │   ├── io.c
│   │   │   ├── ipxwan.c
│   │   │   ├── ipxwan.def
│   │   │   ├── ipxwan.h
│   │   │   ├── ipxwan.rc
│   │   │   ├── iwdbg.c
│   │   │   ├── iwdbg.h
│   │   │   ├── makefile
│   │   │   ├── packet.h
│   │   │   ├── precomp.h
│   │   │   ├── prot.h
│   │   │   ├── protocol.c
│   │   │   ├── sources
│   │   │   ├── timer.c
│   │   │   └── workitem.c
│   │   ├── rip/
│   │   │   ├── changebc.c
│   │   │   ├── filter.c
│   │   │   ├── globals.c
│   │   │   ├── ifdbase.c
│   │   │   ├── ifmgr.c
│   │   │   ├── io.c
│   │   │   ├── ipxrip.def
│   │   │   ├── ipxrip.rc
│   │   │   ├── makefile
│   │   │   ├── mib.c
│   │   │   ├── packet.h
│   │   │   ├── periodbc.c
│   │   │   ├── precomp.h
│   │   │   ├── prot.h
│   │   │   ├── registry.c
│   │   │   ├── ripdbg.c
│   │   │   ├── ripdbg.h
│   │   │   ├── ripint.h
│   │   │   ├── ripmain.c
│   │   │   ├── rippkt.c
│   │   │   ├── ripproc.c
│   │   │   ├── rtmif.c
│   │   │   ├── sources
│   │   │   ├── timer.c
│   │   │   ├── update.c
│   │   │   └── workitem.c
│   │   ├── rtrmgr/
│   │   │   ├── test/
│   │   │   │   ├── config.c
│   │   │   │   ├── router.c
│   │   │   │   ├── rtrtest.c
│   │   │   │   ├── rtrtest2.c
│   │   │   │   ├── sources
│   │   │   │   └── testmib.c
│   │   │   ├── adpdbase.c
│   │   │   ├── adptmgr.c
│   │   │   ├── connreq.c
│   │   │   ├── cpstub.c
│   │   │   ├── globals.c
│   │   │   ├── ifdbase.c
│   │   │   ├── ifmgr.c
│   │   │   ├── ipxcpif.c
│   │   │   ├── ipxrtmgr.def
│   │   │   ├── makefile
│   │   │   ├── mib.c
│   │   │   ├── mibif.c
│   │   │   ├── mibprot.h
│   │   │   ├── mibroute.c
│   │   │   ├── mibserv.c
│   │   │   ├── misc.c
│   │   │   ├── precomp.h
│   │   │   ├── rpal.c
│   │   │   ├── rtmif.c
│   │   │   ├── rtrdbg.c
│   │   │   ├── rtrdbg.h
│   │   │   ├── rtrmgr.c
│   │   │   ├── rtrmgr.h
│   │   │   ├── rtrmgr.rc
│   │   │   ├── rtrprot.h
│   │   │   ├── sources
│   │   │   ├── timer.c
│   │   │   └── update.c
│   │   ├── sap/
│   │   │   ├── client/
│   │   │   │   ├── advapi.c
│   │   │   │   ├── bindlib.c
│   │   │   │   ├── init.c
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── testdlg.dlg
│   │   │   │   ├── testdlg.h
│   │   │   │   ├── testsap.c
│   │   │   │   └── testsap.rc
│   │   │   ├── adaptdb.c
│   │   │   ├── adaptdb.h
│   │   │   ├── asresmgr.c
│   │   │   ├── asresmgr.h
│   │   │   ├── filters.c
│   │   │   ├── filters.h
│   │   │   ├── intfdb.c
│   │   │   ├── intfdb.h
│   │   │   ├── ipxsap.def
│   │   │   ├── lpcmgr.c
│   │   │   ├── lpcmgr.h
│   │   │   ├── makefile
│   │   │   ├── netio.c
│   │   │   ├── netio.h
│   │   │   ├── routerif.c
│   │   │   ├── sap.rc
│   │   │   ├── sapdebug.c
│   │   │   ├── sapdebug.h
│   │   │   ├── sapdefs.h
│   │   │   ├── saplpc.h
│   │   │   ├── sapmain.c
│   │   │   ├── sapmain.h
│   │   │   ├── sapp.h
│   │   │   ├── serverdb.c
│   │   │   ├── serverdb.h
│   │   │   ├── sources
│   │   │   ├── svcsif.c
│   │   │   ├── syncpool.c
│   │   │   ├── syncpool.h
│   │   │   ├── timermgr.c
│   │   │   ├── timermgr.h
│   │   │   ├── workers.c
│   │   │   └── workers.h
│   │   ├── snmp/
│   │   │   ├── debug.h
│   │   │   ├── makefile
│   │   │   ├── mipxe.h
│   │   │   ├── mipxf.c
│   │   │   ├── mipxf.h
│   │   │   ├── mripsape.h
│   │   │   ├── mripsapf.c
│   │   │   ├── mripsapf.h
│   │   │   ├── nipxe.h
│   │   │   ├── nipxf.c
│   │   │   ├── nipxf.h
│   │   │   ├── precomp.h
│   │   │   ├── rtipxmib.c
│   │   │   ├── rtipxmib.def
│   │   │   ├── rtipxmib.h
│   │   │   ├── rtipxmib.rc
│   │   │   ├── sources
│   │   │   ├── svccache.c
│   │   │   └── svccache.h
│   │   └── dirs
│   ├── mgm/
│   │   ├── defs.h
│   │   ├── enum.c
│   │   ├── enum.h
│   │   ├── forward.c
│   │   ├── forward.h
│   │   ├── group.c
│   │   ├── group.h
│   │   ├── if.c
│   │   ├── if.h
│   │   ├── ipmgm.h
│   │   ├── log.h
│   │   ├── makefile
│   │   ├── mgm.c
│   │   ├── mgmrtm.h
│   │   ├── packet.c
│   │   ├── pchmgm.h
│   │   ├── protocol.c
│   │   ├── protocol.h
│   │   ├── route.c
│   │   ├── route.h
│   │   ├── scope.c
│   │   ├── scope.h
│   │   ├── sources
│   │   ├── sync.c
│   │   ├── sync.h
│   │   ├── timer.c
│   │   ├── timer.h
│   │   └── todo.lst
│   ├── mprmsg/
│   │   ├── evttbl.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── messages.rc
│   │   ├── mprmsg.c
│   │   ├── mprmsg.def
│   │   └── sources
│   ├── ndis/
│   │   ├── asyncmac/
│   │   │   ├── asyframe.h
│   │   │   ├── asyncall.h
│   │   │   ├── asynchrd.h
│   │   │   ├── asyncmac.c
│   │   │   ├── asyncmac.rc
│   │   │   ├── asyncsft.h
│   │   │   ├── chkcomm.c
│   │   │   ├── crc.c
│   │   │   ├── crcppp.c
│   │   │   ├── crcppp.h
│   │   │   ├── crctable.h
│   │   │   ├── data.c
│   │   │   ├── debug.h
│   │   │   ├── detect.c
│   │   │   ├── digiser.h
│   │   │   ├── frame.h
│   │   │   ├── globals.h
│   │   │   ├── init.c
│   │   │   ├── init.h
│   │   │   ├── io.c
│   │   │   ├── ioctl.c
│   │   │   ├── irps.c
│   │   │   ├── makefile
│   │   │   ├── mp.c
│   │   │   ├── oid.c
│   │   │   ├── pppframe.c
│   │   │   ├── pppread.c
│   │   │   ├── read.c
│   │   │   ├── send.c
│   │   │   ├── serial.c
│   │   │   ├── slipfram.c
│   │   │   ├── slipread.c
│   │   │   ├── sources
│   │   │   └── write.c
│   │   ├── ndistapi/
│   │   │   ├── makefile
│   │   │   ├── ndistapi.c
│   │   │   ├── ndistapi.rc
│   │   │   ├── ndistapi.src
│   │   │   ├── private.h
│   │   │   └── sources
│   │   ├── ndiswan/
│   │   │   ├── export/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── kdext/
│   │   │   │   ├── api.c
│   │   │   │   ├── display.c
│   │   │   │   ├── display.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wanhelp.c
│   │   │   │   ├── wanhelp.def
│   │   │   │   ├── wanhelp.h
│   │   │   │   └── wanhelp.rc
│   │   │   ├── adapter.h
│   │   │   ├── ccp.c
│   │   │   ├── cl.c
│   │   │   ├── cm.c
│   │   │   ├── cnvint.c
│   │   │   ├── compress.c
│   │   │   ├── compress.h
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── global.h
│   │   │   ├── indicate.c
│   │   │   ├── init.c
│   │   │   ├── io.c
│   │   │   ├── isdn.h
│   │   │   ├── loopback.c
│   │   │   ├── memory.c
│   │   │   ├── miniport.c
│   │   │   ├── ndiswan.rc
│   │   │   ├── oidadd.h
│   │   │   ├── packet.h
│   │   │   ├── protocol.c
│   │   │   ├── receive.c
│   │   │   ├── request.c
│   │   │   ├── send.c
│   │   │   ├── sources.inc
│   │   │   ├── tags.slk
│   │   │   ├── tapi.c
│   │   │   ├── tcpip.h
│   │   │   ├── transdrv.h
│   │   │   ├── util.c
│   │   │   ├── vjslip.c
│   │   │   ├── vjslip.h
│   │   │   ├── wan.h
│   │   │   ├── wanadd.h
│   │   │   ├── wandefs.h
│   │   │   ├── wanproto.h
│   │   │   └── wantypes.h
│   │   ├── ndproxy/
│   │   │   ├── kdext/
│   │   │   │   ├── dsocode.c
│   │   │   │   ├── exts.h
│   │   │   │   ├── kdexts.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── precomp.h
│   │   │   │   ├── pxext.c
│   │   │   │   ├── pxext.def
│   │   │   │   ├── pxext.h
│   │   │   │   ├── pxext.rc
│   │   │   │   ├── pxext.txt
│   │   │   │   ├── pxkd.def
│   │   │   │   └── sources
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── proxy.h
│   │   │   ├── px.rc
│   │   │   ├── pxcl.c
│   │   │   ├── pxcm.c
│   │   │   ├── pxco.c
│   │   │   ├── pxdebug.c
│   │   │   ├── pxdefs.h
│   │   │   ├── pxinit.c
│   │   │   ├── pxntinit.c
│   │   │   ├── pxtapi.c
│   │   │   ├── pxtapi.h
│   │   │   ├── pxtypes.h
│   │   │   ├── pxutils.c
│   │   │   └── sources
│   │   ├── rasl2tp/
│   │   │   ├── kdext/
│   │   │   │   ├── dsocode.c
│   │   │   │   ├── exts.h
│   │   │   │   ├── kdexts.c
│   │   │   │   ├── l2tp.def
│   │   │   │   ├── l2tpext.c
│   │   │   │   ├── l2tpext.def
│   │   │   │   ├── l2tpext.h
│   │   │   │   ├── l2tpext.rc
│   │   │   │   ├── l2tpext.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── bpool.c
│   │   │   ├── bpool.h
│   │   │   ├── cm.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── fsm.c
│   │   │   ├── l2tp.h
│   │   │   ├── l2tpp.h
│   │   │   ├── l2tprfc.h
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── md5.h
│   │   │   ├── md5c.c
│   │   │   ├── mp.c
│   │   │   ├── ppool.c
│   │   │   ├── ppool.h
│   │   │   ├── receive.c
│   │   │   ├── send.c
│   │   │   ├── sources
│   │   │   ├── tdix.c
│   │   │   ├── tdix.h
│   │   │   ├── timer.c
│   │   │   ├── timer.h
│   │   │   ├── util.c
│   │   │   └── version.rc
│   │   ├── raspppoe/
│   │   │   ├── bpool.c
│   │   │   ├── bpool.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── fsm.c
│   │   │   ├── fsm.h
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── miniport.c
│   │   │   ├── miniport.h
│   │   │   ├── packet.c
│   │   │   ├── packet.h
│   │   │   ├── ppool.c
│   │   │   ├── ppool.h
│   │   │   ├── protocol.c
│   │   │   ├── protocol.h
│   │   │   ├── sources
│   │   │   ├── tapi.c
│   │   │   ├── tapi.h
│   │   │   ├── timer.c
│   │   │   ├── timer.h
│   │   │   ├── util.c
│   │   │   ├── util.h
│   │   │   └── version.rc
│   │   ├── raspptp/
│   │   │   ├── common/
│   │   │   │   ├── bpool.c
│   │   │   │   ├── bpool.h
│   │   │   │   ├── call.c
│   │   │   │   ├── control.c
│   │   │   │   ├── ctdi.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── filelog.h
│   │   │   │   ├── makefile
│   │   │   │   ├── miniport.c
│   │   │   │   ├── protocol.h
│   │   │   │   ├── raspptp.c
│   │   │   │   ├── raspptp.h
│   │   │   │   ├── sources
│   │   │   │   └── tapi.c
│   │   │   ├── nt/
│   │   │   │   ├── ctdi.c
│   │   │   │   ├── ctdios.h
│   │   │   │   ├── dbgapi.c
│   │   │   │   ├── dbgapi.h
│   │   │   │   ├── makefile
│   │   │   │   ├── osinc.h
│   │   │   │   ├── sources
│   │   │   │   └── thread.c
│   │   │   ├── pptpkdx/
│   │   │   │   ├── makefile
│   │   │   │   ├── pptpkdx.c
│   │   │   │   ├── pptpkdx.def
│   │   │   │   ├── pptpkdx.rc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── raspptp.rc
│   │   ├── raspti/
│   │   │   ├── bpool.c
│   │   │   ├── bpool.h
│   │   │   ├── cm.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── mp.c
│   │   │   ├── ppool.c
│   │   │   ├── ppool.h
│   │   │   ├── ptilink.h
│   │   │   ├── ptiwan.h
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   └── version.rc
│   │   └── dirs
│   ├── netsh/
│   │   ├── aaaa/
│   │   │   ├── aaaaconfig.cpp
│   │   │   ├── aaaaconfig.h
│   │   │   ├── aaaahndl.cpp
│   │   │   ├── aaaahndl.h
│   │   │   ├── aaaamon.c
│   │   │   ├── aaaamon.def
│   │   │   ├── aaaamon.h
│   │   │   ├── aaaamon.rc
│   │   │   ├── aaaamontr.h
│   │   │   ├── aaaaversion.cpp
│   │   │   ├── aaaaversion.h
│   │   │   ├── base64tool.cpp
│   │   │   ├── base64tool.h
│   │   │   ├── context.cpp
│   │   │   ├── context.h
│   │   │   ├── iasmdbtool.cpp
│   │   │   ├── iasmdbtool.h
│   │   │   ├── makefile
│   │   │   ├── rmstring.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── strdefs.h
│   │   │   ├── utils.cpp
│   │   │   └── utils.h
│   │   ├── embedded/
│   │   │   ├── ifmon.htm
│   │   │   ├── ifmon{31223b4d-f0b1-4a50-b97d-a322cdf2f93a}.sld
│   │   │   ├── ipmon.htm
│   │   │   ├── ipmon{86e1abcf-97dd-4577-9b2c-66d34003c8ad}.sld
│   │   │   ├── netsh.htm
│   │   │   ├── netsh.txt
│   │   │   ├── netsh{9db31ae1-ff2c-439b-8d54-e6658cb06773}.sld
│   │   │   ├── rasmon.htm
│   │   │   └── rasmon{91c47bf0-f0ac-4e8e-8f67-616526c28465}.sld
│   │   ├── if/
│   │   │   ├── context.c
│   │   │   ├── context.h
│   │   │   ├── defs.h
│   │   │   ├── ifhandle.c
│   │   │   ├── ifhandle.h
│   │   │   ├── ifip.c
│   │   │   ├── ifip.h
│   │   │   ├── ifip1.c
│   │   │   ├── ifmon.c
│   │   │   ├── ifmon.def
│   │   │   ├── ifmon.h
│   │   │   ├── ifmon.rc
│   │   │   ├── ifstring.h
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── repair.c
│   │   │   ├── routerdb.c
│   │   │   ├── routerdb.h
│   │   │   ├── routerif.c
│   │   │   ├── routerif.h
│   │   │   ├── showmib.c
│   │   │   ├── showmib.h
│   │   │   ├── sources
│   │   │   ├── strdefs.h
│   │   │   ├── utils.c
│   │   │   └── utils.h
│   │   ├── inc/
│   │   │   ├── ipmontr.h
│   │   │   ├── ipxmontr.h
│   │   │   └── macros.h
│   │   ├── ip/
│   │   │   ├── ipmon/
│   │   │   │   ├── boundary.c
│   │   │   │   ├── boundary.h
│   │   │   │   ├── filter.c
│   │   │   │   ├── filter.h
│   │   │   │   ├── info.c
│   │   │   │   ├── info.h
│   │   │   │   ├── ipcfg.c
│   │   │   │   ├── ipcfg.h
│   │   │   │   ├── iphandle.c
│   │   │   │   ├── iphandle.h
│   │   │   │   ├── ipip.c
│   │   │   │   ├── ipip.h
│   │   │   │   ├── ipmon.c
│   │   │   │   ├── ipmon.h
│   │   │   │   ├── ipmontr.def
│   │   │   │   ├── ipmontr.rc
│   │   │   │   ├── ipstring.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mprip.c
│   │   │   │   ├── mprip.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── remras.h
│   │   │   │   ├── route.c
│   │   │   │   ├── route.h
│   │   │   │   ├── routing.c
│   │   │   │   ├── routing.h
│   │   │   │   ├── rtmv2.c
│   │   │   │   ├── rtrreset.c
│   │   │   │   ├── showmib.c
│   │   │   │   ├── showmib.h
│   │   │   │   ├── sources
│   │   │   │   ├── strdefs.h
│   │   │   │   ├── utils.c
│   │   │   │   └── utils.h
│   │   │   ├── preview/
│   │   │   │   ├── common.c
│   │   │   │   ├── common.h
│   │   │   │   ├── ipprodefs.h
│   │   │   │   ├── ipprvwdefs.h
│   │   │   │   ├── ipprvwmon.def
│   │   │   │   ├── ipprvwmon.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── msdp.c
│   │   │   │   ├── msdp.h
│   │   │   │   ├── msdpcfg.c
│   │   │   │   ├── msdpcfg.h
│   │   │   │   ├── msdpmib.c
│   │   │   │   ├── msdpmib.h
│   │   │   │   ├── msdpopt.c
│   │   │   │   ├── msdpopt.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── prstring.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── strdefs.h
│   │   │   │   ├── utils.c
│   │   │   │   ├── utils.h
│   │   │   │   ├── vrrphlp.c
│   │   │   │   ├── vrrphlp.h
│   │   │   │   ├── vrrphlpcfg.c
│   │   │   │   ├── vrrphlpcfg.h
│   │   │   │   ├── vrrphlpopt.c
│   │   │   │   └── vrrphlpopt.h
│   │   │   ├── sample/
│   │   │   │   ├── common.c
│   │   │   │   ├── common.h
│   │   │   │   ├── ipsample.reg
│   │   │   │   ├── ipsamplemn.def
│   │   │   │   ├── ipsamplemn.rc
│   │   │   │   ├── ipsamplerm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.sdk
│   │   │   │   ├── precomp.h
│   │   │   │   ├── prstring.h
│   │   │   │   ├── readme
│   │   │   │   ├── sample.c
│   │   │   │   ├── sample.h
│   │   │   │   ├── samplecfg.c
│   │   │   │   ├── samplecfg.h
│   │   │   │   ├── samplegetopt.c
│   │   │   │   ├── samplegetopt.h
│   │   │   │   ├── samplemib.c
│   │   │   │   ├── samplemib.h
│   │   │   │   ├── sources
│   │   │   │   ├── strdefs.h
│   │   │   │   ├── utils.c
│   │   │   │   └── utils.h
│   │   │   └── dirs
│   │   ├── ipx/
│   │   │   ├── ipxmon/
│   │   │   │   ├── ipxgl.c
│   │   │   │   ├── ipxgl.h
│   │   │   │   ├── ipxhandle.c
│   │   │   │   ├── ipxhandle.h
│   │   │   │   ├── ipxifs.c
│   │   │   │   ├── ipxifs.h
│   │   │   │   ├── ipxmon.h
│   │   │   │   ├── ipxmontr.c
│   │   │   │   ├── ipxmontr.def
│   │   │   │   ├── ipxmontr.rc
│   │   │   │   ├── ipxmsgs.mc
│   │   │   │   ├── ipxstrng.h
│   │   │   │   ├── ipxstrs.h
│   │   │   │   ├── ipxstrs.rc
│   │   │   │   ├── ipxutil.c
│   │   │   │   ├── ipxutil.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── precomp.h
│   │   │   │   ├── routes.c
│   │   │   │   ├── routes.h
│   │   │   │   ├── services.c
│   │   │   │   ├── services.h
│   │   │   │   ├── sources
│   │   │   │   ├── stroutes.c
│   │   │   │   ├── stroutes.h
│   │   │   │   ├── stsvcs.c
│   │   │   │   ├── stsvcs.h
│   │   │   │   ├── tfflts.c
│   │   │   │   └── tfflts.h
│   │   │   ├── protocols/
│   │   │   │   ├── common.c
│   │   │   │   ├── common.h
│   │   │   │   ├── ipxmsgs.mc
│   │   │   │   ├── ipxpromn.def
│   │   │   │   ├── ipxpromn.rc
│   │   │   │   ├── ipxstrng.h
│   │   │   │   ├── ipxstrs.h
│   │   │   │   ├── ipxstrs.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── nb.c
│   │   │   │   ├── nbifs.c
│   │   │   │   ├── nbifs.h
│   │   │   │   ├── nbnames.c
│   │   │   │   ├── nbnames.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rip.c
│   │   │   │   ├── ripflts.c
│   │   │   │   ├── ripflts.h
│   │   │   │   ├── ripgl.c
│   │   │   │   ├── ripgl.h
│   │   │   │   ├── ripifs.c
│   │   │   │   ├── ripifs.h
│   │   │   │   ├── sap.c
│   │   │   │   ├── sapflts.c
│   │   │   │   ├── sapflts.h
│   │   │   │   ├── sapgl.c
│   │   │   │   ├── sapgl.h
│   │   │   │   ├── sapifs.c
│   │   │   │   ├── sapifs.h
│   │   │   │   ├── sources
│   │   │   │   ├── utils.c
│   │   │   │   └── utils.h
│   │   │   └── dirs
│   │   ├── ras/
│   │   │   ├── client.c
│   │   │   ├── client.h
│   │   │   ├── context.c
│   │   │   ├── context.h
│   │   │   ├── defs.h
│   │   │   ├── domhndl.c
│   │   │   ├── domhndl.h
│   │   │   ├── logging.c
│   │   │   ├── logging.h
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── rasaaaa.c
│   │   │   ├── rasaaaa.h
│   │   │   ├── rasadmon.c
│   │   │   ├── rasat.c
│   │   │   ├── rasat.h
│   │   │   ├── rasflag.c
│   │   │   ├── rasflag.h
│   │   │   ├── rashndl.c
│   │   │   ├── rashndl.h
│   │   │   ├── rasip.c
│   │   │   ├── rasip.h
│   │   │   ├── rasipx.c
│   │   │   ├── rasipx.h
│   │   │   ├── rasmon.c
│   │   │   ├── rasmon.h
│   │   │   ├── rasmon.rc
│   │   │   ├── rasmontr.def
│   │   │   ├── rasmontr.h
│   │   │   ├── rasnbf.c
│   │   │   ├── rasnbf.h
│   │   │   ├── rmstring.h
│   │   │   ├── sources
│   │   │   ├── strdefs.h
│   │   │   ├── user.c
│   │   │   ├── user.h
│   │   │   ├── userhndl.c
│   │   │   ├── userhndl.h
│   │   │   ├── utils.c
│   │   │   └── utils.h
│   │   ├── shell/
│   │   │   ├── alias.c
│   │   │   ├── alias.h
│   │   │   ├── defs.h
│   │   │   ├── guidmap.c
│   │   │   ├── guidmap.h
│   │   │   ├── handle.c
│   │   │   ├── handle.h
│   │   │   ├── makefile
│   │   │   ├── netsh.def
│   │   │   ├── nsstring.h
│   │   │   ├── precomp.h
│   │   │   ├── reghlp.c
│   │   │   ├── reghlp.h
│   │   │   ├── shell.c
│   │   │   ├── shell.h
│   │   │   ├── shell.rc
│   │   │   ├── sources
│   │   │   ├── strdefs.h
│   │   │   ├── utils.c
│   │   │   ├── utils.h
│   │   │   └── wmi.cpp
│   │   └── dirs
│   ├── ras/
│   │   ├── autodial/
│   │   │   ├── rasacd/
│   │   │   │   ├── acddefs.h
│   │   │   │   ├── api.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mem.c
│   │   │   │   ├── mem.h
│   │   │   │   ├── ntdisp.c
│   │   │   │   ├── ntinit.c
│   │   │   │   ├── rasacd.rc
│   │   │   │   ├── request.c
│   │   │   │   ├── request.h
│   │   │   │   ├── sources
│   │   │   │   ├── table.c
│   │   │   │   ├── table.h
│   │   │   │   └── timer.c
│   │   │   ├── rasadhlp/
│   │   │   │   ├── autodial.c
│   │   │   │   ├── autodial.h
│   │   │   │   ├── init.c
│   │   │   │   ├── makefile
│   │   │   │   ├── rasadhlp.def
│   │   │   │   ├── rasadhlp.rc
│   │   │   │   ├── sources
│   │   │   │   └── winsock.c
│   │   │   ├── rasauto/
│   │   │   │   ├── access.c
│   │   │   │   ├── access.h
│   │   │   │   ├── addrmap.c
│   │   │   │   ├── addrmap.h
│   │   │   │   ├── connect.c
│   │   │   │   ├── imperson.c
│   │   │   │   ├── imperson.h
│   │   │   │   ├── init.c
│   │   │   │   ├── init.h
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── misc.h
│   │   │   │   ├── netmap.c
│   │   │   │   ├── netmap.h
│   │   │   │   ├── pnp.c
│   │   │   │   ├── process.c
│   │   │   │   ├── process.h
│   │   │   │   ├── radebug.h
│   │   │   │   ├── rasauto.def
│   │   │   │   ├── rasauto.rc
│   │   │   │   ├── rasprocs.c
│   │   │   │   ├── rasprocs.h
│   │   │   │   ├── reg.c
│   │   │   │   ├── reg.h
│   │   │   │   ├── service.c
│   │   │   │   ├── sources
│   │   │   │   ├── table.c
│   │   │   │   ├── table.h
│   │   │   │   ├── tapiproc.c
│   │   │   │   └── tapiproc.h
│   │   │   ├── rasautou/
│   │   │   │   ├── makefile
│   │   │   │   ├── rasautou.c
│   │   │   │   ├── rasautou.exe.manifest
│   │   │   │   ├── rasautou.rc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── ddm/
│   │   │   ├── adminapi.c
│   │   │   ├── arapif.c
│   │   │   ├── closehnd.c
│   │   │   ├── connobj.c
│   │   │   ├── ddm.h
│   │   │   ├── ddm.rc
│   │   │   ├── ddmif.c
│   │   │   ├── devobj.c
│   │   │   ├── evdsptch.c
│   │   │   ├── handlers.h
│   │   │   ├── ifobject.c
│   │   │   ├── makefile
│   │   │   ├── mediaobj.c
│   │   │   ├── mprddm.def
│   │   │   ├── objects.h
│   │   │   ├── pnphand.c
│   │   │   ├── ppphand.c
│   │   │   ├── rasapihd.c
│   │   │   ├── rasapiif.c
│   │   │   ├── rasapiif.h
│   │   │   ├── rasmanif.c
│   │   │   ├── rasmanif.h
│   │   │   ├── registry.c
│   │   │   ├── rmhand.c
│   │   │   ├── routerif.c
│   │   │   ├── routerif.h
│   │   │   ├── sources
│   │   │   ├── svchand.c
│   │   │   ├── timehand.c
│   │   │   ├── timer.c
│   │   │   ├── timer.h
│   │   │   ├── util.c
│   │   │   └── util.h
│   │   ├── hlp/
│   │   │   ├── makefile
│   │   │   ├── rasadmin.cnt
│   │   │   ├── rasadmin.hlp
│   │   │   ├── rasgloss.cnt
│   │   │   ├── rasgloss.hlp
│   │   │   ├── rasphone.cnt
│   │   │   ├── rasphone.hlp
│   │   │   ├── rasread.txt
│   │   │   ├── rassetup.cnt
│   │   │   ├── rassetup.hlp
│   │   │   ├── script.doc
│   │   │   └── sources
│   │   ├── idl/
│   │   │   ├── imports.idl
│   │   │   ├── makefile
│   │   │   ├── rasrpc.acf
│   │   │   ├── rasrpc.idl
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── arapif.h
│   │   │   ├── clauth.h
│   │   │   ├── ddmif.h
│   │   │   ├── ddmparms.h
│   │   │   ├── device.h
│   │   │   ├── eaptypeid.h
│   │   │   ├── imports.h
│   │   │   ├── interror.h
│   │   │   ├── isdn.h
│   │   │   ├── media.h
│   │   │   ├── mxsint.h
│   │   │   ├── nbfcpif.h
│   │   │   ├── nbgparms.h
│   │   │   ├── nbgtwyif.h
│   │   │   ├── nbgutils.h
│   │   │   ├── pipemsg.h
│   │   │   ├── pppcp.h
│   │   │   ├── rasauth.h
│   │   │   ├── rasfile.h
│   │   │   ├── rasmxs.h
│   │   │   ├── rasndis.h
│   │   │   ├── sechost.h
│   │   │   ├── serial.h
│   │   │   ├── srvauth.h
│   │   │   └── uiip.h
│   │   ├── inf/
│   │   │   ├── makefile
│   │   │   ├── modem.inf
│   │   │   ├── pad.inf
│   │   │   ├── sources
│   │   │   └── switch.inf
│   │   ├── ini/
│   │   │   ├── makefile
│   │   │   ├── shared~1.ini
│   │   │   └── sources
│   │   ├── ppp/
│   │   │   ├── auth/
│   │   │   │   ├── nt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ntauth.c
│   │   │   │   │   ├── ntauth.h
│   │   │   │   │   ├── rasauth.def
│   │   │   │   │   ├── rasauth.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── radius/
│   │   │   │   │   ├── test/
│   │   │   │   │   │   └── radtest.cpp
│   │   │   │   │   ├── hmacmd5.c
│   │   │   │   │   ├── hmacmd5.h
│   │   │   │   │   ├── lsa.c
│   │   │   │   │   ├── lsa.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── md5.c
│   │   │   │   │   ├── md5.h
│   │   │   │   │   ├── packconv.c
│   │   │   │   │   ├── perfmon.c
│   │   │   │   │   ├── perfmon.h
│   │   │   │   │   ├── radclnt.c
│   │   │   │   │   ├── radclnt.h
│   │   │   │   │   ├── radclnt.ini
│   │   │   │   │   ├── radclnt.rc
│   │   │   │   │   ├── radsrvrs.c
│   │   │   │   │   ├── rasrad.def
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── common/
│   │   │   │   ├── attrib.c
│   │   │   │   ├── clsa.c
│   │   │   │   ├── encrypt.c
│   │   │   │   ├── hostwire.c
│   │   │   │   ├── makefile
│   │   │   │   ├── md5.h
│   │   │   │   ├── md5c.c
│   │   │   │   ├── misc.c
│   │   │   │   ├── parambuf.c
│   │   │   │   ├── ppputil.h
│   │   │   │   ├── pwutil.c
│   │   │   │   └── sources
│   │   │   ├── eaptls/
│   │   │   │   ├── ceapcfg.cpp
│   │   │   │   ├── ceapcfg.h
│   │   │   │   ├── ceapcfg.rgs
│   │   │   │   ├── dialog.c
│   │   │   │   ├── eaptls.c
│   │   │   │   ├── eaptls.h
│   │   │   │   ├── exports.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── rastls.def
│   │   │   │   ├── rastls.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── scard.c
│   │   │   │   ├── sources
│   │   │   │   └── util.c
│   │   │   ├── engine/
│   │   │   │   ├── auth.c
│   │   │   │   ├── auth.h
│   │   │   │   ├── bap.c
│   │   │   │   ├── bap.h
│   │   │   │   ├── bltincps.h
│   │   │   │   ├── callback.c
│   │   │   │   ├── callback.h
│   │   │   │   ├── init.c
│   │   │   │   ├── init.h
│   │   │   │   ├── lcp.c
│   │   │   │   ├── lcp.h
│   │   │   │   ├── makefile
│   │   │   │   ├── ppp.h
│   │   │   │   ├── pppapi.c
│   │   │   │   ├── rasppp.def
│   │   │   │   ├── rasppp.rc
│   │   │   │   ├── receive.c
│   │   │   │   ├── receive.h
│   │   │   │   ├── smaction.c
│   │   │   │   ├── smaction.h
│   │   │   │   ├── smevents.c
│   │   │   │   ├── smevents.h
│   │   │   │   ├── sources
│   │   │   │   ├── timer.c
│   │   │   │   ├── timer.h
│   │   │   │   ├── util.c
│   │   │   │   ├── util.h
│   │   │   │   ├── ver.rc
│   │   │   │   ├── worker.c
│   │   │   │   └── worker.h
│   │   │   ├── rasatcp/
│   │   │   │   ├── exports.c
│   │   │   │   ├── makefile
│   │   │   │   ├── rasatcp.c
│   │   │   │   ├── rasatcp.h
│   │   │   │   ├── rasatcp.rc
│   │   │   │   └── sources
│   │   │   ├── rasbacp/
│   │   │   │   ├── makefile
│   │   │   │   ├── rasbacp.c
│   │   │   │   ├── rasbacp.h
│   │   │   │   ├── rasbacp.rc
│   │   │   │   └── sources
│   │   │   ├── rascbcp/
│   │   │   │   ├── makefile
│   │   │   │   ├── rascbcp.c
│   │   │   │   ├── rascbcp.h
│   │   │   │   ├── rascbcp.rc
│   │   │   │   └── sources
│   │   │   ├── rasccp/
│   │   │   │   ├── makefile
│   │   │   │   ├── rasccp.c
│   │   │   │   ├── rasccp.h
│   │   │   │   ├── rasccp.rc
│   │   │   │   └── sources
│   │   │   ├── raschap/
│   │   │   │   ├── ceapcfg.cpp
│   │   │   │   ├── ceapcfg.h
│   │   │   │   ├── ceapcfg.rgs
│   │   │   │   ├── chapx.txt
│   │   │   │   ├── debug.h
│   │   │   │   ├── eapchap.c
│   │   │   │   ├── exports.cpp
│   │   │   │   ├── ezlogon.c
│   │   │   │   ├── ezlogon.h
│   │   │   │   ├── makefile
│   │   │   │   ├── ntauth.c
│   │   │   │   ├── raschap.c
│   │   │   │   ├── raschap.def
│   │   │   │   ├── raschap.h
│   │   │   │   ├── raschap.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── slsa.c
│   │   │   │   └── sources
│   │   │   ├── raseap/
│   │   │   │   ├── test/
│   │   │   │   │   ├── ceapcfg.cpp
│   │   │   │   │   ├── ceapcfg.h
│   │   │   │   │   ├── ceapcfg.rgs
│   │   │   │   │   ├── eap.c
│   │   │   │   │   ├── eap.def
│   │   │   │   │   ├── eap.h
│   │   │   │   │   ├── eap.rc
│   │   │   │   │   ├── exports.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.sdk
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── makefile
│   │   │   │   ├── raseap.c
│   │   │   │   ├── raseap.h
│   │   │   │   ├── raseap.rc
│   │   │   │   └── sources
│   │   │   ├── rasipcp/
│   │   │   │   ├── makefile
│   │   │   │   ├── rasipcp.c
│   │   │   │   ├── rasipcp.h
│   │   │   │   ├── rasipcp.rc
│   │   │   │   └── sources
│   │   │   ├── rasiphlp/
│   │   │   │   ├── helper.c
│   │   │   │   ├── helper.h
│   │   │   │   ├── helper_.h
│   │   │   │   ├── makefile
│   │   │   │   ├── rasdhcp.c
│   │   │   │   ├── rasdhcp.h
│   │   │   │   ├── rasdhcp_.h
│   │   │   │   ├── rasiphlp.h
│   │   │   │   ├── rasiphlp.rc
│   │   │   │   ├── rasiphlp_.h
│   │   │   │   ├── rassrvr.c
│   │   │   │   ├── rassrvr.h
│   │   │   │   ├── rassrvr_.h
│   │   │   │   ├── rasstat.c
│   │   │   │   ├── rasstat.h
│   │   │   │   ├── rasstat_.h
│   │   │   │   ├── rastcp.c
│   │   │   │   ├── rastcp.h
│   │   │   │   ├── rastcp_.h
│   │   │   │   ├── sources
│   │   │   │   ├── tcpreg.c
│   │   │   │   ├── tcpreg.h
│   │   │   │   ├── tcpreg_.h
│   │   │   │   ├── timer.c
│   │   │   │   ├── timer.h
│   │   │   │   └── timer_.h
│   │   │   ├── rasipxcp/
│   │   │   │   ├── browser.c
│   │   │   │   ├── configq.c
│   │   │   │   ├── configq.h
│   │   │   │   ├── ipxcp.c
│   │   │   │   ├── ipxcp.h
│   │   │   │   ├── ipxcpcom.h
│   │   │   │   ├── ipxcpdbg.c
│   │   │   │   ├── ipxcpdbg.h
│   │   │   │   ├── ipxstub.c
│   │   │   │   ├── ipxwanif.c
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── options.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── prot.h
│   │   │   │   ├── rasipxcp.rc
│   │   │   │   ├── rasmanif.c
│   │   │   │   ├── registry.c
│   │   │   │   ├── rmif.c
│   │   │   │   ├── sources
│   │   │   │   └── wannet.c
│   │   │   ├── raspap/
│   │   │   │   ├── makefile
│   │   │   │   ├── raspap.c
│   │   │   │   ├── raspap.h
│   │   │   │   ├── raspap.rc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── rasman/
│   │   │   ├── common/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── defs.h
│   │   │   │   │   ├── logtrdef.h
│   │   │   │   │   ├── reghelp.h
│   │   │   │   │   └── structs.h
│   │   │   │   ├── reghelp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── reghelp.cpp
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── dll/
│   │   │   │   ├── apis.c
│   │   │   │   ├── common.c
│   │   │   │   ├── dll.c
│   │   │   │   ├── dllinit.c
│   │   │   │   ├── dlparams.c
│   │   │   │   ├── dlparams.h
│   │   │   │   ├── globals.h
│   │   │   │   ├── makefile
│   │   │   │   ├── protos.h
│   │   │   │   ├── rasman.def
│   │   │   │   ├── rasmandl.rc
│   │   │   │   ├── rpc.c
│   │   │   │   ├── sources
│   │   │   │   └── submit.c
│   │   │   ├── mxs32/
│   │   │   │   ├── makefile
│   │   │   │   ├── mxspriv.h
│   │   │   │   ├── mxsstate.c
│   │   │   │   ├── mxsutils.c
│   │   │   │   ├── rasmxs.c
│   │   │   │   ├── rasmxs.def
│   │   │   │   ├── rasmxs.rc
│   │   │   │   └── sources
│   │   │   ├── mxswrap/
│   │   │   │   ├── makefile
│   │   │   │   ├── mxswrap.c
│   │   │   │   ├── mxswrap.h
│   │   │   │   ├── sources
│   │   │   │   └── wrapint.h
│   │   │   ├── rasman/
│   │   │   │   ├── certmgmt.c
│   │   │   │   ├── certmgmt.h
│   │   │   │   ├── certmgmt.rc
│   │   │   │   ├── common.c
│   │   │   │   ├── dllinit.c
│   │   │   │   ├── dlparams.c
│   │   │   │   ├── dlparams.h
│   │   │   │   ├── ep.c
│   │   │   │   ├── globals.h
│   │   │   │   ├── init.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── memory.c
│   │   │   │   ├── memory.h
│   │   │   │   ├── misc.c
│   │   │   │   ├── offers.c
│   │   │   │   ├── offers.h
│   │   │   │   ├── param.c
│   │   │   │   ├── protos.h
│   │   │   │   ├── rasipsec.c
│   │   │   │   ├── rasipsec.h
│   │   │   │   ├── rasmandl.rc
│   │   │   │   ├── rasmans.c
│   │   │   │   ├── rasmans.def
│   │   │   │   ├── rasrpcs.c
│   │   │   │   ├── request.c
│   │   │   │   ├── rnetcfg.cpp
│   │   │   │   ├── rnetcfg.h
│   │   │   │   ├── service.c
│   │   │   │   ├── sources
│   │   │   │   ├── thunk.c
│   │   │   │   ├── timer.c
│   │   │   │   ├── util.c
│   │   │   │   └── worker.c
│   │   │   ├── serial32/
│   │   │   │   ├── makefile
│   │   │   │   ├── rasser.def
│   │   │   │   ├── rasser.rc
│   │   │   │   ├── serial.c
│   │   │   │   ├── serialpr.h
│   │   │   │   ├── serutil.c
│   │   │   │   └── sources
│   │   │   ├── tapi32/
│   │   │   │   ├── common.h
│   │   │   │   ├── diag.c
│   │   │   │   ├── init.c
│   │   │   │   ├── makefile
│   │   │   │   ├── rastapi.c
│   │   │   │   ├── rastapi.def
│   │   │   │   ├── rastapi.h
│   │   │   │   ├── rastapi.rc
│   │   │   │   ├── rtnetcfg.c
│   │   │   │   ├── rtnetcfg.cpp
│   │   │   │   ├── rtnetcfg.h
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── rassfm/
│   │   │   ├── arapdes.c
│   │   │   ├── cleartxt.c
│   │   │   ├── cleartxt.h
│   │   │   ├── makefile
│   │   │   ├── md5port.c
│   │   │   ├── md5port.h
│   │   │   ├── rassfm.c
│   │   │   ├── rassfm.def
│   │   │   ├── rassfm.h
│   │   │   ├── rassfm.rc
│   │   │   ├── rassfmhp.h
│   │   │   ├── sources
│   │   │   ├── subauth.c
│   │   │   ├── subauth.h
│   │   │   └── usrparms.c
│   │   ├── rassld/
│   │   │   ├── dialup_client_pro_{39ca7f52-c37b-4549-8bf1-382a755a0b24}.sld
│   │   │   ├── dialup_client_{39ca7f52-c37b-4549-8bf1-382a755a0b24}.sld
│   │   │   ├── dialup_common_pro_{d191d98b-a51d-4992-ac76-27bec30fc0dd}.sld
│   │   │   ├── dialup_common_{d191d98b-a51d-4992-ac76-27bec30fc0dd}.sld
│   │   │   ├── dialup_server_pro_{2f2a07de-c156-4549-bfc5-12b117827672}.sld
│   │   │   ├── dialup_server_{2f2a07de-c156-4549-bfc5-12b117827672}.sld
│   │   │   ├── makefile
│   │   │   ├── primitive__mprapi.dll_{c4f6a7c2-b966-4b27-8441-022abd478fcd}.sld
│   │   │   └── sources
│   │   ├── scp/
│   │   │   ├── cis.scp
│   │   │   ├── makefile
│   │   │   ├── pppmenu.scp
│   │   │   ├── slip.scp
│   │   │   ├── slipmenu.scp
│   │   │   └── sources
│   │   ├── ui/
│   │   │   ├── common/
│   │   │   │   ├── debug/
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   └── makefile
│   │   │   │   ├── nouiutil/
│   │   │   │   │   ├── customdlg.h
│   │   │   │   │   ├── dtl.c
│   │   │   │   │   ├── eapcfg.c
│   │   │   │   │   ├── inetcfgp.c
│   │   │   │   │   ├── intl.c
│   │   │   │   │   ├── loaddlls.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mdm.c
│   │   │   │   │   ├── nnetcfg.cpp
│   │   │   │   │   ├── nnetcfg.h
│   │   │   │   │   ├── noui.c
│   │   │   │   │   ├── pbuser.c
│   │   │   │   │   ├── pwutil.c
│   │   │   │   │   ├── rasapi.c
│   │   │   │   │   ├── rasman.c
│   │   │   │   │   ├── rasrpc.c
│   │   │   │   │   ├── rassrv.c
│   │   │   │   │   ├── reg.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── utilsys.c
│   │   │   │   ├── pbk/
│   │   │   │   │   ├── cstmdlg.c
│   │   │   │   │   ├── file.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── notes.txt
│   │   │   │   │   ├── pbk.c
│   │   │   │   │   ├── pbkp.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── util.c
│   │   │   │   ├── phonenum/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── phonenum.c
│   │   │   │   │   └── sources
│   │   │   │   ├── rnk/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rnk.c
│   │   │   │   │   └── sources
│   │   │   │   ├── sharing/
│   │   │   │   │   ├── api.c
│   │   │   │   │   ├── cstest.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── sainfo.c
│   │   │   │   │   ├── sharing.c
│   │   │   │   │   ├── sharing.h
│   │   │   │   │   └── sources
│   │   │   │   ├── tapiutil/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── tapi.c
│   │   │   │   ├── uiutil/
│   │   │   │   │   ├── bubble.c
│   │   │   │   │   ├── bubble.h
│   │   │   │   │   ├── ipaddr.c
│   │   │   │   │   ├── lvx.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── popupdlg.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tldef.h
│   │   │   │   │   ├── treelist.c
│   │   │   │   │   ├── ui.c
│   │   │   │   │   └── wait.c
│   │   │   │   └── dirs
│   │   │   ├── extapi/
│   │   │   │   ├── src/
│   │   │   │   │   ├── api.c
│   │   │   │   │   ├── asyncm.c
│   │   │   │   │   ├── asyncm.h
│   │   │   │   │   ├── dll.c
│   │   │   │   │   ├── eapui.c
│   │   │   │   │   ├── extapi.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msgstub.c
│   │   │   │   │   ├── rasapi32.def
│   │   │   │   │   ├── rasdial.c
│   │   │   │   │   ├── rf.h
│   │   │   │   │   ├── rfedit.c
│   │   │   │   │   ├── rffile.c
│   │   │   │   │   ├── rfnav.c
│   │   │   │   │   ├── rfutil.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tstr.c
│   │   │   │   │   ├── tstr.h
│   │   │   │   │   ├── util.c
│   │   │   │   │   └── wow.c
│   │   │   │   ├── xlate/
│   │   │   │   │   ├── dummy.c
│   │   │   │   │   ├── extapi.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── inc/
│   │   │   │   ├── adapter.ico
│   │   │   │   ├── bpopup.h
│   │   │   │   ├── check.ico
│   │   │   │   ├── checkrtl.ico
│   │   │   │   ├── client.ico
│   │   │   │   ├── common.h
│   │   │   │   ├── conphone.ico
│   │   │   │   ├── conuser.ico
│   │   │   │   ├── debug.h
│   │   │   │   ├── direct.ico
│   │   │   │   ├── discheck.ico
│   │   │   │   ├── discheckrtl.ico
│   │   │   │   ├── disunchk.ico
│   │   │   │   ├── dnarr.ico
│   │   │   │   ├── dnarrdis.ico
│   │   │   │   ├── dtl.h
│   │   │   │   ├── dun1.ico
│   │   │   │   ├── eapcfg.h
│   │   │   │   ├── inetcfgp.h
│   │   │   │   ├── intl.h
│   │   │   │   ├── ipaddr.h
│   │   │   │   ├── list.h
│   │   │   │   ├── loaddlls.h
│   │   │   │   ├── lvx.rc
│   │   │   │   ├── lvx.rch
│   │   │   │   ├── mdm.h
│   │   │   │   ├── mem.h
│   │   │   │   ├── modem.ico
│   │   │   │   ├── netguid.h
│   │   │   │   ├── nouiutil.h
│   │   │   │   ├── p3oecon.ico
│   │   │   │   ├── pbk.h
│   │   │   │   ├── pbuser.h
│   │   │   │   ├── phonenum.h
│   │   │   │   ├── popupdlg.h
│   │   │   │   ├── protocol.ico
│   │   │   │   ├── pwutil.h
│   │   │   │   ├── rasip.h
│   │   │   │   ├── rasp.h
│   │   │   │   ├── rasrpclb.h
│   │   │   │   ├── rassapip.h
│   │   │   │   ├── rasscrpt.h
│   │   │   │   ├── rassrvp.h
│   │   │   │   ├── rassrvrc.h
│   │   │   │   ├── rassrvrh.h
│   │   │   │   ├── rassrvui.rc
│   │   │   │   ├── rautil.h
│   │   │   │   ├── rcids.h
│   │   │   │   ├── rmutil.h
│   │   │   │   ├── rnk.h
│   │   │   │   ├── script.rc
│   │   │   │   ├── service.ico
│   │   │   │   ├── tapiutil.h
│   │   │   │   ├── treelist.h
│   │   │   │   ├── uiutil.h
│   │   │   │   ├── uncheck.ico
│   │   │   │   ├── uparr.ico
│   │   │   │   ├── uparrdis.ico
│   │   │   │   ├── wait.rc
│   │   │   │   ├── wait.rch
│   │   │   │   └── x25.h
│   │   │   ├── nt4/
│   │   │   │   ├── common/
│   │   │   │   │   ├── debug/
│   │   │   │   │   │   ├── debug.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── nouiutil/
│   │   │   │   │   │   ├── dtl.c
│   │   │   │   │   │   ├── intl.c
│   │   │   │   │   │   ├── loaddlls.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── noui.c
│   │   │   │   │   │   ├── pbuser.c
│   │   │   │   │   │   ├── rasapi.c
│   │   │   │   │   │   ├── rasman.c
│   │   │   │   │   │   ├── rasrpc.c
│   │   │   │   │   │   ├── rassrv.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── pbk/
│   │   │   │   │   │   ├── file.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── notes.txt
│   │   │   │   │   │   ├── pbk.c
│   │   │   │   │   │   ├── pbkp.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── phonenum/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── phonenum.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── rnk/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rnk.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── tapiutil/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── tapi.c
│   │   │   │   │   ├── uiutil/
│   │   │   │   │   │   ├── bubble.c
│   │   │   │   │   │   ├── bubble.h
│   │   │   │   │   │   ├── ipaddr.c
│   │   │   │   │   │   ├── lvx.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── popupdlg.c
│   │   │   │   │   │   ├── rmmem.c
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── tldef.h
│   │   │   │   │   │   ├── ui.c
│   │   │   │   │   │   └── wait.c
│   │   │   │   │   └── dirs
│   │   │   │   ├── inc/
│   │   │   │   │   ├── adapter.ico
│   │   │   │   │   ├── bpopup.h
│   │   │   │   │   ├── check.ico
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── dtl.h
│   │   │   │   │   ├── entry.ico
│   │   │   │   │   ├── intl.h
│   │   │   │   │   ├── ipaddr.h
│   │   │   │   │   ├── list.h
│   │   │   │   │   ├── loaddlls.h
│   │   │   │   │   ├── lvx.rc
│   │   │   │   │   ├── lvx.rch
│   │   │   │   │   ├── modem.ico
│   │   │   │   │   ├── nouiutil.h
│   │   │   │   │   ├── pbk.h
│   │   │   │   │   ├── pbuser.h
│   │   │   │   │   ├── phonenum.h
│   │   │   │   │   ├── popupdlg.h
│   │   │   │   │   ├── rasip.h
│   │   │   │   │   ├── rasmon.ico
│   │   │   │   │   ├── rasp.h
│   │   │   │   │   ├── rasphone.ico
│   │   │   │   │   ├── rasrpclb.h
│   │   │   │   │   ├── rassapip.h
│   │   │   │   │   ├── rasscrpt.h
│   │   │   │   │   ├── rautil.h
│   │   │   │   │   ├── rmmem.h
│   │   │   │   │   ├── rmutil.h
│   │   │   │   │   ├── rnk.h
│   │   │   │   │   ├── rnkfile.ico
│   │   │   │   │   ├── rnkidle.ico
│   │   │   │   │   ├── rnklink.ico
│   │   │   │   │   ├── tapiutil.h
│   │   │   │   │   ├── treelist.h
│   │   │   │   │   ├── uiutil.h
│   │   │   │   │   ├── uncheck.ico
│   │   │   │   │   ├── user.ico
│   │   │   │   │   ├── wait.rc
│   │   │   │   │   ├── wait.rch
│   │   │   │   │   └── x25.h
│   │   │   │   ├── rasdlg/
│   │   │   │   │   ├── autodial.ico
│   │   │   │   │   ├── devcfg.c
│   │   │   │   │   ├── dstat.dch
│   │   │   │   │   ├── dstat.h
│   │   │   │   │   ├── edit.c
│   │   │   │   │   ├── entry.c
│   │   │   │   │   ├── entry.h
│   │   │   │   │   ├── entryps.c
│   │   │   │   │   ├── entryw.c
│   │   │   │   │   ├── ifw.c
│   │   │   │   │   ├── lights.h
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mlink.c
│   │   │   │   │   ├── rasdlg.dch
│   │   │   │   │   ├── rasdlg.dlg
│   │   │   │   │   ├── rasdlg.hch
│   │   │   │   │   ├── rasdlg.rc
│   │   │   │   │   ├── rasdlg.rch
│   │   │   │   │   ├── rasdlg4.def
│   │   │   │   │   ├── rasdlgp.h
│   │   │   │   │   ├── raswiz.bmp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── status.dch
│   │   │   │   │   ├── status.dlg
│   │   │   │   │   ├── status.h
│   │   │   │   │   ├── status.rc
│   │   │   │   │   ├── status.rch
│   │   │   │   │   ├── tcpip.c
│   │   │   │   │   └── util.c
│   │   │   │   └── dirs
│   │   │   ├── perf/
│   │   │   │   ├── dataras.c
│   │   │   │   ├── dataras.h
│   │   │   │   ├── globals.c
│   │   │   │   ├── globals.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── perfmsg.h
│   │   │   │   ├── perfras.c
│   │   │   │   ├── perfutil.c
│   │   │   │   ├── perfutil.h
│   │   │   │   ├── port.c
│   │   │   │   ├── port.h
│   │   │   │   ├── rasctrnm.h
│   │   │   │   ├── rasctrs.def
│   │   │   │   ├── rasctrs.ini
│   │   │   │   ├── rasctrs.mc
│   │   │   │   ├── sources
│   │   │   │   └── ver.rc
│   │   │   ├── rasadmin/
│   │   │   │   ├── api/
│   │   │   │   │   ├── compress.c
│   │   │   │   │   ├── dllinit.c
│   │   │   │   │   ├── lists.c
│   │   │   │   │   ├── lists.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nmapi.c
│   │   │   │   │   ├── rassapi.def
│   │   │   │   │   ├── rassapi.rc
│   │   │   │   │   ├── sdebug.c
│   │   │   │   │   ├── sdebug.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── userapi.c
│   │   │   │   │   ├── usrparms.c
│   │   │   │   │   ├── usrparms.h
│   │   │   │   │   └── util.h
│   │   │   │   └── dirs
│   │   │   ├── rasdial/
│   │   │   │   ├── src/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rasdial.c
│   │   │   │   │   ├── rasdial.h
│   │   │   │   │   └── sources
│   │   │   │   ├── xlate/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rasdial.rc
│   │   │   │   │   ├── rasdial.rch
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── rasdlg/
│   │   │   │   ├── alternat.c
│   │   │   │   ├── autodial.c
│   │   │   │   ├── devcfg.c
│   │   │   │   ├── dial.c
│   │   │   │   ├── dialer.bmp
│   │   │   │   ├── dialerhi.bmp
│   │   │   │   ├── dialerluna.bmp
│   │   │   │   ├── edit.c
│   │   │   │   ├── entry.c
│   │   │   │   ├── entry.h
│   │   │   │   ├── entryps.c
│   │   │   │   ├── entryps.h
│   │   │   │   ├── entryw.c
│   │   │   │   ├── ifw.c
│   │   │   │   ├── ipsecpolicy.c
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mlink.c
│   │   │   │   ├── nwc.c
│   │   │   │   ├── pbook.c
│   │   │   │   ├── penettab.c
│   │   │   │   ├── pref.c
│   │   │   │   ├── rasdlg.def
│   │   │   │   ├── rasdlg.manifest
│   │   │   │   ├── rasdlg.rc
│   │   │   │   ├── rasdlghc.h
│   │   │   │   ├── rasdlgp.h
│   │   │   │   ├── rasdlgrc.h
│   │   │   │   ├── raswiz.bmp
│   │   │   │   ├── security.c
│   │   │   │   ├── sources
│   │   │   │   ├── status.c
│   │   │   │   ├── terminal.c
│   │   │   │   ├── uiinfo.cpp
│   │   │   │   ├── uiinfo.h
│   │   │   │   ├── util.c
│   │   │   │   ├── wiz256.bmp
│   │   │   │   ├── wizhdr.bmp
│   │   │   │   └── wizintro.bmp
│   │   │   ├── rasphone/
│   │   │   │   ├── makefile
│   │   │   │   ├── netcfg.cpp
│   │   │   │   ├── rasphone.c
│   │   │   │   ├── rasphone.dch
│   │   │   │   ├── rasphone.dlg
│   │   │   │   ├── rasphone.exe.manifest
│   │   │   │   ├── rasphone.rc
│   │   │   │   ├── rasphone.rch
│   │   │   │   ├── rasphone.res
│   │   │   │   └── sources
│   │   │   ├── rasscrpt/
│   │   │   │   ├── ast.c
│   │   │   │   ├── ast.h
│   │   │   │   ├── codegen.c
│   │   │   │   ├── common.c
│   │   │   │   ├── eval.c
│   │   │   │   ├── ipaddr.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mem.c
│   │   │   │   ├── nthdr1.h
│   │   │   │   ├── nthdr2.h
│   │   │   │   ├── parser.c
│   │   │   │   ├── profile.c
│   │   │   │   ├── proj.h
│   │   │   │   ├── rasscrpt.def
│   │   │   │   ├── rnap.h
│   │   │   │   ├── rnaspi.h
│   │   │   │   ├── scanner.c
│   │   │   │   ├── scanner.h
│   │   │   │   ├── script.c
│   │   │   │   ├── scriptp.h
│   │   │   │   ├── scrpthlp.h
│   │   │   │   ├── sources
│   │   │   │   ├── symtab.c
│   │   │   │   ├── symtab.h
│   │   │   │   ├── terminal.c
│   │   │   │   ├── typechk.c
│   │   │   │   └── util.c
│   │   │   ├── rassrvui/
│   │   │   │   ├── test/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sync.bat
│   │   │   │   │   └── temp.c
│   │   │   │   ├── arch.txt
│   │   │   │   ├── devicedb.c
│   │   │   │   ├── devicedb.h
│   │   │   │   ├── dialup.rtf
│   │   │   │   ├── error.c
│   │   │   │   ├── error.h
│   │   │   │   ├── gentab.c
│   │   │   │   ├── gentab.h
│   │   │   │   ├── hnportmapping.c
│   │   │   │   ├── hnportmapping.h
│   │   │   │   ├── ipxui.c
│   │   │   │   ├── ipxui.h
│   │   │   │   ├── makefile
│   │   │   │   ├── miscdb.c
│   │   │   │   ├── miscdb.h
│   │   │   │   ├── multilink.c
│   │   │   │   ├── multilink.h
│   │   │   │   ├── netcfgdb.c
│   │   │   │   ├── netcfgdb.h
│   │   │   │   ├── nettab.c
│   │   │   │   ├── nettab.h
│   │   │   │   ├── protedit.h
│   │   │   │   ├── rassrv.c
│   │   │   │   ├── rassrv.h
│   │   │   │   ├── rassrvui.c
│   │   │   │   ├── rassrvui.def
│   │   │   │   ├── service.c
│   │   │   │   ├── service.h
│   │   │   │   ├── sources
│   │   │   │   ├── tcpipui.c
│   │   │   │   ├── tcpipui.h
│   │   │   │   ├── userdb.c
│   │   │   │   ├── userdb.h
│   │   │   │   ├── usertab.c
│   │   │   │   ├── usertab.h
│   │   │   │   ├── utils.c
│   │   │   │   ├── utils.h
│   │   │   │   ├── wizard.c
│   │   │   │   └── wizard.h
│   │   │   └── dirs
│   │   └── dirs
│   ├── routemon/
│   │   ├── commsgs.mc
│   │   ├── comstrs.h
│   │   ├── comstrs.rc
│   │   ├── guidmap.c
│   │   ├── if.c
│   │   ├── loadsave.c
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── register.c
│   │   ├── routemon.c
│   │   ├── routemon.rc
│   │   ├── sources
│   │   ├── user.c
│   │   ├── utils.c
│   │   └── utils.h
│   ├── rtm/
│   │   ├── cldlg.dlg
│   │   ├── cldlg.h
│   │   ├── enumdlg.dlg
│   │   ├── enumdlg.h
│   │   ├── makefile
│   │   ├── pchrtm.h
│   │   ├── rtdlg.dlg
│   │   ├── rtdlg.h
│   │   ├── rtm.c
│   │   ├── rtm.mak
│   │   ├── rtm.rc
│   │   ├── rtmdb.c
│   │   ├── rtmdbg.h
│   │   ├── rtmdlg.c
│   │   ├── rtmdlg.h
│   │   ├── rtmp.h
│   │   ├── rtmtest.c
│   │   ├── rtmv1rtm.h
│   │   └── sources
│   ├── rtmv2/
│   │   ├── apitest.c
│   │   ├── apitest.h
│   │   ├── avltrie.c
│   │   ├── avltrie.h
│   │   ├── comments
│   │   ├── lkuptst.c
│   │   ├── lkuptst.h
│   │   ├── lookup.c
│   │   ├── lookup.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── pattrie.c
│   │   ├── pattrie.h
│   │   ├── pchrtm.h
│   │   ├── rtm.def
│   │   ├── rtm.rc
│   │   ├── rtm1to2.c
│   │   ├── rtm1to2.h
│   │   ├── rtmchng.c
│   │   ├── rtmchng.h
│   │   ├── rtmcnfg.c
│   │   ├── rtmconst.c
│   │   ├── rtmconst.h
│   │   ├── rtmdbg.h
│   │   ├── rtmenum.c
│   │   ├── rtmenum.h
│   │   ├── rtmglob.h
│   │   ├── rtmhndl.c
│   │   ├── rtminfo.c
│   │   ├── rtminfo.h
│   │   ├── rtmlist.c
│   │   ├── rtmlist.h
│   │   ├── rtmlog.h
│   │   ├── rtmmain.c
│   │   ├── rtmmain.h
│   │   ├── rtmmetd.c
│   │   ├── rtmmgmt.c
│   │   ├── rtmnhop.c
│   │   ├── rtmobj1.c
│   │   ├── rtmobj2.c
│   │   ├── rtmquer.c
│   │   ├── rtmregn.c
│   │   ├── rtmregn.h
│   │   ├── rtmrout.c
│   │   ├── rtmrout.h
│   │   ├── rtmtest.cxx
│   │   ├── rtmtest.h
│   │   ├── rtmtest.rc
│   │   ├── rtmtimer.c
│   │   ├── rtmtimer.h
│   │   ├── rtmv2.reg
│   │   ├── run.bat
│   │   ├── sources
│   │   ├── test.out
│   │   └── todo.lst
│   ├── upgrade/
│   │   ├── steelhead2nt5/
│   │   │   ├── dhcp.c
│   │   │   ├── makefile
│   │   │   ├── radius.c
│   │   │   ├── rip.c
│   │   │   ├── rtrupg.def
│   │   │   ├── rtrupg.rc
│   │   │   ├── sap.c
│   │   │   ├── sources
│   │   │   ├── steelhead.c
│   │   │   ├── upgrade.c
│   │   │   ├── upgrade.h
│   │   │   ├── utils.c
│   │   │   └── utils.h
│   │   ├── tools/
│   │   │   ├── b3rasace/
│   │   │   │   ├── adsi.cpp
│   │   │   │   ├── dsrights.h
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   └── dirs
│   └── dirs
├── sfm/
│   ├── afp/
│   │   ├── componentdef/
│   │   │   ├── file_server_for_macintosh_description.htm
│   │   │   ├── file_server_for_macintosh_management_api_{56cf9d4f-c47c-4b62-b827-73e00f1c90a0}.sld
│   │   │   ├── file_server_for_macintosh_{2a43771a-b429-416e-9cbc-18a7a442fb0a}.sld
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── admin.h
│   │   │   ├── events.h
│   │   │   ├── srvmsg.h
│   │   │   └── uimsgs.h
│   │   ├── messages/
│   │   │   ├── afpmsg.def
│   │   │   ├── dummy.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── messages.rc
│   │   │   ├── sfmmsg.def
│   │   │   └── sources
│   │   ├── server/
│   │   │   ├── access.c
│   │   │   ├── access.h
│   │   │   ├── admin.c
│   │   │   ├── afp.h
│   │   │   ├── afp.rc
│   │   │   ├── afpadmin.h
│   │   │   ├── afpapi.c
│   │   │   ├── afpconst.h
│   │   │   ├── afpinfo.c
│   │   │   ├── afpinfo.h
│   │   │   ├── afpmem.h
│   │   │   ├── atalkio.c
│   │   │   ├── atalkio.h
│   │   │   ├── cachemdl.c
│   │   │   ├── cairosfm.doc
│   │   │   ├── chgntfy.c
│   │   │   ├── client.c
│   │   │   ├── client.h
│   │   │   ├── desktop.c
│   │   │   ├── desktop.h
│   │   │   ├── dsi.c
│   │   │   ├── errorlog.c
│   │   │   ├── errorlog.h
│   │   │   ├── fdparm.c
│   │   │   ├── fdparm.h
│   │   │   ├── fileio.c
│   │   │   ├── fileio.h
│   │   │   ├── filenums.h
│   │   │   ├── forkio.c
│   │   │   ├── forkio.h
│   │   │   ├── forks.c
│   │   │   ├── forks.h
│   │   │   ├── fsd.c
│   │   │   ├── fsd_dtp.c
│   │   │   ├── fsd_srv.c
│   │   │   ├── fsd_vol.c
│   │   │   ├── fsddata.c
│   │   │   ├── fsp_dir.c
│   │   │   ├── fsp_dtp.c
│   │   │   ├── fsp_fd.c
│   │   │   ├── fsp_file.c
│   │   │   ├── fsp_fork.c
│   │   │   ├── fsp_srv.c
│   │   │   ├── fsp_vol.c
│   │   │   ├── fwddecl.h
│   │   │   ├── gendisp.h
│   │   │   ├── idindex.c
│   │   │   ├── idindex.h
│   │   │   ├── intrlckd.c
│   │   │   ├── intrlckd.h
│   │   │   ├── iopool.h
│   │   │   ├── lists.h
│   │   │   ├── macansi.c
│   │   │   ├── macansi.h
│   │   │   ├── makefile
│   │   │   ├── memory.c
│   │   │   ├── nwtrash.c
│   │   │   ├── nwtrash.h
│   │   │   ├── pathmap.c
│   │   │   ├── pathmap.h
│   │   │   ├── scavengr.c
│   │   │   ├── scavengr.h
│   │   │   ├── sda.c
│   │   │   ├── sda.h
│   │   │   ├── secutil.c
│   │   │   ├── secutil.h
│   │   │   ├── server.c
│   │   │   ├── server.h
│   │   │   ├── sfmsrv.prf
│   │   │   ├── sources
│   │   │   ├── swmr.c
│   │   │   ├── swmr.h
│   │   │   ├── tcp.h
│   │   │   ├── tcptdi.c
│   │   │   ├── tcputil.c
│   │   │   ├── time.c
│   │   │   ├── time.h
│   │   │   ├── volume.c
│   │   │   └── volume.h
│   │   ├── service/
│   │   │   ├── client/
│   │   │   │   ├── afpsvc_c_stub.c
│   │   │   │   ├── apistub.c
│   │   │   │   ├── client.h
│   │   │   │   ├── makefile
│   │   │   │   ├── rpcbind.c
│   │   │   │   ├── rpcutil.c
│   │   │   │   ├── sfmapi.def
│   │   │   │   ├── sfmapi.rc
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── afpcomn.h
│   │   │   │   ├── afpsvc.acf
│   │   │   │   ├── afpsvc.idl
│   │   │   │   ├── import.h
│   │   │   │   ├── import.idl
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── afpsvc_s_stub.c
│   │   │   │   ├── afpsvcp.h
│   │   │   │   ├── buffer.c
│   │   │   │   ├── conn.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── dir.c
│   │   │   │   ├── errorlog.c
│   │   │   │   ├── etcmap.c
│   │   │   │   ├── file.c
│   │   │   │   ├── finder.c
│   │   │   │   ├── init.c
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── ioctl.h
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── message.c
│   │   │   │   ├── registry.c
│   │   │   │   ├── security.c
│   │   │   │   ├── server.c
│   │   │   │   ├── session.c
│   │   │   │   ├── sfmsvc.rc
│   │   │   │   ├── sources
│   │   │   │   ├── srvrhlpr.c
│   │   │   │   ├── stats.c
│   │   │   │   ├── util.c
│   │   │   │   ├── validate.c
│   │   │   │   └── volume.c
│   │   │   └── dirs
│   │   ├── sfmctrs/
│   │   │   ├── datasfm.c
│   │   │   ├── datasfm.h
│   │   │   ├── makefile
│   │   │   ├── perfmsg.h
│   │   │   ├── perfsfm.c
│   │   │   ├── perfutil.c
│   │   │   ├── perfutil.h
│   │   │   ├── sfmctrnm.h
│   │   │   ├── sfmctrs.bat
│   │   │   ├── sfmctrs.def
│   │   │   ├── sfmctrs.ini
│   │   │   ├── sfmctrs.mc
│   │   │   ├── sfmctrs.reg
│   │   │   ├── sources
│   │   │   └── ver.rc
│   │   ├── ui/
│   │   │   ├── afpmgr/
│   │   │   │   ├── afphelp.h
│   │   │   │   ├── afpmgr.cxx
│   │   │   │   ├── afpmgr.def
│   │   │   │   ├── afpmgr.h
│   │   │   │   ├── afpmgr.prf
│   │   │   │   ├── assoc.cxx
│   │   │   │   ├── assoc.hxx
│   │   │   │   ├── cpl.cxx
│   │   │   │   ├── curusers.cxx
│   │   │   │   ├── curusers.hxx
│   │   │   │   ├── fmx.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── newvol.cxx
│   │   │   │   ├── newvol.hxx
│   │   │   │   ├── openfile.cxx
│   │   │   │   ├── openfile.hxx
│   │   │   │   ├── perms.cxx
│   │   │   │   ├── perms.hxx
│   │   │   │   ├── senddlg.cxx
│   │   │   │   ├── senddlg.hxx
│   │   │   │   ├── server.cxx
│   │   │   │   ├── server.hxx
│   │   │   │   ├── sessions.cxx
│   │   │   │   ├── sessions.hxx
│   │   │   │   ├── sfmmgr.def
│   │   │   │   ├── sfmmgr.prf
│   │   │   │   ├── smx.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── srvname.cxx
│   │   │   │   ├── srvname.hxx
│   │   │   │   ├── srvprop.cxx
│   │   │   │   ├── srvprop.hxx
│   │   │   │   ├── startafp.cxx
│   │   │   │   ├── startafp.hxx
│   │   │   │   ├── util.cxx
│   │   │   │   ├── util.hxx
│   │   │   │   ├── voldel.cxx
│   │   │   │   ├── voldel.hxx
│   │   │   │   ├── voledit.cxx
│   │   │   │   ├── voledit.hxx
│   │   │   │   ├── volmgt.cxx
│   │   │   │   ├── volmgt.hxx
│   │   │   │   ├── volprop.cxx
│   │   │   │   ├── volprop.hxx
│   │   │   │   ├── volumes.cxx
│   │   │   │   ├── volumes.hxx
│   │   │   │   ├── vvolbase.cxx
│   │   │   │   └── vvolbase.hxx
│   │   │   ├── cmdline/
│   │   │   │   ├── cmd.c
│   │   │   │   ├── cmd.h
│   │   │   │   ├── cmd.rc
│   │   │   │   ├── cmdline.mc
│   │   │   │   ├── makefile
│   │   │   │   ├── parse.c
│   │   │   │   └── sources
│   │   │   ├── xlate/
│   │   │   │   ├── afpmgr.dlg
│   │   │   │   ├── afpmgr.rc
│   │   │   │   ├── afpmgr.str
│   │   │   │   ├── bvolume.bmp
│   │   │   │   ├── datafork.bmp
│   │   │   │   ├── files.bmp
│   │   │   │   ├── grimace.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── msg2help.tbl
│   │   │   │   ├── openres.bmp
│   │   │   │   ├── resfork.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── srv.bmp
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── user.bmp
│   │   │   │   ├── users.bmp
│   │   │   │   └── volume.bmp
│   │   │   └── dirs
│   │   ├── dirs
│   │   └── icons.txt
│   ├── atalk/
│   │   ├── componentdef/
│   │   │   ├── appletalk_protocol_description.htm
│   │   │   ├── appletalk_protocol_{cd2589ac-0dc7-43e7-b996-3d76e9af36e6}.sld
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── messages/
│   │   │   ├── atkmsg.mc
│   │   │   ├── dummy.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── messages.rc
│   │   │   ├── sfmatmsg.def
│   │   │   └── sources
│   │   ├── perfctrs/
│   │   │   ├── atkctrnm.h
│   │   │   ├── atkctrs.def
│   │   │   ├── atkctrs.ini
│   │   │   ├── atkctrs.mc
│   │   │   ├── atkctrs.reg
│   │   │   ├── dataatk.c
│   │   │   ├── dataatk.h
│   │   │   ├── makefile
│   │   │   ├── perfatk.c
│   │   │   ├── perfmsg.h
│   │   │   ├── perfutil.c
│   │   │   ├── perfutil.h
│   │   │   ├── sources
│   │   │   └── ver.rc
│   │   ├── sys/
│   │   │   ├── aarp.c
│   │   │   ├── aarp.h
│   │   │   ├── adsp.c
│   │   │   ├── adsp.h
│   │   │   ├── aep.c
│   │   │   ├── aep.h
│   │   │   ├── arap.c
│   │   │   ├── arap.h
│   │   │   ├── arapatk.c
│   │   │   ├── arapdbg.c
│   │   │   ├── arapndis.c
│   │   │   ├── araputil.c
│   │   │   ├── asp.c
│   │   │   ├── asp.h
│   │   │   ├── aspc.c
│   │   │   ├── aspc.h
│   │   │   ├── atalk.h
│   │   │   ├── atalk.rc
│   │   │   ├── atkact.c
│   │   │   ├── atkdrvr.c
│   │   │   ├── atkdrvr.h
│   │   │   ├── atkerror.c
│   │   │   ├── atkerror.h
│   │   │   ├── atkind.c
│   │   │   ├── atkind.h
│   │   │   ├── atkinit.c
│   │   │   ├── atkinit.h
│   │   │   ├── atkmem.c
│   │   │   ├── atkmem.h
│   │   │   ├── atkndis.c
│   │   │   ├── atkndis.h
│   │   │   ├── atkpnp.c
│   │   │   ├── atkquery.h
│   │   │   ├── atkstat.h
│   │   │   ├── atktdi.c
│   │   │   ├── atktdi.h
│   │   │   ├── atktimer.c
│   │   │   ├── atktimer.h
│   │   │   ├── atktypes.h
│   │   │   ├── atkutils.c
│   │   │   ├── atkutils.h
│   │   │   ├── atp.c
│   │   │   ├── atp.h
│   │   │   ├── blkpool.h
│   │   │   ├── data.c
│   │   │   ├── ddp.c
│   │   │   ├── ddp.h
│   │   │   ├── fwddecl.h
│   │   │   ├── lists.h
│   │   │   ├── makefile
│   │   │   ├── nbp.c
│   │   │   ├── nbp.h
│   │   │   ├── node.c
│   │   │   ├── node.h
│   │   │   ├── pap.c
│   │   │   ├── pap.h
│   │   │   ├── ports.c
│   │   │   ├── ports.h
│   │   │   ├── ppp.c
│   │   │   ├── rasproto.h
│   │   │   ├── router.c
│   │   │   ├── router.h
│   │   │   ├── rtmp.c
│   │   │   ├── rtmp.h
│   │   │   ├── sfmatalk.prf
│   │   │   ├── sources
│   │   │   ├── v42bis.c
│   │   │   ├── v42bis.h
│   │   │   ├── zip.c
│   │   │   └── zip.h
│   │   ├── winsock/
│   │   │   ├── makefile
│   │   │   ├── nspatalk.c
│   │   │   ├── nspatalk.h
│   │   │   ├── sfmwshat.def
│   │   │   ├── sources
│   │   │   ├── wshatalk.c
│   │   │   ├── wshatalk.h
│   │   │   ├── wshatalk.rc
│   │   │   └── wshdata.h
│   │   └── dirs
│   ├── inc/
│   │   └── atalktdi.h
│   ├── setup/
│   │   ├── infs/
│   │   │   ├── oemsetup.inf
│   │   │   ├── sfmicons.inf
│   │   │   └── sfmmap.inf
│   │   ├── resource/
│   │   │   ├── makefile
│   │   │   ├── sfmres.c
│   │   │   ├── sfmres.def
│   │   │   ├── sfmres.dlg
│   │   │   ├── sfmres.h
│   │   │   ├── sfmres.rc
│   │   │   └── sources
│   │   ├── sfmreg/
│   │   │   ├── makefile
│   │   │   ├── sfmreg.c
│   │   │   ├── sfmreg.rc
│   │   │   └── sources
│   │   ├── util/
│   │   │   ├── access.c
│   │   │   ├── makefile
│   │   │   ├── sfmutil.c
│   │   │   ├── sfmutil.def
│   │   │   ├── sfmutil.h
│   │   │   ├── sfmutil.rc
│   │   │   └── sources
│   │   └── dirs
│   ├── uam/
│   │   ├── uam5src/
│   │   │   ├── rsalibs/
│   │   │   │   ├── ntrsa m68 debug.lib
│   │   │   │   ├── ntrsa m68 final.lib
│   │   │   │   ├── ntrsa ppc debug.lib
│   │   │   │   └── ntrsa ppc final.lib
│   │   │   ├── uamrsrc/
│   │   │   │   ├── uam_pc.r
│   │   │   │   ├── uamfat.r
│   │   │   │   ├── uamstandard.r
│   │   │   │   └── uamtypes.r
│   │   │   ├── uamsrc/
│   │   │   │   ├── crypto.h
│   │   │   │   ├── descrypt.h
│   │   │   │   ├── encrypt.c
│   │   │   │   ├── encrypt.h
│   │   │   │   ├── ntlmsspi.h
│   │   │   │   ├── rc4.h
│   │   │   │   ├── uam_debugheaders.h
│   │   │   │   ├── uam_headers.h
│   │   │   │   ├── uamdebug.c
│   │   │   │   ├── uamdebug.h
│   │   │   │   ├── uamdialogs.c
│   │   │   │   ├── uamdialogs.h
│   │   │   │   ├── uamdlogtext.c
│   │   │   │   ├── uamdlogtext.h
│   │   │   │   ├── uamdlogutils.c
│   │   │   │   ├── uamdlogutils.h
│   │   │   │   ├── uamdsnetwork.c
│   │   │   │   ├── uamdsnetwork.h
│   │   │   │   ├── uamkeychain.c
│   │   │   │   ├── uamkeychain.h
│   │   │   │   ├── uamlistbox.c
│   │   │   │   ├── uamlistbox.h
│   │   │   │   ├── uammain.c
│   │   │   │   ├── uammain.h
│   │   │   │   ├── uamnetwork.c
│   │   │   │   ├── uamnetwork.h
│   │   │   │   ├── uamutils.c
│   │   │   │   ├── uamutils.h
│   │   │   │   ├── usrpwst3.c
│   │   │   │   └── usrpwst3.h
│   │   │   └── msuam.mcp
│   │   ├── dummy.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── sfmicon.vol
│   │   ├── sfmuam.ifo
│   │   ├── sfmuam.rsc
│   │   ├── sfmuam.txt
│   │   ├── sfmuam5.ifo
│   │   ├── sfmuam5.rsc
│   │   ├── sources
│   │   ├── uaminst.ifo
│   │   └── uaminst.rsc
│   └── dirs
├── snmp/
│   ├── common/
│   │   ├── dll/
│   │   │   ├── any.c
│   │   │   ├── dbg.c
│   │   │   ├── ipx.c
│   │   │   ├── makefile
│   │   │   ├── mem.c
│   │   │   ├── ntfuncs.h
│   │   │   ├── octets.c
│   │   │   ├── oid.c
│   │   │   ├── print.c
│   │   │   ├── snmpapi.c
│   │   │   ├── snmpapi.def
│   │   │   ├── snmpapi.rc
│   │   │   ├── snmptfx.c
│   │   │   ├── sources
│   │   │   ├── string.c
│   │   │   ├── sysoid.c
│   │   │   ├── uniconv.c
│   │   │   ├── uptime.c
│   │   │   ├── vb.c
│   │   │   └── vbl.c
│   │   ├── lib/
│   │   │   ├── dummy.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   ├── compiler/
│   │   ├── mibccv2/
│   │   │   ├── configs.cpp
│   │   │   ├── configs.hpp
│   │   │   ├── debug.cpp
│   │   │   ├── debug.hpp
│   │   │   ├── makefile
│   │   │   ├── mibcc.cpp
│   │   │   ├── mibcc.rc
│   │   │   ├── oid.cpp
│   │   │   ├── oid.hpp
│   │   │   ├── oidtof.cpp
│   │   │   ├── oidtof.hpp
│   │   │   ├── otscan.cpp
│   │   │   ├── otscan.hpp
│   │   │   └── sources
│   │   └── dirs
│   ├── docs/
│   │   └── snmp.doc
│   ├── manager/
│   │   ├── mgmtapi/
│   │   │   ├── dll/
│   │   │   │   ├── makefile
│   │   │   │   ├── mgmtapi.c
│   │   │   │   ├── mgmtapi.def
│   │   │   │   ├── mgmtapi.rc
│   │   │   │   ├── mibcc.h
│   │   │   │   ├── mibtree.h
│   │   │   │   ├── oidconv.c
│   │   │   │   ├── oidconv.h
│   │   │   │   └── sources
│   │   │   ├── samples/
│   │   │   │   ├── snmputil/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.sdk
│   │   │   │   │   ├── snmputil.c
│   │   │   │   │   ├── snmputil.rc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── winsnmp/
│   │   │   ├── dll/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── winsnmp.def
│   │   │   │   ├── winsnmp.inc
│   │   │   │   ├── wsnmp32.rc
│   │   │   │   ├── wsnmp_bn.c
│   │   │   │   ├── wsnmp_cf.c
│   │   │   │   ├── wsnmp_db.c
│   │   │   │   ├── wsnmp_ec.c
│   │   │   │   ├── wsnmp_ma.c
│   │   │   │   ├── wsnmp_no.c
│   │   │   │   ├── wsnmp_pd.c
│   │   │   │   ├── wsnmp_sp.c
│   │   │   │   ├── wsnmp_ut.c
│   │   │   │   └── wsnmp_vb.c
│   │   │   ├── docs/
│   │   │   │   ├── readme.txt
│   │   │   │   ├── winsnmp.doc
│   │   │   │   └── winsnmp2.txt
│   │   │   ├── exe/
│   │   │   │   ├── makefile
│   │   │   │   ├── snmptrap.c
│   │   │   │   ├── snmptrap.rc
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── pragmas.h
│   │   │   │   ├── winsnmpn.h
│   │   │   │   └── wsnmpext.h
│   │   │   └── dirs
│   │   └── dirs
│   ├── mibs/
│   │   ├── accserv.mib
│   │   ├── acs.mib
│   │   ├── authserv.mib
│   │   ├── dhcp.mib
│   │   ├── dummy.c
│   │   ├── ftp.mib
│   │   ├── gateway.mib
│   │   ├── gopherd.mib
│   │   ├── hostmib.mib
│   │   ├── http.mib
│   │   ├── igmpv2.mib
│   │   ├── inetsrv.mib
│   │   ├── ipforwd.mib
│   │   ├── lmalrt2.mib
│   │   ├── lmmib2.mib
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mcastmib.mib
│   │   ├── mib_ii.mib
│   │   ├── mipx.mib
│   │   ├── mripsap.mib
│   │   ├── msft.mib
│   │   ├── msipbtp.mib
│   │   ├── msiprip2.mib
│   │   ├── nipx.mib
│   │   ├── printmib.mib
│   │   ├── progref.rtf
│   │   ├── smi.mib
│   │   ├── sources
│   │   ├── toaster.mib
│   │   ├── wfospf.mib
│   │   └── wins.mib
│   ├── newagent/
│   │   ├── exe/
│   │   │   ├── args.c
│   │   │   ├── contexts.c
│   │   │   ├── globals.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mem.c
│   │   │   ├── network.c
│   │   │   ├── query.c
│   │   │   ├── regions.c
│   │   │   ├── registry.c
│   │   │   ├── regthrd.c
│   │   │   ├── service.c
│   │   │   ├── snmp.rc
│   │   │   ├── snmpevts.c
│   │   │   ├── snmpevts.mc
│   │   │   ├── snmpmgmt.c
│   │   │   ├── snmpmgrs.c
│   │   │   ├── snmppdus.c
│   │   │   ├── snmpthrd.c
│   │   │   ├── sources
│   │   │   ├── startup.c
│   │   │   ├── subagnts.c
│   │   │   ├── trapmgrs.c
│   │   │   ├── trapthrd.c
│   │   │   └── varbinds.c
│   │   ├── inc/
│   │   │   ├── args.h
│   │   │   ├── contexts.h
│   │   │   ├── globals.h
│   │   │   ├── mem.h
│   │   │   ├── network.h
│   │   │   ├── query.h
│   │   │   ├── regions.h
│   │   │   ├── registry.h
│   │   │   ├── regthrd.h
│   │   │   ├── service.h
│   │   │   ├── snmpmgmt.h
│   │   │   ├── snmpmgrs.h
│   │   │   ├── snmppdus.h
│   │   │   ├── snmpthrd.h
│   │   │   ├── startup.h
│   │   │   ├── subagnts.h
│   │   │   ├── trapmgrs.h
│   │   │   ├── trapthrd.h
│   │   │   └── varbinds.h
│   │   └── dirs
│   ├── sld/
│   │   ├── _snmp_component_description.htm
│   │   ├── _snmp_event_to_trap_translator_component_description.htm
│   │   ├── _snmp_mibs_component_description.htm
│   │   ├── makefile
│   │   ├── snmp_{5bddbb8a-e679-4019-b347-ad4af3029009}.sld
│   │   ├── snmpeventtranslator_{2260b9de-7348-455b-ad6d-5a11e79cbe0b}.sld
│   │   ├── snmpmibs_{0f22b395-94c0-44f4-9cfe-ae4275b4dafc}.sld
│   │   └── sources
│   ├── subagent/
│   │   ├── hostmib/
│   │   │   ├── genmsg.h
│   │   │   ├── genmsg.mc
│   │   │   ├── genmsg.rc
│   │   │   ├── genmsg.res
│   │   │   ├── gennt.c
│   │   │   ├── gennt.h
│   │   │   ├── heswinen.c
│   │   │   ├── hmcache.c
│   │   │   ├── hmcache.h
│   │   │   ├── hostmib.c
│   │   │   ├── hostmib.def
│   │   │   ├── hostmib.mib
│   │   │   ├── hostmib.rc
│   │   │   ├── hostmsmi.c
│   │   │   ├── hostmsmi.h
│   │   │   ├── hrdevent.c
│   │   │   ├── hrdevent.h
│   │   │   ├── hrdiskst.c
│   │   │   ├── hrfsentr.c
│   │   │   ├── hrnetwor.c
│   │   │   ├── hrpartit.c
│   │   │   ├── hrprinte.c
│   │   │   ├── hrproces.c
│   │   │   ├── hrstoent.c
│   │   │   ├── hrstorag.c
│   │   │   ├── hrswinst.c
│   │   │   ├── hrswpren.c
│   │   │   ├── hrswrun.c
│   │   │   ├── hrswrune.c
│   │   │   ├── hrsystem.c
│   │   │   ├── makefile
│   │   │   ├── mib.c
│   │   │   ├── mib.h
│   │   │   ├── mib_xtrn.h
│   │   │   ├── smint.c
│   │   │   ├── smint.h
│   │   │   ├── sources
│   │   │   ├── user.c
│   │   │   └── user.h
│   │   ├── lmmib2/
│   │   │   ├── dlog_lm.c
│   │   │   ├── dlog_tbl.c
│   │   │   ├── dlog_tbl.h
│   │   │   ├── hash.c
│   │   │   ├── hash.h
│   │   │   ├── lmcache.c
│   │   │   ├── lmcache.h
│   │   │   ├── lmmib2.def
│   │   │   ├── lmmib2.rc
│   │   │   ├── makefile
│   │   │   ├── mib.c
│   │   │   ├── mib.h
│   │   │   ├── mibfuncs.c
│   │   │   ├── mibfuncs.h
│   │   │   ├── odom_lm.c
│   │   │   ├── odom_tbl.c
│   │   │   ├── odom_tbl.h
│   │   │   ├── prnt_lm.c
│   │   │   ├── prnt_tbl.c
│   │   │   ├── prnt_tbl.h
│   │   │   ├── resolve.c
│   │   │   ├── resolve.h
│   │   │   ├── sess_lm.c
│   │   │   ├── sess_tbl.c
│   │   │   ├── sess_tbl.h
│   │   │   ├── shar_lm.c
│   │   │   ├── shar_tbl.c
│   │   │   ├── shar_tbl.h
│   │   │   ├── snmptst4.c
│   │   │   ├── sources
│   │   │   ├── srvc_lm.c
│   │   │   ├── srvc_tbl.c
│   │   │   ├── srvc_tbl.h
│   │   │   ├── srvr_lm.c
│   │   │   ├── srvr_tbl.c
│   │   │   ├── srvr_tbl.h
│   │   │   ├── test.c
│   │   │   ├── testdll.c
│   │   │   ├── user_lm.c
│   │   │   ├── user_tbl.c
│   │   │   ├── user_tbl.h
│   │   │   ├── uses_lm.c
│   │   │   ├── uses_tbl.c
│   │   │   └── uses_tbl.h
│   │   ├── snmpevnt/
│   │   │   ├── evntagnt/
│   │   │   │   ├── eaload.cpp
│   │   │   │   ├── eaload.h
│   │   │   │   ├── evntagnt.def
│   │   │   │   ├── evntagnt.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── snmpeldl.cpp
│   │   │   │   ├── snmpeldl.h
│   │   │   │   ├── snmpelea.h
│   │   │   │   ├── snmpelep.h
│   │   │   │   ├── snmpelmg.mc
│   │   │   │   ├── snmpelpt.cpp
│   │   │   │   ├── snmpelpt.h
│   │   │   │   ├── snmptrlg.cpp
│   │   │   │   ├── snmptrlg.h
│   │   │   │   └── sources
│   │   │   ├── evntcmd/
│   │   │   │   ├── errors.cpp
│   │   │   │   ├── errors.h
│   │   │   │   ├── eventcmd.cpp
│   │   │   │   ├── eventcmd.h
│   │   │   │   ├── eventcmd.rc
│   │   │   │   ├── events.cnf
│   │   │   │   ├── makefile
│   │   │   │   ├── operation.cpp
│   │   │   │   ├── operation.h
│   │   │   │   ├── parser.cpp
│   │   │   │   ├── parser.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── registry.h
│   │   │   │   ├── snmpctrl.cpp
│   │   │   │   ├── snmpctrl.h
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   ├── evntwin/
│   │   │   │   ├── res/
│   │   │   │   │   ├── 3dcheck.bmp
│   │   │   │   │   ├── cursor1.cur
│   │   │   │   │   ├── eventrap.ico
│   │   │   │   │   ├── eventrap.rc2
│   │   │   │   │   ├── foldercl.bmp
│   │   │   │   │   └── folderop.bmp
│   │   │   │   ├── busy.cpp
│   │   │   │   ├── busy.h
│   │   │   │   ├── dlgsavep.cpp
│   │   │   │   ├── dlgsavep.h
│   │   │   │   ├── eventrap.cpp
│   │   │   │   ├── eventrap.h
│   │   │   │   ├── eventrap.rc
│   │   │   │   ├── evntfind.cpp
│   │   │   │   ├── evntfind.h
│   │   │   │   ├── evntprop.cpp
│   │   │   │   ├── evntprop.h
│   │   │   │   ├── ewhelparr.h
│   │   │   │   ├── export.cpp
│   │   │   │   ├── export.h
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── layout.cpp
│   │   │   │   ├── layout.h
│   │   │   │   ├── lcevents.cpp
│   │   │   │   ├── lcevents.h
│   │   │   │   ├── lcsource.cpp
│   │   │   │   ├── lcsource.h
│   │   │   │   ├── makefile
│   │   │   │   ├── portable.h
│   │   │   │   ├── regkey.cpp
│   │   │   │   ├── regkey.h
│   │   │   │   ├── remote.cpp
│   │   │   │   ├── remote.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── settings.cpp
│   │   │   │   ├── settings.h
│   │   │   │   ├── source.cpp
│   │   │   │   ├── source.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── tcsource.cpp
│   │   │   │   ├── tcsource.h
│   │   │   │   ├── trapdlg.cpp
│   │   │   │   ├── trapdlg.h
│   │   │   │   ├── trapreg.cpp
│   │   │   │   ├── trapreg.h
│   │   │   │   ├── utils.cpp
│   │   │   │   └── utils.h
│   │   │   └── dirs
│   │   ├── snmpmib/
│   │   │   ├── dllmain.c
│   │   │   ├── makefile
│   │   │   ├── mibentry.c
│   │   │   ├── mibentry.h
│   │   │   ├── mibfuncs.c
│   │   │   ├── mibfuncs.h
│   │   │   ├── snmpmib.def
│   │   │   ├── snmpmib.rc
│   │   │   └── sources
│   │   └── dirs
│   └── dirs
├── sockets/
│   ├── compdef/
│   │   ├── makefile
│   │   ├── mswsock_dll.sld
│   │   ├── sources
│   │   ├── winsock.htm
│   │   ├── winsock_dll.sld
│   │   ├── winsock_{7af53b2d-cd38-4c6f-a40f-066874548aa6}.sld
│   │   └── wsock32_dll.sld
│   ├── inetdb/
│   │   ├── hosts
│   │   ├── hosts.shp
│   │   ├── hosts_{4b909ef6-c484-450e-86bd-71864c9bd36d}.sld
│   │   ├── lmhosts.sam
│   │   ├── lmhosts_{6cfd6524-e01c-460e-a6af-0b1e0e14a7cd}.sld
│   │   ├── makefile
│   │   ├── networks
│   │   ├── nslookup.hlp
│   │   ├── protocol
│   │   ├── quotes
│   │   ├── services
│   │   └── sources
│   ├── samples/
│   │   └── wshsmple/
│   │       ├── makefile
│   │       ├── readme.htm
│   │       ├── smpletcp.h
│   │       ├── sources
│   │       ├── wshsmple.c
│   │       ├── wshsmple.def
│   │       ├── wshsmple.h
│   │       └── wshsmple.rc
│   ├── sockreg/
│   │   ├── local.h
│   │   ├── makefile
│   │   ├── sockreg.c
│   │   └── sources
│   ├── winsock2/
│   │   ├── inc/
│   │   │   ├── dt_dll.h
│   │   │   ├── osdef.h
│   │   │   ├── resolve.h
│   │   │   └── ws2help.h
│   │   ├── util/
│   │   │   ├── sockeye/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sockeye.c
│   │   │   │   ├── sockeye.h
│   │   │   │   ├── sockeye.ico
│   │   │   │   ├── sockeye.rc
│   │   │   │   ├── sources
│   │   │   │   ├── vars.c
│   │   │   │   └── vars.h
│   │   │   ├── sporder/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── dll.rc
│   │   │   │   │   ├── dllmain.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── sporder.def
│   │   │   │   ├── exe/
│   │   │   │   │   ├── catentry.c
│   │   │   │   │   ├── dlgproc.c
│   │   │   │   │   ├── globals.h
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sporder.def
│   │   │   │   │   └── sporder.h
│   │   │   │   └── dirs
│   │   │   ├── ws2inst/
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── sample.ini
│   │   │   │   ├── sources
│   │   │   │   ├── ws2inst.c
│   │   │   │   ├── ws2inst.rc
│   │   │   │   └── ws2map.ini
│   │   │   └── dirs
│   │   ├── ws2_32/
│   │   │   ├── common/
│   │   │   │   ├── dbgheap.cpp
│   │   │   │   ├── default.mkh
│   │   │   │   ├── dll.mkh
│   │   │   │   ├── exe.mkh
│   │   │   │   ├── makefile
│   │   │   │   ├── project.mkh
│   │   │   │   ├── rules.mkh
│   │   │   │   ├── sources
│   │   │   │   ├── targets.mkh
│   │   │   │   ├── tools.mkh
│   │   │   │   └── trace.c
│   │   │   ├── inc/
│   │   │   │   ├── async.h
│   │   │   │   ├── autodial.h
│   │   │   │   ├── classfwd.h
│   │   │   │   ├── dcatalog.h
│   │   │   │   ├── dcatitem.h
│   │   │   │   ├── dprocess.h
│   │   │   │   ├── dprovide.h
│   │   │   │   ├── dsocket.h
│   │   │   │   ├── dthook.h
│   │   │   │   ├── dthread.h
│   │   │   │   ├── getxbyy.h
│   │   │   │   ├── llist.h
│   │   │   │   ├── nscatalo.h
│   │   │   │   ├── nscatent.h
│   │   │   │   ├── nsprovid.h
│   │   │   │   ├── nspstate.h
│   │   │   │   ├── nsquery.h
│   │   │   │   ├── qshelpr.h
│   │   │   │   ├── scihlpr.h
│   │   │   │   ├── startup.h
│   │   │   │   ├── trace.h
│   │   │   │   ├── trycatch.h
│   │   │   │   ├── warnoff.h
│   │   │   │   ├── ws2_rp.h
│   │   │   │   ├── wsassert.h
│   │   │   │   └── wsautil.h
│   │   │   ├── src/
│   │   │   │   ├── addrconv.cpp
│   │   │   │   ├── addrinfo.cpp
│   │   │   │   ├── async.cpp
│   │   │   │   ├── autodial.cpp
│   │   │   │   ├── bhook.cpp
│   │   │   │   ├── dcatalog.cpp
│   │   │   │   ├── dcatitem.cpp
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── dprocess.cpp
│   │   │   │   ├── dprovide.cpp
│   │   │   │   ├── dsocket.cpp
│   │   │   │   ├── dthook.cpp
│   │   │   │   ├── dthread.cpp
│   │   │   │   ├── dupsock.cpp
│   │   │   │   ├── enumprot.cpp
│   │   │   │   ├── event.cpp
│   │   │   │   ├── getproto.cpp
│   │   │   │   ├── getxbyy.cpp
│   │   │   │   ├── ioctl.cpp
│   │   │   │   ├── ipconst.c
│   │   │   │   ├── makefile
│   │   │   │   ├── nscatalo.cpp
│   │   │   │   ├── nscatent.cpp
│   │   │   │   ├── nspins64.cpp
│   │   │   │   ├── nspinstl.cpp
│   │   │   │   ├── nsprovid.cpp
│   │   │   │   ├── nsquery.cpp
│   │   │   │   ├── perthrd.cpp
│   │   │   │   ├── precomp.h
│   │   │   │   ├── qos.cpp
│   │   │   │   ├── qshelpr.cpp
│   │   │   │   ├── recv.cpp
│   │   │   │   ├── rnr.cpp
│   │   │   │   ├── scihlpr.cpp
│   │   │   │   ├── select.cpp
│   │   │   │   ├── send.cpp
│   │   │   │   ├── sockctrl.cpp
│   │   │   │   ├── socklife.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── spinst64.cpp
│   │   │   │   ├── spinstal.cpp
│   │   │   │   ├── sputil.cpp
│   │   │   │   ├── startup.cpp
│   │   │   │   ├── ws2_32.prf
│   │   │   │   ├── ws2_32.rc
│   │   │   │   ├── ws2_32.src
│   │   │   │   └── wsautil.cpp
│   │   │   └── dirs
│   │   ├── ws2help/
│   │   │   ├── inc/
│   │   │   │   └── ws2ifsl.h
│   │   │   ├── ws2help/
│   │   │   │   ├── nt/
│   │   │   │   │   ├── apc.c
│   │   │   │   │   ├── handle.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── newctx.c
│   │   │   │   │   ├── newctx.h
│   │   │   │   │   ├── notify.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── whcperf.c
│   │   │   │   │   ├── ws2help.def
│   │   │   │   │   └── wsht.c
│   │   │   │   ├── context.c
│   │   │   │   ├── dirs
│   │   │   │   ├── precomp.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── ws2help.def
│   │   │   │   └── ws2help.rc
│   │   │   ├── ws2ifsl/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── dispatch.c
│   │   │   │   ├── dispatch.h
│   │   │   │   ├── driver.c
│   │   │   │   ├── driver.h
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── misc.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── process.c
│   │   │   │   ├── process.h
│   │   │   │   ├── queue.c
│   │   │   │   ├── queue.h
│   │   │   │   ├── socket.c
│   │   │   │   ├── socket.h
│   │   │   │   ├── sources
│   │   │   │   ├── testifsl.c
│   │   │   │   ├── ws2ifsl.rc
│   │   │   │   └── ws2ifslp.h
│   │   │   └── dirs
│   │   ├── wsock32/
│   │   │   ├── localmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sockopt.c
│   │   │   ├── sources
│   │   │   ├── winsock.rc
│   │   │   ├── wsock32.def
│   │   │   └── wsock32.prf
│   │   ├── wsp/
│   │   │   ├── afdsys/
│   │   │   │   ├── kdext/
│   │   │   │   │   ├── addr.c
│   │   │   │   │   ├── afdkd.def
│   │   │   │   │   ├── afdkd.rc
│   │   │   │   │   ├── afdkdp.h
│   │   │   │   │   ├── afds.c
│   │   │   │   │   ├── afdutil.c
│   │   │   │   │   ├── buffer.c
│   │   │   │   │   ├── conn.c
│   │   │   │   │   ├── cons.h
│   │   │   │   │   ├── data.h
│   │   │   │   │   ├── endp.c
│   │   │   │   │   ├── enumendp.c
│   │   │   │   │   ├── help.c
│   │   │   │   │   ├── kdexts.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── poll.c
│   │   │   │   │   ├── proc.h
│   │   │   │   │   ├── ref.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stats.c
│   │   │   │   │   ├── tdiutil.c
│   │   │   │   │   ├── tranfile.c
│   │   │   │   │   └── type.h
│   │   │   │   ├── mp/
│   │   │   │   │   ├── afd.prf
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── accept.c
│   │   │   │   ├── afd.rc
│   │   │   │   ├── afddata.c
│   │   │   │   ├── afddata.h
│   │   │   │   ├── afdp.h
│   │   │   │   ├── afdprocs.h
│   │   │   │   ├── afdstr.h
│   │   │   │   ├── bind.c
│   │   │   │   ├── blkconn.c
│   │   │   │   ├── blkendp.c
│   │   │   │   ├── buffer.c
│   │   │   │   ├── close.c
│   │   │   │   ├── connect.c
│   │   │   │   ├── create.c
│   │   │   │   ├── dirs
│   │   │   │   ├── disconn.c
│   │   │   │   ├── dispatch.c
│   │   │   │   ├── eventsel.c
│   │   │   │   ├── fastio.c
│   │   │   │   ├── group.c
│   │   │   │   ├── init.c
│   │   │   │   ├── listen.c
│   │   │   │   ├── misc.c
│   │   │   │   ├── pnp.c
│   │   │   │   ├── poll.c
│   │   │   │   ├── receive.c
│   │   │   │   ├── recvdg.c
│   │   │   │   ├── recvvc.c
│   │   │   │   ├── registry.txt
│   │   │   │   ├── san.c
│   │   │   │   ├── send.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── spinlock.txt
│   │   │   │   └── tpackets.c
│   │   │   ├── dirs
│   │   │   └── wsplegacy_{2a42536a-adea-448b-808b-aa6d90189a85}.sld
│   │   └── dirs
│   └── dirs
├── streams/
│   ├── inc/
│   │   └── pooltrc.h
│   ├── sys/
│   │   ├── sh_api.c
│   │   ├── sh_get.c
│   │   ├── sh_ioctl.c
│   │   ├── sh_irp.c
│   │   ├── sh_proto.h
│   │   ├── sh_put.c
│   │   └── sources
│   ├── winstrm/
│   │   ├── common.h
│   │   ├── localmsg.mc
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── nlstxt.mc
│   │   ├── openstrm.c
│   │   ├── s_getmsg.c
│   │   ├── s_ioctl.c
│   │   ├── s_perror.c
│   │   ├── s_poll.c
│   │   ├── s_putmsg.c
│   │   ├── sources
│   │   ├── status.c
│   │   ├── w_perror.c
│   │   ├── winstrm.def
│   │   └── winstrm.rc
│   └── dirs
├── tapi/
│   ├── admin/
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tsec.c
│   │   │   ├── tsec.def
│   │   │   ├── tsec.h
│   │   │   └── tsec.rc
│   │   ├── setup/
│   │   │   ├── admin.c
│   │   │   ├── admin.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   └── dirs
│   ├── apps/
│   │   ├── tapitna/
│   │   │   ├── client.h
│   │   │   ├── general.c
│   │   │   ├── general.h
│   │   │   ├── general.rc
│   │   │   ├── makefile
│   │   │   ├── privateold.h
│   │   │   ├── sources
│   │   │   ├── tapitna.c
│   │   │   ├── tapitna.def
│   │   │   ├── tapitna.h
│   │   │   ├── tapitna.ico
│   │   │   ├── tapitna.rc
│   │   │   └── tlocmgr.inf
│   │   ├── tapiupr/
│   │   │   ├── dagger.inf
│   │   │   ├── loc_comn.h
│   │   │   ├── location.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tapi.inx
│   │   │   ├── tapiupr.c
│   │   │   ├── tapiupr.rc
│   │   │   └── tomahawk.inf
│   │   ├── tb/
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── tb.c
│   │   │   ├── tb.def
│   │   │   ├── tb.h
│   │   │   ├── tb.ico
│   │   │   ├── tb.rc
│   │   │   ├── tb2.c
│   │   │   ├── ui.c
│   │   │   ├── vars.c
│   │   │   ├── vars.h
│   │   │   └── widget.c
│   │   ├── tsecimp/
│   │   │   ├── error.h
│   │   │   ├── ids.cpp
│   │   │   ├── makefile
│   │   │   ├── mmcmgmt.cpp
│   │   │   ├── mmcmgmt.h
│   │   │   ├── parser.cpp
│   │   │   ├── parser.h
│   │   │   ├── resource.h
│   │   │   ├── schema.xml
│   │   │   ├── sources
│   │   │   ├── tsecerr.mc
│   │   │   ├── tsecimp.cpp
│   │   │   ├── tsecimp.rc
│   │   │   └── util.h
│   │   ├── watchit/
│   │   │   ├── dead.ico
│   │   │   ├── death.ico
│   │   │   ├── heart_l.ico
│   │   │   ├── heart_s.ico
│   │   │   ├── large.ico
│   │   │   ├── main.ico
│   │   │   ├── makefile
│   │   │   ├── nocon.ico
│   │   │   ├── small.ico
│   │   │   ├── sources
│   │   │   ├── watchit.cpp
│   │   │   ├── watchit.def
│   │   │   ├── watchit.h
│   │   │   ├── watchit.rc
│   │   │   └── yes_con.ico
│   │   └── dirs
│   ├── client/
│   │   ├── buttons.bmp
│   │   ├── callcard.ico
│   │   ├── card.cpp
│   │   ├── card.h
│   │   ├── ccard1.ico
│   │   ├── client.c
│   │   ├── client.rc
│   │   ├── countrygroup.h
│   │   ├── cpladvancedtab.cpp
│   │   ├── cplareacodedlg.cpp
│   │   ├── cplareacodedlg.h
│   │   ├── cplareacodetab.cpp
│   │   ├── cplcallingcardps.cpp
│   │   ├── cplcallingcardps.h
│   │   ├── cplcallingcardtab.cpp
│   │   ├── cpldialingrulesps.cpp
│   │   ├── cplgeneraltab.cpp
│   │   ├── cplinputlimiter.cpp
│   │   ├── cpllocationps.cpp
│   │   ├── cpllocationps.h
│   │   ├── cplprecomp.h
│   │   ├── cplsimpledialogs.cpp
│   │   ├── cplsimpledialogs.h
│   │   ├── cplsimplelocation.cpp
│   │   ├── dial&mod.ico
│   │   ├── dial.cpp
│   │   ├── drv.h
│   │   ├── helparray.h
│   │   ├── list.h
│   │   ├── loc.bmp
│   │   ├── location.cpp
│   │   ├── location.h
│   │   ├── location.ico
│   │   ├── locsimp.bmp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── net09a.ico
│   │   ├── perfctr.h
│   │   ├── phone03.ico
│   │   ├── resource.h
│   │   ├── rules.cpp
│   │   ├── rules.h
│   │   ├── sources
│   │   ├── tapi32.def
│   │   ├── tapi32.manifest
│   │   ├── tapierr.mc
│   │   ├── tapimmc.c
│   │   ├── tapini.rc
│   │   ├── tapireg.c
│   │   ├── utils.cpp
│   │   └── utils.h
│   ├── cpl/
│   │   ├── cpl.cpp
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── resource.h
│   │   ├── resource.rcv
│   │   ├── sources
│   │   ├── telephon.def
│   │   ├── telephon.ico
│   │   └── telephon.rc
│   ├── explib/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tapilib.c
│   │   └── wave.cpp
│   ├── idl/
│   │   ├── makefile
│   │   ├── rmotsp.acf
│   │   ├── rmotsp.idl
│   │   ├── sources
│   │   ├── tapsrv.acf
│   │   └── tapsrv.idl
│   ├── inc/
│   │   ├── client.h
│   │   ├── clientr.h
│   │   ├── clntprivate.h
│   │   ├── cplresource.h
│   │   ├── g723uids.h
│   │   ├── h245if.h
│   │   ├── line.h
│   │   ├── loc_comn.h
│   │   ├── msrtp.h
│   │   ├── phone.h
│   │   ├── server.h
│   │   ├── tapiaud.h
│   │   ├── tapievt.h
│   │   ├── tapihndl.h
│   │   ├── tapimmc.h
│   │   ├── tapiperf.h
│   │   ├── tapiqc.h
│   │   ├── tapirtp.h
│   │   ├── tapivid.h
│   │   ├── tlnklist.h
│   │   └── tregupr2.h
│   ├── litesabr/
│   │   ├── filters/
│   │   │   ├── amrtpdmx/
│   │   │   │   ├── amrtpdmx.rc
│   │   │   │   ├── dxmrtp.rgs
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── makefile
│   │   │   │   ├── regres.cpp
│   │   │   │   ├── regres.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rtpconst.h
│   │   │   │   ├── rtpdinpp.cpp
│   │   │   │   ├── rtpdinpp.h
│   │   │   │   ├── rtpdmx.cpp
│   │   │   │   ├── rtpdmx.def
│   │   │   │   ├── rtpdmx.h
│   │   │   │   ├── rtpdmx.rc
│   │   │   │   ├── rtpdoutp.cpp
│   │   │   │   ├── rtpdoutp.h
│   │   │   │   ├── rtpdprop.cpp
│   │   │   │   ├── rtpdprop.h
│   │   │   │   ├── rtpdtype.h
│   │   │   │   ├── sources
│   │   │   │   ├── ssrcenum.cpp
│   │   │   │   ├── ssrcenum.h
│   │   │   │   └── template.h
│   │   │   ├── amrtpnet/
│   │   │   │   ├── amrtpnet.cpp
│   │   │   │   ├── amrtpnet.def
│   │   │   │   ├── amrtpnet.dsp
│   │   │   │   ├── amrtpnet.dsw
│   │   │   │   ├── amrtpnet.rc
│   │   │   │   ├── classes.h
│   │   │   │   ├── dialogs.h
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── input.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── output.cpp
│   │   │   │   ├── props.cpp
│   │   │   │   ├── props.rc
│   │   │   │   ├── queue.cpp
│   │   │   │   ├── queue.h
│   │   │   │   ├── render.cpp
│   │   │   │   ├── rtpalloc.cpp
│   │   │   │   ├── rtpalloc.h
│   │   │   │   ├── session.cpp
│   │   │   │   ├── shared.cpp
│   │   │   │   ├── shared.h
│   │   │   │   ├── socket.cpp
│   │   │   │   ├── source.cpp
│   │   │   │   ├── sources
│   │   │   │   └── template.h
│   │   │   ├── amrtpss/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sidlg.rc
│   │   │   │   ├── silence.cpp
│   │   │   │   ├── silence.def
│   │   │   │   ├── silence.h
│   │   │   │   ├── silence.rc
│   │   │   │   ├── siprop.cpp
│   │   │   │   ├── siprop.h
│   │   │   │   ├── sources
│   │   │   │   └── template.h
│   │   │   ├── codecs/
│   │   │   │   ├── g711/
│   │   │   │   │   ├── algdefs.h
│   │   │   │   │   ├── amacodec.cpp
│   │   │   │   │   ├── amacodec.h
│   │   │   │   │   ├── amacprop.cpp
│   │   │   │   │   ├── amacprop.h
│   │   │   │   │   ├── g711.def
│   │   │   │   │   ├── g711.rc
│   │   │   │   │   ├── g711.reg
│   │   │   │   │   ├── g711res.rc
│   │   │   │   │   ├── iamacbr.cpp
│   │   │   │   │   ├── iamacsd.cpp
│   │   │   │   │   ├── iamacset.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mk711.cpp
│   │   │   │   │   ├── mk711.h
│   │   │   │   │   ├── mk711tab.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── template.h
│   │   │   │   └── dirs
│   │   │   ├── dxmrtp/
│   │   │   │   ├── dxmrtp.cpp
│   │   │   │   ├── dxmrtp.def
│   │   │   │   ├── dxmrtp.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── trace.cpp
│   │   │   ├── inc/
│   │   │   │   ├── ph/
│   │   │   │   │   ├── ippm.h
│   │   │   │   │   ├── isrg.h
│   │   │   │   │   ├── isubmit.h
│   │   │   │   │   ├── lh.h
│   │   │   │   │   ├── ppmclsid.h
│   │   │   │   │   ├── ppmerr.h
│   │   │   │   │   ├── ppmver.h
│   │   │   │   │   └── rtpclass.h
│   │   │   │   ├── stl/
│   │   │   │   │   ├── algo.h
│   │   │   │   │   ├── algobase.h
│   │   │   │   │   ├── bool.h
│   │   │   │   │   ├── bvector.h
│   │   │   │   │   ├── defalloc.h
│   │   │   │   │   ├── deque.h
│   │   │   │   │   ├── faralloc.h
│   │   │   │   │   ├── fdeque.h
│   │   │   │   │   ├── filelist
│   │   │   │   │   ├── flist.h
│   │   │   │   │   ├── fmap.h
│   │   │   │   │   ├── fmultmap.h
│   │   │   │   │   ├── fmultset.h
│   │   │   │   │   ├── fset.h
│   │   │   │   │   ├── function.h
│   │   │   │   │   ├── hdeque.h
│   │   │   │   │   ├── heap.h
│   │   │   │   │   ├── hlist.h
│   │   │   │   │   ├── hmap.h
│   │   │   │   │   ├── hmultmap.h
│   │   │   │   │   ├── hmultset.h
│   │   │   │   │   ├── hset.h
│   │   │   │   │   ├── hugalloc.h
│   │   │   │   │   ├── hvector.h
│   │   │   │   │   ├── iterator.h
│   │   │   │   │   ├── lbvector.h
│   │   │   │   │   ├── ldeque.h
│   │   │   │   │   ├── list.h
│   │   │   │   │   ├── llist.h
│   │   │   │   │   ├── lmap.h
│   │   │   │   │   ├── lmultmap.h
│   │   │   │   │   ├── lmultset.h
│   │   │   │   │   ├── lngalloc.h
│   │   │   │   │   ├── lset.h
│   │   │   │   │   ├── map.h
│   │   │   │   │   ├── multimap.h
│   │   │   │   │   ├── multiset.h
│   │   │   │   │   ├── neralloc.h
│   │   │   │   │   ├── nmap.h
│   │   │   │   │   ├── nmultmap.h
│   │   │   │   │   ├── nmultset.h
│   │   │   │   │   ├── nset.h
│   │   │   │   │   ├── pair.h
│   │   │   │   │   ├── projectn.h
│   │   │   │   │   ├── random.c
│   │   │   │   │   ├── random.cpp
│   │   │   │   │   ├── read.me
│   │   │   │   │   ├── readme
│   │   │   │   │   ├── set.h
│   │   │   │   │   ├── stack.h
│   │   │   │   │   ├── tempbuf.cpp
│   │   │   │   │   ├── tempbuf.h
│   │   │   │   │   ├── tree.h
│   │   │   │   │   └── vector.h
│   │   │   │   ├── am_dmx.h
│   │   │   │   ├── auduids.h
│   │   │   │   ├── compddk.h
│   │   │   │   ├── iamacset.h
│   │   │   │   ├── rrcm.h
│   │   │   │   ├── rrcm_dll.h
│   │   │   │   ├── rrcm_rtp.h
│   │   │   │   ├── rrcmdata.h
│   │   │   │   ├── rrcmprot.h
│   │   │   │   └── trace.h
│   │   │   ├── intldbg/
│   │   │   │   ├── cpls.h
│   │   │   │   ├── interop.cpp
│   │   │   │   ├── interop.h
│   │   │   │   ├── makefile
│   │   │   │   ├── port32.h
│   │   │   │   ├── rtpplog.h
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   └── sd-placeholder
│   │   │   ├── mixer/
│   │   │   │   ├── g711tab.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mix.dsp
│   │   │   │   ├── mix.dsw
│   │   │   │   ├── mxfilter.cpp
│   │   │   │   ├── mxfilter.def
│   │   │   │   ├── mxfilter.h
│   │   │   │   ├── mxfilter.rc
│   │   │   │   ├── mxinput.cpp
│   │   │   │   ├── mxoutput.cpp
│   │   │   │   ├── queue.cpp
│   │   │   │   ├── queue.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── template.h
│   │   │   ├── ppm/
│   │   │   │   ├── autolock.h
│   │   │   │   ├── bitstrm.h
│   │   │   │   ├── connect.cpp
│   │   │   │   ├── connect.h
│   │   │   │   ├── core.h
│   │   │   │   ├── cunknown.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── descrip.h
│   │   │   │   ├── fact.cpp
│   │   │   │   ├── freelist.cpp
│   │   │   │   ├── freelist.h
│   │   │   │   ├── g711.h
│   │   │   │   ├── g711a.h
│   │   │   │   ├── g711arcv.cpp
│   │   │   │   ├── g711arcv.h
│   │   │   │   ├── g711asnd.cpp
│   │   │   │   ├── g711asnd.h
│   │   │   │   ├── g711rcv.cpp
│   │   │   │   ├── g711rcv.h
│   │   │   │   ├── g711snd.cpp
│   │   │   │   ├── g711snd.h
│   │   │   │   ├── g723.h
│   │   │   │   ├── g723rcv.cpp
│   │   │   │   ├── g723rcv.h
│   │   │   │   ├── g723snd.cpp
│   │   │   │   ├── g723snd.h
│   │   │   │   ├── gen_arcv.cpp
│   │   │   │   ├── gen_arcv.h
│   │   │   │   ├── gen_asnd.cpp
│   │   │   │   ├── gen_asnd.h
│   │   │   │   ├── genrcv.cpp
│   │   │   │   ├── genrcv.h
│   │   │   │   ├── gensnd.cpp
│   │   │   │   ├── gensnd.h
│   │   │   │   ├── h261.h
│   │   │   │   ├── h261pld.h
│   │   │   │   ├── h261rcv.cpp
│   │   │   │   ├── h261rcv.h
│   │   │   │   ├── h261snd.cpp
│   │   │   │   ├── h261snd.h
│   │   │   │   ├── h263.h
│   │   │   │   ├── h263pld.h
│   │   │   │   ├── h263rcv.cpp
│   │   │   │   ├── h263rcv.h
│   │   │   │   ├── h263snd.cpp
│   │   │   │   ├── h263snd.h
│   │   │   │   ├── imc.h
│   │   │   │   ├── imcrcv.cpp
│   │   │   │   ├── imcrcv.h
│   │   │   │   ├── imcsnd.cpp
│   │   │   │   ├── imcsnd.h
│   │   │   │   ├── iv41rcv.cpp
│   │   │   │   ├── iv41rcv.h
│   │   │   │   ├── iv41snd.cpp
│   │   │   │   ├── iv41snd.h
│   │   │   │   ├── lh.h
│   │   │   │   ├── lhrcv.cpp
│   │   │   │   ├── lhrcv.h
│   │   │   │   ├── lhsnd.cpp
│   │   │   │   ├── lhsnd.h
│   │   │   │   ├── llist.cpp
│   │   │   │   ├── llist.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── ppm.cpp
│   │   │   │   ├── ppm.def
│   │   │   │   ├── ppm.h
│   │   │   │   ├── ppm.rc
│   │   │   │   ├── ppmmisc.cpp
│   │   │   │   ├── ppmrcv.cpp
│   │   │   │   ├── ppmrcv.h
│   │   │   │   ├── ppmsnd.cpp
│   │   │   │   ├── ppmsnd.h
│   │   │   │   ├── que.cpp
│   │   │   │   ├── que.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── thrdsafe.h
│   │   │   │   └── wrap.h
│   │   │   ├── rph/
│   │   │   │   ├── common/
│   │   │   │   │   ├── fxqueue.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rmemry.cpp
│   │   │   │   │   ├── rmemry.h
│   │   │   │   │   ├── rph.cpp
│   │   │   │   │   ├── rph.h
│   │   │   │   │   ├── rphipin.cpp
│   │   │   │   │   ├── rphipin.h
│   │   │   │   │   ├── rphopin.cpp
│   │   │   │   │   ├── rphopin.h
│   │   │   │   │   ├── rphprop.cpp
│   │   │   │   │   ├── rphprop.h
│   │   │   │   │   ├── rphres.h
│   │   │   │   │   └── sources
│   │   │   │   ├── rphaud/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── rphaud.cpp
│   │   │   │   │   ├── rphaud.def
│   │   │   │   │   ├── rphaud.h
│   │   │   │   │   ├── rphaud.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── template.h
│   │   │   │   ├── rphgena/
│   │   │   │   │   ├── genaprop.cpp
│   │   │   │   │   ├── genaprop.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── rphgena.cpp
│   │   │   │   │   ├── rphgena.def
│   │   │   │   │   ├── rphgena.h
│   │   │   │   │   ├── rphgena.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── template.h
│   │   │   │   ├── rphgenv/
│   │   │   │   │   ├── genvprop.cpp
│   │   │   │   │   ├── genvprop.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── rphgenv.cpp
│   │   │   │   │   ├── rphgenv.def
│   │   │   │   │   ├── rphgenv.h
│   │   │   │   │   ├── rphgenv.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── template.h
│   │   │   │   ├── rphh26x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── rphh26x.cpp
│   │   │   │   │   ├── rphh26x.def
│   │   │   │   │   ├── rphh26x.h
│   │   │   │   │   ├── rphh26x.rc
│   │   │   │   │   ├── rphprop2.cpp
│   │   │   │   │   ├── rphprop2.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── template.h
│   │   │   │   └── dirs
│   │   │   ├── rrcm/
│   │   │   │   ├── md5/
│   │   │   │   │   ├── global.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── md5.h
│   │   │   │   │   ├── md5c.c
│   │   │   │   │   ├── md5c_opt.c
│   │   │   │   │   ├── mddriver.c
│   │   │   │   │   └── sources
│   │   │   │   ├── rtcp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rrcmqueu.cpp
│   │   │   │   │   ├── rtcpinit.cpp
│   │   │   │   │   ├── rtcpmem.cpp
│   │   │   │   │   ├── rtcprecv.cpp
│   │   │   │   │   ├── rtcprept.cpp
│   │   │   │   │   ├── rtcpsend.cpp
│   │   │   │   │   ├── rtcpsess.cpp
│   │   │   │   │   ├── rtcpssrc.cpp
│   │   │   │   │   ├── rtcpthrd.cpp
│   │   │   │   │   ├── rtcptime.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── rtp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rrcm.def
│   │   │   │   │   ├── rrcm.rc
│   │   │   │   │   ├── rrcmcrt.cpp
│   │   │   │   │   ├── rrcmmain.cpp
│   │   │   │   │   ├── rtp_hash.cpp
│   │   │   │   │   ├── rtp_stat.cpp
│   │   │   │   │   ├── rtpinit.cpp
│   │   │   │   │   ├── rtpio.cpp
│   │   │   │   │   ├── rtpmisc.cpp
│   │   │   │   │   ├── rtprecv.cpp
│   │   │   │   │   ├── rtpsend.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ver.rc
│   │   │   │   │   ├── verstmp.h
│   │   │   │   │   └── verstmp.rc
│   │   │   │   ├── common.inc
│   │   │   │   └── dirs
│   │   │   ├── setup/
│   │   │   │   ├── amrtp.inf
│   │   │   │   ├── dxmrtp.reg
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── sph/
│   │   │   │   ├── common/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sph.cpp
│   │   │   │   │   ├── sph.h
│   │   │   │   │   ├── sphcomm.rc
│   │   │   │   │   ├── sphgipin.cpp
│   │   │   │   │   ├── sphgipin.h
│   │   │   │   │   ├── sphprop.cpp
│   │   │   │   │   ├── sphprop.h
│   │   │   │   │   └── sphres.h
│   │   │   │   ├── sphaud/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sphaud.cpp
│   │   │   │   │   ├── sphaud.def
│   │   │   │   │   ├── sphaud.h
│   │   │   │   │   ├── sphaud.rc
│   │   │   │   │   └── template.h
│   │   │   │   ├── sphgena/
│   │   │   │   │   ├── genaprop.cpp
│   │   │   │   │   ├── genaprop.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sphgena.cpp
│   │   │   │   │   ├── sphgena.def
│   │   │   │   │   ├── sphgena.h
│   │   │   │   │   ├── sphgena.rc
│   │   │   │   │   └── template.h
│   │   │   │   ├── sphgenv/
│   │   │   │   │   ├── genvprop.cpp
│   │   │   │   │   ├── genvprop.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sphgenv.cpp
│   │   │   │   │   ├── sphgenv.def
│   │   │   │   │   ├── sphgenv.h
│   │   │   │   │   ├── sphgenv.rc
│   │   │   │   │   └── template.h
│   │   │   │   ├── sphh26x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sphh26x.cpp
│   │   │   │   │   ├── sphh26x.def
│   │   │   │   │   ├── sphh26x.h
│   │   │   │   │   ├── sphh26x.rc
│   │   │   │   │   └── template.h
│   │   │   │   └── dirs
│   │   │   ├── dirs
│   │   │   ├── filters.mk
│   │   │   ├── makefil0
│   │   │   └── readme.txt
│   │   └── dirs
│   ├── nte/
│   │   ├── avdialer.htm
│   │   ├── avdialer.sld
│   │   ├── dxmrtp.htm
│   │   ├── dxmrtp.sld
│   │   ├── h323tsp.htm
│   │   ├── h323tsp.sld
│   │   ├── hidphone.htm
│   │   ├── hidphone.sld
│   │   ├── ipconf.htm
│   │   ├── ipconf.sld
│   │   ├── makefile
│   │   ├── mdhcp.htm
│   │   ├── mdhcp.sld
│   │   ├── remotesp.htm
│   │   ├── remotesp.sld
│   │   ├── rend.htm
│   │   ├── rend.sld
│   │   ├── rtcdll.htm
│   │   ├── rtcdll.sld
│   │   ├── rtcshare.htm
│   │   ├── rtcshare.sld
│   │   ├── sdpblb.htm
│   │   ├── sdpblb.sld
│   │   ├── sources
│   │   ├── tapi.htm
│   │   ├── tapi.sld
│   │   ├── tapi3.htm
│   │   ├── tapi3.sld
│   │   ├── tapi32.htm
│   │   ├── tapi32.sld
│   │   ├── tapiperf.htm
│   │   ├── tapiperf.sld
│   │   ├── tapisnap.htm
│   │   ├── tapisnap.sld
│   │   ├── tapisrv.htm
│   │   ├── tapisrv.sld
│   │   ├── tapisrv_wks.sld
│   │   ├── tapiui.htm
│   │   ├── tapiui.sld
│   │   ├── tcmsetup.htm
│   │   ├── tcmsetup.sld
│   │   ├── telephon.htm
│   │   ├── telephon.sld
│   │   ├── termmgr.htm
│   │   ├── termmgr.sld
│   │   ├── tsecimp.htm
│   │   └── tsecimp.sld
│   ├── perfdll/
│   │   ├── makefile
│   │   ├── perfctr.h
│   │   ├── sources
│   │   ├── tapiperf.c
│   │   ├── tapiperf.def
│   │   ├── tapiperf.ini
│   │   └── tapiperf.rc
│   ├── rca/
│   │   ├── makefile
│   │   ├── oemsetup.inf
│   │   ├── precomp.h
│   │   ├── rca.h
│   │   ├── rca.rc
│   │   ├── rcacocl.c
│   │   ├── rcacsa.inf
│   │   ├── rcadebug.c
│   │   ├── rcadebug.h
│   │   ├── rcafltr.c
│   │   ├── rcaksndi.c
│   │   ├── rcandis.c
│   │   ├── rcandis.h
│   │   ├── rcantini.c
│   │   ├── rcastrm.c
│   │   ├── rcautils.c
│   │   └── sources
│   ├── rtc/
│   │   ├── phoenix/
│   │   │   ├── src/
│   │   │   │   ├── axctl/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── av_button_active_hot.bmp
│   │   │   │   │   │   ├── av_button_active_push.bmp
│   │   │   │   │   │   ├── av_button_active_rest.bmp
│   │   │   │   │   │   ├── av_button_disabled.bmp
│   │   │   │   │   │   ├── av_button_inactive_hot.bmp
│   │   │   │   │   │   ├── av_button_inactive_push.bmp
│   │   │   │   │   │   ├── av_button_inactive_rest.bmp
│   │   │   │   │   │   ├── buttondis.bmp
│   │   │   │   │   │   ├── buttonhot.bmp
│   │   │   │   │   │   ├── buttonnorm.bmp
│   │   │   │   │   │   ├── buttonpress.bmp
│   │   │   │   │   │   ├── grn_led_bright.bmp
│   │   │   │   │   │   ├── grn_led_dim.bmp
│   │   │   │   │   │   ├── grn_led_dis.bmp
│   │   │   │   │   │   ├── grn_led_mask.bmp
│   │   │   │   │   │   ├── metal.bmp
│   │   │   │   │   │   ├── mic_volume.bmp
│   │   │   │   │   │   ├── mic_volume_dis.bmp
│   │   │   │   │   │   ├── mic_volume_hot.bmp
│   │   │   │   │   │   ├── partlist.bmp
│   │   │   │   │   │   ├── rtcctl.rgs
│   │   │   │   │   │   ├── rtcprovstore.rgs
│   │   │   │   │   │   ├── secure_q.ico
│   │   │   │   │   │   ├── speaker_volume.bmp
│   │   │   │   │   │   ├── speaker_volume_dis.bmp
│   │   │   │   │   │   ├── speaker_volume_hot.bmp
│   │   │   │   │   │   ├── tooldis.bmp
│   │   │   │   │   │   ├── toolhot.bmp
│   │   │   │   │   │   ├── toolnorm.bmp
│   │   │   │   │   │   ├── voldneg.cur
│   │   │   │   │   │   ├── voldpos.cur
│   │   │   │   │   │   ├── volhand.cur
│   │   │   │   │   │   ├── volhorz.cur
│   │   │   │   │   │   └── volvert.cur
│   │   │   │   │   ├── axctl.dsp
│   │   │   │   │   ├── ctlres.h
│   │   │   │   │   ├── ctlreshm.h
│   │   │   │   │   ├── dial.cpp
│   │   │   │   │   ├── dial.h
│   │   │   │   │   ├── im.cpp
│   │   │   │   │   ├── im.h
│   │   │   │   │   ├── knob.cpp
│   │   │   │   │   ├── knob.h
│   │   │   │   │   ├── main.htm
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── misc.cpp
│   │   │   │   │   ├── misc.h
│   │   │   │   │   ├── objectsafeimpl.h
│   │   │   │   │   ├── objectwithsite.h
│   │   │   │   │   ├── promptedobjectsafety.h
│   │   │   │   │   ├── provstore.cpp
│   │   │   │   │   ├── provstore.h
│   │   │   │   │   ├── rtcaxctl.cpp
│   │   │   │   │   ├── rtcctl.cpp
│   │   │   │   │   ├── rtcctl.def
│   │   │   │   │   ├── rtcctl.rc
│   │   │   │   │   ├── rtcobjectsafety.h
│   │   │   │   │   ├── scrpscrtdlg.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── version.rc
│   │   │   │   ├── core/
│   │   │   │   │   ├── genkey/
│   │   │   │   │   │   ├── genkey.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   └── version.rc
│   │   │   │   │   ├── stress/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtcstress.cpp
│   │   │   │   │   │   ├── rtcstress.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtctest.cpp
│   │   │   │   │   │   ├── rtctest.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── test2/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtctest.cpp
│   │   │   │   │   │   ├── rtctest.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── test3/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtctest.cpp
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── testprof.xml
│   │   │   │   │   ├── test4/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtctest.cpp
│   │   │   │   │   │   ├── rtctest.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── testprof.xml
│   │   │   │   │   ├── test5/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtctest.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── core.dsp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rtcbuddy.cpp
│   │   │   │   │   ├── rtcbuddy.h
│   │   │   │   │   ├── rtcclient.cpp
│   │   │   │   │   ├── rtccoll.h
│   │   │   │   │   ├── rtcevents.cpp
│   │   │   │   │   ├── rtcevents.h
│   │   │   │   │   ├── rtcparticipant.cpp
│   │   │   │   │   ├── rtcparticipant.h
│   │   │   │   │   ├── rtcprofile.cpp
│   │   │   │   │   ├── rtcprofile.h
│   │   │   │   │   ├── rtcreg.cpp
│   │   │   │   │   ├── rtcreg.h
│   │   │   │   │   ├── rtcsession.cpp
│   │   │   │   │   ├── rtcsession.h
│   │   │   │   │   ├── rtcwatcher.cpp
│   │   │   │   │   ├── rtcwatcher.h
│   │   │   │   │   ├── rtcwaves.cpp
│   │   │   │   │   ├── rtcwaves.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── dll/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── dlloldstuff.rgs
│   │   │   │   │   │   ├── rtcclient.rgs
│   │   │   │   │   │   └── wizard.bmp
│   │   │   │   │   ├── waves/
│   │   │   │   │   │   ├── message.wav
│   │   │   │   │   │   ├── ringback.wav
│   │   │   │   │   │   ├── ringin.wav
│   │   │   │   │   │   └── tone.wav
│   │   │   │   │   ├── dll.dsp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── rtcdll.cpp
│   │   │   │   │   ├── rtcdll.def
│   │   │   │   │   ├── rtcdll.manifest
│   │   │   │   │   ├── rtcdll.rc
│   │   │   │   │   ├── rtctest.htm
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── version.rc
│   │   │   │   ├── dpnathlp/
│   │   │   │   │   ├── dpnhguid.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── exe/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── buttondis.bmp
│   │   │   │   │   │   ├── buttonhot.bmp
│   │   │   │   │   │   ├── buttonnorm.bmp
│   │   │   │   │   │   ├── buttonpress.bmp
│   │   │   │   │   │   ├── callpcdis.bmp
│   │   │   │   │   │   ├── callpchot.bmp
│   │   │   │   │   │   ├── callpcnorm.bmp
│   │   │   │   │   │   ├── callpcpress.bmp
│   │   │   │   │   │   ├── callphonedis.bmp
│   │   │   │   │   │   ├── callphonehot.bmp
│   │   │   │   │   │   ├── callphonenorm.bmp
│   │   │   │   │   │   ├── callphonepress.bmp
│   │   │   │   │   │   ├── closemask.bmp
│   │   │   │   │   │   ├── closenorm.bmp
│   │   │   │   │   │   ├── closepress.bmp
│   │   │   │   │   │   ├── contlist.bmp
│   │   │   │   │   │   ├── keypad0dis.bmp
│   │   │   │   │   │   ├── keypad0hot.bmp
│   │   │   │   │   │   ├── keypad0norm.bmp
│   │   │   │   │   │   ├── keypad0press.bmp
│   │   │   │   │   │   ├── keypad1dis.bmp
│   │   │   │   │   │   ├── keypad1hot.bmp
│   │   │   │   │   │   ├── keypad1norm.bmp
│   │   │   │   │   │   ├── keypad1press.bmp
│   │   │   │   │   │   ├── keypad2dis.bmp
│   │   │   │   │   │   ├── keypad2hot.bmp
│   │   │   │   │   │   ├── keypad2norm.bmp
│   │   │   │   │   │   ├── keypad2press.bmp
│   │   │   │   │   │   ├── keypad3dis.bmp
│   │   │   │   │   │   ├── keypad3hot.bmp
│   │   │   │   │   │   ├── keypad3norm.bmp
│   │   │   │   │   │   ├── keypad3press.bmp
│   │   │   │   │   │   ├── keypad4dis.bmp
│   │   │   │   │   │   ├── keypad4hot.bmp
│   │   │   │   │   │   ├── keypad4norm.bmp
│   │   │   │   │   │   ├── keypad4press.bmp
│   │   │   │   │   │   ├── keypad5dis.bmp
│   │   │   │   │   │   ├── keypad5hot.bmp
│   │   │   │   │   │   ├── keypad5norm.bmp
│   │   │   │   │   │   ├── keypad5press.bmp
│   │   │   │   │   │   ├── keypad6dis.bmp
│   │   │   │   │   │   ├── keypad6hot.bmp
│   │   │   │   │   │   ├── keypad6norm.bmp
│   │   │   │   │   │   ├── keypad6press.bmp
│   │   │   │   │   │   ├── keypad7dis.bmp
│   │   │   │   │   │   ├── keypad7hot.bmp
│   │   │   │   │   │   ├── keypad7norm.bmp
│   │   │   │   │   │   ├── keypad7press.bmp
│   │   │   │   │   │   ├── keypad8dis.bmp
│   │   │   │   │   │   ├── keypad8hot.bmp
│   │   │   │   │   │   ├── keypad8norm.bmp
│   │   │   │   │   │   ├── keypad8press.bmp
│   │   │   │   │   │   ├── keypad9dis.bmp
│   │   │   │   │   │   ├── keypad9hot.bmp
│   │   │   │   │   │   ├── keypad9norm.bmp
│   │   │   │   │   │   ├── keypad9press.bmp
│   │   │   │   │   │   ├── keypadpounddis.bmp
│   │   │   │   │   │   ├── keypadpoundhot.bmp
│   │   │   │   │   │   ├── keypadpoundnorm.bmp
│   │   │   │   │   │   ├── keypadpoundpress.bmp
│   │   │   │   │   │   ├── keypadstardis.bmp
│   │   │   │   │   │   ├── keypadstarhot.bmp
│   │   │   │   │   │   ├── keypadstarnorm.bmp
│   │   │   │   │   │   ├── keypadstarpress.bmp
│   │   │   │   │   │   ├── minmask.bmp
│   │   │   │   │   │   ├── minnorm.bmp
│   │   │   │   │   │   ├── minpress.bmp
│   │   │   │   │   │   ├── redial.bmp
│   │   │   │   │   │   ├── redialdis.bmp
│   │   │   │   │   │   ├── smallbuttondis.bmp
│   │   │   │   │   │   ├── smallbuttonhot.bmp
│   │   │   │   │   │   ├── smallbuttonnorm.bmp
│   │   │   │   │   │   ├── smallbuttonpress.bmp
│   │   │   │   │   │   ├── sysmask.bmp
│   │   │   │   │   │   ├── sysnorm.bmp
│   │   │   │   │   │   ├── tooldis.bmp
│   │   │   │   │   │   ├── toolhot.bmp
│   │   │   │   │   │   ├── toolnorm.bmp
│   │   │   │   │   │   ├── ui_bkgnd.bmp
│   │   │   │   │   │   ├── wheader.gif
│   │   │   │   │   │   ├── wheader.htm
│   │   │   │   │   │   └── yellowph.ico
│   │   │   │   │   ├── coresink.cpp
│   │   │   │   │   ├── coresink.h
│   │   │   │   │   ├── ctlsink.cpp
│   │   │   │   │   ├── ctlsink.h
│   │   │   │   │   ├── dplayhlp.cpp
│   │   │   │   │   ├── dplayhlp.h
│   │   │   │   │   ├── exe.dsp
│   │   │   │   │   ├── exeres.h
│   │   │   │   │   ├── exereshm.h
│   │   │   │   │   ├── frameimpl.cpp
│   │   │   │   │   ├── frameimpl.h
│   │   │   │   │   ├── mainfrm.cpp
│   │   │   │   │   ├── mainfrm.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── menuagent.cpp
│   │   │   │   │   ├── menuagent.h
│   │   │   │   │   ├── msg.cpp
│   │   │   │   │   ├── msg.h
│   │   │   │   │   ├── options.cpp
│   │   │   │   │   ├── options.h
│   │   │   │   │   ├── phoenix.chm
│   │   │   │   │   ├── rtcaddress.cpp
│   │   │   │   │   ├── rtcaddress.h
│   │   │   │   │   ├── rtcclnt.cpp
│   │   │   │   │   ├── rtcclnt.rc
│   │   │   │   │   ├── rtcwab.cpp
│   │   │   │   │   ├── rtcwab.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── urlreg.cpp
│   │   │   │   │   ├── urlreg.h
│   │   │   │   │   ├── version.rc
│   │   │   │   │   ├── webctl.cpp
│   │   │   │   │   ├── webctl.h
│   │   │   │   │   ├── webhost.cpp
│   │   │   │   │   └── webhost.h
│   │   │   │   ├── idl/
│   │   │   │   │   ├── basicim.idl
│   │   │   │   │   ├── idl.dsp
│   │   │   │   │   ├── imsconf3.idl
│   │   │   │   │   ├── lock.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mdisp.idl
│   │   │   │   │   ├── msgrua.idl
│   │   │   │   │   ├── rtcctl.idl
│   │   │   │   │   ├── rtcframe.idl
│   │   │   │   │   ├── rtcmedia.idl
│   │   │   │   │   ├── rtcshare.idl
│   │   │   │   │   ├── rtcsip.idl
│   │   │   │   │   ├── rtcutil.idl
│   │   │   │   │   ├── sdkinternal.idl
│   │   │   │   │   ├── sessions.idl
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   ├── button.h
│   │   │   │   │   ├── dllres.h
│   │   │   │   │   ├── mdispid.h
│   │   │   │   │   ├── msgruaid.h
│   │   │   │   │   ├── rtcaxctl.h
│   │   │   │   │   ├── rtcclient.h
│   │   │   │   │   ├── rtcconnect.h
│   │   │   │   │   ├── rtcdib.h
│   │   │   │   │   ├── rtcenum.h
│   │   │   │   │   ├── rtclog.h
│   │   │   │   │   ├── rtcmem.h
│   │   │   │   │   ├── rtcuri.h
│   │   │   │   │   ├── rtcutils.h
│   │   │   │   │   ├── statictext.h
│   │   │   │   │   └── ui.h
│   │   │   │   ├── media/
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── join.cpp
│   │   │   │   │   │   ├── join.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   └── test.dsp
│   │   │   │   │   ├── testmix/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── walkmix.cpp
│   │   │   │   │   │   └── walkmix.h
│   │   │   │   │   ├── audiotuner.cpp
│   │   │   │   │   ├── audiotuner.h
│   │   │   │   │   ├── codec.cpp
│   │   │   │   │   ├── codec.h
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── dllres.h
│   │   │   │   │   ├── dtmf.cpp
│   │   │   │   │   ├── dtmf.h
│   │   │   │   │   ├── filter.cpp
│   │   │   │   │   ├── filter.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── media.cpp
│   │   │   │   │   ├── media.dsp
│   │   │   │   │   ├── media.dsw
│   │   │   │   │   ├── media.h
│   │   │   │   │   ├── mediacache.cpp
│   │   │   │   │   ├── mediacache.h
│   │   │   │   │   ├── mediacontroller.cpp
│   │   │   │   │   ├── mediacontroller.h
│   │   │   │   │   ├── mediareg.cpp
│   │   │   │   │   ├── mediareg.h
│   │   │   │   │   ├── network.cpp
│   │   │   │   │   ├── network.h
│   │   │   │   │   ├── nmcall.cpp
│   │   │   │   │   ├── nmcall.h
│   │   │   │   │   ├── parser.cpp
│   │   │   │   │   ├── parser.h
│   │   │   │   │   ├── portcache.cpp
│   │   │   │   │   ├── portcache.h
│   │   │   │   │   ├── private.idl
│   │   │   │   │   ├── qualitycontrol.cpp
│   │   │   │   │   ├── qualitycontrol.h
│   │   │   │   │   ├── rtcmedia.cpp
│   │   │   │   │   ├── rtcmedia.def
│   │   │   │   │   ├── rtcmedia.rc
│   │   │   │   │   ├── rtcmedia.rgs
│   │   │   │   │   ├── rtpformat.cpp
│   │   │   │   │   ├── rtpformat.h
│   │   │   │   │   ├── sdp.idl
│   │   │   │   │   ├── sdpmedia.cpp
│   │   │   │   │   ├── sdpmedia.h
│   │   │   │   │   ├── sdpparser.cpp
│   │   │   │   │   ├── sdpparser.h
│   │   │   │   │   ├── sdpsession.cpp
│   │   │   │   │   ├── sdpsession.h
│   │   │   │   │   ├── sdptable.cpp
│   │   │   │   │   ├── sdptable.h
│   │   │   │   │   ├── sdptokencache.cpp
│   │   │   │   │   ├── sdptokencache.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── stream.cpp
│   │   │   │   │   ├── stream.h
│   │   │   │   │   ├── streamaudrecv.cpp
│   │   │   │   │   ├── streamaudsend.cpp
│   │   │   │   │   ├── streamvidrecv.cpp
│   │   │   │   │   ├── streamvidsend.cpp
│   │   │   │   │   ├── terminal.cpp
│   │   │   │   │   ├── terminal.h
│   │   │   │   │   ├── terminalaud.cpp
│   │   │   │   │   ├── terminalvid.cpp
│   │   │   │   │   ├── utility.cpp
│   │   │   │   │   ├── utility.h
│   │   │   │   │   ├── videotuner.cpp
│   │   │   │   │   └── videotuner.h
│   │   │   │   ├── share/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── exeoldstuff.rgs
│   │   │   │   │   │   ├── icons24_disabled.bmp
│   │   │   │   │   │   ├── icons24_hot.bmp
│   │   │   │   │   │   ├── icons24_normal.bmp
│   │   │   │   │   │   └── sharing.ico
│   │   │   │   │   ├── coresink.cpp
│   │   │   │   │   ├── coresink.h
│   │   │   │   │   ├── err.cpp
│   │   │   │   │   ├── err.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── md5hash.cpp
│   │   │   │   │   ├── msgrsink.cpp
│   │   │   │   │   ├── msgrsink.h
│   │   │   │   │   ├── rtcshare.cpp
│   │   │   │   │   ├── rtcshare.manifest
│   │   │   │   │   ├── rtcshare.rc
│   │   │   │   │   ├── share.dsp
│   │   │   │   │   ├── shareimpl.cpp
│   │   │   │   │   ├── shareimpl.h
│   │   │   │   │   ├── shareres.h
│   │   │   │   │   ├── sharewin.cpp
│   │   │   │   │   ├── sharewin.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── version.rc
│   │   │   │   ├── sip/
│   │   │   │   │   ├── msgtest/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── siptest/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── work.rc
│   │   │   │   │   ├── ssltest/
│   │   │   │   │   │   ├── httpparse.cpp
│   │   │   │   │   │   ├── httpparse.h
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── main2.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── md5request.cpp
│   │   │   │   │   │   ├── md5request.h
│   │   │   │   │   │   ├── metatel-testin.txt
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   ├── rtcarray.h
│   │   │   │   │   │   ├── rtcstring.cpp
│   │   │   │   │   │   ├── rtcstring.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── ssltest.dsp
│   │   │   │   │   │   ├── testin.txt
│   │   │   │   │   │   ├── util.cpp
│   │   │   │   │   │   └── util.h
│   │   │   │   │   ├── asock.cpp
│   │   │   │   │   ├── asock.h
│   │   │   │   │   ├── asyncwi.cpp
│   │   │   │   │   ├── asyncwi.h
│   │   │   │   │   ├── dbgutil.cpp
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── dnssrv.cpp
│   │   │   │   │   ├── dnssrv.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── md5digest.cpp
│   │   │   │   │   ├── md5digest.h
│   │   │   │   │   ├── messagecall.cpp
│   │   │   │   │   ├── messagecall.h
│   │   │   │   │   ├── msgproc.cpp
│   │   │   │   │   ├── msgproc.h
│   │   │   │   │   ├── options.cpp
│   │   │   │   │   ├── options.h
│   │   │   │   │   ├── pintcall.cpp
│   │   │   │   │   ├── pintcall.h
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── presence.cpp
│   │   │   │   │   ├── presence.h
│   │   │   │   │   ├── redirect.cpp
│   │   │   │   │   ├── register.cpp
│   │   │   │   │   ├── register.h
│   │   │   │   │   ├── reqfail.cpp
│   │   │   │   │   ├── reqfail.h
│   │   │   │   │   ├── resolve.cpp
│   │   │   │   │   ├── resolve.h
│   │   │   │   │   ├── rtpcall.cpp
│   │   │   │   │   ├── sip.dsp
│   │   │   │   │   ├── sipcall.cpp
│   │   │   │   │   ├── sipcall.h
│   │   │   │   │   ├── sipdef.h
│   │   │   │   │   ├── sipenc.cpp
│   │   │   │   │   ├── siphdr.cpp
│   │   │   │   │   ├── siphdr.h
│   │   │   │   │   ├── sipmsg.cpp
│   │   │   │   │   ├── sipmsg.h
│   │   │   │   │   ├── sipparse.cpp
│   │   │   │   │   ├── sipstack.cpp
│   │   │   │   │   ├── sipstack.h
│   │   │   │   │   ├── sipurl.cpp
│   │   │   │   │   ├── siputil.cpp
│   │   │   │   │   ├── siputil.h
│   │   │   │   │   ├── sockmgr.cpp
│   │   │   │   │   ├── sockmgr.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── timer.cpp
│   │   │   │   │   ├── timer.h
│   │   │   │   │   └── util.h
│   │   │   │   ├── twizard/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── twizard.cpp
│   │   │   │   │   ├── twizard.dsp
│   │   │   │   │   ├── twizard.h
│   │   │   │   │   └── twizhelper.cpp
│   │   │   │   ├── util/
│   │   │   │   │   ├── button.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rtcdib.cpp
│   │   │   │   │   ├── rtclog.cpp
│   │   │   │   │   ├── rtcmem.cpp
│   │   │   │   │   ├── rtcphonenumber.cpp
│   │   │   │   │   ├── rtcphonenumber.h
│   │   │   │   │   ├── rtcuri.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── statictext.cpp
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── ui.cpp
│   │   │   │   │   └── util.dsp
│   │   │   │   ├── dirs
│   │   │   │   └── phoenix.dsw
│   │   │   └── dirs
│   │   ├── dirs
│   │   └── readme.txt
│   ├── server/
│   │   ├── buffer.c
│   │   ├── buffer.h
│   │   ├── country.rc
│   │   ├── dial.rc
│   │   ├── dspub.cpp
│   │   ├── event.c
│   │   ├── line.c
│   │   ├── line.ico
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── phone.c
│   │   ├── phone.ico
│   │   ├── private.h
│   │   ├── resource.h
│   │   ├── server.c
│   │   ├── server.rc
│   │   ├── sources
│   │   ├── tapi.c
│   │   ├── tapimmc.c
│   │   ├── tapisrv.def
│   │   ├── tapisrv.ini
│   │   ├── tapy.h
│   │   ├── utils.cpp
│   │   └── utils.h
│   ├── skywalker/
│   │   ├── apps/
│   │   │   ├── avdialer/
│   │   │   │   ├── avdialer/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── about.bmp
│   │   │   │   │   │   ├── about_bkg.bmp
│   │   │   │   │   │   ├── about_logo.bmp
│   │   │   │   │   │   ├── avdialer.rc2
│   │   │   │   │   │   ├── btncamera.bmp
│   │   │   │   │   │   ├── btnctrls.bmp
│   │   │   │   │   │   ├── btnmic.bmp
│   │   │   │   │   │   ├── btnspeaker.bmp
│   │   │   │   │   │   ├── btntrans.bmp
│   │   │   │   │   │   ├── bullet.bmp
│   │   │   │   │   │   ├── callstates.bmp
│   │   │   │   │   │   ├── connected.avi
│   │   │   │   │   │   ├── connecting.avi
│   │   │   │   │   │   ├── cwnddtmf.bmp
│   │   │   │   │   │   ├── cwndmedia.bmp
│   │   │   │   │   │   ├── cwndposit.bmp
│   │   │   │   │   │   ├── cwndstates.bmp
│   │   │   │   │   │   ├── dialer.ico
│   │   │   │   │   │   ├── hand.cur
│   │   │   │   │   │   ├── holding.avi
│   │   │   │   │   │   ├── list_dial.bmp
│   │   │   │   │   │   ├── mainfram.bmp
│   │   │   │   │   │   ├── mainshow.bmp
│   │   │   │   │   │   ├── menudir.bmp
│   │   │   │   │   │   ├── menuroom.bmp
│   │   │   │   │   │   ├── menuserv.bmp
│   │   │   │   │   │   ├── menutray.bmp
│   │   │   │   │   │   ├── mlistlarge.bmp
│   │   │   │   │   │   ├── mlistsmall.bmp
│   │   │   │   │   │   ├── optvideo.ico
│   │   │   │   │   │   ├── request.avi
│   │   │   │   │   │   ├── ringing.avi
│   │   │   │   │   │   ├── speedial.ico
│   │   │   │   │   │   ├── termstates.bmp
│   │   │   │   │   │   ├── toolcroom.bmp
│   │   │   │   │   │   ├── toolcserv.bmp
│   │   │   │   │   │   ├── tooldir.bmp
│   │   │   │   │   │   ├── toolopt.bmp
│   │   │   │   │   │   ├── toolvideo.bmp
│   │   │   │   │   │   ├── trayactive.ico
│   │   │   │   │   │   ├── traynormal.ico
│   │   │   │   │   │   ├── treecroom.bmp
│   │   │   │   │   │   ├── treecserv.bmp
│   │   │   │   │   │   ├── treedir.bmp
│   │   │   │   │   │   ├── vidaudio1.bmp
│   │   │   │   │   │   ├── vidaudio2.bmp
│   │   │   │   │   │   ├── videograb.cur
│   │   │   │   │   │   ├── videoscr1.bmp
│   │   │   │   │   │   └── videoscr2.bmp
│   │   │   │   │   ├── aboutdlg.h
│   │   │   │   │   ├── aexpltre.cpp
│   │   │   │   │   ├── aexpltre.h
│   │   │   │   │   ├── agentdial.cpp
│   │   │   │   │   ├── agentdial.rgs
│   │   │   │   │   ├── agentdialer.h
│   │   │   │   │   ├── avdialdoc.cpp
│   │   │   │   │   ├── avdialer.aps
│   │   │   │   │   ├── avdialer.cpp
│   │   │   │   │   ├── avdialer.h
│   │   │   │   │   ├── avdialer.rc
│   │   │   │   │   ├── avdialerdoc.h
│   │   │   │   │   ├── avdialervw.cpp
│   │   │   │   │   ├── avdialervw.h
│   │   │   │   │   ├── avgntify.rgs
│   │   │   │   │   ├── avlist.cpp
│   │   │   │   │   ├── avlist.h
│   │   │   │   │   ├── avnotify.cpp
│   │   │   │   │   ├── avnotify.h
│   │   │   │   │   ├── avnotify.rgs
│   │   │   │   │   ├── avtrace.h
│   │   │   │   │   ├── avtree.cpp
│   │   │   │   │   ├── avtree.h
│   │   │   │   │   ├── bitmenu.cpp
│   │   │   │   │   ├── bitmenu.h
│   │   │   │   │   ├── bmputil.cpp
│   │   │   │   │   ├── bmputil.h
│   │   │   │   │   ├── callctrlwnd.h
│   │   │   │   │   ├── callentlst.cpp
│   │   │   │   │   ├── callentlst.h
│   │   │   │   │   ├── callmgr.cpp
│   │   │   │   │   ├── callmgr.h
│   │   │   │   │   ├── callwnd.cpp
│   │   │   │   │   ├── callwnd.h
│   │   │   │   │   ├── cavwav.cpp
│   │   │   │   │   ├── cavwav.h
│   │   │   │   │   ├── cctrlfoc.cpp
│   │   │   │   │   ├── cctrlfoc.h
│   │   │   │   │   ├── cctrlwnd.cpp
│   │   │   │   │   ├── cnfroomwnd.cpp
│   │   │   │   │   ├── cnfservwnd.cpp
│   │   │   │   │   ├── common.ver
│   │   │   │   │   ├── confroomwnd.h
│   │   │   │   │   ├── confservwnd.h
│   │   │   │   │   ├── coolbar.cpp
│   │   │   │   │   ├── coolbar.h
│   │   │   │   │   ├── dialer.h
│   │   │   │   │   ├── dialer.manifest
│   │   │   │   │   ├── dialer.rgs
│   │   │   │   │   ├── dialer.ver
│   │   │   │   │   ├── dialerdlg.cpp
│   │   │   │   │   ├── dialerdlg.h
│   │   │   │   │   ├── dialreg.cpp
│   │   │   │   │   ├── dialreg.h
│   │   │   │   │   ├── dialsel.cpp
│   │   │   │   │   ├── dialsel.h
│   │   │   │   │   ├── dialtoolbar.h
│   │   │   │   │   ├── dialtoolbr.cpp
│   │   │   │   │   ├── dib.cpp
│   │   │   │   │   ├── dib.h
│   │   │   │   │   ├── dirasynch.cpp
│   │   │   │   │   ├── dirasynch.h
│   │   │   │   │   ├── dirdlgs.cpp
│   │   │   │   │   ├── dirdlgs.h
│   │   │   │   │   ├── directory.cpp
│   │   │   │   │   ├── directory.h
│   │   │   │   │   ├── dirwnd.cpp
│   │   │   │   │   ├── dirwnd.h
│   │   │   │   │   ├── ds.cpp
│   │   │   │   │   ├── ds.h
│   │   │   │   │   ├── explwnd.cpp
│   │   │   │   │   ├── explwnd.h
│   │   │   │   │   ├── fnduserdlg.cpp
│   │   │   │   │   ├── fnduserdlg.h
│   │   │   │   │   ├── helpmap.cpp
│   │   │   │   │   ├── idialer.idl
│   │   │   │   │   ├── ilslist.cpp
│   │   │   │   │   ├── ilslist.h
│   │   │   │   │   ├── mainexpwnd.cpp
│   │   │   │   │   ├── mainexpwnd.h
│   │   │   │   │   ├── mainfrm.cpp
│   │   │   │   │   ├── mainfrm.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msghook.cpp
│   │   │   │   │   ├── msghook.h
│   │   │   │   │   ├── mystdafx.cpp
│   │   │   │   │   ├── palhook.cpp
│   │   │   │   │   ├── palhook.h
│   │   │   │   │   ├── pergrplst.cpp
│   │   │   │   │   ├── pergrplst.h
│   │   │   │   │   ├── phonepad.cpp
│   │   │   │   │   ├── phonepad.h
│   │   │   │   │   ├── port.h
│   │   │   │   │   ├── previewwnd.cpp
│   │   │   │   │   ├── previewwnd.h
│   │   │   │   │   ├── queue.cpp
│   │   │   │   │   ├── queue.h
│   │   │   │   │   ├── resolver.cpp
│   │   │   │   │   ├── resolver.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.hm
│   │   │   │   │   ├── slidewindow.h
│   │   │   │   │   ├── sound.cpp
│   │   │   │   │   ├── sound.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── speeddlgs.cpp
│   │   │   │   │   ├── speeddlgs.h
│   │   │   │   │   ├── splitter.cpp
│   │   │   │   │   ├── splitter.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── toolbars.cpp
│   │   │   │   │   ├── toolbars.h
│   │   │   │   │   ├── trayicon.cpp
│   │   │   │   │   ├── trayicon.h
│   │   │   │   │   ├── usb.h
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   ├── util.h
│   │   │   │   │   ├── vcard.cpp
│   │   │   │   │   ├── vcard.h
│   │   │   │   │   ├── vcc.h
│   │   │   │   │   ├── vertbar.cpp
│   │   │   │   │   ├── vertbar.h
│   │   │   │   │   ├── videownd.cpp
│   │   │   │   │   ├── videownd.h
│   │   │   │   │   ├── vobject.h
│   │   │   │   │   ├── wabgrplist.cpp
│   │   │   │   │   ├── wabgrplist.h
│   │   │   │   │   ├── wabperlist.cpp
│   │   │   │   │   └── wabperlist.h
│   │   │   │   ├── avlib/
│   │   │   │   │   ├── app.c
│   │   │   │   │   ├── app.h
│   │   │   │   │   ├── arg.c
│   │   │   │   │   ├── arg.h
│   │   │   │   │   ├── array.c
│   │   │   │   │   ├── array.h
│   │   │   │   │   ├── bscroll.c
│   │   │   │   │   ├── bscroll.h
│   │   │   │   │   ├── calc.c
│   │   │   │   │   ├── calc.h
│   │   │   │   │   ├── date.c
│   │   │   │   │   ├── date.h
│   │   │   │   │   ├── dlg.c
│   │   │   │   │   ├── dlg.h
│   │   │   │   │   ├── escbutt.c
│   │   │   │   │   ├── escbutt.h
│   │   │   │   │   ├── file.c
│   │   │   │   │   ├── file.h
│   │   │   │   │   ├── garb.c
│   │   │   │   │   ├── garb.h
│   │   │   │   │   ├── gfx.c
│   │   │   │   │   ├── gfx.h
│   │   │   │   │   ├── help.c
│   │   │   │   │   ├── help.h
│   │   │   │   │   ├── icobutt.c
│   │   │   │   │   ├── icobutt.h
│   │   │   │   │   ├── ini.c
│   │   │   │   │   ├── ini.h
│   │   │   │   │   ├── intl.c
│   │   │   │   │   ├── intl.h
│   │   │   │   │   ├── jpeg.h
│   │   │   │   │   ├── list.c
│   │   │   │   │   ├── list.h
│   │   │   │   │   ├── loadlib.c
│   │   │   │   │   ├── loadlib.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.c
│   │   │   │   │   ├── mem.h
│   │   │   │   │   ├── nbox.c
│   │   │   │   │   ├── nbox.h
│   │   │   │   │   ├── paola.c
│   │   │   │   │   ├── queue.c
│   │   │   │   │   ├── queue.h
│   │   │   │   │   ├── res.c
│   │   │   │   │   ├── res.h
│   │   │   │   │   ├── roedit.c
│   │   │   │   │   ├── roedit.h
│   │   │   │   │   ├── sort.c
│   │   │   │   │   ├── sort.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── splash.c
│   │   │   │   │   ├── splash.h
│   │   │   │   │   ├── stack.c
│   │   │   │   │   ├── stack.h
│   │   │   │   │   ├── str.c
│   │   │   │   │   ├── str.h
│   │   │   │   │   ├── strbuf.c
│   │   │   │   │   ├── strbuf.h
│   │   │   │   │   ├── sys.c
│   │   │   │   │   ├── sys.h
│   │   │   │   │   ├── tim.c
│   │   │   │   │   ├── tim.h
│   │   │   │   │   ├── trace.c
│   │   │   │   │   ├── trace.h
│   │   │   │   │   ├── winlocal.h
│   │   │   │   │   ├── wnd.c
│   │   │   │   │   └── wnd.h
│   │   │   │   ├── avmeter/
│   │   │   │   │   ├── avmeter.def
│   │   │   │   │   ├── avmeter.ver
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tmeter.c
│   │   │   │   │   ├── tmeter.h
│   │   │   │   │   └── tmeter.rc
│   │   │   │   ├── avtapi/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── avgenntfy.rgs
│   │   │   │   │   │   ├── confdeta.bmp
│   │   │   │   │   │   ├── confjoin.ico
│   │   │   │   │   │   ├── confprop.ico
│   │   │   │   │   │   ├── confstate.bmp
│   │   │   │   │   │   ├── cpperm.ico
│   │   │   │   │   │   ├── crtree.bmp
│   │   │   │   │   │   ├── cstree.bmp
│   │   │   │   │   │   ├── dialer.ico
│   │   │   │   │   │   ├── disconnect.bmp
│   │   │   │   │   │   ├── encrypt.bmp
│   │   │   │   │   │   ├── genntfy.rgs
│   │   │   │   │   │   ├── media.bmp
│   │   │   │   │   │   ├── multimedia.ico
│   │   │   │   │   │   ├── pageterm.bin
│   │   │   │   │   │   ├── participant.rgs
│   │   │   │   │   │   ├── starttim.bmp
│   │   │   │   │   │   ├── stoptime.bmp
│   │   │   │   │   │   ├── telephon.ico
│   │   │   │   │   │   └── terminal.bmp
│   │   │   │   │   ├── avgenntfy.cpp
│   │   │   │   │   ├── avgenntfy.h
│   │   │   │   │   ├── avgenntfy.rgs
│   │   │   │   │   ├── avtapi.cpp
│   │   │   │   │   ├── avtapi.def
│   │   │   │   │   ├── avtapi.h
│   │   │   │   │   ├── avtapi.rgs
│   │   │   │   │   ├── avtapi.ver
│   │   │   │   │   ├── avtapicall.cpp
│   │   │   │   │   ├── avtapicall.h
│   │   │   │   │   ├── avtapicall.rgs
│   │   │   │   │   ├── avtapintfy.cpp
│   │   │   │   │   ├── avtapintfy.h
│   │   │   │   │   ├── avtapintfy.rgs
│   │   │   │   │   ├── cedetailsvw.h
│   │   │   │   │   ├── cedetailsvw.rgs
│   │   │   │   │   ├── cedetailvw.cpp
│   │   │   │   │   ├── cedetailvw.rgs
│   │   │   │   │   ├── cetreeview.cpp
│   │   │   │   │   ├── cetreeview.h
│   │   │   │   │   ├── cetreeview.rgs
│   │   │   │   │   ├── confdetail.cpp
│   │   │   │   │   ├── confdetails.h
│   │   │   │   │   ├── confexp.cpp
│   │   │   │   │   ├── confexp.h
│   │   │   │   │   ├── confexp.rgs
│   │   │   │   │   ├── confrmwnd.cpp
│   │   │   │   │   ├── confroom.cpp
│   │   │   │   │   ├── confroom.h
│   │   │   │   │   ├── confroom.rgs
│   │   │   │   │   ├── confroomwnd.h
│   │   │   │   │   ├── crmemwnd.cpp
│   │   │   │   │   ├── crmemwnd.h
│   │   │   │   │   ├── crtalkerwnd.h
│   │   │   │   │   ├── crtalkwnd.cpp
│   │   │   │   │   ├── crtreeview.cpp
│   │   │   │   │   ├── crtreeview.h
│   │   │   │   │   ├── crtreeview.rgs
│   │   │   │   │   ├── detailslist.h
│   │   │   │   │   ├── dialer.h
│   │   │   │   │   ├── dlgaddcsvr.cpp
│   │   │   │   │   ├── dlgaddcsvr.h
│   │   │   │   │   ├── dlgaddloc.cpp
│   │   │   │   │   ├── dlgaddloc.h
│   │   │   │   │   ├── dlgaddr.cpp
│   │   │   │   │   ├── dlgaddr.h
│   │   │   │   │   ├── dlgbase.cpp
│   │   │   │   │   ├── dlgbase.h
│   │   │   │   │   ├── dlgcall.cpp
│   │   │   │   │   ├── dlgcall.h
│   │   │   │   │   ├── dlgcrtalk.cpp
│   │   │   │   │   ├── dlgcrtalker.h
│   │   │   │   │   ├── dlgjoin.cpp
│   │   │   │   │   ├── dlgjoin.h
│   │   │   │   │   ├── enumsite.cpp
│   │   │   │   │   ├── enumsite.h
│   │   │   │   │   ├── errorinfo.cpp
│   │   │   │   │   ├── errorinfo.h
│   │   │   │   │   ├── expdtllist.cpp
│   │   │   │   │   ├── expdtllist.h
│   │   │   │   │   ├── exptreeview.h
│   │   │   │   │   ├── exptreevw.cpp
│   │   │   │   │   ├── genntfy.cpp
│   │   │   │   │   ├── genntfy.h
│   │   │   │   │   ├── genntfy.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mystdafx.cpp
│   │   │   │   │   ├── pageaddr.cpp
│   │   │   │   │   ├── pageaddr.rgs
│   │   │   │   │   ├── pageaddress.h
│   │   │   │   │   ├── pageterm.cpp
│   │   │   │   │   ├── pageterm.h
│   │   │   │   │   ├── pageterm.rgs
│   │   │   │   │   ├── particip.cpp
│   │   │   │   │   ├── particip.h
│   │   │   │   │   ├── participant.rgs
│   │   │   │   │   ├── pedtlsvw.cpp
│   │   │   │   │   ├── pedtlsvw.h
│   │   │   │   │   ├── persexp.cpp
│   │   │   │   │   ├── persexp.h
│   │   │   │   │   ├── petreeview.cpp
│   │   │   │   │   ├── petreeview.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── tapidialer.cpp
│   │   │   │   │   ├── tapidialer.def
│   │   │   │   │   ├── tapidialer.idl
│   │   │   │   │   ├── tapidialer.rc
│   │   │   │   │   ├── tapimodule.cpp
│   │   │   │   │   ├── tapimodule.h
│   │   │   │   │   ├── tapinotify.cpp
│   │   │   │   │   ├── tapinotify.h
│   │   │   │   │   ├── tapinotify.rgs
│   │   │   │   │   ├── threadans.cpp
│   │   │   │   │   ├── threadans.h
│   │   │   │   │   ├── threaddial.cpp
│   │   │   │   │   ├── threaddial.h
│   │   │   │   │   ├── threadds.cpp
│   │   │   │   │   ├── threadds.h
│   │   │   │   │   ├── threadpub.cpp
│   │   │   │   │   ├── threadpub.h
│   │   │   │   │   ├── threadrend.cpp
│   │   │   │   │   ├── threadrend.h
│   │   │   │   │   ├── videofeed.cpp
│   │   │   │   │   ├── videofeed.h
│   │   │   │   │   └── videofeed.rgs
│   │   │   │   ├── avwav/
│   │   │   │   │   ├── acm.c
│   │   │   │   │   ├── acm.h
│   │   │   │   │   ├── acmthunk.c
│   │   │   │   │   ├── acmthunk.h
│   │   │   │   │   ├── avwav.def
│   │   │   │   │   ├── avwav.rc
│   │   │   │   │   ├── avwav.ver
│   │   │   │   │   ├── awav.c
│   │   │   │   │   ├── awav.h
│   │   │   │   │   ├── dllmain.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mmio.c
│   │   │   │   │   ├── mmio.h
│   │   │   │   │   ├── mulaw.c
│   │   │   │   │   ├── mulaw.h
│   │   │   │   │   ├── pcm.c
│   │   │   │   │   ├── pcm.h
│   │   │   │   │   ├── propio.cpp
│   │   │   │   │   ├── propio.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sockio.c
│   │   │   │   │   ├── sockio.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── strmio.cpp
│   │   │   │   │   ├── strmio.h
│   │   │   │   │   ├── telthunk.c
│   │   │   │   │   ├── telthunk.h
│   │   │   │   │   ├── tsmthunk.c
│   │   │   │   │   ├── tsmthunk.h
│   │   │   │   │   ├── vox.c
│   │   │   │   │   ├── vox.h
│   │   │   │   │   ├── wav.c
│   │   │   │   │   ├── wav.h
│   │   │   │   │   ├── wavfmt.c
│   │   │   │   │   ├── wavfmt.h
│   │   │   │   │   ├── wavin.c
│   │   │   │   │   ├── wavin.h
│   │   │   │   │   ├── wavmixer.c
│   │   │   │   │   ├── wavmixer.h
│   │   │   │   │   ├── wavout.c
│   │   │   │   │   └── wavout.h
│   │   │   │   ├── confprop/
│   │   │   │   │   ├── confinfo.cpp
│   │   │   │   │   ├── confinfo.h
│   │   │   │   │   ├── confprop.cpp
│   │   │   │   │   ├── confprop.def
│   │   │   │   │   ├── confprop.h
│   │   │   │   │   ├── cpgen.cpp
│   │   │   │   │   ├── cpgen.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── objsec.cpp
│   │   │   │   │   ├── objsec.h
│   │   │   │   │   ├── res.h
│   │   │   │   │   ├── rndsec.cpp
│   │   │   │   │   ├── rndsec.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── winlocal.h
│   │   │   │   │   ├── wnd.cpp
│   │   │   │   │   └── wnd.h
│   │   │   │   ├── synchros/
│   │   │   │   │   ├── atomics.cpp
│   │   │   │   │   ├── atomics.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── transbmp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── transbmp.cpp
│   │   │   │   │   └── transbmp.h
│   │   │   │   └── dirs
│   │   │   ├── samples/
│   │   │   │   ├── ansmach/
│   │   │   │   │   ├── ansmach.rc
│   │   │   │   │   ├── callnot.cpp
│   │   │   │   │   ├── callnot.h
│   │   │   │   │   ├── incoming.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.sdk
│   │   │   │   │   ├── op1_16.avi
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── term.cpp
│   │   │   │   │   └── term.h
│   │   │   │   ├── incoming/
│   │   │   │   │   ├── callnot.cpp
│   │   │   │   │   ├── callnot.h
│   │   │   │   │   ├── incoming.cpp
│   │   │   │   │   ├── incoming.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.sdk
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── mstsample/
│   │   │   │   │   ├── tapirecv/
│   │   │   │   │   │   ├── avifilewriter.cpp
│   │   │   │   │   │   ├── avifilewriter.h
│   │   │   │   │   │   ├── common.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.sdk
│   │   │   │   │   │   ├── processing.cpp
│   │   │   │   │   │   ├── processing.h
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── tapirecv.cpp
│   │   │   │   │   │   ├── workerthread.cpp
│   │   │   │   │   │   └── workerthread.h
│   │   │   │   │   ├── tapisend/
│   │   │   │   │   │   ├── avifilereader.cpp
│   │   │   │   │   │   ├── avifilereader.h
│   │   │   │   │   │   ├── common.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.sdk
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── tapisend.cpp
│   │   │   │   │   └── dirs
│   │   │   │   ├── outgoing/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.sdk
│   │   │   │   │   ├── outgoing.cpp
│   │   │   │   │   ├── outgoing.rc
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── t3test/
│   │   │   │   ├── res/
│   │   │   │   │   ├── t3test.ico
│   │   │   │   │   └── t3test.rc2
│   │   │   │   ├── adds.cpp
│   │   │   │   ├── autoans.cpp
│   │   │   │   ├── autoans.h
│   │   │   │   ├── calldlg.cpp
│   │   │   │   ├── calldlg.h
│   │   │   │   ├── callnot.cpp
│   │   │   │   ├── callnot.h
│   │   │   │   ├── confdlg.cpp
│   │   │   │   ├── confdlg.h
│   │   │   │   ├── event.cpp
│   │   │   │   ├── externs.h
│   │   │   │   ├── gets.cpp
│   │   │   │   ├── ilsdlg.cpp
│   │   │   │   ├── ilsdlg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── menus.cpp
│   │   │   │   ├── rate.cpp
│   │   │   │   ├── rate.h
│   │   │   │   ├── release.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── servname.cpp
│   │   │   │   ├── servname.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── strings.h
│   │   │   │   ├── t3test.cpp
│   │   │   │   ├── t3test.h
│   │   │   │   ├── t3test.rc
│   │   │   │   ├── t3testd.cpp
│   │   │   │   ├── t3testd.h
│   │   │   │   └── updates.cpp
│   │   │   ├── t3testph/
│   │   │   │   ├── res/
│   │   │   │   │   ├── t3test.ico
│   │   │   │   │   └── t3test.rc2
│   │   │   │   ├── adds.cpp
│   │   │   │   ├── autoans.cpp
│   │   │   │   ├── autoans.h
│   │   │   │   ├── calldlg.cpp
│   │   │   │   ├── calldlg.h
│   │   │   │   ├── callnot.cpp
│   │   │   │   ├── callnot.h
│   │   │   │   ├── confdlg.cpp
│   │   │   │   ├── confdlg.h
│   │   │   │   ├── event.cpp
│   │   │   │   ├── externs.h
│   │   │   │   ├── gets.cpp
│   │   │   │   ├── ilsdlg.cpp
│   │   │   │   ├── ilsdlg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── menus.cpp
│   │   │   │   ├── rate.cpp
│   │   │   │   ├── rate.h
│   │   │   │   ├── release.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── servname.cpp
│   │   │   │   ├── servname.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── strings.h
│   │   │   │   ├── t3test.cpp
│   │   │   │   ├── t3test.h
│   │   │   │   ├── t3test.rc
│   │   │   │   ├── t3testd.cpp
│   │   │   │   ├── t3testd.h
│   │   │   │   └── updates.cpp
│   │   │   └── dirs
│   │   ├── cc/
│   │   │   ├── callcont/
│   │   │   │   ├── callcon2.c
│   │   │   │   ├── callcont.c
│   │   │   │   ├── callcont.def
│   │   │   │   ├── callcont.rc
│   │   │   │   ├── callman.c
│   │   │   │   ├── callman.h
│   │   │   │   ├── callman2.h
│   │   │   │   ├── ccmain.h
│   │   │   │   ├── cctest.log
│   │   │   │   ├── ccutils.c
│   │   │   │   ├── ccutils.h
│   │   │   │   ├── chanman.c
│   │   │   │   ├── chanman.h
│   │   │   │   ├── confman.c
│   │   │   │   ├── confman.h
│   │   │   │   ├── gkiman.c
│   │   │   │   ├── gkiman.h
│   │   │   │   ├── h245man.c
│   │   │   │   ├── h245man.h
│   │   │   │   ├── hangman.c
│   │   │   │   ├── hangman.h
│   │   │   │   ├── listman.c
│   │   │   │   ├── listman.h
│   │   │   │   ├── makefile
│   │   │   │   ├── q931man.c
│   │   │   │   ├── q931man.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── userman.c
│   │   │   │   └── userman.h
│   │   │   ├── h245/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── api.h
│   │   │   │   │   ├── api_debu.x
│   │   │   │   │   ├── api_util.x
│   │   │   │   │   ├── api_vers.h
│   │   │   │   │   ├── common.x
│   │   │   │   │   ├── flst
│   │   │   │   │   ├── fsmexpor.h
│   │   │   │   │   ├── h245com.h
│   │   │   │   │   ├── h245deb.x
│   │   │   │   │   ├── h245fsm.h
│   │   │   │   │   ├── h245init.x
│   │   │   │   │   ├── h245plog.h
│   │   │   │   │   ├── h245sys.h
│   │   │   │   │   ├── h245sys.x
│   │   │   │   │   ├── mlse.h
│   │   │   │   │   ├── mrse.h
│   │   │   │   │   ├── mstrslv.h
│   │   │   │   │   ├── muxentry.h
│   │   │   │   │   ├── openb.h
│   │   │   │   │   ├── openu.h
│   │   │   │   │   ├── pdu.x
│   │   │   │   │   ├── rmese.h
│   │   │   │   │   ├── rqstcls.h
│   │   │   │   │   ├── rtdse.h
│   │   │   │   │   ├── sendrcv.x
│   │   │   │   │   ├── sr_api.h
│   │   │   │   │   ├── termcap.h
│   │   │   │   │   └── vcs.cfg
│   │   │   │   ├── src/
│   │   │   │   │   ├── api_debu.c
│   │   │   │   │   ├── api_dwn.c
│   │   │   │   │   ├── api_up.c
│   │   │   │   │   ├── api_util.c
│   │   │   │   │   ├── fsm.c
│   │   │   │   │   ├── fsmapi.c
│   │   │   │   │   ├── fsminit.c
│   │   │   │   │   ├── h245.c
│   │   │   │   │   ├── h245.def
│   │   │   │   │   ├── h245.rc
│   │   │   │   │   ├── h245_sr.c
│   │   │   │   │   ├── h245asn.c
│   │   │   │   │   ├── h245deb.c
│   │   │   │   │   ├── h245init.c
│   │   │   │   │   ├── h245main.c
│   │   │   │   │   ├── h245recv.c
│   │   │   │   │   ├── h245send.c
│   │   │   │   │   ├── h245sys.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mlse.c
│   │   │   │   │   ├── mrse.c
│   │   │   │   │   ├── mstrslv.c
│   │   │   │   │   ├── muxentry.c
│   │   │   │   │   ├── openb.c
│   │   │   │   │   ├── openu.c
│   │   │   │   │   ├── pdu.c
│   │   │   │   │   ├── pduparse.c
│   │   │   │   │   ├── rmese.c
│   │   │   │   │   ├── rqstcls.c
│   │   │   │   │   ├── rtdse.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── termcap.c
│   │   │   │   └── dirs
│   │   │   ├── h245ws/
│   │   │   │   ├── h245ws.cpp
│   │   │   │   ├── h245ws.def
│   │   │   │   ├── h245ws.h
│   │   │   │   ├── h245ws.rc
│   │   │   │   ├── h245wsrx.cpp
│   │   │   │   ├── h245wstx.cpp
│   │   │   │   ├── hwsdebug.c
│   │   │   │   ├── hwsmain.c
│   │   │   │   ├── makefile
│   │   │   │   ├── queue.c
│   │   │   │   ├── queue.h
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── apimsm.h
│   │   │   │   ├── apimsp.h
│   │   │   │   ├── arscli.h
│   │   │   │   ├── audinfo.h
│   │   │   │   ├── autoreg.h
│   │   │   │   ├── coder.hpp
│   │   │   │   ├── core.h
│   │   │   │   ├── cpls.h
│   │   │   │   ├── cpucalc.h
│   │   │   │   ├── drclsid.h
│   │   │   │   ├── drerr.h
│   │   │   │   ├── fileio.h
│   │   │   │   ├── freelist.h
│   │   │   │   ├── gkerror.h
│   │   │   │   ├── gkicom.h
│   │   │   │   ├── gkierror.h
│   │   │   │   ├── gkiexp.h
│   │   │   │   ├── gkpdu.h
│   │   │   │   ├── htmlfltr.h
│   │   │   │   ├── interop.h
│   │   │   │   ├── ippm.h
│   │   │   │   ├── isdmcapi.h
│   │   │   │   ├── isrg.h
│   │   │   │   ├── isrg_org.h
│   │   │   │   ├── isubmit.h
│   │   │   │   ├── lh.h
│   │   │   │   ├── linkapi.h
│   │   │   │   ├── list.h
│   │   │   │   ├── ll.h
│   │   │   │   ├── mspbuffs.h
│   │   │   │   ├── port32.h
│   │   │   │   ├── ppmclsid.h
│   │   │   │   ├── ppmif.h
│   │   │   │   ├── q931.h
│   │   │   │   ├── q931pdu.h
│   │   │   │   ├── que.h
│   │   │   │   ├── rasplog.h
│   │   │   │   ├── reg.h
│   │   │   │   ├── rsx.h
│   │   │   │   ├── rtp.h
│   │   │   │   ├── rtpclass.h
│   │   │   │   ├── rtpmsp.h
│   │   │   │   ├── smtypes.h
│   │   │   │   ├── smuids.h
│   │   │   │   ├── strmspif.h
│   │   │   │   ├── tpkt.h
│   │   │   │   ├── tstable.h
│   │   │   │   ├── tstmsp.h
│   │   │   │   ├── vidinfo.h
│   │   │   │   ├── wscb.h
│   │   │   │   ├── wsw.h
│   │   │   │   └── yvals.h
│   │   │   ├── q931/
│   │   │   │   ├── common.h
│   │   │   │   ├── hcall.cpp
│   │   │   │   ├── hcall.h
│   │   │   │   ├── hlisten.c
│   │   │   │   ├── hlisten.h
│   │   │   │   ├── makefile
│   │   │   │   ├── protocol.h
│   │   │   │   ├── q931.c
│   │   │   │   ├── q931asn.c
│   │   │   │   ├── q931asn.h
│   │   │   │   ├── q931asn1.h
│   │   │   │   ├── q931pdu.c
│   │   │   │   ├── q931plog.h
│   │   │   │   ├── sources
│   │   │   │   ├── utils.c
│   │   │   │   └── utils.h
│   │   │   ├── cc.mk
│   │   │   └── dirs
│   │   ├── confmsp/
│   │   │   ├── common.h
│   │   │   ├── confaddr.cpp
│   │   │   ├── confaddr.h
│   │   │   ├── confaud.cpp
│   │   │   ├── confaud.h
│   │   │   ├── confcall.cpp
│   │   │   ├── confcall.h
│   │   │   ├── confmsp.cpp
│   │   │   ├── confmsp.def
│   │   │   ├── confmsp.idl
│   │   │   ├── confmsp.rc
│   │   │   ├── confmsp.rgs
│   │   │   ├── confpart.cpp
│   │   │   ├── confpart.h
│   │   │   ├── confstrm.cpp
│   │   │   ├── confstrm.h
│   │   │   ├── confutil.cpp
│   │   │   ├── confutil.h
│   │   │   ├── confvid.cpp
│   │   │   ├── confvid.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── stdafx.h
│   │   ├── conftsp/
│   │   │   ├── confdbg.cpp
│   │   │   ├── confdbg.h
│   │   │   ├── conftsp.cpp
│   │   │   ├── conftsp.h
│   │   │   ├── conftsp.rc
│   │   │   ├── ipconf.def
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── stdafx.h
│   │   ├── csamsp/
│   │   │   ├── common.h
│   │   │   ├── csaaddr.cpp
│   │   │   ├── csaaddr.h
│   │   │   ├── csacall.cpp
│   │   │   ├── csacall.h
│   │   │   ├── csamsp.cpp
│   │   │   ├── csamsp.def
│   │   │   ├── csamsp.idl
│   │   │   ├── csamsp.rc
│   │   │   ├── csamsp.rgs
│   │   │   ├── csastrm.cpp
│   │   │   ├── csastrm.h
│   │   │   ├── makefile
│   │   │   ├── propbag.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── stdafx.h
│   │   ├── filters/
│   │   │   ├── doc/
│   │   │   │   ├── microsoft tapi video capture filter.doc
│   │   │   │   ├── microsoft tapi video decoder filter.doc
│   │   │   │   ├── microsoft tapi video encoder filter.doc
│   │   │   │   ├── microsoft_tapi_rtp_new.doc
│   │   │   │   ├── review of netmeeting requirements.doc
│   │   │   │   └── tapi_audio_filters.doc
│   │   │   ├── dxmrtp/
│   │   │   │   ├── dxmrtp.cpp
│   │   │   │   ├── dxmrtp.rc
│   │   │   │   ├── dxmrtp.src
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── audtempl.h
│   │   │   │   ├── filterid.h
│   │   │   │   ├── rtphdr.h
│   │   │   │   ├── rtpinit.h
│   │   │   │   ├── rtptempl.h
│   │   │   │   ├── tpdbg.h
│   │   │   │   ├── tptrace.h
│   │   │   │   ├── vidctemp.h
│   │   │   │   └── viddtemp.h
│   │   │   ├── rtp/
│   │   │   │   ├── dsrtp/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── classes.h
│   │   │   │   │   │   ├── dsglob.h
│   │   │   │   │   │   └── dsrtpid.h
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── dsrtp.cpp
│   │   │   │   │   │   ├── dsrtp.def
│   │   │   │   │   │   ├── dsrtp.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── render.cpp
│   │   │   │   │   │   ├── rtpcom.cpp
│   │   │   │   │   │   ├── setmtype.cpp
│   │   │   │   │   │   ├── source.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── inc/
│   │   │   │   │   ├── gtypes.h
│   │   │   │   │   ├── lookup.h
│   │   │   │   │   ├── msrtpapi.h
│   │   │   │   │   ├── rtcpband.h
│   │   │   │   │   ├── rtcpdec.h
│   │   │   │   │   ├── rtcpint.h
│   │   │   │   │   ├── rtcprecv.h
│   │   │   │   │   ├── rtcpsdes.h
│   │   │   │   │   ├── rtcpsend.h
│   │   │   │   │   ├── rtcpthrd.h
│   │   │   │   │   ├── rtpaddr.h
│   │   │   │   │   ├── rtpchan.h
│   │   │   │   │   ├── rtpcrit.h
│   │   │   │   │   ├── rtpcrypt.h
│   │   │   │   │   ├── rtpdbg.h
│   │   │   │   │   ├── rtpdejit.h
│   │   │   │   │   ├── rtpdemux.h
│   │   │   │   │   ├── rtpdtmf.h
│   │   │   │   │   ├── rtperr.h
│   │   │   │   │   ├── rtpevent.h
│   │   │   │   │   ├── rtpfwrap.h
│   │   │   │   │   ├── rtpglob.h
│   │   │   │   │   ├── rtpglobs.h
│   │   │   │   │   ├── rtpheap.h
│   │   │   │   │   ├── rtpmask.h
│   │   │   │   │   ├── rtpmisc.h
│   │   │   │   │   ├── rtpncnt.h
│   │   │   │   │   ├── rtpph.h
│   │   │   │   │   ├── rtppinfo.h
│   │   │   │   │   ├── rtppt.h
│   │   │   │   │   ├── rtpqos.h
│   │   │   │   │   ├── rtpque.h
│   │   │   │   │   ├── rtprand.h
│   │   │   │   │   ├── rtprecv.h
│   │   │   │   │   ├── rtpred.h
│   │   │   │   │   ├── rtpreg.h
│   │   │   │   │   ├── rtprtp.h
│   │   │   │   │   ├── rtpsend.h
│   │   │   │   │   ├── rtpsess.h
│   │   │   │   │   ├── rtpstart.h
│   │   │   │   │   ├── rtpstats.h
│   │   │   │   │   ├── rtptags.h
│   │   │   │   │   ├── rtpthrd.h
│   │   │   │   │   ├── rtpuser.h
│   │   │   │   │   └── struct.h
│   │   │   │   ├── msrtp/
│   │   │   │   │   ├── dsapi/
│   │   │   │   │   │   ├── dsrtpapi.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── funcs/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtpaddr.c
│   │   │   │   │   │   ├── rtpcrypt.c
│   │   │   │   │   │   ├── rtpdejit.c
│   │   │   │   │   │   ├── rtpdemux.c
│   │   │   │   │   │   ├── rtpfwrap.c
│   │   │   │   │   │   ├── rtpglob.c
│   │   │   │   │   │   ├── rtpncnt.c
│   │   │   │   │   │   ├── rtpph.c
│   │   │   │   │   │   ├── rtppinfo.c
│   │   │   │   │   │   ├── rtpqos.c
│   │   │   │   │   │   ├── rtprand.c
│   │   │   │   │   │   ├── rtpred.c
│   │   │   │   │   │   ├── rtprtp.c
│   │   │   │   │   │   ├── rtpstats.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── glob/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtpglobs.c
│   │   │   │   │   │   ├── rtpsess.c
│   │   │   │   │   │   ├── rtpuser.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── misc/
│   │   │   │   │   │   ├── gtypes.c
│   │   │   │   │   │   ├── lookup.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtpcrit.c
│   │   │   │   │   │   ├── rtpdbg.c
│   │   │   │   │   │   ├── rtperr.c
│   │   │   │   │   │   ├── rtpevent.c
│   │   │   │   │   │   ├── rtpheap.c
│   │   │   │   │   │   ├── rtpmask.c
│   │   │   │   │   │   ├── rtpmisc.c
│   │   │   │   │   │   ├── rtpque.c
│   │   │   │   │   │   ├── rtpreg.c
│   │   │   │   │   │   ├── rtptags.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── msrtp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── msrtp.c
│   │   │   │   │   │   ├── msrtp.def
│   │   │   │   │   │   ├── msrtp.rc
│   │   │   │   │   │   ├── msrtpapi.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── rtcp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtcpdec.c
│   │   │   │   │   │   ├── rtcpint.c
│   │   │   │   │   │   ├── rtcprecv.c
│   │   │   │   │   │   ├── rtcpsdes.c
│   │   │   │   │   │   ├── rtcpsend.c
│   │   │   │   │   │   ├── rtcpthrd.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── rtp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtpchan.c
│   │   │   │   │   │   ├── rtpdtmf.c
│   │   │   │   │   │   ├── rtprecv.c
│   │   │   │   │   │   ├── rtpsend.c
│   │   │   │   │   │   ├── rtpstart.c
│   │   │   │   │   │   ├── rtpthrd.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── tools/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── common.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── common.h
│   │   │   │   │   │   ├── udprecv.h
│   │   │   │   │   │   └── udpsend.h
│   │   │   │   │   ├── udpecho/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── udpecho.c
│   │   │   │   │   ├── udprecv/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── udprecv.c
│   │   │   │   │   ├── udpsend/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── udpsend.c
│   │   │   │   │   ├── common.inc
│   │   │   │   │   └── dirs
│   │   │   │   ├── common.inc
│   │   │   │   ├── dirs
│   │   │   │   ├── options.default
│   │   │   │   ├── options.graphedt
│   │   │   │   └── options.inc
│   │   │   ├── utils/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tpdbg.c
│   │   │   │   └── tptrace.cpp
│   │   │   ├── video/
│   │   │   │   ├── inc/
│   │   │   │   │   └── h245vid.h
│   │   │   │   ├── tapivcap/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── procid.asm
│   │   │   │   │   │   └── seh.c
│   │   │   │   │   ├── vc50/
│   │   │   │   │   │   └── msviddrv.h
│   │   │   │   │   ├── basepin.cpp
│   │   │   │   │   ├── basepin.h
│   │   │   │   │   ├── bitrate.cpp
│   │   │   │   │   ├── camerac.cpp
│   │   │   │   │   ├── cameracp.cpp
│   │   │   │   │   ├── cameracp.h
│   │   │   │   │   ├── cameracs.cpp
│   │   │   │   │   ├── capture.cpp
│   │   │   │   │   ├── capture.h
│   │   │   │   │   ├── capturep.cpp
│   │   │   │   │   ├── capturep.h
│   │   │   │   │   ├── convert.cpp
│   │   │   │   │   ├── convert.h
│   │   │   │   │   ├── cpuc.cpp
│   │   │   │   │   ├── cpucp.cpp
│   │   │   │   │   ├── cpucp.h
│   │   │   │   │   ├── critsec.h
│   │   │   │   │   ├── dbgxtra.c
│   │   │   │   │   ├── dbgxtra.h
│   │   │   │   │   ├── devenum.cpp
│   │   │   │   │   ├── devenum.h
│   │   │   │   │   ├── device.cpp
│   │   │   │   │   ├── device.h
│   │   │   │   │   ├── devicep.cpp
│   │   │   │   │   ├── devicep.h
│   │   │   │   │   ├── devices.cpp
│   │   │   │   │   ├── devicev.cpp
│   │   │   │   │   ├── devicew.cpp
│   │   │   │   │   ├── formats.cpp
│   │   │   │   │   ├── formats.h
│   │   │   │   │   ├── fpsrate.cpp
│   │   │   │   │   ├── h245vidc.cpp
│   │   │   │   │   ├── h245vide.cpp
│   │   │   │   │   ├── h26xenc.cpp
│   │   │   │   │   ├── h26xenc.h
│   │   │   │   │   ├── ivideo32.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── netstatp.cpp
│   │   │   │   │   ├── netstatp.h
│   │   │   │   │   ├── netstats.cpp
│   │   │   │   │   ├── overlay.cpp
│   │   │   │   │   ├── overlay.h
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── preview.cpp
│   │   │   │   │   ├── preview.h
│   │   │   │   │   ├── previewp.cpp
│   │   │   │   │   ├── previewp.h
│   │   │   │   │   ├── procamp.cpp
│   │   │   │   │   ├── procampp.cpp
│   │   │   │   │   ├── procampp.h
│   │   │   │   │   ├── procutil.cpp
│   │   │   │   │   ├── procutil.h
│   │   │   │   │   ├── progref.cpp
│   │   │   │   │   ├── progrefp.cpp
│   │   │   │   │   ├── progrefp.h
│   │   │   │   │   ├── propedit.cpp
│   │   │   │   │   ├── propedit.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rtppd.cpp
│   │   │   │   │   ├── rtppd.h
│   │   │   │   │   ├── rtppdp.cpp
│   │   │   │   │   ├── rtppdp.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tapivcap.cpp
│   │   │   │   │   ├── tapivcap.def
│   │   │   │   │   ├── tapivcap.doc
│   │   │   │   │   ├── tapivcap.dsp
│   │   │   │   │   ├── tapivcap.h
│   │   │   │   │   ├── tapivcap.hlp
│   │   │   │   │   ├── tapivcap.rc
│   │   │   │   │   ├── thunk.c
│   │   │   │   │   ├── thunk.h
│   │   │   │   │   ├── vfwdlgs.cpp
│   │   │   │   │   ├── vidctrl.cpp
│   │   │   │   │   ├── video.c
│   │   │   │   │   ├── vidx.h
│   │   │   │   │   ├── wdmdlgs.cpp
│   │   │   │   │   ├── wdmdlgs.h
│   │   │   │   │   └── wrkrthd.cpp
│   │   │   │   ├── tapivdec/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── procid.asm
│   │   │   │   │   │   └── seh.c
│   │   │   │   │   ├── camerac.cpp
│   │   │   │   │   ├── cameracp.cpp
│   │   │   │   │   ├── cameracp.h
│   │   │   │   │   ├── formats.cpp
│   │   │   │   │   ├── formats.h
│   │   │   │   │   ├── h245comm.cpp
│   │   │   │   │   ├── h245vidc.cpp
│   │   │   │   │   ├── inpin.cpp
│   │   │   │   │   ├── inpin.h
│   │   │   │   │   ├── inpinp.cpp
│   │   │   │   │   ├── inpinp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── outpin.cpp
│   │   │   │   │   ├── outpin.h
│   │   │   │   │   ├── outpinp.cpp
│   │   │   │   │   ├── outpinp.h
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── procamp.cpp
│   │   │   │   │   ├── procampp.cpp
│   │   │   │   │   ├── procampp.h
│   │   │   │   │   ├── procutil.cpp
│   │   │   │   │   ├── procutil.h
│   │   │   │   │   ├── propedit.cpp
│   │   │   │   │   ├── propedit.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tapivdec.cpp
│   │   │   │   │   ├── tapivdec.def
│   │   │   │   │   ├── tapivdec.doc
│   │   │   │   │   ├── tapivdec.dsp
│   │   │   │   │   ├── tapivdec.dsw
│   │   │   │   │   ├── tapivdec.h
│   │   │   │   │   ├── tapivdec.hlp
│   │   │   │   │   └── tapivdec.rc
│   │   │   │   ├── dirs
│   │   │   │   ├── sources.inc
│   │   │   │   └── video.dsw
│   │   │   ├── dirs
│   │   │   └── filters.inc
│   │   ├── h323/
│   │   │   ├── asn/
│   │   │   │   ├── h225.asn
│   │   │   │   ├── h225asn.c
│   │   │   │   ├── h235.asn
│   │   │   │   ├── h245.asn
│   │   │   │   ├── h245asn.c
│   │   │   │   ├── h4503.asn
│   │   │   │   ├── h4503pp.c
│   │   │   │   ├── makefile
│   │   │   │   ├── rebuild.cmd
│   │   │   │   ├── rebuild.mak
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── cctostrm.h
│   │   │   │   ├── h225asn.h
│   │   │   │   ├── h245asn.h
│   │   │   │   ├── h323aud.h
│   │   │   │   ├── h323audt.h
│   │   │   │   ├── h323err.h
│   │   │   │   ├── h323strm.h
│   │   │   │   ├── h323term.h
│   │   │   │   ├── h323util.h
│   │   │   │   ├── h323vid.h
│   │   │   │   ├── h323vidt.h
│   │   │   │   ├── h4503pp.h
│   │   │   │   ├── icounter.h
│   │   │   │   ├── mspdebug.h
│   │   │   │   ├── stats.h
│   │   │   │   └── tspmspif.h
│   │   │   ├── test/
│   │   │   │   └── fdemo.htm
│   │   │   ├── tsp/
│   │   │   │   ├── address.cpp
│   │   │   │   ├── call.cpp
│   │   │   │   ├── call.h
│   │   │   │   ├── confcall.cpp
│   │   │   │   ├── config.cpp
│   │   │   │   ├── config.h
│   │   │   │   ├── dbgtsp.cmd
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── gk.ico
│   │   │   │   ├── globals.h
│   │   │   │   ├── h323.def
│   │   │   │   ├── h323.rc
│   │   │   │   ├── h323tsp.dsp
│   │   │   │   ├── io.cpp
│   │   │   │   ├── line.cpp
│   │   │   │   ├── line.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── media.cpp
│   │   │   │   ├── msdbgpid.cmd
│   │   │   │   ├── phone.ico
│   │   │   │   ├── provider.cpp
│   │   │   │   ├── proxy.ico
│   │   │   │   ├── q931obj.cpp
│   │   │   │   ├── q931obj.h
│   │   │   │   ├── q931pdu.cpp
│   │   │   │   ├── q931pdu.h
│   │   │   │   ├── ras.cpp
│   │   │   │   ├── ras.h
│   │   │   │   ├── rascall.cpp
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── tspicall.cpp
│   │   │   │   └── version.rc
│   │   │   ├── dirs
│   │   │   └── h323.dsw
│   │   ├── h323msp/
│   │   │   ├── common.h
│   │   │   ├── h323addr.cpp
│   │   │   ├── h323addr.h
│   │   │   ├── h323aud.cpp
│   │   │   ├── h323aud.h
│   │   │   ├── h323call.cpp
│   │   │   ├── h323call.h
│   │   │   ├── h323msp.cpp
│   │   │   ├── h323msp.def
│   │   │   ├── h323msp.idl
│   │   │   ├── h323msp.rc
│   │   │   ├── h323msp.rgs
│   │   │   ├── h323strm.cpp
│   │   │   ├── h323strm.h
│   │   │   ├── h323util.cpp
│   │   │   ├── h323util.h
│   │   │   ├── h323vid.cpp
│   │   │   ├── h323vid.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── stdafx.h
│   │   ├── h323tsp/
│   │   │   ├── address.c
│   │   │   ├── call.c
│   │   │   ├── call.h
│   │   │   ├── callback.c
│   │   │   ├── callback.h
│   │   │   ├── channel.c
│   │   │   ├── channel.h
│   │   │   ├── confcall.c
│   │   │   ├── config.c
│   │   │   ├── config.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── globals.h
│   │   │   ├── h323.c
│   │   │   ├── h323.def
│   │   │   ├── h323.rc
│   │   │   ├── h323tsp.h
│   │   │   ├── line.c
│   │   │   ├── line.h
│   │   │   ├── makefile
│   │   │   ├── media.c
│   │   │   ├── mem.c
│   │   │   ├── mem.h
│   │   │   ├── phone.ico
│   │   │   ├── provider.c
│   │   │   ├── provider.h
│   │   │   ├── proxy.ico
│   │   │   ├── registry.c
│   │   │   ├── registry.h
│   │   │   ├── sources
│   │   │   ├── termcaps.c
│   │   │   ├── termcaps.h
│   │   │   ├── version.c
│   │   │   └── version.h
│   │   ├── hidtsp/
│   │   │   ├── phonemgr/
│   │   │   │   ├── dialtone.wav
│   │   │   │   ├── dtmf0.wav
│   │   │   │   ├── dtmf1.wav
│   │   │   │   ├── dtmf2.wav
│   │   │   │   ├── dtmf3.wav
│   │   │   │   ├── dtmf4.wav
│   │   │   │   ├── dtmf5.wav
│   │   │   │   ├── dtmf6.wav
│   │   │   │   ├── dtmf7.wav
│   │   │   │   ├── dtmf8.wav
│   │   │   │   ├── dtmf9.wav
│   │   │   │   ├── dtmfa.wav
│   │   │   │   ├── dtmfb.wav
│   │   │   │   ├── dtmfc.wav
│   │   │   │   ├── dtmfd.wav
│   │   │   │   ├── dtmfpound.wav
│   │   │   │   ├── dtmfstar.wav
│   │   │   │   ├── icon1.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── phonemgr.cpp
│   │   │   │   ├── phonemgr.h
│   │   │   │   ├── phonemgr.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── tones.cpp
│   │   │   │   ├── tones.h
│   │   │   │   ├── wxutil.cpp
│   │   │   │   └── wxutil.h
│   │   │   ├── audio.cpp
│   │   │   ├── audio.h
│   │   │   ├── hid.h
│   │   │   ├── hidphone.c
│   │   │   ├── hidphone.def
│   │   │   ├── hidphone.h
│   │   │   ├── hidphone.rc
│   │   │   ├── makefile
│   │   │   ├── mylog.c
│   │   │   ├── mylog.h
│   │   │   ├── mymem.c
│   │   │   ├── mymem.h
│   │   │   ├── pnp.c
│   │   │   ├── readme.txt
│   │   │   ├── report.c
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── apierror.h
│   │   │   ├── av_asn1.h
│   │   │   ├── blberr.h
│   │   │   ├── callcont.h
│   │   │   ├── ccerror.h
│   │   │   ├── filerecordingterminal.h
│   │   │   ├── formats.h
│   │   │   ├── fpbridge.h
│   │   │   ├── fpterm.h
│   │   │   ├── frecording.rc
│   │   │   ├── frecording.rgs
│   │   │   ├── h245.h
│   │   │   ├── h245api.h
│   │   │   ├── h245asn1.h
│   │   │   ├── h26xinc.h
│   │   │   ├── h323pdu.h
│   │   │   ├── incommon.h
│   │   │   ├── multitrackterminal.h
│   │   │   ├── objectsafeimpl.h
│   │   │   ├── objectwithsite.h
│   │   │   ├── promptedobjectsafety.h
│   │   │   ├── rend.txt
│   │   │   ├── rendp.h
│   │   │   ├── rtppktd.h
│   │   │   ├── scrpscrtdlg.h
│   │   │   ├── sdp.h
│   │   │   ├── sdpadtex.h
│   │   │   ├── sdpatt.h
│   │   │   ├── sdpbstrl.h
│   │   │   ├── sdpbw.h
│   │   │   ├── sdpcommo.h
│   │   │   ├── sdpconn.h
│   │   │   ├── sdpcset.h
│   │   │   ├── sdpcstrl.h
│   │   │   ├── sdpdef.h
│   │   │   ├── sdpenc.h
│   │   │   ├── sdpfld.h
│   │   │   ├── sdpgen.h
│   │   │   ├── sdpmedia.h
│   │   │   ├── sdporigi.h
│   │   │   ├── sdpsadj.h
│   │   │   ├── sdpsadt.h
│   │   │   ├── sdpsarr.h
│   │   │   ├── sdpsatt.h
│   │   │   ├── sdpsobst.h
│   │   │   ├── sdpstp.h
│   │   │   ├── sdpsuit.h
│   │   │   ├── sdptime.h
│   │   │   ├── sdpval.h
│   │   │   ├── sdpver.h
│   │   │   ├── tapi.txt
│   │   │   ├── tapih26x.h
│   │   │   ├── tm.h
│   │   │   └── tstorageunitavi.rgs
│   │   ├── ipconf/
│   │   │   ├── bridge/
│   │   │   │   ├── bridgetm/
│   │   │   │   │   ├── bgaudio.cpp
│   │   │   │   │   ├── bgaudio.h
│   │   │   │   │   ├── bgbase.cpp
│   │   │   │   │   ├── bgbase.h
│   │   │   │   │   ├── bgdebug.cpp
│   │   │   │   │   ├── bgdebug.h
│   │   │   │   │   ├── bgvideo.cpp
│   │   │   │   │   ├── bgvideo.h
│   │   │   │   │   ├── bridge.aps
│   │   │   │   │   ├── bridge.cpp
│   │   │   │   │   ├── bridge.def
│   │   │   │   │   ├── bridge.rc
│   │   │   │   │   ├── bridge.tlb
│   │   │   │   │   ├── bridgetm.cpp
│   │   │   │   │   ├── bridgetm.h
│   │   │   │   │   ├── confbridge.cpp
│   │   │   │   │   ├── confbridge.h
│   │   │   │   │   ├── confbridge.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── inc/
│   │   │   │   │   └── bridge.h
│   │   │   │   ├── test/
│   │   │   │   │   ├── bgcall.cpp
│   │   │   │   │   ├── bridge.cpp
│   │   │   │   │   ├── event.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── work.cpp
│   │   │   │   │   ├── work.h
│   │   │   │   │   └── work.rc
│   │   │   │   └── test2/
│   │   │   │       ├── addconf.bat
│   │   │   │       ├── bgapp.cpp
│   │   │   │       ├── bgapp.h
│   │   │   │       ├── bgdebug.cpp
│   │   │   │       ├── bgdebug.h
│   │   │   │       ├── bgevent.cpp
│   │   │   │       ├── bgevent.h
│   │   │   │       ├── bgitem.cpp
│   │   │   │       ├── bgitem.h
│   │   │   │       ├── blob.txt
│   │   │   │       ├── makefile
│   │   │   │       ├── resource.h
│   │   │   │       ├── sources
│   │   │   │       ├── stdafx.h
│   │   │   │       ├── work.cpp
│   │   │   │       └── work.rc
│   │   │   ├── inc/
│   │   │   │   └── confpdu.h
│   │   │   ├── msp/
│   │   │   │   ├── confaddr.cpp
│   │   │   │   ├── confaddr.h
│   │   │   │   ├── confaud.cpp
│   │   │   │   ├── confaud.h
│   │   │   │   ├── confaudt.cpp
│   │   │   │   ├── confaudt.h
│   │   │   │   ├── confcall.cpp
│   │   │   │   ├── confcall.h
│   │   │   │   ├── confmsp.cpp
│   │   │   │   ├── confmsp.def
│   │   │   │   ├── confmsp.idl
│   │   │   │   ├── confmsp.rc
│   │   │   │   ├── confmsp.rgs
│   │   │   │   ├── confpart.cpp
│   │   │   │   ├── confpart.h
│   │   │   │   ├── confstrm.cpp
│   │   │   │   ├── confstrm.h
│   │   │   │   ├── confterm.cpp
│   │   │   │   ├── confterm.h
│   │   │   │   ├── confutil.cpp
│   │   │   │   ├── confutil.h
│   │   │   │   ├── confvid.cpp
│   │   │   │   ├── confvid.h
│   │   │   │   ├── confvidt.cpp
│   │   │   │   ├── confvidt.h
│   │   │   │   ├── makefile
│   │   │   │   ├── msp.dsp
│   │   │   │   ├── qccall.cpp
│   │   │   │   ├── qcinner.h
│   │   │   │   ├── qcobj.h
│   │   │   │   ├── qcstream.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   ├── test/
│   │   │   │   └── t3out/
│   │   │   │       ├── audrecp.cpp
│   │   │   │       ├── audrecp.h
│   │   │   │       ├── cameracp.cpp
│   │   │   │       ├── cameracp.h
│   │   │   │       ├── capturep.cpp
│   │   │   │       ├── capturep.h
│   │   │   │       ├── makefile
│   │   │   │       ├── networkp.cpp
│   │   │   │       ├── networkp.h
│   │   │   │       ├── outgoing.cpp
│   │   │   │       ├── outgoing.rc
│   │   │   │       ├── precomp.h
│   │   │   │       ├── procampp.cpp
│   │   │   │       ├── procampp.h
│   │   │   │       ├── propedit.cpp
│   │   │   │       ├── propedit.h
│   │   │   │       ├── resource.h
│   │   │   │       ├── sources
│   │   │   │       ├── systemp.cpp
│   │   │   │       ├── systemp.h
│   │   │   │       ├── t3out.dsp
│   │   │   │       ├── vdevicep.cpp
│   │   │   │       └── vdevicep.h
│   │   │   ├── tsp/
│   │   │   │   ├── confdbg.cpp
│   │   │   │   ├── confdbg.h
│   │   │   │   ├── conftsp.cpp
│   │   │   │   ├── conftsp.h
│   │   │   │   ├── conftsp.rc
│   │   │   │   ├── ipconf.def
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   ├── dirs
│   │   │   └── ipconf.dsw
│   │   ├── mdhcp/
│   │   │   ├── cmdhcp.cpp
│   │   │   ├── cmdhcp.h
│   │   │   ├── collect.h
│   │   │   ├── lease.cpp
│   │   │   ├── lease.h
│   │   │   ├── local.cpp
│   │   │   ├── local.h
│   │   │   ├── makefile
│   │   │   ├── mdhcp.cpp
│   │   │   ├── mdhcp.def
│   │   │   ├── mdhcp.rc
│   │   │   ├── mdhcp.rgs
│   │   │   ├── mdhcpnew.rc
│   │   │   ├── objsf.cpp
│   │   │   ├── objsf.h
│   │   │   ├── resource.h
│   │   │   ├── scope.cpp
│   │   │   ├── scope.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── mspbase/
│   │   │   ├── dtevntsk.cpp
│   │   │   ├── makefile
│   │   │   ├── mspaddr.cpp
│   │   │   ├── mspcall.cpp
│   │   │   ├── msplog.cpp
│   │   │   ├── mspstrm.cpp
│   │   │   ├── mspterm.cpp
│   │   │   ├── mspthrd.cpp
│   │   │   ├── msptrmac.cpp
│   │   │   ├── msptrmar.cpp
│   │   │   ├── msptrmvc.cpp
│   │   │   ├── msputils.cpp
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── parser/
│   │   │   ├── makefile
│   │   │   ├── sdp.cpp
│   │   │   ├── sdpadtex.cpp
│   │   │   ├── sdpatt.cpp
│   │   │   ├── sdpbstrl.cpp
│   │   │   ├── sdpbw.cpp
│   │   │   ├── sdpconn.cpp
│   │   │   ├── sdpcstrl.cpp
│   │   │   ├── sdpemail.h
│   │   │   ├── sdpenc.cpp
│   │   │   ├── sdpfld.cpp
│   │   │   ├── sdpgen.cpp
│   │   │   ├── sdpltran.cpp
│   │   │   ├── sdpltran.h
│   │   │   ├── sdpmedia.cpp
│   │   │   ├── sdporigi.cpp
│   │   │   ├── sdpparse.def
│   │   │   ├── sdpparse.rc
│   │   │   ├── sdppch.h
│   │   │   ├── sdpsadj.cpp
│   │   │   ├── sdpsadt.cpp
│   │   │   ├── sdpsarr.cpp
│   │   │   ├── sdpsatt.cpp
│   │   │   ├── sdpsobst.cpp
│   │   │   ├── sdpstp.cpp
│   │   │   ├── sdpstran.h
│   │   │   ├── sdptime.cpp
│   │   │   ├── sdpval.cpp
│   │   │   ├── sdpver.cpp
│   │   │   └── sources
│   │   ├── rcamsp/
│   │   │   ├── common.h
│   │   │   ├── makefile
│   │   │   ├── propbag.h
│   │   │   ├── rcaaddr.cpp
│   │   │   ├── rcaaddr.h
│   │   │   ├── rcacall.cpp
│   │   │   ├── rcacall.h
│   │   │   ├── rcamsp.cpp
│   │   │   ├── rcamsp.def
│   │   │   ├── rcamsp.idl
│   │   │   ├── rcamsp.rc
│   │   │   ├── rcamsp.rgs
│   │   │   ├── rcastrm.cpp
│   │   │   ├── rcastrm.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   └── stdafx.h
│   │   ├── rend/
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── makefile
│   │   │   ├── rend.cpp
│   │   │   ├── rend.def
│   │   │   ├── rend.rc
│   │   │   ├── rend.rgs
│   │   │   ├── rendnew.rc
│   │   │   ├── resource.h
│   │   │   ├── rndcnf.cpp
│   │   │   ├── rndcnf.h
│   │   │   ├── rndcoll.h
│   │   │   ├── rndcommc.h
│   │   │   ├── rnddo.cpp
│   │   │   ├── rnddo.h
│   │   │   ├── rndils.cpp
│   │   │   ├── rndils.h
│   │   │   ├── rndilslk.cpp
│   │   │   ├── rndldap.cpp
│   │   │   ├── rndldap.h
│   │   │   ├── rndndnc.cpp
│   │   │   ├── rndndnc.h
│   │   │   ├── rndnt.cpp
│   │   │   ├── rndnt.h
│   │   │   ├── rndobjsf.cpp
│   │   │   ├── rndobjsf.h
│   │   │   ├── rndreg.cpp
│   │   │   ├── rndreg.h
│   │   │   ├── rndrend.cpp
│   │   │   ├── rndrend.h
│   │   │   ├── rndsec.cpp
│   │   │   ├── rndsec.h
│   │   │   ├── rnduser.cpp
│   │   │   ├── rnduser.h
│   │   │   ├── rndutil.cpp
│   │   │   ├── rndutil.h
│   │   │   ├── sources
│   │   │   ├── stdafx.h
│   │   │   ├── thread.cpp
│   │   │   └── thread.h
│   │   ├── sdpblb/
│   │   │   ├── addrgen.cpp
│   │   │   ├── addrgen.h
│   │   │   ├── blbatt.cpp
│   │   │   ├── blbatt.h
│   │   │   ├── blbcoen.h
│   │   │   ├── blbconf.rgs
│   │   │   ├── blbconn.cpp
│   │   │   ├── blbconn.h
│   │   │   ├── blbdbg.cpp
│   │   │   ├── blbdbg.h
│   │   │   ├── blbgen.h
│   │   │   ├── blbmeco.h
│   │   │   ├── blbmedia.cpp
│   │   │   ├── blbmedia.h
│   │   │   ├── blbreg.cpp
│   │   │   ├── blbreg.h
│   │   │   ├── blbsdp.cpp
│   │   │   ├── blbsdp.h
│   │   │   ├── blbtico.cpp
│   │   │   ├── blbtico.h
│   │   │   ├── blbtime.cpp
│   │   │   ├── blbtime.h
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sdpblb.cpp
│   │   │   ├── sdpblb.def
│   │   │   ├── sdpblb.rc
│   │   │   ├── sdpblb2.rc
│   │   │   ├── sdpblob.cpp
│   │   │   ├── sdpblob.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── tapi3/
│   │   │   ├── sounds/
│   │   │   │   ├── busy.wav
│   │   │   │   ├── dialtone.wav
│   │   │   │   ├── dtmf0.wav
│   │   │   │   ├── dtmf1.wav
│   │   │   │   ├── dtmf2.wav
│   │   │   │   ├── dtmf3.wav
│   │   │   │   ├── dtmf4.wav
│   │   │   │   ├── dtmf5.wav
│   │   │   │   ├── dtmf6.wav
│   │   │   │   ├── dtmf7.wav
│   │   │   │   ├── dtmf8.wav
│   │   │   │   ├── dtmf9.wav
│   │   │   │   ├── dtmfa.wav
│   │   │   │   ├── dtmfb.wav
│   │   │   │   ├── dtmfc.wav
│   │   │   │   ├── dtmfd.wav
│   │   │   │   ├── dtmfpound.wav
│   │   │   │   ├── dtmfstar.wav
│   │   │   │   ├── error.wav
│   │   │   │   ├── extdialtone.wav
│   │   │   │   ├── ringback.wav
│   │   │   │   └── ringin.wav
│   │   │   ├── acdgroup.cpp
│   │   │   ├── acdgroup.h
│   │   │   ├── address.cpp
│   │   │   ├── address.h
│   │   │   ├── agent.cpp
│   │   │   ├── agent.h
│   │   │   ├── agenthand.cpp
│   │   │   ├── agenthand.h
│   │   │   ├── agentsess.cpp
│   │   │   ├── agentsess.h
│   │   │   ├── call.cpp
│   │   │   ├── call.h
│   │   │   ├── callcent.cpp
│   │   │   ├── callcent.h
│   │   │   ├── callevnt.cpp
│   │   │   ├── callevnt.h
│   │   │   ├── callhub.cpp
│   │   │   ├── callhub.h
│   │   │   ├── callint.cpp
│   │   │   ├── card.h
│   │   │   ├── client.cpp
│   │   │   ├── common.h
│   │   │   ├── connect.cpp
│   │   │   ├── connect.h
│   │   │   ├── debug.h
│   │   │   ├── dispmap.cpp
│   │   │   ├── dispmap.h
│   │   │   ├── dispmap.rgs
│   │   │   ├── enum.h
│   │   │   ├── hash.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mediaobj.cpp
│   │   │   ├── objectsafeimpl.cpp
│   │   │   ├── objectwithsite.cpp
│   │   │   ├── phone.cpp
│   │   │   ├── phone.h
│   │   │   ├── phonemsp.cpp
│   │   │   ├── phonemsp.h
│   │   │   ├── private.h
│   │   │   ├── priviids.h
│   │   │   ├── privobj.cpp
│   │   │   ├── privobj.h
│   │   │   ├── queue.cpp
│   │   │   ├── queue.h
│   │   │   ├── request.cpp
│   │   │   ├── request.h
│   │   │   ├── request.rgs
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── stream.cpp
│   │   │   ├── stream.h
│   │   │   ├── t3.rc
│   │   │   ├── tapi.rgs
│   │   │   ├── tapi3.cpp
│   │   │   ├── tapi3.def
│   │   │   ├── tapi3.rc
│   │   │   ├── tapi3p.h
│   │   │   ├── tapibase.h
│   │   │   ├── tapiobj.cpp
│   │   │   ├── tapiobj.h
│   │   │   ├── tapiobjectsafety.h
│   │   │   ├── termevnt.cpp
│   │   │   ├── termevnt.h
│   │   │   ├── terminal.cpp
│   │   │   ├── terminal.h
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── waves.cpp
│   │   │   └── waves.h
│   │   ├── terminals/
│   │   │   ├── fplayback/
│   │   │   │   ├── fpfilter.cpp
│   │   │   │   ├── fpfilter.h
│   │   │   │   ├── fppin.cpp
│   │   │   │   ├── fppin.h
│   │   │   │   ├── fppriv.h
│   │   │   │   ├── fpterm.cpp
│   │   │   │   ├── fptrack.cpp
│   │   │   │   ├── fptrack.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── frecord/
│   │   │   │   ├── filerecordingterminal.cpp
│   │   │   │   ├── guids.h
│   │   │   │   ├── makefile
│   │   │   │   ├── recordingtrackterminal.cpp
│   │   │   │   ├── recordingtrackterminal.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── multitrack/
│   │   │   │   ├── makefile
│   │   │   │   ├── multitrackterminal.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── storage/
│   │   │   │   ├── formats.cpp
│   │   │   │   ├── fpunit.cpp
│   │   │   │   ├── fpunit.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pbfilter.cpp
│   │   │   │   ├── pbfilter.h
│   │   │   │   ├── recordunit.cpp
│   │   │   │   ├── recordunit.h
│   │   │   │   ├── rendpinfilter.cpp
│   │   │   │   ├── rendpinfilter.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sourcepinfilter.cpp
│   │   │   │   ├── sourcepinfilter.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── storagefactory.cpp
│   │   │   └── dirs
│   │   ├── termmgr/
│   │   │   ├── allterm.h
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── fplayback.rgs
│   │   │   ├── makefile
│   │   │   ├── manager.cpp
│   │   │   ├── manager.h
│   │   │   ├── manager.rc
│   │   │   ├── manager.rgs
│   │   │   ├── medpump.cpp
│   │   │   ├── medpump.h
│   │   │   ├── meterf.cpp
│   │   │   ├── meterf.h
│   │   │   ├── mtenum.cpp
│   │   │   ├── mtenum.h
│   │   │   ├── newmes.cpp
│   │   │   ├── newmes.h
│   │   │   ├── newmes.rgs
│   │   │   ├── ptreg.cpp
│   │   │   ├── ptreg.h
│   │   │   ├── ptrterm.rgs
│   │   │   ├── ptrtermc.rgs
│   │   │   ├── ptutil.cpp
│   │   │   ├── ptutil.h
│   │   │   ├── resource.h
│   │   │   ├── sample.cpp
│   │   │   ├── sample.h
│   │   │   ├── sources
│   │   │   ├── stdafx.h
│   │   │   ├── stream.cpp
│   │   │   ├── stream.h
│   │   │   ├── termmgr.cpp
│   │   │   ├── termmgr.def
│   │   │   ├── termmgr.rc
│   │   │   ├── timerq.cpp
│   │   │   ├── timerq.h
│   │   │   ├── tmutils.cpp
│   │   │   ├── tmutils.h
│   │   │   ├── tmvidrnd.cpp
│   │   │   ├── tmvidrnd.h
│   │   │   └── tmvidrnd.rgs
│   │   ├── wavemsp/
│   │   │   ├── common.h
│   │   │   ├── makefile
│   │   │   ├── propbag.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.h
│   │   │   ├── waveaddr.cpp
│   │   │   ├── waveaddr.h
│   │   │   ├── wavecall.cpp
│   │   │   ├── wavecall.h
│   │   │   ├── wavemsp.cpp
│   │   │   ├── wavemsp.def
│   │   │   ├── wavemsp.idl
│   │   │   ├── wavemsp.rc
│   │   │   ├── wavemsp.rgs
│   │   │   ├── wavestrm.cpp
│   │   │   └── wavestrm.h
│   │   └── dirs
│   ├── sp/
│   │   ├── atsp32/
│   │   │   ├── atsp.c
│   │   │   ├── atsp.h
│   │   │   ├── atsp.rc
│   │   │   ├── atsp32.def
│   │   │   ├── dialogs.dlg
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── esp/
│   │   │   ├── exe/
│   │   │   │   ├── esp.ico
│   │   │   │   ├── espexe.c
│   │   │   │   ├── espexe.def
│   │   │   │   ├── espexe.h
│   │   │   │   ├── espexe.rc
│   │   │   │   ├── espidl_c_stub.c
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── espidl.acf
│   │   │   │   ├── espidl.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── tsp/
│   │   │   │   ├── devspec.h
│   │   │   │   ├── esp.c
│   │   │   │   ├── esp.h
│   │   │   │   ├── esp.rc
│   │   │   │   ├── esp32.def
│   │   │   │   ├── espidl_s_stub.c
│   │   │   │   ├── intrface.h
│   │   │   │   ├── line.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── phone.ico
│   │   │   │   ├── sources
│   │   │   │   ├── vars.c
│   │   │   │   └── vars.h
│   │   │   ├── ui/
│   │   │   │   ├── espui.c
│   │   │   │   ├── espui.def
│   │   │   │   ├── espui.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── kmddsp/
│   │   │   ├── allocatr.c
│   │   │   ├── devlist.c
│   │   │   ├── kmddsp.c
│   │   │   ├── kmddsp.def
│   │   │   ├── kmddsp.h
│   │   │   ├── kmddsp.rc
│   │   │   ├── makefile
│   │   │   ├── mapper.c
│   │   │   └── sources
│   │   ├── ndptsp/
│   │   │   ├── tsp/
│   │   │   │   ├── allocatr.c
│   │   │   │   ├── devlist.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mapper.c
│   │   │   │   ├── ndptsp.c
│   │   │   │   ├── ndptsp.def
│   │   │   │   ├── ndptsp.h
│   │   │   │   ├── ndptsp.rc
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── remotesp/
│   │   │   ├── dialogs.dlg
│   │   │   ├── dslookup.cpp
│   │   │   ├── dslookup.h
│   │   │   ├── imperson.c
│   │   │   ├── imperson.h
│   │   │   ├── line.ico
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── phone.ico
│   │   │   ├── remotesp.c
│   │   │   ├── remotesp.def
│   │   │   ├── remotesp.h
│   │   │   ├── remotesp.ico
│   │   │   ├── remotesp.rc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── utils.cpp
│   │   │   └── utils.h
│   │   ├── dirs
│   │   └── makefile
│   ├── tapihndl/
│   │   ├── makefile
│   │   ├── sources
│   │   └── tapihndl.c
│   ├── tapiui/
│   │   ├── buttons.bmp
│   │   ├── callcard.ico
│   │   ├── ccard1.ico
│   │   ├── client.rc
│   │   ├── cplresource.rc
│   │   ├── dial&mod.ico
│   │   ├── general.h
│   │   ├── general.rc
│   │   ├── loc.bmp
│   │   ├── location.ico
│   │   ├── makefile
│   │   ├── net09a.ico
│   │   ├── phone03.ico
│   │   ├── secure_q.ico
│   │   ├── sources
│   │   ├── tapierr.mc
│   │   ├── tapini.rc
│   │   ├── tapiui.def
│   │   └── wizard.bmp
│   ├── thunk/
│   │   ├── libw.lib
│   │   ├── locsimp.bmp
│   │   ├── makefil0
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── sources
│   │   ├── tapi.def
│   │   ├── tapi.rc
│   │   ├── thunk.c
│   │   ├── thunk.h
│   │   ├── w32sut16.lib
│   │   └── windows.h
│   ├── tregupr2/
│   │   ├── crypt.c
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── makefile
│   │   ├── sources
│   │   └── tregupr2.c
│   └── dirs
├── tcpip/
│   ├── apis/
│   │   ├── icmp/
│   │   │   ├── icmp.def
│   │   │   ├── icmp.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── iphlpapi/
│   │   │   ├── dll/
│   │   │   │   ├── add2stra.c
│   │   │   │   ├── add2strt.h
│   │   │   │   ├── add2strw.c
│   │   │   │   ├── adt.c
│   │   │   │   ├── adt.h
│   │   │   │   ├── calltree.txt
│   │   │   │   ├── compare.c
│   │   │   │   ├── compare.h
│   │   │   │   ├── defs.h
│   │   │   │   ├── error.c
│   │   │   │   ├── extapi.c
│   │   │   │   ├── fltapis.cxx
│   │   │   │   ├── fltapis.hxx
│   │   │   │   ├── fltclass.cxx
│   │   │   │   ├── globals.h
│   │   │   │   ├── guid.c
│   │   │   │   ├── guid.h
│   │   │   │   ├── icmp.c
│   │   │   │   ├── inc.h
│   │   │   │   ├── internal.c
│   │   │   │   ├── iphlpapi.c
│   │   │   │   ├── iphlpapi.def
│   │   │   │   ├── iphlpapi.rc
│   │   │   │   ├── lanmap.c
│   │   │   │   ├── lanmap.h
│   │   │   │   ├── localmsg.mc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── map.c
│   │   │   │   ├── map.h
│   │   │   │   ├── mscapis.cxx
│   │   │   │   ├── namemap.c
│   │   │   │   ├── namemap.h
│   │   │   │   ├── primitive__iphlpapi.dll_{1e8b3fa9-667e-48aa-9e3a-ccdcf7fc6340}.sld
│   │   │   │   ├── rasmap.c
│   │   │   │   ├── rasmap.h
│   │   │   │   ├── readme
│   │   │   │   ├── rfc1213.txt
│   │   │   │   ├── sources
│   │   │   │   ├── stack.c
│   │   │   │   ├── stackex.c
│   │   │   │   ├── str2adda.c
│   │   │   │   ├── str2addt.h
│   │   │   │   ├── str2addw.c
│   │   │   │   ├── strdefs.h
│   │   │   │   └── vxd32.h
│   │   │   ├── icmptest/
│   │   │   │   ├── icmptest.c
│   │   │   │   ├── icmptest.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   ├── adaptlst.c
│   │   │   │   ├── common.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── entity.c
│   │   │   │   ├── ipcfginc.h
│   │   │   │   ├── ipcfgmsg.h
│   │   │   │   ├── ipconfig-x.c
│   │   │   │   ├── ipconfig.c
│   │   │   │   ├── ipconfig.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── sources
│   │   │   │   ├── wins.c
│   │   │   │   └── wsctrl.c
│   │   │   └── dirs
│   │   ├── routetab/
│   │   │   ├── 9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── nt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── entry.c
│   │   │   ├── routetab.c
│   │   │   ├── routetab.def
│   │   │   ├── routetab.h
│   │   │   ├── routetab.rc
│   │   │   ├── routetb1.def
│   │   │   ├── rtdefs.h
│   │   │   ├── rtquery.c
│   │   │   ├── rtquery.rc
│   │   │   ├── update.c
│   │   │   └── wscntl.h
│   │   └── dirs
│   ├── commands/
│   │   ├── common/
│   │   │   ├── common.mc
│   │   │   └── tcpcmd.h
│   │   ├── common2/
│   │   │   ├── common2.h
│   │   │   ├── debug.c
│   │   │   ├── makefile
│   │   │   ├── mdebug.h
│   │   │   ├── snmpinfo.c
│   │   │   ├── sources
│   │   │   └── util.c
│   │   ├── ipconfig/
│   │   │   ├── display.c
│   │   │   ├── info.c
│   │   │   ├── ipconfig.c
│   │   │   ├── ipconfig.mc
│   │   │   ├── ipconfigrc.rc
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── readme.txt
│   │   │   └── sources
│   │   ├── netstat/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── netstat.c
│   │   │   ├── netstat.h
│   │   │   ├── netstat.rc
│   │   │   ├── netstmsg.mc
│   │   │   └── sources
│   │   ├── pathping/
│   │   │   ├── localmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── pathping.c
│   │   │   ├── pathping.h
│   │   │   ├── pathping.rc
│   │   │   ├── pathqos.c
│   │   │   ├── pathqos.h
│   │   │   └── sources
│   │   ├── ping/
│   │   │   ├── localmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── ping.c
│   │   │   ├── ping.rc
│   │   │   └── sources
│   │   ├── tracert/
│   │   │   ├── localmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── tracert.c
│   │   │   └── tracert.rc
│   │   └── dirs
│   ├── driver/
│   │   ├── common/
│   │   │   ├── 9x/
│   │   │   │   ├── bitmap.c
│   │   │   │   ├── locks.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mdl2ndis.c
│   │   │   │   ├── mdlpool9x.c
│   │   │   │   ├── pplasl9x.c
│   │   │   │   ├── sources
│   │   │   │   └── timer.c
│   │   │   ├── nt/
│   │   │   │   ├── makefile
│   │   │   │   ├── mdlpool.c
│   │   │   │   └── sources
│   │   │   ├── dbgmsg.c
│   │   │   ├── dirs
│   │   │   ├── fsbpool.c
│   │   │   ├── pplasl.c
│   │   │   └── sources.inc
│   │   ├── inc/
│   │   │   ├── bitmap.h
│   │   │   ├── dbgmsg.h
│   │   │   ├── fsbpool.h
│   │   │   ├── mdl2ndis.h
│   │   │   ├── mdlpool.h
│   │   │   ├── oscfg.h
│   │   │   ├── pplasl.h
│   │   │   ├── queue.h
│   │   │   ├── tcp.h
│   │   │   ├── tcpdeb.h
│   │   │   ├── tcpipbase.h
│   │   │   ├── tcpipbuf.h
│   │   │   ├── tcpsend.h
│   │   │   └── tdint.h
│   │   ├── ipsec/
│   │   │   ├── kdext/
│   │   │   │   ├── exts.h
│   │   │   │   ├── ipsec.c
│   │   │   │   ├── ipseckd.def
│   │   │   │   ├── kdexts.c
│   │   │   │   ├── kdmacros.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rtext.c
│   │   │   │   ├── rtkmext.c
│   │   │   │   ├── rtkmext.h
│   │   │   │   ├── rtkmext.rc
│   │   │   │   └── sources
│   │   │   ├── sys/
│   │   │   │   ├── acquire.c
│   │   │   │   ├── acquire.h
│   │   │   │   ├── ah.c
│   │   │   │   ├── ah.h
│   │   │   │   ├── ahxforms.c
│   │   │   │   ├── ahxforms.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── driver.c
│   │   │   │   ├── driver.h
│   │   │   │   ├── esp.c
│   │   │   │   ├── esp.h
│   │   │   │   ├── externs.h
│   │   │   │   ├── filter.c
│   │   │   │   ├── filter.h
│   │   │   │   ├── globals.c
│   │   │   │   ├── globals.h
│   │   │   │   ├── gpc.c
│   │   │   │   ├── gpc.h
│   │   │   │   ├── hughes.c
│   │   │   │   ├── hughes.h
│   │   │   │   ├── intirspn.c
│   │   │   │   ├── intirspn.h
│   │   │   │   ├── iperrs.mc
│   │   │   │   ├── ipsec.c
│   │   │   │   ├── ipsec.rc
│   │   │   │   ├── ipseceng.h
│   │   │   │   ├── locks.h
│   │   │   │   ├── macros.h
│   │   │   │   ├── makefile
│   │   │   │   ├── offload.c
│   │   │   │   ├── offload.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── saapi.c
│   │   │   │   ├── saapi.h
│   │   │   │   ├── sources
│   │   │   │   ├── timer.c
│   │   │   │   └── timer.h
│   │   │   └── dirs
│   │   ├── ipv4/
│   │   │   ├── 9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── nt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── arp.c
│   │   │   ├── arp.h
│   │   │   ├── arpdef.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── ffp.h
│   │   │   ├── ftrie.c
│   │   │   ├── ftrie.h
│   │   │   ├── icmp.c
│   │   │   ├── icmp.h
│   │   │   ├── igmp.c
│   │   │   ├── igmp.h
│   │   │   ├── info.c
│   │   │   ├── info.h
│   │   │   ├── init.c
│   │   │   ├── internaldef.h
│   │   │   ├── ipdef.h
│   │   │   ├── ipinit.h
│   │   │   ├── iploop.c
│   │   │   ├── ipmcast.h
│   │   │   ├── ipmcstxt.h
│   │   │   ├── ipmlock.h
│   │   │   ├── iprcv.c
│   │   │   ├── iproute.c
│   │   │   ├── iproute.h
│   │   │   ├── iprtdef.h
│   │   │   ├── ipstatus.c
│   │   │   ├── ipstatus.h
│   │   │   ├── ipxmit.c
│   │   │   ├── ipxmit.h
│   │   │   ├── lookup.c
│   │   │   ├── lookup.h
│   │   │   ├── mcastfwd.c
│   │   │   ├── mcastini.c
│   │   │   ├── mcastioc.c
│   │   │   ├── mcastioc.h
│   │   │   ├── mcastmfe.c
│   │   │   ├── mcastmfe.h
│   │   │   ├── mcasttmr.c
│   │   │   ├── misc.h
│   │   │   ├── ntip.c
│   │   │   ├── ntirp.c
│   │   │   ├── ntreg.c
│   │   │   ├── precomp.h
│   │   │   ├── sources.inc
│   │   │   ├── strie.c
│   │   │   ├── strie.h
│   │   │   ├── trie.c
│   │   │   └── trie.h
│   │   ├── kdext/
│   │   │   ├── cteext.c
│   │   │   ├── cteext.h
│   │   │   ├── ipext.c
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── routeext.c
│   │   │   ├── routeext.h
│   │   │   ├── sources
│   │   │   ├── tcpext.c
│   │   │   ├── tcpext.h
│   │   │   ├── tcpipext.c
│   │   │   ├── tcpipext.def
│   │   │   ├── tcpipext.h
│   │   │   ├── tcpipext.rc
│   │   │   ├── traverse.c
│   │   │   └── traverse.h
│   │   ├── kdext2/
│   │   │   ├── 9xkd/
│   │   │   │   ├── globals.c
│   │   │   │   ├── makefile
│   │   │   │   ├── routeext.c
│   │   │   │   ├── routeext.h
│   │   │   │   ├── sources
│   │   │   │   ├── tcpipkd.c
│   │   │   │   ├── tcpipkd.h
│   │   │   │   └── util.c
│   │   │   ├── inc/
│   │   │   │   ├── tcpdump.h
│   │   │   │   ├── tcpipext.h
│   │   │   │   └── tcpipxp.h
│   │   │   ├── lib/
│   │   │   │   ├── 9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── nt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── ipdump.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── tcpdump.c
│   │   │   │   └── util.c
│   │   │   ├── ntkd/
│   │   │   │   ├── ip.c
│   │   │   │   ├── kd.c
│   │   │   │   ├── makefile
│   │   │   │   ├── routeext.c
│   │   │   │   ├── routeext.h
│   │   │   │   ├── sources
│   │   │   │   ├── tcp.c
│   │   │   │   ├── tcpipkd.def
│   │   │   │   ├── tcpipkd.h
│   │   │   │   ├── tcpipkd.rc
│   │   │   │   └── utils.c
│   │   │   └── dirs
│   │   ├── kdext3/
│   │   │   ├── dtext.c
│   │   │   ├── dtext.def
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── sys/
│   │   │   ├── 9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stub.c
│   │   │   │   └── tcpip.def
│   │   │   ├── 9xkd/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── nt/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tcpip.def
│   │   │   │   ├── tcpip.htm
│   │   │   │   ├── tcpip_{df44821d-22bd-43e0-b041-6d2ac5a0afa8}.sld
│   │   │   │   ├── tcpipservices.htm
│   │   │   │   ├── tcpipservices_{1bac88a7-c976-498a-9755-eb7604faaa5a}.sld
│   │   │   │   ├── tcpiputils.htm
│   │   │   │   └── tcpiputils_{e134f922-bad2-4f7b-baa2-e9a9550ff481}.sld
│   │   │   ├── dirs
│   │   │   ├── sources.inc
│   │   │   └── tcpip.rc
│   │   ├── tcp/
│   │   │   ├── 9x/
│   │   │   │   ├── i386/
│   │   │   │   │   └── xsum.asm
│   │   │   │   ├── ipr9x.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── nt/
│   │   │   │   ├── alpha/
│   │   │   │   │   └── xsum.s
│   │   │   │   ├── amd64/
│   │   │   │   │   └── xsum.asm
│   │   │   │   ├── i386/
│   │   │   │   │   └── xsum.asm
│   │   │   │   ├── ia64/
│   │   │   │   │   └── xsum.s
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── addr.c
│   │   │   ├── addr.h
│   │   │   ├── dgram.c
│   │   │   ├── dgram.h
│   │   │   ├── dirs
│   │   │   ├── info.c
│   │   │   ├── info.h
│   │   │   ├── init.c
│   │   │   ├── ntautodl.c
│   │   │   ├── ntdisp.c
│   │   │   ├── ntinit.c
│   │   │   ├── pnp.c
│   │   │   ├── precomp.h
│   │   │   ├── raw.c
│   │   │   ├── raw.h
│   │   │   ├── secfltr.c
│   │   │   ├── secfltr.h
│   │   │   ├── sources.inc
│   │   │   ├── tcb.c
│   │   │   ├── tcb.h
│   │   │   ├── tcpcfg.h
│   │   │   ├── tcpconn.c
│   │   │   ├── tcpconn.h
│   │   │   ├── tcpdeb.c
│   │   │   ├── tcpdeliv.c
│   │   │   ├── tcpdeliv.h
│   │   │   ├── tcprcv.c
│   │   │   ├── tcprcv.h
│   │   │   ├── tcpsend.c
│   │   │   ├── tlcommon.c
│   │   │   ├── tlcommon.h
│   │   │   ├── udp.c
│   │   │   └── udp.h
│   │   └── dirs
│   ├── samples/
│   │   ├── connopt/
│   │   │   ├── connopt.c
│   │   │   ├── connopt.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── kmcancel/
│   │   │   ├── kmcancel.c
│   │   │   ├── kmcancel.rc
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── limitbcast/
│   │   │   ├── limitbcast.c
│   │   │   ├── limitbcast.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── mcastloop/
│   │   │   ├── makefile
│   │   │   ├── mcastloop.c
│   │   │   ├── mcastloop.rc
│   │   │   └── sources
│   │   ├── rcvall/
│   │   │   ├── makefile
│   │   │   ├── rcvall.c
│   │   │   ├── rcvall.rc
│   │   │   └── sources
│   │   ├── rtchange/
│   │   │   ├── makefile
│   │   │   ├── rtchange.c
│   │   │   ├── rtchange.rc
│   │   │   └── sources
│   │   └── dirs
│   ├── services/
│   │   ├── exe/
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── tcpsvcs.rc
│   │   ├── lpd/
│   │   │   ├── _lpr_and_lpd_component_description.htm
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── init.c
│   │   │   ├── job.c
│   │   │   ├── log.c
│   │   │   ├── lpd.h
│   │   │   ├── lpd.rc
│   │   │   ├── lpdextrn.h
│   │   │   ├── lpdmsg.mc
│   │   │   ├── lpdstruc-x.c
│   │   │   ├── lpdstruc-x.h
│   │   │   ├── lpdstruc.h
│   │   │   ├── lpdsvc.def
│   │   │   ├── lprlpd_{083f96b7-f24b-4357-8990-d10543e247fc}.sld
│   │   │   ├── makefile
│   │   │   ├── parse.c
│   │   │   ├── print.c
│   │   │   ├── process.c
│   │   │   ├── readme
│   │   │   ├── service.c
│   │   │   ├── sockets.c
│   │   │   ├── sources
│   │   │   ├── trace.c
│   │   │   └── trace.h
│   │   ├── rip/
│   │   │   ├── nt/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── errorlog.h
│   │   │   ├── eventlog.h
│   │   │   ├── iprip.def
│   │   │   ├── iprip.ini
│   │   │   ├── iprip.rc
│   │   │   ├── map.c
│   │   │   ├── map.h
│   │   │   ├── pchrip.h
│   │   │   ├── rip.c
│   │   │   ├── rip.h
│   │   │   ├── rip.ini
│   │   │   ├── route.h
│   │   │   ├── table.h
│   │   │   ├── tables.c
│   │   │   └── util.c
│   │   ├── simple/
│   │   │   ├── calltree.txt
│   │   │   ├── eventlog.c
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   ├── rfc1700.txt
│   │   │   ├── simpmsg.mc
│   │   │   ├── simptcp.c
│   │   │   ├── simptcp.def
│   │   │   ├── simptcp.h
│   │   │   ├── simptcp.rc
│   │   │   ├── simptcp.reg
│   │   │   └── sources
│   │   ├── telnet/
│   │   │   ├── admin/
│   │   │   │   ├── admutils.cpp
│   │   │   │   ├── admutils.h
│   │   │   │   ├── cladmin.rc
│   │   │   │   ├── common.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── telnet.h
│   │   │   │   ├── telnetadmin.sld
│   │   │   │   ├── tlntsvr.h
│   │   │   │   ├── tnadm_i.c
│   │   │   │   ├── tnadmin.l
│   │   │   │   ├── tnadmin.rc
│   │   │   │   ├── tnadmin.y
│   │   │   │   ├── tnadminl.c
│   │   │   │   ├── tnadminy.c
│   │   │   │   ├── tnadminy.h
│   │   │   │   └── tnadmutl.cpp
│   │   │   ├── client/
│   │   │   │   ├── resdll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── telnetcr.def
│   │   │   │   ├── usa/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── app.ico
│   │   │   │   ├── commands.c
│   │   │   │   ├── commands.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── dirs
│   │   │   │   ├── global.c
│   │   │   │   ├── netio.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── security.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── telnet.h
│   │   │   │   ├── telnetclient.sld
│   │   │   │   ├── telnetcr.c
│   │   │   │   ├── trmio.c
│   │   │   │   ├── trmio.h
│   │   │   │   ├── wintel.c
│   │   │   │   ├── wintel.def
│   │   │   │   ├── wintel.h
│   │   │   │   ├── wintel.rc
│   │   │   │   ├── wintelsz.c
│   │   │   │   ├── wintelsz.h
│   │   │   │   ├── zone.cpp
│   │   │   │   └── zone.h
│   │   │   ├── common/
│   │   │   │   ├── activex/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sfucom.cpp
│   │   │   │   │   ├── sfucom.def
│   │   │   │   │   ├── sfucom.idl
│   │   │   │   │   ├── sfucom.rc
│   │   │   │   │   ├── sfucommon.cpp
│   │   │   │   │   ├── sfucommon.h
│   │   │   │   │   ├── sfucommon.rgs
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── inc/
│   │   │   │   │   ├── locresman.h
│   │   │   │   │   └── w4warn.h
│   │   │   │   ├── locresman/
│   │   │   │   │   ├── tgt_dll/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── solarlrm.def
│   │   │   │   │   │   ├── solarlrm.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── tgt_lib/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── ldresdll.c
│   │   │   │   │   └── strman.c
│   │   │   │   └── dirs
│   │   │   ├── server/
│   │   │   │   ├── common/
│   │   │   │   │   ├── cmnhdr.h
│   │   │   │   │   ├── dbglogr.cpp
│   │   │   │   │   ├── dbglogr.h
│   │   │   │   │   ├── dbglvl.cpp
│   │   │   │   │   ├── dbglvl.h
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── dynarray.h
│   │   │   │   │   ├── killapps.cpp
│   │   │   │   │   ├── killapps.h
│   │   │   │   │   ├── login.cmd
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msgfile.mc
│   │   │   │   │   ├── regutil.cpp
│   │   │   │   │   ├── regutil.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── telnetserver.sld
│   │   │   │   │   ├── termcap
│   │   │   │   │   ├── tlntres.rc
│   │   │   │   │   ├── tlntutils.cpp
│   │   │   │   │   └── tlntutils.h
│   │   │   │   ├── proxystub/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tlntsvr.idl
│   │   │   │   │   ├── tlntsvrps.def
│   │   │   │   │   └── tlntsvrps.rc
│   │   │   │   ├── tlntsess/
│   │   │   │   │   ├── fsm.cpp
│   │   │   │   │   ├── fsm.h
│   │   │   │   │   ├── iohandlr.cpp
│   │   │   │   │   ├── iohandlr.h
│   │   │   │   │   ├── libfuncs.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rfcproto.cpp
│   │   │   │   │   ├── rfcproto.h
│   │   │   │   │   ├── scraper.cpp
│   │   │   │   │   ├── scraper.h
│   │   │   │   │   ├── security.cpp
│   │   │   │   │   ├── session.cpp
│   │   │   │   │   ├── session.h
│   │   │   │   │   ├── shell.cpp
│   │   │   │   │   ├── shell.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── termcap
│   │   │   │   │   ├── termcap.cpp
│   │   │   │   │   ├── termcap.h
│   │   │   │   │   ├── tlntsess.rc
│   │   │   │   │   └── vtnt.h
│   │   │   │   ├── tlntsvr/
│   │   │   │   │   ├── clientinfo.h
│   │   │   │   │   ├── enclisvr.cpp
│   │   │   │   │   ├── enclisvr.h
│   │   │   │   │   ├── enumdata.cpp
│   │   │   │   │   ├── enumdata.h
│   │   │   │   │   ├── enumtelnetclientssvr.rgs
│   │   │   │   │   ├── ipc.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── queue.cpp
│   │   │   │   │   ├── queue.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── telnet.h
│   │   │   │   │   ├── telnetd.h
│   │   │   │   │   ├── telntsrv.cpp
│   │   │   │   │   ├── telntsrv.h
│   │   │   │   │   ├── tlntdynamicarray.cpp
│   │   │   │   │   ├── tlntdynamicarray.h
│   │   │   │   │   ├── tlntsvr.cpp
│   │   │   │   │   ├── tlntsvr.rc
│   │   │   │   │   └── tlntsvr.rgs
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── tftp/
│   │   │   ├── calltree.txt
│   │   │   ├── debug.c
│   │   │   ├── dir.c
│   │   │   ├── makefile
│   │   │   ├── readme
│   │   │   ├── rfc1350.txt
│   │   │   ├── rfc1782.txt
│   │   │   ├── rfc1783.txt
│   │   │   ├── rfc2090.txt
│   │   │   ├── sources
│   │   │   ├── tftp_lib.c
│   │   │   ├── tftpd.c
│   │   │   ├── tftpd.h
│   │   │   ├── tftpd.ini
│   │   │   └── ver.rc
│   │   └── dirs
│   ├── snmp/
│   │   ├── allinc.h
│   │   ├── cache.c
│   │   ├── compare.c
│   │   ├── defs.h
│   │   ├── indices.h
│   │   ├── inetmib1.def
│   │   ├── inetmib1.rc
│   │   ├── init.c
│   │   ├── load.c
│   │   ├── locate.c
│   │   ├── makefile
│   │   ├── mibfuncs.c
│   │   ├── mibfuncs.h
│   │   ├── oid.h
│   │   ├── proto.h
│   │   ├── sources
│   │   └── trap.c
│   ├── tools/
│   │   ├── checkv4/
│   │   │   ├── checkv4.c
│   │   │   ├── checkv4.rc
│   │   │   ├── localmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── recurse.c
│   │   │   ├── sources
│   │   │   └── todo
│   │   ├── enablerouter/
│   │   │   ├── enablerouter.c
│   │   │   ├── enablerouter.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ipfw/
│   │   │   ├── ipfw.c
│   │   │   ├── ipfw.h
│   │   │   ├── ipfw.rc
│   │   │   ├── ipfwc.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── irdp/
│   │   │   ├── irdp.c
│   │   │   ├── irdp.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── pfd/
│   │   │   ├── makefile
│   │   │   ├── pfd.c
│   │   │   ├── pfd.rc
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── sendarp/
│   │   │   ├── makefile
│   │   │   ├── sendarp.c
│   │   │   ├── sendarp.rc
│   │   │   └── sources
│   │   ├── tcbmon/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tcbmon.c
│   │   │   └── tcbmon.rc
│   │   ├── tcbview/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tcbview.c
│   │   │   └── tcbview.rc
│   │   └── dirs
│   ├── tpipv6/
│   │   ├── 6to4svc/
│   │   │   ├── 6to4.h
│   │   │   ├── 6to4svc.c
│   │   │   ├── 6to4svc.def
│   │   │   ├── 6to4svc.inf
│   │   │   ├── 6to4svc.rc
│   │   │   ├── 6to4svc.reg
│   │   │   ├── client.c
│   │   │   ├── common.c
│   │   │   ├── dyndns.c
│   │   │   ├── getprivate.c
│   │   │   ├── io.c
│   │   │   ├── ipv6.c
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── peer.c
│   │   │   ├── precomp.h
│   │   │   ├── proxy.c
│   │   │   ├── server.c
│   │   │   ├── sources
│   │   │   ├── svcmain.c
│   │   │   ├── teredo.h
│   │   │   └── trace.h
│   │   ├── dplayip6/
│   │   │   ├── addr.c
│   │   │   ├── bilink.c
│   │   │   ├── bilink.h
│   │   │   ├── dbgtopic.h
│   │   │   ├── dllmain.c
│   │   │   ├── dpf.h
│   │   │   ├── dplayip6.def
│   │   │   ├── dplayip6.rc
│   │   │   ├── dplayip6.reg
│   │   │   ├── dplaysp.h
│   │   │   ├── dplaysvr.h
│   │   │   ├── dpsp.c
│   │   │   ├── dpsp.h
│   │   │   ├── dputils.c
│   │   │   ├── dputils.h
│   │   │   ├── fpm.c
│   │   │   ├── fpm.h
│   │   │   ├── handler.c
│   │   │   ├── helpcli.c
│   │   │   ├── helpcli.h
│   │   │   ├── ipv6.c
│   │   │   ├── leverage.c
│   │   │   ├── makefile
│   │   │   ├── memalloc.c
│   │   │   ├── memalloc.h
│   │   │   ├── memlog.h
│   │   │   ├── newdpf.c
│   │   │   ├── newdpf.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── winsock.c
│   │   │   └── wsock2.c
│   │   ├── dplsvr6/
│   │   │   ├── addr.c
│   │   │   ├── dbgtopic.h
│   │   │   ├── dphelp.c
│   │   │   ├── dphelp.h
│   │   │   ├── dplaysvr.c
│   │   │   ├── dplaysvr.def
│   │   │   ├── dplaysvr.h
│   │   │   ├── dplsvr6.rc
│   │   │   ├── ipv6.c
│   │   │   ├── makefile
│   │   │   ├── memalloc.c
│   │   │   ├── newdpf.c
│   │   │   ├── reliable.c
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── embedded/
│   │   │   ├── ipv6.htm
│   │   │   ├── ipv6_{5965a34f-7d10-4a0f-a4d1-3c3270a8a093}.sld
│   │   │   ├── ipv6service.htm
│   │   │   ├── ipv6service_{74171c86-de3e-46a5-acd3-8d552bb8990a}.sld
│   │   │   ├── ipv6utils.htm
│   │   │   ├── ipv6utils_{6fe88979-a99b-4a11-b1d6-c2aa61ee5b45}.sld
│   │   │   └── netip6_inf_{b77ad429-0b73-4607-93b2-350ca66c898d}.sld
│   │   ├── inc/
│   │   │   ├── ip6.h
│   │   │   ├── ipsec.h
│   │   │   └── ws2ip6.h
│   │   ├── ipsec/
│   │   │   ├── ipsec.c
│   │   │   ├── ipsec.rc
│   │   │   ├── localmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ipv6/
│   │   │   ├── installipv6.cpp
│   │   │   ├── ipv6.c
│   │   │   ├── ipv6.rc
│   │   │   ├── localmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ipv6mon/
│   │   │   ├── 6to4.c
│   │   │   ├── 6to4.h
│   │   │   ├── context.c
│   │   │   ├── ifip.c
│   │   │   ├── ifip.h
│   │   │   ├── installipv6.cpp
│   │   │   ├── ipv6.c
│   │   │   ├── ipv6.h
│   │   │   ├── ipv6mon.c
│   │   │   ├── ipv6mon.def
│   │   │   ├── ipv6mon.h
│   │   │   ├── ipv6mon.rc
│   │   │   ├── ipv6str.h
│   │   │   ├── isatap.c
│   │   │   ├── isatap.h
│   │   │   ├── makefile
│   │   │   ├── map.c
│   │   │   ├── map.h
│   │   │   ├── parse.c
│   │   │   ├── parse.h
│   │   │   ├── portproxy.c
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── strdefs.h
│   │   │   └── teredo.c
│   │   ├── ping6/
│   │   │   ├── localmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── ping6.c
│   │   │   ├── ping6.rc
│   │   │   └── sources
│   │   ├── samples/
│   │   │   ├── genproxy/
│   │   │   │   ├── genproxy.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── rawsock/
│   │   │   │   ├── makefile
│   │   │   │   ├── rawrecv.c
│   │   │   │   └── rawsend.c
│   │   │   ├── simple/
│   │   │   │   ├── client.c
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   └── server.c
│   │   │   └── testai/
│   │   │       ├── makefile
│   │   │       ├── sources
│   │   │       └── testai.c
│   │   ├── tcpip6/
│   │   │   ├── algrthms/
│   │   │   │   ├── algrthms.c
│   │   │   │   ├── hmacmd5.c
│   │   │   │   ├── hmacmd5.h
│   │   │   │   ├── hmacsha1.c
│   │   │   │   ├── hmacsha1.h
│   │   │   │   ├── makefile
│   │   │   │   ├── null.c
│   │   │   │   ├── null.h
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── addr.h
│   │   │   │   ├── alloca.h
│   │   │   │   ├── datagram.h
│   │   │   │   ├── icmp.h
│   │   │   │   ├── info.h
│   │   │   │   ├── ip6def.h
│   │   │   │   ├── ip6imp.h
│   │   │   │   ├── mld.h
│   │   │   │   ├── oscfg.h
│   │   │   │   ├── queue.h
│   │   │   │   ├── raw.h
│   │   │   │   ├── route.h
│   │   │   │   ├── security.h
│   │   │   │   ├── select.h
│   │   │   │   ├── tcb.h
│   │   │   │   ├── tcp.h
│   │   │   │   ├── tcpcfg.h
│   │   │   │   ├── tcpconn.h
│   │   │   │   ├── tcpdeb.h
│   │   │   │   ├── tcpdeliv.h
│   │   │   │   ├── tcpsend.h
│   │   │   │   ├── tdint.h
│   │   │   │   ├── transprt.h
│   │   │   │   └── udp.h
│   │   │   ├── ip6/
│   │   │   │   ├── fragment.h
│   │   │   │   ├── icmp.c
│   │   │   │   ├── info.c
│   │   │   │   ├── info.h
│   │   │   │   ├── init.c
│   │   │   │   ├── lan.c
│   │   │   │   ├── lan.h
│   │   │   │   ├── loopback.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mld.c
│   │   │   │   ├── mobile.c
│   │   │   │   ├── mobile.h
│   │   │   │   ├── neighbor.c
│   │   │   │   ├── neighbor.h
│   │   │   │   ├── ntip.c
│   │   │   │   ├── ntirp.c
│   │   │   │   ├── ntreg.c
│   │   │   │   ├── ntreg.h
│   │   │   │   ├── prototab.c
│   │   │   │   ├── receive.c
│   │   │   │   ├── route.c
│   │   │   │   ├── security.c
│   │   │   │   ├── select.c
│   │   │   │   ├── send.c
│   │   │   │   ├── sources
│   │   │   │   ├── subr.c
│   │   │   │   ├── tunnel.c
│   │   │   │   └── tunnel.h
│   │   │   ├── sys/
│   │   │   │   ├── amd64/
│   │   │   │   │   └── xsum.asm
│   │   │   │   ├── i386/
│   │   │   │   │   ├── alloca.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── xsum.asm
│   │   │   │   ├── ia64/
│   │   │   │   │   └── xsum.s
│   │   │   │   ├── addr.c
│   │   │   │   ├── info.c
│   │   │   │   ├── init.c
│   │   │   │   ├── makefile
│   │   │   │   ├── ntdisp.c
│   │   │   │   ├── ntinit.c
│   │   │   │   ├── sidebug.c
│   │   │   │   ├── sources
│   │   │   │   ├── tcpip6.rc
│   │   │   │   ├── tcpip6.src
│   │   │   │   ├── tdilocal.h
│   │   │   │   └── transprt.c
│   │   │   ├── tcp/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tcb.c
│   │   │   │   ├── tcpconn.c
│   │   │   │   ├── tcpdeb.c
│   │   │   │   ├── tcpdeliv.c
│   │   │   │   ├── tcpinit.c
│   │   │   │   ├── tcpmd5.h
│   │   │   │   ├── tcprcv.c
│   │   │   │   ├── tcprcv.h
│   │   │   │   └── tcpsend.c
│   │   │   ├── udp/
│   │   │   │   ├── datagram.c
│   │   │   │   ├── init.c
│   │   │   │   ├── makefile
│   │   │   │   ├── raw.c
│   │   │   │   ├── sources
│   │   │   │   └── udp.c
│   │   │   └── dirs
│   │   ├── test/
│   │   │   └── testai/
│   │   │       └── makefile
│   │   ├── tracert6/
│   │   │   ├── localmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── tracert6.c
│   │   │   └── tracert6.rc
│   │   ├── ttcp/
│   │   │   ├── localmsg.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   ├── ttcp.c
│   │   │   └── ttcp.rc
│   │   ├── wship6/
│   │   │   ├── makefile
│   │   │   ├── smpletcp.h
│   │   │   ├── sources
│   │   │   ├── wship6.c
│   │   │   ├── wship6.def
│   │   │   └── wship6.rc
│   │   └── dirs
│   ├── winsock/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wshtcpip.c
│   │   ├── wshtcpip.def
│   │   └── wshtcpip.rc
│   └── dirs
├── tdi/
│   ├── sample/
│   │   ├── inc/
│   │   │   ├── glbconst.h
│   │   │   ├── glbtypes.h
│   │   │   ├── libbase.h
│   │   │   └── libprocs.h
│   │   ├── lib/
│   │   │   ├── connect.cpp
│   │   │   ├── events.cpp
│   │   │   ├── libvars.h
│   │   │   ├── makefile
│   │   │   ├── misc.cpp
│   │   │   ├── open.cpp
│   │   │   ├── receive.cpp
│   │   │   ├── send.cpp
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── tdilib.cpp
│   │   │   ├── tdiquery.cpp
│   │   │   └── utils.cpp
│   │   ├── sys/
│   │   │   ├── buffer.cpp
│   │   │   ├── connect.cpp
│   │   │   ├── events.cpp
│   │   │   ├── makefile
│   │   │   ├── open.cpp
│   │   │   ├── rcvdgram.cpp
│   │   │   ├── receive.cpp
│   │   │   ├── recvcom.cpp
│   │   │   ├── requests.cpp
│   │   │   ├── send.cpp
│   │   │   ├── sources
│   │   │   ├── sysprocs.h
│   │   │   ├── sysvars.h
│   │   │   ├── tdipnp.cpp
│   │   │   ├── tdiquery.cpp
│   │   │   ├── tdisample.cpp
│   │   │   ├── tdisample.rc
│   │   │   └── utils.cpp
│   │   ├── tdisamp/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── tdisamp.cpp
│   │   ├── dirs
│   │   ├── net_tdic.inf
│   │   └── tdiclient.htm
│   ├── sys/
│   │   ├── tdikd/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tdikd.c
│   │   │   ├── tdikd.def
│   │   │   └── tdikd.rc
│   │   ├── cxport.c
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tdi.c
│   │   ├── tdi.def
│   │   ├── tdi.pnp
│   │   ├── tdi.rc
│   │   ├── tdi_component_description.htm
│   │   ├── tdi_{de7a2d4e-27a6-4395-9f60-2fc8a315ddb4}.sld
│   │   ├── tdidebug.h
│   │   ├── tdipnp.c
│   │   └── tdipnp.h
│   └── dirs
├── unimodem/
│   ├── common/
│   │   ├── makefile
│   │   ├── proj.h
│   │   ├── rovcomm.c
│   │   ├── rovdi.c
│   │   ├── rovini.c
│   │   ├── rovmem.c
│   │   ├── sec.c
│   │   ├── sec.h
│   │   └── sources
│   ├── componentdef/
│   │   ├── ibm_mwave_driver_{e8c2c542-5d8c-44fa-9c06-e581511e55bc}.sld
│   │   ├── makefile
│   │   ├── sources
│   │   ├── unimodem.htm
│   │   └── unimodem_{775cd38f-a203-491c-a5ca-9bc375127ec2}.sld
│   ├── inc/
│   │   ├── bustype.h
│   │   ├── modemp.h
│   │   ├── rovcomm.h
│   │   ├── rovdbg.h
│   │   ├── rovdi.h
│   │   ├── rovmem.h
│   │   └── umdmmini.h
│   ├── inf/
│   │   ├── usa/
│   │   │   ├── drivers/
│   │   │   │   ├── 3com/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── 3cwmcru.pdb
│   │   │   │   │   │   ├── 3cwmcru.sys
│   │   │   │   │   │   ├── el656ct5.pdb
│   │   │   │   │   │   ├── el656ct5.sys
│   │   │   │   │   │   ├── el656se5.pdb
│   │   │   │   │   │   ├── el656se5.sys
│   │   │   │   │   │   ├── wdhaalba.pdb
│   │   │   │   │   │   └── wdhaalba.sys
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mdm3mini.inx
│   │   │   │   │   ├── mdm656n5.inx
│   │   │   │   │   └── sources
│   │   │   │   ├── gsm/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── sgsmld.sys
│   │   │   │   │   │   └── sgsmusb.sys
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mdmsgsml.inx
│   │   │   │   │   ├── mdmsgsmu.inx
│   │   │   │   │   └── sources
│   │   │   │   ├── ibm/
│   │   │   │   │   └── dirs
│   │   │   │   ├── lucent/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── ltmdmnt.pdb
│   │   │   │   │   │   ├── ltmdmnt.sys
│   │   │   │   │   │   ├── ltmdmntl.pdb
│   │   │   │   │   │   ├── ltmdmntl.sys
│   │   │   │   │   │   ├── ltmdmntt.pdb
│   │   │   │   │   │   ├── ltmdmntt.sys
│   │   │   │   │   │   ├── ltsm.pdb
│   │   │   │   │   │   ├── ltsm.sys
│   │   │   │   │   │   ├── ltsmt.pdb
│   │   │   │   │   │   └── ltsmt.sys
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mdmlt3.inx
│   │   │   │   │   ├── mdmltleo.inx
│   │   │   │   │   ├── mdmltsft.inx
│   │   │   │   │   └── sources
│   │   │   │   ├── ositech/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── otcsercb.pdb
│   │   │   │   │   │   └── otcsercb.sys
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mdmosice.inx
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── inf/
│   │   │   │   ├── samples/
│   │   │   │   │   ├── mdmsupra.inf
│   │   │   │   │   ├── mfsupra.inf
│   │   │   │   │   ├── smpdata.inf
│   │   │   │   │   ├── smpserwv.inf
│   │   │   │   │   ├── smpvoice.inf
│   │   │   │   │   ├── smpwrap.inf
│   │   │   │   │   └── wdmmdm.inf
│   │   │   │   ├── atmmdm2k.inx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mdm3com.inx
│   │   │   │   ├── mdm3cpcm.inx
│   │   │   │   ├── mdm5674a.inx
│   │   │   │   ├── mdmadc.inx
│   │   │   │   ├── mdmadtn.inx
│   │   │   │   ├── mdmairte.inx
│   │   │   │   ├── mdmaiwa.inx
│   │   │   │   ├── mdmaiwa3.inx
│   │   │   │   ├── mdmaiwa4.inx
│   │   │   │   ├── mdmaiwa5.inx
│   │   │   │   ├── mdmaiwat.inx
│   │   │   │   ├── mdmar1.inx
│   │   │   │   ├── mdmarch.inx
│   │   │   │   ├── mdmarn.inx
│   │   │   │   ├── mdmati.inx
│   │   │   │   ├── mdmatm2k.inx
│   │   │   │   ├── mdmatt.inx
│   │   │   │   ├── mdmaus.inx
│   │   │   │   ├── mdmboca.inx
│   │   │   │   ├── mdmbsb.inx
│   │   │   │   ├── mdmbug3.inx
│   │   │   │   ├── mdmbw561.inx
│   │   │   │   ├── mdmc26a.inx
│   │   │   │   ├── mdmcdp.inx
│   │   │   │   ├── mdmchipv.inx
│   │   │   │   ├── mdmcm28.inx
│   │   │   │   ├── mdmcodex.inx
│   │   │   │   ├── mdmcom1.inx
│   │   │   │   ├── mdmcomm1.inx
│   │   │   │   ├── mdmcommu.inx
│   │   │   │   ├── mdmcomp.inx
│   │   │   │   ├── mdmcpq.inx
│   │   │   │   ├── mdmcpq2.inx
│   │   │   │   ├── mdmcpv.inx
│   │   │   │   ├── mdmcrtix.inx
│   │   │   │   ├── mdmdcm5.inx
│   │   │   │   ├── mdmdcm6.inx
│   │   │   │   ├── mdmdf56f.inx
│   │   │   │   ├── mdmdgitn.inx
│   │   │   │   ├── mdmdicom.inx
│   │   │   │   ├── mdmdp2.inx
│   │   │   │   ├── mdmdsi.inx
│   │   │   │   ├── mdmdyna.inx
│   │   │   │   ├── mdmeiger.inx
│   │   │   │   ├── mdmelpro.inx
│   │   │   │   ├── mdmelsa.inx
│   │   │   │   ├── mdmeric.inx
│   │   │   │   ├── mdmeric2.inx
│   │   │   │   ├── mdmetech.inx
│   │   │   │   ├── mdmexp.inx
│   │   │   │   ├── mdmfj2.inx
│   │   │   │   ├── mdmgal.inx
│   │   │   │   ├── mdmgar.inx
│   │   │   │   ├── mdmgatew.inx
│   │   │   │   ├── mdmgcs.inx
│   │   │   │   ├── mdmgen.inx
│   │   │   │   ├── mdmgl001.inx
│   │   │   │   ├── mdmgl002.inx
│   │   │   │   ├── mdmgl003.inx
│   │   │   │   ├── mdmgl004.inx
│   │   │   │   ├── mdmgl005.inx
│   │   │   │   ├── mdmgl006.inx
│   │   │   │   ├── mdmgl007.inx
│   │   │   │   ├── mdmgl008.inx
│   │   │   │   ├── mdmgl009.inx
│   │   │   │   ├── mdmgl010.inx
│   │   │   │   ├── mdmgsm.inx
│   │   │   │   ├── mdmgvcd.inx
│   │   │   │   ├── mdmhaeu.inx
│   │   │   │   ├── mdmhandy.inx
│   │   │   │   ├── mdmhay2.inx
│   │   │   │   ├── mdmhayes.inx
│   │   │   │   ├── mdmico.inx
│   │   │   │   ├── mdminfot.inx
│   │   │   │   ├── mdmintel.inx
│   │   │   │   ├── mdmiodat.inx
│   │   │   │   ├── mdmisdn.inx
│   │   │   │   ├── mdmjf563.inx
│   │   │   │   ├── mdmjf56e.inx
│   │   │   │   ├── mdmke.inx
│   │   │   │   ├── mdmkortx.inx
│   │   │   │   ├── mdmlasat.inx
│   │   │   │   ├── mdmlasno.inx
│   │   │   │   ├── mdmlight.inx
│   │   │   │   ├── mdmlucnt.inx
│   │   │   │   ├── mdmmc288.inx
│   │   │   │   ├── mdmmcd.inx
│   │   │   │   ├── mdmmcom.inx
│   │   │   │   ├── mdmmct.inx
│   │   │   │   ├── mdmmega.inx
│   │   │   │   ├── mdmmetri.inx
│   │   │   │   ├── mdmmhrtz.inx
│   │   │   │   ├── mdmmhza.inx
│   │   │   │   ├── mdmmhzel.inx
│   │   │   │   ├── mdmmhzk1.inx
│   │   │   │   ├── mdmminij.inx
│   │   │   │   ├── mdmmod.inx
│   │   │   │   ├── mdmmoto.inx
│   │   │   │   ├── mdmmoto1.inx
│   │   │   │   ├── mdmmoton.inx
│   │   │   │   ├── mdmmotou.inx
│   │   │   │   ├── mdmmts.inx
│   │   │   │   ├── mdmneuhs.inx
│   │   │   │   ├── mdmnis1u.inx
│   │   │   │   ├── mdmnis2u.inx
│   │   │   │   ├── mdmnis3t.inx
│   │   │   │   ├── mdmnis5t.inx
│   │   │   │   ├── mdmniss.inx
│   │   │   │   ├── mdmnokia.inx
│   │   │   │   ├── mdmnova.inx
│   │   │   │   ├── mdmntt1.inx
│   │   │   │   ├── mdmnttd2.inx
│   │   │   │   ├── mdmnttd6.inx
│   │   │   │   ├── mdmnttme.inx
│   │   │   │   ├── mdmnttp.inx
│   │   │   │   ├── mdmnttp2.inx
│   │   │   │   ├── mdmnttte.inx
│   │   │   │   ├── mdmolic.inx
│   │   │   │   ├── mdmolive.inx
│   │   │   │   ├── mdmomrn3.inx
│   │   │   │   ├── mdmopt1.inx
│   │   │   │   ├── mdmoptn.inx
│   │   │   │   ├── mdmosi.inx
│   │   │   │   ├── mdmpace.inx
│   │   │   │   ├── mdmpbit.inx
│   │   │   │   ├── mdmpcsi.inx
│   │   │   │   ├── mdmpctel.inx
│   │   │   │   ├── mdmpenr.inx
│   │   │   │   ├── mdmpin.inx
│   │   │   │   ├── mdmpn1.inx
│   │   │   │   ├── mdmpp.inx
│   │   │   │   ├── mdmpsion.inx
│   │   │   │   ├── mdmquant.inx
│   │   │   │   ├── mdmracal.inx
│   │   │   │   ├── mdmrfi.inx
│   │   │   │   ├── mdmrisa.inx
│   │   │   │   ├── mdmrock.inx
│   │   │   │   ├── mdmrock3.inx
│   │   │   │   ├── mdmrock4.inx
│   │   │   │   ├── mdmrock5.inx
│   │   │   │   ├── mdmrockv.inx
│   │   │   │   ├── mdmsetup.inx
│   │   │   │   ├── mdmsier.inx
│   │   │   │   ├── mdmsii64.inx
│   │   │   │   ├── mdmsiil6.inx
│   │   │   │   ├── mdmsmart.inx
│   │   │   │   ├── mdmsmplt.inx
│   │   │   │   ├── mdmsonix.inx
│   │   │   │   ├── mdmsonyu.inx
│   │   │   │   ├── mdmspq28.inx
│   │   │   │   ├── mdmsun1.inx
│   │   │   │   ├── mdmsun2.inx
│   │   │   │   ├── mdmsupr3.inx
│   │   │   │   ├── mdmsupra.inx
│   │   │   │   ├── mdmsuprv.inx
│   │   │   │   ├── mdmtdk.inx
│   │   │   │   ├── mdmtdkj2.inx
│   │   │   │   ├── mdmtdkj3.inx
│   │   │   │   ├── mdmtdkj4.inx
│   │   │   │   ├── mdmtdkj5.inx
│   │   │   │   ├── mdmtdkj6.inx
│   │   │   │   ├── mdmtdkj7.inx
│   │   │   │   ├── mdmtexas.inx
│   │   │   │   ├── mdmti.inx
│   │   │   │   ├── mdmtkr.inx
│   │   │   │   ├── mdmtorn.inx
│   │   │   │   ├── mdmtosh.inx
│   │   │   │   ├── mdmtron.inx
│   │   │   │   ├── mdmtrust.inx
│   │   │   │   ├── mdmusrf.inx
│   │   │   │   ├── mdmusrg.inx
│   │   │   │   ├── mdmusrk1.inx
│   │   │   │   ├── mdmusrsp.inx
│   │   │   │   ├── mdmvayrs.inx
│   │   │   │   ├── mdmvdot.inx
│   │   │   │   ├── mdmvv.inx
│   │   │   │   ├── mdmwhql0.inx
│   │   │   │   ├── mdmx5560.inx
│   │   │   │   ├── mdmzoom.inx
│   │   │   │   ├── mdmzyp.inx
│   │   │   │   ├── mdmzyxel.inx
│   │   │   │   ├── mdmzyxlg.inx
│   │   │   │   ├── mdmzyxln.inx
│   │   │   │   ├── mfsupra.inx
│   │   │   │   ├── modemcsa.inx
│   │   │   │   ├── serwave.inx
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── dirs
│   │   ├── hkr.txt
│   │   └── mdmplace.txt
│   ├── lights/
│   │   ├── help.c
│   │   ├── lights.bmp
│   │   ├── lights.c
│   │   ├── lights.def
│   │   ├── lights.h
│   │   ├── lights.ico
│   │   ├── lights.rc
│   │   ├── lights.rcv
│   │   ├── lightsid.h
│   │   ├── makefile
│   │   ├── modem01.ico
│   │   ├── modem02.ico
│   │   ├── modem03.ico
│   │   ├── modem04.ico
│   │   ├── modemdis.ico
│   │   ├── off.bmp
│   │   ├── on.bmp
│   │   ├── resource.h
│   │   └── sources
│   ├── resource/
│   │   ├── diag.ico
│   │   ├── dial&mod.ico
│   │   ├── external.ico
│   │   ├── internal.ico
│   │   ├── modem.ico
│   │   ├── nullmdm.ico
│   │   └── pcmcia.ico
│   ├── sample/
│   │   ├── inf/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mdmfake.inx
│   │   │   └── sources
│   │   ├── sys/
│   │   │   ├── fakemodem.h
│   │   │   ├── init.c
│   │   │   ├── ioctl.c
│   │   │   ├── makefile
│   │   │   ├── open.c
│   │   │   ├── pnp.c
│   │   │   ├── power.c
│   │   │   ├── readwrit.c
│   │   │   ├── sources
│   │   │   └── util.c
│   │   ├── dirs
│   │   └── fakemodem.htm
│   ├── serialui/
│   │   ├── cstrings.c
│   │   ├── cstrings.h
│   │   ├── dlgids.h
│   │   ├── dll.c
│   │   ├── dll.h
│   │   ├── makefile
│   │   ├── port.c
│   │   ├── proj.h
│   │   ├── rcids.h
│   │   ├── serialui.c
│   │   ├── serialui.def
│   │   ├── serialui.dlg
│   │   ├── serialui.h
│   │   ├── serialui.rc
│   │   ├── serialui.rcv
│   │   ├── sources
│   │   ├── util.c
│   │   └── util.h
│   ├── src/
│   │   ├── atmini/
│   │   │   ├── command.c
│   │   │   ├── command.h
│   │   │   ├── common.c
│   │   │   ├── common.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dialansw.c
│   │   │   ├── dle.c
│   │   │   ├── dle.h
│   │   │   ├── event.c
│   │   │   ├── event.h
│   │   │   ├── hangup.c
│   │   │   ├── init.c
│   │   │   ├── initmon.c
│   │   │   ├── internal.h
│   │   │   ├── logdiag.c
│   │   │   ├── logids.h
│   │   │   ├── makefile
│   │   │   ├── mdmdiag.rch
│   │   │   ├── mdmdiag.str
│   │   │   ├── misc.c
│   │   │   ├── object.c
│   │   │   ├── object.h
│   │   │   ├── openclos.c
│   │   │   ├── power.c
│   │   │   ├── power.h
│   │   │   ├── read.c
│   │   │   ├── read.h
│   │   │   ├── remove.c
│   │   │   ├── remove.h
│   │   │   ├── resource.h
│   │   │   ├── resource.rc
│   │   │   ├── sources
│   │   │   ├── speaker.c
│   │   │   ├── unimdmat.def
│   │   │   ├── unimdmat.rc
│   │   │   ├── util.c
│   │   │   └── wave.c
│   │   ├── cpl/
│   │   │   └── sources
│   │   ├── debugmem/
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── debugmem.h
│   │   │   ├── slot.h
│   │   │   ├── tspirec.h
│   │   │   ├── tspnotif.h
│   │   │   ├── umdmext.h
│   │   │   ├── umdmxfrm.h
│   │   │   ├── uniplat.h
│   │   │   ├── vmodem.h
│   │   │   └── waveids.h
│   │   ├── mdmdbgex/
│   │   │   ├── extension.c
│   │   │   ├── internal.h
│   │   │   ├── makefile
│   │   │   ├── mdmdbgex.def
│   │   │   ├── mdmdbgex.rc
│   │   │   ├── memory.c
│   │   │   ├── object.c
│   │   │   └── sources
│   │   ├── mdminst/
│   │   │   ├── ci.c
│   │   │   ├── detect.c
│   │   │   ├── detect.h
│   │   │   ├── dll.c
│   │   │   ├── dll.h
│   │   │   ├── makefile
│   │   │   ├── mdminst.def
│   │   │   ├── modem.bmp
│   │   │   ├── modem.h
│   │   │   ├── modem.rc
│   │   │   ├── modem.rcv
│   │   │   ├── proj.h
│   │   │   ├── resource.h
│   │   │   ├── resource.rc
│   │   │   ├── resrc1.h
│   │   │   ├── sources
│   │   │   ├── ui.c
│   │   │   └── util.c
│   │   ├── modemui/
│   │   │   ├── cfgadv.c
│   │   │   ├── cfggen.c
│   │   │   ├── cfgui.c
│   │   │   ├── cfgui.h
│   │   │   ├── country.c
│   │   │   ├── cpl.c
│   │   │   ├── cpladv.c
│   │   │   ├── cpldiag.c
│   │   │   ├── cplgen.c
│   │   │   ├── cplisdn.c
│   │   │   ├── cplui.c
│   │   │   ├── cplui.h
│   │   │   ├── cstrings.c
│   │   │   ├── cstrings.h
│   │   │   ├── dlgids.h
│   │   │   ├── dll.c
│   │   │   ├── dll.h
│   │   │   ├── helpids.c
│   │   │   ├── helpids.h
│   │   │   ├── makefile
│   │   │   ├── modem.h
│   │   │   ├── modemui.c
│   │   │   ├── modemui.def
│   │   │   ├── modemui.dlg
│   │   │   ├── modemui.h
│   │   │   ├── modemui.manifest
│   │   │   ├── modemui.rc
│   │   │   ├── modemui.rcv
│   │   │   ├── notes.txt
│   │   │   ├── patterns.bmp
│   │   │   ├── proj.h
│   │   │   ├── rcids.h
│   │   │   ├── resource.rc
│   │   │   ├── sources
│   │   │   ├── tapi.c
│   │   │   ├── translate.h
│   │   │   ├── util.c
│   │   │   └── util.h
│   │   ├── serwvdrv/
│   │   │   ├── aipc.c
│   │   │   ├── aipc.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── drvproc.c
│   │   │   ├── internal.h
│   │   │   ├── makefile
│   │   │   ├── oemsetup.inf
│   │   │   ├── serwvdrv.def
│   │   │   ├── serwvdrv.rc
│   │   │   ├── sources
│   │   │   ├── strings.rc
│   │   │   ├── wavein.c
│   │   │   └── waveout.c
│   │   ├── sys/
│   │   │   ├── inc/
│   │   │   │   └── modemp.h
│   │   │   ├── modem/
│   │   │   │   ├── getput.c
│   │   │   │   ├── init.c
│   │   │   │   ├── ioctl.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mask.c
│   │   │   │   ├── mdm.h
│   │   │   │   ├── mdm.rc
│   │   │   │   ├── mdmlog.mc
│   │   │   │   ├── modem.mof
│   │   │   │   ├── open.c
│   │   │   │   ├── pdo.c
│   │   │   │   ├── power.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── readwrit.c
│   │   │   │   ├── refcount.c
│   │   │   │   ├── sources
│   │   │   │   ├── utils.c
│   │   │   │   └── wmi.c
│   │   │   ├── modemcsa/
│   │   │   │   ├── device.c
│   │   │   │   ├── duplex.c
│   │   │   │   ├── filter.c
│   │   │   │   ├── input.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mdmcsa.inf
│   │   │   │   ├── modemcsa.c
│   │   │   │   ├── modemcsa.h
│   │   │   │   ├── modemcsa.inf
│   │   │   │   ├── modemcsa.rc
│   │   │   │   ├── msfsio.def
│   │   │   │   ├── output.c
│   │   │   │   ├── sources
│   │   │   │   ├── util.c
│   │   │   │   └── util.h
│   │   │   ├── rootmdm/
│   │   │   │   ├── init.c
│   │   │   │   ├── internal.h
│   │   │   │   ├── makefile
│   │   │   │   ├── open.c
│   │   │   │   ├── pnp.c
│   │   │   │   ├── power.c
│   │   │   │   ├── rootmdm.rc
│   │   │   │   ├── sources
│   │   │   │   └── util.c
│   │   │   └── dirs
│   │   ├── tsp/
│   │   │   ├── app.h
│   │   │   ├── appcfg.cpp
│   │   │   ├── appdlg.cpp
│   │   │   ├── appman.cpp
│   │   │   ├── apptdrop.cpp
│   │   │   ├── appterm.cpp
│   │   │   ├── apptspi.h
│   │   │   ├── asyncipc.h
│   │   │   ├── cdev.cpp
│   │   │   ├── cdev.h
│   │   │   ├── cdevcall.cpp
│   │   │   ├── cdevdlg.cpp
│   │   │   ├── cdevline.cpp
│   │   │   ├── cdevll.cpp
│   │   │   ├── cdevphon.cpp
│   │   │   ├── cdevtask.cpp
│   │   │   ├── cfact.cpp
│   │   │   ├── cfact.h
│   │   │   ├── cmgr.cpp
│   │   │   ├── cmgr.h
│   │   │   ├── cmini.cpp
│   │   │   ├── cmini.h
│   │   │   ├── csync.cpp
│   │   │   ├── csync.h
│   │   │   ├── dbgext.cpp
│   │   │   ├── debug.h
│   │   │   ├── diag.cpp
│   │   │   ├── diag.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── fastlog.cpp
│   │   │   ├── fastlog.h
│   │   │   ├── flhash.bat
│   │   │   ├── flhash.cpp
│   │   │   ├── flhash.h
│   │   │   ├── genlog.bat
│   │   │   ├── gentsp.bat
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── iderr.h
│   │   │   ├── idfrom.h
│   │   │   ├── idobj.h
│   │   │   ├── makefile
│   │   │   ├── notes.txt
│   │   │   ├── parsdiag.cpp
│   │   │   ├── parsdiag.h
│   │   │   ├── public.h
│   │   │   ├── rcids.h
│   │   │   ├── resource.h
│   │   │   ├── resource.rc
│   │   │   ├── runflhash.bat
│   │   │   ├── sources
│   │   │   ├── tspcomm.h
│   │   │   ├── tspi0.cpp
│   │   │   ├── tspi1.cpp
│   │   │   ├── tspi20_p.txt
│   │   │   ├── tspi20_r.txt
│   │   │   ├── tspi3.cpp
│   │   │   ├── tsppch.h
│   │   │   ├── tspret.cpp
│   │   │   ├── tspret.h
│   │   │   ├── umrtl.cpp
│   │   │   ├── umrtl.h
│   │   │   ├── unimdm.def
│   │   │   ├── unimdm.rc
│   │   │   └── unimdm5.def
│   │   ├── umcfg/
│   │   │   ├── docomm.cpp
│   │   │   ├── docomm.h
│   │   │   ├── dotapi.cpp
│   │   │   ├── dotapi.h
│   │   │   ├── dotsp.cpp
│   │   │   ├── dotsp.h
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── notes.txt
│   │   │   ├── parse.cpp
│   │   │   ├── parse.h
│   │   │   ├── sources
│   │   │   └── tsppch.h
│   │   ├── umdmxfrm/
│   │   │   ├── cirrus.c
│   │   │   ├── cirrus.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── rateconv.c
│   │   │   ├── rockwell.c
│   │   │   ├── rwadpcm.h
│   │   │   ├── sierra.c
│   │   │   ├── sources
│   │   │   ├── thinkpad.c
│   │   │   ├── umdmxfrm.bat
│   │   │   ├── umdmxfrm.c
│   │   │   ├── umdmxfrm.def
│   │   │   ├── umdmxfrm.rc
│   │   │   ├── umdmxfrm.rcv
│   │   │   └── xfrmpriv.h
│   │   ├── uniplat/
│   │   │   ├── debug.h
│   │   │   ├── devchang.c
│   │   │   ├── func.c
│   │   │   ├── init.c
│   │   │   ├── internal.h
│   │   │   ├── makefile
│   │   │   ├── slot.c
│   │   │   ├── sources
│   │   │   ├── system.c
│   │   │   ├── timer.c
│   │   │   ├── tspnotif.c
│   │   │   ├── uniplat.def
│   │   │   └── uniplat.rc
│   │   ├── w95migr/
│   │   │   ├── cfgmgr32i.lib
│   │   │   ├── common.h
│   │   │   ├── commport.c
│   │   │   ├── dllmain.c
│   │   │   ├── log.c
│   │   │   ├── log.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── migrate.def
│   │   │   ├── modem.h
│   │   │   ├── nt5.c
│   │   │   ├── placefil.txt
│   │   │   ├── sources
│   │   │   ├── w95migr.rc
│   │   │   └── win95.c
│   │   └── dirs
│   ├── tools/
│   │   ├── procalc/
│   │   │   ├── procalc2.cab
│   │   │   ├── setup.exe
│   │   │   └── setup.lst
│   │   ├── src/
│   │   │   ├── black.bmp
│   │   │   ├── filopen.bas
│   │   │   ├── find.frm
│   │   │   ├── form1.frm
│   │   │   ├── form1.frx
│   │   │   ├── frmabout.frm
│   │   │   ├── frmabout.frx
│   │   │   ├── frmaddvalue.frm
│   │   │   ├── frmaddvalue.frx
│   │   │   ├── frmdata.frm
│   │   │   ├── frmdata.frx
│   │   │   ├── frmdcb.frm
│   │   │   ├── frmdcb.frx
│   │   │   ├── frmdocument.frm
│   │   │   ├── frmgeneratemode.frm
│   │   │   ├── frmgeneratemode.frx
│   │   │   ├── frminactivity.frm
│   │   │   ├── frminactivity.frx
│   │   │   ├── frmmain.frm
│   │   │   ├── frmmain.frx
│   │   │   ├── frmresponse.frm
│   │   │   ├── frmresponse.frx
│   │   │   ├── frmscriptmode.frm
│   │   │   ├── frmscriptmode.frx
│   │   │   ├── frmspeakerphone.frm
│   │   │   ├── frmspeakerphone.frx
│   │   │   ├── frmsplash.frm
│   │   │   ├── frmsplash.frx
│   │   │   ├── frmterminal.frm
│   │   │   ├── frmterminalmode.frm
│   │   │   ├── frmterminalmode.frx
│   │   │   ├── frmunimodemid.frm
│   │   │   ├── frmunimodemid.frx
│   │   │   ├── frmvoice.frm
│   │   │   ├── frmvoice.frx
│   │   │   ├── frmvoice.log
│   │   │   ├── frmxformid.frm
│   │   │   ├── frmxformid.frx
│   │   │   ├── frmxformidnt.frm
│   │   │   ├── frmxformidnt.frx
│   │   │   ├── green.bmp
│   │   │   ├── idlog.txt
│   │   │   ├── mdi.frm
│   │   │   ├── mdi.frx
│   │   │   ├── mdinote.bas
│   │   │   ├── mdinote.vbw
│   │   │   ├── mdmtemp.inf
│   │   │   ├── mdmtest.inf
│   │   │   ├── module1.bas
│   │   │   ├── mssccprj.scc
│   │   │   ├── notepad.frm
│   │   │   ├── procalc2.pdm
│   │   │   ├── procalc2.swt
│   │   │   ├── procalc2.vbp
│   │   │   ├── procalc2.vbw
│   │   │   ├── profile.cnt
│   │   │   ├── profile.hlp
│   │   │   ├── readme.rtf
│   │   │   ├── red.bmp
│   │   │   ├── simple.ini
│   │   │   ├── simple1.ini
│   │   │   ├── startup.frm
│   │   │   ├── test.inf
│   │   │   ├── uquery1.ini
│   │   │   ├── uquery11.ini
│   │   │   └── uqueryr.ini
│   │   └── dirs
│   ├── dirs
│   ├── readme.htm
│   ├── readme.txt
│   └── unimdm.ini
├── upnp/
│   ├── common/
│   │   ├── upbase/
│   │   │   ├── comutility.cpp
│   │   │   ├── makefile
│   │   │   ├── ncatlps.cpp
│   │   │   ├── ncbase.cpp
│   │   │   ├── nccom.cpp
│   │   │   ├── ncfile.cpp
│   │   │   ├── ncinet.cpp
│   │   │   ├── ncinet2.cpp
│   │   │   ├── ncmem.cpp
│   │   │   ├── ncmsz.cpp
│   │   │   ├── ncreg.cpp
│   │   │   ├── ncreg2.cpp
│   │   │   ├── ncregq.cpp
│   │   │   ├── ncstring.cpp
│   │   │   ├── ncstring2.cpp
│   │   │   ├── ncui.cpp
│   │   │   ├── ncutil.cpp
│   │   │   ├── ncxml.cpp
│   │   │   ├── sources
│   │   │   ├── upfile.cpp
│   │   │   ├── upstrs.cpp
│   │   │   ├── ustring.cpp
│   │   │   └── validatesd.cpp
│   │   ├── upcom/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── ustring2.cpp
│   │   ├── updebug/
│   │   │   ├── dbgflags.cpp
│   │   │   ├── makefile
│   │   │   ├── ncdebug.cpp
│   │   │   ├── sources
│   │   │   ├── trace.cpp
│   │   │   └── tracetag.cpp
│   │   ├── upnetwork/
│   │   │   ├── interfacelist.cpp
│   │   │   ├── interfacemanager.cpp
│   │   │   ├── interfacetable.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── upthread/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── upthread.cpp
│   │   └── dirs
│   ├── host/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── uhcommon.cpp
│   │   │   ├── uhthread.cpp
│   │   │   └── uhxml.cpp
│   │   ├── idl/
│   │   │   ├── hostp.idl
│   │   │   ├── makefile
│   │   │   ├── public.idl
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── hostinc.h
│   │   │   ├── msftcont.h
│   │   │   ├── uhcommon.h
│   │   │   ├── uhsync.h
│   │   │   ├── uhthread.h
│   │   │   └── uhxml.h
│   │   ├── sample/
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── sdev.idl
│   │   │   │   └── sources
│   │   │   ├── inst/
│   │   │   │   ├── desc.xml
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   ├── res.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── service.xml
│   │   │   │   └── sources
│   │   │   ├── src/
│   │   │   │   ├── dispimpl2.h
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   ├── sampledevice.cpp
│   │   │   │   ├── sampledevice.h
│   │   │   │   ├── sampledevice.rgs
│   │   │   │   ├── sampleservice.cpp
│   │   │   │   ├── sampleservice.h
│   │   │   │   ├── sdev.def
│   │   │   │   ├── sdev.rc
│   │   │   │   ├── sdevbase.h
│   │   │   │   ├── sdevres.h
│   │   │   │   ├── sources
│   │   │   │   └── version.h
│   │   │   └── dirs
│   │   ├── udhdiag/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── udhdiag.cpp
│   │   │   ├── udhdiag.rc
│   │   │   └── version.h
│   │   ├── udhisapi/
│   │   │   ├── ctrlrqst.cpp
│   │   │   ├── ctrlrqst.h
│   │   │   ├── descrqst.cpp
│   │   │   ├── descrqst.h
│   │   │   ├── evtrqst.cpp
│   │   │   ├── evtrqst.h
│   │   │   ├── isapitst.def
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── udhisapi.cpp
│   │   │   ├── udhisapi.def
│   │   │   ├── udhisapi.rc
│   │   │   ├── udhiutil.cpp
│   │   │   ├── udhiutil.h
│   │   │   ├── udres.h
│   │   │   ├── validatesoap.cpp
│   │   │   ├── validatesoap.h
│   │   │   └── version.h
│   │   ├── upnpcont/
│   │   │   ├── cont/
│   │   │   │   ├── container.cpp
│   │   │   │   ├── container.h
│   │   │   │   ├── container.rgs
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dll/
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── dllpubdatax.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── upnpcont.def
│   │   │   │   ├── upnpcont.rc
│   │   │   │   └── version.h
│   │   │   ├── exe/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── upnpcont.rc
│   │   │   │   ├── upnpcont.rgs
│   │   │   │   └── version.h
│   │   │   ├── inc/
│   │   │   │   ├── pch.h
│   │   │   │   ├── ucbase.h
│   │   │   │   └── ucres.h
│   │   │   └── dirs
│   │   ├── upnphost/
│   │   │   ├── automationproxy/
│   │   │   │   ├── automationproxy.cpp
│   │   │   │   ├── automationproxy.rgs
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dll/
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── dllpubdatax.c
│   │   │   │   ├── implinc.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── svcmain.cpp
│   │   │   │   ├── test.cpp
│   │   │   │   ├── uhinit.cpp
│   │   │   │   ├── universal_plug___play_device_host_{b63cdb08-24a7-4db6-a0ae-f12a551bf41a}.sld
│   │   │   │   ├── upnphost.cpp
│   │   │   │   ├── upnphost.def
│   │   │   │   ├── upnphost.rc
│   │   │   │   ├── upnphost.rgs
│   │   │   │   └── version.h
│   │   │   ├── evtapi/
│   │   │   │   ├── evtapi.cpp
│   │   │   │   ├── evtdiag.cpp
│   │   │   │   ├── evtobj.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── asp.h
│   │   │   │   ├── auth.h
│   │   │   │   ├── authhlp.h
│   │   │   │   ├── automationproxy.h
│   │   │   │   ├── buffio.h
│   │   │   │   ├── creg.hxx
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── evtapi.h
│   │   │   │   ├── evtdiag.h
│   │   │   │   ├── evtobj.h
│   │   │   │   ├── exetst.h
│   │   │   │   ├── extns.h
│   │   │   │   ├── filters.h
│   │   │   │   ├── httpcomn.h
│   │   │   │   ├── httpd.h
│   │   │   │   ├── log.h
│   │   │   │   ├── request.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── service.h
│   │   │   │   ├── servutil.h
│   │   │   │   ├── svsutil.hxx
│   │   │   │   ├── udhhttp.h
│   │   │   │   ├── uhbase.h
│   │   │   │   ├── uhclsid.h
│   │   │   │   ├── uhinit.h
│   │   │   │   ├── uhres.h
│   │   │   │   ├── uhutil.h
│   │   │   │   ├── vroots.hpp
│   │   │   │   └── winioctl.h
│   │   │   ├── registrar/
│   │   │   │   ├── containermanager.cpp
│   │   │   │   ├── containermanager.h
│   │   │   │   ├── containermanager.rgs
│   │   │   │   ├── descriptionmanager.cpp
│   │   │   │   ├── descriptionmanager.h
│   │   │   │   ├── descriptionmanager.rgs
│   │   │   │   ├── deviceinfo.cpp
│   │   │   │   ├── deviceinfo.h
│   │   │   │   ├── devicemanager.cpp
│   │   │   │   ├── devicemanager.h
│   │   │   │   ├── devicepersistencemanager.cpp
│   │   │   │   ├── devicepersistencemanager.h
│   │   │   │   ├── devicepersistencemanager.rgs
│   │   │   │   ├── dynamiccontentsource.cpp
│   │   │   │   ├── dynamiccontentsource.h
│   │   │   │   ├── dynamiccontentsource.rgs
│   │   │   │   ├── eventingmanager.rgs
│   │   │   │   ├── eventingmanagerdiag.rgs
│   │   │   │   ├── makefile
│   │   │   │   ├── physicaldeviceinfo.cpp
│   │   │   │   ├── physicaldeviceinfo.h
│   │   │   │   ├── provider.cpp
│   │   │   │   ├── provider.h
│   │   │   │   ├── providermanager.cpp
│   │   │   │   ├── providermanager.h
│   │   │   │   ├── regdef.h
│   │   │   │   ├── registrar.cpp
│   │   │   │   ├── registrar.h
│   │   │   │   ├── registrar.rgs
│   │   │   │   ├── serviceinfo.cpp
│   │   │   │   ├── serviceinfo.h
│   │   │   │   ├── sources
│   │   │   │   ├── uhutil.cpp
│   │   │   │   ├── validationmanager.cpp
│   │   │   │   ├── validationmanager.h
│   │   │   │   └── validationmanager.rgs
│   │   │   ├── udhhttp/
│   │   │   │   ├── asp.cpp
│   │   │   │   ├── auth.cpp
│   │   │   │   ├── buffio.cpp
│   │   │   │   ├── callback.cpp
│   │   │   │   ├── extns.cpp
│   │   │   │   ├── filters.cpp
│   │   │   │   ├── httpd.def
│   │   │   │   ├── httpexe.cpp
│   │   │   │   ├── httpmain.cpp
│   │   │   │   ├── isapi.cpp
│   │   │   │   ├── log.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── parser.cpp
│   │   │   │   ├── request.cpp
│   │   │   │   ├── response.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── svsutil.cpp
│   │   │   │   ├── utilmem.cpp
│   │   │   │   ├── utilmemf.cpp
│   │   │   │   ├── utiltree.cpp
│   │   │   │   └── vroots.cpp
│   │   │   ├── dirs
│   │   │   └── upnphost.inf
│   │   ├── upnpreg/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── upnpreg.cpp
│   │   │   ├── upnpreg.rc
│   │   │   └── version.h
│   │   ├── utl2idl/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── utl2idl.cpp
│   │   │   ├── utl2idl.rc
│   │   │   └── version.h
│   │   ├── dirs
│   │   ├── readme.txt
│   │   └── setup.bat
│   ├── inc/
│   │   ├── array.h
│   │   ├── clist.h
│   │   ├── commui.h
│   │   ├── comutility.h
│   │   ├── dbgflags.h
│   │   ├── eventsrv.h
│   │   ├── imports.h
│   │   ├── interfacelist.h
│   │   ├── interfacemanager.h
│   │   ├── interfacetable.h
│   │   ├── list.h
│   │   ├── makefile
│   │   ├── ncatl.h
│   │   ├── ncatlps.h
│   │   ├── ncbase.h
│   │   ├── nccom.h
│   │   ├── ncdebug.h
│   │   ├── ncdefine.h
│   │   ├── ncfile.h
│   │   ├── ncinet.h
│   │   ├── ncinet2.h
│   │   ├── ncmem.h
│   │   ├── ncmsz.h
│   │   ├── ncreg.h
│   │   ├── ncstring.h
│   │   ├── ncui.h
│   │   ├── ncutil.h
│   │   ├── ncxml.h
│   │   ├── pch.h
│   │   ├── sources
│   │   ├── ssdp.idl
│   │   ├── ssdpapi.h
│   │   ├── ssdperror.h
│   │   ├── table.h
│   │   ├── trace.h
│   │   ├── tracetag.h
│   │   ├── ulist.h
│   │   ├── upfile.h
│   │   ├── upnpatl.h
│   │   ├── upnpdbg.ini
│   │   ├── upnpdefs.h
│   │   ├── upnpdid.h
│   │   ├── upsync.h
│   │   ├── upthread.h
│   │   ├── ustring.h
│   │   └── validate.h
│   ├── proto/
│   │   └── ssdp/
│   │       └── network/
│   │           ├── networkmanager.cpp
│   │           └── networkmanager.h
│   ├── setup/
│   │   ├── inst.bat
│   │   └── install.bat
│   ├── ssdp/
│   │   ├── common/
│   │   │   ├── eventsrv/
│   │   │   │   ├── eventsrv.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ssdpnetwork/
│   │   │   │   ├── makefile
│   │   │   │   ├── network.cpp
│   │   │   │   ├── socket.cpp
│   │   │   │   └── sources
│   │   │   ├── ssdpparser/
│   │   │   │   ├── makefile
│   │   │   │   ├── parser.cpp
│   │   │   │   ├── sources
│   │   │   │   └── ssdpparserp.h
│   │   │   ├── ssdpsrv/
│   │   │   │   ├── announce.cpp
│   │   │   │   ├── announce.h
│   │   │   │   ├── cache.cpp
│   │   │   │   ├── cache.h
│   │   │   │   ├── interfacehelper.cpp
│   │   │   │   ├── interfacehelper.h
│   │   │   │   ├── makefile
│   │   │   │   ├── notify.cpp
│   │   │   │   ├── notify.h
│   │   │   │   ├── receivedata.cpp
│   │   │   │   ├── receivedata.h
│   │   │   │   ├── rundown.cpp
│   │   │   │   ├── rundown.h
│   │   │   │   ├── search.cpp
│   │   │   │   ├── search.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── ssdprpc.cpp
│   │   │   │   └── ssdpsrv.rc
│   │   │   ├── ssdptimer/
│   │   │   │   ├── test/
│   │   │   │   │   ├── abc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── test494.cpp
│   │   │   │   │   ├── testcxpt.cpp
│   │   │   │   │   ├── version.h
│   │   │   │   │   └── version.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── ssdptimer.def
│   │   │   │   └── timer.cpp
│   │   │   └── dirs
│   │   ├── inc/
│   │   │   ├── common.h
│   │   │   ├── event.h
│   │   │   ├── list.h
│   │   │   ├── ssdperror.h
│   │   │   ├── ssdpfunc.h
│   │   │   ├── ssdpnetwork.h
│   │   │   ├── ssdpparser.h
│   │   │   ├── ssdpsrv.h
│   │   │   ├── ssdptypes.h
│   │   │   ├── status.h
│   │   │   └── timer.h
│   │   ├── ssdpapi/
│   │   │   ├── cache.cpp
│   │   │   ├── client.acf
│   │   │   ├── client.idl
│   │   │   ├── crt.cpp
│   │   │   ├── makefile
│   │   │   ├── message.cpp
│   │   │   ├── notifyc.cpp
│   │   │   ├── publish.cpp
│   │   │   ├── searchc.cpp
│   │   │   ├── searchc.h
│   │   │   ├── sources
│   │   │   ├── ssdpapi.cpp
│   │   │   ├── ssdpapi.def
│   │   │   ├── ssdpapi.h
│   │   │   ├── ssdpapi.rc
│   │   │   ├── ssdpfuncc.h
│   │   │   ├── ssdptypesc.h
│   │   │   └── version.h
│   │   ├── ssdpsrv/
│   │   │   ├── nt/
│   │   │   │   ├── objd/
│   │   │   │   │   └── i386/
│   │   │   │   │       └── ssdpsrv.sym
│   │   │   │   ├── makefile
│   │   │   │   ├── server.acf
│   │   │   │   ├── server.idl
│   │   │   │   ├── sources
│   │   │   │   ├── ssdpsrv.def
│   │   │   │   ├── system.cpp
│   │   │   │   ├── version.h
│   │   │   │   └── winnt.rc
│   │   │   └── dirs
│   │   └── dirs
│   ├── tools/
│   │   ├── esmon/
│   │   │   ├── esmon.cpp
│   │   │   ├── makefile
│   │   │   ├── mon.cpp
│   │   │   ├── scpdgen.rc
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── inc/
│   │   │   ├── updiag.h
│   │   │   └── util.h
│   │   ├── isapictl/
│   │   │   ├── isapictl.cpp
│   │   │   ├── isapictl.def
│   │   │   ├── isapictl.rc
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── scpdgen/
│   │   │   ├── makefile
│   │   │   ├── scpdgen.cpp
│   │   │   ├── scpdgen.rc
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── updiag/
│   │   │   ├── control.cpp
│   │   │   ├── device.cpp
│   │   │   ├── eventsrc.cpp
│   │   │   ├── makefile
│   │   │   ├── media.cpp
│   │   │   ├── media.h
│   │   │   ├── play.vbs
│   │   │   ├── search.cpp
│   │   │   ├── service.cpp
│   │   │   ├── sources
│   │   │   ├── test.cmd
│   │   │   ├── ucp.cpp
│   │   │   ├── ucp.scr
│   │   │   ├── up.cmd
│   │   │   ├── updiag.cpp
│   │   │   ├── updiag.rc
│   │   │   ├── updiagp.h
│   │   │   └── version.h
│   │   ├── util/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── util.cpp
│   │   ├── validatesd/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── validatesd.cpp
│   │   └── dirs
│   ├── upnp/
│   │   ├── api/
│   │   │   ├── iconutil.cpp
│   │   │   ├── makefile
│   │   │   ├── node.cpp
│   │   │   ├── sources
│   │   │   ├── testtarget.cpp
│   │   │   ├── upnpcommon.cpp
│   │   │   ├── upnpdescriptiondoc.cpp
│   │   │   ├── upnpdevice.cpp
│   │   │   ├── upnpdevicefinder.cpp
│   │   │   ├── upnpdevicenode.cpp
│   │   │   ├── upnpdevices.cpp
│   │   │   ├── upnpdocument.cpp
│   │   │   ├── upnpdocumentbsc.cpp
│   │   │   ├── upnpdocumentctx.cpp
│   │   │   ├── upnpdocumentnotifysink.cpp
│   │   │   ├── upnpenumerator.cpp
│   │   │   ├── upnpservice.cpp
│   │   │   ├── upnpservicenode.cpp
│   │   │   ├── upnpservicenodelist.cpp
│   │   │   ├── upnpservices.cpp
│   │   │   └── upnpxmltags.cpp
│   │   ├── dll/
│   │   │   ├── dlldatax.c
│   │   │   ├── makefile
│   │   │   ├── soaprequest.rgs
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stub.idl
│   │   │   ├── upnp.cpp
│   │   │   ├── upnp.def
│   │   │   ├── upnp.rc
│   │   │   ├── upnp_{75e083bd-0822-4844-a473-9a5a52ae153a}.sld
│   │   │   ├── upnpdescriptiondoc.rgs
│   │   │   ├── upnpdevice.rgs
│   │   │   ├── upnpdevicefinder.rgs
│   │   │   ├── upnpdevices.rgs
│   │   │   ├── upnpps.def
│   │   │   ├── upnpservice.rgs
│   │   │   ├── upnpservices.rgs
│   │   │   └── version.h
│   │   ├── host/
│   │   │   ├── devicehosticssupport.cpp
│   │   │   ├── devicehosticssupport.h
│   │   │   ├── devicehosticssupport.rgs
│   │   │   ├── devicehostsetup.cpp
│   │   │   ├── devicehostsetup.h
│   │   │   ├── devicehostsetup.rgs
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── dlldatax.h
│   │   │   ├── enumhelper.h
│   │   │   ├── iconutil.h
│   │   │   ├── node.h
│   │   │   ├── pch.h
│   │   │   ├── rehy.h
│   │   │   ├── rehyutil.h
│   │   │   ├── resource.h
│   │   │   ├── soapreq.h
│   │   │   ├── soapsink.h
│   │   │   ├── testtarget.h
│   │   │   ├── upnpcommon.h
│   │   │   ├── upnpdescriptiondoc.h
│   │   │   ├── upnpdevice.h
│   │   │   ├── upnpdevicefinder.h
│   │   │   ├── upnpdevicenode.h
│   │   │   ├── upnpdevices.h
│   │   │   ├── upnpdocument.h
│   │   │   ├── upnpdocumentbsc.h
│   │   │   ├── upnpdocumentctx.h
│   │   │   ├── upnpdocumentnotifysink.h
│   │   │   ├── upnpenumerator.h
│   │   │   ├── upnpservice.h
│   │   │   ├── upnpservicenode.h
│   │   │   ├── upnpservicenodelist.h
│   │   │   ├── upnpservices.h
│   │   │   └── upnpxmltags.h
│   │   ├── rehy/
│   │   │   ├── makefile
│   │   │   ├── rehycso.cpp
│   │   │   ├── rehyinv.cpp
│   │   │   ├── rehyqsv.cpp
│   │   │   ├── rehyutil.cpp
│   │   │   ├── soapreq.cpp
│   │   │   ├── soapsink.cpp
│   │   │   └── sources
│   │   ├── test-clients/
│   │   │   ├── downloadctest/
│   │   │   │   ├── res/
│   │   │   │   │   ├── bitmap1.bmp
│   │   │   │   │   ├── bitmap2.bmp
│   │   │   │   │   ├── downloadctest.ico
│   │   │   │   │   ├── downloadctest.rc2
│   │   │   │   │   └── idr_main.ico
│   │   │   │   ├── downloadctest.cpp
│   │   │   │   ├── downloadctest.dsp
│   │   │   │   ├── downloadctest.dsw
│   │   │   │   ├── downloadctest.h
│   │   │   │   ├── downloadctest.rc
│   │   │   │   ├── downloadctestdlg.cpp
│   │   │   │   ├── downloadctestdlg.h
│   │   │   │   ├── propertynotifysink1.cpp
│   │   │   │   ├── propertynotifysink1.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── samplecppclient/
│   │   │   │   └── main.cpp
│   │   │   ├── scripts/
│   │   │   │   ├── control.vbs
│   │   │   │   ├── find-all.vbs
│   │   │   │   ├── player.html
│   │   │   │   ├── playmidi.vbs
│   │   │   │   ├── soaptest.html
│   │   │   │   └── soaptest.js
│   │   │   └── dirs
│   │   └── dirs
│   ├── upnpui/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── upscmn.cpp
│   │   │   └── windutil.cpp
│   │   ├── dll/
│   │   │   ├── clistndn.h
│   │   │   ├── cmdtable.cpp
│   │   │   ├── cmdtable.h
│   │   │   ├── dlldatax.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── foldreg.cpp
│   │   │   ├── icomtarg.cpp
│   │   │   ├── icomtargf.cpp
│   │   │   ├── icontextm.cpp
│   │   │   ├── idelegate.cpp
│   │   │   ├── ienumidl.cpp
│   │   │   ├── iextract.cpp
│   │   │   ├── implinc.cpp
│   │   │   ├── iolewind.cpp
│   │   │   ├── ipersist.cpp
│   │   │   ├── ipersistf.cpp
│   │   │   ├── ipersistf2.cpp
│   │   │   ├── iqinfo.cpp
│   │   │   ├── ishellei.cpp
│   │   │   ├── ishellf.cpp
│   │   │   ├── ishellf2.cpp
│   │   │   ├── makefile
│   │   │   ├── oncommand.cpp
│   │   │   ├── oncommand.h
│   │   │   ├── oncommand_dbg.cpp
│   │   │   ├── oncommand_dbg.h
│   │   │   ├── openfold.cpp
│   │   │   ├── pidlutil.cpp
│   │   │   ├── shutil.cpp
│   │   │   ├── shutil.h
│   │   │   ├── sources
│   │   │   ├── tconst.h
│   │   │   ├── tdevices.cpp
│   │   │   ├── tfind.cpp
│   │   │   ├── tfind.h
│   │   │   ├── tmain.cpp
│   │   │   ├── updpidl.cpp
│   │   │   ├── updpidl.h
│   │   │   ├── upnpfold.cpp
│   │   │   ├── upnpfold.def
│   │   │   ├── upnpfold.h
│   │   │   ├── upnpfold.rc
│   │   │   ├── upnpfold.rgs
│   │   │   ├── upnptray.h
│   │   │   ├── upnptray.rgs
│   │   │   ├── upnpui.def
│   │   │   ├── upsres.h
│   │   │   └── version.h
│   │   ├── idl/
│   │   │   ├── commctrl.idl
│   │   │   ├── makefile
│   │   │   ├── shlobj.idl
│   │   │   ├── sources
│   │   │   └── upnpshell.idl
│   │   ├── inc/
│   │   │   ├── nsbase.h
│   │   │   ├── openfold.h
│   │   │   ├── pch.h
│   │   │   ├── pidlutil.h
│   │   │   ├── stlalgor.h
│   │   │   ├── stlexcep.h
│   │   │   ├── stlfunc.h
│   │   │   ├── stliter.h
│   │   │   ├── stllist.h
│   │   │   ├── stlmap.h
│   │   │   ├── stlmem.h
│   │   │   ├── stlnew.h
│   │   │   ├── stlset.h
│   │   │   ├── stlutil.h
│   │   │   ├── stlvec.h
│   │   │   ├── stlxmem.h
│   │   │   ├── stlxstdd.h
│   │   │   ├── stlxtree.h
│   │   │   ├── stlxutil.h
│   │   │   ├── upclsid.h
│   │   │   ├── upscmn.h
│   │   │   └── windutil.h
│   │   ├── res/
│   │   │   ├── audioplayer.ico
│   │   │   ├── camcorder.ico
│   │   │   ├── digitalsecuritycamera.ico
│   │   │   ├── displaydevice.ico
│   │   │   ├── internetgateway.ico
│   │   │   ├── printerdevice.ico
│   │   │   ├── scannerdevice.ico
│   │   │   ├── upnp_16x16.ico
│   │   │   ├── upnpdevice.ico
│   │   │   └── upnpfold_a.ico
│   │   └── dirs
│   ├── dirs
│   └── makefile.inc
├── winnet/
│   ├── connect.cxx
│   ├── connify.cxx
│   ├── connify.h
│   ├── connperf.cxx
│   ├── credman.cxx
│   ├── enum.cxx
│   ├── fmt.cxx
│   ├── lasterr.cxx
│   ├── makefile
│   ├── makefile.inc
│   ├── mpr.def
│   ├── mpr.rc
│   ├── mpransi.cxx
│   ├── mprbase.cxx
│   ├── mprbase.hxx
│   ├── mprdata.h
│   ├── mprdbg.h
│   ├── mprinit.cxx
│   ├── mprlock.cxx
│   ├── mprlock.hxx
│   ├── mprp.def
│   ├── mprprop.cxx
│   ├── mprreg.cxx
│   ├── mprres.h
│   ├── mprtest.cxx
│   ├── mprui.cxx
│   ├── mprui.h
│   ├── netinfo.cxx
│   ├── precomp.hxx
│   ├── resinfo.cxx
│   ├── sources
│   ├── strbuf.cxx
│   ├── support.cxx
│   ├── tstring.h
│   ├── uniname.cxx
│   └── userdir.cxx
├── wins/
│   ├── componentdef/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wins_component_description.htm
│   │   ├── wins_{0f88680b-a21c-4084-9deb-22215eeab16d}.sld
│   │   ├── winsmon_component_description.htm
│   │   └── winsmon{87986ed8-052d-477e-aa5c-fd23104ed259}.sld
│   ├── idl/
│   │   ├── winsi2.idl
│   │   ├── winsif.idl
│   │   ├── winsimp.h
│   │   └── winsimp.idl
│   ├── mib/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── util.h
│   │   ├── winsmib.c
│   │   ├── winsmib.def
│   │   ├── winsmib.h
│   │   ├── winsmib.rc
│   │   ├── winsmibm.c
│   │   └── winstst.c
│   ├── msgs/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── winsevnt.mc
│   │   └── winsmsg.rc
│   ├── netsh/
│   │   ├── check.c
│   │   ├── check.h
│   │   ├── common.c
│   │   ├── common.h
│   │   ├── dump.c
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── srvrhndl.c
│   │   ├── srvrhndl.h
│   │   ├── srvrmon.c
│   │   ├── srvrmon.h
│   │   ├── strdefs.h
│   │   ├── verify.c
│   │   ├── winshndl.c
│   │   ├── winshndl.h
│   │   ├── winsmon.c
│   │   ├── winsmon.def
│   │   ├── winsmon.h
│   │   └── winsmon.rc
│   ├── perfctrs/
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── install.bat
│   │   ├── makefile
│   │   ├── perfmsg.h
│   │   ├── perfutil.c
│   │   ├── perfutil.h
│   │   ├── perfwins.c
│   │   ├── readme
│   │   ├── remove.bat
│   │   ├── sources
│   │   ├── winsctrs.def
│   │   ├── winsctrs.h
│   │   ├── winsctrs.ini
│   │   ├── winsctrs.rc
│   │   ├── winsctrs.reg
│   │   ├── winsdata.c
│   │   ├── winsdata.h
│   │   ├── winspmin.cmd
│   │   └── winspmrm.cmd
│   ├── rpc/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── readme.txt
│   │   ├── rpcbind.c
│   │   ├── rpcstub.c
│   │   ├── sources
│   │   ├── winscl.c
│   │   ├── winscl.cnt
│   │   ├── winscl.hlp
│   │   ├── winscl.rc
│   │   ├── winsi2.idl
│   │   ├── winsif.acf
│   │   ├── winsif.idl
│   │   ├── winsrpc.def
│   │   └── winsrpc.rc
│   ├── server/
│   │   ├── com/
│   │   │   ├── assoc.c
│   │   │   ├── comm.c
│   │   │   ├── commapi.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── assoc.h
│   │   │   ├── comm.h
│   │   │   ├── nmfilter.h
│   │   │   ├── nms.h
│   │   │   ├── nmschl.h
│   │   │   ├── nmsdb.h
│   │   │   ├── nmsmsgf.h
│   │   │   ├── nmsnmh.h
│   │   │   ├── nmsscv.h
│   │   │   ├── rpl.h
│   │   │   ├── rplmsgf.h
│   │   │   ├── rplpull.h
│   │   │   ├── rplpush.h
│   │   │   ├── wins.h
│   │   │   ├── winscnf.h
│   │   │   ├── winsdbg.h
│   │   │   ├── winsevt.h
│   │   │   ├── winsmsc.h
│   │   │   ├── winsprs.h
│   │   │   ├── winsque.h
│   │   │   ├── winsthd.h
│   │   │   └── winstmm.h
│   │   ├── msc/
│   │   │   ├── makefile
│   │   │   ├── nmfilter.c
│   │   │   ├── sources
│   │   │   ├── winscnf.c
│   │   │   ├── winsevt.c
│   │   │   ├── winsi2.idl
│   │   │   ├── winsif.acf
│   │   │   ├── winsif.idl
│   │   │   ├── winsintf.c
│   │   │   ├── winsmsc.c
│   │   │   ├── winsprs.c
│   │   │   ├── winsque.c
│   │   │   └── winstmm.c
│   │   ├── nms/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nms.c
│   │   │   ├── nmschl.c
│   │   │   ├── nmsdb.c
│   │   │   ├── nmsmsgf.c
│   │   │   ├── nmsnmh.c
│   │   │   ├── nmsscv.c
│   │   │   ├── sources
│   │   │   ├── wins.c
│   │   │   ├── wins.rc
│   │   │   └── winsint.c
│   │   ├── rpl/
│   │   │   ├── makefile
│   │   │   ├── rpl.c
│   │   │   ├── rplmsgf.c
│   │   │   ├── rplpull.c
│   │   │   ├── rplpush.c
│   │   │   └── sources
│   │   └── dirs
│   └── dirs
├── wlbs/
│   ├── api/
│   │   ├── cluster.cpp
│   │   ├── cluster.h
│   │   ├── control.cpp
│   │   ├── control.h
│   │   ├── license.c
│   │   ├── license.h
│   │   ├── log_msgs.mc
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── notification.cpp
│   │   ├── param.h
│   │   ├── params.cpp
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── tracewpp.ini
│   │   ├── version.rc
│   │   ├── wlbsapi.c
│   │   ├── wlbsapi.rc
│   │   ├── wlbsapitest.c
│   │   ├── wlbsapitest.rc
│   │   ├── wlbsctrl.def
│   │   └── wrapper.cpp
│   ├── componentdef/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── network_load_balancing_service_{d7673ca8-f13c-4238-9d0d-abada3387300}.sld
│   │   └── sources
│   ├── control/
│   │   ├── nlb/
│   │   │   ├── control.cpp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── version.rc
│   │   ├── wlbs/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── control.cpp
│   │   ├── dirs
│   │   ├── log_msgs.mc
│   │   ├── makefile.inc
│   │   └── version.rc
│   ├── driver/
│   │   ├── init.c
│   │   ├── init.h
│   │   ├── load.c
│   │   ├── load.h
│   │   ├── log.c
│   │   ├── log.h
│   │   ├── log_msgs.mc
│   │   ├── main.c
│   │   ├── main.h
│   │   ├── makefile
│   │   ├── nic.c
│   │   ├── nic.h
│   │   ├── notes.txt
│   │   ├── params.c
│   │   ├── params.h
│   │   ├── prot.c
│   │   ├── prot.h
│   │   ├── sources
│   │   ├── tcpip.c
│   │   ├── trace.c
│   │   ├── trace.h
│   │   ├── tracewpp.ini
│   │   ├── univ.c
│   │   ├── univ.h
│   │   ├── util.h
│   │   └── version.rc
│   ├── inc/
│   │   ├── debug.h
│   │   ├── tracelog.h
│   │   ├── wlbsiocl.h
│   │   ├── wlbsip.h
│   │   └── wlbsutil.h
│   ├── installpack/
│   │   ├── inf/
│   │   │   ├── netwlbs.inf.eng
│   │   │   ├── netwlbs.inf.fr
│   │   │   ├── netwlbs.inf.ger
│   │   │   └── netwlbs.inf.jpn
│   │   ├── install/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── uninstall/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── dlg.txt
│   │   ├── error.h
│   │   ├── idls.idl
│   │   ├── implinc.cpp
│   │   ├── install.cpp
│   │   ├── list.txt
│   │   ├── pch.h
│   │   ├── readme.txt
│   │   ├── snetcfg.cpp
│   │   ├── snetcfg.h
│   │   ├── snetcfg.rc
│   │   ├── tracelog.cpp
│   │   ├── tracelog.h
│   │   └── uninstall.cpp
│   ├── nlbkd/
│   │   ├── makefile
│   │   ├── nlbkd.c
│   │   ├── nlbkd.def
│   │   ├── nlbkd.h
│   │   ├── nlbkd.rc
│   │   ├── print.c
│   │   ├── print.h
│   │   ├── sources
│   │   ├── utils.c
│   │   └── utils.h
│   ├── nlbmgr/
│   │   ├── exe/
│   │   │   ├── aboutdialog.cpp
│   │   │   ├── aboutdialog.h
│   │   │   ├── application.cpp
│   │   │   ├── application.h
│   │   │   ├── clusterconnectindirectpage.cpp
│   │   │   ├── clusterconnectindirectpage.h
│   │   │   ├── clusterconnectpage.cpp
│   │   │   ├── clusterconnectpage.h
│   │   │   ├── clusterpage.cpp
│   │   │   ├── clusterpage.h
│   │   │   ├── clusterportsdlg.cpp
│   │   │   ├── clusterportsdlg.h
│   │   │   ├── commonclusterpage.cpp
│   │   │   ├── commonclusterpage.h
│   │   │   ├── commonnlb.cpp
│   │   │   ├── commonnlb.h
│   │   │   ├── commonutils.cpp
│   │   │   ├── commonutils.h
│   │   │   ├── datasinki.h
│   │   │   ├── disclaimer.cpp
│   │   │   ├── disclaimer.h
│   │   │   ├── document.cpp
│   │   │   ├── document.h
│   │   │   ├── graph12.ico
│   │   │   ├── hostpage.cpp
│   │   │   ├── hostpage.h
│   │   │   ├── hostportsdlg.cpp
│   │   │   ├── hostportsdlg.h
│   │   │   ├── hostportspage.cpp
│   │   │   ├── hostportspage.h
│   │   │   ├── ico00001.ico
│   │   │   ├── icon1.ico
│   │   │   ├── ipsubnetmaskcontrol.cpp
│   │   │   ├── ipsubnetmaskcontrol.h
│   │   │   ├── leftview.cpp
│   │   │   ├── leftview.h
│   │   │   ├── machineconnectpage.cpp
│   │   │   ├── machineconnectpage.h
│   │   │   ├── mainform.cpp
│   │   │   ├── mainform.h
│   │   │   ├── mainfram.bmp
│   │   │   ├── makefile
│   │   │   ├── managevirtualipspage.cpp
│   │   │   ├── managevirtualipspage.h
│   │   │   ├── mycomp.ico
│   │   │   ├── nethood.ico
│   │   │   ├── nlbmgr.rc
│   │   │   ├── nlbmgrissues.doc
│   │   │   ├── notes.txt
│   │   │   ├── portscontrolpage.cpp
│   │   │   ├── portscontrolpage.h
│   │   │   ├── portspage.cpp
│   │   │   ├── portspage.h
│   │   │   ├── resource.h
│   │   │   ├── resource.rc
│   │   │   ├── resourcestring.cpp
│   │   │   ├── resourcestring.h
│   │   │   ├── rightbottomview.cpp
│   │   │   ├── rightbottomview.h
│   │   │   ├── righttopview.cpp
│   │   │   ├── righttopview.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── inetcfg/
│   │   │   ├── makefile
│   │   │   ├── niccard.cpp
│   │   │   ├── niccard.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── nlbsprov/
│   │   │   ├── common.cpp
│   │   │   ├── common.h
│   │   │   ├── hostserverproto.h
│   │   │   ├── makefile
│   │   │   ├── mnicinfo.cpp
│   │   │   ├── mnicinfo.h
│   │   │   ├── mnlbcluster.cpp
│   │   │   ├── mnlbcluster.h
│   │   │   ├── mnlbexe.cpp
│   │   │   ├── mnlbexe.h
│   │   │   ├── mnlbhost.cpp
│   │   │   ├── mnlbhost.h
│   │   │   ├── mnlbmachine.cpp
│   │   │   ├── mnlbmachine.h
│   │   │   ├── mnlbnetcfg.cpp
│   │   │   ├── mnlbnetcfg.h
│   │   │   ├── mnlbportrule.cpp
│   │   │   ├── mnlbportrule.h
│   │   │   ├── mnlbsetting.cpp
│   │   │   ├── mnlbsetting.h
│   │   │   ├── mnlbuidata.cpp
│   │   │   ├── mnlbuidata.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   └── wlbsctrl.h
│   │   ├── provider/
│   │   │   ├── tests/
│   │   │   │   ├── dot.cmd
│   │   │   │   ├── makefile
│   │   │   │   ├── nlbhost.cpp
│   │   │   │   ├── nlbhost.h
│   │   │   │   ├── nlbhost_ping.cpp
│   │   │   │   ├── notes.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── tmgr.cpp
│   │   │   │   ├── tprov.cpp
│   │   │   │   ├── tprov.h
│   │   │   │   ├── tprov.rc
│   │   │   │   ├── tracewpp.ini
│   │   │   │   ├── wbemcli.txt
│   │   │   │   └── wlbsconfig.txt
│   │   │   ├── cfgutils.cpp
│   │   │   ├── cfgutils.h
│   │   │   ├── maindll.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mnlbprovidersetting.cpp
│   │   │   ├── mnlbprovidersetting.h
│   │   │   ├── myntrtl.h
│   │   │   ├── new.cpp
│   │   │   ├── nlbmprov.def
│   │   │   ├── nlbmprov.mof
│   │   │   ├── nlbsnic.cpp
│   │   │   ├── nlbsnic.h
│   │   │   ├── private.h
│   │   │   ├── sources
│   │   │   ├── sqlwmisample.txt
│   │   │   ├── tracewpp.ini
│   │   │   ├── updatecfg.cpp
│   │   │   ├── updatecfg.h
│   │   │   ├── version.rc
│   │   │   └── xcopy.exclude
│   │   ├── tmgr/
│   │   │   ├── makefile
│   │   │   ├── nlbhost.cpp
│   │   │   ├── nlbhost.h
│   │   │   ├── nlbhost_ping.cpp
│   │   │   ├── notes.txt
│   │   │   ├── nprov.cpp
│   │   │   ├── ping.txt
│   │   │   ├── private.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── tmgr.clw
│   │   │   ├── tmgr.cpp
│   │   │   ├── tmgr.dep
│   │   │   ├── tmgr.dsp
│   │   │   ├── tmgr.dsw
│   │   │   ├── tmgr.mak
│   │   │   ├── tmgr.plg
│   │   │   └── tmgr.rc
│   │   ├── wmibase/
│   │   │   ├── makefile
│   │   │   ├── meventlog.cpp
│   │   │   ├── meventlog.h
│   │   │   ├── mipaddress.cpp
│   │   │   ├── mipaddress.h
│   │   │   ├── mipaddressadmin.cpp
│   │   │   ├── mipaddressadmin.h
│   │   │   ├── mtrace.cpp
│   │   │   ├── mtrace.h
│   │   │   ├── musingcom.cpp
│   │   │   ├── musingcom.h
│   │   │   ├── mwmidefs.h
│   │   │   ├── mwmierror.cpp
│   │   │   ├── mwmierror.h
│   │   │   ├── mwmiinstance.cpp
│   │   │   ├── mwmiinstance.h
│   │   │   ├── mwmiobject.cpp
│   │   │   ├── mwmiobject.h
│   │   │   ├── mwmiparameter.cpp
│   │   │   ├── mwmiparameter.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── wtokens.cpp
│   │   │   └── wtokens.h
│   │   ├── dirs
│   │   └── notes.txt
│   ├── util/
│   │   ├── debugimpl.cpp
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── tracelogimpl.cpp
│   │   └── utils.cpp
│   ├── utilities/
│   │   └── tracing/
│   │       ├── dofmt.cmd
│   │       ├── dolog.cmd
│   │       ├── readme.txt
│   │       └── wlbs.ctl
│   ├── wmi/
│   │   ├── clusterwrapper.cpp
│   │   ├── clusterwrapper.h
│   │   ├── controlwrapper.cpp
│   │   ├── controlwrapper.h
│   │   ├── genlex.cpp
│   │   ├── genlex.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── ntrkcomm.cpp
│   │   ├── ntrkcomm.h
│   │   ├── objpath.cpp
│   │   ├── objpath.h
│   │   ├── opathlex.cpp
│   │   ├── sources
│   │   ├── tracewpp.ini
│   │   ├── utils.cpp
│   │   ├── utils.h
│   │   ├── version.rc
│   │   ├── wlbs_clusclussetting.cpp
│   │   ├── wlbs_clusclussetting.h
│   │   ├── wlbs_cluster.cpp
│   │   ├── wlbs_cluster.h
│   │   ├── wlbs_clustersetting.cpp
│   │   ├── wlbs_clustersetting.h
│   │   ├── wlbs_dllmain.cpp
│   │   ├── wlbs_guids.cpp
│   │   ├── wlbs_mofdata.cpp
│   │   ├── wlbs_mofdata.h
│   │   ├── wlbs_moflists.h
│   │   ├── wlbs_node.cpp
│   │   ├── wlbs_node.h
│   │   ├── wlbs_nodenodesetting.cpp
│   │   ├── wlbs_nodenodesetting.h
│   │   ├── wlbs_nodesetportrule.cpp
│   │   ├── wlbs_nodesetportrule.h
│   │   ├── wlbs_nodesetting.cpp
│   │   ├── wlbs_nodesetting.h
│   │   ├── wlbs_participatingnode.cpp
│   │   ├── wlbs_participatingnode.h
│   │   ├── wlbs_portrule.cpp
│   │   ├── wlbs_portrule.h
│   │   ├── wlbs_prov.def
│   │   ├── wlbs_provclassfac.cpp
│   │   ├── wlbs_provider.cpp
│   │   ├── wlbs_provider.h
│   │   ├── wlbs_root.cpp
│   │   ├── wlbs_root.h
│   │   ├── wlbsprov.dsp
│   │   └── wlbsprov.mof
│   ├── wmi2/
│   │   ├── readme.txt
│   │   ├── wlbs_mofdata.cpp
│   │   ├── wlbs_mofdata.h
│   │   ├── wlbs_moflists.h
│   │   ├── wlbs_node.cpp
│   │   ├── wlbs_nodesetting.cpp
│   │   └── wlbs_portrule.cpp
│   ├── xml/
│   │   ├── main.cpp
│   │   ├── makefile
│   │   ├── microsoftnlb.xml
│   │   ├── nlb-example.xml
│   │   ├── nlb_cluster.h
│   │   ├── nlb_common.cpp
│   │   ├── nlb_common.h
│   │   ├── nlb_host.h
│   │   ├── nlb_portrule.h
│   │   ├── nlb_xmlerror.h
│   │   ├── nlb_xmlparser.cpp
│   │   ├── nlb_xmlparser.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── dirs
│   └── private-changes.txt
├── branch-reasons-and-info.txt
├── dirs
├── makefil0
├── owners.txt
└── project.mk
```
