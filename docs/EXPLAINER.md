# Python for AI finally makes sense

*One page. About 3 minutes to read.*

**The problem.** Happy Paws Shelter has 1,000 pets. The team wants to know who might wait a long time for a home, so they
can help those pets first. Reading 1,000 cards by hand takes all day.

**The one picture.** Think of an assembly line. These three stations do the heavy work.

| Station | In plain words | In Python |
|---|---|---|
| **Read the list** | Open the cards. Set aside the ones with missing details, and say how many | `csv`, `json`, functions |
| **Guess who is next** | Study past pets, then guess about new ones. Check the guesses fairly | pandas, scikit-learn, F1 |
| **Check the meter** | Know what an AI call costs before you make it | Tokens and simple math |

Before them, you write one pet card and learn to sort a stack. After them, you add a **counter**. Other programs place an
order, and get an answer back. That's an API. Last, you **pack it**, so it runs on any computer.

**The mix-up most beginners have.** "77% right" sounds good. But most pets wait, so a model that always says "no" is
77% right, and it never helps anyone. A fair score, called F1, gives that model a zero.

**Where the picture stops being true.** A factory line never learns. A model does, and it needs new examples as the world
changes. A real system also has to be saved, packed and watched. You start on that in DevOps.

**Try this today.** Do [START-HERE.md](../START-HERE.md), then run one line of Python.
What would you put on *your* assembly line?
