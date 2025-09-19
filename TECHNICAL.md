# Technical Documentation

## Architecture

- **Backend:** FastAPI, LangChain, ChromaDB, Hugging Face model
- **Frontend:** Vue.js
- **Vector Store:** ChromaDB (containerized)
- **Auth:** Basic HTTP Auth

## Extending

- Change model in `rag.py`
- Add new endpoints in `main.py`
- Update UI in `src/App.vue`

## Development

- Backend: `cd backend && uvicorn app.main:app --reload`
- Frontend: `cd frontend && npm run serve`
