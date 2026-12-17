from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from exceptions import invalid_pincode_handler, InvalidPincodeException, pincode_not_found_handler, PincodeNotFoundException, validation_error_handler
from data import pincode_db
from models import Pincode, PincodeResponse, BulkPincodeRequest, BulkPincodeResponse

app = FastAPI(
    title="Pincode Lookup",
    description="Search for pincodes and cities"
)


app.add_exception_handler(InvalidPincodeException, invalid_pincode_handler)
app.add_exception_handler(PincodeNotFoundException, pincode_not_found_handler)
app.add_exception_handler(RequestValidationError, validation_error_handler)


@app.get("/")
def home():
    return "Welcome to Pincode Look up backend 🏠"

@app.get("/health")
def health_check():
    return {"status":"healthy", "status_code":200}


@app.get("/pincode/{pincode}", response_model=PincodeResponse)
async def get_pincode_by_id(pincode: Pincode):
    
    if pincode not in pincode_db:
        raise PincodeNotFoundException(pincode)
    
    return pincode_db[pincode]


@app.post("/pincode/bulk", response_model=BulkPincodeResponse)
async def get_pincodes_bulk(reqbody:BulkPincodeRequest):
    found = []
    missing = []
    
    for pincode in reqbody.pincodes:
        if pincode not in pincode_db:
            missing.append(pincode)
        else:
            found.append(pincode_db[pincode])
            
    return BulkPincodeResponse(status="Success", found = len(found), not_found= len(missing), data=found, missing = missing)