#!/usr/bin/env python3
import os
import sys

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    formula = (
        "Subject: Your {product} page\n"
        "Subject: {Company} + {product}\n"
        "Subject: Quick thought on {product}\n"
        "Subject: {FirstName}'s {product} question\n"
        "\n"
        "Hi {FirstName},\n"
        'I saw your line "{theirQuote}" on {where} — teams running {product} at that stage typically lose 17% of pipeline to {painPoint} in the first 30 days, and the gap widens each week you wait without a fix.\n'
        "\n"
        "Worth a 12-minute look at the one fix that stops the bleed?\n"
        "\n"
        "—\n"
        "Follow-up (send 2 days later):\n"
        "Still losing ~17% in month one. The fix takes 12 minutes — one calendar slot this week or the number compounds. Happy to skip the call and email the exact step instead. Reply window closes Friday.\n"
        "\n"
        "Blanks: {FirstName}, {product}, {theirQuote}, {where}, {painPoint}, {Company}\n"
        'Example: {FirstName}=Sarah, {product}=Salesforce CPQ, {theirQuote}="we\'re drowning in manual quotes", {where}=LinkedIn post, {painPoint}=quote errors, {Company}=Acme Corp\n'
    )

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(formula)

    print(f"Written to {output_path}")
    print(f"Length: {len(formula)} chars")

if __name__ == "__main__":
    main()