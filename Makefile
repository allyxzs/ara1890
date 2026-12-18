.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1890 demo
grafico:
	./bin/ara1890 grafico assets/grafico.svg
serve:
	./bin/ara1890 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1890 grafico /tmp/ara1890-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1890-grafico-check.svg
	./bin/ara1890 demo > /dev/null
	./bin/ara1890 plan exemplo/festivals.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
