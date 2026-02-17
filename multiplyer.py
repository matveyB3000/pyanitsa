import spritePro as s


netpoll = []

def poll():
    global netpoll
    netpoll = s.multiplayer_ctx.poll()
    for msg in netpoll:
        event = msg.get("event")
        data = msg.get("data")
        s.events.send(event,**data)