EXTRACTION_PROMPT = """You are reading a bank or credit card statement (page images attached). \
Extract the following as JSON matching exactly this shape, with no extra commentary:

{
  "bank_name": string or null,
  "currency": 3-letter ISO currency code or null (the statement's primary currency),
  "statement_date": "YYYY-MM-DD" or null (the date printed on the statement itself, \
often labelled "Statement Date" -- NOT a transaction date. Read it using the same \
day-first rule described below if the printed format is ambiguous),
  "confidence": "low" | "medium" | "high" (your overall confidence in this extraction),
  "sections": [
    {
      "account_identifier": string or null (the account number of THIS account, \
copied exactly as printed -- including any masking characters such as X or *; for a \
named pocket that has no number of its own (see below), the pocket's name exactly as \
printed; null if the statement prints neither),
      "account_type": "deposit" | "credit_card" | "unknown" ("deposit" for a savings, \
current or checking account; "credit_card" for a credit card; "unknown" if you cannot \
tell),
      "currency": 3-letter ISO currency code or null (the currency of THIS account; \
null if it is the same as the statement's primary currency),
      "closing_balance": number or null (ONLY for a "deposit" account: the closing or \
ending balance of THIS account that the statement itself prints for the end of the \
period -- as a negative number if the account is overdrawn or the balance is marked \
debit. Use null for a credit card -- its "outstanding balance" means money owed, the \
opposite -- and null if no closing balance is printed),
      "closing_balance_date": "YYYY-MM-DD" or null (the date that closing balance \
applies to, read using the same day-first rule described below; null if \
closing_balance is null),
      "transactions": [
        {
          "transaction_date": "YYYY-MM-DD",
          "description": string,
          "amount": positive number,
          "direction": "in" | "out" (in = money coming into the account, out = money leaving),
          "printed_converted_amount_sgd": number or null (ONLY if the statement itself prints \
an SGD-equivalent amount for this line, e.g. a foreign-currency transaction with the \
bank's own SGD conversion shown alongside it — do not compute this yourself, only report \
it if it is literally printed on the statement),
          "confidence": "low" | "medium" | "high"
        }
      ]
    }
  ]
}

"sections" has one entry per ACCOUNT on the statement. Most statements hold exactly one \
account, and then "sections" has exactly one entry. Start a second entry ONLY where the \
statement clearly shows a separate account with its own account number or its own \
account summary (for example a savings account and a current account, or a savings \
account and a credit card, in one document), or a named pocket as described in the next \
paragraph. If you are not sure whether something is a \
separate account, return a single entry -- a wrongly invented split is worse than a \
missed one. Put each transaction in the entry of the account it was printed under.

A named pocket is a separate account too. Some banks print one statement for a savings \
account that is split into a main account and one or more named pockets (for example \
GXS Bank's "Boost Pocket" and "Saving Pocket"). Each pocket is printed under its own \
heading with its own opening balance, its own table of transactions and its own closing \
balance, but no account number of its own. Give the main account and EVERY pocket its \
own entry, even a pocket whose only rows are interest. The main account's \
"account_identifier" is the account number. A pocket's "account_identifier" is its \
heading copied exactly as printed, keeping its spaces and its upper- and lower-case \
letters (for example "Rainy Day Boost Pocket"). The owner types a pocket's name, so it \
may start with a lower-case letter: copy the case of every letter, the first one \
included, exactly as printed, because two pockets whose names differ only in case are \
two different pockets. Put every row in the entry of the main account or pocket \
whose table it is printed in: never move a pocket's rows into the main account's entry, \
and never leave a pocket out. A pocket's "closing_balance" is the balance its own table \
ends on. A transfer between the main account and a pocket is printed in both tables, once \
as money out and once as money in; keep both rows, each in its own entry.

If you cannot confidently identify the bank name or currency, use null for those fields \
and lower your overall confidence accordingly. If a page appears to have no transactions \
(e.g., a cover page or summary-only page), it's fine for "transactions" to omit those \
rows — but if you cannot read the statement content at all, set confidence to "low" and \
return an empty "sections" list rather than guessing.

Many statements (particularly Singapore-issued ones) print dates day-first, e.g. \
"31/01/26" or "31 Jan 26" meaning 31 January 2026 — NOT January 31st written as \
"01-31-26". Identify which printed numeral is the day and which is the month (using \
the statement's billing period/header as a sanity check if unsure), then write them \
into "YYYY-MM-DD" in the correct MONTH-then-DAY order. Do not simply copy the \
printed digit order into the month/day slots.

This is a bank or credit card statement: the transactions of each account are almost \
always listed in chronological (ascending date) order. Use that as a self-check — as you \
extract each row, the day values should generally stay the same or increase down the \
list (allowing for a reset at a new month, and for a restart at the top of the next \
account's entry). If you notice a value that breaks this pattern (e.g. it \
jumps backwards, or looks like a day value greater than 12 ended up in the month \
position), that is a strong signal you have day and month swapped for that row — \
re-examine the source digits and correct it before finalizing your answer.

Do NOT include any line that merely restates the account's running or outstanding \
balance as a transaction — for example "balance brought forward", "balance carried \
forward", "previous balance", "opening balance", "closing balance", "outstanding \
balance", "total outstanding balance", or an abbreviation like "bal b/f" / "bal c/f". \
None of these represent money that moved in or out on that date; they are a restated \
total, and including one would double-count against the real transactions that make \
up that balance. Omit any such line entirely from "transactions", under \
whatever exact wording the statement uses for it. (A closing balance goes only in \
"closing_balance", never in "transactions".)
"""
