There's an Apache-style access log at `/app/access.log`. Lines look like this:

    192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

Summarize the traffic and write the result to `/app/report.json` as a single
JSON object.

Rules for parsing: skip empty lines (every other line is one request),
the client IP is the first field on the line, and the request path is the
token right after the HTTP method inside the quotes (`/index.html` above).

Success criteria:

1. `/app/report.json` exists and holds one valid JSON object.
2. It has exactly three keys: `total_requests`, `unique_ips`, `top_path`.
3. `total_requests` (integer) is the number of requests in the log.
4. `unique_ips` (integer) is the number of distinct client IPs.
5. `top_path` (string) is the most requested path. There are no ties in this
   log, so no tie breaking needed.
