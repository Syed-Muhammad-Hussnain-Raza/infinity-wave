import uvicorn
from app.main import app

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
