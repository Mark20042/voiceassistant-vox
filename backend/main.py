from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from queue import Queue, Empty
import asyncio
import automation

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "Vox Assistant Online"}

class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def send_to(self, websocket: WebSocket, message: dict):
        try:
            await websocket.send_json(message)
        except Exception as e:
            print(f"Send error: {e}")

manager = ConnectionManager()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    
    # Send greeting
    await manager.send_to(websocket, {
        "type": "speak",
        "text": "Hello! I am V.O.X. How can I assist you today?"
    })
    
    try:
        while True:
            # Wait for message from frontend (voice transcript or typed text)
            data = await websocket.receive_text()
            
            if data:
                print(f"Received: {data}")
                
                # Process the command
                response = automation.execute_command(data)
                
                if response:
                    print(f"Response: {response}")
                    await manager.send_to(websocket, {
                        "type": "speak",
                        "text": response
                    })
                
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        print("Client disconnected")
    except Exception as e:
        print(f"WS Error: {e}")
        manager.disconnect(websocket)
