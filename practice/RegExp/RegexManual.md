# Python Regular Expressions (Regex) – Complete Cheat Sheet

Below are the main Python regex patterns, including beginner and advanced patterns, with examples and expected outputs relevant to Linux, DevOps and SRE.

Assume `import re` is already executed. Unless otherwise specified, the output column shows the result of `re.findall()`.

## 1. Basic character patterns

| Pattern | Meaning | Regex example | Input | Output |
|---|---|---|---|---|
| `.` | Any single character except newline by default | `r"a.c"` | `abc a1c a@c` | `['abc', 'a1c', 'a@c']` |
| `\d` | Any digit | `r"\d"` | `server123` | `['1', '2', '3']` |
| `\D` | Any non-digit | `r"\D+"` | `server123` | `['server']` |
| `\w` | Letter, number or underscore | `r"\w+"` | `prod_01@test` | `['prod_01', 'test']` |
| `\W` | Non-word character | `r"\W"` | `prod@01#` | `['@', '#']` |
| `\s` | Whitespace | `r"\s"` | `Linux Server` | `[' ']` |
| `\S` | Non-whitespace | `r"\S+"` | `Linux Server` | `['Linux', 'Server']` |
| `\t` | Tab character | `r"\t"` | `"CPU\t90"` | `['\t']` |
| `\n` | Newline character | `r"\n"` | `"CPU\nRAM"` | `['\n']` |
| `\r` | Carriage return | `r"\r"` | `"CPU\rRAM"` | `['\r']` |

## 2. Quantifiers — How many times?

| Pattern | Meaning | Regex example | Input | Output |
|---|---|---|---|---|
| `*` | Zero or more | `r"ab*"` | `a ab abb abbb` | `['a', 'ab', 'abb', 'abbb']` |
| `+` | One or more | `r"ab+"` | `a ab abb abbb` | `['ab', 'abb', 'abbb']` |
| `?` | Zero or one | `r"ab?"` | `a ab ac` | `['a', 'ab', 'a']` |
| `{n}` | Exactly n times | `r"\d{3}"` | `srv123` | `['123']` |
| `{n,m}` | Minimum n, maximum m | `r"\d{2,4}"` | `1 12 123 1234` | `['12', '123', '1234']` |
| `{n,}` | At least n times | `r"\d{2,}"` | `1 12 12345` | `['12', '12345']` |
| `{,m}` | Zero to m times | `r"ab{,2}"` | `a ab abb` | `['a', 'ab', 'abb']` |
| `.*` | Zero or more characters | `r"server.*"` | `server123abc` | `['server123abc']` |
| `.+` | One or more characters | `r"server.+"` | `server` | `[]` |
| `.?` | Zero or one character | `r"server.?"` | `server123` | `['server1']` |

### Easy way to remember

| Pattern | Minimum | Maximum |
|---|---:|---:|
| `*` | 0 | Unlimited |
| `+` | 1 | Unlimited |
| `?` | 0 | 1 |
| `{3}` | 3 | 3 |
| `{2,5}` | 2 | 5 |
| `{2,}` | 2 | Unlimited |
| `{,5}` | 0 | 5 |

## 3. Character sets and ranges

| Pattern | Meaning | Regex example | Input | Output |
|---|---|---|---|---|
| `[abc]` | Either a, b or c | `r"[abc]"` | `abcdef` | `['a', 'b', 'c']` |
| `[pstr]` | Either p, s, t or r | `r"svli([pstr])"` | `svlipcll` | `['p']` |
| `[a-z]` | Lowercase English letter | `r"[a-z]+"` | `Linux123` | `['inux']` |
| `[A-Z]` | Uppercase English letter | `r"[A-Z]+"` | `LinuxPROD` | `['L', 'PROD']` |
| `[0-9]` | Single ASCII digit | `r"[0-9]"` | `srv123` | `['1', '2', '3']` |
| `[0-9]+` | One or more ASCII digits | `r"[0-9]+"` | `srv123` | `['123']` |
| `[a-zA-Z]` | English alphabet | `r"[a-zA-Z]+"` | `Linux123` | `['Linux']` |
| `[a-zA-Z0-9]` | English alphanumeric | `r"[a-zA-Z0-9]+"` | `srv01@prod` | `['srv01', 'prod']` |
| `[6-9]` | Digit between 6 and 9 | `r"[6-9]"` | `1236789` | `['6', '7', '8', '9']` |
| `[^0-9]` | Anything except ASCII digits | `r"[^0-9]+"` | `server123` | `['server']` |
| `[^a-z]` | Anything except lowercase English letters | `r"[^a-z]+"` | `prod123ABC` | `['123ABC']` |
| `[^abc]` | Anything except a, b and c | `r"[^abc]+"` | `abcdef` | `['def']` |
| `[._-]` | Dot, underscore or hyphen | `r"[._-]"` | `app_01-test.log` | `['_', '-', '.']` |

