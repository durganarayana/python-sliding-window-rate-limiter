from collections import defaultdict, deque


class SlidingWindowRateLimiter:
    def __init__(self, max_requests: int, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.user_requests = defaultdict(deque)

    def allow_request(self, user_id: str, timestamp: float) -> bool:
        request_times = self.user_requests[user_id]

        # Remove timestamps that are outside the 60-second sliding window
        while request_times and timestamp - request_times[0] >= self.window_seconds:
            request_times.popleft()

        if len(request_times) < self.max_requests:
            request_times.append(timestamp)
            return True

        return False
