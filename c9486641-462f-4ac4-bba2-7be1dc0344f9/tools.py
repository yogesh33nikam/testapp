
from typing import Dict, Any, List

def summarize_text_tool(input_text: str) -> Dict[str, Any]:
    """
    Description:
        Generates a concise summary (under 100 words) from the given input text.
        The tool analyzes the input text, identifies the main ideas and supporting details,
        and condenses the content into a brief, clear, and contextually relevant summary without exceeding 100 words.

    Logic:
        1. Split the input_text into sentences.
        2. Score sentences based on occurrence of non-stopwords (frequency).
        3. Select sentences with the highest scores giving preference to those at the start.
        4. Concatenate selected sentences until the summary is close to but does not exceed 100 words.
        5. Ensure the result is clear, accurate, and contextually relevant.

    Inputs:
        - input_text (str): The text to be summarized.

    Outputs:
        - summary (str): A concise, contextually relevant summary of the input, not exceeding 100 words.

    When to use:
        - Whenever a text input is received that requires summarization for rapid review or decision-making.
    """
    import re

    # Simple sentence tokenizer
    sentences = re.split(r'(?<=[.!?])\s+', input_text.strip())
    if not sentences or all(s.strip() == "" for s in sentences):
        return {"summary": ""}

    # Basic list of English stopwords
    stopwords = set([
        "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", "yourself",
        "yourselves", "he", "him", "his", "himself", "she", "her", "hers", "herself", "it", "its", "itself",
        "they", "them", "their", "theirs", "themselves", "what", "which", "who", "whom", "this", "that",
        "these", "those", "am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had",
        "having", "do", "does", "did", "doing", "a", "an", "the", "and", "but", "if", "or", "because", "as",
        "until", "while", "of", "at", "by", "for", "with", "about", "against", "between", "into", "through",
        "during", "before", "after", "above", "below", "to", "from", "up", "down", "in", "out", "on", "off",
        "over", "under", "again", "further", "then", "once", "here", "there", "when", "where", "why", "how",
        "all", "any", "both", "each", "few", "more", "most", "other", "some", "such", "no", "nor", "not",
        "only", "own", "same", "so", "than", "too", "very", "can", "will", "just", "don", "should", "now"
    ])
    # Word frequency analysis
    words = re.findall(r'\w+', input_text.lower())
    freq = {}
    for word in words:
        if word not in stopwords:
            freq[word] = freq.get(word, 0) + 1

    # Score sentences by sum of frequencies of non-stopwords
    sentence_scores = []
    for idx, sent in enumerate(sentences):
        sent_words = re.findall(r'\w+', sent.lower())
        score = sum(freq.get(w, 0) for w in sent_words if w not in stopwords)
        # Slight boost to earlier sentences (lead bias)
        lead_bonus = max(len(sentences) - idx, 1)
        sentence_scores.append((score + 0.2 * lead_bonus, idx, sent))

    # Sort sentences by score (descending), then by order of appearance
    sentence_scores.sort(key=lambda x: (-x[0], x[1]))

    # Select sentences to not exceed 100 words
    selected = []
    total_words = 0
    for _, _, sent in sentence_scores:
        sent_word_count = len(sent.split())
        if total_words + sent_word_count > 100:
            continue
        selected.append((sent, _))
        total_words += sent_word_count
        if total_words >= 100:
            break

    # For coherence, re-order selected sentences as they appear in original
    selected.sort(key=lambda x: sentences.index(x[0]))

    summary = " ".join([s for s, _ in selected]).strip()

    # If summary is empty (e.g., all sentences are too big), take the first up to 100 words
    if not summary:
        words = input_text.split()
        summary = " ".join(words[:100])

    # Truncate to 100 words if for any reason it slipped past
    summary_words = summary.split()
    if len(summary_words) > 100:
        summary = " ".join(summary_words[:100])

    return {"summary": summary}