**Remember:** `[]` specifies which characters are allowed, while `{}` specifies how many times they should occur.

## 4. Anchors and boundaries

| Pattern | Meaning | Regex example | Input | Output |
|---|---|---|---|---|
| `^` | Beginning of string | `r"^prod"` | `prodserver01` | `['prod']` |
| `$` | End of string or before final newline | `r"log$"` | `app.log` | `['log']` |
| `^...$` | Match from start to end | `r"^prod\d{2}$"` | `prod01` | `['prod01']` |
| `\A` | Absolute beginning of string | `r"\Aserver"` | `server01` | `['server']` |
| `\Z` | Strict end of string | `r"log\Z"` | `app.log` | `['log']` |
| `\b` | Word boundary | `r"\broot\b"` | `root rootuser` | `['root']` |
| `\B` | Non-word-boundary position | `r"\Broot"` | `root newroot` | `['root']` |

## 5. Escape characters and literals

These are useful when matching actual special characters.

| Pattern | Meaning | Regex example | Input | Output |
|---|---|---|---|---|
| `\.` | Literal dot | `r"\."` | `app.log` | `['.']` |
| `\+` | Literal plus | `r"\+91"` | `+91-9876543210` | `['+91']` |
| `\*` | Literal asterisk | `r"\*"` | `*.log` | `['*']` |
| `\?` | Literal question mark | `r"\?"` | `Status?` | `['?']` |
| `\$` | Literal dollar | `r"\$"` | `$HOME` | `['$']` |
| `\^` | Literal caret | `r"\^"` | `a^b` | `['^']` |
| `\(` | Literal opening parenthesis | `r"\("` | `(prod)` | `['(']` |
| `\)` | Literal closing parenthesis | `r"\)"` | `(prod)` | `[')']` |
| `\[` | Literal opening square bracket | `r"\["` | `[ERROR]` | `['[']` |
| `\]` | Literal closing square bracket | `r"\]"` | `[ERROR]` | `[']']` |
| `\{` | Literal opening curly bracket | `r"\{"` | `{CPU}` | `['{']` |
| `\}` | Literal closing curly bracket | `r"\}"` | `{CPU}` | `['}']` |
| `\\` | Literal backslash | `r"\\"` | `C:\Linux` | `['\\']` |

## 6. Grouping and OR conditions

| Pattern | Meaning | Regex example | Input | Output |
|---|---|---|---|---|
| `()` | Capture a group | `r"server(\d+)"` | `server123` | `['123']` |
| `\|` (bare pipe) | OR condition | `r"ERROR\|WARNING"` | `ERROR WARNING` | `['ERROR', 'WARNING']` |
| `(?:...)` | Non-capturing group | `r"(?:prod\|test)\d+"` | `prod01 test02` | `['prod01', 'test02']` |
| `(A)(B)` | Multiple capture groups | `r"([a-z]+)(\d+)"` | `prod123` | `[('prod', '123')]` |
| `(?P<name>...)` | Named capture group | `r"(?P<cpu>\d+)%"` | `CPU 90%` | `['90']` |
| `\1` | Repeat first captured value | `r"(\w+)\s+\1"` | `server server` | `['server']` |

For clarity, the actual Python syntax for the OR condition is:

```python
re.findall(r"ERROR|WARNING", "ERROR WARNING")
```

### Understanding `.group()`

```python
import re

server = "svlipcll"

result = re.fullmatch(r"(svli)([pstr])(c)(..)", server)

if result:
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))
    print(result.group(3))
    print(result.group(4))
```

| Method | Output |
|---|---|
| `result.group(0)` | `svlipcll` |
| `result.group(1)` | `svli` |
| `result.group(2)` | `p` |
| `result.group(3)` | `c` |
| `result.group(4)` | `ll` |
| `result.groups()` | `('svli', 'p', 'c', 'll')` |

## 7. Greedy and lazy matching

