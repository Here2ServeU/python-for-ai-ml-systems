# Practice prices, in dollars per million tokens. Real prices change, so check your provider's page.
PRICE_IN = 3.00
PRICE_OUT = 15.00

question = ("Write a short, friendly ad for this shelter pet. "
            "Name: Pepper. Kind: dog. Age: 2 years. Size: small.")
reply = ("Meet Pepper! This small two-year-old dog has a big heart and a tail that never stops. "
         "Pepper is ready for walks, naps and a family to love. Come and say hello today!")

# A quick estimate: about 4 letters per token in English.
tokens_in = len(question) // 4
tokens_out = len(reply) // 4
one_ad = (tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1_000_000

print("tokens in: ", tokens_in)
print("tokens out:", tokens_out)
print(f"one ad: ${one_ad:.6f}")
print(f"1,000 pets, every day for 30 days: ${one_ad * 1_000 * 30:.2f}")
