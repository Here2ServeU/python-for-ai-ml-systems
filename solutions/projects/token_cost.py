PRICE_IN = 3.00      # practice prices, in dollars per million tokens
PRICE_OUT = 15.00


def cost(tokens_in, tokens_out):
    """Turn two token counts into dollars."""
    return (tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1_000_000


print(f"short question, short answer: ${cost(50, 50):.6f}")
print(f"short question, long answer:  ${cost(50, 500):.6f}")
print(f"long question, short answer:  ${cost(500, 50):.6f}")
