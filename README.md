# Enhanced Banking Multi-Agent RAG System

## Project Overview

The Enhanced Banking Multi-Agent RAG System is an intelligent banking decision-support platform built using Microsoft Semantic Kernel concepts, Azure AI services, Azure SQL Database, Azure Blob Storage, ChromaDB vector search, and Retrieval-Augmented Generation (RAG).

The system coordinates multiple specialized banking agents to analyze customer profiles, detect fraud, assess loan eligibility, provide customer support recommendations, evaluate enterprise risk, and generate executive banking reports.

The solution demonstrates:

- Multi-agent orchestration
- Azure AI integration
- Retrieval-Augmented Generation (RAG)
- Banking decision workflows
- Structured outputs using Pydantic
- Azure SQL Database integration
- Azure Blob Storage integration
- ChromaDB vector search

---

## System Architecture

The system follows a Sequential Multi-Agent Orchestration pattern.

```text
Customer Query
      |
      v
Enhanced Data Gatherer
      |
      v
Enhanced Fraud Analyst
      |
      v
Enhanced Loan Analyst
      |
      v
Enhanced Support Specialist
      |
      v
Enhanced Risk Analyst
      |
      v
Enhanced Synthesis Coordinator
      |
      v
Enhanced Banking Report
```

The workflow begins by gathering customer and policy data, then passes information through fraud, loan, support, and risk analysis agents before the synthesis coordinator creates the final report.

---

## Multi-Agent Workflow

### 1. Enhanced Data Gatherer

Responsibilities:

- Retrieve customer profile data from Azure SQL Database
- Retrieve transaction records from Azure SQL Database
- Load policy documents from Azure Blob Storage
- Index and query policy documents through ChromaDB
- Prepare context for downstream banking agents

### 2. Enhanced Fraud Analyst

Responsibilities:

- Detect suspicious transactions
- Identify high-value transactions
- Identify international transaction activity
- Calculate fraud risk score
- Recommend manual fraud review when necessary

### 3. Enhanced Loan Analyst

Responsibilities:

- Evaluate creditworthiness
- Analyze customer income and account balance
- Calculate debt-to-income ratio
- Recommend loan eligibility and approved amount

### 4. Enhanced Support Specialist

Responsibilities:

- Determine customer intent
- Assign support priority
- Recommend appropriate customer guidance
- Ask a follow-up question when the customer query is vague

### 5. Enhanced Risk Analyst

Responsibilities:

- Assess operational risk
- Assess compliance risk
- Review fraud and loan findings together
- Recommend mitigation strategies

### 6. Enhanced Synthesis Coordinator

Responsibilities:

- Combine outputs from all banking agents
- Generate executive summary
- Produce final banking recommendation
- Include activated agents and performance metrics

---

## Azure Services Used

### Azure AI Foundry

Used for:

- GPT-4.1 deployment
- text-embedding-3-small deployment

Purpose:

- Banking analysis
- Agent reasoning
- Embedding generation architecture for RAG workflows

### Azure SQL Database

Stores:

- Customer profiles
- Banking transactions

Used for:

- Customer retrieval
- Transaction retrieval
- Loan evaluation
- Fraud review
- Risk assessment workflows

### Azure Blob Storage

Stores banking policy documents such as:

- Loan policies
- Fraud policies
- Risk policies
- Customer support policies

Used for:

- Retrieval-Augmented Generation (RAG)
- Policy document ingestion
- Banking knowledge retrieval

### ChromaDB

Used as:

- Vector database
- Semantic search engine
- Persistent local vector store

Capabilities:

- Policy indexing
- Similarity search
- Policy retrieval for RAG context

---

## Project Structure

