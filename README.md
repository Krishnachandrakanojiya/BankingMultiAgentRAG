# Enhanced Banking Multi-Agent RAG System

## Project Overview

This project implements an intelligent banking multi-agent system using Microsoft Semantic Kernel concepts, Azure AI services, Azure SQL Database, ChromaDB-based retrieval, and document policy context for Retrieval-Augmented Generation.

The system coordinates six specialized banking agents in a sequential orchestration workflow:

1. Enhanced Data Gatherer
2. Enhanced Fraud Analyst
3. Enhanced Loan Analyst
4. Enhanced Support Specialist
5. Enhanced Risk Analyst
6. Enhanced Synthesis Coordinator

## Architecture

The system follows a Sequential Specialization pattern.

User Query  
→ Data Gatherer  
→ Fraud Analyst  
→ Loan Analyst  
→ Support Specialist  
→ Risk Analyst  
→ Synthesis Coordinator  
→ Enhanced Banking Report

## Core Features

- Six banking-focused agent classes
- Sequential orchestration through a central orchestrator
- Pydantic models with validation
- Customer and transaction data connector
- Policy document retrieval through ChromaDB-style semantic search
- Blob storage simulation for policy documents
- Agent activation tracking
- Performance monitoring
- Final executive banking report generation

## Commands

Run demo:

```bash
python main_starter.py --demo