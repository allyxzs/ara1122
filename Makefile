.PHONY: build test demo grafico serve assets check clean
build:
	PYTHONDONTWRITEBYTECODE=1 python3 -B -c "import sys; sys.path.insert(0, 'src'); import anxiety_journal.core, anxiety_journal.cli, anxiety_journal.server, anxiety_journal.web; print('build ok')"
test:
	PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest discover -s tests -v
demo:
	./bin/ara1122 demo
grafico:
	./bin/ara1122 grafico assets/grafico.svg
serve:
	./bin/ara1122 serve
assets:
	python3 tools/make_assets.py
check: build test
	./bin/ara1122 grafico /tmp/ara1122-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1122-grafico-check.svg
	./bin/ara1122 demo > /dev/null
	./bin/ara1122 journal exemplo/diario.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
