# tools/

`tools/` is the checked-in build/tooling **environment**, not the same thing as [`sdktools/`](sdktools.md), which contains many tool *sources*. Its root contains Razzle, NMAKE rules, publication/version helpers, signing/international build utilities and postbuild entry points. Many files assume historical Windows build-lab tools and paths. [All nested tools directories](../catalog/tools.md) are indexed (most have no `sources`).

For the detailed component guide, see [agents/components/tools.md](../agents/components/tools.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
tools/
├── ia64/
│   ├── loc/
│   │   ├── fr/
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   └── wextract.exe
│   │   ├── ger/
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   └── wextract.exe
│   │   └── jpn/
│   │       ├── iexpress.exe
│   │       ├── makecab.exe
│   │       └── wextract.exe
│   ├── addsect.exe
│   ├── alias.exe
│   ├── aliasobj.exe
│   ├── appendtool.exe
│   ├── asmutils.dll
│   ├── bin2c.exe
│   ├── bind.exe
│   ├── bingen.exe
│   ├── binplace.exe
│   ├── bldhives.exe
│   ├── bmf2mof.exe
│   ├── build.exe
│   ├── c1.dll
│   ├── c1xx.dll
│   ├── c2.dll
│   ├── c2.map
│   ├── cabarc.exe
│   ├── cabbench.exe
│   ├── cabcheck.exe
│   ├── cabinc.exe
│   ├── capicom.dll
│   ├── cat.exe
│   ├── certmgr.exe
│   ├── chktrust.exe
│   ├── chmode.exe
│   ├── cl.exe
│   ├── cl.map
│   ├── cleaninf.exe
│   ├── compdir.exe
│   ├── compress.exe
│   ├── cp.exe
│   ├── csenroll.exe
│   ├── cvdump.exe
│   ├── cvtres.exe
│   ├── diff.exe
│   ├── dmpobj.exe
│   ├── drvlist.exe
│   ├── ech.exe
│   ├── echotime.exe
│   ├── emptydirs.exe
│   ├── encaddrs.exe
│   ├── escpeinf.exe
│   ├── extract.exe
│   ├── filegen.exe
│   ├── filever.exe
│   ├── flist.exe
│   ├── freedisk.exe
│   ├── fusionbuildtool.exe
│   ├── fusionmanifestvalidator.exe
│   ├── generr.exe
│   ├── genlvl.exe
│   ├── gennt32t.exe
│   ├── gensrv.exe
│   ├── genthnk.exe
│   ├── genxx.exe
│   ├── getpdbname.exe
│   ├── gidl.exe
│   ├── gutils.dll
│   ├── hdivide.exe
│   ├── head.exe
│   ├── hextract.exe
│   ├── hiveini.exe
│   ├── hivepp.exe
│   ├── hsplit.exe
│   ├── hsssetuptool.exe
│   ├── hwdatgen.exe
│   ├── ias.exe
│   ├── idlclean.exe
│   ├── iexpress.exe
│   ├── imagecfg.exe
│   ├── infflist.exe
│   ├── infs.exe
│   ├── infsize.exe
│   ├── inftest.exe
│   ├── infutil2.exe
│   ├── initodat.exe
│   ├── iodll.dll
│   ├── kbdtool.exe
│   ├── kill.exe
│   ├── lib.exe
│   ├── lib.map
│   ├── link.exe
│   ├── link.map
│   ├── list.exe
│   ├── listmung.exe
│   ├── local.exe
│   ├── m4.exe
│   ├── maccsp.exe
│   ├── macutil.exe
│   ├── makecab.exe
│   ├── makecat.exe
│   ├── makeodl.exe
│   ├── mapmsg.exe
│   ├── mc.exe
│   ├── mc.hlp
│   ├── mibcc.exe
│   ├── midl.exe
│   ├── midlc.exe
│   ├── midleb.exe
│   ├── midlpg.exe
│   ├── midlyacc.exe
│   ├── mkerrtbl.exe
│   ├── mkmsg.exe
│   ├── mkupdate.exe
│   ├── mofcomp.exe
│   ├── mofd.dll
│   ├── mofl.dll
│   ├── msdis130.dll
│   ├── msicabsz.exe
│   ├── msidb.exe
│   ├── msifiler.exe
│   ├── msistver.exe
│   ├── msitran.exe
│   ├── msobj10.dll
│   ├── mspdb60.dll
│   ├── mspdb69.dll
│   ├── mspdb70.dll
│   ├── msvcp70.dll
│   ├── msvcr70.dll
│   ├── mtdir.exe
│   ├── muibld.exe
│   ├── muirct.exe
│   ├── munge.exe
│   ├── nmake.exe
│   ├── nmake.map
│   ├── ocinf.exe
│   ├── oemmint.exe
│   ├── packthem.exe
│   ├── pcopy.exe
│   ├── pdbdump.exe
│   ├── pidinit.exe
│   ├── preprocessor.exe
│   ├── prodfilt.exe
│   ├── qgrep.exe
│   ├── razacl.exe
│   ├── rc.exe
│   ├── rcdll.dll
│   ├── rebase.exe
│   ├── remote.exe
│   ├── rmtshare.exe
│   ├── roshare.exe
│   ├── rwwin16.dll
│   ├── rwwin32.dll
│   ├── sched.dll
│   ├── sdclient.exe
│   ├── sdv.exe
│   ├── seterror.exe
│   ├── setreg.exe
│   ├── shimdbc.exe
│   ├── showsig.exe
│   ├── signcode.exe
│   ├── signcsp.exe
│   ├── signtool.exe
│   ├── size.exe
│   ├── sleep.exe
│   ├── smashlck.exe
│   ├── sortpp.exe
│   ├── splitsym.exe
│   ├── stampinf.exe
│   ├── stripinf.exe
│   ├── structo.exe
│   ├── symchk.exe
│   ├── symdbg.dll
│   ├── symmake.exe
│   ├── symstore.exe
│   ├── tail.exe
│   ├── tfindcer.exe
│   ├── timer.exe
│   ├── tlist.exe
│   ├── touch.exe
│   ├── tracewpp.exe
│   ├── tscrtadd.exe
│   ├── tscrtvfy.exe
│   ├── uixport.exe
│   ├── unitext.exe
│   ├── updcat.exe
│   ├── uuidgen.exe
│   ├── vermsg.exe
│   ├── vertool.exe
│   ├── wbemcomn.dll
│   ├── wcshdr.exe
│   ├── wextract.exe
│   ├── where.exe
│   ├── windiff.exe
│   ├── windiff.hlp
│   ├── wmimofck.exe
│   ├── wowlist.exe
│   ├── ws2hdr.exe
│   ├── xdosnet.exe
│   └── zwapi.exe
├── postbuildscripts/
│   ├── a2u.pm
│   ├── a2u.txt
│   ├── a2uex.txt
│   ├── addlink.wsf
│   ├── admigration.cmd
│   ├── adminpak.cmd
│   ├── aggregation.cmd
│   ├── allrel.cmd
│   ├── assignbvt.pl
│   ├── autoboottest.intldub.pl
│   ├── autoboottest.pl
│   ├── beta1.ara.ini
│   ├── beta1.chs.ini
│   ├── beta1.cht.ini
│   ├── beta1.ger.ini
│   ├── beta1.heb.ini
│   ├── beta1.jpn.ini
│   ├── beta1.kor.ini
│   ├── beta1.psu.ini
│   ├── beta1.usa.ini
│   ├── bindiff.pl
│   ├── bindsys.cmd
│   ├── bootflop.pl
│   ├── bootinit.cmd
│   ├── boottestmachines.txt
│   ├── build_number.cmd
│   ├── buildname.cmd
│   ├── buildname.pm
│   ├── buildsecure.cmd
│   ├── burncopy.cmd
│   ├── cabwrapper.cmd
│   ├── capturesourcefilelist.cmd
│   ├── catsign.cmd
│   ├── cddata.cmd
│   ├── cddirs.lst
│   ├── cdimage.cmd
│   ├── checktestsig.cmd
│   ├── chkarch.cmd
│   ├── cmbins.cmd
│   ├── cmdevt.pl
│   ├── cmdinisetting.pl
│   ├── cookie.pm
│   ├── copydw.pl
│   ├── copyremoteboot.cmd
│   ├── copyremoteboot.txt
│   ├── copyscript.cmd
│   ├── copytsc.cmd
│   ├── copytsc.txt
│   ├── copywow64.cmd
│   ├── copywowlist.pl
│   ├── cplocation.cmd
│   ├── crcwalk.exe
│   ├── crypto.cmd
│   ├── crypto.txt
│   ├── csp.reb
│   ├── dazzle-macros.txt
│   ├── dbgeula.cmd
│   ├── ddkcabs.bat
│   ├── delayload.cmd
│   ├── deletebuild.cmd
│   ├── deletesym.cmd
│   ├── deploytools.cmd
│   ├── dfschk.cmd
│   ├── dispatch.pl
│   ├── distint.cmd
│   ├── docrc.cmd
│   ├── drivercab.cmd
│   ├── drvcabck.cmd
│   ├── drvmk.pl
│   ├── dublin.intl.ini
│   ├── dublin.intl.xpclient.ini
│   ├── dublin.middleton.intl.ini
│   ├── exclude.lst
│   ├── file2cd.pl
│   ├── filechk.pl
│   ├── fips.cmd
│   ├── fixprn.pl
│   ├── fullsync.cmd
│   ├── gendiff.pl
│   ├── getbldno.cmd
│   ├── getinisetting.pm
│   ├── getlatestrelease.cmd
│   ├── getparams.pm
│   ├── hashrep.cmd
│   ├── hashtext.pm
│   ├── helpsupportservices.cmd
│   ├── hnw.cmd
│   ├── idx.usa.common.ini
│   ├── idx01.usa.ini
│   ├── idx02.usa.ini
│   ├── indexsym.cmd
│   ├── inetsrv.cmd
│   ├── jasbr.usa.ini
│   ├── kbd.reb
│   ├── killsess.cmd
│   ├── known.reb
│   ├── known_asms.reb
│   ├── lab01_n-vc.usa.ini
│   ├── lab01_n.usa.ini
│   ├── lab02_n.usa.ini
│   ├── lab03_client.usa.ini
│   ├── lab03_n.usa.ini
│   ├── lab04_n.usa.ini
│   ├── lab06_n.mir.ini
│   ├── lab06_n.usa.ini
│   ├── lab07_n.usa.ini
│   ├── layout.cmd
│   ├── linksym.cmd
│   ├── locag.pl
│   ├── localenvex.pm
│   ├── localrel.cmd
│   ├── main.ara.ini
│   ├── main.br.ini
│   ├── main.chh.ini
│   ├── main.chs.ini
│   ├── main.cht.ini
│   ├── main.cs.ini
│   ├── main.da.ini
│   ├── main.el.ini
│   ├── main.es.ini
│   ├── main.fi.ini
│   ├── main.fr.ini
│   ├── main.ger.ini
│   ├── main.heb.ini
│   ├── main.hu.ini
│   ├── main.it.ini
│   ├── main.jpn.ini
│   ├── main.kor.ini
│   ├── main.mir.ini
│   ├── main.nl.ini
│   ├── main.no.ini
│   ├── main.pl.ini
│   ├── main.psu.ini
│   ├── main.pt.ini
│   ├── main.ru.ini
│   ├── main.sv.ini
│   ├── main.tr.ini
│   ├── main.usa.ini
│   ├── mainlab.usa.common.ini
│   ├── makebfloppy.cmd
│   ├── makebuildname.cmd
│   ├── makeimg.pl
│   ├── makeupgadvimg.cmd
│   ├── makewinpeimg.cmd
│   ├── manualbvt.cmd
│   ├── migwiz.cmd
│   ├── miscrel.cmd
│   ├── miscrel.txt
│   ├── missingfilecheck.cmd
│   ├── mktabcab.cmd
│   ├── mktabsed.pl
│   ├── moveqfe.cmd
│   ├── mp2up.cmd
│   ├── mqexchng.cmd
│   ├── msi.cmd
│   ├── mtnmake.cmd
│   ├── muiexclude.txt
│   ├── muimake.pm
│   ├── muimsi.pm
│   ├── muiwhistler.pl
│   ├── net.reb
│   ├── never.reb
│   ├── newver.cmd
│   ├── newver.pl
│   ├── nntpsmtp.cmd
│   ├── nt5cat.cmd
│   ├── nt5infcat.cmd
│   ├── ntbackuponpersonal.cmd
│   ├── ntcrcgen.pl
│   ├── ntprintcat.cmd
│   ├── ntvdm.reb
│   ├── octomail.pl
│   ├── octopus.cmd
│   ├── opshellfolder.pl
│   ├── parseinf.pl
│   ├── pbainst.cmd
│   ├── pbuild.cmd
│   ├── pbuild.dat
│   ├── pbuild.hlp
│   ├── pbuild.mui
│   ├── pbuildenv.pm
│   ├── raiseall.pl
│   ├── readme.txt
│   ├── readsetupfiles.pm
│   ├── redmond.epdcbed06.intl.ini
│   ├── redmond.intl.ini
│   ├── redmond.intl.xpclient.ini
│   ├── release.cmd
│   ├── relrules.beta1
│   ├── relrules.idx01
│   ├── relrules.idx02
│   ├── relrules.lab02_n
│   ├── relrules.lab03_n
│   ├── relrules.lab04_n
│   ├── relrules.lab06_n
│   ├── relrules.main
│   ├── removesecretsymbols.cmd
│   ├── runinstall.cmd
│   ├── sanitychecklist.txt
│   ├── sanitycheckunicodefiles.cmd
│   ├── scp_wpafiles.cmd
│   ├── scp_wpafiles.reb
│   ├── setup_log.txt
│   ├── setupw95.cmd
│   ├── sfcgen.cmd
│   ├── sfcwrap.cmd
│   ├── shimbind.cmd
│   ├── signtheme.cmd
│   ├── skusize.cmd
│   ├── smashem.cmd
│   ├── snapbin.pl
│   ├── snaplist.txt
│   ├── specsign.lst
│   ├── splitlist.cmd
│   ├── splitlist.pl
│   ├── srvrel.cmd
│   ├── startcompress.cmd
│   ├── startsymcopy.pl
│   ├── startthread.cmd
│   ├── subdirs.lst
│   ├── submit_public.cmd
│   ├── submit_rules.txt
│   ├── supporttools.cmd
│   ├── swapinoriginalfiles.cmd
│   ├── symbolcd.cmd
│   ├── symcabgen.cmd
│   ├── symcopy.cmd
│   ├── symcopythread.cmd
│   ├── symindex.pm
│   ├── symupdate.cmd
│   ├── syncone.cmd
│   ├── sysgen.pl
│   ├── tagmsi.cmd
│   ├── template.ini
│   ├── template_cmd.cmd
│   ├── template_module.pm
│   ├── template_perl.cmd
│   ├── timebomb.cmd
│   ├── toolfix.pm
│   ├── ts.reb
│   ├── tscert.cmd
│   ├── tsclient.cmd
│   ├── tscsetup.cmd
│   ├── unicodecheck.pm
│   ├── unique.pl
│   ├── updateos.vbs
│   ├── w95ipp.cmd
│   ├── wbemodbc.cmd
│   ├── winfusesfcgen.cmd
│   ├── winnt32msi.cmd
│   ├── wmmkdcache.cmd
│   ├── wrapper.cmd
│   ├── xpclient.ara.ini
│   ├── xpclient.br.ini
│   ├── xpclient.chh.ini
│   ├── xpclient.chs.ini
│   ├── xpclient.cht.ini
│   ├── xpclient.cs.ini
│   ├── xpclient.da.ini
│   ├── xpclient.el.ini
│   ├── xpclient.es.ini
│   ├── xpclient.fi.ini
│   ├── xpclient.fr.ini
│   ├── xpclient.ger.ini
│   ├── xpclient.heb.ini
│   ├── xpclient.hu.ini
│   ├── xpclient.it.ini
│   ├── xpclient.jpn.ini
│   ├── xpclient.kor.ini
│   ├── xpclient.mir.ini
│   ├── xpclient.nl.ini
│   ├── xpclient.no.ini
│   ├── xpclient.pl.ini
│   ├── xpclient.psu.ini
│   ├── xpclient.pt.ini
│   ├── xpclient.ru.ini
│   ├── xpclient.sv.ini
│   ├── xpclient.tr.ini
│   └── xpclient.usa.ini
├── qfelists/
│   └── q123456.txt
├── sp/
│   ├── data/
│   │   ├── catalog/
│   │   │   ├── ara/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── br/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── chh/
│   │   │   │   ├── ia64fre/
│   │   │   │   │   ├── ntprint.cat
│   │   │   │   │   └── printfiles.hash
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── chs/
│   │   │   │   ├── ia64fre/
│   │   │   │   │   ├── ntprint.cat
│   │   │   │   │   └── printfiles.hash
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── cht/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── cov/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       └── ntprint.cat
│   │   │   ├── cs/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── da/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── el/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── es/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── fi/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── fr/
│   │   │   │   ├── ia64fre/
│   │   │   │   │   ├── nt5.cat
│   │   │   │   │   ├── nt5.hash
│   │   │   │   │   ├── nt5inf.cat
│   │   │   │   │   ├── nt5inf.hash
│   │   │   │   │   ├── ntprint.cat
│   │   │   │   │   ├── printfiles.hash
│   │   │   │   │   ├── wow64.cat
│   │   │   │   │   ├── wow64.hash
│   │   │   │   │   ├── wowlang.cat
│   │   │   │   │   └── wowlang.hash
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── ger/
│   │   │   │   ├── ia64fre/
│   │   │   │   │   ├── nt5.cat
│   │   │   │   │   ├── nt5.hash
│   │   │   │   │   ├── nt5inf.cat
│   │   │   │   │   ├── nt5inf.hash
│   │   │   │   │   ├── ntprint.cat
│   │   │   │   │   ├── printfiles.hash
│   │   │   │   │   ├── wow64.cat
│   │   │   │   │   ├── wow64.hash
│   │   │   │   │   ├── wowlang.cat
│   │   │   │   │   └── wowlang.hash
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── heb/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── hu/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── it/
│   │   │   │   ├── ia64fre/
│   │   │   │   │   ├── ntprint.cat
│   │   │   │   │   └── printfiles.hash
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── jpn/
│   │   │   │   ├── ia64fre/
│   │   │   │   │   ├── nt5.cat
│   │   │   │   │   ├── nt5.hash
│   │   │   │   │   ├── nt5inf.cat
│   │   │   │   │   ├── nt5inf.hash
│   │   │   │   │   ├── ntprint.cat
│   │   │   │   │   ├── printfiles.hash
│   │   │   │   │   ├── wow64.cat
│   │   │   │   │   ├── wow64.hash
│   │   │   │   │   ├── wowlang.cat
│   │   │   │   │   └── wowlang.hash
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── kor/
│   │   │   │   ├── ia64fre/
│   │   │   │   │   ├── ntprint.cat
│   │   │   │   │   └── printfiles.hash
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── nl/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── no/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── pl/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── pt/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── ru/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── sk/
│   │   │   │   └── x86fre/
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── sl/
│   │   │   │   └── x86fre/
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── sv/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   ├── tr/
│   │   │   │   └── x86fre/
│   │   │   │       ├── perinf/
│   │   │   │       │   ├── nt5inf.cat
│   │   │   │       │   └── nt5inf.hash
│   │   │   │       ├── nt5.cat
│   │   │   │       ├── nt5.hash
│   │   │   │       ├── nt5inf.cat
│   │   │   │       ├── nt5inf.hash
│   │   │   │       ├── ntprint.cat
│   │   │   │       └── printfiles.hash
│   │   │   └── usa/
│   │   │       ├── ia64chk/
│   │   │       │   ├── nt5.cat
│   │   │       │   ├── nt5.hash
│   │   │       │   ├── nt5inf.cat
│   │   │       │   ├── nt5inf.hash
│   │   │       │   ├── ntprint.cat
│   │   │       │   ├── ntprint.hash
│   │   │       │   ├── printfiles.hash
│   │   │       │   ├── wow64.cat
│   │   │       │   ├── wow64.hash
│   │   │       │   ├── wowlang.cat
│   │   │       │   └── wowlang.hash
│   │   │       ├── ia64fre/
│   │   │       │   ├── nt5.cat
│   │   │       │   ├── nt5.hash
│   │   │       │   ├── nt5inf.cat
│   │   │       │   ├── nt5inf.hash
│   │   │       │   ├── ntprint.cat
│   │   │       │   ├── printfiles.hash
│   │   │       │   ├── wow64.cat
│   │   │       │   ├── wow64.hash
│   │   │       │   ├── wowlang.cat
│   │   │       │   └── wowlang.hash
│   │   │       ├── x86chk/
│   │   │       │   ├── perinf/
│   │   │       │   │   ├── nt5inf.cat
│   │   │       │   │   └── nt5inf.hash
│   │   │       │   ├── nt5.cat
│   │   │       │   ├── nt5.hash
│   │   │       │   ├── nt5inf.cat
│   │   │       │   ├── nt5inf.hash
│   │   │       │   ├── ntprint.cat
│   │   │       │   └── printfiles.hash
│   │   │       └── x86fre/
│   │   │           ├── perinf/
│   │   │           │   ├── nt5inf.cat
│   │   │           │   └── nt5inf.hash
│   │   │           ├── nt5.cat
│   │   │           ├── nt5.hash
│   │   │           ├── nt5inf.cat
│   │   │           ├── nt5inf.hash
│   │   │           ├── ntprint.cat
│   │   │           └── printfiles.hash
│   │   ├── changes/
│   │   │   ├── all.txt
│   │   │   ├── builds.txt
│   │   │   ├── ia64.txt
│   │   │   ├── inf.txt
│   │   │   ├── inx.txt
│   │   │   ├── new.txt
│   │   │   └── x86.txt
│   │   ├── goldfiles/
│   │   │   ├── ara/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── br/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── chh/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── chs/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── cht/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── cs/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── da/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── el/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── es/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── fi/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── fr/
│   │   │   │   ├── ia64fre/
│   │   │   │   │   └── dirlist.txt
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── ger/
│   │   │   │   ├── ia64fre/
│   │   │   │   │   └── dirlist.txt
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── heb/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── hu/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── it/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── jpn/
│   │   │   │   ├── ia64fre/
│   │   │   │   │   └── dirlist.txt
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── kor/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── nl/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── no/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── pl/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── pt/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── ru/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── sv/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   ├── tr/
│   │   │   │   └── x86fre/
│   │   │   │       ├── dirlist.txt
│   │   │   │       ├── fastwiz.exe
│   │   │   │       └── netsetup.exe
│   │   │   └── usa/
│   │   │       ├── ia64chk/
│   │   │       │   └── dirlist.txt
│   │   │       ├── ia64fre/
│   │   │       │   └── dirlist.txt
│   │   │       ├── x86chk/
│   │   │       │   ├── dirlist.txt
│   │   │       │   ├── fastwiz.exe
│   │   │       │   └── netsetup.exe
│   │   │       └── x86fre/
│   │   │           ├── dirlist.txt
│   │   │           ├── fastwiz.exe
│   │   │           └── netsetup.exe
│   │   ├── baseaddress.ia64.chk.usa
│   │   ├── baseaddress.ia64.fre.fr
│   │   ├── baseaddress.ia64.fre.ger
│   │   ├── baseaddress.ia64.fre.jpn
│   │   ├── baseaddress.ia64.fre.usa
│   │   ├── baseaddress.x86.chk.usa
│   │   ├── baseaddress.x86.fre.ara
│   │   ├── baseaddress.x86.fre.br
│   │   ├── baseaddress.x86.fre.chh
│   │   ├── baseaddress.x86.fre.chs
│   │   ├── baseaddress.x86.fre.cht
│   │   ├── baseaddress.x86.fre.cs
│   │   ├── baseaddress.x86.fre.da
│   │   ├── baseaddress.x86.fre.el
│   │   ├── baseaddress.x86.fre.es
│   │   ├── baseaddress.x86.fre.fi
│   │   ├── baseaddress.x86.fre.fr
│   │   ├── baseaddress.x86.fre.ger
│   │   ├── baseaddress.x86.fre.heb
│   │   ├── baseaddress.x86.fre.hu
│   │   ├── baseaddress.x86.fre.it
│   │   ├── baseaddress.x86.fre.jpn
│   │   ├── baseaddress.x86.fre.kor
│   │   ├── baseaddress.x86.fre.nl
│   │   ├── baseaddress.x86.fre.no
│   │   ├── baseaddress.x86.fre.pl
│   │   ├── baseaddress.x86.fre.pt
│   │   ├── baseaddress.x86.fre.ru
│   │   ├── baseaddress.x86.fre.sv
│   │   ├── baseaddress.x86.fre.tr
│   │   ├── baseaddress.x86.fre.usa
│   │   ├── csp.reb
│   │   ├── dcache.bin.2600
│   │   ├── drmlist.txt
│   │   ├── empty.cat
│   │   ├── kbd.reb
│   │   ├── known.reb
│   │   ├── known_asms.reb
│   │   ├── net.reb
│   │   ├── never.reb
│   │   ├── ntvdm.reb
│   │   └── ts.reb
│   ├── file/
│   │   └── temp.pm
│   ├── prs/
│   │   ├── finallist.txt
│   │   ├── fullprslist.txt
│   │   ├── fusionlist.txt
│   │   ├── getprs.cmd
│   │   ├── movefiles.cmd
│   │   ├── package.cmd
│   │   ├── reqprs.cmd
│   │   ├── submit.cmd
│   │   ├── submitall.cmd
│   │   ├── timebprsall.txt
│   │   └── timebprscats.txt
│   ├── x86/
│   │   └── decem.dll
│   ├── allrel.cmd
│   ├── bincomp.pm
│   ├── bindsys.cmd
│   ├── buildinx.cmd
│   ├── buildslp.cmd
│   ├── cabcomp.pm
│   ├── canondir.pm
│   ├── cd2.cmd
│   ├── checktestsig.cmd
│   ├── cmdinisetting.pl
│   ├── compare.pm
│   ├── copyinftable.cmd
│   ├── copysym.cmd
│   ├── copytsc.cmd
│   ├── copytsc.txt
│   ├── crypto.cmd
│   ├── ddkspcabs.bat
│   ├── delbuild.cmd
│   ├── delegate.pm
│   ├── deploytools.cmd
│   ├── filter.cmd
│   ├── findinfdata.cmd
│   ├── getinisetting.pm
│   ├── helpsupportservices.cmd
│   ├── hnw.cmd
│   ├── hnw.pl
│   ├── inccatsign.cmd
│   ├── incwowcat.cmd
│   ├── indexsym.cmd
│   ├── infcomp.pm
│   ├── infdata.pm
│   ├── infgen.dll
│   ├── infparse.pm
│   ├── infsize.2600
│   ├── infsize.cmd
│   ├── infsize_wrap.cmd
│   ├── loc.cmd
│   ├── mailbvt.cmd
│   ├── makeupdatemap.cmd
│   ├── makewinpeimg.cmd
│   ├── mergetables.cmd
│   ├── migwiz.cmd
│   ├── miscrel.cmd
│   ├── miscrel.txt
│   ├── mkmedctr.cmd
│   ├── mktabcab.cmd
│   ├── mktabsed.pl
│   ├── movebuild.cmd
│   ├── movecd2.cmd
│   ├── msicomp.pm
│   ├── nntpsmtp.cmd
│   ├── nocompare.txt
│   ├── ntrebase.cmd
│   ├── nullcopy.cmd
│   ├── ocinfwrap.cmd
│   ├── package.cmd
│   ├── placeldo.cmd
│   ├── planpackage.pl
│   ├── propbuild.cmd
│   ├── raiseall.cmd
│   ├── raiseall.txt
│   ├── raisesp.cmd
│   ├── release.cmd
│   ├── relquality.pm
│   ├── sharesp.cmd
│   ├── shimbind.cmd
│   ├── slipstream.cmd
│   ├── spcab.cmd
│   ├── spcopywow.pl
│   ├── spcopywow64.cmd
│   ├── spdfs.txt
│   ├── spmakebfloppy.cmd
│   ├── spshares.txt
│   ├── spupd.cmd
│   ├── staledfs.cmd
│   ├── standalone.cmd
│   ├── submit_public.cmd
│   ├── symbolinfo.txt
│   ├── symcab.cmd
│   ├── symcd.cmd
│   ├── symmake.pm
│   ├── tagmsi.cmd
│   ├── timedel.cmd
│   ├── tscert.cmd
│   ├── tsclient.cmd
│   ├── tscmsigen.cmd
│   ├── tscsetup.cmd
│   ├── tscwebgen.cmd
│   ├── tswebsetup.cmd
│   ├── unicode.cmd
│   ├── updatentprintcat.cmd
│   ├── updateos.vbs
│   ├── updater.cmd
│   ├── winfusesfcgen.cmd
│   ├── winnt32msi.cmd
│   ├── wmmkdcache.cmd
│   ├── xpsp1.ini
│   └── xpspinst.cmd.txt
├── tools16/
│   ├── bind16.exe
│   ├── buildidx.exe
│   ├── buildmsg.exe
│   ├── c1.err
│   ├── c13216.exe
│   ├── c1xx3216.exe
│   ├── c23216.exe
│   ├── c23pcd.exe
│   ├── c33216.exe
│   ├── cl.def
│   ├── cl.err
│   ├── cl.exe
│   ├── cl.msg
│   ├── cl16.exe
│   ├── cvpack.err
│   ├── cvpack16.exe
│   ├── exe2bin.exe
│   ├── exehdr.exe
│   ├── fixexe.exe
│   ├── gensig.exe
│   ├── getsize.exe
│   ├── h2inc.exe
│   ├── index.exe
│   ├── lib.exe
│   ├── lib16.exe
│   ├── link.exe
│   ├── link16.exe
│   ├── masm.exe
│   ├── mkpublic.exe
│   ├── mspdb41.dll
│   ├── msym.exe
│   ├── nosrvbld.exe
│   ├── q23.exe
│   ├── rc.exe
│   ├── rc16.exe
│   ├── rclater.exe
│   ├── rcpp.exe
│   ├── rcqq.err
│   ├── rcqq.exe
│   ├── reloc.exe
│   ├── split.exe
│   ├── stripdd.exe
│   ├── stripz.exe
│   ├── vcpack.exe
│   └── winstub.exe
├── win64/
│   └── x86/
│       ├── amd64/
│       │   ├── c1.dll
│       │   ├── c1xx.dll
│       │   ├── c2.dll
│       │   ├── cl.exe
│       │   ├── lib.exe
│       │   ├── link.exe
│       │   ├── link.pdb
│       │   ├── ml64.err
│       │   ├── ml64.exe
│       │   ├── msdis130.dll
│       │   ├── mspdb70.dll
│       │   ├── msvci70.dll
│       │   ├── msvci70d.dll
│       │   ├── msvcp70.dll
│       │   ├── msvcp70d.dll
│       │   ├── msvcr70.dll
│       │   ├── msvcr70d.dll
│       │   ├── toolcopy.cmd
│       │   └── uwdump.exe
│       ├── asmutils.dll
│       ├── c1.dll
│       ├── c1xx.dll
│       ├── c2.dll
│       ├── cl.exe
│       ├── halo.exe
│       ├── ias.exe
│       ├── mofl.dll
│       ├── pe2dbg.exe
│       ├── sched.dll
│       ├── stubgen.exe
│       └── symdbg.dll
├── wppconfig/
│   └── rev1/
│       ├── control.tpl
│       ├── defaultwpp.ini
│       ├── header.tpl
│       ├── km-default.tpl
│       ├── km-header.tpl
│       ├── km-init.tpl
│       ├── mof.tpl
│       ├── r1defwpp.ini
│       ├── simple.tpl
│       ├── stdout.tpl
│       ├── trmacro.tpl
│       ├── um-default.tpl
│       ├── um-header.tpl
│       ├── um-init.tpl
│       └── um-w2k.tpl
├── x86/
│   ├── loc/
│   │   ├── ara/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── br/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── bra/
│   │   │   ├── iexpress.exe
│   │   │   └── makecab.exe
│   │   ├── chh/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── chs/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── cht/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── cs/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── da/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── el/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── es/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── esp/
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   └── wextract.exe
│   │   ├── fi/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── fr/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── ger/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── heb/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── hu/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── it/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── jpn/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── kor/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── nl/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── nld/
│   │   │   ├── iexpress.exe
│   │   │   └── makecab.exe
│   │   ├── no/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── pl/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── pt/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── ru/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   ├── sv/
│   │   │   ├── advpack.dll
│   │   │   ├── iexpress.exe
│   │   │   ├── makecab.exe
│   │   │   ├── sfxcab.exe
│   │   │   ├── sfxstub.exe
│   │   │   ├── w95inf16.dll
│   │   │   ├── w95inf32.dll
│   │   │   └── wextract.exe
│   │   └── tr/
│   │       ├── advpack.dll
│   │       ├── iexpress.exe
│   │       ├── makecab.exe
│   │       ├── sfxcab.exe
│   │       ├── sfxstub.exe
│   │       ├── w95inf16.dll
│   │       ├── w95inf32.dll
│   │       └── wextract.exe
│   ├── managed/
│   │   ├── sdk/
│   │   │   ├── bin/
│   │   │   │   ├── aximp.exe
│   │   │   │   ├── cert2spc.exe
│   │   │   │   ├── certmgr.exe
│   │   │   │   ├── chktrust.exe
│   │   │   │   ├── cordbg.exe
│   │   │   │   ├── cordbg.exe.config
│   │   │   │   ├── corvars.bat
│   │   │   │   ├── dasmhlp.cnt
│   │   │   │   ├── dasmhlp.hlp
│   │   │   │   ├── disco.exe
│   │   │   │   ├── fuslogvw.exe
│   │   │   │   ├── gacutil.exe
│   │   │   │   ├── gacutil.exe.config
│   │   │   │   ├── ildasm.exe
│   │   │   │   ├── ildasm.exe.config
│   │   │   │   ├── lc.exe
│   │   │   │   ├── makecert.exe
│   │   │   │   ├── mgmtclassgen.exe
│   │   │   │   ├── microsoft.visualstudio.designer.interfaces.dll
│   │   │   │   ├── microsoft.visualstudio.dll
│   │   │   │   ├── microsoft.visualstudio.ldo
│   │   │   │   ├── mscordmp.exe
│   │   │   │   ├── msdis130.dll
│   │   │   │   ├── msvcr70.dll
│   │   │   │   ├── nmake.exe
│   │   │   │   ├── permview.exe
│   │   │   │   ├── peverify.exe
│   │   │   │   ├── peverify.exe.config
│   │   │   │   ├── resgen.exe
│   │   │   │   ├── secutil.exe
│   │   │   │   ├── setreg.exe
│   │   │   │   ├── signcode.exe
│   │   │   │   ├── sn.exe
│   │   │   │   ├── soapsuds.exe
│   │   │   │   ├── soapsuds.exe.config
│   │   │   │   ├── starttools.htm
│   │   │   │   ├── storeadm.exe
│   │   │   │   ├── tlbexp.exe
│   │   │   │   ├── tlbimp.exe
│   │   │   │   ├── wincv.exe
│   │   │   │   ├── winres.exe
│   │   │   │   ├── wsdl.exe
│   │   │   │   ├── wsdl.exe.config
│   │   │   │   └── xsd.exe
│   │   │   └── guidebug/
│   │   │       ├── vspkgs/
│   │   │       │   ├── 1033/
│   │   │       │   │   └── dbgclrmui.dll
│   │   │       │   └── dbgclrmnu.dll
│   │   │       ├── dbgclr.exe
│   │   │       ├── dbgclr.exe.config
│   │   │       └── dbgclr.xml
│   │   ├── urt/
│   │   │   └── v1.0.3705/
│   │   │       ├── 1033/
│   │   │       │   ├── alinkui.dll
│   │   │       │   ├── cscompui.dll
│   │   │       │   ├── vbc7ui.dll
│   │   │       │   └── vsavb7rtui.dll
│   │   │       ├── asp.netclientfiles/
│   │   │       │   ├── smartnav.js
│   │   │       │   ├── smartnavie5.js
│   │   │       │   └── webuivalidation.js
│   │   │       ├── config/
│   │   │       │   ├── defaultwsdlhelpgenerator.aspx
│   │   │       │   ├── enterprisesec.config
│   │   │       │   ├── enterprisesec.config.cch
│   │   │       │   ├── enterprisesec.config.old
│   │   │       │   ├── machine.config
│   │   │       │   ├── security.config
│   │   │       │   ├── security.config.cch
│   │   │       │   ├── web_hightrust.config
│   │   │       │   ├── web_hightrust.config.default
│   │   │       │   ├── web_lowtrust.config
│   │   │       │   ├── web_lowtrust.config.default
│   │   │       │   ├── web_notrust.config
│   │   │       │   └── web_notrust.config.default
│   │   │       ├── _dataperfcounters.h
│   │   │       ├── _dataperfcounters.ini
│   │   │       ├── _networkingperfcounters.h
│   │   │       ├── _networkingperfcounters.ini
│   │   │       ├── accessibility.dll
│   │   │       ├── al.exe
│   │   │       ├── al.exe.config
│   │   │       ├── alink.dll
│   │   │       ├── aspnet.config
│   │   │       ├── aspnet_filter.dll
│   │   │       ├── aspnet_isapi.dll
│   │   │       ├── aspnet_perf.h
│   │   │       ├── aspnet_perf.ini
│   │   │       ├── aspnet_perf2.ini
│   │   │       ├── aspnet_rc.dll
│   │   │       ├── aspnet_regiis.exe
│   │   │       ├── aspnet_state.exe
│   │   │       ├── aspnet_wp.exe
│   │   │       ├── assemblylistloc.txt
│   │   │       ├── autoproxy.xml
│   │   │       ├── big5.nlp
│   │   │       ├── bopomofo.nlp
│   │   │       ├── c_g18030.dll
│   │   │       ├── caspol.exe
│   │   │       ├── caspol.exe.config
│   │   │       ├── charinfo.nlp
│   │   │       ├── configwizards.exe
│   │   │       ├── configwizards.exe.config
│   │   │       ├── consumercommands.xml
│   │   │       ├── corcls.xml
│   │   │       ├── corperfmonext.dll
│   │   │       ├── corperfmonsymbols.h
│   │   │       ├── corperfmonsymbols.ini
│   │   │       ├── cs.xml
│   │   │       ├── csc.exe
│   │   │       ├── csc.exe.config
│   │   │       ├── csc.rsp
│   │   │       ├── cscomp.dll
│   │   │       ├── cscompmgd.dll
│   │   │       ├── cscompmgd.xml
│   │   │       ├── ctype.nlp
│   │   │       ├── culture.nlp
│   │   │       ├── custommarshalers.dll
│   │   │       ├── cvtres.exe
│   │   │       ├── cvtres.exe.config
│   │   │       ├── default.disco
│   │   │       ├── diasymreader.dll
│   │   │       ├── disco.xml
│   │   │       ├── eventlogmessages.dll
│   │   │       ├── fusion.dll
│   │   │       ├── ieexec.exe
│   │   │       ├── ieexec.exe.config
│   │   │       ├── ieexecremote.dll
│   │   │       ├── iehost.dll
│   │   │       ├── iiehost.dll
│   │   │       ├── ilasm.exe
│   │   │       ├── ilasm.exe.config
│   │   │       ├── installsqlstate.sql
│   │   │       ├── installutil.exe
│   │   │       ├── installutillib.dll
│   │   │       ├── isymwrapper.dll
│   │   │       ├── jsc.exe
│   │   │       ├── jsc.exe.config
│   │   │       ├── ksc.nlp
│   │   │       ├── l_except.nlp
│   │   │       ├── l_intl.nlp
│   │   │       ├── lc.xml
│   │   │       ├── mergeattributes.xml
│   │   │       ├── microsoft.jscript.dll
│   │   │       ├── microsoft.jscript.tlb
│   │   │       ├── microsoft.visualbasic.dll
│   │   │       ├── microsoft.visualbasic.vsa.dll
│   │   │       ├── microsoft.visualbasic.xml
│   │   │       ├── microsoft.visualc.dll
│   │   │       ├── microsoft.vsa.dll
│   │   │       ├── microsoft.vsa.tlb
│   │   │       ├── microsoft.vsa.vb.codedomprocessor.dll
│   │   │       ├── microsoft.vsa.vb.codedomprocessor.tlb
│   │   │       ├── microsoft.vsa.xml
│   │   │       ├── microsoft_vsavb.dll
│   │   │       ├── mscorcfg.dll
│   │   │       ├── mscorcfg.msc
│   │   │       ├── mscordbc.dll
│   │   │       ├── mscordbi.dll
│   │   │       ├── mscoree.tlb
│   │   │       ├── mscorie.dll
│   │   │       ├── mscorjit.dll
│   │   │       ├── mscorld.dll
│   │   │       ├── mscorlib.dll
│   │   │       ├── mscorlib.ldo
│   │   │       ├── mscorlib.tlb
│   │   │       ├── mscorlib.xml
│   │   │       ├── mscorpe.dll
│   │   │       ├── mscorrc.dll
│   │   │       ├── mscorsec.dll
│   │   │       ├── mscorsn.dll
│   │   │       ├── mscorsvr.dll
│   │   │       ├── mscortim.dll
│   │   │       ├── mscorwks.dll
│   │   │       ├── msvcp70.dll
│   │   │       ├── msvcr70.dll
│   │   │       ├── msvcr70d.dll
│   │   │       ├── netfxcfg.dll
│   │   │       ├── netfxcfgprov.dll
│   │   │       ├── netfxcfgprov.mfl
│   │   │       ├── netfxcfgprov.mfl.uninstall
│   │   │       ├── netfxcfgprovm.mof
│   │   │       ├── netfxcfgprovm.mof.uninstall
│   │   │       ├── ngen.exe
│   │   │       ├── ngrep.xml
│   │   │       ├── perfcounter.dll
│   │   │       ├── prc.nlp
│   │   │       ├── prcp.nlp
│   │   │       ├── process.xml
│   │   │       ├── regasm.exe
│   │   │       ├── regasm.exe.config
│   │   │       ├── regcode.dll
│   │   │       ├── region.nlp
│   │   │       ├── regsvcs.exe
│   │   │       ├── repair.htm
│   │   │       ├── review.xml
│   │   │       ├── se.xml
│   │   │       ├── shfusion.dll
│   │   │       ├── shfusres.dll
│   │   │       ├── soapsudscode.dll
│   │   │       ├── sortkey.nlp
│   │   │       ├── sorttbls.nlp
│   │   │       ├── stdole.dll
│   │   │       ├── system.configuration.install.dll
│   │   │       ├── system.configuration.install.xml
│   │   │       ├── system.data.dll
│   │   │       ├── system.data.xml
│   │   │       ├── system.design.dll
│   │   │       ├── system.design.ldo
│   │   │       ├── system.design.xml
│   │   │       ├── system.directoryservices.dll
│   │   │       ├── system.directoryservices.xml
│   │   │       ├── system.dll
│   │   │       ├── system.drawing.design.dll
│   │   │       ├── system.drawing.design.xml
│   │   │       ├── system.drawing.dll
│   │   │       ├── system.drawing.ldo
│   │   │       ├── system.drawing.tlb
│   │   │       ├── system.drawing.xml
│   │   │       ├── system.enterpriseservices.dll
│   │   │       ├── system.enterpriseservices.thunk.dll
│   │   │       ├── system.enterpriseservices.tlb
│   │   │       ├── system.enterpriseservices.xml
│   │   │       ├── system.ldo
│   │   │       ├── system.management.dll
│   │   │       ├── system.management.xml
│   │   │       ├── system.messaging.dll
│   │   │       ├── system.messaging.xml
│   │   │       ├── system.runtime.remoting.channels.smtp.xml
│   │   │       ├── system.runtime.remoting.dll
│   │   │       ├── system.runtime.remoting.xml
│   │   │       ├── system.runtime.serialization.formatters.soap.dll
│   │   │       ├── system.runtime.serialization.formatters.soap.xml
│   │   │       ├── system.security.dll
│   │   │       ├── system.security.xml
│   │   │       ├── system.serviceprocess.dll
│   │   │       ├── system.serviceprocess.xml
│   │   │       ├── system.tlb
│   │   │       ├── system.web.dll
│   │   │       ├── system.web.regularexpressions.dll
│   │   │       ├── system.web.services.dll
│   │   │       ├── system.web.services.xml
│   │   │       ├── system.web.xml
│   │   │       ├── system.windows.forms.dll
│   │   │       ├── system.windows.forms.ldo
│   │   │       ├── system.windows.forms.tlb
│   │   │       ├── system.windows.forms.xml
│   │   │       ├── system.xml
│   │   │       ├── system.xml.dll
│   │   │       ├── system.xml.xml
│   │   │       ├── tlbexpcode.dll
│   │   │       ├── tlbimpcode.dll
│   │   │       ├── uninstallsqlstate.sql
│   │   │       ├── vbc.exe
│   │   │       ├── vbc.exe.config
│   │   │       ├── vsavb7.olb
│   │   │       ├── vsavb7rt.dll
│   │   │       ├── webserviceadmin.xml
│   │   │       ├── webserviceutil.xml
│   │   │       ├── wincv.xml
│   │   │       ├── windes.xml
│   │   │       ├── wminet_utils.dll
│   │   │       ├── wsdl.xml
│   │   │       ├── xjis.nlp
│   │   │       └── xsd.xml
│   │   ├── urtinstall/
│   │   │   ├── catutil.exe
│   │   │   ├── chkurt.pl
│   │   │   ├── clrreg.pl
│   │   │   ├── delkey.exe
│   │   │   ├── gacclean.cmd
│   │   │   ├── gacinstall.lst
│   │   │   ├── gacinstall.pl
│   │   │   ├── gacinstallfx.bat
│   │   │   ├── mkclrlst.bat
│   │   │   ├── modkey.exe
│   │   │   ├── mscoree.dll
│   │   │   ├── mscorrc.reg
│   │   │   ├── msvcr70.dll
│   │   │   ├── prejit.cmd
│   │   │   ├── regasm.exe
│   │   │   ├── regtlb.exe
│   │   │   ├── regurt.cmd
│   │   │   ├── typelibstdole.reg
│   │   │   ├── urt_upgrade.pl
│   │   │   └── urtinstall.cmd
│   │   ├── c1.dll
│   │   ├── c1xx.dll
│   │   ├── c2.dll
│   │   ├── cl.exe
│   │   └── link.exe
│   ├── perl/
│   │   ├── bin/
│   │   │   ├── _perl.exe
│   │   │   ├── _perlcore.dll
│   │   │   ├── _perlcrt.dll
│   │   │   ├── a2p.exe
│   │   │   ├── c2ph.bat
│   │   │   ├── find2perl.bat
│   │   │   ├── get
│   │   │   ├── h2ph.bat
│   │   │   ├── h2xs.bat
│   │   │   ├── head
│   │   │   ├── lwp-download
│   │   │   ├── lwp-download.bat
│   │   │   ├── lwp-mirror
│   │   │   ├── lwp-mirror.bat
│   │   │   ├── lwp-request
│   │   │   ├── lwp-request.bat
│   │   │   ├── lwp-rget
│   │   │   ├── lwp-rget.bat
│   │   │   ├── perl.exe
│   │   │   ├── perl5.00503.exe
│   │   │   ├── perlbug.bat
│   │   │   ├── perlcc.bat
│   │   │   ├── perlcore.dll
│   │   │   ├── perlcrt.dll
│   │   │   ├── perldoc.bat
│   │   │   ├── perlez.dll
│   │   │   ├── perlglob.bat
│   │   │   ├── perlglob.exe
│   │   │   ├── perlmsg.dll
│   │   │   ├── pl2bat.bat
│   │   │   ├── pl2pm.bat
│   │   │   ├── pod2html.bat
│   │   │   ├── pod2latex.bat
│   │   │   ├── pod2man.bat
│   │   │   ├── pod2text.bat
│   │   │   ├── post
│   │   │   ├── ppm.bat
│   │   │   ├── ppm.pl
│   │   │   ├── pstruct.bat
│   │   │   ├── runperl.bat
│   │   │   ├── s2p.bat
│   │   │   ├── search.bat
│   │   │   ├── splain.bat
│   │   │   ├── uninstall.pl
│   │   │   └── www.bat
│   │   ├── lib/
│   │   │   ├── auto/
│   │   │   │   ├── attrs/
│   │   │   │   │   ├── attrs.dll
│   │   │   │   │   ├── attrs.exp
│   │   │   │   │   └── attrs.lib
│   │   │   │   ├── b/
│   │   │   │   │   ├── b.dll
│   │   │   │   │   ├── b.exp
│   │   │   │   │   └── b.lib
│   │   │   │   ├── data/
│   │   │   │   │   └── dumper/
│   │   │   │   │       ├── dumper.dll
│   │   │   │   │       ├── dumper.exp
│   │   │   │   │       └── dumper.lib
│   │   │   │   ├── dynaloader/
│   │   │   │   │   ├── autosplit.ix
│   │   │   │   │   ├── dl_expandspec.al
│   │   │   │   │   ├── dl_find_symbol_anywhere.al
│   │   │   │   │   └── dl_findfile.al
│   │   │   │   ├── fcntl/
│   │   │   │   │   ├── fcntl.dll
│   │   │   │   │   ├── fcntl.exp
│   │   │   │   │   └── fcntl.lib
│   │   │   │   ├── getopt/
│   │   │   │   │   └── long/
│   │   │   │   │       ├── autosplit.ix
│   │   │   │   │       ├── config.al
│   │   │   │   │       ├── configure.al
│   │   │   │   │       ├── croak.al
│   │   │   │   │       ├── findoption.al
│   │   │   │   │       └── getoptions.al
│   │   │   │   ├── io/
│   │   │   │   │   ├── io.dll
│   │   │   │   │   ├── io.exp
│   │   │   │   │   └── io.lib
│   │   │   │   ├── opcode/
│   │   │   │   │   ├── opcode.dll
│   │   │   │   │   ├── opcode.exp
│   │   │   │   │   └── opcode.lib
│   │   │   │   ├── posix/
│   │   │   │   │   ├── abs.al
│   │   │   │   │   ├── alarm.al
│   │   │   │   │   ├── assert.al
│   │   │   │   │   ├── atan2.al
│   │   │   │   │   ├── atexit.al
│   │   │   │   │   ├── atof.al
│   │   │   │   │   ├── atoi.al
│   │   │   │   │   ├── atol.al
│   │   │   │   │   ├── autosplit.ix
│   │   │   │   │   ├── bsearch.al
│   │   │   │   │   ├── calloc.al
│   │   │   │   │   ├── chdir.al
│   │   │   │   │   ├── chmod.al
│   │   │   │   │   ├── chown.al
│   │   │   │   │   ├── clearerr.al
│   │   │   │   │   ├── closedir.al
│   │   │   │   │   ├── cos.al
│   │   │   │   │   ├── creat.al
│   │   │   │   │   ├── div.al
│   │   │   │   │   ├── errno.al
│   │   │   │   │   ├── execl.al
│   │   │   │   │   ├── execle.al
│   │   │   │   │   ├── execlp.al
│   │   │   │   │   ├── execv.al
│   │   │   │   │   ├── execve.al
│   │   │   │   │   ├── execvp.al
│   │   │   │   │   ├── exit.al
│   │   │   │   │   ├── exp.al
│   │   │   │   │   ├── fabs.al
│   │   │   │   │   ├── fclose.al
│   │   │   │   │   ├── fcntl.al
│   │   │   │   │   ├── fdopen.al
│   │   │   │   │   ├── feof.al
│   │   │   │   │   ├── ferror.al
│   │   │   │   │   ├── fflush.al
│   │   │   │   │   ├── fgetc.al
│   │   │   │   │   ├── fgetpos.al
│   │   │   │   │   ├── fgets.al
│   │   │   │   │   ├── fileno.al
│   │   │   │   │   ├── fopen.al
│   │   │   │   │   ├── fork.al
│   │   │   │   │   ├── fprintf.al
│   │   │   │   │   ├── fputc.al
│   │   │   │   │   ├── fputs.al
│   │   │   │   │   ├── fread.al
│   │   │   │   │   ├── free.al
│   │   │   │   │   ├── freopen.al
│   │   │   │   │   ├── fscanf.al
│   │   │   │   │   ├── fseek.al
│   │   │   │   │   ├── fsetpos.al
│   │   │   │   │   ├── fstat.al
│   │   │   │   │   ├── ftell.al
│   │   │   │   │   ├── fwrite.al
│   │   │   │   │   ├── getc.al
│   │   │   │   │   ├── getchar.al
│   │   │   │   │   ├── getcwd.al
│   │   │   │   │   ├── getegid.al
│   │   │   │   │   ├── getenv.al
│   │   │   │   │   ├── geteuid.al
│   │   │   │   │   ├── getgid.al
│   │   │   │   │   ├── getgrgid.al
│   │   │   │   │   ├── getgrnam.al
│   │   │   │   │   ├── getgroups.al
│   │   │   │   │   ├── getlogin.al
│   │   │   │   │   ├── getpgrp.al
│   │   │   │   │   ├── getpid.al
│   │   │   │   │   ├── getppid.al
│   │   │   │   │   ├── getpwnam.al
│   │   │   │   │   ├── getpwuid.al
│   │   │   │   │   ├── gets.al
│   │   │   │   │   ├── getuid.al
│   │   │   │   │   ├── gmtime.al
│   │   │   │   │   ├── isatty.al
│   │   │   │   │   ├── kill.al
│   │   │   │   │   ├── labs.al
│   │   │   │   │   ├── ldiv.al
│   │   │   │   │   ├── link.al
│   │   │   │   │   ├── localtime.al
│   │   │   │   │   ├── log.al
│   │   │   │   │   ├── longjmp.al
│   │   │   │   │   ├── malloc.al
│   │   │   │   │   ├── memchr.al
│   │   │   │   │   ├── memcmp.al
│   │   │   │   │   ├── memcpy.al
│   │   │   │   │   ├── memmove.al
│   │   │   │   │   ├── memset.al
│   │   │   │   │   ├── mkdir.al
│   │   │   │   │   ├── offsetof.al
│   │   │   │   │   ├── opendir.al
│   │   │   │   │   ├── perror.al
│   │   │   │   │   ├── posix.dll
│   │   │   │   │   ├── posix.exp
│   │   │   │   │   ├── posix.lib
│   │   │   │   │   ├── pow.al
│   │   │   │   │   ├── printf.al
│   │   │   │   │   ├── putc.al
│   │   │   │   │   ├── putchar.al
│   │   │   │   │   ├── puts.al
│   │   │   │   │   ├── qsort.al
│   │   │   │   │   ├── raise.al
│   │   │   │   │   ├── rand.al
│   │   │   │   │   ├── readdir.al
│   │   │   │   │   ├── realloc.al
│   │   │   │   │   ├── remove.al
│   │   │   │   │   ├── rename.al
│   │   │   │   │   ├── rewind.al
│   │   │   │   │   ├── rewinddir.al
│   │   │   │   │   ├── rmdir.al
│   │   │   │   │   ├── scanf.al
│   │   │   │   │   ├── setbuf.al
│   │   │   │   │   ├── setgid.al
│   │   │   │   │   ├── setjmp.al
│   │   │   │   │   ├── setuid.al
│   │   │   │   │   ├── setvbuf.al
│   │   │   │   │   ├── siglongjmp.al
│   │   │   │   │   ├── sigsetjmp.al
│   │   │   │   │   ├── sin.al
│   │   │   │   │   ├── sleep.al
│   │   │   │   │   ├── sprintf.al
│   │   │   │   │   ├── sqrt.al
│   │   │   │   │   ├── srand.al
│   │   │   │   │   ├── sscanf.al
│   │   │   │   │   ├── stat.al
│   │   │   │   │   ├── strcat.al
│   │   │   │   │   ├── strchr.al
│   │   │   │   │   ├── strcmp.al
│   │   │   │   │   ├── strcpy.al
│   │   │   │   │   ├── strcspn.al
│   │   │   │   │   ├── strerror.al
│   │   │   │   │   ├── strlen.al
│   │   │   │   │   ├── strncat.al
│   │   │   │   │   ├── strncmp.al
│   │   │   │   │   ├── strncpy.al
│   │   │   │   │   ├── strpbrk.al
│   │   │   │   │   ├── strrchr.al
│   │   │   │   │   ├── strspn.al
│   │   │   │   │   ├── strstr.al
│   │   │   │   │   ├── strtok.al
│   │   │   │   │   ├── system.al
│   │   │   │   │   ├── time.al
│   │   │   │   │   ├── tmpfile.al
│   │   │   │   │   ├── tolower.al
│   │   │   │   │   ├── toupper.al
│   │   │   │   │   ├── umask.al
│   │   │   │   │   ├── ungetc.al
│   │   │   │   │   ├── unlink.al
│   │   │   │   │   ├── utime.al
│   │   │   │   │   ├── vfprintf.al
│   │   │   │   │   ├── vprintf.al
│   │   │   │   │   ├── vsprintf.al
│   │   │   │   │   ├── wait.al
│   │   │   │   │   └── waitpid.al
│   │   │   │   ├── sdbm/
│   │   │   │   │   └── extralibs.ld
│   │   │   │   ├── sdbm_file/
│   │   │   │   │   ├── sdbm_file.dll
│   │   │   │   │   ├── sdbm_file.exp
│   │   │   │   │   └── sdbm_file.lib
│   │   │   │   └── socket/
│   │   │   │       ├── socket.dll
│   │   │   │       ├── socket.exp
│   │   │   │       └── socket.lib
│   │   │   ├── b/
│   │   │   │   ├── asmdata.pm
│   │   │   │   ├── assemble
│   │   │   │   ├── assembler.pm
│   │   │   │   ├── bblock.pm
│   │   │   │   ├── bytecode.pm
│   │   │   │   ├── c.pm
│   │   │   │   ├── cc.pm
│   │   │   │   ├── cc_harness
│   │   │   │   ├── debug.pm
│   │   │   │   ├── deparse.pm
│   │   │   │   ├── disassemble
│   │   │   │   ├── disassembler.pm
│   │   │   │   ├── lint.pm
│   │   │   │   ├── makeliblinks
│   │   │   │   ├── showlex.pm
│   │   │   │   ├── stackobj.pm
│   │   │   │   ├── terse.pm
│   │   │   │   └── xref.pm
│   │   │   ├── cgi/
│   │   │   │   ├── apache.pm
│   │   │   │   ├── carp.pm
│   │   │   │   ├── cookie.pm
│   │   │   │   ├── fast.pm
│   │   │   │   ├── push.pm
│   │   │   │   └── switch.pm
│   │   │   ├── class/
│   │   │   │   └── struct.pm
│   │   │   ├── core/
│   │   │   │   ├── arpa/
│   │   │   │   │   └── inet.h
│   │   │   │   ├── sys/
│   │   │   │   │   └── socket.h
│   │   │   │   ├── av.h
│   │   │   │   ├── buildinfo.h
│   │   │   │   ├── bytecode.h
│   │   │   │   ├── byterun.h
│   │   │   │   ├── cc_runtime.h
│   │   │   │   ├── config.h
│   │   │   │   ├── cop.h
│   │   │   │   ├── cv.h
│   │   │   │   ├── dirent.h
│   │   │   │   ├── dosish.h
│   │   │   │   ├── embed.h
│   │   │   │   ├── embedvar.h
│   │   │   │   ├── extern.h
│   │   │   │   ├── fakethr.h
│   │   │   │   ├── form.h
│   │   │   │   ├── gv.h
│   │   │   │   ├── handy.h
│   │   │   │   ├── hv.h
│   │   │   │   ├── intern.h
│   │   │   │   ├── intrpvar.h
│   │   │   │   ├── iperlsys.h
│   │   │   │   ├── keywords.h
│   │   │   │   ├── mg.h
│   │   │   │   ├── netdb.h
│   │   │   │   ├── nostdio.h
│   │   │   │   ├── objpp.h
│   │   │   │   ├── objxsub.h
│   │   │   │   ├── op.h
│   │   │   │   ├── opcode.h
│   │   │   │   ├── patchlevel.h
│   │   │   │   ├── perl.h
│   │   │   │   ├── perlcapi.h
│   │   │   │   ├── perlcapi.lib
│   │   │   │   ├── perlcore.lib
│   │   │   │   ├── perlcrt.lib
│   │   │   │   ├── perlez.h
│   │   │   │   ├── perlez.lib
│   │   │   │   ├── perlhost.h
│   │   │   │   ├── perlio.h
│   │   │   │   ├── perlsdio.h
│   │   │   │   ├── perlsfio.h
│   │   │   │   ├── perlvars.h
│   │   │   │   ├── perly.h
│   │   │   │   ├── pp.h
│   │   │   │   ├── pp_proto.h
│   │   │   │   ├── proto.h
│   │   │   │   ├── regcomp.h
│   │   │   │   ├── regexp.h
│   │   │   │   ├── regnodes.h
│   │   │   │   ├── scope.h
│   │   │   │   ├── sv.h
│   │   │   │   ├── thrdvar.h
│   │   │   │   ├── thread.h
│   │   │   │   ├── unixish.h
│   │   │   │   ├── util.h
│   │   │   │   ├── win32.h
│   │   │   │   ├── win32iop.h
│   │   │   │   ├── win32thread.h
│   │   │   │   ├── xslock.h
│   │   │   │   └── xsub.h
│   │   │   ├── cpan/
│   │   │   │   ├── firsttime.pm
│   │   │   │   └── nox.pm
│   │   │   ├── data/
│   │   │   │   └── dumper.pm
│   │   │   ├── devel/
│   │   │   │   └── selfstubber.pm
│   │   │   ├── extutils/
│   │   │   │   ├── command.pm
│   │   │   │   ├── embed.pm
│   │   │   │   ├── inst
│   │   │   │   ├── install.pm
│   │   │   │   ├── installed.pm
│   │   │   │   ├── liblist.pm
│   │   │   │   ├── makemaker.pm
│   │   │   │   ├── manifest.pm
│   │   │   │   ├── miniperl.pm
│   │   │   │   ├── mkbootstrap.pm
│   │   │   │   ├── mksymlists.pm
│   │   │   │   ├── mm_os2.pm
│   │   │   │   ├── mm_unix.pm
│   │   │   │   ├── mm_vms.pm
│   │   │   │   ├── mm_win32.pm
│   │   │   │   ├── packlist.pm
│   │   │   │   ├── testlib.pm
│   │   │   │   ├── typemap
│   │   │   │   └── xsubpp
│   │   │   ├── file/
│   │   │   │   ├── spec/
│   │   │   │   │   ├── functions.pm
│   │   │   │   │   ├── mac.pm
│   │   │   │   │   ├── os2.pm
│   │   │   │   │   ├── unix.pm
│   │   │   │   │   ├── vms.pm
│   │   │   │   │   └── win32.pm
│   │   │   │   ├── basename.pm
│   │   │   │   ├── checktree.pm
│   │   │   │   ├── compare.pm
│   │   │   │   ├── copy.pm
│   │   │   │   ├── dosglob.pm
│   │   │   │   ├── find.pm
│   │   │   │   ├── path.pm
│   │   │   │   ├── spec.pm
│   │   │   │   └── stat.pm
│   │   │   ├── getopt/
│   │   │   │   ├── long.pm
│   │   │   │   └── std.pm
│   │   │   ├── i18n/
│   │   │   │   └── collate.pm
│   │   │   ├── io/
│   │   │   │   ├── file.pm
│   │   │   │   ├── handle.pm
│   │   │   │   ├── pipe.pm
│   │   │   │   ├── seekable.pm
│   │   │   │   ├── select.pm
│   │   │   │   └── socket.pm
│   │   │   ├── ipc/
│   │   │   │   ├── open2.pm
│   │   │   │   └── open3.pm
│   │   │   ├── math/
│   │   │   │   ├── bigfloat.pm
│   │   │   │   ├── bigint.pm
│   │   │   │   ├── complex.pm
│   │   │   │   └── trig.pm
│   │   │   ├── net/
│   │   │   │   ├── hostent.pm
│   │   │   │   ├── netent.pm
│   │   │   │   ├── ping.pm
│   │   │   │   ├── protoent.pm
│   │   │   │   └── servent.pm
│   │   │   ├── pod/
│   │   │   │   ├── functions.pm
│   │   │   │   ├── html.pm
│   │   │   │   ├── perl.pod
│   │   │   │   ├── perl5004delta.pod
│   │   │   │   ├── perlapio.pod
│   │   │   │   ├── perlbook.pod
│   │   │   │   ├── perlbot.pod
│   │   │   │   ├── perlcall.pod
│   │   │   │   ├── perldata.pod
│   │   │   │   ├── perldebug.pod
│   │   │   │   ├── perldelta.pod
│   │   │   │   ├── perldiag.pod
│   │   │   │   ├── perldsc.pod
│   │   │   │   ├── perlembed.pod
│   │   │   │   ├── perlfaq.pod
│   │   │   │   ├── perlfaq1.pod
│   │   │   │   ├── perlfaq2.pod
│   │   │   │   ├── perlfaq3.pod
│   │   │   │   ├── perlfaq4.pod
│   │   │   │   ├── perlfaq5.pod
│   │   │   │   ├── perlfaq6.pod
│   │   │   │   ├── perlfaq7.pod
│   │   │   │   ├── perlfaq8.pod
│   │   │   │   ├── perlfaq9.pod
│   │   │   │   ├── perlform.pod
│   │   │   │   ├── perlfunc.pod
│   │   │   │   ├── perlguts.pod
│   │   │   │   ├── perlhist.pod
│   │   │   │   ├── perlipc.pod
│   │   │   │   ├── perllocale.pod
│   │   │   │   ├── perllol.pod
│   │   │   │   ├── perlmod.pod
│   │   │   │   ├── perlmodinstall.pod
│   │   │   │   ├── perlmodlib.pod
│   │   │   │   ├── perlobj.pod
│   │   │   │   ├── perlop.pod
│   │   │   │   ├── perlopentut.pod
│   │   │   │   ├── perlpod.pod
│   │   │   │   ├── perlport.pod
│   │   │   │   ├── perlre.pod
│   │   │   │   ├── perlref.pod
│   │   │   │   ├── perlreftut.pod
│   │   │   │   ├── perlrun.pod
│   │   │   │   ├── perlsec.pod
│   │   │   │   ├── perlstyle.pod
│   │   │   │   ├── perlsub.pod
│   │   │   │   ├── perlsyn.pod
│   │   │   │   ├── perlthrtut.pod
│   │   │   │   ├── perltie.pod
│   │   │   │   ├── perltoc.pod
│   │   │   │   ├── perltoot.pod
│   │   │   │   ├── perltrap.pod
│   │   │   │   ├── perlvar.pod
│   │   │   │   ├── perlwin32.pod
│   │   │   │   ├── perlxs.pod
│   │   │   │   ├── perlxstut.pod
│   │   │   │   ├── text.pm
│   │   │   │   └── win32.pod
│   │   │   ├── search/
│   │   │   │   └── dict.pm
│   │   │   ├── sys/
│   │   │   │   ├── hostname.pm
│   │   │   │   └── syslog.pm
│   │   │   ├── term/
│   │   │   │   ├── cap.pm
│   │   │   │   ├── complete.pm
│   │   │   │   └── readline.pm
│   │   │   ├── test/
│   │   │   │   └── harness.pm
│   │   │   ├── text/
│   │   │   │   ├── abbrev.pm
│   │   │   │   ├── parsewords.pm
│   │   │   │   ├── soundex.pm
│   │   │   │   ├── tabs.pm
│   │   │   │   └── wrap.pm
│   │   │   ├── tie/
│   │   │   │   ├── array.pm
│   │   │   │   ├── handle.pm
│   │   │   │   ├── hash.pm
│   │   │   │   ├── refhash.pm
│   │   │   │   ├── scalar.pm
│   │   │   │   └── substrhash.pm
│   │   │   ├── time/
│   │   │   │   ├── gmtime.pm
│   │   │   │   ├── local.pm
│   │   │   │   ├── localtime.pm
│   │   │   │   └── tm.pm
│   │   │   ├── user/
│   │   │   │   ├── grent.pm
│   │   │   │   └── pwent.pm
│   │   │   ├── abbrev.pl
│   │   │   ├── anydbm_file.pm
│   │   │   ├── assert.pl
│   │   │   ├── attrs.pm
│   │   │   ├── autoloader.pm
│   │   │   ├── autosplit.pm
│   │   │   ├── autouse.pm
│   │   │   ├── b.pm
│   │   │   ├── base.pm
│   │   │   ├── benchmark.pm
│   │   │   ├── bigfloat.pl
│   │   │   ├── bigint.pl
│   │   │   ├── bigrat.pl
│   │   │   ├── blib.pm
│   │   │   ├── cacheout.pl
│   │   │   ├── carp.pm
│   │   │   ├── cgi.pm
│   │   │   ├── chat2.pl
│   │   │   ├── complete.pl
│   │   │   ├── config.pm
│   │   │   ├── constant.pm
│   │   │   ├── cpan.pm
│   │   │   ├── ctime.pl
│   │   │   ├── cwd.pm
│   │   │   ├── diagnostics.pm
│   │   │   ├── dirhandle.pm
│   │   │   ├── dotsh.pl
│   │   │   ├── dumpvalue.pm
│   │   │   ├── dumpvar.pl
│   │   │   ├── dynaloader.pm
│   │   │   ├── english.pm
│   │   │   ├── env.pm
│   │   │   ├── errno.pm
│   │   │   ├── exceptions.pl
│   │   │   ├── exporter.pm
│   │   │   ├── fastcwd.pl
│   │   │   ├── fatal.pm
│   │   │   ├── fcntl.pm
│   │   │   ├── fields.pm
│   │   │   ├── filecache.pm
│   │   │   ├── filehandle.pm
│   │   │   ├── find.pl
│   │   │   ├── findbin.pm
│   │   │   ├── finddepth.pl
│   │   │   ├── flush.pl
│   │   │   ├── ftp.pl
│   │   │   ├── getcwd.pl
│   │   │   ├── getopt.pl
│   │   │   ├── getopts.pl
│   │   │   ├── hostname.pl
│   │   │   ├── importenv.pl
│   │   │   ├── integer.pm
│   │   │   ├── io.pm
│   │   │   ├── less.pm
│   │   │   ├── lib.pm
│   │   │   ├── locale.pm
│   │   │   ├── look.pl
│   │   │   ├── network.pl
│   │   │   ├── newgetopt.pl
│   │   │   ├── o.pm
│   │   │   ├── opcode.pm
│   │   │   ├── open2.pl
│   │   │   ├── open3.pl
│   │   │   ├── ops.pm
│   │   │   ├── overload.pm
│   │   │   ├── perl5db.pl
│   │   │   ├── perllocal.pod
│   │   │   ├── posix.pm
│   │   │   ├── posix.pod
│   │   │   ├── pwd.pl
│   │   │   ├── re.pm
│   │   │   ├── safe.pm
│   │   │   ├── sdbm_file.pm
│   │   │   ├── selectsaver.pm
│   │   │   ├── selfloader.pm
│   │   │   ├── shell.pm
│   │   │   ├── shellwords.pl
│   │   │   ├── sigtrap.pm
│   │   │   ├── socket.pm
│   │   │   ├── stat.pl
│   │   │   ├── strict.pm
│   │   │   ├── subs.pm
│   │   │   ├── symbol.pm
│   │   │   ├── syslog.pl
│   │   │   ├── tainted.pl
│   │   │   ├── termcap.pl
│   │   │   ├── test.pm
│   │   │   ├── timelocal.pl
│   │   │   ├── universal.pm
│   │   │   ├── validate.pl
│   │   │   └── vars.pm
│   │   └── site/
│   │       └── lib/
│   │           ├── archive/
│   │           │   └── tar.pm
│   │           ├── auto/
│   │           │   ├── compress/
│   │           │   │   └── zlib/
│   │           │   │       ├── autosplit.ix
│   │           │   │       ├── zlib.dll
│   │           │   │       ├── zlib.exp
│   │           │   │       └── zlib.lib
│   │           │   ├── mime/
│   │           │   │   └── base64/
│   │           │   │       ├── base64.dll
│   │           │   │       ├── base64.exp
│   │           │   │       └── base64.lib
│   │           │   ├── win32/
│   │           │   │   ├── changenotify/
│   │           │   │   │   ├── changenotify.dll
│   │           │   │   │   ├── changenotify.exp
│   │           │   │   │   └── changenotify.lib
│   │           │   │   ├── clipboard/
│   │           │   │   │   ├── clipboard.dll
│   │           │   │   │   ├── clipboard.exp
│   │           │   │   │   └── clipboard.lib
│   │           │   │   ├── console/
│   │           │   │   │   ├── console.dll
│   │           │   │   │   ├── console.exp
│   │           │   │   │   └── console.lib
│   │           │   │   ├── event/
│   │           │   │   │   ├── event.dll
│   │           │   │   │   ├── event.exp
│   │           │   │   │   └── event.lib
│   │           │   │   ├── eventlog/
│   │           │   │   │   ├── eventlog.dll
│   │           │   │   │   ├── eventlog.exp
│   │           │   │   │   └── eventlog.lib
│   │           │   │   ├── file/
│   │           │   │   │   ├── file.dll
│   │           │   │   │   ├── file.exp
│   │           │   │   │   └── file.lib
│   │           │   │   ├── filesecurity/
│   │           │   │   │   ├── filesecurity.dll
│   │           │   │   │   ├── filesecurity.exp
│   │           │   │   │   └── filesecurity.lib
│   │           │   │   ├── internet/
│   │           │   │   │   ├── internet.dll
│   │           │   │   │   ├── internet.exp
│   │           │   │   │   └── internet.lib
│   │           │   │   ├── ipc/
│   │           │   │   │   ├── ipc.dll
│   │           │   │   │   ├── ipc.exp
│   │           │   │   │   └── ipc.lib
│   │           │   │   ├── mutex/
│   │           │   │   │   ├── mutex.dll
│   │           │   │   │   ├── mutex.exp
│   │           │   │   │   └── mutex.lib
│   │           │   │   ├── netadmin/
│   │           │   │   │   ├── netadmin.dll
│   │           │   │   │   ├── netadmin.exp
│   │           │   │   │   └── netadmin.lib
│   │           │   │   ├── netresource/
│   │           │   │   │   ├── autosplit.ix
│   │           │   │   │   ├── netresource.dll
│   │           │   │   │   ├── netresource.exp
│   │           │   │   │   └── netresource.lib
│   │           │   │   ├── odbc/
│   │           │   │   │   ├── odbc.dll
│   │           │   │   │   ├── odbc.exp
│   │           │   │   │   └── odbc.lib
│   │           │   │   ├── ole/
│   │           │   │   │   ├── ole.dll
│   │           │   │   │   ├── ole.exp
│   │           │   │   │   └── ole.lib
│   │           │   │   ├── perflib/
│   │           │   │   │   ├── autosplit.ix
│   │           │   │   │   ├── perflib.dll
│   │           │   │   │   ├── perflib.exp
│   │           │   │   │   └── perflib.lib
│   │           │   │   ├── pipe/
│   │           │   │   │   ├── pipe.dll
│   │           │   │   │   ├── pipe.exp
│   │           │   │   │   └── pipe.lib
│   │           │   │   ├── process/
│   │           │   │   │   ├── process.dll
│   │           │   │   │   ├── process.exp
│   │           │   │   │   └── process.lib
│   │           │   │   ├── registry/
│   │           │   │   │   ├── registry.dll
│   │           │   │   │   ├── registry.exp
│   │           │   │   │   └── registry.lib
│   │           │   │   ├── semaphore/
│   │           │   │   │   ├── semaphore.dll
│   │           │   │   │   ├── semaphore.exp
│   │           │   │   │   └── semaphore.lib
│   │           │   │   ├── service/
│   │           │   │   │   ├── service.dll
│   │           │   │   │   ├── service.exp
│   │           │   │   │   └── service.lib
│   │           │   │   ├── shortcut/
│   │           │   │   │   ├── shortcut.dll
│   │           │   │   │   ├── shortcut.exp
│   │           │   │   │   └── shortcut.lib
│   │           │   │   ├── sound/
│   │           │   │   │   ├── sound.dll
│   │           │   │   │   ├── sound.exp
│   │           │   │   │   └── sound.lib
│   │           │   │   ├── winerror/
│   │           │   │   │   ├── winerror.dll
│   │           │   │   │   ├── winerror.exp
│   │           │   │   │   └── winerror.lib
│   │           │   │   ├── win32.dll
│   │           │   │   ├── win32.exp
│   │           │   │   └── win32.lib
│   │           │   ├── win32api/
│   │           │   │   ├── file/
│   │           │   │   │   ├── file.dll
│   │           │   │   │   ├── file.exp
│   │           │   │   │   └── file.lib
│   │           │   │   ├── net/
│   │           │   │   │   ├── net.dll
│   │           │   │   │   ├── net.exp
│   │           │   │   │   └── net.lib
│   │           │   │   └── registry/
│   │           │   │       ├── registry.dll
│   │           │   │       ├── registry.exp
│   │           │   │       └── registry.lib
│   │           │   ├── xml/
│   │           │   │   └── parser/
│   │           │   │       └── expat/
│   │           │   │           ├── expat.dll
│   │           │   │           ├── expat.exp
│   │           │   │           └── expat.lib
│   │           │   └── zlib-1.0.4/
│   │           │       └── extralibs.ld
│   │           ├── bundle/
│   │           │   └── lwp.pm
│   │           ├── compress/
│   │           │   └── zlib.pm
│   │           ├── file/
│   │           │   └── listing.pm
│   │           ├── html/
│   │           │   ├── entities.pm
│   │           │   ├── filter.pm
│   │           │   ├── headparser.pm
│   │           │   ├── linkextor.pm
│   │           │   ├── parser.pm
│   │           │   └── tokeparser.pm
│   │           ├── http/
│   │           │   ├── headers/
│   │           │   │   ├── auth.pm
│   │           │   │   ├── etag.pm
│   │           │   │   └── util.pm
│   │           │   ├── request/
│   │           │   │   └── common.pm
│   │           │   ├── cookies.pm
│   │           │   ├── daemon.pm
│   │           │   ├── date.pm
│   │           │   ├── headers.pm
│   │           │   ├── message.pm
│   │           │   ├── negotiate.pm
│   │           │   ├── request.pm
│   │           │   ├── response.pm
│   │           │   └── status.pm
│   │           ├── lwp/
│   │           │   ├── authen/
│   │           │   │   ├── basic.pm
│   │           │   │   └── digest.pm
│   │           │   ├── protocol/
│   │           │   │   ├── data.pm
│   │           │   │   ├── file.pm
│   │           │   │   ├── ftp.pm
│   │           │   │   ├── gopher.pm
│   │           │   │   ├── http.pm
│   │           │   │   ├── https.pm
│   │           │   │   ├── mailto.pm
│   │           │   │   └── nntp.pm
│   │           │   ├── debug.pm
│   │           │   ├── media.types
│   │           │   ├── mediatypes.pm
│   │           │   ├── membermixin.pm
│   │           │   ├── protocol.pm
│   │           │   ├── robotua.pm
│   │           │   ├── simple.pm
│   │           │   └── useragent.pm
│   │           ├── mime/
│   │           │   ├── base64.pm
│   │           │   └── quotedprint.pm
│   │           ├── net/
│   │           │   ├── ftp/
│   │           │   │   ├── a.pm
│   │           │   │   ├── dataconn.pm
│   │           │   │   ├── e.pm
│   │           │   │   ├── i.pm
│   │           │   │   └── l.pm
│   │           │   ├── cmd.pm
│   │           │   ├── config.pm
│   │           │   ├── domain.pm
│   │           │   ├── dummyinetd.pm
│   │           │   ├── ftp.pm
│   │           │   ├── netrc.pm
│   │           │   ├── nntp.pm
│   │           │   ├── ph.pm
│   │           │   ├── pop3.pm
│   │           │   ├── smtp.pm
│   │           │   ├── snpp.pm
│   │           │   └── time.pm
│   │           ├── pod/
│   │           │   ├── perlez.pod
│   │           │   └── winhtml.pm
│   │           ├── uri/
│   │           │   ├── file/
│   │           │   │   ├── base.pm
│   │           │   │   ├── fat.pm
│   │           │   │   ├── mac.pm
│   │           │   │   ├── os2.pm
│   │           │   │   ├── unix.pm
│   │           │   │   └── win32.pm
│   │           │   ├── _foreign.pm
│   │           │   ├── _generic.pm
│   │           │   ├── _login.pm
│   │           │   ├── _query.pm
│   │           │   ├── _segment.pm
│   │           │   ├── _server.pm
│   │           │   ├── _userpass.pm
│   │           │   ├── data.pm
│   │           │   ├── escape.pm
│   │           │   ├── file.pm
│   │           │   ├── ftp.pm
│   │           │   ├── gopher.pm
│   │           │   ├── heuristic.pm
│   │           │   ├── http.pm
│   │           │   ├── https.pm
│   │           │   ├── ldap.pm
│   │           │   ├── mailto.pm
│   │           │   ├── news.pm
│   │           │   ├── nntp.pm
│   │           │   ├── pop.pm
│   │           │   ├── rlogin.pm
│   │           │   ├── snews.pm
│   │           │   ├── telnet.pm
│   │           │   ├── url.pm
│   │           │   └── withbase.pm
│   │           ├── win32/
│   │           │   ├── ole/
│   │           │   │   ├── const.pm
│   │           │   │   ├── enum.pm
│   │           │   │   ├── lite.pm
│   │           │   │   ├── news.pod
│   │           │   │   ├── nls.pm
│   │           │   │   ├── typeinfo.pm
│   │           │   │   └── variant.pm
│   │           │   ├── changenotify.pm
│   │           │   ├── client.pl
│   │           │   ├── clipboard.pm
│   │           │   ├── console.pm
│   │           │   ├── event.pm
│   │           │   ├── eventlog.pm
│   │           │   ├── file.pm
│   │           │   ├── filesecurity.pm
│   │           │   ├── internet.pm
│   │           │   ├── ipc.pm
│   │           │   ├── mutex.pm
│   │           │   ├── netadmin.pm
│   │           │   ├── netresource.pm
│   │           │   ├── odbc.pm
│   │           │   ├── ole.pm
│   │           │   ├── perflib.pm
│   │           │   ├── pipe.pm
│   │           │   ├── process.pm
│   │           │   ├── registry.pm
│   │           │   ├── semaphore.pm
│   │           │   ├── server.pl
│   │           │   ├── service.pm
│   │           │   ├── shortcut.pm
│   │           │   ├── sound.pm
│   │           │   ├── test-async.pl
│   │           │   ├── test.pl
│   │           │   ├── tieregistry.pm
│   │           │   └── winerror.pm
│   │           ├── win32api/
│   │           │   ├── file.pm
│   │           │   ├── net.pm
│   │           │   └── registry.pm
│   │           ├── www/
│   │           │   ├── robotrules/
│   │           │   │   └── anydbm_file.pm
│   │           │   └── robotrules.pm
│   │           ├── xml/
│   │           │   ├── parser/
│   │           │   │   ├── encodings/
│   │           │   │   │   ├── big5.enc
│   │           │   │   │   ├── euc-kr.enc
│   │           │   │   │   ├── iso-8859-2.enc
│   │           │   │   │   ├── iso-8859-3.enc
│   │           │   │   │   ├── iso-8859-4.enc
│   │           │   │   │   ├── iso-8859-5.enc
│   │           │   │   │   ├── iso-8859-7.enc
│   │           │   │   │   ├── iso-8859-8.enc
│   │           │   │   │   ├── iso-8859-9.enc
│   │           │   │   │   ├── japanese_encodings.msg
│   │           │   │   │   ├── readme
│   │           │   │   │   ├── windows-1250.enc
│   │           │   │   │   ├── x-euc-jp-jisx0221.enc
│   │           │   │   │   ├── x-euc-jp-unicode.enc
│   │           │   │   │   ├── x-sjis-cp932.enc
│   │           │   │   │   ├── x-sjis-jdk117.enc
│   │           │   │   │   ├── x-sjis-jisx0221.enc
│   │           │   │   │   └── x-sjis-unicode.enc
│   │           │   │   ├── expat/
│   │           │   │   │   ├── bin/
│   │           │   │   │   │   ├── xmlparse.dll
│   │           │   │   │   │   ├── xmltok.dll
│   │           │   │   │   │   └── xmlwf.exe
│   │           │   │   │   ├── gennmtab/
│   │           │   │   │   │   ├── gennmtab.c
│   │           │   │   │   │   └── gennmtab.dsp
│   │           │   │   │   ├── lib/
│   │           │   │   │   │   ├── xmlparse.lib
│   │           │   │   │   │   └── xmltok.lib
│   │           │   │   │   ├── sample/
│   │           │   │   │   │   ├── build.bat
│   │           │   │   │   │   └── elements.c
│   │           │   │   │   ├── xmlparse/
│   │           │   │   │   │   ├── hashtable.c
│   │           │   │   │   │   ├── hashtable.h
│   │           │   │   │   │   ├── hashtable.obj
│   │           │   │   │   │   ├── xmlparse.c
│   │           │   │   │   │   ├── xmlparse.c.orig
│   │           │   │   │   │   ├── xmlparse.dsp
│   │           │   │   │   │   ├── xmlparse.h
│   │           │   │   │   │   ├── xmlparse.h.orig
│   │           │   │   │   │   └── xmlparse.obj
│   │           │   │   │   ├── xmltok/
│   │           │   │   │   │   ├── asciitab.h
│   │           │   │   │   │   ├── dllmain.c
│   │           │   │   │   │   ├── iasciitab.h
│   │           │   │   │   │   ├── latin1tab.h
│   │           │   │   │   │   ├── nametab.h
│   │           │   │   │   │   ├── utf8tab.h
│   │           │   │   │   │   ├── xmldef.h
│   │           │   │   │   │   ├── xmlrole.c
│   │           │   │   │   │   ├── xmlrole.h
│   │           │   │   │   │   ├── xmlrole.obj
│   │           │   │   │   │   ├── xmltok.c
│   │           │   │   │   │   ├── xmltok.dsp
│   │           │   │   │   │   ├── xmltok.h
│   │           │   │   │   │   ├── xmltok.obj
│   │           │   │   │   │   ├── xmltok_impl.c
│   │           │   │   │   │   ├── xmltok_impl.h
│   │           │   │   │   │   └── xmltok_ns.c
│   │           │   │   │   ├── xmlwf/
│   │           │   │   │   │   ├── codepage.c
│   │           │   │   │   │   ├── codepage.h
│   │           │   │   │   │   ├── filemap.h
│   │           │   │   │   │   ├── readfilemap.c
│   │           │   │   │   │   ├── unixfilemap.c
│   │           │   │   │   │   ├── win32filemap.c
│   │           │   │   │   │   ├── xmlfile.c
│   │           │   │   │   │   ├── xmlfile.h
│   │           │   │   │   │   ├── xmltchar.h
│   │           │   │   │   │   ├── xmlwf.c
│   │           │   │   │   │   └── xmlwf.dsp
│   │           │   │   │   ├── expat.dsw
│   │           │   │   │   ├── expat.html
│   │           │   │   │   └── makefile
│   │           │   │   └── expat.pm
│   │           │   ├── element.pm
│   │           │   ├── parser.pm
│   │           │   ├── ppd.pm
│   │           │   ├── ppmconfig.pm
│   │           │   └── validatingelement.pm
│   │           ├── htmlhelp.pm
│   │           ├── lwp.pm
│   │           ├── lwpcook.pod
│   │           ├── metabaseconfig.pm
│   │           ├── ole.pm
│   │           ├── ppm.pm
│   │           ├── ppm.xml
│   │           ├── uri.pm
│   │           └── win32.pm
│   ├── addsect.exe
│   ├── advpack.dll
│   ├── alias.exe
│   ├── aliasobj.exe
│   ├── ansi2uni.exe
│   ├── appendtool.exe
│   ├── bbincr.exe
│   ├── bcdazzle.exe
│   ├── bcdist.exe
│   ├── bcrunas.exe
│   ├── bin2c.exe
│   ├── bind.exe
│   ├── bingen.exe
│   ├── binplace.exe
│   ├── bldhives.exe
│   ├── bldrthnk.exe
│   ├── bmf2mof.exe
│   ├── bmofpars.dll
│   ├── build.exe
│   ├── c1.dll
│   ├── c1xx.dll
│   ├── c2.dll
│   ├── cabarc.exe
│   ├── cabbench.exe
│   ├── cabcheck.exe
│   ├── cabinc.exe
│   ├── cabprep.exe
│   ├── calchash.exe
│   ├── capicom.dll
│   ├── cat.exe
│   ├── certmgr.exe
│   ├── checkfix.exe
│   ├── chktrust.exe
│   ├── chmode.exe
│   ├── cl.exe
│   ├── cleaninf.exe
│   ├── compdir.exe
│   ├── compress.exe
│   ├── configs.dll
│   ├── cp.exe
│   ├── crunch.dll
│   ├── csenroll.exe
│   ├── cvdump.exe
│   ├── cvtres.exe
│   ├── dbgtopdb.exe
│   ├── dcomp.exe
│   ├── diamond.exe
│   ├── diff.exe
│   ├── dmpobj.exe
│   ├── drvlist.exe
│   ├── ech.exe
│   ├── echotime.exe
│   ├── emptydirs.exe
│   ├── encaddrs.exe
│   ├── escpeinf.exe
│   ├── esputil.dll
│   ├── extract.exe
│   ├── fcopy.exe
│   ├── filegen.exe
│   ├── filever.exe
│   ├── fixrevtool.exe
│   ├── flist.exe
│   ├── freedisk.exe
│   ├── fusionbuildtool.exe
│   ├── fusionmanifestvalidator.exe
│   ├── genddf.exe
│   ├── generr.exe
│   ├── genlvl.exe
│   ├── gennt32t.exe
│   ├── gensrv.exe
│   ├── genthnk.exe
│   ├── genxx.exe
│   ├── getpdbname.exe
│   ├── gidl.exe
│   ├── gutils.dll
│   ├── hdivide.exe
│   ├── head.exe
│   ├── heat42.dll
│   ├── heat42s.dll
│   ├── hextract.exe
│   ├── hiveini.exe
│   ├── hivepp.exe
│   ├── hsplit.exe
│   ├── hsssetuptool.exe
│   ├── hwdatgen.exe
│   ├── iasinfdb.exe
│   ├── idlclean.exe
│   ├── iexpress.exe
│   ├── imagecfg.exe
│   ├── implib.exe
│   ├── infcat.exe
│   ├── infflist.exe
│   ├── infmerge.exe
│   ├── infparse.dll
│   ├── infparser.exe
│   ├── infs.exe
│   ├── infscan.exe
│   ├── infsize.exe
│   ├── inftest.exe
│   ├── infutil2.exe
│   ├── iniparse.dll
│   ├── initodat.exe
│   ├── iodll.dll
│   ├── jscript.dll
│   ├── kbdtool.exe
│   ├── kill.exe
│   ├── layout.exe
│   ├── lcadmin.exe
│   ├── lcbuild.exe
│   ├── lccmd.exe
│   ├── lcdef.reg
│   ├── lcman.dll
│   ├── lcscan.exe
│   ├── lctools.chm
│   ├── lib.exe
│   ├── link.exe
│   ├── link16.exe
│   ├── list.exe
│   ├── listmung.exe
│   ├── local.exe
│   ├── locutil.dll
│   ├── locxml.dll
│   ├── locxml.dtd
│   ├── locxml.xml
│   ├── logerr.exe
│   ├── loom.dll
│   ├── m4.exe
│   ├── mac.dll
│   ├── maccsp.exe
│   ├── macutil.exe
│   ├── makecab.exe
│   ├── makecat.exe
│   ├── makelink.exe
│   ├── makeodl.exe
│   ├── makeploc.exe
│   ├── makesfx.exe
│   ├── mapmsg.exe
│   ├── mapsym.exe
│   ├── masm386.exe
│   ├── mc.exe
│   ├── mergemod.dll
│   ├── mergetok.exe
│   ├── mflparse.dll
│   ├── mflsub32.dll
│   ├── mibcc.exe
│   ├── midl.exe
│   ├── midlc.exe
│   ├── midleb.exe
│   ├── midlpg.exe
│   ├── midlyacc.exe
│   ├── mirror.exe
│   ├── mitdiff.dll
│   ├── mitutil.dll
│   ├── mkdcache.exe
│   ├── mkerrtbl.exe
│   ├── mkmsg.exe
│   ├── mktyplib.exe
│   ├── mkupdate.exe
│   ├── ml.err
│   ├── ml.exe
│   ├── ml611d.exe
│   ├── mncparse.dll
│   ├── mofcomp.exe
│   ├── mofd.dll
│   ├── msdis130.dll
│   ├── msicabsz.exe
│   ├── msidb.exe
│   ├── msifiler.exe
│   ├── msiinfo.exe
│   ├── msiparse.dll
│   ├── msiparse.ini
│   ├── msistver.exe
│   ├── msitran.exe
│   ├── msival.exe
│   ├── msizap.exe
│   ├── msobj10.dll
│   ├── mspdb60.dll
│   ├── mspdb70.dll
│   ├── msvcp60.dll
│   ├── msvcp70.dll
│   ├── msvcr70.dll
│   ├── msxml2.dll
│   ├── msxml2r.dll
│   ├── msxml3.dll
│   ├── msxml3r.dll
│   ├── mt.exe
│   ├── mtdir.exe
│   ├── mtlocal.dll
│   ├── mtodaemon.exe
│   ├── mtodproxy.dll
│   ├── mtrcopy.dll
│   ├── mtscript.exe
│   ├── mtscrprx.dll
│   ├── muibld.exe
│   ├── muirct.exe
│   ├── munge.exe
│   ├── nmake.exe
│   ├── ntwdblib.dll
│   ├── nullfile.exe
│   ├── ocinf.exe
│   ├── oemmint.exe
│   ├── opprec.exe
│   ├── packthem.exe
│   ├── parseman.dll
│   ├── parsutil.dll
│   ├── pcopy.exe
│   ├── pdbdump.exe
│   ├── pecomp.exe
│   ├── pidinit.exe
│   ├── plp.dll
│   ├── plputil.dll
│   ├── ppm2pps.exe
│   ├── preprocessor.exe
│   ├── prodfilt.exe
│   ├── qgrep.exe
│   ├── razacl.exe
│   ├── rc.exe
│   ├── rcdata1.dll
│   ├── rcdll.dll
│   ├── rebase.exe
│   ├── remote.exe
│   ├── removesym.exe
│   ├── rep.exe
│   ├── rmtshare.exe
│   ├── roshare.exe
│   ├── rsrc.exe
│   ├── rwwin16.dll
│   ├── rwwin32.dll
│   ├── sd.exe
│   ├── sdclient.exe
│   ├── sdv.exe
│   ├── seterror.exe
│   ├── setreg.exe
│   ├── sfxcab.exe
│   ├── shimdbc.exe
│   ├── showsig.exe
│   ├── signcode.exe
│   ├── signcsp.exe
│   ├── signtool.exe
│   ├── size.exe
│   ├── sleep.exe
│   ├── smashlck.exe
│   ├── sortpp.exe
│   ├── splitsym.exe
│   ├── srgparse.dll
│   ├── stampinf.exe
│   ├── stripinf.exe
│   ├── structo.exe
│   ├── stubgen.exe
│   ├── symchk.exe
│   ├── symmake.exe
│   ├── symstore.exe
│   ├── tail.exe
│   ├── tfindcer.exe
│   ├── thunk.exe
│   ├── timer.exe
│   ├── tlist.exe
│   ├── touch.exe
│   ├── tracewpp.exe
│   ├── tscrtadd.exe
│   ├── tscrtvfy.exe
│   ├── uixport.exe
│   ├── unitext.exe
│   ├── uniutil.exe
│   ├── updateos.vbs
│   ├── updcat.exe
│   ├── uuidgen.exe
│   ├── vermsg.exe
│   ├── vertool.exe
│   ├── vxdparse.dll
│   ├── w95inf16.dll
│   ├── w95inf32.dll
│   ├── wbemcomn.dll
│   ├── wc.exe
│   ├── wcshdr.exe
│   ├── wextract.exe
│   ├── where.exe
│   ├── win16.dll
│   ├── win32.dll
│   ├── win32inf.dll
│   ├── windiff.exe
│   ├── wmimofck.exe
│   ├── wmiparse.dll
│   ├── wowlist.exe
│   ├── ws2hdr.exe
│   ├── wspcfg.ini
│   ├── xdosnet.exe
│   └── zwapi.exe
├── alias.nt
├── alias.sdx
├── amd64mk.inc
├── appschema.xml
├── autostart.js
├── bcauto.cmd
├── bcbuild.cmd
├── bcbuild.js
├── bcdazzle.js
├── bcdist.js
├── bcerrorcheck.js
├── binariesacl.txt
├── bldcon.cmd
├── buildmachines.intlred.txt
├── buildmachines.txt
├── buildstrlen.cmd
├── buildtimes.cmd
├── buildtimes.js
├── buildwin.cmd
├── buildx.cmd
├── cabstart.cmd
├── changelab.pl
├── changestobuild.cmd
├── changestofiles.pl
├── checkbuild.cmd
├── checkdepots.cmd
├── checkdepots.pl
├── checktestpca.cmd
├── checktestroot.cmd
├── chksource.cmd
├── chksource.txt
├── cklang.pm
├── cksku.pm
├── cktarg.pm
├── cleanuppreprocessedmanifest.pl
├── codes.txt
├── coffbase.txt
├── combinedistributedbinplacelogs.pl
├── comlib.pm
├── compress-sxs.cmd
├── copyddkfiles.cmd
├── copylang.pl
├── createcat.cmd
├── delsip.ini
├── deltacat.cmd
├── determinechanges.pl
├── dfsmap.pm
├── directmt.gml
├── directmt7.gml
├── driver.pvk
├── driver.spc
├── drvcabgen.cmd
├── edit_public.cmd
├── errmsg.cmd
├── executecmd.cmd
├── genbasemac.pl
├── genbldno.pl
├── gencab.cmd
├── get_change_num.cmd
├── getparams.pm
├── hackmap.cmd
├── hashrep.vbs
├── i386mk.inc
├── ia64mk.inc
├── infsign.cmd
├── intblds10.ini.cmd
├── intblds11.ini.cmd
├── intlbins.txt
├── intlbld.mak
├── intlbld.pl
├── intlbld.txt
├── intlmap.pl
├── intlsdop.cmd
├── intlsrc.txt
├── intltime.cmd
├── intlview.map
├── isintlbld.cmd
├── lab06_contact.txt
├── locemvs.pl
├── lockproc.pm
├── logmsg.cmd
├── logmsg.pm
├── make_publish_spec.cmd
├── makefile.def
├── makefile.plt
├── makefile.sld
├── makelist.pl
├── managedkeyfile.pl
├── mergefiles.cmd
├── mergefiles.pl
├── movelatest.cmd
├── mppcmk.inc
├── ntenv.cmd
├── ntnewver.cmd
├── ntsign.cmd
├── ntuser.cmd
├── octobuild.cmd
├── parseargs.pm
├── parsetable.pm
├── populatefromvbl.pl
├── postbuild.cmd
├── prodskus.txt
├── projects.inc
├── publicchanges.txt
├── publicchanges.txt.1
├── publish.pl
├── quickindex.cmd
├── razzle.cmd
├── razzle.ico
├── realsgn.cmd
├── registermtscript.cmd
├── rel_con.cmd
├── resign.cmd
├── revert_public.cmd
├── revert_public_bin.cmd
├── scorch.pl
├── sdbackup.cmd
├── sdcomp.cmd
├── sdonline.cmd
├── sdout.cmd
├── sdrefresh.cmd
├── sdrestore.cmd
├── sdview.cmd
├── sdx.cmd
├── sdx.pl
├── sdx.pm
├── sendbuildstats.pl
├── sendbuildstatslab7.pl
├── sendmsg.pl
├── shfusion2.bat
├── sldcompare.pl
├── sldmagic.pl
├── sourceacl.txt
├── spfiles.txt
├── srcwatch.pl
├── submitnewpublicfiles.cmd
├── sxcopy.cmd
├── sxsvalidateappmanifest.cmd
├── symbad.txt
├── symbolswithtypes.txt
├── symcatupd.cmd
├── symdontship.txt
├── symsrv.cmd
├── syncbuild.cmd
├── synctree.pl
├── template.gml
├── testpca.cer
├── testroot.cer
├── tidy.bat
├── tidy.js
├── timebuild.pl
├── uniqfile.cmd
├── updcat.pm
├── updtnum.pl
├── verify.src
├── verifybuildmachine.cmd
├── waitproc.pm
├── webblade.pl
├── whats.cmd
├── whocheckedin.pl
├── wiexport.vbs
├── wiimport.vbs
├── wimakadmtcab.vbs
├── wimakcab.vbs
├── wimsmmerge.vbs
└── wistream.vbs
```
