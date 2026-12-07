# multimedia/

Multimedia has API/runtime, hardware, codecs/filters, streaming and sample/packaging branches. Kernel streaming/device drivers also live in [`drivers/ksfilter`](../../drivers/ksfilter), [`drivers/wdm`](../../drivers/wdm), and display/windowing in [`windows/core`](../../windows/core). [`multimedia/dirs`](../../multimedia/dirs) selects components/architectures; browse [all nested multimedia paths](../catalog/multimedia.md).

For the detailed component guide, see [agents/components/multimedia.md](../agents/components/multimedia.md). The tree below lists this directory recursively (files and subdirectories), in a `tree /f`-style view.

## Recursive file tree

```text
multimedia/
├── danim/
│   ├── doc/
│   │   ├── default/
│   │   │   ├── default.htm
│   │   │   ├── demoroot.htm
│   │   │   └── repl.htm
│   │   ├── homepage/
│   │   │   ├── back.gif
│   │   │   ├── bright.bmp
│   │   │   ├── bug.avr
│   │   │   ├── chink.wav
│   │   │   ├── dim.bmp
│   │   │   ├── homepage.avr
│   │   │   ├── homepage.htm
│   │   │   ├── intro.gif
│   │   │   ├── intro1.gif
│   │   │   ├── loop2.wav
│   │   │   ├── refer.gif
│   │   │   ├── refer1.gif
│   │   │   ├── samp1.gif
│   │   │   ├── schwoop.wav
│   │   │   ├── starloop.wav
│   │   │   ├── tbutton.bmp
│   │   │   ├── title.bmp
│   │   │   ├── title0.gif
│   │   │   ├── title1.gif
│   │   │   ├── title2.gif
│   │   │   ├── title3.gif
│   │   │   ├── title4.gif
│   │   │   ├── title5.gif
│   │   │   ├── title6.gif
│   │   │   ├── title7.gif
│   │   │   ├── title8.gif
│   │   │   ├── title9.gif
│   │   │   ├── titlein.wav
│   │   │   ├── tutor.gif
│   │   │   └── tutor1.gif
│   │   ├── spec/
│   │   │   ├── old/
│   │   │   │   ├── alpha10.gif
│   │   │   │   ├── alpha9.gif
│   │   │   │   ├── avrml.htm
│   │   │   │   ├── avrml.sgm
│   │   │   │   ├── avrml001.htm
│   │   │   │   ├── avrml002.htm
│   │   │   │   ├── avrml003.htm
│   │   │   │   ├── beta10.gif
│   │   │   │   ├── beta9.gif
│   │   │   │   ├── gamma10.gif
│   │   │   │   ├── gamma9.gif
│   │   │   │   ├── index.sgm
│   │   │   │   ├── intro.sgm
│   │   │   │   ├── pi.gif
│   │   │   │   ├── pi10.gif
│   │   │   │   ├── pic01.gif
│   │   │   │   ├── pic01.wmf
│   │   │   │   ├── pic02.gif
│   │   │   │   ├── pic02.wmf
│   │   │   │   ├── pic03.gif
│   │   │   │   ├── pic03.wmf
│   │   │   │   ├── pic04.gif
│   │   │   │   ├── pic04.wmf
│   │   │   │   ├── pic05.gif
│   │   │   │   ├── pic05.wmf
│   │   │   │   ├── pic06.gif
│   │   │   │   ├── pic06.wmf
│   │   │   │   ├── pic07.gif
│   │   │   │   ├── pic07.wmf
│   │   │   │   └── rbml-1.sgm
│   │   │   ├── intro.ps
│   │   │   ├── ref.doc
│   │   │   └── ref.ps
│   │   ├── nt5files.txt
│   │   └── sgmlmake.exe
│   ├── extinc/
│   │   ├── dxtdbg.h
│   │   ├── dxterror.h
│   │   ├── dxtguid.c
│   │   ├── dxtmpl.h
│   │   ├── dxtmsft.h
│   │   ├── dxtmsft.idl
│   │   ├── dxtmsft3.h
│   │   ├── dxtmsft3.idl
│   │   ├── dxtmsft3guid.h
│   │   ├── dxtmsftguid.h
│   │   ├── dxtrans.h
│   │   ├── dxtrans.idl
│   │   ├── dxtransguid.h
│   │   └── dxvector.h
│   ├── extlib/
│   │   └── i386/
│   │       └── libtess.lib
│   ├── setup/
│   │   ├── iexp/
│   │   │   └── install.exe
│   │   ├── setbldno/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── setbldno.c
│   │   ├── axa.cdf
│   │   ├── axa.inf
│   │   ├── axadbg.cdf
│   │   ├── axadbg.inf
│   │   ├── axaie4.inf
│   │   ├── bldsetup.bat
│   │   ├── daxa.inf
│   │   ├── dunaxa.inf
│   │   ├── ie40.cdf
│   │   ├── ixaxa.inf
│   │   ├── license.txt
│   │   ├── unaxa.inf
│   │   ├── unaxadbg.inf
│   │   └── unaxaie4.inf
│   ├── src/
│   │   ├── apeldbg/
│   │   │   ├── _apeldbg.h
│   │   │   ├── allochk.cpp
│   │   │   ├── apeldbg.def
│   │   │   ├── apeldbg.dlg
│   │   │   ├── apeldbg.h
│   │   │   ├── apeldbg.r
│   │   │   ├── assert.cpp
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── debugui.cpp
│   │   │   ├── ffail.cpp
│   │   │   ├── headers.h
│   │   │   ├── makefile
│   │   │   ├── pure.h
│   │   │   ├── pure_api.c
│   │   │   ├── resource.h
│   │   │   ├── simfail.cpp
│   │   │   ├── sources
│   │   │   ├── w4warn.h
│   │   │   └── win2mac.h
│   │   ├── apelutil/
│   │   │   ├── headers.h
│   │   │   ├── makefile
│   │   │   ├── msgfltr.cpp
│   │   │   └── sources
│   │   ├── appel/
│   │   │   ├── api/
│   │   │   │   ├── apigen.cpp
│   │   │   │   ├── apiprims.h
│   │   │   │   ├── conv.h
│   │   │   │   ├── crbasic.cpp
│   │   │   │   ├── crbvr.cpp
│   │   │   │   ├── crcb.cpp
│   │   │   │   ├── crcb.h
│   │   │   │   ├── crconv.cpp
│   │   │   │   ├── crdxxf.cpp
│   │   │   │   ├── crevent.cpp
│   │   │   │   ├── crimport.cpp
│   │   │   │   ├── crimport.h
│   │   │   │   ├── crspline.cpp
│   │   │   │   ├── crview.h
│   │   │   │   ├── crview_api.cpp
│   │   │   │   ├── ctx.h
│   │   │   │   ├── headers.h
│   │   │   │   ├── makefile
│   │   │   │   ├── misc.cpp
│   │   │   │   ├── pickable.cpp
│   │   │   │   ├── sources
│   │   │   │   └── switchers.cpp
│   │   │   ├── appdll/
│   │   │   │   ├── danim.def
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── backend/
│   │   │   │   ├── andornot.cpp
│   │   │   │   ├── apply.cpp
│   │   │   │   ├── array.cpp
│   │   │   │   ├── axapath.cpp
│   │   │   │   ├── basic.cpp
│   │   │   │   ├── bvr.cpp
│   │   │   │   ├── bvr.h
│   │   │   │   ├── callback.cpp
│   │   │   │   ├── comuntil.cpp
│   │   │   │   ├── cond.cpp
│   │   │   │   ├── const.cpp
│   │   │   │   ├── drect.cpp
│   │   │   │   ├── events.cpp
│   │   │   │   ├── events.h
│   │   │   │   ├── gc.cpp
│   │   │   │   ├── gc.h
│   │   │   │   ├── gci.h
│   │   │   │   ├── gcthread.cpp
│   │   │   │   ├── handle.cpp
│   │   │   │   ├── headers.h
│   │   │   │   ├── imprtnce.cpp
│   │   │   │   ├── jaxaimpl.cpp
│   │   │   │   ├── jaxaimpl.h
│   │   │   │   ├── listpair.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── movie.cpp
│   │   │   │   ├── movie.h
│   │   │   │   ├── moviebvr.cpp
│   │   │   │   ├── moviebvr.h
│   │   │   │   ├── ode.cpp
│   │   │   │   ├── perf.cpp
│   │   │   │   ├── perf.h
│   │   │   │   ├── pick.h
│   │   │   │   ├── pickevnt.cpp
│   │   │   │   ├── preference.cpp
│   │   │   │   ├── preference.h
│   │   │   │   ├── primop.cpp
│   │   │   │   ├── sndbvr.cpp
│   │   │   │   ├── sndbvr.h
│   │   │   │   ├── sources
│   │   │   │   ├── sprite.cpp
│   │   │   │   ├── sprite.h
│   │   │   │   ├── switcher.cpp
│   │   │   │   ├── timeline.cpp
│   │   │   │   ├── timeln.h
│   │   │   │   ├── timelni.h
│   │   │   │   ├── timetran.cpp
│   │   │   │   ├── timetran.h
│   │   │   │   ├── values.cpp
│   │   │   │   ├── values.h
│   │   │   │   └── wndevent.cpp
│   │   │   ├── comlib/
│   │   │   │   ├── chromeimg.cpp
│   │   │   │   ├── chromeimg.h
│   │   │   │   ├── headers.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── control/
│   │   │   │   ├── ctrl.cpp
│   │   │   │   ├── dactlevents.h
│   │   │   │   ├── dxactrl.h
│   │   │   │   ├── filter.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ctx/
│   │   │   │   ├── 2dalpha.cpp
│   │   │   │   ├── 2dchar.cpp
│   │   │   │   ├── 2dgradimg.cpp
│   │   │   │   ├── 2dmatte.cpp
│   │   │   │   ├── 2drender.cpp
│   │   │   │   ├── 2dtext.cpp
│   │   │   │   ├── aadev.cpp
│   │   │   │   ├── bground.cpp
│   │   │   │   ├── bufferl.cpp
│   │   │   │   ├── colorkeyedimage_render.cpp
│   │   │   │   ├── dagdi.cpp
│   │   │   │   ├── dddevice.cpp
│   │   │   │   ├── ddrender.cpp
│   │   │   │   ├── dsdev.cpp
│   │   │   │   ├── headers.h
│   │   │   │   ├── imgdev.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── meshmaker.cpp
│   │   │   │   ├── miscpref.cpp
│   │   │   │   ├── probe.cpp
│   │   │   │   ├── qmididev.cpp
│   │   │   │   ├── snddev.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── surfacemanager.cpp
│   │   │   │   ├── textctx.cpp
│   │   │   │   ├── treefunc.cpp
│   │   │   │   └── viewport.cpp
│   │   │   ├── guids/
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── headers.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── appelles/
│   │   │   │   │   ├── arith.h
│   │   │   │   │   ├── avrtypes.h
│   │   │   │   │   ├── axachstr.h
│   │   │   │   │   ├── axapair.h
│   │   │   │   │   ├── axaprims.h
│   │   │   │   │   ├── bbox2.h
│   │   │   │   │   ├── bbox3.h
│   │   │   │   │   ├── bspline.h
│   │   │   │   │   ├── camera.h
│   │   │   │   │   ├── color.h
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── dispdev.h
│   │   │   │   │   ├── envelope.h
│   │   │   │   │   ├── events.h
│   │   │   │   │   ├── gattr.h
│   │   │   │   │   ├── geom.h
│   │   │   │   │   ├── hacks.h
│   │   │   │   │   ├── image.h
│   │   │   │   │   ├── light.h
│   │   │   │   │   ├── linestyl.h
│   │   │   │   │   ├── matte.h
│   │   │   │   │   ├── memdebug.h
│   │   │   │   │   ├── mic.h
│   │   │   │   │   ├── montage.h
│   │   │   │   │   ├── path2.h
│   │   │   │   │   ├── quat.h
│   │   │   │   │   ├── readobj.h
│   │   │   │   │   ├── sound.h
│   │   │   │   │   ├── statics.h
│   │   │   │   │   ├── text.h
│   │   │   │   │   ├── valued.h
│   │   │   │   │   ├── vec2.h
│   │   │   │   │   ├── vec3.h
│   │   │   │   │   ├── xform.h
│   │   │   │   │   └── xform2.h
│   │   │   │   ├── headers.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── privinc/
│   │   │   │   ├── aadev.h
│   │   │   │   ├── aamidi.h
│   │   │   │   ├── backend.h
│   │   │   │   ├── basic.h
│   │   │   │   ├── bbox2i.h
│   │   │   │   ├── bbox3i.h
│   │   │   │   ├── bground.h
│   │   │   │   ├── bufferl.h
│   │   │   │   ├── cachdimg.h
│   │   │   │   ├── camerai.h
│   │   │   │   ├── cloud.h
│   │   │   │   ├── colori.h
│   │   │   │   ├── colorkeyedimage.h
│   │   │   │   ├── comutil.h
│   │   │   │   ├── cropdimg.h
│   │   │   │   ├── curves.h
│   │   │   │   ├── d3dutil.h
│   │   │   │   ├── dagdi.h
│   │   │   │   ├── dastllist.h
│   │   │   │   ├── dastlutility.h
│   │   │   │   ├── dastlvector.h
│   │   │   │   ├── dastream.h
│   │   │   │   ├── dddevice.h
│   │   │   │   ├── ddrender.h
│   │   │   │   ├── ddsimg.h
│   │   │   │   ├── ddsurf.h
│   │   │   │   ├── ddutil.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── dibimage.h
│   │   │   │   ├── discimg.h
│   │   │   │   ├── dispdevi.h
│   │   │   │   ├── dmusic.h
│   │   │   │   ├── drect.h
│   │   │   │   ├── dsdev.h
│   │   │   │   ├── dxmatl.h
│   │   │   │   ├── dxxf.h
│   │   │   │   ├── error.h
│   │   │   │   ├── except.h
│   │   │   │   ├── fileutil.h
│   │   │   │   ├── frontend.h
│   │   │   │   ├── gendev.h
│   │   │   │   ├── geometry.h
│   │   │   │   ├── geomi.h
│   │   │   │   ├── geomimg.h
│   │   │   │   ├── gradimg.h
│   │   │   │   ├── heaper.h
│   │   │   │   ├── helpaa.h
│   │   │   │   ├── helpds.h
│   │   │   │   ├── helpm.h
│   │   │   │   ├── helpq.h
│   │   │   │   ├── helps.h
│   │   │   │   ├── hresinfo.h
│   │   │   │   ├── htimer.h
│   │   │   │   ├── imagei.h
│   │   │   │   ├── imgdev.h
│   │   │   │   ├── importgeo.h
│   │   │   │   ├── ipc.h
│   │   │   │   ├── lighti.h
│   │   │   │   ├── linei.h
│   │   │   │   ├── mattei.h
│   │   │   │   ├── matteimg.h
│   │   │   │   ├── matutil.h
│   │   │   │   ├── meshmaker.h
│   │   │   │   ├── mici.h
│   │   │   │   ├── midi.h
│   │   │   │   ├── miscpref.h
│   │   │   │   ├── movieimg.h
│   │   │   │   ├── mutex.h
│   │   │   │   ├── opt.h
│   │   │   │   ├── overimg.h
│   │   │   │   ├── path.h
│   │   │   │   ├── path2i.h
│   │   │   │   ├── pcm.h
│   │   │   │   ├── pervasiv.h
│   │   │   │   ├── polygon.h
│   │   │   │   ├── privpref.h
│   │   │   │   ├── probe.h
│   │   │   │   ├── qdev.h
│   │   │   │   ├── qmidi.h
│   │   │   │   ├── quati.h
│   │   │   │   ├── registry.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rmvisgeo.h
│   │   │   │   ├── scores.h
│   │   │   │   ├── server.h
│   │   │   │   ├── snddev.h
│   │   │   │   ├── sndfile.h
│   │   │   │   ├── solidimg.h
│   │   │   │   ├── soundi.h
│   │   │   │   ├── spritethread.h
│   │   │   │   ├── stlsubst.h
│   │   │   │   ├── storeobj.h
│   │   │   │   ├── stquartz.h
│   │   │   │   ├── stream.h
│   │   │   │   ├── surfacemanager.h
│   │   │   │   ├── textctx.h
│   │   │   │   ├── texti.h
│   │   │   │   ├── textimg.h
│   │   │   │   ├── tls.h
│   │   │   │   ├── transimg.h
│   │   │   │   ├── urlbuf.h
│   │   │   │   ├── urlimage.h
│   │   │   │   ├── util.h
│   │   │   │   ├── vec2i.h
│   │   │   │   ├── vec3i.h
│   │   │   │   ├── vecutil.h
│   │   │   │   ├── viewport.h
│   │   │   │   ├── xform2i.h
│   │   │   │   └── xformi.h
│   │   │   ├── retained/
│   │   │   │   ├── rmsound/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sndbvr.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── spritethread.cpp
│   │   │   │   └── dirs
│   │   │   ├── rsrc/
│   │   │   │   ├── danim.rc
│   │   │   │   ├── danim.rcv
│   │   │   │   ├── dxactrl.bmp
│   │   │   │   ├── dxactrl.rgs
│   │   │   │   ├── dxactrlw.bmp
│   │   │   │   ├── dxactrlw.rgs
│   │   │   │   ├── error.bmp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── server/
│   │   │   │   ├── exc/
│   │   │   │   │   ├── headers.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── noexc/
│   │   │   │   │   ├── headers.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── axasrv.h
│   │   │   │   ├── bvrclas0.cpp
│   │   │   │   ├── bvrclas1.cpp
│   │   │   │   ├── bvrclas2.cpp
│   │   │   │   ├── bvrti.cpp
│   │   │   │   ├── bvrtypes.cpp
│   │   │   │   ├── bvrtypes.h
│   │   │   │   ├── cbvr.cpp
│   │   │   │   ├── cbvr.h
│   │   │   │   ├── cdrawsur.cpp
│   │   │   │   ├── comcb.cpp
│   │   │   │   ├── comcb.h
│   │   │   │   ├── comconv.cpp
│   │   │   │   ├── comconv.h
│   │   │   │   ├── comobj0.cpp
│   │   │   │   ├── comobj1.cpp
│   │   │   │   ├── comobj2.cpp
│   │   │   │   ├── context.cpp
│   │   │   │   ├── context.h
│   │   │   │   ├── crview.cpp
│   │   │   │   ├── cview.cpp
│   │   │   │   ├── cview.h
│   │   │   │   ├── daviewevents.h
│   │   │   │   ├── dirs
│   │   │   │   ├── drawctx.cpp
│   │   │   │   ├── drawsurf.h
│   │   │   │   ├── engine.h
│   │   │   │   ├── eventq.cpp
│   │   │   │   ├── eventq.h
│   │   │   │   ├── events.cpp
│   │   │   │   ├── impgeom.cpp
│   │   │   │   ├── impimage.cpp
│   │   │   │   ├── impmovie.cpp
│   │   │   │   ├── import.cpp
│   │   │   │   ├── import.h
│   │   │   │   ├── impprim.cpp
│   │   │   │   ├── impprim.h
│   │   │   │   ├── impsound.cpp
│   │   │   │   ├── oleobj.cpp
│   │   │   │   ├── pickq.cpp
│   │   │   │   ├── pickq.h
│   │   │   │   ├── primmth0.h
│   │   │   │   ├── primmth1.h
│   │   │   │   ├── primmth2.h
│   │   │   │   ├── propanim.cpp
│   │   │   │   ├── propanim.h
│   │   │   │   ├── results.cpp
│   │   │   │   ├── results.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── srvprims.h
│   │   │   │   ├── statics.cpp
│   │   │   │   ├── statics.h
│   │   │   │   ├── statics2.cpp
│   │   │   │   ├── view.cpp
│   │   │   │   └── view.h
│   │   │   ├── utils/
│   │   │   │   ├── _netio.h
│   │   │   │   ├── axant5.inf
│   │   │   │   ├── constant.cpp
│   │   │   │   ├── crc.cpp
│   │   │   │   ├── d3dutil.cpp
│   │   │   │   ├── dastream.cpp
│   │   │   │   ├── ddsurf.cpp
│   │   │   │   ├── ddutil.cpp
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── except.cpp
│   │   │   │   ├── geometry.cpp
│   │   │   │   ├── headers.h
│   │   │   │   ├── helpaa.cpp
│   │   │   │   ├── helpdm.cpp
│   │   │   │   ├── helpds.cpp
│   │   │   │   ├── helpm.cpp
│   │   │   │   ├── helpq.cpp
│   │   │   │   ├── helps.cpp
│   │   │   │   ├── hresinfo.cpp
│   │   │   │   ├── htimer.cpp
│   │   │   │   ├── imgutil.cpp
│   │   │   │   ├── init.cpp
│   │   │   │   ├── ipc.cpp
│   │   │   │   ├── loadgif.cpp
│   │   │   │   ├── loadjpeg.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mutex.cpp
│   │   │   │   ├── path.cpp
│   │   │   │   ├── privpref.cpp
│   │   │   │   ├── registry.cpp
│   │   │   │   ├── sndfile.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stlsubst.cpp
│   │   │   │   ├── storage.cpp
│   │   │   │   ├── storeobj.cpp
│   │   │   │   ├── timer.cpp
│   │   │   │   ├── timer.h
│   │   │   │   ├── urlbuf.cpp
│   │   │   │   └── util.cpp
│   │   │   ├── values/
│   │   │   │   ├── geom/
│   │   │   │   │   ├── billboard.cpp
│   │   │   │   │   ├── fullattr.cpp
│   │   │   │   │   ├── fullattr.h
│   │   │   │   │   ├── gattr.cpp
│   │   │   │   │   ├── geom.cpp
│   │   │   │   │   ├── headers.h
│   │   │   │   │   ├── light.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pickgeom.cpp
│   │   │   │   │   ├── rmvisgeo.cpp
│   │   │   │   │   ├── shadow.cpp
│   │   │   │   │   ├── soundgeo.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── trimesh.cpp
│   │   │   │   │   ├── txtrgeom.cpp
│   │   │   │   │   └── xfile.cpp
│   │   │   │   ├── image/
│   │   │   │   │   ├── cachdimg.cpp
│   │   │   │   │   ├── colorkeyedimage.cpp
│   │   │   │   │   ├── cropdimg.cpp
│   │   │   │   │   ├── ddsimg.cpp
│   │   │   │   │   ├── dibimage.cpp
│   │   │   │   │   ├── discimg.cpp
│   │   │   │   │   ├── dxxf.cpp
│   │   │   │   │   ├── geomimg.cpp
│   │   │   │   │   ├── gradimg.cpp
│   │   │   │   │   ├── hatchimg.cpp
│   │   │   │   │   ├── headers.h
│   │   │   │   │   ├── imagei.cpp
│   │   │   │   │   ├── lineimg.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── matteimg.cpp
│   │   │   │   │   ├── montage.cpp
│   │   │   │   │   ├── movieimg.cpp
│   │   │   │   │   ├── opaqeimg.cpp
│   │   │   │   │   ├── overimg.cpp
│   │   │   │   │   ├── pickimg.cpp
│   │   │   │   │   ├── plugimg.cpp
│   │   │   │   │   ├── quality.cpp
│   │   │   │   │   ├── solidimg.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── textimg.cpp
│   │   │   │   │   ├── tiledimg.cpp
│   │   │   │   │   ├── transimg.cpp
│   │   │   │   │   ├── urlimage.cpp
│   │   │   │   │   └── xformclrimg.cpp
│   │   │   │   ├── misc/
│   │   │   │   │   ├── 4x4xform.cpp
│   │   │   │   │   ├── arith.cpp
│   │   │   │   │   ├── axachstr.cpp
│   │   │   │   │   ├── axapair.cpp
│   │   │   │   │   ├── bbox2i.cpp
│   │   │   │   │   ├── bbox3i.cpp
│   │   │   │   │   ├── camera.cpp
│   │   │   │   │   ├── cloud.cpp
│   │   │   │   │   ├── color.cpp
│   │   │   │   │   ├── fontstyl.cpp
│   │   │   │   │   ├── linestyl.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── matte.cpp
│   │   │   │   │   ├── matutil.cpp
│   │   │   │   │   ├── path2.cpp
│   │   │   │   │   ├── polygon.cpp
│   │   │   │   │   ├── quati.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spline.cpp
│   │   │   │   │   ├── text.cpp
│   │   │   │   │   ├── vec2.cpp
│   │   │   │   │   ├── vec3.cpp
│   │   │   │   │   ├── vecutil.cpp
│   │   │   │   │   ├── xform2.cpp
│   │   │   │   │   └── xformi.cpp
│   │   │   │   ├── sound/
│   │   │   │   │   ├── aamidi.cpp
│   │   │   │   │   ├── dmusic.cpp
│   │   │   │   │   ├── dsound.cpp
│   │   │   │   │   ├── geosound.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mic.cpp
│   │   │   │   │   ├── midi.cpp
│   │   │   │   │   ├── qmidi.cpp
│   │   │   │   │   ├── sattr.cpp
│   │   │   │   │   ├── sound.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stquartz.cpp
│   │   │   │   │   ├── stream.cpp
│   │   │   │   │   └── tmpguid.cpp
│   │   │   │   ├── dirs
│   │   │   │   └── project.inc
│   │   │   ├── dirs
│   │   │   ├── makefile
│   │   │   ├── master.mak
│   │   │   └── project.inc
│   │   ├── dalibc/
│   │   │   ├── daheap.h
│   │   │   ├── dainit.cpp
│   │   │   ├── delete.cpp
│   │   │   ├── dllmain.cpp
│   │   │   ├── free.cpp
│   │   │   ├── headers.h
│   │   │   ├── makefile
│   │   │   ├── malloc.cpp
│   │   │   ├── memmove.cpp
│   │   │   ├── new.cpp
│   │   │   ├── purevirt.cpp
│   │   │   ├── realloc.cpp
│   │   │   ├── sources
│   │   │   ├── strfns.cpp
│   │   │   ├── sysinfo.cpp
│   │   │   └── xlock.cpp
│   │   ├── dalite/
│   │   │   ├── dll/
│   │   │   │   ├── dalite.def
│   │   │   │   ├── headers.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.cpp
│   │   │   ├── idl/
│   │   │   │   ├── dalite.idl
│   │   │   │   ├── headers.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── comutil.h
│   │   │   │   ├── dalatl.h
│   │   │   │   ├── headers.h
│   │   │   │   ├── resource.h
│   │   │   │   └── util.h
│   │   │   ├── rsrc/
│   │   │   │   ├── dalite.rc
│   │   │   │   ├── dalite.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── src/
│   │   │   │   ├── bvr.cpp
│   │   │   │   ├── bvr.h
│   │   │   │   ├── factory.cpp
│   │   │   │   ├── factory.h
│   │   │   │   ├── headers.h
│   │   │   │   ├── import.cpp
│   │   │   │   ├── import.h
│   │   │   │   ├── makefile
│   │   │   │   ├── seq.cpp
│   │   │   │   ├── seq.h
│   │   │   │   ├── singlebvr.cpp
│   │   │   │   ├── singlebvr.h
│   │   │   │   ├── sources
│   │   │   │   ├── track.cpp
│   │   │   │   ├── track.h
│   │   │   │   └── util.cpp
│   │   │   └── dirs
│   │   ├── daxctl/
│   │   │   ├── controls/
│   │   │   │   ├── enduser/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── ihbase/
│   │   │   │   │   ├── dmpguid/
│   │   │   │   │   │   ├── dmpguids.cpp
│   │   │   │   │   │   ├── dmpguids.mak
│   │   │   │   │   │   ├── makehdr.bat
│   │   │   │   │   │   └── pre_h.txt
│   │   │   │   │   ├── bvrcllbk.cpp
│   │   │   │   │   ├── bvrcllbk.h
│   │   │   │   │   ├── clocker.cpp
│   │   │   │   │   ├── clocker.h
│   │   │   │   │   ├── debug.cpp
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── ihbase.h
│   │   │   │   │   ├── iids.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── onload.cpp
│   │   │   │   │   ├── onload.h
│   │   │   │   │   ├── parser.cpp
│   │   │   │   │   ├── parser.h
│   │   │   │   │   ├── precomp.cpp
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stringid.h
│   │   │   │   │   ├── timemark.cpp
│   │   │   │   │   ├── timemark.h
│   │   │   │   │   ├── unreg.cpp
│   │   │   │   │   ├── unreg.h
│   │   │   │   │   ├── utils.cpp
│   │   │   │   │   └── utils.h
│   │   │   │   ├── mmctl/
│   │   │   │   │   ├── doc/
│   │   │   │   │   │   ├── mmctl.hlp
│   │   │   │   │   │   └── mmctl.rtf
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── appver.rc
│   │   │   │   │   │   ├── catid.h
│   │   │   │   │   │   ├── dllver.rc
│   │   │   │   │   │   ├── mmctl.h
│   │   │   │   │   │   ├── mmctlg.h
│   │   │   │   │   │   ├── mmctlver.h
│   │   │   │   │   │   ├── mmtimer.h
│   │   │   │   │   │   ├── ochelp.h
│   │   │   │   │   │   └── ocmisc.h
│   │   │   │   │   ├── src/
│   │   │   │   │   │   ├── ochelp/
│   │   │   │   │   │   │   ├── acpb.cpp
│   │   │   │   │   │   │   ├── advise.cpp
│   │   │   │   │   │   │   ├── allocspy.cpp
│   │   │   │   │   │   │   ├── allocspy.h
│   │   │   │   │   │   │   ├── apbos.cpp
│   │   │   │   │   │   │   ├── apbovp.cpp
│   │   │   │   │   │   │   ├── aph.cpp
│   │   │   │   │   │   │   ├── avio.cpp
│   │   │   │   │   │   │   ├── avioopb.cpp
│   │   │   │   │   │   │   ├── aviotmd.cpp
│   │   │   │   │   │   │   ├── border.cpp
│   │   │   │   │   │   │   ├── brush.cpp
│   │   │   │   │   │   │   ├── cci.cpp
│   │   │   │   │   │   │   ├── connect.cpp
│   │   │   │   │   │   │   ├── cus.cpp
│   │   │   │   │   │   │   ├── debug.cpp
│   │   │   │   │   │   │   ├── debug.h
│   │   │   │   │   │   │   ├── disphelp.cpp
│   │   │   │   │   │   │   ├── dispid.cpp
│   │   │   │   │   │   │   ├── dispiez.cpp
│   │   │   │   │   │   │   ├── dll.cpp
│   │   │   │   │   │   │   ├── enumverb.cpp
│   │   │   │   │   │   │   ├── enumverb.h
│   │   │   │   │   │   │   ├── factory.cpp
│   │   │   │   │   │   │   ├── findstr.cpp
│   │   │   │   │   │   │   ├── ftrace.h
│   │   │   │   │   │   │   ├── globals.cpp
│   │   │   │   │   │   │   ├── globals.h
│   │   │   │   │   │   │   ├── guid2tch.cpp
│   │   │   │   │   │   │   ├── helpmem.cpp
│   │   │   │   │   │   │   ├── hgci.cpp
│   │   │   │   │   │   │   ├── himetric.cpp
│   │   │   │   │   │   │   ├── lib.cpp
│   │   │   │   │   │   │   ├── lpbfs.cpp
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── msgwnd.cpp
│   │   │   │   │   │   │   ├── objsafe.cpp
│   │   │   │   │   │   │   ├── ole.cpp
│   │   │   │   │   │   │   ├── pc.cpp
│   │   │   │   │   │   │   ├── precomp.cpp
│   │   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   │   ├── prophelp.cpp
│   │   │   │   │   │   │   ├── pseudoev.cpp
│   │   │   │   │   │   │   ├── pvio.cpp
│   │   │   │   │   │   │   ├── pviol.cpp
│   │   │   │   │   │   │   ├── queryhit.cpp
│   │   │   │   │   │   │   ├── reg.cpp
│   │   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   │   ├── rvp.cpp
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   ├── typelib.cpp
│   │   │   │   │   │   │   ├── ucat.cpp
│   │   │   │   │   │   │   ├── ucopy.cpp
│   │   │   │   │   │   │   ├── unicode.cpp
│   │   │   │   │   │   │   ├── unkenum.cpp
│   │   │   │   │   │   │   ├── unkenum.h
│   │   │   │   │   │   │   ├── unklist.cpp
│   │   │   │   │   │   │   ├── unklist.h
│   │   │   │   │   │   │   ├── urlmon.cpp
│   │   │   │   │   │   │   ├── vpc.cpp
│   │   │   │   │   │   │   ├── vpi.cpp
│   │   │   │   │   │   │   └── wvp.cpp
│   │   │   │   │   │   └── dirs
│   │   │   │   │   └── dirs
│   │   │   │   ├── mmseq/
│   │   │   │   │   ├── actq.cpp
│   │   │   │   │   ├── actq.h
│   │   │   │   │   ├── caction.cpp
│   │   │   │   │   ├── caction.h
│   │   │   │   │   ├── cactset.cpp
│   │   │   │   │   ├── cactset.h
│   │   │   │   │   ├── dll.cpp
│   │   │   │   │   ├── enumobj.h
│   │   │   │   │   ├── enumseq.cpp
│   │   │   │   │   ├── enumseq.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mmseq.def
│   │   │   │   │   ├── purevirt.c
│   │   │   │   │   ├── rcstub32.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── seq.bmp
│   │   │   │   │   ├── seqctl.cpp
│   │   │   │   │   ├── seqctl.h
│   │   │   │   │   ├── seqevent.h
│   │   │   │   │   ├── seqinit.cpp
│   │   │   │   │   ├── seqinit.h
│   │   │   │   │   ├── seqmgr.cpp
│   │   │   │   │   ├── seqmgr.h
│   │   │   │   │   └── sources
│   │   │   │   ├── path/
│   │   │   │   │   ├── dll.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── path.bmp
│   │   │   │   │   ├── pathctl.cpp
│   │   │   │   │   ├── pathctl.def
│   │   │   │   │   ├── pathctl.h
│   │   │   │   │   ├── pathevnt.h
│   │   │   │   │   ├── pathinit.cpp
│   │   │   │   │   ├── pathinit.h
│   │   │   │   │   ├── purevirt.cpp
│   │   │   │   │   ├── rcstub32.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   └── sources
│   │   │   │   ├── sgrfx/
│   │   │   │   │   ├── dll.cpp
│   │   │   │   │   ├── grobj.cpp
│   │   │   │   │   ├── grobj.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── parser.cpp
│   │   │   │   │   ├── parser.h
│   │   │   │   │   ├── purevirt.cpp
│   │   │   │   │   ├── rcstub32.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── sgevent.h
│   │   │   │   │   ├── sginit.cpp
│   │   │   │   │   ├── sginit.h
│   │   │   │   │   ├── sgrfx.bmp
│   │   │   │   │   ├── sgrfx.cpp
│   │   │   │   │   ├── sgrfx.def
│   │   │   │   │   ├── sgrfx.h
│   │   │   │   │   └── sources
│   │   │   │   ├── sprite/
│   │   │   │   │   ├── dll.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── purevirt.cpp
│   │   │   │   │   ├── rcstub32.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.rc
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sprevent.h
│   │   │   │   │   ├── sprinit.cpp
│   │   │   │   │   ├── sprinit.h
│   │   │   │   │   ├── sprite.bmp
│   │   │   │   │   ├── sprite.cpp
│   │   │   │   │   ├── sprite.def
│   │   │   │   │   └── sprite.h
│   │   │   │   ├── daxctl.def
│   │   │   │   ├── dirs
│   │   │   │   ├── dll.cpp
│   │   │   │   ├── purevirt.cpp
│   │   │   │   ├── rcstub32.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── sources.inc
│   │   │   │   └── src
│   │   │   ├── inc/
│   │   │   │   ├── actclass.iid
│   │   │   │   ├── actdata.h
│   │   │   │   ├── auto_ptr.h
│   │   │   │   ├── avl.h
│   │   │   │   ├── bitfield.h
│   │   │   │   ├── builddef.h
│   │   │   │   ├── cbtree.h
│   │   │   │   ├── context.h
│   │   │   │   ├── cstring.h
│   │   │   │   ├── ctstr.h
│   │   │   │   ├── dds_bs.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── dispids.h
│   │   │   │   ├── dither.h
│   │   │   │   ├── dlgsup.h
│   │   │   │   ├── drg.h
│   │   │   │   ├── editres.h
│   │   │   │   ├── effect.h
│   │   │   │   ├── evbrs.h
│   │   │   │   ├── evbrspg.h
│   │   │   │   ├── filter.idl
│   │   │   │   ├── hash.h
│   │   │   │   ├── iacttran.h
│   │   │   │   ├── idcol.h
│   │   │   │   ├── idguids.h
│   │   │   │   ├── ienumid.h
│   │   │   │   ├── ihammer.h
│   │   │   │   ├── ihamvers.rc
│   │   │   │   ├── iidcol.h
│   │   │   │   ├── itimer.h
│   │   │   │   ├── itimer.iid
│   │   │   │   ├── mathwrap.h
│   │   │   │   ├── memlayer
│   │   │   │   ├── memlayer.h
│   │   │   │   ├── mmx.h
│   │   │   │   ├── otrig.h
│   │   │   │   ├── page.h
│   │   │   │   ├── params.h
│   │   │   │   ├── proputil.h
│   │   │   │   ├── quickie.h
│   │   │   │   ├── recsqrt.h
│   │   │   │   ├── servprov.h
│   │   │   │   ├── strconv.h
│   │   │   │   ├── strwrap.h
│   │   │   │   ├── surface.h
│   │   │   │   ├── transit.h
│   │   │   │   ├── typelib.h
│   │   │   │   ├── unknown.h
│   │   │   │   ├── urlarchv.h
│   │   │   │   ├── utils.h
│   │   │   │   ├── webdc.h
│   │   │   │   ├── webdc.idl
│   │   │   │   └── wndclass.h
│   │   │   ├── lib/
│   │   │   │   └── i386/
│   │   │   │       └── ftol.obj
│   │   │   ├── srcodl/
│   │   │   │   ├── daxpress.idl
│   │   │   │   ├── effects.odl
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── ieditres.odl
│   │   │   │   ├── makefile
│   │   │   │   ├── proctex.odl
│   │   │   │   └── sources
│   │   │   ├── util/
│   │   │   │   ├── bfid_rgb.h
│   │   │   │   ├── cstring.cpp
│   │   │   │   ├── ctstr.cpp
│   │   │   │   ├── dds_bs.cpp
│   │   │   │   ├── debug.cpp
│   │   │   │   ├── debug.rc
│   │   │   │   ├── dither.cpp
│   │   │   │   ├── dll.cpp
│   │   │   │   ├── drg.cpp
│   │   │   │   ├── idcol.cpp
│   │   │   │   ├── idguids.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mathwrap.cpp
│   │   │   │   ├── memlayer.cpp
│   │   │   │   ├── mmutils.def
│   │   │   │   ├── mmutilsa.def
│   │   │   │   ├── mmutilse.src
│   │   │   │   ├── mmx.cpp
│   │   │   │   ├── otrig.cpp
│   │   │   │   ├── proputil.cpp
│   │   │   │   ├── rcstub32.rc
│   │   │   │   ├── sources
│   │   │   │   ├── strconv.cpp
│   │   │   │   ├── strwrap.cpp
│   │   │   │   ├── surface.cpp
│   │   │   │   ├── urlarchv.cpp
│   │   │   │   ├── util.cpp
│   │   │   │   └── utilpre.h
│   │   │   ├── common.inc
│   │   │   └── dirs
│   │   ├── filters/
│   │   │   ├── capphandler/
│   │   │   │   ├── apphandler.cpp
│   │   │   │   ├── apphandler.h
│   │   │   │   ├── apphandler.rgs
│   │   │   │   ├── cacheapp.cpp
│   │   │   │   ├── cacheapp.def
│   │   │   │   ├── cacheapp.h
│   │   │   │   ├── cacheapp.idl
│   │   │   │   ├── cacheapp.rc
│   │   │   │   ├── cacheapp.tlb
│   │   │   │   ├── cacheapp_i.c
│   │   │   │   ├── cacheappps.def
│   │   │   │   ├── dlldata.c
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── lmauth/
│   │   │   │   ├── copyfile.cpp
│   │   │   │   ├── header.h
│   │   │   │   ├── makefile
│   │   │   │   ├── parse.x.cpp
│   │   │   │   ├── parse.x.def
│   │   │   │   ├── parse.x.reg
│   │   │   │   ├── simpread.cpp
│   │   │   │   ├── simpread.h
│   │   │   │   ├── source.cpp
│   │   │   │   ├── source.h
│   │   │   │   ├── sources
│   │   │   │   └── urlssrc.cpp
│   │   │   ├── lmrtrend/
│   │   │   │   ├── lmrtrend.cpp
│   │   │   │   ├── lmrtrend.def
│   │   │   │   ├── lmrtrend.h
│   │   │   │   ├── lmrtrend.rc
│   │   │   │   ├── lmrttype.h
│   │   │   │   ├── makefile
│   │   │   │   ├── ourcrt.cpp
│   │   │   │   ├── sources
│   │   │   │   └── urlcache.cpp
│   │   │   ├── strmbase/
│   │   │   │   ├── amfilter.cpp
│   │   │   │   ├── amfilter.h
│   │   │   │   ├── amvideo.cpp
│   │   │   │   ├── amvideo.h
│   │   │   │   ├── combase.cpp
│   │   │   │   ├── combase.h
│   │   │   │   ├── ctlutil.cpp
│   │   │   │   ├── ctlutil.h
│   │   │   │   ├── dllentry.cpp
│   │   │   │   ├── dllsetup.cpp
│   │   │   │   ├── dllsetup.h
│   │   │   │   ├── evcode.h
│   │   │   │   ├── fourcc.h
│   │   │   │   ├── ksuuids.h
│   │   │   │   ├── makefile
│   │   │   │   ├── measure.h
│   │   │   │   ├── msgthrd.h
│   │   │   │   ├── mtype.cpp
│   │   │   │   ├── mtype.h
│   │   │   │   ├── refclock.h
│   │   │   │   ├── reftime.h
│   │   │   │   ├── renbase.cpp
│   │   │   │   ├── renbase.h
│   │   │   │   ├── schedule.h
│   │   │   │   ├── seekpt.h
│   │   │   │   ├── sources
│   │   │   │   ├── streams.h
│   │   │   │   ├── uuids.h
│   │   │   │   ├── wxdebug.cpp
│   │   │   │   ├── wxdebug.h
│   │   │   │   ├── wxlist.cpp
│   │   │   │   ├── wxlist.h
│   │   │   │   ├── wxutil.cpp
│   │   │   │   └── wxutil.h
│   │   │   ├── synth/
│   │   │   │   ├── html-examples/
│   │   │   │   │   ├── collideloop.html
│   │   │   │   │   ├── collidetest.html
│   │   │   │   │   ├── onefnoise.html
│   │   │   │   │   ├── onefnoisecodec.html
│   │   │   │   │   ├── randomnoise.html
│   │   │   │   │   └── storm.html
│   │   │   │   ├── onef/
│   │   │   │   │   ├── filter.def
│   │   │   │   │   ├── filter.rc
│   │   │   │   │   ├── isynth.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── synth.cpp
│   │   │   │   │   ├── synth.def
│   │   │   │   │   ├── synth.h
│   │   │   │   │   ├── synth.inf
│   │   │   │   │   ├── synth.rc
│   │   │   │   │   ├── synth.sed
│   │   │   │   │   ├── synthprp.cpp
│   │   │   │   │   └── synthprp.h
│   │   │   │   └── dirs
│   │   │   ├── urlcache/
│   │   │   │   ├── makefile
│   │   │   │   ├── reftime.h
│   │   │   │   ├── sources
│   │   │   │   ├── url.cpp
│   │   │   │   ├── url.h
│   │   │   │   ├── urlcache.cpp
│   │   │   │   ├── urlcache.def
│   │   │   │   └── urlcache.rc
│   │   │   └── dirs
│   │   ├── include/
│   │   │   ├── apelutil.h
│   │   │   ├── avengine.h
│   │   │   ├── axadefs.h
│   │   │   ├── common.ver
│   │   │   ├── daatl.h
│   │   │   ├── dacomutil.h
│   │   │   ├── daerror.h
│   │   │   ├── dalibc.h
│   │   │   ├── dartapi.h
│   │   │   ├── dartapipriv.h
│   │   │   ├── dispids.h
│   │   │   ├── guids.h
│   │   │   ├── verhead.h
│   │   │   ├── version.h
│   │   │   ├── version.mak
│   │   │   └── vertail.h
│   │   ├── javacab/
│   │   │   ├── x86/
│   │   │   │   └── cabcopy.exe
│   │   │   ├── cabcopy.cpp
│   │   │   ├── cabcopy.rc
│   │   │   ├── cabcopy.res
│   │   │   ├── dajava.cab
│   │   │   ├── dajavac.cat
│   │   │   ├── dajavac.cdf
│   │   │   ├── faqjpm.doc
│   │   │   └── instructions.txt
│   │   ├── jaxa/
│   │   │   ├── apptriggeredevent.java
│   │   │   ├── arraybasebvr.java
│   │   │   ├── arraybvr.java
│   │   │   ├── bbox2bvr.java
│   │   │   ├── bbox3bvr.java
│   │   │   ├── behavior.java
│   │   │   ├── booleanbasebvr.java
│   │   │   ├── booleanbvr.java
│   │   │   ├── bvrcallback.java
│   │   │   ├── bvrcallbackcom.java
│   │   │   ├── bvrstorun.java
│   │   │   ├── callbacknotifier.java
│   │   │   ├── camerabvr.java
│   │   │   ├── colorbvr.java
│   │   │   ├── cycler.java
│   │   │   ├── dashstylebvr.java
│   │   │   ├── defaulterrreceiver.java
│   │   │   ├── dxmapplet.java
│   │   │   ├── dxmbaseevent.java
│   │   │   ├── dxmcanvas.java
│   │   │   ├── dxmcanvasbase.java
│   │   │   ├── dxmdebugcallback.java
│   │   │   ├── dxmdoc.bat
│   │   │   ├── dxmevent.java
│   │   │   ├── dxmexception.java
│   │   │   ├── dxmviewsitereporter.java
│   │   │   ├── endstylebvr.java
│   │   │   ├── enginesite.java
│   │   │   ├── errorandwarningreceiver.java
│   │   │   ├── eventcallbackobject.java
│   │   │   ├── fontstylebvr.java
│   │   │   ├── geometrybvr.java
│   │   │   ├── imagebasebvr.java
│   │   │   ├── imagebvr.java
│   │   │   ├── javaprim.bat
│   │   │   ├── joinstylebvr.java
│   │   │   ├── linestylebvr.java
│   │   │   ├── makecomm.inc
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mattebvr.java
│   │   │   ├── microphonebvr.java
│   │   │   ├── miscellany.java
│   │   │   ├── model.java
│   │   │   ├── modelmakerapplet.java
│   │   │   ├── modifiablebehavior.java
│   │   │   ├── montagebvr.java
│   │   │   ├── numberbasebvr.java
│   │   │   ├── numberbvr.java
│   │   │   ├── objectwrapper.java
│   │   │   ├── pairobject.java
│   │   │   ├── path2bvr.java
│   │   │   ├── pickablegeometry.java
│   │   │   ├── pickableimage.java
│   │   │   ├── point2bvr.java
│   │   │   ├── point3bvr.java
│   │   │   ├── preferences.java
│   │   │   ├── propertydispatcher.java
│   │   │   ├── soundbvr.java
│   │   │   ├── sources
│   │   │   ├── statics.java
│   │   │   ├── staticsbase.java
│   │   │   ├── stringbasebvr.java
│   │   │   ├── stringbvr.java
│   │   │   ├── transform2bvr.java
│   │   │   ├── transform3bvr.java
│   │   │   ├── tuplebasebvr.java
│   │   │   ├── tuplebvr.java
│   │   │   ├── untilnotifier.java
│   │   │   ├── untilnotifiercb.java
│   │   │   ├── vector2bvr.java
│   │   │   ├── vector3bvr.java
│   │   │   ├── viewer.java
│   │   │   └── vieweventcb.java
│   │   ├── lm/
│   │   │   ├── behaviors/
│   │   │   │   ├── autoeffect.cpp
│   │   │   │   ├── autoeffect.h
│   │   │   │   ├── avoidfollow.cpp
│   │   │   │   ├── avoidfollow.h
│   │   │   │   ├── headers.h
│   │   │   │   ├── jump.cpp
│   │   │   │   ├── jump.h
│   │   │   │   ├── lmfactory.cpp
│   │   │   │   ├── lmfactory.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pathmaker.cpp
│   │   │   │   ├── pathmaker.h
│   │   │   │   ├── sources
│   │   │   │   ├── sparkmaker.cpp
│   │   │   │   └── sparkmaker.h
│   │   │   ├── chrome/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── crbvr.def
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.cpp
│   │   │   │   ├── idl/
│   │   │   │   │   ├── crbehavior.idl
│   │   │   │   │   ├── crbvr.idl
│   │   │   │   │   ├── crbvrdispid.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── include/
│   │   │   │   │   ├── action.h
│   │   │   │   │   ├── actorbvr.h
│   │   │   │   │   ├── attrib.h
│   │   │   │   │   ├── autobase.h
│   │   │   │   │   ├── basebvr.h
│   │   │   │   │   ├── colorbvr.h
│   │   │   │   │   ├── defaults.h
│   │   │   │   │   ├── dispmethod.h
│   │   │   │   │   ├── effect.h
│   │   │   │   │   ├── elementprop.h
│   │   │   │   │   ├── eventmgr.h
│   │   │   │   │   ├── eventsink.h
│   │   │   │   │   ├── evtmgrclient.h
│   │   │   │   │   ├── factory.h
│   │   │   │   │   ├── lmtrace.h
│   │   │   │   │   ├── move.h
│   │   │   │   │   ├── number.h
│   │   │   │   │   ├── path.h
│   │   │   │   │   ├── pathline.h
│   │   │   │   │   ├── pcurve.h
│   │   │   │   │   ├── pelement.h
│   │   │   │   │   ├── pellipse.h
│   │   │   │   │   ├── pmanager.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rotate.h
│   │   │   │   │   ├── sampler.h
│   │   │   │   │   ├── scale.h
│   │   │   │   │   ├── set.h
│   │   │   │   │   └── utils.h
│   │   │   │   ├── messages/
│   │   │   │   │   ├── usa/
│   │   │   │   │   │   ├── craction.rgs
│   │   │   │   │   │   ├── cractor.rgs
│   │   │   │   │   │   ├── crbvr.rc
│   │   │   │   │   │   ├── crbvr.rcv
│   │   │   │   │   │   ├── crcolor.rgs
│   │   │   │   │   │   ├── creffect.rgs
│   │   │   │   │   │   ├── crfactory.rgs
│   │   │   │   │   │   ├── crmove.rgs
│   │   │   │   │   │   ├── crnumber.rgs
│   │   │   │   │   │   ├── crpath.rgs
│   │   │   │   │   │   ├── crrotate.rgs
│   │   │   │   │   │   ├── crscale.rgs
│   │   │   │   │   │   ├── crset.rgs
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── src/
│   │   │   │   │   ├── action.cpp
│   │   │   │   │   ├── actorbvr.cpp
│   │   │   │   │   ├── autobase.cpp
│   │   │   │   │   ├── basebvr.cpp
│   │   │   │   │   ├── colorbvr.cpp
│   │   │   │   │   ├── dautil.cpp
│   │   │   │   │   ├── dautil.h
│   │   │   │   │   ├── dispmethod.cpp
│   │   │   │   │   ├── effect.cpp
│   │   │   │   │   ├── elementprop.cpp
│   │   │   │   │   ├── eventmgr.cpp
│   │   │   │   │   ├── eventsink.cpp
│   │   │   │   │   ├── factory.cpp
│   │   │   │   │   ├── headers.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── move.cpp
│   │   │   │   │   ├── number.cpp
│   │   │   │   │   ├── path.cpp
│   │   │   │   │   ├── pathline.cpp
│   │   │   │   │   ├── pbagimp.cpp
│   │   │   │   │   ├── pcurve.cpp
│   │   │   │   │   ├── pelement.cpp
│   │   │   │   │   ├── pellipse.cpp
│   │   │   │   │   ├── pmanager.cpp
│   │   │   │   │   ├── rotate.cpp
│   │   │   │   │   ├── sampler.cpp
│   │   │   │   │   ├── scale.cpp
│   │   │   │   │   ├── set.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── util.cpp
│   │   │   │   └── dirs
│   │   │   ├── control/
│   │   │   │   ├── engine.cpp
│   │   │   │   ├── engine.h
│   │   │   │   ├── execute.cpp
│   │   │   │   ├── fgcallb.h
│   │   │   │   ├── lmctrl.cpp
│   │   │   │   ├── lmctrl.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dll/
│   │   │   │   ├── lmrt.def
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.cpp
│   │   │   ├── idl/
│   │   │   │   ├── lmbvrdispid.h
│   │   │   │   ├── lmrt.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── lmatl.h
│   │   │   │   ├── lmattrib.h
│   │   │   │   ├── lmdefaults.h
│   │   │   │   ├── lmtrace.h
│   │   │   │   └── resource.h
│   │   │   ├── lmbehav/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── behavior.cpp
│   │   │   │   │   ├── behavior.def
│   │   │   │   │   ├── behavps.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.cpp
│   │   │   │   ├── idl/
│   │   │   │   │   ├── behavior.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── include/
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── rsrc/
│   │   │   │   │   ├── behavior.rc
│   │   │   │   │   ├── colcycle.rgs
│   │   │   │   │   ├── factory.rgs
│   │   │   │   │   ├── jump.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── pulsate.rgs
│   │   │   │   │   └── sources
│   │   │   │   ├── src/
│   │   │   │   │   ├── base.cpp
│   │   │   │   │   ├── base.h
│   │   │   │   │   ├── colcycle.cpp
│   │   │   │   │   ├── colcycle.h
│   │   │   │   │   ├── color.cpp
│   │   │   │   │   ├── color.h
│   │   │   │   │   ├── factory.cpp
│   │   │   │   │   ├── factory.h
│   │   │   │   │   ├── jump.cpp
│   │   │   │   │   ├── jump.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── move.cpp
│   │   │   │   │   ├── move.h
│   │   │   │   │   ├── point.cpp
│   │   │   │   │   ├── point.h
│   │   │   │   │   ├── pulsate.cpp
│   │   │   │   │   ├── pulsate.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stdafx.h
│   │   │   │   └── dirs
│   │   │   ├── messages/
│   │   │   │   ├── usa/
│   │   │   │   │   ├── autoeffect.rgs
│   │   │   │   │   ├── avoidfollow.rgs
│   │   │   │   │   ├── jump.rgs
│   │   │   │   │   ├── lmctrl.rgs
│   │   │   │   │   ├── lmfactory.rgs
│   │   │   │   │   ├── lmrt.rc
│   │   │   │   │   ├── lmrt.rcv
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── make/
│   │   │   ├── make1.inc
│   │   │   ├── make2.inc
│   │   │   └── master.mak
│   │   ├── mmapi/
│   │   │   ├── dll/
│   │   │   │   ├── headers.h
│   │   │   │   ├── init.cpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mmapi.def
│   │   │   │   ├── oleobj.cpp
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.cpp
│   │   │   ├── include/
│   │   │   │   ├── headers.h
│   │   │   │   ├── resource.h
│   │   │   │   └── util.h
│   │   │   ├── rsrc/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mmapi.rc
│   │   │   │   ├── mmapi.rcv
│   │   │   │   └── sources
│   │   │   ├── src/
│   │   │   │   ├── headers.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mmbasebvr.cpp
│   │   │   │   ├── mmbasebvr.h
│   │   │   │   ├── mmbvr.cpp
│   │   │   │   ├── mmbvr.h
│   │   │   │   ├── mmease.cpp
│   │   │   │   ├── mmfactory.cpp
│   │   │   │   ├── mmfactory.h
│   │   │   │   ├── mmnotify.cpp
│   │   │   │   ├── mmplayer.cpp
│   │   │   │   ├── mmplayer.h
│   │   │   │   ├── mmprops.cpp
│   │   │   │   ├── mmtimeline.cpp
│   │   │   │   ├── mmtimeline.h
│   │   │   │   ├── sources
│   │   │   │   └── util.cpp
│   │   │   ├── common.inc
│   │   │   └── dirs
│   │   ├── time/
│   │   │   ├── dll/
│   │   │   │   ├── datime.def
│   │   │   │   ├── headers.h
│   │   │   │   ├── init.cpp
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── oleobj.cpp
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.cpp
│   │   │   ├── idl/
│   │   │   │   ├── headers.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mmapi.idl
│   │   │   │   └── sources
│   │   │   ├── include/
│   │   │   │   ├── atlutil.h
│   │   │   │   ├── comutil.h
│   │   │   │   ├── headers.h
│   │   │   │   ├── resource.h
│   │   │   │   └── util.h
│   │   │   ├── mmapi/
│   │   │   │   ├── headers.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mmbasebvr.cpp
│   │   │   │   ├── mmbasebvr.h
│   │   │   │   ├── mmbvr.cpp
│   │   │   │   ├── mmbvr.h
│   │   │   │   ├── mmease.cpp
│   │   │   │   ├── mmfactory.cpp
│   │   │   │   ├── mmfactory.h
│   │   │   │   ├── mmnotify.cpp
│   │   │   │   ├── mmplayer.cpp
│   │   │   │   ├── mmplayer.h
│   │   │   │   ├── mmprops.cpp
│   │   │   │   ├── mmtimeline.cpp
│   │   │   │   ├── mmtimeline.h
│   │   │   │   ├── mmview.cpp
│   │   │   │   ├── mmview.h
│   │   │   │   ├── sources
│   │   │   │   └── util.cpp
│   │   │   ├── rsrc/
│   │   │   │   ├── datime.rc
│   │   │   │   ├── datime.rcv
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── src/
│   │   │   │   ├── array.cpp
│   │   │   │   ├── array.h
│   │   │   │   ├── atomtable.cpp
│   │   │   │   ├── atomtable.h
│   │   │   │   ├── basebvr.cpp
│   │   │   │   ├── basebvr.h
│   │   │   │   ├── bodyelm.cpp
│   │   │   │   ├── bodyelm.h
│   │   │   │   ├── bodyelmevents.cpp
│   │   │   │   ├── bodyelmevents.h
│   │   │   │   ├── clock.cpp
│   │   │   │   ├── clock.h
│   │   │   │   ├── collect.cpp
│   │   │   │   ├── collect.h
│   │   │   │   ├── containerobj.cpp
│   │   │   │   ├── containerobj.h
│   │   │   │   ├── containersite.cpp
│   │   │   │   ├── containersite.h
│   │   │   │   ├── daelm.cpp
│   │   │   │   ├── daelm.h
│   │   │   │   ├── daelmbase.cpp
│   │   │   │   ├── daelmbase.h
│   │   │   │   ├── eventmgr.cpp
│   │   │   │   ├── eventmgr.h
│   │   │   │   ├── eventsync.cpp
│   │   │   │   ├── eventsync.h
│   │   │   │   ├── factory.cpp
│   │   │   │   ├── factory.h
│   │   │   │   ├── headers.h
│   │   │   │   ├── htmlimg.cpp
│   │   │   │   ├── htmlimg.h
│   │   │   │   ├── init.cpp
│   │   │   │   ├── init.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mediaelm.cpp
│   │   │   │   ├── mediaelm.h
│   │   │   │   ├── mmutil.cpp
│   │   │   │   ├── mmutil.h
│   │   │   │   ├── notify.h
│   │   │   │   ├── pbagimp.cpp
│   │   │   │   ├── player.cpp
│   │   │   │   ├── player.h
│   │   │   │   ├── sources
│   │   │   │   ├── timeelm.cpp
│   │   │   │   ├── timeelm.h
│   │   │   │   ├── timeelmbase.cpp
│   │   │   │   ├── timeelmbase.h
│   │   │   │   ├── timeman.cpp
│   │   │   │   ├── timeman.h
│   │   │   │   ├── tokens.cpp
│   │   │   │   ├── tokens.h
│   │   │   │   └── util.cpp
│   │   │   ├── dirs
│   │   │   └── time.inc
│   │   ├── types/
│   │   │   ├── idl/
│   │   │   │   ├── danim.idl
│   │   │   │   ├── danim.pl
│   │   │   │   ├── danimid.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── primfuns.h
│   │   │   │   ├── primtype.h
│   │   │   │   └── sources
│   │   │   ├── uuiddir/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── baseaddr.txt
│   │   ├── build.smp
│   │   ├── dirs
│   │   └── makefile
│   ├── tools/
│   │   ├── emacs/
│   │   │   └── codeconv.el
│   │   ├── toolsrc/
│   │   │   ├── mkdep/
│   │   │   │   └── mkdep.c
│   │   │   ├── quadgrid/
│   │   │   │   ├── makefile
│   │   │   │   ├── quadgrid.cpp
│   │   │   │   └── readme.txt
│   │   │   ├── qvlib.taz
│   │   │   └── qvlib2.taz
│   │   └── x86/
│   │       ├── aactive/
│   │       │   ├── doc/
│   │       │   │   ├── aacom20.doc
│   │       │   │   └── aactive.hlp
│   │       │   ├── inc/
│   │       │   │   ├── makefile
│   │       │   │   └── msimusic.h
│   │       │   ├── lib/
│   │       │   │   ├── debug/
│   │       │   │   │   ├── msimrt.dll
│   │       │   │   │   ├── msimrt16.dll
│   │       │   │   │   ├── msimrt32.dll
│   │       │   │   │   ├── msimusic.dll
│   │       │   │   │   ├── msimusic.lib
│   │       │   │   │   └── msimusic.pdb
│   │       │   │   ├── makefile
│   │       │   │   ├── msimrt.dll
│   │       │   │   ├── msimrt16.dll
│   │       │   │   ├── msimrt32.dll
│   │       │   │   ├── msimus_i.c
│   │       │   │   ├── msimusic.dll
│   │       │   │   ├── msimusic.lib
│   │       │   │   ├── msimusic.tlb
│   │       │   │   ├── msmusctl.dll
│   │       │   │   └── msmusctp.dll
│   │       │   ├── dirs
│   │       │   ├── makefile
│   │       │   └── readme.txt
│   │       ├── glu/
│   │       │   ├── lib/
│   │       │   │   ├── md/
│   │       │   │   │   └── libtess.lib
│   │       │   │   ├── mt/
│   │       │   │   │   └── libtess.lib
│   │       │   │   └── libtess.lib
│   │       │   ├── compact.bat
│   │       │   ├── expand.bat
│   │       │   ├── libtess.taz
│   │       │   └── readme.txt
│   │       ├── icecap/
│   │       │   ├── sample/
│   │       │   │   ├── icap.ini
│   │       │   │   └── pages.rpt
│   │       │   ├── x86/
│   │       │   │   ├── nt/
│   │       │   │   │   ├── imagehlp.dll
│   │       │   │   │   └── psapi.dll
│   │       │   │   ├── vc4/
│   │       │   │   │   ├── mfc40.dll
│   │       │   │   │   ├── mspdb41.dll
│   │       │   │   │   ├── msvcrt.dll
│   │       │   │   │   └── msvcrt40.dll
│   │       │   │   ├── win95/
│   │       │   │   │   ├── imagehlp.dll
│   │       │   │   │   ├── memmon.vxd
│   │       │   │   │   ├── psapi.dll
│   │       │   │   │   ├── vcycle.vxd
│   │       │   │   │   └── vmm.vxd
│   │       │   │   ├── icap.dll
│   │       │   │   ├── icap.lib
│   │       │   │   ├── icapctrl.exe
│   │       │   │   ├── icecap.exe
│   │       │   │   ├── penter.lib
│   │       │   │   ├── report.exe
│   │       │   │   └── truncmea.exe
│   │       │   ├── _faq.doc
│   │       │   ├── faq.doc
│   │       │   ├── icapexp.h
│   │       │   ├── icecap31.doc
│   │       │   ├── prologue.inc
│   │       │   ├── readme.doc
│   │       │   └── truncmea.doc
│   │       ├── java15/
│   │       │   ├── bin/
│   │       │   │   ├── apviewer.exe
│   │       │   │   ├── attrjvc.exe
│   │       │   │   ├── cabarc.exe
│   │       │   │   ├── classvue.exe
│   │       │   │   ├── cpdbase.dll
│   │       │   │   ├── guidgen.exe
│   │       │   │   ├── guidgen.hlp
│   │       │   │   ├── javareg.exe
│   │       │   │   ├── javatlb.exe
│   │       │   │   ├── jcomgen.exe
│   │       │   │   ├── jexegen.exe
│   │       │   │   ├── jvc.exe
│   │       │   │   ├── jview.exe
│   │       │   │   ├── master.inf
│   │       │   │   ├── msjavah.exe
│   │       │   │   └── wjview.exe
│   │       │   ├── include/
│   │       │   │   ├── javadbg.h
│   │       │   │   ├── javaexec.h
│   │       │   │   ├── jdbgguid.h
│   │       │   │   ├── nativcom.h
│   │       │   │   └── native.h
│   │       │   └── lib/
│   │       │       └── i386/
│   │       │           ├── javadbg.lib
│   │       │           └── msjava.lib
│   │       ├── java20/
│   │       │   ├── bin/
│   │       │   │   ├── apviewer.exe
│   │       │   │   ├── cabarc.exe
│   │       │   │   ├── classvue.exe
│   │       │   │   ├── cpdbase.dll
│   │       │   │   ├── guidgen.exe
│   │       │   │   ├── guidgen.hlp
│   │       │   │   ├── javareg.exe
│   │       │   │   ├── jcom.exe
│   │       │   │   ├── jexegen.exe
│   │       │   │   ├── jvc.exe
│   │       │   │   ├── jview.exe
│   │       │   │   ├── msjavah.exe
│   │       │   │   ├── msjvc.dll
│   │       │   │   └── wjview.exe
│   │       │   ├── classes/
│   │       │   │   ├── afc.zip
│   │       │   │   └── classes.zip
│   │       │   ├── include/
│   │       │   │   ├── javadbg.h
│   │       │   │   ├── javaexec.h
│   │       │   │   ├── jdbgguid.h
│   │       │   │   ├── nativcom.h
│   │       │   │   └── native.h
│   │       │   └── lib/
│   │       │       ├── javadbg.lib
│   │       │       └── msjava.lib
│   │       ├── misc/
│   │       │   ├── bin/
│   │       │   │   ├── cabinet.dll
│   │       │   │   ├── dubuild.exe
│   │       │   │   └── iptool.exe
│   │       │   ├── include/
│   │       │   │   └── jpeglib.h
│   │       │   └── lib/
│   │       │       ├── md/
│   │       │       │   └── libjpeg.lib
│   │       │       ├── mt/
│   │       │       │   └── libjpeg.lib
│   │       │       ├── flex.skl
│   │       │       └── libjpeg.lib
│   │       ├── utils/
│   │       │   ├── backend.exe
│   │       │   ├── cabarc.exe
│   │       │   ├── delnode.exe
│   │       │   ├── frntend1.exe
│   │       │   ├── gtar.exe
│   │       │   ├── icreport.bat
│   │       │   ├── mapsum.bat
│   │       │   ├── maptrunc.bat
│   │       │   ├── mkdep.exe
│   │       │   ├── ppfactor.pl
│   │       │   ├── rm.exe
│   │       │   ├── sdiff.bat
│   │       │   ├── sed.exe
│   │       │   ├── setroot.pl
│   │       │   ├── slog.bat
│   │       │   ├── smove.bat
│   │       │   ├── sstat.bat
│   │       │   ├── tracetag.bat
│   │       │   ├── trunc.bat
│   │       │   └── win32gnu.dll
│   │       ├── compact.bat
│   │       └── expand.bat
│   ├── axadiet.bat
│   ├── bckupsrc.bat
│   ├── buildall.bat
│   ├── common.inc
│   ├── copybld.bat
│   ├── creatzip.bat
│   ├── dabuild.cmd
│   ├── dirs
│   ├── ie4dbg.bat
│   ├── iebldall.bat
│   ├── iebldno.bat
│   ├── iesetenv.bat
│   ├── makefil0
│   ├── makefile
│   ├── mkversion.bat
│   ├── setenv.bat
│   └── setver.bat
├── ddk/
│   ├── ddk_multimedia.ini
│   ├── makefile
│   ├── makefile.inc
│   └── sources
├── directx/
│   ├── applicationmanager/
│   │   ├── appmansetup/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── appmansetup.dsp
│   │   │   ├── appmansetup.dsw
│   │   │   ├── appmansetup.rc
│   │   │   ├── appmansetup.rcv
│   │   │   ├── dirs
│   │   │   ├── global.cpp
│   │   │   ├── global.h
│   │   │   ├── icon1.ico
│   │   │   ├── main.cpp
│   │   │   ├── registrykey.cpp
│   │   │   ├── registrykey.h
│   │   │   ├── resource.h
│   │   │   ├── runonce.cpp
│   │   │   ├── runonce.h
│   │   │   └── sources.inc
│   │   ├── cominterface/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── applicationentry.cpp
│   │   │   ├── applicationmanager.cpp
│   │   │   ├── applicationmanager.h
│   │   │   ├── applicationmanageradmin.cpp
│   │   │   ├── applicationmanagerroot.cpp
│   │   │   ├── appman.def
│   │   │   ├── appman.rc
│   │   │   ├── appman.rcv
│   │   │   ├── appmandebug.cpp
│   │   │   ├── appmandebug.h
│   │   │   ├── apppropertyrules.cpp
│   │   │   ├── apppropertyrules.h
│   │   │   ├── cominterface.dsp
│   │   │   ├── criticalsection.cpp
│   │   │   ├── criticalsection.h
│   │   │   ├── dirs
│   │   │   ├── emptyvolumecache.cpp
│   │   │   ├── exceptionhandler.cpp
│   │   │   ├── exceptionhandler.h
│   │   │   ├── fapplicationmanager.cpp
│   │   │   ├── fapplicationmanager.h
│   │   │   ├── global.cpp
│   │   │   ├── global.h
│   │   │   ├── guids.cpp
│   │   │   ├── icon1.ico
│   │   │   ├── informationmanager.cpp
│   │   │   ├── informationmanager.h
│   │   │   ├── lock.cpp
│   │   │   ├── lock.h
│   │   │   ├── registrykey.cpp
│   │   │   ├── registrykey.h
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   ├── structidentifiers.h
│   │   │   ├── win32api.cpp
│   │   │   └── win32api.h
│   │   ├── include/
│   │   │   ├── appman.h
│   │   │   ├── appmanadmin.h
│   │   │   ├── emptyvc.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── scriptinterface/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── appentry.cpp
│   │   │   ├── appentry.h
│   │   │   ├── appentry.rgs
│   │   │   ├── appmanager.cpp
│   │   │   ├── appmanager.h
│   │   │   ├── appmanager.rgs
│   │   │   ├── appmandispatch.cpp
│   │   │   ├── appmandispatch.def
│   │   │   ├── appmandispatch.dsp
│   │   │   ├── appmandispatch.dsw
│   │   │   ├── appmandispatch.h
│   │   │   ├── appmandispatch.idl
│   │   │   ├── appmandispatch.rc
│   │   │   ├── appmandp.rcv
│   │   │   ├── dirs
│   │   │   ├── incappmandebug.cpp
│   │   │   ├── incglobal.cpp
│   │   │   ├── incwin32api.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   └── dirs
│   ├── ddraw/
│   │   └── dmemmgr.h
│   ├── ddrawex/
│   │   ├── daytona/
│   │   │   ├── ddex_nt.def
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dx3inc/
│   │   │   ├── 16to32.asm
│   │   │   ├── 32to16.asm
│   │   │   ├── d3d.h
│   │   │   ├── d3dcaps.h
│   │   │   ├── d3dhal.h
│   │   │   ├── d3di.h
│   │   │   ├── d3drm.h
│   │   │   ├── d3drmdef.h
│   │   │   ├── d3drmobj.h
│   │   │   ├── d3drmwin.h
│   │   │   ├── d3dtypes.h
│   │   │   ├── ddraw.h
│   │   │   ├── ddrawex.h
│   │   │   ├── ddrawi.h
│   │   │   ├── ddrawp.h
│   │   │   ├── dmemmgr.h
│   │   │   └── dwininfo.h
│   │   ├── dx6/
│   │   │   ├── d3d.h
│   │   │   ├── d3dcaps.h
│   │   │   ├── d3drm.h
│   │   │   ├── d3drmdef.h
│   │   │   ├── d3drmobj.h
│   │   │   ├── d3drmwin.h
│   │   │   ├── d3dtypes.h
│   │   │   ├── d3dvec.inl
│   │   │   ├── ddraw.h
│   │   │   ├── dinput.h
│   │   │   ├── dls1.h
│   │   │   ├── dmusicc.h
│   │   │   ├── dmusicf.h
│   │   │   ├── dmusici.h
│   │   │   ├── dplay.h
│   │   │   ├── dplobby.h
│   │   │   ├── dsetup.h
│   │   │   ├── dsound.h
│   │   │   ├── dvp.h
│   │   │   ├── dxfile.h
│   │   │   ├── rmxfguid.h
│   │   │   ├── rmxftmpl.h
│   │   │   └── rmxftmpl.x
│   │   ├── test/
│   │   │   ├── default.mk
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── test.def
│   │   │   └── test.rc
│   │   ├── win9x/
│   │   │   ├── ddrawex.def
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── bfid.c
│   │   ├── comdll.c
│   │   ├── comdll.h
│   │   ├── crtfree.h
│   │   ├── ddex_nt.def
│   │   ├── ddfactry.h
│   │   ├── ddraw3i.h
│   │   ├── ddrawex.cpp
│   │   ├── ddrawex.def
│   │   ├── ddrawex.h
│   │   ├── ddrawex.rc
│   │   ├── default.mk
│   │   ├── dirs
│   │   ├── factory.cpp
│   │   ├── msdxddex.inf
│   │   ├── palette.cpp
│   │   ├── sources.inc
│   │   ├── surface.cpp
│   │   └── vtable.cpp
│   ├── deliveryimages/
│   │   ├── cabpacks/
│   │   │   ├── bda/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mkcatme.inc
│   │   │   │   ├── mkcatnt.inc
│   │   │   │   └── sources.inc
│   │   │   ├── daytona/
│   │   │   │   ├── ntcore/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── selfext/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources.inc
│   │   │   ├── tools/
│   │   │   │   ├── atrace.dll
│   │   │   │   ├── catbuilder.exe
│   │   │   │   ├── drmlist.txt
│   │   │   │   ├── includlist.txt
│   │   │   │   ├── millennium.pvk
│   │   │   │   ├── millennium.spc
│   │   │   │   ├── perl.exe
│   │   │   │   ├── sed.exe
│   │   │   │   └── touch.exe
│   │   │   ├── whistler/
│   │   │   │   ├── eng/
│   │   │   │   │   ├── eng.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedeng.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webeng.txt
│   │   │   │   ├── cabcachemgr.pl
│   │   │   │   ├── correctver.pl
│   │   │   │   ├── dirs
│   │   │   │   ├── makecdf.pl
│   │   │   │   ├── makedeplist.pl
│   │   │   │   ├── makedeppathvar.pl
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── makesedscr.pl
│   │   │   │   ├── master.sed
│   │   │   │   └── sources.inc
│   │   │   ├── win2k/
│   │   │   │   ├── brz/
│   │   │   │   │   ├── brz.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedbrz.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webbrz.txt
│   │   │   │   ├── chs/
│   │   │   │   │   ├── chs.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedchs.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webchs.txt
│   │   │   │   ├── cht/
│   │   │   │   │   ├── cht.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedcht.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webcht.txt
│   │   │   │   ├── cze/
│   │   │   │   │   ├── cze.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedcze.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webcze.txt
│   │   │   │   ├── dut/
│   │   │   │   │   ├── dut.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── seddut.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webdut.txt
│   │   │   │   ├── eng/
│   │   │   │   │   ├── eng.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedeng.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webeng.txt
│   │   │   │   ├── frn/
│   │   │   │   │   ├── frn.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedfrn.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webfrn.txt
│   │   │   │   ├── ger/
│   │   │   │   │   ├── ger.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedger.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webger.txt
│   │   │   │   ├── itn/
│   │   │   │   │   ├── itn.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── seditn.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webitn.txt
│   │   │   │   ├── jpn/
│   │   │   │   │   ├── jpn.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedjpn.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webjpn.txt
│   │   │   │   ├── kor/
│   │   │   │   │   ├── kor.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedkor.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webkor.txt
│   │   │   │   ├── multi/
│   │   │   │   │   ├── core.txt
│   │   │   │   │   ├── dbgcore.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pol/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── pol.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webpol.txt
│   │   │   │   ├── rus/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── rus.txt
│   │   │   │   │   ├── sedrus.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webrus.txt
│   │   │   │   ├── spa/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedspa.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spa.txt
│   │   │   │   │   └── webspa.txt
│   │   │   │   ├── swe/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedswe.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── swe.txt
│   │   │   │   │   └── webswe.txt
│   │   │   │   ├── cabcachemgr.pl
│   │   │   │   ├── correctver.pl
│   │   │   │   ├── dirs
│   │   │   │   ├── makecdf.pl
│   │   │   │   ├── makedeplist.pl
│   │   │   │   ├── makedeppathvar.pl
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── makesedscr.pl
│   │   │   │   ├── master.sed
│   │   │   │   └── sources.inc
│   │   │   ├── win9x/
│   │   │   │   ├── brz/
│   │   │   │   │   ├── brz.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedbrz.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webbrz.txt
│   │   │   │   ├── chs/
│   │   │   │   │   ├── chs.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedchs.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webchs.txt
│   │   │   │   ├── cht/
│   │   │   │   │   ├── cht.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedcht.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webcht.txt
│   │   │   │   ├── core/
│   │   │   │   │   ├── cabcachemgr.pl
│   │   │   │   │   ├── correctver.pl
│   │   │   │   │   ├── eng.txt
│   │   │   │   │   ├── makedeplist.pl
│   │   │   │   │   ├── makedeppathvar.pl
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── makesedscr.pl
│   │   │   │   │   ├── makesrc.pl
│   │   │   │   │   ├── master.sed
│   │   │   │   │   ├── sedeng.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webeng.txt
│   │   │   │   ├── cze/
│   │   │   │   │   ├── cze.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedcze.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webcze.txt
│   │   │   │   ├── dut/
│   │   │   │   │   ├── dut.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── seddut.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webdut.txt
│   │   │   │   ├── eng/
│   │   │   │   │   ├── eng.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedeng.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webeng.txt
│   │   │   │   ├── frn/
│   │   │   │   │   ├── frn.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedfrn.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webfrn.txt
│   │   │   │   ├── ger/
│   │   │   │   │   ├── ger.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedger.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webger.txt
│   │   │   │   ├── itn/
│   │   │   │   │   ├── itn.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── seditn.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webitn.txt
│   │   │   │   ├── jpn/
│   │   │   │   │   ├── jpn.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedjpn.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webjpn.txt
│   │   │   │   ├── kor/
│   │   │   │   │   ├── kor.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedkor.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webkor.txt
│   │   │   │   ├── multi/
│   │   │   │   │   ├── core.txt
│   │   │   │   │   ├── dbgcore.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pol/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── pol.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webpol.txt
│   │   │   │   ├── rus/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── rus.txt
│   │   │   │   │   ├── sedrus.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webrus.txt
│   │   │   │   ├── selfext/
│   │   │   │   │   ├── eng.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedeng.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   └── webeng.txt
│   │   │   │   ├── spa/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedspa.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spa.txt
│   │   │   │   │   └── webspa.txt
│   │   │   │   ├── swe/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── sedswe.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── swe.txt
│   │   │   │   │   └── webswe.txt
│   │   │   │   ├── cabcachemgr.pl
│   │   │   │   ├── correctver.pl
│   │   │   │   ├── dirs
│   │   │   │   ├── makedeplist.pl
│   │   │   │   ├── makedeppathvar.pl
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── makesedscr.pl
│   │   │   │   ├── makesrc.pl
│   │   │   │   ├── master.sed
│   │   │   │   └── sources.inc
│   │   │   └── dirs
│   │   ├── inc/
│   │   │   ├── nt50redist.dat
│   │   │   ├── nt51redist.dat
│   │   │   └── redistfiles.dat
│   │   └── localize/
│   │       ├── common/
│   │       │   └── tokens/
│   │       │       ├── brz/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── chs/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── cht/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── cze/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── dut/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── frn/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── ger/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── itn/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── jpn/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── kor/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── pol/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── rus/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── spa/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── spm/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       ├── spx/
│   │       │       │   ├── d3d8.dll
│   │       │       │   ├── d3d8d.dll
│   │       │       │   ├── ddraw.dll
│   │       │       │   ├── devenum.dll
│   │       │       │   ├── diactfrm.dll
│   │       │       │   ├── dinput.dll
│   │       │       │   ├── dinput8.dll
│   │       │       │   ├── dinput8d.dll
│   │       │       │   ├── dmusic.dll
│   │       │       │   ├── dmusicd.dll
│   │       │       │   ├── dplay.dll
│   │       │       │   ├── dpmodemx.dll
│   │       │       │   ├── dpnmodem.dll
│   │       │       │   ├── dpnwsock.dll
│   │       │       │   ├── dpvoice.dll
│   │       │       │   ├── dpwsockx.dll
│   │       │       │   ├── dsdmoprp.dll
│   │       │       │   ├── dsound.dll
│   │       │       │   ├── dx7vb.dll
│   │       │       │   ├── dx8vb.dll
│   │       │       │   ├── dxdiag.exe
│   │       │       │   ├── mswebdvd.dll
│   │       │       │   ├── qasf.dll
│   │       │       │   ├── qcap.dll
│   │       │       │   ├── qdv.dll
│   │       │       │   ├── qdvd.dll
│   │       │       │   ├── qedit.dll
│   │       │       │   └── quartz.dll
│   │       │       └── swe/
│   │       │           ├── d3d8.dll
│   │       │           ├── d3d8d.dll
│   │       │           ├── ddraw.dll
│   │       │           ├── devenum.dll
│   │       │           ├── diactfrm.dll
│   │       │           ├── dinput.dll
│   │       │           ├── dinput8.dll
│   │       │           ├── dinput8d.dll
│   │       │           ├── dmusic.dll
│   │       │           ├── dmusicd.dll
│   │       │           ├── dplay.dll
│   │       │           ├── dpmodemx.dll
│   │       │           ├── dpnmodem.dll
│   │       │           ├── dpnwsock.dll
│   │       │           ├── dpvoice.dll
│   │       │           ├── dpwsockx.dll
│   │       │           ├── dsdmoprp.dll
│   │       │           ├── dsound.dll
│   │       │           ├── dx7vb.dll
│   │       │           ├── dx8vb.dll
│   │       │           ├── dxdiag.exe
│   │       │           ├── mswebdvd.dll
│   │       │           ├── qasf.dll
│   │       │           ├── qcap.dll
│   │       │           ├── qdv.dll
│   │       │           ├── qdvd.dll
│   │       │           ├── qedit.dll
│   │       │           └── quartz.dll
│   │       ├── daytona/
│   │       │   ├── makelist/
│   │       │   │   ├── makefile
│   │       │   │   ├── makefile.inc
│   │       │   │   └── sources
│   │       │   ├── multi/
│   │       │   │   ├── makefile
│   │       │   │   ├── makefile.inc
│   │       │   │   └── sources
│   │       │   ├── tokens/
│   │       │   │   ├── brz/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── chs/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── cht/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── cze/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── dut/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── frn/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── ger/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── itn/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── jpn/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── kor/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── pol/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── rus/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── spa/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── spm/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── spx/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   ├── swe/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── sources
│   │       │   │   │   └── undx8w2k.exe
│   │       │   │   └── dirs
│   │       │   └── dirs
│   │       ├── infs/
│   │       │   ├── daytona/
│   │       │   │   ├── brz/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── chs/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── cht/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── cze/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── dut/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── eng/
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── frn/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── ger/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── itn/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── jpn/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── kor/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── multi/
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── pol/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── rus/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── spa/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── swe/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   └── dirs
│   │       │   ├── win9x/
│   │       │   │   ├── brz/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── chs/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── cht/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── cze/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── dut/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── frn/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── ger/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── itn/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── jpn/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── kor/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── multi/
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── pol/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── rus/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── spa/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   ├── swe/
│   │       │   │   │   ├── ks.inf
│   │       │   │   │   ├── ks98.inf
│   │       │   │   │   ├── ksfilt98.inf
│   │       │   │   │   ├── ksfilter.inf
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   └── sources
│   │       │   │   └── dirs
│   │       │   ├── deldel.sed
│   │       │   ├── dirs
│   │       │   ├── loced1.sed
│   │       │   ├── loced2.sed
│   │       │   ├── makefile.inc
│   │       │   ├── origin1.sed
│   │       │   ├── origin2.sed
│   │       │   └── sources.inc
│   │       ├── partial/
│   │       │   ├── locinfo.txt
│   │       │   ├── locit.cmd
│   │       │   ├── multiloc.cmd
│   │       │   └── singleloc.cmd
│   │       ├── win9x/
│   │       │   ├── makelist/
│   │       │   │   ├── makefile
│   │       │   │   ├── makefile.inc
│   │       │   │   └── sources
│   │       │   ├── multi/
│   │       │   │   ├── makefile
│   │       │   │   ├── makefile.inc
│   │       │   │   └── sources
│   │       │   ├── tokens/
│   │       │   │   ├── brz/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── chs/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── cht/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── cze/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── dut/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── frn/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── ger/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── itn/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── jpn/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── kor/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── pol/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── rus/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── spa/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── spm/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── spx/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   ├── swe/
│   │       │   │   │   ├── dpnsvr.exe
│   │       │   │   │   ├── dpserial.dll
│   │       │   │   │   ├── dsetup32.dll
│   │       │   │   │   ├── dxsetup.exe
│   │       │   │   │   ├── gcdef.dll
│   │       │   │   │   ├── joy.cpl
│   │       │   │   │   ├── makefile
│   │       │   │   │   ├── makefile.inc
│   │       │   │   │   ├── migrate.dll
│   │       │   │   │   └── sources
│   │       │   │   └── dirs
│   │       │   └── dirs
│   │       ├── dirs
│   │       ├── makefile.inc
│   │       ├── mkloclst.pl
│   │       └── sources.inc
│   ├── dinput/
│   │   ├── dicfgddk/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── cbitmap_stub.cpp
│   │   │   ├── cd3dsurf_stub.cpp
│   │   │   ├── cdevicecontrol_stub.cpp
│   │   │   ├── cdeviceui_stub.cpp
│   │   │   ├── cdeviceview_stub.cpp
│   │   │   ├── cdeviceviewtext_stub.cpp
│   │   │   ├── cdftest_stub.cpp
│   │   │   ├── cdiacpage_stub.cpp
│   │   │   ├── cfguitrace_stub.cpp
│   │   │   ├── cfrmwrk_stub.cpp
│   │   │   ├── common_stub.hpp
│   │   │   ├── configwnd_stub.cpp
│   │   │   ├── constants_stub.cpp
│   │   │   ├── cyclestr_stub.cpp
│   │   │   ├── dconfig_stub.rc
│   │   │   ├── dirs
│   │   │   ├── flexcheckbox_stub.cpp
│   │   │   ├── flexcombobox_stub.cpp
│   │   │   ├── flexinfobox_stub.cpp
│   │   │   ├── flexlistbox_stub.cpp
│   │   │   ├── flexmsgbox_stub.cpp
│   │   │   ├── flexscrollbar_stub.cpp
│   │   │   ├── flextooltip_stub.cpp
│   │   │   ├── flextree_stub.cpp
│   │   │   ├── flexwnd_stub.cpp
│   │   │   ├── guids_stub.c
│   │   │   ├── iclassfact_stub.cpp
│   │   │   ├── ipageclassfact_stub.cpp
│   │   │   ├── itestclassfact_stub.cpp
│   │   │   ├── main_stub.cpp
│   │   │   ├── makefile.inc
│   │   │   ├── populate_stub.cpp
│   │   │   ├── privcom_stub.cpp
│   │   │   ├── registry_stub.cpp
│   │   │   ├── rundftest_stub.cpp
│   │   │   ├── selcontroldlg_stub.cpp
│   │   │   ├── sources.inc
│   │   │   ├── uiglobals_stub.cpp
│   │   │   ├── usefuldi_stub.cpp
│   │   │   └── viewselwnd_stub.cpp
│   │   ├── diconfig/
│   │   │   ├── bc9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── bcnt/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── axesglyph.bmp
│   │   │   ├── bidirlookup.h
│   │   │   ├── bitmap1.bmp
│   │   │   ├── buttonglyph.bmp
│   │   │   ├── cbitmap.cpp
│   │   │   ├── cbitmap.h
│   │   │   ├── cd3dsurf.cpp
│   │   │   ├── cdevicecontrol.cpp
│   │   │   ├── cdevicecontrol.h
│   │   │   ├── cdeviceui.cpp
│   │   │   ├── cdeviceui.h
│   │   │   ├── cdeviceview.cpp
│   │   │   ├── cdeviceview.h
│   │   │   ├── cdeviceviewtext.cpp
│   │   │   ├── cdeviceviewtext.h
│   │   │   ├── cdftest.cpp
│   │   │   ├── cdftest.h
│   │   │   ├── cdiacpage.cpp
│   │   │   ├── cdiacpage.h
│   │   │   ├── cfguitrace.cpp
│   │   │   ├── cfguitrace.h
│   │   │   ├── cfrmwrk.cpp
│   │   │   ├── cfrmwrk.h
│   │   │   ├── checkglyph.bmp
│   │   │   ├── collections.cpp
│   │   │   ├── collections.h
│   │   │   ├── common.hpp
│   │   │   ├── configwnd.cpp
│   │   │   ├── configwnd.h
│   │   │   ├── constants.cpp
│   │   │   ├── constants.h
│   │   │   ├── cyclestr.cpp
│   │   │   ├── cyclestr.h
│   │   │   ├── dconfig.cpp
│   │   │   ├── dconfig.dsp
│   │   │   ├── dconfig.dsw
│   │   │   ├── dconfig.h
│   │   │   ├── dconfig.rc
│   │   │   ├── dconfig.rcv
│   │   │   ├── dconfigp.h
│   │   │   ├── defines.h
│   │   │   ├── definitions.h
│   │   │   ├── dftest.cpp
│   │   │   ├── dftest.dsp
│   │   │   ├── dftest.dsw
│   │   │   ├── dftest.opt
│   │   │   ├── dfuitest.clw
│   │   │   ├── dfuitest.cpp
│   │   │   ├── dfuitest.dsp
│   │   │   ├── dfuitest.h
│   │   │   ├── dfuitest.rc
│   │   │   ├── dfuitest.rc2
│   │   │   ├── dfuitestdlg.cpp
│   │   │   ├── dfuitestdlg.h
│   │   │   ├── dfuitestresource.h
│   │   │   ├── diactfrm.def
│   │   │   ├── dicfgres.h
│   │   │   ├── diconfigtest.clw
│   │   │   ├── diconfigtest.cpp
│   │   │   ├── diconfigtest.dsp
│   │   │   ├── diconfigtest.dsw
│   │   │   ├── diconfigtest.h
│   │   │   ├── diconfigtest.rc
│   │   │   ├── diconfigtestdlg.cpp
│   │   │   ├── diconfigtestdlg.h
│   │   │   ├── dimapcfg.dsp
│   │   │   ├── dirs
│   │   │   ├── donuts3do.dsp
│   │   │   ├── flexcheckbox.cpp
│   │   │   ├── flexcheckbox.h
│   │   │   ├── flexcombobox.cpp
│   │   │   ├── flexcombobox.h
│   │   │   ├── flexinfobox.cpp
│   │   │   ├── flexinfobox.h
│   │   │   ├── flexlistbox.cpp
│   │   │   ├── flexlistbox.h
│   │   │   ├── flexmsg.h
│   │   │   ├── flexmsgbox.cpp
│   │   │   ├── flexmsgbox.h
│   │   │   ├── flexscrollbar.cpp
│   │   │   ├── flexscrollbar.h
│   │   │   ├── flextooltip.cpp
│   │   │   ├── flextooltip.h
│   │   │   ├── flextree.cpp
│   │   │   ├── flextree.h
│   │   │   ├── flexwnd.cpp
│   │   │   ├── flexwnd.h
│   │   │   ├── framecommon.h
│   │   │   ├── fswindow.cpp
│   │   │   ├── fswindow.h
│   │   │   ├── guids.c
│   │   │   ├── hatglyph.bmp
│   │   │   ├── headers.h
│   │   │   ├── ib.bmp
│   │   │   ├── ib2.bmp
│   │   │   ├── iclassfact.cpp
│   │   │   ├── iclassfact.h
│   │   │   ├── icon2.ico
│   │   │   ├── id3dsurf.h
│   │   │   ├── idftest.h
│   │   │   ├── idiacpage.h
│   │   │   ├── ifrmwrk.h
│   │   │   ├── info.cpp
│   │   │   ├── info.h
│   │   │   ├── ipageclassfact.cpp
│   │   │   ├── ipageclassfact.h
│   │   │   ├── itestclassfact.cpp
│   │   │   ├── itestclassfact.h
│   │   │   ├── iuiframe.h
│   │   │   ├── ltrace.cpp
│   │   │   ├── ltrace.h
│   │   │   ├── main.cpp
│   │   │   ├── main.h
│   │   │   ├── makefile.inc
│   │   │   ├── mydebug.cpp
│   │   │   ├── mydebug.dsp
│   │   │   ├── mydebug.h
│   │   │   ├── ourguids.h
│   │   │   ├── pagecommon.h
│   │   │   ├── populate.cpp
│   │   │   ├── populate.h
│   │   │   ├── privcom.cpp
│   │   │   ├── privcom.h
│   │   │   ├── registry.cpp
│   │   │   ├── registry.h
│   │   │   ├── resource.h
│   │   │   ├── rundftest.cpp
│   │   │   ├── rundftest.h
│   │   │   ├── selcontroldlg.cpp
│   │   │   ├── selcontroldlg.h
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── stdafxdfuitest.cpp
│   │   │   ├── stdafxdfuitest.h
│   │   │   ├── stdafxmydebug.cpp
│   │   │   ├── stdafxmydebug.h
│   │   │   ├── tdonuts.dsp
│   │   │   ├── uielements.h
│   │   │   ├── uiglobals.cpp
│   │   │   ├── uiglobals.h
│   │   │   ├── useful.cpp
│   │   │   ├── useful.h
│   │   │   ├── usefuldi.cpp
│   │   │   ├── usefuldi.h
│   │   │   ├── viewselwnd.cpp
│   │   │   ├── viewselwnd.h
│   │   │   └── winmain.cpp
│   │   ├── dimapcfg/
│   │   │   ├── res/
│   │   │   │   ├── btnoff.ico
│   │   │   │   ├── btnon.ico
│   │   │   │   ├── ddkapp.ico
│   │   │   │   ├── internal.ico
│   │   │   │   ├── povc.ico
│   │   │   │   ├── pove.ico
│   │   │   │   ├── povn.ico
│   │   │   │   ├── povne.ico
│   │   │   │   ├── povnw.ico
│   │   │   │   ├── povs.ico
│   │   │   │   ├── povse.ico
│   │   │   │   ├── povsw.ico
│   │   │   │   ├── povw.ico
│   │   │   │   └── sdkapp.ico
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dimapcfg.doc
│   │   │   ├── dimaptst.cpp
│   │   │   ├── dimaptst.h
│   │   │   ├── dimaptst.rc
│   │   │   ├── dmtabout.cpp
│   │   │   ├── dmtabout.h
│   │   │   ├── dmtcfg.cpp
│   │   │   ├── dmtcfg.h
│   │   │   ├── dmterror.h
│   │   │   ├── dmtfail.cpp
│   │   │   ├── dmtfail.h
│   │   │   ├── dmtinput.cpp
│   │   │   ├── dmtinput.h
│   │   │   ├── dmtmsdev.rc
│   │   │   ├── dmtstress.cpp
│   │   │   ├── dmtstress.h
│   │   │   ├── dmttest.cpp
│   │   │   ├── dmttest.h
│   │   │   ├── dmtwrite.cpp
│   │   │   ├── dmtwrite.h
│   │   │   ├── dmtxlat.cpp
│   │   │   ├── dmtxlat.h
│   │   │   ├── makefile
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── diquick/
│   │   │   └── chk.bmp
│   │   ├── dx7/
│   │   │   ├── diquick/
│   │   │   │   ├── chk.bmp
│   │   │   │   ├── dinput.c
│   │   │   │   ├── diqacq.c
│   │   │   │   ├── diqary.c
│   │   │   │   ├── diqcaps.c
│   │   │   │   ├── diqchk.c
│   │   │   │   ├── diqcpl.c
│   │   │   │   ├── diqdev.c
│   │   │   │   ├── diqdevg.c
│   │   │   │   ├── diqdevj.c
│   │   │   │   ├── diqdevk.c
│   │   │   │   ├── diqdevm.c
│   │   │   │   ├── diqedev.c
│   │   │   │   ├── diqeeff.c
│   │   │   │   ├── diqeobj.c
│   │   │   │   ├── diqeprop.c
│   │   │   │   ├── diqfind.c
│   │   │   │   ├── diqhack.c
│   │   │   │   ├── diqmain.c
│   │   │   │   ├── diqmode.c
│   │   │   │   ├── diqprop.c
│   │   │   │   ├── diqtype.c
│   │   │   │   ├── diquick.c
│   │   │   │   ├── diquick.h
│   │   │   │   ├── diquick.mak
│   │   │   │   ├── diquick.rc
│   │   │   │   ├── diquv.c
│   │   │   │   ├── diqvbool.c
│   │   │   │   ├── diqvcal.c
│   │   │   │   ├── diqvedit.c
│   │   │   │   ├── diqvint.c
│   │   │   │   ├── diqvlist.c
│   │   │   │   ├── diqvrang.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dll/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dilib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── winnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── assert.c
│   │   │   │   ├── common.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── default.mk
│   │   │   │   ├── diaddhw.c
│   │   │   │   ├── diaphack.c
│   │   │   │   ├── dical.c
│   │   │   │   ├── dicf.c
│   │   │   │   ├── didenum.c
│   │   │   │   ├── didev.c
│   │   │   │   ├── didev.h
│   │   │   │   ├── didevdf.c
│   │   │   │   ├── didevef.c
│   │   │   │   ├── dieff.c
│   │   │   │   ├── dieffj.c
│   │   │   │   ├── dieffv.c
│   │   │   │   ├── diem.c
│   │   │   │   ├── diem.h
│   │   │   │   ├── diemh.c
│   │   │   │   ├── diemk.c
│   │   │   │   ├── diemm.c
│   │   │   │   ├── dieshep.c
│   │   │   │   ├── diexcl.c
│   │   │   │   ├── diextdll.c
│   │   │   │   ├── digendef.c
│   │   │   │   ├── digenj.c
│   │   │   │   ├── digenk.c
│   │   │   │   ├── digenm.c
│   │   │   │   ├── digenx.c
│   │   │   │   ├── diguid.c
│   │   │   │   ├── dihel.c
│   │   │   │   ├── dihel.h
│   │   │   │   ├── dihid.c
│   │   │   │   ├── dihid.h
│   │   │   │   ├── dihiddat.c
│   │   │   │   ├── dihidenm.c
│   │   │   │   ├── dihidini.c
│   │   │   │   ├── dihidusg.c
│   │   │   │   ├── dijoycfg.c
│   │   │   │   ├── dijoyhid.c
│   │   │   │   ├── dijoyhid.h
│   │   │   │   ├── dijoyreg.c
│   │   │   │   ├── dijoyreg.h
│   │   │   │   ├── dijoytyp.c
│   │   │   │   ├── dilib1.c
│   │   │   │   ├── dilib2.c
│   │   │   │   ├── dilib3.c
│   │   │   │   ├── dilib4.c
│   │   │   │   ├── dilib5.c
│   │   │   │   ├── dilist.c
│   │   │   │   ├── dimem.c
│   │   │   │   ├── dinput.c
│   │   │   │   ├── dinput.def
│   │   │   │   ├── dinput.fmt
│   │   │   │   ├── dinput.inc
│   │   │   │   ├── dinput.inf
│   │   │   │   ├── dinput.txt
│   │   │   │   ├── dinputi.h
│   │   │   │   ├── dinputpr.h
│   │   │   │   ├── dinputrc.h
│   │   │   │   ├── dinputrc.w
│   │   │   │   ├── dinputv.h
│   │   │   │   ├── diobj.c
│   │   │   │   ├── dioledup.c
│   │   │   │   ├── diport.c
│   │   │   │   ├── diport.h
│   │   │   │   ├── diraw.c
│   │   │   │   ├── direg.c
│   │   │   │   ├── diregutl.c
│   │   │   │   ├── diriff.c
│   │   │   │   ├── diriff.h
│   │   │   │   ├── dirs
│   │   │   │   ├── disubcls.c
│   │   │   │   ├── dithunk.c
│   │   │   │   ├── dithunk.h
│   │   │   │   ├── diutil.c
│   │   │   │   ├── diwinnt.c
│   │   │   │   ├── diwinnt.h
│   │   │   │   ├── ffdummy.reg
│   │   │   │   ├── guids.c
│   │   │   │   ├── makefil0
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mkhdr.pl
│   │   │   │   └── valid.c
│   │   │   └── dirs
│   │   ├── dx8/
│   │   │   ├── btnfix/
│   │   │   │   ├── btnfix.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dimap/
│   │   │   │   ├── bc9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── bcnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dimap.cpp
│   │   │   │   ├── dimap.def
│   │   │   │   ├── dimap.h
│   │   │   │   ├── dimap.rc
│   │   │   │   ├── dimapp.h
│   │   │   │   ├── dirs
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── newthrow.cpp
│   │   │   │   ├── obj.c
│   │   │   │   └── sources.inc
│   │   │   ├── diquick/
│   │   │   │   ├── chk.bmp
│   │   │   │   ├── dinput.c
│   │   │   │   ├── diqacq.c
│   │   │   │   ├── diqary.c
│   │   │   │   ├── diqcaps.c
│   │   │   │   ├── diqchk.c
│   │   │   │   ├── diqcpl.c
│   │   │   │   ├── diqdev.c
│   │   │   │   ├── diqdevg.c
│   │   │   │   ├── diqdevj.c
│   │   │   │   ├── diqdevk.c
│   │   │   │   ├── diqdevm.c
│   │   │   │   ├── diqedev.c
│   │   │   │   ├── diqeeff.c
│   │   │   │   ├── diqeobj.c
│   │   │   │   ├── diqeprop.c
│   │   │   │   ├── diqfind.c
│   │   │   │   ├── diqhack.c
│   │   │   │   ├── diqmain.c
│   │   │   │   ├── diqmode.c
│   │   │   │   ├── diqprop.c
│   │   │   │   ├── diqtype.c
│   │   │   │   ├── diquick.c
│   │   │   │   ├── diquick.def
│   │   │   │   ├── diquick.h
│   │   │   │   ├── diquick.mak
│   │   │   │   ├── diquick.rc
│   │   │   │   ├── diquv.c
│   │   │   │   ├── diqvbool.c
│   │   │   │   ├── diqvcal.c
│   │   │   │   ├── diqvedit.c
│   │   │   │   ├── diqvint.c
│   │   │   │   ├── diqvlist.c
│   │   │   │   ├── diqvrang.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dll/
│   │   │   │   ├── bc9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── bcnt/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dilib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win95/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── win95a/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── assert.c
│   │   │   │   ├── common.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── diaddhw.c
│   │   │   │   ├── diaphack.c
│   │   │   │   ├── dical.c
│   │   │   │   ├── dicf.c
│   │   │   │   ├── didenum.c
│   │   │   │   ├── didev.c
│   │   │   │   ├── didev.h
│   │   │   │   ├── didevdf.c
│   │   │   │   ├── didevef.c
│   │   │   │   ├── dieff.c
│   │   │   │   ├── dieffj.c
│   │   │   │   ├── dieffv.c
│   │   │   │   ├── diem.c
│   │   │   │   ├── diem.h
│   │   │   │   ├── diemh.c
│   │   │   │   ├── diemk.c
│   │   │   │   ├── diemm.c
│   │   │   │   ├── dieshep.c
│   │   │   │   ├── diexcl.c
│   │   │   │   ├── diextdll.c
│   │   │   │   ├── diextdll.h
│   │   │   │   ├── digendef.c
│   │   │   │   ├── digenj.c
│   │   │   │   ├── digenk.c
│   │   │   │   ├── digenm.c
│   │   │   │   ├── digenx.c
│   │   │   │   ├── diguid.c
│   │   │   │   ├── dihel.c
│   │   │   │   ├── dihel.h
│   │   │   │   ├── dihid.c
│   │   │   │   ├── dihid.h
│   │   │   │   ├── dihiddat.c
│   │   │   │   ├── dihidenm.c
│   │   │   │   ├── dihidini.c
│   │   │   │   ├── dihidusg.c
│   │   │   │   ├── dijoycfg.c
│   │   │   │   ├── dijoyhid.c
│   │   │   │   ├── dijoyhid.h
│   │   │   │   ├── dijoyreg.c
│   │   │   │   ├── dijoyreg.h
│   │   │   │   ├── dijoytyp.c
│   │   │   │   ├── dilib1.c
│   │   │   │   ├── dilib2.c
│   │   │   │   ├── dilib3.c
│   │   │   │   ├── dilib4.c
│   │   │   │   ├── dilib5.c
│   │   │   │   ├── dilist.c
│   │   │   │   ├── dimapshp.c
│   │   │   │   ├── dimem.c
│   │   │   │   ├── dinput.c
│   │   │   │   ├── dinput.def
│   │   │   │   ├── dinput.fmt
│   │   │   │   ├── dinput.inf
│   │   │   │   ├── dinput.txt
│   │   │   │   ├── dinputi.h
│   │   │   │   ├── dinputpr.h
│   │   │   │   ├── dinputrc.h
│   │   │   │   ├── dinputrc.w
│   │   │   │   ├── dinputv.h
│   │   │   │   ├── diobj.c
│   │   │   │   ├── dioledup.c
│   │   │   │   ├── diport.c
│   │   │   │   ├── diport.h
│   │   │   │   ├── diraw.c
│   │   │   │   ├── direg.c
│   │   │   │   ├── diregutl.c
│   │   │   │   ├── diriff.c
│   │   │   │   ├── diriff.h
│   │   │   │   ├── dirs
│   │   │   │   ├── disubcls.c
│   │   │   │   ├── dithunk.c
│   │   │   │   ├── dithunk.h
│   │   │   │   ├── diutil.c
│   │   │   │   ├── diwinnt.c
│   │   │   │   ├── diwinnt.h
│   │   │   │   ├── ffdummy.reg
│   │   │   │   ├── guids.c
│   │   │   │   ├── hid.htm
│   │   │   │   ├── hidsys.htm
│   │   │   │   ├── kbd.htm
│   │   │   │   ├── makefil0
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sem1.htm
│   │   │   │   ├── semantic.htm
│   │   │   │   ├── sources.inc
│   │   │   │   ├── todo
│   │   │   │   └── valid.c
│   │   │   ├── tdonuts/
│   │   │   │   ├── bangbang.wav
│   │   │   │   ├── bounce.wav
│   │   │   │   ├── c_bang.wav
│   │   │   │   ├── d_bang.wav
│   │   │   │   ├── ddutil.cpp
│   │   │   │   ├── ddutil.h
│   │   │   │   ├── default.mk
│   │   │   │   ├── diutil.cpp
│   │   │   │   ├── diutil.h
│   │   │   │   ├── donuts.bmp
│   │   │   │   ├── donuts.ico
│   │   │   │   ├── dsutil.cpp
│   │   │   │   ├── dsutil.h
│   │   │   │   ├── ffdonuts.cpp
│   │   │   │   ├── ffdonuts.h
│   │   │   │   ├── ffdonuts.mak
│   │   │   │   ├── ffdonuts.rc
│   │   │   │   ├── gunfire.wav
│   │   │   │   ├── hum.wav
│   │   │   │   ├── level.wav
│   │   │   │   ├── makefile
│   │   │   │   ├── p_bang.wav
│   │   │   │   ├── resource.h
│   │   │   │   ├── rev.wav
│   │   │   │   ├── s_bang.wav
│   │   │   │   ├── shield.wav
│   │   │   │   ├── skid.wav
│   │   │   │   ├── sources
│   │   │   │   └── splash.bmp
│   │   │   └── dirs
│   │   ├── dxff/
│   │   │   ├── controls/
│   │   │   │   ├── compass/
│   │   │   │   │   └── res/
│   │   │   │   │       └── cmpsctl.bmp
│   │   │   │   ├── popup/
│   │   │   │   │   └── res/
│   │   │   │   │       └── popupctl.bmp
│   │   │   │   ├── ruler/
│   │   │   │   │   └── res/
│   │   │   │   │       ├── ind_mask.bmp
│   │   │   │   │       ├── indicato.bmp
│   │   │   │   │       ├── left.bmp
│   │   │   │   │       ├── leftend_.bmp
│   │   │   │   │       ├── patpaley.bmp
│   │   │   │   │       ├── right.bmp
│   │   │   │   │       ├── rightend.bmp
│   │   │   │   │       └── tracki.bmp
│   │   │   │   ├── rulerv/
│   │   │   │   │   └── res/
│   │   │   │   │       ├── leftend.bmp
│   │   │   │   │       ├── leftend_.bmp
│   │   │   │   │       ├── patpaley.bmp
│   │   │   │   │       ├── rigend_.bmp
│   │   │   │   │       ├── rightend.bmp
│   │   │   │   │       └── rulevctl.bmp
│   │   │   │   ├── slider/
│   │   │   │   │   └── res/
│   │   │   │   │       ├── rule.bmp
│   │   │   │   │       ├── rule_mas.bmp
│   │   │   │   │       ├── slide.bmp
│   │   │   │   │       ├── slide_ma.bmp
│   │   │   │   │       └── sliderctl.bmp
│   │   │   │   └── sprngwal/
│   │   │   │       ├── res/
│   │   │   │       │   ├── speckleg.bmp
│   │   │   │       │   └── swctl.bmp
│   │   │   │       └── swocx.aps
│   │   │   ├── fedit/
│   │   │   │   ├── forcelib/
│   │   │   │   │   ├── ammoout.frc
│   │   │   │   │   ├── arrow.frc
│   │   │   │   │   ├── bazooka.frc
│   │   │   │   │   ├── blowout.frc
│   │   │   │   │   ├── bltrifle.frc
│   │   │   │   │   ├── cannon.frc
│   │   │   │   │   ├── car1.frc
│   │   │   │   │   ├── car2.frc
│   │   │   │   │   ├── car3.frc
│   │   │   │   │   ├── chaina.frc
│   │   │   │   │   ├── chainb.frc
│   │   │   │   │   ├── chainc.frc
│   │   │   │   │   ├── chainsaw.frc
│   │   │   │   │   ├── click1.frc
│   │   │   │   │   ├── click2.frc
│   │   │   │   │   ├── crosbow1.frc
│   │   │   │   │   ├── crosbow2.frc
│   │   │   │   │   ├── csawing1.frc
│   │   │   │   │   ├── csawing2.frc
│   │   │   │   │   ├── csawing3.frc
│   │   │   │   │   ├── csawing4.frc
│   │   │   │   │   ├── dirt1.frc
│   │   │   │   │   ├── dirt2.frc
│   │   │   │   │   ├── dirt3.frc
│   │   │   │   │   ├── dirt4.frc
│   │   │   │   │   ├── dribble1.frc
│   │   │   │   │   ├── dribble2.frc
│   │   │   │   │   ├── energy1.frc
│   │   │   │   │   ├── energy2.frc
│   │   │   │   │   ├── enginea.frc
│   │   │   │   │   ├── engineb.frc
│   │   │   │   │   ├── enginec.frc
│   │   │   │   │   ├── engined.frc
│   │   │   │   │   ├── flame.frc
│   │   │   │   │   ├── gatling.frc
│   │   │   │   │   ├── guna.frc
│   │   │   │   │   ├── gunb.frc
│   │   │   │   │   ├── helia.frc
│   │   │   │   │   ├── helib.frc
│   │   │   │   │   ├── helic.frc
│   │   │   │   │   ├── helid.frc
│   │   │   │   │   ├── idling.frc
│   │   │   │   │   ├── jump.frc
│   │   │   │   │   ├── land1.frc
│   │   │   │   │   ├── land2.frc
│   │   │   │   │   ├── laser1.frc
│   │   │   │   │   ├── laser2.frc
│   │   │   │   │   ├── laser3.frc
│   │   │   │   │   ├── laser4.frc
│   │   │   │   │   ├── laser5.frc
│   │   │   │   │   ├── laser6.frc
│   │   │   │   │   ├── lightnng.frc
│   │   │   │   │   ├── lsaber.frc
│   │   │   │   │   ├── machineg.frc
│   │   │   │   │   ├── magneta.frc
│   │   │   │   │   ├── magnetb.frc
│   │   │   │   │   ├── magnetc.frc
│   │   │   │   │   ├── mech1.frc
│   │   │   │   │   ├── mech2.frc
│   │   │   │   │   ├── mech3.frc
│   │   │   │   │   ├── missile.frc
│   │   │   │   │   ├── offroad1.frc
│   │   │   │   │   ├── offroad2.frc
│   │   │   │   │   ├── offroad3.frc
│   │   │   │   │   ├── offroad4.frc
│   │   │   │   │   ├── paved1.frc
│   │   │   │   │   ├── paved2.frc
│   │   │   │   │   ├── paved3.frc
│   │   │   │   │   ├── paved4.frc
│   │   │   │   │   ├── pistol.frc
│   │   │   │   │   ├── plasma1.frc
│   │   │   │   │   ├── plasma2.frc
│   │   │   │   │   ├── plasma3.frc
│   │   │   │   │   ├── pogoa.frc
│   │   │   │   │   ├── pogob.frc
│   │   │   │   │   ├── punch.frc
│   │   │   │   │   ├── punched1.frc
│   │   │   │   │   ├── punched2.frc
│   │   │   │   │   ├── rocket1.frc
│   │   │   │   │   ├── rocket2.frc
│   │   │   │   │   ├── rolling.frc
│   │   │   │   │   ├── running1.frc
│   │   │   │   │   ├── running2.frc
│   │   │   │   │   ├── running3.frc
│   │   │   │   │   ├── sabera.frc
│   │   │   │   │   ├── saberb.frc
│   │   │   │   │   ├── saberc.frc
│   │   │   │   │   ├── secdoor1.frc
│   │   │   │   │   ├── secdoor2.frc
│   │   │   │   │   ├── shotgun1.frc
│   │   │   │   │   ├── shotgun2.frc
│   │   │   │   │   ├── shotgun3.frc
│   │   │   │   │   ├── skatea.frc
│   │   │   │   │   ├── skateb.frc
│   │   │   │   │   ├── sliding.frc
│   │   │   │   │   ├── swim1.frc
│   │   │   │   │   ├── swim2.frc
│   │   │   │   │   ├── swim3.frc
│   │   │   │   │   ├── takeoff1.frc
│   │   │   │   │   ├── takeoff2.frc
│   │   │   │   │   ├── takeoff3.frc
│   │   │   │   │   ├── trampa.frc
│   │   │   │   │   ├── trampb.frc
│   │   │   │   │   ├── trampc.frc
│   │   │   │   │   ├── turbulen.frc
│   │   │   │   │   ├── walking.frc
│   │   │   │   │   ├── wall.frc
│   │   │   │   │   ├── windgust.frc
│   │   │   │   │   ├── wsheer1.frc
│   │   │   │   │   └── wsheer2.frc
│   │   │   │   ├── hlp/
│   │   │   │   │   ├── appexit.bmp
│   │   │   │   │   ├── bullet.bmp
│   │   │   │   │   ├── curarw2.bmp
│   │   │   │   │   ├── curarw4.bmp
│   │   │   │   │   ├── curhelp.bmp
│   │   │   │   │   ├── editcopy.bmp
│   │   │   │   │   ├── editcut.bmp
│   │   │   │   │   ├── editpast.bmp
│   │   │   │   │   ├── editundo.bmp
│   │   │   │   │   ├── fedit.hlp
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
│   │   │   │   │   └── scmin.bmp
│   │   │   │   ├── res/
│   │   │   │   │   ├── fedit.ico
│   │   │   │   │   ├── feditdoc.ico
│   │   │   │   │   └── toolbar.bmp
│   │   │   │   ├── samp_ffe/
│   │   │   │   │   ├── ammoout.ffe
│   │   │   │   │   ├── arrow.ffe
│   │   │   │   │   ├── bazooka.ffe
│   │   │   │   │   ├── blowout.ffe
│   │   │   │   │   ├── bltrifle.ffe
│   │   │   │   │   ├── cannon.ffe
│   │   │   │   │   ├── car1.ffe
│   │   │   │   │   ├── car2.ffe
│   │   │   │   │   ├── car3.ffe
│   │   │   │   │   ├── chaina.ffe
│   │   │   │   │   ├── chainb.ffe
│   │   │   │   │   ├── chainc.ffe
│   │   │   │   │   ├── chainsaw.ffe
│   │   │   │   │   ├── click1.ffe
│   │   │   │   │   ├── click2.ffe
│   │   │   │   │   ├── crosbow1.ffe
│   │   │   │   │   ├── crosbow2.ffe
│   │   │   │   │   ├── csawing1.ffe
│   │   │   │   │   ├── csawing2.ffe
│   │   │   │   │   ├── csawing3.ffe
│   │   │   │   │   ├── csawing4.ffe
│   │   │   │   │   ├── dirt1.ffe
│   │   │   │   │   ├── dirt2.ffe
│   │   │   │   │   ├── dirt3.ffe
│   │   │   │   │   ├── dirt4.ffe
│   │   │   │   │   ├── dribble1.ffe
│   │   │   │   │   ├── dribble2.ffe
│   │   │   │   │   ├── energy1.ffe
│   │   │   │   │   ├── energy2.ffe
│   │   │   │   │   ├── enginea.ffe
│   │   │   │   │   ├── engineb.ffe
│   │   │   │   │   ├── enginec.ffe
│   │   │   │   │   ├── engined.ffe
│   │   │   │   │   ├── flame.ffe
│   │   │   │   │   ├── gatling.ffe
│   │   │   │   │   ├── guna.ffe
│   │   │   │   │   ├── gunb.ffe
│   │   │   │   │   ├── helia.ffe
│   │   │   │   │   ├── helib.ffe
│   │   │   │   │   ├── helic.ffe
│   │   │   │   │   ├── helid.ffe
│   │   │   │   │   ├── idling.ffe
│   │   │   │   │   ├── jump.ffe
│   │   │   │   │   ├── land1.ffe
│   │   │   │   │   ├── land2.ffe
│   │   │   │   │   ├── laser1.ffe
│   │   │   │   │   ├── laser2.ffe
│   │   │   │   │   ├── laser3.ffe
│   │   │   │   │   ├── laser4.ffe
│   │   │   │   │   ├── laser5.ffe
│   │   │   │   │   ├── laser6.ffe
│   │   │   │   │   ├── lightnng.ffe
│   │   │   │   │   ├── lsaber.ffe
│   │   │   │   │   ├── machineg.ffe
│   │   │   │   │   ├── magneta.ffe
│   │   │   │   │   ├── magnetb.ffe
│   │   │   │   │   ├── magnetc.ffe
│   │   │   │   │   ├── mech1.ffe
│   │   │   │   │   ├── mech2.ffe
│   │   │   │   │   ├── mech3.ffe
│   │   │   │   │   ├── missile.ffe
│   │   │   │   │   ├── offroad1.ffe
│   │   │   │   │   ├── offroad2.ffe
│   │   │   │   │   ├── offroad3.ffe
│   │   │   │   │   ├── offroad4.ffe
│   │   │   │   │   ├── paved1.ffe
│   │   │   │   │   ├── paved2.ffe
│   │   │   │   │   ├── paved3.ffe
│   │   │   │   │   ├── paved4.ffe
│   │   │   │   │   ├── pistol.ffe
│   │   │   │   │   ├── plasma1.ffe
│   │   │   │   │   ├── plasma2.ffe
│   │   │   │   │   ├── plasma3.ffe
│   │   │   │   │   ├── pogoa.ffe
│   │   │   │   │   ├── pogob.ffe
│   │   │   │   │   ├── punch.ffe
│   │   │   │   │   ├── punched1.ffe
│   │   │   │   │   ├── punched2.ffe
│   │   │   │   │   ├── rocket1.ffe
│   │   │   │   │   ├── rocket2.ffe
│   │   │   │   │   ├── rolling.ffe
│   │   │   │   │   ├── running1.ffe
│   │   │   │   │   ├── running2.ffe
│   │   │   │   │   ├── running3.ffe
│   │   │   │   │   ├── sabera.ffe
│   │   │   │   │   ├── saberb.ffe
│   │   │   │   │   ├── saberc.ffe
│   │   │   │   │   ├── secdoor1.ffe
│   │   │   │   │   ├── secdoor2.ffe
│   │   │   │   │   ├── shotgun1.ffe
│   │   │   │   │   ├── shotgun2.ffe
│   │   │   │   │   ├── shotgun3.ffe
│   │   │   │   │   ├── skatea.ffe
│   │   │   │   │   ├── skateb.ffe
│   │   │   │   │   ├── sliding.ffe
│   │   │   │   │   ├── swim1.ffe
│   │   │   │   │   ├── swim2.ffe
│   │   │   │   │   ├── swim3.ffe
│   │   │   │   │   ├── takeoff1.ffe
│   │   │   │   │   ├── takeoff2.ffe
│   │   │   │   │   ├── takeoff3.ffe
│   │   │   │   │   ├── trampa.ffe
│   │   │   │   │   ├── trampb.ffe
│   │   │   │   │   ├── trampc.ffe
│   │   │   │   │   ├── turbulen.ffe
│   │   │   │   │   ├── walking.ffe
│   │   │   │   │   ├── wall.ffe
│   │   │   │   │   ├── windgust.ffe
│   │   │   │   │   ├── wsheer1.ffe
│   │   │   │   │   └── wsheer2.ffe
│   │   │   │   ├── fedit.chm
│   │   │   │   └── fedit.cpp
│   │   │   ├── ffedit/
│   │   │   │   └── res/
│   │   │   │       ├── bitmap0.bmp
│   │   │   │       ├── bitmap1.bmp
│   │   │   │       ├── bitmap2.bmp
│   │   │   │       ├── bitmap3.bmp
│   │   │   │       ├── bitmap4.bmp
│   │   │   │       ├── bitmap5.bmp
│   │   │   │       ├── bitmapx.bmp
│   │   │   │       ├── bmp00001.bmp
│   │   │   │       ├── effectba.bmp
│   │   │   │       ├── leftrigh.cur
│   │   │   │       ├── smile.bmp
│   │   │   │       ├── toolbar.bmp
│   │   │   │       ├── updown.cur
│   │   │   │       └── vforce.ico
│   │   │   ├── sample/
│   │   │   │   ├── res/
│   │   │   │   │   └── sample.ico
│   │   │   │   └── sample.aps
│   │   │   └── vforce/
│   │   │       ├── res/
│   │   │       │   ├── add_node.cur
│   │   │       │   ├── arrow.cur
│   │   │       │   ├── bitmap4.bmp
│   │   │       │   ├── bitmap5.bmp
│   │   │       │   ├── bmp00001.bmp
│   │   │       │   ├── corner.cur
│   │   │       │   ├── delete_n.cur
│   │   │       │   ├── effectba.bmp
│   │   │       │   ├── ico00001.ico
│   │   │       │   ├── ico00002.ico
│   │   │       │   ├── ico00003.ico
│   │   │       │   ├── icon1.ico
│   │   │       │   ├── idr_tree.ico
│   │   │       │   ├── mano1.bmp
│   │   │       │   ├── nodrop.ico
│   │   │       │   ├── play.ico
│   │   │       │   ├── ppin1.bmp
│   │   │       │   ├── ppin2.bmp
│   │   │       │   ├── push_pin.bmp
│   │   │       │   ├── pushpin.bmp
│   │   │       │   ├── pushpin1.bmp
│   │   │       │   ├── selectio.bmp
│   │   │       │   ├── smile.bmp
│   │   │       │   ├── speckgma.bmp
│   │   │       │   ├── speckleg.bmp
│   │   │       │   ├── stop.ico
│   │   │       │   ├── toolbar.bmp
│   │   │       │   ├── toolbar1.bmp
│   │   │       │   ├── vforcdoc.ico
│   │   │       │   └── vforce.ico
│   │   │       └── vforce.tlb
│   │   ├── ihvmap/
│   │   │   ├── daytona/
│   │   │   │   ├── actc094.ini
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── actc094.ini
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── act_rs.ini
│   │   │   ├── act_rs.png
│   │   │   ├── dimaps.inx
│   │   │   ├── dirs
│   │   │   ├── glmda.ini
│   │   │   ├── glmda.png
│   │   │   ├── glmda_g.ini
│   │   │   ├── glmdgp_g.ini
│   │   │   ├── glmdiggp.ini
│   │   │   ├── glmdiggp.png
│   │   │   ├── gr3001.ini
│   │   │   ├── gr3001.png
│   │   │   ├── gr3001_g.ini
│   │   │   ├── gr4001.ini
│   │   │   ├── gr4001.png
│   │   │   ├── gr4001_g.ini
│   │   │   ├── gr4001_g.png
│   │   │   ├── gr4003.ini
│   │   │   ├── gr4003.png
│   │   │   ├── gr4005.ini
│   │   │   ├── gr4005.png
│   │   │   ├── hammer.ini
│   │   │   ├── ia3002.ini
│   │   │   ├── ia3002_1.png
│   │   │   ├── ia3002_2.png
│   │   │   ├── ia3002_g.ini
│   │   │   ├── lgc202.ini
│   │   │   ├── lgc202.png
│   │   │   ├── lgc207.ini
│   │   │   ├── lgc207.png
│   │   │   ├── lgc209.ini
│   │   │   ├── lgc209.png
│   │   │   ├── lgc20a.ini
│   │   │   ├── lgc20a.png
│   │   │   ├── lgc291.ini
│   │   │   ├── lgc291.png
│   │   │   ├── ms1b.ini
│   │   │   ├── ms1b.png
│   │   │   ├── ms1b_01.png
│   │   │   ├── ms1b_02.png
│   │   │   ├── ms1b_03.png
│   │   │   ├── ms1b_04.png
│   │   │   ├── ms1b_05.png
│   │   │   ├── ms1b_06.png
│   │   │   ├── ms1b_07.png
│   │   │   ├── ms1b_08.png
│   │   │   ├── ms1b_09.png
│   │   │   ├── ms1b_10.png
│   │   │   ├── ms26.ini
│   │   │   ├── ms26.png
│   │   │   ├── ms26_01.png
│   │   │   ├── ms26_02.png
│   │   │   ├── ms26_03.png
│   │   │   ├── ms26_04.png
│   │   │   ├── ms26_05.png
│   │   │   ├── ms26_06.png
│   │   │   ├── ms26_07.png
│   │   │   ├── ms26_08.png
│   │   │   ├── ms27.ini
│   │   │   ├── ms27.png
│   │   │   ├── ms27_1.png
│   │   │   ├── ms27_2.png
│   │   │   ├── ms27_3.png
│   │   │   ├── ms27_4.png
│   │   │   ├── ms27_5.png
│   │   │   ├── ms28.ini
│   │   │   ├── ms28.png
│   │   │   ├── ms28_1.png
│   │   │   ├── ms28_2.png
│   │   │   ├── ms28_3.png
│   │   │   ├── ms28_4.png
│   │   │   ├── ms28_5.png
│   │   │   ├── ms28_6.png
│   │   │   ├── ms28_7.png
│   │   │   ├── ms28_8.png
│   │   │   ├── ms34.ini
│   │   │   ├── ms34.png
│   │   │   ├── ms34_01.png
│   │   │   ├── ms34_02.png
│   │   │   ├── ms34_03.png
│   │   │   ├── ms34_04.png
│   │   │   ├── ms34_05.png
│   │   │   ├── ms34_06.png
│   │   │   ├── ms34_07.png
│   │   │   ├── ms34_08.png
│   │   │   ├── ms34_g.ini
│   │   │   ├── ms3b.ini
│   │   │   ├── ms3b.png
│   │   │   ├── ms3b_1.png
│   │   │   ├── ms3b_2.png
│   │   │   ├── ms3b_3.png
│   │   │   ├── ms3b_4.png
│   │   │   ├── ms3b_a.png
│   │   │   ├── ms3b_c.png
│   │   │   ├── ms3b_m.png
│   │   │   ├── ms3b_t.png
│   │   │   ├── ms56.ini
│   │   │   ├── ms56.png
│   │   │   ├── ms56_1.png
│   │   │   ├── ms56_10.png
│   │   │   ├── ms56_2.png
│   │   │   ├── ms56_3.png
│   │   │   ├── ms56_4.png
│   │   │   ├── ms56_5.png
│   │   │   ├── ms56_6.png
│   │   │   ├── ms56_7.png
│   │   │   ├── ms56_8.png
│   │   │   ├── ms56_9.png
│   │   │   ├── ms6.ini
│   │   │   ├── ms6.png
│   │   │   ├── ms6_1.png
│   │   │   ├── ms6_10.png
│   │   │   ├── ms6_2.png
│   │   │   ├── ms6_3.png
│   │   │   ├── ms6_4.png
│   │   │   ├── ms6_5.png
│   │   │   ├── ms6_6.png
│   │   │   ├── ms6_7.png
│   │   │   ├── ms6_8.png
│   │   │   ├── ms6_9.png
│   │   │   ├── ms6_g.ini
│   │   │   ├── ms7.ini
│   │   │   ├── ms7.png
│   │   │   ├── ms7_1.png
│   │   │   ├── ms7_2.png
│   │   │   ├── ms7_3.png
│   │   │   ├── ms7_4.png
│   │   │   ├── ms7_5.png
│   │   │   ├── ms7_6.png
│   │   │   ├── ms7_7.png
│   │   │   ├── ms7_8.png
│   │   │   ├── ms7_9.png
│   │   │   ├── ms7_g.ini
│   │   │   ├── ms8.ini
│   │   │   ├── ms8.png
│   │   │   ├── ms8_1.png
│   │   │   ├── ms8_10.png
│   │   │   ├── ms8_2.png
│   │   │   ├── ms8_3.png
│   │   │   ├── ms8_4.png
│   │   │   ├── ms8_5.png
│   │   │   ├── ms8_6.png
│   │   │   ├── ms8_7.png
│   │   │   ├── ms8_8.png
│   │   │   ├── ms8_9.png
│   │   │   ├── ms8_g.ini
│   │   │   ├── mse.ini
│   │   │   ├── mse.png
│   │   │   ├── mse_1.png
│   │   │   ├── mse_10.png
│   │   │   ├── mse_2.png
│   │   │   ├── mse_3.png
│   │   │   ├── mse_4.png
│   │   │   ├── mse_5.png
│   │   │   ├── mse_6.png
│   │   │   ├── mse_7.png
│   │   │   ├── mse_8.png
│   │   │   ├── mse_9.png
│   │   │   ├── mse_g.ini
│   │   │   ├── msf1f.ini
│   │   │   ├── msf1f.png
│   │   │   ├── msf1f_1.png
│   │   │   ├── msf1f_10.png
│   │   │   ├── msf1f_2.png
│   │   │   ├── msf1f_3.png
│   │   │   ├── msf1f_4.png
│   │   │   ├── msf1f_5.png
│   │   │   ├── msf1f_6.png
│   │   │   ├── msf1f_7.png
│   │   │   ├── msf1f_8.png
│   │   │   ├── msf1f_9.png
│   │   │   ├── msf1f_g.ini
│   │   │   ├── msprw.ini
│   │   │   ├── msprw.png
│   │   │   ├── msprw_1.png
│   │   │   ├── msprw_2.png
│   │   │   ├── msprw_3.png
│   │   │   ├── msprw_4.png
│   │   │   ├── msprw_5.png
│   │   │   ├── msprw_6.png
│   │   │   ├── msprw_7.png
│   │   │   ├── msprw_8.png
│   │   │   ├── raiderpd.ini
│   │   │   ├── sources.inc
│   │   │   ├── sv-262e1.png
│   │   │   ├── sv-262e3.png
│   │   │   ├── sv-262e4.png
│   │   │   ├── sv2511.png
│   │   │   └── sv2512.png
│   │   ├── pid/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── assert.c
│   │   │   ├── baggage.h
│   │   │   ├── clsfact.c
│   │   │   ├── debug.h
│   │   │   ├── default.mk
│   │   │   ├── dimem.c
│   │   │   ├── dirs
│   │   │   ├── effdrv.c
│   │   │   ├── guids.c
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── pid.def
│   │   │   ├── pid.rc
│   │   │   ├── pideff.c
│   │   │   ├── pidhid.c
│   │   │   ├── pidi.h
│   │   │   ├── pidinit.c
│   │   │   ├── pidop.c
│   │   │   ├── pidparam.c
│   │   │   ├── pidpr.h
│   │   │   ├── pidrd.c
│   │   │   ├── pidreg.c
│   │   │   ├── pidusg.h
│   │   │   ├── sources.inc
│   │   │   └── usgtxt.c
│   │   ├── sys/
│   │   │   ├── test/
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── systest.cpp
│   │   │   │   ├── systest.dsp
│   │   │   │   └── systest.dsw
│   │   │   ├── dinput.c
│   │   │   ├── dinput.inf
│   │   │   ├── dinput.rc
│   │   │   ├── dinputs.h
│   │   │   ├── kbdmou.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   └── readme.txt
│   ├── dmusic/
│   │   ├── dmband/
│   │   │   ├── bcnt/
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── alist.cpp
│   │   │   ├── bandinst.cpp
│   │   │   ├── bandinst.h
│   │   │   ├── bandtrk.cpp
│   │   │   ├── bandtrk.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── dmband.cpp
│   │   │   ├── dmband.def
│   │   │   ├── dmband.dsp
│   │   │   ├── dmband.dsw
│   │   │   ├── dmband.rc
│   │   │   ├── dmbandp.h
│   │   │   ├── dmbdll.cpp
│   │   │   ├── dmbndtrk.h
│   │   │   ├── dmstrm.cpp
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── opnew.cpp
│   │   │   ├── pchmap.cpp
│   │   │   ├── pchmap.h
│   │   │   └── sources.inc
│   │   ├── dmcompos/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── aariff.h
│   │   │   ├── composin.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── dmcmpdll.cpp
│   │   │   ├── dmcomp2.cpp
│   │   │   ├── dmcompos.cpp
│   │   │   ├── dmcompos.def
│   │   │   ├── dmcompos.dsp
│   │   │   ├── dmcompos.dsw
│   │   │   ├── dmcompos.h
│   │   │   ├── dmcompos.rc
│   │   │   ├── dmcompp.h
│   │   │   ├── dmpers.cpp
│   │   │   ├── dmpers.h
│   │   │   ├── dmtempl.cpp
│   │   │   ├── dmtempl.h
│   │   │   ├── fileio.cpp
│   │   │   ├── iodmcomp.h
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── opnew.cpp
│   │   │   ├── perstrk.cpp
│   │   │   ├── perstrk.h
│   │   │   ├── sjpers.h
│   │   │   ├── sources.inc
│   │   │   ├── spsttrk.cpp
│   │   │   ├── spsttrk.h
│   │   │   ├── str.cpp
│   │   │   ├── str.h
│   │   │   ├── templats.h
│   │   │   ├── tlist.cpp
│   │   │   └── tlist.h
│   │   ├── dmime/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── alist.cpp
│   │   │   ├── audpath.cpp
│   │   │   ├── audpath.h
│   │   │   ├── curve.h
│   │   │   ├── curvetrk.cpp
│   │   │   ├── curvetrk.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── dmgraph.cpp
│   │   │   ├── dmgraph.h
│   │   │   ├── dmhall.cpp
│   │   │   ├── dmime.d
│   │   │   ├── dmime.def
│   │   │   ├── dmime.dsp
│   │   │   ├── dmime.dsw
│   │   │   ├── dmime.h
│   │   │   ├── dmime.rc
│   │   │   ├── dmime_i.c
│   │   │   ├── dmperf.cpp
│   │   │   ├── dmperf.h
│   │   │   ├── dmprfdll.cpp
│   │   │   ├── dmprfdll.h
│   │   │   ├── dmsegobj.cpp
│   │   │   ├── dmsegobj.h
│   │   │   ├── dmsstobj.cpp
│   │   │   ├── dmsstobj.h
│   │   │   ├── dmstrm.cpp
│   │   │   ├── lyrictrk.cpp
│   │   │   ├── lyrictrk.h
│   │   │   ├── marktrk.cpp
│   │   │   ├── marktrk.h
│   │   │   ├── midifile.cpp
│   │   │   ├── midifile.h
│   │   │   ├── mutx.cpp
│   │   │   ├── mutx.h
│   │   │   ├── ntfylist.h
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── opnew.cpp
│   │   │   ├── paramtrk.cpp
│   │   │   ├── paramtrk.h
│   │   │   ├── pchmap.cpp
│   │   │   ├── pchmap.h
│   │   │   ├── queue.cpp
│   │   │   ├── segtrtrk.cpp
│   │   │   ├── segtrtrk.h
│   │   │   ├── seqtrack.cpp
│   │   │   ├── seqtrack.h
│   │   │   ├── smartref.cpp
│   │   │   ├── song.cpp
│   │   │   ├── song.h
│   │   │   ├── sources.inc
│   │   │   ├── sysextrk.cpp
│   │   │   ├── sysextrk.h
│   │   │   ├── template.h
│   │   │   ├── tempotrk.cpp
│   │   │   ├── tempotrk.h
│   │   │   ├── trackhelp.cpp
│   │   │   ├── trklist.h
│   │   │   ├── tsigtrk.cpp
│   │   │   ├── tsigtrk.h
│   │   │   ├── wavtrack.cpp
│   │   │   └── wavtrack.h
│   │   ├── dmloader/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── alist.cpp
│   │   │   ├── container.cpp
│   │   │   ├── container.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── dll.cpp
│   │   │   ├── dmloader.dsp
│   │   │   ├── dmloader.dsw
│   │   │   ├── dmloader.rc
│   │   │   ├── guids.cpp
│   │   │   ├── ima.h
│   │   │   ├── loader.cpp
│   │   │   ├── loader.d
│   │   │   ├── loader.def
│   │   │   ├── loader.h
│   │   │   ├── object.cpp
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── opnew.cpp
│   │   │   ├── riff.h
│   │   │   ├── sources.inc
│   │   │   └── stream.cpp
│   │   ├── dmscript/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── activescript.cpp
│   │   │   ├── activescript.h
│   │   │   ├── autaudiopath.cpp
│   │   │   ├── autaudiopath.h
│   │   │   ├── autaudiopathconfig.cpp
│   │   │   ├── autaudiopathconfig.h
│   │   │   ├── autbaseimp.h
│   │   │   ├── autbaseimp.inl
│   │   │   ├── autconstants.cpp
│   │   │   ├── autconstants.h
│   │   │   ├── authelper.cpp
│   │   │   ├── authelper.h
│   │   │   ├── autperformance.cpp
│   │   │   ├── autperformance.h
│   │   │   ├── autsegment.cpp
│   │   │   ├── autsegment.h
│   │   │   ├── autsegmentstate.cpp
│   │   │   ├── autsegmentstate.h
│   │   │   ├── autsong.cpp
│   │   │   ├── autsong.h
│   │   │   ├── containerdisp.cpp
│   │   │   ├── containerdisp.h
│   │   │   ├── debug.cpp
│   │   │   ├── dirs
│   │   │   ├── dll.cpp
│   │   │   ├── dll.def
│   │   │   ├── dll.h
│   │   │   ├── dll.rc
│   │   │   ├── dmscript.cpp
│   │   │   ├── dmscript.dsp
│   │   │   ├── dmscript.dsw
│   │   │   ├── dmscript.h
│   │   │   ├── dmstrm.cpp
│   │   │   ├── engcontrol.cpp
│   │   │   ├── engcontrol.h
│   │   │   ├── engdisp.cpp
│   │   │   ├── engdisp.h
│   │   │   ├── engerror.cpp
│   │   │   ├── engerror.h
│   │   │   ├── engexec.cpp
│   │   │   ├── engexec.h
│   │   │   ├── engexpr.cpp
│   │   │   ├── engexpr.h
│   │   │   ├── enginc.cpp
│   │   │   ├── enginc.h
│   │   │   ├── engine.cpp
│   │   │   ├── engine.h
│   │   │   ├── englex.cpp
│   │   │   ├── englex.h
│   │   │   ├── englog.cpp
│   │   │   ├── englog.h
│   │   │   ├── englookup.cpp
│   │   │   ├── englookup.h
│   │   │   ├── engparse.cpp
│   │   │   ├── engparse.h
│   │   │   ├── globaldisp.cpp
│   │   │   ├── globaldisp.h
│   │   │   ├── guids.cpp
│   │   │   ├── notes.txt
│   │   │   ├── oleaut.cpp
│   │   │   ├── oleaut.h
│   │   │   ├── oledll.cpp
│   │   │   ├── packexception.cpp
│   │   │   ├── packexception.h
│   │   │   ├── scriptthread.cpp
│   │   │   ├── scriptthread.h
│   │   │   ├── smartref.cpp
│   │   │   ├── sources.inc
│   │   │   ├── sourcetext.cpp
│   │   │   ├── sourcetext.h
│   │   │   ├── stdinc.h
│   │   │   ├── track.cpp
│   │   │   ├── track.h
│   │   │   ├── trackhelp.cpp
│   │   │   ├── trackshared.cpp
│   │   │   ├── trackshared.h
│   │   │   ├── unkhelp.cpp
│   │   │   ├── unkhelp.h
│   │   │   ├── workthread.cpp
│   │   │   └── workthread.h
│   │   ├── dmstyle/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── aariff.h
│   │   │   ├── alist.cpp
│   │   │   ├── audtrk.cpp
│   │   │   ├── audtrk.h
│   │   │   ├── chordtrk.cpp
│   │   │   ├── chordtrk.h
│   │   │   ├── cmmdtrk.cpp
│   │   │   ├── cmmdtrk.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── dmfourcc.h
│   │   │   ├── dmpublic.h
│   │   │   ├── dmsect.cpp
│   │   │   ├── dmsect.h
│   │   │   ├── dmstydll.cpp
│   │   │   ├── dmstyle.cpp
│   │   │   ├── dmstyle.d
│   │   │   ├── dmstyle.def
│   │   │   ├── dmstyle.dsp
│   │   │   ├── dmstyle.dsw
│   │   │   ├── dmstyle.h
│   │   │   ├── dmstyle.rc
│   │   │   ├── dmstyle2.cpp
│   │   │   ├── dmstyle2.h
│   │   │   ├── dmstylep.h
│   │   │   ├── fileio.cpp
│   │   │   ├── filter.cpp
│   │   │   ├── filter.h
│   │   │   ├── iostru.h
│   │   │   ├── mgentrk.cpp
│   │   │   ├── mgentrk.h
│   │   │   ├── motiftrk.cpp
│   │   │   ├── motiftrk.h
│   │   │   ├── mutetrk.cpp
│   │   │   ├── mutetrk.h
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── opnew.cpp
│   │   │   ├── ptrntrk.cpp
│   │   │   ├── ptrntrk.h
│   │   │   ├── score.h
│   │   │   ├── sjdefs.h
│   │   │   ├── sources.inc
│   │   │   ├── str.cpp
│   │   │   ├── str.h
│   │   │   ├── styletrk.cpp
│   │   │   ├── styletrk.h
│   │   │   ├── timesig.h
│   │   │   ├── tlist.cpp
│   │   │   └── tlist.h
│   │   ├── dmsynth/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── adapter.cpp
│   │   │   ├── cclock.h
│   │   │   ├── clib.c
│   │   │   ├── clist.cpp
│   │   │   ├── clist.h
│   │   │   ├── common.h
│   │   │   ├── control.cpp
│   │   │   ├── csynth.cpp
│   │   │   ├── csynth.h
│   │   │   ├── ddkreadme.txt
│   │   │   ├── ddksources
│   │   │   ├── ddksynth.htm
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── dmsynth.cpp
│   │   │   ├── dmsynth.def
│   │   │   ├── dmsynth.dsp
│   │   │   ├── dmsynth.dsw
│   │   │   ├── dmsynth.rc
│   │   │   ├── dslink.cpp
│   │   │   ├── dslink.h
│   │   │   ├── error.h
│   │   │   ├── float.cpp
│   │   │   ├── float.h
│   │   │   ├── fparms.h
│   │   │   ├── guids.cpp
│   │   │   ├── instr.cpp
│   │   │   ├── kernhelp.cpp
│   │   │   ├── kernhelp.h
│   │   │   ├── midi.cpp
│   │   │   ├── miniport.cpp
│   │   │   ├── misc.h
│   │   │   ├── mix.cpp
│   │   │   ├── mixc.cpp
│   │   │   ├── mixf.cpp
│   │   │   ├── mixmulti.cpp
│   │   │   ├── mmdebug.h
│   │   │   ├── mmx.cpp
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── opnew.cpp
│   │   │   ├── plclock.cpp
│   │   │   ├── plclock.h
│   │   │   ├── private.h
│   │   │   ├── simple.h
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── sverb.c
│   │   │   ├── sverb.h
│   │   │   ├── synth.h
│   │   │   ├── syslink.cpp
│   │   │   ├── syslink.h
│   │   │   ├── umsynth.cpp
│   │   │   ├── umsynth.h
│   │   │   └── voice.cpp
│   │   ├── dmtool/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── toolprops/
│   │   │   │   ├── controlhelp.cpp
│   │   │   │   ├── controlhelp.h
│   │   │   │   ├── durationpage.cpp
│   │   │   │   ├── durationpage.h
│   │   │   │   ├── durationpage.rgs
│   │   │   │   ├── echopage.cpp
│   │   │   │   ├── echopage.h
│   │   │   │   ├── quantizepage.cpp
│   │   │   │   ├── quantizepage.h
│   │   │   │   ├── quantizepage.rgs
│   │   │   │   ├── resource.h
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── timeshiftpage.cpp
│   │   │   │   ├── timeshiftpage.h
│   │   │   │   ├── timeshiftpage.rgs
│   │   │   │   ├── toolprops.cpp
│   │   │   │   ├── toolprops.dsp
│   │   │   │   ├── toolprops.h
│   │   │   │   ├── toolprops_i.c
│   │   │   │   ├── transposepage.cpp
│   │   │   │   └── transposepage.h
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── alist.cpp
│   │   │   ├── basetool.cpp
│   │   │   ├── basetool.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── dll.cpp
│   │   │   ├── dmobase.h
│   │   │   ├── dmtool.def
│   │   │   ├── dmtool.dsp
│   │   │   ├── dmtool.dsw
│   │   │   ├── dmtool.rc
│   │   │   ├── duration.cpp
│   │   │   ├── duration.h
│   │   │   ├── echo.cpp
│   │   │   ├── echo.h
│   │   │   ├── guids.cpp
│   │   │   ├── medparam_i.c
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── param.cpp
│   │   │   ├── param.h
│   │   │   ├── quantize.cpp
│   │   │   ├── quantize.h
│   │   │   ├── sources.inc
│   │   │   ├── swing.cpp
│   │   │   ├── swing.h
│   │   │   ├── timeshift.cpp
│   │   │   ├── timeshift.h
│   │   │   ├── toolhelp.cpp
│   │   │   ├── toolhelp.h
│   │   │   ├── toolprop_i.c
│   │   │   ├── tools.h
│   │   │   ├── transpose.cpp
│   │   │   ├── transpose.h
│   │   │   ├── velocity.cpp
│   │   │   └── velocity.h
│   │   ├── dmtoolprp/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── controlhelp.cpp
│   │   │   ├── controlhelp.h
│   │   │   ├── dirs
│   │   │   ├── durationpage.cpp
│   │   │   ├── durationpage.h
│   │   │   ├── durationpage.rgs
│   │   │   ├── echopage.cpp
│   │   │   ├── echopage.h
│   │   │   ├── echopage.rgs
│   │   │   ├── quantizepage.cpp
│   │   │   ├── quantizepage.h
│   │   │   ├── quantizepage.rgs
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── swingpage.cpp
│   │   │   ├── swingpage.h
│   │   │   ├── swingpage.rgs
│   │   │   ├── timeshiftpage.cpp
│   │   │   ├── timeshiftpage.h
│   │   │   ├── timeshiftpage.rgs
│   │   │   ├── toolprops.cpp
│   │   │   ├── toolprops.def
│   │   │   ├── toolprops.dsp
│   │   │   ├── toolprops.h
│   │   │   ├── toolprops.idl
│   │   │   ├── toolprops.rc
│   │   │   ├── transposepage.cpp
│   │   │   ├── transposepage.h
│   │   │   ├── transposepage.rgs
│   │   │   ├── velocitypage.cpp
│   │   │   ├── velocitypage.h
│   │   │   └── velocitypage.rgs
│   │   ├── dmusic/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── alist.cpp
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── des8.h
│   │   │   ├── dirs
│   │   │   ├── dlsstrm.cpp
│   │   │   ├── dlsstrm.h
│   │   │   ├── dmart.cpp
│   │   │   ├── dmart.h
│   │   │   ├── dmbuffer.cpp
│   │   │   ├── dmclock.cpp
│   │   │   ├── dmcollec.cpp
│   │   │   ├── dmcollec.h
│   │   │   ├── dmcount.h
│   │   │   ├── dmcrchk.cpp
│   │   │   ├── dmcrchk.h
│   │   │   ├── dmdlinst.cpp
│   │   │   ├── dmdlinst.h
│   │   │   ├── dmdll.cpp
│   │   │   ├── dmdload.cpp
│   │   │   ├── dmdload.h
│   │   │   ├── dmdsclk.cpp
│   │   │   ├── dmecport.cpp
│   │   │   ├── dmeport.cpp
│   │   │   ├── dmeport.h
│   │   │   ├── dmerport.cpp
│   │   │   ├── dmextchk.cpp
│   │   │   ├── dmextchk.h
│   │   │   ├── dminsobj.cpp
│   │   │   ├── dminsobj.h
│   │   │   ├── dminstru.cpp
│   │   │   ├── dminstru.h
│   │   │   ├── dmksclk.cpp
│   │   │   ├── dmpcclk.cpp
│   │   │   ├── dmport.cpp
│   │   │   ├── dmportdl.cpp
│   │   │   ├── dmportdl.h
│   │   │   ├── dmregion.cpp
│   │   │   ├── dmregion.h
│   │   │   ├── dmsport.cpp
│   │   │   ├── dmsport7.cpp
│   │   │   ├── dmsport7.h
│   │   │   ├── dmsport8.cpp
│   │   │   ├── dmsport8.h
│   │   │   ├── dmsysclk.cpp
│   │   │   ├── dmusic.cpp
│   │   │   ├── dmusic.def
│   │   │   ├── dmusic.dsp
│   │   │   ├── dmusic.dsw
│   │   │   ├── dmusic.rc
│   │   │   ├── dmusicp.h
│   │   │   ├── dmvoice.cpp
│   │   │   ├── dmvoice.h
│   │   │   ├── dmwavobj.cpp
│   │   │   ├── dmwavobj.h
│   │   │   ├── dsutil.cpp
│   │   │   ├── dswave.cpp
│   │   │   ├── dswave.h
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── opnew.cpp
│   │   │   ├── resource.h
│   │   │   ├── suwrap.cpp
│   │   │   ├── suwrap.h
│   │   │   ├── sysaudio.cpp
│   │   │   └── tlist.h
│   │   ├── dmusic16/
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── alloc.c
│   │   │   ├── cmphlp.inc
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── device.c
│   │   │   ├── dirs
│   │   │   ├── dmhelp.asm
│   │   │   ├── dmusic16.c
│   │   │   ├── dmusic16.def
│   │   │   ├── dmusic16.h
│   │   │   ├── dmusic16.rc
│   │   │   ├── dmusic16.rcv
│   │   │   ├── equeue.c
│   │   │   ├── libentry.asm
│   │   │   ├── list.c
│   │   │   ├── locks.c
│   │   │   ├── locks.h
│   │   │   ├── midiin.c
│   │   │   ├── midiout.c
│   │   │   ├── mm.inc
│   │   │   ├── mmdevldr.asm
│   │   │   ├── mmdevldr.inc
│   │   │   ├── mmsystem.inc
│   │   │   ├── preclude.h
│   │   │   ├── res.h
│   │   │   └── uldiv.asm
│   │   ├── dmusic32/
│   │   │   ├── i386/
│   │   │   │   └── readme.txt
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── devioctl.cpp
│   │   │   ├── dirs
│   │   │   ├── dm32dll.cpp
│   │   │   ├── dm32p.h
│   │   │   ├── dmeport.cpp
│   │   │   ├── dmthunk.h
│   │   │   ├── dmthunk.thk
│   │   │   ├── dmusic32.def
│   │   │   ├── dmusic32.h
│   │   │   ├── dmusic32.rc
│   │   │   ├── enumport.cpp
│   │   │   ├── mmdevldr.h
│   │   │   ├── opnew.cpp
│   │   │   └── tpool.h
│   │   ├── dswave/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── dll.cpp
│   │   │   ├── dmstrm.cpp
│   │   │   ├── dswave.def
│   │   │   ├── dswave.dsp
│   │   │   ├── dswave.h
│   │   │   ├── dswave.rc
│   │   │   ├── foo
│   │   │   ├── guids.cpp
│   │   │   ├── ima.h
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── riff.h
│   │   │   ├── sources.inc
│   │   │   ├── stream.cpp
│   │   │   ├── viewport.cpp
│   │   │   ├── wave.cpp
│   │   │   ├── waveutil.cpp
│   │   │   └── waveutil.h
│   │   ├── shared/
│   │   │   ├── alist.cpp
│   │   │   ├── alist.h
│   │   │   ├── debug.h
│   │   │   ├── dmscriptautguids.h
│   │   │   ├── dmstrm.cpp
│   │   │   ├── dmstrm.h
│   │   │   ├── dmusiccp.h
│   │   │   ├── dmusicp.h
│   │   │   ├── miscutil.h
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── smartref.h
│   │   │   ├── tlist.cpp
│   │   │   ├── tlist.h
│   │   │   ├── toolprops_i.h
│   │   │   ├── tpool.h
│   │   │   ├── trackhelp.h
│   │   │   ├── trackhelp.inl
│   │   │   ├── validate.h
│   │   │   └── validp.h
│   │   ├── dirs
│   │   └── dmusic.inc
│   ├── dplay/
│   │   ├── bldcfg/
│   │   │   ├── dpcustrc.h
│   │   │   ├── dpvbld.inc
│   │   │   ├── dpvcfg.h
│   │   │   ├── dxbld.inc
│   │   │   ├── dxcfg.h
│   │   │   ├── gamevoice.h
│   │   │   ├── gvbld.inc
│   │   │   ├── gvcfg.h
│   │   │   ├── msgvbits.inf
│   │   │   ├── msrgbits.inf
│   │   │   ├── msrgbld.inc
│   │   │   └── msrgcfg.h
│   │   ├── dnet/
│   │   │   ├── common/
│   │   │   │   ├── bilink.cpp
│   │   │   │   ├── bilink.h
│   │   │   │   ├── callstack.h
│   │   │   │   ├── classbilink.h
│   │   │   │   ├── classfpm.h
│   │   │   │   ├── classhash.h
│   │   │   │   ├── classhashvc.h
│   │   │   │   ├── comutil.cpp
│   │   │   │   ├── comutil.h
│   │   │   │   ├── contextcfpm.h
│   │   │   │   ├── createin.h
│   │   │   │   ├── creg.cpp
│   │   │   │   ├── creg.h
│   │   │   │   ├── dncmni.h
│   │   │   │   ├── dndbg.cpp
│   │   │   │   ├── dndbg.h
│   │   │   │   ├── dneterrors.cpp
│   │   │   │   ├── dneterrors.h
│   │   │   │   ├── dvcslock.h
│   │   │   │   ├── fpm.cpp
│   │   │   │   ├── fpm.h
│   │   │   │   ├── guidutil.cpp
│   │   │   │   ├── guidutil.h
│   │   │   │   ├── in_def.h
│   │   │   │   ├── lockedccfpm.h
│   │   │   │   ├── lockedcfpm.h
│   │   │   │   ├── lockedcontextfixedpool.h
│   │   │   │   ├── lockedpool.h
│   │   │   │   ├── makefile
│   │   │   │   ├── memlog.h
│   │   │   │   ├── ministack.h
│   │   │   │   ├── osind.cpp
│   │   │   │   ├── osind.h
│   │   │   │   ├── packbuff.cpp
│   │   │   │   ├── packbuff.h
│   │   │   │   ├── perfinfo.cpp
│   │   │   │   ├── perfinfo.h
│   │   │   │   ├── perfmacs.h
│   │   │   │   ├── rcbuffer.cpp
│   │   │   │   ├── rcbuffer.h
│   │   │   │   ├── readwritelock.cpp
│   │   │   │   ├── readwritelock.h
│   │   │   │   ├── sources
│   │   │   │   ├── strutils.cpp
│   │   │   │   ├── strutils.h
│   │   │   │   └── threadlocalptrs.h
│   │   │   ├── core/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── appdesc.cpp
│   │   │   │   ├── appdesc.h
│   │   │   │   ├── async.cpp
│   │   │   │   ├── async.h
│   │   │   │   ├── asyncop.cpp
│   │   │   │   ├── asyncop.h
│   │   │   │   ├── callbackthread.h
│   │   │   │   ├── cancel.cpp
│   │   │   │   ├── cancel.h
│   │   │   │   ├── caps.cpp
│   │   │   │   ├── caps.h
│   │   │   │   ├── classfac.h
│   │   │   │   ├── client.cpp
│   │   │   │   ├── client.h
│   │   │   │   ├── common.cpp
│   │   │   │   ├── common.h
│   │   │   │   ├── comstuff.h
│   │   │   │   ├── connect.h
│   │   │   │   ├── connection.cpp
│   │   │   │   ├── connection.h
│   │   │   │   ├── coreclassfac.cpp
│   │   │   │   ├── coreconnect.cpp
│   │   │   │   ├── coredllmain.cpp
│   │   │   │   ├── corehandletable.cpp
│   │   │   │   ├── corepools.cpp
│   │   │   │   ├── corereceive.cpp
│   │   │   │   ├── corevoice.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── disconnect.cpp
│   │   │   │   ├── dncore.h
│   │   │   │   ├── dncorei.h
│   │   │   │   ├── dnet.def
│   │   │   │   ├── dnet.rc
│   │   │   │   ├── dpprot.h
│   │   │   │   ├── enum_sp.cpp
│   │   │   │   ├── enum_sp.h
│   │   │   │   ├── enumhosts.cpp
│   │   │   │   ├── enumhosts.h
│   │   │   │   ├── globals.cpp
│   │   │   │   ├── groupcon.cpp
│   │   │   │   ├── groupcon.h
│   │   │   │   ├── groupmem.cpp
│   │   │   │   ├── groupmem.h
│   │   │   │   ├── handletable.h
│   │   │   │   ├── memoryfpm.cpp
│   │   │   │   ├── memoryfpm.h
│   │   │   │   ├── message.cpp
│   │   │   │   ├── message.h
│   │   │   │   ├── migration.cpp
│   │   │   │   ├── msghandler.cpp
│   │   │   │   ├── nametable.cpp
│   │   │   │   ├── nametable.h
│   │   │   │   ├── ntentry.cpp
│   │   │   │   ├── ntentry.h
│   │   │   │   ├── ntop.h
│   │   │   │   ├── ntoplist.cpp
│   │   │   │   ├── ntoplist.h
│   │   │   │   ├── paramval.cpp
│   │   │   │   ├── paramval.h
│   │   │   │   ├── peer.cpp
│   │   │   │   ├── peer.h
│   │   │   │   ├── pendingdel.h
│   │   │   │   ├── pools.h
│   │   │   │   ├── protocol.cpp
│   │   │   │   ├── protocol.h
│   │   │   │   ├── queuedmsg.cpp
│   │   │   │   ├── queuedmsg.h
│   │   │   │   ├── receive.h
│   │   │   │   ├── request.cpp
│   │   │   │   ├── request.h
│   │   │   │   ├── server.cpp
│   │   │   │   ├── server.h
│   │   │   │   ├── servprov.cpp
│   │   │   │   ├── servprov.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── spmessages.cpp
│   │   │   │   ├── spmessages.h
│   │   │   │   ├── syncevent.cpp
│   │   │   │   ├── syncevent.h
│   │   │   │   ├── user.cpp
│   │   │   │   ├── user.h
│   │   │   │   ├── verify.cpp
│   │   │   │   ├── verify.h
│   │   │   │   ├── voice.h
│   │   │   │   ├── worker.cpp
│   │   │   │   ├── worker.h
│   │   │   │   └── workerjob.h
│   │   │   ├── dnaddress/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── addbase.cpp
│   │   │   │   ├── addbase.h
│   │   │   │   ├── addbld.h
│   │   │   │   ├── addclassfac.cpp
│   │   │   │   ├── addcore.cpp
│   │   │   │   ├── addcore.h
│   │   │   │   ├── adddllmain.cpp
│   │   │   │   ├── addglobals.cpp
│   │   │   │   ├── addint.cpp
│   │   │   │   ├── addint.h
│   │   │   │   ├── addparse.cpp
│   │   │   │   ├── addparse.h
│   │   │   │   ├── addtcp.cpp
│   │   │   │   ├── addtcp.h
│   │   │   │   ├── classfac.h
│   │   │   │   ├── comstuff.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dnadd.def
│   │   │   │   ├── dnadd.rc
│   │   │   │   ├── dnaddri.h
│   │   │   │   ├── dplegacy.cpp
│   │   │   │   ├── dplegacy.h
│   │   │   │   ├── dplegacyguid.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── strcache.cpp
│   │   │   │   └── strcache.h
│   │   │   ├── dpnsvr/
│   │   │   │   ├── dpnsvlib/
│   │   │   │   │   ├── dnsvlibi.h
│   │   │   │   │   ├── dpnsvlib.cpp
│   │   │   │   │   ├── dpnsvlib.h
│   │   │   │   │   ├── dpnsvrq.cpp
│   │   │   │   │   ├── dpnsvrq.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dpnsvr/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dnsvri.h
│   │   │   │   │   ├── dpnsvr.cpp
│   │   │   │   │   ├── dpnsvr.rc
│   │   │   │   │   ├── dpsvr8.cpp
│   │   │   │   │   ├── dpsvr8.h
│   │   │   │   │   ├── proctbl.cpp
│   │   │   │   │   ├── proctbl.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── inc/
│   │   │   │   │   ├── dpnsdef.h
│   │   │   │   │   └── dpnsvmsg.h
│   │   │   │   └── dirs
│   │   │   ├── guids/
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── dpaddr.h
│   │   │   │   ├── dplay8.h
│   │   │   │   ├── dplobby8.h
│   │   │   │   └── dpsp8.h
│   │   │   ├── lobby/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── classfac.h
│   │   │   │   ├── comstuff.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dnlobbyi.h
│   │   │   │   ├── dplapp.cpp
│   │   │   │   ├── dplapp.h
│   │   │   │   ├── dplclassfac.cpp
│   │   │   │   ├── dplclient.cpp
│   │   │   │   ├── dplclient.h
│   │   │   │   ├── dplcommon.cpp
│   │   │   │   ├── dplcommon.h
│   │   │   │   ├── dplconnect.cpp
│   │   │   │   ├── dplconnect.h
│   │   │   │   ├── dplconset.cpp
│   │   │   │   ├── dplconset.h
│   │   │   │   ├── dpldllmain.cpp
│   │   │   │   ├── dplglobals.cpp
│   │   │   │   ├── dplhandles.cpp
│   │   │   │   ├── dplmsgq.cpp
│   │   │   │   ├── dplmsgq.h
│   │   │   │   ├── dplobby.def
│   │   │   │   ├── dplobby.rc
│   │   │   │   ├── dplobby8int.h
│   │   │   │   ├── dplparam.cpp
│   │   │   │   ├── dplparam.h
│   │   │   │   ├── dplproc.cpp
│   │   │   │   ├── dplproc.h
│   │   │   │   ├── dplprot.h
│   │   │   │   ├── dplreg.cpp
│   │   │   │   ├── dplreg.h
│   │   │   │   ├── handles.h
│   │   │   │   └── sources.inc
│   │   │   ├── protocol/
│   │   │   │   ├── backend.cpp
│   │   │   │   ├── command.cpp
│   │   │   │   ├── connect.cpp
│   │   │   │   ├── dnpextern.h
│   │   │   │   ├── dnprot.h
│   │   │   │   ├── dnproti.h
│   │   │   │   ├── endpt.cpp
│   │   │   │   ├── enum.cpp
│   │   │   │   ├── frames.h
│   │   │   │   ├── initialize.cpp
│   │   │   │   ├── internal.h
│   │   │   │   ├── lower_mn.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mytimer.h
│   │   │   │   ├── receive.cpp
│   │   │   │   ├── send.cpp
│   │   │   │   ├── sources
│   │   │   │   └── timer.cpp
│   │   │   ├── sp/
│   │   │   │   ├── serial/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── comendpoint.cpp
│   │   │   │   │   ├── comendpoint.h
│   │   │   │   │   ├── commanddata.cpp
│   │   │   │   │   ├── commanddata.h
│   │   │   │   │   ├── comport.cpp
│   │   │   │   │   ├── comport.h
│   │   │   │   │   ├── comportdata.cpp
│   │   │   │   │   ├── comportdata.h
│   │   │   │   │   ├── comportui.cpp
│   │   │   │   │   ├── comportui.h
│   │   │   │   │   ├── contextfixedpool.h
│   │   │   │   │   ├── crc.cpp
│   │   │   │   │   ├── crc.h
│   │   │   │   │   ├── dataport.cpp
│   │   │   │   │   ├── dataport.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dnmdmi.h
│   │   │   │   │   ├── dnserial.rc
│   │   │   │   │   ├── dpnmodem.def
│   │   │   │   │   ├── dpnmodemclassfac.cpp
│   │   │   │   │   ├── dpnmodemendpoint.cpp
│   │   │   │   │   ├── dpnmodemendpoint.h
│   │   │   │   │   ├── dpnmodemhandletable.cpp
│   │   │   │   │   ├── dpnmodemhandletable.h
│   │   │   │   │   ├── dpnmodemiodata.cpp
│   │   │   │   │   ├── dpnmodemiodata.h
│   │   │   │   │   ├── dpnmodemjobqueue.cpp
│   │   │   │   │   ├── dpnmodemjobqueue.h
│   │   │   │   │   ├── dpnmodemlocals.cpp
│   │   │   │   │   ├── dpnmodemlocals.h
│   │   │   │   │   ├── dpnmodempools.cpp
│   │   │   │   │   ├── dpnmodempools.h
│   │   │   │   │   ├── dpnmodemsendqueue.cpp
│   │   │   │   │   ├── dpnmodemsendqueue.h
│   │   │   │   │   ├── dpnmodemspdata.cpp
│   │   │   │   │   ├── dpnmodemspdata.h
│   │   │   │   │   ├── dpnmodemthreadpool.cpp
│   │   │   │   │   ├── dpnmodemthreadpool.h
│   │   │   │   │   ├── dpnmodemunk.cpp
│   │   │   │   │   ├── dpnmodemutils.cpp
│   │   │   │   │   ├── dpnmodemutils.h
│   │   │   │   │   ├── modemendpoint.cpp
│   │   │   │   │   ├── modemendpoint.h
│   │   │   │   │   ├── modemport.cpp
│   │   │   │   │   ├── modemport.h
│   │   │   │   │   ├── modemui.cpp
│   │   │   │   │   ├── modemui.h
│   │   │   │   │   ├── modemutils.cpp
│   │   │   │   │   ├── modemutils.h
│   │   │   │   │   ├── parseclass.cpp
│   │   │   │   │   ├── parseclass.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── serialsp.cpp
│   │   │   │   │   ├── serialsp.h
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── workthread.cpp
│   │   │   │   │   └── workthread.h
│   │   │   │   ├── wsock/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── adapterentry.cpp
│   │   │   │   │   ├── adapterentry.h
│   │   │   │   │   ├── classfac.cpp
│   │   │   │   │   ├── cmddata.cpp
│   │   │   │   │   ├── cmddata.h
│   │   │   │   │   ├── debugutils.cpp
│   │   │   │   │   ├── debugutils.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dnwsock.rc
│   │   │   │   │   ├── dnwsocki.h
│   │   │   │   │   ├── dwinsock.cpp
│   │   │   │   │   ├── dwinsock.h
│   │   │   │   │   ├── dwnsock1.inc
│   │   │   │   │   ├── dwnsock2.inc
│   │   │   │   │   ├── endpoint.cpp
│   │   │   │   │   ├── endpoint.h
│   │   │   │   │   ├── handletable.cpp
│   │   │   │   │   ├── handletable.h
│   │   │   │   │   ├── iodata.cpp
│   │   │   │   │   ├── iodata.h
│   │   │   │   │   ├── ipaddress.cpp
│   │   │   │   │   ├── ipaddress.h
│   │   │   │   │   ├── ipendpt.cpp
│   │   │   │   │   ├── ipendpt.h
│   │   │   │   │   ├── ipui.cpp
│   │   │   │   │   ├── ipui.h
│   │   │   │   │   ├── ipxaddress.cpp
│   │   │   │   │   ├── ipxaddress.h
│   │   │   │   │   ├── ipxendpt.cpp
│   │   │   │   │   ├── ipxendpt.h
│   │   │   │   │   ├── jobqueue.cpp
│   │   │   │   │   ├── jobqueue.h
│   │   │   │   │   ├── locals.cpp
│   │   │   │   │   ├── locals.h
│   │   │   │   │   ├── messagestructures.h
│   │   │   │   │   ├── pools.cpp
│   │   │   │   │   ├── pools.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sendqueue.cpp
│   │   │   │   │   ├── sendqueue.h
│   │   │   │   │   ├── socketport.cpp
│   │   │   │   │   ├── socketport.h
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── spaddress.cpp
│   │   │   │   │   ├── spaddress.h
│   │   │   │   │   ├── spdata.cpp
│   │   │   │   │   ├── spdata.h
│   │   │   │   │   ├── threadpool.cpp
│   │   │   │   │   ├── threadpool.h
│   │   │   │   │   ├── unk.cpp
│   │   │   │   │   ├── utils.cpp
│   │   │   │   │   ├── utils.h
│   │   │   │   │   ├── wsocksp.cpp
│   │   │   │   │   ├── wsocksp.def
│   │   │   │   │   └── wsocksp.h
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── dplay/
│   │   │   ├── common/
│   │   │   │   ├── dputils.c
│   │   │   │   ├── dputils.h
│   │   │   │   ├── memalloc.c
│   │   │   │   ├── memalloc.h
│   │   │   │   ├── memlog.h
│   │   │   │   ├── newdpf.c
│   │   │   │   └── newdpf.h
│   │   │   ├── dplay/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── api.c
│   │   │   │   ├── apphack.c
│   │   │   │   ├── bilink.h
│   │   │   │   ├── classfac.c
│   │   │   │   ├── connect.c
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── dblbuf.c
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── do.c
│   │   │   │   ├── dpcpl.h
│   │   │   │   ├── dpdvtran.c
│   │   │   │   ├── dplay.def
│   │   │   │   ├── dplay.h
│   │   │   │   ├── dplay.rc
│   │   │   │   ├── dplayi.h
│   │   │   │   ├── dplaypr.h
│   │   │   │   ├── dplaysp.h
│   │   │   │   ├── dplayx.def
│   │   │   │   ├── dpmem.c
│   │   │   │   ├── dpmem.h
│   │   │   │   ├── dpmess.h
│   │   │   │   ├── dpos.c
│   │   │   │   ├── dpos.h
│   │   │   │   ├── dpprot.h
│   │   │   │   ├── dpsecos.c
│   │   │   │   ├── dpsecos.h
│   │   │   │   ├── dpsecure.c
│   │   │   │   ├── dpsecure.h
│   │   │   │   ├── dpthread.c
│   │   │   │   ├── dpunk.c
│   │   │   │   ├── dvretro.c
│   │   │   │   ├── dvretro.h
│   │   │   │   ├── enum.c
│   │   │   │   ├── fpm.c
│   │   │   │   ├── fpm.h
│   │   │   │   ├── handler.c
│   │   │   │   ├── iplay.c
│   │   │   │   ├── iplay1.c
│   │   │   │   ├── iplaya.c
│   │   │   │   ├── loopbksp.c
│   │   │   │   ├── loopbksp.h
│   │   │   │   ├── mcontext.c
│   │   │   │   ├── mcontext.h
│   │   │   │   ├── msgmem.c
│   │   │   │   ├── msgvtran.def
│   │   │   │   ├── msrgtran.def
│   │   │   │   ├── namesrv.c
│   │   │   │   ├── pack.c
│   │   │   │   ├── paketize.c
│   │   │   │   ├── pending.c
│   │   │   │   ├── perf.c
│   │   │   │   ├── sendparm.c
│   │   │   │   ├── sgl.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── sphelp.c
│   │   │   │   ├── superpac.c
│   │   │   │   ├── sysmess.c
│   │   │   │   ├── update.c
│   │   │   │   ├── update.h
│   │   │   │   └── voice.c
│   │   │   ├── dplaysvr/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── killsvr/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── killsvr.c
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dphelp.c
│   │   │   │   ├── dphelp.h
│   │   │   │   ├── dplaysvr.c
│   │   │   │   ├── dplaysvr.def
│   │   │   │   ├── dplaysvr.h
│   │   │   │   ├── dplaysvr.rc
│   │   │   │   ├── nathelp.c
│   │   │   │   ├── registry.c
│   │   │   │   ├── reliable.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── rsip.c
│   │   │   │   ├── rsip.h
│   │   │   │   └── sources.inc
│   │   │   ├── dplog/
│   │   │   │   ├── dplog.cpp
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── protocol/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── arpd.h
│   │   │   │   ├── arpdint.h
│   │   │   │   ├── arpstruc.h
│   │   │   │   ├── bilink.c
│   │   │   │   ├── bilink.h
│   │   │   │   ├── buffer.h
│   │   │   │   ├── bufmgr.c
│   │   │   │   ├── bufmgr.h
│   │   │   │   ├── bufpool.c
│   │   │   │   ├── bufpool.h
│   │   │   │   ├── command.h
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── dirs
│   │   │   │   ├── framebuf.c
│   │   │   │   ├── handles.c
│   │   │   │   ├── handles.h
│   │   │   │   ├── macros.h
│   │   │   │   ├── mydebug.c
│   │   │   │   ├── mydebug.h
│   │   │   │   ├── mytimer.h
│   │   │   │   ├── protocol.c
│   │   │   │   ├── protocol.h
│   │   │   │   ├── psession.c
│   │   │   │   ├── rcvpool.c
│   │   │   │   ├── receive.c
│   │   │   │   ├── send.c
│   │   │   │   ├── sendpool.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── statpool.c
│   │   │   │   ├── stats.c
│   │   │   │   └── timer.c
│   │   │   ├── serial/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── newdpf.h
│   │   │   │   │   └── sources
│   │   │   │   ├── bilink.c
│   │   │   │   ├── bilink.h
│   │   │   │   ├── comport.c
│   │   │   │   ├── comport.h
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── dial.c
│   │   │   │   ├── dial.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── dpserial.c
│   │   │   │   ├── dpserial.def
│   │   │   │   ├── dpserial.rc
│   │   │   │   ├── macros.h
│   │   │   │   ├── modem.c
│   │   │   │   ├── modem.ico
│   │   │   │   ├── resource.h
│   │   │   │   ├── serial.c
│   │   │   │   └── sources.inc
│   │   │   ├── vxd/
│   │   │   │   ├── dbgprint.c
│   │   │   │   ├── debug.c
│   │   │   │   ├── debugext.asm
│   │   │   │   ├── debugext.mk
│   │   │   │   ├── makefile
│   │   │   │   ├── messages.asm
│   │   │   │   ├── messages.inc
│   │   │   │   └── w32ioctl.c
│   │   │   ├── wsock/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── newdpf.h
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── bilink.c
│   │   │   │   ├── bilink.h
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── dpsp.c
│   │   │   │   ├── dpsp.h
│   │   │   │   ├── dpwsock.def
│   │   │   │   ├── dpwsock.rc
│   │   │   │   ├── dpwsockx.def
│   │   │   │   ├── fastsock.c
│   │   │   │   ├── fpm.c
│   │   │   │   ├── fpm.h
│   │   │   │   ├── handler.c
│   │   │   │   ├── helpcli.c
│   │   │   │   ├── helpcli.h
│   │   │   │   ├── leverage.c
│   │   │   │   ├── msgvip.def
│   │   │   │   ├── msrgip.def
│   │   │   │   ├── nathelp.c
│   │   │   │   ├── nathelp.h
│   │   │   │   ├── registry.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── rsip.c
│   │   │   │   ├── rsip.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── spvoice.c
│   │   │   │   ├── w95help.c
│   │   │   │   ├── winsock.c
│   │   │   │   └── wsock2.c
│   │   │   └── dirs
│   │   ├── dplobby/
│   │   │   ├── dplobby/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── context.c
│   │   │   │   ├── create.c
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dplenum.c
│   │   │   │   ├── dplgame.c
│   │   │   │   ├── dplobby.c
│   │   │   │   ├── dplobby.h
│   │   │   │   ├── dplobbya.c
│   │   │   │   ├── dplobbyi.h
│   │   │   │   ├── dplobpr.h
│   │   │   │   ├── dplpack.c
│   │   │   │   ├── dplshare.c
│   │   │   │   ├── dplsp.c
│   │   │   │   ├── dplunk.c
│   │   │   │   ├── dpneed.h
│   │   │   │   ├── group.c
│   │   │   │   ├── lobbysp.h
│   │   │   │   ├── player.c
│   │   │   │   ├── psapi.h
│   │   │   │   ├── server.c
│   │   │   │   ├── session.c
│   │   │   │   ├── sources.inc
│   │   │   │   └── tlhelp32.h
│   │   │   └── dirs
│   │   ├── dpnathlp/
│   │   │   ├── common/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── pocketpc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── wince/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── callstack.cpp
│   │   │   │   ├── callstack.h
│   │   │   │   ├── classbilink.h
│   │   │   │   ├── createin.h
│   │   │   │   ├── creg.cpp
│   │   │   │   ├── creg.h
│   │   │   │   ├── critsectracking.cpp
│   │   │   │   ├── critsectracking.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dncmni.h
│   │   │   │   ├── dndbg.cpp
│   │   │   │   ├── dndbg.h
│   │   │   │   ├── handletracking.cpp
│   │   │   │   ├── handletracking.h
│   │   │   │   ├── memlog.h
│   │   │   │   ├── memorytracking.cpp
│   │   │   │   ├── memorytracking.h
│   │   │   │   ├── osind.cpp
│   │   │   │   ├── osind.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── strutils.cpp
│   │   │   │   └── strutils.h
│   │   │   ├── dpnhpast/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── dpnhpast.def
│   │   │   │   ├── dpnhpast.rc
│   │   │   │   ├── dpnhpastcachemap.h
│   │   │   │   ├── dpnhpastclassfac.cpp
│   │   │   │   ├── dpnhpastdevice.h
│   │   │   │   ├── dpnhpastdllmain.cpp
│   │   │   │   ├── dpnhpasti.h
│   │   │   │   ├── dpnhpastintfobj.cpp
│   │   │   │   ├── dpnhpastintfobj.h
│   │   │   │   ├── dpnhpastlocals.h
│   │   │   │   ├── dpnhpastregport.h
│   │   │   │   ├── pastmsgs.h
│   │   │   │   └── sources.inc
│   │   │   ├── dpnhupnp/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── pocketpc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── wince/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── dpnhupnp.def
│   │   │   │   ├── dpnhupnp.rc
│   │   │   │   ├── dpnhupnpcachemap.h
│   │   │   │   ├── dpnhupnpce.def
│   │   │   │   ├── dpnhupnpclassfac.cpp
│   │   │   │   ├── dpnhupnpdevice.h
│   │   │   │   ├── dpnhupnpdllmain.cpp
│   │   │   │   ├── dpnhupnpi.h
│   │   │   │   ├── dpnhupnpintfobj.cpp
│   │   │   │   ├── dpnhupnpintfobj.h
│   │   │   │   ├── dpnhupnplocals.h
│   │   │   │   ├── dpnhupnpregport.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── upnpdevice.h
│   │   │   │   └── upnpmsgs.h
│   │   │   ├── guids/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── pocketpc/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── wince/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── guids.cpp
│   │   │   │   └── sources.inc
│   │   │   ├── inc/
│   │   │   │   ├── dpnathlp.h
│   │   │   │   └── dpnbuild.h
│   │   │   ├── dirs
│   │   │   ├── sources.all
│   │   │   ├── sources.desktop
│   │   │   ├── sources.pocketpc
│   │   │   ├── sources.win9x
│   │   │   ├── sources.winceondesktop
│   │   │   └── sources.winnt
│   │   ├── dvoice/
│   │   │   ├── codecs/
│   │   │   │   ├── dpvacm/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── acmclassfac.cpp
│   │   │   │   │   ├── acmdllmain.cpp
│   │   │   │   │   ├── acmunk.cpp
│   │   │   │   │   ├── createin.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dpvacm.def
│   │   │   │   │   ├── dpvacm.h
│   │   │   │   │   ├── dpvacm.rc
│   │   │   │   │   ├── dpvacmi.cpp
│   │   │   │   │   ├── dpvacmi.h
│   │   │   │   │   ├── dpvacmpch.h
│   │   │   │   │   ├── dpvaconv.cpp
│   │   │   │   │   ├── dpvaconv.h
│   │   │   │   │   ├── dpvautil.cpp
│   │   │   │   │   ├── dpvautil.h
│   │   │   │   │   ├── msgvacm.def
│   │   │   │   │   ├── msrgacm.def
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── dpvcplib/
│   │   │   │   │   ├── dpvcpi.cpp
│   │   │   │   │   ├── dpvcpi.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── dpvxlib/
│   │   │   │   ├── dpvxchar.cpp
│   │   │   │   ├── dpvxchar.h
│   │   │   │   ├── dpvxdplay.cpp
│   │   │   │   ├── dpvxdplay.h
│   │   │   │   ├── dpvxdump.cpp
│   │   │   │   ├── dpvxdump.h
│   │   │   │   ├── dpvxerr.cpp
│   │   │   │   ├── dpvxerr.h
│   │   │   │   ├── dpvxlib.h
│   │   │   │   ├── dpvxlibpch.h
│   │   │   │   ├── dpvxmisc.cpp
│   │   │   │   ├── dpvxmisc.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dxvhelp/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── conndlg.cpp
│   │   │   │   ├── conndlg.h
│   │   │   │   ├── directx.ico
│   │   │   │   ├── dirs
│   │   │   │   ├── dxvhelp.cpp
│   │   │   │   ├── dxvhelp.h
│   │   │   │   ├── dxvhelp.rc
│   │   │   │   ├── dxvhelppch.h
│   │   │   │   ├── hostdlg.cpp
│   │   │   │   ├── hostdlg.h
│   │   │   │   ├── maindlg.cpp
│   │   │   │   ├── maindlg.h
│   │   │   │   ├── misc.cpp
│   │   │   │   ├── misc.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── small.ico
│   │   │   │   ├── snddlg.cpp
│   │   │   │   ├── snddlg.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── testwin.ico
│   │   │   │   ├── voice.cpp
│   │   │   │   └── voice.h
│   │   │   ├── dxvoice/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── createin.h
│   │   │   │   ├── default.ico
│   │   │   │   ├── directplay_01.bmp
│   │   │   │   ├── directplay_02.bmp
│   │   │   │   ├── dirs
│   │   │   │   ├── dpvoice.def
│   │   │   │   ├── dpvoice.manifest
│   │   │   │   ├── dvcleng.cpp
│   │   │   │   ├── dvcleng.h
│   │   │   │   ├── dvclient.cpp
│   │   │   │   ├── dvclient.h
│   │   │   │   ├── dvconfig.h
│   │   │   │   ├── dvcsplay.cpp
│   │   │   │   ├── dvcsplay.h
│   │   │   │   ├── dvdxtran.cpp
│   │   │   │   ├── dvdxtran.h
│   │   │   │   ├── dvengine.cpp
│   │   │   │   ├── dvengine.h
│   │   │   │   ├── dvoice.def
│   │   │   │   ├── dvprot.h
│   │   │   │   ├── dvrecsub.cpp
│   │   │   │   ├── dvrecsub.h
│   │   │   │   ├── dvsereng.cpp
│   │   │   │   ├── dvsereng.h
│   │   │   │   ├── dvserver.cpp
│   │   │   │   ├── dvserver.h
│   │   │   │   ├── dvsetup.cpp
│   │   │   │   ├── dvsetup.h
│   │   │   │   ├── dvsetupi.cpp
│   │   │   │   ├── dvsetupi.h
│   │   │   │   ├── dvshared.cpp
│   │   │   │   ├── dvshared.h
│   │   │   │   ├── dvsndt.cpp
│   │   │   │   ├── dvsndt.h
│   │   │   │   ├── dvtran.h
│   │   │   │   ├── dxvclassfac.cpp
│   │   │   │   ├── dxvdllmain.cpp
│   │   │   │   ├── dxvoicepch.h
│   │   │   │   ├── fwdserver.cpp
│   │   │   │   ├── in_core.cpp
│   │   │   │   ├── in_core.h
│   │   │   │   ├── in_def.h
│   │   │   │   ├── mic.ico
│   │   │   │   ├── mixserver.cpp
│   │   │   │   ├── mixserver.h
│   │   │   │   ├── mixutils.cpp
│   │   │   │   ├── mixutils.h
│   │   │   │   ├── msgvve.def
│   │   │   │   ├── msrgve.def
│   │   │   │   ├── protserver.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── resource.rc
│   │   │   │   ├── sources.inc
│   │   │   │   ├── speaker.ico
│   │   │   │   ├── statdef.h
│   │   │   │   ├── trnotify.cpp
│   │   │   │   ├── trnotify.h
│   │   │   │   ├── unk.cpp
│   │   │   │   ├── vnametbl.cpp
│   │   │   │   ├── vnametbl.h
│   │   │   │   ├── vplayer.cpp
│   │   │   │   └── vplayer.h
│   │   │   ├── dxvt/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── directx.ico
│   │   │   │   ├── dirs
│   │   │   │   ├── dpvsetup.manifest
│   │   │   │   ├── dxvt.cpp
│   │   │   │   ├── dxvt.rc
│   │   │   │   └── sources.inc
│   │   │   ├── dxvtlib/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── dxvtlibpch.h
│   │   │   │   ├── fdtcfg.cpp
│   │   │   │   ├── fdtcfg.h
│   │   │   │   ├── fdtglob.cpp
│   │   │   │   ├── fdtglob.h
│   │   │   │   ├── fdtipc.cpp
│   │   │   │   ├── fdtipc.h
│   │   │   │   ├── fulldup.cpp
│   │   │   │   ├── fulldup.h
│   │   │   │   ├── loopback.cpp
│   │   │   │   ├── loopback.h
│   │   │   │   ├── peakmetr.cpp
│   │   │   │   ├── peakmetr.h
│   │   │   │   ├── priority.cpp
│   │   │   │   ├── priority.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── supervis.cpp
│   │   │   │   └── supervis.h
│   │   │   ├── dxvutils/
│   │   │   │   ├── old/
│   │   │   │   │   ├── acmconv.cpp
│   │   │   │   │   ├── acmconv.h
│   │   │   │   │   ├── acmutils.cpp
│   │   │   │   │   ├── acmutils.h
│   │   │   │   │   ├── aconv.cpp
│   │   │   │   │   ├── aconv.h
│   │   │   │   │   ├── aconv2.cpp
│   │   │   │   │   ├── aconv2.h
│   │   │   │   │   ├── aconvs.cpp
│   │   │   │   │   ├── aconvs.h
│   │   │   │   │   ├── aplays.cpp
│   │   │   │   │   ├── aplays.h
│   │   │   │   │   ├── arecd.cpp
│   │   │   │   │   ├── arecs.cpp
│   │   │   │   │   ├── arecs.h
│   │   │   │   │   ├── dputils.cpp
│   │   │   │   │   ├── dputils.h
│   │   │   │   │   ├── dscrecs.cpp
│   │   │   │   │   ├── dscrecs.h
│   │   │   │   │   ├── dsplays.cpp
│   │   │   │   │   ├── dsplays.h
│   │   │   │   │   ├── dstrwave.cpp
│   │   │   │   │   ├── dstrwave.h
│   │   │   │   │   ├── micutils.cpp
│   │   │   │   │   ├── micutils.h
│   │   │   │   │   ├── sassert.h
│   │   │   │   │   ├── wavformat.cpp
│   │   │   │   │   ├── wavformat.h
│   │   │   │   │   ├── wirecb.cpp
│   │   │   │   │   ├── wirecb.h
│   │   │   │   │   ├── wirecd.cpp
│   │   │   │   │   ├── wirecd.h
│   │   │   │   │   ├── wirecs.cpp
│   │   │   │   │   ├── wirecs.h
│   │   │   │   │   ├── woplayb.cpp
│   │   │   │   │   ├── woplayb.h
│   │   │   │   │   ├── woplayd.cpp
│   │   │   │   │   ├── woplayd.h
│   │   │   │   │   ├── woplays.cpp
│   │   │   │   │   └── woplays.h
│   │   │   │   ├── agcva.h
│   │   │   │   ├── agcva1.cpp
│   │   │   │   ├── agcva1.h
│   │   │   │   ├── aplayb.h
│   │   │   │   ├── aplayd.h
│   │   │   │   ├── arecb.h
│   │   │   │   ├── arecd.h
│   │   │   │   ├── astypes.h
│   │   │   │   ├── bfcsynch.h
│   │   │   │   ├── bfctypes.h
│   │   │   │   ├── decibels.cpp
│   │   │   │   ├── decibels.h
│   │   │   │   ├── devmap.cpp
│   │   │   │   ├── devmap.h
│   │   │   │   ├── diagnos.cpp
│   │   │   │   ├── diagnos.h
│   │   │   │   ├── dscrecb.cpp
│   │   │   │   ├── dscrecb.h
│   │   │   │   ├── dscrecd.cpp
│   │   │   │   ├── dscrecd.h
│   │   │   │   ├── dsplayb.cpp
│   │   │   │   ├── dsplayb.h
│   │   │   │   ├── dsplayd.cpp
│   │   │   │   ├── dsplayd.h
│   │   │   │   ├── dsprvobj.cpp
│   │   │   │   ├── dsprvobj.h
│   │   │   │   ├── dsutils.cpp
│   │   │   │   ├── dsutils.h
│   │   │   │   ├── dvcdb.cpp
│   │   │   │   ├── dvcdb.h
│   │   │   │   ├── dverror.cpp
│   │   │   │   ├── dverror.h
│   │   │   │   ├── dxexcp.h
│   │   │   │   ├── dxvtimer.cpp
│   │   │   │   ├── dxvutilspch.h
│   │   │   │   ├── frame.cpp
│   │   │   │   ├── frame.h
│   │   │   │   ├── innerque.cpp
│   │   │   │   ├── innerque.h
│   │   │   │   ├── inqueue2.cpp
│   │   │   │   ├── inqueue2.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mixline.cpp
│   │   │   │   ├── mixline.h
│   │   │   │   ├── sndutils.cpp
│   │   │   │   ├── sndutils.h
│   │   │   │   ├── sources
│   │   │   │   ├── timer.h
│   │   │   │   ├── wavformat.cpp
│   │   │   │   ├── wavformat.h
│   │   │   │   ├── winutil.cpp
│   │   │   │   ├── winutil.h
│   │   │   │   ├── wiutils.cpp
│   │   │   │   └── wiutils.h
│   │   │   ├── guids/
│   │   │   │   ├── guids.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── dpvcp.h
│   │   │   │   └── dvoice.h
│   │   │   └── dirs
│   │   ├── misc/
│   │   │   ├── dpf.c
│   │   │   ├── dpf.h
│   │   │   ├── dpfa.c
│   │   │   ├── dxvalid.h
│   │   │   ├── lists.h
│   │   │   ├── logger.h
│   │   │   ├── makefile
│   │   │   ├── memalloc.c
│   │   │   ├── memalloc.h
│   │   │   ├── newdpf.c
│   │   │   ├── newdpf.h
│   │   │   ├── w95help.c
│   │   │   └── w95help.h
│   │   ├── oldbin/
│   │   │   ├── dplay.dll
│   │   │   ├── dplay.pdb
│   │   │   ├── dpserial.dll
│   │   │   ├── dpserial.pdb
│   │   │   ├── dpwsock.dll
│   │   │   ├── dpwsock.pdb
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── tools/
│   │   │   ├── dp8sim/
│   │   │   │   ├── guids/
│   │   │   │   │   ├── guids.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── inc/
│   │   │   │   │   └── dp8sim.h
│   │   │   │   ├── sp_ctrl/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── controlobj.cpp
│   │   │   │   │   ├── controlobj.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dp8sim.def
│   │   │   │   │   ├── dp8sim.rc
│   │   │   │   │   ├── dp8simclassfac.cpp
│   │   │   │   │   ├── dp8simcmd.h
│   │   │   │   │   ├── dp8simdllmain.cpp
│   │   │   │   │   ├── dp8simendpoint.h
│   │   │   │   │   ├── dp8simi.h
│   │   │   │   │   ├── dp8simipc.cpp
│   │   │   │   │   ├── dp8simipc.h
│   │   │   │   │   ├── dp8simjob.h
│   │   │   │   │   ├── dp8simlocals.h
│   │   │   │   │   ├── dp8simpools.cpp
│   │   │   │   │   ├── dp8simpools.h
│   │   │   │   │   ├── dp8simreceive.h
│   │   │   │   │   ├── dp8simsend.h
│   │   │   │   │   ├── dp8simworkerthread.cpp
│   │   │   │   │   ├── dp8simworkerthread.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── spcallbackobj.cpp
│   │   │   │   │   ├── spcallbackobj.h
│   │   │   │   │   ├── spwrapper.cpp
│   │   │   │   │   └── spwrapper.h
│   │   │   │   ├── ui/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dp8simui.rc
│   │   │   │   │   ├── dp8simuii.h
│   │   │   │   │   ├── dp8simuimain.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── dirs
│   │   │   │   ├── dp8sim_interface.txt
│   │   │   │   └── dp8sim_readme.txt
│   │   │   ├── parsers/
│   │   │   │   ├── internal/
│   │   │   │   │   ├── dp8parse.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── public/
│   │   │   │   │   ├── dp8parse.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── dplay8parser.cpp
│   │   │   │   ├── dplay8parser.def
│   │   │   │   ├── dplay8parser.hpp
│   │   │   │   ├── sessionparser.cpp
│   │   │   │   ├── sessionparser.hpp
│   │   │   │   ├── sources.inc
│   │   │   │   ├── spparser.cpp
│   │   │   │   ├── spparser.hpp
│   │   │   │   ├── transportparser.cpp
│   │   │   │   ├── transportparser.hpp
│   │   │   │   ├── voiceparser.cpp
│   │   │   │   └── voiceparser.hpp
│   │   │   └── dirs
│   │   └── dirs
│   ├── dsound/
│   │   ├── dsdmo/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── aec.cpp
│   │   │   ├── aecdbgprop.h
│   │   │   ├── aecp.h
│   │   │   ├── agc.cpp
│   │   │   ├── agcp.h
│   │   │   ├── alist.cpp
│   │   │   ├── alist.h
│   │   │   ├── chorus.cpp
│   │   │   ├── chorusp.h
│   │   │   ├── clone.cpp
│   │   │   ├── clone.h
│   │   │   ├── common.cpp
│   │   │   ├── compress.cpp
│   │   │   ├── compressp.h
│   │   │   ├── debug.cpp
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── distort.cpp
│   │   │   ├── distortp.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── dmocom.cpp
│   │   │   ├── dmocom.h
│   │   │   ├── dmoutils.cpp
│   │   │   ├── dmoutils.h
│   │   │   ├── dsdmo.def
│   │   │   ├── dsdmo.dsp
│   │   │   ├── dsdmo.h
│   │   │   ├── dsdmo.rc
│   │   │   ├── dsdmobse.cpp
│   │   │   ├── dsdmobse.h
│   │   │   ├── echo.cpp
│   │   │   ├── echop.h
│   │   │   ├── flanger.cpp
│   │   │   ├── flangerp.h
│   │   │   ├── gargle.cpp
│   │   │   ├── garglep.h
│   │   │   ├── guid.cpp
│   │   │   ├── ksdbgprop.h
│   │   │   ├── kshlp.cpp
│   │   │   ├── kshlp.h
│   │   │   ├── ma.cpp
│   │   │   ├── map.h
│   │   │   ├── ns.cpp
│   │   │   ├── nsp.h
│   │   │   ├── oledll.cpp
│   │   │   ├── oledll.h
│   │   │   ├── param.cpp
│   │   │   ├── param.h
│   │   │   ├── parameq.cpp
│   │   │   ├── parameqp.h
│   │   │   ├── propertyhelp.cpp
│   │   │   ├── propertyhelp.h
│   │   │   ├── reghlp.cpp
│   │   │   ├── reghlp.h
│   │   │   ├── runtime.h
│   │   │   ├── sources.inc
│   │   │   ├── sverb.c
│   │   │   ├── sverb.h
│   │   │   ├── sverbdmo.cpp
│   │   │   ├── sverbp.h
│   │   │   └── validate.h
│   │   ├── dsdmoprp/
│   │   │   ├── bchecker/
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── controlhelp.cpp
│   │   │   ├── controlhelp.h
│   │   │   ├── directsoundfxchoruspage.cpp
│   │   │   ├── directsoundfxchoruspage.h
│   │   │   ├── directsoundfxchoruspage.rgs
│   │   │   ├── directsoundfxcompressorpage.cpp
│   │   │   ├── directsoundfxcompressorpage.h
│   │   │   ├── directsoundfxcompressorpage.rgs
│   │   │   ├── directsoundfxdistortionpage.cpp
│   │   │   ├── directsoundfxdistortionpage.h
│   │   │   ├── directsoundfxdistortionpage.rgs
│   │   │   ├── directsoundfxechopage.cpp
│   │   │   ├── directsoundfxechopage.h
│   │   │   ├── directsoundfxechopage.rgs
│   │   │   ├── directsoundfxflangerpage.cpp
│   │   │   ├── directsoundfxflangerpage.h
│   │   │   ├── directsoundfxflangerpage.rgs
│   │   │   ├── directsoundfxgarglepage.cpp
│   │   │   ├── directsoundfxgarglepage.h
│   │   │   ├── directsoundfxgarglepage.rgs
│   │   │   ├── directsoundfxi3dl2reverbpage.cpp
│   │   │   ├── directsoundfxi3dl2reverbpage.h
│   │   │   ├── directsoundfxi3dl2reverbpage.rgs
│   │   │   ├── directsoundfxi3dl2sourcepage.cpp
│   │   │   ├── directsoundfxi3dl2sourcepage.h
│   │   │   ├── directsoundfxi3dl2sourcepage.rgs
│   │   │   ├── directsoundfxparameqpage.cpp
│   │   │   ├── directsoundfxparameqpage.h
│   │   │   ├── directsoundfxparameqpage.rgs
│   │   │   ├── directsoundfxwavesreverbpage.cpp
│   │   │   ├── directsoundfxwavesreverbpage.h
│   │   │   ├── directsoundfxwavesreverbpage.rgs
│   │   │   ├── dirs
│   │   │   ├── dsdmoprp.cpp
│   │   │   ├── dsdmoprp.def
│   │   │   ├── dsdmoprp.dsp
│   │   │   ├── dsdmoprp.idl
│   │   │   ├── dsdmoprp.rc
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── dsound/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dsmgr/
│   │   │   │   ├── dsmgr.cpp
│   │   │   │   ├── dsmgr.dsp
│   │   │   │   ├── dsmgr.dsw
│   │   │   │   ├── dsmgr.h
│   │   │   │   ├── dsmgr.ico
│   │   │   │   ├── dsmgr.rc
│   │   │   │   ├── dsprvobj.cpp
│   │   │   │   ├── dsprvobj.h
│   │   │   │   ├── makefile
│   │   │   │   ├── playback.ico
│   │   │   │   ├── record.ico
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── capteff.cpp
│   │   │   ├── capteff.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── decibels.c
│   │   │   ├── decibels.h
│   │   │   ├── dirs
│   │   │   ├── dllmain.cpp
│   │   │   ├── dmacpy32.inc
│   │   │   ├── dmacpy34.inc
│   │   │   ├── dmacpy37.inc
│   │   │   ├── dmacpy39.inc
│   │   │   ├── dmstrm.cpp
│   │   │   ├── dmstrm.h
│   │   │   ├── ds3d.cpp
│   │   │   ├── ds3d.h
│   │   │   ├── dsadmin.cpp
│   │   │   ├── dsadmin.h
│   │   │   ├── dsaphack.c
│   │   │   ├── dsaphack.h
│   │   │   ├── dsapi.cpp
│   │   │   ├── dsbasic.cpp
│   │   │   ├── dsbasic.h
│   │   │   ├── dsbnotes.cpp
│   │   │   ├── dsbnotes.h
│   │   │   ├── dsbuf.cpp
│   │   │   ├── dsbuf.h
│   │   │   ├── dsbufcfg.cpp
│   │   │   ├── dsbufcfg.h
│   │   │   ├── dscap.cpp
│   │   │   ├── dscap.h
│   │   │   ├── dsclock.cpp
│   │   │   ├── dsclock.h
│   │   │   ├── dscom.cpp
│   │   │   ├── dscom.h
│   │   │   ├── dsdriver.inc
│   │   │   ├── dsdriver.x
│   │   │   ├── dsfd.cpp
│   │   │   ├── dsfd.h
│   │   │   ├── dsimp.cpp
│   │   │   ├── dsimp.h
│   │   │   ├── dsmemmgr.c
│   │   │   ├── dsmemmgr.h
│   │   │   ├── dsobj.cpp
│   │   │   ├── dsobj.h
│   │   │   ├── dsound.inf
│   │   │   ├── dsound.rc
│   │   │   ├── dsoundi.h
│   │   │   ├── dsprvobj.cpp
│   │   │   ├── dsprvobj.h
│   │   │   ├── dssink.cpp
│   │   │   ├── dssink.h
│   │   │   ├── dsvalid.c
│   │   │   ├── dsvalid.h
│   │   │   ├── dsvxdhlp.c
│   │   │   ├── dsvxdhlp.h
│   │   │   ├── dxcrt.c
│   │   │   ├── dynaload.c
│   │   │   ├── dynaload.h
│   │   │   ├── effects.cpp
│   │   │   ├── effects.h
│   │   │   ├── emvad.cpp
│   │   │   ├── emvad.h
│   │   │   ├── filter.c
│   │   │   ├── grace.cpp
│   │   │   ├── grace.h
│   │   │   ├── grsource.cpp
│   │   │   ├── grsub.cpp
│   │   │   ├── iirlut.cpp
│   │   │   ├── iirlut.h
│   │   │   ├── iirlut.inl
│   │   │   ├── ists.cpp
│   │   │   ├── ks3d.cpp
│   │   │   ├── ks3d.h
│   │   │   ├── kscap.cpp
│   │   │   ├── kscap.h
│   │   │   ├── kshlp.cpp
│   │   │   ├── kshlp.h
│   │   │   ├── ksuserw.cpp
│   │   │   ├── ksuserw.h
│   │   │   ├── ksvad.cpp
│   │   │   ├── ksvad.h
│   │   │   ├── makefile.inc
│   │   │   ├── merge101.inc
│   │   │   ├── merge103.inc
│   │   │   ├── merge160.inc
│   │   │   ├── merge162.inc
│   │   │   ├── merge165.inc
│   │   │   ├── merge167.inc
│   │   │   ├── merge224.inc
│   │   │   ├── merge226.inc
│   │   │   ├── merge229.inc
│   │   │   ├── merge231.inc
│   │   │   ├── merge32.inc
│   │   │   ├── merge34.inc
│   │   │   ├── merge37.inc
│   │   │   ├── merge39.inc
│   │   │   ├── merge96.inc
│   │   │   ├── merge98.inc
│   │   │   ├── mergefak.inc
│   │   │   ├── mergemmx.inc
│   │   │   ├── mergexxx.inc
│   │   │   ├── misc.c
│   │   │   ├── misc.h
│   │   │   ├── miscinl.cpp
│   │   │   ├── miscinl.h
│   │   │   ├── mix.m4
│   │   │   ├── mixmacro.m4
│   │   │   ├── modeflag.m4
│   │   │   ├── multi3d.cpp
│   │   │   ├── multi3d.h
│   │   │   ├── mxvad.cpp
│   │   │   ├── mxvad.h
│   │   │   ├── onwow64.cpp
│   │   │   ├── perf.cpp
│   │   │   ├── perf.h
│   │   │   ├── pnphlp.cpp
│   │   │   ├── pnphlp.h
│   │   │   ├── private.def
│   │   │   ├── pset.cpp
│   │   │   ├── pset.h
│   │   │   ├── reghlp.c
│   │   │   ├── reghlp.h
│   │   │   ├── resource.h
│   │   │   ├── rfcircvec.cpp
│   │   │   ├── rfcircvec.h
│   │   │   ├── rfcircvec.inl
│   │   │   ├── rtfast.c
│   │   │   ├── rtslow.c
│   │   │   ├── runtime.c
│   │   │   ├── runtime.cpp
│   │   │   ├── runtime.h
│   │   │   ├── shared.def
│   │   │   ├── sources.inc
│   │   │   ├── streamer.cpp
│   │   │   ├── streamer.h
│   │   │   ├── stripms.pl
│   │   │   ├── synch.cpp
│   │   │   ├── synch.h
│   │   │   ├── threed.h
│   │   │   ├── tlist.cpp
│   │   │   ├── tlist.h
│   │   │   ├── unicode.c
│   │   │   ├── unicode.h
│   │   │   ├── vad.cpp
│   │   │   ├── vad.h
│   │   │   ├── vector.c
│   │   │   ├── vector.h
│   │   │   ├── verify.cpp
│   │   │   ├── verify.h
│   │   │   ├── vmanpset.h
│   │   │   ├── vmaxcoef.cpp
│   │   │   ├── vmaxcoef.h
│   │   │   ├── vmaxcoef.inl
│   │   │   ├── vmaxhead.h
│   │   │   ├── vxdvad.cpp
│   │   │   ├── vxdvad.h
│   │   │   └── winmain.cpp
│   │   ├── dsound3d/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── dsound3d.rc
│   │   │   ├── private.def
│   │   │   └── sources.inc
│   │   ├── dsvxd/
│   │   │   ├── i386/
│   │   │   │   └── dshel.asm
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── dev.cpp
│   │   │   ├── dirs
│   │   │   ├── dsound.def
│   │   │   ├── dsound.vxd
│   │   │   ├── dsvxd.cpp
│   │   │   ├── dsvxd.h
│   │   │   ├── dsvxdi.h
│   │   │   └── kegrace.cpp
│   │   ├── buildmode.inc
│   │   └── dirs
│   ├── dxcrt/
│   │   ├── i386/
│   │   │   ├── cruntime.inc
│   │   │   ├── ftol.asm
│   │   │   ├── fyl2x.asm
│   │   │   ├── lldiv.asm
│   │   │   ├── llmul.asm
│   │   │   ├── mm.inc
│   │   │   ├── pow2.asm
│   │   │   └── ulldiv.asm
│   │   ├── makefile
│   │   └── sources
│   ├── dxdiag/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── win9x/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── app.ico
│   │   ├── caution.ico
│   │   ├── directx.bmp
│   │   ├── dirs
│   │   ├── dispinfo.cpp
│   │   ├── dispinfo.h
│   │   ├── dispinfo8.cpp
│   │   ├── dispinfo8.h
│   │   ├── dsprv.h
│   │   ├── dsprvobj.cpp
│   │   ├── dsprvobj.h
│   │   ├── dxdiag.chm
│   │   ├── dxdiag.dsp
│   │   ├── dxdiag.dsw
│   │   ├── dxdiag.manifest
│   │   ├── dxdiag.rc
│   │   ├── edge.sgt
│   │   ├── edge.sty
│   │   ├── fileinfo.cpp
│   │   ├── fileinfo.h
│   │   ├── ghost.cpp
│   │   ├── ghost.h
│   │   ├── guids.cpp
│   │   ├── inptinfo.cpp
│   │   ├── inptinfo.h
│   │   ├── main.cpp
│   │   ├── mmddk.h
│   │   ├── musinfo.cpp
│   │   ├── musinfo.h
│   │   ├── netinfo.cpp
│   │   ├── netinfo.h
│   │   ├── notes.doc
│   │   ├── reginfo.cpp
│   │   ├── reginfo.h
│   │   ├── resource.h
│   │   ├── save.cpp
│   │   ├── save.h
│   │   ├── showinfo.cpp
│   │   ├── showinfo.h
│   │   ├── sndinfo.cpp
│   │   ├── sndinfo.h
│   │   ├── sndinfo7.cpp
│   │   ├── sources.inc
│   │   ├── sysinfo.cpp
│   │   ├── sysinfo.h
│   │   ├── testagp.cpp
│   │   ├── testagp.h
│   │   ├── testd3d8.cpp
│   │   ├── testd3d8.h
│   │   ├── testdd.cpp
│   │   ├── testdd.h
│   │   ├── testmus.cpp
│   │   ├── testmus.h
│   │   ├── testnet.cpp
│   │   ├── testnet.h
│   │   ├── testsnd.cpp
│   │   ├── testsnd.h
│   │   └── testsnd.wav
│   ├── dxg/
│   │   ├── d3d/
│   │   │   ├── dx6/
│   │   │   │   ├── d3d/
│   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── d3dim.rc
│   │   │   │   │   ├── d3dim.src
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── d3dim/
│   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── d3dcom.h
│   │   │   │   │   │   ├── d3dpr.hpp
│   │   │   │   │   │   ├── dpgen.h
│   │   │   │   │   │   ├── drawprim.hpp
│   │   │   │   │   │   ├── hwprov.h
│   │   │   │   │   │   ├── lists.hpp
│   │   │   │   │   │   ├── object.h
│   │   │   │   │   │   ├── subwtype.h
│   │   │   │   │   │   ├── testprov.h
│   │   │   │   │   │   ├── texman.hpp
│   │   │   │   │   │   └── tlhal.h
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── beginend.cpp
│   │   │   │   │   ├── buffer.cpp
│   │   │   │   │   ├── bufiunk.cpp
│   │   │   │   │   ├── d3dcreat.cpp
│   │   │   │   │   ├── d3ddev.cpp
│   │   │   │   │   ├── d3diunk.cpp
│   │   │   │   │   ├── d3dmem.cpp
│   │   │   │   │   ├── d3dtex.cpp
│   │   │   │   │   ├── deviunk.cpp
│   │   │   │   │   ├── devstate.cpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dlld3d.cpp
│   │   │   │   │   ├── dp2hal.cpp
│   │   │   │   │   ├── dphal.cpp
│   │   │   │   │   ├── dpoldhal.cpp
│   │   │   │   │   ├── genpick.cpp
│   │   │   │   │   ├── halbuf.cpp
│   │   │   │   │   ├── haldrv.cpp
│   │   │   │   │   ├── halexe.cpp
│   │   │   │   │   ├── halmat.cpp
│   │   │   │   │   ├── halscene.cpp
│   │   │   │   │   ├── halstate.cpp
│   │   │   │   │   ├── haltex.cpp
│   │   │   │   │   ├── hwprov.cpp
│   │   │   │   │   ├── init.c
│   │   │   │   │   ├── knibbt.cpp
│   │   │   │   │   ├── light.cpp
│   │   │   │   │   ├── liunk.cpp
│   │   │   │   │   ├── material.cpp
│   │   │   │   │   ├── matiunk.cpp
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── table.cpp
│   │   │   │   │   ├── testprov.cpp
│   │   │   │   │   ├── texiunk.cpp
│   │   │   │   │   ├── texman.cpp
│   │   │   │   │   ├── vertbuf.cpp
│   │   │   │   │   ├── vwiunk.cpp
│   │   │   │   │   └── vwport.cpp
│   │   │   │   ├── d3dutil/
│   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── math.asm
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── _dpf.cpp
│   │   │   │   │   ├── _memalloc.c
│   │   │   │   │   ├── cppdbg.cpp
│   │   │   │   │   ├── cppdbg.hpp
│   │   │   │   │   ├── d3dflt.cpp
│   │   │   │   │   ├── d3dflt.h
│   │   │   │   │   ├── d3dutil.cpp
│   │   │   │   │   ├── d3dutil.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── hrstr.cpp
│   │   │   │   │   ├── icprof.inc
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── profile.inc
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── texdiff.h
│   │   │   │   │   └── texdiff.inc
│   │   │   │   ├── inc/
│   │   │   │   │   ├── commdrv.hpp
│   │   │   │   │   ├── d3dfe.hpp
│   │   │   │   │   ├── d3di.hpp
│   │   │   │   │   ├── d3ditype.h
│   │   │   │   │   ├── d3dmem.h
│   │   │   │   │   ├── d3dvec.inl
│   │   │   │   │   ├── dditypes.hpp
│   │   │   │   │   ├── fltval.h
│   │   │   │   │   ├── genlight.h
│   │   │   │   │   ├── genpick.hpp
│   │   │   │   │   ├── haldrv.hpp
│   │   │   │   │   ├── halprov.h
│   │   │   │   │   ├── handle.hpp
│   │   │   │   │   ├── span.h
│   │   │   │   │   └── testfile.h
│   │   │   │   ├── lib/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   └── i386/
│   │   │   │   │   │       ├── ikpsgp.dll
│   │   │   │   │   │       ├── ikpsgp.lib
│   │   │   │   │   │       ├── ikpsgpbbt.lib
│   │   │   │   │   │       ├── ipsgp.lib
│   │   │   │   │   │       ├── ipsgpbbt.lib
│   │   │   │   │   │       ├── x3d.lib
│   │   │   │   │   │       └── x3dbbt.lib
│   │   │   │   │   └── win9x/
│   │   │   │   │       └── i386/
│   │   │   │   │           ├── ikpsgp.dll
│   │   │   │   │           ├── ikpsgp.lib
│   │   │   │   │           ├── ikpsgpbbt.lib
│   │   │   │   │           ├── ipsgp.lib
│   │   │   │   │           ├── ipsgpbbt.lib
│   │   │   │   │           ├── x3d.lib
│   │   │   │   │           └── x3dbbt.lib
│   │   │   │   ├── pipeln/
│   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── _ftransa.asm
│   │   │   │   │   │   ├── _ftransg.asm
│   │   │   │   │   │   ├── ftrans.asm
│   │   │   │   │   │   ├── light.asm
│   │   │   │   │   │   ├── macros.asm
│   │   │   │   │   │   ├── tclipp5.asm
│   │   │   │   │   │   └── tclipp6.asm
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── clip.h
│   │   │   │   │   │   ├── clipfunc.h
│   │   │   │   │   │   ├── clipper.h
│   │   │   │   │   │   ├── clipprim.h
│   │   │   │   │   │   ├── d3dfei.h
│   │   │   │   │   │   ├── light.h
│   │   │   │   │   │   ├── pentium2.inc
│   │   │   │   │   │   └── procver.h
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── clipper.cpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dpclip.cpp
│   │   │   │   │   ├── gensym.cpp
│   │   │   │   │   ├── haltrans.cpp
│   │   │   │   │   ├── helxfrm.cpp
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── pvvid.mcp
│   │   │   │   │   ├── rgblt.cpp
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── rast/
│   │   │   │   │   ├── bin/
│   │   │   │   │   │   └── x86/
│   │   │   │   │   │       └── m4.exe
│   │   │   │   │   ├── cmmxspan/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── matest.mcp
│   │   │   │   │   │   ├── matest_mh.mh
│   │   │   │   │   │   ├── mbeadtbl.mcp
│   │   │   │   │   │   ├── mbldfncs.cpp
│   │   │   │   │   │   ├── mbldfncs.h
│   │   │   │   │   │   ├── mbufread.cpp
│   │   │   │   │   │   ├── mbufread.h
│   │   │   │   │   │   ├── mbufwrt.cpp
│   │   │   │   │   │   ├── mbufwrt.h
│   │   │   │   │   │   ├── mclrbld.mcp
│   │   │   │   │   │   ├── mclrgen.mcp
│   │   │   │   │   │   ├── mcrbd_mh.mh
│   │   │   │   │   │   ├── mcrgn_mh.mh
│   │   │   │   │   │   ├── mloop.h
│   │   │   │   │   │   ├── mloop.mcp
│   │   │   │   │   │   ├── mspnpars.cpp
│   │   │   │   │   │   ├── mspnpars.h
│   │   │   │   │   │   ├── mspnutil.cpp
│   │   │   │   │   │   ├── mspnutil.h
│   │   │   │   │   │   ├── mtest.mcp
│   │   │   │   │   │   ├── mtest_mh.mh
│   │   │   │   │   │   ├── mtexaddr.mh
│   │   │   │   │   │   ├── mtexfilt.cpp
│   │   │   │   │   │   ├── mtexfilt.h
│   │   │   │   │   │   ├── mtexread.mcp
│   │   │   │   │   │   ├── mtstf_mh.mh
│   │   │   │   │   │   ├── mtstfail.mcp
│   │   │   │   │   │   ├── mtx1a_mh.mh
│   │   │   │   │   │   ├── mtx1addr.mcp
│   │   │   │   │   │   ├── mtx2a_mh.mh
│   │   │   │   │   │   ├── mtx2addr.mcp
│   │   │   │   │   │   ├── mtxbd_mh.mh
│   │   │   │   │   │   ├── mtxblend.mcp
│   │   │   │   │   │   ├── mtxrd_mh.mh
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── cspan/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── catest.mcp
│   │   │   │   │   │   ├── catest_mh.mh
│   │   │   │   │   │   ├── cbeadtbl.mcp
│   │   │   │   │   │   ├── cbldfncs.cpp
│   │   │   │   │   │   ├── cbldfncs.h
│   │   │   │   │   │   ├── cbufread.cpp
│   │   │   │   │   │   ├── cbufread.h
│   │   │   │   │   │   ├── cbufwrt.cpp
│   │   │   │   │   │   ├── cbufwrt.h
│   │   │   │   │   │   ├── cclrbld.mcp
│   │   │   │   │   │   ├── cclrgen.mcp
│   │   │   │   │   │   ├── ccrbd_mh.mh
│   │   │   │   │   │   ├── ccrgn_mh.mh
│   │   │   │   │   │   ├── cloop.h
│   │   │   │   │   │   ├── cloop.mcp
│   │   │   │   │   │   ├── cspnpars.cpp
│   │   │   │   │   │   ├── cspnpars.h
│   │   │   │   │   │   ├── cspnutil.cpp
│   │   │   │   │   │   ├── cspnutil.h
│   │   │   │   │   │   ├── ctest.mcp
│   │   │   │   │   │   ├── ctest_mh.mh
│   │   │   │   │   │   ├── ctexaddr.mh
│   │   │   │   │   │   ├── ctexfilt.cpp
│   │   │   │   │   │   ├── ctexfilt.h
│   │   │   │   │   │   ├── ctexread.mcp
│   │   │   │   │   │   ├── ctstf_mh.mh
│   │   │   │   │   │   ├── ctstfail.mcp
│   │   │   │   │   │   ├── ctx1a_mh.mh
│   │   │   │   │   │   ├── ctx1addr.mcp
│   │   │   │   │   │   ├── ctx2a_mh.mh
│   │   │   │   │   │   ├── ctx2addr.mcp
│   │   │   │   │   │   ├── ctxbd_mh.mh
│   │   │   │   │   │   ├── ctxblend.mcp
│   │   │   │   │   │   ├── ctxrd_mh.mh
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── d3dif/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── d3dif.cpp
│   │   │   │   │   │   ├── d3dif.hpp
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── dprim2.mcp
│   │   │   │   │   │   ├── drawprim.cpp
│   │   │   │   │   │   ├── getcaps.h
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── nullif.mcp
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── pmfns.mcp
│   │   │   │   │   │   ├── pmfns_mh.mh
│   │   │   │   │   │   ├── rampif.cpp
│   │   │   │   │   │   ├── ramprov.cpp
│   │   │   │   │   │   ├── rastctx.cpp
│   │   │   │   │   │   ├── rasttex.cpp
│   │   │   │   │   │   ├── rendprim.cpp
│   │   │   │   │   │   ├── sources.inc
│   │   │   │   │   │   ├── swprov.cpp
│   │   │   │   │   │   └── swprov.hpp
│   │   │   │   │   ├── d3drast/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── d3drast.cpp
│   │   │   │   │   │   ├── d3drast.def
│   │   │   │   │   │   ├── d3drast.dir
│   │   │   │   │   │   ├── d3drast.rc
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── bead.mh
│   │   │   │   │   │   ├── dxshad.h
│   │   │   │   │   │   ├── lists.h
│   │   │   │   │   │   ├── m4hdr.mh
│   │   │   │   │   │   ├── mlrfns.h
│   │   │   │   │   │   ├── mlspan.h
│   │   │   │   │   │   ├── mmxemul.h
│   │   │   │   │   │   ├── rampbead.mh
│   │   │   │   │   │   ├── rast.h
│   │   │   │   │   │   ├── setup.hpp
│   │   │   │   │   │   └── stp_base.h
│   │   │   │   │   ├── mlspan/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── cmlrast.cpp
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── nothing.cpp
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── mmxemul/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── mmxemul.cpp
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── mmxspan/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── atest.mas
│   │   │   │   │   │   ├── atest_mh.mh
│   │   │   │   │   │   ├── beadtbl.mcp
│   │   │   │   │   │   ├── bldfuncs.h
│   │   │   │   │   │   ├── bldfuncs.mas
│   │   │   │   │   │   ├── bufread.h
│   │   │   │   │   │   ├── bufread.mas
│   │   │   │   │   │   ├── bufwrite.h
│   │   │   │   │   │   ├── bufwrite.mas
│   │   │   │   │   │   ├── bufwrite.mh
│   │   │   │   │   │   ├── clrbd_mh.mh
│   │   │   │   │   │   ├── clrgn_mh.mh
│   │   │   │   │   │   ├── colorbld.mas
│   │   │   │   │   │   ├── colorgen.mas
│   │   │   │   │   │   ├── colorgen.mh
│   │   │   │   │   │   ├── cvars.mh
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── i386src.inc
│   │   │   │   │   │   ├── iammx.inc
│   │   │   │   │   │   ├── loop.h
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── ml1.mas
│   │   │   │   │   │   ├── ml10.mas
│   │   │   │   │   │   ├── ml11.mas
│   │   │   │   │   │   ├── ml12.mas
│   │   │   │   │   │   ├── ml13.mas
│   │   │   │   │   │   ├── ml14.mas
│   │   │   │   │   │   ├── ml15.mas
│   │   │   │   │   │   ├── ml16.mas
│   │   │   │   │   │   ├── ml17.mas
│   │   │   │   │   │   ├── ml18.mas
│   │   │   │   │   │   ├── ml19.mas
│   │   │   │   │   │   ├── ml2.mas
│   │   │   │   │   │   ├── ml20.mas
│   │   │   │   │   │   ├── ml21.mas
│   │   │   │   │   │   ├── ml22.mas
│   │   │   │   │   │   ├── ml23.mas
│   │   │   │   │   │   ├── ml24.mas
│   │   │   │   │   │   ├── ml25.mas
│   │   │   │   │   │   ├── ml26.mas
│   │   │   │   │   │   ├── ml27.mas
│   │   │   │   │   │   ├── ml28.mas
│   │   │   │   │   │   ├── ml3.mas
│   │   │   │   │   │   ├── ml4.mas
│   │   │   │   │   │   ├── ml5.mas
│   │   │   │   │   │   ├── ml6.mas
│   │   │   │   │   │   ├── ml7.mas
│   │   │   │   │   │   ├── ml8.mas
│   │   │   │   │   │   ├── ml9.mas
│   │   │   │   │   │   ├── monolith.txt
│   │   │   │   │   │   ├── nommxsrc.inc
│   │   │   │   │   │   ├── offs_acp.acp
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── sources.inc
│   │   │   │   │   │   ├── spanpars.h
│   │   │   │   │   │   ├── spanpars.mas
│   │   │   │   │   │   ├── spanutil.cpp
│   │   │   │   │   │   ├── spanutil.h
│   │   │   │   │   │   ├── stp_base.h
│   │   │   │   │   │   ├── test.mas
│   │   │   │   │   │   ├── test.mh
│   │   │   │   │   │   ├── test_mh.mh
│   │   │   │   │   │   ├── tex1a_mh.mh
│   │   │   │   │   │   ├── tex1addr.mas
│   │   │   │   │   │   ├── tex1addr.mh
│   │   │   │   │   │   ├── tex2a_mh.mh
│   │   │   │   │   │   ├── tex2addr.mas
│   │   │   │   │   │   ├── texaddra.mh
│   │   │   │   │   │   ├── texbd_mh.mh
│   │   │   │   │   │   ├── texblend.mas
│   │   │   │   │   │   ├── texblend.mh
│   │   │   │   │   │   ├── texrd_mh.mh
│   │   │   │   │   │   ├── texread.mas
│   │   │   │   │   │   ├── texread.mh
│   │   │   │   │   │   ├── tstf_mh.mh
│   │   │   │   │   │   ├── tstfail.mas
│   │   │   │   │   │   └── tstfail.mh
│   │   │   │   │   ├── rampmat/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── cmap.h
│   │   │   │   │   │   ├── colall.h
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── indcmap.cpp
│   │   │   │   │   │   ├── indcmap.h
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── palette.cpp
│   │   │   │   │   │   ├── palette.h
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── ramp.txt
│   │   │   │   │   │   ├── rampif.h
│   │   │   │   │   │   ├── rampmap.cpp
│   │   │   │   │   │   ├── rampmap.h
│   │   │   │   │   │   ├── rampmat.hpp
│   │   │   │   │   │   ├── rampmat.mcp
│   │   │   │   │   │   ├── rampmisc.h
│   │   │   │   │   │   ├── rgbmap.cpp
│   │   │   │   │   │   ├── rgbmap.h
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── rampold/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── d3di.h
│   │   │   │   │   │   ├── d3dramp.def
│   │   │   │   │   │   ├── d3dramp.rc
│   │   │   │   │   │   ├── d3drlddi.h
│   │   │   │   │   │   ├── dditypes.h
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── dlist.h
│   │   │   │   │   │   ├── dmath.c
│   │   │   │   │   │   ├── dmath.h
│   │   │   │   │   │   ├── driver.h
│   │   │   │   │   │   ├── equates.asm
│   │   │   │   │   │   ├── fltval.h
│   │   │   │   │   │   ├── hdivtab.i
│   │   │   │   │   │   ├── i386src.inc
│   │   │   │   │   │   ├── macros.asm
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── offs_acp.acp
│   │   │   │   │   │   ├── offsets.asm
│   │   │   │   │   │   ├── osdep.h
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── rampold.cpp
│   │   │   │   │   │   ├── rampold.dir
│   │   │   │   │   │   ├── rampold.h
│   │   │   │   │   │   ├── rlreg.h
│   │   │   │   │   │   ├── rmfillf5.mas
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── rampspan/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── i386src.inc
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── offs_acp.acp
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── raloop.mas
│   │   │   │   │   │   ├── ramppix.mh
│   │   │   │   │   │   ├── rbeadtbl.mcp
│   │   │   │   │   │   ├── rloop.mcp
│   │   │   │   │   │   ├── rloop_mh.mh
│   │   │   │   │   │   ├── rmono.h
│   │   │   │   │   │   ├── rrampcpy.mcp
│   │   │   │   │   │   ├── rrampgen.mcp
│   │   │   │   │   │   ├── rspnpars.cpp
│   │   │   │   │   │   ├── rspnutil.h
│   │   │   │   │   │   ├── rtexaddr.mh
│   │   │   │   │   │   ├── rtexread.mcp
│   │   │   │   │   │   ├── rtexread.mh
│   │   │   │   │   │   ├── rtrd_mh.mh
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── setup/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── amd64/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── attrs.cpp
│   │   │   │   │   │   ├── attrs_mh.mh
│   │   │   │   │   │   ├── attrscpp.mcp
│   │   │   │   │   │   ├── attrsx86.mas
│   │   │   │   │   │   ├── attrsx86.mh
│   │   │   │   │   │   ├── buffer.cpp
│   │   │   │   │   │   ├── cppsrc.inc
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── i386src.inc
│   │   │   │   │   │   ├── line.cpp
│   │   │   │   │   │   ├── lstp.cpp
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── offs_acp.acp
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── point.cpp
│   │   │   │   │   │   ├── primproc.cpp
│   │   │   │   │   │   ├── rsdbg.cpp
│   │   │   │   │   │   ├── rsdbg.hpp
│   │   │   │   │   │   ├── sources.inc
│   │   │   │   │   │   ├── tri.cpp
│   │   │   │   │   │   ├── tstp.cpp
│   │   │   │   │   │   ├── tstp_mh.mh
│   │   │   │   │   │   ├── tstpcpp.mcp
│   │   │   │   │   │   ├── tstpx86.mas
│   │   │   │   │   │   ├── walk.cpp
│   │   │   │   │   │   ├── walk_mh.mh
│   │   │   │   │   │   ├── walkcpp.cpp
│   │   │   │   │   │   └── walkx86.mas
│   │   │   │   │   ├── spaninit/
│   │   │   │   │   │   ├── bc9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bcnt/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bdstr_mh.mh
│   │   │   │   │   │   ├── beadstr.mcp
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── rastcap.h
│   │   │   │   │   │   ├── rastcoll.cpp
│   │   │   │   │   │   ├── rastcoll.h
│   │   │   │   │   │   ├── sources.inc
│   │   │   │   │   │   ├── spaninit.mcp
│   │   │   │   │   │   ├── spindbg.cpp
│   │   │   │   │   │   └── spindbg.hpp
│   │   │   │   │   ├── codeconv.txt
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── rast.mk
│   │   │   │   │   ├── rast95.mk
│   │   │   │   │   ├── rastnt.mk
│   │   │   │   │   ├── rastrule.mk
│   │   │   │   │   └── readme.txt
│   │   │   │   ├── bldd3d.mk
│   │   │   │   ├── dirs
│   │   │   │   ├── makefil0
│   │   │   │   ├── ntd3d.mk
│   │   │   │   └── win95d3d.mk
│   │   │   ├── dx7/
│   │   │   │   ├── fe/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── d3dcom.h
│   │   │   │   │   ├── d3dcreat.cpp
│   │   │   │   │   ├── d3ddev.cpp
│   │   │   │   │   ├── d3diunk.cpp
│   │   │   │   │   ├── d3dmem.cpp
│   │   │   │   │   ├── d3dpr.hpp
│   │   │   │   │   ├── d3dtex.cpp
│   │   │   │   │   ├── deviunk.cpp
│   │   │   │   │   ├── devstate.cpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dlld3d.cpp
│   │   │   │   │   ├── dp2hal.cpp
│   │   │   │   │   ├── dpgen.h
│   │   │   │   │   ├── dphal.cpp
│   │   │   │   │   ├── dpoldhal.cpp
│   │   │   │   │   ├── drawprim.cpp
│   │   │   │   │   ├── drawprim.hpp
│   │   │   │   │   ├── halbuf.cpp
│   │   │   │   │   ├── haldrv.cpp
│   │   │   │   │   ├── halscene.cpp
│   │   │   │   │   ├── haltex.cpp
│   │   │   │   │   ├── hwprov.cpp
│   │   │   │   │   ├── hwprov.h
│   │   │   │   │   ├── init.c
│   │   │   │   │   ├── lighting.cpp
│   │   │   │   │   ├── lists.hpp
│   │   │   │   │   ├── object.h
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── stateset.cpp
│   │   │   │   │   ├── stateset.hpp
│   │   │   │   │   ├── subwtype.h
│   │   │   │   │   ├── surfiter.hpp
│   │   │   │   │   ├── table.cpp
│   │   │   │   │   ├── testprov.cpp
│   │   │   │   │   ├── testprov.h
│   │   │   │   │   ├── texman.cpp
│   │   │   │   │   ├── texman.hpp
│   │   │   │   │   ├── tldevice.cpp
│   │   │   │   │   ├── tlhal.h
│   │   │   │   │   ├── vertbuf.cpp
│   │   │   │   │   └── vwport.cpp
│   │   │   │   ├── inc/
│   │   │   │   │   ├── commdrv.hpp
│   │   │   │   │   ├── d3dfe.hpp
│   │   │   │   │   ├── d3di.hpp
│   │   │   │   │   ├── d3ditype.h
│   │   │   │   │   ├── d3dmem.h
│   │   │   │   │   ├── dditypes.hpp
│   │   │   │   │   ├── fltval.h
│   │   │   │   │   ├── genlight.h
│   │   │   │   │   ├── genpick.hpp
│   │   │   │   │   ├── haldrv.hpp
│   │   │   │   │   ├── halprov.h
│   │   │   │   │   ├── span.h
│   │   │   │   │   └── testfile.h
│   │   │   │   ├── lib/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   └── i386/
│   │   │   │   │   │       ├── ikpsgp700.lib
│   │   │   │   │   │       ├── ikpsgp7bbt.lib
│   │   │   │   │   │       ├── iwpsgp700.lib
│   │   │   │   │   │       ├── iwpsgp7bbt.lib
│   │   │   │   │   │       ├── x3d.lib
│   │   │   │   │   │       └── x3dbbt.lib
│   │   │   │   │   └── win9x/
│   │   │   │   │       └── i386/
│   │   │   │   │           ├── ikpsgp700.lib
│   │   │   │   │           ├── ikpsgp7bbt.lib
│   │   │   │   │           ├── iwpsgp700.lib
│   │   │   │   │           ├── iwpsgp7bbt.lib
│   │   │   │   │           ├── x3d.lib
│   │   │   │   │           └── x3dbbt.lib
│   │   │   │   ├── link/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── d3dim700.rc
│   │   │   │   │   ├── d3dim700.src
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── rast/
│   │   │   │   │   ├── bin/
│   │   │   │   │   │   └── x86/
│   │   │   │   │   │       └── m4.exe
│   │   │   │   │   ├── cspan/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── catest.mcp
│   │   │   │   │   │   ├── catest_mh.mh
│   │   │   │   │   │   ├── cbeadtbl.mcp
│   │   │   │   │   │   ├── cbldfncs.cpp
│   │   │   │   │   │   ├── cbldfncs.h
│   │   │   │   │   │   ├── cbufread.cpp
│   │   │   │   │   │   ├── cbufread.h
│   │   │   │   │   │   ├── cbufwrt.cpp
│   │   │   │   │   │   ├── cbufwrt.h
│   │   │   │   │   │   ├── cclrbld.mcp
│   │   │   │   │   │   ├── cclrgen.mcp
│   │   │   │   │   │   ├── ccrbd_mh.mh
│   │   │   │   │   │   ├── ccrgn_mh.mh
│   │   │   │   │   │   ├── cloop.h
│   │   │   │   │   │   ├── cloop.mcp
│   │   │   │   │   │   ├── cspnpars.cpp
│   │   │   │   │   │   ├── cspnpars.h
│   │   │   │   │   │   ├── cspnutil.cpp
│   │   │   │   │   │   ├── cspnutil.h
│   │   │   │   │   │   ├── ctest.mcp
│   │   │   │   │   │   ├── ctest_mh.mh
│   │   │   │   │   │   ├── ctexaddr.mh
│   │   │   │   │   │   ├── ctexfilt.cpp
│   │   │   │   │   │   ├── ctexfilt.h
│   │   │   │   │   │   ├── ctexread.mcp
│   │   │   │   │   │   ├── ctstf_mh.mh
│   │   │   │   │   │   ├── ctstfail.mcp
│   │   │   │   │   │   ├── ctx1a_mh.mh
│   │   │   │   │   │   ├── ctx1addr.mcp
│   │   │   │   │   │   ├── ctx2a_mh.mh
│   │   │   │   │   │   ├── ctx2addr.mcp
│   │   │   │   │   │   ├── ctxa_mh.mh
│   │   │   │   │   │   ├── ctxaddr.mcp
│   │   │   │   │   │   ├── ctxbd_mh.mh
│   │   │   │   │   │   ├── ctxblend.mcp
│   │   │   │   │   │   ├── ctxrd_mh.mh
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── d3dif/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── d3dif.cpp
│   │   │   │   │   │   ├── d3dif.hpp
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── dprim2.mcp
│   │   │   │   │   │   ├── drawprim.cpp
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── pmfns.mcp
│   │   │   │   │   │   ├── pmfns_mh.mh
│   │   │   │   │   │   ├── rastctx.cpp
│   │   │   │   │   │   ├── rasttex.cpp
│   │   │   │   │   │   ├── rendprim.cpp
│   │   │   │   │   │   ├── sources.inc
│   │   │   │   │   │   ├── swprov.cpp
│   │   │   │   │   │   └── swprov.hpp
│   │   │   │   │   ├── inc/
│   │   │   │   │   │   ├── bead.mh
│   │   │   │   │   │   ├── dxshad.h
│   │   │   │   │   │   ├── m4hdr.mh
│   │   │   │   │   │   ├── mlrfns.h
│   │   │   │   │   │   ├── mlspan.h
│   │   │   │   │   │   ├── mmxemul.h
│   │   │   │   │   │   ├── rast.h
│   │   │   │   │   │   ├── setup.hpp
│   │   │   │   │   │   └── stp_base.h
│   │   │   │   │   ├── mlspan/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── cmlrast.cpp
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── nothing.cpp
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── mmxemul/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── mmxemul.cpp
│   │   │   │   │   │   └── sources.inc
│   │   │   │   │   ├── mmxspan/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── atest.mas
│   │   │   │   │   │   ├── atest_mh.mh
│   │   │   │   │   │   ├── beadtbl.mcp
│   │   │   │   │   │   ├── bldfuncs.h
│   │   │   │   │   │   ├── bldfuncs.mas
│   │   │   │   │   │   ├── bufread.h
│   │   │   │   │   │   ├── bufread.mas
│   │   │   │   │   │   ├── bufwrite.h
│   │   │   │   │   │   ├── bufwrite.mas
│   │   │   │   │   │   ├── bufwrite.mh
│   │   │   │   │   │   ├── clrbd_mh.mh
│   │   │   │   │   │   ├── clrgn_mh.mh
│   │   │   │   │   │   ├── colorbld.mas
│   │   │   │   │   │   ├── colorgen.mas
│   │   │   │   │   │   ├── colorgen.mh
│   │   │   │   │   │   ├── cvars.mh
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── i386src.inc
│   │   │   │   │   │   ├── iammx.inc
│   │   │   │   │   │   ├── loop.h
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── ml1.mas
│   │   │   │   │   │   ├── ml10.mas
│   │   │   │   │   │   ├── ml11.mas
│   │   │   │   │   │   ├── ml12.mas
│   │   │   │   │   │   ├── ml13.mas
│   │   │   │   │   │   ├── ml14.mas
│   │   │   │   │   │   ├── ml15.mas
│   │   │   │   │   │   ├── ml16.mas
│   │   │   │   │   │   ├── ml17.mas
│   │   │   │   │   │   ├── ml18.mas
│   │   │   │   │   │   ├── ml19.mas
│   │   │   │   │   │   ├── ml2.mas
│   │   │   │   │   │   ├── ml20.mas
│   │   │   │   │   │   ├── ml21.mas
│   │   │   │   │   │   ├── ml22.mas
│   │   │   │   │   │   ├── ml23.mas
│   │   │   │   │   │   ├── ml24.mas
│   │   │   │   │   │   ├── ml25.mas
│   │   │   │   │   │   ├── ml26.mas
│   │   │   │   │   │   ├── ml27.mas
│   │   │   │   │   │   ├── ml28.mas
│   │   │   │   │   │   ├── ml3.mas
│   │   │   │   │   │   ├── ml4.mas
│   │   │   │   │   │   ├── ml5.mas
│   │   │   │   │   │   ├── ml6.mas
│   │   │   │   │   │   ├── ml7.mas
│   │   │   │   │   │   ├── ml8.mas
│   │   │   │   │   │   ├── ml9.mas
│   │   │   │   │   │   ├── monolith.txt
│   │   │   │   │   │   ├── nommxsrc.inc
│   │   │   │   │   │   ├── offs_acp.acp
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── sources.inc
│   │   │   │   │   │   ├── spanpars.h
│   │   │   │   │   │   ├── spanpars.mas
│   │   │   │   │   │   ├── spanutil.cpp
│   │   │   │   │   │   ├── spanutil.h
│   │   │   │   │   │   ├── stp_base.h
│   │   │   │   │   │   ├── test.mas
│   │   │   │   │   │   ├── test.mh
│   │   │   │   │   │   ├── test_mh.mh
│   │   │   │   │   │   ├── tex1a_mh.mh
│   │   │   │   │   │   ├── tex1addr.mas
│   │   │   │   │   │   ├── tex1addr.mh
│   │   │   │   │   │   ├── tex2a_mh.mh
│   │   │   │   │   │   ├── tex2addr.mas
│   │   │   │   │   │   ├── texa_mh.mh
│   │   │   │   │   │   ├── texaddr.mas
│   │   │   │   │   │   ├── texaddra.mh
│   │   │   │   │   │   ├── texbd_mh.mh
│   │   │   │   │   │   ├── texblend.mas
│   │   │   │   │   │   ├── texblend.mh
│   │   │   │   │   │   ├── texrd_mh.mh
│   │   │   │   │   │   ├── texread.mas
│   │   │   │   │   │   ├── texread.mh
│   │   │   │   │   │   ├── tstf_mh.mh
│   │   │   │   │   │   ├── tstfail.mas
│   │   │   │   │   │   └── tstfail.mh
│   │   │   │   │   ├── setup/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── amd64/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── ia64/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── attrs.cpp
│   │   │   │   │   │   ├── attrs_mh.mh
│   │   │   │   │   │   ├── attrscpp.mcp
│   │   │   │   │   │   ├── attrsx86.mas
│   │   │   │   │   │   ├── attrsx86.mh
│   │   │   │   │   │   ├── buffer.cpp
│   │   │   │   │   │   ├── cppsrc.inc
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── i386src.inc
│   │   │   │   │   │   ├── line.cpp
│   │   │   │   │   │   ├── lstp.cpp
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── offs_acp.acp
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── point.cpp
│   │   │   │   │   │   ├── primproc.cpp
│   │   │   │   │   │   ├── rsdbg.cpp
│   │   │   │   │   │   ├── rsdbg.hpp
│   │   │   │   │   │   ├── sources.inc
│   │   │   │   │   │   ├── tri.cpp
│   │   │   │   │   │   ├── tstp.cpp
│   │   │   │   │   │   ├── tstp_mh.mh
│   │   │   │   │   │   ├── tstpcpp.mcp
│   │   │   │   │   │   ├── tstpx86.mas
│   │   │   │   │   │   ├── walk.cpp
│   │   │   │   │   │   ├── walk_mh.mh
│   │   │   │   │   │   ├── walkcpp.cpp
│   │   │   │   │   │   └── walkx86.mas
│   │   │   │   │   ├── spaninit/
│   │   │   │   │   │   ├── daytona/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── win9x/
│   │   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── bdstr_mh.mh
│   │   │   │   │   │   ├── beadstr.mcp
│   │   │   │   │   │   ├── dirs
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── pch.cpp
│   │   │   │   │   │   ├── rastcap.h
│   │   │   │   │   │   ├── rastcoll.cpp
│   │   │   │   │   │   ├── rastcoll.h
│   │   │   │   │   │   ├── sources.inc
│   │   │   │   │   │   ├── spaninit.mcp
│   │   │   │   │   │   ├── spindbg.cpp
│   │   │   │   │   │   └── spindbg.hpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── rast.mk
│   │   │   │   │   ├── rast95.mk
│   │   │   │   │   ├── rastnt.mk
│   │   │   │   │   ├── rastrule.mk
│   │   │   │   │   └── readme.txt
│   │   │   │   ├── tnl/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── _ftransa.asm
│   │   │   │   │   │   ├── _ftransg.asm
│   │   │   │   │   │   ├── ftrans.asm
│   │   │   │   │   │   ├── light.asm
│   │   │   │   │   │   ├── macros.asm
│   │   │   │   │   │   ├── tclipp5.asm
│   │   │   │   │   │   └── tclipp6.asm
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── clip.h
│   │   │   │   │   ├── clipfunc.h
│   │   │   │   │   ├── clipper.cpp
│   │   │   │   │   ├── clipper.h
│   │   │   │   │   ├── clipprim.h
│   │   │   │   │   ├── d3dfei.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dpclip.cpp
│   │   │   │   │   ├── gensym.cpp
│   │   │   │   │   ├── helxfrm.cpp
│   │   │   │   │   ├── light.h
│   │   │   │   │   ├── loops.mcp
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── pvone.mcp
│   │   │   │   │   ├── pvvid.h
│   │   │   │   │   ├── pvvid.mcp
│   │   │   │   │   ├── pvvid.mh
│   │   │   │   │   ├── rgblt.cpp
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── util/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   ├── math.asm
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── _dpf.cpp
│   │   │   │   │   ├── _memalloc.c
│   │   │   │   │   ├── cppdbg.cpp
│   │   │   │   │   ├── cppdbg.hpp
│   │   │   │   │   ├── d3dflt.cpp
│   │   │   │   │   ├── d3dflt.h
│   │   │   │   │   ├── d3dutil.cpp
│   │   │   │   │   ├── d3dutil.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── hrstr.cpp
│   │   │   │   │   ├── icprof.inc
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── profile.inc
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── texdiff.h
│   │   │   │   │   └── texdiff.inc
│   │   │   │   ├── bldd3d.mk
│   │   │   │   ├── dirs
│   │   │   │   ├── makefil0
│   │   │   │   ├── ntd3d.mk
│   │   │   │   ├── readme.txt
│   │   │   │   └── win95d3d.mk
│   │   │   ├── ref/
│   │   │   │   ├── ddk/
│   │   │   │   │   ├── makentddkref.bat
│   │   │   │   │   ├── mk9xddk.bat
│   │   │   │   │   └── mkwin9x
│   │   │   │   ├── drv/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dprim2.cpp
│   │   │   │   │   ├── drawprim.cpp
│   │   │   │   │   ├── init.c
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── primfns.cpp
│   │   │   │   │   ├── primfns.hpp
│   │   │   │   │   ├── refif.cpp
│   │   │   │   │   ├── refif.hpp
│   │   │   │   │   ├── refprov.cpp
│   │   │   │   │   ├── refprov.hpp
│   │   │   │   │   ├── rralloc.cpp
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── inc/
│   │   │   │   │   ├── d3dref.h
│   │   │   │   │   ├── refrast.hpp
│   │   │   │   │   ├── reftnl.hpp
│   │   │   │   │   ├── refutil.h
│   │   │   │   │   ├── rrutil.hpp
│   │   │   │   │   └── templarr.hpp
│   │   │   │   ├── link/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── d3dref.def
│   │   │   │   │   ├── d3dref.rc
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── rast/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── attrfunc.cpp
│   │   │   │   │   ├── attrfunc.hpp
│   │   │   │   │   ├── cvgmask.cpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── edgefunc.cpp
│   │   │   │   │   ├── edgefunc.hpp
│   │   │   │   │   ├── fragproc.cpp
│   │   │   │   │   ├── fragrslv.cpp
│   │   │   │   │   ├── maplegcy.cpp
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── pixproc.cpp
│   │   │   │   │   ├── pixref.cpp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── refrast.cpp
│   │   │   │   │   ├── refrasti.cpp
│   │   │   │   │   ├── refrasti.hpp
│   │   │   │   │   ├── refs3tc.cpp
│   │   │   │   │   ├── rrutil.cpp
│   │   │   │   │   ├── rtarget.cpp
│   │   │   │   │   ├── scancnv.cpp
│   │   │   │   │   ├── setup.cpp
│   │   │   │   │   ├── shadow.cpp
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── texmap.cpp
│   │   │   │   │   ├── texstage.cpp
│   │   │   │   │   └── texture.cpp
│   │   │   │   ├── tnl/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── clip.h
│   │   │   │   │   ├── clipping.cpp
│   │   │   │   │   ├── clipping.hpp
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── lighting.cpp
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── procprim.cpp
│   │   │   │   │   ├── reftnl.cpp
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   └── xform.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── ntref.mk
│   │   │   │   ├── ref.mk
│   │   │   │   └── win9xref.mk
│   │   │   └── dirs
│   │   ├── d3d8/
│   │   │   ├── fe/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── d3dbase.cpp
│   │   │   │   ├── d3ddev.cpp
│   │   │   │   ├── d3dpr.hpp
│   │   │   │   ├── ddi.cpp
│   │   │   │   ├── ddi.inl
│   │   │   │   ├── ddidx8.cpp
│   │   │   │   ├── debugmon.cpp
│   │   │   │   ├── devstate.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── dlld3d.cpp
│   │   │   │   ├── drawprim.cpp
│   │   │   │   ├── drawprim.hpp
│   │   │   │   ├── helxfrm.cpp
│   │   │   │   ├── hmgr.cpp
│   │   │   │   ├── lighting.cpp
│   │   │   │   ├── npatch.cpp
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── pshader.cpp
│   │   │   │   ├── rgblt.cpp
│   │   │   │   ├── rtdmon.cpp
│   │   │   │   ├── sources.inc
│   │   │   │   ├── stateset.cpp
│   │   │   │   ├── stateset.hpp
│   │   │   │   ├── vshader.cpp
│   │   │   │   └── vwport.cpp
│   │   │   ├── fw/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── _dpf.c
│   │   │   │   ├── _memallo.c
│   │   │   │   ├── buffer.cpp
│   │   │   │   ├── buffer.hpp
│   │   │   │   ├── cubemap.cpp
│   │   │   │   ├── cubemap.hpp
│   │   │   │   ├── cubesurf.cpp
│   │   │   │   ├── cubesurf.hpp
│   │   │   │   ├── d3dmem.cpp
│   │   │   │   ├── d3dobj.cpp
│   │   │   │   ├── d3dobj.hpp
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── ddcreate.cpp
│   │   │   │   ├── ddgdi32.c
│   │   │   │   ├── ddithunk.h
│   │   │   │   ├── ddrawpr.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── drvinfo.c
│   │   │   │   ├── dwinproc.cpp
│   │   │   │   ├── dxcursor.cpp
│   │   │   │   ├── dxcursor.hpp
│   │   │   │   ├── dxgcreat.cpp
│   │   │   │   ├── dxgint.h
│   │   │   │   ├── enum.cpp
│   │   │   │   ├── enum.hpp
│   │   │   │   ├── fcache.cpp
│   │   │   │   ├── fcache.hpp
│   │   │   │   ├── getri.c
│   │   │   │   ├── ibuffer.cpp
│   │   │   │   ├── ibuffer.hpp
│   │   │   │   ├── init.cpp
│   │   │   │   ├── mipmap.cpp
│   │   │   │   ├── mipmap.hpp
│   │   │   │   ├── mipsurf.cpp
│   │   │   │   ├── mipsurf.hpp
│   │   │   │   ├── mipvol.cpp
│   │   │   │   ├── mipvol.hpp
│   │   │   │   ├── pixel.cpp
│   │   │   │   ├── pixel.hpp
│   │   │   │   ├── resource.cpp
│   │   │   │   ├── resource.hpp
│   │   │   │   ├── resource.inl
│   │   │   │   ├── sources.inc
│   │   │   │   ├── surface.cpp
│   │   │   │   ├── surface.hpp
│   │   │   │   ├── swapchan.cpp
│   │   │   │   ├── swapchan.hpp
│   │   │   │   ├── swddi.c
│   │   │   │   ├── texture.cpp
│   │   │   │   ├── texture.hpp
│   │   │   │   ├── vbuffer.cpp
│   │   │   │   ├── vbuffer.hpp
│   │   │   │   ├── volume.cpp
│   │   │   │   └── volume.hpp
│   │   │   ├── gensym/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── gensym.cpp
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources.inc
│   │   │   ├── inc/
│   │   │   │   ├── d3d8ddi.h
│   │   │   │   ├── d3dfe.hpp
│   │   │   │   ├── d3di.hpp
│   │   │   │   ├── d3ditype.h
│   │   │   │   ├── d3dmem.h
│   │   │   │   ├── d3dtempl.hpp
│   │   │   │   ├── ddi.h
│   │   │   │   ├── ddibase.h
│   │   │   │   ├── debugmon.hpp
│   │   │   │   ├── fltval.h
│   │   │   │   ├── hmgr.hpp
│   │   │   │   ├── ids8.h
│   │   │   │   ├── lists.hpp
│   │   │   │   ├── osthunk.h
│   │   │   │   ├── pipeln.h
│   │   │   │   ├── pshader.hpp
│   │   │   │   ├── rtdmon.hpp
│   │   │   │   ├── span.h
│   │   │   │   ├── testfile.h
│   │   │   │   ├── vshader.hpp
│   │   │   │   └── vvm.h
│   │   │   ├── lib/
│   │   │   │   ├── daytona/
│   │   │   │   │   └── i386/
│   │   │   │   │       ├── ikpsgp800.lib
│   │   │   │   │       ├── ikpsgp800d.lib
│   │   │   │   │       ├── ikpsgp8bbt.lib
│   │   │   │   │       ├── iwpsgp800.lib
│   │   │   │   │       ├── iwpsgp800d.lib
│   │   │   │   │       ├── iwpsgp8bbt.lib
│   │   │   │   │       ├── x3d.lib
│   │   │   │   │       ├── x3dbbt.lib
│   │   │   │   │       ├── x3dbbtd.lib
│   │   │   │   │       └── x3dd.lib
│   │   │   │   └── win9x/
│   │   │   │       └── i386/
│   │   │   │           ├── ikpsgp800.lib
│   │   │   │           ├── ikpsgp800d.lib
│   │   │   │           ├── ikpsgp8bbt.lib
│   │   │   │           ├── iwpsgp800.lib
│   │   │   │           ├── iwpsgp800d.lib
│   │   │   │           ├── iwpsgp8bbt.lib
│   │   │   │           ├── x3d.lib
│   │   │   │           ├── x3dbbt.lib
│   │   │   │           ├── x3dbbtd.lib
│   │   │   │           └── x3dd.lib
│   │   │   ├── linkdll/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── d3d8.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── d3d8.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── d3d8.rc
│   │   │   │   ├── dirs
│   │   │   │   └── sources.inc
│   │   │   ├── linklib/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── d3d8.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── d3d8.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── makefil0
│   │   │   │   └── sources.inc
│   │   │   ├── osthunk/
│   │   │   │   ├── whistler/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── d3d8thk.def
│   │   │   │   │   ├── d3d8thk.rc
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── win2k/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── lib/
│   │   │   │   │   │   │   └── i386/
│   │   │   │   │   │   │       └── w32umode.lib
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── d3d8thk.def
│   │   │   │   │   ├── d3d8thk.rc
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── sources.inc
│   │   │   │   └── dirs
│   │   │   ├── ref/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── common.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── empty.cpp
│   │   │   │   ├── pch.cpp
│   │   │   │   └── sources.inc
│   │   │   ├── shval/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── errlog.cpp
│   │   │   │   ├── errlog.hpp
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── pshdrval.cpp
│   │   │   │   ├── pshdrval.hpp
│   │   │   │   ├── psval10.cpp
│   │   │   │   ├── psval14.cpp
│   │   │   │   ├── sources.inc
│   │   │   │   ├── valbase.cpp
│   │   │   │   ├── valbase.hpp
│   │   │   │   ├── vshdrval.cpp
│   │   │   │   └── vshdrval.hpp
│   │   │   ├── tnl/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dll/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── i386/
│   │   │   │   │   ├── _ftransa.asm
│   │   │   │   │   ├── _ftransg.asm
│   │   │   │   │   ├── ftrans.asm
│   │   │   │   │   ├── light.asm
│   │   │   │   │   ├── macros.asm
│   │   │   │   │   ├── tclipp5.asm
│   │   │   │   │   └── tclipp6.asm
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── clip.h
│   │   │   │   ├── clipfunc.h
│   │   │   │   ├── clipper.cpp
│   │   │   │   ├── clipper.h
│   │   │   │   ├── clipprim.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dpclip.cpp
│   │   │   │   ├── dpf.c
│   │   │   │   ├── dpf.h
│   │   │   │   ├── fe.h
│   │   │   │   ├── light.h
│   │   │   │   ├── loops.mcp
│   │   │   │   ├── makefile.dll
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── psgp.cpp
│   │   │   │   ├── psgp.def
│   │   │   │   ├── pvone.mcp
│   │   │   │   ├── pvvid.h
│   │   │   │   ├── pvvid.mcp
│   │   │   │   ├── pvvid.mh
│   │   │   │   ├── sources.dll
│   │   │   │   ├── sources.inc
│   │   │   │   └── vvm.cpp
│   │   │   ├── util/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── i386/
│   │   │   │   │   ├── math.asm
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── _dpf.cpp
│   │   │   │   ├── _memalloc.c
│   │   │   │   ├── cppdbg.cpp
│   │   │   │   ├── cppdbg.hpp
│   │   │   │   ├── d3dexcept.hpp
│   │   │   │   ├── d3dflt.cpp
│   │   │   │   ├── d3dflt.h
│   │   │   │   ├── d3dutil.cpp
│   │   │   │   ├── d3dutil.h
│   │   │   │   ├── dirs
│   │   │   │   ├── hrstr.cpp
│   │   │   │   ├── icprof.inc
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── profile.inc
│   │   │   │   ├── sources.inc
│   │   │   │   ├── texdiff.h
│   │   │   │   └── texdiff.inc
│   │   │   ├── bldd3d.mk
│   │   │   ├── bldlink.inc
│   │   │   ├── dirs
│   │   │   ├── ntd3d.mk
│   │   │   └── win95d3d.mk
│   │   ├── dd/
│   │   │   ├── ddraw/
│   │   │   │   ├── blitlib/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── assert4d.cxx
│   │   │   │   │   ├── assert4d.h
│   │   │   │   │   ├── bitblt.cxx
│   │   │   │   │   ├── bitblt.h
│   │   │   │   │   ├── blt0101.cxx
│   │   │   │   │   ├── blt0101.hxx
│   │   │   │   │   ├── blt0108.hxx
│   │   │   │   │   ├── blt0124.hxx
│   │   │   │   │   ├── blt0801.hxx
│   │   │   │   │   ├── blt0808.cxx
│   │   │   │   │   ├── blt0808.hxx
│   │   │   │   │   ├── blt0824.hxx
│   │   │   │   │   ├── blt0824p.hxx
│   │   │   │   │   ├── blt08a24.hxx
│   │   │   │   │   ├── blt1616.cxx
│   │   │   │   │   ├── blt1616.hxx
│   │   │   │   │   ├── blt1624.hxx
│   │   │   │   │   ├── blt1624p.hxx
│   │   │   │   │   ├── blt2401.hxx
│   │   │   │   │   ├── blt2408.hxx
│   │   │   │   │   ├── blt2424.cxx
│   │   │   │   │   ├── blt2424.hxx
│   │   │   │   │   ├── blt2424p.hxx
│   │   │   │   │   ├── blt24a24.hxx
│   │   │   │   │   ├── blt24p01.hxx
│   │   │   │   │   ├── blt24p08.hxx
│   │   │   │   │   ├── blt8a24p.hxx
│   │   │   │   │   ├── bltos.h
│   │   │   │   │   ├── bt24a24p.hxx
│   │   │   │   │   ├── bt24p24p.cxx
│   │   │   │   │   ├── bt24p24p.hxx
│   │   │   │   │   ├── dibfx.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── gfxtypes.h
│   │   │   │   │   ├── ntblt.h
│   │   │   │   │   ├── precomp.hxx
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   └── util4d.h
│   │   │   │   ├── ddhelp/
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   ├── list.asm
│   │   │   │   │   │   │   └── sources
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── _dpf.c
│   │   │   │   │   ├── _memallo.c
│   │   │   │   │   ├── ddhelp.c
│   │   │   │   │   ├── ddhelp.def
│   │   │   │   │   ├── ddhelp.h
│   │   │   │   │   ├── ddhelp.rc
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dpf.c
│   │   │   │   │   ├── killhelp.c
│   │   │   │   │   ├── killhelp.def
│   │   │   │   │   ├── pch.c
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   └── winproc.c
│   │   │   │   ├── ddraw/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── ddraw_nt.def
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── ddraw.def
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── ddraw.rc
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── sources.inc
│   │   │   │   ├── ddraw16/
│   │   │   │   │   ├── 16to32.inc
│   │   │   │   │   ├── build.mk
│   │   │   │   │   ├── dci.c
│   │   │   │   │   ├── ddhal.c
│   │   │   │   │   ├── ddraw16.c
│   │   │   │   │   ├── ddraw16.def
│   │   │   │   │   ├── ddraw16.h
│   │   │   │   │   ├── ddraw16.rc
│   │   │   │   │   ├── default.mk
│   │   │   │   │   ├── dibpatch.c
│   │   │   │   │   ├── dynares.c
│   │   │   │   │   ├── edid.h
│   │   │   │   │   ├── gdihelp.c
│   │   │   │   │   ├── gdihelp.h
│   │   │   │   │   ├── libinit.asm
│   │   │   │   │   ├── libmain.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── memalloc.c
│   │   │   │   │   ├── modenot.c
│   │   │   │   │   ├── modex.c
│   │   │   │   │   ├── modex.h
│   │   │   │   │   ├── moninfo.c
│   │   │   │   │   ├── mvgaxx.asm
│   │   │   │   │   ├── mvgaxx.h
│   │   │   │   │   ├── mvgaxx.inc
│   │   │   │   │   ├── proj.mk
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── vfd.asm
│   │   │   │   │   ├── w32event.asm
│   │   │   │   │   └── winwatch.c
│   │   │   │   ├── dxapi/
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── dxapi.def
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dxapi.rc
│   │   │   │   │   ├── dxmapper.h
│   │   │   │   │   ├── vxd.c
│   │   │   │   │   └── wdm.c
│   │   │   │   ├── inc/
│   │   │   │   │   ├── dbgtopic.h
│   │   │   │   │   ├── ddd3dapi.h
│   │   │   │   │   └── ids.h
│   │   │   │   ├── main/
│   │   │   │   │   ├── daytona/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── win9x/
│   │   │   │   │   │   ├── i386/
│   │   │   │   │   │   │   ├── 16to32.inc
│   │   │   │   │   │   │   ├── sources
│   │   │   │   │   │   │   └── thk.inc
│   │   │   │   │   │   ├── 16to32.thk
│   │   │   │   │   │   ├── 32to16.thk
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── thktypes.h
│   │   │   │   │   │   └── types.h
│   │   │   │   │   ├── _dpf.c
│   │   │   │   │   ├── _memallo.c
│   │   │   │   │   ├── _w95help.c
│   │   │   │   │   ├── alphablt.c
│   │   │   │   │   ├── apphack.c
│   │   │   │   │   ├── apphack.h
│   │   │   │   │   ├── classfac.c
│   │   │   │   │   ├── cliprgn.c
│   │   │   │   │   ├── ddagp.c
│   │   │   │   │   ├── ddagp9x.c
│   │   │   │   │   ├── ddagpnt.c
│   │   │   │   │   ├── ddalias.c
│   │   │   │   │   ├── ddcallbk.c
│   │   │   │   │   ├── ddclip.c
│   │   │   │   │   ├── ddcolor.c
│   │   │   │   │   ├── ddcreate.c
│   │   │   │   │   ├── ddcsurf.c
│   │   │   │   │   ├── dddefwp.c
│   │   │   │   │   ├── ddesurf.c
│   │   │   │   │   ├── ddfake.c
│   │   │   │   │   ├── ddgamma.c
│   │   │   │   │   ├── ddgdi32.c
│   │   │   │   │   ├── ddheap.c
│   │   │   │   │   ├── ddheapl.c
│   │   │   │   │   ├── ddheapr.c
│   │   │   │   │   ├── ddithunk.h
│   │   │   │   │   ├── ddiunk.c
│   │   │   │   │   ├── ddkernel.c
│   │   │   │   │   ├── ddkernel.h
│   │   │   │   │   ├── ddkmapip.h
│   │   │   │   │   ├── ddkmmini.h
│   │   │   │   │   ├── ddmc.c
│   │   │   │   │   ├── ddmcp.h
│   │   │   │   │   ├── ddmode.c
│   │   │   │   │   ├── ddmodent.c
│   │   │   │   │   ├── ddoptsur.c
│   │   │   │   │   ├── ddpal.c
│   │   │   │   │   ├── ddraw.c
│   │   │   │   │   ├── ddrawpr.h
│   │   │   │   │   ├── ddrefrsh.c
│   │   │   │   │   ├── ddrestor.c
│   │   │   │   │   ├── ddsacc.c
│   │   │   │   │   ├── ddsatch.c
│   │   │   │   │   ├── ddsblt.c
│   │   │   │   │   ├── ddsblto.c
│   │   │   │   │   ├── ddsckey.c
│   │   │   │   │   ├── ddsiunk.c
│   │   │   │   │   ├── ddsover.c
│   │   │   │   │   ├── ddsprite.c
│   │   │   │   │   ├── ddsstrm.c
│   │   │   │   │   ├── ddstream.cpp
│   │   │   │   │   ├── ddsurf.c
│   │   │   │   │   ├── ddvp.c
│   │   │   │   │   ├── decoder.cpp
│   │   │   │   │   ├── decoder.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   ├── dllmain.c
│   │   │   │   │   ├── dmemmgr.h
│   │   │   │   │   ├── drvinfo.c
│   │   │   │   │   ├── dvpp.h
│   │   │   │   │   ├── dx8priv.h
│   │   │   │   │   ├── edid.h
│   │   │   │   │   ├── factory.c
│   │   │   │   │   ├── getri.c
│   │   │   │   │   ├── init.cpp
│   │   │   │   │   ├── misc.c
│   │   │   │   │   ├── mmdd.c
│   │   │   │   │   ├── mmdd.h
│   │   │   │   │   ├── private.c
│   │   │   │   │   ├── sources.inc
│   │   │   │   │   ├── swddi.c
│   │   │   │   │   ├── w95csect.c
│   │   │   │   │   ├── w95dci.c
│   │   │   │   │   ├── w95hack.c
│   │   │   │   │   ├── w95hal.c
│   │   │   │   │   └── w95priv.c
│   │   │   │   ├── daytona.inc
│   │   │   │   ├── ddraw.inc
│   │   │   │   ├── ddraw.reg
│   │   │   │   ├── dirs
│   │   │   │   ├── makefil0
│   │   │   │   └── win9x.inc
│   │   │   └── dirs
│   │   ├── ddk/
│   │   │   ├── help/
│   │   │   │   ├── d3d8funcspec81.doc
│   │   │   │   ├── dxddk.chi
│   │   │   │   └── dxddk.chm
│   │   │   ├── setup/
│   │   │   │   ├── dx8ddk.wsi
│   │   │   │   └── readme.txt
│   │   │   ├── spec/
│   │   │   │   └── directx 8 graphics ddi specification.doc
│   │   │   ├── bldntddk.bat
│   │   │   ├── cpntbin.bat
│   │   │   ├── cpntddk.bat
│   │   │   ├── ddkrazzle.cmd
│   │   │   ├── dxntddk.bat
│   │   │   ├── hsplit.exe
│   │   │   └── ntsetup.bat
│   │   ├── docs/
│   │   │   ├── d3d8infrastructure.doc
│   │   │   └── d3d8rendering.doc
│   │   ├── inc/
│   │   │   ├── ddagp.h
│   │   │   ├── ddheap.h
│   │   │   ├── ddreg.h
│   │   │   └── dwininfo.h
│   │   ├── misc/
│   │   │   ├── bchecker/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dpf.c
│   │   │   ├── dpf.h
│   │   │   ├── dpfa.c
│   │   │   ├── dxvalid.h
│   │   │   ├── lists.h
│   │   │   ├── logger.h
│   │   │   ├── makefile
│   │   │   ├── memalloc.c
│   │   │   ├── memalloc.h
│   │   │   ├── newdpf.c
│   │   │   ├── newdpf.h
│   │   │   ├── sources
│   │   │   ├── w95help.c
│   │   │   └── w95help.h
│   │   ├── ref8/
│   │   │   ├── common/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── debugmon.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── dxtn.cpp
│   │   │   │   ├── maplegcy.cpp
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── pixref.cpp
│   │   │   │   ├── rddmon.cpp
│   │   │   │   ├── rdsurf.cpp
│   │   │   │   ├── rdutil.cpp
│   │   │   │   ├── refdev.cpp
│   │   │   │   ├── refdevi.cpp
│   │   │   │   ├── rtarget.cpp
│   │   │   │   ├── sources.ddk
│   │   │   │   └── sources.inc
│   │   │   ├── ddk/
│   │   │   │   ├── makentddkref.bat
│   │   │   │   ├── mk9xddk.bat
│   │   │   │   └── mkwin9x
│   │   │   ├── drv/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── dprim2.cpp
│   │   │   │   ├── drawprim.cpp
│   │   │   │   ├── init.c
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── primfns.cpp
│   │   │   │   ├── refif.cpp
│   │   │   │   ├── refif.hpp
│   │   │   │   ├── refprov.hpp
│   │   │   │   ├── rralloc.cpp
│   │   │   │   ├── sources.ddk
│   │   │   │   ├── sources.inc
│   │   │   │   └── surfman.cpp
│   │   │   ├── hop/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── bezier.cpp
│   │   │   │   ├── bezier.hpp
│   │   │   │   ├── bspline.cpp
│   │   │   │   ├── bspline.hpp
│   │   │   │   ├── catrom.cpp
│   │   │   │   ├── catrom.hpp
│   │   │   │   ├── dirs
│   │   │   │   ├── drawgrid.cpp
│   │   │   │   ├── npatch.cpp
│   │   │   │   ├── npatch.hpp
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── sources.ddk
│   │   │   │   └── sources.inc
│   │   │   ├── inc/
│   │   │   │   ├── pshader.h
│   │   │   │   ├── rdcomm.hpp
│   │   │   │   ├── rddmon.hpp
│   │   │   │   ├── refdev.hpp
│   │   │   │   ├── refrast.hpp
│   │   │   │   ├── reftnl.hpp
│   │   │   │   ├── templarr.hpp
│   │   │   │   ├── vshader.h
│   │   │   │   └── vstream.h
│   │   │   ├── link/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── d3dref8.def
│   │   │   │   ├── d3dref8.rc
│   │   │   │   ├── dirs
│   │   │   │   ├── sources.ddk
│   │   │   │   └── sources.inc
│   │   │   ├── rast/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── ctexfilt.cpp
│   │   │   │   ├── dirs
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── pixproc.cpp
│   │   │   │   ├── psexec.cpp
│   │   │   │   ├── pshader.cpp
│   │   │   │   ├── psutil.cpp
│   │   │   │   ├── rastattr.cpp
│   │   │   │   ├── rastedge.cpp
│   │   │   │   ├── rastprim.cpp
│   │   │   │   ├── refrast.cpp
│   │   │   │   ├── refrasti.hpp
│   │   │   │   ├── scancnv.cpp
│   │   │   │   ├── setup.cpp
│   │   │   │   ├── sources.ddk
│   │   │   │   ├── sources.inc
│   │   │   │   ├── texfilt.cpp
│   │   │   │   └── texstage.cpp
│   │   │   ├── tnl/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── win9x/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── clip.h
│   │   │   │   ├── clipping.cpp
│   │   │   │   ├── clipping.hpp
│   │   │   │   ├── dirs
│   │   │   │   ├── lighting.cpp
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── procprim.cpp
│   │   │   │   ├── reftnl.cpp
│   │   │   │   ├── sources.ddk
│   │   │   │   ├── sources.inc
│   │   │   │   ├── vshader.cpp
│   │   │   │   ├── vstream.cpp
│   │   │   │   └── xform.cpp
│   │   │   ├── ddkref.mk
│   │   │   ├── dirs
│   │   │   ├── ntref.mk
│   │   │   ├── ref.mk
│   │   │   └── win9xref.mk
│   │   ├── swrast/
│   │   │   ├── inc/
│   │   │   │   ├── allocator.h
│   │   │   │   ├── block.h
│   │   │   │   ├── ctrtest.h
│   │   │   │   ├── dx8sddifw readme.txt
│   │   │   │   ├── dx8sddifw.h
│   │   │   │   ├── hash_map.h
│   │   │   │   ├── hash_table.h
│   │   │   │   ├── list.h
│   │   │   │   ├── map.h
│   │   │   │   ├── set.h
│   │   │   │   └── tree.h
│   │   │   ├── rgb/
│   │   │   │   ├── bin/
│   │   │   │   │   └── x86/
│   │   │   │   │       └── m4.exe
│   │   │   │   ├── cspan/
│   │   │   │   │   ├── catest.mcp
│   │   │   │   │   ├── catest_mh.mh
│   │   │   │   │   ├── cbeadtbl.mcp
│   │   │   │   │   ├── cbldfncs.cpp
│   │   │   │   │   ├── cbldfncs.h
│   │   │   │   │   ├── cbufread.cpp
│   │   │   │   │   ├── cbufread.h
│   │   │   │   │   ├── cbufwrt.cpp
│   │   │   │   │   ├── cbufwrt.h
│   │   │   │   │   ├── cclrbld.mcp
│   │   │   │   │   ├── cclrgen.mcp
│   │   │   │   │   ├── ccrbd_mh.mh
│   │   │   │   │   ├── ccrgn_mh.mh
│   │   │   │   │   ├── cloop.h
│   │   │   │   │   ├── cloop.mcp
│   │   │   │   │   ├── cspnpars.cpp
│   │   │   │   │   ├── cspnpars.h
│   │   │   │   │   ├── cspnutil.cpp
│   │   │   │   │   ├── cspnutil.h
│   │   │   │   │   ├── ctest.mcp
│   │   │   │   │   ├── ctest_mh.mh
│   │   │   │   │   ├── ctexaddr.mh
│   │   │   │   │   ├── ctexfilt.cpp
│   │   │   │   │   ├── ctexfilt.h
│   │   │   │   │   ├── ctexread.mcp
│   │   │   │   │   ├── ctstf_mh.mh
│   │   │   │   │   ├── ctstfail.mcp
│   │   │   │   │   ├── ctx1a_mh.mh
│   │   │   │   │   ├── ctx1addr.mcp
│   │   │   │   │   ├── ctx2a_mh.mh
│   │   │   │   │   ├── ctx2addr.mcp
│   │   │   │   │   ├── ctxa_mh.mh
│   │   │   │   │   ├── ctxaddr.mcp
│   │   │   │   │   ├── ctxbd_mh.mh
│   │   │   │   │   ├── ctxblend.mcp
│   │   │   │   │   ├── ctxrd_mh.mh
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dll/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rgbrast.rc
│   │   │   │   │   ├── rgbrast.src
│   │   │   │   │   └── sources
│   │   │   │   ├── lib/
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── main/
│   │   │   │   │   ├── assert.cpp
│   │   │   │   │   ├── context.cpp
│   │   │   │   │   ├── d3dflt.cpp
│   │   │   │   │   ├── driver.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── surfaces.cpp
│   │   │   │   ├── mlspan/
│   │   │   │   │   ├── cmlrast.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── nothing.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── mmxemul/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mmxemul.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── mmxspan/
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── atest.mas
│   │   │   │   │   ├── atest_mh.mh
│   │   │   │   │   ├── beadtbl.mcp
│   │   │   │   │   ├── bldfuncs.h
│   │   │   │   │   ├── bldfuncs.mas
│   │   │   │   │   ├── bufread.h
│   │   │   │   │   ├── bufread.mas
│   │   │   │   │   ├── bufwrite.h
│   │   │   │   │   ├── bufwrite.mas
│   │   │   │   │   ├── bufwrite.mh
│   │   │   │   │   ├── clrbd_mh.mh
│   │   │   │   │   ├── clrgn_mh.mh
│   │   │   │   │   ├── colorbld.mas
│   │   │   │   │   ├── colorgen.mas
│   │   │   │   │   ├── colorgen.mh
│   │   │   │   │   ├── cvars.mh
│   │   │   │   │   ├── i386src.inc
│   │   │   │   │   ├── iammx.inc
│   │   │   │   │   ├── loop.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── ml1.mas
│   │   │   │   │   ├── ml10.mas
│   │   │   │   │   ├── ml11.mas
│   │   │   │   │   ├── ml12.mas
│   │   │   │   │   ├── ml13.mas
│   │   │   │   │   ├── ml14.mas
│   │   │   │   │   ├── ml15.mas
│   │   │   │   │   ├── ml16.mas
│   │   │   │   │   ├── ml17.mas
│   │   │   │   │   ├── ml18.mas
│   │   │   │   │   ├── ml19.mas
│   │   │   │   │   ├── ml2.mas
│   │   │   │   │   ├── ml20.mas
│   │   │   │   │   ├── ml21.mas
│   │   │   │   │   ├── ml22.mas
│   │   │   │   │   ├── ml23.mas
│   │   │   │   │   ├── ml24.mas
│   │   │   │   │   ├── ml25.mas
│   │   │   │   │   ├── ml26.mas
│   │   │   │   │   ├── ml27.mas
│   │   │   │   │   ├── ml28.mas
│   │   │   │   │   ├── ml3.mas
│   │   │   │   │   ├── ml4.mas
│   │   │   │   │   ├── ml5.mas
│   │   │   │   │   ├── ml6.mas
│   │   │   │   │   ├── ml7.mas
│   │   │   │   │   ├── ml8.mas
│   │   │   │   │   ├── ml9.mas
│   │   │   │   │   ├── monolith.txt
│   │   │   │   │   ├── nommxsrc.inc
│   │   │   │   │   ├── offs_acp.acp
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spanpars.h
│   │   │   │   │   ├── spanpars.mas
│   │   │   │   │   ├── spanutil.cpp
│   │   │   │   │   ├── spanutil.h
│   │   │   │   │   ├── stp_base.h
│   │   │   │   │   ├── test.mas
│   │   │   │   │   ├── test.mh
│   │   │   │   │   ├── test_mh.mh
│   │   │   │   │   ├── tex1a_mh.mh
│   │   │   │   │   ├── tex1addr.mas
│   │   │   │   │   ├── tex1addr.mh
│   │   │   │   │   ├── tex2a_mh.mh
│   │   │   │   │   ├── tex2addr.mas
│   │   │   │   │   ├── texa_mh.mh
│   │   │   │   │   ├── texaddr.mas
│   │   │   │   │   ├── texaddra.mh
│   │   │   │   │   ├── texbd_mh.mh
│   │   │   │   │   ├── texblend.mas
│   │   │   │   │   ├── texblend.mh
│   │   │   │   │   ├── texrd_mh.mh
│   │   │   │   │   ├── texread.mas
│   │   │   │   │   ├── texread.mh
│   │   │   │   │   ├── tstf_mh.mh
│   │   │   │   │   ├── tstfail.mas
│   │   │   │   │   └── tstfail.mh
│   │   │   │   ├── pch/
│   │   │   │   │   ├── bead.mh
│   │   │   │   │   ├── context.h
│   │   │   │   │   ├── d3dflt.h
│   │   │   │   │   ├── driver.h
│   │   │   │   │   ├── dxshad.h
│   │   │   │   │   ├── icprof.inc
│   │   │   │   │   ├── m4hdr.mh
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mlrfns.h
│   │   │   │   │   ├── mlspan.h
│   │   │   │   │   ├── mmxemul.h
│   │   │   │   │   ├── profile.inc
│   │   │   │   │   ├── rast.h
│   │   │   │   │   ├── rgb_pch.h
│   │   │   │   │   ├── rgb_pch_cpp.cpp
│   │   │   │   │   ├── setup.hpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── span.h
│   │   │   │   │   ├── stp_base.h
│   │   │   │   │   ├── surfaces.h
│   │   │   │   │   └── texdiff.inc
│   │   │   │   ├── setup/
│   │   │   │   │   ├── amd64/
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── i386/
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── ia64/
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── attrs.cpp
│   │   │   │   │   ├── attrs_mh.mh
│   │   │   │   │   ├── attrscpp.mcp
│   │   │   │   │   ├── attrsx86.mas
│   │   │   │   │   ├── attrsx86.mh
│   │   │   │   │   ├── buffer.cpp
│   │   │   │   │   ├── cppsrc.inc
│   │   │   │   │   ├── d3dutil.cpp
│   │   │   │   │   ├── d3dutil.h
│   │   │   │   │   ├── default.sup
│   │   │   │   │   ├── i386src.inc
│   │   │   │   │   ├── line.cpp
│   │   │   │   │   ├── lstp.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── offs_acp.acp
│   │   │   │   │   ├── point.cpp
│   │   │   │   │   ├── primproc.cpp
│   │   │   │   │   ├── rsdbg.cpp
│   │   │   │   │   ├── rsdbg.hpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── tri.cpp
│   │   │   │   │   ├── tstp.cpp
│   │   │   │   │   ├── tstp_mh.mh
│   │   │   │   │   ├── tstpcpp.mcp
│   │   │   │   │   ├── tstpx86.mas
│   │   │   │   │   ├── walk.cpp
│   │   │   │   │   ├── walk_mh.mh
│   │   │   │   │   ├── walkcpp.cpp
│   │   │   │   │   └── walkx86.mas
│   │   │   │   ├── spaninit/
│   │   │   │   │   ├── bdstr_mh.mh
│   │   │   │   │   ├── beadstr.mcp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── rastcap.h
│   │   │   │   │   ├── rastcoll.cpp
│   │   │   │   │   ├── rastcoll.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── spaninit.mcp
│   │   │   │   │   ├── spindbg.cpp
│   │   │   │   │   └── spindbg.hpp
│   │   │   │   ├── dirs
│   │   │   │   ├── readme.txt
│   │   │   │   ├── rgb.inc
│   │   │   │   └── rgbrule.mk
│   │   │   ├── sample/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   ├── main.cpp
│   │   │   │   ├── pch.h
│   │   │   │   ├── samplesw.cpp
│   │   │   │   ├── samplesw.h
│   │   │   │   ├── samplesw.src
│   │   │   │   └── sources.inc
│   │   │   ├── dirs
│   │   │   └── swrast.inc
│   │   ├── tools/
│   │   │   └── x86/
│   │   │       ├── h2inc.exe
│   │   │       ├── m4.exe
│   │   │       └── nvsd.exe
│   │   ├── dirs
│   │   └── readme.txt
│   ├── dxvb/
│   │   ├── dx7vb/
│   │   │   ├── daytona/
│   │   │   │   ├── direct.def
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── dinput.h
│   │   │   │   ├── dmdls.h
│   │   │   │   ├── dmerror.h
│   │   │   │   ├── dmksctrl.h
│   │   │   │   ├── dmusbuff.h
│   │   │   │   ├── dmusicc.h
│   │   │   │   ├── dmusicf.h
│   │   │   │   ├── dmusici.h
│   │   │   │   ├── dsound.h
│   │   │   │   └── readme.txt
│   │   │   ├── win9x/
│   │   │   │   ├── direct.def
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── choosecolorobj.h
│   │   │   ├── d3d7obj.cpp
│   │   │   ├── d3d7obj.h
│   │   │   ├── d3ddevice7obj.cpp
│   │   │   ├── d3ddevice7obj.h
│   │   │   ├── d3denumdevices7obj.cpp
│   │   │   ├── d3denumdevices7obj.h
│   │   │   ├── d3denumpixelformats7obj.cpp
│   │   │   ├── d3denumpixelformats7obj.h
│   │   │   ├── d3denumpixelformatsobj.cpp
│   │   │   ├── d3denumpixelformatsobj.h
│   │   │   ├── d3drm3obj.cpp
│   │   │   ├── d3drm3obj.h
│   │   │   ├── d3drmanimation2obj.cpp
│   │   │   ├── d3drmanimation2obj.h
│   │   │   ├── d3drmanimationarrayobj.cpp
│   │   │   ├── d3drmanimationarrayobj.h
│   │   │   ├── d3drmanimationset2obj.cpp
│   │   │   ├── d3drmanimationset2obj.h
│   │   │   ├── d3drmarrayobj.cpp
│   │   │   ├── d3drmarrayobj.h
│   │   │   ├── d3drmclippedvisualobj.cpp
│   │   │   ├── d3drmclippedvisualobj.h
│   │   │   ├── d3drmclippervisualobj.h
│   │   │   ├── d3drmdevice3obj.cpp
│   │   │   ├── d3drmdevice3obj.h
│   │   │   ├── d3drmdevicearrayobj.cpp
│   │   │   ├── d3drmdevicearrayobj.h
│   │   │   ├── d3drmface2obj.cpp
│   │   │   ├── d3drmface2obj.h
│   │   │   ├── d3drmfacearrayobj.cpp
│   │   │   ├── d3drmfacearrayobj.h
│   │   │   ├── d3drmframe3obj.cpp
│   │   │   ├── d3drmframe3obj.h
│   │   │   ├── d3drmframearrayobj.cpp
│   │   │   ├── d3drmframearrayobj.h
│   │   │   ├── d3drmframeinterobj.cpp
│   │   │   ├── d3drmframeinterobj.h
│   │   │   ├── d3drmlightarrayobj.cpp
│   │   │   ├── d3drmlightarrayobj.h
│   │   │   ├── d3drmlightinterobj.cpp
│   │   │   ├── d3drmlightinterobj.h
│   │   │   ├── d3drmlightobj.cpp
│   │   │   ├── d3drmlightobj.h
│   │   │   ├── d3drmmaterial2obj.cpp
│   │   │   ├── d3drmmaterial2obj.h
│   │   │   ├── d3drmmaterialinterobj.cpp
│   │   │   ├── d3drmmaterialinterobj.h
│   │   │   ├── d3drmmeshbuilder3obj.cpp
│   │   │   ├── d3drmmeshbuilder3obj.h
│   │   │   ├── d3drmmeshinterobj.cpp
│   │   │   ├── d3drmmeshinterobj.h
│   │   │   ├── d3drmmeshobj.cpp
│   │   │   ├── d3drmmeshobj.h
│   │   │   ├── d3drmobjectarrayobj.cpp
│   │   │   ├── d3drmobjectarrayobj.h
│   │   │   ├── d3drmobjectobj.h
│   │   │   ├── d3drmpick2arrayobj.h
│   │   │   ├── d3drmpicked2arrayobj.cpp
│   │   │   ├── d3drmpickedarrayobj.cpp
│   │   │   ├── d3drmpickedarrayobj.h
│   │   │   ├── d3drmprogressivemeshobj.cpp
│   │   │   ├── d3drmprogressivemeshobj.h
│   │   │   ├── d3drmshadow2obj.cpp
│   │   │   ├── d3drmshadow2obj.h
│   │   │   ├── d3drmtexture3obj.cpp
│   │   │   ├── d3drmtexture3obj.h
│   │   │   ├── d3drmtextureinterobj.cpp
│   │   │   ├── d3drmtextureinterobj.h
│   │   │   ├── d3drmuservisualobj.cpp
│   │   │   ├── d3drmuservisualobj.h
│   │   │   ├── d3drmviewport2obj.cpp
│   │   │   ├── d3drmviewport2obj.h
│   │   │   ├── d3drmviewportarrayobj.cpp
│   │   │   ├── d3drmviewportarrayobj.h
│   │   │   ├── d3drmviewportinterobj.cpp
│   │   │   ├── d3drmviewportinterobj.h
│   │   │   ├── d3drmvisualarrayobj.cpp
│   │   │   ├── d3drmvisualarrayobj.h
│   │   │   ├── d3drmvisualobj.h
│   │   │   ├── d3drmwrapobj.cpp
│   │   │   ├── d3drmwrapobj.h
│   │   │   ├── d3dvertexbuffer7obj.cpp
│   │   │   ├── d3dvertexbuffer7obj.h
│   │   │   ├── ddclipperobj.cpp
│   │   │   ├── ddclipperobj.h
│   │   │   ├── ddcolorcontrol.h
│   │   │   ├── ddcolorcontrolobj.cpp
│   │   │   ├── ddcolorcontrolobj.h
│   │   │   ├── ddenum.cpp
│   │   │   ├── ddenumexobj.cpp
│   │   │   ├── ddenumexobj.h
│   │   │   ├── ddenummodes2obj.cpp
│   │   │   ├── ddenummodes2obj.h
│   │   │   ├── ddenummodesobj.cpp
│   │   │   ├── ddenummodesobj.h
│   │   │   ├── ddenumobj.asp
│   │   │   ├── ddenumobj.cpp
│   │   │   ├── ddenumobj.h
│   │   │   ├── ddenumobj.j
│   │   │   ├── ddenumplayersobj.cpp
│   │   │   ├── ddenumsurfaces7obj.cpp
│   │   │   ├── ddenumsurfaces7obj.h
│   │   │   ├── ddenumsurfacesobj.cpp
│   │   │   ├── ddenumsurfacesobj.h
│   │   │   ├── ddgammacontrolobj.cpp
│   │   │   ├── ddgammacontrolobj.h
│   │   │   ├── ddidentifierobj.cpp
│   │   │   ├── ddidentifierobj.h
│   │   │   ├── ddpaletteobj.cpp
│   │   │   ├── ddpaletteobj.h
│   │   │   ├── ddraw4obj.cpp
│   │   │   ├── ddraw4obj.h
│   │   │   ├── ddraw7obj.cpp
│   │   │   ├── ddraw7obj.h
│   │   │   ├── ddsurface4obj.cpp
│   │   │   ├── ddsurface4obj.h
│   │   │   ├── ddsurface7obj.cpp
│   │   │   ├── ddsurface7obj.h
│   │   │   ├── ddsurfacedescobj.h
│   │   │   ├── didevinstobj.cpp
│   │   │   ├── didevinstobj.h
│   │   │   ├── didevobjinstobj.cpp
│   │   │   ├── didevobjinstobj.h
│   │   │   ├── dienumdeviceobjectsobj.cpp
│   │   │   ├── dienumdeviceobjectsobj.h
│   │   │   ├── dienumdevicesobj.cpp
│   │   │   ├── dienumdevicesobj.h
│   │   │   ├── dienumeffectsobj.cpp
│   │   │   ├── dienumeffectsobj.h
│   │   │   ├── dinput1obj.cpp
│   │   │   ├── dinput1obj.h
│   │   │   ├── dinputdeviceobj.cpp
│   │   │   ├── dinputdeviceobj.h
│   │   │   ├── dinputeffectobj.cpp
│   │   │   ├── dinputeffectobj.h
│   │   │   ├── direct.cpp
│   │   │   ├── direct.dsp
│   │   │   ├── direct.idl
│   │   │   ├── directinput.cpp
│   │   │   ├── directinput.h
│   │   │   ├── directvb.idl
│   │   │   ├── directvbconst.idl
│   │   │   ├── directvbstruct.idl
│   │   │   ├── directxconst.idl
│   │   │   ├── directxhelp.h
│   │   │   ├── directxstruct.idl
│   │   │   ├── dirs
│   │   │   ├── dmbandobj.cpp
│   │   │   ├── dmbandobj.h
│   │   │   ├── dmchordmapobj.cpp
│   │   │   ├── dmchordmapobj.h
│   │   │   ├── dmcollectionobj.cpp
│   │   │   ├── dmcollectionobj.h
│   │   │   ├── dmcomposerobj.cpp
│   │   │   ├── dmcomposerobj.h
│   │   │   ├── dmloaderobj.cpp
│   │   │   ├── dmloaderobj.h
│   │   │   ├── dmperformanceobj.cpp
│   │   │   ├── dmperformanceobj.h
│   │   │   ├── dms.h
│   │   │   ├── dmsegmentobj.cpp
│   │   │   ├── dmsegmentobj.h
│   │   │   ├── dmsegmentstateobj.cpp
│   │   │   ├── dmsegmentstateobj.h
│   │   │   ├── dmstyleobj.cpp
│   │   │   ├── dmstyleobj.h
│   │   │   ├── dpaddressobj.cpp
│   │   │   ├── dpaddressobj.h
│   │   │   ├── dpenumaddressobj.h
│   │   │   ├── dpenumaddresstypesobj.cpp
│   │   │   ├── dpenumaddresstypesobj.h
│   │   │   ├── dpenumconnectionsobj.cpp
│   │   │   ├── dpenumconnectionsobj.h
│   │   │   ├── dpenumlocalapplications.h
│   │   │   ├── dpenumlocalapplicationsobj.cpp
│   │   │   ├── dpenumlocalapplicationsobj.h
│   │   │   ├── dpenumobj.cpp
│   │   │   ├── dpenumobj.h
│   │   │   ├── dpenumplayersobj.cpp
│   │   │   ├── dpenumplayersobj.h
│   │   │   ├── dpenumsessionsobj.cpp
│   │   │   ├── dpenumsessionsobj.h
│   │   │   ├── dpladdressobj.h
│   │   │   ├── dplay4obj.cpp
│   │   │   ├── dplay4obj.h
│   │   │   ├── dplaylobby3obj.cpp
│   │   │   ├── dplaylobby3obj.h
│   │   │   ├── dplconnection.h
│   │   │   ├── dplconnectionobj.cpp
│   │   │   ├── dplconnectionobj.h
│   │   │   ├── dpmsgobj.cpp
│   │   │   ├── dpmsgobj.h
│   │   │   ├── dpsessdataobj.cpp
│   │   │   ├── dpsessdataobj.h
│   │   │   ├── dpsessiondescobj.cpp
│   │   │   ├── dpsessiondescobj.h
│   │   │   ├── dsenumobj.cpp
│   │   │   ├── dsenumobj.h
│   │   │   ├── dsound3dbuffer.cpp
│   │   │   ├── dsound3dbuffer.h
│   │   │   ├── dsound3dlistener.cpp
│   │   │   ├── dsound3dlistener.h
│   │   │   ├── dsoundbufferobj.cpp
│   │   │   ├── dsoundbufferobj.h
│   │   │   ├── dsoundcapturebufferobj.cpp
│   │   │   ├── dsoundcapturebufferobj.h
│   │   │   ├── dsoundcaptureobj.cpp
│   │   │   ├── dsoundcaptureobj.h
│   │   │   ├── dsoundobj.cpp
│   │   │   ├── dsoundobj.h
│   │   │   ├── dxglob7obj.cpp
│   │   │   ├── dxglob7obj.h
│   │   │   ├── dxvb.rc
│   │   │   ├── frmsave.cpp
│   │   │   ├── frmsave.h
│   │   │   ├── guids.cpp
│   │   │   ├── guids.h
│   │   │   ├── makefile.inc
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   └── wave.cpp
│   │   ├── dx8vb/
│   │   │   ├── daytona/
│   │   │   │   ├── direct.def
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── win9x/
│   │   │   │   ├── direct.def
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── choosecolorobj.h
│   │   │   ├── common.idl
│   │   │   ├── d3d7obj.cpp
│   │   │   ├── d3d7obj.h
│   │   │   ├── d3ddevice3obj.cpp
│   │   │   ├── d3ddevice3obj.h
│   │   │   ├── d3ddevice7obj.cpp
│   │   │   ├── d3ddevice7obj.h
│   │   │   ├── d3denumdevices7obj.cpp
│   │   │   ├── d3denumdevices7obj.h
│   │   │   ├── d3denumpixelformats7obj.cpp
│   │   │   ├── d3denumpixelformats7obj.h
│   │   │   ├── d3denumpixelformatsobj.cpp
│   │   │   ├── d3denumpixelformatsobj.h
│   │   │   ├── d3dhelp.idl
│   │   │   ├── d3di.idl
│   │   │   ├── d3dvertexbuffer7obj.cpp
│   │   │   ├── d3dvertexbuffer7obj.h
│   │   │   ├── d3dx8obj.cpp
│   │   │   ├── d3dx8obj.h
│   │   │   ├── d3dxerr.h
│   │   │   ├── d3dxmath.cpp
│   │   │   ├── d3dxmath.idl
│   │   │   ├── d3dxmathvb.cpp
│   │   │   ├── d3dxmathvb.h
│   │   │   ├── d3dxmathvb.inl
│   │   │   ├── d3dxtexvb.cpp
│   │   │   ├── ddraw7obj.cpp
│   │   │   ├── didevinstobj.cpp
│   │   │   ├── didevinstobj.h
│   │   │   ├── didevobjinstobj.cpp
│   │   │   ├── didevobjinstobj.h
│   │   │   ├── dienumdeviceobjectsobj.cpp
│   │   │   ├── dienumdeviceobjectsobj.h
│   │   │   ├── dienumdevicesobj.cpp
│   │   │   ├── dienumdevicesobj.h
│   │   │   ├── dienumeffectsobj.cpp
│   │   │   ├── dienumeffectsobj.h
│   │   │   ├── dig.idl
│   │   │   ├── dii.idl
│   │   │   ├── dinput1obj.cpp
│   │   │   ├── dinput1obj.h
│   │   │   ├── dinputdeviceobj.cpp
│   │   │   ├── dinputdeviceobj.h
│   │   │   ├── dinputeffectobj.cpp
│   │   │   ├── dinputeffectobj.h
│   │   │   ├── direct.aps
│   │   │   ├── direct.cpp
│   │   │   ├── direct.def
│   │   │   ├── direct.dsp
│   │   │   ├── direct.dsw
│   │   │   ├── direct.idl
│   │   │   ├── direct.mak
│   │   │   ├── direct.plg
│   │   │   ├── direct.rc
│   │   │   ├── directinput.cpp
│   │   │   ├── directinput.h
│   │   │   ├── directvb.idl
│   │   │   ├── directxhelp.h
│   │   │   ├── dirs
│   │   │   ├── dmbandobj.cpp
│   │   │   ├── dmbandobj.h
│   │   │   ├── dmchordmapobj.cpp
│   │   │   ├── dmchordmapobj.h
│   │   │   ├── dmcollectionobj.cpp
│   │   │   ├── dmcollectionobj.h
│   │   │   ├── dmcomposerobj.cpp
│   │   │   ├── dmcomposerobj.h
│   │   │   ├── dmi.idl
│   │   │   ├── dmloaderobj.cpp
│   │   │   ├── dmloaderobj.h
│   │   │   ├── dmperformanceobj.cpp
│   │   │   ├── dmperformanceobj.h
│   │   │   ├── dms.h
│   │   │   ├── dmsegmentobj.cpp
│   │   │   ├── dmsegmentobj.h
│   │   │   ├── dmsegmentstateobj.cpp
│   │   │   ├── dmsegmentstateobj.h
│   │   │   ├── dmstyleobj.cpp
│   │   │   ├── dmstyleobj.h
│   │   │   ├── dmusaudiopathobj.cpp
│   │   │   ├── dmusaudiopathobj.h
│   │   │   ├── dmusbufferobj.cpp
│   │   │   ├── dmusbufferobj.h
│   │   │   ├── dmusobj.cpp
│   │   │   ├── dmusobj.h
│   │   │   ├── dmusportobj.cpp
│   │   │   ├── dmusportobj.h
│   │   │   ├── dmussongobj.cpp
│   │   │   ├── dmussongobj.h
│   │   │   ├── dmusvoiceobj.cpp
│   │   │   ├── dmusvoiceobj.h
│   │   │   ├── dpi.idl
│   │   │   ├── dplayaddressobj.cpp
│   │   │   ├── dplayaddressobj.h
│   │   │   ├── dplaybufhelp.cpp
│   │   │   ├── dplayclientobj.cpp
│   │   │   ├── dplayclientobj.h
│   │   │   ├── dplaylobbiedappobj.cpp
│   │   │   ├── dplaylobbiedappobj.h
│   │   │   ├── dplaylobbyclientobj.cpp
│   │   │   ├── dplaylobbyclientobj.h
│   │   │   ├── dplaypeerobj.cpp
│   │   │   ├── dplaypeerobj.h
│   │   │   ├── dplayserverobj.cpp
│   │   │   ├── dplayserverobj.h
│   │   │   ├── dplayvoiceclientobj.cpp
│   │   │   ├── dplayvoiceclientobj.h
│   │   │   ├── dplayvoiceserverobj.cpp
│   │   │   ├── dplayvoiceserverobj.h
│   │   │   ├── dplayvoicesetupobj.cpp
│   │   │   ├── dplayvoicesetupobj.h
│   │   │   ├── dsenumobj.cpp
│   │   │   ├── dsenumobj.h
│   │   │   ├── dsound3dbuffer.cpp
│   │   │   ├── dsound3dbuffer.h
│   │   │   ├── dsound3dlistener.cpp
│   │   │   ├── dsound3dlistener.h
│   │   │   ├── dsoundbufferobj.cpp
│   │   │   ├── dsoundbufferobj.h
│   │   │   ├── dsoundcapturebufferobj.cpp
│   │   │   ├── dsoundcapturebufferobj.h
│   │   │   ├── dsoundcaptureobj.cpp
│   │   │   ├── dsoundcaptureobj.h
│   │   │   ├── dsounddownloadedwaveobj.cpp
│   │   │   ├── dsounddownloadedwaveobj.h
│   │   │   ├── dsoundfxchorusobj.cpp
│   │   │   ├── dsoundfxchorusobj.h
│   │   │   ├── dsoundfxcompressorobj.cpp
│   │   │   ├── dsoundfxcompressorobj.h
│   │   │   ├── dsoundfxdistortionobj.cpp
│   │   │   ├── dsoundfxdistortionobj.h
│   │   │   ├── dsoundfxechoobj.cpp
│   │   │   ├── dsoundfxechoobj.h
│   │   │   ├── dsoundfxflangerobj.cpp
│   │   │   ├── dsoundfxflangerobj.h
│   │   │   ├── dsoundfxgargleobj.cpp
│   │   │   ├── dsoundfxgargleobj.h
│   │   │   ├── dsoundfxi3dl2reverbobj.cpp
│   │   │   ├── dsoundfxi3dl2reverbobj.h
│   │   │   ├── dsoundfxi3dl2sourceobj.cpp
│   │   │   ├── dsoundfxi3dl2sourceobj.h
│   │   │   ├── dsoundfxparameqobj.cpp
│   │   │   ├── dsoundfxparameqobj.h
│   │   │   ├── dsoundfxsendobj.cpp
│   │   │   ├── dsoundfxsendobj.h
│   │   │   ├── dsoundfxwavesreverbobj.cpp
│   │   │   ├── dsoundfxwavesreverbobj.h
│   │   │   ├── dsoundobj.cpp
│   │   │   ├── dsoundobj.h
│   │   │   ├── dsoundprimarybufferobj.cpp
│   │   │   ├── dsoundprimarybufferobj.h
│   │   │   ├── dsoundsinkobj.cpp
│   │   │   ├── dsoundsinkobj.h
│   │   │   ├── dsoundsourceobj.cpp
│   │   │   ├── dsoundsourceobj.h
│   │   │   ├── dsoundwaveobj.cpp
│   │   │   ├── dsoundwaveobj.h
│   │   │   ├── dxerr8.cpp
│   │   │   ├── dxerr8.h
│   │   │   ├── dxf.idl
│   │   │   ├── dxglob7obj.cpp
│   │   │   ├── dxglob7obj.h
│   │   │   ├── dxvb.rc
│   │   │   ├── filestrm.cpp
│   │   │   ├── filestrm.h
│   │   │   ├── frmsave.cpp
│   │   │   ├── frmsave.h
│   │   │   ├── guids.cpp
│   │   │   ├── guids.h
│   │   │   ├── makefile.inc
│   │   │   ├── pchmath.h
│   │   │   ├── referenceclockobj.cpp
│   │   │   ├── referenceclockobj.h
│   │   │   ├── resource.h
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── wave.cpp
│   │   │   ├── xfilebinaryobj.cpp
│   │   │   ├── xfilebinaryobj.h
│   │   │   ├── xfiledataobj.cpp
│   │   │   ├── xfiledataobj.h
│   │   │   ├── xfileenumobj.cpp
│   │   │   ├── xfileenumobj.h
│   │   │   ├── xfileobj.cpp
│   │   │   ├── xfileobj.h
│   │   │   ├── xfilereferenceobj.cpp
│   │   │   ├── xfilereferenceobj.h
│   │   │   ├── xfilesaveobj.cpp
│   │   │   └── xfilesaveobj.h
│   │   └── dirs
│   ├── gamectrl/
│   │   ├── client/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── res/
│   │   │   │   ├── chkempty.ico
│   │   │   │   ├── chkfull.ico
│   │   │   │   ├── default.ico
│   │   │   │   ├── dijoy.h
│   │   │   │   ├── dijoy.hlp
│   │   │   │   ├── dijoy.hpj
│   │   │   │   ├── dijoy_cm.rtf
│   │   │   │   ├── gcmain.rcv
│   │   │   │   └── midas4.ico
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── add.cpp
│   │   │   ├── advanced.cpp
│   │   │   ├── applock.cpp
│   │   │   ├── appman.cpp
│   │   │   ├── client.dsp
│   │   │   ├── cpanel.cpp
│   │   │   ├── cpanel.h
│   │   │   ├── creditst.cpp
│   │   │   ├── creditst.h
│   │   │   ├── creg.cpp
│   │   │   ├── creg.h
│   │   │   ├── dbginfo.h
│   │   │   ├── dirs
│   │   │   ├── dndbg.c
│   │   │   ├── dndbg.h
│   │   │   ├── dvosal.cpp
│   │   │   ├── dvosal.h
│   │   │   ├── gcmain.rc
│   │   │   ├── guid.h
│   │   │   ├── guids.cpp
│   │   │   ├── guidutil.cpp
│   │   │   ├── guidutil.h
│   │   │   ├── inplace.cpp
│   │   │   ├── inplace.h
│   │   │   ├── joy.def
│   │   │   ├── joyarray.h
│   │   │   ├── joyhelp.h
│   │   │   ├── main.cpp
│   │   │   ├── memlog.h
│   │   │   ├── resource.h
│   │   │   ├── retrocfg.cpp
│   │   │   ├── retrocfg.h
│   │   │   ├── sources.inc
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   └── update.cpp
│   │   ├── clientnt/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── res/
│   │   │   │   ├── dijoy.h
│   │   │   │   ├── dijoy.hlp
│   │   │   │   ├── dijoy.hpj
│   │   │   │   ├── dijoy_cm.rtf
│   │   │   │   ├── gcmain.rcv
│   │   │   │   └── joy.ico
│   │   │   ├── core.cpp
│   │   │   ├── dirs
│   │   │   ├── gcmain.rc
│   │   │   ├── guids.c
│   │   │   ├── joy.def
│   │   │   ├── joy.manifest
│   │   │   ├── joyarray.h
│   │   │   ├── joyhelp.h
│   │   │   ├── main.cpp
│   │   │   ├── resource.h
│   │   │   └── sources.inc
│   │   ├── ddk/
│   │   │   └── testdir/
│   │   │       ├── blah
│   │   │       ├── foo
│   │   │       ├── foo10
│   │   │       ├── foo11
│   │   │       ├── foo2
│   │   │       ├── foo3
│   │   │       ├── foo4
│   │   │       ├── foo5
│   │   │       ├── foo6
│   │   │       ├── foo7
│   │   │       └── foo8
│   │   ├── default/
│   │   │   ├── daytona/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── res/
│   │   │   │   ├── bitmap1.bmp
│   │   │   │   ├── btndwn.ico
│   │   │   │   ├── btnup.ico
│   │   │   │   ├── cal.bmp
│   │   │   │   ├── calhd.bmp
│   │   │   │   ├── gcdef.rc
│   │   │   │   ├── gcdef.rcv
│   │   │   │   ├── joy.ico
│   │   │   │   ├── joybtn.ico
│   │   │   │   └── joystick.ico
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── button.cpp
│   │   │   ├── cal.cpp
│   │   │   ├── cal.h
│   │   │   ├── calocal.h
│   │   │   ├── cplsvr1.cpp
│   │   │   ├── cplsvr1.h
│   │   │   ├── cplsvr1.rc
│   │   │   ├── dicpl.h
│   │   │   ├── dicputil.cpp
│   │   │   ├── dicputil.h
│   │   │   ├── dirs
│   │   │   ├── ff.cpp
│   │   │   ├── gcdef.def
│   │   │   ├── gradient.cpp
│   │   │   ├── gradient.h
│   │   │   ├── joyarray.h
│   │   │   ├── joyhelp.h
│   │   │   ├── pinfo.h
│   │   │   ├── pov.cpp
│   │   │   ├── pov.h
│   │   │   ├── resource.h
│   │   │   ├── resrc1.h
│   │   │   ├── settings.cpp
│   │   │   ├── sources.inc
│   │   │   └── test.cpp
│   │   ├── gcdef/
│   │   │   ├── res/
│   │   │   │   ├── bitmap1.bmp
│   │   │   │   ├── btnoff01.ico
│   │   │   │   ├── btnoff02.ico
│   │   │   │   ├── btnoff03.ico
│   │   │   │   ├── btnoff04.ico
│   │   │   │   ├── btnoff05.ico
│   │   │   │   ├── btnoff06.ico
│   │   │   │   ├── btnoff07.ico
│   │   │   │   ├── btnoff08.ico
│   │   │   │   ├── btnoff09.ico
│   │   │   │   ├── btnoff10.ico
│   │   │   │   ├── btnoff11.ico
│   │   │   │   ├── btnoff12.ico
│   │   │   │   ├── btnoff13.ico
│   │   │   │   ├── btnoff14.ico
│   │   │   │   ├── btnoff15.ico
│   │   │   │   ├── btnoff16.ico
│   │   │   │   ├── btnoff17.ico
│   │   │   │   ├── btnoff18.ico
│   │   │   │   ├── btnoff19.ico
│   │   │   │   ├── btnoff20.ico
│   │   │   │   ├── btnoff21.ico
│   │   │   │   ├── btnoff22.ico
│   │   │   │   ├── btnoff23.ico
│   │   │   │   ├── btnoff24.ico
│   │   │   │   ├── btnoff25.ico
│   │   │   │   ├── btnoff26.ico
│   │   │   │   ├── btnoff27.ico
│   │   │   │   ├── btnoff28.ico
│   │   │   │   ├── btnoff29.ico
│   │   │   │   ├── btnoff30.ico
│   │   │   │   ├── btnoff31.ico
│   │   │   │   ├── btnoff32.ico
│   │   │   │   ├── btnon01.ico
│   │   │   │   ├── btnon02.ico
│   │   │   │   ├── btnon03.ico
│   │   │   │   ├── btnon04.ico
│   │   │   │   ├── btnon05.ico
│   │   │   │   ├── btnon06.ico
│   │   │   │   ├── btnon07.ico
│   │   │   │   ├── btnon08.ico
│   │   │   │   ├── btnon09.ico
│   │   │   │   ├── btnon10.ico
│   │   │   │   ├── btnon11.ico
│   │   │   │   ├── btnon12.ico
│   │   │   │   ├── btnon13.ico
│   │   │   │   ├── btnon14.ico
│   │   │   │   ├── btnon15.ico
│   │   │   │   ├── btnon16.ico
│   │   │   │   ├── btnon17.ico
│   │   │   │   ├── btnon18.ico
│   │   │   │   ├── btnon19.ico
│   │   │   │   ├── btnon20.ico
│   │   │   │   ├── btnon21.ico
│   │   │   │   ├── btnon22.ico
│   │   │   │   ├── btnon23.ico
│   │   │   │   ├── btnon24.ico
│   │   │   │   ├── btnon25.ico
│   │   │   │   ├── btnon26.ico
│   │   │   │   ├── btnon27.ico
│   │   │   │   ├── btnon28.ico
│   │   │   │   ├── btnon29.ico
│   │   │   │   ├── btnon30.ico
│   │   │   │   ├── btnon31.ico
│   │   │   │   ├── btnon32.ico
│   │   │   │   ├── joypov_d.ico
│   │   │   │   ├── joypov_g.ico
│   │   │   │   ├── joypov_l.ico
│   │   │   │   ├── joypov_n.ico
│   │   │   │   ├── joypov_r.ico
│   │   │   │   └── joypov_u.ico
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── baseids.h
│   │   │   ├── comstr.h
│   │   │   ├── dicpl.h
│   │   │   ├── dirs
│   │   │   ├── gcdef.def
│   │   │   ├── gcdef.rc
│   │   │   ├── gcdef.rcv
│   │   │   ├── joyarray.h
│   │   │   ├── joycal.cpp
│   │   │   ├── joycpl.cpp
│   │   │   ├── joycpl.h
│   │   │   ├── joyhelp.h
│   │   │   ├── joymisc.cpp
│   │   │   ├── joytest.cpp
│   │   │   ├── pinfo.h
│   │   │   ├── plugsrvr.h
│   │   │   ├── pov.cpp
│   │   │   ├── pov.h
│   │   │   ├── rcids.h
│   │   │   ├── resource.h
│   │   │   ├── resrc1.h
│   │   │   ├── server.cpp
│   │   │   ├── slang.h
│   │   │   ├── sources.inc
│   │   │   ├── sstructs.h
│   │   │   └── stdafx.h
│   │   ├── handler/
│   │   │   ├── win9x/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── default.mk
│   │   │   ├── dirs
│   │   │   ├── gchand.def
│   │   │   ├── gchand.rc
│   │   │   ├── hsvrguid.h
│   │   │   ├── ifacesvr.h
│   │   │   ├── mainhand.cpp
│   │   │   ├── mainhand.h
│   │   │   ├── makefile
│   │   │   ├── plugsrvr.h
│   │   │   ├── sstructs.h
│   │   │   └── stdafx.h
│   │   ├── coffbasd.txt
│   │   ├── coffbase.txt
│   │   ├── dirs
│   │   ├── gamectrl.dsw
│   │   ├── gchand.rc
│   │   └── noplace.txt
│   ├── inc/
│   │   ├── cmacros.new
│   │   ├── dciddi.h
│   │   ├── dciman.h
│   │   ├── dibeng.inc
│   │   ├── eh.h
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── minivdd.h
│   │   ├── mmdevldr.h
│   │   ├── mmdevldr.inc
│   │   ├── poppack.h
│   │   ├── sed.exe
│   │   ├── sources
│   │   ├── thktypes.h
│   │   ├── valmode.inc
│   │   ├── verinfo.h
│   │   ├── verinfo.ver
│   │   └── vflatd.inc
│   ├── loc/
│   │   ├── inf/
│   │   │   ├── daytona/
│   │   │   │   ├── brz/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── chs/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── cht/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── cze/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dut/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── eng/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── frn/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── ger/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── itn/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── jpn/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── kor/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── multi/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pol/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── rus/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── spa/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── swe/
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── win9x/
│   │   │   │   ├── brz/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── chs/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── cht/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── cze/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dut/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── frn/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── ger/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── itn/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── jpn/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── kor/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── multi/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── pol/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── rus/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── spa/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── swe/
│   │   │   │   │   ├── joystick.inf
│   │   │   │   │   ├── ks.inf
│   │   │   │   │   ├── ks98.inf
│   │   │   │   │   ├── ksfilt98.inf
│   │   │   │   │   ├── ksfilter.inf
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── deldel.sed
│   │   │   ├── dirs
│   │   │   ├── loced1.sed
│   │   │   ├── loced2.sed
│   │   │   ├── makefile.inc
│   │   │   ├── origin1.sed
│   │   │   ├── origin2.sed
│   │   │   ├── sed.exe
│   │   │   └── sources.inc
│   │   └── dirs
│   ├── misc/
│   │   ├── dpf.c
│   │   ├── dpf.h
│   │   ├── memalloc.c
│   │   ├── memalloc.h
│   │   ├── verinfo.h
│   │   ├── w95help.c
│   │   └── w95help.h
│   ├── dirs
│   └── project.mk
├── dshow/
│   ├── dmo/
│   │   ├── dmocom/
│   │   │   ├── dllentry.cpp
│   │   │   ├── dmocom.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dvdec/
│   │   │   ├── decode.h
│   │   │   ├── dvdec.cpp
│   │   │   ├── dvdec.def
│   │   │   ├── dvdec.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── gargle/
│   │   │   ├── gargle.cpp
│   │   │   ├── gargle.def
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   └── dmocom.h
│   │   ├── msdmo/
│   │   │   ├── dmort.cpp
│   │   │   ├── dmoutils.cpp
│   │   │   ├── dmoutils.h
│   │   │   ├── guidenum.cpp
│   │   │   ├── guidenum.h
│   │   │   ├── makefile
│   │   │   ├── msdmo.def
│   │   │   ├── msdmo.rc
│   │   │   ├── regenum.cpp
│   │   │   └── sources
│   │   ├── wrapper/
│   │   │   ├── filter.cpp
│   │   │   ├── filter.h
│   │   │   ├── inpin.cpp
│   │   │   ├── inpin.h
│   │   │   ├── makefile
│   │   │   ├── outpin.cpp
│   │   │   ├── outpin.h
│   │   │   ├── sources
│   │   │   └── wmcodecstrs.h
│   │   └── dirs
│   ├── filters/
│   │   ├── asf/
│   │   │   ├── asfcopy/
│   │   │   │   ├── asfcopy.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── asfread/
│   │   │   │   ├── asfread.cpp
│   │   │   │   ├── asfread.def
│   │   │   │   ├── asfread.h
│   │   │   │   ├── asfread.reg
│   │   │   │   ├── asfreadi.h
│   │   │   │   ├── asfreadoff.reg
│   │   │   │   ├── makefile
│   │   │   │   ├── seeking.cpp
│   │   │   │   └── sources
│   │   │   ├── asfwrite/
│   │   │   │   ├── asfwrite.cpp
│   │   │   │   ├── asfwrite.def
│   │   │   │   ├── asfwrite.h
│   │   │   │   ├── asfwrite.rc
│   │   │   │   ├── dshowasf.idl
│   │   │   │   ├── inpin.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── proppage.cpp
│   │   │   │   ├── proppage.h
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── doc/
│   │   │   │   └── asfwrite.doc
│   │   │   ├── qasf/
│   │   │   │   ├── makefile
│   │   │   │   ├── qasf.cpp
│   │   │   │   ├── qasf.def
│   │   │   │   ├── qasf.rc
│   │   │   │   └── sources
│   │   │   ├── wmsdk/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── asferr.h
│   │   │   │   │   ├── nserror.h
│   │   │   │   │   ├── wmsbuffer.h
│   │   │   │   │   ├── wmsbuffer.idl
│   │   │   │   │   ├── wmsdk.h
│   │   │   │   │   ├── wmsdkdrm.h
│   │   │   │   │   ├── wmsdkidl.h
│   │   │   │   │   ├── wmsdkidl.idl
│   │   │   │   │   ├── wmsecure.h
│   │   │   │   │   └── wmsysprf.h
│   │   │   │   └── lib/
│   │   │   │       ├── vc60.pdb
│   │   │   │       ├── wmsdkdrm.lib
│   │   │   │       ├── wmstub.lib
│   │   │   │       ├── wmstubmid.lib
│   │   │   │       └── wmvcore.lib
│   │   │   └── dirs
│   │   ├── avi/
│   │   │   ├── avisrc/
│   │   │   │   ├── avisrc.cpp
│   │   │   │   ├── avisrc.def
│   │   │   │   ├── avisrc.h
│   │   │   │   ├── filesink.reg
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── shwrite.h
│   │   │   │   └── sources
│   │   │   ├── capture/
│   │   │   │   ├── vc50/
│   │   │   │   │   └── msviddrv.h
│   │   │   │   ├── capture.cpp
│   │   │   │   ├── capture.def
│   │   │   │   ├── capture.h
│   │   │   │   ├── capture.reg
│   │   │   │   ├── cmeasure.h
│   │   │   │   ├── common.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── ivideo32.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mmdebug.h
│   │   │   │   ├── mmdevldr.inc
│   │   │   │   ├── mmtimers.h
│   │   │   │   ├── outpin.cpp
│   │   │   │   ├── overlay.cpp
│   │   │   │   ├── preview.cpp
│   │   │   │   ├── property.cpp
│   │   │   │   ├── property.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stream.cpp
│   │   │   │   ├── thunk.c
│   │   │   │   ├── thunk.h
│   │   │   │   ├── thunka.asm
│   │   │   │   ├── todo.txt
│   │   │   │   ├── video.c
│   │   │   │   ├── video16.c
│   │   │   │   ├── vidx.h
│   │   │   │   └── vidx16.def
│   │   │   ├── co/
│   │   │   │   ├── co.cpp
│   │   │   │   ├── co.def
│   │   │   │   ├── co.h
│   │   │   │   ├── co.reg
│   │   │   │   ├── makefile
│   │   │   │   ├── pin.cpp
│   │   │   │   ├── property.cpp
│   │   │   │   ├── property.h
│   │   │   │   ├── property.rc
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── dec/
│   │   │   │   ├── dec.cpp
│   │   │   │   ├── dec.def
│   │   │   │   ├── dec.h
│   │   │   │   ├── dec.reg
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── msvidkey.h
│   │   │   │   ├── safeseh.c
│   │   │   │   ├── safeseh.h
│   │   │   │   └── sources
│   │   │   ├── draw/
│   │   │   │   ├── coverlay.cpp
│   │   │   │   ├── draw.cpp
│   │   │   │   ├── draw.def
│   │   │   │   ├── draw.h
│   │   │   │   ├── draw.reg
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── midi/
│   │   │   │   ├── avimidi.cpp
│   │   │   │   ├── avimidi.def
│   │   │   │   ├── avimidi.h
│   │   │   │   ├── avimidi.reg
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── global.h
│   │   │   │   ├── handler.h
│   │   │   │   ├── handler.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── midif.h
│   │   │   │   ├── midifile.cpp
│   │   │   │   ├── muldiv32.h
│   │   │   │   ├── smf.c
│   │   │   │   ├── smf.h
│   │   │   │   ├── smfi.h
│   │   │   │   ├── smfread.c
│   │   │   │   └── sources
│   │   │   ├── mjpeg/
│   │   │   │   ├── decode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mjpeg.cpp
│   │   │   │   │   ├── mjpeg.def
│   │   │   │   │   ├── mjpeg.h
│   │   │   │   │   ├── mjpeg.reg
│   │   │   │   │   ├── safeseh.c
│   │   │   │   │   ├── safeseh.h
│   │   │   │   │   └── sources
│   │   │   │   ├── encode/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mjpgenc.cpp
│   │   │   │   │   ├── mjpgenc.def
│   │   │   │   │   ├── mjpgenc.h
│   │   │   │   │   ├── mjpgenc.reg
│   │   │   │   │   ├── pin.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   └── x.h
│   │   │   │   ├── pmjpeg32/
│   │   │   │   │   ├── tools16_inc/
│   │   │   │   │   │   ├── compddk.h
│   │   │   │   │   │   └── msvideo.h
│   │   │   │   │   ├── cderror.h
│   │   │   │   │   ├── cdjpeg.h
│   │   │   │   │   ├── config.rc
│   │   │   │   │   ├── dibtable.c
│   │   │   │   │   ├── draw.c
│   │   │   │   │   ├── drvproc.c
│   │   │   │   │   ├── jbufdst.c
│   │   │   │   │   ├── jbufsrc.c
│   │   │   │   │   ├── jcapi.c
│   │   │   │   │   ├── jccoefct.c
│   │   │   │   │   ├── jccolor.c
│   │   │   │   │   ├── jcdctmgr.c
│   │   │   │   │   ├── jchuff.c
│   │   │   │   │   ├── jcmainct.c
│   │   │   │   │   ├── jcmarker.c
│   │   │   │   │   ├── jcmaster.c
│   │   │   │   │   ├── jcomapi.c
│   │   │   │   │   ├── jconfig.h
│   │   │   │   │   ├── jcparam.c
│   │   │   │   │   ├── jcprepct.c
│   │   │   │   │   ├── jcsample.c
│   │   │   │   │   ├── jdapi.c
│   │   │   │   │   ├── jdatadst.c
│   │   │   │   │   ├── jdatasrc.c
│   │   │   │   │   ├── jdcoefct.c
│   │   │   │   │   ├── jdcolor.c
│   │   │   │   │   ├── jdct.h
│   │   │   │   │   ├── jddctmgr.c
│   │   │   │   │   ├── jdhuff.c
│   │   │   │   │   ├── jdmainct.c
│   │   │   │   │   ├── jdmarker.c
│   │   │   │   │   ├── jdmaster.c
│   │   │   │   │   ├── jdmerge.c
│   │   │   │   │   ├── jdpostct.c
│   │   │   │   │   ├── jdsample.c
│   │   │   │   │   ├── jerror.c
│   │   │   │   │   ├── jerror.h
│   │   │   │   │   ├── jfdctflt.c
│   │   │   │   │   ├── jfdctfst.c
│   │   │   │   │   ├── jfdctint.c
│   │   │   │   │   ├── jidctflt.c
│   │   │   │   │   ├── jidctfst.c
│   │   │   │   │   ├── jidctint.c
│   │   │   │   │   ├── jidctred.c
│   │   │   │   │   ├── jinclude.h
│   │   │   │   │   ├── jmemansi.c
│   │   │   │   │   ├── jmemmgr.c
│   │   │   │   │   ├── jmemname.c
│   │   │   │   │   ├── jmemnobs.c
│   │   │   │   │   ├── jmemsys.h
│   │   │   │   │   ├── jmorecfg.h
│   │   │   │   │   ├── jpegint.h
│   │   │   │   │   ├── jpeglib.h
│   │   │   │   │   ├── jquant1.c
│   │   │   │   │   ├── jquant2.c
│   │   │   │   │   ├── jutils.c
│   │   │   │   │   ├── jversion.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mjpeg.aps
│   │   │   │   │   ├── mjpeg.c
│   │   │   │   │   ├── mjpeg.def
│   │   │   │   │   ├── mjpeg.h
│   │   │   │   │   ├── mjpeg.rc
│   │   │   │   │   ├── mjpeglib.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── xlate.c
│   │   │   │   ├── dirs
│   │   │   │   ├── jconfig.h
│   │   │   │   ├── jmorecfg.h
│   │   │   │   ├── jpeglib.h
│   │   │   │   ├── makefile
│   │   │   │   └── mjpeglib.h
│   │   │   ├── oem/
│   │   │   │   ├── duck/
│   │   │   │   │   └── x86/
│   │   │   │   │       └── tm20dec.ax
│   │   │   │   ├── intel/
│   │   │   │   │   └── x86/
│   │   │   │   │       └── ir32_32.dl_
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── test/
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sink.cpp
│   │   │   │   ├── sink.h
│   │   │   │   ├── sources
│   │   │   │   ├── srctest.cpp
│   │   │   │   ├── srctest.def
│   │   │   │   ├── srctest.h
│   │   │   │   ├── srctest.ico
│   │   │   │   ├── srctest.rc
│   │   │   │   ├── stmenu.rc
│   │   │   │   └── tests.cpp
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── core/
│   │   │   ├── asyncrdr/
│   │   │   │   ├── code/
│   │   │   │   │   ├── asyncio.cpp
│   │   │   │   │   ├── asyncio.h
│   │   │   │   │   ├── asyncrdr.cpp
│   │   │   │   │   ├── asyncrdr.def
│   │   │   │   │   ├── asyncrdr.h
│   │   │   │   │   ├── asyncrdr.reg
│   │   │   │   │   ├── filter.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── useasync.reg
│   │   │   │   │   └── userdr.reg
│   │   │   │   ├── test/
│   │   │   │   │   ├── asynctst.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sink.cpp
│   │   │   │   │   ├── sink.h
│   │   │   │   │   ├── srctest.cpp
│   │   │   │   │   ├── srctest.h
│   │   │   │   │   ├── srctest.ico
│   │   │   │   │   ├── srctest.rc
│   │   │   │   │   ├── stmenu.rc
│   │   │   │   │   └── tests.cpp
│   │   │   │   ├── url/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pmkrpid.cpp
│   │   │   │   │   ├── pmkrpid.reg
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── urlhlink.h
│   │   │   │   │   ├── urlostrm.cpp
│   │   │   │   │   ├── urlrdr.cpp
│   │   │   │   │   ├── urlrdr.def
│   │   │   │   │   ├── urlrdr.h
│   │   │   │   │   └── urlrdr.reg
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── builder2/
│   │   │   │   ├── build.cpp
│   │   │   │   ├── build.def
│   │   │   │   ├── build.h
│   │   │   │   ├── ks.h
│   │   │   │   ├── ksproxy.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── qgbuild2.reg
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── comlite/
│   │   │   │   ├── comltobj/
│   │   │   │   │   ├── comobj.cpp
│   │   │   │   │   ├── comobj.h
│   │   │   │   │   ├── comobj.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── makefile
│   │   │   │   └── readme.txt
│   │   │   ├── control/
│   │   │   │   ├── audctl.cpp
│   │   │   │   ├── collect.cpp
│   │   │   │   ├── collect.h
│   │   │   │   ├── fgctl.cpp
│   │   │   │   ├── fgctl.h
│   │   │   │   ├── fgctl.rc
│   │   │   │   ├── fgctlrc.h
│   │   │   │   ├── makefile
│   │   │   │   ├── pos2seek.cpp
│   │   │   │   ├── rsrcmgr.cpp
│   │   │   │   ├── rsrcmgr.h
│   │   │   │   ├── seeking.cpp
│   │   │   │   ├── seekprxy.cpp
│   │   │   │   ├── seekprxy.h
│   │   │   │   ├── sources
│   │   │   │   └── vidctl.cpp
│   │   │   ├── decibels/
│   │   │   │   ├── test/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── test.cpp
│   │   │   │   ├── decibels.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dxt/
│   │   │   │   ├── dxt.cpp
│   │   │   │   ├── dxt.def
│   │   │   │   ├── dxt.h
│   │   │   │   ├── dxt.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── property.cpp
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── dynlink/
│   │   │   │   ├── dynlink.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── filchain/
│   │   │   │   ├── filchain.cpp
│   │   │   │   ├── filchain.h
│   │   │   │   ├── list.cpp
│   │   │   │   ├── list.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── filerdr/
│   │   │   │   ├── code/
│   │   │   │   │   └── driver.h
│   │   │   │   ├── inc/
│   │   │   │   │   └── stmonfil.h
│   │   │   │   ├── stmonfil/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stmonfil.cpp
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── filgraph/
│   │   │   │   ├── filgraph/
│   │   │   │   │   ├── cachemap.cpp
│   │   │   │   │   ├── cachemap.h
│   │   │   │   │   ├── comint.h
│   │   │   │   │   ├── distrib.cpp
│   │   │   │   │   ├── distrib.h
│   │   │   │   │   ├── dyngraph.cpp
│   │   │   │   │   ├── dyngraph.h
│   │   │   │   │   ├── efcache.cpp
│   │   │   │   │   ├── efcache.h
│   │   │   │   │   ├── fgenum.cpp
│   │   │   │   │   ├── fgenum.h
│   │   │   │   │   ├── filcache.cpp
│   │   │   │   │   ├── filcache.h
│   │   │   │   │   ├── filgatl.cpp
│   │   │   │   │   ├── filgraph.cpp
│   │   │   │   │   ├── filgraph.def
│   │   │   │   │   ├── filgraph.h
│   │   │   │   │   ├── filgraph.rc
│   │   │   │   │   ├── filgtest.cpp
│   │   │   │   │   ├── grphstrm.cpp
│   │   │   │   │   ├── intel.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── mapper.cpp
│   │   │   │   │   ├── mapper.h
│   │   │   │   │   ├── msgmutex.cpp
│   │   │   │   │   ├── msgmutex.h
│   │   │   │   │   ├── mtutil.cpp
│   │   │   │   │   ├── mtutil.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── rlist.cpp
│   │   │   │   │   ├── rlist.h
│   │   │   │   │   ├── sort.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── sprov.h
│   │   │   │   │   ├── stats.cpp
│   │   │   │   │   ├── statsif.h
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   └── util.h
│   │   │   │   ├── squish/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── regtypes.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── squish.cpp
│   │   │   │   │   ├── squish.h
│   │   │   │   │   └── unsquish.cpp
│   │   │   │   ├── test/
│   │   │   │   │   ├── curtis8.avi
│   │   │   │   │   ├── fgtest.cpp
│   │   │   │   │   ├── fgtest.h
│   │   │   │   │   ├── fgtmain.cpp
│   │   │   │   │   ├── fgtmain.h
│   │   │   │   │   ├── fgtmain.ico
│   │   │   │   │   ├── fgtmain.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── qcmd.cpp
│   │   │   │   │   ├── qcmd.h
│   │   │   │   │   └── sources
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── ourcrt/
│   │   │   │   ├── cruntime.inc
│   │   │   │   ├── dllsupp.asm
│   │   │   │   ├── dllsupp.obj
│   │   │   │   ├── exsup.obj
│   │   │   │   ├── exsup2.obj
│   │   │   │   ├── exsup3.obj
│   │   │   │   ├── makefile
│   │   │   │   ├── ourcrt.cpp
│   │   │   │   ├── sources
│   │   │   │   └── tran.lib
│   │   │   ├── smarttee/
│   │   │   │   ├── makefile
│   │   │   │   ├── smarttee.cpp
│   │   │   │   ├── smarttee.def
│   │   │   │   ├── smarttee.h
│   │   │   │   └── sources
│   │   │   ├── strmaloc/
│   │   │   │   ├── code/
│   │   │   │   │   ├── buffers.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── stmalloc.cpp
│   │   │   │   ├── inc/
│   │   │   │   │   ├── buffers.h
│   │   │   │   │   └── stmalloc.h
│   │   │   │   ├── test/
│   │   │   │   │   ├── gen.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── qtests.cpp
│   │   │   │   │   ├── qtests.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── strmtest.cpp
│   │   │   │   │   ├── strmtest.h
│   │   │   │   │   ├── strmtest.ico
│   │   │   │   │   ├── strmtest.rc
│   │   │   │   │   └── tests.cpp
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── util/
│   │   │   │   ├── code/
│   │   │   │   │   ├── callback.cpp
│   │   │   │   │   ├── creg.cpp
│   │   │   │   │   ├── ftype.cpp
│   │   │   │   │   ├── geterror.cpp
│   │   │   │   │   ├── instrm.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── reader.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── arithtst.cpp
│   │   │   │   │   ├── cregtest.cpp
│   │   │   │   │   ├── ftyptest.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── utiltest.cpp
│   │   │   │   │   ├── utiltest.h
│   │   │   │   │   └── utiltest.rc
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── dv/
│   │   │   ├── dvdec/
│   │   │   │   ├── decode.h
│   │   │   │   ├── decprop.cpp
│   │   │   │   ├── decprop.h
│   │   │   │   ├── display.rc
│   │   │   │   ├── dvdec.cpp
│   │   │   │   ├── dvdec.def
│   │   │   │   ├── dvdec.h
│   │   │   │   ├── dvvideo.reg
│   │   │   │   ├── makefile
│   │   │   │   ├── pdecode.cpp
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── dvenc/
│   │   │   │   ├── _depend
│   │   │   │   ├── display.rc
│   │   │   │   ├── dvenc.cpp
│   │   │   │   ├── dvenc.def
│   │   │   │   ├── dvenc.h
│   │   │   │   ├── dvenc.reg
│   │   │   │   ├── encode.h
│   │   │   │   ├── encprop.cpp
│   │   │   │   ├── encprop.h
│   │   │   │   ├── make.log
│   │   │   │   ├── makefile
│   │   │   │   ├── pencode.cpp
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── dvmux/
│   │   │   │   ├── dvmux.cpp
│   │   │   │   ├── dvmux.def
│   │   │   │   ├── dvmux.h
│   │   │   │   ├── dvmux.reg
│   │   │   │   ├── makefile
│   │   │   │   ├── property.rc
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── dvsp/
│   │   │   │   ├── dvsp.cpp
│   │   │   │   ├── dvsp.def
│   │   │   │   ├── dvsp.h
│   │   │   │   ├── dvsp.reg
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── dvdgb/
│   │   │   ├── sample/
│   │   │   │   ├── makefile
│   │   │   │   ├── small.ico
│   │   │   │   ├── sources
│   │   │   │   ├── tdvdplay.cpp
│   │   │   │   ├── tdvdplay.def
│   │   │   │   ├── tdvdplay.h
│   │   │   │   ├── tdvdplay.ico
│   │   │   │   └── tdvdplay.rc
│   │   │   ├── dvdgb.cpp
│   │   │   ├── dvdgb.def
│   │   │   ├── dvdgb.h
│   │   │   ├── dvdgb.reg
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dvdgb2/
│   │   │   ├── dvdgb2.cpp
│   │   │   ├── dvdgb2.def
│   │   │   ├── dvdgb2.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dvdgb3/
│   │   │   ├── dvdgb.cpp
│   │   │   ├── dvdgb.def
│   │   │   ├── dvdgb.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── h/
│   │   │   ├── buildcb.h
│   │   │   ├── callback.h
│   │   │   ├── creg.h
│   │   │   ├── ftype.h
│   │   │   ├── instrm.h
│   │   │   ├── rdr.h
│   │   │   └── stats.h
│   │   ├── image/
│   │   │   ├── colour/
│   │   │   │   ├── colour.cpp
│   │   │   │   ├── colour.def
│   │   │   │   ├── colour.h
│   │   │   │   ├── convert.cpp
│   │   │   │   ├── convert.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── rgb16.cpp
│   │   │   │   ├── rgb16.h
│   │   │   │   ├── rgb24.cpp
│   │   │   │   ├── rgb24.h
│   │   │   │   ├── rgb32.cpp
│   │   │   │   ├── rgb32.h
│   │   │   │   ├── rgb8.cpp
│   │   │   │   ├── rgb8.h
│   │   │   │   ├── sources
│   │   │   │   └── stdpal.h
│   │   │   ├── dither/
│   │   │   │   ├── dither.cpp
│   │   │   │   ├── dither.def
│   │   │   │   ├── dither.h
│   │   │   │   ├── dither.reg
│   │   │   │   ├── dithuids.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   ├── modex/
│   │   │   │   ├── allocate.cpp
│   │   │   │   ├── fullscr.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── modex.cpp
│   │   │   │   ├── modex.def
│   │   │   │   ├── modex.h
│   │   │   │   ├── modex.rc
│   │   │   │   └── sources
│   │   │   ├── oversrc/
│   │   │   │   ├── makefile
│   │   │   │   ├── oversrc.cpp
│   │   │   │   ├── oversrc.def
│   │   │   │   ├── oversrc.grf
│   │   │   │   ├── oversrc.h
│   │   │   │   ├── oversrc.reg
│   │   │   │   └── viduids.h
│   │   │   ├── screen/
│   │   │   │   ├── makefile
│   │   │   │   ├── screen.cpp
│   │   │   │   └── screen.h
│   │   │   ├── stretch/
│   │   │   │   ├── _depend
│   │   │   │   ├── makefile
│   │   │   │   ├── stretch.cpp
│   │   │   │   ├── stretch.def
│   │   │   │   ├── stretch.h
│   │   │   │   └── stretch.reg
│   │   │   ├── testres/
│   │   │   │   ├── wind24.dib
│   │   │   │   ├── wind555.dib
│   │   │   │   ├── wind565.dib
│   │   │   │   └── wind8.dib
│   │   │   ├── vidcrtx/
│   │   │   │   ├── makefile
│   │   │   │   ├── vidcrtx.cpp
│   │   │   │   ├── vidcrtx.def
│   │   │   │   ├── vidcrtx.grf
│   │   │   │   ├── vidcrtx.h
│   │   │   │   └── vidcrtx.reg
│   │   │   ├── video/
│   │   │   │   ├── allocate.cpp
│   │   │   │   ├── allocate.h
│   │   │   │   ├── ddmm.cpp
│   │   │   │   ├── ddmm.h
│   │   │   │   ├── direct.cpp
│   │   │   │   ├── direct.h
│   │   │   │   ├── dvideo.cpp
│   │   │   │   ├── dvideo.h
│   │   │   │   ├── hook.cpp
│   │   │   │   ├── hook.h
│   │   │   │   ├── image.cpp
│   │   │   │   ├── image.def
│   │   │   │   ├── image.h
│   │   │   │   ├── image.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── render.h
│   │   │   │   ├── sources
│   │   │   │   ├── vidprop.reg
│   │   │   │   ├── vrmacvis.cpp
│   │   │   │   ├── vrmacvis.h
│   │   │   │   ├── window.cpp
│   │   │   │   └── window.h
│   │   │   ├── vidload/
│   │   │   │   ├── makefile
│   │   │   │   ├── vidload.cpp
│   │   │   │   └── vidload.h
│   │   │   ├── vidprop/
│   │   │   │   ├── makefile
│   │   │   │   ├── modectl.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── viddbg.h
│   │   │   │   ├── vidprop.cpp
│   │   │   │   ├── vidprop.h
│   │   │   │   ├── vidprop.rc
│   │   │   │   └── vidprop.reg
│   │   │   ├── vidsrc/
│   │   │   │   ├── makefile
│   │   │   │   ├── vidsrc.cpp
│   │   │   │   ├── vidsrc.def
│   │   │   │   ├── vidsrc.grf
│   │   │   │   ├── vidsrc.h
│   │   │   │   ├── vidsrc.reg
│   │   │   │   └── viduids.h
│   │   │   ├── vidtest/
│   │   │   │   ├── ddtests.cpp
│   │   │   │   ├── ddtests.h
│   │   │   │   ├── imagedat.h
│   │   │   │   ├── imagedbg.h
│   │   │   │   ├── imagedib.cpp
│   │   │   │   ├── imagedib.h
│   │   │   │   ├── imagegrf.cpp
│   │   │   │   ├── imagegrf.h
│   │   │   │   ├── imageobj.cpp
│   │   │   │   ├── imageobj.h
│   │   │   │   ├── imageovr.cpp
│   │   │   │   ├── imageovr.h
│   │   │   │   ├── imagesrc.cpp
│   │   │   │   ├── imagesrc.h
│   │   │   │   ├── imagesys.cpp
│   │   │   │   ├── imagesys.h
│   │   │   │   ├── imagetst.cpp
│   │   │   │   ├── imagetst.def
│   │   │   │   ├── imagetst.h
│   │   │   │   ├── imagetst.ico
│   │   │   │   ├── imagetst.rc
│   │   │   │   ├── imagewnd.cpp
│   │   │   │   ├── imagewnd.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── overtest.cpp
│   │   │   │   ├── overtest.h
│   │   │   │   ├── samptest.cpp
│   │   │   │   ├── samptest.h
│   │   │   │   ├── speed.cpp
│   │   │   │   ├── speed.h
│   │   │   │   ├── tests.cpp
│   │   │   │   └── tests.h
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── image2/
│   │   │   ├── alloclib/
│   │   │   │   ├── alloclib.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── ap/
│   │   │   │   ├── ia64/
│   │   │   │   │   ├── atltmr21.s
│   │   │   │   │   └── sources
│   │   │   │   ├── ap.cpp
│   │   │   │   ├── ap.def
│   │   │   │   ├── apcurrimg.cpp
│   │   │   │   ├── apmon.cpp
│   │   │   │   ├── apobj.cpp
│   │   │   │   ├── apobj.h
│   │   │   │   ├── apovly.cpp
│   │   │   │   ├── aptimer.cpp
│   │   │   │   ├── display.cpp
│   │   │   │   ├── display.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── thunkproc.h
│   │   │   ├── core/
│   │   │   │   ├── imagesync.cpp
│   │   │   │   ├── imagesync.def
│   │   │   │   ├── imagesync.rc
│   │   │   │   ├── imagesync.rgs
│   │   │   │   ├── imagesyncctrl.cpp
│   │   │   │   ├── imagesyncobj.h
│   │   │   │   ├── imagesyncqual.cpp
│   │   │   │   ├── imagesyncren.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── alloclib.h
│   │   │   │   ├── amva.h
│   │   │   │   ├── cvmrmediasample.h
│   │   │   │   ├── ddva.h
│   │   │   │   ├── ifleak.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mediastype.h
│   │   │   │   ├── sources
│   │   │   │   ├── videoacc.idl
│   │   │   │   ├── vmrp.h
│   │   │   │   ├── vmruuids.h
│   │   │   │   ├── vmrwinctrl.h
│   │   │   │   └── vmrwindow.h
│   │   │   ├── mixer/
│   │   │   │   ├── makefile
│   │   │   │   ├── mixer.cpp
│   │   │   │   ├── mixer.def
│   │   │   │   ├── mixercomp.cpp
│   │   │   │   ├── mixerdeinterlace.cpp
│   │   │   │   ├── mixerdeinterlace.h
│   │   │   │   ├── mixerobj.cpp
│   │   │   │   ├── mixerobj.h
│   │   │   │   ├── mixerqueue.cpp
│   │   │   │   ├── mixerstream.cpp
│   │   │   │   └── sources
│   │   │   ├── rndless/
│   │   │   │   ├── allocpresenter.cpp
│   │   │   │   ├── app.cpp
│   │   │   │   ├── app.h
│   │   │   │   ├── bltalpha.h
│   │   │   │   ├── commands.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── perftool.ico
│   │   │   │   ├── project.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── vcdplyer.cpp
│   │   │   │   ├── vcdplyer.h
│   │   │   │   └── vcdplyer.rc
│   │   │   ├── rndlessplayer/
│   │   │   │   ├── allocpresenter.cpp
│   │   │   │   ├── app.cpp
│   │   │   │   ├── app.h
│   │   │   │   ├── commands.cpp
│   │   │   │   ├── compositor.cpp
│   │   │   │   ├── compositor.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mpgcodec.h
│   │   │   │   ├── perftool.ico
│   │   │   │   ├── project.h
│   │   │   │   ├── qprops.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── vcdplyer.cpp
│   │   │   │   ├── vcdplyer.h
│   │   │   │   └── vcdplyer.rc
│   │   │   ├── video/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── vmrallocator.cpp
│   │   │   │   ├── vmrdeinterlace.cpp
│   │   │   │   ├── vmrdva.cpp
│   │   │   │   ├── vmrenderer.def
│   │   │   │   ├── vmrenderer.h
│   │   │   │   ├── vmrfilter.cpp
│   │   │   │   ├── vmrmacvis.cpp
│   │   │   │   └── vmrpin.cpp
│   │   │   ├── vmrplyer/
│   │   │   │   ├── app.cpp
│   │   │   │   ├── app.h
│   │   │   │   ├── commands.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── perftool.ico
│   │   │   │   ├── project.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── vcdplyer.cpp
│   │   │   │   ├── vcdplyer.h
│   │   │   │   ├── vcdplyer.rc
│   │   │   │   └── vmr.bmp
│   │   │   ├── vpm/
│   │   │   │   ├── drect.cpp
│   │   │   │   ├── drect.h
│   │   │   │   ├── formatlist.cpp
│   │   │   │   ├── formatlist.h
│   │   │   │   ├── khandlearray.cpp
│   │   │   │   ├── khandlearray.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── vbiinpin.cpp
│   │   │   │   ├── vbiobj.cpp
│   │   │   │   ├── vbiobj.h
│   │   │   │   ├── vpinfo.h
│   │   │   │   ├── vpmalloc.cpp
│   │   │   │   ├── vpmanager.def
│   │   │   │   ├── vpmanager.h
│   │   │   │   ├── vpmdecimate.cpp
│   │   │   │   ├── vpmextern.h
│   │   │   │   ├── vpmfilter.cpp
│   │   │   │   ├── vpminpin.cpp
│   │   │   │   ├── vpmoutpin.cpp
│   │   │   │   ├── vpmpin.h
│   │   │   │   ├── vpmthread.cpp
│   │   │   │   ├── vpmthread.h
│   │   │   │   ├── vpmutil.cpp
│   │   │   │   ├── vpmutil.h
│   │   │   │   ├── vpobj.cpp
│   │   │   │   └── vpobj.h
│   │   │   ├── wm/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── winctrl.cpp
│   │   │   │   └── window.cpp
│   │   │   ├── dirs
│   │   │   └── readme.txt
│   │   ├── inftee/
│   │   │   ├── inftee.cpp
│   │   │   ├── inftee.def
│   │   │   ├── inftee.h
│   │   │   ├── inftee.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── lin21dec/
│   │   │   ├── test/
│   │   │   │   ├── data/
│   │   │   │   │   ├── bppntall.l21
│   │   │   │   │   ├── bppntedm.l21
│   │   │   │   │   ├── bppop.l21
│   │   │   │   │   ├── bppopall.l21
│   │   │   │   │   ├── bppopbig.l21
│   │   │   │   │   ├── bppoptst.l21
│   │   │   │   │   ├── bprol1.l21
│   │   │   │   │   ├── bprol1a.l21
│   │   │   │   │   ├── bprol1b.l21
│   │   │   │   │   ├── bprol2.l21
│   │   │   │   │   ├── bprol3.l21
│   │   │   │   │   ├── bprol4.l21
│   │   │   │   │   ├── bprolall.l21
│   │   │   │   │   ├── bprolam2.l21
│   │   │   │   │   ├── bprolam3.l21
│   │   │   │   │   ├── bprolam4.l21
│   │   │   │   │   ├── gppntall.l21
│   │   │   │   │   ├── gppntedm.l21
│   │   │   │   │   ├── gppop.l21
│   │   │   │   │   ├── gppopall.l21
│   │   │   │   │   ├── gppopbig.l21
│   │   │   │   │   ├── gppoptst.l21
│   │   │   │   │   ├── gprol1.l21
│   │   │   │   │   ├── gprol2.l21
│   │   │   │   │   ├── gprol3.l21
│   │   │   │   │   ├── gprol4.l21
│   │   │   │   │   └── gprolall.l21
│   │   │   │   ├── howtouse.txt
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tsrcl21.cpp
│   │   │   │   ├── tsrcl21.def
│   │   │   │   ├── tsrcl21.h
│   │   │   │   └── tsrcl21.reg
│   │   │   ├── l21dbase.cpp
│   │   │   ├── l21dbase.h
│   │   │   ├── l21decod.cpp
│   │   │   ├── l21decod.h
│   │   │   ├── l21dfilt.cpp
│   │   │   ├── l21dfilt.h
│   │   │   ├── l21dgdi.cpp
│   │   │   ├── l21dgdi.h
│   │   │   ├── lin21dec.def
│   │   │   ├── lin21dec.reg
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── lin21dec2/
│   │   │   ├── l21dbase.cpp
│   │   │   ├── l21dbase.h
│   │   │   ├── l21ddraw.cpp
│   │   │   ├── l21ddraw.h
│   │   │   ├── l21decod.cpp
│   │   │   ├── l21decod.h
│   │   │   ├── l21dfilt.cpp
│   │   │   ├── l21dfilt.h
│   │   │   ├── lin21dec2.def
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── mixer/
│   │   │   ├── inc/
│   │   │   │   ├── devtype.h
│   │   │   │   ├── dssenum.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mixerocx.idl
│   │   │   │   ├── mpconfig3.h
│   │   │   │   ├── ovmixpos2.h
│   │   │   │   ├── sources
│   │   │   │   ├── vidsvr.odl
│   │   │   │   ├── vpinfo.h
│   │   │   │   └── vrctl.idl
│   │   │   ├── ocx/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── rnderctl.cpp
│   │   │   │   ├── rnderctl.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── vrctl.cpp
│   │   │   │   ├── vrctl.def
│   │   │   │   ├── vrctl.htm
│   │   │   │   ├── vrctl.rc
│   │   │   │   └── vrctl.rgs
│   │   │   ├── ovmixer/
│   │   │   │   ├── bpcsusp.h
│   │   │   │   ├── bpcwrap.cpp
│   │   │   │   ├── bpcwrap.h
│   │   │   │   ├── ddmc.h
│   │   │   │   ├── ddmm.cpp
│   │   │   │   ├── ddmmi.h
│   │   │   │   ├── ddva.h
│   │   │   │   ├── decimate.cpp
│   │   │   │   ├── macvis.cpp
│   │   │   │   ├── macvis.h
│   │   │   │   ├── makefile
│   │   │   │   ├── omfilter.cpp
│   │   │   │   ├── ominpin.cpp
│   │   │   │   ├── omoutpin.cpp
│   │   │   │   ├── omva.cpp
│   │   │   │   ├── ovmixer.def
│   │   │   │   ├── ovmixer.dsp
│   │   │   │   ├── ovmixer.h
│   │   │   │   ├── ovmixer.htm
│   │   │   │   ├── ovmixer.rc
│   │   │   │   ├── ovmixer.reg
│   │   │   │   ├── ovscalep.htm
│   │   │   │   ├── sources
│   │   │   │   ├── syncobj.cpp
│   │   │   │   ├── syncobj.h
│   │   │   │   ├── viddec.htm
│   │   │   │   ├── vpobj.cpp
│   │   │   │   └── vpobj.h
│   │   │   ├── ovmprop/
│   │   │   │   ├── makefile
│   │   │   │   ├── ovmprop.cpp
│   │   │   │   ├── ovmprop.doc
│   │   │   │   ├── ovmprop.h
│   │   │   │   ├── ovmprop.rc
│   │   │   │   ├── ovmprop.reg
│   │   │   │   ├── ovmprop2.cpp
│   │   │   │   ├── ovmprop2.h
│   │   │   │   ├── ovmprop2.rc
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── testmc2/
│   │   │   │   ├── amva.h
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── sources
│   │   │   │   ├── testva.cpp
│   │   │   │   ├── testva.def
│   │   │   │   ├── videoacc.h
│   │   │   │   └── videoacc_i.c
│   │   │   └── dirs
│   │   ├── mpeg1/
│   │   │   ├── inc/
│   │   │   │   ├── auddec.h
│   │   │   │   ├── id3.h
│   │   │   │   ├── mpegapi.h
│   │   │   │   ├── mpegcmn.h
│   │   │   │   ├── mpegdef.h
│   │   │   │   ├── mpegprse.h
│   │   │   │   ├── mpgtime.h
│   │   │   │   ├── native.h
│   │   │   │   ├── parseerr.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── seqhdr.h
│   │   │   │   └── videocd.h
│   │   │   ├── mpegapi/
│   │   │   │   ├── dbgext.h
│   │   │   │   ├── ddmpeg.h
│   │   │   │   ├── imp.c
│   │   │   │   ├── imp.h
│   │   │   │   ├── init.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mpegapi.c
│   │   │   │   ├── mpegapi.def
│   │   │   │   ├── mpegapi.mak
│   │   │   │   ├── mpegapi.rc
│   │   │   │   ├── mpegapi.src
│   │   │   │   ├── mpegmini.h
│   │   │   │   ├── sources
│   │   │   │   ├── trace.c
│   │   │   │   ├── trace.h
│   │   │   │   └── vpfilter.h
│   │   │   ├── mpgsplit/
│   │   │   │   ├── alloc.cpp
│   │   │   │   ├── driver.h
│   │   │   │   ├── filter.cpp
│   │   │   │   ├── inputpin.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mpgsplit.cpp
│   │   │   │   ├── mpgsplit.def
│   │   │   │   ├── mpgsplit.h
│   │   │   │   ├── outpin.cpp
│   │   │   │   ├── parse.cpp
│   │   │   │   ├── position.cpp
│   │   │   │   ├── resource.rc
│   │   │   │   └── sources
│   │   │   ├── packet/
│   │   │   │   ├── coverlay.cpp
│   │   │   │   ├── coverlay.h
│   │   │   │   ├── design.txt
│   │   │   │   ├── device.cpp
│   │   │   │   ├── device.h
│   │   │   │   ├── devq.cpp
│   │   │   │   ├── devq.h
│   │   │   │   ├── driver.h
│   │   │   │   ├── fill.cpp
│   │   │   │   ├── fill.h
│   │   │   │   ├── inputpin.cpp
│   │   │   │   ├── inputpin.h
│   │   │   │   ├── inputput.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mpeg1pkt.def
│   │   │   │   ├── mpegfilt.cpp
│   │   │   │   ├── mpegfilt.h
│   │   │   │   ├── packet.reg
│   │   │   │   ├── parse.cpp
│   │   │   │   ├── parse.h
│   │   │   │   ├── sample.cpp
│   │   │   │   ├── sample.h
│   │   │   │   ├── sources
│   │   │   │   ├── spec.txt
│   │   │   │   ├── stream.cpp
│   │   │   │   ├── stream.h
│   │   │   │   ├── worker.cpp
│   │   │   │   └── worker.h
│   │   │   ├── statepse/
│   │   │   │   ├── audio.cpp
│   │   │   │   ├── audio.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mpegprse.cpp
│   │   │   │   ├── native.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── time.cpp
│   │   │   │   ├── util.cpp
│   │   │   │   ├── video.cpp
│   │   │   │   └── video.h
│   │   │   ├── test/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── sink.h
│   │   │   │   │   ├── src.h
│   │   │   │   │   └── tstream.h
│   │   │   │   ├── testlib/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sink.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── src.cpp
│   │   │   │   │   └── stream.cpp
│   │   │   │   ├── testsplt/
│   │   │   │   │   ├── dialogs.dlg
│   │   │   │   │   ├── dialogs.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── objects.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── testfg.cpp
│   │   │   │   │   ├── testsplt.cpp
│   │   │   │   │   ├── tstwrap.cpp
│   │   │   │   │   ├── tstwrap.h
│   │   │   │   │   └── tstwrap.rc
│   │   │   │   └── makefile
│   │   │   ├── dirs
│   │   │   ├── makefile
│   │   │   └── outline.txt
│   │   ├── netshow/
│   │   │   ├── inc/
│   │   │   │   ├── jconfig.h
│   │   │   │   ├── jmorecfg.h
│   │   │   │   └── jpeglib.h
│   │   │   └── lib/
│   │   │       └── free/
│   │   │           └── i386/
│   │   │               └── jpeg6a.lib
│   │   ├── sbe/
│   │   │   ├── analysis/
│   │   │   │   ├── dvranalysis/
│   │   │   │   │   ├── dvranalysishost.cpp
│   │   │   │   │   ├── dvranalysishost.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dvranalysisutil/
│   │   │   │   │   ├── dvranalysisutil.cpp
│   │   │   │   │   ├── dvranalysisutil.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── filtercf/
│   │   │   │   │   ├── dvranalysisfiltercf.cpp
│   │   │   │   │   ├── dvranalysisfiltercf.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── mp2frame/
│   │   │   │   │   ├── dvriframe.cpp
│   │   │   │   │   ├── dvriframe.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── dll/
│   │   │   │   ├── makefile
│   │   │   │   ├── sbe.cpp
│   │   │   │   ├── sbe.def
│   │   │   │   └── sources
│   │   │   ├── dvrfilters/
│   │   │   │   ├── dvrplay/
│   │   │   │   │   ├── dvrplay.cpp
│   │   │   │   │   ├── dvrplay.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dvrstreamsink/
│   │   │   │   │   ├── dvrstreamsink.cpp
│   │   │   │   │   ├── dvrstreamsink.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── shared/
│   │   │   │   │   ├── dvrclock.cpp
│   │   │   │   │   ├── dvrclock.h
│   │   │   │   │   ├── dvrdsread.cpp
│   │   │   │   │   ├── dvrdsread.h
│   │   │   │   │   ├── dvrdsrec.cpp
│   │   │   │   │   ├── dvrdsrec.h
│   │   │   │   │   ├── dvrdsseek.cpp
│   │   │   │   │   ├── dvrdsseek.h
│   │   │   │   │   ├── dvrdswrite.cpp
│   │   │   │   │   ├── dvrdswrite.h
│   │   │   │   │   ├── dvrpins.cpp
│   │   │   │   │   ├── dvrpins.h
│   │   │   │   │   ├── dvrprof.cpp
│   │   │   │   │   ├── dvrprof.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── dvrio/
│   │   │   │   ├── dvrasyncio.cpp
│   │   │   │   ├── dvrasyncio.h
│   │   │   │   ├── dvrdebug.cpp
│   │   │   │   ├── dvrio.def
│   │   │   │   ├── dvriofilecollection.cpp
│   │   │   │   ├── dvriop.h
│   │   │   │   ├── dvrioreader.cpp
│   │   │   │   ├── dvriorecorder.cpp
│   │   │   │   ├── dvrioringbufferwriter.cpp
│   │   │   │   ├── dvrreg.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── embedded/
│   │   │   │   └── timeshift_dvr_{671f0e0a-1c0f-43be-9e91-88cb780ce1f3}.sld
│   │   │   ├── idl/
│   │   │   │   ├── dvranalysis.idl
│   │   │   │   ├── dvrdspriv.idl
│   │   │   │   ├── dvrfilesink.idl
│   │   │   │   ├── dvrfilesource.idl
│   │   │   │   ├── dvrioidl.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── multigraphhost.idl
│   │   │   │   ├── sbeattrib.idl
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── dvrall.h
│   │   │   │   ├── dvrdef.h
│   │   │   │   ├── dvrfor.h
│   │   │   │   ├── dvrmacros.h
│   │   │   │   ├── dvrperf.h
│   │   │   │   ├── dvrpolicy.h
│   │   │   │   ├── dvrtrace.h
│   │   │   │   ├── dvrutil.h
│   │   │   │   └── dvrw32.h
│   │   │   ├── sbe.res/
│   │   │   │   ├── makefile
│   │   │   │   ├── sbe.rc
│   │   │   │   └── sources
│   │   │   ├── util/
│   │   │   │   ├── dvrperf.cpp
│   │   │   │   ├── dvrpolicy.cpp
│   │   │   │   ├── dvrutil.cpp
│   │   │   │   ├── dvrw32.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── wmsdk/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── asferr.h
│   │   │   │   │   ├── drmexternals.h
│   │   │   │   │   ├── drmexternals.idl
│   │   │   │   │   ├── nserror.h
│   │   │   │   │   ├── wmsbuffer.h
│   │   │   │   │   ├── wmsdk.h
│   │   │   │   │   ├── wmsdkidl.h
│   │   │   │   │   └── wmsdkidl2.h
│   │   │   │   ├── lib/
│   │   │   │   │   ├── checked/
│   │   │   │   │   │   └── i386/
│   │   │   │   │   │       ├── sbeio.lib
│   │   │   │   │   │       └── wmvcore2.lib
│   │   │   │   │   └── free/
│   │   │   │   │       └── i386/
│   │   │   │   │           ├── sbeio.lib
│   │   │   │   │           └── wmvcore2.lib
│   │   │   │   ├── zeusette/
│   │   │   │   │   ├── sdk/
│   │   │   │   │   │   ├── dll/
│   │   │   │   │   │   │   └── dvr/
│   │   │   │   │   │   │       └── dvrsink/
│   │   │   │   │   │   │           ├── dvrsink.def
│   │   │   │   │   │   │           ├── dvrsink.rc
│   │   │   │   │   │   │           └── sources
│   │   │   │   │   │   └── writer/
│   │   │   │   │   │       └── sink/
│   │   │   │   │   │           ├── dvrsink/
│   │   │   │   │   │           │   ├── dvrsharedmem.h
│   │   │   │   │   │           │   ├── dvrsink.cpp
│   │   │   │   │   │           │   └── dvrsink.h
│   │   │   │   │   │           ├── dvrsource/
│   │   │   │   │   │           │   ├── dvrsource.cpp
│   │   │   │   │   │           │   └── dvrsource.h
│   │   │   │   │   │           └── filesinkv1/
│   │   │   │   │   │               ├── filesinkv1.cpp
│   │   │   │   │   │               └── filesinkv1.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── readme.txt
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── timeshift/
│   │   │   ├── audilyzer/
│   │   │   │   ├── audilyzer.cpp
│   │   │   │   ├── audilyzer.def
│   │   │   │   ├── audilyzer.h
│   │   │   │   ├── audilyzer.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── pesheader.cpp
│   │   │   │   ├── pesheader.h
│   │   │   │   ├── pesinfo.h
│   │   │   │   ├── sources
│   │   │   │   ├── streamproc.cpp
│   │   │   │   └── streamproc.h
│   │   │   ├── delay/
│   │   │   │   ├── common.h
│   │   │   │   ├── delay.cpp
│   │   │   │   ├── delay.def
│   │   │   │   ├── delay.h
│   │   │   │   ├── delay.rc
│   │   │   │   ├── indexer.cpp
│   │   │   │   ├── indexer.h
│   │   │   │   ├── io.cpp
│   │   │   │   ├── io.h
│   │   │   │   ├── makefile
│   │   │   │   ├── reader.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── tsevcod.h
│   │   │   ├── guidlib/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── internal.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   └── timeshift.idl
│   │   │   ├── markers/
│   │   │   │   ├── enumcat.cpp
│   │   │   │   ├── enummark.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── markercoll.cpp
│   │   │   │   ├── markers.idl
│   │   │   │   ├── markersink.cpp
│   │   │   │   ├── markersrc.cpp
│   │   │   │   ├── markutil.cpp
│   │   │   │   ├── sources
│   │   │   │   └── tsmarkers.h
│   │   │   └── videlyzer/
│   │   │       ├── debugpin.cpp
│   │   │       ├── debugpin.h
│   │   │       ├── makefile
│   │   │       ├── pesheader.cpp
│   │   │       ├── pesheader.h
│   │   │       ├── pesinfo.h
│   │   │       ├── sources
│   │   │       ├── streamproc.cpp
│   │   │       ├── streamproc.h
│   │   │       ├── videlyzer.cpp
│   │   │       ├── videlyzer.def
│   │   │       ├── videlyzer.h
│   │   │       ├── videlyzer.rc
│   │   │       ├── videoinpin.cpp
│   │   │       ├── videoinpin.h
│   │   │       ├── videooutpin.h
│   │   │       └── vidoutpin.cpp
│   │   ├── tsdvr/
│   │   │   ├── analysis/
│   │   │   │   ├── dvranalysis/
│   │   │   │   │   ├── dvranalysishost.cpp
│   │   │   │   │   ├── dvranalysishost.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dvranalysisutil/
│   │   │   │   │   ├── dvranalysisutil.cpp
│   │   │   │   │   ├── dvranalysisutil.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── filtercf/
│   │   │   │   │   ├── dvranalysisfiltercf.cpp
│   │   │   │   │   ├── dvranalysisfiltercf.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── mp2frame/
│   │   │   │   │   ├── dvriframe.cpp
│   │   │   │   │   ├── dvriframe.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── dll/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tsdvr.cpp
│   │   │   │   └── tsdvr.def
│   │   │   ├── dvrfilters/
│   │   │   │   ├── dvrplay/
│   │   │   │   │   ├── dvrplay.cpp
│   │   │   │   │   ├── dvrplay.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dvrstreamsink/
│   │   │   │   │   ├── dvrstreamsink.cpp
│   │   │   │   │   ├── dvrstreamsink.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dvrstreamsource/
│   │   │   │   │   ├── dvrstreamsource.cpp
│   │   │   │   │   ├── dvrstreamsource.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dvrstreamthrough/
│   │   │   │   │   ├── dvrstreamthrough.cpp
│   │   │   │   │   ├── dvrstreamthrough.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── shared/
│   │   │   │   │   ├── bak/
│   │   │   │   │   │   ├── dvrpins.cpp
│   │   │   │   │   │   └── dvrpins.h
│   │   │   │   │   ├── dvrclock.cpp
│   │   │   │   │   ├── dvrclock.h
│   │   │   │   │   ├── dvrdsread.cpp
│   │   │   │   │   ├── dvrdsread.h
│   │   │   │   │   ├── dvrdsrec.cpp
│   │   │   │   │   ├── dvrdsrec.h
│   │   │   │   │   ├── dvrdsseek.cpp
│   │   │   │   │   ├── dvrdsseek.h
│   │   │   │   │   ├── dvrdswrite.cpp
│   │   │   │   │   ├── dvrdswrite.h
│   │   │   │   │   ├── dvrpins.cpp
│   │   │   │   │   ├── dvrpins.h
│   │   │   │   │   ├── dvrprof.cpp
│   │   │   │   │   ├── dvrprof.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── dvrio/
│   │   │   │   ├── dvrdebug.cpp
│   │   │   │   ├── dvrio.def
│   │   │   │   ├── dvriofilecollection.cpp
│   │   │   │   ├── dvriop.h
│   │   │   │   ├── dvrioreader.cpp
│   │   │   │   ├── dvriorecorder.cpp
│   │   │   │   ├── dvrioringbufferwriter.cpp
│   │   │   │   ├── dvrreg.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   ├── dvrprop/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── dvrprop.cpp
│   │   │   │   │   ├── dvrprop.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dvrplay/
│   │   │   │   │   ├── dvrplay.rc
│   │   │   │   │   ├── dvrplayprop.cpp
│   │   │   │   │   ├── dvrplayprop.h
│   │   │   │   │   ├── dvrplayres.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dvrprop.res/
│   │   │   │   │   ├── dvrprop.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dvrsink/
│   │   │   │   │   ├── active.ico
│   │   │   │   │   ├── done.ico
│   │   │   │   │   ├── dvrsink.rc
│   │   │   │   │   ├── dvrsinkprop.cpp
│   │   │   │   │   ├── dvrsinkprop.h
│   │   │   │   │   ├── dvrsinkres.h
│   │   │   │   │   ├── failed.ico
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── ready.ico
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── uictrl.cpp
│   │   │   │   │   └── uictrl.h
│   │   │   │   ├── dvrsource/
│   │   │   │   │   ├── dvrsource.rc
│   │   │   │   │   ├── dvrsourceprop.cpp
│   │   │   │   │   ├── dvrsourceprop.h
│   │   │   │   │   ├── dvrsourceres.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── dvrval/
│   │   │   │   ├── dvrval.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── idl/
│   │   │   │   ├── dvranalysis.idl
│   │   │   │   ├── dvrds.idl
│   │   │   │   ├── dvrdspriv.idl
│   │   │   │   ├── dvrfilesink.idl
│   │   │   │   ├── dvrfilesource.idl
│   │   │   │   ├── dvrioidl.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── multigraphhost.idl
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── dvrall.h
│   │   │   │   ├── dvrdef.h
│   │   │   │   ├── dvrfor.h
│   │   │   │   ├── dvrmacros.h
│   │   │   │   ├── dvrpolicy.h
│   │   │   │   ├── dvrstats.h
│   │   │   │   ├── dvrtrace.h
│   │   │   │   └── dvrutil.h
│   │   │   ├── tools/
│   │   │   │   ├── capfilter/
│   │   │   │   │   ├── active.ico
│   │   │   │   │   ├── capf.rc
│   │   │   │   │   ├── capfilter.cpp
│   │   │   │   │   ├── capfilter.def
│   │   │   │   │   ├── capfilter.h
│   │   │   │   │   ├── fg.cpp
│   │   │   │   │   ├── fg.h
│   │   │   │   │   ├── filter.rc
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── uictrl.cpp
│   │   │   │   │   └── uictrl.h
│   │   │   │   ├── dsnet/
│   │   │   │   │   ├── dll/
│   │   │   │   │   │   ├── dsnet.def
│   │   │   │   │   │   ├── filter.rc
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── idl/
│   │   │   │   │   │   ├── dsnetifc.idl
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── include/
│   │   │   │   │   │   ├── controls.h
│   │   │   │   │   │   ├── le.h
│   │   │   │   │   │   ├── nutil.h
│   │   │   │   │   │   └── projpch.h
│   │   │   │   │   ├── receiver/
│   │   │   │   │   │   ├── alloc.cpp
│   │   │   │   │   │   ├── alloc.h
│   │   │   │   │   │   ├── buffpool.cpp
│   │   │   │   │   │   ├── buffpool.h
│   │   │   │   │   │   ├── dsrecv.cpp
│   │   │   │   │   │   ├── dsrecv.h
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── mspool.cpp
│   │   │   │   │   │   ├── mspool.h
│   │   │   │   │   │   ├── netrecv.cpp
│   │   │   │   │   │   ├── netrecv.h
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   ├── proprecv.cpp
│   │   │   │   │   │   ├── proprecv.h
│   │   │   │   │   │   ├── proprecv.rc
│   │   │   │   │   │   ├── resrecv.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── sender/
│   │   │   │   │   │   ├── dssend.cpp
│   │   │   │   │   │   ├── dssend.h
│   │   │   │   │   │   ├── main.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── netsend.cpp
│   │   │   │   │   │   ├── netsend.h
│   │   │   │   │   │   ├── precomp.h
│   │   │   │   │   │   ├── propsend.cpp
│   │   │   │   │   │   ├── propsend.h
│   │   │   │   │   │   ├── propsend.rc
│   │   │   │   │   │   ├── ressend.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   ├── util/
│   │   │   │   │   │   ├── controls.cpp
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── nutil.cpp
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   ├── dvrapp/
│   │   │   │   │   ├── active.ico
│   │   │   │   │   ├── controls.cpp
│   │   │   │   │   ├── controls.h
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── main.h
│   │   │   │   │   ├── main.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── graphedt/
│   │   │   │   │   ├── graphedt/
│   │   │   │   │   │   ├── res/
│   │   │   │   │   │   │   ├── bitmap1.bmp
│   │   │   │   │   │   │   ├── clock.bmp
│   │   │   │   │   │   │   ├── clocks.bmp
│   │   │   │   │   │   │   ├── doc.ico
│   │   │   │   │   │   │   ├── edges.bmp
│   │   │   │   │   │   │   ├── edgeshi.bmp
│   │   │   │   │   │   │   ├── edgessel.bmp
│   │   │   │   │   │   │   ├── filter.ico
│   │   │   │   │   │   │   ├── graphedt.ico
│   │   │   │   │   │   │   ├── tabs.bmp
│   │   │   │   │   │   │   ├── tabshi.bmp
│   │   │   │   │   │   │   ├── tabssel.bmp
│   │   │   │   │   │   │   └── toolbar.bmp
│   │   │   │   │   │   ├── bnetdoc.cpp
│   │   │   │   │   │   ├── bnetdoc.h
│   │   │   │   │   │   ├── bnetfilt.cpp
│   │   │   │   │   │   ├── bnetvw.cpp
│   │   │   │   │   │   ├── bnetvw.h
│   │   │   │   │   │   ├── box.cpp
│   │   │   │   │   │   ├── box.h
│   │   │   │   │   │   ├── boxdraw.cpp
│   │   │   │   │   │   ├── boxdraw.h
│   │   │   │   │   │   ├── childfrm.cpp
│   │   │   │   │   │   ├── childfrm.h
│   │   │   │   │   │   ├── cmd.cpp
│   │   │   │   │   │   ├── cmd.h
│   │   │   │   │   │   ├── congraph.cpp
│   │   │   │   │   │   ├── congraph.h
│   │   │   │   │   │   ├── dcf.cpp
│   │   │   │   │   │   ├── dcf.h
│   │   │   │   │   │   ├── enum.cpp
│   │   │   │   │   │   ├── enum.h
│   │   │   │   │   │   ├── filtervw.cpp
│   │   │   │   │   │   ├── filtervw.h
│   │   │   │   │   │   ├── flb.cpp
│   │   │   │   │   │   ├── flb.h
│   │   │   │   │   │   ├── fnd.cpp
│   │   │   │   │   │   ├── fnd.h
│   │   │   │   │   │   ├── geerrors.h
│   │   │   │   │   │   ├── graphedit.chm
│   │   │   │   │   │   ├── graphedt.aps
│   │   │   │   │   │   ├── graphedt.cnt
│   │   │   │   │   │   ├── graphedt.cpp
│   │   │   │   │   │   ├── graphedt.def
│   │   │   │   │   │   ├── graphedt.h
│   │   │   │   │   │   ├── graphedt.hlp
│   │   │   │   │   │   ├── graphedt.opt
│   │   │   │   │   │   ├── graphedt.rc
│   │   │   │   │   │   ├── grftmpl.cpp
│   │   │   │   │   │   ├── grftmpl.h
│   │   │   │   │   │   ├── gstats.cpp
│   │   │   │   │   │   ├── gstats.h
│   │   │   │   │   │   ├── guids
│   │   │   │   │   │   ├── guids.c
│   │   │   │   │   │   ├── gutil.cpp
│   │   │   │   │   │   ├── gutil.h
│   │   │   │   │   │   ├── link.cpp
│   │   │   │   │   │   ├── link.h
│   │   │   │   │   │   ├── mainfrm.cpp
│   │   │   │   │   │   ├── mainfrm.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── propguid.h
│   │   │   │   │   │   ├── propobj.cpp
│   │   │   │   │   │   ├── propobj.h
│   │   │   │   │   │   ├── proppage.txt
│   │   │   │   │   │   ├── propsht.cpp
│   │   │   │   │   │   ├── propsht.h
│   │   │   │   │   │   ├── propsite.cpp
│   │   │   │   │   │   ├── propsite.h
│   │   │   │   │   │   ├── qerror.cpp
│   │   │   │   │   │   ├── qerror.h
│   │   │   │   │   │   ├── reconfig.cpp
│   │   │   │   │   │   ├── reconfig.h
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── rndrurl.cpp
│   │   │   │   │   │   ├── rndrurl.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── sp.cpp
│   │   │   │   │   │   ├── sp.h
│   │   │   │   │   │   ├── stdafx.h
│   │   │   │   │   │   └── tscapture.bmp
│   │   │   │   │   └── dirs
│   │   │   │   ├── statsapp/
│   │   │   │   │   ├── controls.cpp
│   │   │   │   │   ├── controls.h
│   │   │   │   │   ├── dmstat.rc
│   │   │   │   │   ├── dvrstats.cpp
│   │   │   │   │   ├── dvrstats.h
│   │   │   │   │   ├── icon1.ico
│   │   │   │   │   ├── main.cpp
│   │   │   │   │   ├── main.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mp2stats.cpp
│   │   │   │   │   ├── mp2stats.h
│   │   │   │   │   ├── precomp.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── shared.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stats.h
│   │   │   │   │   ├── statswin.cpp
│   │   │   │   │   ├── statswin.h
│   │   │   │   │   └── ui.h
│   │   │   │   └── dirs
│   │   │   ├── util/
│   │   │   │   ├── dvrpolicy.cpp
│   │   │   │   ├── dvrstats.cpp
│   │   │   │   ├── dvrutil.cpp
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── wmsdk/
│   │   │   │   ├── inc/
│   │   │   │   │   ├── asferr.h
│   │   │   │   │   ├── des.h
│   │   │   │   │   ├── drmexternals.h
│   │   │   │   │   ├── drmexternals.idl
│   │   │   │   │   ├── icomponentauthenticate.idl
│   │   │   │   │   ├── key.h
│   │   │   │   │   ├── mswmdm.h
│   │   │   │   │   ├── nserror.h
│   │   │   │   │   ├── sac.h
│   │   │   │   │   ├── scclient.h
│   │   │   │   │   ├── scserver.h
│   │   │   │   │   ├── sha.h
│   │   │   │   │   ├── wmdm.h
│   │   │   │   │   ├── wmdm.idl
│   │   │   │   │   ├── wmdmlog.h
│   │   │   │   │   ├── wmsbuffer.h
│   │   │   │   │   ├── wmsbuffer.idl
│   │   │   │   │   ├── wmscp.idl
│   │   │   │   │   ├── wmsdk.h
│   │   │   │   │   ├── wmsdkidl.h
│   │   │   │   │   ├── wmsdkidl.idl
│   │   │   │   │   ├── wmsp.idl
│   │   │   │   │   └── wmsysprf.h
│   │   │   │   └── lib/
│   │   │   │       ├── checked/
│   │   │   │       │   ├── dvrsink.lib
│   │   │   │       │   ├── wmdvrasf.lib
│   │   │   │       │   └── wmvdvrc.lib
│   │   │   │       ├── free/
│   │   │   │       │   ├── dvrsink.lib
│   │   │   │       │   ├── wmdvrasf.lib
│   │   │   │       │   └── wmvdvrc.lib
│   │   │   │       ├── bignumsdk.lib
│   │   │   │       ├── mssachlp.lib
│   │   │   │       ├── randlib.lib
│   │   │   │       ├── rsa32sdk2.lib
│   │   │   │       └── wmvcore.lib
│   │   │   └── dirs
│   │   ├── tve/
│   │   │   ├── atvefsend/
│   │   │   │   ├── adler32.c
│   │   │   │   ├── atvefmsg.mc
│   │   │   │   ├── atvefsend.cpp
│   │   │   │   ├── atvefsend.def
│   │   │   │   ├── atvefsend.dsp
│   │   │   │   ├── atvefsend.dsw
│   │   │   │   ├── atvefsend.idl
│   │   │   │   ├── atvefsend.mak
│   │   │   │   ├── atvefsend.rc
│   │   │   │   ├── atvefsendmak.dsp
│   │   │   │   ├── crc32.c
│   │   │   │   ├── csdpsrc.cpp
│   │   │   │   ├── csdpsrc.h
│   │   │   │   ├── deflate.c
│   │   │   │   ├── deflate.h
│   │   │   │   ├── errata.txt
│   │   │   │   ├── gzmime.cpp
│   │   │   │   ├── gzmime.h
│   │   │   │   ├── ipvbi.cpp
│   │   │   │   ├── ipvbi.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.mak
│   │   │   │   ├── mgatesdefs.h
│   │   │   │   ├── mpegcrc.h
│   │   │   │   ├── msbdnapi.h
│   │   │   │   ├── msbdnapi_i.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── tcpconn.cpp
│   │   │   │   ├── tcpconn.h
│   │   │   │   ├── throttle.h
│   │   │   │   ├── trace.cpp
│   │   │   │   ├── trace.h
│   │   │   │   ├── trees.c
│   │   │   │   ├── trees.cpp
│   │   │   │   ├── tveannc.cpp
│   │   │   │   ├── tveannc.h
│   │   │   │   ├── tveannc.rgs
│   │   │   │   ├── tveattrl.cpp
│   │   │   │   ├── tveattrl.h
│   │   │   │   ├── tveattrl.rgs
│   │   │   │   ├── tveattrm.cpp
│   │   │   │   ├── tveattrm.h
│   │   │   │   ├── tveattrm.rgs
│   │   │   │   ├── tvecollect.h
│   │   │   │   ├── tveinsert.cpp
│   │   │   │   ├── tveinsert.h
│   │   │   │   ├── tveinsert.rgs
│   │   │   │   ├── tveline21.cpp
│   │   │   │   ├── tveline21.h
│   │   │   │   ├── tveline21.rgs
│   │   │   │   ├── tvemcast.cpp
│   │   │   │   ├── tvemcast.h
│   │   │   │   ├── tvemcast.rgs
│   │   │   │   ├── tvemedia.cpp
│   │   │   │   ├── tvemedia.h
│   │   │   │   ├── tvemedia.rgs
│   │   │   │   ├── tvemedias.cpp
│   │   │   │   ├── tvemedias.h
│   │   │   │   ├── tvemedias.rgs
│   │   │   │   ├── tvepack.cpp
│   │   │   │   ├── tvepack.h
│   │   │   │   ├── tvepack.rgs
│   │   │   │   ├── tvepackage.rgs
│   │   │   │   ├── tverouter.cpp
│   │   │   │   ├── tverouter.h
│   │   │   │   ├── tverouter.rgs
│   │   │   │   ├── tvesslist.cpp
│   │   │   │   ├── tvesslist.h
│   │   │   │   ├── tvesslist.rgs
│   │   │   │   ├── tvesupport.cpp
│   │   │   │   ├── tvesupport.h
│   │   │   │   ├── uhttpfrg.cpp
│   │   │   │   ├── uhttpfrg.h
│   │   │   │   ├── xmit.cpp
│   │   │   │   ├── xmit.h
│   │   │   │   ├── zconf.h
│   │   │   │   ├── zlib.h
│   │   │   │   ├── zutil.c
│   │   │   │   └── zutil.h
│   │   │   ├── common/
│   │   │   │   ├── address.cpp
│   │   │   │   ├── address.h
│   │   │   │   ├── chksum.c
│   │   │   │   ├── common.dsp
│   │   │   │   ├── commonmak.dsp
│   │   │   │   ├── enhfile.cpp
│   │   │   │   ├── enhfile.h
│   │   │   │   ├── enhflags.h
│   │   │   │   ├── enhurl.cpp
│   │   │   │   ├── enhurl.h
│   │   │   │   ├── enhws.cpp
│   │   │   │   ├── enhws.h
│   │   │   │   ├── fileutil.cpp
│   │   │   │   ├── isotime.cpp
│   │   │   │   ├── isotime.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.mak
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── strmacro.h
│   │   │   │   ├── tstmacro.h
│   │   │   │   ├── tvedbg.cpp
│   │   │   │   └── tvereg.cpp
│   │   │   ├── include/
│   │   │   │   ├── dbgstuff.h
│   │   │   │   ├── defreg.h
│   │   │   │   ├── fileutil.h
│   │   │   │   ├── mgatesdefs.h
│   │   │   │   ├── mpegcrc.h
│   │   │   │   ├── myatlbase.h
│   │   │   │   ├── tvedbg.h
│   │   │   │   ├── tveenum.h
│   │   │   │   ├── tvereg.h
│   │   │   │   ├── tvestats.h
│   │   │   │   └── valid.h
│   │   │   ├── mstve/
│   │   │   │   ├── adler32.c
│   │   │   │   ├── crc32.c
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── fcache.cpp
│   │   │   │   ├── fcache.h
│   │   │   │   ├── infblock.c
│   │   │   │   ├── infblock.h
│   │   │   │   ├── infcodes.c
│   │   │   │   ├── infcodes.h
│   │   │   │   ├── inffast.c
│   │   │   │   ├── inffast.h
│   │   │   │   ├── inflate.c
│   │   │   │   ├── inftrees.c
│   │   │   │   ├── inftrees.h
│   │   │   │   ├── infutil.c
│   │   │   │   ├── infutil.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.mak
│   │   │   │   ├── mstve.cpp
│   │   │   │   ├── mstve.def
│   │   │   │   ├── mstve.rc
│   │   │   │   ├── mstvecp.h
│   │   │   │   ├── mstvemak.dsp
│   │   │   │   ├── mstvemsg.mc
│   │   │   │   ├── mstveps.mk
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── tveattrm.cpp
│   │   │   │   ├── tveattrm.h
│   │   │   │   ├── tveattrm.rgs
│   │   │   │   ├── tveattrmap.cpp
│   │   │   │   ├── tveattrq.cpp
│   │   │   │   ├── tveattrq.h
│   │   │   │   ├── tveattrq.rgs
│   │   │   │   ├── tvecbannc.cpp
│   │   │   │   ├── tvecbannc.h
│   │   │   │   ├── tvecbannc.rgs
│   │   │   │   ├── tvecbdummy.cpp
│   │   │   │   ├── tvecbdummy.h
│   │   │   │   ├── tvecbdummy.rgs
│   │   │   │   ├── tvecbfile.cpp
│   │   │   │   ├── tvecbfile.h
│   │   │   │   ├── tvecbfile.rgs
│   │   │   │   ├── tvecbtrig.cpp
│   │   │   │   ├── tvecbtrig.h
│   │   │   │   ├── tvecbtrig.rgs
│   │   │   │   ├── tvecollect.h
│   │   │   │   ├── tvecontr.cpp
│   │   │   │   ├── tveenhan.cpp
│   │   │   │   ├── tveenhan.h
│   │   │   │   ├── tveenhan.rgs
│   │   │   │   ├── tveenhans.cpp
│   │   │   │   ├── tveenhans.h
│   │   │   │   ├── tveenhans.rgs
│   │   │   │   ├── tveevent.cpp
│   │   │   │   ├── tveevent.h
│   │   │   │   ├── tveevent.rgs
│   │   │   │   ├── tvefeature.cpp
│   │   │   │   ├── tvefeature.h
│   │   │   │   ├── tvefeature.rgs
│   │   │   │   ├── tvefile.cpp
│   │   │   │   ├── tvefile.h
│   │   │   │   ├── tvefile.rgs
│   │   │   │   ├── tvefilt.cpp
│   │   │   │   ├── tvefilt.h
│   │   │   │   ├── tvefilt.rgs
│   │   │   │   ├── tvefiltpins.cpp
│   │   │   │   ├── tvefiltpins.h
│   │   │   │   ├── tvefiltprops.cpp
│   │   │   │   ├── tvefiltprops.h
│   │   │   │   ├── tvel21dec.cpp
│   │   │   │   ├── tvel21dec.h
│   │   │   │   ├── tvemcast.cpp
│   │   │   │   ├── tvemcast.h
│   │   │   │   ├── tvemcast.rgs
│   │   │   │   ├── tvemcasts.cpp
│   │   │   │   ├── tvemcasts.h
│   │   │   │   ├── tvemcasts.rgs
│   │   │   │   ├── tvemccback.cpp
│   │   │   │   ├── tvemccback.h
│   │   │   │   ├── tvemccback.rgs
│   │   │   │   ├── tvemcmng.cpp
│   │   │   │   ├── tvemcmng.h
│   │   │   │   ├── tvemcmng.rgs
│   │   │   │   ├── tvenavaid.cpp
│   │   │   │   ├── tvenavaid.h
│   │   │   │   ├── tvenavaid.rgs
│   │   │   │   ├── tveservi.cpp
│   │   │   │   ├── tveservi.h
│   │   │   │   ├── tveservi.rgs
│   │   │   │   ├── tveservis.cpp
│   │   │   │   ├── tveservis.h
│   │   │   │   ├── tveservis.rgs
│   │   │   │   ├── tvesmartlock.cpp
│   │   │   │   ├── tvesmartlock.h
│   │   │   │   ├── tvesuper.cpp
│   │   │   │   ├── tvesuper.h
│   │   │   │   ├── tvesuper.rgs
│   │   │   │   ├── tvesupergp.rgs
│   │   │   │   ├── tvetrack.cpp
│   │   │   │   ├── tvetrack.h
│   │   │   │   ├── tvetrack.rgs
│   │   │   │   ├── tvetracks.cpp
│   │   │   │   ├── tvetracks.h
│   │   │   │   ├── tvetracks.rgs
│   │   │   │   ├── tvetrigctrl.cpp
│   │   │   │   ├── tvetrigctrl.h
│   │   │   │   ├── tvetrigctrl.rgs
│   │   │   │   ├── tvetrigg.cpp
│   │   │   │   ├── tvetrigg.h
│   │   │   │   ├── tvetrigg.rgs
│   │   │   │   ├── tveunpak.h
│   │   │   │   ├── tvevaria.cpp
│   │   │   │   ├── tvevaria.h
│   │   │   │   ├── tvevaria.rgs
│   │   │   │   ├── tvevarias.cpp
│   │   │   │   ├── tvevarias.h
│   │   │   │   ├── tvevarias.rgs
│   │   │   │   ├── uhttp.cpp
│   │   │   │   ├── uhttp.h
│   │   │   │   ├── unpack.cpp
│   │   │   │   ├── zconf.h
│   │   │   │   ├── zlib.h
│   │   │   │   ├── zutil.c
│   │   │   │   └── zutil.h
│   │   │   ├── tests/
│   │   │   │   ├── bin/
│   │   │   │   │   ├── mctunnel.exe
│   │   │   │   │   ├── mdump.exe
│   │   │   │   │   ├── msbdnapi.dll
│   │   │   │   │   ├── readme.txt
│   │   │   │   │   ├── reflect.exe
│   │   │   │   │   ├── srv.exe
│   │   │   │   │   ├── wlisten.exe
│   │   │   │   │   └── wsend.exe
│   │   │   │   ├── testevents2/
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── testevents2.cpp
│   │   │   │   │   ├── testevents2.def
│   │   │   │   │   ├── testevents2.dsp
│   │   │   │   │   ├── testevents2.idl
│   │   │   │   │   ├── testevents2.rc
│   │   │   │   │   ├── testevents2ps.def
│   │   │   │   │   ├── testevents2ps.dll
│   │   │   │   │   ├── testevents2ps.lib
│   │   │   │   │   ├── testevents2ps.mk
│   │   │   │   │   ├── tvetestc.bmp
│   │   │   │   │   ├── tvetestcontrol.cpp
│   │   │   │   │   ├── tvetestcontrol.h
│   │   │   │   │   ├── tvetestcontrol.htm
│   │   │   │   │   └── tvetestcontrol.rgs
│   │   │   │   ├── testgseg2/
│   │   │   │   │   ├── gsegdlg.cpp
│   │   │   │   │   ├── gsegdlg.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── testgseg2.cpp
│   │   │   │   │   ├── testgseg2.dsp
│   │   │   │   │   ├── testgseg2.idl
│   │   │   │   │   ├── testgseg2.rc
│   │   │   │   │   └── testgseg2.rgs
│   │   │   │   ├── testsend/
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── testdlg.cpp
│   │   │   │   │   ├── testdlg.h
│   │   │   │   │   ├── testsend.cpp
│   │   │   │   │   ├── testsend.dsp
│   │   │   │   │   ├── testsend.idl
│   │   │   │   │   ├── testsend.rc
│   │   │   │   │   └── testsend.rgs
│   │   │   │   ├── testtve2/
│   │   │   │   │   ├── anncexamp.cpp
│   │   │   │   │   ├── anncexamp.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── testdlg.cpp
│   │   │   │   │   ├── testdlg.h
│   │   │   │   │   ├── testtve2.cpp
│   │   │   │   │   ├── testtve2.dsp
│   │   │   │   │   ├── testtve2.idl
│   │   │   │   │   ├── testtve2.rc
│   │   │   │   │   └── testtve2.rgs
│   │   │   │   ├── tvetreeview/
│   │   │   │   │   ├── bmpimagee.bmp
│   │   │   │   │   ├── bmpimageep.bmp
│   │   │   │   │   ├── bmpimageeq.bmp
│   │   │   │   │   ├── bmpimageeqt.bmp
│   │   │   │   │   ├── bmpimageet.bmp
│   │   │   │   │   ├── bmpimagem.bmp
│   │   │   │   │   ├── bmpimagemt.bmp
│   │   │   │   │   ├── bmpimager.bmp
│   │   │   │   │   ├── bmpimagert.bmp
│   │   │   │   │   ├── bmpimages.bmp
│   │   │   │   │   ├── bmpimageselecttuned.bmp
│   │   │   │   │   ├── bmpimagest.bmp
│   │   │   │   │   ├── bmpimaget.bmp
│   │   │   │   │   ├── bmpimagett.bmp
│   │   │   │   │   ├── bmpimagettuned.bmp
│   │   │   │   │   ├── bmpimagev.bmp
│   │   │   │   │   ├── bmpimagevt.bmp
│   │   │   │   │   ├── bmpselect.bmp
│   │   │   │   │   ├── bmptree.bmp
│   │   │   │   │   ├── isotime.cpp
│   │   │   │   │   ├── isotime.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.mak
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── resource.hm
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── tveevents.cpp
│   │   │   │   │   ├── tvetree.cpp
│   │   │   │   │   ├── tvetree.h
│   │   │   │   │   ├── tvetree.rgs
│   │   │   │   │   ├── tvetreeeviewps.dev
│   │   │   │   │   ├── tvetreegen.cpp
│   │   │   │   │   ├── tvetreepp.cpp
│   │   │   │   │   ├── tvetreepp.h
│   │   │   │   │   ├── tvetreepp.rgs
│   │   │   │   │   ├── tvetreeppage.cpp
│   │   │   │   │   ├── tvetreeppage.h
│   │   │   │   │   ├── tvetreeppage.rgs
│   │   │   │   │   ├── tvetreeview.cpp
│   │   │   │   │   ├── tvetreeview.def
│   │   │   │   │   ├── tvetreeview.dsp
│   │   │   │   │   ├── tvetreeview.idl
│   │   │   │   │   ├── tvetreeview.rc
│   │   │   │   │   ├── tvetreeviewcp.h
│   │   │   │   │   ├── tvetreeviewmak.dsp
│   │   │   │   │   ├── tvetreeviewps.def
│   │   │   │   │   ├── tvetreeviewps.mk
│   │   │   │   │   ├── tveviewenhancement.cpp
│   │   │   │   │   ├── tveviewenhancement.h
│   │   │   │   │   ├── tveviewenhancement.rgs
│   │   │   │   │   ├── tveviewequeue.cpp
│   │   │   │   │   ├── tveviewequeue.h
│   │   │   │   │   ├── tveviewequeue.rgs
│   │   │   │   │   ├── tveviewfile.cpp
│   │   │   │   │   ├── tveviewfile.h
│   │   │   │   │   ├── tveviewfile.rgs
│   │   │   │   │   ├── tveviewmcastmng.cpp
│   │   │   │   │   ├── tveviewmcastmng.h
│   │   │   │   │   ├── tveviewmcastmng.rgs
│   │   │   │   │   ├── tveviewservice.cpp
│   │   │   │   │   ├── tveviewservice.h
│   │   │   │   │   ├── tveviewservice.rgs
│   │   │   │   │   ├── tveviewsupervisor.cpp
│   │   │   │   │   ├── tveviewsupervisor.h
│   │   │   │   │   ├── tveviewsupervisor.rgs
│   │   │   │   │   ├── tveviewtrack.cpp
│   │   │   │   │   ├── tveviewtrack.h
│   │   │   │   │   ├── tveviewtrack.rgs
│   │   │   │   │   ├── tveviewtrigger.cpp
│   │   │   │   │   ├── tveviewtrigger.h
│   │   │   │   │   ├── tveviewtrigger.rgs
│   │   │   │   │   ├── tveviewvariation.cpp
│   │   │   │   │   ├── tveviewvariation.h
│   │   │   │   │   └── tveviewvariation.rgs
│   │   │   │   ├── tveviewer/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.mak
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── tvecontainer.cpp
│   │   │   │   │   ├── tvecontainer.h
│   │   │   │   │   ├── tveevents.cpp
│   │   │   │   │   ├── tveview.bmp
│   │   │   │   │   ├── tveview.cpp
│   │   │   │   │   ├── tveview.h
│   │   │   │   │   ├── tveview.htm
│   │   │   │   │   ├── tveview.rgs
│   │   │   │   │   ├── tveviewer.cpp
│   │   │   │   │   ├── tveviewer.dsp
│   │   │   │   │   ├── tveviewer.idl
│   │   │   │   │   ├── tveviewer.rc
│   │   │   │   │   ├── tveviewer.rgs
│   │   │   │   │   ├── tveviewermak.dsp
│   │   │   │   │   ├── tveviewerps.def
│   │   │   │   │   ├── tveviewerps.mk
│   │   │   │   │   └── webevents.cpp
│   │   │   │   ├── vbtest1/
│   │   │   │   │   ├── tvetest.frm
│   │   │   │   │   ├── tvetest.vbp
│   │   │   │   │   └── tvetest.vbw
│   │   │   │   ├── vbtest2/
│   │   │   │   │   ├── vbtest2.frm
│   │   │   │   │   ├── vbtest2.frx
│   │   │   │   │   ├── vbtest2.vbp
│   │   │   │   │   └── vbtest2.vbw
│   │   │   │   ├── vbtestevents/
│   │   │   │   │   ├── testgseg.frm
│   │   │   │   │   ├── testgseg.vbp
│   │   │   │   │   └── testgseg.vbw
│   │   │   │   ├── vbtestsend/
│   │   │   │   │   ├── testsend/
│   │   │   │   │   │   ├── testsend1.frm
│   │   │   │   │   │   ├── testsend1.vbp
│   │   │   │   │   │   └── testsend1.vbw
│   │   │   │   │   └── testvbi/
│   │   │   │   │       ├── testvbi.frm
│   │   │   │   │       ├── testvbi.vbp
│   │   │   │   │       └── testvbi.vbw
│   │   │   │   ├── vbtesttree/
│   │   │   │   │   ├── vbtesttree.exe
│   │   │   │   │   ├── vbtesttree.frm
│   │   │   │   │   ├── vbtesttree.vbp
│   │   │   │   │   └── vbtesttree.vbw
│   │   │   │   ├── vbtesttrigger/
│   │   │   │   │   ├── testtrig.exe
│   │   │   │   │   ├── testtrig.frm
│   │   │   │   │   ├── testtrig.frx
│   │   │   │   │   ├── testtrig.vbp
│   │   │   │   │   └── testtrig.vbw
│   │   │   │   ├── vbtesttve/
│   │   │   │   │   ├── testtve.frm
│   │   │   │   │   ├── testtve.vbp
│   │   │   │   │   └── testtve.vbw
│   │   │   │   ├── dirs
│   │   │   │   └── readme.txt
│   │   │   ├── tvband/
│   │   │   │   ├── bandobjs.cpp
│   │   │   │   ├── clsfact.cpp
│   │   │   │   ├── clsfact.h
│   │   │   │   ├── globals.h
│   │   │   │   ├── guid.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── tvband.cpp
│   │   │   │   ├── tvband.def
│   │   │   │   └── tvband.h
│   │   │   ├── addtobuild.txt
│   │   │   ├── buildnotes.txt
│   │   │   ├── dirs
│   │   │   └── updatedrop.bat
│   │   ├── util/
│   │   │   ├── clock/
│   │   │   │   ├── code/
│   │   │   │   │   ├── clock.cpp
│   │   │   │   │   ├── clock.def
│   │   │   │   │   ├── clock.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── readme.now
│   │   │   │   │   └── sources
│   │   │   │   └── makefile
│   │   │   └── makefile
│   │   ├── wav/
│   │   │   ├── audio/
│   │   │   │   ├── audpropi/
│   │   │   │   │   ├── audpropi.cpp
│   │   │   │   │   ├── audpropi.h
│   │   │   │   │   ├── audpropi.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── res.h
│   │   │   │   │   └── sources
│   │   │   │   ├── dsndcap/
│   │   │   │   │   ├── filter/
│   │   │   │   │   │   ├── decg711.h
│   │   │   │   │   │   ├── dsc.cpp
│   │   │   │   │   │   ├── dsc.h
│   │   │   │   │   │   ├── dscenum.cpp
│   │   │   │   │   │   ├── dscfiltr.cpp
│   │   │   │   │   │   ├── dscfiltr.h
│   │   │   │   │   │   ├── dscinpin.cpp
│   │   │   │   │   │   ├── dscoutpin.cpp
│   │   │   │   │   │   ├── dshowaec.idl
│   │   │   │   │   │   ├── encg711.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── silence.cpp
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   │   └── stdafx.h
│   │   │   │   │   ├── test/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── testapp.cpp
│   │   │   │   │   └── dirs
│   │   │   │   ├── eq/
│   │   │   │   │   ├── eqfilt.cpp
│   │   │   │   │   ├── eqfilt.def
│   │   │   │   │   ├── eqocx.h
│   │   │   │   │   ├── eqprop.cpp
│   │   │   │   │   ├── eqprop.h
│   │   │   │   │   ├── eqprop.rc
│   │   │   │   │   ├── fft.cpp
│   │   │   │   │   ├── fft.h
│   │   │   │   │   ├── ieqfilt.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── testfft.cpp
│   │   │   │   ├── nullwave/
│   │   │   │   │   ├── bsicaud.cpp
│   │   │   │   │   ├── bsicaud.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   ├── nullwave.def
│   │   │   │   │   ├── nullwave.reg
│   │   │   │   │   ├── nwaveout.cpp
│   │   │   │   │   ├── nwaveout.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── wavefake.c
│   │   │   │   │   └── wavefake.h
│   │   │   │   ├── qksaud/
│   │   │   │   │   ├── audinmix.cpp
│   │   │   │   │   ├── basicaud.cpp
│   │   │   │   │   ├── ksaudtop.cpp
│   │   │   │   │   ├── ksaudtop.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── qksaud.cpp
│   │   │   │   │   ├── qksaud.def
│   │   │   │   │   ├── qksaud.h
│   │   │   │   │   ├── qksaud.rc
│   │   │   │   │   ├── qksaud_dll.inf
│   │   │   │   │   ├── qksaud_q.inf
│   │   │   │   │   ├── reg_qksaud.inf
│   │   │   │   │   ├── reg_quartz.inf
│   │   │   │   │   └── sources
│   │   │   │   ├── test/
│   │   │   │   │   ├── ramp/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── passthru.c
│   │   │   │   │   │   ├── rampout.c
│   │   │   │   │   │   └── ramptest.c
│   │   │   │   │   ├── twavein/
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── makefile.inc
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   ├── sink.cpp
│   │   │   │   │   │   ├── sink.h
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── stmenu.rc
│   │   │   │   │   │   ├── tests.cpp
│   │   │   │   │   │   ├── twavein.cpp
│   │   │   │   │   │   ├── twavein.def
│   │   │   │   │   │   ├── twavein.h
│   │   │   │   │   │   ├── twavein.ico
│   │   │   │   │   │   └── twavein.rc
│   │   │   │   │   └── twaveout/
│   │   │   │   │       ├── 16m11.wav
│   │   │   │   │       ├── 8m11.wav
│   │   │   │   │       ├── 8m22.wav
│   │   │   │   │       ├── makefile
│   │   │   │   │       ├── makefile.inc
│   │   │   │   │       ├── shell.cpp
│   │   │   │   │       ├── shell.def
│   │   │   │   │       ├── sources
│   │   │   │   │       ├── twaveout.cpp
│   │   │   │   │       ├── twaveout.h
│   │   │   │   │       ├── twaveout.ico
│   │   │   │   │       ├── twaveout.rc
│   │   │   │   │       ├── twfilter.cpp
│   │   │   │   │       ├── twomenu.rc
│   │   │   │   │       ├── twpin.cpp
│   │   │   │   │       └── twtests.cpp
│   │   │   │   ├── wavein/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pins.cpp
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── wavein.cpp
│   │   │   │   │   ├── wavein.def
│   │   │   │   │   ├── wavein.h
│   │   │   │   │   ├── wavein.rc
│   │   │   │   │   └── wavein.reg
│   │   │   │   ├── waveout/
│   │   │   │   │   ├── audprop.cpp
│   │   │   │   │   ├── audprop.h
│   │   │   │   │   ├── audprop.rc
│   │   │   │   │   ├── basicaud.cpp
│   │   │   │   │   ├── basicaud.h
│   │   │   │   │   ├── dsr.cpp
│   │   │   │   │   ├── dsr.h
│   │   │   │   │   ├── dsrender.reg
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── midif.h
│   │   │   │   │   ├── midiout.cpp
│   │   │   │   │   ├── midiout.h
│   │   │   │   │   ├── passthru.cpp
│   │   │   │   │   ├── passthru.h
│   │   │   │   │   ├── slave.cpp
│   │   │   │   │   ├── slave.h
│   │   │   │   │   ├── sounddev.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── wave.cpp
│   │   │   │   │   ├── wave.h
│   │   │   │   │   ├── waveclk.cpp
│   │   │   │   │   ├── waveclk.h
│   │   │   │   │   ├── waveout.cpp
│   │   │   │   │   ├── waveout.def
│   │   │   │   │   └── waveout.h
│   │   │   │   ├── dirs
│   │   │   │   └── makefile
│   │   │   └── dirs
│   │   ├── xmlgraph/
│   │   │   ├── ball.xgr
│   │   │   ├── ball2.xgr
│   │   │   ├── chimes.xgr
│   │   │   ├── makefile
│   │   │   ├── qxmlhelp.h
│   │   │   ├── sources
│   │   │   ├── xmlgraph.cpp
│   │   │   ├── xmlgraph.def
│   │   │   ├── xmlgraph.h
│   │   │   └── xmlgraph.reg
│   │   ├── dirs
│   │   └── makefile
│   ├── filters.ks/
│   │   ├── bdaplugin/
│   │   │   ├── bdaca.cpp
│   │   │   ├── bdaca.h
│   │   │   ├── bdademod.cpp
│   │   │   ├── bdademod.h
│   │   │   ├── bdafreq.cpp
│   │   │   ├── bdafreq.h
│   │   │   ├── bdaplgin.cpp
│   │   │   ├── bdaplgin.def
│   │   │   ├── bdaplgin.h
│   │   │   ├── bdaplgin.rc
│   │   │   ├── bdarcvr.idl
│   │   │   ├── bdasignl.cpp
│   │   │   ├── bdasignl.h
│   │   │   ├── bdatopgy.cpp
│   │   │   ├── bdatopgy.h
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── dbgpages/
│   │   │   ├── dbgpages.cpp
│   │   │   ├── dbgpages.def
│   │   │   ├── dbgpages.h
│   │   │   ├── dbgpages.rc
│   │   │   ├── dbgpipes.cpp
│   │   │   ├── makefile
│   │   │   ├── prxpipe.cpp
│   │   │   ├── prxpipe.h
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── drvstubs/
│   │   │   ├── msmid32/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── drvproc.c
│   │   │   │   ├── makefile
│   │   │   │   ├── middrv.c
│   │   │   │   ├── moddrv.c
│   │   │   │   ├── msmid32.def
│   │   │   │   ├── msmid32.rc
│   │   │   │   └── sources
│   │   │   ├── mswav32/
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── drvproc.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mswav32.def
│   │   │   │   ├── mswav32.rc
│   │   │   │   ├── private.h
│   │   │   │   ├── sources
│   │   │   │   ├── widdrv.c
│   │   │   │   └── woddrv.c
│   │   │   ├── dirs
│   │   │   └── oemsetup.inf
│   │   ├── dvdplay/
│   │   │   ├── res/
│   │   │   │   ├── aboutf.bmp
│   │   │   │   ├── aboutu.bmp
│   │   │   │   ├── aud.bmp
│   │   │   │   ├── auf.bmp
│   │   │   │   ├── auu.bmp
│   │   │   │   ├── downd.bmp
│   │   │   │   ├── downf.bmp
│   │   │   │   ├── downu.bmp
│   │   │   │   ├── downx.bmp
│   │   │   │   ├── dvdplay.ico
│   │   │   │   ├── dvdplay.rc2
│   │   │   │   ├── ejd.bmp
│   │   │   │   ├── ejf.bmp
│   │   │   │   ├── eju.bmp
│   │   │   │   ├── fastfd.bmp
│   │   │   │   ├── fastff.bmp
│   │   │   │   ├── fastfu.bmp
│   │   │   │   ├── fastrd.bmp
│   │   │   │   ├── fastrf.bmp
│   │   │   │   ├── fastru.bmp
│   │   │   │   ├── fsd.bmp
│   │   │   │   ├── fsf.bmp
│   │   │   │   ├── fsu.bmp
│   │   │   │   ├── hd.bmp
│   │   │   │   ├── hu.bmp
│   │   │   │   ├── hx.bmp
│   │   │   │   ├── leftd.bmp
│   │   │   │   ├── leftf.bmp
│   │   │   │   ├── leftu.bmp
│   │   │   │   ├── leftx.bmp
│   │   │   │   ├── paused.bmp
│   │   │   │   ├── pausef.bmp
│   │   │   │   ├── pauseu.bmp
│   │   │   │   ├── playd.bmp
│   │   │   │   ├── playf.bmp
│   │   │   │   ├── playu.bmp
│   │   │   │   ├── rightd.bmp
│   │   │   │   ├── rightf.bmp
│   │   │   │   ├── rightu.bmp
│   │   │   │   ├── rightx.bmp
│   │   │   │   ├── stopd.bmp
│   │   │   │   ├── stopf.bmp
│   │   │   │   ├── stopu.bmp
│   │   │   │   ├── upd.bmp
│   │   │   │   ├── upf.bmp
│   │   │   │   ├── upu.bmp
│   │   │   │   ├── upx.bmp
│   │   │   │   ├── vfastfd.bmp
│   │   │   │   ├── vfastff.bmp
│   │   │   │   ├── vfastfu.bmp
│   │   │   │   ├── vfastrd.bmp
│   │   │   │   ├── vfastrf.bmp
│   │   │   │   └── vfastru.bmp
│   │   │   ├── admindlg.cpp
│   │   │   ├── admindlg.h
│   │   │   ├── admlogin.cpp
│   │   │   ├── admlogin.h
│   │   │   ├── audiolan.cpp
│   │   │   ├── audiolan.h
│   │   │   ├── dvdevcod.h
│   │   │   ├── dvdplay.cpp
│   │   │   ├── dvdplay.h
│   │   │   ├── dvdplay.rc
│   │   │   ├── dvdstub.cpp
│   │   │   ├── dvduidlg.cpp
│   │   │   ├── dvduidlg.h
│   │   │   ├── makefile
│   │   │   ├── makehelp.bat
│   │   │   ├── mediakey.cpp
│   │   │   ├── mediakey.h
│   │   │   ├── navmgr.cpp
│   │   │   ├── navmgr.h
│   │   │   ├── openfile.cpp
│   │   │   ├── openfile.h
│   │   │   ├── parenctl.cpp
│   │   │   ├── parenctl.h
│   │   │   ├── resource.h
│   │   │   ├── resource.hm
│   │   │   ├── setrate.cpp
│   │   │   ├── setrate.h
│   │   │   ├── sources
│   │   │   ├── srchchap.cpp
│   │   │   ├── srchchap.h
│   │   │   ├── srchtitl.cpp
│   │   │   ├── srchtitl.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── subtitle.cpp
│   │   │   ├── subtitle.h
│   │   │   ├── test.cpp
│   │   │   ├── test.h
│   │   │   ├── videowin.cpp
│   │   │   ├── videowin.h
│   │   │   ├── voladjst.cpp
│   │   │   └── voladjst.h
│   │   ├── dyndrvr/
│   │   │   ├── dyndrvr.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── encapi/
│   │   │   ├── baseapi.cpp
│   │   │   ├── baseapi.h
│   │   │   ├── encapi.def
│   │   │   ├── encapi.rc
│   │   │   ├── encmain.cpp
│   │   │   ├── makefile
│   │   │   ├── private.h
│   │   │   ├── sources
│   │   │   ├── videoenc.cpp
│   │   │   └── videoenc.h
│   │   ├── ipsink/
│   │   │   ├── adaptlst.c
│   │   │   ├── debug.h
│   │   │   ├── entity.c
│   │   │   ├── ipsink.cpp
│   │   │   ├── ipsink.def
│   │   │   ├── ipsink.h
│   │   │   ├── ipsink.rc
│   │   │   ├── ipuids.h
│   │   │   ├── makefile
│   │   │   ├── myconfig.c
│   │   │   ├── myconfig.h
│   │   │   ├── pch.h
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── wins.c
│   │   │   ├── wscntl.h
│   │   │   └── wsctrl.c
│   │   ├── ksbasaud/
│   │   │   ├── example.reg
│   │   │   ├── ksbasaud.cpp
│   │   │   ├── ksbasaud.def
│   │   │   ├── ksbasaud.h
│   │   │   ├── ksbasaud.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ksclockf/
│   │   │   ├── ksclockf.cpp
│   │   │   ├── ksclockf.def
│   │   │   ├── ksclockf.h
│   │   │   ├── ksclockf.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ksdata/
│   │   │   ├── ksdata.cpp
│   │   │   ├── ksdata.def
│   │   │   ├── ksdata.h
│   │   │   ├── ksdata.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ksfnspec/
│   │   │   ├── ksfnspec.cpp
│   │   │   ├── ksfnspec.def
│   │   │   ├── ksfnspec.h
│   │   │   ├── ksfnspec.rc
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── ksinterf/
│   │   │   ├── ksinterf.cpp
│   │   │   ├── ksinterf.def
│   │   │   ├── ksinterf.h
│   │   │   ├── ksinterf.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ksolay/
│   │   │   ├── example.c
│   │   │   ├── ksolay.cpp
│   │   │   ├── ksolay.def
│   │   │   ├── ksolay.h
│   │   │   ├── ksolay.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ksproxy/
│   │   │   ├── fmtchng.cpp
│   │   │   ├── ksalloc.cpp
│   │   │   ├── ksinpin.cpp
│   │   │   ├── ksiproxy.h
│   │   │   ├── ksoutpin.cpp
│   │   │   ├── kspipes.h
│   │   │   ├── ksproxy.cpp
│   │   │   ├── ksproxy.def
│   │   │   ├── ksproxy.rc
│   │   │   ├── ksutil.cpp
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── ksqmf/
│   │   │   ├── ksqmf.cpp
│   │   │   ├── ksqmf.def
│   │   │   ├── ksqmf.h
│   │   │   ├── ksqmf.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ksuser/
│   │   │   ├── guids.c
│   │   │   ├── ksuser.c
│   │   │   ├── ksuser.def
│   │   │   ├── ksuser.h
│   │   │   ├── ksuser.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── ksvpintf/
│   │   │   ├── ksvpintf.cpp
│   │   │   ├── ksvpintf.def
│   │   │   ├── ksvpintf.h
│   │   │   ├── ksvpintf.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── m2tscope/
│   │   │   ├── bytestrm.h
│   │   │   ├── icon1.ico
│   │   │   ├── list.h
│   │   │   ├── m2tscope.def
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── scope.cpp
│   │   │   ├── scope.h
│   │   │   ├── scope.rc
│   │   │   ├── sources
│   │   │   ├── trnsport.cpp
│   │   │   └── trnsport.h
│   │   ├── pinprop/
│   │   │   ├── kspprop.def
│   │   │   ├── ksprxmtd.cpp
│   │   │   ├── ksprxmtd.h
│   │   │   ├── makefile
│   │   │   ├── pinprop.cpp
│   │   │   ├── pinprop.def
│   │   │   ├── pinprop.h
│   │   │   ├── pinprop.mak
│   │   │   ├── pinprop.rc
│   │   │   └── sources
│   │   ├── streamci/
│   │   │   ├── ansi/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── unicode/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dirs
│   │   │   ├── sources.inc
│   │   │   ├── streamci.c
│   │   │   ├── streamci.def
│   │   │   ├── streamci.h
│   │   │   └── streamci.rc
│   │   ├── tests/
│   │   │   ├── enumcls/
│   │   │   │   ├── enumcls.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── inc/
│   │   │   │   ├── cppmemgr.h
│   │   │   │   ├── inimgr.h
│   │   │   │   ├── memgr.h
│   │   │   │   ├── mmtstver.h
│   │   │   │   ├── mmtstver.ver
│   │   │   │   ├── resmgr.h
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── tsabout.dlg
│   │   │   │   ├── tsdlg.h
│   │   │   │   ├── tsextern.h
│   │   │   │   ├── tsfind.dlg
│   │   │   │   ├── tsglobal.h
│   │   │   │   ├── tslog.dlg
│   │   │   │   ├── tslog.h
│   │   │   │   ├── tsmain.h
│   │   │   │   ├── tsrunset.dlg
│   │   │   │   ├── tsrunset.h
│   │   │   │   ├── tsseltst.dlg
│   │   │   │   ├── tsseltst.h
│   │   │   │   ├── tssetpth.dlg
│   │   │   │   ├── tssetpth.h
│   │   │   │   ├── tsstats.h
│   │   │   │   ├── tsstep.dlg
│   │   │   │   ├── tsstep.h
│   │   │   │   ├── tstshell.h
│   │   │   │   ├── tstshell.rc
│   │   │   │   └── waveutil.h
│   │   │   ├── iphone/
│   │   │   │   ├── adapters.c
│   │   │   │   ├── codebook.c
│   │   │   │   ├── common.h
│   │   │   │   ├── data.c
│   │   │   │   ├── data.h
│   │   │   │   ├── decode.c
│   │   │   │   ├── encode.c
│   │   │   │   ├── fast.h
│   │   │   │   ├── filters.c
│   │   │   │   ├── global.c
│   │   │   │   ├── iphone.h
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   ├── parm.h
│   │   │   │   ├── postfil.c
│   │   │   │   ├── prototyp.h
│   │   │   │   ├── qsize.h
│   │   │   │   ├── socket.c
│   │   │   │   └── sources
│   │   │   ├── midi/
│   │   │   │   ├── makefile
│   │   │   │   ├── play.c
│   │   │   │   ├── play.h
│   │   │   │   └── sources
│   │   │   ├── midiin/
│   │   │   │   ├── makefile
│   │   │   │   ├── midiin.c
│   │   │   │   └── sources
│   │   │   ├── midiperf/
│   │   │   │   ├── exe/
│   │   │   │   │   ├── circbuf.c
│   │   │   │   │   ├── display.h
│   │   │   │   │   ├── exectest.c
│   │   │   │   │   ├── filter.c
│   │   │   │   │   ├── filter.h
│   │   │   │   │   ├── globals.h
│   │   │   │   │   ├── instdata.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── midiperf.c
│   │   │   │   │   ├── midiperf.def
│   │   │   │   │   ├── midiperf.h
│   │   │   │   │   ├── midiperf.ico
│   │   │   │   │   ├── midiperf.rc
│   │   │   │   │   ├── midiperf.rcv
│   │   │   │   │   ├── midprfcb.c
│   │   │   │   │   ├── muldiv32.h
│   │   │   │   │   ├── perftest.c
│   │   │   │   │   ├── prefer.c
│   │   │   │   │   ├── prefer.h
│   │   │   │   │   ├── sources
│   │   │   │   │   └── worktest.c
│   │   │   │   ├── tstfiles/
│   │   │   │   │   ├── 10ms.mid
│   │   │   │   │   ├── 16ms.mid
│   │   │   │   │   ├── 2ms.mid
│   │   │   │   │   ├── 4ms.mid
│   │   │   │   │   └── 8ms.mid
│   │   │   │   └── dirs
│   │   │   ├── midirec/
│   │   │   │   ├── makefile
│   │   │   │   ├── midirec.c
│   │   │   │   └── sources
│   │   │   ├── pasystem/
│   │   │   │   ├── main.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── pinquery/
│   │   │   │   ├── makefile
│   │   │   │   ├── pinquery.c
│   │   │   │   └── sources
│   │   │   ├── play/
│   │   │   │   ├── makefile
│   │   │   │   ├── play.c
│   │   │   │   ├── play.h
│   │   │   │   └── sources
│   │   │   ├── strmtest/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── strmtest.c
│   │   │   ├── testlib/
│   │   │   │   ├── binres.c
│   │   │   │   ├── exact.c
│   │   │   │   ├── inistuff.c
│   │   │   │   ├── makefile
│   │   │   │   ├── resmgr.c
│   │   │   │   ├── sources
│   │   │   │   └── wavetool.c
│   │   │   ├── testmix/
│   │   │   │   ├── makefile
│   │   │   │   ├── msg00001.bin
│   │   │   │   ├── sources
│   │   │   │   ├── testmix.bmp
│   │   │   │   ├── testmix.c
│   │   │   │   ├── testmix.dlg
│   │   │   │   ├── testmix.h
│   │   │   │   ├── testmix.hlp
│   │   │   │   ├── testmix.hpj
│   │   │   │   ├── testmix.ico
│   │   │   │   ├── testmix.rc
│   │   │   │   ├── testmix.rcv
│   │   │   │   ├── testmix.res
│   │   │   │   └── testmix.rtf
│   │   │   ├── topotest/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── topotest.c
│   │   │   ├── tstshell/
│   │   │   │   ├── defdlg.h
│   │   │   │   ├── gmem.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── support.h
│   │   │   │   ├── text.c
│   │   │   │   ├── text.h
│   │   │   │   ├── toolbar.c
│   │   │   │   ├── toolbar.h
│   │   │   │   ├── tslog.c
│   │   │   │   ├── tsmain.c
│   │   │   │   ├── tsrunset.c
│   │   │   │   ├── tsseltst.c
│   │   │   │   ├── tssetpth.c
│   │   │   │   ├── tsstats.c
│   │   │   │   ├── tsstep.c
│   │   │   │   ├── wpf.c
│   │   │   │   └── wpf.h
│   │   │   ├── wavetest/
│   │   │   │   ├── dll/
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── wavecb.c
│   │   │   │   │   └── wavecb.def
│   │   │   │   ├── exe/
│   │   │   │   │   ├── addbuffr.c
│   │   │   │   │   ├── appport.h
│   │   │   │   │   ├── debug.c
│   │   │   │   │   ├── debug.h
│   │   │   │   │   ├── evil.ico
│   │   │   │   │   ├── exectest.c
│   │   │   │   │   ├── log.c
│   │   │   │   │   ├── long.wav
│   │   │   │   │   ├── long_d.wav
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── medium.wav
│   │   │   │   │   ├── medium_d.wav
│   │   │   │   │   ├── mmreg.ini
│   │   │   │   │   ├── muldiv32.h
│   │   │   │   │   ├── perf.c
│   │   │   │   │   ├── short.wav
│   │   │   │   │   ├── short_d.wav
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── thread.h
│   │   │   │   │   ├── wave.c
│   │   │   │   │   ├── wavein.c
│   │   │   │   │   ├── waveout.c
│   │   │   │   │   ├── wavetest.c
│   │   │   │   │   ├── wavetest.def
│   │   │   │   │   ├── wavetest.h
│   │   │   │   │   ├── wavetest.ico
│   │   │   │   │   ├── wavetest.rc
│   │   │   │   │   ├── wavetest.rcv
│   │   │   │   │   ├── waveutil.c
│   │   │   │   │   ├── wrappers.c
│   │   │   │   │   └── write.c
│   │   │   │   └── dirs
│   │   │   ├── xformtst/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── xformtst.c
│   │   │   └── dirs
│   │   ├── tvtuner/
│   │   │   ├── chanlist/
│   │   │   │   ├── china.rc
│   │   │   │   ├── country.rc
│   │   │   │   ├── czech.rc
│   │   │   │   ├── e_europe.rc
│   │   │   │   ├── fot.rc
│   │   │   │   ├── france.rc
│   │   │   │   ├── ireland.rc
│   │   │   │   ├── italy.rc
│   │   │   │   ├── japan.rc
│   │   │   │   ├── nz.rc
│   │   │   │   ├── oz.rc
│   │   │   │   ├── uk.rc
│   │   │   │   ├── unicable.rc
│   │   │   │   ├── usa.rc
│   │   │   │   └── w_europe.rc
│   │   │   ├── amkspin.cpp
│   │   │   ├── amkspin.h
│   │   │   ├── chanlist.cpp
│   │   │   ├── chanlist.h
│   │   │   ├── ctvtuner.cpp
│   │   │   ├── ctvtuner.h
│   │   │   ├── kssupp.h
│   │   │   ├── kstvtune.def
│   │   │   ├── makefile
│   │   │   ├── ptvtuner.cpp
│   │   │   ├── ptvtuner.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── tvtuner.cpp
│   │   │   ├── tvtuner.dsp
│   │   │   ├── tvtuner.h
│   │   │   ├── tvtuner.mak
│   │   │   └── tvtuner.rc
│   │   ├── vbiscope/
│   │   │   ├── icon1.ico
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── scope.cpp
│   │   │   ├── scope.def
│   │   │   ├── scope.h
│   │   │   ├── scope.rc
│   │   │   └── sources
│   │   ├── vbisurf/
│   │   │   ├── filter.cpp
│   │   │   ├── inpin.cpp
│   │   │   ├── makefile
│   │   │   ├── outpin.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── thread.cpp
│   │   │   ├── vbisurf.def
│   │   │   ├── vbisurf.dsp
│   │   │   ├── vbisurf.h
│   │   │   ├── vbisurf.rc
│   │   │   ├── vbisurf.reg
│   │   │   └── vpobj.cpp
│   │   ├── vfw/
│   │   │   ├── raytube/
│   │   │   │   ├── cap.cpp
│   │   │   │   ├── clsdrv.cpp
│   │   │   │   ├── clsdrv.h
│   │   │   │   ├── debug.h
│   │   │   │   ├── dlg.cpp
│   │   │   │   ├── dlg.h
│   │   │   │   ├── drvproc.cpp
│   │   │   │   ├── extin.cpp
│   │   │   │   ├── extin.h
│   │   │   │   ├── imgcls.cpp
│   │   │   │   ├── imgcls.h
│   │   │   │   ├── imgsize.h
│   │   │   │   ├── main.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── ntwdm.def
│   │   │   │   ├── page.cpp
│   │   │   │   ├── page.h
│   │   │   │   ├── pch.cpp
│   │   │   │   ├── pch.h
│   │   │   │   ├── raytube.rc
│   │   │   │   ├── raytube.rcv
│   │   │   │   ├── resource.h
│   │   │   │   ├── sheet.cpp
│   │   │   │   ├── sheet.h
│   │   │   │   ├── sources
│   │   │   │   ├── talk.cpp
│   │   │   │   ├── talk.h
│   │   │   │   ├── talkth.cpp
│   │   │   │   ├── talkth.h
│   │   │   │   ├── vfwext.cpp
│   │   │   │   ├── vfwimg.cpp
│   │   │   │   ├── vfwimg.h
│   │   │   │   ├── vidcap.ico
│   │   │   │   ├── videoin.cpp
│   │   │   │   ├── videoin.h
│   │   │   │   ├── vmsg.cpp
│   │   │   │   ├── wnd.cpp
│   │   │   │   └── wnd.h
│   │   │   └── dirs
│   │   ├── volctrl/
│   │   │   ├── makefile
│   │   │   ├── marshall.mak
│   │   │   ├── resource.h
│   │   │   ├── resrc1.h
│   │   │   ├── setdev.h
│   │   │   ├── setdev.idl
│   │   │   ├── sources
│   │   │   ├── volctrl.cpp
│   │   │   ├── volctrl.def
│   │   │   ├── volctrl.h
│   │   │   ├── volctrl.odl
│   │   │   ├── volctrl.rc
│   │   │   ├── volprop.cpp
│   │   │   └── volprop.h
│   │   ├── wdmcap/
│   │   │   ├── camera.cpp
│   │   │   ├── camera.h
│   │   │   ├── cextdev.cpp
│   │   │   ├── cextxprt.cpp
│   │   │   ├── compress.cpp
│   │   │   ├── compress.h
│   │   │   ├── ctmcdrdr.cpp
│   │   │   ├── drop.cpp
│   │   │   ├── drop.h
│   │   │   ├── dv_ffwd.ico
│   │   │   ├── dv_pause.ico
│   │   │   ├── dv_play.ico
│   │   │   ├── dv_rec.ico
│   │   │   ├── dv_rec_p.ico
│   │   │   ├── dv_rwnd.ico
│   │   │   ├── dv_stop.ico
│   │   │   ├── dv_stp_f.ico
│   │   │   ├── dv_stp_r.ico
│   │   │   ├── dv_stpej.ico
│   │   │   ├── dvcrpage.cpp
│   │   │   ├── dvcrpage.h
│   │   │   ├── edevintf.h
│   │   │   ├── ksdatav1.cpp
│   │   │   ├── ksdatav1.h
│   │   │   ├── ksdatav2.cpp
│   │   │   ├── ksdatav2.h
│   │   │   ├── ksdatava.cpp
│   │   │   ├── ksdatava.h
│   │   │   ├── ksdatavb.cpp
│   │   │   ├── ksdatavb.h
│   │   │   ├── kseditor.cpp
│   │   │   ├── kseditor.h
│   │   │   ├── kswdmcap.def
│   │   │   ├── makefile
│   │   │   ├── pcamera.cpp
│   │   │   ├── pcamera.h
│   │   │   ├── pch.h
│   │   │   ├── pformat.cpp
│   │   │   ├── pformat.h
│   │   │   ├── pprocamp.cpp
│   │   │   ├── pprocamp.h
│   │   │   ├── procamp.cpp
│   │   │   ├── procamp.h
│   │   │   ├── pviddec.cpp
│   │   │   ├── pviddec.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── viddec.cpp
│   │   │   ├── viddec.h
│   │   │   ├── wdmcap.cpp
│   │   │   ├── wdmcap.h
│   │   │   ├── wdmcap.mak
│   │   │   └── wdmcap.rc
│   │   ├── wdmcapgf/
│   │   │   ├── bldcapgf.cpp
│   │   │   ├── bldcapgf.h
│   │   │   ├── ccapobj.cpp
│   │   │   ├── ccapobj.h
│   │   │   ├── makefile
│   │   │   ├── pch.h
│   │   │   └── sources
│   │   ├── winlog/
│   │   │   ├── res/
│   │   │   │   ├── toolbar.bmp
│   │   │   │   ├── winlog.ico
│   │   │   │   ├── winlog.rc2
│   │   │   │   └── winlogdoc.ico
│   │   │   ├── cwinlog.aps
│   │   │   ├── cwinlog.cpp
│   │   │   ├── cwinlog.h
│   │   │   ├── cwinlog.rc
│   │   │   ├── cwinlogr.h
│   │   │   ├── cwinlogt.cpp
│   │   │   ├── mainfrm.cpp
│   │   │   ├── mainfrm.h
│   │   │   ├── readme.txt
│   │   │   ├── resource.h
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── winlog.aps
│   │   │   ├── winlog.clw
│   │   │   ├── winlog.cpp
│   │   │   ├── winlog.dsp
│   │   │   ├── winlog.dsw
│   │   │   ├── winlog.h
│   │   │   ├── winlog.ncb
│   │   │   ├── winlog.opt
│   │   │   ├── winlog.plg
│   │   │   ├── winlog.rc
│   │   │   ├── winlogdoc.cpp
│   │   │   ├── winlogdoc.h
│   │   │   ├── winlogview.cpp
│   │   │   └── winlogview.h
│   │   ├── xbar/
│   │   │   ├── amkspin.cpp
│   │   │   ├── amkspin.h
│   │   │   ├── kssupp.h
│   │   │   ├── ksxbar.def
│   │   │   ├── makefile
│   │   │   ├── ptvaudio.cpp
│   │   │   ├── ptvaudio.h
│   │   │   ├── pxbar.cpp
│   │   │   ├── pxbar.h
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── tvaudio.cpp
│   │   │   ├── tvaudio.h
│   │   │   ├── xbar.cpp
│   │   │   ├── xbar.dsp
│   │   │   ├── xbar.h
│   │   │   ├── xbar.mak
│   │   │   └── xbar.rc
│   │   ├── dirs
│   │   └── sources.inc
│   ├── filterus/
│   │   ├── avi/
│   │   │   ├── avidest/
│   │   │   │   └── test/
│   │   │   │       ├── srcfltr/
│   │   │   │       │   ├── _depend.old
│   │   │   │       │   ├── ball.cpp
│   │   │   │       │   ├── ball.def
│   │   │   │       │   ├── ball.h
│   │   │   │       │   ├── ball.reg
│   │   │   │       │   ├── ballprop.cpp
│   │   │   │       │   ├── ballprop.h
│   │   │   │       │   ├── ballprop.rc
│   │   │   │       │   ├── balluids.h
│   │   │   │       │   ├── fball.cpp
│   │   │   │       │   ├── fball.h
│   │   │   │       │   ├── makefile
│   │   │   │       │   └── resource.h
│   │   │   │       └── mkfile.c
│   │   │   ├── avimsr/
│   │   │   │   ├── test/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sink.cpp
│   │   │   │   │   ├── sink.h
│   │   │   │   │   ├── srctest.cpp
│   │   │   │   │   ├── srctest.h
│   │   │   │   │   ├── srctest.ico
│   │   │   │   │   ├── srctest.rc
│   │   │   │   │   ├── stmenu.rc
│   │   │   │   │   └── tests.cpp
│   │   │   │   ├── aviindex.cpp
│   │   │   │   ├── aviindex.h
│   │   │   │   ├── avimsr.cpp
│   │   │   │   ├── avimsr.def
│   │   │   │   ├── avimsr.doc
│   │   │   │   ├── avimsr.h
│   │   │   │   ├── avimsr.reg
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── avimux/
│   │   │   │   ├── alloc.cpp
│   │   │   │   ├── alloc.h
│   │   │   │   ├── avidest.cpp
│   │   │   │   ├── avidest.def
│   │   │   │   ├── avidest.h
│   │   │   │   ├── avidest.rc
│   │   │   │   ├── avidest.reg
│   │   │   │   ├── avispec.doc
│   │   │   │   ├── aviutil.h
│   │   │   │   ├── aviwrite.cpp
│   │   │   │   ├── aviwrite.h
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── control/
│   │   │   ├── effect/
│   │   │   │   ├── effect.cpp
│   │   │   │   ├── effect.def
│   │   │   │   ├── effect.h
│   │   │   │   ├── effect.reg
│   │   │   │   ├── effprop.cpp
│   │   │   │   ├── effprop.h
│   │   │   │   ├── effprop.rc
│   │   │   │   ├── ieffect.h
│   │   │   │   ├── makefile
│   │   │   │   └── resource.h
│   │   │   ├── textcont/
│   │   │   │   ├── makefile
│   │   │   │   ├── sample.txt
│   │   │   │   ├── textcont.cpp
│   │   │   │   ├── textcont.def
│   │   │   │   ├── textcont.h
│   │   │   │   └── textcont.reg
│   │   │   └── amprops.h
│   │   ├── core/
│   │   │   ├── filerend/
│   │   │   │   ├── filerend.cpp
│   │   │   │   ├── filerend.def
│   │   │   │   ├── filerend.h
│   │   │   │   ├── filerend.reg
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── msreader/
│   │   │   │   ├── alloc.cpp
│   │   │   │   ├── alloc.h
│   │   │   │   ├── basemsr.cpp
│   │   │   │   ├── basemsr.h
│   │   │   │   ├── makefile
│   │   │   │   ├── reader.cpp
│   │   │   │   ├── reader.h
│   │   │   │   ├── reccache.cpp
│   │   │   │   ├── reccache.h
│   │   │   │   └── sources
│   │   │   ├── multfile/
│   │   │   │   ├── makefile
│   │   │   │   ├── multfile.cpp
│   │   │   │   ├── multfile.def
│   │   │   │   ├── multfile.h
│   │   │   │   ├── multfile.reg
│   │   │   │   └── sources
│   │   │   ├── simpread/
│   │   │   │   ├── makefile
│   │   │   │   ├── simpread.cpp
│   │   │   │   ├── simpread.h
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── dexter/
│   │   │   ├── audmix/
│   │   │   │   ├── amextra2.cpp
│   │   │   │   ├── amextra2.h
│   │   │   │   ├── audmix.cpp
│   │   │   │   ├── audmix.def
│   │   │   │   ├── audmix.h
│   │   │   │   ├── audmix.rc
│   │   │   │   ├── inpin.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── mixfuncs.cpp
│   │   │   │   ├── outpin.cpp
│   │   │   │   ├── prop.cpp
│   │   │   │   ├── prop.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── setup.cpp
│   │   │   │   └── sources
│   │   │   ├── audpack/
│   │   │   │   ├── audpack.cpp
│   │   │   │   ├── audpack.def
│   │   │   │   ├── audpack.h
│   │   │   │   ├── audpack.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── prop.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── seek.cpp
│   │   │   │   ├── seek.h
│   │   │   │   └── sources
│   │   │   ├── audscrub/
│   │   │   │   ├── audscrub.cpp
│   │   │   │   ├── audscrub.def
│   │   │   │   ├── audscrub.dsp
│   │   │   │   └── audscrub.dsw
│   │   │   ├── black/
│   │   │   │   ├── black.cpp
│   │   │   │   ├── black.def
│   │   │   │   ├── black.h
│   │   │   │   ├── makefile
│   │   │   │   ├── prop.cpp
│   │   │   │   ├── prop.rc
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── dasource/
│   │   │   │   ├── danim.tlh
│   │   │   │   ├── danim.tli
│   │   │   │   ├── dasource.cpp
│   │   │   │   ├── dasource.def
│   │   │   │   ├── dasource.dsp
│   │   │   │   ├── dasource.dsw
│   │   │   │   ├── dasource.h
│   │   │   │   ├── dasource.rc
│   │   │   │   ├── dastream.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── msscript.ocx
│   │   │   │   ├── parser.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── resrc1.h
│   │   │   │   ├── script.htm
│   │   │   │   ├── scriptobj.cpp
│   │   │   │   ├── setup.cpp
│   │   │   │   └── sources
│   │   │   ├── dxt/
│   │   │   │   ├── blackkey/
│   │   │   │   │   ├── dxtmix.cpp
│   │   │   │   │   ├── dxtmix.h
│   │   │   │   │   ├── dxtmix.rgs
│   │   │   │   │   ├── dxtmixdll.cpp
│   │   │   │   │   ├── dxtmixdll.def
│   │   │   │   │   ├── dxtmixdll.dsp
│   │   │   │   │   ├── dxtmixdll.dsw
│   │   │   │   │   ├── dxtmixdll.idl
│   │   │   │   │   ├── dxtmixdll.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── bluekey/
│   │   │   │   │   ├── bluekeydll.cpp
│   │   │   │   │   ├── bluekeydll.def
│   │   │   │   │   ├── bluekeydll.dsp
│   │   │   │   │   ├── bluekeydll.dsw
│   │   │   │   │   ├── bluekeydll.h
│   │   │   │   │   ├── bluekeydll.idl
│   │   │   │   │   ├── bluekeydll.rc
│   │   │   │   │   ├── bluekeydll.tlb
│   │   │   │   │   ├── dxtblnd1.cpp
│   │   │   │   │   ├── dxtblnd1.h
│   │   │   │   │   ├── dxtblnd1.rgs
│   │   │   │   │   ├── dxtblnd1dll.h
│   │   │   │   │   ├── dxtblnd1dll.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── colfilter/
│   │   │   │   │   ├── colgen.cpp
│   │   │   │   │   ├── colgen.h
│   │   │   │   │   ├── colgen.rgs
│   │   │   │   │   ├── colgendll.cpp
│   │   │   │   │   ├── colgendll.def
│   │   │   │   │   ├── colgendll.dsp
│   │   │   │   │   ├── colgendll.dsw
│   │   │   │   │   ├── colgendll.idl
│   │   │   │   │   ├── colgendll.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── comp/
│   │   │   │   │   ├── alpha.cpp
│   │   │   │   │   ├── comp.cpp
│   │   │   │   │   ├── comp.h
│   │   │   │   │   ├── compdll.cpp
│   │   │   │   │   ├── compdll.def
│   │   │   │   │   ├── compdll.dsp
│   │   │   │   │   ├── compdll.dsw
│   │   │   │   │   ├── compdll.idl
│   │   │   │   │   ├── compdll.rc
│   │   │   │   │   ├── dxtalpha.rgs
│   │   │   │   │   ├── dxtcomp.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── cutter/
│   │   │   │   │   ├── cutter.cpp
│   │   │   │   │   ├── cutter.h
│   │   │   │   │   ├── cutter.rgs
│   │   │   │   │   ├── cutterdll.cpp
│   │   │   │   │   ├── cutterdll.def
│   │   │   │   │   ├── cutterdll.dsp
│   │   │   │   │   ├── cutterdll.dsw
│   │   │   │   │   ├── cutterdll.idl
│   │   │   │   │   ├── cutterdll.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── dxtenum/
│   │   │   │   │   ├── common.h
│   │   │   │   │   ├── dxtenum.cpp
│   │   │   │   │   ├── dxtenum.def
│   │   │   │   │   ├── dxtenum.rc
│   │   │   │   │   ├── dxtenum.rgs
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── vidfx1.cpp
│   │   │   │   │   ├── vidfx1.h
│   │   │   │   │   ├── vidfx2.cpp
│   │   │   │   │   └── vidfx2.h
│   │   │   │   ├── dxtwrap/
│   │   │   │   │   ├── dxt.cpp
│   │   │   │   │   ├── dxt.def
│   │   │   │   │   ├── dxt.h
│   │   │   │   │   ├── dxt.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── property.cpp
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── gray/
│   │   │   │   │   ├── gray.cpp
│   │   │   │   │   ├── gray.h
│   │   │   │   │   ├── gray.rgs
│   │   │   │   │   ├── graydll.cpp
│   │   │   │   │   ├── graydll.def
│   │   │   │   │   ├── graydll.dsp
│   │   │   │   │   ├── graydll.dsw
│   │   │   │   │   ├── graydll.idl
│   │   │   │   │   ├── graydll.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   ├── pip/
│   │   │   │   │   ├── pip.cpp
│   │   │   │   │   ├── pip.h
│   │   │   │   │   ├── pip.rgs
│   │   │   │   │   ├── pipdll.cpp
│   │   │   │   │   ├── pipdll.def
│   │   │   │   │   ├── pipdll.dsp
│   │   │   │   │   ├── pipdll.dsw
│   │   │   │   │   ├── pipdll.h
│   │   │   │   │   ├── pipdll.idl
│   │   │   │   │   ├── pipdll.rc
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   └── stdafx.h
│   │   │   │   └── dirs
│   │   │   ├── dxtjpegdll/
│   │   │   │   ├── dxtjpeg.cpp
│   │   │   │   ├── dxtjpeg.h
│   │   │   │   ├── dxtjpeg.rgs
│   │   │   │   ├── dxtjpegdll.cpp
│   │   │   │   ├── dxtjpegdll.def
│   │   │   │   ├── dxtjpegdll.dsp
│   │   │   │   ├── dxtjpegdll.dsw
│   │   │   │   ├── dxtjpegdll.idl
│   │   │   │   ├── dxtjpegdll.rc
│   │   │   │   ├── dxtjpegpp.cpp
│   │   │   │   ├── dxtjpegpp.h
│   │   │   │   ├── dxtjpegpp.rgs
│   │   │   │   ├── loadjpg.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── dxtkey/
│   │   │   │   ├── dxtkey.cpp
│   │   │   │   ├── dxtkey.h
│   │   │   │   ├── dxtkey.rgs
│   │   │   │   ├── dxtkeydll.cpp
│   │   │   │   ├── dxtkeydll.def
│   │   │   │   ├── dxtkeydll.idl
│   │   │   │   ├── dxtkeydll.rc
│   │   │   │   ├── dxtkeydll.tlb
│   │   │   │   ├── dxtkeypp.cpp
│   │   │   │   ├── dxtkeypp.h
│   │   │   │   ├── dxtkeypp.rgs
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── errlog/
│   │   │   │   └── cerrlog.h
│   │   │   ├── frc/
│   │   │   │   ├── frc.cpp
│   │   │   │   ├── frc.def
│   │   │   │   ├── frc.h
│   │   │   │   ├── frc.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── prop.cpp
│   │   │   │   ├── pthru.cpp
│   │   │   │   ├── pthru.h
│   │   │   │   ├── resource.h
│   │   │   │   └── sources
│   │   │   ├── gcache/
│   │   │   │   ├── gcacheman.cpp
│   │   │   │   ├── gcacheman.def
│   │   │   │   ├── gcacheman.dsp
│   │   │   │   ├── gcacheman.dsw
│   │   │   │   ├── gcacheman.rc
│   │   │   │   ├── gcachemanps.mk
│   │   │   │   ├── grfcache.cpp
│   │   │   │   ├── grfcache.h
│   │   │   │   ├── grfcache.rgs
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── idl/
│   │   │   │   ├── dexhelp.h
│   │   │   │   ├── makefile
│   │   │   │   ├── qeditint.idl
│   │   │   │   └── sources
│   │   │   ├── jpeglib/
│   │   │   │   ├── cderror.h
│   │   │   │   ├── cdjpeg.c
│   │   │   │   ├── cdjpeg.h
│   │   │   │   ├── cjpeg.c
│   │   │   │   ├── ckconfig.c
│   │   │   │   ├── djpeg.c
│   │   │   │   ├── example.c
│   │   │   │   ├── jcapimin.c
│   │   │   │   ├── jcapistd.c
│   │   │   │   ├── jccoefct.c
│   │   │   │   ├── jccolor.c
│   │   │   │   ├── jcdctmgr.c
│   │   │   │   ├── jchuff.c
│   │   │   │   ├── jchuff.h
│   │   │   │   ├── jcinit.c
│   │   │   │   ├── jcmainct.c
│   │   │   │   ├── jcmarker.c
│   │   │   │   ├── jcmaster.c
│   │   │   │   ├── jcomapi.c
│   │   │   │   ├── jconfig.h
│   │   │   │   ├── jcparam.c
│   │   │   │   ├── jcphuff.c
│   │   │   │   ├── jcprepct.c
│   │   │   │   ├── jcsample.c
│   │   │   │   ├── jctrans.c
│   │   │   │   ├── jdapimin.c
│   │   │   │   ├── jdapistd.c
│   │   │   │   ├── jdatadst.c
│   │   │   │   ├── jdatasrc.c
│   │   │   │   ├── jdcoefct.c
│   │   │   │   ├── jdcolor.c
│   │   │   │   ├── jdct.h
│   │   │   │   ├── jddctmgr.c
│   │   │   │   ├── jdhuff.c
│   │   │   │   ├── jdhuff.h
│   │   │   │   ├── jdinput.c
│   │   │   │   ├── jdmainct.c
│   │   │   │   ├── jdmarker.c
│   │   │   │   ├── jdmaster.c
│   │   │   │   ├── jdmerge.c
│   │   │   │   ├── jdphuff.c
│   │   │   │   ├── jdpostct.c
│   │   │   │   ├── jdsample.c
│   │   │   │   ├── jdtrans.c
│   │   │   │   ├── jerror.c
│   │   │   │   ├── jerror.h
│   │   │   │   ├── jfdctflt.c
│   │   │   │   ├── jfdctfst.c
│   │   │   │   ├── jfdctint.c
│   │   │   │   ├── jidctflt.c
│   │   │   │   ├── jidctfst.c
│   │   │   │   ├── jidctint.c
│   │   │   │   ├── jidctred.c
│   │   │   │   ├── jinclude.h
│   │   │   │   ├── jmemansi.c
│   │   │   │   ├── jmemdos.c
│   │   │   │   ├── jmemmac.c
│   │   │   │   ├── jmemmgr.c
│   │   │   │   ├── jmemname.c
│   │   │   │   ├── jmemnobs.c
│   │   │   │   ├── jmemsys.h
│   │   │   │   ├── jmorecfg.h
│   │   │   │   ├── jpegint.h
│   │   │   │   ├── jpeglib.h
│   │   │   │   ├── jpegtran.c
│   │   │   │   ├── jquant1.c
│   │   │   │   ├── jquant2.c
│   │   │   │   ├── jutils.c
│   │   │   │   ├── jversion.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mffst.c
│   │   │   │   ├── mfint.c
│   │   │   │   ├── mifst.c
│   │   │   │   ├── miint.c
│   │   │   │   ├── pffst.c
│   │   │   │   ├── pfint.c
│   │   │   │   ├── pifst.c
│   │   │   │   ├── piint.c
│   │   │   │   ├── rdbmp.c
│   │   │   │   ├── rdcolmap.c
│   │   │   │   ├── rdgif.c
│   │   │   │   ├── rdjpgcom.c
│   │   │   │   ├── rdppm.c
│   │   │   │   ├── rdrle.c
│   │   │   │   ├── rdswitch.c
│   │   │   │   ├── rdtarga.c
│   │   │   │   ├── s
│   │   │   │   ├── sources
│   │   │   │   ├── wrbmp.c
│   │   │   │   ├── wrgif.c
│   │   │   │   ├── wrjpgcom.c
│   │   │   │   ├── wrppm.c
│   │   │   │   ├── wrrle.c
│   │   │   │   └── wrtarga.c
│   │   │   ├── mediadet/
│   │   │   │   ├── dll.cpp
│   │   │   │   ├── dll.def
│   │   │   │   ├── makefile
│   │   │   │   ├── mediadet.cpp
│   │   │   │   ├── mediadet.h
│   │   │   │   ├── mediadetf.cpp
│   │   │   │   ├── setup.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── medloc/
│   │   │   │   ├── makefile
│   │   │   │   ├── medialoc.cpp
│   │   │   │   ├── medialoc.h
│   │   │   │   ├── medialoc.rgs
│   │   │   │   ├── medloc.cpp
│   │   │   │   ├── medloc.def
│   │   │   │   ├── medloc.dsp
│   │   │   │   ├── medloc.dsw
│   │   │   │   ├── medloc.rc
│   │   │   │   ├── medloc.rgs
│   │   │   │   ├── medlocps.def
│   │   │   │   ├── medlocps.mk
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── msgrab/
│   │   │   │   ├── makefile
│   │   │   │   ├── msgrab.cpp
│   │   │   │   ├── msgrab.def
│   │   │   │   ├── msgrab.h
│   │   │   │   └── sources
│   │   │   ├── qedit/
│   │   │   │   ├── cutter.rgs
│   │   │   │   ├── dxtalpha.rgs
│   │   │   │   ├── dxtcomp.rgs
│   │   │   │   ├── makefile
│   │   │   │   ├── medialoc.rgs
│   │   │   │   ├── medloc.rgs
│   │   │   │   ├── qedit.cpp
│   │   │   │   ├── qedit.def
│   │   │   │   ├── qedit.rc
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   ├── qedwipes/
│   │   │   │   ├── masks/
│   │   │   │   │   ├── mask1.jpg
│   │   │   │   │   ├── mask101.jpg
│   │   │   │   │   ├── mask102.jpg
│   │   │   │   │   ├── mask103.jpg
│   │   │   │   │   ├── mask104.jpg
│   │   │   │   │   ├── mask107.jpg
│   │   │   │   │   ├── mask108.jpg
│   │   │   │   │   ├── mask111.jpg
│   │   │   │   │   ├── mask112.jpg
│   │   │   │   │   ├── mask113.jpg
│   │   │   │   │   ├── mask114.jpg
│   │   │   │   │   ├── mask119.jpg
│   │   │   │   │   ├── mask120.jpg
│   │   │   │   │   ├── mask121.jpg
│   │   │   │   │   ├── mask122.jpg
│   │   │   │   │   ├── mask123.jpg
│   │   │   │   │   ├── mask124.jpg
│   │   │   │   │   ├── mask125.jpg
│   │   │   │   │   ├── mask127.jpg
│   │   │   │   │   ├── mask128.jpg
│   │   │   │   │   ├── mask129.jpg
│   │   │   │   │   ├── mask130.jpg
│   │   │   │   │   ├── mask131.jpg
│   │   │   │   │   ├── mask2.jpg
│   │   │   │   │   ├── mask201.jpg
│   │   │   │   │   ├── mask202.jpg
│   │   │   │   │   ├── mask205.jpg
│   │   │   │   │   ├── mask206.jpg
│   │   │   │   │   ├── mask207.jpg
│   │   │   │   │   ├── mask21.jpg
│   │   │   │   │   ├── mask211.jpg
│   │   │   │   │   ├── mask212.jpg
│   │   │   │   │   ├── mask213.jpg
│   │   │   │   │   ├── mask214.jpg
│   │   │   │   │   ├── mask22.jpg
│   │   │   │   │   ├── mask221.jpg
│   │   │   │   │   ├── mask222.jpg
│   │   │   │   │   ├── mask225.jpg
│   │   │   │   │   ├── mask226.jpg
│   │   │   │   │   ├── mask227.jpg
│   │   │   │   │   ├── mask228.jpg
│   │   │   │   │   ├── mask23.jpg
│   │   │   │   │   ├── mask231.jpg
│   │   │   │   │   ├── mask232.jpg
│   │   │   │   │   ├── mask235.jpg
│   │   │   │   │   ├── mask236.jpg
│   │   │   │   │   ├── mask24.jpg
│   │   │   │   │   ├── mask241.jpg
│   │   │   │   │   ├── mask245.jpg
│   │   │   │   │   ├── mask246.jpg
│   │   │   │   │   ├── mask251.jpg
│   │   │   │   │   ├── mask252.jpg
│   │   │   │   │   ├── mask261.jpg
│   │   │   │   │   ├── mask262.jpg
│   │   │   │   │   ├── mask263.jpg
│   │   │   │   │   ├── mask264.jpg
│   │   │   │   │   ├── mask3.jpg
│   │   │   │   │   ├── mask301.jpg
│   │   │   │   │   ├── mask302.jpg
│   │   │   │   │   ├── mask303.jpg
│   │   │   │   │   ├── mask310.jpg
│   │   │   │   │   ├── mask311.jpg
│   │   │   │   │   ├── mask320.jpg
│   │   │   │   │   ├── mask322.jpg
│   │   │   │   │   ├── mask324.jpg
│   │   │   │   │   ├── mask326.jpg
│   │   │   │   │   ├── mask328.jpg
│   │   │   │   │   ├── mask340.jpg
│   │   │   │   │   ├── mask342.jpg
│   │   │   │   │   ├── mask344.jpg
│   │   │   │   │   ├── mask345.jpg
│   │   │   │   │   ├── mask350.jpg
│   │   │   │   │   ├── mask352.jpg
│   │   │   │   │   ├── mask41.jpg
│   │   │   │   │   ├── mask43.jpg
│   │   │   │   │   ├── mask44.jpg
│   │   │   │   │   ├── mask45.jpg
│   │   │   │   │   ├── mask47.jpg
│   │   │   │   │   ├── mask48.jpg
│   │   │   │   │   ├── mask5.jpg
│   │   │   │   │   ├── mask61.jpg
│   │   │   │   │   ├── mask62.jpg
│   │   │   │   │   ├── mask65.jpg
│   │   │   │   │   ├── mask66.jpg
│   │   │   │   │   ├── mask7.jpg
│   │   │   │   │   ├── mask71.jpg
│   │   │   │   │   ├── mask72.jpg
│   │   │   │   │   ├── mask73.jpg
│   │   │   │   │   ├── mask74.jpg
│   │   │   │   │   └── mask8.jpg
│   │   │   │   ├── makefile
│   │   │   │   ├── qedwipes.cpp
│   │   │   │   ├── qedwipes.def
│   │   │   │   ├── qedwipes.rc
│   │   │   │   └── sources
│   │   │   ├── queue/
│   │   │   │   ├── makefile
│   │   │   │   ├── queue.cpp
│   │   │   │   ├── queue.def
│   │   │   │   ├── queue.h
│   │   │   │   └── sources
│   │   │   ├── render/
│   │   │   │   ├── deadpool.cpp
│   │   │   │   ├── deadpool.h
│   │   │   │   ├── dexhelp.cpp
│   │   │   │   ├── dexhelp.h
│   │   │   │   ├── grid.cpp
│   │   │   │   ├── grid.h
│   │   │   │   ├── irendeng.h
│   │   │   │   ├── makefile
│   │   │   │   ├── rencache.cpp
│   │   │   │   ├── rendeng.cpp
│   │   │   │   ├── rendeng.rgs
│   │   │   │   ├── render.cpp
│   │   │   │   ├── render.def
│   │   │   │   ├── render.dsp
│   │   │   │   ├── render.dsw
│   │   │   │   ├── render.rc
│   │   │   │   ├── renderps.def
│   │   │   │   ├── renderps.mk
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── srender.cpp
│   │   │   │   ├── srender.rgs
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── resize/
│   │   │   │   ├── makefile
│   │   │   │   ├── prop.cpp
│   │   │   │   ├── prop.rc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stretch.cpp
│   │   │   │   ├── stretch.def
│   │   │   │   ├── stretch.h
│   │   │   │   └── stretchc.cpp
│   │   │   ├── shotb/
│   │   │   │   ├── ishotb.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── research.cpp
│   │   │   │   ├── research.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── setup.cpp
│   │   │   │   ├── shotb.cpp
│   │   │   │   ├── shotb.def
│   │   │   │   ├── shotb.dsp
│   │   │   │   ├── shotb.dsw
│   │   │   │   ├── shotb.h
│   │   │   │   ├── shotb.rc
│   │   │   │   ├── shotb.txt
│   │   │   │   ├── shotpp.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── silence/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── silence.cpp
│   │   │   │   ├── silence.def
│   │   │   │   ├── silence.h
│   │   │   │   ├── silence.rc
│   │   │   │   └── sources
│   │   │   ├── sqcdest/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── sqcdest.cpp
│   │   │   │   ├── sqcdest.def
│   │   │   │   └── sqcdest.h
│   │   │   ├── sr/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── sr.cpp
│   │   │   │   ├── sr.def
│   │   │   │   └── sr.h
│   │   │   ├── stillvid/
│   │   │   │   ├── loadgif.h
│   │   │   │   ├── loadgif2.cpp
│   │   │   │   ├── loadjpg.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── ourtgafile.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stillvid.cpp
│   │   │   │   ├── stillvid.h
│   │   │   │   ├── stilprop.cpp
│   │   │   │   ├── stilprop.h
│   │   │   │   ├── stilprop.rc
│   │   │   │   └── stilvid.def
│   │   │   ├── switch/
│   │   │   │   ├── inpin.cpp
│   │   │   │   ├── makefile
│   │   │   │   ├── outpin.cpp
│   │   │   │   ├── setup.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── switch.cpp
│   │   │   │   ├── switch.def
│   │   │   │   ├── switch.h
│   │   │   │   └── worker.cpp
│   │   │   ├── tldb/
│   │   │   │   ├── makefile
│   │   │   │   ├── setup.cpp
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── tldb.cpp
│   │   │   │   ├── tldb.def
│   │   │   │   ├── tldb.dsp
│   │   │   │   ├── tldb.h
│   │   │   │   ├── tldbcomp.cpp
│   │   │   │   ├── tldbfx.cpp
│   │   │   │   ├── tldbfxbl.cpp
│   │   │   │   ├── tldbgroup.cpp
│   │   │   │   ├── tldbhelp.cpp
│   │   │   │   ├── tldbnode.cpp
│   │   │   │   ├── tldbobj.cpp
│   │   │   │   ├── tldbsrc.cpp
│   │   │   │   ├── tldbtnbl.cpp
│   │   │   │   ├── tldbtran.cpp
│   │   │   │   └── tldbtrck.cpp
│   │   │   ├── util/
│   │   │   │   ├── conv.cxx
│   │   │   │   ├── dexmisc.cpp
│   │   │   │   ├── filfuncs.cpp
│   │   │   │   ├── filfuncs.h
│   │   │   │   ├── perf_defs.h
│   │   │   │   └── wmkeystuff.h
│   │   │   ├── xmltl/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── varyprop.cpp
│   │   │   │   ├── varyprop.h
│   │   │   │   ├── xml2dex.cpp
│   │   │   │   ├── xml2dex.def
│   │   │   │   ├── xml2dex.h
│   │   │   │   ├── xml2dex.rc
│   │   │   │   ├── xml2dex.rgs
│   │   │   │   ├── xmldom.h
│   │   │   │   ├── xmltl.cpp
│   │   │   │   ├── xmltl.h
│   │   │   │   ├── xtlload.cpp
│   │   │   │   ├── xtlload.h
│   │   │   │   └── xtlload.reg
│   │   │   ├── dexter.doc
│   │   │   ├── dirs
│   │   │   ├── todo.doc
│   │   │   └── todo.txt
│   │   ├── editlist/
│   │   │   ├── editlist.cpp
│   │   │   ├── editlist.def
│   │   │   ├── editlist.h
│   │   │   ├── editlist.reg
│   │   │   ├── makefile
│   │   │   └── samp.els
│   │   ├── metronom/
│   │   │   ├── makefile
│   │   │   ├── metronom.cpp
│   │   │   ├── metronom.def
│   │   │   ├── metronom.dsp
│   │   │   ├── metronom.dsw
│   │   │   ├── metronom.h
│   │   │   ├── metronom.rc
│   │   │   ├── metronom.reg
│   │   │   ├── readme.txt
│   │   │   └── sources
│   │   ├── midi/
│   │   │   ├── dmusic/
│   │   │   │   ├── dmlink.cpp
│   │   │   │   ├── dmlink.def
│   │   │   │   ├── dmlink.dsp
│   │   │   │   ├── dmlink.dsw
│   │   │   │   ├── dmlink.h
│   │   │   │   ├── dmlink.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── todo.txt
│   │   │   ├── midiin/
│   │   │   │   ├── makefile
│   │   │   │   ├── midiin.cpp
│   │   │   │   ├── midiin.def
│   │   │   │   ├── midiin.h
│   │   │   │   └── midiin.reg
│   │   │   ├── midirdr/
│   │   │   │   ├── avimidi.cpp
│   │   │   │   ├── avimidi.def
│   │   │   │   ├── avimidi.h
│   │   │   │   ├── avimidi.reg
│   │   │   │   ├── debug.c
│   │   │   │   ├── debug.h
│   │   │   │   ├── global.h
│   │   │   │   ├── makefile
│   │   │   │   ├── midif.h
│   │   │   │   ├── midirdr.cpp
│   │   │   │   ├── midirdr.def
│   │   │   │   ├── midirdr.h
│   │   │   │   ├── midirdr.reg
│   │   │   │   ├── midirdrq.reg
│   │   │   │   ├── muldiv32.h
│   │   │   │   ├── smf.c
│   │   │   │   ├── smf.h
│   │   │   │   ├── smfi.h
│   │   │   │   ├── smfread.c
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── pnp/
│   │   │   ├── devenum/
│   │   │   │   ├── test/
│   │   │   │   │   ├── intfcdev.c
│   │   │   │   │   ├── intfcdev.cpp
│   │   │   │   │   └── intfcdev.mak
│   │   │   │   ├── acmp.cpp
│   │   │   │   ├── acmp.h
│   │   │   │   ├── cenumpnp.cpp
│   │   │   │   ├── cenumpnp.h
│   │   │   │   ├── cmgrbase.cpp
│   │   │   │   ├── cmgrbase.h
│   │   │   │   ├── d_ps.def
│   │   │   │   ├── d_ps.mak
│   │   │   │   ├── dev_x86.rgs
│   │   │   │   ├── devenum.cpp
│   │   │   │   ├── devenum.def
│   │   │   │   ├── devenum.rc
│   │   │   │   ├── devenum.rgs
│   │   │   │   ├── devmon.cpp
│   │   │   │   ├── devmon.h
│   │   │   │   ├── dlldata.c
│   │   │   │   ├── icmco.cpp
│   │   │   │   ├── icmco.h
│   │   │   │   ├── isactive.h
│   │   │   │   ├── ksaudio.cpp
│   │   │   │   ├── ksaudio.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── midioutp.cpp
│   │   │   │   ├── midioutp.h
│   │   │   │   ├── mkenum.cpp
│   │   │   │   ├── mkenum.h
│   │   │   │   ├── qzfilter.cpp
│   │   │   │   ├── qzfilter.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── util.cpp
│   │   │   │   ├── util.h
│   │   │   │   ├── vidcap.cpp
│   │   │   │   ├── vidcap.h
│   │   │   │   ├── waveinp.cpp
│   │   │   │   ├── waveinp.h
│   │   │   │   ├── waveoutp.cpp
│   │   │   │   └── waveoutp.h
│   │   │   └── dirs
│   │   ├── pushpins/
│   │   │   ├── testcut/
│   │   │   │   ├── makefile
│   │   │   │   └── testcut.cpp
│   │   │   ├── use1/
│   │   │   │   ├── makefile
│   │   │   │   └── use1filt.cpp
│   │   │   ├── alloc.cpp
│   │   │   ├── fakein.cpp
│   │   │   ├── fakeout.cpp
│   │   │   ├── makefile
│   │   │   ├── minig.cpp
│   │   │   ├── pputil.h
│   │   │   └── test.cpp
│   │   ├── seglist/
│   │   │   ├── makefile
│   │   │   ├── seglist.cpp
│   │   │   ├── seglist.def
│   │   │   └── seglist.reg
│   │   ├── text/
│   │   │   ├── lyrread/
│   │   │   │   ├── lyrread.cpp
│   │   │   │   ├── lyrread.def
│   │   │   │   ├── lyrread.h
│   │   │   │   ├── lyrread.reg
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── test.lyr
│   │   │   ├── sami/
│   │   │   │   ├── test/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── samitest.cpp
│   │   │   │   │   ├── samitest.def
│   │   │   │   │   └── sources
│   │   │   │   ├── makefile
│   │   │   │   ├── rawparse.h
│   │   │   │   ├── sami.cpp
│   │   │   │   ├── samiread.cpp
│   │   │   │   ├── samiread.def
│   │   │   │   ├── samiread.h
│   │   │   │   ├── samiread.reg
│   │   │   │   ├── samitab.h
│   │   │   │   └── sources
│   │   │   ├── textrend/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── textrend.cpp
│   │   │   │   ├── textrend.def
│   │   │   │   └── textrend.h
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── wav/
│   │   │   ├── acmwrap/
│   │   │   │   ├── acmwrap.cpp
│   │   │   │   ├── acmwrap.def
│   │   │   │   ├── acmwrap.h
│   │   │   │   ├── acmwrap.reg
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── amsrc/
│   │   │   │   ├── am15.lib
│   │   │   │   ├── amsrc.cpp
│   │   │   │   ├── amsrc.def
│   │   │   │   ├── amsrc.h
│   │   │   │   ├── amsrc.rc
│   │   │   │   ├── amsrc.reg
│   │   │   │   ├── audioman.h
│   │   │   │   └── makefile
│   │   │   ├── tonegen/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── synthurl.cpp
│   │   │   │   ├── tonegen.def
│   │   │   │   └── tonegen.reg
│   │   │   ├── wavemsr/
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── wavemsr.cpp
│   │   │   │   ├── wavemsr.def
│   │   │   │   ├── wavemsr.h
│   │   │   │   └── wavemsr.reg
│   │   │   ├── dirs
│   │   │   └── makefile
│   │   ├── wdm/
│   │   │   └── cam1394/
│   │   │       ├── 1394api.h
│   │   │       ├── 1394cam.h
│   │   │       ├── camera.cpp
│   │   │       ├── camera.def
│   │   │       ├── camera.h
│   │   │       ├── camera.reg
│   │   │       ├── camerapp.cpp
│   │   │       ├── camerapp.h
│   │   │       ├── camprop.rc
│   │   │       ├── camuids.h
│   │   │       ├── icamera.h
│   │   │       ├── makefile
│   │   │       ├── p1394.h
│   │   │       ├── resource.h
│   │   │       └── video.txt
│   │   ├── writer/
│   │   │   ├── aviutil.h
│   │   │   ├── bufio.cpp
│   │   │   ├── bufio.h
│   │   │   ├── fio.cpp
│   │   │   ├── fio.h
│   │   │   ├── fw.cpp
│   │   │   ├── fw.def
│   │   │   ├── fw.h
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dirs
│   │   └── makefile
│   ├── guidestore/
│   │   ├── loaders/
│   │   │   ├── psisload/
│   │   │   │   ├── dlldatax.h
│   │   │   │   ├── makefile
│   │   │   │   ├── psisload.cpp
│   │   │   │   ├── psisload.def
│   │   │   │   ├── psisload.dsp
│   │   │   │   ├── psisload.rc
│   │   │   │   ├── psisloadps.def
│   │   │   │   ├── psisloadps.mk
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── thread.cpp
│   │   │   │   ├── thread.h
│   │   │   │   ├── tifload.cpp
│   │   │   │   ├── tifload.h
│   │   │   │   └── tifload.rgs
│   │   │   ├── tms/
│   │   │   │   ├── channels.cpp
│   │   │   │   ├── channels.h
│   │   │   │   ├── errcodes.h
│   │   │   │   ├── guidestore.cpp
│   │   │   │   ├── guidestore.h
│   │   │   │   ├── makefile
│   │   │   │   ├── programs.cpp
│   │   │   │   ├── programs.h
│   │   │   │   ├── progschd.cpp
│   │   │   │   ├── progschd.h
│   │   │   │   ├── ratings.cpp
│   │   │   │   ├── resource.h
│   │   │   │   ├── schedules.cpp
│   │   │   │   ├── schedules.h
│   │   │   │   ├── servchan.cpp
│   │   │   │   ├── servchan.h
│   │   │   │   ├── services.cpp
│   │   │   │   ├── services.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── tmsparse.cpp
│   │   │   │   ├── tmsparse.h
│   │   │   │   ├── wtmsload.cpp
│   │   │   │   ├── wtmsload.def
│   │   │   │   ├── wtmsload.dsp
│   │   │   │   ├── wtmsload.h
│   │   │   │   └── wtmsload.rc
│   │   │   └── dirs
│   │   ├── mstvgs/
│   │   │   ├── makefile
│   │   │   ├── mstvgs.def
│   │   │   └── sources
│   │   ├── _guidestore.idl
│   │   ├── channel.cpp
│   │   ├── channel.h
│   │   ├── channel.rgs
│   │   ├── channelfactory.rgs
│   │   ├── channellineup.rgs
│   │   ├── channellineupfactory.rgs
│   │   ├── channellineups.rgs
│   │   ├── channels.rgs
│   │   ├── dirs
│   │   ├── dlldatax.c
│   │   ├── dlldatax.h
│   │   ├── gs.mdb
│   │   ├── guidedataprovider.cpp
│   │   ├── guidedataprovider.h
│   │   ├── guidedataprovider.rgs
│   │   ├── guidedataproviderfactory.rgs
│   │   ├── guidedataproviders.rgs
│   │   ├── guidedb.cpp
│   │   ├── guidedb.h
│   │   ├── guidedb.rgs
│   │   ├── guidesto.bin
│   │   ├── guidestore.cpp
│   │   ├── guidestore.def
│   │   ├── guidestore.dsp
│   │   ├── guidestore.rc
│   │   ├── guidestore.rgs
│   │   ├── guidestore2.cpp
│   │   ├── guidestore2.h
│   │   ├── guidestorecp.h
│   │   ├── guidestoreps.def
│   │   ├── guidestoreps.mk
│   │   ├── msado21.tlb
│   │   ├── msadox.dll
│   │   ├── mstvgs.def
│   │   ├── object.cpp
│   │   ├── object.h
│   │   ├── object.rgs
│   │   ├── objectfactory.rgs
│   │   ├── objects.rgs
│   │   ├── objecttype.rgs
│   │   ├── objecttypes.rgs
│   │   ├── program.cpp
│   │   ├── program.h
│   │   ├── program.rgs
│   │   ├── programfactory.rgs
│   │   ├── programs.rgs
│   │   ├── properties.rgs
│   │   ├── property.cpp
│   │   ├── property.h
│   │   ├── property.rgs
│   │   ├── propertycondition.rgs
│   │   ├── propertyset.rgs
│   │   ├── propertysets.rgs
│   │   ├── propertytype.rgs
│   │   ├── propertytypes.rgs
│   │   ├── resource.h
│   │   ├── scheduleentries.rgs
│   │   ├── scheduleentry.cpp
│   │   ├── scheduleentry.h
│   │   ├── scheduleentry.rgs
│   │   ├── scheduleentryfactory.rgs
│   │   ├── service.cpp
│   │   ├── service.h
│   │   ├── service.rgs
│   │   ├── servicefactory.rgs
│   │   ├── services.rgs
│   │   ├── sharedmemory.cpp
│   │   ├── sharedmemory.h
│   │   ├── sqldmo.rll
│   │   ├── stdafx.cpp
│   │   ├── stdafx.h
│   │   ├── stdprop.cpp
│   │   ├── stdprop.h
│   │   ├── testtunerequest.rgs
│   │   ├── timing.h
│   │   ├── util.cpp
│   │   ├── util.h
│   │   └── valid.h
│   ├── h/
│   │   ├── ambase.cpp
│   │   ├── ambase.h
│   │   ├── amutil.h
│   │   ├── checkbmi.h
│   │   ├── comint.h
│   │   ├── decibels.h
│   │   ├── dynlink.h
│   │   ├── enumif.h
│   │   ├── evcodei.h
│   │   ├── fastfile.h
│   │   ├── fgcallb.h
│   │   ├── fil_data.h
│   │   ├── fil_data.idl
│   │   ├── fil_data_i.c
│   │   ├── hrexcept.h
│   │   ├── intset.h
│   │   ├── modcount.h
│   │   ├── multistr.h
│   │   ├── multmon.h
│   │   ├── olectl.vc2
│   │   ├── olectlid.vc2
│   │   ├── ovmixpos.h
│   │   ├── quartz.rcv
│   │   ├── quartz.ver
│   │   ├── skipfrm.h
│   │   ├── skipfrm.idl
│   │   ├── skipfrm_i.c
│   │   └── skipfrm_p.c
│   ├── lib/
│   │   ├── amd64/
│   │   │   ├── asrc.lib
│   │   │   ├── dvdecode.lib
│   │   │   ├── dvencode.lib
│   │   │   └── vsrc.lib
│   │   ├── i386/
│   │   │   ├── asrc.lib
│   │   │   ├── dvdecode.lib
│   │   │   ├── dvencode.lib
│   │   │   └── vsrc.lib
│   │   └── ia64/
│   │       ├── asrc.lib
│   │       ├── dvdecode.lib
│   │       ├── dvencode.lib
│   │       └── vsrc.lib
│   ├── makesdk/
│   │   ├── dvdboilerplate/
│   │   │   ├── video_ts/
│   │   │   │   ├── video_ts.bup
│   │   │   │   ├── video_ts.ifo
│   │   │   │   ├── video_ts.vob
│   │   │   │   ├── vts_01_0.bup
│   │   │   │   ├── vts_01_0.ifo
│   │   │   │   ├── vts_01_0.vob
│   │   │   │   └── vts_01_1.vob
│   │   │   └── readme.txt
│   │   ├── testbin/
│   │   │   ├── dmodump.dll
│   │   │   ├── dmotest.chm
│   │   │   └── dmotest.exe
│   │   ├── dshow.h
│   │   ├── l3codecx.ax
│   │   ├── makefile
│   │   ├── makeksr0.bat
│   │   ├── mciqtz.drv
│   │   ├── nomspqm.pl
│   │   ├── quartz.vxd
│   │   ├── sources
│   │   ├── vidx16.dll
│   │   └── wmfdist.exe
│   ├── mfvideo/
│   │   ├── dvdplay/
│   │   │   ├── dvdplay.cpp
│   │   │   ├── dvdplay.dsp
│   │   │   ├── dvdplay.h
│   │   │   ├── dvdplay.ico
│   │   │   ├── dvdplay.rc
│   │   │   ├── dvdplay.reg
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── msdvdopt/
│   │   │   ├── hlp/
│   │   │   │   ├── msdvdopt.hlp
│   │   │   │   └── msdvdopt.hpj
│   │   │   ├── callback.cpp
│   │   │   ├── coptdlg.cpp
│   │   │   ├── coptdlg.h
│   │   │   ├── dvdopt.bmp
│   │   │   ├── dvdopt.cpp
│   │   │   ├── dvdopt.h
│   │   │   ├── dvdopt.htm
│   │   │   ├── dvdopt.rgs
│   │   │   ├── dvdoptcp.h
│   │   │   ├── dvdplay.ico
│   │   │   ├── makefile
│   │   │   ├── msdvdopt.cpp
│   │   │   ├── msdvdopt.def
│   │   │   ├── msdvdopt.dsp
│   │   │   ├── msdvdopt.idl
│   │   │   ├── msdvdopt.rc
│   │   │   ├── override.cpp
│   │   │   ├── override.h
│   │   │   ├── password.bmp
│   │   │   ├── password.cpp
│   │   │   ├── password.h
│   │   │   ├── password.ico
│   │   │   ├── pgcallbk.cpp
│   │   │   ├── resource.h
│   │   │   ├── resource.hm
│   │   │   ├── sources
│   │   │   ├── sprmclbk.cpp
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── msmfcnt/
│   │   │   ├── common/
│   │   │   │   ├── angle/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── audio/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── cc/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── close/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── down/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── fullstatic.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── expand/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── field/
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── frameslider/
│   │   │   │   │   ├── slider.bmp
│   │   │   │   │   ├── thumb.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── help/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── left/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── fullstatic.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── max/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── min/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── options/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── playspeed/
│   │   │   │   │   ├── fullslider.bmp
│   │   │   │   │   ├── slider.bmp
│   │   │   │   │   ├── thumb.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── restore/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── right/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── fullstatic.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── simple/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── subtitle/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── timeline/
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── disabledth.bmp
│   │   │   │   │   ├── fullth.bmp
│   │   │   │   │   ├── slider.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   ├── th.bmp
│   │   │   │   │   ├── thumb.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── up/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── fullstatic.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── volume/
│   │   │   │   │   ├── slider.bmp
│   │   │   │   │   ├── thumb.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── down.bmp
│   │   │   │   ├── static.bmp
│   │   │   │   └── vssver.scc
│   │   │   ├── frames/
│   │   │   │   ├── dvdplay.bmp
│   │   │   │   ├── expanded.bmp
│   │   │   │   ├── simple.bmp
│   │   │   │   ├── splash.bmp
│   │   │   │   └── vssver.scc
│   │   │   ├── fullscrn/
│   │   │   │   ├── capture/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── cc/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── eject/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── enter/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── fastfwd/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── fastrev/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── menu/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── mute/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── next/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── nextframe/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── pause/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── play/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── playspeed/
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── disabledth.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   ├── th.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── prev/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── prevframe/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── resume/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── sound/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── stop/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── title/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── volume/
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── disabledth.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   ├── th.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── zoomin/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── zoomout/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── down.bmp
│   │   │   │   ├── static.bmp
│   │   │   │   └── vssver.scc
│   │   │   ├── windowed/
│   │   │   │   ├── capture/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── cc/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── eject/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── enter/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── fastfwd/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── fastrev/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── menu/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── mute/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── local.scr
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── next/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── nextframe/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── pause/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── play/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── local.scr
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── playspeed/
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── disabledth.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   ├── th.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── prev/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── prevframe/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── resume/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── sound/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── stop/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── title/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── volume/
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── disabledth.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   ├── th.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── zoomin/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── zoomout/
│   │   │   │   │   ├── active.bmp
│   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── hover.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── down.bmp
│   │   │   │   ├── static.bmp
│   │   │   │   └── vssver.scc
│   │   │   ├── bmplist.h
│   │   │   ├── bmplist.txt
│   │   │   ├── cbitmap.cpp
│   │   │   ├── cbitmap.h
│   │   │   ├── ccobj.cpp
│   │   │   ├── ccobj.h
│   │   │   ├── chobj.cpp
│   │   │   ├── chobj.h
│   │   │   ├── cstutils.h
│   │   │   ├── ctext.cpp
│   │   │   ├── ctext.h
│   │   │   ├── dvdlayout.js
│   │   │   ├── dvdlayout.jsw
│   │   │   ├── dvdplay.ico
│   │   │   ├── eobj.h
│   │   │   ├── makefile
│   │   │   ├── mfbar.cpp
│   │   │   ├── mfbar.h
│   │   │   ├── mosaicbm.bmp
│   │   │   ├── mosaicbm.exe
│   │   │   ├── mosaicbm.pal
│   │   │   ├── msmfbar.bmp
│   │   │   ├── msmfbar.rgs
│   │   │   ├── msmfbbtn.bmp
│   │   │   ├── msmfbbtn.cpp
│   │   │   ├── msmfbbtn.h
│   │   │   ├── msmfbbtn.rgs
│   │   │   ├── msmfcnt.cpp
│   │   │   ├── msmfcnt.def
│   │   │   ├── msmfcnt.dsp
│   │   │   ├── msmfcnt.idl
│   │   │   ├── msmfcnt.rc
│   │   │   ├── msmfcntcp.h
│   │   │   ├── msmfimg.bmp
│   │   │   ├── msmfimg.cpp
│   │   │   ├── msmfimg.h
│   │   │   ├── msmfimg.rgs
│   │   │   ├── msmfsldr.bmp
│   │   │   ├── msmfsldr.cpp
│   │   │   ├── msmfsldr.h
│   │   │   ├── msmfsldr.rgs
│   │   │   ├── msmftext.bmp
│   │   │   ├── msmftext.cpp
│   │   │   ├── msmftext.h
│   │   │   ├── msmftext.rgs
│   │   │   ├── mswebdvd.bmp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   └── stdafx.h
│   │   ├── mswebdvd/
│   │   │   ├── docs/
│   │   │   │   └── web dvd scriptable api.doc
│   │   │   ├── ia64/
│   │   │   │   ├── atltmr21.s
│   │   │   │   └── sources
│   │   │   ├── schedule/
│   │   │   │   └── video schedule.mpp
│   │   │   ├── bookmark.cpp
│   │   │   ├── bookmark.h
│   │   │   ├── capture.cpp
│   │   │   ├── capture.h
│   │   │   ├── capture_gdi.cpp
│   │   │   ├── ddrawobj.cpp
│   │   │   ├── ddrawobj.h
│   │   │   ├── dvdrect.cpp
│   │   │   ├── dvdrect.h
│   │   │   ├── dvdrect.rgs
│   │   │   ├── gdipluspixelformats.h
│   │   │   ├── hand.cur
│   │   │   ├── imaging.h
│   │   │   ├── imgguids.h
│   │   │   ├── iso3166.h
│   │   │   ├── magnify.cur
│   │   │   ├── makefile
│   │   │   ├── mediahndlr.cpp
│   │   │   ├── mediahndlr.h
│   │   │   ├── monitor.cpp
│   │   │   ├── msdvd.cpp
│   │   │   ├── msdvd.h
│   │   │   ├── msdvdadm.cpp
│   │   │   ├── msdvdadm.h
│   │   │   ├── msdvdadm.rgs
│   │   │   ├── msgwindow.cpp
│   │   │   ├── msgwindow.h
│   │   │   ├── mslcid.cpp
│   │   │   ├── mslcid.h
│   │   │   ├── mslcid.rc
│   │   │   ├── mswebdvd.bmp
│   │   │   ├── mswebdvd.cpp
│   │   │   ├── mswebdvd.def
│   │   │   ├── mswebdvd.dsp
│   │   │   ├── mswebdvd.ico
│   │   │   ├── mswebdvd.idl
│   │   │   ├── mswebdvd.rc
│   │   │   ├── mswebdvd.rgs
│   │   │   ├── mswebdvdcp.h
│   │   │   ├── objectwithsiteimplsec.h
│   │   │   ├── ovcallbk.rgs
│   │   │   ├── resource.h
│   │   │   ├── savebmp.cpp
│   │   │   ├── savejpeg.cpp
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── thunkproc.cpp
│   │   │   ├── thunkproc.h
│   │   │   └── wmp.h
│   │   ├── tvplayer/
│   │   │   ├── app/
│   │   │   │   ├── bigi.htm
│   │   │   │   ├── overlay.gif
│   │   │   │   ├── tvdemo.htm
│   │   │   │   └── tvlaunch.hta
│   │   │   ├── fullsc/
│   │   │   │   ├── fullsc.cpp
│   │   │   │   ├── fullsc.def
│   │   │   │   ├── fullsc.idl
│   │   │   │   ├── fullsc.rc
│   │   │   │   ├── fullscct.bmp
│   │   │   │   ├── fullscctl.cpp
│   │   │   │   ├── fullscctl.h
│   │   │   │   ├── fullscctl.rgs
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── idl/
│   │   │   │   ├── fullsc.idl
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sndctl.idl
│   │   │   │   ├── sources
│   │   │   │   └── tvprof.idl
│   │   │   ├── msmfcnt/
│   │   │   │   ├── common/
│   │   │   │   │   ├── angle/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── audio/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── chdn/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   └── static.bmp
│   │   │   │   │   ├── chup/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   └── static.bmp
│   │   │   │   │   ├── close/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── down/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── fullstatic.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── enhance/
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   └── static.bmp
│   │   │   │   │   ├── expand/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── field/
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── frameslider/
│   │   │   │   │   │   ├── slider.bmp
│   │   │   │   │   │   ├── staticslider.bmp
│   │   │   │   │   │   ├── staticthumb.bmp
│   │   │   │   │   │   ├── thumb.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── help/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── left/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── fullstatic.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── max/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── min/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── options/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── playspeed/
│   │   │   │   │   │   ├── slider.bmp
│   │   │   │   │   │   ├── staticslider.bmp
│   │   │   │   │   │   ├── staticthumb.bmp
│   │   │   │   │   │   ├── thumb.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── restore/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── right/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── fullstatic.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── simple/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── subtitle/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── timeline/
│   │   │   │   │   │   ├── slider.bmp
│   │   │   │   │   │   ├── staticslider.bmp
│   │   │   │   │   │   ├── staticthumb.bmp
│   │   │   │   │   │   ├── thumb.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── up/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── fullstatic.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── volume/
│   │   │   │   │   │   ├── slider.bmp
│   │   │   │   │   │   ├── staticslider.bmp
│   │   │   │   │   │   ├── staticthumb.bmp
│   │   │   │   │   │   ├── thumb.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── frames/
│   │   │   │   │   ├── expanded.bmp
│   │   │   │   │   ├── simple.bmp
│   │   │   │   │   ├── splash.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── fullscrn/
│   │   │   │   │   ├── capture/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── cc/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── eject/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── enter/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── fastfwd/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── fastrev/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── menu/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── mute/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── next/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── nextframe/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── pause/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── play/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── prev/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── prevframe/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── resume/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── sound/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── stop/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── zoomin/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── zoomout/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── windowed/
│   │   │   │   │   ├── capture/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── cc/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── eject/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── enter/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── fastfwd/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── fastrev/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── menu/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── mute/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── next/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── nextframe/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── pause/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── play/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── prev/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── prevframe/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── resume/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── sound/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── stop/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── zoomin/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── zoomout/
│   │   │   │   │   │   ├── active.bmp
│   │   │   │   │   │   ├── disabled.bmp
│   │   │   │   │   │   ├── down.bmp
│   │   │   │   │   │   ├── hover.bmp
│   │   │   │   │   │   ├── static.bmp
│   │   │   │   │   │   └── vssver.scc
│   │   │   │   │   ├── down.bmp
│   │   │   │   │   ├── static.bmp
│   │   │   │   │   └── vssver.scc
│   │   │   │   ├── cbitmap.cpp
│   │   │   │   ├── cbitmap.h
│   │   │   │   ├── ccobj.cpp
│   │   │   │   ├── ccobj.h
│   │   │   │   ├── chobj.cpp
│   │   │   │   ├── chobj.h
│   │   │   │   ├── cstutils.h
│   │   │   │   ├── ctext.cpp
│   │   │   │   ├── ctext.h
│   │   │   │   ├── dvdlayout.js
│   │   │   │   ├── dvdplay.ico
│   │   │   │   ├── eobj.h
│   │   │   │   ├── imageres.dll
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── mfbar.cpp
│   │   │   │   ├── mfbar.h
│   │   │   │   ├── msmfbar.bmp
│   │   │   │   ├── msmfbar.rgs
│   │   │   │   ├── msmfbbtn.bmp
│   │   │   │   ├── msmfbbtn.cpp
│   │   │   │   ├── msmfbbtn.h
│   │   │   │   ├── msmfbbtn.rgs
│   │   │   │   ├── msmfcnt.cpp
│   │   │   │   ├── msmfcnt.def
│   │   │   │   ├── msmfcnt.dsp
│   │   │   │   ├── msmfcnt.dsw
│   │   │   │   ├── msmfcnt.h
│   │   │   │   ├── msmfcnt.idl
│   │   │   │   ├── msmfcnt.rc
│   │   │   │   ├── msmfcntcp.h
│   │   │   │   ├── msmfimg.bmp
│   │   │   │   ├── msmfimg.cpp
│   │   │   │   ├── msmfimg.h
│   │   │   │   ├── msmfimg.rgs
│   │   │   │   ├── msmfsldr.bmp
│   │   │   │   ├── msmfsldr.cpp
│   │   │   │   ├── msmfsldr.h
│   │   │   │   ├── msmfsldr.rgs
│   │   │   │   ├── msmftext.bmp
│   │   │   │   ├── msmftext.cpp
│   │   │   │   ├── msmftext.h
│   │   │   │   ├── msmftext.rgs
│   │   │   │   ├── mssccprj.scc
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── setup/
│   │   │   │   └── tvplayer.inf
│   │   │   ├── sndctl/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sndctl.cpp
│   │   │   │   ├── sndctl.def
│   │   │   │   ├── sndctl.rc
│   │   │   │   ├── soundctl.cpp
│   │   │   │   ├── soundctl.h
│   │   │   │   ├── soundctl.rgs
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   └── stdafx.h
│   │   │   ├── tvprof/
│   │   │   │   ├── makefile
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── stdafx.cpp
│   │   │   │   ├── stdafx.h
│   │   │   │   ├── tvprof.cpp
│   │   │   │   ├── tvprof.def
│   │   │   │   ├── tvprof.h
│   │   │   │   ├── tvprof.rc
│   │   │   │   ├── tvprofile.cpp
│   │   │   │   ├── tvprofile.h
│   │   │   │   └── tvprofile.rgs
│   │   │   └── dirs
│   │   └── dirs
│   ├── setup/
│   │   ├── src/
│   │   │   ├── setup20/
│   │   │   │   ├── runtime/
│   │   │   │   │   ├── actmovie/
│   │   │   │   │   │   ├── actmovie.cpp
│   │   │   │   │   │   ├── actmovie.rc
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.h
│   │   │   │   │   │   └── sources
│   │   │   │   │   └── dirs
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   └── dirs
│   ├── streams/
│   │   ├── audio/
│   │   │   ├── audio.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── audtest/
│   │   │   ├── audio.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── build/
│   │   │   ├── debug/
│   │   │   │   ├── atl.dll
│   │   │   │   └── msvcrtd.dll
│   │   │   ├── retail/
│   │   │   │   └── atl.dll
│   │   │   └── readme.txt
│   │   ├── cutlist/
│   │   │   └── main.cpp
│   │   ├── ddstream/
│   │   │   ├── audata.rgs
│   │   │   ├── austream.rgs
│   │   │   ├── austrm.cpp
│   │   │   ├── austrm.h
│   │   │   ├── bytestrm.cpp
│   │   │   ├── bytestrm.h
│   │   │   ├── crtfree.h
│   │   │   ├── ddsample.cpp
│   │   │   ├── ddsample.h
│   │   │   ├── ddstream.cpp
│   │   │   ├── ddstrm.cpp
│   │   │   ├── ddstrm.h
│   │   │   ├── makefile
│   │   │   ├── medsampl.cpp
│   │   │   ├── medsampl.h
│   │   │   ├── mss.cpp
│   │   │   ├── mss.h
│   │   │   ├── mtenum.cpp
│   │   │   ├── mtenum.h
│   │   │   ├── mtstream.rgs
│   │   │   ├── project.h
│   │   │   ├── pump.cpp
│   │   │   ├── sample.cpp
│   │   │   ├── sample.h
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stream.cpp
│   │   │   ├── stream.h
│   │   │   ├── stream.rgs
│   │   │   ├── util.cpp
│   │   │   └── util.h
│   │   ├── foxbear/
│   │   │   ├── i386/
│   │   │   │   └── fastfile.lib
│   │   │   ├── backlist.dat
│   │   │   ├── bmp.c
│   │   │   ├── ddraw.c
│   │   │   ├── dsutil.c
│   │   │   ├── dsutil.h
│   │   │   ├── fastfile.h
│   │   │   ├── fbsound.c
│   │   │   ├── fbsound.h
│   │   │   ├── forelist.dat
│   │   │   ├── fox.ico
│   │   │   ├── foxbear.art
│   │   │   ├── foxbear.c
│   │   │   ├── foxbear.def
│   │   │   ├── foxbear.h
│   │   │   ├── foxbear.rc
│   │   │   ├── gameproc.c
│   │   │   ├── gameproc.h
│   │   │   ├── gfx.c
│   │   │   ├── gfx.h
│   │   │   ├── jump.wav
│   │   │   ├── makefile
│   │   │   ├── midlist.dat
│   │   │   ├── miss01.wav
│   │   │   ├── miss02.wav
│   │   │   ├── plane.c
│   │   │   ├── plane.h
│   │   │   ├── rcids.h
│   │   │   ├── rgb332.pal
│   │   │   ├── sources
│   │   │   ├── sprite.c
│   │   │   ├── sprite.h
│   │   │   ├── stop.wav
│   │   │   ├── strike01.wav
│   │   │   ├── strike02.wav
│   │   │   ├── stunned.wav
│   │   │   ├── surflist.dat
│   │   │   ├── throw.wav
│   │   │   ├── tile.c
│   │   │   ├── tile.h
│   │   │   ├── vidsrc.c
│   │   │   └── vidsrc.h
│   │   ├── idl/
│   │   │   ├── amstream.idl
│   │   │   ├── austream.idl
│   │   │   ├── ddstream.idl
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mmstream.idl
│   │   │   ├── sources
│   │   │   └── uuids.c
│   │   ├── raltest/
│   │   │   ├── main.cpp
│   │   │   └── makefile
│   │   ├── simple/
│   │   │   ├── main.cpp
│   │   │   └── makefile
│   │   ├── strmobjs/
│   │   │   ├── amguids.h
│   │   │   ├── ammstrm.h
│   │   │   ├── amstream.def
│   │   │   ├── makefile
│   │   │   ├── mmstream.cpp
│   │   │   ├── mmstream.rgs
│   │   │   ├── resource.h
│   │   │   ├── sfilter.cpp
│   │   │   ├── sfilter.h
│   │   │   ├── sfilter.rgs
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── strmobjs.cpp
│   │   │   ├── strmobjs.h
│   │   │   └── strmobjs.rc
│   │   ├── test/
│   │   │   ├── makefile
│   │   │   └── teststrm.cpp
│   │   ├── writer/
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   └── write.cpp
│   │   ├── dirs
│   │   └── makefile
│   ├── timecode/
│   │   ├── tcdec/
│   │   │   ├── makefile
│   │   │   ├── tcdec.cpp
│   │   │   ├── tcdec.def
│   │   │   └── tcdec.reg
│   │   ├── vitcdec/
│   │   │   ├── makefile
│   │   │   ├── vitcdec.cpp
│   │   │   ├── vitcdec.def
│   │   │   └── vitcdec.reg
│   │   ├── ltcdcode.cpp
│   │   ├── ltcdcode.h
│   │   ├── makefile
│   │   ├── tc.txt
│   │   ├── tc.wav
│   │   ├── tchelper.cpp
│   │   ├── tchelper.h
│   │   ├── test.cpp
│   │   ├── timecode.cpp
│   │   ├── timecode.h
│   │   ├── todo
│   │   ├── vtcdcode.cpp
│   │   └── vtcdcode.h
│   ├── tools/
│   │   ├── dmotest/
│   │   │   ├── dmotst/
│   │   │   │   ├── dmotest.cpp
│   │   │   │   ├── dmotest.h
│   │   │   │   ├── dmotest.ico
│   │   │   │   ├── dmotest.rc
│   │   │   │   ├── dmotestcases.cpp
│   │   │   │   ├── dmotestcases.h
│   │   │   │   ├── dmotestnode.h
│   │   │   │   ├── makefile
│   │   │   │   ├── readme
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   └── temp.rc
│   │   │   ├── dshowmediaobj/
│   │   │   │   ├── dmodump/
│   │   │   │   │   ├── dmodump.dsp
│   │   │   │   │   ├── dmodump.dsw
│   │   │   │   │   ├── dmodump.ncb
│   │   │   │   │   ├── dmodump.opt
│   │   │   │   │   └── dmodump.plg
│   │   │   │   ├── doc/
│   │   │   │   │   ├── billv.ppt
│   │   │   │   │   ├── fbrwrap.rtf
│   │   │   │   │   ├── mediaobj.doc
│   │   │   │   │   ├── mediaobj.ppt
│   │   │   │   │   ├── medparam.doc
│   │   │   │   │   ├── patdiscl.doc
│   │   │   │   │   └── steps.rtf
│   │   │   │   ├── dshowreg/
│   │   │   │   │   ├── dmodsreg.def
│   │   │   │   │   ├── dsreg.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── moniker.cpp
│   │   │   │   │   ├── moniker.h
│   │   │   │   │   └── sources
│   │   │   │   ├── dvenc/
│   │   │   │   │   ├── dvenc.cpp
│   │   │   │   │   ├── dvenc.def
│   │   │   │   │   ├── encode.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── firtest/
│   │   │   │   │   ├── firtest.cpp
│   │   │   │   │   ├── firtest.def
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── guidlib/
│   │   │   │   │   ├── dmoguids.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── include/
│   │   │   │   │   └── medparam.idl
│   │   │   │   ├── sample/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sample.cpp
│   │   │   │   │   └── sources
│   │   │   │   ├── simple/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── simple.cpp
│   │   │   │   │   ├── simple.def
│   │   │   │   │   ├── simple.h
│   │   │   │   │   ├── simple.rgs
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── xform.cpp
│   │   │   │   │   ├── xform.idl
│   │   │   │   │   ├── xform.rc
│   │   │   │   │   └── xformps.def
│   │   │   │   ├── test/
│   │   │   │   │   ├── filter/
│   │   │   │   │   │   ├── dmodump.def
│   │   │   │   │   │   ├── dump.cpp
│   │   │   │   │   │   ├── dump.h
│   │   │   │   │   │   ├── dumpuids.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── resource.aps
│   │   │   │   │   │   ├── resource.rc
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   └── sources.new
│   │   │   │   │   ├── include/
│   │   │   │   │   │   ├── filefmt.h
│   │   │   │   │   │   └── filerw.h
│   │   │   │   │   ├── public/
│   │   │   │   │   │   └── _sdchngo.tmp
│   │   │   │   │   ├── testapp/
│   │   │   │   │   │   ├── dmoapitst.cpp
│   │   │   │   │   │   ├── dmoapitst.h
│   │   │   │   │   │   ├── dmotestnode.h
│   │   │   │   │   │   ├── error.cpp
│   │   │   │   │   │   ├── error.h
│   │   │   │   │   │   ├── gtivst.cpp
│   │   │   │   │   │   ├── gtivst.h
│   │   │   │   │   │   ├── gtstidx.cpp
│   │   │   │   │   │   ├── gtstidx.h
│   │   │   │   │   │   ├── ivstrm.cpp
│   │   │   │   │   │   ├── ivstrm.h
│   │   │   │   │   │   ├── makefile
│   │   │   │   │   │   ├── nptst.cpp
│   │   │   │   │   │   ├── nptst.h
│   │   │   │   │   │   ├── readme.txt
│   │   │   │   │   │   ├── sources
│   │   │   │   │   │   ├── testnote.txt
│   │   │   │   │   │   ├── testobj.cpp
│   │   │   │   │   │   ├── testobj.h
│   │   │   │   │   │   ├── tests.cpp
│   │   │   │   │   │   ├── tests.h
│   │   │   │   │   │   ├── tstgsi.cpp
│   │   │   │   │   │   ├── tstgsi.h
│   │   │   │   │   │   ├── types.h
│   │   │   │   │   │   ├── utility.cpp
│   │   │   │   │   │   └── utility.h
│   │   │   │   │   ├── dirs
│   │   │   │   │   └── razzle.cmd
│   │   │   │   ├── buildd.err
│   │   │   │   ├── buildd.log
│   │   │   │   ├── buildd.wrn
│   │   │   │   ├── common.inc
│   │   │   │   ├── dirs
│   │   │   │   ├── makesdk.bat
│   │   │   │   └── todo.txt
│   │   │   ├── dirs
│   │   │   └── readme
│   │   ├── dsperf/
│   │   │   ├── dscounters.h
│   │   │   ├── dsperf.cpp
│   │   │   ├── dsperf.def
│   │   │   ├── dsperf.ini
│   │   │   ├── dsperf.reg
│   │   │   ├── instrumentation documentation.doc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── dstrace/
│   │   │   ├── dstrace.cpp
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── graphedt/
│   │   │   ├── graphedt/
│   │   │   │   ├── res/
│   │   │   │   │   ├── bitmap1.bmp
│   │   │   │   │   ├── clock.bmp
│   │   │   │   │   ├── clocks.bmp
│   │   │   │   │   ├── doc.ico
│   │   │   │   │   ├── edges.bmp
│   │   │   │   │   ├── edgeshi.bmp
│   │   │   │   │   ├── edgessel.bmp
│   │   │   │   │   ├── filter.ico
│   │   │   │   │   ├── graphedt.ico
│   │   │   │   │   ├── tabs.bmp
│   │   │   │   │   ├── tabshi.bmp
│   │   │   │   │   ├── tabssel.bmp
│   │   │   │   │   └── toolbar.bmp
│   │   │   │   ├── bnetdoc.cpp
│   │   │   │   ├── bnetdoc.h
│   │   │   │   ├── bnetfilt.cpp
│   │   │   │   ├── bnetvw.cpp
│   │   │   │   ├── bnetvw.h
│   │   │   │   ├── box.cpp
│   │   │   │   ├── box.h
│   │   │   │   ├── boxdraw.cpp
│   │   │   │   ├── boxdraw.h
│   │   │   │   ├── cmd.cpp
│   │   │   │   ├── cmd.h
│   │   │   │   ├── congraph.cpp
│   │   │   │   ├── congraph.h
│   │   │   │   ├── dcf.cpp
│   │   │   │   ├── dcf.h
│   │   │   │   ├── enum.cpp
│   │   │   │   ├── enum.h
│   │   │   │   ├── filtervw.cpp
│   │   │   │   ├── filtervw.h
│   │   │   │   ├── flb.cpp
│   │   │   │   ├── flb.h
│   │   │   │   ├── fnd.cpp
│   │   │   │   ├── fnd.h
│   │   │   │   ├── geerrors.h
│   │   │   │   ├── graphedit.chm
│   │   │   │   ├── graphedt.aps
│   │   │   │   ├── graphedt.cnt
│   │   │   │   ├── graphedt.cpp
│   │   │   │   ├── graphedt.def
│   │   │   │   ├── graphedt.h
│   │   │   │   ├── graphedt.hlp
│   │   │   │   ├── graphedt.rc
│   │   │   │   ├── grftmpl.cpp
│   │   │   │   ├── grftmpl.h
│   │   │   │   ├── gstats.cpp
│   │   │   │   ├── gstats.h
│   │   │   │   ├── gutil.cpp
│   │   │   │   ├── gutil.h
│   │   │   │   ├── link.cpp
│   │   │   │   ├── link.h
│   │   │   │   ├── mainfrm.cpp
│   │   │   │   ├── mainfrm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── propobj.cpp
│   │   │   │   ├── propobj.h
│   │   │   │   ├── proppage.txt
│   │   │   │   ├── propsht.cpp
│   │   │   │   ├── propsht.h
│   │   │   │   ├── propsite.cpp
│   │   │   │   ├── propsite.h
│   │   │   │   ├── qerror.cpp
│   │   │   │   ├── qerror.h
│   │   │   │   ├── reconfig.cpp
│   │   │   │   ├── reconfig.h
│   │   │   │   ├── resource.h
│   │   │   │   ├── rndrurl.cpp
│   │   │   │   ├── rndrurl.h
│   │   │   │   ├── sources
│   │   │   │   └── stdafx.h
│   │   │   ├── proppage/
│   │   │   │   ├── mp2demux/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mp2prop.cpp
│   │   │   │   │   ├── mp2prop.h
│   │   │   │   │   ├── mp2prop.rc
│   │   │   │   │   ├── mp2res.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── uictrl.cpp
│   │   │   │   │   └── uictrl.h
│   │   │   │   ├── msdvbnp/
│   │   │   │   │   ├── atscproppage.cpp
│   │   │   │   │   ├── atscproppage.h
│   │   │   │   │   ├── atscproppage.rgs
│   │   │   │   │   ├── dvbstunerequestpage.cpp
│   │   │   │   │   ├── dvbstunerequestpage.h
│   │   │   │   │   ├── dvbstunerequestpage.rgs
│   │   │   │   │   ├── dvbstuningspaces.cpp
│   │   │   │   │   ├── dvbstuningspaces.h
│   │   │   │   │   ├── dvbstuningspaces.rgs
│   │   │   │   │   ├── lasterrorwin.cpp
│   │   │   │   │   ├── lasterrorwin.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── misccell.h
│   │   │   │   │   ├── miscell.cpp
│   │   │   │   │   ├── np_commonpage.cpp
│   │   │   │   │   ├── np_commonpage.h
│   │   │   │   │   ├── np_commonpage.rgs
│   │   │   │   │   ├── npproppage.idl
│   │   │   │   │   ├── npproppage.rc
│   │   │   │   │   ├── npproppageps.mk
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stdafx.cpp
│   │   │   │   │   ├── stdafx.h
│   │   │   │   │   ├── treewin.cpp
│   │   │   │   │   └── treewin.h
│   │   │   │   ├── proppage/
│   │   │   │   │   ├── atlproppage.cpp
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── propguid.h
│   │   │   │   │   ├── proppage.cpp
│   │   │   │   │   ├── proppage.def
│   │   │   │   │   ├── proppage.h
│   │   │   │   │   ├── proppage.rc
│   │   │   │   │   ├── proppage.reg
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── texttype.cpp
│   │   │   │   │   └── texttype.h
│   │   │   │   ├── vmrprop/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── vmrprop.cpp
│   │   │   │   │   ├── vmrprop.def
│   │   │   │   │   ├── vmrprop.h
│   │   │   │   │   ├── vmrprop.rc
│   │   │   │   │   ├── vmrproppage.dsp
│   │   │   │   │   └── vmrproppage.dsw
│   │   │   │   └── dirs
│   │   │   ├── boxnet.doc
│   │   │   ├── dirs
│   │   │   ├── graphedt.doc
│   │   │   └── makefile
│   │   ├── measure/
│   │   │   ├── makefile
│   │   │   ├── measure.cpp
│   │   │   ├── measure.def
│   │   │   ├── measure.rc
│   │   │   ├── perf.c
│   │   │   ├── perf.h
│   │   │   └── sources
│   │   ├── usbglitch/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── usbglitch.cpp
│   │   │   └── usbglitch.h
│   │   ├── vcdplyer/
│   │   │   ├── app.cpp
│   │   │   ├── app.h
│   │   │   ├── commands.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mpgcodec.h
│   │   │   ├── perftool.ico
│   │   │   ├── project.h
│   │   │   ├── property.cpp
│   │   │   ├── qprops.cpp
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── toolbar.bmp
│   │   │   ├── vcdplyer.cpp
│   │   │   ├── vcdplyer.h
│   │   │   └── vcdplyer.rc
│   │   └── dirs
│   ├── vidctl/
│   │   ├── atl/
│   │   │   ├── atlbase.h
│   │   │   ├── atlcom.h
│   │   │   ├── atlconv.h
│   │   │   ├── atlctl.h
│   │   │   ├── atlgdi.h
│   │   │   ├── atltmp.h
│   │   │   ├── readme.txt
│   │   │   └── statreg.h
│   │   ├── msvidctl/
│   │   │   ├── reg/
│   │   │   │   ├── defanalogtr.reg
│   │   │   │   ├── defatsctr.reg
│   │   │   │   └── ts.reg
│   │   │   ├── res/
│   │   │   │   ├── analogantenna.rgs
│   │   │   │   ├── analogcable.rgs
│   │   │   │   ├── atsc.rgs
│   │   │   │   ├── auxin1.rgs
│   │   │   │   ├── msvidctl.rc2
│   │   │   │   ├── opencable.rgs
│   │   │   │   └── vidctl.bmp
│   │   │   ├── ana2enc.h
│   │   │   ├── ana2xds.h
│   │   │   ├── anacap.h
│   │   │   ├── anadata.h
│   │   │   ├── analogradiots.h
│   │   │   ├── analogtvcp.h
│   │   │   ├── analogtvts.h
│   │   │   ├── anasin.h
│   │   │   ├── atscchanneltunerequest.cpp
│   │   │   ├── atscchanneltunerequest.h
│   │   │   ├── atsccomponenttype.h
│   │   │   ├── atsclocator.cpp
│   │   │   ├── atsclocator.h
│   │   │   ├── atscts.h
│   │   │   ├── auxiliaryints.h
│   │   │   ├── bcastevent.cpp
│   │   │   ├── bcastevent.h
│   │   │   ├── bdatuner.cpp
│   │   │   ├── bdatuner.h
│   │   │   ├── channeltunerequest.cpp
│   │   │   ├── channeltunerequest.h
│   │   │   ├── closedcaptioning.h
│   │   │   ├── cmseventbinder.cpp
│   │   │   ├── cmseventbinder.h
│   │   │   ├── component.h
│   │   │   ├── components.cpp
│   │   │   ├── components.h
│   │   │   ├── componenttype.h
│   │   │   ├── componenttypes.cpp
│   │   │   ├── componenttypes.h
│   │   │   ├── composition.cpp
│   │   │   ├── composition.h
│   │   │   ├── createregbag.cpp
│   │   │   ├── createregbag.h
│   │   │   ├── dat2sin.h
│   │   │   ├── dat2xds.h
│   │   │   ├── devices.cpp
│   │   │   ├── devices.h
│   │   │   ├── dlldatax.c
│   │   │   ├── dlldatax.h
│   │   │   ├── dvbslocator.cpp
│   │   │   ├── dvbslocator.h
│   │   │   ├── dvbsts.h
│   │   │   ├── dvbtlocator.cpp
│   │   │   ├── dvbtlocator.h
│   │   │   ├── dvbts.h
│   │   │   ├── dvbtunerequest.cpp
│   │   │   ├── dvbtunerequest.h
│   │   │   ├── dvdprot.cpp
│   │   │   ├── enc2sin.h
│   │   │   ├── factoryhelp.h
│   │   │   ├── fileplaybackcp.h
│   │   │   ├── fp2ar.h
│   │   │   ├── fp2vr.h
│   │   │   ├── iso3166.h
│   │   │   ├── languagecomponenttype.h
│   │   │   ├── makefile
│   │   │   ├── mp2cc.h
│   │   │   ├── mp2sin.h
│   │   │   ├── mpeg2component.h
│   │   │   ├── mpeg2componenttype.h
│   │   │   ├── mpeg2tunerequest.cpp
│   │   │   ├── mpeg2tunerequest.h
│   │   │   ├── mslcid.h
│   │   │   ├── mslcid.rc
│   │   │   ├── msvidaudiorenderer.cpp
│   │   │   ├── msvidaudiorenderer.h
│   │   │   ├── msvidcp.h
│   │   │   ├── msvidctl.cpp
│   │   │   ├── msvidctl.def
│   │   │   ├── msvidctl.dsp
│   │   │   ├── msvidctl.rc
│   │   │   ├── msvidctlerrors.mc
│   │   │   ├── msvidctlp.c
│   │   │   ├── msviddataservices.h
│   │   │   ├── msviddvdadm.cpp
│   │   │   ├── msviddvdadm.h
│   │   │   ├── msviddvdbookmark.cpp
│   │   │   ├── msviddvdbookmark.h
│   │   │   ├── msvidencoder.cpp
│   │   │   ├── msvidencoder.h
│   │   │   ├── msvidfileplayback.cpp
│   │   │   ├── msvidfileplayback.h
│   │   │   ├── msvidsberecorder.cpp
│   │   │   ├── msvidsberecorder.h
│   │   │   ├── msvidsbesink.cpp
│   │   │   ├── msvidsbesink.h
│   │   │   ├── msvidsbesource.cpp
│   │   │   ├── msvidsbesource.h
│   │   │   ├── msvidtvtuner.cpp
│   │   │   ├── msvidtvtuner.h
│   │   │   ├── msvidvideorenderer.cpp
│   │   │   ├── msvidvideorenderer.h
│   │   │   ├── msvidwebdvd.cpp
│   │   │   ├── msvidwebdvd.h
│   │   │   ├── msvidwebdvdcp.h
│   │   │   ├── msvidxds.cpp
│   │   │   ├── msvidxds.h
│   │   │   ├── perfcntr.h
│   │   │   ├── regbagp.c
│   │   │   ├── regexp.idl
│   │   │   ├── regexthread.cpp
│   │   │   ├── regexthread.h
│   │   │   ├── resource.h
│   │   │   ├── rgsbag.cpp
│   │   │   ├── rgsbag.h
│   │   │   ├── sbes2cc.h
│   │   │   ├── sbes2vmr.h
│   │   │   ├── sbesinkcp.h
│   │   │   ├── sbesourcecp.h
│   │   │   ├── segmentp.c
│   │   │   ├── sources
│   │   │   ├── stdafx.cpp
│   │   │   ├── stdafx.h
│   │   │   ├── surface.h
│   │   │   ├── topwin.cpp
│   │   │   ├── topwin.h
│   │   │   ├── tunerp.c
│   │   │   ├── tuningspacecontainer.cpp
│   │   │   ├── tuningspacecontainer.h
│   │   │   ├── vidctl.cpp
│   │   │   ├── vidctl.h
│   │   │   ├── videorenderercp.h
│   │   │   ├── vidprot.cpp
│   │   │   ├── vidprot.h
│   │   │   ├── viewdvd.htm
│   │   │   ├── webdvdarcomp.h
│   │   │   └── webdvdcomp.h
│   │   ├── analogradiotsimpl.h
│   │   ├── analogtunerimpl.h
│   │   ├── analogtvtsimpl.h
│   │   ├── arity.h
│   │   ├── atscchanneltunerequestimpl.h
│   │   ├── atsccomponenttypeimpl.h
│   │   ├── atsclocatorimpl.h
│   │   ├── atsctsimpl.h
│   │   ├── auxintsimpl.h
│   │   ├── bcasteventimpl.h
│   │   ├── cc2impl.h
│   │   ├── ccimpl.h
│   │   ├── channeltunerequestimpl.h
│   │   ├── compimpl.h
│   │   ├── componentimpl.h
│   │   ├── componenttypeimpl.h
│   │   ├── dataserviceimpl.h
│   │   ├── deletedfiles.txt
│   │   ├── deviceeventimpl.h
│   │   ├── devimpl.h
│   │   ├── devsegimpl.h
│   │   ├── devseq.h
│   │   ├── dirs
│   │   ├── dsextend.cpp
│   │   ├── dsextend.h
│   │   ├── dvbslocatorimpl.h
│   │   ├── dvbstsimpl.h
│   │   ├── dvbtlocatorimpl.h
│   │   ├── dvbtsimpl.h
│   │   ├── dvbtunerequestimpl.h
│   │   ├── encoderimpl.h
│   │   ├── errsupp.h
│   │   ├── featureimpl.h
│   │   ├── fileplaybackimpl.h
│   │   ├── filterenum.h
│   │   ├── fwdseq.h
│   │   ├── inputimpl.h
│   │   ├── ksextend.h
│   │   ├── languagecomponenttypeimpl.h
│   │   ├── locatorimpl.h
│   │   ├── mpeg2componentimpl.h
│   │   ├── mpeg2componenttypeimpl.h
│   │   ├── mpeg2tunerequestimpl.h
│   │   ├── mtype.cpp
│   │   ├── mtype.h
│   │   ├── objectwithsiteimplsec.h
│   │   ├── objreghelp.h
│   │   ├── odsstream.h
│   │   ├── outputimpl.h
│   │   ├── pbsegimpl.h
│   │   ├── playbackimpl.h
│   │   ├── propertybag2impl.h
│   │   ├── readme.txt
│   │   ├── scalingrect.h
│   │   ├── seg.h
│   │   ├── segimpl.h
│   │   ├── segment.cpp
│   │   ├── stextend.h
│   │   ├── throw.h
│   │   ├── todo.txt
│   │   ├── trace.cpp
│   │   ├── trace.h
│   │   ├── tstring.h
│   │   ├── tunerequestimpl.h
│   │   ├── tunerimpl.h
│   │   ├── tuningspacecollectionimpl.h
│   │   ├── tuningspaceimpl.h
│   │   ├── videoinputimpl.h
│   │   ├── vidrect.h
│   │   ├── vidvidimpl.h
│   │   ├── vrsegimpl.h
│   │   ├── w32extend.h
│   │   ├── webdvdimpl.h
│   │   └── xdsimpl.h
│   ├── common.inc
│   ├── dirs
│   ├── makefil0
│   ├── makefile
│   └── qbuild.ver
├── embedded/
│   ├── build/
│   │   ├── directmusiccore_generated_regsettings.inf
│   │   ├── directsound_generated_regsettings.inf
│   │   ├── directsound_generated_regsettings_ads.inf
│   │   ├── directsound_generated_regsettings_pro.inf
│   │   ├── makefile
│   │   ├── mci_generated_regsettings.inf
│   │   ├── readme.txt
│   │   ├── soundrecorder_generated_regsettings.inf
│   │   ├── sources
│   │   └── vfwcore_generated_regsettings.inf
│   ├── 1394_av_c_protocol_driver_{dea900ff-e01c-487f-8910-7ab00ef64b7a}.sld
│   ├── a_v_core_{186ac6dc-d19b-426c-8fad-388de16ab25a}.sld
│   ├── acmcorecodecs_{85d30a45-9c19-47ea-9ae0-8ca8b6bbdb0f}.sld
│   ├── analog television.htm
│   ├── analog_tv_{6f6c078a-7fc1-456a-b5b5-3322af1a46b2}.sld
│   ├── audiocpl_{4fb38330-8c32-44e3-b7b4-a9bb4c0f7225}.sld
│   ├── audiovolumecontrol_{a1e4ab72-4c48-4100-931a-10000c9e9b73}.sld
│   ├── base audio streaming.htm
│   ├── ddrawex.sld
│   ├── digital television.htm
│   ├── digital_tv_{1d2d6d46-2327-4c58-a55c-14af27877bad}.sld
│   ├── direct3d_{5b54bd42-c0c8-46ae-8833-8395b34b2c10}.sld
│   ├── directinput_{feb7f53e-a3b9-4963-9ca9-794cc826a2e7}.sld
│   ├── directmusic-core_{7223dea8-32ea-4669-b40c-bf02da55e8fa}.sld
│   ├── directmusic-performance_{3f42ece9-ac4b-451c-874a-51329b30d004}.sld
│   ├── directmusic-scripting_{e1b21526-9ac4-4fea-990d-42a4a5ae2a58}.sld
│   ├── directmusic-style_{0a4d9df5-d011-4fbb-b1a7-63ff2e5b39ff}.sld
│   ├── directplay_{0b3ae125-484a-4922-9a60-d5d690f2b506}.sld
│   ├── directshow-asf_dmo_{898dada5-89c0-4445-b32c-eb8ba7c75218}.sld
│   ├── directshow-capture_{8e5fba62-6c40-477f-ab8e-5d7b945bfe56}.sld
│   ├── directshow-core_{bff8ca44-ed16-404b-b182-8f145dd913ed}.sld
│   ├── directshow-dexter_{c7649ff4-ae74-47be-b0a0-50998961f5f5}.sld
│   ├── directshow-dv_{decc6f6a-f7c8-4612-94a5-bb003fb4eef7}.sld
│   ├── directshow-dvd_{19570e2d-3d1c-482a-83ee-3a0664833c79}.sld
│   ├── directshow-mci_{7abb63cd-1135-417a-a5b5-3278c84c9dcb}.sld
│   ├── directshow-mmstream_{cb79e499-5f58-4150-b690-652f02027571}.sld
│   ├── directshow-mpeg2_{86179b02-1563-43d7-b09c-ebcdb189653b}.sld
│   ├── directshow-obsolete_{7565337f-5ff7-4f25-b04a-3eedf7731f91}.sld
│   ├── directshow-vfwwdm_{370a1a72-b6d4-424e-9eb1-f3f1165cb6ec}.sld
│   ├── directsound_{8bfd9af6-eb93-4c47-b079-3abcf6a70571}.sld
│   ├── directsoundvmax3d_{ca584638-a0da-4f0c-9852-f7490e2b25fc}.sld
│   ├── directvb_{c9059684-6db0-4d12-9aeb-0b0057a037d6}.sld
│   ├── directx_registry_info_{5fc0066e-17a7-4b8d-9e5b-6463397d508a}.sld
│   ├── dvr_{b8d91b09-0172-4656-a47e-dc742590a512}.sld
│   ├── dxdiag_{ded1755e-7af9-4fee-87f2-f469b8045b85}.sld
│   ├── encdec.sld
│   ├── irbus.sld
│   ├── ksuser_{00c24861-2aec-4ab2-9a1d-242db32f538c}.sld
│   ├── makefile
│   ├── mci_{f63a8a9f-32c4-4934-9ffd-09e337419305}.sld
│   ├── mediafiles_{3b34dd41-c2a7-467c-9e90-51ed009cadf4}.sld
│   ├── mmecore_{3a2a0f08-14fd-4a83-9313-6c41290a6985}.sld
│   ├── opengl_{50a7c085-569e-4c28-a28f-8b7175a8ab66}.sld
│   ├── roland_soundcanvas_sound_set_{134f28e6-cf64-4b7d-811d-e46db80b98e3}.sld
│   ├── soundrecorder_{8cb5140b-8f24-4aaf-9bbd-d62ac8e97f71}.sld
│   ├── sources
│   ├── stream_buffer_engine.sld
│   ├── streamclassinstall_{6c8a2483-7d71-47ab-b30c-114d37d1e96e}.sld
│   ├── teletext_{5a76951f-a173-48ff-884f-21a35b388286}.sld
│   ├── tv_common_{dac6d170-7ed8-4a50-8269-2667c6c1a9c6}.sld
│   ├── vfwcore_{72b58a6d-7756-43ca-8f16-f6501e2adc25}.sld
│   └── xp_sound_scheme.sld
├── inc/
│   ├── ddk/
│   │   └── blockdir
│   └── ddraw/
│       ├── ddagp.h
│       ├── ddd3dapi.h
│       ├── ddheap.h
│       ├── ddhelp.h
│       ├── ddreg.h
│       ├── dibeng.inc
│       ├── dpf.h
│       ├── dwininfo.h
│       ├── ids.h
│       ├── memalloc.h
│       └── w95help.h
├── lib/
│   └── mfc/
│       ├── i386/
│       │   ├── nafxcw.lib
│       │   ├── nafxcw.pdb
│       │   └── nafxcwd.lib
│       └── ia64/
│           └── nafxcw.lib
├── media/
│   ├── audiosrv/
│   │   ├── agfxs.cpp
│   │   ├── agfxs.h
│   │   ├── agfxsp.h
│   │   ├── audiosrv.acf
│   │   ├── audiosrv.cpp
│   │   ├── audiosrv.def
│   │   ├── audiosrv.idl
│   │   ├── audiosrv.rc
│   │   ├── audiosrv.reg
│   │   ├── debug.h
│   │   ├── ksi.cpp
│   │   ├── ksi.h
│   │   ├── list.h
│   │   ├── makefile
│   │   ├── mme.cpp
│   │   ├── mme.h
│   │   ├── reg.cpp
│   │   ├── reg.h
│   │   ├── sad.cpp
│   │   ├── sad.h
│   │   ├── service.c
│   │   ├── service.h
│   │   ├── sources
│   │   ├── ts.cpp
│   │   └── ts.h
│   ├── avi/
│   │   ├── avicap/
│   │   │   ├── avicap.d32
│   │   │   ├── avicap.h
│   │   │   ├── avicap.rc
│   │   │   ├── avicap.rcv
│   │   │   ├── avicap32.def
│   │   │   ├── avicap32.rc
│   │   │   ├── avicap32.rcv
│   │   │   ├── avicapi.h
│   │   │   ├── capavi.c
│   │   │   ├── capdib.c
│   │   │   ├── capdib.h
│   │   │   ├── capfile.c
│   │   │   ├── capframe.c
│   │   │   ├── capinit.c
│   │   │   ├── capio.c
│   │   │   ├── capmci.c
│   │   │   ├── capmisc.c
│   │   │   ├── cappal.c
│   │   │   ├── cappal.h
│   │   │   ├── capwin.c
│   │   │   ├── default.mk
│   │   │   ├── dibmap.c
│   │   │   ├── dibmap.h
│   │   │   ├── iaverage.c
│   │   │   ├── iaverage.h
│   │   │   ├── ivideo32.h
│   │   │   ├── libentry.asm
│   │   │   ├── makefile
│   │   │   ├── memcopy.asm
│   │   │   ├── mmdebug.h
│   │   │   ├── mmtimers.h
│   │   │   ├── msvideoi.h
│   │   │   ├── muldiv32.asm
│   │   │   ├── pentime.h
│   │   │   ├── profile.c
│   │   │   ├── profile.h
│   │   │   ├── readme.txt
│   │   │   ├── sources
│   │   │   ├── thunk32.c
│   │   │   ├── video.c
│   │   │   ├── video16.h
│   │   │   └── vidthunk.h
│   │   ├── avicap.16/
│   │   │   ├── avicap.def
│   │   │   ├── avicap.h
│   │   │   ├── avicap.rc
│   │   │   ├── avicap.rcv
│   │   │   ├── avicapi.h
│   │   │   ├── capavi.c
│   │   │   ├── capdib.c
│   │   │   ├── capdib.h
│   │   │   ├── capdriv.c
│   │   │   ├── capfile.c
│   │   │   ├── capframe.c
│   │   │   ├── capinit.c
│   │   │   ├── capmci.c
│   │   │   ├── capmisc.c
│   │   │   ├── capmisc.h
│   │   │   ├── cappal.c
│   │   │   ├── cappal.h
│   │   │   ├── capwin.c
│   │   │   ├── default.mk
│   │   │   ├── dibmap.c
│   │   │   ├── dibmap.h
│   │   │   ├── iaverage.c
│   │   │   ├── iaverage.h
│   │   │   ├── libentry.asm
│   │   │   ├── makefile
│   │   │   ├── memcopy.asm
│   │   │   ├── mmdebug.h
│   │   │   ├── msvideo.h
│   │   │   ├── muldiv32.asm
│   │   │   └── thunk.h
│   │   ├── avicap.io/
│   │   │   ├── avicap.d32
│   │   │   ├── avicap.h
│   │   │   ├── avicap32.rc
│   │   │   ├── avicap32.rcv
│   │   │   ├── avicapi.h
│   │   │   ├── capavi.c
│   │   │   ├── capdib.c
│   │   │   ├── capdib.h
│   │   │   ├── capfile.c
│   │   │   ├── capframe.c
│   │   │   ├── capinit.c
│   │   │   ├── capio.avf
│   │   │   ├── capio.c
│   │   │   ├── capmci.c
│   │   │   ├── capmisc.c
│   │   │   ├── cappal.c
│   │   │   ├── cappal.h
│   │   │   ├── capwin.c
│   │   │   ├── dibmap.c
│   │   │   ├── dibmap.h
│   │   │   ├── iaverage.c
│   │   │   ├── iaverage.h
│   │   │   ├── ivideo32.h
│   │   │   ├── makefile
│   │   │   ├── mmdebug.h
│   │   │   ├── mmtimers.h
│   │   │   ├── msvideoi.h
│   │   │   ├── pentime.h
│   │   │   ├── profile.c
│   │   │   ├── profile.h
│   │   │   ├── sources
│   │   │   ├── thunk32.c
│   │   │   ├── video.c
│   │   │   ├── video16.h
│   │   │   └── vidthunk.h
│   │   ├── avifile/
│   │   │   ├── acmcmprs/
│   │   │   │   ├── res/
│   │   │   │   │   └── usa/
│   │   │   │   │       ├── handler.rc
│   │   │   │   │       └── handler.rcv
│   │   │   │   ├── acmcmprs.cpp
│   │   │   │   ├── acmcmprs.def
│   │   │   │   ├── acmcps32.def
│   │   │   │   ├── factory.cpp
│   │   │   │   ├── handler.h
│   │   │   │   ├── makefile
│   │   │   │   ├── muldiv32.asm
│   │   │   │   └── sources
│   │   │   ├── aviplay/
│   │   │   │   ├── audplay.c
│   │   │   │   ├── audplay.h
│   │   │   │   ├── aviball.c
│   │   │   │   ├── aviplay.c
│   │   │   │   ├── aviplay.h
│   │   │   │   ├── aviview.c
│   │   │   │   ├── aviview.def
│   │   │   │   ├── aviview.h
│   │   │   │   ├── aviview.ico
│   │   │   │   ├── aviview.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── muldiv32.asm
│   │   │   │   └── sources
│   │   │   ├── aviview/
│   │   │   │   ├── audplay.c
│   │   │   │   ├── audplay.h
│   │   │   │   ├── aviball.c
│   │   │   │   ├── aviball.doc
│   │   │   │   ├── aviview.c
│   │   │   │   ├── aviview.def
│   │   │   │   ├── aviview.h
│   │   │   │   ├── aviview.ico
│   │   │   │   ├── aviview.rc
│   │   │   │   ├── aviview.txt
│   │   │   │   ├── cdib.c
│   │   │   │   ├── dibmap.c
│   │   │   │   ├── dibmap.h
│   │   │   │   ├── guid.c
│   │   │   │   ├── makefile
│   │   │   │   ├── muldiv32.asm
│   │   │   │   ├── palmap.c
│   │   │   │   ├── palmap.h
│   │   │   │   ├── regobjs.cpp
│   │   │   │   ├── regobjs.h
│   │   │   │   └── sources
│   │   │   ├── langplay/
│   │   │   │   ├── langplay.c
│   │   │   │   ├── langplay.def
│   │   │   │   ├── langplay.h
│   │   │   │   ├── langplay.ico
│   │   │   │   ├── langplay.rc
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── acmcmprs.cpp
│   │   │   ├── acmcmprs.h
│   │   │   ├── acmstub.asm
│   │   │   ├── afclip.c
│   │   │   ├── avicmprs.cpp
│   │   │   ├── avicmprs.h
│   │   │   ├── avifil32.def
│   │   │   ├── avifil32.reg
│   │   │   ├── avifile.cpp
│   │   │   ├── avifile.d
│   │   │   ├── avifile.d32
│   │   │   ├── avifile.def
│   │   │   ├── avifile.h
│   │   │   ├── avifile.rc
│   │   │   ├── avifile.rcv
│   │   │   ├── avifile.reg
│   │   │   ├── avifile.txt
│   │   │   ├── avifilei.h
│   │   │   ├── avifps.cpp
│   │   │   ├── avifps.h
│   │   │   ├── avigraph.c
│   │   │   ├── aviidx.cpp
│   │   │   ├── aviidx.h
│   │   │   ├── aviiface.h
│   │   │   ├── avilib.cpp
│   │   │   ├── avilibcf.cpp
│   │   │   ├── avimem.cpp
│   │   │   ├── avimem.h
│   │   │   ├── aviopts.c
│   │   │   ├── aviopts.dlg
│   │   │   ├── aviopts.h
│   │   │   ├── aviread.doc
│   │   │   ├── avireg.h
│   │   │   ├── avisave.c
│   │   │   ├── buffer.c
│   │   │   ├── buffer.h
│   │   │   ├── classobj.cpp
│   │   │   ├── cleanup.reg
│   │   │   ├── compobj.cpp
│   │   │   ├── debug.h
│   │   │   ├── default.mk
│   │   │   ├── device.cpp
│   │   │   ├── directio.cpp
│   │   │   ├── directio.h
│   │   │   ├── disk32.c
│   │   │   ├── disk32.h
│   │   │   ├── editstrm.cpp
│   │   │   ├── editstrm.h
│   │   │   ├── enumfetc.c
│   │   │   ├── enumfetc.h
│   │   │   ├── extra.cpp
│   │   │   ├── extra.h
│   │   │   ├── fakefile.cpp
│   │   │   ├── fakefile.h
│   │   │   ├── fileshar.cpp
│   │   │   ├── fileshar.h
│   │   │   ├── getframe.cpp
│   │   │   ├── makefile
│   │   │   ├── memcopy.asm
│   │   │   ├── mmdebug.h
│   │   │   ├── muldiv32.asm
│   │   │   ├── ole2stub.asm
│   │   │   ├── olehack.h
│   │   │   ├── olepriv.h
│   │   │   ├── profile.c
│   │   │   ├── profile.h
│   │   │   ├── readme.txt
│   │   │   ├── riffdisp.c
│   │   │   ├── riffdisp.h
│   │   │   ├── rlea.asm
│   │   │   ├── sources
│   │   │   ├── unmarsh.cpp
│   │   │   ├── unmarsh.h
│   │   │   ├── usage.txt
│   │   │   ├── wavefile.c
│   │   │   └── wavefile.h
│   │   ├── avifile.16/
│   │   │   ├── res/
│   │   │   │   └── usa/
│   │   │   │       ├── avifile.rc
│   │   │   │       ├── avifile.rcv
│   │   │   │       └── aviopts.dlg
│   │   │   ├── acmstub.asm
│   │   │   ├── afclip.c
│   │   │   ├── avicmprs.cpp
│   │   │   ├── avicmprs.h
│   │   │   ├── avifile.cpp
│   │   │   ├── avifile.d
│   │   │   ├── avifile.d32
│   │   │   ├── avifile.def
│   │   │   ├── avifile.h
│   │   │   ├── avifile.reg
│   │   │   ├── avifile.txt
│   │   │   ├── avifilei.h
│   │   │   ├── avifps.cpp
│   │   │   ├── avifps.h
│   │   │   ├── avigraph.c
│   │   │   ├── aviidx.cpp
│   │   │   ├── aviidx.h
│   │   │   ├── aviiface.h
│   │   │   ├── avilib.cpp
│   │   │   ├── avilibcf.cpp
│   │   │   ├── avimem.cpp
│   │   │   ├── avimem.h
│   │   │   ├── aviopts.c
│   │   │   ├── aviopts.h
│   │   │   ├── aviread.doc
│   │   │   ├── avireg.h
│   │   │   ├── avisave.c
│   │   │   ├── buffer.c
│   │   │   ├── buffer.h
│   │   │   ├── classobj.cpp
│   │   │   ├── cleanup.reg
│   │   │   ├── debug.h
│   │   │   ├── device.cpp
│   │   │   ├── editstrm.cpp
│   │   │   ├── editstrm.h
│   │   │   ├── enumfetc.c
│   │   │   ├── enumfetc.h
│   │   │   ├── extra.cpp
│   │   │   ├── extra.h
│   │   │   ├── fakefile.cpp
│   │   │   ├── fakefile.h
│   │   │   ├── fileshar.c
│   │   │   ├── fileshar.h
│   │   │   ├── getframe.cpp
│   │   │   ├── makefile
│   │   │   ├── makefile.nt
│   │   │   ├── memcopy.asm
│   │   │   ├── muldiv32.asm
│   │   │   ├── ole2stub.asm
│   │   │   ├── olepriv.h
│   │   │   ├── readme.txt
│   │   │   ├── riffdisp.c
│   │   │   ├── riffdisp.h
│   │   │   ├── rlea.asm
│   │   │   ├── unmarsh.cpp
│   │   │   ├── unmarsh.h
│   │   │   └── usage.txt
│   │   ├── bin.16/
│   │   │   ├── avicap.dll
│   │   │   ├── avicap.sym
│   │   │   ├── build.mk
│   │   │   ├── c1.err
│   │   │   ├── c13216.exe
│   │   │   ├── c1xx3216.exe
│   │   │   ├── c23.err
│   │   │   ├── c23216.exe
│   │   │   ├── c23pcd.exe
│   │   │   ├── c33216.exe
│   │   │   ├── cl.def
│   │   │   ├── cl.err
│   │   │   ├── cl.exe
│   │   │   ├── cl.msg
│   │   │   ├── current.sts
│   │   │   ├── cvpack.exe
│   │   │   ├── cvtomf.exe
│   │   │   ├── dosxnt.exe
│   │   │   ├── eed1can.dll
│   │   │   ├── eed1cxx.dll
│   │   │   ├── eew0can.dll
│   │   │   ├── eew0cxx.dll
│   │   │   ├── emd1d1.dll
│   │   │   ├── emw0w0.dll
│   │   │   ├── exehdr.exe
│   │   │   ├── implib.exe
│   │   │   ├── lib.exe
│   │   │   ├── link.exe
│   │   │   ├── mapsym.exe
│   │   │   ├── masm.exe
│   │   │   ├── mc.exe
│   │   │   ├── mc.txt
│   │   │   ├── mkpublic.exe
│   │   │   ├── ml.err
│   │   │   ├── ml.exe
│   │   │   ├── mlx.exe
│   │   │   ├── nmd1pcd.dll
│   │   │   ├── nmw0pcd.dll
│   │   │   ├── project.mk
│   │   │   ├── q23.exe
│   │   │   ├── rc.exe
│   │   │   ├── rc32.exe
│   │   │   ├── rcdll.dll
│   │   │   ├── rcdump.exe
│   │   │   ├── rcpp.err
│   │   │   ├── rcpp.exe
│   │   │   ├── sbrpack.exe
│   │   │   ├── shd1.dll
│   │   │   ├── shw0.dll
│   │   │   ├── tld1loc.dll
│   │   │   ├── tlw0loc.dll
│   │   │   └── trace.exe
│   │   ├── compman/
│   │   │   ├── res/
│   │   │   │   └── usa/
│   │   │   │       └── icm.rc
│   │   │   ├── compddk.h
│   │   │   ├── compman.c
│   │   │   ├── compman.h
│   │   │   ├── compman.txt
│   │   │   ├── compmani.h
│   │   │   ├── compmn16.h
│   │   │   ├── debug.h
│   │   │   ├── default.mk
│   │   │   ├── icm.c
│   │   │   ├── icm.rc
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── thunk.c
│   │   │   ├── thunk.h
│   │   │   └── thunks.h
│   │   ├── compman.16/
│   │   │   ├── res/
│   │   │   │   └── usa/
│   │   │   │       └── icm.rc
│   │   │   ├── compddk.h
│   │   │   ├── compman.c
│   │   │   ├── compman.h
│   │   │   ├── compman.txt
│   │   │   ├── icm.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── thunks.h
│   │   │   └── vidthunk.h
│   │   ├── dispdb32/
│   │   │   ├── dispdb32.c
│   │   │   ├── dispdb32.def
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── drawdib/
│   │   │   ├── dva/
│   │   │   │   ├── test/
│   │   │   │   │   ├── fill.asm
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── qa.c
│   │   │   │   │   ├── qa.def
│   │   │   │   │   ├── qa.h
│   │   │   │   │   ├── qa.ico
│   │   │   │   │   └── qa.rc
│   │   │   │   ├── dibeng.inc
│   │   │   │   ├── dva.c
│   │   │   │   ├── dva.h
│   │   │   │   ├── dvaati.c
│   │   │   │   ├── dvaclip.c
│   │   │   │   ├── dvaddi.h
│   │   │   │   ├── dvaddi.inc
│   │   │   │   ├── dvadib.c
│   │   │   │   ├── dvavga.c
│   │   │   │   ├── lockbm.c
│   │   │   │   ├── lockbm.h
│   │   │   │   ├── makefile
│   │   │   │   └── vflat.asm
│   │   │   ├── profdisp/
│   │   │   │   ├── makefile
│   │   │   │   ├── profdisp.c
│   │   │   │   ├── profdisp.def
│   │   │   │   ├── profdisp.rc
│   │   │   │   └── sources
│   │   │   ├── dcilink.h
│   │   │   ├── default.mk
│   │   │   ├── dith666.c
│   │   │   ├── dith666.h
│   │   │   ├── dith775.c
│   │   │   ├── dith775.h
│   │   │   ├── dither.c
│   │   │   ├── dither.h
│   │   │   ├── dpal775.h
│   │   │   ├── drawdib.c
│   │   │   ├── drawdib.h
│   │   │   ├── drawdibi.h
│   │   │   ├── dtab775.h
│   │   │   ├── lockbm.c
│   │   │   ├── lockbm.h
│   │   │   ├── look775.h
│   │   │   ├── makefile
│   │   │   ├── profdisp.c
│   │   │   ├── profdisp.h
│   │   │   ├── setdi.c
│   │   │   ├── setdi.h
│   │   │   ├── sources
│   │   │   ├── stretch.h
│   │   │   └── stretchc.c
│   │   ├── drawdib.16/
│   │   │   ├── dcilib/
│   │   │   │   ├── dciddi.h
│   │   │   │   ├── dciddi.inc
│   │   │   │   ├── dcilib.c
│   │   │   │   ├── dciman.c
│   │   │   │   ├── dciman.h
│   │   │   │   ├── dibeng.inc
│   │   │   │   ├── dva.c
│   │   │   │   ├── dva.h
│   │   │   │   ├── dvaati.c
│   │   │   │   ├── dvaclip.c
│   │   │   │   ├── dvaddi.h
│   │   │   │   ├── dvaddi.inc
│   │   │   │   ├── dvadib.c
│   │   │   │   ├── dvathun.c
│   │   │   │   ├── dvatst.exe
│   │   │   │   ├── dvavga.c
│   │   │   │   ├── dvavlb.c
│   │   │   │   ├── lockbm.c
│   │   │   │   ├── lockbm.h
│   │   │   │   ├── makefile
│   │   │   │   ├── readme.txt
│   │   │   │   ├── vflat.asm
│   │   │   │   └── vflatd.inc
│   │   │   ├── ddt/
│   │   │   │   ├── ddt.c
│   │   │   │   ├── ddt.def
│   │   │   │   ├── ddt.h
│   │   │   │   ├── ddt.ico
│   │   │   │   ├── ddt.rc
│   │   │   │   └── makefile
│   │   │   ├── dva/
│   │   │   │   ├── dibeng.inc
│   │   │   │   ├── dva.c
│   │   │   │   ├── dva.h
│   │   │   │   ├── dvaati.c
│   │   │   │   ├── dvaclip.c
│   │   │   │   ├── dvaddi.h
│   │   │   │   ├── dvaddi.inc
│   │   │   │   ├── dvadib.c
│   │   │   │   ├── dvathun.c
│   │   │   │   ├── dvavga.c
│   │   │   │   ├── dvavlb.c
│   │   │   │   ├── lockbm.c
│   │   │   │   ├── lockbm.h
│   │   │   │   ├── makefile
│   │   │   │   └── vflat.asm
│   │   │   ├── vflatd/
│   │   │   │   ├── dos/
│   │   │   │   │   └── usa/
│   │   │   │   │       ├── dva.386
│   │   │   │   │       └── vflatd.386
│   │   │   │   ├── makefile
│   │   │   │   ├── vflatd.asm
│   │   │   │   ├── vflatd.def
│   │   │   │   └── vflatd.inc
│   │   │   ├── cmacro32.inc
│   │   │   ├── dcilib.lib
│   │   │   ├── dith666.c
│   │   │   ├── dith666.h
│   │   │   ├── dith666a.asm
│   │   │   ├── dith775.c
│   │   │   ├── dith775.h
│   │   │   ├── dith775a.asm
│   │   │   ├── dither.c
│   │   │   ├── dither.h
│   │   │   ├── dither8.asm
│   │   │   ├── dpal775.h
│   │   │   ├── drawdib.c
│   │   │   ├── drawdib.h
│   │   │   ├── drawdibi.h
│   │   │   ├── dtab775.h
│   │   │   ├── flat.asm
│   │   │   ├── flat.h
│   │   │   ├── flat.inc
│   │   │   ├── lockbm.c
│   │   │   ├── lockbm.h
│   │   │   ├── look775.h
│   │   │   ├── makefile
│   │   │   ├── mapa.asm
│   │   │   ├── profdisp.c
│   │   │   ├── profdisp.h
│   │   │   ├── setdi.c
│   │   │   ├── setdi.h
│   │   │   ├── setdi16.asm
│   │   │   ├── setdi24.asm
│   │   │   ├── setdi32.asm
│   │   │   ├── setdi8.asm
│   │   │   ├── sources
│   │   │   ├── stretch.asm
│   │   │   ├── stretch.h
│   │   │   └── stretchc.c
│   │   ├── inc/
│   │   │   ├── aviffmt.h
│   │   │   ├── avifmt.h
│   │   │   ├── aviver.h
│   │   │   ├── aviver.ver
│   │   │   ├── bidi.h
│   │   │   ├── capdll.h
│   │   │   ├── defdlg.dlg
│   │   │   ├── defdlg.h
│   │   │   ├── dispdib.h
│   │   │   ├── mdkver.h
│   │   │   ├── medbits.h
│   │   │   ├── meddibs.h
│   │   │   ├── mediaman.h
│   │   │   ├── medwave.h
│   │   │   ├── ntavi.h
│   │   │   ├── oldavift.h
│   │   │   ├── targa.h
│   │   │   ├── ver.h
│   │   │   ├── vernum.h
│   │   │   ├── vfw.w
│   │   │   ├── waveff.h
│   │   │   ├── wincom.h
│   │   │   └── wrkbench.h
│   │   ├── inc.16/
│   │   │   ├── !!!.dif
│   │   │   ├── alias.h
│   │   │   ├── appletp.h
│   │   │   ├── assert.h
│   │   │   ├── avicap.h
│   │   │   ├── avifile.h
│   │   │   ├── avifmt.h
│   │   │   ├── aviiface.h
│   │   │   ├── bios.h
│   │   │   ├── bmpublic.h
│   │   │   ├── boot.inc
│   │   │   ├── cderr.h
│   │   │   ├── cmacros.inc
│   │   │   ├── cobjps.h
│   │   │   ├── coguid.h
│   │   │   ├── colordlg.h
│   │   │   ├── comdev.h
│   │   │   ├── commctrl.h
│   │   │   ├── commdlg.h
│   │   │   ├── common.ver
│   │   │   ├── compddk.h
│   │   │   ├── compman.h
│   │   │   ├── compobj.h
│   │   │   ├── conio.h
│   │   │   ├── cpl.h
│   │   │   ├── ctype.h
│   │   │   ├── custcntl.h
│   │   │   ├── dbcs.h
│   │   │   ├── dde.h
│   │   │   ├── ddeml.h
│   │   │   ├── devinfo.h
│   │   │   ├── digitalv.h
│   │   │   ├── digitalv.rc
│   │   │   ├── direct.h
│   │   │   ├── dispatch.h
│   │   │   ├── dispdib.h
│   │   │   ├── dlgs.h
│   │   │   ├── dos.h
│   │   │   ├── dosdll.h
│   │   │   ├── doserr.h
│   │   │   ├── dpmi.inc
│   │   │   ├── drawdib.h
│   │   │   ├── drivinit.h
│   │   │   ├── dskmaint.h
│   │   │   ├── dvobj.h
│   │   │   ├── dwconfig.inc
│   │   │   ├── err.h
│   │   │   ├── errno.h
│   │   │   ├── fce.h
│   │   │   ├── fcext.h
│   │   │   ├── fcntl.h
│   │   │   ├── find.h
│   │   │   ├── float.h
│   │   │   ├── fstream.h
│   │   │   ├── graph.h
│   │   │   ├── idf.h
│   │   │   ├── ime31.h
│   │   │   ├── imm.h
│   │   │   ├── inc.mk
│   │   │   ├── initguid.h
│   │   │   ├── instver.h
│   │   │   ├── int31.inc
│   │   │   ├── internat.h
│   │   │   ├── io.h
│   │   │   ├── iomanip.h
│   │   │   ├── ios.h
│   │   │   ├── iostream.h
│   │   │   ├── istream.h
│   │   │   ├── limits.h
│   │   │   ├── locale.h
│   │   │   ├── lzdos.h
│   │   │   ├── lzexpand.h
│   │   │   ├── makefile
│   │   │   ├── malloc.h
│   │   │   ├── math.h
│   │   │   ├── mci.rc
│   │   │   ├── mciavi.h
│   │   │   ├── mciwnd.h
│   │   │   ├── mdequ.inc
│   │   │   ├── mdstring.inc
│   │   │   ├── memory.h
│   │   │   ├── mmddk.h
│   │   │   ├── mmddk.inc
│   │   │   ├── mmreg.h
│   │   │   ├── mmsystem.h
│   │   │   ├── mmsystem.inc
│   │   │   ├── model.inc
│   │   │   ├── moniker.h
│   │   │   ├── mpr.h
│   │   │   ├── mrci.inc
│   │   │   ├── msacm.h
│   │   │   ├── msacmdlg.dlg
│   │   │   ├── msacmdlg.h
│   │   │   ├── msacmdrv.h
│   │   │   ├── msprintx.h
│   │   │   ├── msshrui.h
│   │   │   ├── msviddrv.h
│   │   │   ├── msvideo.h
│   │   │   ├── multinet.h
│   │   │   ├── nddeapi.h
│   │   │   ├── netdi.h
│   │   │   ├── new.h
│   │   │   ├── newexe.h
│   │   │   ├── oldboot.inc
│   │   │   ├── ole.h
│   │   │   ├── ole1cls.h
│   │   │   ├── ole2.h
│   │   │   ├── ole2ver.h
│   │   │   ├── oleguid.h
│   │   │   ├── olenls.h
│   │   │   ├── ostream.h
│   │   │   ├── penapi.txt
│   │   │   ├── penreg.h
│   │   │   ├── penwin.h
│   │   │   ├── pgchart.h
│   │   │   ├── pif.h
│   │   │   ├── pif.inc
│   │   │   ├── plan16.h
│   │   │   ├── port1632.h
│   │   │   ├── print.h
│   │   │   ├── process.h
│   │   │   ├── prsht.h
│   │   │   ├── ptypes16.h
│   │   │   ├── pwin16.h
│   │   │   ├── regapi.h
│   │   │   ├── scode.h
│   │   │   ├── scrnsave.h
│   │   │   ├── sdmerror.h
│   │   │   ├── search.h
│   │   │   ├── setjmp.h
│   │   │   ├── setup4.h
│   │   │   ├── setupx.h
│   │   │   ├── share.h
│   │   │   ├── shell.h
│   │   │   ├── shellapi.h
│   │   │   ├── shlguid.h
│   │   │   ├── shlobj.h
│   │   │   ├── signal.h
│   │   │   ├── skbapi.h
│   │   │   ├── spool.h
│   │   │   ├── spstup.h
│   │   │   ├── sregapi.h
│   │   │   ├── stdarg.h
│   │   │   ├── stddef.h
│   │   │   ├── stdio.h
│   │   │   ├── stdiostr.h
│   │   │   ├── stdlib.h
│   │   │   ├── storage.h
│   │   │   ├── streamb.h
│   │   │   ├── stress.h
│   │   │   ├── string.h
│   │   │   ├── strstrea.h
│   │   │   ├── style.h
│   │   │   ├── syscall.h
│   │   │   ├── sysdetmg.h
│   │   │   ├── tapi.h
│   │   │   ├── testing.h
│   │   │   ├── thunks.h
│   │   │   ├── time.h
│   │   │   ├── toolhelp.h
│   │   │   ├── toolhelp.inc
│   │   │   ├── tspi.h
│   │   │   ├── userproc.h
│   │   │   ├── valid.h
│   │   │   ├── varargs.h
│   │   │   ├── variant.h
│   │   │   ├── vcr.h
│   │   │   ├── vcr.rc
│   │   │   ├── ver.h
│   │   │   ├── version.h
│   │   │   ├── vfw.h
│   │   │   ├── vmemory.h
│   │   │   ├── w32sys.h
│   │   │   ├── wfext.h
│   │   │   ├── win32.h
│   │   │   ├── winboot.inc
│   │   │   ├── windefs.inc
│   │   │   ├── windisk.h
│   │   │   ├── windows.h
│   │   │   ├── windows.inc
│   │   │   ├── windowsx.h
│   │   │   ├── winerror.h
│   │   │   ├── winexp.h
│   │   │   ├── winmem32.h
│   │   │   ├── winnet.h
│   │   │   ├── winnetwk.h
│   │   │   ├── winsock.h
│   │   │   └── woahack.h
│   │   ├── lib.16/
│   │   │   ├── avicap.lib
│   │   │   ├── commdlg.lib
│   │   │   ├── compobj.lib
│   │   │   ├── libw.lib
│   │   │   ├── mdllcew.lib
│   │   │   ├── mmsystem.lib
│   │   │   ├── msacm.lib
│   │   │   ├── ole2.lib
│   │   │   ├── shell.lib
│   │   │   ├── ver.lib
│   │   │   └── vfw.lib
│   │   ├── mciavi.16/
│   │   │   ├── res/
│   │   │   │   └── usa/
│   │   │   │       ├── cnfgdlg.dlg
│   │   │   │       ├── mciavi.16
│   │   │   │       ├── mciavi.rc
│   │   │   │       ├── mciavi.rcv
│   │   │   │       ├── mciavi32.mci
│   │   │   │       ├── people.cry
│   │   │   │       └── people.txt
│   │   │   ├── avidraw.c
│   │   │   ├── aviffmt.h
│   │   │   ├── avifilex.h
│   │   │   ├── aviopen.c
│   │   │   ├── aviplay.c
│   │   │   ├── avisound.c
│   │   │   ├── avitask.c
│   │   │   ├── avitask.h
│   │   │   ├── cnfgdlg.h
│   │   │   ├── common.c
│   │   │   ├── common.h
│   │   │   ├── config.c
│   │   │   ├── default.mk
│   │   │   ├── device.c
│   │   │   ├── drawproc.c
│   │   │   ├── drvproc.c
│   │   │   ├── fullproc.c
│   │   │   ├── graphic.c
│   │   │   ├── graphic.h
│   │   │   ├── libinit.asm
│   │   │   ├── makefile
│   │   │   ├── math.asm
│   │   │   ├── mciavi.def
│   │   │   ├── mciavi.h
│   │   │   ├── mciavi.mci
│   │   │   ├── mciavi.txt
│   │   │   ├── mciavi32.def
│   │   │   ├── mciavi32.rc
│   │   │   ├── ntaviprt.h
│   │   │   ├── sources
│   │   │   └── window.c
│   │   ├── mciavi32/
│   │   │   ├── encrypt/
│   │   │   │   ├── encrypt.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── res/
│   │   │   │   └── usa/
│   │   │   │       ├── mciavi32.rc
│   │   │   │       ├── people.cry
│   │   │   │       └── people.txt
│   │   │   ├── vfw16/
│   │   │   │   ├── avicap.dll
│   │   │   │   ├── avicap.sym
│   │   │   │   ├── avifile.dll
│   │   │   │   ├── mciavi.drv
│   │   │   │   ├── mciavi.sym
│   │   │   │   ├── mciseq.drv
│   │   │   │   ├── mciwave.drv
│   │   │   │   ├── msvideo.dll
│   │   │   │   └── msvideo.sym
│   │   │   ├── avidraw.c
│   │   │   ├── aviffmt.h
│   │   │   ├── avifilex.h
│   │   │   ├── aviopen.c
│   │   │   ├── aviplay.c
│   │   │   ├── aviread.c
│   │   │   ├── aviread.h
│   │   │   ├── avisound.c
│   │   │   ├── avitask.c
│   │   │   ├── avitask.h
│   │   │   ├── cnfgdlg.dlg
│   │   │   ├── cnfgdlg.h
│   │   │   ├── common.c
│   │   │   ├── common.h
│   │   │   ├── config.c
│   │   │   ├── default.mk
│   │   │   ├── device.c
│   │   │   ├── drawproc.c
│   │   │   ├── drvproc.c
│   │   │   ├── fullproc.c
│   │   │   ├── gmem.h
│   │   │   ├── graph16.c
│   │   │   ├── graphic.c
│   │   │   ├── graphic.h
│   │   │   ├── init.c
│   │   │   ├── libinit.asm
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mciavi.def
│   │   │   ├── mciavi.h
│   │   │   ├── mciavi.mci
│   │   │   ├── mciavi.rc
│   │   │   ├── mciavi.rcv
│   │   │   ├── mciavi.txt
│   │   │   ├── mciavi32.def
│   │   │   ├── mciavi32.mci
│   │   │   ├── mciavi32.prf
│   │   │   ├── nocrap.h
│   │   │   ├── ntaviprt.h
│   │   │   ├── palettes.txt
│   │   │   ├── profile.c
│   │   │   ├── profile.h
│   │   │   ├── sources
│   │   │   ├── vfw.ico
│   │   │   └── window.c
│   │   ├── mciwnd/
│   │   │   ├── bmpload.c
│   │   │   ├── ctlspriv.h
│   │   │   ├── cutils.c
│   │   │   ├── makefile
│   │   │   ├── mciwnd.c
│   │   │   ├── mciwnd.d
│   │   │   ├── mciwnd.def
│   │   │   ├── mciwnd.doc
│   │   │   ├── mciwnd.h
│   │   │   ├── mciwndi.h
│   │   │   ├── mplayer.ico
│   │   │   ├── muldiv32.c
│   │   │   ├── muldiv32.h
│   │   │   ├── preview.c
│   │   │   ├── preview.h
│   │   │   ├── sources
│   │   │   ├── strings.h
│   │   │   ├── strings.rc
│   │   │   ├── thumb.bmp
│   │   │   ├── thumb.hex
│   │   │   ├── toolbar.bmp
│   │   │   ├── toolbar.c
│   │   │   ├── toolbar.hex
│   │   │   ├── trackbar.c
│   │   │   └── tracki.h
│   │   ├── mciwnd.16/
│   │   │   ├── bin/
│   │   │   │   └── dos/
│   │   │   │       └── hex.exe
│   │   │   ├── res/
│   │   │   │   └── usa/
│   │   │   │       ├── movplay.rc
│   │   │   │       └── movplay.rcv
│   │   │   ├── bmpload.c
│   │   │   ├── commctrl.h
│   │   │   ├── ctlspriv.h
│   │   │   ├── cutils.c
│   │   │   ├── makefile
│   │   │   ├── mciwnd.c
│   │   │   ├── mciwnd.d
│   │   │   ├── mciwnd.h
│   │   │   ├── mciwndi.h
│   │   │   ├── movplay.c
│   │   │   ├── movplay.def
│   │   │   ├── movplay.h
│   │   │   ├── movplay.ico
│   │   │   ├── mplayer.ico
│   │   │   ├── muldiv32.asm
│   │   │   ├── muldiv32.c
│   │   │   ├── muldiv32.h
│   │   │   ├── preview.c
│   │   │   ├── preview.h
│   │   │   ├── strings.rc
│   │   │   ├── thumb.bmp
│   │   │   ├── toolbar.bmp
│   │   │   ├── toolbar.c
│   │   │   ├── trackbar.c
│   │   │   └── tracki.h
│   │   ├── msrle/
│   │   │   ├── res/
│   │   │   │   └── usa/
│   │   │   │       ├── msrle.rc
│   │   │   │       └── msrle.rcv
│   │   │   ├── drvproc.c
│   │   │   ├── makefile
│   │   │   ├── msrle.c
│   │   │   ├── msrle.def
│   │   │   ├── msrle.h
│   │   │   ├── msrle.rc
│   │   │   ├── msrle.rcv
│   │   │   ├── msrle32.def
│   │   │   ├── profile.c
│   │   │   ├── profile.h
│   │   │   ├── rle.c
│   │   │   ├── rlec.c
│   │   │   └── sources
│   │   ├── msvidc/
│   │   │   ├── res/
│   │   │   │   └── usa/
│   │   │   │       ├── msvidc.rc
│   │   │   │       └── msvidc.rcv
│   │   │   ├── compress.c
│   │   │   ├── compress.h
│   │   │   ├── debug.c
│   │   │   ├── decmprss.c
│   │   │   ├── decmprss.h
│   │   │   ├── drvproc.c
│   │   │   ├── invcmap.c
│   │   │   ├── makefile
│   │   │   ├── msvidc.c
│   │   │   ├── msvidc.def
│   │   │   ├── msvidc.h
│   │   │   ├── msvidc.rc
│   │   │   ├── msvidc.rcv
│   │   │   ├── msvidc32.def
│   │   │   ├── msvidc32.prf
│   │   │   ├── profile.h
│   │   │   └── sources
│   │   ├── msvideo.16/
│   │   │   ├── res/
│   │   │   │   └── usa/
│   │   │   │       ├── msvideo.rc
│   │   │   │       └── msvideo.rcv
│   │   │   ├── debug.asm
│   │   │   ├── dpmipage.asm
│   │   │   ├── init.c
│   │   │   ├── libentry.asm
│   │   │   ├── makefile
│   │   │   ├── mplayer.ico
│   │   │   ├── msviddrv.h
│   │   │   ├── msvideo.def
│   │   │   ├── msvideo.h
│   │   │   ├── msvideoi.h
│   │   │   ├── thunk16.c
│   │   │   ├── thunks.h
│   │   │   ├── video.c
│   │   │   └── vidthunk.h
│   │   ├── nec_98/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── verinfo.16/
│   │   │   ├── verinfo.h
│   │   │   ├── verinfo.mk
│   │   │   └── verinfo.ver
│   │   ├── vidcap32/
│   │   │   ├── arrow.c
│   │   │   ├── arrow.h
│   │   │   ├── buttons.bmp
│   │   │   ├── dialogs.c
│   │   │   ├── dialogs.h
│   │   │   ├── help.c
│   │   │   ├── help.h
│   │   │   ├── makefile
│   │   │   ├── profile.c
│   │   │   ├── profile.h
│   │   │   ├── rlmeter.c
│   │   │   ├── rlmeter.h
│   │   │   ├── sources
│   │   │   ├── status.c
│   │   │   ├── status.h
│   │   │   ├── toolbar.c
│   │   │   ├── toolbar.h
│   │   │   ├── vidcap.c
│   │   │   ├── vidcap.def
│   │   │   ├── vidcap.dlg
│   │   │   ├── vidcap.h
│   │   │   ├── vidcap.hlp
│   │   │   ├── vidcap.ico
│   │   │   ├── vidcap.rc
│   │   │   ├── vidcap32.def
│   │   │   ├── vidframe.c
│   │   │   └── vidframe.h
│   │   ├── video/
│   │   │   ├── messages/
│   │   │   │   └── usa/
│   │   │   │       ├── video.rc
│   │   │   │       ├── video.rcv
│   │   │   │       └── video32.rc
│   │   │   ├── res/
│   │   │   │   └── usa/
│   │   │   │       ├── msvideo.rc
│   │   │   │       └── msvideo.rcv
│   │   │   ├── compdef.h
│   │   │   ├── compmn16.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── default.mk
│   │   │   ├── dpmipage.asm
│   │   │   ├── init.c
│   │   │   ├── ivideo32.h
│   │   │   ├── libentry.asm
│   │   │   ├── makefile
│   │   │   ├── mplayer.ico
│   │   │   ├── msvfw32.def
│   │   │   ├── msvfw32.prf
│   │   │   ├── msviddrv.h
│   │   │   ├── msvideo.def
│   │   │   ├── msvideo.h
│   │   │   ├── msvideo.rc
│   │   │   ├── msvideo.rcv
│   │   │   ├── msvideo.x
│   │   │   ├── msvideoi.h
│   │   │   ├── profile.c
│   │   │   ├── profile.h
│   │   │   ├── sources
│   │   │   ├── thunk32.c
│   │   │   ├── toolbar.bmp
│   │   │   ├── video.c
│   │   │   └── vidthunk.h
│   │   ├── clock.avi
│   │   ├── dirs
│   │   └── make16.bat
│   ├── cdplayer/
│   │   ├── buttons.c
│   │   ├── buttons.h
│   │   ├── cdapi.c
│   │   ├── cdapi.h
│   │   ├── cdapimci.c
│   │   ├── cdctrls.bmp
│   │   ├── cdplayer.c
│   │   ├── cdplayer.h
│   │   ├── cdplayer.ico
│   │   ├── cdplayer.prf
│   │   ├── cdplayer.rc
│   │   ├── cdplayer.rcv
│   │   ├── commands.c
│   │   ├── commands.h
│   │   ├── database.c
│   │   ├── database.h
│   │   ├── default.mk
│   │   ├── diskinfo.c
│   │   ├── diskinfo.h
│   │   ├── dragdrop.c
│   │   ├── dragdrop.h
│   │   ├── drop.cur
│   │   ├── dropcpy.cur
│   │   ├── dropdel.cur
│   │   ├── helpids.h
│   │   ├── insert.ico
│   │   ├── ledwnd.c
│   │   ├── ledwnd.h
│   │   ├── literals.c
│   │   ├── literals.h
│   │   ├── makefile
│   │   ├── playcda.ico
│   │   ├── preferen.c
│   │   ├── preferen.h
│   │   ├── resource.h
│   │   ├── scan.c
│   │   ├── scan.h
│   │   ├── sources
│   │   ├── toolbar.bmp
│   │   ├── toolbar1.bmp
│   │   ├── toolbar2.bmp
│   │   ├── toolbar3.bmp
│   │   ├── track.bmp
│   │   ├── trklst.c
│   │   └── trklst.h
│   ├── deluxe2/
│   │   ├── cdnet/
│   │   │   ├── res/
│   │   │   │   └── newdisc.ico
│   │   │   ├── cdnet.h
│   │   │   ├── cdnet.rc
│   │   │   ├── condlg.cpp
│   │   │   ├── condlg.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── getinfo.cpp
│   │   │   ├── getinfo.h
│   │   │   ├── makefile
│   │   │   ├── netres.h
│   │   │   └── sources
│   │   ├── cdopt/
│   │   │   ├── res/
│   │   │   │   ├── cd.ico
│   │   │   │   ├── cdcollec.ico
│   │   │   │   ├── cdstack.ico
│   │   │   │   ├── cdvol.ico
│   │   │   │   ├── drop.cur
│   │   │   │   ├── dropcpy.cur
│   │   │   │   ├── dropdel.cur
│   │   │   │   ├── insert.ico
│   │   │   │   ├── newdisc.ico
│   │   │   │   ├── smallcd.ico
│   │   │   │   ├── smallcd1.ico
│   │   │   │   ├── song.ico
│   │   │   │   ├── titleclo.ico
│   │   │   │   ├── titleope.ico
│   │   │   │   └── track.bmp
│   │   │   ├── cddata.cpp
│   │   │   ├── cddata.h
│   │   │   ├── cdopt.h
│   │   │   ├── cdopt.rc
│   │   │   ├── cdopti.h
│   │   │   ├── cdoptimp.cpp
│   │   │   ├── cdoptimp.h
│   │   │   ├── cdread.cpp
│   │   │   ├── cdread.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── dragdrop.cpp
│   │   │   ├── helpids.h
│   │   │   ├── listedit.cpp
│   │   │   ├── makefile
│   │   │   ├── optres.h
│   │   │   ├── playlist.cpp
│   │   │   ├── playopts.cpp
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── sqlobj.cpp
│   │   │   ├── sqlobj.h
│   │   │   ├── titleopt.cpp
│   │   │   └── volopt.cpp
│   │   ├── cdplay/
│   │   │   ├── res/
│   │   │   │   ├── cdlogo.bmp
│   │   │   │   ├── cdlogo16.bmp
│   │   │   │   ├── cursor1.cur
│   │   │   │   ├── download.avi
│   │   │   │   ├── modes.avi
│   │   │   │   └── playing.avi
│   │   │   ├── cdapi.h
│   │   │   ├── cdapimci.cpp
│   │   │   ├── cdplay.cpp
│   │   │   ├── cdplay.h
│   │   │   ├── cdplay.rc
│   │   │   ├── cdplayer.cpp
│   │   │   ├── cdplayer.h
│   │   │   ├── commands.cpp
│   │   │   ├── commands.h
│   │   │   ├── database.cpp
│   │   │   ├── database.h
│   │   │   ├── dib.cpp
│   │   │   ├── dib.h
│   │   │   ├── dragdrop.h
│   │   │   ├── helpids.h
│   │   │   ├── ledwnd.cpp
│   │   │   ├── ledwnd.h
│   │   │   ├── literals.cpp
│   │   │   ├── literals.h
│   │   │   ├── makefile
│   │   │   ├── mmcomp.cpp
│   │   │   ├── playres.h
│   │   │   ├── scan.cpp
│   │   │   ├── scan.h
│   │   │   ├── sources
│   │   │   ├── trklst.cpp
│   │   │   └── trklst.h
│   │   ├── logos/
│   │   │   ├── n2k.bmp
│   │   │   └── tunes.bmp
│   │   ├── main/
│   │   │   ├── res/
│   │   │   │   ├── frame.bmp
│   │   │   │   ├── frame16.bmp
│   │   │   │   ├── framehi.bmp
│   │   │   │   ├── icon_cov.ico
│   │   │   │   ├── icon_eje.ico
│   │   │   │   ├── icon_ffw.ico
│   │   │   │   ├── icon_min.ico
│   │   │   │   ├── icon_mod.ico
│   │   │   │   ├── icon_nex.ico
│   │   │   │   ├── icon_pau.ico
│   │   │   │   ├── icon_ply.ico
│   │   │   │   ├── icon_pre.ico
│   │   │   │   ├── icon_rew.ico
│   │   │   │   ├── icon_sto.ico
│   │   │   │   ├── icon_sys.ico
│   │   │   │   ├── icon_vmi.ico
│   │   │   │   ├── icon_vpl.ico
│   │   │   │   ├── intro.ico
│   │   │   │   ├── knob16.bmp
│   │   │   │   ├── knobhi.bmp
│   │   │   │   ├── knobt16.bmp
│   │   │   │   ├── knobtab.bmp
│   │   │   │   ├── knobthi.bmp
│   │   │   │   ├── light.bmp
│   │   │   │   ├── light16.bmp
│   │   │   │   ├── lighthi.bmp
│   │   │   │   ├── litedim.bmp
│   │   │   │   ├── litemask.bmp
│   │   │   │   ├── mutehand.cur
│   │   │   │   ├── nacho.bmp
│   │   │   │   ├── nacho16.bmp
│   │   │   │   ├── nachohi.bmp
│   │   │   │   ├── nodscshl.ico
│   │   │   │   ├── normal.ico
│   │   │   │   ├── pausshl.ico
│   │   │   │   ├── playshl.ico
│   │   │   │   ├── random.ico
│   │   │   │   ├── repall.ico
│   │   │   │   ├── repone.ico
│   │   │   │   ├── tools.bmp
│   │   │   │   ├── tools16.bmp
│   │   │   │   ├── toolshi.bmp
│   │   │   │   ├── voldneg.cur
│   │   │   │   ├── voldpos.cur
│   │   │   │   ├── volhand.cur
│   │   │   │   ├── volhorz.cur
│   │   │   │   ├── volknob.bmp
│   │   │   │   ├── volvert.cur
│   │   │   │   └── webcd.ico
│   │   │   ├── deluxecd.rc
│   │   │   ├── deluxecd.rcv
│   │   │   ├── dib.cpp
│   │   │   ├── dib.h
│   │   │   ├── frame.cpp
│   │   │   ├── frame.h
│   │   │   ├── img.h
│   │   │   ├── knob.cpp
│   │   │   ├── knob.h
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── mbutton.cpp
│   │   │   ├── mbutton.h
│   │   │   ├── mmenu.cpp
│   │   │   ├── mmenu.h
│   │   │   ├── mmfw.h
│   │   │   ├── mmfw.mak
│   │   │   ├── multimon.h
│   │   │   ├── resource.h
│   │   │   ├── shellico.cpp
│   │   │   ├── shellico.h
│   │   │   ├── sink.cpp
│   │   │   ├── sink.h
│   │   │   ├── sources
│   │   │   └── test.lin
│   │   ├── provider/
│   │   │   ├── prov.reg
│   │   │   └── readme.txt
│   │   └── dirs
│   ├── deluxecd/
│   │   ├── cdnet/
│   │   │   ├── res/
│   │   │   │   └── newdisc.ico
│   │   │   ├── cdnet.h
│   │   │   ├── cdnet.rc
│   │   │   ├── condlg.cpp
│   │   │   ├── condlg.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── getinfo.cpp
│   │   │   ├── getinfo.h
│   │   │   ├── makefile
│   │   │   ├── netres.h
│   │   │   └── sources
│   │   ├── cdopt/
│   │   │   ├── res/
│   │   │   │   ├── cd.ico
│   │   │   │   ├── cdcollec.ico
│   │   │   │   ├── cdstack.ico
│   │   │   │   ├── cdvol.ico
│   │   │   │   ├── drop.cur
│   │   │   │   ├── dropcpy.cur
│   │   │   │   ├── dropdel.cur
│   │   │   │   ├── insert.ico
│   │   │   │   ├── newdisc.ico
│   │   │   │   ├── smallcd.ico
│   │   │   │   ├── smallcd1.ico
│   │   │   │   ├── song.ico
│   │   │   │   ├── titleclo.ico
│   │   │   │   ├── titleope.ico
│   │   │   │   └── track.bmp
│   │   │   ├── cddata.cpp
│   │   │   ├── cddata.h
│   │   │   ├── cdopt.h
│   │   │   ├── cdopt.rc
│   │   │   ├── cdopti.h
│   │   │   ├── cdoptimp.cpp
│   │   │   ├── cdoptimp.h
│   │   │   ├── dllmain.cpp
│   │   │   ├── dragdrop.cpp
│   │   │   ├── helpids.h
│   │   │   ├── listedit.cpp
│   │   │   ├── makefile
│   │   │   ├── optres.h
│   │   │   ├── playlist.cpp
│   │   │   ├── playopts.cpp
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   ├── sqlobj.cpp
│   │   │   ├── sqlobj.h
│   │   │   ├── titleopt.cpp
│   │   │   └── volopt.cpp
│   │   ├── cdplay/
│   │   │   ├── res/
│   │   │   │   ├── cdlogo.bmp
│   │   │   │   ├── cdlogo16.bmp
│   │   │   │   ├── cursor1.cur
│   │   │   │   ├── download.avi
│   │   │   │   ├── modes.avi
│   │   │   │   └── playing.avi
│   │   │   ├── cdapi.h
│   │   │   ├── cdapimci.cpp
│   │   │   ├── cdplay.cpp
│   │   │   ├── cdplay.h
│   │   │   ├── cdplay.rc
│   │   │   ├── cdplayer.cpp
│   │   │   ├── cdplayer.h
│   │   │   ├── commands.cpp
│   │   │   ├── commands.h
│   │   │   ├── database.cpp
│   │   │   ├── database.h
│   │   │   ├── dib.cpp
│   │   │   ├── dib.h
│   │   │   ├── dragdrop.h
│   │   │   ├── helpids.h
│   │   │   ├── ledwnd.cpp
│   │   │   ├── ledwnd.h
│   │   │   ├── literals.cpp
│   │   │   ├── literals.h
│   │   │   ├── makefile
│   │   │   ├── mmcomp.cpp
│   │   │   ├── playres.h
│   │   │   ├── scan.cpp
│   │   │   ├── scan.h
│   │   │   ├── sources
│   │   │   ├── trklst.cpp
│   │   │   └── trklst.h
│   │   ├── logos/
│   │   │   ├── n2k.bmp
│   │   │   └── tunes.bmp
│   │   ├── main/
│   │   │   ├── res/
│   │   │   │   ├── frame.bmp
│   │   │   │   ├── frame16.bmp
│   │   │   │   ├── framehi.bmp
│   │   │   │   ├── icon_cov.ico
│   │   │   │   ├── icon_eje.ico
│   │   │   │   ├── icon_ffw.ico
│   │   │   │   ├── icon_min.ico
│   │   │   │   ├── icon_mod.ico
│   │   │   │   ├── icon_nex.ico
│   │   │   │   ├── icon_pau.ico
│   │   │   │   ├── icon_ply.ico
│   │   │   │   ├── icon_pre.ico
│   │   │   │   ├── icon_rew.ico
│   │   │   │   ├── icon_sto.ico
│   │   │   │   ├── icon_sys.ico
│   │   │   │   ├── icon_vmi.ico
│   │   │   │   ├── icon_vpl.ico
│   │   │   │   ├── intro.ico
│   │   │   │   ├── knob16.bmp
│   │   │   │   ├── knobhi.bmp
│   │   │   │   ├── knobt16.bmp
│   │   │   │   ├── knobtab.bmp
│   │   │   │   ├── knobthi.bmp
│   │   │   │   ├── light.bmp
│   │   │   │   ├── light16.bmp
│   │   │   │   ├── lighthi.bmp
│   │   │   │   ├── litedim.bmp
│   │   │   │   ├── litemask.bmp
│   │   │   │   ├── mutehand.cur
│   │   │   │   ├── nacho.bmp
│   │   │   │   ├── nacho16.bmp
│   │   │   │   ├── nachohi.bmp
│   │   │   │   ├── nodscshl.ico
│   │   │   │   ├── normal.ico
│   │   │   │   ├── pausshl.ico
│   │   │   │   ├── playshl.ico
│   │   │   │   ├── random.ico
│   │   │   │   ├── repall.ico
│   │   │   │   ├── repone.ico
│   │   │   │   ├── tools.bmp
│   │   │   │   ├── tools16.bmp
│   │   │   │   ├── toolshi.bmp
│   │   │   │   ├── voldneg.cur
│   │   │   │   ├── voldpos.cur
│   │   │   │   ├── volhand.cur
│   │   │   │   ├── volhorz.cur
│   │   │   │   ├── volknob.bmp
│   │   │   │   ├── volvert.cur
│   │   │   │   └── webcd.ico
│   │   │   ├── deluxecd.rc
│   │   │   ├── deluxecd.rcv
│   │   │   ├── dib.cpp
│   │   │   ├── dib.h
│   │   │   ├── frame.cpp
│   │   │   ├── frame.h
│   │   │   ├── img.h
│   │   │   ├── knob.cpp
│   │   │   ├── knob.h
│   │   │   ├── main.cpp
│   │   │   ├── makefile
│   │   │   ├── mbutton.cpp
│   │   │   ├── mbutton.h
│   │   │   ├── mmenu.cpp
│   │   │   ├── mmenu.h
│   │   │   ├── mmfw.h
│   │   │   ├── mmfw.mak
│   │   │   ├── multimon.h
│   │   │   ├── resource.h
│   │   │   ├── shellico.cpp
│   │   │   ├── shellico.h
│   │   │   ├── sink.cpp
│   │   │   ├── sink.h
│   │   │   └── sources
│   │   ├── provider/
│   │   │   ├── prov.reg
│   │   │   └── readme.txt
│   │   └── dirs
│   ├── doc/
│   │   ├── bvt.txt
│   │   ├── convert.txt
│   │   ├── drvrcpl.doc
│   │   ├── mmapi32.ref
│   │   ├── review.txt
│   │   ├── setup.txt
│   │   └── sndioctl.doc
│   ├── dplay/
│   │   ├── dplay/
│   │   │   ├── dllmain.c
│   │   │   ├── dpcreate.cpp
│   │   │   ├── dpimp.cpp
│   │   │   ├── dpimp.h
│   │   │   ├── dplay.def
│   │   │   ├── dplay.h
│   │   │   ├── dplay.rc
│   │   │   ├── dplayi.h
│   │   │   ├── dpspimp.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   └── sources
│   │   ├── dpwsock/
│   │   │   ├── commcode.h
│   │   │   ├── dllmain.c
│   │   │   ├── dpipx.reg
│   │   │   ├── dpspimp.cpp
│   │   │   ├── dpspimp.h
│   │   │   ├── dptcp.reg
│   │   │   ├── dpwsock.def
│   │   │   ├── dpwsock.rc
│   │   │   ├── globals.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── socket.cpp
│   │   │   ├── socket.h
│   │   │   ├── sources
│   │   │   └── wsnetbs.h
│   │   ├── misc/
│   │   │   ├── logit.cpp
│   │   │   ├── logit.h
│   │   │   ├── makefile
│   │   │   ├── queue.cpp
│   │   │   └── sources
│   │   ├── serial/
│   │   │   ├── commcode.cpp
│   │   │   ├── commcode.h
│   │   │   ├── dllmain.c
│   │   │   ├── dpserial.def
│   │   │   ├── dpserial.rc
│   │   │   ├── dpserial.reg
│   │   │   ├── dpspimp.cpp
│   │   │   ├── dpspimp.h
│   │   │   ├── globals.h
│   │   │   ├── makefile
│   │   │   ├── resource.h
│   │   │   ├── sources
│   │   │   ├── tapicode.cpp
│   │   │   ├── tapicode.h
│   │   │   ├── tapiinfo.cpp
│   │   │   ├── tapiinfo.h
│   │   │   └── wndproc.cpp
│   │   └── dirs
│   ├── dplayx/
│   │   ├── dplay/
│   │   │   ├── common/
│   │   │   │   ├── dputils.c
│   │   │   │   ├── dputils.h
│   │   │   │   ├── memalloc.c
│   │   │   │   ├── memalloc.h
│   │   │   │   ├── memlog.h
│   │   │   │   ├── newdpf.c
│   │   │   │   └── newdpf.h
│   │   │   ├── dplay/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── api.c
│   │   │   │   ├── apphack.c
│   │   │   │   ├── bilink.h
│   │   │   │   ├── classfac.c
│   │   │   │   ├── connect.c
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── dblbuf.c
│   │   │   │   ├── default.mk
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── do.c
│   │   │   │   ├── dpcpl.h
│   │   │   │   ├── dplay.def
│   │   │   │   ├── dplay.h
│   │   │   │   ├── dplay.rc
│   │   │   │   ├── dplay.reg
│   │   │   │   ├── dplayi.h
│   │   │   │   ├── dplaypr.h
│   │   │   │   ├── dplaysp.h
│   │   │   │   ├── dpmem.c
│   │   │   │   ├── dpmem.h
│   │   │   │   ├── dpmess.h
│   │   │   │   ├── dpos.c
│   │   │   │   ├── dpos.h
│   │   │   │   ├── dpprot.h
│   │   │   │   ├── dpsecos.c
│   │   │   │   ├── dpsecos.h
│   │   │   │   ├── dpsecure.c
│   │   │   │   ├── dpsecure.h
│   │   │   │   ├── dpthread.c
│   │   │   │   ├── dpunk.c
│   │   │   │   ├── enum.c
│   │   │   │   ├── fpm.c
│   │   │   │   ├── fpm.h
│   │   │   │   ├── handler.c
│   │   │   │   ├── iplay.c
│   │   │   │   ├── iplay1.c
│   │   │   │   ├── iplaya.c
│   │   │   │   ├── make.bat
│   │   │   │   ├── mcontext.c
│   │   │   │   ├── mcontext.h
│   │   │   │   ├── msgmem.c
│   │   │   │   ├── namesrv.c
│   │   │   │   ├── pack.c
│   │   │   │   ├── paketize.c
│   │   │   │   ├── pending.c
│   │   │   │   ├── perf.c
│   │   │   │   ├── recompdp.log
│   │   │   │   ├── sendparm.c
│   │   │   │   ├── sgl.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── sphelp.c
│   │   │   │   ├── superpac.c
│   │   │   │   ├── sysmess.c
│   │   │   │   ├── update.c
│   │   │   │   ├── update.h
│   │   │   │   └── voice.c
│   │   │   ├── dplaysvr/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── default.mk
│   │   │   │   ├── dirs
│   │   │   │   ├── dphelp.c
│   │   │   │   ├── dphelp.h
│   │   │   │   ├── dplaysvr.c
│   │   │   │   ├── dplaysvr.def
│   │   │   │   ├── dplaysvr.h
│   │   │   │   ├── dplaysvr.mak
│   │   │   │   ├── dplaysvr.rc
│   │   │   │   ├── dplaysvr.rch
│   │   │   │   ├── killsvr.c
│   │   │   │   ├── killsvr.def
│   │   │   │   ├── killsvr.mak
│   │   │   │   ├── killsvr.mk
│   │   │   │   ├── reliable.c
│   │   │   │   ├── resource.h
│   │   │   │   └── sources.inc
│   │   │   ├── protocol/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── arpd.h
│   │   │   │   ├── arpdint.h
│   │   │   │   ├── arpstruc.h
│   │   │   │   ├── bilink.c
│   │   │   │   ├── bilink.h
│   │   │   │   ├── buffer.h
│   │   │   │   ├── bufmgr.c
│   │   │   │   ├── bufmgr.h
│   │   │   │   ├── bufpool.c
│   │   │   │   ├── bufpool.h
│   │   │   │   ├── command.h
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── default.mk
│   │   │   │   ├── dirs
│   │   │   │   ├── framebuf.c
│   │   │   │   ├── handles.c
│   │   │   │   ├── handles.h
│   │   │   │   ├── macros.h
│   │   │   │   ├── mydebug.c
│   │   │   │   ├── mydebug.h
│   │   │   │   ├── mytimer.h
│   │   │   │   ├── protocol.c
│   │   │   │   ├── protocol.h
│   │   │   │   ├── psession.c
│   │   │   │   ├── rcvpool.c
│   │   │   │   ├── receive.c
│   │   │   │   ├── send.c
│   │   │   │   ├── sendpool.c
│   │   │   │   ├── sources.inc
│   │   │   │   ├── statpool.c
│   │   │   │   ├── stats.c
│   │   │   │   └── timer.c
│   │   │   ├── serial/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── bilink.c
│   │   │   │   ├── bilink.h
│   │   │   │   ├── comport.c
│   │   │   │   ├── comport.h
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── default.mk
│   │   │   │   ├── dial.c
│   │   │   │   ├── dial.h
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── dpserial.c
│   │   │   │   ├── dpserial.def
│   │   │   │   ├── dpserial.mak
│   │   │   │   ├── dpserial.rc
│   │   │   │   ├── dpserial.reg
│   │   │   │   ├── macros.h
│   │   │   │   ├── modem.c
│   │   │   │   ├── modem.ico
│   │   │   │   ├── resource.h
│   │   │   │   ├── serial.c
│   │   │   │   └── sources.inc
│   │   │   ├── wsock/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.inc
│   │   │   │   │   └── sources
│   │   │   │   ├── bilink.c
│   │   │   │   ├── bilink.h
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── default.mk
│   │   │   │   ├── dirs
│   │   │   │   ├── dllmain.c
│   │   │   │   ├── dpsp.c
│   │   │   │   ├── dpsp.h
│   │   │   │   ├── dpwsock.def
│   │   │   │   ├── dpwsock.rc
│   │   │   │   ├── fpm.c
│   │   │   │   ├── fpm.h
│   │   │   │   ├── handler.c
│   │   │   │   ├── helpcli.c
│   │   │   │   ├── helpcli.h
│   │   │   │   ├── leverage.c
│   │   │   │   ├── registry.c
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources.inc
│   │   │   │   ├── spvoice.c
│   │   │   │   ├── w95help.c
│   │   │   │   ├── winsock.c
│   │   │   │   ├── wsock.reg
│   │   │   │   └── wsock2.c
│   │   │   └── dirs
│   │   ├── dplobby/
│   │   │   ├── dplobby/
│   │   │   │   ├── daytona/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── context.c
│   │   │   │   ├── create.c
│   │   │   │   ├── dbgtopic.h
│   │   │   │   ├── default.mk
│   │   │   │   ├── dirs
│   │   │   │   ├── dplenum.c
│   │   │   │   ├── dplgame.c
│   │   │   │   ├── dplobby.c
│   │   │   │   ├── dplobby.h
│   │   │   │   ├── dplobbya.c
│   │   │   │   ├── dplobbyi.h
│   │   │   │   ├── dplobpr.h
│   │   │   │   ├── dplpack.c
│   │   │   │   ├── dplshare.c
│   │   │   │   ├── dplsp.c
│   │   │   │   ├── dplunk.c
│   │   │   │   ├── dpneed.h
│   │   │   │   ├── group.c
│   │   │   │   ├── lobbysp.h
│   │   │   │   ├── player.c
│   │   │   │   ├── psapi.h
│   │   │   │   ├── server.c
│   │   │   │   ├── session.c
│   │   │   │   ├── sources.inc
│   │   │   │   └── tlhelp32.h
│   │   │   └── dirs
│   │   ├── misc/
│   │   │   ├── dpf.c
│   │   │   ├── dpf.h
│   │   │   ├── dpfa.c
│   │   │   ├── dxvalid.h
│   │   │   ├── lists.h
│   │   │   ├── logger.h
│   │   │   ├── makefile
│   │   │   ├── memalloc.c
│   │   │   ├── memalloc.h
│   │   │   ├── newdpf.c
│   │   │   ├── newdpf.h
│   │   │   ├── w95help.c
│   │   │   └── w95help.h
│   │   └── dirs
│   ├── drivers/
│   │   ├── drvlib/
│   │   │   ├── inc/
│   │   │   │   ├── config.h
│   │   │   │   ├── drvlib.h
│   │   │   │   └── registry.h
│   │   │   ├── auxdd.c
│   │   │   ├── config.c
│   │   │   ├── drvlib.c
│   │   │   ├── drvutil.c
│   │   │   ├── makefile
│   │   │   ├── mididd.c
│   │   │   ├── mixerdd.c
│   │   │   ├── registry.c
│   │   │   ├── reslist.c
│   │   │   ├── reslist.h
│   │   │   ├── reslist1.c
│   │   │   ├── sources
│   │   │   └── wavedd.c
│   │   ├── synthlib/
│   │   │   ├── adlib.c
│   │   │   ├── adlib.dat
│   │   │   ├── adlib.h
│   │   │   ├── driver.h
│   │   │   ├── drumkit.dat
│   │   │   ├── makefile
│   │   │   ├── midi.c
│   │   │   ├── midint.c
│   │   │   ├── opl3.c
│   │   │   ├── opl3.h
│   │   │   └── sources
│   │   └── dirs
│   ├── inc/
│   │   ├── gmem.h
│   │   ├── mcihand.h
│   │   ├── mcihlpid.h
│   │   ├── mmcntrls.h
│   │   ├── mmsndcs.h
│   │   └── win32.h
│   ├── mcicda/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── hydra/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── old/
│   │   │   ├── cdconfig.c
│   │   │   ├── cdconfig.dlg
│   │   │   └── cdconfig.h
│   │   ├── cda.c
│   │   ├── cda.h
│   │   ├── cddrvr.c
│   │   ├── cdio.c
│   │   ├── cdio.h
│   │   ├── convnote.txt
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── mcicda.c
│   │   ├── mcicda.def
│   │   ├── mcicda.h
│   │   ├── mcicda.prf
│   │   ├── mcicda.rc
│   │   ├── mcicda.rcv
│   │   └── sources.inc
│   ├── mcihwnd/
│   │   ├── debug.c
│   │   ├── makefile
│   │   ├── mcihwnd.c
│   │   ├── mcihwnd.def
│   │   ├── mcihwnd.h
│   │   ├── mcihwnd.ico
│   │   ├── mcihwnd.rc
│   │   └── sources
│   ├── mciole/
│   │   ├── libinit.asm
│   │   ├── makefile
│   │   ├── mciole.c
│   │   ├── mciole.def
│   │   ├── mciole.h
│   │   ├── mciole.rc
│   │   ├── mciole.rcv
│   │   ├── mciole32.def
│   │   ├── mciole32.prf
│   │   └── sources
│   ├── mciseq/
│   │   ├── callback.c
│   │   ├── convnote.txt
│   │   ├── debug.c
│   │   ├── formats.c
│   │   ├── list.c
│   │   ├── list.h
│   │   ├── makefile
│   │   ├── mcicmds.c
│   │   ├── mciseq.c
│   │   ├── mciseq.def
│   │   ├── mciseq.dlg
│   │   ├── mciseq.h
│   │   ├── mciseq.prf
│   │   ├── mciseq.rc
│   │   ├── mciseq.rcv
│   │   ├── mmseq.c
│   │   ├── mmseq.d
│   │   ├── mmseqi.h
│   │   ├── mmsys.h
│   │   ├── sources
│   │   ├── support.c
│   │   └── util.c
│   ├── mcivisca/
│   │   ├── mcivisca/
│   │   │   ├── appport.h
│   │   │   ├── cnfgdlg.dlg
│   │   │   ├── cnfgdlg.h
│   │   │   ├── common.c
│   │   │   ├── common.h
│   │   │   ├── commtask.c
│   │   │   ├── default.mk
│   │   │   ├── libinit.asm
│   │   │   ├── makefile
│   │   │   ├── makefile.nt
│   │   │   ├── mcicmds.c
│   │   │   ├── mcidelay.c
│   │   │   ├── mcivis32.def
│   │   │   ├── mcivisca.c
│   │   │   ├── mcivisca.def
│   │   │   ├── mcivisca.grp
│   │   │   ├── mcivisca.h
│   │   │   ├── mcivisca.inf
│   │   │   ├── mcivisca.rc
│   │   │   ├── mcivisca.rcv
│   │   │   ├── mcivisca.reg
│   │   │   ├── msmcivcr.c
│   │   │   ├── msmcivcr.def
│   │   │   ├── muldiv.asm
│   │   │   ├── sources
│   │   │   ├── vcr.h
│   │   │   ├── vcr16t.mci
│   │   │   ├── vcr32t.mci
│   │   │   ├── viscacom.c
│   │   │   ├── viscadef.h
│   │   │   ├── viscamsg.c
│   │   │   └── viscamsg.h
│   │   ├── msmcivcr/
│   │   │   ├── makefile
│   │   │   ├── msmcivcr.c
│   │   │   ├── msmcivcr.def
│   │   │   ├── msmcivcr.rc
│   │   │   ├── msmcivcr.rcv
│   │   │   └── sources
│   │   ├── dirs
│   │   ├── doit.cmd
│   │   └── oemsetup.inf
│   ├── mciwave/
│   │   ├── config.c
│   │   ├── config.h
│   │   ├── debug.c
│   │   ├── drvproc.c
│   │   ├── gmem.h
│   │   ├── makefile
│   │   ├── mciwave.c
│   │   ├── mciwave.def
│   │   ├── mciwave.h
│   │   ├── mciwave.prf
│   │   ├── mciwave.rc
│   │   ├── mciwave.rcv
│   │   ├── mwinfo.c
│   │   ├── mwplay.c
│   │   ├── mwrec.c
│   │   ├── mwrec.new
│   │   ├── sources
│   │   └── support.c
│   ├── media/
│   │   ├── old/
│   │   │   ├── jungleas.wav
│   │   │   ├── junglecl.wav
│   │   │   ├── junglecr.wav
│   │   │   ├── junglede.wav
│   │   │   ├── jungleer.wav
│   │   │   ├── jungleex.wav
│   │   │   ├── junglema.wav
│   │   │   ├── jungleme.wav
│   │   │   ├── junglemi.wav
│   │   │   ├── jungleop.wav
│   │   │   ├── junglequ.wav
│   │   │   ├── junglere.wav
│   │   │   ├── junglewi.wav
│   │   │   ├── jungle~1.wav
│   │   │   ├── jungle~2.wav
│   │   │   ├── jungle~3.wav
│   │   │   ├── jungle~4.wav
│   │   │   ├── musicaas.wav
│   │   │   ├── musicacl.wav
│   │   │   ├── musicacr.wav
│   │   │   ├── musicade.wav
│   │   │   ├── musicaer.wav
│   │   │   ├── musicaex.wav
│   │   │   ├── musicama.wav
│   │   │   ├── musicame.wav
│   │   │   ├── musicami.wav
│   │   │   ├── musicaop.wav
│   │   │   ├── musicaqu.wav
│   │   │   ├── musicare.wav
│   │   │   ├── musicawi.wav
│   │   │   ├── musica~1.wav
│   │   │   ├── musica~2.wav
│   │   │   ├── musica~3.wav
│   │   │   ├── musica~4.wav
│   │   │   ├── robotzas.wav
│   │   │   ├── robotzcl.wav
│   │   │   ├── robotzcr.wav
│   │   │   ├── robotzde.wav
│   │   │   ├── robotzer.wav
│   │   │   ├── robotzex.wav
│   │   │   ├── robotzma.wav
│   │   │   ├── robotzme.wav
│   │   │   ├── robotzmi.wav
│   │   │   ├── robotzop.wav
│   │   │   ├── robotzqu.wav
│   │   │   ├── robotzre.wav
│   │   │   ├── robotzwi.wav
│   │   │   ├── robotz~1.wav
│   │   │   ├── robotz~2.wav
│   │   │   ├── robotz~3.wav
│   │   │   └── robotz~4.wav
│   │   ├── flourish.mid
│   │   ├── logoff.wav
│   │   ├── logon.wav
│   │   ├── makefile
│   │   ├── mssound.txt
│   │   ├── mssound.wav
│   │   ├── onestop.mid
│   │   ├── readme.txt
│   │   ├── sources
│   │   ├── town.mid
│   │   ├── utopiaas.wav
│   │   ├── utopiacl.wav
│   │   ├── utopiacr.wav
│   │   ├── utopiade.wav
│   │   ├── utopiaer.wav
│   │   ├── utopiaex.wav
│   │   ├── utopiama.wav
│   │   ├── utopiame.wav
│   │   ├── utopiami.wav
│   │   ├── utopiaop.wav
│   │   ├── utopiaqu.wav
│   │   ├── utopiare.wav
│   │   ├── utopiawi.wav
│   │   ├── utopia~1.wav
│   │   ├── utopia~2.wav
│   │   ├── utopia~3.wav
│   │   └── utopia~4.wav
│   ├── midimap/
│   │   ├── clisti.asm
│   │   ├── config.c
│   │   ├── cookfix.c
│   │   ├── cookmap.c
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── default.mk
│   │   ├── drvproc.c
│   │   ├── file.c
│   │   ├── idf.h
│   │   ├── libentry.asm
│   │   ├── locks.c
│   │   ├── makefile
│   │   ├── midi.ico
│   │   ├── midi2.ico
│   │   ├── mididev.c
│   │   ├── midimap.def
│   │   ├── midimap.grp
│   │   ├── midimap.h
│   │   ├── midimap.rc
│   │   ├── midimap.rcv
│   │   ├── miditodo.txt
│   │   ├── mmcompat.h
│   │   ├── modfix.c
│   │   ├── modmsg.c
│   │   ├── preclude.h
│   │   ├── queue.c
│   │   ├── reg.txt
│   │   ├── regfix.c
│   │   ├── regfix.h
│   │   ├── res.h
│   │   ├── sources
│   │   └── wassert.h
│   ├── mixerapp/
│   │   ├── bmp/
│   │   │   ├── asound.ico
│   │   │   ├── lspeak.ico
│   │   │   ├── mixrcont.ico
│   │   │   ├── mute.ico
│   │   │   └── rspeak.ico
│   │   ├── choice.c
│   │   ├── default.mk
│   │   ├── dlg.c
│   │   ├── dlg.h
│   │   ├── helpids.h
│   │   ├── makefile
│   │   ├── makefile.32
│   │   ├── makefile.nt
│   │   ├── mixer.c
│   │   ├── nonmixer.c
│   │   ├── pvcd.c
│   │   ├── pvcd.h
│   │   ├── reg.c
│   │   ├── sndvol32.manifest
│   │   ├── sndvol32.rcv
│   │   ├── sources
│   │   ├── utils.c
│   │   ├── utils.h
│   │   ├── volids.h
│   │   ├── volume.c
│   │   ├── volume.rc
│   │   ├── volumei.h
│   │   ├── vu.c
│   │   └── vu.h
│   ├── mmcaps2k/
│   │   ├── appport.h
│   │   ├── debug.c
│   │   ├── debug.h
│   │   ├── lowlevel.c
│   │   ├── makefile
│   │   ├── midspids.c
│   │   ├── mmcaps.c
│   │   ├── mmcaps.def
│   │   ├── mmcaps.h
│   │   ├── mmcaps.ico
│   │   ├── mmcaps.rc
│   │   ├── mmcaps.rcv
│   │   ├── mmcaps.res
│   │   ├── readme.txt
│   │   ├── sources
│   │   ├── zyztlb.c
│   │   └── zyztlb.h
│   ├── mmdrv/
│   │   ├── auxdd.c
│   │   ├── drvutil.c
│   │   ├── makefile
│   │   ├── mididd.c
│   │   ├── mmdrv.c
│   │   ├── mmdrv.def
│   │   ├── mmdrv.h
│   │   ├── mmdrv.prf
│   │   ├── mmdrv.rc
│   │   ├── sources
│   │   └── wavedd.c
│   ├── mplayer2/
│   │   ├── help/
│   │   │   ├── bmp/
│   │   │   │   ├── eject.bmp
│   │   │   │   ├── markin.bmp
│   │   │   │   ├── markout.bmp
│   │   │   │   ├── nextmark.bmp
│   │   │   │   ├── pageleft.bmp
│   │   │   │   ├── pagert.bmp
│   │   │   │   ├── pause.bmp
│   │   │   │   ├── play.bmp
│   │   │   │   ├── prevmark.bmp
│   │   │   │   ├── scrllbar.bmp
│   │   │   │   └── stop.bmp
│   │   │   ├── mplayer.cmd
│   │   │   ├── mplayer.con
│   │   │   ├── mplayer.gly
│   │   │   ├── mplayer.hlp
│   │   │   ├── mplayer.how
│   │   │   └── mplayer.hpj
│   │   ├── messages/
│   │   │   └── usa/
│   │   │       ├── mplayer.rc
│   │   │       └── mplayer.rcv
│   │   ├── resource/
│   │   │   ├── arrows.bmp
│   │   │   ├── fillpat.bmp
│   │   │   ├── mark.bmp
│   │   │   ├── mplayer.ico
│   │   │   ├── thumb.bmp
│   │   │   └── toolbar.bmp
│   │   ├── alloc.c
│   │   ├── alloc.h
│   │   ├── amp.ico
│   │   ├── arrow.c
│   │   ├── avocado.c
│   │   ├── bltprop.asm
│   │   ├── bltprop.c
│   │   ├── bltprop.h
│   │   ├── cdrag.c
│   │   ├── ctrls.c
│   │   ├── ctrls.h
│   │   ├── dani.ico
│   │   ├── dcda.ico
│   │   ├── default.mk
│   │   ├── dlgs.c
│   │   ├── dmidi.ico
│   │   ├── dmp.ico
│   │   ├── doverb.c
│   │   ├── dragcopy.cur
│   │   ├── dsound.ico
│   │   ├── dvideo.ico
│   │   ├── dynalink.c
│   │   ├── dynalink.h
│   │   ├── errorbox.c
│   │   ├── errprop.h
│   │   ├── fixreg.c
│   │   ├── fixreg.h
│   │   ├── framebox.c
│   │   ├── framebox.h
│   │   ├── hatch.c
│   │   ├── helpids.h
│   │   ├── init.c
│   │   ├── inplace.c
│   │   ├── makefile
│   │   ├── math.asm
│   │   ├── math.c
│   │   ├── mci.c
│   │   ├── mci.h
│   │   ├── menuids.h
│   │   ├── mplayer.c
│   │   ├── mplayer.def
│   │   ├── mplayer.h
│   │   ├── mplayer.rc
│   │   ├── mplayer.rcv
│   │   ├── mpole.h
│   │   ├── nocrap.h
│   │   ├── obj.c
│   │   ├── objfdbk.c
│   │   ├── ole1.c
│   │   ├── ole1.h
│   │   ├── ole2ui.h
│   │   ├── open.c
│   │   ├── options.dlg
│   │   ├── persist.c
│   │   ├── port1632.txt
│   │   ├── registry.c
│   │   ├── registry.h
│   │   ├── riffdisp.c
│   │   ├── riffdisp.h
│   │   ├── sbutton.h
│   │   ├── server.c
│   │   ├── server.h
│   │   ├── setsel.dlg
│   │   ├── sources
│   │   ├── toolbar.h
│   │   ├── track.c
│   │   ├── track.h
│   │   ├── tracki.h
│   │   ├── trackmap.c
│   │   ├── unicode.c
│   │   ├── unicode.h
│   │   └── utils.h
│   ├── msacm/
│   │   ├── g711/
│   │   │   ├── codec.c
│   │   │   ├── codec.h
│   │   │   ├── codec.rc
│   │   │   ├── codec.rcv
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── g711.c
│   │   │   ├── g711.h
│   │   │   ├── gentable.c
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── msg711.def
│   │   │   ├── msg711.prf
│   │   │   ├── oemsetup.inf
│   │   │   └── sources
│   │   ├── gsm610/
│   │   │   ├── codec.c
│   │   │   ├── codec.h
│   │   │   ├── codec.rc
│   │   │   ├── codec.rcv
│   │   │   ├── config.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── gsm610.c
│   │   │   ├── gsm610.h
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── msgsm32.prf
│   │   │   ├── msgsm610.def
│   │   │   ├── msgsm610.htm
│   │   │   ├── oemsetup.inf
│   │   │   └── sources
│   │   ├── imaadpcm/
│   │   │   ├── codec.c
│   │   │   ├── codec.h
│   │   │   ├── codec.rc
│   │   │   ├── codec.rcv
│   │   │   ├── config.c
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── imaadp32.prf
│   │   │   ├── imaadpcm.c
│   │   │   ├── imaadpcm.def
│   │   │   ├── imaadpcm.h
│   │   │   ├── imaadpcm.htm
│   │   │   ├── makefile
│   │   │   ├── muldiv32.h
│   │   │   ├── oemsetup.inf
│   │   │   └── sources
│   │   ├── msacm/
│   │   │   ├── acm.c
│   │   │   ├── acmdrvr.c
│   │   │   ├── acmfltr.c
│   │   │   ├── acmfmt.c
│   │   │   ├── acmi.h
│   │   │   ├── acmstrm.c
│   │   │   ├── acmthunk.c
│   │   │   ├── acmthunk.h
│   │   │   ├── chooser.c
│   │   │   ├── chooseri.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── init.c
│   │   │   ├── locks.c
│   │   │   ├── locks.h
│   │   │   ├── makefile
│   │   │   ├── msacm.dll
│   │   │   ├── msacm.h
│   │   │   ├── msacm.ico
│   │   │   ├── msacm.rc
│   │   │   ├── msacm.rcv
│   │   │   ├── msacm.sym
│   │   │   ├── msacm32.def
│   │   │   ├── msacm32.prf
│   │   │   ├── msacmdlg.h
│   │   │   ├── muldiv32.h
│   │   │   ├── pcm.c
│   │   │   ├── pcm.h
│   │   │   ├── pcmconv.c
│   │   │   ├── prmval32.c
│   │   │   ├── profile.c
│   │   │   ├── profile.h
│   │   │   ├── sources
│   │   │   ├── uchelp.c
│   │   │   └── uchelp.h
│   │   ├── msacmmap/
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── init.c
│   │   │   ├── input.ico
│   │   │   ├── makefile
│   │   │   ├── msacm.ico
│   │   │   ├── msacm32.def
│   │   │   ├── msacm32.prf
│   │   │   ├── msacmcpl.c
│   │   │   ├── msacmhlp.h
│   │   │   ├── msacmmap.c
│   │   │   ├── msacmmap.h
│   │   │   ├── msacmmap.ico
│   │   │   ├── msacmmap.rc
│   │   │   ├── msacmmap.rcv
│   │   │   ├── muldiv32.h
│   │   │   ├── output.ico
│   │   │   ├── profile.c
│   │   │   ├── profile.h
│   │   │   ├── sources
│   │   │   ├── wavein.c
│   │   │   └── waveout.c
│   │   ├── msadpcm/
│   │   │   ├── codec.c
│   │   │   ├── codec.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── msadp32.prf
│   │   │   ├── msadpcm.c
│   │   │   ├── msadpcm.def
│   │   │   ├── msadpcm.h
│   │   │   ├── msadpcm.rc
│   │   │   ├── msadpcm.rcv
│   │   │   └── sources
│   │   ├── msfilter/
│   │   │   ├── codec.c
│   │   │   ├── codec.h
│   │   │   ├── codec.ico
│   │   │   ├── codec.rc
│   │   │   ├── codec.rcv
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── msfilter.c
│   │   │   ├── msfilter.def
│   │   │   ├── msfilter.h
│   │   │   ├── msfilter.htm
│   │   │   ├── oemsetup.inf
│   │   │   └── sources
│   │   ├── verinfo/
│   │   │   └── usa/
│   │   │       ├── verinfo.h
│   │   │       └── verinfo.ver
│   │   └── dirs
│   ├── samples/
│   │   ├── acmapp/
│   │   │   ├── aachoose.c
│   │   │   ├── aadrvs.c
│   │   │   ├── aafile.c
│   │   │   ├── aainit.c
│   │   │   ├── aaplyrec.c
│   │   │   ├── aaprops.c
│   │   │   ├── aasysinf.c
│   │   │   ├── aawavdev.c
│   │   │   ├── acmapp.c
│   │   │   ├── acmapp.h
│   │   │   ├── acmapp.ico
│   │   │   ├── acmapp.rc
│   │   │   ├── acmapp.rcv
│   │   │   ├── acmapp32.def
│   │   │   ├── acmthunk.c
│   │   │   ├── acmthunk.h
│   │   │   ├── appport.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── makefile
│   │   │   ├── muldiv32.h
│   │   │   ├── tlb.c
│   │   │   ├── tlb.h
│   │   │   ├── waveio.c
│   │   │   └── waveio.h
│   │   ├── lowpass/
│   │   │   ├── lowpass
│   │   │   ├── lowpass.c
│   │   │   ├── lowpass.def
│   │   │   ├── lowpass.h
│   │   │   ├── lowpass.ico
│   │   │   ├── lowpass.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── mcipionr/
│   │   │   ├── comm.h
│   │   │   ├── makefile
│   │   │   ├── mcipionr.c
│   │   │   ├── mcipionr.def
│   │   │   ├── mcipionr.h
│   │   │   ├── mcipionr.rc
│   │   │   ├── mcipnr32.def
│   │   │   ├── ntcomm.c
│   │   │   ├── oemsetup.inf
│   │   │   ├── pioncnfg.c
│   │   │   ├── pioncnfg.dlg
│   │   │   ├── pioncnfg.h
│   │   │   ├── piondrvr.c
│   │   │   └── sources
│   │   ├── midimon/
│   │   │   ├── callback/
│   │   │   │   ├── callback.c
│   │   │   │   ├── callback.def
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── monitor/
│   │   │   │   ├── about.c
│   │   │   │   ├── about.h
│   │   │   │   ├── circbuf.c
│   │   │   │   ├── display.c
│   │   │   │   ├── display.h
│   │   │   │   ├── filter.c
│   │   │   │   ├── filter.h
│   │   │   │   ├── instdata.c
│   │   │   │   ├── makefile
│   │   │   │   ├── midimon.c
│   │   │   │   ├── midimon.def
│   │   │   │   ├── midimon.ico
│   │   │   │   ├── midimon.rc
│   │   │   │   ├── prefer.c
│   │   │   │   ├── prefer.h
│   │   │   │   └── sources
│   │   │   ├── callback.h
│   │   │   ├── circbuf.h
│   │   │   ├── dirs
│   │   │   ├── instdata.h
│   │   │   ├── midimon
│   │   │   └── midimon.h
│   │   ├── mmcapsex/
│   │   │   ├── appport.h
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── lowlevel.c
│   │   │   ├── makefile
│   │   │   ├── makefile.zyz
│   │   │   ├── midspids.c
│   │   │   ├── mmcaps.c
│   │   │   ├── mmcaps.def
│   │   │   ├── mmcaps.h
│   │   │   ├── mmcaps.ico
│   │   │   ├── mmcaps.rc
│   │   │   ├── mmcaps.rcv
│   │   │   ├── mmcaps16.def
│   │   │   ├── sources
│   │   │   ├── zyztlb.c
│   │   │   └── zyztlb.h
│   │   ├── reverse/
│   │   │   ├── makefile
│   │   │   ├── reverse
│   │   │   ├── reverse.c
│   │   │   ├── reverse.def
│   │   │   ├── reverse.h
│   │   │   ├── reverse.ico
│   │   │   ├── reverse.rc
│   │   │   └── sources
│   │   └── dirs
│   ├── setup/
│   │   ├── usa/
│   │   │   ├── adm_mult.txt
│   │   │   ├── adm_port.txt
│   │   │   ├── mssb16.txt
│   │   │   ├── wave.txt
│   │   │   ├── wdma10k1.txt
│   │   │   ├── wdma_ali.txt
│   │   │   ├── wdma_aur.txt
│   │   │   ├── wdma_avc.txt
│   │   │   ├── wdma_azt.txt
│   │   │   ├── wdma_csc.txt
│   │   │   ├── wdma_csf.txt
│   │   │   ├── wdma_ctl.txt
│   │   │   ├── wdma_cwr.txt
│   │   │   ├── wdma_ens.txt
│   │   │   ├── wdma_es2.txt
│   │   │   ├── wdma_es3.txt
│   │   │   ├── wdma_ess.txt
│   │   │   ├── wdma_int.txt
│   │   │   ├── wdma_m2e.txt
│   │   │   ├── wdma_ms.txt
│   │   │   ├── wdma_ne2.txt
│   │   │   ├── wdma_neo.txt
│   │   │   ├── wdma_rip.txt
│   │   │   ├── wdma_sis.txt
│   │   │   ├── wdma_usb.txt
│   │   │   ├── wdma_via.txt
│   │   │   ├── wdma_ym2.txt
│   │   │   ├── wdma_ymh.txt
│   │   │   └── wdmaudio.txt
│   │   ├── adm_mult.inx
│   │   ├── adm_port.inx
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mssb16.inx
│   │   ├── sources
│   │   ├── wave.inx
│   │   ├── wdma10k1.inx
│   │   ├── wdma_ali.inx
│   │   ├── wdma_aur.inx
│   │   ├── wdma_avc.inx
│   │   ├── wdma_azt.inx
│   │   ├── wdma_csc.inx
│   │   ├── wdma_csf.inx
│   │   ├── wdma_ctl.inx
│   │   ├── wdma_cwr.inx
│   │   ├── wdma_ens.inx
│   │   ├── wdma_es2.inx
│   │   ├── wdma_es3.inx
│   │   ├── wdma_ess.inx
│   │   ├── wdma_int.inx
│   │   ├── wdma_m2e.inx
│   │   ├── wdma_ms.inx
│   │   ├── wdma_ne2.inx
│   │   ├── wdma_neo.inx
│   │   ├── wdma_rip.inx
│   │   ├── wdma_sis.inx
│   │   ├── wdma_usb.inx
│   │   ├── wdma_via.inx
│   │   ├── wdma_ym2.inx
│   │   ├── wdma_ymh.inx
│   │   └── wdmaudio.inx
│   ├── sndrec32/
│   │   ├── o2base/
│   │   │   ├── border.cxx
│   │   │   ├── cat.txt
│   │   │   ├── clsdesc.cxx
│   │   │   ├── dvutils.cxx
│   │   │   ├── headers.hxx
│   │   │   ├── himetric.cxx
│   │   │   ├── ipborder.cxx
│   │   │   ├── iputils.cxx
│   │   │   ├── makefile
│   │   │   ├── memutils.cxx
│   │   │   ├── misc.cxx
│   │   │   ├── o2base.hxx
│   │   │   ├── rotutils.cxx
│   │   │   ├── sctrl.cxx
│   │   │   ├── sdv.cxx
│   │   │   ├── sinpl.cxx
│   │   │   ├── sources
│   │   │   ├── stdenum.cxx
│   │   │   ├── stdfact.cxx
│   │   │   ├── stgutils.cxx
│   │   │   ├── vwadvhld.cxx
│   │   │   └── wutils.cxx
│   │   ├── soundrec/
│   │   │   ├── bmp/
│   │   │   │   ├── asound.ico
│   │   │   │   ├── convert.ico
│   │   │   │   ├── dsound.ico
│   │   │   │   └── sndrec32.bmp
│   │   │   ├── buttons.c
│   │   │   ├── buttons.h
│   │   │   ├── convert.c
│   │   │   ├── convert.h
│   │   │   ├── edit.c
│   │   │   ├── errorbox.c
│   │   │   ├── file.c
│   │   │   ├── file.h
│   │   │   ├── fixreg.c
│   │   │   ├── fixreg.h
│   │   │   ├── helpids.h
│   │   │   ├── init.c
│   │   │   ├── makefile
│   │   │   ├── nftext.c
│   │   │   ├── nocrap.h
│   │   │   ├── oleglue.c
│   │   │   ├── oleglue.h
│   │   │   ├── reg.c
│   │   │   ├── reg.h
│   │   │   ├── sframe.c
│   │   │   ├── sndrec.wav
│   │   │   ├── soundrec.c
│   │   │   ├── soundrec.h
│   │   │   ├── soundrec.hlp
│   │   │   ├── soundrec.rc
│   │   │   ├── soundrec.rcv
│   │   │   ├── sources
│   │   │   ├── srecids.h
│   │   │   ├── srecnew.c
│   │   │   ├── srecnew.h
│   │   │   ├── srfact.cxx
│   │   │   ├── srs.cxx
│   │   │   ├── srs.hxx
│   │   │   ├── wave.c
│   │   │   └── wavedisp.c
│   │   ├── dirs
│   │   └── readme.txt
│   ├── sndvol/
│   │   ├── newvol.c
│   │   └── readme.txt
│   ├── sounds/
│   │   ├── chimes.wav
│   │   ├── chord.wav
│   │   ├── ding.wav
│   │   ├── makefile
│   │   ├── notify.wav
│   │   ├── readme
│   │   ├── recycle.wav
│   │   ├── ringin.wav
│   │   ├── ringout.wav
│   │   ├── sources
│   │   ├── tada.wav
│   │   ├── xpballn.wav
│   │   ├── xpbatcrt.wav
│   │   ├── xpbatlow.wav
│   │   ├── xpcrtstp.wav
│   │   ├── xpdef.wav
│   │   ├── xpding.wav
│   │   ├── xperror.wav
│   │   ├── xpexcl.wav
│   │   ├── xphdfail.wav
│   │   ├── xphdinst.wav
│   │   ├── xphdrem.wav
│   │   ├── xplogoff.wav
│   │   ├── xplogon.wav
│   │   ├── xpmenu.wav
│   │   ├── xpmin.wav
│   │   ├── xpnotify.wav
│   │   ├── xpprint.wav
│   │   ├── xprecycl.wav
│   │   ├── xprestor.wav
│   │   ├── xpringin.wav
│   │   ├── xprngout.wav
│   │   ├── xpshutdn.wav
│   │   ├── xpstart.wav
│   │   └── xpstartu.wav
│   ├── test/
│   │   ├── mci/
│   │   │   ├── makefile
│   │   │   ├── mci.c
│   │   │   ├── mci.h
│   │   │   └── sources
│   │   ├── mcitest/
│   │   │   ├── debug.c
│   │   │   ├── edit.c
│   │   │   ├── edit.h
│   │   │   ├── fileopen.c
│   │   │   ├── makefile
│   │   │   ├── mcimain.dlg
│   │   │   ├── mcimain.h
│   │   │   ├── mcitest
│   │   │   ├── mcitest.c
│   │   │   ├── mcitest.def
│   │   │   ├── mcitest.h
│   │   │   ├── mcitest.ico
│   │   │   ├── mcitest.rc
│   │   │   └── sources
│   │   ├── mmiotest/
│   │   │   ├── main.c
│   │   │   ├── makefile
│   │   │   ├── mmiot32.h
│   │   │   ├── mmiotest.c
│   │   │   ├── mmiotest.def
│   │   │   ├── mmiotest.h
│   │   │   ├── mmiotest.rc
│   │   │   └── sources
│   │   ├── playsnd/
│   │   │   ├── about.c
│   │   │   ├── about.dlg
│   │   │   ├── debug.c
│   │   │   ├── ding.wav
│   │   │   ├── file.c
│   │   │   ├── help.c
│   │   │   ├── init.c
│   │   │   ├── laser.wav
│   │   │   ├── makefile
│   │   │   ├── playsnd
│   │   │   ├── playsnd.c
│   │   │   ├── playsnd.def
│   │   │   ├── playsnd.h
│   │   │   ├── playsnd.hpj
│   │   │   ├── playsnd.ico
│   │   │   ├── playsnd.rc
│   │   │   ├── playsnd.rtf
│   │   │   ├── res.c
│   │   │   ├── siren.wav
│   │   │   ├── sound.c
│   │   │   ├── sounddlg.dlg
│   │   │   ├── sounddlg.h
│   │   │   └── sources
│   │   ├── sbtest/
│   │   │   ├── about.c
│   │   │   ├── about.dlg
│   │   │   ├── callback.c
│   │   │   ├── init.c
│   │   │   ├── inst.c
│   │   │   ├── keyb.c
│   │   │   ├── makefile
│   │   │   ├── options.c
│   │   │   ├── options.dlg
│   │   │   ├── options.h
│   │   │   ├── optionsm.dlg
│   │   │   ├── playfile.c
│   │   │   ├── pos.c
│   │   │   ├── record.c
│   │   │   ├── record.dlg
│   │   │   ├── record.h
│   │   │   ├── riff.c
│   │   │   ├── riff.h
│   │   │   ├── sbtest.c
│   │   │   ├── sbtest.def
│   │   │   ├── sbtest.h
│   │   │   ├── sbtest.ico
│   │   │   ├── sbtest.rc
│   │   │   ├── sources
│   │   │   ├── wincom.h
│   │   │   └── wpf.c
│   │   ├── timetest/
│   │   │   ├── about.c
│   │   │   ├── alarm.ico
│   │   │   ├── dialog.c
│   │   │   ├── dialog.h
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── ta.c
│   │   │   ├── ta.def
│   │   │   ├── ta.dlg
│   │   │   ├── ta.h
│   │   │   ├── ta.rc
│   │   │   └── tefti.h
│   │   └── dirs
│   ├── tools/
│   │   ├── build/
│   │   │   ├── buildit2.cmd
│   │   │   ├── checksrc.cmd
│   │   │   └── mmsync.cmd
│   │   ├── docfmt/
│   │   │   ├── autodoc.wrd
│   │   │   ├── autodoc.ww
│   │   │   ├── docfmt.c
│   │   │   ├── docfmt.def
│   │   │   ├── docfmt.h
│   │   │   ├── docfmt.txt
│   │   │   ├── errstr.c
│   │   │   ├── errstr.h
│   │   │   ├── head.rtf
│   │   │   ├── makefile
│   │   │   ├── misc.c
│   │   │   ├── misc.h
│   │   │   ├── process.c
│   │   │   ├── process.h
│   │   │   ├── readext.c
│   │   │   ├── readext.h
│   │   │   ├── rtf.c
│   │   │   ├── rtf.h
│   │   │   ├── rtf2h.sed
│   │   │   ├── tail.h
│   │   │   ├── tail.rtf
│   │   │   ├── text.c
│   │   │   ├── text.h
│   │   │   ├── todo.txt
│   │   │   ├── types.h
│   │   │   ├── ventura.c
│   │   │   ├── ventura.h
│   │   │   └── version.h
│   │   └── extract/
│   │       ├── test/
│   │       │   ├── apiasmcb.c
│   │       │   ├── apicb.c
│   │       │   ├── asmcb.asm
│   │       │   ├── asmcb.txt
│   │       │   └── structs.c
│   │       ├── bfuncs.c
│   │       ├── extract.c
│   │       ├── extract.def
│   │       ├── extract.h
│   │       ├── innertag.c
│   │       ├── makefile
│   │       ├── misc.c
│   │       ├── outertag.c
│   │       ├── output.tag
│   │       ├── parsearg.c
│   │       ├── tags.h
│   │       ├── test.c
│   │       └── version.h
│   ├── verinfo/
│   │   └── usa/
│   │       ├── verinfo.h
│   │       ├── verinfo.mk
│   │       └── verinfo.ver
│   ├── winmm/
│   │   ├── daytona/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── hydra/
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── agfxc.cpp
│   │   ├── agfxp.h
│   │   ├── api.doc
│   │   ├── audiosrvc.c
│   │   ├── audiosrvc.h
│   │   ├── auxout.c
│   │   ├── clinit.c
│   │   ├── clock.c
│   │   ├── csrthrd.c
│   │   ├── debug.c
│   │   ├── dirs
│   │   ├── drvr.c
│   │   ├── drvr.h
│   │   ├── drvrrare.c
│   │   ├── joy.c
│   │   ├── joy.h
│   │   ├── mci.c
│   │   ├── mci.h
│   │   ├── mci.rc
│   │   ├── mcihwnd.ico
│   │   ├── mciparse.c
│   │   ├── mcisys.c
│   │   ├── midi.c
│   │   ├── midiemu.c
│   │   ├── midistrm.c
│   │   ├── mixer.c
│   │   ├── mixer.h
│   │   ├── mmio.c
│   │   ├── mmiocf.h
│   │   ├── mmioi.h
│   │   ├── mmiomisc.c
│   │   ├── mmioriff.c
│   │   ├── mmwnd.c
│   │   ├── mmwow32.c
│   │   ├── mmwow32.h
│   │   ├── mmwowcb.h
│   │   ├── mmwowmci.c
│   │   ├── mmwowmci.h
│   │   ├── muldiv32.h
│   │   ├── playsnd.c
│   │   ├── playwav.c
│   │   ├── playwav.h
│   │   ├── pref.c
│   │   ├── regapi.c
│   │   ├── sources.inc
│   │   ├── task.c
│   │   ├── time.c
│   │   ├── util.c
│   │   ├── wave.c
│   │   ├── winmm.c
│   │   ├── winmm.def
│   │   ├── winmm.prf
│   │   ├── winmm.rc
│   │   └── winmmi.h
│   ├── dirs
│   └── read.me
├── netshow/
│   └── dirs
├── opengl/
│   ├── client/
│   │   ├── amd64/
│   │   │   ├── glapi.asm
│   │   │   └── sources
│   │   ├── i386/
│   │   │   ├── gliapi.asm
│   │   │   ├── glivtx.asm
│   │   │   ├── noopapi.asm
│   │   │   ├── oldcrt.lib
│   │   │   ├── profile.inc
│   │   │   └── sources
│   │   ├── ia64/
│   │   │   ├── gleapi.s
│   │   │   └── sources
│   │   ├── array.c
│   │   ├── array.h
│   │   ├── compsize.c
│   │   ├── ddtex.c
│   │   ├── dllinit.c
│   │   ├── eval.c
│   │   ├── fontextr.c
│   │   ├── fontoutl.c
│   │   ├── fontoutl.h
│   │   ├── glapi.c
│   │   ├── glcltgs.c
│   │   ├── glcltgsh.c
│   │   ├── glcltpt.c
│   │   ├── layer.c
│   │   ├── local.c
│   │   ├── local.h
│   │   ├── makecur.c
│   │   ├── makefile
│   │   ├── metasup.c
│   │   ├── metasup.h
│   │   ├── noopapi.c
│   │   ├── noopapir.c
│   │   ├── opengl32.def
│   │   ├── opengl32.prf
│   │   ├── opengl32.rc
│   │   ├── precomp.h
│   │   ├── sources
│   │   ├── subutil.c
│   │   ├── swapmult.c
│   │   ├── varray.c
│   │   ├── wcreate.c
│   │   ├── wgl.c
│   │   ├── wglcli.c
│   │   ├── wgldef.h
│   │   └── wglsrv.c
│   ├── dlist/
│   │   ├── i386/
│   │   │   ├── dl_optx.asm
│   │   │   ├── dl_pdata.inc
│   │   │   ├── profile.inc
│   │   │   └── sources
│   │   ├── dl_init.c
│   │   ├── dl_lcomp.c
│   │   ├── dl_lexec.c
│   │   ├── dl_list.c
│   │   ├── dl_listc.c
│   │   ├── dl_opt.c
│   │   ├── dl_pdata.h
│   │   ├── dl_proc.c
│   │   ├── dl_table.c
│   │   ├── dlistfn.h
│   │   ├── dlistint.h
│   │   ├── dlistopt.h
│   │   ├── makefile
│   │   ├── precomp.h
│   │   └── sources
│   ├── exts/
│   │   ├── defs/
│   │   │   ├── glext.h
│   │   │   ├── glxext.h
│   │   │   └── glxproto.h
│   │   ├── hpspecs/
│   │   │   ├── cborder.txt
│   │   │   ├── imgpipe.txt
│   │   │   └── imgxform.txt
│   │   ├── pgispecs/
│   │   │   ├── mischint.txt
│   │   │   └── verthint.txt
│   │   ├── registry/
│   │   │   ├── enualloc.txt
│   │   │   ├── extres.txt
│   │   │   └── registry
│   │   ├── rules/
│   │   │   ├── exthowto.txt
│   │   │   ├── synrules.txt
│   │   │   └── template
│   │   └── filelist.txt
│   ├── glexts/
│   │   ├── dbgfns.c
│   │   ├── dbgfns.h
│   │   ├── glexts.c
│   │   ├── glexts.def
│   │   ├── glexts.rc
│   │   ├── hacklocl.h
│   │   ├── makefile
│   │   ├── precomp.c
│   │   └── sources
│   ├── gls/
│   │   ├── cmd/
│   │   │   ├── aix.mak
│   │   │   ├── decunix.mak
│   │   │   ├── glscat.c
│   │   │   ├── hpux.mak
│   │   │   ├── irix.mak
│   │   │   ├── linux.mak
│   │   │   ├── solaris.mak
│   │   │   └── wnt.mak
│   │   ├── data/
│   │   │   ├── 0.gls
│   │   │   └── 1.gls
│   │   ├── doc/
│   │   │   ├── changes.txt
│   │   │   ├── gls.txt
│   │   │   ├── porting.txt
│   │   │   └── relnotes.txt
│   │   ├── filetype/
│   │   │   ├── magic.lsb
│   │   │   └── magic.msb
│   │   ├── inc/
│   │   │   ├── aix.mak
│   │   │   ├── ctx.h
│   │   │   ├── decunix.mak
│   │   │   ├── encoding.h
│   │   │   ├── gls_ll.h
│   │   │   ├── gls_ref.h
│   │   │   ├── gls_wnt.h
│   │   │   ├── glsint.h
│   │   │   ├── glslib.h
│   │   │   ├── glssize.h
│   │   │   ├── glsutil.h
│   │   │   ├── hpux.mak
│   │   │   ├── irix.mak
│   │   │   ├── linux.mak
│   │   │   ├── opcode.h
│   │   │   ├── parser.h
│   │   │   ├── pixel.h
│   │   │   ├── platform.h
│   │   │   ├── read.h
│   │   │   ├── solaris.mak
│   │   │   ├── wnt.mak
│   │   │   └── write.h
│   │   ├── lib/
│   │   │   ├── aix.mak
│   │   │   ├── cap.c
│   │   │   ├── ctx.c
│   │   │   ├── dec.c
│   │   │   ├── decunix.mak
│   │   │   ├── encoding.c
│   │   │   ├── exec.c
│   │   │   ├── g_cap.c
│   │   │   ├── g_const.c
│   │   │   ├── g_decbin.c
│   │   │   ├── g_decswp.c
│   │   │   ├── g_dectxt.c
│   │   │   ├── g_dspcap.c
│   │   │   ├── g_dspdec.c
│   │   │   ├── g_dspexe.c
│   │   │   ├── g_exec.c
│   │   │   ├── g_glapi.c
│   │   │   ├── g_gls.def
│   │   │   ├── g_gls.exp
│   │   │   ├── g_gls_sl.exp
│   │   │   ├── g_glsapi.c
│   │   │   ├── g_glstub.c
│   │   │   ├── g_glstub.def
│   │   │   ├── g_glstub.exp
│   │   │   ├── g_irix.c
│   │   │   ├── g_op.c
│   │   │   ├── g_win32.c
│   │   │   ├── glmf32.def
│   │   │   ├── glmf32.rc
│   │   │   ├── global.c
│   │   │   ├── glref.c
│   │   │   ├── glref.exp
│   │   │   ├── glslib.c
│   │   │   ├── glsutil.c
│   │   │   ├── hpux.mak
│   │   │   ├── immed.c
│   │   │   ├── irix.mak
│   │   │   ├── linux.mak
│   │   │   ├── makefile
│   │   │   ├── opcode.c
│   │   │   ├── parser.c
│   │   │   ├── pixel.c
│   │   │   ├── platform.c
│   │   │   ├── read.c
│   │   │   ├── readbin.c
│   │   │   ├── readtxt.c
│   │   │   ├── size.c
│   │   │   ├── solaris.mak
│   │   │   ├── sources
│   │   │   ├── wnt.mak
│   │   │   ├── write.c
│   │   │   ├── writebin.c
│   │   │   └── writetxt.c
│   │   ├── test/
│   │   │   ├── aix.mak
│   │   │   ├── decunix.mak
│   │   │   ├── hpux.mak
│   │   │   ├── irix.mak
│   │   │   ├── linux.mak
│   │   │   ├── solaris.mak
│   │   │   ├── tcallarr.c
│   │   │   ├── tcapture.c
│   │   │   ├── tparser.c
│   │   │   └── wnt.mak
│   │   ├── aix.mak
│   │   ├── decunix.mak
│   │   ├── dirs
│   │   ├── hpux.mak
│   │   ├── irix.mak
│   │   ├── irix32m3.mak
│   │   ├── irix64m3.mak
│   │   ├── irixgcc.mak
│   │   ├── linux.mak
│   │   ├── solaris.mak
│   │   └── wnt.mak
│   ├── glu/
│   │   ├── glu32/
│   │   │   ├── glu32.def
│   │   │   ├── glu32.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── glstring.h
│   │   │   └── winmem.h
│   │   ├── libnurbs/
│   │   │   ├── arc.c
│   │   │   ├── arcsorte.c
│   │   │   ├── arctess.c
│   │   │   ├── backend.c
│   │   │   ├── basiccrv.c
│   │   │   ├── basicsur.c
│   │   │   ├── bin.c
│   │   │   ├── bufpool.c
│   │   │   ├── cachinge.c
│   │   │   ├── ccw.c
│   │   │   ├── coveandt.c
│   │   │   ├── curve.c
│   │   │   ├── curvelis.c
│   │   │   ├── curvesub.c
│   │   │   ├── displayl.c
│   │   │   ├── errinit.c
│   │   │   ├── flist.c
│   │   │   ├── flistsor.c
│   │   │   ├── glcurvev.c
│   │   │   ├── glinterf.c
│   │   │   ├── glrender.c
│   │   │   ├── glsurfev.c
│   │   │   ├── glue.c
│   │   │   ├── hull.c
│   │   │   ├── intersec.c
│   │   │   ├── knotvect.c
│   │   │   ├── mapdesc.c
│   │   │   ├── mapdescv.c
│   │   │   ├── maplist.c
│   │   │   ├── mesher.c
│   │   │   ├── monotoni.c
│   │   │   ├── mycode.c
│   │   │   ├── nurbsint.c
│   │   │   ├── nurbstes.c
│   │   │   ├── patch.c
│   │   │   ├── patchlis.c
│   │   │   ├── quilt.c
│   │   │   ├── reader.c
│   │   │   ├── readme.txt
│   │   │   ├── renderhi.c
│   │   │   ├── slicer.c
│   │   │   ├── sorter.c
│   │   │   ├── splitarc.c
│   │   │   ├── subdivid.c
│   │   │   ├── tobezier.c
│   │   │   ├── trimline.c
│   │   │   ├── trimregi.c
│   │   │   ├── trimvert.c
│   │   │   ├── uarray.c
│   │   │   └── varray.c
│   │   ├── libtess/
│   │   │   ├── alg-outl.txt
│   │   │   ├── dict-lis.h
│   │   │   ├── dict.c
│   │   │   ├── dict.h
│   │   │   ├── errorstr.c
│   │   │   ├── geom.c
│   │   │   ├── geom.h
│   │   │   ├── makefile
│   │   │   ├── makefile.unx
│   │   │   ├── mem-fast.h
│   │   │   ├── mem-mf.c
│   │   │   ├── mem-mf.h
│   │   │   ├── mem-simp.c
│   │   │   ├── mem-simp.h
│   │   │   ├── memalloc.c
│   │   │   ├── memalloc.h
│   │   │   ├── mesh.c
│   │   │   ├── mesh.h
│   │   │   ├── norm-sim.h
│   │   │   ├── normal.c
│   │   │   ├── normal.h
│   │   │   ├── priority.c
│   │   │   ├── priority.h
│   │   │   ├── prq-heap.c
│   │   │   ├── prq-heap.h
│   │   │   ├── prq-sort.h
│   │   │   ├── readme
│   │   │   ├── render.c
│   │   │   ├── render.h
│   │   │   ├── sources
│   │   │   ├── stack.h
│   │   │   ├── sweep.c
│   │   │   ├── sweep.h
│   │   │   ├── tess.c
│   │   │   ├── tess.h
│   │   │   ├── tesselat.h
│   │   │   ├── tessmono.c
│   │   │   └── tessmono.h
│   │   ├── libtri/
│   │   │   ├── bufpool.h
│   │   │   ├── class.c
│   │   │   ├── errorstr.c
│   │   │   ├── interfac.c
│   │   │   ├── makefile
│   │   │   ├── monotone.h
│   │   │   ├── monotoni.c
│   │   │   ├── msort.c
│   │   │   ├── msort.h
│   │   │   ├── priority.c
│   │   │   ├── ray.c
│   │   │   ├── sources
│   │   │   ├── triangul.c
│   │   │   ├── triangul.h
│   │   │   ├── tribufpo.c
│   │   │   └── vlist2.c
│   │   ├── libutil/
│   │   │   ├── error.c
│   │   │   ├── gluint.h
│   │   │   ├── makefile
│   │   │   ├── memory.c
│   │   │   ├── mipmap.c
│   │   │   ├── project.c
│   │   │   ├── quad.c
│   │   │   ├── registry.c
│   │   │   └── sources
│   │   ├── nurbs/
│   │   │   ├── clients/
│   │   │   │   ├── glcurvev.cxx
│   │   │   │   ├── glcurvev.h
│   │   │   │   ├── glinterf.cxx
│   │   │   │   ├── glrender.cxx
│   │   │   │   ├── glrender.h
│   │   │   │   ├── glsurfev.cxx
│   │   │   │   ├── glsurfev.h
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── core/
│   │   │   │   ├── arc.cxx
│   │   │   │   ├── arc.h
│   │   │   │   ├── arcsorte.cxx
│   │   │   │   ├── arcsorte.h
│   │   │   │   ├── arctess.cxx
│   │   │   │   ├── arctess.h
│   │   │   │   ├── backend.cxx
│   │   │   │   ├── backend.h
│   │   │   │   ├── basiccrv.cxx
│   │   │   │   ├── basiccrv.h
│   │   │   │   ├── basicsur.cxx
│   │   │   │   ├── basicsur.h
│   │   │   │   ├── bezierar.h
│   │   │   │   ├── bin.cxx
│   │   │   │   ├── bin.h
│   │   │   │   ├── bufpool.cxx
│   │   │   │   ├── bufpool.h
│   │   │   │   ├── cachinge.cxx
│   │   │   │   ├── cachinge.h
│   │   │   │   ├── ccw.cxx
│   │   │   │   ├── checker.h
│   │   │   │   ├── coveandt.cxx
│   │   │   │   ├── coveandt.h
│   │   │   │   ├── curve.cxx
│   │   │   │   ├── curve.h
│   │   │   │   ├── curvelis.cxx
│   │   │   │   ├── curvelis.h
│   │   │   │   ├── curvesub.cxx
│   │   │   │   ├── defines.h
│   │   │   │   ├── displayl.cxx
│   │   │   │   ├── displayl.h
│   │   │   │   ├── displaym.h
│   │   │   │   ├── flist.cxx
│   │   │   │   ├── flist.h
│   │   │   │   ├── flistsor.cxx
│   │   │   │   ├── flistsor.h
│   │   │   │   ├── glimport.h
│   │   │   │   ├── gridline.h
│   │   │   │   ├── gridtrim.h
│   │   │   │   ├── gridvert.h
│   │   │   │   ├── hull.cxx
│   │   │   │   ├── hull.h
│   │   │   │   ├── intersec.cxx
│   │   │   │   ├── jarcloc.h
│   │   │   │   ├── knot.h
│   │   │   │   ├── knotvect.cxx
│   │   │   │   ├── knotvect.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mapdesc.cxx
│   │   │   │   ├── mapdesc.h
│   │   │   │   ├── mapdescv.cxx
│   │   │   │   ├── maplist.cxx
│   │   │   │   ├── maplist.h
│   │   │   │   ├── mesher.cxx
│   │   │   │   ├── mesher.h
│   │   │   │   ├── monotoni.cxx
│   │   │   │   ├── monotoni.h
│   │   │   │   ├── myassert.h
│   │   │   │   ├── mybstrin.h
│   │   │   │   ├── mycode.cxx
│   │   │   │   ├── mymath.h
│   │   │   │   ├── mysetjmp.h
│   │   │   │   ├── mystdio.h
│   │   │   │   ├── mystdlib.h
│   │   │   │   ├── mystring.h
│   │   │   │   ├── nurbscon.h
│   │   │   │   ├── nurbsint.cxx
│   │   │   │   ├── nurbstes.cxx
│   │   │   │   ├── nurbstes.h
│   │   │   │   ├── patch.cxx
│   │   │   │   ├── patch.h
│   │   │   │   ├── patchlis.cxx
│   │   │   │   ├── patchlis.h
│   │   │   │   ├── pwlarc.h
│   │   │   │   ├── quilt.cxx
│   │   │   │   ├── quilt.h
│   │   │   │   ├── reader.cxx
│   │   │   │   ├── reader.h
│   │   │   │   ├── renderhi.cxx
│   │   │   │   ├── renderhi.h
│   │   │   │   ├── simplema.h
│   │   │   │   ├── slicer.cxx
│   │   │   │   ├── slicer.h
│   │   │   │   ├── sorter.cxx
│   │   │   │   ├── sorter.h
│   │   │   │   ├── sources
│   │   │   │   ├── splitarc.cxx
│   │   │   │   ├── subdivid.cxx
│   │   │   │   ├── subdivid.h
│   │   │   │   ├── tobezier.cxx
│   │   │   │   ├── trimline.cxx
│   │   │   │   ├── trimline.h
│   │   │   │   ├── trimpool.h
│   │   │   │   ├── trimregi.cxx
│   │   │   │   ├── trimregi.h
│   │   │   │   ├── trimvert.cxx
│   │   │   │   ├── trimvert.h
│   │   │   │   ├── types.h
│   │   │   │   ├── uarray.cxx
│   │   │   │   ├── uarray.h
│   │   │   │   ├── varray.cxx
│   │   │   │   └── varray.h
│   │   │   ├── nt/
│   │   │   │   ├── errinit.c
│   │   │   │   ├── glue.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   └── dirs
│   ├── inc/
│   │   ├── alloc.h
│   │   ├── batchinf.h
│   │   ├── compsize.h
│   │   ├── debug.h
│   │   ├── dispindx.h
│   │   ├── exttable.h
│   │   ├── glapi.h
│   │   ├── glapi.inc
│   │   ├── glclt.h
│   │   ├── glgdimsg.h
│   │   ├── glgenwin.h
│   │   ├── glmf.h
│   │   ├── glos.h
│   │   ├── glp.h
│   │   ├── glsbcltu.h
│   │   ├── glsbmsg.h
│   │   ├── glsbmsgh.h
│   │   ├── glscreen.h
│   │   ├── glsize.h
│   │   ├── glsrvspt.h
│   │   ├── glteb.h
│   │   ├── lcfuncs.h
│   │   ├── parray.h
│   │   └── subbatch.h
│   ├── mcd/
│   │   ├── client/
│   │   │   ├── debug.c
│   │   │   ├── debug.h
│   │   │   ├── dllinit.c
│   │   │   ├── makefile
│   │   │   ├── mcd.c
│   │   │   ├── mcd.rc
│   │   │   ├── mcd32.def
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── mcd.h
│   │   │   ├── mcd2hack.h
│   │   │   ├── mcdint.h
│   │   │   └── mcdrvint.h
│   │   ├── server/
│   │   │   ├── makefile
│   │   │   ├── mcdeng.c
│   │   │   ├── mcdsrv.c
│   │   │   ├── mcdsrv32.def
│   │   │   ├── res.rc
│   │   │   └── sources
│   │   └── dirs
│   ├── misc/
│   │   ├── l2ddb.xls
│   │   ├── l2dsb.xls
│   │   ├── l2dsb2.xls
│   │   ├── l2dwdb.xls
│   │   ├── l2dwsb.xls
│   │   ├── l3ddb.xls
│   │   ├── l3dsb.xls
│   │   ├── l3dsb2.xls
│   │   ├── l3dwdb.xls
│   │   └── l3dwsb.xls
│   ├── pmesh/
│   │   ├── data/
│   │   │   └── pmxfiles/
│   │   │       ├── bee.pmx
│   │   │       ├── elephant.pmx
│   │   │       └── gar.pmx
│   │   ├── demo/
│   │   │   ├── file.cxx
│   │   │   ├── glstuff.cxx
│   │   │   ├── makefile
│   │   │   ├── pm.cxx
│   │   │   ├── sources
│   │   │   ├── trackbal.cxx
│   │   │   ├── trackbal.h
│   │   │   ├── viewer.cxx
│   │   │   ├── viewer.h
│   │   │   ├── viewer.rc
│   │   │   └── viewerres.h
│   │   ├── docs/
│   │   │   ├── d3dfile.doc
│   │   │   ├── mesh.bmp
│   │   │   └── mesh.doc
│   │   ├── aglmesh.cxx
│   │   ├── aglmesh.h
│   │   ├── array.h
│   │   ├── coffbase.txt
│   │   ├── cpmesh.cxx
│   │   ├── cpmesh.h
│   │   ├── env.bat
│   │   ├── excptn.h
│   │   ├── fileio.cxx
│   │   ├── fileio.h
│   │   ├── glmesh.cxx
│   │   ├── glmesh.h
│   │   ├── global.h
│   │   ├── glpm.def
│   │   ├── glpmguids.cxx
│   │   ├── glstructs.h
│   │   ├── hash.h
│   │   ├── interface.h
│   │   ├── load.cxx
│   │   ├── makefile
│   │   ├── pmerrors.h
│   │   ├── pmesh.h
│   │   ├── precomp.h
│   │   ├── resolutn.cxx
│   │   ├── sglmesh.cxx
│   │   ├── sglmesh.h
│   │   ├── sources
│   │   ├── tags
│   │   ├── vsplit.cxx
│   │   └── vsplit.h
│   ├── scrsave/
│   │   ├── 3dfo/
│   │   │   ├── km/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── cover8.bmp
│   │   │   ├── dirs
│   │   │   ├── gendrop.c
│   │   │   ├── genexpld.c
│   │   │   ├── genlem.c
│   │   │   ├── genstrip.c
│   │   │   ├── gentex.c
│   │   │   ├── genwin.c
│   │   │   ├── mesh.c
│   │   │   ├── mesh.h
│   │   │   ├── resource.h
│   │   │   ├── ss3dfo.c
│   │   │   ├── ss3dfo.h
│   │   │   └── ss3dfo.rc
│   │   ├── common/
│   │   │   ├── km/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── clear.cxx
│   │   │   ├── clear.hxx
│   │   │   ├── color.c
│   │   │   ├── dialog.c
│   │   │   ├── dirs
│   │   │   ├── dlgdraw.cxx
│   │   │   ├── dlgdraw.hxx
│   │   │   ├── fastdib.c
│   │   │   ├── glscrnsv.cxx
│   │   │   ├── glscrnsv.h
│   │   │   ├── glscrnsv.hxx
│   │   │   ├── material.c
│   │   │   ├── math.c
│   │   │   ├── matname.h
│   │   │   ├── palette.cxx
│   │   │   ├── palette.hxx
│   │   │   ├── scrnsave.cxx
│   │   │   ├── ssa8.c
│   │   │   ├── sscommon.h
│   │   │   ├── sscommon.hxx
│   │   │   ├── sscommon.rc
│   │   │   ├── ssdebug.h
│   │   │   ├── ssdib.c
│   │   │   ├── ssimage.c
│   │   │   ├── ssinit.cxx
│   │   │   ├── ssintrnl.hxx
│   │   │   ├── ssopengl.ico
│   │   │   ├── ssutil.cxx
│   │   │   ├── ssutil.hxx
│   │   │   ├── sswindow.cxx
│   │   │   ├── sswindow.hxx
│   │   │   ├── sswproc.cxx
│   │   │   ├── sswproc.hxx
│   │   │   ├── texture.c
│   │   │   ├── texture.h
│   │   │   ├── util.cxx
│   │   │   └── util.hxx
│   │   ├── flwbox/
│   │   │   ├── km/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dirs
│   │   │   ├── geom.c
│   │   │   ├── geom.h
│   │   │   ├── precomp.h
│   │   │   ├── resource.h
│   │   │   ├── rsrc.h
│   │   │   ├── ssflwbox.c
│   │   │   ├── ssflwbox.h
│   │   │   └── ssflwbox.rc
│   │   ├── maze/
│   │   │   ├── km/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── bhole.a8
│   │   │   ├── brick.bmp
│   │   │   ├── brick.rgb
│   │   │   ├── castle.bmp
│   │   │   ├── cover8.bmp
│   │   │   ├── curl4.a8
│   │   │   ├── dialog.cxx
│   │   │   ├── dirs
│   │   │   ├── fixed.h
│   │   │   ├── genmaze.c
│   │   │   ├── genmaze.h
│   │   │   ├── glmaze.c
│   │   │   ├── glmaze.h
│   │   │   ├── happy.a8
│   │   │   ├── letters.a8
│   │   │   ├── logo.a8
│   │   │   ├── maze.h
│   │   │   ├── maze.rc
│   │   │   ├── maze_std.h
│   │   │   ├── mazedlg.h
│   │   │   ├── pch.c
│   │   │   ├── rat.a8
│   │   │   ├── resource.h
│   │   │   ├── slvmaze.c
│   │   │   ├── slvmaze.h
│   │   │   ├── snowflak.a8
│   │   │   ├── ssmaze.c
│   │   │   ├── start.a8
│   │   │   ├── swirlx4.a8
│   │   │   └── wood24.bmp
│   │   ├── pipes/
│   │   │   ├── km/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── dialog.c
│   │   │   ├── dialog.h
│   │   │   ├── dirs
│   │   │   ├── eval.cxx
│   │   │   ├── eval.h
│   │   │   ├── fpipe.cxx
│   │   │   ├── fpipe.h
│   │   │   ├── fstate.cxx
│   │   │   ├── fstate.h
│   │   │   ├── node.cxx
│   │   │   ├── node.h
│   │   │   ├── npipe.cxx
│   │   │   ├── npipe.h
│   │   │   ├── nstate.cxx
│   │   │   ├── nstate.h
│   │   │   ├── objects.cxx
│   │   │   ├── objects.h
│   │   │   ├── pipe.cxx
│   │   │   ├── pipe.h
│   │   │   ├── resource.h
│   │   │   ├── sspipes.cxx
│   │   │   ├── sspipes.h
│   │   │   ├── sspipes.rc
│   │   │   ├── state.cxx
│   │   │   ├── state.h
│   │   │   ├── stripe.bmp
│   │   │   ├── view.cxx
│   │   │   ├── view.h
│   │   │   ├── xc.cxx
│   │   │   └── xc.h
│   │   ├── text3d/
│   │   │   ├── km/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── win95/
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── default.str
│   │   │   ├── default2.str
│   │   │   ├── dialog.c
│   │   │   ├── dirs
│   │   │   ├── font.c
│   │   │   ├── rainbow.bmp
│   │   │   ├── resource.h
│   │   │   ├── sstext3d.c
│   │   │   ├── sstext3d.h
│   │   │   └── sstext3d.rc
│   │   └── dirs
│   ├── server/
│   │   ├── generic/
│   │   │   ├── amd64/
│   │   │   │   └── glconst.m4
│   │   │   ├── i386/
│   │   │   │   ├── fastpoly.c
│   │   │   │   ├── gli386.c
│   │   │   │   ├── math.asm
│   │   │   │   ├── profile.inc
│   │   │   │   ├── soprim.asm
│   │   │   │   ├── sources
│   │   │   │   ├── span.asm
│   │   │   │   ├── span_f.asm
│   │   │   │   ├── span_s.asm
│   │   │   │   ├── texspan.asm
│   │   │   │   ├── texspanr.asm
│   │   │   │   ├── texspans.asm
│   │   │   │   └── xform.asm
│   │   │   ├── ia64/
│   │   │   │   ├── glconst.m4
│   │   │   │   ├── glia64.c
│   │   │   │   └── sources
│   │   │   ├── alloc.c
│   │   │   ├── ddirx.h
│   │   │   ├── debug.c
│   │   │   ├── genaccel.c
│   │   │   ├── genaccum.c
│   │   │   ├── genaline.c
│   │   │   ├── genattri.c
│   │   │   ├── genci.c
│   │   │   ├── genci.h
│   │   │   ├── genclear.c
│   │   │   ├── genclear.h
│   │   │   ├── gencx.c
│   │   │   ├── gendirty.c
│   │   │   ├── genline.c
│   │   │   ├── genline.h
│   │   │   ├── genpick.c
│   │   │   ├── genpoly.c
│   │   │   ├── genpxapi.c
│   │   │   ├── genrgb.c
│   │   │   ├── genrgb.h
│   │   │   ├── genspan.c
│   │   │   ├── genzippy.c
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mcdcx.c
│   │   │   ├── mcddepth.c
│   │   │   ├── pixelfmt.c
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   └── wglsup.c
│   │   ├── glsrv/
│   │   │   ├── glsrv.def
│   │   │   ├── glsrv.rc
│   │   │   ├── makefile
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── asm.h
│   │   │   ├── attrib.h
│   │   │   ├── buffers.h
│   │   │   ├── constant.h
│   │   │   ├── context.h
│   │   │   ├── cpu.h
│   │   │   ├── devlock.h
│   │   │   ├── dlist.h
│   │   │   ├── eval.h
│   │   │   ├── feedback.h
│   │   │   ├── fixed.h
│   │   │   ├── gencx.h
│   │   │   ├── glarray.h
│   │   │   ├── glmath.h
│   │   │   ├── global.h
│   │   │   ├── image.h
│   │   │   ├── imfuncs.h
│   │   │   ├── imports.h
│   │   │   ├── lighting.h
│   │   │   ├── listcomp.h
│   │   │   ├── mcdcx.h
│   │   │   ├── namesint.h
│   │   │   ├── os.h
│   │   │   ├── phong.h
│   │   │   ├── pixel.h
│   │   │   ├── procs.h
│   │   │   ├── render.h
│   │   │   ├── select.h
│   │   │   ├── span.h
│   │   │   ├── span2.h
│   │   │   ├── span3.h
│   │   │   ├── span_f.h
│   │   │   ├── span_s.h
│   │   │   ├── span_t.h
│   │   │   ├── spanci.h
│   │   │   ├── spangen.h
│   │   │   ├── spanset.h
│   │   │   ├── srvp.h
│   │   │   ├── texspan.h
│   │   │   ├── texspan2.h
│   │   │   ├── texspan3.h
│   │   │   ├── texspans.h
│   │   │   ├── texture.h
│   │   │   ├── types.h
│   │   │   ├── vertex.h
│   │   │   ├── xform.h
│   │   │   └── zippy.h
│   │   ├── pixel/
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── px_api.c
│   │   │   ├── px_fast.c
│   │   │   ├── px_fast.h
│   │   │   ├── px_modif.c
│   │   │   ├── px_pack.c
│   │   │   ├── px_paths.c
│   │   │   ├── px_read.c
│   │   │   ├── px_rende.c
│   │   │   ├── px_unpac.c
│   │   │   └── sources
│   │   ├── soft/
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── so_accum.c
│   │   │   ├── so_alpha.c
│   │   │   ├── so_attri.c
│   │   │   ├── so_bitdr.c
│   │   │   ├── so_bitma.c
│   │   │   ├── so_blend.c
│   │   │   ├── so_buffe.c
│   │   │   ├── so_clip.c
│   │   │   ├── so_conte.c
│   │   │   ├── so_depth.c
│   │   │   ├── so_eval.c
│   │   │   ├── so_feedb.c
│   │   │   ├── so_fog.c
│   │   │   ├── so_get.c
│   │   │   ├── so_globa.c
│   │   │   ├── so_image.c
│   │   │   ├── so_light.c
│   │   │   ├── so_linec.c
│   │   │   ├── so_lined.c
│   │   │   ├── so_lines.c
│   │   │   ├── so_listc.c
│   │   │   ├── so_math.c
│   │   │   ├── so_names.c
│   │   │   ├── so_phong.c
│   │   │   ├── so_pick.c
│   │   │   ├── so_pntaa.c
│   │   │   ├── so_pntdr.c
│   │   │   ├── so_polya.c
│   │   │   ├── so_polyc.c
│   │   │   ├── so_polyd.c
│   │   │   ├── so_polym.c
│   │   │   ├── so_polys.c
│   │   │   ├── so_prim.c
│   │   │   ├── so_selec.c
│   │   │   ├── so_slows.c
│   │   │   ├── so_specc.c
│   │   │   ├── so_stenc.c
│   │   │   ├── so_store.c
│   │   │   ├── so_tcltb.c
│   │   │   ├── so_texfi.c
│   │   │   ├── so_texfn.c
│   │   │   ├── so_texim.c
│   │   │   ├── so_textu.c
│   │   │   ├── so_tprls.c
│   │   │   ├── so_txobj.c
│   │   │   ├── so_xform.c
│   │   │   ├── so_zfunc.c
│   │   │   └── sources
│   │   ├── wgl/
│   │   │   ├── driver.c
│   │   │   ├── glsrvgs.c
│   │   │   ├── glsrvgsh.c
│   │   │   ├── glsrvsb.h
│   │   │   ├── glsrvspt.c
│   │   │   ├── makefile
│   │   │   ├── precomp.h
│   │   │   ├── sources
│   │   │   └── srvsize.h
│   │   └── dirs
│   ├── test/
│   │   ├── auxprogs/
│   │   │   ├── index/
│   │   │   │   ├── antindx.c
│   │   │   │   ├── antipndx.c
│   │   │   │   ├── fogindex.c
│   │   │   │   ├── makefile
│   │   │   │   ├── maplight.c
│   │   │   │   └── sources
│   │   │   ├── ogpt/
│   │   │   │   ├── mv/
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── ogpt.c
│   │   │   │   ├── makefile
│   │   │   │   ├── ogpt.c
│   │   │   │   ├── ogptall.bat
│   │   │   │   ├── ogptkwik.bat
│   │   │   │   ├── ottoperf.bat
│   │   │   │   └── sources
│   │   │   ├── rgb/
│   │   │   │   ├── accanti.c
│   │   │   │   ├── accnot.c
│   │   │   │   ├── accpersp.c
│   │   │   │   ├── accum.c
│   │   │   │   ├── aim.c
│   │   │   │   ├── alpha.c
│   │   │   │   ├── alpha3d.c
│   │   │   │   ├── anti.c
│   │   │   │   ├── antipnt.c
│   │   │   │   ├── antipoly.c
│   │   │   │   ├── auxsamp.c
│   │   │   │   ├── bezcurve.c
│   │   │   │   ├── bezmesh.c
│   │   │   │   ├── bezsurf.c
│   │   │   │   ├── checker.c
│   │   │   │   ├── checker2.c
│   │   │   │   ├── chess.c
│   │   │   │   ├── cir.c
│   │   │   │   ├── cirf.c
│   │   │   │   ├── clip.c
│   │   │   │   ├── colormat.c
│   │   │   │   ├── cone.c
│   │   │   │   ├── copyback.c
│   │   │   │   ├── copyctx.c
│   │   │   │   ├── cube.c
│   │   │   │   ├── curve.c
│   │   │   │   ├── depthcue.c
│   │   │   │   ├── disk.c
│   │   │   │   ├── dof.c
│   │   │   │   ├── dofnot.c
│   │   │   │   ├── double.c
│   │   │   │   ├── drawboth.c
│   │   │   │   ├── drawbuf.c
│   │   │   │   ├── drawf.c
│   │   │   │   ├── etex.c
│   │   │   │   ├── feedback.c
│   │   │   │   ├── fog.c
│   │   │   │   ├── font.c
│   │   │   │   ├── jitter.h
│   │   │   │   ├── lclip.c
│   │   │   │   ├── light.c
│   │   │   │   ├── light2.c
│   │   │   │   ├── linelist.c
│   │   │   │   ├── lines.c
│   │   │   │   ├── list.c
│   │   │   │   ├── list2.c
│   │   │   │   ├── makefile
│   │   │   │   ├── material.c
│   │   │   │   ├── mcube.c
│   │   │   │   ├── mipmap.c
│   │   │   │   ├── model.c
│   │   │   │   ├── movelght.c
│   │   │   │   ├── npts.c
│   │   │   │   ├── nurbs.c
│   │   │   │   ├── pickdpth.c
│   │   │   │   ├── pickline.c
│   │   │   │   ├── picksqu.c
│   │   │   │   ├── plane.c
│   │   │   │   ├── planet.c
│   │   │   │   ├── planetup.c
│   │   │   │   ├── polys.c
│   │   │   │   ├── readme
│   │   │   │   ├── rgbrop.c
│   │   │   │   ├── robot.c
│   │   │   │   ├── robot2.c
│   │   │   │   ├── scclrlt.c
│   │   │   │   ├── scene.c
│   │   │   │   ├── scene2.c
│   │   │   │   ├── scenebmb.c
│   │   │   │   ├── sceneflt.c
│   │   │   │   ├── select.c
│   │   │   │   ├── simple.c
│   │   │   │   ├── smooth.c
│   │   │   │   ├── sources
│   │   │   │   ├── sphere.c
│   │   │   │   ├── stencil.c
│   │   │   │   ├── stroke.c
│   │   │   │   ├── surface.c
│   │   │   │   ├── surfgrid.c
│   │   │   │   ├── tea.c
│   │   │   │   ├── tea6.c
│   │   │   │   ├── teaamb.c
│   │   │   │   ├── teaambient.c
│   │   │   │   ├── teapots.c
│   │   │   │   ├── texgen.c
│   │   │   │   ├── texsurf.c
│   │   │   │   ├── tri.c
│   │   │   │   ├── tri2.c
│   │   │   │   ├── trim.c
│   │   │   │   ├── vaperf.c
│   │   │   │   ├── vasphere.cxx
│   │   │   │   ├── vtxtime.c
│   │   │   │   └── wfperf.c
│   │   │   └── dirs
│   │   ├── conform/
│   │   │   ├── conform/
│   │   │   │   ├── accum.c
│   │   │   │   ├── apfunc.c
│   │   │   │   ├── appl.c
│   │   │   │   ├── bclear.c
│   │   │   │   ├── bcolor.c
│   │   │   │   ├── bcorner.c
│   │   │   │   ├── bexact.c
│   │   │   │   ├── bitmap.c
│   │   │   │   ├── blend.c
│   │   │   │   ├── colramp.c
│   │   │   │   ├── copypix.c
│   │   │   │   ├── dither.c
│   │   │   │   ├── divzero.c
│   │   │   │   ├── dlist.c
│   │   │   │   ├── drawpix.c
│   │   │   │   ├── evalc.c
│   │   │   │   ├── evalv.c
│   │   │   │   ├── feedback.c
│   │   │   │   ├── fogexp.c
│   │   │   │   ├── foglin.c
│   │   │   │   ├── l_ac.c
│   │   │   │   ├── l_al.c
│   │   │   │   ├── l_am.c
│   │   │   │   ├── l_ap.c
│   │   │   │   ├── l_as.c
│   │   │   │   ├── l_dl.c
│   │   │   │   ├── l_dm.c
│   │   │   │   ├── l_dmn.c
│   │   │   │   ├── l_dmp.c
│   │   │   │   ├── l_em.c
│   │   │   │   ├── l_se.c
│   │   │   │   ├── l_sed.c
│   │   │   │   ├── l_sen.c
│   │   │   │   ├── l_sep.c
│   │   │   │   ├── l_sl.c
│   │   │   │   ├── l_sleha.c
│   │   │   │   ├── l_sm.c
│   │   │   │   ├── l_sn.c
│   │   │   │   ├── l_sp.c
│   │   │   │   ├── lineaa.c
│   │   │   │   ├── linehv.c
│   │   │   │   ├── linerast.c
│   │   │   │   ├── linestip.c
│   │   │   │   ├── logicop.c
│   │   │   │   ├── makefile
│   │   │   │   ├── mask.c
│   │   │   │   ├── miplin.c
│   │   │   │   ├── mipsel.c
│   │   │   │   ├── mstack.c
│   │   │   │   ├── mustpass.c
│   │   │   │   ├── pntaa.c
│   │   │   │   ├── pntrast.c
│   │   │   │   ├── polycull.c
│   │   │   │   ├── polyedge.c
│   │   │   │   ├── polyface.c
│   │   │   │   ├── polystip.c
│   │   │   │   ├── quadrast.c
│   │   │   │   ├── scissor.c
│   │   │   │   ├── select.c
│   │   │   │   ├── sources
│   │   │   │   ├── spclear.c
│   │   │   │   ├── spcorner.c
│   │   │   │   ├── spfunc.c
│   │   │   │   ├── spop.c
│   │   │   │   ├── testlist
│   │   │   │   ├── tests.c
│   │   │   │   ├── texbc.c
│   │   │   │   ├── texdecal.c
│   │   │   │   ├── tproto.h
│   │   │   │   ├── triaa.c
│   │   │   │   ├── trirast.c
│   │   │   │   ├── tristip.c
│   │   │   │   ├── tritile.c
│   │   │   │   ├── vorder.c
│   │   │   │   ├── vpclamp.c
│   │   │   │   ├── xform.c
│   │   │   │   ├── xformmix.c
│   │   │   │   ├── xformn.c
│   │   │   │   ├── xformvp.c
│   │   │   │   ├── zbclear.c
│   │   │   │   └── zbfunc.c
│   │   │   ├── confshel/
│   │   │   │   ├── conform.h
│   │   │   │   ├── driver.c
│   │   │   │   ├── driver.h
│   │   │   │   ├── makefile
│   │   │   │   ├── path.c
│   │   │   │   ├── path.h
│   │   │   │   ├── pathdata.c
│   │   │   │   ├── pathdata.h
│   │   │   │   ├── paths.c
│   │   │   │   ├── shell.c
│   │   │   │   ├── sources
│   │   │   │   ├── util.c
│   │   │   │   ├── util.h
│   │   │   │   ├── utile.c
│   │   │   │   ├── utile.h
│   │   │   │   ├── utilg.c
│   │   │   │   ├── utilg.h
│   │   │   │   ├── utilm.c
│   │   │   │   ├── utilm.h
│   │   │   │   ├── utilru.c
│   │   │   │   ├── utilru.h
│   │   │   │   ├── utils.c
│   │   │   │   └── utils.h
│   │   │   ├── covgl/
│   │   │   │   ├── a.c
│   │   │   │   ├── b.c
│   │   │   │   ├── c.c
│   │   │   │   ├── d.c
│   │   │   │   ├── data.c
│   │   │   │   ├── e.c
│   │   │   │   ├── enum.c
│   │   │   │   ├── f.c
│   │   │   │   ├── g.c
│   │   │   │   ├── h.c
│   │   │   │   ├── i.c
│   │   │   │   ├── l.c
│   │   │   │   ├── m.c
│   │   │   │   ├── makefile
│   │   │   │   ├── n.c
│   │   │   │   ├── o.c
│   │   │   │   ├── p.c
│   │   │   │   ├── r.c
│   │   │   │   ├── s.c
│   │   │   │   ├── shell.c
│   │   │   │   ├── shell.h
│   │   │   │   ├── sources
│   │   │   │   ├── t.c
│   │   │   │   └── v.c
│   │   │   ├── covglu/
│   │   │   │   ├── b.c
│   │   │   │   ├── c.c
│   │   │   │   ├── d.c
│   │   │   │   ├── data.c
│   │   │   │   ├── e.c
│   │   │   │   ├── enum.c
│   │   │   │   ├── g.c
│   │   │   │   ├── l.c
│   │   │   │   ├── makefile
│   │   │   │   ├── n.c
│   │   │   │   ├── o.c
│   │   │   │   ├── p.c
│   │   │   │   ├── q.c
│   │   │   │   ├── s.c
│   │   │   │   ├── shell.c
│   │   │   │   ├── shell.h
│   │   │   │   ├── sources
│   │   │   │   ├── t.c
│   │   │   │   └── u.c
│   │   │   ├── ctk/
│   │   │   │   ├── ctk.h
│   │   │   │   ├── ctkw.c
│   │   │   │   ├── ctkx.c
│   │   │   │   ├── makefile
│   │   │   │   └── sources
│   │   │   ├── primtest/
│   │   │   │   ├── alias.c
│   │   │   │   ├── alpha.c
│   │   │   │   ├── blend.c
│   │   │   │   ├── depth.c
│   │   │   │   ├── dither.c
│   │   │   │   ├── driver.c
│   │   │   │   ├── driver.h
│   │   │   │   ├── fog.c
│   │   │   │   ├── hint.c
│   │   │   │   ├── light.c
│   │   │   │   ├── logic.c
│   │   │   │   ├── makefile
│   │   │   │   ├── prim.c
│   │   │   │   ├── scissor.c
│   │   │   │   ├── shade.c
│   │   │   │   ├── shell.c
│   │   │   │   ├── shell.h
│   │   │   │   ├── sources
│   │   │   │   ├── stencil.c
│   │   │   │   ├── stipple.c
│   │   │   │   ├── texture.c
│   │   │   │   └── tproto.h
│   │   │   ├── conform1.bat
│   │   │   ├── conform2.bat
│   │   │   ├── conform3.bat
│   │   │   ├── conform4.bat
│   │   │   └── dirs
│   │   ├── demos/
│   │   │   ├── atlantis/
│   │   │   │   ├── atlantis.c
│   │   │   │   ├── atlantis.h
│   │   │   │   ├── dolphin.c
│   │   │   │   ├── makefile
│   │   │   │   ├── shark.c
│   │   │   │   ├── sources
│   │   │   │   ├── swim.c
│   │   │   │   └── whale.c
│   │   │   ├── backtrac/
│   │   │   │   ├── backtrac.cxx
│   │   │   │   ├── backtrac.rc
│   │   │   │   ├── cbacks.cxx
│   │   │   │   ├── cbacks.hxx
│   │   │   │   ├── color.hxx
│   │   │   │   ├── floor.rgb
│   │   │   │   ├── floor2.rgb
│   │   │   │   ├── go.cmd
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.sdk
│   │   │   │   ├── menu.h
│   │   │   │   ├── opengl.rgb
│   │   │   │   ├── point.cxx
│   │   │   │   ├── point.hxx
│   │   │   │   ├── readme
│   │   │   │   ├── scene.cxx
│   │   │   │   ├── scene.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── unitdisk.cxx
│   │   │   │   └── unitdisk.hxx
│   │   │   ├── insect/
│   │   │   │   ├── gl42ogl.c
│   │   │   │   ├── gl42ogl.h
│   │   │   │   ├── insect.c
│   │   │   │   ├── insect.h
│   │   │   │   ├── insectco.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mat.c
│   │   │   │   ├── parts.c
│   │   │   │   └── sources
│   │   │   ├── misc/
│   │   │   │   ├── makefile
│   │   │   │   ├── miscflt.h
│   │   │   │   ├── miscutil.c
│   │   │   │   ├── miscutil.h
│   │   │   │   ├── scube.c
│   │   │   │   ├── sources
│   │   │   │   └── spots.c
│   │   │   ├── phong/
│   │   │   │   ├── auxtea.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   ├── teapot.geom
│   │   │   │   ├── test.cxx
│   │   │   │   ├── testres.h
│   │   │   │   └── vector.h
│   │   │   ├── puzzle/
│   │   │   │   ├── makefile
│   │   │   │   ├── puzzle.c
│   │   │   │   ├── sources
│   │   │   │   ├── trackbal.c
│   │   │   │   └── trackbal.h
│   │   │   ├── stonehen/
│   │   │   │   ├── atmosphe.cxx
│   │   │   │   ├── atmosphe.h
│   │   │   │   ├── callback.cxx
│   │   │   │   ├── callback.h
│   │   │   │   ├── color.h
│   │   │   │   ├── cv.rgb
│   │   │   │   ├── ellipse.cxx
│   │   │   │   ├── ellipse.h
│   │   │   │   ├── grass.rgb
│   │   │   │   ├── main.cxx
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.sdk
│   │   │   │   ├── marble.rgb
│   │   │   │   ├── point.cxx
│   │   │   │   ├── point.h
│   │   │   │   ├── rgbimage.cxx
│   │   │   │   ├── ring.cxx
│   │   │   │   ├── ring.h
│   │   │   │   ├── roundwal.cxx
│   │   │   │   ├── roundwal.h
│   │   │   │   ├── scene.cxx
│   │   │   │   ├── scene.h
│   │   │   │   ├── setpixel.cxx
│   │   │   │   ├── setpixel.h
│   │   │   │   ├── sources
│   │   │   │   ├── stone.cxx
│   │   │   │   ├── stone.h
│   │   │   │   ├── stonehen.cxx
│   │   │   │   ├── stonehen.h
│   │   │   │   ├── stonehen.ico
│   │   │   │   ├── stonehen.rbj
│   │   │   │   ├── stonehen.rc
│   │   │   │   ├── stonerc.h
│   │   │   │   ├── telescop.cxx
│   │   │   │   ├── telescop.h
│   │   │   │   ├── timedate.cxx
│   │   │   │   ├── timedate.h
│   │   │   │   ├── treewall.rgb
│   │   │   │   └── treewall.tlf
│   │   │   ├── viewer/
│   │   │   │   ├── global.h
│   │   │   │   ├── glwindow.c
│   │   │   │   ├── glwindow.h
│   │   │   │   ├── makefile
│   │   │   │   ├── math.c
│   │   │   │   ├── nff.c
│   │   │   │   ├── nff.h
│   │   │   │   ├── obj.c
│   │   │   │   ├── scene.h
│   │   │   │   ├── sources
│   │   │   │   ├── trackbal.c
│   │   │   │   ├── trackbal.h
│   │   │   │   ├── viewer.c
│   │   │   │   ├── viewer.ico
│   │   │   │   └── viewer.rc
│   │   │   └── dirs
│   │   ├── gldd/
│   │   │   ├── lib/
│   │   │   │   ├── ddwin.cxx
│   │   │   │   ├── gldd.h
│   │   │   │   ├── glddint.hxx
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.hxx
│   │   │   │   └── sources
│   │   │   └── single/
│   │   │       ├── ddwave.c
│   │   │       ├── makefile
│   │   │       ├── sources
│   │   │       └── vtex.c
│   │   ├── glut/
│   │   │   ├── src/
│   │   │   │   ├── capxfont.c
│   │   │   │   ├── glt8x13.c
│   │   │   │   ├── glt9x15.c
│   │   │   │   ├── gltbitmp.c
│   │   │   │   ├── gltbitmp.h
│   │   │   │   ├── gltcindx.c
│   │   │   │   ├── gltdials.c
│   │   │   │   ├── gltevent.c
│   │   │   │   ├── gltext.c
│   │   │   │   ├── gltget.c
│   │   │   │   ├── gltinit.c
│   │   │   │   ├── gltint.h
│   │   │   │   ├── gltmenu.c
│   │   │   │   ├── gltmromn.c
│   │   │   │   ├── gltos.h
│   │   │   │   ├── gltromn.c
│   │   │   │   ├── gltshape.c
│   │   │   │   ├── gltspace.c
│   │   │   │   ├── gltstrke.c
│   │   │   │   ├── gltstrke.h
│   │   │   │   ├── glttablt.c
│   │   │   │   ├── glttpot.c
│   │   │   │   ├── glttr10.c
│   │   │   │   ├── glttr24.c
│   │   │   │   ├── gltutil.c
│   │   │   │   ├── gltwin.c
│   │   │   │   ├── gltwmisc.c
│   │   │   │   ├── gntmake.mk
│   │   │   │   ├── indent.pro
│   │   │   │   ├── layrutil.c
│   │   │   │   ├── layrutil.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.i
│   │   │   │   ├── makefile.sgi
│   │   │   │   ├── mromn.stk
│   │   │   │   ├── roman.stk
│   │   │   │   ├── strkegen.y
│   │   │   │   ├── strkelex.l
│   │   │   │   ├── stroke.h
│   │   │   │   ├── wgltget.c
│   │   │   │   ├── wgltinpt.c
│   │   │   │   ├── wgltmenu.c
│   │   │   │   ├── wgltos.c
│   │   │   │   ├── wgltpal.c
│   │   │   │   ├── xgltget.c
│   │   │   │   ├── xgltinpt.c
│   │   │   │   ├── xgltmenu.c
│   │   │   │   ├── xgltos.c
│   │   │   │   └── xgltpal.c
│   │   │   ├── test/
│   │   │   │   ├── bezmesh.c
│   │   │   │   ├── bitfont.c
│   │   │   │   ├── checker.c
│   │   │   │   ├── dinospin.c
│   │   │   │   ├── fog.c
│   │   │   │   ├── glutdino.c
│   │   │   │   ├── lightlab.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.sgi
│   │   │   │   ├── olympic.c
│   │   │   │   ├── origami.c
│   │   │   │   ├── scene.c
│   │   │   │   ├── sphere.c
│   │   │   │   ├── sphere2.c
│   │   │   │   ├── stroke.c
│   │   │   │   ├── subwin.c
│   │   │   │   ├── teapots.c
│   │   │   │   ├── test1.c
│   │   │   │   ├── test10.c
│   │   │   │   ├── test11.c
│   │   │   │   ├── test12.c
│   │   │   │   ├── test2.c
│   │   │   │   ├── test3.c
│   │   │   │   ├── test4.c
│   │   │   │   ├── test5.c
│   │   │   │   ├── test6.c
│   │   │   │   ├── test7.c
│   │   │   │   ├── test8.c
│   │   │   │   └── test9.c
│   │   │   ├── glut.h
│   │   │   └── readme
│   │   ├── glwin/
│   │   │   ├── lib/
│   │   │   │   ├── glwin.c
│   │   │   │   ├── glwin.h
│   │   │   │   ├── glwinint.h
│   │   │   │   ├── makefile
│   │   │   │   ├── precomp.h
│   │   │   │   └── sources
│   │   │   └── single/
│   │   │       ├── glw.c
│   │   │       ├── makefile
│   │   │       └── sources
│   │   ├── misc/
│   │   │   ├── common/
│   │   │   │   ├── trackbal/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── trackbal.c
│   │   │   │   │   └── trackbal.h
│   │   │   │   └── dirs
│   │   │   ├── font/
│   │   │   │   ├── charspin/
│   │   │   │   │   ├── charspin.c
│   │   │   │   │   ├── charspin.rc
│   │   │   │   │   ├── font.ico
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── stress/
│   │   │   │   │   ├── fontstrs.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── membrane/
│   │   │   │   ├── makefile
│   │   │   │   ├── membrane.cxx
│   │   │   │   ├── membrane.hxx
│   │   │   │   ├── objects.cxx
│   │   │   │   ├── objects.hxx
│   │   │   │   ├── sources
│   │   │   │   ├── wave.cxx
│   │   │   │   └── wave.hxx
│   │   │   ├── pgonoffs/
│   │   │   │   ├── glos.h
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── toffset.c
│   │   │   ├── uidemo/
│   │   │   │   ├── butthead.bmp
│   │   │   │   ├── cele.bmp
│   │   │   │   ├── context.cxx
│   │   │   │   ├── context.hxx
│   │   │   │   ├── ctxmenu.cxx
│   │   │   │   ├── frans.bmp
│   │   │   │   ├── hand.cur
│   │   │   │   ├── johncutout.bmp
│   │   │   │   ├── leifcutout.bmp
│   │   │   │   ├── logend.cxx
│   │   │   │   ├── loghot.cxx
│   │   │   │   ├── loginit.cxx
│   │   │   │   ├── logobj.cxx
│   │   │   │   ├── logobj.hxx
│   │   │   │   ├── logon.cxx
│   │   │   │   ├── logon.hxx
│   │   │   │   ├── logon.rc
│   │   │   │   ├── makefile
│   │   │   │   ├── marc.bmp
│   │   │   │   ├── marccutout.bmp
│   │   │   │   ├── resource.h
│   │   │   │   ├── sources
│   │   │   │   ├── test.cxx
│   │   │   │   ├── uidemo.cxx
│   │   │   │   ├── uidemo.h
│   │   │   │   ├── uidemo.hxx
│   │   │   │   ├── util.cxx
│   │   │   │   ├── util.hxx
│   │   │   │   ├── vadicutout.bmp
│   │   │   │   └── welcome.bmp
│   │   │   └── dirs
│   │   ├── profiler/
│   │   │   ├── ay.ico
│   │   │   ├── buffers.cpp
│   │   │   ├── buffers.h
│   │   │   ├── colrchk.bmp
│   │   │   ├── fog.cpp
│   │   │   ├── fog.h
│   │   │   ├── gle.exe
│   │   │   ├── hugetest.cpp
│   │   │   ├── hugetest.h
│   │   │   ├── input
│   │   │   ├── large1.cpp
│   │   │   ├── large1.h
│   │   │   ├── large2.cpp
│   │   │   ├── large2.h
│   │   │   ├── lighting.cpp
│   │   │   ├── lighting.h
│   │   │   ├── macros.h
│   │   │   ├── makefile
│   │   │   ├── monochk.bmp
│   │   │   ├── ogl.ico
│   │   │   ├── pntlist.cpp
│   │   │   ├── pntlist.h
│   │   │   ├── prfl.cpp
│   │   │   ├── prfl.h
│   │   │   ├── primtest.cpp
│   │   │   ├── primtest.h
│   │   │   ├── profiler.aps
│   │   │   ├── profiler.cpp
│   │   │   ├── profiler.dsp
│   │   │   ├── profiler.dsw
│   │   │   ├── profiler.ico
│   │   │   ├── profiler.ncb
│   │   │   ├── profiler.opt
│   │   │   ├── profiler.plg
│   │   │   ├── profiler.rc
│   │   │   ├── raster.cpp
│   │   │   ├── raster.h
│   │   │   ├── readme.doc
│   │   │   ├── resource.h
│   │   │   ├── scripter.cpp
│   │   │   ├── scripter.dsp
│   │   │   ├── scripter.plg
│   │   │   ├── skeltest.cpp
│   │   │   ├── skeltest.h
│   │   │   ├── small1.cpp
│   │   │   ├── small1.h
│   │   │   ├── small2.cpp
│   │   │   ├── small2.h
│   │   │   ├── sources
│   │   │   ├── square.cpp
│   │   │   ├── square.h
│   │   │   ├── teapot.cpp
│   │   │   ├── teapot.h
│   │   │   ├── texture.cpp
│   │   │   ├── texture.h
│   │   │   ├── tptlght.cpp
│   │   │   ├── tptlght.h
│   │   │   ├── tpttxtr.cpp
│   │   │   ├── tpttxtr.h
│   │   │   ├── ui_huge.cpp
│   │   │   └── ui_huge.h
│   │   ├── samples/
│   │   │   ├── 1.rgb
│   │   │   ├── 2.rgb
│   │   │   ├── 3.rgb
│   │   │   ├── 4.rgb
│   │   │   ├── ddtex.c
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── taccum.c
│   │   │   ├── tbitmap1.c
│   │   │   ├── tbitmap2.c
│   │   │   ├── tcopy.c
│   │   │   ├── tdepth.c
│   │   │   ├── tdibtex.c
│   │   │   ├── teval.c
│   │   │   ├── tfog.c
│   │   │   ├── tfont.c
│   │   │   ├── tline.c
│   │   │   ├── tlogo.c
│   │   │   ├── tnurb.c
│   │   │   ├── tolympic.c
│   │   │   ├── tpoint.c
│   │   │   ├── tprim.c
│   │   │   ├── tquad.c
│   │   │   ├── tselect.c
│   │   │   ├── tspeed.c
│   │   │   ├── tsphere.c
│   │   │   ├── tstar.c
│   │   │   ├── tstencil.c
│   │   │   ├── tstretch.c
│   │   │   ├── ttex2.c
│   │   │   ├── ttexture.c
│   │   │   ├── ttri.c
│   │   │   ├── twave.c
│   │   │   └── twave2.c
│   │   ├── seepal/
│   │   │   ├── cube.ico
│   │   │   ├── cube2.ico
│   │   │   ├── makefile
│   │   │   ├── seepal.c
│   │   │   ├── seepal.rc
│   │   │   └── sources
│   │   ├── simple/
│   │   │   ├── ci/
│   │   │   │   ├── glcube/
│   │   │   │   │   ├── cube.ico
│   │   │   │   │   ├── glcube.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── pntrast/
│   │   │   │   │   ├── hellowin.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── timecube/
│   │   │   │   │   ├── cube.ico
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── timecube.c
│   │   │   │   │   └── timecube.rc
│   │   │   │   ├── trirast/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── trirast.c
│   │   │   │   ├── triz/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── triz.c
│   │   │   │   └── dirs
│   │   │   ├── rgb/
│   │   │   │   ├── d3dapp/
│   │   │   │   │   ├── d3dmacs.h
│   │   │   │   │   ├── d3dmath.c
│   │   │   │   │   ├── d3dmath.h
│   │   │   │   │   ├── d3dsphr.c
│   │   │   │   │   ├── d3dsphr.h
│   │   │   │   │   ├── lclib.c
│   │   │   │   │   ├── lclib.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── rmdemo.h
│   │   │   │   │   ├── rmerror.c
│   │   │   │   │   ├── rmerror.h
│   │   │   │   │   ├── rmmain.cpp
│   │   │   │   │   ├── rmmain.h
│   │   │   │   │   └── sources
│   │   │   │   ├── d3dtest.3/
│   │   │   │   │   ├── d3derror.h
│   │   │   │   │   ├── d3dtest.cpp
│   │   │   │   │   ├── d3dtest.def
│   │   │   │   │   ├── d3dtest.ico
│   │   │   │   │   ├── d3dtest.rc
│   │   │   │   │   ├── d3dtextr.c
│   │   │   │   │   ├── d3dtextr.h
│   │   │   │   │   ├── error.h
│   │   │   │   │   ├── globals.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── makefile.old
│   │   │   │   │   ├── msvc.mk
│   │   │   │   │   ├── pixtest.c
│   │   │   │   │   ├── pixtest.h
│   │   │   │   │   ├── polytest.c
│   │   │   │   │   ├── polytest.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   └── sources
│   │   │   │   ├── dciinfo/
│   │   │   │   │   ├── dciinfo.c
│   │   │   │   │   ├── dciinfo.h
│   │   │   │   │   ├── dciinfo.ico
│   │   │   │   │   ├── dciinfo.rc
│   │   │   │   │   ├── font.ico
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── dino/
│   │   │   │   │   ├── dino.c
│   │   │   │   │   ├── glxdino.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── sources.win
│   │   │   │   ├── gfxperf/
│   │   │   │   │   ├── d3dexbuf.cpp
│   │   │   │   │   ├── d3dlight.cpp
│   │   │   │   │   ├── d3dmatrl.cpp
│   │   │   │   │   ├── d3dmatrx.cpp
│   │   │   │   │   ├── d3drend.cpp
│   │   │   │   │   ├── d3drend.h
│   │   │   │   │   ├── d3dtex.cpp
│   │   │   │   │   ├── d3dwin.cpp
│   │   │   │   │   ├── gfxperf.cpp
│   │   │   │   │   ├── gfxperf.def
│   │   │   │   │   ├── gfxperf.ico
│   │   │   │   │   ├── gfxperf.rc
│   │   │   │   │   ├── glexbuf.cpp
│   │   │   │   │   ├── gllight.cpp
│   │   │   │   │   ├── glmatrl.cpp
│   │   │   │   │   ├── glmatrx.cpp
│   │   │   │   │   ├── globals.h
│   │   │   │   │   ├── glrend.cpp
│   │   │   │   │   ├── glrend.h
│   │   │   │   │   ├── gltex.cpp
│   │   │   │   │   ├── gltk.cpp
│   │   │   │   │   ├── gltk.h
│   │   │   │   │   ├── glwin.cpp
│   │   │   │   │   ├── loadppm.cpp
│   │   │   │   │   ├── loadppm.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.cpp
│   │   │   │   │   ├── pixtest.cpp
│   │   │   │   │   ├── pixtest.h
│   │   │   │   │   ├── polytest.cpp
│   │   │   │   │   ├── polytest.h
│   │   │   │   │   ├── rend.h
│   │   │   │   │   ├── resource.h
│   │   │   │   │   ├── sfiltest.cpp
│   │   │   │   │   ├── sfiltest.h
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── util.cpp
│   │   │   │   │   ├── util.h
│   │   │   │   │   └── uuid.c
│   │   │   │   ├── glcube/
│   │   │   │   │   ├── cube.ico
│   │   │   │   │   ├── glcube.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   ├── lathe/
│   │   │   │   │   ├── cube.ico
│   │   │   │   │   ├── cube2.ico
│   │   │   │   │   ├── globals.h
│   │   │   │   │   ├── input.c
│   │   │   │   │   ├── lathe.c
│   │   │   │   │   ├── lathe.rc
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── math.c
│   │   │   │   │   ├── mesh.c
│   │   │   │   │   ├── mesh.h
│   │   │   │   │   ├── object.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── ssopengl.h
│   │   │   │   │   ├── trackbal.c
│   │   │   │   │   ├── trackbal.h
│   │   │   │   │   └── wcross.cur
│   │   │   │   ├── mandel/
│   │   │   │   │   ├── font.ico
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mandel.c
│   │   │   │   │   ├── mandel.h
│   │   │   │   │   ├── mandel.rc
│   │   │   │   │   ├── savea8.c
│   │   │   │   │   └── sources
│   │   │   │   ├── mfgls/
│   │   │   │   │   ├── accanti.c
│   │   │   │   │   ├── alpha3d.c
│   │   │   │   │   ├── anti.c
│   │   │   │   │   ├── antipnt.c
│   │   │   │   │   ├── bfont.h
│   │   │   │   │   ├── cullver.c
│   │   │   │   │   ├── drawf.c
│   │   │   │   │   ├── etex.c
│   │   │   │   │   ├── glsutil.c
│   │   │   │   │   ├── glsutil.h
│   │   │   │   │   ├── jitter.h
│   │   │   │   │   ├── linelist.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── material.c
│   │   │   │   │   ├── mfgls.c
│   │   │   │   │   ├── mfgls.h
│   │   │   │   │   ├── ofont.c
│   │   │   │   │   ├── oglmod.h
│   │   │   │   │   ├── pch.c
│   │   │   │   │   ├── polys.c
│   │   │   │   │   ├── sharel.c
│   │   │   │   │   ├── smooth.c
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── stencil.c
│   │   │   │   │   ├── surfgrid.c
│   │   │   │   │   ├── teapots.c
│   │   │   │   │   ├── texpal.c
│   │   │   │   │   ├── texsurf.c
│   │   │   │   │   ├── varray.c
│   │   │   │   │   └── vptitle.c
│   │   │   │   ├── pix/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.c
│   │   │   │   │   ├── pix.c
│   │   │   │   │   └── sources
│   │   │   │   ├── sharel/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── pch.c
│   │   │   │   │   ├── sharel.c
│   │   │   │   │   └── sources
│   │   │   │   ├── timecube/
│   │   │   │   │   ├── cube.ico
│   │   │   │   │   ├── cube2.ico
│   │   │   │   │   ├── fastdib.c
│   │   │   │   │   ├── fastdib.h
│   │   │   │   │   ├── fastdib.txt
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   ├── timecube.c
│   │   │   │   │   └── timecube.rc
│   │   │   │   ├── trirast/
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── sources
│   │   │   │   │   └── trirast.c
│   │   │   │   └── dirs
│   │   │   └── dirs
│   │   ├── tools/
│   │   │   ├── mcdtab/
│   │   │   │   ├── addon.h
│   │   │   │   ├── clssfact.cpp
│   │   │   │   ├── clssfact.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mcdtab.cpp
│   │   │   │   ├── mcdtab.def
│   │   │   │   ├── mcdtab.h
│   │   │   │   ├── mcdtab.ini
│   │   │   │   ├── mcdtab.rc
│   │   │   │   ├── mcdtab.rcv
│   │   │   │   ├── ogl.ico
│   │   │   │   ├── propsext.cpp
│   │   │   │   ├── propsext.h
│   │   │   │   ├── rc.h
│   │   │   │   └── sources
│   │   │   ├── capimips.c
│   │   │   ├── d2hex.c
│   │   │   ├── f2hex.c
│   │   │   ├── floattst.c
│   │   │   ├── hex2d.c
│   │   │   ├── hex2f.c
│   │   │   ├── makefile
│   │   │   ├── printpfd.c
│   │   │   ├── sources
│   │   │   └── win8map.c
│   │   └── dirs
│   ├── toolkits/
│   │   ├── libaux/
│   │   │   ├── 3d.h
│   │   │   ├── font.c
│   │   │   ├── glaux.c
│   │   │   ├── image.c
│   │   │   ├── makefile
│   │   │   ├── shapes.c
│   │   │   ├── sources
│   │   │   ├── teapot.c
│   │   │   ├── teapot.h
│   │   │   ├── tk.c
│   │   │   ├── tk.h
│   │   │   ├── tkdib.c
│   │   │   ├── tkfont.c
│   │   │   ├── tkimage.c
│   │   │   ├── vect3d.c
│   │   │   └── xform.c
│   │   ├── libmtk/
│   │   │   ├── clear.cxx
│   │   │   ├── clear.hxx
│   │   │   ├── color.c
│   │   │   ├── fastdib.c
│   │   │   ├── glutil.cxx
│   │   │   ├── glutil.hxx
│   │   │   ├── makefile
│   │   │   ├── math.c
│   │   │   ├── mtk.h
│   │   │   ├── mtk.hxx
│   │   │   ├── mtkanim.cxx
│   │   │   ├── mtkanim.hxx
│   │   │   ├── mtkbmp.cxx
│   │   │   ├── mtkbmp.hxx
│   │   │   ├── mtkdebug.h
│   │   │   ├── mtkinit.cxx
│   │   │   ├── mtkinit.hxx
│   │   │   ├── mtkwin.cxx
│   │   │   ├── mtkwin.hxx
│   │   │   ├── mtkwproc.cxx
│   │   │   ├── mtkwproc.hxx
│   │   │   ├── palette.cxx
│   │   │   ├── palette.hxx
│   │   │   ├── pixelfmt.c
│   │   │   ├── sources
│   │   │   ├── texa8.cxx
│   │   │   ├── texbmp.cxx
│   │   │   ├── texrgb.cxx
│   │   │   ├── texture.cxx
│   │   │   ├── texture.hxx
│   │   │   ├── timer.cxx
│   │   │   ├── timer.hxx
│   │   │   ├── trackbal.c
│   │   │   ├── trackbal.h
│   │   │   ├── util.cxx
│   │   │   └── util.hxx
│   │   ├── libtk/
│   │   │   ├── dib.c
│   │   │   ├── font.c
│   │   │   ├── font.h
│   │   │   ├── image.c
│   │   │   ├── readme.txt
│   │   │   ├── tk.c
│   │   │   └── tk.h
│   │   └── dirs
│   ├── dirs
│   └── global.mk
├── private/
│   ├── public.9x/
│   │   ├── inc/
│   │   │   └── temp.txt
│   │   └── lib/
│   │       └── temp.txt
│   └── public.frozen/
│       ├── inc/
│       │   └── temp.txt
│       └── lib/
│           └── temp.txt
├── published/
│   ├── ddraw/
│   │   ├── ddraw.x
│   │   ├── ddrawi.x
│   │   └── dvp.x
│   ├── ddrawex/
│   │   ├── ddrawex.x
│   │   ├── makefile
│   │   └── sources
│   ├── directx/
│   │   ├── dinput/
│   │   │   ├── dimkhdr.m4
│   │   │   ├── dinput.fmt
│   │   │   ├── dinput.w
│   │   │   ├── dinputd.w
│   │   │   ├── dinputk.w
│   │   │   ├── disysdef.w
│   │   │   ├── genre.w
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── mkhdr.m4
│   │   │   ├── mkhdr.pl
│   │   │   ├── semantic.w
│   │   │   ├── semdef.w
│   │   │   ├── semini.w
│   │   │   └── sources
│   │   ├── dmusic/
│   │   │   ├── inc/
│   │   │   │   ├── dls1.h
│   │   │   │   ├── dls2.h
│   │   │   │   ├── dmdls.h
│   │   │   │   ├── dmerror.h
│   │   │   │   ├── dmksctrl.h
│   │   │   │   ├── dmplugin.h
│   │   │   │   ├── dmusicc.h
│   │   │   │   ├── dmusicf.h
│   │   │   │   ├── dmusici.h
│   │   │   │   ├── dmusics.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   └── sources
│   │   │   └── dirs
│   │   ├── dplay/
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dsetup/
│   │   │   ├── dsetup.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   ├── sed.exe
│   │   │   └── sources
│   │   ├── dsound/
│   │   │   ├── dsound.x
│   │   │   ├── dsprv.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── dxsdk/
│   │   │   ├── dxerr8.x
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   └── dirs
│   ├── dload/
│   │   ├── ddraw.c
│   │   ├── makefile
│   │   ├── msacm32.c
│   │   ├── multimediapch.h
│   │   ├── sources
│   │   ├── winmm.c
│   │   └── wmvcore.c
│   ├── dshow/
│   │   ├── edevctrl.h
│   │   ├── makefile
│   │   └── sources
│   ├── dxg/
│   │   ├── d3d.w
│   │   ├── d3d8.w
│   │   ├── d3d8caps.w
│   │   ├── d3d8mkhdr.m4
│   │   ├── d3d8rgbrast.h
│   │   ├── d3d8sddi.x
│   │   ├── d3d8typs.w
│   │   ├── d3dcaps.w
│   │   ├── d3ddm.hpp
│   │   ├── d3dhal.w
│   │   ├── d3dhalex.x
│   │   ├── d3dlegacy.x
│   │   ├── d3dmkhdr.m4
│   │   ├── d3dnthal.x
│   │   ├── d3dtypes.w
│   │   ├── d3dvec.x
│   │   ├── d3dx.h
│   │   ├── d3dx8.w
│   │   ├── d3dx8core.h
│   │   ├── d3dx8effect.h
│   │   ├── d3dx8math.h
│   │   ├── d3dx8math.inl
│   │   ├── d3dx8mesh.w
│   │   ├── d3dx8shape.h
│   │   ├── d3dx8tex.h
│   │   ├── d3dxcore.h
│   │   ├── d3dxerr.w
│   │   ├── d3dxerrdef.w
│   │   ├── d3dxmath.h
│   │   ├── d3dxmath.inl
│   │   ├── d3dxshapes.h
│   │   ├── d3dxsprite.h
│   │   ├── ddkernel.x
│   │   ├── ddmc.x
│   │   ├── ddraw.x
│   │   ├── ddrawi.x
│   │   ├── ddrawint.x
│   │   ├── dmemmgr.x
│   │   ├── dvp.x
│   │   ├── dx7todx8.x
│   │   ├── dx95type.x
│   │   ├── dxfile.w
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── rmxfguid.w
│   │   ├── rmxftmpl.w
│   │   └── sources
│   ├── dxmdev/
│   │   ├── dshowdev/
│   │   │   ├── base/
│   │   │   │   ├── activex.rcv
│   │   │   │   ├── activex.ver
│   │   │   │   ├── amextra.cpp
│   │   │   │   ├── amextra.h
│   │   │   │   ├── amfilter.cpp
│   │   │   │   ├── amfilter.h
│   │   │   │   ├── amvideo.cpp
│   │   │   │   ├── baseclasses.dsp
│   │   │   │   ├── baseclasses.dsw
│   │   │   │   ├── cache.h
│   │   │   │   ├── combase.cpp
│   │   │   │   ├── combase.h
│   │   │   │   ├── cprop.cpp
│   │   │   │   ├── cprop.h
│   │   │   │   ├── ctlutil.cpp
│   │   │   │   ├── ctlutil.h
│   │   │   │   ├── ddmm.cpp
│   │   │   │   ├── ddmm.h
│   │   │   │   ├── dllentry.cpp
│   │   │   │   ├── dllsetup.cpp
│   │   │   │   ├── dllsetup.h
│   │   │   │   ├── dxmperf.h
│   │   │   │   ├── fourcc.h
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── measure.h
│   │   │   │   ├── msgthrd.h
│   │   │   │   ├── mtype.cpp
│   │   │   │   ├── mtype.h
│   │   │   │   ├── outputq.cpp
│   │   │   │   ├── outputq.h
│   │   │   │   ├── perflog.cpp
│   │   │   │   ├── perflog.h
│   │   │   │   ├── perfstruct.h
│   │   │   │   ├── pstream.cpp
│   │   │   │   ├── pstream.h
│   │   │   │   ├── pullpin.cpp
│   │   │   │   ├── pullpin.h
│   │   │   │   ├── refclock.cpp
│   │   │   │   ├── refclock.h
│   │   │   │   ├── reftime.h
│   │   │   │   ├── renbase.cpp
│   │   │   │   ├── renbase.h
│   │   │   │   ├── schedule.cpp
│   │   │   │   ├── schedule.h
│   │   │   │   ├── seekpt.cpp
│   │   │   │   ├── seekpt.h
│   │   │   │   ├── source.cpp
│   │   │   │   ├── source.h
│   │   │   │   ├── sources
│   │   │   │   ├── streams.h
│   │   │   │   ├── strmctl.cpp
│   │   │   │   ├── strmctl.h
│   │   │   │   ├── sysclock.cpp
│   │   │   │   ├── sysclock.h
│   │   │   │   ├── transfrm.cpp
│   │   │   │   ├── transfrm.h
│   │   │   │   ├── transip.cpp
│   │   │   │   ├── transip.h
│   │   │   │   ├── videoctl.cpp
│   │   │   │   ├── videoctl.h
│   │   │   │   ├── vtrans.cpp
│   │   │   │   ├── vtrans.h
│   │   │   │   ├── winctrl.cpp
│   │   │   │   ├── winctrl.h
│   │   │   │   ├── winutil.cpp
│   │   │   │   ├── winutil.h
│   │   │   │   ├── wxdebug.cpp
│   │   │   │   ├── wxdebug.h
│   │   │   │   ├── wxlist.cpp
│   │   │   │   ├── wxlist.h
│   │   │   │   ├── wxutil.cpp
│   │   │   │   └── wxutil.h
│   │   │   ├── dmodev/
│   │   │   │   ├── idl/
│   │   │   │   │   ├── dmodshow.idl
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mediaobj.idl
│   │   │   │   │   ├── medparam.idl
│   │   │   │   │   └── sources
│   │   │   │   ├── include/
│   │   │   │   │   ├── dmo.h
│   │   │   │   │   ├── dmobase.h
│   │   │   │   │   ├── dmoimpl.h
│   │   │   │   │   ├── dmoreg.h
│   │   │   │   │   ├── dmort.h
│   │   │   │   │   ├── makefile
│   │   │   │   │   ├── mediabuf.h
│   │   │   │   │   ├── mediaerr.h
│   │   │   │   │   └── sources
│   │   │   │   ├── uuid/
│   │   │   │   │   ├── dmoguids.c
│   │   │   │   │   ├── makefile
│   │   │   │   │   └── sources
│   │   │   │   └── dirs
│   │   │   ├── idl/
│   │   │   │   ├── amstream.idl
│   │   │   │   ├── ap.idl
│   │   │   │   ├── austream.idl
│   │   │   │   ├── axcore.idl
│   │   │   │   ├── axextend.idl
│   │   │   │   ├── bdaiface.idl
│   │   │   │   ├── bdatif.idl
│   │   │   │   ├── control.odl
│   │   │   │   ├── ddstream.idl
│   │   │   │   ├── devenum.idl
│   │   │   │   ├── dvdif.idl
│   │   │   │   ├── dyngraph.idl
│   │   │   │   ├── encdec.idl
│   │   │   │   ├── imagesync.idl
│   │   │   │   ├── ksuuids.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mixer.idl
│   │   │   │   ├── mmstream.idl
│   │   │   │   ├── mstvca.idl
│   │   │   │   ├── mstve.idl
│   │   │   │   ├── mstvgs.idl
│   │   │   │   ├── msvidctl.idl
│   │   │   │   ├── qedit.idl
│   │   │   │   ├── refclock.idl
│   │   │   │   ├── regbag.idl
│   │   │   │   ├── sbe.idl
│   │   │   │   ├── segment.idl
│   │   │   │   ├── sources
│   │   │   │   ├── strmif.idl
│   │   │   │   ├── tune.h
│   │   │   │   ├── tuner.idl
│   │   │   │   ├── tvratings.idl
│   │   │   │   ├── uuids.h
│   │   │   │   ├── vfwmsgs.mc
│   │   │   │   ├── videoacc.idl
│   │   │   │   └── vmrender.idl
│   │   │   ├── include/
│   │   │   │   ├── activecf.h
│   │   │   │   ├── activex.rcv
│   │   │   │   ├── activex.ver
│   │   │   │   ├── amaudio.h
│   │   │   │   ├── amparse.h
│   │   │   │   ├── amva.h
│   │   │   │   ├── amvideo.h
│   │   │   │   ├── amvpe.idl
│   │   │   │   ├── atsmedia.h
│   │   │   │   ├── audevcod.h
│   │   │   │   ├── aviriff.h
│   │   │   │   ├── bdamedia.h
│   │   │   │   ├── bdatypes.h
│   │   │   │   ├── comlite.h
│   │   │   │   ├── dv.h
│   │   │   │   ├── dvdevcod.h
│   │   │   │   ├── dvdmedia.h
│   │   │   │   ├── dxva.h
│   │   │   │   ├── edevdefs.h
│   │   │   │   ├── errors.h
│   │   │   │   ├── evcode.h
│   │   │   │   ├── il21dec.h
│   │   │   │   ├── iwstdec.h
│   │   │   │   ├── makefile
│   │   │   │   ├── mpconfig.h
│   │   │   │   ├── mpegtype.h
│   │   │   │   ├── sources
│   │   │   │   ├── tune.h
│   │   │   │   ├── vpconfig.h
│   │   │   │   ├── vpnotify.h
│   │   │   │   └── vptype.h
│   │   │   ├── proxy/
│   │   │   │   ├── dlldatax.c
│   │   │   │   ├── makefile
│   │   │   │   ├── makefile.inc
│   │   │   │   ├── sources
│   │   │   │   ├── streamps.def
│   │   │   │   └── strmifp.c
│   │   │   ├── uuid/
│   │   │   │   ├── amstrmid.c
│   │   │   │   ├── makefile
│   │   │   │   ├── sources
│   │   │   │   └── strmiids.c
│   │   │   ├── dirs
│   │   │   └── readme.txt
│   │   ├── idl/
│   │   │   ├── danim.idl
│   │   │   ├── danimid.h
│   │   │   ├── datime.idl
│   │   │   ├── datimeid.h
│   │   │   ├── makefile
│   │   │   ├── mmapi.idl
│   │   │   └── sources
│   │   ├── inc/
│   │   │   ├── daerror.h
│   │   │   ├── makefile
│   │   │   ├── makefile.inc
│   │   │   └── sources
│   │   ├── lib/
│   │   │   ├── guids.c
│   │   │   ├── makefile
│   │   │   └── sources
│   │   └── dirs
│   ├── media/
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   ├── mmcommon.h
│   │   ├── mmddk.h
│   │   ├── mmdet.h
│   │   ├── mmsystem.w
│   │   ├── msacm.w
│   │   ├── profile.key
│   │   ├── soundcfg.h
│   │   ├── sources
│   │   └── synth.h
│   ├── reality/
│   │   ├── d3drm.x
│   │   ├── d3drmdef.x
│   │   ├── d3drmobj.x
│   │   ├── d3drmvis.x
│   │   ├── d3drmwin.x
│   │   ├── makefile
│   │   ├── makefile.inc
│   │   └── sources
│   ├── wmdm/
│   │   ├── idl/
│   │   │   ├── makefile
│   │   │   ├── sources
│   │   │   ├── wmdm.c
│   │   │   ├── wmdm.h
│   │   │   ├── wmdm.idl
│   │   │   ├── wmscp.idl
│   │   │   └── wmsp.idl
│   │   └── dirs
│   ├── wmsdk/
│   │   ├── inc/
│   │   │   ├── asferr.h
│   │   │   ├── cleandrm.h
│   │   │   ├── des.h
│   │   │   ├── drmexternals.h
│   │   │   ├── drmexternals.idl
│   │   │   ├── icomponentauthenticate.idl
│   │   │   ├── key.c
│   │   │   ├── key.h
│   │   │   ├── mswmdm.h
│   │   │   ├── mswmdm_i.c
│   │   │   ├── nserror.h
│   │   │   ├── sac.h
│   │   │   ├── scclient.h
│   │   │   ├── scserver.h
│   │   │   ├── sha.h
│   │   │   ├── wmdm.c
│   │   │   ├── wmdm.h
│   │   │   ├── wmdm.idl
│   │   │   ├── wmdmlog.h
│   │   │   ├── wmdmlog_i.c
│   │   │   ├── wmsbuffer.h
│   │   │   ├── wmsbuffer.idl
│   │   │   ├── wmscp.idl
│   │   │   ├── wmsdk.h
│   │   │   ├── wmsdkidl.h
│   │   │   ├── wmsdkidl.idl
│   │   │   ├── wmsp.idl
│   │   │   └── wmsysprf.h
│   │   ├── lib/
│   │   │   ├── bignumsdk.lib
│   │   │   ├── cleandrm.lib
│   │   │   ├── mssachlp.lib
│   │   │   ├── randlib.lib
│   │   │   ├── rsa32sdk2.lib
│   │   │   └── wmvcore.lib
│   │   ├── makefile
│   │   └── sources
│   └── dirs
├── reality/
│   ├── bin/
│   │   ├── i386/
│   │   │   ├── ml611d.err
│   │   │   ├── ml611d.exe
│   │   │   └── perl.exe
│   │   └── ia64/
│   │       └── perl.exe
│   ├── misc/
│   │   ├── dpf.c
│   │   ├── dpf.h
│   │   ├── lists.h
│   │   ├── makefile
│   │   ├── memalloc.c
│   │   ├── memalloc.h
│   │   └── sources
│   ├── d3d.reg
│   └── dirs
├── resmgr/
│   └── krnmode/
│       ├── resmgr.def
│       └── sources
├── dirs
├── multimedia.mk
└── project.mk
```
