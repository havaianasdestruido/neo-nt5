# inetsrv/

This tree contains IIS, Message Queuing, indexing/query and language word-breakers. It consumes networking, security, COM and setup infrastructure from other projects. It is distinct from the browser/client code in [`inetcore/`](inetcore.md). [`inetsrv/dirs`](../../inetsrv/dirs) defines this project's build traversal; [the complete catalog](../catalog/inetsrv.md) lists its nested targets and data.

For the detailed component guide, see [agents/components/inetsrv.md](../agents/components/inetsrv.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
inetsrv/
├── iis/
│   ├── admin/
│   │   ├── adsi/
│   │   │   ├── adsiis/
│   │   │   │   ├── iis51/
│   │   │   │   │   ├── globals.cxx
│   │   │   │   │   ├── globdata.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── iis60/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── adsiis.inf
│   │   │   │   ├── adsiisex.hxx
│   │   │   │   ├── cdispmgr.cxx
│   │   │   │   ├── cdispmgr.hxx
│   │   │   │   ├── cenumns.cxx
│   │   │   │   ├── cenumns.hxx
│   │   │   │   ├── cenumobj.cxx
│   │   │   │   ├── cenumobj.hxx
│   │   │   │   ├── cenumsch.cxx
│   │   │   │   ├── cenumsch.hxx
│   │   │   │   ├── cenumt.cxx
│   │   │   │   ├── cenumt.hxx
│   │   │   │   ├── cenumvar.cxx
│   │   │   │   ├── cenumvar.hxx
│   │   │   │   ├── cextmgr.cxx
│   │   │   │   ├── cextmgr.hxx
│   │   │   │   ├── cgenobj.cxx
│   │   │   │   ├── cgenobj.hxx
│   │   │   │   ├── charset.cxx
│   │   │   │   ├── charset.hxx
│   │   │   │   ├── cipsec.cxx
│   │   │   │   ├── cipsec.hxx
│   │   │   │   ├── cipseccf.cxx
│   │   │   │   ├── cipseccf.hxx
│   │   │   │   ├── cmacro.h
│   │   │   │   ├── cmime.cxx
│   │   │   │   ├── cmime.hxx
│   │   │   │   ├── cmimecf.cxx
│   │   │   │   ├── cmimecf.hxx
│   │   │   │   ├── cnamcf.cxx
│   │   │   │   ├── cnamcf.hxx
│   │   │   │   ├── cnamesp.cxx
│   │   │   │   ├── cnamesp.hxx
│   │   │   │   ├── common.cxx
│   │   │   │   ├── common.hxx
│   │   │   │   ├── core.cxx
│   │   │   │   ├── core.hxx
│   │   │   │   ├── cpobj.cxx
│   │   │   │   ├── cpobj.hxx
│   │   │   │   ├── cpobjcf.cxx
│   │   │   │   ├── cpobjcf.hxx
│   │   │   │   ├── cprops.cxx
│   │   │   │   ├── cprops.hxx
│   │   │   │   ├── cprov.cxx
│   │   │   │   ├── cprov.hxx
│   │   │   │   ├── cprovcf.cxx
│   │   │   │   ├── cprovcf.hxx
│   │   │   │   ├── critsec.hxx
│   │   │   │   ├── cschema.cxx
│   │   │   │   ├── cschema.hxx
│   │   │   │   ├── cschobj.cxx
│   │   │   │   ├── cschobj.hxx
│   │   │   │   ├── ctree.cxx
│   │   │   │   ├── ctree.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── extension.cxx
│   │   │   │   ├── extension.hxx
│   │   │   │   ├── fsmacro.h
│   │   │   │   ├── getobj.cxx
│   │   │   │   ├── getobj.hxx
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── globals.hxx
│   │   │   │   ├── globdata.cxx
│   │   │   │   ├── guid.c
│   │   │   │   ├── guid.h
│   │   │   │   ├── iis.def
│   │   │   │   ├── iis.hxx
│   │   │   │   ├── iis.odl
│   │   │   │   ├── iis.rc
│   │   │   │   ├── iis2.h
│   │   │   │   ├── iis2var.cxx
│   │   │   │   ├── iis2var.hxx
│   │   │   │   ├── iiscopy.cxx
│   │   │   │   ├── iiscopy.hxx
│   │   │   │   ├── iisfree.cxx
│   │   │   │   ├── iismrshl.cxx
│   │   │   │   ├── iismrshl.hxx
│   │   │   │   ├── iisres.h
│   │   │   │   ├── iissynid.h
│   │   │   │   ├── iistypes.h
│   │   │   │   ├── iisurshl.cxx
│   │   │   │   ├── iisurshl.hxx
│   │   │   │   ├── imaps.h
│   │   │   │   ├── libmain.cxx
│   │   │   │   ├── macro.h
│   │   │   │   ├── makefil0
│   │   │   │   ├── object.cxx
│   │   │   │   ├── object.hxx
│   │   │   │   ├── parse.cxx
│   │   │   │   ├── parse.hxx
│   │   │   │   ├── pop3s.h
│   │   │   │   ├── schemini.cxx
│   │   │   │   ├── schemini.hxx
│   │   │   │   ├── sconv.hxx
│   │   │   │   ├── sdict.cxx
│   │   │   │   ├── sdict.hxx
│   │   │   │   ├── sec2var.cxx
│   │   │   │   ├── sec2var.hxx
│   │   │   │   ├── sources.inc
│   │   │   │   ├── svrcache.cxx
│   │   │   │   ├── svrcache.hxx
│   │   │   │   ├── var2iis.cxx
│   │   │   │   ├── var2iis.hxx
│   │   │   │   ├── var2sec.cxx
│   │   │   │   └── var2sec.hxx
│   │   │   ├── helper/
│   │   │   │   ├── include/
│   │   │   │   │   ├── ads.hxx
│   │   │   │   │   ├── adstype.h
│   │   │   │   │   ├── caiheap.h
│   │   │   │   │   ├── cdispmgr.hxx
│   │   │   │   │   ├── creden.hxx
│   │   │   │   │   ├── date.hxx
│   │   │   │   │   ├── dswarn.h
│   │   │   │   │   ├── fbstr.hxx
│   │   │   │   │   ├── formcnst.hxx
│   │   │   │   │   ├── formdeb.h
│   │   │   │   │   ├── formtrck.hxx
│   │   │   │   │   ├── heapstat.h
│   │   │   │   │   ├── indunk.hxx
│   │   │   │   │   ├── intf.hxx
│   │   │   │   │   ├── intf2.hxx
│   │   │   │   │   ├── iprops.hxx
│   │   │   │   │   ├── macro.h
│   │   │   │   │   ├── memory.h
│   │   │   │   │   ├── misc.hxx
│   │   │   │   │   ├── netolary.hxx
│   │   │   │   │   ├── nocairo.hxx
│   │   │   │   │   ├── nodll.hxx
│   │   │   │   │   ├── noutil.hxx
│   │   │   │   │   ├── nt4types.hxx
│   │   │   │   │   ├── nwconst.hxx
│   │   │   │   │   ├── nwutils.hxx
│   │   │   │   │   ├── oledbinc.hxx
│   │   │   │   │   ├── oledsdbg.h
│   │   │   │   │   ├── oledserr.h
│   │   │   │   │   ├── pack.hxx
│   │   │   │   │   ├── procs.hxx
│   │   │   │   │   ├── registry.hxx
│   │   │   │   │   ├── rowprov.h
│   │   │   │   │   ├── sconv.hxx
│   │   │   │   │   ├── svcprov.h
│   │   │   │   │   ├── umi.h
│   │   │   │   │   ├── util.hxx
│   │   │   │   │   └── win95.hxx
│   │   │   │   ├── nocairo/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── winnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── alocdbg.cxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── newop.cxx
│   │   │   │   │   ├── oledsdbg.cxx
│   │   │   │   │   ├── otrack.cxx
│   │   │   │   │   ├── otrackp.hxx
│   │   │   │   │   ├── output.c
│   │   │   │   │   ├── printf.h
│   │   │   │   │   ├── symtrans.c
│   │   │   │   │   ├── symtrans.h
│   │   │   │   │   ├── sysmem.cxx
│   │   │   │   │   └── w4io.h
│   │   │   │   ├── noole/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── winnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── creden.cxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── misc.cxx
│   │   │   │   ├── utils/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── winnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── cdispmgr.cxx
│   │   │   │   │   ├── cenum.cxx
│   │   │   │   │   ├── date.cxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── disputil.cxx
│   │   │   │   │   ├── fbstr.cxx
│   │   │   │   │   ├── misc.cxx
│   │   │   │   │   ├── myfile.txt
│   │   │   │   │   ├── netolary.cxx
│   │   │   │   │   ├── pack.cxx
│   │   │   │   │   ├── procs.hxx
│   │   │   │   │   ├── registry.cxx
│   │   │   │   │   ├── stdfact.cxx
│   │   │   │   │   └── variant.cxx
│   │   │   │   ├── dirs
│   │   │   │   ├── oleds.inc
│   │   │   │   └── sources.inc
│   │   │   ├── iisext/
│   │   │   │   ├── common/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── iis51/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── iis60/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── winnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── capool.cxx
│   │   │   │   ├── capool.hxx
│   │   │   │   ├── capoolcf.cxx
│   │   │   │   ├── capoolcf.hxx
│   │   │   │   ├── capools.cxx
│   │   │   │   ├── capools.hxx
│   │   │   │   ├── capoolscf.cxx
│   │   │   │   ├── capoolscf.hxx
│   │   │   │   ├── capp.cxx
│   │   │   │   ├── capp.hxx
│   │   │   │   ├── cappcf.cxx
│   │   │   │   ├── cappcf.hxx
│   │   │   │   ├── ccomp.cxx
│   │   │   │   ├── ccomp.hxx
│   │   │   │   ├── ccompcf.cxx
│   │   │   │   ├── ccompcf.hxx
│   │   │   │   ├── cdispmgr.cxx
│   │   │   │   ├── cdispmgr.hxx
│   │   │   │   ├── cmacro.h
│   │   │   │   ├── common.cxx
│   │   │   │   ├── common.hxx
│   │   │   │   ├── critsec.hxx
│   │   │   │   ├── crmap.cxx
│   │   │   │   ├── crmap.hxx
│   │   │   │   ├── crmapcf.cxx
│   │   │   │   ├── crmapcf.hxx
│   │   │   │   ├── csrv.cxx
│   │   │   │   ├── csrv.hxx
│   │   │   │   ├── csrvcf.cxx
│   │   │   │   ├── csrvcf.hxx
│   │   │   │   ├── cwebservice.cxx
│   │   │   │   ├── cwebservice.hxx
│   │   │   │   ├── cwebservicecf.cxx
│   │   │   │   ├── cwebservicecf.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── extres.h
│   │   │   │   ├── fsmacro.h
│   │   │   │   ├── guid.c
│   │   │   │   ├── guid.h
│   │   │   │   ├── iisext.def
│   │   │   │   ├── iisext.h
│   │   │   │   ├── iisext.hxx
│   │   │   │   ├── iisext.odl
│   │   │   │   ├── iisext.rc
│   │   │   │   ├── libmain.cxx
│   │   │   │   ├── macro.h
│   │   │   │   ├── makefil0
│   │   │   │   ├── parse.cxx
│   │   │   │   ├── parse.hxx
│   │   │   │   ├── property.cxx
│   │   │   │   ├── property.hxx
│   │   │   │   ├── sdict.cxx
│   │   │   │   ├── sdict.hxx
│   │   │   │   ├── svrcache.cxx
│   │   │   │   └── svrcache.hxx
│   │   │   ├── oleds2.0/
│   │   │   │   ├── include/
│   │   │   │   │   ├── ads.hxx
│   │   │   │   │   ├── adsi.h
│   │   │   │   │   ├── adstype.h
│   │   │   │   │   ├── caiheap.h
│   │   │   │   │   ├── cdispmgr.hxx
│   │   │   │   │   ├── creden.hxx
│   │   │   │   │   ├── date.hxx
│   │   │   │   │   ├── fbstr.hxx
│   │   │   │   │   ├── formcnst.hxx
│   │   │   │   │   ├── formdeb.h
│   │   │   │   │   ├── formtrck.hxx
│   │   │   │   │   ├── heapstat.h
│   │   │   │   │   ├── iadsp.h
│   │   │   │   │   ├── intf.hxx
│   │   │   │   │   ├── intf2.hxx
│   │   │   │   │   ├── iprops.hxx
│   │   │   │   │   ├── macro.h
│   │   │   │   │   ├── memory.h
│   │   │   │   │   ├── misc.hxx
│   │   │   │   │   ├── msdatt.h
│   │   │   │   │   ├── netolary.hxx
│   │   │   │   │   ├── nocairo.hxx
│   │   │   │   │   ├── nodll.hxx
│   │   │   │   │   ├── noutil.hxx
│   │   │   │   │   ├── nwconst.hxx
│   │   │   │   │   ├── nwutils.hxx
│   │   │   │   │   ├── oledbinc.hxx
│   │   │   │   │   ├── oledsdbg.h
│   │   │   │   │   ├── oledserr.h
│   │   │   │   │   ├── pack.hxx
│   │   │   │   │   ├── procs.hxx
│   │   │   │   │   ├── registry.hxx
│   │   │   │   │   ├── rowprov.h
│   │   │   │   │   ├── sconv.hxx
│   │   │   │   │   ├── svcprov.h
│   │   │   │   │   ├── util.hxx
│   │   │   │   │   └── win95.hxx
│   │   │   │   ├── types/
│   │   │   │   │   └── activeds.tlb
│   │   │   │   └── win95/
│   │   │   │       ├── charset.c
│   │   │   │       ├── charset.h
│   │   │   │       ├── dirs
│   │   │   │       ├── makefil0
│   │   │   │       ├── nexus.c
│   │   │   │       ├── nexus.h
│   │   │   │       ├── win95.inc
│   │   │   │       ├── win95api.c
│   │   │   │       ├── win95api.h
│   │   │   │       ├── win95reg.c
│   │   │   │       └── win95reg.h
│   │   │   ├── setup/
│   │   │   │   ├── common/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── iis51/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── iis60/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── cschema.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── iischema.def
│   │   │   │   ├── iischema.rc
│   │   │   │   ├── libmain.cxx
│   │   │   │   ├── metacfg.cxx
│   │   │   │   └── schema.h
│   │   │   ├── tests/
│   │   │   │   └── qstest/
│   │   │   │       ├── main.cpp
│   │   │   │       ├── makefile
│   │   │   │       ├── makefile.inc
│   │   │   │       └── sources
│   │   │   └── dirs
│   │   ├── appconfig/
│   │   │   ├── appconf.idl
│   │   │   ├── appconfig.cpp
│   │   │   ├── appconfig.def
│   │   │   ├── appconfig.dsp
│   │   │   ├── appconfig.dsw
│   │   │   ├── appconfig.h
│   │   │   ├── appconfig.rc
│   │   │   ├── aspdebug.cpp
│   │   │   ├── aspdebug.h
│   │   │   ├── aspmain.cpp
│   │   │   ├── aspmain.h
│   │   │   ├── cacheopt.cpp
│   │   │   ├── cacheopt.h
│   │   │   ├── dlldatax.h
│   │   │   ├── exchcontrols.h
│   │   │   ├── iisappconfig.cpp
│   │   │   ├── iisappconfig.h
│   │   │   ├── iisappconfig.rgs
│   │   │   ├── makefile
│   │   │   ├── mappingpage.cpp
│   │   │   ├── mappingpage.h
│   │   │   ├── processopt.cpp
│   │   │   ├── processopt.h
│   │   │   ├── propsheet.cpp
│   │   │   ├── propsheet.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   └── version.rc2
│   │   ├── certmap/
│   │   │   ├── res/
│   │   │   │   ├── authctl.bmp
│   │   │   │   ├── browse.cur
│   │   │   │   ├── certctl.bmp
│   │   │   │   ├── certmapr.rc2
│   │   │   │   ├── check.bmp
│   │   │   │   └── iconinfo.ico
│   │   │   ├── addcert.cpp
│   │   │   ├── amapctl.h
│   │   │   ├── amapppg.h
│   │   │   ├── authctl.cpp
│   │   │   ├── authctl.h
│   │   │   ├── authppg.cpp
│   │   │   ├── authppg.h
│   │   │   ├── brwsdlg.cpp
│   │   │   ├── brwsdlg.h
│   │   │   ├── cauthctl.h
│   │   │   ├── cauthdlg.h
│   │   │   ├── cauthppg.h
│   │   │   ├── certctl.cpp
│   │   │   ├── certctl.h
│   │   │   ├── certmap.cpp
│   │   │   ├── certmap.def
│   │   │   ├── certmap.h
│   │   │   ├── certmap.hm
│   │   │   ├── certmap.odl
│   │   │   ├── certmap.rc
│   │   │   ├── certppg.cpp
│   │   │   ├── certppg.h
│   │   │   ├── chklstct.cpp
│   │   │   ├── chklstct.h
│   │   │   ├── cnfrmpsd.cpp
│   │   │   ├── cnfrmpsd.h
│   │   │   ├── crackcrt.cpp
│   │   │   ├── crackcrt.h
│   │   │   ├── crtmapd.h
│   │   │   ├── ed11maps.cpp
│   │   │   ├── ed11maps.h
│   │   │   ├── editruld.h
│   │   │   ├── edtone11.cpp
│   │   │   ├── edtone11.h
│   │   │   ├── edtrulel.cpp
│   │   │   ├── edtrulel.h
│   │   │   ├── edwldrul.cpp
│   │   │   ├── edwldrul.h
│   │   │   ├── helpmap.h
│   │   │   ├── hotlink.cpp
│   │   │   ├── hotlink.h
│   │   │   ├── keyring.h
│   │   │   ├── listrow.cpp
│   │   │   ├── listrow.h
│   │   │   ├── makefile
│   │   │   ├── makehelp.bat
│   │   │   ├── map11pge.cpp
│   │   │   ├── map11pge.h
│   │   │   ├── mapwpge.cpp
│   │   │   ├── mapwpge.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── wrapmaps.cpp
│   │   │   ├── wrapmaps.h
│   │   │   ├── wrpmbwrp.cpp
│   │   │   ├── wrpmbwrp.h
│   │   │   ├── wwzone.cpp
│   │   │   ├── wwzone.h
│   │   │   ├── wwzthree.cpp
│   │   │   ├── wwzthree.h
│   │   │   ├── wwztwo.cpp
│   │   │   └── wwztwo.h
│   │   ├── certobj/
│   │   │   ├── base64.cpp
│   │   │   ├── base64.h
│   │   │   ├── certificat.cpp
│   │   │   ├── certlog.h
│   │   │   ├── certobj.cpp
│   │   │   ├── certobj.def
│   │   │   ├── certobj.dsp
│   │   │   ├── certobj.dsw
│   │   │   ├── certobj.idl
│   │   │   ├── certobj.rc
│   │   │   ├── certobjlog.cpp
│   │   │   ├── certobjlog.mc
│   │   │   ├── certobjps.def
│   │   │   ├── certobjps.mk
│   │   │   ├── certutil.cpp
│   │   │   ├── certutil.h
│   │   │   ├── dcomperm.cpp
│   │   │   ├── dcomperm.h
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── iiscertobj.cpp
│   │   │   ├── iiscertobj.h
│   │   │   ├── iiscertobj.rgs
│   │   │   ├── iisdebug.h
│   │   │   ├── makefile
│   │   │   ├── password.cpp
│   │   │   ├── password.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   └── version.rc2
│   │   ├── certobjt/
│   │   │   ├── iisdebug.h
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── resource.rc
│   │   │   └── sources
│   │   ├── certwiz/
│   │   │   ├── make_countries/
│   │   │   │   ├── countries.txt
│   │   │   │   ├── make_countries.cpp
│   │   │   │   ├── make_countries.dsp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── res/
│   │   │   │   ├── browse.cur
│   │   │   │   ├── certwizctl.bmp
│   │   │   │   ├── version.rc2
│   │   │   │   ├── welcomeleft.bmp
│   │   │   │   ├── welcomeleft_4bit.bmp
│   │   │   │   └── wiz_top.bmp
│   │   │   ├── base64.cpp
│   │   │   ├── base64.h
│   │   │   ├── bookendpage.cpp
│   │   │   ├── bookendpage.h
│   │   │   ├── certcontentspages.cpp
│   │   │   ├── certcontentspages.h
│   │   │   ├── certexportimport.cpp
│   │   │   ├── certexportimport.h
│   │   │   ├── certificat.cpp
│   │   │   ├── certificat.h
│   │   │   ├── certutil.cpp
│   │   │   ├── certutil.h
│   │   │   ├── certwiz.cpp
│   │   │   ├── certwiz.def
│   │   │   ├── certwiz.dsp
│   │   │   ├── certwiz.dsw
│   │   │   ├── certwiz.h
│   │   │   ├── certwiz.odl
│   │   │   ├── certwiz.rc
│   │   │   ├── certwizctl.cpp
│   │   │   ├── certwizctl.h
│   │   │   ├── choosecatype.cpp
│   │   │   ├── choosecatype.h
│   │   │   ├── choosecertpage.cpp
│   │   │   ├── choosecertpage.h
│   │   │   ├── choosecsppage.cpp
│   │   │   ├── choosecsppage.h
│   │   │   ├── choosefilename.cpp
│   │   │   ├── choosefilename.h
│   │   │   ├── chooseonlinepage.cpp
│   │   │   ├── chooseonlinepage.h
│   │   │   ├── chooseserverpages.cpp
│   │   │   ├── chooseserverpages.h
│   │   │   ├── chooseserversite.cpp
│   │   │   ├── chooseserversite.h
│   │   │   ├── chooseserversitepages.cpp
│   │   │   ├── chooseserversitepages.h
│   │   │   ├── copymovecertremotepage.cpp
│   │   │   ├── copymovecertremotepage.h
│   │   │   ├── countries.rc
│   │   │   ├── countrycombobox.cpp
│   │   │   ├── countrycombobox.h
│   │   │   ├── finalpages.cpp
│   │   │   ├── finalpages.h
│   │   │   ├── geoinfopage.cpp
│   │   │   ├── geoinfopage.h
│   │   │   ├── getwhatpage.cpp
│   │   │   ├── getwhatpage.h
│   │   │   ├── hotlink.cpp
│   │   │   ├── hotlink.h
│   │   │   ├── iisdebug.h
│   │   │   ├── keypasswordpage.cpp
│   │   │   ├── keypasswordpage.h
│   │   │   ├── makefile
│   │   │   ├── managecertpage.cpp
│   │   │   ├── managecertpage.h
│   │   │   ├── mru.cpp
│   │   │   ├── mru.h
│   │   │   ├── netutil.cpp
│   │   │   ├── netutil.h
│   │   │   ├── notdefined.h
│   │   │   ├── orginfopage.cpp
│   │   │   ├── orginfopage.h
│   │   │   ├── resource.h
│   │   │   ├── securitysettingspage.cpp
│   │   │   ├── securitysettingspage.h
│   │   │   ├── sitenamepage.cpp
│   │   │   ├── sitenamepage.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── strutil.cpp
│   │   │   ├── strutil.h
│   │   │   ├── welcomepage.cpp
│   │   │   ├── welcomepage.h
│   │   │   ├── whattodopendingpage.cpp
│   │   │   └── whattodopendingpage.h
│   │   ├── cnfgprts/
│   │   │   ├── res/
│   │   │   │   ├── globe.ico
│   │   │   │   ├── loguictl.bmp
│   │   │   │   ├── ratctl.bmp
│   │   │   │   └── ratlist.bmp
│   │   │   ├── cnfgprts.cpp
│   │   │   ├── cnfgprts.def
│   │   │   ├── cnfgprts.h
│   │   │   ├── cnfgprts.hm
│   │   │   ├── cnfgprts.mak
│   │   │   ├── cnfgprts.odl
│   │   │   ├── cnfgprts.rc
│   │   │   ├── font.cpp
│   │   │   ├── font.h
│   │   │   ├── guid.cpp
│   │   │   ├── helpmap.h
│   │   │   ├── loguictl.cpp
│   │   │   ├── loguictl.h
│   │   │   ├── loguippg.cpp
│   │   │   ├── loguippg.h
│   │   │   ├── makefile
│   │   │   ├── mdobjs.h
│   │   │   ├── metatool.cpp
│   │   │   ├── metatool.h
│   │   │   ├── parserat.cpp
│   │   │   ├── parserat.h
│   │   │   ├── ratadvpg.cpp
│   │   │   ├── ratadvpg.h
│   │   │   ├── ratctl.cpp
│   │   │   ├── ratctl.h
│   │   │   ├── ratdata.cpp
│   │   │   ├── ratdata.h
│   │   │   ├── ratexprd.cpp
│   │   │   ├── ratexprd.h
│   │   │   ├── ratgenpg.cpp
│   │   │   ├── ratgenpg.h
│   │   │   ├── ratppg.cpp
│   │   │   ├── ratppg.h
│   │   │   ├── ratsrvpg.cpp
│   │   │   ├── ratsrvpg.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── common/
│   │   │   ├── res/
│   │   │   │   ├── access.bmp
│   │   │   │   ├── aclusers.bmp
│   │   │   │   ├── authent.ico
│   │   │   │   ├── default.ico
│   │   │   │   ├── denied.ico
│   │   │   │   ├── down.bmp
│   │   │   │   ├── downdis.bmp
│   │   │   │   ├── downfoc.bmp
│   │   │   │   ├── downinv.bmp
│   │   │   │   ├── ftypes.ico
│   │   │   │   ├── granted.ico
│   │   │   │   ├── up.bmp
│   │   │   │   ├── updis.bmp
│   │   │   │   ├── upfoc.bmp
│   │   │   │   └── upinv.bmp
│   │   │   ├── accentry.cpp
│   │   │   ├── accentry.h
│   │   │   ├── common.h
│   │   │   ├── commsg.h
│   │   │   ├── ddxv.cpp
│   │   │   ├── ddxv.h
│   │   │   ├── debugafx.cpp
│   │   │   ├── debugafx.h
│   │   │   ├── dirbrows.cpp
│   │   │   ├── dirbrows.h
│   │   │   ├── guid.cpp
│   │   │   ├── idlg.cpp
│   │   │   ├── idlg.h
│   │   │   ├── iisui.cpp
│   │   │   ├── iisui.def
│   │   │   ├── iisui.dsp
│   │   │   ├── iisui.dsw
│   │   │   ├── iisui.rc
│   │   │   ├── ipa.cpp
│   │   │   ├── ipa.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mdkeys.cpp
│   │   │   ├── mdkeys.h
│   │   │   ├── msg.cpp
│   │   │   ├── msg.h
│   │   │   ├── mtxmsg.mc
│   │   │   ├── objpick.cpp
│   │   │   ├── objpick.h
│   │   │   ├── objplus.cpp
│   │   │   ├── objplus.h
│   │   │   ├── odlbox.cpp
│   │   │   ├── odlbox.h
│   │   │   ├── resource.h
│   │   │   ├── sitesecu.cpp
│   │   │   ├── sitesecu.h
│   │   │   ├── sources
│   │   │   ├── stdafx.h
│   │   │   ├── strfn.cpp
│   │   │   ├── strfn.h
│   │   │   ├── utcls.cpp
│   │   │   ├── utcls.h
│   │   │   ├── wizard.cpp
│   │   │   └── wizard.h
│   │   ├── common2/
│   │   │   ├── common.h
│   │   │   ├── debugatl.cpp
│   │   │   ├── debugatl.h
│   │   │   ├── error.cpp
│   │   │   ├── error.h
│   │   │   ├── filechooser.cpp
│   │   │   ├── filechooser.h
│   │   │   ├── guid.cpp
│   │   │   ├── iiscstring.cpp
│   │   │   ├── iiscstring.h
│   │   │   ├── iisuihelper.cpp
│   │   │   ├── iisuihelper.def
│   │   │   ├── iisuihelper.dsp
│   │   │   ├── iisuihelper.dsw
│   │   │   ├── iisuihelper.rc
│   │   │   ├── inheritancedlg.cpp
│   │   │   ├── inheritancedlg.h
│   │   │   ├── makefile
│   │   │   ├── mdkeys.cpp
│   │   │   ├── mdkeys.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── utcls.cpp
│   │   │   ├── utcls.h
│   │   │   └── version.rc2
│   │   ├── dummy/
│   │   │   ├── fscfg/
│   │   │   │   ├── fscfg.def
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── resource.rcv
│   │   │   │   └── sources
│   │   │   ├── w3scfg/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── resource.rcv
│   │   │   │   ├── sources
│   │   │   │   └── w3scfg.def
│   │   │   └── dirs
│   │   ├── logui/
│   │   │   ├── checkbox.bmp
│   │   │   ├── cnfrmpsd.cpp
│   │   │   ├── cnfrmpsd.h
│   │   │   ├── dcomperm.cpp
│   │   │   ├── dcomperm.h
│   │   │   ├── extndppg.cpp
│   │   │   ├── extndppg.h
│   │   │   ├── guid.cpp
│   │   │   ├── helpmap.h
│   │   │   ├── logadvpg.cpp
│   │   │   ├── logadvpg.h
│   │   │   ├── logextpg.cpp
│   │   │   ├── logextpg.h
│   │   │   ├── loggenpg.cpp
│   │   │   ├── loggenpg.h
│   │   │   ├── logodbc.cpp
│   │   │   ├── logodbc.h
│   │   │   ├── logtools.cpp
│   │   │   ├── logtools.h
│   │   │   ├── logui.cpp
│   │   │   ├── logui.def
│   │   │   ├── logui.h
│   │   │   ├── logui.hm
│   │   │   ├── logui.rc
│   │   │   ├── makefile
│   │   │   ├── metatool.cpp
│   │   │   ├── metatool.h
│   │   │   ├── msftppg.cpp
│   │   │   ├── msftppg.h
│   │   │   ├── ncsappg.cpp
│   │   │   ├── ncsappg.h
│   │   │   ├── odbcppg.cpp
│   │   │   ├── odbcppg.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── uiextnd.cpp
│   │   │   ├── uiextnd.h
│   │   │   ├── uimsft.cpp
│   │   │   ├── uimsft.h
│   │   │   ├── uincsa.cpp
│   │   │   ├── uincsa.h
│   │   │   ├── uiodbc.cpp
│   │   │   └── uiodbc.h
│   │   ├── sitecreator/
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── makefile
│   │   │   ├── safecs.cpp
│   │   │   ├── safecs.h
│   │   │   ├── sitecreator.cpp
│   │   │   ├── sitecreator.dsp
│   │   │   ├── sitecreator.h
│   │   │   ├── sources
│   │   │   └── unicode.h
│   │   ├── snapin/
│   │   │   ├── res/
│   │   │   │   ├── access.bmp
│   │   │   │   ├── aclusers.bmp
│   │   │   │   ├── authent.ico
│   │   │   │   ├── backups.bmp
│   │   │   │   ├── bindings.bmp
│   │   │   │   ├── default.ico
│   │   │   │   ├── denied.ico
│   │   │   │   ├── down.bmp
│   │   │   │   ├── downdis.bmp
│   │   │   │   ├── downfoc.bmp
│   │   │   │   ├── downinv.bmp
│   │   │   │   ├── errors.bmp
│   │   │   │   ├── filters.bmp
│   │   │   │   ├── ftypes.ico
│   │   │   │   ├── granted.ico
│   │   │   │   ├── home.ico
│   │   │   │   ├── imgr16.bmp
│   │   │   │   ├── imgr32.bmp
│   │   │   │   ├── inetmgr.ico
│   │   │   │   ├── ipsecu.ico
│   │   │   │   ├── large_root.bmp
│   │   │   │   ├── ntauto.bmp
│   │   │   │   ├── ntbanner.gif
│   │   │   │   ├── plchead.bmp
│   │   │   │   ├── plcheadd.bmp
│   │   │   │   ├── plchldr.bmp
│   │   │   │   ├── plchldrd.bmp
│   │   │   │   ├── ratings.ico
│   │   │   │   ├── roles.bmp
│   │   │   │   ├── roles_hd.bmp
│   │   │   │   ├── secure.ico
│   │   │   │   ├── shutdown.ico
│   │   │   │   ├── small_root.bmp
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── up.bmp
│   │   │   │   ├── updis.bmp
│   │   │   │   ├── upfoc.bmp
│   │   │   │   ├── upinv.bmp
│   │   │   │   ├── users.bmp
│   │   │   │   ├── web_plchead.bmp
│   │   │   │   └── web_plchldr.bmp
│   │   │   ├── add_app_pool.cpp
│   │   │   ├── add_app_pool.h
│   │   │   ├── anondlg.cpp
│   │   │   ├── anondlg.h
│   │   │   ├── app_pool_sheet.cpp
│   │   │   ├── app_pool_sheet.h
│   │   │   ├── app_pools.cpp
│   │   │   ├── authent.cpp
│   │   │   ├── authent.h
│   │   │   ├── certauth.h
│   │   │   ├── certmap.cpp
│   │   │   ├── certmap.h
│   │   │   ├── certwiz.cpp
│   │   │   ├── certwiz.h
│   │   │   ├── connects.cpp
│   │   │   ├── connects.h
│   │   │   ├── deffs.cpp
│   │   │   ├── deffs.h
│   │   │   ├── defws.cpp
│   │   │   ├── defws.h
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── docum.cpp
│   │   │   ├── docum.h
│   │   │   ├── errordlg.cpp
│   │   │   ├── errordlg.h
│   │   │   ├── errors.cpp
│   │   │   ├── errors.h
│   │   │   ├── facc.cpp
│   │   │   ├── facc.h
│   │   │   ├── filters.cpp
│   │   │   ├── filters.h
│   │   │   ├── fltdlg.cpp
│   │   │   ├── fltdlg.h
│   │   │   ├── fmessage.cpp
│   │   │   ├── fmessage.h
│   │   │   ├── font.cpp
│   │   │   ├── font.h
│   │   │   ├── fsecure.cpp
│   │   │   ├── fsecure.h
│   │   │   ├── fservic.cpp
│   │   │   ├── fservic.h
│   │   │   ├── ftpaddnew.cpp
│   │   │   ├── ftpaddnew.h
│   │   │   ├── ftpsht.cpp
│   │   │   ├── ftpsht.h
│   │   │   ├── fvdir.cpp
│   │   │   ├── fvdir.h
│   │   │   ├── guids.cpp
│   │   │   ├── guids.h
│   │   │   ├── hdrdlg.cpp
│   │   │   ├── hdrdlg.h
│   │   │   ├── httppage.cpp
│   │   │   ├── httppage.h
│   │   │   ├── iis.msc
│   │   │   ├── iisdirectory.cpp
│   │   │   ├── iismachine.cpp
│   │   │   ├── iismbnode.cpp
│   │   │   ├── iisobj.cpp
│   │   │   ├── iisobj.h
│   │   │   ├── iisservice.cpp
│   │   │   ├── iissite.cpp
│   │   │   ├── inetmgr.def
│   │   │   ├── inetmgr.dsp
│   │   │   ├── inetmgr.dsw
│   │   │   ├── inetmgr.idl
│   │   │   ├── inetmgr.manifest
│   │   │   ├── inetmgr.rc
│   │   │   ├── inetmgr.rgs
│   │   │   ├── inetmgrapp.cpp
│   │   │   ├── inetmgrapp.h
│   │   │   ├── inetmgrcomp.cpp
│   │   │   ├── inetmgrps.def
│   │   │   ├── inetprop.cpp
│   │   │   ├── inetprop.h
│   │   │   ├── ipdomdlg.cpp
│   │   │   ├── ipdomdlg.h
│   │   │   ├── logui.cpp
│   │   │   ├── logui.h
│   │   │   ├── machsht.cpp
│   │   │   ├── machsht.h
│   │   │   ├── makefile
│   │   │   ├── metaback.cpp
│   │   │   ├── metaback.h
│   │   │   ├── mime.cpp
│   │   │   ├── mime.h
│   │   │   ├── mmmdlg.cpp
│   │   │   ├── mmmdlg.h
│   │   │   ├── perform.cpp
│   │   │   ├── perform.h
│   │   │   ├── pshed.cpp
│   │   │   ├── pwiz.cpp
│   │   │   ├── pwiz.h
│   │   │   ├── rat.cpp
│   │   │   ├── rat.h
│   │   │   ├── resource.h
│   │   │   ├── scache.cpp
│   │   │   ├── scache.h
│   │   │   ├── seccom.cpp
│   │   │   ├── seccom.h
│   │   │   ├── setperm.cpp
│   │   │   ├── shts.cpp
│   │   │   ├── shts.h
│   │   │   ├── shutdown.cpp
│   │   │   ├── shutdown.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── supdlgs.cpp
│   │   │   ├── supdlgs.h
│   │   │   ├── usersess.cpp
│   │   │   ├── usersess.h
│   │   │   ├── version.rc2
│   │   │   ├── w3accts.cpp
│   │   │   ├── w3accts.h
│   │   │   ├── w3sht.cpp
│   │   │   ├── w3sht.h
│   │   │   ├── wdir.cpp
│   │   │   ├── wdir.h
│   │   │   ├── webaddnew.cpp
│   │   │   ├── webaddnew.h
│   │   │   ├── wfile.cpp
│   │   │   ├── wfile.h
│   │   │   ├── wiztempl.h
│   │   │   ├── wsecure.cpp
│   │   │   ├── wsecure.h
│   │   │   ├── wservic.cpp
│   │   │   ├── wservic.h
│   │   │   ├── wvdir.cpp
│   │   │   └── wvdir.h
│   │   ├── ssltools/
│   │   │   ├── backup.cpp
│   │   │   ├── certupgr.cpp
│   │   │   ├── certupgr.h
│   │   │   ├── makefile
│   │   │   ├── oidenc.h
│   │   │   ├── sources
│   │   │   └── stdafx.h
│   │   ├── w3ext/
│   │   │   ├── res/
│   │   │   │   └── webservice.ico
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── editalias.cpp
│   │   │   ├── editalias.h
│   │   │   ├── makefile
│   │   │   ├── propshellext.cpp
│   │   │   ├── propshellext.h
│   │   │   ├── propshellext.rgs
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── version.rc2
│   │   │   ├── w3ext.cpp
│   │   │   ├── w3ext.def
│   │   │   ├── w3ext.dsp
│   │   │   ├── w3ext.dsw
│   │   │   ├── w3ext.idl
│   │   │   ├── w3ext.manifest
│   │   │   ├── w3ext.rc
│   │   │   ├── w3proppage.cpp
│   │   │   └── w3proppage.h
│   │   ├── wmiprov_dynamic/
│   │   │   ├── mofgen/
│   │   │   │   ├── makefile
│   │   │   │   ├── mofgen.cpp
│   │   │   │   ├── mofgen.h
│   │   │   │   └── sources
│   │   │   ├── provider/
│   │   │   │   ├── iiswmimsg.mc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── wmiutils/
│   │   │   │   ├── genlex.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── objpath.cpp
│   │   │   │   ├── opathlex.cpp
│   │   │   │   ├── providerbase.cpp
│   │   │   │   ├── providerbase.h
│   │   │   │   ├── sources
│   │   │   │   ├── sql_1.cpp
│   │   │   │   ├── sql_1ext.h
│   │   │   │   ├── sqllex.cpp
│   │   │   │   ├── sqllex.h
│   │   │   │   ├── wbemobjectsink.cpp
│   │   │   │   ├── wbemobjectsink.h
│   │   │   │   ├── wbemservices.cpp
│   │   │   │   └── wbemservices.h
│   │   │   ├── adminacl.cpp
│   │   │   ├── adminacl.h
│   │   │   ├── appladmin.cpp
│   │   │   ├── appladmin.h
│   │   │   ├── assocaclace.cpp
│   │   │   ├── assocaclace.h
│   │   │   ├── assocbase.cpp
│   │   │   ├── assocbase.h
│   │   │   ├── assoccomponent.cpp
│   │   │   ├── assoccomponent.h
│   │   │   ├── assocsamelevel.cpp
│   │   │   ├── assocsamelevel.h
│   │   │   ├── certmap.cpp
│   │   │   ├── certmap.h
│   │   │   ├── classfac.cpp
│   │   │   ├── dirs
│   │   │   ├── enum.cpp
│   │   │   ├── enum.h
│   │   │   ├── globalconstants.h
│   │   │   ├── globdata.cpp
│   │   │   ├── hashtable.cpp
│   │   │   ├── hashtable.h
│   │   │   ├── iiscnfgp.h
│   │   │   ├── iisfiles.h
│   │   │   ├── iisprov.cpp
│   │   │   ├── iisprov.dsp
│   │   │   ├── iisprov.h
│   │   │   ├── iisprov.rc
│   │   │   ├── iiswmi.def
│   │   │   ├── iiswmi.mfl
│   │   │   ├── iiswmi.mof
│   │   │   ├── iiswmi_footer.mof
│   │   │   ├── iiswmi_header.mof
│   │   │   ├── instancehelper.cpp
│   │   │   ├── instancehelper.h
│   │   │   ├── ipsecurity.cpp
│   │   │   ├── ipsecurity.h
│   │   │   ├── maindll.cpp
│   │   │   ├── metabase.cpp
│   │   │   ├── metabase.h
│   │   │   ├── mofgen.bat
│   │   │   ├── multiszdata.cpp
│   │   │   ├── multiszdata.h
│   │   │   ├── multiszhelper.cpp
│   │   │   ├── multiszhelper.h
│   │   │   ├── pusher.cpp
│   │   │   ├── pusher.h
│   │   │   ├── queryhelper.cpp
│   │   │   ├── queryhelper.h
│   │   │   ├── schema.h
│   │   │   ├── schemadynamic.cpp
│   │   │   ├── schemadynamic.h
│   │   │   ├── schemaextensions.cpp
│   │   │   ├── schemaextensions.h
│   │   │   ├── smartpointer.h
│   │   │   ├── sources.inc
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── webservicemethod.cpp
│   │   │   └── webservicemethod.h
│   │   ├── dirs
│   │   ├── wrapmb.cpp
│   │   └── wrapmb.h
│   ├── browseinfo/
│   │   ├── bscmake.exe
│   │   ├── gensbrlists.pl
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── config/
│   │   ├── common/
│   │   │   ├── bbt/
│   │   │   │   ├── bbinstr.exe
│   │   │   │   ├── bbopt.exe
│   │   │   │   ├── catalog.cmd
│   │   │   │   ├── fusionperf.exe
│   │   │   │   ├── fusionperf.pdb
│   │   │   │   ├── helloworld.cfg
│   │   │   │   ├── irt30.dll
│   │   │   │   ├── msdis120.dll
│   │   │   │   ├── msvcp70.dll
│   │   │   │   ├── msvcr70.dll
│   │   │   │   ├── vssver.scc
│   │   │   │   └── vulcan11.dll
│   │   │   ├── makedrop/
│   │   │   │   ├── bbt.bat
│   │   │   │   ├── makedropcommon.cmd
│   │   │   │   ├── makedropi386.cmd
│   │   │   │   ├── makedropia64.cmd
│   │   │   │   ├── pick.bat
│   │   │   │   ├── testdbwire.xml
│   │   │   │   └── vssver.scc
│   │   │   ├── catutil.exe
│   │   │   ├── cfgenv.cmd
│   │   │   ├── coffbase.txt
│   │   │   ├── copy_iis.bat
│   │   │   ├── iisenv.cmd
│   │   │   ├── sources.vip
│   │   │   └── vssver.scc
│   │   ├── info/
│   │   │   ├── old/
│   │   │   │   ├── cat42work.xls
│   │   │   │   ├── catalog42_old.mpp
│   │   │   │   ├── config beta 1 workitems.doc
│   │   │   │   ├── project 42 administrative framework.doc
│   │   │   │   └── vssver.scc
│   │   │   ├── appserverconfigrequirements.doc
│   │   │   ├── appsrvcfginterface.doc
│   │   │   ├── astg-urt config status 11-18-99.ppt
│   │   │   ├── automatic history.doc
│   │   │   ├── beta 1 config api.cool
│   │   │   ├── catalog42.mpp
│   │   │   ├── catalog42_old.mpp
│   │   │   ├── catalogevents.doc
│   │   │   ├── change notification.doc
│   │   │   ├── com+ 2.0 configuration system.doc
│   │   │   ├── config .net beta 2.mpp
│   │   │   ├── config acs offsite 1.19.00.ppt
│   │   │   ├── config brownbag.ppt
│   │   │   ├── config error reporting.doc
│   │   │   ├── config schema extensibility.doc
│   │   │   ├── configapiresearch.doc
│   │   │   ├── configuration merge & cookdown.doc
│   │   │   ├── hierarchy & merge interceptors.doc
│   │   │   ├── icatalogerrorlogger spec.doc
│   │   │   ├── iis6 xml metabase - edit while running.doc
│   │   │   ├── iis6 xml metabase - update while running.doc
│   │   │   ├── inferrence rule for catalog meta tables.doc
│   │   │   ├── mergecoordinator.vsd
│   │   │   ├── mergeinterceptor.doc
│   │   │   ├── mergeinterceptor.vsd
│   │   │   ├── modifying meta for the columnmeta table.doc
│   │   │   ├── modifying meta for the tablemeta table.doc
│   │   │   ├── net wmi provider.doc
│   │   │   ├── netwmiprovider.doc
│   │   │   ├── schema & behavior.doc
│   │   │   ├── simpletablesv2.doc
│   │   │   ├── textfilelogger specification.doc
│   │   │   ├── urt application manifest.doc
│   │   │   ├── urt beta 1 api.xls
│   │   │   ├── urt configuration beta 1.doc
│   │   │   ├── urt configuration system architecture.doc
│   │   │   ├── urt configuration system requirements.htm
│   │   │   ├── urt configuration system.ppt
│   │   │   ├── urt configuration.ppt
│   │   │   ├── urtconfdec.doc
│   │   │   ├── urtconfigurationrecipe.doc
│   │   │   ├── using urt config.htm
│   │   │   └── vssver.scc
│   │   ├── lib/
│   │   │   ├── i386/
│   │   │   │   ├── checked/
│   │   │   │   │   ├── icrypt.lib
│   │   │   │   │   ├── iiscrypt.lib
│   │   │   │   │   └── vssver.scc
│   │   │   │   └── free/
│   │   │   │       ├── icrypt.lib
│   │   │   │       ├── iiscrypt.lib
│   │   │   │       └── vssver.scc
│   │   │   └── ia64/
│   │   │       ├── checked/
│   │   │       │   ├── icrypt.lib
│   │   │       │   ├── iiscrypt.lib
│   │   │       │   └── vssver.scc
│   │   │       └── free/
│   │   │           ├── icrypt.lib
│   │   │           ├── iiscrypt.lib
│   │   │           └── vssver.scc
│   │   ├── src/
│   │   │   ├── appcenter/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── acauthutil.h
│   │   │   │   │   ├── acbstr.h
│   │   │   │   │   ├── acerror.h
│   │   │   │   │   ├── acsecurebstr.h
│   │   │   │   │   ├── acserrmsg.h
│   │   │   │   │   ├── acsiputil.h
│   │   │   │   │   ├── acskuinfo.h
│   │   │   │   │   ├── acsmacro.h
│   │   │   │   │   ├── acsmb.h
│   │   │   │   │   ├── acsrtl.h
│   │   │   │   │   ├── appsrvadmlib.h
│   │   │   │   │   ├── buffx.hxx
│   │   │   │   │   ├── cluscmmn.h
│   │   │   │   │   ├── cpppragmas.h
│   │   │   │   │   ├── extclustercmd.h
│   │   │   │   │   ├── findmaster.h
│   │   │   │   │   ├── iadm.h
│   │   │   │   │   ├── impexp.h
│   │   │   │   │   ├── mbx.hxx
│   │   │   │   │   ├── metautil.h
│   │   │   │   │   ├── vssver.scc
│   │   │   │   │   ├── webclussvc.h
│   │   │   │   │   ├── wmicommon.h
│   │   │   │   │   ├── workerclsids.h
│   │   │   │   │   └── xmltags.h
│   │   │   │   ├── lib/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── checked/
│   │   │   │   │   │   │   ├── acsrtl.lib
│   │   │   │   │   │   │   ├── appsrvadmlib.lib
│   │   │   │   │   │   │   ├── cluscmmn.lib
│   │   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   │   └── free/
│   │   │   │   │   │       ├── acsrtl.lib
│   │   │   │   │   │       ├── appsrvadmlib.lib
│   │   │   │   │   │       ├── cluscmmn.lib
│   │   │   │   │   │       └── vssver.scc
│   │   │   │   │   └── ia64/
│   │   │   │   │       ├── checked/
│   │   │   │   │       │   ├── acsrtl.lib
│   │   │   │   │       │   ├── appsrvadmlib.lib
│   │   │   │   │       │   ├── cluscmmn.lib
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       └── free/
│   │   │   │   │           ├── acsrtl.lib
│   │   │   │   │           ├── appsrvadmlib.lib
│   │   │   │   │           ├── cluscmmn.lib
│   │   │   │   │           └── vssver.scc
│   │   │   │   └── wmi/
│   │   │   │       ├── common/
│   │   │   │       │   ├── acprov/
│   │   │   │       │   │   ├── accommon.mof
│   │   │   │       │   │   ├── acprov.mof
│   │   │   │       │   │   ├── changes.txt
│   │   │   │       │   │   ├── clustersvcswr.cpp
│   │   │   │       │   │   ├── clustersvcswr.h
│   │   │   │       │   │   ├── instanceappcenter.cpp
│   │   │   │       │   │   ├── instanceappcenter.h
│   │   │   │       │   │   ├── localconstants.h
│   │   │   │       │   │   ├── makefile
│   │   │   │       │   │   ├── methodprov.cpp
│   │   │   │       │   │   ├── methodprov.h
│   │   │   │       │   │   ├── providerguids.h
│   │   │   │       │   │   ├── resource.h
│   │   │   │       │   │   ├── sources
│   │   │   │       │   │   ├── tracing.reg
│   │   │   │       │   │   └── vssver.scc
│   │   │   │       │   ├── cfgquery.cpp
│   │   │   │       │   ├── cfgquery.h
│   │   │   │       │   ├── cfgrecord.cpp
│   │   │   │       │   ├── cfgrecord.h
│   │   │   │       │   ├── cfgtablemeta.cpp
│   │   │   │       │   ├── cfgtablemeta.h
│   │   │   │       │   ├── classfactory.cpp
│   │   │   │       │   ├── classfactory.h
│   │   │   │       │   ├── enumbase.cpp
│   │   │   │       │   ├── enumbase.h
│   │   │   │       │   ├── impersonate.cpp
│   │   │   │       │   ├── impersonate.h
│   │   │   │       │   ├── instancebase.cpp
│   │   │   │       │   ├── instancebase.h
│   │   │   │       │   ├── instanceprovider.cpp
│   │   │   │       │   ├── instanceprovider.h
│   │   │   │       │   ├── maindll.cpp
│   │   │   │       │   ├── maindll.def
│   │   │   │       │   ├── maindll.h
│   │   │   │       │   ├── methodhelper.cpp
│   │   │   │       │   ├── methodhelper.h
│   │   │   │       │   ├── stringutil.cpp
│   │   │   │       │   ├── stringutil.h
│   │   │   │       │   ├── vssver.scc
│   │   │   │       │   ├── wmihelper.cpp
│   │   │   │       │   ├── wmihelper.h
│   │   │   │       │   ├── wmiobjectpathparser.cpp
│   │   │   │       │   ├── wmiobjectpathparser.h
│   │   │   │       │   ├── wqlparser.cpp
│   │   │   │       │   └── wqlparser.h
│   │   │   │       ├── mofgen/
│   │   │   │       │   ├── acmofgen.cpp
│   │   │   │       │   ├── makefile
│   │   │   │       │   ├── sources
│   │   │   │       │   └── vssver.scc
│   │   │   │       ├── acwmi.mpp
│   │   │   │       ├── the application center wmi provider.doc
│   │   │   │       └── vssver.scc
│   │   │   ├── complib/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── coreschemaextern.h
│   │   │   │   │   ├── corhdr.h
│   │   │   │   │   ├── crtwrap.h
│   │   │   │   │   ├── dbschema.h
│   │   │   │   │   ├── debugmacros.h
│   │   │   │   │   ├── exports.h
│   │   │   │   │   ├── internaldebug.h
│   │   │   │   │   ├── intrinsic.h
│   │   │   │   │   ├── oledbutil.h
│   │   │   │   │   ├── rotate.h
│   │   │   │   │   ├── services.h
│   │   │   │   │   ├── stgapi.h
│   │   │   │   │   ├── tigger.h
│   │   │   │   │   ├── utilcode.h
│   │   │   │   │   ├── utsem.h
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── stgdb/
│   │   │   │   │   ├── comprc.cpp
│   │   │   │   │   ├── comprc.h
│   │   │   │   │   ├── errors.cpp
│   │   │   │   │   ├── errors.h
│   │   │   │   │   ├── globals.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── msdaguid.h
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── oledbutil.cpp
│   │   │   │   │   ├── openclb.cpp
│   │   │   │   │   ├── pagedef.h
│   │   │   │   │   ├── peparse.c
│   │   │   │   │   ├── recordheap.cpp
│   │   │   │   │   ├── recordheap.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── stgconstantdata.h
│   │   │   │   │   ├── stgdatabase.cpp
│   │   │   │   │   ├── stgdatabase.h
│   │   │   │   │   ├── stgdatabasei.h
│   │   │   │   │   ├── stgdb.dsp
│   │   │   │   │   ├── stgdbclassfile.h
│   │   │   │   │   ├── stgdbdatadef.cpp
│   │   │   │   │   ├── stgdbinit.cpp
│   │   │   │   │   ├── stgdbrecords.cpp
│   │   │   │   │   ├── stgdef.h
│   │   │   │   │   ├── stgicr.cpp
│   │   │   │   │   ├── stgicrschema.cpp
│   │   │   │   │   ├── stgindexmanager.cpp
│   │   │   │   │   ├── stgindexmanager.h
│   │   │   │   │   ├── stgindexmanagerbase.h
│   │   │   │   │   ├── stgindexmanageri.h
│   │   │   │   │   ├── stgio.cpp
│   │   │   │   │   ├── stgio.h
│   │   │   │   │   ├── stgopentable.cpp
│   │   │   │   │   ├── stgopentable.h
│   │   │   │   │   ├── stgpool.cpp
│   │   │   │   │   ├── stgpool.h
│   │   │   │   │   ├── stgpooli.cpp
│   │   │   │   │   ├── stgpooli.h
│   │   │   │   │   ├── stgpoolreadonly.cpp
│   │   │   │   │   ├── stgrecordmanager.cpp
│   │   │   │   │   ├── stgrecordmanager.h
│   │   │   │   │   ├── stgrecordmanagerdata.cpp
│   │   │   │   │   ├── stgrecordmanageri.h
│   │   │   │   │   ├── stgrecordmanagerqry.cpp
│   │   │   │   │   ├── stgrecordmanagerwrite.cpp
│   │   │   │   │   ├── stgsave.cpp
│   │   │   │   │   ├── stgschema.cpp
│   │   │   │   │   ├── stgschema.h
│   │   │   │   │   ├── stgsortedindex.cpp
│   │   │   │   │   ├── stgsortedindex.h
│   │   │   │   │   ├── stgsortedindexhelper.cpp
│   │   │   │   │   ├── stgsortedindexhelper.h
│   │   │   │   │   ├── stgtiggerstorage.cpp
│   │   │   │   │   ├── stgtiggerstorage.h
│   │   │   │   │   ├── stgtiggerstream.cpp
│   │   │   │   │   ├── stgtiggerstream.h
│   │   │   │   │   ├── stgtsicr.cpp
│   │   │   │   │   ├── stgusersection.cpp
│   │   │   │   │   ├── stgusersection.h
│   │   │   │   │   ├── vmstructarray.cpp
│   │   │   │   │   ├── vmstructarray.h
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── utilcode/
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── internaldebug.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makepath.cpp
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── regutil.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── splitpat.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── utf.cpp
│   │   │   │   │   ├── utf.h
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   ├── utilcode.dsp
│   │   │   │   │   ├── utsem.cpp
│   │   │   │   │   ├── vssver.scc
│   │   │   │   │   └── winfix.cpp
│   │   │   │   ├── dirs
│   │   │   │   └── vssver.scc
│   │   │   ├── core/
│   │   │   │   ├── catinproc/
│   │   │   │   │   ├── catinproc.cpp
│   │   │   │   │   ├── catinproc.def
│   │   │   │   │   ├── catinproc.rc
│   │   │   │   │   ├── catinproc.rc2
│   │   │   │   │   ├── catwire.xml
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── catinproc_appcenter/
│   │   │   │   │   ├── appcenterwire.xml
│   │   │   │   │   ├── catinproc.cpp
│   │   │   │   │   ├── catinproc.def
│   │   │   │   │   ├── catinproc.rc
│   │   │   │   │   ├── catinproc.rc2
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── catinproc_iiscfg/
│   │   │   │   │   ├── catinproc.cpp
│   │   │   │   │   ├── catinproc.def
│   │   │   │   │   ├── catinproc.rc
│   │   │   │   │   ├── catinproc.rc2
│   │   │   │   │   ├── iiswire.xml
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── catinproc_testcfg/
│   │   │   │   │   ├── catinproc.cpp
│   │   │   │   │   ├── catinproc.def
│   │   │   │   │   ├── catinproc.rc
│   │   │   │   │   ├── catinproc.rc2
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── testdbwire.xml
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── catinproc_urtcfg/
│   │   │   │   │   ├── catinproc.cpp
│   │   │   │   │   ├── catinproc.def
│   │   │   │   │   ├── catinproc.rc
│   │   │   │   │   ├── catinproc.rc2
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── netfxcfg.rgm
│   │   │   │   │   ├── netfxcfg.rgs
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── urtspecific.cpp
│   │   │   │   │   ├── urtwire.xml
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── catutil/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── dispenser/
│   │   │   │   │   ├── cdllmap.cpp
│   │   │   │   │   ├── cshell.cpp
│   │   │   │   │   ├── cshell.h
│   │   │   │   │   ├── cshellqi.cpp
│   │   │   │   │   ├── cstdisp.cpp
│   │   │   │   │   ├── cstdisp.h
│   │   │   │   │   ├── cstdispqi.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── entrypoint/
│   │   │   │   │   ├── amap.cpp
│   │   │   │   │   ├── amap.h
│   │   │   │   │   ├── createdispenser.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── safecs.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── eventmgr/
│   │   │   │   │   ├── delta.cpp
│   │   │   │   │   ├── delta.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── postprocess.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stevent.cpp
│   │   │   │   │   ├── stevent.h
│   │   │   │   │   ├── undefs.h
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── eventtable/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sltevent.cpp
│   │   │   │   │   ├── sltevent.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── fastcache/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sdtfst.cpp
│   │   │   │   │   ├── sdtfst_com.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── filechng/
│   │   │   │   │   ├── filechng.cpp
│   │   │   │   │   ├── filechng.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── schemagen/
│   │   │   │   │   ├── icompilationplugin.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mbschemacompilation.cpp
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── output.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── tcolumnmeta.h
│   │   │   │   │   ├── tcom.h
│   │   │   │   │   ├── tcomcatdataxmlfile.cpp
│   │   │   │   │   ├── tcomcatdataxmlfile.h
│   │   │   │   │   ├── tcomcatmetaxmlfile.cpp
│   │   │   │   │   ├── tcomcatmetaxmlfile.h
│   │   │   │   │   ├── tcomplibcompilationplugin.cpp
│   │   │   │   │   ├── tcomplibcompilationplugin.h
│   │   │   │   │   ├── tdatabasemeta.h
│   │   │   │   │   ├── texception.h
│   │   │   │   │   ├── tfile.cpp
│   │   │   │   │   ├── tfile.h
│   │   │   │   │   ├── tfixedtableheapbuilder.cpp
│   │   │   │   │   ├── tfixedtableheapbuilder.h
│   │   │   │   │   ├── tfixupdll.cpp
│   │   │   │   │   ├── tfixupdll.h
│   │   │   │   │   ├── tfixupheaps.h
│   │   │   │   │   ├── thashedpkindexes.cpp
│   │   │   │   │   ├── thashedpkindexes.h
│   │   │   │   │   ├── thasheduniqueindexes.cpp
│   │   │   │   │   ├── thasheduniqueindexes.h
│   │   │   │   │   ├── theap.h
│   │   │   │   │   ├── thierarchyelement.h
│   │   │   │   │   ├── tindexmeta.h
│   │   │   │   │   ├── tlateschemavalidate.cpp
│   │   │   │   │   ├── tlateschemavalidate.h
│   │   │   │   │   ├── tmbschemageneration.cpp
│   │   │   │   │   ├── tmbschemageneration.h
│   │   │   │   │   ├── tmetabasemetaxmlfile.cpp
│   │   │   │   │   ├── tmetabasemetaxmlfile.h
│   │   │   │   │   ├── tmetainferrence.cpp
│   │   │   │   │   ├── tmetainferrence.h
│   │   │   │   │   ├── tpefixup.cpp
│   │   │   │   │   ├── tpefixup.h
│   │   │   │   │   ├── tpopulatetableschema.cpp
│   │   │   │   │   ├── tpopulatetableschema.h
│   │   │   │   │   ├── tquerymeta.h
│   │   │   │   │   ├── tregistermachineconfigdirectory.cpp
│   │   │   │   │   ├── tregistermachineconfigdirectory.h
│   │   │   │   │   ├── tregisterproductname.cpp
│   │   │   │   │   ├── tregisterproductname.h
│   │   │   │   │   ├── trelationmeta.h
│   │   │   │   │   ├── tschemageneration.cpp
│   │   │   │   │   ├── tschemageneration.h
│   │   │   │   │   ├── ttableinfogeneration.cpp
│   │   │   │   │   ├── ttableinfogeneration.h
│   │   │   │   │   ├── ttablemeta.h
│   │   │   │   │   ├── ttagmeta.h
│   │   │   │   │   ├── twriteschemabin.cpp
│   │   │   │   │   ├── twriteschemabin.h
│   │   │   │   │   ├── txmlfile.cpp
│   │   │   │   │   ├── txmlfile.h
│   │   │   │   │   ├── vssver.scc
│   │   │   │   │   ├── wstring.h
│   │   │   │   │   ├── xmlutility.dsp
│   │   │   │   │   └── xmlutility.h
│   │   │   │   ├── dirs
│   │   │   │   └── vssver.scc
│   │   │   ├── iis/
│   │   │   │   └── metamigrate/
│   │   │   │       ├── makefile
│   │   │   │       ├── metamigrate.cpp
│   │   │   │       ├── sources
│   │   │   │       ├── vssver.scc
│   │   │   │       └── wstring.h
│   │   │   ├── inc/
│   │   │   │   ├── version/
│   │   │   │   │   ├── __file__.ver
│   │   │   │   │   ├── __label__.ver
│   │   │   │   │   ├── __month__.ver
│   │   │   │   │   ├── __official__.ver
│   │   │   │   │   ├── __private__.ver
│   │   │   │   │   ├── __product__.ver
│   │   │   │   │   ├── __year__.ver
│   │   │   │   │   ├── catalog42ver.h
│   │   │   │   │   ├── catalog42ver.ver
│   │   │   │   │   ├── catinproc.h
│   │   │   │   │   ├── catinproc.ver
│   │   │   │   │   ├── compprov.h
│   │   │   │   │   ├── compprov.ver
│   │   │   │   │   ├── config.ver
│   │   │   │   │   ├── configver.h
│   │   │   │   │   ├── management.ver
│   │   │   │   │   ├── managementver.h
│   │   │   │   │   ├── mngdist.ver
│   │   │   │   │   ├── mngdistver.h
│   │   │   │   │   ├── netprovver.h
│   │   │   │   │   ├── netprovver.ver
│   │   │   │   │   ├── vssver.scc
│   │   │   │   │   ├── wminet_utils.ver
│   │   │   │   │   ├── wminet_utilsver.h
│   │   │   │   │   ├── wmisec.ver
│   │   │   │   │   └── wmisecver.h
│   │   │   │   ├── appcentermeta.xml
│   │   │   │   ├── appcntadm.h
│   │   │   │   ├── appexp.sql
│   │   │   │   ├── appexpblobs.h
│   │   │   │   ├── appexpstructs.h
│   │   │   │   ├── array_t.h
│   │   │   │   ├── buffer_t.h
│   │   │   │   ├── buildscript.cmd
│   │   │   │   ├── catalog.idl
│   │   │   │   ├── catalogcollectionwriter.h
│   │   │   │   ├── catalogpropertywriter.h
│   │   │   │   ├── catalogschemawriter.h
│   │   │   │   ├── catmacros.h
│   │   │   │   ├── catmeta.xms
│   │   │   │   ├── catmeta_core.xml
│   │   │   │   ├── catsess.h
│   │   │   │   ├── catsrv.idl
│   │   │   │   ├── cfgarray.h
│   │   │   │   ├── cmpxchg.h
│   │   │   │   ├── comacros.h
│   │   │   │   ├── complib.idl
│   │   │   │   ├── comreg.sql
│   │   │   │   ├── comregblobs.h
│   │   │   │   ├── comregstructs.h
│   │   │   │   ├── comutil.h
│   │   │   │   ├── cor.h
│   │   │   │   ├── coremacros.h
│   │   │   │   ├── corhdr.h
│   │   │   │   ├── correg.h
│   │   │   │   ├── corregservices.h
│   │   │   │   ├── csecutil.h
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dbtrace.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── dtc.h
│   │   │   │   ├── dtcmem.h
│   │   │   │   ├── enum_t.h
│   │   │   │   ├── eventlogger.h
│   │   │   │   ├── fixedtableheap.h
│   │   │   │   ├── functracer.h
│   │   │   │   ├── guidfromname.h
│   │   │   │   ├── hash.h
│   │   │   │   ├── icmprecs.h
│   │   │   │   ├── icmprecsts.h
│   │   │   │   ├── icrypt.hxx
│   │   │   │   ├── iiscblob.h
│   │   │   │   ├── iiscrypt.h
│   │   │   │   ├── iismeta.xml
│   │   │   │   ├── iregnode.h
│   │   │   │   ├── isthelper.h
│   │   │   │   ├── linkable.h
│   │   │   │   ├── locationwriter.h
│   │   │   │   ├── machine.cfg
│   │   │   │   ├── makefile
│   │   │   │   ├── map_t.h
│   │   │   │   ├── mblisten.h
│   │   │   │   ├── mbschemacompilation.h
│   │   │   │   ├── md5.h
│   │   │   │   ├── metaerrors.h
│   │   │   │   ├── metatablestructs.h
│   │   │   │   ├── mmgr.h
│   │   │   │   ├── mofgen.h
│   │   │   │   ├── mtsexcept.h
│   │   │   │   ├── netcfgschema.xml
│   │   │   │   ├── op.sql
│   │   │   │   ├── opblobs.h
│   │   │   │   ├── opstructs.h
│   │   │   │   ├── pefixup.h
│   │   │   │   ├── regcontrol.h
│   │   │   │   ├── remoteutil.h
│   │   │   │   ├── safecs.h
│   │   │   │   ├── sdtclb.h
│   │   │   │   ├── sdtclb4ui.h
│   │   │   │   ├── sdtfst.h
│   │   │   │   ├── shared.h
│   │   │   │   ├── smartpointer.h
│   │   │   │   ├── sources
│   │   │   │   ├── stackdlgids.h
│   │   │   │   ├── svcerr.h
│   │   │   │   ├── svcmem.h
│   │   │   │   ├── svcmsg.mc
│   │   │   │   ├── tableschema.h
│   │   │   │   ├── testdbmeta.xml
│   │   │   │   ├── textfilelogger.h
│   │   │   │   ├── tfilemapping.h
│   │   │   │   ├── tlist.h
│   │   │   │   ├── tmsxmlbase.h
│   │   │   │   ├── transact.h
│   │   │   │   ├── tslist.h
│   │   │   │   ├── txmldocument.h
│   │   │   │   ├── txmlparsedfile.h
│   │   │   │   ├── unicode.h
│   │   │   │   ├── unknown.hxx
│   │   │   │   ├── utlist.h
│   │   │   │   ├── utmem.h
│   │   │   │   ├── utsem.h
│   │   │   │   ├── vencodes.h
│   │   │   │   ├── venstr.h
│   │   │   │   ├── vipinterlockedcompareexchange.h
│   │   │   │   ├── vssver.scc
│   │   │   │   ├── waitfncs.h
│   │   │   │   ├── warningcontrol.h
│   │   │   │   ├── wassec.h
│   │   │   │   ├── winwrap.h
│   │   │   │   ├── writer.h
│   │   │   │   ├── writerglobalhelper.h
│   │   │   │   ├── writerglobals.h
│   │   │   │   ├── wstring.h
│   │   │   │   └── xmlparser.h
│   │   │   ├── plugins/
│   │   │   │   ├── addremoveclear/
│   │   │   │   │   ├── addremoveclearplugin.cpp
│   │   │   │   │   ├── addremoveclearplugin.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── directives/
│   │   │   │   │   ├── dirplug.cpp
│   │   │   │   │   ├── dirplug.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sample1.xml
│   │   │   │   │   ├── sample2.xml
│   │   │   │   │   ├── sample3.xml
│   │   │   │   │   ├── sample4.xml
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── metabasedifferencing/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── metabasedifferencing.cpp
│   │   │   │   │   ├── metabasedifferencing.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── dirs
│   │   │   │   └── vssver.scc
│   │   │   ├── shared/
│   │   │   │   ├── chkstk/
│   │   │   │   │   ├── alpha/
│   │   │   │   │   │   ├── hitchhiker.cpp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── chkstk.asm
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── dbtrace/
│   │   │   │   │   ├── dbtrace.cpp
│   │   │   │   │   ├── dbtrace.dsp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── hash/
│   │   │   │   │   ├── hash.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── mofgen/
│   │   │   │   │   ├── commoninclude.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mofgen.cpp
│   │   │   │   │   ├── mofgen.dsp
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── vssver.scc
│   │   │   │   │   ├── wmiclasses.cpp
│   │   │   │   │   ├── wmiclasses.h
│   │   │   │   │   ├── wmiobjectbase.cpp
│   │   │   │   │   ├── wmiobjectbase.h
│   │   │   │   │   ├── wmiproperties.cpp
│   │   │   │   │   ├── wmiproperties.h
│   │   │   │   │   ├── wmiqualifiers.cpp
│   │   │   │   │   └── wmiqualifiers.h
│   │   │   │   ├── pudebug/
│   │   │   │   │   ├── initwmi.cpp
│   │   │   │   │   ├── initwmi.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pudebug.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── util/
│   │   │   │   │   ├── catalogcollectionwriter.cpp
│   │   │   │   │   ├── catalogpropertywriter.cpp
│   │   │   │   │   ├── catalogschemawriter.cpp
│   │   │   │   │   ├── csecutil.cpp
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── dtcini.cpp
│   │   │   │   │   ├── eventlogger.cpp
│   │   │   │   │   ├── guidfromname.cpp
│   │   │   │   │   ├── linkable.cpp
│   │   │   │   │   ├── locationwriter.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mbschemawriter.cpp
│   │   │   │   │   ├── md5.cpp
│   │   │   │   │   ├── memmgr.cpp
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── scemawriter.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stackdlg.cpp
│   │   │   │   │   ├── stackdlg.h
│   │   │   │   │   ├── stackwalk.cpp
│   │   │   │   │   ├── stackwalk.h
│   │   │   │   │   ├── svcerr.cpp
│   │   │   │   │   ├── textfilelogger.cpp
│   │   │   │   │   ├── tmsxmlbase.cpp
│   │   │   │   │   ├── tslist.cpp
│   │   │   │   │   ├── txmlparsedfile.cpp
│   │   │   │   │   ├── utassert.cpp
│   │   │   │   │   ├── util.dsp
│   │   │   │   │   ├── utsem.cpp
│   │   │   │   │   ├── vssver.scc
│   │   │   │   │   ├── waitfncs.cpp
│   │   │   │   │   ├── wassec.cpp
│   │   │   │   │   ├── writer.cpp
│   │   │   │   │   ├── writerglobalhelper.cpp
│   │   │   │   │   └── writerglobals.cpp
│   │   │   │   ├── dirs
│   │   │   │   └── vssver.scc
│   │   │   ├── stores/
│   │   │   │   ├── asaitable/
│   │   │   │   │   ├── algo.txt
│   │   │   │   │   ├── appcntadm_i.c
│   │   │   │   │   ├── asaitable.cpp
│   │   │   │   │   ├── asaitable.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── traverse.cpp
│   │   │   │   │   ├── traverse.h
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── complibtable/
│   │   │   │   │   ├── clbdtdisp.cpp
│   │   │   │   │   ├── clbdtdisp.h
│   │   │   │   │   ├── cryptohlp.cpp
│   │   │   │   │   ├── cryptohlp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sdtclb.rc
│   │   │   │   │   ├── sdtclb.rc2
│   │   │   │   │   ├── sdtclb_com.cpp
│   │   │   │   │   ├── simpletable.cpp
│   │   │   │   │   ├── simpletable.h
│   │   │   │   │   ├── simpletablec.cpp
│   │   │   │   │   ├── simpletablec.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sthelper.cpp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── errortable/
│   │   │   │   │   ├── errortable.cpp
│   │   │   │   │   ├── errortable.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── fixedschemainterceptor/
│   │   │   │   │   ├── fixedpackedschema.cpp
│   │   │   │   │   ├── fixedpackedschema.h
│   │   │   │   │   ├── fixedpackedschemainterceptor.cpp
│   │   │   │   │   ├── fixedpackedschemainterceptor.h
│   │   │   │   │   ├── fixedpackedschemainterceptor_com.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tableschema.cpp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── fixedtable/
│   │   │   │   │   ├── goremacros.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── metamerge.cpp
│   │   │   │   │   ├── metamerge.h
│   │   │   │   │   ├── sdtfxd.cpp
│   │   │   │   │   ├── sdtfxd.h
│   │   │   │   │   ├── sdtfxd_com.cpp
│   │   │   │   │   ├── sdtfxd_data.cpp
│   │   │   │   │   ├── sdtfxd_data.h
│   │   │   │   │   ├── sdtfxdr.def
│   │   │   │   │   ├── sdtfxdr.rc
│   │   │   │   │   ├── sdtfxdr.rc2
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── memorytable/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sltshp.cpp
│   │   │   │   │   ├── sltshp.def
│   │   │   │   │   ├── sltshp.h
│   │   │   │   │   ├── sltshp.rc
│   │   │   │   │   ├── sltshp.rc2
│   │   │   │   │   ├── sltshp_com.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── mergeinterceptor/
│   │   │   │   │   ├── interceptor/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mc_factory.cpp
│   │   │   │   │   │   ├── mergecoordinator.cpp
│   │   │   │   │   │   ├── mergecoordinator.h
│   │   │   │   │   │   ├── mergeinterceptor.cpp
│   │   │   │   │   │   ├── mergeinterceptor.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stconfigstorewrap.cpp
│   │   │   │   │   │   ├── stconfigstorewrap.h
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── mergers/
│   │   │   │   │   │   ├── listappend.cpp
│   │   │   │   │   │   ├── listappend.h
│   │   │   │   │   │   ├── listmerge.cpp
│   │   │   │   │   │   ├── listmerge.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mergerbase.cpp
│   │   │   │   │   │   ├── mergerbase.h
│   │   │   │   │   │   ├── propertyoverride.cpp
│   │   │   │   │   │   ├── propertyoverride.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── transformers/
│   │   │   │   │   │   ├── appdomaintransformer.cpp
│   │   │   │   │   │   ├── appdomaintransformer.h
│   │   │   │   │   │   ├── configtransformer.cpp
│   │   │   │   │   │   ├── configtransformer.h
│   │   │   │   │   │   ├── filetransformer.cpp
│   │   │   │   │   │   ├── filetransformer.h
│   │   │   │   │   │   ├── localmachinetransformer.cpp
│   │   │   │   │   │   ├── localmachinetransformer.h
│   │   │   │   │   │   ├── localsecuritytransformer.cpp
│   │   │   │   │   │   ├── localsecuritytransformer.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── shelltransformer.cpp
│   │   │   │   │   │   ├── shelltransformer.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── transformerbase.cpp
│   │   │   │   │   │   ├── transformerbase.h
│   │   │   │   │   │   ├── transformerfactory.cpp
│   │   │   │   │   │   ├── transformerfactory.h
│   │   │   │   │   │   ├── usersecuritytransformer.cpp
│   │   │   │   │   │   ├── usersecuritytransformer.h
│   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   ├── webhierarchytransformer.cpp
│   │   │   │   │   │   └── webhierarchytransformer.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── regdb/
│   │   │   │   │   ├── regdbapi/
│   │   │   │   │   │   ├── clbread.cpp
│   │   │   │   │   │   ├── clbread.h
│   │   │   │   │   │   ├── clbwrite.cpp
│   │   │   │   │   │   ├── clbwrite.h
│   │   │   │   │   │   ├── icmprecsts.cpp
│   │   │   │   │   │   ├── icrmap.cpp
│   │   │   │   │   │   ├── icrmap.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   │   ├── regdbapi.cpp
│   │   │   │   │   │   ├── regdbapi.dsp
│   │   │   │   │   │   ├── regdbapi.h
│   │   │   │   │   │   ├── regdbhelper.cpp
│   │   │   │   │   │   ├── regdbquery.cpp
│   │   │   │   │   │   ├── snmap.cpp
│   │   │   │   │   │   ├── snmap.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── regdbapi64/
│   │   │   │   │   │   ├── dummy64.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── regdbbak/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── regdbbak.cpp
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── regdbshared.h
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── xmltable/
│   │   │   │   │   ├── comcatdata.xml
│   │   │   │   │   ├── comcatmeta.schema
│   │   │   │   │   ├── comcatmeta.xml
│   │   │   │   │   ├── filestream.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── metabase_xmltable.cpp
│   │   │   │   │   ├── metabase_xmltable.h
│   │   │   │   │   ├── metabase_xmltable_com.cpp
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── sdtxml.cpp
│   │   │   │   │   ├── sdtxml.def
│   │   │   │   │   ├── sdtxml.dsp
│   │   │   │   │   ├── sdtxml.h
│   │   │   │   │   ├── sdtxml_com.cpp
│   │   │   │   │   ├── sdtxml_data.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stringroutines.cpp
│   │   │   │   │   ├── stringroutines.h
│   │   │   │   │   ├── tcombstr.h
│   │   │   │   │   ├── tfilemapping.h
│   │   │   │   │   ├── tlistofxmldomnodelists.h
│   │   │   │   │   ├── tpublicrowname.h
│   │   │   │   │   ├── txmldomnodelist.h
│   │   │   │   │   ├── unknown.hxx
│   │   │   │   │   ├── vssver.scc
│   │   │   │   │   └── xmlparser.h
│   │   │   │   ├── dirs
│   │   │   │   └── vssver.scc
│   │   │   ├── test/
│   │   │   │   ├── eventtest/
│   │   │   │   │   ├── eventtest.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stconsumer_i.c
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── fastcachetest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── test.cpp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── filechngtest/
│   │   │   │   │   ├── filechange.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── fusionperf/
│   │   │   │   │   ├── fusionperf.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── opntest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── opntest.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── perfsecurity/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── perfsecurity.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tableprovider.h
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── sdtxmltest/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── sdtxmltest.dsp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── simpletest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rk_ev.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── test.cpp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── stconsumer/
│   │   │   │   │   ├── consumer.cpp
│   │   │   │   │   ├── consumer.h
│   │   │   │   │   ├── consumer.rgs
│   │   │   │   │   ├── icon1.ico
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stconsumer.cpp
│   │   │   │   │   ├── stconsumer.def
│   │   │   │   │   ├── stconsumer.dsp
│   │   │   │   │   ├── stconsumer.idl
│   │   │   │   │   ├── stconsumer.rc
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── stest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stest.cpp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── testcookdown/
│   │   │   │   │   ├── apppool.xml
│   │   │   │   │   ├── config.cfg
│   │   │   │   │   ├── config_manager.cxx
│   │   │   │   │   ├── config_manager.h
│   │   │   │   │   ├── configmgr.cpp
│   │   │   │   │   ├── configmgr.h
│   │   │   │   │   ├── expected.log
│   │   │   │   │   ├── machine.cfg
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── test.cpp
│   │   │   │   │   ├── testcfgmgr.cpp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── testmngdist/
│   │   │   │   │   ├── apppool.xml
│   │   │   │   │   ├── corvars.bat
│   │   │   │   │   ├── expected.log
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── testmist.cpp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── tuxtests/
│   │   │   │   │   ├── displayextendeddescription.cpp
│   │   │   │   │   ├── errorlog.cpp
│   │   │   │   │   ├── errorlog.h
│   │   │   │   │   ├── errormacros.h
│   │   │   │   │   ├── globals.cpp
│   │   │   │   │   ├── globals.h
│   │   │   │   │   ├── kato.h
│   │   │   │   │   ├── kato.lib
│   │   │   │   │   ├── losrepopulate.cpp
│   │   │   │   │   ├── losrepopulate.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── main.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mbschematests.cpp
│   │   │   │   │   ├── smartcom.cpp
│   │   │   │   │   ├── smartcom.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── tools.cpp
│   │   │   │   │   ├── tools.h
│   │   │   │   │   ├── tooltalk.lib
│   │   │   │   │   ├── toverwriteallrowstest.cpp
│   │   │   │   │   ├── tux.h
│   │   │   │   │   ├── tuxstress.cpp
│   │   │   │   │   ├── tuxstress.h
│   │   │   │   │   ├── tuxtest.cpp
│   │   │   │   │   ├── tuxtest.h
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── waseventtest/
│   │   │   │   │   ├── consumer.cpp
│   │   │   │   │   ├── consumer.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── vssver.scc
│   │   │   │   │   └── waseventtest.cpp
│   │   │   │   ├── dirs
│   │   │   │   └── vssver.scc
│   │   │   ├── urt/
│   │   │   │   ├── cookdownfrommb/
│   │   │   │   │   ├── cooker.cpp
│   │   │   │   │   ├── cooker.h
│   │   │   │   │   ├── isthelper.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mbappcooker.cpp
│   │   │   │   │   ├── mbappcooker.h
│   │   │   │   │   ├── mbapppoolcooker.cpp
│   │   │   │   │   ├── mbapppoolcooker.h
│   │   │   │   │   ├── mbbasecooker.cpp
│   │   │   │   │   ├── mbbasecooker.h
│   │   │   │   │   ├── mbglobalcooker.cpp
│   │   │   │   │   ├── mbglobalcooker.h
│   │   │   │   │   ├── mbsitecooker.cpp
│   │   │   │   │   ├── mbsitecooker.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── undefs.h
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── dirmon/
│   │   │   │   │   ├── dirmon.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── dtincptr/
│   │   │   │   │   ├── dtincptr.cpp
│   │   │   │   │   ├── dtincptr.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── dtplugin/
│   │   │   │   │   ├── dtplugin.cpp
│   │   │   │   │   ├── dtplugin.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── validatebinding.cpp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── dtwriteincptr/
│   │   │   │   │   ├── dttable.cpp
│   │   │   │   │   ├── dttable.h
│   │   │   │   │   ├── dtwriteincptr.cpp
│   │   │   │   │   ├── dtwriteincptr.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── filelistener/
│   │   │   │   │   ├── listener.cpp
│   │   │   │   │   ├── listener.h
│   │   │   │   │   ├── listenercontroller.cpp
│   │   │   │   │   ├── listenercontroller.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── metabaselistener/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mblisten.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── samples/
│   │   │   │   │   ├── configdataadapter/
│   │   │   │   │   │   ├── configdatasetcommand.cs
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── readme.htm
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── configviewer/
│   │   │   │   │   │   ├── readme_files/
│   │   │   │   │   │   │   ├── filelist.xml
│   │   │   │   │   │   │   ├── image001.png
│   │   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   │   ├── resources/
│   │   │   │   │   │   │   ├── file.ico
│   │   │   │   │   │   │   ├── fileopen.ico
│   │   │   │   │   │   │   ├── folder.ico
│   │   │   │   │   │   │   ├── folderopen.ico
│   │   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   │   ├── catmeta.xms
│   │   │   │   │   │   ├── cfgfiledialog.cs
│   │   │   │   │   │   ├── cfgview.cfg
│   │   │   │   │   │   ├── cfgview.xsd
│   │   │   │   │   │   ├── configviewer.cs
│   │   │   │   │   │   ├── interceptors.xml
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── readme.htm
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── mtest/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mtest.cs
│   │   │   │   │   │   ├── readme.htm
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── webhierarchyinterceptor/
│   │   │   │   │   │   ├── iisadminhelper.cs
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── readme.htm
│   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   ├── webhierarchyinterceptor.cs
│   │   │   │   │   │   └── webhierarchynavigation.cs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.htm
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── wmi/
│   │   │   │   │   ├── cat2mof/
│   │   │   │   │   │   ├── mof/
│   │   │   │   │   │   │   ├── genmfl.bat
│   │   │   │   │   │   │   ├── netfxcfgprov.mfl
│   │   │   │   │   │   │   ├── netfxcfgprov.mof
│   │   │   │   │   │   │   ├── netfxcfgprovm.mof
│   │   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   │   ├── associations.xml
│   │   │   │   │   │   ├── cat2mof.cpp
│   │   │   │   │   │   ├── cat2mof.dsp
│   │   │   │   │   │   ├── cat2mof.dsw
│   │   │   │   │   │   ├── generator.cpp
│   │   │   │   │   │   ├── generator.h
│   │   │   │   │   │   ├── header.mof
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── netprovider/
│   │   │   │   │   │   ├── assocapplication.cpp
│   │   │   │   │   │   ├── assocapplication.h
│   │   │   │   │   │   ├── assocbase.cpp
│   │   │   │   │   │   ├── assocbase.h
│   │   │   │   │   │   ├── assoccatalog.cpp
│   │   │   │   │   │   ├── assoccatalog.h
│   │   │   │   │   │   ├── assocfilehierarchy.cpp
│   │   │   │   │   │   ├── assocfilehierarchy.h
│   │   │   │   │   │   ├── associationhelper.cpp
│   │   │   │   │   │   ├── associationhelper.h
│   │   │   │   │   │   ├── assoclocation.cpp
│   │   │   │   │   │   ├── assoclocation.h
│   │   │   │   │   │   ├── assoctypes.h
│   │   │   │   │   │   ├── assocwebappchild.cpp
│   │   │   │   │   │   ├── assocwebappchild.h
│   │   │   │   │   │   ├── batchdelete.cpp
│   │   │   │   │   │   ├── batchdelete.h
│   │   │   │   │   │   ├── batchupdate.cpp
│   │   │   │   │   │   ├── batchupdate.h
│   │   │   │   │   │   ├── cfgquery.cpp
│   │   │   │   │   │   ├── cfgquery.h
│   │   │   │   │   │   ├── cfgrecord.cpp
│   │   │   │   │   │   ├── cfgrecord.h
│   │   │   │   │   │   ├── cfgtablemeta.cpp
│   │   │   │   │   │   ├── cfgtablemeta.h
│   │   │   │   │   │   ├── classfactory.cpp
│   │   │   │   │   │   ├── classfactory.h
│   │   │   │   │   │   ├── codegrouphelper.cpp
│   │   │   │   │   │   ├── codegrouphelper.h
│   │   │   │   │   │   ├── impersonate.cpp
│   │   │   │   │   │   ├── impersonate.h
│   │   │   │   │   │   ├── instancehelper.cpp
│   │   │   │   │   │   ├── instancehelper.h
│   │   │   │   │   │   ├── instanceprovider.cpp
│   │   │   │   │   │   ├── instanceprovider.h
│   │   │   │   │   │   ├── localconstants.h
│   │   │   │   │   │   ├── maindll.cpp
│   │   │   │   │   │   ├── maindll.def
│   │   │   │   │   │   ├── maindll.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── methodhelper.cpp
│   │   │   │   │   │   ├── methodhelper.h
│   │   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   │   ├── netframeworkprov.h
│   │   │   │   │   │   ├── netfxcfgmof.rgs
│   │   │   │   │   │   ├── netfxcfgprov.rgm
│   │   │   │   │   │   ├── netfxcfgprov.rgs
│   │   │   │   │   │   ├── netprovider.dsp
│   │   │   │   │   │   ├── netprovider.dsw
│   │   │   │   │   │   ├── netprovider.rc
│   │   │   │   │   │   ├── netprovider.rc2
│   │   │   │   │   │   ├── netprovider.sln
│   │   │   │   │   │   ├── netprovider.vcproj
│   │   │   │   │   │   ├── procbatchhelper.cpp
│   │   │   │   │   │   ├── procbatchhelper.h
│   │   │   │   │   │   ├── queryhelper.cpp
│   │   │   │   │   │   ├── queryhelper.h
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stringutil.cpp
│   │   │   │   │   │   ├── stringutil.h
│   │   │   │   │   │   ├── tlist.h
│   │   │   │   │   │   ├── tracing.reg
│   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   ├── webapphelper.cpp
│   │   │   │   │   │   ├── webapphelper.h
│   │   │   │   │   │   ├── webapplicationinfo.cpp
│   │   │   │   │   │   ├── webapplicationinfo.h
│   │   │   │   │   │   ├── wmihelper.cpp
│   │   │   │   │   │   ├── wmihelper.h
│   │   │   │   │   │   ├── wmiobjectpathparser.cpp
│   │   │   │   │   │   ├── wmiobjectpathparser.h
│   │   │   │   │   │   ├── wqlparser.cpp
│   │   │   │   │   │   ├── wqlparser.h
│   │   │   │   │   │   ├── xmlcfgcodegroup.cpp
│   │   │   │   │   │   ├── xmlcfgcodegroup.h
│   │   │   │   │   │   ├── xmlcfgimembershipcondition.cpp
│   │   │   │   │   │   └── xmlcfgimembershipcondition.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── buildmg.cmd
│   │   │   │   ├── dirs
│   │   │   │   ├── master.mak
│   │   │   │   ├── mssccprj.scc
│   │   │   │   ├── sampleenv.cmd
│   │   │   │   ├── updatecat42build.vbs
│   │   │   │   └── vssver.scc
│   │   │   ├── wmi/
│   │   │   │   ├── atl30/
│   │   │   │   │   ├── atlbase.h
│   │   │   │   │   ├── atlcom.h
│   │   │   │   │   ├── atlconv.cpp
│   │   │   │   │   ├── atlconv.h
│   │   │   │   │   ├── atlctl.cpp
│   │   │   │   │   ├── atlctl.h
│   │   │   │   │   ├── atldb.h
│   │   │   │   │   ├── atldbcli.h
│   │   │   │   │   ├── atldbsch.h
│   │   │   │   │   ├── atldef.h
│   │   │   │   │   ├── atlhost.h
│   │   │   │   │   ├── atliface.h
│   │   │   │   │   ├── atliface.idl
│   │   │   │   │   ├── atlimpl.cpp
│   │   │   │   │   ├── atlsnap.h
│   │   │   │   │   ├── atlwin.cpp
│   │   │   │   │   ├── atlwin.h
│   │   │   │   │   ├── license.txt
│   │   │   │   │   ├── statreg.cpp
│   │   │   │   │   ├── statreg.h
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── generator/
│   │   │   │   │   ├── genwmiclass/
│   │   │   │   │   │   ├── genwmiclass.cs
│   │   │   │   │   │   ├── makefile.nowarn
│   │   │   │   │   │   ├── makefile.oldbuild
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   └── wmigenerator/
│   │   │   │   │       ├── makefile
│   │   │   │   │       ├── makefile.inc
│   │   │   │   │       ├── makefile.local
│   │   │   │   │       ├── makefile.nowarn
│   │   │   │   │       ├── sources
│   │   │   │   │       ├── vssver.scc
│   │   │   │   │       └── wmigenerator.cs
│   │   │   │   ├── psdk_inc/
│   │   │   │   │   ├── comdef.h
│   │   │   │   │   ├── comip.h
│   │   │   │   │   ├── comutil.h
│   │   │   │   │   ├── dispex.h
│   │   │   │   │   ├── vssver.scc
│   │   │   │   │   ├── wbemcli.h
│   │   │   │   │   ├── wbemdisp.h
│   │   │   │   │   ├── wbemidl.h
│   │   │   │   │   ├── wbemprov.h
│   │   │   │   │   └── wbemtran.h
│   │   │   │   ├── utils/
│   │   │   │   │   ├── generateautomationtests/
│   │   │   │   │   │   ├── generateautomationtests.cs
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── tlbimptocsharp/
│   │   │   │   │   │   ├── generatewmiinteropclasses.bat
│   │   │   │   │   │   ├── tlbimptocsharp.cs
│   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   └── wmi.idl
│   │   │   │   │   ├── wbemcli/
│   │   │   │   │   │   ├── finalpublickey.snk
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.oldbuild
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   └── wbemcli.tlb
│   │   │   │   │   ├── wminet_utils/
│   │   │   │   │   │   ├── dlldatax.h
│   │   │   │   │   │   ├── eventregistrar.cpp
│   │   │   │   │   │   ├── eventregistrar.h
│   │   │   │   │   │   ├── eventregistrar.rgs
│   │   │   │   │   │   ├── eventsource.cpp
│   │   │   │   │   │   ├── eventsource.h
│   │   │   │   │   │   ├── eventsource.rgs
│   │   │   │   │   │   ├── eventsource2.cpp
│   │   │   │   │   │   ├── eventsource2.h
│   │   │   │   │   │   ├── eventsource2.rgs
│   │   │   │   │   │   ├── eventsourcestatussink.cpp
│   │   │   │   │   │   ├── eventsourcestatussink.h
│   │   │   │   │   │   ├── eventsourcestatussink.rgs
│   │   │   │   │   │   ├── helpers.cpp
│   │   │   │   │   │   ├── helpers.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mofcompiler.cpp
│   │   │   │   │   │   ├── mofcompiler.h
│   │   │   │   │   │   ├── mofcompiler.rgs
│   │   │   │   │   │   ├── regit.js
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   ├── utils.cpp
│   │   │   │   │   │   ├── utils.h
│   │   │   │   │   │   ├── utils.rgs
│   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   ├── wbemcli.tlb
│   │   │   │   │   │   ├── wminet_utils.cpp
│   │   │   │   │   │   ├── wminet_utils.def
│   │   │   │   │   │   ├── wminet_utils.idl
│   │   │   │   │   │   ├── wminet_utils.rc
│   │   │   │   │   │   ├── wminet_utils.rgm
│   │   │   │   │   │   ├── wminet_utils.rgs
│   │   │   │   │   │   ├── wminetutilscp.h
│   │   │   │   │   │   ├── wmisecurityhelper.cpp
│   │   │   │   │   │   ├── wmisecurityhelper.h
│   │   │   │   │   │   ├── wmisecurityhelper.rgs
│   │   │   │   │   │   ├── wmisinkdemultiplexor.cpp
│   │   │   │   │   │   ├── wmisinkdemultiplexor.h
│   │   │   │   │   │   └── wmisinkdemultiplexor.rgs
│   │   │   │   │   ├── wmisec/
│   │   │   │   │   │   ├── dlldatax.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   ├── wbemcli.h
│   │   │   │   │   │   ├── wbemcli.tlb
│   │   │   │   │   │   ├── wmisec.cpp
│   │   │   │   │   │   ├── wmisec.def
│   │   │   │   │   │   ├── wmisec.dsp
│   │   │   │   │   │   ├── wmisec.dsw
│   │   │   │   │   │   ├── wmisec.idl
│   │   │   │   │   │   ├── wmisec.rc
│   │   │   │   │   │   ├── wmisecurityhelper.cpp
│   │   │   │   │   │   ├── wmisecurityhelper.h
│   │   │   │   │   │   ├── wmisecurityhelper.rgs
│   │   │   │   │   │   ├── wmisinkdemultiplexor.cpp
│   │   │   │   │   │   ├── wmisinkdemultiplexor.h
│   │   │   │   │   │   └── wmisinkdemultiplexor.rgs
│   │   │   │   │   ├── wmiutils/
│   │   │   │   │   │   ├── finalpublickey.snk
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.oldbuild
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   └── wmiutils.tlb
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── wmiclient/
│   │   │   │   │   ├── bin/
│   │   │   │   │   │   ├── 1028/
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmiutils.dll
│   │   │   │   │   │   ├── 1031/
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmiutils.dll
│   │   │   │   │   │   ├── 1033/
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmiutils.dll
│   │   │   │   │   │   ├── 1034/
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmiutils.dll
│   │   │   │   │   │   ├── 1036/
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmiutils.dll
│   │   │   │   │   │   ├── 1040/
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmiutils.dll
│   │   │   │   │   │   ├── 1041/
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmiutils.dll
│   │   │   │   │   │   ├── 1042/
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmiutils.dll
│   │   │   │   │   │   ├── 2052/
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmiutils.dll
│   │   │   │   │   │   ├── compprov.dll
│   │   │   │   │   │   ├── compprov.mof
│   │   │   │   │   │   ├── compprov_dynlink.dll
│   │   │   │   │   │   ├── system.management.dll
│   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   ├── wbemclient_v1.dll
│   │   │   │   │   │   ├── wbemclient_v1.il
│   │   │   │   │   │   ├── wbemdc.dll
│   │   │   │   │   │   ├── wbemdc.rgm
│   │   │   │   │   │   ├── wbemdc.rgs
│   │   │   │   │   │   ├── wbemutilities_v1.dll
│   │   │   │   │   │   ├── wmidcad.dll
│   │   │   │   │   │   ├── wmidcad.rgm
│   │   │   │   │   │   ├── wmidcad.rgs
│   │   │   │   │   │   ├── wmisec.dll
│   │   │   │   │   │   ├── wmiutils.dll
│   │   │   │   │   │   ├── wmiutils.rgm
│   │   │   │   │   │   └── wmiutils.rgs
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── instrumentation/
│   │   │   │   │   │   │   ├── assemblynameutility.cs
│   │   │   │   │   │   │   ├── attributes.cs
│   │   │   │   │   │   │   ├── codespit.cs
│   │   │   │   │   │   │   ├── eventsource.cs
│   │   │   │   │   │   │   ├── instrumentation.cs
│   │   │   │   │   │   │   ├── managementinstaller.cs
│   │   │   │   │   │   │   ├── metadatainfo.cs
│   │   │   │   │   │   │   ├── schemamapping.cs
│   │   │   │   │   │   │   ├── schemaregistration.cs
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmicapabilities.cs
│   │   │   │   │   │   ├── interopclasses/
│   │   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   │   └── wmiinterop.cs
│   │   │   │   │   │   ├── assemblyinfo.cs
│   │   │   │   │   │   ├── finalpublickey.snk
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.jeff
│   │   │   │   │   │   ├── makefile.nowarn
│   │   │   │   │   │   ├── makefile.old
│   │   │   │   │   │   ├── makefile.oldbuild
│   │   │   │   │   │   ├── management.rc
│   │   │   │   │   │   ├── managementbaseobject.cs
│   │   │   │   │   │   ├── managementclass.cs
│   │   │   │   │   │   ├── managementeventargs.cs
│   │   │   │   │   │   ├── managementeventwatcher.cs
│   │   │   │   │   │   ├── managementexception.cs
│   │   │   │   │   │   ├── managementnamedvaluecollection.cs
│   │   │   │   │   │   ├── managementobject.cs
│   │   │   │   │   │   ├── managementobjectcollection.cs
│   │   │   │   │   │   ├── managementobjectsearcher.cs
│   │   │   │   │   │   ├── managementoperationwatcher.cs
│   │   │   │   │   │   ├── managementoptions.cs
│   │   │   │   │   │   ├── managementpath.cs
│   │   │   │   │   │   ├── managementquery.cs
│   │   │   │   │   │   ├── managementscope.cs
│   │   │   │   │   │   ├── method.cs
│   │   │   │   │   │   ├── methodset.cs
│   │   │   │   │   │   ├── property.cs
│   │   │   │   │   │   ├── propertyset.cs
│   │   │   │   │   │   ├── qualifier.cs
│   │   │   │   │   │   ├── qualifierset.cs
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── todo.txt
│   │   │   │   │   │   ├── vssver.scc
│   │   │   │   │   │   ├── wmiclient.csproj
│   │   │   │   │   │   ├── wmiclient.sln
│   │   │   │   │   │   ├── wmieventsink.cs
│   │   │   │   │   │   └── wmiutil.cs
│   │   │   │   │   └── test/
│   │   │   │   │       ├── asp+/
│   │   │   │   │       │   └── processes/
│   │   │   │   │       │       ├── assemblyinfo.cs
│   │   │   │   │       │       ├── config.web
│   │   │   │   │       │       ├── processes.csproj
│   │   │   │   │       │       ├── processes.sln
│   │   │   │   │       │       ├── readme.txt
│   │   │   │   │       │       ├── vssver.scc
│   │   │   │   │       │       ├── webform1.aspx
│   │   │   │   │       │       └── webform1.cs
│   │   │   │   │       ├── assocclass/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── assocclass.csproj
│   │   │   │   │       │   ├── assocclass.sln
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── asyncevents/
│   │   │   │   │       │   ├── asyncevents.sln
│   │   │   │   │       │   ├── asyncevents.vbproj
│   │   │   │   │       │   ├── form1.vb
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── asynctest1/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── clienttest.csproj
│   │   │   │   │       │   ├── clienttest.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── classcreate/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── classcreate.csproj
│   │   │   │   │       │   ├── classcreate.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── classenum/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── classenum.csproj
│   │   │   │   │       │   ├── classenum.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── classqualifierenum/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── classqualifierenum.csproj
│   │   │   │   │       │   ├── classqualifierenum.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── collection1/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── collection1.csproj
│   │   │   │   │       │   ├── collection1.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── collectioncopyto/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── collectioncopyto.csproj
│   │   │   │   │       │   ├── collectioncopyto.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── compareto/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── compareto.csproj
│   │   │   │   │       │   ├── compareto.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── component/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── component.csproj
│   │   │   │   │       │   ├── component.sln
│   │   │   │   │       │   ├── form1.cfg
│   │   │   │   │       │   ├── form1.cs
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── context/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── context.csproj
│   │   │   │   │       │   ├── context.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── copyto/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── copyto.csproj
│   │   │   │   │       │   ├── copyto.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── createinstance/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── createinstance.csproj
│   │   │   │   │       │   ├── createinstance.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── delegatethrow/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── delegatethrow.csproj
│   │   │   │   │       │   ├── delegatethrow.sln
│   │   │   │   │       │   ├── form1.cs
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── delegatethrowtest/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── delegatethrow.csproj
│   │   │   │   │       │   ├── delegatethrow.sln
│   │   │   │   │       │   ├── form1.cfg
│   │   │   │   │       │   ├── form1.cs
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── deleteclass/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── deleteclass.csproj
│   │   │   │   │       │   ├── deleteclass.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── enuminstances/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── enumerateinstances.cs
│   │   │   │   │       │   ├── enuminstances.csproj
│   │   │   │   │       │   ├── enuminstances.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── enumprops/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── enumerateproperties.cs
│   │   │   │   │       │   ├── enumprops.csproj
│   │   │   │   │       │   ├── enumprops.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── enumsubclasses/
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── test.cs
│   │   │   │   │       │   ├── test.csproj
│   │   │   │   │       │   ├── test1.cs
│   │   │   │   │       │   ├── vssver.scc
│   │   │   │   │       │   └── wmisetting.cs
│   │   │   │   │       ├── eventwatcherasync/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── eventwatcherasync.csproj
│   │   │   │   │       │   ├── eventwatcherasync.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   ├── timer.mof
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── eventwatcherpolling/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── eventwatcherpolling.csproj
│   │   │   │   │       │   ├── eventwatcherpolling.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── exception/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── exception.csproj
│   │   │   │   │       │   ├── exception.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── iis/
│   │   │   │   │       │   ├── buildvr.bat
│   │   │   │   │       │   ├── iisvroot.cs
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── invokemethod/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── invokemethod.csproj
│   │   │   │   │       │   ├── invokemethod.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── invokemethodasync/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── invokemethodasync.csproj
│   │   │   │   │       │   ├── invokemethodasync.sln
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── jscript/
│   │   │   │   │       │   └── cimomid/
│   │   │   │   │       │       ├── makefile
│   │   │   │   │       │       ├── vssver.scc
│   │   │   │   │       │       └── wmi.js
│   │   │   │   │       ├── noauth/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── noauth.csproj
│   │   │   │   │       │   ├── noauth.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── nspath/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── nspath.csproj
│   │   │   │   │       │   ├── nspath.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── nullcontext/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── nullcontext.csproj
│   │   │   │   │       │   ├── nullcontext.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── pathtest/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── pathtest.csproj
│   │   │   │   │       │   ├── pathtest.sln
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── priv2/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── priv2.csproj
│   │   │   │   │       │   ├── priv2.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── privilegetest/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── privilegetest.csproj
│   │   │   │   │       │   ├── privilegetest.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── processid/
│   │   │   │   │       │   ├── form1.vb
│   │   │   │   │       │   ├── processid.sln
│   │   │   │   │       │   ├── processid.vbproj
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── propertycopyto/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── propertycopyto.csproj
│   │   │   │   │       │   ├── propertycopyto.exe
│   │   │   │   │       │   ├── propertycopyto.sln
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── propertyqualifiersets/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── propqualsets.csproj
│   │   │   │   │       │   ├── propqualsets.sln
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── queryinstances/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── queryinstances.cs
│   │   │   │   │       │   ├── queryinstances.csproj
│   │   │   │   │       │   ├── queryinstances.sln
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── remoteaccess/
│   │   │   │   │       │   ├── form1.vb
│   │   │   │   │       │   ├── remoteaccess.sln
│   │   │   │   │       │   ├── remoteaccess.vbproj
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── scopechange/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   ├── scopechange.csproj
│   │   │   │   │       │   ├── scopechange.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── setvolumename/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── setvolumename.csproj
│   │   │   │   │       │   ├── setvolumename.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── stopevents/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── stopevents.csproj
│   │   │   │   │       │   ├── stopevents.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── sysprop/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── sysprop.csproj
│   │   │   │   │       │   ├── sysprop.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── test1/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   ├── test1.csproj
│   │   │   │   │       │   ├── test1.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── timeout/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── timeout.csproj
│   │   │   │   │       │   ├── timeout.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── traverserelations/
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── readme.txt
│   │   │   │   │       │   ├── traverserelations.cs
│   │   │   │   │       │   ├── traverserelations.csproj
│   │   │   │   │       │   ├── traverserelations.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── useridnullref/
│   │   │   │   │       │   ├── provider/
│   │   │   │   │       │   │   ├── readme.txt
│   │   │   │   │       │   │   ├── userid.dll
│   │   │   │   │       │   │   ├── userid.mof
│   │   │   │   │       │   │   └── vssver.scc
│   │   │   │   │       │   ├── assemblyinfo.cs
│   │   │   │   │       │   ├── class1.cs
│   │   │   │   │       │   ├── useridnullref.csproj
│   │   │   │   │       │   ├── useridnullref.sln
│   │   │   │   │       │   └── vssver.scc
│   │   │   │   │       ├── makefile
│   │   │   │   │       ├── test.cs
│   │   │   │   │       ├── test.csproj
│   │   │   │   │       ├── test.csproj.user
│   │   │   │   │       ├── test1.cs
│   │   │   │   │       └── vssver.scc
│   │   │   │   ├── buildmg.cmd
│   │   │   │   ├── dirs
│   │   │   │   └── vssver.scc
│   │   │   ├── dirs
│   │   │   └── vssver.scc
│   │   ├── dirs
│   │   ├── readme.txt
│   │   └── vssver.scc
│   ├── exe/
│   │   ├── inetimsg.mc
│   │   ├── inetinfo.rc
│   │   ├── main.c
│   │   ├── makefile
│   │   └── sources
│   ├── iisrearc/
│   │   ├── core/
│   │   │   ├── ap/
│   │   │   │   ├── was/
│   │   │   │   │   ├── dll/
│   │   │   │   │   │   ├── archive/
│   │   │   │   │   │   │   ├── createtoken/
│   │   │   │   │   │   │   │   ├── anontoken.txt
│   │   │   │   │   │   │   │   ├── createtoken.txt
│   │   │   │   │   │   │   │   └── guesttoken.txt
│   │   │   │   │   │   │   ├── metabase/
│   │   │   │   │   │   │   │   ├── config_manager.cxx
│   │   │   │   │   │   │   │   └── config_manager.h
│   │   │   │   │   │   │   └── shutdownlist/
│   │   │   │   │   │   │       ├── app_pool.cxx
│   │   │   │   │   │   │       ├── app_pool.h
│   │   │   │   │   │   │       ├── ul_and_worker_manager.cxx
│   │   │   │   │   │   │       └── ul_and_worker_manager.h
│   │   │   │   │   │   ├── app_pool.cxx
│   │   │   │   │   │   ├── app_pool.h
│   │   │   │   │   │   ├── app_pool_table.cxx
│   │   │   │   │   │   ├── app_pool_table.h
│   │   │   │   │   │   ├── application.cxx
│   │   │   │   │   │   ├── application.h
│   │   │   │   │   │   ├── application_table.cxx
│   │   │   │   │   │   ├── application_table.h
│   │   │   │   │   │   ├── com_registration.cxx
│   │   │   │   │   │   ├── config_and_control_manager.cxx
│   │   │   │   │   │   ├── config_and_control_manager.h
│   │   │   │   │   │   ├── config_change.cxx
│   │   │   │   │   │   ├── config_change.h
│   │   │   │   │   │   ├── config_change_sink.cxx
│   │   │   │   │   │   ├── config_change_sink.h
│   │   │   │   │   │   ├── config_manager.cxx
│   │   │   │   │   │   ├── config_manager.h
│   │   │   │   │   │   ├── control_api.cxx
│   │   │   │   │   │   ├── control_api.h
│   │   │   │   │   │   ├── control_api_call.cxx
│   │   │   │   │   │   ├── control_api_call.h
│   │   │   │   │   │   ├── control_api_class_factory.cxx
│   │   │   │   │   │   ├── control_api_class_factory.h
│   │   │   │   │   │   ├── iisw3adm.def
│   │   │   │   │   │   ├── iisw3adm.rc
│   │   │   │   │   │   ├── ipm_io_s.cxx
│   │   │   │   │   │   ├── ipm_io_s.h
│   │   │   │   │   │   ├── job_object.cxx
│   │   │   │   │   │   ├── job_object.h
│   │   │   │   │   │   ├── low_memory_detector.cxx
│   │   │   │   │   │   ├── low_memory_detector.h
│   │   │   │   │   │   ├── main.cxx
│   │   │   │   │   │   ├── main.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── messaging_handler.cxx
│   │   │   │   │   │   ├── messaging_handler.h
│   │   │   │   │   │   ├── perf_manager.cxx
│   │   │   │   │   │   ├── perf_manager.h
│   │   │   │   │   │   ├── perf_virtual_site.cxx
│   │   │   │   │   │   ├── perf_virtual_site.h
│   │   │   │   │   │   ├── perf_virtual_site_table.cxx
│   │   │   │   │   │   ├── perf_virtual_site_table.h
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── todo.txt
│   │   │   │   │   │   ├── ul_and_worker_manager.cxx
│   │   │   │   │   │   ├── ul_and_worker_manager.h
│   │   │   │   │   │   ├── virtual_site.cxx
│   │   │   │   │   │   ├── virtual_site.h
│   │   │   │   │   │   ├── virtual_site_table.cxx
│   │   │   │   │   │   ├── virtual_site_table.h
│   │   │   │   │   │   ├── wasmsg.mc
│   │   │   │   │   │   ├── web_admin_service.cxx
│   │   │   │   │   │   ├── web_admin_service.h
│   │   │   │   │   │   ├── work_dispatch.h
│   │   │   │   │   │   ├── work_item.cxx
│   │   │   │   │   │   ├── work_item.h
│   │   │   │   │   │   ├── work_queue.cxx
│   │   │   │   │   │   ├── work_queue.h
│   │   │   │   │   │   ├── worker_process.cxx
│   │   │   │   │   │   └── worker_process.h
│   │   │   │   │   ├── if/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── w3ctrlps.def
│   │   │   │   │   │   ├── w3ctrlps.idl
│   │   │   │   │   │   └── w3ctrlps.rc
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── baseobj/
│   │   │   │   │   │   │   ├── baseobj.cxx
│   │   │   │   │   │   │   ├── baseobj.rc
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── fakewp/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   │   ├── sausage.c
│   │   │   │   │   │   │   ├── sausage.rc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── upmbtodt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── upmbtodt.cxx
│   │   │   │   │   │   │   └── upmbtodt.rc
│   │   │   │   │   │   ├── w3control/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── w3control.cxx
│   │   │   │   │   │   │   └── w3control.rc
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   └── readme.txt
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── readme.txt
│   │   │   │   ├── dirs
│   │   │   │   └── readme.txt
│   │   │   ├── common/
│   │   │   │   ├── dtext/
│   │   │   │   │   ├── acache.cxx
│   │   │   │   │   ├── cvinfo.h
│   │   │   │   │   ├── dbginet.cxx
│   │   │   │   │   ├── dbgirtl.cxx
│   │   │   │   │   ├── dbglkrh.cxx
│   │   │   │   │   ├── dbglocks.cxx
│   │   │   │   │   ├── dbgthunk.cxx
│   │   │   │   │   ├── dtext.def
│   │   │   │   │   ├── dtext.rc
│   │   │   │   │   ├── dumpoff.cxx
│   │   │   │   │   ├── enumheap.cxx
│   │   │   │   │   ├── enummod.cxx
│   │   │   │   │   ├── enumpageheap.cxx
│   │   │   │   │   ├── exec.cxx
│   │   │   │   │   ├── filter.cxx
│   │   │   │   │   ├── findmod.cxx
│   │   │   │   │   ├── global.cxx
│   │   │   │   │   ├── heap.h
│   │   │   │   │   ├── heapfind.cxx
│   │   │   │   │   ├── heappage.h
│   │   │   │   │   ├── heappagi.h
│   │   │   │   │   ├── heapstat.cxx
│   │   │   │   │   ├── help.cxx
│   │   │   │   │   ├── lkr-ulw3.cpp
│   │   │   │   │   ├── lkrcust.cpp
│   │   │   │   │   ├── lkrcust.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mod.cxx
│   │   │   │   │   ├── nreq.cxx
│   │   │   │   │   ├── ntstuff.cxx
│   │   │   │   │   ├── oemdbi.h
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── ref.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── template.cxx
│   │   │   │   │   ├── ver.cxx
│   │   │   │   │   └── vm.cxx
│   │   │   │   ├── dtflags/
│   │   │   │   │   ├── dtflags.c
│   │   │   │   │   ├── dtflags.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   └── sources
│   │   │   │   ├── dtunit/
│   │   │   │   │   ├── template/
│   │   │   │   │   │   ├── dtutemplate.cxx
│   │   │   │   │   │   ├── dtutemplate.hxx
│   │   │   │   │   │   ├── dtutemplate.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── atl.cxx
│   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   ├── dtunit.cxx
│   │   │   │   │   ├── dtunit.def
│   │   │   │   │   ├── dtunit.rc
│   │   │   │   │   ├── guids.cxx
│   │   │   │   │   ├── logtest.cxx
│   │   │   │   │   ├── logtest.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   └── sources
│   │   │   │   ├── ipm/
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   ├── dtumessage.cxx
│   │   │   │   │   ├── dtumessage.hxx
│   │   │   │   │   ├── dtumessage.rc
│   │   │   │   │   ├── dtustate.cxx
│   │   │   │   │   ├── dtustate.hxx
│   │   │   │   │   ├── dtustate.rc
│   │   │   │   │   ├── ipm.def
│   │   │   │   │   ├── ipm.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── message.cxx
│   │   │   │   │   ├── message.hxx
│   │   │   │   │   ├── pipeconn.cxx
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── rca01480
│   │   │   │   │   ├── rcb01480
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── shutdown.hxx
│   │   │   │   │   └── sources
│   │   │   │   ├── util/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── stkwalk.asm
│   │   │   │   │   ├── _locks.h
│   │   │   │   │   ├── acache.cxx
│   │   │   │   │   ├── adminmonitor.cxx
│   │   │   │   │   ├── alloc.cpp
│   │   │   │   │   ├── alloc.h
│   │   │   │   │   ├── buffer.cxx
│   │   │   │   │   ├── chunkbuffer.cxx
│   │   │   │   │   ├── datetime.cxx
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   ├── eventlog.cxx
│   │   │   │   │   ├── helpfunc.cxx
│   │   │   │   │   ├── iisutil.def
│   │   │   │   │   ├── iisutil.rc
│   │   │   │   │   ├── irtldbg.cpp
│   │   │   │   │   ├── isplat.cxx
│   │   │   │   │   ├── isplat.h
│   │   │   │   │   ├── lkrhash.cpp
│   │   │   │   │   ├── locks.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mb.cxx
│   │   │   │   │   ├── mb_notify.cxx
│   │   │   │   │   ├── mbtest.cxx
│   │   │   │   │   ├── mbtest.rc
│   │   │   │   │   ├── memorylog.cxx
│   │   │   │   │   ├── multisz.cxx
│   │   │   │   │   ├── multisza.cxx
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── pudebug.cxx
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── refcount.cxx
│   │   │   │   │   ├── refcount.hxx
│   │   │   │   │   ├── reftrace.c
│   │   │   │   │   ├── resource.cxx
│   │   │   │   │   ├── sched.cxx
│   │   │   │   │   ├── sched.hxx
│   │   │   │   │   ├── secfcns.cxx
│   │   │   │   │   ├── sharelok.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stktrace.c
│   │   │   │   │   ├── stktrace.h
│   │   │   │   │   ├── string.cxx
│   │   │   │   │   ├── stringa.cxx
│   │   │   │   │   ├── stringau.cxx
│   │   │   │   │   ├── timer.cxx
│   │   │   │   │   ├── tokenacl.cxx
│   │   │   │   │   ├── tokenacl.hxx
│   │   │   │   │   ├── tracelog.c
│   │   │   │   │   ├── useracl.cxx
│   │   │   │   │   ├── uuencode.cxx
│   │   │   │   │   └── win32obj.cxx
│   │   │   │   └── dirs
│   │   │   ├── ctrstshr/
│   │   │   │   ├── ctrstshr.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── iiswp/
│   │   │   │   ├── dev/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── rwp_gui/
│   │   │   │   │   │   ├── bin/
│   │   │   │   │   │   │   ├── jps.dll
│   │   │   │   │   │   │   ├── jvc.exe
│   │   │   │   │   │   │   └── msjvc.dll
│   │   │   │   │   │   ├── codebase.dat
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── place.inc
│   │   │   │   │   │   ├── rwp_gui.ico
│   │   │   │   │   │   ├── rwp_gui.java
│   │   │   │   │   │   ├── rwp_gui.rc
│   │   │   │   │   │   ├── rwp_gui.resources
│   │   │   │   │   │   ├── rwp_gui.sln
│   │   │   │   │   │   ├── rwp_gui.suo
│   │   │   │   │   │   ├── rwp_gui.vjp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── rwp_func.cxx
│   │   │   │   │   ├── rwp_func.hxx
│   │   │   │   │   └── sources
│   │   │   │   ├── apppool.cxx
│   │   │   │   ├── apppool.hxx
│   │   │   │   ├── appwp.def
│   │   │   │   ├── appwp.rc
│   │   │   │   ├── cginative.cxx
│   │   │   │   ├── controlchannel.cxx
│   │   │   │   ├── controlchannel.hxx
│   │   │   │   ├── datetime.cxx
│   │   │   │   ├── davpropbag.cxx
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dirs
│   │   │   │   ├── iiswp.cxx
│   │   │   │   ├── iiswp.rc
│   │   │   │   ├── ipm_io_c.cxx
│   │   │   │   ├── ipm_io_c.hxx
│   │   │   │   ├── isapinative.cxx
│   │   │   │   ├── isapinative.hxx
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources.inc
│   │   │   │   ├── workerrequest.cxx
│   │   │   │   ├── workerrequest.hxx
│   │   │   │   ├── wpconfig.cxx
│   │   │   │   ├── wpcontext.cxx
│   │   │   │   ├── wpipm.cxx
│   │   │   │   ├── wpipm.hxx
│   │   │   │   ├── wptypes.hxx
│   │   │   │   ├── wreqpool.cxx
│   │   │   │   ├── wreqpool.hxx
│   │   │   │   └── xspmrt.hxx
│   │   │   ├── inc/
│   │   │   │   ├── adminmonitor.h
│   │   │   │   ├── buffer.hxx
│   │   │   │   ├── chunkbuffer.hxx
│   │   │   │   ├── clock.hxx
│   │   │   │   ├── datetime.hxx
│   │   │   │   ├── dtunit.hxx
│   │   │   │   ├── eventlog.hxx
│   │   │   │   ├── hashfn.h
│   │   │   │   ├── helpfunc.hxx
│   │   │   │   ├── ipm.hxx
│   │   │   │   ├── irtldbg.h
│   │   │   │   ├── irtlmisc.h
│   │   │   │   ├── irtltoken.h
│   │   │   │   ├── issched.hxx
│   │   │   │   ├── lkrhash.h
│   │   │   │   ├── lock.hxx
│   │   │   │   ├── locks.h
│   │   │   │   ├── lstentry.h
│   │   │   │   ├── mb.hxx
│   │   │   │   ├── mb_notify.h
│   │   │   │   ├── memorylog.hxx
│   │   │   │   ├── multisz.hxx
│   │   │   │   ├── multisza.hxx
│   │   │   │   ├── perf_sm.h
│   │   │   │   ├── perfcount.h
│   │   │   │   ├── pudebug.h
│   │   │   │   ├── reftrace.h
│   │   │   │   ├── regconst.h
│   │   │   │   ├── secfcns.h
│   │   │   │   ├── sharelok.h
│   │   │   │   ├── string.hxx
│   │   │   │   ├── stringa.hxx
│   │   │   │   ├── stringau.hxx
│   │   │   │   ├── timer.h
│   │   │   │   ├── tracelog.h
│   │   │   │   ├── tsres.hxx
│   │   │   │   ├── useracl.h
│   │   │   │   ├── uuencode.hxx
│   │   │   │   ├── wasdbgut.h
│   │   │   │   └── wpif.h
│   │   │   ├── perfctrs/
│   │   │   │   ├── iisctrs/
│   │   │   │   │   ├── ctrsdef/
│   │   │   │   │   │   ├── iisctrs.aps
│   │   │   │   │   │   ├── iisctrs.cxx
│   │   │   │   │   │   ├── iisctrs.def
│   │   │   │   │   │   ├── iisctrs.h
│   │   │   │   │   │   ├── iisctrs.mof
│   │   │   │   │   │   ├── iisctrs.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── tmgr/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── tmgr.cxx
│   │   │   │   │   │   │   └── tmgr.rc
│   │   │   │   │   │   ├── treader/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── treader.cxx
│   │   │   │   │   │   │   └── treader.rc
│   │   │   │   │   │   ├── tviewer/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── tviewer.cxx
│   │   │   │   │   │   │   └── tviewer.rc
│   │   │   │   │   │   ├── twriter/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── twriter.cxx
│   │   │   │   │   │   │   └── twriter.rc
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   └── readme.txt
│   │   │   │   │   └── dirs
│   │   │   │   ├── iissmm/
│   │   │   │   │   ├── factory.cxx
│   │   │   │   │   ├── factory.h
│   │   │   │   │   ├── iissmm.def
│   │   │   │   │   ├── iissmm.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── smctrl.cxx
│   │   │   │   │   ├── smctrl.h
│   │   │   │   │   ├── smmgr.cxx
│   │   │   │   │   ├── smmgr.h
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   ├── counters.h
│   │   │   │   │   ├── perfdbg.h
│   │   │   │   │   └── serverimp.h
│   │   │   │   ├── wmihpp/
│   │   │   │   │   ├── datasource.cxx
│   │   │   │   │   ├── datasource.h
│   │   │   │   │   ├── factory.cxx
│   │   │   │   │   ├── factory.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── provider.cxx
│   │   │   │   │   ├── provider.h
│   │   │   │   │   ├── refresher.cxx
│   │   │   │   │   ├── refresher.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── wmihpp.cxx
│   │   │   │   │   ├── wmihpp.def
│   │   │   │   │   └── wmihpp.rc
│   │   │   │   ├── dirs
│   │   │   │   └── readme.txt
│   │   │   ├── prfshmem/
│   │   │   │   ├── makefile
│   │   │   │   ├── perf_sm.cxx
│   │   │   │   ├── sources
│   │   │   │   └── todo.txt
│   │   │   ├── setup/
│   │   │   │   ├── duct-tape-install.reg
│   │   │   │   ├── duct-tape-uninstall.reg
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── setup.bat
│   │   │   │   ├── sources
│   │   │   │   └── update.bat
│   │   │   ├── setup2/
│   │   │   │   ├── alpha/
│   │   │   │   │   ├── delnode.exe
│   │   │   │   │   ├── kill.exe
│   │   │   │   │   ├── mdutil.exe
│   │   │   │   │   ├── sc.exe
│   │   │   │   │   ├── shutdown.exe
│   │   │   │   │   └── touch.exe
│   │   │   │   ├── content/
│   │   │   │   │   ├── images/
│   │   │   │   │   │   ├── bg_clouds.gif
│   │   │   │   │   │   ├── ie4get_animated.gif
│   │   │   │   │   │   └── made_pad.jpg
│   │   │   │   │   └── default.htm
│   │   │   │   ├── x86/
│   │   │   │   │   ├── delnode.exe
│   │   │   │   │   ├── kill.exe
│   │   │   │   │   ├── mdutil.exe
│   │   │   │   │   ├── regini.exe
│   │   │   │   │   ├── sc.exe
│   │   │   │   │   ├── sfpcopy.exe
│   │   │   │   │   ├── shutdown.exe
│   │   │   │   │   ├── sleep.exe
│   │   │   │   │   ├── svcvars.exe
│   │   │   │   │   └── touch.exe
│   │   │   │   ├── autobless.js
│   │   │   │   ├── capppool.vbs
│   │   │   │   ├── config.bat
│   │   │   │   ├── cpybin.bat
│   │   │   │   ├── duct-tape-install.reg
│   │   │   │   ├── duct-tape-remove.reg
│   │   │   │   ├── initcomp.bat
│   │   │   │   ├── install.bat
│   │   │   │   ├── machine.cfg
│   │   │   │   ├── machine2.cfg
│   │   │   │   ├── machineconfig.vbs
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── remove.bat
│   │   │   │   ├── remove_filters.js
│   │   │   │   ├── setup_asp.vbs
│   │   │   │   ├── setup_ssinc.vbs
│   │   │   │   └── sources
│   │   │   ├── snmp/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── httpmib.def
│   │   │   │   │   ├── httpmib.rc
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mib.cxx
│   │   │   │   │   ├── mib.h
│   │   │   │   │   ├── shared_mem_mib.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── snmp.rc
│   │   │   │   │   ├── snmptest.cxx
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── staticfiles/
│   │   │   │   └── dav/
│   │   │   │       ├── appwp.def
│   │   │   │       ├── davconst.cool
│   │   │   │       ├── davpathurl.cool
│   │   │   │       ├── davpropbag.cxx
│   │   │   │       ├── davpropfilesystem.cool
│   │   │   │       ├── davpropfindresource.cool
│   │   │   │       ├── davpropgenerated.cool
│   │   │   │       ├── davpropnative.cool
│   │   │   │       ├── davutil.cool
│   │   │   │       ├── davxmlcache.cool
│   │   │   │       ├── davxmlemitter.cool
│   │   │   │       ├── davxmlnamespace.cool
│   │   │   │       ├── davxmlnode.cool
│   │   │   │       ├── davxmlparsehandler.cool
│   │   │   │       ├── davxmlpropfindcache.cool
│   │   │   │       ├── davxmlpropfindsubhandler.cool
│   │   │   │       ├── davxmlsubhandler.cool
│   │   │   │       ├── makefile.inc
│   │   │   │       ├── propfind.cool
│   │   │   │       ├── sources
│   │   │   │       ├── sources.inc
│   │   │   │       └── statuscodes.cool
│   │   │   ├── utils/
│   │   │   │   ├── generatehash/
│   │   │   │   │   ├── generatehash.cool
│   │   │   │   │   ├── generatehash.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── w3ctrs/
│   │   │   │   ├── entrypts.cxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── perfutil.cxx
│   │   │   │   ├── perfutil.h
│   │   │   │   ├── sources
│   │   │   │   ├── w3ctrs.def
│   │   │   │   ├── w3ctrs.h
│   │   │   │   ├── w3ctrs.ini
│   │   │   │   ├── w3ctrs.rc
│   │   │   │   ├── w3ctrs.reg
│   │   │   │   ├── w3data.cxx
│   │   │   │   ├── w3data.h
│   │   │   │   └── w3msg.mc
│   │   │   ├── webserver/
│   │   │   │   ├── cgi/
│   │   │   │   │   └── cgi.cool
│   │   │   │   ├── dav/
│   │   │   │   │   ├── davutil/
│   │   │   │   │   │   ├── const.cool
│   │   │   │   │   │   ├── pathurl.cool
│   │   │   │   │   │   └── util.cool
│   │   │   │   │   ├── lock/
│   │   │   │   │   │   └── manager.cool
│   │   │   │   │   ├── methods/
│   │   │   │   │   │   ├── delete.cool
│   │   │   │   │   │   ├── options.cool
│   │   │   │   │   │   └── propfind.cool
│   │   │   │   │   ├── propmanagers/
│   │   │   │   │   │   ├── filesystem.cool
│   │   │   │   │   │   ├── generated.cool
│   │   │   │   │   │   ├── native.cool
│   │   │   │   │   │   └── property.cool
│   │   │   │   │   ├── xml/
│   │   │   │   │   │   ├── datacache.cool
│   │   │   │   │   │   ├── emitter.cool
│   │   │   │   │   │   ├── lockcache.cool
│   │   │   │   │   │   ├── lockhandler.cool
│   │   │   │   │   │   ├── namespacecontroller.cool
│   │   │   │   │   │   ├── node.cool
│   │   │   │   │   │   ├── parsehandler.cool
│   │   │   │   │   │   ├── propfindcache.cool
│   │   │   │   │   │   ├── propfindhandler.cool
│   │   │   │   │   │   └── subhandler.cool
│   │   │   │   │   ├── delete.cool
│   │   │   │   │   ├── lock.cool
│   │   │   │   │   ├── mkcol.cool
│   │   │   │   │   ├── options.cool
│   │   │   │   │   ├── propfind.cool
│   │   │   │   │   ├── put.cool
│   │   │   │   │   └── requesttypemodule.cool
│   │   │   │   ├── hosting/
│   │   │   │   │   ├── ulmanagedworker.cool
│   │   │   │   │   ├── ulnativestructs.cool
│   │   │   │   │   └── ulworkerrequest.cool
│   │   │   │   ├── isapi/
│   │   │   │   │   ├── isapi.cool
│   │   │   │   │   └── scriptmappingfactory.cool
│   │   │   │   ├── privateutils/
│   │   │   │   │   ├── hackedconstants.cool
│   │   │   │   │   ├── outputhelpers.cool
│   │   │   │   │   └── securityutils.cool
│   │   │   │   ├── security/
│   │   │   │   │   ├── authbackstop.cool
│   │   │   │   │   ├── authmodule.cool
│   │   │   │   │   ├── basicauth.cool
│   │   │   │   │   ├── basicauthenticationevent.cool
│   │   │   │   │   ├── cachedusermodule.cool
│   │   │   │   │   ├── configbasicauth.cool
│   │   │   │   │   ├── configdb.cool
│   │   │   │   │   ├── digestauth.cool
│   │   │   │   │   ├── ntbasicauth.cool
│   │   │   │   │   ├── ntidentity.cool
│   │   │   │   │   ├── ntuser.cool
│   │   │   │   │   ├── ntusertoken.cool
│   │   │   │   │   └── sspiauth.cool
│   │   │   │   ├── cachevalidation.cool
│   │   │   │   ├── connstate.cool
│   │   │   │   ├── customerrormodule.cool
│   │   │   │   ├── dirfactory.cool
│   │   │   │   ├── dirlist.cool
│   │   │   │   ├── get.cool
│   │   │   │   ├── httpforbiddenhandler.cool
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── map.cool
│   │   │   │   ├── mimemapping.cool
│   │   │   │   ├── place.inc
│   │   │   │   ├── protocolsupportmodule.cool
│   │   │   │   ├── range.cool
│   │   │   │   ├── sources
│   │   │   │   ├── ssi.cool
│   │   │   │   ├── statuscodes.cool
│   │   │   │   ├── system.iis.rc
│   │   │   │   ├── trace.cool
│   │   │   │   └── ulcachemodule.cool
│   │   │   ├── wp/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── connectionmodule.hxx
│   │   │   │   │   ├── dynamiccontentmodule.hxx
│   │   │   │   │   ├── errorhandlingmodule.hxx
│   │   │   │   │   ├── iapp.hxx
│   │   │   │   │   ├── imodule.hxx
│   │   │   │   │   ├── ireqrespserv.hxx
│   │   │   │   │   ├── iworkerrequest.hxx
│   │   │   │   │   ├── statemachinemodule.hxx
│   │   │   │   │   ├── staticprocessingmodule.hxx
│   │   │   │   │   ├── statuscodes.hxx
│   │   │   │   │   ├── ulsimapi.h
│   │   │   │   │   └── uridata.hxx
│   │   │   │   ├── modules/
│   │   │   │   │   ├── application/
│   │   │   │   │   │   ├── applayer.hxx
│   │   │   │   │   │   ├── context.hxx
│   │   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   │   ├── dynamiccontentmodule.cxx
│   │   │   │   │   │   ├── extension.cxx
│   │   │   │   │   │   ├── extension.hxx
│   │   │   │   │   │   ├── iismapp.def
│   │   │   │   │   │   ├── iismapp.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── server.cxx
│   │   │   │   │   │   ├── server.hxx
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── connection/
│   │   │   │   │   │   ├── connectionhashtable.hxx
│   │   │   │   │   │   ├── connectionmodule.cxx
│   │   │   │   │   │   ├── connectionrecord.hxx
│   │   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   │   ├── iismconn.def
│   │   │   │   │   │   ├── iismconn.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── errorhandling/
│   │   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   │   ├── errorhandlingmodule.cxx
│   │   │   │   │   │   ├── iismerr.def
│   │   │   │   │   │   ├── iismerr.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── statemachine/
│   │   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   │   ├── iisstate.def
│   │   │   │   │   │   ├── iisstate.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── statemachinemodule.cxx
│   │   │   │   │   ├── static/
│   │   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   │   ├── dirlist.cxx
│   │   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   │   ├── doget.cxx
│   │   │   │   │   │   ├── dotrace.cxx
│   │   │   │   │   │   ├── doverb.hxx
│   │   │   │   │   │   ├── iismstat.def
│   │   │   │   │   │   ├── iismstat.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   ├── processmap.cxx
│   │   │   │   │   │   ├── responseheaders.cxx
│   │   │   │   │   │   ├── responseheaders.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── staticprocessingmodule.cxx
│   │   │   │   │   │   ├── ulutil.cxx
│   │   │   │   │   │   └── ulutil.hxx
│   │   │   │   │   ├── uridata/
│   │   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   │   ├── iismurid.def
│   │   │   │   │   │   ├── iismurid.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── uridata.cxx
│   │   │   │   │   └── dirs
│   │   │   │   ├── proto/
│   │   │   │   │   ├── apppool.cxx
│   │   │   │   │   ├── apppool.hxx
│   │   │   │   │   ├── controlchannel.cxx
│   │   │   │   │   ├── controlchannel.hxx
│   │   │   │   │   ├── cport.cxx
│   │   │   │   │   ├── cport.hxx
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── iiswp.cxx
│   │   │   │   │   ├── iiswp.rc
│   │   │   │   │   ├── ipm_io_c.cxx
│   │   │   │   │   ├── ipm_io_c.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── modulemanager.cxx
│   │   │   │   │   ├── modulemanager.hxx
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── workerrequest.cxx
│   │   │   │   │   ├── workerrequest.hxx
│   │   │   │   │   ├── wpconfig.cxx
│   │   │   │   │   ├── wpcontext.cxx
│   │   │   │   │   ├── wpipm.cxx
│   │   │   │   │   ├── wpipm.hxx
│   │   │   │   │   ├── wptypes.hxx
│   │   │   │   │   ├── wreqpool.cxx
│   │   │   │   │   └── wreqpool.hxx
│   │   │   │   ├── ulsim/
│   │   │   │   │   ├── _hashfn.h
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   ├── httptypes.h
│   │   │   │   │   ├── httputil.c
│   │   │   │   │   ├── httputil.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── parse.c
│   │   │   │   │   ├── parse.h
│   │   │   │   │   ├── parsep.h
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── rcvhdrs.c
│   │   │   │   │   ├── rcvhdrs.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── socklib.cxx
│   │   │   │   │   ├── socklib.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ulchannel.cxx
│   │   │   │   │   ├── ulchannel.hxx
│   │   │   │   │   ├── ulsim.def
│   │   │   │   │   ├── ulsim.dsp
│   │   │   │   │   ├── ulsim.dsw
│   │   │   │   │   ├── ulsim.rc
│   │   │   │   │   └── ulsimapi.cxx
│   │   │   │   ├── dirs
│   │   │   │   └── readme.txt
│   │   │   ├── dirs
│   │   │   └── readme.txt
│   │   ├── iisplus/
│   │   │   ├── inc/
│   │   │   │   ├── dirmon.h
│   │   │   │   ├── filecache.hxx
│   │   │   │   ├── logging.h
│   │   │   │   ├── simplearray.h
│   │   │   │   ├── streamfilt.h
│   │   │   │   ├── thread_pool.h
│   │   │   │   ├── tokencache.hxx
│   │   │   │   ├── ulatq.h
│   │   │   │   ├── ulw3.h
│   │   │   │   ├── usercache.hxx
│   │   │   │   ├── w3cache.hxx
│   │   │   │   └── w3isapi.h
│   │   │   ├── inetinfo/
│   │   │   │   ├── inetimsg.mc
│   │   │   │   ├── inetinfo.rc
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── waslaunch.cxx
│   │   │   │   └── waslaunch.hxx
│   │   │   ├── isapiidl/
│   │   │   │   ├── basetsd.idl
│   │   │   │   ├── iisapicore.idl
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── isapips/
│   │   │   │   ├── dlldata_stub.c
│   │   │   │   ├── iisapicore_i_stub.c
│   │   │   │   ├── iisapicore_p_stub.c
│   │   │   │   ├── isapips.def
│   │   │   │   ├── isapips.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── logging/
│   │   │   │   ├── colog.hxx
│   │   │   │   ├── comlog.rc
│   │   │   │   ├── logging.cxx
│   │   │   │   ├── logmsg.mc
│   │   │   │   ├── logobj.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── sources
│   │   │   │   └── w3comlog.def
│   │   │   ├── mbid/
│   │   │   │   ├── makefile
│   │   │   │   ├── mbid.cxx
│   │   │   │   └── sources
│   │   │   ├── odbc/
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dynodbc.cxx
│   │   │   │   ├── dynodbc.hxx
│   │   │   │   ├── festrcnv.cxx
│   │   │   │   ├── festrcnv.hxx
│   │   │   │   ├── httpodbc.def
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── odbcconn.cxx
│   │   │   │   ├── odbcconn.hxx
│   │   │   │   ├── odbcmsg.mc
│   │   │   │   ├── odbcpool.cxx
│   │   │   │   ├── odbcpool.hxx
│   │   │   │   ├── odbcreq.cxx
│   │   │   │   ├── odbcreq.hxx
│   │   │   │   ├── odbcreq.rc
│   │   │   │   ├── parmlist.cxx
│   │   │   │   ├── parmlist.hxx
│   │   │   │   ├── parse.cxx
│   │   │   │   ├── parse.hxx
│   │   │   │   ├── precomp.hxx
│   │   │   │   └── sources
│   │   │   ├── sfwp/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── certstore.cxx
│   │   │   │   │   ├── certstore.hxx
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── isapicontext.cxx
│   │   │   │   │   ├── isapicontext.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── servercert.cxx
│   │   │   │   │   ├── servercert.hxx
│   │   │   │   │   ├── sitebinding.cxx
│   │   │   │   │   ├── sitebinding.hxx
│   │   │   │   │   ├── siteconfig.cxx
│   │   │   │   │   ├── siteconfig.hxx
│   │   │   │   │   ├── sitecred.cxx
│   │   │   │   │   ├── sitecred.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sslcontext.cxx
│   │   │   │   │   ├── sslcontext.hxx
│   │   │   │   │   ├── streamcontext.cxx
│   │   │   │   │   ├── streamcontext.hxx
│   │   │   │   │   ├── streamfilt.rc
│   │   │   │   │   ├── streamfilter.cxx
│   │   │   │   │   ├── streamfilter.hxx
│   │   │   │   │   ├── strmfilt.def
│   │   │   │   │   ├── ulcontext.cxx
│   │   │   │   │   └── ulcontext.hxx
│   │   │   │   ├── exe/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sfwp.cxx
│   │   │   │   │   ├── sfwp.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── sslconfigprov/
│   │   │   │   │   ├── client/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sslconfigchangeprovclient.cxx
│   │   │   │   │   │   └── sslconfigprovclient.cxx
│   │   │   │   │   ├── iisadminextension/
│   │   │   │   │   │   ├── classfactory.cxx
│   │   │   │   │   │   ├── classfactory.hxx
│   │   │   │   │   │   ├── iisadminextension.cxx
│   │   │   │   │   │   ├── iisadminextension.hxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sslcfg.def
│   │   │   │   │   │   └── sslcfg.rc
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   │   ├── sslconfigchangeprov.hxx
│   │   │   │   │   │   ├── sslconfigchangeprovclient.hxx
│   │   │   │   │   │   ├── sslconfigcommon.hxx
│   │   │   │   │   │   ├── sslconfigpipe.hxx
│   │   │   │   │   │   ├── sslconfigprov.hxx
│   │   │   │   │   │   └── sslconfigprovclient.hxx
│   │   │   │   │   ├── pipe/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── sslconfigpipe.cxx
│   │   │   │   │   ├── server/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sslconfigchangeprov.cxx
│   │   │   │   │   │   └── sslconfigprov.cxx
│   │   │   │   │   └── dirs
│   │   │   │   ├── w3ssl/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── scmmanager.cxx
│   │   │   │   │   ├── scmmanager.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── w3ssl.def
│   │   │   │   │   ├── w3ssl.rc
│   │   │   │   │   ├── w3ssl_service.cxx
│   │   │   │   │   └── w3ssl_service.hxx
│   │   │   │   └── dirs
│   │   │   ├── ssinc/
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── ssinc.cxx
│   │   │   │   ├── ssinc.def
│   │   │   │   ├── ssinc.hxx
│   │   │   │   ├── ssinc.rc
│   │   │   │   └── ssincmsg.mc
│   │   │   ├── tokencache/
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── tokencache.cxx
│   │   │   ├── ulatq/
│   │   │   │   ├── apppool.cxx
│   │   │   │   ├── apppool.hxx
│   │   │   │   ├── asynccontext.hxx
│   │   │   │   ├── controlchannel.cxx
│   │   │   │   ├── controlchannel.hxx
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── ipm_io_c.cxx
│   │   │   │   ├── ipm_io_c.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── ulatq.cxx
│   │   │   │   ├── ulatq.rc
│   │   │   │   ├── uldisconnect.cxx
│   │   │   │   ├── uldisconnect.hxx
│   │   │   │   ├── w3dt.def
│   │   │   │   ├── workerrequest.cxx
│   │   │   │   ├── workerrequest.hxx
│   │   │   │   ├── wpconfig.cxx
│   │   │   │   ├── wpcontext.cxx
│   │   │   │   ├── wpipm.cxx
│   │   │   │   ├── wpipm.hxx
│   │   │   │   ├── wprecycler.cxx
│   │   │   │   ├── wprecycler.hxx
│   │   │   │   └── wptypes.hxx
│   │   │   ├── ulw3/
│   │   │   │   ├── anonymousprovider.cxx
│   │   │   │   ├── anonymousprovider.hxx
│   │   │   │   ├── authprovider.hxx
│   │   │   │   ├── authstate.cxx
│   │   │   │   ├── basicprovider.cxx
│   │   │   │   ├── basicprovider.hxx
│   │   │   │   ├── cachevalidation.cxx
│   │   │   │   ├── certcontext.cxx
│   │   │   │   ├── certcontext.hxx
│   │   │   │   ├── certmapprovider.cxx
│   │   │   │   ├── certmapprovider.hxx
│   │   │   │   ├── cgi_handler.cxx
│   │   │   │   ├── cgi_handler.h
│   │   │   │   ├── childcontext.cxx
│   │   │   │   ├── childcontext.hxx
│   │   │   │   ├── compress.cxx
│   │   │   │   ├── compress.h
│   │   │   │   ├── compressionapi.h
│   │   │   │   ├── customerror.cxx
│   │   │   │   ├── customerror.hxx
│   │   │   │   ├── customprovider.cxx
│   │   │   │   ├── customprovider.hxx
│   │   │   │   ├── dav_handler.cxx
│   │   │   │   ├── dav_handler.h
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── digestprovider.cxx
│   │   │   │   ├── digestprovider.hxx
│   │   │   │   ├── dirlist.cxx
│   │   │   │   ├── filecache.cxx
│   │   │   │   ├── generalhandler.cxx
│   │   │   │   ├── generalhandler.hxx
│   │   │   │   ├── handlerequest.cxx
│   │   │   │   ├── iiscertmap.cxx
│   │   │   │   ├── iiscertmap.hxx
│   │   │   │   ├── iiscertmapprovider.cxx
│   │   │   │   ├── iiscertmapprovider.hxx
│   │   │   │   ├── iisdigestprovider.cxx
│   │   │   │   ├── iisdigestprovider.hxx
│   │   │   │   ├── isapi_handler.cxx
│   │   │   │   ├── isapi_handler.h
│   │   │   │   ├── isapi_request.cxx
│   │   │   │   ├── isapi_request.hxx
│   │   │   │   ├── logging.cxx
│   │   │   │   ├── maincontext.cxx
│   │   │   │   ├── maincontext.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── map_handler.cxx
│   │   │   │   ├── methodhash.cxx
│   │   │   │   ├── methodhash.h
│   │   │   │   ├── mimemap.cxx
│   │   │   │   ├── mimemap.hxx
│   │   │   │   ├── options_handler.cxx
│   │   │   │   ├── options_handler.hxx
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── range.cxx
│   │   │   │   ├── rawconnection.cxx
│   │   │   │   ├── rawconnection.hxx
│   │   │   │   ├── redirect.cxx
│   │   │   │   ├── redirect.hxx
│   │   │   │   ├── requestheaderhash.cxx
│   │   │   │   ├── requestheaderhash.h
│   │   │   │   ├── resource.hxx
│   │   │   │   ├── responseheaderhash.cxx
│   │   │   │   ├── responseheaderhash.h
│   │   │   │   ├── servervar.cxx
│   │   │   │   ├── servervar.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── sspiprovider.cxx
│   │   │   │   ├── sspiprovider.hxx
│   │   │   │   ├── state.hxx
│   │   │   │   ├── staticfile.cxx
│   │   │   │   ├── staticfile.hxx
│   │   │   │   ├── trace_handler.cxx
│   │   │   │   ├── trace_handler.h
│   │   │   │   ├── ulcache.cxx
│   │   │   │   ├── ulcache.hxx
│   │   │   │   ├── ulparse.cxx
│   │   │   │   ├── ulw3.cxx
│   │   │   │   ├── ulw3.rc
│   │   │   │   ├── urlcontext.cxx
│   │   │   │   ├── urlcontext.hxx
│   │   │   │   ├── urlinfo.cxx
│   │   │   │   ├── urlinfo.hxx
│   │   │   │   ├── usercontext.hxx
│   │   │   │   ├── w3conn.cxx
│   │   │   │   ├── w3conn.hxx
│   │   │   │   ├── w3context.cxx
│   │   │   │   ├── w3context.hxx
│   │   │   │   ├── w3core.def
│   │   │   │   ├── w3filter.cxx
│   │   │   │   ├── w3filter.hxx
│   │   │   │   ├── w3handler.cxx
│   │   │   │   ├── w3handler.hxx
│   │   │   │   ├── w3metadata.cxx
│   │   │   │   ├── w3metadata.hxx
│   │   │   │   ├── w3msg.mc
│   │   │   │   ├── w3request.cxx
│   │   │   │   ├── w3request.hxx
│   │   │   │   ├── w3response.cxx
│   │   │   │   ├── w3response.hxx
│   │   │   │   ├── w3server.cxx
│   │   │   │   ├── w3server.h
│   │   │   │   ├── w3site.cxx
│   │   │   │   ├── w3site.h
│   │   │   │   ├── w3state.hxx
│   │   │   │   ├── wam_process.cxx
│   │   │   │   └── wam_process.hxx
│   │   │   ├── w3cache/
│   │   │   │   ├── cachedir.cxx
│   │   │   │   ├── cachedir.hxx
│   │   │   │   ├── cachehint.cxx
│   │   │   │   ├── cachehint.hxx
│   │   │   │   ├── cachemanager.cxx
│   │   │   │   ├── cachemanager.hxx
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── usercache.cxx
│   │   │   │   ├── w3cache.cxx
│   │   │   │   ├── w3cache.def
│   │   │   │   └── w3cache.rc
│   │   │   ├── w3dirmon/
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dirmon.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── w3isapi/
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dll_manager.cxx
│   │   │   │   ├── dll_manager.h
│   │   │   │   ├── isapi_context.cxx
│   │   │   │   ├── isapi_context.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── server_support.cxx
│   │   │   │   ├── server_support.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── w3isapi.cxx
│   │   │   │   ├── w3isapi.def
│   │   │   │   └── w3isapi.rc
│   │   │   ├── w3tp/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── thread_functions.cxx
│   │   │   │   ├── thread_manager.cxx
│   │   │   │   ├── thread_manager.h
│   │   │   │   ├── thread_pool.cxx
│   │   │   │   ├── thread_pool_private.h
│   │   │   │   ├── w3tp.def
│   │   │   │   └── w3tp.rc
│   │   │   ├── w3wp/
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── w3wp.cxx
│   │   │   │   └── w3wp.rc
│   │   │   ├── wam/
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── version.rc2
│   │   │   │   ├── wam.cpp
│   │   │   │   ├── wam.def
│   │   │   │   ├── wam.rc
│   │   │   │   ├── wam.rgs
│   │   │   │   ├── wamccf.cxx
│   │   │   │   ├── wamccf.hxx
│   │   │   │   └── wamobj.hxx
│   │   │   ├── wamidl/
│   │   │   │   ├── basetsd.idl
│   │   │   │   ├── iwam.idl
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── wamps/
│   │   │   │   ├── dlldata_stub.c
│   │   │   │   ├── iwam_i_stub.c
│   │   │   │   ├── iwam_p_stub.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wamps.def
│   │   │   │   └── wamps.rc
│   │   │   └── dirs
│   │   ├── import/
│   │   │   ├── inc/
│   │   │   │   ├── catalog.h
│   │   │   │   ├── catmeta.h
│   │   │   │   └── svcmsg.h
│   │   │   ├── lib/
│   │   │   │   ├── amd64/
│   │   │   │   │   └── cat.lib
│   │   │   │   ├── i386/
│   │   │   │   │   └── cat.lib
│   │   │   │   └── ia64/
│   │   │   │       └── cat.lib
│   │   │   └── readme.txt
│   │   ├── inc/
│   │   │   ├── http.h
│   │   │   ├── httpapi.h
│   │   │   ├── httpdef.h
│   │   │   ├── httprtl.h
│   │   │   ├── iis.h
│   │   │   ├── iisdef.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── readme.txt
│   │   │   ├── sources
│   │   │   └── wpcounters.h
│   │   ├── template/
│   │   │   ├── function.h
│   │   │   ├── module.h
│   │   │   ├── sources.dll
│   │   │   ├── sources.exe
│   │   │   ├── sources.sys
│   │   │   ├── template.c
│   │   │   └── version.rc
│   │   ├── ul/
│   │   │   ├── api/
│   │   │   │   ├── apppool.c
│   │   │   │   ├── config.c
│   │   │   │   ├── control.c
│   │   │   │   ├── counter.c
│   │   │   │   ├── filter.c
│   │   │   │   ├── httpapi.def
│   │   │   │   ├── httpio.c
│   │   │   │   ├── init.c
│   │   │   │   ├── internal.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── misc.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── sources
│   │   │   │   └── ulapi.rc
│   │   │   ├── drv/
│   │   │   │   ├── archive/
│   │   │   │   │   ├── connid.c
│   │   │   │   │   ├── connid.h
│   │   │   │   │   ├── nsgo.c
│   │   │   │   │   ├── nsgo.h
│   │   │   │   │   ├── nsgop.h
│   │   │   │   │   ├── sendbuffer.c
│   │   │   │   │   ├── sendbuffer.h
│   │   │   │   │   ├── tditest.c
│   │   │   │   │   ├── tditest.h
│   │   │   │   │   ├── urlmap.c
│   │   │   │   │   ├── urlmap.h
│   │   │   │   │   ├── urlmapp.h
│   │   │   │   │   ├── virthost.c
│   │   │   │   │   └── virthost.h
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── ul.rc
│   │   │   │   ├── 0read.me
│   │   │   │   ├── apool.cxx
│   │   │   │   ├── apool.h
│   │   │   │   ├── apoolp.h
│   │   │   │   ├── cache.cxx
│   │   │   │   ├── cache.h
│   │   │   │   ├── cachep.h
│   │   │   │   ├── cgroup.cxx
│   │   │   │   ├── cgroup.h
│   │   │   │   ├── cgroupp.h
│   │   │   │   ├── close.cxx
│   │   │   │   ├── config.h
│   │   │   │   ├── control.cxx
│   │   │   │   ├── control.h
│   │   │   │   ├── controlp.h
│   │   │   │   ├── counters.cxx
│   │   │   │   ├── counters.h
│   │   │   │   ├── countersp.h
│   │   │   │   ├── create.cxx
│   │   │   │   ├── data.cxx
│   │   │   │   ├── data.h
│   │   │   │   ├── debug.cxx
│   │   │   │   ├── debug.h
│   │   │   │   ├── debugp.h
│   │   │   │   ├── devctrl.cxx
│   │   │   │   ├── engine.h
│   │   │   │   ├── fastio.cxx
│   │   │   │   ├── fastio.h
│   │   │   │   ├── filecache.cxx
│   │   │   │   ├── filecache.h
│   │   │   │   ├── filter.cxx
│   │   │   │   ├── filter.h
│   │   │   │   ├── filterp.h
│   │   │   │   ├── filtqtrace.cxx
│   │   │   │   ├── filtqtrace.h
│   │   │   │   ├── hash.cxx
│   │   │   │   ├── hash.h
│   │   │   │   ├── hashfn.h
│   │   │   │   ├── hashp.h
│   │   │   │   ├── http.prf
│   │   │   │   ├── http.rc
│   │   │   │   ├── httpconn.cxx
│   │   │   │   ├── httpconn.h
│   │   │   │   ├── httpconnp.h
│   │   │   │   ├── httprcv.cxx
│   │   │   │   ├── httprcv.h
│   │   │   │   ├── httprcvp.h
│   │   │   │   ├── httptdi.cxx
│   │   │   │   ├── httptdi.h
│   │   │   │   ├── httptypes.h
│   │   │   │   ├── init.cxx
│   │   │   │   ├── ioctl.cxx
│   │   │   │   ├── ioctl.h
│   │   │   │   ├── irptrace.cxx
│   │   │   │   ├── irptrace.h
│   │   │   │   ├── largemem.cxx
│   │   │   │   ├── largemem.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mdlutil.cxx
│   │   │   │   ├── mdlutil.h
│   │   │   │   ├── misc.cxx
│   │   │   │   ├── misc.h
│   │   │   │   ├── notify.cxx
│   │   │   │   ├── notify.h
│   │   │   │   ├── nt4hack.h
│   │   │   │   ├── opaqueid.cxx
│   │   │   │   ├── opaqueid.h
│   │   │   │   ├── opaqueidp.h
│   │   │   │   ├── ownerref.cxx
│   │   │   │   ├── ownerref.h
│   │   │   │   ├── parse.cxx
│   │   │   │   ├── parse.h
│   │   │   │   ├── parsep.h
│   │   │   │   ├── pipeline.cxx
│   │   │   │   ├── pipeline.h
│   │   │   │   ├── pipelinep.h
│   │   │   │   ├── pooltag.txt
│   │   │   │   ├── pplasl.cxx
│   │   │   │   ├── pplasl.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── proc.h
│   │   │   │   ├── rcvhdrs.cxx
│   │   │   │   ├── rcvhdrs.h
│   │   │   │   ├── refaction.h
│   │   │   │   ├── reftrace.cxx
│   │   │   │   ├── reftrace.h
│   │   │   │   ├── repltrace.cxx
│   │   │   │   ├── repltrace.h
│   │   │   │   ├── rwlock.h
│   │   │   │   ├── sendresponse.cxx
│   │   │   │   ├── sendresponse.h
│   │   │   │   ├── sendresponsep.h
│   │   │   │   ├── seutil.cxx
│   │   │   │   ├── seutil.h
│   │   │   │   ├── sources
│   │   │   │   ├── thrdpool.cxx
│   │   │   │   ├── thrdpool.h
│   │   │   │   ├── timeouts.cxx
│   │   │   │   ├── timeouts.h
│   │   │   │   ├── timeoutsp.h
│   │   │   │   ├── timetrace.cxx
│   │   │   │   ├── timetrace.h
│   │   │   │   ├── tracelog.cxx
│   │   │   │   ├── tracelog.h
│   │   │   │   ├── type.h
│   │   │   │   ├── ullog.cxx
│   │   │   │   ├── ullog.h
│   │   │   │   ├── ullogp.h
│   │   │   │   ├── ultci.cxx
│   │   │   │   ├── ultci.h
│   │   │   │   ├── ultcip.h
│   │   │   │   ├── ultdi.cxx
│   │   │   │   ├── ultdi.h
│   │   │   │   └── ultdip.h
│   │   │   ├── misc/
│   │   │   │   ├── cache.txt
│   │   │   │   ├── class.gif
│   │   │   │   ├── class2.gif
│   │   │   │   ├── contacts.txt
│   │   │   │   ├── ideas.txt
│   │   │   │   ├── internal.txt
│   │   │   │   ├── io.txt
│   │   │   │   ├── ipc.txt
│   │   │   │   ├── ipc2.txt
│   │   │   │   ├── iul.h
│   │   │   │   ├── km_issues.txt
│   │   │   │   ├── nt4hack.txt
│   │   │   │   ├── objtable.c
│   │   │   │   ├── objtable.h
│   │   │   │   ├── objtablep.h
│   │   │   │   ├── parse.txt
│   │   │   │   ├── rawmeat.txt
│   │   │   │   ├── refcount.ppt
│   │   │   │   ├── reference.txt
│   │   │   │   ├── uri-ipc.txt
│   │   │   │   ├── uri.txt
│   │   │   │   └── wdm_conflicts.txt
│   │   │   ├── qosinc/
│   │   │   │   ├── gpcifc.h
│   │   │   │   ├── gpcstruc.h
│   │   │   │   └── ntddtc.h
│   │   │   ├── test/
│   │   │   │   ├── autosock/
│   │   │   │   │   ├── atl.cpp
│   │   │   │   │   ├── autosock.def
│   │   │   │   │   ├── autosock.idl
│   │   │   │   │   ├── autosock.rc
│   │   │   │   │   ├── autosock.rgs
│   │   │   │   │   ├── init.cpp
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── main.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── dll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcgsec.c
│   │   │   │   │   ├── tcgsec.rc
│   │   │   │   │   ├── tctr.c
│   │   │   │   │   ├── tctr.rc
│   │   │   │   │   ├── techo.c
│   │   │   │   │   ├── techo.rc
│   │   │   │   │   ├── tfile.c
│   │   │   │   │   ├── tfile.rc
│   │   │   │   │   ├── tfilt.c
│   │   │   │   │   ├── tfilt.rc
│   │   │   │   │   ├── tfilt2.c
│   │   │   │   │   ├── tfilt2.rc
│   │   │   │   │   ├── tlog.c
│   │   │   │   │   ├── tlog.rc
│   │   │   │   │   ├── tmultiecho.c
│   │   │   │   │   ├── tmultiecho.rc
│   │   │   │   │   ├── tnagle.c
│   │   │   │   │   ├── tnagle.rc
│   │   │   │   │   ├── tover.c
│   │   │   │   │   ├── tover.rc
│   │   │   │   │   ├── tperf.c
│   │   │   │   │   ├── tperf.rc
│   │   │   │   │   ├── tqueue.c
│   │   │   │   │   ├── tqueue.rc
│   │   │   │   │   ├── tsec.c
│   │   │   │   │   ├── tsec.rc
│   │   │   │   │   ├── tsrv.c
│   │   │   │   │   ├── tsrv.rc
│   │   │   │   │   ├── ttrans.c
│   │   │   │   │   ├── ttrans.rc
│   │   │   │   │   ├── tupfilt.c
│   │   │   │   │   ├── tupfilt.rc
│   │   │   │   │   └── ulutil.c
│   │   │   │   ├── scripts/
│   │   │   │   │   └── get.js
│   │   │   │   ├── sticky/
│   │   │   │   │   ├── sp.pl
│   │   │   │   │   └── sticky.pl
│   │   │   │   ├── add_url.vbs
│   │   │   │   ├── cgroup_bvt.vbs
│   │   │   │   └── dirs
│   │   │   ├── tmpsetup/
│   │   │   │   ├── install.bat
│   │   │   │   ├── install.reg
│   │   │   │   ├── readme.txt
│   │   │   │   ├── remove.bat
│   │   │   │   └── remove.reg
│   │   │   ├── ulkd/
│   │   │   │   ├── _template.c
│   │   │   │   ├── apool.c
│   │   │   │   ├── buff.c
│   │   │   │   ├── cgroup.c
│   │   │   │   ├── conn.c
│   │   │   │   ├── cons.h
│   │   │   │   ├── dbgutil.c
│   │   │   │   ├── ds.c
│   │   │   │   ├── dumpers.c
│   │   │   │   ├── endp.c
│   │   │   │   ├── file.c
│   │   │   │   ├── filt.c
│   │   │   │   ├── glob.c
│   │   │   │   ├── help.c
│   │   │   │   ├── httpreq.c
│   │   │   │   ├── httpres.c
│   │   │   │   ├── irp.c
│   │   │   │   ├── kddata.h
│   │   │   │   ├── kdexts.c
│   │   │   │   ├── kqueue.c
│   │   │   │   ├── lock.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mdl.c
│   │   │   │   ├── opaqueid.c
│   │   │   │   ├── ownref.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── proc.h
│   │   │   │   ├── procirps.c
│   │   │   │   ├── ref.c
│   │   │   │   ├── replenish.c
│   │   │   │   ├── sources
│   │   │   │   ├── tdiutil.c
│   │   │   │   ├── thrdpool.c
│   │   │   │   ├── time.c
│   │   │   │   ├── type.h
│   │   │   │   ├── ulkd.def
│   │   │   │   ├── ulkd.rc
│   │   │   │   └── uri.c
│   │   │   ├── ulperf/
│   │   │   │   ├── atl.cpp
│   │   │   │   ├── init.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── ulctrs.h
│   │   │   │   ├── ulperf.cpp
│   │   │   │   ├── ulperf.def
│   │   │   │   ├── ulperf.h
│   │   │   │   ├── ulperf.ini
│   │   │   │   ├── ulperf.mof
│   │   │   │   ├── ulperf.rc
│   │   │   │   └── ulperf.rgs
│   │   │   ├── util/
│   │   │   │   ├── dtsetup.c
│   │   │   │   ├── dtsetup.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── precomp.h
│   │   │   │   ├── sources
│   │   │   │   ├── tul.c
│   │   │   │   └── tul.rc
│   │   │   ├── website/
│   │   │   │   ├── default.htm
│   │   │   │   └── made_pad.jpg
│   │   │   ├── win9x/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── errors.h
│   │   │   │   │   ├── structs.h
│   │   │   │   │   ├── ulapi9x.h
│   │   │   │   │   ├── vxd.inc
│   │   │   │   │   └── vxdinfo.h
│   │   │   │   ├── src/
│   │   │   │   │   ├── library/
│   │   │   │   │   │   ├── dynamic/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── ulapi.def
│   │   │   │   │   │   │   └── ulapi.rc
│   │   │   │   │   │   ├── static/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   └── ulapi.rc
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   └── ulapi.c
│   │   │   │   │   ├── listener/
│   │   │   │   │   │   ├── connmngr.c
│   │   │   │   │   │   ├── connmngr.h
│   │   │   │   │   │   ├── httputil.c
│   │   │   │   │   │   ├── listener.c
│   │   │   │   │   │   ├── listener.h
│   │   │   │   │   │   ├── listener.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── structs.c
│   │   │   │   │   ├── managed/
│   │   │   │   │   │   ├── async/
│   │   │   │   │   │   │   ├── go.bat
│   │   │   │   │   │   │   ├── mrcv.async.cool
│   │   │   │   │   │   │   ├── msnd.async.cool
│   │   │   │   │   │   │   ├── threadpoolone.cool
│   │   │   │   │   │   │   └── ulapi.async.cool
│   │   │   │   │   │   ├── go.bat
│   │   │   │   │   │   ├── god.bat
│   │   │   │   │   │   ├── mlistener.cool
│   │   │   │   │   │   ├── mrcv.cool
│   │   │   │   │   │   ├── msnd.cool
│   │   │   │   │   │   ├── tinyclient.cool
│   │   │   │   │   │   ├── tinyserver.cool
│   │   │   │   │   │   ├── ul.cool
│   │   │   │   │   │   └── ulapi.cool
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── chat/
│   │   │   │   │   │   │   ├── client/
│   │   │   │   │   │   │   │   ├── client.c
│   │   │   │   │   │   │   │   ├── client.rc
│   │   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── server/
│   │   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   │   ├── server.c
│   │   │   │   │   │   │   │   ├── server.rc
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── chat.h
│   │   │   │   │   │   │   └── dirs
│   │   │   │   │   │   ├── cmd/
│   │   │   │   │   │   │   ├── rcv/
│   │   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   │   ├── rcv.c
│   │   │   │   │   │   │   │   ├── rcv.rc
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── snd/
│   │   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   │   ├── snd.c
│   │   │   │   │   │   │   │   ├── snd.rc
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── cmd.h
│   │   │   │   │   │   │   └── dirs
│   │   │   │   │   │   ├── ulvxdobj/
│   │   │   │   │   │   │   ├── scripts/
│   │   │   │   │   │   │   │   ├── consumer-16-1.js
│   │   │   │   │   │   │   │   ├── producer-16-1.js
│   │   │   │   │   │   │   │   ├── ulapi.load.js
│   │   │   │   │   │   │   │   ├── ulapi.master-16-1.js
│   │   │   │   │   │   │   │   ├── ulapi.register-uri-1k.js
│   │   │   │   │   │   │   │   ├── ulapi.register-uri-2k.js
│   │   │   │   │   │   │   │   ├── ulapi.register-uri-4k.js
│   │   │   │   │   │   │   │   ├── ulapi.register-uri-8k.js
│   │   │   │   │   │   │   │   ├── ulapi.register-uri-null.js
│   │   │   │   │   │   │   │   ├── ulapi.registeruri.js
│   │   │   │   │   │   │   │   ├── ulapi.send-1-rcv-1.js
│   │   │   │   │   │   │   │   ├── ulapi.send-message-1024.js
│   │   │   │   │   │   │   │   ├── ulapi.send-message-128.js
│   │   │   │   │   │   │   │   ├── ulapi.send-message-2048.js
│   │   │   │   │   │   │   │   ├── ulapi.send-message-256.js
│   │   │   │   │   │   │   │   ├── ulapi.send-message-4096.js
│   │   │   │   │   │   │   │   ├── ulapi.send-message-512.js
│   │   │   │   │   │   │   │   ├── ulapi.send-message-chunked-16-128.js
│   │   │   │   │   │   │   │   ├── ulapi.send-message-null.js
│   │   │   │   │   │   │   │   ├── ulapi.unload.js
│   │   │   │   │   │   │   │   ├── ulapi.unregisteruri.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-1.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-1024.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-128.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-16.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-2.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-2048.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-256.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-32.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-4.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-4096.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-512.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-64.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-8.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-case.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix-uppercase.js
│   │   │   │   │   │   │   │   ├── ulapi.url-prefix.js
│   │   │   │   │   │   │   │   ├── ulapi.urlmatch.js
│   │   │   │   │   │   │   │   ├── vxd.load.js
│   │   │   │   │   │   │   │   ├── vxd.master-16-1.js
│   │   │   │   │   │   │   │   ├── vxd.register-uri-1k.js
│   │   │   │   │   │   │   │   ├── vxd.register-uri-2k.js
│   │   │   │   │   │   │   │   ├── vxd.register-uri-4k.js
│   │   │   │   │   │   │   │   ├── vxd.register-uri-8k.js
│   │   │   │   │   │   │   │   ├── vxd.register-uri-null.js
│   │   │   │   │   │   │   │   ├── vxd.registeruri.js
│   │   │   │   │   │   │   │   ├── vxd.send-1-rcv-1.js
│   │   │   │   │   │   │   │   ├── vxd.send-message-1024.js
│   │   │   │   │   │   │   │   ├── vxd.send-message-128.js
│   │   │   │   │   │   │   │   ├── vxd.send-message-2048.js
│   │   │   │   │   │   │   │   ├── vxd.send-message-256.js
│   │   │   │   │   │   │   │   ├── vxd.send-message-4096.js
│   │   │   │   │   │   │   │   ├── vxd.send-message-512.js
│   │   │   │   │   │   │   │   ├── vxd.send-message-chunked-16-128.js
│   │   │   │   │   │   │   │   ├── vxd.send-message-null.js
│   │   │   │   │   │   │   │   ├── vxd.unload.js
│   │   │   │   │   │   │   │   ├── vxd.unregisteruri.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-1.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-1024.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-128.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-16.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-2.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-2048.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-256.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-32.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-4.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-4096.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-512.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-64.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-8.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-case.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix-uppercase.js
│   │   │   │   │   │   │   │   ├── vxd.url-prefix.js
│   │   │   │   │   │   │   │   └── vxd.urlmatch.js
│   │   │   │   │   │   │   ├── buffer.cpp
│   │   │   │   │   │   │   ├── buffer.h
│   │   │   │   │   │   │   ├── buffer.rgs
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── overlapped.cpp
│   │   │   │   │   │   │   ├── overlapped.h
│   │   │   │   │   │   │   ├── overlapped.rgs
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   │   ├── ulapi.cpp
│   │   │   │   │   │   │   ├── ulapi.h
│   │   │   │   │   │   │   ├── ulapi.rgs
│   │   │   │   │   │   │   ├── ulvxdobj.cpp
│   │   │   │   │   │   │   ├── ulvxdobj.def
│   │   │   │   │   │   │   ├── ulvxdobj.dsp
│   │   │   │   │   │   │   ├── ulvxdobj.dsw
│   │   │   │   │   │   │   ├── ulvxdobj.idl
│   │   │   │   │   │   │   ├── ulvxdobj.rc
│   │   │   │   │   │   │   ├── vxdcontrol.cpp
│   │   │   │   │   │   │   ├── vxdcontrol.h
│   │   │   │   │   │   │   ├── vxdcontrol.rgs
│   │   │   │   │   │   │   ├── win32handle.cpp
│   │   │   │   │   │   │   ├── win32handle.h
│   │   │   │   │   │   │   └── win32handle.rgs
│   │   │   │   │   │   ├── vxd/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── vxd.c
│   │   │   │   │   │   │   └── vxd.rc
│   │   │   │   │   │   └── dirs
│   │   │   │   │   ├── vxd/
│   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   ├── debug.c
│   │   │   │   │   │   │   ├── event.asm
│   │   │   │   │   │   │   ├── memory.asm
│   │   │   │   │   │   │   ├── misc.asm
│   │   │   │   │   │   │   ├── precompvxd.h
│   │   │   │   │   │   │   ├── startup.asm
│   │   │   │   │   │   │   └── vxdmain.c
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   └── ul.def
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── sources.inc
│   │   │   │   │   │   └── ul.rc
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   ├── dirs
│   │   │   ├── ipc.txt
│   │   │   └── readme.txt
│   │   ├── ulrtl/
│   │   │   ├── kernel/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── user/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── _hashfn.h
│   │   │   ├── dirs
│   │   │   ├── extcrap.h
│   │   │   ├── httptypes.h
│   │   │   ├── kdebug.h
│   │   │   ├── misc.c
│   │   │   ├── misc.h
│   │   │   ├── parse.c
│   │   │   ├── parsep.h
│   │   │   ├── precomp.h
│   │   │   ├── precomp9x.h
│   │   │   ├── rcvhdrs.c
│   │   │   ├── rcvhdrs.h
│   │   │   ├── readme.txt
│   │   │   ├── sources.inc
│   │   │   └── udebug.h
│   │   ├── clean.bat
│   │   ├── dirs
│   │   ├── dtrel.bat
│   │   ├── icecap.bat
│   │   ├── icepick.inc
│   │   └── readme.txt
│   ├── img/
│   │   ├── admsamp/
│   │   │   ├── adsutil/
│   │   │   │   └── x86/
│   │   │   │       └── adsutil.exe
│   │   │   ├── adsutil.vbs
│   │   │   ├── chaccess.vbs
│   │   │   ├── contftp.vbs
│   │   │   ├── contsrv.vbs
│   │   │   ├── contweb.vbs
│   │   │   ├── dispnode.vbs
│   │   │   ├── disptree.vbs
│   │   │   ├── findweb.vbs
│   │   │   ├── mkw3site.vbs
│   │   │   ├── mkwebdir.vbs
│   │   │   ├── pauseftp.vbs
│   │   │   ├── pausesrv.vbs
│   │   │   ├── pauseweb.vbs
│   │   │   ├── startftp.vbs
│   │   │   ├── startsrv.vbs
│   │   │   ├── startweb.vbs
│   │   │   ├── stopftp.vbs
│   │   │   ├── stopsrv.vbs
│   │   │   ├── stopweb.vbs
│   │   │   └── synciwam.vbs
│   │   ├── aspjava/
│   │   │   ├── application.class
│   │   │   ├── iapplicationobject.class
│   │   │   ├── iasperror.class
│   │   │   ├── ireadcookie.class
│   │   │   ├── irequest.class
│   │   │   ├── irequestdictionary.class
│   │   │   ├── iresponse.class
│   │   │   ├── iscriptingcontext.class
│   │   │   ├── iserver.class
│   │   │   ├── isessionobject.class
│   │   │   ├── istringlist.class
│   │   │   ├── ivariantdictionary.class
│   │   │   ├── iwritecookie.class
│   │   │   ├── request.class
│   │   │   ├── response.class
│   │   │   ├── scriptingcontext.class
│   │   │   ├── server.class
│   │   │   └── session.class
│   │   ├── common/
│   │   │   ├── binplace.txt
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── custerr/
│   │   │   ├── 400.htm
│   │   │   ├── 401-1.htm
│   │   │   ├── 401-2.htm
│   │   │   ├── 401-3.htm
│   │   │   ├── 401-4.htm
│   │   │   ├── 401-5.htm
│   │   │   ├── 403-1.htm
│   │   │   ├── 403-10.htm
│   │   │   ├── 403-11.htm
│   │   │   ├── 403-12.htm
│   │   │   ├── 403-13.htm
│   │   │   ├── 403-15.htm
│   │   │   ├── 403-16.htm
│   │   │   ├── 403-17.htm
│   │   │   ├── 403-2.htm
│   │   │   ├── 403-3.htm
│   │   │   ├── 403-4.htm
│   │   │   ├── 403-5.htm
│   │   │   ├── 403-6.htm
│   │   │   ├── 403-7.htm
│   │   │   ├── 403-8.htm
│   │   │   ├── 403-9.htm
│   │   │   ├── 403.htm
│   │   │   ├── 404-1.htm
│   │   │   ├── 404b.htm
│   │   │   ├── 405.htm
│   │   │   ├── 406.htm
│   │   │   ├── 407.htm
│   │   │   ├── 410.htm
│   │   │   ├── 412.htm
│   │   │   ├── 414.htm
│   │   │   ├── 500-100.asp
│   │   │   ├── 500-11.htm
│   │   │   ├── 500-12.htm
│   │   │   ├── 500-13.htm
│   │   │   ├── 500-14.htm
│   │   │   ├── 500-15.htm
│   │   │   ├── 500.htm
│   │   │   ├── 501.htm
│   │   │   ├── 502.htm
│   │   │   └── htmla.htm
│   │   ├── help/
│   │   │   ├── common/
│   │   │   │   ├── sign/
│   │   │   │   │   ├── alpha/
│   │   │   │   │   │   └── hhctrl.ocx
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── hhctrl.ocx
│   │   │   │   │   └── hhctrl.inf
│   │   │   │   ├── alpha.cab
│   │   │   │   ├── bestwith.gif
│   │   │   │   ├── cntimage.gif
│   │   │   │   ├── cocss.css
│   │   │   │   ├── colegal.htm
│   │   │   │   ├── cotoc.bmp
│   │   │   │   ├── coua.css
│   │   │   │   ├── dialogla.class
│   │   │   │   ├── element.class
│   │   │   │   ├── elementl.class
│   │   │   │   ├── hhctrl.class
│   │   │   │   ├── i386.cab
│   │   │   │   ├── indexpan.class
│   │   │   │   ├── loc.prp
│   │   │   │   ├── onestep.gif
│   │   │   │   ├── relatedd.class
│   │   │   │   ├── sitemapp.class
│   │   │   │   ├── treecanv.class
│   │   │   │   ├── treeview.class
│   │   │   │   └── up.gif
│   │   │   ├── fonts/
│   │   │   │   ├── verdana.ttf
│   │   │   │   ├── verdanab.ttf
│   │   │   │   ├── verdanai.ttf
│   │   │   │   └── verdanaz.ttf
│   │   │   ├── htmldocs/
│   │   │   │   └── iisdocs.htm
│   │   │   ├── iisnts/
│   │   │   │   ├── htm/
│   │   │   │   │   ├── admsamp/
│   │   │   │   │   │   ├── adsutil.htm
│   │   │   │   │   │   ├── chaccess.htm
│   │   │   │   │   │   ├── contftp.htm
│   │   │   │   │   │   ├── contsrv.htm
│   │   │   │   │   │   ├── contweb.htm
│   │   │   │   │   │   ├── default.htm
│   │   │   │   │   │   ├── dispnode.htm
│   │   │   │   │   │   ├── disptree.htm
│   │   │   │   │   │   ├── findweb.htm
│   │   │   │   │   │   ├── iiasabt.htm
│   │   │   │   │   │   ├── mkw3dir.htm
│   │   │   │   │   │   ├── mkw3site.htm
│   │   │   │   │   │   ├── pauseftp.htm
│   │   │   │   │   │   ├── pausesrv.htm
│   │   │   │   │   │   ├── pauseweb.htm
│   │   │   │   │   │   ├── startftp.htm
│   │   │   │   │   │   ├── startsrv.htm
│   │   │   │   │   │   ├── startweb.htm
│   │   │   │   │   │   ├── stopftp.htm
│   │   │   │   │   │   ├── stopsrv.htm
│   │   │   │   │   │   └── stopweb.htm
│   │   │   │   │   ├── asp/
│   │   │   │   │   │   ├── art/
│   │   │   │   │   │   │   ├── 00_01.gif
│   │   │   │   │   │   │   ├── 00_02.gif
│   │   │   │   │   │   │   ├── 3tier.gif
│   │   │   │   │   │   │   ├── browcap1.gif
│   │   │   │   │   │   │   ├── browcap2.gif
│   │   │   │   │   │   │   ├── browcap3.gif
│   │   │   │   │   │   │   ├── iisaostr.gif
│   │   │   │   │   │   │   ├── iisarch.gif
│   │   │   │   │   │   │   ├── iiswam.gif
│   │   │   │   │   │   │   ├── inherit.gif
│   │   │   │   │   │   │   ├── isapi2.gif
│   │   │   │   │   │   │   ├── meta1.gif
│   │   │   │   │   │   │   ├── metaprop.gif
│   │   │   │   │   │   │   ├── metastru.gif
│   │   │   │   │   │   │   ├── pf_comp.gif
│   │   │   │   │   │   │   ├── pf_exec.gif
│   │   │   │   │   │   │   ├── pf_exit.gif
│   │   │   │   │   │   │   ├── pf_proc.gif
│   │   │   │   │   │   │   ├── pf_redir.gif
│   │   │   │   │   │   │   ├── pf_trans.gif
│   │   │   │   │   │   │   ├── pict1.gif
│   │   │   │   │   │   │   ├── pict1_a.gif
│   │   │   │   │   │   │   ├── pict1_b.gif
│   │   │   │   │   │   │   ├── pict1_c.gif
│   │   │   │   │   │   │   ├── pict2.gif
│   │   │   │   │   │   │   ├── pict3.gif
│   │   │   │   │   │   │   ├── pict4.gif
│   │   │   │   │   │   │   ├── pict5.gif
│   │   │   │   │   │   │   ├── seccont.gif
│   │   │   │   │   │   │   ├── transcook.gif
│   │   │   │   │   │   │   └── wdna.gif
│   │   │   │   │   │   ├── adsi0aat.htm
│   │   │   │   │   │   ├── adsi0elr.htm
│   │   │   │   │   │   ├── adsi0ewj.htm
│   │   │   │   │   │   ├── adsi0gmo.htm
│   │   │   │   │   │   ├── adsi0j8l.htm
│   │   │   │   │   │   ├── adsi1k1f.htm
│   │   │   │   │   │   ├── adsi1np4.htm
│   │   │   │   │   │   ├── adsi51o0.htm
│   │   │   │   │   │   ├── adsi52wj.htm
│   │   │   │   │   │   ├── adsi57hv.htm
│   │   │   │   │   │   ├── adsi5eud.htm
│   │   │   │   │   │   ├── adsi5ewo.htm
│   │   │   │   │   │   ├── adsi5fzk.htm
│   │   │   │   │   │   ├── adsi5ga8.htm
│   │   │   │   │   │   ├── adsi5ius.htm
│   │   │   │   │   │   ├── adsi5wmi.htm
│   │   │   │   │   │   ├── adsi65yr.htm
│   │   │   │   │   │   ├── adsi6c38.htm
│   │   │   │   │   │   ├── adsi6pio.htm
│   │   │   │   │   │   ├── adsi7703.htm
│   │   │   │   │   │   ├── adsi7qpf.htm
│   │   │   │   │   │   ├── adsi7vcf.htm
│   │   │   │   │   │   ├── adsi91kk.htm
│   │   │   │   │   │   ├── adsi9hb9.htm
│   │   │   │   │   │   ├── adsi9iat.htm
│   │   │   │   │   │   ├── aint0p0l.htm
│   │   │   │   │   │   ├── aint1aud.htm
│   │   │   │   │   │   ├── aint59pv.htm
│   │   │   │   │   │   ├── aint6xf2.htm
│   │   │   │   │   │   ├── aint735a.htm
│   │   │   │   │   │   ├── aint7e9l.htm
│   │   │   │   │   │   ├── aint8alu.htm
│   │   │   │   │   │   ├── aint9055.htm
│   │   │   │   │   │   ├── aint94dh.htm
│   │   │   │   │   │   ├── aogu0t6f.htm
│   │   │   │   │   │   ├── aogu2ek3.htm
│   │   │   │   │   │   ├── aogu2wab.htm
│   │   │   │   │   │   ├── aogu3boz.htm
│   │   │   │   │   │   ├── aogu3cs3.htm
│   │   │   │   │   │   ├── aogu6pkp.htm
│   │   │   │   │   │   ├── aogu7vub.htm
│   │   │   │   │   │   ├── aogu8syt.htm
│   │   │   │   │   │   ├── aore05ix.htm
│   │   │   │   │   │   ├── aore0ard.htm
│   │   │   │   │   │   ├── aore0drm.htm
│   │   │   │   │   │   ├── aore0ejo.htm
│   │   │   │   │   │   ├── aore0hro.htm
│   │   │   │   │   │   ├── aore0vhv.htm
│   │   │   │   │   │   ├── aore0wvb.htm
│   │   │   │   │   │   ├── aore0x0z.htm
│   │   │   │   │   │   ├── aore0zvp.htm
│   │   │   │   │   │   ├── aore136t.htm
│   │   │   │   │   │   ├── aore19lx.htm
│   │   │   │   │   │   ├── aore1jw9.htm
│   │   │   │   │   │   ├── aore1o6d.htm
│   │   │   │   │   │   ├── aore1p5x.htm
│   │   │   │   │   │   ├── aore1v8z.htm
│   │   │   │   │   │   ├── aore20mq.htm
│   │   │   │   │   │   ├── aore2s13.htm
│   │   │   │   │   │   ├── aore2u3p.htm
│   │   │   │   │   │   ├── aore2xpu.htm
│   │   │   │   │   │   ├── aore32cw.htm
│   │   │   │   │   │   ├── aore32n9.htm
│   │   │   │   │   │   ├── aore3945.htm
│   │   │   │   │   │   ├── aore3cbp.htm
│   │   │   │   │   │   ├── aore3mqv.htm
│   │   │   │   │   │   ├── aore3q79.htm
│   │   │   │   │   │   ├── aore3ype.htm
│   │   │   │   │   │   ├── aore43si.htm
│   │   │   │   │   │   ├── aore45ph.htm
│   │   │   │   │   │   ├── aore4h6b.htm
│   │   │   │   │   │   ├── aore4his.htm
│   │   │   │   │   │   ├── aore4mcz.htm
│   │   │   │   │   │   ├── aore4mum.htm
│   │   │   │   │   │   ├── aore4qia.htm
│   │   │   │   │   │   ├── aore4z1h.htm
│   │   │   │   │   │   ├── aore50h1.htm
│   │   │   │   │   │   ├── aore588k.htm
│   │   │   │   │   │   ├── aore5e78.htm
│   │   │   │   │   │   ├── aore5g8k.htm
│   │   │   │   │   │   ├── aore5kmo.htm
│   │   │   │   │   │   ├── aore5msk.htm
│   │   │   │   │   │   ├── aore5pyr.htm
│   │   │   │   │   │   ├── aore5ucl.htm
│   │   │   │   │   │   ├── aore5xis.htm
│   │   │   │   │   │   ├── aore5yzz.htm
│   │   │   │   │   │   ├── aore5z5f.htm
│   │   │   │   │   │   ├── aore5zz9.htm
│   │   │   │   │   │   ├── aore60yt.htm
│   │   │   │   │   │   ├── aore65b9.htm
│   │   │   │   │   │   ├── aore6g11.htm
│   │   │   │   │   │   ├── aore6r8l.htm
│   │   │   │   │   │   ├── aore6sh1.htm
│   │   │   │   │   │   ├── aore74dw.htm
│   │   │   │   │   │   ├── aore77mt.htm
│   │   │   │   │   │   ├── aore79rk.htm
│   │   │   │   │   │   ├── aore7bg0.htm
│   │   │   │   │   │   ├── aore7d7p.htm
│   │   │   │   │   │   ├── aore7gpx.htm
│   │   │   │   │   │   ├── aore7zn6.htm
│   │   │   │   │   │   ├── aore8din.htm
│   │   │   │   │   │   ├── aore8m5s.htm
│   │   │   │   │   │   ├── aore8v5e.htm
│   │   │   │   │   │   ├── aore91o3.htm
│   │   │   │   │   │   ├── aore94th.htm
│   │   │   │   │   │   ├── aore97cp.htm
│   │   │   │   │   │   ├── aore9qpg.htm
│   │   │   │   │   │   ├── apro0001.htm
│   │   │   │   │   │   ├── apro00vn.htm
│   │   │   │   │   │   ├── apro02d5.htm
│   │   │   │   │   │   ├── apro02ss.htm
│   │   │   │   │   │   ├── apro03hh.htm
│   │   │   │   │   │   ├── apro063p.htm
│   │   │   │   │   │   ├── apro06m1.htm
│   │   │   │   │   │   ├── apro08o3.htm
│   │   │   │   │   │   ├── apro0alq.htm
│   │   │   │   │   │   ├── apro0bhh.htm
│   │   │   │   │   │   ├── apro0blk.htm
│   │   │   │   │   │   ├── apro0eib.htm
│   │   │   │   │   │   ├── apro0eya.htm
│   │   │   │   │   │   ├── apro0gkl.htm
│   │   │   │   │   │   ├── apro0i5w.htm
│   │   │   │   │   │   ├── apro0ir0.htm
│   │   │   │   │   │   ├── apro0j39.htm
│   │   │   │   │   │   ├── apro0mm1.htm
│   │   │   │   │   │   ├── apro0nj8.htm
│   │   │   │   │   │   ├── apro0r72.htm
│   │   │   │   │   │   ├── apro0rqs.htm
│   │   │   │   │   │   ├── apro0rw4.htm
│   │   │   │   │   │   ├── apro0u1x.htm
│   │   │   │   │   │   ├── apro0vol.htm
│   │   │   │   │   │   ├── apro0vtw.htm
│   │   │   │   │   │   ├── apro0wfn.htm
│   │   │   │   │   │   ├── apro0y44.htm
│   │   │   │   │   │   ├── apro0zxh.htm
│   │   │   │   │   │   ├── apro12d2.htm
│   │   │   │   │   │   ├── apro13on.htm
│   │   │   │   │   │   ├── apro15np.htm
│   │   │   │   │   │   ├── apro17j9.htm
│   │   │   │   │   │   ├── apro186q.htm
│   │   │   │   │   │   ├── apro18dh.htm
│   │   │   │   │   │   ├── apro18mx.htm
│   │   │   │   │   │   ├── apro19ys.htm
│   │   │   │   │   │   ├── apro1b5f.htm
│   │   │   │   │   │   ├── apro1bsk.htm
│   │   │   │   │   │   ├── apro1bxh.htm
│   │   │   │   │   │   ├── apro1cms.htm
│   │   │   │   │   │   ├── apro1cmt.htm
│   │   │   │   │   │   ├── apro1g9z.htm
│   │   │   │   │   │   ├── apro1h9v.htm
│   │   │   │   │   │   ├── apro1hir.htm
│   │   │   │   │   │   ├── apro1iqw.htm
│   │   │   │   │   │   ├── apro1k8j.htm
│   │   │   │   │   │   ├── apro1k9x.htm
│   │   │   │   │   │   ├── apro1l9v.htm
│   │   │   │   │   │   ├── apro1shf.htm
│   │   │   │   │   │   ├── apro1var.htm
│   │   │   │   │   │   ├── apro1xb9.htm
│   │   │   │   │   │   ├── apro1yr6.htm
│   │   │   │   │   │   ├── apro1zms.htm
│   │   │   │   │   │   ├── apro1zp0.htm
│   │   │   │   │   │   ├── apro22hx.htm
│   │   │   │   │   │   ├── apro236t.htm
│   │   │   │   │   │   ├── apro252j.htm
│   │   │   │   │   │   ├── apro252w.htm
│   │   │   │   │   │   ├── apro26gc.htm
│   │   │   │   │   │   ├── apro27xh.htm
│   │   │   │   │   │   ├── apro29bs.htm
│   │   │   │   │   │   ├── apro2an9.htm
│   │   │   │   │   │   ├── apro2be6.htm
│   │   │   │   │   │   ├── apro2egg.htm
│   │   │   │   │   │   ├── apro2fzt.htm
│   │   │   │   │   │   ├── apro2h42.htm
│   │   │   │   │   │   ├── apro2h4i.htm
│   │   │   │   │   │   ├── apro2icl.htm
│   │   │   │   │   │   ├── apro2jhh.htm
│   │   │   │   │   │   ├── apro2jtz.htm
│   │   │   │   │   │   ├── apro2k1l.htm
│   │   │   │   │   │   ├── apro2m3r.htm
│   │   │   │   │   │   ├── apro2n1v.htm
│   │   │   │   │   │   ├── apro2ofm.htm
│   │   │   │   │   │   ├── apro2otv.htm
│   │   │   │   │   │   ├── apro2qur.htm
│   │   │   │   │   │   ├── apro2v53.htm
│   │   │   │   │   │   ├── apro2wml.htm
│   │   │   │   │   │   ├── apro2y7n.htm
│   │   │   │   │   │   ├── apro2yd0.htm
│   │   │   │   │   │   ├── apro2yoz.htm
│   │   │   │   │   │   ├── apro3038.htm
│   │   │   │   │   │   ├── apro31o4.htm
│   │   │   │   │   │   ├── apro32b7.htm
│   │   │   │   │   │   ├── apro33on.htm
│   │   │   │   │   │   ├── apro33tx.htm
│   │   │   │   │   │   ├── apro34u0.htm
│   │   │   │   │   │   ├── apro34xl.htm
│   │   │   │   │   │   ├── apro365j.htm
│   │   │   │   │   │   ├── apro3679.htm
│   │   │   │   │   │   ├── apro36p1.htm
│   │   │   │   │   │   ├── apro39d1.htm
│   │   │   │   │   │   ├── apro3bcj.htm
│   │   │   │   │   │   ├── apro3c50.htm
│   │   │   │   │   │   ├── apro3gj7.htm
│   │   │   │   │   │   ├── apro3gmd.htm
│   │   │   │   │   │   ├── apro3gtw.htm
│   │   │   │   │   │   ├── apro3hym.htm
│   │   │   │   │   │   ├── apro3jfp.htm
│   │   │   │   │   │   ├── apro3mlv.htm
│   │   │   │   │   │   ├── apro3nho.htm
│   │   │   │   │   │   ├── apro3ovb.htm
│   │   │   │   │   │   ├── apro3ppv.htm
│   │   │   │   │   │   ├── apro3qlk.htm
│   │   │   │   │   │   ├── apro3r50.htm
│   │   │   │   │   │   ├── apro3usl.htm
│   │   │   │   │   │   ├── apro3wj7.htm
│   │   │   │   │   │   ├── apro3x10.htm
│   │   │   │   │   │   ├── apro3z3n.htm
│   │   │   │   │   │   ├── apro3zz9.htm
│   │   │   │   │   │   ├── apro43jd.htm
│   │   │   │   │   │   ├── apro4483.htm
│   │   │   │   │   │   ├── apro45ki.htm
│   │   │   │   │   │   ├── apro473o.htm
│   │   │   │   │   │   ├── apro47ad.htm
│   │   │   │   │   │   ├── apro47mt.htm
│   │   │   │   │   │   ├── apro49f6.htm
│   │   │   │   │   │   ├── apro4a99.htm
│   │   │   │   │   │   ├── apro4bar.htm
│   │   │   │   │   │   ├── apro4e3p.htm
│   │   │   │   │   │   ├── apro4ejo.htm
│   │   │   │   │   │   ├── apro4ied.htm
│   │   │   │   │   │   ├── apro4j3b.htm
│   │   │   │   │   │   ├── apro4jaj.htm
│   │   │   │   │   │   ├── apro4kfg.htm
│   │   │   │   │   │   ├── apro4l9h.htm
│   │   │   │   │   │   ├── apro4li9.htm
│   │   │   │   │   │   ├── apro4lpd.htm
│   │   │   │   │   │   ├── apro4mcu.htm
│   │   │   │   │   │   ├── apro4mqt.htm
│   │   │   │   │   │   ├── apro4nxs.htm
│   │   │   │   │   │   ├── apro4put.htm
│   │   │   │   │   │   ├── apro4ry1.htm
│   │   │   │   │   │   ├── apro4s9w.htm
│   │   │   │   │   │   ├── apro4s9x.htm
│   │   │   │   │   │   ├── apro4sab.htm
│   │   │   │   │   │   ├── apro4syt.htm
│   │   │   │   │   │   ├── apro4u1x.htm
│   │   │   │   │   │   ├── apro4vxo.htm
│   │   │   │   │   │   ├── apro4wko.htm
│   │   │   │   │   │   ├── apro4x5x.htm
│   │   │   │   │   │   ├── apro4xlw.htm
│   │   │   │   │   │   ├── apro4zlg.htm
│   │   │   │   │   │   ├── apro50z8.htm
│   │   │   │   │   │   ├── apro52jp.htm
│   │   │   │   │   │   ├── apro531h.htm
│   │   │   │   │   │   ├── apro53g4.htm
│   │   │   │   │   │   ├── apro53qc.htm
│   │   │   │   │   │   ├── apro54th.htm
│   │   │   │   │   │   ├── apro54u0.htm
│   │   │   │   │   │   ├── apro5ahz.htm
│   │   │   │   │   │   ├── apro5ak3.htm
│   │   │   │   │   │   ├── apro5ak8.htm
│   │   │   │   │   │   ├── apro5bhk.htm
│   │   │   │   │   │   ├── apro5d0y.htm
│   │   │   │   │   │   ├── apro5gs0.htm
│   │   │   │   │   │   ├── apro5i0k.htm
│   │   │   │   │   │   ├── apro5jj8.htm
│   │   │   │   │   │   ├── apro5myb.htm
│   │   │   │   │   │   ├── apro5nao.htm
│   │   │   │   │   │   ├── apro5ndw.htm
│   │   │   │   │   │   ├── apro5oro.htm
│   │   │   │   │   │   ├── apro5pd0.htm
│   │   │   │   │   │   ├── apro5q2b.htm
│   │   │   │   │   │   ├── apro5qi0.htm
│   │   │   │   │   │   ├── apro5sxf.htm
│   │   │   │   │   │   ├── apro5vse.htm
│   │   │   │   │   │   ├── apro5wv8.htm
│   │   │   │   │   │   ├── apro5x6a.htm
│   │   │   │   │   │   ├── apro61dg.htm
│   │   │   │   │   │   ├── apro64br.htm
│   │   │   │   │   │   ├── apro64vo.htm
│   │   │   │   │   │   ├── apro64x1.htm
│   │   │   │   │   │   ├── apro65rk.htm
│   │   │   │   │   │   ├── apro65rn.htm
│   │   │   │   │   │   ├── apro66pf.htm
│   │   │   │   │   │   ├── apro68bx.htm
│   │   │   │   │   │   ├── apro6db9.htm
│   │   │   │   │   │   ├── apro6e9g.htm
│   │   │   │   │   │   ├── apro6fjr.htm
│   │   │   │   │   │   ├── apro6grp.htm
│   │   │   │   │   │   ├── apro6j1h.htm
│   │   │   │   │   │   ├── apro6jok.htm
│   │   │   │   │   │   ├── apro6khg.htm
│   │   │   │   │   │   ├── apro6oj6.htm
│   │   │   │   │   │   ├── apro6p6c.htm
│   │   │   │   │   │   ├── apro6ros.htm
│   │   │   │   │   │   ├── apro6tgk.htm
│   │   │   │   │   │   ├── apro6vxq.htm
│   │   │   │   │   │   ├── apro6wbp.htm
│   │   │   │   │   │   ├── apro6wbs.htm
│   │   │   │   │   │   ├── apro6wmd.htm
│   │   │   │   │   │   ├── apro6xb9.htm
│   │   │   │   │   │   ├── apro6xij.htm
│   │   │   │   │   │   ├── apro6zj9.htm
│   │   │   │   │   │   ├── apro709w.htm
│   │   │   │   │   │   ├── apro7183.htm
│   │   │   │   │   │   ├── apro719q.htm
│   │   │   │   │   │   ├── apro755x.htm
│   │   │   │   │   │   ├── apro767i.htm
│   │   │   │   │   │   ├── apro76b7.htm
│   │   │   │   │   │   ├── apro76cz.htm
│   │   │   │   │   │   ├── apro76ek.htm
│   │   │   │   │   │   ├── apro76sz.htm
│   │   │   │   │   │   ├── apro799g.htm
│   │   │   │   │   │   ├── apro7ag3.htm
│   │   │   │   │   │   ├── apro7e43.htm
│   │   │   │   │   │   ├── apro7e9g.htm
│   │   │   │   │   │   ├── apro7ezx.htm
│   │   │   │   │   │   ├── apro7f1j.htm
│   │   │   │   │   │   ├── apro7feb.htm
│   │   │   │   │   │   ├── apro7his.htm
│   │   │   │   │   │   ├── apro7hus.htm
│   │   │   │   │   │   ├── apro7jfw.htm
│   │   │   │   │   │   ├── apro7mlv.htm
│   │   │   │   │   │   ├── apro7otg.htm
│   │   │   │   │   │   ├── apro7p9w.htm
│   │   │   │   │   │   ├── apro7qum.htm
│   │   │   │   │   │   ├── apro7tmb.htm
│   │   │   │   │   │   ├── apro7vdw.htm
│   │   │   │   │   │   ├── apro7vg4.htm
│   │   │   │   │   │   ├── apro7wa8.htm
│   │   │   │   │   │   ├── apro7x9f.htm
│   │   │   │   │   │   ├── apro7zcg.htm
│   │   │   │   │   │   ├── apro852d.htm
│   │   │   │   │   │   ├── apro85ir.htm
│   │   │   │   │   │   ├── apro871z.htm
│   │   │   │   │   │   ├── apro87p0.htm
│   │   │   │   │   │   ├── apro87ua.htm
│   │   │   │   │   │   ├── apro892d.htm
│   │   │   │   │   │   ├── apro89v7.htm
│   │   │   │   │   │   ├── apro8e5q.htm
│   │   │   │   │   │   ├── apro8hma.htm
│   │   │   │   │   │   ├── apro8kqh.htm
│   │   │   │   │   │   ├── apro8l7p.htm
│   │   │   │   │   │   ├── apro8mco.htm
│   │   │   │   │   │   ├── apro8mr7.htm
│   │   │   │   │   │   ├── apro8myb.htm
│   │   │   │   │   │   ├── apro8njo.htm
│   │   │   │   │   │   ├── apro8ods.htm
│   │   │   │   │   │   ├── apro8p0l.htm
│   │   │   │   │   │   ├── apro8p7y.htm
│   │   │   │   │   │   ├── apro8s11.htm
│   │   │   │   │   │   ├── apro8ss3.htm
│   │   │   │   │   │   ├── apro8u91.htm
│   │   │   │   │   │   ├── apro8v6t.htm
│   │   │   │   │   │   ├── apro8wv9.htm
│   │   │   │   │   │   ├── apro8zad.htm
│   │   │   │   │   │   ├── apro92yb.htm
│   │   │   │   │   │   ├── apro94yt.htm
│   │   │   │   │   │   ├── apro96jp.htm
│   │   │   │   │   │   ├── apro9ael.htm
│   │   │   │   │   │   ├── apro9bcj.htm
│   │   │   │   │   │   ├── apro9d2r.htm
│   │   │   │   │   │   ├── apro9fhw.htm
│   │   │   │   │   │   ├── apro9fla.htm
│   │   │   │   │   │   ├── apro9gdq.htm
│   │   │   │   │   │   ├── apro9hif.htm
│   │   │   │   │   │   ├── apro9i5h.htm
│   │   │   │   │   │   ├── apro9isl.htm
│   │   │   │   │   │   ├── apro9k11.htm
│   │   │   │   │   │   ├── apro9k85.htm
│   │   │   │   │   │   ├── apro9l5x.htm
│   │   │   │   │   │   ├── apro9lf4.htm
│   │   │   │   │   │   ├── apro9lte.htm
│   │   │   │   │   │   ├── apro9m44.htm
│   │   │   │   │   │   ├── apro9mk4.htm
│   │   │   │   │   │   ├── apro9nz9.htm
│   │   │   │   │   │   ├── apro9of9.htm
│   │   │   │   │   │   ├── apro9q43.htm
│   │   │   │   │   │   ├── apro9q79.htm
│   │   │   │   │   │   ├── apro9r38.htm
│   │   │   │   │   │   ├── apro9rsp.htm
│   │   │   │   │   │   ├── apro9rug.htm
│   │   │   │   │   │   ├── apro9smr.htm
│   │   │   │   │   │   ├── apro9tkj.htm
│   │   │   │   │   │   ├── apro9vqd.htm
│   │   │   │   │   │   ├── apro9wv8.htm
│   │   │   │   │   │   ├── apro9zfr.htm
│   │   │   │   │   │   ├── apro9zon.htm
│   │   │   │   │   │   ├── aspguide.htm
│   │   │   │   │   │   ├── asps6hmb.htm
│   │   │   │   │   │   ├── asptut00.htm
│   │   │   │   │   │   ├── asptut01.htm
│   │   │   │   │   │   ├── asptut02.htm
│   │   │   │   │   │   ├── asptut03.htm
│   │   │   │   │   │   ├── comp0001.htm
│   │   │   │   │   │   ├── comp0002.htm
│   │   │   │   │   │   ├── comp0003.htm
│   │   │   │   │   │   ├── comp0004.htm
│   │   │   │   │   │   ├── comp00vo.htm
│   │   │   │   │   │   ├── comp02cz.htm
│   │   │   │   │   │   ├── comp052m.htm
│   │   │   │   │   │   ├── comp09dg.htm
│   │   │   │   │   │   ├── comp0g8e.htm
│   │   │   │   │   │   ├── comp0gkt.htm
│   │   │   │   │   │   ├── comp0hr9.htm
│   │   │   │   │   │   ├── comp0ir0.htm
│   │   │   │   │   │   ├── comp0mw5.htm
│   │   │   │   │   │   ├── comp0xpg.htm
│   │   │   │   │   │   ├── comp14fm.htm
│   │   │   │   │   │   ├── comp1ag5.htm
│   │   │   │   │   │   ├── comp1c37.htm
│   │   │   │   │   │   ├── comp1cqa.htm
│   │   │   │   │   │   ├── comp1d9v.htm
│   │   │   │   │   │   ├── comp1g11.htm
│   │   │   │   │   │   ├── comp1j8u.htm
│   │   │   │   │   │   ├── comp1lma.htm
│   │   │   │   │   │   ├── comp1q0j.htm
│   │   │   │   │   │   ├── comp1qt0.htm
│   │   │   │   │   │   ├── comp1vol.htm
│   │   │   │   │   │   ├── comp20hg.htm
│   │   │   │   │   │   ├── comp254p.htm
│   │   │   │   │   │   ├── comp275c.htm
│   │   │   │   │   │   ├── comp2bhw.htm
│   │   │   │   │   │   ├── comp2m0k.htm
│   │   │   │   │   │   ├── comp2mer.htm
│   │   │   │   │   │   ├── comp2vc5.htm
│   │   │   │   │   │   ├── comp2wby.htm
│   │   │   │   │   │   ├── comp32g5.htm
│   │   │   │   │   │   ├── comp34a4.htm
│   │   │   │   │   │   ├── comp3790.htm
│   │   │   │   │   │   ├── comp39lx.htm
│   │   │   │   │   │   ├── comp3epe.htm
│   │   │   │   │   │   ├── comp3hf8.htm
│   │   │   │   │   │   ├── comp3u7h.htm
│   │   │   │   │   │   ├── comp3xx0.htm
│   │   │   │   │   │   ├── comp4290.htm
│   │   │   │   │   │   ├── comp46lv.htm
│   │   │   │   │   │   ├── comp4d2o.htm
│   │   │   │   │   │   ├── comp4dk5.htm
│   │   │   │   │   │   ├── comp4ng2.htm
│   │   │   │   │   │   ├── comp4rzb.htm
│   │   │   │   │   │   ├── comp4z90.htm
│   │   │   │   │   │   ├── comp5279.htm
│   │   │   │   │   │   ├── comp559v.htm
│   │   │   │   │   │   ├── comp59f8.htm
│   │   │   │   │   │   ├── comp5dtf.htm
│   │   │   │   │   │   ├── comp5h4k.htm
│   │   │   │   │   │   ├── comp5smd.htm
│   │   │   │   │   │   ├── comp5z77.htm
│   │   │   │   │   │   ├── comp6ant.htm
│   │   │   │   │   │   ├── comp6fzo.htm
│   │   │   │   │   │   ├── comp6hnp.htm
│   │   │   │   │   │   ├── comp6jms.htm
│   │   │   │   │   │   ├── comp6okl.htm
│   │   │   │   │   │   ├── comp6ulw.htm
│   │   │   │   │   │   ├── comp6xt0.htm
│   │   │   │   │   │   ├── comp6yer.htm
│   │   │   │   │   │   ├── comp735f.htm
│   │   │   │   │   │   ├── comp7aw5.htm
│   │   │   │   │   │   ├── comp7bsj.htm
│   │   │   │   │   │   ├── comp7cby.htm
│   │   │   │   │   │   ├── comp7dv8.htm
│   │   │   │   │   │   ├── comp7g8k.htm
│   │   │   │   │   │   ├── comp7k37.htm
│   │   │   │   │   │   ├── comp7ohc.htm
│   │   │   │   │   │   ├── comp7pmc.htm
│   │   │   │   │   │   ├── comp87ub.htm
│   │   │   │   │   │   ├── comp89h0.htm
│   │   │   │   │   │   ├── comp8bsj.htm
│   │   │   │   │   │   ├── comp8f3n.htm
│   │   │   │   │   │   ├── comp8kdp.htm
│   │   │   │   │   │   ├── comp8oa4.htm
│   │   │   │   │   │   ├── comp8r1w.htm
│   │   │   │   │   │   ├── comp8sdv.htm
│   │   │   │   │   │   ├── comp8wf9.htm
│   │   │   │   │   │   ├── comp8xv8.htm
│   │   │   │   │   │   ├── comp9dq0.htm
│   │   │   │   │   │   ├── dire0bz9.htm
│   │   │   │   │   │   ├── dire5jmt.htm
│   │   │   │   │   │   ├── dire5t0u.htm
│   │   │   │   │   │   ├── dire7ixx.htm
│   │   │   │   │   │   ├── dire8dr8.htm
│   │   │   │   │   │   ├── dire92zp.htm
│   │   │   │   │   │   ├── eadg01v7.htm
│   │   │   │   │   │   ├── eadg12ib.htm
│   │   │   │   │   │   ├── eadg1s9x.htm
│   │   │   │   │   │   ├── eadg26ed.htm
│   │   │   │   │   │   ├── eadg26pf.htm
│   │   │   │   │   │   ├── eadg2hnz.htm
│   │   │   │   │   │   ├── eadg2v3n.htm
│   │   │   │   │   │   ├── eadg346f.htm
│   │   │   │   │   │   ├── eadg39v0.htm
│   │   │   │   │   │   ├── eadg3ctz.htm
│   │   │   │   │   │   ├── eadg3l80.htm
│   │   │   │   │   │   ├── eadg3r1s.htm
│   │   │   │   │   │   ├── eadg3wqc.htm
│   │   │   │   │   │   ├── eadg4cbp.htm
│   │   │   │   │   │   ├── eadg4d9v.htm
│   │   │   │   │   │   ├── eadg4n77.htm
│   │   │   │   │   │   ├── eadg4o37.htm
│   │   │   │   │   │   ├── eadg4whf.htm
│   │   │   │   │   │   ├── eadg6303.htm
│   │   │   │   │   │   ├── eadg6cbl.htm
│   │   │   │   │   │   ├── eadg6dv2.htm
│   │   │   │   │   │   ├── eadg6e7n.htm
│   │   │   │   │   │   ├── eadg6isz.htm
│   │   │   │   │   │   ├── eadg7j8u.htm
│   │   │   │   │   │   ├── eadg7lmh.htm
│   │   │   │   │   │   ├── eadg7lpv.htm
│   │   │   │   │   │   ├── eadg7r5f.htm
│   │   │   │   │   │   ├── eadg8e43.htm
│   │   │   │   │   │   ├── eadg8fcn.htm
│   │   │   │   │   │   ├── eadg8nlf.htm
│   │   │   │   │   │   ├── eadg8qpj.htm
│   │   │   │   │   │   ├── eadg8tdf.htm
│   │   │   │   │   │   ├── eadg8v73.htm
│   │   │   │   │   │   ├── eadg9947.htm
│   │   │   │   │   │   ├── eadg9mp1.htm
│   │   │   │   │   │   ├── eadg9s3d.htm
│   │   │   │   │   │   ├── eadg9s8i.htm
│   │   │   │   │   │   ├── glob2y90.htm
│   │   │   │   │   │   ├── glob3gj7.htm
│   │   │   │   │   │   ├── glob4b5f.htm
│   │   │   │   │   │   ├── glob4f78.htm
│   │   │   │   │   │   ├── glob5j03.htm
│   │   │   │   │   │   ├── glob63vp.htm
│   │   │   │   │   │   ├── glob6t84.htm
│   │   │   │   │   │   ├── glob6zc4.htm
│   │   │   │   │   │   ├── glob822b.htm
│   │   │   │   │   │   ├── iiapsess.htm
│   │   │   │   │   │   ├── iiaptran.htm
│   │   │   │   │   │   ├── iiwaabt.htm
│   │   │   │   │   │   ├── iiwaaspw.htm
│   │   │   │   │   │   ├── iiwabasi.htm
│   │   │   │   │   │   ├── iiwabs.htm
│   │   │   │   │   │   ├── iiwachng.htm
│   │   │   │   │   │   ├── iiwacoll.htm
│   │   │   │   │   │   ├── iiwacomu.htm
│   │   │   │   │   │   ├── iiwacont.htm
│   │   │   │   │   │   ├── iiwadata.htm
│   │   │   │   │   │   ├── iiwadbug.htm
│   │   │   │   │   │   ├── iiwaform.htm
│   │   │   │   │   │   ├── iiwainc.htm
│   │   │   │   │   │   ├── iiwanew.htm
│   │   │   │   │   │   ├── iiwaobb.htm
│   │   │   │   │   │   ├── iiwaobu.htm
│   │   │   │   │   │   ├── iiwaproc.htm
│   │   │   │   │   │   ├── iiwaref.htm
│   │   │   │   │   │   ├── iiwaref1.gif
│   │   │   │   │   │   ├── iiwascln.htm
│   │   │   │   │   │   ├── iiwauslw.htm
│   │   │   │   │   │   ├── iiwavar.htm
│   │   │   │   │   │   ├── iiwawelc.htm
│   │   │   │   │   │   ├── perf1w13.htm
│   │   │   │   │   │   ├── perf24dq.htm
│   │   │   │   │   │   ├── perf4i5v.htm
│   │   │   │   │   │   ├── perf4vsj.htm
│   │   │   │   │   │   ├── perf6j1v.htm
│   │   │   │   │   │   ├── perf6o37.htm
│   │   │   │   │   │   ├── perf7xnp.htm
│   │   │   │   │   │   ├── perf9ini.htm
│   │   │   │   │   │   ├── scri2u91.htm
│   │   │   │   │   │   ├── scri4bol.htm
│   │   │   │   │   │   ├── scri8mcl.htm
│   │   │   │   │   │   ├── vbob02lv.htm
│   │   │   │   │   │   ├── vbob04vo.htm
│   │   │   │   │   │   ├── vbob0b8z.htm
│   │   │   │   │   │   ├── vbob0rvw.htm
│   │   │   │   │   │   ├── vbob0ss4.htm
│   │   │   │   │   │   ├── vbob0wkl.htm
│   │   │   │   │   │   ├── vbob0z3o.htm
│   │   │   │   │   │   ├── vbob129a.htm
│   │   │   │   │   │   ├── vbob12d0.htm
│   │   │   │   │   │   ├── vbob155x.htm
│   │   │   │   │   │   ├── vbob188j.htm
│   │   │   │   │   │   ├── vbob1d0k.htm
│   │   │   │   │   │   ├── vbob1dtg.htm
│   │   │   │   │   │   ├── vbob1fsi.htm
│   │   │   │   │   │   ├── vbob1n04.htm
│   │   │   │   │   │   ├── vbob1qzp.htm
│   │   │   │   │   │   ├── vbob1whf.htm
│   │   │   │   │   │   ├── vbob1wxc.htm
│   │   │   │   │   │   ├── vbob246s.htm
│   │   │   │   │   │   ├── vbob2rxh.htm
│   │   │   │   │   │   ├── vbob2sis.htm
│   │   │   │   │   │   ├── vbob2ub7.htm
│   │   │   │   │   │   ├── vbob2w2t.htm
│   │   │   │   │   │   ├── vbob2xf2.htm
│   │   │   │   │   │   ├── vbob33ll.htm
│   │   │   │   │   │   ├── vbob38aa.htm
│   │   │   │   │   │   ├── vbob38hf.htm
│   │   │   │   │   │   ├── vbob3wbp.htm
│   │   │   │   │   │   ├── vbob3z77.htm
│   │   │   │   │   │   ├── vbob4eg7.htm
│   │   │   │   │   │   ├── vbob4fl9.htm
│   │   │   │   │   │   ├── vbob4ht1.htm
│   │   │   │   │   │   ├── vbob4hv7.htm
│   │   │   │   │   │   ├── vbob51gr.htm
│   │   │   │   │   │   ├── vbob53hj.htm
│   │   │   │   │   │   ├── vbob53n7.htm
│   │   │   │   │   │   ├── vbob554k.htm
│   │   │   │   │   │   ├── vbob596b.htm
│   │   │   │   │   │   ├── vbob5ovi.htm
│   │   │   │   │   │   ├── vbob5pke.htm
│   │   │   │   │   │   ├── vbob5sj8.htm
│   │   │   │   │   │   ├── vbob5tpq.htm
│   │   │   │   │   │   ├── vbob5uem.htm
│   │   │   │   │   │   ├── vbob5ulw.htm
│   │   │   │   │   │   ├── vbob5vg3.htm
│   │   │   │   │   │   ├── vbob5vsj.htm
│   │   │   │   │   │   ├── vbob60kw.htm
│   │   │   │   │   │   ├── vbob61gz.htm
│   │   │   │   │   │   ├── vbob67ol.htm
│   │   │   │   │   │   ├── vbob6iwj.htm
│   │   │   │   │   │   ├── vbob6j1v.htm
│   │   │   │   │   │   ├── vbob6ugj.htm
│   │   │   │   │   │   ├── vbob6x82.htm
│   │   │   │   │   │   ├── vbob6zkv.htm
│   │   │   │   │   │   ├── vbob72uc.htm
│   │   │   │   │   │   ├── vbob742t.htm
│   │   │   │   │   │   ├── vbob74l0.htm
│   │   │   │   │   │   ├── vbob74tk.htm
│   │   │   │   │   │   ├── vbob762b.htm
│   │   │   │   │   │   ├── vbob7838.htm
│   │   │   │   │   │   ├── vbob79ke.htm
│   │   │   │   │   │   ├── vbob7fs5.htm
│   │   │   │   │   │   ├── vbob7fw4.htm
│   │   │   │   │   │   ├── vbob7m1x.htm
│   │   │   │   │   │   ├── vbob7x83.htm
│   │   │   │   │   │   ├── vbob7yya.htm
│   │   │   │   │   │   ├── vbob7z78.htm
│   │   │   │   │   │   ├── vbob84h7.htm
│   │   │   │   │   │   ├── vbob87j9.htm
│   │   │   │   │   │   ├── vbob8b6s.htm
│   │   │   │   │   │   ├── vbob8bu4.htm
│   │   │   │   │   │   ├── vbob8h10.htm
│   │   │   │   │   │   ├── vbob8kz6.htm
│   │   │   │   │   │   ├── vbob8my6.htm
│   │   │   │   │   │   ├── vbob8o4z.htm
│   │   │   │   │   │   ├── vbob8q5h.htm
│   │   │   │   │   │   ├── vbob8rl0.htm
│   │   │   │   │   │   ├── vbob8zw4.htm
│   │   │   │   │   │   ├── vbob98iw.htm
│   │   │   │   │   │   ├── vbob9aat.htm
│   │   │   │   │   │   ├── vbob9gpx.htm
│   │   │   │   │   │   ├── vbob9lrn.htm
│   │   │   │   │   │   ├── vbob9pid.htm
│   │   │   │   │   │   ├── vbob9waa.htm
│   │   │   │   │   │   └── xmli70z0.htm
│   │   │   │   │   ├── core/
│   │   │   │   │   │   ├── 00_01.gif
│   │   │   │   │   │   ├── 00_02.gif
│   │   │   │   │   │   ├── 3tier.gif
│   │   │   │   │   │   ├── aore0tpg.htm
│   │   │   │   │   │   ├── aore2ep0.htm
│   │   │   │   │   │   ├── apro4ysk.htm
│   │   │   │   │   │   ├── apro5nao.htm
│   │   │   │   │   │   ├── apro6z04.htm
│   │   │   │   │   │   ├── asp_asp.htm
│   │   │   │   │   │   ├── asp_basp_accdatasource.htm
│   │   │   │   │   │   ├── asp_basp_aspobjqrefc.htm
│   │   │   │   │   │   ├── asp_basp_buildasp.htm
│   │   │   │   │   │   ├── asp_basp_create.htm
│   │   │   │   │   │   ├── asp_basp_debugaspscr.htm
│   │   │   │   │   │   ├── asp_basp_includingfiles.htm
│   │   │   │   │   │   ├── asp_basp_interacting.htm
│   │   │   │   │   │   ├── asp_basp_managingsessions.htm
│   │   │   │   │   │   ├── asp_basp_processuserin.htm
│   │   │   │   │   │   ├── asp_basp_sendcontent.htm
│   │   │   │   │   │   ├── asp_basp_setobjscope.htm
│   │   │   │   │   │   ├── asp_basp_understandtrans.htm
│   │   │   │   │   │   ├── asp_basp_usingcomp.htm
│   │   │   │   │   │   ├── asp_basp_usingvariables.htm
│   │   │   │   │   │   ├── asp_basp_workingwcol.htm
│   │   │   │   │   │   ├── asp_basp_workingwithscript.htm
│   │   │   │   │   │   ├── asp_basp_writingprocs.htm
│   │   │   │   │   │   ├── asp_tut_00.asp
│   │   │   │   │   │   ├── asp_tut_01.asp
│   │   │   │   │   │   ├── asp_tut_02.asp
│   │   │   │   │   │   ├── asp_tut_03.asp
│   │   │   │   │   │   ├── asp_und_impchanges.htm
│   │   │   │   │   │   ├── asp_und_introtoasp.htm
│   │   │   │   │   │   ├── asp_und_introtohtm.htm
│   │   │   │   │   │   ├── asp_und_whatsnew.htm
│   │   │   │   │   │   ├── aspg_aspg.htm
│   │   │   │   │   │   ├── browcap1.gif
│   │   │   │   │   │   ├── browcap2.gif
│   │   │   │   │   │   ├── browcap3.gif
│   │   │   │   │   │   ├── ca_aboutapps.htm
│   │   │   │   │   │   ├── ca_aboutsrvrapps.htm
│   │   │   │   │   │   ├── ca_apppoolque.htm
│   │   │   │   │   │   ├── ca_appsrtptdir.gif
│   │   │   │   │   │   ├── ca_cachingapps.htm
│   │   │   │   │   │   ├── ca_cfgapppools.htm
│   │   │   │   │   │   ├── ca_cfgstddedmodes.htm
│   │   │   │   │   │   ├── ca_cfgwrkridentity.htm
│   │   │   │   │   │   ├── ca_configapps.htm
│   │   │   │   │   │   ├── ca_configasp.htm
│   │   │   │   │   │   ├── ca_configcgi.htm
│   │   │   │   │   │   ├── ca_configsrv4apps.htm
│   │   │   │   │   │   ├── ca_cpuaccount.htm
│   │   │   │   │   │   ├── ca_creatingapps.htm
│   │   │   │   │   │   ├── ca_dedappmode.htm
│   │   │   │   │   │   ├── ca_enableaspdebug.htm
│   │   │   │   │   │   ├── ca_healthmonitor.htm
│   │   │   │   │   │   ├── ca_idletimeout.htm
│   │   │   │   │   │   ├── ca_installingisapi.htm
│   │   │   │   │   │   ├── ca_isolatingapps.htm
│   │   │   │   │   │   ├── ca_orphwrkrprocess.htm
│   │   │   │   │   │   ├── ca_processdmndstart.htm
│   │   │   │   │   │   ├── ca_processoraffinity.htm
│   │   │   │   │   │   ├── ca_processrecycling.htm
│   │   │   │   │   │   ├── ca_rapidfailprotect.htm
│   │   │   │   │   │   ├── ca_recycwrkrprocess.htm
│   │   │   │   │   │   ├── ca_settappmappings.htm
│   │   │   │   │   │   ├── ca_stopisolated.htm
│   │   │   │   │   │   ├── ca_switchmodes.htm
│   │   │   │   │   │   ├── ca_webgardens.htm
│   │   │   │   │   │   ├── ca_websitepropui.gif
│   │   │   │   │   │   ├── ca_websitpropui.gif
│   │   │   │   │   │   ├── caution.gif
│   │   │   │   │   │   ├── cerr_aboutcusterr.htm
│   │   │   │   │   │   ├── cerr_addingcustom.htm
│   │   │   │   │   │   ├── cerr_custerr.htm
│   │   │   │   │   │   ├── cerr_enablingasp.htm
│   │   │   │   │   │   ├── cerr_enablingcustom.htm
│   │   │   │   │   │   ├── cl_as.htm
│   │   │   │   │   │   ├── cl_as_aboutsupported.htm
│   │   │   │   │   │   ├── cl_as_applications.htm
│   │   │   │   │   │   ├── cl_as_backuprestoreiisconfig.htm
│   │   │   │   │   │   ├── cl_as_exportimportiisconfig.htm
│   │   │   │   │   │   ├── cl_as_ftpsites.htm
│   │   │   │   │   │   ├── cl_as_ftpvirtualdirs.htm
│   │   │   │   │   │   ├── cl_as_supported.htm
│   │   │   │   │   │   ├── cl_as_websites.htm
│   │   │   │   │   │   ├── cl_as_webvirtualdirs.htm
│   │   │   │   │   │   ├── comp5z77.htm
│   │   │   │   │   │   ├── comp6i5w.htm
│   │   │   │   │   │   ├── comp8bsj.htm
│   │   │   │   │   │   ├── dedicatedappmode.gif
│   │   │   │   │   │   ├── dwa_ada_ada.htm
│   │   │   │   │   │   ├── dwa_ada_adooverview.htm
│   │   │   │   │   │   ├── dwa_ada_chooscnlado.htm
│   │   │   │   │   │   ├── dwa_ada_remdatabind.htm
│   │   │   │   │   │   ├── dwa_ada_ustoredprocwado.htm
│   │   │   │   │   │   ├── dwa_cs_about.htm
│   │   │   │   │   │   ├── dwa_cs_committing.htm
│   │   │   │   │   │   ├── dwa_cs_declaring.htm
│   │   │   │   │   │   ├── dwa_cs_queuing.htm
│   │   │   │   │   │   ├── dwa_cs_registering.htm
│   │   │   │   │   │   ├── dwa_cs_restricting.htm
│   │   │   │   │   │   ├── dwa_cs_using.htm
│   │   │   │   │   │   ├── dwa_cs_writing.htm
│   │   │   │   │   │   ├── dwa_des_acc_acc.htm
│   │   │   │   │   │   ├── dwa_des_acc_setcodepage.htm
│   │   │   │   │   │   ├── dwa_des_acc_setlocaleid.htm
│   │   │   │   │   │   ├── dwa_des_conappflo.htm
│   │   │   │   │   │   ├── dwa_des_conappfloappcon.htm
│   │   │   │   │   │   ├── dwa_des_conappfloccsp.htm
│   │   │   │   │   │   ├── dwa_des_conappfloccspcac.htm
│   │   │   │   │   │   ├── dwa_des_conappfloccspcli.htm
│   │   │   │   │   │   ├── dwa_des_defappbou.htm
│   │   │   │   │   │   ├── dwa_des_defappbousim.htm
│   │   │   │   │   │   ├── dwa_des_defappbousimsec.htm
│   │   │   │   │   │   ├── dwa_des_desdec.htm
│   │   │   │   │   │   ├── dwa_dwa.htm
│   │   │   │   │   │   ├── dwa_ovr_buildingon.htm
│   │   │   │   │   │   ├── dwa_ovr_iisarc.htm
│   │   │   │   │   │   ├── dwa_ovr_iisarccomp.htm
│   │   │   │   │   │   ├── dwa_ovr_iisarccore.htm
│   │   │   │   │   │   ├── dwa_ovr_iisarcreq.htm
│   │   │   │   │   │   ├── dwa_ovr_mswindisiapparc.htm
│   │   │   │   │   │   ├── dwa_ovr_overview.htm
│   │   │   │   │   │   ├── dwa_ovr_thenewsysdes.htm
│   │   │   │   │   │   ├── dwa_pro_destransapps.htm
│   │   │   │   │   │   ├── dwa_pro_proctrans.htm
│   │   │   │   │   │   ├── dwa_pro_transproctech.htm
│   │   │   │   │   │   ├── dwa_scl_aspscriptingopt.htm
│   │   │   │   │   │   ├── dwa_scl_dataaccperf.htm
│   │   │   │   │   │   ├── dwa_scl_deshiperfisapi.htm
│   │   │   │   │   │   ├── dwa_scl_devscacomps.htm
│   │   │   │   │   │   ├── dwa_scl_devscl.htm
│   │   │   │   │   │   ├── dwa_scl_devsclaspapps.htm
│   │   │   │   │   │   ├── dwa_scl_iisconfigopt.htm
│   │   │   │   │   │   ├── dwa_scl_perfscltest.htm
│   │   │   │   │   │   ├── dwa_sec_accclicerts.htm
│   │   │   │   │   │   ├── dwa_sec_addseccons.htm
│   │   │   │   │   │   ├── dwa_sec_passseccon.htm
│   │   │   │   │   │   ├── dwa_sec_secram.htm
│   │   │   │   │   │   ├── dwa_tec_adsi.htm
│   │   │   │   │   │   ├── dwa_tec_compserv.htm
│   │   │   │   │   │   ├── dwa_tec_devtech.htm
│   │   │   │   │   │   ├── dwa_tec_dhtml.htm
│   │   │   │   │   │   ├── dwa_tec_wsc.htm
│   │   │   │   │   │   ├── dwa_tec_xml.htm
│   │   │   │   │   │   ├── ftp_setftpmessages.htm
│   │   │   │   │   │   ├── gl_glossary.htm
│   │   │   │   │   │   ├── gs_faq.htm
│   │   │   │   │   │   ├── gs_features.htm
│   │   │   │   │   │   ├── gs_getstarted.htm
│   │   │   │   │   │   ├── gs_iissnapin.htm
│   │   │   │   │   │   ├── gs_installingiis.htm
│   │   │   │   │   │   ├── gs_new.gif
│   │   │   │   │   │   ├── gs_opcomp.htm
│   │   │   │   │   │   ├── gs_relnotes.htm
│   │   │   │   │   │   ├── gs_roadmap.htm
│   │   │   │   │   │   ├── gs_webres.htm
│   │   │   │   │   │   ├── gs_whatschanged.htm
│   │   │   │   │   │   ├── ica.htm
│   │   │   │   │   │   ├── ica_arc.htm
│   │   │   │   │   │   ├── ica_arc_adrotm.htm
│   │   │   │   │   │   ├── ica_arc_adrotmga.htm
│   │   │   │   │   │   ├── ica_arc_adrotp.htm
│   │   │   │   │   │   ├── ica_arc_adrotpborder.htm
│   │   │   │   │   │   ├── ica_arc_adrotpclick.htm
│   │   │   │   │   │   ├── ica_arc_adrotptf.htm
│   │   │   │   │   │   ├── ica_arc_redf.htm
│   │   │   │   │   │   ├── ica_arc_rosf.htm
│   │   │   │   │   │   ├── ica_bcc.htm
│   │   │   │   │   │   ├── ica_bcc_browseci.htm
│   │   │   │   │   │   ├── ica_bcc_retbrowsecc.htm
│   │   │   │   │   │   ├── ica_clc.htm
│   │   │   │   │   │   ├── ica_clc_collist.htm
│   │   │   │   │   │   ├── ica_clc_colm.htm
│   │   │   │   │   │   ├── ica_clc_colmgetlistc.htm
│   │   │   │   │   │   ├── ica_clc_colmgetlisti.htm
│   │   │   │   │   │   ├── ica_clc_colmgetnextd.htm
│   │   │   │   │   │   ├── ica_clc_colmgetnextu.htm
│   │   │   │   │   │   ├── ica_clc_colmgetnthd.htm
│   │   │   │   │   │   ├── ica_clc_colmgetnthu.htm
│   │   │   │   │   │   ├── ica_clc_colmgetpred.htm
│   │   │   │   │   │   ├── ica_clc_colmgetpreu.htm
│   │   │   │   │   │   ├── ica_cnt.htm
│   │   │   │   │   │   ├── ica_cnt_get.htm
│   │   │   │   │   │   ├── ica_cnt_increment.htm
│   │   │   │   │   │   ├── ica_cnt_remove.htm
│   │   │   │   │   │   ├── ica_cnt_set.htm
│   │   │   │   │   │   ├── ica_crc.htm
│   │   │   │   │   │   ├── ica_crc_choosecon.htm
│   │   │   │   │   │   ├── ica_crc_conschedfile.htm
│   │   │   │   │   │   ├── ica_crc_getallcon.htm
│   │   │   │   │   │   ├── ica_dac.htm
│   │   │   │   │   │   ├── ica_fac.htm
│   │   │   │   │   │   ├── ica_luc_atend.htm
│   │   │   │   │   │   ├── ica_luc_bytesre.htm
│   │   │   │   │   │   ├── ica_luc_bytesse.htm
│   │   │   │   │   │   ├── ica_luc_clientp.htm
│   │   │   │   │   │   ├── ica_luc_closelog.htm
│   │   │   │   │   │   ├── ica_luc_cookie.htm
│   │   │   │   │   │   ├── ica_luc_custf.htm
│   │   │   │   │   │   ├── ica_luc_datetime.htm
│   │   │   │   │   │   ├── ica_luc_method.htm
│   │   │   │   │   │   ├── ica_luc_openlog.htm
│   │   │   │   │   │   ├── ica_luc_protsta.htm
│   │   │   │   │   │   ├── ica_luc_protver.htm
│   │   │   │   │   │   ├── ica_luc_readfilt.htm
│   │   │   │   │   │   ├── ica_luc_readlog.htm
│   │   │   │   │   │   ├── ica_luc_referer.htm
│   │   │   │   │   │   ├── ica_luc_serverip.htm
│   │   │   │   │   │   ├── ica_luc_servername.htm
│   │   │   │   │   │   ├── ica_luc_serverport.htm
│   │   │   │   │   │   ├── ica_luc_servicename.htm
│   │   │   │   │   │   ├── ica_luc_timetaken.htm
│   │   │   │   │   │   ├── ica_luc_uername.htm
│   │   │   │   │   │   ├── ica_luc_uriquery.htm
│   │   │   │   │   │   ├── ica_luc_uristem.htm
│   │   │   │   │   │   ├── ica_luc_useragent.htm
│   │   │   │   │   │   ├── ica_luc_win32sta.htm
│   │   │   │   │   │   ├── ica_luc_writelog.htm
│   │   │   │   │   │   ├── ica_pgc.htm
│   │   │   │   │   │   ├── ica_pgc_.htm
│   │   │   │   │   │   ├── ica_pgc_hits.htm
│   │   │   │   │   │   ├── ica_pgc_phit.htm
│   │   │   │   │   │   ├── ica_pgc_reset.htm
│   │   │   │   │   │   ├── ica_prm.htm
│   │   │   │   │   │   ├── ica_prm_ha.htm
│   │   │   │   │   │   ├── ica_sta.htm
│   │   │   │   │   │   ├── ica_tls.htm
│   │   │   │   │   │   ├── ica_tls_fe.htm
│   │   │   │   │   │   ├── ica_tls_owner.htm
│   │   │   │   │   │   ├── ica_tls_pe.htm
│   │   │   │   │   │   ├── ica_tls_pf.htm
│   │   │   │   │   │   ├── ica_tls_random.htm
│   │   │   │   │   │   ├── iiacess.htm
│   │   │   │   │   │   ├── iiacnsc1.gif
│   │   │   │   │   │   ├── iiacnsc2.gif
│   │   │   │   │   │   ├── iicodir1.gif
│   │   │   │   │   │   ├── iicrysc.gif
│   │   │   │   │   │   ├── iicshpm.htm
│   │   │   │   │   │   ├── iis_banr.gif
│   │   │   │   │   │   ├── iisarch.gif
│   │   │   │   │   │   ├── iisnapshot.gif
│   │   │   │   │   │   ├── iiswam.gif
│   │   │   │   │   │   ├── iivsovr1.gif
│   │   │   │   │   │   ├── iivsovr2.gif
│   │   │   │   │   │   ├── iivsovr3.gif
│   │   │   │   │   │   ├── iivsovr4.gif
│   │   │   │   │   │   ├── iivsovr5.gif
│   │   │   │   │   │   ├── iivsovr6.gif
│   │   │   │   │   │   ├── important.gif
│   │   │   │   │   │   ├── inherit.gif
│   │   │   │   │   │   ├── isapi2.gif
│   │   │   │   │   │   ├── log_aboutlogging.htm
│   │   │   │   │   │   ├── log_converting2ncsa.htm
│   │   │   │   │   │   ├── log_customw3c.htm
│   │   │   │   │   │   ├── log_enablelogging.htm
│   │   │   │   │   │   ├── log_logging.htm
│   │   │   │   │   │   ├── log_savinglogfiles.htm
│   │   │   │   │   │   ├── log_seplogfiles.htm
│   │   │   │   │   │   ├── log_trackproc.htm
│   │   │   │   │   │   ├── mb_aboutmetabase.htm
│   │   │   │   │   │   ├── mb_config_about.htm
│   │   │   │   │   │   ├── mb_config_comments.htm
│   │   │   │   │   │   ├── mb_config_configuring.htm
│   │   │   │   │   │   ├── mb_config_extendschema.htm
│   │   │   │   │   │   ├── mb_config_writechanges.htm
│   │   │   │   │   │   ├── mb_ewr_aboutewr.htm
│   │   │   │   │   │   ├── mb_ewr_enablingeditwhilerunning.htm
│   │   │   │   │   │   ├── mb_ewr_ewr.htm
│   │   │   │   │   │   ├── mb_ewr_flowchart1.gif
│   │   │   │   │   │   ├── mb_ewr_uiconfig.gif
│   │   │   │   │   │   ├── mb_history_about.htm
│   │   │   │   │   │   ├── mb_history_confighistory.htm
│   │   │   │   │   │   ├── mb_history_history.htm
│   │   │   │   │   │   ├── mb_history_namingfiles.htm
│   │   │   │   │   │   ├── mb_history_write2disk.gif
│   │   │   │   │   │   ├── mb_history_write2disk.htm
│   │   │   │   │   │   ├── mb_impexp_importexport.htm
│   │   │   │   │   │   ├── mb_impexp_moveapp.htm
│   │   │   │   │   │   ├── mb_impexp_movesite.htm
│   │   │   │   │   │   ├── mb_impexp_recovery.htm
│   │   │   │   │   │   ├── mb_impexp_template.htm
│   │   │   │   │   │   ├── mb_interfaces.gif
│   │   │   │   │   │   ├── mb_metabase.htm
│   │   │   │   │   │   ├── mb_rely_backup.htm
│   │   │   │   │   │   ├── mb_rely_reliability.htm
│   │   │   │   │   │   ├── mb_rely_restore.htm
│   │   │   │   │   │   ├── mb_rely_rollback.htm
│   │   │   │   │   │   ├── mb_rely_rollbackmanually.htm
│   │   │   │   │   │   ├── mb_rely_rollbackui.htm
│   │   │   │   │   │   ├── mb_rely_snapshot.htm
│   │   │   │   │   │   ├── mb_scenario_ewr1.htm
│   │   │   │   │   │   ├── mb_scenario_ewr1step1.gif
│   │   │   │   │   │   ├── mb_scenario_ewr1step2.gif
│   │   │   │   │   │   ├── mb_scenario_ewr1step3.gif
│   │   │   │   │   │   ├── mb_scenario_ewr1step4.gif
│   │   │   │   │   │   ├── mb_scenario_ewr1step5.gif
│   │   │   │   │   │   ├── mb_scenario_ewr2.htm
│   │   │   │   │   │   ├── mb_scenario_ewr3.htm
│   │   │   │   │   │   ├── mb_scenario_ewr3step1.gif
│   │   │   │   │   │   ├── mb_scenario_ewr3step2.gif
│   │   │   │   │   │   ├── mb_scenario_ewr3step3.gif
│   │   │   │   │   │   ├── mb_scenario_ewr3step4.gif
│   │   │   │   │   │   ├── mb_scenario_ewr3step5.gif
│   │   │   │   │   │   ├── mb_scenario_ewr3step6.gif
│   │   │   │   │   │   ├── mb_scenario_ewr3step7.gif
│   │   │   │   │   │   ├── mb_scenario_ewr4.htm
│   │   │   │   │   │   ├── mb_scenario_ewr4step1.gif
│   │   │   │   │   │   ├── mb_scenario_ewr4step2.gif
│   │   │   │   │   │   ├── mb_scenario_ewr5.htm
│   │   │   │   │   │   ├── mb_scenario_ewr6.htm
│   │   │   │   │   │   ├── mb_scenario_ewr6step1.gif
│   │   │   │   │   │   ├── mb_scenario_ewr6step2.gif
│   │   │   │   │   │   ├── mb_scenario_ewr6step3.gif
│   │   │   │   │   │   ├── mb_scenario_ewr7.htm
│   │   │   │   │   │   ├── mb_scenario_ewr7step1.gif
│   │   │   │   │   │   ├── mb_scenario_ewr7step2.gif
│   │   │   │   │   │   ├── mb_scenario_ewr7step3.gif
│   │   │   │   │   │   ├── mb_scenario_ewr7step4a.gif
│   │   │   │   │   │   ├── mb_scenario_ewr7step4b.gif
│   │   │   │   │   │   ├── mb_scenario_ewr7step5a.gif
│   │   │   │   │   │   ├── mb_scenario_ewr7step5b.gif
│   │   │   │   │   │   ├── mb_scenario_ewr8.htm
│   │   │   │   │   │   ├── mb_scenario_ewr8step1a.gif
│   │   │   │   │   │   ├── mb_scenario_ewr8step1b.gif
│   │   │   │   │   │   ├── mb_scenario_history1.gif
│   │   │   │   │   │   ├── mb_scenario_history1.htm
│   │   │   │   │   │   ├── mb_scenario_history2.gif
│   │   │   │   │   │   ├── mb_scenario_history2.htm
│   │   │   │   │   │   ├── mb_scenario_history3.htm
│   │   │   │   │   │   ├── mb_scenario_history3step1.gif
│   │   │   │   │   │   ├── mb_scenario_history3step2.gif
│   │   │   │   │   │   ├── mb_scenario_history4.htm
│   │   │   │   │   │   ├── mb_scenario_history4step1.gif
│   │   │   │   │   │   ├── mb_scenario_history4step2.gif
│   │   │   │   │   │   ├── mb_scenario_history4step3.gif
│   │   │   │   │   │   ├── mb_scenario_scenarios.htm
│   │   │   │   │   │   ├── mb_sec_audit.htm
│   │   │   │   │   │   ├── mb_sec_encryptprop.htm
│   │   │   │   │   │   ├── mb_sec_filelevel.htm
│   │   │   │   │   │   ├── mb_sec_progaccess.htm
│   │   │   │   │   │   ├── mb_sec_renamerelocate.htm
│   │   │   │   │   │   ├── mb_sec_security.htm
│   │   │   │   │   │   ├── mb_startingiis.htm
│   │   │   │   │   │   ├── mb_stoppingiis.htm
│   │   │   │   │   │   ├── mb_structure.htm
│   │   │   │   │   │   ├── mb_structure_inheritance.htm
│   │   │   │   │   │   ├── mb_structure_mbfile.htm
│   │   │   │   │   │   ├── mb_structure_schema.htm
│   │   │   │   │   │   ├── meta1.gif
│   │   │   │   │   │   ├── metastru.gif
│   │   │   │   │   │   ├── navigationhelp.htm
│   │   │   │   │   │   ├── note.gif
│   │   │   │   │   │   ├── onestep.gif
│   │   │   │   │   │   ├── perf_cache.htm
│   │   │   │   │   │   ├── perf_cache_about.htm
│   │   │   │   │   │   ├── perf_cache_abtasp.htm
│   │   │   │   │   │   ├── perf_cache_abtasptemp.htm
│   │   │   │   │   │   ├── perf_cache_abtfile.htm
│   │   │   │   │   │   ├── perf_cache_abtkernel.htm
│   │   │   │   │   │   ├── perf_cache_apps.htm
│   │   │   │   │   │   ├── perf_cache_asp.htm
│   │   │   │   │   │   ├── perf_cache_aspfiles.htm
│   │   │   │   │   │   ├── perf_cache_asptemp.htm
│   │   │   │   │   │   ├── perf_cache_conasptemp.htm
│   │   │   │   │   │   ├── perf_cache_confile.htm
│   │   │   │   │   │   ├── perf_cache_confkernel.htm
│   │   │   │   │   │   ├── perf_cache_file.htm
│   │   │   │   │   │   ├── perf_cache_kernel.htm
│   │   │   │   │   │   ├── perf_cache_object.htm
│   │   │   │   │   │   ├── perf_cache_pae.htm
│   │   │   │   │   │   ├── perf_cache_scriptengine.htm
│   │   │   │   │   │   ├── perf_mem_aboutmemory.htm
│   │   │   │   │   │   ├── perf_mem_estimatetraffic.htm
│   │   │   │   │   │   ├── perf_mem_memory.htm
│   │   │   │   │   │   ├── perf_mem_processor.htm
│   │   │   │   │   │   ├── perf_mem_throttling.htm
│   │   │   │   │   │   ├── perf_mon.htm
│   │   │   │   │   │   ├── perf_mon_about.htm
│   │   │   │   │   │   ├── perf_mon_apps.htm
│   │   │   │   │   │   ├── perf_mon_hardware.htm
│   │   │   │   │   │   ├── perf_mon_tools.htm
│   │   │   │   │   │   ├── perf_net_aboutcapacity.htm
│   │   │   │   │   │   ├── perf_net_abthttpcomp.htm
│   │   │   │   │   │   ├── perf_net_calcconn.asp
│   │   │   │   │   │   ├── perf_net_chooseconn.htm
│   │   │   │   │   │   ├── perf_net_enablekeepalives.htm
│   │   │   │   │   │   ├── perf_net_httpcomp.htm
│   │   │   │   │   │   ├── perf_net_limitconn.htm
│   │   │   │   │   │   ├── perf_net_networkcapacity.htm
│   │   │   │   │   │   ├── perf_net_throttlebw.htm
│   │   │   │   │   │   ├── perf_net_timeout.htm
│   │   │   │   │   │   ├── perf_net_utilbandwdth.htm
│   │   │   │   │   │   ├── perf_scal_aboutscal.htm
│   │   │   │   │   │   ├── perf_scal_hostscale.htm
│   │   │   │   │   │   ├── perf_scal_scalability.htm
│   │   │   │   │   │   ├── perf_scal_scaledown.htm
│   │   │   │   │   │   ├── perf_scal_scaleout.htm
│   │   │   │   │   │   ├── perf_scal_scaleup.htm
│   │   │   │   │   │   ├── perf_scal_scaltesting.htm
│   │   │   │   │   │   ├── perf_tune.htm
│   │   │   │   │   │   ├── perf_tune_about.htm
│   │   │   │   │   │   ├── perf_tune_disk.htm
│   │   │   │   │   │   ├── perf_tune_settings.htm
│   │   │   │   │   │   ├── pf_comp.gif
│   │   │   │   │   │   ├── pf_exec.gif
│   │   │   │   │   │   ├── pf_exit.gif
│   │   │   │   │   │   ├── pf_proc.gif
│   │   │   │   │   │   ├── pf_redir.gif
│   │   │   │   │   │   ├── pf_trans.gif
│   │   │   │   │   │   ├── pict1.gif
│   │   │   │   │   │   ├── print.gif
│   │   │   │   │   │   ├── prog_ovr_devchoice.htm
│   │   │   │   │   │   ├── prog_ovr_keynames.htm
│   │   │   │   │   │   ├── prog_ovr_ovr.htm
│   │   │   │   │   │   ├── prog_prog.htm
│   │   │   │   │   │   ├── prog_scr_aboutadminscript.htm
│   │   │   │   │   │   ├── prog_scr_adminscripts.htm
│   │   │   │   │   │   ├── prog_scr_adsutil.htm
│   │   │   │   │   │   ├── prog_scr_chaccess.htm
│   │   │   │   │   │   ├── prog_scr_contftp.htm
│   │   │   │   │   │   ├── prog_scr_contsrv.htm
│   │   │   │   │   │   ├── prog_scr_contweb.htm
│   │   │   │   │   │   ├── prog_scr_dispnode.htm
│   │   │   │   │   │   ├── prog_scr_disptree.htm
│   │   │   │   │   │   ├── prog_scr_findweb.htm
│   │   │   │   │   │   ├── prog_scr_mkwebdir.htm
│   │   │   │   │   │   ├── prog_scr_mkwebsite.htm
│   │   │   │   │   │   ├── prog_scr_pauseftp.htm
│   │   │   │   │   │   ├── prog_scr_pausesrv.htm
│   │   │   │   │   │   ├── prog_scr_pauseweb.htm
│   │   │   │   │   │   ├── prog_scr_startftp.htm
│   │   │   │   │   │   ├── prog_scr_startsrv.htm
│   │   │   │   │   │   ├── prog_scr_startweb.htm
│   │   │   │   │   │   ├── prog_scr_stopftp.htm
│   │   │   │   │   │   ├── prog_scr_stopsrv.htm
│   │   │   │   │   │   ├── prog_scr_stopweb.htm
│   │   │   │   │   │   ├── prog_use_admtskusing.htm
│   │   │   │   │   │   ├── prog_use_manipulat.htm
│   │   │   │   │   │   ├── prog_use_ovr.htm
│   │   │   │   │   │   ├── prog_use_ovradisobjs.htm
│   │   │   │   │   │   ├── prog_use_ovradsicontain.htm
│   │   │   │   │   │   ├── prog_use_ovradsifeat.htm
│   │   │   │   │   │   ├── prog_use_ovrobjhier.htm
│   │   │   │   │   │   ├── prog_use_using.htm
│   │   │   │   │   │   ├── prog_wmi_about.htm
│   │   │   │   │   │   ├── prog_wmi_containerobj.htm
│   │   │   │   │   │   ├── prog_wmi_manipulatemeta.htm
│   │   │   │   │   │   ├── prog_wmi_objects.htm
│   │   │   │   │   │   ├── prog_wmi_objhierarchy.htm
│   │   │   │   │   │   ├── prog_wmi_using.htm
│   │   │   │   │   │   ├── pub_aboutpublishcnt.htm
│   │   │   │   │   │   ├── pub_addingfooter.htm
│   │   │   │   │   │   ├── pub_choosetool.htm
│   │   │   │   │   │   ├── pub_contentexpiration.htm
│   │   │   │   │   │   ├── pub_dav_aboutwebdav.htm
│   │   │   │   │   │   ├── pub_dav_appsoverview.htm
│   │   │   │   │   │   ├── pub_dav_createpubdir.htm
│   │   │   │   │   │   ├── pub_dav_dataasp.htm
│   │   │   │   │   │   ├── pub_dav_designdecsn.htm
│   │   │   │   │   │   ├── pub_dav_developtech.htm
│   │   │   │   │   │   ├── pub_dav_devscalapps.htm
│   │   │   │   │   │   ├── pub_dav_frontpage.htm
│   │   │   │   │   │   ├── pub_dav_processtrans.htm
│   │   │   │   │   │   ├── pub_dav_pubandmgfiles.htm
│   │   │   │   │   │   ├── pub_dav_pubie5.htm
│   │   │   │   │   │   ├── pub_dav_puboffice2k.htm
│   │   │   │   │   │   ├── pub_dav_pubwin2k.htm
│   │   │   │   │   │   ├── pub_dav_searchwebdavdir.htm
│   │   │   │   │   │   ├── pub_dav_secapps.htm
│   │   │   │   │   │   ├── pub_dav_webapps.htm
│   │   │   │   │   │   ├── pub_dav_webdav.htm
│   │   │   │   │   │   ├── pub_dav_webdavsecurity.htm
│   │   │   │   │   │   ├── pub_enablecontentexp.htm
│   │   │   │   │   │   ├── pub_publishcontent.htm
│   │   │   │   │   │   ├── pub_quicksitesetup.htm
│   │   │   │   │   │   ├── pub_svrsideincludes.htm
│   │   │   │   │   │   ├── pub_ucr.htm
│   │   │   │   │   │   ├── pub_usingasp.htm
│   │   │   │   │   │   ├── pub_usingcntntexpir.htm
│   │   │   │   │   │   ├── qss_aboutwebsitesetup.htm
│   │   │   │   │   │   ├── qss_ftp_ftpsitesetup.htm
│   │   │   │   │   │   ├── qss_ftp_installing.htm
│   │   │   │   │   │   ├── qss_quicksite.htm
│   │   │   │   │   │   ├── qss_websitesetup.htm
│   │   │   │   │   │   ├── qss_wss_abouthomedir.htm
│   │   │   │   │   │   ├── qss_wss_aboutredirreqs.htm
│   │   │   │   │   │   ├── qss_wss_aboutvirtdirs.htm
│   │   │   │   │   │   ├── qss_wss_aboutwebsitesetup.htm
│   │   │   │   │   │   ├── qss_wss_changehome.htm
│   │   │   │   │   │   ├── qss_wss_createvirtdir.htm
│   │   │   │   │   │   ├── qss_wss_homedirectory.htm
│   │   │   │   │   │   ├── qss_wss_mgmtconnrmtshr.htm
│   │   │   │   │   │   ├── qss_wss_redirectingrequests.htm
│   │   │   │   │   │   ├── qss_wss_redirectref.htm
│   │   │   │   │   │   ├── qss_wss_redirreq2dir.htm
│   │   │   │   │   │   ├── qss_wss_redirreq2prog.htm
│   │   │   │   │   │   ├── qss_wss_troubleshooting.htm
│   │   │   │   │   │   ├── qss_wss_virtdirectories.htm
│   │   │   │   │   │   ├── qss_wss_websitesetup.htm
│   │   │   │   │   │   ├── ref_mb_aambref.htm
│   │   │   │   │   │   ├── ref_mb_accessflags.htm
│   │   │   │   │   │   ├── ref_mb_accesssslflags.htm
│   │   │   │   │   │   ├── ref_mb_adminacl.htm
│   │   │   │   │   │   ├── ref_mb_adminaclbin.htm
│   │   │   │   │   │   ├── ref_mb_adminemail.htm
│   │   │   │   │   │   ├── ref_mb_adminname.htm
│   │   │   │   │   │   ├── ref_mb_adminserver.htm
│   │   │   │   │   │   ├── ref_mb_allowanonymous.htm
│   │   │   │   │   │   ├── ref_mb_allowclientposts.htm
│   │   │   │   │   │   ├── ref_mb_allowcontrolmsgs.htm
│   │   │   │   │   │   ├── ref_mb_allowfeedposts.htm
│   │   │   │   │   │   ├── ref_mb_allowkeepalive.htm
│   │   │   │   │   │   ├── ref_mb_allowpathinfoforscriptmappings.htm
│   │   │   │   │   │   ├── ref_mb_alwaysusesasl.htm
│   │   │   │   │   │   ├── ref_mb_alwaysusessl.htm
│   │   │   │   │   │   ├── ref_mb_anonymousonly.htm
│   │   │   │   │   │   ├── ref_mb_anonymouspasswordsync.htm
│   │   │   │   │   │   ├── ref_mb_anonymoususername.htm
│   │   │   │   │   │   ├── ref_mb_anonymoususerpass.htm
│   │   │   │   │   │   ├── ref_mb_appallowclientdebug.htm
│   │   │   │   │   │   ├── ref_mb_appallowdebugging.htm
│   │   │   │   │   │   ├── ref_mb_appautostart.htm
│   │   │   │   │   │   ├── ref_mb_appfriendlyname.htm
│   │   │   │   │   │   ├── ref_mb_appisolated.htm
│   │   │   │   │   │   ├── ref_mb_appooprecoverlimit.htm
│   │   │   │   │   │   ├── ref_mb_apppackageid.htm
│   │   │   │   │   │   ├── ref_mb_apppackagename.htm
│   │   │   │   │   │   ├── ref_mb_apppoolautostart.htm
│   │   │   │   │   │   ├── ref_mb_apppoolcommand.htm
│   │   │   │   │   │   ├── ref_mb_apppoolfriendlyname.htm
│   │   │   │   │   │   ├── ref_mb_apppoolid.htm
│   │   │   │   │   │   ├── ref_mb_apppoolidentitytype.htm
│   │   │   │   │   │   ├── ref_mb_apppoolqueuelength.htm
│   │   │   │   │   │   ├── ref_mb_apppoolstate.htm
│   │   │   │   │   │   ├── ref_mb_approot.htm
│   │   │   │   │   │   ├── ref_mb_appwamclsid.htm
│   │   │   │   │   │   ├── ref_mb_articletablefile.htm
│   │   │   │   │   │   ├── ref_mb_articletimelimit.htm
│   │   │   │   │   │   ├── ref_mb_aspallowoutofproccomponents.htm
│   │   │   │   │   │   ├── ref_mb_aspallowsessionstate.htm
│   │   │   │   │   │   ├── ref_mb_aspbufferingon.htm
│   │   │   │   │   │   ├── ref_mb_aspcodepage.htm
│   │   │   │   │   │   ├── ref_mb_aspdisktemplatecachedirectory.htm
│   │   │   │   │   │   ├── ref_mb_aspenableapplicationrestart.htm
│   │   │   │   │   │   ├── ref_mb_aspenableasphtmlfallback.htm
│   │   │   │   │   │   ├── ref_mb_aspenablechunkedencoding.htm
│   │   │   │   │   │   ├── ref_mb_aspenableparentpaths.htm
│   │   │   │   │   │   ├── ref_mb_aspenabletypelibcache.htm
│   │   │   │   │   │   ├── ref_mb_asperrorstontlog.htm
│   │   │   │   │   │   ├── ref_mb_aspexceptioncatchenable.htm
│   │   │   │   │   │   ├── ref_mb_asplcid.htm
│   │   │   │   │   │   ├── ref_mb_asplogerrorrequests.htm
│   │   │   │   │   │   ├── ref_mb_aspmaxdisktemplatecachefiles.htm
│   │   │   │   │   │   ├── ref_mb_aspprocessorthreadmax.htm
│   │   │   │   │   │   ├── ref_mb_aspqueueconnectiontesttime.htm
│   │   │   │   │   │   ├── ref_mb_aspqueuetimeout.htm
│   │   │   │   │   │   ├── ref_mb_asprequestqueuemax.htm
│   │   │   │   │   │   ├── ref_mb_aspscriptenginecachemax.htm
│   │   │   │   │   │   ├── ref_mb_aspscripterrormessage.htm
│   │   │   │   │   │   ├── ref_mb_aspscripterrorsenttobrowser.htm
│   │   │   │   │   │   ├── ref_mb_aspscriptfilecachesize.htm
│   │   │   │   │   │   ├── ref_mb_aspscriptlanguage.htm
│   │   │   │   │   │   ├── ref_mb_aspscripttimeout.htm
│   │   │   │   │   │   ├── ref_mb_aspsessionmax.htm
│   │   │   │   │   │   ├── ref_mb_aspsessiontimeout.htm
│   │   │   │   │   │   ├── ref_mb_aspthreadgateenabled.htm
│   │   │   │   │   │   ├── ref_mb_aspthreadgateloadhigh.htm
│   │   │   │   │   │   ├── ref_mb_aspthreadgateloadlow.htm
│   │   │   │   │   │   ├── ref_mb_aspthreadgatesleepdelay.htm
│   │   │   │   │   │   ├── ref_mb_aspthreadgatesleepmax.htm
│   │   │   │   │   │   ├── ref_mb_aspthreadgatetimeslice.htm
│   │   │   │   │   │   ├── ref_mb_asptrackthreadingmodel.htm
│   │   │   │   │   │   ├── ref_mb_authflags.htm
│   │   │   │   │   │   ├── ref_mb_authpersistence.htm
│   │   │   │   │   │   ├── ref_mb_authturnlist.htm
│   │   │   │   │   │   ├── ref_mb_backwardcompatenabled.htm
│   │   │   │   │   │   ├── ref_mb_badmaildirectory.htm
│   │   │   │   │   │   ├── ref_mb_binschematimestamp.htm
│   │   │   │   │   │   ├── ref_mb_cachecontrolcustom.htm
│   │   │   │   │   │   ├── ref_mb_cachecontrolmaxage.htm
│   │   │   │   │   │   ├── ref_mb_cachecontrolnocache.htm
│   │   │   │   │   │   ├── ref_mb_cacheisapi.htm
│   │   │   │   │   │   ├── ref_mb_callimithttperror.htm
│   │   │   │   │   │   ├── ref_mb_calreservetimeout.htm
│   │   │   │   │   │   ├── ref_mb_calsslreservetimeout.htm
│   │   │   │   │   │   ├── ref_mb_calvcperconnect.htm
│   │   │   │   │   │   ├── ref_mb_certcheckmode.htm
│   │   │   │   │   │   ├── ref_mb_cgitimeout.htm
│   │   │   │   │   │   ├── ref_mb_changenumber.htm
│   │   │   │   │   │   ├── ref_mb_clientposthardlimit.htm
│   │   │   │   │   │   ├── ref_mb_clientpostsoftlimit.htm
│   │   │   │   │   │   ├── ref_mb_clusterenabled.htm
│   │   │   │   │   │   ├── ref_mb_collectioncomment.htm
│   │   │   │   │   │   ├── ref_mb_connectiontimeout.htm
│   │   │   │   │   │   ├── ref_mb_contentindexed.htm
│   │   │   │   │   │   ├── ref_mb_cpuaction.htm
│   │   │   │   │   │   ├── ref_mb_cpuappenabled.htm
│   │   │   │   │   │   ├── ref_mb_cpucgienabled.htm
│   │   │   │   │   │   ├── ref_mb_cpucgilimit.htm
│   │   │   │   │   │   ├── ref_mb_cpulimit.htm
│   │   │   │   │   │   ├── ref_mb_cpulimitlogevent.htm
│   │   │   │   │   │   ├── ref_mb_cpulimitpause.htm
│   │   │   │   │   │   ├── ref_mb_cpulimitpriority.htm
│   │   │   │   │   │   ├── ref_mb_cpulimitprocstop.htm
│   │   │   │   │   │   ├── ref_mb_cpulimitsenabled.htm
│   │   │   │   │   │   ├── ref_mb_cpulogginginterval.htm
│   │   │   │   │   │   ├── ref_mb_cpuloggingmask.htm
│   │   │   │   │   │   ├── ref_mb_cpuloggingoptions.htm
│   │   │   │   │   │   ├── ref_mb_cpuresetinterval.htm
│   │   │   │   │   │   ├── ref_mb_createcgiwithnewconsole.htm
│   │   │   │   │   │   ├── ref_mb_createprocessasuser.htm
│   │   │   │   │   │   ├── ref_mb_csideetrndomains.htm
│   │   │   │   │   │   ├── ref_mb_customerrordescriptions.htm
│   │   │   │   │   │   ├── ref_mb_defaultdoc.htm
│   │   │   │   │   │   ├── ref_mb_defaultdocfooter.htm
│   │   │   │   │   │   ├── ref_mb_defaultdomain.htm
│   │   │   │   │   │   ├── ref_mb_defaultlogondomain.htm
│   │   │   │   │   │   ├── ref_mb_defaultmoderatordomain.htm
│   │   │   │   │   │   ├── ref_mb_dirbrowseflags.htm
│   │   │   │   │   │   ├── ref_mb_directorylevelstoscan.htm
│   │   │   │   │   │   ├── ref_mb_disablenewnews.htm
│   │   │   │   │   │   ├── ref_mb_disablepublishing.htm
│   │   │   │   │   │   ├── ref_mb_disablesocketpooling.htm
│   │   │   │   │   │   ├── ref_mb_disallowoverlappingrotation.htm
│   │   │   │   │   │   ├── ref_mb_disallowrotationonconfigchange.htm
│   │   │   │   │   │   ├── ref_mb_dodynamiccompression.htm
│   │   │   │   │   │   ├── ref_mb_domainrouting.htm
│   │   │   │   │   │   ├── ref_mb_domasquerade.htm
│   │   │   │   │   │   ├── ref_mb_dontlog.htm
│   │   │   │   │   │   ├── ref_mb_dostaticcompression.htm
│   │   │   │   │   │   ├── ref_mb_downleveladmininstance.htm
│   │   │   │   │   │   ├── ref_mb_dropdirectory.htm
│   │   │   │   │   │   ├── ref_mb_enabledocfooter.htm
│   │   │   │   │   │   ├── ref_mb_enableeditwhilerunning.htm
│   │   │   │   │   │   ├── ref_mb_enablehistory.htm
│   │   │   │   │   │   ├── ref_mb_enablereversedns.htm
│   │   │   │   │   │   ├── ref_mb_enablereversednslookup.htm
│   │   │   │   │   │   ├── ref_mb_etrndays.htm
│   │   │   │   │   │   ├── ref_mb_exitmessage.htm
│   │   │   │   │   │   ├── ref_mb_exmdbguid.htm
│   │   │   │   │   │   ├── ref_mb_expirenewsgroups.htm
│   │   │   │   │   │   ├── ref_mb_expirepolicyname.htm
│   │   │   │   │   │   ├── ref_mb_expirespace.htm
│   │   │   │   │   │   ├── ref_mb_expiretime.htm
│   │   │   │   │   │   ├── ref_mb_feedacountname.htm
│   │   │   │   │   │   ├── ref_mb_feedadminerror.htm
│   │   │   │   │   │   ├── ref_mb_feedallowcontrolmsgs.htm
│   │   │   │   │   │   ├── ref_mb_feedauthenticationtype.htm
│   │   │   │   │   │   ├── ref_mb_feedconcurrentsessions.htm
│   │   │   │   │   │   ├── ref_mb_feedcreateautomatically.htm
│   │   │   │   │   │   ├── ref_mb_feeddisabled.htm
│   │   │   │   │   │   ├── ref_mb_feeddistribution.htm
│   │   │   │   │   │   ├── ref_mb_feederrparmmask.htm
│   │   │   │   │   │   ├── ref_mb_feedfeedpaisid.htm
│   │   │   │   │   │   ├── ref_mb_feedhandshake.htm
│   │   │   │   │   │   ├── ref_mb_feedinterval.htm
│   │   │   │   │   │   ├── ref_mb_feedmaxconnectionattempts.htm
│   │   │   │   │   │   ├── ref_mb_feednewsgroups.htm
│   │   │   │   │   │   ├── ref_mb_feednextpullhigh.htm
│   │   │   │   │   │   ├── ref_mb_feednextpulllow.htm
│   │   │   │   │   │   ├── ref_mb_feedoutgoingport.htm
│   │   │   │   │   │   ├── ref_mb_feedpassword.htm
│   │   │   │   │   │   ├── ref_mb_feedpeergapsize.htm
│   │   │   │   │   │   ├── ref_mb_feedpeertempdirectory.htm
│   │   │   │   │   │   ├── ref_mb_feedposthardlimit.htm
│   │   │   │   │   │   ├── ref_mb_feedpostsoftlimit.htm
│   │   │   │   │   │   ├── ref_mb_feedreportperiod.htm
│   │   │   │   │   │   ├── ref_mb_feedsecuritytype.htm
│   │   │   │   │   │   ├── ref_mb_feedservername.htm
│   │   │   │   │   │   ├── ref_mb_feedstarttimehigh.htm
│   │   │   │   │   │   ├── ref_mb_feedstarttimelow.htm
│   │   │   │   │   │   ├── ref_mb_feedtempdirectory.htm
│   │   │   │   │   │   ├── ref_mb_feedtype.htm
│   │   │   │   │   │   ├── ref_mb_feeduucpname.htm
│   │   │   │   │   │   ├── ref_mb_filterdescription.htm
│   │   │   │   │   │   ├── ref_mb_filterenabled.htm
│   │   │   │   │   │   ├── ref_mb_filterflags.htm
│   │   │   │   │   │   ├── ref_mb_filterloadorder.htm
│   │   │   │   │   │   ├── ref_mb_filterpath.htm
│   │   │   │   │   │   ├── ref_mb_filterstate.htm
│   │   │   │   │   │   ├── ref_mb_frontpageweb.htm
│   │   │   │   │   │   ├── ref_mb_fspropertypath.htm
│   │   │   │   │   │   ├── ref_mb_ftpdirbrowseshowlongdate.htm
│   │   │   │   │   │   ├── ref_mb_fullyqualifieddomainname.htm
│   │   │   │   │   │   ├── ref_mb_greetingmessage.htm
│   │   │   │   │   │   ├── ref_mb_grouphelpfile.htm
│   │   │   │   │   │   ├── ref_mb_grouplistfile.htm
│   │   │   │   │   │   ├── ref_mb_groupvarlistfile.htm
│   │   │   │   │   │   ├── ref_mb_hccachecontrolheader.htm
│   │   │   │   │   │   ├── ref_mb_hccompressionbuffersize.htm
│   │   │   │   │   │   ├── ref_mb_hccompressiondirectory.htm
│   │   │   │   │   │   ├── ref_mb_hccompressiondll.htm
│   │   │   │   │   │   ├── ref_mb_hccreateflags.htm
│   │   │   │   │   │   ├── ref_mb_hcdodiskspacelimiting.htm
│   │   │   │   │   │   ├── ref_mb_hcdodynamiccompression.htm
│   │   │   │   │   │   ├── ref_mb_hcdoondemandcompression.htm
│   │   │   │   │   │   ├── ref_mb_hcdostaticcompression.htm
│   │   │   │   │   │   ├── ref_mb_hcdynamiccompressionlevel.htm
│   │   │   │   │   │   ├── ref_mb_hcexpiresheader.htm
│   │   │   │   │   │   ├── ref_mb_hcfileextensions.htm
│   │   │   │   │   │   ├── ref_mb_hcfilesdeletedperdiskfree.htm
│   │   │   │   │   │   ├── ref_mb_hciobuffersize.htm
│   │   │   │   │   │   ├── ref_mb_hcmaxdiskspaceusage.htm
│   │   │   │   │   │   ├── ref_mb_hcmaxqueuelength.htm
│   │   │   │   │   │   ├── ref_mb_hcmimetype.htm
│   │   │   │   │   │   ├── ref_mb_hcminfilesizeforcomp.htm
│   │   │   │   │   │   ├── ref_mb_hcnocompressionforhttp10.htm
│   │   │   │   │   │   ├── ref_mb_hcnocompressionforproxies.htm
│   │   │   │   │   │   ├── ref_mb_hcnocompressionforrange.htm
│   │   │   │   │   │   ├── ref_mb_hcondemandcomplevel.htm
│   │   │   │   │   │   ├── ref_mb_hcpriority.htm
│   │   │   │   │   │   ├── ref_mb_hcscriptfileextensions.htm
│   │   │   │   │   │   ├── ref_mb_hcsendcacheheaders.htm
│   │   │   │   │   │   ├── ref_mb_headerwaittimeout.htm
│   │   │   │   │   │   ├── ref_mb_historyexpiration.htm
│   │   │   │   │   │   ├── ref_mb_historymajorversionnumber.htm
│   │   │   │   │   │   ├── ref_mb_historytablefile.htm
│   │   │   │   │   │   ├── ref_mb_honorclientmsgids.htm
│   │   │   │   │   │   ├── ref_mb_hopcount.htm
│   │   │   │   │   │   ├── ref_mb_httpcustomheaders.htm
│   │   │   │   │   │   ├── ref_mb_httperrors.htm
│   │   │   │   │   │   ├── ref_mb_httpexpires.htm
│   │   │   │   │   │   ├── ref_mb_httppics.htm
│   │   │   │   │   │   ├── ref_mb_httpredirect.htm
│   │   │   │   │   │   ├── ref_mb_idletimeout.htm
│   │   │   │   │   │   ├── ref_mb_ignoretranslate.htm
│   │   │   │   │   │   ├── ref_mb_imapcleartextprovider.htm
│   │   │   │   │   │   ├── ref_mb_imapdefaultdomain.htm
│   │   │   │   │   │   ├── ref_mb_imapdsaccount.htm
│   │   │   │   │   │   ├── ref_mb_imapdsbindtype.htm
│   │   │   │   │   │   ├── ref_mb_imapdsdatadirectory.htm
│   │   │   │   │   │   ├── ref_mb_imapdsdefaultmailroot.htm
│   │   │   │   │   │   ├── ref_mb_imapdshost.htm
│   │   │   │   │   │   ├── ref_mb_imapdsnamingcontext.htm
│   │   │   │   │   │   ├── ref_mb_imapdspassword.htm
│   │   │   │   │   │   ├── ref_mb_imapdsschematype.htm
│   │   │   │   │   │   ├── ref_mb_imapexpiredelay.htm
│   │   │   │   │   │   ├── ref_mb_imapexpiremail.htm
│   │   │   │   │   │   ├── ref_mb_imapexpirestart.htm
│   │   │   │   │   │   ├── ref_mb_imapmailexpirationtime.htm
│   │   │   │   │   │   ├── ref_mb_imaproutingdll.htm
│   │   │   │   │   │   ├── ref_mb_imaproutingsources.htm
│   │   │   │   │   │   ├── ref_mb_imaproutingtabletype.htm
│   │   │   │   │   │   ├── ref_mb_imapserviceversion.htm
│   │   │   │   │   │   ├── ref_mb_inprocessisapiapps.htm
│   │   │   │   │   │   ├── ref_mb_ipsecurity.htm
│   │   │   │   │   │   ├── ref_mb_keytype.htm
│   │   │   │   │   │   ├── ref_mb_limitremoteconnections.htm
│   │   │   │   │   │   ├── ref_mb_listfile.htm
│   │   │   │   │   │   ├── ref_mb_localretryattempts.htm
│   │   │   │   │   │   ├── ref_mb_localretryinterval.htm
│   │   │   │   │   │   ├── ref_mb_loganonymous.htm
│   │   │   │   │   │   ├── ref_mb_logcustompropertydatatype.htm
│   │   │   │   │   │   ├── ref_mb_logcustompropertyheader.htm
│   │   │   │   │   │   ├── ref_mb_logcustompropertyid.htm
│   │   │   │   │   │   ├── ref_mb_logcustompropertymask.htm
│   │   │   │   │   │   ├── ref_mb_logcustompropertyname.htm
│   │   │   │   │   │   ├── ref_mb_logcustompropertyservicesstring.htm
│   │   │   │   │   │   ├── ref_mb_logextfileflags.htm
│   │   │   │   │   │   ├── ref_mb_logfiledirectory.htm
│   │   │   │   │   │   ├── ref_mb_logfilelocaltimerollover.htm
│   │   │   │   │   │   ├── ref_mb_logfileperiod.htm
│   │   │   │   │   │   ├── ref_mb_logfiletruncatesize.htm
│   │   │   │   │   │   ├── ref_mb_loginutf8.htm
│   │   │   │   │   │   ├── ref_mb_logmoduleid.htm
│   │   │   │   │   │   ├── ref_mb_logmodulelist.htm
│   │   │   │   │   │   ├── ref_mb_logmoduleuiid.htm
│   │   │   │   │   │   ├── ref_mb_lognonanonymous.htm
│   │   │   │   │   │   ├── ref_mb_logodbcdatasource.htm
│   │   │   │   │   │   ├── ref_mb_logodbcpassword.htm
│   │   │   │   │   │   ├── ref_mb_logodbctablename.htm
│   │   │   │   │   │   ├── ref_mb_logodbcusername.htm
│   │   │   │   │   │   ├── ref_mb_logonmethod.htm
│   │   │   │   │   │   ├── ref_mb_logpluginclsid.htm
│   │   │   │   │   │   ├── ref_mb_logtype.htm
│   │   │   │   │   │   ├── ref_mb_masqueradedomain.htm
│   │   │   │   │   │   ├── ref_mb_maxbandwidth.htm
│   │   │   │   │   │   ├── ref_mb_maxbandwidthblocked.htm
│   │   │   │   │   │   ├── ref_mb_maxbatchedmessages.htm
│   │   │   │   │   │   ├── ref_mb_maxclientsmessage.htm
│   │   │   │   │   │   ├── ref_mb_maxconnections.htm
│   │   │   │   │   │   ├── ref_mb_maxendpointconnections.htm
│   │   │   │   │   │   ├── ref_mb_maxglobalbandwidth.htm
│   │   │   │   │   │   ├── ref_mb_maxglobalconnections.htm
│   │   │   │   │   │   ├── ref_mb_maxhistoryfiles.htm
│   │   │   │   │   │   ├── ref_mb_maxmessagesize.htm
│   │   │   │   │   │   ├── ref_mb_maxoutconnections.htm
│   │   │   │   │   │   ├── ref_mb_maxoutconnectionsperdomain.htm
│   │   │   │   │   │   ├── ref_mb_maxprocesses.htm
│   │   │   │   │   │   ├── ref_mb_maxrecipients.htm
│   │   │   │   │   │   ├── ref_mb_maxsearchresults.htm
│   │   │   │   │   │   ├── ref_mb_maxsessionsize.htm
│   │   │   │   │   │   ├── ref_mb_maxsmtplogonerrors.htm
│   │   │   │   │   │   ├── ref_mb_md_0.htm
│   │   │   │   │   │   ├── ref_mb_md_1001.htm
│   │   │   │   │   │   ├── ref_mb_md_36867.htm
│   │   │   │   │   │   ├── ref_mb_md_36887.htm
│   │   │   │   │   │   ├── ref_mb_md_36900.htm
│   │   │   │   │   │   ├── ref_mb_md_36901.htm
│   │   │   │   │   │   ├── ref_mb_md_36902.htm
│   │   │   │   │   │   ├── ref_mb_md_36903.htm
│   │   │   │   │   │   ├── ref_mb_md_36904.htm
│   │   │   │   │   │   ├── ref_mb_md_36915.htm
│   │   │   │   │   │   ├── ref_mb_md_36916.htm
│   │   │   │   │   │   ├── ref_mb_md_36917.htm
│   │   │   │   │   │   ├── ref_mb_md_36919.htm
│   │   │   │   │   │   ├── ref_mb_md_36930.htm
│   │   │   │   │   │   ├── ref_mb_md_36974.htm
│   │   │   │   │   │   ├── ref_mb_md_45071.htm
│   │   │   │   │   │   ├── ref_mb_md_45162.htm
│   │   │   │   │   │   ├── ref_mb_md_45182.htm
│   │   │   │   │   │   ├── ref_mb_md_app_last_outproc_pid.htm
│   │   │   │   │   │   ├── ref_mb_md_auth_change_url.htm
│   │   │   │   │   │   ├── ref_mb_md_auth_expired_unsecureurl.htm
│   │   │   │   │   │   ├── ref_mb_md_auth_expired_url.htm
│   │   │   │   │   │   ├── ref_mb_md_auth_notify_pwd_exp_url.htm
│   │   │   │   │   │   ├── ref_mb_md_auth_notify_pws_exp_unsecureurl.htm
│   │   │   │   │   │   ├── ref_mb_md_etag_changenumber.htm
│   │   │   │   │   │   ├── ref_mb_md_iisadmin_extensions.htm
│   │   │   │   │   │   ├── ref_mb_md_ism_access_check.htm
│   │   │   │   │   │   ├── ref_mb_md_metadata_id_registration.htm
│   │   │   │   │   │   ├── ref_mb_md_server_capabilities.htm
│   │   │   │   │   │   ├── ref_mb_md_server_platform.htm
│   │   │   │   │   │   ├── ref_mb_md_server_version_major.htm
│   │   │   │   │   │   ├── ref_mb_md_server_version_minor.htm
│   │   │   │   │   │   ├── ref_mb_mimemap.htm
│   │   │   │   │   │   ├── ref_mb_minfilekbsec.htm
│   │   │   │   │   │   ├── ref_mb_moderatorfile.htm
│   │   │   │   │   │   ├── ref_mb_msdosdiroutput.htm
│   │   │   │   │   │   ├── ref_mb_netlogonworkstation.htm
│   │   │   │   │   │   ├── ref_mb_newscrawlertime.htm
│   │   │   │   │   │   ├── ref_mb_newsdropdirectory.htm
│   │   │   │   │   │   ├── ref_mb_newsfailedpickupdirectory.htm
│   │   │   │   │   │   ├── ref_mb_newspickupdirectory.htm
│   │   │   │   │   │   ├── ref_mb_nntpcommandlogmask.htm
│   │   │   │   │   │   ├── ref_mb_nntporganization.htm
│   │   │   │   │   │   ├── ref_mb_nntpserviceversion.htm
│   │   │   │   │   │   ├── ref_mb_nntpuucpname.htm
│   │   │   │   │   │   ├── ref_mb_notdeletable.htm
│   │   │   │   │   │   ├── ref_mb_ntauthenticationproviders.htm
│   │   │   │   │   │   ├── ref_mb_orphanaction.htm
│   │   │   │   │   │   ├── ref_mb_orphanworkerprocess.htm
│   │   │   │   │   │   ├── ref_mb_passwordcachettl.htm
│   │   │   │   │   │   ├── ref_mb_passwordchangeflags.htm
│   │   │   │   │   │   ├── ref_mb_passwordexpireprenotifydays.htm
│   │   │   │   │   │   ├── ref_mb_path.htm
│   │   │   │   │   │   ├── ref_mb_periodicrestartconnections.htm
│   │   │   │   │   │   ├── ref_mb_periodicrestartmemory.htm
│   │   │   │   │   │   ├── ref_mb_periodicrestartrequests.htm
│   │   │   │   │   │   ├── ref_mb_periodicrestartschedule.htm
│   │   │   │   │   │   ├── ref_mb_periodicrestarttime.htm
│   │   │   │   │   │   ├── ref_mb_pickupdirectory.htm
│   │   │   │   │   │   ├── ref_mb_pingingenabled.htm
│   │   │   │   │   │   ├── ref_mb_pinginterval.htm
│   │   │   │   │   │   ├── ref_mb_pingresponsetime.htm
│   │   │   │   │   │   ├── ref_mb_poolidctimeout.htm
│   │   │   │   │   │   ├── ref_mb_pop3cleartextprovider.htm
│   │   │   │   │   │   ├── ref_mb_pop3defaultdomain.htm
│   │   │   │   │   │   ├── ref_mb_pop3dsaccount.htm
│   │   │   │   │   │   ├── ref_mb_pop3dsbindtype.htm
│   │   │   │   │   │   ├── ref_mb_pop3dsdatadirectory.htm
│   │   │   │   │   │   ├── ref_mb_pop3dsdefaultmailroot.htm
│   │   │   │   │   │   ├── ref_mb_pop3dshost.htm
│   │   │   │   │   │   ├── ref_mb_pop3dsnamingcontext.htm
│   │   │   │   │   │   ├── ref_mb_pop3dspassword.htm
│   │   │   │   │   │   ├── ref_mb_pop3dsschematype.htm
│   │   │   │   │   │   ├── ref_mb_pop3expiredelay.htm
│   │   │   │   │   │   ├── ref_mb_pop3expiremail.htm
│   │   │   │   │   │   ├── ref_mb_pop3expirestart.htm
│   │   │   │   │   │   ├── ref_mb_pop3mailexpirationtime.htm
│   │   │   │   │   │   ├── ref_mb_pop3routingdll.htm
│   │   │   │   │   │   ├── ref_mb_pop3routingsources.htm
│   │   │   │   │   │   ├── ref_mb_pop3routingtabletype.htm
│   │   │   │   │   │   ├── ref_mb_pop3serviceversion.htm
│   │   │   │   │   │   ├── ref_mb_prettynamesfile.htm
│   │   │   │   │   │   ├── ref_mb_processntcrifloggedon.htm
│   │   │   │   │   │   ├── ref_mb_putreadsize.htm
│   │   │   │   │   │   ├── ref_mb_queuedirectory.htm
│   │   │   │   │   │   ├── ref_mb_rapidfailprotection.htm
│   │   │   │   │   │   ├── ref_mb_realm.htm
│   │   │   │   │   │   ├── ref_mb_redirectheaders.htm
│   │   │   │   │   │   ├── ref_mb_relayforauth.htm
│   │   │   │   │   │   ├── ref_mb_relayiplist.htm
│   │   │   │   │   │   ├── ref_mb_remoteretryattempts.htm
│   │   │   │   │   │   ├── ref_mb_remoteretryinterval.htm
│   │   │   │   │   │   ├── ref_mb_remotesmtpport.htm
│   │   │   │   │   │   ├── ref_mb_remotesmtpsecureport.htm
│   │   │   │   │   │   ├── ref_mb_remotetimeout.htm
│   │   │   │   │   │   ├── ref_mb_routeaction.htm
│   │   │   │   │   │   ├── ref_mb_routeactionstring.htm
│   │   │   │   │   │   ├── ref_mb_routepassword.htm
│   │   │   │   │   │   ├── ref_mb_routeusername.htm
│   │   │   │   │   │   ├── ref_mb_routingdll.htm
│   │   │   │   │   │   ├── ref_mb_routingsources.htm
│   │   │   │   │   │   ├── ref_mb_runaslocalsystem.htm
│   │   │   │   │   │   ├── ref_mb_sasllogondomain.htm
│   │   │   │   │   │   ├── ref_mb_scriptmaps.htm
│   │   │   │   │   │   ├── ref_mb_securebindings.htm
│   │   │   │   │   │   ├── ref_mb_sendbadto.htm
│   │   │   │   │   │   ├── ref_mb_sendndrto.htm
│   │   │   │   │   │   ├── ref_mb_serverautostart.htm
│   │   │   │   │   │   ├── ref_mb_serverbindings.htm
│   │   │   │   │   │   ├── ref_mb_servercommand.htm
│   │   │   │   │   │   ├── ref_mb_servercomment.htm
│   │   │   │   │   │   ├── ref_mb_serverconfigflags.htm
│   │   │   │   │   │   ├── ref_mb_serverlistenbacklog.htm
│   │   │   │   │   │   ├── ref_mb_serverlistentimeout.htm
│   │   │   │   │   │   ├── ref_mb_serversize.htm
│   │   │   │   │   │   ├── ref_mb_serverssauthmapping.htm
│   │   │   │   │   │   ├── ref_mb_serverstate.htm
│   │   │   │   │   │   ├── ref_mb_sessionkey.htm
│   │   │   │   │   │   ├── ref_mb_shoulddeliver.htm
│   │   │   │   │   │   ├── ref_mb_shutdownlatency.htm
│   │   │   │   │   │   ├── ref_mb_shutdowntimelimit.htm
│   │   │   │   │   │   ├── ref_mb_smarthost.htm
│   │   │   │   │   │   ├── ref_mb_smarthosttype.htm
│   │   │   │   │   │   ├── ref_mb_smpaffinitized.htm
│   │   │   │   │   │   ├── ref_mb_smpprocessoraffinitymask.htm
│   │   │   │   │   │   ├── ref_mb_smtpadvqueuedll.htm
│   │   │   │   │   │   ├── ref_mb_smtpauthtimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpbdattermtimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpbdattimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpcleartextprovider.htm
│   │   │   │   │   │   ├── ref_mb_smtpcommandlogmask.htm
│   │   │   │   │   │   ├── ref_mb_smtpconnecttimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpdatatermtimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpdatatimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsaccount.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsbindtype.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsdatadirectory.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsdefaultmailroot.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsdomain.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsflags.htm
│   │   │   │   │   │   ├── ref_mb_smtpdshost.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsnamingcontext.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsnlanguageid.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsnoptions.htm
│   │   │   │   │   │   ├── ref_mb_smtpdspassword.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsport.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsschematype.htm
│   │   │   │   │   │   ├── ref_mb_smtpdsusecat.htm
│   │   │   │   │   │   ├── ref_mb_smtpehlotimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpetrntimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpflushmailfile.htm
│   │   │   │   │   │   ├── ref_mb_smtphelotimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpinboundcommandsupportoptions.htm
│   │   │   │   │   │   ├── ref_mb_smtplocaldelayexpireminutes.htm
│   │   │   │   │   │   ├── ref_mb_smtplocalndrexpireminutes.htm
│   │   │   │   │   │   ├── ref_mb_smtpmailfromtimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpoutboundcommandsupportoptions.htm
│   │   │   │   │   │   ├── ref_mb_smtpquittimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtprcpttotimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpremotedelayexpireminutes.htm
│   │   │   │   │   │   ├── ref_mb_smtpremotendrexpireminutes.htm
│   │   │   │   │   │   ├── ref_mb_smtpremoteprogressiveretry.htm
│   │   │   │   │   │   ├── ref_mb_smtpremoteretrythreshold.htm
│   │   │   │   │   │   ├── ref_mb_smtproutingtabletype.htm
│   │   │   │   │   │   ├── ref_mb_smtprsettimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpsasltimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpserver.htm
│   │   │   │   │   │   ├── ref_mb_smtpserviceversion.htm
│   │   │   │   │   │   ├── ref_mb_smtptlstimeout.htm
│   │   │   │   │   │   ├── ref_mb_smtpturntimeout.htm
│   │   │   │   │   │   ├── ref_mb_ssiexecdisable.htm
│   │   │   │   │   │   ├── ref_mb_sslcerthash.htm
│   │   │   │   │   │   ├── ref_mb_sslstorename.htm
│   │   │   │   │   │   ├── ref_mb_sslusedsmapper.htm
│   │   │   │   │   │   ├── ref_mb_startuptimelimit.htm
│   │   │   │   │   │   ├── ref_mb_uncauthenticationpassthrough.htm
│   │   │   │   │   │   ├── ref_mb_uncpassword.htm
│   │   │   │   │   │   ├── ref_mb_uncusername.htm
│   │   │   │   │   │   ├── ref_mb_uploadreadaheadsize.htm
│   │   │   │   │   │   ├── ref_mb_usedigestssp.htm
│   │   │   │   │   │   ├── ref_mb_usehostname.htm
│   │   │   │   │   │   ├── ref_mb_vrdoexpire.htm
│   │   │   │   │   │   ├── ref_mb_vrdriverprogid.htm
│   │   │   │   │   │   ├── ref_mb_vrownmoderator.htm
│   │   │   │   │   │   ├── ref_mb_vruseaccount.htm
│   │   │   │   │   │   ├── ref_mb_wamusername.htm
│   │   │   │   │   │   ├── ref_mb_wamuserpass.htm
│   │   │   │   │   │   ├── ref_mb_win32error.htm
│   │   │   │   │   │   ├── ref_mb_xmlschematimestamp.htm
│   │   │   │   │   │   ├── ref_mb_xovertablefile.htm
│   │   │   │   │   │   ├── ref_prog_adsref.htm
│   │   │   │   │   │   ├── ref_prog_adsrefcha.htm
│   │   │   │   │   │   ├── ref_prog_adsrefchaaproa.htm
│   │   │   │   │   │   ├── ref_prog_adsrefchaapror.htm
│   │   │   │   │   │   ├── ref_prog_adsrefcmeth.htm
│   │   │   │   │   │   ├── ref_prog_adsrefcmethc.htm
│   │   │   │   │   │   ├── ref_prog_adsrefcmethch.htm
│   │   │   │   │   │   ├── ref_prog_adsrefcmethd.htm
│   │   │   │   │   │   ├── ref_prog_adsrefcmethgo.htm
│   │   │   │   │   │   ├── ref_prog_adsrefcmethmh.htm
│   │   │   │   │   │   ├── ref_prog_adsrefcoprop.htm
│   │   │   │   │   │   ├── ref_prog_adsrefmeth.htm
│   │   │   │   │   │   ├── ref_prog_adsrefmethg.htm
│   │   │   │   │   │   ├── ref_prog_adsrefmethgdp.htm
│   │   │   │   │   │   ├── ref_prog_adsrefmethge.htm
│   │   │   │   │   │   ├── ref_prog_adsrefmethgi.htm
│   │   │   │   │   │   ├── ref_prog_adsrefmethgpao.htm
│   │   │   │   │   │   ├── ref_prog_adsrefmethp.htm
│   │   │   │   │   │   ├── ref_prog_adsrefmethpe.htm
│   │   │   │   │   │   ├── ref_prog_adsrefmethsi.htm
│   │   │   │   │   │   ├── ref_prog_adsrefoprp.htm
│   │   │   │   │   │   ├── ref_prog_iaoref.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcompsc.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcompschs.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcompu.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcompub.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcompud.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcompue.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcompur.htm
│   │   │   │   │   │   ├── ref_prog_iaorefconstant.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcrtmp.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcrtmpcm.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcrtmpdm.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcrtmpgm.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcrtmpsa.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcrtmpse.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcrtmpsn.htm
│   │   │   │   │   │   ├── ref_prog_iaorefcrtmpsp.htm
│   │   │   │   │   │   ├── ref_prog_iaorefftpinfo.htm
│   │   │   │   │   │   ├── ref_prog_iaorefftpsv.htm
│   │   │   │   │   │   ├── ref_prog_iaorefftpsvc.htm
│   │   │   │   │   │   ├── ref_prog_iaorefftpsvcntu.htm
│   │   │   │   │   │   ├── ref_prog_iaorefftpsvp.htm
│   │   │   │   │   │   ├── ref_prog_iaorefftpsvsta.htm
│   │   │   │   │   │   ├── ref_prog_iaorefftpsvstat.htm
│   │   │   │   │   │   ├── ref_prog_iaorefftpsvsto.htm
│   │   │   │   │   │   ├── ref_prog_iaorefftpvirdir.htm
│   │   │   │   │   │   ├── ref_prog_iaoreficlm.htm
│   │   │   │   │   │   ├── ref_prog_iaorefifilter.htm
│   │   │   │   │   │   ├── ref_prog_iaorefifilters.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiipsec.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiipsecd.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiipsecdd.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiipsecdg.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiipsecg.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiipsecgbd.htm
│   │   │   │   │   │   ├── ref_prog_iaorefilogm.htm
│   │   │   │   │   │   ├── ref_prog_iaorefilogms.htm
│   │   │   │   │   │   ├── ref_prog_iaorefimm.htm
│   │   │   │   │   │   ├── ref_prog_iaorefimt.htm
│   │   │   │   │   │   ├── ref_prog_iaorefimtmt.htm
│   │   │   │   │   │   ├── ref_prog_iaorefimtxt.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwd.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapc.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapc2.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapde.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapder.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapdi.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapdir.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapen.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapenr.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapgs.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapun.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdapunr.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwdaspapr.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwf.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwi.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiws.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwsc.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwsp.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwssta.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwsstat.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwssto.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwsvc.htm
│   │   │   │   │   │   ├── ref_prog_iaorefiwvd.htm
│   │   │   │   │   │   ├── ref_prog_iiswmiref.htm
│   │   │   │   │   │   ├── ref_prog_winwmiref.htm
│   │   │   │   │   │   ├── ref_progadminrefovr.htm
│   │   │   │   │   │   ├── ref_referencesovr.htm
│   │   │   │   │   │   ├── ref_reg_aboutreg.htm
│   │   │   │   │   │   ├── ref_reg_ftpservice.htm
│   │   │   │   │   │   ├── ref_reg_globalentries.htm
│   │   │   │   │   │   ├── ref_reg_registry.htm
│   │   │   │   │   │   ├── ref_reg_ssentries.htm
│   │   │   │   │   │   ├── ref_reg_wwwservice.htm
│   │   │   │   │   │   ├── ref_scrpt_glappevnts.htm
│   │   │   │   │   │   ├── ref_scrpt_glappevntsonend.htm
│   │   │   │   │   │   ├── ref_scrpt_glappevntsonstart.htm
│   │   │   │   │   │   ├── ref_scrpt_globalasaref.htm
│   │   │   │   │   │   ├── ref_scrpt_globjdeclarns.htm
│   │   │   │   │   │   ├── ref_scrpt_glsesevnt.htm
│   │   │   │   │   │   ├── ref_scrpt_glsesevntonend.htm
│   │   │   │   │   │   ├── ref_scrpt_glsesevntonstart.htm
│   │   │   │   │   │   ├── ref_scrpt_gltyplibdeclarns.htm
│   │   │   │   │   │   ├── ref_scrpt_jscriptref.htm
│   │   │   │   │   │   ├── ref_scrpt_reference.htm
│   │   │   │   │   │   ├── ref_scrpt_vbs.htm
│   │   │   │   │   │   ├── ref_scrpt_vbscodepage.htm
│   │   │   │   │   │   ├── ref_scrpt_vbscriptref.htm
│   │   │   │   │   │   ├── ref_scrpt_vbsenblsessstate.htm
│   │   │   │   │   │   ├── ref_scrpt_vbslanguage.htm
│   │   │   │   │   │   ├── ref_scrpt_vbslcid.htm
│   │   │   │   │   │   ├── ref_scrpt_vbstransaction.htm
│   │   │   │   │   │   ├── ref_ssi_config.htm
│   │   │   │   │   │   ├── ref_ssi_echo.htm
│   │   │   │   │   │   ├── ref_ssi_exec.htm
│   │   │   │   │   │   ├── ref_ssi_flastmod.htm
│   │   │   │   │   │   ├── ref_ssi_fsize.htm
│   │   │   │   │   │   ├── ref_ssi_include.htm
│   │   │   │   │   │   ├── ref_ssi_ssiref.htm
│   │   │   │   │   │   ├── ref_vbom_.htm
│   │   │   │   │   │   ├── ref_vbom_apo.htm
│   │   │   │   │   │   ├── ref_vbom_apoc.htm
│   │   │   │   │   │   ├── ref_vbom_apoccc.htm
│   │   │   │   │   │   ├── ref_vbom_apocsoc.htm
│   │   │   │   │   │   ├── ref_vbom_apom.htm
│   │   │   │   │   │   ├── ref_vbom_apomcr.htm
│   │   │   │   │   │   ├── ref_vbom_apomcra.htm
│   │   │   │   │   │   ├── ref_vbom_apoml.htm
│   │   │   │   │   │   ├── ref_vbom_apomu.htm
│   │   │   │   │   │   ├── ref_vbom_aseo.htm
│   │   │   │   │   │   ├── ref_vbom_aseoaspc.htm
│   │   │   │   │   │   ├── ref_vbom_aseoaspd.htm
│   │   │   │   │   │   ├── ref_vbom_aseoc.htm
│   │   │   │   │   │   ├── ref_vbom_aseocat.htm
│   │   │   │   │   │   ├── ref_vbom_aseodes.htm
│   │   │   │   │   │   ├── ref_vbom_aseof.htm
│   │   │   │   │   │   ├── ref_vbom_aseol.htm
│   │   │   │   │   │   ├── ref_vbom_aseon.htm
│   │   │   │   │   │   ├── ref_vbom_aseos.htm
│   │   │   │   │   │   ├── ref_vbom_aspbiltinobjref.htm
│   │   │   │   │   │   ├── ref_vbom_obco.htm
│   │   │   │   │   │   ├── ref_vbom_obcoe.htm
│   │   │   │   │   │   ├── ref_vbom_obcoeota.htm
│   │   │   │   │   │   ├── ref_vbom_obcoeotc.htm
│   │   │   │   │   │   ├── ref_vbom_obcom.htm
│   │   │   │   │   │   ├── ref_vbom_obcomsa.htm
│   │   │   │   │   │   ├── ref_vbom_obcomsc.htm
│   │   │   │   │   │   ├── ref_vbom_reqo.htm
│   │   │   │   │   │   ├── ref_vbom_reqoc.htm
│   │   │   │   │   │   ├── ref_vbom_reqoccc.htm
│   │   │   │   │   │   ├── ref_vbom_reqoccookie.htm
│   │   │   │   │   │   ├── ref_vbom_reqocf.htm
│   │   │   │   │   │   ├── ref_vbom_reqocqs.htm
│   │   │   │   │   │   ├── ref_vbom_reqocrp.htm
│   │   │   │   │   │   ├── ref_vbom_reqocsv.htm
│   │   │   │   │   │   ├── ref_vbom_reqoctb.htm
│   │   │   │   │   │   ├── ref_vbom_reqom.htm
│   │   │   │   │   │   ├── ref_vbom_reqombr.htm
│   │   │   │   │   │   ├── ref_vbom_reso.htm
│   │   │   │   │   │   ├── ref_vbom_resoc.htm
│   │   │   │   │   │   ├── ref_vbom_resoccook.htm
│   │   │   │   │   │   ├── ref_vbom_resom.htm
│   │   │   │   │   │   ├── ref_vbom_resomah.htm
│   │   │   │   │   │   ├── ref_vbom_resomatl.htm
│   │   │   │   │   │   ├── ref_vbom_resombw.htm
│   │   │   │   │   │   ├── ref_vbom_resomclear.htm
│   │   │   │   │   │   ├── ref_vbom_resomend.htm
│   │   │   │   │   │   ├── ref_vbom_resomflush.htm
│   │   │   │   │   │   ├── ref_vbom_resomre.htm
│   │   │   │   │   │   ├── ref_vbom_resomwrite.htm
│   │   │   │   │   │   ├── ref_vbom_resop.htm
│   │   │   │   │   │   ├── ref_vbom_resopb.htm
│   │   │   │   │   │   ├── ref_vbom_resopcc.htm
│   │   │   │   │   │   ├── ref_vbom_resopch.htm
│   │   │   │   │   │   ├── ref_vbom_resopcp.htm
│   │   │   │   │   │   ├── ref_vbom_resopct.htm
│   │   │   │   │   │   ├── ref_vbom_resope.htm
│   │   │   │   │   │   ├── ref_vbom_resopea.htm
│   │   │   │   │   │   ├── ref_vbom_resopicc.htm
│   │   │   │   │   │   ├── ref_vbom_resoplc.htm
│   │   │   │   │   │   ├── ref_vbom_resoppics.htm
│   │   │   │   │   │   ├── ref_vbom_resopstatus.htm
│   │   │   │   │   │   ├── ref_vbom_sero.htm
│   │   │   │   │   │   ├── ref_vbom_serom.htm
│   │   │   │   │   │   ├── ref_vbom_seromco.htm
│   │   │   │   │   │   ├── ref_vbom_seromexe.htm
│   │   │   │   │   │   ├── ref_vbom_seromgle.htm
│   │   │   │   │   │   ├── ref_vbom_seromhtenc.htm
│   │   │   │   │   │   ├── ref_vbom_serommp.htm
│   │   │   │   │   │   ├── ref_vbom_seromtr.htm
│   │   │   │   │   │   ├── ref_vbom_seromuenc.htm
│   │   │   │   │   │   ├── ref_vbom_serop.htm
│   │   │   │   │   │   ├── ref_vbom_seropsct.htm
│   │   │   │   │   │   ├── ref_vbom_seso.htm
│   │   │   │   │   │   ├── ref_vbom_sesoc.htm
│   │   │   │   │   │   ├── ref_vbom_sesoccon.htm
│   │   │   │   │   │   ├── ref_vbom_sesocsoc.htm
│   │   │   │   │   │   ├── ref_vbom_sesom.htm
│   │   │   │   │   │   ├── ref_vbom_sesomaband.htm
│   │   │   │   │   │   ├── ref_vbom_sesomcr.htm
│   │   │   │   │   │   ├── ref_vbom_sesomsra.htm
│   │   │   │   │   │   ├── ref_vbom_sesop.htm
│   │   │   │   │   │   ├── ref_vbom_sesopcp.htm
│   │   │   │   │   │   ├── ref_vbom_sesoplcid.htm
│   │   │   │   │   │   ├── ref_vbom_sesopsid.htm
│   │   │   │   │   │   ├── ref_vbom_sesoptime.htm
│   │   │   │   │   │   ├── ref_we_aboutwinevents.htm
│   │   │   │   │   │   ├── ref_we_aspevents.htm
│   │   │   │   │   │   ├── ref_we_counters.htm
│   │   │   │   │   │   ├── ref_we_ftpservice.htm
│   │   │   │   │   │   ├── ref_we_logging.htm
│   │   │   │   │   │   ├── ref_we_redirect.htm
│   │   │   │   │   │   ├── ref_we_timeouts.htm
│   │   │   │   │   │   ├── ref_we_webservice.htm
│   │   │   │   │   │   ├── ref_we_windowsevents.htm
│   │   │   │   │   │   ├── rem_remoteadmin.htm
│   │   │   │   │   │   ├── sa_downleveladmin.htm
│   │   │   │   │   │   ├── sa_quickprocref.htm
│   │   │   │   │   │   ├── sa_serveradmin.htm
│   │   │   │   │   │   ├── sa_smtpsiteadmin.htm
│   │   │   │   │   │   ├── sa_ui_aboutmigrating.htm
│   │   │   │   │   │   ├── sa_ui_advmulwebsitcfg.htm
│   │   │   │   │   │   ├── sa_ui_appmappingsps.htm
│   │   │   │   │   │   ├── sa_ui_asp.htm
│   │   │   │   │   │   ├── sa_ui_aspdebugps.htm
│   │   │   │   │   │   ├── sa_ui_authmethods.htm
│   │   │   │   │   │   ├── sa_ui_backupcfg.htm
│   │   │   │   │   │   ├── sa_ui_customerrorsps.htm
│   │   │   │   │   │   ├── sa_ui_directoryps.htm
│   │   │   │   │   │   ├── sa_ui_dirsecurityps.htm
│   │   │   │   │   │   ├── sa_ui_documentsps.htm
│   │   │   │   │   │   ├── sa_ui_extendedlogprops.htm
│   │   │   │   │   │   ├── sa_ui_ftpdirsecurityps.htm
│   │   │   │   │   │   ├── sa_ui_ftphomedirps.htm
│   │   │   │   │   │   ├── sa_ui_ftpmessagesps.htm
│   │   │   │   │   │   ├── sa_ui_ftpsecuracctsps.htm
│   │   │   │   │   │   ├── sa_ui_ftpserviceprops.htm
│   │   │   │   │   │   ├── sa_ui_ftpsite.htm
│   │   │   │   │   │   ├── sa_ui_ftpsiteps.htm
│   │   │   │   │   │   ├── sa_ui_homedirps.htm
│   │   │   │   │   │   ├── sa_ui_httpheadersps.htm
│   │   │   │   │   │   ├── sa_ui_iis.htm
│   │   │   │   │   │   ├── sa_ui_iisps.htm
│   │   │   │   │   │   ├── sa_ui_iisps2.htm
│   │   │   │   │   │   ├── sa_ui_iisserverextps.htm
│   │   │   │   │   │   ├── sa_ui_ipaddressaccess.htm
│   │   │   │   │   │   ├── sa_ui_isapifiltersps.htm
│   │   │   │   │   │   ├── sa_ui_logginggenprops.htm
│   │   │   │   │   │   ├── sa_ui_mimemap.htm
│   │   │   │   │   │   ├── sa_ui_odbcloggingprops.htm
│   │   │   │   │   │   ├── sa_ui_operatorsps.htm
│   │   │   │   │   │   ├── sa_ui_performanceps.htm
│   │   │   │   │   │   ├── sa_ui_processoptionsps.htm
│   │   │   │   │   │   ├── sa_ui_ratingsps.htm
│   │   │   │   │   │   ├── sa_ui_referenceovr.htm
│   │   │   │   │   │   ├── sa_ui_securecomm.htm
│   │   │   │   │   │   ├── sa_ui_serverextps.htm
│   │   │   │   │   │   ├── sa_ui_serviceps.htm
│   │   │   │   │   │   ├── sa_ui_timeoutsettings.htm
│   │   │   │   │   │   ├── sa_ui_virtualdirps.htm
│   │   │   │   │   │   ├── sa_ui_website.htm
│   │   │   │   │   │   ├── sa_ui_websiteps.htm
│   │   │   │   │   │   ├── samp_asp_introduction.htm
│   │   │   │   │   │   ├── samp_asp_prog.htm
│   │   │   │   │   │   ├── samp_asp_proglogenum.htm
│   │   │   │   │   │   ├── samp_asp_progmbbckuputl.htm
│   │   │   │   │   │   ├── samp_asp_progmbrestrutl.htm
│   │   │   │   │   │   ├── samp_asp_progwebcreator.htm
│   │   │   │   │   │   ├── samp_asp_scrpt.htm
│   │   │   │   │   │   ├── samp_asp_scrptsbld.htm
│   │   │   │   │   │   ├── samp_asp_scrptsbldappvar.htm
│   │   │   │   │   │   ├── samp_asp_scrptsbldsesvar.htm
│   │   │   │   │   │   ├── samp_asp_scrptsdbc.htm
│   │   │   │   │   │   ├── samp_asp_scrptsdbcadddel.htm
│   │   │   │   │   │   ├── samp_asp_scrptsdbcexeprc.htm
│   │   │   │   │   │   ├── samp_asp_scrptsdbcresults.htm
│   │   │   │   │   │   ├── samp_asp_scrptsdbcscrqry.htm
│   │   │   │   │   │   ├── samp_asp_scrptsdbcsmpqry.htm
│   │   │   │   │   │   ├── samp_asp_scrptsdbcupdrec.htm
│   │   │   │   │   │   ├── samp_asp_scrptsmpl.htm
│   │   │   │   │   │   ├── samp_asp_scrptsmplarray.htm
│   │   │   │   │   │   ├── samp_asp_scrptsmplcndopr.htm
│   │   │   │   │   │   ├── samp_asp_scrptsmplfprocs.htm
│   │   │   │   │   │   ├── samp_asp_scrptsmplloop.htm
│   │   │   │   │   │   ├── samp_asp_scrptsmplssi.htm
│   │   │   │   │   │   ├── samp_asp_scrptsmplvars.htm
│   │   │   │   │   │   ├── samp_asp_scrptstxn.htm
│   │   │   │   │   │   ├── samp_asp_scrptstxnbasic.htm
│   │   │   │   │   │   ├── samp_asp_scrptsuic.htm
│   │   │   │   │   │   ├── samp_asp_scrptsuicaddrot.htm
│   │   │   │   │   │   ├── samp_asp_scrptsuicbrsr.htm
│   │   │   │   │   │   ├── samp_asp_scrptsweb.htm
│   │   │   │   │   │   ├── samp_asp_scrptswebcookie.htm
│   │   │   │   │   │   ├── samp_asp_scrptswebcsscrp.htm
│   │   │   │   │   │   ├── samp_asp_scrptswebexpinf.htm
│   │   │   │   │   │   ├── samp_asp_scrptswebfrmpst.htm
│   │   │   │   │   │   ├── samp_asp_scrptswebhttp.htm
│   │   │   │   │   │   ├── samp_asp_scrptswebpopfld.htm
│   │   │   │   │   │   ├── sec_aboutsecurity.htm
│   │   │   │   │   │   ├── sec_acc_aboutacc.htm
│   │   │   │   │   │   ├── sec_acc_aboutanonaccess.htm
│   │   │   │   │   │   ├── sec_acc_aboutipaddressaccessres.htm
│   │   │   │   │   │   ├── sec_acc_aboutwebdav.htm
│   │   │   │   │   │   ├── sec_acc_aboutwebsiteperms.htm
│   │   │   │   │   │   ├── sec_acc_accesscontrol.htm
│   │   │   │   │   │   ├── sec_acc_anonaccess.htm
│   │   │   │   │   │   ├── sec_acc_dbacc.htm
│   │   │   │   │   │   ├── sec_acc_grantdeny.htm
│   │   │   │   │   │   ├── sec_acc_ipaddressaccessres.htm
│   │   │   │   │   │   ├── sec_acc_ntfspermovr.htm
│   │   │   │   │   │   ├── sec_acc_ntfssecfiles.htm
│   │   │   │   │   │   ├── sec_acc_ntfssetperm.htm
│   │   │   │   │   │   ├── sec_acc_securingvirtualdirs.htm
│   │   │   │   │   │   ├── sec_acc_secyoursitewanonaccess.htm
│   │   │   │   │   │   ├── sec_acc_secyoursitewipaddress.htm
│   │   │   │   │   │   ├── sec_acc_secyoursitewipaddressaccessres.htm
│   │   │   │   │   │   ├── sec_acc_secyoursitewwebsiteperms.htm
│   │   │   │   │   │   ├── sec_acc_secyourwebdavsite.htm
│   │   │   │   │   │   ├── sec_acc_settwebperm.htm
│   │   │   │   │   │   ├── sec_acc_webdav.htm
│   │   │   │   │   │   ├── sec_acc_webserverpermissions.htm
│   │   │   │   │   │   ├── sec_audit_aboutauditing.htm
│   │   │   │   │   │   ├── sec_audit_auditing.htm
│   │   │   │   │   │   ├── sec_audit_configmonitor.htm
│   │   │   │   │   │   ├── sec_audit_detecting.htm
│   │   │   │   │   │   ├── sec_auth_aboutauth.htm
│   │   │   │   │   │   ├── sec_auth_aboutmapping.htm
│   │   │   │   │   │   ├── sec_auth_abtpassport.htm
│   │   │   │   │   │   ├── sec_auth_adpassport.htm
│   │   │   │   │   │   ├── sec_auth_advdigestauth.htm
│   │   │   │   │   │   ├── sec_auth_anonauth.htm
│   │   │   │   │   │   ├── sec_auth_basicauth.htm
│   │   │   │   │   │   ├── sec_auth_basicdigestauth.htm
│   │   │   │   │   │   ├── sec_auth_certabout.htm
│   │   │   │   │   │   ├── sec_auth_certauth.htm
│   │   │   │   │   │   ├── sec_auth_certauthcfg.htm
│   │   │   │   │   │   ├── sec_auth_certenablecli.htm
│   │   │   │   │   │   ├── sec_auth_certificate.htm
│   │   │   │   │   │   ├── sec_auth_certobtaincli.htm
│   │   │   │   │   │   ├── sec_auth_certobtainsrv.htm
│   │   │   │   │   │   ├── sec_auth_certprogman.htm
│   │   │   │   │   │   ├── sec_auth_certsetssl.htm
│   │   │   │   │   │   ├── sec_auth_certtaskwiz.htm
│   │   │   │   │   │   ├── sec_auth_certtrustlists.htm
│   │   │   │   │   │   ├── sec_auth_concertauth.htm
│   │   │   │   │   │   ├── sec_auth_configpassport.htm
│   │   │   │   │   │   ├── sec_auth_digestauth.htm
│   │   │   │   │   │   ├── sec_auth_exportingcert.htm
│   │   │   │   │   │   ├── sec_auth_fortezza.htm
│   │   │   │   │   │   ├── sec_auth_ftpanonauth.htm
│   │   │   │   │   │   ├── sec_auth_ftpbasicauth.htm
│   │   │   │   │   │   ├── sec_auth_ftpsiteauth.htm
│   │   │   │   │   │   ├── sec_auth_intwinauth.htm
│   │   │   │   │   │   ├── sec_auth_mapclient.htm
│   │   │   │   │   │   ├── sec_auth_mappingcerts.htm
│   │   │   │   │   │   ├── sec_auth_mappingstrategies.htm
│   │   │   │   │   │   ├── sec_auth_md5hash.htm
│   │   │   │   │   │   ├── sec_auth_passport.htm
│   │   │   │   │   │   ├── sec_auth_progpassport.htm
│   │   │   │   │   │   ├── sec_auth_setdeflogon.htm
│   │   │   │   │   │   ├── sec_auth_tutorials.htm
│   │   │   │   │   │   ├── sec_auth_usepassport.htm
│   │   │   │   │   │   ├── sec_auth_verwebcer.htm
│   │   │   │   │   │   ├── sec_auth_viewxprtsite.htm
│   │   │   │   │   │   ├── sec_auth_websiteauth.htm
│   │   │   │   │   │   ├── sec_checklist.htm
│   │   │   │   │   │   ├── sec_encryp_aboutencryp.htm
│   │   │   │   │   │   ├── sec_encryp_enableencryp.htm
│   │   │   │   │   │   ├── sec_encryp_encryption.htm
│   │   │   │   │   │   ├── sec_encryp_setstrength.htm
│   │   │   │   │   │   ├── sec_security.htm
│   │   │   │   │   │   ├── sec_ssl_aboutssl.htm
│   │   │   │   │   │   ├── sec_ssl_cfgssl.htm
│   │   │   │   │   │   ├── sec_ssl_createsite.htm
│   │   │   │   │   │   ├── sec_ssl_sslovr.htm
│   │   │   │   │   │   ├── secauthad01.gif
│   │   │   │   │   │   ├── seccont.gif
│   │   │   │   │   │   ├── stdappmode.gif
│   │   │   │   │   │   ├── synch.gif
│   │   │   │   │   │   ├── transcook.gif
│   │   │   │   │   │   ├── underconstruction.htm
│   │   │   │   │   │   ├── up.gif
│   │   │   │   │   │   ├── wdna.gif
│   │   │   │   │   │   ├── wsa_abtwebops.htm
│   │   │   │   │   │   ├── wsa_assignwso.htm
│   │   │   │   │   │   ├── wsa_awsm.htm
│   │   │   │   │   │   ├── wsa_changeinherited.htm
│   │   │   │   │   │   ├── wsa_ftp_aboutsiteadmin.htm
│   │   │   │   │   │   ├── wsa_ftp_aboutsiteops.htm
│   │   │   │   │   │   ├── wsa_ftp_addsites.htm
│   │   │   │   │   │   ├── wsa_ftp_assignsiteops.htm
│   │   │   │   │   │   ├── wsa_ftp_enableftpsvc.htm
│   │   │   │   │   │   ├── wsa_ftp_ftprestart.htm
│   │   │   │   │   │   ├── wsa_ftp_hostmultftpsite.htm
│   │   │   │   │   │   ├── wsa_ftp_multsitehosthead.htm
│   │   │   │   │   │   ├── wsa_ftp_multsitemultip.htm
│   │   │   │   │   │   ├── wsa_ftp_multsiteport.htm
│   │   │   │   │   │   ├── wsa_ftp_siteadmin.htm
│   │   │   │   │   │   ├── wsa_ftp_siteops.htm
│   │   │   │   │   │   ├── wsa_ftp_startstop.htm
│   │   │   │   │   │   ├── wsa_ftp_suphosthead.htm
│   │   │   │   │   │   ├── wsa_hmws_addsites.htm
│   │   │   │   │   │   ├── wsa_hmws_createmultsiteshh.htm
│   │   │   │   │   │   ├── wsa_hmws_createmultsitesip.htm
│   │   │   │   │   │   ├── wsa_hmws_createmultsitesport.htm
│   │   │   │   │   │   ├── wsa_hostmultwebsite.htm
│   │   │   │   │   │   ├── wsa_mimemapcfg.htm
│   │   │   │   │   │   ├── wsa_namingwebsites.htm
│   │   │   │   │   │   ├── wsa_res_aboutnameres.htm
│   │   │   │   │   │   ├── wsa_res_getaddress.htm
│   │   │   │   │   │   ├── wsa_res_nameres.htm
│   │   │   │   │   │   ├── wsa_res_verifyid.htm
│   │   │   │   │   │   ├── wsa_restartingiis.htm
│   │   │   │   │   │   ├── wsa_ssi.htm
│   │   │   │   │   │   ├── wsa_ssi_aboutssi.htm
│   │   │   │   │   │   ├── wsa_ssi_enablessi.htm
│   │   │   │   │   │   ├── wsa_ssi_usingssidirect.htm
│   │   │   │   │   │   ├── wsa_startstop.htm
│   │   │   │   │   │   ├── wsa_suphosthead.htm
│   │   │   │   │   │   ├── wsa_webftp_aboutwebftp.htm
│   │   │   │   │   │   ├── wsa_websiteman.htm
│   │   │   │   │   │   └── wsa_websiteoperators.htm
│   │   │   │   │   └── tutorial/
│   │   │   │   │       ├── template/
│   │   │   │   │       │   ├── adrot.txt
│   │   │   │   │       │   ├── database.asp
│   │   │   │   │       │   ├── exotic.asp
│   │   │   │   │       │   ├── finance.htm
│   │   │   │   │       │   ├── form.htm
│   │   │   │   │       │   └── response.asp
│   │   │   │   │       ├── adrot.txt
│   │   │   │   │       ├── adrot2.txt
│   │   │   │   │       ├── bayshore.jpg
│   │   │   │   │       ├── database.asp
│   │   │   │   │       ├── demorot.asp
│   │   │   │   │       ├── eagle2.wav
│   │   │   │   │       ├── eecustmr.mdb
│   │   │   │   │       ├── exotic.asp
│   │   │   │   │       ├── finance.asp
│   │   │   │   │       ├── financej.asp
│   │   │   │   │       ├── form.htm
│   │   │   │   │       ├── fvform.asp
│   │   │   │   │       ├── jredirct.asp
│   │   │   │   │       ├── natpark.jpg
│   │   │   │   │       ├── nyc.jpg
│   │   │   │   │       ├── nzealand.jpg
│   │   │   │   │       ├── redirect.asp
│   │   │   │   │       ├── response.asp
│   │   │   │   │       ├── rock.jpg
│   │   │   │   │       ├── rotate4.htm
│   │   │   │   │       ├── rotate5.htm
│   │   │   │   │       ├── script1.asp
│   │   │   │   │       ├── script4.asp
│   │   │   │   │       ├── script6.asp
│   │   │   │   │       └── swirl.gif
│   │   │   │   ├── htmlhelp/
│   │   │   │   │   ├── iisnts.chm
│   │   │   │   │   └── iissmmc.chm
│   │   │   │   ├── misc/
│   │   │   │   │   ├── coflat.htm
│   │   │   │   │   ├── cohhc.hhc
│   │   │   │   │   ├── cohhk.hhk
│   │   │   │   │   ├── cont.gif
│   │   │   │   │   ├── contalph.asp
│   │   │   │   │   ├── contents.asp
│   │   │   │   │   ├── contents.htm
│   │   │   │   │   ├── default.asp
│   │   │   │   │   ├── default.htm
│   │   │   │   │   ├── iisrch.htm
│   │   │   │   │   ├── iisrch.idq
│   │   │   │   │   ├── index.asp
│   │   │   │   │   ├── index.gif
│   │   │   │   │   ├── index.htm
│   │   │   │   │   ├── inflat.htm
│   │   │   │   │   ├── ismhd.gif
│   │   │   │   │   ├── main.htm
│   │   │   │   │   ├── ms_logo.gif
│   │   │   │   │   ├── navbar.asp
│   │   │   │   │   ├── navbar.htm
│   │   │   │   │   ├── navpad.gif
│   │   │   │   │   ├── nocont-active.gif
│   │   │   │   │   ├── nocont.gif
│   │   │   │   │   ├── noindex-active.gif
│   │   │   │   │   ├── noindex.gif
│   │   │   │   │   ├── nosearch-active.gif
│   │   │   │   │   ├── nosearch.gif
│   │   │   │   │   ├── print-active.gif
│   │   │   │   │   ├── print.gif
│   │   │   │   │   ├── query.asp
│   │   │   │   │   ├── search.asp
│   │   │   │   │   ├── search.gif
│   │   │   │   │   ├── synch-active.gif
│   │   │   │   │   ├── synch.gif
│   │   │   │   │   └── white.gif
│   │   │   │   ├── winhelp/
│   │   │   │   │   ├── iisclex4.hlp
│   │   │   │   │   ├── inetmgr.hlp
│   │   │   │   │   └── keyring.hlp
│   │   │   │   └── default.htm
│   │   │   ├── iisntw/
│   │   │   │   ├── bin/
│   │   │   │   │   └── sampledb.mdb
│   │   │   │   ├── htm/
│   │   │   │   │   ├── core/
│   │   │   │   │   │   ├── gs_opcomp.htm
│   │   │   │   │   │   ├── iiaausc.htm
│   │   │   │   │   │   ├── iiabadv.htm
│   │   │   │   │   │   ├── iiabasc.htm
│   │   │   │   │   │   ├── iiabcap.htm
│   │   │   │   │   │   ├── iiabcsc.htm
│   │   │   │   │   │   ├── iiabdsk.htm
│   │   │   │   │   │   ├── iiabpdr.htm
│   │   │   │   │   │   ├── iiabtlg.htm
│   │   │   │   │   │   ├── iiabtpm.htm
│   │   │   │   │   │   ├── iiabtsc.htm
│   │   │   │   │   │   ├── iiabuti.htm
│   │   │   │   │   │   ├── iiabwbs.htm
│   │   │   │   │   │   ├── iiacess.htm
│   │   │   │   │   │   ├── iiaclsc.htm
│   │   │   │   │   │   ├── iiacnsc.htm
│   │   │   │   │   │   ├── iiacnsc1.gif
│   │   │   │   │   │   ├── iiacnsc2.gif
│   │   │   │   │   │   ├── iiaddpb.htm
│   │   │   │   │   │   ├── iiaddvd.htm
│   │   │   │   │   │   ├── iiadmnrf.htm
│   │   │   │   │   │   ├── iiadvmt.htm
│   │   │   │   │   │   ├── iiaspat.htm
│   │   │   │   │   │   ├── iiathsc.htm
│   │   │   │   │   │   ├── iiaudsc.htm
│   │   │   │   │   │   ├── iiauths.htm
│   │   │   │   │   │   ├── iibwupm.htm
│   │   │   │   │   │   ├── iicacgia.htm
│   │   │   │   │   │   ├── iicarsc.htm
│   │   │   │   │   │   ├── iicdfhp.htm
│   │   │   │   │   │   ├── iicerts.htm
│   │   │   │   │   │   ├── iichnge.htm
│   │   │   │   │   │   ├── iiclisc.htm
│   │   │   │   │   │   ├── iicntpm.htm
│   │   │   │   │   │   ├── iicnvlg.htm
│   │   │   │   │   │   ├── iicodir1.gif
│   │   │   │   │   │   ├── iicodira.htm
│   │   │   │   │   │   ├── iicodirc.htm
│   │   │   │   │   │   ├── iicodirf.htm
│   │   │   │   │   │   ├── iicodirh.htm
│   │   │   │   │   │   ├── iicodirp.htm
│   │   │   │   │   │   ├── iicodirr.htm
│   │   │   │   │   │   ├── iicodirv.htm
│   │   │   │   │   │   ├── iiconfm.htm
│   │   │   │   │   │   ├── iiconlg.htm
│   │   │   │   │   │   ├── iicorcon.htm
│   │   │   │   │   │   ├── iicreat.htm
│   │   │   │   │   │   ├── iicrysc.gif
│   │   │   │   │   │   ├── iicrysc.htm
│   │   │   │   │   │   ├── iicshpm.htm
│   │   │   │   │   │   ├── iictxat.htm
│   │   │   │   │   │   ├── iidbcsc.htm
│   │   │   │   │   │   ├── iidetsc.htm
│   │   │   │   │   │   ├── iidfpsc.htm
│   │   │   │   │   │   ├── iidirbr.htm
│   │   │   │   │   │   ├── iidlgsc.htm
│   │   │   │   │   │   ├── iiecrsc.htm
│   │   │   │   │   │   ├── iiectsc.htm
│   │   │   │   │   │   ├── iienblg.htm
│   │   │   │   │   │   ├── iiencsc.htm
│   │   │   │   │   │   ├── iierrabt.htm
│   │   │   │   │   │   ├── iierradd.htm
│   │   │   │   │   │   ├── iierrcst.htm
│   │   │   │   │   │   ├── iierrdtl.htm
│   │   │   │   │   │   ├── iievents.htm
│   │   │   │   │   │   ├── iievftps.htm
│   │   │   │   │   │   ├── iievtabt.htm
│   │   │   │   │   │   ├── iievtasp.htm
│   │   │   │   │   │   ├── iievwwws.htm
│   │   │   │   │   │   ├── iifaq.htm
│   │   │   │   │   │   ├── iifeats.htm
│   │   │   │   │   │   ├── iiftpsvc.htm
│   │   │   │   │   │   ├── iiftzsc.htm
│   │   │   │   │   │   ├── iigloss.htm
│   │   │   │   │   │   ├── iigsdocs.htm
│   │   │   │   │   │   ├── iihowat.htm
│   │   │   │   │   │   ├── iihtmat.htm
│   │   │   │   │   │   ├── iiiisin.htm
│   │   │   │   │   │   ├── iiintlg.htm
│   │   │   │   │   │   ├── iiisol.htm
│   │   │   │   │   │   ├── iikeysc.htm
│   │   │   │   │   │   ├── iilimcn.htm
│   │   │   │   │   │   ├── iilogac.htm
│   │   │   │   │   │   ├── iilogsa.htm
│   │   │   │   │   │   ├── iimacsc.htm
│   │   │   │   │   │   ├── iimapsc.htm
│   │   │   │   │   │   ├── iimbsovr.htm
│   │   │   │   │   │   ├── iimbstop.htm
│   │   │   │   │   │   ├── iinamlg.htm
│   │   │   │   │   │   ├── iinamvs.htm
│   │   │   │   │   │   ├── iinew1.gif
│   │   │   │   │   │   ├── iinewtp1.htm
│   │   │   │   │   │   ├── iinewtp2.htm
│   │   │   │   │   │   ├── iinmres.htm
│   │   │   │   │   │   ├── iinrsov.htm
│   │   │   │   │   │   ├── iintfsc.htm
│   │   │   │   │   │   ├── iiocrsc.htm
│   │   │   │   │   │   ├── iioop.htm
│   │   │   │   │   │   ├── iioopapr.htm
│   │   │   │   │   │   ├── iioopcre.htm
│   │   │   │   │   │   ├── iiooplai.htm
│   │   │   │   │   │   ├── iioopsc.htm
│   │   │   │   │   │   ├── iipoolc.htm
│   │   │   │   │   │   ├── iiprftn.htm
│   │   │   │   │   │   ├── iiprsovr.htm
│   │   │   │   │   │   ├── iiprstop.htm
│   │   │   │   │   │   ├── iipswwws.htm
│   │   │   │   │   │   ├── iiptnov.htm
│   │   │   │   │   │   ├── iipx.htm
│   │   │   │   │   │   ├── iipx_1.htm
│   │   │   │   │   │   ├── iipxmain.htm
│   │   │   │   │   │   ├── iipxrdir.htm
│   │   │   │   │   │   ├── iipy.htm
│   │   │   │   │   │   ├── iipy_13.htm
│   │   │   │   │   │   ├── iipy_15.htm
│   │   │   │   │   │   ├── iipy_27.htm
│   │   │   │   │   │   ├── iipy_29.htm
│   │   │   │   │   │   ├── iipy_3.htm
│   │   │   │   │   │   ├── iipy_30.htm
│   │   │   │   │   │   ├── iipy_31.htm
│   │   │   │   │   │   ├── iipy_32.htm
│   │   │   │   │   │   ├── iipy_33.htm
│   │   │   │   │   │   ├── iipy_34.htm
│   │   │   │   │   │   ├── iipy_35.htm
│   │   │   │   │   │   ├── iipy_36.htm
│   │   │   │   │   │   ├── iipy_37.htm
│   │   │   │   │   │   ├── iipy_38.htm
│   │   │   │   │   │   ├── iipy_39.htm
│   │   │   │   │   │   ├── iipy_4.htm
│   │   │   │   │   │   ├── iipy_41.htm
│   │   │   │   │   │   ├── iipy_42.htm
│   │   │   │   │   │   ├── iipy_43.htm
│   │   │   │   │   │   ├── iipy_47.htm
│   │   │   │   │   │   ├── iipy_5.htm
│   │   │   │   │   │   ├── iipy_6.htm
│   │   │   │   │   │   ├── iipy_7.htm
│   │   │   │   │   │   ├── iipy_9.htm
│   │   │   │   │   │   ├── iipz.htm
│   │   │   │   │   │   ├── iipz_1.htm
│   │   │   │   │   │   ├── iipz_17.htm
│   │   │   │   │   │   ├── iipz_2.htm
│   │   │   │   │   │   ├── iipz_3.htm
│   │   │   │   │   │   ├── iipz_4.htm
│   │   │   │   │   │   ├── iipz_5.htm
│   │   │   │   │   │   ├── iiregftp.htm
│   │   │   │   │   │   ├── iiregglo.htm
│   │   │   │   │   │   ├── iiregovr.htm
│   │   │   │   │   │   ├── iiregssp.htm
│   │   │   │   │   │   ├── iiregtop.htm
│   │   │   │   │   │   ├── iiregwww.htm
│   │   │   │   │   │   ├── iirestore.htm
│   │   │   │   │   │   ├── iis_banr.gif
│   │   │   │   │   │   ├── iisckl.htm
│   │   │   │   │   │   ├── iisecsa.htm
│   │   │   │   │   │   ├── iisiabt.htm
│   │   │   │   │   │   ├── iisicfg.htm
│   │   │   │   │   │   ├── iisieco.htm
│   │   │   │   │   │   ├── iisienab.htm
│   │   │   │   │   │   ├── iisiexc.htm
│   │   │   │   │   │   ├── iisiflm.htm
│   │   │   │   │   │   ├── iisifsz.htm
│   │   │   │   │   │   ├── iisiinc.htm
│   │   │   │   │   │   ├── iisincf.htm
│   │   │   │   │   │   ├── iisiref.htm
│   │   │   │   │   │   ├── iisiwelc.htm
│   │   │   │   │   │   ├── iisnapin.htm
│   │   │   │   │   │   ├── iisnapshot.gif
│   │   │   │   │   │   ├── iisnapshot.htm
│   │   │   │   │   │   ├── iisslsc.htm
│   │   │   │   │   │   ├── iistesc.htm
│   │   │   │   │   │   ├── iistpov.asp
│   │   │   │   │   │   ├── iiststp.htm
│   │   │   │   │   │   ├── iisvadm.htm
│   │   │   │   │   │   ├── iitasks.htm
│   │   │   │   │   │   ├── iithrot.htm
│   │   │   │   │   │   ├── iitime.htm
│   │   │   │   │   │   ├── iitime2.htm
│   │   │   │   │   │   ├── iitmout.htm
│   │   │   │   │   │   ├── iitstart.htm
│   │   │   │   │   │   ├── iiusdoc.htm
│   │   │   │   │   │   ├── iiverid.htm
│   │   │   │   │   │   ├── iivewdb.htm
│   │   │   │   │   │   ├── iivrtsv.htm
│   │   │   │   │   │   ├── iivsovr.htm
│   │   │   │   │   │   ├── iivsovr2.gif
│   │   │   │   │   │   ├── iivsovr3.gif
│   │   │   │   │   │   ├── iivspro.htm
│   │   │   │   │   │   ├── iivwper.htm
│   │   │   │   │   │   ├── iiwarnd1.gif
│   │   │   │   │   │   ├── iiwarnd4.gif
│   │   │   │   │   │   ├── iiwarndb.htm
│   │   │   │   │   │   ├── iiwarndc.htm
│   │   │   │   │   │   ├── iiwarndd.htm
│   │   │   │   │   │   ├── iiwarnde.htm
│   │   │   │   │   │   ├── iiwarndf.htm
│   │   │   │   │   │   ├── iiwarndg.htm
│   │   │   │   │   │   ├── iiwarndh.htm
│   │   │   │   │   │   ├── iiwarndi.htm
│   │   │   │   │   │   ├── iiwebcon.htm
│   │   │   │   │   │   ├── iiwltop.htm
│   │   │   │   │   │   ├── iiwmiprv.htm
│   │   │   │   │   │   ├── iiwspsc.htm
│   │   │   │   │   │   ├── navigationhelp.htm
│   │   │   │   │   │   ├── readme.htm
│   │   │   │   │   │   ├── sampform.asp
│   │   │   │   │   │   ├── sec_auth_md5hash.htm
│   │   │   │   │   │   ├── secauthad01.gif
│   │   │   │   │   │   ├── seccer11.htm
│   │   │   │   │   │   ├── viewdb.asp
│   │   │   │   │   │   ├── wcie50.htm
│   │   │   │   │   │   ├── wcoffic.htm
│   │   │   │   │   │   ├── wcsecur.htm
│   │   │   │   │   │   ├── wcservr.htm
│   │   │   │   │   │   ├── wcsrch.htm
│   │   │   │   │   │   ├── wcwbdav.htm
│   │   │   │   │   │   ├── wcwdcp.htm
│   │   │   │   │   │   ├── wcwdpub.htm
│   │   │   │   │   │   └── wcwind.htm
│   │   │   │   │   └── tour/
│   │   │   │   │       ├── iitipa.htm
│   │   │   │   │       ├── iitipb.htm
│   │   │   │   │       ├── iitipc.htm
│   │   │   │   │       ├── iitipd.htm
│   │   │   │   │       ├── iitipe.htm
│   │   │   │   │       ├── iitipf.htm
│   │   │   │   │       ├── iitipg.htm
│   │   │   │   │       ├── iitiph.htm
│   │   │   │   │       ├── iitipi.htm
│   │   │   │   │       ├── iitipj.htm
│   │   │   │   │       ├── iitipk.htm
│   │   │   │   │       ├── iitipl.htm
│   │   │   │   │       ├── iitoura.gif
│   │   │   │   │       ├── iitoura.htm
│   │   │   │   │       ├── iitourb.gif
│   │   │   │   │       ├── iitourb.htm
│   │   │   │   │       ├── iitourc.gif
│   │   │   │   │       ├── iitourc.htm
│   │   │   │   │       ├── iitourd.gif
│   │   │   │   │       ├── iitourd.htm
│   │   │   │   │       ├── iitourd1.gif
│   │   │   │   │       ├── iitoure.gif
│   │   │   │   │       ├── iitoure.htm
│   │   │   │   │       ├── iitourf.gif
│   │   │   │   │       ├── iitourf.htm
│   │   │   │   │       ├── iitourf1.gif
│   │   │   │   │       ├── iitourg.gif
│   │   │   │   │       ├── iitourg.htm
│   │   │   │   │       ├── iitouri.gif
│   │   │   │   │       ├── iitouri.htm
│   │   │   │   │       ├── iitourj.gif
│   │   │   │   │       ├── iitourj.htm
│   │   │   │   │       ├── iitourj1.gif
│   │   │   │   │       ├── iitourj2.gif
│   │   │   │   │       ├── left1up.gif
│   │   │   │   │       ├── left2mouse.gif
│   │   │   │   │       ├── left3down.gif
│   │   │   │   │       ├── right1up.gif
│   │   │   │   │       ├── right2mouse.gif
│   │   │   │   │       └── right3down.gif
│   │   │   │   ├── htmlhelp/
│   │   │   │   │   ├── iisntw.chm
│   │   │   │   │   └── iispmmc.chm
│   │   │   │   ├── misc/
│   │   │   │   │   ├── coflat.htm
│   │   │   │   │   ├── cohhc.hhc
│   │   │   │   │   ├── cohhk.hhk
│   │   │   │   │   ├── cont.gif
│   │   │   │   │   ├── contalph.asp
│   │   │   │   │   ├── contents.asp
│   │   │   │   │   ├── contents.htm
│   │   │   │   │   ├── default.asp
│   │   │   │   │   ├── default.htm
│   │   │   │   │   ├── iisrch.htm
│   │   │   │   │   ├── iisrch.idq
│   │   │   │   │   ├── index.asp
│   │   │   │   │   ├── index.gif
│   │   │   │   │   ├── index.htm
│   │   │   │   │   ├── inflat.htm
│   │   │   │   │   ├── ismhd.gif
│   │   │   │   │   ├── main.htm
│   │   │   │   │   ├── ms_logo.gif
│   │   │   │   │   ├── navbar.asp
│   │   │   │   │   ├── navbar.htm
│   │   │   │   │   ├── navpad.gif
│   │   │   │   │   ├── nocont-active.gif
│   │   │   │   │   ├── nocont.gif
│   │   │   │   │   ├── noindex-active.gif
│   │   │   │   │   ├── noindex.gif
│   │   │   │   │   ├── nosearch-active.gif
│   │   │   │   │   ├── nosearch.gif
│   │   │   │   │   ├── print-active.gif
│   │   │   │   │   ├── print.gif
│   │   │   │   │   ├── query.asp
│   │   │   │   │   ├── search.asp
│   │   │   │   │   ├── search.gif
│   │   │   │   │   ├── synch-active.gif
│   │   │   │   │   ├── synch.gif
│   │   │   │   │   ├── tips.dat
│   │   │   │   │   └── white.gif
│   │   │   │   ├── winhelp/
│   │   │   │   │   ├── iisclex4.hlp
│   │   │   │   │   ├── inetmgr.hlp
│   │   │   │   │   └── keyring.hlp
│   │   │   │   └── default.htm
│   │   │   ├── pwsw95/
│   │   │   │   ├── htm/
│   │   │   │   │   └── tour/
│   │   │   │   │       ├── iitipa.htm
│   │   │   │   │       ├── iitipb.htm
│   │   │   │   │       ├── iitipc.htm
│   │   │   │   │       ├── iitipd.htm
│   │   │   │   │       ├── iitipe.htm
│   │   │   │   │       ├── iitipf.htm
│   │   │   │   │       ├── iitipg.htm
│   │   │   │   │       ├── iitiph.htm
│   │   │   │   │       ├── iitipi.htm
│   │   │   │   │       ├── iitipj.htm
│   │   │   │   │       ├── iitipk.htm
│   │   │   │   │       ├── iitipl.htm
│   │   │   │   │       ├── iitipm.htm
│   │   │   │   │       ├── iitoura.gif
│   │   │   │   │       ├── iitoura.htm
│   │   │   │   │       ├── iitourb.gif
│   │   │   │   │       ├── iitourb.htm
│   │   │   │   │       ├── iitourc.gif
│   │   │   │   │       ├── iitourc.htm
│   │   │   │   │       ├── iitourd.gif
│   │   │   │   │       ├── iitourd.htm
│   │   │   │   │       ├── iitoure.gif
│   │   │   │   │       ├── iitoure.htm
│   │   │   │   │       ├── iitourf.gif
│   │   │   │   │       ├── iitourf.htm
│   │   │   │   │       ├── iitourg.gif
│   │   │   │   │       ├── iitourg.htm
│   │   │   │   │       ├── iitourh.gif
│   │   │   │   │       ├── iitourh.htm
│   │   │   │   │       ├── iitouri.gif
│   │   │   │   │       ├── iitouri.htm
│   │   │   │   │       ├── iitourj.gif
│   │   │   │   │       ├── iitourj.htm
│   │   │   │   │       ├── iiwzhlp.htm
│   │   │   │   │       └── iiwzhlp1.htm
│   │   │   │   ├── misc/
│   │   │   │   │   ├── coflat.htm
│   │   │   │   │   ├── cohhc.hhc
│   │   │   │   │   ├── cohhk.hhk
│   │   │   │   │   ├── cont.gif
│   │   │   │   │   ├── contalph.asp
│   │   │   │   │   ├── contents.asp
│   │   │   │   │   ├── contents.htm
│   │   │   │   │   ├── default.asp
│   │   │   │   │   ├── default.htm
│   │   │   │   │   ├── index.asp
│   │   │   │   │   ├── index.gif
│   │   │   │   │   ├── index.htm
│   │   │   │   │   ├── inflat.htm
│   │   │   │   │   ├── ismhd.gif
│   │   │   │   │   ├── main.htm
│   │   │   │   │   ├── ms_logo.gif
│   │   │   │   │   ├── navbar.asp
│   │   │   │   │   ├── navbar.htm
│   │   │   │   │   ├── navpad.gif
│   │   │   │   │   ├── nocont.gif
│   │   │   │   │   ├── noindex.gif
│   │   │   │   │   ├── print.gif
│   │   │   │   │   ├── search.gif
│   │   │   │   │   ├── synch.gif
│   │   │   │   │   ├── tips.dat
│   │   │   │   │   └── white.gif
│   │   │   │   ├── winhelp/
│   │   │   │   │   └── pwshelp.hlp
│   │   │   │   └── default.htm
│   │   │   ├── sse/
│   │   │   │   └── misc/
│   │   │   │       ├── coflat.htm
│   │   │   │       ├── cohhc.hhc
│   │   │   │       ├── cohhk.hhk
│   │   │   │       ├── cont.gif
│   │   │   │       ├── contalph.asp
│   │   │   │       ├── contents.asp
│   │   │   │       ├── contents.htm
│   │   │   │       ├── default.asp
│   │   │   │       ├── default.htm
│   │   │   │       ├── iisrch.htm
│   │   │   │       ├── iisrch.idq
│   │   │   │       ├── index.asp
│   │   │   │       ├── index.gif
│   │   │   │       ├── index.htm
│   │   │   │       ├── inflat.htm
│   │   │   │       ├── ismhd.gif
│   │   │   │       ├── main.htm
│   │   │   │       ├── ms_logo.gif
│   │   │   │       ├── navbar.asp
│   │   │   │       ├── navbar.htm
│   │   │   │       ├── navpad.gif
│   │   │   │       ├── nocont.gif
│   │   │   │       ├── noindex.gif
│   │   │   │       ├── nosearch.gif
│   │   │   │       ├── print.gif
│   │   │   │       ├── query.asp
│   │   │   │       ├── search.asp
│   │   │   │       ├── search.gif
│   │   │   │       ├── synch.gif
│   │   │   │       └── white.gif
│   │   │   └── default.htm
│   │   ├── htmla/
│   │   │   ├── global/
│   │   │   │   └── global.asa
│   │   │   ├── images/
│   │   │   │   ├── about.gif
│   │   │   │   ├── access.gif
│   │   │   │   ├── app0.gif
│   │   │   │   ├── app2.gif
│   │   │   │   ├── app4.gif
│   │   │   │   ├── app6.gif
│   │   │   │   ├── back.gif
│   │   │   │   ├── blank.gif
│   │   │   │   ├── blankl.gif
│   │   │   │   ├── browse.gif
│   │   │   │   ├── cert.gif
│   │   │   │   ├── checkoff.gif
│   │   │   │   ├── checkon.gif
│   │   │   │   ├── cncl.gif
│   │   │   │   ├── comp.gif
│   │   │   │   ├── comp0.gif
│   │   │   │   ├── comp1.gif
│   │   │   │   ├── comp2.gif
│   │   │   │   ├── comp3.gif
│   │   │   │   ├── comp4.gif
│   │   │   │   ├── cont.gif
│   │   │   │   ├── cube.gif
│   │   │   │   ├── dir0.gif
│   │   │   │   ├── dir2.gif
│   │   │   │   ├── dir4.gif
│   │   │   │   ├── doc.gif
│   │   │   │   ├── drct.gif
│   │   │   │   ├── edit.gif
│   │   │   │   ├── file.gif
│   │   │   │   ├── ftp0.gif
│   │   │   │   ├── ftp2.gif
│   │   │   │   ├── ftp4.gif
│   │   │   │   ├── ftp6.gif
│   │   │   │   ├── ftpprop.gif
│   │   │   │   ├── greycube.gif
│   │   │   │   ├── handshk.gif
│   │   │   │   ├── help.gif
│   │   │   │   ├── hr.gif
│   │   │   │   ├── iisnav.gif
│   │   │   │   ├── iisttl.gif
│   │   │   │   ├── info.gif
│   │   │   │   ├── info_ani.gif
│   │   │   │   ├── ism.gif
│   │   │   │   ├── ismhd.gif
│   │   │   │   ├── key.gif
│   │   │   │   ├── line.gif
│   │   │   │   ├── loading.gif
│   │   │   │   ├── lock.gif
│   │   │   │   ├── logicon.gif
│   │   │   │   ├── logo.gif
│   │   │   │   ├── master.gif
│   │   │   │   ├── mime.gif
│   │   │   │   ├── minus.gif
│   │   │   │   ├── minusl.gif
│   │   │   │   ├── new.gif
│   │   │   │   ├── newsite.gif
│   │   │   │   ├── next.gif
│   │   │   │   ├── off.gif
│   │   │   │   ├── ok.gif
│   │   │   │   ├── on.gif
│   │   │   │   ├── open.gif
│   │   │   │   ├── pause.gif
│   │   │   │   ├── perm.gif
│   │   │   │   ├── plus.gif
│   │   │   │   ├── plusl.gif
│   │   │   │   ├── pointer.gif
│   │   │   │   ├── radiooff.gif
│   │   │   │   ├── radioon.gif
│   │   │   │   ├── refr.gif
│   │   │   │   ├── remv.gif
│   │   │   │   ├── rename.gif
│   │   │   │   ├── roll.gif
│   │   │   │   ├── rte.gif
│   │   │   │   ├── save.gif
│   │   │   │   ├── sliderend.gif
│   │   │   │   ├── slideroff.gif
│   │   │   │   ├── slideron.gif
│   │   │   │   ├── slidersp.gif
│   │   │   │   ├── smallkey.gif
│   │   │   │   ├── space.gif
│   │   │   │   ├── stop.gif
│   │   │   │   ├── treelines.gif
│   │   │   │   ├── treelinesl.gif
│   │   │   │   ├── updir.gif
│   │   │   │   ├── url.gif
│   │   │   │   ├── vbscript.gif
│   │   │   │   ├── vdir0.gif
│   │   │   │   ├── vdir2.gif
│   │   │   │   ├── vdir4.gif
│   │   │   │   ├── website.gif
│   │   │   │   ├── websitehd.gif
│   │   │   │   ├── wiz.gif
│   │   │   │   ├── wiz_small.gif
│   │   │   │   ├── www0.gif
│   │   │   │   ├── www2.gif
│   │   │   │   ├── www4.gif
│   │   │   │   ├── www6.gif
│   │   │   │   └── wwwprop.gif
│   │   │   ├── jsbrowser/
│   │   │   │   ├── blank.htm
│   │   │   │   ├── dir.gif
│   │   │   │   ├── drive.gif
│   │   │   │   ├── file.gif
│   │   │   │   ├── iihding.inc
│   │   │   │   ├── iisetfnt.inc
│   │   │   │   ├── jsbrowser.asp
│   │   │   │   ├── jsbrowser.js
│   │   │   │   ├── jsbrowser.str
│   │   │   │   ├── jsbrwcl.asp
│   │   │   │   ├── jsbrwflt.asp
│   │   │   │   ├── jsbrwhd.asp
│   │   │   │   ├── jsbrwls.asp
│   │   │   │   ├── jsbrwmn.asp
│   │   │   │   ├── jsbrwpop.asp
│   │   │   │   ├── jsbrwset.asp
│   │   │   │   ├── jsbrwsrc.asp
│   │   │   │   └── updir.gif
│   │   │   ├── jsdirbrowser/
│   │   │   │   ├── blank.gif
│   │   │   │   ├── blank.htm
│   │   │   │   ├── blankl.gif
│   │   │   │   ├── cdir.gif
│   │   │   │   ├── fdisk.gif
│   │   │   │   ├── fldisk.gif
│   │   │   │   ├── jsbrowser.asp
│   │   │   │   ├── jsbrowser.js
│   │   │   │   ├── jsbrowser.str
│   │   │   │   ├── jsbrwcl.asp
│   │   │   │   ├── jsbrwflt.asp
│   │   │   │   ├── jsbrwhd.asp
│   │   │   │   ├── jsbrwls.asp
│   │   │   │   ├── jsbrwpop.asp
│   │   │   │   ├── jsbrwset.asp
│   │   │   │   ├── line.gif
│   │   │   │   ├── minus.gif
│   │   │   │   ├── minusl.gif
│   │   │   │   ├── odir.gif
│   │   │   │   ├── plus.gif
│   │   │   │   ├── plusl.gif
│   │   │   │   └── space.gif
│   │   │   ├── publish/
│   │   │   │   ├── jsbrowser/
│   │   │   │   │   ├── blank.htm
│   │   │   │   │   ├── dir.gif
│   │   │   │   │   ├── drive.gif
│   │   │   │   │   ├── file.gif
│   │   │   │   │   ├── iihding.inc
│   │   │   │   │   ├── iisetfnt.inc
│   │   │   │   │   ├── jsbrowser.asp
│   │   │   │   │   ├── jsbrowser.js
│   │   │   │   │   ├── jsbrowser.str
│   │   │   │   │   ├── jsbrwcl.asp
│   │   │   │   │   ├── jsbrwflt.asp
│   │   │   │   │   ├── jsbrwhd.asp
│   │   │   │   │   ├── jsbrwls.asp
│   │   │   │   │   ├── jsbrwmn.asp
│   │   │   │   │   ├── jsbrwpop.asp
│   │   │   │   │   ├── jsbrwset.asp
│   │   │   │   │   ├── jsbrwtre.asp
│   │   │   │   │   └── updir.gif
│   │   │   │   ├── filelist.asp
│   │   │   │   ├── finish.inc
│   │   │   │   ├── localize.inc
│   │   │   │   ├── pubbannr.gif
│   │   │   │   ├── publish.mdb
│   │   │   │   ├── welcome.asp
│   │   │   │   └── welcome.inc
│   │   │   ├── website/
│   │   │   │   ├── publish/
│   │   │   │   │   └── publish.asp
│   │   │   │   ├── admin.asp
│   │   │   │   ├── admin.gif
│   │   │   │   ├── default.asp
│   │   │   │   ├── dropbox.gif
│   │   │   │   ├── generic.gif
│   │   │   │   ├── merlin.gif
│   │   │   │   ├── message.gif
│   │   │   │   ├── messages.mdb
│   │   │   │   ├── msg.gif
│   │   │   │   ├── myinfo.inc
│   │   │   │   ├── qbe.asp
│   │   │   │   ├── quickstartbanner.jpg
│   │   │   │   ├── streamer.gif
│   │   │   │   ├── t_theme.inc
│   │   │   │   ├── template.asp
│   │   │   │   ├── tempsubs.inc
│   │   │   │   ├── themes.inc
│   │   │   │   ├── urlform.asp
│   │   │   │   └── wizard.asp
│   │   │   ├── blank.htm
│   │   │   ├── calendar.asp
│   │   │   ├── calendar.str
│   │   │   ├── date.inc
│   │   │   ├── date.str
│   │   │   ├── default.asp
│   │   │   ├── default.htm
│   │   │   ├── default.str
│   │   │   ├── directives.inc
│   │   │   ├── iiabout.asp
│   │   │   ├── iiabout.str
│   │   │   ├── iiaccess.asp
│   │   │   ├── iiaccess.str
│   │   │   ├── iiacsshd.asp
│   │   │   ├── iiacsshd.str
│   │   │   ├── iiacssls.asp
│   │   │   ├── iiacssls.str
│   │   │   ├── iiacssmn.asp
│   │   │   ├── iiaction.asp
│   │   │   ├── iiaction.str
│   │   │   ├── iiaddnew.asp
│   │   │   ├── iiadm.asp
│   │   │   ├── iiadm.str
│   │   │   ├── iiadmhd.asp
│   │   │   ├── iiadmhd.str
│   │   │   ├── iiadmls.asp
│   │   │   ├── iiadmls.str
│   │   │   ├── iiamap.asp
│   │   │   ├── iiamap.str
│   │   │   ├── iiamaphd.asp
│   │   │   ├── iiamaphd.str
│   │   │   ├── iiamapls.asp
│   │   │   ├── iiamapls.str
│   │   │   ├── iiamapmn.asp
│   │   │   ├── iianon.asp
│   │   │   ├── iianon.str
│   │   │   ├── iianoncm.str
│   │   │   ├── iiapp.asp
│   │   │   ├── iiapp.str
│   │   │   ├── iiapphd.asp
│   │   │   ├── iiapphd.str
│   │   │   ├── iiappmn.asp
│   │   │   ├── iiappmn.str
│   │   │   ├── iiaspstr.inc
│   │   │   ├── iiauth.asp
│   │   │   ├── iiauth.str
│   │   │   ├── iibind.inc
│   │   │   ├── iibkup.asp
│   │   │   ├── iibkup.str
│   │   │   ├── iibkuphd.asp
│   │   │   ├── iibkuphd.str
│   │   │   ├── iibkupls.asp
│   │   │   ├── iibkupls.str
│   │   │   ├── iibkupmn.asp
│   │   │   ├── iibkupset.asp
│   │   │   ├── iibkuptl.asp
│   │   │   ├── iibkuptl.str
│   │   │   ├── iibody.asp
│   │   │   ├── iicache.asp
│   │   │   ├── iicache.str
│   │   │   ├── iicache2.asp
│   │   │   ├── iichknname.asp
│   │   │   ├── iichknname.str
│   │   │   ├── iichkpath.asp
│   │   │   ├── iichkpath.str
│   │   │   ├── iichkuser.asp
│   │   │   ├── iichkuser.str
│   │   │   ├── iiclone.asp
│   │   │   ├── iicomm.asp
│   │   │   ├── iicomm.str
│   │   │   ├── iicomp.asp
│   │   │   ├── iicomp.str
│   │   │   ├── iidef.asp
│   │   │   ├── iidef.str
│   │   │   ├── iidoc.asp
│   │   │   ├── iidoc.str
│   │   │   ├── iierr.asp
│   │   │   ├── iierr.str
│   │   │   ├── iierrhd.asp
│   │   │   ├── iierrhd.str
│   │   │   ├── iierrls.asp
│   │   │   ├── iierrls.str
│   │   │   ├── iierrmn.asp
│   │   │   ├── iifilt.asp
│   │   │   ├── iifiltcm.str
│   │   │   ├── iifilthd.asp
│   │   │   ├── iifilthd.str
│   │   │   ├── iifiltls.asp
│   │   │   ├── iifiltls.str
│   │   │   ├── iifiltmn.asp
│   │   │   ├── iifixpth.inc
│   │   │   ├── iifmsg.asp
│   │   │   ├── iifmsg.str
│   │   │   ├── iifnav.asp
│   │   │   ├── iifnav.str
│   │   │   ├── iiftp.asp
│   │   │   ├── iifvd.asp
│   │   │   ├── iifvddir.asp
│   │   │   ├── iifvddir.str
│   │   │   ├── iifvdhd.asp
│   │   │   ├── iifvdhd.str
│   │   │   ├── iifvdnt.asp
│   │   │   ├── iifvdnt.str
│   │   │   ├── iifvdrd.asp
│   │   │   ├── iifvdrd.str
│   │   │   ├── iifvs.asp
│   │   │   ├── iifvs.str
│   │   │   ├── iigtdata.asp
│   │   │   ├── iigtdata.str
│   │   │   ├── iihd.asp
│   │   │   ├── iihd.str
│   │   │   ├── iihding.inc
│   │   │   ├── iihdn.asp
│   │   │   ├── iihdr.asp
│   │   │   ├── iihdr.str
│   │   │   ├── iihdrhd.asp
│   │   │   ├── iihdrhd.str
│   │   │   ├── iihdrls.asp
│   │   │   ├── iihdrls.str
│   │   │   ├── iihelp.asp
│   │   │   ├── iihelp.str
│   │   │   ├── iijsfuncs.inc
│   │   │   ├── iijsfuncs.str
│   │   │   ├── iijsls.inc
│   │   │   ├── iijsls.str
│   │   │   ├── iilist.asp
│   │   │   ├── iilist.str
│   │   │   ├── iilog.asp
│   │   │   ├── iilog.str
│   │   │   ├── iilogext.asp
│   │   │   ├── iilogext.inc
│   │   │   ├── iilogext.str
│   │   │   ├── iilogextfrm.asp
│   │   │   ├── iiloghd.asp
│   │   │   ├── iiloghd.str
│   │   │   ├── iilogmn.asp
│   │   │   ├── iilogmn.str
│   │   │   ├── iimime.asp
│   │   │   ├── iimime.str
│   │   │   ├── iimimehd.asp
│   │   │   ├── iimimehd.str
│   │   │   ├── iimimels.asp
│   │   │   ├── iimimels.str
│   │   │   ├── iimimemn.asp
│   │   │   ├── iimlti.asp
│   │   │   ├── iimlti.str
│   │   │   ├── iimltihd.asp
│   │   │   ├── iimltihd.str
│   │   │   ├── iimltils.asp
│   │   │   ├── iimltils.str
│   │   │   ├── iimltimn.asp
│   │   │   ├── iimnu.asp
│   │   │   ├── iimnu.str
│   │   │   ├── iinav.asp
│   │   │   ├── iinav.str
│   │   │   ├── iiperf.asp
│   │   │   ├── iiperf.str
│   │   │   ├── iipop.asp
│   │   │   ├── iipop.str
│   │   │   ├── iipopcl.asp
│   │   │   ├── iipopcl.htm
│   │   │   ├── iipophd.asp
│   │   │   ├── iipoptl.asp
│   │   │   ├── iipoptl.str
│   │   │   ├── iiput.asp
│   │   │   ├── iiput.str
│   │   │   ├── iiputls.asp
│   │   │   ├── iiputls.str
│   │   │   ├── iirename.asp
│   │   │   ├── iirename.str
│   │   │   ├── iirte.asp
│   │   │   ├── iirte.str
│   │   │   ├── iirtehd.asp
│   │   │   ├── iirtehd.str
│   │   │   ├── iirtels.asp
│   │   │   ├── iirtels.str
│   │   │   ├── iis.asp
│   │   │   ├── iis.str
│   │   │   ├── iiscript.asp
│   │   │   ├── iisec.asp
│   │   │   ├── iisec.str
│   │   │   ├── iisess.asp
│   │   │   ├── iiset.asp
│   │   │   ├── iiset.inc
│   │   │   ├── iiset.str
│   │   │   ├── iisetfnt.inc
│   │   │   ├── iislider.asp
│   │   │   ├── iisnew.asp
│   │   │   ├── iisnew.str
│   │   │   ├── iisrvls.asp
│   │   │   ├── iisrvls.str
│   │   │   ├── iistat.asp
│   │   │   ├── iistat.str
│   │   │   ├── iito.inc
│   │   │   ├── iito.str
│   │   │   ├── iitool.asp
│   │   │   ├── iitool.str
│   │   │   ├── iivd.asp
│   │   │   ├── iivd.str
│   │   │   ├── iivddir.asp
│   │   │   ├── iivddir.str
│   │   │   ├── iivdhd.asp
│   │   │   ├── iivdhd.str
│   │   │   ├── iivdrd.asp
│   │   │   ├── iivdrd.str
│   │   │   ├── iivs.asp
│   │   │   ├── iivs.str
│   │   │   ├── iiw3mstr.asp
│   │   │   ├── iiw3mstr.str
│   │   │   ├── iiwiz.inc
│   │   │   ├── iiwiz.str
│   │   │   ├── iiwizbtns.inc
│   │   │   ├── iiwizfncs.inc
│   │   │   ├── iiwiznew.asp
│   │   │   ├── iiwiznew.dat
│   │   │   ├── iiwiznew.fnc
│   │   │   ├── iiwiznew.inc
│   │   │   ├── iiwiznew.str
│   │   │   ├── iiwizsec.asp
│   │   │   ├── iiwizsec.dat
│   │   │   ├── iiwizsec.inc
│   │   │   ├── iiwizsec.str
│   │   │   └── iiwww.asp
│   │   ├── htmlraid/
│   │   │   ├── act.gif
│   │   │   ├── addlink.asp
│   │   │   ├── cache.asp
│   │   │   ├── clo.gif
│   │   │   ├── doact.gif
│   │   │   ├── doass.gif
│   │   │   ├── doclo.gif
│   │   │   ├── donew.gif
│   │   │   ├── dores.gif
│   │   │   ├── doupd.gif
│   │   │   ├── exeq.gif
│   │   │   ├── global.asa
│   │   │   ├── l1.gif
│   │   │   ├── l2.gif
│   │   │   ├── l3.gif
│   │   │   ├── l4.gif
│   │   │   ├── l5.gif
│   │   │   ├── link.asp
│   │   │   ├── loadq.gif
│   │   │   ├── loff.gif
│   │   │   ├── lon.gif
│   │   │   ├── newq.gif
│   │   │   ├── raid.asp
│   │   │   ├── raid1.asp
│   │   │   ├── raid2.asp
│   │   │   ├── raid3.asp
│   │   │   ├── raid4.asp
│   │   │   ├── repost.asp
│   │   │   ├── res.gif
│   │   │   ├── save.asp
│   │   │   ├── saveq.gif
│   │   │   ├── upd.asp
│   │   │   ├── updcnfg.asp
│   │   │   └── upload.asp
│   │   ├── psdksamp/
│   │   │   ├── admin/
│   │   │   │   ├── abo_enum/
│   │   │   │   │   ├── enumkeys.cpp
│   │   │   │   │   └── enumkeys.mak
│   │   │   │   ├── abo_vdir/
│   │   │   │   │   ├── create_vdir.cpp
│   │   │   │   │   └── create_vdir.mak
│   │   │   │   ├── adminextn/
│   │   │   │   │   ├── adminextn.cpp
│   │   │   │   │   ├── adminextn.def
│   │   │   │   │   ├── adminextn.dsp
│   │   │   │   │   ├── adminextn.dsw
│   │   │   │   │   ├── adminextn.h
│   │   │   │   │   ├── adminextn_i.c
│   │   │   │   │   ├── adminextnps.def
│   │   │   │   │   ├── admsink.cpp
│   │   │   │   │   ├── admsink.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── simpleextn.cpp
│   │   │   │   │   ├── simpleextn.h
│   │   │   │   │   ├── simpleextn.rgs
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── adsutil/
│   │   │   │   │   ├── adsutil.cpp
│   │   │   │   │   ├── adsutil.dsp
│   │   │   │   │   ├── adsutil.dsw
│   │   │   │   │   ├── clscommand.h
│   │   │   │   │   ├── common.cpp
│   │   │   │   │   ├── execute.cpp
│   │   │   │   │   └── parsecommand.cpp
│   │   │   │   ├── mtbsmon/
│   │   │   │   │   ├── mtbs.cpp
│   │   │   │   │   ├── mtbsmon.dsp
│   │   │   │   │   ├── mtbsmon.dsw
│   │   │   │   │   └── readme.txt
│   │   │   │   ├── simpleadsutil/
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── simpleadsutil.cpp
│   │   │   │   │   ├── simpleadsutil.dsp
│   │   │   │   │   ├── simpleadsutil.dsw
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── appcreate.js
│   │   │   │   ├── appcreate.vbs
│   │   │   │   ├── aspapprestart.asp
│   │   │   │   ├── dfoot.js
│   │   │   │   ├── dfoot.vbs
│   │   │   │   ├── getdirsecurity.vbs
│   │   │   │   ├── metabackdel.js
│   │   │   │   ├── metabackdel.vbs
│   │   │   │   ├── metabackenum.vbs
│   │   │   │   ├── regfilt.js
│   │   │   │   ├── regfilt.vbs
│   │   │   │   ├── setcertmapping.asp
│   │   │   │   ├── setiprestriction.vbs
│   │   │   │   └── showcertmapping.asp
│   │   │   ├── asp/
│   │   │   │   ├── applications/
│   │   │   │   │   ├── clientcert.asp
│   │   │   │   │   ├── timeout_jscript.asp
│   │   │   │   │   └── timeout_vbscript.asp
│   │   │   │   ├── components/
│   │   │   │   │   ├── counters/
│   │   │   │   │   │   ├── docs/
│   │   │   │   │   │   │   ├── contents.htm
│   │   │   │   │   │   │   ├── counter1.htm
│   │   │   │   │   │   │   ├── counter2.htm
│   │   │   │   │   │   │   ├── counter3.htm
│   │   │   │   │   │   │   ├── counter4.htm
│   │   │   │   │   │   │   ├── counter5.htm
│   │   │   │   │   │   │   └── default.htm
│   │   │   │   │   │   ├── sample/
│   │   │   │   │   │   │   ├── counters_jscript.asp
│   │   │   │   │   │   │   ├── counters_vbscript.asp
│   │   │   │   │   │   │   └── global.asa
│   │   │   │   │   │   └── tourl.htm
│   │   │   │   │   ├── cdo_jscript.asp
│   │   │   │   │   ├── cdo_vbscript.asp
│   │   │   │   │   ├── contentrotator_jscript.asp
│   │   │   │   │   ├── contentrotator_vbscript.asp
│   │   │   │   │   ├── filesystem_jscript.asp
│   │   │   │   │   ├── filesystem_vbscript.asp
│   │   │   │   │   ├── pagecounter_jscript.asp
│   │   │   │   │   ├── pagecounter_vbscript.asp
│   │   │   │   │   ├── permissioncheck_jscript.asp
│   │   │   │   │   ├── permissioncheck_vbscript.asp
│   │   │   │   │   ├── tiprot.txt
│   │   │   │   │   ├── tools_jscript.asp
│   │   │   │   │   └── tools_vbscript.asp
│   │   │   │   ├── database/
│   │   │   │   │   ├── blob_jscript.asp
│   │   │   │   │   └── blob_vbscript.asp
│   │   │   │   ├── interaction/
│   │   │   │   │   ├── buffer_jscript.asp
│   │   │   │   │   ├── buffer_vbscript.asp
│   │   │   │   │   ├── cancel_jscript.asp
│   │   │   │   │   ├── cancel_vbscript.asp
│   │   │   │   │   ├── cdf_jscript.asp
│   │   │   │   │   ├── cdf_vbscript.asp
│   │   │   │   │   ├── contenttype_jscript.asp
│   │   │   │   │   ├── contenttype_vbscript.asp
│   │   │   │   │   ├── logon_jscript.asp
│   │   │   │   │   ├── logon_vbscript.asp
│   │   │   │   │   ├── pics_jscript.asp
│   │   │   │   │   ├── pics_vbscript.asp
│   │   │   │   │   ├── querystring_jscript.asp
│   │   │   │   │   ├── querystring_vbscript.asp
│   │   │   │   │   ├── redirect_jscript.asp
│   │   │   │   │   ├── redirect_vbscript.asp
│   │   │   │   │   ├── serverexecute1_jscript.asp
│   │   │   │   │   ├── serverexecute1_vbscript.asp
│   │   │   │   │   ├── serverexecute2_jscript.asp
│   │   │   │   │   ├── serverexecute2_vbscript.asp
│   │   │   │   │   ├── servertransfer1_jscript.asp
│   │   │   │   │   ├── servertransfer1_vbscript.asp
│   │   │   │   │   ├── servertransfer2_jscript.asp
│   │   │   │   │   └── servertransfer2_vbscript.asp
│   │   │   │   ├── queuing/
│   │   │   │   │   ├── encrypteddelivery_jscript.asp
│   │   │   │   │   ├── encrypteddelivery_vbscript.asp
│   │   │   │   │   ├── expressdelivery_jscript.asp
│   │   │   │   │   ├── expressdelivery_vbscript.asp
│   │   │   │   │   ├── recoverabledelivery_jscript.asp
│   │   │   │   │   ├── recoverabledelivery_vbscript.asp
│   │   │   │   │   ├── transacteddelivery_jscript.asp
│   │   │   │   │   └── transacteddelivery_vbscript.asp
│   │   │   │   ├── simple/
│   │   │   │   │   ├── components_jscript.asp
│   │   │   │   │   ├── components_vbscript.asp
│   │   │   │   │   └── headerinfo.asp
│   │   │   │   └── transactional/
│   │   │   │       ├── runtimeerrorabort_jscript.asp
│   │   │   │       ├── runtimeerrorabort_vbscript.asp
│   │   │   │       ├── setabort_jscript.asp
│   │   │   │       ├── setabort_vbscript.asp
│   │   │   │       ├── transactiondbupdate_jscript.asp
│   │   │   │       └── transactiondbupdate_vbscript.asp
│   │   │   ├── components/
│   │   │   │   ├── cpp/
│   │   │   │   │   ├── crypto/
│   │   │   │   │   │   ├── source/
│   │   │   │   │   │   │   ├── debug/
│   │   │   │   │   │   │   │   └── crypto.dll
│   │   │   │   │   │   │   ├── base64.c
│   │   │   │   │   │   │   ├── crypto.cpp
│   │   │   │   │   │   │   ├── crypto.def
│   │   │   │   │   │   │   ├── crypto.dsp
│   │   │   │   │   │   │   ├── crypto.dsw
│   │   │   │   │   │   │   ├── crypto.h
│   │   │   │   │   │   │   ├── crypto.idl
│   │   │   │   │   │   │   ├── crypto.ncb
│   │   │   │   │   │   │   ├── crypto.opt
│   │   │   │   │   │   │   ├── crypto.plg
│   │   │   │   │   │   │   ├── crypto.rc
│   │   │   │   │   │   │   ├── crypto.tlb
│   │   │   │   │   │   │   ├── crypto_i.c
│   │   │   │   │   │   │   ├── crypto_p.c
│   │   │   │   │   │   │   ├── cryptops.def
│   │   │   │   │   │   │   ├── dlldata.c
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── simplecrypt.cpp
│   │   │   │   │   │   │   ├── simplecrypt.h
│   │   │   │   │   │   │   ├── simplecrypt.rgs
│   │   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   │   ├── decrypt.asp
│   │   │   │   │   │   ├── encrypt.asp
│   │   │   │   │   │   ├── input.htm
│   │   │   │   │   │   └── readme.txt
│   │   │   │   │   ├── intermediate/
│   │   │   │   │   │   ├── catlpwr.asp
│   │   │   │   │   │   ├── catlpwr.cpp
│   │   │   │   │   │   ├── catlpwr.def
│   │   │   │   │   │   ├── catlpwr.dsp
│   │   │   │   │   │   ├── catlpwr.idl
│   │   │   │   │   │   ├── catlpwr.mak
│   │   │   │   │   │   ├── catlpwr.rc
│   │   │   │   │   │   ├── context.cpp
│   │   │   │   │   │   ├── context.h
│   │   │   │   │   │   ├── legal.txt
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── power.cpp
│   │   │   │   │   │   ├── power.h
│   │   │   │   │   │   ├── powerps.def
│   │   │   │   │   │   ├── powerps.mak
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── mtxsample/
│   │   │   │   │   │   ├── source/
│   │   │   │   │   │   │   ├── account.cpp
│   │   │   │   │   │   │   ├── account.h
│   │   │   │   │   │   │   ├── account.rgs
│   │   │   │   │   │   │   ├── bankvc.cpp
│   │   │   │   │   │   │   ├── bankvc.def
│   │   │   │   │   │   │   ├── bankvc.dep
│   │   │   │   │   │   │   ├── bankvc.dsp
│   │   │   │   │   │   │   ├── bankvc.dsw
│   │   │   │   │   │   │   ├── bankvc.h
│   │   │   │   │   │   │   ├── bankvc.idl
│   │   │   │   │   │   │   ├── bankvc.mak
│   │   │   │   │   │   │   ├── bankvc.ncb
│   │   │   │   │   │   │   ├── bankvc.opt
│   │   │   │   │   │   │   ├── bankvc.plg
│   │   │   │   │   │   │   ├── bankvc.rc
│   │   │   │   │   │   │   ├── bankvc.tlb
│   │   │   │   │   │   │   ├── bankvc_i.c
│   │   │   │   │   │   │   ├── bankvc_p.c
│   │   │   │   │   │   │   ├── bankvcps.def
│   │   │   │   │   │   │   ├── createtable.cpp
│   │   │   │   │   │   │   ├── createtable.h
│   │   │   │   │   │   │   ├── createtable.rgs
│   │   │   │   │   │   │   ├── dlldata.c
│   │   │   │   │   │   │   ├── filedsn.vbs
│   │   │   │   │   │   │   ├── movemoney.cpp
│   │   │   │   │   │   │   ├── movemoney.h
│   │   │   │   │   │   │   ├── movemoney.rgs
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   │   ├── bankvc.asp
│   │   │   │   │   │   └── readme.txt
│   │   │   │   │   ├── simple/
│   │   │   │   │   │   ├── catlsmpl.asp
│   │   │   │   │   │   ├── catlsmpl.cpp
│   │   │   │   │   │   ├── catlsmpl.def
│   │   │   │   │   │   ├── catlsmpl.dsp
│   │   │   │   │   │   ├── catlsmpl.idl
│   │   │   │   │   │   ├── catlsmpl.mak
│   │   │   │   │   │   ├── catlsmpl.rc
│   │   │   │   │   │   ├── legal.txt
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── simple.cpp
│   │   │   │   │   │   ├── simple.h
│   │   │   │   │   │   ├── smplps.def
│   │   │   │   │   │   ├── smplps.mak
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── readme.txt
│   │   │   │   ├── java/
│   │   │   │   │   ├── samples/
│   │   │   │   │   │   ├── callaspintrinsics.class
│   │   │   │   │   │   ├── callaspintrinsics.java
│   │   │   │   │   │   ├── callaspintrinsics_test.asp
│   │   │   │   │   │   ├── customerinfo.class
│   │   │   │   │   │   ├── customerinfo.java
│   │   │   │   │   │   ├── customerinfo_login.asp
│   │   │   │   │   │   ├── customerinfo_process.asp
│   │   │   │   │   │   ├── customerinfo_welcome.asp
│   │   │   │   │   │   ├── default.asp
│   │   │   │   │   │   ├── enumservervars.class
│   │   │   │   │   │   ├── enumservervars.java
│   │   │   │   │   │   ├── enumservervars_test.asp
│   │   │   │   │   │   ├── expirepage.class
│   │   │   │   │   │   ├── expirepage.java
│   │   │   │   │   │   ├── expirepage_test.asp
│   │   │   │   │   │   ├── helloworld.class
│   │   │   │   │   │   ├── helloworld.java
│   │   │   │   │   │   ├── helloworld_test.asp
│   │   │   │   │   │   ├── htmltablestream.class
│   │   │   │   │   │   ├── htmltablestream.java
│   │   │   │   │   │   ├── jdirectadsi.class
│   │   │   │   │   │   ├── jdirectadsi.java
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── regit.cmd
│   │   │   │   │   │   ├── serveradmin.class
│   │   │   │   │   │   ├── serveradmin.java
│   │   │   │   │   │   ├── serveradmin_readme.asp
│   │   │   │   │   │   ├── serveradmin_test.asp
│   │   │   │   │   │   ├── usetablestream.class
│   │   │   │   │   │   ├── usetablestream.java
│   │   │   │   │   │   ├── usetablestream_test.asp
│   │   │   │   │   │   ├── writestream.class
│   │   │   │   │   │   ├── writestream.java
│   │   │   │   │   │   └── writestream_test.asp
│   │   │   │   │   └── overview.htm
│   │   │   │   ├── scriptlet/
│   │   │   │   │   ├── dataaccessvbs.asp
│   │   │   │   │   ├── dataaccessvbs.sct
│   │   │   │   │   ├── powerjs.asp
│   │   │   │   │   ├── powerjs.sct
│   │   │   │   │   ├── powervbs.asp
│   │   │   │   │   ├── powervbs.sct
│   │   │   │   │   ├── simplejs.asp
│   │   │   │   │   ├── simplejs.sct
│   │   │   │   │   ├── simplevbs.asp
│   │   │   │   │   ├── simplevbs.sct
│   │   │   │   │   ├── svrvarenumvbs.asp
│   │   │   │   │   └── svrvarenumvbs.sct
│   │   │   │   ├── vb/
│   │   │   │   │   ├── intermediate/
│   │   │   │   │   │   ├── legal.txt
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── vb5pwr.asp
│   │   │   │   │   │   ├── vb5pwr.cls
│   │   │   │   │   │   └── vb5pwr.vbp
│   │   │   │   │   ├── simple/
│   │   │   │   │   │   ├── legal.txt
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── vb5pwr.asp
│   │   │   │   │   │   ├── vb5pwr.cls
│   │   │   │   │   │   └── vb5pwr.vbp
│   │   │   │   │   └── readme.txt
│   │   │   │   ├── iis_as_process.txt
│   │   │   │   ├── iisprocess.reg
│   │   │   │   └── iisservice.reg
│   │   │   └── isapi/
│   │   │       ├── extensions/
│   │   │       │   ├── cgiwrap/
│   │   │       │   │   ├── cgiwrap.c
│   │   │       │   │   ├── cgiwrap.dsp
│   │   │       │   │   ├── cgiwrap.dsw
│   │   │       │   │   ├── cgiwrap.htm
│   │   │       │   │   └── makefile
│   │   │       │   ├── chunk/
│   │   │       │   │   ├── cte_enc.c
│   │   │       │   │   ├── ctetest.c
│   │   │       │   │   ├── ctetest.def
│   │   │       │   │   ├── ctetest.dsp
│   │   │       │   │   ├── ctetest.dsw
│   │   │       │   │   ├── ctetest.h
│   │   │       │   │   ├── makefile
│   │   │       │   │   └── readme.txt
│   │   │       │   ├── com/
│   │   │       │   │   ├── getusername.dll
│   │   │       │   │   ├── invokobjthreads.cpp
│   │   │       │   │   ├── invokobjthreads.def
│   │   │       │   │   ├── invokobjthreads.dep
│   │   │       │   │   ├── invokobjthreads.dsp
│   │   │       │   │   ├── invokobjthreads.dsw
│   │   │       │   │   ├── invokobjthreads.mak
│   │   │       │   │   ├── isapithread.cpp
│   │   │       │   │   ├── isapithread.h
│   │   │       │   │   ├── mssccprj.scc
│   │   │       │   │   └── readme.txt
│   │   │       │   ├── formdump/
│   │   │       │   │   ├── formdump.cpp
│   │   │       │   │   ├── formdump.def
│   │   │       │   │   ├── formdump.dsp
│   │   │       │   │   ├── formdump.dsw
│   │   │       │   │   ├── formdump.htm
│   │   │       │   │   ├── formdump.mak
│   │   │       │   │   ├── html.cpp
│   │   │       │   │   ├── html.h
│   │   │       │   │   ├── keys.cpp
│   │   │       │   │   ├── keys.h
│   │   │       │   │   ├── makefile
│   │   │       │   │   └── readme.txt
│   │   │       │   ├── io/
│   │   │       │   │   ├── asyncread/
│   │   │       │   │   │   ├── areadcli.c
│   │   │       │   │   │   ├── areadcli.def
│   │   │       │   │   │   ├── areadcli.dsp
│   │   │       │   │   │   ├── areadcli.dsw
│   │   │       │   │   │   ├── makefile
│   │   │       │   │   │   └── readme.txt
│   │   │       │   │   ├── asynctrans/
│   │   │       │   │   │   ├── ftrans.c
│   │   │       │   │   │   ├── ftrans.def
│   │   │       │   │   │   ├── ftrans.dsp
│   │   │       │   │   │   ├── ftrans.dsw
│   │   │       │   │   │   ├── openf.c
│   │   │       │   │   │   ├── openf.h
│   │   │       │   │   │   └── readme.txt
│   │   │       │   │   ├── asyncwrite/
│   │   │       │   │   │   ├── fwasync.c
│   │   │       │   │   │   ├── fwasync.def
│   │   │       │   │   │   ├── fwasync.dsp
│   │   │       │   │   │   ├── fwasync.dsw
│   │   │       │   │   │   ├── openf.c
│   │   │       │   │   │   ├── openf.h
│   │   │       │   │   │   └── readme.txt
│   │   │       │   │   ├── syncread/
│   │   │       │   │   │   ├── makefile
│   │   │       │   │   │   ├── readcli.c
│   │   │       │   │   │   ├── readcli.def
│   │   │       │   │   │   ├── readcli.dsp
│   │   │       │   │   │   └── readcli.dsw
│   │   │       │   │   └── syncwrite/
│   │   │       │   │       ├── fwrite.c
│   │   │       │   │       ├── fwrite.def
│   │   │       │   │       ├── fwrite.dsp
│   │   │       │   │       ├── fwrite.dsw
│   │   │       │   │       ├── openf.c
│   │   │       │   │       ├── openf.h
│   │   │       │   │       └── readme.txt
│   │   │       │   ├── keep-alive/
│   │   │       │   │   ├── keepalive.c
│   │   │       │   │   ├── keepalive.def
│   │   │       │   │   ├── keepalive.dsp
│   │   │       │   │   ├── keepalive.dsw
│   │   │       │   │   └── makefile
│   │   │       │   ├── keepalivewiththreads/
│   │   │       │   │   ├── keepalivep.c
│   │   │       │   │   ├── keepalivep.def
│   │   │       │   │   ├── keepalivep.dsp
│   │   │       │   │   ├── keepalivep.dsw
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── readme.txt
│   │   │       │   │   ├── threadpool.c
│   │   │       │   │   └── threadpool.h
│   │   │       │   ├── redirect/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── readme.txt
│   │   │       │   │   ├── redirect.cpp
│   │   │       │   │   ├── redirect.def
│   │   │       │   │   ├── redirect.dsp
│   │   │       │   │   └── redirect.dsw
│   │   │       │   ├── servervariables/
│   │   │       │   │   ├── dumpvars.cpp
│   │   │       │   │   ├── dumpvars.def
│   │   │       │   │   ├── dumpvars.dsp
│   │   │       │   │   ├── dumpvars.dsw
│   │   │       │   │   ├── makefile
│   │   │       │   │   └── readme.txt
│   │   │       │   ├── simple/
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── run.htm
│   │   │       │   │   ├── simple.cpp
│   │   │       │   │   ├── simple.def
│   │   │       │   │   ├── simple.dsp
│   │   │       │   │   └── simple.dsw
│   │   │       │   └── workerthread/
│   │   │       │       ├── makefile
│   │   │       │       ├── workerthread.c
│   │   │       │       ├── workerthread.def
│   │   │       │       ├── workerthread.dsp
│   │   │       │       ├── workerthread.dsw
│   │   │       │       └── workerthread.mak
│   │   │       ├── filters/
│   │   │       │   ├── authfilt/
│   │   │       │   │   ├── authfilt.c
│   │   │       │   │   ├── authfilt.def
│   │   │       │   │   ├── authfilt.dsp
│   │   │       │   │   ├── authfilt.dsw
│   │   │       │   │   ├── authfilt.h
│   │   │       │   │   ├── authfilt.htm
│   │   │       │   │   ├── cache.c
│   │   │       │   │   ├── db.c
│   │   │       │   │   ├── makefile
│   │   │       │   │   └── readme.txt
│   │   │       │   ├── ckymunge/
│   │   │       │   │   ├── ckymunge.cpp
│   │   │       │   │   ├── ckymunge.def
│   │   │       │   │   ├── ckymunge.dsp
│   │   │       │   │   ├── ckymunge.dsw
│   │   │       │   │   ├── ckypch.h
│   │   │       │   │   ├── debug.cpp
│   │   │       │   │   ├── debug.h
│   │   │       │   │   ├── filter.cpp
│   │   │       │   │   ├── filter.h
│   │   │       │   │   ├── globals.h
│   │   │       │   │   ├── isapiflt.h
│   │   │       │   │   ├── keyword.cpp
│   │   │       │   │   ├── keyword.h
│   │   │       │   │   ├── makefile
│   │   │       │   │   ├── messages.mc
│   │   │       │   │   ├── notify.cpp
│   │   │       │   │   ├── notify.h
│   │   │       │   │   ├── readme.txt
│   │   │       │   │   ├── resource.h
│   │   │       │   │   ├── state.h
│   │   │       │   │   ├── token.cpp
│   │   │       │   │   ├── token.h
│   │   │       │   │   ├── trie.h
│   │   │       │   │   ├── utils.cpp
│   │   │       │   │   ├── utils.h
│   │   │       │   │   └── version.rc
│   │   │       │   └── upcase/
│   │   │       │       ├── makefile
│   │   │       │       ├── upcase.c
│   │   │       │       ├── upcase.def
│   │   │       │       ├── upcase.dsp
│   │   │       │       ├── upcase.dsw
│   │   │       │       └── upcase.htm
│   │   │       └── iis_as_process.txt
│   │   ├── scripts/
│   │   │   ├── iisapp.vbs
│   │   │   ├── iisback.vbs
│   │   │   ├── iiscnfg.vbs
│   │   │   ├── iisftp.vbs
│   │   │   ├── iisftpdr.vbs
│   │   │   ├── iisschlp.wsc
│   │   │   ├── iisvdir.vbs
│   │   │   └── iisweb.vbs
│   │   ├── sdksamp/
│   │   │   ├── admin/
│   │   │   │   ├── logenum.js
│   │   │   │   ├── logenum.vbs
│   │   │   │   ├── metaback.js
│   │   │   │   ├── metaback.vbs
│   │   │   │   ├── metabackrest.js
│   │   │   │   ├── metabackrest.vbs
│   │   │   │   ├── mkftpdir.vbs
│   │   │   │   ├── mkwebsrv.js
│   │   │   │   └── mkwebsrv.vbs
│   │   │   └── asp/
│   │   │       ├── applications/
│   │   │       │   ├── application_jscript.asp
│   │   │       │   ├── application_vbscript.asp
│   │   │       │   ├── session_jscript.asp
│   │   │       │   └── session_vbscript.asp
│   │   │       ├── components/
│   │   │       │   ├── adrot.txt
│   │   │       │   ├── adrotator_jscript.asp
│   │   │       │   ├── adrotator_vbscript.asp
│   │   │       │   ├── browsercap_jscript.asp
│   │   │       │   ├── browsercap_vbscript.asp
│   │   │       │   ├── clientcap.htm
│   │   │       │   ├── ie.gif
│   │   │       │   ├── nts_iis.gif
│   │   │       │   └── redirect.asp
│   │   │       ├── database/
│   │   │       │   ├── adddelete_jscript.asp
│   │   │       │   ├── adddelete_vbscript.asp
│   │   │       │   ├── authors.mdb
│   │   │       │   ├── limitrows_jscript.asp
│   │   │       │   ├── limitrows_vbscript.asp
│   │   │       │   ├── multiscrolling_jscript.asp
│   │   │       │   ├── multiscrolling_vbscript.asp
│   │   │       │   ├── simplequery_jscript.asp
│   │   │       │   ├── simplequery_vbscript.asp
│   │   │       │   ├── storedprocedures_jscript.asp
│   │   │       │   ├── storedprocedures_vbscript.asp
│   │   │       │   ├── update_jscript.asp
│   │   │       │   └── update_vbscript.asp
│   │   │       ├── docs/
│   │   │       │   ├── codebrws.asp
│   │   │       │   ├── colorpicker.asp
│   │   │       │   ├── libcodebrws.inc
│   │   │       │   ├── sampfram.asp
│   │   │       │   └── toolbar.asp
│   │   │       ├── interaction/
│   │   │       │   ├── clientscript_jscript.asp
│   │   │       │   ├── clientscript_vbscript.asp
│   │   │       │   ├── cookie_jscript.asp
│   │   │       │   ├── cookie_vbscript.asp
│   │   │       │   ├── expire_jscript.asp
│   │   │       │   ├── expire_vbscript.asp
│   │   │       │   ├── filelist.txt
│   │   │       │   ├── form_jscript.asp
│   │   │       │   ├── form_vbscript.asp
│   │   │       │   ├── logon_jscript.asp
│   │   │       │   ├── logon_vbscript.asp
│   │   │       │   ├── pics_jscript.asp
│   │   │       │   ├── pics_vbscript.asp
│   │   │       │   ├── populateform_jscript.asp
│   │   │       │   ├── populateform_vbscript.asp
│   │   │       │   ├── querystring_jscript.asp
│   │   │       │   ├── querystring_vbscript.asp
│   │   │       │   ├── redirect_jscript.asp
│   │   │       │   ├── redirect_vbscript.asp
│   │   │       │   ├── servervariables_jscript.asp
│   │   │       │   └── servervariables_vbscript.asp
│   │   │       ├── simple/
│   │   │       │   ├── arrays_jscript.asp
│   │   │       │   ├── arrays_vbscript.asp
│   │   │       │   ├── conditional_jscript.asp
│   │   │       │   ├── conditional_vbscript.asp
│   │   │       │   ├── functions_jscript.asp
│   │   │       │   ├── functions_vbscript.asp
│   │   │       │   ├── headerinfo.asp
│   │   │       │   ├── includes_jscript.asp
│   │   │       │   ├── includes_vbscript.asp
│   │   │       │   ├── looping_jscript.asp
│   │   │       │   ├── looping_vbscript.asp
│   │   │       │   ├── variables_jscript.asp
│   │   │       │   └── variables_vbscript.asp
│   │   │       └── transactional/
│   │   │           ├── fundtransfer_vbscript.asp
│   │   │           ├── simpletransaction_jscript.asp
│   │   │           └── simpletransaction_vbscript.asp
│   │   ├── wwwroot/
│   │   │   ├── iissamp/
│   │   │   │   └── hp/
│   │   │   │       ├── tms/
│   │   │   │       │   ├── casual/
│   │   │   │       │   │   ├── layout.css
│   │   │   │       │   │   ├── layout.inc
│   │   │   │       │   │   └── setup.inc
│   │   │   │       │   ├── gunmetal/
│   │   │   │       │   │   ├── gradient.gif
│   │   │   │       │   │   ├── layout.css
│   │   │   │       │   │   ├── layout.inc
│   │   │   │       │   │   └── setup.inc
│   │   │   │       │   ├── journal/
│   │   │   │       │   │   ├── layout.css
│   │   │   │       │   │   ├── layout.inc
│   │   │   │       │   │   ├── rip2_2.gif
│   │   │   │       │   │   ├── rip3.gif
│   │   │   │       │   │   └── setup.inc
│   │   │   │       │   ├── looseleaf/
│   │   │   │       │   │   ├── layout.css
│   │   │   │       │   │   ├── layout.inc
│   │   │   │       │   │   └── setup.inc
│   │   │   │       │   └── mechanical/
│   │   │   │       │       ├── background.gif
│   │   │   │       │       ├── bgred.gif
│   │   │   │       │       ├── dot.gif
│   │   │   │       │       ├── dotline.gif
│   │   │   │       │       ├── layout.css
│   │   │   │       │       ├── layout.inc
│   │   │   │       │       ├── setup.inc
│   │   │   │       │       └── trans.gif
│   │   │   │       ├── bullet.gif
│   │   │   │       ├── default.asp
│   │   │   │       ├── file.gif
│   │   │   │       ├── global.asa
│   │   │   │       ├── guestbk.asp
│   │   │   │       ├── myfiles.asp
│   │   │   │       ├── signbook.asp
│   │   │   │       ├── sub.inc
│   │   │   │       ├── theme.inc
│   │   │   │       └── themes.inc
│   │   │   └── nts_ntw/
│   │   │       ├── help.gif
│   │   │       ├── iisstart.asp
│   │   │       ├── localstart.asp
│   │   │       ├── mmc.gif
│   │   │       ├── pagerror.gif
│   │   │       ├── print.gif
│   │   │       ├── warning.gif
│   │   │       ├── web.gif
│   │   │       └── winxp.gif
│   │   ├── default.htm
│   │   ├── dirs
│   │   ├── extcomp.ini
│   │   ├── iisperf.pmc
│   │   ├── inetstp.hlp
│   │   └── logtemp.sql
│   ├── inc/
│   │   ├── chicago/
│   │   │   ├── isvctrl.h
│   │   │   ├── pbt.h
│   │   │   ├── svrapi.h
│   │   │   ├── win95.exp
│   │   │   └── win95.faq
│   │   ├── oplock/
│   │   │   ├── tsunami.hxx
│   │   │   └── uspud.h
│   │   ├── _ntverp.h
│   │   ├── acache.hxx
│   │   ├── apiutil.h
│   │   ├── atq.h
│   │   ├── buffer.hxx
│   │   ├── capiutil.hxx
│   │   ├── certnotf.hxx
│   │   ├── certupgr.hxx
│   │   ├── cmnull.hxx
│   │   ├── comadmii.c
│   │   ├── comrepl.h
│   │   ├── comrepl_i.c
│   │   ├── crypt32l.h
│   │   ├── datetime.hxx
│   │   ├── dbgutil.h
│   │   ├── dirmon.h
│   │   ├── dynodbc.h
│   │   ├── eventlog.hxx
│   │   ├── except.h
│   │   ├── facility.txt
│   │   ├── festrcnv.h
│   │   ├── fsconst.h
│   │   ├── ftpd.h
│   │   ├── gip.h
│   │   ├── gntlsapi.h
│   │   ├── gsvcinfo.hxx
│   │   ├── hashfn.h
│   │   ├── hashtab.hxx
│   │   ├── httphdr.hxx
│   │   ├── iadm.h
│   │   ├── iadmext.h
│   │   ├── icrypt.hxx
│   │   ├── igateway.hxx
│   │   ├── iis64.h
│   │   ├── iisadmin.hxx
│   │   ├── iisassoc.hxx
│   │   ├── iisbind.hxx
│   │   ├── iiscblob.h
│   │   ├── iiscert.hxx
│   │   ├── iiscmr.hxx
│   │   ├── iiscnfg.x
│   │   ├── iiscrmap.hxx
│   │   ├── iiscrypt.h
│   │   ├── iiscryptp.h
│   │   ├── iisctl.hxx
│   │   ├── iisendp.hxx
│   │   ├── iisext.x
│   │   ├── iisfilt.x
│   │   ├── iisinfo.h
│   │   ├── iismap.hxx
│   │   ├── iistypes.hxx
│   │   ├── iisver.h
│   │   ├── ilogobj.hxx
│   │   ├── imd.h
│   │   ├── imdp.h
│   │   ├── immd5.h
│   │   ├── inetaccs.h
│   │   ├── inetamsg.mc
│   │   ├── inetcom.h
│   │   ├── inetinfo.h
│   │   ├── inetsec.h
│   │   ├── inetsvcs.h
│   │   ├── infoimp.h
│   │   ├── infoimp.idl
│   │   ├── iperfctr.hxx
│   │   ├── irtldbg.h
│   │   ├── irtlmisc.h
│   │   ├── iscaptrc.h
│   │   ├── isplat.h
│   │   ├── isrpc.hxx
│   │   ├── issched.hxx
│   │   ├── lkrhash.h
│   │   ├── llsapi.h
│   │   ├── loadadm.hxx
│   │   ├── locks.h
│   │   ├── logconst.h
│   │   ├── logging.hxx
│   │   ├── logtype.h
│   │   ├── lonsi.hxx
│   │   ├── lstentry.h
│   │   ├── madel.hxx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── manodel.hxx
│   │   ├── mb.hxx
│   │   ├── mbs.hxx
│   │   ├── md5.h
│   │   ├── mdcommsg.h
│   │   ├── mddef.h
│   │   ├── metacach.hxx
│   │   ├── mimemap.hxx
│   │   ├── mlszau.hxx
│   │   ├── mtx.h
│   │   ├── mtxadmii.c
│   │   ├── mtxadmin.h
│   │   ├── mtxpriv.h
│   │   ├── mtxrepl.h
│   │   ├── mtxrepli.c
│   │   ├── multisz.hxx
│   │   ├── nsepname.hxx
│   │   ├── odbcconn.hxx
│   │   ├── opt_rest.h
│   │   ├── opt_time.h
│   │   ├── package.h
│   │   ├── parse.hxx
│   │   ├── perfutil.h
│   │   ├── pudebug.h
│   │   ├── pwsctrl.h
│   │   ├── pwsdata.hxx
│   │   ├── rdns.hxx
│   │   ├── readme.txt
│   │   ├── readmost.hxx
│   │   ├── refb.hxx
│   │   ├── reftrace.h
│   │   ├── replseed.hxx
│   │   ├── sharelok.h
│   │   ├── smalprox.h
│   │   ├── sources
│   │   ├── spxinfo.h
│   │   ├── srvvarid.h
│   │   ├── sslinfo.hxx
│   │   ├── stktrace.h
│   │   ├── string.hxx
│   │   ├── stringau.hxx
│   │   ├── strlog.hxx
│   │   ├── svcloc.h
│   │   ├── svmap.h
│   │   ├── tcpcons.h
│   │   ├── tcpdll.hxx
│   │   ├── tcpproc.h
│   │   ├── template.rc
│   │   ├── timer.h
│   │   ├── tracelog.h
│   │   ├── trie.h
│   │   ├── tscache.hxx
│   │   ├── tslogon.hxx
│   │   ├── tsrc.h
│   │   ├── tsres.hxx
│   │   ├── tssec.hxx
│   │   ├── tsunami.hxx
│   │   ├── tsvroot.hxx
│   │   ├── urlutil.h
│   │   ├── uspud.h
│   │   ├── w3svc.h
│   │   ├── wmrgexp.h
│   │   └── xbf.hxx
│   ├── last/
│   │   ├── iis_last_placefile.txt
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── lkrhash/
│   │   ├── inc/
│   │   │   ├── hashfn.h
│   │   │   ├── irtldbg.h
│   │   │   ├── irtlmisc.h
│   │   │   ├── klkrhash.h
│   │   │   ├── klocks.h
│   │   │   ├── lkr-hash.h
│   │   │   ├── lkrhash.h
│   │   │   ├── locks.h
│   │   │   └── lstentry.h
│   │   ├── kernel/
│   │   │   ├── kirtldbg.cpp
│   │   │   ├── klkrhash.cpp
│   │   │   ├── klkrhash.rc
│   │   │   ├── klocks.cpp
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── precomp.hxx
│   │   │   └── sources
│   │   ├── lkrdbg/
│   │   │   ├── dbglkrh.cxx
│   │   │   ├── dbglocks.cxx
│   │   │   ├── help.cxx
│   │   │   ├── lkrcust.cpp
│   │   │   ├── lkrcust.h
│   │   │   ├── lkrdbg.def
│   │   │   ├── lkrdbg.rc
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── minfan.cpp
│   │   │   ├── numset.cpp
│   │   │   ├── precomp.hxx
│   │   │   ├── readme.txt
│   │   │   ├── sources
│   │   │   ├── str-num.cpp
│   │   │   └── wordhash.cpp
│   │   ├── samples/
│   │   │   ├── hashtest/
│   │   │   │   ├── kernel/
│   │   │   │   │   ├── kmain.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   └── sources
│   │   │   │   ├── usermode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   └── sources
│   │   │   │   ├── data.zip
│   │   │   │   ├── dirs
│   │   │   │   ├── hashtest.cpp
│   │   │   │   ├── inifile.cpp
│   │   │   │   ├── inifile.h
│   │   │   │   ├── main.cpp
│   │   │   │   └── wordhash.h
│   │   │   ├── minfan/
│   │   │   │   ├── makefile
│   │   │   │   ├── minfan.cpp
│   │   │   │   ├── minfan.h
│   │   │   │   └── sources
│   │   │   ├── numset/
│   │   │   │   ├── makefile
│   │   │   │   ├── numset.cpp
│   │   │   │   ├── numset.h
│   │   │   │   └── sources
│   │   │   ├── str-num/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── str-num.cpp
│   │   │   │   └── str-num.h
│   │   │   └── dirs
│   │   ├── src/
│   │   │   ├── dllmain.cpp
│   │   │   ├── i-debug.h
│   │   │   ├── i-lkrhash.h
│   │   │   ├── i-locks.h
│   │   │   ├── irtldbg.cpp
│   │   │   ├── lkr-apply.cpp
│   │   │   ├── lkr-c-api.cpp
│   │   │   ├── lkr-inline.h
│   │   │   ├── lkr-old-iter.cpp
│   │   │   ├── lkr-stats.cpp
│   │   │   ├── lkr-stl-iter.cpp
│   │   │   ├── lkrhash.cpp
│   │   │   ├── lkrhash.def
│   │   │   ├── lkrhash.dsp
│   │   │   ├── lkrhash.rc
│   │   │   ├── locks.cpp
│   │   │   ├── makefile
│   │   │   ├── precomp.hxx
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── lkrhash.dsw
│   │   ├── mkclean.bat
│   │   ├── mkzip.bat
│   │   ├── new.txt
│   │   ├── readme.txt
│   │   └── todo.txt
│   ├── qfetools/
│   │   ├── spiisupd/
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   ├── sources
│   │   │   ├── spiisupd.cpp
│   │   │   └── spiisupd.rc
│   │   └── dirs
│   ├── setup/
│   │   ├── imh6/
│   │   │   ├── goldfiles/
│   │   │   │   ├── per/
│   │   │   │   │   ├── ara/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── br/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── chh/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── chs/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── cht/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── cs/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── da/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── el/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── es/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── fi/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── fr/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── ger/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── heb/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── hu/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── it/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── jpn/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── kor/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── nl/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── no/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── pl/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── pt/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── ru/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── sv/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   ├── tr/
│   │   │   │   │   │   └── x86fre/
│   │   │   │   │   │       └── iis.inf.gold
│   │   │   │   │   └── usa/
│   │   │   │   │       └── x86fre/
│   │   │   │   │           └── iis.inf.gold
│   │   │   │   └── pro/
│   │   │   │       ├── ara/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── br/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── chh/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── chs/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── cht/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── cs/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── da/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── el/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── es/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── fi/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── fr/
│   │   │   │       │   ├── ia64fre/
│   │   │   │       │   │   └── iis.inf.gold
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── ger/
│   │   │   │       │   ├── ia64fre/
│   │   │   │       │   │   └── iis.inf.gold
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── heb/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── hu/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── it/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── jpn/
│   │   │   │       │   ├── ia64fre/
│   │   │   │       │   │   └── iis.inf.gold
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── kor/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── nl/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── no/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── pl/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── pt/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── ru/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── sv/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       ├── tr/
│   │   │   │       │   └── x86fre/
│   │   │   │       │       └── iis.inf.gold
│   │   │   │       └── usa/
│   │   │   │           ├── ia64fre/
│   │   │   │           │   └── iis.inf.gold
│   │   │   │           └── x86fre/
│   │   │   │               └── iis.inf.gold
│   │   │   ├── chkcab.cmd
│   │   │   ├── dirmake.txt
│   │   │   ├── hardcode.lst
│   │   │   ├── header.ddf
│   │   │   ├── iisend.inx
│   │   │   ├── iisinfsp.pl
│   │   │   ├── iistop.inx
│   │   │   ├── iisv4.inf
│   │   │   ├── infutil.csv
│   │   │   ├── makecab.cmd
│   │   │   ├── makecab.lst
│   │   │   ├── makecab1.cmd
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── readme.txt
│   │   │   ├── setup.exe
│   │   │   └── sources
│   │   ├── inetmgr/
│   │   │   ├── inetmgr.ico
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── start.c
│   │   │   ├── start.def
│   │   │   └── start.rc
│   │   ├── osrc/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   └── version.rc2
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   └── version.rc2
│   │   │   ├── browsedi.cpp
│   │   │   ├── browsedi.h
│   │   │   ├── const.h
│   │   │   ├── dcomperm.cpp
│   │   │   ├── dcomperm.h
│   │   │   ├── depends.cpp
│   │   │   ├── depends.h
│   │   │   ├── dirs
│   │   │   ├── dllmain.cpp
│   │   │   ├── dllmain.h
│   │   │   ├── elem.cpp
│   │   │   ├── elem.h
│   │   │   ├── ftp.bmp
│   │   │   ├── ftp.cpp
│   │   │   ├── helper.cpp
│   │   │   ├── helper.h
│   │   │   ├── htmla.bmp
│   │   │   ├── htmla.cpp
│   │   │   ├── iis.bmp
│   │   │   ├── iis.def
│   │   │   ├── inetmgr.bmp
│   │   │   ├── initapp.cpp
│   │   │   ├── initapp.h
│   │   │   ├── ipsec.cpp
│   │   │   ├── itemlist.cpp
│   │   │   ├── itemlist.hxx
│   │   │   ├── kill.cpp
│   │   │   ├── kill.h
│   │   │   ├── log.cpp
│   │   │   ├── log.h
│   │   │   ├── lsakeys.cpp
│   │   │   ├── lsakeys.h
│   │   │   ├── massupdt.cpp
│   │   │   ├── massupdt.h
│   │   │   ├── mdacl.cpp
│   │   │   ├── mdacl.h
│   │   │   ├── mdentry.cpp
│   │   │   ├── mdentry.h
│   │   │   ├── mdkey.cpp
│   │   │   ├── mdkey.h
│   │   │   ├── ocpages.cpp
│   │   │   ├── ocpages.h
│   │   │   ├── oldcode.cpp
│   │   │   ├── other.cpp
│   │   │   ├── other.h
│   │   │   ├── product.cpp
│   │   │   ├── pws.bmp
│   │   │   ├── registry.cpp
│   │   │   ├── registry.h
│   │   │   ├── resource.h
│   │   │   ├── setpass.cpp
│   │   │   ├── setpass.h
│   │   │   ├── setup.rc
│   │   │   ├── setuputl.cpp
│   │   │   ├── setuputl.h
│   │   │   ├── setuser.cpp
│   │   │   ├── setuser.h
│   │   │   ├── shellutl.cpp
│   │   │   ├── shellutl.h
│   │   │   ├── sources.inc
│   │   │   ├── sslkeys.cpp
│   │   │   ├── sslkeys.h
│   │   │   ├── strfn.cpp
│   │   │   ├── strfn.h
│   │   │   ├── svc.cpp
│   │   │   ├── svc.h
│   │   │   ├── sysprep.cpp
│   │   │   ├── w3samp.bmp
│   │   │   ├── wolfpack.cpp
│   │   │   ├── wolfpack.h
│   │   │   ├── www.bmp
│   │   │   ├── www.cpp
│   │   │   ├── www.h
│   │   │   └── www_vdir.bmp
│   │   ├── sld/
│   │   │   ├── iis_common_pro_{2a02125b-ad8a-42b4-b19e-1d3108ab482f}.sld
│   │   │   ├── iis_common_srv_{54ada55c-9ea3-4ced-aef6-e961d3183fec}.sld
│   │   │   ├── iis_core_pro_{53deba1a-ad78-4b1f-8ea8-8201250a4eee}.sld
│   │   │   ├── iis_core_srv_{0f505ef7-2e8f-4db3-b972-ca9511c64d2e}.sld
│   │   │   ├── iis_doc_pro_{05d80a0c-be6b-4dce-bcdb-13a760a8a214}.sld
│   │   │   ├── iis_doc_srv_{4ec17154-23ca-4e8e-bfcf-e036ef044c77}.sld
│   │   │   ├── iis_ftp_pro_{6ab34927-c7d0-4b13-ac47-6ade07d7e8d7}.sld
│   │   │   ├── iis_ftp_srv_{c5eab213-5b3b-4bc8-a547-1433a34fef0a}.sld
│   │   │   ├── iis_inetmgr_pro_{24e27ff7-1d74-47b9-bb1b-20708e9adb5a}.sld
│   │   │   ├── iis_inetmgr_srv_{dfab78f8-c83e-422a-8ae3-0ba1baebe1c7}.sld
│   │   │   ├── iis_www_pro_{f4118cf3-0ee5-424e-b5ec-f2f55ef59879}.sld
│   │   │   ├── iis_www_srv_{6a25d648-bd74-4028-ae81-b8e7031859d1}.sld
│   │   │   ├── iis_www_vdir_printers_pro_{65d49b38-d9f3-42ba-a257-25f02fffdd0d}.sld
│   │   │   ├── iis_www_vdir_printers_srv_{4230e9a6-e455-4efb-b416-d22cdcb2d479}.sld
│   │   │   ├── iis_www_vdir_scripts_pro_{2e10e3e7-c64d-4350-b56b-bf8f75e83edb}.sld
│   │   │   ├── iis_www_vdir_scripts_srv_{b0490117-f090-4d0f-8e00-3447af1103b8}.sld
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── util/
│   │   │   ├── certlook/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.rc
│   │   │   │   ├── sources
│   │   │   │   ├── utils.cpp
│   │   │   │   └── utils.h
│   │   │   ├── chkpass/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── other.cpp
│   │   │   │   ├── other.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   └── sources
│   │   │   ├── copyfile/
│   │   │   │   ├── date16.exe
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── msgbox16.exe
│   │   │   │   └── sources
│   │   │   ├── dirminus/
│   │   │   │   ├── dirminus.cpp
│   │   │   │   ├── filefind.cpp
│   │   │   │   ├── filefind.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.rc
│   │   │   │   └── sources
│   │   │   ├── dllhell/
│   │   │   │   ├── depends.cpp
│   │   │   │   ├── depends.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── main.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── resource.rcv
│   │   │   │   └── sources
│   │   │   ├── flist/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── other.cpp
│   │   │   │   ├── other.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── resource.rcv
│   │   │   │   └── sources
│   │   │   ├── iismui/
│   │   │   │   ├── iismui.def
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.aps
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── resource.rcv
│   │   │   │   └── sources
│   │   │   ├── iisvdir/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.rc
│   │   │   │   └── sources
│   │   │   ├── infutil2/
│   │   │   │   ├── filefind.cpp
│   │   │   │   ├── filefind.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.rc
│   │   │   │   └── sources
│   │   │   ├── install/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── setup.ico
│   │   │   │   ├── sources
│   │   │   │   ├── start.cpp
│   │   │   │   └── start.rc
│   │   │   ├── loadlib/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.rc
│   │   │   │   └── sources
│   │   │   ├── migrate/
│   │   │   │   ├── guid.cpp
│   │   │   │   ├── guid.h
│   │   │   │   ├── helper.cpp
│   │   │   │   ├── helper.h
│   │   │   │   ├── log.cpp
│   │   │   │   ├── log.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mdkey.cpp
│   │   │   │   ├── mdkey.h
│   │   │   │   ├── miginf.cpp
│   │   │   │   ├── miginf.h
│   │   │   │   ├── migrate.cpp
│   │   │   │   ├── migrate.def
│   │   │   │   ├── migrate.rc
│   │   │   │   ├── poolmem.cpp
│   │   │   │   ├── poolmem.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rcv
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   ├── sldadd/
│   │   │   │   ├── doit.cmd
│   │   │   │   ├── iisdocpro.ini
│   │   │   │   ├── iisdocsrv.ini
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.rc
│   │   │   │   ├── sources
│   │   │   │   ├── utils.cpp
│   │   │   │   └── utils.h
│   │   │   ├── testexe/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.rc
│   │   │   │   └── sources
│   │   │   ├── uniutil/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.rc
│   │   │   │   └── sources
│   │   │   ├── verstamp/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── version.rc
│   │   │   │   └── verstamp.c
│   │   │   └── dirs
│   │   └── dirs
│   ├── staxinc/
│   │   ├── build/
│   │   │   ├── paths.inc
│   │   │   ├── placefil.txt
│   │   │   └── sources.inc
│   │   ├── export/
│   │   │   ├── abook.h
│   │   │   ├── abtype.h
│   │   │   ├── activeds.tlb
│   │   │   ├── addr821.hxx
│   │   │   ├── address.hxx
│   │   │   ├── aqadmin.idl
│   │   │   ├── aqadmtyp.h
│   │   │   ├── aqdll.h
│   │   │   ├── aqerr.mc
│   │   │   ├── aqueue.idl
│   │   │   ├── artcore.h
│   │   │   ├── binding.idl
│   │   │   ├── blockmgr.h
│   │   │   ├── cache2.h
│   │   │   ├── cache2i.h
│   │   │   ├── caterr.mc
│   │   │   ├── cintrnl.h
│   │   │   ├── cmmprops.h
│   │   │   ├── cmmsprop.h
│   │   │   ├── cmmtypes.h
│   │   │   ├── commsg.h
│   │   │   ├── cpool.h
│   │   │   ├── cpoolmac.h
│   │   │   ├── dbgtrace.h
│   │   │   ├── dbsqltyp.h
│   │   │   ├── domhash.h
│   │   │   ├── dt_ctrl.h
│   │   │   ├── evntwrap.h
│   │   │   ├── fhashex.h
│   │   │   ├── fhashex.inl
│   │   │   ├── filehc.h
│   │   │   ├── flatfile.h
│   │   │   ├── gibtype.h
│   │   │   ├── immprops.h
│   │   │   ├── imsg.idl
│   │   │   ├── imsgerr.mc
│   │   │   ├── inhtable.idl
│   │   │   ├── ipaccess.idl
│   │   │   ├── listmacr.h
│   │   │   ├── lockq.h
│   │   │   ├── lockq.inl
│   │   │   ├── mailmsg.idl
│   │   │   ├── mailmsgi.idl
│   │   │   ├── mailmsgp.idl
│   │   │   ├── mailmsgprops.h
│   │   │   ├── mapfile.h
│   │   │   ├── msgutils.h
│   │   │   ├── nntpadm.idl
│   │   │   ├── nntpapi.h
│   │   │   ├── nntpdrv.idl
│   │   │   ├── nntptype.h
│   │   │   ├── pe_disp.idl
│   │   │   ├── perfcat.h
│   │   │   ├── phatqmsg.mc
│   │   │   ├── propid.h
│   │   │   ├── propstr.h
│   │   │   ├── qbase.h
│   │   │   ├── randfail.h
│   │   │   ├── rtsrc.idl
│   │   │   ├── rw.h
│   │   │   ├── rwex.h
│   │   │   ├── rwexport.h
│   │   │   ├── rwinst.h
│   │   │   ├── rwintrnl.h
│   │   │   ├── rwnew.h
│   │   │   ├── seo.idl
│   │   │   ├── seoexports.h
│   │   │   ├── seolib.h
│   │   │   ├── seolib2.h
│   │   │   ├── signatur.h
│   │   │   ├── smtpadm.idl
│   │   │   ├── smtpdisp.idl
│   │   │   ├── smtpevent.idl
│   │   │   ├── smtpguid.h
│   │   │   ├── smtpinet.h
│   │   │   ├── smtpseo.h
│   │   │   ├── synconst.h
│   │   │   ├── thrdpl2.h
│   │   │   ├── webhlpr.h
│   │   │   └── writebuf.h
│   │   ├── _dbgdump.h
│   │   ├── abadmin.h
│   │   ├── acntdefs.h
│   │   ├── acptntfy.h
│   │   ├── acsctl.h
│   │   ├── actlapi.h
│   │   ├── actlcach.h
│   │   ├── actldb.h
│   │   ├── align.h
│   │   ├── asynccon.hxx
│   │   ├── baseobj.h
│   │   ├── basetrac.h
│   │   ├── bldver.h
│   │   ├── bldver.rc
│   │   ├── cache.h
│   │   ├── cacheapi.h
│   │   ├── cacheimp.h
│   │   ├── cacheimx.h
│   │   ├── cacheint.h
│   │   ├── cacheinx.h
│   │   ├── cachemt.h
│   │   ├── cachemti.h
│   │   ├── cachemtx.h
│   │   ├── cachex.h
│   │   ├── cdescrip.h
│   │   ├── cdns.h
│   │   ├── cdo.idl
│   │   ├── cdoconstimsg.h
│   │   ├── chat.h
│   │   ├── cldbg.h
│   │   ├── clicnct.h
│   │   ├── cliproto.h
│   │   ├── cobjid.h
│   │   ├── codepageconvert.h
│   │   ├── coffbase.txt
│   │   ├── cpsock.h
│   │   ├── crchash.h
│   │   ├── crsapi.h
│   │   ├── crsclsid.h
│   │   ├── crstypes.h
│   │   ├── crypt.h
│   │   ├── cstream.h
│   │   ├── dbcon.h
│   │   ├── dbgdumpx.h
│   │   ├── dbgfile.h
│   │   ├── dbsetup.h
│   │   ├── dbsql.h
│   │   ├── dbsqlcon.h
│   │   ├── dbsqldef.h
│   │   ├── dbsqlqry.h
│   │   ├── dbsqlutl.h
│   │   ├── denali.h
│   │   ├── densso.h
│   │   ├── denwcs.h
│   │   ├── descrypt.h
│   │   ├── dns.h
│   │   ├── dnsapi.h
│   │   ├── dnsreci.h
│   │   ├── esh.cpp
│   │   ├── esh.h
│   │   ├── exchmem.h
│   │   ├── exchmole.h
│   │   ├── exver.h
│   │   ├── fcache.h
│   │   ├── fdlhash.h
│   │   ├── fdlhash.inl
│   │   ├── fhash.h
│   │   ├── fhash.inl
│   │   ├── gibcli.hxx
│   │   ├── gibmain.cxx
│   │   ├── hashimp.h
│   │   ├── hashmap.h
│   │   ├── heapdet.h
│   │   ├── iiis.h
│   │   ├── iis3ext.h
│   │   ├── iis3filt.h
│   │   ├── inetdata.h
│   │   ├── inetsrv.mib
│   │   ├── ipaccess.hxx
│   │   ├── ipsbase.h
│   │   ├── iroleutl.h
│   │   ├── isquery.h
│   │   ├── isvcinfo.hxx
│   │   ├── lodctr.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mapctxt.h
│   │   ├── moscl.h
│   │   ├── mostpc.h
│   │   ├── msnsspi.h
│   │   ├── mtlib.h
│   │   ├── norminfo.h
│   │   ├── ntlmsspi.h
│   │   ├── packoff.h
│   │   ├── packon.h
│   │   ├── pbag.cpp
│   │   ├── pbag.h
│   │   ├── perfapi.h
│   │   ├── perferr.h
│   │   ├── perflib.h
│   │   ├── phatqcat.h
│   │   ├── pxpacket.h
│   │   ├── rc4.h
│   │   ├── refcount.inl
│   │   ├── refptr2.h
│   │   ├── reg_cbuffer.h
│   │   ├── registry.h
│   │   ├── replacl.h
│   │   ├── seoint.h
│   │   ├── servdefs.h
│   │   ├── setuplib.h
│   │   ├── simauth.h
│   │   ├── simauth2.h
│   │   ├── simssl.h
│   │   ├── simssl2.h
│   │   ├── smartptr.h
│   │   ├── smartptr.inl
│   │   ├── smi.mib
│   │   ├── smtpevents.h
│   │   ├── snprflib.h
│   │   ├── sources
│   │   ├── ssobase.h
│   │   ├── stackcpp.mak
│   │   ├── stags.h
│   │   ├── sync.hxx
│   │   ├── tcpdata.h
│   │   ├── tcpdebug.h
│   │   ├── tcpsvcs.h
│   │   ├── tfdlist.h
│   │   ├── tflist.h
│   │   ├── tflistex.h
│   │   ├── thrdpool.h
│   │   ├── tran_evntlog.h
│   │   ├── transdbg.h
│   │   ├── transmem.h
│   │   ├── tsproc.hxx
│   │   ├── tsvcinfo.hxx
│   │   ├── tunk.h
│   │   ├── unlodctr.h
│   │   ├── version.htm
│   │   ├── vroot.h
│   │   ├── wcguids.h
│   │   ├── wcsutil.h
│   │   ├── xmemwrpr.h
│   │   └── xportcon.hxx
│   ├── svcs/
│   │   ├── admex/
│   │   │   ├── cmdline/
│   │   │   │   ├── admext.cxx
│   │   │   │   ├── admext.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── interfac/
│   │   │   │   ├── admex.idl
│   │   │   │   ├── admxprox.def
│   │   │   │   ├── admxprox.rc
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── secex/
│   │   │   │   ├── admexs.def
│   │   │   │   ├── admexs.rc
│   │   │   │   ├── boot.cxx
│   │   │   │   ├── bootimp.hxx
│   │   │   │   ├── cofact.cxx
│   │   │   │   ├── comobj.cxx
│   │   │   │   ├── comobj.hxx
│   │   │   │   ├── loadadm.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── afsvcloc/
│   │   │   ├── aftest/
│   │   │   │   ├── foo
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── svc.out
│   │   │   │   └── svcdisc.c
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── svcdisc.c
│   │   │   ├── accslib.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dllinit.h
│   │   │   ├── global.h
│   │   │   ├── inetsloc.def
│   │   │   ├── inetsloc.rc
│   │   │   ├── main.hxx
│   │   │   ├── makefile
│   │   │   ├── proto.h
│   │   │   ├── reg.cxx
│   │   │   ├── reg.hxx
│   │   │   ├── sources
│   │   │   ├── svcapis.cxx
│   │   │   ├── svccli.cxx
│   │   │   ├── svccom.cxx
│   │   │   ├── svcdef.h
│   │   │   ├── svcinfo.cxx
│   │   │   ├── svcinfo.hxx
│   │   │   ├── svcloc.hxx
│   │   │   ├── svcsrv.cxx
│   │   │   ├── util.cxx
│   │   │   ├── util.hxx
│   │   │   └── utilinc.hxx
│   │   ├── cmp/
│   │   │   ├── asp/
│   │   │   │   ├── appcnfg.h
│   │   │   │   ├── applmgr.cpp
│   │   │   │   ├── applmgr.h
│   │   │   │   ├── asp.def
│   │   │   │   ├── aspdmon.cpp
│   │   │   │   ├── aspdmon.h
│   │   │   │   ├── asperror.cpp
│   │   │   │   ├── asperror.h
│   │   │   │   ├── cachemgr.cpp
│   │   │   │   ├── cachemgr.h
│   │   │   │   ├── clcert.cpp
│   │   │   │   ├── clcert.h
│   │   │   │   ├── compcol.cpp
│   │   │   │   ├── compcol.h
│   │   │   │   ├── connpt.cpp
│   │   │   │   ├── connpt.h
│   │   │   │   ├── context.cpp
│   │   │   │   ├── context.h
│   │   │   │   ├── cookies.cpp
│   │   │   │   ├── cookies.h
│   │   │   │   ├── dbgcxt.cpp
│   │   │   │   ├── dbgcxt.h
│   │   │   │   ├── dbgprop.h
│   │   │   │   ├── dbllink.cpp
│   │   │   │   ├── dbllink.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── debugger.cpp
│   │   │   │   ├── debugger.h
│   │   │   │   ├── dena0000.odl
│   │   │   │   ├── denali.cpp
│   │   │   │   ├── denali.h
│   │   │   │   ├── denali.rc
│   │   │   │   ├── denevent.c
│   │   │   │   ├── denevent.mc
│   │   │   │   ├── denguid.h
│   │   │   │   ├── denpre.cpp
│   │   │   │   ├── denpre.h
│   │   │   │   ├── denver.h
│   │   │   │   ├── dispatch.cpp
│   │   │   │   ├── dispatch.h
│   │   │   │   ├── disptch2.h
│   │   │   │   ├── error.cpp
│   │   │   │   ├── error.h
│   │   │   │   ├── eventlog.cpp
│   │   │   │   ├── eventlog.h
│   │   │   │   ├── eventlog.rc
│   │   │   │   ├── except.h
│   │   │   │   ├── exec.cpp
│   │   │   │   ├── exec.h
│   │   │   │   ├── fileapp.cpp
│   │   │   │   ├── fileapp.h
│   │   │   │   ├── ftm.cpp
│   │   │   │   ├── ftm.h
│   │   │   │   ├── gip.cpp
│   │   │   │   ├── gip.h
│   │   │   │   ├── glob.cpp
│   │   │   │   ├── glob.h
│   │   │   │   ├── hashing.cpp
│   │   │   │   ├── hashing.h
│   │   │   │   ├── hitobj.cpp
│   │   │   │   ├── hitobj.h
│   │   │   │   ├── hostinfo.h
│   │   │   │   ├── htmldump.cpp
│   │   │   │   ├── idgener.cpp
│   │   │   │   ├── idgener.h
│   │   │   │   ├── idhash.cpp
│   │   │   │   ├── idhash.h
│   │   │   │   ├── ie449.cpp
│   │   │   │   ├── ie449.h
│   │   │   │   ├── initguid.c
│   │   │   │   ├── isapireq.cpp
│   │   │   │   ├── isapireq.h
│   │   │   │   ├── largeint.h
│   │   │   │   ├── linkhash.cpp
│   │   │   │   ├── linkhash.h
│   │   │   │   ├── listmgr.h
│   │   │   │   ├── magic.h
│   │   │   │   ├── magic.xor
│   │   │   │   ├── makefile
│   │   │   │   ├── makevers.cpp
│   │   │   │   ├── memchk.cpp
│   │   │   │   ├── memchk.h
│   │   │   │   ├── memcls.cpp
│   │   │   │   ├── memcls.h
│   │   │   │   ├── mtacb.cpp
│   │   │   │   ├── mtacb.h
│   │   │   │   ├── ntsec.cpp
│   │   │   │   ├── ntsec.h
│   │   │   │   ├── perfdata.cpp
│   │   │   │   ├── perfdata.h
│   │   │   │   ├── perfdef.h
│   │   │   │   ├── randgen.cpp
│   │   │   │   ├── randgen.h
│   │   │   │   ├── reg.cpp
│   │   │   │   ├── request.cpp
│   │   │   │   ├── request.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── response.cpp
│   │   │   │   ├── response.h
│   │   │   │   ├── rfs.cpp
│   │   │   │   ├── rfs.h
│   │   │   │   ├── script.h
│   │   │   │   ├── scrpteng.h
│   │   │   │   ├── scrptmgr.cpp
│   │   │   │   ├── scrptmgr.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── server.h
│   │   │   │   ├── sessmgr.cpp
│   │   │   │   ├── sessmgr.h
│   │   │   │   ├── smhash.cpp
│   │   │   │   ├── smhash.h
│   │   │   │   ├── sources
│   │   │   │   ├── strlist.cpp
│   │   │   │   ├── strlist.h
│   │   │   │   ├── svcintfs.h
│   │   │   │   ├── template.cpp
│   │   │   │   ├── template.h
│   │   │   │   ├── templcap.h
│   │   │   │   ├── thrdgate.cpp
│   │   │   │   ├── thrdgate.h
│   │   │   │   ├── tlbcache.cpp
│   │   │   │   ├── tlbcache.h
│   │   │   │   ├── txnsup.h
│   │   │   │   ├── util.cpp
│   │   │   │   ├── util.h
│   │   │   │   ├── vecimpl.h
│   │   │   │   ├── vector.h
│   │   │   │   ├── viperint.cpp
│   │   │   │   ├── viperint.h
│   │   │   │   ├── wraptlib.h
│   │   │   │   └── xor.cpp
│   │   │   ├── asp51/
│   │   │   │   ├── appcnfg.h
│   │   │   │   ├── applmgr.cpp
│   │   │   │   ├── applmgr.h
│   │   │   │   ├── asp.def
│   │   │   │   ├── aspdmon.cpp
│   │   │   │   ├── aspdmon.h
│   │   │   │   ├── asperror.cpp
│   │   │   │   ├── asperror.h
│   │   │   │   ├── cachemgr.cpp
│   │   │   │   ├── cachemgr.h
│   │   │   │   ├── clcert.cpp
│   │   │   │   ├── clcert.h
│   │   │   │   ├── compcol.cpp
│   │   │   │   ├── compcol.h
│   │   │   │   ├── connpt.cpp
│   │   │   │   ├── connpt.h
│   │   │   │   ├── context.cpp
│   │   │   │   ├── context.h
│   │   │   │   ├── cookies.cpp
│   │   │   │   ├── cookies.h
│   │   │   │   ├── dbgcxt.cpp
│   │   │   │   ├── dbgcxt.h
│   │   │   │   ├── dbgprop.h
│   │   │   │   ├── dbllink.cpp
│   │   │   │   ├── dbllink.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── debugger.cpp
│   │   │   │   ├── debugger.h
│   │   │   │   ├── dena0000.odl
│   │   │   │   ├── denali.cpp
│   │   │   │   ├── denali.h
│   │   │   │   ├── denali.rc
│   │   │   │   ├── denevent.c
│   │   │   │   ├── denevent.mc
│   │   │   │   ├── denguid.h
│   │   │   │   ├── denpre.cpp
│   │   │   │   ├── denpre.h
│   │   │   │   ├── denver.h
│   │   │   │   ├── dispatch.cpp
│   │   │   │   ├── dispatch.h
│   │   │   │   ├── disptch2.h
│   │   │   │   ├── error.cpp
│   │   │   │   ├── error.h
│   │   │   │   ├── eventlog.cpp
│   │   │   │   ├── eventlog.h
│   │   │   │   ├── eventlog.rc
│   │   │   │   ├── except.h
│   │   │   │   ├── exec.cpp
│   │   │   │   ├── exec.h
│   │   │   │   ├── fileapp.cpp
│   │   │   │   ├── fileapp.h
│   │   │   │   ├── ftm.cpp
│   │   │   │   ├── ftm.h
│   │   │   │   ├── gip.cpp
│   │   │   │   ├── gip.h
│   │   │   │   ├── glob.cpp
│   │   │   │   ├── glob.h
│   │   │   │   ├── hashing.cpp
│   │   │   │   ├── hashing.h
│   │   │   │   ├── hitobj.cpp
│   │   │   │   ├── hitobj.h
│   │   │   │   ├── hostinfo.h
│   │   │   │   ├── htmldump.cpp
│   │   │   │   ├── idgener.cpp
│   │   │   │   ├── idgener.h
│   │   │   │   ├── idhash.cpp
│   │   │   │   ├── idhash.h
│   │   │   │   ├── ie449.cpp
│   │   │   │   ├── ie449.h
│   │   │   │   ├── initguid.c
│   │   │   │   ├── isapireq.cpp
│   │   │   │   ├── isapireq.h
│   │   │   │   ├── largeint.h
│   │   │   │   ├── linkhash.cpp
│   │   │   │   ├── linkhash.h
│   │   │   │   ├── listmgr.h
│   │   │   │   ├── magic.h
│   │   │   │   ├── magic.xor
│   │   │   │   ├── makefile
│   │   │   │   ├── makevers.cpp
│   │   │   │   ├── memchk.cpp
│   │   │   │   ├── memchk.h
│   │   │   │   ├── memcls.cpp
│   │   │   │   ├── memcls.h
│   │   │   │   ├── mtacb.cpp
│   │   │   │   ├── mtacb.h
│   │   │   │   ├── ntsec.cpp
│   │   │   │   ├── ntsec.h
│   │   │   │   ├── perfdata.cpp
│   │   │   │   ├── perfdata.h
│   │   │   │   ├── perfdef.h
│   │   │   │   ├── randgen.cpp
│   │   │   │   ├── randgen.h
│   │   │   │   ├── reg.cpp
│   │   │   │   ├── request.cpp
│   │   │   │   ├── request.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── response.cpp
│   │   │   │   ├── response.h
│   │   │   │   ├── rfs.cpp
│   │   │   │   ├── rfs.h
│   │   │   │   ├── script.h
│   │   │   │   ├── scrpteng.h
│   │   │   │   ├── scrptmgr.cpp
│   │   │   │   ├── scrptmgr.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── server.h
│   │   │   │   ├── sessmgr.cpp
│   │   │   │   ├── sessmgr.h
│   │   │   │   ├── smhash.cpp
│   │   │   │   ├── smhash.h
│   │   │   │   ├── sources
│   │   │   │   ├── strlist.cpp
│   │   │   │   ├── strlist.h
│   │   │   │   ├── svcintfs.h
│   │   │   │   ├── template.cpp
│   │   │   │   ├── template.h
│   │   │   │   ├── templcap.h
│   │   │   │   ├── thrdgate.cpp
│   │   │   │   ├── thrdgate.h
│   │   │   │   ├── tlbcache.cpp
│   │   │   │   ├── tlbcache.h
│   │   │   │   ├── txnsupp.cpp
│   │   │   │   ├── txnsupp.h
│   │   │   │   ├── util.cpp
│   │   │   │   ├── util.h
│   │   │   │   ├── vecimpl.h
│   │   │   │   ├── vector.h
│   │   │   │   ├── viperint.cpp
│   │   │   │   ├── viperint.h
│   │   │   │   ├── wraptlib.h
│   │   │   │   └── xor.cpp
│   │   │   ├── aspcmp/
│   │   │   │   ├── adrot/
│   │   │   │   │   ├── addesc.cpp
│   │   │   │   │   ├── addesc.h
│   │   │   │   │   ├── adfile.cpp
│   │   │   │   │   ├── adfile.h
│   │   │   │   │   ├── adrot.cpp
│   │   │   │   │   ├── adrot.def
│   │   │   │   │   ├── adrot.idl
│   │   │   │   │   ├── adrot.rc
│   │   │   │   │   ├── adrot.rgs
│   │   │   │   │   ├── context.cpp
│   │   │   │   │   ├── finstrm.cpp
│   │   │   │   │   ├── instrm.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   ├── monitor.cpp
│   │   │   │   │   ├── mystring.cpp
│   │   │   │   │   ├── outstrm.cpp
│   │   │   │   │   ├── rdwrt.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rotobj.cpp
│   │   │   │   │   ├── rotobj.h
│   │   │   │   │   ├── sinstrm.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── soutstrm.cpp
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── browser/
│   │   │   │   │   ├── browcap.cpp
│   │   │   │   │   ├── browcap.h
│   │   │   │   │   ├── browcap.rgs
│   │   │   │   │   ├── browscap.def
│   │   │   │   │   ├── browscap.ini
│   │   │   │   │   ├── brwcap.cpp
│   │   │   │   │   ├── brwcap.idl
│   │   │   │   │   ├── brwcap.rc
│   │   │   │   │   ├── capmap.cpp
│   │   │   │   │   ├── capmap.h
│   │   │   │   │   ├── context.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   ├── monitor.cpp
│   │   │   │   │   ├── mystring.cpp
│   │   │   │   │   ├── rdwrt.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── controt/
│   │   │   │   │   ├── context.cpp
│   │   │   │   │   ├── controt.cpp
│   │   │   │   │   ├── controt.def
│   │   │   │   │   ├── controt.idl
│   │   │   │   │   ├── controt.rc
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   ├── monitor.cpp
│   │   │   │   │   ├── mystring.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rotobj.cpp
│   │   │   │   │   ├── rotobj.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── version.rc2
│   │   │   │   ├── nextlink/
│   │   │   │   │   ├── context.cpp
│   │   │   │   │   ├── finstrm.cpp
│   │   │   │   │   ├── instrm.cpp
│   │   │   │   │   ├── link.cpp
│   │   │   │   │   ├── link.h
│   │   │   │   │   ├── linkfile.cpp
│   │   │   │   │   ├── linkfile.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   ├── monitor.cpp
│   │   │   │   │   ├── mystring.cpp
│   │   │   │   │   ├── nextlink.cpp
│   │   │   │   │   ├── nextlink.def
│   │   │   │   │   ├── nextlink.h
│   │   │   │   │   ├── nextlink.rgs
│   │   │   │   │   ├── nxtlnk.cpp
│   │   │   │   │   ├── nxtlnk.idl
│   │   │   │   │   ├── nxtlnk.rc
│   │   │   │   │   ├── outstrm.cpp
│   │   │   │   │   ├── rdwrt.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sinstrm.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── soutstrm.cpp
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── pagecnt/
│   │   │   │   │   ├── ccm.cpp
│   │   │   │   │   ├── ccm.h
│   │   │   │   │   ├── context.cpp
│   │   │   │   │   ├── critsec.h
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   ├── monitor.cpp
│   │   │   │   │   ├── mystring.cpp
│   │   │   │   │   ├── page.cpp
│   │   │   │   │   ├── page.h
│   │   │   │   │   ├── pagecnt.def
│   │   │   │   │   ├── pgcnt.cpp
│   │   │   │   │   ├── pgcnt.idl
│   │   │   │   │   ├── pgcnt.rc
│   │   │   │   │   ├── pgcntobj.cpp
│   │   │   │   │   ├── pgcntobj.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── version.rc2
│   │   │   │   ├── permchk/
│   │   │   │   │   ├── chkobj.cpp
│   │   │   │   │   ├── chkobj.h
│   │   │   │   │   ├── context.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   ├── permchk.cpp
│   │   │   │   │   ├── permchk.def
│   │   │   │   │   ├── permchk.idl
│   │   │   │   │   ├── permchk.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   ├── util.h
│   │   │   │   │   └── version.rc2
│   │   │   │   ├── shared/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── context.h
│   │   │   │   │   │   ├── finstrm.h
│   │   │   │   │   │   ├── instrm.h
│   │   │   │   │   │   ├── lock.h
│   │   │   │   │   │   ├── monitor.h
│   │   │   │   │   │   ├── mydebug.h
│   │   │   │   │   │   ├── mystring.h
│   │   │   │   │   │   ├── myvector.h
│   │   │   │   │   │   ├── outstrm.h
│   │   │   │   │   │   ├── rdwrt.h
│   │   │   │   │   │   ├── refcount.h
│   │   │   │   │   │   ├── refptr.h
│   │   │   │   │   │   ├── sinstrm.h
│   │   │   │   │   │   ├── soutstrm.h
│   │   │   │   │   │   └── strmap.h
│   │   │   │   │   └── src/
│   │   │   │   │       ├── context.cpp
│   │   │   │   │       ├── finstrm.cpp
│   │   │   │   │       ├── instrm.cpp
│   │   │   │   │       ├── mem.cpp
│   │   │   │   │       ├── monitor.cpp
│   │   │   │   │       ├── mystring.cpp
│   │   │   │   │       ├── outstrm.cpp
│   │   │   │   │       ├── rdwrt.cpp
│   │   │   │   │       ├── sinstrm.cpp
│   │   │   │   │       └── soutstrm.cpp
│   │   │   │   ├── tracing/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── trace.cpp
│   │   │   │   │   ├── trace.h
│   │   │   │   │   ├── trace.rgs
│   │   │   │   │   ├── tracing.cpp
│   │   │   │   │   ├── tracing.def
│   │   │   │   │   ├── tracing.idl
│   │   │   │   │   └── tracing.rc
│   │   │   │   └── dirs
│   │   │   ├── aspidl/
│   │   │   │   ├── asp.idl
│   │   │   │   ├── asptxn.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── asptxn/
│   │   │   │   ├── asptxn.cpp
│   │   │   │   ├── asptxn.def
│   │   │   │   ├── asptxn.rc
│   │   │   │   ├── asptxn.rgs
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── txnobj.cpp
│   │   │   │   ├── txnobj.h
│   │   │   │   ├── txnscrpt.idl
│   │   │   │   └── version.rc2
│   │   │   ├── checkin/
│   │   │   │   ├── gsmoke/
│   │   │   │   │   ├── global.asa
│   │   │   │   │   ├── gsmoke.txt
│   │   │   │   │   ├── sapp1.asp
│   │   │   │   │   ├── sobjtag.asp
│   │   │   │   │   ├── sobjtag2.asp
│   │   │   │   │   └── ssess3.asp
│   │   │   │   ├── smoke/
│   │   │   │   │   ├── adosel.asp
│   │   │   │   │   ├── adosmall.asp
│   │   │   │   │   ├── adoupd.asp
│   │   │   │   │   ├── adrot.txt
│   │   │   │   │   ├── adrot2.txt
│   │   │   │   │   ├── browscap.ini
│   │   │   │   │   ├── getme.htm
│   │   │   │   │   ├── nextlink.txt
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sadrot.asp
│   │   │   │   │   ├── sapp2.asp
│   │   │   │   │   ├── sbrcap.asp
│   │   │   │   │   ├── sbuffer.asp
│   │   │   │   │   ├── scollect.asp
│   │   │   │   │   ├── scookie.asp
│   │   │   │   │   ├── sectest.asp
│   │   │   │   │   ├── send.asp
│   │   │   │   │   ├── sform.asp
│   │   │   │   │   ├── shead.asp
│   │   │   │   │   ├── shelloa.asp
│   │   │   │   │   ├── shelloh.asp
│   │   │   │   │   ├── sinclude.asp
│   │   │   │   │   ├── smoke.txt
│   │   │   │   │   ├── snlink.asp
│   │   │   │   │   ├── squery.asp
│   │   │   │   │   ├── sredirec.asp
│   │   │   │   │   ├── sreqhead.asp
│   │   │   │   │   ├── sresphed.asp
│   │   │   │   │   ├── srespons.asp
│   │   │   │   │   ├── ssess1.asp
│   │   │   │   │   ├── ssess2.asp
│   │   │   │   │   ├── ssess4.asp
│   │   │   │   │   ├── ssess5.asp
│   │   │   │   │   ├── surlhtml.asp
│   │   │   │   │   ├── svb2java.asp
│   │   │   │   │   ├── t1.asp
│   │   │   │   │   └── t1.htm
│   │   │   │   ├── checkin.txt
│   │   │   │   ├── d2smoke.bat
│   │   │   │   ├── denclnt.bat
│   │   │   │   ├── denver.exe
│   │   │   │   ├── dosmoke.bat
│   │   │   │   ├── pass.bat
│   │   │   │   ├── scr.txt
│   │   │   │   ├── smoke.bat
│   │   │   │   └── smoke.txt
│   │   │   ├── devsmpl/
│   │   │   │   ├── controt/
│   │   │   │   │   ├── samples/
│   │   │   │   │   │   ├── controt.htm
│   │   │   │   │   │   ├── cr-proof.asp
│   │   │   │   │   │   ├── fortunes.asp
│   │   │   │   │   │   ├── fortunes.txt
│   │   │   │   │   │   ├── global.asa
│   │   │   │   │   │   ├── newdata.txt
│   │   │   │   │   │   ├── techsupp.asp
│   │   │   │   │   │   ├── techsupp.txt
│   │   │   │   │   │   └── ufortune.txt
│   │   │   │   │   ├── controt.cpp
│   │   │   │   │   ├── controt.def
│   │   │   │   │   ├── controt.dsp
│   │   │   │   │   ├── controt.dsw
│   │   │   │   │   ├── controt.idl
│   │   │   │   │   ├── controt.rc
│   │   │   │   │   ├── contrtps.def
│   │   │   │   │   ├── contrtps.mak
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── legal.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.irs
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rotobj.cpp
│   │   │   │   │   ├── rotobj.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── version.rc2
│   │   │   │   ├── pagecnt/
│   │   │   │   │   ├── samples/
│   │   │   │   │   │   └── pagecnt.asp
│   │   │   │   │   ├── ccm.cpp
│   │   │   │   │   ├── ccm.h
│   │   │   │   │   ├── critsec.h
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── legal.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.irs
│   │   │   │   │   ├── page.cpp
│   │   │   │   │   ├── page.h
│   │   │   │   │   ├── pagecnt.def
│   │   │   │   │   ├── pagecnt.dsp
│   │   │   │   │   ├── pagecnt.dsw
│   │   │   │   │   ├── pgcnt.cpp
│   │   │   │   │   ├── pgcnt.idl
│   │   │   │   │   ├── pgcnt.rc
│   │   │   │   │   ├── pgcntobj.cpp
│   │   │   │   │   ├── pgcntobj.h
│   │   │   │   │   ├── pgcntps.def
│   │   │   │   │   ├── pgcntps.mak
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── version.rc2
│   │   │   │   ├── permchk/
│   │   │   │   │   ├── docs/
│   │   │   │   │   │   └── permchk.doc
│   │   │   │   │   ├── samples/
│   │   │   │   │   │   ├── a.htm
│   │   │   │   │   │   ├── b.txt
│   │   │   │   │   │   ├── c.doc
│   │   │   │   │   │   └── permchk.asp
│   │   │   │   │   ├── chkobj.cpp
│   │   │   │   │   ├── chkobj.h
│   │   │   │   │   ├── legal.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.old
│   │   │   │   │   ├── permchk.cpp
│   │   │   │   │   ├── permchk.def
│   │   │   │   │   ├── permchk.idl
│   │   │   │   │   ├── permchk.rc
│   │   │   │   │   ├── prmchkps.def
│   │   │   │   │   ├── prmchkps.mak
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   ├── util.h
│   │   │   │   │   └── version.rc2
│   │   │   │   └── dirs
│   │   │   ├── doc/
│   │   │   │   ├── accdevgd.doc
│   │   │   │   ├── denver.doc
│   │   │   │   ├── devguide.doc
│   │   │   │   ├── howtobld.txt
│   │   │   │   ├── html.hlp
│   │   │   │   ├── httpext2.doc
│   │   │   │   ├── httpext2.fts
│   │   │   │   ├── httpext2.hlp
│   │   │   │   ├── hungar.doc
│   │   │   │   ├── hungstd.doc
│   │   │   │   └── tmpltex.doc
│   │   │   ├── easp/
│   │   │   │   ├── cmd/
│   │   │   │   │   └── src/
│   │   │   │   │       ├── easp.mak
│   │   │   │   │       ├── easp.mdp
│   │   │   │   │       ├── easp.rc
│   │   │   │   │       ├── easpmain.cpp
│   │   │   │   │       └── resource.h
│   │   │   │   ├── comp/
│   │   │   │   │   └── src/
│   │   │   │   │       ├── compobj.cpp
│   │   │   │   │       ├── compobj.h
│   │   │   │   │       ├── easpc_ps.def
│   │   │   │   │       ├── easpc_ps.mak
│   │   │   │   │       ├── easpcomp.cpp
│   │   │   │   │       ├── easpcomp.def
│   │   │   │   │       ├── easpcomp.idl
│   │   │   │   │       ├── easpcomp.mak
│   │   │   │   │       ├── easpcomp.mdp
│   │   │   │   │       ├── easpcomp.rc
│   │   │   │   │       ├── resource.h
│   │   │   │   │       ├── stdafx.cpp
│   │   │   │   │       └── stdafx.h
│   │   │   │   ├── doc/
│   │   │   │   │   └── easp.doc
│   │   │   │   └── readme.txt
│   │   │   ├── makevers/
│   │   │   │   ├── makefile
│   │   │   │   ├── makevers.cpp
│   │   │   │   └── sources
│   │   │   ├── mco/
│   │   │   │   ├── counters/
│   │   │   │   │   ├── countctl.cpp
│   │   │   │   │   ├── countctl.h
│   │   │   │   │   ├── countctl.rgs
│   │   │   │   │   ├── counter.cpp
│   │   │   │   │   ├── counter.idl
│   │   │   │   │   ├── counter.rc
│   │   │   │   │   ├── counters.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── myinfo/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── myinfctl.cpp
│   │   │   │   │   ├── myinfctl.h
│   │   │   │   │   ├── myinfctl.rgs
│   │   │   │   │   ├── myinfo.cpp
│   │   │   │   │   ├── myinfo.def
│   │   │   │   │   ├── myinfo.idl
│   │   │   │   │   ├── myinfo.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── simplstr.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── wcnode.cpp
│   │   │   │   │   ├── wcnode.h
│   │   │   │   │   ├── wcparser.cpp
│   │   │   │   │   ├── wcparser.h
│   │   │   │   │   └── wdparser.cpp
│   │   │   │   ├── status/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── statctl.cpp
│   │   │   │   │   ├── statctl.h
│   │   │   │   │   ├── statctl.rgs
│   │   │   │   │   ├── status.cpp
│   │   │   │   │   ├── status.def
│   │   │   │   │   ├── status.idl
│   │   │   │   │   ├── status.rc
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── tools/
│   │   │   │   │   ├── ascrsite.cpp
│   │   │   │   │   ├── ascrsite.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── simplstr.cpp
│   │   │   │   │   ├── simplstr.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── tools.cpp
│   │   │   │   │   ├── tools.def
│   │   │   │   │   ├── tools.idl
│   │   │   │   │   ├── tools.rc
│   │   │   │   │   ├── toolsctl.cpp
│   │   │   │   │   ├── toolsctl.h
│   │   │   │   │   ├── toolsctl.rgs
│   │   │   │   │   ├── toolscxt.cpp
│   │   │   │   │   └── toolscxt.h
│   │   │   │   └── dirs
│   │   │   ├── misc/
│   │   │   │   ├── bsrchtst.cxx
│   │   │   │   ├── denaliro.rdq
│   │   │   │   ├── denextrw.rdq
│   │   │   │   └── vectest.cxx
│   │   │   ├── perfmon/
│   │   │   │   ├── aspperf.def
│   │   │   │   ├── axctrnm.h
│   │   │   │   ├── axperf.cpp
│   │   │   │   ├── axperf.ini
│   │   │   │   ├── axperf.rc
│   │   │   │   ├── axpfdata.cpp
│   │   │   │   ├── axpfdata.h
│   │   │   │   ├── denpre.h
│   │   │   │   ├── denver.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── sso/
│   │   │   │   ├── adrot/
│   │   │   │   │   ├── adrot.cpp
│   │   │   │   │   ├── adrot.def
│   │   │   │   │   ├── adrot.h
│   │   │   │   │   ├── adrot.rc
│   │   │   │   │   ├── adrtperf.ini
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── browser/
│   │   │   │   │   ├── browscap.def
│   │   │   │   │   ├── browscap.ini
│   │   │   │   │   ├── browser.cpp
│   │   │   │   │   ├── browser.h
│   │   │   │   │   ├── browser.ini
│   │   │   │   │   ├── browser.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── nextlink/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nextlink.cpp
│   │   │   │   │   ├── nextlink.def
│   │   │   │   │   ├── nextlink.h
│   │   │   │   │   ├── nextlink.rc
│   │   │   │   │   ├── nextperf.ini
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── ssobase/
│   │   │   │   │   ├── bldver.h
│   │   │   │   │   ├── bldver.rc
│   │   │   │   │   ├── denpre.h
│   │   │   │   │   ├── genhash.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── osinfo.h
│   │   │   │   │   ├── sockets.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ssobase.cpp
│   │   │   │   │   ├── ssobase.h
│   │   │   │   │   ├── ssoperf.cpp
│   │   │   │   │   ├── ssoperf.h
│   │   │   │   │   ├── ssoperf.ini
│   │   │   │   │   ├── ssosampl.def
│   │   │   │   │   ├── wcguids.h
│   │   │   │   │   ├── wcsdbg.cpp
│   │   │   │   │   ├── wcsole.cpp
│   │   │   │   │   ├── wcsutil.cpp
│   │   │   │   │   └── wcsutil.h
│   │   │   │   └── dirs
│   │   │   ├── tools/
│   │   │   │   ├── bat/
│   │   │   │   │   ├── aspini.txt
│   │   │   │   │   ├── clean.bat
│   │   │   │   │   ├── getvbs.vbs
│   │   │   │   │   ├── inst.bat
│   │   │   │   │   └── install.cmd
│   │   │   │   └── src/
│   │   │   │       ├── ismoke/
│   │   │   │       │   ├── res/
│   │   │   │       │   │   ├── ismoke.ico
│   │   │   │       │   │   └── ismoke.rc2
│   │   │   │       │   ├── httpext.h
│   │   │   │       │   ├── ismkdlg.cpp
│   │   │   │       │   ├── ismkdlg.h
│   │   │   │       │   ├── ismoke.aps
│   │   │   │       │   ├── ismoke.clw
│   │   │   │       │   ├── ismoke.cpp
│   │   │   │       │   ├── ismoke.h
│   │   │   │       │   ├── ismoke.rc
│   │   │   │       │   ├── readme.txt
│   │   │   │       │   ├── resource.h
│   │   │   │       │   ├── stdafx.cpp
│   │   │   │       │   ├── stdafx.h
│   │   │   │       │   └── wininet.h
│   │   │   │       └── regset.cpp
│   │   │   ├── webdav/
│   │   │   │   ├── _cnvt/
│   │   │   │   │   ├── base64.cpp
│   │   │   │   │   ├── cnvt.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── _crc/
│   │   │   │   │   ├── calcrc.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── _davprs/
│   │   │   │   │   ├── _davprs.cpp
│   │   │   │   │   ├── _davprs.h
│   │   │   │   │   ├── appmain.cpp
│   │   │   │   │   ├── body.cpp
│   │   │   │   │   ├── content.cpp
│   │   │   │   │   ├── content.h
│   │   │   │   │   ├── custerr.cpp
│   │   │   │   │   ├── custerr.h
│   │   │   │   │   ├── davcom.cpp
│   │   │   │   │   ├── davmb.cpp
│   │   │   │   │   ├── ecb.cpp
│   │   │   │   │   ├── emitting.cpp
│   │   │   │   │   ├── evtlog.h
│   │   │   │   │   ├── header.cpp
│   │   │   │   │   ├── header.h
│   │   │   │   │   ├── htmlmap.cpp
│   │   │   │   │   ├── if.cpp
│   │   │   │   │   ├── instdata.cpp
│   │   │   │   │   ├── instdata.h
│   │   │   │   │   ├── langtocpid.cpp
│   │   │   │   │   ├── lockmeta.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── method.cpp
│   │   │   │   │   ├── methutil.cpp
│   │   │   │   │   ├── perfctrs.cpp
│   │   │   │   │   ├── request.cpp
│   │   │   │   │   ├── response.cpp
│   │   │   │   │   ├── scrptmps.cpp
│   │   │   │   │   ├── security.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sz.cpp
│   │   │   │   │   ├── szsrc.cpp
│   │   │   │   │   ├── traces.cpp
│   │   │   │   │   ├── traces.h
│   │   │   │   │   └── url.cpp
│   │   │   │   ├── _dbg/
│   │   │   │   │   ├── caldbg.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vmem.c
│   │   │   │   ├── _evntlog/
│   │   │   │   │   ├── _evntlog.cpp
│   │   │   │   │   ├── _evntlog.h
│   │   │   │   │   ├── evntlog.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── _except/
│   │   │   │   │   ├── _except.cpp
│   │   │   │   │   ├── _except.h
│   │   │   │   │   ├── except.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── _exo/
│   │   │   │   │   ├── exo.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nonimpl.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── _idlethd/
│   │   │   │   │   ├── idlethrd.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── _langid/
│   │   │   │   │   ├── langid.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── _locks/
│   │   │   │   │   ├── _locks.cpp
│   │   │   │   │   ├── _locks.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── statetok.cpp
│   │   │   │   ├── _pclib/
│   │   │   │   │   ├── _pclib.cpp
│   │   │   │   │   ├── _pclib.h
│   │   │   │   │   ├── ctripc.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pclibdef.cpp
│   │   │   │   │   ├── pclibmc.mc
│   │   │   │   │   ├── pclibmon.cpp
│   │   │   │   │   ├── perfutil.cpp
│   │   │   │   │   ├── perfutil.h
│   │   │   │   │   └── sources
│   │   │   │   ├── _pipeline/
│   │   │   │   │   ├── _pipeline.cpp
│   │   │   │   │   ├── _pipeline.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pipeline.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── _rgiter/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rgiter.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── _shlkcache/
│   │   │   │   │   ├── _shlkcache.cpp
│   │   │   │   │   ├── _shlkcache.h
│   │   │   │   │   ├── initobj.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── shlkcache.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── _shmem/
│   │   │   │   │   ├── _rdwrlck.h
│   │   │   │   │   ├── _shmem.cpp
│   │   │   │   │   ├── _shmem.h
│   │   │   │   │   ├── _smblckh.h
│   │   │   │   │   ├── _smheap.h
│   │   │   │   │   ├── _smqutil.h
│   │   │   │   │   ├── _smseg.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rdwrlock.cpp
│   │   │   │   │   ├── smblockh.cpp
│   │   │   │   │   ├── smheap.cpp
│   │   │   │   │   ├── smqutil.cpp
│   │   │   │   │   ├── smseg.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── _synchro/
│   │   │   │   │   ├── _synchro.cpp
│   │   │   │   │   ├── _synchro.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── synchro.cpp
│   │   │   │   ├── _thrdpl/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── thrdpool.cpp
│   │   │   │   ├── _vroot/
│   │   │   │   │   ├── _vroot.cpp
│   │   │   │   │   ├── _vroot.h
│   │   │   │   │   ├── cvroot.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vrenum.cpp
│   │   │   │   ├── _xml/
│   │   │   │   │   ├── _xml.cpp
│   │   │   │   │   ├── _xml.h
│   │   │   │   │   ├── chartype.cpp
│   │   │   │   │   ├── chartype.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── var.cpp
│   │   │   │   │   ├── xatom.cpp
│   │   │   │   │   ├── xemit.cpp
│   │   │   │   │   ├── xfind.cpp
│   │   │   │   │   ├── xlock.cpp
│   │   │   │   │   ├── xmlparser_i.c
│   │   │   │   │   ├── xout.cpp
│   │   │   │   │   ├── xpatch.cpp
│   │   │   │   │   └── xsearch.cpp
│   │   │   │   ├── _xmllib/
│   │   │   │   │   ├── _xmllib.cpp
│   │   │   │   │   ├── _xmllib.h
│   │   │   │   │   ├── atomcache.cpp
│   │   │   │   │   ├── base64.cpp
│   │   │   │   │   ├── cnvt.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── xemit2.cpp
│   │   │   │   │   ├── xnode.cpp
│   │   │   │   │   └── xprs.cpp
│   │   │   │   ├── davcdata/
│   │   │   │   │   ├── _davcdata.cpp
│   │   │   │   │   ├── _davcdata.h
│   │   │   │   │   ├── davcdata.cpp
│   │   │   │   │   ├── davcdata.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── httpext/
│   │   │   │   │   ├── _davfs.cpp
│   │   │   │   │   ├── _davfs.h
│   │   │   │   │   ├── _diriter.h
│   │   │   │   │   ├── _fsimpl.h
│   │   │   │   │   ├── _fslock.h
│   │   │   │   │   ├── _fsmeta.h
│   │   │   │   │   ├── _fsmvcpy.h
│   │   │   │   │   ├── _fsri.h
│   │   │   │   │   ├── _fssrch.h
│   │   │   │   │   ├── _fsutil.h
│   │   │   │   │   ├── _shlkmgr.h
│   │   │   │   │   ├── _sof.h
│   │   │   │   │   ├── _voltype.h
│   │   │   │   │   ├── crtfile.cpp
│   │   │   │   │   ├── davprsmc.mc
│   │   │   │   │   ├── davutil.cpp
│   │   │   │   │   ├── diriter.cpp
│   │   │   │   │   ├── entry.cpp
│   │   │   │   │   ├── fsbase.cpp
│   │   │   │   │   ├── fsetag.cpp
│   │   │   │   │   ├── fsget.cpp
│   │   │   │   │   ├── fsguid.c
│   │   │   │   │   ├── fslnkfx.cpp
│   │   │   │   │   ├── fslock.cpp
│   │   │   │   │   ├── fsmeta.cpp
│   │   │   │   │   ├── fsmvcpy.cpp
│   │   │   │   │   ├── fsnoimpl.cpp
│   │   │   │   │   ├── fsput.cpp
│   │   │   │   │   ├── fssearch.cpp
│   │   │   │   │   ├── fsutil.cpp
│   │   │   │   │   ├── httpext.def
│   │   │   │   │   ├── httpext.rc
│   │   │   │   │   ├── lockutil.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   ├── shlkmgr.cpp
│   │   │   │   │   ├── sof.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── statcode.s
│   │   │   │   │   ├── traces.cpp
│   │   │   │   │   ├── traces.h
│   │   │   │   │   ├── urlmap.cpp
│   │   │   │   │   └── voltype.cpp
│   │   │   │   ├── inc/
│   │   │   │   │   ├── ex/
│   │   │   │   │   │   ├── astream.h
│   │   │   │   │   │   ├── atomcache.h
│   │   │   │   │   │   ├── autoptr.h
│   │   │   │   │   │   ├── buffer.h
│   │   │   │   │   │   ├── calcom.h
│   │   │   │   │   │   ├── cnvt.h
│   │   │   │   │   │   ├── exmem.h
│   │   │   │   │   │   ├── gencache.h
│   │   │   │   │   │   ├── hdriter.h
│   │   │   │   │   │   ├── idlethrd.h
│   │   │   │   │   │   ├── nmspc.h
│   │   │   │   │   │   ├── oldhack.h
│   │   │   │   │   │   ├── refcnt.h
│   │   │   │   │   │   ├── refhandle.h
│   │   │   │   │   │   ├── reg.h
│   │   │   │   │   │   ├── rgiter.h
│   │   │   │   │   │   ├── stackbuf.h
│   │   │   │   │   │   ├── synchro.h
│   │   │   │   │   │   ├── sz.h
│   │   │   │   │   │   ├── xemit.h
│   │   │   │   │   │   ├── xml.h
│   │   │   │   │   │   ├── xmldata.h
│   │   │   │   │   │   └── xprs.h
│   │   │   │   │   ├── align.h
│   │   │   │   │   ├── autoptr.h
│   │   │   │   │   ├── body.h
│   │   │   │   │   ├── buffer.h
│   │   │   │   │   ├── caldbg.h
│   │   │   │   │   ├── calpc.h
│   │   │   │   │   ├── calrc.h
│   │   │   │   │   ├── crc.h
│   │   │   │   │   ├── crcsz.h
│   │   │   │   │   ├── cvroot.h
│   │   │   │   │   ├── dav.rh
│   │   │   │   │   ├── davimpl.h
│   │   │   │   │   ├── davmb.h
│   │   │   │   │   ├── davsc.h
│   │   │   │   │   ├── ecb.h
│   │   │   │   │   ├── ecbimpl.h
│   │   │   │   │   ├── etag.h
│   │   │   │   │   ├── eventlog.h
│   │   │   │   │   ├── except.h
│   │   │   │   │   ├── exguid.h
│   │   │   │   │   ├── exo.h
│   │   │   │   │   ├── gencache.h
│   │   │   │   │   ├── htmlmap.h
│   │   │   │   │   ├── impldef.h
│   │   │   │   │   ├── implstub.h
│   │   │   │   │   ├── instobj.h
│   │   │   │   │   ├── langid.h
│   │   │   │   │   ├── langtocpid.h
│   │   │   │   │   ├── mem.h
│   │   │   │   │   ├── memx.h
│   │   │   │   │   ├── msidxs.h
│   │   │   │   │   ├── nonimpl.h
│   │   │   │   │   ├── pclib.h
│   │   │   │   │   ├── perfctrs.h
│   │   │   │   │   ├── pipeline.h
│   │   │   │   │   ├── profile.h
│   │   │   │   │   ├── replpropshack.h
│   │   │   │   │   ├── request.h
│   │   │   │   │   ├── response.h
│   │   │   │   │   ├── safeobj.h
│   │   │   │   │   ├── scrptmps.h
│   │   │   │   │   ├── security.h
│   │   │   │   │   ├── sgstruct.h
│   │   │   │   │   ├── shlkcache.h
│   │   │   │   │   ├── singlton.h
│   │   │   │   │   ├── smh.h
│   │   │   │   │   ├── spinlock.h
│   │   │   │   │   ├── statcode.h
│   │   │   │   │   ├── statetok.h
│   │   │   │   │   ├── stm.h
│   │   │   │   │   ├── synchro.h
│   │   │   │   │   ├── sz.h
│   │   │   │   │   ├── szsrc.h
│   │   │   │   │   ├── thrdpool.h
│   │   │   │   │   ├── url.h
│   │   │   │   │   ├── util.h
│   │   │   │   │   ├── vrenum.h
│   │   │   │   │   ├── xatom.h
│   │   │   │   │   ├── xemit.h
│   │   │   │   │   ├── xlock.h
│   │   │   │   │   ├── xmeta.h
│   │   │   │   │   ├── xprs.h
│   │   │   │   │   └── xsearch.h
│   │   │   │   └── dirs
│   │   │   ├── dirs
│   │   │   └── readme.txt
│   │   ├── dbgext/
│   │   │   ├── oplock/
│   │   │   │   └── fcache.cxx
│   │   │   ├── cvinfo.h
│   │   │   ├── dbgasp.cxx
│   │   │   ├── dbgatq.cxx
│   │   │   ├── dbgcc.cxx
│   │   │   ├── dbgcc.hxx
│   │   │   ├── dbginet.cxx
│   │   │   ├── dbglkrh.cxx
│   │   │   ├── dbglocks.cxx
│   │   │   ├── dbgthunk.cxx
│   │   │   ├── dbgtrace.cxx
│   │   │   ├── dbgwmif.cxx
│   │   │   ├── dbgwreq.cxx
│   │   │   ├── dbgwxin.cxx
│   │   │   ├── dumpoff.cxx
│   │   │   ├── enumheap.cxx
│   │   │   ├── enummod.cxx
│   │   │   ├── exec.cxx
│   │   │   ├── fcache.cxx
│   │   │   ├── findmod.cxx
│   │   │   ├── heapfind.cxx
│   │   │   ├── heapstat.cxx
│   │   │   ├── help.cxx
│   │   │   ├── inetdbg.def
│   │   │   ├── inetdbg.rc
│   │   │   ├── inetdbgp.h
│   │   │   ├── makefile
│   │   │   ├── mod.cxx
│   │   │   ├── ntstuff.cxx
│   │   │   ├── oemdbi.h
│   │   │   ├── readme.txt
│   │   │   ├── ref.cxx
│   │   │   ├── sources
│   │   │   ├── spud.cxx
│   │   │   ├── strlog.cxx
│   │   │   ├── template.cxx
│   │   │   ├── ver.cxx
│   │   │   └── vm.cxx
│   │   ├── ftp/
│   │   │   ├── apitest/
│   │   │   │   ├── ftpt.c
│   │   │   │   ├── ftpt.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── client/
│   │   │   │   ├── ftpadmin.cxx
│   │   │   │   ├── ftpbind.c
│   │   │   │   ├── ftpsapi2.def
│   │   │   │   ├── ftpstub.c
│   │   │   │   ├── ftpsvc.rc
│   │   │   │   ├── ftpsvc_c_stub.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── ftpsvc.acf
│   │   │   │   ├── ftpsvc.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── mib/
│   │   │   │   ├── ftpmib.def
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mib.c
│   │   │   │   ├── mib.h
│   │   │   │   ├── mib.rc
│   │   │   │   ├── newmib.txt
│   │   │   │   └── sources
│   │   │   ├── perfmon/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── ftpctrs.h
│   │   │   │   ├── ftpctrs.ini
│   │   │   │   ├── ftpctrs.rc
│   │   │   │   ├── ftpctrs.reg
│   │   │   │   ├── ftpctrs.txt
│   │   │   │   ├── ftpctrs2.def
│   │   │   │   ├── ftpdata.c
│   │   │   │   ├── ftpdata.h
│   │   │   │   ├── ftpmsg.mc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── perfftp.cxx
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── aap.cxx
│   │   │   │   ├── aap.hxx
│   │   │   │   ├── acptctxt.cxx
│   │   │   │   ├── acptctxt.hxx
│   │   │   │   ├── asyncio.cxx
│   │   │   │   ├── asyncio.hxx
│   │   │   │   ├── auxctrs.h
│   │   │   │   ├── connect.cxx
│   │   │   │   ├── cons.hxx
│   │   │   │   ├── data.hxx
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── engine.cxx
│   │   │   │   ├── ftpcmd.cxx
│   │   │   │   ├── ftpcmd.hxx
│   │   │   │   ├── ftpconf.cxx
│   │   │   │   ├── ftpdp.hxx
│   │   │   │   ├── ftpinst.hxx
│   │   │   │   ├── ftpsvc.ini
│   │   │   │   ├── ftpsvc.rc
│   │   │   │   ├── ftpsvc2.def
│   │   │   │   ├── ftptoreg.bat
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── history.txt
│   │   │   │   ├── lsaux.cxx
│   │   │   │   ├── lsaux.hxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── msg.mc
│   │   │   │   ├── newls.cxx
│   │   │   │   ├── proc.hxx
│   │   │   │   ├── registry.txt
│   │   │   │   ├── reply.hxx
│   │   │   │   ├── reply.txt
│   │   │   │   ├── rpcex.cxx
│   │   │   │   ├── sockutil.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── stats.cxx
│   │   │   │   ├── stats.hxx
│   │   │   │   ├── type.hxx
│   │   │   │   ├── userdb.cxx
│   │   │   │   ├── utility.cxx
│   │   │   │   └── virtual.cxx
│   │   │   ├── server51/
│   │   │   │   ├── aap.cxx
│   │   │   │   ├── aap.hxx
│   │   │   │   ├── acptctxt.cxx
│   │   │   │   ├── acptctxt.hxx
│   │   │   │   ├── asyncio.cxx
│   │   │   │   ├── asyncio.hxx
│   │   │   │   ├── auxctrs.h
│   │   │   │   ├── connect.cxx
│   │   │   │   ├── cons.hxx
│   │   │   │   ├── data.hxx
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── engine.cxx
│   │   │   │   ├── ftpcmd.cxx
│   │   │   │   ├── ftpcmd.hxx
│   │   │   │   ├── ftpconf.cxx
│   │   │   │   ├── ftpdp.hxx
│   │   │   │   ├── ftpinst.hxx
│   │   │   │   ├── ftpsv251.def
│   │   │   │   ├── ftpsvc.ini
│   │   │   │   ├── ftpsvc.rc
│   │   │   │   ├── ftptoreg.bat
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── history.txt
│   │   │   │   ├── lsaux.cxx
│   │   │   │   ├── lsaux.hxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── msg.mc
│   │   │   │   ├── newls.cxx
│   │   │   │   ├── proc.hxx
│   │   │   │   ├── registry.txt
│   │   │   │   ├── reply.hxx
│   │   │   │   ├── reply.txt
│   │   │   │   ├── rpcex.cxx
│   │   │   │   ├── sockutil.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── stats.cxx
│   │   │   │   ├── stats.hxx
│   │   │   │   ├── type.hxx
│   │   │   │   ├── userdb.cxx
│   │   │   │   ├── utility.cxx
│   │   │   │   └── virtual.cxx
│   │   │   ├── test/
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── ftps.cxx
│   │   │   │   ├── ftps.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── gopher/
│   │   │   ├── client/
│   │   │   │   ├── gdadmin.cxx
│   │   │   │   ├── gdapi.def
│   │   │   │   ├── gdapi.rc
│   │   │   │   ├── gdbind.c
│   │   │   │   ├── gdstubs.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── mib/
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── gdmib.def
│   │   │   │   ├── gdmib.rc
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mib.c
│   │   │   │   ├── mib.h
│   │   │   │   ├── readme.txt
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── gd.idl
│   │   │   ├── gdcli.acf
│   │   │   ├── gdspace.h
│   │   │   ├── gdsrv.acf
│   │   │   ├── makefil0
│   │   │   └── readme.txt
│   │   ├── iiscrmap/
│   │   │   ├── iiscrmap.cxx
│   │   │   ├── iiscrmap.def
│   │   │   ├── iiscrmap.rc
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── sources.inc
│   │   ├── iismap/
│   │   │   ├── ber.h
│   │   │   ├── encode.c
│   │   │   ├── encode.h
│   │   │   ├── iiscmr.cxx
│   │   │   ├── iismap.cxx
│   │   │   ├── iismap.def
│   │   │   ├── iismap.rc
│   │   │   ├── iismaprc.h
│   │   │   ├── makefile
│   │   │   ├── mapmsg.mc
│   │   │   ├── md5c.c
│   │   │   ├── memalloc.cxx
│   │   │   ├── sources
│   │   │   └── sources.inc
│   │   ├── iisrtl/
│   │   │   ├── code-rvw/
│   │   │   │   └── lkhash.doc
│   │   │   ├── hashtest/
│   │   │   │   ├── data.zip
│   │   │   │   ├── hashtest.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── i386/
│   │   │   │   └── xcptmisc.asm
│   │   │   ├── sched-test/
│   │   │   │   ├── makefile
│   │   │   │   ├── sched-test.cpp
│   │   │   │   └── sources
│   │   │   ├── acache.cxx
│   │   │   ├── alloc.cpp
│   │   │   ├── alloc.h
│   │   │   ├── atqtypes.hxx
│   │   │   ├── aucommon.cxx
│   │   │   ├── aucommon.hxx
│   │   │   ├── auxctrs.h
│   │   │   ├── buffer.cxx
│   │   │   ├── date.hxx
│   │   │   ├── datetime.cxx
│   │   │   ├── dbgutil.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── eventlog.cxx
│   │   │   ├── gip.cpp
│   │   │   ├── hashtab.cxx
│   │   │   ├── iisrtl.def
│   │   │   ├── iisrtl.rc
│   │   │   ├── ipsupp.cxx
│   │   │   ├── irtldbg.cpp
│   │   │   ├── isplat.cxx
│   │   │   ├── isutils.cxx
│   │   │   ├── lkrhash.cpp
│   │   │   ├── locks.cpp
│   │   │   ├── madel.cxx
│   │   │   ├── makefile
│   │   │   ├── manodel.cxx
│   │   │   ├── misc.cpp
│   │   │   ├── mlszau.cxx
│   │   │   ├── multisz.cxx
│   │   │   ├── perfutil.c
│   │   │   ├── precomp.hxx
│   │   │   ├── pudebug.c
│   │   │   ├── readme.txt
│   │   │   ├── reftrace.c
│   │   │   ├── resource.cxx
│   │   │   ├── rpcutil.c
│   │   │   ├── sched.cxx
│   │   │   ├── sched.hxx
│   │   │   ├── sharelok.cpp
│   │   │   ├── sources
│   │   │   ├── stktrace.c
│   │   │   ├── string.cxx
│   │   │   ├── stringau.cxx
│   │   │   ├── strings.cpp
│   │   │   ├── strlog.cxx
│   │   │   ├── timer.cxx
│   │   │   ├── tracelog.c
│   │   │   └── win32obj.c
│   │   ├── iisrtl2/
│   │   │   ├── i386/
│   │   │   │   └── xcptmisc.asm
│   │   │   ├── alloc.cpp
│   │   │   ├── aucommon.cxx
│   │   │   ├── buffer.cxx
│   │   │   ├── datetime.cxx
│   │   │   ├── eventlog.cxx
│   │   │   ├── isplat.cxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── mlszau.cxx
│   │   │   ├── multisz.cxx
│   │   │   ├── precomp.hxx
│   │   │   ├── pudebug.c
│   │   │   ├── reftrace.c
│   │   │   ├── sources
│   │   │   ├── stktrace.c
│   │   │   ├── string.cxx
│   │   │   ├── stringau.cxx
│   │   │   ├── tracelog.c
│   │   │   └── win32obj.c
│   │   ├── iissuba/
│   │   │   ├── iissuba.def
│   │   │   ├── iissuba.rc
│   │   │   ├── makefile
│   │   │   ├── md5.h
│   │   │   ├── md5c.c
│   │   │   ├── sources
│   │   │   ├── subauth.c
│   │   │   └── subauth.h
│   │   ├── infocomm/
│   │   │   ├── atq/
│   │   │   │   ├── oplock/
│   │   │   │   │   ├── atqcport.cxx
│   │   │   │   │   ├── atqmain.cxx
│   │   │   │   │   ├── atqprocs.hxx
│   │   │   │   │   ├── atqsupp.cxx
│   │   │   │   │   ├── atqxmit.cxx
│   │   │   │   │   └── spud.cxx
│   │   │   │   ├── abw.cxx
│   │   │   │   ├── abw.hxx
│   │   │   │   ├── atqbmon.cxx
│   │   │   │   ├── atqbmon.hxx
│   │   │   │   ├── atqcport.cxx
│   │   │   │   ├── atqcport.hxx
│   │   │   │   ├── atqendp.cxx
│   │   │   │   ├── atqmain.cxx
│   │   │   │   ├── atqprocs.hxx
│   │   │   │   ├── atqsupp.cxx
│   │   │   │   ├── atqtypes.hxx
│   │   │   │   ├── atqxmit.cxx
│   │   │   │   ├── auxctrs.h
│   │   │   │   ├── captrc.cpp
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dirmon.cpp
│   │   │   │   ├── dllmain.cxx
│   │   │   │   ├── dpte.hxx
│   │   │   │   ├── isatq.def
│   │   │   │   ├── isatq.hxx
│   │   │   │   ├── isatq.rc
│   │   │   │   ├── magic.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── place.inc
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── spud.cxx
│   │   │   │   ├── timeout.cxx
│   │   │   │   └── xmitnt.cxx
│   │   │   ├── cache/
│   │   │   │   ├── oplock/
│   │   │   │   │   ├── alloc.cxx
│   │   │   │   │   ├── cache.cxx
│   │   │   │   │   ├── cachep.cxx
│   │   │   │   │   ├── creatfil.cxx
│   │   │   │   │   ├── creatflp.cxx
│   │   │   │   │   ├── oplock.cxx
│   │   │   │   │   ├── oplock.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tsinit.cxx
│   │   │   │   │   └── tsunamip.hxx
│   │   │   │   ├── spechash/
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── hash16chars.txt
│   │   │   │   │   ├── hash8chars.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── spechash.cxx
│   │   │   │   │   └── spechash.rc
│   │   │   │   ├── win95/
│   │   │   │   │   ├── cachew95.cxx
│   │   │   │   │   └── getdirpw.cxx
│   │   │   │   ├── alloc.cxx
│   │   │   │   ├── auxctrs.h
│   │   │   │   ├── cache.cxx
│   │   │   │   ├── cachep.cxx
│   │   │   │   ├── creatfil.cxx
│   │   │   │   ├── creatflp.cxx
│   │   │   │   ├── dbgmacro.cxx
│   │   │   │   ├── dbgmacro.hxx
│   │   │   │   ├── dirchang.cxx
│   │   │   │   ├── dirchngp.cxx
│   │   │   │   ├── dirlist.cxx
│   │   │   │   ├── dirlistp.cxx
│   │   │   │   ├── getdir.cxx
│   │   │   │   ├── getdirp.cxx
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── globals.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── metacach.cxx
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── tsinit.cxx
│   │   │   │   ├── tsmemp.cxx
│   │   │   │   ├── tsmemp.hxx
│   │   │   │   ├── tsunami.def
│   │   │   │   ├── tsunamip.hxx
│   │   │   │   └── virtroot.cxx
│   │   │   ├── cache2/
│   │   │   │   ├── blobcach.cxx
│   │   │   │   ├── blobcach.hxx
│   │   │   │   ├── blobhash.hxx
│   │   │   │   ├── dbgmacro.hxx
│   │   │   │   ├── dirchang.cxx
│   │   │   │   ├── dirchngp.cxx
│   │   │   │   ├── dirlist.cxx
│   │   │   │   ├── dirlistp.cxx
│   │   │   │   ├── etagmb.cxx
│   │   │   │   ├── etagmb.h
│   │   │   │   ├── filecach.cxx
│   │   │   │   ├── filecach.hxx
│   │   │   │   ├── filehash.hxx
│   │   │   │   ├── fileinfo.cxx
│   │   │   │   ├── filemisc.cxx
│   │   │   │   ├── fileopen.cxx
│   │   │   │   ├── globals.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── metacach.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── tlcach.cxx
│   │   │   │   ├── tlcach.h
│   │   │   │   ├── tsmemp.cxx
│   │   │   │   ├── tsmemp.hxx
│   │   │   │   ├── tsunami.cxx
│   │   │   │   ├── tsunamip.hxx
│   │   │   │   └── virtroot.cxx
│   │   │   ├── common/
│   │   │   │   ├── beta2/
│   │   │   │   │   ├── instance.cxx
│   │   │   │   │   ├── tsvccfg.cxx
│   │   │   │   │   └── vroots.cxx
│   │   │   │   ├── htab/
│   │   │   │   │   ├── htab.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── authent.cxx
│   │   │   │   ├── capiutil.cxx
│   │   │   │   ├── certnotf.cxx
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dynodbc.c
│   │   │   │   ├── fcache.cxx
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── globals.hxx
│   │   │   │   ├── igateway.cxx
│   │   │   │   ├── iisadmin.cxx
│   │   │   │   ├── iisassoc.cxx
│   │   │   │   ├── iisbind.cxx
│   │   │   │   ├── iiscert.cxx
│   │   │   │   ├── iisctl.cxx
│   │   │   │   ├── iisendp.cxx
│   │   │   │   ├── iissvc.cxx
│   │   │   │   ├── inetreg.h
│   │   │   │   ├── infosec.hxx
│   │   │   │   ├── instance.cxx
│   │   │   │   ├── isrpc.cxx
│   │   │   │   ├── logon32.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mbsink.cxx
│   │   │   │   ├── md5c.c
│   │   │   │   ├── mimemap.cxx
│   │   │   │   ├── mimeutil.cxx
│   │   │   │   ├── nsistubs.cxx
│   │   │   │   ├── odbcconn.cxx
│   │   │   │   ├── parse.cxx
│   │   │   │   ├── readme.txt
│   │   │   │   ├── refb.cxx
│   │   │   │   ├── reftrce2.h
│   │   │   │   ├── rnr.cxx
│   │   │   │   ├── security.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── sslinfo.cxx
│   │   │   │   ├── tcpdllp.hxx
│   │   │   │   ├── tcputil.cxx
│   │   │   │   ├── tokenacl.cxx
│   │   │   │   ├── tokenacl.hxx
│   │   │   │   ├── tsvccfg.cxx
│   │   │   │   └── vroots.cxx
│   │   │   ├── dcomadm/
│   │   │   │   ├── admutil/
│   │   │   │   │   ├── admutil.rc
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── main.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── auttest/
│   │   │   │   │   ├── form1.frm
│   │   │   │   │   └── project1.vbp
│   │   │   │   ├── comtest/
│   │   │   │   │   ├── beta2/
│   │   │   │   │   │   └── main.cxx
│   │   │   │   │   ├── comtest.rc
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sink.cxx
│   │   │   │   │   ├── sink.hxx
│   │   │   │   │   ├── sink.reg
│   │   │   │   │   └── sources
│   │   │   │   ├── dll/
│   │   │   │   │   ├── beta2/
│   │   │   │   │   │   ├── autobj.cxx
│   │   │   │   │   │   ├── cofact.cxx
│   │   │   │   │   │   ├── coiadm.hxx
│   │   │   │   │   │   └── comobj.cxx
│   │   │   │   │   ├── admacl.cxx
│   │   │   │   │   ├── admacl.hxx
│   │   │   │   │   ├── coadmin.def
│   │   │   │   │   ├── coadmin.rc
│   │   │   │   │   ├── cofact.cxx
│   │   │   │   │   ├── coiadm.hxx
│   │   │   │   │   ├── comobj.cxx
│   │   │   │   │   ├── connect.cxx
│   │   │   │   │   ├── connect.h
│   │   │   │   │   ├── defaults.hxx
│   │   │   │   │   ├── globlist.cxx
│   │   │   │   │   ├── loadadm.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pwsctrl.cxx
│   │   │   │   │   ├── sink.cxx
│   │   │   │   │   ├── sink.hxx
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   ├── pwsctrl.h
│   │   │   │   │   ├── seccom.hxx
│   │   │   │   │   └── secpriv.h
│   │   │   │   ├── includes/
│   │   │   │   │   └── pubinc.txt
│   │   │   │   ├── interf2/
│   │   │   │   │   ├── admmsg.rc
│   │   │   │   │   ├── admwprox.def
│   │   │   │   │   ├── admwprox.rc
│   │   │   │   │   ├── iadmw.idl
│   │   │   │   │   ├── iadmwxp.c
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── postmidl.scr
│   │   │   │   │   ├── secdat.cxx
│   │   │   │   │   ├── secdat.hxx
│   │   │   │   │   ├── security.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── interfac/
│   │   │   │   │   ├── beta2/
│   │   │   │   │   │   └── iadm.idl
│   │   │   │   │   ├── admprox.def
│   │   │   │   │   ├── admprox.rc
│   │   │   │   │   ├── iadm.idl
│   │   │   │   │   ├── iadmxp.c
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── postmidl.scr
│   │   │   │   │   ├── secdat.cxx
│   │   │   │   │   ├── secdat.hxx
│   │   │   │   │   ├── security.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── mdutil/
│   │   │   │   │   ├── admutil.cpp
│   │   │   │   │   ├── admutil.h
│   │   │   │   │   ├── admutil.rc
│   │   │   │   │   ├── ansimeta.cpp
│   │   │   │   │   ├── ansimeta.h
│   │   │   │   │   ├── jd_misc.cpp
│   │   │   │   │   ├── jd_misc.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tables.cpp
│   │   │   │   │   ├── tables.h
│   │   │   │   │   └── vptool.cpp
│   │   │   │   ├── unitest/
│   │   │   │   │   ├── comtest.rc
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sink.cxx
│   │   │   │   │   ├── sink.hxx
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── extend/
│   │   │   │   ├── iis51/
│   │   │   │   │   ├── checker.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sink.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── iis60/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── checker.cxx
│   │   │   │   ├── checker.hxx
│   │   │   │   ├── cofact.cxx
│   │   │   │   ├── coimp.hxx
│   │   │   │   ├── cominc.hxx
│   │   │   │   ├── dirs
│   │   │   │   ├── extcom.cxx
│   │   │   │   ├── extend.mc
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── logevent.cxx
│   │   │   │   ├── resource.h
│   │   │   │   ├── sink.cxx
│   │   │   │   ├── sink.hxx
│   │   │   │   ├── svcext.def
│   │   │   │   └── svcext.rc
│   │   │   ├── festrcnv/
│   │   │   │   ├── detjpncs.c
│   │   │   │   ├── euc2sjis.c
│   │   │   │   ├── fechrcnv.h
│   │   │   │   ├── festrcnv.def
│   │   │   │   ├── festrcnv.rc
│   │   │   │   ├── iisfecnv.def
│   │   │   │   ├── jis2sjis.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pc2unix.c
│   │   │   │   ├── sjis2euc.c
│   │   │   │   ├── sjis2jis.c
│   │   │   │   ├── sources
│   │   │   │   ├── status.c
│   │   │   │   ├── unix2pc.c
│   │   │   │   └── win32.h
│   │   │   ├── info/
│   │   │   │   ├── client/
│   │   │   │   │   ├── info_cli_stub.c
│   │   │   │   │   ├── infoadmn.def
│   │   │   │   │   ├── infoadmn.rc
│   │   │   │   │   ├── infobind.c
│   │   │   │   │   ├── infostub.c
│   │   │   │   │   ├── infotest.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── idl/
│   │   │   │   │   ├── imports.h
│   │   │   │   │   ├── imports.idl
│   │   │   │   │   ├── info.idl
│   │   │   │   │   ├── infocli.acf
│   │   │   │   │   ├── infosrv.acf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── perfmon/
│   │   │   │   │   ├── infoctrs.def
│   │   │   │   │   ├── infoctrs.h
│   │   │   │   │   ├── infoctrs.ini
│   │   │   │   │   ├── infoctrs.rc
│   │   │   │   │   ├── infoctrs.reg
│   │   │   │   │   ├── infoctrs.txt
│   │   │   │   │   ├── infodata.c
│   │   │   │   │   ├── infodata.h
│   │   │   │   │   ├── infomsg.mc
│   │   │   │   │   ├── infoperf.c
│   │   │   │   │   ├── install.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── remove.bat
│   │   │   │   │   └── sources
│   │   │   │   ├── server/
│   │   │   │   │   ├── info_srv_stub.c
│   │   │   │   │   ├── infocomm.def
│   │   │   │   │   ├── infocomm.rc
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rpccom.cxx
│   │   │   │   │   ├── rpcex.cxx
│   │   │   │   │   ├── rpcperfw3.cxx
│   │   │   │   │   ├── rpcsupp.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcpdllp.hxx
│   │   │   │   │   ├── w3data.c
│   │   │   │   │   └── w3perfmsg.mc
│   │   │   │   ├── test/
│   │   │   │   │   ├── infotest.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── kcommon/
│   │   │   │   ├── authent.cxx
│   │   │   │   ├── capiutil.cxx
│   │   │   │   ├── certnotf.cxx
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dynodbc.c
│   │   │   │   ├── fcache.cxx
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── globals.hxx
│   │   │   │   ├── igateway.cxx
│   │   │   │   ├── iisadmin.cxx
│   │   │   │   ├── iisassoc.cxx
│   │   │   │   ├── iisbind.cxx
│   │   │   │   ├── iiscert.cxx
│   │   │   │   ├── iisctl.cxx
│   │   │   │   ├── iisendp.cxx
│   │   │   │   ├── iissvc.cxx
│   │   │   │   ├── inetreg.h
│   │   │   │   ├── infosec.hxx
│   │   │   │   ├── instance.cxx
│   │   │   │   ├── isrpc.cxx
│   │   │   │   ├── logon32.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mbsink.cxx
│   │   │   │   ├── md5c.c
│   │   │   │   ├── mimemap.cxx
│   │   │   │   ├── mimeutil.cxx
│   │   │   │   ├── nsistubs.cxx
│   │   │   │   ├── odbcconn.cxx
│   │   │   │   ├── parse.cxx
│   │   │   │   ├── refb.cxx
│   │   │   │   ├── rnr.cxx
│   │   │   │   ├── security.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── sslinfo.cxx
│   │   │   │   ├── tcpdllp.hxx
│   │   │   │   ├── tcputil.cxx
│   │   │   │   ├── tokenacl.cxx
│   │   │   │   ├── tokenacl.hxx
│   │   │   │   ├── tsvccfg.cxx
│   │   │   │   └── vroots.cxx
│   │   │   ├── kisfecnv/
│   │   │   │   ├── detjpncs.c
│   │   │   │   ├── euc2sjis.c
│   │   │   │   ├── fechrcnv.h
│   │   │   │   ├── festrcnv.def
│   │   │   │   ├── festrcnv.rc
│   │   │   │   ├── jis2sjis.c
│   │   │   │   ├── lisfecnv.def
│   │   │   │   ├── makefile
│   │   │   │   ├── pc2unix.c
│   │   │   │   ├── sjis2euc.c
│   │   │   │   ├── sjis2jis.c
│   │   │   │   ├── sources
│   │   │   │   ├── status.c
│   │   │   │   ├── unix2pc.c
│   │   │   │   └── win32.h
│   │   │   ├── knfo/
│   │   │   │   ├── client/
│   │   │   │   │   ├── info_cli_stub.c
│   │   │   │   │   ├── infoadmn.rc
│   │   │   │   │   ├── infobind.c
│   │   │   │   │   ├── infostub.c
│   │   │   │   │   ├── infotest.cxx
│   │   │   │   │   ├── lnfoadmn.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── idl/
│   │   │   │   │   ├── imports.h
│   │   │   │   │   ├── imports.idl
│   │   │   │   │   ├── knfo.idl
│   │   │   │   │   ├── knfocli.acf
│   │   │   │   │   ├── knfosrv.acf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── server/
│   │   │   │   │   ├── info_srv_stub.c
│   │   │   │   │   ├── infocomm.rc
│   │   │   │   │   ├── lnfocomm.def
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── rpccom.cxx
│   │   │   │   │   ├── rpcex.cxx
│   │   │   │   │   ├── rpcperfw3.cxx
│   │   │   │   │   ├── rpcsupp.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcpdllp.hxx
│   │   │   │   │   └── w3data.c
│   │   │   │   └── dirs
│   │   │   ├── ksatq/
│   │   │   │   ├── abw.cxx
│   │   │   │   ├── abw.hxx
│   │   │   │   ├── atqbmon.cxx
│   │   │   │   ├── atqbmon.hxx
│   │   │   │   ├── atqcport.cxx
│   │   │   │   ├── atqcport.hxx
│   │   │   │   ├── atqendp.cxx
│   │   │   │   ├── atqmain.cxx
│   │   │   │   ├── atqprocs.hxx
│   │   │   │   ├── atqsupp.cxx
│   │   │   │   ├── atqtypes.hxx
│   │   │   │   ├── atqxmit.cxx
│   │   │   │   ├── auxctrs.h
│   │   │   │   ├── captrc.cpp
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dirmon.cpp
│   │   │   │   ├── dllmain.cxx
│   │   │   │   ├── dpte.hxx
│   │   │   │   ├── isatq.hxx
│   │   │   │   ├── isatq.rc
│   │   │   │   ├── lsatq.def
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── spud.cxx
│   │   │   │   ├── timeout.cxx
│   │   │   │   └── xmitnt.cxx
│   │   │   ├── log/
│   │   │   │   ├── clapistb/
│   │   │   │   │   ├── clapi1.idl
│   │   │   │   │   ├── clapi1.rc
│   │   │   │   │   ├── clapistb.cxx
│   │   │   │   │   ├── clapistb.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── comlog/
│   │   │   │   │   ├── cofact.cxx
│   │   │   │   │   ├── colog.hxx
│   │   │   │   │   ├── comlog.cpp
│   │   │   │   │   ├── comlog.hxx
│   │   │   │   │   ├── comlog.rc
│   │   │   │   │   ├── comlogex.cpp
│   │   │   │   │   ├── context.cpp
│   │   │   │   │   ├── context.hxx
│   │   │   │   │   ├── iscomlog.def
│   │   │   │   │   ├── logmsg.mc
│   │   │   │   │   ├── logobj.cxx
│   │   │   │   │   ├── logpublic.cxx
│   │   │   │   │   ├── logpublic.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   └── sources
│   │   │   │   ├── idl/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── script.idl
│   │   │   │   │   └── sources
│   │   │   │   ├── inetlog/
│   │   │   │   │   ├── cinetlog.cxx
│   │   │   │   │   ├── cinetlog.def
│   │   │   │   │   ├── cinetlog.idl
│   │   │   │   │   ├── cinetlog.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── plugin/
│   │   │   │   │   ├── hlp/
│   │   │   │   │   │   ├── bullet.bmp
│   │   │   │   │   │   └── plugin1.rtf
│   │   │   │   │   ├── iis51/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── odblogc.cpp
│   │   │   │   │   │   ├── odblogc.hxx
│   │   │   │   │   │   ├── plugin1.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── iis60/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── ppages/
│   │   │   │   │   │   ├── asclogc.bmp
│   │   │   │   │   │   ├── asclogp.cpp
│   │   │   │   │   │   ├── asclogp.h
│   │   │   │   │   │   ├── cuslogc.bmp
│   │   │   │   │   │   ├── cuslogp.cpp
│   │   │   │   │   │   ├── cuslogp.h
│   │   │   │   │   │   ├── ncslogc.bmp
│   │   │   │   │   │   ├── ncslogp.cpp
│   │   │   │   │   │   ├── ncslogp.h
│   │   │   │   │   │   ├── odblogc.bmp
│   │   │   │   │   │   ├── odblogp.cpp
│   │   │   │   │   │   ├── odblogp.h
│   │   │   │   │   │   ├── plugin1.hpj
│   │   │   │   │   │   ├── plugin1.odl
│   │   │   │   │   │   └── readme.txt
│   │   │   │   │   ├── asclogc.cpp
│   │   │   │   │   ├── asclogc.hxx
│   │   │   │   │   ├── cofact.cxx
│   │   │   │   │   ├── const.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dynodbc.cxx
│   │   │   │   │   ├── extlogc.cpp
│   │   │   │   │   ├── extlogc.hxx
│   │   │   │   │   ├── filectl.cpp
│   │   │   │   │   ├── filectl.hxx
│   │   │   │   │   ├── global.h
│   │   │   │   │   ├── iislog.def
│   │   │   │   │   ├── ilogfile.cxx
│   │   │   │   │   ├── ilogfile.hxx
│   │   │   │   │   ├── logscript.cpp
│   │   │   │   │   ├── logscript.hxx
│   │   │   │   │   ├── misc.cpp
│   │   │   │   │   ├── ncslogc.cpp
│   │   │   │   │   ├── ncslogc.hxx
│   │   │   │   │   ├── odbcconn.cxx
│   │   │   │   │   ├── odbcconn.hxx
│   │   │   │   │   ├── odblogc.cpp
│   │   │   │   │   ├── odblogc.hxx
│   │   │   │   │   ├── plugin.rc
│   │   │   │   │   ├── plugin1.cpp
│   │   │   │   │   ├── plugin1.h
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── script_i_stub.c
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── scripting/
│   │   │   │   │   ├── dlldatax.c
│   │   │   │   │   ├── dlldatax.h
│   │   │   │   │   ├── logscripting.cpp
│   │   │   │   │   ├── logscripting.h
│   │   │   │   │   ├── logscripting.rgs
│   │   │   │   │   ├── logscrpt.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── script.cpp
│   │   │   │   │   ├── script.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── server/
│   │   │   │   │   ├── logging.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── server.hxx
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── lonsi/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   ├── kernel32.cxx
│   │   │   │   │   ├── logon32.cxx
│   │   │   │   │   ├── lonsiw95.def
│   │   │   │   │   ├── lonsiw95.hxx
│   │   │   │   │   ├── lonsiw95.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nsidata.hxx
│   │   │   │   │   ├── security.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── nt/
│   │   │   │   │   ├── dllmain.cxx
│   │   │   │   │   ├── logon32.cxx
│   │   │   │   │   ├── lonsint.def
│   │   │   │   │   ├── lonsint.hxx
│   │   │   │   │   ├── lonsint.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── metadata/
│   │   │   │   ├── comsrv/
│   │   │   │   │   ├── commd.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── srvmain.cxx
│   │   │   │   ├── comtest/
│   │   │   │   │   ├── comtest.rc
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sink.cxx
│   │   │   │   │   ├── sink.hxx
│   │   │   │   │   └── sources
│   │   │   │   ├── dll/
│   │   │   │   │   ├── iis51/
│   │   │   │   │   │   ├── baseobj.cxx
│   │   │   │   │   │   ├── cofact.cxx
│   │   │   │   │   │   ├── comobj.cxx
│   │   │   │   │   │   ├── globals.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── metabase.cxx
│   │   │   │   │   │   ├── metada51.def
│   │   │   │   │   │   ├── metasub.cxx
│   │   │   │   │   │   ├── sink.cxx
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── iis60/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── baseobj.cxx
│   │   │   │   │   ├── cbin.cxx
│   │   │   │   │   ├── cofact.cxx
│   │   │   │   │   ├── comobj.cxx
│   │   │   │   │   ├── connect.cxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── gbuf.cxx
│   │   │   │   │   ├── globals.cxx
│   │   │   │   │   ├── handle.cxx
│   │   │   │   │   ├── importer.cpp
│   │   │   │   │   ├── listener.cpp
│   │   │   │   │   ├── listenercontroller.cpp
│   │   │   │   │   ├── loadmd.cxx
│   │   │   │   │   ├── locationwriter.cpp
│   │   │   │   │   ├── mbcollectionwriter.cpp
│   │   │   │   │   ├── mbpropertywriter.cpp
│   │   │   │   │   ├── mbschemawriter.cpp
│   │   │   │   │   ├── memalloc.cxx
│   │   │   │   │   ├── metabase.cxx
│   │   │   │   │   ├── metabase.rc
│   │   │   │   │   ├── metadata.def
│   │   │   │   │   ├── metasub.cxx
│   │   │   │   │   ├── ptrmap.cxx
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── readschema.cpp
│   │   │   │   │   ├── registry.cxx
│   │   │   │   │   ├── saveschema.cpp
│   │   │   │   │   ├── security.cxx
│   │   │   │   │   ├── sink.cxx
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── writer.cpp
│   │   │   │   │   ├── writerglobalhelper.cpp
│   │   │   │   │   └── writerglobals.cpp
│   │   │   │   ├── dlltest/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── metatest.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   ├── basedata.hxx
│   │   │   │   │   ├── baseobj.hxx
│   │   │   │   │   ├── bindata.hxx
│   │   │   │   │   ├── cbin.hxx
│   │   │   │   │   ├── coimp.hxx
│   │   │   │   │   ├── connect.h
│   │   │   │   │   ├── dwdata.hxx
│   │   │   │   │   ├── exszdata.hxx
│   │   │   │   │   ├── gbuf.hxx
│   │   │   │   │   ├── globals.hxx
│   │   │   │   │   ├── handle.hxx
│   │   │   │   │   ├── importer.h
│   │   │   │   │   ├── listener.h
│   │   │   │   │   ├── listenercontroller.h
│   │   │   │   │   ├── loadmd.hxx
│   │   │   │   │   ├── locationwriter.h
│   │   │   │   │   ├── mbcollectionwriter.h
│   │   │   │   │   ├── mbpropertywriter.h
│   │   │   │   │   ├── mbschemawriter.h
│   │   │   │   │   ├── mdcommon.hxx
│   │   │   │   │   ├── metabase.hxx
│   │   │   │   │   ├── metasub.hxx
│   │   │   │   │   ├── mlszdata.hxx
│   │   │   │   │   ├── ptrmap.hxx
│   │   │   │   │   ├── readschema.h
│   │   │   │   │   ├── registry.hxx
│   │   │   │   │   ├── saveschema.h
│   │   │   │   │   ├── security.hxx
│   │   │   │   │   ├── strdata.hxx
│   │   │   │   │   ├── writer.h
│   │   │   │   │   ├── writerglobalhelper.h
│   │   │   │   │   └── writerglobals.h
│   │   │   │   ├── inc51/
│   │   │   │   │   ├── baseobj.hxx
│   │   │   │   │   ├── coimp.hxx
│   │   │   │   │   ├── globals.hxx
│   │   │   │   │   ├── handle.hxx
│   │   │   │   │   ├── metabase.hxx
│   │   │   │   │   └── metasub.hxx
│   │   │   │   ├── interfac/
│   │   │   │   │   ├── imd.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── maker.bat
│   │   │   │   │   ├── mddef.idl
│   │   │   │   │   ├── mddefw.idl
│   │   │   │   │   ├── mdmsg.mc
│   │   │   │   │   ├── mdprox.def
│   │   │   │   │   ├── mdprox.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── metafix/
│   │   │   │   │   ├── baseobj.cxx
│   │   │   │   │   ├── cbin.cxx
│   │   │   │   │   ├── comobj.cxx
│   │   │   │   │   ├── dcomperm.cpp
│   │   │   │   │   ├── gbuf.cxx
│   │   │   │   │   ├── globals.cxx
│   │   │   │   │   ├── handle.cxx
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── main.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mdkey.cpp
│   │   │   │   │   ├── memalloc.cxx
│   │   │   │   │   ├── metafix.cpp
│   │   │   │   │   ├── metasub.cxx
│   │   │   │   │   ├── ptrmap.cxx
│   │   │   │   │   ├── registry.cxx
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── security.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── svc.cpp
│   │   │   │   ├── unitest/
│   │   │   │   │   ├── comtest.rc
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sink.cxx
│   │   │   │   │   ├── sink.hxx
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── rdns/
│   │   │   │   ├── makefile
│   │   │   │   ├── rdns.cxx
│   │   │   │   └── sources
│   │   │   ├── rpcref/
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── rpcref.def
│   │   │   │   ├── rpcref.rc
│   │   │   │   └── sources
│   │   │   ├── sec/
│   │   │   │   ├── makefile
│   │   │   │   ├── proto.h
│   │   │   │   ├── secobj.c
│   │   │   │   └── sources
│   │   │   ├── setup/
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── makefile
│   │   │   │   ├── msnsvc.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── svcsetup.c
│   │   │   │   └── svcsetup.rc
│   │   │   ├── spud/
│   │   │   │   ├── amd64/
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── iud.prf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── i386/
│   │   │   │   │   └── sources
│   │   │   │   ├── ia64/
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources.inc
│   │   │   ├── spuddrv/
│   │   │   │   ├── amd64/
│   │   │   │   │   ├── services.stb
│   │   │   │   │   ├── sources
│   │   │   │   │   └── table.stb
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── spud.prf
│   │   │   │   ├── i386/
│   │   │   │   │   ├── services.stb
│   │   │   │   │   ├── sources
│   │   │   │   │   └── table.stb
│   │   │   │   ├── ia64/
│   │   │   │   │   ├── services.stb
│   │   │   │   │   ├── sources
│   │   │   │   │   └── table.stb
│   │   │   │   ├── oplock/
│   │   │   │   │   ├── complete.c
│   │   │   │   │   ├── dispatch.c
│   │   │   │   │   ├── init.c
│   │   │   │   │   ├── irptrace.c
│   │   │   │   │   ├── irptrace.h
│   │   │   │   │   ├── oplock.c
│   │   │   │   │   ├── sendrecv.c
│   │   │   │   │   ├── services.tab
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── spuddata.c
│   │   │   │   │   ├── spuddata.h
│   │   │   │   │   ├── spudp.h
│   │   │   │   │   ├── spudproc.h
│   │   │   │   │   ├── tracelog.c
│   │   │   │   │   ├── tracelog.h
│   │   │   │   │   └── tranrecv.c
│   │   │   │   ├── complete.c
│   │   │   │   ├── context.c
│   │   │   │   ├── dirs
│   │   │   │   ├── dispatch.c
│   │   │   │   ├── init.c
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── misc.c
│   │   │   │   ├── miscsvc.c
│   │   │   │   ├── oplock.c
│   │   │   │   ├── recv.c
│   │   │   │   ├── reftrace.c
│   │   │   │   ├── reftrace.h
│   │   │   │   ├── sendrecv.c
│   │   │   │   ├── services.tab
│   │   │   │   ├── sources.inc
│   │   │   │   ├── spud.ini
│   │   │   │   ├── spud.rc
│   │   │   │   ├── spuddata.c
│   │   │   │   ├── spuddata.h
│   │   │   │   ├── spudp.h
│   │   │   │   ├── spudproc.h
│   │   │   │   ├── spudstr.h
│   │   │   │   ├── tracelog.c
│   │   │   │   ├── tracelog.h
│   │   │   │   └── tranrecv.c
│   │   │   ├── dirs
│   │   │   └── readme.txt
│   │   ├── irtl/
│   │   │   ├── httphdr/
│   │   │   │   ├── httphdr.cxx
│   │   │   │   ├── longhdr.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── tdict.cxx
│   │   │   │   ├── tdict.rc
│   │   │   │   └── test.txt
│   │   │   ├── icrypt/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── base.cxx
│   │   │   │   │   ├── exchbase.cxx
│   │   │   │   │   ├── exchcli.cxx
│   │   │   │   │   ├── exchsrv.cxx
│   │   │   │   │   ├── icryptp.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── storage.cxx
│   │   │   │   ├── test/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   └── buffsock.hxx
│   │   │   │   │   ├── keyexch/
│   │   │   │   │   │   ├── client/
│   │   │   │   │   │   │   ├── exchcli.cxx
│   │   │   │   │   │   │   ├── exchcli.rc
│   │   │   │   │   │   │   ├── exchcli2.cxx
│   │   │   │   │   │   │   ├── exchcli2.rc
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── inc/
│   │   │   │   │   │   │   └── exchp.hxx
│   │   │   │   │   │   ├── server/
│   │   │   │   │   │   │   ├── exchsrv.cxx
│   │   │   │   │   │   │   ├── exchsrv.rc
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   └── dirs
│   │   │   │   │   ├── lib/
│   │   │   │   │   │   ├── buffsock.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── simple/
│   │   │   │   │   │   ├── icrypt.cxx
│   │   │   │   │   │   ├── icrypt.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   ├── iiscrypt/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── blob.c
│   │   │   │   │   ├── contain.c
│   │   │   │   │   ├── data.c
│   │   │   │   │   ├── generic.c
│   │   │   │   │   ├── globals.c
│   │   │   │   │   ├── hash.c
│   │   │   │   │   ├── icryptp.h
│   │   │   │   │   ├── key.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── memalloc.c
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── delcont/
│   │   │   │   │   │   ├── delcont.c
│   │   │   │   │   │   ├── delcont.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── simple/
│   │   │   │   │   │   ├── iiscrypt.c
│   │   │   │   │   │   ├── iiscrypt.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   ├── inetmisc/
│   │   │   │   ├── imiscp.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mb.cxx
│   │   │   │   └── sources
│   │   │   ├── isplat/
│   │   │   │   ├── isplat.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── pwssvcs/
│   │   │   │   ├── makefile
│   │   │   │   ├── pwsctrl.cxx
│   │   │   │   └── sources
│   │   │   ├── svmap/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── svmap.cpp
│   │   │   │   └── tsvmap.cpp
│   │   │   └── dirs
│   │   ├── kisrtl/
│   │   │   ├── i386/
│   │   │   │   └── xcptmisc.asm
│   │   │   ├── acache.cxx
│   │   │   ├── alloc.cpp
│   │   │   ├── aucommon.cxx
│   │   │   ├── buffer.cxx
│   │   │   ├── datetime.cxx
│   │   │   ├── dllmain.cpp
│   │   │   ├── eventlog.cxx
│   │   │   ├── gip.cpp
│   │   │   ├── hashtab.cxx
│   │   │   ├── ipsupp.cxx
│   │   │   ├── irtldbg.cpp
│   │   │   ├── isplat.cxx
│   │   │   ├── isutils.cxx
│   │   │   ├── kisrtl.rc
│   │   │   ├── lisrtl.def
│   │   │   ├── lkrhash.cpp
│   │   │   ├── locks.cpp
│   │   │   ├── madel.cxx
│   │   │   ├── makefile
│   │   │   ├── manodel.cxx
│   │   │   ├── misc.cpp
│   │   │   ├── mlszau.cxx
│   │   │   ├── multisz.cxx
│   │   │   ├── perfutil.c
│   │   │   ├── precomp.hxx
│   │   │   ├── pudebug.c
│   │   │   ├── reftrace.c
│   │   │   ├── resource.cxx
│   │   │   ├── rpcutil.c
│   │   │   ├── sched.cxx
│   │   │   ├── sharelok.cpp
│   │   │   ├── sources
│   │   │   ├── stktrace.c
│   │   │   ├── string.cxx
│   │   │   ├── stringau.cxx
│   │   │   ├── strings.cpp
│   │   │   ├── strlog.cxx
│   │   │   ├── swmrg.cpp
│   │   │   ├── timer.cxx
│   │   │   ├── tracelog.c
│   │   │   └── win32obj.c
│   │   ├── loadbal/
│   │   │   ├── cmdline/
│   │   │   │   ├── dcomperm.cpp
│   │   │   │   ├── iislbc.cxx
│   │   │   │   ├── iislbc.rc
│   │   │   │   ├── iisrc.h
│   │   │   │   ├── lbhlp.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cnfg/
│   │   │   │   ├── lbcnfg.cxx
│   │   │   │   ├── lbcnfg.hxx
│   │   │   │   ├── lbxbf.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── xbf.cxx
│   │   │   ├── driver/
│   │   │   │   ├── iislbdr.cxx
│   │   │   │   ├── iislbdr.def
│   │   │   │   ├── iislbdr.rc
│   │   │   │   ├── iisnatio.h
│   │   │   │   ├── ipnat.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── filter/
│   │   │   │   ├── iislbf.cxx
│   │   │   │   ├── iislbf.def
│   │   │   │   ├── iislbf.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── mbsink.cxx
│   │   │   │   ├── mbsink.hxx
│   │   │   │   └── sources
│   │   │   ├── interfac/
│   │   │   │   ├── iislb.idl
│   │   │   │   ├── iislbp.def
│   │   │   │   ├── iislbp.rc
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── kdriver/
│   │   │   │   ├── iislbdr.cxx
│   │   │   │   ├── iislbdr.def
│   │   │   │   ├── iislbdr.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── pdh/
│   │   │   │   ├── pdhidef.h
│   │   │   │   ├── pdhitype.h
│   │   │   │   ├── perfdata.h
│   │   │   │   ├── perftype.h
│   │   │   │   └── strings.h
│   │   │   ├── serv/
│   │   │   │   ├── boot.cxx
│   │   │   │   ├── bootexp.hxx
│   │   │   │   ├── bootimp.hxx
│   │   │   │   ├── dcomperm.cpp
│   │   │   │   ├── dcomperm.h
│   │   │   │   ├── iislb.def
│   │   │   │   ├── iislb.rc
│   │   │   │   ├── iislbh.hxx
│   │   │   │   ├── iislbs.hxx
│   │   │   │   ├── lbmsg.mc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── servhnd.cxx
│   │   │   │   ├── service.cxx
│   │   │   │   ├── service.h
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── makefil0
│   │   ├── mdadmin/
│   │   │   ├── exttest/
│   │   │   │   ├── cofact.cxx
│   │   │   │   ├── coimp.hxx
│   │   │   │   ├── comobj.cxx
│   │   │   │   ├── exttest.def
│   │   │   │   ├── exttest.rc
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── admsub.cxx
│   │   │   ├── admsub.hxx
│   │   │   ├── dbgutil.h
│   │   │   ├── iisadmin.def
│   │   │   ├── iisadminmb.cxx
│   │   │   ├── iisadminmb.hxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── mdadmin.rc
│   │   │   ├── mdwriter.cxx
│   │   │   ├── mdwriter.hxx
│   │   │   ├── ntsec.cxx
│   │   │   ├── ntsec.h
│   │   │   ├── registry.cxx
│   │   │   ├── registry.hxx
│   │   │   └── sources
│   │   ├── mibs/
│   │   │   ├── dummy.c
│   │   │   ├── ftp.mib
│   │   │   ├── gateway.mib
│   │   │   ├── gopherd.mib
│   │   │   ├── http.mib
│   │   │   ├── inetsrv.mib
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── smi.mib
│   │   │   └── sources
│   │   ├── nntp/
│   │   │   ├── adminsso/
│   │   │   │   ├── scripts/
│   │   │   │   │   ├── rbuild.vbs
│   │   │   │   │   ├── rexpire.vbs
│   │   │   │   │   ├── rfeed.vbs
│   │   │   │   │   ├── rgroup.vbs
│   │   │   │   │   ├── rserver.vbs
│   │   │   │   │   ├── rsess.vbs
│   │   │   │   │   └── rvroot.vbs
│   │   │   │   ├── utest/
│   │   │   │   │   ├── admin.frm
│   │   │   │   │   ├── admin.vbp
│   │   │   │   │   ├── admin.vbw
│   │   │   │   │   ├── exp_prop.frm
│   │   │   │   │   ├── expire.frm
│   │   │   │   │   ├── feed.frm
│   │   │   │   │   ├── feedpair.frm
│   │   │   │   │   ├── feedprop.frm
│   │   │   │   │   ├── groups.frm
│   │   │   │   │   ├── main.frm
│   │   │   │   │   ├── metabase.frm
│   │   │   │   │   ├── rebuild.frm
│   │   │   │   │   ├── server.frm
│   │   │   │   │   ├── service.frm
│   │   │   │   │   ├── sessions.frm
│   │   │   │   │   ├── vrootprp.frm
│   │   │   │   │   └── vroots.frm
│   │   │   │   ├── admin.cpp
│   │   │   │   ├── admin.h
│   │   │   │   ├── binding.cpp
│   │   │   │   ├── binding.h
│   │   │   │   ├── errors.txt
│   │   │   │   ├── expinfo.cpp
│   │   │   │   ├── expinfo.h
│   │   │   │   ├── expire.cpp
│   │   │   │   ├── expire.h
│   │   │   │   ├── feedinfo.cpp
│   │   │   │   ├── feedinfo.h
│   │   │   │   ├── feedpach.cpp
│   │   │   │   ├── feedpach.h
│   │   │   │   ├── feeds.cpp
│   │   │   │   ├── feeds.h
│   │   │   │   ├── groups.cpp
│   │   │   │   ├── groups.h
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── ipaccess.cpp
│   │   │   │   ├── ipaccess.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── metafact.cpp
│   │   │   │   ├── metafact.h
│   │   │   │   ├── metautil.cpp
│   │   │   │   ├── metautil.h
│   │   │   │   ├── nntpadm.cpp
│   │   │   │   ├── nntpadm.def
│   │   │   │   ├── nntpadm.rc
│   │   │   │   ├── nntpcmn.h
│   │   │   │   ├── oleutil.cpp
│   │   │   │   ├── oleutil.h
│   │   │   │   ├── rebuild.cpp
│   │   │   │   ├── rebuild.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── server.h
│   │   │   │   ├── service.cpp
│   │   │   │   ├── service.h
│   │   │   │   ├── sessions.cpp
│   │   │   │   ├── sessions.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── version.h
│   │   │   │   ├── vroots.cpp
│   │   │   │   └── vroots.h
│   │   │   ├── core/
│   │   │   │   ├── fixprop/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── fixprop.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdinc.cpp
│   │   │   │   │   │   └── stdinc.h
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── main.bak
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.bak
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdinc.bak
│   │   │   │   │   │   ├── stdinc.cpp
│   │   │   │   │   │   ├── stdinc.h
│   │   │   │   │   │   ├── testfix.bak
│   │   │   │   │   │   └── testfix.ini
│   │   │   │   │   └── dirs
│   │   │   │   ├── flatfile/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── flatfile.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── writebuf.cpp
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── testff.cpp
│   │   │   │   │   │   └── testff.ini
│   │   │   │   │   └── dirs
│   │   │   │   ├── include/
│   │   │   │   │   ├── artglbs.h
│   │   │   │   │   ├── article.h
│   │   │   │   │   ├── artutil.h
│   │   │   │   │   ├── baseheap.h
│   │   │   │   │   ├── cbuffer.h
│   │   │   │   │   ├── cfeed.h
│   │   │   │   │   ├── ddroplst.h
│   │   │   │   │   ├── dirnot.h
│   │   │   │   │   ├── drvid.h
│   │   │   │   │   ├── fixprop.h
│   │   │   │   │   ├── fixprop.inl
│   │   │   │   │   ├── frmstore.h
│   │   │   │   │   ├── fromclnt.h
│   │   │   │   │   ├── frommstr.h
│   │   │   │   │   ├── frompeer.h
│   │   │   │   │   ├── gcache.h
│   │   │   │   │   ├── group.h
│   │   │   │   │   ├── grouplst.h
│   │   │   │   │   ├── grouplst.inl
│   │   │   │   │   ├── hashentr.h
│   │   │   │   │   ├── ihash.h
│   │   │   │   │   ├── inetamsg.mc
│   │   │   │   │   ├── infeed.h
│   │   │   │   │   ├── instwpex.h
│   │   │   │   │   ├── instwrap.h
│   │   │   │   │   ├── isrpcexp.h
│   │   │   │   │   ├── jetobj.h
│   │   │   │   │   ├── nntpbag.h
│   │   │   │   │   ├── nntpbld.h
│   │   │   │   │   ├── nntpcons.h
│   │   │   │   │   ├── nntperr.h
│   │   │   │   │   ├── nntpfilt.idl
│   │   │   │   │   ├── nntpmacr.h
│   │   │   │   │   ├── nntpmeta.h
│   │   │   │   │   ├── nntpret.h
│   │   │   │   │   ├── nntps.h
│   │   │   │   │   ├── nntptype.h
│   │   │   │   │   ├── nntputil.h
│   │   │   │   │   ├── nntpvr.h
│   │   │   │   │   ├── nwstree.h
│   │   │   │   │   ├── parse.h
│   │   │   │   │   ├── pcparse.h
│   │   │   │   │   ├── pcstring.h
│   │   │   │   │   ├── propbag.h
│   │   │   │   │   ├── props.h
│   │   │   │   │   ├── ptable.h
│   │   │   │   │   ├── rtscan.h
│   │   │   │   │   ├── seostrm.h
│   │   │   │   │   ├── sfromcl.h
│   │   │   │   │   ├── smtpdll.h
│   │   │   │   │   ├── syncomp.h
│   │   │   │   │   ├── tigdflts.h
│   │   │   │   │   ├── tigmem.h
│   │   │   │   │   ├── tigtypes.h
│   │   │   │   │   ├── timeconv.h
│   │   │   │   │   ├── watchci.h
│   │   │   │   │   ├── wildmat.h
│   │   │   │   │   └── xover.h
│   │   │   │   ├── propbag/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── propbag.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── testprop.cpp
│   │   │   │   │   │   └── testprop.ini
│   │   │   │   │   └── dirs
│   │   │   │   ├── rtscan2/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rtscan.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── tstscan.cpp
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   ├── driver/
│   │   │   │   ├── nntpfs/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── admmacro.h
│   │   │   │   │   │   ├── dllmain.cpp
│   │   │   │   │   │   ├── fsdirwlk.cpp
│   │   │   │   │   │   ├── fsdriver.h
│   │   │   │   │   │   ├── fsprep.cpp
│   │   │   │   │   │   ├── fsthrd.h
│   │   │   │   │   │   ├── fsutil.cpp
│   │   │   │   │   │   ├── fsutil.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── nntpfs.aps
│   │   │   │   │   │   ├── nntpfs.cpp
│   │   │   │   │   │   ├── nntpfs.def
│   │   │   │   │   │   ├── nntpfs.idl
│   │   │   │   │   │   ├── nntpfs.rc
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   └── stdafx.rgs
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── makefile
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── idl/
│   │   │   │   ├── nntpdrv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── nntpdrv.cpp
│   │   │   │   │   ├── nntpdrv.def
│   │   │   │   │   ├── nntpdrv.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── isrpc/
│   │   │   │   ├── isrpc.cxx
│   │   │   │   ├── isrpc.def
│   │   │   │   ├── isrpc.hxx
│   │   │   │   ├── isrpc.rc
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── nntpapi/
│   │   │   │   ├── makefile
│   │   │   │   ├── nntpapi.def
│   │   │   │   ├── nntpapi.rc
│   │   │   │   ├── nntpbind.c
│   │   │   │   ├── nntpstub.c
│   │   │   │   ├── nntpsubs.c
│   │   │   │   ├── rpcutil.c
│   │   │   │   └── sources
│   │   │   ├── nntpctrs/
│   │   │   │   ├── debug.h
│   │   │   │   ├── makefile
│   │   │   │   ├── nnictrs.bat
│   │   │   │   ├── nnrctrs.bat
│   │   │   │   ├── nntpctrs.def
│   │   │   │   ├── nntpctrs.h
│   │   │   │   ├── nntpctrs.ini
│   │   │   │   ├── nntpctrs.rc
│   │   │   │   ├── nntpctrs.reg
│   │   │   │   ├── nntpdata.c
│   │   │   │   ├── nntpdata.h
│   │   │   │   ├── perfmsg.h
│   │   │   │   ├── perfnntp.cxx
│   │   │   │   ├── perfutil.c
│   │   │   │   ├── perfutil.h
│   │   │   │   └── sources
│   │   │   ├── nntpmib/
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mib.c
│   │   │   │   ├── mib.h
│   │   │   │   ├── mib.rc
│   │   │   │   ├── nntpmib.def
│   │   │   │   └── sources
│   │   │   ├── search/
│   │   │   │   ├── faildrive/
│   │   │   │   │   ├── fail.h
│   │   │   │   │   ├── fail_i.c
│   │   │   │   │   ├── fail_p.c
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   └── makefile
│   │   │   │   ├── offquery/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── offquery.cpp
│   │   │   │   │   └── offquery.h
│   │   │   │   ├── qrydb/
│   │   │   │   │   ├── admmacro.h
│   │   │   │   │   ├── asptlb5.h
│   │   │   │   │   ├── guids.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── meta2.cpp
│   │   │   │   │   ├── meta2.def
│   │   │   │   │   ├── meta2.idl
│   │   │   │   │   ├── meta2.rc
│   │   │   │   │   ├── metakey.cpp
│   │   │   │   │   ├── metakey.h
│   │   │   │   │   ├── name.cpp
│   │   │   │   │   ├── name.h
│   │   │   │   │   ├── req.cpp
│   │   │   │   │   ├── req.h
│   │   │   │   │   ├── req.rgs
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── qryobj/
│   │   │   │   │   ├── asptlb5.h
│   │   │   │   │   ├── core.cpp
│   │   │   │   │   ├── core.h
│   │   │   │   │   ├── mail.cpp
│   │   │   │   │   ├── mail.h
│   │   │   │   │   ├── name.cpp
│   │   │   │   │   ├── name.h
│   │   │   │   │   ├── news.cpp
│   │   │   │   │   ├── news.h
│   │   │   │   │   ├── qry.cpp
│   │   │   │   │   ├── qry.h
│   │   │   │   │   ├── qry.rgs
│   │   │   │   │   ├── regop.cpp
│   │   │   │   │   ├── regop.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── search.aps
│   │   │   │   │   ├── search.clw
│   │   │   │   │   ├── search.cpp
│   │   │   │   │   ├── search.def
│   │   │   │   │   ├── search.dsp
│   │   │   │   │   ├── search.dsw
│   │   │   │   │   ├── search.idl
│   │   │   │   │   ├── search.mak
│   │   │   │   │   ├── search.ncb
│   │   │   │   │   ├── search.opt
│   │   │   │   │   ├── search.plg
│   │   │   │   │   ├── search.rc
│   │   │   │   │   ├── search.tlb
│   │   │   │   │   ├── searchps.def
│   │   │   │   │   ├── searchps.mk
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── svrapi.cpp
│   │   │   │   │   └── svrapi.h
│   │   │   │   ├── qryobj2/
│   │   │   │   │   ├── asptlb.h
│   │   │   │   │   ├── asptlb5.h
│   │   │   │   │   ├── fail.cpp
│   │   │   │   │   ├── fail.def
│   │   │   │   │   ├── fail.idl
│   │   │   │   │   ├── fail.rc
│   │   │   │   │   ├── failps.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── ss.cpp
│   │   │   │   │   ├── ss.h
│   │   │   │   │   ├── ss.rgs
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── redist/
│   │   │   │   │   ├── asp/
│   │   │   │   │   │   ├── images/
│   │   │   │   │   │   │   ├── edit.gif
│   │   │   │   │   │   │   ├── gnback.gif
│   │   │   │   │   │   │   ├── iisnav.gif
│   │   │   │   │   │   │   ├── ism.gif
│   │   │   │   │   │   │   ├── ismhd.gif
│   │   │   │   │   │   │   ├── logo.gif
│   │   │   │   │   │   │   ├── new.gif
│   │   │   │   │   │   │   └── next.gif
│   │   │   │   │   │   ├── add.asp
│   │   │   │   │   │   ├── addres.asp
│   │   │   │   │   │   ├── admin.asp
│   │   │   │   │   │   ├── adminres.asp
│   │   │   │   │   │   ├── blank.htm
│   │   │   │   │   │   ├── default.asp
│   │   │   │   │   │   ├── edit.asp
│   │   │   │   │   │   ├── editres.asp
│   │   │   │   │   │   ├── ixqlang.htm
│   │   │   │   │   │   ├── srcbd.asp
│   │   │   │   │   │   ├── srcdflt.asp
│   │   │   │   │   │   ├── srchd.asp
│   │   │   │   │   │   └── srcmenu.asp
│   │   │   │   │   ├── samples/
│   │   │   │   │   │   ├── navbar.htm
│   │   │   │   │   │   └── nntpqry.asp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── template/
│   │   │   │   │   ├── big.tem
│   │   │   │   │   └── small.tem
│   │   │   │   ├── utest/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.vc
│   │   │   │   │   ├── meta2.h
│   │   │   │   │   ├── meta2_i.c
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── search.h
│   │   │   │   │   └── search_i.c
│   │   │   │   └── makefile
│   │   │   ├── server/
│   │   │   │   ├── article/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── artcore.cpp
│   │   │   │   │   │   ├── artutil.cpp
│   │   │   │   │   │   ├── datetime.cxx
│   │   │   │   │   │   ├── frmstore.cpp
│   │   │   │   │   │   ├── globals.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mapfile.cpp
│   │   │   │   │   │   ├── nntpcons.h
│   │   │   │   │   │   ├── nntpmacr.h
│   │   │   │   │   │   ├── nntpret.cpp
│   │   │   │   │   │   ├── nntpstr.cpp
│   │   │   │   │   │   ├── pcparse.cpp
│   │   │   │   │   │   ├── pcstring.cpp
│   │   │   │   │   │   ├── smtpdll.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdinc.cpp
│   │   │   │   │   │   ├── stdinc.h
│   │   │   │   │   │   ├── tigmem.cpp
│   │   │   │   │   │   └── timeconv.cpp
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── testart.cpp
│   │   │   │   │   └── dirs
│   │   │   │   ├── cbuffer/
│   │   │   │   │   ├── cbuffer.cpp
│   │   │   │   │   ├── gcache.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdinc.cpp
│   │   │   │   │   └── stdinc.h
│   │   │   │   ├── dirnot/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── cretryq.cxx
│   │   │   │   │   │   ├── cretryq.hxx
│   │   │   │   │   │   ├── dirnot.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── dirwatch.cpp
│   │   │   │   │   │   ├── dirwatch.ini
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── hash/
│   │   │   │   │   ├── cachetst/
│   │   │   │   │   │   ├── cachetst.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── histtest/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── nntptest.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── modhash/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── modhash.cpp
│   │   │   │   │   │   └── modhash.ini
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── nntphash.cpp
│   │   │   │   │   │   ├── nntphash.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── xhash.cpp
│   │   │   │   │   ├── xtest/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── xtest.cpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── makefile
│   │   │   │   ├── heap/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── baseheap.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── heaptst.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── makefile
│   │   │   │   ├── mapfile/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mapfile.cpp
│   │   │   │   │   ├── mapfile.h
│   │   │   │   │   └── sources
│   │   │   │   ├── newstree/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── group.cpp
│   │   │   │   │   │   ├── grpiter.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── newstree.cpp
│   │   │   │   │   │   ├── nntpbag.cpp
│   │   │   │   │   │   ├── nntpvr.cpp
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdinc.cpp
│   │   │   │   │   │   └── stdinc.h
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── testnt.cpp
│   │   │   │   │   │   └── testnt.ini
│   │   │   │   │   └── dirs
│   │   │   │   ├── nntpbld2/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nntpbld.cpp
│   │   │   │   │   ├── nntpbld.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── nntpdbg/
│   │   │   │   │   ├── dbgnntp.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── nntpdbg.def
│   │   │   │   │   ├── nntpdbg.rc
│   │   │   │   │   ├── nntpdbgp.h
│   │   │   │   │   └── sources
│   │   │   │   ├── post/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── article.cpp
│   │   │   │   │   │   ├── fromclnt.cpp
│   │   │   │   │   │   ├── frommstr.cpp
│   │   │   │   │   │   ├── frompeer.cpp
│   │   │   │   │   │   ├── infeed.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── nntpdisp.idl
│   │   │   │   │   │   ├── nntpsupp.cpp
│   │   │   │   │   │   ├── seodisp.cpp
│   │   │   │   │   │   ├── seodisp.h
│   │   │   │   │   │   ├── seomsg.cpp
│   │   │   │   │   │   ├── sfromcl.cpp
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdinc.cpp
│   │   │   │   │   │   └── stdinc.h
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── artsupp.cpp
│   │   │   │   │   │   ├── cfeed.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── newwild.cpp
│   │   │   │   │   │   ├── nnpost.cpp
│   │   │   │   │   │   ├── nntpsrvi.h
│   │   │   │   │   │   ├── stdinc.cpp
│   │   │   │   │   │   ├── stdinc.h
│   │   │   │   │   │   └── wildmat.h
│   │   │   │   │   └── dirs
│   │   │   │   ├── search/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── parse.cpp
│   │   │   │   │   │   ├── parsxpat.cpp
│   │   │   │   │   │   ├── pch.cxx
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── doquery/
│   │   │   │   │   │   │   ├── doquery.cpp
│   │   │   │   │   │   │   ├── fname2id.cpp
│   │   │   │   │   │   │   ├── fname2id.h
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── qryxlate/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── qryxlate.cpp
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   └── dirs
│   │   │   │   │   └── dirs
│   │   │   │   ├── seo/
│   │   │   │   │   ├── cmsg/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── msg.cpp
│   │   │   │   │   │   ├── props.cpp
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── ddrop/
│   │   │   │   │   │   ├── ddrop.cpp
│   │   │   │   │   │   ├── ddrop.def
│   │   │   │   │   │   ├── ddrop.idl
│   │   │   │   │   │   ├── ddrop.rc
│   │   │   │   │   │   ├── dllmain.cpp
│   │   │   │   │   │   ├── filter.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── makefile.vc
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── regbind.cmd
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   └── stdafx.rgs
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── dllmain.cpp
│   │   │   │   │   │   ├── filter.h
│   │   │   │   │   │   ├── filttest.cpp
│   │   │   │   │   │   ├── filttest.def
│   │   │   │   │   │   ├── filttest.idl
│   │   │   │   │   │   ├── filttest.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── nntpadmt.cpp
│   │   │   │   │   │   ├── nntpadmt.h
│   │   │   │   │   │   ├── nntpmsgt.cpp
│   │   │   │   │   │   ├── nntpmsgt.h
│   │   │   │   │   │   ├── nntpseot.cpp
│   │   │   │   │   │   ├── nntpseot.h
│   │   │   │   │   │   ├── regutest.cmd
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   └── stdafx.rgs
│   │   │   │   │   └── dirs
│   │   │   │   ├── server/
│   │   │   │   │   ├── addon.h
│   │   │   │   │   ├── adminmb.cxx
│   │   │   │   │   ├── artsupp.cpp
│   │   │   │   │   ├── boot.cpp
│   │   │   │   │   ├── cfeed.cpp
│   │   │   │   │   ├── chkhash.h
│   │   │   │   │   ├── cio.cpp
│   │   │   │   │   ├── cio.h
│   │   │   │   │   ├── cio.inl
│   │   │   │   │   ├── commands.cpp
│   │   │   │   │   ├── commands.h
│   │   │   │   │   ├── commands.inl
│   │   │   │   │   ├── connect.cxx
│   │   │   │   │   ├── cservic.cpp
│   │   │   │   │   ├── cservice.h
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── expire.cpp
│   │   │   │   │   ├── expire.h
│   │   │   │   │   ├── feedmgr.cpp
│   │   │   │   │   ├── feedmgr.h
│   │   │   │   │   ├── feedq.cpp
│   │   │   │   │   ├── feedq.h
│   │   │   │   │   ├── iisnntp.cxx
│   │   │   │   │   ├── io.cpp
│   │   │   │   │   ├── io.h
│   │   │   │   │   ├── io.inl
│   │   │   │   │   ├── iterator.inl
│   │   │   │   │   ├── lockq.cpp
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── newsgrp.cpp
│   │   │   │   │   ├── newsgrp.h
│   │   │   │   │   ├── newsgrp.inl
│   │   │   │   │   ├── newstree.cpp
│   │   │   │   │   ├── newwild.cpp
│   │   │   │   │   ├── nnprocs.h
│   │   │   │   │   ├── nntpdata.cpp
│   │   │   │   │   ├── nntpdata.h
│   │   │   │   │   ├── nntpdisp.idl
│   │   │   │   │   ├── nntpinst.cxx
│   │   │   │   │   ├── nntpinst.hxx
│   │   │   │   │   ├── nntpinst.inl
│   │   │   │   │   ├── nntpmsg.mak
│   │   │   │   │   ├── nntpmsg.mc
│   │   │   │   │   ├── nntpsrvi.cpp
│   │   │   │   │   ├── nntpsrvi.h
│   │   │   │   │   ├── nntpsvc.def
│   │   │   │   │   ├── nntpsvc2.rc
│   │   │   │   │   ├── nscphack.cpp
│   │   │   │   │   ├── outfeed.cpp
│   │   │   │   │   ├── outfeed.h
│   │   │   │   │   ├── packet.cpp
│   │   │   │   │   ├── packet.h
│   │   │   │   │   ├── packet.inl
│   │   │   │   │   ├── passthru.cpp
│   │   │   │   │   ├── pcache.h
│   │   │   │   │   ├── persistc.cpp
│   │   │   │   │   ├── persistc.h
│   │   │   │   │   ├── queue.cpp
│   │   │   │   │   ├── queue.h
│   │   │   │   │   ├── queue.inl
│   │   │   │   │   ├── rebuild.cpp
│   │   │   │   │   ├── rebuild.h
│   │   │   │   │   ├── resource.c
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rpcex.cxx
│   │   │   │   │   ├── session.h
│   │   │   │   │   ├── session.inl
│   │   │   │   │   ├── smtpcli.cpp
│   │   │   │   │   ├── smtpcli.h
│   │   │   │   │   ├── smtpdll.cpp
│   │   │   │   │   ├── socket.cpp
│   │   │   │   │   ├── sortlist.h
│   │   │   │   │   ├── sortlist.inl
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sslmsgs.h
│   │   │   │   │   ├── state.cpp
│   │   │   │   │   ├── svcadm.cpp
│   │   │   │   │   ├── svcbuild.cpp
│   │   │   │   │   ├── svcfeeds.cpp
│   │   │   │   │   ├── svcgroup.cpp
│   │   │   │   │   ├── svcsess.cpp
│   │   │   │   │   ├── svcstat.cpp
│   │   │   │   │   ├── svcsupp.cpp
│   │   │   │   │   ├── svcvroot.cpp
│   │   │   │   │   ├── svcxpire.cpp
│   │   │   │   │   ├── tigris.cpp
│   │   │   │   │   ├── tigris.hxx
│   │   │   │   │   ├── toclient.cpp
│   │   │   │   │   ├── toclient.h
│   │   │   │   │   ├── tomaster.h
│   │   │   │   │   └── wildmat.h
│   │   │   │   ├── utest/
│   │   │   │   │   ├── article/
│   │   │   │   │   │   ├── samples/
│   │   │   │   │   │   │   ├── basic.art
│   │   │   │   │   │   │   ├── headdup.art
│   │   │   │   │   │   │   ├── incom.art
│   │   │   │   │   │   │   ├── messval.art
│   │   │   │   │   │   │   ├── messval2.art
│   │   │   │   │   │   │   ├── newsdup.art
│   │   │   │   │   │   │   ├── nobody.art
│   │   │   │   │   │   │   ├── nohead.art
│   │   │   │   │   │   │   ├── nosub.art
│   │   │   │   │   │   │   ├── path0.art
│   │   │   │   │   │   │   ├── raw.art
│   │   │   │   │   │   │   ├── subval.art
│   │   │   │   │   │   │   └── toomany.art
│   │   │   │   │   │   ├── artrun.bat
│   │   │   │   │   │   ├── arttest.cpp
│   │   │   │   │   │   ├── arttest.rc
│   │   │   │   │   │   ├── expect.log
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── article2/
│   │   │   │   │   │   ├── masters/
│   │   │   │   │   │   │   ├── biggap.art
│   │   │   │   │   │   │   ├── gapline.art
│   │   │   │   │   │   │   ├── gplnfl.art
│   │   │   │   │   │   │   ├── mangle.art
│   │   │   │   │   │   │   ├── nochang.art
│   │   │   │   │   │   │   ├── onlygap.art
│   │   │   │   │   │   │   ├── onlyline.art
│   │   │   │   │   │   │   ├── shorter.art
│   │   │   │   │   │   │   ├── smallgap.art
│   │   │   │   │   │   │   ├── toomany.art
│   │   │   │   │   │   │   └── xover1.art
│   │   │   │   │   │   ├── art2run.bat
│   │   │   │   │   │   ├── expect.log
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mangtest.cpp
│   │   │   │   │   │   ├── mangtest.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── article3/
│   │   │   │   │   │   ├── masters/
│   │   │   │   │   │   │   ├── 8bit.art
│   │   │   │   │   │   │   ├── badtab.art
│   │   │   │   │   │   │   ├── client.art
│   │   │   │   │   │   │   ├── dupdate.art
│   │   │   │   │   │   │   ├── fixit.art
│   │   │   │   │   │   │   ├── from.art
│   │   │   │   │   │   │   ├── full.art
│   │   │   │   │   │   │   ├── newmess.art
│   │   │   │   │   │   │   ├── newpath.art
│   │   │   │   │   │   │   ├── nodate.art
│   │   │   │   │   │   │   ├── nofrom.art
│   │   │   │   │   │   │   ├── nonews.art
│   │   │   │   │   │   │   ├── nospace.art
│   │   │   │   │   │   │   ├── nosub.art
│   │   │   │   │   │   │   ├── one.art
│   │   │   │   │   │   │   ├── rmhost.art
│   │   │   │   │   │   │   └── rmname.art
│   │   │   │   │   │   ├── art3run.bat
│   │   │   │   │   │   ├── clnttest.cpp
│   │   │   │   │   │   ├── clnttest.rc
│   │   │   │   │   │   ├── expect.log
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── chkhash/
│   │   │   │   │   │   ├── chkhash.h
│   │   │   │   │   │   ├── chkhash.rc
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rebuild.cpp
│   │   │   │   │   │   ├── scan.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── cmap/
│   │   │   │   │   │   ├── addon.cpp
│   │   │   │   │   │   ├── addon.h
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mapfile.cpp
│   │   │   │   │   │   ├── mapfile.h
│   │   │   │   │   │   ├── moderatr.cpp
│   │   │   │   │   │   ├── moderatr.h
│   │   │   │   │   │   ├── rw.cpp
│   │   │   │   │   │   ├── rw.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── ddroplst/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   └── makefile
│   │   │   │   │   ├── delaux/
│   │   │   │   │   │   ├── delaux.rc
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── drvstrs/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── stress.cpp
│   │   │   │   │   ├── hashadd/
│   │   │   │   │   │   ├── hashadd.rc
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── hashme/
│   │   │   │   │   │   ├── hashme.rc
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── hashview/
│   │   │   │   │   │   ├── hashview.rc
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   └── sec.h
│   │   │   │   │   ├── install/
│   │   │   │   │   │   ├── main.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── instssl/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── memtest/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── memtest.cpp
│   │   │   │   │   │   ├── memtest.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── random/
│   │   │   │   │   │   ├── good.cpp
│   │   │   │   │   │   └── main.cpp
│   │   │   │   │   ├── rcancel/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   └── makefile
│   │   │   │   │   ├── rdrop/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   └── makefile
│   │   │   │   │   ├── rexpire/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── rexpire.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── rfeed/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── rfeed.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── rfind/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── rfind.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── rgroup/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── rgroup.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── rserver/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── rserver.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── rsess/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── rsess.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── seccli/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── seccli.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── secsrv/
│   │   │   │   │   │   ├── buffer.cxx
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── ssl/
│   │   │   │   │   │   ├── buffer.cxx
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── ssltest/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── ssltest.mak
│   │   │   │   │   │   ├── ssltest.mdp
│   │   │   │   │   │   └── ssltest.rc
│   │   │   │   │   ├── tigstart/
│   │   │   │   │   │   ├── buffer.cxx
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mapfile.cpp
│   │   │   │   │   │   ├── mapfile.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── tigstart.rc
│   │   │   │   │   ├── xover/
│   │   │   │   │   │   ├── buffer.cxx
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── buffer.cxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── makefile
│   │   │   │   ├── watchci/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── watchci.cpp
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── wildmat/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── newwild.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── xover/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── xcache.cpp
│   │   │   │   │   │   ├── xoveridx.cpp
│   │   │   │   │   │   └── xoverimp.h
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── xidxtest.cpp
│   │   │   │   │   └── dirs
│   │   │   │   ├── dirs
│   │   │   │   ├── makefile
│   │   │   │   ├── msntigin.mak
│   │   │   │   ├── msntigin.mdp
│   │   │   │   └── sources.inc
│   │   │   ├── snmp/
│   │   │   │   ├── makefile
│   │   │   │   ├── nntp.mib
│   │   │   │   ├── nntpmib.bin
│   │   │   │   └── sources
│   │   │   ├── clean.bat
│   │   │   ├── dirlist.txt
│   │   │   ├── dirs
│   │   │   ├── import.h
│   │   │   ├── import.idl
│   │   │   ├── nntp.inc
│   │   │   ├── nntpsvc.acf
│   │   │   ├── nntpsvc.idl
│   │   │   └── readme.txt
│   │   ├── nsepm/
│   │   │   ├── makefile
│   │   │   ├── map.cxx
│   │   │   ├── map.hxx
│   │   │   ├── nsepimp.hxx
│   │   │   ├── nsepm.cxx
│   │   │   ├── nsepm.def
│   │   │   ├── nsepm.hxx
│   │   │   ├── nsepm.rc
│   │   │   ├── refb.cxx
│   │   │   └── sources
│   │   ├── restart/
│   │   │   ├── cmdline/
│   │   │   │   ├── iisrsta.cxx
│   │   │   │   ├── iisrsta.rc
│   │   │   │   ├── iisrstam.mc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── iisrsta/
│   │   │   │   ├── common.c
│   │   │   │   ├── common.h
│   │   │   │   ├── dcomperm.cpp
│   │   │   │   ├── dcomperm.h
│   │   │   │   ├── enummod.c
│   │   │   │   ├── iisrestart.cpp
│   │   │   │   ├── iisrestart.h
│   │   │   │   ├── iisrestart.rgs
│   │   │   │   ├── iisrsta.cpp
│   │   │   │   ├── iisrsta.def
│   │   │   │   ├── iisrsta.rc
│   │   │   │   ├── iisrsta.rgs
│   │   │   │   ├── iisrstam.mc
│   │   │   │   ├── iisrstaps.def
│   │   │   │   ├── inetdbgp.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── interfac/
│   │   │   │   ├── iisrsta.idl
│   │   │   │   ├── iisrsta.rc
│   │   │   │   ├── iisrstap.def
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── smtp/
│   │   │   ├── adminsso/
│   │   │   │   ├── utest/
│   │   │   │   │   ├── vb/
│   │   │   │   │   │   ├── admin.frm
│   │   │   │   │   │   ├── admin.vbp
│   │   │   │   │   │   ├── admin.vbw
│   │   │   │   │   │   ├── alias.frm
│   │   │   │   │   │   ├── dl.frm
│   │   │   │   │   │   ├── domain.frm
│   │   │   │   │   │   ├── main.frm
│   │   │   │   │   │   ├── metabase.frm
│   │   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   │   ├── service.frm
│   │   │   │   │   │   ├── sessions.frm
│   │   │   │   │   │   ├── user.frm
│   │   │   │   │   │   ├── virsvr.frm
│   │   │   │   │   │   └── vroot.frm
│   │   │   │   │   └── wsh/
│   │   │   │   │       ├── del_inst.vbs
│   │   │   │   │       ├── dump.vbs
│   │   │   │   │       ├── enum_inst.vbs
│   │   │   │   │       └── new_inst.vbs
│   │   │   │   ├── admin.cpp
│   │   │   │   ├── admin.h
│   │   │   │   ├── alias.cpp
│   │   │   │   ├── alias.h
│   │   │   │   ├── binding.cpp
│   │   │   │   ├── binding.h
│   │   │   │   ├── dl.cpp
│   │   │   │   ├── dl.h
│   │   │   │   ├── domain.cpp
│   │   │   │   ├── domain.h
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── ipaccess.cpp
│   │   │   │   ├── ipaccess.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── metafact.cpp
│   │   │   │   ├── metafact.h
│   │   │   │   ├── metautil.cpp
│   │   │   │   ├── metautil.h
│   │   │   │   ├── oleutil.cpp
│   │   │   │   ├── oleutil.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rtsrc.cpp
│   │   │   │   ├── rtsrc.h
│   │   │   │   ├── service.cpp
│   │   │   │   ├── service.h
│   │   │   │   ├── sessions.cpp
│   │   │   │   ├── sessions.h
│   │   │   │   ├── smtpadm.cpp
│   │   │   │   ├── smtpadm.def
│   │   │   │   ├── smtpadm.rc
│   │   │   │   ├── smtpcmn.h
│   │   │   │   ├── smtpprop.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── user.cpp
│   │   │   │   ├── user.h
│   │   │   │   ├── vdir.cpp
│   │   │   │   ├── vdir.h
│   │   │   │   ├── version.h
│   │   │   │   ├── virsvr.cpp
│   │   │   │   ├── virsvr.h
│   │   │   │   ├── webhelp.cpp
│   │   │   │   └── webhelp.h
│   │   │   ├── aqueue/
│   │   │   │   ├── advqueue/
│   │   │   │   │   ├── aqadmsvr.cpp
│   │   │   │   │   ├── aqadmsvr.h
│   │   │   │   │   ├── aqdbgcnt.cpp
│   │   │   │   │   ├── aqdbgcnt.h
│   │   │   │   │   ├── aqinst.cpp
│   │   │   │   │   ├── aqinst.h
│   │   │   │   │   ├── aqnotify.h
│   │   │   │   │   ├── aqprecmp.cpp
│   │   │   │   │   ├── aqprecmp.h
│   │   │   │   │   ├── aqreg.cpp
│   │   │   │   │   ├── aqreg.h
│   │   │   │   │   ├── aqroute.h
│   │   │   │   │   ├── aqrpcsvr.cpp
│   │   │   │   │   ├── aqrpcsvr.h
│   │   │   │   │   ├── aqsize.h
│   │   │   │   │   ├── aqstats.cpp
│   │   │   │   │   ├── aqstats.h
│   │   │   │   │   ├── aqueue.cpp
│   │   │   │   │   ├── aqueue.def
│   │   │   │   │   ├── aqueue.rc
│   │   │   │   │   ├── aqutil.cpp
│   │   │   │   │   ├── aqutil.h
│   │   │   │   │   ├── asncwrkq.cpp
│   │   │   │   │   ├── asncwrkq.h
│   │   │   │   │   ├── asyncq.cpp
│   │   │   │   │   ├── asyncq.h
│   │   │   │   │   ├── asyncq.inl
│   │   │   │   │   ├── atl.cpp
│   │   │   │   │   ├── bitmap.cpp
│   │   │   │   │   ├── bitmap.h
│   │   │   │   │   ├── cmt.h
│   │   │   │   │   ├── connmgr.cpp
│   │   │   │   │   ├── connmgr.h
│   │   │   │   │   ├── consched.cpp
│   │   │   │   │   ├── consched.h
│   │   │   │   │   ├── dbgilock.h
│   │   │   │   │   ├── dcontext.cpp
│   │   │   │   │   ├── dcontext.h
│   │   │   │   │   ├── defdlvrq.cpp
│   │   │   │   │   ├── defdlvrq.h
│   │   │   │   │   ├── destmsgq.cpp
│   │   │   │   │   ├── destmsgq.h
│   │   │   │   │   ├── domain.cpp
│   │   │   │   │   ├── domain.h
│   │   │   │   │   ├── domcfg.cpp
│   │   │   │   │   ├── domcfg.h
│   │   │   │   │   ├── dsnevent.h
│   │   │   │   │   ├── failmsgq.cpp
│   │   │   │   │   ├── failmsgq.h
│   │   │   │   │   ├── fifoqimp.h
│   │   │   │   │   ├── intrnlqa.idl
│   │   │   │   │   ├── linkmsgq.cpp
│   │   │   │   │   ├── linkmsgq.h
│   │   │   │   │   ├── localq.cpp
│   │   │   │   │   ├── localq.h
│   │   │   │   │   ├── mailadmq.cpp
│   │   │   │   │   ├── mailadmq.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   ├── msgguid.cpp
│   │   │   │   │   ├── msgguid.h
│   │   │   │   │   ├── msgref.cpp
│   │   │   │   │   ├── msgref.h
│   │   │   │   │   ├── ntpch.cpp
│   │   │   │   │   ├── phatq.rc
│   │   │   │   │   ├── propstrm.cpp
│   │   │   │   │   ├── propstrm.h
│   │   │   │   │   ├── qwiklist.cpp
│   │   │   │   │   ├── qwiklist.h
│   │   │   │   │   ├── qwiktime.cpp
│   │   │   │   │   ├── qwiktime.h
│   │   │   │   │   ├── refstr.cpp
│   │   │   │   │   ├── refstr.h
│   │   │   │   │   ├── shutdown.cpp
│   │   │   │   │   ├── shutdown.h
│   │   │   │   │   ├── smproute.cpp
│   │   │   │   │   ├── smproute.h
│   │   │   │   │   ├── smtpconn.cpp
│   │   │   │   │   ├── smtpconn.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── testmapfn.h
│   │   │   │   ├── aqadmin/
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── activeds.tlb
│   │   │   │   │   │   ├── aqadm.cpp
│   │   │   │   │   │   ├── aqadm.h
│   │   │   │   │   │   ├── aqadm.rc
│   │   │   │   │   │   ├── aqadmin.def
│   │   │   │   │   │   ├── aqmsg.cpp
│   │   │   │   │   │   ├── aqmsg.h
│   │   │   │   │   │   ├── aqrpcstb.cpp
│   │   │   │   │   │   ├── aqrpcstb.h
│   │   │   │   │   │   ├── dllmain.cpp
│   │   │   │   │   │   ├── enumlink.cpp
│   │   │   │   │   │   ├── enumlink.h
│   │   │   │   │   │   ├── enumlnkq.cpp
│   │   │   │   │   │   ├── enumlnkq.h
│   │   │   │   │   │   ├── enummsgs.cpp
│   │   │   │   │   │   ├── enummsgs.h
│   │   │   │   │   │   ├── linkq.cpp
│   │   │   │   │   │   ├── linkq.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.rgs
│   │   │   │   │   │   ├── stdatl.cpp
│   │   │   │   │   │   ├── stdinc.h
│   │   │   │   │   │   ├── vsaqadm.cpp
│   │   │   │   │   │   ├── vsaqadm.h
│   │   │   │   │   │   ├── vsaqlink.cpp
│   │   │   │   │   │   └── vsaqlink.h
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── aqadmcli/
│   │   │   │   │   │   │   ├── aqadmcli.cpp
│   │   │   │   │   │   │   ├── aqadmcli.h
│   │   │   │   │   │   │   ├── aqadmcli.rc
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── stdinc.h
│   │   │   │   │   │   │   ├── util.cpp
│   │   │   │   │   │   │   └── util.h
│   │   │   │   │   │   └── dirs
│   │   │   │   │   └── dirs
│   │   │   │   ├── aqdbgext/
│   │   │   │   │   ├── aqdbgext.cpp
│   │   │   │   │   ├── aqdbgext.def
│   │   │   │   │   ├── aqdbgext.h
│   │   │   │   │   ├── aqdbgext.rc
│   │   │   │   │   ├── aqdumps.cpp
│   │   │   │   │   ├── fifoqdbg.cpp
│   │   │   │   │   ├── fifoqdbg.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── cat/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── catconfig.h
│   │   │   │   │   │   ├── catdebug.h
│   │   │   │   │   │   ├── catdefs.h
│   │   │   │   │   │   ├── catglobals.h
│   │   │   │   │   │   ├── catperf.h
│   │   │   │   │   │   ├── cattype.h
│   │   │   │   │   │   ├── catutil.h
│   │   │   │   │   │   ├── cbifmgr.h
│   │   │   │   │   │   ├── ccat.h
│   │   │   │   │   │   ├── ccataddr.h
│   │   │   │   │   │   ├── ccatfn.h
│   │   │   │   │   │   ├── ccatrecip.h
│   │   │   │   │   │   ├── ccatsender.h
│   │   │   │   │   │   ├── icatitem.h
│   │   │   │   │   │   ├── icatlistresolve.h
│   │   │   │   │   │   ├── icatmailmsgs.h
│   │   │   │   │   │   ├── icatparam.h
│   │   │   │   │   │   ├── icatprops.h
│   │   │   │   │   │   ├── idstore.h
│   │   │   │   │   │   ├── ldapstr.h
│   │   │   │   │   │   └── spinlock.h
│   │   │   │   │   ├── ldapstor/
│   │   │   │   │   │   ├── asyncctx.cpp
│   │   │   │   │   │   ├── asyncctx.h
│   │   │   │   │   │   ├── cnfgmgr.cpp
│   │   │   │   │   │   ├── cnfgmgr.h
│   │   │   │   │   │   ├── globals.h
│   │   │   │   │   │   ├── icatasync.cpp
│   │   │   │   │   │   ├── icatasync.h
│   │   │   │   │   │   ├── icatasyncctx.h
│   │   │   │   │   │   ├── icatitemattr.cpp
│   │   │   │   │   │   ├── icatitemattr.h
│   │   │   │   │   │   ├── icatqueries.cpp
│   │   │   │   │   │   ├── icatqueries.h
│   │   │   │   │   │   ├── ldapconn.cpp
│   │   │   │   │   │   ├── ldapconn.h
│   │   │   │   │   │   ├── ldapdl.cpp
│   │   │   │   │   │   ├── ldapdl.h
│   │   │   │   │   │   ├── ldapstor.cpp
│   │   │   │   │   │   ├── ldapstor.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── ntpch.cpp
│   │   │   │   │   │   ├── pldapwrap.h
│   │   │   │   │   │   ├── precomp.cpp
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   ├── schema.cpp
│   │   │   │   │   │   ├── schema.h
│   │   │   │   │   │   ├── schema.ini
│   │   │   │   │   │   ├── simparray.cpp
│   │   │   │   │   │   ├── simparray.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── spinlock.cpp
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── address.cpp
│   │   │   │   │   │   ├── address.h
│   │   │   │   │   │   ├── cat.cpp
│   │   │   │   │   │   ├── catdebug.cpp
│   │   │   │   │   │   ├── catglobals.cpp
│   │   │   │   │   │   ├── catguid.cpp
│   │   │   │   │   │   ├── cbifmgr.cpp
│   │   │   │   │   │   ├── ccat.cpp
│   │   │   │   │   │   ├── ccataddr.cpp
│   │   │   │   │   │   ├── ccatrecip.cpp
│   │   │   │   │   │   ├── ccatsender.cpp
│   │   │   │   │   │   ├── comdll.cpp
│   │   │   │   │   │   ├── comdll.h
│   │   │   │   │   │   ├── icatitem.cpp
│   │   │   │   │   │   ├── icatlistresolve.cpp
│   │   │   │   │   │   ├── icatmailmsgs.cpp
│   │   │   │   │   │   ├── icatparam.cpp
│   │   │   │   │   │   ├── icatprops.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── ntpch.cpp
│   │   │   │   │   │   ├── precomp.cpp
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   ├── registry.cpp
│   │   │   │   │   │   ├── registry.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── catcons/
│   │   │   │   │   │   │   ├── catcntrs/
│   │   │   │   │   │   │   │   ├── catcntrs.def
│   │   │   │   │   │   │   │   ├── catcntrs.ini
│   │   │   │   │   │   │   │   ├── catcntrs.reg
│   │   │   │   │   │   │   │   ├── catctrs.rc
│   │   │   │   │   │   │   │   ├── install.cmd
│   │   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   │   ├── perfcat.cpp
│   │   │   │   │   │   │   │   ├── perfcc.h
│   │   │   │   │   │   │   │   ├── perfutil.h
│   │   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   │   └── sym.h
│   │   │   │   │   │   │   ├── perf/
│   │   │   │   │   │   │   │   ├── dl.txt
│   │   │   │   │   │   │   │   ├── go.cmd
│   │   │   │   │   │   │   │   ├── inbound.txt
│   │   │   │   │   │   │   │   └── outbound.txt
│   │   │   │   │   │   │   ├── setup/
│   │   │   │   │   │   │   │   ├── catsetup.cpp
│   │   │   │   │   │   │   │   ├── catsetup.h
│   │   │   │   │   │   │   │   ├── ldaptest.cpp
│   │   │   │   │   │   │   │   ├── ldaptest.h
│   │   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── src/
│   │   │   │   │   │   │   │   ├── catcons.cpp
│   │   │   │   │   │   │   │   ├── catcons.h
│   │   │   │   │   │   │   │   ├── ccdomain.cpp
│   │   │   │   │   │   │   │   ├── ccdomain.h
│   │   │   │   │   │   │   │   ├── ismtpsvr.cpp
│   │   │   │   │   │   │   │   ├── ismtpsvr.h
│   │   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   └── dirs
│   │   │   │   │   │   ├── perfshar/
│   │   │   │   │   │   │   ├── cperfman.cpp
│   │   │   │   │   │   │   ├── cperfman.h
│   │   │   │   │   │   │   ├── csharmem.cpp
│   │   │   │   │   │   │   ├── csharmem.h
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── perfskel.cpp
│   │   │   │   │   │   │   ├── perfskel.h
│   │   │   │   │   │   │   ├── perfutil.c
│   │   │   │   │   │   │   ├── perfutil.h
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   └── dirs
│   │   │   │   │   └── dirs
│   │   │   │   ├── dsnsink/
│   │   │   │   │   ├── b64octet.cpp
│   │   │   │   │   ├── b64octet.h
│   │   │   │   │   ├── dsn_utf7.cpp
│   │   │   │   │   ├── dsn_utf7.h
│   │   │   │   │   ├── dsnbuff.cpp
│   │   │   │   │   ├── dsnbuff.h
│   │   │   │   │   ├── dsnconv.h
│   │   │   │   │   ├── dsnsink.cpp
│   │   │   │   │   ├── dsntext.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── precomp.cpp
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   ├── aqadmrpc.idl
│   │   │   │   │   ├── aqincs.h
│   │   │   │   │   ├── aqinit.h
│   │   │   │   │   ├── aqintrnl.idl
│   │   │   │   │   ├── aqmem.h
│   │   │   │   │   ├── cat.h
│   │   │   │   │   ├── dsnlang.h
│   │   │   │   │   ├── dsnsink.h
│   │   │   │   │   ├── fifoq.h
│   │   │   │   │   ├── hshroute.h
│   │   │   │   │   ├── imcplat.h
│   │   │   │   │   └── retrsink.h
│   │   │   │   ├── retrsink/
│   │   │   │   │   ├── hashentr.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── precomp.cpp
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── retrinc.h
│   │   │   │   │   ├── retryq.cxx
│   │   │   │   │   ├── retryq.h
│   │   │   │   │   ├── rhash.cxx
│   │   │   │   │   ├── rhash.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── timemath.h
│   │   │   │   ├── aqueue.inc
│   │   │   │   ├── clean.bat
│   │   │   │   └── dirs
│   │   │   ├── inc/
│   │   │   │   ├── envdef.h
│   │   │   │   ├── ims.h
│   │   │   │   ├── inetamsg.mc
│   │   │   │   ├── isapiext.hxx
│   │   │   │   ├── isrpc.hxx
│   │   │   │   ├── isrpcexp.h
│   │   │   │   ├── msg.h
│   │   │   │   ├── pbagstm.h
│   │   │   │   ├── props.h
│   │   │   │   ├── ptable.h
│   │   │   │   ├── regsink.h
│   │   │   │   ├── route.h
│   │   │   │   ├── seoext.h
│   │   │   │   ├── smtpapi.h
│   │   │   │   ├── smtpdata.h
│   │   │   │   ├── smtpext.h
│   │   │   │   ├── smtps.h
│   │   │   │   ├── smtptype.h
│   │   │   │   ├── stream.h
│   │   │   │   └── timemath.h
│   │   │   ├── seo/
│   │   │   │   ├── mseodisp/
│   │   │   │   │   ├── catparams.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── newwild.cpp
│   │   │   │   │   ├── seodisp.cpp
│   │   │   │   │   ├── seodisp.h
│   │   │   │   │   ├── seomgr.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── wildmat.cpp
│   │   │   │   │   └── wildmat.h
│   │   │   │   └── dirs
│   │   │   ├── server/
│   │   │   │   ├── account.cxx
│   │   │   │   ├── admin.cxx
│   │   │   │   ├── admin.hxx
│   │   │   │   ├── adns.cpp
│   │   │   │   ├── aqstore.cxx
│   │   │   │   ├── aqstore.hxx
│   │   │   │   ├── asyncmx.cxx
│   │   │   │   ├── asyncmx.hxx
│   │   │   │   ├── base64.cxx
│   │   │   │   ├── base64.hxx
│   │   │   │   ├── buildq.cxx
│   │   │   │   ├── buildq.hxx
│   │   │   │   ├── cbuffer.h
│   │   │   │   ├── cleanback.h
│   │   │   │   ├── conn.cxx
│   │   │   │   ├── conn.hxx
│   │   │   │   ├── connect.cxx
│   │   │   │   ├── cpropbag.cxx
│   │   │   │   ├── cpropbag.h
│   │   │   │   ├── dirnot.cxx
│   │   │   │   ├── dirnot.hxx
│   │   │   │   ├── dropdir.cxx
│   │   │   │   ├── dropdir.hxx
│   │   │   │   ├── errorlog.hxx
│   │   │   │   ├── findiis.cxx
│   │   │   │   ├── findiis.hxx
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── globals.h
│   │   │   │   ├── headers.cxx
│   │   │   │   ├── headers.hxx
│   │   │   │   ├── iissmtp.cxx
│   │   │   │   ├── isrpc.cxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── pe_dispi.cxx
│   │   │   │   ├── pe_dispi.hxx
│   │   │   │   ├── pe_out.cxx
│   │   │   │   ├── pe_out.hxx
│   │   │   │   ├── pe_supp.cxx
│   │   │   │   ├── pe_supp.hxx
│   │   │   │   ├── queue.cxx
│   │   │   │   ├── queue.hxx
│   │   │   │   ├── registry.cxx
│   │   │   │   ├── remoteq.cxx
│   │   │   │   ├── remoteq.hxx
│   │   │   │   ├── resource.h
│   │   │   │   ├── rpcex.cxx
│   │   │   │   ├── rpcmain.cxx
│   │   │   │   ├── shash.cxx
│   │   │   │   ├── shash.hxx
│   │   │   │   ├── smtpcli.cxx
│   │   │   │   ├── smtpcli.hxx
│   │   │   │   ├── smtpdata.h
│   │   │   │   ├── smtpdef.h
│   │   │   │   ├── smtpdns.cxx
│   │   │   │   ├── smtpdns.hxx
│   │   │   │   ├── smtpinc.h
│   │   │   │   ├── smtpinst.cxx
│   │   │   │   ├── smtpinst.hxx
│   │   │   │   ├── smtpmsg.mc
│   │   │   │   ├── smtpout.cxx
│   │   │   │   ├── smtpout.hxx
│   │   │   │   ├── smtpproc.h
│   │   │   │   ├── smtpsvc.def
│   │   │   │   ├── smtpsvc2.rc
│   │   │   │   ├── smtpsvr.cpp
│   │   │   │   ├── smtpsvr.h
│   │   │   │   ├── sockutil.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── spinlock.cpp
│   │   │   │   ├── spinlock.h
│   │   │   │   ├── stats.cxx
│   │   │   │   ├── stats.hxx
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── strcscmp.cxx
│   │   │   │   ├── svcstat.cpp
│   │   │   │   ├── timeconv.cxx
│   │   │   │   └── timeconv.h
│   │   │   ├── smtpapi/
│   │   │   │   ├── makefile
│   │   │   │   ├── rpcutil.c
│   │   │   │   ├── smtpapi.def
│   │   │   │   ├── smtpapi.rc
│   │   │   │   ├── smtpbind.c
│   │   │   │   ├── smtpstub.c
│   │   │   │   ├── smtpsubs.c
│   │   │   │   └── sources
│   │   │   ├── smtpctrs/
│   │   │   │   ├── makefile
│   │   │   │   ├── perfmsg.h
│   │   │   │   ├── perfsmtp.c
│   │   │   │   ├── perfutil.c
│   │   │   │   ├── perfutil.h
│   │   │   │   ├── smtpctrs.def
│   │   │   │   ├── smtpctrs.h
│   │   │   │   ├── smtpctrs.ini
│   │   │   │   ├── smtpctrs.rc
│   │   │   │   ├── smtpctrs.reg
│   │   │   │   ├── smtpdata.c
│   │   │   │   ├── smtpictr.bat
│   │   │   │   ├── smtprctr.bat
│   │   │   │   └── sources
│   │   │   ├── smtpdbg/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── smtpdbg.cpp
│   │   │   │   ├── smtpdbg.def
│   │   │   │   ├── smtpdbg.h
│   │   │   │   ├── smtpdbg.rc
│   │   │   │   ├── smtpdump.cpp
│   │   │   │   ├── smtpflds.h
│   │   │   │   └── sources
│   │   │   ├── smtpmd/
│   │   │   │   ├── admutil.cpp
│   │   │   │   ├── admutil.h
│   │   │   │   ├── admutil.rc
│   │   │   │   ├── ansimeta.cpp
│   │   │   │   ├── ansimeta.h
│   │   │   │   ├── jd_misc.cpp
│   │   │   │   ├── jd_misc.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tables.cpp
│   │   │   │   ├── tables.h
│   │   │   │   └── vptool.cpp
│   │   │   ├── smtpmib/
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mib.c
│   │   │   │   ├── mib.h
│   │   │   │   ├── mib.rc
│   │   │   │   ├── smtpmib.def
│   │   │   │   └── sources
│   │   │   ├── snmp/
│   │   │   │   ├── dummy.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── smtp.mib
│   │   │   │   └── sources
│   │   │   ├── storedrv/
│   │   │   │   ├── atl.cpp
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── driver.rgs
│   │   │   │   ├── enum.rgs
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── ntff.cpp
│   │   │   │   ├── ntfs.cpp
│   │   │   │   ├── ntfs.h
│   │   │   │   ├── ntfsdrct.h
│   │   │   │   ├── ntfsdrct.ini
│   │   │   │   ├── ntfsdrv.def
│   │   │   │   ├── ntfsdrv.rc
│   │   │   │   ├── perf.cpp
│   │   │   │   ├── perf.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   └── stream.rgs
│   │   │   ├── swbadm/
│   │   │   │   └── images/
│   │   │   │       ├── about.gif
│   │   │   │       ├── access.gif
│   │   │   │       ├── back.gif
│   │   │   │       ├── blank.gif
│   │   │   │       ├── blankl.gif
│   │   │   │       ├── brws.gif
│   │   │   │       ├── cert.gif
│   │   │   │       ├── checkoff.gif
│   │   │   │       ├── checkon.gif
│   │   │   │       ├── cncl.gif
│   │   │   │       ├── comp.gif
│   │   │   │       ├── comp0.gif
│   │   │   │       ├── comp1.gif
│   │   │   │       ├── comp2.gif
│   │   │   │       ├── comp3.gif
│   │   │   │       ├── comp4.gif
│   │   │   │       ├── cont.gif
│   │   │   │       ├── dir0.gif
│   │   │   │       ├── dir2.gif
│   │   │   │       ├── dir4.gif
│   │   │   │       ├── doc.gif
│   │   │   │       ├── drct.gif
│   │   │   │       ├── edit.gif
│   │   │   │       ├── ftp0.gif
│   │   │   │       ├── ftp2.gif
│   │   │   │       ├── ftp4.gif
│   │   │   │       ├── ftpprop.gif
│   │   │   │       ├── globe.gif
│   │   │   │       ├── gnback.gif
│   │   │   │       ├── gnicabou.gif
│   │   │   │       ├── gniccncl.gif
│   │   │   │       ├── gniccomg.gif
│   │   │   │       ├── gniccoms.gif
│   │   │   │       ├── gnicdis.gif
│   │   │   │       ├── gnicdoc.gif
│   │   │   │       ├── gnicdown.gif
│   │   │   │       ├── gnicdsal.gif
│   │   │   │       ├── gnicedit.gif
│   │   │   │       ├── gnichelp.gif
│   │   │   │       ├── gnickey.gif
│   │   │   │       ├── gniclock.gif
│   │   │   │       ├── gniclogo.gif
│   │   │   │       ├── gnicnew.gif
│   │   │   │       ├── gnicnext.gif
│   │   │   │       ├── gnicok.gif
│   │   │   │       ├── gnicprev.gif
│   │   │   │       ├── gnicrefr.gif
│   │   │   │       ├── gnicremv.gif
│   │   │   │       ├── gnicroll.gif
│   │   │   │       ├── gnicsave.gif
│   │   │   │       ├── gnictoc0.gif
│   │   │   │       ├── gnictoc1.gif
│   │   │   │       ├── gnictoc2.gif
│   │   │   │       ├── gnicttl.gif
│   │   │   │       ├── gnicup.gif
│   │   │   │       ├── handshk.gif
│   │   │   │       ├── help.gif
│   │   │   │       ├── iisnav.gif
│   │   │   │       ├── ism.gif
│   │   │   │       ├── ismhd.gif
│   │   │   │       ├── key.gif
│   │   │   │       ├── line.gif
│   │   │   │       ├── loading.gif
│   │   │   │       ├── lock.gif
│   │   │   │       ├── logo.gif
│   │   │   │       ├── mime.gif
│   │   │   │       ├── minus.gif
│   │   │   │       ├── minusl.gif
│   │   │   │       ├── new.gif
│   │   │   │       ├── next.gif
│   │   │   │       ├── off.gif
│   │   │   │       ├── ok.gif
│   │   │   │       ├── on.gif
│   │   │   │       ├── open.gif
│   │   │   │       ├── pause.gif
│   │   │   │       ├── plus.gif
│   │   │   │       ├── plusl.gif
│   │   │   │       ├── radiooff.gif
│   │   │   │       ├── radioon.gif
│   │   │   │       ├── refr.gif
│   │   │   │       ├── remv.gif
│   │   │   │       ├── roll.gif
│   │   │   │       ├── rte.gif
│   │   │   │       ├── save.gif
│   │   │   │       ├── slideron.gif
│   │   │   │       ├── slidersp.gif
│   │   │   │       ├── slidrend.gif
│   │   │   │       ├── slidroff.gif
│   │   │   │       ├── smallkey.gif
│   │   │   │       ├── space.gif
│   │   │   │       ├── stop.gif
│   │   │   │       ├── tabline.gif
│   │   │   │       ├── tabottom.gif
│   │   │   │       ├── tabs.gif
│   │   │   │       ├── tbasp.gif
│   │   │   │       ├── tbasp0.gif
│   │   │   │       ├── tbisapi.gif
│   │   │   │       ├── tbother.gif
│   │   │   │       ├── updir.gif
│   │   │   │       ├── vbscript.gif
│   │   │   │       ├── vdir0.gif
│   │   │   │       ├── vdir2.gif
│   │   │   │       ├── vdir4.gif
│   │   │   │       ├── www0.gif
│   │   │   │       ├── www2.gif
│   │   │   │       ├── www4.gif
│   │   │   │       └── wwwprop.gif
│   │   │   ├── webadm/
│   │   │   │   └── mcis/
│   │   │   │       ├── smadvhd.asp
│   │   │   │       ├── smbld.asp
│   │   │   │       ├── smbox.asp
│   │   │   │       ├── smdir.asp
│   │   │   │       ├── smdired.asp
│   │   │   │       ├── smdirhd.asp
│   │   │   │       ├── smdirls.asp
│   │   │   │       ├── smdistb.asp
│   │   │   │       ├── smmnums.asp
│   │   │   │       ├── smmnuns.asp
│   │   │   │       └── smtree.asp
│   │   │   ├── webhlpr/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── webhlpr.cpp
│   │   │   │   └── webhlpr.h
│   │   │   ├── clean.bat
│   │   │   ├── dirs
│   │   │   ├── import.h
│   │   │   ├── import.idl
│   │   │   ├── smtp.inc
│   │   │   ├── smtpsvc.acf
│   │   │   └── smtpsvc.idl
│   │   ├── staxcore/
│   │   │   ├── admin/
│   │   │   │   ├── admcmn/
│   │   │   │   │   ├── admcmn.h
│   │   │   │   │   ├── admerr.cpp
│   │   │   │   │   ├── admerr.h
│   │   │   │   │   ├── admmacro.h
│   │   │   │   │   ├── adsimp.inl
│   │   │   │   │   ├── adsimpl.cpp
│   │   │   │   │   ├── adsimpl.h
│   │   │   │   │   ├── adsmacro.h
│   │   │   │   │   ├── cdispmgr.cxx
│   │   │   │   │   ├── cdispmgr.hxx
│   │   │   │   │   ├── cmacro.h
│   │   │   │   │   ├── cmultisz.cpp
│   │   │   │   │   ├── cmultisz.h
│   │   │   │   │   ├── fsmacro.h
│   │   │   │   │   ├── guids.cpp
│   │   │   │   │   ├── intf.hxx
│   │   │   │   │   ├── iprops.hxx
│   │   │   │   │   ├── macro.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── metakey.cpp
│   │   │   │   │   ├── metakey.h
│   │   │   │   │   ├── regmacro.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── u2detect.cpp
│   │   │   │   │   └── u2detect.h
│   │   │   │   ├── adsiisex/
│   │   │   │   │   ├── adsiisex.cpp
│   │   │   │   │   ├── adsiisex.def
│   │   │   │   │   ├── adsiisex.hxx
│   │   │   │   │   ├── adsiisex.rc
│   │   │   │   │   ├── binding.idl
│   │   │   │   │   ├── guids.cpp
│   │   │   │   │   ├── imapadm.idl
│   │   │   │   │   ├── ipaccess.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── pop3adm.idl
│   │   │   │   │   ├── rtsrc.idl
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── asynccon/
│   │   │   │   ├── src/
│   │   │   │   │   ├── asynccon.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ntqio.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── basetrac/
│   │   │   │   ├── dbgext/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tracext.cpp
│   │   │   │   │   └── tracext.def
│   │   │   │   ├── lib/
│   │   │   │   │   ├── basetrac.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── blockmgr/
│   │   │   │   ├── blockmgr.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── cache2/
│   │   │   │   ├── src/
│   │   │   │   │   ├── cache2.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── utest/
│   │   │   │   │   ├── c2test.cpp
│   │   │   │   │   ├── c2test.ini
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── cmmprops/
│   │   │   │   ├── cmmprops.cpp
│   │   │   │   ├── cmmsprop.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── codepageconvert/
│   │   │   │   ├── codepageconvert.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── crchash/
│   │   │   │   ├── crchash.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cstream/
│   │   │   │   ├── utest/
│   │   │   │   │   ├── cstrmtst.cpp
│   │   │   │   │   ├── cstrmtst.dsp
│   │   │   │   │   ├── cstrmtst.dsw
│   │   │   │   │   ├── cstrmtst.ncb
│   │   │   │   │   ├── cstrmtst.opt
│   │   │   │   │   ├── cstrmtst.plg
│   │   │   │   │   └── makefile
│   │   │   │   ├── cstream.cpp
│   │   │   │   ├── cstream.dsp
│   │   │   │   ├── cstream.dsw
│   │   │   │   ├── cstream.ncb
│   │   │   │   ├── cstream.opt
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dbgdumpx/
│   │   │   │   ├── extdemdl/
│   │   │   │   │   ├── extdemdl.cpp
│   │   │   │   │   ├── extdemdl.def
│   │   │   │   │   ├── extdemdl.h
│   │   │   │   │   ├── extdemdl.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── extdemex/
│   │   │   │   │   ├── extdemex.cpp
│   │   │   │   │   ├── extdemex.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dbgdumpx.c
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   └── sources
│   │   │   ├── domhash/
│   │   │   │   ├── _domhash.cpp
│   │   │   │   ├── _domhash.h
│   │   │   │   ├── domhash.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── evntwrap/
│   │   │   │   ├── src/
│   │   │   │   │   ├── evntwrap.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── utest/
│   │   │   │   │   ├── ewtest.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── export/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── fcache2/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── fcachdll.def
│   │   │   │   │   ├── fcachdll.rc
│   │   │   │   │   ├── fcache.cpp
│   │   │   │   │   ├── fcachimp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── namecach.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── dotstuff/
│   │   │   │   │   ├── dotstuff.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dottest/
│   │   │   │   │   ├── dottest.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── sdcache/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sdcache.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── sdtest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sdtest.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── testdll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── testdll.cpp
│   │   │   │   │   └── testdll.def
│   │   │   │   ├── utestexe/
│   │   │   │   │   ├── fcexe.cpp
│   │   │   │   │   ├── fcexe.ini
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── dotstuff.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sdcache.h
│   │   │   │   └── testdll.h
│   │   │   ├── fhashex/
│   │   │   │   ├── test/
│   │   │   │   │   ├── checks
│   │   │   │   │   ├── fhashex.cpp
│   │   │   │   │   ├── fhashex.ini
│   │   │   │   │   ├── inserts
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── test.ini
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── gethost/
│   │   │   │   ├── gethost.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── hashmap/
│   │   │   │   ├── src/
│   │   │   │   │   ├── crchash.cpp
│   │   │   │   │   ├── crchash.h
│   │   │   │   │   ├── directry.cpp
│   │   │   │   │   ├── directry.h
│   │   │   │   │   ├── hashinln.h
│   │   │   │   │   ├── hashmacr.h
│   │   │   │   │   ├── hashmap.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pageent.cpp
│   │   │   │   │   ├── pageent.h
│   │   │   │   │   ├── rw.cpp
│   │   │   │   │   ├── rw.h
│   │   │   │   │   ├── scan.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── utest/
│   │   │   │   │   ├── hashtest.rc
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── testhash.ini
│   │   │   │   │   └── tstrhmap.h
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── ifilter/
│   │   │   │   ├── mimefilt/
│   │   │   │   │   ├── utest/
│   │   │   │   │   │   ├── install.cmd
│   │   │   │   │   │   ├── simple.nws
│   │   │   │   │   │   ├── test.cmd
│   │   │   │   │   │   ├── wemb_mpm.nws
│   │   │   │   │   │   ├── wemb_uue.nws
│   │   │   │   │   │   ├── xls_mpm.nws
│   │   │   │   │   │   └── xls_uue.nws
│   │   │   │   │   ├── _mfilt.dsp
│   │   │   │   │   ├── _mfilt.dsw
│   │   │   │   │   ├── _mfilt.ncb
│   │   │   │   │   ├── _mfilt.opt
│   │   │   │   │   ├── cfactory.h
│   │   │   │   │   ├── cmf.cpp
│   │   │   │   │   ├── cmf.h
│   │   │   │   │   ├── cmfbase.cpp
│   │   │   │   │   ├── cmfbase.h
│   │   │   │   │   ├── cmfpf.cpp
│   │   │   │   │   ├── cmfpstm.cpp
│   │   │   │   │   ├── def_guid.cpp
│   │   │   │   │   ├── def_guid.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mime_filter_{b3f97ac6-fd67-4762-92f1-f626e517b007}.sld
│   │   │   │   │   ├── mimefilt.cpp
│   │   │   │   │   ├── mimefilt.def
│   │   │   │   │   ├── mimefilt.h
│   │   │   │   │   ├── mimefilt.rc
│   │   │   │   │   ├── regutil.cpp
│   │   │   │   │   ├── regutil.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── ver.h
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── imalcspy/
│   │   │   │   ├── heapdet.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── imsg/
│   │   │   │   ├── imsg.cpp
│   │   │   │   ├── imsg.def
│   │   │   │   ├── imsg.idl
│   │   │   │   ├── imsg.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── iruuid/
│   │   │   │   ├── acptntfy.idl
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── isquery/
│   │   │   │   ├── src/
│   │   │   │   │   ├── isquery.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── utest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── testqry.cpp
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── mailmsg/
│   │   │   │   ├── cthrdapp/
│   │   │   │   │   ├── crnddata.cpp
│   │   │   │   │   ├── crnddata.h
│   │   │   │   │   ├── cthdutil.cpp
│   │   │   │   │   ├── cthdutil.h
│   │   │   │   │   ├── cthrdapp.cpp
│   │   │   │   │   ├── cthrdapp.h
│   │   │   │   │   ├── macros.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── parsearg.cpp
│   │   │   │   │   ├── parsearg.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── thrdpool.cpp
│   │   │   │   │   └── thrdpool.h
│   │   │   │   ├── dll/
│   │   │   │   │   ├── atl.cpp
│   │   │   │   │   ├── mailmsg.cpp
│   │   │   │   │   ├── mailmsg.def
│   │   │   │   │   ├── mailmsg.rc
│   │   │   │   │   ├── mailmsg.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── msg.cpp
│   │   │   │   │   ├── msg.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── doc/
│   │   │   │   │   └── i386/
│   │   │   │   │       ├── autodoc.exe
│   │   │   │   │       ├── autodoc.fts
│   │   │   │   │       └── autodoc.hlp
│   │   │   │   ├── dumpmsg/
│   │   │   │   │   ├── dumpmsg.h
│   │   │   │   │   ├── dumpmsg.rc
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mkdumpmsgheader.pl
│   │   │   │   │   └── sources
│   │   │   │   ├── lib/
│   │   │   │   │   ├── accessor.inl
│   │   │   │   │   ├── cmailmsg.cpp
│   │   │   │   │   ├── cmailmsg.h
│   │   │   │   │   ├── cmmmgmt.cpp
│   │   │   │   │   ├── cmmrcpts.cpp
│   │   │   │   │   ├── cmmutils.cpp
│   │   │   │   │   ├── cmmutils.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── msgcodes.h
│   │   │   │   │   ├── qwiklist.cpp
│   │   │   │   │   ├── qwiklist.h
│   │   │   │   │   └── sources
│   │   │   │   ├── mmdbgext/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mmdbgext.cpp
│   │   │   │   │   ├── mmdbgext.def
│   │   │   │   │   ├── mmdbgext.rc
│   │   │   │   │   ├── mmdumps.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── autodoc.fmt
│   │   │   │   ├── contents.d
│   │   │   │   ├── dirs
│   │   │   │   ├── localdoc.fmt
│   │   │   │   ├── mailmsg.d
│   │   │   │   ├── makedocs.bat
│   │   │   │   └── makedocs.mak
│   │   │   ├── makecab/
│   │   │   │   ├── infutil2/
│   │   │   │   │   ├── filefind.cpp
│   │   │   │   │   ├── filefind.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── nntp/
│   │   │   │   │   ├── ins.lst
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nntphdr.ddf
│   │   │   │   │   ├── nntphdr.inf
│   │   │   │   │   ├── nntpinf.csv
│   │   │   │   │   └── sources
│   │   │   │   ├── scripts/
│   │   │   │   │   ├── chkcab.cmd
│   │   │   │   │   ├── fixupsfc.pl
│   │   │   │   │   ├── makecab.cmd
│   │   │   │   │   ├── makecab1.cmd
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── smtp/
│   │   │   │   │   ├── ims.lst
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── smtphdr.ddf
│   │   │   │   │   ├── smtphdr.inf
│   │   │   │   │   ├── smtpinf.csv
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── nntpfilt/
│   │   │   │   ├── doc/
│   │   │   │   │   ├── nntpfilt.doc
│   │   │   │   │   ├── nntpfilt.hlp
│   │   │   │   │   ├── nntpfilt.hpj
│   │   │   │   │   └── nntpfilt.rtf
│   │   │   │   ├── autodoc.fmt
│   │   │   │   ├── contents.d
│   │   │   │   ├── makedocs.bat
│   │   │   │   ├── makedocs.mak
│   │   │   │   ├── makefile
│   │   │   │   ├── nntpfilt.cpp
│   │   │   │   ├── nntpfilt.d
│   │   │   │   ├── nntpfilt.def
│   │   │   │   ├── nntpfilt.idl
│   │   │   │   ├── nntpfilt.rc
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── perfapi/
│   │   │   │   ├── src/
│   │   │   │   │   ├── appapi.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msg00001.bin
│   │   │   │   │   ├── perfapi.c
│   │   │   │   │   ├── perfapi.def
│   │   │   │   │   ├── perfapi.rc
│   │   │   │   │   ├── perfapi.res
│   │   │   │   │   ├── perfapii.h
│   │   │   │   │   ├── perfcls.cxx
│   │   │   │   │   ├── perfcls.h
│   │   │   │   │   ├── perferr.mc
│   │   │   │   │   ├── perferr.rc
│   │   │   │   │   ├── perfmsg.h
│   │   │   │   │   ├── perfreg.c
│   │   │   │   │   ├── perfreg.h
│   │   │   │   │   ├── perfutil.c
│   │   │   │   │   ├── perfutil.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── shmem.c
│   │   │   │   │   ├── shmem.h
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── randfail/
│   │   │   │   └── randfail.txt
│   │   │   ├── regtrace/
│   │   │   │   ├── dlgconn.cpp
│   │   │   │   ├── dlgconn.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pgoutput.cpp
│   │   │   │   ├── pgoutput.h
│   │   │   │   ├── pgthread.cpp
│   │   │   │   ├── pgthread.h
│   │   │   │   ├── pgtrace.cpp
│   │   │   │   ├── pgtrace.h
│   │   │   │   ├── regsheet.cpp
│   │   │   │   ├── regsheet.h
│   │   │   │   ├── regtrace.cpp
│   │   │   │   ├── regtrace.h
│   │   │   │   ├── regtrace.ico
│   │   │   │   ├── regtrace.rc
│   │   │   │   ├── regtrace.rc2
│   │   │   │   ├── regtrdlg.cpp
│   │   │   │   ├── regtrdlg.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   ├── rw/
│   │   │   │   ├── src/
│   │   │   │   │   ├── asymlock.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rw.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── utest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rwutest.cpp
│   │   │   │   │   ├── rwutest.ini
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── rwex/
│   │   │   │   ├── makefile
│   │   │   │   ├── rwex.cpp
│   │   │   │   └── sources
│   │   │   ├── rwinst/
│   │   │   │   ├── makefile
│   │   │   │   ├── rwinst.cpp
│   │   │   │   └── sources
│   │   │   ├── rwnh/
│   │   │   │   ├── src/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rwintrnl.cpp
│   │   │   │   │   ├── rwnh.def
│   │   │   │   │   ├── rwnh.rc
│   │   │   │   │   ├── rwv3.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── utest/
│   │   │   │   │   ├── exe/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rwexe.ini
│   │   │   │   │   │   ├── rwnhtest.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── rwnhdll/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rwnhdll.cpp
│   │   │   │   │   │   ├── rwnhdll.def
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── rwnhdll.h
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── seo/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── seo.def
│   │   │   │   │   ├── seo.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── doc/
│   │   │   │   │   ├── ntx/
│   │   │   │   │   │   ├── autodoc.exe
│   │   │   │   │   │   ├── autodoc.fts
│   │   │   │   │   │   └── autodoc.hlp
│   │   │   │   │   └── seo.hlp
│   │   │   │   ├── idl/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── seos.def
│   │   │   │   │   ├── seos.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── seolib.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── sampprnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── printer.cpp
│   │   │   │   │   ├── printer.h
│   │   │   │   │   ├── printer.rgs
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sampprnt.cpp
│   │   │   │   │   ├── sampprnt.def
│   │   │   │   │   ├── sampprnt.idl
│   │   │   │   │   ├── sampprnt.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── stressdict/
│   │   │   │   │   ├── enum_all
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── stressdict.cpp
│   │   │   │   │   └── text1.txt
│   │   │   │   ├── test/
│   │   │   │   │   ├── ddrop/
│   │   │   │   │   │   ├── dll/
│   │   │   │   │   │   │   ├── ddrops.cpp
│   │   │   │   │   │   │   ├── ddrops.def
│   │   │   │   │   │   │   ├── ddrops.idl
│   │   │   │   │   │   │   ├── ddrops.rc
│   │   │   │   │   │   │   ├── disp.cpp
│   │   │   │   │   │   │   ├── disp.h
│   │   │   │   │   │   │   ├── dispatch.cpp
│   │   │   │   │   │   │   ├── dispatch.h
│   │   │   │   │   │   │   ├── filter.cpp
│   │   │   │   │   │   │   ├── filter.h
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   │   └── stdafx.rgs
│   │   │   │   │   │   └── exe/
│   │   │   │   │   │       ├── ddrop.cpp
│   │   │   │   │   │       ├── ddrop.dat
│   │   │   │   │   │       ├── ddrop.rc
│   │   │   │   │   │       ├── makefile
│   │   │   │   │   │       ├── metainit.txt
│   │   │   │   │   │       ├── stdafx.cpp
│   │   │   │   │   │       └── stdafx.h
│   │   │   │   │   ├── ddrop2/
│   │   │   │   │   │   ├── ddrop2.cpp
│   │   │   │   │   │   ├── ddrop2.rc
│   │   │   │   │   │   ├── ddrop2.vbs
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   └── stdafx.rgs
│   │   │   │   │   └── seotlib/
│   │   │   │   │       ├── dll/
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── seotlib.def
│   │   │   │   │       │   └── seotlib.rc
│   │   │   │   │       ├── idl/
│   │   │   │   │       │   ├── makefile
│   │   │   │   │       │   ├── seotlibs.def
│   │   │   │   │       │   └── seotlibs.rc
│   │   │   │   │       ├── makefile
│   │   │   │   │       ├── resource.h
│   │   │   │   │       ├── seotlib.cpp
│   │   │   │   │       ├── seotlib.idl
│   │   │   │   │       ├── stdafx.cpp
│   │   │   │   │       ├── stdafx.h
│   │   │   │   │       └── stdafx.rgs
│   │   │   │   ├── testsrv/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── testsrv.ico
│   │   │   │   │   │   └── testsrv.rc2
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── testsrv.cpp
│   │   │   │   │   ├── testsrv.h
│   │   │   │   │   ├── testsrv.rc
│   │   │   │   │   ├── testsrvdlg.cpp
│   │   │   │   │   └── testsrvdlg.h
│   │   │   │   ├── autodoc.fmt
│   │   │   │   ├── contents.d
│   │   │   │   ├── dirs
│   │   │   │   ├── dispatch.cpp
│   │   │   │   ├── dispatch.h
│   │   │   │   ├── events.cpp
│   │   │   │   ├── events.h
│   │   │   │   ├── gmoniker.cpp
│   │   │   │   ├── gmoniker.h
│   │   │   │   ├── hack.h
│   │   │   │   ├── item.cpp
│   │   │   │   ├── item.h
│   │   │   │   ├── makedocs.bat
│   │   │   │   ├── makedocs.mak
│   │   │   │   ├── makefile
│   │   │   │   ├── membag.cpp
│   │   │   │   ├── membag.h
│   │   │   │   ├── metabag.cpp
│   │   │   │   ├── metabag.h
│   │   │   │   ├── mimebag.cpp
│   │   │   │   ├── mimebag.h
│   │   │   │   ├── regprop.cpp
│   │   │   │   ├── regprop.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── router.cpp
│   │   │   │   ├── router.h
│   │   │   │   ├── seo.cpp
│   │   │   │   ├── seo.d
│   │   │   │   ├── seo.def
│   │   │   │   ├── seo.rc
│   │   │   │   ├── seodefs.h
│   │   │   │   ├── seolock.cpp
│   │   │   │   ├── seolock.h
│   │   │   │   ├── seomap.h
│   │   │   │   ├── seoutil.cpp
│   │   │   │   ├── seoxtree.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── stdafx.rgs
│   │   │   │   ├── stream.cpp
│   │   │   │   ├── stream.h
│   │   │   │   ├── subdict.cpp
│   │   │   │   └── subdict.h
│   │   │   ├── setup/
│   │   │   │   ├── browsedi.h
│   │   │   │   ├── const.h
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── docs.bmp
│   │   │   │   ├── dummy.cpp
│   │   │   │   ├── elem.cpp
│   │   │   │   ├── elem.h
│   │   │   │   ├── helper.cpp
│   │   │   │   ├── helper.h
│   │   │   │   ├── imsinsnt.def
│   │   │   │   ├── initapp.cpp
│   │   │   │   ├── initapp.h
│   │   │   │   ├── k2suite.h
│   │   │   │   ├── license.cpp
│   │   │   │   ├── log.cpp
│   │   │   │   ├── log.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mdentry.cpp
│   │   │   │   ├── mdentry.h
│   │   │   │   ├── mdkey.cpp
│   │   │   │   ├── mdkey.h
│   │   │   │   ├── mycomput.h
│   │   │   │   ├── ndmgr.h
│   │   │   │   ├── netlogon.cpp
│   │   │   │   ├── nntp.bmp
│   │   │   │   ├── nntp.cpp
│   │   │   │   ├── offline.cpp
│   │   │   │   ├── regctrl.cpp
│   │   │   │   ├── regctrl.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── registry.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── runadmin.cpp
│   │   │   │   ├── seoutils.cpp
│   │   │   │   ├── setup.def
│   │   │   │   ├── setup.rc
│   │   │   │   ├── smtp.bmp
│   │   │   │   ├── smtp.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cxx
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── svc.cpp
│   │   │   │   ├── utils.cpp
│   │   │   │   ├── utils.h
│   │   │   │   ├── wizpages.cpp
│   │   │   │   └── wizpages.h
│   │   │   ├── shuttle/
│   │   │   │   ├── cdescrip.cpp
│   │   │   │   ├── cobjid.cpp
│   │   │   │   ├── cpool.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pxpacket.cpp
│   │   │   │   └── sources
│   │   │   ├── simauth2/
│   │   │   │   ├── encode.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── simauth.cpp
│   │   │   │   └── sources
│   │   │   ├── simssl2/
│   │   │   │   ├── credcach.cxx
│   │   │   │   ├── credcach.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── simssl.cpp
│   │   │   │   └── sources
│   │   │   ├── sld/
│   │   │   │   ├── _microsoft_nntp_service_component_description.htm
│   │   │   │   ├── _microsoft_smtp_service_component_description.htm
│   │   │   │   ├── makefile
│   │   │   │   ├── nntp_service_administration_{27e72af4-926b-4c6d-b8da-6f4016205523}.sld
│   │   │   │   ├── nntp_service_srv_{ac7092c9-747f-46ac-ad81-63cc8f249673}.sld
│   │   │   │   ├── smtp_service_administration_{5f4b7384-0e2d-4057-b55f-08b39d4d3d43}.sld
│   │   │   │   ├── smtp_service_pro_{fc78d5ab-ea05-46a2-ad15-c58a01152b26}.sld
│   │   │   │   ├── smtp_service_srv_{cb4224f7-2a1d-4806-9599-07af98396f69}.sld
│   │   │   │   └── sources
│   │   │   ├── smtpaddr/
│   │   │   │   ├── addr821.cxx
│   │   │   │   ├── address.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── snprfdll/
│   │   │   │   ├── exprfdll.cpp
│   │   │   │   ├── exprfdll.h
│   │   │   │   ├── exprfdll.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── snprfdll.def
│   │   │   │   └── sources
│   │   │   ├── snprflib/
│   │   │   │   ├── exprflib.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── staxmem/
│   │   │   │   ├── _exchmem.h
│   │   │   │   ├── exchmem.c
│   │   │   │   ├── exchmem.def
│   │   │   │   ├── exchmem.ini
│   │   │   │   ├── exchmem.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── mpheap.c
│   │   │   │   ├── mpheap.h
│   │   │   │   └── sources
│   │   │   ├── sync/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── sync.cxx
│   │   │   │   └── synconst.cpp
│   │   │   ├── thrdpl2/
│   │   │   │   ├── src/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── thrdpool.cpp
│   │   │   │   ├── utest/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── thrdpool/
│   │   │   │   ├── utest/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── thrdpool.cpp
│   │   │   ├── tools/
│   │   │   │   └── stbld.cmd
│   │   │   ├── trace/
│   │   │   │   ├── asynctrc.c
│   │   │   │   ├── dbgtrace.mak
│   │   │   │   ├── dbgtrace.rc
│   │   │   │   ├── freeq.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── randfail.cpp
│   │   │   │   ├── randint.h
│   │   │   │   ├── registry.c
│   │   │   │   ├── sources
│   │   │   │   └── traceint.h
│   │   │   ├── transreg/
│   │   │   │   ├── makefile
│   │   │   │   ├── registry.cxx
│   │   │   │   └── sources
│   │   │   ├── vroot/
│   │   │   │   ├── src/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mbchange.cpp
│   │   │   │   │   ├── mbchange.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdinc.h
│   │   │   │   │   ├── vroot.cpp
│   │   │   │   │   └── vrtable.cpp
│   │   │   │   ├── utest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── testvr.cpp
│   │   │   │   │   └── testvr.ini
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── clean.bat
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── svcloc/
│   │   │   ├── directry/
│   │   │   │   ├── adsiloc.cxx
│   │   │   │   ├── dump.cxx
│   │   │   │   ├── enum.cxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── main.hxx
│   │   │   │   ├── main2.cxx
│   │   │   │   ├── main3.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── schema.cxx
│   │   │   │   ├── schema2.cxx
│   │   │   │   ├── sources
│   │   │   │   └── util.cxx
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── svcdisc.c
│   │   │   ├── accslib.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dllinit.h
│   │   │   ├── global.h
│   │   │   ├── inetsloc.def
│   │   │   ├── inetsloc.rc
│   │   │   ├── makefile
│   │   │   ├── proto.h
│   │   │   ├── reg.cxx
│   │   │   ├── reg.hxx
│   │   │   ├── sources
│   │   │   ├── svcapis.cxx
│   │   │   ├── svccli.cxx
│   │   │   ├── svccom.cxx
│   │   │   ├── svcdef.h
│   │   │   ├── svcinfo.cxx
│   │   │   ├── svcinfo.hxx
│   │   │   ├── svcloc.hxx
│   │   │   ├── svcsrv.cxx
│   │   │   ├── util.cxx
│   │   │   ├── util.hxx
│   │   │   └── utilinc.hxx
│   │   ├── w3/
│   │   │   ├── cisa/
│   │   │   │   ├── atl/
│   │   │   │   │   ├── atlbase.h
│   │   │   │   │   ├── atlcom.h
│   │   │   │   │   ├── atlimpl.cpp
│   │   │   │   │   ├── atlutil.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cisatest/
│   │   │   │   │   ├── cisatest.cpp
│   │   │   │   │   ├── cisatest.def
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── foo.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── comisapi/
│   │   │   │   │   ├── cisa/
│   │   │   │   │   │   ├── cisa.cpp
│   │   │   │   │   │   ├── cisa.def
│   │   │   │   │   │   ├── cisa.rc
│   │   │   │   │   │   ├── cisaobj.cpp
│   │   │   │   │   │   ├── cisaobj.h
│   │   │   │   │   │   ├── cisap.hxx
│   │   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── cisaps/
│   │   │   │   │   │   ├── cisaps.def
│   │   │   │   │   │   ├── cisaps.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── cisa.idl
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── makefil0
│   │   │   │   ├── ecb/
│   │   │   │   │   ├── cpecb.cpp
│   │   │   │   │   ├── cpecb.def
│   │   │   │   │   ├── cpecb.idl
│   │   │   │   │   ├── cpecb.rc
│   │   │   │   │   ├── cpecbobj.cpp
│   │   │   │   │   ├── cpecbobj.h
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── dlldatax.c
│   │   │   │   │   ├── dlldatax.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── hreq/
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── dlldatax.c
│   │   │   │   │   ├── dlldatax.h
│   │   │   │   │   ├── hreq.cpp
│   │   │   │   │   ├── hreq.def
│   │   │   │   │   ├── hreq.idl
│   │   │   │   │   ├── hreq.rc
│   │   │   │   │   ├── hreqobj.cpp
│   │   │   │   │   ├── hreqobj.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── isat/
│   │   │   │   │   ├── object/
│   │   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   │   ├── isat.cpp
│   │   │   │   │   │   ├── isat.def
│   │   │   │   │   │   ├── isat.rc
│   │   │   │   │   │   ├── isatobj.cpp
│   │   │   │   │   │   ├── isatobj.hxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   ├── proxy/
│   │   │   │   │   │   ├── isatps.def
│   │   │   │   │   │   ├── isatps.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── isat.idl
│   │   │   │   │   └── makefil0
│   │   │   │   ├── isat1/
│   │   │   │   │   ├── object/
│   │   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   │   ├── dofunc.cxx
│   │   │   │   │   │   ├── dofunc.hxx
│   │   │   │   │   │   ├── isat.cpp
│   │   │   │   │   │   ├── isat.def
│   │   │   │   │   │   ├── isat.rc
│   │   │   │   │   │   ├── isatobj.cpp
│   │   │   │   │   │   ├── isatobj.hxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── stdafx.hxx
│   │   │   │   │   ├── proxy/
│   │   │   │   │   │   ├── isatps.def
│   │   │   │   │   │   ├── isatps.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── isat.idl
│   │   │   │   │   └── makefil0
│   │   │   │   ├── isattest/
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── isainst.cpp
│   │   │   │   │   ├── isainst.hxx
│   │   │   │   │   ├── isattest.cpp
│   │   │   │   │   ├── isattest.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── sobj/
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── dlldatax.c
│   │   │   │   │   ├── dlldatax.h
│   │   │   │   │   ├── formpost.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── navcol.cxx
│   │   │   │   │   ├── navcol.hxx
│   │   │   │   │   ├── rdicto.cxx
│   │   │   │   │   ├── rdicto.hxx
│   │   │   │   │   ├── reqobj.cpp
│   │   │   │   │   ├── reqobj.hxx
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── respobj.cpp
│   │   │   │   │   ├── respobj.hxx
│   │   │   │   │   ├── sobj.cpp
│   │   │   │   │   ├── sobj.def
│   │   │   │   │   ├── sobj.idl
│   │   │   │   │   ├── sobj.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── tisat1/
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── isainst.cpp
│   │   │   │   │   ├── isainst.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tisat1.cpp
│   │   │   │   │   └── tisat1.def
│   │   │   │   ├── vipinc/
│   │   │   │   │   ├── dispman.h
│   │   │   │   │   ├── spam.h
│   │   │   │   │   ├── spam_i.c
│   │   │   │   │   ├── spamcls.c
│   │   │   │   │   ├── transact.h
│   │   │   │   │   ├── txctx.h
│   │   │   │   │   ├── txctx_i.c
│   │   │   │   │   ├── utassert.h
│   │   │   │   │   ├── vipapi.h
│   │   │   │   │   └── vipattr.h
│   │   │   │   ├── dirs
│   │   │   │   └── readme.txt
│   │   │   ├── client/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── w3admin.cxx
│   │   │   │   ├── w3bind.c
│   │   │   │   ├── w3stub.c
│   │   │   │   ├── w3svapi.def
│   │   │   │   ├── w3svc.rc
│   │   │   │   └── w3svci_c_stub.c
│   │   │   ├── debug/
│   │   │   │   ├── help.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stats.c
│   │   │   │   ├── user.c
│   │   │   │   ├── w3dbg.c
│   │   │   │   ├── w3dbg.def
│   │   │   │   └── w3dbg.h
│   │   │   ├── filters/
│   │   │   │   ├── authfilt/
│   │   │   │   │   ├── authfilt.cxx
│   │   │   │   │   ├── authfilt.def
│   │   │   │   │   ├── authfilt.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cacheflt/
│   │   │   │   │   ├── asp2csp/
│   │   │   │   │   │   ├── asp2csp.asp
│   │   │   │   │   │   ├── cspb.jav
│   │   │   │   │   │   ├── makecsp.asp
│   │   │   │   │   │   ├── prop.bat
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   └── regit.cmd
│   │   │   │   │   ├── cacheflt.cxx
│   │   │   │   │   ├── cacheflt.def
│   │   │   │   │   ├── cacheflt.h
│   │   │   │   │   ├── cacheflt.rc
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── compress/
│   │   │   │   │   ├── cmdline/
│   │   │   │   │   │   ├── compress.cxx
│   │   │   │   │   │   ├── compress.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── filter/
│   │   │   │   │   │   ├── compfilt.cxx
│   │   │   │   │   │   ├── compfilt.def
│   │   │   │   │   │   ├── compfilt.rc
│   │   │   │   │   │   ├── compthrd.cxx
│   │   │   │   │   │   ├── endreq.cxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.hxx
│   │   │   │   │   │   ├── sendraw.cxx
│   │   │   │   │   │   ├── sendresp.cxx
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── urlmap.cxx
│   │   │   │   │   ├── gzip/
│   │   │   │   │   │   ├── api.c
│   │   │   │   │   │   ├── api_int.h
│   │   │   │   │   │   ├── common.h
│   │   │   │   │   │   ├── comndata.h
│   │   │   │   │   │   ├── comninit.c
│   │   │   │   │   │   ├── crc32.h
│   │   │   │   │   │   ├── defctxt.h
│   │   │   │   │   │   ├── defdata.h
│   │   │   │   │   │   ├── defgzip.h
│   │   │   │   │   │   ├── definit.c
│   │   │   │   │   │   ├── deflate.c
│   │   │   │   │   │   ├── deflate.h
│   │   │   │   │   │   ├── defmisc.c
│   │   │   │   │   │   ├── defproto.h
│   │   │   │   │   │   ├── deftree.c
│   │   │   │   │   │   ├── fastenc.h
│   │   │   │   │   │   ├── fasttbl.h
│   │   │   │   │   │   ├── fstdebug.c
│   │   │   │   │   │   ├── fstenc.c
│   │   │   │   │   │   ├── gentable.c
│   │   │   │   │   │   ├── gzip.c
│   │   │   │   │   │   ├── gzip.def
│   │   │   │   │   │   ├── gzip.rc
│   │   │   │   │   │   ├── infdata.h
│   │   │   │   │   │   ├── infdyna.c
│   │   │   │   │   │   ├── infgzip.h
│   │   │   │   │   │   ├── infinit.c
│   │   │   │   │   │   ├── infinput.c
│   │   │   │   │   │   ├── inflate.c
│   │   │   │   │   │   ├── inflate.h
│   │   │   │   │   │   ├── infmacro.h
│   │   │   │   │   │   ├── infproto.h
│   │   │   │   │   │   ├── infstatic.c
│   │   │   │   │   │   ├── inftree.c
│   │   │   │   │   │   ├── infuncmp.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.32
│   │   │   │   │   │   ├── maketbl.c
│   │   │   │   │   │   ├── maketbl.h
│   │   │   │   │   │   ├── optblock.c
│   │   │   │   │   │   ├── optdebug.c
│   │   │   │   │   │   ├── optenc.c
│   │   │   │   │   │   ├── optenc.h
│   │   │   │   │   │   ├── optfmtch.c
│   │   │   │   │   │   ├── output.c
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdblock.c
│   │   │   │   │   │   ├── stddebug.c
│   │   │   │   │   │   ├── stdenc.c
│   │   │   │   │   │   ├── stdenc.h
│   │   │   │   │   │   └── types.h
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── api.h
│   │   │   │   │   │   └── compfilt.h
│   │   │   │   │   ├── compfile.cxx
│   │   │   │   │   ├── compfilt.reg
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── init.cxx
│   │   │   │   │   ├── initcomp.bat
│   │   │   │   │   └── registry.htm
│   │   │   │   ├── homescrp/
│   │   │   │   │   ├── homescrp.c
│   │   │   │   │   ├── homescrp.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── httpspy/
│   │   │   │   │   ├── httpspy.c
│   │   │   │   │   ├── httpspy.def
│   │   │   │   │   ├── httpspy.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── md5filt/
│   │   │   │   │   ├── authfilt.cxx
│   │   │   │   │   ├── authfilt.h
│   │   │   │   │   ├── authfilt.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── md5filt.cxx
│   │   │   │   │   ├── md5filt.def
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sspdigest.cxx
│   │   │   │   │   └── sspdigest.h
│   │   │   │   ├── pa/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── raidmap.cxx
│   │   │   │   │   ├── raidmap.def
│   │   │   │   │   ├── raidmap.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── pwsdata/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pwsadmin.cxx
│   │   │   │   │   ├── pwsdata.cxx
│   │   │   │   │   ├── pwsdata.def
│   │   │   │   │   ├── pwsdata.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── redirect/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── redirect.cxx
│   │   │   │   │   ├── redirect.def
│   │   │   │   │   ├── redirect.hxx
│   │   │   │   │   ├── redirect.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── sample/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sampfilt.c
│   │   │   │   │   ├── sampfilt.def
│   │   │   │   │   ├── sampfilt.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── sspi/
│   │   │   │   │   ├── credcach.cxx
│   │   │   │   │   ├── credcach.hxx
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sspifilt.def
│   │   │   │   │   └── sspifilt.rc
│   │   │   │   └── dirs
│   │   │   ├── gateways/
│   │   │   │   ├── binsrv/
│   │   │   │   │   ├── binsrv.cxx
│   │   │   │   │   ├── binsrv.def
│   │   │   │   │   ├── binsrv.rc
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── test_bin.htm
│   │   │   │   ├── dlcsupp/
│   │   │   │   │   ├── noheader.asp
│   │   │   │   │   └── redirect.asp
│   │   │   │   ├── dlp/
│   │   │   │   │   ├── dlp.hxx
│   │   │   │   │   ├── dlp.rc
│   │   │   │   │   ├── iisdlp.def
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── ftrans/
│   │   │   │   │   ├── ftrans.c
│   │   │   │   │   ├── ftrans.def
│   │   │   │   │   ├── ftrans.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── openf.c
│   │   │   │   │   ├── openf.h
│   │   │   │   │   └── sources
│   │   │   │   ├── fwasync/
│   │   │   │   │   ├── fwasync.c
│   │   │   │   │   ├── fwasync.def
│   │   │   │   │   ├── fwasync.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── fwrite/
│   │   │   │   │   ├── fwrite.c
│   │   │   │   │   ├── fwrite.def
│   │   │   │   │   ├── fwrite.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── minimal/
│   │   │   │   │   ├── cgi.h
│   │   │   │   │   ├── cgimin.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── w3min.c
│   │   │   │   │   ├── w3min.def
│   │   │   │   │   └── w3min.rc
│   │   │   │   ├── odbc/
│   │   │   │   │   ├── decnotif.cxx
│   │   │   │   │   ├── decnotif.hxx
│   │   │   │   │   ├── httpod51.def
│   │   │   │   │   ├── httpodbc.def
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── odbcmsg.mc
│   │   │   │   │   ├── odbcpool.cxx
│   │   │   │   │   ├── odbcreq.cxx
│   │   │   │   │   ├── odbcreq.hxx
│   │   │   │   │   ├── odbcreq.rc
│   │   │   │   │   ├── qrycache.cxx
│   │   │   │   │   ├── qrycache.hxx
│   │   │   │   │   └── sources
│   │   │   │   ├── odbc_oop/
│   │   │   │   │   ├── dynodbc.c
│   │   │   │   │   ├── dynodbc.h
│   │   │   │   │   ├── globals.hxx
│   │   │   │   │   ├── httpodbc.def
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── odbcconn.cxx
│   │   │   │   │   ├── odbcconn.hxx
│   │   │   │   │   ├── odbcmsg.mc
│   │   │   │   │   ├── odbcpool.cxx
│   │   │   │   │   ├── odbcreq.cxx
│   │   │   │   │   ├── odbcreq.hxx
│   │   │   │   │   ├── odbcreq.rc
│   │   │   │   │   ├── parmlist.cxx
│   │   │   │   │   ├── parmlist.hxx
│   │   │   │   │   ├── parse.cxx
│   │   │   │   │   ├── parse.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── tcpdllp.hxx
│   │   │   │   ├── pa/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pacopy.c
│   │   │   │   │   ├── pacopy.def
│   │   │   │   │   ├── pacopy.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── probe/
│   │   │   │   │   ├── heapstat.cxx
│   │   │   │   │   ├── iisprobe.cxx
│   │   │   │   │   ├── iisprobe.def
│   │   │   │   │   ├── iisprobe.hxx
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── probe.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── worker.cxx
│   │   │   │   ├── samples/
│   │   │   │   │   ├── favlist/
│   │   │   │   │   │   ├── favlist.c
│   │   │   │   │   │   ├── favlist.def
│   │   │   │   │   │   ├── favlist.h
│   │   │   │   │   │   ├── favlist.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── srch/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── srch.cpp
│   │   │   │   │   │   ├── srch.def
│   │   │   │   │   │   ├── srch.h
│   │   │   │   │   │   ├── srch.rc
│   │   │   │   │   │   └── srchx.cpp
│   │   │   │   │   ├── volresp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── volresp.c
│   │   │   │   │   │   ├── volresp.def
│   │   │   │   │   │   └── volresp.rc
│   │   │   │   │   └── dirs
│   │   │   │   ├── ssinc/
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── config.stm
│   │   │   │   │   │   ├── echo.stm
│   │   │   │   │   │   ├── exec.stm
│   │   │   │   │   │   ├── execisa.stm
│   │   │   │   │   │   ├── execmap.stm
│   │   │   │   │   │   ├── flastmod.stm
│   │   │   │   │   │   ├── fsize.stm
│   │   │   │   │   │   ├── inc.txt
│   │   │   │   │   │   ├── ssi.doc
│   │   │   │   │   │   └── ssiguide.doc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ssinc.cxx
│   │   │   │   │   ├── ssinc.def
│   │   │   │   │   ├── ssinc.hxx
│   │   │   │   │   ├── ssinc.rc
│   │   │   │   │   ├── ssinc51.def
│   │   │   │   │   └── ssincmsg.mc
│   │   │   │   ├── ssincold/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ssibgi.cxx
│   │   │   │   │   ├── ssibgi.hxx
│   │   │   │   │   ├── ssicgi.cxx
│   │   │   │   │   ├── ssicgi.hxx
│   │   │   │   │   ├── ssinc.cxx
│   │   │   │   │   ├── ssinc.def
│   │   │   │   │   ├── ssinc.hxx
│   │   │   │   │   ├── ssinc.rc
│   │   │   │   │   └── ssincmsg.mc
│   │   │   │   ├── test/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── w3test.c
│   │   │   │   │   ├── w3test.def
│   │   │   │   │   └── w3test.rc
│   │   │   │   ├── tools/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── cgi.h
│   │   │   │   │   │   ├── cgicomm.rc
│   │   │   │   │   │   ├── dynodbc.c
│   │   │   │   │   │   ├── dynodbc.h
│   │   │   │   │   │   ├── html.c
│   │   │   │   │   │   ├── html.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dsnform/
│   │   │   │   │   │   ├── dsnform.c
│   │   │   │   │   │   ├── dsnform.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── getdrvrs/
│   │   │   │   │   │   ├── getdrvrs.c
│   │   │   │   │   │   ├── getdrvrs.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── mkilog/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mkilog.c
│   │   │   │   │   │   ├── mkilog.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── newdsn/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── newdsn.c
│   │   │   │   │   │   ├── newdsn.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── w3svci.acf
│   │   │   │   └── w3svci.idl
│   │   │   ├── iwrproxy/
│   │   │   │   ├── dlldata_stub.c
│   │   │   │   ├── iwr_i_stub.c
│   │   │   │   ├── iwr_p_stub.c
│   │   │   │   ├── iwrps.def
│   │   │   │   ├── iwrps.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wam_i_stub.c
│   │   │   │   └── wam_p_stub.c
│   │   │   ├── mib/
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── httpmb51.def
│   │   │   │   ├── httpmib.rc
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mib.c
│   │   │   │   ├── mib.h
│   │   │   │   └── sources
│   │   │   ├── perfmon/
│   │   │   │   ├── install.bat
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── perfmsg.h
│   │   │   │   ├── perfw3.cxx
│   │   │   │   ├── remove.bat
│   │   │   │   ├── sources
│   │   │   │   ├── w3ctrs.def
│   │   │   │   ├── w3ctrs.h
│   │   │   │   ├── w3ctrs.ini
│   │   │   │   ├── w3ctrs.rc
│   │   │   │   ├── w3ctrs.reg
│   │   │   │   ├── w3ctrs.txt
│   │   │   │   ├── w3ctrs51.def
│   │   │   │   ├── w3data.c
│   │   │   │   ├── w3data.h
│   │   │   │   └── w3msg.mc
│   │   │   ├── scale/
│   │   │   │   ├── iis30/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── perfdll.cxx
│   │   │   │   │   ├── perfdll.def
│   │   │   │   │   ├── perfdll.h
│   │   │   │   │   ├── perfdll.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── perfdll.cxx
│   │   │   │   ├── perfdll.def
│   │   │   │   ├── perfdll.h
│   │   │   │   ├── perfdll.rc
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── oplock/
│   │   │   │   │   └── doput.cxx
│   │   │   │   ├── basereq.cxx
│   │   │   │   ├── basereq.hxx
│   │   │   │   ├── cal.cxx
│   │   │   │   ├── cal.hxx
│   │   │   │   ├── caldbg.h
│   │   │   │   ├── cgi.cxx
│   │   │   │   ├── conn.cxx
│   │   │   │   ├── conn.hxx
│   │   │   │   ├── connect.cxx
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── deadcode.cxx
│   │   │   │   ├── dirlist.cxx
│   │   │   │   ├── dllreg.cxx
│   │   │   │   ├── doget.cxx
│   │   │   │   ├── doput.cxx
│   │   │   │   ├── execdesc.hxx
│   │   │   │   ├── extmap.cxx
│   │   │   │   ├── filter.hxx
│   │   │   │   ├── filtinit.cxx
│   │   │   │   ├── ftm.cpp
│   │   │   │   ├── ftm.h
│   │   │   │   ├── gip.cxx
│   │   │   │   ├── gip.h
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── hgetinfo.cxx
│   │   │   │   ├── httpext.cxx
│   │   │   │   ├── httpfilt.cxx
│   │   │   │   ├── httpio.cxx
│   │   │   │   ├── httpreq.cxx
│   │   │   │   ├── httpreq.hxx
│   │   │   │   ├── httpxctr.hxx
│   │   │   │   ├── httpxpc.cxx
│   │   │   │   ├── httpxpc.h
│   │   │   │   ├── iisw3.cxx
│   │   │   │   ├── inline.hxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mimemap.cxx
│   │   │   │   ├── msw3.reg
│   │   │   │   ├── mtacb.cxx
│   │   │   │   ├── mtacb.h
│   │   │   │   ├── olehack.cxx
│   │   │   │   ├── parmlist.cxx
│   │   │   │   ├── parmlist.hxx
│   │   │   │   ├── pclib.hxx
│   │   │   │   ├── ptable.cxx
│   │   │   │   ├── ptable.hxx
│   │   │   │   ├── redirect.cxx
│   │   │   │   ├── redirect.hxx
│   │   │   │   ├── rpcex.cxx
│   │   │   │   ├── rpcsupp.cxx
│   │   │   │   ├── security.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── stats.cxx
│   │   │   │   ├── stats.hxx
│   │   │   │   ├── strconst.h
│   │   │   │   ├── utility.cxx
│   │   │   │   ├── w3cons.hxx
│   │   │   │   ├── w3data.hxx
│   │   │   │   ├── w3inst.cxx
│   │   │   │   ├── w3inst.hxx
│   │   │   │   ├── w3jobobj.cxx
│   │   │   │   ├── w3jobobj.hxx
│   │   │   │   ├── w3meta.cxx
│   │   │   │   ├── w3msg.mc
│   │   │   │   ├── w3p.hxx
│   │   │   │   ├── w3proc.hxx
│   │   │   │   ├── w3svc.def
│   │   │   │   ├── w3svc.rc
│   │   │   │   ├── w3svci_s_stub.c
│   │   │   │   ├── w3toreg.bat
│   │   │   │   ├── w3type.hxx
│   │   │   │   ├── wamexec.cxx
│   │   │   │   ├── wamexec.hxx
│   │   │   │   ├── waminfo.cxx
│   │   │   │   ├── waminfo.hxx
│   │   │   │   ├── wamreq.cxx
│   │   │   │   ├── wamreq.hxx
│   │   │   │   ├── wamw3.hxx
│   │   │   │   └── wrcfixed.hxx
│   │   │   ├── tests/
│   │   │   │   ├── cmdline/
│   │   │   │   │   ├── data/
│   │   │   │   │   │   ├── accept1.req
│   │   │   │   │   │   ├── accept2.req
│   │   │   │   │   │   ├── accept3.req
│   │   │   │   │   │   ├── accept4.req
│   │   │   │   │   │   ├── accept5.req
│   │   │   │   │   │   ├── accept6.req
│   │   │   │   │   │   ├── acclang1.req
│   │   │   │   │   │   ├── acclang2.req
│   │   │   │   │   │   ├── acclang3.req
│   │   │   │   │   │   ├── all1.req
│   │   │   │   │   │   ├── auth1.req
│   │   │   │   │   │   ├── auth2.req
│   │   │   │   │   │   ├── authsp1.req
│   │   │   │   │   │   ├── authsp2.req
│   │   │   │   │   │   ├── bat1.req
│   │   │   │   │   │   ├── default.req
│   │   │   │   │   │   ├── escape.req
│   │   │   │   │   │   ├── gdata.req
│   │   │   │   │   │   ├── gdata1.req
│   │   │   │   │   │   ├── gdata2.req
│   │   │   │   │   │   ├── gdata3.req
│   │   │   │   │   │   ├── gdatax.req
│   │   │   │   │   │   ├── getinfo.req
│   │   │   │   │   │   ├── http.bat
│   │   │   │   │   │   ├── httptest.bat
│   │   │   │   │   │   ├── ifmod1.req
│   │   │   │   │   │   ├── keepcon1.req
│   │   │   │   │   │   ├── loop.bat
│   │   │   │   │   │   ├── loopo.bat
│   │   │   │   │   │   ├── msdn.req
│   │   │   │   │   │   ├── ntdir.req
│   │   │   │   │   │   ├── nwind1.req
│   │   │   │   │   │   ├── odbc1.req
│   │   │   │   │   │   ├── pstat.req
│   │   │   │   │   │   ├── redrct1.req
│   │   │   │   │   │   ├── redrct2.req
│   │   │   │   │   │   ├── semin.req
│   │   │   │   │   │   ├── sendinf2.req
│   │   │   │   │   │   ├── sendinfo.req
│   │   │   │   │   │   ├── setest1.req
│   │   │   │   │   │   ├── setest2.req
│   │   │   │   │   │   ├── setest3.req
│   │   │   │   │   │   ├── setest4.req
│   │   │   │   │   │   ├── setest5.req
│   │   │   │   │   │   ├── startall.bat
│   │   │   │   │   │   └── wais1.req
│   │   │   │   │   ├── httpcmd.cxx
│   │   │   │   │   ├── httpcmd.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── debug/
│   │   │   │   │   ├── help.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stats.c
│   │   │   │   │   ├── user.c
│   │   │   │   │   ├── w3dbg.c
│   │   │   │   │   ├── w3dbg.def
│   │   │   │   │   └── w3dbg.h
│   │   │   │   ├── httpauth/
│   │   │   │   │   ├── const.h
│   │   │   │   │   ├── get_sock.c
│   │   │   │   │   ├── httpauth.c
│   │   │   │   │   ├── httpauth.h
│   │   │   │   │   ├── httpget.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── md5.h
│   │   │   │   │   ├── md5c.c
│   │   │   │   │   ├── proto.h
│   │   │   │   │   └── sources
│   │   │   │   ├── iisamap/
│   │   │   │   │   ├── iisamap.cxx
│   │   │   │   │   ├── iisamap.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── iismeta/
│   │   │   │   │   ├── iismeta.cxx
│   │   │   │   │   ├── iismeta.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── w3t.c
│   │   │   │   │   └── w3t.rc
│   │   │   │   └── dirs
│   │   │   ├── w3subs/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── w3subs.cxx
│   │   │   │   └── w3subs.hxx
│   │   │   └── dirs
│   │   ├── wam/
│   │   │   ├── idl/
│   │   │   │   ├── basetsd.idl
│   │   │   │   ├── iwr.acf
│   │   │   │   ├── iwr.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── wam.idl
│   │   │   ├── object/
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── gip.cpp
│   │   │   │   ├── gip.h
│   │   │   │   ├── isapi.hxx
│   │   │   │   ├── isapidll.hxx
│   │   │   │   ├── isapip.hxx
│   │   │   │   ├── isplocal.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── ooptoken.cpp
│   │   │   │   ├── ooptoken.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── setable.cxx
│   │   │   │   ├── setable.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── version.rc2
│   │   │   │   ├── wam.cpp
│   │   │   │   ├── wam.def
│   │   │   │   ├── wam.rc
│   │   │   │   ├── wam.rgs
│   │   │   │   ├── wam51.def
│   │   │   │   ├── wamccf.cxx
│   │   │   │   ├── wamccf.hxx
│   │   │   │   ├── wammsg.mc
│   │   │   │   ├── wamobj.cxx
│   │   │   │   ├── wamobj.hxx
│   │   │   │   ├── wamstats.hxx
│   │   │   │   ├── wamxbase.cxx
│   │   │   │   ├── wamxbase.hxx
│   │   │   │   ├── wamxcf.cxx
│   │   │   │   ├── wamxinfo.cxx
│   │   │   │   ├── wamxinfo.hxx
│   │   │   │   ├── wrcstids.hxx
│   │   │   │   ├── wreqcore.cxx
│   │   │   │   └── wreqcore.hxx
│   │   │   ├── proxy/
│   │   │   │   ├── dlldata_stub.c
│   │   │   │   ├── iwr_i_stub.c
│   │   │   │   ├── iwr_p_stub.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wam_i_stub.c
│   │   │   │   ├── wam_p_stub.c
│   │   │   │   ├── wamps.def
│   │   │   │   ├── wamps.rc
│   │   │   │   └── wamps51.def
│   │   │   ├── tests/
│   │   │   │   ├── areadcli/
│   │   │   │   │   ├── areadcli.c
│   │   │   │   │   ├── areadcli.def
│   │   │   │   │   ├── areadcli.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── bfwrite/
│   │   │   │   │   ├── bfwrite.c
│   │   │   │   │   ├── bfwrite.def
│   │   │   │   │   ├── bfwrite.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── clients/
│   │   │   │   │   ├── client.c
│   │   │   │   │   ├── client.h
│   │   │   │   │   ├── client.rc
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── coinit/
│   │   │   │   │   ├── coinit.cxx
│   │   │   │   │   ├── coinit.def
│   │   │   │   │   ├── coinit.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── common/
│   │   │   │   │   ├── apitimer.cxx
│   │   │   │   │   ├── apitimer.hxx
│   │   │   │   │   ├── apitimer.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── crash/
│   │   │   │   │   ├── crash.c
│   │   │   │   │   ├── crash.def
│   │   │   │   │   ├── crash.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── hello/
│   │   │   │   │   ├── hello.c
│   │   │   │   │   ├── hello.def
│   │   │   │   │   ├── hello.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── isagen/
│   │   │   │   │   ├── dbgutil.h
│   │   │   │   │   ├── dofunc.cxx
│   │   │   │   │   ├── dofunc.hxx
│   │   │   │   │   ├── isagen.cxx
│   │   │   │   │   ├── isagen.def
│   │   │   │   │   ├── isagen.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── lottery/
│   │   │   │   │   ├── lottery.c
│   │   │   │   │   ├── lottery.def
│   │   │   │   │   ├── lottery.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── worker.c
│   │   │   │   │   └── worker.h
│   │   │   │   ├── rcasync/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rcasync.c
│   │   │   │   │   ├── rcasync.def
│   │   │   │   │   ├── rcasync.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── readcli/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readcli.c
│   │   │   │   │   ├── readcli.def
│   │   │   │   │   ├── readcli.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── scripts/
│   │   │   │   │   ├── file1k.txt
│   │   │   │   │   ├── nightly.bat
│   │   │   │   │   ├── runwcat.bat
│   │   │   │   │   ├── server.pfc
│   │   │   │   │   ├── wam1.cfg
│   │   │   │   │   ├── wam1.dst
│   │   │   │   │   ├── wam1.scr
│   │   │   │   │   ├── wamsmoke.bat
│   │   │   │   │   └── wsconfig.bat
│   │   │   │   ├── sendhdrx/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sendhdrx.c
│   │   │   │   │   ├── sendhdrx.def
│   │   │   │   │   ├── sendhdrx.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── ureadcli/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ureadcli.c
│   │   │   │   │   ├── ureadcli.def
│   │   │   │   │   └── ureadcli.rc
│   │   │   │   ├── dirs
│   │   │   │   └── readme.txt
│   │   │   ├── wamreg/
│   │   │   │   ├── iis51/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── iis60/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── vptool/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── module.cpp
│   │   │   │   │   ├── module.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   ├── util.h
│   │   │   │   │   └── vptool.rc
│   │   │   │   ├── auxfunc.cpp
│   │   │   │   ├── auxfunc.h
│   │   │   │   ├── cofact.cpp
│   │   │   │   ├── common.h
│   │   │   │   ├── comobj.cpp
│   │   │   │   ├── comobj.h
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── export.cpp
│   │   │   │   ├── export.h
│   │   │   │   ├── mdconfig.cpp
│   │   │   │   ├── mtsconfig.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── wamadm.cpp
│   │   │   │   ├── wamadm.h
│   │   │   │   ├── wamadm.rgs
│   │   │   │   ├── wamreg.cpp
│   │   │   │   ├── wamreg.def
│   │   │   │   ├── wamreg.idl
│   │   │   │   ├── wamreg.rc
│   │   │   │   ├── wamregps.def
│   │   │   │   ├── wamrep.rgs
│   │   │   │   ├── wmrgsrv.rgs
│   │   │   │   └── wmrgsv.idl
│   │   │   ├── wamregps/
│   │   │   │   ├── dlldata_stub.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wamreg_i_stub.c
│   │   │   │   ├── wamreg_p_stub.c
│   │   │   │   ├── wamregps.def
│   │   │   │   ├── wamregps.rc
│   │   │   │   ├── wmrgsv_i_stub.c
│   │   │   │   └── wmrgsv_p_stub.c
│   │   │   └── dirs
│   │   ├── wp/
│   │   │   ├── admex/
│   │   │   │   ├── res/
│   │   │   │   │   └── iisclex4.rc2
│   │   │   │   ├── barfclus.h
│   │   │   │   ├── basepage.cpp
│   │   │   │   ├── basepage.h
│   │   │   │   ├── basepage.inl
│   │   │   │   ├── constdef.h
│   │   │   │   ├── ddxddv.cpp
│   │   │   │   ├── ddxddv.h
│   │   │   │   ├── dlghelp.cpp
│   │   │   │   ├── dlghelp.h
│   │   │   │   ├── dlghelps.cpp
│   │   │   │   ├── excoper.cpp
│   │   │   │   ├── excoper.h
│   │   │   │   ├── excopers.cpp
│   │   │   │   ├── extobj.cpp
│   │   │   │   ├── extobj.h
│   │   │   │   ├── extobjid.idl
│   │   │   │   ├── helpdata.cpp
│   │   │   │   ├── helpdata.h
│   │   │   │   ├── iis.cpp
│   │   │   │   ├── iis.h
│   │   │   │   ├── iisclex4.cpp
│   │   │   │   ├── iisclex4.def
│   │   │   │   ├── iisclex4.h
│   │   │   │   ├── iisclex4.mak
│   │   │   │   ├── iisclex4.rc
│   │   │   │   ├── iisclex4.ver
│   │   │   │   ├── makefile
│   │   │   │   ├── nntpprop.cpp
│   │   │   │   ├── nntpprop.h
│   │   │   │   ├── proplist.cpp
│   │   │   │   ├── proplist.h
│   │   │   │   ├── proplsts.cpp
│   │   │   │   ├── regext.cpp
│   │   │   │   ├── regext.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── smtpprop.cpp
│   │   │   │   ├── smtpprop.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── tracetag.h
│   │   │   ├── cmdsync/
│   │   │   │   ├── iissync.cxx
│   │   │   │   ├── iissync.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── api_rpc.h
│   │   │   │   ├── basepage.h
│   │   │   │   ├── cluadmex.h
│   │   │   │   ├── cluadmex.idl
│   │   │   │   ├── clusapi.h
│   │   │   │   ├── clusdef.h
│   │   │   │   ├── clusdisk.h
│   │   │   │   ├── clusmsg.h
│   │   │   │   ├── clusres.h
│   │   │   │   ├── clusrpc.h
│   │   │   │   ├── clusrtl.h
│   │   │   │   ├── clustdi.h
│   │   │   │   ├── cluster.h
│   │   │   │   ├── clusudef.h
│   │   │   │   ├── clusverp.h
│   │   │   │   ├── clusvmsg.dbg
│   │   │   │   ├── clusvmsg.h
│   │   │   │   ├── cluswiz.h
│   │   │   │   ├── cluxport.h
│   │   │   │   ├── cnetapi.h
│   │   │   │   ├── extobj.h
│   │   │   │   ├── msclus.h
│   │   │   │   ├── msclus.idl
│   │   │   │   ├── msclus.tlb
│   │   │   │   ├── ntddstor.h
│   │   │   │   ├── resmonp.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resprop.h
│   │   │   │   ├── rm_rpc.h
│   │   │   │   ├── smbsmpex.h
│   │   │   │   ├── stdafx.h
│   │   │   │   └── wsclus.h
│   │   │   ├── resdll/
│   │   │   │   ├── clusiis4.def
│   │   │   │   ├── clusiis4.rc
│   │   │   │   ├── clusres.cxx
│   │   │   │   ├── iis.cxx
│   │   │   │   ├── iiscl.mc
│   │   │   │   ├── iisutil.cxx
│   │   │   │   ├── iisutil.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── sync/
│   │   │   │   ├── clcr.cmd
│   │   │   │   ├── cltest.cmd
│   │   │   │   ├── cr.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mdsync.cpp
│   │   │   │   ├── mdsync.def
│   │   │   │   ├── mdsync.hxx
│   │   │   │   ├── mdsync.idl
│   │   │   │   ├── mdsync.rgs
│   │   │   │   ├── regc.cpp
│   │   │   │   ├── regc.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── sync.clw
│   │   │   │   ├── sync.cpp
│   │   │   │   ├── sync.rc
│   │   │   │   ├── syncps.def
│   │   │   │   └── test.cxx
│   │   │   └── dirs
│   │   ├── bugs.txt
│   │   └── dirs
│   ├── ui/
│   │   ├── admin/
│   │   │   ├── appconfig/
│   │   │   │   ├── appconf.idl
│   │   │   │   ├── appconfig.cpp
│   │   │   │   ├── appconfig.def
│   │   │   │   ├── appconfig.dsp
│   │   │   │   ├── appconfig.dsw
│   │   │   │   ├── appconfig.h
│   │   │   │   ├── appconfig.rc
│   │   │   │   ├── appconfigps.def
│   │   │   │   ├── aspdebug.cpp
│   │   │   │   ├── aspdebug.h
│   │   │   │   ├── aspmain.cpp
│   │   │   │   ├── aspmain.h
│   │   │   │   ├── cacheopt.cpp
│   │   │   │   ├── cacheopt.h
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── exchcontrols.h
│   │   │   │   ├── iisappconfig.cpp
│   │   │   │   ├── iisappconfig.h
│   │   │   │   ├── iisappconfig.rgs
│   │   │   │   ├── makefile
│   │   │   │   ├── mappingpage.cpp
│   │   │   │   ├── mappingpage.h
│   │   │   │   ├── processopt.cpp
│   │   │   │   ├── processopt.h
│   │   │   │   ├── propsheet.cpp
│   │   │   │   ├── propsheet.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── version.rc2
│   │   │   ├── certmap/
│   │   │   │   ├── res/
│   │   │   │   │   ├── browse.cur
│   │   │   │   │   ├── certmapr.rc2
│   │   │   │   │   └── iconinfo.ico
│   │   │   │   ├── addcert.cpp
│   │   │   │   ├── amapctl.bmp
│   │   │   │   ├── amapctl.h
│   │   │   │   ├── amapppg.h
│   │   │   │   ├── authctl.bmp
│   │   │   │   ├── authctl.cpp
│   │   │   │   ├── authctl.h
│   │   │   │   ├── authppg.cpp
│   │   │   │   ├── authppg.h
│   │   │   │   ├── brwsdlg.cpp
│   │   │   │   ├── brwsdlg.h
│   │   │   │   ├── cauthctl.bmp
│   │   │   │   ├── cauthctl.h
│   │   │   │   ├── cauthdlg.h
│   │   │   │   ├── cauthppg.h
│   │   │   │   ├── certctl.bmp
│   │   │   │   ├── certctl.cpp
│   │   │   │   ├── certctl.h
│   │   │   │   ├── certmap.cpp
│   │   │   │   ├── certmap.def
│   │   │   │   ├── certmap.h
│   │   │   │   ├── certmap.hm
│   │   │   │   ├── certmap.mak
│   │   │   │   ├── certmap.odl
│   │   │   │   ├── certmap.rc
│   │   │   │   ├── certppg.cpp
│   │   │   │   ├── certppg.h
│   │   │   │   ├── check.bmp
│   │   │   │   ├── chklstct.cpp
│   │   │   │   ├── chklstct.h
│   │   │   │   ├── cnfrmpsd.cpp
│   │   │   │   ├── cnfrmpsd.h
│   │   │   │   ├── crackcrt.cpp
│   │   │   │   ├── crackcrt.h
│   │   │   │   ├── crtmapd.h
│   │   │   │   ├── ed11maps.cpp
│   │   │   │   ├── ed11maps.h
│   │   │   │   ├── editruld.h
│   │   │   │   ├── edtone11.cpp
│   │   │   │   ├── edtone11.h
│   │   │   │   ├── edtrulel.cpp
│   │   │   │   ├── edtrulel.h
│   │   │   │   ├── edwldrul.cpp
│   │   │   │   ├── edwldrul.h
│   │   │   │   ├── helpmap.h
│   │   │   │   ├── hotlink.cpp
│   │   │   │   ├── hotlink.h
│   │   │   │   ├── keyring.h
│   │   │   │   ├── listrow.cpp
│   │   │   │   ├── listrow.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makehelp.bat
│   │   │   │   ├── map11pge.cpp
│   │   │   │   ├── map11pge.h
│   │   │   │   ├── mapwpge.cpp
│   │   │   │   ├── mapwpge.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── wrapmaps.cpp
│   │   │   │   ├── wrapmaps.h
│   │   │   │   ├── wrpmbwrp.cpp
│   │   │   │   ├── wrpmbwrp.h
│   │   │   │   ├── wwzone.cpp
│   │   │   │   ├── wwzone.h
│   │   │   │   ├── wwzthree.cpp
│   │   │   │   ├── wwzthree.h
│   │   │   │   ├── wwztwo.cpp
│   │   │   │   └── wwztwo.h
│   │   │   ├── certobj/
│   │   │   │   ├── base64.cpp
│   │   │   │   ├── base64.h
│   │   │   │   ├── certobj.cpp
│   │   │   │   ├── certobj.def
│   │   │   │   ├── certobj.dsp
│   │   │   │   ├── certobj.dsw
│   │   │   │   ├── certobj.idl
│   │   │   │   ├── certobj.rc
│   │   │   │   ├── certobjps.def
│   │   │   │   ├── certobjps.mk
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── iiscertobj.cpp
│   │   │   │   ├── iiscertobj.h
│   │   │   │   ├── iiscertobj.rgs
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── version.rc2
│   │   │   │   └── wincrypt.idl
│   │   │   ├── certwiz/
│   │   │   │   ├── res/
│   │   │   │   │   ├── browse.cur
│   │   │   │   │   ├── certwizctl.bmp
│   │   │   │   │   ├── version.rc2
│   │   │   │   │   ├── welcomeleft.bmp
│   │   │   │   │   ├── welcomeleft_4bit.bmp
│   │   │   │   │   └── wiz_top.bmp
│   │   │   │   ├── base64.cpp
│   │   │   │   ├── base64.h
│   │   │   │   ├── bookendpage.cpp
│   │   │   │   ├── bookendpage.h
│   │   │   │   ├── certcontentspages.cpp
│   │   │   │   ├── certcontentspages.h
│   │   │   │   ├── certificat.cpp
│   │   │   │   ├── certificat.h
│   │   │   │   ├── certutil.cpp
│   │   │   │   ├── certutil.h
│   │   │   │   ├── certwiz.cpp
│   │   │   │   ├── certwiz.def
│   │   │   │   ├── certwiz.dsp
│   │   │   │   ├── certwiz.dsw
│   │   │   │   ├── certwiz.h
│   │   │   │   ├── certwiz.odl
│   │   │   │   ├── certwiz.rc
│   │   │   │   ├── certwizctl.cpp
│   │   │   │   ├── certwizctl.h
│   │   │   │   ├── choosecatype.cpp
│   │   │   │   ├── choosecatype.h
│   │   │   │   ├── choosecertpage.cpp
│   │   │   │   ├── choosecertpage.h
│   │   │   │   ├── choosecsppage.cpp
│   │   │   │   ├── choosecsppage.h
│   │   │   │   ├── choosefilename.cpp
│   │   │   │   ├── choosefilename.h
│   │   │   │   ├── chooseonlinepage.cpp
│   │   │   │   ├── chooseonlinepage.h
│   │   │   │   ├── countries.rc
│   │   │   │   ├── countrycombobox.cpp
│   │   │   │   ├── countrycombobox.h
│   │   │   │   ├── finalpages.cpp
│   │   │   │   ├── finalpages.h
│   │   │   │   ├── geoinfopage.cpp
│   │   │   │   ├── geoinfopage.h
│   │   │   │   ├── getwhatpage.cpp
│   │   │   │   ├── getwhatpage.h
│   │   │   │   ├── hotlink.cpp
│   │   │   │   ├── hotlink.h
│   │   │   │   ├── keypasswordpage.cpp
│   │   │   │   ├── keypasswordpage.h
│   │   │   │   ├── makefile
│   │   │   │   ├── managecertpage.cpp
│   │   │   │   ├── managecertpage.h
│   │   │   │   ├── mru.cpp
│   │   │   │   ├── mru.h
│   │   │   │   ├── netutil.cpp
│   │   │   │   ├── netutil.h
│   │   │   │   ├── notdefined.h
│   │   │   │   ├── orginfopage.cpp
│   │   │   │   ├── orginfopage.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── securitysettingspage.cpp
│   │   │   │   ├── securitysettingspage.h
│   │   │   │   ├── sitenamepage.cpp
│   │   │   │   ├── sitenamepage.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── welcomepage.cpp
│   │   │   │   ├── welcomepage.h
│   │   │   │   ├── whattodopendingpage.cpp
│   │   │   │   └── whattodopendingpage.h
│   │   │   ├── cnfgprts/
│   │   │   │   ├── appedmpd.cpp
│   │   │   │   ├── appedmpd.h
│   │   │   │   ├── appmappg.cpp
│   │   │   │   ├── appmappg.h
│   │   │   │   ├── approcpg.cpp
│   │   │   │   ├── approcpg.h
│   │   │   │   ├── appsctl.bmp
│   │   │   │   ├── appsctl.cpp
│   │   │   │   ├── appsctl.h
│   │   │   │   ├── appsppg.cpp
│   │   │   │   ├── appsppg.h
│   │   │   │   ├── aspdbgpg.cpp
│   │   │   │   ├── aspdbgpg.h
│   │   │   │   ├── aspmnpg.cpp
│   │   │   │   ├── aspmnpg.h
│   │   │   │   ├── cnfgprts.cpp
│   │   │   │   ├── cnfgprts.def
│   │   │   │   ├── cnfgprts.h
│   │   │   │   ├── cnfgprts.hm
│   │   │   │   ├── cnfgprts.mak
│   │   │   │   ├── cnfgprts.odl
│   │   │   │   ├── cnfgprts.rc
│   │   │   │   ├── font.cpp
│   │   │   │   ├── font.h
│   │   │   │   ├── globe.ico
│   │   │   │   ├── guid.cpp
│   │   │   │   ├── helpmap.h
│   │   │   │   ├── listrow.cpp
│   │   │   │   ├── listrow.h
│   │   │   │   ├── loguictl.bmp
│   │   │   │   ├── loguictl.cpp
│   │   │   │   ├── loguictl.h
│   │   │   │   ├── loguippg.cpp
│   │   │   │   ├── loguippg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mdobjs.h
│   │   │   │   ├── metatool.cpp
│   │   │   │   ├── metatool.h
│   │   │   │   ├── msacal70.cpp
│   │   │   │   ├── msacal70.h
│   │   │   │   ├── parserat.cpp
│   │   │   │   ├── parserat.h
│   │   │   │   ├── ratadvpg.cpp
│   │   │   │   ├── ratadvpg.h
│   │   │   │   ├── ratctl.bmp
│   │   │   │   ├── ratctl.cpp
│   │   │   │   ├── ratctl.h
│   │   │   │   ├── ratdata.cpp
│   │   │   │   ├── ratdata.h
│   │   │   │   ├── ratexprd.cpp
│   │   │   │   ├── ratexprd.h
│   │   │   │   ├── ratgenpg.cpp
│   │   │   │   ├── ratgenpg.h
│   │   │   │   ├── ratlist.bmp
│   │   │   │   ├── ratppg.cpp
│   │   │   │   ├── ratppg.h
│   │   │   │   ├── ratsrvpg.cpp
│   │   │   │   ├── ratsrvpg.h
│   │   │   │   ├── recycleoptpage.cpp
│   │   │   │   ├── recycleoptpage.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── wrapmb.cpp
│   │   │   │   └── wrapmb.h
│   │   │   ├── common2/
│   │   │   │   ├── common.h
│   │   │   │   ├── debugatl.cpp
│   │   │   │   ├── debugatl.h
│   │   │   │   ├── error.cpp
│   │   │   │   ├── error.h
│   │   │   │   ├── filechooser.cpp
│   │   │   │   ├── filechooser.h
│   │   │   │   ├── guid.cpp
│   │   │   │   ├── iiscstring.cpp
│   │   │   │   ├── iiscstring.h
│   │   │   │   ├── iisuihelper.cpp
│   │   │   │   ├── iisuihelper.def
│   │   │   │   ├── iisuihelper.dsp
│   │   │   │   ├── iisuihelper.dsw
│   │   │   │   ├── iisuihelper.rc
│   │   │   │   ├── inheritancedlg.cpp
│   │   │   │   ├── inheritancedlg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mdkeys.cpp
│   │   │   │   ├── mdkeys.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── utcls.cpp
│   │   │   │   ├── utcls.h
│   │   │   │   └── version.rc2
│   │   │   ├── comprop/
│   │   │   │   ├── nt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── res/
│   │   │   │   │   ├── access.bmp
│   │   │   │   │   ├── aclusers.bmp
│   │   │   │   │   ├── address.bmp
│   │   │   │   │   ├── authent.ico
│   │   │   │   │   ├── bitmaps.rc2
│   │   │   │   │   ├── default.ico
│   │   │   │   │   ├── denied.ico
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── downdis.bmp
│   │   │   │   │   ├── downfoc.bmp
│   │   │   │   │   ├── downinv.bmp
│   │   │   │   │   ├── errormsg.rc2
│   │   │   │   │   ├── ftypes.ico
│   │   │   │   │   ├── granted.ico
│   │   │   │   │   ├── home.bmp
│   │   │   │   │   ├── home.ico
│   │   │   │   │   ├── up.bmp
│   │   │   │   │   ├── updis.bmp
│   │   │   │   │   ├── upfoc.bmp
│   │   │   │   │   ├── upinv.bmp
│   │   │   │   │   ├── users.bmp
│   │   │   │   │   └── version.rc2
│   │   │   │   ├── w95/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── accessdl.cpp
│   │   │   │   ├── accessdl.h
│   │   │   │   ├── comprop.h
│   │   │   │   ├── comprop.rc
│   │   │   │   ├── ddxv.cpp
│   │   │   │   ├── ddxv.h
│   │   │   │   ├── debugafx.cpp
│   │   │   │   ├── debugafx.h
│   │   │   │   ├── dirbrows.cpp
│   │   │   │   ├── dirbrows.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dnsnamed.cpp
│   │   │   │   ├── dnsnamed.h
│   │   │   │   ├── dtp.cpp
│   │   │   │   ├── dtp.h
│   │   │   │   ├── guid.cpp
│   │   │   │   ├── idlg.cpp
│   │   │   │   ├── idlg.h
│   │   │   │   ├── iisui.def
│   │   │   │   ├── iisui.dsp
│   │   │   │   ├── iisui.hm
│   │   │   │   ├── iisui.mak
│   │   │   │   ├── inetprop.cpp
│   │   │   │   ├── inetprop.h
│   │   │   │   ├── ipa.cpp
│   │   │   │   ├── ipa.h
│   │   │   │   ├── ipaddres.cpp
│   │   │   │   ├── ipaddres.h
│   │   │   │   ├── ipctl.cpp
│   │   │   │   ├── ipctl.h
│   │   │   │   ├── machine.cpp
│   │   │   │   ├── machine.h
│   │   │   │   ├── mdkeys.cpp
│   │   │   │   ├── mdkeys.h
│   │   │   │   ├── mime.cpp
│   │   │   │   ├── mime.h
│   │   │   │   ├── msg.cpp
│   │   │   │   ├── msg.h
│   │   │   │   ├── mtxmsg.mc
│   │   │   │   ├── objpick.cpp
│   │   │   │   ├── objpick.h
│   │   │   │   ├── objplus.cpp
│   │   │   │   ├── objplus.h
│   │   │   │   ├── odlbox.cpp
│   │   │   │   ├── odlbox.h
│   │   │   │   ├── pwiz.cpp
│   │   │   │   ├── pwiz.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── registry.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── setperm.cpp
│   │   │   │   ├── sitesecu.cpp
│   │   │   │   ├── sitesecu.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── strfn.cpp
│   │   │   │   ├── strfn.h
│   │   │   │   ├── usrbrows.cpp
│   │   │   │   ├── usrbrows.h
│   │   │   │   ├── vc5.txt
│   │   │   │   ├── wizard.cpp
│   │   │   │   ├── wizard.h
│   │   │   │   └── wsockmsg.mc
│   │   │   ├── fscfg/
│   │   │   │   ├── nt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── res/
│   │   │   │   │   ├── fscfg.rc2
│   │   │   │   │   ├── ftp.bmp
│   │   │   │   │   ├── ftpdir.bmp
│   │   │   │   │   ├── ftpdir32.bmp
│   │   │   │   │   ├── ftpview.bmp
│   │   │   │   │   ├── ftpvw32.bmp
│   │   │   │   │   ├── plchead.bmp
│   │   │   │   │   ├── plcheadd.bmp
│   │   │   │   │   ├── plchldr.bmp
│   │   │   │   │   ├── plchldrd.bmp
│   │   │   │   │   ├── roles.bmp
│   │   │   │   │   ├── roles_hd.bmp
│   │   │   │   │   ├── secwiz.gif
│   │   │   │   │   ├── tpdir.bmp
│   │   │   │   │   ├── tpdir.gif
│   │   │   │   │   ├── tpsite.bmp
│   │   │   │   │   ├── tpsite.gif
│   │   │   │   │   ├── users.bmp
│   │   │   │   │   ├── vrdirwiz.bmp
│   │   │   │   │   └── vrsvrwiz.bmp
│   │   │   │   ├── w95/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── defws.cpp
│   │   │   │   ├── defws.h
│   │   │   │   ├── dirs
│   │   │   │   ├── facc.cpp
│   │   │   │   ├── facc.h
│   │   │   │   ├── fmessage.cpp
│   │   │   │   ├── fmessage.h
│   │   │   │   ├── font.cpp
│   │   │   │   ├── font.h
│   │   │   │   ├── fscfg.cnt
│   │   │   │   ├── fscfg.cpp
│   │   │   │   ├── fscfg.def
│   │   │   │   ├── fscfg.dsp
│   │   │   │   ├── fscfg.h
│   │   │   │   ├── fscfg.hlp
│   │   │   │   ├── fscfg.hm
│   │   │   │   ├── fscfg.mak
│   │   │   │   ├── fscfg.rc
│   │   │   │   ├── fservic.cpp
│   │   │   │   ├── fservic.h
│   │   │   │   ├── logui.cpp
│   │   │   │   ├── logui.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── security.cpp
│   │   │   │   ├── security.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── usersess.cpp
│   │   │   │   ├── usersess.h
│   │   │   │   ├── vdir.cpp
│   │   │   │   ├── vdir.h
│   │   │   │   ├── wizard.cpp
│   │   │   │   └── wizard.h
│   │   │   ├── inc/
│   │   │   │   └── svrinfo.h
│   │   │   ├── lbcfg/
│   │   │   │   ├── natgroup.cpp
│   │   │   │   ├── natobjs.cpp
│   │   │   │   ├── natobjs.h
│   │   │   │   └── natservercomputer.cpp
│   │   │   ├── logui/
│   │   │   │   ├── checkbox.bmp
│   │   │   │   ├── cnfrmpsd.cpp
│   │   │   │   ├── cnfrmpsd.h
│   │   │   │   ├── dcomperm.cpp
│   │   │   │   ├── dcomperm.h
│   │   │   │   ├── extndppg.cpp
│   │   │   │   ├── extndppg.h
│   │   │   │   ├── guid.cpp
│   │   │   │   ├── helpmap.h
│   │   │   │   ├── logadvpg.cpp
│   │   │   │   ├── logadvpg.h
│   │   │   │   ├── logextpg.cpp
│   │   │   │   ├── logextpg.h
│   │   │   │   ├── loggenpg.cpp
│   │   │   │   ├── loggenpg.h
│   │   │   │   ├── logodbc.cpp
│   │   │   │   ├── logodbc.h
│   │   │   │   ├── logtools.cpp
│   │   │   │   ├── logtools.h
│   │   │   │   ├── logui.cpp
│   │   │   │   ├── logui.def
│   │   │   │   ├── logui.h
│   │   │   │   ├── logui.hm
│   │   │   │   ├── logui.mak
│   │   │   │   ├── logui.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── metatool.cpp
│   │   │   │   ├── metatool.h
│   │   │   │   ├── msftppg.cpp
│   │   │   │   ├── msftppg.h
│   │   │   │   ├── ncsappg.cpp
│   │   │   │   ├── ncsappg.h
│   │   │   │   ├── odbcppg.cpp
│   │   │   │   ├── odbcppg.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── uiextnd.cpp
│   │   │   │   ├── uiextnd.h
│   │   │   │   ├── uimsft.cpp
│   │   │   │   ├── uimsft.h
│   │   │   │   ├── uincsa.cpp
│   │   │   │   ├── uincsa.h
│   │   │   │   ├── uiodbc.cpp
│   │   │   │   ├── uiodbc.h
│   │   │   │   ├── wrap.h
│   │   │   │   ├── wrapmb.cpp
│   │   │   │   └── wrapmb.h
│   │   │   ├── mmc/
│   │   │   │   ├── res/
│   │   │   │   │   ├── backup.gif
│   │   │   │   │   ├── backups.bmp
│   │   │   │   │   ├── iis_product.ico
│   │   │   │   │   ├── imgr16.bmp
│   │   │   │   │   ├── imgr32.bmp
│   │   │   │   │   ├── inetmgr.ico
│   │   │   │   │   ├── minetmgr.rc2
│   │   │   │   │   ├── notload.bmp
│   │   │   │   │   ├── notool.bmp
│   │   │   │   │   ├── ntauto.bmp
│   │   │   │   │   ├── ntbanner.gif
│   │   │   │   │   ├── shutdown.ico
│   │   │   │   │   ├── toolbar.bmp
│   │   │   │   │   ├── unknown.bmp
│   │   │   │   │   ├── views16.bmp
│   │   │   │   │   └── views32.bmp
│   │   │   │   ├── cinetmgr.cpp
│   │   │   │   ├── cinetmgr.h
│   │   │   │   ├── connects.cpp
│   │   │   │   ├── connects.h
│   │   │   │   ├── constr.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── events.cpp
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── guids.h
│   │   │   │   ├── iis.msc
│   │   │   │   ├── iisobj.cpp
│   │   │   │   ├── iisobj.h
│   │   │   │   ├── inetmgr.cpp
│   │   │   │   ├── inetmgr.def
│   │   │   │   ├── inetmgr.h
│   │   │   │   ├── makefile
│   │   │   │   ├── menuex.cpp
│   │   │   │   ├── menuex.h
│   │   │   │   ├── metaback.cpp
│   │   │   │   ├── metaback.h
│   │   │   │   ├── minetmgr.cpp
│   │   │   │   ├── minetmgr.dsp
│   │   │   │   ├── minetmgr.ini
│   │   │   │   ├── minetmgr.mak
│   │   │   │   ├── minetmgr.rc
│   │   │   │   ├── mycomput.h
│   │   │   │   ├── ndmgr.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sdprg.cpp
│   │   │   │   ├── sdprg.h
│   │   │   │   ├── shutdown.cpp
│   │   │   │   ├── shutdown.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── pws/
│   │   │   │   ├── nt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── res/
│   │   │   │   │   ├── aboutme.ico
│   │   │   │   │   ├── acting.avi
│   │   │   │   │   ├── advanced.ico
│   │   │   │   │   ├── browse.cur
│   │   │   │   │   ├── days_leg.bmp
│   │   │   │   │   ├── dillo.avi
│   │   │   │   │   ├── hours_le.bmp
│   │   │   │   │   ├── ico00001.ico
│   │   │   │   │   ├── idr_adva.ico
│   │   │   │   │   ├── idr_main.ico
│   │   │   │   │   ├── idr_tour.ico
│   │   │   │   │   ├── idr_webs.ico
│   │   │   │   │   ├── list.bmp
│   │   │   │   │   ├── ltbulb.bmp
│   │   │   │   │   ├── main.ico
│   │   │   │   │   ├── product.ico
│   │   │   │   │   ├── pubwiz.ico
│   │   │   │   │   ├── pubwiztb.bmp
│   │   │   │   │   ├── pws.ico
│   │   │   │   │   ├── pws.rc2
│   │   │   │   │   ├── pwsconti.avi
│   │   │   │   │   ├── pwsdoc.ico
│   │   │   │   │   ├── pwsstart.avi
│   │   │   │   │   ├── pwsstati.avi
│   │   │   │   │   ├── pwsstop.avi
│   │   │   │   │   ├── servpub.ico
│   │   │   │   │   ├── srvpause.bmp
│   │   │   │   │   ├── srvstart.bmp
│   │   │   │   │   ├── srvstop.bmp
│   │   │   │   │   ├── toolbar.bmp
│   │   │   │   │   └── website.ico
│   │   │   │   ├── w95/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── advdlg.cpp
│   │   │   │   ├── advdlg.h
│   │   │   │   ├── chrtdraw.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── eddir.cpp
│   │   │   │   ├── eddir.h
│   │   │   │   ├── formadv.cpp
│   │   │   │   ├── formadv.h
│   │   │   │   ├── formie.cpp
│   │   │   │   ├── formie.h
│   │   │   │   ├── formmain.cpp
│   │   │   │   ├── formmain.h
│   │   │   │   ├── guid.cpp
│   │   │   │   ├── hotlink.cpp
│   │   │   │   ├── hotlink.h
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── mbobjs.h
│   │   │   │   ├── pws.cpp
│   │   │   │   ├── pws.def
│   │   │   │   ├── pws.h
│   │   │   │   ├── pws.hm
│   │   │   │   ├── pws.mak
│   │   │   │   ├── pws.odl
│   │   │   │   ├── pws.rc
│   │   │   │   ├── pwschart.cpp
│   │   │   │   ├── pwschart.h
│   │   │   │   ├── pwsctrl.cpp
│   │   │   │   ├── pwsctrl.h
│   │   │   │   ├── pwsdoc.cpp
│   │   │   │   ├── pwsdoc.h
│   │   │   │   ├── pwsform.h
│   │   │   │   ├── pwstips.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── selbarfm.cpp
│   │   │   │   ├── selbarfm.h
│   │   │   │   ├── servcntr.cpp
│   │   │   │   ├── servcntr.h
│   │   │   │   ├── sink.cpp
│   │   │   │   ├── sink.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── srvactd.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── tip.h
│   │   │   │   ├── tipdlg.cpp
│   │   │   │   ├── tipdlg.h
│   │   │   │   ├── tips.dat
│   │   │   │   ├── title.cpp
│   │   │   │   ├── title.h
│   │   │   │   ├── webbrows.cpp
│   │   │   │   └── webbrows.h
│   │   │   ├── pwsext/
│   │   │   │   ├── nt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── res/
│   │   │   │   │   ├── icon1.ico
│   │   │   │   │   ├── product.ico
│   │   │   │   │   └── pwsext.rc2
│   │   │   │   ├── w95/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── dirs
│   │   │   │   ├── eddir.cpp
│   │   │   │   ├── eddir.h
│   │   │   │   ├── guid.cpp
│   │   │   │   ├── priv.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── shellext.cpp
│   │   │   │   ├── shellext.h
│   │   │   │   ├── sink.cpp
│   │   │   │   ├── sink.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── w3ext.cpp
│   │   │   │   ├── w3ext.def
│   │   │   │   ├── w3ext.mak
│   │   │   │   ├── w3ext.rc
│   │   │   │   ├── webshrpg.cpp
│   │   │   │   └── webshrpg.h
│   │   │   ├── pwstray/
│   │   │   │   ├── nt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── w95/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── dirs
│   │   │   │   ├── paused.ico
│   │   │   │   ├── pwstray.cpp
│   │   │   │   ├── pwstray.def
│   │   │   │   ├── pwstray.h
│   │   │   │   ├── pwstray.mak
│   │   │   │   ├── pwstray.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── running.ico
│   │   │   │   ├── sink.cpp
│   │   │   │   ├── sink.h
│   │   │   │   ├── sources.inc
│   │   │   │   └── stopped.ico
│   │   │   ├── template/
│   │   │   │   ├── cfg/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── template.bmp
│   │   │   │   │   │   └── tmscfg.rc2
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── setpth.bat
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── tmscfg.clw
│   │   │   │   │   ├── tmscfg.cpp
│   │   │   │   │   ├── tmscfg.def
│   │   │   │   │   ├── tmscfg.dsp
│   │   │   │   │   ├── tmscfg.h
│   │   │   │   │   ├── tmscfg.mak
│   │   │   │   │   ├── tmscfg.rc
│   │   │   │   │   ├── tmservic.cpp
│   │   │   │   │   ├── tmservic.h
│   │   │   │   │   ├── tmsessio.cpp
│   │   │   │   │   └── tmsessio.h
│   │   │   │   ├── cfgk2/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── dir.bmp
│   │   │   │   │   │   ├── template.bmp
│   │   │   │   │   │   ├── tmscfg.rc2
│   │   │   │   │   │   └── view.bmp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── setpth.bat
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── tmscfg.cpp
│   │   │   │   │   ├── tmscfg.def
│   │   │   │   │   ├── tmscfg.h
│   │   │   │   │   ├── tmscfg.rc
│   │   │   │   │   ├── tmscfg2.mak
│   │   │   │   │   ├── tmservic.cpp
│   │   │   │   │   ├── tmservic.h
│   │   │   │   │   ├── tmsessio.cpp
│   │   │   │   │   └── tmsessio.h
│   │   │   │   └── macprop/
│   │   │   │       ├── ismmsmpl.cpp
│   │   │   │       ├── ismmsmpl.def
│   │   │   │       ├── ismmsmpl.mak
│   │   │   │       ├── ismmsmpl.rc
│   │   │   │       ├── resource.h
│   │   │   │       └── setpth.bat
│   │   │   ├── w3ext/
│   │   │   │   ├── res/
│   │   │   │   │   └── webservice.ico
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── editalias.cpp
│   │   │   │   ├── editalias.h
│   │   │   │   ├── makefile
│   │   │   │   ├── propshellext.cpp
│   │   │   │   ├── propshellext.h
│   │   │   │   ├── propshellext.rgs
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── version.rc2
│   │   │   │   ├── w3ext.cpp
│   │   │   │   ├── w3ext.def
│   │   │   │   ├── w3ext.dsp
│   │   │   │   ├── w3ext.dsw
│   │   │   │   ├── w3ext.idl
│   │   │   │   ├── w3ext.rc
│   │   │   │   ├── w3proppage.cpp
│   │   │   │   └── w3proppage.h
│   │   │   ├── w3scfg/
│   │   │   │   ├── nt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── res/
│   │   │   │   │   ├── authent.ico
│   │   │   │   │   ├── bindings.bmp
│   │   │   │   │   ├── errors.bmp
│   │   │   │   │   ├── extend.bmp
│   │   │   │   │   ├── filters.bmp
│   │   │   │   │   ├── ipsecu.ico
│   │   │   │   │   ├── plchead.bmp
│   │   │   │   │   ├── plcheadd.bmp
│   │   │   │   │   ├── plchldr.bmp
│   │   │   │   │   ├── plchldrd.bmp
│   │   │   │   │   ├── ratings.ico
│   │   │   │   │   ├── roles.bmp
│   │   │   │   │   ├── roles_hd.bmp
│   │   │   │   │   ├── secure.ico
│   │   │   │   │   ├── secwiz.gif
│   │   │   │   │   ├── ssl.ico
│   │   │   │   │   ├── tpdir.bmp
│   │   │   │   │   ├── tpdir.gif
│   │   │   │   │   ├── tpsite.bmp
│   │   │   │   │   ├── tpsite.gif
│   │   │   │   │   ├── vrdirwiz.bmp
│   │   │   │   │   ├── vrsvrwiz.bmp
│   │   │   │   │   ├── w3scfg.rc2
│   │   │   │   │   ├── www.bmp
│   │   │   │   │   ├── www_vdir.bmp
│   │   │   │   │   ├── wwwdir32.bmp
│   │   │   │   │   ├── wwwview.bmp
│   │   │   │   │   └── wwwvw32.bmp
│   │   │   │   ├── w95/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── anondlg.cpp
│   │   │   │   ├── anondlg.h
│   │   │   │   ├── apps.cpp
│   │   │   │   ├── apps.h
│   │   │   │   ├── authent.cpp
│   │   │   │   ├── authent.h
│   │   │   │   ├── basdom.cpp
│   │   │   │   ├── basdom.h
│   │   │   │   ├── certauth.cpp
│   │   │   │   ├── certauth.h
│   │   │   │   ├── certmap.cpp
│   │   │   │   ├── certmap.h
│   │   │   │   ├── certwiz.cpp
│   │   │   │   ├── certwiz.h
│   │   │   │   ├── defws.cpp
│   │   │   │   ├── defws.h
│   │   │   │   ├── dirs
│   │   │   │   ├── docum.cpp
│   │   │   │   ├── docum.h
│   │   │   │   ├── errordlg.cpp
│   │   │   │   ├── errordlg.h
│   │   │   │   ├── errors.cpp
│   │   │   │   ├── errors.h
│   │   │   │   ├── filters.cpp
│   │   │   │   ├── filters.h
│   │   │   │   ├── fltdlg.cpp
│   │   │   │   ├── fltdlg.h
│   │   │   │   ├── font.cpp
│   │   │   │   ├── font.h
│   │   │   │   ├── hdrdlg.cpp
│   │   │   │   ├── hdrdlg.h
│   │   │   │   ├── httppage.cpp
│   │   │   │   ├── httppage.h
│   │   │   │   ├── ipdomdlg.cpp
│   │   │   │   ├── ipdomdlg.h
│   │   │   │   ├── logui.cpp
│   │   │   │   ├── logui.h
│   │   │   │   ├── mmmdlg.cpp
│   │   │   │   ├── mmmdlg.h
│   │   │   │   ├── msacal70.cpp
│   │   │   │   ├── msacal70.h
│   │   │   │   ├── perform.cpp
│   │   │   │   ├── perform.h
│   │   │   │   ├── rat.cpp
│   │   │   │   ├── rat.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.hm
│   │   │   │   ├── seccom.cpp
│   │   │   │   ├── seccom.h
│   │   │   │   ├── security.cpp
│   │   │   │   ├── security.h
│   │   │   │   ├── seldate.cpp
│   │   │   │   ├── seldate.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── ssldlg.cpp
│   │   │   │   ├── ssldlg.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── vdir.cpp
│   │   │   │   ├── vdir.h
│   │   │   │   ├── w3accts.cpp
│   │   │   │   ├── w3accts.h
│   │   │   │   ├── w3scfg.cnt
│   │   │   │   ├── w3scfg.cpp
│   │   │   │   ├── w3scfg.def
│   │   │   │   ├── w3scfg.dsp
│   │   │   │   ├── w3scfg.h
│   │   │   │   ├── w3scfg.hlp
│   │   │   │   ├── w3scfg.hm
│   │   │   │   ├── w3scfg.mak
│   │   │   │   ├── w3scfg.rc
│   │   │   │   ├── w3servic.cpp
│   │   │   │   ├── w3servic.h
│   │   │   │   ├── wizard.cpp
│   │   │   │   └── wizard.h
│   │   │   ├── wrapmb/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── wrap.h
│   │   │   │   │   └── wrapmb.cpp
│   │   │   │   ├── beta2/
│   │   │   │   │   └── wrapmb.cpp
│   │   │   │   ├── unicode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── wrapmb.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── sources.inc
│   │   │   │   └── wrapmb.h
│   │   │   ├── dirs
│   │   │   └── mkall.bat
│   │   ├── common/
│   │   │   ├── ssltools/
│   │   │   │   ├── backup.cpp
│   │   │   │   ├── certupgr.cpp
│   │   │   │   ├── certupgr.h
│   │   │   │   ├── makefile
│   │   │   │   ├── oidenc.h
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   └── dirs
│   │   ├── itools/
│   │   │   ├── applyinf/
│   │   │   │   ├── applyinf.cxx
│   │   │   │   ├── applyinf.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── convlog/
│   │   │   │   ├── caching.c
│   │   │   │   ├── convlog.c
│   │   │   │   ├── convlog.h
│   │   │   │   ├── convlog.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── nocnvlin.c
│   │   │   │   ├── parsearg.c
│   │   │   │   ├── sources
│   │   │   │   ├── strings.h
│   │   │   │   ├── tools.c
│   │   │   │   └── webline.c
│   │   │   ├── htmla/
│   │   │   │   ├── ia64/
│   │   │   │   │   └── applyinf.exe
│   │   │   │   ├── root/
│   │   │   │   │   ├── pws/
│   │   │   │   │   │   ├── default.htm
│   │   │   │   │   │   ├── ftcon.htm
│   │   │   │   │   │   ├── ftdir.htm
│   │   │   │   │   │   ├── ftdira.htm
│   │   │   │   │   │   ├── ftdire.htm
│   │   │   │   │   │   ├── ftlog.htm
│   │   │   │   │   │   ├── ftmsg.htm
│   │   │   │   │   │   ├── ftsrv.htm
│   │   │   │   │   │   ├── godir.htm
│   │   │   │   │   │   ├── godira.htm
│   │   │   │   │   │   ├── godire.htm
│   │   │   │   │   │   ├── golog.htm
│   │   │   │   │   │   ├── gosrv.htm
│   │   │   │   │   │   ├── htdir.htm
│   │   │   │   │   │   ├── htdira.htm
│   │   │   │   │   │   ├── htdire.htm
│   │   │   │   │   │   ├── htlog.htm
│   │   │   │   │   │   ├── htsrv.htm
│   │   │   │   │   │   └── logo.gif
│   │   │   │   │   ├── bestwith.gif
│   │   │   │   │   ├── cf.gif
│   │   │   │   │   ├── deny.gif
│   │   │   │   │   ├── ftp1conn.gif
│   │   │   │   │   ├── gph1conn.gif
│   │   │   │   │   ├── grant.gif
│   │   │   │   │   ├── grpcomp.gif
│   │   │   │   │   ├── hand.gif
│   │   │   │   │   ├── hd.gif
│   │   │   │   │   ├── house_t.gif
│   │   │   │   │   ├── logo.gif
│   │   │   │   │   ├── of.gif
│   │   │   │   │   ├── powrbybo.gif
│   │   │   │   │   ├── sngcomp.gif
│   │   │   │   │   ├── watermrk.gif
│   │   │   │   │   └── web1conn.gif
│   │   │   │   ├── rootl/
│   │   │   │   │   ├── pwsl/
│   │   │   │   │   │   ├── default.htm
│   │   │   │   │   │   ├── ftcon.htm
│   │   │   │   │   │   ├── ftdir.htm
│   │   │   │   │   │   ├── ftdira.htm
│   │   │   │   │   │   ├── ftdire.htm
│   │   │   │   │   │   ├── ftlog.htm
│   │   │   │   │   │   ├── ftmsg.htm
│   │   │   │   │   │   ├── ftsrv.htm
│   │   │   │   │   │   ├── godir.htm
│   │   │   │   │   │   ├── godira.htm
│   │   │   │   │   │   ├── godire.htm
│   │   │   │   │   │   ├── golog.htm
│   │   │   │   │   │   ├── gosrv.htm
│   │   │   │   │   │   ├── htdir.htm
│   │   │   │   │   │   ├── htdira.htm
│   │   │   │   │   │   ├── htdire.htm
│   │   │   │   │   │   ├── htlog.htm
│   │   │   │   │   │   └── htsrv.htm
│   │   │   │   │   ├── default.htm
│   │   │   │   │   ├── default0.htm
│   │   │   │   │   ├── ftadv.htm
│   │   │   │   │   ├── ftadvda.htm
│   │   │   │   │   ├── ftadve.htm
│   │   │   │   │   ├── ftadvga.htm
│   │   │   │   │   ├── ftcon.htm
│   │   │   │   │   ├── ftdir.htm
│   │   │   │   │   ├── ftdira.htm
│   │   │   │   │   ├── ftdire.htm
│   │   │   │   │   ├── ftlog.htm
│   │   │   │   │   ├── ftmsg.htm
│   │   │   │   │   ├── ftsrv.htm
│   │   │   │   │   ├── goadv.htm
│   │   │   │   │   ├── goadvda.htm
│   │   │   │   │   ├── goadve.htm
│   │   │   │   │   ├── goadvga.htm
│   │   │   │   │   ├── godir.htm
│   │   │   │   │   ├── godira.htm
│   │   │   │   │   ├── godire.htm
│   │   │   │   │   ├── golog.htm
│   │   │   │   │   ├── gosrv.htm
│   │   │   │   │   ├── htadv.htm
│   │   │   │   │   ├── htadvda.htm
│   │   │   │   │   ├── htadve.htm
│   │   │   │   │   ├── htadvga.htm
│   │   │   │   │   ├── htdir.htm
│   │   │   │   │   ├── htdira.htm
│   │   │   │   │   ├── htdire.htm
│   │   │   │   │   ├── htlog.htm
│   │   │   │   │   └── htsrv.htm
│   │   │   │   ├── scriptsl/
│   │   │   │   │   ├── achg.htr
│   │   │   │   │   ├── adv.htr
│   │   │   │   │   ├── advaddd.htr
│   │   │   │   │   ├── advadddu.htr
│   │   │   │   │   ├── advaddg.htr
│   │   │   │   │   ├── advaddgu.htr
│   │   │   │   │   ├── advded.htr
│   │   │   │   │   ├── advdeg.htr
│   │   │   │   │   ├── advdeny.htr
│   │   │   │   │   ├── advdeny2.htr
│   │   │   │   │   ├── advedd.htr
│   │   │   │   │   ├── adveddu.htr
│   │   │   │   │   ├── advedg.htr
│   │   │   │   │   ├── advedgu.htr
│   │   │   │   │   ├── advgrant.htr
│   │   │   │   │   ├── advu.htr
│   │   │   │   │   ├── aexp.htr
│   │   │   │   │   ├── aexp2.htr
│   │   │   │   │   ├── aexp2b.htr
│   │   │   │   │   ├── aexp3.htr
│   │   │   │   │   ├── aexp4.htr
│   │   │   │   │   ├── aexp4b.htr
│   │   │   │   │   ├── anot.htr
│   │   │   │   │   ├── anot3.htr
│   │   │   │   │   ├── bdir.htr
│   │   │   │   │   ├── bdiru.htr
│   │   │   │   │   ├── conn.htr
│   │   │   │   │   ├── dir.htr
│   │   │   │   │   ├── diradd.htr
│   │   │   │   │   ├── diraddu.htr
│   │   │   │   │   ├── dirdel.htr
│   │   │   │   │   ├── diredt.htr
│   │   │   │   │   ├── diredtu.htr
│   │   │   │   │   ├── diru.htr
│   │   │   │   │   ├── dirv.htr
│   │   │   │   │   ├── disc.htr
│   │   │   │   │   ├── disca.htr
│   │   │   │   │   ├── htmla.inf
│   │   │   │   │   ├── log.htr
│   │   │   │   │   ├── logu.htr
│   │   │   │   │   ├── msg.htr
│   │   │   │   │   ├── msgu.htr
│   │   │   │   │   ├── serv.htr
│   │   │   │   │   └── servu.htr
│   │   │   │   ├── scriptsl6/
│   │   │   │   │   ├── achg.asp
│   │   │   │   │   ├── aexp.asp
│   │   │   │   │   ├── aexp2.asp
│   │   │   │   │   ├── aexp2b.asp
│   │   │   │   │   ├── aexp3.asp
│   │   │   │   │   ├── aexp4.asp
│   │   │   │   │   ├── aexp4b.asp
│   │   │   │   │   ├── anot.asp
│   │   │   │   │   ├── anot3.asp
│   │   │   │   │   └── htmla.inf
│   │   │   │   ├── x86/
│   │   │   │   │   └── applyinf.exe
│   │   │   │   ├── htmlarc.h
│   │   │   │   ├── install.txt
│   │   │   │   ├── ism.cxx
│   │   │   │   ├── ism.def
│   │   │   │   ├── ism.hxx
│   │   │   │   ├── ism.mak
│   │   │   │   ├── ism.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── isadmin/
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
│   │   │   │   │   ├── isadmin.hm
│   │   │   │   │   ├── recfirst.bmp
│   │   │   │   │   ├── reclast.bmp
│   │   │   │   │   ├── recnext.bmp
│   │   │   │   │   ├── recprev.bmp
│   │   │   │   │   ├── scmax.bmp
│   │   │   │   │   ├── scmenu.bmp
│   │   │   │   │   └── scmin.bmp
│   │   │   │   ├── res/
│   │   │   │   │   ├── bitmap1.bmp
│   │   │   │   │   ├── ftp.bmp
│   │   │   │   │   ├── icon1.ico
│   │   │   │   │   ├── isadmdoc.ico
│   │   │   │   │   ├── isadmin.ico
│   │   │   │   │   ├── isadmin.rc2
│   │   │   │   │   ├── toolbar.bmp
│   │   │   │   │   ├── webupbit.bmp
│   │   │   │   │   └── www.ico
│   │   │   │   ├── addmime.cpp
│   │   │   │   ├── addmime.h
│   │   │   │   ├── addscrip.cpp
│   │   │   │   ├── addscrip.h
│   │   │   │   ├── advcom1.cpp
│   │   │   │   ├── advcom1.h
│   │   │   │   ├── afximpl.h
│   │   │   │   ├── combut1.cpp
│   │   │   │   ├── combut1.h
│   │   │   │   ├── compage1.cpp
│   │   │   │   ├── compage1.h
│   │   │   │   ├── compsdef.h
│   │   │   │   ├── delmime.cpp
│   │   │   │   ├── delmime.h
│   │   │   │   ├── delscrip.cpp
│   │   │   │   ├── delscrip.h
│   │   │   │   ├── dlgdata.cpp
│   │   │   │   ├── editmime.cpp
│   │   │   │   ├── editmime.h
│   │   │   │   ├── editscri.cpp
│   │   │   │   ├── editscri.h
│   │   │   │   ├── formvw1.cpp
│   │   │   │   ├── formvw1.h
│   │   │   │   ├── ftp.bmp
│   │   │   │   ├── ftpadvp1.cpp
│   │   │   │   ├── ftpadvp1.h
│   │   │   │   ├── ftpgenp1.cpp
│   │   │   │   ├── ftpgenp1.h
│   │   │   │   ├── ftpu.bmp
│   │   │   │   ├── ftpview.bmp
│   │   │   │   ├── genpage.cpp
│   │   │   │   ├── genpage.h
│   │   │   │   ├── gensheet.cpp
│   │   │   │   ├── gensheet.h
│   │   │   │   ├── gopadvp1.cpp
│   │   │   │   ├── gopadvp1.h
│   │   │   │   ├── gopgenp1.cpp
│   │   │   │   ├── gopgenp1.h
│   │   │   │   ├── gopher.bmp
│   │   │   │   ├── gopheru.bmp
│   │   │   │   ├── isadmdoc.cpp
│   │   │   │   ├── isadmdoc.h
│   │   │   │   ├── isadmin.clw
│   │   │   │   ├── isadmin.cpp
│   │   │   │   ├── isadmin.h
│   │   │   │   ├── isadmin.hlp
│   │   │   │   ├── isadmin.mak
│   │   │   │   ├── isadmin.ph
│   │   │   │   ├── isadmin.rc
│   │   │   │   ├── isadmvw.cpp
│   │   │   │   ├── isadmvw.h
│   │   │   │   ├── maindoc.cpp
│   │   │   │   ├── maindoc.h
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mimemap1.cpp
│   │   │   │   ├── mimemap1.h
│   │   │   │   ├── mimemapc.cpp
│   │   │   │   ├── mimemapc.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── registry.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── scripmap.cpp
│   │   │   │   ├── scripmap.h
│   │   │   │   ├── scrmap1.cpp
│   │   │   │   ├── scrmap1.h
│   │   │   │   ├── sources
│   │   │   │   ├── ssl1.cpp
│   │   │   │   ├── ssl1.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── webadvp1.cpp
│   │   │   │   ├── webadvp1.h
│   │   │   │   ├── webgenp1.cpp
│   │   │   │   ├── webgenp1.h
│   │   │   │   └── webu.bmp
│   │   │   ├── keyring/
│   │   │   │   ├── res/
│   │   │   │   │   ├── bitmap1.bmp
│   │   │   │   │   ├── browse.cur
│   │   │   │   │   ├── dillo.avi
│   │   │   │   │   ├── icon1.ico
│   │   │   │   │   ├── iconinfo.ico
│   │   │   │   │   ├── iconques.ico
│   │   │   │   │   ├── keyimage.bmp
│   │   │   │   │   ├── keyring.ico
│   │   │   │   │   ├── keyring.rc2
│   │   │   │   │   ├── keywiz.bmp
│   │   │   │   │   ├── krdoc.ico
│   │   │   │   │   └── toolbar.bmp
│   │   │   │   ├── setup/
│   │   │   │   │   ├── dll/
│   │   │   │   │   │   ├── all_btn.bmp
│   │   │   │   │   │   ├── cust_btn.bmp
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── setup.aps
│   │   │   │   │   │   ├── setup.mak
│   │   │   │   │   │   ├── setup.mdp
│   │   │   │   │   │   ├── setup.ncb
│   │   │   │   │   │   ├── setup.rc
│   │   │   │   │   │   └── toolinfo.mdp
│   │   │   │   │   ├── acmsetup.hlp
│   │   │   │   │   ├── mssetup.dll
│   │   │   │   │   ├── setup.exe
│   │   │   │   │   ├── setup.ini
│   │   │   │   │   ├── setup.tdf
│   │   │   │   │   ├── ss4.inf
│   │   │   │   │   ├── ss432.dll
│   │   │   │   │   └── vss.stf
│   │   │   │   ├── addons.cpp
│   │   │   │   ├── addons.h
│   │   │   │   ├── admninfo.cpp
│   │   │   │   ├── admninfo.h
│   │   │   │   ├── algid.h
│   │   │   │   ├── certcli.h
│   │   │   │   ├── ckey.cpp
│   │   │   │   ├── cmachine.cpp
│   │   │   │   ├── conctdlg.cpp
│   │   │   │   ├── conctdlg.h
│   │   │   │   ├── crackkey.cpp
│   │   │   │   ├── creating.cpp
│   │   │   │   ├── creating.h
│   │   │   │   ├── cservice.cpp
│   │   │   │   ├── hotlink.cpp
│   │   │   │   ├── hotlink.h
│   │   │   │   ├── imprtdlg.cpp
│   │   │   │   ├── imprtdlg.h
│   │   │   │   ├── infodlg.cpp
│   │   │   │   ├── infodlg.h
│   │   │   │   ├── intrlkey.h
│   │   │   │   ├── keydview.cpp
│   │   │   │   ├── keydview.h
│   │   │   │   ├── keyobjs.h
│   │   │   │   ├── keyring.cpp
│   │   │   │   ├── keyring.def
│   │   │   │   ├── keyring.h
│   │   │   │   ├── keyring.mak
│   │   │   │   ├── keyring.rc
│   │   │   │   ├── krdoc.cpp
│   │   │   │   ├── krdoc.h
│   │   │   │   ├── krview.cpp
│   │   │   │   ├── krview.h
│   │   │   │   ├── machine.cpp
│   │   │   │   ├── machine.h
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makehelp.bat
│   │   │   │   ├── mismtchd.cpp
│   │   │   │   ├── mismtchd.h
│   │   │   │   ├── nkchseca.cpp
│   │   │   │   ├── nkchseca.h
│   │   │   │   ├── nkdn.cpp
│   │   │   │   ├── nkdn.h
│   │   │   │   ├── nkdn2.cpp
│   │   │   │   ├── nkdn2.h
│   │   │   │   ├── nkflinfo.cpp
│   │   │   │   ├── nkflinfo.h
│   │   │   │   ├── nkkyinfo.cpp
│   │   │   │   ├── nkkyinfo.h
│   │   │   │   ├── nkusrinf.cpp
│   │   │   │   ├── nkusrinf.h
│   │   │   │   ├── nwkeydlg.cpp
│   │   │   │   ├── nwkeydlg.h
│   │   │   │   ├── onlnauth.cpp
│   │   │   │   ├── onlnauth.h
│   │   │   │   ├── passdlg.cpp
│   │   │   │   ├── passdlg.h
│   │   │   │   ├── protos.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.hm
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── treeitem.cpp
│   │   │   │   ├── wizsheet.cpp
│   │   │   │   └── wizsheet.h
│   │   │   ├── linkchk/
│   │   │   │   ├── res/
│   │   │   │   │   ├── linkchk.ico
│   │   │   │   │   └── linkchk.rc2
│   │   │   │   ├── appdlg.cpp
│   │   │   │   ├── appdlg.h
│   │   │   │   ├── athendlg.cpp
│   │   │   │   ├── athendlg.h
│   │   │   │   ├── browser.h
│   │   │   │   ├── cmdline.cpp
│   │   │   │   ├── cmdline.h
│   │   │   │   ├── enumdir.cpp
│   │   │   │   ├── enumdir.h
│   │   │   │   ├── errlog.cpp
│   │   │   │   ├── errlog.h
│   │   │   │   ├── inetapi.cpp
│   │   │   │   ├── inetapi.h
│   │   │   │   ├── lcmgr.cpp
│   │   │   │   ├── lcmgr.h
│   │   │   │   ├── link.cpp
│   │   │   │   ├── link.h
│   │   │   │   ├── linkchk.cpp
│   │   │   │   ├── linkchk.h
│   │   │   │   ├── linkchk.mak
│   │   │   │   ├── linkchk.rc
│   │   │   │   ├── linklkup.cpp
│   │   │   │   ├── linklkup.h
│   │   │   │   ├── linkload.cpp
│   │   │   │   ├── linkload.h
│   │   │   │   ├── linkpars.cpp
│   │   │   │   ├── linkpars.h
│   │   │   │   ├── maindlg.cpp
│   │   │   │   ├── maindlg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── progdlg.cpp
│   │   │   │   ├── progdlg.h
│   │   │   │   ├── proglog.h
│   │   │   │   ├── propsdlg.cpp
│   │   │   │   ├── propsdlg.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── useropt.cpp
│   │   │   │   └── useropt.h
│   │   │   ├── mime/
│   │   │   │   ├── res/
│   │   │   │   │   ├── mime.ico
│   │   │   │   │   └── mime.rc2
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── mime.clw
│   │   │   │   ├── mime.cpp
│   │   │   │   ├── mime.h
│   │   │   │   ├── mime.mak
│   │   │   │   ├── mime.rc
│   │   │   │   ├── mimedoc.cpp
│   │   │   │   ├── mimedoc.h
│   │   │   │   ├── mimeview.cpp
│   │   │   │   ├── mimeview.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── w3key/
│   │   │   │   ├── res/
│   │   │   │   │   └── w3key.rc2
│   │   │   │   ├── bindsdlg.cpp
│   │   │   │   ├── bindsdlg.h
│   │   │   │   ├── cmnkey.cpp
│   │   │   │   ├── cmnkey.h
│   │   │   │   ├── cnctdlg.cpp
│   │   │   │   ├── cnctdlg.h
│   │   │   │   ├── crackcrt.cpp
│   │   │   │   ├── crackcrt.h
│   │   │   │   ├── edtbindd.cpp
│   │   │   │   ├── edtbindd.h
│   │   │   │   ├── ipdlg.cpp
│   │   │   │   ├── ipdlg.h
│   │   │   │   ├── keydata.cpp
│   │   │   │   ├── kmlsa.cpp
│   │   │   │   ├── kmlsa.h
│   │   │   │   ├── listrow.cpp
│   │   │   │   ├── listrow.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mdkey.cpp
│   │   │   │   ├── mdkey.h
│   │   │   │   ├── mdserv.cpp
│   │   │   │   ├── mdserv.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.hm
│   │   │   │   ├── service.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── w3addon.cpp
│   │   │   │   ├── w3key.cpp
│   │   │   │   ├── w3key.def
│   │   │   │   ├── w3key.h
│   │   │   │   ├── w3key.mak
│   │   │   │   ├── w3key.rc
│   │   │   │   ├── w3serv.cpp
│   │   │   │   └── w3serv.h
│   │   │   └── dirs
│   │   ├── dirs
│   │   └── setpth.bat
│   ├── utils/
│   │   ├── certutil/
│   │   │   ├── fortezza/
│   │   │   │   ├── fortutil/
│   │   │   │   │   ├── fortutil.cxx
│   │   │   │   │   ├── fortutil.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── cfgmnt/
│   │   │   ├── autoptr.h
│   │   │   ├── cfgmnt.cpp
│   │   │   ├── cfgmnt.dsp
│   │   │   ├── cfgmnt.dsw
│   │   │   ├── cfgmnt.idl
│   │   │   ├── cfgmnt.rc
│   │   │   ├── cfgmnt.rgs
│   │   │   ├── cfgmntadmin.h
│   │   │   ├── cfgmntmodule.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirwatch.cpp
│   │   │   ├── dirwatch.h
│   │   │   ├── error.cpp
│   │   │   ├── error.h
│   │   │   ├── iadmw.h
│   │   │   ├── iiscnfg.h
│   │   │   ├── locks.h
│   │   │   ├── mt.cpp
│   │   │   ├── mt.h
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── ssauterr.h
│   │   │   ├── ssauto.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── verengine.cpp
│   │   │   └── verengine.h
│   │   ├── cleank2/
│   │   │   └── cleank2.bat
│   │   ├── dmdiffs/
│   │   │   ├── dirdiff
│   │   │   ├── doit.bat
│   │   │   ├── getdir
│   │   │   ├── getit.bat
│   │   │   ├── mbdiff
│   │   │   └── readme.txt
│   │   ├── getiis/
│   │   │   └── getiis.bat
│   │   ├── mdtools/
│   │   │   ├── custerr/
│   │   │   │   ├── custerr.cxx
│   │   │   │   ├── custerr.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hxx
│   │   │   │   └── sources
│   │   │   ├── guid/
│   │   │   │   ├── guid.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── iisnet/
│   │   │   │   ├── cmds.cxx
│   │   │   │   ├── iisnet.rc
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── sink.cxx
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   └── mdlib.hxx
│   │   │   ├── lib/
│   │   │   │   ├── beta2/
│   │   │   │   │   └── admin.cxx
│   │   │   │   ├── admin.cxx
│   │   │   │   ├── data.cxx
│   │   │   │   ├── enum.cxx
│   │   │   │   ├── instance.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── sink.cxx
│   │   │   │   └── sources
│   │   │   ├── mddmp/
│   │   │   │   ├── makefile
│   │   │   │   ├── mddmp.cxx
│   │   │   │   ├── mddmp.rc
│   │   │   │   ├── precomp.hxx
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── metautil/
│   │   │   ├── examples/
│   │   │   │   ├── adrmkey.asp
│   │   │   │   ├── adrmprop.asp
│   │   │   │   ├── chkkeys.asp
│   │   │   │   ├── chkschm.asp
│   │   │   │   ├── deepenum.asp
│   │   │   │   ├── deeploop.asp
│   │   │   │   ├── dump.asp
│   │   │   │   ├── enumprop.asp
│   │   │   │   ├── flatenum.asp
│   │   │   │   ├── flatloop.asp
│   │   │   │   ├── loopprop.asp
│   │   │   │   ├── metachk.bat
│   │   │   │   └── metachk.vbs
│   │   │   ├── linttest/
│   │   │   │   ├── cleanlnt.bat
│   │   │   │   ├── makelint.bat
│   │   │   │   ├── mlinttst.asp
│   │   │   │   └── readme.txt
│   │   │   ├── metaedit/
│   │   │   │   ├── chkoptn.frm
│   │   │   │   ├── chkoptn.frx
│   │   │   │   ├── config.bas
│   │   │   │   ├── copykey.frm
│   │   │   │   ├── copykey.frx
│   │   │   │   ├── find.frm
│   │   │   │   ├── find.frx
│   │   │   │   ├── findwrk.frm
│   │   │   │   ├── findwrk.frx
│   │   │   │   ├── frmabout.frm
│   │   │   │   ├── frmabout.frx
│   │   │   │   ├── metaedit.frm
│   │   │   │   ├── metaedit.frx
│   │   │   │   ├── metaedit.vbp
│   │   │   │   ├── metaedit.vbw
│   │   │   │   ├── multiedit.frm
│   │   │   │   ├── readme.txt
│   │   │   │   ├── setup.swt
│   │   │   │   ├── simpedit.frm
│   │   │   │   └── simpedit.frx
│   │   │   ├── chkerror.cpp
│   │   │   ├── chkerror.h
│   │   │   ├── chkmeta.cpp
│   │   │   ├── chkmeta.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── keycol.cpp
│   │   │   ├── keycol.h
│   │   │   ├── makefile
│   │   │   ├── makefile.irs
│   │   │   ├── metaschm.cpp
│   │   │   ├── metaschm.h
│   │   │   ├── metautil.cpp
│   │   │   ├── metautil.def
│   │   │   ├── metautil.idl
│   │   │   ├── metautil.mak
│   │   │   ├── metautil.rc
│   │   │   ├── metautil.rgs
│   │   │   ├── mutilobj.cpp
│   │   │   ├── mutilobj.h
│   │   │   ├── propcol.cpp
│   │   │   ├── propcol.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── utility.cpp
│   │   │   └── utility.h
│   │   ├── pwalker/
│   │   │   ├── dump.ico
│   │   │   ├── main.ico
│   │   │   ├── ntstuff.c
│   │   │   ├── pwalker.c
│   │   │   ├── pwalker.dsp
│   │   │   ├── pwalker.dsw
│   │   │   ├── pwalker.h
│   │   │   ├── resource.h
│   │   │   └── resource.rc
│   │   ├── setkey/
│   │   │   ├── makefile
│   │   │   ├── setkey.c
│   │   │   ├── setkey.rc
│   │   │   ├── sources
│   │   │   └── strings.h
│   │   ├── setupiis/
│   │   │   └── setupiis.bat
│   │   ├── terrain/
│   │   │   ├── tools/
│   │   │   │   ├── dllexist/
│   │   │   │   │   ├── dllexist.rc
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── ipperm/
│   │   │   │   │   ├── ipperm.cpp
│   │   │   │   │   ├── ipperm.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── uiutils.cpp
│   │   │   │   │   └── uiutils.h
│   │   │   │   ├── metasnap/
│   │   │   │   │   ├── convert.cpp
│   │   │   │   │   ├── convert.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── metasnap.cpp
│   │   │   │   │   ├── metasnap.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── perms/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── perms.c
│   │   │   │   │   ├── perms.h
│   │   │   │   │   ├── perms.rc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── thttp/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── thttp.c
│   │   │   └── thttp.rc
│   │   ├── vbme/
│   │   │   ├── frmabout.frm
│   │   │   ├── frmabout.frx
│   │   │   ├── frmdata.frm
│   │   │   ├── frmmain.frm
│   │   │   ├── frmmain.frx
│   │   │   ├── frmsplsh.frm
│   │   │   ├── frmsplsh.frx
│   │   │   ├── me.rc
│   │   │   ├── me.res
│   │   │   ├── module1.bas
│   │   │   ├── vbme.vbp
│   │   │   └── vbme.vbw
│   │   ├── dirs
│   │   └── mkwdbg.bat
│   ├── bldzip.pl
│   ├── clean.bat
│   ├── coffbase.txt
│   ├── dirs
│   ├── guids.txt
│   ├── iisntw.chm
│   ├── inetrel.cmd
│   ├── internet.mk
│   ├── k2ver.pl
│   ├── make128.cmd
│   ├── makefile
│   ├── makefile.chi
│   ├── mkdev.cmd
│   ├── mksample.cmd
│   ├── mkwebcat.cmd
│   ├── place.inc
│   ├── place51.inc
│   ├── placefil.txt
│   ├── placefil5.txt
│   ├── project.mk
│   ├── sdkdrop.bat
│   ├── update.cmd
│   └── wcrel.cmd
├── intlwb/
│   ├── chs/
│   │   ├── chp/
│   │   │   ├── makefile
│   │   │   ├── placefil.txt
│   │   │   └── sources
│   │   ├── chs/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── chs.reg
│   │   ├── chsbrkr.def
│   │   ├── chsbrkr.rc
│   │   ├── classid.hxx
│   │   ├── ctplus0.c
│   │   ├── ctplus0.h
│   │   ├── dirs
│   │   ├── exports.cxx
│   │   ├── issetup.reg
│   │   ├── iwbreak.cxx
│   │   ├── iwbreak.hxx
│   │   ├── iwbreak2.cxx
│   │   ├── langreg.hxx
│   │   ├── log.c
│   │   ├── log.h
│   │   ├── make
│   │   ├── msbibrkr.mak
│   │   ├── msbibrkr.mdp
│   │   ├── msbibrkr.ncb
│   │   ├── mssccprj.scc
│   │   ├── noise.chs
│   │   ├── pch.cxx
│   │   ├── precomp.h
│   │   ├── register.cxx
│   │   ├── sources.inc
│   │   ├── stemcf.cxx
│   │   ├── stemcf.hxx
│   │   ├── stemmer.cxx
│   │   ├── stemmer.hxx
│   │   ├── stemmer2.cxx
│   │   ├── thammer.h
│   │   ├── thammerp.h
│   │   ├── wbclassf.cxx
│   │   └── wbclassf.hxx
│   ├── chs2/
│   │   ├── src/
│   │   │   ├── whistler/
│   │   │   │   ├── chsbrkr.def
│   │   │   │   ├── classid.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── noise.chs
│   │   │   │   └── sources
│   │   │   ├── cfactory.cpp
│   │   │   ├── cfactory.h
│   │   │   ├── charfreq.cpp
│   │   │   ├── charfreq.h
│   │   │   ├── chsbrkr.cpp
│   │   │   ├── chsbrkr.dic
│   │   │   ├── chsbrkr.rc
│   │   │   ├── cunknown.cpp
│   │   │   ├── cunknown.h
│   │   │   ├── dirs
│   │   │   ├── errordef.h
│   │   │   ├── fixtable.cpp
│   │   │   ├── fixtable.h
│   │   │   ├── iwordbreaker.cpp
│   │   │   ├── iwordbreaker.h
│   │   │   ├── jargon.cpp
│   │   │   ├── jargon.h
│   │   │   ├── jargon1.cpp
│   │   │   ├── lexdef.h
│   │   │   ├── lexicon.cpp
│   │   │   ├── lexicon.h
│   │   │   ├── lexprop.h
│   │   │   ├── lock.h
│   │   │   ├── morph.h
│   │   │   ├── morph1.cpp
│   │   │   ├── morph2.cpp
│   │   │   ├── morph3.cpp
│   │   │   ├── morph4.cpp
│   │   │   ├── morph5.cpp
│   │   │   ├── morphw.cpp
│   │   │   ├── myafx.cpp
│   │   │   ├── myafx.h
│   │   │   ├── myplex.cpp
│   │   │   ├── myplex.h
│   │   │   ├── proofec.h
│   │   │   ├── registry.cpp
│   │   │   ├── registry.h
│   │   │   ├── resource.h
│   │   │   ├── scchardef.h
│   │   │   ├── server.cpp
│   │   │   ├── slmdef.h
│   │   │   ├── utility.cpp
│   │   │   ├── utility.h
│   │   │   ├── vssver.scc
│   │   │   ├── wbdicdef.h
│   │   │   ├── wbengine.cpp
│   │   │   ├── wbengine.h
│   │   │   ├── wcstack.h
│   │   │   ├── wordlink.cpp
│   │   │   ├── wordlink.h
│   │   │   ├── wrdbreak.cpp
│   │   │   └── wrdbreak.h
│   │   └── dirs
│   ├── cht/
│   │   ├── cht.reg
│   │   ├── chtbrkr.def
│   │   ├── chtbrkr.rc
│   │   ├── classid.hxx
│   │   ├── ctplus0.c
│   │   ├── ctplus0.h
│   │   ├── exports.cxx
│   │   ├── issetup.reg
│   │   ├── iwbreak.cxx
│   │   ├── iwbreak.hxx
│   │   ├── iwbreak2.cxx
│   │   ├── langreg.hxx
│   │   ├── log.c
│   │   ├── log.h
│   │   ├── makefile
│   │   ├── msbibrkr.mak
│   │   ├── msbibrkr.mdp
│   │   ├── msbibrkr.ncb
│   │   ├── mssccprj.scc
│   │   ├── noise.cht
│   │   ├── pch.cxx
│   │   ├── precomp.h
│   │   ├── register.cxx
│   │   ├── sources
│   │   ├── stemcf.cxx
│   │   ├── stemcf.hxx
│   │   ├── stemmer.cxx
│   │   ├── stemmer.hxx
│   │   ├── stemmer2.cxx
│   │   ├── thammer.h
│   │   ├── thammerp.h
│   │   ├── wbclassf.cxx
│   │   └── wbclassf.hxx
│   ├── cht2/
│   │   ├── srcs/
│   │   │   ├── altword.bin
│   │   │   ├── baselex.h
│   │   │   ├── chtbrkr.cpp
│   │   │   ├── chtbrkr.h
│   │   │   ├── chtbrkr64.def
│   │   │   ├── cnameprb.bin
│   │   │   ├── commver.rcv
│   │   │   ├── defbrkr.cpp
│   │   │   ├── defbrkr.h
│   │   │   ├── enameprb.bin
│   │   │   ├── export.cpp
│   │   │   ├── iwbrkr.h
│   │   │   ├── lexicon.h
│   │   │   ├── lexmgr.cpp
│   │   │   ├── lexmgr.h
│   │   │   ├── mainlex.bin
│   │   │   ├── makefile
│   │   │   ├── noise.cht
│   │   │   ├── propnoun.cpp
│   │   │   ├── propnoun.h
│   │   │   ├── regcom.cpp
│   │   │   ├── resource.rc
│   │   │   ├── rulelex.cpp
│   │   │   ├── rulelex.h
│   │   │   ├── scntable.h
│   │   │   ├── sources
│   │   │   ├── wordbrkr.h
│   │   │   └── wordbrkr.rcv
│   │   ├── dirs
│   │   └── readme.txt
│   ├── enu/
│   │   ├── tracer/
│   │   │   ├── inc/
│   │   │   │   └── tracer.h
│   │   │   ├── src/
│   │   │   │   ├── cintf.cpp
│   │   │   │   ├── global.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mutex.h
│   │   │   │   ├── sources
│   │   │   │   ├── tracer.cpp
│   │   │   │   ├── tracerdefault.h
│   │   │   │   ├── tracmain.cpp
│   │   │   │   └── tracmain.h
│   │   │   └── dirs
│   │   ├── wordbreaker/
│   │   │   ├── common/
│   │   │   │   └── inc/
│   │   │   │       ├── autohndl.h
│   │   │   │       ├── autoptr.h
│   │   │   │       ├── comdefs.h
│   │   │   │       ├── excption.h
│   │   │   │       ├── ftferror.h
│   │   │   │       ├── gtable.h
│   │   │   │       ├── memorymanagement.h
│   │   │   │       ├── regkey.h
│   │   │   │       ├── synchro.h
│   │   │   │       ├── trie.h
│   │   │   │       ├── vararray.h
│   │   │   │       ├── varbuff.h
│   │   │   │       ├── varstr.h
│   │   │   │       └── vartypes.h
│   │   │   ├── abbrev.cpp
│   │   │   ├── base.h
│   │   │   ├── custombreaking.cpp
│   │   │   ├── custombreaking.h
│   │   │   ├── enguk.rgs
│   │   │   ├── engus.rgs
│   │   │   ├── formats.cpp
│   │   │   ├── formats.h
│   │   │   ├── frenchtokenizer.cpp
│   │   │   ├── frenchtokenizer.h
│   │   │   ├── frnfrn.rgs
│   │   │   ├── global.cpp
│   │   │   ├── itlitl.rgs
│   │   │   ├── langsupport.cpp
│   │   │   ├── langsupport.h
│   │   │   ├── langwrbk.def
│   │   │   ├── makefile
│   │   │   ├── proparray.h
│   │   │   ├── propflags.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── spanishdict.cpp
│   │   │   ├── spanishdict.h
│   │   │   ├── spanishdict.txt
│   │   │   ├── spanishtokenizer.cpp
│   │   │   ├── spanishtokenizer.h
│   │   │   ├── spanishutils.cpp
│   │   │   ├── spanishutils.h
│   │   │   ├── spnmdr.rgs
│   │   │   ├── stdafx.h
│   │   │   ├── tokenizer.cpp
│   │   │   ├── tokenizer.h
│   │   │   ├── wbutils.h
│   │   │   ├── wordbreaker.cpp
│   │   │   ├── wordbreaker.idl
│   │   │   ├── wordbreaker.rc
│   │   │   ├── wrdbrk.cpp
│   │   │   ├── wrdbrk.h
│   │   │   └── wrdbrk.rgs
│   │   └── dirs
│   ├── kor/
│   │   ├── baseapi.cpp
│   │   ├── baseaux.cpp
│   │   ├── baseaux.hpp
│   │   ├── basecik.cpp
│   │   ├── basecik.hpp
│   │   ├── basecode.hpp
│   │   ├── basecore.hpp
│   │   ├── basedef.hpp
│   │   ├── basedict.cpp
│   │   ├── basedict.hpp
│   │   ├── basefunc.cpp
│   │   ├── basegbl.hpp
│   │   ├── baseirr.cpp
│   │   ├── baseirr.hpp
│   │   ├── basemain.cpp
│   │   ├── basemain.hpp
│   │   ├── basess.cpp
│   │   ├── basesub.cpp
│   │   ├── basesub.hpp
│   │   ├── basevsub.cpp
│   │   ├── basevsub.hpp
│   │   ├── bsdict.h
│   │   ├── bsfiledict.cpp
│   │   ├── cho2in.hpp
│   │   ├── classid.hxx
│   │   ├── compose.cpp
│   │   ├── convert.cpp
│   │   ├── convert.hpp
│   │   ├── ctplus0.cxx
│   │   ├── ctplus0.h
│   │   ├── exports.cxx
│   │   ├── fsadict.cpp
│   │   ├── fsadict.h
│   │   ├── hanguljaso.h
│   │   ├── hash.h
│   │   ├── heosadictheader.h
│   │   ├── init.cxx
│   │   ├── iwbreak.cxx
│   │   ├── iwbreak.hxx
│   │   ├── kor.reg
│   │   ├── korwbrkr.def
│   │   ├── korwbrkr.lex
│   │   ├── korwbrkr.rc
│   │   ├── maindict.cpp
│   │   ├── maindict.h
│   │   ├── makefile
│   │   ├── noise.kor
│   │   ├── pch.cxx
│   │   ├── pumsa.h
│   │   ├── readheosadict.cpp
│   │   ├── readheosadict.h
│   │   ├── readsilsadict.cpp
│   │   ├── readsilsadict.h
│   │   ├── register.cxx
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stdafx.h
│   │   ├── stemcf.cxx
│   │   ├── stemcf.hxx
│   │   ├── stemkor.h
│   │   ├── stemmer.cxx
│   │   ├── stemmer.hxx
│   │   ├── unitoint.cpp
│   │   ├── unitoint.h
│   │   ├── wbclassf.cxx
│   │   ├── wbclassf.hxx
│   │   └── wordhash.cpp
│   ├── kor2/
│   │   ├── src/
│   │   │   ├── _kor_name.h
│   │   │   ├── analyze.cpp
│   │   │   ├── analyze.h
│   │   │   ├── chart.cpp
│   │   │   ├── chart.h
│   │   │   ├── chartpool.cpp
│   │   │   ├── chartpool.h
│   │   │   ├── cierror.h
│   │   │   ├── ctplus.c
│   │   │   ├── ctplus.h
│   │   │   ├── defs.idl
│   │   │   ├── globals.h
│   │   │   ├── guessindex.cpp
│   │   │   ├── guessindex.h
│   │   │   ├── indexlist.cpp
│   │   │   ├── indexlist.h
│   │   │   ├── indexrec.cpp
│   │   │   ├── indexrec.h
│   │   │   ├── istemmer.cpp
│   │   │   ├── istemmer.h
│   │   │   ├── iwbreak.cpp
│   │   │   ├── iwbreak.h
│   │   │   ├── korwbrk.cpp
│   │   │   ├── korwbrk.def
│   │   │   ├── korwbrk.idl
│   │   │   ├── korwbrk.rc
│   │   │   ├── korwbrkr.lex
│   │   │   ├── lex.cpp
│   │   │   ├── lex.h
│   │   │   ├── lexinfo.h
│   │   │   ├── lookup.cpp
│   │   │   ├── lookup.h
│   │   │   ├── makefile
│   │   │   ├── memmgr.c
│   │   │   ├── memmgr.h
│   │   │   ├── morpho.cpp
│   │   │   ├── morpho.h
│   │   │   ├── noise.kor
│   │   │   ├── record.cpp
│   │   │   ├── record.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── stemmer.rgs
│   │   │   ├── token.cpp
│   │   │   ├── token.h
│   │   │   ├── trie.c
│   │   │   ├── trie.h
│   │   │   ├── uni.cpp
│   │   │   ├── uni.h
│   │   │   ├── unikor.cpp
│   │   │   ├── unikor.h
│   │   │   ├── wbdata.cpp
│   │   │   ├── wbdata.h
│   │   │   ├── wblog.cpp
│   │   │   ├── wblog.h
│   │   │   └── wordbreaker.rgs
│   │   └── dirs
│   ├── thai/
│   │   ├── classid.hxx
│   │   ├── ctplus0.cxx
│   │   ├── ctplus0.h
│   │   ├── exports.cxx
│   │   ├── init.cxx
│   │   ├── iwbreak.cxx
│   │   ├── iwbreak.hxx
│   │   ├── langreg.hxx
│   │   ├── makefile
│   │   ├── noise.tai
│   │   ├── noise.tha
│   │   ├── pch.cxx
│   │   ├── register.cxx
│   │   ├── sources
│   │   ├── stemcf.cxx
│   │   ├── stemcf.hxx
│   │   ├── stemmer.cxx
│   │   ├── stemmer.hxx
│   │   ├── taiwbrkr.def
│   │   ├── thai.reg
│   │   ├── thawbrkr.def
│   │   ├── thawbrkr.rc
│   │   ├── wbclassf.cxx
│   │   └── wbclassf.hxx
│   ├── thai2/
│   │   ├── sth/
│   │   │   ├── cbreaktree.hpp
│   │   │   ├── cmn_createfilew.c
│   │   │   ├── cmn_debug.h
│   │   │   ├── cmn_outputsystemerr.c
│   │   │   ├── common.h
│   │   │   ├── cthaibreaktree.cpp
│   │   │   ├── cthaibreaktree.hpp
│   │   │   ├── cthaisenttrieiter.cpp
│   │   │   ├── cthaisenttrieiter.hpp
│   │   │   ├── cthaitrieiter.cpp
│   │   │   ├── cthaitrieiter.hpp
│   │   │   ├── cthaitrigrambreak.cpp
│   │   │   ├── cthaitrigrambreak.h
│   │   │   ├── cthaitrigramtrieiter.cpp
│   │   │   ├── cthaitrigramtrieiter.hpp
│   │   │   ├── cthwb.cpp
│   │   │   ├── cthwb.hpp
│   │   │   ├── ctrie.cpp
│   │   │   ├── ctrie.hpp
│   │   │   ├── dbgmemp.h
│   │   │   ├── debug.c
│   │   │   ├── lexheader.h
│   │   │   ├── lexicon.h
│   │   │   ├── lextable.cpp
│   │   │   ├── lextable.hpp
│   │   │   ├── makefile
│   │   │   ├── mapio.c
│   │   │   ├── memcore.c
│   │   │   ├── misc.h
│   │   │   ├── nlglib.h
│   │   │   ├── precomp.h
│   │   │   ├── proofbase.h
│   │   │   ├── sources
│   │   │   ├── thwbdef.hpp
│   │   │   ├── thwbint.cpp
│   │   │   ├── thwbint.h
│   │   │   ├── thwbplat.h
│   │   │   ├── trie.c
│   │   │   ├── trie.h
│   │   │   ├── vendor.h
│   │   │   ├── wb_asserts.c
│   │   │   └── wb_asserts.h
│   │   ├── wb/
│   │   │   ├── classid.hxx
│   │   │   ├── ctplus0.cxx
│   │   │   ├── ctplus0.h
│   │   │   ├── exports.cxx
│   │   │   ├── init.cxx
│   │   │   ├── iwbreak.cxx
│   │   │   ├── iwbreak.hxx
│   │   │   ├── langreg.hxx
│   │   │   ├── makefile
│   │   │   ├── noise.tai
│   │   │   ├── noise.tha
│   │   │   ├── pch.cxx
│   │   │   ├── proofbase.h
│   │   │   ├── register.cxx
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stemcf.cxx
│   │   │   ├── stemcf.hxx
│   │   │   ├── stemmer.cxx
│   │   │   ├── stemmer.hxx
│   │   │   ├── thai.reg
│   │   │   ├── thawbrkr.def
│   │   │   ├── thawbrkr.rc
│   │   │   ├── thdic.lex
│   │   │   ├── thwbdef.hpp
│   │   │   ├── thwbint.h
│   │   │   ├── thwbplat.h
│   │   │   ├── trigram.lex
│   │   │   ├── wbclassf.cxx
│   │   │   └── wbclassf.hxx
│   │   └── dirs
│   └── dirs
├── msmq/
│   ├── published/
│   │   ├── idw/
│   │   │   ├── makefile
│   │   │   ├── mqtrace.cmd
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── makefile
│   │   │   ├── mq.h
│   │   │   ├── mqoai.h
│   │   │   └── sources
│   │   ├── lib/
│   │   │   ├── i386/
│   │   │   │   ├── makefile
│   │   │   │   ├── mqoa.lib
│   │   │   │   ├── mqoa.tlb
│   │   │   │   ├── mqoa10.tlb
│   │   │   │   ├── mqoa20.tlb
│   │   │   │   ├── mqrt.lib
│   │   │   │   └── sources
│   │   │   ├── ia64/
│   │   │   │   ├── makefile
│   │   │   │   ├── mqoa.lib
│   │   │   │   ├── mqoa.tlb
│   │   │   │   ├── mqoa10.tlb
│   │   │   │   ├── mqoa20.tlb
│   │   │   │   ├── mqrt.lib
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   └── dirs
│   ├── sdk/
│   │   └── samples/
│   │       ├── c_draw/
│   │       │   ├── res/
│   │       │   │   ├── disdraw.ico
│   │       │   │   └── disdraw.rc2
│   │       │   ├── c_draw.vcproj
│   │       │   ├── disdraw.cpp
│   │       │   ├── disdraw.dsp
│   │       │   ├── disdraw.h
│   │       │   ├── disdraw.mak
│   │       │   ├── disdraw.rc
│   │       │   ├── drawarea.cpp
│   │       │   ├── drawarea.h
│   │       │   ├── drawdlg.cpp
│   │       │   ├── drawdlg.h
│   │       │   ├── logindlg.cpp
│   │       │   ├── logindlg.h
│   │       │   ├── makefile
│   │       │   ├── readme.txt
│   │       │   ├── resource.h
│   │       │   ├── stdafx.cpp
│   │       │   └── stdafx.h
│   │       ├── direncrypt/
│   │       │   ├── direncrypt.cpp
│   │       │   ├── direncrypt.dsp
│   │       │   ├── direncrypt.mak
│   │       │   ├── direncrypt.vcproj
│   │       │   ├── makefile
│   │       │   └── readme.txt
│   │       ├── distcreate/
│   │       │   ├── distcreate.frm
│   │       │   ├── distcreate.vbp
│   │       │   ├── module1.bas
│   │       │   └── readme.txt
│   │       ├── dl_draw/
│   │       │   ├── dis_draw.bas
│   │       │   ├── dis_draw.frm
│   │       │   ├── dl_draw.vbp
│   │       │   ├── grouplist.frm
│   │       │   ├── grouplist.frx
│   │       │   └── readme.txt
│   │       ├── http/
│   │       │   ├── httpm.frm
│   │       │   ├── httpm.frx
│   │       │   ├── msmqhttp.vbp
│   │       │   └── readme.txt
│   │       ├── imp_draw/
│   │       │   ├── res/
│   │       │   │   ├── imp_draw.ico
│   │       │   │   └── imp_draw.rc2
│   │       │   ├── drawarea.cpp
│   │       │   ├── drawarea.h
│   │       │   ├── evhandle.cpp
│   │       │   ├── evhandle.h
│   │       │   ├── imp_dlg.cpp
│   │       │   ├── imp_dlg.h
│   │       │   ├── imp_draw.cpp
│   │       │   ├── imp_draw.dsp
│   │       │   ├── imp_draw.h
│   │       │   ├── imp_draw.mak
│   │       │   ├── imp_draw.rc
│   │       │   ├── imp_draw.vcproj
│   │       │   ├── logindlg.cpp
│   │       │   ├── logindlg.h
│   │       │   ├── makefile
│   │       │   ├── readme.txt
│   │       │   ├── resource.h
│   │       │   ├── stdafx.cpp
│   │       │   └── stdafx.h
│   │       ├── javadraw/
│   │       │   ├── clraction.java
│   │       │   ├── distdraw.java
│   │       │   ├── distdraw.vjp
│   │       │   ├── makefile
│   │       │   ├── namedlg.java
│   │       │   ├── readme.txt
│   │       │   ├── scribblec.java
│   │       │   ├── scribblel.java
│   │       │   └── stroke.java
│   │       ├── mqapitst/
│   │       │   ├── res/
│   │       │   │   ├── mqapitst.ico
│   │       │   │   ├── test.rc2
│   │       │   │   ├── testdoc.ico
│   │       │   │   └── toolbar.bmp
│   │       │   ├── closqdlg.cpp
│   │       │   ├── closqdlg.h
│   │       │   ├── crqdlg.cpp
│   │       │   ├── crqdlg.h
│   │       │   ├── delqdlg.cpp
│   │       │   ├── delqdlg.h
│   │       │   ├── locatdlg.cpp
│   │       │   ├── locatdlg.h
│   │       │   ├── mainfrm.cpp
│   │       │   ├── mainfrm.h
│   │       │   ├── makefile
│   │       │   ├── mqapitst.cpp
│   │       │   ├── mqapitst.dsp
│   │       │   ├── mqapitst.h
│   │       │   ├── mqapitst.mak
│   │       │   ├── mqapitst.rc
│   │       │   ├── mqapitst.vcproj
│   │       │   ├── openqdlg.cpp
│   │       │   ├── openqdlg.h
│   │       │   ├── readme.txt
│   │       │   ├── recvmdlg.cpp
│   │       │   ├── recvmdlg.h
│   │       │   ├── recwdlg.cpp
│   │       │   ├── recwdlg.h
│   │       │   ├── resource.h
│   │       │   ├── sendmdlg.cpp
│   │       │   ├── sendmdlg.h
│   │       │   ├── stdafx.cpp
│   │       │   ├── stdafx.h
│   │       │   ├── testdoc.cpp
│   │       │   ├── testdoc.h
│   │       │   ├── testview.cpp
│   │       │   └── testview.h
│   │       ├── mqasp/
│   │       │   ├── closeq.asp
│   │       │   ├── closeq2.asp
│   │       │   ├── createq.asp
│   │       │   ├── createq2.asp
│   │       │   ├── default.asp
│   │       │   ├── deleteq.asp
│   │       │   ├── deleteq2.asp
│   │       │   ├── global.asa
│   │       │   ├── listq.asp
│   │       │   ├── openq.asp
│   │       │   ├── openq2.asp
│   │       │   ├── readme.txt
│   │       │   ├── recvmsg.asp
│   │       │   └── sendmsg.asp
│   │       ├── mqf_draw/
│   │       │   ├── res/
│   │       │   │   ├── disdraw.ico
│   │       │   │   └── disdraw.rc2
│   │       │   ├── connectdlg.cpp
│   │       │   ├── connectdlg.h
│   │       │   ├── drawarea.cpp
│   │       │   ├── drawarea.h
│   │       │   ├── drawdlg.cpp
│   │       │   ├── drawdlg.h
│   │       │   ├── logindlg.cpp
│   │       │   ├── logindlg.h
│   │       │   ├── makefile
│   │       │   ├── mqf_draw.dsp
│   │       │   ├── mqf_draw.mak
│   │       │   ├── mqf_draw.vcproj
│   │       │   ├── mqfdraw.cpp
│   │       │   ├── mqfdraw.h
│   │       │   ├── mqfdraw.rc
│   │       │   ├── readme.txt
│   │       │   ├── resource.h
│   │       │   ├── stdafx.cpp
│   │       │   └── stdafx.h
│   │       ├── mqpers/
│   │       │   ├── graphobj/
│   │       │   │   ├── dlldatax.c
│   │       │   │   ├── dlldatax.h
│   │       │   │   ├── graphobj.cpp
│   │       │   │   ├── graphobj.def
│   │       │   │   ├── graphobj.dep
│   │       │   │   ├── graphobj.dsp
│   │       │   │   ├── graphobj.idl
│   │       │   │   ├── graphobj.rc
│   │       │   │   ├── graphobj.vcproj
│   │       │   │   ├── graphobjps.def
│   │       │   │   ├── ipersiststm.h
│   │       │   │   ├── line.cpp
│   │       │   │   ├── line.h
│   │       │   │   ├── line.rgs
│   │       │   │   ├── makefile
│   │       │   │   ├── point.cpp
│   │       │   │   ├── point.h
│   │       │   │   ├── point.rgs
│   │       │   │   ├── resource.h
│   │       │   │   ├── stdafx.cpp
│   │       │   │   └── stdafx.h
│   │       │   ├── rcv/
│   │       │   │   ├── main.cpp
│   │       │   │   ├── makefile
│   │       │   │   ├── rcv.dep
│   │       │   │   ├── rcv.dsp
│   │       │   │   └── rcv.vcproj
│   │       │   ├── snd/
│   │       │   │   ├── main.cpp
│   │       │   │   ├── makefile
│   │       │   │   ├── snd.dep
│   │       │   │   ├── snd.dsp
│   │       │   │   ├── snd.vcproj
│   │       │   │   ├── stdafx.cpp
│   │       │   │   └── stdafx.h
│   │       │   ├── makefile
│   │       │   └── queuedef.h
│   │       ├── mqport/
│   │       │   ├── makefile
│   │       │   ├── mqport.cpp
│   │       │   ├── mqport.dsp
│   │       │   ├── mqport.mak
│   │       │   └── readme.txt
│   │       ├── mqtestoa/
│   │       │   ├── guids.cpp
│   │       │   ├── makefile
│   │       │   ├── mqtestoa.cpp
│   │       │   ├── mqtestoa.dsp
│   │       │   ├── mqtestoa.mak
│   │       │   └── readme.txt
│   │       ├── mqtrans/
│   │       │   ├── makefile
│   │       │   ├── mqtrans.cpp
│   │       │   ├── mqtrans.dsp
│   │       │   ├── mqtrans.mak
│   │       │   └── readme.txt
│   │       ├── mqtrigger/
│   │       │   ├── mqtrig/
│   │       │   │   ├── frmmonitor.frm
│   │       │   │   ├── makefile
│   │       │   │   ├── mqtrigger.vbp
│   │       │   │   ├── mssccprj.scc
│   │       │   │   └── trigger.bas
│   │       │   ├── permain/
│   │       │   │   ├── cs.h
│   │       │   │   ├── frmplcfg.frm
│   │       │   │   ├── makefile
│   │       │   │   ├── perfmain.def
│   │       │   │   ├── permain.cpp
│   │       │   │   └── permain.dsp
│   │       │   ├── makefile
│   │       │   └── readme.txt
│   │       ├── msmqtest/
│   │       │   ├── makefile
│   │       │   ├── msmqtest.c
│   │       │   ├── msmqtest.dsp
│   │       │   ├── msmqtest.mak
│   │       │   └── readme.txt
│   │       ├── multi_dest_draw/
│   │       │   ├── multi_dest_draw.bas
│   │       │   ├── multi_dest_draw.frm
│   │       │   ├── multi_dest_draw.vbp
│   │       │   ├── readme.txt
│   │       │   └── vb_draw_type.frm
│   │       ├── multicast_draw/
│   │       │   ├── dis_draw.bas
│   │       │   ├── dis_draw.frm
│   │       │   ├── multicast_draw.vbp
│   │       │   ├── multicastdefs.frm
│   │       │   ├── readme.txt
│   │       │   └── vb_draw.bas
│   │       ├── replyall/
│   │       │   ├── readme.txt
│   │       │   ├── replyall.frm
│   │       │   └── replyall.vbp
│   │       ├── vb_draw/
│   │       │   ├── dis_draw.bas
│   │       │   ├── dis_draw.frm
│   │       │   ├── readme.txt
│   │       │   ├── vb_draw.bas
│   │       │   ├── vb_draw.frm
│   │       │   └── vb_draw.vbp
│   │       ├── vb_lookupid/
│   │       │   ├── readme.txt
│   │       │   ├── vb_lookupid.frm
│   │       │   ├── vb_lookupid.vbp
│   │       │   ├── vb_lookupid.vbw
│   │       │   └── vb_messages.frm
│   │       ├── vbtrans/
│   │       │   ├── form1.frm
│   │       │   ├── form1.frx
│   │       │   ├── readme.txt
│   │       │   └── vbtrans.vbp
│   │       ├── makefile
│   │       └── readme.txt
│   ├── src/
│   │   ├── ac/
│   │   │   ├── driver/
│   │   │   │   ├── ac.dsp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dump/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── actest.cpp
│   │   │   │   ├── actest.dsp
│   │   │   │   ├── connect.cpp
│   │   │   │   ├── connect.h
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── handle.cpp
│   │   │   │   ├── handle.h
│   │   │   │   ├── init.cpp
│   │   │   │   ├── init.h
│   │   │   │   ├── makefile
│   │   │   │   ├── message.cpp
│   │   │   │   ├── message.h
│   │   │   │   ├── packet.cpp
│   │   │   │   ├── packet.h
│   │   │   │   ├── queue.cpp
│   │   │   │   ├── queue.h
│   │   │   │   ├── sources
│   │   │   │   └── stdh.h
│   │   │   ├── win95/
│   │   │   │   ├── ntddk95.h
│   │   │   │   ├── ntdef95.h
│   │   │   │   └── platform.h
│   │   │   ├── winnt/
│   │   │   │   ├── guidop.h
│   │   │   │   ├── mm.h
│   │   │   │   └── platform.h
│   │   │   ├── ac.dsw
│   │   │   ├── acctl32.cxx
│   │   │   ├── acctl32.h
│   │   │   ├── acheap.h
│   │   │   ├── acp.h
│   │   │   ├── actempl.h
│   │   │   ├── avl.cxx
│   │   │   ├── avl.h
│   │   │   ├── bitmap.cxx
│   │   │   ├── bitmap.h
│   │   │   ├── cancel.cxx
│   │   │   ├── cleanup.cxx
│   │   │   ├── close.cxx
│   │   │   ├── control.cxx
│   │   │   ├── crc32.h
│   │   │   ├── create.cxx
│   │   │   ├── cursor.cxx
│   │   │   ├── cursor.h
│   │   │   ├── data.cxx
│   │   │   ├── data.h
│   │   │   ├── devext.h
│   │   │   ├── dirs
│   │   │   ├── dl.cxx
│   │   │   ├── dl.h
│   │   │   ├── dump.cpp
│   │   │   ├── dump.h
│   │   │   ├── heap.cxx
│   │   │   ├── heap.h
│   │   │   ├── htable.cxx
│   │   │   ├── htable.h
│   │   │   ├── init.cxx
│   │   │   ├── internal.h
│   │   │   ├── irp2pkt.cxx
│   │   │   ├── irp2pkt.h
│   │   │   ├── irplist.h
│   │   │   ├── kernel95.cxx
│   │   │   ├── list.h
│   │   │   ├── localsend.cxx
│   │   │   ├── localsend.h
│   │   │   ├── lock.h
│   │   │   ├── mk95head.bat
│   │   │   ├── mqac.rc
│   │   │   ├── nt95.cxx
│   │   │   ├── ntp.h
│   │   │   ├── object.cxx
│   │   │   ├── object.h
│   │   │   ├── packet.cxx
│   │   │   ├── packet.h
│   │   │   ├── pktbuf.h
│   │   │   ├── priolist.h
│   │   │   ├── qbase.cxx
│   │   │   ├── qbase.h
│   │   │   ├── qentry.h
│   │   │   ├── qgroup.cxx
│   │   │   ├── qgroup.h
│   │   │   ├── qm.cxx
│   │   │   ├── qm.h
│   │   │   ├── qproxy.cxx
│   │   │   ├── qproxy.h
│   │   │   ├── queue.cxx
│   │   │   ├── queue.h
│   │   │   ├── quser.cxx
│   │   │   ├── quser.h
│   │   │   ├── qxact.cxx
│   │   │   ├── qxact.h
│   │   │   ├── resource.h
│   │   │   ├── sched.cxx
│   │   │   ├── sched.h
│   │   │   ├── sortq.cxx
│   │   │   ├── sortq.h
│   │   │   ├── sources.inc
│   │   │   ├── store.cxx
│   │   │   ├── store.h
│   │   │   ├── timer.cxx
│   │   │   ├── timer.h
│   │   │   └── ver.rc
│   │   ├── activex/
│   │   │   ├── lib/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── utilx.cpp
│   │   │   │   └── utilx.h
│   │   │   ├── mqdict/
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── dispids.h
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── guids.h
│   │   │   │   ├── localobj.h
│   │   │   │   ├── mqdict.cpp
│   │   │   │   ├── mqdict.def
│   │   │   │   ├── mqdict.dsp
│   │   │   │   ├── mqdict.odl
│   │   │   │   ├── mqdict.rc
│   │   │   │   ├── mqdict.rc2
│   │   │   │   ├── oautil.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resrc1.h
│   │   │   │   └── ver.rc
│   │   │   ├── mqoa/
│   │   │   │   ├── app.cpp
│   │   │   │   ├── app.h
│   │   │   │   ├── app.rgs
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── dest.cpp
│   │   │   │   ├── dest.h
│   │   │   │   ├── dest.rgs
│   │   │   │   ├── dispids.h
│   │   │   │   ├── event.cpp
│   │   │   │   ├── event.h
│   │   │   │   ├── event.rgs
│   │   │   │   ├── event2.h
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── guids.h
│   │   │   │   ├── ilock.cpp
│   │   │   │   ├── ilock.h
│   │   │   │   ├── istm.cpp
│   │   │   │   ├── istm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── management.cpp
│   │   │   │   ├── management.h
│   │   │   │   ├── management.rgs
│   │   │   │   ├── mq_h.txt
│   │   │   │   ├── mqoa.cpp
│   │   │   │   ├── mqoa.def
│   │   │   │   ├── mqoa.dsp
│   │   │   │   ├── mqoa.rc
│   │   │   │   ├── mqoai.idl
│   │   │   │   ├── mqoai_i_.c
│   │   │   │   ├── msg.cpp
│   │   │   │   ├── msg.h
│   │   │   │   ├── msg.rgs
│   │   │   │   ├── oautil.h
│   │   │   │   ├── q.cpp
│   │   │   │   ├── q.h
│   │   │   │   ├── q.rgs
│   │   │   │   ├── qinfo.cpp
│   │   │   │   ├── qinfo.h
│   │   │   │   ├── qinfo.rgs
│   │   │   │   ├── qinfos.cpp
│   │   │   │   ├── qinfos.h
│   │   │   │   ├── qinfos.rgs
│   │   │   │   ├── query.cpp
│   │   │   │   ├── query.h
│   │   │   │   ├── query.rgs
│   │   │   │   ├── resrc1.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── trd.txt
│   │   │   │   ├── ver.rc
│   │   │   │   ├── xact.cpp
│   │   │   │   ├── xact.h
│   │   │   │   ├── xact.rgs
│   │   │   │   ├── xdispdtc.cpp
│   │   │   │   ├── xdispdtc.h
│   │   │   │   ├── xdispdtc.rgs
│   │   │   │   ├── xdisper.cpp
│   │   │   │   ├── xdisper.h
│   │   │   │   └── xdisper.rgs
│   │   │   ├── mqoa10/
│   │   │   │   ├── makefile
│   │   │   │   ├── mqoa10.idl
│   │   │   │   ├── mqoa10.rc
│   │   │   │   ├── sources
│   │   │   │   └── ver.rc
│   │   │   ├── mqoa20/
│   │   │   │   ├── makefile
│   │   │   │   ├── mqoa20.idl
│   │   │   │   ├── mqoa20.rc
│   │   │   │   ├── sources
│   │   │   │   └── ver.rc
│   │   │   ├── mqoatlb/
│   │   │   │   ├── makefile
│   │   │   │   ├── mqoatlb.rc
│   │   │   │   ├── sources
│   │   │   │   └── ver.rc
│   │   │   └── dirs
│   │   ├── admin/
│   │   │   ├── mqsnap/
│   │   │   │   ├── admmsg.cpp
│   │   │   │   ├── admmsg.h
│   │   │   │   ├── adsutil.cpp
│   │   │   │   ├── adsutil.h
│   │   │   │   ├── aliasgen.cpp
│   │   │   │   ├── aliasgen.h
│   │   │   │   ├── aliasq.cpp
│   │   │   │   ├── aliasq.h
│   │   │   │   ├── aliasq.rgs
│   │   │   │   ├── alloc.cpp
│   │   │   │   ├── atlapp.h
│   │   │   │   ├── atlmyimpl.cpp
│   │   │   │   ├── atlsnap.h
│   │   │   │   ├── certgen.cpp
│   │   │   │   ├── certgen.h
│   │   │   │   ├── client.cpp
│   │   │   │   ├── client.h
│   │   │   │   ├── cmpmrout.cpp
│   │   │   │   ├── cmpmrout.h
│   │   │   │   ├── compdiag.cpp
│   │   │   │   ├── compdiag.h
│   │   │   │   ├── compext.cpp
│   │   │   │   ├── compext.h
│   │   │   │   ├── compgen.cpp
│   │   │   │   ├── compgen.h
│   │   │   │   ├── compmsmq.ico
│   │   │   │   ├── compsite.cpp
│   │   │   │   ├── compsite.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── deppage.cpp
│   │   │   │   ├── deppage.h
│   │   │   │   ├── dsext.h
│   │   │   │   ├── dssec.h
│   │   │   │   ├── edataobj.cpp
│   │   │   │   ├── edataobj.h
│   │   │   │   ├── entergen.cpp
│   │   │   │   ├── entergen.h
│   │   │   │   ├── entprise.ico
│   │   │   │   ├── foreign.rgs
│   │   │   │   ├── forgcomp.cpp
│   │   │   │   ├── forgcomp.h
│   │   │   │   ├── forgdata.cpp
│   │   │   │   ├── forgdata.h
│   │   │   │   ├── forgpage.cpp
│   │   │   │   ├── forgpage.h
│   │   │   │   ├── forgsite.cpp
│   │   │   │   ├── forgsite.h
│   │   │   │   ├── frslist.cpp
│   │   │   │   ├── frslist.h
│   │   │   │   ├── generrpg.cpp
│   │   │   │   ├── generrpg.h
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── icons.h
│   │   │   │   ├── infodlg.cpp
│   │   │   │   ├── infodlg.h
│   │   │   │   ├── linkdata.cpp
│   │   │   │   ├── linkdata.h
│   │   │   │   ├── linkdata.rgs
│   │   │   │   ├── linkgen.cpp
│   │   │   │   ├── linkgen.h
│   │   │   │   ├── localadm.cpp
│   │   │   │   ├── localadm.h
│   │   │   │   ├── localcrt.cpp
│   │   │   │   ├── localcrt.h
│   │   │   │   ├── localutl.cpp
│   │   │   │   ├── localutl.h
│   │   │   │   ├── lqdsply.cpp
│   │   │   │   ├── lqdsply.h
│   │   │   │   ├── machdomain.cpp
│   │   │   │   ├── machdomain.h
│   │   │   │   ├── machtrac.cpp
│   │   │   │   ├── machtrac.h
│   │   │   │   ├── makefile
│   │   │   │   ├── message.cpp
│   │   │   │   ├── message.h
│   │   │   │   ├── mgmtext.cpp
│   │   │   │   ├── mgmtext.h
│   │   │   │   ├── mobile.cpp
│   │   │   │   ├── mobile.h
│   │   │   │   ├── mqdspage.h
│   │   │   │   ├── mqppage.cpp
│   │   │   │   ├── mqppage.h
│   │   │   │   ├── mqsnap.cpp
│   │   │   │   ├── mqsnap.def
│   │   │   │   ├── mqsnap.dsp
│   │   │   │   ├── mqsnap.idl
│   │   │   │   ├── mqsnap.rc
│   │   │   │   ├── mqsnapps.def
│   │   │   │   ├── mqsnhlps.h
│   │   │   │   ├── mqusrcrt.rgs
│   │   │   │   ├── msgbody.cpp
│   │   │   │   ├── msgbody.h
│   │   │   │   ├── msggen.cpp
│   │   │   │   ├── msggen.h
│   │   │   │   ├── msgq.cpp
│   │   │   │   ├── msgq.h
│   │   │   │   ├── msgsndr.cpp
│   │   │   │   ├── msgsndr.h
│   │   │   │   ├── msmqcext.rgs
│   │   │   │   ├── msmqentr.rgs
│   │   │   │   ├── msmqlink.cpp
│   │   │   │   ├── msmqlink.h
│   │   │   │   ├── msmqprvq.rgs
│   │   │   │   ├── msmqqext.rgs
│   │   │   │   ├── newalias.cpp
│   │   │   │   ├── newalias.h
│   │   │   │   ├── newrule.cpp
│   │   │   │   ├── newrule.h
│   │   │   │   ├── newtrig.cpp
│   │   │   │   ├── newtrig.h
│   │   │   │   ├── privadm.cpp
│   │   │   │   ├── privadm.h
│   │   │   │   ├── privsec.cpp
│   │   │   │   ├── qext.cpp
│   │   │   │   ├── qext.h
│   │   │   │   ├── qgeneral.cpp
│   │   │   │   ├── qgeneral.h
│   │   │   │   ├── qmltcast.cpp
│   │   │   │   ├── qmltcast.h
│   │   │   │   ├── qname.cpp
│   │   │   │   ├── qname.h
│   │   │   │   ├── queue.ico
│   │   │   │   ├── rdmsg.cpp
│   │   │   │   ├── rdmsg.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── restart.cpp
│   │   │   │   ├── restart.h
│   │   │   │   ├── rule.cpp
│   │   │   │   ├── rule.h
│   │   │   │   ├── ruleact.cpp
│   │   │   │   ├── ruleact.h
│   │   │   │   ├── rulecond.cpp
│   │   │   │   ├── rulecond.h
│   │   │   │   ├── ruledef.cpp
│   │   │   │   ├── ruledef.h
│   │   │   │   ├── server.ico
│   │   │   │   ├── service.cpp
│   │   │   │   ├── sitegate.cpp
│   │   │   │   ├── sitegate.h
│   │   │   │   ├── sitelink.ico
│   │   │   │   ├── snapin.cpp
│   │   │   │   ├── snapin.h
│   │   │   │   ├── snapin.rgs
│   │   │   │   ├── snpnerr.h
│   │   │   │   ├── snpnode.h
│   │   │   │   ├── snpnres.h
│   │   │   │   ├── snpnscp.h
│   │   │   │   ├── snpqueue.cpp
│   │   │   │   ├── snpqueue.h
│   │   │   │   ├── sources
│   │   │   │   ├── srvcsec.cpp
│   │   │   │   ├── srvcsec.h
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── storage.cpp
│   │   │   │   ├── storage.h
│   │   │   │   ├── strconv.cpp
│   │   │   │   ├── strconv.h
│   │   │   │   ├── sysq.cpp
│   │   │   │   ├── sysq.h
│   │   │   │   ├── testmsg.cpp
│   │   │   │   ├── testmsg.h
│   │   │   │   ├── trigadm.cpp
│   │   │   │   ├── trigadm.h
│   │   │   │   ├── trigdef.cpp
│   │   │   │   ├── trigdef.h
│   │   │   │   ├── triggen.cpp
│   │   │   │   ├── triggen.h
│   │   │   │   ├── trigger.cpp
│   │   │   │   ├── trigger.h
│   │   │   │   ├── trigprop.cpp
│   │   │   │   ├── trigprop.h
│   │   │   │   ├── usercert.cpp
│   │   │   │   ├── usercert.h
│   │   │   │   ├── usercert.rgs
│   │   │   │   └── ver.rc
│   │   │   ├── policy/
│   │   │   │   └── adm/
│   │   │   │       └── msmq.adm
│   │   │   └── dirs
│   │   ├── apps/
│   │   │   ├── autorec/
│   │   │   │   ├── autorec.cpp
│   │   │   │   └── autorec.dsp
│   │   │   ├── bkuprstr/
│   │   │   │   ├── backup.cpp
│   │   │   │   ├── br.cpp
│   │   │   │   ├── br.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mqbkup.dsp
│   │   │   │   ├── mqbkup.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── restore.cpp
│   │   │   │   ├── sources
│   │   │   │   └── ver.rc
│   │   │   ├── bvt/
│   │   │   │   ├── automat/
│   │   │   │   │   ├── common/
│   │   │   │   │   │   ├── auto.bat
│   │   │   │   │   │   ├── fsignal.bat
│   │   │   │   │   │   └── fwait.bat
│   │   │   │   │   ├── x86/
│   │   │   │   │   │   ├── falrem.bat
│   │   │   │   │   │   ├── setup.bat
│   │   │   │   │   │   └── tempansf.txt
│   │   │   │   │   └── readme.txt
│   │   │   │   ├── falset/
│   │   │   │   │   ├── falset.cpp
│   │   │   │   │   ├── falset.dsp
│   │   │   │   │   ├── falset.mak
│   │   │   │   │   └── falset1.c
│   │   │   │   ├── hauthen/
│   │   │   │   │   ├── authni.idl
│   │   │   │   │   ├── hauthen.h
│   │   │   │   │   ├── hauthenc.cpp
│   │   │   │   │   ├── hauthenc.dsp
│   │   │   │   │   ├── hauthenc.mak
│   │   │   │   │   ├── hauthens.cpp
│   │   │   │   │   ├── hauthens.dsp
│   │   │   │   │   ├── hauthens.mak
│   │   │   │   │   ├── makeidl.mak
│   │   │   │   │   ├── mk.cmd
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── rpcbvt.bat
│   │   │   │   │   ├── sidtext.cpp
│   │   │   │   │   └── sidtext.h
│   │   │   │   ├── mqbvt/
│   │   │   │   │   ├── auth.cpp
│   │   │   │   │   ├── client.cpp
│   │   │   │   │   ├── encrpt.cpp
│   │   │   │   │   ├── errorh.h
│   │   │   │   │   ├── handleer.cpp
│   │   │   │   │   ├── imp.cpp
│   │   │   │   │   ├── init.cpp
│   │   │   │   │   ├── level8.cpp
│   │   │   │   │   ├── locateq.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqadmapi.cpp
│   │   │   │   │   ├── mqbvt.dsp
│   │   │   │   │   ├── mqbvt.htm
│   │   │   │   │   ├── mqbvt.mak
│   │   │   │   │   ├── mqbvt1.mak
│   │   │   │   │   ├── mqbvtse.cpp
│   │   │   │   │   ├── mqdlimp.cpp
│   │   │   │   │   ├── mqdlrt.h
│   │   │   │   │   ├── mqf.cpp
│   │   │   │   │   ├── mqf.h
│   │   │   │   │   ├── mqmain.cpp
│   │   │   │   │   ├── mqparams.h
│   │   │   │   │   ├── mqtrig.cpp
│   │   │   │   │   ├── mqwgbvt.bat
│   │   │   │   │   ├── msmqbvt.h
│   │   │   │   │   ├── ntlog.h
│   │   │   │   │   ├── ptrs.h
│   │   │   │   │   ├── qsetget.cpp
│   │   │   │   │   ├── randstr.cpp
│   │   │   │   │   ├── randstr.h
│   │   │   │   │   ├── sec.h
│   │   │   │   │   ├── sendrcv.cpp
│   │   │   │   │   ├── service.cpp
│   │   │   │   │   ├── service.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── srmp.cpp
│   │   │   │   │   ├── string.cpp
│   │   │   │   │   ├── trans.cpp
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   ├── ver.rc
│   │   │   │   │   ├── xact.cpp
│   │   │   │   │   └── xtofn.cpp
│   │   │   │   ├── scripts/
│   │   │   │   │   ├── falrem.bat
│   │   │   │   │   ├── mqupdate.bat
│   │   │   │   │   └── setup.bat
│   │   │   │   ├── tservice/
│   │   │   │   │   ├── cliserv/
│   │   │   │   │   │   ├── client.cpp
│   │   │   │   │   │   ├── cliserv.cpp
│   │   │   │   │   │   ├── cliserv.dsp
│   │   │   │   │   │   ├── cliserv.h
│   │   │   │   │   │   ├── cliserv.mak
│   │   │   │   │   │   ├── privlg.cpp
│   │   │   │   │   │   └── rpccli.cpp
│   │   │   │   │   ├── secclic/
│   │   │   │   │   │   ├── secclic.cpp
│   │   │   │   │   │   ├── secclic.dsp
│   │   │   │   │   │   └── secclic.mak
│   │   │   │   │   ├── secservc/
│   │   │   │   │   │   ├── secservc.cpp
│   │   │   │   │   │   ├── secservc.dsp
│   │   │   │   │   │   └── secservc.mak
│   │   │   │   │   ├── secservs/
│   │   │   │   │   │   ├── _adsi.h
│   │   │   │   │   │   ├── adsistub.cpp
│   │   │   │   │   │   ├── dirobj.cpp
│   │   │   │   │   │   ├── secadsi.cpp
│   │   │   │   │   │   ├── secadsi.h
│   │   │   │   │   │   ├── secrpcs.cpp
│   │   │   │   │   │   ├── secservs.cpp
│   │   │   │   │   │   ├── secservs.dsp
│   │   │   │   │   │   ├── secservs.h
│   │   │   │   │   │   ├── secservs.mak
│   │   │   │   │   │   ├── service.cpp
│   │   │   │   │   │   ├── showcred.cpp
│   │   │   │   │   │   ├── sidtext.cpp
│   │   │   │   │   │   └── sidtext.h
│   │   │   │   │   ├── instcli.cmd
│   │   │   │   │   ├── instsrv.cmd
│   │   │   │   │   ├── makeidl.mak
│   │   │   │   │   ├── mk.cmd
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── secall.h
│   │   │   │   │   ├── seccli.h
│   │   │   │   │   ├── secrpc.h
│   │   │   │   │   ├── secserv.h
│   │   │   │   │   ├── secsif.idl
│   │   │   │   │   ├── tgcread.cmd
│   │   │   │   │   ├── tkcreate.cmd
│   │   │   │   │   ├── tkerbad.cmd
│   │   │   │   │   └── tkerbc2.cmd
│   │   │   │   ├── vbl/
│   │   │   │   │   ├── autobvt.cmd
│   │   │   │   │   ├── base.bat
│   │   │   │   │   └── mqbvt.hta
│   │   │   │   ├── backenv.bat
│   │   │   │   ├── dirs
│   │   │   │   ├── mk.cmd
│   │   │   │   ├── prepbvt.cmd
│   │   │   │   └── setenv.bat
│   │   │   ├── delques/
│   │   │   │   └── delques.cpp
│   │   │   ├── diag/
│   │   │   │   ├── comment/
│   │   │   │   │   ├── comment.awk
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── explain.cmd
│   │   │   │   │   ├── geterrs.awk
│   │   │   │   │   ├── geterrs.cmd
│   │   │   │   │   ├── getnterr.cmd
│   │   │   │   │   ├── getptrou.awk
│   │   │   │   │   ├── getpts.awk
│   │   │   │   │   ├── getrouts.awk
│   │   │   │   │   ├── getrouts.cmd
│   │   │   │   │   ├── ignore.txt
│   │   │   │   │   ├── makefil0
│   │   │   │   │   ├── mqlog.cmd
│   │   │   │   │   ├── nterrs.txt
│   │   │   │   │   ├── points.txt
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── repeat.awk
│   │   │   │   │   └── sortrout.awk
│   │   │   │   ├── recovery/
│   │   │   │   │   ├── analyze.awk
│   │   │   │   │   └── divider.awk
│   │   │   │   ├── xtime/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── xtime.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── t3.txt
│   │   │   │   ├── testfile1.txt
│   │   │   │   └── testfile2.txt
│   │   │   ├── mqapitst/
│   │   │   │   ├── res/
│   │   │   │   │   ├── mqapitst.ico
│   │   │   │   │   ├── test.rc2
│   │   │   │   │   ├── testdoc.ico
│   │   │   │   │   └── toolbar.bmp
│   │   │   │   ├── closqdlg.cpp
│   │   │   │   ├── closqdlg.h
│   │   │   │   ├── crqdlg.cpp
│   │   │   │   ├── crqdlg.h
│   │   │   │   ├── delqdlg.cpp
│   │   │   │   ├── delqdlg.h
│   │   │   │   ├── locatdlg.cpp
│   │   │   │   ├── locatdlg.h
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── mqapitst.cpp
│   │   │   │   ├── mqapitst.dsp
│   │   │   │   ├── mqapitst.h
│   │   │   │   ├── mqapitst.rc
│   │   │   │   ├── openqdlg.cpp
│   │   │   │   ├── openqdlg.h
│   │   │   │   ├── recvmdlg.cpp
│   │   │   │   ├── recvmdlg.h
│   │   │   │   ├── recwdlg.cpp
│   │   │   │   ├── recwdlg.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sendmdlg.cpp
│   │   │   │   ├── sendmdlg.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── testdoc.cpp
│   │   │   │   ├── testdoc.h
│   │   │   │   ├── testview.cpp
│   │   │   │   └── testview.h
│   │   │   ├── mqattrib/
│   │   │   │   ├── main.cpp
│   │   │   │   ├── mqattrib.dsp
│   │   │   │   └── verify.cpp
│   │   │   ├── mqbench/
│   │   │   │   ├── excel.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mqbench.cpp
│   │   │   │   ├── mqbench.dsp
│   │   │   │   ├── mqbench.dsw
│   │   │   │   ├── readme.txt
│   │   │   │   └── sources
│   │   │   ├── mqconfig/
│   │   │   │   ├── mqconfig.cpp
│   │   │   │   ├── mqconfig.dsp
│   │   │   │   ├── mqconfig.rc
│   │   │   │   └── resource.h
│   │   │   ├── mqdiag/
│   │   │   │   ├── base/
│   │   │   │   │   ├── base.cpp
│   │   │   │   │   ├── base.dsp
│   │   │   │   │   ├── base.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── comapps/
│   │   │   │   │   └── mqsendex/
│   │   │   │   │       ├── makefile
│   │   │   │   │       ├── mqsendex.clw
│   │   │   │   │       ├── mqsendex.cpp
│   │   │   │   │       ├── mqsendex.dsp
│   │   │   │   │       ├── mqsendex.dsw
│   │   │   │   │       ├── mqsendex.h
│   │   │   │   │       ├── mqsendex.rc
│   │   │   │   │       ├── mqsendexdlg.cpp
│   │   │   │   │       ├── mqsendexdlg.h
│   │   │   │   │       ├── readme.txt
│   │   │   │   │       ├── resource.h
│   │   │   │   │       ├── sources
│   │   │   │   │       ├── stdafx.cpp
│   │   │   │   │       └── stdafx.h
│   │   │   │   ├── mqactive/
│   │   │   │   │   ├── actions.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqactive.cpp
│   │   │   │   │   ├── mqactive.def
│   │   │   │   │   ├── qmstate.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── ver.rc
│   │   │   │   ├── mqping/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqping.cpp
│   │   │   │   │   ├── mqping.def
│   │   │   │   │   ├── mqping.dsp
│   │   │   │   │   ├── msmqping.cpp
│   │   │   │   │   ├── ping.cpp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resolve.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sim.cpp
│   │   │   │   │   ├── sim.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── ver.rc
│   │   │   │   ├── mqrpcc/
│   │   │   │   │   ├── authni.idl
│   │   │   │   │   ├── hauthenc.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqrpcc.cpp
│   │   │   │   │   ├── mqrpcc.def
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── ver.rc
│   │   │   │   ├── mqrpcs/
│   │   │   │   │   ├── authni.idl
│   │   │   │   │   ├── hauthens.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqrpcs.cpp
│   │   │   │   │   ├── mqrpcs.def
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sidtext.cpp
│   │   │   │   │   ├── sidtext.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── ver.rc
│   │   │   │   ├── mqsite/
│   │   │   │   │   ├── autorec.cpp
│   │   │   │   │   ├── dsliblog.cpp
│   │   │   │   │   ├── dsreg.cpp
│   │   │   │   │   ├── dsstuff.cpp
│   │   │   │   │   ├── getmqds.cpp
│   │   │   │   │   ├── getrelax.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqsite.cpp
│   │   │   │   │   ├── mqsite.def
│   │   │   │   │   ├── ping.cpp
│   │   │   │   │   ├── registry.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── ver.rc
│   │   │   │   ├── mqsock/
│   │   │   │   │   ├── connect.dsp
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── main.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqreport.h
│   │   │   │   │   ├── mqsock.cpp
│   │   │   │   │   ├── mqsock.def
│   │   │   │   │   ├── myreg.h
│   │   │   │   │   ├── ping.cpp
│   │   │   │   │   ├── ping.h
│   │   │   │   │   ├── qmov.h
│   │   │   │   │   ├── qmthrd.cpp
│   │   │   │   │   ├── qmthrd.h
│   │   │   │   │   ├── qmutil.cpp
│   │   │   │   │   ├── qmutil.h
│   │   │   │   │   ├── register.cpp
│   │   │   │   │   ├── session.cpp
│   │   │   │   │   ├── session.h
│   │   │   │   │   ├── sessmgr.cpp
│   │   │   │   │   ├── sessmgr.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── ver.rc
│   │   │   │   ├── mqstate/
│   │   │   │   │   ├── dc.cpp
│   │   │   │   │   ├── diskusage.cpp
│   │   │   │   │   ├── domstate.cpp
│   │   │   │   │   ├── dsconn.cpp
│   │   │   │   │   ├── dssec.cpp
│   │   │   │   │   ├── env.cpp
│   │   │   │   │   ├── events.cpp
│   │   │   │   │   ├── locsec.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── memory.cpp
│   │   │   │   │   ├── memusage.cpp
│   │   │   │   │   ├── mqstate.cpp
│   │   │   │   │   ├── mqstate.def
│   │   │   │   │   ├── mqstate.h
│   │   │   │   │   ├── perfcnt.cpp
│   │   │   │   │   ├── perfstuff.cpp
│   │   │   │   │   ├── qmstate.cpp
│   │   │   │   │   ├── regdata.h
│   │   │   │   │   ├── registry.cpp
│   │   │   │   │   ├── service.cpp
│   │   │   │   │   ├── setup.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── ver.rc
│   │   │   │   │   ├── versions.cpp
│   │   │   │   │   └── versions.h
│   │   │   │   ├── mqstore/
│   │   │   │   │   ├── binpatch.cpp
│   │   │   │   │   ├── job.cpp
│   │   │   │   │   ├── log.cpp
│   │   │   │   │   ├── log.h
│   │   │   │   │   ├── lqs.cpp
│   │   │   │   │   ├── lqs.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqstore.cpp
│   │   │   │   │   ├── mqstore.def
│   │   │   │   │   ├── mqstore.dsp
│   │   │   │   │   ├── mqstore.h
│   │   │   │   │   ├── msgfiles.cpp
│   │   │   │   │   ├── msgfiles.h
│   │   │   │   │   ├── registry.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── ver.rc
│   │   │   │   │   ├── xact.cpp
│   │   │   │   │   └── xact.h
│   │   │   │   ├── mqtry/
│   │   │   │   │   ├── async.cpp
│   │   │   │   │   ├── async.h
│   │   │   │   │   ├── common.cpp
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── dtcdefs.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── modes.h
│   │   │   │   │   ├── mqtry.cpp
│   │   │   │   │   ├── mqtry.def
│   │   │   │   │   ├── msmqdefs.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sqldefs.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── ver.rc
│   │   │   │   │   └── xtest.cpp
│   │   │   │   ├── template/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqstate.cpp
│   │   │   │   │   ├── mqstate.def
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── ver.rc
│   │   │   │   ├── tmq/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── tmq.cpp
│   │   │   │   │   └── ver.rc
│   │   │   │   ├── array.cpp
│   │   │   │   ├── array.h
│   │   │   │   ├── binpatch.cpp
│   │   │   │   ├── binpatch.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dsstuff.cpp
│   │   │   │   ├── dsstuff.h
│   │   │   │   ├── hauthen.h
│   │   │   │   ├── hauthen1.h
│   │   │   │   ├── ping.cpp
│   │   │   │   └── registry.h
│   │   │   ├── mqfix/
│   │   │   │   ├── makefile
│   │   │   │   ├── mqfix.cpp
│   │   │   │   ├── mqfix.dsp
│   │   │   │   ├── sources
│   │   │   │   └── ver.rc
│   │   │   ├── mqforeign/
│   │   │   │   ├── logform.frm
│   │   │   │   ├── mqforeign.bas
│   │   │   │   └── mqforeign.vbp
│   │   │   ├── mqforgn/
│   │   │   │   ├── forgnkey.cpp
│   │   │   │   ├── forgnsec.cpp
│   │   │   │   ├── mqforgn.cpp
│   │   │   │   ├── mqforgn.dsp
│   │   │   │   ├── mqfrgnky.def
│   │   │   │   ├── mqfrgnky.dsp
│   │   │   │   └── mqfrgnky.h
│   │   │   ├── msmqadmin/
│   │   │   │   ├── makefile
│   │   │   │   ├── msmqadmin.cpp
│   │   │   │   ├── msmqadmin.dsp
│   │   │   │   └── sources
│   │   │   ├── nmparser/
│   │   │   │   ├── test/
│   │   │   │   │   ├── bug-100cpu_parsing_session_header(coalesced).cap
│   │   │   │   │   └── bug-100cpu_parsing_session_header(raw).cap
│   │   │   │   ├── attachfalcon.cpp
│   │   │   │   ├── attachfalcon.h
│   │   │   │   ├── codereviewitems.txt
│   │   │   │   ├── dn.pl
│   │   │   │   ├── falcondb.h
│   │   │   │   ├── makefile
│   │   │   │   ├── nmmqis.h
│   │   │   │   ├── nmmsmq.cpp
│   │   │   │   ├── nmmsmq.def
│   │   │   │   ├── nmmsmq.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── tracker.cpp
│   │   │   │   ├── tracker.h
│   │   │   │   ├── up.pl
│   │   │   │   ├── utilities.cpp
│   │   │   │   └── utilities.h
│   │   │   ├── proptree/
│   │   │   │   ├── makefile
│   │   │   │   ├── proptree.cpp
│   │   │   │   └── sources
│   │   │   ├── secserv/
│   │   │   │   ├── cliserv/
│   │   │   │   │   ├── client.cpp
│   │   │   │   │   ├── cliserv.cpp
│   │   │   │   │   ├── cliserv.dsp
│   │   │   │   │   ├── cliserv.h
│   │   │   │   │   └── mk.cmd
│   │   │   │   ├── secclic/
│   │   │   │   │   ├── mk.cmd
│   │   │   │   │   ├── secclic.cpp
│   │   │   │   │   └── secclic.dsp
│   │   │   │   ├── secservc/
│   │   │   │   │   ├── mk.cmd
│   │   │   │   │   ├── secservc.cpp
│   │   │   │   │   └── secservc.dsp
│   │   │   │   ├── secservs/
│   │   │   │   │   ├── mk.cmd
│   │   │   │   │   ├── secadsi.cpp
│   │   │   │   │   ├── secadsi.h
│   │   │   │   │   ├── secldap.cpp
│   │   │   │   │   ├── secrpcs.cpp
│   │   │   │   │   ├── secservs.cpp
│   │   │   │   │   ├── secservs.dsp
│   │   │   │   │   ├── secservs.h
│   │   │   │   │   ├── service.cpp
│   │   │   │   │   └── showcred.cpp
│   │   │   │   ├── instcli.bat
│   │   │   │   ├── instsrv.bat
│   │   │   │   ├── makeidl.mak
│   │   │   │   ├── mk.cmd
│   │   │   │   ├── readme.txt
│   │   │   │   ├── rpccli.cpp
│   │   │   │   ├── seccli.h
│   │   │   │   ├── secrpc.h
│   │   │   │   ├── secserv.dsw
│   │   │   │   ├── secserv.h
│   │   │   │   ├── secsif.idl
│   │   │   │   ├── tcreate.bat
│   │   │   │   ├── tgcread.bat
│   │   │   │   ├── tkerbc.bat
│   │   │   │   ├── tquery.bat
│   │   │   │   └── updsec.bat
│   │   │   ├── systools/
│   │   │   │   ├── copyregistry/
│   │   │   │   │   ├── copyregistry.cpp
│   │   │   │   │   ├── copyregistry.dsp
│   │   │   │   │   ├── copyregistry.dsw
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── crypto/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── mngcontainer/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── mngcontainer.ico
│   │   │   │   │   │   └── mngcontainer.rc2
│   │   │   │   │   ├── mngcontainer.clw
│   │   │   │   │   ├── mngcontainer.cpp
│   │   │   │   │   ├── mngcontainer.dsp
│   │   │   │   │   ├── mngcontainer.dsw
│   │   │   │   │   ├── mngcontainer.h
│   │   │   │   │   ├── mngcontainer.rc
│   │   │   │   │   ├── mngcontainerdlg.cpp
│   │   │   │   │   ├── mngcontainerdlg.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── socktest/
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── socktest.cpp
│   │   │   │   │   ├── socktest.dsp
│   │   │   │   │   ├── socktest.dsw
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   └── sspi/
│   │   │   │       ├── cli.cpp
│   │   │   │       ├── makefile
│   │   │   │       ├── secdef.h
│   │   │   │       ├── sources
│   │   │   │       ├── srv.cpp
│   │   │   │       └── sspi.cpp
│   │   │   ├── xacttest/
│   │   │   │   ├── xtest/
│   │   │   │   │   ├── async.cpp
│   │   │   │   │   ├── async.h
│   │   │   │   │   ├── xtest.cpp
│   │   │   │   │   ├── xtest.dsp
│   │   │   │   │   └── xtest.dsw
│   │   │   │   └── common.cpp
│   │   │   └── dirs
│   │   ├── cluster/
│   │   │   ├── apps/
│   │   │   │   ├── start/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── start.cpp
│   │   │   │   │   ├── start.rc
│   │   │   │   │   └── ver.rc
│   │   │   │   └── dirs
│   │   │   ├── mqclus/
│   │   │   │   ├── makefile
│   │   │   │   ├── mqclus.cpp
│   │   │   │   ├── mqclus.def
│   │   │   │   ├── mqclus.rc
│   │   │   │   ├── mqclusp.cpp
│   │   │   │   ├── mqclusp.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdh.cpp
│   │   │   │   ├── stdh.h
│   │   │   │   └── ver.rc
│   │   │   └── dirs
│   │   ├── common/
│   │   │   ├── adnotify.acf
│   │   │   ├── adnotify.idl
│   │   │   ├── bkupres.h
│   │   │   ├── certres.h
│   │   │   ├── clusres.h
│   │   │   ├── dscomm.idl
│   │   │   ├── ise2qm.acf
│   │   │   ├── ise2qm.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── midluser.cpp
│   │   │   ├── mqoares.h
│   │   │   ├── mqsymbls.mc
│   │   │   ├── mqtypes.idl
│   │   │   ├── ocmres.h
│   │   │   ├── qm2qm.acf
│   │   │   ├── qm2qm.idl
│   │   │   ├── qmmgmt.acf
│   │   │   ├── qmmgmt.idl
│   │   │   ├── qmrepl.acf
│   │   │   ├── qmrepl.idl
│   │   │   ├── qmres.h
│   │   │   ├── qmrt.idl
│   │   │   ├── snapres.h
│   │   │   ├── sources
│   │   │   ├── tclusres.h
│   │   │   └── upgrdres.h
│   │   ├── ds/
│   │   │   ├── ad/
│   │   │   │   ├── test/
│   │   │   │   │   ├── adtest.dsp
│   │   │   │   │   ├── adtest.dsw
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── test.cpp
│   │   │   │   ├── ad.dsp
│   │   │   │   ├── adalloc.cpp
│   │   │   │   ├── adalloc.h
│   │   │   │   ├── adapi.cpp
│   │   │   │   ├── adglbobj.cpp
│   │   │   │   ├── adglbobj.h
│   │   │   │   ├── adprov.cpp
│   │   │   │   ├── adprov.h
│   │   │   │   ├── baseprov.h
│   │   │   │   ├── cliprov.cpp
│   │   │   │   ├── cliprov.h
│   │   │   │   ├── cliutil.cpp
│   │   │   │   ├── detect.cpp
│   │   │   │   ├── detect.h
│   │   │   │   ├── ds_stdh.h
│   │   │   │   ├── makefile
│   │   │   │   ├── queryh.cpp
│   │   │   │   ├── queryh.h
│   │   │   │   ├── sources
│   │   │   │   ├── srvprov.h
│   │   │   │   ├── traninfo.cpp
│   │   │   │   ├── traninfo.h
│   │   │   │   ├── wrkgprov.cpp
│   │   │   │   ├── wrkgprov.h
│   │   │   │   ├── xlat.cpp
│   │   │   │   └── xlat.h
│   │   │   ├── dsutils/
│   │   │   │   ├── loadqm.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pvalloc.cpp
│   │   │   │   ├── sources
│   │   │   │   └── stdh.h
│   │   │   ├── getmqds/
│   │   │   │   ├── dsliblog.cpp
│   │   │   │   ├── dsreg.cpp
│   │   │   │   ├── getmqds.cpp
│   │   │   │   ├── getrelax.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stdh.cpp
│   │   │   │   └── stdh.h
│   │   │   ├── h/
│   │   │   │   ├── ds_stdh.h
│   │   │   │   ├── dscore.h
│   │   │   │   ├── dsinc.h
│   │   │   │   ├── dsreqinf.h
│   │   │   │   ├── dsstg.h
│   │   │   │   ├── dsutils.h
│   │   │   │   ├── guids.h
│   │   │   │   ├── mqad.h
│   │   │   │   ├── mqads.h
│   │   │   │   ├── mqattrib.h
│   │   │   │   ├── mqds.h
│   │   │   │   ├── mqdsname.h
│   │   │   │   ├── mqiscol.h
│   │   │   │   ├── mqschema.h
│   │   │   │   ├── notify.h
│   │   │   │   ├── servlist.h
│   │   │   │   └── spec.h
│   │   │   ├── mqad/
│   │   │   │   ├── test/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── test.cpp
│   │   │   │   ├── adnotify_c_.c
│   │   │   │   ├── ads.cpp
│   │   │   │   ├── ads.h
│   │   │   │   ├── adsihq.h
│   │   │   │   ├── adtempl.h
│   │   │   │   ├── baseobj.cpp
│   │   │   │   ├── baseobj.h
│   │   │   │   ├── compobj.cpp
│   │   │   │   ├── confobj.cpp
│   │   │   │   ├── delqn.h
│   │   │   │   ├── ds_stdh.h
│   │   │   │   ├── dsadssec.cpp
│   │   │   │   ├── entrobj.cpp
│   │   │   │   ├── linkobj.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── midluser.cpp
│   │   │   │   ├── mqad.def
│   │   │   │   ├── mqad.dsp
│   │   │   │   ├── mqadapi.cpp
│   │   │   │   ├── mqadglbo.cpp
│   │   │   │   ├── mqadglbo.h
│   │   │   │   ├── mqadp.cpp
│   │   │   │   ├── mqadp.h
│   │   │   │   ├── mqcuser.cpp
│   │   │   │   ├── mqusrobj.cpp
│   │   │   │   ├── queryh.cpp
│   │   │   │   ├── queryh.h
│   │   │   │   ├── queueobj.cpp
│   │   │   │   ├── siteinfo.h
│   │   │   │   ├── siteobj.cpp
│   │   │   │   ├── sndnotif.cpp
│   │   │   │   ├── sndnotif.h
│   │   │   │   ├── sources
│   │   │   │   ├── srvrobj.cpp
│   │   │   │   ├── sttngobj.cpp
│   │   │   │   ├── tmqad.def
│   │   │   │   ├── traninfo.cpp
│   │   │   │   ├── traninfo.h
│   │   │   │   ├── tranrout.cpp
│   │   │   │   ├── tranrout.h
│   │   │   │   ├── updtallw.cpp
│   │   │   │   ├── updtallw.h
│   │   │   │   ├── usercert.h
│   │   │   │   ├── userobj.cpp
│   │   │   │   ├── utils.cpp
│   │   │   │   ├── utils.h
│   │   │   │   ├── ver.rc
│   │   │   │   ├── xlatobj.cpp
│   │   │   │   ├── xlatqm.cpp
│   │   │   │   └── xlatqm.h
│   │   │   ├── mqads/
│   │   │   │   ├── ds_stdh.h
│   │   │   │   ├── dsglbobj.cpp
│   │   │   │   ├── dsglbobj.h
│   │   │   │   ├── makefile
│   │   │   │   ├── midluser.cpp
│   │   │   │   ├── mqads.def
│   │   │   │   ├── mqads.dsp
│   │   │   │   ├── mqads.dsw
│   │   │   │   ├── mqads.rc
│   │   │   │   ├── mqadsmain.cpp
│   │   │   │   ├── mqadssec.cpp
│   │   │   │   ├── mqadssec.h
│   │   │   │   ├── mqdsapi.cpp
│   │   │   │   ├── mqiswreq.h
│   │   │   │   ├── msgprop.cpp
│   │   │   │   ├── msgprop.h
│   │   │   │   ├── qmrepl_c_.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── rpccli.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── tmqads.def
│   │   │   │   ├── usercert.h
│   │   │   │   ├── ver.rc
│   │   │   │   ├── wrrmsg.cpp
│   │   │   │   ├── wrrmsg.h
│   │   │   │   ├── wrtreq.cpp
│   │   │   │   └── wrtreq.h
│   │   │   ├── mqdscli/
│   │   │   │   ├── chndssrv.cpp
│   │   │   │   ├── chndssrv.h
│   │   │   │   ├── dsapi.cpp
│   │   │   │   ├── dsclisec.cpp
│   │   │   │   ├── dsclisec.h
│   │   │   │   ├── dscmain.cpp
│   │   │   │   ├── dscomm_c_.c
│   │   │   │   ├── dsreg.cpp
│   │   │   │   ├── dsreg.h
│   │   │   │   ├── freebind.h
│   │   │   │   ├── makefile
│   │   │   │   ├── midluser.cpp
│   │   │   │   ├── mqdscli.def
│   │   │   │   ├── mqdscli.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── rpcancel.h
│   │   │   │   ├── rpcdscli.h
│   │   │   │   ├── servlist.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdh.h
│   │   │   │   ├── tmqdscli.def
│   │   │   │   └── ver.rc
│   │   │   ├── mqdscore/
│   │   │   │   ├── _dsads.h
│   │   │   │   ├── adstempl.h
│   │   │   │   ├── coreglb.cpp
│   │   │   │   ├── coreglb.h
│   │   │   │   ├── dijkstra.cpp
│   │   │   │   ├── dijkstra.h
│   │   │   │   ├── ds_stdh.h
│   │   │   │   ├── dsads.cpp
│   │   │   │   ├── dsads.h
│   │   │   │   ├── dsadssec.cpp
│   │   │   │   ├── dscore.cpp
│   │   │   │   ├── dsmigrat.cpp
│   │   │   │   ├── dsmixmd.h
│   │   │   │   ├── dsntlm.cpp
│   │   │   │   ├── fornsite.cpp
│   │   │   │   ├── fornsite.h
│   │   │   │   ├── hquery.cpp
│   │   │   │   ├── hquery.h
│   │   │   │   ├── ipsite.cpp
│   │   │   │   ├── ipsite.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mqadsp.cpp
│   │   │   │   ├── mqadsp.h
│   │   │   │   ├── mqcmachn.cpp
│   │   │   │   ├── mqcsite.cpp
│   │   │   │   ├── mqcuser.cpp
│   │   │   │   ├── mqdscore.dsp
│   │   │   │   ├── mqdscore.dsw
│   │   │   │   ├── notify.cpp
│   │   │   │   ├── reqparse.cpp
│   │   │   │   ├── routtbl.cpp
│   │   │   │   ├── routtbl.h
│   │   │   │   ├── sitedb.cpp
│   │   │   │   ├── siteinfo.cpp
│   │   │   │   ├── siteinfo.h
│   │   │   │   ├── siterout.cpp
│   │   │   │   ├── siterout.h
│   │   │   │   ├── sources
│   │   │   │   ├── traninfo.cpp
│   │   │   │   ├── tranrout.cpp
│   │   │   │   ├── tranrout.h
│   │   │   │   ├── usercert.h
│   │   │   │   ├── utils.cpp
│   │   │   │   ├── utils.h
│   │   │   │   ├── xlatobj.cpp
│   │   │   │   ├── xlatqm.cpp
│   │   │   │   └── xlatqm.h
│   │   │   ├── mqdssrv/
│   │   │   │   ├── dsapi.cpp
│   │   │   │   ├── dscomm_s_.c
│   │   │   │   ├── dsifsrv.cpp
│   │   │   │   ├── dsutil.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── midlproc.cpp
│   │   │   │   ├── midluser.cpp
│   │   │   │   ├── mqdssrv.def
│   │   │   │   ├── mqdssrv.dsp
│   │   │   │   ├── mqdssrv.dsw
│   │   │   │   ├── mqdssrv.rc
│   │   │   │   ├── notifydl.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rpcsrv.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdh.h
│   │   │   │   ├── tmqdssrv.def
│   │   │   │   └── ver.rc
│   │   │   └── dirs
│   │   ├── embedded/
│   │   │   ├── help/
│   │   │   │   ├── _message_queuing_c_api_core_component_description.htm
│   │   │   │   ├── _msmq_ad_component_description.htm
│   │   │   │   ├── _msmq_admin_component_description.htm
│   │   │   │   ├── _msmq_backup_component_description.htm
│   │   │   │   ├── _msmq_cluster_resource_component_description.htm
│   │   │   │   ├── _msmq_com_api_component_description.htm
│   │   │   │   ├── _msmq_core_component_description.htm
│   │   │   │   ├── _msmq_http_support_component_description.htm
│   │   │   │   ├── _msmq_mqis_environment_component_description.htm
│   │   │   │   ├── _msmq_performance_diagnostics_component_description.htm
│   │   │   │   ├── _msmq_triggers_cluster_resource_component_description.htm
│   │   │   │   └── _msmq_triggers_component_description.htm
│   │   │   ├── sld/
│   │   │   │   ├── makefile
│   │   │   │   ├── msmq_ad_(win2000)_{b4241c11-a5eb-4af9-90fd-3604228dd1ba}.sld
│   │   │   │   ├── msmq_admin_{5fcb4849-f70e-4df1-9577-f4063710a7b2}.sld
│   │   │   │   ├── msmq_cluster_resource_{a07f46a8-2792-4b69-ba5b-34374d1feb91}.sld
│   │   │   │   ├── msmq_com_api_{de20ea00-1b94-49b8-8aed-35da31d6cc46}.sld
│   │   │   │   ├── msmq_core_srv{df743ba1-9778-4495-8bd5-0dea881c72d9}.sld
│   │   │   │   ├── msmq_core_wks{f55f24f0-3401-4a73-a65a-b7b0da75ccc1}.sld
│   │   │   │   ├── msmq_dcom.sld
│   │   │   │   ├── msmq_help.sld
│   │   │   │   ├── msmq_http_support_{ea7aaa5c-4ac5-4483-9364-f25da699d2e4}.sld
│   │   │   │   ├── msmq_performance_diagnostics_{05f24939-f801-4da8-91e2-48bdd775db05}.sld
│   │   │   │   ├── msmq_triggers_cluster_resource_{527fa947-e713-4c89-ac4f-fe72ee1633f8}.sld
│   │   │   │   ├── msmq_triggersservice_{08b40569-740f-4e88-808b-091a5758a9e3}.sld
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── help/
│   │   │   ├── makefile
│   │   │   ├── mqsnap.hlp
│   │   │   ├── msmqcons.chm
│   │   │   ├── msmqconw.chm
│   │   │   ├── msmqs.chm
│   │   │   ├── msmqw.chm
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── mfc/
│   │   │   │   ├── afx.h
│   │   │   │   ├── afx.inl
│   │   │   │   ├── afxplex_.h
│   │   │   │   ├── afxtempl.h
│   │   │   │   └── afxver_.h
│   │   │   ├── _guid.h
│   │   │   ├── _mqbegin.h
│   │   │   ├── _mqdef.h
│   │   │   ├── _mqend.h
│   │   │   ├── _mqini.h
│   │   │   ├── _mqlog.h
│   │   │   ├── _mqreg.h
│   │   │   ├── _mqres.h
│   │   │   ├── _mqrpc.h
│   │   │   ├── _mqsecer.h
│   │   │   ├── _propvar.h
│   │   │   ├── _registr.h
│   │   │   ├── _rstrct.h
│   │   │   ├── _secutil.h
│   │   │   ├── _stdafx.h
│   │   │   ├── _stdh.h
│   │   │   ├── _ta.h
│   │   │   ├── ac.h
│   │   │   ├── acapi.h
│   │   │   ├── acdef.h
│   │   │   ├── acioctl.h
│   │   │   ├── ad.h
│   │   │   ├── admcomnd.h
│   │   │   ├── adsiutil.h
│   │   │   ├── autoauthz.h
│   │   │   ├── autorel.h
│   │   │   ├── autorel2.h
│   │   │   ├── autorel3.h
│   │   │   ├── autoreln.h
│   │   │   ├── bupdate.h
│   │   │   ├── cancel.h
│   │   │   ├── comadmin.tlh
│   │   │   ├── comadmin.tli
│   │   │   ├── crtwin.h
│   │   │   ├── dcomreg5.h
│   │   │   ├── ds.h
│   │   │   ├── dsproto.h
│   │   │   ├── factory.h
│   │   │   ├── formatnm.h
│   │   │   ├── getmqds.h
│   │   │   ├── mgmtrpc.h
│   │   │   ├── mixmode.h
│   │   │   ├── mqaddef.h
│   │   │   ├── mqcacert.h
│   │   │   ├── mqcert.h
│   │   │   ├── mqcertui.h
│   │   │   ├── mqcrypt.h
│   │   │   ├── mqdbmgr.h
│   │   │   ├── mqdsdef.h
│   │   │   ├── mqencryp.h
│   │   │   ├── mqexcept.h
│   │   │   ├── mqf2format.h
│   │   │   ├── mqformat.h
│   │   │   ├── mqfutils.h
│   │   │   ├── mqkeyhlp.h
│   │   │   ├── mqlog.h
│   │   │   ├── mqnames.h
│   │   │   ├── mqperf.h
│   │   │   ├── mqprfsym.h
│   │   │   ├── mqprops.h
│   │   │   ├── mqreport.h
│   │   │   ├── mqsec.h
│   │   │   ├── mqsocket.h
│   │   │   ├── mqspx.h
│   │   │   ├── mqtempl.h
│   │   │   ├── mqtg.h
│   │   │   ├── mqtime.h
│   │   │   ├── mqupgrd.h
│   │   │   ├── mqutil.h
│   │   │   ├── mqversion.h
│   │   │   ├── mqwin64.cpp
│   │   │   ├── mqwin64.h
│   │   │   ├── mqwin64a.h
│   │   │   ├── msmq.inc
│   │   │   ├── msmqwpp.ini
│   │   │   ├── msmqwpp.tpl
│   │   │   ├── perfctr.h
│   │   │   ├── perfdata.h
│   │   │   ├── ph.h
│   │   │   ├── phbase.h
│   │   │   ├── phcompoundmsg.h
│   │   │   ├── phdebug.h
│   │   │   ├── pheod.h
│   │   │   ├── pheodack.h
│   │   │   ├── phinfo.h
│   │   │   ├── phintr.h
│   │   │   ├── phmqf.h
│   │   │   ├── phmqfsign.h
│   │   │   ├── phprop.h
│   │   │   ├── phsecure.h
│   │   │   ├── phsoap.h
│   │   │   ├── phsrmpenv.h
│   │   │   ├── phuser.h
│   │   │   ├── phxact.h
│   │   │   ├── pnotify.h
│   │   │   ├── portapi.h
│   │   │   ├── privque.h
│   │   │   ├── qformat.h
│   │   │   ├── qm.h
│   │   │   ├── qmpkt.h
│   │   │   ├── rpccli.h
│   │   │   ├── rt.h
│   │   │   ├── rtcert.h
│   │   │   ├── rtdep.h
│   │   │   ├── seccom.h
│   │   │   ├── seqnum.h
│   │   │   ├── testlog.h
│   │   │   ├── uniansi.h
│   │   │   ├── version.h
│   │   │   ├── version.rc
│   │   │   ├── verstamp.h
│   │   │   └── xactdefs.h
│   │   ├── lib/
│   │   │   ├── cm/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── cm.cpp
│   │   │   │   │   ├── cm.dsp
│   │   │   │   │   ├── cmdebug.cpp
│   │   │   │   │   ├── cminit.cpp
│   │   │   │   │   ├── cmp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── cmtest.cpp
│   │   │   │   │   ├── cmtest.dsp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cm.dsw
│   │   │   │   └── dirs
│   │   │   ├── cry/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── cry.cpp
│   │   │   │   │   ├── cry.dsp
│   │   │   │   │   ├── cry.dsw
│   │   │   │   │   ├── crydebug.cpp
│   │   │   │   │   ├── cryinit.cpp
│   │   │   │   │   ├── cryp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── crytest.cpp
│   │   │   │   │   ├── crytest.dsp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cry.dsw
│   │   │   │   └── dirs
│   │   │   ├── dld/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── dlddebug.cpp
│   │   │   │   │   ├── dldinit.cpp
│   │   │   │   │   ├── dldp.h
│   │   │   │   │   ├── dload.cpp
│   │   │   │   │   ├── lookup.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqdload.cpp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── rtdep.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── dldtest/
│   │   │   │   │   │   ├── dldtest.cpp
│   │   │   │   │   │   ├── dldtest.h
│   │   │   │   │   │   ├── dllmap.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── testdll/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   ├── testdll.cpp
│   │   │   │   │   │   ├── testdll.def
│   │   │   │   │   │   └── testdll.h
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   ├── empty_project/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── ep.dsp
│   │   │   │   │   ├── ep.h
│   │   │   │   │   ├── epdebug.cpp
│   │   │   │   │   ├── epinit.cpp
│   │   │   │   │   ├── epp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mklib.bat
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── at.bat
│   │   │   │   │   ├── eptest.cpp
│   │   │   │   │   ├── eptest.dsp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mktest.bat
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── ep.dsw
│   │   │   │   ├── epenv.bat
│   │   │   │   └── mkproj.bat
│   │   │   ├── ev/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── ev.cpp
│   │   │   │   │   ├── ev.dsp
│   │   │   │   │   ├── evdebug.cpp
│   │   │   │   │   ├── evgf.cpp
│   │   │   │   │   ├── evinit.cpp
│   │   │   │   │   ├── evp.h
│   │   │   │   │   ├── evsetup.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat.bak
│   │   │   │   │   ├── evtest.cpp
│   │   │   │   │   ├── evtest.dsp
│   │   │   │   │   ├── evtest.mc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── ev.dsw
│   │   │   ├── ex/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── ex.dsp
│   │   │   │   │   ├── exdebug.cpp
│   │   │   │   │   ├── exinit.cpp
│   │   │   │   │   ├── exio.cpp
│   │   │   │   │   ├── exov.cpp
│   │   │   │   │   ├── exp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── rwlock.cpp
│   │   │   │   │   ├── rwlockexe.cpp
│   │   │   │   │   ├── scheduler.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── asyncexecutionrequest.cpp
│   │   │   │   │   ├── asyncexecutionrequest.h
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── casynccaller.cpp
│   │   │   │   │   ├── casynccaller.h
│   │   │   │   │   ├── extest.cpp
│   │   │   │   │   ├── extest.dsp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── ex.dsw
│   │   │   ├── fn/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── fn.dsp
│   │   │   │   │   ├── fndebug.cpp
│   │   │   │   │   ├── fnformat.cpp
│   │   │   │   │   ├── fngeneral.cpp
│   │   │   │   │   ├── fngeneral.h
│   │   │   │   │   ├── fninit.cpp
│   │   │   │   │   ├── fnp.h
│   │   │   │   │   ├── fnparse.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqfexpander.cpp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── fniads.cpp
│   │   │   │   │   ├── fniads.h
│   │   │   │   │   ├── fntest.cpp
│   │   │   │   │   ├── fntest.dsp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mc.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── fn.dsw
│   │   │   ├── inc/
│   │   │   │   ├── autohandle.h
│   │   │   │   ├── automqfr.h
│   │   │   │   ├── autoptr.h
│   │   │   │   ├── autosec.h
│   │   │   │   ├── buffer.h
│   │   │   │   ├── bufutl.h
│   │   │   │   ├── cm.h
│   │   │   │   ├── cry.h
│   │   │   │   ├── cs.h
│   │   │   │   ├── dld.h
│   │   │   │   ├── dloaddef.h
│   │   │   │   ├── doublekeymap.h
│   │   │   │   ├── ev.h
│   │   │   │   ├── ex.h
│   │   │   │   ├── fn.h
│   │   │   │   ├── fntoken.h
│   │   │   │   ├── libpch.h
│   │   │   │   ├── lim.h
│   │   │   │   ├── list.h
│   │   │   │   ├── mc.h
│   │   │   │   ├── mm.h
│   │   │   │   ├── mmt.h
│   │   │   │   ├── mp.h
│   │   │   │   ├── mpnames.h
│   │   │   │   ├── mqcast.h
│   │   │   │   ├── mqenv.h
│   │   │   │   ├── mqexception.h
│   │   │   │   ├── mqmacro.h
│   │   │   │   ├── mqstl.h
│   │   │   │   ├── msi.h
│   │   │   │   ├── msm.h
│   │   │   │   ├── mt.h
│   │   │   │   ├── mtm.h
│   │   │   │   ├── no.h
│   │   │   │   ├── qal.h
│   │   │   │   ├── rd.h
│   │   │   │   ├── ref.h
│   │   │   │   ├── rwlock.h
│   │   │   │   ├── rwlockexe.h
│   │   │   │   ├── singelton.h
│   │   │   │   ├── spi.h
│   │   │   │   ├── st.h
│   │   │   │   ├── static_stl_str.h
│   │   │   │   ├── stlcmp.h
│   │   │   │   ├── strutl.h
│   │   │   │   ├── svc.h
│   │   │   │   ├── timetypes.h
│   │   │   │   ├── timeutl.h
│   │   │   │   ├── tm.h
│   │   │   │   ├── tr.h
│   │   │   │   ├── utf8.h
│   │   │   │   ├── xbuf.h
│   │   │   │   ├── xds.h
│   │   │   │   ├── xml.h
│   │   │   │   ├── xmlencode.h
│   │   │   │   ├── xstr.h
│   │   │   │   └── xtree
│   │   │   ├── mm/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mem.cpp
│   │   │   │   │   ├── mm.dsp
│   │   │   │   │   ├── mmdebug.cpp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── str.cpp
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mmtest.cpp
│   │   │   │   │   ├── mmtest.dsp
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── mm.dsw
│   │   │   ├── mmt/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mmt.cpp
│   │   │   │   │   ├── mmt.dsp
│   │   │   │   │   ├── mmtconnect.cpp
│   │   │   │   │   ├── mmtdebug.cpp
│   │   │   │   │   ├── mmtget.cpp
│   │   │   │   │   ├── mmtinit.cpp
│   │   │   │   │   ├── mmtobj.cpp
│   │   │   │   │   ├── mmtobj.h
│   │   │   │   │   ├── mmtp.h
│   │   │   │   │   ├── mmtsend.cpp
│   │   │   │   │   ├── mmtserialize.cpp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── group.cpp
│   │   │   │   │   ├── group.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mmttest.cpp
│   │   │   │   │   ├── mmttest.dsp
│   │   │   │   │   ├── mmttestp.h
│   │   │   │   │   ├── no.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── st.cpp
│   │   │   │   ├── dirs
│   │   │   │   └── mmt.dsw
│   │   │   ├── mp/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── attachments.cpp
│   │   │   │   │   ├── attachments.h
│   │   │   │   │   ├── deserialize.cpp
│   │   │   │   │   ├── envbody.cpp
│   │   │   │   │   ├── envbody.h
│   │   │   │   │   ├── envcommon.cpp
│   │   │   │   │   ├── envcommon.h
│   │   │   │   │   ├── envcomreceipt.cpp
│   │   │   │   │   ├── envcomreceipt.h
│   │   │   │   │   ├── envcomreceiptreq.cpp
│   │   │   │   │   ├── envcomreceiptreq.h
│   │   │   │   │   ├── envdelreceipt.cpp
│   │   │   │   │   ├── envdelreceipt.h
│   │   │   │   │   ├── envdelreceiptreq.cpp
│   │   │   │   │   ├── envdelreceiptreq.h
│   │   │   │   │   ├── envelop.cpp
│   │   │   │   │   ├── envelop.h
│   │   │   │   │   ├── envendpoints.cpp
│   │   │   │   │   ├── envendpoints.h
│   │   │   │   │   ├── envheader.cpp
│   │   │   │   │   ├── envheader.h
│   │   │   │   │   ├── envmsmq.cpp
│   │   │   │   │   ├── envmsmq.h
│   │   │   │   │   ├── envparser.cpp
│   │   │   │   │   ├── envparser.h
│   │   │   │   │   ├── envprops.cpp
│   │   │   │   │   ├── envprops.h
│   │   │   │   │   ├── envsec.cpp
│   │   │   │   │   ├── envsec.h
│   │   │   │   │   ├── envservice.cpp
│   │   │   │   │   ├── envservice.h
│   │   │   │   │   ├── envstream.cpp
│   │   │   │   │   ├── envstream.h
│   │   │   │   │   ├── envstreamreceipt.cpp
│   │   │   │   │   ├── envstreamreceipt.h
│   │   │   │   │   ├── envusrheader.cpp
│   │   │   │   │   ├── envusrheader.h
│   │   │   │   │   ├── httpmime.cpp
│   │   │   │   │   ├── httpmime.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mp.dsp
│   │   │   │   │   ├── mpdebug.cpp
│   │   │   │   │   ├── mpinit.cpp
│   │   │   │   │   ├── mpp.h
│   │   │   │   │   ├── proptopkt.cpp
│   │   │   │   │   ├── proptopkt.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── serialize.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── srmpreqbuffer.cpp
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mptest.cpp
│   │   │   │   │   ├── mptest.dsp
│   │   │   │   │   ├── packet.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── mp.dsw
│   │   │   ├── msm/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msm.dsp
│   │   │   │   │   ├── msmbind.cpp
│   │   │   │   │   ├── msmdebug.cpp
│   │   │   │   │   ├── msminit.cpp
│   │   │   │   │   ├── msmlisten.cpp
│   │   │   │   │   ├── msmlisten.h
│   │   │   │   │   ├── msmmap.cpp
│   │   │   │   │   ├── msmmap.h
│   │   │   │   │   ├── msmp.h
│   │   │   │   │   ├── msmreceive.cpp
│   │   │   │   │   ├── msmreceive.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msmtest.cpp
│   │   │   │   │   ├── msmtest.dsp
│   │   │   │   │   ├── msmtestp.h
│   │   │   │   │   ├── no.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── msm.dsw
│   │   │   ├── mt/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mt.cpp
│   │   │   │   │   ├── mt.dsp
│   │   │   │   │   ├── mtconnect.cpp
│   │   │   │   │   ├── mtdebug.cpp
│   │   │   │   │   ├── mtget.cpp
│   │   │   │   │   ├── mtinit.cpp
│   │   │   │   │   ├── mtmessagetrace.cpp
│   │   │   │   │   ├── mtmessagetrace.h
│   │   │   │   │   ├── mtobj.cpp
│   │   │   │   │   ├── mtobj.h
│   │   │   │   │   ├── mtp.h
│   │   │   │   │   ├── mtresponse.cpp
│   │   │   │   │   ├── mtsend.cpp
│   │   │   │   │   ├── mtsendmng.cpp
│   │   │   │   │   ├── mtsendmng.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── group.cpp
│   │   │   │   │   ├── group.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mttest.cpp
│   │   │   │   │   ├── mttest.dsp
│   │   │   │   │   ├── mttestp.h
│   │   │   │   │   ├── no.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── st.cpp
│   │   │   │   ├── dirs
│   │   │   │   └── mt.dsw
│   │   │   ├── mtm/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mtm.cpp
│   │   │   │   │   ├── mtm.dsp
│   │   │   │   │   ├── mtmconfig.cpp
│   │   │   │   │   ├── mtmdebug.cpp
│   │   │   │   │   ├── mtminit.cpp
│   │   │   │   │   ├── mtmmap.cpp
│   │   │   │   │   ├── mtmp.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mtmtest.cpp
│   │   │   │   │   ├── mtmtest.dsp
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── mtm.dsw
│   │   │   ├── no/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── no.dsp
│   │   │   │   │   ├── noaddr.cpp
│   │   │   │   │   ├── noconnect.cpp
│   │   │   │   │   ├── nodebug.cpp
│   │   │   │   │   ├── noinit.cpp
│   │   │   │   │   ├── nop.h
│   │   │   │   │   ├── norecv.cpp
│   │   │   │   │   ├── nosend.cpp
│   │   │   │   │   ├── nowin.cpp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── connect.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── notest.cpp
│   │   │   │   │   ├── notest.dsp
│   │   │   │   │   ├── notest.h
│   │   │   │   │   ├── response.cpp
│   │   │   │   │   ├── send.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── no.dsw
│   │   │   ├── qal/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── imappingchangehandler.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mappingchangehandler.cpp
│   │   │   │   │   ├── mappingchangehandler.h
│   │   │   │   │   ├── mappingdirchangesensor.cpp
│   │   │   │   │   ├── mappingdirchangesensor.h
│   │   │   │   │   ├── qal.cpp
│   │   │   │   │   ├── qal.dsp
│   │   │   │   │   ├── qal.lnt
│   │   │   │   │   ├── qaldebug.cpp
│   │   │   │   │   ├── qalglob.cpp
│   │   │   │   │   ├── qalp.h
│   │   │   │   │   ├── qalpcfg.h
│   │   │   │   │   ├── qalpxml.cpp
│   │   │   │   │   ├── qalpxml.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── qalcfg.cpp
│   │   │   │   │   ├── qaltest.cpp
│   │   │   │   │   ├── qaltest.dsp
│   │   │   │   │   ├── qmap.xml
│   │   │   │   │   ├── qmap2.xml
│   │   │   │   │   ├── qmapansi.xml
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── qal.dsw
│   │   │   ├── rd/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rd.cpp
│   │   │   │   │   ├── rd.dsp
│   │   │   │   │   ├── rdad.cpp
│   │   │   │   │   ├── rdad.h
│   │   │   │   │   ├── rdclient.cpp
│   │   │   │   │   ├── rddebug.cpp
│   │   │   │   │   ├── rddesc.cpp
│   │   │   │   │   ├── rddesc.h
│   │   │   │   │   ├── rdds.cpp
│   │   │   │   │   ├── rdds.h
│   │   │   │   │   ├── rdinit.cpp
│   │   │   │   │   ├── rdnextsite.cpp
│   │   │   │   │   ├── rdp.h
│   │   │   │   │   ├── rdserver.cpp
│   │   │   │   │   ├── rdutil.cpp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── cmachine.cpp
│   │   │   │   │   ├── cmachine.h
│   │   │   │   │   ├── csite.cpp
│   │   │   │   │   ├── csite.h
│   │   │   │   │   ├── csitelink.cpp
│   │   │   │   │   ├── csitelink.h
│   │   │   │   │   ├── dsconfig1.ini
│   │   │   │   │   ├── dsconfig2.ini
│   │   │   │   │   ├── dsconfig3.ini
│   │   │   │   │   ├── dsconfig4.ini
│   │   │   │   │   ├── dsstub.cpp
│   │   │   │   │   ├── dsstub.h
│   │   │   │   │   ├── dsstubp.cpp
│   │   │   │   │   ├── dsstubp.h
│   │   │   │   │   ├── ictest1.ini
│   │   │   │   │   ├── ictest2.ini
│   │   │   │   │   ├── ictest3.ini
│   │   │   │   │   ├── ictest4.ini
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rdad.cpp
│   │   │   │   │   ├── rdtest.cpp
│   │   │   │   │   ├── rdtest.dsp
│   │   │   │   │   ├── rstest1.ini
│   │   │   │   │   ├── rstest2.ini
│   │   │   │   │   ├── rstest3.ini
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── rd.dsw
│   │   │   ├── st/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── encryptor.cpp
│   │   │   │   │   ├── encryptor.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sendchunks.cpp
│   │   │   │   │   ├── sendchunks.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── st.cpp
│   │   │   │   │   ├── st.dsp
│   │   │   │   │   ├── stdebug.cpp
│   │   │   │   │   ├── stinit.cpp
│   │   │   │   │   ├── stp.cpp
│   │   │   │   │   ├── stp.h
│   │   │   │   │   ├── stpgm.cpp
│   │   │   │   │   ├── stpgm.h
│   │   │   │   │   ├── stsimple.cpp
│   │   │   │   │   ├── stsimple.h
│   │   │   │   │   ├── stssl.cpp
│   │   │   │   │   ├── stssl.h
│   │   │   │   │   ├── stsslco.cpp
│   │   │   │   │   ├── stsslco.h
│   │   │   │   │   ├── stsslng.cpp
│   │   │   │   │   ├── stsslng.h
│   │   │   │   │   ├── stsslrd.cpp
│   │   │   │   │   ├── stsslrd.h
│   │   │   │   │   ├── stsslsn.cpp
│   │   │   │   │   └── stsslsn.h
│   │   │   │   ├── test/
│   │   │   │   │   ├── clparser.h
│   │   │   │   │   ├── env.txt
│   │   │   │   │   ├── envcreate.cpp
│   │   │   │   │   ├── envcreate.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sendbuffers.cpp
│   │   │   │   │   ├── sendbuffers.h
│   │   │   │   │   ├── senderthread.cpp
│   │   │   │   │   ├── senderthread.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sttest.cpp
│   │   │   │   │   └── sttest.dsp
│   │   │   │   ├── dirs
│   │   │   │   └── st.dsw
│   │   │   ├── svc/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sc_dummy.cpp
│   │   │   │   │   ├── sc_nt.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── status.cpp
│   │   │   │   │   ├── svc.dsp
│   │   │   │   │   ├── svcdebug.cpp
│   │   │   │   │   ├── svcinit.cpp
│   │   │   │   │   ├── svcmain.cpp
│   │   │   │   │   └── svcp.h
│   │   │   │   ├── test/
│   │   │   │   │   ├── app.cpp
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── svctest.cpp
│   │   │   │   │   └── svctest.dsp
│   │   │   │   ├── dirs
│   │   │   │   └── svc.dsw
│   │   │   ├── tm/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tm.cpp
│   │   │   │   │   ├── tm.dsp
│   │   │   │   │   ├── tmconfig.cpp
│   │   │   │   │   ├── tmconset.cpp
│   │   │   │   │   ├── tmconset.h
│   │   │   │   │   ├── tmdebug.cpp
│   │   │   │   │   ├── tminit.cpp
│   │   │   │   │   ├── tmmap.cpp
│   │   │   │   │   ├── tmp.h
│   │   │   │   │   ├── tmwinhttpproxy.cpp
│   │   │   │   │   └── tmwinhttpproxy.h
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tmtest.cpp
│   │   │   │   │   └── tmtest.dsp
│   │   │   │   └── dirs
│   │   │   ├── tr/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── dbgrpt.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tr.dsp
│   │   │   │   │   └── trdebug.cpp
│   │   │   │   ├── dirs
│   │   │   │   └── tr.dsw
│   │   │   ├── ts/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── event.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── ts.dsp
│   │   │   │   ├── dirs
│   │   │   │   └── ts.dsw
│   │   │   ├── utl/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── bufutl.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── strutl.cpp
│   │   │   │   │   ├── timeutl.cpp
│   │   │   │   │   ├── utf8.cpp
│   │   │   │   │   └── utl.dsp
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── buftest.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── strtest.cpp
│   │   │   │   │   ├── utf8test.cpp
│   │   │   │   │   ├── utltest.cpp
│   │   │   │   │   ├── utltest.dsp
│   │   │   │   │   └── utltest.h
│   │   │   │   ├── dirs
│   │   │   │   └── utl.dsw
│   │   │   ├── xds/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── base64.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── xds.cpp
│   │   │   │   │   ├── xds.dsp
│   │   │   │   │   ├── xdsclass.cpp
│   │   │   │   │   ├── xdsdebug.cpp
│   │   │   │   │   ├── xdselements.cpp
│   │   │   │   │   ├── xdsinit.cpp
│   │   │   │   │   └── xdsp.h
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── crysimulate.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── xdstest.cpp
│   │   │   │   │   └── xdstest.dsp
│   │   │   │   ├── dirs
│   │   │   │   └── xds.dsw
│   │   │   ├── xml/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── encode.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── parse.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── xml.dsp
│   │   │   │   │   ├── xmldebug.cpp
│   │   │   │   │   ├── xmlinit.cpp
│   │   │   │   │   ├── xmlns.cpp
│   │   │   │   │   ├── xmlns.h
│   │   │   │   │   └── xmlp.h
│   │   │   │   ├── test/
│   │   │   │   │   ├── autotest.bat
│   │   │   │   │   ├── fmapper.cpp
│   │   │   │   │   ├── fmapper.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── xmltest.cpp
│   │   │   │   │   ├── xmltest.dsp
│   │   │   │   │   ├── xmltest.xml
│   │   │   │   │   └── xmltestb.xml
│   │   │   │   ├── dirs
│   │   │   │   └── xml.dsw
│   │   │   ├── at.bat
│   │   │   ├── dirs
│   │   │   ├── libpch.h
│   │   │   └── mqmakefile.inc
│   │   ├── migtool/
│   │   │   ├── mqdbodbc/
│   │   │   │   ├── apiodbc.cpp
│   │   │   │   ├── dbodbc.cpp
│   │   │   │   ├── dbodbc.h
│   │   │   │   ├── dbsys.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mqdbmgr.def
│   │   │   │   ├── mqdbodbc.h
│   │   │   │   ├── mqdbodbc.rc
│   │   │   │   ├── odbcdata.cpp
│   │   │   │   ├── odbcss.h
│   │   │   │   ├── odbcstmt.cpp
│   │   │   │   ├── odbcstmt.h
│   │   │   │   ├── odbcutil.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdh.cpp
│   │   │   │   ├── tblinsrt.cpp
│   │   │   │   ├── tblodbc.cpp
│   │   │   │   ├── tblodbc.h
│   │   │   │   ├── tbloupdt.cpp
│   │   │   │   ├── tbloutil.cpp
│   │   │   │   ├── tblquery.cpp
│   │   │   │   └── ver.rc
│   │   │   ├── mqmig/
│   │   │   │   ├── cmigfin.cpp
│   │   │   │   ├── cmigfin.h
│   │   │   │   ├── cmighelp.cpp
│   │   │   │   ├── cmighelp.h
│   │   │   │   ├── cmiglog.cpp
│   │   │   │   ├── cmiglog.h
│   │   │   │   ├── cmigpre.cpp
│   │   │   │   ├── cmigpre.h
│   │   │   │   ├── cmigser.cpp
│   │   │   │   ├── cmigser.h
│   │   │   │   ├── cmigwait.cpp
│   │   │   │   ├── cmigwait.h
│   │   │   │   ├── cmigwel.cpp
│   │   │   │   ├── cmigwel.h
│   │   │   │   ├── commonui.h
│   │   │   │   ├── csrvcacc.cpp
│   │   │   │   ├── csrvcacc.h
│   │   │   │   ├── cwizsht.cpp
│   │   │   │   ├── cwizsht.h
│   │   │   │   ├── initwait.cpp
│   │   │   │   ├── initwait.h
│   │   │   │   ├── loadmig.cpp
│   │   │   │   ├── loadmig.h
│   │   │   │   ├── localds.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mgmtwin.cpp
│   │   │   │   ├── mgmtwin.h
│   │   │   │   ├── migservc.cpp
│   │   │   │   ├── migservc.h
│   │   │   │   ├── miguidbg.cpp
│   │   │   │   ├── mqmig.cpp
│   │   │   │   ├── mqmig.dsp
│   │   │   │   ├── mqmig.dsw
│   │   │   │   ├── mqmig.h
│   │   │   │   ├── prgrsbar.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── sthrprm.h
│   │   │   │   ├── textfont.h
│   │   │   │   ├── thranz.cpp
│   │   │   │   ├── thranz.h
│   │   │   │   ├── thrmig.cpp
│   │   │   │   ├── thrmig.h
│   │   │   │   ├── thrsite.h
│   │   │   │   └── ver.rc
│   │   │   ├── mqmigrat/
│   │   │   │   ├── database.cpp
│   │   │   │   ├── exstub.cpp
│   │   │   │   ├── machutil.cpp
│   │   │   │   ├── makedsn.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── migcfgsd.cpp
│   │   │   │   ├── migcns.cpp
│   │   │   │   ├── migdebug.cpp
│   │   │   │   ├── migent.cpp
│   │   │   │   ├── miggates.cpp
│   │   │   │   ├── migldap.cpp
│   │   │   │   ├── miglinks.cpp
│   │   │   │   ├── migloger.cpp
│   │   │   │   ├── migmachn.cpp
│   │   │   │   ├── migmsgs.rc2
│   │   │   │   ├── migqueue.cpp
│   │   │   │   ├── migrat.cpp
│   │   │   │   ├── migrat.def
│   │   │   │   ├── migrat.h
│   │   │   │   ├── migrat.rc
│   │   │   │   ├── migrate.cpp
│   │   │   │   ├── migratui.h
│   │   │   │   ├── migreg.cpp
│   │   │   │   ├── migsetup.cpp
│   │   │   │   ├── migsites.cpp
│   │   │   │   ├── migusers.cpp
│   │   │   │   ├── migutils.cpp
│   │   │   │   ├── mqmigrat.dsw
│   │   │   │   ├── mqmigui.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rpcclistub.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── ver.rc
│   │   │   └── dirs
│   │   ├── mqdssvc/
│   │   │   ├── dss.cpp
│   │   │   ├── dssinit.cpp
│   │   │   ├── dssp.h
│   │   │   ├── dsssecutl.cpp
│   │   │   ├── dsssecutl.h
│   │   │   ├── dssutil.cpp
│   │   │   ├── dssutil.h
│   │   │   ├── makefile
│   │   │   ├── mqdssvc.dsp
│   │   │   ├── mqdssvc.dsw
│   │   │   ├── readme.txt
│   │   │   ├── service.cpp
│   │   │   ├── sources
│   │   │   ├── stdh.h
│   │   │   ├── topoldat.cpp
│   │   │   ├── topoldat.h
│   │   │   ├── topology.cpp
│   │   │   ├── topology.h
│   │   │   ├── topolpkt.cpp
│   │   │   ├── topolpkt.h
│   │   │   ├── topolsoc.cpp
│   │   │   ├── topolsoc.h
│   │   │   └── ver.rc
│   │   ├── mqise/
│   │   │   ├── test/
│   │   │   │   ├── ise2qm_s_.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mqise_test.dsp
│   │   │   │   ├── rpcserver.cpp
│   │   │   │   ├── sources
│   │   │   │   └── stdh.h
│   │   │   ├── ise2qm_c_.c
│   │   │   ├── makefile
│   │   │   ├── mqise.cpp
│   │   │   ├── mqise.def
│   │   │   ├── mqise.dsp
│   │   │   ├── mqise.dsw
│   │   │   ├── mqise.rc
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdh.h
│   │   │   └── ver.rc
│   │   ├── mqperf/
│   │   │   ├── makefile
│   │   │   ├── mqperf.def
│   │   │   ├── mqperf.ini
│   │   │   ├── mqperf.rc
│   │   │   ├── perfcomn.cpp
│   │   │   ├── perfdata.cpp
│   │   │   ├── perfexpr.cpp
│   │   │   ├── perfmsg.h
│   │   │   ├── perfutil.cpp
│   │   │   ├── perfutil.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdh.h
│   │   │   └── ver.rc
│   │   ├── mqsec/
│   │   │   ├── acssctrl/
│   │   │   │   ├── _mqutil.h
│   │   │   │   ├── acsschck.cpp
│   │   │   │   ├── acssctrl.dsp
│   │   │   │   ├── acssctrl.dsw
│   │   │   │   ├── acssctrl.h
│   │   │   │   ├── acssinit.cpp
│   │   │   │   ├── actempl.h
│   │   │   │   ├── imprsont.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── privilge.cpp
│   │   │   │   ├── rightsg.h
│   │   │   │   ├── secd4to5.cpp
│   │   │   │   ├── secd5to4.cpp
│   │   │   │   ├── secdscrp.cpp
│   │   │   │   ├── setpath.cmd
│   │   │   │   ├── sources
│   │   │   │   └── stdh_acs.cpp
│   │   │   ├── certifct/
│   │   │   │   ├── certget.cpp
│   │   │   │   ├── certifct.dsp
│   │   │   │   ├── certifct.dsw
│   │   │   │   ├── certifct.h
│   │   │   │   ├── certpriv.cpp
│   │   │   │   ├── certput.cpp
│   │   │   │   ├── certutil.cpp
│   │   │   │   ├── certvlid.cpp
│   │   │   │   ├── cmqcert.cpp
│   │   │   │   ├── cmqstore.cpp
│   │   │   │   ├── decdname.cpp
│   │   │   │   ├── encdname.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mqcert.cpp
│   │   │   │   ├── msgauthn.cpp
│   │   │   │   ├── setpath.cmd
│   │   │   │   └── sources
│   │   │   ├── encrypt/
│   │   │   │   ├── encrypt.dsp
│   │   │   │   ├── encrypt.dsw
│   │   │   │   ├── encrypt.h
│   │   │   │   ├── enhprov.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── packpkey.cpp
│   │   │   │   ├── pbkeys.cpp
│   │   │   │   ├── setpath.cmd
│   │   │   │   └── sources
│   │   │   ├── encrypttest/
│   │   │   │   ├── adsimulate.cpp
│   │   │   │   ├── autotest.bat
│   │   │   │   ├── encrypttest.cpp
│   │   │   │   ├── encrypttest.dsp
│   │   │   │   ├── encrypttestfunctions.cpp
│   │   │   │   ├── encrypttestprivate.h
│   │   │   │   ├── logsimulate.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mqutilsimulate.cpp
│   │   │   │   ├── sources
│   │   │   │   └── stdh.h
│   │   │   ├── inc/
│   │   │   │   └── permit.h
│   │   │   ├── secutils/
│   │   │   │   ├── makefile
│   │   │   │   ├── mqsec.rc
│   │   │   │   ├── mqseclog.cpp
│   │   │   │   ├── mqsemain.cpp
│   │   │   │   ├── secutils.dsp
│   │   │   │   ├── secutils.dsw
│   │   │   │   ├── setpath.cmd
│   │   │   │   ├── sources
│   │   │   │   └── stdh_ut.h
│   │   │   ├── srvauthn/
│   │   │   │   ├── configca.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── setpath.cmd
│   │   │   │   ├── sources
│   │   │   │   ├── srvauthn.cpp
│   │   │   │   ├── srvauthn.dsp
│   │   │   │   ├── srvauthn.dsw
│   │   │   │   ├── sspi.cpp
│   │   │   │   ├── sspitls.h
│   │   │   │   └── stdh_sa.h
│   │   │   ├── dirs
│   │   │   ├── mqsec.def
│   │   │   ├── mqsec.dsp
│   │   │   ├── mqsec.dsw
│   │   │   ├── stdh_sec.h
│   │   │   ├── tmqsec.def
│   │   │   └── ver.rc
│   │   ├── mqsvc/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── svcmain.cpp
│   │   │   └── ver.rc
│   │   ├── mqutil/
│   │   │   ├── res/
│   │   │   │   ├── certui/
│   │   │   │   │   ├── castate.bmp
│   │   │   │   │   └── keys.bmp
│   │   │   │   ├── migtools/
│   │   │   │   │   ├── icon1.ico
│   │   │   │   │   ├── migdllres.h
│   │   │   │   │   ├── migdllres.rc
│   │   │   │   │   ├── mighdr.bmp
│   │   │   │   │   ├── migmain.bmp
│   │   │   │   │   ├── migrat.rc
│   │   │   │   │   ├── mqmig.ico
│   │   │   │   │   ├── mqmigres.h
│   │   │   │   │   └── warning.ico
│   │   │   │   ├── ocm/
│   │   │   │   │   ├── adintegr.bmp
│   │   │   │   │   ├── common.bmp
│   │   │   │   │   ├── core.bmp
│   │   │   │   │   ├── http.bmp
│   │   │   │   │   ├── mqds.bmp
│   │   │   │   │   ├── routing.bmp
│   │   │   │   │   ├── setup.bmp
│   │   │   │   │   ├── storage.bmp
│   │   │   │   │   └── triggers.bmp
│   │   │   │   ├── snap/
│   │   │   │   │   ├── ackmsg.ico
│   │   │   │   │   ├── aliasq.ico
│   │   │   │   │   ├── compmsmq.ico
│   │   │   │   │   ├── deadltrm.ico
│   │   │   │   │   ├── entprise.ico
│   │   │   │   │   ├── for_comp.ico
│   │   │   │   │   ├── for_site.ico
│   │   │   │   │   ├── journalm.ico
│   │   │   │   │   ├── msgicon.ico
│   │   │   │   │   ├── nackmsg.ico
│   │   │   │   │   ├── ping.ico
│   │   │   │   │   ├── privateq.ico
│   │   │   │   │   ├── queue.ico
│   │   │   │   │   ├── reportm.ico
│   │   │   │   │   ├── rule.ico
│   │   │   │   │   ├── sendtest.ico
│   │   │   │   │   ├── server.ico
│   │   │   │   │   ├── sitelink.ico
│   │   │   │   │   ├── testmsg.ico
│   │   │   │   │   ├── tracking.ico
│   │   │   │   │   ├── trigdef.ico
│   │   │   │   │   └── triggers.ico
│   │   │   │   ├── down1616.bmp
│   │   │   │   ├── mmc16x16.bmp
│   │   │   │   ├── mmc32x32.bmp
│   │   │   │   ├── msg16.bmp
│   │   │   │   ├── msg32.bmp
│   │   │   │   └── up1616.bmp
│   │   │   ├── bkupres.rc
│   │   │   ├── bupdate.cpp
│   │   │   ├── cancel.cpp
│   │   │   ├── certres.rc
│   │   │   ├── clusres.rc
│   │   │   ├── makefile
│   │   │   ├── mqoares.rc
│   │   │   ├── mqrpc.cpp
│   │   │   ├── mqutil.cpp
│   │   │   ├── mqutil.def
│   │   │   ├── mqutil.dsp
│   │   │   ├── mqutil.dsw
│   │   │   ├── mqutil.rc
│   │   │   ├── ocmres.rc
│   │   │   ├── psecutil.h
│   │   │   ├── qmres.rc
│   │   │   ├── register.cpp
│   │   │   ├── report.cpp
│   │   │   ├── resource.h
│   │   │   ├── restools.cpp
│   │   │   ├── restrict.cpp
│   │   │   ├── secutils.cpp
│   │   │   ├── shrutil.cpp
│   │   │   ├── snapres.rc
│   │   │   ├── sources
│   │   │   ├── stdh.h
│   │   │   ├── tclusres.rc
│   │   │   ├── tmqutil.def
│   │   │   ├── upgrdres.rc
│   │   │   ├── ver.rc
│   │   │   └── xactdata.cpp
│   │   ├── qm/
│   │   │   ├── hleak/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── admcomnd.cpp
│   │   │   ├── admin.cpp
│   │   │   ├── admin.h
│   │   │   ├── admutils.cpp
│   │   │   ├── admutils.h
│   │   │   ├── adnotify_s_.c
│   │   │   ├── appnotify.cpp
│   │   │   ├── cache.h
│   │   │   ├── cgroup.cpp
│   │   │   ├── cgroup.h
│   │   │   ├── cqmgr.cpp
│   │   │   ├── cqmgr.h
│   │   │   ├── cqpriv.cpp
│   │   │   ├── cqpriv.h
│   │   │   ├── cqueue.cpp
│   │   │   ├── cqueue.h
│   │   │   ├── crrqmgr.cpp
│   │   │   ├── crrthrd.cpp
│   │   │   ├── crrthrd.h
│   │   │   ├── csecobj.cpp
│   │   │   ├── csecobj.h
│   │   │   ├── dbg.ico
│   │   │   ├── dbg.rc
│   │   │   ├── depclient.cpp
│   │   │   ├── dumpauthzutl.cpp
│   │   │   ├── dumpauthzutl.h
│   │   │   ├── heap.h
│   │   │   ├── httpaccept.cpp
│   │   │   ├── httpaccept.h
│   │   │   ├── httpauthr.cpp
│   │   │   ├── httpauthr.h
│   │   │   ├── httpdeserialize.cpp
│   │   │   ├── initmclistener.cpp
│   │   │   ├── inrcv.cpp
│   │   │   ├── inrcv.h
│   │   │   ├── ise2qm_s_.c
│   │   │   ├── joinstat.cpp
│   │   │   ├── joinstat.h
│   │   │   ├── license.cpp
│   │   │   ├── license.h
│   │   │   ├── list.h
│   │   │   ├── lms.cpp
│   │   │   ├── lms.h
│   │   │   ├── localsecurity.cpp
│   │   │   ├── localsecurity.h
│   │   │   ├── localsend.cpp
│   │   │   ├── localsend.h
│   │   │   ├── localsrmp.cpp
│   │   │   ├── localsrmp.h
│   │   │   ├── lqs.cpp
│   │   │   ├── lqs.h
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── mgmt.cpp
│   │   │   ├── midluser.cpp
│   │   │   ├── mqqm.def
│   │   │   ├── mqqm.dsp
│   │   │   ├── mqqm.dsw
│   │   │   ├── msgprops.h
│   │   │   ├── ntsecapi.h
│   │   │   ├── onhold.cpp
│   │   │   ├── onhold.h
│   │   │   ├── outdlv.cpp
│   │   │   ├── outdlv.h
│   │   │   ├── perf.cpp
│   │   │   ├── perf.h
│   │   │   ├── perfcomn.cpp
│   │   │   ├── perfdata.cpp
│   │   │   ├── ping.cpp
│   │   │   ├── ping.h
│   │   │   ├── pktlist.h
│   │   │   ├── proxy.cpp
│   │   │   ├── proxy.h
│   │   │   ├── pubcache.cpp
│   │   │   ├── qalappnotify.cpp
│   │   │   ├── qm2qm_c_.c
│   │   │   ├── qm2qm_s_.c
│   │   │   ├── qmcommnd.cpp
│   │   │   ├── qmds.cpp
│   │   │   ├── qmds.h
│   │   │   ├── qmglbobj.cpp
│   │   │   ├── qmguest.cpp
│   │   │   ├── qmmgmt_s_.c
│   │   │   ├── qmnotify.cpp
│   │   │   ├── qmnotify.h
│   │   │   ├── qmp.h
│   │   │   ├── qmperf.cpp
│   │   │   ├── qmperf.h
│   │   │   ├── qmpkt.cpp
│   │   │   ├── qmras.cpp
│   │   │   ├── qmras.h
│   │   │   ├── qmrd.cpp
│   │   │   ├── qmrd.h
│   │   │   ├── qmremote.cpp
│   │   │   ├── qmrepl_s_.c
│   │   │   ├── qmrepls.cpp
│   │   │   ├── qmrpcsrv.cpp
│   │   │   ├── qmrpcsrv.h
│   │   │   ├── qmrt_s_.c
│   │   │   ├── qmsecutl.cpp
│   │   │   ├── qmsecutl.h
│   │   │   ├── qmta.h
│   │   │   ├── qmthrd.cpp
│   │   │   ├── qmthrd.h
│   │   │   ├── qmutil.cpp
│   │   │   ├── qmutil.h
│   │   │   ├── qmwarning.h
│   │   │   ├── qos.cpp
│   │   │   ├── recovery.cpp
│   │   │   ├── regqueue.cpp
│   │   │   ├── regqueue.h
│   │   │   ├── rmdupl.cpp
│   │   │   ├── rmdupl.h
│   │   │   ├── session.cpp
│   │   │   ├── session.h
│   │   │   ├── sessmgr.cpp
│   │   │   ├── sessmgr.h
│   │   │   ├── setup.cpp
│   │   │   ├── setup.h
│   │   │   ├── sources
│   │   │   ├── stdh.h
│   │   │   ├── strcore.cpp
│   │   │   ├── strex.cpp
│   │   │   ├── symmkey.cpp
│   │   │   ├── tmqqm.def
│   │   │   ├── usermap.cpp
│   │   │   ├── ver.rc
│   │   │   ├── verifypacket.cpp
│   │   │   ├── verifysignmqf.cpp
│   │   │   ├── verifysignmqf.h
│   │   │   ├── xact.cpp
│   │   │   ├── xact.h
│   │   │   ├── xactdata.cpp
│   │   │   ├── xactin.cpp
│   │   │   ├── xactin.h
│   │   │   ├── xactlog.cpp
│   │   │   ├── xactlog.h
│   │   │   ├── xactmode.cpp
│   │   │   ├── xactmode.h
│   │   │   ├── xactout.cpp
│   │   │   ├── xactout.h
│   │   │   ├── xactping.cpp
│   │   │   ├── xactping.h
│   │   │   ├── xactrm.cpp
│   │   │   ├── xactrm.h
│   │   │   ├── xactsink.cpp
│   │   │   ├── xactsort.cpp
│   │   │   ├── xactsort.h
│   │   │   ├── xactstyl.h
│   │   │   ├── xactunfr.cpp
│   │   │   └── xactunfr.h
│   │   ├── replserv/
│   │   │   ├── mq1repl/
│   │   │   │   ├── counter.h
│   │   │   │   ├── dsnbor.cpp
│   │   │   │   ├── dsnbor.h
│   │   │   │   ├── dstrnspr.cpp
│   │   │   │   ├── dstrnspr.h
│   │   │   │   ├── exstub.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── master.cpp
│   │   │   │   ├── master.h
│   │   │   │   ├── mastrmgr.cpp
│   │   │   │   ├── migrepl.h
│   │   │   │   ├── mq1msgs.rc2
│   │   │   │   ├── mq1repl.cpp
│   │   │   │   ├── mq1repl.def
│   │   │   │   ├── mq1repl.h
│   │   │   │   ├── mq1repl.rc
│   │   │   │   ├── mq1reple.cpp
│   │   │   │   ├── mqis.h
│   │   │   │   ├── mqispkt.h
│   │   │   │   ├── mqmaster.cpp
│   │   │   │   ├── qmrepl_c_.c
│   │   │   │   ├── replldap.h
│   │   │   │   ├── replrecv.cpp
│   │   │   │   ├── replrpc.cpp
│   │   │   │   ├── replrpc.h
│   │   │   │   ├── replsend.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── rpcclistub.cpp
│   │   │   │   ├── rpcns.cpp
│   │   │   │   ├── rpcreate.cpp
│   │   │   │   ├── rpcsrv.cpp
│   │   │   │   ├── rpdebug.cpp
│   │   │   │   ├── rpdelete.cpp
│   │   │   │   ├── rpdsptch.cpp
│   │   │   │   ├── rpdsptch.h
│   │   │   │   ├── rpent.cpp
│   │   │   │   ├── rpldap.cpp
│   │   │   │   ├── rpldutil.cpp
│   │   │   │   ├── rplinks.cpp
│   │   │   │   ├── rploger.cpp
│   │   │   │   ├── rpmachn.cpp
│   │   │   │   ├── rpmaster.cpp
│   │   │   │   ├── rpperf_s_.c
│   │   │   │   ├── rpqueue.cpp
│   │   │   │   ├── rpsecutl.cpp
│   │   │   │   ├── rpseqnum.cpp
│   │   │   │   ├── rpservc.cpp
│   │   │   │   ├── rpservc.h
│   │   │   │   ├── rpsettin.cpp
│   │   │   │   ├── rpsites.cpp
│   │   │   │   ├── rptempl.h
│   │   │   │   ├── rptimer.cpp
│   │   │   │   ├── rpupdate.cpp
│   │   │   │   ├── rpusers.cpp
│   │   │   │   ├── rputils.cpp
│   │   │   │   ├── rpwrtreq.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdh.cpp
│   │   │   │   ├── syncinit.cpp
│   │   │   │   ├── update.h
│   │   │   │   ├── updtlist.cpp
│   │   │   │   ├── updtlist.h
│   │   │   │   └── ver.rc
│   │   │   ├── mq1sync/
│   │   │   │   ├── genserv.cpp
│   │   │   │   ├── genserv.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mq1sync.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── service.h
│   │   │   │   ├── servset.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── syncmain.cpp
│   │   │   │   ├── tracer.cpp
│   │   │   │   ├── tracer.h
│   │   │   │   └── ver.rc
│   │   │   ├── mqrpperf/
│   │   │   │   ├── makefile
│   │   │   │   ├── mqrepst.h
│   │   │   │   ├── mqrperf.h
│   │   │   │   ├── mqrperf.ini
│   │   │   │   ├── mqrpperf.rc
│   │   │   │   ├── perfdll.cpp
│   │   │   │   ├── perfdll.def
│   │   │   │   ├── perfrpc.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── rpperf_c_.c
│   │   │   │   ├── sources
│   │   │   │   └── ver.rc
│   │   │   ├── replctrl/
│   │   │   │   ├── res/
│   │   │   │   │   ├── replctrl.ico
│   │   │   │   │   └── replctrl.rc2
│   │   │   │   ├── cusndlg.cpp
│   │   │   │   ├── cusndlg.h
│   │   │   │   ├── replctrl.cpp
│   │   │   │   ├── replctrl.dsp
│   │   │   │   ├── replctrl.h
│   │   │   │   ├── replctrl.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── rptimes.cpp
│   │   │   │   ├── rptimes.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── threads.cpp
│   │   │   │   └── threads.h
│   │   │   ├── rpc/
│   │   │   │   ├── makefile
│   │   │   │   ├── rpperf.idl
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── rt/
│   │   │   ├── authlevel.h
│   │   │   ├── cursor.cpp
│   │   │   ├── dllmap.cpp
│   │   │   ├── fnparse.cpp
│   │   │   ├── machine.cpp
│   │   │   ├── makefile
│   │   │   ├── mc.cpp
│   │   │   ├── message.cpp
│   │   │   ├── midluser.cpp
│   │   │   ├── property.cpp
│   │   │   ├── qmmgmt_c_.c
│   │   │   ├── qmrt.cpp
│   │   │   ├── qmrt_c_.c
│   │   │   ├── queue.cpp
│   │   │   ├── rt.def
│   │   │   ├── rt.dsp
│   │   │   ├── rt.dsw
│   │   │   ├── rtcert.cpp
│   │   │   ├── rtctxex.cpp
│   │   │   ├── rtfrebnd.h
│   │   │   ├── rtintcrt.cpp
│   │   │   ├── rtmain.cpp
│   │   │   ├── rtmgmt.cpp
│   │   │   ├── rtp.h
│   │   │   ├── rtprpc.h
│   │   │   ├── rtpsec.h
│   │   │   ├── rtputl.h
│   │   │   ├── rtrpc.cpp
│   │   │   ├── rtsecctx.cpp
│   │   │   ├── rtsecutl.cpp
│   │   │   ├── rtsecutl.h
│   │   │   ├── rtutil.cpp
│   │   │   ├── signmessagexml.cpp
│   │   │   ├── signmessagexml.h
│   │   │   ├── signmqf.cpp
│   │   │   ├── signmqf.h
│   │   │   ├── sources
│   │   │   ├── stdh.h
│   │   │   ├── trt.def
│   │   │   ├── ver.rc
│   │   │   ├── xactdata.cpp
│   │   │   ├── xactmq.cpp
│   │   │   ├── xactmq.h
│   │   │   └── xactrt.cpp
│   │   ├── rtdep/
│   │   │   ├── acrpc.cpp
│   │   │   ├── acrt.h
│   │   │   ├── cursor.cpp
│   │   │   ├── fnparse.cpp
│   │   │   ├── machine.cpp
│   │   │   ├── makefile
│   │   │   ├── message.cpp
│   │   │   ├── midluser.cpp
│   │   │   ├── mqrt.rc
│   │   │   ├── property.cpp
│   │   │   ├── qmmgmt_c_.c
│   │   │   ├── qmrt.cpp
│   │   │   ├── qmrt_c_.c
│   │   │   ├── queue.cpp
│   │   │   ├── resource.h
│   │   │   ├── rtcert.cpp
│   │   │   ├── rtctxex.cpp
│   │   │   ├── rtdep.def
│   │   │   ├── rtdep.dsp
│   │   │   ├── rtdep.dsw
│   │   │   ├── rtfrebnd.h
│   │   │   ├── rtintcrt.cpp
│   │   │   ├── rtintrnl.h
│   │   │   ├── rtmain.cpp
│   │   │   ├── rtmgmt.cpp
│   │   │   ├── rtp.h
│   │   │   ├── rtprpc.h
│   │   │   ├── rtpsec.h
│   │   │   ├── rtrpc.cpp
│   │   │   ├── rtsecctx.cpp
│   │   │   ├── rtsecutl.cpp
│   │   │   ├── rtsecutl.h
│   │   │   ├── rtstub.def
│   │   │   ├── rtutil.cpp
│   │   │   ├── sources
│   │   │   ├── stdh.h
│   │   │   ├── ver.rc
│   │   │   ├── xactdata.cpp
│   │   │   ├── xactmq.cpp
│   │   │   ├── xactmq.h
│   │   │   ├── xactrt.cpp
│   │   │   ├── xactsink.cpp
│   │   │   └── xactsink.h
│   │   ├── security/
│   │   │   ├── ui/
│   │   │   │   ├── mqcertui/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   └── certsel.rc2
│   │   │   │   │   ├── caconfig.cpp
│   │   │   │   │   ├── certinfo.cpp
│   │   │   │   │   ├── certsel.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mqcertui.cpp
│   │   │   │   │   ├── mqcertui.def
│   │   │   │   │   ├── mqcertui.rc
│   │   │   │   │   ├── prcertui.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── ver.rc
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── setup/
│   │   │   ├── config/
│   │   │   │   ├── amd64/
│   │   │   │   │   ├── msmqcopys.inf
│   │   │   │   │   ├── msmqcopyw.inf
│   │   │   │   │   ├── msmqocms.inf
│   │   │   │   │   └── msmqocmw.inf
│   │   │   │   ├── i386/
│   │   │   │   │   ├── msmqcopys.inf
│   │   │   │   │   ├── msmqcopyw.inf
│   │   │   │   │   ├── msmqocms.inf
│   │   │   │   │   └── msmqocmw.inf
│   │   │   │   ├── ia64/
│   │   │   │   │   ├── msmqcopys.inf
│   │   │   │   │   ├── msmqcopyw.inf
│   │   │   │   │   ├── msmqocms.inf
│   │   │   │   │   └── msmqocmw.inf
│   │   │   │   ├── makefile
│   │   │   │   ├── mqmaps.xml
│   │   │   │   ├── mqsysoc.inf
│   │   │   │   ├── msmqcopy.cmd
│   │   │   │   ├── sources
│   │   │   │   └── unatten.txt
│   │   │   ├── mqupgrd/
│   │   │   │   ├── _autorel.h
│   │   │   │   ├── cluster.cpp
│   │   │   │   ├── cluster.h
│   │   │   │   ├── creatobj.cpp
│   │   │   │   ├── creatobj.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mqupgrd.cpp
│   │   │   │   ├── mqupgrd.def
│   │   │   │   ├── mqupgrd.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stdh.h
│   │   │   │   ├── util.cpp
│   │   │   │   ├── util.h
│   │   │   │   └── ver.rc
│   │   │   ├── msmqcomp/
│   │   │   │   ├── makefile
│   │   │   │   ├── msmqcomp.cpp
│   │   │   │   ├── msmqcomp.def
│   │   │   │   ├── msmqcomp.htm
│   │   │   │   ├── msmqcomp.rc
│   │   │   │   ├── msmqcomp.txt
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── ver.rc
│   │   │   ├── msmqocm/
│   │   │   │   ├── activex.cpp
│   │   │   │   ├── comerror.cpp
│   │   │   │   ├── comreg.h
│   │   │   │   ├── devdrvr.cpp
│   │   │   │   ├── dscomm_c_.c
│   │   │   │   ├── dslibs.cpp
│   │   │   │   ├── iisexten.cpp
│   │   │   │   ├── inifile.cpp
│   │   │   │   ├── list.h
│   │   │   │   ├── list_mac.h
│   │   │   │   ├── machine.cpp
│   │   │   │   ├── machnutl.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mqmaps.cpp
│   │   │   │   ├── msmqocm.cpp
│   │   │   │   ├── msmqocm.def
│   │   │   │   ├── msmqocm.dsp
│   │   │   │   ├── msmqocm.dsw
│   │   │   │   ├── msmqocm.h
│   │   │   │   ├── msmqocm.rc
│   │   │   │   ├── myver.rc
│   │   │   │   ├── ocminit.cpp
│   │   │   │   ├── ocminst.cpp
│   │   │   │   ├── ocmmail.cpp
│   │   │   │   ├── ocmmode.cpp
│   │   │   │   ├── ocmnames.h
│   │   │   │   ├── ocmperf.cpp
│   │   │   │   ├── ocmreg.cpp
│   │   │   │   ├── ocmremov.cpp
│   │   │   │   ├── ocmsrv.cpp
│   │   │   │   ├── ocmutil.cpp
│   │   │   │   ├── ostype.cpp
│   │   │   │   ├── process.cpp
│   │   │   │   ├── qm2qm_c_.c
│   │   │   │   ├── service.cpp
│   │   │   │   ├── service.h
│   │   │   │   ├── servname.cpp
│   │   │   │   ├── setupdef.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdh.cpp
│   │   │   │   ├── stdh.h
│   │   │   │   ├── subcomp.cpp
│   │   │   │   ├── triggers.cpp
│   │   │   │   ├── upgclus.cpp
│   │   │   │   ├── upgclus.h
│   │   │   │   └── wizpage.cpp
│   │   │   ├── win.95/
│   │   │   │   ├── migrate/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── migrate.cpp
│   │   │   │   │   ├── migrate.def
│   │   │   │   │   ├── migrate.dsp
│   │   │   │   │   ├── migrate.rc
│   │   │   │   │   ├── placefil.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── msmqocm.inf
│   │   │   └── dirs
│   │   ├── spx/
│   │   │   ├── gethost.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── spx_stdh.h
│   │   │   └── spxgeth.cpp
│   │   ├── tools/
│   │   │   ├── dbgext/
│   │   │   │   └── mqntsd/
│   │   │   │       ├── accomp.h
│   │   │   │       ├── apdump.cpp
│   │   │   │       ├── apdump.h
│   │   │   │       ├── callback.h
│   │   │   │       ├── common.cpp
│   │   │   │       ├── common.h
│   │   │   │       ├── dbgobj.h
│   │   │   │       ├── dccursor.cpp
│   │   │   │       ├── dccursor.h
│   │   │   │       ├── dfactory.cpp
│   │   │   │       ├── dfactory.h
│   │   │   │       ├── dirp.cpp
│   │   │   │       ├── dirp.h
│   │   │   │       ├── dmpropid.cpp
│   │   │   │       ├── dmpropid.h
│   │   │   │       ├── dobject.cpp
│   │   │   │       ├── dobject.h
│   │   │   │       ├── dpacket.cpp
│   │   │   │       ├── dpacket.h
│   │   │   │       ├── dqbase.cpp
│   │   │   │       ├── dqbase.h
│   │   │   │       ├── dqentry.cpp
│   │   │   │       ├── dqentry.h
│   │   │   │       ├── dqpropid.cpp
│   │   │   │       ├── dqpropid.h
│   │   │   │       ├── dqprops.cpp
│   │   │   │       ├── dqprops.h
│   │   │   │       ├── dqueue.cpp
│   │   │   │       ├── dqueue.h
│   │   │   │       ├── dshare.cpp
│   │   │   │       ├── dshare.h
│   │   │   │       ├── dumpable.h
│   │   │   │       ├── duqueue.cpp
│   │   │   │       ├── duqueue.h
│   │   │   │       ├── htest.cpp
│   │   │   │       ├── kdobj.cpp
│   │   │   │       ├── kdobj.h
│   │   │   │       ├── mqntsd.cpp
│   │   │   │       ├── mqntsd.def
│   │   │   │       ├── mqntsd.dsp
│   │   │   │       ├── mqntsd.lnt
│   │   │   │       ├── mqntsd.rc
│   │   │   │       ├── mqntsdtest.cpp
│   │   │   │       ├── mqntsdtest.dsp
│   │   │   │       ├── mqrtsize.cpp
│   │   │   │       ├── mqrtsize.h
│   │   │   │       ├── ntsdobj.cpp
│   │   │   │       ├── ntsdobj.h
│   │   │   │       ├── resource.h
│   │   │   │       └── ver.rc
│   │   │   ├── hleak/
│   │   │   │   ├── hdump.exe
│   │   │   │   ├── hleak.dll
│   │   │   │   ├── hleak.lib
│   │   │   │   └── hleak.pdb
│   │   │   ├── inc/
│   │   │   │   ├── asptr.h
│   │   │   │   ├── createcs.h
│   │   │   │   ├── entercs.h
│   │   │   │   ├── expbase.h
│   │   │   │   ├── genconst.h
│   │   │   │   ├── jbapitml.h
│   │   │   │   ├── jbexp.h
│   │   │   │   ├── jetblue.h
│   │   │   │   ├── jinstance.h
│   │   │   │   ├── llibfree.h
│   │   │   │   ├── mqexp.h
│   │   │   │   ├── mtcounter.h
│   │   │   │   ├── nhandler.h
│   │   │   │   ├── params.h
│   │   │   │   ├── refcount.h
│   │   │   │   ├── runnable.h
│   │   │   │   ├── sptr.h
│   │   │   │   ├── sqlcon.h
│   │   │   │   ├── sqlexp.h
│   │   │   │   ├── strcnv.h
│   │   │   │   ├── strfwd.h
│   │   │   │   ├── sysdir.h
│   │   │   │   ├── thpriv.h
│   │   │   │   ├── threadmn.h
│   │   │   │   ├── tostr.h
│   │   │   │   ├── usrthrd.h
│   │   │   │   ├── win32exp.h
│   │   │   │   └── winfwd.h
│   │   │   ├── lib/
│   │   │   │   ├── createcs.cpp
│   │   │   │   ├── entercs.cpp
│   │   │   │   ├── expbase.cpp
│   │   │   │   ├── htest.cpp
│   │   │   │   ├── jbexp.cpp
│   │   │   │   ├── llibfree.cpp
│   │   │   │   ├── mqexp.cpp
│   │   │   │   ├── mtcounter.cpp
│   │   │   │   ├── nhandler.cpp
│   │   │   │   ├── params.cpp
│   │   │   │   ├── sqlexp.cpp
│   │   │   │   ├── strcnv.cpp
│   │   │   │   ├── sysdir.cpp
│   │   │   │   ├── test.cpp
│   │   │   │   ├── test.dsp
│   │   │   │   ├── thpriv.cpp
│   │   │   │   ├── toolib.dsp
│   │   │   │   └── win32exp.cpp
│   │   │   ├── lint/
│   │   │   │   ├── ac.lnt
│   │   │   │   ├── acssctrl.lnt
│   │   │   │   ├── allmsmq.bat
│   │   │   │   ├── au-ds.lnt
│   │   │   │   ├── au-sm.lnt
│   │   │   │   ├── certifct.lnt
│   │   │   │   ├── co-msc60.lnt
│   │   │   │   ├── ctlpnl.lnt
│   │   │   │   ├── encrypt.lnt
│   │   │   │   ├── env-sled.lnt
│   │   │   │   ├── env-vc6.lnt
│   │   │   │   ├── getmqds.lnt
│   │   │   │   ├── lib-atl.lnt
│   │   │   │   ├── lib-mfc.lnt
│   │   │   │   ├── lib-stl.lnt
│   │   │   │   ├── lib-w32.lnt
│   │   │   │   ├── lib-wnt.lnt
│   │   │   │   ├── lint-msmq.bat
│   │   │   │   ├── mq1repl.lnt
│   │   │   │   ├── mq1sync.lnt
│   │   │   │   ├── mqac.lnt
│   │   │   │   ├── mqads.lnt
│   │   │   │   ├── mqclus.lnt
│   │   │   │   ├── mqdbodbc.lnt
│   │   │   │   ├── mqdsads.lnt
│   │   │   │   ├── mqdscli.lnt
│   │   │   │   ├── mqdscore.lnt
│   │   │   │   ├── mqdssrv.lnt
│   │   │   │   ├── mqkeyhlp.lnt
│   │   │   │   ├── mqmig.lnt
│   │   │   │   ├── mqmigrat.lnt
│   │   │   │   ├── mqntsd.lnt
│   │   │   │   ├── mqoa.lnt
│   │   │   │   ├── mqqm.lnt
│   │   │   │   ├── mqrpperf.lnt
│   │   │   │   ├── mqsec.lnt
│   │   │   │   ├── mqsnap.lnt
│   │   │   │   ├── mqutil.lnt
│   │   │   │   ├── msmq.lnt
│   │   │   │   ├── msmqbach.bat
│   │   │   │   ├── msmqocm.lnt
│   │   │   │   ├── options.lnt
│   │   │   │   ├── rt.lnt
│   │   │   │   ├── scmmsmq.lnt
│   │   │   │   ├── secutils.lnt
│   │   │   │   ├── srvauthn.lnt
│   │   │   │   ├── std.lnt
│   │   │   │   └── toolib.lnt
│   │   │   ├── mqlib/
│   │   │   │   └── mqtlib.dsp
│   │   │   ├── proxycfg/
│   │   │   │   ├── inetreg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── proxreg.h
│   │   │   │   ├── proxycfg.cxx
│   │   │   │   ├── proxycfg.dsp
│   │   │   │   └── sources
│   │   │   └── resolvename/
│   │   │       ├── makefile
│   │   │       ├── resolvename.cpp
│   │   │       ├── resolvename.dsp
│   │   │       └── sources
│   │   ├── trigger/
│   │   │   ├── cluster/
│   │   │   │   ├── cluscfg.cpp
│   │   │   │   ├── cluscfg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── trigclus.cpp
│   │   │   │   ├── trigclusp.cpp
│   │   │   │   ├── trigclusp.h
│   │   │   │   ├── trigres.cpp
│   │   │   │   ├── trigres.def
│   │   │   │   ├── trigres.dsp
│   │   │   │   ├── trigres.dsw
│   │   │   │   ├── trigres.idl
│   │   │   │   ├── trigres.rc
│   │   │   │   ├── trigres.rgs
│   │   │   │   ├── trigres_i_.c
│   │   │   │   └── ver.rc
│   │   │   ├── include/
│   │   │   │   ├── cinputparams.h
│   │   │   │   ├── genmqsec.h
│   │   │   │   ├── logcodes.hpp
│   │   │   │   ├── mqtrig.tlh
│   │   │   │   ├── mqtrig.tli
│   │   │   │   ├── msmqtrigbld.h
│   │   │   │   ├── queueutil.hpp
│   │   │   │   ├── ruleinfo.hpp
│   │   │   │   ├── stddefs.hpp
│   │   │   │   ├── stdfuncs.hpp
│   │   │   │   ├── strparse.hpp
│   │   │   │   └── triginfo.hpp
│   │   │   ├── mqgentr/
│   │   │   │   ├── makefile
│   │   │   │   ├── mqgenobj.cpp
│   │   │   │   ├── mqgenobj.h
│   │   │   │   ├── mqgenobj.rgs
│   │   │   │   ├── mqgentr.cpp
│   │   │   │   ├── mqgentr.def
│   │   │   │   ├── mqgentr.dsp
│   │   │   │   ├── mqgentr.dsw
│   │   │   │   ├── mqgentr.idl
│   │   │   │   ├── mqgentr.rc
│   │   │   │   ├── mqgentr_i_.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── tests/
│   │   │   │   ├── actionstest/
│   │   │   │   │   ├── actions.dsp
│   │   │   │   │   ├── actions.dsw
│   │   │   │   │   ├── actionstest.cpp
│   │   │   │   │   ├── actionstest.def
│   │   │   │   │   ├── actionstest.idl
│   │   │   │   │   ├── actionstest.rc
│   │   │   │   │   ├── actionstestps.def
│   │   │   │   │   ├── actiontest.bat
│   │   │   │   │   ├── actiontest.cpp
│   │   │   │   │   ├── actiontest.h
│   │   │   │   │   ├── actiontest.rgs
│   │   │   │   │   ├── actiontestlog1.txt
│   │   │   │   │   ├── buildactiontest.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── condtest/
│   │   │   │   │   ├── buildcondtest.bat
│   │   │   │   │   ├── buildlongcondtest.bat
│   │   │   │   │   ├── buildstrcondtest.bat
│   │   │   │   │   ├── ccondtest.cls
│   │   │   │   │   ├── conditionstest.txt
│   │   │   │   │   ├── condtest.bat
│   │   │   │   │   └── condtest.vbp
│   │   │   │   ├── createtriggerq/
│   │   │   │   │   ├── createtriggerq.cpp
│   │   │   │   │   ├── createtriggerq.dsp
│   │   │   │   │   ├── createtriggerq.dsw
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── logmessage/
│   │   │   │   │   ├── clogmessage.cls
│   │   │   │   │   └── logmessage.vbp
│   │   │   │   ├── lookupid/
│   │   │   │   │   ├── lookupid.dsp
│   │   │   │   │   ├── lookupid.dsw
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── msgrecvtest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msgrcvtst.dsp
│   │   │   │   │   ├── msgrcvtst.dsw
│   │   │   │   │   ├── rcvtest.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── recvmsg/
│   │   │   │   │   ├── crecvmsg.cls
│   │   │   │   │   ├── recvmsg.vbp
│   │   │   │   │   └── recvmsg.vbw
│   │   │   │   ├── ruleprocessing/
│   │   │   │   │   ├── buildruleprocessing.bat
│   │   │   │   │   ├── cruleprocessing.cls
│   │   │   │   │   ├── ruleprocessing.vbp
│   │   │   │   │   ├── ruleprocessingtest.bat
│   │   │   │   │   └── ruleprocessingtest.txt
│   │   │   │   ├── stress/
│   │   │   │   │   ├── buildrule.bat
│   │   │   │   │   ├── buildstresstest.bat
│   │   │   │   │   └── stresstest.bat
│   │   │   │   ├── systemqueue/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── systemqueue.dsp
│   │   │   │   │   └── systemqueue.dsw
│   │   │   │   ├── testlookupidinvokation/
│   │   │   │   │   ├── checktest.cpp
│   │   │   │   │   ├── checktest.h
│   │   │   │   │   ├── checktest.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── testlookupidinvokation.cpp
│   │   │   │   │   ├── testlookupidinvokation.def
│   │   │   │   │   ├── testlookupidinvokation.dsp
│   │   │   │   │   ├── testlookupidinvokation.dsw
│   │   │   │   │   ├── testlookupidinvokation.idl
│   │   │   │   │   └── testlookupidinvokation.rc
│   │   │   │   ├── testrule/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── testrule.dsp
│   │   │   │   │   └── testrule.dsw
│   │   │   │   ├── trigadm/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── trigadm.cpp
│   │   │   │   │   ├── trigadm.dsp
│   │   │   │   │   ├── trigadm.dsw
│   │   │   │   │   ├── trigadm.h
│   │   │   │   │   └── trigadm.txt
│   │   │   │   ├── xactproj/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── xactobj.cpp
│   │   │   │   │   ├── xactobj.h
│   │   │   │   │   ├── xactobj.rgs
│   │   │   │   │   ├── xactproj.cpp
│   │   │   │   │   ├── xactproj.def
│   │   │   │   │   ├── xactproj.idl
│   │   │   │   │   └── xactproj.rc
│   │   │   │   ├── buildrecv.bat
│   │   │   │   ├── buildvbtests.bat
│   │   │   │   ├── buildvctests.bat
│   │   │   │   ├── checkresults.bat
│   │   │   │   ├── dirs
│   │   │   │   ├── installtests.bat
│   │   │   │   ├── mqreceiver.ex_
│   │   │   │   ├── mqsender.ex_
│   │   │   │   ├── testall.bat
│   │   │   │   └── tests.txt
│   │   │   ├── trigobjs/
│   │   │   │   ├── clusfunc.cpp
│   │   │   │   ├── clusfunc.h
│   │   │   │   ├── cpropbag.cpp
│   │   │   │   ├── cpropbag.hpp
│   │   │   │   ├── cpropbag.rgs
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── idspprxy.cpp
│   │   │   │   ├── idspprxy.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mqtrig.idl
│   │   │   │   ├── mqtrig_i_.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── rulehdlr.cpp
│   │   │   │   ├── rulehdlr.hpp
│   │   │   │   ├── rulehdlr.rgs
│   │   │   │   ├── ruleset.cpp
│   │   │   │   ├── ruleset.hpp
│   │   │   │   ├── ruleset.rgs
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── trigcnfg.cpp
│   │   │   │   ├── trigcnfg.hpp
│   │   │   │   ├── trigcnfg.rgs
│   │   │   │   ├── trigger.rgs
│   │   │   │   ├── triggertest.cpp
│   │   │   │   ├── triggertest.hpp
│   │   │   │   ├── trignotf.cpp
│   │   │   │   ├── trignotf.hpp
│   │   │   │   ├── trigobjs.cpp
│   │   │   │   ├── trigobjs.def
│   │   │   │   ├── trigobjs.dsp
│   │   │   │   ├── trigobjs.dsw
│   │   │   │   ├── trigobjs.rc
│   │   │   │   ├── trigset.cpp
│   │   │   │   ├── trigset.hpp
│   │   │   │   └── trigset.rgs
│   │   │   ├── trigserv/
│   │   │   │   ├── adminmsg.cpp
│   │   │   │   ├── adminmsg.hpp
│   │   │   │   ├── cmsgprop.cpp
│   │   │   │   ├── cmsgprop.hpp
│   │   │   │   ├── complini.cpp
│   │   │   │   ├── cqmanger.cpp
│   │   │   │   ├── cqmanger.hpp
│   │   │   │   ├── cqueue.cpp
│   │   │   │   ├── cqueue.hpp
│   │   │   │   ├── cthread.cpp
│   │   │   │   ├── cthread.hpp
│   │   │   │   ├── makefile
│   │   │   │   ├── monitor.cpp
│   │   │   │   ├── monitor.hpp
│   │   │   │   ├── monitorp.cpp
│   │   │   │   ├── monitorp.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── tginit.cpp
│   │   │   │   ├── tgp.h
│   │   │   │   ├── trigserv.cpp
│   │   │   │   ├── trigserv.dsp
│   │   │   │   ├── trigserv.dsw
│   │   │   │   └── ver.rc
│   │   │   ├── trigutil/
│   │   │   │   ├── cinputparams.cpp
│   │   │   │   ├── genmqsec.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── queueutil.cpp
│   │   │   │   ├── ruleinfo.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── stdfuncs.cpp
│   │   │   │   ├── strparse.cpp
│   │   │   │   ├── triginfo.cpp
│   │   │   │   ├── trigutil.dsp
│   │   │   │   └── trigutil.dsw
│   │   │   └── dirs
│   │   ├── dirs
│   │   ├── msmq.dsw
│   │   ├── project.mk
│   │   └── scorch.cmd
│   ├── tools/
│   │   ├── dblib/
│   │   │   ├── include/
│   │   │   │   ├── sqldb.h
│   │   │   │   └── sqlfront.h
│   │   │   └── lib/
│   │   │       └── x86/
│   │   │           └── ntwdblib.lib
│   │   ├── hsplit/
│   │   │   └── x86/
│   │   │       └── hsplit.exe
│   │   ├── viper96/
│   │   │   └── log/
│   │   │       └── logmgr/
│   │   │           └── inc/
│   │   │               ├── _logmgr.h
│   │   │               ├── cilgcrea.h
│   │   │               ├── cilginit.h
│   │   │               ├── cilgread.h
│   │   │               ├── cilgstor.h
│   │   │               ├── cilguisc.h
│   │   │               ├── cilgwrit.h
│   │   │               ├── cilgwrta.h
│   │   │               ├── cilrp.h
│   │   │               ├── crc.h
│   │   │               ├── debnot.h
│   │   │               ├── ftdisk.h
│   │   │               ├── ilgcrea.h
│   │   │               ├── ilginit.h
│   │   │               ├── ilgread.h
│   │   │               ├── ilgstor.h
│   │   │               ├── ilguisc.h
│   │   │               ├── ilgwrite.h
│   │   │               ├── ilgwrta.h
│   │   │               ├── ilrp.h
│   │   │               ├── layout.h
│   │   │               ├── logconst.h
│   │   │               ├── logexp.h
│   │   │               ├── logmgr.h
│   │   │               ├── logmgr_h.h
│   │   │               ├── logmgrcf.h
│   │   │               ├── logmgrgu.h
│   │   │               ├── logrec.h
│   │   │               ├── logstate.h
│   │   │               ├── logstor.h
│   │   │               ├── logstrm.h
│   │   │               ├── ofssem.h
│   │   │               ├── projdefs.h
│   │   │               ├── resource.h
│   │   │               ├── strmtbl.h
│   │   │               ├── tables.h
│   │   │               └── xmgrdisk.h
│   │   └── client.txt
│   └── dirs
├── published/
│   ├── dload/
│   │   ├── inetsrvpch.h
│   │   ├── makefile
│   │   ├── query.c
│   │   └── sources
│   ├── query/
│   │   ├── cierror.mc
│   │   ├── ciintf.idl
│   │   ├── ciodm.idl
│   │   ├── colschem.idl
│   │   ├── filter.idl
│   │   ├── filterr.mc
│   │   ├── filtntfy.idl
│   │   ├── fsciclnt.idl
│   │   ├── idlmulti.h
│   │   ├── isearch.idl
│   │   ├── istem.idl
│   │   ├── makefile
│   │   ├── mparser.idl
│   │   ├── psink.idl
│   │   ├── query.idl
│   │   ├── querys.idl
│   │   ├── rststa.idl
│   │   ├── sources
│   │   ├── stemsink.idl
│   │   ├── wbreak.idl
│   │   └── wsink.idl
│   └── dirs
├── query/
│   ├── admin/
│   │   ├── 16x16.bmp
│   │   ├── 32x32.bmp
│   │   ├── about.ico
│   │   ├── callback.hxx
│   │   ├── catalog.cxx
│   │   ├── catalog.hxx
│   │   ├── ciadebug.hxx
│   │   ├── ciadmin.def
│   │   ├── ciadmin.htm
│   │   ├── ciadmin.manifest
│   │   ├── ciadmin.msc
│   │   ├── ciadmin.rc
│   │   ├── ciadv.msc
│   │   ├── ciares.h
│   │   ├── ciquery.htm
│   │   ├── classfac.cxx
│   │   ├── classfac.hxx
│   │   ├── classid.hxx
│   │   ├── cmddlg.cxx
│   │   ├── cmddlg.hxx
│   │   ├── dataobj.cxx
│   │   ├── dataobj.hxx
│   │   ├── extinc.hxx
│   │   ├── header.cxx
│   │   ├── header.hxx
│   │   ├── ixhelp.h
│   │   ├── ixhelp.hlp
│   │   ├── ixhelp.hm
│   │   ├── ixhelp.rtf
│   │   ├── ixqlang.htm
│   │   ├── lgclofld.bmp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── pch.cxx
│   │   ├── prop.cxx
│   │   ├── prop.hxx
│   │   ├── propsht.cxx
│   │   ├── propsht.hxx
│   │   ├── psview.log
│   │   ├── register.cxx
│   │   ├── rootnode.cxx
│   │   ├── rootnode.hxx
│   │   ├── scope.cxx
│   │   ├── scope.hxx
│   │   ├── smallbar.bmp
│   │   ├── smclofld.bmp
│   │   ├── smopefld.bmp
│   │   ├── snapin.cxx
│   │   ├── snapin.hxx
│   │   ├── sources
│   │   ├── strings.cxx
│   │   └── strings.hxx
│   ├── apps/
│   │   ├── chgstate/
│   │   │   ├── chgstate.cxx
│   │   │   ├── chgstate.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ci/
│   │   │   ├── array.hxx
│   │   │   ├── ci.cxx
│   │   │   ├── ci.hxx
│   │   │   ├── ci.rc
│   │   │   ├── disptree.cxx
│   │   │   ├── isearch.h
│   │   │   ├── isrch.cxx
│   │   │   ├── makefile
│   │   │   ├── qu.vbs
│   │   │   ├── sources
│   │   │   └── sql.vbs
│   │   ├── cidump/
│   │   │   ├── cidump.cxx
│   │   │   ├── cidump.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cipt/
│   │   │   ├── cipt.cxx
│   │   │   ├── cipt.def
│   │   │   ├── cipt.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cxxflt/
│   │   │   ├── cxx.cxx
│   │   │   ├── cxx.hxx
│   │   │   ├── cxxflt.cxx
│   │   │   ├── cxxflt.def
│   │   │   ├── cxxflt.hxx
│   │   │   ├── cxxflt.rc
│   │   │   ├── cxxifilt.cxx
│   │   │   ├── cxxifilt.hxx
│   │   │   ├── filtreg.hxx
│   │   │   ├── fstrm.cxx
│   │   │   ├── fstrm.hxx
│   │   │   ├── makefile
│   │   │   ├── mapper.cxx
│   │   │   ├── mapper.hxx
│   │   │   ├── minici.hxx
│   │   │   ├── pageman.hxx
│   │   │   ├── pch.cxx
│   │   │   ├── pfilter.hxx
│   │   │   ├── propwrap.hxx
│   │   │   ├── sources
│   │   │   ├── tmpprop.hxx
│   │   │   ├── tsource.cxx
│   │   │   └── tsource.hxx
│   │   ├── dumpsec/
│   │   │   ├── dumpsec.rc
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── enumprop/
│   │   │   ├── enumprop.cxx
│   │   │   ├── enumprop.rc
│   │   │   ├── makefile
│   │   │   ├── minici.hxx
│   │   │   └── sources
│   │   ├── filtdump/
│   │   │   ├── filtdump.cxx
│   │   │   ├── filtdump.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── filtreg/
│   │   │   ├── filtreg.cxx
│   │   │   ├── filtreg.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── filtstat/
│   │   │   ├── filtstat.cxx
│   │   │   ├── filtstat.def
│   │   │   ├── filtstat.hxx
│   │   │   ├── filtstat.rc
│   │   │   ├── filtstat.reg
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── idtopath/
│   │   │   ├── idtopath.cxx
│   │   │   ├── idtopath.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── isrchdmp/
│   │   │   ├── array.hxx
│   │   │   ├── isearch.h
│   │   │   ├── isrchdmp.cxx
│   │   │   ├── isrchdmp.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── loccat/
│   │   │   ├── loccat.cxx
│   │   │   ├── loccat.hxx
│   │   │   ├── loccat.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── pch/
│   │   │   ├── empty.cxx
│   │   │   ├── makefile
│   │   │   ├── pch.cxx
│   │   │   └── sources
│   │   ├── pd1.1/
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── pch.cxx
│   │   │   ├── propdesc.hxx
│   │   │   ├── propdump.rc
│   │   │   ├── proprec.cxx
│   │   │   ├── proprec.hxx
│   │   │   ├── propstor.hxx
│   │   │   └── sources
│   │   ├── propci/
│   │   │   ├── makefile
│   │   │   ├── mmfile.cxx
│   │   │   ├── mmfile.hxx
│   │   │   ├── propci.cxx
│   │   │   ├── propci.rc
│   │   │   ├── proprec_stub.cxx
│   │   │   └── sources
│   │   ├── propdump/
│   │   │   ├── clogdump.cxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── propdump.rc
│   │   │   ├── proprec_stub.cxx
│   │   │   ├── sources
│   │   │   ├── vmapdump.cxx
│   │   │   └── vmapdump.rc
│   │   ├── qryperf/
│   │   │   ├── makefile
│   │   │   ├── perf.txt
│   │   │   ├── procinfo.cxx
│   │   │   ├── qryperf.cxx
│   │   │   ├── qryperf.rc
│   │   │   └── sources
│   │   ├── slickdll/
│   │   │   ├── h/
│   │   │   │   ├── rc.h
│   │   │   │   └── vsapi.h
│   │   │   ├── lib/
│   │   │   │   └── i386/
│   │   │   │       ├── dllmain.obj
│   │   │   │       └── vsapi.lib
│   │   │   ├── makefile
│   │   │   ├── slickdll.cpp
│   │   │   ├── slickdll.def
│   │   │   ├── slickdll.rc
│   │   │   └── sources
│   │   ├── srch/
│   │   │   ├── brctrl.cxx
│   │   │   ├── brctrl.hxx
│   │   │   ├── brdoc.cxx
│   │   │   ├── brdoc.hxx
│   │   │   ├── brmodel.cxx
│   │   │   ├── brmodel.hxx
│   │   │   ├── browser.hxx
│   │   │   ├── brview.cxx
│   │   │   ├── brview.hxx
│   │   │   ├── brwswnd.ico
│   │   │   ├── lview.cxx
│   │   │   ├── lview.hxx
│   │   │   ├── makefile
│   │   │   ├── minici.hxx
│   │   │   ├── pch.cxx
│   │   │   ├── sources
│   │   │   ├── srch.chm
│   │   │   ├── srch.cxx
│   │   │   ├── srch.hxx
│   │   │   ├── srch.ico
│   │   │   ├── srch.rc
│   │   │   ├── srchdbg.hxx
│   │   │   ├── srchdlg.hxx
│   │   │   ├── srchmenu.hxx
│   │   │   ├── srchq.cxx
│   │   │   ├── srchq.hxx
│   │   │   ├── srchutil.cxx
│   │   │   ├── srchwnd.cxx
│   │   │   ├── srchwnd.hxx
│   │   │   ├── srchwnd.ico
│   │   │   ├── tbhilite.bmp
│   │   │   ├── tbnormal.bmp
│   │   │   ├── toolbar.cxx
│   │   │   ├── view.cxx
│   │   │   ├── view.hxx
│   │   │   ├── watch.cxx
│   │   │   └── watch.hxx
│   │   ├── srchslm/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── srchslm.cxx
│   │   │   └── srchslm.rc
│   │   ├── usndump/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── usndump.cxx
│   │   │   └── usndump.rc
│   │   ├── usnmon/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── usnmon.cxx
│   │   │   └── usnmon.rc
│   │   ├── webhits/
│   │   │   ├── cdoc.cxx
│   │   │   ├── cdoc.hxx
│   │   │   ├── linkhits.cxx
│   │   │   ├── linkhits.hxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── vsrvinfo.cxx
│   │   │   ├── vsrvinfo.hxx
│   │   │   ├── webdbg.hxx
│   │   │   ├── webhits.cxx
│   │   │   ├── webhits.def
│   │   │   ├── webhits.hxx
│   │   │   ├── webhits.rc
│   │   │   ├── whmsg.mc
│   │   │   ├── whtmplat.cxx
│   │   │   └── whtmplat.hxx
│   │   └── dirs
│   ├── bigtable/
│   │   ├── abktize.cxx
│   │   ├── bigtable.cxx
│   │   ├── bktrow.hxx
│   │   ├── bmkmap.cxx
│   │   ├── bmkmap.hxx
│   │   ├── buketize.cxx
│   │   ├── buketize.hxx
│   │   ├── categ.cxx
│   │   ├── colcompr.hxx
│   │   ├── colhash.cxx
│   │   ├── colinfo.cxx
│   │   ├── colmastr.cxx
│   │   ├── conpt.cxx
│   │   ├── dberror.cxx
│   │   ├── hraccess.cxx
│   │   ├── makefile
│   │   ├── odbvarnt.cxx
│   │   ├── pathcomp.hxx
│   │   ├── pathstor.cxx
│   │   ├── pathstor.hxx
│   │   ├── propdata.cxx
│   │   ├── propdata.hxx
│   │   ├── query.cxx
│   │   ├── regtrans.cxx
│   │   ├── regtrans.hxx
│   │   ├── rowbuf.cxx
│   │   ├── rowcomp.cxx
│   │   ├── rowcomp.hxx
│   │   ├── rowindex.cxx
│   │   ├── rowindex.hxx
│   │   ├── rownotfy.cxx
│   │   ├── rowseek.cxx
│   │   ├── rowset.cxx
│   │   ├── seglist.cxx
│   │   ├── segmru.cxx
│   │   ├── seqexec.cxx
│   │   ├── seqexec.hxx
│   │   ├── seqquery.cxx
│   │   ├── seqquery.hxx
│   │   ├── sglookup.cxx
│   │   ├── sources
│   │   ├── strhash.cxx
│   │   ├── strhash.hxx
│   │   ├── svcproxy.cxx
│   │   ├── tablecol.cxx
│   │   ├── tablecur.cxx
│   │   ├── tabledbg.hxx
│   │   ├── tblalloc.cxx
│   │   ├── tblbuket.cxx
│   │   ├── tblbuket.hxx
│   │   ├── tblrowal.cxx
│   │   ├── tblrowal.hxx
│   │   ├── tblvarnt.cxx
│   │   ├── tblwindo.cxx
│   │   ├── tblwindo.hxx
│   │   ├── tbrowkey.cxx
│   │   ├── tmem.cxx
│   │   ├── tputget.cxx
│   │   ├── tputget.hxx
│   │   ├── varntcmp.hxx
│   │   ├── winsplit.cxx
│   │   ├── winsplit.hxx
│   │   ├── wnotifmg.hxx
│   │   └── wregion.cxx
│   ├── cicat/
│   │   ├── acinotfy.cxx
│   │   ├── acinotfy.hxx
│   │   ├── catarray.cxx
│   │   ├── catreg.cxx
│   │   ├── catreg.hxx
│   │   ├── chash.cxx
│   │   ├── chash.hxx
│   │   ├── cicat.cxx
│   │   ├── cicat.hxx
│   │   ├── cinulcat.cxx
│   │   ├── cinulcat.hxx
│   │   ├── dellog.cxx
│   │   ├── dellog.hxx
│   │   ├── drvnotif.cxx
│   │   ├── filidmap.cxx
│   │   ├── filidmap.hxx
│   │   ├── imprsnat.cxx
│   │   ├── makefile
│   │   ├── notifary.cxx
│   │   ├── notifmgr.cxx
│   │   ├── notifmgr.hxx
│   │   ├── pershash.cxx
│   │   ├── pershash.hxx
│   │   ├── qcat.cxx
│   │   ├── removcat.cxx
│   │   ├── scaninfo.hxx
│   │   ├── scanmgr.cxx
│   │   ├── scanmgr.hxx
│   │   ├── scopetbl.cxx
│   │   ├── scopetbl.hxx
│   │   ├── scpfixup.cxx
│   │   ├── scpfixup.hxx
│   │   ├── signore.cxx
│   │   ├── signore.hxx
│   │   ├── sources
│   │   ├── statmon.cxx
│   │   ├── statmon.hxx
│   │   ├── strings.cxx
│   │   ├── strings.hxx
│   │   ├── update.cxx
│   │   ├── update.hxx
│   │   ├── usnlist.hxx
│   │   ├── usnmgr.cxx
│   │   ├── usnmgr.hxx
│   │   ├── usntree.cxx
│   │   ├── usntree.hxx
│   │   ├── usnvol.cxx
│   │   ├── usnvol.hxx
│   │   ├── vmap.cxx
│   │   ├── vmap.hxx
│   │   ├── volinfo.cxx
│   │   └── volinfo.hxx
│   ├── cidso/
│   │   ├── datasrc.cxx
│   │   ├── datasrc.hxx
│   │   ├── dsocf.cxx
│   │   ├── dsocf.hxx
│   │   ├── makefile
│   │   ├── parsver.cxx
│   │   ├── session.cxx
│   │   ├── session.hxx
│   │   └── sources
│   ├── cifrmcom/
│   │   ├── cifrmcom.hxx
│   │   ├── cisvcfrm.hxx
│   │   ├── enumstr.cxx
│   │   ├── frmutils.cxx
│   │   ├── frmutils.hxx
│   │   ├── fwevent.cxx
│   │   ├── fwevent.hxx
│   │   ├── makefile
│   │   ├── rptcrpt.cxx
│   │   ├── rptcrpt.hxx
│   │   ├── sources
│   │   ├── workman.cxx
│   │   └── workman.hxx
│   ├── cifrmwrk/
│   │   ├── dll/
│   │   │   ├── cifrmres.h
│   │   │   ├── cifrmwrk.def
│   │   │   ├── cifrmwrk.rc
│   │   │   ├── cifwexp.cxx
│   │   │   ├── dllreg.cxx
│   │   │   ├── exports.cxx
│   │   │   ├── fatquery.cxx
│   │   │   ├── fatquery.hxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── secutil.cxx
│   │   │   ├── sources
│   │   │   └── srequest.cxx
│   │   ├── indexing/
│   │   │   ├── cicntrl.cxx
│   │   │   ├── cicntrl.hxx
│   │   │   ├── cicontrl.cxx
│   │   │   ├── cicontrl.hxx
│   │   │   ├── ciframe.cxx
│   │   │   ├── ciframe.hxx
│   │   │   ├── cimanger.cxx
│   │   │   ├── cimanger.hxx
│   │   │   ├── dmnproxy.cxx
│   │   │   ├── dmnslave.cxx
│   │   │   ├── dmnslave.hxx
│   │   │   ├── docname_stub.cxx
│   │   │   ├── identran.cxx
│   │   │   ├── identran.hxx
│   │   │   ├── idxentry.cxx
│   │   │   ├── idxentry.hxx
│   │   │   ├── idxnotif.cxx
│   │   │   ├── idxnotif.hxx
│   │   │   ├── infilter.cxx
│   │   │   ├── infilter.hxx
│   │   │   ├── makefile
│   │   │   ├── notifdoc.cxx
│   │   │   ├── notifdoc.hxx
│   │   │   ├── notprop.cxx
│   │   │   ├── notprop.hxx
│   │   │   ├── pdaemon.hxx
│   │   │   └── sources
│   │   ├── olympus/
│   │   │   ├── dllreg.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── ocifrmwk.def
│   │   │   ├── ocifrmwk.rc
│   │   │   └── sources
│   │   ├── query/
│   │   │   ├── cicur.cxx
│   │   │   ├── cicur.hxx
│   │   │   ├── cqueue.cxx
│   │   │   ├── enumcur.cxx
│   │   │   ├── enumcur.hxx
│   │   │   ├── execute.cxx
│   │   │   ├── gencur.cxx
│   │   │   ├── makefile
│   │   │   ├── normal.cxx
│   │   │   ├── normal.hxx
│   │   │   ├── qiterate.cxx
│   │   │   ├── qoptimiz.cxx
│   │   │   ├── singlcur.cxx
│   │   │   ├── sortrank.cxx
│   │   │   ├── sortrank.hxx
│   │   │   ├── sources
│   │   │   ├── split.cxx
│   │   │   ├── strategy.cxx
│   │   │   ├── strategy.txt
│   │   │   └── timlimit.cxx
│   │   ├── cifrmarc.doc
│   │   ├── cifrmref.doc
│   │   └── dirs
│   ├── cindex/
│   │   ├── abortwid.cxx
│   │   ├── abortwid.hxx
│   │   ├── afwwork.cxx
│   │   ├── afwwork.hxx
│   │   ├── bitstm.cxx
│   │   ├── bitstm.hxx
│   │   ├── changes.cxx
│   │   ├── changes.hxx
│   │   ├── changlog.cxx
│   │   ├── changlog.hxx
│   │   ├── ci.cxx
│   │   ├── ci.hxx
│   │   ├── cibackup.cxx
│   │   ├── cibackup.hxx
│   │   ├── compress.cxx
│   │   ├── compress.hxx
│   │   ├── dindex.hxx
│   │   ├── dirtree.cxx
│   │   ├── doclist.cxx
│   │   ├── dqueue.cxx
│   │   ├── dqueue.hxx
│   │   ├── filtman.cxx
│   │   ├── filtman.hxx
│   │   ├── fltstate.hxx
│   │   ├── flushnot.hxx
│   │   ├── fresh.cxx
│   │   ├── fresh.hxx
│   │   ├── freshcur.cxx
│   │   ├── freshcur.hxx
│   │   ├── freshlog.cxx
│   │   ├── fretable.cxx
│   │   ├── fretest.cxx
│   │   ├── fretest.hxx
│   │   ├── idle.cxx
│   │   ├── idle.hxx
│   │   ├── idxlst.cxx
│   │   ├── idxlst.hxx
│   │   ├── index.cxx
│   │   ├── index.hxx
│   │   ├── indsnap.cxx
│   │   ├── indsnap.hxx
│   │   ├── indxact.cxx
│   │   ├── indxact.hxx
│   │   ├── invcur.cxx
│   │   ├── invcur.hxx
│   │   ├── kcurheap.cxx
│   │   ├── kcurheap.hxx
│   │   ├── kcurstk.cxx
│   │   ├── keyhash.cxx
│   │   ├── keyhash.hxx
│   │   ├── keylist.cxx
│   │   ├── keylist.hxx
│   │   ├── lowres.cxx
│   │   ├── lowres.hxx
│   │   ├── makefile
│   │   ├── mcursor.cxx
│   │   ├── mcursor.hxx
│   │   ├── merge.cxx
│   │   ├── merge.hxx
│   │   ├── mindex.cxx
│   │   ├── mindex.hxx
│   │   ├── mmerglog.cxx
│   │   ├── mmerglog.hxx
│   │   ├── notxact.cxx
│   │   ├── notxact.hxx
│   │   ├── occarray.cxx
│   │   ├── occtable.cxx
│   │   ├── occtable.hxx
│   │   ├── partlst.cxx
│   │   ├── partlst.hxx
│   │   ├── partn.cxx
│   │   ├── partn.hxx
│   │   ├── pcomp.cxx
│   │   ├── pcomp.hxx
│   │   ├── pendcur.cxx
│   │   ├── pendcur.hxx
│   │   ├── physidx.cxx
│   │   ├── physidx.hxx
│   │   ├── pidxtbl.cxx
│   │   ├── pindex.cxx
│   │   ├── pindex.hxx
│   │   ├── pmcomp.cxx
│   │   ├── pmcomp.hxx
│   │   ├── pqueue.cxx
│   │   ├── pqueue.hxx
│   │   ├── prtiflst.cxx
│   │   ├── prtiflst.hxx
│   │   ├── resman.cxx
│   │   ├── resman.hxx
│   │   ├── rmstate.hxx
│   │   ├── rwex.cxx
│   │   ├── set.cxx
│   │   ├── set.hxx
│   │   ├── shrinkff.doc
│   │   ├── sort.cxx
│   │   ├── sort.hxx
│   │   ├── sources
│   │   ├── stat.cxx
│   │   ├── stat.hxx
│   │   ├── unioncur.cxx
│   │   ├── unioncur.hxx
│   │   ├── widarr.cxx
│   │   ├── widarr.hxx
│   │   ├── wlcursor.cxx
│   │   ├── wlcursor.hxx
│   │   ├── wordlist.cxx
│   │   └── wordlist.hxx
│   ├── ciodm/
│   │   ├── atlinc.cxx
│   │   ├── catadm.cxx
│   │   ├── catadm.hxx
│   │   ├── catadm.rgs
│   │   ├── ciodm.cxx
│   │   ├── ciodm.def
│   │   ├── ciodm.doc
│   │   ├── ciodm.rc
│   │   ├── ciodmerr.cxx
│   │   ├── ciodmerr.hxx
│   │   ├── ciodmps.def
│   │   ├── macadmin.cxx
│   │   ├── macadmin.hxx
│   │   ├── macadmin.rgs
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── scopeadm.cxx
│   │   ├── scopeadm.hxx
│   │   ├── scopeadm.rgs
│   │   ├── sources
│   │   ├── stdafx.cxx
│   │   ├── stdafx.h
│   │   └── todo.txt
│   ├── cipwd/
│   │   ├── cipwd.cxx
│   │   ├── cipwd.rc
│   │   ├── makefile
│   │   └── sources
│   ├── cisvc/
│   │   ├── cisvc.cxx
│   │   ├── cisvc.rc
│   │   ├── indexing_service_{15d5ee6f-62ea-44cb-80c5-047a860d73e8}.sld
│   │   ├── makefile
│   │   └── sources
│   ├── common/
│   │   ├── alocdbg.cxx
│   │   ├── assert.cxx
│   │   ├── assert.hxx
│   │   ├── cidllsem.hxx
│   │   ├── ciexcpt.cxx
│   │   ├── crequest.cxx
│   │   ├── dbgmod.cxx
│   │   ├── dbgpoint.hxx
│   │   ├── dprintf.c
│   │   ├── dprintf.h
│   │   ├── falloc.cxx
│   │   ├── falloc.hxx
│   │   ├── fstream.cxx
│   │   ├── makefile
│   │   ├── memory.cxx
│   │   ├── nulock.hxx
│   │   ├── output.c
│   │   ├── printf.c
│   │   ├── printf.h
│   │   ├── snapimg.cxx
│   │   ├── snapimg.hxx
│   │   ├── sources
│   │   ├── sprintf.c
│   │   ├── spy.cxx
│   │   ├── spy.hxx
│   │   ├── streams.cxx
│   │   ├── tracheap.h
│   │   ├── trackva.cxx
│   │   ├── w4io.h
│   │   └── wsprintf.c
│   ├── cursor/
│   │   ├── andcur.cxx
│   │   ├── andcur.hxx
│   │   ├── andncur.cxx
│   │   ├── andncur.hxx
│   │   ├── convert.cxx
│   │   ├── curheap.cxx
│   │   ├── cursor.cxx
│   │   ├── curstk.cxx
│   │   ├── makefile
│   │   ├── orcursor.cxx
│   │   ├── phrcur.cxx
│   │   ├── phrcur.hxx
│   │   ├── proxcur.cxx
│   │   ├── proxcur.hxx
│   │   ├── proxtab.cxx
│   │   ├── sources
│   │   ├── syncur.cxx
│   │   ├── syncur.hxx
│   │   ├── veccurs.cxx
│   │   └── veccurs.hxx
│   ├── daemon/
│   │   ├── cidaemon.cxx
│   │   ├── cidaemon.hxx
│   │   ├── cidaemon.rc
│   │   ├── makefile
│   │   └── sources
│   ├── deflang/
│   │   ├── defbreak.cxx
│   │   ├── lang.cxx
│   │   ├── makefile
│   │   ├── noise.cxx
│   │   ├── noise.dat
│   │   └── sources
│   ├── distrib/
│   │   ├── bmkacc.cxx
│   │   ├── bmkacc.hxx
│   │   ├── disacc.cxx
│   │   ├── disacc.hxx
│   │   ├── disbmk.hxx
│   │   ├── disnotfy.hxx
│   │   ├── disquery.cxx
│   │   ├── disquery.hxx
│   │   ├── distrib.cxx
│   │   ├── distrib.hxx
│   │   ├── makefile
│   │   ├── pcache.cxx
│   │   ├── pcache.hxx
│   │   ├── poscache.cxx
│   │   ├── poscache.hxx
│   │   ├── rowcache.cxx
│   │   ├── rowcache.hxx
│   │   ├── rowcomp.cxx
│   │   ├── rowcomp.hxx
│   │   ├── rowheap.cxx
│   │   ├── rowheap.hxx
│   │   ├── rowman.cxx
│   │   ├── rowman.hxx
│   │   ├── scrlsort.cxx
│   │   ├── scrlsort.hxx
│   │   ├── seqser.cxx
│   │   ├── seqser.hxx
│   │   ├── seqsort.cxx
│   │   ├── seqsort.hxx
│   │   └── sources
│   ├── expander/
│   │   ├── makefile
│   │   ├── qkrep.cxx
│   │   ├── qkrep.hxx
│   │   ├── qparse.cxx
│   │   ├── qsplit.cxx
│   │   └── sources
│   ├── fdriver/
│   │   ├── docsum.cxx
│   │   ├── docsum.hxx
│   │   ├── ebufhdlr.cxx
│   │   ├── ebufhdlr.hxx
│   │   ├── entrybuf.cxx
│   │   ├── fdaemon.cxx
│   │   ├── fdriver.cxx
│   │   ├── fdriver.hxx
│   │   ├── ikrep.cxx
│   │   ├── ikrep.hxx
│   │   ├── makefile
│   │   ├── proc32.cxx
│   │   ├── propfilt.cxx
│   │   ├── propfilt.hxx
│   │   ├── sources
│   │   └── tsource.cxx
│   ├── filters/
│   │   ├── html/
│   │   │   ├── source/
│   │   │   │   ├── anchor.cxx
│   │   │   │   ├── anchor.hxx
│   │   │   │   ├── assert.cxx
│   │   │   │   ├── atlext.h
│   │   │   │   ├── bldver.h
│   │   │   │   ├── bldver.rc
│   │   │   │   ├── charhash.cxx
│   │   │   │   ├── charhash.hxx
│   │   │   │   ├── cidebnot.h
│   │   │   │   ├── clcdetect.hxx
│   │   │   │   ├── codepage.cxx
│   │   │   │   ├── codepage.hxx
│   │   │   │   ├── cpool.h
│   │   │   │   ├── dbgconst.h
│   │   │   │   ├── debug.hxx
│   │   │   │   ├── deferred.cxx
│   │   │   │   ├── deferred.hxx
│   │   │   │   ├── defertag.hxx
│   │   │   │   ├── dynstack.hxx
│   │   │   │   ├── errorlst.rc
│   │   │   │   ├── except.cxx
│   │   │   │   ├── except.hxx
│   │   │   │   ├── feconvrt.cxx
│   │   │   │   ├── feconvrt.hxx
│   │   │   │   ├── filtreg.hxx
│   │   │   │   ├── global.hxx
│   │   │   │   ├── hash.hxx
│   │   │   │   ├── htmlelem.cxx
│   │   │   │   ├── htmlelem.hxx
│   │   │   │   ├── htmlfilt.cxx
│   │   │   │   ├── htmlfilt.hxx
│   │   │   │   ├── htmliflt.cxx
│   │   │   │   ├── htmliflt.hxx
│   │   │   │   ├── htmlscan.cxx
│   │   │   │   ├── htmlscan.hxx
│   │   │   │   ├── ignortag.cxx
│   │   │   │   ├── ignortag.hxx
│   │   │   │   ├── inpstrm.cxx
│   │   │   │   ├── inpstrm.hxx
│   │   │   │   ├── irdebug.h
│   │   │   │   ├── irerror.h
│   │   │   │   ├── islist.h
│   │   │   │   ├── langtag.cxx
│   │   │   │   ├── langtag.hxx
│   │   │   │   ├── lcdetect.hxx
│   │   │   │   ├── lmstr.cxx
│   │   │   │   ├── lmstr.hxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── memthrow.h
│   │   │   │   ├── metatag.cxx
│   │   │   │   ├── metatag.hxx
│   │   │   │   ├── misc.hxx
│   │   │   │   ├── mmbuf.cxx
│   │   │   │   ├── mmistrm.cxx
│   │   │   │   ├── mmistrm.hxx
│   │   │   │   ├── mmscbuf.cxx
│   │   │   │   ├── mmscbuf.hxx
│   │   │   │   ├── mmstrm.cxx
│   │   │   │   ├── mmstrm.hxx
│   │   │   │   ├── namestr.hxx
│   │   │   │   ├── nlhtml.def
│   │   │   │   ├── nlhtml.rc
│   │   │   │   ├── nounkslist.h
│   │   │   │   ├── osv.hxx
│   │   │   │   ├── paramtag.cxx
│   │   │   │   ├── paramtag.hxx
│   │   │   │   ├── pch.cxx
│   │   │   │   ├── pkmguid.hxx
│   │   │   │   ├── pmmstrm.hxx
│   │   │   │   ├── prefilter.cxx
│   │   │   │   ├── prefilter.hxx
│   │   │   │   ├── propspec.cxx
│   │   │   │   ├── propspec.hxx
│   │   │   │   ├── proptag.cxx
│   │   │   │   ├── proptag.hxx
│   │   │   │   ├── regacc32.cxx
│   │   │   │   ├── regacc32.hxx
│   │   │   │   ├── resdll.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── scriptag.cxx
│   │   │   │   ├── scriptag.hxx
│   │   │   │   ├── semcls.h
│   │   │   │   ├── serstrm.cxx
│   │   │   │   ├── serstrm.hxx
│   │   │   │   ├── slnklist.h
│   │   │   │   ├── smart.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── start.cxx
│   │   │   │   ├── start.hxx
│   │   │   │   ├── strcnv.cxx
│   │   │   │   ├── strcnv.h
│   │   │   │   ├── syncrdwr.h
│   │   │   │   ├── tagtbl.cxx
│   │   │   │   ├── tagtbl.hxx
│   │   │   │   ├── textelem.cxx
│   │   │   │   ├── textelem.hxx
│   │   │   │   ├── tgrow.hxx
│   │   │   │   ├── titletag.cxx
│   │   │   │   ├── titletag.hxx
│   │   │   │   ├── tpagepool.h
│   │   │   │   ├── tslklist.h
│   │   │   │   ├── ttracer.hxx
│   │   │   │   ├── w95reg.hxx
│   │   │   │   ├── xmltag.cxx
│   │   │   │   └── xmltag.hxx
│   │   │   ├── build.txt
│   │   │   ├── dirs
│   │   │   └── update.bat
│   │   ├── office/
│   │   │   ├── src/
│   │   │   │   ├── findfast/
│   │   │   │   │   ├── clidrun.cpp
│   │   │   │   │   ├── clidrun.h
│   │   │   │   │   ├── convapi.h
│   │   │   │   │   ├── converr.h
│   │   │   │   │   ├── convtype.h
│   │   │   │   │   ├── dmflterr.h
│   │   │   │   │   ├── dmfltinc.h
│   │   │   │   │   ├── dmiexcel.c
│   │   │   │   │   ├── dmiexcel.h
│   │   │   │   │   ├── dmiexfmt.h
│   │   │   │   │   ├── dmiextch.h
│   │   │   │   │   ├── dmifmtcp.c
│   │   │   │   │   ├── dmifmtcp.h
│   │   │   │   │   ├── dmifmtdb.c
│   │   │   │   │   ├── dmifmtdb.h
│   │   │   │   │   ├── dmifmtdo.c
│   │   │   │   │   ├── dmifmtps.c
│   │   │   │   │   ├── dmifmtv5.c
│   │   │   │   │   ├── dmifstrm.hpp
│   │   │   │   │   ├── dmipp8st.cpp
│   │   │   │   │   ├── dmipp8st.hpp
│   │   │   │   │   ├── dmippst2.c
│   │   │   │   │   ├── dmippst2.h
│   │   │   │   │   ├── dmippstm.cpp
│   │   │   │   │   ├── dmippstm.hpp
│   │   │   │   │   ├── dmirtfst.cpp
│   │   │   │   │   ├── dmirtfst.hpp
│   │   │   │   │   ├── dmitext.c
│   │   │   │   │   ├── dmitext.h
│   │   │   │   │   ├── dmiwd6st.cpp
│   │   │   │   │   ├── dmiwd6st.hpp
│   │   │   │   │   ├── dmiwd8st.cpp
│   │   │   │   │   ├── dmiwd8st.hpp
│   │   │   │   │   ├── dmixfmcp.c
│   │   │   │   │   ├── dmixlate.h
│   │   │   │   │   ├── dmixlcfg.h
│   │   │   │   │   ├── dmixll.h
│   │   │   │   │   ├── dmixlp.h
│   │   │   │   │   ├── dmixlrd.c
│   │   │   │   │   ├── dmixlrec.h
│   │   │   │   │   ├── dmixlst2.c
│   │   │   │   │   ├── dmixlst2.h
│   │   │   │   │   ├── dmixlstm.cpp
│   │   │   │   │   ├── dmixlstm.hpp
│   │   │   │   │   ├── dmixltyp.h
│   │   │   │   │   ├── dmscp.h
│   │   │   │   │   ├── dmubdrst.cpp
│   │   │   │   │   ├── dmubdrst.hpp
│   │   │   │   │   ├── dmubdst2.c
│   │   │   │   │   ├── dmubdst2.h
│   │   │   │   │   ├── dmubfcfg.h
│   │   │   │   │   ├── dmubfile.c
│   │   │   │   │   ├── dmubfile.h
│   │   │   │   │   ├── dmuqstd.h
│   │   │   │   │   ├── dmwindos.c
│   │   │   │   │   ├── dmwindos.h
│   │   │   │   │   ├── dmwinutl.c
│   │   │   │   │   ├── dmwinutl.h
│   │   │   │   │   ├── dmwnaloc.c
│   │   │   │   │   ├── drm.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── oleobjit.cpp
│   │   │   │   │   ├── oleobjit.h
│   │   │   │   │   ├── pp97rdr.cpp
│   │   │   │   │   ├── pp97rdr.h
│   │   │   │   │   └── sources
│   │   │   │   ├── wrapper/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nt.rc
│   │   │   │   │   ├── offfilt.cxx
│   │   │   │   │   ├── offfilt.def
│   │   │   │   │   ├── offfilt.hxx
│   │   │   │   │   ├── offfilt.rc
│   │   │   │   │   ├── offifilt.cxx
│   │   │   │   │   ├── offifilt.hxx
│   │   │   │   │   ├── pch.cxx
│   │   │   │   │   ├── pp97rdr.h
│   │   │   │   │   ├── regacc32.cxx
│   │   │   │   │   ├── regacc32.hxx
│   │   │   │   │   ├── register.cxx
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── shtole32.cxx
│   │   │   │   │   ├── shtole32.hxx
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   └── dirs
│   ├── fsci/
│   │   ├── dll/
│   │   │   ├── ciprop.cxx
│   │   │   ├── ciprop.hxx
│   │   │   ├── defprop.cxx
│   │   │   ├── defprop.hxx
│   │   │   ├── dirstk.cxx
│   │   │   ├── dirstk.hxx
│   │   │   ├── dllreg.cxx
│   │   │   ├── exports.cxx
│   │   │   ├── fatnot.cxx
│   │   │   ├── fnreg.c
│   │   │   ├── fsci.def
│   │   │   ├── fsci.rc
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── metapenm.cxx
│   │   │   ├── metapenm.hxx
│   │   │   ├── objenum.hxx
│   │   │   ├── propret.cxx
│   │   │   ├── propret.hxx
│   │   │   ├── qsession.cxx
│   │   │   ├── scopeenm.cxx
│   │   │   ├── scopeenm.hxx
│   │   │   ├── seccache.cxx
│   │   │   ├── service.cxx
│   │   │   ├── sources
│   │   │   ├── strategy.txt
│   │   │   ├── vrtenum.cxx
│   │   │   └── vrtenum.hxx
│   │   ├── indexing/
│   │   │   ├── cioplock.cxx
│   │   │   ├── cioplock.hxx
│   │   │   ├── cisavtst.cxx
│   │   │   ├── cisavtst.hxx
│   │   │   ├── classf.cxx
│   │   │   ├── classf.hxx
│   │   │   ├── dmnstart.cxx
│   │   │   ├── dmnstart.hxx
│   │   │   ├── docname.cxx
│   │   │   ├── docname.hxx
│   │   │   ├── docstore.cxx
│   │   │   ├── docstore.hxx
│   │   │   ├── dslookup.cxx
│   │   │   ├── dslookup.hxx
│   │   │   ├── filterob.cxx
│   │   │   ├── filterob.hxx
│   │   │   ├── ilangres.cxx
│   │   │   ├── ilangres.hxx
│   │   │   ├── langres.cxx
│   │   │   ├── makefile
│   │   │   ├── notifyev.cxx
│   │   │   ├── notifyev.hxx
│   │   │   ├── opendoc.cxx
│   │   │   ├── opendoc.hxx
│   │   │   ├── sources
│   │   │   ├── statprop.cxx
│   │   │   └── statprop.hxx
│   │   └── dirs
│   ├── h/
│   │   ├── abktize.hxx
│   │   ├── accbase.hxx
│   │   ├── alocdbg.hxx
│   │   ├── bigtable.hxx
│   │   ├── bitarray.hxx
│   │   ├── bitfield.hxx
│   │   ├── bitoff.hxx
│   │   ├── catadmin.hxx
│   │   ├── catalog.hxx
│   │   ├── catarray.hxx
│   │   ├── categ.hxx
│   │   ├── cci.hxx
│   │   ├── ci.h
│   │   ├── ci64.hxx
│   │   ├── cidbprop.hxx
│   │   ├── cidebnot.h
│   │   ├── cidebug.hxx
│   │   ├── cidso.reg
│   │   ├── cievtmsg.mc
│   │   ├── ciexcpt.hxx
│   │   ├── cifailte.hxx
│   │   ├── cifwexp.hxx
│   │   ├── ciguid.hxx
│   │   ├── cimbmgr.hxx
│   │   ├── cintfs.hxx
│   │   ├── ciole.hxx
│   │   ├── circq.hxx
│   │   ├── ciregkey.hxx
│   │   ├── cisecret.hxx
│   │   ├── cisem.hxx
│   │   ├── cistore.hxx
│   │   ├── cisvcex.hxx
│   │   ├── cmdprutl.hxx
│   │   ├── codepage.hxx
│   │   ├── coldesc.hxx
│   │   ├── colinfo.hxx
│   │   ├── compare.hxx
│   │   ├── conpt.hxx
│   │   ├── convert.hxx
│   │   ├── cqueue.hxx
│   │   ├── crequest.hxx
│   │   ├── cudebug.hxx
│   │   ├── curheap.hxx
│   │   ├── cursor.hxx
│   │   ├── curstk.hxx
│   │   ├── dberror.hxx
│   │   ├── dbgproxy.hxx
│   │   ├── dblink.hxx
│   │   ├── dbprpini.hxx
│   │   ├── dbprputl.hxx
│   │   ├── defbreak.hxx
│   │   ├── dirtree.hxx
│   │   ├── dmnproxy.hxx
│   │   ├── doclist.hxx
│   │   ├── drep.hxx
│   │   ├── driveinf.hxx
│   │   ├── drvnotif.hxx
│   │   ├── dynarray.hxx
│   │   ├── dynload.hxx
│   │   ├── dynmpr.hxx
│   │   ├── dynstack.hxx
│   │   ├── dynstrm.hxx
│   │   ├── enforcer.hxx
│   │   ├── entry.hxx
│   │   ├── entrybuf.hxx
│   │   ├── enumstr.hxx
│   │   ├── eventlog.hxx
│   │   ├── execute.hxx
│   │   ├── fa.hxx
│   │   ├── fatnot.hxx
│   │   ├── fdaemon.hxx
│   │   ├── ffenum.hxx
│   │   ├── filtreg.hxx
│   │   ├── fnreg.h
│   │   ├── freshlog.hxx
│   │   ├── fretable.hxx
│   │   ├── fsci.hxx
│   │   ├── fullpath.hxx
│   │   ├── funypath.hxx
│   │   ├── gencur.hxx
│   │   ├── glbconst.hxx
│   │   ├── guidutil.hxx
│   │   ├── heap.hxx
│   │   ├── hraccess.hxx
│   │   ├── idqperf.hxx
│   │   ├── idxids.hxx
│   │   ├── impiunk.hxx
│   │   ├── imprsnat.hxx
│   │   ├── irest.hxx
│   │   ├── isearch.hxx
│   │   ├── isrchcf.hxx
│   │   ├── isreg.hxx
│   │   ├── key.hxx
│   │   ├── keyarray.hxx
│   │   ├── keycur.hxx
│   │   ├── keymak.hxx
│   │   ├── kvec.hxx
│   │   ├── lang.hxx
│   │   ├── langreg.hxx
│   │   ├── langres.hxx
│   │   ├── lcase.hxx
│   │   ├── makefile
│   │   ├── mapper.hxx
│   │   ├── misc.hxx
│   │   ├── mmistrm.hxx
│   │   ├── mmscbuf.hxx
│   │   ├── mmstrm.hxx
│   │   ├── msgexcpt.hxx
│   │   ├── mutex.hxx
│   │   ├── namesem.hxx
│   │   ├── nlimport.h
│   │   ├── nntpprop.hxx
│   │   ├── noexcel.reg
│   │   ├── noise.hxx
│   │   ├── norm.hxx
│   │   ├── notifary.hxx
│   │   ├── nteventc.hxx
│   │   ├── ntopen.hxx
│   │   ├── nullext.reg
│   │   ├── nullfilt.hxx
│   │   ├── nullstem.hxx
│   │   ├── objcur.hxx
│   │   ├── occarray.hxx
│   │   ├── ocursor.hxx
│   │   ├── odbvarnt.hxx
│   │   ├── oldquery.hxx
│   │   ├── oleprop.hxx
│   │   ├── olympus.reg
│   │   ├── orcursor.hxx
│   │   ├── pageman.hxx
│   │   ├── params.hxx
│   │   ├── parse.hxx
│   │   ├── parstree.hxx
│   │   ├── parsver.hxx
│   │   ├── pathpars.hxx
│   │   ├── pdir.hxx
│   │   ├── perfci.h
│   │   ├── perfci.hxx
│   │   ├── perffilt.h
│   │   ├── perfobj.hxx
│   │   ├── perfwci.h
│   │   ├── pfilter.hxx
│   │   ├── phystr.hxx
│   │   ├── pickle.hxx
│   │   ├── pidcvt.hxx
│   │   ├── pidmap.hxx
│   │   ├── pidremap.hxx
│   │   ├── pidtable.hxx
│   │   ├── pidxtbl.hxx
│   │   ├── plang.hxx
│   │   ├── pmalloc.hxx
│   │   ├── pmmstrm.hxx
│   │   ├── prcstob.hxx
│   │   ├── proc32.hxx
│   │   ├── propbase.hxx
│   │   ├── propglob.hxx
│   │   ├── propmap.hxx
│   │   ├── proprst.hxx
│   │   ├── propspec.hxx
│   │   ├── proputl.hxx
│   │   ├── proxymsg.hxx
│   │   ├── psavtrak.hxx
│   │   ├── pstore.hxx
│   │   ├── pvalxpr.hxx
│   │   ├── qcat.hxx
│   │   ├── qiterate.hxx
│   │   ├── qoptimiz.hxx
│   │   ├── qparse.hxx
│   │   ├── qryreg.hxx
│   │   ├── qsession.hxx
│   │   ├── qsplit.hxx
│   │   ├── querble.hxx
│   │   ├── query.hxx
│   │   ├── querydef.hxx
│   │   ├── queryexp.hxx
│   │   ├── rcstrmhd.hxx
│   │   ├── rcstrmit.hxx
│   │   ├── rcsttest.hxx
│   │   ├── rcstxact.hxx
│   │   ├── readwrit.hxx
│   │   ├── recogniz.hxx
│   │   ├── refcount.hxx
│   │   ├── regacc.hxx
│   │   ├── regauto.hxx
│   │   ├── regevent.hxx
│   │   ├── regprop.hxx
│   │   ├── regscp.hxx
│   │   ├── removcat.hxx
│   │   ├── rowbuf.hxx
│   │   ├── rownotfy.hxx
│   │   ├── rowseek.hxx
│   │   ├── rowset.hxx
│   │   ├── rstpick.hxx
│   │   ├── rstprop.hxx
│   │   ├── rwex.hxx
│   │   ├── seccache.hxx
│   │   ├── secutil.hxx
│   │   ├── seglist.hxx
│   │   ├── segmru.hxx
│   │   ├── set.hxx
│   │   ├── sglookup.hxx
│   │   ├── shardbuf.hxx
│   │   ├── shrdnam.hxx
│   │   ├── shtole.hxx
│   │   ├── singlcur.hxx
│   │   ├── sizeser.hxx
│   │   ├── smart.hxx
│   │   ├── smartsvc.hxx
│   │   ├── smatch.hxx
│   │   ├── smem.hxx
│   │   ├── sources
│   │   ├── split.hxx
│   │   ├── spropmap.hxx
│   │   ├── srequest.hxx
│   │   ├── srvprvdr.h
│   │   ├── state.hxx
│   │   ├── stemsink.hxx
│   │   ├── strategy.hxx
│   │   ├── streams.hxx
│   │   ├── strres.hxx
│   │   ├── svccatpx.hxx
│   │   ├── tablecol.hxx
│   │   ├── tablecur.hxx
│   │   ├── tableseg.hxx
│   │   ├── tbag.hxx
│   │   ├── tblalloc.hxx
│   │   ├── tblsink.hxx
│   │   ├── tblvarnt.hxx
│   │   ├── tbrowkey.hxx
│   │   ├── tfilt.hxx
│   │   ├── tgrow.hxx
│   │   ├── thash.hxx
│   │   ├── thrd32.hxx
│   │   ├── timlimit.hxx
│   │   ├── tpriq.hxx
│   │   ├── tsmem.hxx
│   │   ├── tsort.hxx
│   │   ├── tsource.hxx
│   │   ├── tstrhash.hxx
│   │   ├── twidhash.hxx
│   │   ├── txtifilt.hxx
│   │   ├── usninfo.hxx
│   │   ├── vkrep.hxx
│   │   ├── vqdebug.hxx
│   │   ├── waitmult.hxx
│   │   ├── wcurheap.hxx
│   │   ├── widiter.hxx
│   │   ├── widtab.hxx
│   │   ├── worker.hxx
│   │   ├── wregion.hxx
│   │   ├── xact.hxx
│   │   ├── xbuffer.hxx
│   │   ├── xlatchar.hxx
│   │   ├── xlatstat.hxx
│   │   ├── xolemem.hxx
│   │   └── xpr.hxx
│   ├── icommand/
│   │   ├── cmdcreat.cxx
│   │   ├── cmdcreat.hxx
│   │   ├── cmdprutl.cxx
│   │   ├── dbcmdbas.cxx
│   │   ├── dbcmdop.cxx
│   │   ├── dbcolumn.cxx
│   │   ├── dbrstrct.cxx
│   │   ├── dbwrap.cxx
│   │   ├── makefile
│   │   ├── metqspec.cxx
│   │   ├── metqspec.hxx
│   │   ├── parsexpr.cxx
│   │   ├── parstree.cxx
│   │   ├── propbase.cxx
│   │   ├── propinfr.h
│   │   ├── proprst.cxx
│   │   ├── proptbl.hxx
│   │   ├── proputl.cxx
│   │   ├── qryspec.cxx
│   │   ├── qryspec.hxx
│   │   ├── queryunk.cxx
│   │   ├── queryunk.hxx
│   │   ├── sources
│   │   ├── stdqspec.cxx
│   │   ├── stdqspec.hxx
│   │   ├── svcquery.cxx
│   │   ├── svcquery.hxx
│   │   └── vquery.cxx
│   ├── ifilter/
│   │   ├── base.cdf
│   │   ├── builddl.bat
│   │   ├── idx_logo.gif
│   │   ├── ifilter.doc
│   │   ├── ifilter.htm
│   │   ├── ifilttst.doc
│   │   ├── ifilttst.htm
│   │   ├── isfilt.doc
│   │   ├── isfilt.htm
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── readme.txt
│   │   └── sources
│   ├── isearch/
│   │   ├── addprop.cxx
│   │   ├── addprop.hxx
│   │   ├── appcur.cxx
│   │   ├── appcur.hxx
│   │   ├── isearch.cxx
│   │   ├── isrchcf.cxx
│   │   ├── makefile
│   │   ├── mapper.cxx
│   │   ├── recogniz.cxx
│   │   ├── search.cxx
│   │   ├── skrep.cxx
│   │   ├── skrep.hxx
│   │   └── sources
│   ├── kbyacc/
│   │   ├── acknowledgements
│   │   ├── closure.c
│   │   ├── defs.h
│   │   ├── error.c
│   │   ├── kbyacc.rc
│   │   ├── lalr.c
│   │   ├── lr0.c
│   │   ├── main.c
│   │   ├── makefile
│   │   ├── mkpar.c
│   │   ├── new_features
│   │   ├── no_warranty
│   │   ├── notes
│   │   ├── output.c
│   │   ├── reader.c
│   │   ├── readme
│   │   ├── readme.txt
│   │   ├── skeleton.c
│   │   ├── sources
│   │   ├── symtab.c
│   │   ├── verbose.c
│   │   ├── warshall.c
│   │   └── yacc.1
│   ├── keysmith/
│   │   ├── drep.cxx
│   │   ├── keymak.cxx
│   │   ├── makefile
│   │   ├── psource.cxx
│   │   ├── psource.hxx
│   │   ├── sources
│   │   └── stemsink.cxx
│   ├── localize/
│   │   └── japan/
│   │       └── trip-j.bat
│   ├── ntciutil/
│   │   ├── lib/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── borrow.hxx
│   │   ├── cidir.cxx
│   │   ├── cidir.hxx
│   │   ├── cimbmgr.cxx
│   │   ├── circstob.cxx
│   │   ├── circstob.hxx
│   │   ├── cistore.cxx
│   │   ├── dirs
│   │   ├── dynstrm.cxx
│   │   ├── eventlog.cxx
│   │   ├── idxtab.cxx
│   │   ├── idxtab.hxx
│   │   ├── ntopen.cxx
│   │   ├── oleprop.cxx
│   │   ├── params.cxx
│   │   ├── pathpars.cxx
│   │   ├── perfobj.cxx
│   │   ├── phystr.cxx
│   │   ├── pidtable.cxx
│   │   ├── prcstob.cxx
│   │   ├── propbkp.cxx
│   │   ├── propbkp.hxx
│   │   ├── propdesc.hxx
│   │   ├── propiter.cxx
│   │   ├── propiter.hxx
│   │   ├── proplock.hxx
│   │   ├── propmap.cxx
│   │   ├── propobj.hxx
│   │   ├── proprec.cxx
│   │   ├── proprec.hxx
│   │   ├── propstor.cxx
│   │   ├── propstor.hxx
│   │   ├── prpstmgr.cxx
│   │   ├── prpstmgr.hxx
│   │   ├── rcstrmhd.cxx
│   │   ├── rcsttest.cxx
│   │   ├── rcstxact.cxx
│   │   ├── secstore.cxx
│   │   ├── secstore.hxx
│   │   ├── spropmap.cxx
│   │   ├── sysimprs.cxx
│   │   ├── worker.cxx
│   │   ├── wrapiter.cxx
│   │   ├── wrapiter.hxx
│   │   ├── wrapstor.cxx
│   │   ├── wrapstor.hxx
│   │   ├── wsecstor.cxx
│   │   └── wsecstor.hxx
│   ├── nullfilt/
│   │   ├── makefile
│   │   ├── nullfilt.cxx
│   │   └── sources
│   ├── pch/
│   │   ├── empty.cxx
│   │   ├── makefile
│   │   ├── pch.cxx
│   │   └── sources
│   ├── qperf/
│   │   ├── cidata.cxx
│   │   ├── idqperf.cxx
│   │   ├── makefile
│   │   ├── perfci.cxx
│   │   ├── perfci.ini
│   │   ├── perffilt.ini
│   │   ├── perfobj2.cxx
│   │   ├── perfobj2.hxx
│   │   ├── perfwci.ini
│   │   ├── prfutil.cxx
│   │   ├── prfutil.hxx
│   │   └── sources
│   ├── query/
│   │   ├── ci/
│   │   │   ├── catadmin.cxx
│   │   │   ├── cisecret.cxx
│   │   │   ├── isacl.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── query.def
│   │   │   ├── query.rc
│   │   │   └── sources
│   │   ├── lib/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── olympus/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── oquery.def
│   │   │   ├── oquery.rc
│   │   │   ├── sources
│   │   │   └── stub.cxx
│   │   ├── bindexp.cxx
│   │   ├── cidbprop.cxx
│   │   ├── cifailte.cxx
│   │   ├── ciole.cxx
│   │   ├── codepage.cxx
│   │   ├── dbprpini.cxx
│   │   ├── dbprputl.cxx
│   │   ├── dirs
│   │   ├── dllmain.cxx
│   │   ├── dllreg.cxx
│   │   ├── driveinf.cxx
│   │   ├── exports.cxx
│   │   ├── fullpath.cxx
│   │   ├── guidutil.cxx
│   │   ├── isreg.cxx
│   │   ├── key.cxx
│   │   ├── keyarray.cxx
│   │   ├── mmstrm.cxx
│   │   ├── query.org
│   │   ├── regacc.cxx
│   │   ├── shtole.cxx
│   │   ├── strategy.txt
│   │   ├── vkrep.cxx
│   │   └── xact.cxx
│   ├── qutil/
│   │   ├── h/
│   │   │   ├── catstate.hxx
│   │   │   ├── caturl.hxx
│   │   │   ├── cgiesc.hxx
│   │   │   ├── ciplist.hxx
│   │   │   ├── cphash.hxx
│   │   │   ├── cpid.hxx
│   │   │   ├── dbqrslt.hxx
│   │   │   ├── doquery.hxx
│   │   │   ├── fmapio.hxx
│   │   │   ├── gibralt.hxx
│   │   │   ├── hash.hxx
│   │   │   ├── htmlchar.hxx
│   │   │   ├── lgplist.hxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mbutil.hxx
│   │   │   ├── monquery.h
│   │   │   ├── parser.hxx
│   │   │   ├── plist.hxx
│   │   │   ├── pvarset.hxx
│   │   │   ├── qcanon.hxx
│   │   │   ├── qlibutil.hxx
│   │   │   ├── qmemdes.hxx
│   │   │   ├── qmemser.hxx
│   │   │   ├── qutildbg.hxx
│   │   │   ├── scanner.hxx
│   │   │   ├── sources
│   │   │   ├── string.hxx
│   │   │   ├── strrest.hxx
│   │   │   ├── strsort.hxx
│   │   │   ├── wcstoi64.hxx
│   │   │   └── weblcid.hxx
│   │   ├── qresult/
│   │   │   ├── dbqrslt.cxx
│   │   │   ├── makefile
│   │   │   ├── qmemdes.cxx
│   │   │   ├── qmemser.cxx
│   │   │   ├── qresult.cxx
│   │   │   ├── qresult.hxx
│   │   │   ├── sizeser.cxx
│   │   │   └── sources
│   │   ├── querylib/
│   │   │   ├── bnf.txt
│   │   │   ├── catstate.cxx
│   │   │   ├── caturl.cxx
│   │   │   ├── cgiesc.cxx
│   │   │   ├── cphash.cxx
│   │   │   ├── cpid.cxx
│   │   │   ├── doquery.cxx
│   │   │   ├── fmapio.cxx
│   │   │   ├── gibralt.cxx
│   │   │   ├── htmlchar.cxx
│   │   │   ├── lgplist.cxx
│   │   │   ├── makefile
│   │   │   ├── mbutil.cxx
│   │   │   ├── monarch.cxx
│   │   │   ├── parser.cxx
│   │   │   ├── pch.cxx
│   │   │   ├── plist.cxx
│   │   │   ├── qcanon.cxx
│   │   │   ├── scanner.cxx
│   │   │   ├── sources
│   │   │   ├── strgroup.cxx
│   │   │   ├── string.cxx
│   │   │   ├── strrest.cxx
│   │   │   ├── strsort.cxx
│   │   │   ├── tplist.cxx
│   │   │   ├── util.cxx
│   │   │   ├── wcstoi64.cxx
│   │   │   └── weblcid.cxx
│   │   ├── triplish/
│   │   │   ├── flexcpp.h
│   │   │   ├── flexcpp.skl
│   │   │   ├── lex.cxx
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── parsepl.h
│   │   │   ├── parser.h
│   │   │   ├── parser.l
│   │   │   ├── parser.y
│   │   │   ├── queries.bat
│   │   │   ├── queries.in
│   │   │   ├── queries.out
│   │   │   ├── sources
│   │   │   ├── trparse.cxx
│   │   │   ├── yybase.cxx
│   │   │   └── yybase.hxx
│   │   └── dirs
│   ├── redist/
│   │   └── h/
│   │       └── iisext.h
│   ├── restrict/
│   │   ├── coldesc.cxx
│   │   ├── debtrace.hxx
│   │   ├── irest.cxx
│   │   ├── makefile
│   │   ├── memdeser.cxx
│   │   ├── memser.cxx
│   │   ├── norm.cxx
│   │   ├── pickle.cxx
│   │   ├── pidcvt.cxx
│   │   ├── pidmap.cxx
│   │   ├── pidremap.cxx
│   │   ├── restrict.cxx
│   │   ├── serover.hxx
│   │   ├── sizeser.cxx
│   │   ├── sources
│   │   ├── stgvar.cxx
│   │   ├── stgvara.cxx
│   │   └── stgvarb.cxx
│   ├── sdk/
│   │   ├── advquery/
│   │   │   ├── advquery.cxx
│   │   │   ├── disptree.cxx
│   │   │   ├── makefile
│   │   │   └── readme.txt
│   │   ├── chgstate/
│   │   │   ├── chgstate.cxx
│   │   │   ├── makefile
│   │   │   └── readme.txt
│   │   ├── dhtml/
│   │   │   ├── cidhtml.htm
│   │   │   ├── ixqlang.htm
│   │   │   └── readme.txt
│   │   ├── doc/
│   │   │   ├── ch01pr.doc
│   │   │   ├── cmdtre.doc
│   │   │   └── ntquery.doc
│   │   ├── filttst/
│   │   │   ├── i386/
│   │   │   │   ├── ifilttst.exe
│   │   │   │   └── ifilttst.ini
│   │   │   └── ifilttst.doc
│   │   ├── genlib/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── ntquery.def
│   │   │   └── sources
│   │   ├── htmlprop/
│   │   │   ├── dog1.htm
│   │   │   ├── dog2.htm
│   │   │   ├── dog3.htm
│   │   │   ├── filtreg.hxx
│   │   │   ├── htmlprop.cxx
│   │   │   ├── htmlprop.def
│   │   │   ├── htmlprop.hxx
│   │   │   ├── htmlprop.ini
│   │   │   ├── makefile
│   │   │   ├── query.asp
│   │   │   ├── query.htx
│   │   │   ├── query.idq
│   │   │   └── readme.txt
│   │   ├── ifilter/
│   │   │   ├── anchor.cxx
│   │   │   ├── anchor.hxx
│   │   │   ├── assert.cxx
│   │   │   ├── bag.cxx
│   │   │   ├── bag.hxx
│   │   │   ├── charhash.cxx
│   │   │   ├── charhash.hxx
│   │   │   ├── codepage.cxx
│   │   │   ├── codepage.hxx
│   │   │   ├── debug.hxx
│   │   │   ├── except.cxx
│   │   │   ├── except.hxx
│   │   │   ├── filter.reg
│   │   │   ├── filtreg.hxx
│   │   │   ├── global.hxx
│   │   │   ├── htmlelem.cxx
│   │   │   ├── htmlelem.hxx
│   │   │   ├── htmlfilt.cxx
│   │   │   ├── htmlfilt.def
│   │   │   ├── htmlfilt.hxx
│   │   │   ├── htmlfilt.rc
│   │   │   ├── htmlguid.cxx
│   │   │   ├── htmlguid.hxx
│   │   │   ├── htmliflt.cxx
│   │   │   ├── htmliflt.hxx
│   │   │   ├── htmlscan.cxx
│   │   │   ├── htmlscan.hxx
│   │   │   ├── imagetag.cxx
│   │   │   ├── imagetag.hxx
│   │   │   ├── inpstrm.cxx
│   │   │   ├── inpstrm.hxx
│   │   │   ├── inputtag.cxx
│   │   │   ├── inputtag.hxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── metatag.cxx
│   │   │   ├── metatag.hxx
│   │   │   ├── mmbuf.cxx
│   │   │   ├── mmscbuf.cxx
│   │   │   ├── mmscbuf.hxx
│   │   │   ├── mmstrm.cxx
│   │   │   ├── mmstrm.hxx
│   │   │   ├── osv.hxx
│   │   │   ├── pch.cxx
│   │   │   ├── pmmstrm.hxx
│   │   │   ├── propspec.cxx
│   │   │   ├── propspec.hxx
│   │   │   ├── proptag.cxx
│   │   │   ├── proptag.hxx
│   │   │   ├── readme.txt
│   │   │   ├── regacc32.cxx
│   │   │   ├── regacc32.hxx
│   │   │   ├── register.cxx
│   │   │   ├── scriptag.cxx
│   │   │   ├── scriptag.hxx
│   │   │   ├── serstrm.cxx
│   │   │   ├── serstrm.hxx
│   │   │   ├── start.cxx
│   │   │   ├── start.hxx
│   │   │   ├── textelem.cxx
│   │   │   ├── textelem.hxx
│   │   │   ├── titletag.cxx
│   │   │   ├── titletag.hxx
│   │   │   └── win32.mak
│   │   ├── iisadmin/
│   │   │   ├── admin.htm
│   │   │   ├── install.bat
│   │   │   ├── is2admin.css
│   │   │   ├── is2logo.gif
│   │   │   ├── is2side.gif
│   │   │   ├── merge.ida
│   │   │   ├── navbara.htm
│   │   │   ├── readme.txt
│   │   │   ├── scan.htx
│   │   │   ├── scan.ida
│   │   │   ├── scan.idq
│   │   │   ├── state.htx
│   │   │   ├── state.ida
│   │   │   ├── unfilt.htx
│   │   │   └── unfilt.idq
│   │   ├── iissearch/
│   │   │   ├── adovbs.inc
│   │   │   ├── advquery.asp
│   │   │   ├── advsqlq.asp
│   │   │   ├── default.htm
│   │   │   ├── deferror.htx
│   │   │   ├── fastq.htm
│   │   │   ├── fastq.htx
│   │   │   ├── fastq.idq
│   │   │   ├── hilight.gif
│   │   │   ├── htxerror.htx
│   │   │   ├── idqerror.htx
│   │   │   ├── ie.gif
│   │   │   ├── install.bat
│   │   │   ├── is2bkgnd.gif
│   │   │   ├── is2foot.inc
│   │   │   ├── is2logo.gif
│   │   │   ├── is2style.css
│   │   │   ├── ixqlang.htm
│   │   │   ├── ixtiphlp.htm
│   │   │   ├── ixtipsql.htm
│   │   │   ├── navbar.htm
│   │   │   ├── qfullhit.htw
│   │   │   ├── qsumrhit.htw
│   │   │   ├── query.asp
│   │   │   ├── query.htm
│   │   │   ├── query.htx
│   │   │   ├── query.idq
│   │   │   ├── rankbtn1.gif
│   │   │   ├── rankbtn2.gif
│   │   │   ├── rankbtn3.gif
│   │   │   ├── rankbtn4.gif
│   │   │   ├── rankbtn5.gif
│   │   │   ├── readme.txt
│   │   │   ├── reserror.htx
│   │   │   ├── sqlqhit.asp
│   │   │   ├── sqlqhit.htm
│   │   │   └── win2k.gif
│   │   ├── qsample/
│   │   │   ├── disptree.cxx
│   │   │   ├── makefile
│   │   │   ├── qsample.cxx
│   │   │   ├── qsample.hxx
│   │   │   ├── qsample.rc
│   │   │   └── readme.txt
│   │   ├── smpfilt/
│   │   │   ├── filtreg.hxx
│   │   │   ├── ifilttst.ini
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   ├── smpfilt.cxx
│   │   │   ├── smpfilt.def
│   │   │   ├── smpfilt.dsp
│   │   │   ├── smpfilt.dsw
│   │   │   ├── smpfilt.hxx
│   │   │   └── test.smp
│   │   ├── squery/
│   │   │   ├── jsquery.js
│   │   │   ├── qsample.vbs
│   │   │   ├── readme.txt
│   │   │   └── vbsquery.vbs
│   │   ├── vb/
│   │   │   ├── dirbrowse.frm
│   │   │   ├── readme.txt
│   │   │   ├── vbquery.frm
│   │   │   ├── vbquery.frx
│   │   │   ├── vbquery.vbp
│   │   │   └── vbquery.vbw
│   │   ├── vbadmin/
│   │   │   ├── addcat.frm
│   │   │   ├── admscope.frm
│   │   │   ├── catadmin.frm
│   │   │   ├── isadmin.frm
│   │   │   ├── isadmin.frx
│   │   │   ├── isadmin.log
│   │   │   ├── readme.txt
│   │   │   ├── scpinfo.frm
│   │   │   ├── vbadmin.vbp
│   │   │   └── vbadmin.vbw
│   │   ├── vjquery/
│   │   │   ├── query.java
│   │   │   ├── readme.txt
│   │   │   ├── vjquery.java
│   │   │   ├── vjquery.sln
│   │   │   ├── vjquery.suo
│   │   │   └── vjquery.vjp
│   │   └── dirs
│   ├── setupqry/
│   │   ├── addperf.reg
│   │   ├── catcnfg.cxx
│   │   ├── catcnfg.hxx
│   │   ├── cimbmgr_stub.cxx
│   │   ├── cnfgreg.hxx
│   │   ├── isadmin.url
│   │   ├── isban_s.bmp
│   │   ├── isban_w.bmp
│   │   ├── isdebug.hxx
│   │   ├── isdoc.url
│   │   ├── isdrv.inf
│   │   ├── isdrv3.inf
│   │   ├── isdrv3nt.inf
│   │   ├── isnt.bat
│   │   ├── isquery.url
│   │   ├── isreadme.url
│   │   ├── isreg_stub.cxx
│   │   ├── makefile
│   │   ├── pch.cxx
│   │   ├── readme.htm
│   │   ├── res.h
│   │   ├── setupis.bat
│   │   ├── setupqry.cxx
│   │   ├── setupqry.def
│   │   ├── setupqry.hxx
│   │   ├── setupqry.inf
│   │   ├── setupqry.rc
│   │   ├── shlink.cxx
│   │   ├── sources
│   │   └── tcatcnfg.cxx
│   ├── sqltext/
│   │   ├── autobloc.h
│   │   ├── bison.cpp
│   │   ├── colname.cpp
│   │   ├── colname.h
│   │   ├── flexcpp.h
│   │   ├── flexcpp.skl
│   │   ├── headers.cpp
│   │   ├── iparser.cpp
│   │   ├── iparser.h
│   │   ├── iparsess.cpp
│   │   ├── iparsess.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── ms-sql.l
│   │   ├── ms-sql.y
│   │   ├── msidxtr.h
│   │   ├── mssql.h
│   │   ├── mssqllex.cpp
│   │   ├── mssqltab.cpp
│   │   ├── mssqltab.h
│   │   ├── parserr.mc
│   │   ├── ptprops.cpp
│   │   ├── ptprops.h
│   │   ├── sources
│   │   ├── treeutil.cpp
│   │   ├── treeutil.h
│   │   ├── yybase.cxx
│   │   ├── yybase.hxx
│   │   └── yypars.hpp
│   ├── tdbv1/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tdbv1.cxx
│   │   └── tdbv1.rc
│   ├── tokens/
│   │   ├── brazil/
│   │   │   ├── idq.dl_
│   │   │   └── query.dl_
│   │   ├── dutch/
│   │   │   ├── idq.dl_
│   │   │   └── query.dl_
│   │   ├── french/
│   │   │   ├── idq.dl_
│   │   │   └── query.dl_
│   │   ├── german/
│   │   │   ├── idq.dl_
│   │   │   └── query.dl_
│   │   ├── japanese/
│   │   │   ├── idq.dl_
│   │   │   └── query.dl_
│   │   ├── spanish/
│   │   │   ├── idq.dl_
│   │   │   └── query.dl_
│   │   ├── swedish/
│   │   │   ├── idq.dl_
│   │   │   └── query.dl_
│   │   └── global.bat
│   ├── txtfilt/
│   │   ├── classid.hxx
│   │   ├── exports.cxx
│   │   ├── makefile
│   │   ├── mmistrm.cxx
│   │   ├── mmscbuf.cxx
│   │   ├── sources
│   │   ├── tfilt.cxx
│   │   └── txtifilt.cxx
│   ├── web/
│   │   ├── dll/
│   │   │   ├── errormsg.cxx
│   │   │   ├── errormsg.hxx
│   │   │   ├── express.cxx
│   │   │   ├── express.hxx
│   │   │   ├── gibdebug.hxx
│   │   │   ├── htx.cxx
│   │   │   ├── htx.hxx
│   │   │   ├── htxexcpt.hxx
│   │   │   ├── ida.cxx
│   │   │   ├── ida.hxx
│   │   │   ├── idq.cxx
│   │   │   ├── idq.def
│   │   │   ├── idq.hxx
│   │   │   ├── idq.rc
│   │   │   ├── idqexcpt.hxx
│   │   │   ├── idqmsg.mc
│   │   │   ├── idqreg.cxx
│   │   │   ├── idqreg.hxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── outfmt.cxx
│   │   │   ├── outfmt.hxx
│   │   │   ├── param.cxx
│   │   │   ├── param.hxx
│   │   │   ├── pch.cxx
│   │   │   ├── pdbexcpt.hxx
│   │   │   ├── secident.hxx
│   │   │   ├── sources
│   │   │   ├── tokstr.cxx
│   │   │   ├── tokstr.hxx
│   │   │   ├── variable.cxx
│   │   │   ├── variable.hxx
│   │   │   ├── varutil.cxx
│   │   │   ├── varutil.hxx
│   │   │   ├── weblang.cxx
│   │   │   ├── weblang.hxx
│   │   │   ├── wqcache.cxx
│   │   │   ├── wqcache.hxx
│   │   │   ├── wqitem.cxx
│   │   │   ├── wqitem.hxx
│   │   │   ├── wqiter.cxx
│   │   │   ├── wqiter.hxx
│   │   │   ├── wqlocale.cxx
│   │   │   ├── wqlocale.hxx
│   │   │   ├── wqpend.hxx
│   │   │   ├── xtow.cxx
│   │   │   └── xtow.hxx
│   │   ├── html/
│   │   │   ├── forms/
│   │   │   │   ├── 32x_book.jpg
│   │   │   │   ├── 64x_book.jpg
│   │   │   │   ├── admin.htm
│   │   │   │   ├── author.htm
│   │   │   │   ├── bestwith.gif
│   │   │   │   ├── book08.jpg
│   │   │   │   ├── disclaim.htm
│   │   │   │   ├── filesize.htm
│   │   │   │   ├── filetime.htm
│   │   │   │   ├── home.gif
│   │   │   │   ├── makefile
│   │   │   │   ├── powrbybo.gif
│   │   │   │   ├── qhitlogo.gif
│   │   │   │   ├── qhitspat.gif
│   │   │   │   ├── qrylang.htm
│   │   │   │   ├── query.htm
│   │   │   │   ├── queryhit.htm
│   │   │   │   └── sources
│   │   │   ├── help/
│   │   │   │   ├── active2.gif
│   │   │   │   ├── active6.gif
│   │   │   │   ├── active6a.gif
│   │   │   │   ├── active7.gif
│   │   │   │   ├── adminhlp.htm
│   │   │   │   ├── backgrd.gif
│   │   │   │   ├── bullet.gif
│   │   │   │   ├── cathlp.htm
│   │   │   │   ├── default.htm
│   │   │   │   ├── errhandl.htm
│   │   │   │   ├── errorhlp.htm
│   │   │   │   ├── faq.htm
│   │   │   │   ├── filtrhlp.htm
│   │   │   │   ├── front.htm
│   │   │   │   ├── glossary.htm
│   │   │   │   ├── htxhelp.htm
│   │   │   │   ├── idq-vars.htm
│   │   │   │   ├── idqhelp.htm
│   │   │   │   ├── idx_logo.gif
│   │   │   │   ├── indexhlp.htm
│   │   │   │   ├── install.htm
│   │   │   │   ├── intro.htm
│   │   │   │   ├── license.htm
│   │   │   │   ├── makefile
│   │   │   │   ├── next.gif
│   │   │   │   ├── onepix.gif
│   │   │   │   ├── powered.gif
│   │   │   │   ├── previous.gif
│   │   │   │   ├── qrylang.htm
│   │   │   │   ├── queryhlp.htm
│   │   │   │   ├── reghelp.htm
│   │   │   │   ├── scanhlp.htm
│   │   │   │   ├── sechelp.htm
│   │   │   │   ├── sources
│   │   │   │   ├── tipshelp.htm
│   │   │   │   ├── toc.gif
│   │   │   │   ├── up.gif
│   │   │   │   ├── up_end.gif
│   │   │   │   ├── webhits.htm
│   │   │   │   └── xag_e19.gif
│   │   │   ├── isadmin/
│   │   │   │   ├── admin.htm
│   │   │   │   ├── install.bat
│   │   │   │   ├── is2admin.css
│   │   │   │   ├── is2logo.gif
│   │   │   │   ├── is2side.gif
│   │   │   │   ├── makefile
│   │   │   │   ├── merge.ida
│   │   │   │   ├── navbara.htm
│   │   │   │   ├── scan.htx
│   │   │   │   ├── scan.ida
│   │   │   │   ├── scan.idq
│   │   │   │   ├── sources
│   │   │   │   ├── state.htx
│   │   │   │   ├── state.ida
│   │   │   │   ├── unfilt.htx
│   │   │   │   └── unfilt.idq
│   │   │   ├── issample/
│   │   │   │   ├── adovbs.inc
│   │   │   │   ├── advquery.asp
│   │   │   │   ├── advsqlq.asp
│   │   │   │   ├── default.htm
│   │   │   │   ├── deferror.htx
│   │   │   │   ├── fastq.htm
│   │   │   │   ├── fastq.htx
│   │   │   │   ├── fastq.idq
│   │   │   │   ├── hilight.gif
│   │   │   │   ├── htxerror.htx
│   │   │   │   ├── idqerror.htx
│   │   │   │   ├── ie.gif
│   │   │   │   ├── install.bat
│   │   │   │   ├── is2bkgnd.gif
│   │   │   │   ├── is2foot.inc
│   │   │   │   ├── is2logo.gif
│   │   │   │   ├── is2style.css
│   │   │   │   ├── ixqlang.htm
│   │   │   │   ├── ixtiphlp.htm
│   │   │   │   ├── ixtipsql.htm
│   │   │   │   ├── makefile
│   │   │   │   ├── navbar.htm
│   │   │   │   ├── qfullhit.htw
│   │   │   │   ├── qsumrhit.htw
│   │   │   │   ├── query.asp
│   │   │   │   ├── query.htm
│   │   │   │   ├── query.htx
│   │   │   │   ├── query.idq
│   │   │   │   ├── rankbtn1.gif
│   │   │   │   ├── rankbtn2.gif
│   │   │   │   ├── rankbtn3.gif
│   │   │   │   ├── rankbtn4.gif
│   │   │   │   ├── rankbtn5.gif
│   │   │   │   ├── reserror.htx
│   │   │   │   ├── sources
│   │   │   │   ├── sqlqhit.asp
│   │   │   │   ├── sqlqhit.htm
│   │   │   │   └── win2k.gif
│   │   │   ├── newsvr/
│   │   │   │   ├── admin.htx
│   │   │   │   ├── admin.idq
│   │   │   │   ├── base.cdf
│   │   │   │   ├── builddl.bat
│   │   │   │   ├── isnquery.url
│   │   │   │   ├── isnread.txt
│   │   │   │   ├── isnread.url
│   │   │   │   ├── license.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── news1.htm
│   │   │   │   ├── news1.htw
│   │   │   │   ├── news1.htx
│   │   │   │   ├── news1.idq
│   │   │   │   ├── news2.htm
│   │   │   │   ├── news2.htw
│   │   │   │   ├── news2.htx
│   │   │   │   ├── news2.idq
│   │   │   │   ├── newsall.cmd
│   │   │   │   ├── newsall.inf
│   │   │   │   ├── readme.txt
│   │   │   │   └── sources
│   │   │   ├── scripts/
│   │   │   │   ├── admin.htx
│   │   │   │   ├── admin.ida
│   │   │   │   ├── admin.idq
│   │   │   │   ├── author.idq
│   │   │   │   ├── deferror.htx
│   │   │   │   ├── detail1.htx
│   │   │   │   ├── detail2.htx
│   │   │   │   ├── detail3.htx
│   │   │   │   ├── detail4.htx
│   │   │   │   ├── filesize.idq
│   │   │   │   ├── filetime.idq
│   │   │   │   ├── format1.htx
│   │   │   │   ├── format2.htx
│   │   │   │   ├── format3.htx
│   │   │   │   ├── format4.htx
│   │   │   │   ├── head.htx
│   │   │   │   ├── hidden.htx
│   │   │   │   ├── hquery.htw
│   │   │   │   ├── hquery.htx
│   │   │   │   ├── hquery.idq
│   │   │   │   ├── htxerror.htx
│   │   │   │   ├── idqerror.htx
│   │   │   │   ├── makefile
│   │   │   │   ├── merge.ida
│   │   │   │   ├── next.htx
│   │   │   │   ├── offprop.htx
│   │   │   │   ├── offprop.idq
│   │   │   │   ├── prev.htx
│   │   │   │   ├── props.htx
│   │   │   │   ├── props.ida
│   │   │   │   ├── props.idq
│   │   │   │   ├── qfullhit.htw
│   │   │   │   ├── qrybody1.inc
│   │   │   │   ├── qrybody2.inc
│   │   │   │   ├── qrybody3.inc
│   │   │   │   ├── qryhead1.inc
│   │   │   │   ├── qryhead2.inc
│   │   │   │   ├── qryhead3.inc
│   │   │   │   ├── qrytail1.inc
│   │   │   │   ├── qrytail2.inc
│   │   │   │   ├── qrytail3.inc
│   │   │   │   ├── qsumrhit.htw
│   │   │   │   ├── query.asp
│   │   │   │   ├── query.htx
│   │   │   │   ├── query.idq
│   │   │   │   ├── queryhit.htx
│   │   │   │   ├── queryhit.idq
│   │   │   │   ├── reserror.htx
│   │   │   │   ├── scan.htx
│   │   │   │   ├── scan.ida
│   │   │   │   ├── scan.idq
│   │   │   │   ├── sformat1.htx
│   │   │   │   ├── sformat2.htx
│   │   │   │   ├── sformat3.htx
│   │   │   │   ├── sformat4.htx
│   │   │   │   ├── shead.htx
│   │   │   │   ├── simple.idq
│   │   │   │   ├── snext.htx
│   │   │   │   ├── sources
│   │   │   │   ├── stail.htx
│   │   │   │   ├── state.htx
│   │   │   │   ├── state.ida
│   │   │   │   ├── tail.htx
│   │   │   │   ├── unfilt.htx
│   │   │   │   └── unfilt.idq
│   │   │   ├── dirs
│   │   │   └── isplfl.txt
│   │   ├── ixsso/
│   │   │   ├── asp/
│   │   │   │   └── asptlb.h
│   │   │   ├── ci/
│   │   │   │   ├── ixsso.def
│   │   │   │   ├── ixsso.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── olympus/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── oixsso.def
│   │   │   │   ├── oixsso.rc
│   │   │   │   └── sources
│   │   │   ├── utest/
│   │   │   │   ├── code.asp
│   │   │   │   ├── default.htm
│   │   │   │   ├── defcol.vbs
│   │   │   │   ├── ixstst0.asp
│   │   │   │   ├── ixstst1.asp
│   │   │   │   ├── ixstst10.asp
│   │   │   │   ├── ixstst12.vbs
│   │   │   │   ├── ixstst2.asp
│   │   │   │   ├── ixstst3.asp
│   │   │   │   ├── ixstst4.asp
│   │   │   │   ├── ixstst5.asp
│   │   │   │   ├── ixstst9.vbs
│   │   │   │   ├── prolog.inc
│   │   │   │   ├── qrybody1.inc
│   │   │   │   ├── qrybody2.inc
│   │   │   │   ├── qrybody3.inc
│   │   │   │   ├── qryhead1.inc
│   │   │   │   ├── qryhead2.inc
│   │   │   │   ├── qryhead3.inc
│   │   │   │   ├── qrytail1.inc
│   │   │   │   ├── qrytail2.inc
│   │   │   │   ├── qrytail3.inc
│   │   │   │   ├── query.asp
│   │   │   │   ├── regr.vbs
│   │   │   │   ├── showqry1.inc
│   │   │   │   ├── showqry2.inc
│   │   │   │   ├── sqlqhit.vbs
│   │   │   │   └── srcform.inc
│   │   │   ├── dirs
│   │   │   ├── indexsso.doc
│   │   │   ├── ixserror.cxx
│   │   │   ├── ixserror.hxx
│   │   │   ├── ixsexcpt.hxx
│   │   │   ├── ixsinfo.cxx
│   │   │   ├── ixsinfo.hxx
│   │   │   ├── ixsquery.cxx
│   │   │   ├── ixsso.cxx
│   │   │   ├── ixsso.hxx
│   │   │   ├── ixsso.odl
│   │   │   ├── ixsso.org
│   │   │   ├── ixsso1.reg
│   │   │   ├── ixssocf.cxx
│   │   │   ├── ixssomsg.mc
│   │   │   ├── ixsutil.cxx
│   │   │   ├── ixsutil.hxx
│   │   │   ├── pch.cxx
│   │   │   ├── regutil.cxx
│   │   │   ├── regutil.h
│   │   │   ├── ssodebug.hxx
│   │   │   └── stdcf.hxx
│   │   └── dirs
│   ├── xpr/
│   │   ├── compare.cxx
│   │   ├── fa.cxx
│   │   ├── makefile
│   │   ├── nodexpr.cxx
│   │   ├── notxpr.cxx
│   │   ├── notxpr.hxx
│   │   ├── parse.cxx
│   │   ├── prelxpr.cxx
│   │   ├── pvalxpr.cxx
│   │   ├── sources
│   │   ├── state.cxx
│   │   ├── stateset.cxx
│   │   ├── stateset.hxx
│   │   ├── xlatchar.cxx
│   │   ├── xlatstat.cxx
│   │   └── xpr.cxx
│   ├── buildenv.txt
│   ├── coding.doc
│   ├── dirs
│   └── user.mk
├── dirs
└── project.mk
```
