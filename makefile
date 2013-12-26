all:
	python2 add.py
	git diff *.md | head