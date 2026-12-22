# Satire Feed — Learning

## How to use this file
[↑ Back to contents](#contents)

- This file holds **what the project has taught**, in two parts:
  - **Part 1, concepts (§1–5):** general programming ideas that came up while building (Python tooling, the web, JavaScript, React). Each is explained **once**. Each section ends with **"Mix-ups"**: small misunderstandings that came up, one bullet each, with the correction.
  - **Part 2, lessons (§6–11):** mistakes, wrong assumptions and traps that cost real time or changed a decision, each written up in depth in a fixed format. **★ = sneaky or costly.** Read those first.
- The difference: a mix-up is a one-line correction to how something works; a lesson is a mistake worth a full write-up (see "What gets an entry").
- Current decisions live in [REFERENCE.md](REFERENCE.md), and the reasoning and the story of each part in [NOTES.md](NOTES.md). Every technical term from all the docs is defined in the [glossary](#glossary) at the end of this file.

## Contents
- [How to use this file](#how-to-use-this-file)
- [1. Python and tooling](#1-python-and-tooling)
  - [Decorators](#decorators)
  - [requirements.txt vs the venv](#requirementstxt-vs-the-venv)
- [2. The web](#2-the-web)
  - [URLs: localhost, ports, paths and query parameters](#urls-localhost-ports-paths-and-query-parameters)
  - [HTTP methods and CRUD](#http-methods-and-crud)
  - [JSON and parsing](#json-and-parsing)
  - [CORS and origins](#cors-and-origins)
- [3. JavaScript basics](#3-javascript-basics)
  - [JavaScript syntax compared with Python](#javascript-syntax-compared-with-python)
  - [Objects and dot access](#objects-and-dot-access)
  - [Template literals](#template-literals)
  - [Expressions, statements and the ternary](#expressions-statements-and-the-ternary)
  - [Arrow functions: the two forms](#arrow-functions-the-two-forms)
  - [Functions are values: storing, passing and returning them](#functions-are-values-storing-passing-and-returning-them)
  - [Callbacks](#callbacks)
  - [Scope and closures](#scope-and-closures)
  - [Lists: concat, forEach and map](#lists-concat-foreach-and-map)
- [4. JavaScript in the browser](#4-javascript-in-the-browser)
  - [Changing the page by hand (the DOM)](#changing-the-page-by-hand-the-dom)
  - [fetch, promises and .then](#fetch-promises-and-then)
  - [IntersectionObserver: noticing when something is on screen](#intersectionobserver-noticing-when-something-is-on-screen)
  - [Race conditions](#race-conditions)
  - [Using the browser's DevTools](#using-the-browsers-devtools)
- [5. React](#5-react)
  - [Imperative vs declarative](#imperative-vs-declarative)
  - [How a React page starts](#how-a-react-page-starts)
  - [Components and JSX](#components-and-jsx)
  - [State and setters](#state-and-setters)
  - [Side effects and what belongs in a component](#side-effects-and-what-belongs-in-a-component)
  - [useEffect and its second argument](#useeffect-and-its-second-argument)
  - [Cleanup functions](#cleanup-functions)
  - [useRef: pointing at a real element](#useref-pointing-at-a-real-element)
  - [StrictMode](#strictmode)
  - [Vite's dev server: HMR and Fast Refresh](#vites-dev-server-hmr-and-fast-refresh)
- [6. Mistakes and lessons: how they're recorded](#6-mistakes-and-lessons-how-theyre-recorded)
  - [What gets an entry](#what-gets-an-entry)
  - [Entry format](#entry-format)
  - [Index](#index)
- [7. Environment & tooling](#7-environment--tooling)
  - [★ Terminal kept a stale `DATABASE_URL`](#-terminal-kept-a-stale-database_url)
  - [★ Chat history deleted after 30 days](#-chat-history-deleted-after-30-days)
  - [`pip.exe` broken after moving the project folder](#pipexe-broken-after-moving-the-project-folder)
  - [`[ ]` left around the Supabase password](#--left-around-the-supabase-password)
  - [Console shows `?` for curly quotes and dashes](#console-shows--for-curly-quotes-and-dashes)
  - [★ Venv inside OneDrive made the dev server restart in a loop](#-venv-inside-onedrive-made-the-dev-server-restart-in-a-loop)
- [8. Git](#8-git)
  - [`.gitignore`: quotes and `[ ]` don't mean what they look like](#gitignore-quotes-and---dont-mean-what-they-look-like)
  - [`.gitignore` doesn't untrack files already committed](#gitignore-doesnt-untrack-files-already-committed)
- [9. Data & sources](#9-data--sources)
  - [Guessing RSS feed URLs](#guessing-rss-feed-urls)
  - ["Three tiers" of content depth](#three-tiers-of-content-depth)
  - [ClickHole cruder than its headlines suggested](#clickhole-cruder-than-its-headlines-suggested)
  - [Stale cache of normalized output](#stale-cache-of-normalized-output)
  - ["Raw feed output can't be saved as JSON"](#raw-feed-output-cant-be-saved-as-json)
- [10. Database](#10-database)
  - [★ `""` vs NULL under a UNIQUE constraint](#--vs-null-under-a-unique-constraint)
  - [★ Closing the connection without committing silently discards every insert](#-closing-the-connection-without-committing-silently-discards-every-insert)
  - [psycopg's docs never say "how to make a savepoint", because it calls them nested transactions](#psycopgs-docs-never-say-how-to-make-a-savepoint-because-it-calls-them-nested-transactions)
- [11. Design decisions](#11-design-decisions)
  - [★ Sorting the feed by `published_at`](#-sorting-the-feed-by-published_at)
  - [★ Tag-based political filter would have deleted good articles](#-tag-based-political-filter-would-have-deleted-good-articles)
  - [Content policy "no real names" was too broad](#content-policy-no-real-names-was-too-broad)
  - [YouTube share too low for the mixing rule](#youtube-share-too-low-for-the-mixing-rule)
- [Glossary](#glossary)

---

## 1. Python and tooling
[↑ Back to contents](#contents)

### Decorators
[↑ Back to contents](#contents)
- A **decorator** is a line starting with `@` directly above a function. It registers or wraps that function.
- `@app.get("/")` above `def hello()` means: "when a GET request arrives for `/`, call `hello()` and send back what it returns". It doesn't run `hello`; it only registers it.
- It's short for writing `hello = app.get("/")(hello)` under the function: `app.get("/")` builds a registering function, which is then called with `hello`.
- The function's name doesn't matter to the browser, only the path does. It shows up as a label on FastAPI's `/docs` page.

### requirements.txt vs the venv
[↑ Back to contents](#contents)
- `requirements.txt` is a **file** you keep by hand: a shopping list of packages and versions. It's committed to Git so the venv can be rebuilt anywhere.
- The venv's `venv\Lib\site-packages` folder is **what's actually installed**. It isn't in Git and can be deleted and rebuilt at any time.
- `pip install x` changes only the installed packages. You add the line to `requirements.txt` yourself.
- `pip install -r requirements.txt` goes the other way: it installs everything on the list.
- **Choosing the Python version:** `python -m venv venv` uses whichever Python comes first on the **PATH** (the list of folders Windows searches for a command). To pick one, run that version's `python.exe` by its full path, or `py -3.13 -m venv venv`.
- **Mix-ups:**
  - "Where's the requirements folder in my venv?" → it's a file in the project folder, and the venv never reads it.
  - "FastAPI is missing" → the tool was looking at a global Python, not the venv. In VS Code, "Python: Select Interpreter" picks the venv.

## 2. The web
[↑ Back to contents](#contents)

### URLs: localhost, ports, paths and query parameters
[↑ Back to contents](#contents)
- Take `http://127.0.0.1:8000/posts?page=2`:
  - `127.0.0.1` is **localhost**: "this computer". Nobody else can reach it.
  - `8000` is the **port**: a numbered door on the computer that one program listens on. The backend uses 8000; the React dev server uses 5173.
  - `/posts` is the **path**: which part of the server you want. Each path can run a different function.
  - `?page=2` is a **query parameter**: a `name=value` pair after the `?`. FastAPI passes it in as the function's `page` argument, matched by name.
- `http://127.0.0.1:8000/` and `http://127.0.0.1:8000/docs` are the same server; only the path differs. `/` runs your endpoint; `/docs` is a test page FastAPI builds for you.

### HTTP methods and CRUD
[↑ Back to contents](#contents)
- **HTTP** is the request-and-response system the web runs on. The **method** says what kind of request it is.
- **CRUD** (Create, Read, Update, Delete) names the four kinds of data operation. Methods map onto them: GET = Read, POST = Create, PUT/PATCH = Update, DELETE = Delete.
- Status codes seen so far: **200** OK; **422** "your request was the wrong shape" (e.g. `?page=abc`); **500** "the server failed" (the server can be Vite, not only FastAPI); **101** switching to a WebSocket.
- **Mix-ups:**
  - "A GET request is a CRUD operation" → GET is an HTTP **method**; it performs a **Read**.

### JSON and parsing
[↑ Back to contents](#contents)
- **JSON** is a text format for data that Python and JavaScript can both read.
- The journey of one response: Python dict → (FastAPI) JSON **text** → network → (`response.json()`) JavaScript **object**.
- Only text (bytes) can travel over a network, so FastAPI converts the dict to JSON text before sending. No file is involved; the JSON text is the body of the response.
- **Parsing** is turning text in a known format into a usable data structure. `response.json()` parses; Python's `requests.get(url).json()` does the same.
- **Mix-ups:**
  - "`response.json()` converts the response *to* JSON because FastAPI sends a Python dict" → FastAPI **does** send JSON; `response.json()` goes the other way, from JSON text to a JavaScript object.

### CORS and origins
[↑ Back to contents](#contents)
- An **origin** is scheme + address + port. `http://localhost:5173` and `http://127.0.0.1:8000` are different origins.
- By default, a browser lets a page read answers only from its **own** origin. Without this rule, any website you visit could quietly call your bank or email with your logins and read the answers.
- **CORS** (Cross-Origin Resource Sharing) is how a server says "this other origin may read my answers": it adds an `Access-Control-Allow-Origin` header.
- The permission goes in the **backend**, because the server owns the data. The page can't give itself permission.
- **How it looks when it's missing:** the console shows `blocked by CORS policy`, `200 (OK)` on the request, and `TypeError: Failed to fetch`. The `200` shows the server answered fine; the browser refused to hand the answer to your code.
- Allow a specific list of origins, not `"*"` (everyone), or any website could read your data through visitors' browsers.
- A **middleware** is code that runs around every request and response. FastAPI's `CORSMiddleware` adds the header.

## 3. JavaScript basics
[↑ Back to contents](#contents)

### JavaScript syntax compared with Python
[↑ Back to contents](#contents)

| Python | JavaScript | Note |
|---|---|---|
| `x = 1` | `const x = 1` / `let x = 1` | `const` can't be reassigned; `let` can |
| `def f(x):` + indentation | `function f(x) { ... }` | braces replace indentation |
| `if not ready:` / `else:` | `if (!ready) { ... } else { ... }` | condition in brackets, `!` means "not" |
| `None` | `null` (and `undefined`) | lowercase; see below |
| `True` / `False` | `true` / `false` | lowercase |
| `len(posts)` | `posts.length` | a **property**: dot, no brackets |
| `from react import useState` | `import { useState } from 'react'` | |
| (automatic) | `export default App` | a file must say what others may import |
| `a, b = pair` | `const [a, b] = pair` | **destructuring** |

- **JavaScript is case-sensitive.** `Null` is read as the name of a variable, so it crashes with `Null is not defined`.
- **Two "nothing" values:** `undefined` means "never given a value" (e.g. `posts[0]` of an empty list) and usually signals a mistake. `null` means "deliberately empty". Python only has `None`.
- Using a name that doesn't exist is a `ReferenceError`, Python's `NameError`.
- **Mix-ups:**
  - `length(posts)`, `if not ignore:`, `Null`, `None` → Python habits. See the table.

### Objects and dot access
[↑ Back to contents](#contents)
- A JavaScript **object** is JavaScript's version of a Python dict: keys with values.
- A key can be read two ways, with the same result: `data.posts` (the usual way) or `data["posts"]`. Brackets are needed only when the key is in a variable (`data[key]`) or isn't a valid name (`data["has more"]`).
- Chaining works step by step: `data.posts[0].title` is Python's `data["posts"][0]["title"]`. Lists use `[0]` in both languages.
- **Mix-ups:**
  - "`data.posts` isn't valid; that's not how you access a dictionary" → it's exactly how you access an object's key in JavaScript.

### Template literals
[↑ Back to contents](#contents)
- A **template literal** is a string in backticks where `${...}` drops in a value: `` `posts?page=${page}` `` becomes `"posts?page=3"` when `page` is 3. It's Python's f-string.
- Only backticks do this. With normal quotes, `"${page}"` stays as those characters.
- A template literal is worked out **immediately, where it's written**. To build a string later with a value that doesn't exist yet, put it inside a function:
  - ``const URL = `...${page}` `` outside the component crashes: there's no `page` there, and it would be frozen with one value anyway.
  - ``const postsUrl = (n) => `...?page=${n}` `` works: the string is built each time the function is called, with the number passed in.
- **Mix-ups:**
  - `"...posts?" + {page}` → in plain JavaScript `{page}` builds an **object**, and adding an object to a string gives `"[object Object]"`. `{ }` only means "insert a value" inside JSX.

### Expressions, statements and the ternary
[↑ Back to contents](#contents)
- An **expression** produces a value: `page`, `posts.length`, `1 + 2`. A **statement** does something but produces no value: `if`, `for`, `let`.
- The **ternary operator** is an if/else that produces a value: `condition ? valueIfTrue : valueIfFalse`. Python writes it `a if condition else b`.
- `hasMore ? "yes" : "no"` gives `"yes"` when `hasMore` is true, otherwise `"no"`.
- It matters in JSX, whose `{ }` accepts only expressions. `{ if (...) ... }` is a syntax error; a ternary fits.

### Arrow functions: the two forms
[↑ Back to contents](#contents)
- An **arrow function** is JavaScript's short function syntax, like Python's `lambda`.

| Form | Example | Gives back |
|---|---|---|
| **No braces**: one expression | `x => x * 2` | that value, automatically |
| **Braces**: a block of statements | `x => { x * 2 }` | nothing (`undefined`), unless you write `return` |
| Braces with `return` | `x => { return x * 2 }` | the value returned |

- These three are the same function: `function double(x) { return x * 2 }`, `x => { return x * 2 }`, `x => x * 2`.
- **The braces form has two jobs:** it can hold **several statements**, and it gives back **nothing** unless told to.
- **Where it matters:**
  - In a `.then` chain you **want** the value passed on: `.then(r => r.json())`. With braces and no `return`, the next `.then` gets `undefined`.
  - In `useEffect` you **don't** want anything given back (see [Cleanup functions](#cleanup-functions)), so use braces.
  - A callback that does two things needs braces: `data => { setPosts(...); setHasMore(...) }`.
- **Mix-ups:**
  - "The braces form saves code" → it's the longer form; it exists for several statements and for not returning.

### Functions are values: storing, passing and returning them
[↑ Back to contents](#contents)
- In JavaScript a function is a value, like a number. You can:
  - **store** it: `const postsUrl = (n) => ...`. An arrow function has no name of its own; the variable gives it one, and `postsUrl(2)` calls it anywhere below.
  - **pass** it to another function (a [callback](#callbacks)).
  - **return** it from a function:
    ```js
    function makeGreeter() {
      return () => console.log("hi")   // gives back a function, without running it
    }
    const greet = makeGreeter()
    greet()                            // prints "hi"
    ```
- **Calling vs passing:** `fn()` runs it **now** and hands over its result. `fn` (or `x => ...`) hands over the function itself, to be run later.
- **Parameter vs argument:** the **parameter** is the name in the definition (`(n) =>`); the **argument** is the value passed in the call (`postsUrl(page)` passes the current value of `page`, e.g. 2). Two variables called `page` in different functions are separate variables.
- **Mix-ups:**
  - "The function is anonymous, so I can't call it" → store it in a `const` and call it by that name.
  - "Pass in a parameter name" → you pass a **value**.

### Callbacks
[↑ Back to contents](#contents)
- A **callback** is a function you hand to something else, which then decides **when** and **how often** to call it, and what to pass in.

| You write | Who calls your function | When | How many times |
|---|---|---|---|
| `.then(fn)` | the promise | later, when the result arrives | once |
| `addEventListener("click", fn)` / `onClick={fn}` | the browser / React | later, on every click | 0 to many |
| `setTimeout(fn, 1000)` | the browser | after 1 second | once |
| `list.forEach(fn)` / `list.map(fn)` | the list method | **right now** | once per item |
| `useEffect(fn, ...)` | React | after the page is drawn | see [useEffect](#useeffect-and-its-second-argument) |
| `setPosts(old => ...)` | React | straight away, when the setter is called | once |

- The one thing every callback shares: **the method calls your function, not you**, and fills in its parameters (`response` for `.then`, each item for `forEach`, the latest list for a setter).
- **You must pass the function, not call it.** JavaScript works out a function's arguments **first, immediately**. So `.then(response.json())` runs `response.json()` right now, before any response exists, and crashes. `.then(response => response.json())` hands over instructions for later.
- Same rule as event listeners: `addEventListener("click", handle)` runs on each click; `addEventListener("click", handle())` runs once, at page load.
- **Callbacks can be nested, each with its own trigger.** In the feed's effect: React calls the effect after a draw → the effect sends a fetch → the response triggers the `.then` → the `.then` calls `setPosts` → `setPosts` calls `old => ...`.
- **Mix-ups:**
  - ".then with a function inside is like a shorter if-else" → an `if` checks **once, now**; `.then` is **"when"**: it waits as long as needed.
  - "The method is a gatekeeper, so the code always runs later" → not always: `forEach` and `map` call it immediately.
  - "`old => ...` runs again when fetch is called again" → it runs when its own response arrives and calls `setPosts`.

### Scope and closures
[↑ Back to contents](#contents)
- **Scope** is where a variable exists. A function's parameters and the variables made inside it exist **only inside that function**. Python works the same way.
- Each **call** of a function gets **fresh** local variables. A variable made inside one call can't carry information to the next call.
- A **closure** is a function remembering the variables from the place where it was **created**, and using them later, even after that code has finished.
  - Example: each run of an effect creates its own `ignore`, and the callbacks created in that run keep using **that run's** `ignore`.
- **Mix-ups:**
  - Using `data` in the JSX when it's the parameter of `data => ...` → it only exists inside that function (and the data arrives later anyway). Put it into state and read the state.
  - "`let ignore = false` resets for run 2, so the flag can't work" → each run has its own `ignore`; the goal is for run 1 to ignore **its own** answer. See [Cleanup functions](#cleanup-functions).

### Lists: concat, forEach and map
[↑ Back to contents](#contents)
- `old.concat(newItems)` builds a **new** list (old + new) and leaves the old one unchanged, so the result must be stored: `posts = posts.concat(data.posts)`.
- `forEach(fn)` runs `fn` once per item and gives back nothing.
- `map(fn)` builds a **new list** from what `fn` returns for each item. In React it turns a list of posts into a list of JSX tags: `posts.map(p => <PostCard key={p.id} post={p} />)`.
- **"Same object?" vs "same contents?":** two lists with identical contents are still two different objects. React's change check only asks "same object?", so a freshly built list always counts as changed.

## 4. JavaScript in the browser
[↑ Back to contents](#contents)

### Changing the page by hand (the DOM)
[↑ Back to contents](#contents)
- In plain ("vanilla") JavaScript, code finds elements and changes them step by step.
- **Finding:** `document.getElementById("feed")` returns the element with `id="feed"`. An `id` is unique; a class can match many. JavaScript must find an element before using it.
- **Two ways to put things on a page:**
  1. **An HTML string** given to `innerHTML`. `innerHTML` is the HTML code **inside** an element, as text (tags included). Setting it replaces everything inside; `feed.innerHTML = ""` empties it, while the `feed` element itself stays. Compare `textContent`: only the visible words, no tags.
  2. **Element objects:** `document.createElement("div")` makes an element **in memory only**; `feed.appendChild(card)` puts it inside `feed`, which is the moment it appears.
- A typical redraw: empty the container, then loop, creating and appending one element per item. Without the emptying, every redraw would add duplicates.
- **Mix-ups:**
  - "When does the `createElement` code get inserted into the feed's HTML?" → it isn't HTML waiting to be inserted; `appendChild` **is** the insertion.

### fetch, promises and .then
[↑ Back to contents](#contents)
- **`fetch(url)`** sends an HTTP request from code.
- A request takes time, and browser JavaScript never pauses to wait (a paused page can't scroll or respond). So `fetch` can't return the response. It returns a **promise**: an object standing for "a result that isn't here yet".
- **`.then(fn)`** is a method every promise has. It does three things:
  1. **Now:** stores `fn`; the code carries straight on.
  2. **Later**, when the result arrives: calls `fn` with the result.
  3. **Returns a new promise** for whatever `fn` returns. That's what allows chaining.
- Order of events: `console.log("1"); fetch(url).then(() => console.log("3")); console.log("2")` prints 1, 2, 3.
- **Why the feed chains two `.then`s:** there are two waits. The first callback gets the `response` (the body may still be downloading) and returns `response.json()`, another promise. The second gets the parsed data. Each `.then` receives what the previous callback returned, after waiting for it if it's a promise.
- Writing the second `.then` **inside** the first callback (`r.json().then(...)`) also works, but nests deeper with each step; chaining stays flat.
- **`.catch(fn)`** is the failure path: if anything earlier in the chain fails (the backend is down, the network drops, the JSON is broken), the remaining `.then`s are skipped and `fn` runs instead, receiving the error. It's the promise version of `try`/`except`.
- **`response.ok`**: `fetch` only fails by itself when the network fails. An error answer from the server (404, 500) still arrives as a normal response, so check `response.ok` (true for 200–299) and `throw` an error if it's false; the `throw` jumps to `.catch`.
- **`Uncaught (in promise)`** means a promise failed and no `.catch` handled it.

### IntersectionObserver: noticing when something is on screen
[↑ Back to contents](#contents)
- `IntersectionObserver` is a browser tool that calls a [callback](#callbacks) when an element comes into view or leaves it. You create it with the callback, then tell it which element to watch:
  ```js
  const observer = new IntersectionObserver(entries => {
    if (entries[0].isIntersecting) { /* the element is visible */ }
  }, { rootMargin: '600px' })
  observer.observe(element)   // start watching
  observer.disconnect()       // stop watching
  ```
- `isIntersecting` is true when the element is on screen. `rootMargin: '600px'` stretches "the screen" by 600 px, so the element counts as visible a little before it arrives.
- A new observer reports once straight away, so you learn whether the element is **already** visible.
- The usual infinite-scroll pattern: an invisible element after the last item (a **sentinel**), and "load more" when it becomes visible.
- Compared with listening to the `scroll` event, it doesn't fire on every pixel of scrolling, and you don't measure positions yourself.

### Race conditions
[↑ Back to contents](#contents)
- A **race condition** is a bug where the result depends on which of two overlapping tasks finishes first.
- **In the feed:** click Load more twice before the first answer arrives, and two requests are in flight.
  - With `posts.concat(...)`, both start from the same out-of-date list, so the second answer overwrites the first: **a page is lost**.
  - With `old => old.concat(...)`, nothing is lost, but if page 3 answers first the pages end up **out of order**.
- **Simplest fix:** don't let requests overlap, e.g. disable the button while a page loads.

### Using the browser's DevTools
[↑ Back to contents](#contents)
- Open with F12. Three tabs matter:
  - **Console:** errors and `console.log` output. Check it first when a page is blank.
  - **Network:** every request, with its URL, status and time. It shows **whether** code ran and **what** it asked for, which the screen can't.
  - **Elements:** the page's actual HTML.
- **The console keeps old messages.** Errors from earlier saves pile up and make a working file look broken. Click 🚫 (or Ctrl+L), then reload; anything after that is current. The newest lines are at the **bottom**. The `?t=…` number in a link is the save time. Keep "Preserve log" off.
- **The Network tab records only while it's open.** Open it, then reload (Ctrl+R).
- **Noise to ignore:** rows and messages from browser extensions (`contentScriptMain.js`, `Grammarly-check.js`, `Unchecked runtime.lastError`, `Using DEFAULT root logger`), and Vite's own rows (`App.jsx?t=…` for each save, a `?token=…` **WebSocket** with status 101: an always-open connection Vite uses to push code changes). Filter to Fetch/XHR, or type a word like `posts` in the filter box.
- **For a clean count of requests:** save, reload, clear the Network tab, then act.
- **"Nothing changed on screen" doesn't mean "nothing ran".** Check the Network tab.

## 5. React
[↑ Back to contents](#contents)

### Imperative vs declarative
[↑ Back to contents](#contents)
- **Vanilla JavaScript is imperative:** you find elements and change them step by step, and you're responsible for keeping the page in sync with the data.
- **React is declarative:** you write a function that says "given this data, the page looks like this", and React makes the real page match, updating only what changed. In one line: **page = function(data)**.

| Vanilla JS | React |
|---|---|
| `let posts = []` plus calling `render()` by hand | `const [posts, setPosts] = useState([])` |
| `render()` with `createElement`/`appendChild` | the JSX the component returns, e.g. `posts.map(...)` |
| `button.addEventListener("click", loadPage)` | `<button onClick={loadPage}>` |
| `loadPage()` once at the end of the script | `useEffect(() => { loadPage() }, [])` |
| `fetch(...).then(...)` | the same; React doesn't change `fetch` |
| `document.getElementById(...)` | not needed |

### How a React page starts
[↑ Back to contents](#contents)
1. The browser loads `index.html`. Its body holds only an empty `<div id="root"></div>` and a script tag loading `src/main.jsx`.
2. `main.jsx` finds that div (`document.getElementById('root')`), hands it to React (`createRoot`), and says `.render(<App />)`.
3. React **calls the function `App()`**, gets JSX back, and builds the real elements inside `#root`.
- So `root` is the **one spot in the HTML that React owns**; everything React draws ends up inside it. The name is a convention (`id="banana"` works if both files agree). React uses its own div rather than `<body>` because browser extensions also add things to `<body>`.
- **You don't run a file.** Start the dev server once (`npm run dev` in `frontend/`), open `http://localhost:5173`, and saves appear by themselves. `npm run dev` runs the `"dev"` script in `package.json`, which starts Vite.
- **"Redrawing" means React calls your component function again.**

### Components and JSX
[↑ Back to contents](#contents)
- A **component** is a function whose name starts with a capital letter and returns JSX. It's then used like an HTML tag: `function App()` becomes `<App />`.
- **Props** are a component's inputs, written like HTML attributes: `<PostCard post={p} />` arrives in `PostCard` as an argument. React bundles all of them into one object, so the component is usually written `function PostCard({ post })`: the `{ post }` unpacks that object's `post` key (destructuring, for objects instead of lists).
- **`key`** on each item of a list, e.g. `<PostCard key={post.id} ... />`, lets React tell the items apart when the list grows, so it adds only the new ones. It must be unique among the items; the database `id` is ideal.
- `App` is the **top component**: everything on screen is `App` or something it includes. Constants and helper functions that don't depend on state go **outside** it; inside go the state, the effects and the JSX.
- A helper like `formatDate(d)` isn't a component: it doesn't return JSX and isn't used as a tag.
- **JSX** is HTML-like tags inside JavaScript, translated into plain JavaScript by Vite. Its rules:
  - **A component's `return` must be one outer element.** Several tags side by side are like `return a b c d`. Wrap them in a tag like `<main>` or a **fragment** `<>...</>` (a wrapper that adds no tag of its own).
  - **No `return` means nothing is drawn**, with no error.
  - **`{` switches from HTML into JavaScript, and `}` switches back.** Outside the braces, text appears exactly as typed (no quotes needed). Inside, it's JavaScript (strings need quotes).
  - `className` instead of `class`; `onClick={fn}` takes a function, not a string.
- **What JSX can draw inside `{ }`:**
  - text and numbers: shown
  - other JSX elements, and lists of them (e.g. from `.map`): shown
  - `true`, `false`, `null`, `undefined`: **nothing**, on purpose, so that `{hasMore ? <button>...</button> : null}` can hide things. `null` is the conventional "draw nothing".
  - **Shorthand:** `{hasMore && <button>...</button>}` does the same as `{hasMore ? <button>...</button> : null}`. `a && b` gives back `b` when `a` is true, and `a` (here `false`, which draws nothing) when it isn't.
  - **a plain object: an error**, `Objects are not valid as a React child`, because React can't know which field to show. Pick a field, e.g. `posts[0].title`.
- **The first draw happens before the data arrives**, so JSX must work with the starting values. `posts[0].title` crashes with `Cannot read properties of undefined` while `posts` is `[]`. Guard it: `posts.length > 0 ? posts[0].title : null`, and make the check match the index you read.
- **When a component crashes while drawing, React removes it and the page goes blank.** The console names the line. (An **error boundary** is an optional component that catches such crashes and shows a fallback.)
- **Mix-ups:**
  - "`Objects are not valid as a React child` is about how elements are arranged" → it's about what's inside the `{ }`.

### State and setters
[↑ Back to contents](#contents)
- **State** is data React keeps for a component between draws. `useState(start)` gives back a pair, the current value and a **setter**, unpacked with destructuring: `const [posts, setPosts] = useState([])`.
- A plain `let` inside the component wouldn't work: the function is called again on every redraw, so the `let` would reset each time, and changing it tells React nothing.
- **How React finds out that state changed: you call the setter.** `setPosts` is a function React made and handed over. Calling `setPosts(newList)` runs React's own code, which:
  1. stores `newList` as the new value (React keeps it outside your function)
  2. compares it with the old value, using the "same object?" check
  3. if they differ, calls `App()` again. In that new call, `useState([])` returns the stored list, not `[]`.
- So `setPosts(...)` replaces both `posts = ...` and `render()` from vanilla code.
- **Passing a function to a setter:** `setPosts(old => old.concat(data.posts))` makes React call your function with the **latest stored** list. Passing a finished list (`posts.concat(...)`) uses whatever `posts` your code saw.
- Naming convention: `set` + the variable's name with a capital, e.g. `setHasMore`.
- **Mix-ups:**
  - `setPosts = data.posts` → `=` tries to replace the setter (and crashes with `Assignment to constant variable`, since it's a `const`). No React code runs. Call it: `setPosts(data.posts)`.
  - "React probes `setPosts` to see whether the list changed" → React never watches anything; **calling** the setter is the notification.

### Side effects and what belongs in a component
[↑ Back to contents](#contents)
- A **side effect** is anything a function does besides working out its return value: sending a request, starting a timer, changing something outside itself.
- **A component's body may calculate** (`posts.length > 0`, filtering, building text) but **mustn't reach outside**. Given the same state, it should produce the same JSX and change nothing else, because React may run it any number of times. A calculation done twice is harmless; a fetch done twice is two requests.
- **Side effects belong in `useEffect`.** React's own error says so: `Can't perform a React state update on a component that hasn't mounted yet ... Move this work to useEffect instead.` (**Mounted** means placed on the page for the first time.)
- **Hooks** are React functions starting with `use` (`useState`, `useEffect`). They can only be called inside a component, while it's being drawn.

### useEffect and its second argument
[↑ Back to contents](#contents)
- `useEffect` is a **React** function (not JavaScript's) that takes a [callback](#callbacks): `useEffect(() => { ... }, watched)`. Calling it doesn't run your code; it hands the code to React, which runs it **after the page has been drawn**. The vanilla equivalent is `window.addEventListener("load", fn)`.
- **Calling `useEffect` and running the effect are different things.** The `useEffect(...)` line runs on every draw; React decides whether to run the callback.
- **The second argument** is a list of values React watches:

| Second argument | When the callback runs |
|---|---|
| none | after **every** draw |
| `[]` | after the **first** draw only (nothing to watch, so nothing ever changes) |
| `[page]` | after the first draw, then after any draw where `page` **changed** since the last one |

- **The loop with no second argument:** draw → effect fetches → `setPosts` stores a new list (a new object, even with the same contents) → React draws again → effect fetches again… forever. The page looks fine; only the Network tab shows it. A loop needs both: an effect that runs after every draw, **and** an effect that changes state. Remove either and it stops.
- **The effect must be given a function**, not a call: `useEffect(fetch(...))` runs the fetch during the draw and hands React a promise. The error, `create is not a function`, names the variable **inside React's code** that holds your effect, which is why it appears nowhere in your file.
- With everything on one line, it's easy to put `[]` in the wrong brackets, e.g. inside `setPosts(...)`, where it's silently ignored. Spread the effect over several lines.
- **Mix-ups:**
  - "With `[page]`, `setPosts` ignores the change because it was told to watch `page`" → the list belongs to the **effect**, not the setter. The redraw still happens; only the effect is skipped.
  - "The effect isn't re-run because the second argument changed" → the other way round: it re-runs when a watched value **changed**, and is skipped when nothing did.

### Cleanup functions
[↑ Back to contents](#contents)

The rough idea: **the effect always runs, but we don't always want to use its answer.** The `ignore` variable decides whether a run's answer gets stored, and the cleanup function is what changes it.

```jsx
useEffect(() => {
  let ignore = false
  fetch(postsUrl(page))
    .then(response => response.json())
    .then(data => {
      if (!ignore) { setPosts(old => old.concat(data.posts)) }
    })
  return () => { ignore = true }   // the cleanup
}, [page])
```

In React, a **cleanup function** is a function you `return` from an effect to undo, cancel or ignore what that run started. Returning it doesn't run it; React keeps it and calls it in only 2 situations:
1. the effect is about to **run again** (e.g. `page` changed), or
2. the component is **removed** from the page (**unmounted**). StrictMode fakes this once in development, then puts the component back, which starts a new run.

So the previous run's cleanup runs when the next run starts. That seems odd (why change the previous run during the current one?), but it's the moment React learns the previous run is **out of date**. The cleanup's message is "your results are no longer wanted".

Independently, the `.then()` callback runs when the answer arrives. Neither waits for the other, so **whichever happens first decides the outcome**. They're linked only by that run's own `ignore`, which both can see because they were created in the same run (a [closure](#scope-and-closures)):

**Answer first → stored.** In run 2, the answer arrives while run 2's `ignore` is still `false`, so the posts are stored. Later, a click starts run 3, and React first calls run 2's cleanup, setting run 2's `ignore = true`. Run 2's answer is already stored, so this changes nothing. Run 3 has its own fresh `ignore = false`.

**Cleanup first → skipped.** On the first load, run 1 sends its fetch. While we wait, StrictMode fakes a removal, so run 1's cleanup runs **before the answer arrives** and sets run 1's `ignore = true`. When run 1's answer arrives, the code inside the `if` is skipped. StrictMode then puts the component back: run 2 starts with its own `ignore = false`, and its answer is stored, so page 1 is stored exactly once. (Clicking Load more twice before an answer arrives would also make the cleanup win, which is why the button gets disabled while loading.)

Also worth knowing: an effect may return **only** a function or nothing. `useEffect(() => fetch(...))` with no braces returns a promise, React later tries to call it, and it crashes. And a plain condition can't replace the cleanup, because each run starts with fresh variables and nothing inside run 2 says "I'm the duplicate". The only alternatives are memory kept **outside** the component (maintained by hand, and it survives Fast Refresh) or React telling you, which is what calling the cleanup does. To watch the order yourself, log "effect ran for page" in the effect and "cleanup for page" in the returned function.

- **Mix-ups:**
  - Checking `ignore` before fetching and setting it afterwards, in the same run → each run gets a fresh `ignore`, so both runs fetch. Check it **in the callback**, and flip it **in the cleanup**.
  - "On a click, the new run's answer arrives after the cleanup, so it gets skipped" → the cleanup React runs on a click is the **previous** run's, flipping the previous run's `ignore`. The new run gets a fresh `ignore = false`, and its own cleanup isn't called until the next click.
  - "The cleanup flips `ignore` for run 2 too" → run 2's cleanup is stored but not called until something triggers it, by which time its answer has been used.

### useRef: pointing at a real element
[↑ Back to contents](#contents)
- Sometimes code needs the actual element on the page, e.g. to hand it to an `IntersectionObserver`. In vanilla JavaScript you'd use `document.getElementById`; in React you use a **ref**.
- `const sentinelRef = useRef(null)` makes an object with one property, `.current`, starting as `null`. Writing `<div ref={sentinelRef} />` tells React: when you put this div on the page, store it in `sentinelRef.current`. When the div is removed, React sets it back to `null`.
- Read it inside an effect, which runs after drawing, so the element exists by then. If `.current` is `null`, the element isn't on the page.
- Changing a ref doesn't cause a redraw, unlike state.

### StrictMode
[↑ Back to contents](#contents)
- `<StrictMode>` in `main.jsx` is a **development-only** check. It draws each component **twice**, and when a component first appears it runs each effect, pretends to remove the component (running the cleanup), and runs the effect again.
- The point is to expose code that breaks when repeated: a fetch in the component body shows up as two requests; an effect that **adds** to a list adds page 1 twice unless the cleanup ignores the first answer.
- The built site (`npm run build`) does neither. Keep it on; it's a free warning system.
- **Why two runs sometimes don't duplicate:** with `setPosts(posts.concat(...))`, both runs use the `posts` from the first draw (`[]`), so the second answer just overwrites the first. That avoids the duplicate by accident, and loses data when real requests overlap (see [Race conditions](#race-conditions)).

### Vite's dev server: HMR and Fast Refresh
[↑ Back to contents](#contents)
- **HMR (hot module replacement):** on save, Vite swaps in the new code without reloading the whole page.
- **Fast Refresh** (React's version) **keeps state** across saves. Numbers like `page` and the post count carry over between edits, so counts can stop matching what you did. Reload (Ctrl+R) to reset all state before a clean test.
- A save that leaves the file half-written shows `500 (Internal Server Error)` and `[vite] Failed to reload` in the console. Those are from Vite, not FastAPI, and they stay in the console after the file is fixed.

## 6. Mistakes and lessons: how they're recorded
[↑ Back to contents](#contents)

### What gets an entry
[↑ Back to contents](#contents)

A mistake qualifies if it meets **at least one** of these:
1. **Misleading error** — the message pointed away from the real cause.
2. **Will recur** — comes from a tool or habit we keep using.
3. **Changed a decision** — we built or planned X, and evidence showed Y.
4. **Teaches a concept** we'll need again.
5. **Took long to debug** — several follow-up questions to understand it, or several failed fixes before the right one.

Skipped: one-off slips that the error message already explained (typos, unsaved files, wrong button).

**Process:** when something qualifies, Claude says so in one line and the user decides yes/no. (Also recorded in `CLAUDE.md` so it survives deleted chat history.)

**Note on older entries:** chat history before 2026-11-14 was deleted, so entries dated before then are reconstructed from the old build log. Their "How we found it" sections are thinner.

### Entry format
[↑ Back to contents](#contents)
```
### ★ Title                                   [Type · Area · date]
Symptom · What was actually wrong · Why it was misleading · How we found it ·
Fix · Rule for next time · Concept
```
**Types:** *Gotcha* (a tool/environment trap) · *Reversed decision* (evidence overturned a plan) · *Wrong assumption* (a belief that turned out false).

### Index
[↑ Back to contents](#contents)
| Area | Entries |
|---|---|
| [7. Environment & tooling](#7-environment--tooling) | ★ Stale `DATABASE_URL` in the terminal · ★ Chat history deleted after 30 days · `pip.exe` broken after moving the folder · `[ ]` left around the Supabase password · Console shows `?` for curly quotes · ★ Venv inside OneDrive made the dev server restart in a loop |
| [8. Git](#8-git) | `.gitignore`: quotes and `[ ]` · `.gitignore` doesn't untrack committed files |
| [9. Data & sources](#9-data--sources) | Guessing feed URLs · "Three tiers" of content depth · ClickHole cruder than its headlines · Stale cache of normalized output · "Raw feed output can't be saved as JSON" |
| [10. Database](#10-database) | ★ `""` vs NULL under a UNIQUE constraint · ★ Closing without committing silently discards every insert · psycopg calls savepoints "nested transactions" |
| [11. Design decisions](#11-design-decisions) | ★ Sorting the feed by `published_at` · ★ Tag-based political filter · Content-policy rule too broad · YouTube share too low for the mixing rule |

---

## 7. Environment & tooling
[↑ Back to contents](#contents)

### ★ Terminal kept a stale `DATABASE_URL`
[↑ Back to contents](#contents)
`Gotcha · Environment · 2026-11-15` · criteria 1, 2, 4, 5

**Symptom** — `helloworld.py` failed with:
```
FATAL: password authentication failed for user "postgres"
```
It kept failing after the `.env` line had been fixed (see "`[ ]` left around the Supabase password" below). Alongside it, a warning: `python-dotenv could not parse statement starting at line 2`.

**What was actually wrong** — the script wasn't using the `.env` file at all. It was using an **old copy of `DATABASE_URL` stored in the terminal**:
1. When the VS Code terminal opened, VS Code read `.env` and copied its variables into the terminal's environment. At that moment the password still had `[ ]` around it.
2. Editing `.env` afterwards does **not** update a terminal that's already open — it keeps its copy.
3. `load_dotenv()` by default **does not overwrite a variable that already exists**. It saw `DATABASE_URL` already set and silently skipped the corrected one.

**Why it was misleading** — everything pointed at the password. The password was correct, `.env` looked correct, and the code was correct. The real cause was a *third* place a setting can come from, which nothing on screen mentioned.

**How we found it** — ruled out the code first ("password authentication failed" means the script *reached* Supabase, so connecting worked). That left the value being sent. Opening a **fresh terminal** fixed it immediately, which confirmed the stale copy.

**Fix** — close the terminal (trash-can icon, not `clear`) and open a new one. Alternative: `load_dotenv(override=True)`, which makes the file win.

**Related trap — the line 2 parse warning.** python-dotenv **skips** any line it can't parse instead of failing. If that line is `DATABASE_URL`, the script only works because VS Code injected the variable — it would fail in a plain PowerShell window, a cron job or a server. Treat that warning as an error.

**Rule for next time**
- After editing `.env`, **open a fresh terminal** before re-running.
- If a setting "obviously" changed but the program behaves as if it didn't, ask: *where else could this value be coming from?*
- Check whether the terminal already holds a variable without printing it: `Test-Path env:DATABASE_URL`.

**Concept** — environment variables; the precedence between the terminal's environment and `.env`. See glossary.

---

### ★ Chat history deleted after 30 days
[↑ Back to contents](#contents)
`Gotcha · Claude Code · 2026-11-14` · criteria 2, 5

**Symptom** — on returning to the project after ~5 weeks, every previous Claude Code conversation for it was gone.

**What was actually wrong** — Claude Code deletes conversation transcripts older than **30 days** by default (`cleanupPeriodDays`). The last session was 2026-10-07; a cleanup ran on 2026-11-14 one minute before the new session started.

**Why it was misleading** — there was no warning and nothing to notice until the history was needed.

**How we found it** — the project's transcript folder in `~/.claude/projects/` held only the current session, and `~/.claude/.last-cleanup` showed a cleanup timestamp from just before.

**Fix** — set `"cleanupPeriodDays": 365` in `~/.claude/settings.json`. Lost transcripts can't be recovered.

**Rule for next time** — **the docs in this repo are the memory, not the chat.** Decisions go in REFERENCE, mistakes in LEARNING, at the time they happen. The old build log is the only reason the project's history survived.

**Concept** — keep important knowledge in version-controlled files, not in tools that may expire.

---

### `pip.exe` broken after moving the project folder
[↑ Back to contents](#contents)
`Gotcha · Python / venv · 2026-11-15` · criteria 1, 2

**Symptom** — `pip install ...` failed with `The system cannot find the file specified.`

**What was actually wrong** — the venv was created when the project lived at `...\University of Toronto\Building\build#1`. The folder later moved under `UofT one drive folder\`. `venv\Scripts\pip.exe` is a small launcher with the **old Python path baked in**, so it points at a location that no longer exists.

**Why it was misleading** — the error doesn't say *which* file is missing. pip itself was installed and fine.

**How we found it** — `venv\pyvenv.cfg` records the path the venv was created from, and it didn't match the current folder. `python -m pip --version` worked.

**Fix** — run pip through Python: `.\venv\Scripts\python.exe -m pip install ...`. Permanent fix: delete `venv` and recreate it (`python -m venv venv`, then `python -m pip install -r requirements.txt`).

**Rule for next time**
- Always use `python -m pip`, never bare `pip`.
- A venv is tied to its folder. **If you move a project, recreate the venv.**

**Concept** — virtual environments. See glossary.

---

### `[ ]` left around the Supabase password
[↑ Back to contents](#contents)
`Gotcha · Supabase · 2026-11-15` · criterion 1

**Symptom** — `password authentication failed for user "postgres"`, with a password believed to be correct.

**What was actually wrong** — Supabase's connection string template shows `[YOUR-PASSWORD]`. The password was pasted in but the **square brackets were kept**, so Postgres received `[password]`.

**Why it was misleading** — the password itself *was* right; the brackets look like part of the URL's syntax.

**Fix** — remove the brackets: `...:yourpassword@aws-0-...`.

**Rule for next time** — in any template, `[ ]`, `< >` and `{ }` around a placeholder are part of the placeholder: replace them too. And never paste the real string into chat to ask for help — describe its shape.

---

### Console shows `?` for curly quotes and dashes
[↑ Back to contents](#contents)
`Gotcha · Windows · 2026-10-01` · criteria 1, 2

**Symptom** — printed headlines showed `?` in place of curly quotes and em dashes.

**What was actually wrong** — the Windows console uses the cp1252 encoding by default and can't display those characters. **The data was fine** — only the display was wrong.

**Why it was misleading** — it looks like data corruption.

**Fix / Rule for next time** — don't judge text data by how it prints in the terminal; open the JSON file in VS Code. Always open files with `encoding="utf-8"` explicitly — *that's* what keeps stored data correct on Windows.

**Concept** — text encoding (UTF-8 vs cp1252).

---

### ★ Venv inside OneDrive made the dev server restart in a loop
[↑ Back to contents](#contents)
`Gotcha · Environment · 2026-12-07` · criteria 1, 2, 4, 5

**Symptom** — `fastapi dev main.py` never settled. It printed a `KeyboardInterrupt` traceback (ending in Python's own `codecs`, `logging` and `asyncio` files) and messages like:
```
WatchFiles detected changes in 'venv\Lib\site-packages\rich\text.py', ... Reloading...
```

**What was actually wrong** — nothing in `main.py`. `fastapi dev` turns on **auto-reload**: it watches every `.py` file under the project folder and restarts the server when one changes. That includes the thousands of files in `venv`. The project lived in OneDrive, which touches files as it syncs them, and it was busiest right after `pip install` had just added new packages like `rich`. Every touch counted as a change, so the server restarted over and over, and each restart killed the previous one mid-import.

**Why it was misleading** — the traceback pointed at Python's own library files and `KeyboardInterrupt` (which normally means you pressed Ctrl+C). Neither mentions OneDrive or the watcher. The real clue was the file paths in the "detected changes" line: they were all inside `venv`, which you never edit.

**How we found it** — read the "detected changes" line instead of the traceback. Then tested: touching a file in `venv` triggered a reload. A first fix, `--reload-exclude venv`, didn't work. Reading uvicorn's source showed why: it stores `venv` as a relative path and compares it to each file's absolute parent folders, so it never matches, and it gives no warning. An absolute path (`"$PWD\venv"`) did work.

**Fix** — the workaround was `uvicorn main:app --reload --reload-exclude "$PWD\venv"`. The real fix was moving the whole project out of OneDrive (to `Documents\Building - documents folder`) and rebuilding the venv. After that, plain `fastapi dev main.py` stayed up with no reload loop, confirmed by the user.

**Rule for next time**
- **Keep code projects, and especially venvs, out of OneDrive** (and Dropbox, iCloud, etc.). Sync tools touch files constantly, and anything that watches files will react.
- When a traceback makes no sense, read the lines **around** it. The log line before it ("detected changes in …") often names the real cause.
- A program that "should" ignore something but doesn't: suspect relative vs absolute paths.
- Moving a project means rebuilding its venv (see "`pip.exe` broken after moving the project folder"). Use the exact Python you want, by full path: `...\Python313\python.exe -m venv venv`. Plain `python` gives whichever version is first on the PATH, which here was 3.15.

**Concept** — auto-reload and file watchers; relative vs absolute paths. See glossary.

---

## 8. Git
[↑ Back to contents](#contents)

### `.gitignore`: quotes and `[ ]` don't mean what they look like
[↑ Back to contents](#contents)
`Gotcha · Git · 2026-11-14` · criteria 1, 4

**Symptom** — `"[AI GEN] fetch_rss.py"` was in `.gitignore` but the file wasn't ignored.

**What was actually wrong** — two things:
1. **Quotes are literal** in `.gitignore`. Git looked for a file whose name starts with `"`.
2. **`[...]` is pattern syntax** meaning "any one of these characters". `[AI GEN]` matches a single character (A, I, space, G, E or N), not the text "[AI GEN]".

**Why it was misleading** — it **fails silently**. Nothing errors; the file just isn't ignored. Quoting names with spaces is correct in PowerShell, so it looks right.

**Fix** — no quotes; escape the brackets with backslashes:
```
\[AI GEN\]*
```
Spaces inside a name are fine as-is.

**It happened again on 2026-11-24.** `.gitignore` had the quoted lines back. It now lists the two files one by one, in the escaped form:
```
\[AI GEN\] fetch_rss.py
\[AI GEN\] fetch_youtube.py
```
`[AI GEN] insert_posts.py` is deliberately **not** ignored.

**Rule for next time**
- `.gitignore` uses **glob patterns**, not shell syntax. `*`, `?`, `[ ]` and `!` are special; escape them with `\` to mean the literal character.
- Check that a rule works: `git check-ignore -v "<filename>"` prints the matching rule, or nothing.
- Avoid spaces and brackets in filenames — they're legal but annoying everywhere.

**Concept** — glob patterns.

---

### `.gitignore` doesn't untrack files already committed
[↑ Back to contents](#contents)
`Gotcha · Git · 2026-11-14` · criteria 2, 4

**Symptom** — after adding the `[AI GEN]` files to `.gitignore`, Git still tracked them and they were still on GitHub.

**What was actually wrong** — `.gitignore` only affects files Git **isn't already tracking**. Both files were in the first commit, which had already been pushed.

**Fix**
```powershell
git rm --cached "[AI GEN] fetch_rss.py" "[AI GEN] fetch_youtube.py"
git commit -m "Stop tracking AI-generated reference files"
git push
```
`--cached` removes the files from Git only and keeps them on disk.

**Rule for next time**
- **Set up `.gitignore` before the first `git add .`**, and read `git status` before every commit.
- Old versions stay in history after untracking. Harmless for reference code. **For a secret (e.g. `.env`) it's an emergency** — rotate the secret immediately, because removing it from history doesn't un-leak it.

**Concept** — tracked vs untracked files; Git history is permanent.

---

## 9. Data & sources
[↑ Back to contents](#contents)

### Guessing RSS feed URLs
[↑ Back to contents](#contents)
`Wrong assumption · RSS · 2026-09-23` · criteria 2, 3

**Symptom** — adding `/feed/` to a site's URL failed on 4 of 5 sites tried. Several feeds listed in online directories were dead, redirected somewhere unrelated, or wrong.

**What was actually wrong** — `/feed/` is only a WordPress convention. Sites put their feeds anywhere, and domains get sold (SportsPickle's feed now redirects to an unrelated game site).

**Fix / Rule for next time** — find the feed from the homepage's `<link rel="alternate" type="application/rss+xml">` tag. Fetch and inspect every feed yourself; don't trust directory listings. Follow redirects, then check that what comes back is RSS from the expected publisher.

---

### "Three tiers" of content depth
[↑ Back to contents](#contents)
`Wrong assumption · RSS / schema · 2026-10-01` · criterion 3

**What we thought** — feeds would come in three depths: full text, summary + link, title only. That would have meant three card layouts and possibly a separate summary column.

**What was true** — after actually parsing the feeds (not eyeballing them), 4 of 5 sources give **full text** in `content[0].value`, and Reductress gives **title only on every item**. The middle tier doesn't exist among the chosen sources.

**Consequence** — one nullable `body` column; two card layouts.

**Rule for next time** — **measure the real data before designing around it.** Parse it with code; don't infer structure from a few samples viewed in a browser.

---

### ClickHole cruder than its headlines suggested
[↑ Back to contents](#contents)
`Wrong assumption · Content safety · 2026-10-01` · criterion 3

**What we thought** — from sampling headlines, ClickHole looked like a clean, absurdist Tier-1 source.

**What was true** — the first full parse showed explicit sexual references, sex-offender and pornography jokes, and body horror in the article bodies.

**Consequence** — the content-safety filter, planned for YouTube only, must also cover RSS text. ClickHole stays only behind that filter (or gets dropped).

**Rule for next time** — vet sources on **full article bodies**, not headlines. A public, unmoderated site inherits whatever its sources publish.

---

### Stale cache of normalized output
[↑ Back to contents](#contents)
`Gotcha · Pipeline · 2026-10-01` · criteria 1, 3

**Symptom** — in the reference script (`[AI GEN] fetch_rss.py`), editing `normalize_entry` to add a field had **no visible effect**.

**What was actually wrong** — the script cached the **normalized** output. On re-runs it loaded the old cached file and never ran the new normalization. You had to delete the cache and re-fetch all five feeds.

**Why it was misleading** — no error; the change just silently didn't appear.

**Fix** — the two-stage design in `fetch_rss.py`: cache the **raw** response (stage 1), always re-run normalization from it (stage 2). Schema changes now cost no HTTP requests.

**Rule for next time** — cache the *expensive, stable* step (network fetch), never the *cheap, changing* step (your own processing).

---

### "Raw feed output can't be saved as JSON"
[↑ Back to contents](#contents)
`Wrong assumption · Pipeline · 2026-10-01` · criteria 3, 4

**What we thought** — feedparser's raw output couldn't be stored as JSON, which was given as the reason to normalize immediately.

**What was true** — it can. Its date fields (`struct_time`) are a subclass of `tuple`, so they serialize as arrays. The only exception is a malformed feed's `bozo_exception` key, which needs dropping or `json.dump(..., default=str)`.

**Consequence** — "store raw, normalize later" became possible, and it's what the two-stage pipeline does.

**Rule for next time** — check "can't be done" claims with a 2-line test before designing around them. The real reason to normalize is **downstream simplicity** (every later stage sees one shape), not serialization.

---

## 10. Database
[↑ Back to contents](#contents)

### ★ `""` vs NULL under a UNIQUE constraint
[↑ Back to contents](#contents)
`Gotcha · Database / schema · 2026-11-18` · criteria 1, 4 — *caught in review before it happened*

**Symptom (would have been)** — no error at all. Some posts would just never appear in the database, and the row count would come up short with nothing in the output explaining why.

**What is actually wrong** — both normalize functions default missing values to an empty string, e.g. `entry.get("link", "")`. In SQL, `""` and `NULL` are **different things**:
- `NULL` means "no value". Under `UNIQUE (url)`, any number of NULLs are allowed, because Postgres never treats two NULLs as equal.
- `""` is a real value — a string that happens to be empty. Under `UNIQUE (url)`, the **second** post with `url = ""` is a duplicate of the first.

Combined with `ON CONFLICT (url) DO NOTHING` (A5), that duplicate isn't rejected with an error — it's **silently skipped**. Any two posts with no link: one vanishes.

**Why it's misleading** — in Python, `""` and `None` both feel like "nothing", and `"" or None` style code treats them alike. The difference only matters once the value reaches the database, and `DO NOTHING` hides the consequence. The same mix-up affects `body`: Reductress items would store `""` instead of NULL, so "has no body" would need two checks (`body IS NULL OR body = ''`) instead of one.

**How we found it** — reviewing the normalize functions against the planned `UNIQUE (url)` constraint while writing the schema.

**Fix** — in Phase D (or the normalize step), convert missing values to `None` in Python. psycopg sends `None` as SQL `NULL`.

**Rule for next time**
- **Pick one representation of "missing" and use NULL in the database.** Don't let `""` stand in for "no value".
- Whenever a column is `UNIQUE`, ask: *what value does a row get when this field is missing — and could two rows get the same one?*
- `ON CONFLICT DO NOTHING` makes data loss silent. After inserting, compare the row count to the item count (Phase E).

**Concept** — NULL in SQL (three-valued logic: `NULL = NULL` is not true). See glossary.

---

### ★ Closing the connection without committing silently discards every insert
[↑ Back to contents](#contents)
`Gotcha · Database / psycopg · 2026-11-24` · criteria 1, 2, 4 — *caught in review before it happened*

**Symptom (would have been)** — the script runs to the end with no error, but the `posts` table is still empty. Running it again shows the same thing.

**What was actually wrong** — an early draft of `insert_posts.py` connected and closed like this:
```python
connection = psycopg.connect(DATABASE_URL)
cur = connection.cursor()
cur.executemany(sql, combined_items)
connection.close()
```
- Every INSERT runs inside a **transaction**, and its changes stay **pending** until they're **committed** (made permanent).
- psycopg doesn't commit on its own. `close()` only closes the connection.
- When a connection closes with uncommitted changes, Postgres assumes something went wrong and **rolls them back**, which means it throws them away.

**Why it's misleading**
- No error appears at all, because closing a connection is a normal, successful action.
- The sample code it was copied from **did** work. That sample used `with psycopg.connect(...) as conn:`, which commits automatically when the block ends. The commit was hidden, so dropping the `with` dropped the commit without any visible sign.

**How we found it** — reviewing the draft before running it, and asking "where does this get saved?"

**Fix** — either of these:

| Option | Commit | Close |
|---|---|---|
| `with psycopg.connect(...) as conn:` (**used**) | automatic when the block ends without an error | automatic |
| No `with` | call `connection.commit()` yourself, before `close()` | call `connection.close()` yourself |

The final script also wraps the loop in `with conn.transaction():`, which commits when that block ends.

**Rule for next time**
- **Writes aren't saved until something commits them.** For every script that changes the database, be able to point at the line or block that commits.
- Prefer `with` blocks for connections. They commit, roll back on error and close, even if the script crashes halfway.
- After any write script, check the result in the database itself (Phase E): count the rows, don't just trust "no error".
- This applies to almost every database library, not just psycopg. For example, Python's `sqlite3` behaves the same way.

**Concept** — transactions, commit and rollback. See glossary.

---

### psycopg's docs never say "how to make a savepoint", because it calls them nested transactions
[↑ Back to contents](#contents)
`Gotcha · Database / psycopg · 2026-11-24` · criteria 2, 4, 5

**Symptom** — we decided on a savepoint per post in Phase D, so one bad post would be skipped instead of stopping the whole insert. Reading psycopg's documentation gave no obvious way to create one. There's no "Savepoints" heading and no `savepoint()` method. The working code used `with conn.transaction():`, and it wasn't clear where that came from, because the original reference script never used it.

**What was actually wrong** — nothing was missing. psycopg 3 doesn't have a separate savepoint command. It uses **one** method, `conn.transaction()`, and what it does depends on where it's written:
- **Not inside another transaction block:** it starts a real transaction. It commits when the block ends normally and rolls back if an error comes out.
- **Nested inside another one:** it creates a **savepoint**. If an error comes out, only that inner block's work is undone.

The only place the docs say this is one sentence on the transactions page (https://www.psycopg.org/psycopg3/docs/basic/transactions.html, under "Transaction contexts"): nested blocks are implemented with `SAVEPOINT`.

**Why it was misleading**
- We were looking for the word "savepoint", and the docs organise this around the word "transaction".
- The original reference script didn't need it. It relied on the **hidden** transaction that `with psycopg.connect(...)` creates, so `transaction()` appeared from nowhere when the plan changed.

**How we found it** — by knowing the database concept first. `SAVEPOINT` is a standard SQL command. Searching the docs for the word "savepoint", rather than reading the headings, lands straight on that sentence.

**Fix** — the shape used in `insert_posts.py`:
```
with psycopg.connect(...) as conn:
    with conn.cursor() as cur:
        with conn.transaction():            # outer: the real transaction, commits at the end
            for post in posts:
                try:
                    with conn.transaction():  # inner: a savepoint, one per post
                        cur.execute(sql, post)
                except psycopg.errors.IntegrityError as e:
                    print(...)                # this post was undone; carry on
```
The `try` must sit **outside** the inner `with`. The error has to leave the inner block first, because that's the moment psycopg rolls back to the savepoint. If the error is caught inside the inner block, psycopg never sees it and no rollback happens.

**Rule for next time**
- **Name the concept first, then search `<library> <concept>`**, or search the docs for the word itself. Don't expect a heading that matches your question.
- Tutorial pages (`/basic/`) teach one idea at a time. Reference pages (`/api/`) list every method. Look in both.
- When a library hides something (like `with connect` committing for you), find out what it's hiding. It'll come back the moment you need control over it.

**Concept** — transactions, savepoints, commit and rollback. Under the hood, psycopg sends the plain SQL commands `SAVEPOINT name`, `ROLLBACK TO SAVEPOINT name` and `RELEASE SAVEPOINT name`. Before psycopg 3, people wrote these commands themselves. See glossary.

---

## 11. Design decisions
[↑ Back to contents](#contents)

### ★ Sorting the feed by `published_at`
[↑ Back to contents](#contents)
`Reversed decision · Database / feed · 2026-10-07` · criteria 3, 4

**What we planned** — sort the feed newest-first by `published_at` and drop the idea of a score. Simple, and Instagram-like.

**What the data showed** — RSS articles are days old, but YouTube search returns videos that are 1–3 years old. Sorted chronologically, all 10 videos landed at positions 58–67: **the bottom of the feed, no mixing at all.**

**Why it wasn't obvious** — "newest first" sounds neutral, but it silently assumes every source publishes on the same timescale.

**Decision now** — a precomputed `feed_position`, assigned by a reshuffle step that allows at most 4 consecutive items from the same source type (REFERENCE §7). `published_at` is kept for display only.

**Rule for next time** — when mixing sources, check each source's distribution (dates, counts, lengths) before choosing a sort key or ratio.

---

### ★ Tag-based political filter would have deleted good articles
[↑ Back to contents](#contents)
`Reversed decision · Content policy · 2026-10-07` · criteria 3, 5

**What we planned** — two-pass filtering: a cheap first pass on RSS `<category>` tags, then an LLM classifier for whatever the tags didn't settle. Tags would also be stored (`categories` column).

**What the data showed**
- 89% of RSS tags and 95% of YouTube tags appear **exactly once** — freeform keywords, not categories.
- The two sources share **1 tag out of 266**.
- Some "tags" aren't categories at all: `'Vol 62: Issue 39'` (The Onion's print issue), `'htmain'` (an internal Hard Times marker).
- **Decisive:** a tag filter would have flagged 17 of 57 RSS items, nearly all false positives — ClickHole tags *everything* `'News'`, so 13 compliant absurdist articles would have been wrongly deleted.

**Decision now** — the LLM classifier does 100% of the filtering. `categories` isn't stored (A3); tags remain in the raw files if ever needed.

**Rule for next time** — a cheap filter that's wrong is worse than no filter. **Measure a filter's false positives on real data before trusting it.**

---

### Content policy "no real names" was too broad
[↑ Back to contents](#contents)
`Reversed decision · Content policy · 2026-09-23` · criterion 3

**What we wrote** — "No real names, no real events."

**What was wrong** — that rule disqualifies almost all culture/tech/sports satire, which is built on real referents (gaming satire needs Nintendo, music satire needs real bands).

**Decision now** — real people are only out as subjects of **political or economic** stories, which collapses into the topic rule (REFERENCE §3).

**Rule for next time** — test a rule against real examples of the content you *want*, not only the content you want to exclude.

---

### YouTube share too low for the mixing rule
[↑ Back to contents](#contents)
`Wrong assumption · Feed ordering · 2026-10-07` · criterion 3

**What was wrong** — "at most 4 RSS in a row" mathematically needs YouTube to be **≥ 20%** of posts. With 57 RSS and 10 videos (14.9%), 15 runs of RSS need 14 separators but only 10 videos exist, so the last ~13 RSS items would tail off unbroken.

**Fix** — raise YouTube results per run (`fetch_youtube.py` now requests 30 → ~34%).

**Rule for next time** — when a rule constrains a mix, work out the minimum ratio it needs and check the data meets it. The algorithm still needs a deliberate fallback for when one source runs dry.

---

## Glossary
[↑ Back to contents](#contents)

- **API:** a defined way for one program to ask another for data, instead of reading its web pages.
- **App Review (Meta/TikTok):** a manual approval process required before an app can use a platform's API beyond the developer's own test account. It often takes 2–4 weeks or more.
- **Arrow function:** JavaScript's short function syntax, e.g. `(x) => x + 1`. Like Python's `lambda x: x + 1`.
- **`assert`:** a Python statement that checks a condition. It does nothing if the condition is true, and crashes with `AssertionError` if it's false. Example: `assert constraint_check({"rss": 5, "youtube": 0}) == False`.
- **Attribute vs method:** a method does something and is called with brackets (`cur.execute(...)`). An attribute is a stored value read without brackets (`cur.rowcount`).
- **Auto-reload:** a development mode where the server watches project files and restarts itself whenever one is saved, so code changes show up without restarting by hand.
- **Backtracking:** an algorithm that tries a choice, and if it later leads to a dead end, undoes it and tries another. It's the opposite of greedy, which never goes back. It's slower and harder to write; the reshuffle avoids needing it by checking each pick is still finishable.
- **B-tree:** Postgres' default index type. It's a sorted tree, so it helps with both exact lookups and `ORDER BY`.
- **Build tool:** a program that turns the code you write (e.g. JSX) into files a browser can run, and usually runs a dev server too. Vite is one.
- **Cache:** a saved copy of an expensive result, reused instead of repeated.
- **Callback:** a function you hand to something else, which then decides when and how often to call it. Sometimes later (`addEventListener`, `.then`), sometimes immediately (`forEach`, `map`).
- **Candidate key:** a column whose values uniquely identify each row. A table can have several. One is chosen as the primary key, and the others are marked `UNIQUE`. `url` is a candidate key for `posts`.
- **CHECK constraint:** a rule every row must pass, such as `CHECK (type IN ('text','video','image'))`. An insert that breaks it fails with an error. It's written on one column if it involves only that column, or at the bottom of the table if it involves several. "If A then B" is written as `NOT A OR B`.
- **Cleanup function:** a function an effect may return. React calls it before running the effect again, or when the component is removed.
- **Closure:** a function remembers the variables from the place where it was created, and keeps using them later, even after that code has finished running.
- **Commit / rollback:** a commit makes a transaction's pending changes permanent. A rollback throws them away. Closing a psycopg connection without committing throws every insert away, with no error. A `with` block commits automatically when it ends normally.
- **Component (React):** a JavaScript function that returns a piece of the page, e.g. one post card.
- **Connection pool:** a set of database connections kept open and reused between requests, instead of opening a new one each time.
- **Connection pooler:** a middleman server that shares a few real database connections between many programs. Supabase's Session pooler also works on networks without IPv6.
- **Constant (Python):** a variable meant never to change, written in ALL CAPS by convention, e.g. `MAX_RUN = 4`. Python doesn't enforce it. Using one avoids a **magic number**: an unexplained number repeated in the code.
- **CORS:** a browser rule that blocks a web page from calling a backend at a different address unless the backend says it's allowed.
- **Create React App (CRA):** the old official tool for starting React projects, no longer maintained; replaced by tools like Vite.
- **Cron job:** a task a server runs automatically at set times, such as every few hours.
- **CRUD:** Create, Read, Update, Delete: the four kinds of data operation. HTTP methods map onto them (GET = Read, POST = Create, PUT/PATCH = Update, DELETE = Delete).
- **Cursor pagination:** loading pages by asking for "the 20 items after this one" instead of "skip the first N." It scales better than `OFFSET`.
- **DataError vs IntegrityError (psycopg):** two families of database error. An **IntegrityError** means the value is fine but a table rule rejects it, for example a CHECK, NOT NULL, UNIQUE or foreign key failure. A **DataError** means the value itself is broken, for example a date Postgres can't read or a number too large for its column.
- **DB-API (PEP 249):** the standard every Python database library follows, including psycopg and `sqlite3`. It's why they all have `connect`, `cursor`, `execute`, `fetchone` and `rowcount`.
- **Debug line:** a temporary line on the page that shows the current state values, used to see what each experiment did.
- **Decorator:** a line starting with `@` above a function, which registers or wraps that function. `@app.get("/posts")` tells FastAPI to run the function when `/posts` is visited.
- **Deep vs shallow copy:** a shallow copy (`d.copy()`) makes a new outer dict or list, but shares the objects inside it with the original, so changing an inner list changes both. A deep copy (`copy.deepcopy(d)`) copies everything inside too, so the two are fully separate.
- **Destructuring (JavaScript):** unpacking values into separate variables, e.g. `const [a, b] = list`. Like Python's `a, b = some_tuple`.
- **DOMParser:** the browser's built-in HTML reader. It turns an HTML string into elements in memory without running anything in it.
- **Dynamic programming:** a technique for finding the best answer (or counting all answers) by solving smaller versions of a problem first and storing their results so they're never recomputed. Overkill for the reshuffle, which only needs any valid order.
- **Edge case:** an input at the extremes, where code most often breaks: empty, zero, exactly on a limit, one past it, a tie, or a single item.
- **Embedding:** a list of numbers that represents the meaning of a piece of text, so texts with similar meanings have similar numbers.
- **Encoding:** the rule for turning characters into bytes in a file. UTF-8 handles every character; Windows' older default, cp1252, doesn't.
- **Endpoint:** one URL plus the function that answers it, e.g. `GET /posts` → the function that returns posts.
- **Environment variable:** a named setting held in a terminal's memory and passed to every program started from it. `.env` files are one way to set them. A terminal may already hold one, and `load_dotenv()` won't overwrite it by default.
- **Error boundary (React):** an optional component that catches a crash in the components inside it and shows a fallback instead of a blank page.
- **Execution policy (PowerShell):** a Windows setting that decides whether PowerShell may run script files (`.ps1`). The default, `Restricted`, blocks them all. `RemoteSigned` allows your own scripts and blocks unsigned downloaded ones.
- **Expression vs statement:** an expression produces a value (`posts.length`, `x ? 1 : 2`); a statement does something but produces no value (`if`, `for`, `let`). JSX's `{ }` only accepts expressions.
- **Fast Refresh:** React's hot reload in Vite. Saving a file swaps in the new code without resetting the components' state.
- **FastAPI:** a Python library for building the backend. It handles requests like `GET /posts?page=2`, queries the database, and returns JSON.
- **`fetch` (JavaScript):** the browser's built-in function for sending an HTTP request from code and getting the response back.
- **File watcher:** a program that notices when files change on disk and reacts, e.g. by restarting the server. WatchFiles is the one FastAPI's auto-reload uses.
- **Fixture (pytest):** a ready-made helper pytest passes into a test when the test lists its name as a parameter, e.g. `capsys`, which captures printed output.
- **Fragment (React):** `<> ... </>`, an invisible wrapper that lets a component return several elements as one.
- **Glob pattern:** wildcard syntax for matching file names, such as `*`, `?` and `[abc]`. `.gitignore` uses it. Put `\` in front of a special character to mean it literally.
- **Global Python vs venv Python:** the global Python is installed once for the whole computer. A venv's Python is the project's own. Which one runs depends on the interpreter selected in VS Code or the terminal; a traceback's file paths reveal which it was.
- **Greedy algorithm:** an algorithm that builds a result one step at a time, at each step picking the option that looks best by a simple measure, and never revisiting a pick. A **randomised greedy** algorithm makes the best-looking option more likely rather than certain; the reshuffle does this, favouring bigger piles. With a **feasibility check**, it also refuses any choice that would make finishing impossible. The reshuffle uses this.
- **Hashing:** turning a key into a number with a fixed formula, then using that number to jump straight to a storage slot. It's why `key in some_dict` is fast whatever the dict's size, while `x in some_list` checks items one by one. Postgres has hash indexes based on the same idea, but its default index type is a B-tree.
- **Header:** extra information sent along with a web request, such as the User-Agent.
- **HMR (hot module replacement):** Vite swapping in edited code on save without a full page reload.
- **Hook:** a React function whose name starts with `use` (`useState`, `useEffect`). Hooks can only be called inside a component.
- **HTML attribute:** a setting written inside an HTML tag, like `href` in `<a href="...">` or `src` in `<iframe src="...">`. Not the same as a Python attribute (see "Attribute vs method").
- **HTTP:** the request-and-response system the web runs on. A browser (or code) sends a request like `GET /posts?page=1`, and a server sends back a response.
- **HTTP 422:** the error code FastAPI returns when a request has the wrong shape, e.g. `?page=abc` for an `int`.
- **HTTP method:** the kind of web request. GET asks for data; POST sends new data; DELETE removes something.
- **Idempotent:** an operation that leaves the same result whether it runs once or many times. `INSERT ... ON CONFLICT DO NOTHING` makes ingestion idempotent.
- **`if __name__ == "__main__":`:** code under this line runs only when the file is run directly, not when another file imports it. It lets a file be both a runnable script and an importable module, e.g. for tests.
- **Imperative vs declarative:** imperative code says each step to change the page (find this element, change its text). Declarative code describes what the page should look like for the current data, and a library like React works out the steps.
- **Index:** a sorted lookup the database keeps so it can find rows quickly, like the index at the back of a textbook. It's a separate object from the table, created with `CREATE INDEX`. `UNIQUE` and `PRIMARY KEY` create one automatically. Every insert has to update every index, so each one slows writes down a little. Not the same as a Python list index, which is just a position number.
- **`innerHTML`:** the HTML inside an element, as text. Setting it to `""` empties the element.
- **IntersectionObserver:** a browser tool that calls a function when a watched element comes into view or leaves it. Used for infinite scroll.
- **IPv6:** a newer kind of internet address. Many home and university networks still only support the older IPv4.
- **JSON:** a simple text format for data, readable by both Python and JavaScript.
- **JSX:** HTML-like tags written inside JavaScript, with `{ }` to insert values.
- **libpq:** Postgres's own C library for talking to a Postgres server. psycopg is built on it. `psycopg[binary]` bundles a copy, so nothing else needs installing.
- **LLM:** large language model, an AI that reads and writes text, such as Claude or GPT.
- **Localhost / 127.0.0.1:** the address that means "this computer". A server on it can only be reached from your own machine.
- **LTS (long-term support):** a version of a tool that gets bug and security fixes for a long time. The safe default choice.
- **`.map` (JavaScript):** builds a new array by running a function on each item, e.g. turning a list of posts into a list of `<PostCard>` tags.
- **Middleware:** code that runs on every request and response, around the endpoint functions. FastAPI's `CORSMiddleware` adds the CORS header to every answer.
- **Mount (React):** when a component is placed on the page for the first time. Its opposite, **unmount**, is when React takes a component off the page because the component above it no longer includes it in its JSX (e.g. a ternary switching to `null`). React runs the component's cleanups then. Closing the browser tab just stops everything; no cleanups run.
- **Named placeholder:** a placeholder like `%(title)s`. psycopg fills it by looking up the key `"title"` in the dict you pass. Compare `%s`, which is filled by position from a tuple or list. A missing key raises `KeyError`.
- **Natural key:** an identifier taken from the data itself, such as a `url`. Compare surrogate key.
- **Next.js:** a framework built on React that adds its own server, so it acts as both frontend and backend.
- **Node.js:** a program that runs JavaScript outside the browser. React's tools need it.
- **`node_modules`:** the folder where npm installs a project's packages, the JavaScript equivalent of `venv`.
- **Normalization (data):** converting data from many differently formatted sources into one consistent shape. Not the same as database normalization in CSC343.
- **NoSQL:** databases that don't use SQL tables, such as Firestore.
- **npm:** Node's package installer, the JavaScript equivalent of pip.
- **NULL:** SQL's marker for "no value." It's not the same as `""` or `0`. NULL is never equal to anything, even another NULL, which is why `UNIQUE` allows many NULLs. Test for it with `IS NULL`, not `= NULL`. psycopg turns Python's `None` into NULL.
- **`null` vs `undefined`:** JavaScript's two "nothing" values. `undefined` means never given a value; `null` means deliberately empty. Python has only `None`.
- **Object (JavaScript):** JavaScript's version of a Python dict: keys with values, read as `data.posts` or `data["posts"]`.
- **Origin:** a website's scheme + address + port, e.g. `http://localhost:5173`. Two addresses that differ in any of the three are different origins.
- **ORM:** Object-Relational Mapper, such as SQLAlchemy. Python classes stand in for tables, and the library writes the SQL.
- **`package-lock.json`:** the file npm writes recording the exact version of every installed package, so a reinstall gets the same ones. Commit it.
- **Parallel lists:** two lists where items at the same position belong together, e.g. `["youtube", "rss"]` and `[30, 57]`. Nothing links them except their order, so they must be built in the same order. `random.choices(options, weights=...)` takes its options and weights this way.
- **Parameter vs argument:** the parameter is the name in a function's definition (`(page) =>`); the argument is the value passed in when calling it (`API_URL(2)`).
- **Parametrize (pytest):** `@pytest.mark.parametrize` runs one test function once per input in a list, as separate named tests.
- **Parsing:** turning text in a known format into a usable data structure, e.g. JSON text into a JavaScript object with `response.json()`.
- **Path (URL):** the part of a web address after the server name, e.g. `/posts` in `http://127.0.0.1:8000/posts?page=2`.
- **Pigeonhole principle:** if more items go into holes than the holes can hold, some hole must overflow. Example: 57 articles can't fit into 31 gaps of 4 if 57 > 124. It's the basis of the reshuffle's feasibility formula.
- **Port:** a numbered door on a computer that one program listens on, e.g. 8000 for the dev server. It's the `:8000` in a URL.
- **Primary key:** the column chosen as each row's official identifier. It must be unique, never empty, and should never change.
- **Productive failure:** a learning approach where you attempt a problem and fail before being shown the solution, which tends to give deeper understanding. It's the idea behind this project's "tree of paths" hints.
- **Projection (SQL):** choosing which columns a query returns, by naming them in `SELECT` instead of using `SELECT *`.
- **Promise (JavaScript):** an IOU for a value that will arrive later, e.g. what `fetch` returns. `.then(fn)` runs `fn` when the value arrives.
- **Props (React):** the inputs passed into a component, like a function's arguments.
- **Pydantic:** the Python library FastAPI uses to check data against type annotations and shape the JSON it returns.
- **Query parameter:** a `name=value` pair after the `?` in a URL, e.g. `page=2`.
- **Race condition:** a bug where the result depends on which of two overlapping tasks finishes first. Examples: two runs both checking "does this url exist?" before either inserts; two page requests answering in the wrong order.
- **React:** a JavaScript library for building web pages out of reusable components.
- **Redirect:** a website's response saying "this has moved, go here instead."
- **Ref (React):** an object made by `useRef`, whose `.current` holds something that should survive redraws without causing one, most often a real element from the page.
- **Relative vs absolute path:** `venv` is relative (it means "`venv` inside the current folder"). `C:\Users\khush\...\build#1\venv` is absolute (it means one exact place). Code comparing paths often treats the two as different even when they point to the same folder.
- **Row factory (psycopg):** the function psycopg uses to build each row it returns. The default gives tuples; `dict_row` gives dicts keyed by column name.
- **`rowcount`:** an attribute on a cursor that holds the number of rows the last `execute()` affected. For an INSERT with `ON CONFLICT DO NOTHING`, it's 1 if the row went in and 0 if it was skipped. It's `-1` when nothing applies.
- **RSS:** a format websites use to publish a list of their latest articles for programs to read.
- **Satire vs disinformation:** satire is fake content meant to be funny, which everyone is meant to recognise as fake. Disinformation is fake content presented as real in order to deceive.
- **Savepoint:** a marker inside a transaction that lets you undo back to that point without undoing the whole transaction. In psycopg 3 you create one by nesting `with conn.transaction():` inside another. In plain SQL it's `SAVEPOINT name` / `ROLLBACK TO SAVEPOINT name` / `RELEASE SAVEPOINT name`.
- **Schema:** the definition of a database's tables, columns, types and rules.
- **Scope:** where a variable exists. A variable or parameter made inside a function is **local**: it exists only inside that function (in fact, only during that one call), and is separate from any variable with the same name elsewhere.
- **Sentinel:** an invisible element placed after the last item of a list, whose appearance on screen signals "load more".
- **Side effect:** anything a function does besides working out its return value, e.g. sending a request or changing something outside itself.
- **SQL injection:** an attack where data (such as an article title) is pasted into SQL text and gets run as SQL. Prevented by passing values separately with `%s` placeholders.
- **SQLSTATE:** the 5-character code Postgres attaches to every error. The first two characters give the family: `23` is integrity constraint violations, `22` is data exceptions. psycopg turns each family into a Python error class.
- **State (React):** data a component remembers; when it changes, React redraws that part of the page.
- **StrictMode:** a React development-only mode, switched on in `main.jsx`, that draws each component twice (and runs effects twice) to expose code with side effects in the wrong place.
- **Stub:** a function that exists but does nothing yet (e.g. its body is `pass`). It lets you write the code that calls it first, to discover what it must take and return.
- **Surrogate key:** a made-up identifier with no other meaning, such as `id BIGSERIAL`. Compare natural key.
- **Template literal (JavaScript):** a string in backticks where `${...}` inserts a value, e.g. `` `page=${page}` ``. Like a Python f-string.
- **Ternary operator:** `condition ? a : b`, an if/else that produces a value: `a` if the condition is true, otherwise `b`. Python's version is `a if condition else b`.
- **Transaction:** a group of database changes that are saved together or not at all. After an error inside one, Postgres refuses further statements until it's undone (rolled back). In psycopg 3, `with conn.transaction():` starts one explicitly. `with psycopg.connect(...)` also creates one, hidden.
- **Type annotation:** a note in a `def` line saying what types go in and come out, e.g. `def f(x: dict) -> int:`. Python doesn't check or enforce them; they help readers and let VS Code catch mistakes.
- **Unit test:** a small check that one function, on its own, gives the expected answer for a hand-picked input. `pytest` is the standard Python tool for running many of them at once.
- **`useEffect` (React):** runs code after a component appears on screen. With `[]` as the second argument, it runs only once.
- **User-Agent:** a header naming the program making a web request.
- **UUID:** a long random identifier (such as `a3f1c9e2-7b4d-...`) that separate computers can generate without coordinating. Useful for systems with many writers; not needed here.
- **Uvicorn:** the server program that listens for web requests and passes them to FastAPI.
- **Virtual environment (venv):** a project's own private copy of Python and its packages, so different projects don't interfere. It's tied to the folder it was created in.
- **Vite:** a tool that creates a React project and runs a dev server that reloads on save.
- **WebSocket:** a connection between browser and server that stays open, so either side can send messages at any time. Vite uses one to push code changes into the page.
- **XSS (cross-site scripting):** an attack where text from somewhere else is inserted into a page as HTML and runs as code. Avoided by never inserting outside HTML as HTML.
