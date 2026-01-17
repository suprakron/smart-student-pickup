import websocket
import json
import threading

latest_data = {}

def on_message(ws, message):
    global latest_data
    latest_data = json.loads(message)

def on_error(ws, error):
    print("WS Error:", error)

def on_close(ws):
    print("WS Closed")

def start_ws():
    ws = websocket.WebSocketApp(
        "ws://localhost:8000/ws",
        on_message=on_message,
        on_error=on_error,
        on_close=on_close
    )
    ws.run_forever()

def start_ws_thread():
    t = threading.Thread(target=start_ws, daemon=True)
    t.start()
