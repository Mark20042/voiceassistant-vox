import speech_recognition as sr
import pyttsx3
import threading
import time
from queue import Queue

class VoiceEngine:
    def __init__(self, websocket_queue: Queue):
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 180) # Slightly slower for clarity
        self.engine.setProperty('volume', 0.9)
        self.websocket_queue = websocket_queue
        self.recognizer = sr.Recognizer()
        self.is_listening = False
        self.stop_listening = False

    def speak(self, text):
        """Speaks the text and notifies frontend"""
        if not text:
            return
            
        print(f"Vox: {text}")
        try:
            # Notify frontend
            self.websocket_queue.put({"type": "speak", "text": text})
            
            # Re-init engine in thread to avoid COM loops issues if any
            # Or just lock it. pyttsx3 can be finicky with threads.
            # Using a simple blocking call here.
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"Speech error: {e}")
            # Try to re-init if it crashed
            try:
                self.engine = pyttsx3.init()
            except:
                pass

    def listen_loop(self, callback_command_processor):
        """Continuously listens for commands"""
        self.is_listening = True
        
        while not self.stop_listening:
            with sr.Microphone() as source:
                print("\nListening...")
                self.websocket_queue.put({"type": "status", "text": "Listening..."})
                
                try:
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                    
                    self.websocket_queue.put({"type": "status", "text": "Processing..."})
                    text = self.recognizer.recognize_google(audio)
                    print(f"User: {text}")
                    self.websocket_queue.put({"type": "transcript", "text": text})
                    
                    # Process the command
                    response = callback_command_processor(text)
                    if response:
                        self.speak(response)
                        
                except sr.WaitTimeoutError:
                    pass # Just loop again
                except sr.UnknownValueError:
                    # self.websocket_queue.put({"type": "error", "text": "Could not understand"})
                    pass
                except sr.RequestError as e:
                    print(f"Could not request results; {e}")
                    self.websocket_queue.put({"type": "error", "text": "Connection error"})
                except Exception as e:
                    print(f"Error: {e}")

    def start_background_listening(self, callback_command_processor):
        thread = threading.Thread(target=self.listen_loop, args=(callback_command_processor,))
        thread.daemon = True
        thread.start()
