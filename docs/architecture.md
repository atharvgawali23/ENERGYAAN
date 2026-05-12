# Architecture

## System Overview

EnerGyaan is an energy prediction and analytics platform built with a modern microservices-inspired architecture.

### Backend Architecture

#### Layers:
1. **Routes Layer** - RESTful API endpoints
2. **Services Layer** - Business logic (VERY IMPORTANT)
3. **Models Layer** - ML models (LSTM, XGBoost) and Database models
4. **Utils Layer** - Helper functions for preprocessing and validation
5. **Database Layer** - Data persistence

#### Components:
- **LSTM Model**: Deep learning model for time-series energy predictions
- **XGBoost Model**: Gradient boosting model for energy consumption analysis
- **Database**: SQLAlchemy ORM for data management

### Frontend Architecture

#### Structure:
- **Pages** - Full page components (Dashboard, History, Login)
- **Components** - Reusable UI components organized by type (forms, charts, common)
- **Services** - API communication layer
- **Hooks** - Custom React hooks for state management
- **Styles** - Tailwind CSS styling

## Technology Stack

### Backend:
- Flask - Web framework
- SQLAlchemy - ORM
- LSTM/XGBoost - ML models
- Python 3.x

### Frontend:
- React - UI framework
- Tailwind CSS - Styling
- Axios - HTTP client
- Node.js

## Key Design Principles

1. **Separation of Concerns** - Clear layer division between routes, services, and models
2. **Reusability** - Modular components and services for easy maintenance
3. **Scalability** - Service-oriented architecture allows independent scaling
4. **Type Safety** - Validation layer ensures data integrity
