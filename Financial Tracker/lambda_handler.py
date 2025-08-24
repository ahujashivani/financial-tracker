import os
from mangum import Mangum
from app import app

# For AWS Lambda
handler = Mangum(app)
