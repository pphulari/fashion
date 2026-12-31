# Fashion Image Analysis

A Flask web application that accepts an uploaded fashion image and analyzes it with Azure OpenAI. The application identifies the item type, brand, colors, pattern, material, features, size, tags, and generates marketing-oriented descriptions.

## Features

- Browser-based image upload with drag-and-drop support
- Image preview before submission
- PNG, JPG, JPEG, and GIF upload support
- Image conversion and base64 encoding
- Fashion analysis through an Azure OpenAI GPT-4 vision deployment
- Analysis results and the submitted image displayed in a web page
- Automated deployment to Azure App Service through GitHub Actions

## Technology Stack

- Python 3
- Flask
- Pillow
- Azure OpenAI
- OpenAI Python SDK
- Bootstrap
- GitHub Actions
- Azure App Service

## Project Structure

```text
.
|-- app.py                 # Main Flask application
|-- requirements.txt       # Python dependencies
|-- fash/
|   |-- SetAppVars.py      # Azure OpenAI endpoint, deployment, and API version
|   |-- fash_fun.py        # Fashion analysis helpers
|   |-- fash_fun2.py       # Fashion analysis helpers
|   `-- fash_fun3.py       # Azure OpenAI vision request implementation
|-- templates/
|   |-- index.html         # Upload interface
|   `-- results.html       # Analysis result page
|-- static/
|   |-- bootstrap/         # Bootstrap assets
|   `-- images/            # Application images
`-- fashion/
    `-- .github/workflows/main_fashon.yml
                         # Azure App Service deployment workflow
```

The repository contains an additional `fashion/` copy of the application. The workflow is currently located inside this copy, so deploy from the `fashion/` directory if that directory is the Azure deployment package.

## Prerequisites

- Python 3.12 recommended
- An Azure OpenAI resource
- A deployed GPT-4 vision-capable model
- Azure OpenAI API credentials

## Configuration

Set your Azure OpenAI API key as an environment variable:

### Windows PowerShell

```powershell
$env:OPENAI_API_KEY = "your-azure-openai-api-key"
```

### macOS or Linux

```bash
export OPENAI_API_KEY="your-azure-openai-api-key"
```

Azure OpenAI connection settings are maintained in `fash/SetAppVars.py`:

```python
endpoint = "your-azure-openai-endpoint"
deployment = "your-model-deployment-name"
api_version = "your-api-version"
```

Do not commit real API keys or credentials to source control.

## Local Installation

Create and activate a virtual environment.

### Windows

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install Pillow
```

`Pillow` is required by `app.py` for image processing, but is not currently listed in the root `requirements.txt`. The nested `fashion/requirements.txt` includes it.

## Run Locally

Start the Flask development server:

```bash
python app.py
```

Open `http://127.0.0.1:5000` in a browser.

For a host-accessible local server, use:

```bash
python -m flask --app app run --host=0.0.0.0 --port=5000
```

## Usage

1. Open the application in a browser.
2. Choose or drag an image into the upload area.
3. Confirm the image preview.
4. Submit the image.
5. Review the generated fashion analysis and a summary of the uploaded item.

Supported image types are PNG, JPG, JPEG, and GIF. Uploaded images are converted to JPEG before analysis.

## Azure Deployment

The GitHub Actions workflow in `fashion/.github/workflows/main_fashon.yml` builds the Python application and deploys it to the Azure Web App named `fashon`.

The workflow expects Azure deployment credentials through GitHub Actions secrets and OIDC authentication. Configure the Azure OpenAI key in the Azure App Service environment settings as `OPENAI_API_KEY`.

Deployment is triggered by:

- Pushes to the `main` branch
- Manual workflow dispatch from GitHub Actions

## API and Routes

| Route | Methods | Description |
|---|---|---|
| `/` | `GET` | Displays the image upload page |
| `/upload` | `GET`, `POST` | Accepts an image and returns the analysis results |

The upload endpoint expects a multipart form field named `image`.
