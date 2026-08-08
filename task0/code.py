from datetime import datetime
import re

def transform_logs(text):
    
    def get_ordinal_suffix(day):
     if 11 <= day <= 13:
      return "th"

     elif day % 10 == 1:
      return "st"  

     elif day % 10 == 2:
      return "nd"  

     elif day % 10 == 3:
      return "rd"  

     else:
      return "th" 

    def parse_and_format_date(match: re.Match):
        date_str = match.group(0)
        dt = datetime.strptime(date_str, "%d/%m/%Y %H:%M")
        day_with_suffix = f"{dt.day}{get_ordinal_suffix(dt.day)}"

        rest_of_date = dt.strftime("%B %Y, %I:%M %p")

        if rest_of_date.startswith("0"):
            rest_of_date = rest_of_date[1:]

        return f"{day_with_suffix} {rest_of_date}"

    timestamp_pattern = r"\b\d{2}/\d{2}/\d{4} \d{2}:\d{2}\b"
    text = re.sub(timestamp_pattern, parse_and_format_date, text)

    email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"
    text = re.sub(email_pattern, "[HIDDEN]", text)

    text = re.sub(r"\bERROR\b", "🚨 kuch toh gadbad hai daya ERROR aa gaya", text)

    return text

if __name__ == "__main__":
    sample_log = (
        "User john@mail.com logged in at 23/08/2025 14:05. "
        "ERROR: session timeout. "
    )

    cleaned_log = transform_logs(sample_log)
    print(cleaned_log)
    
