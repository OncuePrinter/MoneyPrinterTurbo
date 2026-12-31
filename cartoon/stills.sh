# stills.sh epNN epfile scene:fr,...  -> sheet
cd ~/work; export OUT=$PWD/$1/out; F=$2; shift 2; rm -f $OUT/st_*; PCT=${PCT:-40} v/bin/python $F still "$@" 2>&1 | grep -E "Error|error|line [0-9]" | head; v/bin/python sheet.py $OUT/sheet.png $OUT/st_*
