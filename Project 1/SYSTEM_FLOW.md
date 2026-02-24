# ClaimWatch AI - System Flow Diagrams

## 1. Overall System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Dashboard   │  │   Predict    │  │  Analytics   │      │
│  │   (index)    │  │   (predict)  │  │ (analytics)  │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
└─────────┼──────────────────┼──────────────────┼─────────────┘
          │                  │                  │
          ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────┐
│                      FLASK REST API                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  GET /              POST /api/predict                │   │
│  │  GET /predict       POST /api/batch-predict          │   │
│  │  GET /analytics     GET  /api/analytics              │   │
│  │                     GET  /api/model-performance      │   │
│  │                     GET  /api/fraud-rings            │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────┬───────────────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────────────────────────────┐
│                    BUSINESS LOGIC LAYER                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Predictor   │  │  Explainer   │  │  Analytics   │      │
│  │   (ML Core)  │  │  (XAI Core)  │  │   (Patterns) │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
└─────────┼──────────────────┼──────────────────┼─────────────┘
          │                  │                  │
          ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────┐
│                      DATA LAYER                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   XGBoost    │  │   SQLite     │  │   NetworkX   │      │
│  │    Model     │  │   Database   │  │  Graph DB    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
```

## 2. Prediction Flow

```
User Input (Claim Data)
         │
         ▼
┌─────────────────────┐
│  Input Validation   │
│  - Check required   │
│  - Validate types   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Preprocessing      │
│  - Encode category  │
│  - Scale features   │
│  - Engineer feats   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  XGBoost Model      │
│  - Predict class    │
│  - Get probability  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Risk Scoring       │
│  - Calculate score  │
│  - Assign level     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Explainability     │
│  - Feature import   │
│  - Generate summary │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Database Storage   │
│  - Save prediction  │
│  - Log patterns     │
└──────────┬──────────┘
           │
           ▼
    JSON Response
    (to Frontend)
```

## 3. Model Training Pipeline

```
Start Training
      │
      ▼
┌─────────────────────┐
│  Generate Data      │
│  - 5000 samples     │
│  - Synthetic claims │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Feature Eng        │
│  - Ratios           │
│  - Frequencies      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Encode & Scale     │
│  - LabelEncoder     │
│  - StandardScaler   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Train/Test Split   │
│  - 80/20 split      │
│  - Stratified       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Train XGBoost      │
│  - 200 estimators   │
│  - Max depth 6      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Evaluate Model     │
│  - Accuracy         │
│  - Precision/Recall │
│  - F1, ROC-AUC      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Save Artifacts     │
│  - Model (.pkl)     │
│  - Scaler (.pkl)    │
│  - Encoders (.pkl)  │
└──────────┬──────────┘
           │
           ▼
    Training Complete
```

## 4. Fraud Ring Detection Flow

```
All Claims in Database
         │
         ▼
┌─────────────────────┐
│  Filter Fraudulent  │
│  - is_fraud = 1     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Build Graph        │
│  - Nodes: Claims    │
│  - Edges: Shared    │
│    attributes       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Add Relationships  │
│  - Same hospital    │
│  - Same location    │
│  - Same patterns    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Find Components    │
│  - Connected groups │
│  - Size >= 3 nodes  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Rank Rings         │
│  - By size          │
│  - By connections   │
└──────────┬──────────┘
           │
           ▼
    Return Top 10 Rings
```

## 5. Analytics Data Flow

```
User Requests Analytics
         │
         ▼
┌─────────────────────┐
│  Query Database     │
│  - All claims       │
│  - Fraud patterns   │
└──────────┬──────────┘
           │
           ├──────────────────┬──────────────────┬──────────────┐
           ▼                  ▼                  ▼              ▼
    ┌──────────┐      ┌──────────┐      ┌──────────┐   ┌──────────┐
    │Statistics│      │  Trends  │      │ Patterns │   │  Rings   │
    │  - Total │      │  - Daily │      │  - Loc   │   │  - Graph │
    │  - Fraud │      │  - Rate  │      │  - Hosp  │   │  - Detect│
    │  - Amount│      │          │      │  - Age   │   │          │
    └─────┬────┘      └─────┬────┘      └─────┬────┘   └─────┬────┘
          │                 │                  │              │
          └─────────────────┴──────────────────┴──────────────┘
                                    │
                                    ▼
                          ┌──────────────────┐
                          │  Aggregate Data  │
                          │  - Format JSON   │
                          └────────┬─────────┘
                                   │
                                   ▼
                            Return Analytics
