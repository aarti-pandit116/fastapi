from fastapi import FastAPI,Request,Response
import time

app = FastAPI()

#REQUEST MIDDLEWARE TIME
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    print(f"Request processing time: {process_time} seconds and path is: {request.url.path}")
    return response

#REQUEST MIDDLEWARE 
@app.middleware("http")
async def add_my_middleware(request: Request, call_next):
  print("Request received")
  response = await call_next(request)
  print("Response sent")
  return response

 