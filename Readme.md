**Build & Run Guide**

This guide details how to containerize and execute the Chat Service, which supports the standard OpenAI API format (/v1/chat/completions) alongside a custom endpoint.

## **Prerequisites**

* **Docker Desktop** (or Docker Engine) must be installed and running.  
* You must be inside the project directory (where the Dockerfile and main.py are located).

## **1. Build the Docker Image**

The build command reads the Dockerfile, installs the Python dependencies, and creates an immutable image of your application.

Run the following command in your terminal:

```bash

docker build -t simple-chat-bot .

```

## **2. Run the Container**

Once the build is complete, use the following command to start the service.

*Note: This maps port 8000 on your machine to port 80 inside the container.*

```bash

docker run -p 8000:80 simple-chat-bot

```

*Optional: To run the container in the background (detached mode), add the `-d` flag:*

```bash

docker run \-d \-p 8000:80 simple-chat-bot

```

## **3. Verify the Service**

Once the container is running, the API is accessible via localhost.

### **Option A: Automatic Documentation (Swagger UI)**

Open your web browser and navigate to: *http://localhost:8000/docs*

This interface allows you to interactively test both the simple endpoint and the new `v1/chat/`completions endpoint directly from your browser.

### **Option B: Terminal Test (OpenAI Standard)**

To test the new industry-standard endpoint, you must send the request in the specific format (List of messages).

```bash

curl \-X POST "http://localhost:8000/v1/chat/completions" \\  
  \-H "Content-Type: application/json" \\  
  \-d '{  
    "model": "gpt-3.5-turbo",  
    "messages": \[  
      {"role": "user", "content": "Hello, are you there?"}  
    \]  
  }'

```

### **Option C: Terminal Test (Custom Simple Endpoint)**

If you kept the original endpoint, you can still test it with the simple payload:

```bash

curl \-X POST "http://localhost:8000/chat" \\  
  \-H "Content-Type: application/json" \\  
  \-d '{"message": "Hello"}'

```

## ---

**4. Integration with OpenAI Clients**

Because your API now follows the OpenAI standard, you can point standard tools (like LangChain, AutoGen, or frontend UIs) to your local container instead of the real OpenAI API.

**Configuration Example (Python/LangChain):**

Python

from openai import OpenAI

client \= OpenAI(  
    base\_url="http://localhost:8000/v1",  \# Point to your local container  
    api\_key="not-needed"                  \# Local APIs usually ignore this  
)

response \= client.chat.completions.create(  
    model="local-model",  
    messages=\[{"role": "user", "content": "Hello\!"}\]  
)

print(response.choices\[0\].message.content)

## ---

**Troubleshooting**

Port Already in Use  
If you see Bind for 0.0.0.0:8000 failed: port is already allocated, another application is using port 8000\. Map to a different port (e.g., 8001):

```bash

docker run \-p 8001:80 simple-chat-bot

```

*Access via: http://localhost:8001/docs*

* **Foreground:** Press Ctrl+C.  
* **Background (Detached):**  
  1. Run docker ps to find the Container ID.  
  2. Run docker stop \<CONTAINER\_ID\>.
