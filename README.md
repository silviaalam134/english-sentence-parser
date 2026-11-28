# english-sentence-parser
A simple English sentence parser using Context-Free Grammar and NLTK's ChartParser that prints parse trees and noun phrase chunks.
# Parser

Parser is a simple English sentence parser built with Python and Context-Free Grammar (CFG). It uses NLTK's `ChartParser` to parse sentences according to a predefined vocabulary and grammar, then prints the parse tree and noun phrase (NP) chunks.

## Features

- Converts English sentences into word-level tokens
- Converts text to lowercase and removes words without alphabetic characters
- Parses sentences using NLTK's `ChartParser`
- Displays parse trees clearly in the terminal
- Identifies leaf noun phrase chunks and excludes nested noun phrases
- Accepts input directly from the terminal or from a text file

## Project Structure

```text
parser/
|-- parser.py
|-- requirements.txt
`-- sentences/
    |-- 1.txt
    |-- 2.txt
    |-- ...
    `-- 10.txt
README.md
```

## Requirements

- Python 3
- NLTK

## Installation

Open the project directory and install the required dependency:

```powershell
cd C:\Users\MSI\Downloads\parser
py -m pip install -r parser\requirements.txt
```

## Usage

### Enter a Sentence Directly

```powershell
cd parser
py parser.py
```

Then enter a sentence in the terminal:

```text
Sentence: Holmes sat.
```

### Read a Sentence from a Text File

```powershell
cd parser
py parser.py sentences\1.txt
```

Example files:

- `sentences\1.txt`: `Holmes sat.`
- `sentences\2.txt`: `Holmes lit a pipe.`
- `sentences\10.txt`: `I had a little moist red paint in the palm of my hand.`

## Example Output

```text
(S
  (NP (N Holmes))
  (VP (V sat)))
Noun Phrase Chunks
Holmes
```

If the sentence cannot be parsed with the configured grammar, the program displays:

```text
Could not parse sentence.
```

## Grammar

The parser grammar is defined in two parts:

- **Terminals:** Words and their categories, such as nouns, verbs, adjectives, and determiners
- **Nonterminals:** Sentence structure rules such as `S`, `NP`, `VP`, `PP`, and `AdjP`

Supported words and sentence structures are currently limited to the vocabulary and grammar defined in `parser.py`.

