import asyncio

import aiohttp

# On Windows, Python 3.8+ uses ProactorEventLoop by default,
# which is the best choice for high-concurrency networking.
obj = {
    "telegramId": 6588631008,
    "taskId": 50,
    "type": "in-game",
    "action": "complete"
}

# Pre-define headers for speed

headers = {
    "accept": "application/json, text/plain, */*",
    "authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJfaWQiOiI2OWMyMzBlODcxNWY0NTdmM2ZiNGQ3Y2IiLCJpYXQiOjE3NzQzMzQ1MzksImV4cCI6MTc4MjExMDUzOX0.sOs70QW3SCJXrtOcMjxBTRUlMUV3l7w0KZmUsuhmjzc",
    "content-type": "application/json",
    "origin": "https://app.orexn.net",
    "referer": "https://app.orexn.net/",
    "user-agent": "Mozilla/5.0"
}


async def hit_and_run(session, url, headers):
    try:
        # SSL=False saves significant CPU on Windows
        async with session.post(url, headers=headers, ssl=False, json=obj) as resp:
            print(resp.status)
    except Exception:
        return None


url = f"https://apiv8.orexn.net/api/task/task"


async def main():
    # Use orjson for serialization
    async with aiohttp.ClientSession(
    ) as session:
        print("Starting 10,000 requests...")

        await asyncio.gather(*[hit_and_run(session, url, headers, i) for i in range(500)])


if __name__ == "__main__":
    asyncio.run(main())