```text
BankingMultiAgentRAG/
|
├── app/
│   ├── agents/
│   │   ├── data_gatherer_agent.py
│   │   ├── fraud_analyst_agent.py
│   │   ├── loan_analyst_agent.py
│   │   ├── risk_analyst_agent.py
│   │   ├── support_specialist_agent.py
│   │   └── synthesis_coordinator_agent.py
│   │
│   ├── models/
│   │   └── banking_models.py
│   │
│   ├── services/
│   │   ├── azure_openai_service.py
│   │   ├── blob_service.py
│   │   ├── chroma_service.py
│   │   └── sql_service.py
│   │
│   ├── orchestration/
│   │   └── banking_orchestrator.py
│   │
│   ├── monitoring/
│   │   ├── agent_tracker.py
│   │   └── performance_monitor.py
│   │
│   └── utils/
│
├── data/
│   ├── chroma/
│   ├── policies/
│   └── sql/
│
├── screenshots/
├── tests/
│   ├── test_azure_services.py
│   ├── test_models.py
│   ├── test_orchestration.py
│   └── test_services.py
│
├── main_starter.py
├── README.md
├── REFLECTION.md
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## Installation Guide

### 1. Clone Repository

```bash
git clone <repository-url>
cd BankingMultiAgentRAG
```

### 2. Create Virtual Environment

Windows:

```bash
python -m venv .venv
```

Activate:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install SQL Driver

Install Microsoft ODBC Driver 18 for SQL Server.

This is required for Azure SQL Database connectivity through `pyodbc`.

Verify installation:

```bash
python -c "import pyodbc; print(pyodbc.drivers())"
```

Expected driver list should include:

```text
ODBC Driver 18 for SQL Server
```

---

## Environment Configuration

Create a `.env` file in the project root.

Example:

```env
AZURE_TEXTGENERATOR_DEPLOYMENT_ENDPOINT=
AZURE_TEXTGENERATOR_DEPLOYMENT_KEY=
AZURE_TEXTGENERATOR_DEPLOYMENT_NAME=gpt-4.1

AZURE_TEXTEMBEDDING_DEPLOYMENT_ENDPOINT=
AZURE_TEXTEMBEDDING_DEPLOYMENT_KEY=
AZURE_TEXTEMBEDDING_DEPLOYMENT_NAME=text-embedding-3-small

AZURE_OPENAI_API_VERSION=2024-10-21

AZURE_SQL_CONNECTION_STRING=

BLOB_CONNECTION_STRING=
BLOB_CONTAINER_NAME=banking-policies

