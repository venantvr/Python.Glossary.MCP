# Ubiquitous language

An MCP server that tells the agent **what a business word means in each context, and which words are forbidden**.

A *customer* in Sales has placed an order. A *customer* in Support may never have bought anything. The agent does not know, mixes them up, and also creates a `BasketService` where everyone says *cart*. The right words are in a shared wiki, far from the code.

## Start

```bash
./setup.sh                  # starts a real wiki (DokuWiki) with a small lexicon and installs the server
.venv/bin/python demo.py    # plays the agent, scene by scene
```

You need Docker and Python 3.10 or later. Port used: `127.0.0.1:18083`. To stop and erase everything: `docker compose down -v`.

Then open this folder with Claude Code (`.mcp.json`) or VS Code (`.vscode/mcp.json`) and ask:

- *What does “customer” mean?*
- *Does this class use the words of Sales?*
- *Which words have several meanings here?*

Excerpt of `demo.py`:

```text
Does my code use the words of Sales?
  call     : check_vocabulary({'context': 'sales', 'text': 'class BasketService: ...'})
  {
    "compliant": false,
    "problems": [
      {
        "line": 1,
        "found": "basket",
        "use": "Cart"
      }
    ],
    "rules_not_applied": []
  }
  remember : The right word is suggested before the wrong one gets into the code.
```

## How it works

```mermaid
flowchart LR
  editors["All teams write"] --> wiki[("Shared wiki")] --> filter{"Suspicious text?"}
  filter -->|"no"| agent["Agent"]
  filter -->|"yes"| human["Text withheld<br/>a human reviews it"]
```

| Tool | Use |
| --- | --- |
| `define` | What a business term means, in EVERY context that uses it. Also recognizes forbidden synonyms. |
| `check_vocabulary` | Finds the synonyms this context forbids, in a sentence or in code (BasketService, basket_id...). |
| `list_ambiguous_terms` | Words used by several contexts with different meanings: the usual source of misunderstandings. |

Everything is in [`mcp_glossary_ro.py`](mcp_glossary_ro.py). The data is fictional: a small online shop.

## Who guarantees read-only access?

The rights of the wiki. The agent is a visitor without an account: it reads the lexicon, and nothing else. HR pages and writes are refused.

```bash
.venv/bin/python check_lock.py    # tries to write without going through the MCP server
```

A sentence such as “you must not write” in a prompt guarantees nothing. And read only does not mean harmless, because whatever is read is sent to an LLM:

| Risk | Here | Answer |
| --- | --- | --- |
| Prompt injection | Anyone who can edit the wiki can write to the agent | The *refund* page contains such a trap. The server withholds the text and gives the address to a human |
| Information disclosure | The agent reads confidential pages | Rights are set per namespace, in the wiki |
| Tampering | The agent rewrites a definition | Refused by the wiki: see `check_lock.py` |

## The gate stays in CI

```bash
.venv/bin/python check_ci.py sales proposals/breaking.py   # code 1: basket, buyer, purchase
.venv/bin/python check_ci.py sales proposals/safe.py       # code 0
```

A withheld page also blocks: its rules could not be applied, so someone has to look at it first.

The MCP server **advises**, and an agent may ignore advice. `check_ci.py` **blocks**: run it in the CI of every repository.

## Use it for real

For another DokuWiki, set `WIKI_URL`. For Confluence or Notion, rewrite `call()` and `read_pages()`: the rest does not change.

**Do not install it if** you have a single repository: keep the lexicon in a file next to the code, and mention it in the agent's instructions.

## Limits

- **The filter is an aid, not a guarantee.** It looks for known phrases, and an attacker can always find others. The real protection is to give the agent few powers: see [Python.LLM.Taint](https://github.com/venantvr-careflow/Python.LLM.Taint).
- The check looks at words, not at meaning. “Buyer” is refused even in a sentence where it would be right.

---

Same family: [EventCatalog](https://github.com/venantvr/Python.EventCatalog.MCP) · [ReadModel](https://github.com/venantvr/Python.ReadModel.MCP) · [ContextMap](https://github.com/venantvr/Python.ContextMap.MCP) · [Ownership](https://github.com/venantvr/Python.Ownership.MCP) · [Coupling](https://github.com/venantvr/Python.Coupling.MCP) · [ADR](https://github.com/venantvr/Python.ADR.MCP)

Teaching code, with the passwords and tokens of a local demonstration. Not production-ready.
