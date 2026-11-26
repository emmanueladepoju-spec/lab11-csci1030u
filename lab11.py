
import asyncio
import socket


async def gather_doubled(numbers):
    # Outline:
    # Create an async function that doubles a number.
    # Create one coroutine for each number.
    # Run them concurrently and return results in order.

    async def double(n):
        return n * 2

    return await asyncio.gather(
        *(double(n) for n in numbers)
    )


async def fastest(jobs):
    # Outline:
    # Create an async function that waits and returns a label.
    # Start all jobs concurrently.
    # Return the first completed job's label.
    # Cancel the remaining unfinished tasks.

    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    tasks = [
        asyncio.create_task(run_job(label, delay))
        for label, delay in jobs
    ]

    try:
        for completed in asyncio.as_completed(tasks):
            return await completed
        return ""
    finally:
        for task in tasks:
            if not task.done():
                task.cancel()

        await asyncio.gather(*tasks, return_exceptions=True)


def echo_once(host, port, message):
    # Outline:
    # Create a TCP socket and connect to the server.
    # Encode and send the message.
    # Receive the reply and decode it into a string.

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((host, port))
        client.sendall(message.encode())
        data = client.recv(1024)
        return data.decode()


def main():
    pass


if __name__ == "__main__":
    main()
