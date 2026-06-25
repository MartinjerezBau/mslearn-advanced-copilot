[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/MicrosoftDocs/mslearn-advanced-copilot)

# Apply advanced GitHub Copilot techniques
Discover new ways to leverage advanced GitHub Copilot techniques within a Python repository to implement an interactive HTML form and an Application Programming Interface (API) endpoint. 
Gain more practical experience by using this repository that contains a Python Web Application that hosts a Travel Weather API.

[![Powered by Awesome Copilot](https://img.shields.io/badge/Powered_by-Awesome_Copilot-blue?logo=githubcopilot)](https://aka.ms/awesome-github-copilot)

## Requirements

1. Enable your [GitHub Copilot service](https://github.com/github-copilot/signup)
1. Open [this repository with Codespaces](https://codespaces.new/MicrosoftDocs/mslearn-copilot-codespaces-python)

## Quick Start

Use these steps to run the API locally in a few minutes.

### 1. Prerequisites

Install the following tools:

1. Python 3.10+
1. pip

### 2. Clone the repository

```bash
git clone https://github.com/MicrosoftDocs/mslearn-advanced-copilot.git
cd mslearn-advanced-copilot
```

### 3. Create and activate a virtual environment

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the API

```bash
uvicorn main:app --reload
```

Once started, open:

1. http://127.0.0.1:8000/ (redirects to docs)
1. http://127.0.0.1:8000/docs (interactive Swagger UI)

### 6. Run tests

```bash
pytest -q
```

## API Endpoints

The project exposes these routes:

1. `GET /` - redirects to API docs
1. `GET /countries` - returns available countries
1. `GET /countries/{country}` - returns available cities for a country
1. `GET /countries/{country}/{city}/{month}` - returns weather data for that city and month

Example requests:

```bash
curl http://127.0.0.1:8000/countries
curl http://127.0.0.1:8000/countries/Spain
curl http://127.0.0.1:8000/countries/Spain/Seville/January
```

## Troubleshooting

1. If `uvicorn` is not found, activate your virtual environment and reinstall dependencies.
1. If a route fails with country/city/month values, verify supported values first using `/countries` and `/countries/{country}`.
1. If tests fail because dependencies are missing, rerun `pip install -r requirements.txt`.



# Legal Notices

Microsoft and any contributors grant you a license to the Microsoft documentation and other content
in this repository under the [Creative Commons Attribution 4.0 International Public License](https://creativecommons.org/licenses/by/4.0/legalcode),
see the [LICENSE](LICENSE) file, and grant you a license to any code in the repository under the [MIT License](https://opensource.org/licenses/MIT), see the
[LICENSE-CODE](LICENSE-CODE) file.

Microsoft, Windows, Microsoft Azure and/or other Microsoft products and services referenced in the documentation
may be either trademarks or registered trademarks of Microsoft in the United States and/or other countries.
The licenses for this project do not grant you rights to use any Microsoft names, logos, or trademarks.
Microsoft's general trademark guidelines can be found at http://go.microsoft.com/fwlink/?LinkID=254653.

Privacy information can be found at https://privacy.microsoft.com/en-us/

Microsoft and any contributors reserve all other rights, whether under their respective copyrights, patents,
or trademarks, whether by implication, estoppel or otherwise.
