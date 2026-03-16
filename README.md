# LangChain Translator API

This is a high-performance translation API built with FastAPI, LangChain, and Groq (Llama 3.1). It leverages the speed of Groq's LPUs to provide near-instant translations.

## Features
* **Speed:** Near-instant translation using Llama 3.1 (or any other LLM).
* **Model Agnostic:** Easily switch between Groq, OpenAI, or Anthropic by changing the model provider.
* **Modular Architecture:** Built using LangChain Expression Language (LCEL) for easy scalability.
* **Ready for Production:** Integrated with FastAPI and LangServe.

##  Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/sidumandr/.git](https://github.com/sidumandr/SimpleLLMTranslator.git)
    cd SimpleLLMTranslator
    ```

2.  **Create a virtual environment & install dependencies:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    ```

3. **Configure environment variables:**
   Copy the example file and add your API key:
   ```bash
   cp .env.example .env
    ```
   Open .env and enter your provider's API Key:
    ```text
    # Default provider is Groq, but you can use any LLM by changing the model config in main.py
    GROQ_API_KEY=your_groq_api_key_here

    # Optional: If you want to use other providers
    # OPENAI_API_KEY=your_openai_api_key_here
    # ANTHROPIC_API_KEY=your_anthropic_api_key_here    

4.  **Run the application:**
    ```bash
    python main.py
    ```

##  Usage

Once the server is running, you can interact with the API using the following interfaces:

* **Interactive Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs) - Full API documentation with the ability to test endpoints.
* **LangServe Playground:** [http://localhost:8000/chain/playground](http://localhost:8000/chain/playground) - A built-in UI to test your translation chain directly in the browser.

### Example Request (via cURL)

You can also test the API from your terminal:

```bash
curl -X 'POST' \
  'http://localhost:8000/chain/invoke' \
  -H 'Content-Type: application/json' \
  -d '{
  "input": {
    "language": "German",
    "text": "Hello, how are you today?"
  }
}'

