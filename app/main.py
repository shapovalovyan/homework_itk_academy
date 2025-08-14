from fastapi import FastAPI


from handlers.user import router


app = FastAPI()
app.include_router(router=router)
