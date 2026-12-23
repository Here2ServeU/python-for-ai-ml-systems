import time

# Practice prices, in dollars per million tokens. Real prices change, so check your provider's page.
PRICE_IN = 3.00
PRICE_OUT = 15.00


def count_tokens(text):
    """A quick estimate: about 4 letters per token in English."""
    return len(text) // 4


def cost(tokens_in, tokens_out):
    """Turn two token counts into dollars."""
    return (tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1_000_000


question = ("Our model guesses which shelter pets get adopted soon. Its F1 score is 0.455. "
            "Explain this to the shelter manager in two short sentences.")

start = time.perf_counter()
reply = ("The helper finds about two out of three pets who will be adopted soon. "
         "It also raises many false alarms, so use it as a hint and not as the final word.")
wait = time.perf_counter() - start

tokens_in = count_tokens(question)
tokens_out = count_tokens(reply)
one_call = cost(tokens_in, tokens_out)

print("tokens in: ", tokens_in)
print("tokens out:", tokens_out)
print(f"one call:   ${one_call:.6f}")
print(f"10,000 calls a day for 30 days: ${one_call * 10_000 * 30:.2f}")
print(f"wait: {wait:.1f} seconds (offline, so nothing was sent)")