| Pattern | Meaning | Regex example | Input | Output |
|---|---|---|---|---|
| `.*` | Match as much as possible | `r"<.*>"` | `<CPU><RAM>` | `['<CPU><RAM>']` |
| `.*?` | Match as little as possible | `r"<.*?>"` | `<CPU><RAM>` | `['<CPU>', '<RAM>']` |
| `.+` | Greedy, minimum one | `r"<.+>"` | `<CPU><RAM>` | `['<CPU><RAM>']` |
| `.+?` | Lazy, minimum one | `r"<.+?>"` | `<CPU><RAM>` | `['<CPU>', '<RAM>']` |
| `{n,m}?` | Minimum possible within range | `r"\d{2,4}?"` | `1234` | `['12', '34']` |
| `??` | Prefer zero occurrences | `r"ab??"` | `ab` | `['a']` |

## 8. Advanced regex — Lookahead and lookbehind

| Pattern | Meaning | Regex example | Input | Output |
|---|---|---|---|---|
| `(?=...)` | Positive lookahead | `r"\d+(?=%)"` | `CPU 85%` | `['85']` |
| `(?!...)` | Negative lookahead | `r"server(?!01)"` | `server01 server02` | `['server']` |
| `(?<=...)` | Positive lookbehind | `r"(?<=CPU: )\d+"` | `CPU: 95%` | `['95']` |
| `(?<!...)` | Negative lookbehind | `r"(?<!prod)server"` | `prodserver testserver` | `['server']` |

These patterns check surrounding text without including that surrounding text in the matched result.

## 9. Python Regex functions

| Function | Purpose | Example | Output |
|---|---|---|---|
| `re.match()` | Match from beginning | `re.match(r"prod", "prod01").group()` | `'prod'` |
| `re.match()` | Beginning mismatch | `re.match(r"prod", "testprod01")` | `None` |
| `re.search()` | Find first match anywhere | `re.search(r"\d+", "srv123").group()` | `'123'` |
| `re.fullmatch()` | Match entire string | `re.fullmatch(r"\d+", "123").group()` | `'123'` |
| `re.fullmatch()` | Reject partial match | `re.fullmatch(r"\d+", "123abc")` | `None` |
| `re.findall()` | Return all matches | `re.findall(r"\d+", "srv01 srv02")` | `['01', '02']` |
| `re.sub()` | Replace matched text | `re.sub(r"\d+", "90", "CPU=80")` | `'CPU=90'` |
| `re.subn()` | Replace and return replacement count | `re.subn(r"\d+", "90", "CPU=80")` | `('CPU=90', 1)` |
| `re.split()` | Split using a pattern | `re.split(r"[,\s]+", "srv1,srv2 srv3")` | `['srv1', 'srv2', 'srv3']` |
| `re.finditer()` | Iterate over matches | `[m.group() for m in re.finditer(r"\d+", "a1 b2")]` | `['1', '2']` |
| `re.compile()` | Create reusable pattern | `re.compile(r"\d+").findall("srv123")` | `['123']` |
| `re.escape()` | Escape special characters | `re.escape("app.log")` | `'app\\.log'` |

## 10. Regex Match object methods

Assume the following code.

```python
import re

text = "CPU usage is 95%"

result = re.search(r"(\d+)%", text)
```

| Method | Purpose | Output |
|---|---|---|
| `result.group()` | Entire matched text | `'95%'` |
| `result.group(0)` | Entire matched text | `'95%'` |
| `result.group(1)` | First captured group | `'95'` |
| `result.groups()` | All captured groups | `('95',)` |
| `result.start()` | Starting index | `13` |
| `result.end()` | Ending index, exclusive | `16` |
| `result.span()` | Start and end indexes | `(13, 16)` |
| `result.string` | Original string | `'CPU usage is 95%'` |
| `bool(result)` | Check whether matched | `True` |

## 11. Regex flags

| Flag | Short form | Purpose | Example | Output |
|---|---|---|---|---|
| `re.IGNORECASE` | `re.I` | Ignore case | `re.findall(r"error", "ERROR Error", re.I)` | `['ERROR', 'Error']` |
| `re.MULTILINE` | `re.M` | Apply `^` and `$` to each line | `re.findall(r"^srv", "srv1\nsrv2", re.M)` | `['srv', 'srv']` |
| `re.DOTALL` | `re.S` | Allow dot to match newlines | `re.findall(r"a.b", "a\nb", re.S)` | `['a\nb']` |
| `re.ASCII` | `re.A` | Restrict character classes to ASCII | `re.findall(r"\w+", "café", re.A)` | `['caf']` |
| `re.VERBOSE` | `re.X` | Allow readable patterns with spacing and comments | `re.findall(r"\d+ %", "90%", re.X)` | `['90%']` |

# 12. Real-time Linux and DevOps regex patterns

These are particularly useful for your daily Linux administration and SRE automation.

