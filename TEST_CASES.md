# Test Cases

| No. | Test | Expected result |
|---:|---|---|
| 1 | Run the scraper with internet access | Public quote pages are requested |
| 2 | Inspect extracted quote records | Each record contains text, author and tags |
| 3 | Inspect pagination | The program follows the Next link until it disappears |
| 4 | Check request settings | Each request has a timeout and descriptive User-Agent |
| 5 | Check request delay | The program waits one second before requesting the next page |
| 6 | Simulate a failed request | A helpful message is printed and collected results are still saved |
| 7 | Check JSON output | `quotes.json` contains a JSON list of quote records |
| 8 | Check text output | `quotes.txt` contains readable quote, author and tag details |
| 9 | Check summary | Quote count, most quoted author and most common tag are printed |
| 10 | Check a page with no Next link | Scraping stops without an error |
| 11 | Check missing HTML fields | Incomplete quote records are skipped safely |
