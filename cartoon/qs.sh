# qs.sh epNN dir out : contact sheet of quick stills
cd ~/work/$1/out/$2; L=; for s in $(python3 -c "import json;print(*[x[0] for x in json.load(open('../voice.json'))])"); do [ -d $s ] && L="$L $(ls $s/*.png)"; done; montage $L -tile ${4:-8}x -geometry 230x+3+3 $3
