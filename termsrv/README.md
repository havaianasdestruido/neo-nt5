# termsrv/

Terminal Services adds session management, remote protocol/graphics/transport, client and administrative APIs, licensing, printing/resource redirection and setup. It works with Win32 session code in [`windows/core`](windows.md), subsystem startup in [`base/subsys`](../../base/subsys), networking in [`net/`](net.md), and shell/logon in other trees. [`termsrv/dirs`](../../termsrv/dirs) documents its own build order, but **root `dirs` does not name `termsrv/`**. The [catalog](../catalog/termsrv.md) inventories all nested paths without claiming they are root-build reachable.

For the detailed component guide, see [agents/components/termsrv.md](../agents/components/termsrv.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
termsrv/
├── admtools/
│   ├── appcmpt/
│   │   ├── aciniupd/
│   │   │   ├── aciniupd.c
│   │   │   ├── aciniupd.h
│   │   │   ├── aciniupd.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── acregl/
│   │   │   ├── acregl.c
│   │   │   ├── acregl.rc
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── acsr/
│   │   │   ├── acsr.c
│   │   │   ├── acsr.rc
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── appnotes/
│   │   │   ├── appkb.doc
│   │   │   └── relnote.doc
│   │   ├── chs/
│   │   │   ├── chkroot.cmd
│   │   │   ├── cofc7usr.cmd
│   │   │   ├── cofc8ins.cmd
│   │   │   ├── cofc8usr.cmd
│   │   │   ├── coffice7.cmd
│   │   │   ├── coffice8.cmd
│   │   │   ├── com40usr.cmd
│   │   │   ├── diskpr20.cmd
│   │   │   ├── drwatson.cmd
│   │   │   ├── eudora4.cmd
│   │   │   ├── exl97usr.cmd
│   │   │   ├── makefile
│   │   │   ├── msexcl97.cmd
│   │   │   ├── msie30.cmd
│   │   │   ├── msie40.cmd
│   │   │   ├── msie4usr.cmd
│   │   │   ├── msproj95.cmd
│   │   │   ├── msproj98.cmd
│   │   │   ├── mssna30.cmd
│   │   │   ├── msvs6.cmd
│   │   │   ├── msword97.cmd
│   │   │   ├── netcom40.cmd
│   │   │   ├── netnav30.cmd
│   │   │   ├── odbc.cmd
│   │   │   ├── ofc43ins.cmd
│   │   │   ├── ofc43usr.cmd
│   │   │   ├── ofc95usr.cmd
│   │   │   ├── ofc97usr.cmd
│   │   │   ├── office43.cmd
│   │   │   ├── office95.cmd
│   │   │   ├── office97.cmd
│   │   │   ├── olk98usr.cmd
│   │   │   ├── outlk98.cmd
│   │   │   ├── pbld6usr.cmd
│   │   │   ├── pchtree6.cmd
│   │   │   ├── prj95usr.cmd
│   │   │   ├── prj98usr.cmd
│   │   │   ├── ptr6usr.cmd
│   │   │   ├── pwrbldr6.cmd
│   │   │   ├── setpaths.cmd
│   │   │   ├── sna40cli.cmd
│   │   │   ├── sna40srv.cmd
│   │   │   ├── sources
│   │   │   ├── ss97usr.cmd
│   │   │   ├── ss9usr.cmd
│   │   │   ├── ssuite9.cmd
│   │   │   ├── ssuite97.cmd
│   │   │   ├── ucoff7.cmd
│   │   │   ├── ucoff8.cmd
│   │   │   ├── ucom40.cmd
│   │   │   ├── uexcl97.cmd
│   │   │   ├── umsie40.cmd
│   │   │   ├── umsvs6.cmd
│   │   │   ├── unav30.cmd
│   │   │   ├── uoff43.cmd
│   │   │   ├── uoff95.cmd
│   │   │   ├── uoff97.cmd
│   │   │   ├── uoutlk98.cmd
│   │   │   ├── upchtre6.cmd
│   │   │   ├── uproj95.cmd
│   │   │   ├── uproj98.cmd
│   │   │   ├── usrlogon.cmd
│   │   │   ├── uss9.cmd
│   │   │   ├── uss97.cmd
│   │   │   ├── uwinmsg.cmd
│   │   │   ├── uword97.cmd
│   │   │   ├── visio5.cmd
│   │   │   ├── winmsg.cmd
│   │   │   ├── wmsgusr.cmd
│   │   │   └── wrd97usr.cmd
│   │   ├── cht/
│   │   │   ├── chkroot.cmd
│   │   │   ├── cofc7usr.cmd
│   │   │   ├── cofc8ins.cmd
│   │   │   ├── cofc8usr.cmd
│   │   │   ├── coffice7.cmd
│   │   │   ├── coffice8.cmd
│   │   │   ├── com40usr.cmd
│   │   │   ├── diskpr20.cmd
│   │   │   ├── drwatson.cmd
│   │   │   ├── eudora4.cmd
│   │   │   ├── exl97usr.cmd
│   │   │   ├── makefile
│   │   │   ├── msexcl97.cmd
│   │   │   ├── msie30.cmd
│   │   │   ├── msie40.cmd
│   │   │   ├── msie4usr.cmd
│   │   │   ├── msproj95.cmd
│   │   │   ├── msproj98.cmd
│   │   │   ├── mssna30.cmd
│   │   │   ├── msvs6.cmd
│   │   │   ├── msword97.cmd
│   │   │   ├── netcom40.cmd
│   │   │   ├── netnav30.cmd
│   │   │   ├── odbc.cmd
│   │   │   ├── ofc43ins.cmd
│   │   │   ├── ofc43usr.cmd
│   │   │   ├── ofc95usr.cmd
│   │   │   ├── ofc97usr.cmd
│   │   │   ├── office43.cmd
│   │   │   ├── office95.cmd
│   │   │   ├── office95.key
│   │   │   ├── office97.cmd
│   │   │   ├── olk98usr.cmd
│   │   │   ├── outlk98.cmd
│   │   │   ├── pbld6usr.cmd
│   │   │   ├── pchtree6.cmd
│   │   │   ├── prj95usr.cmd
│   │   │   ├── prj98usr.cmd
│   │   │   ├── ptr6usr.cmd
│   │   │   ├── pwrbldr6.cmd
│   │   │   ├── rootdrv2.cmd
│   │   │   ├── setpaths.cmd
│   │   │   ├── sna40cli.cmd
│   │   │   ├── sna40srv.cmd
│   │   │   ├── sources
│   │   │   ├── ss97usr.cmd
│   │   │   ├── ss9usr.cmd
│   │   │   ├── ssuite9.cmd
│   │   │   ├── ssuite97.cmd
│   │   │   ├── tsmkudir.cmd
│   │   │   ├── ucoff7.cmd
│   │   │   ├── ucoff8.cmd
│   │   │   ├── ucom40.cmd
│   │   │   ├── uexcl97.cmd
│   │   │   ├── umsie40.cmd
│   │   │   ├── umsvs6.cmd
│   │   │   ├── unav30.cmd
│   │   │   ├── uoff43.cmd
│   │   │   ├── uoff95.cmd
│   │   │   ├── uoff97.cmd
│   │   │   ├── uoutlk98.cmd
│   │   │   ├── upchtre6.cmd
│   │   │   ├── uproj95.cmd
│   │   │   ├── uproj98.cmd
│   │   │   ├── usrlogon.cmd
│   │   │   ├── uss9.cmd
│   │   │   ├── uss97.cmd
│   │   │   ├── uwinmsg.cmd
│   │   │   ├── uword97.cmd
│   │   │   ├── visio5.cmd
│   │   │   ├── winmsg.cmd
│   │   │   ├── wmsgusr.cmd
│   │   │   └── wrd97usr.cmd
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── install/
│   │   │   ├── template/
│   │   │   │   ├── coffice7.key
│   │   │   │   ├── coffice8.key
│   │   │   │   ├── eudora4.key
│   │   │   │   ├── msexcl97.key
│   │   │   │   ├── msie30.key
│   │   │   │   ├── msie40.key
│   │   │   │   ├── msie40s.key
│   │   │   │   ├── msproj95.key
│   │   │   │   ├── msproj98.key
│   │   │   │   ├── msvs6.key
│   │   │   │   ├── msword97.key
│   │   │   │   ├── netnav30.key
│   │   │   │   ├── odbc.key
│   │   │   │   ├── office95.key
│   │   │   │   ├── office97.key
│   │   │   │   ├── outlk98.key
│   │   │   │   └── pwrbldr6.key
│   │   │   ├── cofc8ins.cmd
│   │   │   ├── coffice7.cmd
│   │   │   ├── coffice8.cmd
│   │   │   ├── diskpr20.cmd
│   │   │   ├── drwatson.cmd
│   │   │   ├── drwatson.key
│   │   │   ├── eudora4.cmd
│   │   │   ├── fpage98.cmd
│   │   │   ├── lnote4u.cmd
│   │   │   ├── lnote4u.key
│   │   │   ├── msexcl97.cmd
│   │   │   ├── msie30.cmd
│   │   │   ├── msie40.cmd
│   │   │   ├── msproj95.cmd
│   │   │   ├── msproj98.cmd
│   │   │   ├── mssna30.cmd
│   │   │   ├── msvs6.cmd
│   │   │   ├── msword97.cmd
│   │   │   ├── netcom40.cmd
│   │   │   ├── netnav30.cmd
│   │   │   ├── odbc.cmd
│   │   │   ├── ofc43ins.cmd
│   │   │   ├── office43.cmd
│   │   │   ├── office43.key
│   │   │   ├── office95.cmd
│   │   │   ├── office97.cmd
│   │   │   ├── outlk98.cmd
│   │   │   ├── pchtree6.cmd
│   │   │   ├── pwrbldr6.cmd
│   │   │   ├── sna40cli.cmd
│   │   │   ├── sna40srv.cmd
│   │   │   ├── ssuite9.cmd
│   │   │   ├── ssuite9.key
│   │   │   ├── ssuite95.cmd
│   │   │   ├── ssuite95.key
│   │   │   ├── ssuite97.cmd
│   │   │   ├── ssuite97.key
│   │   │   ├── temp.txt
│   │   │   ├── tsallusr.exe
│   │   │   ├── tsallusr.txt
│   │   │   ├── visio5.cmd
│   │   │   └── winmsg.cmd
│   │   ├── jpn/
│   │   │   ├── atk11usr.cmd
│   │   │   ├── atk11usr.reg
│   │   │   ├── atk12usr.cmd
│   │   │   ├── atk12usr.reg
│   │   │   ├── atok11.cmd
│   │   │   ├── atok11.reg
│   │   │   ├── atok12.cmd
│   │   │   ├── atok12.reg
│   │   │   ├── chkroot.cmd
│   │   │   ├── cofc7usr.cmd
│   │   │   ├── cofc8ins.cmd
│   │   │   ├── cofc8usr.cmd
│   │   │   ├── coffice7.cmd
│   │   │   ├── coffice7.key
│   │   │   ├── coffice8.cmd
│   │   │   ├── coffice8.key
│   │   │   ├── com40usr.cmd
│   │   │   ├── diskpr20.cmd
│   │   │   ├── drwatson.cmd
│   │   │   ├── drwatson.key
│   │   │   ├── eudora4.cmd
│   │   │   ├── eudora4.key
│   │   │   ├── exl97usr.cmd
│   │   │   ├── ioffice8.cmd
│   │   │   ├── ioffice8.key
│   │   │   ├── ioffice8.reg
│   │   │   ├── itaro9.cmd
│   │   │   ├── itaro9.key
│   │   │   ├── itaro9.reg
│   │   │   ├── itr8usr.cmd
│   │   │   ├── itr8usr.reg
│   │   │   ├── itr9usr.cmd
│   │   │   ├── itr9usr.reg
│   │   │   ├── lotso.cmd
│   │   │   ├── lotso.key
│   │   │   ├── lotsousr.cmd
│   │   │   ├── makefile
│   │   │   ├── msexcl97.cmd
│   │   │   ├── msexcl97.key
│   │   │   ├── msie30.cmd
│   │   │   ├── msie30.key
│   │   │   ├── msie40.cmd
│   │   │   ├── msie40.key
│   │   │   ├── msie40s.key
│   │   │   ├── msie4usr.cmd
│   │   │   ├── msproj95.cmd
│   │   │   ├── msproj95.key
│   │   │   ├── msproj98.cmd
│   │   │   ├── msproj98.key
│   │   │   ├── mssna30.cmd
│   │   │   ├── msvs6.cmd
│   │   │   ├── msvs6.key
│   │   │   ├── msword97.cmd
│   │   │   ├── msword97.key
│   │   │   ├── msword98.cmd
│   │   │   ├── msword98.key
│   │   │   ├── netcom40.cmd
│   │   │   ├── netnav30.cmd
│   │   │   ├── netnav30.key
│   │   │   ├── odbc.cmd
│   │   │   ├── odbc.key
│   │   │   ├── ofc43ins.cmd
│   │   │   ├── ofc43usr.cmd
│   │   │   ├── ofc43usr.key
│   │   │   ├── ofc95usr.cmd
│   │   │   ├── ofc97usr.cmd
│   │   │   ├── office43.cmd
│   │   │   ├── office43.key
│   │   │   ├── office95.cmd
│   │   │   ├── office95.key
│   │   │   ├── office97.cmd
│   │   │   ├── office97.key
│   │   │   ├── olk98usr.cmd
│   │   │   ├── outlk98.cmd
│   │   │   ├── outlk98.key
│   │   │   ├── pbld6usr.cmd
│   │   │   ├── prj95usr.cmd
│   │   │   ├── prj95usr.key
│   │   │   ├── prj98usr.cmd
│   │   │   ├── ptr6usr.cmd
│   │   │   ├── pwrbldr6.cmd
│   │   │   ├── pwrbldr6.key
│   │   │   ├── setpaths.cmd
│   │   │   ├── sna40cli.cmd
│   │   │   ├── sna40srv.cmd
│   │   │   ├── sources
│   │   │   ├── ssuite9.key
│   │   │   ├── ssuite97.key
│   │   │   ├── uatk11.cmd
│   │   │   ├── uatk12.cmd
│   │   │   ├── ucoff7.cmd
│   │   │   ├── ucoff8.cmd
│   │   │   ├── ucom40.cmd
│   │   │   ├── uexcl97.cmd
│   │   │   ├── uioff8.cmd
│   │   │   ├── uitr9.cmd
│   │   │   ├── ulotso.cmd
│   │   │   ├── umsie40.cmd
│   │   │   ├── umsvs6.cmd
│   │   │   ├── unav30.cmd
│   │   │   ├── uoff43.cmd
│   │   │   ├── uoff95.cmd
│   │   │   ├── uoff97.cmd
│   │   │   ├── uoutlk98.cmd
│   │   │   ├── uproj95.cmd
│   │   │   ├── uproj98.cmd
│   │   │   ├── usrlogon.cmd
│   │   │   ├── uwinmsg.cmd
│   │   │   ├── uword97.cmd
│   │   │   ├── uword98.cmd
│   │   │   ├── uwxg.cmd
│   │   │   ├── visio5.cmd
│   │   │   ├── winmsg.cmd
│   │   │   ├── wmsgusr.cmd
│   │   │   ├── wrd97usr.cmd
│   │   │   ├── wrd98usr.cmd
│   │   │   ├── wxg.cmd
│   │   │   ├── wxgusr.cmd
│   │   │   └── wxgusr.key
│   │   ├── kor/
│   │   │   ├── chkroot.cmd
│   │   │   ├── cofc7usr.cmd
│   │   │   ├── cofc8ins.cmd
│   │   │   ├── cofc8usr.cmd
│   │   │   ├── coffice7.cmd
│   │   │   ├── coffice8.cmd
│   │   │   ├── com40usr.cmd
│   │   │   ├── diskpr20.cmd
│   │   │   ├── drwatson.cmd
│   │   │   ├── eudora4.cmd
│   │   │   ├── exl97usr.cmd
│   │   │   ├── hwp97usr.cmd
│   │   │   ├── hwpw97.cmd
│   │   │   ├── hwpw97.key
│   │   │   ├── makefile
│   │   │   ├── msexcl97.cmd
│   │   │   ├── msie30.cmd
│   │   │   ├── msie40.cmd
│   │   │   ├── msie4usr.cmd
│   │   │   ├── msproj95.cmd
│   │   │   ├── msproj98.cmd
│   │   │   ├── mssna30.cmd
│   │   │   ├── msvs6.cmd
│   │   │   ├── msword97.cmd
│   │   │   ├── netcom40.cmd
│   │   │   ├── netnav30.cmd
│   │   │   ├── odbc.cmd
│   │   │   ├── ofc43ins.cmd
│   │   │   ├── ofc43usr.cmd
│   │   │   ├── ofc95usr.cmd
│   │   │   ├── ofc97usr.cmd
│   │   │   ├── office43.cmd
│   │   │   ├── office95.cmd
│   │   │   ├── office97.cmd
│   │   │   ├── olk98usr.cmd
│   │   │   ├── outlk98.cmd
│   │   │   ├── pbld6usr.cmd
│   │   │   ├── pchtree6.cmd
│   │   │   ├── prj95usr.cmd
│   │   │   ├── prj98usr.cmd
│   │   │   ├── ptr6usr.cmd
│   │   │   ├── pwrbldr6.cmd
│   │   │   ├── setpaths.cmd
│   │   │   ├── sna40cli.cmd
│   │   │   ├── sna40srv.cmd
│   │   │   ├── sources
│   │   │   ├── ss97usr.cmd
│   │   │   ├── ss9usr.cmd
│   │   │   ├── ssuite9.cmd
│   │   │   ├── ssuite97.cmd
│   │   │   ├── ucoff7.cmd
│   │   │   ├── ucoff8.cmd
│   │   │   ├── ucom40.cmd
│   │   │   ├── uexcl97.cmd
│   │   │   ├── uhwpw97.cmd
│   │   │   ├── uhwpw97.key
│   │   │   ├── umsie40.cmd
│   │   │   ├── umsvs6.cmd
│   │   │   ├── unav30.cmd
│   │   │   ├── uoff43.cmd
│   │   │   ├── uoff95.cmd
│   │   │   ├── uoff97.cmd
│   │   │   ├── uoutlk98.cmd
│   │   │   ├── upchtre6.cmd
│   │   │   ├── uproj95.cmd
│   │   │   ├── uproj98.cmd
│   │   │   ├── usrlogon.cmd
│   │   │   ├── uss9.cmd
│   │   │   ├── uss97.cmd
│   │   │   ├── uwinmsg.cmd
│   │   │   ├── uword97.cmd
│   │   │   ├── visio5.cmd
│   │   │   ├── winmsg.cmd
│   │   │   ├── wmsgusr.cmd
│   │   │   └── wrd97usr.cmd
│   │   ├── logon/
│   │   │   ├── template/
│   │   │   │   ├── cofc7usr.cmd
│   │   │   │   ├── cofc8usr.cmd
│   │   │   │   ├── com40usr.cmd
│   │   │   │   ├── exl97usr.cmd
│   │   │   │   ├── ofc43usr.cmd
│   │   │   │   ├── ofc43usr.key
│   │   │   │   ├── ofc95usr.cmd
│   │   │   │   ├── ofc97usr.cmd
│   │   │   │   ├── olk98usr.cmd
│   │   │   │   ├── pbld6usr.cmd
│   │   │   │   ├── prj95usr.key
│   │   │   │   ├── prj98usr.cmd
│   │   │   │   └── wrd97usr.cmd
│   │   │   ├── eud4usr.cmd
│   │   │   ├── msie4usr.cmd
│   │   │   ├── nav30usr.cmd
│   │   │   ├── prj95usr.cmd
│   │   │   ├── ptr6usr.cmd
│   │   │   ├── ss95usr.cmd
│   │   │   ├── ss97usr.cmd
│   │   │   ├── ss9usr.cmd
│   │   │   ├── tsmkudir.cmd
│   │   │   ├── tsmkufil.cmd
│   │   │   └── wmsgusr.cmd
│   │   ├── uninst/
│   │   │   ├── ucoff7.cmd
│   │   │   ├── ucoff8.cmd
│   │   │   ├── ucom40.cmd
│   │   │   ├── uexcl97.cmd
│   │   │   ├── ufpg98.cmd
│   │   │   ├── umsie40.cmd
│   │   │   ├── umsvs6.cmd
│   │   │   ├── unav30.cmd
│   │   │   ├── uoff43.cmd
│   │   │   ├── uoff95.cmd
│   │   │   ├── uoff97.cmd
│   │   │   ├── uoutlk98.cmd
│   │   │   ├── upbld6.cmd
│   │   │   ├── upchtre6.cmd
│   │   │   ├── uproj95.cmd
│   │   │   ├── uproj98.cmd
│   │   │   ├── uss9.cmd
│   │   │   ├── uss95.cmd
│   │   │   ├── uss97.cmd
│   │   │   ├── uwinmsg.cmd
│   │   │   └── uword97.cmd
│   │   ├── chkroot.cmd
│   │   ├── dirs
│   │   ├── end.cmd
│   │   ├── makefile.inc
│   │   ├── notssid.inf
│   │   ├── rootdrv.cmd
│   │   ├── setpaths.cmd
│   │   └── usrlogon.cmd
│   ├── appsec/
│   │   ├── appsec/
│   │   │   ├── adddlg.cpp
│   │   │   ├── adddlg.h
│   │   │   ├── appsec.aps
│   │   │   ├── appsec.cnt
│   │   │   ├── appsec.cpp
│   │   │   ├── appsec.def
│   │   │   ├── appsec.doc
│   │   │   ├── appsec.h
│   │   │   ├── appsec.hlp
│   │   │   ├── appsec.hpj
│   │   │   ├── appsec.ico
│   │   │   ├── appsec.prf
│   │   │   ├── appsec.rc
│   │   │   ├── appsec.rtf
│   │   │   ├── bitmap1.bmp
│   │   │   ├── commdlg.cpp
│   │   │   ├── icon1.ico
│   │   │   ├── listctrl.cpp
│   │   │   ├── listctrl.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── makehelp.bat
│   │   │   ├── newlistctrl.tmp
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   ├── resrc1.h
│   │   │   ├── resrc1.hm
│   │   │   └── sources
│   │   ├── dll/
│   │   │   ├── appsecdll.c
│   │   │   ├── appsecdll.def
│   │   │   ├── appsecdll.h
│   │   │   ├── appsecdll.rc
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   └── sources
│   │   ├── docs/
│   │   │   ├── appsec.doc
│   │   │   └── appsectp.doc
│   │   ├── setup/
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── setup.c
│   │   │   ├── setup.h
│   │   │   ├── setup.rc
│   │   │   └── sources
│   │   ├── dirs
│   │   └── readme
│   ├── arevfix/
│   │   ├── arev.wri
│   │   ├── arevfix.asm
│   │   ├── arevfix.lnk
│   │   ├── makefile
│   │   └── translation_required
│   ├── c2config/
│   │   ├── c2acls/
│   │   │   ├── aclfuncs.c
│   │   │   ├── c2aclres.h
│   │   │   ├── c2acls.def
│   │   │   ├── c2acls.h
│   │   │   ├── c2acls.rc
│   │   │   ├── c2ntfacl.c
│   │   │   ├── c2regacl.c
│   │   │   ├── dllinit.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── c2config/
│   │   │   ├── aboutbox.h
│   │   │   ├── c2cfg40.bmp
│   │   │   ├── c2config.bmp
│   │   │   ├── c2config.c
│   │   │   ├── c2config.dlg
│   │   │   ├── c2config.h
│   │   │   ├── c2config.ico
│   │   │   ├── c2config.rc
│   │   │   ├── c2secure.bmp
│   │   │   ├── check.bmp
│   │   │   ├── listwnd.c
│   │   │   ├── listwnd.h
│   │   │   ├── mainwnd.c
│   │   │   ├── mainwnd.h
│   │   │   ├── makefile
│   │   │   ├── notsecur.bmp
│   │   │   ├── nsecmask.bmp
│   │   │   ├── rebootex.c
│   │   │   ├── rebootex.h
│   │   │   ├── rebootex.ico
│   │   │   ├── resource.h
│   │   │   ├── secmask.bmp
│   │   │   ├── secure.bmp
│   │   │   ├── sources
│   │   │   ├── splash.c
│   │   │   ├── splash.h
│   │   │   ├── titlewnd.c
│   │   │   ├── titlewnd.h
│   │   │   ├── unkmask.bmp
│   │   │   ├── unknown.bmp
│   │   │   ├── unmask.bmp
│   │   │   ├── verify.c
│   │   │   └── x.bmp
│   │   ├── c2funcs/
│   │   │   ├── allocdrv.c
│   │   │   ├── audtfail.c
│   │   │   ├── c2funcres.h
│   │   │   ├── c2funcs.def
│   │   │   ├── c2funcs.dlg
│   │   │   ├── c2funcs.h
│   │   │   ├── c2funcs.rc
│   │   │   ├── c2funres.h
│   │   │   ├── dllinit.c
│   │   │   ├── drvsnprt.c
│   │   │   ├── fschecks.c
│   │   │   ├── generic.c
│   │   │   ├── guestact.c
│   │   │   ├── lastuser.c
│   │   │   ├── logonmsg.c
│   │   │   ├── makefile
│   │   │   ├── networks.c
│   │   │   ├── os2ss.c
│   │   │   ├── oschecks.c
│   │   │   ├── other.c
│   │   │   ├── password.c
│   │   │   ├── posix.c
│   │   │   ├── seclog.c
│   │   │   ├── shutdown.c
│   │   │   └── sources
│   │   ├── common/
│   │   │   ├── c2utils.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── strings.c
│   │   ├── help/
│   │   │   ├── c2acls.rtf
│   │   │   ├── c2config.hlp
│   │   │   ├── c2config.hpj
│   │   │   ├── c2funcs.rtf
│   │   │   ├── makefile
│   │   │   ├── overview.rtf
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── c2dll.h
│   │   │   ├── c2dll.txt
│   │   │   ├── c2inc.h
│   │   │   ├── c2utils.h
│   │   │   ├── helpctx.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── strings.h
│   │   ├── inf/
│   │   │   ├── high/
│   │   │   │   ├── c2config.inf
│   │   │   │   ├── c2ntfacl.inf
│   │   │   │   └── c2regacl.inf
│   │   │   ├── low/
│   │   │   │   ├── c2config.inf
│   │   │   │   ├── c2ntfacl.inf
│   │   │   │   └── c2regacl.inf
│   │   │   ├── med/
│   │   │   │   ├── c2config.inf
│   │   │   │   ├── c2ntfacl.inf
│   │   │   │   └── c2regacl.inf
│   │   │   ├── c2config.inf
│   │   │   ├── makefil0
│   │   │   ├── makefile
│   │   │   └── sectool.cmd
│   │   ├── c2funcs.rtf
│   │   └── dirs
│   ├── change/
│   │   ├── change.c
│   │   ├── change.h
│   │   ├── change.rc
│   │   ├── makefile
│   │   └── sources
│   ├── chglogon/
│   │   ├── chglogon.c
│   │   ├── chglogon.h
│   │   ├── chglogon.rc
│   │   ├── makefile
│   │   └── sources
│   ├── chgport/
│   │   ├── chgport.c
│   │   ├── chgport.h
│   │   ├── chgport.rc
│   │   ├── makefile
│   │   └── sources
│   ├── chgusr/
│   │   ├── chgusr.c
│   │   ├── chgusr.h
│   │   ├── chgusr.rc
│   │   ├── makefile
│   │   ├── precomp.h
│   │   └── sources
│   ├── cnvrtuc/
│   │   ├── cmdline.c
│   │   ├── cnvrtuc.c
│   │   ├── cnvrtuc.rc
│   │   ├── makefile
│   │   ├── resource.h
│   │   └── sources
│   ├── connect/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tscon.c
│   │   ├── tscon.h
│   │   └── tscon.rc
│   ├── cprofile/
│   │   ├── cprofile.c
│   │   ├── cprofile.h
│   │   ├── cprofile.rc
│   │   ├── file.c
│   │   ├── makefile
│   │   ├── precomp.h
│   │   ├── sources
│   │   └── translation_required
│   ├── dbgtrace/
│   │   ├── dbgtrace.c
│   │   ├── dbgtrace.h
│   │   ├── dbgtrace.rc
│   │   ├── makefile
│   │   └── sources
│   ├── disconn/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tsdiscon.c
│   │   ├── tsdiscon.h
│   │   └── tsdiscon.rc
│   ├── doskbd/
│   │   ├── doskbd.c
│   │   ├── doskbd.wri
│   │   ├── makefile
│   │   ├── options.c
│   │   ├── options.h
│   │   └── translation_required
│   ├── flattemp/
│   │   ├── flattemp.c
│   │   ├── flattemp.h
│   │   ├── flattemp.rc
│   │   ├── makefile
│   │   └── sources
│   ├── inc/
│   │   ├── ansiuni.h
│   │   ├── expand.h
│   │   ├── printfoa.h
│   │   └── utilsub.h
│   ├── logoff/
│   │   ├── logoff.c
│   │   ├── logoff.h
│   │   ├── logoff.rc
│   │   ├── makefile
│   │   └── sources
│   ├── migrate/
│   │   ├── makefile
│   │   ├── migrate.c
│   │   ├── migrate.h
│   │   ├── migrate.rc
│   │   └── sources
│   ├── msg/
│   │   ├── makefile
│   │   ├── msg.c
│   │   ├── msg.h
│   │   ├── msg.rc
│   │   └── sources
│   ├── ndspsvr/
│   │   ├── makefile
│   │   ├── ndspsvr.c
│   │   ├── ndspsvr.h
│   │   ├── ndspsvr.rc
│   │   └── sources
│   ├── peruser/
│   │   ├── makefile
│   │   ├── peruser.c
│   │   ├── peruser.h
│   │   ├── peruser.rc
│   │   └── sources
│   ├── qappsrv/
│   │   ├── makefile
│   │   ├── mslan.c
│   │   ├── nenum.c
│   │   ├── nwlan.c
│   │   ├── qappsrv.c
│   │   ├── qappsrv.h
│   │   ├── qappsrv.rc
│   │   ├── sources
│   │   └── tree.c
│   ├── qobject/
│   │   ├── dosdev.c
│   │   ├── makefile
│   │   ├── qobject.c
│   │   ├── qobject.h
│   │   ├── qobject.rc
│   │   └── sources
│   ├── qprocess/
│   │   ├── makefile
│   │   ├── qprocess.c
│   │   ├── qprocess.h
│   │   ├── qprocess.rc
│   │   ├── sources
│   │   └── translation_required
│   ├── query/
│   │   ├── makefile
│   │   ├── query.c
│   │   ├── query.h
│   │   ├── query.rc
│   │   └── sources
│   ├── quser/
│   │   ├── makefile
│   │   ├── quser.c
│   │   ├── quser.h
│   │   ├── quser.rc
│   │   └── sources
│   ├── qwinsta/
│   │   ├── makefile
│   │   ├── qwinsta.c
│   │   ├── qwinsta.h
│   │   ├── qwinsta.rc
│   │   └── sources
│   ├── regfix/
│   │   ├── makefile
│   │   ├── regfix.c
│   │   ├── regfix.h
│   │   ├── regfix.rc
│   │   ├── regfix.txt
│   │   └── sources
│   ├── register/
│   │   ├── makefile
│   │   ├── register.c
│   │   ├── register.h
│   │   ├── register.rc
│   │   └── sources
│   ├── remotepage/
│   │   ├── globgroup.ico
│   │   ├── globuser.ico
│   │   ├── locgroup.ico
│   │   ├── locuser.ico
│   │   ├── main.cpp
│   │   ├── makefile
│   │   ├── registry.cpp
│   │   ├── registry.h
│   │   ├── remote.ico
│   │   ├── remotepage.cpp
│   │   ├── remotepage.def
│   │   ├── remotepage.h
│   │   ├── remotepage.rc
│   │   ├── resource.h
│   │   ├── sources
│   │   └── unknown.ico
│   ├── reset/
│   │   ├── makefile
│   │   ├── reset.c
│   │   ├── reset.h
│   │   ├── reset.rc
│   │   └── sources
│   ├── rmvlnks/
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── rmvlnks.c
│   │   ├── rmvlnks.rc
│   │   └── sources
│   ├── rwinsta/
│   │   ├── makefile
│   │   ├── rwinsta.c
│   │   ├── rwinsta.h
│   │   ├── rwinsta.rc
│   │   └── sources
│   ├── shadow/
│   │   ├── makefile
│   │   ├── shadow.c
│   │   ├── shadow.h
│   │   ├── shadow.rc
│   │   └── sources
│   ├── shutdown/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tsshutdn.c
│   │   ├── tsshutdn.h
│   │   └── tsshutdn.rc
│   ├── tscc/
│   │   ├── cfgcomp/
│   │   │   ├── cfgbkend.cpp
│   │   │   ├── cfgbkend.def
│   │   │   ├── cfgbkend.idl
│   │   │   ├── cfgbkend.rc
│   │   │   ├── cfgcomp.cpp
│   │   │   ├── cfgcomp.h
│   │   │   ├── cfgcomp.rgs
│   │   │   ├── defines.h
│   │   │   ├── idldefs.h
│   │   │   ├── makefile
│   │   │   ├── makefile.dsp
│   │   │   ├── makefile.dsw
│   │   │   ├── ptrarray.cpp
│   │   │   ├── ptrarray.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── sdk/
│   │   │   ├── lib/
│   │   │   │   ├── lib.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── xss/
│   │   │   │   ├── lib/
│   │   │   │   │   ├── lib.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── srvsetex.idl
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── snapin/
│   │   │   ├── about.ico
│   │   │   ├── asyncdlg.cpp
│   │   │   ├── asyncdlg.h
│   │   │   ├── baspdlg.h
│   │   │   ├── baswdlg.h
│   │   │   ├── bullet.ico
│   │   │   ├── comp.cpp
│   │   │   ├── comp.h
│   │   │   ├── compdata.cpp
│   │   │   ├── compdata.h
│   │   │   ├── compdata.rgs
│   │   │   ├── conec.ico
│   │   │   ├── cpfiles.bat
│   │   │   ├── dataobj.cpp
│   │   │   ├── dataobj.h
│   │   │   ├── disconec.ico
│   │   │   ├── genlarg.bmp
│   │   │   ├── gensmall.bmp
│   │   │   ├── icon_genral.ico
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── resource.hm
│   │   │   ├── rnodes.cpp
│   │   │   ├── rnodes.h
│   │   │   ├── sdlgs.cpp
│   │   │   ├── sdlgs.h
│   │   │   ├── snodes.cpp
│   │   │   ├── snodes.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── tarray.cpp
│   │   │   ├── tarray.h
│   │   │   ├── terminal_srvr1.bmp
│   │   │   ├── terminal_srvr_hd.bmp
│   │   │   ├── todlg.cpp
│   │   │   ├── todlg.h
│   │   │   ├── tscc.clw
│   │   │   ├── tscc.cpp
│   │   │   ├── tscc.def
│   │   │   ├── tscc.dsp
│   │   │   ├── tscc.dsw
│   │   │   ├── tscc.hlp
│   │   │   ├── tscc.idl
│   │   │   ├── tscc.msc
│   │   │   ├── tscc.rc
│   │   │   ├── tsccps.def
│   │   │   ├── tsccps.mk
│   │   │   ├── tsprsht.cpp
│   │   │   ├── tsprsht.h
│   │   │   ├── tswiz.idl
│   │   │   ├── twiz.cpp
│   │   │   ├── twiz.h
│   │   │   └── warning.ico
│   │   └── dirs
│   ├── tskill/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tskill.c
│   │   ├── tskill.h
│   │   └── tskill.rc
│   ├── utildll/
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── utildll.c
│   │   ├── utildll.def
│   │   └── utildll.rc
│   ├── utilsub/
│   │   ├── desnote.txt
│   │   ├── expand.c
│   │   ├── helpers.c
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── parse.c
│   │   ├── parse_a.c
│   │   ├── printfoa.c
│   │   ├── procutil.c
│   │   ├── setargv.c
│   │   ├── setargv.h
│   │   ├── setargva.c
│   │   ├── setargva.h
│   │   ├── setargvw.c
│   │   ├── setargvw.h
│   │   ├── sources
│   │   ├── toolinit.c
│   │   ├── umatch.c
│   │   ├── utilsub.rc
│   │   ├── utilsubres.h
│   │   └── wstutil.c
│   ├── wfprof/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tsprof.c
│   │   ├── wfprof.c
│   │   ├── wfprof.h
│   │   └── wfprof.rc
│   ├── winutils/
│   │   ├── c2config/
│   │   │   ├── hlp/
│   │   │   │   └── usa/
│   │   │   │       ├── c2cfg.cnt
│   │   │   │       ├── c2cfg.hpj
│   │   │   │       └── c2cfg.rtf
│   │   │   ├── res/
│   │   │   │   ├── c2cfg.ico
│   │   │   │   ├── c2cfg.rc2
│   │   │   │   ├── security.ico
│   │   │   │   └── security.rc2
│   │   │   ├── c2cfg.cpp
│   │   │   ├── c2cfg.h
│   │   │   ├── c2cfg.rc
│   │   │   ├── c2cfgdlg.cpp
│   │   │   ├── c2cfgdlg.h
│   │   │   ├── makefile
│   │   │   ├── makehelp.bat
│   │   │   ├── resource.h
│   │   │   ├── security.cpp
│   │   │   ├── security.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── installr/
│   │   │   ├── res/
│   │   │   │   ├── installr.ico
│   │   │   │   └── installr.rc2
│   │   │   ├── installr.cpp
│   │   │   ├── installr.h
│   │   │   ├── installr.rc
│   │   │   ├── installrdlg.cpp
│   │   │   ├── installrdlg.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── tsadmin/
│   │   │   ├── hlp/
│   │   │   │   ├── usa/
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── winadmin.cnt
│   │   │   │   │   ├── winadmin.fts
│   │   │   │   │   ├── winadmin.hpj
│   │   │   │   │   ├── winadmin.rtf
│   │   │   │   │   ├── winadmn2.rtf
│   │   │   │   │   └── winadmn3.rtf
│   │   │   │   └── danger!.txt
│   │   │   ├── res/
│   │   │   │   ├── admindoc.ico
│   │   │   │   ├── anonymou.ico
│   │   │   │   ├── app.ico
│   │   │   │   ├── apps.ico
│   │   │   │   ├── appuser.ico
│   │   │   │   ├── appuser.icp
│   │   │   │   ├── appusers.bmp
│   │   │   │   ├── cdomain.ico
│   │   │   │   ├── checkmar.ico
│   │   │   │   ├── console.ico
│   │   │   │   ├── domain.ico
│   │   │   │   ├── domain_n.ico
│   │   │   │   ├── explicit.ico
│   │   │   │   ├── globalgr.ico
│   │   │   │   ├── ico00001.ico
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
│   │   │   │   ├── ico00013.ico
│   │   │   │   ├── ico00014.ico
│   │   │   │   ├── ico00015.ico
│   │   │   │   ├── ico00016.ico
│   │   │   │   ├── ico00017.ico
│   │   │   │   ├── ico00018.ico
│   │   │   │   ├── ico00019.ico
│   │   │   │   ├── icon1.ico
│   │   │   │   ├── key.ico
│   │   │   │   ├── net.ico
│   │   │   │   ├── people.ico
│   │   │   │   ├── qmark.ico
│   │   │   │   ├── question.ico
│   │   │   │   ├── redslash.ico
│   │   │   │   ├── server.ico
│   │   │   │   ├── server_n.ico
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── winadmin.ico
│   │   │   │   ├── winadmin.rc2
│   │   │   │   └── world.ico
│   │   │   ├── admindoc.cpp
│   │   │   ├── admindoc.h
│   │   │   ├── allsrvpg.cpp
│   │   │   ├── allsrvpg.h
│   │   │   ├── allsrvvw.cpp
│   │   │   ├── allsrvvw.h
│   │   │   ├── apppgs.cpp
│   │   │   ├── apppgs.h
│   │   │   ├── apptree.cpp
│   │   │   ├── apptree.h
│   │   │   ├── appview.cpp
│   │   │   ├── appview.h
│   │   │   ├── badsrvvw.cpp
│   │   │   ├── badsrvvw.h
│   │   │   ├── basetree.cpp
│   │   │   ├── basetree.h
│   │   │   ├── blankvw.cpp
│   │   │   ├── blankvw.h
│   │   │   ├── bussrvvw.cpp
│   │   │   ├── bussrvvw.h
│   │   │   ├── bwinsvw.cpp
│   │   │   ├── bwinsvw.h
│   │   │   ├── colsort.cpp
│   │   │   ├── dialogs.cpp
│   │   │   ├── dialogs.h
│   │   │   ├── domain.cpp
│   │   │   ├── domainpg.cpp
│   │   │   ├── domainpg.h
│   │   │   ├── domainvw.cpp
│   │   │   ├── domainvw.h
│   │   │   ├── led.cpp
│   │   │   ├── led.h
│   │   │   ├── listenvw.cpp
│   │   │   ├── listenvw.h
│   │   │   ├── ltpane.cpp
│   │   │   ├── ltpane.h
│   │   │   ├── mainfrm.cpp
│   │   │   ├── mainfrm.h
│   │   │   ├── makefile
│   │   │   ├── makehelp.bat
│   │   │   ├── msgview.cpp
│   │   │   ├── msgview.h
│   │   │   ├── procs.cpp
│   │   │   ├── procs.h
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── rtpane.cpp
│   │   │   ├── rtpane.h
│   │   │   ├── server.cpp
│   │   │   ├── servervw.cpp
│   │   │   ├── servervw.h
│   │   │   ├── servpgs.cpp
│   │   │   ├── servpgs.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── threads.cpp
│   │   │   ├── threads.h
│   │   │   ├── treeview.cpp
│   │   │   ├── treeview.h
│   │   │   ├── waextend.h
│   │   │   ├── winadmin.cpp
│   │   │   ├── winadmin.h
│   │   │   ├── winadmin.rc
│   │   │   ├── winspgs.cpp
│   │   │   ├── winspgs.h
│   │   │   ├── winsvw.cpp
│   │   │   └── winsvw.h
│   │   ├── tscfg/
│   │   │   ├── hlp/
│   │   │   │   ├── frn/
│   │   │   │   │   ├── common.rtf
│   │   │   │   │   ├── wincfg.cnt
│   │   │   │   │   ├── wincfg.fts
│   │   │   │   │   ├── wincfg.hpj
│   │   │   │   │   ├── wincfg.rtf
│   │   │   │   │   ├── wincfg2.rtf
│   │   │   │   │   └── wincfg3.rtf
│   │   │   │   ├── ger/
│   │   │   │   │   ├── wincfg.cnt
│   │   │   │   │   ├── wincfg.fts
│   │   │   │   │   ├── wincfg.hpj
│   │   │   │   │   ├── wincfg.rtf
│   │   │   │   │   ├── wincfg2.rtf
│   │   │   │   │   └── wincfg3.rtf
│   │   │   │   ├── spa/
│   │   │   │   │   ├── wincfg.cnt
│   │   │   │   │   ├── wincfg.fts
│   │   │   │   │   ├── wincfg.hpj
│   │   │   │   │   ├── wincfg.rtf
│   │   │   │   │   ├── wincfg2.rtf
│   │   │   │   │   └── wincfg3.rtf
│   │   │   │   ├── usa/
│   │   │   │   │   ├── tscfg.cnt
│   │   │   │   │   ├── tscfg.fts
│   │   │   │   │   ├── tscfg.hpj
│   │   │   │   │   ├── txcfg.fts
│   │   │   │   │   ├── wincfg.cnt
│   │   │   │   │   ├── wincfg.fts
│   │   │   │   │   ├── wincfg.hpj
│   │   │   │   │   ├── wincfg.rtf
│   │   │   │   │   ├── wincfg2.rtf
│   │   │   │   │   └── wincfg3.rtf
│   │   │   │   └── danger!.txt
│   │   │   ├── res/
│   │   │   │   ├── asyncdd.bmp
│   │   │   │   ├── asyncde.bmp
│   │   │   │   ├── asyncmd.bmp
│   │   │   │   ├── asyncme.bmp
│   │   │   │   ├── asyncmer.bmp
│   │   │   │   ├── consoled.bmp
│   │   │   │   ├── consolee.bmp
│   │   │   │   ├── images.bmp
│   │   │   │   ├── modemwiz.bmp
│   │   │   │   ├── modemwiz.ico
│   │   │   │   ├── nasid.bmp
│   │   │   │   ├── nasie.bmp
│   │   │   │   ├── networkd.bmp
│   │   │   │   ├── networke.bmp
│   │   │   │   ├── oemtdd.bmp
│   │   │   │   ├── oemtde.bmp
│   │   │   │   ├── wincfg.ico
│   │   │   │   └── wincfg.rc2
│   │   │   ├── anasidlg.cpp
│   │   │   ├── anasidlg.h
│   │   │   ├── appsvdoc.cpp
│   │   │   ├── appsvdoc.h
│   │   │   ├── appsvvw.cpp
│   │   │   ├── appsvvw.h
│   │   │   ├── atdlg.cpp
│   │   │   ├── atdlg.h
│   │   │   ├── basedlg.cpp
│   │   │   ├── basedlg.h
│   │   │   ├── basedrpe.cpp
│   │   │   ├── basedrpe.h
│   │   │   ├── basedrpl.cpp
│   │   │   ├── basedrpl.h
│   │   │   ├── common.c
│   │   │   ├── common.h
│   │   │   ├── common.rc
│   │   │   ├── common1.c
│   │   │   ├── defines.h
│   │   │   ├── dialogs.cpp
│   │   │   ├── dialogs.h
│   │   │   ├── ewsdlg.cpp
│   │   │   ├── ewsdlg.h
│   │   │   ├── helpers.cpp
│   │   │   ├── helpers.h
│   │   │   ├── led.cpp
│   │   │   ├── led.h
│   │   │   ├── mainfrm.cpp
│   │   │   ├── mainfrm.h
│   │   │   ├── makefile
│   │   │   ├── optdlg.cpp
│   │   │   ├── optdlg.h
│   │   │   ├── rescom.h
│   │   │   ├── resource.h
│   │   │   ├── rowview.cpp
│   │   │   ├── rowview.h
│   │   │   ├── security.c
│   │   │   ├── security.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── threads.cpp
│   │   │   ├── threads.h
│   │   │   ├── tscfgext.h
│   │   │   ├── wincfg.clw
│   │   │   ├── wincfg.cpp
│   │   │   ├── wincfg.h
│   │   │   └── wincfg.rc
│   │   ├── dirs
│   │   └── makefil0
│   └── dirs
├── apisub/
│   ├── apisub.c
│   ├── makefile
│   └── sources
├── cdmodem/
│   ├── inc/
│   │   ├── cdmodem.h
│   │   ├── device.h
│   │   ├── eventlog.h
│   │   ├── isdn.h
│   │   ├── media.h
│   │   ├── mprlog.h
│   │   ├── rasapip.h
│   │   ├── rasfile.h
│   │   ├── rasman.h
│   │   ├── rasmxs.h
│   │   ├── rasndis.h
│   │   ├── rastapi.h
│   │   ├── reghelp.h
│   │   ├── serial.h
│   │   └── wanioctl.h
│   ├── rastapi/
│   │   ├── diag.c
│   │   ├── init.c
│   │   ├── makefile
│   │   ├── rastapi.c
│   │   └── sources
│   ├── src/
│   │   ├── cdmodem.c
│   │   ├── cdmodem.def
│   │   ├── cdmodem.rc
│   │   ├── makefile
│   │   ├── modem.c
│   │   └── sources
│   └── dirs
├── clcreator/
│   ├── jpn/
│   │   ├── makefile
│   │   └── sources
│   ├── putingrp/
│   │   ├── makefile
│   │   ├── putingrp.c
│   │   ├── putingrp.h
│   │   ├── putingrp.ico
│   │   ├── putingrp.rc
│   │   └── sources
│   ├── usa/
│   │   ├── makefile
│   │   └── sources
│   ├── clcreate.c
│   ├── confsett.c
│   ├── copyfile.c
│   ├── copyflop.c
│   ├── dirbrows.c
│   ├── dirs
│   ├── dirutils.c
│   ├── exitmess.c
│   ├── files.txt
│   ├── findclnt.c
│   ├── fmifs.h
│   ├── fmt_disk.c
│   ├── info.ico
│   ├── mainwnd.c
│   ├── makeflop.c
│   ├── ncadmin.hlp
│   ├── ncadmin.ico
│   ├── netutils.c
│   ├── otnboot.dlg
│   ├── otnboot.h
│   ├── otnboot.rc
│   ├── otnboot.res
│   ├── otnbtdlg.h
│   ├── otnbtstr.h
│   ├── readme.txt
│   ├── servconn.c
│   ├── setup.bat
│   ├── sharenet.c
│   ├── sharpath.c
│   ├── sources.inc
│   ├── strings.c
│   ├── strutils.c
│   ├── swconfig.c
│   ├── targetws.c
│   ├── techdesn.doc
│   └── winutils.c
├── common/
│   ├── inc/
│   │   └── serverenum.h
│   ├── license/
│   │   ├── common/
│   │   │   ├── certlib/
│   │   │   │   ├── asn1/
│   │   │   │   │   ├── win16/
│   │   │   │   │   │   ├── asn1.crf
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win32/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wince/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── asn1.inc
│   │   │   │   │   ├── asncnstr.cpp
│   │   │   │   │   ├── asnobjct.cpp
│   │   │   │   │   ├── asnof.cpp
│   │   │   │   │   ├── asnprimt.cpp
│   │   │   │   │   ├── asntext.cpp
│   │   │   │   │   ├── asnutils.cpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── msasnlib.cpp
│   │   │   │   │   └── text.h
│   │   │   │   ├── include/
│   │   │   │   │   ├── asncnstr.h
│   │   │   │   │   ├── asnobjct.h
│   │   │   │   │   ├── asnof.h
│   │   │   │   │   ├── asnprimt.h
│   │   │   │   │   ├── asnpriv.h
│   │   │   │   │   ├── asntext.h
│   │   │   │   │   └── msasnlib.h
│   │   │   │   ├── licecert/
│   │   │   │   │   ├── win16/
│   │   │   │   │   │   ├── licecert.crf
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win32/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win32dll/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── wince/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── certcate.cpp
│   │   │   │   │   ├── certcate.h
│   │   │   │   │   ├── crtstore.cpp
│   │   │   │   │   ├── crtstore.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── licecert.cpp
│   │   │   │   │   ├── licecert.inc
│   │   │   │   │   ├── names.cpp
│   │   │   │   │   ├── names.h
│   │   │   │   │   ├── ostring.cpp
│   │   │   │   │   ├── ostring.h
│   │   │   │   │   ├── pkcs_1.cpp
│   │   │   │   │   ├── pkcs_1.h
│   │   │   │   │   ├── pkcs_err.cpp
│   │   │   │   │   ├── pkcs_err.h
│   │   │   │   │   ├── utility.cpp
│   │   │   │   │   ├── utility.h
│   │   │   │   │   ├── x509.cpp
│   │   │   │   │   └── x509.h
│   │   │   │   └── dirs
│   │   │   ├── certutil/
│   │   │   │   ├── decode.cpp
│   │   │   │   ├── ext.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── verify.cpp
│   │   │   ├── cryptkey/
│   │   │   │   ├── win16/
│   │   │   │   │   ├── cryptlib.crf
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win32/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── wince/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── base64.cpp
│   │   │   │   ├── cryptkey.c
│   │   │   │   ├── cryptkey.inc
│   │   │   │   ├── dirs
│   │   │   │   ├── rng.c
│   │   │   │   └── ubase64.cpp
│   │   │   ├── licdebug/
│   │   │   │   ├── win16/
│   │   │   │   │   ├── debuglib.crf
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win32/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── wince/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── debuglib.inc
│   │   │   │   ├── dirs
│   │   │   │   └── licdbg.c
│   │   │   └── dirs
│   │   ├── hclient/
│   │   │   ├── liclient/
│   │   │   │   ├── win16/
│   │   │   │   │   ├── liclient.crf
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win32/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── wince/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── cliprot.c
│   │   │   │   ├── dirs
│   │   │   │   ├── hccontxt.c
│   │   │   │   ├── hcpack.c
│   │   │   │   └── liclient.inc
│   │   │   ├── lstore/
│   │   │   │   ├── win16/
│   │   │   │   │   ├── licstore.crf
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win32/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── wince/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── lstore.inc
│   │   │   │   └── store.c
│   │   │   └── dirs
│   │   ├── inc/
│   │   │   ├── base64.h
│   │   │   ├── buffers.h
│   │   │   ├── certutil.h
│   │   │   ├── cliprot.h
│   │   │   ├── cryptkey.h
│   │   │   ├── dynarray.h
│   │   │   ├── hccontxt.h
│   │   │   ├── hcpack.h
│   │   │   ├── hslice.h
│   │   │   ├── hydrakey.h
│   │   │   ├── licdbg.h
│   │   │   ├── licecert.h
│   │   │   ├── licekpak.h
│   │   │   ├── licprot.h
│   │   │   ├── lscsp.h
│   │   │   ├── memcheck.h
│   │   │   ├── rng.h
│   │   │   ├── store.h
│   │   │   ├── tlsapi.h
│   │   │   ├── tlsdef.h
│   │   │   ├── tlspol.h
│   │   │   └── wincelic.h
│   │   ├── tests/
│   │   │   └── crtchain/
│   │   │       └── win32/
│   │   │           ├── makefile
│   │   │           └── sources
│   │   └── dirs
│   ├── trace/
│   │   ├── ezippy/
│   │   │   ├── ezippy.cpp
│   │   │   ├── ezippy.h
│   │   │   ├── ezippy.rc
│   │   │   ├── mainframe.ico
│   │   │   ├── makefile
│   │   │   ├── modaldialog.cpp
│   │   │   ├── modaldialog.h
│   │   │   ├── optionsdialog.cpp
│   │   │   ├── optionsdialog.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── tracemanager.cpp
│   │   │   ├── tracemanager.h
│   │   │   ├── zippywindow.cpp
│   │   │   └── zippywindow.h
│   │   ├── win32_ansi/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── trc.def
│   │   ├── win32_dll/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── tsctrc.prf
│   │   ├── win32_unicode/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── trc.def
│   │   ├── win32_uwrap/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── trc.def
│   │   ├── wince/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── adcg.h
│   │   ├── atrcapi.c
│   │   ├── atrcdata.c
│   │   ├── atrcint.c
│   │   ├── dirs
│   │   ├── ntrcdata.c
│   │   ├── ntrcint.c
│   │   ├── ntrcint.h
│   │   ├── trc.def
│   │   ├── trc.inc
│   │   ├── wtrc.rc
│   │   ├── wtrcapi.c
│   │   ├── wtrcdata.c
│   │   ├── wtrcint.c
│   │   ├── wtrcrc.h
│   │   └── ztrcdata.c
│   ├── tssec/
│   │   ├── win16/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── tssec.crf
│   │   ├── win32/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── wince/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── clicert.c
│   │   ├── dirs
│   │   ├── encrypt.c
│   │   ├── fencrypt.c
│   │   ├── genrand.c
│   │   ├── global.h
│   │   ├── glodata.c
│   │   ├── hydrakey.h
│   │   ├── local.c
│   │   ├── rng.c
│   │   ├── rng.h
│   │   ├── seccom.h
│   │   ├── secdbg.h
│   │   ├── sesskey.c
│   │   └── tssec.inc
│   ├── common.inc
│   ├── dirs
│   ├── newcommon.inc
│   ├── win32com.inc
│   └── wincecom.inc
├── dload/
│   ├── makefile
│   ├── regapi.c
│   ├── sources
│   ├── termsrvpch.h
│   ├── utildll.c
│   ├── winsta.c
│   └── wtsapi32.c
├── drivers/
│   ├── ctxdd/
│   │   ├── makefile
│   │   ├── muio.c
│   │   └── sources
│   ├── inc/
│   │   └── sdapi.h
│   ├── td/
│   │   ├── common/
│   │   │   ├── buffer.c
│   │   │   ├── input.c
│   │   │   ├── makefile
│   │   │   ├── memory.c
│   │   │   ├── ntdd.c
│   │   │   ├── sources
│   │   │   ├── stack.c
│   │   │   └── tdapi.c
│   │   ├── inc/
│   │   │   └── td.h
│   │   ├── tdasync/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tdasync.c
│   │   │   ├── tdasync.h
│   │   │   ├── tdasync.rc
│   │   │   └── zwprotos.h
│   │   ├── tdicom/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tdilib.c
│   │   │   ├── tdtdi.c
│   │   │   └── tdtdi.h
│   │   ├── tdipx/
│   │   │   ├── ignore.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tdipx.c
│   │   │   ├── tdipx.h
│   │   │   ├── tdipx.rc
│   │   │   └── watchdog.c
│   │   ├── tdnetb/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tdnetb.c
│   │   │   ├── tdnetb.h
│   │   │   └── tdnetb.rc
│   │   ├── tdpipe/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tdpipe.c
│   │   │   ├── tdpipe.h
│   │   │   └── tdpipe.rc
│   │   ├── tdspx/
│   │   │   ├── makefile
│   │   │   ├── nwlana.c
│   │   │   ├── sources
│   │   │   ├── tdspx.c
│   │   │   ├── tdspx.h
│   │   │   └── tdspx.rc
│   │   ├── tdtcp/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tdtcp.c
│   │   │   ├── tdtcp.h
│   │   │   └── tdtcp.rc
│   │   └── dirs
│   ├── termdd/
│   │   ├── beep.c
│   │   ├── buffer.c
│   │   ├── channel.c
│   │   ├── connect.c
│   │   ├── dispatch.c
│   │   ├── icadata.c
│   │   ├── icadata.h
│   │   ├── icadd.def
│   │   ├── icadd.rc
│   │   ├── icap.h
│   │   ├── icaprocs.h
│   │   ├── init.c
│   │   ├── kbdmou.h
│   │   ├── keyboard.c
│   │   ├── khandle.c
│   │   ├── makefile
│   │   ├── misc.c
│   │   ├── mouse.c
│   │   ├── ntload.c
│   │   ├── precomp.h
│   │   ├── ptdrvcom.c
│   │   ├── ptdrvcom.h
│   │   ├── ptdrvkbd.c
│   │   ├── ptdrvmou.c
│   │   ├── ptdrvpnp.c
│   │   ├── ptdrvstr.c
│   │   ├── ptdrvstr.h
│   │   ├── sources
│   │   ├── stack.c
│   │   ├── timer.c
│   │   ├── trace.c
│   │   ├── video.c
│   │   ├── virtual.c
│   │   └── wmi.c
│   └── dirs
├── httpproxy/
│   ├── isapi/
│   │   ├── iis files/
│   │   │   ├── tsproxy/
│   │   │   │   └── connect.asp
│   │   │   ├── browser.htm
│   │   │   └── index.htm
│   │   ├── makefile
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── tsproxy.cpp
│   │   ├── tsproxy.def
│   │   ├── tsproxy.dsp
│   │   ├── tsproxy.dsw
│   │   ├── tsproxy.h
│   │   ├── tsproxyacl.cpp
│   │   └── tsproxyacl.h
│   └── contents.txt
├── icaapi/
│   ├── cd.c
│   ├── channel.c
│   ├── icaapi.c
│   ├── icaapi.def
│   ├── icaapi.rc
│   ├── icaapip.h
│   ├── icakey.c
│   ├── makefile
│   ├── memory.c
│   ├── precomp.h
│   ├── sources
│   └── stack.c
├── inc/
│   ├── acpudefs.h
│   ├── adcgbase.h
│   ├── adcgbtyp.h
│   ├── adcgcfnc.h
│   ├── adcgcnst.h
│   ├── adcgctyp.h
│   ├── adcgmcro.h
│   ├── adcgperf.h
│   ├── aducdefs.h
│   ├── at120ex.h
│   ├── at128.h
│   ├── atrcapi.h
│   ├── atrcint.h
│   ├── compress.h
│   ├── ddcgbtyp.h
│   ├── ddcgcfnc.h
│   ├── ddcgctyp.h
│   ├── ddcgmcro.h
│   ├── ddcgperf.h
│   ├── dtrcctl.h
│   ├── dtrcint.h
│   ├── license.h
│   ├── mcscommn.h
│   ├── mcsioctl.h
│   ├── mcskernl.h
│   ├── ndcgbtyp.h
│   ├── ndcgcfnc.h
│   ├── ndcgcnst.h
│   ├── ndcgctyp.h
│   ├── ndcgmcro.h
│   ├── ndcgperf.h
│   ├── nprfincl.h
│   ├── ntrcapi.h
│   ├── ntrcctl.h
│   ├── pclip.h
│   ├── platform.h
│   ├── rdpsndp.h
│   ├── tgcc.h
│   ├── tsgdiplusenums.h
│   ├── tsremdsk.h
│   ├── tsrvexp.h
│   ├── tssec.h
│   ├── tsutil.h
│   ├── tsutilnt.h
│   ├── wdcgbtyp.h
│   ├── wdcgcfnc.h
│   ├── wdcgcnst.h
│   ├── wdcgctyp.h
│   ├── wdcgmcro.h
│   ├── wdcgperf.h
│   ├── wtrcapi.h
│   ├── wtrcctl.h
│   └── wtrcint.h
├── license/
│   ├── clrhouse/
│   │   ├── keypklib/
│   │   │   ├── keypack.c
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   └── sources
│   │   ├── test/
│   │   │   ├── kpcode/
│   │   │   │   ├── kpcode.c
│   │   │   │   ├── kpcode.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── kpdisk/
│   │   │   │   ├── kpdisk.c
│   │   │   │   ├── kpdisk.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   └── dirs
│   ├── hserver/
│   │   ├── inc/
│   │   │   ├── licemem.h
│   │   │   ├── licemem.inc
│   │   │   ├── protect.h
│   │   │   └── sysapi.h
│   │   ├── licprot/
│   │   │   ├── decode.h
│   │   │   ├── hspack.c
│   │   │   ├── hspack.h
│   │   │   ├── licprot.c
│   │   │   ├── licprotp.h
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── timebomb.cpp
│   │   │   ├── verify.c
│   │   │   └── verify.h
│   │   ├── prottest/
│   │   │   ├── makefile
│   │   │   ├── prottest.c
│   │   │   ├── prottest.h
│   │   │   ├── prottest.rc
│   │   │   └── sources
│   │   ├── tests/
│   │   │   └── certreq/
│   │   │       ├── certreq.cpp
│   │   │       ├── certreq.rc
│   │   │       ├── makefile
│   │   │       └── sources
│   │   └── dirs
│   ├── licmgr/
│   │   ├── res/
│   │   │   ├── allsrvrs.ico
│   │   │   ├── folder.ico
│   │   │   ├── group.ico
│   │   │   ├── license.ico
│   │   │   ├── licmgr.ico
│   │   │   ├── licmgr.rc2
│   │   │   ├── licmgrdoc.ico
│   │   │   ├── licpack.ico
│   │   │   ├── licque.ico
│   │   │   ├── licreg.ico
│   │   │   ├── licsrur.ico
│   │   │   ├── licsrvr.ico
│   │   │   ├── licwp.ico
│   │   │   ├── mycomp.ico
│   │   │   ├── srch.ico
│   │   │   ├── toolbar.bmp
│   │   │   └── txtfile.ico
│   │   ├── addkp.cpp
│   │   ├── addkp.h
│   │   ├── addlic.cpp
│   │   ├── addlic.h
│   │   ├── cmdln.cpp
│   │   ├── cmdln.h
│   │   ├── cntdlg.cpp
│   │   ├── cntdlg.h
│   │   ├── custprop.cpp
│   │   ├── custprop.h
│   │   ├── defines.h
│   │   ├── kpprop.cpp
│   │   ├── kpprop.h
│   │   ├── licagrmt.cpp
│   │   ├── licagrmt.h
│   │   ├── licmgr.cpp
│   │   ├── licmgr.h
│   │   ├── licmgr.rc
│   │   ├── lsmgrdoc.cpp
│   │   ├── lsmgrdoc.h
│   │   ├── lsprop.cpp
│   │   ├── lsprop.h
│   │   ├── lsserver.cpp
│   │   ├── lsserver.h
│   │   ├── ltview.cpp
│   │   ├── ltview.h
│   │   ├── mainfrm.cpp
│   │   ├── mainfrm.h
│   │   ├── makefile
│   │   ├── readme.txt
│   │   ├── remlic.cpp
│   │   ├── remlic.h
│   │   ├── resource.h
│   │   ├── rtlist.cpp
│   │   ├── rtlist.h
│   │   ├── servprop.cpp
│   │   ├── servprop.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── templic.cpp
│   │   ├── templic.h
│   │   ├── tlshunt.cpp
│   │   ├── tlshunt.h
│   │   └── treenode.h
│   ├── lkplite/
│   │   ├── base24.cpp
│   │   ├── base24.h
│   │   ├── lkplite.cpp
│   │   ├── lkplite.h
│   │   ├── makefile
│   │   └── sources
│   ├── lrwizapi/
│   │   ├── res/
│   │   │   └── lrwizdll.rc2
│   │   ├── chltype.cpp
│   │   ├── chmolp.cpp
│   │   ├── chselect.cpp
│   │   ├── chstruct.h
│   │   ├── custcont.cpp
│   │   ├── def.h
│   │   ├── dlgproc.h
│   │   ├── getmode.cpp
│   │   ├── global.cpp
│   │   ├── global.h
│   │   ├── licreg.bmp
│   │   ├── licreghd.bmp
│   │   ├── lrwizapi.cpp
│   │   ├── lrwizapi.h
│   │   ├── lrwizdll.cpp
│   │   ├── lrwizdll.def
│   │   ├── lrwizdll.h
│   │   ├── lrwizdll.rc
│   │   ├── makefile
│   │   ├── oper.cpp
│   │   ├── pindlg.cpp
│   │   ├── pindlg.h
│   │   ├── precomp.h
│   │   ├── progress.cpp
│   │   ├── propdlgs.cpp
│   │   ├── propdlgs.h
│   │   ├── reg.bmp
│   │   ├── reghd.bmp
│   │   ├── resource.h
│   │   ├── retail.cpp
│   │   ├── sources
│   │   ├── telproc.cpp
│   │   ├── telrproc.cpp
│   │   ├── utils.cpp
│   │   ├── utils.h
│   │   ├── welcome.cpp
│   │   ├── wwwlkp.cpp
│   │   ├── wwwreg.cpp
│   │   └── wwwreg.h
│   ├── lsreport/
│   │   ├── lsrepdef.h
│   │   ├── lsreport.cpp
│   │   ├── lsreport.h
│   │   ├── lsreport.rc
│   │   ├── main.cpp
│   │   ├── makefile
│   │   └── sources
│   ├── pidapi/
│   │   ├── inc/
│   │   │   ├── digpid.h
│   │   │   └── shortsig.h
│   │   └── lib/
│   │       ├── alpha/
│   │       │   └── medsig.lib
│   │       ├── amd64/
│   │       │   └── medsig.lib
│   │       ├── axp64/
│   │       │   └── medsig.lib
│   │       ├── i386/
│   │       │   └── medsig.lib
│   │       └── ia64/
│   │           └── medsig.lib
│   ├── tlserver/
│   │   ├── common/
│   │   │   ├── common.cpp
│   │   │   ├── common.h
│   │   │   ├── dbgout.cpp
│   │   │   ├── dbgout.h
│   │   │   ├── makefile
│   │   │   ├── secstore.cpp
│   │   │   ├── secstore.h
│   │   │   ├── sources
│   │   │   ├── svcrole.cpp
│   │   │   └── svcrole.h
│   │   ├── debug/
│   │   │   ├── tsctst/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tsctst.cpp
│   │   │   │   ├── tsctst.rc
│   │   │   │   └── vermak.h
│   │   │   ├── tslicmode/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tslicmode.cpp
│   │   │   │   ├── tslicmode.rc
│   │   │   │   └── vermak.h
│   │   │   └── dirs
│   │   ├── esetup/
│   │   │   ├── makefile
│   │   │   ├── publish.cpp
│   │   │   └── sources
│   │   ├── include/
│   │   │   ├── esetup.h
│   │   │   ├── hpool.h
│   │   │   ├── locks.h
│   │   │   ├── lscommon.h
│   │   │   ├── tlsapip.h
│   │   │   ├── tlsassrt.h
│   │   │   ├── tlsstl.h
│   │   │   └── trust.h
│   │   ├── jetblue/
│   │   │   ├── jbbase.cpp
│   │   │   ├── jbdef.h
│   │   │   ├── jetblue.cpp
│   │   │   ├── jetblue.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── legacy/
│   │   │   ├── client/
│   │   │   │   ├── hydrals-c.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   └── lsclient.h
│   │   │   ├── lsclient/
│   │   │   │   ├── lsclient.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── marshal/
│   │   │   │   ├── makefile
│   │   │   │   ├── marshal.c
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── rpc/
│   │   │   ├── hydrals.acf
│   │   │   ├── hydrals.idl
│   │   │   ├── license.idl
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── tlsapi.idl
│   │   │   ├── tlsbkup.acf
│   │   │   ├── tlsbkup.idl
│   │   │   ├── tlsrpc.acf
│   │   │   └── tlsrpc.idl
│   │   ├── server/
│   │   │   ├── enforce/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── noenf/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ch.cpp
│   │   │   ├── clilic.h
│   │   │   ├── clrhouse.h
│   │   │   ├── conlic.cpp
│   │   │   ├── conlic.h
│   │   │   ├── db.cpp
│   │   │   ├── db.h
│   │   │   ├── dblevel.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── defpol.cpp
│   │   │   ├── dirs
│   │   │   ├── errcode.cpp
│   │   │   ├── expperm.cpp
│   │   │   ├── findlost.cpp
│   │   │   ├── findlost.h
│   │   │   ├── forward.cpp
│   │   │   ├── forward.h
│   │   │   ├── gencert.cpp
│   │   │   ├── gencert.h
│   │   │   ├── globals.cpp
│   │   │   ├── globals.h
│   │   │   ├── hydrals-s.c
│   │   │   ├── init.cpp
│   │   │   ├── init.h
│   │   │   ├── jobmgr.cpp
│   │   │   ├── jobmgr.h
│   │   │   ├── keypack.cpp
│   │   │   ├── keypack.h
│   │   │   ├── kp.cpp
│   │   │   ├── kp.h
│   │   │   ├── license.cpp
│   │   │   ├── licreq.cpp
│   │   │   ├── licreq.h
│   │   │   ├── lkpdesc.cpp
│   │   │   ├── lkpdesc.h
│   │   │   ├── mailslot.cpp
│   │   │   ├── messages.mc
│   │   │   ├── misc.cpp
│   │   │   ├── misc.h
│   │   │   ├── npipe.cpp
│   │   │   ├── pch.cpp
│   │   │   ├── permlic.cpp
│   │   │   ├── permlic.h
│   │   │   ├── pid.cpp
│   │   │   ├── pid.h
│   │   │   ├── policy.cpp
│   │   │   ├── policy.h
│   │   │   ├── postjob.cpp
│   │   │   ├── postjob.h
│   │   │   ├── postsrv.cpp
│   │   │   ├── postsrv.h
│   │   │   ├── remotedb.cpp
│   │   │   ├── remotedb.h
│   │   │   ├── resource.h
│   │   │   ├── rpc.cpp
│   │   │   ├── server.h
│   │   │   ├── server.rc
│   │   │   ├── service.cpp
│   │   │   ├── sources.inc
│   │   │   ├── srvdef.h
│   │   │   ├── srvlist.cpp
│   │   │   ├── srvlist.h
│   │   │   ├── templic.cpp
│   │   │   ├── templic.h
│   │   │   ├── tlsbkup-s.c
│   │   │   ├── tlsbkup.cpp
│   │   │   ├── tlscert.cpp
│   │   │   ├── tlscert.h
│   │   │   ├── tlsjob.cpp
│   │   │   ├── tlsjob.h
│   │   │   ├── tlsrpc-s.c
│   │   │   ├── tlsrpc.cpp
│   │   │   ├── upgdb.cpp
│   │   │   ├── upgdb.h
│   │   │   ├── utils.cpp
│   │   │   ├── utils.h
│   │   │   ├── wkspace.cpp
│   │   │   ├── wkspace.h
│   │   │   ├── wkstore.cpp
│   │   │   └── wkstore.h
│   │   ├── setup/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inf/
│   │   │   │   ├── chs/
│   │   │   │   │   └── licenoc.txt
│   │   │   │   ├── cht/
│   │   │   │   │   └── licenoc.txt
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── chsinf/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── chtinf/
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
│   │   │   │   │   └── licenoc.txt
│   │   │   │   ├── kor/
│   │   │   │   │   └── licenoc.txt
│   │   │   │   ├── usa/
│   │   │   │   │   └── licenoc.txt
│   │   │   │   ├── dirs
│   │   │   │   ├── licenoc.inx
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources.inc
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dir.cpp
│   │   │   ├── dir.h
│   │   │   ├── dirs
│   │   │   ├── licenoc.cpp
│   │   │   ├── licenoc.def
│   │   │   ├── licenoc.h
│   │   │   ├── licenoc.rc
│   │   │   ├── licever.h
│   │   │   ├── logfile.cpp
│   │   │   ├── logfile.h
│   │   │   ├── ocpage.cpp
│   │   │   ├── ocpage.h
│   │   │   ├── pages.cpp
│   │   │   ├── pages.h
│   │   │   ├── registry.cpp
│   │   │   ├── registry.h
│   │   │   ├── resource.h
│   │   │   ├── services.cpp
│   │   │   ├── services.h
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── tls236/
│   │   │   ├── enforce/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── noenf/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── dllmain.c
│   │   │   ├── messages.mc
│   │   │   ├── pch.cpp
│   │   │   ├── request.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   ├── tls236.cpp
│   │   │   ├── tls236.def
│   │   │   ├── tls236.h
│   │   │   ├── tls236.rc
│   │   │   ├── tlsbkup-c.c
│   │   │   └── tlsbkupc.cpp
│   │   ├── tlsapi/
│   │   │   ├── enforce/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── noenf/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── cert.c
│   │   │   ├── csp.c
│   │   │   ├── dirs
│   │   │   ├── dllmain.c
│   │   │   ├── efind.cpp
│   │   │   ├── global.c
│   │   │   ├── global.h
│   │   │   ├── secdbg.h
│   │   │   ├── sources.inc
│   │   │   ├── tlsapi.cpp
│   │   │   ├── tlsapi.def
│   │   │   ├── tlsapi.rc
│   │   │   ├── tlsapip.cpp
│   │   │   └── tlsrpc-c.c
│   │   ├── tlsdb/
│   │   │   ├── backup.cpp
│   │   │   ├── backup.h
│   │   │   ├── kpdesc.h
│   │   │   ├── kpdtab.cpp
│   │   │   ├── licensed.h
│   │   │   ├── licpack.cpp
│   │   │   ├── licpack.h
│   │   │   ├── lictab.cpp
│   │   │   ├── makefile
│   │   │   ├── misc.cpp
│   │   │   ├── sources
│   │   │   ├── tlsdb.h
│   │   │   ├── version.h
│   │   │   ├── vertab.cpp
│   │   │   ├── workitem.cpp
│   │   │   └── workitem.h
│   │   ├── trust/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── trust.cpp
│   │   ├── upg4to5/
│   │   │   ├── exe/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── test.cpp
│   │   │   ├── dbsetup.c
│   │   │   ├── hydra4db.h
│   │   │   ├── makefile
│   │   │   ├── misc.cpp
│   │   │   ├── sources
│   │   │   ├── upg.cpp
│   │   │   ├── upg.h
│   │   │   └── upgdef.h
│   │   ├── dirs
│   │   └── lserver.mk
│   └── dirs
├── perfts/
│   ├── dataproc.h
│   ├── datats.c
│   ├── datats.h
│   ├── makefile
│   ├── perfmsg.h
│   ├── perfts.c
│   ├── perfts.def
│   ├── perfts.rc
│   ├── perfutil.c
│   ├── perfutil.h
│   ├── sources
│   ├── tslabels.h
│   └── tslabels.ini
├── publish/
│   ├── inc/
│   │   ├── allproc.w
│   │   ├── cchannel.w
│   │   ├── cdtapi.w
│   │   ├── ctxdd.w
│   │   ├── ctxdef.w
│   │   ├── ctxver.w
│   │   ├── cxmsgsvc.w
│   │   ├── execsrv.w
│   │   ├── hydrix.w
│   │   ├── icaapi.w
│   │   ├── icadd.w
│   │   ├── icaipx.w
│   │   ├── oemtdapi.w
│   │   ├── pchannel.w
│   │   ├── rdfilter.w
│   │   ├── regapi.w
│   │   ├── regsam.w
│   │   ├── syslib.w
│   │   ├── tsappcmp.w
│   │   ├── tscfgex.w
│   │   ├── tschannl.w
│   │   ├── tserrs.w
│   │   ├── tsperf.w
│   │   ├── utildll.w
│   │   ├── verall.w
│   │   ├── versome.w
│   │   ├── wfregupg.w
│   │   ├── winddits.w
│   │   ├── winsta.w
│   │   ├── winstaw.w
│   │   ├── wstmsg.w
│   │   └── wtsapi32.w
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── rdfilter/
│   ├── unittest/
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sources
│   │   └── unittest.rc
│   ├── makefile
│   ├── rdfilter.cpp
│   └── sources
├── regapi/
│   ├── create.c
│   ├── domname.c
│   ├── gpdata.cpp
│   ├── makefile
│   ├── query.c
│   ├── regapi.def
│   ├── regapi.rc
│   ├── regcd.c
│   ├── regpd.c
│   ├── reguc.c
│   ├── regup.c
│   ├── regwd.c
│   ├── regwin.c
│   ├── salem.cpp
│   ├── sources
│   ├── usrprop.c
│   └── usrprop.h
├── remdsk/
│   ├── client/
│   │   ├── rdhost/
│   │   │   ├── clientdatachannel.rgs
│   │   │   ├── clientdatachannelmgr.cpp
│   │   │   ├── clientdatachannelmgr.h
│   │   │   ├── clientdatachannelmgrp.h
│   │   │   ├── clientremotedesktopchannelmgr.rgs
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── makefile
│   │   │   ├── rdchost.cpp
│   │   │   ├── rdchost.def
│   │   │   ├── rdchost.rc
│   │   │   ├── rdchostcp.h
│   │   │   ├── rdclnt.bmp
│   │   │   ├── rdhost.bmp
│   │   │   ├── rdtsr.bmp
│   │   │   ├── remotedesktopclient.cpp
│   │   │   ├── remotedesktopclient.h
│   │   │   ├── remotedesktopclient.rgs
│   │   │   ├── remotedesktopclienthost.cpp
│   │   │   ├── remotedesktopclienthost.h
│   │   │   ├── remotedesktopclienthost.rgs
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── tsrdpremotedesktopclient.cpp
│   │   │   ├── tsrdpremotedesktopclient.h
│   │   │   └── tsrdpremotedesktopclient.rgs
│   │   └── dirs
│   ├── common/
│   │   ├── datachannelmgr.cpp
│   │   ├── datachannelmgr.h
│   │   ├── imsconf2.h
│   │   ├── makefile
│   │   ├── parseaddr.cpp
│   │   ├── parseaddr.h
│   │   ├── remotedesktop.h
│   │   ├── remotedesktopchannels
│   │   ├── remotedesktopchannels.c
│   │   ├── remotedesktopchannels.cpp
│   │   ├── remotedesktopchannels.h
│   │   ├── remotedesktopchannelsobject.h
│   │   ├── remotedesktopdbg.cpp
│   │   ├── remotedesktopdbg.h
│   │   ├── remotedesktoptoplevelobject.h
│   │   ├── remotedesktoputils.cpp
│   │   ├── remotedesktoputils.h
│   │   ├── sources
│   │   ├── tsrdpremotedesktop.h
│   │   ├── wtblobj.c
│   │   └── wtblobj.h
│   ├── msngr/
│   │   ├── approvaldialog.cpp
│   │   ├── approvaldialog.h
│   │   ├── directplayconnection.cpp
│   │   ├── directplayconnection.h
│   │   ├── exception.cpp
│   │   ├── exception.h
│   │   ├── makefile
│   │   ├── rcontrol.cpp
│   │   ├── rcontrol.h
│   │   ├── rcontrol.ico
│   │   ├── rcontrol.rc
│   │   ├── remotedesktopclienteventsink.cpp
│   │   ├── remotedesktopclienteventsink.h
│   │   ├── remotedesktopclientsession.cpp
│   │   ├── remotedesktopclientsession.h
│   │   ├── remotedesktopserver.cpp
│   │   ├── remotedesktopserver.h
│   │   ├── remotedesktopservereventsink.cpp
│   │   ├── remotedesktopservereventsink.h
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── staticokdialog.cpp
│   │   ├── staticokdialog.h
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── rds/
│   │   ├── as/
│   │   │   ├── as16/
│   │   │   │   ├── as16.h
│   │   │   │   ├── ba.c
│   │   │   │   ├── cm.c
│   │   │   │   ├── com.c
│   │   │   │   ├── globals.c
│   │   │   │   ├── globals.h
│   │   │   │   ├── het.c
│   │   │   │   ├── im.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── oa.c
│   │   │   │   ├── oe.c
│   │   │   │   ├── osi.c
│   │   │   │   ├── rdas16.def
│   │   │   │   ├── rdas16.rc
│   │   │   │   ├── rdas16.res
│   │   │   │   ├── sbc.c
│   │   │   │   ├── shm.c
│   │   │   │   ├── sources
│   │   │   │   ├── ssi.c
│   │   │   │   ├── trc.c
│   │   │   │   ├── ut.asm
│   │   │   │   └── winddi.h
│   │   │   ├── cpi32/
│   │   │   │   ├── res/
│   │   │   │   │   ├── back.ico
│   │   │   │   │   ├── desktop.ico
│   │   │   │   │   ├── obscure.bmp
│   │   │   │   │   ├── whatch32.bmp
│   │   │   │   │   └── wshareap.ico
│   │   │   │   ├── asmaster.cpp
│   │   │   │   ├── awc.cpp
│   │   │   │   ├── ba.cpp
│   │   │   │   ├── bcd.cpp
│   │   │   │   ├── ch.cpp
│   │   │   │   ├── cm.cpp
│   │   │   │   ├── cmg.cpp
│   │   │   │   ├── control.cpp
│   │   │   │   ├── cpc.cpp
│   │   │   │   ├── cpi32dll.cpp
│   │   │   │   ├── dcs.cpp
│   │   │   │   ├── fh.cpp
│   │   │   │   ├── gdc.cpp
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── globals.h
│   │   │   │   ├── host.cpp
│   │   │   │   ├── im.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mgc.cpp
│   │   │   │   ├── nmas.def
│   │   │   │   ├── nmas.rc
│   │   │   │   ├── oa.cpp
│   │   │   │   ├── od.cpp
│   │   │   │   ├── od2.cpp
│   │   │   │   ├── oe.cpp
│   │   │   │   ├── oe2.cpp
│   │   │   │   ├── pm.cpp
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rbc.cpp
│   │   │   │   ├── s20.cpp
│   │   │   │   ├── sbc.cpp
│   │   │   │   ├── sc.cpp
│   │   │   │   ├── sch.cpp
│   │   │   │   ├── sdg.cpp
│   │   │   │   ├── sdp.cpp
│   │   │   │   ├── shm.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── ssi.cpp
│   │   │   │   ├── swl.cpp
│   │   │   │   ├── up.cpp
│   │   │   │   ├── usr.cpp
│   │   │   │   ├── ut.cpp
│   │   │   │   └── view.cpp
│   │   │   ├── cpi32.9x/
│   │   │   │   ├── global95.cpp
│   │   │   │   ├── global95.h
│   │   │   │   ├── im.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── osi.cpp
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── cpi32.nt/
│   │   │   │   ├── globalnt.cpp
│   │   │   │   ├── globalnt.h
│   │   │   │   ├── im.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── osi.cpp
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── dd/
│   │   │   │   ├── ba.c
│   │   │   │   ├── cm.c
│   │   │   │   ├── com.c
│   │   │   │   ├── disp.def
│   │   │   │   ├── disp.rc
│   │   │   │   ├── globals.c
│   │   │   │   ├── globals.h
│   │   │   │   ├── het.c
│   │   │   │   ├── makefile
│   │   │   │   ├── oa.c
│   │   │   │   ├── oe.c
│   │   │   │   ├── osi.c
│   │   │   │   ├── precomp.h
│   │   │   │   ├── sbc.c
│   │   │   │   ├── shm.c
│   │   │   │   ├── sources
│   │   │   │   ├── ssi.c
│   │   │   │   └── trc.c
│   │   │   ├── h/
│   │   │   │   ├── acpi.h
│   │   │   │   ├── as.h
│   │   │   │   ├── asmaster.h
│   │   │   │   ├── ast120.h
│   │   │   │   ├── ba.h
│   │   │   │   ├── bcd.h
│   │   │   │   ├── bmc.h
│   │   │   │   ├── ch.h
│   │   │   │   ├── cm.h
│   │   │   │   ├── control.h
│   │   │   │   ├── datainit.h
│   │   │   │   ├── dbgzones.h
│   │   │   │   ├── dcg.h
│   │   │   │   ├── dcs.h
│   │   │   │   ├── drvdbg.h
│   │   │   │   ├── fh.h
│   │   │   │   ├── gdc.h
│   │   │   │   ├── host.h
│   │   │   │   ├── im.h
│   │   │   │   ├── ndcgver.h
│   │   │   │   ├── ntddvd40.h
│   │   │   │   ├── oa.h
│   │   │   │   ├── od.h
│   │   │   │   ├── oe.h
│   │   │   │   ├── oe2.h
│   │   │   │   ├── osi.h
│   │   │   │   ├── pm.h
│   │   │   │   ├── rbc.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── s20.h
│   │   │   │   ├── sbc.h
│   │   │   │   ├── sc.h
│   │   │   │   ├── sch.h
│   │   │   │   ├── shm.h
│   │   │   │   ├── ssi.h
│   │   │   │   ├── swl.h
│   │   │   │   ├── t_share.h
│   │   │   │   ├── usr.h
│   │   │   │   ├── ut.h
│   │   │   │   ├── view.h
│   │   │   │   └── winddi40.h
│   │   │   ├── thk/
│   │   │   │   ├── asthk.h
│   │   │   │   ├── asthkls.inc
│   │   │   │   ├── asthkls.thk
│   │   │   │   ├── aswin.typ
│   │   │   │   └── fltthk.inc
│   │   │   ├── ascom.inc
│   │   │   ├── common.inc
│   │   │   └── dirs
│   │   ├── cert/
│   │   │   ├── global.h
│   │   │   ├── makefile
│   │   │   ├── nmmkcert.cpp
│   │   │   ├── nmmkcert.rc
│   │   │   ├── nmpvkhlp.h
│   │   │   ├── pvkutil.cpp
│   │   │   ├── rdmkcert.def
│   │   │   ├── resource.h
│   │   │   ├── root.cer
│   │   │   ├── root.h
│   │   │   ├── root.pvk
│   │   │   ├── rootasn.h
│   │   │   └── sources
│   │   ├── dev/
│   │   │   ├── bin16/
│   │   │   │   ├── c1.err
│   │   │   │   ├── c13216.exe
│   │   │   │   ├── c1xx3216.exe
│   │   │   │   ├── c23.err
│   │   │   │   ├── c23216.exe
│   │   │   │   ├── c23pcd.exe
│   │   │   │   ├── c33216.exe
│   │   │   │   ├── cl.def
│   │   │   │   ├── cl.err
│   │   │   │   ├── cl.exe
│   │   │   │   ├── cl.msg
│   │   │   │   ├── exehdr.exe
│   │   │   │   ├── implib.exe
│   │   │   │   ├── lib.exe
│   │   │   │   ├── link.exe
│   │   │   │   ├── ml.err
│   │   │   │   ├── ml.exe
│   │   │   │   ├── q23.exe
│   │   │   │   ├── rc.exe
│   │   │   │   ├── rcpp.err
│   │   │   │   ├── rcpp.exe
│   │   │   │   └── thunk.exe
│   │   │   ├── inc16/
│   │   │   │   ├── conio.h
│   │   │   │   ├── ctype.h
│   │   │   │   ├── direct.h
│   │   │   │   ├── dos.h
│   │   │   │   ├── errno.h
│   │   │   │   ├── fstream.h
│   │   │   │   ├── io.h
│   │   │   │   ├── ios.h
│   │   │   │   ├── iostream.h
│   │   │   │   ├── istream.h
│   │   │   │   ├── limits.h
│   │   │   │   ├── malloc.h
│   │   │   │   ├── math.h
│   │   │   │   ├── memory.h
│   │   │   │   ├── mmsystem.h
│   │   │   │   ├── msvideo.h
│   │   │   │   ├── ostream.h
│   │   │   │   ├── print.h
│   │   │   │   ├── stdarg.h
│   │   │   │   ├── stddef.h
│   │   │   │   ├── stdio.h
│   │   │   │   ├── stdlib.h
│   │   │   │   ├── streamb.h
│   │   │   │   ├── string.h
│   │   │   │   ├── tchar.h
│   │   │   │   ├── time.h
│   │   │   │   ├── toolhelp.h
│   │   │   │   ├── ver.h
│   │   │   │   ├── windows.h
│   │   │   │   └── windowsx.h
│   │   │   ├── lib16/
│   │   │   │   ├── kernel32.lib
│   │   │   │   ├── ldllcew.lib
│   │   │   │   ├── libw.lib
│   │   │   │   ├── mmsystem.lib
│   │   │   │   ├── snocrt.lib
│   │   │   │   ├── snocrtd.lib
│   │   │   │   ├── vfw.lib
│   │   │   │   ├── wchkstk.lib
│   │   │   │   └── winstub.exe
│   │   │   ├── obj/
│   │   │   │   ├── alpha/
│   │   │   │   │   └── chkstk.obj
│   │   │   │   ├── axp64/
│   │   │   │   │   └── chkstk.obj
│   │   │   │   ├── i386/
│   │   │   │   │   └── chkstk.obj
│   │   │   │   └── ia64/
│   │   │   │       └── chkstk.obj
│   │   │   ├── common.inc
│   │   │   └── warning.h
│   │   ├── extern/
│   │   │   ├── alpha/
│   │   │   │   └── msvcrtd.dll
│   │   │   └── i386/
│   │   │       ├── msvcrtd.dll
│   │   │       ├── rdasdd.nt4
│   │   │       └── rdasdd.w2k
│   │   ├── h/
│   │   │   ├── bstring.h
│   │   │   ├── coffbase.txt
│   │   │   ├── common.h
│   │   │   ├── confdbg.h
│   │   │   ├── confguid.h
│   │   │   ├── confreg.h
│   │   │   ├── cstring.hpp
│   │   │   ├── custring.h
│   │   │   ├── databeam.h
│   │   │   ├── debspew.h
│   │   │   ├── fnobjs.h
│   │   │   ├── gcc.h
│   │   │   ├── ias.h
│   │   │   ├── igccapp.h
│   │   │   ├── imcsapp.h
│   │   │   ├── imsconf3.idl
│   │   │   ├── inodecnt.h
│   │   │   ├── iplgxprt.idl
│   │   │   ├── it120app.h
│   │   │   ├── it120nc.h
│   │   │   ├── it120xprt.h
│   │   │   ├── lst.h
│   │   │   ├── mcatmcs.h
│   │   │   ├── mcspdu.h
│   │   │   ├── memtrack.h
│   │   │   ├── mlzdbg.h
│   │   │   ├── nmapptyp.h
│   │   │   ├── nmasn1.h
│   │   │   ├── nmmkcert.h
│   │   │   ├── oblist.h
│   │   │   ├── olestock.h
│   │   │   ├── os2.h
│   │   │   ├── pmwinp.h
│   │   │   ├── refcount.hpp
│   │   │   ├── referenc.h
│   │   │   ├── regentry.h
│   │   │   ├── resstr.h
│   │   │   ├── service.h
│   │   │   ├── standrd.h
│   │   │   ├── stock.h
│   │   │   ├── strutil.h
│   │   │   ├── t120.h
│   │   │   ├── t120type.h
│   │   │   ├── utf8str.h
│   │   │   ├── valid.h
│   │   │   ├── version.h
│   │   │   └── version.rc
│   │   ├── nmutil/
│   │   │   ├── i386/
│   │   │   │   ├── procid.asm
│   │   │   │   └── seh.c
│   │   │   ├── nmutila/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── nmutilw/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── bstring.cpp
│   │   │   ├── cstring.cpp
│   │   │   ├── custring.cpp
│   │   │   ├── dbg.cpp
│   │   │   ├── debspew.cpp
│   │   │   ├── dirs
│   │   │   ├── hash.cpp
│   │   │   ├── hextostr.cpp
│   │   │   ├── memory.cpp
│   │   │   ├── mlzdbg.cpp
│   │   │   ├── oblist.cpp
│   │   │   ├── precomp.h
│   │   │   ├── purecall.cpp
│   │   │   ├── referenc.cpp
│   │   │   ├── regentry.cpp
│   │   │   ├── resstr.cpp
│   │   │   ├── sources.inc
│   │   │   ├── strtohex.cpp
│   │   │   ├── strutil.cpp
│   │   │   ├── utf8str.cpp
│   │   │   └── valid.cpp
│   │   ├── samples/
│   │   │   ├── client/
│   │   │   │   ├── client.cpp
│   │   │   │   ├── client.h
│   │   │   │   ├── client.rc
│   │   │   │   ├── clutil.cpp
│   │   │   │   ├── clutil.h
│   │   │   │   ├── dbg.cpp
│   │   │   │   ├── imsconf3.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── rdcert/
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── rdcert.cpp
│   │   │   │   ├── rdcert.rc
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── clutil.cpp
│   │   │   │   ├── clutil.h
│   │   │   │   ├── dbg.cpp
│   │   │   │   ├── imsconf3.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── server.h
│   │   │   │   ├── server.rc
│   │   │   │   └── sources
│   │   │   ├── service/
│   │   │   │   ├── cconf.cpp
│   │   │   │   ├── cconf.h
│   │   │   │   ├── clutil.cpp
│   │   │   │   ├── clutil.h
│   │   │   │   ├── dbg.cpp
│   │   │   │   ├── imsconf3.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── nmmgr.cpp
│   │   │   │   ├── nmmgr.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── service.cpp
│   │   │   │   ├── service.ico
│   │   │   │   ├── service.rc
│   │   │   │   ├── sources
│   │   │   │   ├── srvccall.cpp
│   │   │   │   ├── srvccall.h
│   │   │   │   ├── srvcutil.cpp
│   │   │   │   ├── srvcutil.h
│   │   │   │   ├── taskbar.cpp
│   │   │   │   └── taskbar.h
│   │   │   └── dirs
│   │   ├── t120/
│   │   │   ├── common/
│   │   │   │   ├── appcap.cpp
│   │   │   │   ├── appenrol.cpp
│   │   │   │   ├── capid.cpp
│   │   │   │   ├── cntlist.cpp
│   │   │   │   ├── hash.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── memory.cpp
│   │   │   │   ├── ms_util.cpp
│   │   │   │   ├── objkey.cpp
│   │   │   │   ├── precomp.h
│   │   │   │   ├── regkey.cpp
│   │   │   │   ├── sesskey.cpp
│   │   │   │   ├── sources
│   │   │   │   └── t120dbg.cpp
│   │   │   ├── h/
│   │   │   │   ├── alarm.h
│   │   │   │   ├── appcap.h
│   │   │   │   ├── appenrol.h
│   │   │   │   ├── appldr.h
│   │   │   │   ├── appsap.h
│   │   │   │   ├── arost.h
│   │   │   │   ├── arostmgr.h
│   │   │   │   ├── arostmsg.h
│   │   │   │   ├── attmnt.h
│   │   │   │   ├── capid.h
│   │   │   │   ├── channel.h
│   │   │   │   ├── clists.h
│   │   │   │   ├── cmdtar.h
│   │   │   │   ├── cnpcoder.h
│   │   │   │   ├── cntlist.h
│   │   │   │   ├── conf.h
│   │   │   │   ├── conflist.h
│   │   │   │   ├── connect.h
│   │   │   │   ├── control.h
│   │   │   │   ├── crc.h
│   │   │   │   ├── crost.h
│   │   │   │   ├── crostmgr.h
│   │   │   │   ├── crostmsg.h
│   │   │   │   ├── csap.h
│   │   │   │   ├── datapkt.h
│   │   │   │   ├── domain.h
│   │   │   │   ├── fclasses.h
│   │   │   │   ├── framer.h
│   │   │   │   ├── fsdiag.h
│   │   │   │   ├── gccpdu.h
│   │   │   │   ├── gcontrol.h
│   │   │   │   ├── hash.h
│   │   │   │   ├── imst123.h
│   │   │   │   ├── invoklst.h
│   │   │   │   ├── lportmsg.h
│   │   │   │   ├── mcattprt.h
│   │   │   │   ├── mcsdllif.h
│   │   │   │   ├── mcsuser.h
│   │   │   │   ├── memmgr.h
│   │   │   │   ├── memory.h
│   │   │   │   ├── mpdutype.h
│   │   │   │   ├── mportmsg.h
│   │   │   │   ├── ms_util.h
│   │   │   │   ├── ncmcs.h
│   │   │   │   ├── netaddr.h
│   │   │   │   ├── objkey.h
│   │   │   │   ├── ogcccode.h
│   │   │   │   ├── omcscode.h
│   │   │   │   ├── packet.h
│   │   │   │   ├── password.h
│   │   │   │   ├── pdutypes.h
│   │   │   │   ├── pktcoder.h
│   │   │   │   ├── privchnl.h
│   │   │   │   ├── privlist.h
│   │   │   │   ├── randchnl.h
│   │   │   │   ├── random.h
│   │   │   │   ├── registry.h
│   │   │   │   ├── regitem.h
│   │   │   │   ├── regkey.h
│   │   │   │   ├── sap.h
│   │   │   │   ├── sesskey.h
│   │   │   │   ├── signatr.h
│   │   │   │   ├── socket.h
│   │   │   │   ├── spacket.h
│   │   │   │   ├── t120qos.h
│   │   │   │   ├── token.h
│   │   │   │   ├── tprtsec.h
│   │   │   │   ├── tptif.h
│   │   │   │   ├── translat.h
│   │   │   │   ├── user.h
│   │   │   │   ├── userchnl.h
│   │   │   │   └── userdata.h
│   │   │   ├── mst120/
│   │   │   │   ├── alarm.cpp
│   │   │   │   ├── appsap.cpp
│   │   │   │   ├── arost.cpp
│   │   │   │   ├── arostmgr.cpp
│   │   │   │   ├── arostmsg.cpp
│   │   │   │   ├── channel.cpp
│   │   │   │   ├── cncodes.h
│   │   │   │   ├── cnpcoder.cpp
│   │   │   │   ├── cnppdu.asn
│   │   │   │   ├── cnppdu.c
│   │   │   │   ├── cnppdu.h
│   │   │   │   ├── conf.cpp
│   │   │   │   ├── conf2.cpp
│   │   │   │   ├── conflist.cpp
│   │   │   │   ├── connect.cpp
│   │   │   │   ├── connpnts.cpp
│   │   │   │   ├── connpnts.h
│   │   │   │   ├── control.cpp
│   │   │   │   ├── crost.cpp
│   │   │   │   ├── crostmgr.cpp
│   │   │   │   ├── crostmsg.cpp
│   │   │   │   ├── csap.cpp
│   │   │   │   ├── cuserdta.cpp
│   │   │   │   ├── cuserdta.hpp
│   │   │   │   ├── datapkt.cpp
│   │   │   │   ├── domain.cpp
│   │   │   │   ├── ernccm.cpp
│   │   │   │   ├── ernccm.hpp
│   │   │   │   ├── erncconf.cpp
│   │   │   │   ├── erncconf.hpp
│   │   │   │   ├── ernccons.h
│   │   │   │   ├── erncgccc.cpp
│   │   │   │   ├── erncglbl.cpp
│   │   │   │   ├── erncpc.hpp
│   │   │   │   ├── erncpcm.hpp
│   │   │   │   ├── ernctrc.h
│   │   │   │   ├── erncvrsn.cpp
│   │   │   │   ├── erncvrsn.hpp
│   │   │   │   ├── events.cpp
│   │   │   │   ├── events.hpp
│   │   │   │   ├── gcclog.cpp
│   │   │   │   ├── gcclog.h
│   │   │   │   ├── gccpdu.asn
│   │   │   │   ├── gccpdu.c
│   │   │   │   ├── gcontrol.cpp
│   │   │   │   ├── getcnp.cmd
│   │   │   │   ├── getgcc.cmd
│   │   │   │   ├── getmcs.cmd
│   │   │   │   ├── global.h
│   │   │   │   ├── icall.cpp
│   │   │   │   ├── icall.h
│   │   │   │   ├── icall_in.cpp
│   │   │   │   ├── icall_in.h
│   │   │   │   ├── ichnldat.cpp
│   │   │   │   ├── ichnldat.h
│   │   │   │   ├── iconf.cpp
│   │   │   │   ├── iconf.h
│   │   │   │   ├── imanager.cpp
│   │   │   │   ├── imanager.h
│   │   │   │   ├── imember.cpp
│   │   │   │   ├── imember.h
│   │   │   │   ├── imsconf3.idl
│   │   │   │   ├── invoklst.cpp
│   │   │   │   ├── iplgxprt.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── mcsber.c
│   │   │   │   ├── mcsdllif.cpp
│   │   │   │   ├── mcslog.cpp
│   │   │   │   ├── mcslog.h
│   │   │   │   ├── mcspdu.asn
│   │   │   │   ├── mcspdu.c
│   │   │   │   ├── mcsuser.cpp
│   │   │   │   ├── memmgr.cpp
│   │   │   │   ├── mst120.def
│   │   │   │   ├── mst120.rc
│   │   │   │   ├── nccglbl.hpp
│   │   │   │   ├── netaddr.cpp
│   │   │   │   ├── nmenum.h
│   │   │   │   ├── ogcccode.cpp
│   │   │   │   ├── omcscode.cpp
│   │   │   │   ├── packet.cpp
│   │   │   │   ├── password.cpp
│   │   │   │   ├── pktcoder.cpp
│   │   │   │   ├── plgxprt.cpp
│   │   │   │   ├── plgxprt.h
│   │   │   │   ├── precomp.h
│   │   │   │   ├── privchnl.cpp
│   │   │   │   ├── privlist.cpp
│   │   │   │   ├── randchnl.cpp
│   │   │   │   ├── refcount.cpp
│   │   │   │   ├── refcount.h
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── regitem.cpp
│   │   │   │   ├── sap.cpp
│   │   │   │   ├── socket.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── spacket.cpp
│   │   │   │   ├── t120app.cpp
│   │   │   │   ├── t120app.h
│   │   │   │   ├── token.cpp
│   │   │   │   ├── tprtctrl.cpp
│   │   │   │   ├── tprtctrl.h
│   │   │   │   ├── tprtntfy.h
│   │   │   │   ├── tprtsec.cpp
│   │   │   │   ├── tptif.cpp
│   │   │   │   ├── translat.cpp
│   │   │   │   ├── user.cpp
│   │   │   │   ├── userchnl.cpp
│   │   │   │   └── userdata.cpp
│   │   │   ├── dirs
│   │   │   └── mkcommon.def
│   │   ├── dirs
│   │   ├── ntx.reg
│   │   ├── project.mk
│   │   ├── setup9x.bat
│   │   ├── setupnt4.cmd
│   │   └── setupw2k.cmd
│   ├── server/
│   │   ├── ics/
│   │   │   ├── icshelper/
│   │   │   │   ├── icshelp.c
│   │   │   │   ├── icshelpapi.h
│   │   │   │   ├── icsutils.c
│   │   │   │   ├── icsutils.h
│   │   │   │   ├── makefile
│   │   │   │   ├── raics.def
│   │   │   │   ├── raicshelp.c
│   │   │   │   ├── rsip.c
│   │   │   │   ├── rsip.h
│   │   │   │   ├── rsipdefs.h
│   │   │   │   └── sources
│   │   │   ├── icstest/
│   │   │   │   ├── icstest.aps
│   │   │   │   ├── icstest.cpp
│   │   │   │   ├── icstest.dsp
│   │   │   │   ├── icstest.dsw
│   │   │   │   ├── icstest.h
│   │   │   │   ├── icstest.ico
│   │   │   │   ├── icstest.ncb
│   │   │   │   ├── icstest.opt
│   │   │   │   ├── icstest.plg
│   │   │   │   ├── icstest.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── small.ico
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   └── dirs
│   │   ├── rdhost/
│   │   │   ├── makefile
│   │   │   ├── rdshost.cpp
│   │   │   ├── rdshost.rc
│   │   │   ├── rdshost.rgs
│   │   │   ├── rdshostcp.h
│   │   │   ├── rdshostps.def
│   │   │   ├── remotedesktopserverhost.cpp
│   │   │   ├── remotedesktopserverhost.h
│   │   │   ├── remotedesktopserverhost.rgs
│   │   │   ├── remotedesktopsession.cpp
│   │   │   ├── remotedesktopsession.h
│   │   │   ├── remotedesktopsession.rgs
│   │   │   ├── resource.h
│   │   │   ├── serverdatachannelmgrp.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── tsrdpremotedesktopsession.cpp
│   │   │   ├── tsrdpremotedesktopsession.h
│   │   │   ├── tsrdpserverchannelmgr.rgs
│   │   │   ├── tsrdpserverdatachannel.rgs
│   │   │   ├── tsrdpserverdatachannelmgr.cpp
│   │   │   └── tsrdpserverdatachannelmgr.h
│   │   ├── sessadd/
│   │   │   ├── makefile
│   │   │   ├── rdsadd.rc
│   │   │   ├── rdsaddin.cpp
│   │   │   └── sources
│   │   ├── sessmgr/
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── winnt/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── global.cpp
│   │   │   ├── global.h
│   │   │   ├── helpacc.cpp
│   │   │   ├── helpacc.h
│   │   │   ├── helpenum.rgs
│   │   │   ├── helper.cpp
│   │   │   ├── helper.h
│   │   │   ├── helpmgr.cpp
│   │   │   ├── helpmgr.h
│   │   │   ├── helpmgr.rgs
│   │   │   ├── helpsess.cpp
│   │   │   ├── helpsess.h
│   │   │   ├── helpsess.rgs
│   │   │   ├── helptab.cpp
│   │   │   ├── helptab.h
│   │   │   ├── locks.h
│   │   │   ├── map.h
│   │   │   ├── mktime.cpp
│   │   │   ├── myassert.h
│   │   │   ├── policy.cpp
│   │   │   ├── policy.h
│   │   │   ├── rdsgp.cpp
│   │   │   ├── rdsgp.h
│   │   │   ├── resource.h
│   │   │   ├── sessenum.cpp
│   │   │   ├── sessenum.h
│   │   │   ├── sessmgr.cpp
│   │   │   ├── sessmgr.rgs
│   │   │   ├── sessmgrmc.mc
│   │   │   ├── sessmgrnt.rc
│   │   │   ├── sessmgrps.def
│   │   │   ├── sessmgrps.mk
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── syspol.rgs
│   │   │   ├── tsstl.h
│   │   │   └── userpol.rgs
│   │   └── dirs
│   ├── unittest/
│   │   ├── client/
│   │   │   ├── chatdialog.frm
│   │   │   ├── salemclient.htm
│   │   │   ├── salemclientcallbck.htm
│   │   │   ├── salemclientunittest.frm
│   │   │   ├── salemclientunittest.frx
│   │   │   ├── salemclientunittest.vbp
│   │   │   └── salemclientunittest.vbw
│   │   └── server/
│   │       ├── refcount/
│   │       │   ├── refcount.cpp
│   │       │   ├── stdafx.cpp
│   │       │   └── stdafx.h
│   │       ├── chatdialog.frm
│   │       ├── salemserver.htm
│   │       ├── salemservercallbck.htm
│   │       ├── salemserverunittest.frm
│   │       ├── salemserverunittest.vbp
│   │       └── salemserverunittest.vbw
│   └── dirs
├── reskit/
│   ├── docs/
│   │   ├── drvmap_setup/
│   │   │   ├── drmapclt.reg
│   │   │   ├── drmapsrv.reg
│   │   │   └── readme.txt
│   │   ├── drvmapdesign.doc
│   │   ├── drvmaptest.doc
│   │   ├── filexfrdesign.doc
│   │   └── filexfrtest.doc
│   ├── lsview/
│   │   ├── licreg.ico
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── trffc10a.ico
│   │   ├── trffc10b.ico
│   │   ├── trffc10c.ico
│   │   ├── trffc10d.ico
│   │   ├── tslsview.cpp
│   │   ├── tslsview.dsp
│   │   ├── tslsview.dsw
│   │   └── tslsview.rc
│   ├── smc/
│   │   ├── tclient/
│   │   │   ├── bmplib/
│   │   │   │   ├── bmplib.h
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── clx/
│   │   │   │   ├── win32/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── clxapi.h
│   │   │   │   ├── clxexport.h
│   │   │   │   ├── clxtshar.c
│   │   │   │   ├── clxtshar.def
│   │   │   │   ├── clxtshar.h
│   │   │   │   ├── clxtshar.rc
│   │   │   │   ├── dirs
│   │   │   │   └── null.c
│   │   │   ├── glyphspy/
│   │   │   │   ├── bmpdb.c
│   │   │   │   ├── dialog.c
│   │   │   │   ├── glyphspy.c
│   │   │   │   ├── glyphspy.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── lib/
│   │   │   │   ├── bmpcache.c
│   │   │   │   ├── bmpcache.h
│   │   │   │   ├── bmpdb.c
│   │   │   │   ├── bmpdb.h
│   │   │   │   ├── clntdata.h
│   │   │   │   ├── clputil.c
│   │   │   │   ├── extraexp.h
│   │   │   │   ├── feedback.h
│   │   │   │   ├── gdata.h
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.h
│   │   │   │   ├── perlsmc.h
│   │   │   │   ├── queues.c
│   │   │   │   ├── queues.h
│   │   │   │   ├── rclx.c
│   │   │   │   ├── rclx.h
│   │   │   │   ├── scfuncs.c
│   │   │   │   ├── scfuncsa.c
│   │   │   │   ├── sources
│   │   │   │   ├── tclient.c
│   │   │   │   ├── tclient.def
│   │   │   │   ├── tclient.h
│   │   │   │   └── tclient.rc
│   │   │   ├── dirs
│   │   │   ├── readme.txt
│   │   │   └── smclient.ini
│   │   └── dirs
│   ├── tsreg/
│   │   ├── clsdfold.ico
│   │   ├── g_cache.c
│   │   ├── keyinfo.c
│   │   ├── makefile
│   │   ├── misc.c
│   │   ├── profiles.c
│   │   ├── psheet.c
│   │   ├── reg.c
│   │   ├── resource.h
│   │   ├── save.c
│   │   ├── shadow.c
│   │   ├── sources
│   │   ├── tsreg utility.doc
│   │   ├── tsreg.c
│   │   ├── tsreg.doc
│   │   ├── tsreg.h
│   │   ├── tsreg.hlp
│   │   ├── tsreg.hpj
│   │   ├── tsreg.ico
│   │   ├── tsreg.rc
│   │   └── tsreg.rtf
│   ├── tsver/
│   │   ├── dll/
│   │   │   ├── makefile
│   │   │   ├── reg.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── tsver.def
│   │   │   ├── tsvsm.cpp
│   │   │   ├── tsvsm.h
│   │   │   └── tsvsm.rc
│   │   ├── exe/
│   │   │   ├── checkingpage.cpp
│   │   │   ├── constraintspage.cpp
│   │   │   ├── header.bmp
│   │   │   ├── main.ico
│   │   │   ├── makefile
│   │   │   ├── messagepage.cpp
│   │   │   ├── reg.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── startfinish.cpp
│   │   │   ├── tsverui.cpp
│   │   │   ├── tsverui.h
│   │   │   ├── tsverui.rc
│   │   │   └── watermark.bmp
│   │   └── dirs
│   ├── winsta/
│   │   ├── global.cpp
│   │   ├── globgrp1.ico
│   │   ├── globgrp2.ico
│   │   ├── globgrup.ico
│   │   ├── makefile
│   │   ├── reg.cpp
│   │   ├── resource.h
│   │   ├── sources
│   │   ├── tray.cpp
│   │   ├── tsvs.cpp
│   │   ├── tsvs.h
│   │   ├── tsvs.rc
│   │   └── winfo.cpp
│   ├── binplace.txt
│   └── dirs
├── sessdir/
│   ├── dis/
│   │   ├── dis.h
│   │   ├── dis.rc
│   │   ├── disutil.cpp
│   │   ├── jetrpc-s.c
│   │   ├── jetrpcfn.cpp
│   │   ├── jetsdis.h
│   │   ├── makefile
│   │   ├── sdevent.mc
│   │   ├── sources
│   │   ├── trace.c
│   │   ├── tsdissp.sql
│   │   └── tssdis.cpp
│   ├── inc/
│   │   ├── tssd.h
│   │   └── tssdshrd.h
│   ├── testcli/
│   │   ├── makefile
│   │   ├── sources
│   │   └── tssdcli.cpp
│   ├── testcli2/
│   │   ├── makefile
│   │   ├── sources
│   │   └── tssdcli.cpp
│   ├── tssdjet/
│   │   ├── factory.cpp
│   │   ├── factory.h
│   │   ├── jetrpc-c.c
│   │   ├── makefile
│   │   ├── readme.txt
│   │   ├── resource.h
│   │   ├── resource.hm
│   │   ├── server.cpp
│   │   ├── sources
│   │   ├── synch.c
│   │   ├── synch.h
│   │   ├── trace.c
│   │   ├── trace.h
│   │   ├── tssdjet.cpp
│   │   ├── tssdjet.def
│   │   ├── tssdjet.h
│   │   ├── tssdjet.rc
│   │   └── warning.ico
│   ├── tssdsql/
│   │   ├── factory.cpp
│   │   ├── factory.h
│   │   ├── makefile
│   │   ├── readme.txt
│   │   ├── resource.h
│   │   ├── server.cpp
│   │   ├── sources
│   │   ├── testsp.sql
│   │   ├── trace.c
│   │   ├── trace.h
│   │   ├── tssdschm.sql
│   │   ├── tssdsp.sql
│   │   ├── tssdsql.cpp
│   │   ├── tssdsql.def
│   │   ├── tssdsql.h
│   │   └── tssdsql.rc
│   ├── dirs
│   ├── jetrpc.idl
│   └── makefil0
├── setup/
│   ├── comp/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tscomp.cpp
│   │   ├── tscomp.def
│   │   ├── tscomp.rc
│   │   └── tscomprc.h
│   ├── conmsg/
│   │   ├── conmsg.cpp
│   │   ├── conmsg.h
│   │   ├── conmsg.ico
│   │   ├── conmsg.rc
│   │   ├── makefile
│   │   ├── resource.h
│   │   ├── small.ico
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   └── stdafx.h
│   ├── dll/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── acl.cpp
│   │   ├── acl.h
│   │   ├── cocpage.cpp
│   │   ├── cocpage.h
│   │   ├── constants.cpp
│   │   ├── constants.h
│   │   ├── conv.h
│   │   ├── dirs
│   │   ├── hydraoc.cpp
│   │   ├── hydraoc.def
│   │   ├── hydraoc.h
│   │   ├── hydraoc.rc
│   │   ├── logmsg.cpp
│   │   ├── logmsg.h
│   │   ├── pages.cpp
│   │   ├── pages.h
│   │   ├── privs.cpp
│   │   ├── rdpdrstp.cpp
│   │   ├── rdpdrstp.h
│   │   ├── registry.cpp
│   │   ├── registry.h
│   │   ├── resource.h
│   │   ├── rights.cpp
│   │   ├── rights.h
│   │   ├── secupgrd.h
│   │   ├── securd.cpp
│   │   ├── sources.inc
│   │   ├── state.cpp
│   │   ├── state.h
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── subcomp.cpp
│   │   ├── subcomp.h
│   │   ├── subcore.cpp
│   │   ├── subcore.h
│   │   ├── subtoggle.cpp
│   │   ├── subtoggle.h
│   │   ├── sysprep.cpp
│   │   ├── unattend.txt
│   │   ├── users.cpp
│   │   ├── util.cpp
│   │   ├── util.h
│   │   ├── vermak.h
│   │   ├── warning.ico
│   │   └── webclient.bmp
│   ├── inc/
│   │   ├── conv.h
│   │   ├── logmsg.h
│   │   └── registry.h
│   ├── inf/
│   │   ├── ara/
│   │   │   └── tsoc.txt
│   │   ├── br/
│   │   │   └── tsoc.txt
│   │   ├── chs/
│   │   │   ├── tsoc.txt
│   │   │   └── tsocenc.txt
│   │   ├── cht/
│   │   │   ├── tsoc.txt
│   │   │   └── tsocenc.txt
│   │   ├── cs/
│   │   │   └── tsoc.txt
│   │   ├── da/
│   │   │   └── tsoc.txt
│   │   ├── daytona/
│   │   │   ├── arainf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── brinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── chsinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── chtinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── csinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── dainf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── elinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── esinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── fiinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── frinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── gerinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── hebinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── huinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── itinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── jpninf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── korinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── nlinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── noinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── plinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── psuinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── ptinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── ruinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── svinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── trinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── tstinf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── usainf/
│   │   │   │   ├── ads/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dtc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── per/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pro/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── srv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── el/
│   │   │   └── tsoc.txt
│   │   ├── es/
│   │   │   └── tsoc.txt
│   │   ├── fi/
│   │   │   └── tsoc.txt
│   │   ├── fr/
│   │   │   └── tsoc.txt
│   │   ├── ger/
│   │   │   └── tsoc.txt
│   │   ├── heb/
│   │   │   └── tsoc.txt
│   │   ├── hu/
│   │   │   └── tsoc.txt
│   │   ├── it/
│   │   │   └── tsoc.txt
│   │   ├── jpn/
│   │   │   ├── tsoc.txt
│   │   │   └── tsocenc.txt
│   │   ├── kor/
│   │   │   ├── tsoc.txt
│   │   │   └── tsocenc.txt
│   │   ├── nl/
│   │   │   └── tsoc.txt
│   │   ├── no/
│   │   │   └── tsoc.txt
│   │   ├── pl/
│   │   │   └── tsoc.txt
│   │   ├── pt/
│   │   │   └── tsoc.txt
│   │   ├── ru/
│   │   │   └── tsoc.txt
│   │   ├── sv/
│   │   │   └── tsoc.txt
│   │   ├── tr/
│   │   │   └── tsoc.txt
│   │   ├── usa/
│   │   │   ├── tsoc.txt
│   │   │   └── tsocenc.txt
│   │   ├── dirs
│   │   ├── makefile.inc
│   │   ├── sources.inc
│   │   └── tsoc.inx
│   ├── isinstallmode/
│   │   ├── isinst.c
│   │   ├── makefile
│   │   └── sources
│   ├── ists/
│   │   ├── ists.c
│   │   ├── ists.c.1922compatible
│   │   ├── ists.cpp
│   │   ├── makefile
│   │   └── sources
│   ├── lib/
│   │   ├── ansi/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── unicode/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── logmsg.cpp
│   │   ├── registry.cpp
│   │   ├── sources.inc
│   │   └── stdafx.h
│   ├── nttype/
│   │   ├── makefile
│   │   ├── nttype.cpp
│   │   └── sources
│   ├── service/
│   │   ├── logmsg.cpp
│   │   ├── logmsg.h
│   │   ├── makefile
│   │   ├── service.cpp
│   │   └── sources
│   ├── tools/
│   │   ├── un.bat
│   │   └── un.txt
│   ├── tsdiag/
│   │   ├── dll/
│   │   │   ├── dlldata.c
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── drdetect.cpp
│   │   │   ├── event.cpp
│   │   │   ├── makefile
│   │   │   ├── ping.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── suite.cpp
│   │   │   ├── suite.h
│   │   │   ├── suites.cpp
│   │   │   ├── suites.h
│   │   │   ├── test.cpp
│   │   │   ├── test.h
│   │   │   ├── testdata.cpp
│   │   │   ├── testdata.h
│   │   │   ├── timebomb.cpp
│   │   │   ├── tscert.cpp
│   │   │   ├── tsdgns.cpp
│   │   │   ├── tsdgns.h
│   │   │   ├── tsdiag.cpp
│   │   │   ├── tsdiag.def
│   │   │   ├── tsdiag.idl
│   │   │   ├── tsdiag.rc
│   │   │   ├── tsdiagnosis.rgs
│   │   │   ├── tst.h
│   │   │   ├── tstst.cpp
│   │   │   ├── tstst.h
│   │   │   └── vermak.h
│   │   ├── evntutl/
│   │   │   ├── dlldata.c
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── event.cpp
│   │   │   ├── event.h
│   │   │   ├── event.rgs
│   │   │   ├── events.cpp
│   │   │   ├── events.h
│   │   │   ├── events.rgs
│   │   │   ├── evntutl.cpp
│   │   │   ├── evntutl.def
│   │   │   ├── evntutl.h
│   │   │   ├── evntutl.idl
│   │   │   ├── evntutl.rc
│   │   │   ├── log.cpp
│   │   │   ├── log.h
│   │   │   ├── log.rgs
│   │   │   ├── logs.cpp
│   │   │   ├── logs.h
│   │   │   ├── logs.rgs
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── types.h
│   │   │   ├── view.cpp
│   │   │   ├── view.h
│   │   │   └── view.rgs
│   │   └── dirs
│   ├── tstst/
│   │   ├── audio.cpp
│   │   ├── conv.h
│   │   ├── drdetect.cpp
│   │   ├── event.cpp
│   │   ├── makefile
│   │   ├── sources
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── timebomb.cpp
│   │   ├── tscert.cpp
│   │   ├── tstst.cpp
│   │   ├── tstst.rc
│   │   └── vermak.h
│   └── dirs
├── sld/
│   ├── makefile
│   ├── sources
│   ├── terminal_server_application_compatibility_files_server.htm
│   ├── terminal_server_application_compatibility_files_server_{ba5e2ebd-1ed5-4d76-a504-ae0bae8ed280}.sld
│   ├── terminal_server_appserver_ads.htm
│   ├── terminal_server_appserver_ads_{dbe24594-e3a6-49b2-bada-fe69ef131066}.sld
│   ├── terminal_server_client.htm
│   ├── terminal_server_client_{4d8a1ff7-c278-4de3-b77f-ff4ee373a1cf}.sld
│   ├── terminal_server_legacyclient.htm
│   ├── terminal_server_legacyclient_{46e54d1c-e7fb-4196-b2e6-cf143fb7018b}.sld
│   ├── terminal_server_remoteadmin_ads.htm
│   ├── terminal_server_remoteadmin_ads_{84285254-ec55-46d3-ae62-90223f8a754c}.sld
│   ├── terminal_server_remotedesktop_pro.htm
│   ├── terminal_server_remotedesktop_pro_{02d65f3f-9197-473e-94f4-9d1f3e130144}.sld
│   ├── terminal_server_user_manager_extension.htm
│   ├── terminal_server_user_manager_extension_{6e1eba88-b9f9-495c-8b22-99d5df3d8002}.sld
│   ├── terminal_services_client_activex_core.htm
│   ├── terminal_services_client_activex_core_{8bbaacaa-a950-4fa1-9126-78c5eac63cc3}.sld
│   ├── terminal_services_core.htm
│   ├── terminal_services_core_management_tools_pro.htm
│   ├── terminal_services_core_management_tools_pro_{e3893e1b-89bf-473a-81b4-a2fb4f464676}.sld
│   ├── terminal_services_core_management_tools_server.htm
│   ├── terminal_services_core_management_tools_server_{c520819b-f0c9-450e-8d07-e1ca3f48449f}.sld
│   ├── terminal_services_core_{ae16ebe3-3f05-4431-ba9e-b3f98bc5130c}.sld
│   ├── terminal_services_remote_control_component.htm
│   ├── terminal_services_remote_control_component_{8ba899ce-2c15-4178-a4f2-818ee1eb9728}.sld
│   ├── terminal_services_remote_management_and_command_line_tools_for_pro_per.htm
│   ├── terminal_services_remote_management_and_command_line_tools_for_pro_per_{1cd4b8cb-19da-40b1-a651-1ff72d0217a1}.sld
│   ├── terminal_services_remote_management_and_command_line_tools_for_xp_server.htm
│   ├── terminal_services_remote_management_and_command_line_tools_for_xp_server_{5b942acd-0241-45f3-91e1-5806d6d686c0}.sld
│   ├── terminal_services_runtime._{16ff4b19-8b76-4826-a6b6-44ee260779ac}.sld
│   ├── terminal_services_runtime.htm
│   ├── terminal_services_web_control_core.htm
│   ├── terminal_services_web_control_core_{ee1fdcd2-a6ee-441f-849b-5a4c23b250ee}.sld
│   ├── terminal_services_web_control_extension.htm
│   ├── terminal_services_web_control_extension_{fb198499-5347-4f2c-bd79-95c388c9a2c0}.sld
│   ├── terminal_services_wmi_provider.htm
│   ├── terminal_services_wmi_provider_{d6b118c7-07a0-4bc1-b256-f613212a9381}.sld
│   ├── windows_product_activation_notification.sld
│   ├── windows_product_activation_slp.sld
│   └── windows_product_activation_wmi_provider.sld
├── syslib/
│   ├── cpmutil.c
│   ├── data.c
│   ├── deldir.c
│   ├── dirwalk.c
│   ├── dumpsd.c
│   ├── execclt.c
│   ├── file.c
│   ├── inimap.c
│   ├── makefile
│   ├── makefile.inc
│   ├── registry.c
│   ├── report.c
│   ├── security.c
│   ├── security.h
│   ├── secutil.c
│   ├── sources
│   └── winsta.c
├── tsappcmp/
│   ├── allusrsm.c
│   ├── compatfl.c
│   ├── compatfl.h
│   ├── inimap.c
│   ├── inipath.c
│   ├── inipath.h
│   ├── keynode.cpp
│   ├── keynode.h
│   ├── makefile
│   ├── msihooks.cpp
│   ├── objrules.c
│   ├── objrules.h
│   ├── precomp.h
│   ├── register.c
│   ├── regmap.c
│   ├── regmap.h
│   ├── sources
│   ├── tsappcmp.c
│   ├── tsappcmp.def
│   ├── tsappcmp.rc
│   ├── valinfo.cpp
│   └── valinfo.h
├── tscert/
│   ├── inc/
│   │   ├── certvfy.inc
│   │   ├── privblob.h
│   │   ├── privblob.h.ts4
│   │   ├── pubblob.h
│   │   └── pubblob.h.ts4
│   ├── tscrtadd/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tscrtadd.c
│   │   └── tscrtadd.rc
│   ├── tscrtdel/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tscrtdel.c
│   │   └── tscrtdel.rc
│   ├── tscrtini/
│   │   ├── makefile
│   │   ├── privblob.h
│   │   ├── pubblob.h
│   │   ├── sources
│   │   ├── tscrtini.c
│   │   └── tscrtini.rc
│   ├── tscrtvfy/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tscrtvfy.c
│   │   └── tscrtvfy.rc
│   └── dirs
├── tsuserex/
│   ├── configdlg.cpp
│   ├── configdlg.h
│   ├── interfaces.cpp
│   ├── interfaces.h
│   ├── interfaces.rgs
│   ├── logmsg.cpp
│   ├── logmsg.h
│   ├── makefile
│   ├── maksassert.cpp
│   ├── maksassert.h
│   ├── register.cpp
│   ├── register.h
│   ├── registry.cpp
│   ├── registry.h
│   ├── resource.h
│   ├── resource.hm
│   ├── sources
│   ├── stdafx.cpp
│   ├── stdafx.h
│   ├── tsuserex.cpp
│   ├── tsuserex.def
│   ├── tsuserex.hlp
│   ├── tsuserex.idl
│   ├── tsuserex.rc
│   ├── tsusrsht.cpp
│   └── tsusrsht.h
├── tsutil/
│   ├── acl.c
│   ├── aclnt.c
│   ├── lsa.c
│   ├── makefile
│   ├── misc.c
│   ├── precomp.h
│   ├── sources
│   ├── string.c
│   ├── stringnt.c
│   ├── tsutil.c
│   ├── user.c
│   └── usernt.c
├── wince/
│   ├── cecommon/
│   │   ├── autohide.cpp
│   │   ├── build.log
│   │   ├── cecommon.c
│   │   ├── genguid.cpp
│   │   ├── genguid2.cpp
│   │   ├── llinfo.h
│   │   ├── makefile
│   │   ├── sources
│   │   ├── tdiinfo.h
│   │   ├── tdistat.h
│   │   ├── winhelp.cpp
│   │   └── wscntl.h
│   ├── docs/
│   │   └── termservclient.htm
│   ├── inc/
│   │   ├── euiint.h
│   │   ├── llinfo.h
│   │   ├── rc4.h
│   │   ├── tdiinfo.h
│   │   ├── tdistat.h
│   │   ├── wsasync.h
│   │   └── wscntl.h
│   ├── wsasync/
│   │   ├── makefile
│   │   ├── sources
│   │   ├── wsasync.c
│   │   └── wsasync.def
│   ├── build.txt
│   ├── dirs
│   └── wince.cmd
├── winsta/
│   ├── client/
│   │   ├── icarpc.c
│   │   ├── lcrpc-c.c
│   │   ├── lscore.c
│   │   ├── makefile
│   │   ├── server.c
│   │   ├── sources
│   │   ├── tsrpc-c.c
│   │   ├── winbreak.c
│   │   ├── winping.c
│   │   ├── winsta.c
│   │   ├── winsta.def
│   │   └── winsta.rc
│   ├── idl/
│   │   ├── sessdir/
│   │   │   ├── itssd.idl
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   └── tssduuid.cpp
│   │   └── dirs
│   ├── inc/
│   │   └── wsxmgr.h
│   ├── lscore/
│   │   ├── concurrent.cpp
│   │   ├── concurrent.h
│   │   ├── lcreg.cpp
│   │   ├── lcreg.h
│   │   ├── lcrpcint.cpp
│   │   ├── lcrpcint.h
│   │   ├── lctrace.cpp
│   │   ├── lctrace.h
│   │   ├── lscore.cpp
│   │   ├── lscore.h
│   │   ├── lscorep.cpp
│   │   ├── lscorep.h
│   │   ├── makefile
│   │   ├── perseat.cpp
│   │   ├── perseat.h
│   │   ├── policy.cpp
│   │   ├── policy.h
│   │   ├── pollist.cpp
│   │   ├── pollist.h
│   │   ├── precomp.h
│   │   ├── pts.cpp
│   │   ├── pts.h
│   │   ├── ra.cpp
│   │   ├── ra.h
│   │   ├── session.h
│   │   ├── sources
│   │   ├── util.cpp
│   │   └── util.h
│   ├── rpc/
│   │   ├── lcimport.h
│   │   ├── lcimport.idl
│   │   ├── lcrpc.acf
│   │   ├── lcrpc.idl
│   │   ├── makefile
│   │   └── sources
│   ├── server/
│   │   ├── acl.c
│   │   ├── audit.c
│   │   ├── channel.c
│   │   ├── conntfy.c
│   │   ├── conntfy.h
│   │   ├── helpasst.cpp
│   │   ├── helpasst.h
│   │   ├── icaevent.mc
│   │   ├── icarpc.c
│   │   ├── icasrv.c
│   │   ├── icasrv.h
│   │   ├── icasrv.rc
│   │   ├── lcrpc-s.c
│   │   ├── makefile
│   │   ├── misc.c
│   │   ├── precomp.h
│   │   ├── registry.c
│   │   ├── regnw.c
│   │   ├── sessdir.cpp
│   │   ├── sessdir.h
│   │   ├── setuinfo.c
│   │   ├── shadow.c
│   │   ├── sources
│   │   ├── termsrv.def
│   │   ├── timer.c
│   │   ├── translation_required
│   │   ├── tsrpc-s.c
│   │   ├── version.c
│   │   ├── wait.c
│   │   ├── winget.c
│   │   ├── wininit.c
│   │   ├── winset.c
│   │   ├── winsta.c
│   │   ├── wstlpc.c
│   │   ├── wstrpc.c
│   │   └── wsxmgr.c
│   ├── tsremdsk/
│   │   ├── makefile
│   │   ├── sources
│   │   └── tsremdsk.cpp
│   ├── dirs
│   ├── import.h
│   ├── import.idl
│   ├── makefil0
│   ├── rpcwire.c
│   ├── rpcwire.h
│   ├── tsrpc.acf
│   └── tsrpc.idl
├── wmi/
│   ├── tscfgwmi/
│   │   ├── assertbreak.h
│   │   ├── assoc.cpp
│   │   ├── assoc.h
│   │   ├── binding.cpp
│   │   ├── binding.h
│   │   ├── conv.h
│   │   ├── logmsg.cpp
│   │   ├── logmsg.h
│   │   ├── maindll.cpp
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── maksassert.cpp
│   │   ├── maksassert.h
│   │   ├── precomp.h
│   │   ├── registry.cpp
│   │   ├── registry.h
│   │   ├── resource.h
│   │   ├── smartptr.h
│   │   ├── sources
│   │   ├── stdafx.h
│   │   ├── terminal.cpp
│   │   ├── terminal.h
│   │   ├── terminal.rc
│   │   ├── trace.cpp
│   │   ├── trace.h
│   │   ├── tscfgwmi.def
│   │   ├── tscfgwmi.mof
│   │   ├── winstation.cpp
│   │   └── winstation.h
│   └── dirs
├── wtsapi/
│   ├── config.c
│   ├── makefile
│   ├── process.c
│   ├── server.c
│   ├── session.c
│   ├── sources
│   ├── virtual.c
│   ├── wtsapi32.c
│   ├── wtsapi32.def
│   └── wtsapi32.rc
├── dirs
└── project.mk
```
