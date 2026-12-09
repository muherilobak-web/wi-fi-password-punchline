# Wi-Fi Password Punchline Sprint

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/muherilobak-web/wi-fi-password-punchline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/muherilobak-web/wi-fi-password-punchline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

A program that writes one line of comedy about Wi-Fi passwords to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.

## The line

> I asked the router for the Wi-Fi password. It said: try turning your relationship off and on again.

The router answers a password question the way tech support always does —
turn it off and on again — except the thing it wants rebooted is the
relationship, not the device. The oldest IT cliché in the book, bent
somewhere nobody in the field had bent it yet.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes exactly one line (99 characters, UTF-8, no trailing newline) to
`entry.txt`, with mode 0644. No network access, no files read outside the
repository.
