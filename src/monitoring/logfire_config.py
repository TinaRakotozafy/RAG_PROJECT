import logfire
from dotenv import load_dotenv

load_dotenv()

logfire.configure(
    service_name="paymentops-ai"
)