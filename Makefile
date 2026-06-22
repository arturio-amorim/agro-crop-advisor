.PHONY: install recommend advise test clean

install:
	pip install -e .
	pip install -r requirements.txt

recommend:
	python scripts/recommend.py

advise:
	python scripts/advise.py

test:
	pytest -q

clean:
	rm -rf __pycache__ src/agroadvisor/__pycache__ .pytest_cache
