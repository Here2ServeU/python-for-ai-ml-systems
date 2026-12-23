# Step 6: Build your app

**You are here: Step 6 of 7** · 25 minutes · turn on your box first

> **Big idea:** One order in, one answer out.

**At the end of this step,** the app you saw in Step 1 is running from **your** code.

## The story

A bakery makes great bread, but it has no counter. Customers walk into the kitchen and grab things.
So the baker adds a counter and an order form. Now anyone can order, and wrong orders stop at the front.

Your model is still in the kitchen. **Let's open the counter.**

## New words

| Word | Plain words |
|---|---|
| **API** | A counter for programs. An order goes in, and an answer comes out |
| **Endpoint** | One door of an API, like `/predict` |
| **FastAPI** | The package that builds the counter |
| **Test** | A small check that runs by itself |

---

## 1. Get your files (3 min)

```bash
cp 6-build-your-app/start/* my-work/
```

| File | What it is |
|---|---|
| `app.py` | **Your app.** You finish it now |
| `test_app.py` | **Your tests.** You finish them in part 4 |
| `ready_made.py` | Your model from Step 5, wrapped up and ready to use |
| `page.html` | The web page. It's already done |

## 2. Finish the app (7 min)

Open `my-work/app.py`. There are three gaps. Let's look at each one.

**Gap 1 is on the order form.** The form says what a good order looks like:

```python
class Pet(BaseModel):
    """The order form."""
    age_years: float = Field(ge=____, le=40)
    kind: Literal["dog", "cat", "rabbit", "bird"]
```

`ge` means "this number or more". `le` means "this number or less".
`Literal` means "only these words". **What's the youngest a pet can be?**

**Gap 2 is the name of the door.** The page sends its orders to `/predict`. Keep the slash, and keep the quotes:

```python
@app.post("____")
```

**Gap 3 is the answer.** The line above it works out the chance. Send that number back:

```python
    chance = chance_adopted_soon(pet.model_dump())
    return {"adopted_soon": chance >= 0.5, "chance": ____}
```

Save the file.

## 3. Open it (5 min)

```bash
python -m uvicorn app:app --app-dir my-work --port 8000
```

`uvicorn` is the program that keeps your counter open. After a few seconds, **you should see** a line like this:

```text
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

Open **<http://127.0.0.1:8000>** in your browser, and click **Ask the helper**.

**You should see:** Luna may find a home soon! Chance: 84%.

**That's your app, running your code.** Now send it a bad order. Type an age of `-3`, and ask again.

**You should see:** Please check the form. Your order form stopped it, so the model never saw it.

Go back to the terminal, and press **Ctrl + C** to close the app.

## 4. Test it (5 min)

You checked two orders by hand. You don't want to do that after every change. A test does it for you.

Open `my-work/test_app.py`, and fill its three gaps. You need two numbers and one word:

| You need | What it means |
|---|---|
| `200` | OK. The order worked |
| `422` | No. The order breaks a rule on the form |
| `chance` | The label on the number your app sends back |

`assert` means "this must be true". Run your tests:

```bash
python -m pytest my-work -q
```

**You should see** `2 passed` on the last line.

## 5. Check your work (5 min)

```bash
python course.py my-check 6
```

**You should see:**

```text
Step 6 - Build your app
  Score: 3 / 3
```

It also breaks your app on purpose, in a copy, to see if your tests catch it.

## Good to know: these are all normal

While the app runs, the terminal shows a number for every order. Some look scary, and they're fine:

| You see | Why |
|---|---|
| `422` after an age of -3 | Your app is doing its job. It refused a bad order |
| `405 Method Not Allowed` when you type `/predict` in the address bar | That door only takes orders from the page. Go to <http://127.0.0.1:8000> instead |
| `404 Not Found` on another address | There's no page there. For `/favicon.ico`, the browser was only looking for a tab icon |

**Not normal:** `500 Internal Server Error`, or a long error in the terminal. Read its **last line**, then the table below.

## Stuck?

| You see | Do this |
|---|---|
| `NameError: name '____' is not defined` | A gap is still there. Search for `____` |
| `Routed paths must start with '/'` | Gap 2 needs a slash first: `/predict` |
| The page says "The helper got stuck" | Check gaps 2 and 3. Then stop the app, and start it again |
| `address already in use` | The app is still open in another terminal. Press **Ctrl + C** there |
| `No module named 'fastapi'` | Your box is off. Each new terminal needs `.venv` turned on |
| You changed the code, and nothing happened | Save the file. Then stop the app, and start it again |

**Quick question:** why test the bad order too?

<details><summary>Answer</summary>

Real people make typing mistakes. You want to know your app can handle them.
</details>

<details><summary>Want more?</summary>

- Open <http://127.0.0.1:8000/docs> while the app runs. FastAPI made a page where you can send orders by hand.
- Write a third test. An unknown kind, like `dragon`, must be refused. A sample is in [solutions](../solutions/README.md).
</details>

## Your win

**You built an AI app.** It has clean data, a model, a web page and tests. It has your name on it.

### Next 👉 [Step 7: Share it](../7-share-it/README.md)

You earned this. Go show someone.

---

📚 Part of **Python for AI/ML Systems**, a T2S course. Get every course at
**[transformed2succeed.com/membership](https://www.transformed2succeed.com/membership)**.
