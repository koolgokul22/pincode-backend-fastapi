from fastapi.responses import JSONResponse
from fastapi import Request
from fastapi.exceptions import RequestValidationError


class PincodeNotFoundException(Exception):
    def __init__(self, pincode: str):
        self.pincode = pincode
        super().__init__(f"Pincode {pincode} not found")

        
class InvalidPincodeException(Exception):
    def __init__(self, pincode: str, msg: str):
        self.pincode = pincode
        self.msg = msg
        super().__init__(f"Invalid pincode {pincode}: {msg}")
        
        
#create exception handlers

async def pincode_not_found_handler(request:Request, exc:PincodeNotFoundException) -> JSONResponse:
    return JSONResponse(
        status_code=404,
        content={
            "error":"PINCODE_NOT_FOUND",
            "message":f"Pincode {exc.pincode} does not exist!",
            "pincode":exc.pincode,
            "path":request.url.path            
        }
    ) 
    
    
async def invalid_pincode_handler(request:Request, exc:InvalidPincodeException)-> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={
            "error":"INVALID_PINCODE",
            "message":f"Invalid pincode entered - {exc.pincode} - {exc.msg}",
            "pincode":exc.pincode,
            "path":request.url.path
        }
    )


async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={
            "error": "INVALID_PINCODE",
            "message": "Pincode must be exactly 6 digits",
            "path": request.url.path,
        },
    )