
import time


class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        start_time = time.perf_counter()

        print("\n--- Incoming Request ---")
        print(f"Method: {request.method}")
        print(f"Path: {request.path}")

        response = self.get_response(request)

        duration = time.perf_counter() - start_time

        print("--- Outgoing Response ---")
        print(f"Status Code: {response.status_code}")
        print(f"Execution Time: {duration:.4f} seconds")

        response["X-Execution-Time"] = f"{duration:.4f}s"

        return response
