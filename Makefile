
shell:
	uv run ipython

run:
	uv run main.py

ingest:
	uv run ingestion/ingest.py