# Shreya_ACMResearchTasks-

This repository contains my submissions for the ACM research recruitment tasks.

## Repository Contents
* **`task0/`**: Log data transformation script (`transform_logs.py`).
* **`task1/`**: Technical review of the assigned blog post (`blog_review.md`).
* **`task2/`**: Academic summary of the assigned research paper (`paper_summary.md`).

## Task 0: Log Transformation Explanation

### The Big Picture
The code takes a raw, messy line of text (like a server log), cleans it up, protects private information, and highlights important errors so they are easy to read. It specifically does three main things:
1. **Date/Time Formatting**: Converts standard dates and times into a friendly, readable format (e.g., changing `23/08/2025 14:05` to `23rd August 2025, 02:05 PM`).
2. **Privacy Protection**: Hides private email addresses to protect user privacy.
3. **Error Highlighting**: Adds an alert emoji (`🚨`) and a bollywood coded line next to the word `ERROR` so operational issues stand out instantly.

### Step-by-Step Technical Breakdown

#### 1. Fixing the Dates and Times (`parse_and_format_date`)
* **Finding the Date**: The code uses a specific regex pattern (`\b\d{2}/\d{2}/\d{4} \d{2}:\d{2}\b`) to extract any text block matching a standard `Day/Month/Year Hour:Minute` signature.
* **Adding Ordinal Suffixes (`get_ordinal_suffix`)**: A helper function evaluates the extracted numerical day. It appends the appropriate grammatical suffix so day `1` becomes `1st`, `2` becomes `2nd`, and `23` becomes `23rd`.
* **Converting to 12-Hour Clock**: Using Python's built-in `strptime` and `strftime` tools, military time configurations (like `14:05`) convert to standard 12-hour values with an `AM` or `PM` token (like `2:05 PM`). The code also strips out structural leading zeros (converting `02:05` directly into `2:05`).

#### 2. Hiding Private Emails (`email_pattern`)
* A targeted regular expression identifies typical structural email layouts containing standard alpha-numeric prefixes, an `@` symbol, and a validated domain structure.
* When an active email format (like `john@mail.com`) is found, the system clears the string and overrides it with a static `[HIDDEN]` asset wrapper to safeguard personal information records.

#### 3. Highlighting System Errors (`🚨 ERROR`)
* The core processing loop screens the target log input text for the explicit key term `ERROR`.
* To increase real-time monitoring visibility for operational engineers, it instantly appends a clear siren icon directly onto the warning term: `🚨kuch toh gadbad hai daya ERROR aa gaya`.

