from fastapi import FastAPI
app= FastAPI()
@app.get('/weather')
def get_weather(city:str):
    c=city.lower()
    if c=='bengaluru':
        temp=24
    elif c=='chennai':
        temp=30
    elif c=='hyderabad':
        temp=35
    else:
        temp='currently we are not supported for retreiving weather for this city'
    return {'city':city, 'temperature':temp}
    