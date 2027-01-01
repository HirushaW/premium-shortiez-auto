#!/bin/bash
# fetch.sh <folder> <not before, UTC> <film> : finished parts of the film
R=repos/HirushaW/premium-shortiez-auto; mkdir -p $1; N=0
ID=$(gh api $R/releases/tags/clay-work -q .id)
for p in 1 2 3 4 5 6 7 8; do gh api "$R/releases/$ID/assets?per_page=100&page=$p" -q '.[]|select(.updated_at>="'$2'" and (.name|startswith("'$3'-")))|[.id,.name]|@tsv' ; done > $1/list.txt
while read i n; do [ -f $1/$n.ok ] || echo "$i $n"; done < $1/list.txt | xargs -r -P6 -L1 sh -c 'gh api -H "Accept: application/octet-stream" '$R'/releases/assets/$0 > '$1'/$1 && tar xf '$1'/$1 -C '$1' && rm '$1'/$1 && touch '$1'/$1.ok'
echo parts $(ls $1/*.ok 2>/dev/null | wc -l) pictures $(ls $1 | grep -c f_)
