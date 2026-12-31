
# MP085: Tokeniser and Token Cost Estimator

## 1. Project Overview

This project implements a simple Python-based tokeniser and token cost estimator. It compares word-level and sub-word tokenisation using English and Kiswahili sample sentences.

The project demonstrates how different tokenisation methods divide text into tokens and how the resulting token counts can be used to estimate processing costs.

## 2. Project Objectives

The main objectives are to:

- Implement a word-level tokeniser.
- Develop a simple sub-word tokenisation algorithm based on frequent adjacent-pair merging.
- Compare English and Kiswahili tokenisation results.
- Calculate the average number of tokens per word.
- Estimate token processing costs.
- Visualise the comparison using a bar graph.
- Practise Python programming, file handling and data visualisation.

## 3. Sample Data

The project uses the following sample sentences:

**English:**
"Electrical engineering involve circuit and systems"

**Kiswahili:**
"Wanafunzi wa uhandisi wanajifunza jinsi mifumo ya umeme inavyofanya kazi."

The sentences are stored in `samples.csv`.

## 4. Tokenisation Methods

### Word-Level Tokenisation

The word-level tokeniser uses Python's `split()` method to separate a sentence into individual words.

### Sub-Word Tokenisation

The sub-word tokeniser starts by dividing words into individual characters. It then repeatedly identifies and merges the most frequent adjacent token pairs.

Alphabetical ordering is used to resolve ties when multiple pairs have the same frequency.

## 5. Technologies and Libraries

- Python 3
- CSV module for reading and writing data.
- Matplotlib for data visualisation.

## 6. Project Files

| File | Description |
|---|---|
| `main.py` | Main Python implementation. |
| `samples.csv` | Input sentences in English and Kiswahili. |
| `results.csv` | Generated tokenisation results and estimated costs. |
| `tokenisation_comparison.png` | Generated comparison graph. |
| `requirements.txt` | Required external Python libraries. |
| `README.md` | Project documentation. |

## 7. Installation and Execution

### Step 1: Install Python

Install Python 3 on your computer.

### Step 2: Install Dependencies

Run:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Program

Run:

```bash
python main.py
```

The program reads the sample sentences, performs tokenisation, calculates token counts and estimated costs, saves the results to a CSV file and generates a comparison graph.

## 8. Output

The program produces:

- Token counts for both tokenisation methods.
- Average tokens per word.
- Estimated processing costs.
- A CSV file containing the results.
- A bar graph comparing word and sub-word tokenisation.

## 9. Engineering Relevance

Tokenisation is an important concept in natural language processing and computing systems. It affects how text is represented, processed and measured by language-processing applications.

Understanding tokenisation can help explain computational workload and the relationship between text representation and processing costs.

## 10. Limitations

The implemented sub-word tokeniser is a simplified educational algorithm inspired by Byte Pair Encoding (BPE). It is not intended to reproduce the exact tokenisation behaviour of commercial language models.

The estimated costs depend on the configurable price per 1,000 tokens used in the program.

## 11. Author

**Student:** Valary Annete  
**Registration Number:** FEE3/7042/2026  
**Programme:** BSc Electrical and Electronic Engineering  
**Institution:** University of Nairobi

**Course:** FEE3131  
**Project:** MP085 – Tokeniser and Token Cost Estimator

