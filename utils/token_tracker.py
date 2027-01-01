import time


def start_timer():
    return time.perf_counter()


def calculate_latency(start_time):
    end_time = time.perf_counter()
    latency = end_time - start_time

    return round(latency, 3)


def calculate_total_tokens(input_tokens, output_tokens):
    return input_tokens + output_tokens


if __name__ == "__main__":
    start = start_timer()

    # Simulating a small task
    time.sleep(1)

    latency = calculate_latency(start)

    input_tokens = 100
    output_tokens = 50

    total_tokens = calculate_total_tokens(
        input_tokens,
        output_tokens
    )

    print("Input Tokens:", input_tokens)
    print("Output Tokens:", output_tokens)
    print("Total Tokens:", total_tokens)
    print("Latency:", latency, "seconds")
