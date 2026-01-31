├── PROJECT_STRUCTURE.md                  # Project structure documentation
├── backend/
│   ├── .env                               # Environment variables
│   ├── requirements.txt                     # Python dependencies
│   ├── test_neo4j_login.py                  # Neo4j login test script
│   ├── app/
│   │   ├── __init__.py                      # App package initialization
│   │   ├── config.py                        # Configuration settings
│   │   ├── main.py                          # Main application entry point (FastAPI)
│   │   ├── chat/
│   │   │   ├── chat_router.py               # Chat API router
│   │   │   └── prompts.py                   # Chat prompts
│   │   ├── graph/
│   │   │   ├── merge.py                     # Graph merge operations
│   │   │   ├── neo4j_manager.py             # Neo4j database manager
│   │   │   ├── normalizer.py                # Data normalizer
│   │   │   ├── query.py                     # Graph query functions
│   │   │   ├── schema.py                    # Graph schema definitions
│   │   │   └── writer.py                    # Graph writer
│   │   ├── llm/
│   │   │   ├── __init__.py                  # LLM package initialization
│   │   │   ├── answer.py                    # Answer generation
│   │   │   ├── cypher_guard.py              # Cypher query guard
│   │   │   ├── cypher.py                    # Cypher query generation
│   │   │   ├── llm_client.py                # LLM client
│   │   │   └── vision.py                    # Vision processing
│   │   ├── pnid/
│   │   │   ├── delete.py                    # PNID delete operations
│   │   │   ├── graph.py                     # PNID graph operations
│   │   │   ├── list.py                      # PNID list operations
│   │   │   ├── process.py                   # PNID processing
│   │   │   ├── registry.py                  # PNID registry
│   │   │   └── upload.py                    # PNID upload handling
│   │   ├── test/
│   │   │   ├── __init__.py                  # Test package initialization
│   │   │   ├── test_gemini_vision.py        # Gemini vision tests
│   │   │   ├── test_neo4j_create.py         # Neo4j creation tests
│   │   │   └── test_normalizer.py           # Normalizer tests
│   │   └── utils/
│   │       ├── csv_utils.py                 # CSV utilities
│   │       └── pdf_utils.py                 # PDF utilities
│   └── uploads/
│       └── pnid_registry.json               # PNID registry data
└── frontend/
    ├── .gitignore                           # Git ignore file
    ├── eslint.config.js                     # ESLint configuration
    ├── index.html                           # Main HTML file
    ├── package.json                         # NPM package configuration
    ├── README.md                            # Project README
    ├── vite.config.js                       # Vite configuration
    ├── public/                              # Public assets
    └── src/
        ├── App.css                          # Main app styles
        ├── App.jsx                          # Main React app component
        ├── index.css                        # Global styles
        ├── main.jsx                         # React entry point
        ├── assets/                          # Static assets
        ├── components/
        │   ├── KGChat.jsx                   # Knowledge graph chat component
        │   ├── PNIDGraph.jsx                # PNID graph component
        │   ├── PNIDList.jsx                 # PNID list component
        │   └── UploadPNID.jsx               # PNID upload component
        └── services/
            └── api.js                       # API service functions