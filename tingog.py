import speech_recognition as sr
import wikipedia
from datetime import datetime
import pyttsx3
import time
import webbrowser
import os
import requests
from urllib.parse import quote
import re


def get_engine():
    engine = pyttsx3.init()
    engine.setProperty('rate', 200)
    engine.setProperty('volume', 0.9)
    return engine

def speak(text):
    print(f"Vox: {text}")
    try:
        engine = get_engine()
        engine.say(text)
        engine.runAndWait()
        engine.stop()
        del engine
        time.sleep(0.1)
    except Exception as e:
        print(f"Speech error: {e}")

def get_time():
    time = datetime.now().strftime("%I:%M %p")
    speak("The current time is " + time)

def get_day():
    day = datetime.now().strftime("%A")
    speak("Today is " + day)

def open_brave():
    try:
        # Try different possible Brave browser paths
        brave_paths = [
            "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
            "C:\\Program Files (x86)\\BraveSoftware\\Brave-Browser\\Application\\brave.exe",
            "brave"  # This might work if Brave is in PATH
        ]
        
        for path in brave_paths:
            try:
                os.startfile(path)
                speak("Opening Brave browser")
                return True
            except:
                continue
        
        # If specific paths don't work, try using webbrowser with Brave
        brave_location = "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe"
        if os.path.exists(brave_location):
            webbrowser.register('brave', None, webbrowser.BackgroundBrowser(brave_location))
            webbrowser.get('brave').open_new('')
            speak("Opening Brave browser")
        else:
            speak("Brave browser not found. Opening default browser instead.")
            webbrowser.open_new('')
            
    except Exception as e:
        print(f"Browser error: {e}")
        speak("There was an error opening the browser")

def open_website(site_name):
    websites = {
        'google classroom': 'https://classroom.google.com',
        'classroom': 'https://classroom.google.com',
        'facebook': 'https://facebook.com',
        'youtube': 'https://youtube.com',
        'gmail': 'https://gmail.com',
        'google': 'https://google.com',
        'wikipedia': 'https://wikipedia.org',
        'google meet': 'https://meet.google.com',
        'meet': 'https://meet.google.com'
    }
    
    if site_name in websites:
        url = websites[site_name]
        webbrowser.open_new_tab(url)
        speak(f"Opening {site_name}")
    else:
        # If it's not a predefined site, search for it on Google
        search_url = f"https://www.google.com/search?q={site_name.replace(' ', '+')}"
        webbrowser.open_new_tab(search_url)
        speak(f"Searching for {site_name}")

def search_brave(query):
    try:
        search_url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        brave_location = "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe"
        if os.path.exists(brave_location):
            webbrowser.register('brave', None, webbrowser.BackgroundBrowser(brave_location))
            webbrowser.get('brave').open_new_tab(search_url)
        else:
            webbrowser.open_new_tab(search_url)
        speak(f"Searching for {query} in the browser")
    except Exception as e:
        print(f"Search error: {e}")
        speak("There was an error performing the search")

def search_youtube(query):
    try:
        search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        brave_location = "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe"
        if os.path.exists(brave_location):
            webbrowser.register('brave', None, webbrowser.BackgroundBrowser(brave_location))
            webbrowser.get('brave').open_new_tab(search_url)
        else:
            webbrowser.open_new_tab(search_url)
        speak(f"Searching YouTube for {query}")
    except Exception as e:
        print(f"YouTube search error: {e}")
        speak("There was an error searching YouTube")

def get_youtube_video_id(query):
    try:
        search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(search_url, headers=headers, timeout=10)
        if response.status_code == 200:
            video_ids = re.findall(r'watch\?v=([a-zA-Z0-9_-]{11})', response.text)
            if video_ids:
                return video_ids[0]
    except Exception as e:
        print(f"Error getting video ID: {e}")
    return None

def force_play_youtube_video(query):
    try:
        speak(f"Looking for {query} to play directly...")
        video_id = get_youtube_video_id(query)
        if video_id:
            direct_url = f"https://www.youtube.com/watch?v={video_id}"
            webbrowser.open_new_tab(direct_url)
            speak(f"Now playing: {query}")
            return True
        force_play_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}&sp=EgIQAQ%253D%253D"
        webbrowser.open_new_tab(force_play_url)
        speak(f"Opening {query} for immediate playback")
        return True
    except Exception as e:
        print(f"Force play error: {e}")
        speak("There was an error playing the video directly.")
        return False

def play_youtube_video(query):
    try:
        speak(f"Playing {query} on YouTube now...")
        video_id = get_youtube_video_id(query)
        if video_id:
            video_url = f"https://www.youtube.com/watch?v={video_id}"
        else:
            video_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}&sp=EgIQAQ%253D%253D"
        brave_location = "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe"
        if os.path.exists(brave_location):
            webbrowser.register('brave', None, webbrowser.BackgroundBrowser(brave_location))
            webbrowser.get('brave').open_new_tab(video_url)
        else:
            webbrowser.open_new_tab(video_url)
        speak(f"Started playback of {query}")
        return True
    except Exception as e:
        print(f"YouTube play error: {e}")
        speak("There was an error playing the YouTube video")
        return False

