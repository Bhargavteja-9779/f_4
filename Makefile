setup:
	bash scripts/setup_env.sh
data:
	python scripts/get_data_rprot.py
	PYTHONPATH=src python -m rprot.build_sets
test:
	PYTHONPATH=src python -m pytest -q tests
quick:
	python run_all.py --mode quick
full:
	python run_all.py --mode full
tables:
	python scripts/make_tables.py
figures:
	python scripts/make_figures.py
