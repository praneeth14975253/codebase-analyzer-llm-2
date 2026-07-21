#Codebase Analyzer using LLM

##Overview

This project analyzes a source code repository and generates a structured JSON report using a hybrid approach of local code parsing and LLM-based summarization.

The application:
- Clones a Git repository
- Scans project files
- Extracts classes and methods locally
- Selectively sends important files to the LLM
- Handles large files using chunking
- Produces machine-readable JSON output

##Tech Stack

- Python
- LangChain
- OpenAI
- Git
- Regex-based Java parsing

##Features

- Repository cloning
- Java method extraction
- Repository overview reporting
- Selective LLM summarization
- Token optimization
- JSON report generation

##Supported Files

The analyzer currently supports:
- Java source files (`.java`)
- `README.md`
- `pom.xml`
- `application.yml`
- `application.yaml`
- `application.properties`
- SQL files (`schema.sql`, `data.sql`)

##Architecture

```text
Repository
     ↓
Repository Cloning
     ↓
File Discovery
     ↓
Local Parsing
     ↓
Important File Selection
     ↓
LLM Summarization
     ↓
JSON Report Generation
```

##Project Structure

```text
main.py              -> Application entry point
git_utils.py         -> Repository cloning and file discovery
parser_utils.py      -> Method extraction and complexity calculation
llm_utils.py         -> LLM integration and chunking utilities
analyzer.py          -> Main orchestration logic
output/              -> Generated JSON output
```

##Setup

###Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate
```

###Install Dependencies

```bash
pip install -r requirements.txt
```

##Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key
```

---

##Running the Application

###Analyze a Remote Repository

```bash
python main.py --repo https://github.com/codejsha/spring-rest-sakila
```
##Output

The generated report is saved as:

```text
output/codebase_analysis.json
```

The report contains:

- Repository information
- Project overview
- Token handling information
- Repository statistics
- File-level analysis
- Method metadata
- LLM-generated summaries

---

##Token Optimization Strategy

To minimize LLM usage and improve scalability:

- All supported files are scanned locally.
- Java methods are extracted deterministically using regex.
- Only architecturally important files are sent to the LLM.
- Large files are split into smaller chunks before analysis.

Chunking strategy:

```python
RecursiveCharacterTextSplitter(
    chunk_size=4000,
    chunk_overlap=200
)
```

- `chunk_size=4000` → approximately 4000 characters per chunk
- `chunk_overlap=200` → preserves context between adjacent chunks

---
