# sheet.sh PREFIX -> build/sheet_N.jpg, 12 stills each
cd "$(dirname "$0")/../build"; rm -f sheet_*.jpg; ls st/$1_*.png | split -l 20 - /tmp/shl_; n=0
for l in /tmp/shl_*; do sed "s#^#file '$PWD/#;s#\$#'#" $l > $l.txt; ffmpeg -v error -y -f concat -safe 0 -i $l.txt -vf "scale=480:-1,tile=4x5:padding=6" -frames:v 1 -update 1 sheet_$n.jpg; n=$((n+1)); rm $l $l.txt; done; ls sheet_*
