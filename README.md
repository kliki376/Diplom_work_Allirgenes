# 🍽️ Food Delivery Personalization System

AI-powered personalized food recommendation system with automatic allergen detection and semantic search.

## 🎯 Features

- **AI-Powered Allergen Detection**: Automatic extraction of allergens from dish descriptions using OpenAI GPT-4o-mini
- **Semantic Search**: Natural language search for dishes using vector embeddings
- **Personalized Recommendations**: Smart recommendations based on user preferences, dietary restrictions, and allergies
- **Multi-Vendor Platform**: Support for multiple restaurants with approval workflow
- **n8n Automation**: Visual workflow automation for dish processing and notifications
- **Safe Filtering**: 100% accurate allergen filtering to ensure user safety

## 🛠️ Tech Stack

### Backend
- **FastAPI** - High-performance async REST API
- **PostgreSQL** - Main database with pgvector extension
- **Redis** - Caching and session management
- **SQLAlchemy** - ORM with Alembic migrations
- **OpenAI API** - GPT-4o-mini for parsing, text-embedding-3-small for vectors

### Frontend
- **React 18** - UI framework
- **TypeScript** - Type safety
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **shadcn/ui** - Component library

### DevOps
- **Docker Compose** - Container orchestration
- **n8n** - Workflow automation platform

## 📋 Prerequisites

- Docker Desktop with WSL2 (Windows) or Docker Engine (Linux/Mac)
- Python 3.12+
- Node.js 18+
- OpenAI API key

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone <repository-url>
cd Diplom_work
```

### 2. Configure environment variables

```bash
cp .env.example .env
# Edit .env and add your OpenAI API key and other credentials
```

### 3. Start all services

```bash
docker-compose up -d
```

This will start:
- PostgreSQL with pgvector (port 5432)
- Redis (port 6379)
- n8n (port 5678)
- Backend API (port 8000)
- Frontend (port 5173)

### 4. Access the applications

- **Frontend**: http://localhost:5173
- **Backend API Docs**: http://localhost:8000/docs
- **n8n Workflows**: http://localhost:5678 (admin/password from .env)

### 5. Initialize database

```bash
docker-compose exec backend python scripts/seed_data.py
```

## 📁 Project Structure

```
Diplom_work/
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── models/         # SQLAlchemy models
│   │   ├── routers/        # API endpoints
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # Business logic
│   │   ├── config.py       # Configuration
│   │   ├── database.py     # Database connection
│   │   └── main.py         # FastAPI app
│   ├── alembic/            # Database migrations
│   ├── scripts/            # Utility scripts
│   ├── tests/              # Unit tests
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/               # React application
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── pages/         # Page components
│   │   ├── services/      # API client
│   │   └── App.tsx
│   ├── Dockerfile
│   └── package.json
├── database/              # Database initialization
│   └── init.sql
├── n8n/                   # n8n workflows
│   └── workflows/
├── docs/                  # Documentation
├── demo/                  # Demo materials
├── docker-compose.yml
├── .env.example
└── README.md
```

## 🔧 Development

### Backend Development

```bash
# Install dependencies
cd backend
pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Run development server
uvicorn app.main:app --reload
```

### Frontend Development

```bash
# Install dependencies
cd frontend
npm install

# Run development server
npm run dev
```

### Run Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📚 API Documentation

Interactive API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Key Endpoints

- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/restaurants` - List restaurants
- `GET /api/dishes` - List dishes with filters
- `GET /api/dishes/search` - Semantic search
- `GET /api/recommendations` - Personalized recommendations
- `GET /api/users/profile` - User profile

## 🤖 n8n Workflows

### Workflow 1: AI Dish Processing
Automatically processes new dishes:
1. Webhook trigger when vendor adds dish
2. OpenAI parses ingredients and allergens
3. Generate vector embedding
4. Update database
5. Notify backend

### Workflow 2: Weekly Recommendations (Optional)
Sends personalized email recommendations weekly.

## 🧪 Testing

The system includes comprehensive tests for:
- Allergen filtering (critical - 100% accuracy required)
- AI parsing functionality
- Recommendation engine
- Authentication

## 📊 Database Schema

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for detailed schema.

Key tables:
- `users` - User accounts
- `user_profile` - Preferences and allergies
- `restaurants` - Restaurant partners
- `dishes` - Menu items with embeddings
- `allergens` - 14 EU standard allergens
- `orders` - Order history

## 🎬 Demo Scenarios

See [demo/DEMO_SCENARIOS.md](demo/DEMO_SCENARIOS.md) for full demo guide.

1. **User Registration**: Sign up with allergen selection
2. **AI Parsing**: Add new dish and watch automatic processing
3. **Semantic Search**: "light dinner options"
4. **Recommendations**: View personalized suggestions with explanations

## 🔐 Security

- JWT-based authentication
- Password hashing with bcrypt
- CORS protection
- Environment variable configuration
- SQL injection prevention via ORM

## 📈 Performance

- API response time: <200ms (without AI)
- AI parsing time: <3 seconds per dish
- Semantic search: <100ms
- Support for 100+ restaurants, 1000+ dishes

## 🤝 Contributing

This is a demo project for a job application.

## 📝 License

This project is for educational and demonstration purposes.

## 👤 Author

Created as part of a technical assessment for IT specialist position.

## 🔗 Additional Resources

- [Detailed Project Plan](PLAN.md)
- [TODO List](TODO.md)
- [Architecture Documentation](docs/ARCHITECTURE.md)
- [n8n Workflows Guide](docs/N8N_WORKFLOWS.md)

---

**Status**: 🟢 In Active Development  
**Last Updated**: January 29, 2026
