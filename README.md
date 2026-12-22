Python Sliding Window Rate Limiter

Project Description
This project implements a sliding window rate limiter in Python to control the number of requests made by individual users within a specified time window of 60 seconds.

Features
Limits requests independently for each user.
Uses a sliding window algorithm.
Stores request timestamps using Python deque.
Removes expired requests automatically.
Allows requests within the configured limit.
Rejects requests when the limit is exceeded.
Handles the exact 60-second boundary correctly.
Algorithm
The implementation uses a dictionary with a deque for each user.

For every incoming request:

Identify the user's request history.

Remove timestamps that are 60 seconds old or older.

Check whether the number of remaining requests is below the limit.

If the limit is not reached, add the current timestamp and return True.

Otherwise, return False.

Project Structure

python-sliding-window-rate-limiter/ │ ├── rate_limiter.py ├── test_rate_limiter.py └── README.md

Time and Space Complexity
Time Complexity: Amortized O(1) per request.
Space Complexity: O(users × N), where N is the maximum number of requests allowed per user.
Each timestamp is added once and removed at most once.

Testing
Three test cases are included:

Allow requests within the configured limit.

Reject requests after reaching the maximum limit.

Allow a new request when an older request reaches the 60-second boundary.

Technologies Used

Python 3
Collections deque
Defaultdict
Conclusion
The sliding window rate limiter efficiently controls user requests while maintaining low memory usage and amortized constant-time operations. It provides independent request tracking for multiple users.
