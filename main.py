import csv
import matplotlib.pyplot as pld

def word_tokenise(text):
    """Split a text into individual word tokens."""
    words = text.split()
    return words
def count_pairs(words):
    """Count the frequency of adjacent character pairs in words."""
    pair_counts = {}

    for word in words:
        characters = list(word)

        for i in range(len(characters)-1):
            pair = characters[i] + characters[i+1]
            if pair in pair_counts:
                pair_counts[pair] +=1
            else:
                pair_counts[pair] =1
    return pair_counts

def merge_pair(words,pair):
    """Merge occurrences of a selected adjacent pair in tokenised words. """
    merged_words = []
    for word in words:
        new_word = []
        i = 0
        while i< len(word):
            if i<len(word)-1 and word[i] + word[i+1]==pair:
                new_word.append(pair)
                i +=2
            else:
                new_word.append(word[i])
                i +=1
        merged_words.append(new_word)
    return merged_words
def count_token_pairs(token_words):
    """Count adjacent token pairs and their frequencies."""
    pair_counts = {}
    for word in token_words:
        for i in range(len(word)-1):
            pair = word[i] + word[i+1]

            if pair in pair_counts:
                pair_counts[pair] +=1
            else:
                pair_counts[pair] = 1
    return pair_counts
def select_best_pair(pair_counts):
    """Select the most frequent pair using alphabetical tie-breaking."""
    if not pair_counts:
        return None
    highest_frequency = max(pair_counts.values())
    best_pairs =[]
    for pair,frequency in pair_counts.items():
        if frequency == highest_frequency:
            best_pairs.append(pair)
    selected_pair = sorted(best_pairs)[0]
    return  selected_pair
def train_subword(trainig_words,number_of_merges):
    """Train a sub-worc tokenizer through repeated pair merging."""
    token_words = [list(word) for word in trainig_words]
    for step in range(number_of_merges):
        pair_counts = count_token_pairs(token_words)
        if not pair_counts:
            break
        selected_pair = select_best_pair(pair_counts)
        token_words = merge_pair(token_words,selected_pair)
    return token_words

def main():
    """Run the main tokenization program"""
    # Read text samples from CSV
    with open("samples.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["language"] == "English":
                english_text = row["text"]

            elif row["language"] == "Kiswahili":
                kiswahili_text = row["text"]

    #part 1 :Word tokenization
    english_words =word_tokenise(english_text)
    kiswahili_words =word_tokenise(kiswahili_text)

    #Part 2:Subword tokenization
    english_subwords = train_subword(english_words,2)
    kiswahili_subwords = train_subword(kiswahili_words,2)
    
    #Count words
    english_word_count = len(english_words)
    kiswahili_word_count= len(kiswahili_words)

    #Count word tokens
    english_token_count = len(english_words)
    kiswahili_token_count = len(kiswahili_words)

    #Count subword tokens
    english_subword_count = sum(len(word) for word in english_subwords)
    kiswahili_subword_count = sum(len(word) for word in kiswahili_subwords)

    #Calculate token per word
    if english_word_count > 0:
        english_word_ratio = english_token_count/english_word_count
        english_subword_ratio = english_subword_count/english_word_count
    else:
        english_word_rati0 = 0
        english_subword_ratio = 0

    if kiswahili_word_count > 0:
        kiswahili_word_ratio = kiswahili_token_count/kiswahili_word_count
        kiswahili_subword_ratio = kiswahili_subword_count/kiswahili_word_count

    else:
        kiswahili_word_ratio = 0
        kiswahili_subword_ratio = 0

    #GPT-6 Luna standard input price: $ 0.10 per million  tokens.
    # Equivalent to $ 0.0001 per 1000 input tokens.
    price_per_1000_tokens = 0.0001

    #Calculate English word-token cost
    english_word_cost = (english_token_count/1000)*price_per_1000_tokens
    english_subword_cost = (english_subword_count/1000)*price_per_1000_tokens

    #Calculate Kiswahili word-token cost
    kiswahili_word_cost = (kiswahili_token_count / 1000) * price_per_1000_tokens
    kiswahili_subword_cost = (kiswahili_subword_count / 1000) * price_per_1000_tokens

    # Display project results
    print("\nMP085 TOKENISER AND COST ESTIMATOR")

    print("\nENGLISH")
    print(f"Word tokens: {english_token_count}")
    print(f"Sub-word tokens: {english_subword_count}")
    print(f"Word tokens per word: {english_word_ratio}")
    print(f"Sub-word tokens per word: {english_subword_ratio}")
    print(f"Word-token cost: ${english_word_cost:.10f}")
    print(f"Sub-word cost: ${english_subword_cost:.10f}")

    print("\nKISWAHILI")
    print(f"Word tokens: {kiswahili_token_count}")
    print(f"Sub-word tokens: {kiswahili_subword_count}")
    print(f"Word tokens per word: {kiswahili_word_ratio}")
    print(f"Sub-word tokens per word: {kiswahili_subword_ratio}")
    print(f"Word-token cost: ${kiswahili_word_cost:.10f}")
    print(f"Sub-word cost: ${kiswahili_subword_cost:.10f}")

    # Save results to CSV
    with open("results.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Language", "Method", "Token Count",
                         "Tokens Per Word", "Estimated Cost"])

        writer.writerow(["English", "Word", english_token_count,
                         english_word_ratio,round(english_word_cost,10)])

        writer.writerow(["English", "Sub-word", english_subword_count,
                         english_subword_ratio,round(english_subword_cost,10)])

        writer.writerow(["Kiswahili", "Word", kiswahili_token_count,
                         kiswahili_word_ratio, round(kiswahili_word_cost,10)])

        writer.writerow(["Kiswahili", "Sub-word", kiswahili_subword_count,
                         kiswahili_subword_ratio, round(kiswahili_subword_cost,10)])

    print("\nResults saved to results.csv")

    # Prepare data for the graph
    languages = ["English","Kiswahili"]
    word_ratios = [english_word_ratio,kiswahili_word_ratio]
    subword_ratios = [english_subword_ratio,kiswahili_subword_ratio]

    #Set graph positions
    x = range(len(languages))
    width = 0.35

    # Draw bars
    pld.bar(x,word_ratios,width,label="word")
    pld.bar([i+width for i in x],subword_ratios,width,label="Subword-word")

    #Add graph labels
    pld.xlabel("Language")
    pld.ylabel("Average tokens per word")
    pld.title("Word vs Sub-word Tokenization")

    #Display language names
    pld.xticks([i + width/2 for i in x ],languages)

    #Display legend and graph
    pld.legend()
    pld.tight_layout()
    pld.savefig("tokenization_comparison.png",dpi = 300,bbox_inches="tight")
    pld.show()

if __name__=="__main__":
    main()
