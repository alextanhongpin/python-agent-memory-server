main:
	uv run main.py

server:
	open http://localhost:8000/docs
	# Start the API server in development mode (runs on port 8000)
	cd module && uv run agent-memory api --no-worker
