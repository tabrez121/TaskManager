# # from fastapi import FastAPI
# # from fastapi.middleware.cors import CORSMiddleware
# # from fastapi.exceptions import RequestValidationError
# # from fastapi.responses import JSONResponse
# # from starlette.exceptions import HTTPException as StarletteHTTPException

# # from app.db import database, models
# # from app.controllers import auth_controller, user_controller, task_controller
# # from app.core import exceptions

# # app = FastAPI(title="Task Manager API (fresh)")

# # # create tables
# # database.Base.metadata.create_all(bind=database.engine)

# # # CORS
# # app.add_middleware(
# #     CORSMiddleware,
# #     allow_origins=["*"],  # change in production
# #     allow_credentials=True,
# #     allow_methods=["*"],
# #     allow_headers=["*"],
# # )

# # # exception handlers
# # app.add_exception_handler(StarletteHTTPException, exceptions.http_exception_handler)
# # app.add_exception_handler(RequestValidationError, lambda req, exc: JSONResponse(status_code=422, content={"detail": exc.errors()}))
# # app.add_exception_handler(Exception, exceptions.generic_exception_handler)

# # # routers
# # app.include_router(auth_controller.router)
# # app.include_router(user_controller.router)
# # app.include_router(task_controller.router)

# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from fastapi.exceptions import RequestValidationError
# from fastapi.responses import JSONResponse
# from starlette.exceptions import HTTPException as StarletteHTTPException
# from .db import models, database
# from .controllers import auth_controller, user_controller, task_controller
# from .core import exceptions

# app = FastAPI(title="Task Management API")

# # DB
# models.Base.metadata.create_all(bind=database.engine)

# # Middleware (CORS for frontend)
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # Exception handling
# app.add_exception_handler(StarletteHTTPException, exceptions.http_exception_handler)
# app.add_exception_handler(RequestValidationError, lambda req, exc: JSONResponse(
#     status_code=422, content={"detail": exc.errors()}
# ))
# app.add_exception_handler(Exception, exceptions.generic_exception_handler)

# # Routers
# app.include_router(auth_controller.router)
# app.include_router(user_controller.router)
# app.include_router(task_controller.router)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .db import models, database
from .controllers import auth_controller, user_controller, task_controller
from .core import config

app = FastAPI(title=config.settings.APP_NAME)

# create tables
models.Base.metadata.create_all(bind=database.engine)

# CORS allowed for local dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_controller.router)
app.include_router(user_controller.router)
app.include_router(task_controller.router)
