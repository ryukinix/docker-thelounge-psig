# without extension! bolhadev -> bolhadev.log
LOG_FNAME ?= bolhadev
USER = $(shell id -u):$(shell id -g)

all: psig

preprocess:
	python3 preprocess.py $(LOG_FNAME).log

psig: preprocess
	docker run --rm -t -v `pwd`:/logs -e TZ=America/Belem -w /logs johnpeel/pisg:latest /opt/pisg-0.73/pisg -co pisg.cfg -l $(LOG_FNAME).output.log

export-gfx:
	docker run --rm -t --user $(USER) -v `pwd`:/tmp -w /tmp johnpeel/pisg:latest cp -R /opt/pisg-0.73/gfx .

export-docs:
	docker run --rm -t --user $(USER) -v `pwd`:/tmp -w /tmp johnpeel/pisg:latest cp -R /opt/pisg-0.73/docs .