def auto_play_youtube_video(query):
    try:
        video_id = get_youtube_video_id(query)
        if video_id:
            urls_to_try = [
                f"https://www.youtube.com/watch?v={video_id}&autoplay=1",
                f"https://www.youtube.com/embed/{video_id}?autoplay=1",
                f"https://www.youtube.com/v/{video_id}?autoplay=1",
                f"https://www.youtube.com/watch?v={video_id}"
            ]
            for url in urls_to_try:
                try:
                    webbrowser.open_new_tab(url)
                    speak(f"Now playing: {query}")
                    return True
                except:
                    continue
        enhanced_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}&sp=EgIQAQ%253D%253D"
        webbrowser.open_new_tab(enhanced_url)
        speak(f"Launching {query} for you now")
        return True
    except Exception as e:
        print(f"Auto play error: {e}")
        speak("Having trouble playing automatically.")
        return play_youtube_video(query)

def play_specific_video(video_name):
    try:
        speak(f"Playing {video_name} for you now...")
        return auto_play_youtube_video(video_name)
    except Exception as e:
        print(f"Video play error: {e}")
        speak("There was an error playing the video")

def open_youtube_with_action():
    speak("What would you like to watch on YouTube?")
    action = recognize_speech()
    if action:
        action = action.lower()
        if action:
            speak(f"Playing {action} for you now...")
            auto_play_youtube_video(action)
        else:
            open_website('youtube')
    else:
        open_website('youtube')

def search_wikipedia(query):
    try:
        results = wikipedia.summary(query, sentences=2)
        speak("According to Wikipedia")
        print(f"Wikipedia: {results}")
        speak(results)
    except wikipedia.DisambiguationError:
        speak("Please be more specific.")
    except wikipedia.PageError:
        speak("Sorry, I could not find any information on that topic.")
    except Exception as e:
        speak("An error occurred while searching Wikipedia.")
        print(f"Error: {e}")

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening for 'Vox'...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)
            print("Processing...")
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text.lower()
        except sr.WaitTimeoutError:
            print("No speech detected.")
            return None
        except sr.UnknownValueError:
            print("Could not understand audio.")
            return None
        except sr.RequestError as e:
            print(f"Error with speech recognition service: {e}")
            return None

def process_command(command):
    if not command:
        speak("I didn't catch that. Please try again.")
        return
    command = command.lower()
    print(f"Processing command: {command}")
    clean_command = command.replace('vox', '').strip()

    if any(keyword in clean_command for keyword in ['play', 'force play', 'direct play', 'immediately play', 'auto play']):
        video_query = clean_command
        for keyword in ['force play', 'direct play', 'immediately play', 'auto play', 'play']:
            video_query = video_query.replace(keyword, '')
        video_query = video_query.strip()
        if video_query:
            speak(f"Playing {video_query} for you now...")
            auto_play_youtube_video(video_query)
        else:
            speak("What would you like me to play?")
            video_query = recognize_speech()
            if video_query:
                speak(f"Playing {video_query} for you now...")
                auto_play_youtube_video(video_query)
        return

    if 'play this video' in clean_command or 'play the video' in clean_command:
        speak("What video would you like me to play?")
        video_name = recognize_speech()
        if video_name:
            speak(f"Playing {video_name} for you now...")
            auto_play_youtube_video(video_name)
        else:
            speak("I didn't hear the video name.")
        return

    if 'time' in clean_command:
        get_time()
    elif 'day' in clean_command and 'today' in clean_command:
        get_day()
    elif 'open brave' in clean_command or 'launch brave' in clean_command:
        open_brave()
    elif 'open' in clean_command and 'browser' in clean_command:
        open_brave()
    elif 'youtube' in clean_command:
        video_query = clean_command.replace('youtube', '').strip()
        if video_query:
            speak(f"Playing {video_query} on YouTube for you now...")
            auto_play_youtube_video(video_query)
        else:
            open_youtube_with_action()

    # ✅ NEW SECTION for Google Meet support
    elif 'open' in clean_command:
        # Handle Google Meet directly
        if 'google meet' in clean_command or 'meet' in clean_command:
            speak("Opening Google Meet")
            webbrowser.open_new_tab('https://meet.google.com')
            return

        # Extract other website names
        site_name = clean_command.replace('open', '').strip()
        if site_name:
            open_website(site_name)

    elif 'search for' in clean_command or 'search' in clean_command:
        if 'search for' in clean_command:
            query = clean_command.replace('search for', '').strip()
        else:
            query = clean_command.replace('search', '').strip()
        if query:
            speak(f"Searching for {query}")
            search_brave(query)
        else:
            speak("What would you like me to search for?")
            search_query = recognize_speech()
            if search_query:
                search_brave(search_query)

    elif 'wikipedia' in clean_command:
        speak("What would you like me to search on Wikipedia?")
        search_query = recognize_speech()
        if search_query:
            search_wikipedia(search_query)
        else:
            speak("I didn't hear your search query.")

    elif 'exit' in clean_command or 'stop' in clean_command or 'goodbye' in clean_command:
        speak("Goodbye! Have a great day!")
        exit()
    elif 'hello' in clean_command or 'hi' in clean_command:
        speak("Hello there! How can I help you?")
    elif 'what can you do' in clean_command or 'help' in clean_command:
        speak("I can tell you the time, open websites like Google Meet, play YouTube videos, search the web, and more!")
    elif 'your name' in clean_command:
        speak("I'm Vox, your voice assistant!")
    else:
        speak("I'm not sure how to help with that. Try saying 'play' followed by a video name!")

def start_assistant():
    speak("Hello Master! I'm Vox, your voice assistant. How can I help you today?")
    while True:
        try:
            command = recognize_speech()
            if command:
                if command.startswith('vox') or 'vox' in command:
                    process_command(command)
                else:
                    process_command(command)
            else:
                speak("Please speak again. I'm listening.")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")
            speak("There was an error. Let's try again.")

if __name__ == "__main__":
    start_assistant()
