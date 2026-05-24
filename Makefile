PYTHON ?= python
UI_DIR := apps/mission-control

.PHONY: test demo ui-check

test:
	$(PYTHON) -m unittest discover -s tests -v

ui-check:
	node --check $(UI_DIR)/app.js

demo:
	$(PYTHON) services/api/app.py
