# EduAI Principal Dashboard

A FastAPI-based dashboard for school principals with Docker containerization.

## Features

- Student management
- Staff management
- Academic progress tracking
- AI-powered insights
- Responsive design with Tailwind CSS

## Quick Start

### Using Docker Compose

```bash
# Build and run
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

eduai-dashboard/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   └── templates/
│       └── index.html
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md