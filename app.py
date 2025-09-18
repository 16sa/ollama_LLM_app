from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

# The hostname of the Ollama server and the port it is listening on
OLLAMA_SERVER = 'http://localhost:11434/v1/chat/completions'
MODEL = 'qwen:0.5b'

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        user_prompt = request.form['prompt']
        
        # Prepare the data to be sent to the Ollama API
        payload = {
            "model": MODEL,
            "messages": [
                {"role": "user", "content": user_prompt}
            ],
            "stream": False
        }
        
        # Make the API call
        try:
            response = requests.post(OLLAMA_SERVER, json=payload, timeout=30)
            response.raise_for_status()
            
            # Extract the AI's response
            data = response.json()
            ai_response = data['choices'][0]['message']['content']
        except requests.exceptions.RequestException as e:
            ai_response = f"Error: Could not connect to Ollama API. {e}"
    else:
        ai_response = "Enter a prompt to get a response from the Qwen model."

    # HTML template to display the form and response
    return render_template_string('''
        <h1>Ollama AI Chat</h1>
        <form method="post">
            <textarea name="prompt" rows="4" cols="50" placeholder="Enter your prompt here..."></textarea><br><br>
            <input type="submit" value="Submit">
        </form>
        <hr>
        <h2>AI Response:</h2>
        <p>{{ ai_response }}</p>
    ''', ai_response=ai_response)

if __name__ == '__main__':
    # Run the application on an available port (5000)
    app.run(host='0.0.0.0', port=5000)