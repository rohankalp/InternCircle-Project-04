# Web Scraper for Quotes

## Project Overview

I created this Python web scraper to practise sending HTTP requests, reading HTML and extracting information from a public practice website. It collects quotes, their authors and tags from `quotes.toscrape.com`.

The program follows the Next link to visit further pages. It saves the collected information in JSON and readable text files.

## Features

- Sends HTTP requests using the `requests` library.
- Uses a descriptive User-Agent header and a 10-second timeout.
- Checks failed HTTP responses with `raise_for_status()`.
- Uses BeautifulSoup selectors to extract quote text, author and tags.
- Follows the Next link until there are no more pages.
- Waits one second between page requests.
- Handles request errors and keeps any results already collected.
- Saves data in `quotes.json` and `quotes.txt`.
- Displays the quote count, most quoted author and most common tag.

## Website Used

Main source: https://quotes.toscrape.com/

This website is provided for practising web scraping. The project is limited to its public quote pages. It does not access login-only pages or collect personal account information.

## Requirements

- Python 3.10 or newer
- Internet connection
- `requests`
- `beautifulsoup4`

Install the required libraries:

```bash
python3 -m pip install -r requirements.txt
```

## How to Run

1. Extract this project ZIP.
2. Open the project folder in VS Code.
3. Open a terminal in that folder.
4. Install the libraries using the command above.
5. Run:

```bash
python3 scraper.py
```

6. When the program finishes, check `quotes.json` and `quotes.txt` in the same folder.

The two output files are included as starter files. They are populated with current results when the scraper is run successfully.

## Scraping Rules Followed

- Use only the public practice website named above.
- Send a descriptive User-Agent header.
- Set a request timeout.
- Check the HTTP response status.
- Wait one second between page requests.
- Do not scrape pages behind a login.
- Do not send repeated rapid requests.

## Project Files

- `scraper.py` - Main scraper program.
- `requirements.txt` - Required Python libraries.
- `quotes.json` - JSON output file created by the scraper.
- `quotes.txt` - Readable text output created by the scraper.
- `SOURCE_NOTE.txt` - Source selection and permission note.
- `TEST_CASES.md` - Testing checklist.
- `sample_run.txt` - Example of the messages printed by the program.
