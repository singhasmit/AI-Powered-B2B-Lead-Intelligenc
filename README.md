# Lead Generation & Personalized Outreach Pipeline

A comprehensive B2B lead generation system that automatically discovers potential customers, analyzes their websites, and generates personalized outreach messages using AI.

## 🚀 Features

- **Automated Lead Discovery**: Find companies based on industry, size, and location criteria
- **Website Intelligence**: Extract key insights from company websites automatically
- **AI-Powered Outreach**: Generate personalized messages using Google's Gemini AI
- **RESTful API**: Easy-to-use FastAPI endpoints for integration
- **Structured Output**: Clean JSON format for easy processing and storage

## 🏗️ Architecture

```
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── pipeline.py          # Core lead generation pipeline
│   ├── schema.py            # Pydantic models for request/response
│   ├── leadgen/
│   │   └── pdl_client.py    # People Data Labs API integration
│   ├── scraper/
│   │   └── website_scraper.py # Website content extraction
│   ├── llm/
│   │   └── message_generator.py # AI message generation
│   └── utils/
│       └── file_save.py     # File output utilities
├── output/                  # Generated leads storage
├── myenv/                   # Python virtual environment
└── requirements.txt         # Python dependencies
```

## 📋 Prerequisites

- Python 3.8+
- People Data Labs API key
- Google Gemini API key

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/shailesh-singh-ss/Leadgen_Massage.git
   cd Leadgen_Massage
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv myenv
   
   # On Windows
   myenv\Scripts\activate
   
   # On macOS/Linux
   source myenv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**
   
   Create a `.env` file in the root directory:
   ```env
   PDL_API_KEY=your_people_data_labs_api_key
    PDL_SEARCH_URL=https://api.peopledatalabs.com/v5/company/search
   GEMINI_API_KEY=your_google_gemini_api_key
   ```

## 🚀 Usage

### Starting the API Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### API Documentation

Once the server is running, visit:
- **Interactive API Docs**: `http://localhost:8000/docs`
- **ReDoc Documentation**: `http://localhost:8000/redoc`

### API Endpoints

#### Generate Leads
`POST /generate-leads`

**Request Body:**
```json
{
  "industry": "computer software",
  "employee_range": "10-200",
  "location": "New Delhi"
}
```

**Response:**
```json
[
  {
    "company_name": "TechCorp Solutions",
    "website": "https://techcorp.com",
    "size": "50-100 employees",
    "insights": [
      "Specializes in cloud-based enterprise solutions",
      "Recently launched AI-powered analytics platform",
      "Strong focus on cybersecurity services"
    ],
    "outreach_message": "Hi [Name],\n\nI noticed TechCorp's innovative approach to AI-powered analytics..."
  }
]
```

### Direct Pipeline Usage

```python
from app.pipeline import run_pipeline
from app.schema import LeadRequest

# Create request
request = LeadRequest(
    industry="computer software",
    employee_range="10-200",
    location="New Delhi"
)

# Generate leads
leads = run_pipeline(request)
print(leads)
```

## 🔧 Configuration

### People Data Labs API
- Sign up at [People Data Labs](https://www.peopledatalabs.com/)
- Obtain API key and add to `.env` file
- Used for company discovery and basic information

### Google Gemini AI
- Enable Gemini API in Google Cloud Console
- Create API key and add to `.env` file
- Used for generating personalized outreach messages

## 📊 Output

Generated leads are automatically saved to the `output/` directory as JSON files with timestamps for easy tracking and analysis.

Example output structure:
```json
[
  {
    "company_name": "TechCorp Solutions",
    "website": "https://techcorp.com",
    "size": "50-100 employees",
    "insights": [
      "Specializes in cloud-based enterprise solutions",
      "Recently launched AI-powered analytics platform",
      "Strong focus on cybersecurity services"
    ],
    "outreach_message": "Hi [Name],\n\nI noticed TechCorp's innovative approach to AI-powered analytics..."
  }
]
```


## 📝 Customization

### Adding New Data Sources
Extend the pipeline by adding new lead discovery sources in `app/leadgen/`

### Custom Message Templates
Modify the AI prompts in `app/llm/message_generator.py` to match your outreach style

### Website Analysis
Enhance website scraping logic in `app/scraper/website_scraper.py` for better insights extraction

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request



## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the API documentation at `/docs`
- Review the example usage in this README



---

**Note**: This tool is designed for legitimate B2B outreach purposes. Please ensure compliance with applicable data protection laws and email marketing regulations in your jurisdiction.
