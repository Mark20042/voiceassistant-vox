import requests
import json
import os
import PyPDF2
import docx
import pandas as pd

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:3b" # You can change this to 'mistral' or 'gemma' etc.

def ask_llama(prompt, context=""):
    """
    Sends a prompt to the local Ollama instance.
    Includes context (like file content) if provided.
    """
    try:
        full_prompt = prompt
        if context:
            full_prompt = f"Context:\n{context}\n\nQuestion: {prompt}"

        payload = {
            "model": MODEL_NAME,
            "prompt": full_prompt,
            "stream": False 
        }
        
        response = requests.post(OLLAMA_API_URL, json=payload)
        response.raise_for_status()
        
        result = response.json()
        return result.get("response", "I didn't get a response from Llama.")
        
    except requests.exceptions.ConnectionError:
        return "I cannot connect to Ollama. Make sure it is running."
    except Exception as e:
        print(f"Llama error: {e}")
        return "Result generation failed."

def read_document(file_path):
    """
    Reads text from PDF, DOCX, XLSX, or CSV.
    """
    if not os.path.exists(file_path):
        return None, "File not found."

    ext = os.path.splitext(file_path)[1].lower()
    text = ""

    try:
        if ext == '.pdf':
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text() + "\n"
                    
        elif ext == '.docx':
            doc = docx.Document(file_path)
            for para in doc.paragraphs:
                text += para.text + "\n"
                
        elif ext == '.xlsx' or ext == '.xls':
            df = pd.read_excel(file_path)
            text = df.to_string()
            
        elif ext == '.csv':
            df = pd.read_csv(file_path)
            text = df.to_string()
            
        elif ext == '.txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()

        else:
            return None, "Unsupported file format."

        return text.strip(), f"Read {len(text)} characters from {os.path.basename(file_path)}"

    except Exception as e:
        return None, f"Error reading file: {str(e)}"
