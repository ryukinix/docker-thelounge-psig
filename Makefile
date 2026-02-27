# without extension! bolhadev -> bolhadev.log
LOG_FNAME ?= bolhadev

all: psig

preprocess:
	python3 preprocess.py $(LOG_FNAME).log

psig: preprocess
	docker run --rm -it -v `pwd`:/logs -w /logs johnpeel/pisg:latest /opt/pisg-0.73/pisg -co pisg.cfg -l $(LOG_FNAME).output.log
