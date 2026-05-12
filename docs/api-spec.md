# API Specification

## Base URL
```
http://localhost:5000/api
```

## Authentication Endpoints

### POST /auth/login
Login a user

**Request:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "token": "jwt_token_here",
  "user_id": 1,
  "message": "Login successful"
}
```

## Prediction Endpoints

### POST /prediction/predict
Make an energy prediction

**Request:**
```json
{
  "temperature": 25,
  "humidity": 60,
  "previous_consumption": [100, 105, 98]
}
```

**Response:**
```json
{
  "prediction": 102.5,
  "model_used": "lstm",
  "confidence": 0.92
}
```

### GET /prediction/historical/:user_id
Get historical predictions

**Response:**
```json
{
  "predictions": [
    {
      "id": 1,
      "prediction": 102.5,
      "timestamp": "2024-01-15T10:30:00Z"
    }
  ]
}
```

## History Endpoints

### GET /history/:user_id
Get user's prediction history

**Response:**
```json
{
  "history": [
    {
      "id": 1,
      "prediction": 102.5,
      "actual": 103.2,
      "error": 0.7,
      "timestamp": "2024-01-15T10:30:00Z"
    }
  ]
}
```
