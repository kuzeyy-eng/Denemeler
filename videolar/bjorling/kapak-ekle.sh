#!/bin/bash
# Kapağı videonun ilk 3,2 saniyesine koyar, 0,6 saniyede ilk sahneye geçer (anlatım 4. saniyede başlar).
# Önce: node uret.js parca 0 4 ... Sonra bu betik, en son: node uret.js birlestir 4
set -e; cd "$(dirname "$0")"; T=${GECICI:-gecici}
sed "s#deviceScaleFactor:2/3#deviceScaleFactor:1#; s#__dirname+'/kapak.png'#'$T/kapak-buyuk.png'#; s#__dirname#'$PWD'#g" kapak.js > "$T/kapak-buyuk.js"; node "$T/kapak-buyuk.js"
[ -f "$T/p0-kapaksiz.mp4" ] || cp "$T/p0.mp4" "$T/p0-kapaksiz.mp4"
ffmpeg -y -v error -i "$T/p0-kapaksiz.mp4" -framerate 24 -loop 1 -t 4 -i "$T/kapak-buyuk.png" -filter_complex "[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p,fade=t=out:st=3.2:d=0.6:alpha=1[k];[0:v][k]overlay=eof_action=pass,format=yuv420p" -c:v libx264 -crf 17 -preset veryfast -tune animation -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$T/p0.mp4"
