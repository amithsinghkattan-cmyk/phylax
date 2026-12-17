
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

client = Hindsight(
    base_url=os.getenv("HINDSIGHT_BASE_URL"),
    api_key=os.getenv("HINDSIGHT_API_KEY")
)

try:
    result = client.recall(
        bank_id=os.getenv("HINDSIGHT_BANK_ID"),
        query="Are there any previous AI API cost incidents?"
    )

    print("HINDSIGHT CONNECTION SUCCESSFUL")
    print(f"Memories retrieved: {len(result.results)}")

except Exception as error:
    print("HINDSIGHT CONNECTION FAILED")
    print(type(error).__name__, str(error))

finally:
    client.close()