CHROMA_PERSIST_DIR=data/chroma
```

Do not submit the real `.env` file with secrets. Submit `.env.example` instead.

---

## Azure SQL Database Setup

The database includes two main tables:

### customer_profiles

Stores:

- customer_id
- customer_name
- annual_income
- credit_score
- account_balance
- account_type
- employment_status
- existing_loans
- risk_category

### transactions

Stores:

- transaction_id
- customer_id
- transaction_date
- amount
- merchant_name
- merchant_category
- location
- status
- transaction_type
- is_international

SQL scripts are stored in:

```text
data/sql/
```

---

## Azure Blob Storage Setup

Create a Blob Storage container named:

```text
banking-policies
```

Upload policy documents such as:

```text
fraud_policy.txt
loan_policy.txt
risk_policy.txt
support_policy.txt
```

These documents are loaded by `BlobStorageConnector` and indexed into ChromaDB for policy retrieval.

---

## Running the Application

### Run Demo

```bash
python main_starter.py --demo
```

### Run Test Scenarios

```bash
python main_starter.py --test
```

### Run Complete Banking Workflow

```bash
python main_starter.py --all
```

The application generates:

- Data summary
- Fraud assessment
- Loan assessment
- Support recommendation
- Risk assessment
- Executive summary
- Final recommendation
- Activated agents
- Performance metrics

---

## Running Tests

Execute:

```bash
python -m pytest tests -v
```

Expected result:

```text
8 passed
```

The test suite validates:

- Azure SQL connector behavior
- Azure Blob connector behavior
- ChromaDB indexing and search
- Pydantic model validation
- Multi-agent orchestration
- Service-level functionality

---

## Sample System Output

Example output from the banking workflow:

```text
Customer ID: CUST1001
Fraud Risk Score: 0.65
Loan Eligibility: Eligible
Overall Risk: Medium
Final Recommendation: Proceed with caution. Complete manual fraud review before final loan or account action.
```

The report also includes activated agents:

```text
Enhanced_Data_Gatherer
Enhanced_Fraud_Analyst
Enhanced_Loan_Analyst
Enhanced_Support_Specialist
Enhanced_Risk_Analyst
Enhanced_Synthesis_Coordinator
```

---

## Screenshots Included

The project includes screenshots demonstrating:

### Azure AI Foundry

- Azure Foundry creation
- GPT-4.1 deployment
- text-embedding-3-small deployment

### Azure SQL Database

- SQL Database deployment
- transactions table creation
- transactions data insertion
- transactions query results
- customer_profiles table creation
- customer_profiles data insertion
- customer_profiles query results

### Azure Blob Storage

- Storage account deployment
- `banking-policies` container
- Uploaded banking policy documents

### Application and Testing

- Banking models working
- Live Azure SQL app connection
- ChromaDB indexing output
- `main_starter.py --all` output
- Pytest result showing 8 passed

---

## Troubleshooting Guide

### Azure SQL Login Errors

Check:

- ODBC Driver 18 for SQL Server is installed
- SQL authentication is enabled
- Microsoft Entra-only authentication is disabled if using username/password login
- Correct SQL administrator username is used
- Correct SQL password is used
- Firewall rules allow local machine access

### Azure SQL Driver Error

If this error appears:

```text
Data source name not found and no default driver specified
```

Install ODBC Driver 18 for SQL Server and verify with:

```bash
python -c "import pyodbc; print(pyodbc.drivers())"
```

### Blob Storage Connection Issues

Verify:

```env
BLOB_CONNECTION_STRING
BLOB_CONTAINER_NAME
```

Also confirm that the policy files are uploaded to the correct container.

### ChromaDB Issues

If indexing behaves unexpectedly, delete the local ChromaDB persistence folder:

```text
data/chroma/
```

Then rerun:

```bash
python main_starter.py --all
```

### Azure OpenAI or Foundry Issues

Verify:

- Endpoint URL
- API key
- Deployment name
- API version
- Whether the code is using the Azure OpenAI endpoint rather than the Foundry project endpoint

---

## Security Considerations

The system follows basic security practices:

- Secrets are stored in `.env`
- `.env` should not be committed
- `.env.example` documents required variables without secrets
- Azure credentials are not hardcoded in source code
- Database credentials are externalized
- Service classes isolate cloud integration logic
- Customer-facing responses avoid exposing stack traces
- Banking decisions include rationales

Recommended production improvements:

- PII masking in console logs
- Input validation for customer queries
- Audit logging for every banking decision
- Rate limiting for query requests
- Encryption and access control for local vector data
- Secure secret management through Azure Key Vault

---

## Performance Notes

Observed test execution:

```text
8 passed
```

The end-to-end banking workflow includes:

- Azure SQL retrieval
- Blob policy loading
- ChromaDB indexing
- Agent orchestration
- Final report generation

The Data Gatherer usually takes the most processing time because it performs data retrieval and policy indexing.

Future performance improvements:

1. Move ChromaDB indexing to startup
2. Cache frequently used policy documents
3. Cache customer profiles when appropriate
4. Use hybrid parallel orchestration for independent agents
5. Add query-level performance benchmarks

---

## Future Improvements

1. Add PDF policy ingestion
2. Add confidence-weighted agent consensus
3. Add real-time anomaly detection
4. Add multi-customer batch processing
5. Add asynchronous parallel execution for independent agents
6. Add audit logging
7. Add prompt injection protection
8. Add PII masking in logs
9. Add policy auto-reindexing
10. Add Azure Key Vault integration for secrets

---

## Test Results Summary

The successful test suite validates the critical system paths:

```text
8 passed
```

Validated areas include:

- Azure SQL integration
- Azure Blob integration
- ChromaDB retrieval
- Multi-agent orchestration
- Pydantic model validation
- Banking report generation

---

## Author

Krishna Kanojiya

Enhanced Banking Multi-Agent RAG System

Microsoft Agentic AI Learning Program