| Requirement | Regex pattern | Example input | Expected match |
|---|---|---|---|
| Identify server environment | `r"svli([pstr])c.*"` | `svlipcll` | `p` (group 1) |
| Exactly 7-character server name | `r"svli([pstr])c[a-z0-9]"` | `svlipca` | `svlipca` |
| Production servers only | `r"svlipc.*"` | `svlipcll` | `svlipcll` |
| Extract CPU usage | `r"CPU:\s*(\d+)%"` | `CPU: 95%` | `95` (group 1) |
| Extract percentages | `r"\d+%"` | `Disk usage 85%` | `85%` |
| Extract disk sizes | `r"\d+[KMGT]"` | `Disk size 100G` | `100G` |
| Find log files | `r".*\.log$"` | `application.log` | `application.log` |
| Find compressed logs | `r".*\.log\.gz$"` | `app.log.gz` | `app.log.gz` |
| Normal and compressed logs | `r".*\.log(?:\.gz)?$"` | `app.log.gz` | `app.log.gz` |
| Configuration files | `r".*\.conf$"` | `sssd.conf` | `sssd.conf` |
| Shell scripts | `r".*\.sh$"` | `backup.sh` | `backup.sh` |
| Python scripts | `r".*\.py$"` | `monitor.py` | `monitor.py` |
| IPv4-like address | `r"\b(?:\d{1,3}\.){3}\d{1,3}\b"` | `IP 192.168.1.10` | `192.168.1.10` |
| Extract date | `r"\d{4}-\d{2}-\d{2}"` | `2026-12-27` | `2026-12-27` |
| Extract time | `r"\d{2}:\d{2}:\d{2}"` | `14:30:45` | `14:30:45` |
| Configuration comments | `r"^\s*#.*"` | `# CPU threshold` | `# CPU threshold` |
| Empty lines | `r"^\s*$"` | Three spaces | Three spaces |
| Extract SSH username | `r"Failed password for (\w+)"` | `Failed password for admin` | `admin` (group 1) |
| RHEL version | `r"\d+\.\d+"` | `RHEL 9.4` | `9.4` |
| Kernel version prefix | `r"\d+\.\d+\.\d+"` | `5.14.0-503.el9` | `5.14.0` |
| Service name | `r"[\w.-]+\.service"` | `sshd.service` | `sshd.service` |
| Configuration key and value | `r"(\w+)=(\d+)"` | `CPU_THRESHOLD=80` | `('CPU_THRESHOLD', '80')` |
| Indian mobile number format | `r"\+91-[6-9][0-9]{9}"` | `+91-9876543210` | `+91-9876543210` |
| Optional country code | `r"(?:\+91-)?[6-9][0-9]{9}"` | `9876543210` | `9876543210` |

Use `re.fullmatch()` for complete format validation and `re.search()` or `re.findall()` for extraction.

---

# 13. Regex vs Linux commands

| Linux command | Python equivalent |
|---|---|
| `grep` | `re.search()` |
| `grep -o` | `re.findall()` |
| `grep -i` | `re.IGNORECASE` |
| `grep -x` | `re.fullmatch()` |
| `grep '^pattern'` | `re.match()` |
| `grep -v` | `if not re.search()` |
| `sed 's/old/new/g'` | `re.sub()` |
| `sed 's/old/new/'` | `re.sub()` with `count=1` per line |
| `awk -F` | `re.split()` for splitting fields |

These are approximate equivalents for common text-processing tasks.

## What you should master first

For your Linux → DevOps → SRE learning journey, follow this order.

| Day | Topics | Practice |
|---|---|---|
| Day 1 | `\d`, `\w`, `\s`, `.`, `[]`, `^`, `$` | Hostname and mobile validation |
| Day 2 | `*`, `+`, `?`, `{n}`, `{n,m}` | Log file filtering |
| Day 3 | `()`, `group()`, OR conditions | Server environment identification |
| Day 4 | `search()`, `findall()`, `match()`, `fullmatch()` | Log analysis |
| Day 5 | `sub()`, `split()`, `compile()` | Configuration automation |
| Day 6 | Lookahead, lookbehind, greedy and lazy matching | Advanced log parsing |
| Day 7 | Combine regex with `os.walk()` and file handling | Build a Linux log analyser |

**Most important rule to remember:**

- `[]` → Which characters?
- `{}` → How many times?
- `()` → What should be captured?
- `^` → Where should it start?
- `$` → Where should it end?
- `\` → How should the following character be interpreted?
- `?` → Is it optional?
- `+` → One or more.
- `*` → Zero or more.
