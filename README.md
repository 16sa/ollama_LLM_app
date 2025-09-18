=============Setup Local LLMs with Ollama==========

Step 1: Install python3

For windows machine you can install Python from the Microsoft Store, which automatically manages the PATH environment variable.

Step 2: Install Ollama

Ollama is a service that runs in the background and makes large language models available via an API.

For Windows: Download the installer from the official Ollama website and run it. The installer will set up Ollama and
configure it to start automatically when you boot your machine.
you have to add the Ollama installation directory to your system's PATH environment variable.
C:\Users\<YOUR_USERNAME>\AppData\Local\Programs\Ollama\ This will allow you to run the ollama command from any terminal.

After installation, you should verify that the Ollama service is running. You can do this by opening a new terminal and running the command ollama serve.
The Windows installer is designed to run Ollama as an always-on background service, so you typically don't need to use ollama serve at all but in case 
you want to try the command to make sure it is running, you have to stop all ollama running processes from task manager.

Step 3: Create the Project Structure

Create a project directory for your project and a Python file to hold your code. You will also need a virtual environment to manage dependencies.
Install the necessary libraries, such as Flask for the web server and requests to make API calls to Ollama. In new Terminal Run:

*********************

mkdir ollama_LLM_app
cd ollama_LLM_app
python3.13 -m venv venv
source venv/Scripts/activate
pip install Flask requests

**************************

Step 4: Write the Python Application

Create a file named app.py and add the following code. This script sets up a Flask server that listens for a user's prompt, sends it to the Ollama API, 
and displays the response.

By default, "stream": false delivers the full response at once. Set "stream": true to receive incrementally streamed data (word or phrase by phrase), 
emulating the gradual output of web chat interfaces.

Step 5: Download the Model

Before running your app.py and the python sript use a model like qwen:0.5b, you must download it to your local Ollama installation (local machine).
In new terminal run:

************
ollama run qwen:0.5b
ollama list
************

Step 6: Run the Application
Execute the Python script to start the web server:

*********
source venv/Scripts/activate
python app.py
********

The application will now be running on port 5000 of your server. You can access it in a web browser to interact with your AI chat application 
by navigating to http://<IP_ADDRESS>:5000, where <IP_ADDRESS> is the public IP address of your ollama-server. in our case it is localhost.



