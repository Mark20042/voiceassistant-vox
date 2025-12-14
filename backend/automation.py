import os
import webbrowser
import requests
import re
import time
from datetime import datetime
import task_manager
import ai_service

# Global variable to hold file context
current_file_context = ""

def get_time():
    return "The current time is " + datetime.now().strftime("%I:%M %p")

def get_day():
    return "Today is " + datetime.now().strftime("%A")

def open_brave():
    # ... (Same as before)
    try:
        brave_paths = [
            "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
            "C:\\Program Files (x86)\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
            "brave"
        ]
        for path in brave_paths:
            try:
                os.startfile(path)
                return "Opening Brave browser"
            except:
                continue
        webbrowser.open_new('')
        return "Opening default browser"
    except:
        return "Error opening browser"

def open_website(site_name):
    # ... (Same mapping logic, kept brief for update)
    websites = {
        'google classroom': 'https://classroom.google.com',
        'facebook': 'https://facebook.com',
        'youtube': 'https://youtube.com',
        'google': 'https://google.com',
        'wikipedia': 'https://wikipedia.org'
    }
    if site_name in websites:
        webbrowser.open_new_tab(websites[site_name])
        return f"Opening {site_name}"
    else:
        webbrowser.open_new_tab(f"https://www.google.com/search?q={site_name}")
        return f"Searching for {site_name}"

def search_brave(query):
     # ... (Same)
    webbrowser.open_new_tab(f"https://www.google.com/search?q={query}")
    return f"Searching for {query}"

def auto_play_youtube_video(query):
    """Searches YouTube and auto-plays the first video result"""
    try:
        import urllib.parse
        # Use YouTube's search page and extract first video ID
        search_url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        response = requests.get(search_url, headers=headers, timeout=5)
        
        # Find video ID in the response
        import re
        video_ids = re.findall(r'"videoId":"([a-zA-Z0-9_-]{11})"', response.text)
        
        if video_ids:
            video_id = video_ids[0]
            webbrowser.open_new_tab(f"https://www.youtube.com/watch?v={video_id}&autoplay=1")
            return f"Playing video for {query}"
        else:
            webbrowser.open_new_tab(search_url)
            return f"Searching YouTube for {query}"
    except Exception as e:
        print(f"YouTube search error: {e}")
        webbrowser.open_new_tab(f"https://www.youtube.com/results?search_query={query}")
        return f"Searching YouTube for {query}"

def execute_command(command):
    global current_file_context
    if not command:
        return None
        
    command = command.lower()
    clean_command = command.replace('vox', '').strip()
    
    print(f"Executing: {clean_command}")

    # --- TASK MANAGEMENT ---
    if 'add task' in clean_command or 'add assignment' in clean_command:
        description = clean_command.replace('add task', '').replace('add assignment', '').strip()
        if description:
            return task_manager.add_task(description)
        else:
            return "What is the task description?"
            
    elif 'list tasks' in clean_command or 'my assignments' in clean_command:
        return task_manager.list_tasks()
        
    elif 'complete task' in clean_command or 'finish task' in clean_command:
        keyword = clean_command.replace('complete task', '').replace('finish task', '').strip()
        if keyword:
            return task_manager.complete_task(keyword)
        else:
            return "Which task did you complete?"

    # --- STANDARD AUTOMATION (check these first) ---
    elif 'time' in clean_command:
        return get_time()
    elif 'open' in clean_command and 'document' not in clean_command:
        return open_website(clean_command.replace('open', '').strip())
    elif 'wikipedia' in clean_command:
        query = clean_command.replace('wikipedia', '').replace('search', '').strip()
        if query:
            webbrowser.open_new_tab(f"https://en.wikipedia.org/wiki/Special:Search?search={query}")
            return f"Searching Wikipedia for {query}"
        else:
            webbrowser.open_new_tab("https://en.wikipedia.org")
            return "Opening Wikipedia"
    elif 'day' in clean_command or 'date' in clean_command:
        return get_day()
    elif 'play' in clean_command:
        return auto_play_youtube_video(clean_command.replace('play', '').strip())
    elif 'search' in clean_command:
        return search_brave(clean_command.replace('search', '').strip())

    # --- DOCUMENT READING ---
    # Support: "read sample", "read file sample.pdf", "what's in sample", "open document sample"
    doc_triggers = ['read file', 'read document', 'read', "what's in", 'whats in', 'open document']
    doc_match = None
    for trigger in doc_triggers:
        if trigger in clean_command:
            doc_match = clean_command.replace(trigger, '').strip()
            break
    
    if doc_match:
        filename = doc_match
        found_path = None
        
        # Define documents folder path
        docs_folder = os.path.join(os.path.dirname(__file__), 'documents')
        
        # First, check documents folder
        if os.path.exists(docs_folder):
            doc_files = os.listdir(docs_folder)
            # Try exact match first
            if filename in doc_files:
                found_path = os.path.join(docs_folder, filename)
            else:
                # Try partial/fuzzy match
                match = next((f for f in doc_files if filename.replace('.pdf', '').replace('.docx', '') in f.lower()), None)
                if match:
                    found_path = os.path.join(docs_folder, match)
        
        # If not found in documents folder, try current directory
        if not found_path and os.path.exists(filename):
            found_path = filename
        
        if not found_path:
            # List available files
            available = []
            if os.path.exists(docs_folder):
                available = os.listdir(docs_folder)
            if available:
                return f"I couldn't find '{filename}'. Available documents: {', '.join(available)}"
            else:
                return f"I couldn't find the file '{filename}'. The documents folder is empty."

        text, status = ai_service.read_document(found_path)
        if text:
            current_file_context = text
            return f"{status}. I've read the file. You can now ask questions about it."
        else:
            return status

    # --- AI / LLAMA ---
    if 'ask llama' in clean_command or 'ask ai' in clean_command:
        prompt = clean_command.replace('ask llama', '').replace('ask ai', '').strip()
        return ai_service.ask_llama(prompt, current_file_context)
        
    elif 'solve' in clean_command or 'answer' in clean_command or 'explain' in clean_command:
        # Implicit AI call if context is loaded or command implies complex logic
        return ai_service.ask_llama(clean_command, current_file_context)
        
    # Default fallback - always ask AI for unrecognized commands
    return ai_service.ask_llama(clean_command, current_file_context)
