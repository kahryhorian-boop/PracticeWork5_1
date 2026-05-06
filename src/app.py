
from fastapi import FastAPI
app=FastAPI()

events=[]

@app.post('/events')
def create(e:dict):
    events.append(e)
    return {"data":e}

@app.get('/events')
def list():
    return {"data":events,"meta":{"total":len(events),"page":1,"limit":10,"totalPages":1}}