```

## 6. Batch Processing Flow

```
User Uploads CSV
      │
      ▼
┌─────────────────────┐
│  Validate File      │
│  - Check format     │
│  - Verify columns   │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Parse CSV          │
│  - Read rows        │
│  - Convert types    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Batch Preprocess   │
│  - Vectorized ops   │
│  - Encode all       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Batch Predict      │
│  - Model.predict()  │
│  - All at once      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Calculate Metrics  │
│  - Risk scores      │
│  - Risk levels      │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Generate Summary   │
│  - Total count      │
│  - Fraud count      │
│  - Genuine count    │
└──────────┬──────────┘
           │
           ▼
    Return Results Array
```

## 7. Database Schema Relationships

```
┌─────────────────────────────────────┐
│            claims                    │
├─────────────────────────────────────┤
│ id (PK)                             │
│ claim_id (UNIQUE)                   │
│ customer_age                        │
│ claim_amount                        │
│ previous_claims                     │
│ policy_age                          │
│ accident_type                       │
│ location                            │
│ hospital_name                       │
│ is_fraud                            │
│ fraud_probability                   │
│ risk_score                          │
│ risk_level                          │
│ created_at                          │
└─────────────────────────────────────┘
              │
              │ (Used by Analytics)
              │
              ▼
┌─────────────────────────────────────┐
│        fraud_patterns                │
├─────────────────────────────────────┤
│ id (PK)                             │
│ pattern_type                        │
│ pattern_data (JSON)                 │
│ detected_at                         │
└─────────────────────────────────────┘
```

## 8. Frontend Component Interaction

```
┌──────────────────────────────────────────────────────┐
│                    base.html                          │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐     │
│  │  Navbar    │  │   Main     │  │   Footer   │     │
│  └────────────┘  └─────┬──────┘  └────────────┘     │
└────────────────────────┼───────────────────────────┘
                         │
         ┌───────────────┼───────────────┐
         │               │               │
         ▼               ▼               ▼
┌────────────┐  ┌────────────┐  ┌────────────┐
│ index.html │  │predict.html│  │analytics.  │
│            │  │            │  │   html     │
│ - Stats    │  │ - Form     │  │ - Charts   │
│ - Charts   │  │ - Results  │  │ - Rings    │
└─────┬──────┘  └─────┬──────┘  └─────┬──────┘
      │               │               │
      └───────────────┴───────────────┘
                      │
                      ▼
              ┌────────────┐
              │  main.js   │
              │  Chart.js  │
              │  style.css │
              └────────────┘
```

## 9. Request/Response Cycle

```
Browser
   │
   │ HTTP Request
   ▼
Flask App (app.py)
   │
   │ Route Handler
   ▼
Business Logic
   │
   ├─► Predictor.predict_single()
   │   └─► XGBoost Model
   │
   ├─► Explainer.explain()
   │   └─► Feature Importance
   │
   ├─► Database.save_claim()
   │   └─► SQLite
   │
   └─► Analytics.get_stats()
       └─► Query + Process
   │
   │ JSON Response
   ▼
Browser
   │
   │ Render UI
   ▼
User sees result
```

## 10. Deployment Architecture

```
┌─────────────────────────────────────────────┐
│              Load Balancer                   │
│              (Nginx/HAProxy)                 │
└──────────────────┬──────────────────────────┘
                   │
        ┌──────────┴──────────┐
        │                     │
        ▼                     ▼
┌───────────────┐     ┌───────────────┐
│  Flask App 1  │     │  Flask App 2  │
│  (Gunicorn)   │     │  (Gunicorn)   │
└───────┬───────┘     └───────┬───────┘
        │                     │
        └──────────┬──────────┘
                   │
                   ▼
        ┌──────────────────┐
        │   PostgreSQL     │
        │   (Production)   │
        └──────────────────┘
                   │
                   ▼
        ┌──────────────────┐
        │   Redis Cache    │
        │   (Optional)     │
        └──────────────────┘
```

## 11. Security Flow

```
User Request
     │
     ▼
┌─────────────┐
│ Input Valid │ ──► Reject if invalid
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ CORS Check  │ ──► Reject if unauthorized
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ SQL Params  │ ──► Prevent injection
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Process     │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ Sanitize    │ ──► Clean output
└──────┬──────┘
       │
       ▼
   Response
```

## Legend

```
│  ▼  ►  ◄  ▲  : Flow direction
┌─┐ └─┘      : Box borders
─────────     : Connections
```

---

These diagrams illustrate the complete system architecture and data flow of ClaimWatch AI.
