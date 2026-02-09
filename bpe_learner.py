"""
BPE (Byte Pair Encoding) Learner Implementation
CS5760 Natural Language Processing - Homework 1, Q2.2

This script implements a BPE tokenizer that learns subword units from a corpus.
"""

from collections import defaultdict, Counter
import re


class BPELearner:
    """
    A simple BPE (Byte Pair Encoding) learner.
    """
    
    def __init__(self):
        self.vocab = {}
        self.merges = []
        
    def get_vocab(self, corpus):
        """
        Initialize vocabulary with character-level tokens and end-of-word marker.
        
        Args:
            corpus: List of words
            
        Returns:
            Dictionary mapping word representations to their frequencies
        """
        vocab = defaultdict(int)
        for word in corpus:
            # Add end-of-word marker '_'
            word_tokens = ' '.join(list(word)) + ' _'
            vocab[word_tokens] += 1
        return vocab
    
    def get_stats(self, vocab):
        """
        Count frequency of adjacent token pairs in the vocabulary.
        
        Args:
            vocab: Dictionary of word representations and frequencies
            
        Returns:
            Counter of bigram frequencies
        """
        pairs = defaultdict(int)
        for word, freq in vocab.items():
            symbols = word.split()
            for i in range(len(symbols) - 1):
                pairs[(symbols[i], symbols[i+1])] += freq
        return pairs
    
    def merge_vocab(self, pair, vocab):
        """
        Merge the most frequent pair in the vocabulary.
        
        Args:
            pair: Tuple of two tokens to merge
            vocab: Current vocabulary
            
        Returns:
            Updated vocabulary with merged pair
        """
        new_vocab = {}
        bigram = ' '.join(pair)
        replacement = ''.join(pair)
        
        # Create regex pattern to match the pair
        pattern = re.escape(bigram)
        
        for word in vocab:
            # Replace all occurrences of the pair
            new_word = re.sub(pattern, replacement, word)
            new_vocab[new_word] = vocab[word]
            
        return new_vocab
    
    def learn_bpe(self, corpus, num_merges=10):
        """
        Learn BPE merges from a corpus.
        
        Args:
            corpus: List of words
            num_merges: Number of merge operations to perform
            
        Returns:
            List of merge operations
        """
        # Initialize vocabulary
        self.vocab = self.get_vocab(corpus)
        
        print("Initial Vocabulary:")
        print(self.vocab)
        print(f"\nVocabulary size: {len(set(''.join(self.vocab.keys()).replace(' ', '')))}")
        print("\n" + "="*60)
        
        # Perform merges
        for i in range(num_merges):
            pairs = self.get_stats(self.vocab)
            if not pairs:
                break
                
            # Find most frequent pair
            best_pair = max(pairs, key=pairs.get)
            print(f"\nStep {i+1}:")
            print(f"  Most frequent pair: {best_pair} (frequency: {pairs[best_pair]})")
            
            # Merge the pair
            self.vocab = self.merge_vocab(best_pair, self.vocab)
            self.merges.append(best_pair)
            
            # Get unique tokens
            all_tokens = set()
            for word in self.vocab:
                all_tokens.update(word.split())
            
            print(f"  New token: {''.join(best_pair)}")
            print(f"  Vocabulary size: {len(all_tokens)}")
            print(f"  Sample vocab: {list(self.vocab.keys())[:3]}")
        
        return self.merges
    
    def tokenize(self, word):
        """
        Tokenize a word using learned BPE merges.
        
        Args:
            word: String to tokenize
            
        Returns:
            List of subword tokens
        """
        # Start with character-level representation
        word_tokens = ' '.join(list(word)) + ' _'
        
        # Apply merges in order
        for pair in self.merges:
            bigram = ' '.join(pair)
            replacement = ''.join(pair)
            word_tokens = re.sub(re.escape(bigram), replacement, word_tokens)
        
        return word_tokens.split()


def main():
    """
    Main function to demonstrate BPE learning on the toy corpus.
    """
    # Toy corpus from the homework
    corpus = [
        'low', 'low', 'low', 'low', 'low',
        'lowest', 'lowest',
        'newer', 'newer', 'newer', 'newer', 'newer', 'newer',
        'wider', 'wider', 'wider',
        'new', 'new'
    ]
    
    print("="*60)
    print("BPE LEARNER - TOY CORPUS")
    print("="*60)
    print(f"Corpus: {' '.join(corpus)}")
    print(f"Unique words: {set(corpus)}")
    print("="*60)
    
    # Create and train BPE learner
    bpe = BPELearner()
    merges = bpe.learn_bpe(corpus, num_merges=15)
    
    print("\n" + "="*60)
    print("LEARNED MERGES:")
    print("="*60)
    for i, merge in enumerate(merges, 1):
        print(f"{i}. {merge[0]} + {merge[1]} -> {''.join(merge)}")
    
    # Test segmentation
    print("\n" + "="*60)
    print("WORD SEGMENTATION:")
    print("="*60)
    
    test_words = ['new', 'newer', 'lowest', 'widest', 'newestest']
    for word in test_words:
        tokens = bpe.tokenize(word)
        print(f"{word:15} -> {tokens}")
    
    print("\n" + "="*60)
    print("\nEXPLANATION:")
    print("-"*60)
    print("1. Subword tokenization solves the OOV problem by breaking words")
    print("   into smaller units that the model has seen during training.")
    print("\n2. The 'er_' token is a great example of meaningful morpheme")
    print("   alignment - it represents the English comparative/agent suffix.")
    print("\n3. This approach allows handling of unlimited vocabulary with")
    print("   a fixed set of subword tokens.")
    print("="*60)


if __name__ == "__main__":
    main()
