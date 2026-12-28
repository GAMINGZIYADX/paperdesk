# Paperdesk

Paperdesk finds computer science papers on arXiv. You can browse and search a local library of every CS paper since 2024 (more than 460,000) plus older surveys, or describe what you're working on and get up to six papers that fit, with a short explanation of what each one adds.

It runs on your own PC. Written answers come from a local model through [Ollama](https://ollama.com), so there's no account or API key.

![The Paperdesk window: fields on the left, papers in the middle, and Ask for sources on the right](docs/screenshot.png)

## What it does

- **Browse by field.** There are 16 arXiv categories, from AI and databases to security and robotics. You can show surveys only.
- **Search.** It looks through titles, abstracts and authors, sorted by best match or newest.
- **Ask for sources.** Describe a topic in your own words. Paperdesk picks the search terms, searches arXiv and your library, drops papers that don't fit, and writes an answer with numbered citations.
- **Save and cite.** Keep a saved list, and copy any paper's citation as BibTeX.
- **Host it for others.** One button lets people on your network use it from their own browser, each with their own saved list.

## Set it up on Windows

You need [Python 3](https://www.python.org/downloads/) with **Add python.exe to PATH** ticked during setup. Paperdesk is developed on Windows 11 with Python 3.11.

1. Get the code:
   ```
   git clone https://github.com/GAMINGZIYADX/paperdesk.git
   ```
2. Open the `paperdesk` folder and double-click `install.bat`. It installs what Paperdesk needs into a `.venv` folder and adds Paperdesk to your desktop and Start menu.
3. Open **Paperdesk** from the desktop or Start menu.

The first papers appear within seconds. Paperdesk then downloads the rest of the library in the background, which takes roughly 30 to 60 minutes and 1.3 GB of disk space. You can use it meanwhile, and if you close it, it carries on from the same month next time. To download less, or go further back, set `PAPERS_SINCE` (see [Settings](#settings)).

If you move the folder, delete `.venv` and run `install.bat` again.

### Use it in a browser instead

Run `run.bat` on Windows, or `./run.sh` on macOS and Linux, then open http://127.0.0.1:5000. The separate app window is Windows only. The macOS and Linux script hasn't been tested on those systems.

## Set up written answers

Browsing, searching and **Sources only** work without this step.

1. Install [Ollama](https://ollama.com/download). Paperdesk starts it when you ask a question, and it stays on after you close Paperdesk.
2. Download a chat model:
   ```
   ollama pull qwen3:14b
   ```

`qwen3:14b` is a 9.3 GB download and used about 9 GB of graphics memory in testing. Models around 2B were noticeably worse at this job: `gemma2:2b`, for example, often kept papers that had nothing to do with the question.

Paperdesk uses the first chat model Ollama lists, which is usually the one you installed last. To choose another, set `OLLAMA_MODEL` (see [Settings](#settings)).

## Ask for sources

How you ask changes what you get:

| You ask | You get |
|---|---|
| "I want to understand vector databases" | Surveys of any age first, then other papers |
| "Latest papers on robot grasping" | Newest first |
| "Papers on speculative decoding with tree-structured drafts" | Only papers on that exact topic, best match first |
| "Any newer ones?" | A follow-up on your last question |

If nothing fits, it says so and doesn't list loosely related papers.

**Sources only** skips the model and lists papers that match your own words. It's faster, but it needs technical terms: "quantization" works, while "making big models fit on my laptop" probably won't.

Written answers are based on abstracts, not full papers, and can miss or misdescribe a paper. Check the paper before you cite it.

## Host it for others

1. Choose **Start hosting**.
2. If Windows asks about the firewall, allow private networks only.
3. Give people the address it shows, such as `http://192.168.1.20:5000`. They need to be on the same network.

Select the button again to see who's online, name or block a device, or stop hosting. Hosting is off each time you open Paperdesk, and it stops when you close it.

Before you host:

- **There are no passwords, and the connection isn't encrypted.** Only host on a network you trust, and don't open the port to the internet.
- **A saved list belongs to a browser, not a person.** Clearing cookies or switching browsers starts a new list.
- **Blocking isn't airtight.** It goes by browser and network address, so someone who changes both can get back in.
- **You can see** each visitor's device type, network address, last visit, and how many questions they've asked and papers they've saved. The panel doesn't show what they asked.

## Settings

To change a setting, create a file named `.env` next to `app.py` with one setting per line, then reopen Paperdesk:

```
OLLAMA_MODEL=qwen3:14b
PAPERS_SINCE=2020
```

Git ignores this file. Environment variables with the same names also work, and win if both are set.

| Variable | Default | What it does |
|---|---|---|
| `OLLAMA_MODEL` | The first chat model Ollama lists | The model that picks search terms, checks papers and writes answers |
| `OLLAMA_URL` | `http://127.0.0.1:11434` | Where Ollama is running |
| `PAPERS_SINCE` | `2024` | The first year to download in full. `2026` is quicker and smaller. Older surveys are included either way. Raising it later doesn't remove papers you already have. |
| `PORT` | `5000` | The port Paperdesk uses |

## Your data

- **Stored on your PC:** papers, saved lists and the visitor list are in `papers.db`, next to `app.py`. Git ignores this file because it holds visitors' network addresses. To back up your library, close Paperdesk and copy it, along with `papers.db-wal` if there is one. If you delete it, Paperdesk downloads the papers again, but saved lists are lost.
- **Sent to arXiv:** the search terms taken from your questions. The search box at the top only looks through your local library.
- **Sent to Ollama:** your question, the recent conversation and the abstracts. This stays on your PC unless you change `OLLAMA_URL`.
- **Loaded from Google Fonts:** the typeface, so Google sees a request when a page opens. Without a connection, Paperdesk uses a system font.

## If something goes wrong

| Problem | What to do |
|---|---|
| "Paperdesk is already running outside this window" | Close the `run.bat` window. If it isn't open, another program is using port 5000, so set `PORT` to another number. |
| "Ollama isn't running" or "Ollama didn't start" | Open Ollama yourself and check that `ollama list` shows a chat model. Until then, Paperdesk lists papers that match your exact words. |
| "Couldn't reach arXiv" | Check your connection. Paperdesk tries again every 10 minutes and each time it starts. |
| The first answer is slow | Ollama is loading the model. It stays loaded for 15 minutes after each question. |
| Another device can't connect | Check that it's on the same network, that hosting is on, and that Windows Firewall allows Python. If you allowed private networks only, your Wi-Fi also has to be set to **Private network** in Windows Settings > Network & internet. |
| The app doesn't open | Look in `%LOCALAPPDATA%\Paperdesk\paperdesk.log`. |

## How it works

When you ask a question, Paperdesk:

1. Has the model turn it into one to four technical keywords, each with up to three synonyms.
2. Searches arXiv and the local library. If you want to understand a topic, it also searches for surveys. If too few papers match, it drops the least important keywords and tries again.
3. Shows the model up to 20 titles and abstracts, and keeps at most six that fit.
4. Lists those papers, then has the model write the answer from their abstracts.

If the model isn't available, Paperdesk says so, matches your own words in place of steps 1 and 3, and skips the written answer.

arXiv asks for at most one request every 3 seconds, so requests wait their turn. Repeated searches are remembered for an hour. New papers are fetched when Paperdesk starts and every 6 hours after that, going back to two weeks before the last complete check, so it catches up if it was closed for a while.

| File | What's in it |
|---|---|
| `app.py` | The Flask server: arXiv, search, asking, saved lists and hosting |
| `desktop.py` | The Windows app window, using pywebview |
| `static/index.html` | The whole interface, with no build step |
| `install.bat` | Windows setup and shortcuts |
| `run.bat`, `run.sh` | Start the browser version |

Papers are stored in SQLite and searched with its built-in full-text index (FTS5).

## Credits

Thank you to arXiv for use of its open access interoperability. Paperdesk isn't affiliated with or endorsed by arXiv.

## License

[MIT](LICENSE). Papers and abstracts belong to their authors.
