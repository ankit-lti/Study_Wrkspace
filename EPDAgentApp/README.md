# EPD Agent Application

A simple, professional Python web application for displaying partner profile, materials, and instruction data from MongoDB.

## Features

- Single-page application with clean, professional UI
- Displays partner profile data with partner name header
- Displays materials section data with custom column ordering
- Shows package instruction data
- Shows delivery instruction data
- Handles empty database gracefully with "No data in DB" messages

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://localhost:5000
```

## MongoDB Connection

The application connects to MongoDB using the provided connection string. 
- Database: `partner_onboarding`
- Collections used:
  - `Profiles` - Partner profile data
  - `Materials` - Materials data
  - `Package Instruction` - Package instruction data
  - `Delivery Instruction` - Delivery instruction data

Make sure you have internet access and the MongoDB cluster is accessible.

## Project Structure

```
EPDAgentApp/
├── app.py              # Flask backend application
├── templates/
│   └── index.html      # Single-page UI
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## API Endpoints

- `GET /` - Main page
- `GET /api/partner-profile` - Get partner profile data from Profiles collection
- `GET /api/materials` - Get materials data from Materials collection
- `GET /api/package-instruction` - Get package instruction data from Package Instruction collection
- `GET /api/delivery-instruction` - Get delivery instruction data from Delivery Instruction collection

