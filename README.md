# Mini RAG

A minimal implementation of a Retrieval-Augmented Generation (RAG) system for question answering.

## Requirements

- Python 3.11 or later
- Miniconda
- OpenAI API Key

## Installation

### 1. Install Miniconda

Download and install Miniconda from the official website:

https://www.anaconda.com/download

### 2. Create a Conda Environment

Create a new environment using Python 3.11:

```bash
conda create -n mini-rag-app python=3.11
```

### 3. Activate the Environment

```bash
conda activate mini-rag-app
```

### 4. Install Dependencies

Navigate to the project directory:

```bash
cd /path/to/mini-rag-app
```

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

## Environment Variables Setup

Create a `.env` file from the example file:

```bash
cp .env.example .env
```

Open the `.env` file and configure your environment variables.

For example:

```env
OPENAI_API_KEY=your_openai_api_key
```

Replace `your_openai_api_key` with your actual OpenAI API key.

**Important:** Never share your API key or upload your `.env` file to GitHub.

## Run the FastAPI Server

Start the FastAPI application using Uvicorn:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

The server will be available at:

- Application: http://localhost:5000
- Swagger UI: http://localhost:5000/docs



## Project Overview

This project demonstrates a minimal RAG pipeline for question answering by combining document retrieval with a language model to generate context-aware responses.