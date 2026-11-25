import nltk
import sys

TERMINALS = """
Adj -> "country" | "dreadful" | "enigmatical" | "little" | "moist" | "red"
Adv -> "down" | "here" | "never"
Conj -> "and" | "until"
Det -> "a" | "an" | "his" | "my" | "the"
N -> "armchair" | "companion" | "day" | "door" | "hand" | "he" | "himself"
N -> "holmes" | "home" | "i" | "mess" | "paint" | "palm" | "pipe" | "she"
N -> "smile" | "thursday" | "walk" | "we" | "word"
P -> "at" | "before" | "in" | "of" | "on" | "to"
V -> "arrived" | "came" | "chuckled" | "had" | "lit" | "said" | "sat"
V -> "smiled" | "tell" | "were"
"""

NONTERMINALS = """
S -> NP VP | S Conj S | S Conj VP
NP -> N | Det N | Det AdjP N | AdjP N | NP PP
AdjP -> Adj | Adj AdjP
PP -> P NP
VP -> V | Adv VP | VP Adv | V NP | V PP | VP PP | VP Conj VP
"""

grammar = nltk.CFG.fromstring(NONTERMINALS + TERMINALS)
parser = nltk.ChartParser(grammar)


def main():

    # If filename specified, read sentence from file
    if len(sys.argv) == 2:
        with open(sys.argv[1]) as f:
            s = f.read()

    # Otherwise, get sentence as input
    else:
        s = input("Sentence: ")

    # Convert input into list of words
    s = preprocess(s)

    # Attempt to parse sentence
    try:
        trees = list(parser.parse(s))
    except ValueError as e:
        print(e)
        return
    if not trees:
        print("Could not parse sentence.")
        return

    # Print each tree with noun phrase chunks
    for tree in trees:
        tree.pretty_print()

        print("Noun Phrase Chunks")
        for np in np_chunk(tree):
            print(" ".join(np.flatten()))


def preprocess(sentence):
    """
    Convert `sentence` to a list of its words.
    Lowercase everything and remove any word that does not
    contain at least one alphabetic character.
    """
    # wordpunct_tokenize e kono extra download lage na
    words = nltk.tokenize.wordpunct_tokenize(sentence.lower())
    return [w for w in words if any(c.isalpha() for c in w)]


def np_chunk(tree):
    """
    Return a list of all noun phrase chunks in the sentence tree.
    A noun phrase chunk is any subtree labeled "NP" that does not
    itself contain any other NP as a subtree.
    """
    chunks = []
    for subtree in tree.subtrees(lambda t: t.label() == "NP"):
        # subtree nijeke bad diye bhitore aro NP ache kina
        has_inner_np = any(
            inner is not subtree and inner.label() == "NP"
            for inner in subtree.subtrees()
        )
        if not has_inner_np:
            chunks.append(subtree)
    return chunks


if __name__ == "__main__":
    main()