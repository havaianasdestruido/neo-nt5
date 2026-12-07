# ds/

This tree spans Active Directory, DNS/name resolution, authentication/policy/crypto, domain/network APIs, and supporting databases. Kernel access enforcement remains in [`base/ntos/se`](../../base/ntos/se); MMC/administration is largely under [`admin/`](admin.md). Build order: [`ds/dirs`](../../ds/dirs). Browse [all nested DS directories](../catalog/ds.md).

For the detailed component guide, see [agents/components/ds.md](../agents/components/ds.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
ds/
├── adsi/
│   ├── dbgexts/
│   │   ├── argexts.def
│   │   ├── argexts.prf
│   │   ├── dbgarg.c
│   │   ├── dbginit.c
│   │   ├── dbglocal.h
│   │   ├── dbgmain.c
│   │   ├── dbgmem.c
│   │   ├── dbgsec.c
│   │   ├── dbgutil.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── sources
│   │   ├── symhelp.c
│   │   └── symhelp.h
│   ├── deldsm/
│   │   ├── main.cpp
│   │   ├── main.h
│   │   ├── makefile
│   │   ├── sources
│   │   └── version.rc
│   ├── docs/
│   │   ├── adsexsyn.doc
│   │   ├── adsname.doc
│   │   ├── adspath.doc
│   │   ├── adspath.txt
│   │   ├── error.doc
│   │   ├── getobj.doc
│   │   ├── ldaperr.doc
│   │   ├── ldapsrch.doc
│   │   ├── ndsexsyn.doc
│   │   ├── new.doc
│   │   ├── sql2ldap.doc
│   │   └── sqlsyntax.txt
│   ├── drt/
│   │   ├── adscmd/
│   │   │   ├── adscmd.rc
│   │   │   ├── defcont.cxx
│   │   │   ├── dispdef.hxx
│   │   │   ├── disptabl.cxx
│   │   │   ├── disptabl.hxx
│   │   │   ├── dump.cxx
│   │   │   ├── enum.cxx
│   │   │   ├── get.cxx
│   │   │   ├── group.cxx
│   │   │   ├── macro.hxx
│   │   │   ├── main.cxx
│   │   │   ├── main.hxx
│   │   │   ├── makefile
│   │   │   ├── proputil.cxx
│   │   │   ├── proputil.hxx
│   │   │   ├── sconv.cxx
│   │   │   ├── sconv.hxx
│   │   │   ├── session.cxx
│   │   │   ├── share.cxx
│   │   │   ├── sources
│   │   │   ├── sources.50
│   │   │   ├── user.cxx
│   │   │   ├── varconv.cxx
│   │   │   └── varconv.hxx
│   │   ├── adsqry/
│   │   │   ├── adsqry.rc
│   │   │   ├── adstst.bat
│   │   │   ├── main.cxx
│   │   │   ├── main.hxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── sources.50
│   │   │   └── util.cxx
│   │   ├── csearch/
│   │   │   ├── csearch.rc
│   │   │   ├── main.cxx
│   │   │   ├── main.hxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── util.cxx
│   │   ├── drtutils/
│   │   │   ├── makefile
│   │   │   ├── sconv.cxx
│   │   │   ├── sconv.hxx
│   │   │   └── sources
│   │   ├── dsschema/
│   │   │   ├── dsschema.rc
│   │   │   ├── main.cxx
│   │   │   ├── main.hxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── util.cxx
│   │   ├── dssrch/
│   │   │   ├── dssrch.rc
│   │   │   ├── main.cxx
│   │   │   ├── main.hxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── sources.50
│   │   │   └── util.cxx
│   │   ├── search/
│   │   │   ├── lextest.cxx
│   │   │   ├── lt.bat
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── sqlquery/
│   │   │   ├── sqlquery.frm
│   │   │   ├── sqlquery.vbp
│   │   │   └── sqlquery.vbw
│   │   ├── sqltest/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── sqllt.bat
│   │   │   ├── sqltest.cxx
│   │   │   ├── sqltest.rc
│   │   │   └── sqltst.bat
│   │   ├── dirs
│   │   └── readme.txt
│   ├── errmsg/
│   │   ├── adserr.mc
│   │   ├── makefil0
│   │   ├── makefile
│   │   └── sources
│   ├── include/
│   │   ├── ads.hxx
│   │   ├── adstype.h
│   │   ├── caiheap.h
│   │   ├── cdispmgr.hxx
│   │   ├── creden.hxx
│   │   ├── date.hxx
│   │   ├── dswarn.h
│   │   ├── fbstr.hxx
│   │   ├── formcnst.hxx
│   │   ├── formdeb.h
│   │   ├── formtrck.hxx
│   │   ├── heapstat.h
│   │   ├── indunk.hxx
│   │   ├── intf.hxx
│   │   ├── intf2.hxx
│   │   ├── iprops.hxx
│   │   ├── macro.h
│   │   ├── memory.h
│   │   ├── misc.hxx
│   │   ├── netolary.hxx
│   │   ├── nocairo.hxx
│   │   ├── nodll.hxx
│   │   ├── noutil.hxx
│   │   ├── nt4types.hxx
│   │   ├── nwconst.hxx
│   │   ├── nwutils.hxx
│   │   ├── oledbinc.hxx
│   │   ├── oledsdbg.h
│   │   ├── oledserr.h
│   │   ├── pack.hxx
│   │   ├── procs.hxx
│   │   ├── registry.hxx
│   │   ├── rowprov.h
│   │   ├── sconv.hxx
│   │   ├── svcprov.h
│   │   ├── umi.h
│   │   ├── util.hxx
│   │   └── win95.hxx
│   ├── ldap/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ldapbin/
│   │   │   ├── ldap32.dll
│   │   │   └── ldap32.lib
│   │   ├── ldapinc/
│   │   │   ├── disptmpl.h
│   │   │   ├── lber.h
│   │   │   ├── ldap.h
│   │   │   ├── msdos.h
│   │   │   ├── proto-lb.h
│   │   │   ├── proto-ld.h
│   │   │   └── srchpref.h
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── _ldap_provider_component_description.htm
│   │   ├── adsi_ldap_provider_{ecccf546-9751-4da3-91c9-ba0b50c1a9b3}.sld
│   │   ├── cconcf.cxx
│   │   ├── cconcf.hxx
│   │   ├── cconnect.cxx
│   │   ├── cconnect.hxx
│   │   ├── cdispmgr.cxx
│   │   ├── cdispmgr.hxx
│   │   ├── cdsobj.cxx
│   │   ├── cdssch.cxx
│   │   ├── cdssrch.cxx
│   │   ├── cenumgrp.hxx
│   │   ├── cenumns.cxx
│   │   ├── cenumns.hxx
│   │   ├── cenumobj.cxx
│   │   ├── cenumobj.hxx
│   │   ├── cenumsch.cxx
│   │   ├── cenumsch.hxx
│   │   ├── cenumusr.hxx
│   │   ├── cenumvar.cxx
│   │   ├── cenumvar.hxx
│   │   ├── cextmgr.cxx
│   │   ├── cextmgr.hxx
│   │   ├── cgenobj.cxx
│   │   ├── cgenobj.hxx
│   │   ├── cmacro.h
│   │   ├── cnamcf.cxx
│   │   ├── cnamcf.hxx
│   │   ├── cnamesp.cxx
│   │   ├── cnamesp.hxx
│   │   ├── common.cxx
│   │   ├── common.hxx
│   │   ├── copy.cxx
│   │   ├── copy.hxx
│   │   ├── core.cxx
│   │   ├── core.hxx
│   │   ├── cpropmgr.cxx
│   │   ├── cpropmgr.hxx
│   │   ├── cprops.cxx
│   │   ├── cprops.hxx
│   │   ├── cprov.cxx
│   │   ├── cprov.hxx
│   │   ├── cprovcf.cxx
│   │   ├── cprovcf.hxx
│   │   ├── cquery.cxx
│   │   ├── cquery.hxx
│   │   ├── cquerycf.cxx
│   │   ├── cquerycf.hxx
│   │   ├── crootdse.cxx
│   │   ├── crootdse.hxx
│   │   ├── cschema.cxx
│   │   ├── cschema.hxx
│   │   ├── cumicurs.cxx
│   │   ├── cumicurs.hxx
│   │   ├── cumiobj.cxx
│   │   ├── cumiobj.hxx
│   │   ├── cumisrch.cxx
│   │   ├── cumisrch.hxx
│   │   ├── dirs
│   │   ├── extension.cxx
│   │   ├── extension.hxx
│   │   ├── fsmacro.h
│   │   ├── getobj.cxx
│   │   ├── getobj.hxx
│   │   ├── globals.cxx
│   │   ├── globals.hxx
│   │   ├── guid.c
│   │   ├── guid.h
│   │   ├── iprops.hxx
│   │   ├── ldap.def
│   │   ├── ldap.hxx
│   │   ├── ldap.odl
│   │   ├── ldap.rc
│   │   ├── ldap.reg
│   │   ├── ldap2.h
│   │   ├── ldap2umi.cxx
│   │   ├── ldap2umi.hxx
│   │   ├── ldap2var.cxx
│   │   ├── ldap2var.hxx
│   │   ├── ldapres.h
│   │   ├── libmain.cxx
│   │   ├── macro.h
│   │   ├── makefil0
│   │   ├── name.cxx
│   │   ├── name.hxx
│   │   ├── namecf.cxx
│   │   ├── namecf.hxx
│   │   ├── object.cxx
│   │   ├── object.hxx
│   │   ├── pathutil.cxx
│   │   ├── pathutil.hxx
│   │   ├── property.cxx
│   │   ├── property.hxx
│   │   ├── proplist.cxx
│   │   ├── putget.cxx
│   │   ├── servtype.cxx
│   │   ├── servtype.hxx
│   │   ├── system.cxx
│   │   ├── system.hxx
│   │   ├── umi2ldap.cxx
│   │   ├── umi2ldap.hxx
│   │   ├── umi_i.c
│   │   ├── var2ldap.cxx
│   │   ├── var2ldap.hxx
│   │   └── wmiutils.h
│   ├── ldapc/
│   │   ├── common/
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
│   │   ├── adsi.cxx
│   │   ├── adsiutil.cxx
│   │   ├── adsiutil.hxx
│   │   ├── dirs
│   │   ├── encode.c
│   │   ├── globals.cxx
│   │   ├── globals.hxx
│   │   ├── ldap2ods.cxx
│   │   ├── ldap2ods.hxx
│   │   ├── ldapc.def
│   │   ├── ldapc.hxx
│   │   ├── ldapc.rc
│   │   ├── ldapres.h
│   │   ├── ldapsch.cxx
│   │   ├── ldapsch.hxx
│   │   ├── ldaptype.cxx
│   │   ├── ldaptype.hxx
│   │   ├── ldaputil.cxx
│   │   ├── ldaputil.hxx
│   │   ├── ldpcache.cxx
│   │   ├── ldpcache.hxx
│   │   ├── libmain.cxx
│   │   ├── memory.c
│   │   ├── ods2ldap.cxx
│   │   ├── ods2ldap.hxx
│   │   ├── odsmrshl.cxx
│   │   ├── odsmrshl.hxx
│   │   ├── odssz.cxx
│   │   ├── odssz.hxx
│   │   ├── oledserr.c
│   │   ├── parse.cxx
│   │   ├── parse.hxx
│   │   ├── pathmgmt.cxx
│   │   ├── pathmgmt.hxx
│   │   ├── schmgmt.cxx
│   │   ├── schmgmt.hxx
│   │   ├── schutil.cxx
│   │   ├── schutil.hxx
│   │   ├── sconv.cxx
│   │   ├── secutil.cxx
│   │   ├── secutil.hxx
│   │   ├── srchutil.cxx
│   │   ├── srchutil.hxx
│   │   ├── srvloc.cxx
│   │   ├── symhelp.c
│   │   ├── symhelp.h
│   │   ├── util.cxx
│   │   └── util.hxx
│   ├── msext/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sources
│   │   │   └── sources.bak
│   │   ├── setup/
│   │   │   └── msext.inf
│   │   ├── types/
│   │   │   ├── header.h
│   │   │   ├── localty.odl
│   │   │   ├── makefil0
│   │   │   ├── msext.odl
│   │   │   ├── org.odl
│   │   │   ├── orgu.odl
│   │   │   ├── printer.odl
│   │   │   └── user.odl
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── ccomp.cxx
│   │   ├── ccomp.hxx
│   │   ├── cdispmgr.cxx
│   │   ├── cdispmgr.hxx
│   │   ├── cdomain.cxx
│   │   ├── cdomain.hxx
│   │   ├── cdomaincf.cxx
│   │   ├── cdomaincf.hxx
│   │   ├── cenumgrp.cxx
│   │   ├── cenumgrp.hxx
│   │   ├── cenumusr.cxx
│   │   ├── cenumusr.hxx
│   │   ├── cenumvar.cxx
│   │   ├── cenumvar.hxx
│   │   ├── cggi.cxx
│   │   ├── cgroup.cxx
│   │   ├── cgroup.hxx
│   │   ├── cgroupcf.cxx
│   │   ├── cgroupcf.hxx
│   │   ├── cgroups.cxx
│   │   ├── cgroups.hxx
│   │   ├── clocalcf.cxx
│   │   ├── clocalcf.hxx
│   │   ├── clocalty.cxx
│   │   ├── clocalty.hxx
│   │   ├── cmacro.h
│   │   ├── common.cxx
│   │   ├── common.hxx
│   │   ├── corg.cxx
│   │   ├── corg.hxx
│   │   ├── corgcf.cxx
│   │   ├── corgcf.hxx
│   │   ├── corgu.cxx
│   │   ├── corgu.hxx
│   │   ├── corgucf.cxx
│   │   ├── corgucf.hxx
│   │   ├── cprintcf.cxx
│   │   ├── cprintcf.hxx
│   │   ├── cprinter.cxx
│   │   ├── cprinter.hxx
│   │   ├── cuar.cxx
│   │   ├── cuas.cxx
│   │   ├── cubi.cxx
│   │   ├── cuoi.cxx
│   │   ├── cuser.cxx
│   │   ├── cuser.hxx
│   │   ├── cusercf.cxx
│   │   ├── cusercf.hxx
│   │   ├── cusers.cxx
│   │   ├── cusers.hxx
│   │   ├── dirs
│   │   ├── fsmacro.h
│   │   ├── globals.cxx
│   │   ├── globals.hxx
│   │   ├── guid.c
│   │   ├── guid.h
│   │   ├── ldap.def
│   │   ├── ldap.hxx
│   │   ├── ldap.odl
│   │   ├── ldap.rc
│   │   ├── ldap2.h
│   │   ├── ldapres.h
│   │   ├── libmain.cxx
│   │   ├── macro.h
│   │   ├── makefil0
│   │   ├── object.cxx
│   │   ├── object.hxx
│   │   ├── property.cxx
│   │   └── property.hxx
│   ├── nds/
│   │   ├── common/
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
│   │   ├── _adsi_nds_provider_component_description.htm
│   │   ├── adsi_nds_provider_component_{56d6cebe-695d-4a4c-90f7-cc1164188e4c}.sld
│   │   ├── cclscach.cxx
│   │   ├── cclscach.hxx
│   │   ├── cclsobj.cxx
│   │   ├── cclsobj.hxx
│   │   ├── cdsobj.cxx
│   │   ├── cdsobj.hxx
│   │   ├── cdssch.cxx
│   │   ├── cdssch.hxx
│   │   ├── cdssrch.cxx
│   │   ├── cdssrch.hxx
│   │   ├── cenumcls.cxx
│   │   ├── cenumcls.hxx
│   │   ├── cenumgrp.cxx
│   │   ├── cenumgrp.hxx
│   │   ├── cenumns.cxx
│   │   ├── cenumns.hxx
│   │   ├── cenumobj.cxx
│   │   ├── cenumobj.hxx
│   │   ├── cenumsch.cxx
│   │   ├── cenumsch.hxx
│   │   ├── cenumt.cxx
│   │   ├── cenumt.hxx
│   │   ├── cenumusr.cxx
│   │   ├── cenumusr.hxx
│   │   ├── cenumvar.cxx
│   │   ├── cenumvar.hxx
│   │   ├── cexsyn.cxx
│   │   ├── cexsyn.hxx
│   │   ├── cexsyncf.cxx
│   │   ├── cexsyncf.hxx
│   │   ├── cgenobj.cxx
│   │   ├── cgenobj.hxx
│   │   ├── cggi.cxx
│   │   ├── cgroup.cxx
│   │   ├── cgroup.hxx
│   │   ├── cgroups.cxx
│   │   ├── cgroups.hxx
│   │   ├── clocalty.cxx
│   │   ├── clocalty.hxx
│   │   ├── cmacro.h
│   │   ├── cnamcf.cxx
│   │   ├── cnamcf.hxx
│   │   ├── cnamesp.cxx
│   │   ├── cnamesp.hxx
│   │   ├── common.cxx
│   │   ├── common.hxx
│   │   ├── core.cxx
│   │   ├── core.hxx
│   │   ├── corg.cxx
│   │   ├── corg.hxx
│   │   ├── corgu.cxx
│   │   ├── corgu.hxx
│   │   ├── cpgi.cxx
│   │   ├── cpgi.hxx
│   │   ├── cprinter.cxx
│   │   ├── cprinter.hxx
│   │   ├── cprops.cxx
│   │   ├── cprops.hxx
│   │   ├── cprov.cxx
│   │   ├── cprov.hxx
│   │   ├── cprovcf.cxx
│   │   ├── cprovcf.hxx
│   │   ├── cprpobj.cxx
│   │   ├── cprpobj.hxx
│   │   ├── cschobj.cxx
│   │   ├── cschobj.hxx
│   │   ├── csed.cxx
│   │   ├── csed.hxx
│   │   ├── csedcf.cxx
│   │   ├── csedcf.hxx
│   │   ├── csynobj.cxx
│   │   ├── csynobj.hxx
│   │   ├── ctree.cxx
│   │   ├── ctree.hxx
│   │   ├── cuar.cxx
│   │   ├── cuas.cxx
│   │   ├── cubi.cxx
│   │   ├── cuoi.cxx
│   │   ├── cuser.cxx
│   │   ├── cuser.hxx
│   │   ├── cusers.cxx
│   │   ├── cusers.hxx
│   │   ├── dirs
│   │   ├── fsmacro.h
│   │   ├── getobj.cxx
│   │   ├── getobj.hxx
│   │   ├── globals.cxx
│   │   ├── globals.hxx
│   │   ├── guid.c
│   │   ├── guid.h
│   │   ├── libmain.cxx
│   │   ├── macro.h
│   │   ├── makefil0
│   │   ├── mapper.cxx
│   │   ├── mapper.hxx
│   │   ├── nds.def
│   │   ├── nds.hxx
│   │   ├── nds.odl
│   │   ├── nds.rc
│   │   ├── nds2.h
│   │   ├── nds2ods.cxx
│   │   ├── nds2ods.hxx
│   │   ├── nds2var.cxx
│   │   ├── nds2var.hxx
│   │   ├── ndscopy.cxx
│   │   ├── ndscopy.hxx
│   │   ├── ndsfree.cxx
│   │   ├── ndsmrshl.cxx
│   │   ├── ndsmrshl.hxx
│   │   ├── ndsres.h
│   │   ├── ndstypes.h
│   │   ├── ndsufree.cxx
│   │   ├── ndsufree.hxx
│   │   ├── ndsurshl.cxx
│   │   ├── ndsurshl.hxx
│   │   ├── nwcmacro.h
│   │   ├── object.cxx
│   │   ├── object.hxx
│   │   ├── ods2nds.cxx
│   │   ├── ods2nds.hxx
│   │   ├── odsmrshl.cxx
│   │   ├── odsmrshl.hxx
│   │   ├── odssz.cxx
│   │   ├── odssz.hxx
│   │   ├── parse.cxx
│   │   ├── parse.hxx
│   │   ├── printhlp.cxx
│   │   ├── printhlp.hxx
│   │   ├── property.cxx
│   │   ├── property.hxx
│   │   ├── qrylexer.cxx
│   │   ├── qrylexer.hxx
│   │   ├── qryparse.cxx
│   │   ├── qryparse.hxx
│   │   ├── sec2var.cxx
│   │   ├── sec2var.hxx
│   │   ├── var2nds.cxx
│   │   ├── var2nds.hxx
│   │   ├── var2sec.cxx
│   │   └── var2sec.hxx
│   ├── ndsext/
│   │   ├── exe/
│   │   │   ├── client32.cpp
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── main.cpp
│   │   │   ├── main.h
│   │   │   ├── makefile
│   │   │   ├── msg.mc
│   │   │   ├── nw32.cpp
│   │   │   ├── sources
│   │   │   ├── typedef.h
│   │   │   └── version.rc
│   │   ├── inc/
│   │   │   ├── debug.h
│   │   │   ├── memory.h
│   │   │   └── utils.h
│   │   ├── unittest/
│   │   │   └── test.cmd
│   │   ├── utils/
│   │   │   ├── debug.c
│   │   │   ├── makefile
│   │   │   ├── memory.c
│   │   │   ├── sources
│   │   │   ├── symhelp.c
│   │   │   └── symhelp.h
│   │   └── dirs
│   ├── nocairo/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── alocdbg.cxx
│   │   ├── dirs
│   │   ├── newop.cxx
│   │   ├── oledsdbg.cxx
│   │   ├── otrack.cxx
│   │   ├── otrackp.hxx
│   │   ├── output.c
│   │   ├── printf.h
│   │   ├── symtrans.c
│   │   ├── symtrans.h
│   │   ├── sysmem.cxx
│   │   └── w4io.h
│   ├── noole/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── creden.cxx
│   │   ├── dirs
│   │   └── misc.cxx
│   ├── novellnw/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nw3login.cxx
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nw3login.cxx
│   │   │   └── sources
│   │   ├── ccache.cxx
│   │   ├── ccache.hxx
│   │   ├── ccgi.cxx
│   │   ├── ccgi.hxx
│   │   ├── ccomp.cxx
│   │   ├── ccomp.hxx
│   │   ├── cenumcom.cxx
│   │   ├── cenumcom.hxx
│   │   ├── cenumfs.cxx
│   │   ├── cenumfs.hxx
│   │   ├── cenumgrp.cxx
│   │   ├── cenumgrp.hxx
│   │   ├── cenumjob.cxx
│   │   ├── cenumjob.hxx
│   │   ├── cenumns.cxx
│   │   ├── cenumns.hxx
│   │   ├── cenumsch.cxx
│   │   ├── cenumsch.hxx
│   │   ├── cenumusr.cxx
│   │   ├── cenumusr.hxx
│   │   ├── cenumvar.cxx
│   │   ├── cenumvar.hxx
│   │   ├── cfsconf.cxx
│   │   ├── cfsconf.hxx
│   │   ├── cfsctrl.cxx
│   │   ├── cfsctrl.hxx
│   │   ├── cfserv.cxx
│   │   ├── cfserv.hxx
│   │   ├── cfsgi.cxx
│   │   ├── cfsgi.hxx
│   │   ├── cfshare.cxx
│   │   ├── cfshare.hxx
│   │   ├── cfshgi.cxx
│   │   ├── cfshgi.hxx
│   │   ├── cfsop.cxx
│   │   ├── cfsop.hxx
│   │   ├── cggi.cxx
│   │   ├── cggi.hxx
│   │   ├── cgroup.cxx
│   │   ├── cgroup.hxx
│   │   ├── cgroups.cxx
│   │   ├── cgroups.hxx
│   │   ├── cjob.cxx
│   │   ├── cjob.hxx
│   │   ├── cjobgi.cxx
│   │   ├── cjobgi.hxx
│   │   ├── cjobop.cxx
│   │   ├── cjobop.hxx
│   │   ├── cjobs.cxx
│   │   ├── cjobs.hxx
│   │   ├── cnamcf.cxx
│   │   ├── cnamcf.hxx
│   │   ├── cnamesp.cxx
│   │   ├── cnamesp.hxx
│   │   ├── common.cxx
│   │   ├── common.hxx
│   │   ├── core.cxx
│   │   ├── core.hxx
│   │   ├── cpgi.cxx
│   │   ├── cpgi.hxx
│   │   ├── cpop.cxx
│   │   ├── cpop.hxx
│   │   ├── cprinter.cxx
│   │   ├── cprinter.hxx
│   │   ├── cprops.cxx
│   │   ├── cprops.hxx
│   │   ├── cprov.cxx
│   │   ├── cprov.hxx
│   │   ├── cprovcf.cxx
│   │   ├── cprovcf.hxx
│   │   ├── cschema.cxx
│   │   ├── cschema.hxx
│   │   ├── cuar.cxx
│   │   ├── cuar.hxx
│   │   ├── cuas.cxx
│   │   ├── cuas.hxx
│   │   ├── cubi.cxx
│   │   ├── cubi.hxx
│   │   ├── cuoi.cxx
│   │   ├── cuoi.hxx
│   │   ├── cuser.cxx
│   │   ├── cuser.hxx
│   │   ├── cusers.cxx
│   │   ├── cusers.hxx
│   │   ├── dirs
│   │   ├── encrypt.h
│   │   ├── fsmacro.h
│   │   ├── getobj.cxx
│   │   ├── getobj.hxx
│   │   ├── globals.cxx
│   │   ├── globals.hxx
│   │   ├── grputils.cxx
│   │   ├── grputils.hxx
│   │   ├── guid.c
│   │   ├── guid.h
│   │   ├── install.bat
│   │   ├── intf.hxx
│   │   ├── libmain.cxx
│   │   ├── macro.h
│   │   ├── makefil0
│   │   ├── novellnw.cdf
│   │   ├── novellnw.inf
│   │   ├── novellnw95.cdf
│   │   ├── novellnw95.inf
│   │   ├── nw2ods.cxx
│   │   ├── nw2ods.hxx
│   │   ├── nw2var.cxx
│   │   ├── nw2var.hxx
│   │   ├── nw312_2.h
│   │   ├── nw3utils.cxx
│   │   ├── nw3utils.hxx
│   │   ├── nwcache.cxx
│   │   ├── nwcache.hxx
│   │   ├── nwcmacro.h
│   │   ├── nwcompat.bak
│   │   ├── nwcompat.def
│   │   ├── nwcompat.hxx
│   │   ├── nwcompat.odl
│   │   ├── nwcompat.rc
│   │   ├── nwconst.hxx
│   │   ├── nwcopy.cxx
│   │   ├── nwcopy.hxx
│   │   ├── nwmrshl.cxx
│   │   ├── nwmrshl.hxx
│   │   ├── nwres.h
│   │   ├── nwstruct.hxx
│   │   ├── nwtypes.h
│   │   ├── nwumrshl.cxx
│   │   ├── nwumrshl.hxx
│   │   ├── nwutils.cxx
│   │   ├── nwutils.hxx
│   │   ├── object.cxx
│   │   ├── object.hxx
│   │   ├── ods2nw.cxx
│   │   ├── ods2nw.hxx
│   │   ├── parse.cxx
│   │   ├── parse.hxx
│   │   ├── printhlp.cxx
│   │   ├── printhlp.hxx
│   │   ├── property.cxx
│   │   ├── property.hxx
│   │   ├── sconv.cxx
│   │   ├── usrutils.cxx
│   │   ├── usrutils.hxx
│   │   ├── var2nw.cxx
│   │   └── var2nw.hxx
│   ├── nw312/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── support/
│   │   │   └── support.doc
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nw3login.cxx
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── nw3login.cxx
│   │   │   └── sources
│   │   ├── _adsi_nwcompat_provider_component_description.htm
│   │   ├── adsi_nwcompat_provider_{76971fad-8973-4bd3-b4e5-557031a93a1a}.sld
│   │   ├── ccache.cxx
│   │   ├── ccache.hxx
│   │   ├── ccgi.cxx
│   │   ├── ccgi.hxx
│   │   ├── ccomp.cxx
│   │   ├── ccomp.hxx
│   │   ├── cdispmgr.cxx
│   │   ├── cdispmgr.hxx
│   │   ├── cenumcom.cxx
│   │   ├── cenumcom.hxx
│   │   ├── cenumfs.cxx
│   │   ├── cenumfs.hxx
│   │   ├── cenumgrp.cxx
│   │   ├── cenumgrp.hxx
│   │   ├── cenumjob.cxx
│   │   ├── cenumjob.hxx
│   │   ├── cenumns.cxx
│   │   ├── cenumns.hxx
│   │   ├── cenumsch.cxx
│   │   ├── cenumsch.hxx
│   │   ├── cenumusr.cxx
│   │   ├── cenumusr.hxx
│   │   ├── cenumvar.cxx
│   │   ├── cenumvar.hxx
│   │   ├── cextmgr.cxx
│   │   ├── cextmgr.hxx
│   │   ├── cfsconf.cxx
│   │   ├── cfsconf.hxx
│   │   ├── cfsctrl.cxx
│   │   ├── cfsctrl.hxx
│   │   ├── cfserv.cxx
│   │   ├── cfserv.hxx
│   │   ├── cfsgi.cxx
│   │   ├── cfsgi.hxx
│   │   ├── cfshare.cxx
│   │   ├── cfshare.hxx
│   │   ├── cfshgi.cxx
│   │   ├── cfshgi.hxx
│   │   ├── cfsop.cxx
│   │   ├── cfsop.hxx
│   │   ├── cggi.cxx
│   │   ├── cggi.hxx
│   │   ├── cgroup.cxx
│   │   ├── cgroup.hxx
│   │   ├── cgroups.cxx
│   │   ├── cgroups.hxx
│   │   ├── cjob.cxx
│   │   ├── cjob.hxx
│   │   ├── cjobgi.cxx
│   │   ├── cjobgi.hxx
│   │   ├── cjobop.cxx
│   │   ├── cjobop.hxx
│   │   ├── cjobs.cxx
│   │   ├── cjobs.hxx
│   │   ├── cnamcf.cxx
│   │   ├── cnamcf.hxx
│   │   ├── cnamesp.cxx
│   │   ├── cnamesp.hxx
│   │   ├── common.cxx
│   │   ├── common.hxx
│   │   ├── core.cxx
│   │   ├── core.hxx
│   │   ├── cpgi.cxx
│   │   ├── cpgi.hxx
│   │   ├── cpop.cxx
│   │   ├── cpop.hxx
│   │   ├── cprinter.cxx
│   │   ├── cprinter.hxx
│   │   ├── cprops.cxx
│   │   ├── cprops.hxx
│   │   ├── cprov.cxx
│   │   ├── cprov.hxx
│   │   ├── cprovcf.cxx
│   │   ├── cprovcf.hxx
│   │   ├── cschema.cxx
│   │   ├── cschema.hxx
│   │   ├── cuar.cxx
│   │   ├── cuar.hxx
│   │   ├── cuas.cxx
│   │   ├── cuas.hxx
│   │   ├── cubi.cxx
│   │   ├── cubi.hxx
│   │   ├── cuoi.cxx
│   │   ├── cuoi.hxx
│   │   ├── cuser.cxx
│   │   ├── cuser.hxx
│   │   ├── cusers.cxx
│   │   ├── cusers.hxx
│   │   ├── dirs
│   │   ├── extension.cxx
│   │   ├── extension.hxx
│   │   ├── fsmacro.h
│   │   ├── getobj.cxx
│   │   ├── getobj.hxx
│   │   ├── globals.cxx
│   │   ├── globals.hxx
│   │   ├── grputils.cxx
│   │   ├── grputils.hxx
│   │   ├── guid.c
│   │   ├── guid.h
│   │   ├── libmain.cxx
│   │   ├── macro.h
│   │   ├── makefil0
│   │   ├── nw2ods.cxx
│   │   ├── nw2ods.hxx
│   │   ├── nw2var.cxx
│   │   ├── nw2var.hxx
│   │   ├── nw312_2.h
│   │   ├── nw3utils.cxx
│   │   ├── nw3utils.hxx
│   │   ├── nwcmacro.h
│   │   ├── nwcompat.def
│   │   ├── nwcompat.hxx
│   │   ├── nwcompat.odl
│   │   ├── nwcompat.rc
│   │   ├── nwconst.hxx
│   │   ├── nwcopy.cxx
│   │   ├── nwcopy.hxx
│   │   ├── nwmrshl.cxx
│   │   ├── nwmrshl.hxx
│   │   ├── nwstruct.hxx
│   │   ├── nwtypes.h
│   │   ├── nwumrshl.cxx
│   │   ├── nwumrshl.hxx
│   │   ├── object.cxx
│   │   ├── object.hxx
│   │   ├── ods2nw.cxx
│   │   ├── ods2nw.hxx
│   │   ├── parse.cxx
│   │   ├── parse.hxx
│   │   ├── printhlp.cxx
│   │   ├── printhlp.hxx
│   │   ├── property.cxx
│   │   ├── property.hxx
│   │   ├── usrutils.cxx
│   │   ├── usrutils.hxx
│   │   ├── var2nw.cxx
│   │   └── var2nw.hxx
│   ├── nwnds/
│   │   ├── common/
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
│   │   ├── adscopy.cxx
│   │   ├── adscopy.hxx
│   │   ├── cclscach.cxx
│   │   ├── cclscach.hxx
│   │   ├── cclsobj.cxx
│   │   ├── cclsobj.hxx
│   │   ├── cdsobj.cxx
│   │   ├── cdsobj.hxx
│   │   ├── cdssch.cxx
│   │   ├── cdssch.hxx
│   │   ├── cdssrch.cxx
│   │   ├── cdssrch.hxx
│   │   ├── cenumcls.cxx
│   │   ├── cenumcls.hxx
│   │   ├── cenumgrp.cxx
│   │   ├── cenumgrp.hxx
│   │   ├── cenumns.cxx
│   │   ├── cenumns.hxx
│   │   ├── cenumobj.cxx
│   │   ├── cenumobj.hxx
│   │   ├── cenumsch.cxx
│   │   ├── cenumsch.hxx
│   │   ├── cenumt.cxx
│   │   ├── cenumt.hxx
│   │   ├── cenumusr.cxx
│   │   ├── cenumusr.hxx
│   │   ├── cenumvar.cxx
│   │   ├── cenumvar.hxx
│   │   ├── cexsyn.cxx
│   │   ├── cexsyn.hxx
│   │   ├── cexsyncf.cxx
│   │   ├── cexsyncf.hxx
│   │   ├── cgenobj.cxx
│   │   ├── cgenobj.hxx
│   │   ├── cggi.cxx
│   │   ├── cgroup.cxx
│   │   ├── cgroup.hxx
│   │   ├── cgroups.cxx
│   │   ├── cgroups.hxx
│   │   ├── clocalty.cxx
│   │   ├── clocalty.hxx
│   │   ├── cmacro.h
│   │   ├── cnamcf.cxx
│   │   ├── cnamcf.hxx
│   │   ├── cnamesp.cxx
│   │   ├── cnamesp.hxx
│   │   ├── common.cxx
│   │   ├── common.hxx
│   │   ├── core.cxx
│   │   ├── core.hxx
│   │   ├── corg.cxx
│   │   ├── corg.hxx
│   │   ├── corgu.cxx
│   │   ├── corgu.hxx
│   │   ├── cpgi.cxx
│   │   ├── cpgi.hxx
│   │   ├── cprinter.cxx
│   │   ├── cprinter.hxx
│   │   ├── cprops.cxx
│   │   ├── cprops.hxx
│   │   ├── cprov.cxx
│   │   ├── cprov.hxx
│   │   ├── cprovcf.cxx
│   │   ├── cprovcf.hxx
│   │   ├── cprpobj.cxx
│   │   ├── cprpobj.hxx
│   │   ├── cschobj.cxx
│   │   ├── cschobj.hxx
│   │   ├── csed.cxx
│   │   ├── csed.hxx
│   │   ├── csedcf.cxx
│   │   ├── csedcf.hxx
│   │   ├── csynobj.cxx
│   │   ├── csynobj.hxx
│   │   ├── ctree.cxx
│   │   ├── ctree.hxx
│   │   ├── cuar.cxx
│   │   ├── cuas.cxx
│   │   ├── cubi.cxx
│   │   ├── cuoi.cxx
│   │   ├── cuser.cxx
│   │   ├── cuser.hxx
│   │   ├── cusers.cxx
│   │   ├── cusers.hxx
│   │   ├── dirs
│   │   ├── fsmacro.h
│   │   ├── getobj.cxx
│   │   ├── getobj.hxx
│   │   ├── globals.cxx
│   │   ├── globals.hxx
│   │   ├── guid.c
│   │   ├── guid.h
│   │   ├── libmain.cxx
│   │   ├── macro.h
│   │   ├── makefil0
│   │   ├── mapper.cxx
│   │   ├── mapper.hxx
│   │   ├── nds.hxx
│   │   ├── nds2ods.cxx
│   │   ├── nds2ods.hxx
│   │   ├── nds2var.cxx
│   │   ├── nds2var.hxx
│   │   ├── ndscache.cxx
│   │   ├── ndscache.hxx
│   │   ├── ndscopy.cxx
│   │   ├── ndscopy.hxx
│   │   ├── ndsfree.cxx
│   │   ├── ndsmrshl.cxx
│   │   ├── ndsmrshl.hxx
│   │   ├── ndstemp.h
│   │   ├── ndstypes.h
│   │   ├── ndsufree.cxx
│   │   ├── ndsufree.hxx
│   │   ├── ndsurshl.cxx
│   │   ├── ndsurshl.hxx
│   │   ├── ndsutil.cxx
│   │   ├── ndsutil.hxx
│   │   ├── nwcmacro.h
│   │   ├── nwinc.hxx
│   │   ├── nwnds.def
│   │   ├── nwnds.inf
│   │   ├── nwnds.odl
│   │   ├── nwnds.rc
│   │   ├── nwnds2.h
│   │   ├── nwndsres.h
│   │   ├── object.cxx
│   │   ├── object.hxx
│   │   ├── ods2nds.cxx
│   │   ├── ods2nds.hxx
│   │   ├── odsmrshl.cxx
│   │   ├── odsmrshl.hxx
│   │   ├── odssz.cxx
│   │   ├── odssz.hxx
│   │   ├── parse.cxx
│   │   ├── parse.hxx
│   │   ├── printhlp.hxx
│   │   ├── property.cxx
│   │   ├── property.hxx
│   │   ├── qrylexer.cxx
│   │   ├── qrylexer.hxx
│   │   ├── qryparse.cxx
│   │   ├── qryparse.hxx
│   │   ├── sconv.cxx
│   │   ├── sconv.hxx
│   │   ├── sec2var.cxx
│   │   ├── sec2var.hxx
│   │   ├── var2nds.cxx
│   │   ├── var2nds.hxx
│   │   ├── var2sec.cxx
│   │   └── var2sec.hxx
│   ├── nwutils/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── win95/
│   │   │   ├── data.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── offsets.h
│   │   │   ├── printwrp.cxx
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── encrypt.c
│   │   ├── encrypt.h
│   │   ├── nwutils.cxx
│   │   ├── procs.hxx
│   │   └── sconv.cxx
│   ├── oledsiid/
│   │   ├── common/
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
│   │   ├── dirs
│   │   └── guid.c
│   ├── oledsvw/
│   │   ├── adsdsrc.cpp
│   │   ├── adsdsrc.h
│   │   ├── adsqdoc.cpp
│   │   ├── adsqdoc.h
│   │   ├── adsqview.cpp
│   │   ├── adsqview.h
│   │   ├── bwsview.cpp
│   │   ├── bwsview.h
│   │   ├── cacls.cpp
│   │   ├── cacls.h
│   │   ├── ccomp.cpp
│   │   ├── ccomp.h
│   │   ├── cdomain.cpp
│   │   ├── cdomain.h
│   │   ├── cfserv.cpp
│   │   ├── cfserv.h
│   │   ├── cfshare.cpp
│   │   ├── cfshare.h
│   │   ├── cgeneric.cpp
│   │   ├── cgeneric.h
│   │   ├── cgroup.cpp
│   │   ├── cgroup.h
│   │   ├── class.bmp
│   │   ├── cnmsp.cpp
│   │   ├── cnmsp.h
│   │   ├── cnmsps.cpp
│   │   ├── cnmsps.h
│   │   ├── colldlg.cpp
│   │   ├── colldlg.h
│   │   ├── computer.bmp
│   │   ├── copyitem.cpp
│   │   ├── copyitem.h
│   │   ├── cpdevice.cpp
│   │   ├── cpdevice.h
│   │   ├── cpjob.cpp
│   │   ├── cpjob.h
│   │   ├── cpqueue.cpp
│   │   ├── cpqueue.h
│   │   ├── createit.cpp
│   │   ├── createit.h
│   │   ├── cresourc.cpp
│   │   ├── cresourc.h
│   │   ├── cservice.cpp
│   │   ├── cservice.h
│   │   ├── csession.cpp
│   │   ├── csession.h
│   │   ├── csyntax.cpp
│   │   ├── csyntax.h
│   │   ├── cuser.cpp
│   │   ├── cuser.h
│   │   ├── delgrpit.cpp
│   │   ├── delgrpit.h
│   │   ├── delitem.cpp
│   │   ├── delitem.h
│   │   ├── domain.bmp
│   │   ├── dummy.bmp
│   │   ├── enterdlg.cpp
│   │   ├── enterdlg.h
│   │   ├── errordlg.cpp
│   │   ├── errordlg.h
│   │   ├── fltrdlg.cpp
│   │   ├── fltrdlg.h
│   │   ├── fshare.bmp
│   │   ├── group.bmp
│   │   ├── grpcrtit.cpp
│   │   ├── grpcrtit.h
│   │   ├── inputvw.cpp
│   │   ├── inputvw.h
│   │   ├── maindoc.cpp
│   │   ├── maindoc.h
│   │   ├── makefile
│   │   ├── moveitem.cpp
│   │   ├── moveitem.h
│   │   ├── namespac.bmp
│   │   ├── namespcs.bmp
│   │   ├── ndsafpsv.bmp
│   │   ├── ndsalias.bmp
│   │   ├── ndscomsv.bmp
│   │   ├── ndsdlist.bmp
│   │   ├── ndsdmap.bmp
│   │   ├── ndsmesrg.bmp
│   │   ├── ndsnwsrv.bmp
│   │   ├── ndsogrol.bmp
│   │   ├── ndsorg.bmp
│   │   ├── ndsou.bmp
│   │   ├── ndspque.bmp
│   │   ├── ndsprof.bmp
│   │   ├── ndspserv.bmp
│   │   ├── ndsroot.bmp
│   │   ├── ndsvol.bmp
│   │   ├── newobj.cpp
│   │   ├── newobj.h
│   │   ├── newquery.cpp
│   │   ├── newquery.h
│   │   ├── objects.cpp
│   │   ├── objects.h
│   │   ├── objprops.cpp
│   │   ├── objprops.h
│   │   ├── pjob.bmp
│   │   ├── pqueue.bmp
│   │   ├── prmsdlg.cpp
│   │   ├── prmsdlg.h
│   │   ├── property.bmp
│   │   ├── qstatus.cpp
│   │   ├── qstatus.h
│   │   ├── resource.bmp
│   │   ├── resource.h
│   │   ├── schclss.cpp
│   │   ├── schclss.h
│   │   ├── schemavw.cpp
│   │   ├── schemavw.h
│   │   ├── service.bmp
│   │   ├── service.h
│   │   ├── session.bmp
│   │   ├── simpvw.cpp
│   │   ├── simpvw.h
│   │   ├── sources
│   │   ├── sources.50
│   │   ├── splitter.cpp
│   │   ├── splitter.h
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── syntax.bmp
│   │   ├── testcore.cpp
│   │   ├── testcore.h
│   │   ├── user.bmp
│   │   ├── viewex.cpp
│   │   ├── viewex.h
│   │   ├── viewex.ico
│   │   └── viewex.rc
│   ├── public/
│   │   └── lib/
│   │       ├── win95/
│   │       │   └── i386/
│   │       │       ├── logonsrv.lib
│   │       │       ├── nwapi32.lib
│   │       │       ├── nwnet32.lib
│   │       │       └── radmin32.lib
│   │       └── winnt/
│   │           └── i386/
│   │               └── nwapi32.lib
│   ├── router/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── sql/
│   │   │   ├── common/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── lexer.cxx
│   │   │   ├── lexer.hxx
│   │   │   ├── macro.h
│   │   │   ├── sqlparse.cxx
│   │   │   ├── sqlparse.hxx
│   │   │   ├── sqltree.cxx
│   │   │   └── sqltree.hxx
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── _adsi_ole_db_component_description.htm
│   │   ├── _core_adsi_component_description.htm
│   │   ├── acledit.cxx
│   │   ├── acledit.hxx
│   │   ├── ads.rc
│   │   ├── adscopy.cxx
│   │   ├── adscopy.hxx
│   │   ├── adsi_core_component_{c31250af-e758-4463-bd98-d49b8e9524cb}.sld
│   │   ├── adsi_oledb_provider_{7bbff03f-710f-40c8-b105-ee95f8959cb6}.sld
│   │   ├── adsrc.h
│   │   ├── atl.cxx
│   │   ├── atl.h
│   │   ├── auto_bstr.h
│   │   ├── auto_cs.h
│   │   ├── auto_h.h
│   │   ├── auto_hr.h
│   │   ├── auto_prg.h
│   │   ├── auto_pv.h
│   │   ├── auto_reg.h
│   │   ├── auto_rel.h
│   │   ├── auto_sa.h
│   │   ├── auto_sid.h
│   │   ├── auto_tm.h
│   │   ├── auto_var.h
│   │   ├── binder.cxx
│   │   ├── binder.hxx
│   │   ├── bindercf.cxx
│   │   ├── bindercf.hxx
│   │   ├── caccess.cxx
│   │   ├── caccess.hxx
│   │   ├── cace.cxx
│   │   ├── cace.hxx
│   │   ├── cacecf.cxx
│   │   ├── cacecf.hxx
│   │   ├── cacl.cxx
│   │   ├── cacl.hxx
│   │   ├── caclcf.cxx
│   │   ├── caclcf.hxx
│   │   ├── cadssec.cxx
│   │   ├── cadssec.hxx
│   │   ├── ccolinfo.cxx
│   │   ├── ccolinfo.hxx
│   │   ├── ccommand.cxx
│   │   ├── ccommand.hxx
│   │   ├── cdbprop.cxx
│   │   ├── cdbprop.hxx
│   │   ├── cdnbin.cxx
│   │   ├── cdnbin.hxx
│   │   ├── cdnbincf.cxx
│   │   ├── cdnbincf.hxx
│   │   ├── cdnstr.cxx
│   │   ├── cdnstr.hxx
│   │   ├── cdnstrcf.cxx
│   │   ├── cdnstrcf.hxx
│   │   ├── cdso.cxx
│   │   ├── cdso.hxx
│   │   ├── cdsocf.cxx
│   │   ├── cdsocf.hxx
│   │   ├── cenumacl.cxx
│   │   ├── cenumacl.hxx
│   │   ├── cenumvar.cxx
│   │   ├── cenumvar.hxx
│   │   ├── cextbuff.cxx
│   │   ├── cextbuff.hxx
│   │   ├── clgint.cxx
│   │   ├── clgint.hxx
│   │   ├── clgintcf.cxx
│   │   ├── clgintcf.hxx
│   │   ├── cnamesps.cxx
│   │   ├── cnamesps.hxx
│   │   ├── cnamscf.cxx
│   │   ├── cnamscf.hxx
│   │   ├── common.cxx
│   │   ├── common.hxx
│   │   ├── core.cxx
│   │   ├── core.hxx
│   │   ├── cprop.cxx
│   │   ├── cprop.hxx
│   │   ├── cpropcf.cxx
│   │   ├── cpropcf.hxx
│   │   ├── cprov.cxx
│   │   ├── cprov.hxx
│   │   ├── cprovcf.cxx
│   │   ├── cprovcf.hxx
│   │   ├── crowprov.cxx
│   │   ├── crowprov.hxx
│   │   ├── crowset.cxx
│   │   ├── crowset.hxx
│   │   ├── crsembed.cxx
│   │   ├── crsembed.hxx
│   │   ├── crsinfo.cxx
│   │   ├── crsinfo.hxx
│   │   ├── cseccf.cxx
│   │   ├── cseccf.hxx
│   │   ├── csed.cxx
│   │   ├── csed.hxx
│   │   ├── csedcf.cxx
│   │   ├── csedcf.hxx
│   │   ├── csession.cxx
│   │   ├── csession.hxx
│   │   ├── cstream.cxx
│   │   ├── cstream.h
│   │   ├── cvalue.cxx
│   │   ├── cvalue.hxx
│   │   ├── cvaluecf.cxx
│   │   ├── cvaluecf.hxx
│   │   ├── dbid.cxx
│   │   ├── dbid.h
│   │   ├── dirs
│   │   ├── encode.cxx
│   │   ├── getobj.cxx
│   │   ├── getobj.hxx
│   │   ├── guid.c
│   │   ├── guid.h
│   │   ├── guid25.cxx
│   │   ├── helpers.cxx
│   │   ├── libmain.cxx
│   │   ├── macro.h
│   │   ├── oledbutl.cxx
│   │   ├── oledbutl.hxx
│   │   ├── oleds.def
│   │   ├── oleds.hxx
│   │   ├── oleds.reg
│   │   ├── oledsapi.h
│   │   ├── oledscom.h
│   │   ├── oledstlb.reg
│   │   ├── openobj.cxx
│   │   ├── openobj.hxx
│   │   ├── path.cxx
│   │   ├── path.hxx
│   │   ├── pathcf.cxx
│   │   ├── pathcf.hxx
│   │   ├── router.cxx
│   │   ├── router.hxx
│   │   ├── row.cxx
│   │   ├── row.hxx
│   │   ├── sec2var.cxx
│   │   ├── sec2var.hxx
│   │   ├── setobj.cxx
│   │   ├── software.reg
│   │   ├── utilprop.cxx
│   │   ├── utilprop.hxx
│   │   ├── var2sec.cxx
│   │   └── var2sec.hxx
│   ├── setup/
│   │   ├── iexpress/
│   │   │   └── x86/
│   │   │       ├── advpack.dll
│   │   │       ├── diantz.exe
│   │   │       ├── iexpress.exe
│   │   │       ├── makecab.exe
│   │   │       ├── updfile.exe
│   │   │       ├── w95inf16.dll
│   │   │       ├── w95inf32.dll
│   │   │       └── wextract.exe
│   │   ├── activeds.inf
│   │   ├── ads.cdf
│   │   ├── ads95.cdf
│   │   ├── ads95vc.cdf
│   │   ├── ads98.cdf
│   │   ├── ads98.inf
│   │   ├── ads98vc.cdf
│   │   ├── ads98vc.inf
│   │   ├── adsprb.txt
│   │   ├── license.txt
│   │   ├── relbeta.doc
│   │   ├── relnotes.doc
│   │   └── setup.cmd
│   ├── tlb/
│   │   ├── win95/
│   │   │   ├── activeds.def
│   │   │   ├── adstlb.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── activeds.def
│   │   │   ├── adstlb.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   ├── types/
│   │   ├── ads.odl
│   │   ├── adsname.odl
│   │   ├── adsp.odl
│   │   ├── adspath.odl
│   │   ├── adsutil.odl
│   │   ├── aggregate.odl
│   │   ├── computer.odl
│   │   ├── core.odl
│   │   ├── dirs
│   │   ├── dnbinary.odl
│   │   ├── domain.odl
│   │   ├── dsnamesp.odl
│   │   ├── dsobj.odl
│   │   ├── dsschema.odl
│   │   ├── dssrch.odl
│   │   ├── fserv.odl
│   │   ├── fshare.odl
│   │   ├── group.odl
│   │   ├── header.h
│   │   ├── imports.h
│   │   ├── imports.odl
│   │   ├── largeint.odl
│   │   ├── locality.odl
│   │   ├── makefil0
│   │   ├── mime.odl
│   │   ├── namesps.odl
│   │   ├── nds.odl
│   │   ├── option.odl
│   │   ├── pathprov.odl
│   │   ├── pem.odl
│   │   ├── printer.odl
│   │   ├── printjob.odl
│   │   ├── privace.odl
│   │   ├── privopt.odl
│   │   ├── privval.odl
│   │   ├── resource.odl
│   │   ├── schema.odl
│   │   ├── security.odl
│   │   ├── serv.odl
│   │   ├── session.odl
│   │   ├── system.odl
│   │   ├── umipriv.odl
│   │   └── user.odl
│   ├── utils/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cdispmgr.cxx
│   │   ├── cenum.cxx
│   │   ├── date.cxx
│   │   ├── dirs
│   │   ├── disputil.cxx
│   │   ├── fbstr.cxx
│   │   ├── misc.cxx
│   │   ├── myfile.txt
│   │   ├── netolary.cxx
│   │   ├── pack.cxx
│   │   ├── procs.hxx
│   │   ├── registry.cxx
│   │   ├── stdfact.cxx
│   │   └── variant.cxx
│   ├── winnt/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── support/
│   │   │   └── support.doc
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── _windows_nt_provider_component_description.htm
│   │   ├── adsi_winnt_provider_{f273c0c6-f889-47a9-abcb-c03e0a193bbb}.sld
│   │   ├── ccache.cxx
│   │   ├── ccache.hxx
│   │   ├── ccgi.cxx
│   │   ├── ccgi.hxx
│   │   ├── ccomp.cxx
│   │   ├── ccomp.hxx
│   │   ├── ccred.cxx
│   │   ├── ccred.hxx
│   │   ├── cdispmgr.cxx
│   │   ├── cdispmgr.hxx
│   │   ├── cdomain.cxx
│   │   ├── cdomain.hxx
│   │   ├── cdompwd.cxx
│   │   ├── cdompwd.hxx
│   │   ├── cenmfpre.cxx
│   │   ├── cenmfpre.hxx
│   │   ├── cenmfpse.cxx
│   │   ├── cenmfpse.hxx
│   │   ├── cenmfpsh.cxx
│   │   ├── cenmfpsh.hxx
│   │   ├── cenmlgrp.cxx
│   │   ├── cenmlgrp.hxx
│   │   ├── cenumcom.cxx
│   │   ├── cenumcom.hxx
│   │   ├── cenumdom.cxx
│   │   ├── cenumdom.hxx
│   │   ├── cenumfsh.cxx
│   │   ├── cenumfsh.hxx
│   │   ├── cenumgrp.cxx
│   │   ├── cenumgrp.hxx
│   │   ├── cenumjob.cxx
│   │   ├── cenumjob.hxx
│   │   ├── cenumns.cxx
│   │   ├── cenumns.hxx
│   │   ├── cenumres.cxx
│   │   ├── cenumres.hxx
│   │   ├── cenumsch.cxx
│   │   ├── cenumsch.hxx
│   │   ├── cenumses.cxx
│   │   ├── cenumses.hxx
│   │   ├── cenumusr.cxx
│   │   ├── cenumusr.hxx
│   │   ├── cenumvar.cxx
│   │   ├── cenumvar.hxx
│   │   ├── cextmgr.cxx
│   │   ├── cextmgr.hxx
│   │   ├── cfpnwfsh.cxx
│   │   ├── cfpnwfsh.hxx
│   │   ├── cfpnwres.cxx
│   │   ├── cfpnwres.hxx
│   │   ├── cfpnwses.cxx
│   │   ├── cfpnwses.hxx
│   │   ├── cfpnwsrv.cxx
│   │   ├── cfpnwsrv.hxx
│   │   ├── cfserv.cxx
│   │   ├── cfserv.hxx
│   │   ├── cfshare.cxx
│   │   ├── cfshare.hxx
│   │   ├── cggi.cxx
│   │   ├── cggi.hxx
│   │   ├── cgroup.cxx
│   │   ├── cgroup.hxx
│   │   ├── cgroups.cxx
│   │   ├── cgroups.hxx
│   │   ├── cjob.cxx
│   │   ├── cjob.hxx
│   │   ├── clgroups.cxx
│   │   ├── clgroups.hxx
│   │   ├── cnamcf.cxx
│   │   ├── cnamcf.hxx
│   │   ├── cnamesp.cxx
│   │   ├── cnamesp.hxx
│   │   ├── cobjcach.cxx
│   │   ├── cobjcach.hxx
│   │   ├── common.cxx
│   │   ├── common.hxx
│   │   ├── core.cxx
│   │   ├── core.hxx
│   │   ├── cpgi.cxx
│   │   ├── cpgi.hxx
│   │   ├── cprinter.cxx
│   │   ├── cprinter.hxx
│   │   ├── cprops.cxx
│   │   ├── cprops.hxx
│   │   ├── cprov.cxx
│   │   ├── cprov.hxx
│   │   ├── cprovcf.cxx
│   │   ├── cprovcf.hxx
│   │   ├── credel.cxx
│   │   ├── credel.hxx
│   │   ├── cres.cxx
│   │   ├── cres.hxx
│   │   ├── cschema.cxx
│   │   ├── cschema.hxx
│   │   ├── cserv.cxx
│   │   ├── cserv.hxx
│   │   ├── csess.cxx
│   │   ├── csess.hxx
│   │   ├── cuar.cxx
│   │   ├── cuar.hxx
│   │   ├── cuas.cxx
│   │   ├── cuas.hxx
│   │   ├── cubi.cxx
│   │   ├── cubi.hxx
│   │   ├── cumiconn.cxx
│   │   ├── cumiconn.hxx
│   │   ├── cumicurs.cxx
│   │   ├── cumicurs.hxx
│   │   ├── cumiobj.cxx
│   │   ├── cumiobj.hxx
│   │   ├── cumiprop.cxx
│   │   ├── cumiprop.hxx
│   │   ├── cuoi.cxx
│   │   ├── cuoi.hxx
│   │   ├── cuser.cxx
│   │   ├── cuser.hxx
│   │   ├── cusers.cxx
│   │   ├── cusers.hxx
│   │   ├── dirs
│   │   ├── extension.cxx
│   │   ├── extension.hxx
│   │   ├── fpnwutil.cxx
│   │   ├── fpnwutil.hxx
│   │   ├── fsmacro.h
│   │   ├── getobj.cxx
│   │   ├── getobj.hxx
│   │   ├── globals.cxx
│   │   ├── globals.hxx
│   │   ├── grput2.cxx
│   │   ├── grput2.hxx
│   │   ├── grput3.cxx
│   │   ├── grput3.hxx
│   │   ├── grputils.cxx
│   │   ├── grputils.hxx
│   │   ├── guid.c
│   │   ├── guid.h
│   │   ├── ids.hxx
│   │   ├── jobhlp.cxx
│   │   ├── jobhlp.hxx
│   │   ├── libmain.cxx
│   │   ├── macro.h
│   │   ├── makefil0
│   │   ├── nt2ods.cxx
│   │   ├── nt2ods.hxx
│   │   ├── nt2umi.cxx
│   │   ├── nt2umi.hxx
│   │   ├── nt2var.cxx
│   │   ├── nt2var.hxx
│   │   ├── ntcopy.cxx
│   │   ├── ntcopy.hxx
│   │   ├── ntmrshl.cxx
│   │   ├── ntmrshl.hxx
│   │   ├── nttypes.h
│   │   ├── ntumrshl.cxx
│   │   ├── ntumrshl.hxx
│   │   ├── object.cxx
│   │   ├── object.hxx
│   │   ├── ods2nt.cxx
│   │   ├── ods2nt.hxx
│   │   ├── parse.cxx
│   │   ├── parse.hxx
│   │   ├── printhlp.cxx
│   │   ├── printhlp.hxx
│   │   ├── property.cxx
│   │   ├── property.hxx
│   │   ├── servhlp.cxx
│   │   ├── servhlp.hxx
│   │   ├── structs.hxx
│   │   ├── system.cxx
│   │   ├── system.hxx
│   │   ├── umi.cxx
│   │   ├── umi.hxx
│   │   ├── umi2nt.cxx
│   │   ├── umi2nt.hxx
│   │   ├── umi_i.c
│   │   ├── umiconcf.cxx
│   │   ├── umiconcf.hxx
│   │   ├── umierr.hxx
│   │   ├── umiglob.cxx
│   │   ├── umiglob.hxx
│   │   ├── var2nt.cxx
│   │   ├── var2nt.hxx
│   │   ├── winnt.def
│   │   ├── winnt.hxx
│   │   ├── winnt.odl
│   │   ├── winnt.rc
│   │   ├── winnt2.h
│   │   └── winntrc.h
│   ├── xml/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── setup/
│   │   │   └── adsxml.inf
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── adsxml.def
│   │   ├── adsxml.odl
│   │   ├── adsxml2.h
│   │   ├── adsxmlcf.cxx
│   │   ├── adsxmlcf.hxx
│   │   ├── adxmlerr.hxx
│   │   ├── adxmlstr.hxx
│   │   ├── base64.cxx
│   │   ├── base64.hxx
│   │   ├── cadsxml.cxx
│   │   ├── cadsxml.hxx
│   │   ├── cdispmgr.cxx
│   │   ├── cdispmgr.hxx
│   │   ├── dirs
│   │   ├── libmain.cxx
│   │   ├── macro.h
│   │   └── makefil0
│   ├── adoinst.cmd
│   ├── adsi40.mk
│   ├── dirs
│   ├── distnt40.cmd
│   ├── install.cmd
│   ├── makedist.cmd
│   ├── makefil0
│   ├── makerel.cmd
│   ├── oleds.inc
│   ├── relnt40.cmd
│   └── sources.inc
├── dns/
│   ├── dbgexts/
│   │   ├── dnsdbg.c
│   │   ├── dnsdbg.def
│   │   ├── dnsdbg.rc
│   │   ├── export.c
│   │   ├── header.h
│   │   ├── makefile
│   │   └── sources
│   ├── dnsapi/
│   │   ├── test/
│   │   │   ├── clntreg/
│   │   │   │   ├── clntreg.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dhcpreg/
│   │   │   │   ├── dhcpreg.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── adnroff.c
│   │   │   ├── adnron.c
│   │   │   ├── adpqry.c
│   │   │   ├── bnodeoff.c
│   │   │   ├── bnodeon.c
│   │   │   ├── chkname.c
│   │   │   ├── ddnsoff.c
│   │   │   ├── ddnson.c
│   │   │   ├── dhcp.c
│   │   │   ├── dhcptest.c
│   │   │   ├── dnsadd.c
│   │   │   ├── dnsmod.c
│   │   │   ├── dnsqry.c
│   │   │   ├── dnsqrya.c
│   │   │   ├── dnsreg.c
│   │   │   ├── dnsrem.c
│   │   │   ├── dnsrep.c
│   │   │   ├── dnstest.c
│   │   │   ├── flushdns.c
│   │   │   ├── getdomain.c
│   │   │   ├── gethost.c
│   │   │   ├── ghba.c
│   │   │   ├── ghbn.c
│   │   │   ├── ghbnleak.c
│   │   │   ├── ghn.c
│   │   │   ├── ipqry.c
│   │   │   ├── leaktest.c
│   │   │   ├── makefile
│   │   │   ├── rnrdns.c
│   │   │   ├── sources
│   │   │   ├── tagsrc
│   │   │   └── ws2qry.c
│   │   ├── asyncreg.c
│   │   ├── config.c
│   │   ├── dll.c
│   │   ├── dnsapi.c
│   │   ├── dnsapi.def
│   │   ├── dnsapi.mof
│   │   ├── dnsapi.rc
│   │   ├── dnsapip.h
│   │   ├── dnsmem.h
│   │   ├── dnsup.c
│   │   ├── dnsup.rc
│   │   ├── dynreg.c
│   │   ├── event.c
│   │   ├── export.c
│   │   ├── faz.c
│   │   ├── hostfile.c
│   │   ├── iphelp.c
│   │   ├── iplist.c
│   │   ├── iplist2.c
│   │   ├── iplist4.c
│   │   ├── iplist9x.c
│   │   ├── local.h
│   │   ├── localip.c
│   │   ├── logit.c
│   │   ├── logit.h
│   │   ├── makefile
│   │   ├── memory.c
│   │   ├── netinfo.c
│   │   ├── packet.c
│   │   ├── query.c
│   │   ├── queue.c
│   │   ├── queue.h
│   │   ├── regfig.c
│   │   ├── registry.c
│   │   ├── registry.h
│   │   ├── resolver.c
│   │   ├── rtlstuff.h
│   │   ├── send.c
│   │   ├── servlist.c
│   │   ├── socket.c
│   │   ├── sources
│   │   ├── svccntl.c
│   │   ├── trace.c
│   │   ├── trace.h
│   │   └── update.c
│   ├── dnsexts/
│   │   ├── common.h
│   │   ├── dnsexts.cxx
│   │   ├── dnsexts.def
│   │   ├── dump.cxx
│   │   ├── dump.hxx
│   │   ├── makefile
│   │   ├── sources
│   │   ├── util.cxx
│   │   ├── util.hxx
│   │   └── version.rc
│   ├── dnslib/
│   │   ├── test/
│   │   │   ├── adpleak.c
│   │   │   ├── ipleak.c
│   │   │   ├── listadp.c
│   │   │   ├── listip.c
│   │   │   ├── makefile
│   │   │   ├── rrbld.c
│   │   │   └── sources
│   │   ├── addr.c
│   │   ├── debug.c
│   │   ├── dnslibp.h
│   │   ├── dnssec.h
│   │   ├── dnsutil.c
│   │   ├── flatbuf.c
│   │   ├── heapdbg.c
│   │   ├── heapdbg.h
│   │   ├── hostent.c
│   │   ├── iparray.c
│   │   ├── local.h
│   │   ├── makefile
│   │   ├── memory.c
│   │   ├── message.h
│   │   ├── name.c
│   │   ├── packet.c
│   │   ├── print.c
│   │   ├── record.c
│   │   ├── record.h
│   │   ├── rralloc.c
│   │   ├── rrbuild.c
│   │   ├── rrcomp.c
│   │   ├── rrcopy.c
│   │   ├── rrlist.c
│   │   ├── rrprint.c
│   │   ├── rrread.c
│   │   ├── rrsort.c
│   │   ├── rrwrite.c
│   │   ├── security.c
│   │   ├── secutil.c
│   │   ├── sources
│   │   ├── straddr.c
│   │   ├── string.c
│   │   ├── table.c
│   │   ├── timer.c
│   │   ├── update.c
│   │   └── utf8.c
│   ├── dnsup/
│   │   ├── dnsup.c
│   │   ├── makefile
│   │   └── sources
│   ├── lib/
│   │   ├── dnslib.c
│   │   ├── makefile
│   │   └── sources
│   ├── resolver/
│   │   ├── client/
│   │   │   ├── test/
│   │   │   │   ├── dns_cache.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── bind.c
│   │   │   ├── dnsrslvr_c_stub.c
│   │   │   ├── makefile
│   │   │   ├── rpcmem.c
│   │   │   ├── rslvrcli.h
│   │   │   └── sources
│   │   ├── idl/
│   │   │   ├── dnsrslvr.acf
│   │   │   ├── dnsrslvr.idl
│   │   │   ├── imports.h
│   │   │   ├── imports.idl
│   │   │   ├── makefile
│   │   │   ├── resrpc.h
│   │   │   ├── rpcstrcs.h
│   │   │   └── sources
│   │   ├── server/
│   │   │   ├── cache.c
│   │   │   ├── config.c
│   │   │   ├── dnsmsg.h
│   │   │   ├── dnsrslvr.c
│   │   │   ├── dnsrslvr.def
│   │   │   ├── dnsrslvr.rc
│   │   │   ├── dnsrslvr_s_stub.c
│   │   │   ├── hostfile.c
│   │   │   ├── ip.c
│   │   │   ├── local.h
│   │   │   ├── logit.c
│   │   │   ├── logit.h
│   │   │   ├── makefile
│   │   │   ├── mcast.c
│   │   │   ├── memlog.c
│   │   │   ├── memory.c
│   │   │   ├── ncache.c
│   │   │   ├── notesrv.c
│   │   │   ├── notify.c
│   │   │   ├── ops.c
│   │   │   ├── remote.c
│   │   │   ├── rpc.c
│   │   │   └── sources
│   │   └── dirs
│   ├── server/
│   │   ├── client/
│   │   │   ├── dconvert.c
│   │   │   ├── dnsc_wmi.cpp
│   │   │   ├── dnsc_wmi.h
│   │   │   ├── dnsclip.h
│   │   │   ├── dnscmd.c
│   │   │   ├── dnscmd.rc
│   │   │   ├── dnsrpc_c_stub.c
│   │   │   ├── local.c
│   │   │   ├── makefile
│   │   │   ├── nt4api.c
│   │   │   ├── nt4stub.c
│   │   │   ├── print.c
│   │   │   ├── rconvert.c
│   │   │   ├── remote.c
│   │   │   ├── rpcbind.c
│   │   │   ├── sam.c
│   │   │   ├── sources
│   │   │   ├── stub.c
│   │   │   └── w2kfuncs.c
│   │   ├── dnsperf/
│   │   │   ├── datadns.h
│   │   │   ├── dnsperf.c
│   │   │   ├── dnsperf.def
│   │   │   ├── dnsperf.h
│   │   │   ├── dnsperf.ini
│   │   │   ├── makefile
│   │   │   ├── perfconfig.h
│   │   │   ├── perfutil.c
│   │   │   ├── perfutil.h
│   │   │   ├── readme.txt
│   │   │   ├── sources
│   │   │   └── version.rc
│   │   ├── idl/
│   │   │   ├── dnsrpcp.h
│   │   │   ├── dnssrv.acf
│   │   │   ├── dnssrv.idl
│   │   │   ├── dnssrv4.idl
│   │   │   ├── imports.h
│   │   │   ├── imports.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── samples/
│   │   │   ├── 192.dns
│   │   │   ├── boot
│   │   │   ├── cache.dns
│   │   │   ├── dnsread.txt
│   │   │   ├── dummy.c
│   │   │   ├── makefile
│   │   │   ├── place.dns
│   │   │   └── sources
│   │   ├── server/
│   │   │   ├── aging.c
│   │   │   ├── answer.c
│   │   │   ├── asynctrd.c
│   │   │   ├── boot.c
│   │   │   ├── bootfile.c
│   │   │   ├── client.c
│   │   │   ├── csd.cxx
│   │   │   ├── csd.h
│   │   │   ├── dbase.c
│   │   │   ├── dbase.h
│   │   │   ├── dblook.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dfile.h
│   │   │   ├── dfread.c
│   │   │   ├── dfwrite.c
│   │   │   ├── dns.c
│   │   │   ├── dnsmsg.mc
│   │   │   ├── dnsprocs.h
│   │   │   ├── dnsrpc_s_stub.c
│   │   │   ├── dnssrv.h
│   │   │   ├── dnssrv.rc
│   │   │   ├── dnstest.c
│   │   │   ├── dpart.c
│   │   │   ├── dpart.h
│   │   │   ├── dpartrpc.c
│   │   │   ├── ds.c
│   │   │   ├── ds.h
│   │   │   ├── eventcontrol.c
│   │   │   ├── eventcontrol.h
│   │   │   ├── eventlog.c
│   │   │   ├── except.c
│   │   │   ├── file.c
│   │   │   ├── file.h
│   │   │   ├── heapdbg.c
│   │   │   ├── heapdbg.h
│   │   │   ├── ics.c
│   │   │   ├── lock.c
│   │   │   ├── log.c
│   │   │   ├── makefile
│   │   │   ├── memory.c
│   │   │   ├── memory.h
│   │   │   ├── msginfo.h
│   │   │   ├── name.c
│   │   │   ├── name.h
│   │   │   ├── nameutil.c
│   │   │   ├── nameutil.h
│   │   │   ├── nbstat.c
│   │   │   ├── packet.c
│   │   │   ├── packetq.c
│   │   │   ├── packetq.h
│   │   │   ├── record.c
│   │   │   ├── record.h
│   │   │   ├── recurse.c
│   │   │   ├── recurse.h
│   │   │   ├── registry.c
│   │   │   ├── registry.h
│   │   │   ├── remote.c
│   │   │   ├── rescodes.h
│   │   │   ├── rpc.c
│   │   │   ├── rpccall.c
│   │   │   ├── rpcw2k.c
│   │   │   ├── rpcw2k.h
│   │   │   ├── rrcache.c
│   │   │   ├── rrds.c
│   │   │   ├── rrfile.c
│   │   │   ├── rrflat.c
│   │   │   ├── rrfunc.h
│   │   │   ├── rrlist.c
│   │   │   ├── rrpacket.c
│   │   │   ├── rrrpc.c
│   │   │   ├── rrwire.c
│   │   │   ├── scm.c
│   │   │   ├── sdutl.cxx
│   │   │   ├── sdutl.h
│   │   │   ├── security.c
│   │   │   ├── send.c
│   │   │   ├── socket.c
│   │   │   ├── socket.h
│   │   │   ├── sources
│   │   │   ├── srvcfg.c
│   │   │   ├── srvcfg.h
│   │   │   ├── srvrpc.c
│   │   │   ├── stats.c
│   │   │   ├── stats.h
│   │   │   ├── tcpcon.c
│   │   │   ├── tcpcon.h
│   │   │   ├── tcpsrv.c
│   │   │   ├── thread.c
│   │   │   ├── timeout.c
│   │   │   ├── timeout.h
│   │   │   ├── tombston.c
│   │   │   ├── tree.c
│   │   │   ├── tree.h
│   │   │   ├── udp.c
│   │   │   ├── update.c
│   │   │   ├── update.h
│   │   │   ├── wins.c
│   │   │   ├── wins.h
│   │   │   ├── zone.c
│   │   │   ├── zone.h
│   │   │   ├── zonelist.c
│   │   │   ├── zonepri.c
│   │   │   ├── zonerpc.c
│   │   │   └── zonesec.c
│   │   ├── setup/
│   │   │   ├── dnssetup.c
│   │   │   ├── dnssetup.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── wmi/
│   │   │   ├── doc/
│   │   │   │   ├── dns.vsd
│   │   │   │   ├── dnsprov.mof
│   │   │   │   └── readme.txt
│   │   │   ├── inc/
│   │   │   │   ├── ntrkcomm.h
│   │   │   │   ├── sql_1.h
│   │   │   │   ├── sqleval.h
│   │   │   │   └── sqllex.h
│   │   │   ├── ntrkcomm/
│   │   │   │   ├── genlex.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── ntrkcomm.cpp
│   │   │   │   ├── ntrkcomm.dsp
│   │   │   │   ├── ntrkcomm.dsw
│   │   │   │   ├── opathlex.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── sql_1.cpp
│   │   │   │   ├── sqleval.cpp
│   │   │   │   └── sqllex.cpp
│   │   │   ├── source/
│   │   │   │   ├── afxres.h
│   │   │   │   ├── common.h
│   │   │   │   ├── dconvert.c
│   │   │   │   ├── dnsbase.cpp
│   │   │   │   ├── dnsbase.h
│   │   │   │   ├── dnscache.cpp
│   │   │   │   ├── dnscache.h
│   │   │   │   ├── dnsclip.h
│   │   │   │   ├── dnsdomain.cpp
│   │   │   │   ├── dnsdomain.h
│   │   │   │   ├── dnsdomaindomaincontainment.cpp
│   │   │   │   ├── dnsdomaindomaincontainment.h
│   │   │   │   ├── dnsdomainresourcerecordcontainment.cpp
│   │   │   │   ├── dnsdomainresourcerecordcontainment.h
│   │   │   │   ├── dnsprov.cpp
│   │   │   │   ├── dnsprov.def
│   │   │   │   ├── dnsprov.rc
│   │   │   │   ├── dnsresourcerecord.cpp
│   │   │   │   ├── dnsresourcerecord.h
│   │   │   │   ├── dnsroothints.cpp
│   │   │   │   ├── dnsroothints.h
│   │   │   │   ├── dnsrpcrecord.cpp
│   │   │   │   ├── dnsrpcrecord.h
│   │   │   │   ├── dnsserverdomaincontainment.cpp
│   │   │   │   ├── dnsserverdomaincontainment.h
│   │   │   │   ├── dnsstatistics.cpp
│   │   │   │   ├── dnsstatistics.h
│   │   │   │   ├── dnswmi.h
│   │   │   │   ├── dnswrap.cpp
│   │   │   │   ├── dnswrap.h
│   │   │   │   ├── dnszone.cpp
│   │   │   │   ├── dnszone.h
│   │   │   │   ├── instanceprov.cpp
│   │   │   │   ├── instanceprov.h
│   │   │   │   ├── makefile
│   │   │   │   ├── objectpath.cpp
│   │   │   │   ├── objectpath.h
│   │   │   │   ├── provfactory.cpp
│   │   │   │   ├── provfactory.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── server.h
│   │   │   │   ├── sources
│   │   │   │   ├── ulti.h
│   │   │   │   └── util.cpp
│   │   │   └── dirs
│   │   └── dirs
│   ├── dirs
│   ├── dns_client_{c0777c11-84f6-41e3-9183-484220c5cb13}.sld
│   ├── dns_resolver_{839f89ac-5ad3-4786-b805-7252656d748d}.sld
│   └── dns_server_{d95ffda4-5589-4a30-a507-23d1daaf1e9b}.sld
├── ds/
│   ├── schema/
│   │   ├── ldifs/
│   │   │   ├── sch0.ldf
│   │   │   ├── sch00.ldf
│   │   │   ├── sch1.ldf
│   │   │   ├── sch11.ldf
│   │   │   ├── sch12.ldf
│   │   │   ├── sch13.ldf
│   │   │   ├── sch14.ldf
│   │   │   ├── sch15.ldf
│   │   │   ├── sch16.ldf
│   │   │   ├── sch17.ldf
│   │   │   ├── sch18.ldf
│   │   │   ├── sch19.ldf
│   │   │   ├── sch2.ldf
│   │   │   ├── sch20.ldf
│   │   │   ├── sch21.ldf
│   │   │   ├── sch22.ldf
│   │   │   ├── sch3.ldf
│   │   │   ├── sch4.ldf
│   │   │   ├── sch6.ldf
│   │   │   ├── sch7.ldf
│   │   │   ├── sch8.ldf
│   │   │   └── sch9.ldf
│   │   ├── scripts/
│   │   │   └── dsplspec/
│   │   │       ├── 0401.csv
│   │   │       ├── 0401.inf
│   │   │       ├── 0404.csv
│   │   │       ├── 0404.inf
│   │   │       ├── 0405.csv
│   │   │       ├── 0405.inf
│   │   │       ├── 0406.csv
│   │   │       ├── 0406.inf
│   │   │       ├── 0407.csv
│   │   │       ├── 0407.inf
│   │   │       ├── 0408.csv
│   │   │       ├── 0408.inf
│   │   │       ├── 040b.csv
│   │   │       ├── 040b.inf
│   │   │       ├── 040c.csv
│   │   │       ├── 040c.inf
│   │   │       ├── 040d.csv
│   │   │       ├── 040d.inf
│   │   │       ├── 040e.csv
│   │   │       ├── 040e.inf
│   │   │       ├── 0410.csv
│   │   │       ├── 0410.inf
│   │   │       ├── 0411.csv
│   │   │       ├── 0411.inf
│   │   │       ├── 0412.csv
│   │   │       ├── 0412.inf
│   │   │       ├── 0413.csv
│   │   │       ├── 0413.inf
│   │   │       ├── 0414.csv
│   │   │       ├── 0414.inf
│   │   │       ├── 0415.csv
│   │   │       ├── 0415.inf
│   │   │       ├── 0416.csv
│   │   │       ├── 0416.inf
│   │   │       ├── 0419.csv
│   │   │       ├── 0419.inf
│   │   │       ├── 041d.csv
│   │   │       ├── 041d.inf
│   │   │       ├── 041f.csv
│   │   │       ├── 041f.inf
│   │   │       ├── 0804.csv
│   │   │       ├── 0804.inf
│   │   │       ├── 0816.csv
│   │   │       ├── 0816.inf
│   │   │       ├── 0c0a.csv
│   │   │       ├── 0c0a.inf
│   │   │       ├── 409.csv
│   │   │       ├── 409.inf
│   │   │       ├── 409.loc
│   │   │       ├── combine.vbs
│   │   │       ├── copyinfs.cmd
│   │   │       ├── csv2inf.pl
│   │   │       ├── dcpromo.csv
│   │   │       ├── inf2csv.pl
│   │   │       ├── make-unlocalized-infs.cmd
│   │   │       ├── mkallcsv.cmd
│   │   │       ├── mkcsv.cmd
│   │   │       ├── nuke-display-specifiers.vbs
│   │   │       ├── readme.txt
│   │   │       └── sch2csv.vbs
│   │   ├── makefile
│   │   ├── mkdit.ini
│   │   ├── ntds.dit
│   │   ├── ntdsinst.bat
│   │   ├── oid.xls
│   │   ├── schema.ini
│   │   └── sources
│   ├── src/
│   │   ├── common/
│   │   │   ├── atq/
│   │   │   │   ├── abw.cxx
│   │   │   │   ├── abw.hxx
│   │   │   │   ├── acache.cxx
│   │   │   │   ├── acache.hxx
│   │   │   │   ├── atqdgram.cxx
│   │   │   │   ├── atqendp.cxx
│   │   │   │   ├── atqmain.cxx
│   │   │   │   ├── atqprocs.hxx
│   │   │   │   ├── atqsupp.cxx
│   │   │   │   ├── atqtypes.hxx
│   │   │   │   ├── auxctrs.h
│   │   │   │   ├── dbgutil.h
│   │   │   │   ├── dllmain.cxx
│   │   │   │   ├── dpte.hxx
│   │   │   │   ├── hashtab.cxx
│   │   │   │   ├── hashtab.hxx
│   │   │   │   ├── inetsvcs.h
│   │   │   │   ├── isatq.hxx
│   │   │   │   ├── issched.hxx
│   │   │   │   ├── magic.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── ntdsatq.def
│   │   │   │   ├── ntdsatq.rc
│   │   │   │   ├── pudebug.h
│   │   │   │   ├── readme.txt
│   │   │   │   ├── refb.hxx
│   │   │   │   ├── reftrace.h
│   │   │   │   ├── sched.cxx
│   │   │   │   ├── sched.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── spud.cxx
│   │   │   │   ├── timeout.cxx
│   │   │   │   ├── timer.cxx
│   │   │   │   ├── timer.h
│   │   │   │   ├── tracelog.h
│   │   │   │   └── uspud.h
│   │   │   ├── dscommon/
│   │   │   │   ├── alert.c
│   │   │   │   ├── checkacl.c
│   │   │   │   ├── dbopen.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── dsconfig.c
│   │   │   │   ├── dsexcept.c
│   │   │   │   ├── dsutil.c
│   │   │   │   ├── filelog.c
│   │   │   │   ├── makefile
│   │   │   │   ├── ntutils.c
│   │   │   │   ├── sources
│   │   │   │   └── time.c
│   │   │   ├── dsevent/
│   │   │   │   ├── dsevent.c
│   │   │   │   ├── dslogevt.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── iislib/
│   │   │   │   ├── isdebug.def
│   │   │   │   ├── isplat.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── pudebug.c
│   │   │   │   ├── reftrace.c
│   │   │   │   ├── sources
│   │   │   │   ├── stktrace.c
│   │   │   │   ├── stktrace.h
│   │   │   │   ├── tracelog.c
│   │   │   │   └── win32obj.c
│   │   │   ├── stubs/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── stubs.c
│   │   │   ├── taskq/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── taskq.c
│   │   │   │   ├── tqutest.c
│   │   │   │   └── tqutest.rc
│   │   │   ├── w32topl/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── w32topl.def
│   │   │   │   │   └── w32topl.rc
│   │   │   │   ├── exe/
│   │   │   │   │   ├── apitest.c
│   │   │   │   │   ├── heaptest.c
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── schedtest.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sttest.c
│   │   │   │   │   └── topltest.rc
│   │   │   │   ├── dirs
│   │   │   │   ├── dynarray.c
│   │   │   │   ├── dynarray.h
│   │   │   │   ├── schedman.c
│   │   │   │   ├── schedman.h
│   │   │   │   ├── stalg.c
│   │   │   │   ├── stalg.h
│   │   │   │   ├── stda.c
│   │   │   │   ├── stda.h
│   │   │   │   ├── stheap.c
│   │   │   │   ├── stheap.h
│   │   │   │   ├── toplgrph.c
│   │   │   │   ├── toplgrph.h
│   │   │   │   ├── toplheap.c
│   │   │   │   ├── toplheap.h
│   │   │   │   ├── topllist.c
│   │   │   │   ├── topllist.h
│   │   │   │   ├── toplmst.c
│   │   │   │   ├── toplring.c
│   │   │   │   ├── toplring.h
│   │   │   │   ├── toplutil.c
│   │   │   │   ├── w32topl.c
│   │   │   │   └── w32toplp.h
│   │   │   └── dirs
│   │   ├── idl/
│   │   │   ├── abaux.idl
│   │   │   ├── abprops.h
│   │   │   ├── drs.acf
│   │   │   ├── drs.idl
│   │   │   ├── drs.rsp
│   │   │   ├── drsasync.acf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mdcodes.mc
│   │   │   ├── nspi.acf
│   │   │   ├── nspi.idl
│   │   │   ├── ntdsimp.idl
│   │   │   ├── preidl.h
│   │   │   ├── preidl1.h
│   │   │   ├── preidl2.h
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── c/
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.c
│   │   │   │   └── sources
│   │   │   ├── cxx/
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.cxx
│   │   │   │   └── sources
│   │   │   ├── _entryid.h
│   │   │   ├── _hindex.h
│   │   │   ├── allocaln.h
│   │   │   ├── attids.h
│   │   │   ├── attignor.h
│   │   │   ├── base64.h
│   │   │   ├── bootopt.h
│   │   │   ├── dbglobal.h
│   │   │   ├── dbopen.h
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── dnsresl.h
│   │   │   ├── draadmin.h
│   │   │   ├── draasync.h
│   │   │   ├── draatt.h
│   │   │   ├── dracheck.h
│   │   │   ├── drax400.h
│   │   │   ├── drserr.h
│   │   │   ├── drsuapi.h
│   │   │   ├── dsaalloc.h
│   │   │   ├── dsconfig.h
│   │   │   ├── dsevent.h
│   │   │   ├── dsexcept.h
│   │   │   ├── dsjet.h
│   │   │   ├── dstrace.h
│   │   │   ├── dstrguid.h
│   │   │   ├── dststlog.h
│   │   │   ├── dsutil.h
│   │   │   ├── emsabtag.h
│   │   │   ├── fileno.h
│   │   │   ├── filtypes.h
│   │   │   ├── heurist.h
│   │   │   ├── idltrans.h
│   │   │   ├── ldapagnt.h
│   │   │   ├── mapiperf.h
│   │   │   ├── mbudev.c
│   │   │   ├── mdglobal.h
│   │   │   ├── mdschema.h
│   │   │   ├── msdsmapi.h
│   │   │   ├── msdstag.h
│   │   │   ├── msrpc.h
│   │   │   ├── ndnc.h
│   │   │   ├── nsp_both.h
│   │   │   ├── ntdsa.h
│   │   │   ├── ntdsbsrv.h
│   │   │   ├── ntdsetup.h
│   │   │   ├── ntdsguid.h
│   │   │   ├── ntdsimp.h
│   │   │   ├── ntdskcc.h
│   │   │   ├── ntdspch.h
│   │   │   ├── ntdspchx.h
│   │   │   ├── ntdswarn.h
│   │   │   ├── objids.h
│   │   │   ├── parser.hxx
│   │   │   ├── permit.h
│   │   │   ├── replmarshal.hxx
│   │   │   ├── replstructinfo.hxx
│   │   │   ├── rpcbind.h
│   │   │   ├── samicli2.h
│   │   │   ├── samisrv2.h
│   │   │   ├── taskq.h
│   │   │   ├── w32topl.h
│   │   │   ├── w32toplsched.h
│   │   │   └── w32toplspantree.h
│   │   ├── ism/
│   │   │   ├── client/
│   │   │   │   ├── ism_client.c
│   │   │   │   ├── ismapi.c
│   │   │   │   ├── ismapi.def
│   │   │   │   ├── ismapi.rc
│   │   │   │   ├── ismmidl.c
│   │   │   │   ├── ismtest.c
│   │   │   │   ├── ismtest.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── ism.acf
│   │   │   │   ├── ism.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── common.h
│   │   │   │   └── memory.h
│   │   │   ├── scripts/
│   │   │   │   ├── regsnk.bat
│   │   │   │   ├── smtpreg.vbs
│   │   │   │   └── unregsnk.bat
│   │   │   ├── server/
│   │   │   │   ├── ism_server.c
│   │   │   │   ├── ismapi.cxx
│   │   │   │   ├── ismserv.def
│   │   │   │   ├── ismserv.hxx
│   │   │   │   ├── ismserv.rc
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── pending.cxx
│   │   │   │   ├── service.cxx
│   │   │   │   ├── sources
│   │   │   │   └── transprt.cxx
│   │   │   ├── trnsprts/
│   │   │   │   ├── common/
│   │   │   │   │   ├── ldaplib/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── simlib/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── simism.c
│   │   │   │   │   │   ├── simismt.c
│   │   │   │   │   │   ├── simismt.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── graph.c
│   │   │   │   │   ├── ldapobj.c
│   │   │   │   │   ├── list.c
│   │   │   │   │   ├── memory.c
│   │   │   │   │   ├── route.c
│   │   │   │   │   └── table.c
│   │   │   │   ├── idl/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── smtpsink.idl
│   │   │   │   │   └── sources
│   │   │   │   ├── ip/
│   │   │   │   │   ├── dlltest.c
│   │   │   │   │   ├── ismip.c
│   │   │   │   │   ├── ismip.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── private.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── smtp/
│   │   │   │   │   ├── adsisupp.cxx
│   │   │   │   │   ├── cdosupp.cxx
│   │   │   │   │   ├── dlltest.c
│   │   │   │   │   ├── ismsmtp.c
│   │   │   │   │   ├── ismsmtp.def
│   │   │   │   │   ├── ismsmtp.h
│   │   │   │   │   ├── ismsmtp.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cxx
│   │   │   │   │   ├── support.hxx
│   │   │   │   │   ├── table.c
│   │   │   │   │   └── xmitrecv.cxx
│   │   │   │   ├── smtpsink/
│   │   │   │   │   ├── ismsink1.cpp
│   │   │   │   │   ├── ismsink1.h
│   │   │   │   │   ├── ismsink1.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── smtpsink.cpp
│   │   │   │   │   ├── smtpsink.def
│   │   │   │   │   ├── smtpsink.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── jetback/
│   │   │   ├── idl/
│   │   │   │   ├── imports.h
│   │   │   │   ├── imports.idl
│   │   │   │   ├── jetbak.acf
│   │   │   │   ├── jetbak.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── jetback/
│   │   │   │   ├── dirapi.c
│   │   │   │   ├── jetback.c
│   │   │   │   ├── jetrest.c
│   │   │   │   ├── makefile
│   │   │   │   ├── ntdsbsrv.def
│   │   │   │   ├── snapshot.cxx
│   │   │   │   ├── snapshot.hxx
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── jetbcli/
│   │   │   │   ├── jetbcli.c
│   │   │   │   ├── jetrcli.c
│   │   │   │   ├── makefile
│   │   │   │   ├── ntdsbcli.def
│   │   │   │   ├── ntdsbcli.sld
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── ntdsbmsg/
│   │   │   │   ├── makefile
│   │   │   │   ├── msgdll.rc
│   │   │   │   ├── ntdsbmsg.mc
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── utest/
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── common.c
│   │   │   ├── dirs
│   │   │   ├── jetbak_client.c
│   │   │   ├── jetbak_server.c
│   │   │   ├── jetbp.h
│   │   │   ├── jetbsock.c
│   │   │   ├── local.c
│   │   │   ├── local.h
│   │   │   ├── mxsutil.h
│   │   │   ├── options.h
│   │   │   └── util.h
│   │   ├── kcc/
│   │   │   ├── dll/
│   │   │   │   ├── makefile
│   │   │   │   ├── ntdskcc.def
│   │   │   │   ├── ntdskcc.rc
│   │   │   │   └── sources
│   │   │   ├── sim/
│   │   │   │   ├── schtable/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── schtable.c
│   │   │   │   │   ├── schtable.h
│   │   │   │   │   ├── schtable.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── suite/
│   │   │   │   │   │   ├── 2195/
│   │   │   │   │   │   │   ├── 2195sim/
│   │   │   │   │   │   │   │   └── readme.txt
│   │   │   │   │   │   │   ├── correct/
│   │   │   │   │   │   │   │   ├── bridge1.ldf
│   │   │   │   │   │   │   │   ├── cost.ldf
│   │   │   │   │   │   │   │   ├── gcgc1.ldf
│   │   │   │   │   │   │   │   ├── gcgc2.ldf
│   │   │   │   │   │   │   │   ├── gcgc3.ldf
│   │   │   │   │   │   │   │   ├── hub1.ldf
│   │   │   │   │   │   │   │   ├── msd1.ldf
│   │   │   │   │   │   │   │   ├── msd2.ldf
│   │   │   │   │   │   │   │   ├── msd3.ldf
│   │   │   │   │   │   │   │   ├── nobridges.ldf
│   │   │   │   │   │   │   │   ├── sched1.ldf
│   │   │   │   │   │   │   │   ├── sched2.ldf
│   │   │   │   │   │   │   │   ├── smtp1.ldf
│   │   │   │   │   │   │   │   ├── star100.ldf
│   │   │   │   │   │   │   │   └── trans1.ldf
│   │   │   │   │   │   │   ├── ini/
│   │   │   │   │   │   │   │   ├── bridge1.ini
│   │   │   │   │   │   │   │   ├── cost.ini
│   │   │   │   │   │   │   │   ├── gcgc1.ini
│   │   │   │   │   │   │   │   ├── gcgc2.ini
│   │   │   │   │   │   │   │   ├── gcgc3.ini
│   │   │   │   │   │   │   │   ├── hub1.ini
│   │   │   │   │   │   │   │   ├── msd1.ini
│   │   │   │   │   │   │   │   ├── msd2.ini
│   │   │   │   │   │   │   │   ├── msd3.ini
│   │   │   │   │   │   │   │   ├── nobridges.ini
│   │   │   │   │   │   │   │   ├── sched1.ini
│   │   │   │   │   │   │   │   ├── sched2.ini
│   │   │   │   │   │   │   │   ├── smtp1.ini
│   │   │   │   │   │   │   │   ├── star100.ini
│   │   │   │   │   │   │   │   └── trans1.ini
│   │   │   │   │   │   │   ├── input/
│   │   │   │   │   │   │   │   ├── bridge1.ldf
│   │   │   │   │   │   │   │   ├── cost.ldf
│   │   │   │   │   │   │   │   ├── gcgc1.ldf
│   │   │   │   │   │   │   │   ├── gcgc2.ldf
│   │   │   │   │   │   │   │   ├── gcgc3.ldf
│   │   │   │   │   │   │   │   ├── hub1.ldf
│   │   │   │   │   │   │   │   ├── msd1.ldf
│   │   │   │   │   │   │   │   ├── msd2.ldf
│   │   │   │   │   │   │   │   ├── msd3.ldf
│   │   │   │   │   │   │   │   ├── nobridges.ldf
│   │   │   │   │   │   │   │   ├── sched1.ldf
│   │   │   │   │   │   │   │   ├── sched2.ldf
│   │   │   │   │   │   │   │   ├── smtp1.ldf
│   │   │   │   │   │   │   │   ├── star100.ldf
│   │   │   │   │   │   │   │   └── trans1.ldf
│   │   │   │   │   │   │   ├── whistlersim/
│   │   │   │   │   │   │   │   └── readme.txt
│   │   │   │   │   │   │   ├── makecorrect.pl
│   │   │   │   │   │   │   ├── makeinput.pl
│   │   │   │   │   │   │   └── runtest.pl
│   │   │   │   │   │   ├── ini/
│   │   │   │   │   │   │   ├── bhf.ini
│   │   │   │   │   │   │   ├── bhf.scr
│   │   │   │   │   │   │   ├── bhf1.scr
│   │   │   │   │   │   │   ├── bridge1.ini
│   │   │   │   │   │   │   ├── cost.ini
│   │   │   │   │   │   │   ├── dupconn.ini
│   │   │   │   │   │   │   ├── gcgc1.ini
│   │   │   │   │   │   │   ├── gcgc2.ini
│   │   │   │   │   │   │   ├── gcgc3.ini
│   │   │   │   │   │   │   ├── hub1.ini
│   │   │   │   │   │   │   ├── hub10x1000.ini
│   │   │   │   │   │   │   ├── msd1.ini
│   │   │   │   │   │   │   ├── msd2.ini
│   │   │   │   │   │   │   ├── msd3.ini
│   │   │   │   │   │   │   ├── mysimple.ini
│   │   │   │   │   │   │   ├── nobridges.ini
│   │   │   │   │   │   │   ├── onewaygc.ini
│   │   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   │   ├── sched1.ini
│   │   │   │   │   │   │   ├── sched2.ini
│   │   │   │   │   │   │   ├── smtp1.ini
│   │   │   │   │   │   │   ├── star100.ini
│   │   │   │   │   │   │   ├── star1000.ini
│   │   │   │   │   │   │   ├── star200.ini
│   │   │   │   │   │   │   ├── star300.ini
│   │   │   │   │   │   │   ├── star400.ini
│   │   │   │   │   │   │   ├── star500.ini
│   │   │   │   │   │   │   ├── star600.ini
│   │   │   │   │   │   │   ├── star700.ini
│   │   │   │   │   │   │   ├── star800.ini
│   │   │   │   │   │   │   └── trans1.ini
│   │   │   │   │   │   ├── whistler/
│   │   │   │   │   │   │   ├── correct/
│   │   │   │   │   │   │   │   ├── bridge1.ldf
│   │   │   │   │   │   │   │   ├── cost.ldf
│   │   │   │   │   │   │   │   ├── gcgc1.ldf
│   │   │   │   │   │   │   │   ├── gcgc2.ldf
│   │   │   │   │   │   │   │   ├── gcgc3.ldf
│   │   │   │   │   │   │   │   ├── hub1.ldf
│   │   │   │   │   │   │   │   ├── msd1.ldf
│   │   │   │   │   │   │   │   ├── msd2.ldf
│   │   │   │   │   │   │   │   ├── msd3.ldf
│   │   │   │   │   │   │   │   ├── mysimple.ldf
│   │   │   │   │   │   │   │   ├── nobridges.ldf
│   │   │   │   │   │   │   │   ├── onewaygc.ldf
│   │   │   │   │   │   │   │   ├── sched1.ldf
│   │   │   │   │   │   │   │   ├── sched2.ldf
│   │   │   │   │   │   │   │   ├── smtp1.ldf
│   │   │   │   │   │   │   │   ├── star100.ldf
│   │   │   │   │   │   │   │   ├── star200.ldf
│   │   │   │   │   │   │   │   ├── star300.ldf
│   │   │   │   │   │   │   │   └── trans1.ldf
│   │   │   │   │   │   │   ├── ini/
│   │   │   │   │   │   │   │   ├── bridge1.ini
│   │   │   │   │   │   │   │   ├── cost.ini
│   │   │   │   │   │   │   │   ├── gcgc1.ini
│   │   │   │   │   │   │   │   ├── gcgc2.ini
│   │   │   │   │   │   │   │   ├── gcgc3.ini
│   │   │   │   │   │   │   │   ├── hub1.ini
│   │   │   │   │   │   │   │   ├── msd1.ini
│   │   │   │   │   │   │   │   ├── msd2.ini
│   │   │   │   │   │   │   │   ├── msd3.ini
│   │   │   │   │   │   │   │   ├── mysimple.ini
│   │   │   │   │   │   │   │   ├── nobridges.ini
│   │   │   │   │   │   │   │   ├── onewaygc.ini
│   │   │   │   │   │   │   │   ├── sched1.ini
│   │   │   │   │   │   │   │   ├── sched2.ini
│   │   │   │   │   │   │   │   ├── smtp1.ini
│   │   │   │   │   │   │   │   ├── star100.ini
│   │   │   │   │   │   │   │   ├── star200.ini
│   │   │   │   │   │   │   │   ├── star300.ini
│   │   │   │   │   │   │   │   └── trans1.ini
│   │   │   │   │   │   │   ├── makecorrect.pl
│   │   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   │   └── runtest.pl
│   │   │   │   │   │   └── readme.txt
│   │   │   │   │   ├── bridgeh.ini
│   │   │   │   │   ├── ldif.scr
│   │   │   │   │   ├── regress.scr
│   │   │   │   │   ├── route.ini
│   │   │   │   │   ├── simple.ini
│   │   │   │   │   └── simpleo.ldf
│   │   │   │   ├── buildcfg.c
│   │   │   │   ├── buildcfg.h
│   │   │   │   ├── buildmak.c
│   │   │   │   ├── dir.c
│   │   │   │   ├── dir.h
│   │   │   │   ├── eval.c
│   │   │   │   ├── kccsim.c
│   │   │   │   ├── kccsim.h
│   │   │   │   ├── kccsim.rc
│   │   │   │   ├── ldif.c
│   │   │   │   ├── ldif.h
│   │   │   │   ├── makefile
│   │   │   │   ├── msg.mc
│   │   │   │   ├── runkcc.cxx
│   │   │   │   ├── schgen.cmd
│   │   │   │   ├── schmap.c
│   │   │   │   ├── schmap.h
│   │   │   │   ├── simdsapi.c
│   │   │   │   ├── simism.c
│   │   │   │   ├── simlsa.c
│   │   │   │   ├── simmd.h
│   │   │   │   ├── simmderr.c
│   │   │   │   ├── simmdnam.c
│   │   │   │   ├── simmdrd.c
│   │   │   │   ├── simmdrep.c
│   │   │   │   ├── simmdwt.c
│   │   │   │   ├── simtime.c
│   │   │   │   ├── simtime.h
│   │   │   │   ├── sources
│   │   │   │   ├── state.c
│   │   │   │   ├── state.h
│   │   │   │   ├── user.c
│   │   │   │   ├── user.h
│   │   │   │   ├── util.c
│   │   │   │   └── util.h
│   │   │   ├── dirs
│   │   │   ├── kcc.hxx
│   │   │   ├── kccbridge.cxx
│   │   │   ├── kccbridge.hxx
│   │   │   ├── kcccache.cxx
│   │   │   ├── kcccache.hxx
│   │   │   ├── kccconn.cxx
│   │   │   ├── kccconn.hxx
│   │   │   ├── kcccref.cxx
│   │   │   ├── kcccref.hxx
│   │   │   ├── kccdsa.cxx
│   │   │   ├── kccdsa.hxx
│   │   │   ├── kccduapi.cxx
│   │   │   ├── kccduapi.hxx
│   │   │   ├── kccdynar.cxx
│   │   │   ├── kccdynar.hxx
│   │   │   ├── kcclink.cxx
│   │   │   ├── kcclink.hxx
│   │   │   ├── kccmain.cxx
│   │   │   ├── kccnctl.cxx
│   │   │   ├── kccnctl.hxx
│   │   │   ├── kccsconn.cxx
│   │   │   ├── kccsconn.hxx
│   │   │   ├── kccsite.cxx
│   │   │   ├── kccsite.hxx
│   │   │   ├── kccsitelink.cxx
│   │   │   ├── kccsitelink.hxx
│   │   │   ├── kccstale.cxx
│   │   │   ├── kccstale.hxx
│   │   │   ├── kccstetl.cxx
│   │   │   ├── kccstetl.hxx
│   │   │   ├── kcctask.cxx
│   │   │   ├── kcctask.hxx
│   │   │   ├── kcctools.cxx
│   │   │   ├── kcctools.hxx
│   │   │   ├── kcctopl.cxx
│   │   │   ├── kcctopl.hxx
│   │   │   ├── kcctrans.cxx
│   │   │   ├── kcctrans.hxx
│   │   │   ├── kccwalg.cxx
│   │   │   └── kccwalg.hxx
│   │   ├── ldap/
│   │   │   ├── client/
│   │   │   │   ├── dnfilter/
│   │   │   │   │   ├── ber.h
│   │   │   │   │   ├── berdump.c
│   │   │   │   │   ├── cblist.h
│   │   │   │   │   ├── cbridge.h
│   │   │   │   │   ├── crv.h
│   │   │   │   │   ├── dynarray.h
│   │   │   │   │   ├── emaccept.cpp
│   │   │   │   │   ├── emrecv.cpp
│   │   │   │   │   ├── emsend.cpp
│   │   │   │   │   ├── gkwsock.cpp
│   │   │   │   │   ├── gkwsock.h
│   │   │   │   │   ├── h225.asn
│   │   │   │   │   ├── h225pp.h
│   │   │   │   │   ├── h235.asn
│   │   │   │   │   ├── h245.asn
│   │   │   │   │   ├── h245info.h
│   │   │   │   │   ├── h245pp.h
│   │   │   │   │   ├── h323asn1.h
│   │   │   │   │   ├── h323ics.dsw
│   │   │   │   │   ├── h323ics.h
│   │   │   │   │   ├── h323icsp.h
│   │   │   │   │   ├── iocompl.h
│   │   │   │   │   ├── ldap.asn
│   │   │   │   │   ├── ldap.c
│   │   │   │   │   ├── ldap.h
│   │   │   │   │   ├── ldappx.cpp
│   │   │   │   │   ├── ldappx.h
│   │   │   │   │   ├── logchan.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── main.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mkldap.cmd
│   │   │   │   │   ├── ovioctx.h
│   │   │   │   │   ├── portmgmt.cpp
│   │   │   │   │   ├── portmgmt.h
│   │   │   │   │   ├── q931defs.h
│   │   │   │   │   ├── q931info.h
│   │   │   │   │   ├── q931io.h
│   │   │   │   │   ├── q931msg.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sockinfo.cpp
│   │   │   │   │   ├── sockinfo.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   ├── util.h
│   │   │   │   │   └── version.rc
│   │   │   │   ├── test/
│   │   │   │   │   ├── ldapsrch.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── testldap.c
│   │   │   │   ├── testprogs/
│   │   │   │   │   ├── bertest/
│   │   │   │   │   │   ├── bertest.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── repl.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── bindtest/
│   │   │   │   │   │   ├── bindtest.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── certtest/
│   │   │   │   │   │   ├── certtest.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── new.c
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── cisco/
│   │   │   │   │   │   ├── gss.c
│   │   │   │   │   │   └── ibm.c
│   │   │   │   │   ├── crossforest/
│   │   │   │   │   │   ├── crossforest.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── digest/
│   │   │   │   │   │   └── digest.c
│   │   │   │   │   ├── dns/
│   │   │   │   │   │   └── dns.cpp
│   │   │   │   │   ├── explode/
│   │   │   │   │   │   └── explode.c
│   │   │   │   │   ├── extended/
│   │   │   │   │   │   └── extend.c
│   │   │   │   │   ├── filtertest/
│   │   │   │   │   │   ├── filter.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── ibm/
│   │   │   │   │   │   └── ibm.c
│   │   │   │   │   ├── kdamour/
│   │   │   │   │   │   └── test.cpp
│   │   │   │   │   ├── pipes/
│   │   │   │   │   │   └── pipe.c
│   │   │   │   │   ├── tls/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── tls.c
│   │   │   │   │   ├── transact/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── transact.c
│   │   │   │   │   └── unsolicited/
│   │   │   │   │       └── unsol.c
│   │   │   │   ├── _ldap_client_component_description.htm
│   │   │   │   ├── abandon.cxx
│   │   │   │   ├── add.cxx
│   │   │   │   ├── attrib.cxx
│   │   │   │   ├── autorec.cxx
│   │   │   │   ├── bind.cxx
│   │   │   │   ├── cache.cxx
│   │   │   │   ├── compare.cxx
│   │   │   │   ├── controls.cxx
│   │   │   │   ├── cstream.cxx
│   │   │   │   ├── cstream.hxx
│   │   │   │   ├── debug.h
│   │   │   │   ├── decode.cxx
│   │   │   │   ├── default.cxx
│   │   │   │   ├── delete.cxx
│   │   │   │   ├── extend.cxx
│   │   │   │   ├── getset.cxx
│   │   │   │   ├── globals.h
│   │   │   │   ├── initterm.cxx
│   │   │   │   ├── ldap_client_{78cccc39-725b-4163-b4c7-756e7bdf04b7}.sld
│   │   │   │   ├── ldapber.cxx
│   │   │   │   ├── ldapber.hxx
│   │   │   │   ├── ldapp.h
│   │   │   │   ├── ldapp2.hxx
│   │   │   │   ├── ldapstr.h
│   │   │   │   ├── lmacros.h
│   │   │   │   ├── makefile
│   │   │   │   ├── modify.cxx
│   │   │   │   ├── names.cxx
│   │   │   │   ├── newber.cxx
│   │   │   │   ├── open.cxx
│   │   │   │   ├── paged.cxx
│   │   │   │   ├── parse.cxx
│   │   │   │   ├── ping.cxx
│   │   │   │   ├── precomp.h
│   │   │   │   ├── receive.cxx
│   │   │   │   ├── referral.cxx
│   │   │   │   ├── rename.cxx
│   │   │   │   ├── request.cxx
│   │   │   │   ├── results.cxx
│   │   │   │   ├── search.cxx
│   │   │   │   ├── security.cxx
│   │   │   │   ├── send.cxx
│   │   │   │   ├── sort.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── srchenc.cxx
│   │   │   │   ├── starttls.cxx
│   │   │   │   ├── subord.cxx
│   │   │   │   ├── transact.cxx
│   │   │   │   ├── unbind.cxx
│   │   │   │   ├── utf8.cxx
│   │   │   │   ├── util.cxx
│   │   │   │   ├── win9x.cxx
│   │   │   │   ├── wldap32.def
│   │   │   │   └── wldap32.rc
│   │   │   ├── netmon_parser/
│   │   │   │   ├── bhp025.def
│   │   │   │   ├── ldap.asn
│   │   │   │   ├── ldap.c
│   │   │   │   ├── ldap.h
│   │   │   │   ├── ldap.rc
│   │   │   │   ├── ldap_att.c
│   │   │   │   ├── ldap_ber.c
│   │   │   │   ├── ldap_tags.c
│   │   │   │   ├── ldapdata.c
│   │   │   │   ├── ldapinit.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── ntdsa/
│   │   │   ├── boot/
│   │   │   │   ├── addobj.cxx
│   │   │   │   ├── inicache.cxx
│   │   │   │   ├── install.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── parseini.cxx
│   │   │   │   └── sources
│   │   │   ├── dblayer/
│   │   │   │   ├── dbcache.c
│   │   │   │   ├── dbconstr.c
│   │   │   │   ├── dbescrow.c
│   │   │   │   ├── dbeval.c
│   │   │   │   ├── dbfilter.c
│   │   │   │   ├── dbindex.c
│   │   │   │   ├── dbinit.c
│   │   │   │   ├── dbintrnl.h
│   │   │   │   ├── dbisam.c
│   │   │   │   ├── dbjetex.c
│   │   │   │   ├── dblink.c
│   │   │   │   ├── dbmeta.c
│   │   │   │   ├── dbobj.c
│   │   │   │   ├── dbprop.c
│   │   │   │   ├── dbsearch.c
│   │   │   │   ├── dbsetup.c
│   │   │   │   ├── dbsubj.c
│   │   │   │   ├── dbsyntax.c
│   │   │   │   ├── dbtools.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.old
│   │   │   │   └── sources
│   │   │   ├── dll/
│   │   │   │   ├── dsa.def
│   │   │   │   ├── makefile
│   │   │   │   ├── ntdsa.mof
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── dra/
│   │   │   │   ├── addsid.c
│   │   │   │   ├── dir.msg
│   │   │   │   ├── draasync.c
│   │   │   │   ├── drachkpt.c
│   │   │   │   ├── dracrypt.c
│   │   │   │   ├── drademot.c
│   │   │   │   ├── dradir.c
│   │   │   │   ├── draerror.c
│   │   │   │   ├── draexist.c
│   │   │   │   ├── dragtchg.c
│   │   │   │   ├── drainfo.c
│   │   │   │   ├── drainit.c
│   │   │   │   ├── drainst.c
│   │   │   │   ├── dramail.c
│   │   │   │   ├── dramderr.c
│   │   │   │   ├── drameta.c
│   │   │   │   ├── dramsg.c
│   │   │   │   ├── drancadd.c
│   │   │   │   ├── drancdel.c
│   │   │   │   ├── drancrep.c
│   │   │   │   ├── drarfmod.c
│   │   │   │   ├── drarpc.c
│   │   │   │   ├── drasch.c
│   │   │   │   ├── draserv.c
│   │   │   │   ├── drasync.c
│   │   │   │   ├── draupdrr.c
│   │   │   │   ├── drauptod.c
│   │   │   │   ├── drautil.c
│   │   │   │   ├── gclogon.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.old
│   │   │   │   ├── ntdsapi.c
│   │   │   │   ├── remove.c
│   │   │   │   ├── rules.mk
│   │   │   │   ├── script.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── spnop.c
│   │   │   │   └── win32dep.mk
│   │   │   ├── drsserv/
│   │   │   │   ├── drs_server.c
│   │   │   │   ├── drs_wclient.c
│   │   │   │   ├── drsuapi.c
│   │   │   │   ├── idlnotif.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.old
│   │   │   │   └── sources
│   │   │   ├── exe/
│   │   │   │   ├── dsatest.c
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── include/
│   │   │   │   ├── anchor.h
│   │   │   │   ├── bhcache.h
│   │   │   │   ├── checkacl.h
│   │   │   │   ├── cracknam.h
│   │   │   │   ├── direrr.h
│   │   │   │   ├── dirty.h
│   │   │   │   ├── dominfo.h
│   │   │   │   ├── draconstr.h
│   │   │   │   ├── draerror.h
│   │   │   │   ├── dramail.h
│   │   │   │   ├── drameta.h
│   │   │   │   ├── drametap.h
│   │   │   │   ├── drancrep.h
│   │   │   │   ├── drarpc.h
│   │   │   │   ├── drasch.h
│   │   │   │   ├── drauptod.h
│   │   │   │   ├── drautil.h
│   │   │   │   ├── drsdra.h
│   │   │   │   ├── dsaapi.h
│   │   │   │   ├── dsastubs.h
│   │   │   │   ├── dsatools.h
│   │   │   │   ├── dstaskq.h
│   │   │   │   ├── dswait.h
│   │   │   │   ├── gcverify.h
│   │   │   │   ├── hiertab.h
│   │   │   │   ├── lht.h
│   │   │   │   ├── magicdnt.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mappings.h
│   │   │   │   ├── mdlocal.h
│   │   │   │   ├── nlwrap.h
│   │   │   │   ├── ntdscriptexec.h
│   │   │   │   ├── ntdsctr.h
│   │   │   │   ├── pek.h
│   │   │   │   ├── prefix.h
│   │   │   │   ├── samlogon.h
│   │   │   │   ├── samwrite.h
│   │   │   │   ├── scache.h
│   │   │   │   ├── schgen.hxx
│   │   │   │   ├── sdprop.h
│   │   │   │   ├── servinfo.h
│   │   │   │   ├── usn.h
│   │   │   │   ├── xdommove.h
│   │   │   │   └── xrefpro.h
│   │   │   ├── ldap/
│   │   │   │   ├── ber.hxx
│   │   │   │   ├── cache.hxx
│   │   │   │   ├── command.cxx
│   │   │   │   ├── connect.cxx
│   │   │   │   ├── connect.hxx
│   │   │   │   ├── const.hxx
│   │   │   │   ├── decode.cxx
│   │   │   │   ├── encode.cxx
│   │   │   │   ├── globals.cxx
│   │   │   │   ├── globals.hxx
│   │   │   │   ├── init.cxx
│   │   │   │   ├── ldap.cxx
│   │   │   │   ├── ldapber.cxx
│   │   │   │   ├── ldapconv.cxx
│   │   │   │   ├── ldapconv.hxx
│   │   │   │   ├── ldapcore.cxx
│   │   │   │   ├── ldapcore.hxx
│   │   │   │   ├── ldapproc.hxx
│   │   │   │   ├── ldapsvr.hxx
│   │   │   │   ├── ldaptype.hxx
│   │   │   │   ├── limits.cxx
│   │   │   │   ├── limits.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.cxx
│   │   │   │   ├── request.cxx
│   │   │   │   ├── request.hxx
│   │   │   │   ├── secure.cxx
│   │   │   │   ├── secure.hxx
│   │   │   │   ├── sortlocales.c
│   │   │   │   ├── sources
│   │   │   │   ├── userdata.cxx
│   │   │   │   └── userdata.hxx
│   │   │   ├── mkdit/
│   │   │   │   ├── createdb.cxx
│   │   │   │   ├── genh.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mkdit.cxx
│   │   │   │   ├── mkhdr.cxx
│   │   │   │   ├── schema.cxx
│   │   │   │   ├── schema.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── stubs.c
│   │   │   │   └── version.rc
│   │   │   ├── nspis/
│   │   │   │   ├── abbind.c
│   │   │   │   ├── abdefs.h
│   │   │   │   ├── abnameid.c
│   │   │   │   ├── absearch.c
│   │   │   │   ├── abserv.c
│   │   │   │   ├── abserv.h
│   │   │   │   ├── abtools.c
│   │   │   │   ├── details.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.old
│   │   │   │   ├── modprop.c
│   │   │   │   ├── nspi_server.c
│   │   │   │   ├── nspnotif.c
│   │   │   │   ├── nspserv.c
│   │   │   │   └── sources
│   │   │   ├── pek/
│   │   │   │   ├── makefile
│   │   │   │   ├── pek.c
│   │   │   │   └── sources
│   │   │   ├── sdprop/
│   │   │   │   ├── makefile
│   │   │   │   ├── propdmon.c
│   │   │   │   ├── propq.c
│   │   │   │   ├── sdpgate.c
│   │   │   │   ├── sdpint.h
│   │   │   │   └── sources
│   │   │   ├── src/
│   │   │   │   ├── cracknam.c
│   │   │   │   ├── dbdump.c
│   │   │   │   ├── deltree.cxx
│   │   │   │   ├── dominfo.c
│   │   │   │   ├── dsamain.c
│   │   │   │   ├── dsanotif.c
│   │   │   │   ├── dsatools.c
│   │   │   │   ├── dstaskq.c
│   │   │   │   ├── dstrace.c
│   │   │   │   ├── fpoclean.c
│   │   │   │   ├── gcverify.c
│   │   │   │   ├── gtcache.c
│   │   │   │   ├── hiertab.c
│   │   │   │   ├── imperson.c
│   │   │   │   ├── lht.c
│   │   │   │   ├── linkclean.c
│   │   │   │   ├── loopback.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.old
│   │   │   │   ├── mappings.c
│   │   │   │   ├── mapspn.c
│   │   │   │   ├── mdadd.c
│   │   │   │   ├── mdbind.c
│   │   │   │   ├── mdcomp.c
│   │   │   │   ├── mdctrl.c
│   │   │   │   ├── mddebug.c
│   │   │   │   ├── mddel.c
│   │   │   │   ├── mddit.c
│   │   │   │   ├── mderror.c
│   │   │   │   ├── mdfind.c
│   │   │   │   ├── mdinidsa.c
│   │   │   │   ├── mdlist.c
│   │   │   │   ├── mdmod.c
│   │   │   │   ├── mdmoddn.c
│   │   │   │   ├── mdname.c
│   │   │   │   ├── mdndnc.c
│   │   │   │   ├── mdnotify.c
│   │   │   │   ├── mdread.c
│   │   │   │   ├── mdsearch.c
│   │   │   │   ├── mdupdate.c
│   │   │   │   ├── msrpc.c
│   │   │   │   ├── nlwrap.c
│   │   │   │   ├── oidconv.c
│   │   │   │   ├── parsedn.c
│   │   │   │   ├── permit.c
│   │   │   │   ├── phantom.c
│   │   │   │   ├── refcount.c
│   │   │   │   ├── rules.mk
│   │   │   │   ├── samcache.c
│   │   │   │   ├── samdsply.c
│   │   │   │   ├── samlogon.cxx
│   │   │   │   ├── samwrite.c
│   │   │   │   ├── scache.c
│   │   │   │   ├── scchk.c
│   │   │   │   ├── schash.c
│   │   │   │   ├── secadmin.c
│   │   │   │   ├── servinfo.c
│   │   │   │   ├── sources
│   │   │   │   ├── version.txt
│   │   │   │   └── xdommove.c
│   │   │   ├── xdsserv/
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── ntdsapi/
│   │   │   ├── win95/
│   │   │   │   ├── apibuff.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt4/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── addsid.c
│   │   │   ├── bind.c
│   │   │   ├── bind.h
│   │   │   ├── cracknam.c
│   │   │   ├── dcinfo.c
│   │   │   ├── dirs
│   │   │   ├── drs_client.c
│   │   │   ├── dsdebug.c
│   │   │   ├── dsdebug.h
│   │   │   ├── dsrsa.c
│   │   │   ├── dsrsa.h
│   │   │   ├── exscript.c
│   │   │   ├── main.c
│   │   │   ├── ntdsapi.def
│   │   │   ├── ntdsmidl.c
│   │   │   ├── parsedn.c
│   │   │   ├── rdn.c
│   │   │   ├── remove.c
│   │   │   ├── replica.c
│   │   │   ├── schguid.c
│   │   │   ├── siteinfo.c
│   │   │   ├── spn.c
│   │   │   ├── tlog.c
│   │   │   ├── tlog.h
│   │   │   ├── util.c
│   │   │   ├── util.h
│   │   │   └── version.rc
│   │   ├── sam/
│   │   │   ├── client/
│   │   │   │   ├── bind.c
│   │   │   │   ├── dllentry.c
│   │   │   │   ├── makefile
│   │   │   │   ├── password.c
│   │   │   │   ├── sam_client_.htm
│   │   │   │   ├── sam_client_{3fa38249-9c04-42eb-a242-5f93317de969}.sld
│   │   │   │   ├── sam_rev.rc
│   │   │   │   ├── samclip.h
│   │   │   │   ├── samlib.def
│   │   │   │   ├── samrpc_c_stub.c
│   │   │   │   ├── sources
│   │   │   │   ├── tchgpwd.c
│   │   │   │   ├── tconnect.c
│   │   │   │   ├── tdisplay.c
│   │   │   │   ├── temp.c
│   │   │   │   ├── tmachine.c
│   │   │   │   ├── tmultipl.c
│   │   │   │   ├── toempass.c
│   │   │   │   ├── tsamobj.c
│   │   │   │   ├── tshut.c
│   │   │   │   └── wrappers.c
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── samcli.acf
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   ├── recovery/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── samrestore/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── dirs
│   │   │   │   ├── enckey.c
│   │   │   │   ├── enckey.h
│   │   │   │   ├── recmem.c
│   │   │   │   ├── recmem.h
│   │   │   │   ├── recovery.c
│   │   │   │   └── wxcli.c
│   │   │   ├── ntdsupg/
│   │   │   │   ├── makefile
│   │   │   │   ├── msgs.mc
│   │   │   │   ├── ntdsupg.c
│   │   │   │   ├── ntdsupg.def
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── server/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── samsrv.def
│   │   │   │   │   ├── samsrv.mof
│   │   │   │   │   ├── samsrv.prf
│   │   │   │   │   └── sources
│   │   │   │   ├── dsupgrad/
│   │   │   │   │   ├── convert.cxx
│   │   │   │   │   ├── convobj.cxx
│   │   │   │   │   ├── convobj.hxx
│   │   │   │   │   ├── dsupgrad.c
│   │   │   │   │   ├── event.hxx
│   │   │   │   │   ├── interfac.c
│   │   │   │   │   ├── interfc1.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── trace.hxx
│   │   │   │   │   ├── util.h
│   │   │   │   │   └── version.rc
│   │   │   │   ├── accounts.txt
│   │   │   │   ├── alias.c
│   │   │   │   ├── almember.c
│   │   │   │   ├── assert.c
│   │   │   │   ├── attr.c
│   │   │   │   ├── bldsam3.c
│   │   │   │   ├── close.c
│   │   │   │   ├── context.c
│   │   │   │   ├── credman.cxx
│   │   │   │   ├── dbgutil.c
│   │   │   │   ├── dbgutilp.h
│   │   │   │   ├── dirs
│   │   │   │   ├── display.c
│   │   │   │   ├── domain.c
│   │   │   │   ├── dsbackup.c
│   │   │   │   ├── dsdomain.c
│   │   │   │   ├── dsdomain.h
│   │   │   │   ├── dsdsply.c
│   │   │   │   ├── dsdsply.h
│   │   │   │   ├── dslayer.c
│   │   │   │   ├── dslayer.h
│   │   │   │   ├── dsmember.c
│   │   │   │   ├── dsmember.h
│   │   │   │   ├── dsmodify.c
│   │   │   │   ├── dsrmpwd.c
│   │   │   │   ├── dsutil.c
│   │   │   │   ├── dsutilp.h
│   │   │   │   ├── enckey.c
│   │   │   │   ├── enckey.h
│   │   │   │   ├── enum.c
│   │   │   │   ├── extsid.c
│   │   │   │   ├── gclookup.c
│   │   │   │   ├── gentab2.c
│   │   │   │   ├── global.c
│   │   │   │   ├── group.c
│   │   │   │   ├── lock.c
│   │   │   │   ├── log.c
│   │   │   │   ├── lsathunk.h
│   │   │   │   ├── nametbl.c
│   │   │   │   ├── notify.c
│   │   │   │   ├── notify.h
│   │   │   │   ├── ntdsguid.c
│   │   │   │   ├── oldstub.c
│   │   │   │   ├── pek.c
│   │   │   │   ├── promote.c
│   │   │   │   ├── ridmgr.c
│   │   │   │   ├── ridmgr.h
│   │   │   │   ├── rng.c
│   │   │   │   ├── rng.h
│   │   │   │   ├── rundown.c
│   │   │   │   ├── sam_rev.rc
│   │   │   │   ├── sam_server_.htm
│   │   │   │   ├── sam_server_{f2969c49-b484-4485-b3b0-b908da73cebb}.sld
│   │   │   │   ├── samaudit.c
│   │   │   │   ├── samifree.c
│   │   │   │   ├── sampmsgs.mc
│   │   │   │   ├── samrpc_s_stub.c
│   │   │   │   ├── samsrvp.h
│   │   │   │   ├── samss.c
│   │   │   │   ├── samtrace.c
│   │   │   │   ├── samtrace.h
│   │   │   │   ├── sdcache.c
│   │   │   │   ├── sdconvrt.c
│   │   │   │   ├── sdconvrt.h
│   │   │   │   ├── secdescr.c
│   │   │   │   ├── security.c
│   │   │   │   ├── server.c
│   │   │   │   ├── site.c
│   │   │   │   ├── string.c
│   │   │   │   ├── syskey.c
│   │   │   │   ├── upgrade.c
│   │   │   │   ├── user.c
│   │   │   │   ├── usrlogon.c
│   │   │   │   ├── usrparms.c
│   │   │   │   ├── usrprop.c
│   │   │   │   ├── usrprop.h
│   │   │   │   └── utility.c
│   │   │   ├── test/
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── samdrt.cmd
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   └── dirs
│   │   ├── test/
│   │   │   ├── crack/
│   │   │   │   ├── crack.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── ldaprepltest/
│   │   │   │   ├── auth.c
│   │   │   │   ├── auth.h
│   │   │   │   ├── ldaprepltest.hpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── replcompare.cpp
│   │   │   │   ├── replcompare.hpp
│   │   │   │   ├── sources
│   │   │   │   ├── testmarshaler.cpp
│   │   │   │   ├── testrange.cpp
│   │   │   │   ├── testrpcspoof.cpp
│   │   │   │   ├── testsingle.cpp
│   │   │   │   ├── testxml.cpp
│   │   │   │   └── version.rc
│   │   │   ├── mangle/
│   │   │   │   ├── makefile
│   │   │   │   ├── mangle.c
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── replctrl/
│   │   │   │   ├── makefile
│   │   │   │   ├── replctrl.c
│   │   │   │   ├── replctrl.h
│   │   │   │   ├── replctrltest.c
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── spn/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── testspn.c
│   │   │   │   └── version.rc
│   │   │   └── dirs
│   │   ├── util/
│   │   │   ├── aclguids/
│   │   │   │   ├── aclguids.c
│   │   │   │   ├── base64.c
│   │   │   │   ├── guidcache.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── util.c
│   │   │   │   ├── util.h
│   │   │   │   └── version.rc
│   │   │   ├── base64/
│   │   │   │   ├── base64.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── bootopt/
│   │   │   │   ├── exe/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── lib/
│   │   │   │   │   ├── common.c
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── intel.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nonintel.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── dirs
│   │   │   │   └── readme.txt
│   │   │   ├── clntutl/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── cfgstore.hxx
│   │   │   │   │   ├── evtlog.hxx
│   │   │   │   │   ├── excpt.hxx
│   │   │   │   │   ├── helper.h
│   │   │   │   │   └── thrdmgr.hxx
│   │   │   │   ├── src/
│   │   │   │   │   ├── cfgstore.cxx
│   │   │   │   │   ├── evtlog.cxx
│   │   │   │   │   ├── helper.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── thrdmgr.cxx
│   │   │   │   └── dirs
│   │   │   ├── convdn/
│   │   │   │   ├── convdn.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── csvds/
│   │   │   │   ├── _csv_directory_exchange_utility_component_description.htm
│   │   │   │   ├── csv_directory_exchange_utility_{3a4476e5-2ace-4adf-bbc5-5b86a14605ef}.sld
│   │   │   │   ├── csvde.hxx
│   │   │   │   ├── error.hxx
│   │   │   │   ├── export.cxx
│   │   │   │   ├── export.hxx
│   │   │   │   ├── import.cxx
│   │   │   │   ├── import.hxx
│   │   │   │   ├── lexer.cxx
│   │   │   │   ├── lexer.hxx
│   │   │   │   ├── main.cxx
│   │   │   │   ├── main.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── msg.mc
│   │   │   │   ├── samcheck.cxx
│   │   │   │   ├── samcheck.hxx
│   │   │   │   ├── samrestrict.h
│   │   │   │   ├── sources
│   │   │   │   ├── utils.cxx
│   │   │   │   ├── utils.hxx
│   │   │   │   └── version.rc
│   │   │   ├── dbdump/
│   │   │   │   ├── dbdump.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.old
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── dcdiag/
│   │   │   │   ├── common/
│   │   │   │   │   ├── bindings.c
│   │   │   │   │   ├── events.c
│   │   │   │   │   ├── ldaputil.c
│   │   │   │   │   ├── list.c
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msg.mc
│   │   │   │   │   ├── print.c
│   │   │   │   │   ├── registry.c
│   │   │   │   │   └── sources
│   │   │   │   ├── dns/
│   │   │   │   │   ├── dnsmain.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── ds/
│   │   │   │   │   ├── dcma.c
│   │   │   │   │   ├── dstestcm.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── obsc.c
│   │   │   │   │   ├── repair.c
│   │   │   │   │   ├── rid.c
│   │   │   │   │   ├── services.c
│   │   │   │   │   └── sources
│   │   │   │   ├── example/
│   │   │   │   │   ├── example.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── exe/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── strings.rc
│   │   │   │   │   └── version.rc
│   │   │   │   ├── frs/
│   │   │   │   │   ├── frsevent.c
│   │   │   │   │   ├── kccevent.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── sysevent.c
│   │   │   │   ├── include/
│   │   │   │   │   ├── alltests.h
│   │   │   │   │   ├── dcdiag.h
│   │   │   │   │   ├── dstest.h
│   │   │   │   │   ├── ldaputil.h
│   │   │   │   │   ├── list.h
│   │   │   │   │   ├── repl.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── utils.h
│   │   │   │   ├── repl/
│   │   │   │   │   ├── initial.c
│   │   │   │   │   ├── intersite.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── objects.c
│   │   │   │   │   ├── roles.c
│   │   │   │   │   ├── security.c
│   │   │   │   │   ├── servers.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── topology.c
│   │   │   │   └── dirs
│   │   │   ├── dnsresl/
│   │   │   │   ├── dns.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dscntl/
│   │   │   │   ├── dscntl.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── dsexts/
│   │   │   │   ├── atq.cxx
│   │   │   │   ├── backrest.c
│   │   │   │   ├── dra.c
│   │   │   │   ├── dsexts.c
│   │   │   │   ├── dsexts.def
│   │   │   │   ├── dsexts.h
│   │   │   │   ├── ism.cxx
│   │   │   │   ├── kcc.cxx
│   │   │   │   ├── ldap.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── mapi.c
│   │   │   │   ├── md.c
│   │   │   │   ├── sam.c
│   │   │   │   ├── scache.c
│   │   │   │   ├── sources
│   │   │   │   ├── util.c
│   │   │   │   └── version.rc
│   │   │   ├── dsid/
│   │   │   │   ├── dsid.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.old
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── dslogs/
│   │   │   │   ├── dslogs.vpj
│   │   │   │   ├── dslogs.vtg
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── ntdev.log
│   │   │   │   ├── sources
│   │   │   │   ├── tags.vtg
│   │   │   │   └── version.rc
│   │   │   ├── dsmsg/
│   │   │   │   ├── dsmsg.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── dswmi/
│   │   │   │   ├── replprov/
│   │   │   │   │   ├── dswmi.doc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── replprov.cpp
│   │   │   │   │   ├── replprov.def
│   │   │   │   │   ├── replprov.doc
│   │   │   │   │   ├── replprov.idl
│   │   │   │   │   ├── replprov.mof
│   │   │   │   │   ├── replprov.rc
│   │   │   │   │   ├── repmsg.mc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rpcreplprov.cpp
│   │   │   │   │   ├── rpcreplprov.h
│   │   │   │   │   ├── rpcreplprov.rgs
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   └── dirs
│   │   │   ├── gpfixup/
│   │   │   │   ├── gpfixup.cpp
│   │   │   │   ├── helper.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── strings.rc
│   │   │   │   └── version.rc
│   │   │   ├── jetinfo/
│   │   │   │   ├── getinfo.c
│   │   │   │   ├── jetinfo.c
│   │   │   │   ├── jetinfo.h
│   │   │   │   ├── jetinfo.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── record.c
│   │   │   │   └── sources
│   │   │   ├── ldifds/
│   │   │   │   ├── drt/
│   │   │   │   │   ├── addous.txt
│   │   │   │   │   ├── base64dn.txt
│   │   │   │   │   ├── binary1
│   │   │   │   │   ├── binary2
│   │   │   │   │   ├── changeadd2.txt
│   │   │   │   │   ├── changedel.txt
│   │   │   │   │   ├── changedel2.txt
│   │   │   │   │   ├── changedel3.txt
│   │   │   │   │   ├── changedn.txt
│   │   │   │   │   ├── changemod5.txt
│   │   │   │   │   ├── changesup.txt
│   │   │   │   │   ├── delous.txt
│   │   │   │   │   ├── delus.txt
│   │   │   │   │   ├── generated.txt
│   │   │   │   │   ├── new.ps
│   │   │   │   │   ├── new.txt
│   │   │   │   │   ├── regular_m.txt
│   │   │   │   │   ├── regular_w.txt
│   │   │   │   │   ├── remove.txt
│   │   │   │   │   ├── test.url
│   │   │   │   │   ├── unittest.bat
│   │   │   │   │   ├── url.txt
│   │   │   │   │   └── urltest.txt
│   │   │   │   ├── dsldap/
│   │   │   │   │   ├── dsldap.c
│   │   │   │   │   ├── dsldap.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── inc/
│   │   │   │   │   ├── async.h
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── ldifext.h
│   │   │   │   │   ├── memory.h
│   │   │   │   │   └── utils.h
│   │   │   │   ├── ldifde/
│   │   │   │   │   ├── _ldif_directory_exchange_utility_component_description.htm
│   │   │   │   │   ├── error.hxx
│   │   │   │   │   ├── export.cxx
│   │   │   │   │   ├── export.hxx
│   │   │   │   │   ├── import.cxx
│   │   │   │   │   ├── import.hxx
│   │   │   │   │   ├── ldif_directory_exchange_utility_{2feeaaca-7804-49d8-933e-6e77d6831829}.sld
│   │   │   │   │   ├── ldifde.hxx
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── main.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msg.mc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── utils.cxx
│   │   │   │   │   ├── utils.hxx
│   │   │   │   │   └── version.rc
│   │   │   │   ├── ldifldap/
│   │   │   │   │   ├── base64.c
│   │   │   │   │   ├── base64.h
│   │   │   │   │   ├── globals.c
│   │   │   │   │   ├── globals.h
│   │   │   │   │   ├── incpch.c
│   │   │   │   │   ├── ldif.l
│   │   │   │   │   ├── ldif.sed
│   │   │   │   │   ├── ldif.y
│   │   │   │   │   ├── ldifds.hxx
│   │   │   │   │   ├── ldifldap.c
│   │   │   │   │   ├── ldifldap.h
│   │   │   │   │   ├── ldifutil.c
│   │   │   │   │   ├── ldifutil.h
│   │   │   │   │   ├── lexer.c
│   │   │   │   │   ├── lexerinc.c
│   │   │   │   │   ├── lexeru.c
│   │   │   │   │   ├── lexeru.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.parse
│   │   │   │   │   ├── parser.c
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── samrestrict.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── version.rc
│   │   │   │   │   └── y_tab.h
│   │   │   │   ├── tools/
│   │   │   │   │   └── i386/
│   │   │   │   │       ├── byacc.exe
│   │   │   │   │       └── flex.exe
│   │   │   │   ├── utils/
│   │   │   │   │   ├── async.c
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── memory.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── symhelp.c
│   │   │   │   │   └── symhelp.h
│   │   │   │   └── dirs
│   │   │   ├── ldp/
│   │   │   │   ├── help/
│   │   │   │   │   ├── ldphelp.cnt
│   │   │   │   │   ├── ldphelp.hlp
│   │   │   │   │   ├── ldphelp.hpj
│   │   │   │   │   └── ldphelp.rtf
│   │   │   │   ├── res/
│   │   │   │   │   ├── comp1.bmp
│   │   │   │   │   ├── domain.bmp
│   │   │   │   │   ├── folderup.bmp
│   │   │   │   │   ├── icon1.ico
│   │   │   │   │   ├── ldp.ico
│   │   │   │   │   ├── ldp.rc2
│   │   │   │   │   ├── ldpdoc.ico
│   │   │   │   │   └── tree_err.bmp
│   │   │   │   ├── adddlg.cpp
│   │   │   │   ├── adddlg.h
│   │   │   │   ├── binddlg.cpp
│   │   │   │   ├── binddlg.h
│   │   │   │   ├── bndopt.cpp
│   │   │   │   ├── bndopt.h
│   │   │   │   ├── cnctdlg.cpp
│   │   │   │   ├── cnctdlg.h
│   │   │   │   ├── compdlg.cpp
│   │   │   │   ├── compdlg.h
│   │   │   │   ├── ctrldlg.cpp
│   │   │   │   ├── ctrldlg.h
│   │   │   │   ├── dbgdlg.cpp
│   │   │   │   ├── dbgdlg.h
│   │   │   │   ├── deldlg.cpp
│   │   │   │   ├── deldlg.h
│   │   │   │   ├── dstree.cpp
│   │   │   │   ├── dstree.h
│   │   │   │   ├── enttree.cpp
│   │   │   │   ├── enttree.h
│   │   │   │   ├── extopdlg.cpp
│   │   │   │   ├── extopdlg.h
│   │   │   │   ├── genopt.cpp
│   │   │   │   ├── genopt.h
│   │   │   │   ├── ldp.aps
│   │   │   │   ├── ldp.clw
│   │   │   │   ├── ldp.cpp
│   │   │   │   ├── ldp.h
│   │   │   │   ├── ldp.mak
│   │   │   │   ├── ldp.mdp
│   │   │   │   ├── ldp.ncb
│   │   │   │   ├── ldp.rc
│   │   │   │   ├── ldp.vtp
│   │   │   │   ├── ldpdoc.cpp
│   │   │   │   ├── ldpdoc.h
│   │   │   │   ├── ldpview.cpp
│   │   │   │   ├── ldpview.h
│   │   │   │   ├── lidlg.cpp
│   │   │   │   ├── lidlg.h
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── metadlg.cpp
│   │   │   │   ├── metadlg.h
│   │   │   │   ├── moddlg.cpp
│   │   │   │   ├── moddlg.h
│   │   │   │   ├── mssccprj.scc
│   │   │   │   ├── pend.h
│   │   │   │   ├── pnddlg.cpp
│   │   │   │   ├── pnddlg.h
│   │   │   │   ├── pndopt.cpp
│   │   │   │   ├── pndopt.h
│   │   │   │   ├── rdndlg.cpp
│   │   │   │   ├── rdndlg.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rightdlg.cpp
│   │   │   │   ├── rightdlg.h
│   │   │   │   ├── secdlg.cpp
│   │   │   │   ├── secdlg.h
│   │   │   │   ├── secmisc.cpp
│   │   │   │   ├── sortkdlg.cpp
│   │   │   │   ├── sortkdlg.h
│   │   │   │   ├── sources
│   │   │   │   ├── srchdlg.cpp
│   │   │   │   ├── srchdlg.h
│   │   │   │   ├── srchopt.cpp
│   │   │   │   ├── srchopt.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── svropt.cpp
│   │   │   │   ├── svropt.h
│   │   │   │   ├── treevw.cpp
│   │   │   │   ├── treevw.h
│   │   │   │   ├── vlvdialog.cpp
│   │   │   │   └── vlvdialog.h
│   │   │   ├── movetree/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── movetree.c
│   │   │   │   │   ├── movetree.def
│   │   │   │   │   ├── movetree.h
│   │   │   │   │   ├── mtldap.c
│   │   │   │   │   ├── mtmsgs.mc
│   │   │   │   │   ├── mtutil.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── exe/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   └── dirs
│   │   │   ├── ndnc/
│   │   │   │   ├── makefile
│   │   │   │   ├── ndnc.c
│   │   │   │   └── sources
│   │   │   ├── ntdscript/
│   │   │   │   ├── scripts/
│   │   │   │   │   ├── dm1.xml
│   │   │   │   │   ├── ntdsa.dtd
│   │   │   │   │   └── ntdsa.xdr
│   │   │   │   ├── src/
│   │   │   │   │   ├── clsfactory.cxx
│   │   │   │   │   ├── log.cxx
│   │   │   │   │   ├── log.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ntdscontent.cxx
│   │   │   │   │   ├── ntdscontent.h
│   │   │   │   │   ├── ntdscript.h
│   │   │   │   │   ├── ntdscriptutil.h
│   │   │   │   │   ├── saxcontenthandlerimpl.cxx
│   │   │   │   │   ├── saxcontenthandlerimpl.h
│   │   │   │   │   ├── saxerrorhandlerimpl.cxx
│   │   │   │   │   ├── saxerrorhandlerimpl.h
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── parsermain.cxx
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── ntdsetup/
│   │   │   │   ├── config.c
│   │   │   │   ├── config.h
│   │   │   │   ├── demote.c
│   │   │   │   ├── demote.h
│   │   │   │   ├── install.c
│   │   │   │   ├── install.h
│   │   │   │   ├── instntds.c
│   │   │   │   ├── instntds.rc
│   │   │   │   ├── machacc.c
│   │   │   │   ├── machacc.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── ntdsetup.c
│   │   │   │   ├── ntdsetup.def
│   │   │   │   ├── ntdsetup.rc
│   │   │   │   ├── setuputl.c
│   │   │   │   ├── setuputl.h
│   │   │   │   ├── sources
│   │   │   │   ├── status.c
│   │   │   │   ├── status.h
│   │   │   │   ├── sync.c
│   │   │   │   └── sync.h
│   │   │   ├── ntdsutil/
│   │   │   │   ├── ar.c
│   │   │   │   ├── ar.h
│   │   │   │   ├── armain.cxx
│   │   │   │   ├── armain.hxx
│   │   │   │   ├── compact.cxx
│   │   │   │   ├── confset.cxx
│   │   │   │   ├── confset.hxx
│   │   │   │   ├── connect.cxx
│   │   │   │   ├── connect.hxx
│   │   │   │   ├── crc32.c
│   │   │   │   ├── dbinfo.cxx
│   │   │   │   ├── ditlayer.c
│   │   │   │   ├── ditlayer.h
│   │   │   │   ├── dommgmt.cxx
│   │   │   │   ├── dsver.cxx
│   │   │   │   ├── file.hxx
│   │   │   │   ├── filemain.cxx
│   │   │   │   ├── fsmo.hxx
│   │   │   │   ├── fsmomain.cxx
│   │   │   │   ├── fsmoxfer.cxx
│   │   │   │   ├── header.cxx
│   │   │   │   ├── integrit.cxx
│   │   │   │   ├── ipdeny.cxx
│   │   │   │   ├── jetutil.cxx
│   │   │   │   ├── jetutil.hxx
│   │   │   │   ├── ldapparm.cxx
│   │   │   │   ├── ldapparm.hxx
│   │   │   │   ├── loser.c
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── movedb.cxx
│   │   │   │   ├── movelogs.cxx
│   │   │   │   ├── ntdsutil.hxx
│   │   │   │   ├── parsedn.c
│   │   │   │   ├── parsedn.h
│   │   │   │   ├── recover.cxx
│   │   │   │   ├── refc.c
│   │   │   │   ├── remove.cxx
│   │   │   │   ├── repl.c
│   │   │   │   ├── reshdl.cxx
│   │   │   │   ├── reshdl.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rules.txt
│   │   │   │   ├── sam.hxx
│   │   │   │   ├── samclean.cxx
│   │   │   │   ├── sammain.cxx
│   │   │   │   ├── scheck.cxx
│   │   │   │   ├── scheck.h
│   │   │   │   ├── scheckc.c
│   │   │   │   ├── select.cxx
│   │   │   │   ├── select.hxx
│   │   │   │   ├── setpath.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── strings.rc
│   │   │   │   ├── util.cxx
│   │   │   │   ├── utilc.c
│   │   │   │   ├── utilc.h
│   │   │   │   └── version.rc
│   │   │   ├── oid/
│   │   │   │   ├── makefile
│   │   │   │   ├── oid.c
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── parser/
│   │   │   │   ├── utest/
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── cargs.cxx
│   │   │   │   ├── cparser.cxx
│   │   │   │   ├── ctimer.cxx
│   │   │   │   ├── ctimer.hxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── perfdsa/
│   │   │   │   ├── datadsa.h
│   │   │   │   ├── dsactrs.hdr
│   │   │   │   ├── dsactrs.src
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.old
│   │   │   │   ├── ntdsctrs.ini
│   │   │   │   ├── perfdsa.c
│   │   │   │   ├── perfdsa.def
│   │   │   │   ├── perfmsg.h
│   │   │   │   ├── perftest.c
│   │   │   │   ├── perfutil.c
│   │   │   │   ├── perfutil.h
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── quicksync/
│   │   │   │   ├── clogfile.cxx
│   │   │   │   ├── clogfile.hxx
│   │   │   │   ├── csession.cxx
│   │   │   │   ├── csession.hxx
│   │   │   │   ├── ctgtmgr.cxx
│   │   │   │   ├── ctgtmgr.hxx
│   │   │   │   ├── highusn.vbs
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── quicksync.hxx
│   │   │   │   ├── quicksync.ini
│   │   │   │   ├── quicksync.rc
│   │   │   │   ├── sources
│   │   │   │   └── syncfixer.vbs
│   │   │   ├── rendom/
│   │   │   │   ├── exe/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── strings.rc
│   │   │   │   │   └── version.rc
│   │   │   │   ├── inc/
│   │   │   │   │   ├── dclistparser.h
│   │   │   │   │   ├── domainlistparser.h
│   │   │   │   │   ├── rendom.h
│   │   │   │   │   ├── renutil.h
│   │   │   │   │   └── saxcontenthandlerimpl.h
│   │   │   │   ├── src/
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rendom.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── util/
│   │   │   │   │   ├── clsfactory.cxx
│   │   │   │   │   ├── ldap.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── renutil.cxx
│   │   │   │   │   ├── saxcontenthandlerimpl.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   └── xml.cxx
│   │   │   │   └── dirs
│   │   │   ├── repadmin/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.old
│   │   │   │   ├── msg.mc
│   │   │   │   ├── multdom.cmd
│   │   │   │   ├── repadmin.c
│   │   │   │   ├── repadmin.h
│   │   │   │   ├── repcrypt.c
│   │   │   │   ├── repdsrep.c
│   │   │   │   ├── repfull.c
│   │   │   │   ├── repgtchg.c
│   │   │   │   ├── repinfo.c
│   │   │   │   ├── repism.c
│   │   │   │   ├── replctrl.c
│   │   │   │   ├── repldap.c
│   │   │   │   ├── repmisc.c
│   │   │   │   ├── reprsa.c
│   │   │   │   ├── reputil.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── strings.rc
│   │   │   │   └── version.rc
│   │   │   ├── replmsdnex/
│   │   │   │   ├── makefile
│   │   │   │   ├── msdnldapex.cxx
│   │   │   │   └── sources
│   │   │   ├── replstruct/
│   │   │   │   ├── makefile
│   │   │   │   ├── repldemarshal.cxx
│   │   │   │   ├── replmarshalblob.cxx
│   │   │   │   ├── replmarshalxml.cxx
│   │   │   │   ├── replstructinfo.cxx
│   │   │   │   ├── repltables.hxx
│   │   │   │   └── sources
│   │   │   ├── rpcspoof/
│   │   │   │   ├── makefile
│   │   │   │   ├── replrpcimpl.cxx
│   │   │   │   ├── replrpcspoof.hxx
│   │   │   │   ├── replrpcspoofproto.hxx
│   │   │   │   ├── replrpcspoofstate.cxx
│   │   │   │   ├── replrpcspoofstate.hxx
│   │   │   │   └── sources
│   │   │   ├── schemard/
│   │   │   │   ├── base64.c
│   │   │   │   ├── cache.c
│   │   │   │   ├── makefile
│   │   │   │   ├── schemard.c
│   │   │   │   ├── schemard.h
│   │   │   │   ├── schematools.c
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── schupgr/
│   │   │   │   ├── makefile
│   │   │   │   ├── msg.mc
│   │   │   │   ├── schupgr.c
│   │   │   │   ├── schupgr.h
│   │   │   │   ├── sources
│   │   │   │   ├── util.c
│   │   │   │   └── version.rc
│   │   │   ├── sdcheck/
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── setpwd/
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── tapicfg/
│   │   │   │   ├── ilsng.c
│   │   │   │   ├── ilsng.h
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── msg.mc
│   │   │   │   ├── print.c
│   │   │   │   ├── print.h
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── tlog/
│   │   │   │   ├── dststlog.def
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tlog.c
│   │   │   │   ├── tlog.h
│   │   │   │   └── version.rc
│   │   │   ├── xmlschema/
│   │   │   │   ├── client/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── schemadoc.exe
│   │   │   │   │   ├── adsxml.frm
│   │   │   │   │   ├── adsxml.vbp
│   │   │   │   │   ├── adsxml.vbw
│   │   │   │   │   ├── module1.bas
│   │   │   │   │   ├── prodinfo.frm
│   │   │   │   │   └── vendor.frm
│   │   │   │   ├── i386/
│   │   │   │   │   └── xmlschema.dll
│   │   │   │   ├── dlldata.c
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── schemadoc.cpp
│   │   │   │   ├── schemadoc.h
│   │   │   │   ├── schemadoc.rgs
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── xmlschema.aps
│   │   │   │   ├── xmlschema.cpp
│   │   │   │   ├── xmlschema.def
│   │   │   │   ├── xmlschema.dsp
│   │   │   │   ├── xmlschema.dsw
│   │   │   │   ├── xmlschema.h
│   │   │   │   ├── xmlschema.idl
│   │   │   │   ├── xmlschema.ncb
│   │   │   │   ├── xmlschema.rc
│   │   │   │   ├── xmlschema.tlb
│   │   │   │   ├── xmlschema_i.c
│   │   │   │   ├── xmlschema_p.c
│   │   │   │   ├── xmlschemaps.def
│   │   │   │   └── xmlschemaps.mk
│   │   │   └── dirs
│   │   ├── dirs
│   │   └── ds.inc
│   └── dirs
├── edb500/
│   ├── binary_release/
│   │   ├── i386/
│   │   │   ├── debug/
│   │   │   │   ├── edb500.dll
│   │   │   │   └── edb500.pdb
│   │   │   └── retail/
│   │   │       ├── edb500.dll
│   │   │       ├── edb500.pdb
│   │   │       └── t
│   │   ├── makefile
│   │   └── sources
│   └── dirs
├── ese98/
│   ├── eximport/
│   │   ├── exifs.h
│   │   ├── ifserr.h
│   │   ├── ifsglobals.h
│   │   ├── ifsurtl.h
│   │   └── ifsuser.h
│   ├── export/
│   │   ├── x86/
│   │   │   ├── esent97.dbg
│   │   │   └── esent97.dll
│   │   ├── collection.hxx
│   │   ├── dht.hxx
│   │   ├── eseback2.h
│   │   ├── esebcli2.h
│   │   ├── esebkmsg.h
│   │   ├── jet.h
│   │   ├── jetback.h
│   │   ├── jetbcli.h
│   │   ├── makefile
│   │   ├── resmgr.hxx
│   │   ├── sources
│   │   └── sync.hxx
│   ├── lang/
│   │   ├── edb/
│   │   │   ├── esent_brz_0416_1252_multi.edb
│   │   │   ├── esent_chs_0804_936_multi.edb
│   │   │   ├── esent_cht_0404_950_multi.edb
│   │   │   ├── esent_cze_0405_1250_multi.edb
│   │   │   ├── esent_dut_0413_1252_multi.edb
│   │   │   ├── esent_frn_040c_1252_multi.edb
│   │   │   ├── esent_ger_0407_1252_multi.edb
│   │   │   ├── esent_hun_040e_1250_multi.edb
│   │   │   ├── esent_itn_0410_1252_multi.edb
│   │   │   ├── esent_jpn_0411_932_multi.edb
│   │   │   ├── esent_kor_0412_949_multi.edb
│   │   │   ├── esent_pol_0415_1250_multi.edb
│   │   │   ├── esent_por_0816_1252_multi.edb
│   │   │   ├── esent_rus_0419_1251_multi.edb
│   │   │   ├── esent_spa_0c0a_1252_multi.edb
│   │   │   ├── esent_swe_041d_1252_multi.edb
│   │   │   └── esent_trk_041f_1254_multi.edb
│   │   ├── ini/
│   │   │   └── esentprf.ini
│   │   ├── token/
│   │   │   ├── esent_brz.dl_
│   │   │   ├── esent_chs.dl_
│   │   │   ├── esent_cht.dl_
│   │   │   ├── esent_cze.dl_
│   │   │   ├── esent_dut.dl_
│   │   │   ├── esent_frn.dl_
│   │   │   ├── esent_ger.dl_
│   │   │   ├── esent_hun.dl_
│   │   │   ├── esent_itn.dl_
│   │   │   ├── esent_jpn.dl_
│   │   │   ├── esent_kor.dl_
│   │   │   ├── esent_pol.dl_
│   │   │   ├── esent_por.dl_
│   │   │   ├── esent_rus.dl_
│   │   │   ├── esent_spa.dl_
│   │   │   ├── esent_swe.dl_
│   │   │   └── esent_trk.dl_
│   │   ├── bingen.exe
│   │   ├── genloc.bat
│   │   ├── genloc_.bat
│   │   └── updloc.bat
│   ├── src/
│   │   ├── _errstr/
│   │   │   ├── err.pl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── _esefile/
│   │   │   ├── checksum.cxx
│   │   │   ├── esefile.hxx
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── status.cxx
│   │   ├── _perfctrs/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── perfdata.pl
│   │   │   ├── perfdata.txt
│   │   │   └── sources
│   │   ├── accept/
│   │   │   └── accept.bat
│   │   ├── dht/
│   │   │   ├── dht.cxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ese/
│   │   │   ├── _log/
│   │   │   │   ├── log.cxx
│   │   │   │   ├── log.mak
│   │   │   │   ├── logread.cxx
│   │   │   │   ├── logredo.cxx
│   │   │   │   ├── logutil.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── _osu/
│   │   │   │   ├── configu.cxx
│   │   │   │   ├── eventu.cxx
│   │   │   │   ├── fileu.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── normu.cxx
│   │   │   │   ├── osu.cxx
│   │   │   │   ├── osu.mak
│   │   │   │   ├── osustd.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── syncu.cxx
│   │   │   │   └── timeu.cxx
│   │   │   ├── _oswinnt/
│   │   │   │   ├── _osfile.hxx
│   │   │   │   ├── _osfs.hxx
│   │   │   │   ├── _osslv.hxx
│   │   │   │   ├── _tls.hxx
│   │   │   │   ├── config.cxx
│   │   │   │   ├── cprintf.cxx
│   │   │   │   ├── dllentry.cxx
│   │   │   │   ├── edbg.cxx
│   │   │   │   ├── error.cxx
│   │   │   │   ├── event.cxx
│   │   │   │   ├── library.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── memory.cxx
│   │   │   │   ├── mpheap.cxx
│   │   │   │   ├── mpheap.hxx
│   │   │   │   ├── norm.cxx
│   │   │   │   ├── os.cxx
│   │   │   │   ├── osfile.cxx
│   │   │   │   ├── osfs.cxx
│   │   │   │   ├── osslv.cxx
│   │   │   │   ├── osstd.cxx
│   │   │   │   ├── osstd.hxx
│   │   │   │   ├── oswinnt.mak
│   │   │   │   ├── perfmon.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── string.cxx
│   │   │   │   ├── sysinfo.cxx
│   │   │   │   ├── task.cxx
│   │   │   │   ├── thread.cxx
│   │   │   │   ├── time.cxx
│   │   │   │   ├── trace.cxx
│   │   │   │   └── uuid.cxx
│   │   │   ├── _sfs/
│   │   │   │   └── sfsfilename.cxx
│   │   │   ├── res/
│   │   │   │   ├── jetusa.mc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── esent(jet_blue){830814e6-7f3d-4a10-9934-f5650480fd9e}.sld
│   │   │   │   ├── esent.def
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── res.rc
│   │   │   │   ├── sources
│   │   │   │   └── std.hxx
│   │   │   ├── _cat.cxx
│   │   │   ├── bf.cxx
│   │   │   ├── bt.cxx
│   │   │   ├── callback.cxx
│   │   │   ├── cat.cxx
│   │   │   ├── comp.cxx
│   │   │   ├── cpage.cxx
│   │   │   ├── cres.cxx
│   │   │   ├── db.cxx
│   │   │   ├── dbtask.cxx
│   │   │   ├── dbutil.cxx
│   │   │   ├── dir.cxx
│   │   │   ├── dirs
│   │   │   ├── dump.cxx
│   │   │   ├── esedump.cxx
│   │   │   ├── fcb.cxx
│   │   │   ├── fcreate.cxx
│   │   │   ├── fileopen.cxx
│   │   │   ├── fldenum.cxx
│   │   │   ├── fldext.cxx
│   │   │   ├── fldmod.cxx
│   │   │   ├── fldnorm.cxx
│   │   │   ├── fucb.cxx
│   │   │   ├── info.cxx
│   │   │   ├── io.cxx
│   │   │   ├── jetapi.cxx
│   │   │   ├── logapi.cxx
│   │   │   ├── logdiff.cxx
│   │   │   ├── lv.cxx
│   │   │   ├── mem.cxx
│   │   │   ├── node.cxx
│   │   │   ├── old.cxx
│   │   │   ├── oldslv.cxx
│   │   │   ├── pib.cxx
│   │   │   ├── rec.cxx
│   │   │   ├── recupd.cxx
│   │   │   ├── repair.cxx
│   │   │   ├── scrub.cxx
│   │   │   ├── slv.cxx
│   │   │   ├── slvsp.cxx
│   │   │   ├── sort.cxx
│   │   │   ├── sortapi.cxx
│   │   │   ├── space.cxx
│   │   │   ├── stats.cxx
│   │   │   ├── std.cxx
│   │   │   ├── sysinit.cxx
│   │   │   ├── tagfld.cxx
│   │   │   ├── taskmgr.cxx
│   │   │   ├── tm.cxx
│   │   │   ├── ttmap.cxx
│   │   │   ├── upgrade.cxx
│   │   │   ├── util.cxx
│   │   │   └── ver.cxx
│   │   ├── eseperf/
│   │   │   ├── esentprf.def
│   │   │   ├── eseperf.cxx
│   │   │   ├── makefile
│   │   │   ├── perfutil.cxx
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── eseutil/
│   │   │   ├── _edbutil.hxx
│   │   │   ├── eseutil.cxx
│   │   │   ├── eseutil.rc
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   └── utilmsg.mc
│   │   ├── inc/
│   │   │   ├── _os/
│   │   │   │   ├── config.hxx
│   │   │   │   ├── cprintf.hxx
│   │   │   │   ├── edbg.hxx
│   │   │   │   ├── error.hxx
│   │   │   │   ├── event.hxx
│   │   │   │   ├── library.hxx
│   │   │   │   ├── memory.hxx
│   │   │   │   ├── norm.hxx
│   │   │   │   ├── os.hxx
│   │   │   │   ├── osfileapi.hxx
│   │   │   │   ├── osfs.hxx
│   │   │   │   ├── osfsapi.hxx
│   │   │   │   ├── osslv.hxx
│   │   │   │   ├── perfmon.hxx
│   │   │   │   ├── string.hxx
│   │   │   │   ├── sysinfo.hxx
│   │   │   │   ├── task.hxx
│   │   │   │   ├── thread.hxx
│   │   │   │   ├── time.hxx
│   │   │   │   ├── trace.hxx
│   │   │   │   ├── types.hxx
│   │   │   │   └── uuid.hxx
│   │   │   ├── _osu/
│   │   │   │   ├── configu.hxx
│   │   │   │   ├── eventu.hxx
│   │   │   │   ├── fileu.hxx
│   │   │   │   ├── normu.hxx
│   │   │   │   ├── osu.hxx
│   │   │   │   ├── osustd.hxx
│   │   │   │   ├── syncu.hxx
│   │   │   │   ├── timeu.hxx
│   │   │   │   └── typesu.hxx
│   │   │   ├── _bf.hxx
│   │   │   ├── _bt.hxx
│   │   │   ├── _comp.hxx
│   │   │   ├── _dump.hxx
│   │   │   ├── _jet.hxx
│   │   │   ├── _space.hxx
│   │   │   ├── _ver.hxx
│   │   │   ├── bf.hxx
│   │   │   ├── bt.hxx
│   │   │   ├── btsplit.hxx
│   │   │   ├── callback.hxx
│   │   │   ├── cat.hxx
│   │   │   ├── ccsr.hxx
│   │   │   ├── cpage.hxx
│   │   │   ├── cres.hxx
│   │   │   ├── daeconst.hxx
│   │   │   ├── daedef.hxx
│   │   │   ├── dbapi.hxx
│   │   │   ├── dbtask.hxx
│   │   │   ├── dbutil.hxx
│   │   │   ├── dir.hxx
│   │   │   ├── fcb.hxx
│   │   │   ├── file.hxx
│   │   │   ├── fmp.hxx
│   │   │   ├── fucb.hxx
│   │   │   ├── hook.hxx
│   │   │   ├── idb.hxx
│   │   │   ├── io.hxx
│   │   │   ├── isamapi.hxx
│   │   │   ├── log.hxx
│   │   │   ├── logapi.hxx
│   │   │   ├── node.hxx
│   │   │   ├── old.hxx
│   │   │   ├── perfctrs.hxx
│   │   │   ├── perfutil.hxx
│   │   │   ├── pib.hxx
│   │   │   ├── rec.hxx
│   │   │   ├── regenv.hxx
│   │   │   ├── repair.hxx
│   │   │   ├── scb.hxx
│   │   │   ├── scrub.hxx
│   │   │   ├── slv.hxx
│   │   │   ├── sortapi.hxx
│   │   │   ├── space.hxx
│   │   │   ├── stats.hxx
│   │   │   ├── std.hxx
│   │   │   ├── sysinit.hxx
│   │   │   ├── tagfld.hxx
│   │   │   ├── taskmgr.hxx
│   │   │   ├── tdb.hxx
│   │   │   ├── tls.hxx
│   │   │   ├── ttmap.hxx
│   │   │   ├── upgrade.hxx
│   │   │   ├── ver.hxx
│   │   │   └── view.hxx
│   │   ├── sync/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── sync.cxx
│   │   ├── dirs
│   │   └── project.mk
│   ├── dirs
│   ├── jet blue consumers.xls
│   ├── ntvsex.txt
│   ├── readme.txt
│   └── tdcopy.cmd
├── inc/
│   ├── atq.h
│   ├── atq2.h
│   ├── config.h
│   ├── crc32.h
│   ├── cryptdll.h
│   ├── kerbcli.h
│   ├── ldap.h
│   ├── names.h
│   ├── nds32.h
│   ├── ndsattr.h
│   ├── ndsclass.h
│   ├── ndssntx.h
│   ├── netlogp.h
│   ├── nlrepl.h
│   ├── nwpapi32.h
│   ├── nwstatus.h
│   ├── nwstruct.h
│   ├── nwutil.h
│   ├── prefix.h
│   ├── spud.h
│   ├── strarray.h
│   ├── wxlpc.h
│   └── xpress.h
├── nameres/
│   ├── rnr/
│   │   ├── setup/
│   │   │   ├── install/
│   │   │   │   ├── install.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── remove/
│   │   │   │   ├── makefile
│   │   │   │   ├── remove.c
│   │   │   │   └── sources
│   │   │   ├── sample/
│   │   │   │   ├── rnrclnt/
│   │   │   │   │   ├── build/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rnrclnt.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── nmake/
│   │   │   │   │   │   └── makefile
│   │   │   │   │   └── rnrclnt.c
│   │   │   │   ├── rnrsetup/
│   │   │   │   │   ├── build/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rnrsetup.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── nmake/
│   │   │   │   │   │   └── makefile
│   │   │   │   │   └── rnrsetup.c
│   │   │   │   └── rnrsrv/
│   │   │   │       ├── build/
│   │   │   │       │   ├── makefile
│   │   │   │       │   ├── rnrsrv.rc
│   │   │   │       │   └── sources
│   │   │   │       ├── nmake/
│   │   │   │       │   └── makefile
│   │   │   │       └── rnrsrv.c
│   │   │   ├── test/
│   │   │   │   ├── ats.c
│   │   │   │   ├── delete.c
│   │   │   │   ├── dereg.c
│   │   │   │   ├── enumnsp.c
│   │   │   │   ├── gabn.c
│   │   │   │   ├── ghba.c
│   │   │   │   ├── ghbn.c
│   │   │   │   ├── ghbnleak.c
│   │   │   │   ├── ghn.c
│   │   │   │   ├── gsci.c
│   │   │   │   ├── install.c
│   │   │   │   ├── isc.c
│   │   │   │   ├── makefile
│   │   │   │   ├── reg.c
│   │   │   │   ├── regatdn.c
│   │   │   │   ├── remove.c
│   │   │   │   ├── rnratm.c
│   │   │   │   ├── rnrdns.c
│   │   │   │   ├── rnrtest.c
│   │   │   │   ├── rnrtst.c
│   │   │   │   ├── rnrtst2.c
│   │   │   │   ├── rnrtst3.c
│   │   │   │   ├── rsc.c
│   │   │   │   └── sources
│   │   │   └── setup.h
│   │   ├── makefile
│   │   ├── sources
│   │   ├── test.cmd
│   │   ├── winrnr.c
│   │   ├── winrnr.def
│   │   └── winrnr.rc
│   └── dirs
├── netapi/
│   ├── access/
│   │   ├── alias.c
│   │   ├── aliasp.c
│   │   ├── anydc.c
│   │   ├── display.c
│   │   ├── disptest.c
│   │   ├── dumpdb.c
│   │   ├── group.c
│   │   ├── groupp.c
│   │   ├── makefile
│   │   ├── netuser_win32_api_.htm
│   │   ├── netuser_win32_api_{2752c777-6929-40ab-b34a-ba1f9c25716c}.sld
│   │   ├── setrole.c
│   │   ├── sources
│   │   ├── uasp.c
│   │   ├── uasp.h
│   │   ├── uastest.h
│   │   ├── uastest1.c
│   │   ├── uastest2.c
│   │   ├── uastest3.c
│   │   ├── uastest6.c
│   │   ├── uastestm.c
│   │   ├── user.c
│   │   └── userp.c
│   ├── api/
│   │   ├── alert.c
│   │   ├── apibuff.c
│   │   ├── apisubs.c
│   │   ├── audstub.c
│   │   ├── canonapi.c
│   │   ├── confstub.c
│   │   ├── errstub.c
│   │   ├── getstats.c
│   │   ├── isremote.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── netapi32.def
│   │   ├── netapi32.prf
│   │   ├── netapi32.rc
│   │   ├── notify.c
│   │   ├── sources
│   │   ├── supports.c
│   │   └── svcstats.c
│   ├── dosprint/
│   │   ├── convprt.c
│   │   ├── convprt.h
│   │   ├── dosprint.c
│   │   ├── dosprtp.c
│   │   ├── dosprtw.c
│   │   ├── dosspool.c
│   │   ├── dosspool.h
│   │   ├── makefile
│   │   ├── myspool.h
│   │   └── sources
│   ├── inc/
│   │   ├── access.h
│   │   ├── accessp.h
│   │   ├── configp.h
│   │   ├── debuglib.h
│   │   ├── dfsp.h
│   │   ├── dlserver.h
│   │   ├── dlwksta.h
│   │   ├── dnssrv.h
│   │   ├── dosprtp.h
│   │   ├── filesec.h
│   │   ├── lmadtool.h
│   │   ├── luidate.h
│   │   ├── luiint.h
│   │   ├── luitext.h
│   │   ├── mapsupp.h
│   │   ├── ncberr.h
│   │   ├── netrpc.h
│   │   ├── netsetup.h
│   │   ├── netstats.h
│   │   ├── ntfrsapi.h
│   │   ├── nticanon.h
│   │   ├── portuas.h
│   │   ├── rapdebug.h
│   │   ├── rapgtpt.h
│   │   ├── rx.h
│   │   ├── rxaccess.h
│   │   ├── rxaudit.h
│   │   ├── rxcanon.h
│   │   ├── rxchdev.h
│   │   ├── rxconfig.h
│   │   ├── rxconn.h
│   │   ├── rxdomain.h
│   │   ├── rxerrlog.h
│   │   ├── rxfile.h
│   │   ├── rxgroup.h
│   │   ├── rxlgenum.h
│   │   ├── rxmsg.h
│   │   ├── rxpdebug.h
│   │   ├── rxremutl.h
│   │   ├── rxsess.h
│   │   ├── rxshare.h
│   │   ├── rxstats.h
│   │   ├── rxsvc.h
│   │   ├── rxuse.h
│   │   ├── rxwksta.h
│   │   ├── strucinf.h
│   │   ├── thread.h
│   │   ├── timelib.h
│   │   ├── token.h
│   │   ├── traceapi.h
│   │   ├── win16nt.h
│   │   └── win16rtl.h
│   ├── messages/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── messages.rc
│   │   ├── netmsg.def
│   │   └── sources
│   ├── netcmd/
│   │   ├── common/
│   │   │   ├── argvw.c
│   │   │   ├── grammar.c
│   │   │   ├── help.c
│   │   │   ├── interpre.c
│   │   │   ├── lexor.c
│   │   │   ├── lui.c
│   │   │   ├── luidate.c
│   │   │   ├── luiint.c
│   │   │   ├── makefile
│   │   │   ├── message.c
│   │   │   ├── misc.c
│   │   │   ├── mserver.c
│   │   │   ├── msystem.c
│   │   │   ├── mutil.c
│   │   │   ├── mwksta.c
│   │   │   ├── nettext.c
│   │   │   ├── pword.c
│   │   │   ├── sources
│   │   │   ├── switches.c
│   │   │   └── swtchtbl.c
│   │   ├── help/
│   │   │   ├── apperr.exp
│   │   │   ├── dummy.c
│   │   │   ├── errlog.exp
│   │   │   ├── help.rc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── maphelp.awk
│   │   │   ├── msgtext.exp
│   │   │   ├── ncberr.exp
│   │   │   ├── net.hlp
│   │   │   ├── net.tot
│   │   │   ├── net_exe.sld
│   │   │   ├── neterr.exp
│   │   │   ├── neth.def
│   │   │   ├── neth.mc
│   │   │   ├── service.exp
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── interpre.h
│   │   │   ├── lui.h
│   │   │   ├── luidate.h
│   │   │   ├── luiint.h
│   │   │   ├── luitext.h
│   │   │   ├── mserver.h
│   │   │   ├── msystem.h
│   │   │   ├── mwksta.h
│   │   │   └── netascii.h
│   │   ├── netcmd/
│   │   │   ├── accounts.c
│   │   │   ├── comp.c
│   │   │   ├── config.c
│   │   │   ├── contpaus.c
│   │   │   ├── file.c
│   │   │   ├── group.c
│   │   │   ├── main.c
│   │   │   ├── makefil1
│   │   │   ├── makefile
│   │   │   ├── message.c
│   │   │   ├── msnet.nt
│   │   │   ├── net.c
│   │   │   ├── net1.c
│   │   │   ├── netcmd.rc
│   │   │   ├── netcmds.h
│   │   │   ├── nettext.h
│   │   │   ├── ntalias.c
│   │   │   ├── nwsupp.c
│   │   │   ├── nwsupp.h
│   │   │   ├── os2.h
│   │   │   ├── os2cmd.c
│   │   │   ├── os2cmd.h
│   │   │   ├── os2incl.h
│   │   │   ├── print.c
│   │   │   ├── sam.c
│   │   │   ├── sam.h
│   │   │   ├── session.c
│   │   │   ├── share.c
│   │   │   ├── sources
│   │   │   ├── start.c
│   │   │   ├── stats.c
│   │   │   ├── stop.c
│   │   │   ├── svcutil.c
│   │   │   ├── switches.c
│   │   │   ├── swtchtbl.h
│   │   │   ├── swtchtxt.h
│   │   │   ├── text.sed
│   │   │   ├── time.c
│   │   │   ├── user.c
│   │   │   ├── usertime.c
│   │   │   └── util.c
│   │   ├── netuse/
│   │   │   ├── grammar.txt
│   │   │   ├── main.c
│   │   │   ├── makefil1
│   │   │   ├── makefile
│   │   │   ├── msnet.nt
│   │   │   ├── net.c
│   │   │   ├── netcmd.rc
│   │   │   ├── os2cmd.c
│   │   │   ├── os2cmd.h
│   │   │   ├── os2incl.h
│   │   │   ├── sources
│   │   │   ├── use.c
│   │   │   └── view.c
│   │   ├── tools/
│   │   │   ├── mapmsg.exe
│   │   │   └── xacc.exe
│   │   └── dirs
│   ├── netdom/
│   │   ├── cmdtable.cxx
│   │   ├── cmdtable.h
│   │   ├── compname.cxx
│   │   ├── compname.h
│   │   ├── join.cxx
│   │   ├── ldap.cxx
│   │   ├── makefile
│   │   ├── ndutil.cxx
│   │   ├── netdom.h
│   │   ├── netdom5.cxx
│   │   ├── netdom5.mc
│   │   ├── parserutil.cxx
│   │   ├── parserutil.h
│   │   ├── pch.h
│   │   ├── query.cxx
│   │   ├── rename.cxx
│   │   ├── res.rc
│   │   ├── sources
│   │   ├── strings.cxx
│   │   ├── strings.h
│   │   ├── time.cxx
│   │   ├── trust.cxx
│   │   ├── varg.cxx
│   │   └── varg.h
│   ├── netlib/
│   │   ├── accessp.c
│   │   ├── allocstr.c
│   │   ├── alrtinfo.c
│   │   ├── canon.c
│   │   ├── confclos.c
│   │   ├── confdel.c
│   │   ├── confenum.c
│   │   ├── confexp.c
│   │   ├── conffail.c
│   │   ├── confget.c
│   │   ├── confgeta.c
│   │   ├── confgetb.c
│   │   ├── confgetd.c
│   │   ├── confmax.c
│   │   ├── confname.c
│   │   ├── confnum.c
│   │   ├── confopen.c
│   │   ├── confopn2.c
│   │   ├── confset.c
│   │   ├── convsrv.c
│   │   ├── convwks.c
│   │   ├── copystr.c
│   │   ├── data.c
│   │   ├── debug.c
│   │   ├── disp.c
│   │   ├── disptime.c
│   │   ├── dnssrv.c
│   │   ├── domainid.c
│   │   ├── domname.c
│   │   ├── eventlog.c
│   │   ├── fileinfo.c
│   │   ├── ftnfoctx.c
│   │   ├── getconfg.c
│   │   ├── getpriv.c
│   │   ├── gettoken.c
│   │   ├── hexdump.c
│   │   ├── initoem.c
│   │   ├── joincrypt.c
│   │   ├── joinp.h
│   │   ├── joinutl.c
│   │   ├── listfunc.c
│   │   ├── loghours.c
│   │   ├── logonp.c
│   │   ├── luidate.c
│   │   ├── luiint.c
│   │   ├── luitext.c
│   │   ├── makefile
│   │   ├── mapdata.c
│   │   ├── memalloc.c
│   │   ├── message.c
│   │   ├── midluser.c
│   │   ├── movestr.c
│   │   ├── msgrutil.c
│   │   ├── namecan.c
│   │   ├── namecmp.c
│   │   ├── names.c
│   │   ├── nameval.c
│   │   ├── netjoin.c
│   │   ├── netsetp.h
│   │   ├── ntstatus.c
│   │   ├── packstr.c
│   │   ├── pathcan.c
│   │   ├── pathcmp.c
│   │   ├── pathtype.c
│   │   ├── prefmax.c
│   │   ├── prtinfo.c
│   │   ├── rdrfsctl.c
│   │   ├── replinfo.c
│   │   ├── rpcbind.c
│   │   ├── rpcfail.c
│   │   ├── secobj.c
│   │   ├── secobj2.c
│   │   ├── sessinfo.c
│   │   ├── sources
│   │   ├── started.c
│   │   ├── strarray.c
│   │   ├── strtail.c
│   │   ├── svcinfo.c
│   │   ├── thread.c
│   │   ├── time.c
│   │   ├── timezone.c
│   │   ├── ultow.c
│   │   ├── usrprop.c
│   │   ├── wcsfuncs.c
│   │   ├── wcsicmp.c
│   │   ├── wksinfo.c
│   │   ├── wtol.c
│   │   └── xlatesvc.c
│   ├── rap/
│   │   ├── arraylen.c
│   │   ├── ascii.c
│   │   ├── auxdata.c
│   │   ├── convert.c
│   │   ├── data.c
│   │   ├── examine.c
│   │   ├── fieldsiz.c
│   │   ├── makefile
│   │   ├── netrap.def
│   │   ├── netrap.rc
│   │   ├── parmnum.c
│   │   ├── pointer.c
│   │   ├── sources
│   │   ├── strucalg.c
│   │   ├── strucsiz.c
│   │   ├── totalsiz.c
│   │   └── validsmb.c
│   ├── rpcxlate/
│   │   ├── rxapi/
│   │   │   ├── audarray.c
│   │   │   ├── audclear.c
│   │   │   ├── audcpvar.c
│   │   │   ├── audread.c
│   │   │   ├── confenum.c
│   │   │   ├── confget.c
│   │   │   ├── confset.c
│   │   │   ├── conn.c
│   │   │   ├── diskenum.c
│   │   │   ├── domain.c
│   │   │   ├── downlevl.h
│   │   │   ├── enum.skl
│   │   │   ├── errclear.c
│   │   │   ├── errconv.c
│   │   │   ├── errread.c
│   │   │   ├── filclose.c
│   │   │   ├── fileenum.c
│   │   │   ├── filgtinf.c
│   │   │   ├── getinfo.skl
│   │   │   ├── makefile
│   │   │   ├── prtdest.c
│   │   │   ├── prtjob.c
│   │   │   ├── prtq.c
│   │   │   ├── rxaccess.c
│   │   │   ├── rxcanon.c
│   │   │   ├── rxchdev.c
│   │   │   ├── rxgroup.c
│   │   │   ├── rxlgenum.c
│   │   │   ├── rxmsg.c
│   │   │   ├── rxshare.c
│   │   │   ├── rxstats.c
│   │   │   ├── rxuser.c
│   │   │   ├── sessconv.c
│   │   │   ├── sesscopy.c
│   │   │   ├── sessdel.c
│   │   │   ├── sessenum.c
│   │   │   ├── sessget.c
│   │   │   ├── sessmtch.c
│   │   │   ├── simple.skl
│   │   │   ├── sources
│   │   │   ├── srvenum.c
│   │   │   ├── srvequiv.c
│   │   │   ├── srvgtinf.c
│   │   │   ├── srvstinf.c
│   │   │   ├── svcctrl.c
│   │   │   ├── svcenum.c
│   │   │   ├── svcgtinf.c
│   │   │   ├── svcinst.c
│   │   │   ├── tod.c
│   │   │   ├── use.c
│   │   │   ├── wksequiv.c
│   │   │   ├── wksgtinf.c
│   │   │   ├── wksgtold.c
│   │   │   ├── wksstinf.c
│   │   │   └── wksuser.c
│   │   ├── rxcommon/
│   │   │   ├── convargs.c
│   │   │   ├── convblk.c
│   │   │   ├── convdata.c
│   │   │   ├── data.c
│   │   │   ├── logsize.c
│   │   │   ├── makefile
│   │   │   ├── pack.c
│   │   │   ├── rcvconv.c
│   │   │   ├── remote.c
│   │   │   ├── reqsize.c
│   │   │   ├── setfield.c
│   │   │   ├── sources
│   │   │   ├── start.c
│   │   │   └── transact.c
│   │   └── dirs
│   ├── svcctrl/
│   │   ├── client/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── svcmap.c
│   │   │   ├── svcmap.h
│   │   │   └── svcstub.c
│   │   ├── dirs
│   │   └── svcdebug.h
│   ├── svcdlls/
│   │   ├── alrsvc/
│   │   │   ├── al.h
│   │   │   ├── alconfig.c
│   │   │   ├── alconfig.h
│   │   │   ├── alformat.c
│   │   │   ├── alformat.h
│   │   │   ├── almain.c
│   │   │   ├── almain.h
│   │   │   ├── alrsvc.def
│   │   │   ├── alrsvc.rc
│   │   │   ├── alrsvc_dll.sld
│   │   │   ├── altest.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── at/
│   │   │   ├── atcmd/
│   │   │   │   ├── at.rc
│   │   │   │   ├── at_exe.sld
│   │   │   │   ├── atcmd.c
│   │   │   │   ├── lmatmsg.mc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── client/
│   │   │   │   ├── atbind.c
│   │   │   │   ├── atclient.h
│   │   │   │   ├── atstub.c
│   │   │   │   ├── atstub.def
│   │   │   │   ├── atsvc_c_stub.c
│   │   │   │   ├── fmt.c
│   │   │   │   ├── handle.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── atsvc.acf
│   │   │   │   ├── atsvc.idl
│   │   │   │   ├── imports.h
│   │   │   │   ├── imports.idl
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── atnames.h
│   │   │   └── dirs
│   │   ├── browser/
│   │   │   ├── client/
│   │   │   │   ├── bowser_c_stub.c
│   │   │   │   ├── brclient.h
│   │   │   │   ├── browbind.c
│   │   │   │   ├── browdeb.c
│   │   │   │   ├── browdeb.rc
│   │   │   │   ├── browstat.c
│   │   │   │   ├── browstat.rc
│   │   │   │   ├── browstub.c
│   │   │   │   ├── brtsenum.c
│   │   │   │   ├── csc.c
│   │   │   │   ├── cscp.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── common/
│   │   │   │   ├── interim.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── utils.c
│   │   │   ├── idl/
│   │   │   │   ├── bowser.acf
│   │   │   │   ├── bowser.idl
│   │   │   │   ├── brnames.h
│   │   │   │   ├── imports.h
│   │   │   │   ├── imports.idl
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── bowqueue.c
│   │   │   │   ├── bowqueue.h
│   │   │   │   ├── bowser_s_stub.c
│   │   │   │   ├── bowsvc.rc
│   │   │   │   ├── br.h
│   │   │   │   ├── brbackup.h
│   │   │   │   ├── brconfig.c
│   │   │   │   ├── brconfig.h
│   │   │   │   ├── brconst.h
│   │   │   │   ├── brdevice.c
│   │   │   │   ├── brdevice.h
│   │   │   │   ├── brdmmstr.c
│   │   │   │   ├── brdomain.c
│   │   │   │   ├── brdomain.h
│   │   │   │   ├── brmain.c
│   │   │   │   ├── brmain.h
│   │   │   │   ├── brmaster.c
│   │   │   │   ├── brmaster.h
│   │   │   │   ├── browsdom.c
│   │   │   │   ├── browsdom.h
│   │   │   │   ├── browser.c
│   │   │   │   ├── browser.def
│   │   │   │   ├── browser.prf
│   │   │   │   ├── browslst.c
│   │   │   │   ├── browslst.h
│   │   │   │   ├── browsnet.c
│   │   │   │   ├── browsnet.h
│   │   │   │   ├── brsec.c
│   │   │   │   ├── brsec.h
│   │   │   │   ├── brutil.c
│   │   │   │   ├── brutil.h
│   │   │   │   ├── brwan.c
│   │   │   │   ├── brwan.h
│   │   │   │   ├── brwins.c
│   │   │   │   ├── brwins.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── sources
│   │   │   │   ├── srvenum.c
│   │   │   │   └── srvenum.h
│   │   │   ├── computer_browser_service_{451cebda-d873-4df2-a0a4-f6788752f0ca}.sld
│   │   │   └── dirs
│   │   ├── dfs/
│   │   │   ├── client/
│   │   │   │   ├── dfsacl.c
│   │   │   │   ├── dfsacl.h
│   │   │   │   ├── dfsstub.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dfscli.acf
│   │   │   ├── dfssrv.acf
│   │   │   ├── dirs
│   │   │   ├── import.h
│   │   │   ├── import.idl
│   │   │   ├── makefil0
│   │   │   └── netdfs.idl
│   │   ├── idl/
│   │   │   ├── imports.h
│   │   │   ├── imports.idl
│   │   │   ├── makefile
│   │   │   ├── msgsvcsend.acf
│   │   │   ├── msgsvcsend.idl
│   │   │   └── sources
│   │   ├── lls/
│   │   │   ├── ccfapi32/
│   │   │   │   ├── res/
│   │   │   │   │   ├── ccfapi32.rc2
│   │   │   │   │   ├── license.ico
│   │   │   │   │   ├── smicons.bmp
│   │   │   │   │   └── warning.ico
│   │   │   │   ├── ccfapi.cpp
│   │   │   │   ├── ccfapi.h
│   │   │   │   ├── ccfapi32.def
│   │   │   │   ├── ccfapi32.rc
│   │   │   │   ├── exports.cpp
│   │   │   │   ├── imagelst.h
│   │   │   │   ├── licobj.cpp
│   │   │   │   ├── licobj.h
│   │   │   │   ├── makefile
│   │   │   │   ├── nlicdlg.cpp
│   │   │   │   ├── nlicdlg.h
│   │   │   │   ├── paper.cpp
│   │   │   │   ├── paper.h
│   │   │   │   ├── pseatdlg.cpp
│   │   │   │   ├── pseatdlg.h
│   │   │   │   ├── psrvdlg.cpp
│   │   │   │   ├── psrvdlg.h
│   │   │   │   ├── remdlg.cpp
│   │   │   │   ├── remdlg.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── source.cpp
│   │   │   │   ├── source.h
│   │   │   │   ├── sources
│   │   │   │   ├── srclist.cpp
│   │   │   │   ├── srclist.h
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── utils.cpp
│   │   │   │   └── utils.h
│   │   │   ├── client/
│   │   │   │   ├── llsevent.mc
│   │   │   │   ├── llsrpc.c
│   │   │   │   ├── llsrpc.def
│   │   │   │   ├── llsrpc.rc
│   │   │   │   ├── llsrpc_c_stub.c
│   │   │   │   ├── lsapi_c_stub.c
│   │   │   │   ├── makefile
│   │   │   │   ├── ntver.rc
│   │   │   │   └── sources
│   │   │   ├── common/
│   │   │   │   ├── debug.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── llscli.acf
│   │   │   │   ├── llsdbg.idl
│   │   │   │   ├── llsimp.idl
│   │   │   │   ├── llsrpc.idl
│   │   │   │   ├── llssrv.acf
│   │   │   │   ├── lsapi.idl
│   │   │   │   ├── lsapicli.acf
│   │   │   │   ├── lsapisrv.acf
│   │   │   │   ├── lsdbgcli.acf
│   │   │   │   ├── lsdbgsrv.acf
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── debug.h
│   │   │   │   ├── llsconst.h
│   │   │   │   ├── llsimp.h
│   │   │   │   ├── lpcstub.h
│   │   │   │   └── rpcutil.h
│   │   │   ├── ntlsapi/
│   │   │   │   ├── lsapi_c_stub.c
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── ntlsapi.c
│   │   │   │   ├── ntlsapi.def
│   │   │   │   ├── ntlsapi.rc
│   │   │   │   ├── rpcstub.c
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── nfr10usr/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── nfr3user/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── retail/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── certdb.c
│   │   │   │   ├── certdb.h
│   │   │   │   ├── dirs
│   │   │   │   ├── gentable.c
│   │   │   │   ├── llsdbg_s_stub.c
│   │   │   │   ├── llsrpc_s_stub.c
│   │   │   │   ├── llsrtl.h
│   │   │   │   ├── llssrv.c
│   │   │   │   ├── llssrv.h
│   │   │   │   ├── llssrv.rc
│   │   │   │   ├── llsutil.c
│   │   │   │   ├── llsutil.h
│   │   │   │   ├── lsapi_s_stub.c
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mapping.c
│   │   │   │   ├── mapping.h
│   │   │   │   ├── msvctbl.c
│   │   │   │   ├── msvctbl.h
│   │   │   │   ├── pack.c
│   │   │   │   ├── pack.h
│   │   │   │   ├── perseat.c
│   │   │   │   ├── perseat.h
│   │   │   │   ├── purchase.c
│   │   │   │   ├── purchase.h
│   │   │   │   ├── registry.c
│   │   │   │   ├── registry.h
│   │   │   │   ├── repl.c
│   │   │   │   ├── repl.h
│   │   │   │   ├── rpc.c
│   │   │   │   ├── scaven.c
│   │   │   │   ├── scaven.h
│   │   │   │   ├── server.c
│   │   │   │   ├── server.h
│   │   │   │   ├── service.c
│   │   │   │   ├── service.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── svctbl.c
│   │   │   │   └── svctbl.h
│   │   │   └── dirs
│   │   ├── logonsrv/
│   │   │   ├── client/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── locator.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── apibuff.c
│   │   │   │   │   ├── cpdata.c
│   │   │   │   │   ├── cpdnssrv.c
│   │   │   │   │   ├── cplogonp.c
│   │   │   │   │   ├── cpnetpdc.c
│   │   │   │   │   ├── cpnlcommon.c
│   │   │   │   │   ├── cpnmcan.c
│   │   │   │   │   ├── cpnmval.c
│   │   │   │   │   ├── cpntstat.c
│   │   │   │   │   ├── logonsrv.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ntcalls.h
│   │   │   │   │   ├── ntwin95.c
│   │   │   │   │   ├── res.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── locdiag/
│   │   │   │   │   ├── cpnetpdc.c
│   │   │   │   │   ├── logon_c_stub.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nlcommon.c
│   │   │   │   │   └── sources
│   │   │   │   ├── winnt5/
│   │   │   │   │   ├── cpnetpdc.c
│   │   │   │   │   ├── logon_c_stub.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── nlcommon.c
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── getdclst.c
│   │   │   │   ├── getdcnam.c
│   │   │   │   ├── logonapi.c
│   │   │   │   ├── rpcbind.c
│   │   │   │   └── ssiapi.c
│   │   │   ├── idl/
│   │   │   │   ├── imports.h
│   │   │   │   ├── imports.idl
│   │   │   │   ├── logon.idl
│   │   │   │   ├── logoncli.acf
│   │   │   │   ├── logonsrv.acf
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── netpdc.c
│   │   │   │   ├── nlbind.h
│   │   │   │   ├── nlcommon.c
│   │   │   │   ├── nlcommon.h
│   │   │   │   └── sources
│   │   │   ├── monitor/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── monutil.c
│   │   │   │   ├── nlmon.c
│   │   │   │   ├── nlmon.rc
│   │   │   │   ├── sources
│   │   │   │   └── winutil.c
│   │   │   ├── nltest/
│   │   │   │   ├── nlsubr/
│   │   │   │   │   ├── chutil_stub.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── netpdc_stub.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── ssiauth_stub.c
│   │   │   │   ├── nltest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── nltestrk/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── placefil.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── setprefdc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── nltest.c
│   │   │   │   ├── nltest.rc
│   │   │   │   ├── nltest1.c
│   │   │   │   ├── nltestrk.c
│   │   │   │   ├── nltestrk.rc
│   │   │   │   ├── setprefdc.c
│   │   │   │   ├── setprefdc.rc
│   │   │   │   └── sources.inc
│   │   │   ├── server/
│   │   │   │   ├── tests/
│   │   │   │   │   ├── fttest.c
│   │   │   │   │   ├── fttest.out
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── site.c
│   │   │   │   │   ├── sitecov.c
│   │   │   │   │   ├── sitey.c
│   │   │   │   │   └── sources
│   │   │   │   ├── announce.c
│   │   │   │   ├── changelg.c
│   │   │   │   ├── changelg.h
│   │   │   │   ├── chutil.c
│   │   │   │   ├── chutil.h
│   │   │   │   ├── dns.c
│   │   │   │   ├── domain.c
│   │   │   │   ├── domain.h
│   │   │   │   ├── ds.c
│   │   │   │   ├── dsgetdc.c
│   │   │   │   ├── error.c
│   │   │   │   ├── ftinfo.c
│   │   │   │   ├── iniparm.h
│   │   │   │   ├── lockingorder.txt
│   │   │   │   ├── logon_s_stub.c
│   │   │   │   ├── logonapi.c
│   │   │   │   ├── logonsrv.h
│   │   │   │   ├── lsarepl.c
│   │   │   │   ├── lsarepl.h
│   │   │   │   ├── lsrvdata.h
│   │   │   │   ├── lsrvrepl.c
│   │   │   │   ├── lsrvutil.c
│   │   │   │   ├── mailslot.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── netlogon.c
│   │   │   │   ├── netlogon.def
│   │   │   │   ├── netlogon.rc
│   │   │   │   ├── nlcommon.c
│   │   │   │   ├── nldebug.h
│   │   │   │   ├── nldns.h
│   │   │   │   ├── nlldap.cxx
│   │   │   │   ├── nlp.c
│   │   │   │   ├── nlp.h
│   │   │   │   ├── nlsecure.c
│   │   │   │   ├── nlsecure.h
│   │   │   │   ├── nlsite.c
│   │   │   │   ├── nlsite.h
│   │   │   │   ├── nlsvc.mof
│   │   │   │   ├── nltrace.c
│   │   │   │   ├── oldstub.c
│   │   │   │   ├── parse.c
│   │   │   │   ├── replutil.c
│   │   │   │   ├── replutil.h
│   │   │   │   ├── rgroups.c
│   │   │   │   ├── samregp.h
│   │   │   │   ├── secpkg.c
│   │   │   │   ├── sources
│   │   │   │   ├── srvsess.c
│   │   │   │   ├── ssiapi.c
│   │   │   │   ├── ssiapi.h
│   │   │   │   ├── ssiauth.c
│   │   │   │   ├── ssiinit.h
│   │   │   │   ├── trustutl.c
│   │   │   │   ├── worker.c
│   │   │   │   └── worker.h
│   │   │   ├── _netjoin_component_description.htm
│   │   │   ├── dirs
│   │   │   └── netlogon_netjoin_{305b11f4-f74f-483b-9c01-d9dcc7aa0eb0}.sld
│   │   ├── msgsvc/
│   │   │   ├── client/
│   │   │   │   ├── makefile
│   │   │   │   ├── msg.c
│   │   │   │   ├── msgbind.c
│   │   │   │   ├── msgstub.c
│   │   │   │   ├── msgsvc_c_stub.c
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── imports.h
│   │   │   │   ├── imports.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── msgnames.h
│   │   │   │   ├── msgsvc.acf
│   │   │   │   ├── msgsvc.idl
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── apidata.c
│   │   │   │   ├── apiutil.c
│   │   │   │   ├── apiutil.h
│   │   │   │   ├── data.c
│   │   │   │   ├── display.c
│   │   │   │   ├── fmtncbna.c
│   │   │   │   ├── grpmsngr.c
│   │   │   │   ├── heap.c
│   │   │   │   ├── heap.h
│   │   │   │   ├── makefile
│   │   │   │   ├── meslog.c
│   │   │   │   ├── mesprint.c
│   │   │   │   ├── msgapi.c
│   │   │   │   ├── msgdata.h
│   │   │   │   ├── msgdbg.h
│   │   │   │   ├── msginit.c
│   │   │   │   ├── msgmain.c
│   │   │   │   ├── msgnbios.c
│   │   │   │   ├── msgsec.c
│   │   │   │   ├── msgsec.h
│   │   │   │   ├── msgsvc.def
│   │   │   │   ├── msgsvc.rc
│   │   │   │   ├── msgsvc_dll.sld
│   │   │   │   ├── msgsvc_s_stub.c
│   │   │   │   ├── msgsvcsend_s_stub.c
│   │   │   │   ├── msrv.h
│   │   │   │   ├── servenam.c
│   │   │   │   ├── servencb.c
│   │   │   │   ├── sighandl.c
│   │   │   │   ├── smbcheck.c
│   │   │   │   ├── sources
│   │   │   │   ├── threads.c
│   │   │   │   ├── wakupsem.c
│   │   │   │   └── winstmsg.c
│   │   │   └── dirs
│   │   ├── nwsap/
│   │   │   ├── client/
│   │   │   │   ├── advapi.c
│   │   │   │   ├── bindlib.c
│   │   │   │   ├── init.c
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── saplpc.h
│   │   ├── repl/
│   │   │   ├── client/
│   │   │   │   ├── expstub.c
│   │   │   │   ├── impstub.c
│   │   │   │   ├── makefile
│   │   │   │   ├── replstub.c
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── seclogon/
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── seclogon.idl
│   │   │   │   └── sources
│   │   │   ├── notify/
│   │   │   │   ├── makefile
│   │   │   │   ├── recovery.cxx
│   │   │   │   ├── resource.h
│   │   │   │   ├── sclgntfy.cxx
│   │   │   │   ├── sclgntfy.def
│   │   │   │   ├── sclgntfy.hxx
│   │   │   │   ├── sclgntfy.rc
│   │   │   │   ├── sources
│   │   │   │   └── uevents.mc
│   │   │   ├── server/
│   │   │   │   ├── dbgdef.h
│   │   │   │   ├── makefile
│   │   │   │   ├── profile.c
│   │   │   │   ├── seclogon.c
│   │   │   │   ├── seclogon.def
│   │   │   │   ├── seclogon.rc
│   │   │   │   ├── seclogon_s_stub.c
│   │   │   │   ├── sources
│   │   │   │   └── stringid.h
│   │   │   ├── dirs
│   │   │   ├── runas_component_description.htm
│   │   │   └── runas_service_{e79e6a6a-3a04-43c9-bbea-7add7472222f}.sld
│   │   ├── srvsvc/
│   │   │   ├── client/
│   │   │   │   ├── adtwrap.c
│   │   │   │   ├── csc.c
│   │   │   │   ├── cscp.h
│   │   │   │   ├── dfsstub.c
│   │   │   │   ├── makefile
│   │   │   │   ├── radmin.c
│   │   │   │   ├── sources
│   │   │   │   ├── srvbind.c
│   │   │   │   ├── srvstub.c
│   │   │   │   ├── srvsvc_c_stub.c
│   │   │   │   └── tsrvsvc.c
│   │   │   ├── idl/
│   │   │   │   ├── adtcomn.h
│   │   │   │   ├── import.h
│   │   │   │   ├── import.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── srvnames.h
│   │   │   │   ├── srvsvc.acf
│   │   │   │   └── srvsvc.idl
│   │   │   ├── lib/
│   │   │   │   ├── adtcomn.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── adtsrv.c
│   │   │   │   ├── canon.c
│   │   │   │   ├── cdev.c
│   │   │   │   ├── cdevq.c
│   │   │   │   ├── cmdline.c
│   │   │   │   ├── conn.c
│   │   │   │   ├── dfs.c
│   │   │   │   ├── disk.c
│   │   │   │   ├── file.c
│   │   │   │   ├── internal.c
│   │   │   │   ├── makefile
│   │   │   │   ├── registry.c
│   │   │   │   ├── scavengr.c
│   │   │   │   ├── security.c
│   │   │   │   ├── sess.c
│   │   │   │   ├── share.c
│   │   │   │   ├── sources
│   │   │   │   ├── srvconfg.h
│   │   │   │   ├── srvinfo.c
│   │   │   │   ├── srvmain.c
│   │   │   │   ├── srvsvc.def
│   │   │   │   ├── srvsvc.rc
│   │   │   │   ├── srvsvc_s_stub.c
│   │   │   │   ├── srvsvcp.h
│   │   │   │   ├── ssdata.c
│   │   │   │   ├── ssdata.h
│   │   │   │   ├── ssdebug.h
│   │   │   │   ├── ssinit.c
│   │   │   │   ├── ssreg.h
│   │   │   │   ├── sssec.h
│   │   │   │   ├── sssubs.c
│   │   │   │   ├── stats.c
│   │   │   │   ├── tod.c
│   │   │   │   ├── xport.c
│   │   │   │   ├── xsdata.c
│   │   │   │   ├── xsdata.h
│   │   │   │   ├── xsinit.c
│   │   │   │   └── xsproc.c
│   │   │   ├── dirs
│   │   │   └── import.idl
│   │   ├── upssvc/
│   │   │   ├── apcsmart/
│   │   │   │   ├── _defs.h
│   │   │   │   ├── apc.h
│   │   │   │   ├── apcdrvr.cxx
│   │   │   │   ├── apcdrvr.h
│   │   │   │   ├── apcobj.cxx
│   │   │   │   ├── apcobj.h
│   │   │   │   ├── apcsemnt.cxx
│   │   │   │   ├── apcsemnt.h
│   │   │   │   ├── apcups.cxx
│   │   │   │   ├── apcups.def
│   │   │   │   ├── apcups.h
│   │   │   │   ├── apcups.rc
│   │   │   │   ├── attrib.cxx
│   │   │   │   ├── attrib.h
│   │   │   │   ├── backups.cxx
│   │   │   │   ├── backups.h
│   │   │   │   ├── badbatts.cxx
│   │   │   │   ├── badbatts.h
│   │   │   │   ├── batcalt.cxx
│   │   │   │   ├── batcalt.h
│   │   │   │   ├── batpacks.cxx
│   │   │   │   ├── batpacks.h
│   │   │   │   ├── battcaps.cxx
│   │   │   │   ├── battcaps.h
│   │   │   │   ├── battcond.cxx
│   │   │   │   ├── battcond.h
│   │   │   │   ├── battmgr.cxx
│   │   │   │   ├── battmgr.h
│   │   │   │   ├── battrep.cxx
│   │   │   │   ├── battrep.h
│   │   │   │   ├── bypmodes.cxx
│   │   │   │   ├── bypmodes.h
│   │   │   │   ├── cdefine.h
│   │   │   │   ├── cdevice.cxx
│   │   │   │   ├── cdevice.h
│   │   │   │   ├── cfgcodes.h
│   │   │   │   ├── cfgmgr.cxx
│   │   │   │   ├── cfgmgr.h
│   │   │   │   ├── chgsensr.cxx
│   │   │   │   ├── chgsensr.h
│   │   │   │   ├── codes.h
│   │   │   │   ├── comctrl.cxx
│   │   │   │   ├── comctrl.h
│   │   │   │   ├── contrlr.cxx
│   │   │   │   ├── contrlr.h
│   │   │   │   ├── coprites.cxx
│   │   │   │   ├── coprites.h
│   │   │   │   ├── cwccons.h
│   │   │   │   ├── datalog.h
│   │   │   │   ├── datetime.cxx
│   │   │   │   ├── datetime.h
│   │   │   │   ├── dcfrmrev.cxx
│   │   │   │   ├── dcfrmrev.h
│   │   │   │   ├── dcomctrl.cxx
│   │   │   │   ├── dcomctrl.h
│   │   │   │   ├── devctrl.cxx
│   │   │   │   ├── devctrl.h
│   │   │   │   ├── device.cxx
│   │   │   │   ├── device.h
│   │   │   │   ├── dispatch.cxx
│   │   │   │   ├── dispatch.h
│   │   │   │   ├── eeprom.cxx
│   │   │   │   ├── eeprom.h
│   │   │   │   ├── err.h
│   │   │   │   ├── errlog.h
│   │   │   │   ├── errlogr.cxx
│   │   │   │   ├── errlogr.h
│   │   │   │   ├── event.cxx
│   │   │   │   ├── event.h
│   │   │   │   ├── eventime.cxx
│   │   │   │   ├── eventime.h
│   │   │   │   ├── evntlog.h
│   │   │   │   ├── firmman.cxx
│   │   │   │   ├── firmman.h
│   │   │   │   ├── firmrevs.cxx
│   │   │   │   ├── firmrevs.h
│   │   │   │   ├── icodes.h
│   │   │   │   ├── isa.h
│   │   │   │   ├── itemcode.cxx
│   │   │   │   ├── itemcode.h
│   │   │   │   ├── list.cxx
│   │   │   │   ├── list.h
│   │   │   │   ├── litesnsr.cxx
│   │   │   │   ├── litesnsr.h
│   │   │   │   ├── lobatdur.cxx
│   │   │   │   ├── lobatdur.h
│   │   │   │   ├── mainapp.cxx
│   │   │   │   ├── mainapp.h
│   │   │   │   ├── makefile
│   │   │   │   ├── manudate.cxx
│   │   │   │   ├── manudate.h
│   │   │   │   ├── matrix.cxx
│   │   │   │   ├── matrix.h
│   │   │   │   ├── message.cxx
│   │   │   │   ├── message.h
│   │   │   │   ├── mutexlck.h
│   │   │   │   ├── mutexnt.cxx
│   │   │   │   ├── mutexnt.h
│   │   │   │   ├── node.cxx
│   │   │   │   ├── node.h
│   │   │   │   ├── ntcfgmgr.cxx
│   │   │   │   ├── ntcfgmgr.h
│   │   │   │   ├── ntport.cxx
│   │   │   │   ├── ntsrvap.cxx
│   │   │   │   ├── ntsrvap.h
│   │   │   │   ├── ntthrd.cxx
│   │   │   │   ├── nttimmn.cxx
│   │   │   │   ├── nttimmn.h
│   │   │   │   ├── pollparm.cxx
│   │   │   │   ├── pollparm.h
│   │   │   │   ├── protlist.cxx
│   │   │   │   ├── protlist.h
│   │   │   │   ├── proto.cxx
│   │   │   │   ├── proto.h
│   │   │   │   ├── protsimp.cxx
│   │   │   │   ├── protsimp.h
│   │   │   │   ├── protsmrt.cxx
│   │   │   │   ├── protsmrt.h
│   │   │   │   ├── regdefs.h
│   │   │   │   ├── replbatt.cxx
│   │   │   │   ├── replbatt.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── runtrems.cxx
│   │   │   │   ├── runtrems.h
│   │   │   │   ├── scan.cxx
│   │   │   │   ├── scan.h
│   │   │   │   ├── semaphor.h
│   │   │   │   ├── sensor.cxx
│   │   │   │   ├── sensor.h
│   │   │   │   ├── serport.cxx
│   │   │   │   ├── serport.h
│   │   │   │   ├── servapp.cxx
│   │   │   │   ├── servapp.h
│   │   │   │   ├── shutdel.cxx
│   │   │   │   ├── shutdel.h
│   │   │   │   ├── simpsens.h
│   │   │   │   ├── slist.cxx
│   │   │   │   ├── slist.h
│   │   │   │   ├── smart_driver.rc
│   │   │   │   ├── smartups.cxx
│   │   │   │   ├── smartups.h
│   │   │   │   ├── smboosen.cxx
│   │   │   │   ├── smboosen.h
│   │   │   │   ├── smrtsens.h
│   │   │   │   ├── sortable.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdcfg.cxx
│   │   │   │   ├── stream.cxx
│   │   │   │   ├── stream.h
│   │   │   │   ├── stsensor.cxx
│   │   │   │   ├── stsensor.h
│   │   │   │   ├── sysstate.h
│   │   │   │   ├── tattrib.cxx
│   │   │   │   ├── tattrib.h
│   │   │   │   ├── thrdable.cxx
│   │   │   │   ├── thrdable.h
│   │   │   │   ├── thread.h
│   │   │   │   ├── thsensor.cxx
│   │   │   │   ├── thsensor.h
│   │   │   │   ├── timer.cxx
│   │   │   │   ├── timer.h
│   │   │   │   ├── timerman.cxx
│   │   │   │   ├── timerman.h
│   │   │   │   ├── tokenstr.cxx
│   │   │   │   ├── tokenstr.h
│   │   │   │   ├── towdels.cxx
│   │   │   │   ├── towdels.h
│   │   │   │   ├── trans.cxx
│   │   │   │   ├── trans.h
│   │   │   │   ├── trimsen.cxx
│   │   │   │   ├── trimsen.h
│   │   │   │   ├── tripregs.cxx
│   │   │   │   ├── tripregs.h
│   │   │   │   ├── turnoff.cxx
│   │   │   │   ├── turnoff.h
│   │   │   │   ├── ulinecon.cxx
│   │   │   │   ├── ulinecon.h
│   │   │   │   ├── ulinkdef.h
│   │   │   │   ├── unssens.cxx
│   │   │   │   ├── unssens.h
│   │   │   │   ├── update.cxx
│   │   │   │   ├── update.h
│   │   │   │   ├── ups.cxx
│   │   │   │   ├── ups.h
│   │   │   │   ├── ups2slep.cxx
│   │   │   │   ├── ups2slep.h
│   │   │   │   ├── upsdev.cxx
│   │   │   │   ├── upsdev.h
│   │   │   │   ├── upsidsen.cxx
│   │   │   │   ├── upsidsen.h
│   │   │   │   ├── upsmodl.cxx
│   │   │   │   ├── upsmodl.h
│   │   │   │   ├── upsmsgs.h
│   │   │   │   ├── upsrc.h
│   │   │   │   ├── upsreg.c
│   │   │   │   ├── upsreg.h
│   │   │   │   ├── upssers.cxx
│   │   │   │   ├── upssers.h
│   │   │   │   ├── utils.cxx
│   │   │   │   ├── utils.h
│   │   │   │   ├── w32utils.cxx
│   │   │   │   └── w32utils.h
│   │   │   ├── upsexe/
│   │   │   │   ├── cmdexe.c
│   │   │   │   ├── cmdexe.h
│   │   │   │   ├── driver.c
│   │   │   │   ├── driver.h
│   │   │   │   ├── eventlog.c
│   │   │   │   ├── eventlog.h
│   │   │   │   ├── events.h
│   │   │   │   ├── gnrcups.c
│   │   │   │   ├── gnrcups.h
│   │   │   │   ├── gnrcups.rc
│   │   │   │   ├── hibernate.c
│   │   │   │   ├── hibernate.h
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── notifier.c
│   │   │   │   ├── notifier.h
│   │   │   │   ├── polmgr.c
│   │   │   │   ├── polmgr.h
│   │   │   │   ├── regdefs.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── run_states.c
│   │   │   │   ├── run_states.h
│   │   │   │   ├── running_statmach.c
│   │   │   │   ├── running_statmach.h
│   │   │   │   ├── service.c
│   │   │   │   ├── service.h
│   │   │   │   ├── shutdown.c
│   │   │   │   ├── shutdown.h
│   │   │   │   ├── sources
│   │   │   │   ├── states.c
│   │   │   │   ├── states.h
│   │   │   │   ├── statmach.c
│   │   │   │   ├── statmach.h
│   │   │   │   ├── test_main.c
│   │   │   │   ├── ups.rc
│   │   │   │   ├── upsmsg.h
│   │   │   │   ├── upsreg.c
│   │   │   │   └── upsreg.h
│   │   │   └── dirs
│   │   ├── wkssvc/
│   │   │   ├── client/
│   │   │   │   ├── csc.c
│   │   │   │   ├── cscp.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wksbind.c
│   │   │   │   ├── wksstub.c
│   │   │   │   ├── wksstub.def
│   │   │   │   ├── wkssvc_c_stub.c
│   │   │   │   ├── wsclient.h
│   │   │   │   ├── wstest.c
│   │   │   │   ├── wstinv.c
│   │   │   │   ├── wstsend.c
│   │   │   │   └── wstsenum.c
│   │   │   ├── idl/
│   │   │   │   ├── imports.h
│   │   │   │   ├── imports.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wkssvc.acf
│   │   │   │   ├── wkssvc.idl
│   │   │   │   └── wsnames.h
│   │   │   ├── server/
│   │   │   │   ├── dfsgluon.h
│   │   │   │   ├── dominfo.c
│   │   │   │   ├── dominfo.h
│   │   │   │   ├── join.c
│   │   │   │   ├── makefile
│   │   │   │   ├── message.c
│   │   │   │   ├── msgsvcsend_c_stub.c
│   │   │   │   ├── msgutil.c
│   │   │   │   ├── sources
│   │   │   │   ├── useaddel.c
│   │   │   │   ├── usegenum.c
│   │   │   │   ├── user.c
│   │   │   │   ├── useutil.c
│   │   │   │   ├── wkssvc.def
│   │   │   │   ├── wkssvc.rc
│   │   │   │   ├── wkssvc_s_stub.c
│   │   │   │   ├── wksta.c
│   │   │   │   ├── ws.h
│   │   │   │   ├── wsbind.h
│   │   │   │   ├── wsconfig.c
│   │   │   │   ├── wsconfig.h
│   │   │   │   ├── wsdevice.c
│   │   │   │   ├── wsdevice.h
│   │   │   │   ├── wsdfs.c
│   │   │   │   ├── wsdfs.h
│   │   │   │   ├── wslogon.c
│   │   │   │   ├── wslsa.c
│   │   │   │   ├── wslsa.h
│   │   │   │   ├── wsmain.c
│   │   │   │   ├── wsmain.h
│   │   │   │   ├── wsmsg.h
│   │   │   │   ├── wsregcfg.c
│   │   │   │   ├── wsregcfg.h
│   │   │   │   ├── wssec.c
│   │   │   │   ├── wssec.h
│   │   │   │   ├── wssend.c
│   │   │   │   ├── wsstats.c
│   │   │   │   ├── wsuse.h
│   │   │   │   ├── wsutil.c
│   │   │   │   ├── wsutil.h
│   │   │   │   └── wswksta.h
│   │   │   └── dirs
│   │   └── dirs
│   ├── svcimgs/
│   │   ├── ntrepl/
│   │   │   ├── frs/
│   │   │   │   ├── compress.c
│   │   │   │   ├── ds.c
│   │   │   │   ├── fetch.c
│   │   │   │   ├── frsapi_s_stub.c
│   │   │   │   ├── frscomm.c
│   │   │   │   ├── frsdelcs.c
│   │   │   │   ├── frserror.c
│   │   │   │   ├── frsevent.c
│   │   │   │   ├── frsexcpt.c
│   │   │   │   ├── frsrpc.c
│   │   │   │   ├── frsrpc_c_stub.c
│   │   │   │   ├── frsrpc_s_stub.c
│   │   │   │   ├── frssndcs.c
│   │   │   │   ├── frstest.c
│   │   │   │   ├── frsthrd.c
│   │   │   │   ├── initsync.c
│   │   │   │   ├── install.c
│   │   │   │   ├── makefile
│   │   │   │   ├── replica.c
│   │   │   │   ├── runfirst.cmd
│   │   │   │   ├── sources
│   │   │   │   ├── stage.c
│   │   │   │   └── vvjoin.c
│   │   │   ├── frswmipv/
│   │   │   │   ├── frscomsv.cpp
│   │   │   │   ├── frswmipv.cpp
│   │   │   │   ├── frswmipv.h
│   │   │   │   ├── frswmipv.mof
│   │   │   │   ├── makefile
│   │   │   │   ├── ntfrscfg.mof
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── frsapi.acf
│   │   │   │   ├── frsapi.idl
│   │   │   │   ├── frsrpc.acf
│   │   │   │   ├── frsrpc.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── perffrs.acf
│   │   │   │   ├── perffrs.idl
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── config.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── eventlog.h
│   │   │   │   ├── fileno.h
│   │   │   │   ├── frs.h
│   │   │   │   ├── frsalloc.h
│   │   │   │   ├── frserror.h
│   │   │   │   ├── frsinrpc.h
│   │   │   │   ├── frssup.h
│   │   │   │   ├── frstrace.h
│   │   │   │   ├── genhash.h
│   │   │   │   ├── global.h
│   │   │   │   ├── info.h
│   │   │   │   ├── jet.h
│   │   │   │   ├── ntfrsres.h
│   │   │   │   ├── ntreppch.h
│   │   │   │   ├── ntreppcx.h
│   │   │   │   ├── perrepsr.h
│   │   │   │   ├── replutil.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── schema.h
│   │   │   │   ├── string.rc
│   │   │   │   ├── tablefcn.h
│   │   │   │   └── test.h
│   │   │   ├── main/
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── mkdso/
│   │   │   │   ├── makefile
│   │   │   │   ├── mkdso.h
│   │   │   │   ├── mkdsoe.cxx
│   │   │   │   └── sources
│   │   │   ├── mkdsx/
│   │   │   │   ├── test/
│   │   │   │   │   ├── mkdsx.dat
│   │   │   │   │   └── topo.dat
│   │   │   │   ├── makefile
│   │   │   │   ├── mkdsx.cmd
│   │   │   │   ├── mkdsx.h
│   │   │   │   ├── mkdsxe.cxx
│   │   │   │   ├── mkhubbchtop.cmd
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   └── topchk.cmd
│   │   │   ├── ntfrsapi/
│   │   │   │   ├── frsapi_c_stub.c
│   │   │   │   ├── makefile
│   │   │   │   ├── ntfrsapi.c
│   │   │   │   ├── ntfrsapi.def
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── ntfrsres/
│   │   │   │   ├── makefile
│   │   │   │   ├── ntfrsres.def
│   │   │   │   ├── ntfrsres.mc
│   │   │   │   ├── sources
│   │   │   │   └── string.rc
│   │   │   ├── ntfrsupg/
│   │   │   │   ├── makefile
│   │   │   │   ├── ntfrsupg.cxx
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── ntfrsutl/
│   │   │   │   ├── makefile
│   │   │   │   ├── ntfrsutl.c
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── perfdll/
│   │   │   │   ├── genfiles.cmd
│   │   │   │   ├── genfiles.mak
│   │   │   │   ├── makefile
│   │   │   │   ├── ntfrscon.h
│   │   │   │   ├── ntfrscon.ini
│   │   │   │   ├── ntfrscon.int
│   │   │   │   ├── ntfrscon.pl
│   │   │   │   ├── ntfrsprf.def
│   │   │   │   ├── ntfrsrep.h
│   │   │   │   ├── ntfrsrep.ini
│   │   │   │   ├── ntfrsrep.int
│   │   │   │   ├── ntfrsrep.pl
│   │   │   │   ├── perfconn.c
│   │   │   │   ├── perffrs_c_stub.c
│   │   │   │   ├── perfmain.c
│   │   │   │   ├── perfset.c
│   │   │   │   ├── perfutil.c
│   │   │   │   ├── perfutil.h
│   │   │   │   ├── readme
│   │   │   │   ├── repconn.h
│   │   │   │   ├── repset.h
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── perfmon/
│   │   │   │   ├── makefile
│   │   │   │   ├── perffrs_s_stub.c
│   │   │   │   ├── perrepsr.c
│   │   │   │   └── sources
│   │   │   ├── repl/
│   │   │   │   ├── chgorder.c
│   │   │   │   ├── createdb.c
│   │   │   │   ├── journal.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── ntfrs.mof
│   │   │   │   ├── outlog.c
│   │   │   │   ├── schema.c
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── setup/
│   │   │   │   ├── dscheck/
│   │   │   │   │   ├── dscheck.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── registry/
│   │   │   │   │   ├── ntfrs.reg
│   │   │   │   │   ├── regdump.cmd
│   │   │   │   │   ├── regload.cmd
│   │   │   │   │   └── setsev.reg
│   │   │   │   ├── service/
│   │   │   │   │   ├── service.c
│   │   │   │   │   └── sources
│   │   │   │   └── setupreg.cmd
│   │   │   ├── support/
│   │   │   │   ├── ldaputil.c
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── dstree/
│   │   │   │   │   ├── dstree.add
│   │   │   │   │   ├── dstree.cxx
│   │   │   │   │   ├── dstree.del
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── frs/
│   │   │   │   │   ├── frs.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── frscompress/
│   │   │   │   │   ├── frscompress.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── frsconv/
│   │   │   │   │   ├── frsconv.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── frsexts/
│   │   │   │   │   ├── frsexts.cxx
│   │   │   │   │   ├── frsexts.def
│   │   │   │   │   ├── frsexts.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── jetwalk/
│   │   │   │   │   ├── jetwalk.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── ntdev/
│   │   │   │   │   ├── getlogs.cmd
│   │   │   │   │   ├── qcheck.cmd
│   │   │   │   │   ├── qdiff.cmd
│   │   │   │   │   ├── qdir.cmd
│   │   │   │   │   ├── qscript.cmd
│   │   │   │   │   ├── sysvoltst.cmd
│   │   │   │   │   └── whatbld.cmd
│   │   │   │   ├── ntdsdfs/
│   │   │   │   │   ├── chkdbg.cmd
│   │   │   │   │   └── chkver.cmd
│   │   │   │   ├── privs/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── privs.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── 3wayring.ini
│   │   │   │   ├── cre_2s.cmd
│   │   │   │   ├── cre_3s.cmd
│   │   │   │   ├── cresrv.cmd
│   │   │   │   ├── datatest.cmd
│   │   │   │   ├── frstrack.cmd
│   │   │   │   ├── frstrck1.cmd
│   │   │   │   ├── initfrst.cmd
│   │   │   │   ├── mk1tstvl.cmd
│   │   │   │   ├── mktstvol.cmd
│   │   │   │   ├── morphtst.cmd
│   │   │   │   ├── newfrs.cmd
│   │   │   │   ├── pscomp.cmd
│   │   │   │   ├── queryfrs.cmd
│   │   │   │   ├── rdytst.cmd
│   │   │   │   ├── reformat.cmd
│   │   │   │   ├── sample_regression_run.txt
│   │   │   │   ├── setntsd.cmd
│   │   │   │   ├── setntsd.reg
│   │   │   │   ├── t4.cmd
│   │   │   │   ├── t5.cmd
│   │   │   │   ├── topology.xls
│   │   │   │   ├── tscript.cmd
│   │   │   │   └── usndmpfmt.cmd
│   │   │   ├── util/
│   │   │   │   ├── config.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── eventlog.c
│   │   │   │   ├── frsalloc.c
│   │   │   │   ├── frsmsg.mc
│   │   │   │   ├── frssrvc.c
│   │   │   │   ├── frstable.c
│   │   │   │   ├── genhash.c
│   │   │   │   ├── guidname.c
│   │   │   │   ├── info.c
│   │   │   │   ├── makefile
│   │   │   │   ├── name.c
│   │   │   │   ├── ntutils.c
│   │   │   │   ├── qhash.c
│   │   │   │   ├── queue.c
│   │   │   │   ├── sources
│   │   │   │   ├── staging.c
│   │   │   │   ├── util.c
│   │   │   │   ├── vvector.c
│   │   │   │   └── waittime.c
│   │   │   ├── build_sack.cmd
│   │   │   ├── buildall.cmd
│   │   │   ├── buildexp.cmd
│   │   │   ├── buildmsg.cmd
│   │   │   ├── dirs
│   │   │   ├── fileloop.cmd
│   │   │   ├── flippub.cmd
│   │   │   ├── getdbext.cmd
│   │   │   ├── logrange.cmd
│   │   │   ├── logscan.cmd
│   │   │   ├── pscomp.cmd
│   │   │   ├── qlscan.cmd
│   │   │   ├── readme.txt
│   │   │   ├── repconn.c
│   │   │   ├── repset.c
│   │   │   ├── testperf.cmd
│   │   │   └── topology.xls
│   │   └── dirs
│   ├── xactsrv/
│   │   ├── apiacces.c
│   │   ├── apiacct.c
│   │   ├── apichdev.c
│   │   ├── apiconn.c
│   │   ├── apifile.c
│   │   ├── apigroup.c
│   │   ├── apilogon.c
│   │   ├── apimsg.c
│   │   ├── apipath.c
│   │   ├── apiprint.c
│   │   ├── apisess.c
│   │   ├── apishare.c
│   │   ├── apisrv.c
│   │   ├── apistats.c
│   │   ├── apistubs.c
│   │   ├── apisvc.c
│   │   ├── apitime.c
│   │   ├── apiuse.c
│   │   ├── apiuser.c
│   │   ├── apiwksta.c
│   │   ├── changepw.c
│   │   ├── changepw.h
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wkstadef.h
│   │   ├── xactsrv.def
│   │   ├── xactsrv.rc
│   │   ├── xactsrvp.h
│   │   ├── xsconst.h
│   │   ├── xsdata.c
│   │   ├── xsdebug.h
│   │   ├── xsdef16.h
│   │   ├── xsparm16.h
│   │   ├── xsprocsp.h
│   │   ├── xssubs.c
│   │   ├── xsunicod.c
│   │   └── xsunicod.h
│   └── dirs
├── nlrepl/
│   ├── makefile
│   ├── nlrepl.c
│   └── sources
├── nw/
│   ├── convert/
│   │   ├── logview/
│   │   │   ├── fv300.ico
│   │   │   ├── fvfile.c
│   │   │   ├── fvfind.c
│   │   │   ├── fvinit.c
│   │   │   ├── fvopen.c
│   │   │   ├── fvprint.c
│   │   │   ├── logview.c
│   │   │   ├── logview.dlg
│   │   │   ├── logview.h
│   │   │   ├── logview.rc
│   │   │   ├── makefile
│   │   │   ├── note300.ico
│   │   │   ├── sources
│   │   │   └── version.h
│   │   ├── nwconv/
│   │   │   ├── aboutbox.c
│   │   │   ├── columnlb.c
│   │   │   ├── columnlb.h
│   │   │   ├── constant.h
│   │   │   ├── convapi.h
│   │   │   ├── ctlspriv.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── encrypt.c
│   │   │   ├── error.c
│   │   │   ├── error.h
│   │   │   ├── fastcopy.c
│   │   │   ├── fcopy.c
│   │   │   ├── filedlg.c
│   │   │   ├── filedlg.h
│   │   │   ├── fileicon.bmp
│   │   │   ├── filesel.c
│   │   │   ├── filesel.h
│   │   │   ├── fpnwapi.h
│   │   │   ├── globals.h
│   │   │   ├── helpid.h
│   │   │   ├── hierchk.bmp
│   │   │   ├── hierdraw.c
│   │   │   ├── hierdraw.h
│   │   │   ├── hierfile.c
│   │   │   ├── hierfile.h
│   │   │   ├── hiericon.bmp
│   │   │   ├── loghours.c
│   │   │   ├── loghours.h
│   │   │   ├── makefile
│   │   │   ├── map.c
│   │   │   ├── map.h
│   │   │   ├── mem.c
│   │   │   ├── mem.h
│   │   │   ├── moveit.ico
│   │   │   ├── netutil.c
│   │   │   ├── netutil.h
│   │   │   ├── ntnetapi.c
│   │   │   ├── ntnetapi.h
│   │   │   ├── ntsecapi.h
│   │   │   ├── nwconv.c
│   │   │   ├── nwconv.h
│   │   │   ├── nwconv.rc
│   │   │   ├── nwlog.c
│   │   │   ├── nwlog.h
│   │   │   ├── nwnetapi.c
│   │   │   ├── nwnetapi.h
│   │   │   ├── nwrights.h
│   │   │   ├── resource.h
│   │   │   ├── sbrowse.c
│   │   │   ├── sbrowse.h
│   │   │   ├── servlist.c
│   │   │   ├── servlist.h
│   │   │   ├── sizebarh.cur
│   │   │   ├── sources
│   │   │   ├── statbox.c
│   │   │   ├── statbox.h
│   │   │   ├── strings.h
│   │   │   ├── switches.h
│   │   │   ├── tab.c
│   │   │   ├── tab.h
│   │   │   ├── transfer.c
│   │   │   ├── transfer.h
│   │   │   ├── userdlg.c
│   │   │   ├── userdlg.h
│   │   │   ├── usrprop.c
│   │   │   ├── usrprop.h
│   │   │   ├── utils.c
│   │   │   ├── utils.h
│   │   │   ├── version.h
│   │   │   ├── vlist.h
│   │   │   └── vlistint.h
│   │   └── dirs
│   ├── event/
│   │   ├── dummy.c
│   │   ├── events.rc
│   │   ├── makefile
│   │   ├── nwevent.def
│   │   ├── nwevent.mc
│   │   ├── reg.ini
│   │   └── sources
│   ├── fpnw/
│   │   ├── client/
│   │   │   ├── encrypt.c
│   │   │   ├── fpnwclnt.def
│   │   │   ├── fpnwclnt.rc
│   │   │   ├── logon.c
│   │   │   ├── makefile
│   │   │   ├── ncpbind.c
│   │   │   ├── ncpstub.c
│   │   │   ├── ncpsvc_c_stub.c
│   │   │   ├── notify.c
│   │   │   ├── nwsutil.c
│   │   │   └── sources
│   │   ├── idl/
│   │   │   ├── imports.idl
│   │   │   ├── makefile
│   │   │   ├── ncpsvc.acf
│   │   │   ├── ncpsvc.idl
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── imports.h
│   │   │   ├── nwprint.h
│   │   │   ├── nwsutil.h
│   │   │   └── srvnames.h
│   │   ├── dirs
│   │   └── nwsplace.txt
│   ├── inc/
│   │   ├── br/
│   │   │   └── messages.inc
│   │   ├── chs/
│   │   │   └── messages.inc
│   │   ├── cht/
│   │   │   └── messages.inc
│   │   ├── cs/
│   │   │   └── messages.inc
│   │   ├── da/
│   │   │   └── messages.inc
│   │   ├── el/
│   │   │   └── messages.inc
│   │   ├── es/
│   │   │   └── messages.inc
│   │   ├── fi/
│   │   │   └── messages.inc
│   │   ├── fr/
│   │   │   └── messages.inc
│   │   ├── ger/
│   │   │   └── messages.inc
│   │   ├── hu/
│   │   │   └── messages.inc
│   │   ├── it/
│   │   │   └── messages.inc
│   │   ├── jpn/
│   │   │   └── messages.inc
│   │   ├── kor/
│   │   │   └── messages.inc
│   │   ├── nl/
│   │   │   └── messages.inc
│   │   ├── no/
│   │   │   └── messages.inc
│   │   ├── pl/
│   │   │   └── messages.inc
│   │   ├── pt/
│   │   │   └── messages.inc
│   │   ├── ru/
│   │   │   └── messages.inc
│   │   ├── sv/
│   │   │   └── messages.inc
│   │   ├── tr/
│   │   │   └── messages.inc
│   │   ├── usa/
│   │   │   └── messages.inc
│   │   ├── ncp.h
│   │   ├── nds.h
│   │   ├── ndsapi32.h
│   │   ├── ntddnwfs.h
│   │   ├── nwcanon.h
│   │   ├── nwpkstr.h
│   │   ├── nwxchg.h
│   │   └── validc.h
│   ├── install/
│   │   ├── setupdll/
│   │   │   ├── common.h
│   │   │   ├── dllinit.c
│   │   │   ├── lodctr.c
│   │   │   ├── makefile
│   │   │   ├── nwcfg.cxx
│   │   │   ├── nwcfg.def
│   │   │   ├── nwcfg.h
│   │   │   ├── nwcfg.hxx
│   │   │   ├── nwcfg.prf
│   │   │   ├── nwcfg.rc
│   │   │   ├── removesz.c
│   │   │   ├── rules.mk
│   │   │   ├── setvalue.c
│   │   │   ├── sources
│   │   │   └── unlodctr.c
│   │   ├── wksta/
│   │   │   ├── alpha.txt
│   │   │   ├── eng.txt
│   │   │   ├── files10.txt
│   │   │   ├── files10a.txt
│   │   │   ├── i386.txt
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mips.txt
│   │   │   ├── nw.inf
│   │   │   ├── nwperf.ini
│   │   │   ├── nwperfm.h
│   │   │   ├── ppc.txt
│   │   │   └── sources
│   │   └── dirs
│   ├── lib/
│   │   └── obj/
│   │       ├── amd64/
│   │       │   └── nw4crypt.lib
│   │       ├── i386/
│   │       │   └── nw4crypt.lib
│   │       └── ia64/
│   │           └── nw4crypt.lib
│   ├── ndsutils/
│   │   ├── addobj.c
│   │   ├── browser.c
│   │   ├── bulkload.bat
│   │   ├── chngpass.c
│   │   ├── conninfo.c
│   │   ├── cx.c
│   │   ├── delobj.c
│   │   ├── ditdump.c
│   │   ├── enum.c
│   │   ├── getps.c
│   │   ├── getrghts.c
│   │   ├── getuser.c
│   │   ├── list.c
│   │   ├── listconn.c
│   │   ├── makefile
│   │   ├── modobj.c
│   │   ├── moveobj.c
│   │   ├── ndschpw.c
│   │   ├── netperf.c
│   │   ├── newname.c
│   │   ├── rdstrm.c
│   │   ├── readobj.c
│   │   ├── sample.c
│   │   ├── sbrowser.c
│   │   ├── schema.c
│   │   ├── search.c
│   │   ├── setshare.c
│   │   ├── sources
│   │   ├── testnds.c
│   │   ├── treebn.c
│   │   ├── userfrag.c
│   │   ├── utils.c
│   │   └── volinfo.c
│   ├── nw16/
│   │   ├── dll/
│   │   │   ├── debug.c
│   │   │   ├── locks.c
│   │   │   ├── makefile
│   │   │   ├── ncp.c
│   │   │   ├── nwapi16.rc
│   │   │   ├── nwapi16.src
│   │   │   ├── procs.h
│   │   │   └── sources
│   │   ├── drv/
│   │   │   ├── dllentry.asm
│   │   │   ├── ints.asm
│   │   │   ├── makefile
│   │   │   ├── netware.def
│   │   │   ├── netware.h
│   │   │   ├── nwasmutl.asm
│   │   │   ├── nwerror.h
│   │   │   ├── nwinit.c
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── makefile
│   │   │   ├── nwdos.h
│   │   │   └── sources
│   │   ├── tsr/
│   │   │   ├── br/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── chs/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── cht/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── cs/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── da/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── el/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── es/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── fi/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── fr/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── ger/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── hu/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── it/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── jpn/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── kor/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── nl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── no/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── pl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── psu/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── pt/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── ru/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── sv/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── tr/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── tst/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── usa/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── asmmacro.inc
│   │   │   ├── debugmac.inc
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── nw16.asm
│   │   │   ├── resident.asm
│   │   │   ├── segorder.inc
│   │   │   └── sources.inc
│   │   ├── dirs
│   │   └── makefil0
│   ├── nwapi32/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── win95/
│   │   │   ├── makefile
│   │   │   ├── nwapi32.rc
│   │   │   ├── nwapi32.src
│   │   │   └── sources
│   │   ├── winnt/
│   │   │   ├── makefile
│   │   │   ├── nwapi32.rc
│   │   │   ├── nwapi32.src
│   │   │   └── sources
│   │   ├── dirs
│   │   └── nwapi32.c
│   ├── nwlib/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── win95/
│   │   │   ├── defines.h
│   │   │   ├── exchg95.c
│   │   │   ├── makefile
│   │   │   ├── msnwapi.h
│   │   │   ├── msnwdef.h
│   │   │   ├── msnwerr.h
│   │   │   ├── nds32w95.c
│   │   │   ├── nds95.h
│   │   │   ├── ndsapi95.c
│   │   │   ├── ndsapi95.h
│   │   │   ├── nw95.h
│   │   │   ├── nwapi95.h
│   │   │   ├── nwatch95.c
│   │   │   ├── nwatch95.h
│   │   │   ├── sources
│   │   │   ├── utils95.c
│   │   │   └── utils95.h
│   │   ├── winnt/
│   │   │   ├── exchange.c
│   │   │   ├── makefile
│   │   │   ├── nds32nt.c
│   │   │   ├── ndsapint.c
│   │   │   ├── nwattach.c
│   │   │   └── sources
│   │   ├── canon.c
│   │   ├── dirs
│   │   ├── nds32.c
│   │   ├── ndsapi32.c
│   │   ├── nwapi32.c
│   │   ├── nwcapi32.c
│   │   ├── nwpapi32.c
│   │   ├── packstr.c
│   │   ├── procs.h
│   │   ├── regacl.c
│   │   └── tpath.c
│   ├── nwscript/
│   │   ├── inc/
│   │   │   ├── common.h
│   │   │   ├── dbcs.h
│   │   │   ├── ntnw.h
│   │   │   ├── nwlibs.h
│   │   │   └── nwscript.h
│   │   ├── attach.c
│   │   ├── break.c
│   │   ├── capture.c
│   │   ├── common.c
│   │   ├── date.c
│   │   ├── dbcs.c
│   │   ├── display.c
│   │   ├── drive.c
│   │   ├── drvstat.c
│   │   ├── env.c
│   │   ├── helpers.c
│   │   ├── lsparse.c
│   │   ├── makefile
│   │   ├── maplist.c
│   │   ├── ncp.c
│   │   ├── nds.c
│   │   ├── nt.c
│   │   ├── ntcap.c
│   │   ├── ntnw.c
│   │   ├── ntscript.c
│   │   ├── nwapi1.c
│   │   ├── nwapi2.c
│   │   ├── nwapi3.c
│   │   ├── nwscript.c
│   │   ├── nwscript.rc
│   │   ├── parspath.c
│   │   ├── ps40db.c
│   │   ├── psdb.c
│   │   ├── script.c
│   │   ├── sources
│   │   ├── strings.c
│   │   ├── time.c
│   │   ├── unc.c
│   │   ├── version.c
│   │   └── wide.c
│   ├── perf/
│   │   ├── makefile
│   │   ├── nwdata.c
│   │   ├── nwperf.c
│   │   ├── nwperf.h
│   │   ├── nwperf.rc
│   │   ├── perfnw.def
│   │   ├── prfutil.c
│   │   ├── prfutil.h
│   │   └── sources
│   ├── rdr/
│   │   ├── kdext/
│   │   │   ├── ntsd/
│   │   │   │   ├── makefile
│   │   │   │   ├── nw.def
│   │   │   │   ├── nw.rc
│   │   │   │   └── sources
│   │   │   ├── windbg/
│   │   │   │   ├── makefile
│   │   │   │   ├── nwdbg.def
│   │   │   │   ├── nwdbg.rc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── nwrdrkd.c
│   │   ├── attach.c
│   │   ├── cache.c
│   │   ├── callback.c
│   │   ├── cleanup.c
│   │   ├── close.c
│   │   ├── const.h
│   │   ├── convert.c
│   │   ├── convert.h
│   │   ├── create.c
│   │   ├── create4.c
│   │   ├── crypto.h
│   │   ├── data.c
│   │   ├── data.h
│   │   ├── debug.c
│   │   ├── deviosup.c
│   │   ├── dir.c
│   │   ├── encrypt.c
│   │   ├── errorlog.c
│   │   ├── except.c
│   │   ├── exchange.c
│   │   ├── exchange.h
│   │   ├── fileinfo.c
│   │   ├── filobsup.c
│   │   ├── fragex.c
│   │   ├── fsctl.c
│   │   ├── fspdisp.c
│   │   ├── init.c
│   │   ├── ipx.c
│   │   ├── lock.c
│   │   ├── lockcode.c
│   │   ├── makefile
│   │   ├── ndsfsctl.c
│   │   ├── ndslogin.c
│   │   ├── ndsprocs.h
│   │   ├── ndsread.c
│   │   ├── nodetype.h
│   │   ├── nwpnp.c
│   │   ├── nwrdr.rc
│   │   ├── pid.c
│   │   ├── procs.h
│   │   ├── read.c
│   │   ├── scavengr.c
│   │   ├── security.c
│   │   ├── sources
│   │   ├── string.c
│   │   ├── strucsup.c
│   │   ├── struct.h
│   │   ├── synch.txt
│   │   ├── timer.c
│   │   ├── util.c
│   │   ├── volinfo.c
│   │   ├── workque.c
│   │   └── write.c
│   ├── svcdlls/
│   │   ├── nwwks/
│   │   │   ├── client/
│   │   │   │   ├── authpkg.c
│   │   │   │   ├── bind.c
│   │   │   │   ├── caddress.c
│   │   │   │   ├── ccache.c
│   │   │   │   ├── drawpie.c
│   │   │   │   ├── drawpie.h
│   │   │   │   ├── folderop.ico
│   │   │   │   ├── getaddr.c
│   │   │   │   ├── gtadrnr.c
│   │   │   │   ├── logon.c
│   │   │   │   ├── makefile
│   │   │   │   ├── ndscont.ico
│   │   │   │   ├── nwapi.c
│   │   │   │   ├── nwclient.h
│   │   │   │   ├── nwclsid.h
│   │   │   │   ├── nwdlg.c
│   │   │   │   ├── nwdlg.h
│   │   │   │   ├── nwnp.reg
│   │   │   │   ├── nwprovau.def
│   │   │   │   ├── nwprovau.dlg
│   │   │   │   ├── nwprovau.rc
│   │   │   │   ├── nwprovau.res
│   │   │   │   ├── nwshcmn.h
│   │   │   │   ├── nwshext.cxx
│   │   │   │   ├── nwshext.h
│   │   │   │   ├── nwshhelp.h
│   │   │   │   ├── nwshmenu.cxx
│   │   │   │   ├── nwshmisc.cxx
│   │   │   │   ├── nwshprop.cxx
│   │   │   │   ├── nwshrc.h
│   │   │   │   ├── nwshui.cxx
│   │   │   │   ├── nwspl.c
│   │   │   │   ├── nwspl.h
│   │   │   │   ├── nwtest.c
│   │   │   │   ├── nwutil.c
│   │   │   │   ├── nwwks_c_stub.c
│   │   │   │   ├── port.c
│   │   │   │   ├── print.ico
│   │   │   │   ├── provider.c
│   │   │   │   ├── server.bmp
│   │   │   │   ├── server.ico
│   │   │   │   ├── sources
│   │   │   │   ├── tconn.c
│   │   │   │   ├── tree.bmp
│   │   │   │   └── tree.ico
│   │   │   ├── idl/
│   │   │   │   ├── imports.h
│   │   │   │   ├── imports.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── nwwks.acf
│   │   │   │   ├── nwwks.idl
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── nwauth.h
│   │   │   │   ├── nwlsa.h
│   │   │   │   ├── nwmisc.h
│   │   │   │   ├── nwreg.h
│   │   │   │   ├── rnrdefs.h
│   │   │   │   ├── sapcmn.h
│   │   │   │   └── splutil.h
│   │   │   ├── lib/
│   │   │   │   ├── lsa.c
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.c
│   │   │   │   ├── reg.c
│   │   │   │   ├── sources
│   │   │   │   └── splutil.c
│   │   │   ├── server/
│   │   │   │   ├── address.c
│   │   │   │   ├── connect.c
│   │   │   │   ├── credentl.c
│   │   │   │   ├── device.c
│   │   │   │   ├── enum.c
│   │   │   │   ├── gateway.c
│   │   │   │   ├── handle.h
│   │   │   │   ├── inswks.c
│   │   │   │   ├── makefile
│   │   │   │   ├── nw.h
│   │   │   │   ├── nwmain.c
│   │   │   │   ├── nwwks.def
│   │   │   │   ├── nwwks.rc
│   │   │   │   ├── nwwks_s_stub.c
│   │   │   │   ├── queue.c
│   │   │   │   ├── queue.h
│   │   │   │   ├── service.c
│   │   │   │   ├── sources
│   │   │   │   ├── spool.c
│   │   │   │   └── util.c
│   │   │   ├── dirs
│   │   │   ├── idl.tmp
│   │   │   └── reg.ini
│   │   └── dirs
│   ├── vwipxspx/
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── socket.c
│   │   │   ├── socket.h
│   │   │   ├── sources
│   │   │   ├── util.c
│   │   │   ├── util.h
│   │   │   ├── vw.h
│   │   │   ├── vwasync.c
│   │   │   ├── vwasync.h
│   │   │   ├── vwdebug.c
│   │   │   ├── vwdebug.h
│   │   │   ├── vwdll.c
│   │   │   ├── vwdll.h
│   │   │   ├── vwdos.c
│   │   │   ├── vwinapi.c
│   │   │   ├── vwinapi.h
│   │   │   ├── vwint.h
│   │   │   ├── vwipx.c
│   │   │   ├── vwipx.h
│   │   │   ├── vwipxspx.def
│   │   │   ├── vwipxspx.h
│   │   │   ├── vwipxspx.rc
│   │   │   ├── vwmisc.c
│   │   │   ├── vwmisc.h
│   │   │   ├── vwspx.c
│   │   │   ├── vwspx.h
│   │   │   └── vwvdm.h
│   │   ├── tsr/
│   │   │   ├── br/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── chs/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── cht/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── cs/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── da/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── el/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── es/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── fi/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── fr/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── ger/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── hu/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── it/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── jpn/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── kor/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── nl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── no/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── pl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── psu/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── pt/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── ru/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── sv/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── tr/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── tst/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── usa/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── asmmacro.inc
│   │   │   ├── debugmac.inc
│   │   │   ├── dirs
│   │   │   ├── makefile.inc
│   │   │   ├── segorder.inc
│   │   │   ├── sources.inc
│   │   │   └── vwipxspx.asm
│   │   └── dirs
│   ├── _client_services_for_netware_component_description.htm
│   ├── client_services_for_netware_{153de4ba-2a0f-4785-8c86-c205aeab9ac8}.sld
│   └── dirs
├── published/
│   ├── dload/
│   │   ├── activeds.c
│   │   ├── authz.c
│   │   ├── certcli.c
│   │   ├── credui.c
│   │   ├── crypt32.c
│   │   ├── cryptui.c
│   │   ├── dnsapi.c
│   │   ├── dspch.h
│   │   ├── esent.c
│   │   ├── kdcsvc.c
│   │   ├── keymgr.c
│   │   ├── makefile
│   │   ├── mscat32.c
│   │   ├── msgina.c
│   │   ├── mssign32.c
│   │   ├── netapi32.c
│   │   ├── netrap.c
│   │   ├── ntdsa.c
│   │   ├── ntdsapi.c
│   │   ├── ntlsapi.c
│   │   ├── ntmarta.c
│   │   ├── pautoenr.c
│   │   ├── pstorec.c
│   │   ├── samlib.c
│   │   ├── scecli.c
│   │   ├── secur32.c
│   │   ├── sources
│   │   ├── userenv.c
│   │   ├── winscard.c
│   │   ├── wintrust.c
│   │   └── wldap32.c
│   ├── ds/
│   │   ├── sam/
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── samimp.idl
│   │   │   │   ├── samrpc.idl
│   │   │   │   ├── samsrv.acf
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   └── dirs
│   ├── inc/
│   │   ├── aclapi.w
│   │   ├── activeds.w
│   │   ├── adsdb.w
│   │   ├── adserr.w
│   │   ├── adshlp.w
│   │   ├── adsi.w
│   │   ├── adsiid.w
│   │   ├── adsnms.w
│   │   ├── adssts.w
│   │   ├── adtgen.w
│   │   ├── aes.w
│   │   ├── alloca.w
│   │   ├── apperr.w
│   │   ├── apperr2.w
│   │   ├── appmgmt.w
│   │   ├── authz.w
│   │   ├── authzi.w
│   │   ├── autoenr.w
│   │   ├── benaloh.w
│   │   ├── bignum.w
│   │   ├── brcommon.w
│   │   ├── certmap.w
│   │   ├── confname.w
│   │   ├── credp.w
│   │   ├── crypstub.w
│   │   ├── crypt.w
│   │   ├── cryptui.w
│   │   ├── cryptuiapi.w
│   │   ├── cspdk.w
│   │   ├── dblint.w
│   │   ├── des.w
│   │   ├── des3.w
│   │   ├── descrypt.w
│   │   ├── dns.w
│   │   ├── dnsapi.w
│   │   ├── dnslib.w
│   │   ├── dnsrpc.w
│   │   ├── dosprint.w
│   │   ├── dsgetdc.w
│   │   ├── dsgetdcp.w
│   │   ├── dsmnname.w
│   │   ├── dspropp.w
│   │   ├── dsrole.w
│   │   ├── dsrolep.w
│   │   ├── engine.w
│   │   ├── esent.w
│   │   ├── esent97.w
│   │   ├── esent98.w
│   │   ├── fpnwname.w
│   │   ├── ftnfoctx.w
│   │   ├── ginaipc.w
│   │   ├── hmac.w
│   │   ├── ismapi.w
│   │   ├── jet.w
│   │   ├── jet500.w
│   │   ├── kerbcon.w
│   │   ├── kerberos.w
│   │   ├── keylimit.w
│   │   ├── keymgr.w
│   │   ├── llsapi.w
│   │   ├── lm.w
│   │   ├── lmaccess.w
│   │   ├── lmalert.w
│   │   ├── lmapibuf.w
│   │   ├── lmat.w
│   │   ├── lmaudit.w
│   │   ├── lmbrowsr.w
│   │   ├── lmchdev.w
│   │   ├── lmconfig.w
│   │   ├── lmcons.w
│   │   ├── lmdfs.w
│   │   ├── lmerr.w
│   │   ├── lmerrlog.w
│   │   ├── lmjoin.w
│   │   ├── lmmsg.w
│   │   ├── lmremutl.w
│   │   ├── lmrepl.w
│   │   ├── lmrpl.w
│   │   ├── lmserver.w
│   │   ├── lmshare.w
│   │   ├── lmsname.w
│   │   ├── lmstats.w
│   │   ├── lmsvc.w
│   │   ├── lmuse.w
│   │   ├── lmuseflg.w
│   │   ├── lmwksta.w
│   │   ├── loghours.w
│   │   ├── logonmsv.w
│   │   ├── lsaicli.w
│   │   ├── lsaimp.w
│   │   ├── lsaisrv.w
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── martaexp.w
│   │   ├── md2.w
│   │   ├── md4.w
│   │   ├── md5.w
│   │   ├── modes.w
│   │   ├── mscat.w
│   │   ├── mschapp.w
│   │   ├── msginaexports.w
│   │   ├── mssign32.w
│   │   ├── mssip.w
│   │   ├── netdebug.w
│   │   ├── netlib.w
│   │   ├── netlibnt.w
│   │   ├── netlogon.w
│   │   ├── nlmon.w
│   │   ├── ntddksec.w
│   │   ├── ntdsadef.w
│   │   ├── ntdsapi.w
│   │   ├── ntdsapip.w
│   │   ├── ntdsbcli.w
│   │   ├── ntldap.w
│   │   ├── ntlmsp.w
│   │   ├── ntlsa.w
│   │   ├── ntmsv1_0.w
│   │   ├── ntrmlsa.w
│   │   ├── ntsam.w
│   │   ├── ntsamp.w
│   │   ├── ntseapi.w
│   │   ├── nwapi.w
│   │   ├── nwapi32.w
│   │   ├── nwcons.w
│   │   ├── nwrnames.w
│   │   ├── nwsap.w
│   │   ├── nwsnames.w
│   │   ├── passrec.w
│   │   ├── permit.w
│   │   ├── randlib.w
│   │   ├── rc2.w
│   │   ├── rc4.w
│   │   ├── recovery.w
│   │   ├── rkeysvcc.w
│   │   ├── rnraddrs.w
│   │   ├── rsa.w
│   │   ├── rsa_fast.w
│   │   ├── rsa_math.w
│   │   ├── rsa_sys.w
│   │   ├── rxprint.w
│   │   ├── rxserver.w
│   │   ├── samisrv.w
│   │   ├── scesetup.w
│   │   ├── scesvc.w
│   │   ├── schannel.w
│   │   ├── schnlsp.w
│   │   ├── scioctl.w
│   │   ├── sclogon.w
│   │   ├── scredir.idl
│   │   ├── sddl.w
│   │   ├── secedit.w
│   │   ├── secext.w
│   │   ├── secint.w
│   │   ├── secobj.w
│   │   ├── secpkg.w
│   │   ├── secpri.w
│   │   ├── security.w
│   │   ├── sha.w
│   │   ├── shacomm.w
│   │   ├── sipbase.w
│   │   ├── softpub.w
│   │   ├── sources
│   │   ├── ssi.w
│   │   ├── sspi.w
│   │   ├── swincryp.w
│   │   ├── timeprov.w
│   │   ├── tripldes.w
│   │   ├── tstring.w
│   │   ├── uascache.w
│   │   ├── uint4.w
│   │   ├── upssvc.h
│   │   ├── w32timep.w
│   │   ├── wdigest.w
│   │   ├── wincred.w
│   │   ├── wincrui.w
│   │   ├── wincrypt.x
│   │   ├── windns.w
│   │   ├── winldap.w
│   │   ├── winsafer.w
│   │   ├── winsaferrc.w
│   │   ├── winsaferrh.w
│   │   ├── wintrust.w
│   │   ├── wintrustp.w
│   │   ├── winwlx.w
│   │   ├── wlballoonrc.w
│   │   ├── wlballoonrh.w
│   │   └── xom.w
│   ├── lib/
│   │   ├── amd64/
│   │   │   ├── bignum.w
│   │   │   ├── rsa32.w
│   │   │   └── rsa32k.w
│   │   ├── i386/
│   │   │   ├── bignum.w
│   │   │   ├── rsa32.w
│   │   │   └── rsa32k.w
│   │   ├── ia64/
│   │   │   ├── bignum.w
│   │   │   ├── rsa32.w
│   │   │   └── rsa32k.w
│   │   ├── makefile
│   │   └── sources
│   ├── lsa/
│   │   ├── lsaimp.idl
│   │   ├── lsarpc.idl
│   │   ├── lsasrv.acf
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── scard/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── scarderr.mc
│   │   ├── sources
│   │   ├── winscard.x
│   │   └── winsmcrd.x
│   ├── userenv/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── profinfo.w
│   │   ├── sources
│   │   └── userenv.w
│   └── dirs
├── safealloca/
│   ├── alloca.c
│   ├── makefile
│   └── sources
├── security/
│   ├── asn1/
│   │   └── asn1c/
│   │       ├── asn1.c
│   │       ├── asn1c.rc
│   │       ├── ber.c
│   │       ├── builtin.c
│   │       ├── builtin.h
│   │       ├── char.c
│   │       ├── chrmodul.c
│   │       ├── defs.c
│   │       ├── defs.h
│   │       ├── error.c
│   │       ├── error.h
│   │       ├── examine.c
│   │       ├── genber.c
│   │       ├── geninc.c
│   │       ├── genper.c
│   │       ├── genprg.c
│   │       ├── hackdir.c
│   │       ├── hackdir.h
│   │       ├── ident.c
│   │       ├── intx.c
│   │       ├── libasn1.h
│   │       ├── list.c
│   │       ├── makefile
│   │       ├── objid.c
│   │       ├── optcase.c
│   │       ├── optcase.h
│   │       ├── parser.c
│   │       ├── parser.h
│   │       ├── per.c
│   │       ├── percons.c
│   │       ├── precomp.h
│   │       ├── scanner.c
│   │       ├── scanner.h
│   │       ├── sources
│   │       ├── types.c
│   │       ├── undefine.c
│   │       ├── util.c
│   │       ├── util.h
│   │       ├── write.c
│   │       ├── write.h
│   │       └── yywrap.c
│   ├── authz/
│   │   ├── test/
│   │   │   ├── adl/
│   │   │   │   ├── adl.h
│   │   │   │   ├── adl.y
│   │   │   │   ├── adlconvert.cpp
│   │   │   │   ├── adlconvert.h
│   │   │   │   ├── adlinterface.h
│   │   │   │   ├── adllexer.cpp
│   │   │   │   ├── adlparser.cpp
│   │   │   │   ├── adlspec.doc
│   │   │   │   ├── adlstat.cpp
│   │   │   │   ├── adlyacc.sed
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── pch.h
│   │   │   │   ├── sources
│   │   │   │   ├── test.cpp
│   │   │   │   └── tokens.h
│   │   │   ├── audit/
│   │   │   │   ├── adtgenp.c
│   │   │   │   ├── adtp.h
│   │   │   │   ├── adttest.cpp
│   │   │   │   ├── adttest.h
│   │   │   │   ├── lsapch2.h
│   │   │   │   ├── lsaptmp.c
│   │   │   │   ├── lsaptmp.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   └── sources
│   │   │   ├── benchmark/
│   │   │   │   ├── azaccess.c
│   │   │   │   ├── azaccess.h
│   │   │   │   ├── benchmrk.cpp
│   │   │   │   ├── benchmrk.h
│   │   │   │   ├── bmcommon.c
│   │   │   │   ├── bmcommon.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── ntaccess.c
│   │   │   │   ├── ntaccess.h
│   │   │   │   ├── pch.h
│   │   │   │   └── sources
│   │   │   ├── fundsrm/
│   │   │   │   ├── fundsrm.cpp
│   │   │   │   ├── fundsrm.h
│   │   │   │   ├── fundsrmp.c
│   │   │   │   ├── fundsrmp.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   └── sources
│   │   │   ├── mailrm/
│   │   │   │   ├── mailrm.cpp
│   │   │   │   ├── mailrm.h
│   │   │   │   ├── mailrmp.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── main.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   └── sources
│   │   │   ├── makesd/
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makesd.c
│   │   │   │   ├── makesd.h
│   │   │   │   ├── pch.h
│   │   │   │   └── sources
│   │   │   ├── qt/
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   └── sources
│   │   │   ├── samplerm/
│   │   │   │   ├── guids.c
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.h
│   │   │   │   ├── samplerm.c
│   │   │   │   ├── samplerm.h
│   │   │   │   └── sources
│   │   │   ├── stress/
│   │   │   │   ├── ac/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   ├── ai/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   ├── logq/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.h
│   │   │   │   │   └── sources
│   │   │   │   └── rm/
│   │   │   │       ├── main.c
│   │   │   │       ├── makefile
│   │   │   │       ├── pch.h
│   │   │   │       └── sources
│   │   │   ├── wmiaudit/
│   │   │   │   ├── adtdef.h
│   │   │   │   ├── auditevt.mof
│   │   │   │   ├── readme.txt
│   │   │   │   ├── wmi-azaudit.cpp
│   │   │   │   ├── wmi-azaudit.h
│   │   │   │   ├── wmi-aztest.cpp
│   │   │   │   └── wmi2evt.cpp
│   │   │   ├── god.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── adtgen.c
│   │   ├── adtqueue.c
│   │   ├── adtutil.c
│   │   ├── authz.c
│   │   ├── authz.def
│   │   ├── authz.rc
│   │   ├── authz_{7b53ebe8-f02b-4207-be6d-6727690defdd}.sld
│   │   ├── authzdebug.c
│   │   ├── authzp.c
│   │   ├── authzp.h
│   │   ├── context.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── pch.h
│   │   └── sources
│   ├── azroles/
│   │   ├── tests/
│   │   │   ├── aztest.c
│   │   │   ├── aztest.out
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── adminmgr.cxx
│   │   ├── app.cxx
│   │   ├── azac.rgs
│   │   ├── azadm.rgs
│   │   ├── azapp.rgs
│   │   ├── azcc.rgs
│   │   ├── azdisp.cxx
│   │   ├── azdisp.h
│   │   ├── azeapp.rgs
│   │   ├── azegroup.rgs
│   │   ├── azejp.rgs
│   │   ├── azeop.rgs
│   │   ├── azerole.rgs
│   │   ├── azescope.rgs
│   │   ├── azetask.rgs
│   │   ├── azgroup.rgs
│   │   ├── azjp.rgs
│   │   ├── azop.rgs
│   │   ├── azrole.rgs
│   │   ├── azroles.cxx
│   │   ├── azroles.def
│   │   ├── azroles.idl
│   │   ├── azroles.rc
│   │   ├── azrolesp.h
│   │   ├── azscope.rgs
│   │   ├── aztask.rgs
│   │   ├── context.cxx
│   │   ├── genobj.cxx
│   │   ├── genobj.h
│   │   ├── group.cxx
│   │   ├── junction.cxx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── objects.h
│   │   ├── op.cxx
│   │   ├── pch.hxx
│   │   ├── persist.cxx
│   │   ├── persist.h
│   │   ├── resource.h
│   │   ├── role.cxx
│   │   ├── sample.cxx
│   │   ├── scope.cxx
│   │   ├── sid.cxx
│   │   ├── sources
│   │   ├── stdafx.cxx
│   │   ├── stdafx.h
│   │   ├── stdafx_stub.cxx
│   │   ├── task.cxx
│   │   ├── util.cxx
│   │   └── util.h
│   ├── base/
│   │   ├── audit/
│   │   │   └── exts/
│   │   │       ├── adtexts.c
│   │   │       ├── adtexts.def
│   │   │       ├── makefile
│   │   │       ├── res.rc
│   │   │       └── sources
│   │   ├── keycpl/
│   │   │   ├── res/
│   │   │   │   ├── icon16.ico
│   │   │   │   └── keymgr.ico
│   │   │   ├── apsres.h
│   │   │   ├── key_manager_cpl.htm
│   │   │   ├── key_manager_cpl_{20b49a2c-5030-4f1f-bf71-f7372548e4e1}.sld
│   │   │   ├── keymgr.cpp
│   │   │   ├── keymgr.def
│   │   │   ├── keymgr.h
│   │   │   ├── keymgr.rc
│   │   │   ├── makefile
│   │   │   ├── res.h
│   │   │   └── sources
│   │   ├── keymgr/
│   │   │   ├── res/
│   │   │   │   ├── icon16.ico
│   │   │   │   ├── keymgr.ico
│   │   │   │   ├── title.bmp
│   │   │   │   ├── types.bmp
│   │   │   │   └── wmark256.bmp
│   │   │   ├── apsres.h
│   │   │   ├── diskio.cpp
│   │   │   ├── dlg.cpp
│   │   │   ├── dlg.h
│   │   │   ├── gmdebug.cpp
│   │   │   ├── gmdebug.h
│   │   │   ├── key_manager_{ab93aded-841c-41b7-9a14-dc134263c100}.sld
│   │   │   ├── keymgr.cpp
│   │   │   ├── keymgr.def
│   │   │   ├── keymgr.dll.manifest
│   │   │   ├── keymgr.h
│   │   │   ├── keymgr.rc
│   │   │   ├── keymgr_component_description.htm
│   │   │   ├── krdlg.cpp
│   │   │   ├── krdlg.h
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── pswchg.cpp
│   │   │   ├── res.h
│   │   │   ├── sources
│   │   │   ├── switches.h
│   │   │   ├── systok.cpp
│   │   │   ├── wizard.cpp
│   │   │   ├── wizard.h
│   │   │   ├── wizard.rc
│   │   │   └── wizres.h
│   │   ├── lsa/
│   │   │   ├── client/
│   │   │   │   ├── kernel/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── user/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── austub.c
│   │   │   │   ├── autest1.c
│   │   │   │   ├── dirs
│   │   │   │   └── lsadllp.h
│   │   │   ├── common/
│   │   │   │   ├── cr.c
│   │   │   │   ├── lsaprtl.c
│   │   │   │   ├── lsarpcmm.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── crypt/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── chicago/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── kmode/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── winnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── block.c
│   │   │   │   │   ├── data.c
│   │   │   │   │   ├── data2.c
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── owf.c
│   │   │   │   │   ├── owfcrypt.c
│   │   │   │   │   ├── response.c
│   │   │   │   │   ├── rng.c
│   │   │   │   │   └── userkey.c
│   │   │   │   └── dirs
│   │   │   ├── idl/
│   │   │   │   ├── efsimp.h
│   │   │   │   ├── efsimp.idl
│   │   │   │   ├── efsrpc.acf
│   │   │   │   ├── efsrpc.idl
│   │   │   │   ├── lsacli.acf
│   │   │   │   ├── lsapmsgs.mc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── aup.h
│   │   │   │   ├── cr.h
│   │   │   │   ├── lsacomp.h
│   │   │   │   ├── lsaperf.h
│   │   │   │   ├── lsaprtl.h
│   │   │   │   ├── rpcutil.h
│   │   │   │   ├── secur32p.h
│   │   │   │   └── spmlpc.h
│   │   │   ├── msprivs/
│   │   │   │   ├── res/
│   │   │   │   │   ├── msprivs2.ara
│   │   │   │   │   ├── msprivs2.brz
│   │   │   │   │   ├── msprivs2.chs
│   │   │   │   │   ├── msprivs2.cht
│   │   │   │   │   ├── msprivs2.cze
│   │   │   │   │   ├── msprivs2.dan
│   │   │   │   │   ├── msprivs2.dut
│   │   │   │   │   ├── msprivs2.fin
│   │   │   │   │   ├── msprivs2.frn
│   │   │   │   │   ├── msprivs2.ger
│   │   │   │   │   ├── msprivs2.grk
│   │   │   │   │   ├── msprivs2.hbr
│   │   │   │   │   ├── msprivs2.hun
│   │   │   │   │   ├── msprivs2.itn
│   │   │   │   │   ├── msprivs2.jpn
│   │   │   │   │   ├── msprivs2.kor
│   │   │   │   │   ├── msprivs2.nor
│   │   │   │   │   ├── msprivs2.pol
│   │   │   │   │   ├── msprivs2.por
│   │   │   │   │   ├── msprivs2.rus
│   │   │   │   │   ├── msprivs2.spa
│   │   │   │   │   ├── msprivs2.swe
│   │   │   │   │   ├── msprivs2.trk
│   │   │   │   │   └── msprivs2.usa
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mspr_rev.rc
│   │   │   │   ├── msprivs.def
│   │   │   │   ├── msprivs.rc
│   │   │   │   ├── msprivs2.h
│   │   │   │   └── sources
│   │   │   ├── netclient/
│   │   │   │   ├── credapi.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── security/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── debug.cxx
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── extapi.cxx
│   │   │   │   │   ├── lsastubs.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── negstubs.cxx
│   │   │   │   │   ├── newstubs.cxx
│   │   │   │   │   ├── package.cxx
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── sasl.cxx
│   │   │   │   │   ├── secdll.h
│   │   │   │   │   ├── secpch2.hxx
│   │   │   │   │   ├── secur32.src
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stubs.cxx
│   │   │   │   │   ├── stubsa.cxx
│   │   │   │   │   ├── support.cxx
│   │   │   │   │   ├── tcache.c
│   │   │   │   │   ├── txlate.c
│   │   │   │   │   ├── userstub.cxx
│   │   │   │   │   └── xlate.cxx
│   │   │   │   ├── driver/
│   │   │   │   │   ├── connmgr.cxx
│   │   │   │   │   ├── connmgr.h
│   │   │   │   │   ├── context.cxx
│   │   │   │   │   ├── context.h
│   │   │   │   │   ├── defer.c
│   │   │   │   │   ├── drvpch.hxx
│   │   │   │   │   ├── efs.cxx
│   │   │   │   │   ├── encmem.cxx
│   │   │   │   │   ├── extapi.cxx
│   │   │   │   │   ├── ksecdd.cxx
│   │   │   │   │   ├── ksecdd.def
│   │   │   │   │   ├── ksecdd.h
│   │   │   │   │   ├── lsamem.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── negapi.cxx
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── secpch2.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spmlpc.cxx
│   │   │   │   │   ├── spn.cxx
│   │   │   │   │   ├── stubs.cxx
│   │   │   │   │   ├── support.cxx
│   │   │   │   │   └── userstub.cxx
│   │   │   │   ├── h/
│   │   │   │   │   ├── lpcapi.h
│   │   │   │   │   └── lpcefs.h
│   │   │   │   ├── stubdll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── security.def
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stubdll.c
│   │   │   │   ├── wow6432/
│   │   │   │   │   ├── debug.cxx
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── extapi.cxx
│   │   │   │   │   ├── handle.cxx
│   │   │   │   │   ├── lsastubs.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── negstubs.cxx
│   │   │   │   │   ├── newstubs.cxx
│   │   │   │   │   ├── package.cxx
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── sasl.cxx
│   │   │   │   │   ├── secdll.h
│   │   │   │   │   ├── secpch2.hxx
│   │   │   │   │   ├── secur32.src
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stubs.cxx
│   │   │   │   │   ├── stubsa.cxx
│   │   │   │   │   ├── support.cxx
│   │   │   │   │   ├── userstub.cxx
│   │   │   │   │   └── xlate.cxx
│   │   │   │   ├── austub.cxx
│   │   │   │   ├── credapi.cxx
│   │   │   │   ├── ctxtapi.cxx
│   │   │   │   ├── dirs
│   │   │   │   ├── efsp.cxx
│   │   │   │   ├── lsap.cxx
│   │   │   │   ├── misc.cxx
│   │   │   │   ├── spmlpc.cxx
│   │   │   │   ├── spmlpcp.h
│   │   │   │   ├── suppcred.cxx
│   │   │   │   └── util.cxx
│   │   │   ├── server/
│   │   │   │   ├── cfiles/
│   │   │   │   │   ├── adtbuild.c
│   │   │   │   │   ├── adtevent.c
│   │   │   │   │   ├── adtgenp.c
│   │   │   │   │   ├── adtgenp.h
│   │   │   │   │   ├── adtgens.c
│   │   │   │   │   ├── adtifn.c
│   │   │   │   │   ├── adtinit.c
│   │   │   │   │   ├── adtlog.c
│   │   │   │   │   ├── adtlq.c
│   │   │   │   │   ├── adtlq.h
│   │   │   │   │   ├── adtmarshal.c
│   │   │   │   │   ├── adtobjs.c
│   │   │   │   │   ├── adtpol.c
│   │   │   │   │   ├── adtutil.c
│   │   │   │   │   ├── adtutil.h
│   │   │   │   │   ├── aucred.c
│   │   │   │   │   ├── aufilter.c
│   │   │   │   │   ├── auinit.c
│   │   │   │   │   ├── aulogon.c
│   │   │   │   │   ├── aupckg.c
│   │   │   │   │   ├── credapi.c
│   │   │   │   │   ├── eserver.c
│   │   │   │   │   ├── global.c
│   │   │   │   │   ├── lsaerror.c
│   │   │   │   │   ├── lsaifree.c
│   │   │   │   │   ├── lsainit.c
│   │   │   │   │   ├── lsarm.c
│   │   │   │   │   ├── lsasrvmm.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── oldstub.c
│   │   │   │   │   ├── rpcinit.c
│   │   │   │   │   ├── safemode.c
│   │   │   │   │   ├── sepriv.c
│   │   │   │   │   ├── services.c
│   │   │   │   │   ├── sidcache.c
│   │   │   │   │   └── sources
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── kerb.hxx
│   │   │   │   │   ├── lsapch.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── negfunc.h
│   │   │   │   │   ├── negotiat.def
│   │   │   │   │   ├── negotiat.rc
│   │   │   │   │   ├── negstub.cxx
│   │   │   │   │   ├── negstub.h
│   │   │   │   │   ├── ntcalls.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── dsdll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dsexe/
│   │   │   │   │   ├── auditing_resource_dlls_{0da0cd6c-f99c-45f5-a0a6-2f53563f18ab}.sld
│   │   │   │   │   ├── lsamof.rc
│   │   │   │   │   ├── lsasrv.mof
│   │   │   │   │   ├── lsass.c
│   │   │   │   │   ├── lsass.rc
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dspolicy/
│   │   │   │   │   ├── dbaccnt.c
│   │   │   │   │   ├── dbadmin.c
│   │   │   │   │   ├── dbattr.c
│   │   │   │   │   ├── dbdata.c
│   │   │   │   │   ├── dbdomain.c
│   │   │   │   │   ├── dbftrust.cxx
│   │   │   │   │   ├── dbftrust.h
│   │   │   │   │   ├── dbhandle.c
│   │   │   │   │   ├── dbinit.c
│   │   │   │   │   ├── dbinstac.c
│   │   │   │   │   ├── dbinstal.c
│   │   │   │   │   ├── dbluname.c
│   │   │   │   │   ├── dblusid.c
│   │   │   │   │   ├── dbluutil.c
│   │   │   │   │   ├── dbmisc.c
│   │   │   │   │   ├── dbnotify.c
│   │   │   │   │   ├── dbobject.c
│   │   │   │   │   ├── dbp.h
│   │   │   │   │   ├── dbpob.c
│   │   │   │   │   ├── dbpolex.c
│   │   │   │   │   ├── dbpolicy.c
│   │   │   │   │   ├── dbpriv.c
│   │   │   │   │   ├── dbsamtst.c
│   │   │   │   │   ├── dbsecret.c
│   │   │   │   │   ├── dsattrs.c
│   │   │   │   │   ├── dsattrs.h
│   │   │   │   │   ├── dsdata.c
│   │   │   │   │   ├── dsfixup.c
│   │   │   │   │   ├── dslayer.c
│   │   │   │   │   ├── dsp.h
│   │   │   │   │   ├── dstrust.c
│   │   │   │   │   ├── forest.c
│   │   │   │   │   ├── lsads.c
│   │   │   │   │   ├── lsawrap.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── netlogon.c
│   │   │   │   │   ├── reglayer.c
│   │   │   │   │   ├── rpcnotif.c
│   │   │   │   │   └── sources
│   │   │   │   ├── exts/
│   │   │   │   │   ├── ber.h
│   │   │   │   │   ├── berdump.c
│   │   │   │   │   ├── decode.c
│   │   │   │   │   ├── lsaexts.cxx
│   │   │   │   │   ├── lsaexts.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── newext.c
│   │   │   │   │   ├── res.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── adt.h
│   │   │   │   ├── adtp.h
│   │   │   │   ├── au.h
│   │   │   │   ├── ausrvp.h
│   │   │   │   ├── bndcache.cxx
│   │   │   │   ├── bndcache.h
│   │   │   │   ├── credapi.cxx
│   │   │   │   ├── credmgr.cxx
│   │   │   │   ├── credp.hxx
│   │   │   │   ├── crserver.c
│   │   │   │   ├── ctxtapi.cxx
│   │   │   │   ├── db.h
│   │   │   │   ├── dblookup.h
│   │   │   │   ├── debug.cxx
│   │   │   │   ├── debug.h
│   │   │   │   ├── dirs
│   │   │   │   ├── efsapi.cxx
│   │   │   │   ├── efscert.cxx
│   │   │   │   ├── efsinit.cxx
│   │   │   │   ├── efsrpc_s_stub.c
│   │   │   │   ├── efssrv.cxx
│   │   │   │   ├── efssrv.hxx
│   │   │   │   ├── encrypt.cxx
│   │   │   │   ├── handle.h
│   │   │   │   ├── klpc.cxx
│   │   │   │   ├── klpcstub.cxx
│   │   │   │   ├── klpcstub.h
│   │   │   │   ├── lht.cxx
│   │   │   │   ├── lht.hxx
│   │   │   │   ├── logons.cxx
│   │   │   │   ├── logons.h
│   │   │   │   ├── lsa_rev.rc
│   │   │   │   ├── lsads.h
│   │   │   │   ├── lsapch.hxx
│   │   │   │   ├── lsapch2.h
│   │   │   │   ├── lsarpc_s_stub.c
│   │   │   │   ├── lsasrv.def
│   │   │   │   ├── lsasrvmm.h
│   │   │   │   ├── lsasrvp.h
│   │   │   │   ├── lsastr.c
│   │   │   │   ├── lsastr.h
│   │   │   │   ├── lsawmi.c
│   │   │   │   ├── lsawmi.h
│   │   │   │   ├── lsawow.h
│   │   │   │   ├── msvlayer.cxx
│   │   │   │   ├── neglsa.cxx
│   │   │   │   ├── negotiat.cxx
│   │   │   │   ├── negotiat.hxx
│   │   │   │   ├── negsupp.cxx
│   │   │   │   ├── param.cxx
│   │   │   │   ├── perf.hxx
│   │   │   │   ├── policy.cxx
│   │   │   │   ├── protos.h
│   │   │   │   ├── regnames.txt
│   │   │   │   ├── safemode.h
│   │   │   │   ├── samhooks.cxx
│   │   │   │   ├── samhooks.hxx
│   │   │   │   ├── scavenge.cxx
│   │   │   │   ├── scavenge.hxx
│   │   │   │   ├── sesmgr.cxx
│   │   │   │   ├── sesmgr.h
│   │   │   │   ├── shmem.cxx
│   │   │   │   ├── sht.cxx
│   │   │   │   ├── sht.hxx
│   │   │   │   ├── sidcache.h
│   │   │   │   ├── snego.asn
│   │   │   │   ├── snego.c
│   │   │   │   ├── snego.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── spdebug.h
│   │   │   │   ├── sphelp.cxx
│   │   │   │   ├── sphelp.h
│   │   │   │   ├── spinit.cxx
│   │   │   │   ├── spinit.h
│   │   │   │   ├── spmgr.cxx
│   │   │   │   ├── spmgr.h
│   │   │   │   ├── spmsgs.h
│   │   │   │   ├── spnego.asn
│   │   │   │   ├── spnego.c
│   │   │   │   ├── spnego.h
│   │   │   │   ├── sputil.cxx
│   │   │   │   ├── suppcred.cxx
│   │   │   │   ├── suppcred.h
│   │   │   │   ├── thdpool.cxx
│   │   │   │   ├── userkey.cxx
│   │   │   │   ├── userkey.h
│   │   │   │   └── util.cxx
│   │   │   ├── uclient/
│   │   │   │   ├── public/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── tests/
│   │   │   │   │   ├── crbat.bat
│   │   │   │   │   ├── crbat.out
│   │   │   │   │   ├── crti.c
│   │   │   │   │   ├── ctcred.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── ssptest.c
│   │   │   │   ├── crclient.c
│   │   │   │   ├── crconv.c
│   │   │   │   ├── credapi.c
│   │   │   │   ├── ctlkacct.c
│   │   │   │   ├── ctlklsa.c
│   │   │   │   ├── ctreg.c
│   │   │   │   ├── ctsamdb.c
│   │   │   │   ├── dirs
│   │   │   │   ├── eclient.c
│   │   │   │   ├── efsrpc_c_stub.c
│   │   │   │   ├── lsaclip.h
│   │   │   │   ├── lsarpc_c_stub.c
│   │   │   │   ├── rpcapi.c
│   │   │   │   ├── rpcapi2.c
│   │   │   │   ├── rpcbind.c
│   │   │   │   ├── rpcclimm.c
│   │   │   │   ├── runsamdb.cmd
│   │   │   │   ├── sources.inc
│   │   │   │   ├── tgetsid.c
│   │   │   │   ├── tlookup.c
│   │   │   │   ├── tsecomm.c
│   │   │   │   └── tsevars.c
│   │   │   └── dirs
│   │   └── dirs
│   ├── common/
│   │   ├── cryptdll/
│   │   │   ├── chicago/
│   │   │   │   ├── makefile
│   │   │   │   ├── ntcalls.c
│   │   │   │   └── sources
│   │   │   ├── kmode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── utest/
│   │   │   │   ├── cryptest.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── md5c.c
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── crc32.c
│   │   │   ├── crc32new.c
│   │   │   ├── cryptdll.c
│   │   │   ├── cryptdll.def
│   │   │   ├── cryptmgr.c
│   │   │   ├── cryptmgr.doc
│   │   │   ├── csummgr.c
│   │   │   ├── deswrap.c
│   │   │   ├── dirs
│   │   │   ├── lmwrap.c
│   │   │   ├── mdwrap.c
│   │   │   ├── nullcs.c
│   │   │   ├── rc4crypt.c
│   │   │   ├── rc4cwrap.c
│   │   │   ├── res.rc
│   │   │   ├── rng.c
│   │   │   └── shawrap.c
│   │   ├── debug/
│   │   │   ├── dbgtool/
│   │   │   │   ├── dbgtool.c
│   │   │   │   ├── dbgtool.h
│   │   │   │   ├── dialogs.dlg
│   │   │   │   ├── dialogs.h
│   │   │   │   ├── makefile
│   │   │   │   ├── res.rc
│   │   │   │   └── sources
│   │   │   ├── debuglib/
│   │   │   │   ├── assert.c
│   │   │   │   ├── compat.c
│   │   │   │   ├── dbglibp.h
│   │   │   │   ├── debug.c
│   │   │   │   ├── debuglib.h
│   │   │   │   ├── except.c
│   │   │   │   ├── makefile
│   │   │   │   ├── notes.txt
│   │   │   │   ├── safelock.c
│   │   │   │   ├── sources
│   │   │   │   └── test.c
│   │   │   ├── inc/
│   │   │   │   └── debugp.h
│   │   │   └── dirs
│   │   ├── lsaitf/
│   │   │   ├── lsaitf.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── sclgnrpc/
│   │   │   ├── makefile
│   │   │   ├── sclgnrpc.idl
│   │   │   └── sources
│   │   ├── wxlpc/
│   │   │   ├── client/
│   │   │   │   ├── makefile
│   │   │   │   ├── rng.c
│   │   │   │   ├── rng.h
│   │   │   │   ├── sources
│   │   │   │   ├── testcli.c
│   │   │   │   └── wxcli.c
│   │   │   ├── inc/
│   │   │   │   └── wxlpcp.h
│   │   │   ├── server/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── testsrv.c
│   │   │   │   └── wxsrv.c
│   │   │   └── dirs
│   │   └── dirs
│   ├── cryptoapi/
│   │   ├── common/
│   │   │   ├── catdbsvc/
│   │   │   │   ├── catdb.idl
│   │   │   │   ├── catdbcli.cpp
│   │   │   │   ├── catdbcli.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── catdbutl/
│   │   │   │   └── sources
│   │   │   ├── debug/
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.rc
│   │   │   │   ├── debug.src
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dpapi/
│   │   │   │   ├── client/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── lib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── server/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── dprpc.idl
│   │   │   │   ├── keyrpc.idl
│   │   │   │   ├── nt5wrap.cpp
│   │   │   │   ├── pasrec.idl
│   │   │   │   ├── passrec.cpp
│   │   │   │   ├── pstrpc.acf
│   │   │   │   ├── pstrpc.idl
│   │   │   │   ├── pstypes.idl
│   │   │   │   └── reset.cpp
│   │   │   ├── errlog/
│   │   │   │   ├── errlog.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── keysvc/
│   │   │   │   ├── client/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── server/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── cerrpc.idl
│   │   │   │   ├── certpcli.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── keysvc.acf
│   │   │   │   ├── keysvc.idl
│   │   │   │   └── keysvcc.cpp
│   │   │   ├── ossutil/
│   │   │   │   ├── global.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── ossconv.cpp
│   │   │   │   ├── ossutil.cpp
│   │   │   │   ├── pkioss.cpp
│   │   │   │   └── sources
│   │   │   ├── pkifmt/
│   │   │   │   ├── pkifmt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── pkifmtca/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── base64.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── hex.cpp
│   │   │   │   ├── pkifmt.cpp
│   │   │   │   └── pkifmt.h
│   │   │   ├── pkiutil/
│   │   │   │   ├── asn1util.cpp
│   │   │   │   ├── catutil.cpp
│   │   │   │   ├── dir.cpp
│   │   │   │   ├── filever.cpp
│   │   │   │   ├── global.hxx
│   │   │   │   ├── list.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── new.cpp
│   │   │   │   ├── pkialloc.cpp
│   │   │   │   ├── pkiasn1.cpp
│   │   │   │   ├── pkicrit.cpp
│   │   │   │   ├── pkistr.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── utf8.cpp
│   │   │   │   └── voidlist.cpp
│   │   │   ├── pvkhlpr/
│   │   │   │   ├── makefile
│   │   │   │   ├── pvk.h
│   │   │   │   ├── pvkdlg.cpp
│   │   │   │   ├── pvkdlg.rc
│   │   │   │   ├── pvkdlgs.h
│   │   │   │   ├── pvkhlpr.cpp
│   │   │   │   ├── pvkhlpr.def
│   │   │   │   ├── pvkhlpr.rc
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── trans/
│   │   │   │   ├── cliiis/
│   │   │   │   │   ├── gentran.hxx
│   │   │   │   │   ├── httptran.cxx
│   │   │   │   │   ├── httptran.h
│   │   │   │   │   ├── httptran.hxx
│   │   │   │   │   ├── httptran.rc
│   │   │   │   │   ├── httptran.src
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── gen/
│   │   │   │   │   ├── hgttran.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── srviis/
│   │   │   │   │   ├── bgihttp.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── unicode/
│   │   │   │   ├── capi.cpp
│   │   │   │   ├── commctrl.cpp
│   │   │   │   ├── event.cpp
│   │   │   │   ├── file.cpp
│   │   │   │   ├── guid.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── nt.cpp
│   │   │   │   ├── ole.cpp
│   │   │   │   ├── reg.cpp
│   │   │   │   ├── reghkcu.c
│   │   │   │   ├── sources
│   │   │   │   └── user.cpp
│   │   │   ├── waitsvc/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── waitsvc.cpp
│   │   │   └── dirs
│   │   ├── crypstub/
│   │   │   ├── crypstub.cpp
│   │   │   ├── dpapistb.cpp
│   │   │   ├── keysvr.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── cryptsvc/
│   │   │   ├── catdbsvc.cpp
│   │   │   ├── certprot.cpp
│   │   │   ├── cryptsvc.def
│   │   │   ├── cryptsvc.rc
│   │   │   ├── dbutils.cpp
│   │   │   ├── dbutils.h
│   │   │   ├── keysvr.cpp
│   │   │   ├── keysvr.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── service.cpp
│   │   │   ├── service.h
│   │   │   └── sources
│   │   ├── forwardr/
│   │   │   ├── mscat32/
│   │   │   │   ├── makefile
│   │   │   │   ├── mscat32.cpp
│   │   │   │   ├── mscat32.def
│   │   │   │   ├── mscat32.rc
│   │   │   │   └── sources
│   │   │   ├── mssip32/
│   │   │   │   ├── makefile
│   │   │   │   ├── mssip32.cpp
│   │   │   │   ├── mssip32.def
│   │   │   │   ├── mssip32.rc
│   │   │   │   └── sources
│   │   │   ├── softpub/
│   │   │   │   ├── makefile
│   │   │   │   ├── softpub.cpp
│   │   │   │   ├── softpub.def
│   │   │   │   ├── softpub.rc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── mincrypt/
│   │   │   ├── dll/
│   │   │   │   ├── makefile
│   │   │   │   ├── mincryptdll.cpp
│   │   │   │   ├── mincryptdll.rc
│   │   │   │   ├── mincryptdll.src
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── minasn1.h
│   │   │   │   └── mincrypt.h
│   │   │   ├── lib/
│   │   │   │   ├── asn1parse.cpp
│   │   │   │   ├── asn1util.cpp
│   │   │   │   ├── fileutil.cpp
│   │   │   │   ├── fileutil.h
│   │   │   │   ├── global.hxx
│   │   │   │   ├── imagehack.cpp
│   │   │   │   ├── imagehack.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── vercat.cpp
│   │   │   │   ├── vercert.cpp
│   │   │   │   ├── verdata.cpp
│   │   │   │   ├── verfile.cpp
│   │   │   │   └── verhash.cpp
│   │   │   ├── test/
│   │   │   │   ├── tminver/
│   │   │   │   │   ├── licexample.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── testutil.cpp
│   │   │   │   │   ├── testutil.h
│   │   │   │   │   ├── tminver.cpp
│   │   │   │   │   └── tminver.rc
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── oids/
│   │   │   └── oid.txt
│   │   ├── pki/
│   │   │   ├── activex/
│   │   │   │   ├── capicom/
│   │   │   │   │   ├── release/
│   │   │   │   │   │   ├── capicom.inf
│   │   │   │   │   │   ├── how2sign.txt
│   │   │   │   │   │   └── makecab.cmd
│   │   │   │   │   ├── adhelpers.cpp
│   │   │   │   │   ├── adhelpers.h
│   │   │   │   │   ├── algorithm.cpp
│   │   │   │   │   ├── algorithm.h
│   │   │   │   │   ├── algorithm.rgs
│   │   │   │   │   ├── attribute.cpp
│   │   │   │   │   ├── attribute.h
│   │   │   │   │   ├── attribute.rgs
│   │   │   │   │   ├── attributes.cpp
│   │   │   │   │   ├── attributes.h
│   │   │   │   │   ├── attributes.rgs
│   │   │   │   │   ├── base64.cpp
│   │   │   │   │   ├── base64.h
│   │   │   │   │   ├── basicconstraints.cpp
│   │   │   │   │   ├── basicconstraints.h
│   │   │   │   │   ├── basicconstraints.rgs
│   │   │   │   │   ├── capicom.cpp
│   │   │   │   │   ├── capicom.def
│   │   │   │   │   ├── capicom.idl
│   │   │   │   │   ├── capicom.rc
│   │   │   │   │   ├── capicomps.def
│   │   │   │   │   ├── certificate.cpp
│   │   │   │   │   ├── certificate.h
│   │   │   │   │   ├── certificate.rgs
│   │   │   │   │   ├── certificates.cpp
│   │   │   │   │   ├── certificates.h
│   │   │   │   │   ├── certificates.rgs
│   │   │   │   │   ├── certificatestatus.cpp
│   │   │   │   │   ├── certificatestatus.h
│   │   │   │   │   ├── certificatestatus.rgs
│   │   │   │   │   ├── chain.cpp
│   │   │   │   │   ├── chain.h
│   │   │   │   │   ├── chain.rgs
│   │   │   │   │   ├── common.cpp
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── convert.cpp
│   │   │   │   │   ├── convert.h
│   │   │   │   │   ├── copyitem.h
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── decrypt.bmp
│   │   │   │   │   ├── dialogui.cpp
│   │   │   │   │   ├── dialogui.h
│   │   │   │   │   ├── eku.cpp
│   │   │   │   │   ├── eku.h
│   │   │   │   │   ├── eku.rgs
│   │   │   │   │   ├── ekus.cpp
│   │   │   │   │   ├── ekus.h
│   │   │   │   │   ├── ekus.rgs
│   │   │   │   │   ├── encrypteddata.cpp
│   │   │   │   │   ├── encrypteddata.h
│   │   │   │   │   ├── encrypteddata.rgs
│   │   │   │   │   ├── envelopeddata.cpp
│   │   │   │   │   ├── envelopeddata.h
│   │   │   │   │   ├── envelopeddata.rgs
│   │   │   │   │   ├── error.h
│   │   │   │   │   ├── extendedkeyusage.cpp
│   │   │   │   │   ├── extendedkeyusage.h
│   │   │   │   │   ├── extendedkeyusage.rgs
│   │   │   │   │   ├── keyusage.cpp
│   │   │   │   │   ├── keyusage.h
│   │   │   │   │   ├── keyusage.rgs
│   │   │   │   │   ├── lock.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── recipients.cpp
│   │   │   │   │   ├── recipients.h
│   │   │   │   │   ├── recipients.rgs
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── settings.cpp
│   │   │   │   │   ├── settings.h
│   │   │   │   │   ├── settings.rgs
│   │   │   │   │   ├── sign.bmp
│   │   │   │   │   ├── signeddata.cpp
│   │   │   │   │   ├── signeddata.h
│   │   │   │   │   ├── signeddata.rgs
│   │   │   │   │   ├── signer.cpp
│   │   │   │   │   ├── signer.h
│   │   │   │   │   ├── signer.rgs
│   │   │   │   │   ├── signers.cpp
│   │   │   │   │   ├── signers.h
│   │   │   │   │   ├── signers.rgs
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── store.bmp
│   │   │   │   │   ├── store.cpp
│   │   │   │   │   ├── store.h
│   │   │   │   │   ├── store.rgs
│   │   │   │   │   └── wincrypt.idl
│   │   │   │   ├── release/
│   │   │   │   │   ├── capicom/
│   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   ├── capicom.dll
│   │   │   │   │   │   │   └── capicom.pdb
│   │   │   │   │   │   └── presign/
│   │   │   │   │   │       └── i386/
│   │   │   │   │   │           ├── capicom.dll
│   │   │   │   │   │           └── list.txt
│   │   │   │   │   ├── scrdenrl/
│   │   │   │   │   │   ├── alpha/
│   │   │   │   │   │   │   ├── scrdenrl.dbg
│   │   │   │   │   │   │   ├── scrdenrl.dll
│   │   │   │   │   │   │   └── scrdenrl.pdb
│   │   │   │   │   │   ├── amd64/
│   │   │   │   │   │   │   ├── scrdenrl.dll
│   │   │   │   │   │   │   └── scrdenrl.pdb
│   │   │   │   │   │   ├── axp64/
│   │   │   │   │   │   │   ├── scrdenrl.dll
│   │   │   │   │   │   │   └── scrdenrl.pdb
│   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   ├── scrdenrl.dll
│   │   │   │   │   │   │   └── scrdenrl.pdb
│   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   ├── scrdenrl.dll
│   │   │   │   │   │   │   └── scrdenrl.pdb
│   │   │   │   │   │   ├── w2k/
│   │   │   │   │   │   │   └── scrdenrl.dll
│   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── screl.cmd
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── xaddroot/
│   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   ├── list.txt
│   │   │   │   │   │   │   ├── xaddroot.dll
│   │   │   │   │   │   │   └── xaddroot.pdb
│   │   │   │   │   │   ├── presign/
│   │   │   │   │   │   │   └── i386/
│   │   │   │   │   │   │       └── xaddroot.dll
│   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── xenroll/
│   │   │   │   │   │   ├── ara/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── br/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── chs/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── cht/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── cs/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── da/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── el/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── es/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── fi/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── fr/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── ger/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── heb/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── hu/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   ├── it/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── jpn/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── kor/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── localized/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── nl/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── no/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── pl/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── pt/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── ru/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── sv/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── tokens/
│   │   │   │   │   │   │   ├── ara/
│   │   │   │   │   │   │   │   └── xenroll.dll.rsrc
│   │   │   │   │   │   │   ├── br/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── chs/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── cht/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── cs/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── da/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── el/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── es/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── fi/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── fr/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── ger/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── heb/
│   │   │   │   │   │   │   │   └── xenroll.dll.rsrc
│   │   │   │   │   │   │   ├── hu/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── it/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── jpn/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── kor/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── nl/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── no/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── pl/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── pt/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── ru/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   ├── sv/
│   │   │   │   │   │   │   │   └── xenroll.dl_
│   │   │   │   │   │   │   └── tr/
│   │   │   │   │   │   │       └── xenroll.dl_
│   │   │   │   │   │   ├── tr/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── usa/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   ├── xenroll.dll
│   │   │   │   │   │   │   │   └── xenroll.pdb
│   │   │   │   │   │   │   ├── binplace.txt
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── inocucmd.dat
│   │   │   │   │   │   ├── mkinc.tpl
│   │   │   │   │   │   ├── sources.tpl
│   │   │   │   │   │   ├── virsig.dat
│   │   │   │   │   │   └── xerel.cmd
│   │   │   │   │   └── dirs
│   │   │   │   ├── scrdenrl/
│   │   │   │   │   ├── enrlhelp.cpp
│   │   │   │   │   ├── enrlhelp.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── scenum.cpp
│   │   │   │   │   ├── scenum.h
│   │   │   │   │   ├── scrdenr.cpp
│   │   │   │   │   ├── scrdenr.h
│   │   │   │   │   ├── scrdenr.rgs
│   │   │   │   │   ├── scrdenrl.cpp
│   │   │   │   │   ├── scrdenrl.def
│   │   │   │   │   ├── scrdenrl.idl
│   │   │   │   │   ├── scrdenrl.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   └── thunks.cpp
│   │   │   │   ├── xaddroot/
│   │   │   │   │   ├── cactl2.rc
│   │   │   │   │   ├── caddroot.cpp
│   │   │   │   │   ├── caddroot.h
│   │   │   │   │   ├── caddroot.rgs
│   │   │   │   │   ├── cobjsaf.cpp
│   │   │   │   │   ├── cobjsaf.h
│   │   │   │   │   ├── httpget.cpp
│   │   │   │   │   ├── instcert.ico
│   │   │   │   │   ├── instres.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rootlist.cpp
│   │   │   │   │   ├── rootlist.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── ui.cpp
│   │   │   │   │   ├── ui.h
│   │   │   │   │   ├── xaddroot.aps
│   │   │   │   │   ├── xaddroot.cpp
│   │   │   │   │   ├── xaddroot.def
│   │   │   │   │   ├── xaddroot.dsp
│   │   │   │   │   ├── xaddroot.dsw
│   │   │   │   │   ├── xaddroot.idl
│   │   │   │   │   ├── xaddroot.ncb
│   │   │   │   │   ├── xaddroot.opt
│   │   │   │   │   ├── xaddroot.rc
│   │   │   │   │   ├── xaddrootps.def
│   │   │   │   │   └── xaddrootps.mk
│   │   │   │   ├── xelib/
│   │   │   │   │   ├── xelibca/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── xelibxe/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── cmc.cpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── xelib.cpp
│   │   │   │   ├── xenroll/
│   │   │   │   │   ├── asnbld.cmd
│   │   │   │   │   ├── cenroll.cpp
│   │   │   │   │   ├── cenroll.h
│   │   │   │   │   ├── cenroll.rgs
│   │   │   │   │   ├── crtstr.cpp
│   │   │   │   │   ├── getsig.cpp
│   │   │   │   │   ├── how2sign.txt
│   │   │   │   │   ├── ienroll4.doc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── ossload.cpp
│   │   │   │   │   ├── pvk.h
│   │   │   │   │   ├── pvkdlg.cpp
│   │   │   │   │   ├── pvkdlgs.h
│   │   │   │   │   ├── pvkhlpr.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── thunks.cpp
│   │   │   │   │   ├── wincrypt.idl
│   │   │   │   │   ├── xasn.asn
│   │   │   │   │   ├── xasn.c
│   │   │   │   │   ├── xasn.h
│   │   │   │   │   ├── xasnx.cpp
│   │   │   │   │   ├── xenroll.cpp
│   │   │   │   │   ├── xenroll.def
│   │   │   │   │   ├── xenroll.idl
│   │   │   │   │   ├── xenroll.rc
│   │   │   │   │   ├── xmsasn.asn
│   │   │   │   │   ├── xmsasn.c
│   │   │   │   │   ├── xmsasn.cmd
│   │   │   │   │   ├── xmsasn.h
│   │   │   │   │   └── xmsasnx.cpp
│   │   │   │   └── dirs
│   │   │   ├── certexts/
│   │   │   │   ├── certextp.h
│   │   │   │   ├── certexts.cpp
│   │   │   │   ├── certexts.def
│   │   │   │   ├── certexts.rc
│   │   │   │   ├── global.hxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── certperf/
│   │   │   │   ├── certctr.h
│   │   │   │   ├── certperf.cpp
│   │   │   │   ├── certperf.ini
│   │   │   │   ├── certperf.reg
│   │   │   │   ├── global.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   └── sources
│   │   │   ├── certstor/
│   │   │   │   ├── asn1.cmd
│   │   │   │   ├── async.cpp
│   │   │   │   ├── async.h
│   │   │   │   ├── certhlpr.cpp
│   │   │   │   ├── certstr.cpp
│   │   │   │   ├── crypttls.cpp
│   │   │   │   ├── ctlfunc.cpp
│   │   │   │   ├── dblog.cpp
│   │   │   │   ├── dblog.h
│   │   │   │   ├── ekuhlpr.cpp
│   │   │   │   ├── ekuhlpr.h
│   │   │   │   ├── fndchain.cpp
│   │   │   │   ├── frmtfunc.cpp
│   │   │   │   ├── frmtfunc.h
│   │   │   │   ├── global.hxx
│   │   │   │   ├── logstor.cpp
│   │   │   │   ├── logstor.h
│   │   │   │   ├── makefile
│   │   │   │   ├── memory.cpp
│   │   │   │   ├── newstor.cpp
│   │   │   │   ├── oidconv.cpp
│   │   │   │   ├── oidfunc.cpp
│   │   │   │   ├── oidinfo.cpp
│   │   │   │   ├── oidinfo.h
│   │   │   │   ├── policy.cpp
│   │   │   │   ├── protroot.cpp
│   │   │   │   ├── protroot.h
│   │   │   │   ├── queryobj.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── revfunc.cpp
│   │   │   │   ├── rootlist.cpp
│   │   │   │   ├── rootlist.h
│   │   │   │   ├── sca.cpp
│   │   │   │   ├── scrdcert.cpp
│   │   │   │   ├── scstore.cpp
│   │   │   │   ├── scstore.h
│   │   │   │   ├── selfsign.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── syscert.cpp
│   │   │   │   ├── wincert.cpp
│   │   │   │   ├── x509.asn
│   │   │   │   ├── x509.c
│   │   │   │   └── x509.h
│   │   │   ├── chain/
│   │   │   │   ├── api.cpp
│   │   │   │   ├── callctx.cpp
│   │   │   │   ├── callctx.h
│   │   │   │   ├── chain.cpp
│   │   │   │   ├── chain.h
│   │   │   │   ├── defce.cpp
│   │   │   │   ├── defce.h
│   │   │   │   ├── design.txt
│   │   │   │   ├── extract.cpp
│   │   │   │   ├── global.hxx
│   │   │   │   ├── issues.txt
│   │   │   │   ├── lru.cpp
│   │   │   │   ├── lru.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── ssctl.cpp
│   │   │   │   ├── ssctl.h
│   │   │   │   └── xcert.cpp
│   │   │   ├── crypt32/
│   │   │   │   ├── _core_certificate_services_component_description.htm
│   │   │   │   ├── core_certificate_services_{19250e78-06e3-46ff-ab09-5cb82fa42faf}.sld
│   │   │   │   ├── crypt32.cpp
│   │   │   │   ├── crypt32.rc
│   │   │   │   ├── crypt32.src
│   │   │   │   ├── crypt32msg.mc
│   │   │   │   ├── global.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── oidinfo.rc
│   │   │   │   └── sources
│   │   │   ├── cryptnet/
│   │   │   │   ├── _cryptographic_network_services_component_description.htm
│   │   │   │   ├── common.src
│   │   │   │   ├── cryptnet.cpp
│   │   │   │   ├── cryptnet.rc
│   │   │   │   ├── cryptnet.src
│   │   │   │   ├── cryptographic_network_services_{81b2a344-3e33-454e-8e0e-1fad9666db17}.sld
│   │   │   │   ├── global.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── version.rc
│   │   │   ├── pfxlib/
│   │   │   │   ├── asn1.cmd
│   │   │   │   ├── des.h
│   │   │   │   ├── encdecpk.cpp
│   │   │   │   ├── encdecpk.h
│   │   │   │   ├── global.hxx
│   │   │   │   ├── impexppk.cpp
│   │   │   │   ├── impexppk.h
│   │   │   │   ├── makefile
│   │   │   │   ├── modes.h
│   │   │   │   ├── nscpfmt.cpp
│   │   │   │   ├── pfxcmn.h
│   │   │   │   ├── pfxcrypt.cpp
│   │   │   │   ├── pfxcrypt.h
│   │   │   │   ├── pfxfmt.cpp
│   │   │   │   ├── pfxhelp.cpp
│   │   │   │   ├── pfxhelp.h
│   │   │   │   ├── pfxmain.cpp
│   │   │   │   ├── pfxnscp.asn
│   │   │   │   ├── pfxnscp.c
│   │   │   │   ├── pfxnscp.h
│   │   │   │   ├── pfxpkcs.asn
│   │   │   │   ├── pfxpkcs.c
│   │   │   │   ├── pfxpkcs.h
│   │   │   │   ├── prvtkey.asn
│   │   │   │   ├── prvtkey.c
│   │   │   │   ├── prvtkey.h
│   │   │   │   ├── randlib.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sha.h
│   │   │   │   ├── shacomm.h
│   │   │   │   └── sources
│   │   │   ├── rpor/
│   │   │   │   ├── cba.cpp
│   │   │   │   ├── cba.h
│   │   │   │   ├── cgou.cpp
│   │   │   │   ├── crobu.cpp
│   │   │   │   ├── crobu.h
│   │   │   │   ├── ctxpvdr.cpp
│   │   │   │   ├── cua.cpp
│   │   │   │   ├── cua.h
│   │   │   │   ├── demand.cpp
│   │   │   │   ├── demand.h
│   │   │   │   ├── filesp.cpp
│   │   │   │   ├── filesp.h
│   │   │   │   ├── global.hxx
│   │   │   │   ├── inetsp.cpp
│   │   │   │   ├── inetsp.h
│   │   │   │   ├── init.cpp
│   │   │   │   ├── ldapsp.cpp
│   │   │   │   ├── ldapsp.h
│   │   │   │   ├── ldapstor.cpp
│   │   │   │   ├── ldapstor.h
│   │   │   │   ├── makefile
│   │   │   │   ├── msctl.cpp
│   │   │   │   ├── msrevoke.cpp
│   │   │   │   ├── nsrevoke.cpp
│   │   │   │   ├── octxutil.cpp
│   │   │   │   ├── octxutil.h
│   │   │   │   ├── offurl.cpp
│   │   │   │   ├── offurl.h
│   │   │   │   ├── origin.cpp
│   │   │   │   ├── origin.h
│   │   │   │   ├── orm.cpp
│   │   │   │   ├── orm.h
│   │   │   │   ├── rporprov.h
│   │   │   │   ├── scheme.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── tvo.cpp
│   │   │   │   ├── tvo.h
│   │   │   │   ├── urlprov.cpp
│   │   │   │   └── urlprov.h
│   │   │   ├── setx509/
│   │   │   │   ├── asn1.cmd
│   │   │   │   ├── global.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── setx509.cpp
│   │   │   │   ├── setx509.rc
│   │   │   │   ├── setx509.src
│   │   │   │   ├── sources
│   │   │   │   ├── x509.asn
│   │   │   │   ├── x509.c
│   │   │   │   └── x509.h
│   │   │   ├── siphelp/
│   │   │   │   ├── global.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── sipadd.cpp
│   │   │   │   ├── sipfuncs.cpp
│   │   │   │   ├── sipguid.cpp
│   │   │   │   ├── sipload.cpp
│   │   │   │   └── sources
│   │   │   ├── sp3crmsg/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── sp3crmsg.cpp
│   │   │   │   ├── sp3crmsg.def
│   │   │   │   ├── sp3crmsg.h
│   │   │   │   └── sp3crmsg.rc
│   │   │   ├── tools/
│   │   │   │   ├── 642bin/
│   │   │   │   │   ├── 642bin.cpp
│   │   │   │   │   ├── 642bin.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── bin264/
│   │   │   │   │   ├── bin264.cpp
│   │   │   │   │   ├── bin264.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── fdecrypt/
│   │   │   │   │   ├── fdecrypt.cpp
│   │   │   │   │   ├── fdecrypt.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── fencrypt/
│   │   │   │   │   ├── fencrypt.cpp
│   │   │   │   │   ├── fencrypt.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── pesigmgr/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pesigmgr.cxx
│   │   │   │   │   ├── pesigmgr.rc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── wincrmsg/
│   │   │   │   ├── asn1.cmd
│   │   │   │   ├── crmsgp.h
│   │   │   │   ├── global.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── msgasn1.cpp
│   │   │   │   ├── msgasn1.h
│   │   │   │   ├── msghlpr.cpp
│   │   │   │   ├── msglen.cpp
│   │   │   │   ├── msgstrm.cpp
│   │   │   │   ├── pkcs.asn
│   │   │   │   ├── pkcs.c
│   │   │   │   ├── pkcs.h
│   │   │   │   ├── sources
│   │   │   │   ├── wincert.rc
│   │   │   │   ├── wincrmsg.cpp
│   │   │   │   ├── wincrmsg.def
│   │   │   │   ├── wincrmsg.rc
│   │   │   │   └── wincrmsg.src
│   │   │   └── dirs
│   │   ├── pkisign/
│   │   │   ├── mssign32/
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── fileguid.cpp
│   │   │   │   ├── global.hxx
│   │   │   │   ├── httptran.cpp
│   │   │   │   ├── httptran.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mssign32.cpp
│   │   │   │   ├── mssign32.manifest
│   │   │   │   ├── mssign32.rc
│   │   │   │   ├── mssign32.src
│   │   │   │   ├── pvkdlg.cpp
│   │   │   │   ├── pvkhlpr.cpp
│   │   │   │   ├── pvkutil.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── signhlp.cpp
│   │   │   │   ├── signhlp.h
│   │   │   │   ├── sources
│   │   │   │   ├── timereq.cpp
│   │   │   │   └── version.rc
│   │   │   ├── tests/
│   │   │   │   ├── mkregres.bat
│   │   │   │   └── regress.bat
│   │   │   ├── tools/
│   │   │   │   ├── cert2spc/
│   │   │   │   │   ├── cert2spc.cpp
│   │   │   │   │   ├── cert2spc.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── certmgr/
│   │   │   │   │   ├── certhlp.cpp
│   │   │   │   │   ├── certhlp.h
│   │   │   │   │   ├── certmgr.cpp
│   │   │   │   │   ├── certmgr.h
│   │   │   │   │   ├── certmgr.ico
│   │   │   │   │   ├── certmgr.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── makecert/
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── makecert.cpp
│   │   │   │   │   ├── makecert.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── root.cer
│   │   │   │   │   ├── root.h
│   │   │   │   │   ├── root.pvk
│   │   │   │   │   ├── root2.cer
│   │   │   │   │   ├── rootasn.h
│   │   │   │   │   ├── rootb1.cer
│   │   │   │   │   └── sources
│   │   │   │   ├── makectl/
│   │   │   │   │   ├── makectl.cpp
│   │   │   │   │   ├── makectl.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── signcode/
│   │   │   │   │   ├── javaattr.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── signcode.cpp
│   │   │   │   │   ├── signcode.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── toolutl/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── toolutl.cpp
│   │   │   │   │   ├── toolutl.h
│   │   │   │   │   └── toolutl.rc
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── pkitrust/
│   │   │   ├── common/
│   │   │   │   ├── cbfile.cpp
│   │   │   │   ├── cbfile.hxx
│   │   │   │   ├── ccert.cpp
│   │   │   │   ├── ccert.hxx
│   │   │   │   ├── cjetblue.cpp
│   │   │   │   ├── cjetblue.hxx
│   │   │   │   ├── codbc.cpp
│   │   │   │   ├── codbc.hxx
│   │   │   │   ├── cryptattr.cpp
│   │   │   │   ├── cryptattr.hxx
│   │   │   │   ├── cwargv.cpp
│   │   │   │   ├── cwargv.hxx
│   │   │   │   ├── eventlst.cpp
│   │   │   │   ├── eventlst.h
│   │   │   │   ├── fparse.cpp
│   │   │   │   ├── fparse.hxx
│   │   │   │   ├── gendefs.h
│   │   │   │   ├── global.hxx
│   │   │   │   ├── ispudlg.cpp
│   │   │   │   ├── ispudlg.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── printfu.cpp
│   │   │   │   ├── printfu.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── stack.cpp
│   │   │   │   └── stack.hxx
│   │   │   ├── initpki/
│   │   │   │   ├── certs/
│   │   │   │   │   ├── att/
│   │   │   │   │   │   ├── att.crt
│   │   │   │   │   │   └── attdir.crt
│   │   │   │   │   ├── belgacom/
│   │   │   │   │   │   └── primary.crt
│   │   │   │   │   ├── certip/
│   │   │   │   │   │   ├── certip1.cer
│   │   │   │   │   │   ├── certip2.cer
│   │   │   │   │   │   ├── certip3.cer
│   │   │   │   │   │   └── sagemroot.crt
│   │   │   │   │   ├── certisign/
│   │   │   │   │   │   ├── ac1s.der
│   │   │   │   │   │   ├── ac2.der
│   │   │   │   │   │   ├── ac3s.der
│   │   │   │   │   │   └── ac4.der
│   │   │   │   │   ├── certplus/
│   │   │   │   │   │   ├── class1.cer
│   │   │   │   │   │   ├── class2.cer
│   │   │   │   │   │   ├── class3.cer
│   │   │   │   │   │   ├── class3p.cer
│   │   │   │   │   │   └── class3ts.cer
│   │   │   │   │   ├── correos/
│   │   │   │   │   │   └── ca.crt
│   │   │   │   │   ├── deutschet/
│   │   │   │   │   │   ├── dtroot1.cer
│   │   │   │   │   │   └── dtroot2.cer
│   │   │   │   │   ├── digsigt/
│   │   │   │   │   │   ├── abacer.cer
│   │   │   │   │   │   ├── anx.cer
│   │   │   │   │   │   ├── baltimore.cer
│   │   │   │   │   │   ├── dstcae1.cer
│   │   │   │   │   │   ├── dstcae2.cer
│   │   │   │   │   │   ├── dstentrst.cer
│   │   │   │   │   │   ├── dstxca1.cer
│   │   │   │   │   │   ├── dstxca2.cer
│   │   │   │   │   │   ├── nrf.cer
│   │   │   │   │   │   ├── ups.cer
│   │   │   │   │   │   └── x3cer.cer
│   │   │   │   │   ├── disallow/
│   │   │   │   │   │   ├── vs_mspub.cer
│   │   │   │   │   │   └── vs_mspub2.cer
│   │   │   │   │   ├── entrust/
│   │   │   │   │   │   └── entrust.cer
│   │   │   │   │   ├── equifax/
│   │   │   │   │   │   ├── ebus_ca1.cer
│   │   │   │   │   │   ├── ebus_ca2.cer
│   │   │   │   │   │   ├── gebus_ca1.cer
│   │   │   │   │   │   └── sec_ca.cer
│   │   │   │   │   ├── eunet/
│   │   │   │   │   │   └── rooteui.crt
│   │   │   │   │   ├── fdc/
│   │   │   │   │   │   └── ca.cer
│   │   │   │   │   ├── feste/
│   │   │   │   │   │   ├── cacert1.der
│   │   │   │   │   │   └── cacert2.der
│   │   │   │   │   ├── fnmt/
│   │   │   │   │   │   └── fnmt.cer
│   │   │   │   │   ├── globals/
│   │   │   │   │   │   ├── gbridge.cer
│   │   │   │   │   │   └── root.cer
│   │   │   │   │   ├── gte/
│   │   │   │   │   │   ├── ct200404.cer
│   │   │   │   │   │   ├── ct200602.cer
│   │   │   │   │   │   ├── ct201808.cer
│   │   │   │   │   │   ├── ct_root.cer
│   │   │   │   │   │   └── gtebridge.cer
│   │   │   │   │   ├── ips/
│   │   │   │   │   │   └── root.cer
│   │   │   │   │   ├── jcs/
│   │   │   │   │   │   ├── jcsca1.der
│   │   │   │   │   │   ├── jcsca2.der
│   │   │   │   │   │   ├── jcsca3.der
│   │   │   │   │   │   ├── jrca1.der
│   │   │   │   │   │   ├── jrca2.der
│   │   │   │   │   │   └── jrca3.der
│   │   │   │   │   ├── keymail/
│   │   │   │   │   │   └── pttca.crt
│   │   │   │   │   ├── msft/
│   │   │   │   │   │   ├── hawking.cer
│   │   │   │   │   │   ├── msroot01.cer
│   │   │   │   │   │   ├── msroot99.cer
│   │   │   │   │   │   ├── mstemp.cer
│   │   │   │   │   │   ├── sgc_ca.crt
│   │   │   │   │   │   ├── sgcroot.crt
│   │   │   │   │   │   ├── whqlint.cer
│   │   │   │   │   │   └── whqlroot.cer
│   │   │   │   │   ├── namx/
│   │   │   │   │   │   ├── annm.cer
│   │   │   │   │   │   └── cncpm.cer
│   │   │   │   │   ├── netlock/
│   │   │   │   │   │   ├── classa.cer
│   │   │   │   │   │   ├── classb.cer
│   │   │   │   │   │   └── classc.cer
│   │   │   │   │   ├── old/
│   │   │   │   │   │   ├── class1.crt
│   │   │   │   │   │   ├── oldroots.txt
│   │   │   │   │   │   ├── tsroot99.cer
│   │   │   │   │   │   ├── vercomr.cer
│   │   │   │   │   │   ├── verindr.cer
│   │   │   │   │   │   └── vs_crlsgn.509
│   │   │   │   │   ├── other/
│   │   │   │   │   │   ├── kw2004.cer
│   │   │   │   │   │   ├── kwitness.crt
│   │   │   │   │   │   └── mcimall.crt
│   │   │   │   │   ├── rsa/
│   │   │   │   │   │   ├── rsa-cca.crt
│   │   │   │   │   │   ├── rsa-ssca.crt
│   │   │   │   │   │   └── sscav2.509
│   │   │   │   │   ├── secnet/
│   │   │   │   │   │   ├── classav1.cer
│   │   │   │   │   │   ├── classbv1.cer
│   │   │   │   │   │   ├── rbridge.cer
│   │   │   │   │   │   ├── rootsgc.cer
│   │   │   │   │   │   └── rootv3.cer
│   │   │   │   │   ├── secnetcw/
│   │   │   │   │   │   ├── classa.cer
│   │   │   │   │   │   ├── classb.cer
│   │   │   │   │   │   ├── root.cer
│   │   │   │   │   │   └── rootsgc.cer
│   │   │   │   │   ├── sfs/
│   │   │   │   │   │   ├── goldnew.cer
│   │   │   │   │   │   └── silvernew.cer
│   │   │   │   │   ├── sia/
│   │   │   │   │   │   ├── seccli.der
│   │   │   │   │   │   └── secsrv.der
│   │   │   │   │   ├── swisskey/
│   │   │   │   │   │   └── root.cer
│   │   │   │   │   ├── tctrust/
│   │   │   │   │   │   ├── tc_lot_1.cer
│   │   │   │   │   │   ├── tc_lot_2.cer
│   │   │   │   │   │   ├── tc_lot_3.cer
│   │   │   │   │   │   ├── tc_lot_4.cer
│   │   │   │   │   │   └── tc_lot_ts.cer
│   │   │   │   │   ├── test/
│   │   │   │   │   │   └── mstest.cer
│   │   │   │   │   ├── thawte/
│   │   │   │   │   │   ├── pbca2020.crt
│   │   │   │   │   │   ├── pfca2020.crt
│   │   │   │   │   │   ├── ppca2020.crt
│   │   │   │   │   │   ├── prem_sgc.cer
│   │   │   │   │   │   ├── sca1998.crt
│   │   │   │   │   │   ├── sca2020.crt
│   │   │   │   │   │   ├── sgc1.cer
│   │   │   │   │   │   ├── spca1998.crt
│   │   │   │   │   │   ├── spca2020.crt
│   │   │   │   │   │   └── ts2020.cer
│   │   │   │   │   ├── usertrust/
│   │   │   │   │   │   ├── cli_e.cer
│   │   │   │   │   │   ├── hardware.cer
│   │   │   │   │   │   ├── netapp.cer
│   │   │   │   │   │   ├── object.cer
│   │   │   │   │   │   ├── rootsgc.cer
│   │   │   │   │   │   └── utbridge.cer
│   │   │   │   │   ├── valicert/
│   │   │   │   │   │   ├── class1.cer
│   │   │   │   │   │   ├── class2.cer
│   │   │   │   │   │   └── class3.cer
│   │   │   │   │   ├── verisign/
│   │   │   │   │   │   ├── c1i_2008.cer
│   │   │   │   │   │   ├── c1pca_g2.cer
│   │   │   │   │   │   ├── c1pcag2v2.cer
│   │   │   │   │   │   ├── c2i_2004.cer
│   │   │   │   │   │   ├── c2pca_g2.cer
│   │   │   │   │   │   ├── c2pcag2v2.cer
│   │   │   │   │   │   ├── c3i_2004.cer
│   │   │   │   │   │   ├── c3pca_g2.cer
│   │   │   │   │   │   ├── c3pcag2v2.cer
│   │   │   │   │   │   ├── c4pca_g2.cer
│   │   │   │   │   │   ├── c4pcag2v2.cer
│   │   │   │   │   │   ├── class1-v0.509
│   │   │   │   │   │   ├── class1-v1.509
│   │   │   │   │   │   ├── class1-v2.509
│   │   │   │   │   │   ├── class1iv1.509
│   │   │   │   │   │   ├── class2-v1.509
│   │   │   │   │   │   ├── class2-v2.509
│   │   │   │   │   │   ├── class2iv1.509
│   │   │   │   │   │   ├── class3-v1.509
│   │   │   │   │   │   ├── class3-v2.509
│   │   │   │   │   │   ├── class4-v1.509
│   │   │   │   │   │   ├── crlsign-v1.509
│   │   │   │   │   │   ├── mscom1999.509
│   │   │   │   │   │   ├── mscom2004.509
│   │   │   │   │   │   ├── msind1999.509
│   │   │   │   │   │   ├── msind2004.509
│   │   │   │   │   │   ├── pca1_v4.cer
│   │   │   │   │   │   ├── pca2_v4.cer
│   │   │   │   │   │   ├── pca3_v4.cer
│   │   │   │   │   │   ├── timeroot.509
│   │   │   │   │   │   └── verisignpub.crl
│   │   │   │   │   ├── viacode/
│   │   │   │   │   │   └── root.crt
│   │   │   │   │   ├── authroots.sst
│   │   │   │   │   ├── cas.sst
│   │   │   │   │   ├── disallow.sst
│   │   │   │   │   ├── makespcs.cmd
│   │   │   │   │   ├── makesst.cmd
│   │   │   │   │   ├── roots.sst
│   │   │   │   │   └── updroots.sst
│   │   │   │   ├── iexpress/
│   │   │   │   │   ├── rootsupd.exe
│   │   │   │   │   ├── rootsupd.inf
│   │   │   │   │   └── rootsupd.sed
│   │   │   │   ├── inf/
│   │   │   │   │   └── rootau.inf
│   │   │   │   ├── global.hxx
│   │   │   │   ├── initacl.cpp
│   │   │   │   ├── initpki.cpp
│   │   │   │   ├── initpki.rc
│   │   │   │   ├── initpki.src
│   │   │   │   ├── locals.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mvcerts.cpp
│   │   │   │   ├── pkireg.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── tcrack.cpp
│   │   │   │   ├── tcrack.h
│   │   │   │   └── version.rc
│   │   │   ├── mscat32/
│   │   │   │   ├── catadnew.cpp
│   │   │   │   ├── catdb.cpp
│   │   │   │   ├── catdb.hxx
│   │   │   │   ├── dbcomp.cpp
│   │   │   │   ├── dbcomp.h
│   │   │   │   ├── global.hxx
│   │   │   │   ├── inddata.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── meminfo.cpp
│   │   │   │   ├── mscat32.cpp
│   │   │   │   ├── mscat32.h
│   │   │   │   ├── mscatapi.cpp
│   │   │   │   ├── mscatctl.cpp
│   │   │   │   ├── mscatprv.h
│   │   │   │   ├── mscdfapi.cpp
│   │   │   │   ├── nameval.cpp
│   │   │   │   └── sources
│   │   │   ├── mssip32/
│   │   │   │   ├── cabinet.h
│   │   │   │   ├── global.hxx
│   │   │   │   ├── jvimage.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mssip32.cpp
│   │   │   │   ├── mssip32.h
│   │   │   │   ├── peimage2.cpp
│   │   │   │   ├── sipguids.h
│   │   │   │   ├── sipobj.cpp
│   │   │   │   ├── sipobj.hxx
│   │   │   │   ├── sipobjcb.cpp
│   │   │   │   ├── sipobjcb.hxx
│   │   │   │   ├── sipobjct.cpp
│   │   │   │   ├── sipobjct.hxx
│   │   │   │   ├── sipobjfl.cpp
│   │   │   │   ├── sipobjfl.hxx
│   │   │   │   ├── sipobjjv.cpp
│   │   │   │   ├── sipobjjv.hxx
│   │   │   │   ├── sipobjpe.cpp
│   │   │   │   ├── sipobjpe.hxx
│   │   │   │   ├── sipobjss.cpp
│   │   │   │   ├── sipobjss.hxx
│   │   │   │   └── sources
│   │   │   ├── performance/
│   │   │   │   ├── perftest/
│   │   │   │   │   ├── certs/
│   │   │   │   │   │   └── certs.sst
│   │   │   │   │   ├── catadd.cpp
│   │   │   │   │   ├── crypthash.cpp
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── perftest.cpp
│   │   │   │   │   ├── perftest.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── version.rc
│   │   │   │   │   ├── wvtcat.cpp
│   │   │   │   │   ├── wvtcert.cpp
│   │   │   │   │   └── wvtfile.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── doperf.cmd
│   │   │   │   └── initperf.cmd
│   │   │   ├── softpub/
│   │   │   │   ├── authcode.cpp
│   │   │   │   ├── callui.cpp
│   │   │   │   ├── certprov.cpp
│   │   │   │   ├── chainprv.cpp
│   │   │   │   ├── checks.cpp
│   │   │   │   ├── chkcert.cpp
│   │   │   │   ├── clnprov.cpp
│   │   │   │   ├── defusage.cpp
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── drvprov.cpp
│   │   │   │   ├── emailprv.cpp
│   │   │   │   ├── expapis.cpp
│   │   │   │   ├── global.hxx
│   │   │   │   ├── httpsprv.cpp
│   │   │   │   ├── initprov.cpp
│   │   │   │   ├── locals.h
│   │   │   │   ├── makefile
│   │   │   │   ├── msgprov.cpp
│   │   │   │   ├── offprov.cpp
│   │   │   │   ├── pertrust.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sigprov.cpp
│   │   │   │   ├── softpub.rc
│   │   │   │   ├── sources
│   │   │   │   ├── sphelper.cpp
│   │   │   │   ├── test.cpp
│   │   │   │   ├── trustdb.cpp
│   │   │   │   ├── trustdb.h
│   │   │   │   ├── trustdb.ico
│   │   │   │   └── trustdlg.cpp
│   │   │   ├── tests/
│   │   │   │   ├── catalogs/
│   │   │   │   │   ├── drvsign/
│   │   │   │   │   │   ├── good.inf
│   │   │   │   │   │   ├── msports.inf
│   │   │   │   │   │   ├── serialui.dll
│   │   │   │   │   │   └── win98drv.cat
│   │   │   │   │   ├── catdb1.cdf
│   │   │   │   │   ├── create.bat
│   │   │   │   │   ├── drv.cer
│   │   │   │   │   ├── drv.pvk
│   │   │   │   │   ├── drv.spc
│   │   │   │   │   ├── drvsign.cdf
│   │   │   │   │   ├── nosntest.cab
│   │   │   │   │   ├── publish.pvk
│   │   │   │   │   ├── publish.spc
│   │   │   │   │   ├── regress.cdf
│   │   │   │   │   ├── regress2.cdf
│   │   │   │   │   ├── signtest.cab
│   │   │   │   │   ├── test.cdf
│   │   │   │   │   ├── test.p7s
│   │   │   │   │   ├── test2.exe
│   │   │   │   │   └── testrev.exe
│   │   │   │   ├── catdbtst/
│   │   │   │   │   ├── a.dll
│   │   │   │   │   ├── b.dll
│   │   │   │   │   ├── c.dll
│   │   │   │   │   ├── d.dll
│   │   │   │   │   ├── e.dll
│   │   │   │   │   ├── f.dll
│   │   │   │   │   ├── g.dll
│   │   │   │   │   ├── h.dll
│   │   │   │   │   ├── testcat1.cat
│   │   │   │   │   ├── testcat2.cat
│   │   │   │   │   ├── testcat3.cat
│   │   │   │   │   ├── testcat4.cat
│   │   │   │   │   ├── testcat5.cat
│   │   │   │   │   └── testcat6.cat
│   │   │   │   ├── catver/
│   │   │   │   │   ├── 2!4!0!2129.cat
│   │   │   │   │   ├── 2!4!0!gt-2!4!90!lt.cat
│   │   │   │   │   ├── 2!4!0!gt-2!5!90!lt.cat
│   │   │   │   │   ├── 2!4!0!gt.cat
│   │   │   │   │   ├── 2!4!0!lt.cat
│   │   │   │   │   ├── 2!4!2-2!4!90.cat
│   │   │   │   │   ├── 2!4!gt.cat
│   │   │   │   │   ├── 2!4!lt.cat
│   │   │   │   │   ├── 2!4!x-2!5!x.cat
│   │   │   │   │   ├── 2!4!x.cat
│   │   │   │   │   ├── 2!5!0!2077-2!5!0!2127.cat
│   │   │   │   │   ├── 2!5!0!2077-2!5!0!2128.cat
│   │   │   │   │   ├── 2!5!0!2128.cat
│   │   │   │   │   ├── 2!5!0!2129.cat
│   │   │   │   │   ├── 2!5!0!gt.cat
│   │   │   │   │   ├── 2!5!0!lt.cat
│   │   │   │   │   ├── 2!5!0!x.cat
│   │   │   │   │   ├── 2!5!0.cat
│   │   │   │   │   ├── 2!5!gt.cat
│   │   │   │   │   ├── 2!5!lt.cat
│   │   │   │   │   ├── 2!5!x.cat
│   │   │   │   │   ├── cleancat.bat
│   │   │   │   │   ├── empty.cat
│   │   │   │   │   ├── hashapp.exe
│   │   │   │   │   └── msbroot.cer
│   │   │   │   ├── hshstrss/
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── hshstrss.cpp
│   │   │   │   │   ├── hshstrss.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── signing/
│   │   │   │   │   ├── bad/
│   │   │   │   │   │   ├── b_dig.cab
│   │   │   │   │   │   ├── b_dig.cla
│   │   │   │   │   │   ├── b_dig.dll
│   │   │   │   │   │   ├── b_dig.exe
│   │   │   │   │   │   ├── b_dig.ocx
│   │   │   │   │   │   ├── bad_sign.cab
│   │   │   │   │   │   ├── bad_sign.dll
│   │   │   │   │   │   ├── bad_sign.exe
│   │   │   │   │   │   ├── bad_sign.ocx
│   │   │   │   │   │   ├── badintct.exe
│   │   │   │   │   │   ├── bcrtsgn.dll
│   │   │   │   │   │   ├── bcrtsng.cla
│   │   │   │   │   │   ├── bfincrit.cab
│   │   │   │   │   │   ├── bs_name.exe
│   │   │   │   │   │   ├── btmcrtsg.cla
│   │   │   │   │   │   ├── cert_pcb.cab
│   │   │   │   │   │   ├── cert_pcb.cat
│   │   │   │   │   │   ├── cert_pcb.doc
│   │   │   │   │   │   ├── cert_pcb.exe
│   │   │   │   │   │   ├── fincrit.exe
│   │   │   │   │   │   ├── revoked.exe
│   │   │   │   │   │   ├── sig2_pcb.exe
│   │   │   │   │   │   ├── sig3_pcb.exe
│   │   │   │   │   │   ├── sig_pcb.cab
│   │   │   │   │   │   ├── sig_pcb.cat
│   │   │   │   │   │   ├── sig_pcb.doc
│   │   │   │   │   │   ├── sig_pcb.exe
│   │   │   │   │   │   ├── tscert.cab
│   │   │   │   │   │   ├── tscert.cat
│   │   │   │   │   │   ├── tscert.doc
│   │   │   │   │   │   └── tscert.exe
│   │   │   │   │   ├── good/
│   │   │   │   │   │   ├── 7f_302.exe
│   │   │   │   │   │   ├── b_ok.doc
│   │   │   │   │   │   ├── b_ok.exe
│   │   │   │   │   │   ├── b_ok.ppt
│   │   │   │   │   │   ├── b_ok.xls
│   │   │   │   │   │   ├── brill.cab
│   │   │   │   │   │   ├── good.cab
│   │   │   │   │   │   ├── good_pcb.cab
│   │   │   │   │   │   ├── good_pcb.cat
│   │   │   │   │   │   ├── good_pcb.exe
│   │   │   │   │   │   ├── signwold.exe
│   │   │   │   │   │   ├── timstamp.cab
│   │   │   │   │   │   └── wz_named.exe
│   │   │   │   │   └── unsigned/
│   │   │   │   │       ├── ctl3d.dll
│   │   │   │   │       ├── hdr1kfre.cab
│   │   │   │   │       ├── sip.doc
│   │   │   │   │       ├── unsign.cab
│   │   │   │   │       ├── unsigned.cab
│   │   │   │   │       ├── unsigned.cat
│   │   │   │   │       ├── unsigned.doc
│   │   │   │   │       └── unsigned.exe
│   │   │   │   ├── tcatdb/
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── starttst.bat
│   │   │   │   │   ├── tcatdb.cpp
│   │   │   │   │   ├── tcatdb.rc
│   │   │   │   │   └── version.rc
│   │   │   │   ├── tcbfile/
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcbfile.cpp
│   │   │   │   │   ├── tcbfile.rc
│   │   │   │   │   └── version.rc
│   │   │   │   ├── trstprov/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── testprov.cpp
│   │   │   │   │   ├── testprov.h
│   │   │   │   │   ├── tprov1.def
│   │   │   │   │   ├── tprov1.rc
│   │   │   │   │   └── wtoride.h
│   │   │   │   ├── wvtstrss/
│   │   │   │   │   ├── certs/
│   │   │   │   │   │   └── certs.sst
│   │   │   │   │   ├── bldcdf.cmd
│   │   │   │   │   ├── dtest.cat
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── version.rc
│   │   │   │   │   ├── wvtstrss.cpp
│   │   │   │   │   └── wvtstrss.rc
│   │   │   │   ├── copyfils.bat
│   │   │   │   ├── dirs
│   │   │   │   ├── grepout.bat
│   │   │   │   ├── mkregres.bat
│   │   │   │   ├── publish.pvk
│   │   │   │   ├── publish.spc
│   │   │   │   └── regress.bat
│   │   │   ├── tools/
│   │   │   │   ├── calchash/
│   │   │   │   │   ├── calchash.cpp
│   │   │   │   │   ├── calchash.h
│   │   │   │   │   ├── calchash.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── usage.h
│   │   │   │   │   └── version.rc
│   │   │   │   ├── catdbchk/
│   │   │   │   │   ├── catdbchk.cpp
│   │   │   │   │   ├── catdbchk.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── chckhash/
│   │   │   │   │   ├── chckhash.cpp
│   │   │   │   │   ├── chckhash.h
│   │   │   │   │   ├── chckhash.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── chktrust/
│   │   │   │   │   ├── chktrust.cpp
│   │   │   │   │   ├── chktrust.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── dumpcat/
│   │   │   │   │   ├── dumpcat.cpp
│   │   │   │   │   ├── dumpcat.h
│   │   │   │   │   ├── dumpcat.rc
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── iesetreg/
│   │   │   │   │   ├── iesetreg.cpp
│   │   │   │   │   ├── iesetreg.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── makecat/
│   │   │   │   │   ├── makecat.cpp
│   │   │   │   │   ├── makecat.h
│   │   │   │   │   ├── makecat.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── usage.h
│   │   │   │   │   └── version.rc
│   │   │   │   ├── makerootctl/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makerootctl.cpp
│   │   │   │   │   ├── makerootctl.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── mscrlrev/
│   │   │   │   │   ├── obj/
│   │   │   │   │   │   └── i386/
│   │   │   │   │   │       ├── mscrlrev.dll
│   │   │   │   │   │       └── mscrlrev.pdb
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mscrlrev.cpp
│   │   │   │   │   ├── mscrlrev.def
│   │   │   │   │   ├── mscrlrev.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── osacheck/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── osacheck.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── setreg/
│   │   │   │   │   ├── enablrvk.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── setreg.cpp
│   │   │   │   │   ├── setreg.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── updcat/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── updcat.cpp
│   │   │   │   │   └── updcat.rc
│   │   │   │   ├── updcrl/
│   │   │   │   │   ├── iexpress/
│   │   │   │   │   │   ├── crlupd.exe
│   │   │   │   │   │   ├── crlupd.inf
│   │   │   │   │   │   ├── crlupd.sed
│   │   │   │   │   │   ├── verisignpub.crl
│   │   │   │   │   │   └── verisignpub1.crl
│   │   │   │   │   ├── obj/
│   │   │   │   │   │   └── i386/
│   │   │   │   │   │       ├── updcrl.exe
│   │   │   │   │   │       └── updcrl.pdb
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── updcrl.cpp
│   │   │   │   │   └── updcrl.rc
│   │   │   │   ├── updroots/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── updroots.cpp
│   │   │   │   │   └── updroots.rc
│   │   │   │   └── dirs
│   │   │   ├── trustui/
│   │   │   │   ├── acui.cpp
│   │   │   │   ├── acuictl.cpp
│   │   │   │   ├── acuictl.h
│   │   │   │   ├── cert.ico
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── hand.cur
│   │   │   │   ├── iih.cpp
│   │   │   │   ├── iih.h
│   │   │   │   ├── lock.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── pertrust.h
│   │   │   │   ├── signed.bmp
│   │   │   │   ├── sources
│   │   │   │   ├── stdpch.h
│   │   │   │   ├── trustui.rc
│   │   │   │   ├── trustuir.h
│   │   │   │   ├── unsigned.bmp
│   │   │   │   ├── util.cpp
│   │   │   │   ├── util.h
│   │   │   │   ├── ver.h
│   │   │   │   └── version.rc
│   │   │   ├── utils/
│   │   │   │   ├── prs/
│   │   │   │   │   ├── prsparse/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── prsparse.cpp
│   │   │   │   │   │   ├── prsparse.rc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── list.txt
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── signfiles.bat
│   │   │   │   │   ├── startchk.bat
│   │   │   │   │   └── startsgn.bat
│   │   │   │   ├── stripqts/
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stripqts.cpp
│   │   │   │   │   ├── stripqts.rc
│   │   │   │   │   └── version.rc
│   │   │   │   └── dirs
│   │   │   ├── wintrust/
│   │   │   │   ├── certs/
│   │   │   │   │   ├── mstest1.h
│   │   │   │   │   ├── mstest2.h
│   │   │   │   │   └── mstestb1.h
│   │   │   │   ├── asn1.cmd
│   │   │   │   ├── catcache.cpp
│   │   │   │   ├── catcache.h
│   │   │   │   ├── certhlp.cpp
│   │   │   │   ├── certtrst.cpp
│   │   │   │   ├── chains.cpp
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── global.hxx
│   │   │   │   ├── locals.h
│   │   │   │   ├── makefile
│   │   │   │   ├── memory.cpp
│   │   │   │   ├── ossfunc.cpp
│   │   │   │   ├── ossfunc.h
│   │   │   │   ├── provider.cpp
│   │   │   │   ├── provload.cpp
│   │   │   │   ├── provload.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── storprov.cpp
│   │   │   │   ├── storprov.h
│   │   │   │   ├── trustapi.cpp
│   │   │   │   ├── usagedef.cpp
│   │   │   │   ├── version.rc
│   │   │   │   ├── wintrust.rc
│   │   │   │   ├── wintrust.src
│   │   │   │   ├── winvtrst.cpp
│   │   │   │   ├── wtasn.asn
│   │   │   │   ├── wtasn.c
│   │   │   │   ├── wtasn.h
│   │   │   │   ├── wthelper.cpp
│   │   │   │   └── wvtver1.cpp
│   │   │   └── dirs
│   │   ├── secstor/
│   │   │   ├── common/
│   │   │   │   ├── crt.cpp
│   │   │   │   ├── debug.c
│   │   │   │   ├── filemisc.c
│   │   │   │   ├── guidcnvt.c
│   │   │   │   ├── listbase.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── primitiv.cpp
│   │   │   │   ├── rules.cpp
│   │   │   │   ├── secmisc.c
│   │   │   │   └── sources
│   │   │   ├── csecstor/
│   │   │   │   ├── crt.cpp
│   │   │   │   ├── csecstor.cpp
│   │   │   │   ├── csecstor.rc
│   │   │   │   ├── csecstr1.cpp
│   │   │   │   ├── csecstr1.h
│   │   │   │   ├── defer.cpp
│   │   │   │   ├── defer.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pstorec.def
│   │   │   │   ├── pstorec.idl
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── dpapisvc/
│   │   │   │   ├── capiprim.cpp
│   │   │   │   ├── capiprim.h
│   │   │   │   ├── crypt32.cpp
│   │   │   │   ├── crypt32.h
│   │   │   │   ├── crypt32p.cpp
│   │   │   │   ├── crypt32p.h
│   │   │   │   ├── dpapi.cpp
│   │   │   │   ├── keybckup.cpp
│   │   │   │   ├── keybckup.h
│   │   │   │   ├── keycache.cpp
│   │   │   │   ├── keycache.h
│   │   │   │   ├── keyman.cpp
│   │   │   │   ├── keyman.h
│   │   │   │   ├── keysrv.cpp
│   │   │   │   ├── keysrv.h
│   │   │   │   ├── lnklist.cpp
│   │   │   │   ├── lnklist.h
│   │   │   │   ├── makefile
│   │   │   │   ├── memprot.h
│   │   │   │   ├── misc.cpp
│   │   │   │   ├── misc.h
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── recovery.cpp
│   │   │   │   ├── recovery.h
│   │   │   │   ├── session.cpp
│   │   │   │   ├── session.h
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── debug.h
│   │   │   │   ├── dispif.h
│   │   │   │   ├── dpapidbg.h
│   │   │   │   ├── filemisc.h
│   │   │   │   ├── guidcnvt.h
│   │   │   │   ├── keybur.h
│   │   │   │   ├── listbase.h
│   │   │   │   ├── loggit.h
│   │   │   │   ├── pmacros.h
│   │   │   │   ├── primitiv.h
│   │   │   │   ├── provif.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rules.h
│   │   │   │   ├── secmisc.h
│   │   │   │   ├── service.h
│   │   │   │   ├── spreg.h
│   │   │   │   └── testu.h
│   │   │   ├── prov/
│   │   │   │   ├── icon1.ico
│   │   │   │   ├── lnklist.cpp
│   │   │   │   ├── lnklist.h
│   │   │   │   ├── makefile
│   │   │   │   ├── migrate.cpp
│   │   │   │   ├── migrate.h
│   │   │   │   ├── misc.cpp
│   │   │   │   ├── misc.h
│   │   │   │   ├── passwd.cpp
│   │   │   │   ├── passwd.h
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── prov.cpp
│   │   │   │   ├── prov.h
│   │   │   │   ├── prov.rc
│   │   │   │   ├── provui.cpp
│   │   │   │   ├── provui.h
│   │   │   │   ├── psbase.def
│   │   │   │   ├── psbase.dll.manifest
│   │   │   │   ├── pstore.sld
│   │   │   │   ├── secure.cpp
│   │   │   │   ├── secure.h
│   │   │   │   ├── sources
│   │   │   │   ├── storage.cpp
│   │   │   │   ├── storage.h
│   │   │   │   ├── unsigned.bmp
│   │   │   │   ├── user.bmp
│   │   │   │   └── wmark.bmp
│   │   │   ├── svr/
│   │   │   │   ├── acl.cpp
│   │   │   │   ├── acl.h
│   │   │   │   ├── config.cpp
│   │   │   │   ├── cryptsvc.def
│   │   │   │   ├── dispif.cpp
│   │   │   │   ├── dynalink.c
│   │   │   │   ├── dynalink.h
│   │   │   │   ├── lnklist.cpp
│   │   │   │   ├── lnklist.h
│   │   │   │   ├── makefile
│   │   │   │   ├── module.c
│   │   │   │   ├── module.h
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── pstorsvc.def
│   │   │   │   ├── sacp.cpp
│   │   │   │   ├── sacs.rc
│   │   │   │   ├── service.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── tlhelp32.h
│   │   │   │   ├── winpw.c
│   │   │   │   └── winpw.h
│   │   │   └── dirs
│   │   ├── test/
│   │   │   ├── capi20/
│   │   │   │   ├── certtest/
│   │   │   │   │   ├── certtest.cpp
│   │   │   │   │   ├── certtest.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── pkcs8ex/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pkcs8ex.cpp
│   │   │   │   │   ├── pkcs8ex.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── pkcs8im/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pkcs8im.cpp
│   │   │   │   │   ├── pkcs8im.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── tcert/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcert.cpp
│   │   │   │   │   └── tcert.rc
│   │   │   │   ├── tcertper/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcertper.cpp
│   │   │   │   │   └── tcertper.rc
│   │   │   │   ├── tcertpro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcertpro.cpp
│   │   │   │   │   └── tcertpro.rc
│   │   │   │   ├── tchain/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tchain.cpp
│   │   │   │   │   └── tchain.rc
│   │   │   │   ├── tcopycer/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcopycer.cpp
│   │   │   │   │   └── tcopycer.rc
│   │   │   │   ├── tcrmsg/
│   │   │   │   │   ├── cert1.der
│   │   │   │   │   ├── cert2.der
│   │   │   │   │   ├── cert3.der
│   │   │   │   │   ├── content.der
│   │   │   │   │   ├── crl1.der
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── name.der
│   │   │   │   │   ├── recip1.der
│   │   │   │   │   ├── recip2.der
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcrmsg.cpp
│   │   │   │   │   └── tcrmsg.rc
│   │   │   │   ├── tcrobu/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcrobu.cpp
│   │   │   │   │   └── tcrobu.rc
│   │   │   │   ├── tctlfunc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tctlfunc.cpp
│   │   │   │   │   └── tctlfunc.rc
│   │   │   │   ├── tdecode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── req.req
│   │   │   │   │   ├── sign.new
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tdecode.cpp
│   │   │   │   │   ├── tdecode.h
│   │   │   │   │   ├── tdecode.rc
│   │   │   │   │   └── this.crt
│   │   │   │   ├── tdotoid/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tdotoid.cpp
│   │   │   │   │   └── tdotoid.rc
│   │   │   │   ├── teku/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── teku.cpp
│   │   │   │   │   └── teku.rc
│   │   │   │   ├── tencode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tencode.cpp
│   │   │   │   │   └── tencode.rc
│   │   │   │   ├── textstor/
│   │   │   │   │   ├── global.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── textstor.cpp
│   │   │   │   │   ├── textstor.def
│   │   │   │   │   └── textstor.rc
│   │   │   │   ├── tfindcer/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tfindcer.cpp
│   │   │   │   │   └── tfindcer.rc
│   │   │   │   ├── tfindclt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tfindclt.cpp
│   │   │   │   │   └── tfindclt.rc
│   │   │   │   ├── tfindctl/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tfindctl.cpp
│   │   │   │   │   └── tfindctl.rc
│   │   │   │   ├── tgetopus/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tgetopus.cpp
│   │   │   │   │   └── tgetopus.rc
│   │   │   │   ├── tkeyid/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tkeyid.cpp
│   │   │   │   │   └── tkeyid.rc
│   │   │   │   ├── toidfunc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── toidfunc.cpp
│   │   │   │   │   └── toidfunc.rc
│   │   │   │   ├── tprov/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tprov.cpp
│   │   │   │   │   └── tprov.rc
│   │   │   │   ├── tpvkdel/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tpvkdel.cpp
│   │   │   │   │   └── tpvkdel.rc
│   │   │   │   ├── tpvkload/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tpvkload.cpp
│   │   │   │   │   └── tpvkload.rc
│   │   │   │   ├── tpvksave/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tpvksave.cpp
│   │   │   │   │   └── tpvksave.rc
│   │   │   │   ├── trevfunc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── trevfunc.cpp
│   │   │   │   │   └── trevfunc.rc
│   │   │   │   ├── trootlist/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── testroot.stl
│   │   │   │   │   ├── testroot2.stl
│   │   │   │   │   ├── trootlist.cpp
│   │   │   │   │   └── trootlist.rc
│   │   │   │   ├── tsca/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tsca.cpp
│   │   │   │   │   └── tsca.rc
│   │   │   │   ├── tsstore/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tsstore.cpp
│   │   │   │   │   └── tsstore.rc
│   │   │   │   ├── tstgdir/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tstgdir.cpp
│   │   │   │   │   └── tstgdir.rc
│   │   │   │   ├── tstore/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tstore.cpp
│   │   │   │   │   └── tstore.rc
│   │   │   │   ├── tstore2/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tstore2.cpp
│   │   │   │   │   └── tstore2.rc
│   │   │   │   ├── tstore3/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tstore3.cpp
│   │   │   │   │   └── tstore3.rc
│   │   │   │   ├── tstore4/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tstore4.cpp
│   │   │   │   │   └── tstore4.rc
│   │   │   │   ├── tstore5/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tstore5.cpp
│   │   │   │   │   └── tstore5.rc
│   │   │   │   ├── ttrust/
│   │   │   │   │   ├── testfile/
│   │   │   │   │   │   ├── afterts.cab
│   │   │   │   │   │   ├── afterts2.cab
│   │   │   │   │   │   ├── b_dig.cab
│   │   │   │   │   │   ├── bad_sign.cab
│   │   │   │   │   │   ├── beforets.cab
│   │   │   │   │   │   ├── beforets2.cab
│   │   │   │   │   │   ├── client.cab
│   │   │   │   │   │   ├── client.cer
│   │   │   │   │   │   ├── client.spc
│   │   │   │   │   │   ├── comasind.cab
│   │   │   │   │   │   ├── comca.cer
│   │   │   │   │   │   ├── comca.spc
│   │   │   │   │   │   ├── comcsca.cer
│   │   │   │   │   │   ├── comcsiss.cab
│   │   │   │   │   │   ├── comend.cer
│   │   │   │   │   │   ├── comend.spc
│   │   │   │   │   │   ├── comend2.cer
│   │   │   │   │   │   ├── comend2.spc
│   │   │   │   │   │   ├── comend3.cer
│   │   │   │   │   │   ├── comend3.spc
│   │   │   │   │   │   ├── comend3a.cer
│   │   │   │   │   │   ├── comend4.cer
│   │   │   │   │   │   ├── comend4.spc
│   │   │   │   │   │   ├── comend5.cer
│   │   │   │   │   │   ├── comend5.spc
│   │   │   │   │   │   ├── comend6.cer
│   │   │   │   │   │   ├── comend6.spc
│   │   │   │   │   │   ├── csascom.cab
│   │   │   │   │   │   ├── csasind.cab
│   │   │   │   │   │   ├── csca.cer
│   │   │   │   │   │   ├── csend.cer
│   │   │   │   │   │   ├── csissue.cab
│   │   │   │   │   │   ├── dss.cab
│   │   │   │   │   │   ├── dss.pvk
│   │   │   │   │   │   ├── dss.spc
│   │   │   │   │   │   ├── dss.stl
│   │   │   │   │   │   ├── dssca.cer
│   │   │   │   │   │   ├── dssend.cer
│   │   │   │   │   │   ├── dssin.cab
│   │   │   │   │   │   ├── dssin.spc
│   │   │   │   │   │   ├── dssin.stl
│   │   │   │   │   │   ├── dssinca.cer
│   │   │   │   │   │   ├── dssinend.cer
│   │   │   │   │   │   ├── dssroot.cer
│   │   │   │   │   │   ├── dsstopca.cer
│   │   │   │   │   │   ├── email.cab
│   │   │   │   │   │   ├── email.cer
│   │   │   │   │   │   ├── end.spc
│   │   │   │   │   │   ├── end2.cer
│   │   │   │   │   │   ├── expired.cer
│   │   │   │   │   │   ├── indascom.cab
│   │   │   │   │   │   ├── indasind.cab
│   │   │   │   │   │   ├── indca.cer
│   │   │   │   │   │   ├── indca.spc
│   │   │   │   │   │   ├── indcsca.cer
│   │   │   │   │   │   ├── indcsiss.cab
│   │   │   │   │   │   ├── indend.cer
│   │   │   │   │   │   ├── indend.spc
│   │   │   │   │   │   ├── indissue.cab
│   │   │   │   │   │   ├── lifetime.cab
│   │   │   │   │   │   ├── msroot01.cer
│   │   │   │   │   │   ├── notend.cab
│   │   │   │   │   │   ├── pathlen.cab
│   │   │   │   │   │   ├── saferca.cer
│   │   │   │   │   │   ├── saferconst.cab
│   │   │   │   │   │   ├── saferconst.cer
│   │   │   │   │   │   ├── saferconst2.cab
│   │   │   │   │   │   ├── saferdisallowed.cab
│   │   │   │   │   │   ├── saferdisallowed.cer
│   │   │   │   │   │   ├── saferfull.cab
│   │   │   │   │   │   ├── saferfull.cer
│   │   │   │   │   │   ├── saferfull2.cab
│   │   │   │   │   │   ├── saferfull3.cab
│   │   │   │   │   │   ├── saferroot.cer
│   │   │   │   │   │   ├── saferuntrusted.cab
│   │   │   │   │   │   ├── saferuntrusted.cer
│   │   │   │   │   │   ├── saferuntrusted2.cab
│   │   │   │   │   │   ├── saferuser.cab
│   │   │   │   │   │   ├── saferuser.cer
│   │   │   │   │   │   ├── saferuser2.cab
│   │   │   │   │   │   ├── server.cer
│   │   │   │   │   │   ├── sgc.cer
│   │   │   │   │   │   ├── sgcnet.cer
│   │   │   │   │   │   ├── timenest.cer
│   │   │   │   │   │   ├── timestmp.dll
│   │   │   │   │   │   ├── torg2.cab
│   │   │   │   │   │   └── tscert.cab
│   │   │   │   │   ├── hashexample.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ttrust.cpp
│   │   │   │   │   ├── ttrust.rc
│   │   │   │   │   └── wvtexample.cpp
│   │   │   │   ├── turlread/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── turlread.cpp
│   │   │   │   │   └── turlread.rc
│   │   │   │   ├── tx500str/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tx500str.cpp
│   │   │   │   │   └── tx500str.rc
│   │   │   │   ├── txenrol/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── txenrol.cpp
│   │   │   │   │   └── txenrol.rc
│   │   │   │   ├── agency.pvk
│   │   │   │   ├── apppolicy.cer
│   │   │   │   ├── apppolicy2.cer
│   │   │   │   ├── bad7f1.cab
│   │   │   │   ├── bad7f2.cab
│   │   │   │   ├── bad7f3.cab
│   │   │   │   ├── badder.cer
│   │   │   │   ├── ber1.cer
│   │   │   │   ├── ber2.cer
│   │   │   │   ├── ber3.cer
│   │   │   │   ├── der.cer
│   │   │   │   ├── dirs
│   │   │   │   ├── dss1024.cer
│   │   │   │   ├── dss512.cer
│   │   │   │   ├── dss768.cer
│   │   │   │   ├── foo.p10
│   │   │   │   ├── hallo.exe
│   │   │   │   ├── hollo.exe
│   │   │   │   ├── hullo.exe
│   │   │   │   ├── noenv.msg
│   │   │   │   ├── noenv2.msg
│   │   │   │   ├── noenv3.msg
│   │   │   │   ├── nokeyclt.sst
│   │   │   │   ├── pkcs8tst.pkcs8
│   │   │   │   ├── pub.pvk
│   │   │   │   ├── regress.bat
│   │   │   │   ├── rooto.cer
│   │   │   │   ├── setup.bat
│   │   │   │   ├── signdlls.bat
│   │   │   │   ├── softkey.pvk
│   │   │   │   ├── softkey.spc
│   │   │   │   ├── softkey1.pvk
│   │   │   │   ├── softkey1.spc
│   │   │   │   ├── tcab.cab
│   │   │   │   ├── tdecode1.cer
│   │   │   │   ├── tdecode2.cer
│   │   │   │   ├── tdecode3.spc
│   │   │   │   ├── tdecode4.cer
│   │   │   │   ├── tdecode5.spc
│   │   │   │   ├── tdll.dll
│   │   │   │   ├── test.pvk
│   │   │   │   ├── testdelta.bat
│   │   │   │   ├── testsslroot.cer
│   │   │   │   ├── texe.exe
│   │   │   │   ├── torg.cla
│   │   │   │   ├── torg2.cab
│   │   │   │   ├── torgpe.exe
│   │   │   │   ├── unicode64.cer
│   │   │   │   ├── unicode64a.cer
│   │   │   │   ├── unicode64b.cer
│   │   │   │   ├── vsclass2ca.cer
│   │   │   │   ├── vsclass3ca.cer
│   │   │   │   ├── vsgood.cer
│   │   │   │   └── vsrevoke.cer
│   │   │   ├── passrec/
│   │   │   │   ├── makefile
│   │   │   │   ├── passrec.c
│   │   │   │   ├── passrec.rc
│   │   │   │   ├── sources
│   │   │   │   └── systok.cpp
│   │   │   └── dirs
│   │   ├── ui/
│   │   │   ├── cryptext/
│   │   │   │   ├── _certificate_ui_extensions_component_description.htm
│   │   │   │   ├── certmgr.msc
│   │   │   │   ├── cryptext.cpp
│   │   │   │   ├── cryptext.idl
│   │   │   │   ├── cryptext.rc
│   │   │   │   ├── cryptext.src
│   │   │   │   ├── cryptextps.def
│   │   │   │   ├── cryptpko.cpp
│   │   │   │   ├── cryptpko.h
│   │   │   │   ├── cryptpko.rgs
│   │   │   │   ├── cryptsig.cpp
│   │   │   │   ├── cryptsig.h
│   │   │   │   ├── cryptsig.rgs
│   │   │   │   ├── exthlpr.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── private.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── cryptui/
│   │   │   │   ├── res/
│   │   │   │   │   ├── backcert.bmp
│   │   │   │   │   ├── backctl.bmp
│   │   │   │   │   ├── backsign.bmp
│   │   │   │   │   ├── bullet.rtf
│   │   │   │   │   ├── ca.bmp
│   │   │   │   │   ├── ca.ico
│   │   │   │   │   ├── catbad.ico
│   │   │   │   │   ├── catex.ico
│   │   │   │   │   ├── catgood.ico
│   │   │   │   │   ├── cert.bmp
│   │   │   │   │   ├── cert.ico
│   │   │   │   │   ├── certbg_c.bmp
│   │   │   │   │   ├── certmgr.ico
│   │   │   │   │   ├── chcklist.bmp
│   │   │   │   │   ├── codsign1.rtf
│   │   │   │   │   ├── codsign2.rtf
│   │   │   │   │   ├── cross.bmp
│   │   │   │   │   ├── ctlsign.rtf
│   │   │   │   │   ├── digsigbd.ico
│   │   │   │   │   ├── digsigex.ico
│   │   │   │   │   ├── digsiggd.ico
│   │   │   │   │   ├── efs.rtf
│   │   │   │   │   ├── email1.rtf
│   │   │   │   │   ├── email2.rtf
│   │   │   │   │   ├── email3.rtf
│   │   │   │   │   ├── errorfre.rtf
│   │   │   │   │   ├── exclamat.bmp
│   │   │   │   │   ├── exclcert.ico
│   │   │   │   │   ├── exctlist.ico
│   │   │   │   │   ├── folder.bmp
│   │   │   │   │   ├── hand.cur
│   │   │   │   │   ├── indcdsgn.rtf
│   │   │   │   │   ├── info.ico
│   │   │   │   │   ├── ipsec.rtf
│   │   │   │   │   ├── minicert.bmp
│   │   │   │   │   ├── pfx.ico
│   │   │   │   │   ├── pkey.bmp
│   │   │   │   │   ├── proplist.bmp
│   │   │   │   │   ├── protect1.bmp
│   │   │   │   │   ├── protect2.bmp
│   │   │   │   │   ├── protect3.bmp
│   │   │   │   │   ├── quest.bmp
│   │   │   │   │   ├── revcert.ico
│   │   │   │   │   ├── revtlist.ico
│   │   │   │   │   ├── rlist.ico
│   │   │   │   │   ├── rvkdcert.bmp
│   │   │   │   │   ├── seal.bmp
│   │   │   │   │   ├── sgc.rtf
│   │   │   │   │   ├── svrauth1.rtf
│   │   │   │   │   ├── svrauth2.rtf
│   │   │   │   │   ├── tick.bmp
│   │   │   │   │   ├── timestmp.rtf
│   │   │   │   │   ├── tlist.ico
│   │   │   │   │   ├── trusttre.bmp
│   │   │   │   │   └── virus.rtf
│   │   │   │   ├── _certificate_ui_component_description.htm
│   │   │   │   ├── catalog.cpp
│   │   │   │   ├── ccertbmp.cpp
│   │   │   │   ├── ccertbmp.h
│   │   │   │   ├── certificate_ui_extensions_{ba65dfdc-fc91-4286-b398-e680bf1ae68e}.sld
│   │   │   │   ├── certificate_ui_{f5a6d094-3075-4c7f-b5bc-3eaa7cc11962}.sld
│   │   │   │   ├── convutil.cpp
│   │   │   │   ├── cps.cpp
│   │   │   │   ├── crlgen.cpp
│   │   │   │   ├── crlrlist.cpp
│   │   │   │   ├── cryptui.def
│   │   │   │   ├── cryptui.manifest
│   │   │   │   ├── cryptui.rc
│   │   │   │   ├── cryptuiapi.cpp
│   │   │   │   ├── ctlgen.cpp
│   │   │   │   ├── ctltlist.cpp
│   │   │   │   ├── cvdetail.cpp
│   │   │   │   ├── cvgen.cpp
│   │   │   │   ├── cvhrchy.cpp
│   │   │   │   ├── demand.cpp
│   │   │   │   ├── demand.h
│   │   │   │   ├── disputil.cpp
│   │   │   │   ├── frmtutil.cpp
│   │   │   │   ├── gettrst.cpp
│   │   │   │   ├── global.hxx
│   │   │   │   ├── internal.h
│   │   │   │   ├── linkutil.cpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── property.cpp
│   │   │   │   ├── pwdui.c
│   │   │   │   ├── pwdui.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── selcert.cpp
│   │   │   │   ├── selstore.cpp
│   │   │   │   ├── signadv.cpp
│   │   │   │   ├── signgen.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── trust.cpp
│   │   │   │   ├── uihlpr.cpp
│   │   │   │   ├── usagutil.cpp
│   │   │   │   ├── util.cpp
│   │   │   │   ├── version.rc
│   │   │   │   ├── view.cpp
│   │   │   │   └── viewsigs.cpp
│   │   │   ├── wizards/
│   │   │   │   ├── buildctl.cpp
│   │   │   │   ├── buildctl.h
│   │   │   │   ├── cautil.cpp
│   │   │   │   ├── cautil.h
│   │   │   │   ├── certdsmanager.cpp
│   │   │   │   ├── certdsmanager.h
│   │   │   │   ├── certrequester.cpp
│   │   │   │   ├── certrequester.h
│   │   │   │   ├── certrequestercontext.cpp
│   │   │   │   ├── certrequestercontext.h
│   │   │   │   ├── dragdrop.c
│   │   │   │   ├── dragdrop.h
│   │   │   │   ├── droptrgt.cpp
│   │   │   │   ├── export.cpp
│   │   │   │   ├── import.cpp
│   │   │   │   ├── import.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mgrcert.cpp
│   │   │   │   ├── mgrcert.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── selca.cpp
│   │   │   │   ├── selca.h
│   │   │   │   ├── signing.cpp
│   │   │   │   ├── signpvk.h
│   │   │   │   ├── sources
│   │   │   │   ├── wizards.cpp
│   │   │   │   ├── wizards.rc
│   │   │   │   ├── wzrdhlp.cpp
│   │   │   │   └── wzrdpvk.h
│   │   │   └── dirs
│   │   └── dirs
│   ├── csps/
│   │   ├── cryptoflex/
│   │   │   ├── scardlib/
│   │   │   │   ├── buffers.cpp
│   │   │   │   ├── buffers.h
│   │   │   │   ├── clbmisc.h
│   │   │   │   ├── dynarray.h
│   │   │   │   ├── handles.h
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.cpp
│   │   │   │   ├── noncom.cpp
│   │   │   │   ├── noncom.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── registry.h
│   │   │   │   ├── scardlib.h
│   │   │   │   ├── sources
│   │   │   │   ├── text.cpp
│   │   │   │   └── text.h
│   │   │   ├── slbcci/
│   │   │   │   ├── acard.cpp
│   │   │   │   ├── acard.h
│   │   │   │   ├── acert.cpp
│   │   │   │   ├── acert.h
│   │   │   │   ├── acont.cpp
│   │   │   │   ├── acont.h
│   │   │   │   ├── aconthelp.h
│   │   │   │   ├── adataobj.cpp
│   │   │   │   ├── adataobj.h
│   │   │   │   ├── akeypair.cpp
│   │   │   │   ├── akeypair.h
│   │   │   │   ├── aprikey.cpp
│   │   │   │   ├── aprikey.h
│   │   │   │   ├── apublickey.cpp
│   │   │   │   ├── apublickey.h
│   │   │   │   ├── archivedvalue.h
│   │   │   │   ├── autobuildcount.h
│   │   │   │   ├── azipvalue.cpp
│   │   │   │   ├── azipvalue.h
│   │   │   │   ├── card.cpp
│   │   │   │   ├── cardinfo.cpp
│   │   │   │   ├── cardinfo.h
│   │   │   │   ├── ccicard.h
│   │   │   │   ├── ccicert.h
│   │   │   │   ├── ccicont.h
│   │   │   │   ├── ccidataobj.h
│   │   │   │   ├── cciexc.h
│   │   │   │   ├── ccikeypair.h
│   │   │   │   ├── cciprikey.h
│   │   │   │   ├── ccipubkey.h
│   │   │   │   ├── cert.cpp
│   │   │   │   ├── certificateinforecord.cpp
│   │   │   │   ├── certificateinforecord.h
│   │   │   │   ├── container.cpp
│   │   │   │   ├── containerinforecord.cpp
│   │   │   │   ├── containerinforecord.h
│   │   │   │   ├── cryptfctry.cpp
│   │   │   │   ├── cryptfctry.h
│   │   │   │   ├── cryptobj.cpp
│   │   │   │   ├── cryptobj.h
│   │   │   │   ├── dataobject.cpp
│   │   │   │   ├── dataobjectinforecord.cpp
│   │   │   │   ├── dataobjectinforecord.h
│   │   │   │   ├── exception.cpp
│   │   │   │   ├── keypair.cpp
│   │   │   │   ├── kpcont.h
│   │   │   │   ├── makefile
│   │   │   │   ├── methodhelp.h
│   │   │   │   ├── nowarning.h
│   │   │   │   ├── objectinfofile.cpp
│   │   │   │   ├── objectinfofile.h
│   │   │   │   ├── objectinforecord.cpp
│   │   │   │   ├── objectinforecord.h
│   │   │   │   ├── prikeyinforecord.cpp
│   │   │   │   ├── prikeyinforecord.h
│   │   │   │   ├── privatekey.cpp
│   │   │   │   ├── protcrypt.cpp
│   │   │   │   ├── protcrypt.h
│   │   │   │   ├── pubkeyinforecord.cpp
│   │   │   │   ├── pubkeyinforecord.h
│   │   │   │   ├── publickey.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── slbarch.h
│   │   │   │   ├── slbcci.cpp
│   │   │   │   ├── slbcci.h
│   │   │   │   ├── slbcci.rc
│   │   │   │   ├── sources
│   │   │   │   ├── symboltable.cpp
│   │   │   │   ├── symboltable.h
│   │   │   │   ├── transactionwrap.cpp
│   │   │   │   ├── transactionwrap.h
│   │   │   │   ├── v1card.cpp
│   │   │   │   ├── v1card.h
│   │   │   │   ├── v1cert.cpp
│   │   │   │   ├── v1cert.h
│   │   │   │   ├── v1cont.cpp
│   │   │   │   ├── v1cont.h
│   │   │   │   ├── v1contrec.cpp
│   │   │   │   ├── v1contrec.h
│   │   │   │   ├── v1keypair.cpp
│   │   │   │   ├── v1keypair.h
│   │   │   │   ├── v1paths.cpp
│   │   │   │   ├── v1paths.h
│   │   │   │   ├── v1prikey.cpp
│   │   │   │   ├── v1prikey.h
│   │   │   │   ├── v1pubkey.cpp
│   │   │   │   ├── v1pubkey.h
│   │   │   │   ├── v2card.cpp
│   │   │   │   ├── v2card.h
│   │   │   │   ├── v2cert.cpp
│   │   │   │   ├── v2cert.h
│   │   │   │   ├── v2cont.cpp
│   │   │   │   ├── v2cont.h
│   │   │   │   ├── v2dataobj.cpp
│   │   │   │   ├── v2dataobj.h
│   │   │   │   ├── v2keypair.cpp
│   │   │   │   ├── v2keypair.h
│   │   │   │   ├── v2prikey.cpp
│   │   │   │   ├── v2prikey.h
│   │   │   │   ├── v2pubkey.cpp
│   │   │   │   └── v2pubkey.h
│   │   │   ├── slbcrc/
│   │   │   │   ├── autobuildcount.h
│   │   │   │   ├── crc32.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── slbcrc.rc
│   │   │   │   ├── slbcrc32.h
│   │   │   │   └── sources
│   │   │   ├── slbcsp/
│   │   │   │   ├── accesstok.cpp
│   │   │   │   ├── accesstok.h
│   │   │   │   ├── acntrfinder.cpp
│   │   │   │   ├── acntrfinder.h
│   │   │   │   ├── acntrkey.cpp
│   │   │   │   ├── acntrkey.h
│   │   │   │   ├── acntrreg.cpp
│   │   │   │   ├── acntrreg.h
│   │   │   │   ├── adptvcntr.cpp
│   │   │   │   ├── alignedblob.cpp
│   │   │   │   ├── alignedblob.h
│   │   │   │   ├── autobuildcount.h
│   │   │   │   ├── autoreg.cpp
│   │   │   │   ├── auxcontext.cpp
│   │   │   │   ├── auxcontext.h
│   │   │   │   ├── auxhash.cpp
│   │   │   │   ├── auxhash.h
│   │   │   │   ├── blob.cpp
│   │   │   │   ├── blob.h
│   │   │   │   ├── cachingobj.cpp
│   │   │   │   ├── cachingobj.h
│   │   │   │   ├── cardctx.cpp
│   │   │   │   ├── cardctxreg.cpp
│   │   │   │   ├── cardctxreg.h
│   │   │   │   ├── cardenum.cpp
│   │   │   │   ├── cardenum.h
│   │   │   │   ├── cardfinder.cpp
│   │   │   │   ├── cardfinder.h
│   │   │   │   ├── certificateextensions.cpp
│   │   │   │   ├── certificateextensions.h
│   │   │   │   ├── cntrenum.cpp
│   │   │   │   ├── cntrenum.h
│   │   │   │   ├── cntrfinder.cpp
│   │   │   │   ├── cntrfinder.h
│   │   │   │   ├── container.cpp
│   │   │   │   ├── container.h
│   │   │   │   ├── cryptctx.cpp
│   │   │   │   ├── cryptctx.h
│   │   │   │   ├── cspec.cpp
│   │   │   │   ├── cspec.h
│   │   │   │   ├── cspi.cpp
│   │   │   │   ├── cspi.h
│   │   │   │   ├── cspprofile.cpp
│   │   │   │   ├── cspprofile.h
│   │   │   │   ├── dialogbox.cpp
│   │   │   │   ├── dialogbox.h
│   │   │   │   ├── encodedmsg.cpp
│   │   │   │   ├── encodedmsg.h
│   │   │   │   ├── exceptioncontext.cpp
│   │   │   │   ├── exceptioncontext.h
│   │   │   │   ├── forcelib.h
│   │   │   │   ├── guard.h
│   │   │   │   ├── guarded.h
│   │   │   │   ├── hadptvcntr.cpp
│   │   │   │   ├── hadptvcntr.h
│   │   │   │   ├── hashctx.cpp
│   │   │   │   ├── hashctx.h
│   │   │   │   ├── hashmd2.cpp
│   │   │   │   ├── hashmd2.h
│   │   │   │   ├── hashmd4.cpp
│   │   │   │   ├── hashmd4.h
│   │   │   │   ├── hashmd5.cpp
│   │   │   │   ├── hashmd5.h
│   │   │   │   ├── hashsha1.cpp
│   │   │   │   ├── hashsha1.h
│   │   │   │   ├── hashshamd5.cpp
│   │   │   │   ├── hashshamd5.h
│   │   │   │   ├── hcardctx.cpp
│   │   │   │   ├── hcardctx.h
│   │   │   │   ├── hscardctx.cpp
│   │   │   │   ├── hscardctx.h
│   │   │   │   ├── ilogintask.cpp
│   │   │   │   ├── ilogintask.h
│   │   │   │   ├── keycontext.cpp
│   │   │   │   ├── keycontext.h
│   │   │   │   ├── keylimits.h
│   │   │   │   ├── lockable.cpp
│   │   │   │   ├── lockable.h
│   │   │   │   ├── loginctx.cpp
│   │   │   │   ├── loginctx.h
│   │   │   │   ├── loginid.h
│   │   │   │   ├── logintask.cpp
│   │   │   │   ├── logintask.h
│   │   │   │   ├── makefile
│   │   │   │   ├── maputility.h
│   │   │   │   ├── masterlock.cpp
│   │   │   │   ├── masterlock.h
│   │   │   │   ├── mskeyblob.cpp
│   │   │   │   ├── mskeyblob.h
│   │   │   │   ├── msrsakb.cpp
│   │   │   │   ├── msrsakb.h
│   │   │   │   ├── msrsaprikb.cpp
│   │   │   │   ├── msrsaprikb.h
│   │   │   │   ├── msrsapubkb.cpp
│   │   │   │   ├── msrsapubkb.h
│   │   │   │   ├── multistrz.cpp
│   │   │   │   ├── multistrz.h
│   │   │   │   ├── nilogintsk.cpp
│   │   │   │   ├── nilogintsk.h
│   │   │   │   ├── nowarning.h
│   │   │   │   ├── pkcs11attr.cpp
│   │   │   │   ├── pkcs11attr.h
│   │   │   │   ├── procedural.h
│   │   │   │   ├── promptuser.cpp
│   │   │   │   ├── promptuser.h
│   │   │   │   ├── pswddlg.cpp
│   │   │   │   ├── pswddlg.h
│   │   │   │   ├── pubkeyctx.cpp
│   │   │   │   ├── pubkeyctx.h
│   │   │   │   ├── publickeyhelper.cpp
│   │   │   │   ├── publickeyhelper.h
│   │   │   │   ├── registrar.h
│   │   │   │   ├── registry.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── retainable.cpp
│   │   │   │   ├── retainable.h
│   │   │   │   ├── retained.h
│   │   │   │   ├── rsakey.cpp
│   │   │   │   ├── rsakey.h
│   │   │   │   ├── rsakpgen.cpp
│   │   │   │   ├── rsakpgen.h
│   │   │   │   ├── rsrcctrlr.h
│   │   │   │   ├── securable.cpp
│   │   │   │   ├── securable.h
│   │   │   │   ├── secured.h
│   │   │   │   ├── seskeyctx.cpp
│   │   │   │   ├── seskeyctx.h
│   │   │   │   ├── slbcsp.cpp
│   │   │   │   ├── slbcsp.def
│   │   │   │   ├── slbcsp.h
│   │   │   │   ├── slbcsp.rc
│   │   │   │   ├── slbcsp.rc2
│   │   │   │   ├── slbcsp.sig
│   │   │   │   ├── slbkeystruct.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── stresource.cpp
│   │   │   │   ├── stresource.h
│   │   │   │   ├── uuid.cpp
│   │   │   │   └── uuid.h
│   │   │   ├── slbiop/
│   │   │   │   ├── accesscard.cpp
│   │   │   │   ├── accesscard.h
│   │   │   │   ├── autobuildcount.h
│   │   │   │   ├── cryptocard.cpp
│   │   │   │   ├── cryptocard.h
│   │   │   │   ├── dllsymdefn.h
│   │   │   │   ├── exception.cpp
│   │   │   │   ├── filepath.cpp
│   │   │   │   ├── filepath.h
│   │   │   │   ├── iop.cpp
│   │   │   │   ├── iop.h
│   │   │   │   ├── iopexc.h
│   │   │   │   ├── ioplock.cpp
│   │   │   │   ├── ioplock.h
│   │   │   │   ├── ioppriblob.h
│   │   │   │   ├── ioppubblob.h
│   │   │   │   ├── keyblobhlp.cpp
│   │   │   │   ├── lockwrap.cpp
│   │   │   │   ├── lockwrap.h
│   │   │   │   ├── makefile
│   │   │   │   ├── marker.cpp
│   │   │   │   ├── marker.h
│   │   │   │   ├── nowarning.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── securityattributes.cpp
│   │   │   │   ├── securityattributes.h
│   │   │   │   ├── sharedmarker.cpp
│   │   │   │   ├── sharedmarker.h
│   │   │   │   ├── slbiop.def
│   │   │   │   ├── slbiop.rc
│   │   │   │   ├── smartcard.cpp
│   │   │   │   ├── smartcard.h
│   │   │   │   ├── sources
│   │   │   │   ├── statusword.h
│   │   │   │   ├── unknowncard.cpp
│   │   │   │   └── unknowncard.h
│   │   │   ├── slbmodver/
│   │   │   │   ├── autobuildcount.h
│   │   │   │   ├── makefile
│   │   │   │   ├── modver.cpp
│   │   │   │   ├── slbmodver.h
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   ├── slbpki/
│   │   │   │   ├── autobuildcount.h
│   │   │   │   ├── beroctet.cpp
│   │   │   │   ├── exception.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pkiberoctet.h
│   │   │   │   ├── pkiexc.h
│   │   │   │   ├── pkiwinregcertstore.h
│   │   │   │   ├── pkix509cert.h
│   │   │   │   ├── sources
│   │   │   │   ├── winregcertstore.cpp
│   │   │   │   └── x509cert.cpp
│   │   │   ├── slbrccsp/
│   │   │   │   ├── autobuildcount.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── slb_logo.bmp
│   │   │   │   ├── slbrccsp.cpp
│   │   │   │   ├── slbrccsp.h
│   │   │   │   ├── slbrccsp.rc
│   │   │   │   ├── slbrccsp.rc2
│   │   │   │   └── sources
│   │   │   ├── slbrefcnt/
│   │   │   │   ├── autobuildcount.h
│   │   │   │   ├── makefile
│   │   │   │   ├── rcobject.cpp
│   │   │   │   ├── slbgrcptr.h
│   │   │   │   ├── slbrccomp.h
│   │   │   │   ├── slbrcobj.h
│   │   │   │   ├── slbrcptr.h
│   │   │   │   └── sources
│   │   │   ├── slbscu/
│   │   │   │   ├── autobuildcount.h
│   │   │   │   ├── dllsymdefn.h
│   │   │   │   ├── exception.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── osexc.cpp
│   │   │   │   ├── scuarrayp.h
│   │   │   │   ├── scucast.h
│   │   │   │   ├── scudbgtracer.h
│   │   │   │   ├── scuexc.h
│   │   │   │   ├── scuexchelp.h
│   │   │   │   ├── scuosexc.h
│   │   │   │   ├── scuosversion.h
│   │   │   │   ├── scurcversion.h
│   │   │   │   └── sources
│   │   │   ├── slbzip/
│   │   │   │   ├── autobuildcount.h
│   │   │   │   ├── bits.cpp
│   │   │   │   ├── comppriv.h
│   │   │   │   ├── comppub.h
│   │   │   │   ├── compress.cpp
│   │   │   │   ├── deflate.cpp
│   │   │   │   ├── inflate.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── slbzip.cpp
│   │   │   │   ├── slbzip.h
│   │   │   │   ├── sources
│   │   │   │   ├── trees.cpp
│   │   │   │   ├── unzip.cpp
│   │   │   │   ├── util.cpp
│   │   │   │   └── zip.cpp
│   │   │   └── dirs
│   │   ├── gemsafe/
│   │   │   ├── gemcomp/
│   │   │   │   ├── ccdef.h
│   │   │   │   ├── compalg.c
│   │   │   │   ├── compcert.c
│   │   │   │   ├── gmem.c
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── gpkcsp/
│   │   │   │   ├── autoreg.cpp
│   │   │   │   ├── cspwrap.cpp
│   │   │   │   ├── debug.c
│   │   │   │   ├── gpkcsp.cpp
│   │   │   │   ├── gpkcsp.def
│   │   │   │   ├── gpkcsp.h
│   │   │   │   ├── gpkcsp.mac
│   │   │   │   ├── gpkcsp.rc
│   │   │   │   ├── gpkcsp.sig
│   │   │   │   ├── gpkgui.c
│   │   │   │   ├── gpkgui.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── gpkrsrc/
│   │   │   │   ├── dict_002.bin
│   │   │   │   ├── gpkrsrc.c
│   │   │   │   ├── gpkrsrc.rc
│   │   │   │   ├── gpkrsrc.rc2
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.hm
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── ac.h
│   │   │   │   ├── compcert.h
│   │   │   │   └── gmem.h
│   │   │   └── dirs
│   │   ├── infineon/
│   │   │   ├── dirs
│   │   │   └── instcsp.cmd
│   │   ├── pincache/
│   │   │   ├── makefile
│   │   │   ├── pincache.c
│   │   │   ├── pincache.h
│   │   │   └── sources
│   │   ├── wfsccsp/
│   │   │   ├── carddefs.h
│   │   │   ├── cspcache.c
│   │   │   ├── cspcache.h
│   │   │   ├── cspdefs.h
│   │   │   ├── enroll.txt
│   │   │   ├── logon.txt
│   │   │   ├── signdata.txt
│   │   │   └── winpwrdsc.doc
│   │   ├── dirs
│   │   ├── smart_card_csp_component_description.htm
│   │   └── smart_card_csps.sld
│   ├── dsrole/
│   │   ├── client/
│   │   │   ├── dssetup.rc
│   │   │   ├── dssetup_c_stub.c
│   │   │   ├── makefile
│   │   │   ├── rpcapi.c
│   │   │   └── sources
│   │   ├── idl/
│   │   │   ├── dssetimp.idl
│   │   │   ├── dssetup.acf
│   │   │   ├── dssetup.idl
│   │   │   ├── dssetups.acf
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── dssetcon.h
│   │   │   ├── dssetimp.h
│   │   │   └── dssetp.h
│   │   ├── server/
│   │   │   ├── cancel.c
│   │   │   ├── cancel.h
│   │   │   ├── dispatch.c
│   │   │   ├── ds.c
│   │   │   ├── ds.h
│   │   │   ├── dsrolepl.h
│   │   │   ├── dssetup_s_stub.c
│   │   │   ├── loadfn.c
│   │   │   ├── loadfn.h
│   │   │   ├── log.c
│   │   │   ├── log.h
│   │   │   ├── lsa.c
│   │   │   ├── lsa.h
│   │   │   ├── makefile
│   │   │   ├── netname.c
│   │   │   ├── ophandle.c
│   │   │   ├── ophandle.h
│   │   │   ├── rpcinit.c
│   │   │   ├── secure.c
│   │   │   ├── secure.h
│   │   │   ├── services.c
│   │   │   ├── services.h
│   │   │   ├── setpch.h
│   │   │   ├── setutl.c
│   │   │   ├── sources
│   │   │   ├── sysvol.c
│   │   │   ├── sysvol.h
│   │   │   ├── threadman.c
│   │   │   ├── threadman.h
│   │   │   ├── trustdom.c
│   │   │   ├── trustdom.h
│   │   │   ├── upgrade.c
│   │   │   └── upgrade.h
│   │   └── dirs
│   ├── gina/
│   │   ├── common/
│   │   │   ├── makefile
│   │   │   ├── optlogon.c
│   │   │   ├── sources
│   │   │   └── util.c
│   │   ├── delprof/
│   │   │   ├── delprof.c
│   │   │   ├── delprof.h
│   │   │   ├── delprof.rc
│   │   │   ├── gdate.c
│   │   │   ├── makefile
│   │   │   ├── profile.ico
│   │   │   └── sources
│   │   ├── gpdas/
│   │   │   ├── events.cpp
│   │   │   ├── events.h
│   │   │   ├── gpdas.cpp
│   │   │   ├── gpdas.h
│   │   │   ├── gpdas.rgs
│   │   │   ├── gpdasevt.mc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── rsopcls.mof
│   │   │   ├── rsopcore.mof
│   │   │   ├── rsopieak.mof
│   │   │   ├── rsopprov.cpp
│   │   │   ├── rsopprov.rc
│   │   │   ├── rsopprov.rgs
│   │   │   ├── rsopschema.doc
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── gpext/
│   │   │   ├── appmgmt/
│   │   │   │   ├── client/
│   │   │   │   │   ├── apis.cxx
│   │   │   │   │   ├── app_client.c
│   │   │   │   │   ├── appmgmt.hxx
│   │   │   │   │   ├── bind.cxx
│   │   │   │   │   ├── bind.hxx
│   │   │   │   │   ├── cltevnts.cxx
│   │   │   │   │   ├── cltevnts.hxx
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── common/
│   │   │   │   │   ├── client/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── server/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── app.rc
│   │   │   │   │   ├── appevt.mc
│   │   │   │   │   ├── common.hxx
│   │   │   │   │   ├── cres.h
│   │   │   │   │   ├── cs_guids.c
│   │   │   │   │   ├── cutil.cxx
│   │   │   │   │   ├── cutil.hxx
│   │   │   │   │   ├── dbg.cxx
│   │   │   │   │   ├── dbg.hxx
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── evt.cxx
│   │   │   │   │   ├── evt.hxx
│   │   │   │   │   ├── list.cxx
│   │   │   │   │   └── list.hxx
│   │   │   │   ├── cstore/
│   │   │   │   │   ├── admin.cxx
│   │   │   │   │   ├── admin.hxx
│   │   │   │   │   ├── appcont.cxx
│   │   │   │   │   ├── appcont.hxx
│   │   │   │   │   ├── cache.cxx
│   │   │   │   │   ├── cache.hxx
│   │   │   │   │   ├── clsacc.cxx
│   │   │   │   │   ├── clsacc.hxx
│   │   │   │   │   ├── cslang.cxx
│   │   │   │   │   ├── cslang.hxx
│   │   │   │   │   ├── csmain.cxx
│   │   │   │   │   ├── csmem.hxx
│   │   │   │   │   ├── cspath.cxx
│   │   │   │   │   ├── cspath.hxx
│   │   │   │   │   ├── cstore.h
│   │   │   │   │   ├── cstore.hxx
│   │   │   │   │   ├── dsapi.cxx
│   │   │   │   │   ├── dsapi.hxx
│   │   │   │   │   ├── dsbase.hxx
│   │   │   │   │   ├── dscon.cxx
│   │   │   │   │   ├── dsiface.cxx
│   │   │   │   │   ├── dsprop.cxx
│   │   │   │   │   ├── dsprop.hxx
│   │   │   │   │   ├── enumapp.cxx
│   │   │   │   │   ├── enumapp.hxx
│   │   │   │   │   ├── filter.cxx
│   │   │   │   │   ├── filter.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── qry.cxx
│   │   │   │   │   ├── qry.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── user.cxx
│   │   │   │   │   └── user.hxx
│   │   │   │   ├── idl/
│   │   │   │   │   ├── app.acf
│   │   │   │   │   ├── app.idl
│   │   │   │   │   ├── cs.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── sample/
│   │   │   │   │   ├── appapi.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── server/
│   │   │   │   │   ├── apis.cxx
│   │   │   │   │   ├── app_server.c
│   │   │   │   │   ├── appinfo.cxx
│   │   │   │   │   ├── appinfo.hxx
│   │   │   │   │   ├── applist.cxx
│   │   │   │   │   ├── applist.hxx
│   │   │   │   │   ├── appmgext.cxx
│   │   │   │   │   ├── appmgext.hxx
│   │   │   │   │   ├── appmgmt.rc
│   │   │   │   │   ├── appmgmt.sld
│   │   │   │   │   ├── appmgmts.def
│   │   │   │   │   ├── appschem.h
│   │   │   │   │   ├── catlog.cxx
│   │   │   │   │   ├── catlog.hxx
│   │   │   │   │   ├── conflict.cxx
│   │   │   │   │   ├── conflict.hxx
│   │   │   │   │   ├── cspath.cxx
│   │   │   │   │   ├── cspath.hxx
│   │   │   │   │   ├── debug.cxx
│   │   │   │   │   ├── debug.hxx
│   │   │   │   │   ├── events.cxx
│   │   │   │   │   ├── events.hxx
│   │   │   │   │   ├── logonmsg.h
│   │   │   │   │   ├── logonmsg.rc
│   │   │   │   │   ├── main.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── manapp.cxx
│   │   │   │   │   ├── manapp.hxx
│   │   │   │   │   ├── registry.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── util.cxx
│   │   │   │   │   └── util.hxx
│   │   │   │   └── dirs
│   │   │   ├── common/
│   │   │   │   ├── inc/
│   │   │   │   │   └── schema.h
│   │   │   │   ├── rsop/
│   │   │   │   │   ├── context.cxx
│   │   │   │   │   ├── context.hxx
│   │   │   │   │   ├── dllload.cxx
│   │   │   │   │   ├── dllload.hxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── polbase.cxx
│   │   │   │   │   ├── polbase.hxx
│   │   │   │   │   ├── pollog.cxx
│   │   │   │   │   ├── pollog.hxx
│   │   │   │   │   ├── rsop.hxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── util.cxx
│   │   │   │   │   ├── util.hxx
│   │   │   │   │   ├── variant.cxx
│   │   │   │   │   └── variant.hxx
│   │   │   │   └── dirs
│   │   │   ├── fdeploy/
│   │   │   │   ├── debug.cxx
│   │   │   │   ├── debug.hxx
│   │   │   │   ├── events.cxx
│   │   │   │   ├── events.hxx
│   │   │   │   ├── fdeploy.cxx
│   │   │   │   ├── fdeploy.def
│   │   │   │   ├── fdeploy.hxx
│   │   │   │   ├── fdeploy.rc
│   │   │   │   ├── fdeploy.sld
│   │   │   │   ├── fdevents.mc
│   │   │   │   ├── filedb.cxx
│   │   │   │   ├── filedb.hxx
│   │   │   │   ├── log.cxx
│   │   │   │   ├── log.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── rdrschem.h
│   │   │   │   ├── redir.cxx
│   │   │   │   ├── redir.hxx
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── usrinfo.cxx
│   │   │   │   ├── usrinfo.hxx
│   │   │   │   ├── util.cxx
│   │   │   │   └── util.hxx
│   │   │   └── dirs
│   │   ├── gpresult/
│   │   │   ├── gpresult.c
│   │   │   ├── gpresult.h
│   │   │   ├── gpresult.rc
│   │   │   ├── makefile
│   │   │   ├── policy.ico
│   │   │   ├── regview.c
│   │   │   ├── sid.c
│   │   │   └── sources
│   │   ├── idl/
│   │   │   ├── makefile
│   │   │   ├── planprov.idl
│   │   │   └── sources
│   │   ├── inc/
│   │   │   └── ginacomn.h
│   │   ├── mpnotify/
│   │   │   ├── makefile
│   │   │   ├── mpnotify.c
│   │   │   ├── mpnotify.h
│   │   │   ├── mpnotify.rc
│   │   │   └── sources
│   │   ├── msgina/
│   │   │   ├── i386/
│   │   │   │   ├── oemhard.c
│   │   │   │   ├── oemhard.h
│   │   │   │   └── sources
│   │   │   ├── res/
│   │   │   │   ├── band_4.bmp
│   │   │   │   ├── band_8.bmp
│   │   │   │   ├── cad.avi
│   │   │   │   ├── keybd.ico
│   │   │   │   ├── locked.ico
│   │   │   │   ├── m_adv_4.bmp
│   │   │   │   ├── m_adv_64_4.bmp
│   │   │   │   ├── m_adv_64_8.bmp
│   │   │   │   ├── m_adv_8.bmp
│   │   │   │   ├── m_dcs_4.bmp
│   │   │   │   ├── m_dcs_64_4.bmp
│   │   │   │   ├── m_dcs_64_8.bmp
│   │   │   │   ├── m_dcs_8.bmp
│   │   │   │   ├── m_emb_4.bmp
│   │   │   │   ├── m_emb_8.bmp
│   │   │   │   ├── m_per_4.bmp
│   │   │   │   ├── m_per_64_4.bmp
│   │   │   │   ├── m_per_64_8.bmp
│   │   │   │   ├── m_per_8.bmp
│   │   │   │   ├── m_pro_4.bmp
│   │   │   │   ├── m_pro_64_4.bmp
│   │   │   │   ├── m_pro_64_8.bmp
│   │   │   │   ├── m_pro_8.bmp
│   │   │   │   ├── m_srv_4.bmp
│   │   │   │   ├── m_srv_64_4.bmp
│   │   │   │   ├── m_srv_64_8.bmp
│   │   │   │   ├── m_srv_8.bmp
│   │   │   │   ├── s_adv_4.bmp
│   │   │   │   ├── s_adv_64_4.bmp
│   │   │   │   ├── s_adv_64_8.bmp
│   │   │   │   ├── s_adv_8.bmp
│   │   │   │   ├── s_dcs_4.bmp
│   │   │   │   ├── s_dcs_64_4.bmp
│   │   │   │   ├── s_dcs_64_8.bmp
│   │   │   │   ├── s_dcs_8.bmp
│   │   │   │   ├── s_emb_4.bmp
│   │   │   │   ├── s_emb_8.bmp
│   │   │   │   ├── s_per_4.bmp
│   │   │   │   ├── s_per_64_4.bmp
│   │   │   │   ├── s_per_64_8.bmp
│   │   │   │   ├── s_per_8.bmp
│   │   │   │   ├── s_pro_4.bmp
│   │   │   │   ├── s_pro_64_4.bmp
│   │   │   │   ├── s_pro_64_8.bmp
│   │   │   │   ├── s_pro_8.bmp
│   │   │   │   ├── s_srv_4.bmp
│   │   │   │   ├── s_srv_64_4.bmp
│   │   │   │   ├── s_srv_64_8.bmp
│   │   │   │   ├── s_srv_8.bmp
│   │   │   │   ├── smart.ico
│   │   │   │   ├── to_background_24.bmp
│   │   │   │   ├── to_background_8.bmp
│   │   │   │   ├── to_buttons.bmp
│   │   │   │   ├── to_flag_24.bmp
│   │   │   │   └── to_flag_8.bmp
│   │   │   ├── sqlscripts/
│   │   │   │   ├── authmonitorlogons.sql
│   │   │   │   ├── authmonitorslackers.sql
│   │   │   │   ├── cardreaderlists.sql
│   │   │   │   ├── dec2error.sql
│   │   │   │   ├── deployment.sql
│   │   │   │   ├── failure.sql
│   │   │   │   ├── makefile
│   │   │   │   ├── stats.sql
│   │   │   │   └── stats2.sql
│   │   │   ├── audit.c
│   │   │   ├── audit.h
│   │   │   ├── audit.ico
│   │   │   ├── authmon.cxx
│   │   │   ├── authmon.h
│   │   │   ├── bitmaps.rc
│   │   │   ├── brand.c
│   │   │   ├── brand.h
│   │   │   ├── chngepwd.c
│   │   │   ├── chngepwd.h
│   │   │   ├── ctxdlgs.dlg
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dialogs.dlg
│   │   │   ├── dialogs.h
│   │   │   ├── dialogs.rc
│   │   │   ├── dirtydlg.c
│   │   │   ├── domain.c
│   │   │   ├── domain.h
│   │   │   ├── envvar.c
│   │   │   ├── envvar.h
│   │   │   ├── exit.ico
│   │   │   ├── gina.dlg
│   │   │   ├── gina.h
│   │   │   ├── glue.cpp
│   │   │   ├── icons.rc
│   │   │   ├── keys.ico
│   │   │   ├── keys1.ico
│   │   │   ├── langicon.c
│   │   │   ├── langicon.h
│   │   │   ├── lock.h
│   │   │   ├── locked.bmp
│   │   │   ├── locked.ico
│   │   │   ├── lockout.c
│   │   │   ├── lockout.h
│   │   │   ├── logoff.ico
│   │   │   ├── lsa.c
│   │   │   ├── lsa.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── msgina.c
│   │   │   ├── msgina.def
│   │   │   ├── msgina.h
│   │   │   ├── mslock.c
│   │   │   ├── mslogon.c
│   │   │   ├── mslogon.h
│   │   │   ├── nodc.ico
│   │   │   ├── options.c
│   │   │   ├── options.h
│   │   │   ├── pragma.h
│   │   │   ├── ras.c
│   │   │   ├── rasx.h
│   │   │   ├── res.rc
│   │   │   ├── resource.h
│   │   │   ├── sas.bmp
│   │   │   ├── shell.c
│   │   │   ├── shtdndlg.c
│   │   │   ├── shtdnp.h
│   │   │   ├── shutdown.dlg
│   │   │   ├── shutdown.h
│   │   │   ├── shutdown.ico
│   │   │   ├── sources
│   │   │   ├── status.c
│   │   │   ├── stringid.h
│   │   │   ├── strings.h
│   │   │   ├── strings.rc
│   │   │   ├── structs.h
│   │   │   ├── sysshut.dlg
│   │   │   ├── sysshut.h
│   │   │   ├── turnoff.ico
│   │   │   ├── unlock.bmp
│   │   │   ├── unlock.ico
│   │   │   ├── welcome.c
│   │   │   ├── welcome.h
│   │   │   ├── welcome.ico
│   │   │   ├── welcome1.ico
│   │   │   ├── win31mig.dlg
│   │   │   ├── win31mig.h
│   │   │   ├── window.bmp
│   │   │   ├── winutil.c
│   │   │   ├── winutil.h
│   │   │   ├── wlevents.mc
│   │   │   ├── wlsec.c
│   │   │   └── wlsec.h
│   │   ├── policy/
│   │   │   ├── adm/
│   │   │   │   ├── common.adm
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── system.adm
│   │   │   │   ├── windows.adm
│   │   │   │   ├── winnt.adm
│   │   │   │   └── wmplayer.adm
│   │   │   ├── chkadm/
│   │   │   │   ├── chkadm.c
│   │   │   │   ├── go.cmd
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── choosusr.h
│   │   │   │   └── sec32api.h
│   │   │   ├── perftest/
│   │   │   │   ├── gp/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── gpolist/
│   │   │   │   │   ├── gpolist.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── polcreate/
│   │   │   │       ├── main.cxx
│   │   │   │       ├── makefile
│   │   │   │       └── sources
│   │   │   ├── poledit/
│   │   │   │   ├── ansi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── unicode/
│   │   │   │   │   └── sources
│   │   │   │   ├── add.c
│   │   │   │   ├── admincfg.def
│   │   │   │   ├── admincfg.dlg
│   │   │   │   ├── admincfg.h
│   │   │   │   ├── admincfg.ico
│   │   │   │   ├── admincfg.rc
│   │   │   │   ├── admincfg.rcv
│   │   │   │   ├── connect.c
│   │   │   │   ├── copy.c
│   │   │   │   ├── dirs
│   │   │   │   ├── dlgcodes.h
│   │   │   │   ├── dlgids.h
│   │   │   │   ├── filecmd.c
│   │   │   │   ├── grouppri.c
│   │   │   │   ├── grouppri.h
│   │   │   │   ├── imglarge.bmp
│   │   │   │   ├── imgsmall.bmp
│   │   │   │   ├── infmgr.c
│   │   │   │   ├── listbox.c
│   │   │   │   ├── listctrl.c
│   │   │   │   ├── load.c
│   │   │   │   ├── main.c
│   │   │   │   ├── memory.c
│   │   │   │   ├── memory.h
│   │   │   │   ├── metrics.h
│   │   │   │   ├── options.c
│   │   │   │   ├── parse.c
│   │   │   │   ├── parse.h
│   │   │   │   ├── pch.c
│   │   │   │   ├── poledit.c
│   │   │   │   ├── policy.c
│   │   │   │   ├── policy.h
│   │   │   │   ├── registry.c
│   │   │   │   ├── regutil.c
│   │   │   │   ├── remove.c
│   │   │   │   ├── save.c
│   │   │   │   ├── settings.c
│   │   │   │   ├── settings.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── strids.h
│   │   │   │   ├── strings.c
│   │   │   │   ├── strings.h
│   │   │   │   ├── todo.txt
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── treectrl.c
│   │   │   │   ├── treeview.c
│   │   │   │   ├── treeview.h
│   │   │   │   ├── user.c
│   │   │   │   ├── user.h
│   │   │   │   ├── util.c
│   │   │   │   ├── view.c
│   │   │   │   ├── view.h
│   │   │   │   └── wizard.c
│   │   │   ├── polsetup/
│   │   │   │   ├── makefile
│   │   │   │   ├── polsetup.c
│   │   │   │   ├── polsetup.def
│   │   │   │   ├── polsetup.rc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── profmap/
│   │   │   ├── dll/
│   │   │   │   ├── debug.c
│   │   │   │   ├── global.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── pch.h
│   │   │   │   ├── poolmem.c
│   │   │   │   ├── poolmem.h
│   │   │   │   ├── profmap.c
│   │   │   │   ├── profmap.def
│   │   │   │   ├── profmap.rc
│   │   │   │   ├── reg.c
│   │   │   │   ├── reg.h
│   │   │   │   ├── regrep.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── userenv.c
│   │   │   ├── moveusr/
│   │   │   │   ├── makefile
│   │   │   │   ├── moveusr.c
│   │   │   │   ├── msg.mc
│   │   │   │   ├── pch.h
│   │   │   │   ├── placefil.txt
│   │   │   │   ├── res.rc
│   │   │   │   └── sources
│   │   │   ├── rpc/
│   │   │   │   ├── imports.h
│   │   │   │   ├── imports.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── pmapapi.acf
│   │   │   │   ├── pmapapi.idl
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── proquota/
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── makefile
│   │   │   ├── profile.ico
│   │   │   ├── proquota.c
│   │   │   ├── proquota.def
│   │   │   ├── proquota.h
│   │   │   ├── proquota.ico
│   │   │   ├── proquota.rc
│   │   │   ├── sources
│   │   │   ├── stop.ico
│   │   │   └── warn.ico
│   │   ├── refgp/
│   │   │   ├── makefile
│   │   │   ├── refgp.cxx
│   │   │   ├── refgp.h
│   │   │   ├── refgp.rc
│   │   │   ├── sid.c
│   │   │   └── sources
│   │   ├── refreshevent/
│   │   │   └── test/
│   │   │       ├── evprov.cpp
│   │   │       ├── evprov.def
│   │   │       ├── evprov.h
│   │   │       ├── makefile
│   │   │       ├── oahelp.inl
│   │   │       ├── sources
│   │   │       └── test.mof
│   │   ├── rsoputil/
│   │   │   ├── create.cpp
│   │   │   ├── gpfilter.cpp
│   │   │   ├── gpfilter.h
│   │   │   ├── indicate.cpp
│   │   │   ├── indicate.h
│   │   │   ├── makefile
│   │   │   ├── namespc.cpp
│   │   │   ├── rights.cpp
│   │   │   ├── rsopdbg.cpp
│   │   │   ├── rsopdbg.h
│   │   │   ├── rsopinc.h
│   │   │   ├── rsopsec.cpp
│   │   │   ├── rsopsec.h
│   │   │   ├── rsoputil.cpp
│   │   │   ├── rsoputil.h
│   │   │   ├── smartptr.h
│   │   │   ├── sources
│   │   │   ├── wbemtime.cpp
│   │   │   └── wbemtime.h
│   │   ├── samples/
│   │   │   ├── gina/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── dialogs.rc
│   │   │   │   ├── gina.c
│   │   │   │   ├── gina.def
│   │   │   │   ├── gina.h
│   │   │   │   ├── ginadlg.dlg
│   │   │   │   ├── ginadlg.h
│   │   │   │   ├── globals.h
│   │   │   │   ├── locked.bmp
│   │   │   │   ├── locked.ico
│   │   │   │   ├── logon.c
│   │   │   │   ├── makefile
│   │   │   │   ├── newuser.ico
│   │   │   │   ├── options.c
│   │   │   │   ├── out.c
│   │   │   │   ├── protos.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── resids.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── shutdown.c
│   │   │   │   ├── shutdown.ico
│   │   │   │   ├── sources
│   │   │   │   ├── structs.h
│   │   │   │   ├── user.ico
│   │   │   │   ├── util.c
│   │   │   │   └── welcome.c
│   │   │   ├── gpext/
│   │   │   │   ├── gpext.c
│   │   │   │   ├── gpext.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── gpext2/
│   │   │   │   ├── events.mc
│   │   │   │   ├── gpext.adm
│   │   │   │   ├── gpext.c
│   │   │   │   ├── gpext.def
│   │   │   │   ├── gpext.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── gptdemo/
│   │   │   │   ├── compdata.cpp
│   │   │   │   ├── compdata.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── desk.ico
│   │   │   │   ├── gptdemo.cpp
│   │   │   │   ├── gptdemo.def
│   │   │   │   ├── gptdemo.h
│   │   │   │   ├── gptdemo.rc
│   │   │   │   ├── icons16.bmp
│   │   │   │   ├── icons32.bmp
│   │   │   │   ├── layout.cpp
│   │   │   │   ├── layout.h
│   │   │   │   ├── main.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mydocs.ico
│   │   │   │   ├── mynet.ico
│   │   │   │   ├── policy.ico
│   │   │   │   ├── pubdocs.ico
│   │   │   │   ├── snapin.cpp
│   │   │   │   ├── snapin.h
│   │   │   │   ├── sources
│   │   │   │   ├── start.ico
│   │   │   │   ├── txtfile.ico
│   │   │   │   ├── util.cpp
│   │   │   │   └── util.h
│   │   │   ├── notify/
│   │   │   │   ├── makefile
│   │   │   │   ├── notify.c
│   │   │   │   ├── notify.def
│   │   │   │   └── sources
│   │   │   └── rsopreg/
│   │   │       ├── makefile
│   │   │       ├── rsopreg.cpp
│   │   │       └── sources
│   │   ├── sethc/
│   │   │   ├── access.c
│   │   │   ├── access.h
│   │   │   ├── access.rc
│   │   │   ├── dialogs.h
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sethc.c
│   │   │   └── sources
│   │   ├── shutdown/
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── shutdown.rc
│   │   │   └── sources
│   │   ├── snapins/
│   │   │   ├── ade/
│   │   │   │   ├── addupgrd.cpp
│   │   │   │   ├── addupgrd.h
│   │   │   │   ├── ade.sld
│   │   │   │   ├── adeevent.mc
│   │   │   │   ├── advdep.cpp
│   │   │   │   ├── advdep.h
│   │   │   │   ├── appdeped.rc
│   │   │   │   ├── appmgr.def
│   │   │   │   ├── appmgr.manifest
│   │   │   │   ├── category.cpp
│   │   │   │   ├── category.h
│   │   │   │   ├── catlist.cpp
│   │   │   │   ├── catlist.h
│   │   │   │   ├── cause.cpp
│   │   │   │   ├── cause.h
│   │   │   │   ├── common.h
│   │   │   │   ├── data.cpp
│   │   │   │   ├── data.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── deploy.cpp
│   │   │   │   ├── deploy.h
│   │   │   │   ├── dplapp.cpp
│   │   │   │   ├── dplapp.h
│   │   │   │   ├── edtstr.cpp
│   │   │   │   ├── edtstr.h
│   │   │   │   ├── error.cpp
│   │   │   │   ├── error.h
│   │   │   │   ├── filedep.rcv
│   │   │   │   ├── fileext.cpp
│   │   │   │   ├── fileext.h
│   │   │   │   ├── folder.ico
│   │   │   │   ├── helpmap.rc2
│   │   │   │   ├── lcidpick.cpp
│   │   │   │   ├── lcidpick.h
│   │   │   │   ├── locpkg.cpp
│   │   │   │   ├── locpkg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── msibase.cpp
│   │   │   │   ├── msibase.h
│   │   │   │   ├── msiclass.cpp
│   │   │   │   ├── msiclass.h
│   │   │   │   ├── nodes16.bmp
│   │   │   │   ├── nodes32.bmp
│   │   │   │   ├── packages.cpp
│   │   │   │   ├── packages.h
│   │   │   │   ├── pkgdtl.cpp
│   │   │   │   ├── pkgdtl.h
│   │   │   │   ├── prec.cpp
│   │   │   │   ├── prec.h
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── product.cpp
│   │   │   │   ├── product.h
│   │   │   │   ├── remove.cpp
│   │   │   │   ├── remove.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── result.cpp
│   │   │   │   ├── rsopsec.cpp
│   │   │   │   ├── rsopsec.h
│   │   │   │   ├── rsoputil.cpp
│   │   │   │   ├── rsoputil.h
│   │   │   │   ├── safereg.cxx
│   │   │   │   ├── safereg.hxx
│   │   │   │   ├── scope.cpp
│   │   │   │   ├── script.cpp
│   │   │   │   ├── script.h
│   │   │   │   ├── sig.bmp
│   │   │   │   ├── sigs.cpp
│   │   │   │   ├── sigs.h
│   │   │   │   ├── snapin.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── tooladv.cpp
│   │   │   │   ├── tooladv.h
│   │   │   │   ├── toolbar1.bmp
│   │   │   │   ├── tooldefs.cpp
│   │   │   │   ├── tooldefs.h
│   │   │   │   ├── tracking.cpp
│   │   │   │   ├── tracking.h
│   │   │   │   ├── upgrades.h
│   │   │   │   ├── uplist.cpp
│   │   │   │   ├── uplist.h
│   │   │   │   ├── xforms.cpp
│   │   │   │   ├── xforms.h
│   │   │   │   └── zapfile.ico
│   │   │   ├── fde/
│   │   │   │   ├── docs/
│   │   │   │   │   └── iniformat.doc
│   │   │   │   ├── common.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── error.cxx
│   │   │   │   ├── error.hxx
│   │   │   │   ├── fde.def
│   │   │   │   ├── fde.manifest
│   │   │   │   ├── fde.sld
│   │   │   │   ├── filedep.rc
│   │   │   │   ├── filedep.rcv
│   │   │   │   ├── fileinfo.cxx
│   │   │   │   ├── fileinfo.hxx
│   │   │   │   ├── folder.ico
│   │   │   │   ├── helparr.h
│   │   │   │   ├── makefile
│   │   │   │   ├── nodes16.bmp
│   │   │   │   ├── nodes32.bmp
│   │   │   │   ├── path.cxx
│   │   │   │   ├── path.hxx
│   │   │   │   ├── pathslct.cxx
│   │   │   │   ├── pathslct.hxx
│   │   │   │   ├── precomp.hxx
│   │   │   │   ├── prefs.cxx
│   │   │   │   ├── prefs.hxx
│   │   │   │   ├── redirect.cxx
│   │   │   │   ├── redirect.hxx
│   │   │   │   ├── resource.h
│   │   │   │   ├── result.cpp
│   │   │   │   ├── rsopinfo.h
│   │   │   │   ├── rsopprop.cpp
│   │   │   │   ├── rsopprop.h
│   │   │   │   ├── rsoputil.cpp
│   │   │   │   ├── rsoputil.h
│   │   │   │   ├── safereg.cxx
│   │   │   │   ├── safereg.hxx
│   │   │   │   ├── scope.cpp
│   │   │   │   ├── secpath.cxx
│   │   │   │   ├── secpath.hxx
│   │   │   │   ├── security.cxx
│   │   │   │   ├── security.hxx
│   │   │   │   ├── snapin.cpp
│   │   │   │   ├── snapin.ico
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── toolbar1.bmp
│   │   │   │   ├── toolbar2.bmp
│   │   │   │   ├── utils.cxx
│   │   │   │   └── utils.hxx
│   │   │   ├── gpedit/
│   │   │   │   ├── about.cpp
│   │   │   │   ├── about.h
│   │   │   │   ├── browser.cpp
│   │   │   │   ├── browser.h
│   │   │   │   ├── compdata.cpp
│   │   │   │   ├── compdata.h
│   │   │   │   ├── compspp.cpp
│   │   │   │   ├── compspp.h
│   │   │   │   ├── cproppg.cxx
│   │   │   │   ├── cproppg.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── events.cpp
│   │   │   │   ├── events.h
│   │   │   │   ├── find.avi
│   │   │   │   ├── gpedit.cpp
│   │   │   │   ├── gpedit.def
│   │   │   │   ├── gpedit.manifest
│   │   │   │   ├── gpedit.rc
│   │   │   │   ├── gpedit.sld
│   │   │   │   ├── gpmgr.cpp
│   │   │   │   ├── gpmgr.h
│   │   │   │   ├── gpobj.cpp
│   │   │   │   ├── gpobj.h
│   │   │   │   ├── guidlist.cpp
│   │   │   │   ├── guidlist.h
│   │   │   │   ├── header.bmp
│   │   │   │   ├── icons16.bmp
│   │   │   │   ├── icons32.bmp
│   │   │   │   ├── main.h
│   │   │   │   ├── makefile
│   │   │   │   ├── newbrows.cpp
│   │   │   │   ├── policy.ico
│   │   │   │   ├── policy16.bmp
│   │   │   │   ├── policy2.ico
│   │   │   │   ├── policy3.ico
│   │   │   │   ├── policy32.bmp
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── registry.h
│   │   │   │   ├── rsopdobj.cpp
│   │   │   │   ├── rsopdobj.h
│   │   │   │   ├── rsoproot.cpp
│   │   │   │   ├── rsoproot.h
│   │   │   │   ├── rsopsnap.cpp
│   │   │   │   ├── rsopsnap.h
│   │   │   │   ├── rsoputil.cpp
│   │   │   │   ├── rsoputil.h
│   │   │   │   ├── sid.cpp
│   │   │   │   ├── sid.h
│   │   │   │   ├── smartptr.h
│   │   │   │   ├── snapin.cpp
│   │   │   │   ├── snapin.h
│   │   │   │   ├── sources
│   │   │   │   ├── structs.h
│   │   │   │   ├── toolbar1.bmp
│   │   │   │   ├── util.cpp
│   │   │   │   ├── util.h
│   │   │   │   └── wizard.bmp
│   │   │   ├── gptext/
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── document.ico
│   │   │   │   ├── filter.ico
│   │   │   │   ├── gposcripts.cpp
│   │   │   │   ├── gptext.cpp
│   │   │   │   ├── gptext.def
│   │   │   │   ├── gptext.h
│   │   │   │   ├── gptext.manifest
│   │   │   │   ├── gptext.rc
│   │   │   │   ├── icons16.bmp
│   │   │   │   ├── icons32.bmp
│   │   │   │   ├── ipsecext.cpp
│   │   │   │   ├── ipsecext.h
│   │   │   │   ├── makefile
│   │   │   │   ├── policy.cpp
│   │   │   │   ├── policy.h
│   │   │   │   ├── policy.ico
│   │   │   │   ├── policy2.ico
│   │   │   │   ├── policy3.ico
│   │   │   │   ├── psched.cpp
│   │   │   │   ├── scriplog.cpp
│   │   │   │   ├── scriplog.h
│   │   │   │   ├── script.ico
│   │   │   │   ├── scripts.cpp
│   │   │   │   ├── scripts.h
│   │   │   │   ├── scrpdata.cpp
│   │   │   │   ├── scrpdata.h
│   │   │   │   ├── scrptlog.h
│   │   │   │   ├── sources
│   │   │   │   ├── util.cpp
│   │   │   │   ├── util.h
│   │   │   │   ├── wirelessext.cpp
│   │   │   │   └── wirelessext.h
│   │   │   ├── inc/
│   │   │   │   └── gpedit.h
│   │   │   ├── misc/
│   │   │   │   ├── gpedit.msc
│   │   │   │   ├── gpedit.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── rsop.msc
│   │   │   │   ├── rsop.txt
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── sunlogon/
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   └── sunlogon.c
│   │   ├── testgina/
│   │   │   ├── debug.c
│   │   │   ├── desktops.c
│   │   │   ├── dialogs.dlg
│   │   │   ├── dialogs.h
│   │   │   ├── dialogs.res
│   │   │   ├── fsm.c
│   │   │   ├── makefile
│   │   │   ├── menu.h
│   │   │   ├── menu.rc
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   ├── strings.rc
│   │   │   ├── testgina.c
│   │   │   ├── testgina.h
│   │   │   ├── testgina.ico
│   │   │   ├── validate.c
│   │   │   ├── windproc.c
│   │   │   ├── winutil.c
│   │   │   └── wlx.c
│   │   ├── testnp/
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   ├── testnp.c
│   │   │   ├── testnp.def
│   │   │   └── testnp.ini
│   │   ├── testshim/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── testshim.c
│   │   │   ├── testshim.def
│   │   │   ├── testshim.h
│   │   │   └── testshim.rc
│   │   ├── uenvext/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── uenvext.cpp
│   │   │   ├── uenvext.def
│   │   │   └── uenvext.rc
│   │   ├── userenv/
│   │   │   ├── main/
│   │   │   │   ├── globals.c
│   │   │   │   ├── globals.h
│   │   │   │   ├── gpcore.sld
│   │   │   │   ├── import.h
│   │   │   │   ├── import.idl
│   │   │   │   ├── iprofile.acf
│   │   │   │   ├── iprofile.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── profilecore.sld
│   │   │   │   ├── profilecoredescription.htm
│   │   │   │   ├── resource.h
│   │   │   │   ├── roamingprofile.sld
│   │   │   │   ├── roamingprofiledescription.htm
│   │   │   │   ├── sources
│   │   │   │   ├── userenv.c
│   │   │   │   ├── userenv.def
│   │   │   │   └── userenv.rc
│   │   │   ├── mc/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── uevents.mc
│   │   │   ├── policy/
│   │   │   │   ├── gpfilter.cpp
│   │   │   │   ├── gphdr.h
│   │   │   │   ├── gplist.cpp
│   │   │   │   ├── gpnotif.cpp
│   │   │   │   ├── gpnotif.h
│   │   │   │   ├── gpqry.cpp
│   │   │   │   ├── gpreg.cpp
│   │   │   │   ├── gpstate.cpp
│   │   │   │   ├── gpt.cpp
│   │   │   │   ├── gpt.h
│   │   │   │   ├── makefile
│   │   │   │   ├── plgpt.cpp
│   │   │   │   ├── policy.c
│   │   │   │   ├── policy.h
│   │   │   │   └── sources
│   │   │   ├── profile/
│   │   │   │   ├── copydir.c
│   │   │   │   ├── copydir.h
│   │   │   │   ├── envvar.c
│   │   │   │   ├── hive.cpp
│   │   │   │   ├── hkcr.c
│   │   │   │   ├── makefile
│   │   │   │   ├── migrate.c
│   │   │   │   ├── prof_guid.cpp
│   │   │   │   ├── profile.cpp
│   │   │   │   ├── profile.h
│   │   │   │   ├── profile.ico
│   │   │   │   ├── profmgr.hxx
│   │   │   │   ├── setup.c
│   │   │   │   ├── sources
│   │   │   │   ├── stubs.c
│   │   │   │   ├── userdiff.c
│   │   │   │   └── userdiff.h
│   │   │   ├── rsop/
│   │   │   │   ├── chkacc.cpp
│   │   │   │   ├── chkacc.h
│   │   │   │   ├── collect.cpp
│   │   │   │   ├── collect.h
│   │   │   │   ├── diagprov.cpp
│   │   │   │   ├── diagprov.h
│   │   │   │   ├── factory.cpp
│   │   │   │   ├── factory.h
│   │   │   │   ├── logger.cpp
│   │   │   │   ├── logger.h
│   │   │   │   ├── maindll.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── polset.cpp
│   │   │   │   ├── reghash.cpp
│   │   │   │   ├── reghash.h
│   │   │   │   ├── rsop.cpp
│   │   │   │   ├── rsop.h
│   │   │   │   └── sources
│   │   │   ├── samples/
│   │   │   │   ├── applygp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── test.c
│   │   │   │   ├── copydir/
│   │   │   │   │   ├── generic.c
│   │   │   │   │   ├── generic.def
│   │   │   │   │   ├── generic.h
│   │   │   │   │   ├── generic.ico
│   │   │   │   │   ├── generic.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── window.bmp
│   │   │   │   ├── createadt/
│   │   │   │   │   ├── createadt.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── debug/
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.def
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── debug.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── gpolist/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── test.c
│   │   │   │   ├── poltest/
│   │   │   │   │   ├── gpcheck.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── poltest.c
│   │   │   │   │   ├── poltest.def
│   │   │   │   │   ├── poltest.h
│   │   │   │   │   ├── poltest.ico
│   │   │   │   │   ├── poltest.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── rcmd/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   └── rcmd.h
│   │   │   │   │   ├── ntclient/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── rcmd.c
│   │   │   │   │   │   ├── rcmd.rc
│   │   │   │   │   │   ├── remote.ico
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── server/
│   │   │   │   │   │   ├── async.c
│   │   │   │   │   │   ├── async.h
│   │   │   │   │   │   ├── lsautil.c
│   │   │   │   │   │   ├── lsautil.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── oemnsvrc.inf
│   │   │   │   │   │   ├── pipe.c
│   │   │   │   │   │   ├── pipe.h
│   │   │   │   │   │   ├── rcmdsrv.h
│   │   │   │   │   │   ├── rcmdsvc.c
│   │   │   │   │   │   ├── server.rc
│   │   │   │   │   │   ├── session.c
│   │   │   │   │   │   ├── session.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── regview/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── regview.c
│   │   │   │   │   └── sources
│   │   │   │   ├── sidname/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sidname.c
│   │   │   │   │   └── sources
│   │   │   │   └── testnotify/
│   │   │   │       ├── makefile
│   │   │   │       ├── sources
│   │   │   │       └── test.c
│   │   │   ├── utils/
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.h
│   │   │   │   ├── dllload.cpp
│   │   │   │   ├── dllload.h
│   │   │   │   ├── events.cpp
│   │   │   │   ├── events.h
│   │   │   │   ├── locator.cpp
│   │   │   │   ├── locator.h
│   │   │   │   ├── makefile
│   │   │   │   ├── msft.jpg
│   │   │   │   ├── profstr.cpp
│   │   │   │   ├── sid.c
│   │   │   │   ├── sid.h
│   │   │   │   ├── sources
│   │   │   │   ├── util.c
│   │   │   │   └── util.h
│   │   │   ├── dirs
│   │   │   └── uenv.h
│   │   ├── userinit/
│   │   │   ├── gposcript.cpp
│   │   │   ├── helpmsg.c
│   │   │   ├── helpmsg.h
│   │   │   ├── makefile
│   │   │   ├── msgalias.c
│   │   │   ├── msgalias.h
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   ├── stringid.h
│   │   │   ├── strings.mc
│   │   │   ├── userinit.c
│   │   │   └── userinit.h
│   │   ├── wlballoon/
│   │   │   ├── debug.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── wlballoon.cpp
│   │   │   └── wlballoon.reg
│   │   └── dirs
│   ├── inc/
│   │   ├── acui.h
│   │   ├── asn1util.h
│   │   ├── authinfo.txt
│   │   ├── catutil.h
│   │   ├── certperf.h
│   │   ├── certprot.h
│   │   ├── cnvcrypt.h
│   │   ├── codesign.h
│   │   ├── crtem.h
│   │   ├── crypt32l.h
│   │   ├── crypthlp.h
│   │   ├── cryptnet.h
│   │   ├── cryptreg.h
│   │   ├── crypttls.h
│   │   ├── cryptver.h
│   │   ├── dbgdef.h
│   │   ├── dpapiprv.h
│   │   ├── dsysdbg.h
│   │   ├── enroll.h
│   │   ├── errlog.h
│   │   ├── format.h
│   │   ├── frmtcom.h
│   │   ├── gttran.h
│   │   ├── ihgttran.h
│   │   ├── keyback.h
│   │   ├── keysvcc.h
│   │   ├── lenroll.h
│   │   ├── list.hxx
│   │   ├── lrucache.h
│   │   ├── lsaitf.h
│   │   ├── lsasecpk.h
│   │   ├── mailto.h
│   │   ├── makefile
│   │   ├── offsgn.h
│   │   ├── ossconv.h
│   │   ├── ossutil.h
│   │   ├── pac.hxx
│   │   ├── pac2.hxx
│   │   ├── passrecp.h
│   │   ├── perftimr.hxx
│   │   ├── pfx.h
│   │   ├── pkialloc.h
│   │   ├── pkiasn1.h
│   │   ├── pkicrit.h
│   │   ├── pkioss.h
│   │   ├── pkistr.h
│   │   ├── protrust.h
│   │   ├── pstdef.h
│   │   ├── pstprv.h
│   │   ├── pvkhlpr.h
│   │   ├── redir.h
│   │   ├── safelock.h
│   │   ├── sclogon2.h
│   │   ├── scrdcert.h
│   │   ├── scuisupp.h
│   │   ├── secauth.h
│   │   ├── secwarn.h
│   │   ├── setcert.h
│   │   ├── sgnerror.h
│   │   ├── signcde.h
│   │   ├── signdll.h
│   │   ├── signer.h
│   │   ├── signutil.h
│   │   ├── sipprov.h
│   │   ├── spc.h
│   │   ├── spcmem.h
│   │   ├── trustcom.h
│   │   ├── trustglu.h
│   │   ├── uihlpr.h
│   │   ├── unicode.h
│   │   ├── unicode5.h
│   │   ├── utf8.h
│   │   ├── vercert.h
│   │   ├── voidlist.h
│   │   ├── waitsvc.h
│   │   ├── whctl.h
│   │   ├── winchain.h
│   │   ├── wintrold.h
│   │   ├── wvtver1.h
│   │   └── xelib.h
│   ├── lib/
│   │   └── objd/
│   │       ├── amd64/
│   │       │   └── dummy.dir
│   │       ├── i386/
│   │       │   └── dummy.dir
│   │       └── ia64/
│   │           └── dummy.dir
│   ├── ntmarta/
│   │   ├── newinc/
│   │   │   ├── accdbg.h
│   │   │   ├── access.hxx
│   │   │   ├── acclist.hxx
│   │   │   ├── aclpch.hxx
│   │   │   ├── alsup.hxx
│   │   │   ├── clist.hxx
│   │   │   ├── convert.hxx
│   │   │   ├── ds.h
│   │   │   ├── file.h
│   │   │   ├── global.h
│   │   │   ├── guidtables.h
│   │   │   ├── kernel.h
│   │   │   ├── lmsh.h
│   │   │   ├── lucache.h
│   │   │   ├── member.hxx
│   │   │   ├── ntprov.hxx
│   │   │   ├── printer.h
│   │   │   ├── registry.h
│   │   │   ├── rewrite.hxx
│   │   │   ├── service.h
│   │   │   ├── strings.h
│   │   │   ├── tables.h
│   │   │   ├── window.h
│   │   │   └── wmiguid.h
│   │   ├── newsrc/
│   │   │   ├── acclist.cxx
│   │   │   ├── aclutil.cxx
│   │   │   ├── alsup.cxx
│   │   │   ├── dfsext.c
│   │   │   ├── dsctx.cpp
│   │   │   ├── dsctx.h
│   │   │   ├── dsobject.cxx
│   │   │   ├── event.c
│   │   │   ├── filctx.cpp
│   │   │   ├── file.cxx
│   │   │   ├── geefa.cxx
│   │   │   ├── idcache.cxx
│   │   │   ├── init.c
│   │   │   ├── kernel.cxx
│   │   │   ├── krnctx.cpp
│   │   │   ├── krnctx.h
│   │   │   ├── ldapsp.cpp
│   │   │   ├── ldapsp.h
│   │   │   ├── lmsctx.cpp
│   │   │   ├── lmsctx.h
│   │   │   ├── lmshare.cxx
│   │   │   ├── makefile
│   │   │   ├── martabas.cxx
│   │   │   ├── martaevt.mc
│   │   │   ├── member.cxx
│   │   │   ├── ntmarta.cxx
│   │   │   ├── ntmarta.def
│   │   │   ├── ntmarta.rc
│   │   │   ├── ntmarta_{4e14829b-faf5-4943-971c-cc3d60e58577}.sld
│   │   │   ├── printer.cxx
│   │   │   ├── prtctx.cpp
│   │   │   ├── prtctx.cxx
│   │   │   ├── prtctx.h
│   │   │   ├── regctx.cpp
│   │   │   ├── registry.cxx
│   │   │   ├── rewrite.cxx
│   │   │   ├── rightsca.cxx
│   │   │   ├── seia.cxx
│   │   │   ├── service.cxx
│   │   │   ├── sidcache.cxx
│   │   │   ├── sources
│   │   │   ├── svcctx.cpp
│   │   │   ├── svcctx.h
│   │   │   ├── window.cxx
│   │   │   ├── wmiguid.cpp
│   │   │   ├── wndctx.cpp
│   │   │   └── wndctx.h
│   │   ├── test/
│   │   │   ├── ds/
│   │   │   │   ├── ds.c
│   │   │   │   ├── makefile
│   │   │   │   ├── runall.cmd
│   │   │   │   └── sources
│   │   │   ├── file/
│   │   │   │   ├── file.c
│   │   │   │   ├── makefile
│   │   │   │   ├── runall.cmd
│   │   │   │   └── sources
│   │   │   ├── service/
│   │   │   │   ├── service.c
│   │   │   │   └── sources
│   │   │   ├── unc/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── unc.c
│   │   │   ├── util/
│   │   │   │   ├── makefile
│   │   │   │   ├── martatst.c
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── res.rc
│   │   ├── utest/
│   │   │   ├── makefile
│   │   │   ├── ntmartat.c
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── dirs
│   │   └── ntmarta.ini
│   ├── passport/
│   │   ├── atlmfc/
│   │   │   ├── asptlb.h
│   │   │   ├── atlbase.h
│   │   │   ├── atlbase.inl
│   │   │   ├── atlbmid.h
│   │   │   ├── atlcache.h
│   │   │   ├── atlcoll.h
│   │   │   ├── atlcom.h
│   │   │   ├── atlconv.h
│   │   │   ├── atlcrypt.h
│   │   │   ├── atlcrypt.inl
│   │   │   ├── atlctl.cpp
│   │   │   ├── atlctl.h
│   │   │   ├── atldbcli.h
│   │   │   ├── atldebugapi.h
│   │   │   ├── atldef.h
│   │   │   ├── atlenc.h
│   │   │   ├── atlexcept.h
│   │   │   ├── atlfile.h
│   │   │   ├── atlhost.h
│   │   │   ├── atliface.h
│   │   │   ├── atlimage.h
│   │   │   ├── atlimpl.cpp
│   │   │   ├── atlisapi.h
│   │   │   ├── atlmem.h
│   │   │   ├── atlperf.h
│   │   │   ├── atlperf.inl
│   │   │   ├── atlres.h
│   │   │   ├── atlsecurity.h
│   │   │   ├── atlserr.h
│   │   │   ├── atlsession.h
│   │   │   ├── atlsiface.h
│   │   │   ├── atlsimpcoll.h
│   │   │   ├── atlsimpstr.h
│   │   │   ├── atlspriv.h
│   │   │   ├── atlspriv.inl
│   │   │   ├── atlsrvres.h
│   │   │   ├── atlstencil.h
│   │   │   ├── atlstencilres.h
│   │   │   ├── atlstr.h
│   │   │   ├── atlsync.h
│   │   │   ├── atlsync.inl
│   │   │   ├── atltime.h
│   │   │   ├── atltime.inl
│   │   │   ├── atltrace.h
│   │   │   ├── atltypes.h
│   │   │   ├── atlutil.h
│   │   │   ├── atlwin.h
│   │   │   ├── bmio.h
│   │   │   ├── cstringt.h
│   │   │   ├── dbgautoattach.h
│   │   │   ├── msxml2.h
│   │   │   ├── statreg.cpp
│   │   │   └── statreg.h
│   │   ├── atls/
│   │   │   ├── allocate.cpp
│   │   │   ├── allocate.h
│   │   │   ├── atlbase.cpp
│   │   │   ├── atlchrdllm.c
│   │   │   ├── atlcommodule.cpp
│   │   │   ├── atldebugapi.cpp
│   │   │   ├── atldebuginterfacesmodule.cpp
│   │   │   ├── atlimage.cpp
│   │   │   ├── atlimage2.cpp
│   │   │   ├── atlmem.cpp
│   │   │   ├── atlrdllm.cpp
│   │   │   ├── atlstr.cpp
│   │   │   ├── atltrace.cpp
│   │   │   ├── atltracemodulemanager.cpp
│   │   │   ├── atltracemodulemanager.h
│   │   │   ├── atlwinmodule.cpp
│   │   │   ├── common.h
│   │   │   ├── externs.cpp
│   │   │   ├── loadnsave.cpp
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── commd5/
│   │   │   ├── atl.cpp
│   │   │   ├── comd5.cpp
│   │   │   ├── comd5.h
│   │   │   ├── comd5.rgs
│   │   │   ├── commd5.cpp
│   │   │   ├── commd5.def
│   │   │   ├── commd5.dsp
│   │   │   ├── commd5.dsw
│   │   │   ├── commd5.idl
│   │   │   ├── commd5.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── common/
│   │   │   ├── alertlibrary/
│   │   │   │   ├── corealertstuff/
│   │   │   │   │   ├── alertlibrary.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── passportalertevent.cpp
│   │   │   │   │   ├── passportalertevent.h
│   │   │   │   │   ├── passportalertinterface.cpp
│   │   │   │   │   ├── passportalertinterface.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── pmalerts/
│   │   │   │   │   ├── dllregisterserver.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pmalerts.c
│   │   │   │   │   ├── pmalerts.def
│   │   │   │   │   ├── pmalerts.mc
│   │   │   │   │   ├── pmalertsdefs.h
│   │   │   │   │   ├── pmalertsmain.rc
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── bstrdebug/
│   │   │   │   ├── bstrdebug.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── crypt/
│   │   │   │   ├── validatekeylog/
│   │   │   │   │   └── validatekeylog.cpp
│   │   │   │   ├── binhex.cpp
│   │   │   │   ├── cocrypt.cpp
│   │   │   │   ├── cocryptnobinhex.cpp
│   │   │   │   ├── hmac.cpp
│   │   │   │   ├── hmac.h
│   │   │   │   ├── keycrypto.cpp
│   │   │   │   ├── keymanager.cpp
│   │   │   │   ├── keymanagerhash.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sha.cpp
│   │   │   │   ├── sign.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── digest/
│   │   │   │   ├── authparse.cpp
│   │   │   │   ├── base64.cpp
│   │   │   │   ├── base64_old.cpp
│   │   │   │   ├── debug.hpp
│   │   │   │   ├── digest.cpp
│   │   │   │   ├── digest.def
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── lkrhash/
│   │   │   │   ├── _locks.h
│   │   │   │   ├── dllmain.cpp
│   │   │   │   ├── irtldbg.cpp
│   │   │   │   ├── lkhash.cpp
│   │   │   │   ├── lkrhash.cpp
│   │   │   │   ├── lkrhash.rc
│   │   │   │   ├── locks.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hxx
│   │   │   │   └── sources
│   │   │   ├── nexusobjects/
│   │   │   │   ├── makefile
│   │   │   │   ├── nexus.cpp
│   │   │   │   ├── nexus.def
│   │   │   │   ├── nexus.rc
│   │   │   │   ├── ppnexusclient.cpp
│   │   │   │   ├── ppnexusclient.h
│   │   │   │   ├── ppnotificationthread.cpp
│   │   │   │   ├── ppnotificationthread.h
│   │   │   │   ├── ppshadowdocument.cpp
│   │   │   │   ├── ppshadowdocument.h
│   │   │   │   ├── precomp.cpp
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── perflibrary/
│   │   │   │   ├── pmcounters/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── msppcntr.h
│   │   │   │   │   ├── msppcntr.ini
│   │   │   │   │   ├── passportperfdefs.h
│   │   │   │   │   ├── passportperfobjects.h
│   │   │   │   │   ├── pmcounters.def
│   │   │   │   │   ├── pmcounters.rc
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── dllregister.cpp
│   │   │   │   ├── dllregister.h
│   │   │   │   ├── passportperf.cpp
│   │   │   │   ├── passportperf.h
│   │   │   │   ├── passportperfinterface.cpp
│   │   │   │   ├── passportperfinterface.h
│   │   │   │   ├── passportperfmon.cpp
│   │   │   │   ├── passportperfmon.h
│   │   │   │   ├── passportsharedmemory.cpp
│   │   │   │   ├── passportsharedmemory.h
│   │   │   │   ├── perfsharedmemory.cpp
│   │   │   │   ├── perfsharedmemory.h
│   │   │   │   ├── perfutils.cpp
│   │   │   │   ├── perfutils.h
│   │   │   │   └── readme.txt
│   │   │   ├── schema/
│   │   │   │   ├── authnsecureschema.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── profileschema.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── ticketschema.cpp
│   │   │   ├── tools/
│   │   │   │   ├── mttest/
│   │   │   │   │   ├── passportmttester.cpp
│   │   │   │   │   ├── passportmttester.hpp
│   │   │   │   │   ├── passporttestable.hpp
│   │   │   │   │   ├── passporttestablecopy.hpp
│   │   │   │   │   └── test.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── passportassert.hpp
│   │   │   │   ├── passportdefaultconstructor.hpp
│   │   │   │   ├── passporterrortostring.hpp
│   │   │   │   ├── passportevent.hpp
│   │   │   │   ├── passportexport.h
│   │   │   │   ├── passportfile.hpp
│   │   │   │   ├── passportguard.hpp
│   │   │   │   ├── passportlock.cpp
│   │   │   │   ├── passportlock.h
│   │   │   │   ├── passportlock.hpp
│   │   │   │   ├── passportlockedinteger.hpp
│   │   │   │   ├── passportobjectpool.cpp
│   │   │   │   ├── passportobjectpool.hpp
│   │   │   │   ├── passportsemaphore.cpp
│   │   │   │   ├── passportsemaphore.hpp
│   │   │   │   ├── passportstats.hpp
│   │   │   │   ├── passportsystem.hpp
│   │   │   │   ├── passportthread.cpp
│   │   │   │   ├── passportthread.hpp
│   │   │   │   ├── passporttimer.cpp
│   │   │   │   ├── passporttimer.hpp
│   │   │   │   ├── passporttostring.hpp
│   │   │   │   ├── passportwaitablelock.cpp
│   │   │   │   ├── passportwaitablelock.hpp
│   │   │   │   ├── pooltest.cpp
│   │   │   │   └── sources
│   │   │   ├── utilities/
│   │   │   │   ├── _tracewpp.h
│   │   │   │   ├── _tracewpp.mof
│   │   │   │   ├── birthdatefunctions.cpp
│   │   │   │   ├── brwsrinfo.cpp
│   │   │   │   ├── contents.d
│   │   │   │   ├── errorsupport.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── ppini.cpp
│   │   │   │   ├── ppstr.cpp
│   │   │   │   ├── pptrace.cpp
│   │   │   │   ├── ppurl.cpp
│   │   │   │   ├── puidutils.cpp
│   │   │   │   ├── regutils.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   └── urlfunctions.cpp
│   │   │   └── dirs
│   │   ├── idl/
│   │   │   ├── datacom.idl
│   │   │   ├── hashstring.idl
│   │   │   ├── lkuptbl.idl
│   │   │   ├── makefile
│   │   │   ├── passportglobalization.idl
│   │   │   ├── passportservice.idl
│   │   │   ├── passportservicemgr.idl
│   │   │   ├── processresponse.idl
│   │   │   └── sources
│   │   ├── include/
│   │   │   ├── nt/
│   │   │   │   ├── des.h
│   │   │   │   ├── modes.h
│   │   │   │   └── tripldes.h
│   │   │   ├── vc6/
│   │   │   │   ├── msdaguid.h
│   │   │   │   ├── msdasc.h
│   │   │   │   └── msdasql.h
│   │   │   ├── wml/
│   │   │   │   ├── default.wpp
│   │   │   │   ├── wmlkm.h
│   │   │   │   ├── wmlmacro.h
│   │   │   │   ├── wmltypes.inc
│   │   │   │   └── wmlum.h
│   │   │   ├── atlpool.h
│   │   │   ├── basehandlerhelper.h
│   │   │   ├── binhex.h
│   │   │   ├── birthdatefunctions.h
│   │   │   ├── blendedheap.hpp
│   │   │   ├── bstrdebug.h
│   │   │   ├── bstrhash.h
│   │   │   ├── clist.h
│   │   │   ├── cocrypt.h
│   │   │   ├── cocryptnobinhex.h
│   │   │   ├── consent.h
│   │   │   ├── cprofile.h
│   │   │   ├── cprofileconsent.h
│   │   │   ├── csecureticket.h
│   │   │   ├── csite.h
│   │   │   ├── cticket.h
│   │   │   ├── cuserprofile.h
│   │   │   ├── cuserprofileex.h
│   │   │   ├── dbgmacro.h
│   │   │   ├── dbgutil.h
│   │   │   ├── debugheap.hpp
│   │   │   ├── defaultheap.hpp
│   │   │   ├── digest.h
│   │   │   ├── disp.h
│   │   │   ├── domainfunctions.h
│   │   │   ├── emailsigninfunctions.h
│   │   │   ├── emailstr.h
│   │   │   ├── errorsupport.h
│   │   │   ├── exclusionfuncs.h
│   │   │   ├── fastheap.hpp
│   │   │   ├── globalobjects.h
│   │   │   ├── hashfn.h
│   │   │   ├── htmlfilt.h
│   │   │   ├── hubapi.h
│   │   │   ├── iishelper.hpp
│   │   │   ├── irtldbg.h
│   │   │   ├── irtlmisc.h
│   │   │   ├── keycrypto.h
│   │   │   ├── keymanager.h
│   │   │   ├── keymanagerhash.h
│   │   │   ├── kppvc.h
│   │   │   ├── listmacr.h
│   │   │   ├── lkhash.h
│   │   │   ├── lkrhash.h
│   │   │   ├── locks.h
│   │   │   ├── loginfuncs.h
│   │   │   ├── lstentry.h
│   │   │   ├── msppheap.h
│   │   │   ├── mspputil.h
│   │   │   ├── msxml.dll
│   │   │   ├── nexus.h
│   │   │   ├── nsconst.h
│   │   │   ├── paneconst.h
│   │   │   ├── partnermanager.h
│   │   │   ├── passportcookiefunctions.h
│   │   │   ├── passportexception.h
│   │   │   ├── passportredirect.h
│   │   │   ├── passporttypes.h
│   │   │   ├── passporturlfunctions.h
│   │   │   ├── pmerrorcodes.h
│   │   │   ├── posixheap.hpp
│   │   │   ├── pperr.h
│   │   │   ├── pperrmap.h
│   │   │   ├── pperrres.h
│   │   │   ├── pphandlerbase.h
│   │   │   ├── ppmgrver.h
│   │   │   ├── ppstorage.h
│   │   │   ├── ppstring.h
│   │   │   ├── pptrace.h
│   │   │   ├── pptypes.h
│   │   │   ├── ppurl.h
│   │   │   ├── pputils.h
│   │   │   ├── profilefieldsconsts.h
│   │   │   ├── profileschema.h
│   │   │   ├── profileserv.h
│   │   │   ├── ptstl.h
│   │   │   ├── puidutils.h
│   │   │   ├── regutils.h
│   │   │   ├── rockall.hpp
│   │   │   ├── rwlock.h
│   │   │   ├── shadowdocument.h
│   │   │   ├── smallheap.hpp
│   │   │   ├── soaphelper.h
│   │   │   ├── srxutil.h
│   │   │   ├── stock.h
│   │   │   ├── ticketschema.h
│   │   │   ├── tstring
│   │   │   ├── urlfunctions.h
│   │   │   ├── validatefunctions.h
│   │   │   ├── webtv.h
│   │   │   ├── windowsheap.hpp
│   │   │   ├── xmldocutils.h
│   │   │   ├── xmlmiscutils.h
│   │   │   ├── xmlresponse.h
│   │   │   ├── xmlstrs.h
│   │   │   ├── xmltlh.h
│   │   │   └── xmltli.h
│   │   ├── passportmanager/
│   │   │   ├── factorytest/
│   │   │   │   ├── factorytest.cpp
│   │   │   │   ├── factorytest.def
│   │   │   │   ├── factorytest.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── filtertest/
│   │   │   │   ├── filtertest.cpp
│   │   │   │   ├── filtertest.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── filtertest2/
│   │   │   │   ├── filtertest.cpp
│   │   │   │   ├── filtertest.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── localconfigstress/
│   │   │   │   └── localconfigstress.cpp
│   │   │   ├── pooltest/
│   │   │   │   └── pooltest.cpp
│   │   │   ├── pptestext/
│   │   │   │   ├── makefile
│   │   │   │   ├── pptestext.cpp
│   │   │   │   ├── pptestext.def
│   │   │   │   ├── pptestext.h
│   │   │   │   ├── pptestext.rc
│   │   │   │   ├── pptestext.rc2
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   ├── proxy/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── authurl3.vbs
│   │   │   │   ├── configtest.vbs
│   │   │   │   ├── crypttest.vbs
│   │   │   │   ├── default.asp
│   │   │   │   ├── newkey.vbs
│   │   │   │   └── testdomains.vbs
│   │   │   ├── admin.cpp
│   │   │   ├── admin.h
│   │   │   ├── admin.rgs
│   │   │   ├── alerts.h
│   │   │   ├── asp.dll
│   │   │   ├── crypt.rgs
│   │   │   ├── dlldatax.c
│   │   │   ├── fastauth.cpp
│   │   │   ├── fastauth.h
│   │   │   ├── fastauth.rgs
│   │   │   ├── helperfuncs.cpp
│   │   │   ├── helperfuncs.h
│   │   │   ├── makefile
│   │   │   ├── manager.cpp
│   │   │   ├── manager.h
│   │   │   ├── manager.rgs
│   │   │   ├── monitoring.h
│   │   │   ├── nexusconfig.cpp
│   │   │   ├── nexusconfig.h
│   │   │   ├── passport.cpp
│   │   │   ├── passport.def
│   │   │   ├── passport.idl
│   │   │   ├── passport.rc
│   │   │   ├── passportconfiguration.cpp
│   │   │   ├── passportconfiguration.h
│   │   │   ├── passportcrypt.cpp
│   │   │   ├── passportcrypt.h
│   │   │   ├── passportfactory.cpp
│   │   │   ├── passportfactory.h
│   │   │   ├── passportfactory.rgs
│   │   │   ├── profile.cpp
│   │   │   ├── profile.h
│   │   │   ├── profile.rgs
│   │   │   ├── registryconfig.cpp
│   │   │   ├── registryconfig.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── ticket.cpp
│   │   │   ├── ticket.h
│   │   │   ├── ticket.rgs
│   │   │   ├── tslog.cpp
│   │   │   ├── tslog.h
│   │   │   └── variantutils.h
│   │   ├── pmconfig/
│   │   │   ├── configset.cpp
│   │   │   ├── filecfg.cpp
│   │   │   ├── makefile
│   │   │   ├── message.cpp
│   │   │   ├── mru.cpp
│   │   │   ├── mru.h
│   │   │   ├── mssccprj.scc
│   │   │   ├── pmcfg.h
│   │   │   ├── pmconfig.cpp
│   │   │   ├── pmconfig.ico
│   │   │   ├── pmconfig.rc
│   │   │   ├── pmconfig.rcv
│   │   │   ├── pmhelp.h
│   │   │   ├── pmnet.cpp
│   │   │   ├── regcfg.cpp
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   └── dirs
│   ├── protocols/
│   │   ├── common/
│   │   │   ├── common.cxx
│   │   │   └── common.h
│   │   ├── digest/
│   │   │   ├── testb/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── test.cpp
│   │   │   │   └── testglobal.h
│   │   │   ├── testc/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── test.cpp
│   │   │   │   └── testglobal.h
│   │   │   ├── auth.cxx
│   │   │   ├── auth.h
│   │   │   ├── cred.cxx
│   │   │   ├── cred.h
│   │   │   ├── credapi.cxx
│   │   │   ├── ctxt.cxx
│   │   │   ├── ctxt.h
│   │   │   ├── ctxtapi.cxx
│   │   │   ├── debug.h
│   │   │   ├── digestsspi.h
│   │   │   ├── func.h
│   │   │   ├── global.h
│   │   │   ├── logsess.cxx
│   │   │   ├── logsess.h
│   │   │   ├── lsaap.cxx
│   │   │   ├── lsaap.h
│   │   │   ├── makefile
│   │   │   ├── nonce.cxx
│   │   │   ├── nonce.h
│   │   │   ├── notify.cxx
│   │   │   ├── ntdigest.cxx
│   │   │   ├── ntdigest.h
│   │   │   ├── parser.cxx
│   │   │   ├── sources
│   │   │   ├── user.cxx
│   │   │   ├── user.h
│   │   │   ├── userapi.cxx
│   │   │   ├── util.cxx
│   │   │   ├── util.h
│   │   │   ├── wdigest.def
│   │   │   ├── wdigest.h
│   │   │   ├── wdigest.mac
│   │   │   ├── wdigest.rc
│   │   │   ├── wdigest.sig
│   │   │   └── wdigest_dll.sld
│   │   ├── kerberos/
│   │   │   ├── asn1/
│   │   │   │   ├── doenv.cmd
│   │   │   │   ├── doit.cmd
│   │   │   │   └── krb5.asn
│   │   │   ├── client2/
│   │   │   │   ├── chicago/
│   │   │   │   │   ├── cpcrypt.c
│   │   │   │   │   ├── cpkeygn.c
│   │   │   │   │   ├── cpkrb5.c
│   │   │   │   │   ├── cpnames.cxx
│   │   │   │   │   ├── cppaswd.c
│   │   │   │   │   ├── cpsock.cxx
│   │   │   │   │   ├── cptick.cxx
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── kerberos.def
│   │   │   │   │   ├── kerbstub.cxx
│   │   │   │   │   ├── kerbstub.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ntcalls.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── utest/
│   │   │   │   │   ├── hello2/
│   │   │   │   │   │   ├── client/
│   │   │   │   │   │   │   ├── hello2c.c
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── server/
│   │   │   │   │   │   │   ├── hello2s.c
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── hello2.acf
│   │   │   │   │   │   ├── hello2.h
│   │   │   │   │   │   ├── hello2.idl
│   │   │   │   │   │   └── makefil0
│   │   │   │   │   ├── hello3/
│   │   │   │   │   │   ├── client/
│   │   │   │   │   │   │   ├── helloc.c
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── server/
│   │   │   │   │   │   │   ├── hello2c.c
│   │   │   │   │   │   │   ├── hellos.c
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── hello.acf
│   │   │   │   │   │   ├── hello.idl
│   │   │   │   │   │   ├── hello2.acf
│   │   │   │   │   │   ├── hello2.idl
│   │   │   │   │   │   └── makefil0
│   │   │   │   │   ├── ssp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── ssptest.c
│   │   │   │   │   └── tlogon/
│   │   │   │   │       ├── logon32.c
│   │   │   │   │       ├── makefile
│   │   │   │   │       ├── sources
│   │   │   │   │       └── tlogon.c
│   │   │   │   ├── winnt5/
│   │   │   │   │   ├── kerberos_dll.sld
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── bndcache.cxx
│   │   │   │   ├── bndcache.h
│   │   │   │   ├── credapi.cxx
│   │   │   │   ├── credman.cxx
│   │   │   │   ├── credman.h
│   │   │   │   ├── credmgr.cxx
│   │   │   │   ├── credmgr.h
│   │   │   │   ├── ctxtapi.cxx
│   │   │   │   ├── ctxtmgr.cxx
│   │   │   │   ├── ctxtmgr.h
│   │   │   │   ├── dirs
│   │   │   │   ├── gssapi.h
│   │   │   │   ├── gssapip.h
│   │   │   │   ├── gssutil.cxx
│   │   │   │   ├── kerb.hxx
│   │   │   │   ├── kerbdbg.h
│   │   │   │   ├── kerbdefs.h
│   │   │   │   ├── kerberos.cxx
│   │   │   │   ├── kerberos.def
│   │   │   │   ├── kerberos.guid
│   │   │   │   ├── kerberos.mac
│   │   │   │   ├── kerberos.mof
│   │   │   │   ├── kerberos.sig
│   │   │   │   ├── kerbevt.mc
│   │   │   │   ├── kerbfunc.h
│   │   │   │   ├── kerblist.cxx
│   │   │   │   ├── kerblist.h
│   │   │   │   ├── kerbp.h
│   │   │   │   ├── kerbpass.cxx
│   │   │   │   ├── kerbpass.h
│   │   │   │   ├── kerbs4u.cxx
│   │   │   │   ├── kerbs4u.h
│   │   │   │   ├── kerbtick.cxx
│   │   │   │   ├── kerbtick.h
│   │   │   │   ├── kerbtrace.cxx
│   │   │   │   ├── kerbtrace.h
│   │   │   │   ├── kerbutil.cxx
│   │   │   │   ├── kerbutil.h
│   │   │   │   ├── kerbwow.cxx
│   │   │   │   ├── kerbwow.h
│   │   │   │   ├── krbaudit.cxx
│   │   │   │   ├── krbaudit.h
│   │   │   │   ├── krbevent.cxx
│   │   │   │   ├── krbevent.h
│   │   │   │   ├── krbtoken.cxx
│   │   │   │   ├── krbtoken.h
│   │   │   │   ├── logonapi.cxx
│   │   │   │   ├── logonapi.h
│   │   │   │   ├── logonses.cxx
│   │   │   │   ├── logonses.h
│   │   │   │   ├── miscapi.cxx
│   │   │   │   ├── mitutil.cxx
│   │   │   │   ├── mitutil.h
│   │   │   │   ├── pkauth.cxx
│   │   │   │   ├── pkauth.h
│   │   │   │   ├── proxyapi.cxx
│   │   │   │   ├── res.rc
│   │   │   │   ├── rpcutil.cxx
│   │   │   │   ├── rpcutil.h
│   │   │   │   ├── sidcache.cxx
│   │   │   │   ├── sidcache.h
│   │   │   │   ├── spncache.cxx
│   │   │   │   ├── spncache.h
│   │   │   │   ├── timesync.cxx
│   │   │   │   ├── timesync.h
│   │   │   │   ├── tktcache.cxx
│   │   │   │   ├── tktcache.h
│   │   │   │   ├── tktlogon.cxx
│   │   │   │   ├── tktlogon.h
│   │   │   │   ├── userapi.cxx
│   │   │   │   ├── userapi.h
│   │   │   │   ├── userlist.cxx
│   │   │   │   └── userlist.h
│   │   │   ├── common2/
│   │   │   │   ├── authen.cxx
│   │   │   │   ├── crypt.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── kerbscav.cxx
│   │   │   │   ├── keygen.c
│   │   │   │   ├── krb5.c
│   │   │   │   ├── makefile
│   │   │   │   ├── names.cxx
│   │   │   │   ├── passwd.c
│   │   │   │   ├── restrict.cxx
│   │   │   │   ├── sockets.cxx
│   │   │   │   ├── sources
│   │   │   │   ├── tickets.cxx
│   │   │   │   └── utils.cxx
│   │   │   ├── exts/
│   │   │   │   ├── kerbexts.cxx
│   │   │   │   ├── kerbexts.def
│   │   │   │   ├── makefile
│   │   │   │   ├── res.rc
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── kdcdbg.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── pacimp.h
│   │   │   │   ├── pacimp.idl
│   │   │   │   ├── pacndr.acf
│   │   │   │   ├── pacndr.idl
│   │   │   │   ├── secimp.h
│   │   │   │   ├── secimp.idl
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── authen.hxx
│   │   │   │   ├── credlist.hxx
│   │   │   │   ├── dsstring.h
│   │   │   │   ├── exterr.h
│   │   │   │   ├── fileno.h
│   │   │   │   ├── kdcexp.h
│   │   │   │   ├── kerbcomm.h
│   │   │   │   ├── kerbcred.h
│   │   │   │   ├── kerberr.h
│   │   │   │   ├── kerbscav.h
│   │   │   │   ├── kerbsupp.h
│   │   │   │   ├── kpasswd.h
│   │   │   │   ├── krb5.h
│   │   │   │   ├── krb5p.h
│   │   │   │   ├── krbprgma.h
│   │   │   │   ├── secmisc.h
│   │   │   │   ├── secpch2.hxx
│   │   │   │   ├── secstr.hxx
│   │   │   │   ├── sectrace.hxx
│   │   │   │   ├── tostring.hxx
│   │   │   │   ├── userall.h
│   │   │   │   └── utils.hxx
│   │   │   ├── kerbcli/
│   │   │   │   ├── changepw.cxx
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── kernel/
│   │   │   │   ├── cpgssutl.cxx
│   │   │   │   ├── ctxtmgr.cxx
│   │   │   │   ├── ctxtmgr.h
│   │   │   │   ├── kerbkrnl.h
│   │   │   │   ├── kerblist.cxx
│   │   │   │   ├── kerblist.h
│   │   │   │   ├── krnlapi.cxx
│   │   │   │   ├── krnlapi.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── parser/
│   │   │   │   ├── apreq.c
│   │   │   │   ├── kdcrep.c
│   │   │   │   ├── kdcrep.h
│   │   │   │   ├── kdcreq.c
│   │   │   │   ├── kdcreq.h
│   │   │   │   ├── kerbglob.h
│   │   │   │   ├── kerbparser.c
│   │   │   │   ├── kerbparser.def
│   │   │   │   ├── kerbparser.h
│   │   │   │   ├── kerbparser.rc
│   │   │   │   ├── krberr.c
│   │   │   │   ├── krberr.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── rtl/
│   │   │   │   ├── authdata.cxx
│   │   │   │   ├── crackpac.cxx
│   │   │   │   ├── cred.cxx
│   │   │   │   ├── credlist.cxx
│   │   │   │   ├── credlock.cxx
│   │   │   │   ├── debug.hxx
│   │   │   │   ├── domain.cxx
│   │   │   │   ├── gettime.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mapsecer.cxx
│   │   │   │   ├── pac.cxx
│   │   │   │   ├── pacndr_c_stub.c
│   │   │   │   ├── pacndr_s_stub.c
│   │   │   │   ├── sources
│   │   │   │   ├── string.cxx
│   │   │   │   ├── timeserv.cxx
│   │   │   │   └── trnsport.cxx
│   │   │   ├── server/
│   │   │   │   ├── utest/
│   │   │   │   │   ├── kdcdbg_c_stub.c
│   │   │   │   │   ├── kdctest.cxx
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── prcache.cxx
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ticktest.cxx
│   │   │   │   │   └── trantest.cxx
│   │   │   │   ├── debug.cxx
│   │   │   │   ├── debug.hxx
│   │   │   │   ├── dgutil.cxx
│   │   │   │   ├── events.cxx
│   │   │   │   ├── events.hxx
│   │   │   │   ├── getas.cxx
│   │   │   │   ├── gettgs.cxx
│   │   │   │   ├── kdc.cxx
│   │   │   │   ├── kdc.ico
│   │   │   │   ├── kdcdbg_s_stub.c
│   │   │   │   ├── kdcevent.mc
│   │   │   │   ├── kdcsvc.def
│   │   │   │   ├── kdcsvc.mof
│   │   │   │   ├── kdcsvr.hxx
│   │   │   │   ├── kdctrace.cxx
│   │   │   │   ├── kdctrace.h
│   │   │   │   ├── kpasswd.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── notify2.cxx
│   │   │   │   ├── pac.cxx
│   │   │   │   ├── pkserv.cxx
│   │   │   │   ├── pkserv.h
│   │   │   │   ├── refer.cxx
│   │   │   │   ├── refer.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── rpcif.cxx
│   │   │   │   ├── rpcif.h
│   │   │   │   ├── secdata.cxx
│   │   │   │   ├── secdata.hxx
│   │   │   │   ├── sockutil.cxx
│   │   │   │   ├── sockutil.h
│   │   │   │   ├── sources
│   │   │   │   ├── tktutil.cxx
│   │   │   │   ├── tktutil.hxx
│   │   │   │   ├── transit.cxx
│   │   │   │   └── transit.h
│   │   │   ├── utest/
│   │   │   │   ├── kdcdiag/
│   │   │   │   │   └── godmode.cxx
│   │   │   │   ├── kernel/
│   │   │   │   │   ├── kerbktst.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── klin/
│   │   │   │   │   ├── klin.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── res.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── logon/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── sclogon.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── rpc/
│   │   │   │   │   ├── client/
│   │   │   │   │   │   ├── kerbcli.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── server/
│   │   │   │   │   │   ├── kerbserv.c
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── kerbtest.idl
│   │   │   │   │   └── makefil0
│   │   │   │   ├── scbvt/
│   │   │   │   │   ├── addpriv.exe
│   │   │   │   │   ├── log.cpp
│   │   │   │   │   ├── log.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── scbvt.cmd
│   │   │   │   │   ├── sclogon.cxx
│   │   │   │   │   └── sources
│   │   │   │   ├── scperfrm/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── scperf.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── ssp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── res.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   └── ssptest.c
│   │   │   │   └── dirs
│   │   │   ├── dirs
│   │   │   ├── pacimp.idl
│   │   │   ├── readme.txt
│   │   │   └── sources.inc
│   │   ├── msv_sspi/
│   │   │   ├── dll/
│   │   │   │   ├── makefile
│   │   │   │   ├── msv1_0.prf
│   │   │   │   └── sources
│   │   │   ├── kernel/
│   │   │   │   ├── krnlapi.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── ntlmkrnl.h
│   │   │   │   └── sources
│   │   │   ├── rpctest/
│   │   │   │   ├── client/
│   │   │   │   │   ├── helloc.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── server/
│   │   │   │   │   ├── hellos.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── hello.acf
│   │   │   │   ├── hello.idl
│   │   │   │   ├── makefile
│   │   │   │   └── ntwin32.mak
│   │   │   ├── rpctesta/
│   │   │   │   ├── client/
│   │   │   │   │   ├── helloc.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── server/
│   │   │   │   │   ├── hellos.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── hello.acf
│   │   │   │   ├── hello.idl
│   │   │   │   ├── makefile
│   │   │   │   └── ntwin32.mak
│   │   │   ├── utest/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── ssptest.c
│   │   │   ├── utesta/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── ssptest.c
│   │   │   ├── context.cxx
│   │   │   ├── crc32.c
│   │   │   ├── credapi.cxx
│   │   │   ├── credderi.c
│   │   │   ├── credhand.cxx
│   │   │   ├── ctxtapi.cxx
│   │   │   ├── ctxtcli.cxx
│   │   │   ├── ctxtsrv.cxx
│   │   │   ├── debug.cxx
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── encrypt.cxx
│   │   │   ├── global.h
│   │   │   ├── miscapi.cxx
│   │   │   ├── msp.h
│   │   │   ├── msv1_0.c
│   │   │   ├── msv1_0.def
│   │   │   ├── msv1_0.mac
│   │   │   ├── msv1_0.mof
│   │   │   ├── msv1_0.prf
│   │   │   ├── msv1_0.rc
│   │   │   ├── msv1_0.sig
│   │   │   ├── msvars.c
│   │   │   ├── msvpaswd.c
│   │   │   ├── msvsam.c
│   │   │   ├── msvwow.cxx
│   │   │   ├── msvwow.h
│   │   │   ├── nlmain.c
│   │   │   ├── nlnetapi.c
│   │   │   ├── nlp.c
│   │   │   ├── nlp.h
│   │   │   ├── nlpcache.c
│   │   │   ├── nlpcache.h
│   │   │   ├── nlvars.c
│   │   │   ├── ntlm.cxx
│   │   │   ├── ntlmcomn.h
│   │   │   ├── ntlmfunc.h
│   │   │   ├── ntlmssp.h
│   │   │   ├── ntlmsspi.h
│   │   │   ├── ntlmutil.cxx
│   │   │   ├── ntlmutil.h
│   │   │   ├── proxyapi.cxx
│   │   │   ├── pwdtest.c
│   │   │   ├── rng.cxx
│   │   │   ├── subauth.c
│   │   │   ├── support.cxx
│   │   │   ├── trace.cxx
│   │   │   ├── trace.h
│   │   │   ├── userapi.cxx
│   │   │   └── utility.cxx
│   │   ├── pwdssp/
│   │   │   ├── crack.c
│   │   │   ├── makefile
│   │   │   ├── pwdssp.c
│   │   │   ├── pwdssp.def
│   │   │   ├── pwdssp.h
│   │   │   ├── pwdssp.rc
│   │   │   ├── pwdsspp.h
│   │   │   ├── sources
│   │   │   └── tpwd.c
│   │   ├── schannel/
│   │   │   ├── inc/
│   │   │   │   ├── _ssl3cli.h
│   │   │   │   ├── ber.h
│   │   │   │   ├── cache.h
│   │   │   │   ├── callback.h
│   │   │   │   ├── capi.h
│   │   │   │   ├── cert.h
│   │   │   │   ├── cert509.h
│   │   │   │   ├── context.h
│   │   │   │   ├── cred.h
│   │   │   │   ├── crypttls.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── defcreds.h
│   │   │   │   ├── encode.h
│   │   │   │   ├── events.h
│   │   │   │   ├── keyexch.h
│   │   │   │   ├── mapper.h
│   │   │   │   ├── oidenc.h
│   │   │   │   ├── pct1comp.h
│   │   │   │   ├── pct1msg.h
│   │   │   │   ├── pct1prot.h
│   │   │   │   ├── pkialloc.h
│   │   │   │   ├── pkiasn1.h
│   │   │   │   ├── protocol.h
│   │   │   │   ├── protos.h
│   │   │   │   ├── rng.h
│   │   │   │   ├── scrypt.h
│   │   │   │   ├── sigsys.h
│   │   │   │   ├── spbasei.h
│   │   │   │   ├── spdefs.h
│   │   │   │   ├── specmap.h
│   │   │   │   ├── sperr.h
│   │   │   │   ├── spreg.h
│   │   │   │   ├── spverp.h
│   │   │   │   ├── ssl2msg.h
│   │   │   │   ├── ssl2prot.h
│   │   │   │   ├── ssl3.h
│   │   │   │   ├── ssl3key.h
│   │   │   │   ├── ssl3msg.h
│   │   │   │   ├── sslcache.h
│   │   │   │   ├── sslwow64.h
│   │   │   │   └── tls1key.h
│   │   │   ├── lsa/
│   │   │   │   ├── common/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── sslp.h
│   │   │   │   ├── callback.c
│   │   │   │   ├── credapi.c
│   │   │   │   ├── ctxtapi.c
│   │   │   │   ├── ctxtattr.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── dirs
│   │   │   │   ├── events.c
│   │   │   │   ├── init.c
│   │   │   │   ├── libmain.c
│   │   │   │   ├── mapper.c
│   │   │   │   ├── mapsam.cxx
│   │   │   │   ├── mapsam.h
│   │   │   │   ├── package.c
│   │   │   │   ├── perfmon.c
│   │   │   │   ├── perfmon.h
│   │   │   │   ├── proto.h
│   │   │   │   ├── res.rc
│   │   │   │   ├── schannel.sig
│   │   │   │   ├── schannel.src
│   │   │   │   ├── spreg.c
│   │   │   │   ├── spsspi.h
│   │   │   │   ├── ssldebug.h
│   │   │   │   ├── sslpi.h
│   │   │   │   ├── stubs.c
│   │   │   │   ├── userctxt.c
│   │   │   │   ├── userctxt.h
│   │   │   │   └── usermode.c
│   │   │   ├── perfmon/
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sslperf.h
│   │   │   │   ├── sslperf.ini
│   │   │   │   └── sslperf.reg
│   │   │   ├── pkiutil/
│   │   │   │   ├── global.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── pkialloc.cpp
│   │   │   │   ├── pkiasn1.cpp
│   │   │   │   └── sources
│   │   │   ├── spbase/
│   │   │   │   ├── common/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── spbase.h
│   │   │   │   ├── expsrv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── spbase.h
│   │   │   │   ├── asn1.cmd
│   │   │   │   ├── asn1enc.asn
│   │   │   │   ├── asn1enc.c
│   │   │   │   ├── asn1enc.h
│   │   │   │   ├── cache.c
│   │   │   │   ├── capi.c
│   │   │   │   ├── cert.c
│   │   │   │   ├── certmap.c
│   │   │   │   ├── cliprot.c
│   │   │   │   ├── context.c
│   │   │   │   ├── cred.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── defcreds.c
│   │   │   │   ├── dirs
│   │   │   │   ├── keyxmsdh.c
│   │   │   │   ├── keyxmspk.c
│   │   │   │   ├── oidenc.c
│   │   │   │   ├── pct1cli.c
│   │   │   │   ├── pct1msg.c
│   │   │   │   ├── pct1pckl.c
│   │   │   │   ├── pct1srv.c
│   │   │   │   ├── protutil.c
│   │   │   │   ├── rng.c
│   │   │   │   ├── serial.c
│   │   │   │   ├── sigsys.c
│   │   │   │   ├── specmap.c
│   │   │   │   ├── srvprot.c
│   │   │   │   ├── ssl2cli.c
│   │   │   │   ├── ssl2msg.c
│   │   │   │   ├── ssl2pkl.c
│   │   │   │   ├── ssl2srv.c
│   │   │   │   ├── ssl3.c
│   │   │   │   ├── ssl3key.c
│   │   │   │   ├── ssl3msg.c
│   │   │   │   └── tls1key.c
│   │   │   ├── utest/
│   │   │   │   └── sslcache/
│   │   │   │       ├── makefile
│   │   │   │       ├── sources
│   │   │   │       └── sslcache.c
│   │   │   ├── utillib/
│   │   │   │   ├── enc.c
│   │   │   │   ├── keys.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── spbase.h
│   │   │   │   └── test.c
│   │   │   └── dirs
│   │   ├── xtcb/
│   │   │   ├── context.c
│   │   │   ├── context.h
│   │   │   ├── credapi.c
│   │   │   ├── creds.c
│   │   │   ├── creds.h
│   │   │   ├── ctxtapi.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── makefile
│   │   │   ├── md5.h
│   │   │   ├── md5c.c
│   │   │   ├── mgroup.c
│   │   │   ├── protocol.c
│   │   │   ├── protocol.h
│   │   │   ├── protos.h
│   │   │   ├── res.rc
│   │   │   ├── server.c
│   │   │   ├── server.h
│   │   │   ├── sources
│   │   │   ├── userctxt.c
│   │   │   ├── userctxt.h
│   │   │   ├── usermode.c
│   │   │   ├── util.c
│   │   │   ├── xtcbpkg.c
│   │   │   ├── xtcbpkg.def
│   │   │   └── xtcbpkg.h
│   │   └── dirs
│   ├── services/
│   │   ├── ca/
│   │   │   ├── capesnpn/
│   │   │   │   ├── res/
│   │   │   │   │   ├── aclicons.bmp
│   │   │   │   │   ├── appicon.ico
│   │   │   │   │   ├── banner.bmp
│   │   │   │   │   ├── bitmap1.bmp
│   │   │   │   │   ├── ca.ico
│   │   │   │   │   ├── cert_tem.ico
│   │   │   │   │   ├── certifct.bmp
│   │   │   │   │   ├── certsec.ico
│   │   │   │   │   ├── comp_lg.bmp
│   │   │   │   │   ├── comp_sm.bmp
│   │   │   │   │   ├── computer.ico
│   │   │   │   │   ├── ctshlext.rgs
│   │   │   │   │   ├── enrsrv.ico
│   │   │   │   │   ├── fold_lg.bmp
│   │   │   │   │   ├── fold_sm.bmp
│   │   │   │   │   ├── nodes16.bmp
│   │   │   │   │   ├── nodes32.bmp
│   │   │   │   │   ├── rlist.ico
│   │   │   │   │   ├── toolbar_.bmp
│   │   │   │   │   └── wtrmrk.bmp
│   │   │   │   ├── about.cpp
│   │   │   │   ├── capesnpn.def
│   │   │   │   ├── capesnpn.manifest
│   │   │   │   ├── caprop.cpp
│   │   │   │   ├── caprop.h
│   │   │   │   ├── certifct.cpp
│   │   │   │   ├── certifct.h
│   │   │   │   ├── compdata.cpp
│   │   │   │   ├── compdata.h
│   │   │   │   ├── csnapin.cpp
│   │   │   │   ├── csnapin.h
│   │   │   │   ├── ctshlext.cpp
│   │   │   │   ├── ctshlext.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── events.cpp
│   │   │   │   ├── genpage.cpp
│   │   │   │   ├── genpage.h
│   │   │   │   ├── helparr.h
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.cpp
│   │   │   │   ├── misc.h
│   │   │   │   ├── mkstring.bat
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── resstr.h
│   │   │   │   ├── service.cpp
│   │   │   │   ├── service.h
│   │   │   │   ├── snapin.cpp
│   │   │   │   ├── snapin.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── uuids.cpp
│   │   │   │   ├── uuids.h
│   │   │   │   ├── wiz.cpp
│   │   │   │   └── wiz.h
│   │   │   ├── celib/
│   │   │   │   ├── cedebug.cpp
│   │   │   │   ├── ceerror.cpp
│   │   │   │   ├── ceformat.cpp
│   │   │   │   └── celib.cpp
│   │   │   ├── certadm/
│   │   │   │   ├── admin.cpp
│   │   │   │   ├── admin.h
│   │   │   │   ├── atl.cpp
│   │   │   │   ├── backup.cpp
│   │   │   │   ├── certadm.cpp
│   │   │   │   ├── certadm.def
│   │   │   │   ├── certadm.rc
│   │   │   │   ├── certadmp.h
│   │   │   │   ├── legacy.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── manage.cpp
│   │   │   │   ├── manage.h
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── restore.cpp
│   │   │   │   └── sources
│   │   │   ├── certcli/
│   │   │   │   ├── ctypes/
│   │   │   │   │   ├── user.dat
│   │   │   │   │   └── user.der
│   │   │   │   ├── atl.cpp
│   │   │   │   ├── certcli.cpp
│   │   │   │   ├── certcli.rc
│   │   │   │   ├── certcli.src
│   │   │   │   ├── column.cpp
│   │   │   │   ├── config.cpp
│   │   │   │   ├── config.h
│   │   │   │   ├── configp.cpp
│   │   │   │   ├── configp.h
│   │   │   │   ├── crypt.cpp
│   │   │   │   ├── getconf.cpp
│   │   │   │   ├── getconf.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mkstring.bat
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── request.cpp
│   │   │   │   ├── request.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resstr.h
│   │   │   │   ├── sources
│   │   │   │   ├── uwbase64.cpp
│   │   │   │   └── vroot.cpp
│   │   │   ├── certclib/
│   │   │   │   ├── alloc.cpp
│   │   │   │   ├── assert.cpp
│   │   │   │   ├── autoenrl.cpp
│   │   │   │   ├── cainfo.cpp
│   │   │   │   ├── cainfoc.cpp
│   │   │   │   ├── cainfoc.h
│   │   │   │   ├── cainfop.cpp
│   │   │   │   ├── certdec.cpp
│   │   │   │   ├── certificate_enrollment_component_description.htm
│   │   │   │   ├── certificate_request_client___certificate_autoenrollment_{21016668-64f8-45bf-8c2a-ff47ac51a2b4}.sld
│   │   │   │   ├── certtype.cpp
│   │   │   │   ├── ctnotify.cpp
│   │   │   │   ├── ctnotify.h
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── deftypes.cpp
│   │   │   │   ├── dstest.cpp
│   │   │   │   ├── error.cpp
│   │   │   │   ├── logon.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── oidmgr.cpp
│   │   │   │   ├── oidmgr.h
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── serial.cpp
│   │   │   │   └── sources
│   │   │   ├── certdb/
│   │   │   │   ├── atl.cpp
│   │   │   │   ├── backup.cpp
│   │   │   │   ├── backup.h
│   │   │   │   ├── certdb.cpp
│   │   │   │   ├── certdb.def
│   │   │   │   ├── certdb.rc
│   │   │   │   ├── column.cpp
│   │   │   │   ├── column.h
│   │   │   │   ├── db.cpp
│   │   │   │   ├── db.h
│   │   │   │   ├── dbtable.cpp
│   │   │   │   ├── dbtable.h
│   │   │   │   ├── dbw.cpp
│   │   │   │   ├── dbw.h
│   │   │   │   ├── enum.cpp
│   │   │   │   ├── enum.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── restore.cpp
│   │   │   │   ├── restore.h
│   │   │   │   ├── row.cpp
│   │   │   │   ├── row.h
│   │   │   │   ├── sources
│   │   │   │   ├── view.cpp
│   │   │   │   └── view.h
│   │   │   ├── certenc/
│   │   │   │   ├── adate.cpp
│   │   │   │   ├── adate.h
│   │   │   │   ├── along.cpp
│   │   │   │   ├── along.h
│   │   │   │   ├── altname.cpp
│   │   │   │   ├── altname.h
│   │   │   │   ├── astring.cpp
│   │   │   │   ├── astring.h
│   │   │   │   ├── atl.cpp
│   │   │   │   ├── bitstr.cpp
│   │   │   │   ├── bitstr.h
│   │   │   │   ├── certenc.cpp
│   │   │   │   ├── certenc.def
│   │   │   │   ├── certenc.rc
│   │   │   │   ├── crldist.cpp
│   │   │   │   ├── crldist.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── makefile.sdk
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── certif/
│   │   │   │   ├── certif.cpp
│   │   │   │   ├── ciexit.cpp
│   │   │   │   ├── ciexit.h
│   │   │   │   ├── cipolicy.cpp
│   │   │   │   ├── cipolicy.h
│   │   │   │   ├── csif.h
│   │   │   │   ├── csifm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.cpp
│   │   │   │   └── sources
│   │   │   ├── certlib/
│   │   │   │   ├── acl.cpp
│   │   │   │   ├── admin.cpp
│   │   │   │   ├── advapi32.cpp
│   │   │   │   ├── backup.cpp
│   │   │   │   ├── casd.cpp
│   │   │   │   ├── certlib.cpp
│   │   │   │   ├── certlibp.h
│   │   │   │   ├── certpick.cpp
│   │   │   │   ├── certsd.cpp
│   │   │   │   ├── check7f.cpp
│   │   │   │   ├── ciexit.cpp
│   │   │   │   ├── cipolicy.cpp
│   │   │   │   ├── cnfgstg.cpp
│   │   │   │   ├── config.cpp
│   │   │   │   ├── crfile.cpp
│   │   │   │   ├── crypt.cpp
│   │   │   │   ├── cscsp.cpp
│   │   │   │   ├── cslistvw.cpp
│   │   │   │   ├── cspelog.cpp
│   │   │   │   ├── csw97ppg.cpp
│   │   │   │   ├── csw97sht.cpp
│   │   │   │   ├── dcom.cpp
│   │   │   │   ├── dispatch.cpp
│   │   │   │   ├── exitdisp.cpp
│   │   │   │   ├── inf.cpp
│   │   │   │   ├── keygen.asn
│   │   │   │   ├── keygen.c
│   │   │   │   ├── keygen.h
│   │   │   │   ├── keygen.lst
│   │   │   │   ├── keygen2.cpp
│   │   │   │   ├── ldap.cpp
│   │   │   │   ├── log.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── manage.cpp
│   │   │   │   ├── mapi.cpp
│   │   │   │   ├── officer.cpp
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── poldisp.cpp
│   │   │   │   ├── progress.cpp
│   │   │   │   ├── prop2.cpp
│   │   │   │   ├── prvlg.cpp
│   │   │   │   ├── prvlg.h
│   │   │   │   ├── reg.cpp
│   │   │   │   ├── request.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── string.cpp
│   │   │   │   ├── tfc.cpp
│   │   │   │   ├── tfcprop.cpp
│   │   │   │   ├── tmpllist.cpp
│   │   │   │   ├── view.cpp
│   │   │   │   ├── viewattr.cpp
│   │   │   │   ├── viewcol.cpp
│   │   │   │   ├── viewext.cpp
│   │   │   │   └── viewrow.cpp
│   │   │   ├── certmmc/
│   │   │   │   ├── res/
│   │   │   │   │   ├── appico.ico
│   │   │   │   │   ├── cert.ico
│   │   │   │   │   ├── comp_lg.bmp
│   │   │   │   │   ├── comp_sm.bmp
│   │   │   │   │   ├── nodes16.bmp
│   │   │   │   │   ├── nodes32.bmp
│   │   │   │   │   ├── prikey.ico
│   │   │   │   │   ├── toolbar_.bmp
│   │   │   │   │   ├── wizpg.bmp
│   │   │   │   │   └── wizpg_hd.bmp
│   │   │   │   ├── about.cpp
│   │   │   │   ├── browsedi.cpp
│   │   │   │   ├── casec.cpp
│   │   │   │   ├── certif.cpp
│   │   │   │   ├── certmmc.def
│   │   │   │   ├── certmmc.manifest
│   │   │   │   ├── certwrap.cpp
│   │   │   │   ├── certwrap.h
│   │   │   │   ├── chooser.cpp
│   │   │   │   ├── chooser.h
│   │   │   │   ├── compdata.cpp
│   │   │   │   ├── compdata.h
│   │   │   │   ├── csnapin.cpp
│   │   │   │   ├── csnapin.h
│   │   │   │   ├── dataobj.cpp
│   │   │   │   ├── dataobj.h
│   │   │   │   ├── events.cpp
│   │   │   │   ├── folders.cpp
│   │   │   │   ├── folders.h
│   │   │   │   ├── genpage.cpp
│   │   │   │   ├── genpage.h
│   │   │   │   ├── krapage.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.cpp
│   │   │   │   ├── misc.h
│   │   │   │   ├── mkstring.bat
│   │   │   │   ├── officer.cpp
│   │   │   │   ├── officer.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── resstr.h
│   │   │   │   ├── saving_certsrv_msc.txt
│   │   │   │   ├── snapin.cpp
│   │   │   │   ├── snapin.rc
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── urls.cpp
│   │   │   │   ├── urls.h
│   │   │   │   ├── uuids.cpp
│   │   │   │   └── uuids.h
│   │   │   ├── certprxy/
│   │   │   │   ├── csprxy.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── certreq/
│   │   │   │   ├── certreq.cpp
│   │   │   │   ├── certreq.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── mkstring.bat
│   │   │   │   ├── resource.h
│   │   │   │   ├── resstr.h
│   │   │   │   └── sources
│   │   │   ├── certsrv/
│   │   │   │   ├── admin.cpp
│   │   │   │   ├── admin.h
│   │   │   │   ├── callback.cpp
│   │   │   │   ├── certlog.mc
│   │   │   │   ├── certsrv.cpp
│   │   │   │   ├── certsrv.rc
│   │   │   │   ├── certsrvd.cpp
│   │   │   │   ├── cienum.cpp
│   │   │   │   ├── com.cpp
│   │   │   │   ├── com.h
│   │   │   │   ├── comtest.cpp
│   │   │   │   ├── core.cpp
│   │   │   │   ├── crl.cpp
│   │   │   │   ├── cscom.h
│   │   │   │   ├── csext.h
│   │   │   │   ├── db3.cpp
│   │   │   │   ├── elog.cpp
│   │   │   │   ├── elog.h
│   │   │   │   ├── event.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mkstring.bat
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── pkcs.cpp
│   │   │   │   ├── prop.cpp
│   │   │   │   ├── request.cpp
│   │   │   │   ├── request.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── resstr.h
│   │   │   │   ├── rpc.cpp
│   │   │   │   ├── rpc.sav
│   │   │   │   ├── service.cpp
│   │   │   │   └── sources
│   │   │   ├── certview/
│   │   │   │   ├── attrib.cpp
│   │   │   │   ├── attrib.h
│   │   │   │   ├── certview.cpp
│   │   │   │   ├── column.cpp
│   │   │   │   ├── column.h
│   │   │   │   ├── csview.h
│   │   │   │   ├── csviewm.h
│   │   │   │   ├── ext.cpp
│   │   │   │   ├── ext.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── row.cpp
│   │   │   │   ├── row.h
│   │   │   │   ├── sources
│   │   │   │   ├── view.cpp
│   │   │   │   └── view.h
│   │   │   ├── certweb/
│   │   │   │   ├── xenrlinf/
│   │   │   │   │   ├── cabarc.exe
│   │   │   │   │   ├── howto.txt
│   │   │   │   │   ├── list.txt
│   │   │   │   │   └── xenroll.inf
│   │   │   │   ├── certcarc.asp
│   │   │   │   ├── certcert.gif
│   │   │   │   ├── certckpn.asp
│   │   │   │   ├── certcrl.crl
│   │   │   │   ├── certcrl.gif
│   │   │   │   ├── certdflt.asp
│   │   │   │   ├── certfnsh.asp
│   │   │   │   ├── certlynx.asp
│   │   │   │   ├── certnew.cer
│   │   │   │   ├── certnew.p7b
│   │   │   │   ├── certnoca.hta
│   │   │   │   ├── certrmpn.asp
│   │   │   │   ├── certrqad.asp
│   │   │   │   ├── certrqbi.asp
│   │   │   │   ├── certrqma.asp
│   │   │   │   ├── certrqtp.inc
│   │   │   │   ├── certrqus.asp
│   │   │   │   ├── certrqxt.asp
│   │   │   │   ├── certrsdn.asp
│   │   │   │   ├── certrser.asp
│   │   │   │   ├── certrsis.asp
│   │   │   │   ├── certrsob.asp
│   │   │   │   ├── certrspn.asp
│   │   │   │   ├── certsbrt.inc
│   │   │   │   ├── certsces.asp
│   │   │   │   ├── certsgcl.inc
│   │   │   │   ├── certspc.gif
│   │   │   │   ├── certsrck.inc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── xenrlinf.cab
│   │   │   ├── certwrap/
│   │   │   │   ├── certwrap.cpp
│   │   │   │   ├── certwrap.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── docs/
│   │   │   │   ├── certdoc.cab
│   │   │   │   ├── certsrv objects security.doc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── exit/
│   │   │   │   ├── default/
│   │   │   │   │   ├── atl.cpp
│   │   │   │   │   ├── certexit.rc
│   │   │   │   │   ├── certxds.cpp
│   │   │   │   │   ├── certxds.def
│   │   │   │   │   ├── certxds.idl
│   │   │   │   │   ├── certxds.rc
│   │   │   │   │   ├── exit.cpp
│   │   │   │   │   ├── exit.h
│   │   │   │   │   ├── exitlog.mc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── module.cpp
│   │   │   │   │   ├── module.h
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── exitsql/
│   │   │   │   │   ├── atl.cpp
│   │   │   │   │   ├── exit.cpp
│   │   │   │   │   ├── exit.h
│   │   │   │   │   ├── exitsql.cpp
│   │   │   │   │   ├── exitsql.def
│   │   │   │   │   ├── exitsql.idl
│   │   │   │   │   ├── exitsql.mdb
│   │   │   │   │   ├── exitsql.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── makefile.sdk
│   │   │   │   │   ├── module.cpp
│   │   │   │   │   ├── module.h
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── exitvb/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── exitvb.dll
│   │   │   │   │   ├── ia64/
│   │   │   │   │   │   └── exitvb.dll
│   │   │   │   │   ├── checkout.bat
│   │   │   │   │   ├── const.bas
│   │   │   │   │   ├── exit.cls
│   │   │   │   │   ├── exitman.cls
│   │   │   │   │   ├── exitvb.vbp
│   │   │   │   │   ├── exitvb.vbw
│   │   │   │   │   ├── ifndef.sed
│   │   │   │   │   ├── main.bas
│   │   │   │   │   ├── makeconst.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── putdll.bat
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vb.sed
│   │   │   │   ├── sample/
│   │   │   │   │   ├── atl.cpp
│   │   │   │   │   ├── certxsam.cpp
│   │   │   │   │   ├── certxsam.def
│   │   │   │   │   ├── certxsam.idl
│   │   │   │   │   ├── certxsam.rc
│   │   │   │   │   ├── exit.cpp
│   │   │   │   │   ├── exit.h
│   │   │   │   │   ├── exit0.cpp
│   │   │   │   │   ├── exit0.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── makefile.sdk
│   │   │   │   │   ├── mksdk.bat
│   │   │   │   │   ├── module.cpp
│   │   │   │   │   ├── module.h
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sdk.sed
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── genreq/
│   │   │   │   ├── certgen.cpp
│   │   │   │   ├── certgen.rc
│   │   │   │   ├── enc.cpp
│   │   │   │   ├── encode.h
│   │   │   │   ├── filter.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sigmsrsa.c
│   │   │   │   ├── sources
│   │   │   │   └── table.cpp
│   │   │   ├── hdrs/
│   │   │   │   ├── classhdr.cpp
│   │   │   │   ├── filehdr.cpp
│   │   │   │   ├── funchdr.cpp
│   │   │   │   └── methhdr.cpp
│   │   │   ├── idl/
│   │   │   │   ├── com/
│   │   │   │   │   ├── certadm.idl
│   │   │   │   │   ├── certbase.idl
│   │   │   │   │   ├── certbcli.idl
│   │   │   │   │   ├── certcli.idl
│   │   │   │   │   ├── certdb.idl
│   │   │   │   │   ├── certenc.idl
│   │   │   │   │   ├── certexit.idl
│   │   │   │   │   ├── certif.idl
│   │   │   │   │   ├── certmod.idl
│   │   │   │   │   ├── certpol.idl
│   │   │   │   │   ├── certsrvd.idl
│   │   │   │   │   ├── certview.idl
│   │   │   │   │   ├── esent.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dcom/
│   │   │   │   │   ├── certsrvi.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── rpc/
│   │   │   │   │   ├── certimp.idl
│   │   │   │   │   ├── certrpc.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── tlb/
│   │   │   │   │   ├── certadml/
│   │   │   │   │   │   ├── certadml.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── certclil/
│   │   │   │   │   │   ├── certclil.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── certencl/
│   │   │   │   │   │   ├── certencl.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dummy.cpp
│   │   │   │   │   ├── dummy.def
│   │   │   │   │   └── typelib.mk
│   │   │   │   └── dirs
│   │   │   ├── include/
│   │   │   │   ├── audit.h
│   │   │   │   ├── cainfop.h
│   │   │   │   ├── causages.h
│   │   │   │   ├── celib.h
│   │   │   │   ├── certacl.h
│   │   │   │   ├── certbcli.h
│   │   │   │   ├── certca.h
│   │   │   │   ├── certimp.h
│   │   │   │   ├── certlib.h
│   │   │   │   ├── certlib.rc
│   │   │   │   ├── certmsg.h
│   │   │   │   ├── certreq.h
│   │   │   │   ├── certsd.h
│   │   │   │   ├── certsrv.h
│   │   │   │   ├── certsrv0.h
│   │   │   │   ├── certsrv2.h
│   │   │   │   ├── certtype.h
│   │   │   │   ├── ciinit.h
│   │   │   │   ├── clibres.h
│   │   │   │   ├── config.h
│   │   │   │   ├── cs.h
│   │   │   │   ├── csapp.ico
│   │   │   │   ├── csauto.h
│   │   │   │   ├── csber.h
│   │   │   │   ├── csbjet.h
│   │   │   │   ├── cscomres.h
│   │   │   │   ├── cscsp.h
│   │   │   │   ├── csdisp.h
│   │   │   │   ├── csfile.h
│   │   │   │   ├── csldap.h
│   │   │   │   ├── cslistvw.h
│   │   │   │   ├── csmmchlp.h
│   │   │   │   ├── cspelog.h
│   │   │   │   ├── cspolicy.h
│   │   │   │   ├── csprod.ico
│   │   │   │   ├── csprop.h
│   │   │   │   ├── csprop2.cpp
│   │   │   │   ├── csregstr.h
│   │   │   │   ├── csresstr.bat
│   │   │   │   ├── csresstr.h
│   │   │   │   ├── csw97ppg.h
│   │   │   │   ├── csw97sht.h
│   │   │   │   ├── initcert.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mkcsinc.bat
│   │   │   │   ├── polreg.h
│   │   │   │   ├── progress.h
│   │   │   │   ├── resstr0.h
│   │   │   │   ├── setupids.h
│   │   │   │   ├── setupids.rc
│   │   │   │   ├── sid.h
│   │   │   │   ├── sources
│   │   │   │   ├── tfc.h
│   │   │   │   ├── tfcprop.h
│   │   │   │   ├── tmpllist.h
│   │   │   │   └── tptrlist.h
│   │   │   ├── initlib/
│   │   │   │   ├── certhier.cpp
│   │   │   │   ├── certhier.h
│   │   │   │   ├── certmsg.cpp
│   │   │   │   ├── certui.cpp
│   │   │   │   ├── initlib.cpp
│   │   │   │   ├── keyenum.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── pch.cpp
│   │   │   │   └── sources
│   │   │   ├── nsrevchk/
│   │   │   │   ├── makefile
│   │   │   │   ├── nsrevchk.cpp
│   │   │   │   ├── nsrevchk.rc
│   │   │   │   └── sources
│   │   │   ├── ocmsetup/
│   │   │   │   ├── ansrfile/
│   │   │   │   │   ├── allattr.txt
│   │   │   │   │   ├── base.txt
│   │   │   │   │   ├── baseauto.txt
│   │   │   │   │   ├── capolicy.inf
│   │   │   │   │   ├── default.txt
│   │   │   │   │   ├── policy.inf
│   │   │   │   │   ├── reuseall.txt
│   │   │   │   │   ├── reusekc.txt
│   │   │   │   │   ├── reusekey.txt
│   │   │   │   │   ├── tu.bat
│   │   │   │   │   ├── tuallcfg.tpl
│   │   │   │   │   ├── tubuild.bat
│   │   │   │   │   ├── tuclt.tpl
│   │   │   │   │   ├── tudef.tpl
│   │   │   │   │   ├── tuinst.bat
│   │   │   │   │   ├── tureall.tpl
│   │   │   │   │   ├── turekc.tpl
│   │   │   │   │   ├── turekey.tpl
│   │   │   │   │   ├── tureq.bat
│   │   │   │   │   ├── tusetup.bat
│   │   │   │   │   ├── tusub.tpl
│   │   │   │   │   ├── tuuninst.bat
│   │   │   │   │   └── uninstal.txt
│   │   │   │   ├── browsedi.cpp
│   │   │   │   ├── certcdf.bat
│   │   │   │   ├── certinst.inf
│   │   │   │   ├── certmast.inf
│   │   │   │   ├── certmmc.chm
│   │   │   │   ├── certocm.def
│   │   │   │   ├── certocm.inf
│   │   │   │   ├── certocm0.inf
│   │   │   │   ├── certsrv.ddf
│   │   │   │   ├── certsrv.inf
│   │   │   │   ├── certsrv.msc
│   │   │   │   ├── certsrv0.ddf
│   │   │   │   ├── config.cpp
│   │   │   │   ├── cpnewweb.bat
│   │   │   │   ├── cryptfix.cpp
│   │   │   │   ├── csapp.bmp
│   │   │   │   ├── csinst.bat
│   │   │   │   ├── csocm.cpp
│   │   │   │   ├── csocm.rc
│   │   │   │   ├── cspenum.cpp
│   │   │   │   ├── cspenum.h
│   │   │   │   ├── csprod.bmp
│   │   │   │   ├── dssetup.cpp
│   │   │   │   ├── dssetup.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mkcscab.bat
│   │   │   │   ├── mkcsinf.bat
│   │   │   │   ├── mkcsrel.bat
│   │   │   │   ├── mkcsrel.sed
│   │   │   │   ├── mkcsrel0.bat
│   │   │   │   ├── mkstring.bat
│   │   │   │   ├── mkzip.bat
│   │   │   │   ├── msg.mc
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── pfximpt.cpp
│   │   │   │   ├── reg.cpp
│   │   │   │   ├── regd.cpp
│   │   │   │   ├── regd.h
│   │   │   │   ├── res.h
│   │   │   │   ├── res.hm
│   │   │   │   ├── resstr.h
│   │   │   │   ├── setuput.cpp
│   │   │   │   ├── setuput.h
│   │   │   │   ├── sources
│   │   │   │   ├── unattend.cpp
│   │   │   │   ├── usecert.cpp
│   │   │   │   ├── usecert.h
│   │   │   │   ├── websetup.h
│   │   │   │   ├── welcome.bmp
│   │   │   │   ├── wizpage.cpp
│   │   │   │   └── wizpage.h
│   │   │   ├── policy/
│   │   │   │   ├── default/
│   │   │   │   │   ├── atl.cpp
│   │   │   │   │   ├── certpdef.cpp
│   │   │   │   │   ├── certpdef.def
│   │   │   │   │   ├── certpdef.idl
│   │   │   │   │   ├── certpdef.rc
│   │   │   │   │   ├── certpent.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── module.cpp
│   │   │   │   │   ├── module.h
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── policy.cpp
│   │   │   │   │   ├── policy.h
│   │   │   │   │   ├── pollog.mc
│   │   │   │   │   ├── request.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── template.cpp
│   │   │   │   ├── expolicy/
│   │   │   │   │   ├── atl.cpp
│   │   │   │   │   ├── cemmchlp.h
│   │   │   │   │   ├── expolicy.cpp
│   │   │   │   │   ├── expolicy.def
│   │   │   │   │   ├── expolicy.dll
│   │   │   │   │   ├── expolicy.idl
│   │   │   │   │   ├── expolicy.rc
│   │   │   │   │   ├── exver.h
│   │   │   │   │   ├── iisver.h
│   │   │   │   │   ├── kmsattr.h
│   │   │   │   │   ├── listvw.cpp
│   │   │   │   │   ├── listvw.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── module.cpp
│   │   │   │   │   ├── module.h
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── policy.cpp
│   │   │   │   │   ├── policy.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── policyvb/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── policyvb.dll
│   │   │   │   │   ├── ia64/
│   │   │   │   │   │   └── policyvb.dll
│   │   │   │   │   ├── checkout.bat
│   │   │   │   │   ├── const.bas
│   │   │   │   │   ├── ifndef.sed
│   │   │   │   │   ├── main.bas
│   │   │   │   │   ├── makeconst.bat
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mssccprj.scc
│   │   │   │   │   ├── policy.cls
│   │   │   │   │   ├── policyvb.frm
│   │   │   │   │   ├── policyvb.vbp
│   │   │   │   │   ├── policyvb.vbw
│   │   │   │   │   ├── polman.cls
│   │   │   │   │   ├── putdll.bat
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── vb.sed
│   │   │   │   ├── sample/
│   │   │   │   │   ├── atl.cpp
│   │   │   │   │   ├── certpsam.cpp
│   │   │   │   │   ├── certpsam.def
│   │   │   │   │   ├── certpsam.idl
│   │   │   │   │   ├── certpsam.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── makefile.sdk
│   │   │   │   │   ├── mksdk.bat
│   │   │   │   │   ├── module.cpp
│   │   │   │   │   ├── module.h
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── policy.cpp
│   │   │   │   │   ├── policy.h
│   │   │   │   │   ├── policy0.cpp
│   │   │   │   │   ├── policy0.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── request.cpp
│   │   │   │   │   ├── request0.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sdk.sed
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── sample.mk
│   │   │   ├── requests/
│   │   │   │   ├── iis.req
│   │   │   │   └── keygen.req
│   │   │   ├── tools/
│   │   │   │   ├── cep/
│   │   │   │   │   ├── cepcab/
│   │   │   │   │   │   ├── cepsetup.sed
│   │   │   │   │   │   ├── license.txt
│   │   │   │   │   │   ├── list.txt
│   │   │   │   │   │   ├── mscephlp.htm
│   │   │   │   │   │   └── setup.inf
│   │   │   │   │   ├── mscep/
│   │   │   │   │   │   ├── cepasn.asn
│   │   │   │   │   │   ├── cepasn.c
│   │   │   │   │   │   ├── cepasn.cmd
│   │   │   │   │   │   ├── cepasn.h
│   │   │   │   │   │   ├── cepca.cpp
│   │   │   │   │   │   ├── cepcache.cpp
│   │   │   │   │   │   ├── cephash.cpp
│   │   │   │   │   │   ├── ceppswrd.cpp
│   │   │   │   │   │   ├── cepra.cpp
│   │   │   │   │   │   ├── global.hxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mscep.cpp
│   │   │   │   │   │   ├── mscep.rc
│   │   │   │   │   │   ├── mscep.src
│   │   │   │   │   │   ├── private.h
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── setup/
│   │   │   │   │   │   ├── res/
│   │   │   │   │   │   │   ├── cepsetup.ico
│   │   │   │   │   │   │   └── win2k.bmp
│   │   │   │   │   │   ├── cepsetup.cpp
│   │   │   │   │   │   ├── cepsetup.h
│   │   │   │   │   │   ├── cepsetup.rc
│   │   │   │   │   │   ├── errorhandling.h
│   │   │   │   │   │   ├── global.hxx
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── setuputil.cpp
│   │   │   │   │   │   ├── setuputil.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── common.h
│   │   │   │   ├── certie3/
│   │   │   │   │   ├── certie3.cpp
│   │   │   │   │   ├── certie3.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── certut/
│   │   │   │   │   ├── admin.cpp
│   │   │   │   │   ├── backup.cpp
│   │   │   │   │   ├── certdb2.h
│   │   │   │   │   ├── certutil.cpp
│   │   │   │   │   ├── certutil.h
│   │   │   │   │   ├── certutil.rc
│   │   │   │   │   ├── csprop2.h
│   │   │   │   │   ├── db2.cpp
│   │   │   │   │   ├── db2.h
│   │   │   │   │   ├── dbcnvt.cpp
│   │   │   │   │   ├── dbcore.cpp
│   │   │   │   │   ├── dbcore.h
│   │   │   │   │   ├── ds.cpp
│   │   │   │   │   ├── dump.cpp
│   │   │   │   │   ├── info.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── misc.cpp
│   │   │   │   │   ├── mkstring.bat
│   │   │   │   │   ├── odbc.cpp
│   │   │   │   │   ├── odbc.h
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── reg.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resstr.h
│   │   │   │   │   ├── scinfo.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── store.cpp
│   │   │   │   │   ├── tcainfo.cpp
│   │   │   │   │   ├── verify.cpp
│   │   │   │   │   └── view.cpp
│   │   │   │   ├── certvwr/
│   │   │   │   │   ├── certview.frm
│   │   │   │   │   ├── certvwr.exe
│   │   │   │   │   ├── certvwr.vbp
│   │   │   │   │   ├── certvwr.vbw
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── ocmlog/
│   │   │   │   │   └── ocmlog.bat
│   │   │   │   ├── tautoenr/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tautoenr.cpp
│   │   │   │   │   └── tautoenr.rc
│   │   │   │   ├── tcertcli/
│   │   │   │   │   ├── auto/
│   │   │   │   │   │   └── autoenrl.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcertcli.cpp
│   │   │   │   │   └── tcertcli.rc
│   │   │   │   ├── tinstall/
│   │   │   │   │   └── tinstall.cpp
│   │   │   │   ├── viewtest/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── viewtest.cpp
│   │   │   │   └── dirs
│   │   │   ├── dirs
│   │   │   ├── makefile.sdk
│   │   │   ├── mkallstr.bat
│   │   │   └── msaudite.mc
│   │   ├── scerpc/
│   │   │   ├── client/
│   │   │   │   ├── cgenericlogger.cpp
│   │   │   │   ├── cgenericlogger.h
│   │   │   │   ├── clntutil.cpp
│   │   │   │   ├── clntutil.h
│   │   │   │   ├── infget.cpp
│   │   │   │   ├── infwrite.cpp
│   │   │   │   ├── logger.cpp
│   │   │   │   ├── logger.h
│   │   │   │   ├── makefile
│   │   │   │   ├── polclnt.cpp
│   │   │   │   ├── polfiltr.cpp
│   │   │   │   ├── precedence.cpp
│   │   │   │   ├── precedence.h
│   │   │   │   ├── sceclnt.cpp
│   │   │   │   ├── scedll.cpp
│   │   │   │   ├── scedll.def
│   │   │   │   ├── scedll.rc
│   │   │   │   ├── scedllrc.h
│   │   │   │   ├── scerpc_c_stub.c
│   │   │   │   ├── scersop.mof
│   │   │   │   ├── setupcln.cpp
│   │   │   │   ├── smartptr.h
│   │   │   │   ├── sources
│   │   │   │   └── svcclnt.cpp
│   │   │   ├── escprov/
│   │   │   │   ├── podtest/
│   │   │   │   │   ├── classfac.cpp
│   │   │   │   │   ├── genericclass.cpp
│   │   │   │   │   ├── genericclass.h
│   │   │   │   │   ├── maindll.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── podbase.cpp
│   │   │   │   │   ├── podbase.h
│   │   │   │   │   ├── poddata.cpp
│   │   │   │   │   ├── poddata.h
│   │   │   │   │   ├── podprov.cpp
│   │   │   │   │   ├── podprov.def
│   │   │   │   │   ├── podprov.h
│   │   │   │   │   ├── podprov.mof
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── requestobject.cpp
│   │   │   │   │   ├── requestobject.h
│   │   │   │   │   └── sources
│   │   │   │   ├── attachment.cpp
│   │   │   │   ├── attachment.h
│   │   │   │   ├── audit.cpp
│   │   │   │   ├── audit.h
│   │   │   │   ├── compkey.cpp
│   │   │   │   ├── compkey.h
│   │   │   │   ├── database.cpp
│   │   │   │   ├── database.h
│   │   │   │   ├── eventlog.cpp
│   │   │   │   ├── eventlog.h
│   │   │   │   ├── extbase.cpp
│   │   │   │   ├── extbase.h
│   │   │   │   ├── extension.mof
│   │   │   │   ├── genericclass.cpp
│   │   │   │   ├── genericclass.h
│   │   │   │   ├── group.cpp
│   │   │   │   ├── group.h
│   │   │   │   ├── kerberos.cpp
│   │   │   │   ├── kerberos.h
│   │   │   │   ├── lockout.cpp
│   │   │   │   ├── lockout.h
│   │   │   │   ├── logrec.cpp
│   │   │   │   ├── logrec.h
│   │   │   │   ├── maindll.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── object.cpp
│   │   │   │   ├── object.h
│   │   │   │   ├── operation.cpp
│   │   │   │   ├── operation.h
│   │   │   │   ├── option.cpp
│   │   │   │   ├── option.h
│   │   │   │   ├── password.cpp
│   │   │   │   ├── password.h
│   │   │   │   ├── persistmgr.cpp
│   │   │   │   ├── persistmgr.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── regvalue.cpp
│   │   │   │   ├── regvalue.h
│   │   │   │   ├── requestobject.cpp
│   │   │   │   ├── requestobject.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rights.cpp
│   │   │   │   ├── rights.h
│   │   │   │   ├── scecore.idl
│   │   │   │   ├── sceparser.cpp
│   │   │   │   ├── sceparser.h
│   │   │   │   ├── sceprov.cpp
│   │   │   │   ├── sceprov.def
│   │   │   │   ├── sceprov.h
│   │   │   │   ├── sceprov.mof
│   │   │   │   ├── sceprov.rc
│   │   │   │   ├── sceprov.rgs
│   │   │   │   ├── sceprov_{38a3b1c2-606f-4c95-80bf-42b524c3eaa3}.sld
│   │   │   │   ├── sequence.cpp
│   │   │   │   ├── sequence.h
│   │   │   │   ├── service.cpp
│   │   │   │   ├── service.h
│   │   │   │   ├── sources
│   │   │   │   ├── support.cpp
│   │   │   │   ├── support.h
│   │   │   │   ├── template.cpp
│   │   │   │   ├── template.h
│   │   │   │   ├── tranx.cpp
│   │   │   │   └── tranx.h
│   │   │   ├── exe/
│   │   │   │   ├── makefile
│   │   │   │   ├── secedit.c
│   │   │   │   ├── secedit.rc
│   │   │   │   ├── secedit_{3a7ac468-f825-4524-8821-ceeb95e4f174}.sld
│   │   │   │   ├── sources
│   │   │   │   └── stringid.h
│   │   │   ├── fileshr/
│   │   │   │   ├── makefile
│   │   │   │   ├── smbdll.rc
│   │   │   │   ├── smbdllrc.h
│   │   │   │   ├── smbsvc.cpp
│   │   │   │   ├── smbsvc.def
│   │   │   │   ├── smbsvcp.h
│   │   │   │   ├── sources
│   │   │   │   ├── util.cpp
│   │   │   │   └── util.h
│   │   │   ├── idl/
│   │   │   │   ├── makefile
│   │   │   │   ├── sceimp.h
│   │   │   │   ├── sceimp.idl
│   │   │   │   ├── scerpc.acf
│   │   │   │   ├── scerpc.idl
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── analyze.cpp
│   │   │   │   ├── config.cpp
│   │   │   │   ├── convert.cpp
│   │   │   │   ├── dsgroups.cpp
│   │   │   │   ├── dsobject.cpp
│   │   │   │   ├── dumpnt.c
│   │   │   │   ├── dumpnt.h
│   │   │   │   ├── editsave.cpp
│   │   │   │   ├── errlog.cpp
│   │   │   │   ├── inftojet.cpp
│   │   │   │   ├── kerberos.cpp
│   │   │   │   ├── kerberos.h
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.cpp
│   │   │   │   ├── pfget.cpp
│   │   │   │   ├── pfp.h
│   │   │   │   ├── pfset.cpp
│   │   │   │   ├── polsrv.cpp
│   │   │   │   ├── queue.cpp
│   │   │   │   ├── queue.h
│   │   │   │   ├── regvalue.cpp
│   │   │   │   ├── regvalue.h
│   │   │   │   ├── scejet.cpp
│   │   │   │   ├── scejetp.h
│   │   │   │   ├── scep.h
│   │   │   │   ├── scerpc_s_stub.c
│   │   │   │   ├── scesrv.cpp
│   │   │   │   ├── scesrv.def
│   │   │   │   ├── scesrv.rc
│   │   │   │   ├── scesrvrc.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── serverp.h
│   │   │   │   ├── service.cpp
│   │   │   │   ├── service.h
│   │   │   │   ├── setupsrv.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── srvrpcp.h
│   │   │   │   ├── srvutil.cpp
│   │   │   │   ├── srvutil.h
│   │   │   │   ├── svcsrv.cpp
│   │   │   │   └── tree.cpp
│   │   │   ├── specs/
│   │   │   │   └── scts_design.doc
│   │   │   ├── common.cpp
│   │   │   ├── common.h
│   │   │   ├── common.rc
│   │   │   ├── commonrc.h
│   │   │   ├── dirs
│   │   │   ├── hashtable.cpp
│   │   │   ├── hashtable.h
│   │   │   ├── headers.h
│   │   │   ├── infp.h
│   │   │   ├── sceengine_{c336f2e5-4eb2-4974-8f82-0591e13138cd}.sld
│   │   │   ├── sceenginepro_{c336f2e5-4eb2-4974-8f82-0591e13138cd}.sld
│   │   │   ├── scemm.cpp
│   │   │   ├── scemm.h
│   │   │   ├── sceutil.cpp
│   │   │   ├── sceutil.h
│   │   │   ├── splay.cpp
│   │   │   ├── splay.h
│   │   │   ├── strsd.cpp
│   │   │   └── uevents.mc
│   │   ├── smartcrd/
│   │   │   ├── common/
│   │   │   │   ├── commona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── commonw/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── buffers.cpp
│   │   │   │   ├── changedb.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── misc.cpp
│   │   │   │   ├── noncom.cpp
│   │   │   │   ├── ntacls.cpp
│   │   │   │   ├── querydb.cpp
│   │   │   │   ├── registry.cpp
│   │   │   │   └── text.cpp
│   │   │   ├── controls/
│   │   │   │   ├── certprop/
│   │   │   │   │   ├── certprop.cpp
│   │   │   │   │   ├── certprop.h
│   │   │   │   │   ├── certprop.rc
│   │   │   │   │   ├── certprop.reg
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── common/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── rdrstate.cpp
│   │   │   │   │   ├── senv.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.cpp
│   │   │   │   ├── inc/
│   │   │   │   │   ├── cmnui.h
│   │   │   │   │   ├── cmnuilb.h
│   │   │   │   │   ├── rdrstate.h
│   │   │   │   │   ├── senv.h
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── scalert/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   └── scalert.rc2
│   │   │   │   │   ├── cmnstat.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── miscdef.h
│   │   │   │   │   ├── notfywin.cpp
│   │   │   │   │   ├── notfywin.h
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── resmgrst.cpp
│   │   │   │   │   ├── resmgrst.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.hm
│   │   │   │   │   ├── scalert.cpp
│   │   │   │   │   ├── scalert.h
│   │   │   │   │   ├── scalert.rc
│   │   │   │   │   ├── scalert.reg
│   │   │   │   │   ├── scalert.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── statdlg.cpp
│   │   │   │   │   ├── statdlg.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── scarddlg/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── arrow.ico
│   │   │   │   │   │   ├── checked.ico
│   │   │   │   │   │   ├── insert.ico
│   │   │   │   │   │   ├── rdrempt2.ico
│   │   │   │   │   │   ├── rdrempty.ico
│   │   │   │   │   │   ├── rdrload2.ico
│   │   │   │   │   │   ├── rdrloade.ico
│   │   │   │   │   │   ├── remove.ico
│   │   │   │   │   │   ├── scarddlg.rc2
│   │   │   │   │   │   ├── smartcd.bmp
│   │   │   │   │   │   └── smartcd.ico
│   │   │   │   │   ├── chngpdlg.cpp
│   │   │   │   │   ├── chngpdlg.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── miscdef.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.hm
│   │   │   │   │   ├── scarddlg.cpp
│   │   │   │   │   ├── scarddlg.def
│   │   │   │   │   ├── scarddlg.rc
│   │   │   │   │   ├── scdlg.h
│   │   │   │   │   ├── schlparr.h
│   │   │   │   │   ├── scinsbar.cpp
│   │   │   │   │   ├── scinsbar.h
│   │   │   │   │   ├── scinsdlg.cpp
│   │   │   │   │   ├── scinsdlg.h
│   │   │   │   │   ├── sclmsg.mc
│   │   │   │   │   ├── scsearch.cpp
│   │   │   │   │   ├── scsearch.h
│   │   │   │   │   ├── scuidlg.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── scuisupp/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── scuisupp.cpp
│   │   │   │   │   ├── scuisupp.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── dirs
│   │   │   │   ├── statmon.cpp
│   │   │   │   └── statmon.h
│   │   │   ├── icons/
│   │   │   │   ├── odne.ico
│   │   │   │   ├── oexc.ico
│   │   │   │   ├── oprb.ico
│   │   │   │   ├── oqst.ico
│   │   │   │   ├── rdr.ico
│   │   │   │   ├── rdrcd.ico
│   │   │   │   ├── rdrcdinf.ico
│   │   │   │   ├── rdrcdlk.ico
│   │   │   │   ├── rdrcdno.ico
│   │   │   │   ├── rdrcdprb.ico
│   │   │   │   └── rdrcdqst.ico
│   │   │   ├── inc/
│   │   │   │   ├── buffers.h
│   │   │   │   ├── calaislb.h
│   │   │   │   ├── changedb.h
│   │   │   │   ├── clbmisc.h
│   │   │   │   ├── dynarray.h
│   │   │   │   ├── handles.h
│   │   │   │   ├── noncom.h
│   │   │   │   ├── ntacls.h
│   │   │   │   ├── querydb.h
│   │   │   │   ├── registry.h
│   │   │   │   ├── scardlib.h
│   │   │   │   ├── scevents.h
│   │   │   │   └── text.h
│   │   │   ├── newssp/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── scarddat.h
│   │   │   │   │   ├── scarddat.idl
│   │   │   │   │   ├── scardmgr.h
│   │   │   │   │   ├── scardmgr.idl
│   │   │   │   │   ├── scardsrv.h
│   │   │   │   │   ├── scardsrv.idl
│   │   │   │   │   ├── scardssp.idl
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sspguid.h
│   │   │   │   │   ├── sspserr.h
│   │   │   │   │   ├── sspsidl.h
│   │   │   │   │   └── sspsidl.idl
│   │   │   │   ├── scardssp/
│   │   │   │   │   ├── bytebuffer.cpp
│   │   │   │   │   ├── bytebuffer.h
│   │   │   │   │   ├── bytebuffer.rgs
│   │   │   │   │   ├── conversion.cpp
│   │   │   │   │   ├── conversion.h
│   │   │   │   │   ├── database.cpp
│   │   │   │   │   ├── database.h
│   │   │   │   │   ├── database.rgs
│   │   │   │   │   ├── dlldatax.c
│   │   │   │   │   ├── dlldatax.h
│   │   │   │   │   ├── iso7816.cpp
│   │   │   │   │   ├── iso7816.h
│   │   │   │   │   ├── iso7816.rgs
│   │   │   │   │   ├── locate.cpp
│   │   │   │   │   ├── locate.h
│   │   │   │   │   ├── locate.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── proto_t0.cpp
│   │   │   │   │   ├── proto_t1.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── scard.cpp
│   │   │   │   │   ├── scard.h
│   │   │   │   │   ├── scard.rgs
│   │   │   │   │   ├── scardcmd.cpp
│   │   │   │   │   ├── scardcmd.h
│   │   │   │   │   ├── scardcmd.rgs
│   │   │   │   │   ├── scardssp.cpp
│   │   │   │   │   ├── scardssp.def
│   │   │   │   │   ├── scardssp.rc
│   │   │   │   │   ├── scardssp.rc2
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── typeconv.cpp
│   │   │   │   │   ├── typeconv.h
│   │   │   │   │   └── typeconv.rgs
│   │   │   │   └── dirs
│   │   │   ├── sclogon/
│   │   │   │   ├── bat/
│   │   │   │   │   ├── bumpstat.bat
│   │   │   │   │   ├── dosum.bat
│   │   │   │   │   ├── initvals.bat
│   │   │   │   │   └── scbot.bat
│   │   │   │   ├── makefile
│   │   │   │   ├── sclogon.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── unicodes.cpp
│   │   │   │   └── unicodes.h
│   │   │   ├── sclogon2/
│   │   │   │   ├── makefile
│   │   │   │   ├── sclogon2.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── unicodes.cpp
│   │   │   │   └── unicodes.h
│   │   │   ├── server/
│   │   │   │   ├── client/
│   │   │   │   │   ├── card.ico
│   │   │   │   │   ├── client.h
│   │   │   │   │   ├── context.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── redirect.cpp
│   │   │   │   │   ├── redirect.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── scardmsg.mch
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── winscard.cpp
│   │   │   │   │   ├── winscard.def
│   │   │   │   │   ├── winscard.rc
│   │   │   │   │   ├── winscarda.cpp
│   │   │   │   │   └── winscardw.cpp
│   │   │   │   ├── comms/
│   │   │   │   │   ├── calmsgs.cpp
│   │   │   │   │   ├── comchanl.cpp
│   │   │   │   │   ├── cominitr.cpp
│   │   │   │   │   ├── comobjs.cpp
│   │   │   │   │   ├── comrspnd.cpp
│   │   │   │   │   ├── locks.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── scevents.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── startsvr.cpp
│   │   │   │   ├── inc/
│   │   │   │   │   ├── calcom.h
│   │   │   │   │   ├── calmsgs.h
│   │   │   │   │   ├── ctrllib.h
│   │   │   │   │   └── locks.h
│   │   │   │   ├── scardsvr/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── scappdev.cpp
│   │   │   │   │   ├── scardmsg.mch
│   │   │   │   │   ├── scardsvr.cpp
│   │   │   │   │   ├── scardsvr.rc
│   │   │   │   │   ├── scardsvr.rc2
│   │   │   │   │   ├── sources
│   │   │   │   │   └── waitsam.cpp
│   │   │   │   ├── scredir/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── scredir.acf
│   │   │   │   │   ├── scredir.cpp
│   │   │   │   │   ├── scredir.def
│   │   │   │   │   ├── sources
│   │   │   │   │   └── version.rc
│   │   │   │   ├── server/
│   │   │   │   │   ├── calserve.h
│   │   │   │   │   ├── control.cpp
│   │   │   │   │   ├── dispatch.cpp
│   │   │   │   │   ├── driver.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── reader.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── debuglog.reg
│   │   │   │   ├── dirs
│   │   │   │   ├── scsrv_95.reg
│   │   │   │   └── scsrv_nt.reg
│   │   │   ├── tools/
│   │   │   │   ├── changpin/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   ├── changepin.ico
│   │   │   │   │   │   └── changepin.rc2
│   │   │   │   │   ├── chpin.cpp
│   │   │   │   │   ├── chpin.h
│   │   │   │   │   ├── chpin.rc
│   │   │   │   │   ├── chpindlg.cpp
│   │   │   │   │   ├── chpindlg.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── checksc/
│   │   │   │   │   ├── checksc.cpp
│   │   │   │   │   ├── checksc.h
│   │   │   │   │   ├── checksc.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cspsigck/
│   │   │   │   │   ├── cspsigck.cpp
│   │   │   │   │   ├── cspsigck.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── csptrace/
│   │   │   │   │   ├── csptrace.cpp
│   │   │   │   │   ├── csptrace.h
│   │   │   │   │   ├── csptrace.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── showtrace.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tcltrace.cpp
│   │   │   │   │   └── trcutils.cpp
│   │   │   │   ├── invmap/
│   │   │   │   │   ├── invmap.cpp
│   │   │   │   │   ├── invmap.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── kits/
│   │   │   │   │   ├── base/
│   │   │   │   │   │   ├── baselic.mdf
│   │   │   │   │   │   ├── baseunl.mdf
│   │   │   │   │   │   ├── build.bat
│   │   │   │   │   │   ├── license.txt
│   │   │   │   │   │   ├── list.txt
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   └── scbase.inf
│   │   │   │   │   ├── ddk/
│   │   │   │   │   │   ├── build.bat
│   │   │   │   │   │   ├── build.inf
│   │   │   │   │   │   ├── license.txt
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── scddk.inf
│   │   │   │   │   │   └── scddk.mdf
│   │   │   │   │   ├── sdk/
│   │   │   │   │   │   ├── build.bat
│   │   │   │   │   │   ├── license.txt
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── scsdk.inf
│   │   │   │   │   │   └── scsdk.mdf
│   │   │   │   │   ├── win9xddk/
│   │   │   │   │   │   ├── build.bat
│   │   │   │   │   │   ├── build.inf
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── scddk.inf
│   │   │   │   │   │   └── scddk.mdf
│   │   │   │   │   ├── buildrc.bat
│   │   │   │   │   ├── master.bat
│   │   │   │   │   └── place.bat
│   │   │   │   ├── libs/
│   │   │   │   │   └── dirs
│   │   │   │   ├── sctest/
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── log.h
│   │   │   │   │   │   └── tstring.h
│   │   │   │   │   ├── log/
│   │   │   │   │   │   ├── log/
│   │   │   │   │   │   │   ├── log.cpp
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── loga/
│   │   │   │   │   │   │   ├── loga.cpp
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── logw/
│   │   │   │   │   │   │   ├── logw.cpp
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── logpriv.h
│   │   │   │   │   │   └── logt.cpp
│   │   │   │   │   ├── sctest/
│   │   │   │   │   │   ├── apiproxy.c
│   │   │   │   │   │   ├── item.cpp
│   │   │   │   │   │   ├── item.h
│   │   │   │   │   │   ├── logscard.cpp
│   │   │   │   │   │   ├── logscard.h
│   │   │   │   │   │   ├── logwpscproxy.cpp
│   │   │   │   │   │   ├── logwpscproxy.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── marshalpc.c
│   │   │   │   │   │   ├── marshalpc.h
│   │   │   │   │   │   ├── part.cpp
│   │   │   │   │   │   ├── part.h
│   │   │   │   │   │   ├── sctest.cpp
│   │   │   │   │   │   ├── sctest.rc
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── test1.cpp
│   │   │   │   │   │   ├── test2.cpp
│   │   │   │   │   │   ├── test3.cpp
│   │   │   │   │   │   ├── test3savs.cpp
│   │   │   │   │   │   ├── test4.cpp
│   │   │   │   │   │   ├── test4.h
│   │   │   │   │   │   ├── test5.cpp
│   │   │   │   │   │   ├── test6.cpp
│   │   │   │   │   │   ├── test7.cpp
│   │   │   │   │   │   ├── testitem.cpp
│   │   │   │   │   │   ├── testitem.h
│   │   │   │   │   │   ├── testyyy.cpp
│   │   │   │   │   │   ├── transmit.c
│   │   │   │   │   │   ├── wpscoserr.mc
│   │   │   │   │   │   └── wpscproxy.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── sctest.dsp
│   │   │   │   │   └── sctest.dsw
│   │   │   │   ├── sctrace/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sctrace.cpp
│   │   │   │   │   ├── sctrace.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── svrapp/
│   │   │   │   │   ├── res/
│   │   │   │   │   │   └── svrapp.ico
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── scappdev.cpp
│   │   │   │   │   ├── scappmsg.mc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── svrapp.cpp
│   │   │   │   │   ├── svrapp.h
│   │   │   │   │   ├── svrapp.rc
│   │   │   │   │   ├── svrapp.rc2
│   │   │   │   │   ├── svrappdlg.cpp
│   │   │   │   │   └── svrappdlg.h
│   │   │   │   ├── tclcrypt/
│   │   │   │   │   ├── cspdirct.cpp
│   │   │   │   │   ├── cspdirct.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── reference.txt
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── scext.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tclappinit.c
│   │   │   │   │   ├── tclcrypt.cpp
│   │   │   │   │   ├── tclcrypt.rc
│   │   │   │   │   ├── tclcrypt.rc2
│   │   │   │   │   ├── tcldllutil.h
│   │   │   │   │   ├── tclhelp.c
│   │   │   │   │   ├── tclhelp.h
│   │   │   │   │   ├── tclrdcmd.cpp
│   │   │   │   │   ├── tclrdcmd.h
│   │   │   │   │   ├── thread.cpp
│   │   │   │   │   └── try.c
│   │   │   │   └── dirs
│   │   │   ├── dirs
│   │   │   ├── smart_card_subsystem.sld
│   │   │   └── smart_card_subsystem_component_description.htm
│   │   ├── w32time/
│   │   │   ├── idl/
│   │   │   │   ├── imports.h
│   │   │   │   ├── imports.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── timeif.acf
│   │   │   │   └── timeif.idl
│   │   │   ├── lib/
│   │   │   │   ├── accuratesyscalls.cpp
│   │   │   │   ├── accuratesyscalls.h
│   │   │   │   ├── atomicint64.inl
│   │   │   │   ├── dcinfo.cpp
│   │   │   │   ├── dcinfo.h
│   │   │   │   ├── debugwprintf.cpp
│   │   │   │   ├── debugwprintf.h
│   │   │   │   ├── endianswap.inl
│   │   │   │   ├── errorhandling.h
│   │   │   │   ├── localizedwprintf.cpp
│   │   │   │   ├── localizedwprintf.h
│   │   │   │   ├── makefile
│   │   │   │   ├── myautoptr.h
│   │   │   │   ├── ntpbase.cpp
│   │   │   │   ├── ntpbase.h
│   │   │   │   ├── pch.h
│   │   │   │   ├── pinglib.cpp
│   │   │   │   ├── pinglib.h
│   │   │   │   ├── policy.cpp
│   │   │   │   ├── policy.h
│   │   │   │   ├── sources
│   │   │   │   └── w32tmconsts.h
│   │   │   ├── parser/
│   │   │   │   ├── bhcommon.ver
│   │   │   │   ├── bhver.h
│   │   │   │   ├── makefile
│   │   │   │   ├── ntpparser.cpp
│   │   │   │   ├── ntpparser.def
│   │   │   │   ├── ntpparser.rc
│   │   │   │   └── sources
│   │   │   ├── w32tclnt/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── timeif_client.c
│   │   │   │   └── w32tclnt.cpp
│   │   │   ├── w32time/
│   │   │   │   ├── errtofilelog.h
│   │   │   │   ├── logging.cpp
│   │   │   │   ├── logging.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mycritsec.cpp
│   │   │   │   ├── mycritsec.h
│   │   │   │   ├── mytimer.cpp
│   │   │   │   ├── mytimer.h
│   │   │   │   ├── ntpprov.cpp
│   │   │   │   ├── ntpprov.h
│   │   │   │   ├── pch.h
│   │   │   │   ├── provdispatch.cpp
│   │   │   │   ├── register.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── timeif_server.c
│   │   │   │   ├── w32time.cpp
│   │   │   │   ├── w32time.def
│   │   │   │   ├── w32time.rc
│   │   │   │   └── w32timemsg.mc
│   │   │   ├── w32timep/
│   │   │   │   ├── config.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── w32tm/
│   │   │   │   ├── cmdargs.cpp
│   │   │   │   ├── cmdargs.h
│   │   │   │   ├── makefile
│   │   │   │   ├── othercmds.cpp
│   │   │   │   ├── othercmds.h
│   │   │   │   ├── pch.h
│   │   │   │   ├── servicehost.cpp
│   │   │   │   ├── servicehost.h
│   │   │   │   ├── sources
│   │   │   │   ├── timemonitor.cpp
│   │   │   │   ├── timemonitor.h
│   │   │   │   ├── w32tm.cpp
│   │   │   │   ├── w32tm.rc
│   │   │   │   ├── w32tmmsg.mc
│   │   │   │   └── w32tmrc.h
│   │   │   ├── dirs
│   │   │   ├── time_service_component_description.htm
│   │   │   ├── time_service_exe_{ce8e2098-10a4-4001-8c4a-0f5bb38afff1}.sld
│   │   │   └── time_service_{28896fe4-dfd9-44fc-9874-82e092a1b706}.sld
│   │   └── dirs
│   ├── tools/
│   │   ├── cacls2/
│   │   │   ├── common/
│   │   │   │   ├── caclscom.c
│   │   │   │   ├── caclscom.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dacls/
│   │   │   │   ├── dacls.c
│   │   │   │   ├── makefile
│   │   │   │   ├── res.rc
│   │   │   │   └── sources
│   │   │   ├── sacls/
│   │   │   │   ├── makefile
│   │   │   │   ├── res.rc
│   │   │   │   ├── sacls.c
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── delegate/
│   │   │   ├── delegate.c
│   │   │   ├── delegate.h
│   │   │   ├── ldap.c
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── dsacls/
│   │   │   ├── cacls.rc
│   │   │   ├── caclsmsg.mc
│   │   │   ├── dsace.cpp
│   │   │   ├── dsace.h
│   │   │   ├── dsacls.cpp
│   │   │   ├── dsacls.h
│   │   │   ├── makefile
│   │   │   ├── refresh.cpp
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── utils.cpp
│   │   │   └── utils.h
│   │   ├── dssetdc/
│   │   │   ├── dssetdc.c
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── expired/
│   │   │   ├── expired.cxx
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── getcerts/
│   │   │   ├── getcerts.cxx
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── joindom/
│   │   │   ├── joindom.c
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── k5import/
│   │   │   ├── k5import.cxx
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── kerbconf/
│   │   │   ├── kerbconf.c
│   │   │   ├── kerbconf.h
│   │   │   ├── kerbconf.rc
│   │   │   ├── kerbconfres.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── kerbpol/
│   │   │   ├── kerbpol.c
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── kerbtray/
│   │   │   ├── clock00.ico
│   │   │   ├── clock05.ico
│   │   │   ├── clock10.ico
│   │   │   ├── clock15.ico
│   │   │   ├── clock20.ico
│   │   │   ├── clock25.ico
│   │   │   ├── clock30.ico
│   │   │   ├── clock35.ico
│   │   │   ├── clock40.ico
│   │   │   ├── clock45.ico
│   │   │   ├── clock50.ico
│   │   │   ├── clock55.ico
│   │   │   ├── clock60.ico
│   │   │   ├── clockexp.ico
│   │   │   ├── clocktkt.ico
│   │   │   ├── domain.ico
│   │   │   ├── kerbtray.c
│   │   │   ├── kerbtray.h
│   │   │   ├── kerbtray.rc
│   │   │   ├── keys.ico
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── keytab2/
│   │   │   ├── inc/
│   │   │   │   ├── common.h
│   │   │   │   ├── globals.hxx
│   │   │   │   ├── keytab.h
│   │   │   │   ├── macros.h
│   │   │   │   └── master.h
│   │   │   ├── keytab/
│   │   │   │   ├── inc/
│   │   │   │   │   └── keyfunc.h
│   │   │   │   ├── ktpass/
│   │   │   │   │   ├── main.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── res.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── ldlib/
│   │   │   │   │   ├── delegation.c
│   │   │   │   │   ├── delegation.h
│   │   │   │   │   ├── delegtools.c
│   │   │   │   │   ├── delegtools.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── secprinc.c
│   │   │   │   │   ├── secprinc.h
│   │   │   │   │   ├── setprop.c
│   │   │   │   │   ├── sources
│   │   │   │   │   └── unimacro.h
│   │   │   │   ├── lib/
│   │   │   │   │   ├── keytab.c
│   │   │   │   │   ├── keytypes.c
│   │   │   │   │   ├── keytypes.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mkkey.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── utest.c
│   │   │   │   │   └── utest2.c
│   │   │   │   └── dirs
│   │   │   ├── opt/
│   │   │   │   ├── cleanup.c
│   │   │   │   ├── client.h
│   │   │   │   ├── compare.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── enum.c
│   │   │   │   ├── help.c
│   │   │   │   ├── makefile
│   │   │   │   ├── nonnull.c
│   │   │   │   ├── obsolete.c
│   │   │   │   ├── options.h
│   │   │   │   ├── parse.c
│   │   │   │   ├── private.h
│   │   │   │   ├── sources
│   │   │   │   ├── store.c
│   │   │   │   ├── sublist.c
│   │   │   │   ├── unparse.c
│   │   │   │   ├── utest.c
│   │   │   │   └── utest3.c
│   │   │   ├── sync/
│   │   │   │   ├── common/
│   │   │   │   │   └── defs.h
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── ksetup/
│   │   │   ├── dmpstate.cxx
│   │   │   ├── domain.cxx
│   │   │   ├── everything.hxx
│   │   │   ├── main.cxx
│   │   │   ├── makefile
│   │   │   ├── mapuser.cxx
│   │   │   ├── misccmds.cxx
│   │   │   ├── realmflags.cxx
│   │   │   ├── res.rc
│   │   │   ├── servers.cxx
│   │   │   ├── sources
│   │   │   ├── strings.cxx
│   │   │   └── support.cxx
│   │   ├── moveme/
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dialogs.dlg
│   │   │   ├── dialogs.h
│   │   │   ├── makefile
│   │   │   ├── moveme.c
│   │   │   ├── moveme.h
│   │   │   ├── moveme.ico
│   │   │   ├── moveui.c
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   ├── strings.h
│   │   │   ├── strings.rc
│   │   │   └── util.c
│   │   ├── setspn/
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── setspn.c
│   │   │   └── sources
│   │   ├── stampdns/
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   └── stampdns.c
│   │   ├── syskey/
│   │   │   ├── dialogs.dlg
│   │   │   ├── dialogs.h
│   │   │   ├── locked.ico
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── miscid.h
│   │   │   ├── res.rc
│   │   │   ├── rng.c
│   │   │   ├── rng.h
│   │   │   ├── samlock.c
│   │   │   ├── samlock.h
│   │   │   ├── sbdisk.ico
│   │   │   ├── sbpw.ico
│   │   │   ├── sources
│   │   │   ├── strings.h
│   │   │   └── strings.rc
│   │   ├── trustdom2/
│   │   │   ├── luok.cmd
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   ├── trust-tp.txt
│   │   │   ├── trustdom.c
│   │   │   └── trustdom.ico
│   │   ├── users/
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   ├── sources
│   │   │   └── users.cxx
│   │   └── dirs
│   ├── winsafer/
│   │   ├── test/
│   │   │   ├── amisafe/
│   │   │   │   ├── res/
│   │   │   │   │   ├── amisafe.ico
│   │   │   │   │   ├── amisafe.rc2
│   │   │   │   │   └── bitmap1.bmp
│   │   │   │   ├── amisafe.cpp
│   │   │   │   ├── amisafe.h
│   │   │   │   ├── amisafe.rc
│   │   │   │   ├── amisafedlg.cpp
│   │   │   │   ├── amisafedlg.h
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── security.cpp
│   │   │   │   ├── security.h
│   │   │   │   ├── sendmail.cpp
│   │   │   │   ├── sendmail.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── canon/
│   │   │   │   ├── canon.c
│   │   │   │   ├── canon.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cmptoktst/
│   │   │   │   ├── cmptoktst.cpp
│   │   │   │   ├── cmptoktst.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── desktops/
│   │   │   │   ├── cmdhand.cpp
│   │   │   │   ├── cmdhand.h
│   │   │   │   ├── dbg.h
│   │   │   │   ├── desks.bmp
│   │   │   │   ├── deskspc.cpp
│   │   │   │   ├── deskspc.h
│   │   │   │   ├── deskspc.rc
│   │   │   │   ├── desktop.cpp
│   │   │   │   ├── desktop.h
│   │   │   │   ├── ico00002.ico
│   │   │   │   ├── ico00003.ico
│   │   │   │   ├── ico00004.ico
│   │   │   │   ├── ico00005.ico
│   │   │   │   ├── ico00006.ico
│   │   │   │   ├── ico00007.ico
│   │   │   │   ├── ico00008.ico
│   │   │   │   ├── ico00009.ico
│   │   │   │   ├── ico00010.ico
│   │   │   │   ├── ico00011.ico
│   │   │   │   ├── ico00012.ico
│   │   │   │   ├── icon2.ico
│   │   │   │   ├── icon3.ico
│   │   │   │   ├── icon4.ico
│   │   │   │   ├── icon5.ico
│   │   │   │   ├── makefile
│   │   │   │   ├── md.ico
│   │   │   │   ├── md01.ico
│   │   │   │   ├── md02.ico
│   │   │   │   ├── md03.ico
│   │   │   │   ├── md04.ico
│   │   │   │   ├── md05.ico
│   │   │   │   ├── md06.ico
│   │   │   │   ├── md07.ico
│   │   │   │   ├── md08.ico
│   │   │   │   ├── mdtask.ico
│   │   │   │   ├── mdwin01.ico
│   │   │   │   ├── mdwin02.ico
│   │   │   │   ├── mdwin03.ico
│   │   │   │   ├── mdwin04.ico
│   │   │   │   ├── mdwin05.ico
│   │   │   │   ├── mdwin06.ico
│   │   │   │   ├── menu.cpp
│   │   │   │   ├── menu.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── registry.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── splash.cpp
│   │   │   │   ├── splash.h
│   │   │   │   ├── user.cpp
│   │   │   │   ├── user.h
│   │   │   │   └── win_icon.ico
│   │   │   ├── guesslev/
│   │   │   │   ├── guesslev.cpp
│   │   │   │   ├── guesslev.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── isexe/
│   │   │   │   ├── isexe.c
│   │   │   │   ├── isexe.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── saferbox/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── saferbox.c
│   │   │   │   ├── saferbox.ico
│   │   │   │   ├── saferbox.rc
│   │   │   │   └── sources
│   │   │   ├── enable-all-safer-levels.reg
│   │   │   ├── enable-safer-exe-enforcement.reg
│   │   │   ├── safetest.html
│   │   │   └── setacl.cmd
│   │   ├── makefile
│   │   ├── pch.h
│   │   ├── safecann.c
│   │   ├── safecat.c
│   │   ├── safeext.c
│   │   ├── safeget.c
│   │   ├── safehand.c
│   │   ├── safeiden.c
│   │   ├── safeidep.c
│   │   ├── safeinit.c
│   │   ├── safelevp.c
│   │   ├── safelog.c
│   │   ├── safepath.c
│   │   ├── safepol.c
│   │   ├── safepolr.c
│   │   ├── saferp.h
│   │   ├── safeset.c
│   │   ├── safewild.c
│   │   ├── safewild.h
│   │   └── sources
│   ├── dirs
│   └── roadmap.txt
├── win32/
│   ├── accctrl2/
│   │   ├── drt/
│   │   │   ├── accdrt.dat
│   │   │   ├── aclapi.c
│   │   │   ├── makefile
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── accacc.hxx
│   │   │   ├── aclpch.hxx
│   │   │   ├── apiutil.hxx
│   │   │   ├── cacl.hxx
│   │   │   ├── iterator.hxx
│   │   │   └── marta.h
│   │   ├── src/
│   │   │   ├── accacc.cxx
│   │   │   ├── aclapi.cxx
│   │   │   ├── aclapiex.cxx
│   │   │   ├── aclpch.hxx
│   │   │   ├── cacl.cxx
│   │   │   ├── convert.cxx
│   │   │   ├── iterator.cxx
│   │   │   ├── makefile
│   │   │   ├── marta.c
│   │   │   ├── sources
│   │   │   └── trustee.cxx
│   │   └── dirs
│   ├── advapi/
│   │   ├── feclient/
│   │   │   ├── feclient.cpp
│   │   │   ├── feclient.def
│   │   │   ├── feclient.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── tlogon.c
│   │   ├── tpriv.c
│   │   └── tuser.c
│   ├── credui/
│   │   ├── creduit/
│   │   │   ├── creduit.cxx
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── api.cpp
│   │   ├── banner.bmp
│   │   ├── consmsg.mc
│   │   ├── controls.cpp
│   │   ├── controls.hpp
│   │   ├── credential_management_ui_{a9296fb5-08a3-4183-8909-b35dda1ce4e9}.sld
│   │   ├── credui.ico
│   │   ├── credui.manifest
│   │   ├── credui.rc
│   │   ├── credui.src
│   │   ├── credui_component_description.htm
│   │   ├── dialogs.cpp
│   │   ├── dialogs.hpp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── net.bmp
│   │   ├── netleft.bmp
│   │   ├── netmid.bmp
│   │   ├── netright.bmp
│   │   ├── ppbrand.bmp
│   │   ├── precomp.hpp
│   │   ├── pswchg.cpp
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── types.bmp
│   │   ├── utils.cpp
│   │   └── utils.hpp
│   ├── ntcrypto/
│   │   ├── autoenrl/
│   │   │   ├── csenroll/
│   │   │   │   ├── convert.c
│   │   │   │   ├── enroll.c
│   │   │   │   ├── enroll.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── pautoenr/
│   │   │   │   ├── res/
│   │   │   │   │   ├── cert.ico
│   │   │   │   │   ├── enroll.ico
│   │   │   │   │   └── key.ico
│   │   │   │   ├── autoenro.cpp
│   │   │   │   ├── autoenro.h
│   │   │   │   ├── autolog.mc
│   │   │   │   ├── makefile
│   │   │   │   ├── pautoenr.c
│   │   │   │   ├── pautoenr.def
│   │   │   │   ├── pautoenr.manifest
│   │   │   │   ├── pautoenr.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.hm
│   │   │   │   ├── resource.rc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── contman/
│   │   │   ├── contman.c
│   │   │   ├── makefile
│   │   │   ├── policy.c
│   │   │   └── sources
│   │   ├── dssinc/
│   │   │   ├── context.h
│   │   │   ├── cryptdsa.h
│   │   │   ├── crypto.h
│   │   │   ├── csp.h
│   │   │   ├── des_key.h
│   │   │   ├── dh_key.h
│   │   │   ├── dss_key.h
│   │   │   ├── fxupbn.h
│   │   │   ├── handle.h
│   │   │   ├── hash.h
│   │   │   ├── key.h
│   │   │   ├── mem.h
│   │   │   ├── protstr.h
│   │   │   ├── queue.h
│   │   │   ├── reg.h
│   │   │   ├── schderiv.h
│   │   │   └── user.h
│   │   ├── fips/
│   │   │   ├── driver/
│   │   │   │   ├── algself.c
│   │   │   │   ├── fips.rc
│   │   │   │   ├── fipsapi.c
│   │   │   │   ├── fipsapi.h
│   │   │   │   ├── fipscryp.c
│   │   │   │   ├── fipslog.mc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── macutil/
│   │   │   │   ├── macutil.c
│   │   │   │   ├── macutil.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── kernel_mode_crypto_driver_{941ee25b-5620-4068-b9cc-bf6531018b1e}.sld
│   │   │   └── selfmac.c
│   │   ├── inc/
│   │   │   ├── contman.h
│   │   │   ├── cppapi.h
│   │   │   ├── csprc.h
│   │   │   ├── encode.h
│   │   │   ├── global.h
│   │   │   ├── global32.h
│   │   │   ├── mac.h
│   │   │   ├── manage.h
│   │   │   ├── montgome.h
│   │   │   ├── nt_blobs.h
│   │   │   ├── nt_mphas.h
│   │   │   ├── nt_rsa.h
│   │   │   ├── ntagimp1.h
│   │   │   ├── ntagum.h
│   │   │   ├── pkcsdll.h
│   │   │   ├── policy.h
│   │   │   ├── precomp.h
│   │   │   ├── prodname.h
│   │   │   ├── protstor.h
│   │   │   ├── scp.h
│   │   │   ├── sgccheck.h
│   │   │   ├── ssl3.h
│   │   │   ├── sttalgid.h
│   │   │   ├── swnt_pk.h
│   │   │   └── vectest.h
│   │   ├── keylimit/
│   │   │   ├── test1/
│   │   │   │   ├── limtest1.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test2/
│   │   │   │   ├── limtest2.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── keylimit.cpp
│   │   │   ├── keylimit.def
│   │   │   ├── keylimit.mac
│   │   │   ├── keylimit.rc
│   │   │   ├── keylimit.sig
│   │   │   ├── limittest1.cpp
│   │   │   ├── limittest2.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── programs/
│   │   │   ├── bin/
│   │   │   │   └── run.cmd
│   │   │   ├── dssinstl/
│   │   │   │   ├── dssinstl.c
│   │   │   │   ├── dssinstl.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── init/
│   │   │   │   ├── init.c
│   │   │   │   ├── init.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── keymigrt/
│   │   │   │   ├── keymigrt.c
│   │   │   │   ├── keymigrt.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── systok.cpp
│   │   │   ├── maccsp/
│   │   │   │   ├── maccsp.c
│   │   │   │   ├── maccsp.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── showsig/
│   │   │   │   ├── makefile
│   │   │   │   ├── showsig.cpp
│   │   │   │   ├── showsig.rc
│   │   │   │   └── sources
│   │   │   ├── signcsp/
│   │   │   │   ├── mainrpc.h
│   │   │   │   ├── makefile
│   │   │   │   ├── signcsp.cpp
│   │   │   │   ├── signcsp.rc
│   │   │   │   ├── skrpc.acf
│   │   │   │   ├── skrpc.idl
│   │   │   │   └── sources
│   │   │   ├── stress/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── stress.c
│   │   │   │   └── stress.rc
│   │   │   └── dirs
│   │   ├── randlib/
│   │   │   ├── kmode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── umode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── circhash.c
│   │   │   ├── circhash.h
│   │   │   ├── cpu.c
│   │   │   ├── cpu.h
│   │   │   ├── dirs
│   │   │   ├── randlib.c
│   │   │   ├── rc4safe.c
│   │   │   ├── seed.c
│   │   │   ├── seed.h
│   │   │   ├── sources.inc
│   │   │   ├── umkm.c
│   │   │   ├── umkm.h
│   │   │   ├── vlhash.c
│   │   │   └── vlhash.h
│   │   ├── rsaaes/
│   │   │   ├── binplace.txt
│   │   │   ├── des3.c
│   │   │   ├── locpolicy.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── manage.c
│   │   │   ├── nt_crypt.c
│   │   │   ├── nt_hash.c
│   │   │   ├── nt_key.c
│   │   │   ├── nt_rand.c
│   │   │   ├── nt_sign.c
│   │   │   ├── ntagimp1.c
│   │   │   ├── ntagum.c
│   │   │   ├── protstor.cpp
│   │   │   ├── resource.h
│   │   │   ├── rsaaes.def
│   │   │   ├── rsabase.mac
│   │   │   ├── rsabase.rc
│   │   │   ├── rsabase.sig
│   │   │   ├── sources
│   │   │   ├── ssl3.c
│   │   │   └── swnt_pk.c
│   │   ├── sadvapi/
│   │   │   ├── makefile
│   │   │   ├── sadvapi.cpp
│   │   │   └── sources
│   │   ├── scprel/
│   │   │   ├── cprel.bat
│   │   │   ├── cprel_.bat
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── sgc/
│   │   │   ├── makefile
│   │   │   ├── sgccheck.c
│   │   │   └── sources
│   │   ├── test/
│   │   │   ├── offload/
│   │   │   │   ├── makefile
│   │   │   │   ├── offload.c
│   │   │   │   ├── offload.def
│   │   │   │   ├── offload.reg
│   │   │   │   └── sources
│   │   │   ├── stress/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── strestst.c
│   │   │   │   └── strestst.h
│   │   │   ├── testsuit/
│   │   │   │   ├── ezlog/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── ntlog.lib
│   │   │   │   │   ├── ia64/
│   │   │   │   │   │   └── ntlog.lib
│   │   │   │   │   ├── ezdef.h
│   │   │   │   │   ├── ezlog.h
│   │   │   │   │   └── resdll.h
│   │   │   │   ├── cspstruc.h
│   │   │   │   ├── csptestsuite.c
│   │   │   │   ├── csptestsuite.h
│   │   │   │   ├── interop.c
│   │   │   │   ├── interop.h
│   │   │   │   ├── logging.c
│   │   │   │   ├── logging.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── utils.c
│   │   │   │   └── utils.h
│   │   │   └── dirs
│   │   ├── cryptoapi_csps.sld
│   │   ├── cryptscn.txt
│   │   └── dirs
│   └── dirs
├── xpress/
│   ├── makefile
│   ├── sources
│   ├── xdecode.c
│   ├── xdecode.i
│   ├── xencode.c
│   ├── xencode.i
│   ├── xprs-crc.c
│   └── xprs.h
├── dirs
└── project.mk
```
