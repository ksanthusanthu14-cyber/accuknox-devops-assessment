
import os
import sys
import time
import logging
import urllib.request
import urllib.error
from datetime import datetime

# Application configuration
APP_URL = os.getenv(
    "APP_URL",
    "http://127.0.0.1:8080/healthz"
)

TIMEOUT = 10

# Create logs directory
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/application_health.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def check_application_health():
    print("\n========== APPLICATION HEALTH CHECK ==========")
    print("Timestamp:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("Application URL:", APP_URL)

    start_time = time.perf_counter()

    try:
        request = urllib.request.Request(
            APP_URL,
            headers={"User-Agent": "WiseCow-Health-Monitor"}
        )

        with urllib.request.urlopen(
            request, timeout=TIMEOUT
        ) as response:

            response_time = (
                time.perf_counter() - start_time
            ) * 1000

            status_code = response.status
            response_body = response.read().decode(
                "utf-8", errors="replace"
            )

            print("HTTP Status:", status_code)
            print(f"Response Time: {response_time:.2f} ms")

            if status_code == 200:
                print("Application Status: HEALTHY")

                logging.info(
                    "Application healthy | HTTP %s | %.2f ms",
                    status_code,
                    response_time
                )

                result = "HEALTHY"

            else:
                print("Application Status: UNHEALTHY")

                logging.error(
                    "Unexpected HTTP status: %s",
                    status_code
                )

                result = "UNHEALTHY"

            print("Response received:", bool(response_body))

    except urllib.error.HTTPError as error:
        response_time = (
            time.perf_counter() - start_time
        ) * 1000

        print("HTTP Status:", error.code)
        print(f"Response Time: {response_time:.2f} ms")
        print("Application Status: UNHEALTHY")

        logging.error("HTTP error: %s", error.code)

        result = "UNHEALTHY"

    except (urllib.error.URLError, TimeoutError, OSError) as error:
        print("Application Status: DOWN")
        print("Error:", error)

        logging.error("Application connection failed: %s", error)

        result = "DOWN"

    print("Final Result:", result)
    print("===============================================\n")

    return result


if __name__ == "__main__":
    result = check_application_health()
    sys.exit(0 if result == "HEALTHY" else 1)
