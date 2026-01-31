# PNID AI

A web application for processing and analyzing Piping and Instrumentation Diagrams (PNIDs) using AI and graph databases.

## Features

- Upload and process PNID documents (PDFs)
- Extract components and relationships using AI vision
- Store and query PNID data in a Neo4j graph database
- Interactive graph visualization
- AI-powered chat interface for querying PNID information
- RESTful API backend with FastAPI

## Tech Stack

- **Backend**: Python, FastAPI, Neo4j
- **Frontend**: React, Vite
- **AI**: Google Gemini Vision API
- **Database**: Neo4j Graph Database
- **Deployment**: Uvicorn (backend), Vite dev server (frontend)

## Project Structure

```
pnid-ai/
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── chat/           # Chat functionality
│   │   ├── graph/          # Graph database operations
│   │   ├── llm/            # AI/LLM integrations
│   │   ├── pnid/           # PNID processing
│   │   └── utils/          # Utility functions
│   └── uploads/            # Uploaded PNID files
├── frontend/                # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   └── services/       # API services
│   └── public/
└── PROJECT_STRUCTURE.md     # Project documentation
```

## Setup and Installation

### Prerequisites

- Python 3.8+
- Node.js 16+
- Neo4j database (local or cloud instance)
- Google Gemini API key

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   - Copy `.env.example` to `.env` and fill in your configuration
   - Required: Neo4j connection details, Gemini API key

5. Start the backend server:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

4. Open your browser to `http://localhost:5173`

## Usage

1. **Upload PNID**: Use the upload interface to submit PDF documents containing PNIDs
2. **Process Documents**: The AI extracts components, connections, and metadata
3. **Explore Graph**: Visualize the PNID as an interactive graph
4. **Query Information**: Use the chat interface to ask questions about the PNID
5. **API Access**: Use the REST API endpoints for programmatic access

## API Documentation

Once the backend is running, visit `http://localhost:8000/docs` for interactive API documentation.

## Development

### Running Tests

Backend tests:
```bash
cd backend
python -m pytest
```

### Code Quality

- Use black for Python code formatting
- Use ESLint for JavaScript/React code linting
- Run type checking with mypy for Python

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Google Gemini for AI vision capabilities
- Neo4j for graph database functionality
- FastAPI and React communities for excellent frameworks