
# MP085: Tokeniser and Token Cost Estimator

## 1. Project Overview

This project implements a Python-based tokeniser and token cost estimator. It compares word-level and sub-word tokenisation using English and Kiswahili sample sentences.

The project demonstrates how different tokenisation methods divide text into tokens and how token counts can be used to estimate processing costs.

## 2. Project Objectives

The objectives are to:

- Implement a word-level tokeniser.
- Develop a simple sub-word tokenisation algorithm using frequent adjacent-pair merging.
- Compare English and Kiswahili tokenisation.
- Calculate tokens per word.
- Estimate token processing costs.
- Visualise the results using a bar graph.

## 3. Sample Data

The project uses two sample sentences stored in `samples.csv`.

**English:**

Electrical engineering involve circuit and systems

**Kiswahili:**

Wanafunzi wa uhandisi wanajifunza jinsi mifumo ya umeme inavyofanya kazi.

## 4. Tokenisation Methods

### Word-Level Tokenisation

The word-level tokeniser uses Python's `split()` method to separate a sentence into individual words.

### Sub-Word Tokenisation

The sub-word tokeniser initially divides words into individual characters. It then repeatedly identifies and merges the most frequent adjacent token pairs.

Alphabetical ordering is used to resolve ties between pairs with equal frequencies.

## 5. Technologies Used

- Python 3
- CSV module for reading and writing data.
- Matplotlib for data visualisation.

## 6. Project Structure

- `main.py` – Main Python implementation.
- `samples.csv` – Input sentences.
- `results.csv` – Generated tokenisation results and estimated costs.
- `tokenisation_comparison.png` – Comparison graph.
- `requirements.txt` – External Python dependencies.
- `README.md` – Project documentation.

## 7. Results

The program produced the following results:

| Language | Method | Token Count | Tokens per Word |
|---|---|---:|---:|
| English | Word | 6 | 1.0 |
| English | Sub-word | 41 | 6.83 |
| Kiswahili | Word | 10 | 1.0 |
| Kiswahili | Sub-word | 56 | 5.6 |

The sub-word method produced more tokens than the word-level method for both sample sentences.

## 8. Cost Estimation

The program estimates processing costs using:

Estimated Cost = (Number of Tokens / 1000) × Price per 1000 Tokens

The current implementation uses a configurable illustrative rate of $0.0001 per 1,000 tokens.

The estimated costs are:

| Language | Method | Estimated Cost |
|---|---|---:|
| English | Word | $0.0000006 |
| English | Sub-word | $0.0000041 |
| Kiswahili | Word | $0.0000010 |
| Kiswahili | Sub-word | $0.0000056 |

These estimates depend on the configured rate and are not a quotation of a commercial AI service's current pricing.

## 9. Installation and Execution

### Requirements

Python 3 and the Matplotlib library are required.

### Install Dependencies

Run:

```bash
pip install -r requirements.txt
```

### Run the Program

Run:

```bash
python main.py
```

The program reads the sample sentences, performs tokenisation, calculates token counts and estimated costs, saves the results in `results.csv`, and generates a comparison graph.

## 10. Engineering Relevance

Tokenisation is an important concept in natural language processing and computing systems. It determines how text is represented before further processing.

Understanding tokenisation helps explain computational workload, text representation and the relationship between token counts and processing costs.

## 11. Limitations

The sub-word algorithm is a simplified educational implementation inspired by Byte Pair Encoding (BPE). It does not reproduce the exact behaviour of commercial language-model tokenisers.

The results are based on the selected sample sentences and the configured number of merging operations.

## 12. Author Information

**Student:** Valary Annete

**Registration Number:** FEE3/7042/2026

**Programme:** BSc Electrical and Electronic Engineering

**Institution:** University of Nairobi

**Course:** FEE3131

**Project:** MP085 – Tokeniser and Token Cost Estimator
