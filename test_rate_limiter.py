from rate_limiter import SlidingWindowRateLimiter


def test_rate_limiter():
    limiter = SlidingWindowRateLimiter(max_requests=3, window_seconds=60)

    # 1. Allow requests within the configured limit
    assert limiter.allow_request("user1", 0) is True
    assert limiter.allow_request("user1", 10) is True
    assert limiter.allow_request("user1", 20) is True

    # 2. Reject requests after reaching the maximum limit
    assert limiter.allow_request("user1", 30) is False

    # 3. Allow a new request when an older request reaches the 60-second boundary
    assert limiter.allow_request("user1", 60) is True

    print("All test cases passed!")


if __name__ == "__main__":
    test_rate_limiter()
