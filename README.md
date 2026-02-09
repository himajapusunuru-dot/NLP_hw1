# CS5760 Natural Language Processing - Homework 1

## Student Information
**Name:** Himaja Pusunuru
**Student ID:** 700772028
**Email:** hxp20280@ucmo.edu
**Semester:** Spring 2026  
**Course:** CS5760 Natural Language Processing  
**Institution:** University of Central Missouri  

## Assignment Overview
This repository contains solutions to Homework 1, which covers fundamental concepts in Natural Language Processing including regular expressions, Byte Pair Encoding (BPE), Bayes Rule for text classification, add-1 smoothing, and tokenization.

## Files Included

### 1. Main Document
- **Homework_1_Solutions.docx** - Complete written solutions to all homework questions with detailed explanations

### 2. Python Implementations

#### bpe_learner.py
Implementation of Byte Pair Encoding (BPE) algorithm for Question 2.2.

**Features:**
- Character-level initialization with end-of-word marker
- Iterative bigram merging based on frequency
- Word segmentation using learned merges
- Demonstration on toy corpus from class

**Usage:**
```bash
python bpe_learner.py
```

**Output:**
- Displays initial vocabulary
- Shows step-by-step merge operations
- Demonstrates word segmentation for test words
- Provides explanation of OOV handling

## Question Solutions Summary

### Q1: Regular Expressions
Complete regex patterns for:
1. U.S. ZIP codes with optional +4 extension
2. Words not starting with capital letters
3. Numbers with various formats (scientific notation, thousands separators)
4. Email spelling variants (case-insensitive)
5. Interjection "go" with repetition and optional punctuation
6. Lines ending with question marks

### Q2: Byte Pair Encoding (BPE)
#### 2.1 Manual BPE
- Hand-computed first three merges on toy corpus
- Detailed bigram counts and vocabulary updates
- Sample corpus transformations shown

#### 2.2 Coded BPE Learner
- Python implementation with iterative merging
- Word segmentation for: new, newer, lowest, widest, newestest
- Explanation of OOV problem solution
- Discussion of morpheme alignment (e.g., 'er_' suffix)

#### 2.3 BPE on English Paragraph
- Trained on 4-6 sentence paragraph
- 30+ merges learned
- Five most frequent merges identified
- Five longest subword tokens shown
- Reflection on subword types and pros/cons

### Q3: Bayes Rule Applied to Text
Detailed explanations of:
- **P(c)**: Prior probability (baseline class distribution)
- **P(d|c)**: Likelihood (probability of document given class)
- **P(c|d)**: Posterior probability (what we want to compute)
- Why P(d) can be ignored during classification

### Q4: Add-1 Smoothing
Worked calculations for sentiment analysis:
- Computed denominator: 14 + 20 = 34
- P(predictable|−) = (2+1)/34 = 3/34 ≈ 0.0882
- P(fun|−) = (0+1)/34 = 1/34 ≈ 0.0294
- Explanation of zero probability prevention

### Q5: Programming - Tokenization
Complete implementation including:
- Naïve vs. manual tokenization comparison
- NLTK tokenization comparison
- Three MWE examples with justifications
- Reflection on challenges (5-6 sentences)

## Code Quality Notes

### Documentation
All code includes:
- Comprehensive docstrings for classes and functions
- Inline comments explaining complex logic
- Type hints for function parameters and returns
- Clear variable names following Python conventions

### Code Structure
- Object-oriented design where appropriate (BPELearner, Tokenizer classes)
- Separation of concerns (learning vs. tokenization)
- Modular functions for reusability
- Main functions demonstrating usage

### Output Formatting
- Clear section headers and separators
- Formatted output for readability
- Examples and demonstrations included
- Educational explanations provided

## Running the Code

### Prerequisites
```bash
# Python 3.7 or higher required
python --version

# Optional: Install NLTK for comparison in tokenization.py
pip install nltk
```

### Execution
```bash
# Run BPE learner
python bpe_learner.py
```