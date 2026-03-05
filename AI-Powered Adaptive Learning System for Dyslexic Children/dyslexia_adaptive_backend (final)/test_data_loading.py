# test_data_loading.py
from app.data.data_loader import data_loader

def test_data_loading():
    print("Testing Data Loading...")
    
    # Test math data
    math_data = data_loader.load_math_data()
    print(f"✅ Math Data: {len(math_data)} questions")
    if math_data:
        print(f"   Sample: {math_data[0]}")
    
    # Test spelling words
    spelling_words = data_loader.load_spelling_words()
    print(f"✅ Spelling Words: {len(spelling_words)} words")
    if spelling_words:
        print(f"   Sample: {spelling_words[0]}")
    
    # Test spelling quiz
    spelling_quiz = data_loader.load_spelling_quiz()
    print(f"✅ Spelling Quiz: {len(spelling_quiz)} items")
    if spelling_quiz:
        print(f"   Sample: {spelling_quiz[0]}")
    
    # Test sentences
    sentences = data_loader.load_reading_sentences()
    print(f"✅ Sentences: {len(sentences)} sentences")
    if sentences:
        print(f"   Sample: {sentences[0]}")
    
    # Test paragraphs
    paragraphs = data_loader.load_reading_paragraphs()
    print(f"✅ Paragraphs: {len(paragraphs)} paragraphs")
    if paragraphs:
        print(f"   Sample: {paragraphs[0]}")

if __name__ == "__main__":
    test_data_loading()