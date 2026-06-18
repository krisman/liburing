MDS := $(wildcard *.md)
PAGES := $(patsubst %.md,%,$(MDS))
VPATH = $(root)/man

mandir ?= $(prefix)/share/man

all: $(PAGES) gen_aliases

%: %.md
	sed -E '/\.\\/d' $<| pandoc --standalone --to man --lua-filter=filters/bold-block.lua -o $@
	man -l $@ > gen/$@.out

gen_aliases:
	while IFS=$$'\t' read -r link tgt  ; do ln -f -s $$tgt $$link; done < ALIASES

clean:
	-rm  -f *.1 *.2 *.1 *.3 *.4 *.5 *.6 *.7 *.8  *.tmp

%.md: man/%
	filters/preserve-comments.py < $< > /$@
	sed -E '/.BI/ s/"//g' $< | sed -E 's/^.BI(.*)/\1/' > $@.tmp
	pandoc -p --wrap=preserve --standalone $@.tmp -f man -t markdown+hard_line_breaks >> $@ < $@.tmp

gene: $(MDS)


