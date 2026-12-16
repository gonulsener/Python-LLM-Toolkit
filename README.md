# Python LLM Toolkit

## Project Overview

A reusable Python toolkit designed to simplify communication with large language models through the OpenAI API.

## Features

- OpenAI API integration
- Reusable Python function
- Secure API key handling
- HTTP error handling
- Customizable prompts and model selection
- Automated text and content generation

## Technologies Used

- Python
- OpenAI API
- Requests
- JSON
- Jupyter Notebook
- Environment Variables

## Installation

Install the required Python package:

```bash
pip install requests
```

## Usage

```python
import os
from getpass import getpass
from llm_toolkit import get_llm_response

os.environ["OPENAI_API_KEY"] = getpass()

print(get_llm_response("Explain artificial intelligence."))
```

## Testing

The project was manually tested using multiple prompts, including product descriptions and general knowledge questions. Notebook execution and module importing were also verified.

## Security

API keys are stored in environment variables rather than directly in the source code.

## Future Improvements

- Automated testing with Pytest
- Conversation history
- Custom system instructions
- Business workflow automation

## Author

Gonul Sener
